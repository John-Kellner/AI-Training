+++
id = "US-004"
spec = "SPEC-001"
titel = "Planung an ein Crew-Mitglied übergeben"
prioritaet = "Mittel"
story_points = 3
sprint = "Sprint 1"
komponente = "frontend"
labels = ["einsatzplanung", "crew"]
anforderungen = ["A5", "A6"]
+++

## User Story
Als **Fernpilot** möchte ich **die angefangene Planung an ein Crew-Mitglied auf der Anfahrt übergeben**, damit **ich während der Anfahrt fahren kann und die Planung spätestens bei Ankunft am Startplatz fertig ist**.

## Akzeptanzkriterien
- **AK1:** Gegeben eine angefangene Planung, wenn ich sie an ein Crew-Mitglied mit Hinweis übergebe, dann sieht dieses die Planung auf der Startseite unter „Als Nächstes zu tun“.
- **AK2:** Gegeben eine übernommene Planung, wenn das Crew-Mitglied „Planung als fertig melden“ wählt, dann sehe ich innerhalb von 10 Sekunden den Status „Planung fertig“ und der Wechsel steht im Audit-Log.
- **AK3:** Gegeben ein Nutzer ohne Änderungsrecht, wenn er die Planung öffnet, dann sieht er sie nur lesend und ein Änderungsversuch wird mit 403 abgewiesen und protokolliert.
