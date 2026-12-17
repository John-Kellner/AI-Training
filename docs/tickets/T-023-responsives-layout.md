# T-023 · Responsives Layout für Smartphone, Tablet und Desktop

| Feld | Wert |
|---|---|
| Status | offen |
| Phase | MVP |
| Userstory | US-16 (Akzeptanzkriterium 1) |
| Abhängig von | T-017, T-022 |
| Blockiert durch | – (Annahme zu F-015, siehe Hinweise) |
| Session | – |

## Ziel
Die App-Hülle (Navigation, Seitenaufbau, Kernaktionen) passt sich an Smartphone, Tablet und Desktop an, ohne horizontalen Scrollbalken und ohne abgeschnittene Elemente. Sie ist die Grundlage für T-024 (Rollen und Funktionsreduktion) und T-025 (Multi-Monitor).

## Akzeptanzkriterien
- [ ] Drei Geräteklassen mit festen Breakpoints definiert (Smartphone, Tablet, Desktop) und im Designsystem dokumentiert
- [ ] Navigation wechselt je Geräteklasse (z. B. untere Leiste mobil, Seitenleiste am Desktop), alle Kernaktionen bleiben erreichbar
- [ ] Bei jeder Breite von 320 bis 2560 px kein horizontaler Scrollbalken und keine abgeschnittenen Elemente (automatischer Test mit mehreren Viewport-Größen, dazu Screenshots)
- [ ] Wechsel der Viewport-Größe im laufenden Betrieb (Drehen, Fenster ziehen) verliert keinen Zustand und keine Eingaben
- [ ] Touch-Ziele und Kontrast aus US-15 und T-017 gelten auf allen Geräteklassen weiter
- [ ] Bei sehr breiten Fenstern und mehreren Monitoren wird der Platz sinnvoll genutzt (maximale Inhaltsbreite oder mehrspaltig), nicht nur gestreckt

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-16, US-15), `docs/wissen/` (N-008, E-006, E-020, F-015).
Aufbauen auf dem Designsystem aus T-017 und dem Redesign aus T-022 (dort ist die Smartphone- und Tablet-Ansicht schon einmal geprüft worden). T-017 und T-022 müssen `erledigt` sein.
Annahme bis zur Antwort auf F-015: aktuelle Versionen von Chrome und Edge, kleinste Breite 320 px, Tablet ab 768 px, Desktop ab 1200 px. Echte Geräte bei Sonnenlicht und mit Handschuhen sind nicht Teil dieses Tickets.
Nicht Teil dieses Tickets: welche Funktionen je Rolle und Gerät sichtbar sind (T-024) und das Auslagern in Fenster (T-025).

## Übergabe und Protokoll
_noch leer_
