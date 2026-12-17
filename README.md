# BeAr – UAV-Einsatzplattform (Vibe-Coding FB)

Klick-Prototypen einer UAV-Einsatzplattform und eine Pipeline, die aus Spezifikationen
User Stories und (gemockte) Jira-Tickets erzeugt. Alle Personen und Daten sind fiktiv.

## Aufbau

```
apps/
  v1/ v2/ v3/          Klick-Prototypen als einzelne HTML-Datei (index.html direkt öffnen)
  v4/                  PWA mit Karte, Live-Wetter, Offline-Betrieb (start-server.cmd, siehe apps/v4/README.md)
docs/
  specs/               Spezifikationen SPEC-NNN
  user-stories/        User Stories je Spec, SMART-Prüfberichte, Abnahme-Lückenliste
  jira-tickets/        erzeugte Tickets je Spec (CSV, JSON, Zuweisung)
jira-mock/             Mock-Jira: issues.json und board.html
templates/             Vorlagen für Spec und User Story
config/                Team, Sprints, Jira-Einstellungen (TOML)
tools/                 pipeline.py und status.json
.claude/commands/      Claude-Befehl /specs-verarbeiten
CLAUDE.md              Arbeitsanweisung für Claude
```

## Prototyp v4 starten

`apps/v4/start-server.cmd` doppelklicken (braucht Python). Der Prototyp öffnet sich unter
http://localhost:8080/index.html. Ohne Server `apps/v4/index.html` direkt öffnen; dann fehlen nur
Installation und Offline-Betrieb.

## Von der Spezifikation zum Jira-Ticket

```
docs/specs/SPEC-001_….md      ← neue Spec hier ablegen (Vorlage: templates/spezifikation.md)
        │  Claude: /specs-verarbeiten
        ▼
docs/user-stories/SPEC-001/US-001_….md  ← User Stories mit Akzeptanzkriterien (Gegeben/Wenn/Dann)
        │  python tools/pipeline.py tickets
        ▼
docs/jira-tickets/SPEC-001/
   jira-import.csv   ← Epic → Stories → Sub-Tasks, für den Jira-CSV-Import
   tickets.json      ← dieselben Tickets für die REST-API
   zuweisung.md      ← wer bekommt was, Auslastung je Programmierer
        │  python tools/pipeline.py senden SPEC-001
        ▼
jira-mock/        ← Mock-Jira: issues.json (UAV-1 …) und board.html (Spalte je Programmierer)
```

**Zuweisung:** `config/team.toml` legt je Programmierer Kompetenzen (z. B. frontend, backend)
und Kapazität fest. Jede Teilaufgabe geht an die passende Person mit der geringsten Auslastung,
die Story an die Person mit der größten Teilaufgabe; `zustaendig = "jfi"` erzwingt eine Person.

**Befehle** (Python 3.11+, keine Zusatzpakete):

| Befehl | Wirkung |
|---|---|
| `python tools/pipeline.py status` | neue/geänderte Specs anzeigen |
| `python tools/pipeline.py pruefen` | Stories auf Format, Akzeptanzkriterien, SP, Komponenten prüfen |
| `python tools/pipeline.py tickets` | Tickets + Zuweisung erzeugen |
| `python tools/pipeline.py senden SPEC-001` | Tickets im Mock-Jira anlegen, Board aktualisieren |

Beispiel: `SPEC-001` (Einsatzplanung) ist aus `apps/v1/index.html` abgeleitet und komplett durchgelaufen.
Jira ist bewusst nur gemockt (`modus = "mock"` in `config/jira.toml`), das Team ist fiktiv.
Eine echte Anbindung ist vorbereitet (`modus = "echt"`), aber nicht aktiv.
