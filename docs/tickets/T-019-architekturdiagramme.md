# T-019 · Architekturdiagramme (Mermaid) in docs

| Feld | Wert |
|---|---|
| Status | erledigt |
| Phase | MVP |
| Userstory | – |
| Abhängig von | T-004 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude |

## Ziel
`docs/architektur.md` zeigt Systemübersicht, Datenmodell und Entwicklungsumgebung als Mermaid-Diagramme, die GitHub und gängige Markdown-Vorschauen direkt rendern.

## Akzeptanzkriterien
- [x] Systemübersicht: PWA, Backend, Datenbank, AD (LDAPS), Behörden-Proxy mit DWD und DFS/dipul, Phase-2-Modell hinter Schnittstelle
- [x] ER-Diagramm der 16 Tabellen aus T-004, abgeglichen mit `backend/app/models/`
- [x] Entwicklungsumgebung: nativ ohne Container (E-023, E-021)
- [x] Diagramme rendern fehlerfrei (vom Nutzer abgenommen)

## Hinweise für die Session
Quellen: `AGENTS.md`, `docs/wissen/entscheidungen.md` (E-002, E-003, E-010 bis E-012, E-017 bis E-019, E-021), `backend/app/models/`, `infra/README.md`. Kein Keycloak (E-021). Nur Soll-Architektur, die schon entschieden ist; Ungeklärtes als Annahme kennzeichnen.

## Übergabe und Protokoll
2026-12-17 · Stand: Review. `docs/architektur.md` mit drei Diagrammen (Systemübersicht, ER-Diagramm der 16 Tabellen, Entwicklungsumgebung). ER-Beziehungen aus den ForeignKeys in `backend/app/models/` abgeleitet. Mermaid v11 im Vorschau-Widget gerendert (Fehlerausgabe dort nicht ausgewertet, bitte auf GitHub gegenprüfen). Spalten bewusst weggelassen (Quelle: Modelle). Audit-Log noch nicht als Tabelle (T-003). Bei Änderungen an E-Einträgen Diagramme nachziehen.

2026-12-17 · Vom Nutzer als **erledigt** abgenommen.
