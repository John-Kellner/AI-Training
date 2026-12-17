# T-004 · Datenmodell und Migrationen

| Feld | Wert |
|---|---|
| Status | Review |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude (Nebensession T-004) |

## Ziel
Fachliches Datenmodell mit Migrationen und erfundenen Seed-Daten.

## Akzeptanzkriterien
- [x] Entitäten: Drohne mit Profil und Grenzwerten, Akku, Pilot, Qualifikation, Einsatz, Route, Wartung, Checkliste, Flugprotokoll
- [x] Migrationen laufen vor und zurück
- [x] Seed-Daten sind erfunden und gekennzeichnet
- [ ] Schreibzugriffe laufen durch das Audit-Log (T-003) – **offen, T-003 fehlt noch.** Anknüpfungspunkt ist gebaut (siehe Protokoll).

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (–), passende Einträge in `docs/wissen/`.
Datenbank für Entwicklung und Tests: `infra\dev-db.ps1 start` (portables PostgreSQL 16, E-018), Verbindung aus `infra/.env`. Keine Container auf diesem Rechner (N-007).
Testwerte (E-016, Annahme): `docs/wissen/testwerte-drohnen.md`. Nur als Seed-Daten oder Konfiguration verwenden, nicht fest im Code.

## Übergabe und Protokoll
**2026-12-17 · Claude (Nebensession T-004) · Stand: Review**

Umgesetzt (nur `backend/`):
- Modelle in `backend/app/models/` (16 Tabellen): `drohnenprofil` mit Grenzwerten (Wind, Böen, Niederschlag, Temperatur, Sicht), `wartungsintervall` und `profil_qualifikation` je Profil, `drohne`, `akku`, `pilot`, `qualifikationsart`, `pilot_qualifikation` (Einweisung optional je Profil), `einsatz`, `route` + `routenpunkt`, `wartung`, `checkliste` + `checklistenpunkt` + `checklistenergebnis`, `flugprotokoll` (Status, Bestätigung, Nachtrag-Verweis, Wetter als JSONB). CHECK-Constraints für Plausibilität.
- Alembic: `backend/alembic.ini`, `backend/migrations/` mit Revision `0001`. Verbindung nur aus `DATABASE_URL`. Kein pgvector.
- Seed: `backend/seed/testdaten.json` (Werte aus `testwerte-drohnen.md`, Hinweis „TESTDATEN (E-016)“), Laden mit `python -m app.seed`, idempotent, alle Zeilen `ist_testwert = true`. Zwei erfundene Testpiloten; eine Einweisung von `test.pilot2` ist absichtlich abgelaufen.
- Audit-Anknüpfung: `backend/app/db/audit.py`. Sessions aus `app.db.session.session_factory` melden nach jedem Flush alle Änderungen (anlegen/ändern/löschen, alt/neu) an einen Sink. Standard-Sink verwirft; T-003 setzt mit `audit_sink_setzen()` einen eigenen Sink, der in derselben Transaktion schreibt.
- Anleitung: `backend/README.md`. Abhängigkeiten in `pyproject.toml` ergänzt (SQLAlchemy, Alembic, psycopg).

Nachweis (portables PostgreSQL, Platzhalter-Zugangsdaten aus `.env.example`):
- `alembic upgrade head` → `downgrade base` (nur `alembic_version` bleibt) → `upgrade head` → `downgrade base` → `upgrade head`, jeweils fehlerfrei. `alembic check`: keine Abweichung Modell/Migration.
- Seed: 4 Qualifikationsarten, 3 Profile, 6 Drohnen, 26 Akkus, 2 Piloten, 1 Checkliste; zweiter Lauf legt nichts an.
- `pytest`: 9 bestanden mit `TEST_DATABASE_URL` (Datenbank `einsatzplaner_test`), ohne die Variable 2 bestanden, 7 übersprungen. Tests decken Migration runter/hoch, Modell = Migration, kein pgvector, Seed, Constraints und den Audit-Hook ab.

Entscheidungen: E-022 (Vorschlag, Konventionen Datenmodell/Seed/Audit-Anknüpfung).

Offen / nächste Schritte:
- Kriterium Audit-Log erst mit T-003 erfüllbar: dort Sink implementieren und Test ergänzen, dass Schreibzugriffe im Audit-Log landen.
- Sperre bestätigter Flugprotokolle und Nachträge (US-8) fachlich in T-014, Foto/Unterschrift bei Wartung in T-006, Geometrie für Geozonen ggf. in T-011.
- Die Test-Datenbank `einsatzplaner_test` existiert nur lokal in `.tools/pgdata`.
