# T-017 · Designsystem: hell, hoher Kontrast, große Bedienelemente

| Feld | Wert |
|---|---|
| Status | Review |
| Phase | MVP |
| Userstory | US-15 |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude (Side-Session T-017) |

## Ziel
Einheitliche, bei Tageslicht gut lesbare Oberfläche.

## Akzeptanzkriterien
- [x] Hell, hoher Kontrast, nachgemessen (Kontrast der Textfarben prüfen): alle Textpaare ≥ 7:1, Tabelle in `frontend/DESIGNSYSTEM.md`, Test „alle Token-Paare erreichen ihr Ziel"
- [x] Status immer mit Symbol und Wort: `StatusAmpel`, `StatusChip`, Tests „Status nie nur über Farbe"
- [x] Touch-Flächen mindestens ca. 52 px: Test prüft alle Bedienelemente bei 375 und 768 px Breite
- [ ] Corporate Design der Behörde eingearbeitet, sobald F-006 beantwortet ist (bis dahin Platzhalter-Farben aus dem Prototyp). **Offen:** F-006 unbeantwortet. Platzhalter liegen zentral im Block „Markenfarben“ in `frontend/src/design/tokens.css`.
- [x] Referenz: prototyp/prototyp-flugbarkeit.html (Farben, Ampel, Faktorliste, Navigation übernommen)

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-15), passende Einträge in `docs/wissen/`.

## Übergabe und Protokoll
**2026-12-17, Claude (Side-Session T-017), Status Review**
- Ergebnis: Designsystem in `frontend/src/design/` mit Tokens (`tokens.css`, alle Farben, Schrift, Abstände, Mindestmaße als CSS-Variablen), Komponenten `AppHeader`, `Button`, `TextField`, `SelectField`, `Card`, `Hinweis`, `StatusAmpel`, `StatusChip` und `BottomNav`. Die Startseite (`src/Startseite.jsx`) zeigt alle Komponenten mit Demo-Daten, inklusive Prüf-Formular wie im Prototyp. Doku: `frontend/DESIGNSYSTEM.md`.
- Kontrast: `npm run kontrast` berechnet alle 22 Farbpaare aus `tokens.css`. Alle Textpaare ≥ 7:1 (kleinster Wert 7,33:1, Weiß auf Rot), alle Formen ≥ 3:1. Zwei Prototyp-Farben verfehlten das Ziel und wurden abgedunkelt: Grün #0A6B2B → #0A5C25, Fokus #FF8A00 → #9A3D00 (E-020, Vorschlag).
- Ergänzt: vierter Ampelzustand `unknown` („? UNBEKANNT“) für fehlende Daten. Die Navigation nutzt einfarbige Textsymbole statt Emojis, weil Emojis blass wirkten. `src/styles.css` entfernt. Playwright läuft mit `locale: de-DE`.
- Tests: `npm run build` grün, `npm run test:e2e` 13 von 13 grün (Symbol und Wort bei allen Statuselementen, Zustände ohne Farbe unterscheidbar, Touch ≥ 52 px und kein waagerechter Überlauf bei 375 und 768 px, Navigation unten, Kontrast der Tokens und der gerenderten Ampeln, hell trotz Dunkelmodus des Geräts). Sichtprüfung per Screenshot bei 390 px.
- Offen: Kriterium Corporate Design wartet auf F-006. Nicht geprüft: echte Geräte bei Sonnenlicht und Bedienung mit Handschuhen.
