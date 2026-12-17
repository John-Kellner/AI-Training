+++
id = "US-004"
spec = "SPEC-002"
titel = "Offline-Änderungen abgleichen und Konflikte zeigen"
prioritaet = "Hoch"
story_points = 8
sprint = "Sprint 2"
komponente = "backend"
labels = ["pwa", "offline", "sync"]
anforderungen = ["A3"]

[[aufgaben]]
titel = "Lokale Änderungswarteschlange (IndexedDB) mit Statusanzeige"
komponente = "frontend"
story_points = 3

[[aufgaben]]
titel = "Abgleich mit Konflikterkennung je Datensatz"
komponente = "backend"
story_points = 5
+++

## User Story
Als **Fernpilot** möchte ich **offline erfasste Änderungen automatisch abgleichen lassen, sobald wieder Netz da ist**, damit **keine Eingabe aus dem Feld verloren geht**.

## Akzeptanzkriterien
- **AK1:** Gegeben ich habe offline eine Checkliste abgehakt, wenn die Verbindung zurückkommt, dann wird die Änderung innerhalb von 30 Sekunden ohne mein Zutun übertragen und die Anzeige „3 Änderungen ausstehend“ geht auf 0.
- **AK2:** Gegeben derselbe Einsatz wurde online von jemand anderem geändert, wenn mein Abgleich läuft, dann wird ein Konflikt mit beiden Ständen angezeigt und nichts still überschrieben.
- **AK3:** Gegeben ein Abgleich, wenn er abgeschlossen ist, dann stehen alle übertragenen Änderungen mit ursprünglichem Zeitpunkt im Audit-Log.
