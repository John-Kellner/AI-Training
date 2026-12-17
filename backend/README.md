# Backend (FastAPI)

## Datenbank und Migrationen (T-004)
Verbindung immer über die Umgebungsvariable `DATABASE_URL`, z. B. mit der portablen Datenbank (E-018)
oder dem Container `db` (E-019):

```powershell
$env:DATABASE_URL = "postgresql+psycopg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@localhost:5432/<POSTGRES_DB>"
.venv\Scripts\alembic upgrade head      # Schema anlegen
.venv\Scripts\alembic downgrade base    # alles zurück
.venv\Scripts\python -m app.seed        # erfundene Testdaten (seed/testdaten.json, E-016) einspielen
```

Werte für `<…>` stehen in `infra/.env` (sonst Platzhalter aus `infra/.env.example`).

- Modelle: `app/models/`, Migrationen: `migrations/versions/`. Nach Modelländerungen
  `alembic revision --autogenerate -m "<text>"`, Ergebnis prüfen, `alembic check` muss sauber sein.
- Grenzwerte und Wartungsintervalle stehen im Drohnenprofil (Datenbank), nicht im Code.
- Seed-Daten sind **erfunden** und tragen `ist_testwert = true`. Der Seed ist idempotent.
  Er liegt außerhalb von `app/` und landet daher nicht im Container-Image.
- Schreibzugriffe über `app.db.session.session_factory` laufen durch den Audit-Anknüpfungspunkt
  `app/db/audit.py`. Bis T-003 verwirft der Standard-Sink die Einträge.

## Tests
```powershell
.venv\Scripts\python -m pytest
```
Datenbank-Tests brauchen eine eigene Datenbank, deren Name auf `_test` endet (sie löschen das Schema):
```powershell
.tools\pgsql\bin\createdb -h localhost -U <POSTGRES_USER> <POSTGRES_DB>_test   # einmalig, aus dem Repo-Wurzelordner
$env:TEST_DATABASE_URL = "postgresql+psycopg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@localhost:5432/<POSTGRES_DB>_test"
```
Ohne `TEST_DATABASE_URL` werden sie übersprungen.

## Wetterprüfung (T-021, E-024)
`GET /api/wetter/pruefung?ort=Rosenheim&profil=TEST-MC-S` liefert Ort, aktuelle DWD-Werte (Bright Sky), Ampel je Faktor und 24-h-Verlauf. `GET /api/wetter/profile` listet die Profile mit Grenzwerten (Testwerte, E-016). Ortssuche: Open-Meteo-Geokodierung. Beide Dienste hinter Adaptern in `app/wetter/quellen.py`; Proxy über `HTTPS_PROXY` (E-011). Ausfall ergibt HTTP 502 und im Frontend „UNBEKANNT“, nie grün. Tests laufen mit nachgebildeten Antworten ohne Netz (`tests/test_wetter.py`).

## API-Spec und Qualitätstest (T-003c)
- Die Spec liegt versioniert in `docs/api/openapi.json`. Nach jeder API-Änderung neu schreiben: `python -m app.openapi_export` (in `backend`). Ein Test schlägt fehl, wenn die Datei veraltet ist.
- `tests/test_api_spec.py` prüft die Audit-API mit Schemathesis gegen die Spec (erzeugt auch ungültige Eingaben, erwartet kein 500 und spezifikationskonforme Antworten). Läuft nur mit `TEST_DATABASE_URL`.
