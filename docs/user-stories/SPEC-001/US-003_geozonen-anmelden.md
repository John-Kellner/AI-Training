+++
id = "US-003"
spec = "SPEC-001"
titel = "Berührte Geozonen erkennen und Stellen anmelden"
prioritaet = "Hoch"
story_points = 5
sprint = "Sprint 1"
komponente = "backend"
labels = ["einsatzplanung", "geozonen"]
anforderungen = ["A3", "A4"]

[[aufgaben]]
titel = "Schnitt Route/Fläche mit Geozonen berechnen"
komponente = "daten"
story_points = 3

[[aufgaben]]
titel = "Liste zuständiger Stellen mit Abhaken und Protokoll"
komponente = "frontend"
story_points = 2
+++

## User Story
Als **Fernpilotin** möchte ich **sehen, welche Geozonen meine Route berührt und wen ich anmelden muss**, damit **ich alle Auflagen erfülle und nichts vergesse**.

## Akzeptanzkriterien
- **AK1:** Gegeben eine Route durch eine Kontrollzone, wenn die Geozonen geprüft werden, dann erscheint die Zone in der Liste mit Auflage, zuständiger Stelle, Telefonnummer und Funkfrequenz (alle 4 Angaben gefüllt).
- **AK2:** Gegeben eine Route ohne berührte Geozone, wenn die Geozonen geprüft werden, dann wird „Keine Geozonen betroffen“ angezeigt.
- **AK3:** Gegeben eine offene Anmeldung, wenn ich sie abhake, dann steht im Audit-Log genau 1 Eintrag mit Nutzer, Zone und sekundengenauem Zeitpunkt.

## Hinweise
Offene Frage aus der Spec: verbindliche Geozonen-Datenquelle (DIPUL).
