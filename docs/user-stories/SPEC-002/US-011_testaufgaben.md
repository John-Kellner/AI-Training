+++
id = "US-011"
spec = "SPEC-002"
titel = "Klickbare Testaufgaben mit Zeitmessung durchführen"
prioritaet = "Hoch"
story_points = 5
sprint = "Sprint 1"
komponente = "test"
labels = ["usability", "okr"]
anforderungen = ["A10"]

[[aufgaben]]
titel = "Testmodus mit Szenarien, Zeitmessung und Erfolgskriterium"
komponente = "test"
story_points = 3

[[aufgaben]]
titel = "Pseudonymisierter Export der Ergebnisse (CSV)"
komponente = "daten"
story_points = 2
+++

## User Story
Als **Usability-Testleitung** möchte ich **Testszenarien wie „Plane einen Einsatz morgen um 9 Uhr“ mit Zeitmessung ablaufen lassen**, damit **ich die Ergebnisse echter Nutzertests direkt mit den Key Results vergleichen kann**.

## Akzeptanzkriterien
- **AK1:** Gegeben der Testmodus ist aktiv, wenn ich ein Szenario starte, dann erscheint die Aufgabe und die Zeitmessung läuft ab dem Klick auf „Start“.
- **AK2:** Gegeben die Testperson erfüllt das Erfolgskriterium (Einsatz morgen 09:00 gespeichert), wenn sie speichert, dann stoppt die Zeit und das Szenario gilt als gelöst.
- **AK3:** Gegeben mehrere Durchläufe, wenn ich exportiere, dann enthält die CSV Szenario, Pseudonym, Dauer, Erfolg und Zielwert aus den Key Results, aber keine Namen.
