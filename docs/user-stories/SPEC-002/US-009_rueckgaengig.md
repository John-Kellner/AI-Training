+++
id = "US-009"
spec = "SPEC-002"
titel = "Aktionen rückgängig machen statt vorher nachfragen"
prioritaet = "Mittel"
story_points = 3
sprint = "Sprint 2"
komponente = "frontend"
labels = ["bedienung"]
anforderungen = ["A8"]
+++

## User Story
Als **Techniker** möchte ich **nicht sicherheitskritische Aktionen ohne Rückfrage ausführen und innerhalb von 10 Sekunden rückgängig machen können**, damit **ich pro Aktion einen Bestätigungsklick spare**.

## Akzeptanzkriterien
- **AK1:** Gegeben ich archiviere eine Lagerbuchung, wenn die Aktion ausgeführt ist, dann erscheint 10 Sekunden lang „Rückgängig“ und ein Klick stellt den alten Zustand wieder her.
- **AK2:** Gegeben eine sicherheitskritische Aktion wie „UAV freigeben“, wenn ich sie auslöse, dann erscheint weiterhin eine Bestätigung vorab.
- **AK3:** Gegeben ich mache eine Aktion rückgängig, wenn das geschieht, dann stehen Aktion und Rücknahme als 2 Einträge im Audit-Log.

## Hinweise
Liste der sicherheitskritischen Aktionen mit dem Sicherheitsbeauftragten abstimmen.
