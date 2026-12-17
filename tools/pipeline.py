"""Pipeline: Spezifikationen -> User Stories -> Jira-Tickets mit Zuweisung.

Aufruf (im Projektordner):
    python tools/pipeline.py status            neue/geänderte Specs anzeigen
    python tools/pipeline.py pruefen [SPEC]    User Stories auf Vollständigkeit prüfen
    python tools/pipeline.py tickets [SPEC]    Jira-CSV/JSON + Zuweisung erzeugen
    python tools/pipeline.py senden SPEC       Probelauf: zeigt, was an Jira ginge
    python tools/pipeline.py senden SPEC --wirklich   legt Tickets in Jira an

Die User Stories selbst schreibt Claude (siehe CLAUDE.md). Dieses Skript
erkennt neue Specs, prüft die Stories und baut daraus die Tickets.
Nur Standardbibliothek (Python 3.11+).
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from html import escape
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPEC_DIR = WURZEL / "docs" / "specs"
STORY_DIR = WURZEL / "docs" / "user-stories"
TICKET_DIR = WURZEL / "docs" / "jira-tickets"
KONFIG_DIR = WURZEL / "config"
MOCK_DIR = WURZEL / "jira-mock"
STATUS_DATEI = WURZEL / "tools" / "status.json"

PLATZHALTER = "TODO"
NICHT_ZUGEWIESEN = "(nicht zugewiesen)"
SPEC_ID_MUSTER = re.compile(r"^SPEC-\d{3,}$")
AK_PRAEFIX = re.compile(r"^\**\s*AK\s*\d+\s*:?\s*\**\s*:?\s*", re.IGNORECASE)
FRONTMATTER = re.compile(r"\A\+\+\+\s*\n(.*?)\n\+\+\+\s*\n(.*)\Z", re.DOTALL)


class PipelineError(Exception):
    """Fachlicher Fehler mit verständlicher Meldung für die Kommandozeile."""


# --------------------------------------------------------------------------
# Datenmodell
# --------------------------------------------------------------------------


@dataclass
class Entwickler:
    kuerzel: str
    name: str
    jira_account_id: str
    kompetenzen: set[str]
    kapazitaet_sp: int
    last: Counter[str] = field(default_factory=Counter)  # Sprint-Name → verplante SP

    def auslastung(self, sprint: str) -> float:
        return self.last[sprint] / self.kapazitaet_sp


@dataclass
class Sprint:
    name: str
    start: date
    ende: date


@dataclass
class Aufgabe:
    titel: str
    komponente: str
    story_points: int
    zustaendig: str | None
    zugewiesen: str = NICHT_ZUGEWIESEN


@dataclass
class Story:
    datei: Path
    id: str
    spec: str
    titel: str
    rolle_satz: str
    akzeptanzkriterien: list[str]
    hinweise: str
    prioritaet: str
    story_points: int
    komponente: str
    labels: list[str]
    zustaendig: str | None
    sprint: str
    anforderungen: list[str]
    aufgaben: list[Aufgabe] = field(default_factory=list)
    zugewiesen: str = NICHT_ZUGEWIESEN


@dataclass
class Spec:
    datei: Path
    id: str
    titel: str
    hash: str


# --------------------------------------------------------------------------
# Einlesen (Grenze: hier wird alles Externe einmal geprüft)
# --------------------------------------------------------------------------


def lies_toml(pfad: Path) -> dict:
    if not pfad.exists():
        raise PipelineError(f"Konfiguration fehlt: {pfad.relative_to(WURZEL)}")
    with pfad.open("rb") as f:
        return tomllib.load(f)


def lade_sprints() -> dict[str, Sprint]:
    daten = lies_toml(KONFIG_DIR / "sprints.toml")
    sprints: dict[str, Sprint] = {}
    for eintrag in daten.get("sprint", []):
        s = Sprint(eintrag["name"], eintrag["start"], eintrag["ende"])
        if s.ende < s.start:
            raise PipelineError(f"sprints.toml: {s.name} endet vor dem Start")
        sprints[s.name] = s
    if not sprints:
        raise PipelineError("sprints.toml enthält keine [[sprint]].")
    return sprints


def lade_team() -> dict[str, Entwickler]:
    daten = lies_toml(KONFIG_DIR / "team.toml")
    erster_sprint = next(iter(lade_sprints()))
    team: dict[str, Entwickler] = {}
    for eintrag in daten.get("entwickler", []):
        kap = int(eintrag.get("kapazitaet_sp", 0))
        if kap <= 0:
            raise PipelineError(f"team.toml: kapazitaet_sp muss > 0 sein bei {eintrag!r}")
        e = Entwickler(
            kuerzel=eintrag["kuerzel"],
            name=eintrag["name"],
            jira_account_id=eintrag.get("jira_account_id", PLATZHALTER),
            kompetenzen={k.lower() for k in eintrag.get("kompetenzen", [])},
            kapazitaet_sp=kap,
            last=Counter({erster_sprint: int(eintrag.get("bestehende_last_sp", 0))}),
        )
        if e.kuerzel in team:
            raise PipelineError(f"team.toml: Kürzel doppelt: {e.kuerzel}")
        team[e.kuerzel] = e
    if not team:
        raise PipelineError("team.toml enthält keine [[entwickler]].")
    return team


def datei_hash(pfad: Path) -> str:
    return hashlib.sha256(pfad.read_bytes()).hexdigest()[:16]


def lade_specs() -> list[Spec]:
    specs = []
    for pfad in sorted(SPEC_DIR.glob("SPEC-*.md")):
        text = pfad.read_text(encoding="utf-8")
        treffer = FRONTMATTER.match(text)
        meta = tomllib.loads(treffer.group(1)) if treffer else {}
        spec_id = meta.get("id") or pfad.stem.split("_")[0]
        if not SPEC_ID_MUSTER.match(spec_id):
            raise PipelineError(f"{pfad.name}: ungültige Spec-ID {spec_id!r} (erwartet SPEC-001 …)")
        specs.append(Spec(pfad, spec_id, meta.get("titel", pfad.stem), datei_hash(pfad)))
    return specs


def abschnitt(body: str, ueberschrift: str) -> str:
    muster = re.compile(rf"^##\s+{re.escape(ueberschrift)}\s*$(.*?)(?=^##\s|\Z)", re.MULTILINE | re.DOTALL)
    treffer = muster.search(body)
    return treffer.group(1).strip() if treffer else ""


def lies_story(pfad: Path) -> Story:
    text = pfad.read_text(encoding="utf-8")
    treffer = FRONTMATTER.match(text)
    if not treffer:
        raise PipelineError(f"{pfad.name}: Frontmatter zwischen +++ fehlt.")
    try:
        meta = tomllib.loads(treffer.group(1))
    except tomllib.TOMLDecodeError as err:
        raise PipelineError(f"{pfad.name}: Frontmatter ist kein gültiges TOML: {err}") from err
    body = treffer.group(2)
    # Nummerierung „**AK1:**“ abtrennen, damit sie nicht als Messwert zählt.
    kriterien = [
        AK_PRAEFIX.sub("", zeile.strip()[1:].strip())
        for zeile in abschnitt(body, "Akzeptanzkriterien").splitlines()
        if zeile.strip().startswith(("-", "*"))
    ]
    aufgaben = [
        Aufgabe(
            titel=a["titel"],
            komponente=a.get("komponente", meta.get("komponente", "")).lower(),
            story_points=int(a.get("story_points", 1)),
            zustaendig=a.get("zustaendig"),
        )
        for a in meta.get("aufgaben", [])
    ]
    return Story(
        datei=pfad,
        id=meta.get("id", ""),
        spec=meta.get("spec", pfad.parent.name),
        titel=meta.get("titel", ""),
        rolle_satz=abschnitt(body, "User Story"),
        akzeptanzkriterien=kriterien,
        hinweise=abschnitt(body, "Hinweise"),
        prioritaet=meta.get("prioritaet", "Mittel"),
        story_points=int(meta.get("story_points", 0)),
        komponente=meta.get("komponente", "").lower(),
        labels=list(meta.get("labels", [])),
        zustaendig=meta.get("zustaendig"),
        sprint=meta.get("sprint", ""),
        anforderungen=list(meta.get("anforderungen", [])),
        aufgaben=aufgaben,
    )


def lade_stories(spec_id: str) -> list[Story]:
    ordner = STORY_DIR / spec_id
    return [lies_story(p) for p in sorted(ordner.glob("US-*.md"))]


# --------------------------------------------------------------------------
# Status: welche Specs sind neu oder geändert?
# --------------------------------------------------------------------------


def lade_status() -> dict[str, dict]:
    if not STATUS_DATEI.exists():
        return {}
    return json.loads(STATUS_DATEI.read_text(encoding="utf-8"))


def speichere_status(status: dict[str, dict]) -> None:
    STATUS_DATEI.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def spec_zustand(spec: Spec, status: dict[str, dict]) -> str:
    eintrag = status.get(spec.id)
    hat_stories = any((STORY_DIR / spec.id).glob("US-*.md"))
    if eintrag is None:
        return "NEU – Stories schreiben" if not hat_stories else "Stories vorhanden – Tickets erzeugen"
    if eintrag["hash"] != spec.hash:
        return "GEÄNDERT – Stories überarbeiten"
    if eintrag.get("jira_gesendet"):
        return "erledigt (Tickets angelegt)"
    return "Tickets erzeugt – Freigabe für Jira offen"


def cmd_status(_: argparse.Namespace) -> int:
    status = lade_status()
    specs = lade_specs()
    if not specs:
        print(f"Keine Specs in {SPEC_DIR.relative_to(WURZEL).as_posix()}/ gefunden.")
        return 0
    for spec in specs:
        anzahl = len(list((STORY_DIR / spec.id).glob("US-*.md")))
        print(f"{spec.id:10} {spec_zustand(spec, status):40} {anzahl:2} Stories  {spec.titel}")
    return 0


# --------------------------------------------------------------------------
# Prüfen
# --------------------------------------------------------------------------


def pruefe_story(story: Story, komponenten: set[str], team: dict[str, Entwickler], prio: dict[str, str]) -> list[str]:
    fehler = []
    if not re.fullmatch(r"US-\d{3,}", story.id):
        fehler.append(f"id {story.id!r} ungültig (erwartet US-001 …)")
    if not story.titel:
        fehler.append("titel fehlt")
    satz = story.rolle_satz.lower()
    if not ("als " in satz and "möchte ich" in satz and "damit" in satz):
        fehler.append("User-Story-Satz braucht 'Als … möchte ich … damit …'")
    if len(story.akzeptanzkriterien) < 2:
        fehler.append("mindestens 2 Akzeptanzkriterien nötig")
    for i, ak in enumerate(story.akzeptanzkriterien, start=1):
        t = ak.lower()
        if not ("gegeben" in t and "wenn" in t and "dann" in t):
            fehler.append(f"Akzeptanzkriterium {i} nicht im Format Gegeben/Wenn/Dann")
    if story.story_points not in {1, 2, 3, 5, 8, 13}:
        fehler.append(f"story_points {story.story_points} nicht in Fibonacci 1–13")
    if story.prioritaet not in prio:
        fehler.append(f"prioritaet {story.prioritaet!r} unbekannt (erlaubt: {', '.join(prio)})")
    alle_komponenten = [story.komponente, *(a.komponente for a in story.aufgaben)]
    fehler.extend(f"komponente {k!r} kann niemand im Team (team.toml: kompetenzen)"
                  for k in alle_komponenten if k not in komponenten)
    alle_zustaendigen = [story.zustaendig, *(a.zustaendig for a in story.aufgaben)]
    fehler.extend(f"zustaendig {z!r} ist kein Kürzel aus team.toml"
                  for z in alle_zustaendigen if z is not None and z not in team)
    return fehler


# SMART: Specific, Measurable, Achievable, Relevant, Time-bound.
VAGE_BEGRIFFE = ("schnell", "einfach", "benutzerfreundlich", "intuitiv", "sofort", "zeitnah", "möglichst",
                 "ggf.", "usw.", "etc.", "optimal", "ausreichend", "angemessen", "rechtzeitig", "flexibel",
                 "übersichtlich", "bei bedarf", "unterstützte", "unterstützter")
VAGE_MUSTER = re.compile(r"(?<!\w)(" + "|".join(re.escape(b) for b in VAGE_BEGRIFFE) + r")(?!\w)", re.IGNORECASE)
MESSBAR_MUSTER = re.compile(
    r"\d|„[^“]+“|\"[^\"]+\"|\b(zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|kein\w*|alle\w*|genau|nichts)\b",
    re.IGNORECASE)
MAX_SP_JE_STORY = 8
SMART_BUCHSTABEN = "SMART"


def damit_teil(rolle_satz: str) -> str:
    _, _, rest = rolle_satz.partition("damit")
    return rest.replace("*", "").strip(" .")


def smart_befunde(story: Story, spec_anforderungen: set[str], sprints: dict[str, Sprint], heute: date) -> dict[str, list[str]]:
    """Je SMART-Buchstabe die Mängel; leere Liste = erfüllt."""
    befunde: dict[str, list[str]] = {b: [] for b in SMART_BUCHSTABEN}
    texte = [("Titel", story.titel), ("User Story", story.rolle_satz),
             *((f"AK{i}", ak) for i, ak in enumerate(story.akzeptanzkriterien, start=1))]
    for ort, text in texte:
        befunde["S"].extend(f"{ort}: vager Begriff „{m.group(1)}“ – durch konkrete Angabe ersetzen"
                            for m in VAGE_MUSTER.finditer(text))
    befunde["M"].extend(f"AK{i}: kein prüfbarer Wert (Zahl, Grenzwert, exakter Text in „…“)"
                        for i, ak in enumerate(story.akzeptanzkriterien, start=1) if not MESSBAR_MUSTER.search(ak))
    if story.story_points > MAX_SP_JE_STORY:
        befunde["A"].append(f"{story.story_points} SP > {MAX_SP_JE_STORY}: Story teilen")
    if story.aufgaben and sum(a.story_points for a in story.aufgaben) != story.story_points:
        befunde["A"].append(f"Teilaufgaben ergeben {sum(a.story_points for a in story.aufgaben)} SP, "
                            f"Story hat {story.story_points} SP")
    if len(damit_teil(story.rolle_satz).split()) < 3:
        befunde["R"].append("Nutzen nach „damit“ fehlt oder ist zu knapp")
    if not story.anforderungen:
        befunde["R"].append("keine Anforderung der Spec referenziert (anforderungen = [...])")
    befunde["R"].extend(f"Anforderung {a} gibt es in {story.spec} nicht"
                        for a in story.anforderungen if a not in spec_anforderungen)
    if not story.sprint:
        befunde["T"].append("kein Sprint gesetzt (sprint = \"Sprint N\")")
    elif story.sprint not in sprints:
        befunde["T"].append(f"Sprint {story.sprint!r} fehlt in config/sprints.toml")
    elif sprints[story.sprint].ende < heute:
        befunde["T"].append(f"{story.sprint} endete am {sprints[story.sprint].ende:%d.%m.%Y} – neu einplanen")
    return befunde


def anforderungen_der_spec(spec: Spec) -> set[str]:
    return set(re.findall(r"\*\*(A\d+)\b", spec.datei.read_text(encoding="utf-8")))


def schreibe_smart_bericht(spec: Spec, ergebnisse: list[tuple[Story, dict[str, list[str]]]], sprints: dict[str, Sprint]) -> Path:
    zeilen = [f"# SMART-Prüfung {spec.id} – {spec.titel}", "",
              f"Automatisch erzeugt von `pipeline.py pruefen` am {datetime.now(tz=UTC).astimezone():%d.%m.%Y %H:%M}.", "",
              "| Story | S | M | A | R | T | Sprint (Ende) |", "|---|---|---|---|---|---|---|"]
    for story, befunde in ergebnisse:
        marken = " | ".join("✓" if not befunde[b] else "✗" for b in SMART_BUCHSTABEN)
        termin = f"{story.sprint} ({sprints[story.sprint].ende:%d.%m.%Y})" if story.sprint in sprints else "–"
        zeilen.append(f"| {story.id} {story.titel} | {marken} | {termin} |")
    maengel = [(s, b, m) for s, befunde in ergebnisse for b in SMART_BUCHSTABEN for m in befunde[b]]
    zeilen += ["", "## Mängel", ""]
    zeilen += [f"- **{s.id} [{b}]** {m}" for s, b, m in maengel] or ["Keine – alle Stories erfüllen SMART."]
    pfad = STORY_DIR / spec.id / "_smart-pruefung.md"
    pfad.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    return pfad


def pruefe_alle(spec_ids: list[str]) -> bool:
    team = lade_team()
    sprints = lade_sprints()
    specs = {s.id: s for s in lade_specs()}
    prio = lies_toml(KONFIG_DIR / "jira.toml")["prioritaeten"]
    komponenten = set().union(*(e.kompetenzen for e in team.values()))
    heute = datetime.now(tz=UTC).astimezone().date()
    alles_ok = True
    for spec_id in spec_ids:
        stories = lade_stories(spec_id)
        if not stories:
            print(f"{spec_id}: keine User Stories gefunden.")
            alles_ok = False
            continue
        spec_anf = anforderungen_der_spec(specs[spec_id])
        ergebnisse = []
        for story in stories:
            fehler = pruefe_story(story, komponenten, team, prio)
            befunde = smart_befunde(story, spec_anf, sprints, heute)
            ergebnisse.append((story, befunde))
            smart = " ".join(b + ("✓" if not befunde[b] else "✗") for b in SMART_BUCHSTABEN)
            marke = "ok " if not fehler and not any(befunde.values()) else "FEHLER"
            print(f"{spec_id} {story.datei.name}: {marke}  [{smart}]")
            for f in fehler:
                print(f"    - {f}")
            for b in SMART_BUCHSTABEN:
                for m in befunde[b]:
                    print(f"    - SMART {b}: {m}")
            alles_ok = alles_ok and not fehler and not any(befunde.values())
        bericht = schreibe_smart_bericht(specs[spec_id], ergebnisse, sprints)
        print(f"    SMART-Bericht: {bericht.relative_to(WURZEL)}")
    return alles_ok


def gewaehlte_specs(spec_arg: str | None) -> list[str]:
    alle = [s.id for s in lade_specs()]
    if spec_arg is None:
        return [s for s in alle if (STORY_DIR / s).is_dir()]
    if spec_arg not in alle:
        raise PipelineError(f"Spec {spec_arg} nicht in {SPEC_DIR.relative_to(WURZEL).as_posix()}/ gefunden.")
    return [spec_arg]


def cmd_pruefen(args: argparse.Namespace) -> int:
    return 0 if pruefe_alle(gewaehlte_specs(args.spec)) else 1


# --------------------------------------------------------------------------
# Zuweisung
# --------------------------------------------------------------------------


def waehle_entwickler(komponente: str, wunsch: str | None, team: dict[str, Entwickler], sprint: str) -> Entwickler | None:
    if wunsch is not None:
        return team[wunsch]
    passende = [e for e in team.values() if komponente in e.kompetenzen]
    # Geringste relative Auslastung im selben Sprint gewinnt; bei Gleichstand Reihenfolge in team.toml.
    return min(passende, key=lambda e: e.auslastung(sprint), default=None)


def weise_zu(stories: list[Story], team: dict[str, Entwickler]) -> None:
    for story in stories:
        if story.aufgaben:
            for aufgabe in story.aufgaben:
                e = waehle_entwickler(aufgabe.komponente, aufgabe.zustaendig, team, story.sprint)
                if e is not None:
                    e.last[story.sprint] += aufgabe.story_points
                    aufgabe.zugewiesen = e.kuerzel
        if story.aufgaben and story.zustaendig is None:
            # Story-Verantwortung: wer die größte Teilaufgabe der Hauptkomponente trägt.
            passende = [a for a in story.aufgaben if a.komponente == story.komponente] or story.aufgaben
            story.zugewiesen = max(passende, key=lambda a: a.story_points).zugewiesen
            continue
        e = waehle_entwickler(story.komponente, story.zustaendig, team, story.sprint)
        if e is None:
            continue
        if not story.aufgaben:
            e.last[story.sprint] += story.story_points
        story.zugewiesen = e.kuerzel


# --------------------------------------------------------------------------
# Tickets erzeugen
# --------------------------------------------------------------------------


def beschreibung(story: Story, spec: Spec) -> str:
    """Jira-Wiki-Markup (wird von CSV-Import und REST API v2 verstanden)."""
    zeilen = [story.rolle_satz.replace("**", "*"), "", "h3. Akzeptanzkriterien"]
    zeilen += [f"# {ak.replace('**', '*')}" for ak in story.akzeptanzkriterien]
    if story.hinweise:
        zeilen += ["", "h3. Hinweise", story.hinweise.replace("**", "*")]
    zeilen += ["", f"_Quelle: {spec.id} – {spec.titel} ({story.id})_"]
    return "\n".join(zeilen)


def name_von(kuerzel: str, team: dict[str, Entwickler]) -> str:
    return team[kuerzel].name if kuerzel in team else ""


def baue_tickets(spec: Spec, stories: list[Story], team: dict[str, Entwickler], jira: dict) -> list[dict]:
    """Flache Ticketliste: Epic, Stories, Sub-Tasks; Eltern über lokale Nummern."""
    prio = jira["prioritaeten"]
    typen = jira["vorgangstypen"]
    tickets: list[dict] = []
    nummer = 1
    epic_nr = nummer
    tickets.append({
        "lokale_id": epic_nr, "eltern_id": None, "typ": typen["epic"],
        "zusammenfassung": f"{spec.id}: {spec.titel}", "beschreibung": f"Epic zur Spezifikation {spec.datei.name}",
        "zustaendig": "", "jira_account_id": "", "prioritaet": prio["Mittel"], "story_points": None,
        "komponente": "", "labels": [spec.id.lower()], "quelle": spec.id, "sprint": "",
    })
    for story in stories:
        nummer += 1
        story_nr = nummer
        tickets.append({
            "lokale_id": story_nr, "eltern_id": epic_nr, "typ": typen["story"],
            "zusammenfassung": f"{story.id} {story.titel}", "beschreibung": beschreibung(story, spec),
            "zustaendig": name_von(story.zugewiesen, team),
            "jira_account_id": team[story.zugewiesen].jira_account_id if story.zugewiesen in team else "",
            "prioritaet": prio[story.prioritaet], "story_points": story.story_points,
            "komponente": story.komponente, "labels": [spec.id.lower(), *story.labels], "quelle": story.id,
            "sprint": story.sprint,
        })
        for aufgabe in story.aufgaben:
            nummer += 1
            tickets.append({
                "lokale_id": nummer, "eltern_id": story_nr, "typ": typen["subtask"],
                "zusammenfassung": f"{story.id} · {aufgabe.titel}",
                "beschreibung": f"Teilaufgabe zu {story.id} {story.titel}",
                "zustaendig": name_von(aufgabe.zugewiesen, team),
                "jira_account_id": team[aufgabe.zugewiesen].jira_account_id if aufgabe.zugewiesen in team else "",
                "prioritaet": prio[story.prioritaet], "story_points": aufgabe.story_points,
                "komponente": aufgabe.komponente, "labels": [spec.id.lower(), *story.labels], "quelle": story.id,
                "sprint": story.sprint,
            })
    return tickets


def schreibe_csv(pfad: Path, tickets: list[dict]) -> None:
    max_labels = max((len(t["labels"]) for t in tickets), default=1)
    kopf = ["Issue ID", "Parent", "Issue Type", "Summary", "Description", "Assignee",
            "Priority", "Story Points", "Component", "Sprint", *(["Labels"] * max_labels)]
    with pfad.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(kopf)
        for t in tickets:
            labels = t["labels"] + [""] * (max_labels - len(t["labels"]))
            w.writerow([
                t["lokale_id"], t["eltern_id"] or "", t["typ"], t["zusammenfassung"], t["beschreibung"],
                t["jira_account_id"] if t["jira_account_id"] != PLATZHALTER else "",
                t["prioritaet"], t["story_points"] or "", t["komponente"], t["sprint"], *labels,
            ])


def schreibe_uebersicht(pfad: Path, spec: Spec, stories: list[Story], team: dict[str, Entwickler],
                        sprints: dict[str, Sprint]) -> None:
    zeilen = [f"# Zuweisung {spec.id} – {spec.titel}", "",
              f"Erzeugt: {datetime.now(tz=UTC).astimezone():%d.%m.%Y %H:%M}", "",
              "| Story | Titel | SP | Sprint | Komponente | Zuständig | Teilaufgaben |",
              "|---|---|---|---|---|---|---|"]
    for s in stories:
        teil = "<br>".join(f"{a.titel} ({a.komponente}, {a.story_points} SP) → {name_von(a.zugewiesen, team) or NICHT_ZUGEWIESEN}"
                           for a in s.aufgaben) or "–"
        zeilen.append(f"| {s.id} | {s.titel} | {s.story_points} | {s.sprint} | {s.komponente} | "
                      f"{name_von(s.zugewiesen, team) or NICHT_ZUGEWIESEN} | {teil} |")
    genutzt = [n for n in sprints if any(e.last[n] for e in team.values())]
    zeilen += ["", "## Auslastung je Sprint (alle Specs zusammen)", "",
               "| Entwickler | Kompetenzen | " + " | ".join(f"{n} ({sprints[n].start:%d.%m.}–{sprints[n].ende:%d.%m.%Y})" for n in genutzt) + " |",
               "|---|---|" + "---|" * len(genutzt)]
    ueberlastet = []
    for e in team.values():
        zellen = []
        for n in genutzt:
            zu_viel = e.last[n] > e.kapazitaet_sp
            zellen.append(f"{e.last[n]} / {e.kapazitaet_sp}" + (" ⚠" if zu_viel else ""))
            if zu_viel:
                ueberlastet.append(f"{e.name} in {n}")
        zeilen.append(f"| {e.name} ({e.kuerzel}) | {', '.join(sorted(e.kompetenzen))} | " + " | ".join(zellen) + " |")
    if ueberlastet:
        zeilen += ["", f"**Hinweis:** Über Kapazität: {', '.join(ueberlastet)}. Stories in einen anderen Sprint "
                   "verschieben oder Kapazität in `config/team.toml` anpassen."]
    pfad.write_text("\n".join(zeilen) + "\n", encoding="utf-8")


def cmd_tickets(args: argparse.Namespace) -> int:
    spec_ids = gewaehlte_specs(args.spec)
    if not pruefe_alle(spec_ids):
        print("\nAbbruch: erst die FEHLER in den User Stories beheben.")
        return 1
    team = lade_team()
    sprints = lade_sprints()
    jira = lies_toml(KONFIG_DIR / "jira.toml")
    specs = {s.id: s for s in lade_specs()}
    status = lade_status()
    # Zuweisung immer über alle Specs, damit die Sprint-Last vollständig ist; geschrieben wird nur die Auswahl.
    alle_stories = {sid: lade_stories(sid) for sid in gewaehlte_specs(None)}
    for stories in alle_stories.values():
        weise_zu(stories, team)
    for spec_id in spec_ids:
        spec = specs[spec_id]
        stories = alle_stories[spec_id]
        tickets = baue_tickets(spec, stories, team, jira)
        ziel = TICKET_DIR / spec_id
        ziel.mkdir(parents=True, exist_ok=True)
        schreibe_csv(ziel / "jira-import.csv", tickets)
        (ziel / "tickets.json").write_text(json.dumps(tickets, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        schreibe_uebersicht(ziel / "zuweisung.md", spec, stories, team, sprints)
        offen = [s.id for s in stories if s.zugewiesen == NICHT_ZUGEWIESEN]
        status[spec_id] = {"hash": spec.hash, "tickets_erzeugt": datetime.now(tz=UTC).isoformat(timespec="seconds"),
                           "jira_gesendet": status.get(spec_id, {}).get("jira_gesendet", {})}
        print(f"\n{spec_id}: {len(tickets)} Tickets → {ziel.relative_to(WURZEL)}"
              + (f"  (nicht zugewiesen: {', '.join(offen)})" if offen else ""))
    speichere_status(status)
    return 0


# --------------------------------------------------------------------------
# Senden an Jira (nur mit --wirklich)
# --------------------------------------------------------------------------


def jira_payload(t: dict, jira: dict, eltern_key: str | None) -> dict:
    felder: dict = {
        "project": {"key": jira["projekt_key"]},
        "issuetype": {"name": t["typ"]},
        "summary": t["zusammenfassung"],
        "description": t["beschreibung"],
        "labels": [lbl.replace(" ", "-") for lbl in t["labels"]],
    }
    if t["prioritaet"]:
        felder["priority"] = {"name": t["prioritaet"]}
    if t["jira_account_id"] and t["jira_account_id"] != PLATZHALTER:
        felder["assignee"] = {"accountId": t["jira_account_id"]}
    if eltern_key:
        felder["parent"] = {"key": eltern_key}
    sp_feld = jira.get("story_points_feld", "")
    if t["story_points"] and sp_feld and sp_feld != PLATZHALTER:
        felder[sp_feld] = t["story_points"]
    if t["komponente"] and jira.get("komponenten_uebertragen", False):
        felder["components"] = [{"name": t["komponente"]}]
    return {"fields": felder}


def sende(url: str, payload: dict, auth: str) -> str:
    if not url.startswith("https://"):
        raise PipelineError(f"basis_url muss mit https:// beginnen, ist aber {url!r}")
    anfrage = urllib.request.Request(  # noqa: S310 -- Schema oben auf https:// geprüft
        url, data=json.dumps(payload).encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json", "Accept": "application/json", "Authorization": f"Basic {auth}"},
    )
    try:
        with urllib.request.urlopen(anfrage, timeout=30) as antwort:  # noqa: S310 -- Schema oben auf https:// geprüft
            return json.load(antwort)["key"]
    except urllib.error.HTTPError as err:
        text = err.read().decode("utf-8", errors="replace")
        raise PipelineError(f"Jira antwortet {err.code}: {text}") from err


# --------------------------------------------------------------------------
# Mock-Jira: lokale Ablage statt echter Instanz (jira.toml: modus = "mock")
# --------------------------------------------------------------------------


def lade_mock() -> list[dict]:
    pfad = MOCK_DIR / "issues.json"
    if not pfad.exists():
        return []
    return json.loads(pfad.read_text(encoding="utf-8"))


def naechster_mock_key(issues: list[dict], projekt: str) -> str:
    nummern = [int(i["key"].rsplit("-", 1)[1]) for i in issues]
    return f"{projekt}-{max(nummern, default=0) + 1}"


def schreibe_mock_board(issues: list[dict], jira: dict) -> Path:
    """Einfache Jira-ähnliche Board-Ansicht: eine Spalte je zuständiger Person."""
    spalten: dict[str, list[dict]] = defaultdict(list)
    for issue in issues:
        spalten[issue["zustaendig"] or NICHT_ZUGEWIESEN].append(issue)
    hat_kinder = {i["eltern"] for i in issues if i["eltern"]}
    farbe = {"Epic": "#6b4fbb", "Story": "#2e7d32"}
    karten_html = []
    for person, liste in spalten.items():
        # Last zählt nur, was tatsächlich bearbeitet wird: Blätter (Sub-Tasks, Stories ohne Sub-Tasks).
        sp = sum(i["story_points"] or 0 for i in liste if i["key"] not in hat_kinder)
        karten = []
        for i in liste:
            eltern = f"<span>↑ {escape(i['eltern'])}</span>" if i["eltern"] else ""
            if i.get("sprint"):
                eltern += f"<span>{escape(i['sprint'])}</span>"
            karten.append(
                f'<article class="karte" style="border-left-color:{farbe.get(i["typ"], "#0277bd")}">'
                f'<div class="kopf"><b>{escape(i["key"])}</b><span>{escape(i["typ"])}</span></div>'
                f'<p>{escape(i["zusammenfassung"])}</p>'
                f'<div class="fuss"><span>{escape(i["status"])}</span><span>{escape(i["prioritaet"])}</span>'
                f'<span>{i["story_points"] or "–"} SP</span>{eltern}</div></article>'
            )
        karten = "".join(karten)
        karten_html.append(f'<section class="spalte"><h2>{escape(person)} <small>{sp} SP</small></h2>{karten}</section>')
    seite = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Mock-Jira {escape(jira['projekt_key'])}</title>
<style>
body{{font-family:system-ui,sans-serif;margin:0;background:#f4f5f7;color:#172b4d}}
header{{background:#0747a6;color:#fff;padding:12px 20px}} header p{{margin:4px 0 0;opacity:.85;font-size:.9rem}}
main{{display:flex;gap:12px;padding:16px;overflow-x:auto;align-items:flex-start}}
.spalte{{background:#ebecf0;border-radius:6px;padding:8px;min-width:260px;max-width:300px}}
.spalte h2{{font-size:.95rem;margin:4px 4px 8px}} .spalte small{{font-weight:400;color:#5e6c84}}
.karte{{background:#fff;border-radius:4px;border-left:4px solid;padding:8px;margin-bottom:8px;box-shadow:0 1px 2px #0002}}
.karte p{{margin:6px 0;font-size:.9rem}} .kopf,.fuss{{display:flex;gap:8px;font-size:.78rem;color:#5e6c84;flex-wrap:wrap}}
.kopf{{justify-content:space-between}}
</style></head><body>
<header><b>Mock-Jira · Projekt {escape(jira['projekt_key'])}</b>
<p>Simulation – keine echte Jira-Instanz. {len(issues)} Vorgänge, Stand {datetime.now(tz=UTC).astimezone():%d.%m.%Y %H:%M}</p></header>
<main>{''.join(karten_html)}</main></body></html>
"""
    pfad = MOCK_DIR / "board.html"
    pfad.write_text(seite, encoding="utf-8")
    return pfad


def sende_an_mock(spec_id: str, tickets: list[dict], gesendet: dict[str, str], status: dict, jira: dict) -> None:
    MOCK_DIR.mkdir(exist_ok=True)
    issues = lade_mock()
    nach_key = {i["key"]: i for i in issues}
    jetzt = datetime.now(tz=UTC).isoformat(timespec="seconds")
    for t in tickets:  # Eltern stehen vor Kindern
        lid = str(t["lokale_id"])
        eltern_key = gesendet.get(str(t["eltern_id"])) if t["eltern_id"] else None
        felder = {
            "typ": t["typ"], "zusammenfassung": t["zusammenfassung"], "zustaendig": t["zustaendig"],
            "prioritaet": t["prioritaet"], "story_points": t["story_points"], "sprint": t["sprint"],
            "eltern": eltern_key, "rest_payload": jira_payload(t, jira, eltern_key),  # so ginge es an die echte API
        }
        vorhanden = nach_key.get(gesendet.get(lid, ""))
        if vorhanden is not None:  # entspricht PUT /issue/{key}
            geaendert = [k for k, v in felder.items() if vorhanden.get(k) != v]  # rest_payload enthält die Beschreibung
            if geaendert:
                vorhanden.update(felder, aktualisiert=jetzt)
                print(f"[mock] aktualisiert: {vorhanden['key']}  ({', '.join(geaendert)})")
            continue
        key = naechster_mock_key(issues, jira["projekt_key"])
        neu = {"key": key, "spec": spec_id, "status": "Zu erledigen", "angelegt": jetzt, **felder}
        issues.append(neu)
        nach_key[key] = neu
        gesendet[lid] = key
        print(f"[mock] angelegt: {key}  {t['zusammenfassung']}  → {t['zustaendig'] or '-'}")
    (MOCK_DIR / "issues.json").write_text(json.dumps(issues, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    speichere_status(status)
    board = schreibe_mock_board(issues, jira)
    print(f"\nBoard: {board.relative_to(WURZEL)}")


def cmd_senden(args: argparse.Namespace) -> int:
    jira = lies_toml(KONFIG_DIR / "jira.toml")
    pfad = TICKET_DIR / args.spec / "tickets.json"
    if not pfad.exists():
        raise PipelineError(f"Erst 'tickets {args.spec}' ausführen ({pfad.relative_to(WURZEL)} fehlt).")
    tickets = json.loads(pfad.read_text(encoding="utf-8"))
    status = lade_status()
    gesendet: dict[str, str] = status.setdefault(args.spec, {}).setdefault("jira_gesendet", {})

    if jira.get("modus", "mock") == "mock":
        sende_an_mock(args.spec, tickets, gesendet, status, jira)
        return 0

    if not args.wirklich:
        print(f"PROBELAUF – nichts wird gesendet. Ziel: {jira['basis_url']} Projekt {jira['projekt_key']}\n")
        for t in tickets:
            schon = gesendet.get(str(t["lokale_id"]))
            hinweis = f"  [bereits angelegt: {schon}]" if schon else ""
            print(f"{t['typ']:9} {t['zusammenfassung'][:60]:60} → {t['zustaendig'] or '-'}{hinweis}")
        print("\nZum echten Anlegen: --wirklich anhängen (nach Freigabe).")
        return 0

    fehlend = [k for k in ("basis_url", "projekt_key") if PLATZHALTER in str(jira.get(k, PLATZHALTER))]
    if fehlend:
        raise PipelineError(f"jira.toml: Platzhalter noch nicht ersetzt: {', '.join(fehlend)}")
    email, token = os.environ.get("JIRA_EMAIL"), os.environ.get("JIRA_API_TOKEN")
    if not email or not token:
        raise PipelineError("Umgebungsvariablen JIRA_EMAIL und JIRA_API_TOKEN setzen (Token nie in Dateien speichern).")
    auth = base64.b64encode(f"{email}:{token}".encode()).decode()
    url = jira["basis_url"].rstrip("/") + "/rest/api/2/issue"

    for t in tickets:  # Reihenfolge garantiert: Eltern stehen vor Kindern
        lid = str(t["lokale_id"])
        if lid in gesendet:
            continue
        eltern_key = gesendet.get(str(t["eltern_id"])) if t["eltern_id"] else None
        key = sende(url, jira_payload(t, jira, eltern_key), auth)
        gesendet[lid] = key
        speichere_status(status)  # nach jedem Ticket, damit ein Abbruch keine Dubletten erzeugt
        print(f"angelegt: {key}  {t['zusammenfassung']}")
    return 0


# --------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Specs → User Stories → Jira-Tickets")
    sub = parser.add_subparsers(dest="befehl", required=True)
    sub.add_parser("status", help="neue/geänderte Specs anzeigen").set_defaults(fn=cmd_status)
    p = sub.add_parser("pruefen", help="User Stories prüfen")
    p.add_argument("spec", nargs="?")
    p.set_defaults(fn=cmd_pruefen)
    p = sub.add_parser("tickets", help="Jira-CSV/JSON und Zuweisung erzeugen")
    p.add_argument("spec", nargs="?")
    p.set_defaults(fn=cmd_tickets)
    p = sub.add_parser("senden", help="Tickets an Jira senden (Standard: Probelauf)")
    p.add_argument("spec")
    p.add_argument("--wirklich", action="store_true", help="tatsächlich in Jira anlegen")
    p.set_defaults(fn=cmd_senden)
    args = parser.parse_args()
    try:
        return args.fn(args)
    except PipelineError as err:
        print(f"Fehler: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
