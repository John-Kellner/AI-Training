# Klärungsliste: offene Fragen

Stand 2026-12-17. Auszug aus [offene-fragen.md](offene-fragen.md) mit den **noch offenen** Fragen, sortiert nach Dringlichkeit, zum Abarbeiten mit dem Nutzer oder zum Weitergeben. Maßgeblich bleibt `offene-fragen.md`. Beantwortete Fragen dort als Entscheidung in `entscheidungen.md` eintragen (Skill `wissensboard`).

Vorschläge und Annahmen sind von Claude und nicht bestätigt.

## A. Blockiert Tickets

### F-011 · Benachrichtigungskanal im Behördennetz
- **Frage:** In-App, E-Mail oder Push? Gibt es einen internen Mailserver, den die App nutzen darf?
- **Blockiert:** T-013 (Benachrichtigung bei Wetter-Verschlechterung, US-5)
- **Vorschlag:** Zuerst In-App (kein Zusatzdienst nötig), E-Mail später über den internen Mailserver.
- **Antwort:** _offen_

### F-012 · Container im Betrieb auf den Behörden-Servern
- **Frage:** Sind Podman oder Docker im Betrieb erlaubt? (In der Entwicklung gibt es keine Container mehr, E-023.)
- **Blockiert:** T-018 (Compose-Start prüfen). Beeinflusst auch, wie die App ausgeliefert wird.
- **Vorschlag:** Mit der IT klären. Ohne Container wäre eine native Installation (Dienste auf dem Server) der Ausweg.
- **Antwort:** _offen_

### F-013 · Funktionen je Rolle auf dem Smartphone
- **Frage:** Welche Funktionen stehen je Rolle mobil zur Verfügung, welche nur am Desktop?
- **Blockiert:** T-024 (Oberfläche je Rolle, US-16)
- **Annahme:** Pilot und Feldfunktionen (Flugbarkeits-Check, Flugprotokoll, Offline-Einsätze) mobil. Planung, Wartungspflege, Import, Administration und Audit nur am Desktop.
- **Antwort:** _offen_

### F-014 · Ansichten für den zweiten Monitor
- **Frage:** Welche Ansichten sollen sich in ein eigenes Fenster auslagern lassen, und für welche Rollen?
- **Blockiert:** T-025 (Multi-Monitor, US-16)
- **Vorschlag:** Karte mit Geozonen, Einsatzliste und Flugbarkeits-Ampel, vor allem für den Einsatzplaner.
- **Antwort:** _offen_

## B. Schließt Tickets ab oder schärft sie

### F-006 · Corporate Design der Behörde
- **Frage:** Farben, Logo, Schrift? Lesbarkeit und Ampelfarben haben Vorrang (US-15).
- **Wirkt auf:** T-017 (ein Kriterium offen), T-022
- **Stand:** Platzhalterfarben aus dem Prototyp, zentral austauschbar.
- **Antwort:** _offen_

### F-003 · Echte Drohnenwerte (teilweise beantwortet)
- **Frage:** Welche Drohnenmodelle, Grenzwerte (Wind, Böen, Sicht, Temperatur), Wartungsintervalle und Pilotenqualifikationen gelten wirklich?
- **Wirkt auf:** Datenmodell, T-005, T-009, T-010
- **Stand:** Es gelten Testwerte (E-016, `testwerte-drohnen.md`).
- **Antwort:** _offen_

### F-015 · Endgeräte, Browser, Mindestgröße
- **Frage:** Welche Endgeräte, Browser und Mindestbildschirmgrößen sind Pflicht? Muss die PWA installierbar sein?
- **Wirkt auf:** T-023 (startet mit der Annahme)
- **Annahme:** Aktuelles Chrome und Edge, kleinste Breite 320 px, Tablet ab 768 px, Desktop ab 1200 px.
- **Antwort:** _offen_

### F-005 · Kerberos-SSO (teilweise beantwortet)
- **Frage:** Ist Single Sign-on im Behördennetz gewünscht?
- **Wirkt auf:** T-002
- **Stand:** Start ohne SSO (E-014), später mit der IT klären.
- **Antwort:** _offen_

## C. Rahmen und Organisation

### F-007 · Git-Remote
- **Frage:** Welcher Remote gilt offiziell (GitHub, Shared Folder oder Server der Behörde)?
- **Stand:** Der Eintrag im Board lautet noch „aktuell bewusst lokal“ und ist veraltet. Es gibt inzwischen GitHub (`origin`) und den Shared Folder (`vibe`). Beide haben unterschiedliche Linien von `main`. AGENTS.md Regel 7 („noch kein Remote“) muss nach der Antwort angepasst werden.
- **Antwort:** _offen_

### F-008 · Haftungstext für die Entscheidungshilfe
- **Frage:** Wie lautet der rechtliche Hinweis zur Verantwortung des Piloten?
- **Wirkt auf:** Hinweistext in der UI (N-005)
- **Antwort:** _offen_

### F-009 · Umfang von Phase 2
- **Frage:** Gehören Lager, Logistik und Projektdaten (nur in Vision 1) in Phase 2?
- **Wirkt auf:** Roadmap
- **Antwort:** _offen_

## Übersicht

| Frage | Thema | Blockiert | Priorität |
|---|---|---|---|
| F-011 | Benachrichtigungskanal | T-013 | A |
| F-012 | Container im Betrieb | T-018 | A |
| F-013 | Mobile Funktionen je Rolle | T-024 | A |
| F-014 | Ansichten für Monitor 2 | T-025 | A |
| F-006 | Corporate Design | T-017, T-022 | B |
| F-003 | Echte Drohnenwerte | T-005, T-009, T-010 | B |
| F-015 | Geräte und Browser | T-023 | B |
| F-005 | Kerberos-SSO | T-002 | B |
| F-007 | Git-Remote | Zusammenarbeit | C |
| F-008 | Haftungstext | UI-Hinweis | C |
| F-009 | Umfang Phase 2 | Roadmap | C |
