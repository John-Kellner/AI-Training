---
name: ticket
description: Verwaltet das Ticketsystem im Repo (docs/tickets/) nach dem Prinzip "eine Session pro Ticket". Nutzen, wenn Arbeit geplant, begonnen, fortgesetzt, übergeben oder abgeschlossen wird, oder wenn der Nutzer nach dem Stand der Tickets fragt.
---

# Tickets im Repo

Tickets liegen in `docs/tickets/T-NNN-*.md`, der Index in `docs/tickets/README.md`, die Vorlage in `docs/tickets/TEMPLATE.md`. Regeln für Sessions stehen in der README dort. Lies sie zuerst.

## Neues Ticket anlegen
1. Nächste freie ID `T-NNN` aus dem Index nehmen.
2. Vorlage kopieren, Dateiname `T-NNN-kurztitel.md`.
3. Zuschnitt: Das Ticket muss in **einer** Session fertig werden (deutlich unter ca. 400k Token, dort greift Autocompact). Sonst in mehrere Tickets teilen.
4. Abhängigkeiten (T-…) und Blocker (F-…) eintragen. Mit offenem Blocker: Status `blockiert`.
5. Index in der README ergänzen, committen (`T-NNN: angelegt`).

## Session starten
1. Lesen: `AGENTS.md`, das Ticket, die verlinkte Userstory, genannte E-/N-/F-Einträge in `docs/wissen/`.
2. Nicht starten, wenn Abhängigkeiten nicht `erledigt` sind oder ein Blocker offen ist. Stattdessen dem Nutzer melden.
3. Status auf `in Arbeit`, Session (Datum, Name) eintragen, Index aktualisieren, committen.

## Während der Arbeit
- Nur den Umfang des Tickets bearbeiten. Zusätzliche Arbeit wird ein neues Ticket.
- Neues Wissen oder neue Entscheidungen: Skill `wissensboard` nutzen.
- Akzeptanzkriterien abhaken, sobald erfüllt und geprüft (Tests laufen lassen).

## Übergabe (Session endet unfertig oder Kontext wird groß, ab ca. 350k Token)
1. Ins Protokoll des Tickets: Datum, Stand, getroffene Entscheidungen, nächste Schritte, offene Dateien/Branches.
2. Status bleibt `in Arbeit`, Commit `T-NNN: Übergabe`.
3. Eine neue Session setzt am selben Ticket fort.

## Abschluss
1. Alle Akzeptanzkriterien abgehakt und nachweisbar (Test, Screenshot, Commit).
2. Status auf `Review`. **`erledigt` setzt der Nutzer** nach Prüfung.
3. Index aktualisieren, Commit `T-NNN: <Ergebnis>`.
4. Freigewordene Tickets (die von diesem abhingen) im Index von `blockiert` auf `offen` setzen, sofern kein anderer Blocker bleibt.

## Regeln
- Kein Push ohne Freigabe des Nutzers.
- Keine personenbezogenen Daten oder echten Einsatzdaten in Tickets.
- Status immer in Ticket **und** Index gleich halten.
