# Vibe-Coding FB – Arbeitsanweisung für Claude

Antworte auf Deutsch. Dieser Ordner hat eine Pipeline:
**Spezifikation → User Stories mit Akzeptanzkriterien → Jira-Tickets mit Zuweisung an Programmierer.**

## Ordner

| Ordner | Inhalt | Wer schreibt |
|---|---|---|
| `docs/specs/` | Specs `SPEC-NNN_kurzname.md` nach `templates/spezifikation.md` | Mensch |
| `docs/user-stories/SPEC-NNN/` | je Story eine Datei `US-NNN_kurzname.md` nach `templates/user-story.md` | Claude |
| `docs/jira-tickets/SPEC-NNN/` | `jira-import.csv`, `tickets.json`, `zuweisung.md` | Skript |
| `config/` | `team.toml` (Programmierer, Kompetenzen, Kapazität), `jira.toml` (Mock-Jira), `sprints.toml` (Sprints mit Terminen) | Mensch |
| `tools/` | `pipeline.py`, `status.json` (verarbeitete Specs) | Skript |
| `jira-mock/` | `issues.json`, `board.html` (Mock-Jira) | Skript |
| `apps/v1/` … `apps/v4/` | Klick-Prototypen der UAV-Plattform; v4 ist eine PWA (`apps/v4/start-server.cmd`) | Claude |

Alle Befehle laufen aus dem Repo-Wurzelordner. Das Repo liegt auf GitHub im Branch `BeAr` von `John-Kellner/AI-Training` (öffentlich – keine echten Daten oder Zugangsdaten committen).

## Ablauf „neue Specs verarbeiten“ (auch per `/specs-verarbeiten`)

1. `python tools/pipeline.py status` – zeigt Specs mit **NEU** oder **GEÄNDERT**.
2. Für jede solche Spec die Spec ganz lesen und User Stories schreiben:
   - eine Datei je Story in `docs/user-stories/SPEC-NNN/`, Format exakt wie `templates/user-story.md` (TOML-Frontmatter zwischen `+++`)
   - Satz „Als **Rolle** möchte ich **…**, damit **…**.“ – Rollen aus der Spec
   - 2–5 Akzeptanzkriterien, jedes im Format „Gegeben …, wenn …, dann …“, prüfbar und mit konkreten Werten
   - INVEST: unabhängig, klein genug (≤ 8 SP, sonst teilen), jede Anforderung `A…` der Spec durch mindestens eine Story abgedeckt (`anforderungen = [...]`)
   - `komponente` und Teilaufgaben (`[[aufgaben]]`) nur mit Werten aus `kompetenzen` in `config/team.toml`; Teilaufgaben anlegen, wenn mehrere Fachrichtungen beteiligt sind
   - bei **GEÄNDERT**: bestehende Stories anpassen statt neu nummerieren; entfallene Stories nicht löschen, sondern Ben fragen
   - Offene Fragen der Spec in `## Hinweise` der betroffenen Story vermerken
   - **SMART** (Bens Vorgabe): keine vagen Begriffe (schnell, sofort, rechtzeitig, intuitiv, unterstützter …);
     jedes AK mit prüfbarem Wert (Zeit, Anzahl, Grenzwert, exakter UI-Text in „…“); `sprint = "Sprint N"`
     aus `config/sprints.toml` setzen; technische Machbarkeit kritisch prüfen und Risiken in `## Hinweise`
3. `python tools/pipeline.py pruefen SPEC-NNN` – Format- und SMART-Prüfung; Fehler beheben, bis alles `ok` ist.
   Schreibt `docs/user-stories/SPEC-NNN/_smart-pruefung.md`. Die Automatik ist eine Heuristik: zusätzlich selbst auf
   fachliche Messbarkeit und Erreichbarkeit lesen.
4. `python tools/pipeline.py tickets SPEC-NNN` – erzeugt CSV/JSON und `zuweisung.md` (Auslastung je Sprint).
   Steht dort „⚠“, Stories in einen anderen Sprint schieben.
5. Ben `zuweisung.md` zeigen und kurz zusammenfassen (Stories, SP, Sprints, wer was bekommt, nicht zugewiesene).

## Jira ist gemockt (Bens Vorgabe vom 17.12.2026)

- `config/jira.toml` steht auf `modus = "mock"`. Dann legt `python tools/pipeline.py senden SPEC-NNN`
  die Tickets nur lokal an: `jira-mock/issues.json` (Keys `UAV-1` …, inkl. REST-Payload) und `jira-mock/board.html`
  (Board mit einer Spalte je Programmierer). Das darf jederzeit laufen; als Schritt 6 des Ablaufs ausführen und das Board verlinken.
- Das Team in `config/team.toml` ist fiktiv (Mock-Personen, `mock-acc-…`).
- Keine echte Jira-Anbindung einrichten, solange Ben das nicht ausdrücklich will.

### Falls später echt (`modus = "echt"`)

- `senden SPEC-NNN` ist dann ein Probelauf; `--wirklich` **nur**, wenn Ben es für genau diese Spec freigegeben hat. Zugangsdaten kommen aus `JIRA_EMAIL` / `JIRA_API_TOKEN`; niemals Tokens in Dateien schreiben oder erfragen.
- Alternative ohne API: Ben importiert `jira-import.csv` selbst (Jira → Einstellungen → System → Externer Systemimport → CSV; Spalte `Parent` auf „Parent“, `Issue ID` auf „Issue ID“ abbilden).
- Bereits angelegte Tickets stehen in `tools/status.json` und werden nicht doppelt angelegt.
