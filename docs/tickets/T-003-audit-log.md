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
- [ ] Eintrag mit wer, wann, was, altem und neuem Wert und AD-Kennung (fertig bis auf die echte AD-Kennung, Akteur ist bis T-002 "system")
- [x] Append-only: nicht editierbar und nicht löschbar (z. B. DB-Rechte oder Trigger)
- [ ] Admin und Auditor können ansehen und filtern (API mit Filtern fertig, Rollenprüfung folgt mit T-002)
- [x] Test: Änderungs- und Löschversuch scheitern

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-11), passende Einträge in `docs/wissen/`.
Datenbank für Entwicklung und Tests: `infra\dev-db.ps1 start` (portables PostgreSQL 16, E-018), Verbindung aus `infra/.env`. Keine Container auf diesem Rechner (N-007).

## Übergabe und Protokoll
**2026-12-17, 3a (Branch `T-003a-audit-tabelle`):** Tabelle `audit_eintrag` mit Migration 0002, append-only per Trigger (UPDATE, DELETE, TRUNCATE). 8 neue Tests grün, gesamt 36. Offen: 3b (Sink in derselben Transaktion, Akteur per Kontextvariable, bis T-002 "system"), 3c (REST-API `GET /api/audit`, OpenAPI-Spec, spec-basierter Qualitätstest). Hinweis für die Review: Ein DB-Superuser kann Trigger deaktivieren, im Betrieb braucht die App ein Konto ohne Besitzerrechte (noch nicht umgesetzt).

**2026-12-17, 3b (Branch `T-003b-audit-sink`):** `TabellenSink` schreibt in derselben Transaktion ins Audit-Log (Core-Insert, protokolliert sich nicht selbst), Akteur über Kontextvariable `als_akteur`, Standard `system`. Decimal, Datum und Enum werden als Text gespeichert. 7 neue Tests, gesamt 43 grün.

**2026-12-17, 3c (Branch `T-003c-audit-lesen`):** `GET /api/audit` (`backend/app/api_audit.py`) mit Filtern, Seitenaufteilung, nur lesend; Spec `docs/api/openapi.json` (Export `python -m app.openapi_export`); Qualitätstest mit Schemathesis (`tests/test_api_spec.py`). Der Spec-Test fand 2 echte Fehler: riesiger `offset` lieferte 500 (bigint-Überlauf), Zahl als `von` wurde als Zeitstempel akzeptiert. Beide behoben, Regressionstests ergänzt. Gesamt 70 Tests grün. Offen: Rollenprüfung (T-002), echte AD-Kennung (T-002), App-Konto ohne Besitzerrechte im Betrieb. **Der Endpunkt ist bis T-002 ungeschützt.**
