# infra – Entwicklungsumgebung (ohne Container)

Keine Cloud-Dienste, keine Telemetrie (E-002). **In der Entwicklung gibt es kein Podman und keine Container (E-023).** Alles läuft nativ mit `infra\dev.ps1`: portables PostgreSQL 16 (E-018), Backend und Frontend. **Kein Keycloak** (E-021): Das Backend meldet direkt am Active Directory an.

**Modular (E-019):** Jeder startet nur die Bausteine, die er für sein Ticket braucht.

## Bausteine und Ressourcenbedarf
> Richtwerte (Schätzung, nicht gemessen). Bitte mit echten Messwerten ergänzen.

| Baustein | Wie starten | RAM (ca.) | Platte (ca.) | Gebraucht für |
|---|---|---|---|---|
| Portables PostgreSQL 16 | `infra\dev.ps1 db start` | 50–150 MB | 130 MB | Backend, T-003, T-004 … |
| Backend nativ (Python 3.12) | `infra\dev.ps1 backend` | 100 MB | 150 MB `.venv` | Backend-Entwicklung |
| Frontend nativ (Node 22) | `infra\dev.ps1 frontend` | 300 MB | 400 MB `node_modules` | UI-Entwicklung (T-017 usw.) |

## Typische Kombinationen
| Was | Starten | Ressourcen gesamt (ca.) |
|---|---|---|
| UI-Arbeit, kein Backend nötig | Frontend | 0,3 GB |
| Backend-Arbeit | Datenbank + Backend | 0,3 GB |
| Alles | `infra\dev.ps1 alle` | 0,6 GB |

## Start und Stopp: `infra\dev.ps1` (E-021, E-023)
Jeder Baustein läuft nativ und lässt sich einzeln starten. Voraussetzungen: Python 3.12 mit `backend\.venv`, Node 22 mit `frontend\node_modules`, portables PostgreSQL (nächster Abschnitt).
```powershell
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 db start      # Datenbank im Hintergrund, Port 5432
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 backend       # Vordergrund, http://localhost:8000
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 frontend      # Vordergrund, http://localhost:5173, /api -> Backend
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 alle          # Datenbank starten, Backend und Frontend in eigenen Fenstern
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 status
powershell -ExecutionPolicy Bypass -File infra\dev.ps1 db stop
```
Das Backend bekommt `DATABASE_URL` automatisch aus `infra\.env` (sonst Platzhalter aus `.env.example`).

## Datenbank: portables PostgreSQL (E-018)
Kein Windows-Dienst, kein pgvector (erst Phase 2).

Einmalig einrichten (Rechner mit Internet):
1. Offizielle Windows-Binaries laden: `postgresql-16.16-1-windows-x64-binaries.zip` von EnterpriseDB (verlinkt auf postgresql.org).
2. Nach `.tools/` entpacken, sodass `.tools/pgsql/bin/pg_ctl.exe` existiert. Nur `bin`, `lib`, `share` und `server_license.txt` werden gebraucht (ca. 130 MB). pgAdmin, StackBuilder, `doc` und `include` können weg.
3. `copy infra\.env.example infra\.env` und Passwort setzen (optional, sonst gelten die Platzhalter).
4. `powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 init`

Täglich:
```powershell
powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 start    # localhost:5432
powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 status
powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 psql
powershell -ExecutionPolicy Bypass -File infra\dev-db.ps1 stop
```
Hinweis: Wird `start` in einem Terminalfenster ausgeführt, hängt der Server an diesem Fenster. Fenster erst nach `stop` schließen.

Rückbau: `stop`, dann `.tools/pgsql`, `.tools/pgdata` und `.tools/pgdata.log` löschen.

## Backend und Frontend nativ (ohne `dev.ps1`)
```powershell
cd backend; python -m venv .venv; .venv\Scripts\activate; pip install -e ".[dev]"; uvicorn app.main:app --reload
cd frontend; npm ci; npm run dev
```

## Tests
```powershell
cd backend; .venv\Scripts\activate; pytest
cd frontend; npx playwright install chromium; npm run test:e2e
```

## Betrieb mit Containern (Annahme, nicht Teil der DEV)
> Ob und wie im Betrieb auf den Behörden-Servern Container laufen, ist ungeklärt (E-017, mit der IT zu klären). Die Dateien `docker-compose.yml`, `backend/Dockerfile` und `frontend/Dockerfile` bleiben als Vorbereitung erhalten, sind aber **nicht praktisch geprüft** (T-018) und werden in der DEV nicht gebraucht. Compose bleibt Docker-kompatibel, Image-Namen sind voll qualifiziert (`docker.io/...`).

Aufbau (nur zur Orientierung): `db` (pgvector/pg16), `backend` (Port 8000), `frontend` (Port 3000), Datenbank nur auf `127.0.0.1:5432`. Start im Ordner `infra/` mit einem Compose-Werkzeug der Zielumgebung, z. B. `docker compose up -d --build` oder `podman-compose up -d --build`.

### Offline-Installation (Behördennetz ohne Internet)
Auf einem Rechner mit Internet vorbereiten, dann per Datenträger ins Zielnetz bringen. Beispiel mit `podman`, bei Docker heißen die Befehle gleich.

**1. Container-Images** (Versionen siehe `docker-compose.yml` und die `FROM`-Zeilen der Dockerfiles):
```powershell
podman pull docker.io/pgvector/pgvector:pg16
podman save -m -o einsatzplaner-images.tar docker.io/pgvector/pgvector:pg16 <backend-image> <frontend-image>
```
Im Zielnetz: `podman load -i einsatzplaner-images.tar`, danach `up` ohne `--build`. Alternativ eine interne Registry betreiben.

**2. Build-Abhängigkeiten** (nur nötig, wenn im Zielnetz selbst gebaut wird):
- Python: `pip download -d wheels .` im Ordner `backend/`, später `pip install --no-index --find-links wheels .`
- npm: `npm ci` auf dem Internet-Rechner, `node_modules` bzw. den npm-Cache (`npm config get cache`) mitnehmen; im Zielnetz `npm ci --offline`.
- Playwright-Browser: Ordner `%LOCALAPPDATA%\ms-playwright` mitnehmen.
- Basis-Images für den Build (`docker.io/library/python:3.12-slim`, `docker.io/library/node:22-alpine`, `docker.io/library/nginx:1.27-alpine`) ebenfalls sichern.
- Portables PostgreSQL: die ZIP von oben mitnehmen.

Empfohlen: Images vor Ort fertig bauen und nur die fertigen Images ins Zielnetz bringen.

## Prüfstand
Siehe Protokoll in `docs/tickets/T-001-projektgeruest.md`. Ohne Container geprüft (2026-12-17): `dev.ps1` startet Backend (`/api/health` ok) und Frontend (Port 5173, `/api`-Weiterleitung ok) gegen das portable PostgreSQL. Die Compose-Datei ist nur als YAML geprüft, ein echter Container-Start steht aus (T-018).
