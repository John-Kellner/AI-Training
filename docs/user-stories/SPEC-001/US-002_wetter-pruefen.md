+++
id = "US-002"
spec = "SPEC-001"
titel = "Wetter gegen die Grenzen des UAV prüfen"
prioritaet = "Kritisch"
story_points = 8
sprint = "Sprint 1"
komponente = "backend"
labels = ["einsatzplanung", "wetter", "dwd"]
anforderungen = ["A2"]

[[aufgaben]]
titel = "DWD-Schnittstelle anbinden (Station, Startzeit)"
komponente = "schnittstellen"
story_points = 3

[[aufgaben]]
titel = "Prüflogik Wind/Böen/Sicht/Gegenwind gegen UAV-Parameter"
komponente = "backend"
story_points = 3

[[aufgaben]]
titel = "Ergebnisanzeige mit Ampel und Begründungen"
komponente = "frontend"
story_points = 2
+++

## User Story
Als **Fernpilot** möchte ich **das Wetter zur Startzeit automatisch gegen die Grenzen meines UAV prüfen lassen**, damit **ich nicht fliegbare Einsätze vor der Anfahrt erkenne**.

## Akzeptanzkriterien
- **AK1:** Gegeben ein Einsatz mit Startzeit und UAV, wenn die Prüfung läuft, dann werden Wind (m/s), Böen (m/s), Sicht (km) und Niederschlag (mm/h) der nächstgelegenen DWD-Station innerhalb von 3 Sekunden angezeigt.
- **AK2:** Gegeben Böen über der Windgrenze des UAV, wenn die Prüfung läuft, dann ist das Ergebnis „Flug nicht möglich“ mit dem überschrittenen Wert als Begründung.
- **AK3:** Gegeben Gegenwind größer als die Reisegeschwindigkeit auf einem Abschnitt, wenn die Prüfung läuft, dann wird genau dieser Abschnitt rot und mit „nicht fliegbar“ markiert.
- **AK4:** Gegeben die DWD-Schnittstelle ist deaktiviert, wenn ich die Planung öffne, dann erscheint ein Warnhinweis und es wird kein Ergebnis „fliegbar“ angezeigt.

## Hinweise
Böenwerte sind als Grenzwert anzuwenden (Betriebshandbuch Kap. 4.2, siehe Prototyp).
