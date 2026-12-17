+++
id = "US-003"
spec = "SPEC-002"
titel = "Prototyp als App installieren und offline öffnen"
prioritaet = "Hoch"
story_points = 5
sprint = "Sprint 2"
komponente = "frontend"
labels = ["pwa", "offline"]
anforderungen = ["A3"]

[[aufgaben]]
titel = "Web-App-Manifest und Service Worker für die App-Shell"
komponente = "frontend"
story_points = 3

[[aufgaben]]
titel = "Kartenkacheln des Einsatzgebiets vorab speichern"
komponente = "daten"
story_points = 2
+++

## User Story
Als **Fernpilotin** möchte ich **die Plattform auf meinem Tablet installieren und ohne Netz öffnen**, damit **ich auch in Funklöchern im Feld arbeiten kann**.

## Akzeptanzkriterien
- **AK1:** Gegeben Chrome oder Edge ab Version 120 auf Android bzw. Safari ab iOS 17, wenn ich „App installieren“ wähle, dann erscheint die Plattform mit eigenem Symbol auf dem Startbildschirm.
- **AK2:** Gegeben die App wurde einmal online geöffnet, wenn ich sie im Flugmodus starte, dann lädt sie vollständig und zeigt den Hinweis „offline“.
- **AK3:** Gegeben ich habe für einen Einsatz „Karte offline speichern“ gewählt, wenn ich offline die Planung öffne, dann ist der Kartenausschnitt des Einsatzgebiets sichtbar.
