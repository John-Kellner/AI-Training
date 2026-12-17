# Zuweisung SPEC-001 – Einsatzplanung UAV-Plattform

Erzeugt: 17.12.2026 13:49

| Story | Titel | SP | Sprint | Komponente | Zuständig | Teilaufgaben |
|---|---|---|---|---|---|---|
| US-001 | Route oder Einsatzfläche auf der Karte einzeichnen | 5 | Sprint 1 | frontend | Sophie Neumann | Kartenwerkzeug Linie/Fläche mit Tastaturbedienung (frontend, 3 SP) → Sophie Neumann<br>Geometrie speichern und laden (API) (backend, 2 SP) → Mehmet Yılmaz |
| US-002 | Wetter gegen die Grenzen des UAV prüfen | 8 | Sprint 1 | backend | Mehmet Yılmaz | DWD-Schnittstelle anbinden (Station, Startzeit) (schnittstellen, 3 SP) → Jonas Fischer<br>Prüflogik Wind/Böen/Sicht/Gegenwind gegen UAV-Parameter (backend, 3 SP) → Mehmet Yılmaz<br>Ergebnisanzeige mit Ampel und Begründungen (frontend, 2 SP) → Lena Krause |
| US-003 | Berührte Geozonen erkennen und Stellen anmelden | 5 | Sprint 1 | backend | Mehmet Yılmaz | Schnitt Route/Fläche mit Geozonen berechnen (daten, 3 SP) → Mehmet Yılmaz<br>Liste zuständiger Stellen mit Abhaken und Protokoll (frontend, 2 SP) → Sophie Neumann |
| US-004 | Planung an ein Crew-Mitglied übergeben | 3 | Sprint 1 | frontend | Lena Krause | – |

## Auslastung je Sprint (alle Specs zusammen)

| Entwickler | Kompetenzen | Sprint 1 (04.01.–15.01.2027) | Sprint 2 (18.01.–29.01.2027) | Sprint 3 (01.02.–12.02.2027) |
|---|---|---|---|---|
| Lena Krause (lkr) | frontend, ux | 11 / 20 | 9 / 20 | 11 / 20 |
| Jonas Fischer (jfi) | backend, schnittstellen | 14 / 20 | 5 / 20 | 3 / 20 |
| Mehmet Yılmaz (myi) | backend, daten, sicherheit | 15 / 15 | 9 / 15 | 0 / 15 |
| Sophie Neumann (sne) | frontend, test | 11 / 15 | 6 / 15 | 2 / 15 |
