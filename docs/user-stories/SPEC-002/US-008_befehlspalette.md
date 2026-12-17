+++
id = "US-008"
spec = "SPEC-002"
titel = "Mit Strg+K suchen und Aktionen auslösen"
prioritaet = "Mittel"
story_points = 5
sprint = "Sprint 2"
komponente = "frontend"
labels = ["bedienung", "tastatur"]
anforderungen = ["A7"]

[[aufgaben]]
titel = "Befehlspalette mit Tastatursteuerung"
komponente = "frontend"
story_points = 3

[[aufgaben]]
titel = "Suchindex über Einsätze/UAV/Personen mit Rechteprüfung"
komponente = "sicherheit"
story_points = 2
+++

## User Story
Als **Verantwortlicher UAV-Betrieb** möchte ich **mit Strg+K Einsätze, UAV und Personen finden und direkt Aktionen auslösen**, damit **ich jede Ansicht und Aktion mit höchstens 3 Tastendrücken nach dem Suchbegriff erreiche**.

## Akzeptanzkriterien
- **AK1:** Gegeben eine beliebige Ansicht, wenn ich Strg+K drücke, dann öffnet sich die Palette innerhalb von 200 ms mit Fokus im Suchfeld.
- **AK2:** Gegeben ich tippe „DJI“, wenn Treffer existieren, dann erscheinen passende UAV innerhalb von 300 ms, und Enter öffnet den markierten Treffer.
- **AK3:** Gegeben meiner Rolle fehlt das Recht auf eine Ansicht, wenn ich suche, dann erscheinen keine Inhalte und Aktionen dieser Ansicht in den Treffern.
- **AK4:** Gegeben die Palette ist offen, wenn ich Esc drücke, dann schließt sie und der Fokus liegt wieder auf genau dem Element, das vor Strg+K fokussiert war.
