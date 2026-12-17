+++
id = "US-001"                 # fortlaufend je Spec
spec = "SPEC-000"
titel = "Kurzer Titel in Verbform"
prioritaet = "Hoch"           # Kritisch | Hoch | Mittel | Niedrig
story_points = 3              # 1, 2, 3, 5, 8, 13
sprint = "Sprint 1"           # aus config/sprints.toml (SMART: terminiert)
komponente = "frontend"       # muss in team.toml unter kompetenzen vorkommen
labels = ["thema"]
anforderungen = ["A1"]        # Bezug zur Spec
# zustaendig = "lkr"         # optional: feste Zuweisung statt automatisch

# Optional: Teilaufgaben für mehrere Programmierer (werden Jira-Sub-Tasks)
[[aufgaben]]
titel = "Oberfläche umsetzen"
komponente = "frontend"
story_points = 2

[[aufgaben]]
titel = "API-Endpunkt bereitstellen"
komponente = "backend"
story_points = 1
+++

## User Story
Als **Rolle** möchte ich **Funktion**, damit **Nutzen**.

## Akzeptanzkriterien
- **AK1:** Gegeben …, wenn …, dann …
- **AK2:** Gegeben …, wenn …, dann …

## Hinweise
Abhängigkeiten, Randfälle, Bezug zum Prototyp.
