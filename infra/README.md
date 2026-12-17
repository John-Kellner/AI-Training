# infra – Container-Umgebung (Podman, Docker-kompatibel)

Lokale Umgebung: PostgreSQL + pgvector, Keycloak (mit eigener DB), Backend, Frontend. Keine Cloud-Dienste, keine Telemetrie (E-002).
Container-Laufzeit ist **Podman** (E-017). Die Compose-Datei funktioniert auch mit Docker. Alle Image-Namen sind voll qualifiziert (`docker.io/...`, `quay.io/...`), damit Podman ohne Rückfrage zieht.

## Einmalige Einrichtung (Windows-Entwicklungsrechner)
Möglichst wenig systemweit installieren:
1. WSL2 ohne Distribution: `wsl --install --no-distribution` (Administrator, danach Neustart)
2. Podman-Kommandozeile ohne Desktop-App: `winget install --id RedHat.Podman --exact`
3. Podman-VM anlegen und starten: `podman machine init` und `podman machine start`
4. Compose-Werkzeug **projektlokal** im Repo-Wurzelordner (Ordner `.tools/`, von Git ignoriert):
   ```powershell
   py -3.12 -m venv .tools   # oder voller Pfad zu python.exe
   .tools\Scripts\python.exe -m pip install podman-compose
   ```

Rückbau: `podman machine rm`, `winget uninstall RedHat.Podman`, Ordner `.tools/` löschen.

## Entwicklung ohne Container: portables PostgreSQL (E-018)
Auf dem aktuellen Entwicklungsrechner laufen keine Container (VM ohne geschachtelte Virtualisierung, N-007). Für Backend-Entwicklung und Tests gibt es deshalb eine portable Datenbank im Projekt, ohne Windows-Dienst.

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

Kein pgvector (wird erst in Phase 2 gebraucht). Rückbau: `stop`, dann `.tools/pgsql`, `.tools/pgdata` und `.tools/pgdata.log` löschen.

## Start mit Containern
```powershell
cd infra
copy .env.example .env   # Platzhalter durch lokale Werte ersetzen
..\.tools\Scripts\podman-compose.exe up --build -d
..\.tools\Scripts\podman-compose.exe ps
..\.tools\Scripts\podman-compose.exe down
```
Mit Docker statt Podman: `docker compose up --build`.

- Frontend: http://localhost:3000 · Backend-Health: http://localhost:8000/api/health · Keycloak: http://localhost:8080

Keycloak läuft hier im Entwicklungsmodus (`start-dev`). Realm, AD-Anbindung und Produktivbetrieb folgen in T-002.

## Tests
```powershell
cd backend; python -m venv .venv; .venv\Scripts\activate; pip install -e ".[dev]"; pytest
cd frontend; npm ci; npx playwright install chromium; npm run test:e2e
```

## Offline-Installation (Behördennetz ohne Internet)
Auf einem Rechner mit Internet vorbereiten, dann per Datenträger in das Zielnetz bringen. Befehle für Podman. Bei Docker heißen sie gleich (`docker` statt `podman`).

**1. Container-Images** (Versionen siehe `docker-compose.yml` und die `FROM`-Zeilen der Dockerfiles):
```powershell
cd infra
..\.tools\Scripts\podman-compose.exe build
podman pull docker.io/pgvector/pgvector:pg16
podman pull docker.io/library/postgres:16-alpine
podman pull quay.io/keycloak/keycloak:26.0
podman save -m -o einsatzplaner-images.tar docker.io/pgvector/pgvector:pg16 docker.io/library/postgres:16-alpine quay.io/keycloak/keycloak:26.0 <backend-image> <frontend-image>
```
Die Namen der selbst gebauten Images zeigt `podman images`. Im Zielnetz: `podman load -i einsatzplaner-images.tar`, danach `up` ohne `--build`. Alternativ eine interne Registry betreiben und die Image-Namen anpassen.

**2. Build-Abhängigkeiten** (nur nötig, wenn im Zielnetz selbst gebaut wird):
- Python: `pip download -d wheels .` im Ordner `backend/`, später `pip install --no-index --find-links wheels .`
- npm: `npm ci` auf dem Internet-Rechner, `node_modules` bzw. den npm-Cache (`npm config get cache`) mitnehmen; im Zielnetz `npm ci --offline`.
- Playwright-Browser: Ordner `%LOCALAPPDATA%\ms-playwright` mitnehmen.
- Basis-Images für den Build (`docker.io/library/python:3.12-slim`, `docker.io/library/node:22-alpine`, `docker.io/library/nginx:1.27-alpine`) ebenfalls mit `podman save` sichern.

Empfohlen für den Betrieb: Images vor Ort fertig bauen und nur die fertigen Images ins Zielnetz bringen.

## Prüfstand
Siehe Protokoll in `docs/tickets/T-001-projektgeruest.md`.
