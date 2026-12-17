# Tickets (eine Session pro Ticket)

Ticketsystem im Repo. Jedes Ticket ist eine Markdown-Datei `T-NNN-*.md`. Gepflegt mit dem Skill `.claude/skills/ticket/`. Vorlage: [TEMPLATE.md](TEMPLATE.md).

## Session-Regeln
1. **Eine Session = ein Ticket.** Der Zuschnitt muss in einer Session fertig werden. Als Richtwert deutlich unter ca. 400k Token, denn dort fasst `/autocompact` den Verlauf zusammen (Annahme: eine feste Grenze von 450k ist nicht belegt). Ist ein Ticket größer, wird es geteilt.
2. **Start:** `AGENTS.md`, Ticket, verlinkte Userstory und passende Einträge aus `docs/wissen/` lesen. Nicht starten, solange Abhängigkeiten nicht `erledigt` sind oder ein Blocker (F-…) offen ist.
3. **Während der Arbeit:** nur den Ticket-Umfang bearbeiten. Zusätzliche Arbeit wird ein neues Ticket. Neues Wissen mit dem Skill `wissensboard` eintragen.
4. **Übergabe:** Wird die Session voll (ab ca. 350k Token) oder endet unfertig, schreibt der Agent Stand, Entscheidungen und nächste Schritte ins Protokoll des Tickets. Eine neue Session macht dort weiter.
5. **Abschluss:** Akzeptanzkriterien abhaken, Status `Review`. **`erledigt` setzt der Nutzer** nach Prüfung.
6. **Commits:** Präfix `T-NNN:`. Status in Ticket und Index immer gleich halten. Kein Push ohne Freigabe.

## Status
`offen` · `in Arbeit` · `Review` · `erledigt` · `blockiert` (offene Frage F-… muss zuerst beantwortet werden)

## Index (Phase MVP)
| ID | Titel | Userstory | Abhängig von | Blocker | Status |
|---|---|---|---|---|---|
| [T-001](T-001-projektgeruest.md) | Projektgerüst und Entwicklungsumgebung | – | – | – | erledigt |
| [T-002](T-002-login-ad-rollen.md) | Anmeldung über Active Directory und Rollen | US-10 | T-001 | – | offen |
| [T-003](T-003-audit-log.md) | Audit-Log (nicht änderbar) | US-11 | T-001 | – | in Arbeit |
| [T-004](T-004-datenmodell.md) | Datenmodell und Migrationen | – | T-001 | – | Review |
| [T-005](T-005-wartung-sperre.md) | Wartungsintervalle und automatische Sperre | US-6 | T-003, T-004 | – | offen |
| [T-006](T-006-wartung-dokumentation.md) | Wartungsdokumentation mit Checkliste, Foto und Unterschrift | US-7 | T-005 | – | offen |
| [T-007](T-007-datenquellen.md) | Konfigurierbare Datenquellen für Wetter und Geozonen | US-13 | T-004 | – | offen |
| [T-008](T-008-csv-import.md) | CSV-Import mit Spalten-Mapping | US-12 | T-003, T-004 | – | offen |
| [T-009](T-009-flugbarkeits-check.md) | Flugbarkeits-Check mit Ampel | US-1 | T-005, T-007 | – | offen |
| [T-010](T-010-flugfenster.md) | Beste Flugfenster der nächsten Tage | US-2 | T-009 | – | offen |
| [T-011](T-011-karte-geozonen.md) | Karte und Geozonen-Prüfung der Route | US-3 | T-007, T-008 | – | offen |
| [T-012](T-012-einsatzplanung.md) | Einsatzplanung mit Konflikterkennung | US-4 | T-005, T-009 | – | offen |
| [T-013](T-013-wetter-benachrichtigung.md) | Benachrichtigung bei Wetter-Verschlechterung | US-5 | T-012 | F-011 | blockiert |
| [T-014](T-014-flugprotokoll.md) | Automatisches Flugprotokoll | US-8 | T-006, T-012 | – | offen |
| [T-015](T-015-protokoll-export.md) | Protokoll-Filter und Export als PDF und CSV | US-9 | T-014 | – | offen |
| [T-016](T-016-offline-pwa.md) | Offline-fähige PWA mit Synchronisation | US-14 | T-012, T-014 | – | offen |
| [T-017](T-017-designsystem-outdoor.md) | Designsystem: hell, hoher Kontrast, große Bedienelemente | US-15 | T-001 | – | Review |
| [T-018](T-018-compose-start-podman.md) | Compose-Start prüfen (nur Betrieb, nicht DEV) | – | T-001 | F-012 | blockiert |
| [T-019](T-019-architekturdiagramme.md) | Architekturdiagramme (Mermaid) in docs | – | T-004 | – | erledigt |
| [T-020](T-020-infra-ohne-podman.md) | Infra auf „ohne Podman in der DEV" umbauen | – | T-001 | – | erledigt |
| [T-021](T-021-live-wetter-pruefung.md) | Live-Wetterprüfung für einen Ort (Prototyp) | US-1, US-13 | T-001 | – | Review |
| [T-022](T-022-frontend-redesign-aaa.md) | Frontend-Redesign auf AAA-Niveau | US-15 | T-017 | – | Review |
| [T-023](T-023-responsives-layout.md) | Responsives Layout für Smartphone, Tablet und Desktop | US-16 | T-017, T-022 | – | offen |
| [T-024](T-024-rollen-und-geraete-oberflaeche.md) | Aufgabenspezifische Oberfläche je Rolle und Funktionsreduktion mobil | US-16 | T-002, T-023 | F-013 | blockiert |
| [T-025](T-025-multi-monitor.md) | Multi-Monitor: Ansichten in separate Fenster auslagern | US-16 | T-002, T-023 | F-014 | blockiert |

## Empfohlene Reihenfolge
T-001 ✔ → T-003, T-004, T-017 → T-002, T-005, T-007, T-008 → T-006, T-009, T-011 → T-010, T-012 → T-013, T-014 → T-015, T-016. T-018 sobald F-012 geklärt ist.

Querschnitt US-16 (Endgeräte und Rollen): T-023 sobald T-017 und T-022 abgenommen sind, danach T-024 (nach T-002 und F-013) und T-025 (nach F-014).

Phase 2 (Vision 1: KI/RAG) bekommt Tickets, sobald das MVP steht.
