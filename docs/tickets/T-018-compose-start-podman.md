# T-018 · Compose-Start prüfen (nur Betrieb, nicht DEV)

| Feld | Wert |
|---|---|
| Status | blockiert |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-001 |
| Blockiert durch | F-012 |
| Session | – |

## Ziel
Die Compose-Umgebung startet nachweislich mit einer Container-Laufzeit der Zielumgebung (Podman oder Docker). Offener Rest aus T-001. Seit E-023 gibt es in der DEV keine Container, das Ticket betrifft nur noch den möglichen Betrieb und ist erst relevant, wenn die IT Container auf den Servern zulässt.

## Akzeptanzkriterien
- [ ] Auf einem Rechner mit WSL2 + Podman (oder Linux-Server) `up -d db` startet die Datenbank, Health-Check grün
- [ ] `up -d --build` startet db, backend, frontend; `http://localhost:8000/api/health` liefert `{"status": "ok"}`, Frontend unter Port 3000 erreichbar
- [ ] Tatsächlicher RAM- und Plattenbedarf je Baustein gemessen und in `infra/README.md` statt der Richtwerte eingetragen
- [ ] Offline-Paket (`podman save` / `podman load`) einmal praktisch durchgespielt

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `infra/README.md`, `docs/wissen/` (E-017, E-019, N-007, F-012).
Nicht auf dem Rechner des Nutzers ausführbar (VM ohne geschachtelte Virtualisierung, N-007). Braucht einen Server oder Rechner mit Container-Laufzeit. Stand 2026-12-17: durch E-023 aus der DEV genommen, bleibt blockiert, bis die IT den Container-Betrieb klärt (F-012).

## Übergabe und Protokoll
**2026-12-17** · Aus T-001 ausgelagert, als der Nutzer T-001 abgenommen hat.
