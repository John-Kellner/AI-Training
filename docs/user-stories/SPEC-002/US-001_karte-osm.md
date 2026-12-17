+++
id = "US-001"
spec = "SPEC-002"
titel = "Einsatz auf echter Karte mit Geozonen planen"
prioritaet = "Hoch"
story_points = 8
sprint = "Sprint 1"
komponente = "frontend"
labels = ["karte", "geozonen"]
anforderungen = ["A1"]

[[aufgaben]]
titel = "OpenStreetMap-Karte mit Zoom, Verschieben und Zeichenwerkzeug"
komponente = "frontend"
story_points = 3

[[aufgaben]]
titel = "Geozonen-Overlay mit Legende und Ein-/Ausblenden"
komponente = "daten"
story_points = 3

[[aufgaben]]
titel = "Route/Fläche als WGS84-Koordinaten speichern"
komponente = "backend"
story_points = 2
+++

## User Story
Als **Fernpilotin** möchte ich **Route und Einsatzfläche auf einer echten Karte mit eingeblendeten Geozonen planen**, damit **die Planung der tatsächlichen Lage im Gelände entspricht**.

## Akzeptanzkriterien
- **AK1:** Gegeben die Einsatzplanung ist geöffnet, wenn die Karte lädt, dann erscheinen innerhalb von 3 Sekunden OpenStreetMap-Kacheln mit dem Hinweis „© OpenStreetMap-Mitwirkende“.
- **AK2:** Gegeben das Geozonen-Overlay ist eingeschaltet, wenn ich in ein Gebiet mit Kontrollzone zoome, dann ist die Zone farbig markiert (Kontrast ≥ 3:1 zur Karte) und mit Zonentyp und Namen in der Legende benannt.
- **AK3:** Gegeben eine gezeichnete Route, wenn ich speichere und neu lade, dann liegen alle Punkte mit denselben WGS84-Koordinaten (6 Nachkommastellen) wieder auf der Karte.
- **AK4:** Gegeben ich bediene nur mit der Tastatur, wenn ich die Karte verschiebe und Punkte setze, dann gelingt das mit Pfeiltasten (Verschieben), +/− (Zoom) und Enter (Punkt setzen) ohne Maus, mit Fokusrahmen ≥ 2 px.

## Hinweise
Baut auf SPEC-001 US-001 auf. Kartenkacheln für Offline-Betrieb siehe US-003.
