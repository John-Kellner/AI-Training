# T-001 · Projektgerüst und Entwicklungsumgebung

| Feld | Wert |
|---|---|
| Status | erledigt |
| Phase | MVP |
| Userstory | – |
| Abhängig von | – |
| Blockiert durch | – |
| Session | 2026-12-17, Claude (Session T-001) |

## Ziel
Lauffähiges Grundgerüst, auf dem alle weiteren Tickets aufbauen.

## Akzeptanzkriterien
- [x] Tech-Stack bestätigt (E-010): FastAPI, PostgreSQL mit pgvector, React-PWA, Keycloak, Docker Compose
- [x] Repo-Struktur backend/ frontend/ infra/
- [ ] Compose startet alle Dienste lokal (Podman, E-017): ausgelagert nach T-018
- [x] Testkommandos laufen (pytest, Playwright): Playwright 1 Test grün, pytest 1 Test grün (2026-12-17)
- [x] Alle Images offline installierbar dokumentiert (infra/README.md; Ablauf nicht praktisch geprüft)

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (–), passende Einträge in `docs/wissen/`.

## Übergabe und Protokoll
**2026-12-17, Abnahme** · Vom Nutzer als **erledigt** abgenommen. Der offene Compose-Start mit Podman ist nach T-018 ausgelagert (blockiert durch F-012).

**2026-12-17, Ersatz für Container (Hauptsession)**

Portables PostgreSQL 16.16 in `.tools/pgsql` eingerichtet (E-018), Skript `infra/dev-db.ps1`. Geprüft: init (Datenbank `einsatzplaner` angelegt), start, status, Verbindung mit Passwort per `psql`, stop. Das Compose-Kriterium bleibt offen (F-012), Backend und Frontend laufen lokal.

**2026-12-17, Podman-Versuch (Hauptsession)**

WSL2 (ohne Distribution), Podman 5.8.10 (CLI) und `podman-compose` (in `.tools/`) installiert. Nach Neustart scheitert `podman machine init`: Der Rechner ist eine QEMU-VM ohne geschachtelte Virtualisierung (N-007). Halb angelegte VM und ca. 1 GB Image-Reste wieder entfernt. Das Compose-Kriterium bleibt offen, bis F-012 geklärt ist.

**2026-12-17, Nachprüfung (Hauptsession)**

Python 3.12.10 per winget installiert (python.org, Benutzer-Installation). Im Backend `.venv` angelegt, `pip install -e ".[dev]"`, `pytest -v`: **1 passed**. Hinweis: Starlette meldet eine Deprecation-Warnung (`httpx` im TestClient), harmlos, später bereinigen. Docker fehlt weiterhin, daher bleibt „Docker Compose startet alle Dienste" offen.

**2026-12-17, Session T-001**

Gebaut: `backend/` (FastAPI, `GET /api/health`, pytest-Test, Dockerfile), `frontend/` (React + Vite, PWA-Manifest und Service Worker über vite-plugin-pwa, leere Startseite, Playwright-Test, nginx-Dockerfile), `infra/` (docker-compose.yml mit pgvector/pgvector:pg16, Keycloak 26 mit eigener Postgres-DB, Backend, Frontend; `.env.example` nur Platzhalter; `infra/README.md` mit Start, Tests und Offline-Anleitung).

**Geprüft:** Frontend `npm install`, `npm run build` (PWA wird erzeugt) und `npm run test:e2e` (Playwright, 1 Test grün).

**Nicht geprüft (Umgebung):** Auf diesem Rechner fehlen Docker und Python. Daher sind `docker compose up` und `pytest` nicht gelaufen, die zwei Kriterien bleiben offen. Das Backend-Gerüst ist nur gelesen, nicht ausgeführt.

**Nächste Schritte für den Nutzer:** Auf einem Rechner mit Docker und Python 3.12 `infra/README.md` durchgehen (`docker compose up --build`, `pytest`). Danach Kriterien abhaken. Offene Kleinigkeiten: PWA-Icons fehlen (leeres `icons`-Array), Keycloak läuft noch im `start-dev`-Modus (T-002), Image-Versionen sind Annahmen und im Zielnetz zu prüfen.
