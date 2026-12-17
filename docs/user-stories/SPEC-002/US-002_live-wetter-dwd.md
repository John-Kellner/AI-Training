+++
id = "US-002"
spec = "SPEC-002"
titel = "Live-Wetter vom DWD in die Prüfung übernehmen"
prioritaet = "Kritisch"
story_points = 5
sprint = "Sprint 1"
komponente = "schnittstellen"
labels = ["wetter", "dwd"]
anforderungen = ["A2"]

[[aufgaben]]
titel = "DWD-Daten über offene Schnittstelle (z. B. Bright Sky) abrufen"
komponente = "schnittstellen"
story_points = 3

[[aufgaben]]
titel = "Anzeige Zeitstempel/Quelle und Rückfall mit Warnhinweis"
komponente = "frontend"
story_points = 2
+++

## User Story
Als **Fernpilot** möchte ich **echte aktuelle Wetterwerte des DWD für Ort und Startzeit meines Einsatzes sehen**, damit **die Wetterprüfung auf realen statt simulierten Daten beruht**.

## Akzeptanzkriterien
- **AK1:** Gegeben ein Einsatz mit Ort und Startzeit, wenn die Wetterprüfung läuft, dann werden Wind, Böen, Sicht und Niederschlag der nächsten DWD-Station live geladen und mit Zeitstempel (nicht älter als 60 Minuten) und Quelle „DWD“ angezeigt.
- **AK2:** Gegeben die DWD-Schnittstelle antwortet nicht innerhalb von 5 Sekunden, wenn die Prüfung läuft, dann werden die zuletzt geladenen Werte mit Alter und deutlicher Warnung angezeigt.
- **AK3:** Gegeben es liegen keine Werte vor, wenn die Prüfung läuft, dann wird kein Ergebnis „fliegbar“ angezeigt.

## Hinweise
Offene Frage der Spec: zulässiger Zugriffsweg im Dienstnetz (direkt oder Proxy).
