# T-025 · Multi-Monitor: Ansichten in separate Fenster auslagern

| Feld | Wert |
|---|---|
| Status | blockiert |
| Phase | MVP |
| Userstory | US-16 (Akzeptanzkriterium 2) |
| Abhängig von | T-002, T-023 |
| Blockiert durch | F-014 |
| Session | – |

## Ziel
Ein Nutzer am Desktop kann eine unterstützte Ansicht (z. B. Karte, Einsatzliste, Flugbarkeits-Ampel) in ein eigenes Fenster auslagern und auf einem zweiten Monitor nutzen. Zustand, Daten und Anmeldung bleiben in allen Fenstern gleich.

## Akzeptanzkriterien
- [ ] Liste der auslagerbaren Ansichten festgelegt und bestätigt (F-014)
- [ ] Jede dieser Ansichten lässt sich per Knopf in ein separates Fenster öffnen und ist dort ohne den Rest der Oberfläche sinnvoll nutzbar (eigene schlanke Fensterhülle)
- [ ] Die Anmeldung gilt in allen Fenstern, Abmelden in einem Fenster beendet die Sitzung in allen
- [ ] Änderungen in einem Fenster (z. B. gewählter Einsatz, Datum, Drohne, Filter) erscheinen ohne Neuladen in den anderen Fenstern
- [ ] Daten werden nicht widersprüchlich angezeigt: ein gemeinsamer Datenstand, Aktualisierung in allen Fenstern gleichzeitig
- [ ] Wird ein Fenster geschlossen oder der Monitor getrennt, geht kein Zustand verloren, die Ansicht ist im Hauptfenster wieder erreichbar
- [ ] Test mit zwei Fenstern (automatisiert) und Beschreibung der Bedienung mit zwei Monitoren

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-16), `docs/wissen/` (N-008, E-021, F-014).
Technische Richtung (Vorschlag, noch nicht entschieden): Browser-Fenster der PWA, Zustand zwischen den Fenstern per `BroadcastChannel` oder Shared Worker, Sitzung über die gemeinsame Browser-Sitzung. Entscheidung dazu im Wissensboard als Entscheidung eintragen.
Offline-Verhalten (T-016) mitdenken: Fenster teilen sich den lokalen Speicher und die Sync-Warteschlange. Mehrere Fenster dürfen die Synchronisation nicht doppelt auslösen.
Nur am Desktop. Auf dem Smartphone entfällt die Funktion (T-024).

## Übergabe und Protokoll
_noch leer_
