---
name: wissensboard
description: Pflegt das Wissensboard im Repo (AGENTS.md und docs/wissen/) als gemeinsame Informationsquelle für Agents und Entwickler. Nutzen, sobald neue Nutzererkenntnisse, Fachwissen, Entscheidungen oder beantwortete offene Fragen auftauchen, auch wenn der Nutzer nicht ausdrücklich darum bittet.
---

# Wissensboard pflegen

Das Board besteht aus:
- `AGENTS.md` (Einstieg, feste Regeln, kurz halten)
- `docs/wissen/entscheidungen.md` (E-NNN)
- `docs/wissen/nutzererkenntnisse.md` (N-NNN)
- `docs/wissen/offene-fragen.md` (F-NNN, Tabelle)
- `docs/wissen/README.md` (Index und Statuszahlen)

## Wann
Immer wenn im Gespräch oder bei der Arbeit etwas Neues über Nutzer, Umfeld, Fachlichkeit, Technik oder eine getroffene Wahl auftaucht. Nicht für Plaudereien oder rein temporäre Details.

## Ablauf
1. **Einordnen:**
   - Nutzer hat etwas entschieden → Entscheidung (E)
   - Wir haben etwas über Nutzer/Arbeitsweise/Umfeld gelernt → Nutzererkenntnis (N)
   - Etwas ist ungeklärt → Offene Frage (F)
   - Frage wurde beantwortet → Frage auf „beantwortet in E-NNN" setzen und Entscheidung anlegen
2. **Duplikate prüfen:** Vorhandene Einträge lesen. Aktualisieren statt doppelt anlegen. Geänderte Entscheidung: neuen Eintrag anlegen, alten auf „ersetzt durch E-NNN" setzen, nie löschen.
3. **Eintrag schreiben:** nächste freie ID (Datei direkt vorher neu lesen und gleich danach committen, denn parallele Ticket-Sessions schreiben ins selbe Board. Am 2026-12-17 gab es so eine doppelte E-015), Datum (absolut, JJJJ-MM-TT), Entscheidung/Erkenntnis, Folgen fürs Produkt, Quelle. Eigene Vorschläge oder Vermutungen ausdrücklich als *Annahme* oder *Vorschlag* kennzeichnen, nie als bestätigten Fakt.
4. **Mitziehen:**
   - `docs/wissen/README.md`: Statuszahlen und Datum aktualisieren.
   - `AGENTS.md` nur ändern, wenn es eine feste Rahmenbedingung oder Arbeitsregel betrifft. Kurz halten.
   - Betroffene Userstories in `docs/` anpassen.
5. **Committen** im selben Zug, Nachricht mit Präfix `wissen:`, z. B. `wissen: E-009 Wetterquelle DWD`.
6. **Nutzer kurz informieren:** welche IDs angelegt oder geändert wurden.

## Regeln
- Keine personenbezogenen Daten (Namen Dritter, E-Mail-Adressen), Zugangsdaten oder echten Einsatzdaten eintragen.
- Kurz und sachlich schreiben, auf Deutsch.
- Nichts pushen ohne Freigabe des Nutzers.
- Widerspruch zu bestehendem Wissen: nicht überschreiben, sondern dem Nutzer melden und nachfragen.
