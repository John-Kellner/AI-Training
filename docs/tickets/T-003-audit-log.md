# T-003 · Audit-Log (nicht änderbar)

| Feld | Wert |
|---|---|
| Status | in Arbeit |
| Phase | MVP |
| Userstory | US-11 |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude (Branches T-003a bis T-003c) |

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
**2026-12-17, 3a (Branch `T-003a-audit-tabelle`):** Tabelle `audit_eintrag` mit Migration 0002, append-only per Trigger (UPDATE, DELETE, TRUNCATE). 8 neue Tests grün, gesamt 36. Offen: 3b (Sink in derselben Transaktion, Akteur per Kontextvariable, bis T-002 "system"), 3c (REST-API `GET /api/audit`, OpenAPI-Spec, spec-basierter Qualitätstest). Hinweis für die Review: Ein DB-Superuser kann Trigger deaktivieren, im Betrieb braucht die App ein Konto ohne Besitzerrechte (noch nicht umgesetzt).

**2026-12-17, 3b (Branch `T-003b-audit-sink`):** `TabellenSink` schreibt in derselben Transaktion ins Audit-Log (Core-Insert, protokolliert sich nicht selbst), Akteur über Kontextvariable `als_akteur`, Standard `system`. Decimal, Datum und Enum werden als Text gespeichert. 7 neue Tests, gesamt 43 grün.
