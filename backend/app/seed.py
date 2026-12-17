"""Spielt Seed-Daten aus einer JSON-Datei ein (Standard: seed/testdaten.json, erfundene Testwerte E-016).

Aufruf aus backend/:  python -m app.seed [pfad.json]
Verbindung aus DATABASE_URL. Idempotent: Vorhandene Einträge (nach fachlichem Schlüssel) bleiben unverändert.
Alle eingespielten Zeilen tragen ist_testwert=true. Die Werte stehen nur in der JSON-Datei, nicht im Code.
"""
from __future__ import annotations

import calendar
import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import engine_erstellen, session_factory
from app.models import (
    Akku,
    Checkliste,
    Checklistenpunkt,
    Drohne,
    DrohnenProfil,
    Pilot,
    PilotQualifikation,
    ProfilQualifikation,
    Qualifikationsart,
    Wartungsintervall,
)
from app.models.typen import Bauart, ChecklistenTyp, WartungsObjekt

STANDARD_DATEI = Path(__file__).resolve().parent.parent / "seed" / "testdaten.json"


def _plus_monate(d: date, monate: int) -> date:
    jahr, monat = divmod(d.month - 1 + monate, 12)
    jahr += d.year
    monat += 1
    return date(jahr, monat, min(d.day, calendar.monthrange(jahr, monat)[1]))


def _dez(wert: Any) -> Decimal | None:
    return None if wert is None else Decimal(str(wert))


def einspielen(session: Session, daten: dict[str, Any]) -> dict[str, int]:
    """Legt fehlende Einträge an und gibt die Zahl neu angelegter Zeilen je Art zurück."""
    neu = {"qualifikationsart": 0, "drohnenprofil": 0, "drohne": 0, "akku": 0, "pilot": 0, "checkliste": 0}

    arten: dict[str, Qualifikationsart] = {}
    for q in daten["qualifikationsarten"]:
        art = session.scalar(select(Qualifikationsart).filter_by(bezeichnung=q["bezeichnung"]))
        if art is None:
            art = Qualifikationsart(**q, ist_testwert=True)
            session.add(art)
            neu["qualifikationsart"] += 1
        arten[q["bezeichnung"]] = art

    inbetrieb = date.fromisoformat(daten["inbetriebnahme"])
    profile: dict[str, DrohnenProfil] = {}
    for p in daten["drohnenprofile"]:
        profil = session.scalar(select(DrohnenProfil).filter_by(bezeichnung=p["bezeichnung"]))
        if profil is None:
            profil = DrohnenProfil(
                bezeichnung=p["bezeichnung"],
                bauart=Bauart(p["bauart"]),
                wechselakkus=p["wechselakkus"],
                akkus_je_drohne=p["akkus_je_drohne"],
                wind_max_kmh=_dez(p["wind_max_kmh"]),
                boeen_max_kmh=_dez(p["boeen_max_kmh"]),
                niederschlag_max_mm_h=_dez(p["niederschlag_max_mm_h"]),
                temperatur_min_c=_dez(p["temperatur_min_c"]),
                temperatur_max_c=_dez(p["temperatur_max_c"]),
                sicht_min_km=_dez(p["sicht_min_km"]),
                ist_testwert=True,
            )
            profil.wartungsintervalle = [
                Wartungsintervall(
                    objekt=WartungsObjekt(w["objekt"]),
                    flugstunden=_dez(w["flugstunden"]),
                    zyklen=w["zyklen"],
                    monate=w["monate"],
                    ist_testwert=True,
                )
                for w in daten["wartungsintervalle_alle_profile"]
            ]
            profil.qualifikationen = [
                ProfilQualifikation(qualifikationsart=arten[b], ist_testwert=True) for b in p["qualifikationen"]
            ]
            session.add(profil)
            neu["drohnenprofil"] += 1
        profile[p["bezeichnung"]] = profil

        for nr in range(1, p["anzahl_drohnen"] + 1):
            kennung = f"{p['bezeichnung']}-{nr:02d}"
            if session.scalar(select(Drohne).filter_by(kennung=kennung)) is not None:
                continue
            drohne = Drohne(kennung=kennung, profil=profil, in_betrieb_seit=inbetrieb, ist_testwert=True)
            session.add(drohne)
            neu["drohne"] += 1
            for a in range(1, (p["akkus_je_drohne"] or 0) + 1):
                session.add(
                    Akku(kennung=f"{kennung}-A{a}", drohne=drohne, in_betrieb_seit=inbetrieb, ist_testwert=True)
                )
                neu["akku"] += 1

    for p in daten["piloten"]:
        if session.scalar(select(Pilot).filter_by(benutzername=p["benutzername"])) is not None:
            continue
        pilot = Pilot(benutzername=p["benutzername"], anzeigename=p["anzeigename"], ist_testwert=True)
        for q in p["qualifikationen"]:
            art = arten[q["art"]]
            erworben = date.fromisoformat(q["erworben_am"])
            pilot.qualifikationen.append(
                PilotQualifikation(
                    qualifikationsart=art,
                    profil=profile[q["profil"]] if "profil" in q else None,
                    erworben_am=erworben,
                    gueltig_bis=_plus_monate(erworben, art.gueltigkeit_monate) if art.gueltigkeit_monate else None,
                    ist_testwert=True,
                )
            )
        session.add(pilot)
        neu["pilot"] += 1

    for c in daten["checklisten"]:
        if session.scalar(select(Checkliste).filter_by(name=c["name"], version=1)) is not None:
            continue
        session.add(
            Checkliste(
                name=c["name"],
                typ=ChecklistenTyp(c["typ"]),
                ist_testwert=True,
                punkte=[Checklistenpunkt(reihenfolge=i, text=t) for i, t in enumerate(c["punkte"], start=1)],
            )
        )
        neu["checkliste"] += 1

    return neu


def laden(pfad: Path = STANDARD_DATEI) -> dict[str, Any]:
    return json.loads(pfad.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    pfad = Path(argv[1]) if len(argv) > 1 else STANDARD_DATEI
    daten = laden(pfad)
    print(daten.get("_hinweis", ""))
    with session_factory(engine_erstellen())() as session, session.begin():
        neu = einspielen(session, daten)
    print("Neu angelegt:", ", ".join(f"{k}={v}" for k, v in neu.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
