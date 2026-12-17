# T-024 · Aufgabenspezifische Oberfläche je Rolle und Funktionsreduktion auf dem Smartphone

| Feld | Wert |
|---|---|
| Status | blockiert |
| Phase | MVP |
| Userstory | US-16 (Akzeptanzkriterien 3 und 4) |
| Abhängig von | T-002, T-023 |
| Blockiert durch | F-013 |
| Session | – |

## Ziel
Jede Rolle sieht beim Einstieg zuerst die Ansichten, Felder und Aktionen ihrer Aufgabe. Auf dem Smartphone stehen nur die dafür vorgesehenen Funktionen zur Verfügung, der Rest ist ausgeblendet oder mit einem Hinweis auf die Desktop-Nutzung versehen.

## Akzeptanzkriterien
- [ ] Zentrale Funktionsmatrix (Funktion × Rolle × Geräteklasse) als Konfiguration im Frontend, bestätigt durch den Nutzer (F-013)
- [ ] Startansicht und Navigation richten sich nach der Rolle aus dem AD (T-002): Pilot, Einsatzplaner, Wartungstechniker, Admin, Auditor
- [ ] Aufgabenfremde Ansichten, Felder und Aktionen sind ausgeblendet oder zurückgestellt, nicht nur optisch versteckt: das Backend prüft die Rechte unabhängig von der Oberfläche (E-013)
- [ ] Auf dem Smartphone sind alle für mobil vorgesehenen Kernfunktionen vorhanden
- [ ] Nicht mobil vorgesehene Funktionen sind auf dem Smartphone ausgeblendet oder zeigen einen verständlichen Hinweis auf die Desktop-Nutzung (Wort und Symbol, nicht nur Farbe)
- [ ] Test je Rolle und Geräteklasse prüft, was sichtbar ist und was nicht

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-16, US-10), `docs/wissen/` (N-008, E-013, E-021, F-013).
Blockiert, bis F-013 beantwortet ist. Erste Annahme aus US-16: Pilot und Feldfunktionen (E1, E4, US-14) mobil, Planung, Wartungspflege, Import, Administration und Audit am Desktop. Bei Freigabe der Annahme durch den Nutzer kann das Ticket auch ohne ausführliche Antwort starten.
Sichtbarkeit in der Oberfläche ist nur Bedienkomfort und kein Zugriffsschutz. Die Rechte erzwingt das Backend (T-002).

## Übergabe und Protokoll
_noch leer_
