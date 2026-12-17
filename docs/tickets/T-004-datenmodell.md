# T-004 · Datenmodell und Migrationen

| Feld | Wert |
|---|---|
| Status | in Arbeit |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude (Nebensession T-004) |

## Ziel
Fachliches Datenmodell mit Migrationen und erfundenen Seed-Daten.

## Akzeptanzkriterien
- [ ] Entitäten: Drohne mit Profil und Grenzwerten, Akku, Pilot, Qualifikation, Einsatz, Route, Wartung, Checkliste, Flugprotokoll
- [ ] Migrationen laufen vor und zurück
- [ ] Seed-Daten sind erfunden und gekennzeichnet
- [ ] Schreibzugriffe laufen durch das Audit-Log (T-003)

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (–), passende Einträge in `docs/wissen/`.
Datenbank für Entwicklung und Tests: `infra\dev-db.ps1 start` (portables PostgreSQL 16, E-018), Verbindung aus `infra/.env`. Keine Container auf diesem Rechner (N-007).
Testwerte (E-016, Annahme): `docs/wissen/testwerte-drohnen.md`. Nur als Seed-Daten oder Konfiguration verwenden, nicht fest im Code.

## Übergabe und Protokoll
_noch leer_
