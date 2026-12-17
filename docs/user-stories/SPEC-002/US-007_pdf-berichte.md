+++
id = "US-007"
spec = "SPEC-002"
titel = "Flugbuch- und Einsatzberichte als PDF erzeugen"
prioritaet = "Mittel"
story_points = 5
sprint = "Sprint 3"
komponente = "backend"
labels = ["berichte", "pdf"]
anforderungen = ["A6"]

[[aufgaben]]
titel = "PDF-Erzeugung mit Kopfzeile, Seitenzahlen, Erstellungsvermerk"
komponente = "backend"
story_points = 3

[[aufgaben]]
titel = "Berichtsdialog mit Zeitraum- und Typfilter"
komponente = "frontend"
story_points = 2
+++

## User Story
Als **Prüfer** möchte ich **Flugbuch- und Einsatzberichte per Knopfdruck als PDF erhalten**, damit **ich Prüfungen ohne manuelles Zusammenstellen durchführen kann**.

## Akzeptanzkriterien
- **AK1:** Gegeben Flüge im Zeitraum 01.11.–30.11., wenn ich den Flugbuchbericht für diesen Zeitraum erzeuge, dann enthält das PDF genau diese Flüge mit Summe der Flugzeit und liegt bei bis zu 500 Flügen nach höchstens 10 Sekunden vor.
- **AK2:** Gegeben ein erzeugter Bericht, wenn ich ihn öffne, dann hat jede Seite Kopfzeile, Seitenzahl „Seite x von y“ und Ersteller mit Zeitpunkt.
- **AK3:** Gegeben im Zeitraum gibt es keine Flüge, wenn ich den Bericht erzeuge, dann erhalte ich einen Hinweis statt eines leeren PDF.
