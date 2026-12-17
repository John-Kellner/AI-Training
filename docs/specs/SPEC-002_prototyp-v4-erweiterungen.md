+++
id = "SPEC-002"
titel = "Prototyp v4 – Erweiterungen"
autor = "Ben"
stand = "2026-12-17"
quelle = "Verbesserungsvorschläge vom 17.12.2026, freigegeben von Ben („implementiere alles“)"
+++

# SPEC-002 – Prototyp v4: Erweiterungen

## Ziel
Der Prototyp der UAV-Plattform wird so erweitert, dass er im Feld glaubwürdig wirkt und mit
echten Nutzerinnen und Nutzern getestet werden kann: echte Karte, Live-Wetter, Offline-Betrieb,
Bedienung mit Handschuhen, proaktive Warnungen, Berichte, schnellere Bedienung und messbare Testaufgaben.

## Nutzerrollen
- **Fernpilot/in** – plant und fliegt, oft im Feld mit Handschuhen und schlechtem Netz
- **Techniker/in** – betreut Wartung und Mängel
- **Verantwortliche/r UAV-Betrieb** – führt, gibt frei, braucht Berichte
- **Prüfer/in** – prüft Flugbuch und Nachweise
- **Neue Nutzer/innen** – jede Rolle beim ersten Start
- **Usability-Testleitung** – führt Nutzertests durch und wertet sie aus

## Anforderungen
1. **A1 Echte Karte:** Einsatzplanung auf OpenStreetMap-Kacheln statt Skizze; Geozonen als Overlay mit Legende; Route/Fläche werden in Koordinaten (WGS84) gespeichert.
2. **A2 Live-Wetter DWD:** Wetterwerte kommen live aus der offenen DWD-Schnittstelle (z. B. über Bright Sky); Zeitstempel und Quelle werden angezeigt; bei Ausfall Rückfall auf zuletzt geladene Werte mit Warnhinweis.
3. **A3 Offline-Fähigkeit (PWA):** Installierbar auf Smartphone/Tablet; App-Shell und Kartenausschnitt des Einsatzgebiets offline verfügbar; Änderungen offline speichern und bei Verbindung abgleichen, Konflikte sichtbar machen.
4. **A4 Sprachbedienung Feldmodus:** Im Feldmodus Sprachbefehle wie „Punkt erledigt“, „nächster Punkt“, „Notfall“; jede erkannte Eingabe wird sichtbar und hörbar bestätigt; „Notfall“ öffnet sofort die Notfallprozedur.
5. **A5 Benachrichtigungen:** Warnungen bei ablaufenden Pilotennachweisen (30/7 Tage vorher), fälliger Wartung und Wetterumschwung bis 2 Stunden vor einem geplanten Einsatz; zentral in einer Benachrichtigungsliste und optional als Push.
6. **A6 Berichte per Knopfdruck:** Flugbuch- und Einsatzberichte als PDF mit Zeitraumfilter, Kopfzeile, Seitenzahlen und Erstellungsvermerk.
7. **A7 Befehlspalette (Strg+K):** Einsätze, UAV und Personen suchen und Aktionen direkt auslösen; vollständig per Tastatur bedienbar; Ergebnisse nach Rechten gefiltert.
8. **A8 Rückgängig statt Rückfrage:** Nicht sicherheitskritische Aktionen werden sofort ausgeführt und können 10 Sekunden lang rückgängig gemacht werden; sicherheitskritische Aktionen behalten die Bestätigung.
9. **A9 Einführung je Rolle:** Beim ersten Start eine kurze, überspringbare Tour passend zur Rolle; später erneut aufrufbar.
10. **A10 Klickbare Testaufgaben:** Testszenarien (z. B. „Plane einen Einsatz morgen um 9 Uhr“) mit Zeitmessung, Erfolgskriterium und Export der Ergebnisse zum Abgleich mit den Key Results.

## Rahmenbedingungen
- Barrierefreiheit nach BITV 2.0 bleibt erhalten (Tastatur, Fokus, Kontraste, Touch-Ziele ≥ 48 px)
- Datenschutz: Sprachverarbeitung im Browser, keine Audioaufzeichnung; Testergebnisse pseudonymisiert
- Alle Änderungen und sicherheitsrelevanten Aktionen im Audit-Log
- Externe Dienste (Kartenkacheln, DWD) mit Quellenangabe und Lizenzhinweis

## Nicht im Umfang
- Echte Jira- oder Backend-Anbindung über den Prototyp hinaus (Jira bleibt gemockt)
- Native Apps im Store

## Offene Fragen
- Welcher DWD-Zugriffsweg ist im Dienstnetz erlaubt (direkt oder über Proxy)?
- Ist Push im Dienstnetz zulässig oder nur In-App-Benachrichtigungen?
