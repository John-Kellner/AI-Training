# T-020 · Infra auf „ohne Podman in der DEV" umbauen

| Feld | Wert |
|---|---|
| Status | erledigt |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude |

## Ziel
`infra/` und die zugehörigen Tickets spiegeln E-023: In der Entwicklung gibt es kein Podman. Standard ist `infra\dev.ps1` mit portablem PostgreSQL. Container und Compose bleiben als Betriebs-Option erhalten (Annahme, E-017).

## Akzeptanzkriterien
- [x] `infra/README.md`: DEV-Weg (`dev.ps1`, portables PostgreSQL) steht vorn, keine Podman-Einrichtung für die DEV mehr
- [x] Container, Compose und Offline-Paket als „Betrieb (noch ungeklärt)" abgegrenzt
- [x] Kommentare in `docker-compose.yml` und `dev-db.ps1` angepasst, Compose-Inhalt unverändert
- [x] T-018 und F-012 auf den neuen Stand gebracht (Index und Ticket gleich)

## Hinweise für die Session
Quellen: E-023, E-017, E-018, E-019, E-021. Historische Einträge (T-001-Protokoll, N-007) bleiben unverändert.

## Übergabe und Protokoll
2026-12-17 · Stand: Review. `infra/README.md` neu: DEV nativ vorn, Container/Compose/Offline-Paket als „Betrieb (Annahme)" abgegrenzt, Podman-Einrichtung entfernt. Kommentare in `docker-compose.yml` (Inhalt unverändert, geprüft) und `dev-db.ps1` (Parser ohne Fehler). T-018 umgewidmet (nur Betrieb), F-012 auf Betrieb eingegrenzt. Historisches (T-001-Protokoll, N-007) bewusst unverändert. Nicht praktisch geprüft: Start mit `dev.ps1` nach der Textänderung (nur Kommentare geändert).

2026-12-17 · Vom Nutzer als **erledigt** abgenommen.
