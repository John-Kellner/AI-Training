# T-019 · Architekturdiagramme (Mermaid) in docs

| Feld | Wert |
|---|---|
| Status | in Arbeit |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-004 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude |

## Ziel
`docs/architektur.md` zeigt Systemübersicht, Datenmodell und Entwicklungsumgebung als Mermaid-Diagramme, die GitHub und gängige Markdown-Vorschauen direkt rendern.

## Akzeptanzkriterien
- [ ] Systemübersicht: PWA, Backend, Datenbank, AD (LDAPS), Behörden-Proxy mit DWD und DFS/dipul, Phase-2-Modell hinter Schnittstelle
- [ ] ER-Diagramm der 16 Tabellen aus T-004, abgeglichen mit `backend/app/models/`
- [ ] Entwicklungsumgebung: modulare Bausteine (E-019, E-021)
- [ ] Diagramme rendern fehlerfrei (Mermaid-Syntax geprüft)

## Hinweise für die Session
Quellen: `AGENTS.md`, `docs/wissen/entscheidungen.md` (E-002, E-003, E-010 bis E-012, E-017 bis E-019, E-021), `backend/app/models/`, `infra/README.md`. Kein Keycloak (E-021). Nur Soll-Architektur, die schon entschieden ist; Ungeklärtes als Annahme kennzeichnen.

## Übergabe und Protokoll
2026-12-17 · gestartet.
