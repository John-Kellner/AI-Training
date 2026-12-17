+++
id = "US-006"
spec = "SPEC-002"
titel = "Vor Nachweisfristen, Wartung und Wetterumschwung warnen"
prioritaet = "Hoch"
story_points = 8
sprint = "Sprint 2"
komponente = "backend"
labels = ["benachrichtigung"]
anforderungen = ["A5"]

[[aufgaben]]
titel = "Regeln für Nachweisfristen, Wartung und Wetterumschwung"
komponente = "backend"
story_points = 5

[[aufgaben]]
titel = "Benachrichtigungsliste und optionale Push-Meldung"
komponente = "frontend"
story_points = 3
+++

## User Story
Als **Verantwortlicher UAV-Betrieb** möchte ich **automatisch gewarnt werden, wenn Nachweise ablaufen, Wartung fällig ist oder das Wetter vor einem Einsatz umschlägt**, damit **nichts Sicherheitsrelevantes übersehen wird**.

## Akzeptanzkriterien
- **AK1:** Gegeben ein Pilotennachweis läuft in 30 Tagen ab, wenn die laufende Prüfung (mindestens täglich bis 06:00 Uhr) läuft, dann erhalten Pilot und Verantwortlicher eine Benachrichtigung; dasselbe erneut 7 Tage vorher.
- **AK2:** Gegeben ein UAV erreicht sein Wartungsintervall in Betriebsstunden, wenn die Prüfung läuft, dann erhält die Technik am selben Tag 1 Benachrichtigung mit UAV und erreichtem Intervall (z. B. „50-h-Intervall erreicht“).
- **AK3:** Gegeben ein Einsatz beginnt in höchstens 2 Stunden, wenn die aktuellen Wetterwerte die UAV-Grenzen neu überschreiten, dann wird die Pilotin innerhalb von 5 Minuten nach der Datenaktualisierung gewarnt.
- **AK4:** Gegeben Push ist abgeschaltet, wenn eine Warnung entsteht, dann erscheint sie trotzdem in der Benachrichtigungsliste und der Zähler erhöht sich um 1.

## Hinweise
Offene Frage der Spec: Push im Dienstnetz zulässig?
