# Zuweisung SPEC-002 – Prototyp v4 – Erweiterungen

Erzeugt: 17.12.2026 13:49

| Story | Titel | SP | Sprint | Komponente | Zuständig | Teilaufgaben |
|---|---|---|---|---|---|---|
| US-001 | Einsatz auf echter Karte mit Geozonen planen | 8 | Sprint 1 | frontend | Sophie Neumann | OpenStreetMap-Karte mit Zoom, Verschieben und Zeichenwerkzeug (frontend, 3 SP) → Sophie Neumann<br>Geozonen-Overlay mit Legende und Ein-/Ausblenden (daten, 3 SP) → Mehmet Yılmaz<br>Route/Fläche als WGS84-Koordinaten speichern (backend, 2 SP) → Jonas Fischer |
| US-002 | Live-Wetter vom DWD in die Prüfung übernehmen | 5 | Sprint 1 | schnittstellen | Jonas Fischer | DWD-Daten über offene Schnittstelle (z. B. Bright Sky) abrufen (schnittstellen, 3 SP) → Jonas Fischer<br>Anzeige Zeitstempel/Quelle und Rückfall mit Warnhinweis (frontend, 2 SP) → Lena Krause |
| US-003 | Prototyp als App installieren und offline öffnen | 5 | Sprint 2 | frontend | Lena Krause | Web-App-Manifest und Service Worker für die App-Shell (frontend, 3 SP) → Lena Krause<br>Kartenkacheln des Einsatzgebiets vorab speichern (daten, 2 SP) → Mehmet Yılmaz |
| US-004 | Offline-Änderungen abgleichen und Konflikte zeigen | 8 | Sprint 2 | backend | Jonas Fischer | Lokale Änderungswarteschlange (IndexedDB) mit Statusanzeige (frontend, 3 SP) → Sophie Neumann<br>Abgleich mit Konflikterkennung je Datensatz (backend, 5 SP) → Jonas Fischer |
| US-005 | Feldmodus per Sprache bedienen | 8 | Sprint 3 | frontend | Lena Krause | Spracherkennung im Browser für die Befehlsliste (frontend, 5 SP) → Lena Krause<br>Sichtbare/hörbare Bestätigung und Notfall-Sprung (ux, 3 SP) → Lena Krause |
| US-006 | Vor Nachweisfristen, Wartung und Wetterumschwung warnen | 8 | Sprint 2 | backend | Mehmet Yılmaz | Regeln für Nachweisfristen, Wartung und Wetterumschwung (backend, 5 SP) → Mehmet Yılmaz<br>Benachrichtigungsliste und optionale Push-Meldung (frontend, 3 SP) → Lena Krause |
| US-007 | Flugbuch- und Einsatzberichte als PDF erzeugen | 5 | Sprint 3 | backend | Jonas Fischer | PDF-Erzeugung mit Kopfzeile, Seitenzahlen, Erstellungsvermerk (backend, 3 SP) → Jonas Fischer<br>Berichtsdialog mit Zeitraum- und Typfilter (frontend, 2 SP) → Sophie Neumann |
| US-008 | Mit Strg+K suchen und Aktionen auslösen | 5 | Sprint 2 | frontend | Sophie Neumann | Befehlspalette mit Tastatursteuerung (frontend, 3 SP) → Sophie Neumann<br>Suchindex über Einsätze/UAV/Personen mit Rechteprüfung (sicherheit, 2 SP) → Mehmet Yılmaz |
| US-009 | Aktionen rückgängig machen statt vorher nachfragen | 3 | Sprint 2 | frontend | Lena Krause | – |
| US-010 | Kurze Einführung je Rolle beim ersten Start | 3 | Sprint 3 | ux | Lena Krause | – |
| US-011 | Klickbare Testaufgaben mit Zeitmessung durchführen | 5 | Sprint 1 | test | Sophie Neumann | Testmodus mit Szenarien, Zeitmessung und Erfolgskriterium (test, 3 SP) → Sophie Neumann<br>Pseudonymisierter Export der Ergebnisse (CSV) (daten, 2 SP) → Mehmet Yılmaz |

## Auslastung je Sprint (alle Specs zusammen)

| Entwickler | Kompetenzen | Sprint 1 (04.01.–15.01.2027) | Sprint 2 (18.01.–29.01.2027) | Sprint 3 (01.02.–12.02.2027) |
|---|---|---|---|---|
| Lena Krause (lkr) | frontend, ux | 11 / 20 | 9 / 20 | 11 / 20 |
| Jonas Fischer (jfi) | backend, schnittstellen | 14 / 20 | 5 / 20 | 3 / 20 |
| Mehmet Yılmaz (myi) | backend, daten, sicherheit | 15 / 15 | 9 / 15 | 0 / 15 |
| Sophie Neumann (sne) | frontend, test | 11 / 15 | 6 / 15 | 2 / 15 |
