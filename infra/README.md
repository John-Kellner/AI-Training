# infra – Entwicklungsumgebung (modular)

Keine Cloud-Dienste, keine Telemetrie (E-002). **Standard für alle Entwickler: WSL2 + Podman** (E-017). Die Compose-Datei funktioniert auch mit Docker. Image-Namen sind voll qualifiziert (`docker.io/...`), damit Podman ohne Rückfrage zieht. **Kein Keycloak** (E-021): Das Backend meldet direkt am Active Directory an.

**Ganz ohne Container** läuft alles lokal mit `infra\dev.ps1` (portables PostgreSQL, Backend und Frontend nativ). Siehe Abschnitt „Lokal ohne Container".

**Modular (E-019):** Nicht jede Entwickler-VM hat die Ressourcen für alles. Jeder startet nur die Bausteine, die er für sein Ticket braucht. Für schwache Rechner oder Rechner ohne Virtualisierung gibt es eine leichte Variante ohne Container (portables PostgreSQL, E-018).

## Bausteine und Ressourcenbedarf
> Richtwerte (Schätzung, nicht gemessen). Bitte mit echten Messwerten ergänzen.

| Baustein | Wie starten | RAM (ca.) | Platte (ca.) | Gebraucht für |
|---|---|---|---|---|
| Podman-VM (WSL2) | `podman machine start` | 2 GB (Podman-Standard, anpassbar mit `podman machine init --memory`) | 1 GB Image + Container-Daten | alle Container |
| `db` PostgreSQL 16 + pgvector | `podman-compose up -d db` | 150–300 MB | 400 MB Image | Backend, T-003, T-004 … |
| `backend` als Container | `podman-compose up -d db backend` | 100–200 MB | 300 MB Image | Integrationstests, Compose-Test |
| `frontend` als Container | `podman-compose up -d` | 20 MB im Betrieb, Build bis 1 GB | 200 MB Images | Compose-Test, PWA-Test |
| Backend nativ (Python 3.12) | `infra\dev.ps1 backend` | 100 MB | 150 MB `.venv` | Backend-Entwicklung |
| Frontend nativ (Node 22) | `infra\dev.ps1 frontend` | 300 MB | 400 MB `node_modules` | UI-Entwicklung (T-017 usw.) |
| **Leicht:** portables PostgreSQL 16 | `infra\dev.ps1 db start` | 50–150 MB | 130 MB | Rechner ohne Container (N-007) |

## Typische Kombinationen
| Wer / was | Starten | Ressourcen gesamt (ca.) |
|---|---|---|
| UI-Arbeit, kein Backend nötig | Frontend nativ | 0,3 GB |
| Backend-Arbeit (Standard) | Podman-VM mit `db`, Backend nativ | 2,3 GB |
| Backend-Arbeit, schwacher Rechner | portables PostgreSQL, Backend nativ | 0,3 GB |
| Alles lokal ohne Container | `infra\dev.ps1 alle` | 0,6 GB |
| Gesamttest wie im Betrieb | `podman-compose up -d --build` | 2,6 GB |

Wichtig: Container-`db` und portables PostgreSQL nutzen beide Port 5432. Es darf immer nur eine der beiden laufen.

## Einrichtung Standard: WSL2 + Podman (Windows)
Möglichst wenig systemweit installieren:
1. WSL2 ohne Distribution: `wsl --install --no-distribution` (Administrator, danach Neustart). Voraussetzung: Hardware-Virtualisierung, bei einer VM also geschachtelte Virtualisierung. Ohne sie die leichte Variante nutzen.
2. Podman-Kommandozeile ohne Desktop-App: `winget install --id RedHat.Podman --exact`
3. Podman-VM anlegen und starten: `podman machine init` (bei wenig RAM z. B. `--memory 1536`) und `podman machine start`
4. Compose-Werkzeug **projektlokal** im Repo-Wurzelordner (Ordner `.tools/`, von Git ignoriert):
   ```powershell
   py -3.12 -m venv .tools   # oder voller Pfad zu python.exe
   .tools\Scripts\python.exe -m pip install podman-compose
   ```
5. `copy infra\.env.example infra\.env` und Platzhalter ersetzen.

Rückbau: `podman machine rm`, `winget uninstall RedHat.Podman`, Ordner `.tools/` löschen.

## Container starten und stoppen
Im Ordner `infra/`:
```powershell
..\.tools\Scripts\podman-compose.exe up -d db                       # nur Datenbank
..\.tools\Scripts\podman-compose.exe up -d --build                  # db, backend, frontend
..\.tools\Scripts\podman-compose.exe ps
..\.tools\Scripts\podman-compose.exe down
```
Mit Docker statt Podman: `docker compose ...` mit denselben Argumenten.

- Frontend: http://localhost:3000 · Backend-Health: http://localhost:8000/api/health · Datenbank: `localhost:5432` (nur lokal)

## Lokal ohne Container: `infra\dev.ps1` (E-019, E-021)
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

## Leichte Variante ohne Container: portables PostgreSQL (E-018)
Für Rechner ohne Virtualisierung (z. B. VM ohne geschachtelte Virtualisierung, N-007) oder mit wenig RAM. Kein Windows-Dienst, kein pgvector (erst Phase 2).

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

## Backend und Frontend nativ
```powershell
cd backend; python -m venv .venv; .venv\Scripts\activate; pip install -e ".[dev]"; uvicorn app.main:app --reload
cd frontend; npm ci; npm run dev
```

## Tests
```powershell
cd backend; .venv\Scripts\activate; pytest
cd frontend; npx playwright install chromium; npm run test:e2e
```

## Offline-Installation (Behördennetz ohne Internet)
Auf einem Rechner mit Internet vorbereiten, dann per Datenträger in das Zielnetz bringen. Befehle für Podman. Bei Docker heißen sie gleich (`docker` statt `podman`).

**1. Container-Images** (Versionen siehe `docker-compose.yml` und die `FROM`-Zeilen der Dockerfiles):
```powershell
cd infra
..\.tools\Scripts\podman-compose.exe build
podman pull docker.io/pgvector/pgvector:pg16
podman save -m -o einsatzplaner-images.tar docker.io/pgvector/pgvector:pg16 <backend-image> <frontend-image>
```
Die Namen der selbst gebauten Images zeigt `podman images`. Im Zielnetz: `podman load -i einsatzplaner-images.tar`, danach `up` ohne `--build`. Alternativ eine interne Registry betreiben und die Image-Namen anpassen.

**2. Build-Abhängigkeiten** (nur nötig, wenn im Zielnetz selbst gebaut wird):
- Python: `pip download -d wheels .` im Ordner `backend/`, später `pip install --no-index --find-links wheels .`
- npm: `npm ci` auf dem Internet-Rechner, `node_modules` bzw. den npm-Cache (`npm config get cache`) mitnehmen; im Zielnetz `npm ci --offline`.
- Playwright-Browser: Ordner `%LOCALAPPDATA%\ms-playwright` mitnehmen.
- Basis-Images für den Build (`docker.io/library/python:3.12-slim`, `docker.io/library/node:22-alpine`, `docker.io/library/nginx:1.27-alpine`) ebenfalls mit `podman save` sichern.
- Portables PostgreSQL: die ZIP von oben mitnehmen.

Empfohlen für den Betrieb: Images vor Ort fertig bauen und nur die fertigen Images ins Zielnetz bringen.

## Prüfstand
Siehe Protokoll in `docs/tickets/T-001-projektgeruest.md`. Lokal ohne Container geprüft (2026-12-17): `dev.ps1` startet Backend (`/api/health` ok) und Frontend (Port 5173, `/api`-Weiterleitung ok) gegen das portable PostgreSQL. Die Compose-Datei ist nur als YAML geprüft. Ein echter Start mit Podman steht aus (T-018, F-012).
