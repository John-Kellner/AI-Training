# Aufgaben für Product Owner und Entwickler

Stand 2026-12-17, Stand der Quellen: `docs/tickets/README.md` (Index), `docs/wissen/offene-fragen.md` und `docs/wissen/klaerungsliste.md`. Diese Datei ist eine Momentaufnahme. Maßgeblich bleiben Ticket-Index und Wissensboard. Bei Abweichungen gelten diese.

Kürzeste Kette zum Fortschritt: Der Product Owner nimmt T-004 ab, und der Entwickler startet T-003.

## Product Owner

### 1. Tickets abnehmen
Nur der Nutzer setzt `erledigt` (Session-Regel 5). Dadurch werden Entwickler-Tickets frei.

| Ticket | Hinweis | Schaltet frei |
|---|---|---|
| T-004 Datenmodell | Das offene Kriterium „Schreibzugriffe laufen durch das Audit-Log“ wandert nach T-003. | T-005, T-007, T-008 |
| T-021 Live-Wetter-Prüfung | Alle Kriterien erfüllt | – |
| T-022 Frontend-Redesign | Alle Kriterien erfüllt | T-023 |
| T-017 Designsystem | Ein Kriterium wartet auf F-006. Mit Platzhalterfarben abnehmen oder F-006 klären. Echte Geräte bei Sonnenlicht und Handschuhbedienung sind noch ungeprüft. | T-023 |

### 2. Fragen beantworten, die Tickets blockieren
| Frage | Thema | Blockiert |
|---|---|---|
| F-011 | Benachrichtigungskanal: In-App, E-Mail oder Push? | T-013 |
| F-012 | Sind Container im Betrieb auf den Behörden-Servern erlaubt? | T-018 |
| F-013 | Funktionen je Rolle auf dem Smartphone | T-024 |
| F-014 | Ansichten für den zweiten Monitor | T-025 |

### 3. Weitere Klärungen
- **Fachlich:** F-006 Corporate Design, F-003 echte Drohnenwerte, F-015 Geräte und Browser, F-005 SSO.
- **Rahmen:** F-007 Git-Remote, F-008 Haftungstext, F-009 Umfang Phase 2.

Details, Vorschläge und Antwortfelder: [wissen/klaerungsliste.md](wissen/klaerungsliste.md).

### 4. Annahmen und Vorschläge bestätigen oder verwerfen
- **Annahmen:** E-023 (kein Podman in der DEV), E-024 (Bright Sky und Open-Meteo für den Wetter-Prototyp), Funktionsverteilung mobil und Desktop aus US-16 (F-013).
- **Vorschläge:** E-020 (Kontrastziele im Designsystem), E-022 (Konventionen für Datenmodell, Migrationen und Seed).

### 5. Entscheiden
- Ob und wann `vibe/main` nach GitHub gepusht wird.
- Welcher Remote offiziell gilt (F-007).

## Entwickler

### Sofort startbar
Abhängigkeit T-001 ist erledigt.

| Ticket | Warum zuerst |
|---|---|
| T-003 Audit-Log | Voraussetzung für T-005 und T-008, schließt das offene Kriterium von T-004 |
| T-002 Anmeldung über Active Directory und Rollen | Grundlage für T-024 und T-025 |

### Nach der Abnahme von T-004
T-005 Wartungsintervalle und Sperre, T-007 Datenquellen, T-008 CSV-Import.

### Danach der Reihe nach
1. T-006, T-009, T-011
2. T-010, T-012
3. T-014
4. T-015, T-016

### Nach der Abnahme von T-017 und T-022
T-023 Responsives Layout.

### Erst nach den Antworten des Product Owners
| Ticket | Wartet auf |
|---|---|
| T-024 Oberfläche je Rolle, mobile Funktionsreduktion | F-013 und T-002, T-023 |
| T-025 Multi-Monitor | F-014 und T-002, T-023 |
| T-013 Benachrichtigung bei Wetter-Verschlechterung | F-011 und T-012 |
| T-018 Compose-Start prüfen (nur Betrieb) | F-012 |

### Aufräumen (kein eigenes Ticket)
- `infra/README.md` und die Compose-Dateien zeigen noch den Stand mit Podman (E-023).
- AGENTS.md Regel 7 („noch kein Remote“) ist veraltet, es gibt inzwischen GitHub und einen Shared Folder.

## Arbeitsregeln (Kurzfassung)
- Eine Session pro Ticket, nur der Ticket-Umfang (siehe `docs/tickets/README.md`).
- Gestartet wird nur, wenn alle Abhängigkeiten `erledigt` sind und kein Blocker offen ist.
- Neues Wissen im Wissensboard eintragen, Commits klein, nur eigene Dateien stagen.
- Kein Push ohne Freigabe des Nutzers.
