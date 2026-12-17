# T-003 · Audit-Log (nicht änderbar)

| Feld | Wert |
|---|---|
| Status | offen |
| Phase | MVP |
| Userstory | US-11 |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | – |

## Ziel
Jede schreibende Aktion wird revisionssicher protokolliert.

## Akzeptanzkriterien
- [ ] Eintrag mit wer, wann, was, altem und neuem Wert und AD-Kennung
- [ ] Append-only: nicht editierbar und nicht löschbar (z. B. DB-Rechte oder Trigger)
- [ ] Admin und Auditor können ansehen und filtern
- [ ] Test: Änderungs- und Löschversuch scheitern

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-11), passende Einträge in `docs/wissen/`.
Datenbank für Entwicklung und Tests: `infra\dev-db.ps1 start` (portables PostgreSQL 16, E-018), Verbindung aus `infra/.env`. Keine Container auf diesem Rechner (N-007).

## Übergabe und Protokoll
_noch leer_
