+++
id = "SPEC-001"
titel = "Einsatzplanung UAV-Plattform"
autor = "Ben"
stand = "2026-12-17"
quelle = "apps/v1/index.html (Ansicht Einsatzplanung)"
+++

# SPEC-001 – Einsatzplanung UAV-Plattform

> Beispiel-Spezifikation, abgeleitet aus dem Prototyp `apps/v1/index.html`.
> Sie dient als erster Durchlauf der Pipeline und kann fachlich überarbeitet werden.

## Ziel
Fernpilotinnen und Fernpiloten planen einen UAV-Einsatz vollständig in der Plattform:
Route oder Fläche festlegen, gegen Wetter, Fahrzeuggrenzen und Geozonen prüfen,
betroffene Stellen anmelden und die Planung bei Bedarf an die Crew übergeben.
Erfolg: Ein Einsatz ist ohne Medienbruch in unter 10 Minuten startklar geplant.

## Nutzerrollen
- **Fernpilot/in** – plant und führt den Einsatz durch
- **Crew-Mitglied** – übernimmt die Planung auf der Anfahrt
- **Verantwortliche/r UAV-Betrieb** – sieht alle Einsätze, gibt frei
- **Prüfer/in** – liest Protokolle nachträglich

## Anforderungen
1. **A1 Route/Fläche einzeichnen:** Auf einer Karte wird eine Route (Linie) oder ein Einsatzgebiet (Fläche) gezeichnet und gespeichert.
2. **A2 Wetterprüfung:** Für Startzeit und nächstgelegene DWD-Station werden Wind, Böen, Sicht und Niederschlag abgerufen und gegen die Grenzen des gewählten UAV geprüft. Gegenwind größer als die Reisegeschwindigkeit macht die Strecke nicht fliegbar.
3. **A3 Geozonen:** Berührte Geozonen werden erkannt; ihre Auflagen und die zuständige Stelle (Telefon, Funkfrequenz) werden angezeigt.
4. **A4 Anmeldung abhaken:** Erledigte Anmeldungen bei betroffenen Stellen werden abgehakt und protokolliert.
5. **A5 Übergabe an die Crew:** Die Planung kann an ein Crew-Mitglied übergeben werden, das sie fertigstellt und als fertig meldet.
6. **A6 Rechte:** Nur berechtigte Rollen dürfen Einsätze ändern; andere sehen sie nur lesend. Fehlende Rechte führen zu 403 und einem Audit-Eintrag.

## Rahmenbedingungen
- Barrierefreiheit nach BITV 2.0 (Tastaturbedienung, Fokus sichtbar, Touch-Ziele ≥ 48 px)
- Wetterdaten über DWD-Schnittstelle; bei abgeschalteter Schnittstelle deutlicher Hinweis
- Jede Änderung landet im Audit-Log

## Nicht im Umfang
- Live-Flugüberwachung (ADS-B/FLARM), Flugbuch, Wartung

## Offene Fragen
- Welche Geozonen-Datenquelle ist verbindlich (DIPUL-WMS)?
