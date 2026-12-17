# T-022 · Frontend-Redesign auf AAA-Niveau

| Feld | Wert |
|---|---|
| Status | Review |
| Phase | MVP |
| Userstory | US-15 |
| Abhängig von | T-017 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude |

## Ziel
Die Oberfläche wirkt hochwertig und bleibt dabei WCAG AAA: Text mindestens 7:1, Status nie nur über Farbe, große Touch-Ziele, hell, im Freien lesbar. Nutzerurteil zum Stand von T-017: „mega hässlich".

## Akzeptanzkriterien
- [x] Neue Gestaltung (Typografie, Hierarchie, Karten, Status-Hero, Messwert-Kacheln) auf Basis der Tokens
- [x] `npm run kontrast` und alle Playwright-Tests grün, Text mindestens 7:1
- [x] Touch-Ziele mindestens 52 px, Fokus gut sichtbar, Bedienung per Tastatur
- [x] Smartphone- und Tablet-Ansicht geprüft (Screenshot)
- [x] `frontend/DESIGNSYSTEM.md` nachgezogen

## Hinweise für die Session
E-006, E-020 (Kontrastziele), Prototyp `prototyp/`. Corporate Design offen (F-006). Gestaltung ist Geschmackssache: Abnahme durch den Nutzer.

## Übergabe und Protokoll
2026-12-17 · Stand: Review. Neue Tokens und Komponenten, Prüfseite mit Status-Hero, Kacheln mit Balken (Muster zusätzlich zur Farbe) und Stundenverlauf. `npm run kontrast` 27 Paare erfüllt, 19 Playwright-Tests grün (Smartphone 375 px und Tablet 768 px ohne Überlauf). Gefallen ist Geschmackssache: Abnahme und Änderungswünsche durch den Nutzer.
