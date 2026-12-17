# infra – Docker Compose

Lokale Umgebung: PostgreSQL + pgvector, Keycloak (mit eigener DB), Backend, Frontend. Keine Cloud-Dienste, keine Telemetrie (E-002).

## Start
```powershell
cd infra
copy .env.example .env   # Platzhalter durch lokale Werte ersetzen
docker compose up --build
```
- Frontend: http://localhost:3000 · Backend-Health: http://localhost:8000/api/health · Keycloak: http://localhost:8080

Keycloak läuft hier im Entwicklungsmodus (`start-dev`). Realm, AD-Anbindung und Produktivbetrieb folgen in T-002.

## Tests
```powershell
cd backend; python -m venv .venv; .venv\Scripts\activate; pip install -e ".[dev]"; pytest
cd frontend; npm ci; npx playwright install chromium; npm run test:e2e
```

## Offline-Installation (Behördennetz ohne Internet)
Auf einem Rechner mit Internet vorbereiten, dann per Datenträger in das Zielnetz bringen.

**1. Container-Images** (Versionen siehe `docker-compose.yml` und die `FROM`-Zeilen der Dockerfiles):
```powershell
docker compose build
docker pull pgvector/pgvector:pg16
docker pull postgres:16-alpine
docker pull quay.io/keycloak/keycloak:26.0
docker save -o einsatzplaner-images.tar pgvector/pgvector:pg16 postgres:16-alpine quay.io/keycloak/keycloak:26.0 einsatzplaner-backend einsatzplaner-frontend
```
Im Zielnetz: `docker load -i einsatzplaner-images.tar`, danach `docker compose up` (ohne `--build`). Alternativ eine interne Registry betreiben und die Image-Namen anpassen.

**2. Build-Abhängigkeiten** (nur nötig, wenn im Zielnetz selbst gebaut wird):
- Python: `pip download -d wheels .` im Ordner `backend/`, später `pip install --no-index --find-links wheels .`
- npm: `npm ci` auf dem Internet-Rechner, `node_modules` bzw. den npm-Cache (`npm config get cache`) mitnehmen; im Zielnetz `npm ci --offline`.
- Playwright-Browser: Ordner `%LOCALAPPDATA%\ms-playwright` mitnehmen.
- Basis-Images für den Build (`python:3.12-slim`, `node:22-alpine`, `nginx:1.27-alpine`) ebenfalls mit `docker save` sichern.

Empfohlen für den Betrieb: Images vor Ort fertig bauen und nur die fertigen Images ins Zielnetz bringen.

## Prüfstand
Siehe Protokoll in `docs/tickets/T-001-projektgeruest.md`.
