# UAV-Einsatzplattform – Klick-Prototyp v4

## Starten

- **Voller Funktionsumfang:** `start-server.cmd` doppelklicken. Der Prototyp öffnet sich unter http://localhost:8080/index.html. Nur so funktionieren App-Installation, Offline-Betrieb und „Karte offline speichern“, weil diese Funktionen eine Web-Adresse brauchen. Voraussetzung ist ein installiertes Python.
- **Schnell ansehen:** `index.html` direkt öffnen. Karte, Live-Wetter und alle anderen Funktionen laufen dann auch, nur Installation und Offline-Betrieb nicht.

## Was neu ist (SPEC-002, US-001 bis US-011)

Eine Übersicht, wo jede User Story im Prototyp zu finden ist, steht in der App unter **Mehr → Testaufgaben → „Abnahme“**.

| Story | Kurz |
|---|---|
| US-001 | OpenStreetMap-Karte mit amtlichen Geozonen (DIPUL, live) und fiktiven Beispielzonen; Punkte als WGS84 mit 6 Nachkommastellen; Tastaturbedienung |
| US-002 | Live-Wetter des DWD über Bright Sky, mit Quelle und Zeitstempel; Warnung bei veralteten Werten; ohne Werte nie „fliegbar“ |
| US-003 | Installierbare App mit Symbol, offline nutzbar, Karte offline speichern |
| US-004 | Offline-Warteschlange mit Zähler, automatischer Abgleich, Konfliktdialog, Audit mit ursprünglichem Zeitpunkt |
| US-005 | Sprachbefehle im Feldmodus, nur Erkennung auf dem Gerät, sonst Eingabe per Tastatur |
| US-006 | Benachrichtigungen für Nachweise, Wartung und Wetterumschwung, optional als Push |
| US-007 | PDF-Berichte (Flugbuch, Einsatz, Audit) mit Kopfzeile und „Seite x von y“ |
| US-008 | Befehlspalette mit Strg+K |
| US-009 | Rückgängig für 10 Sekunden statt Rückfrage; Freigabe eines UAV fragt weiter nach |
| US-010 | Einführung je Rolle beim ersten Login, über die Hilfe neu startbar |
| US-011 | Testaufgaben mit Zeitmessung, Pseudonymen und CSV-Export, Abgleich mit den Key Results |

## Hinweise

- Alle Personen, Einsätze, Fahrzeuge und die gelb-braunen Geozonen sind **Beispieldaten**. Echt sind nur die Kartenkacheln (© OpenStreetMap-Mitwirkende), die amtlichen Geozonen (DIPUL) und die DWD-Wetterwerte.
- Die automatische Geozonen-Prüfung nutzt im Prototyp die fiktiven Beispielzonen; die DIPUL-Zonen werden nur angezeigt.
- Sprachbedienung braucht in Chrome das deutsche Sprachpaket für die Erkennung auf dem Gerät. Ohne Paket bietet die App den Download an oder fällt auf Texteingabe zurück. Audio wird nie an einen Server geschickt.
- Offene Fragen aus SPEC-002: Zugriffsweg zum DWD aus dem Dienstnetz, und ob Push-Meldungen dort zulässig sind.
- Daten liegen nur im Browser (localStorage, Schlüssel `uav-prototyp-v4`). v1 bis v3 bleiben unverändert.
