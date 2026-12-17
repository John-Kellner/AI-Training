+++
id = "US-001"
spec = "SPEC-001"
titel = "Route oder Einsatzfläche auf der Karte einzeichnen"
prioritaet = "Hoch"
story_points = 5
sprint = "Sprint 1"
komponente = "frontend"
labels = ["einsatzplanung", "karte"]
anforderungen = ["A1"]

[[aufgaben]]
titel = "Kartenwerkzeug Linie/Fläche mit Tastaturbedienung"
komponente = "frontend"
story_points = 3

[[aufgaben]]
titel = "Geometrie speichern und laden (API)"
komponente = "backend"
story_points = 2
+++

## User Story
Als **Fernpilotin** möchte ich **eine Route oder ein Einsatzgebiet direkt auf der Karte einzeichnen**, damit **alle weiteren Prüfungen auf der tatsächlichen Flugstrecke beruhen**.

## Akzeptanzkriterien
- **AK1:** Gegeben ein neuer Einsatz, wenn ich den Modus „Route“ wähle und mindestens zwei Punkte setze, dann wird die Linie angezeigt und die Streckenlänge in km ausgegeben.
- **AK2:** Gegeben ein neuer Einsatz, wenn ich den Modus „Fläche“ wähle und mindestens drei Punkte setze, dann wird die Fläche geschlossen dargestellt und ihre Größe in km² angezeigt.
- **AK3:** Gegeben eine gezeichnete Geometrie, wenn ich speichere und die Seite neu lade, dann ist dieselbe Geometrie mit allen Punkten (Abweichung 0 m) wieder sichtbar.
- **AK4:** Gegeben ich bediene nur mit der Tastatur, wenn ich Punkte setze oder entferne, dann gelingen alle Zeichenfunktionen mit Tab, Pfeiltasten, Enter und Entf ohne Maus, und der Fokusrahmen ist mindestens 2 px breit mit Kontrast ≥ 3:1.

## Hinweise
Im Prototyp unter „Einsatzplanung → Route oder Fläche einzeichnen“.
