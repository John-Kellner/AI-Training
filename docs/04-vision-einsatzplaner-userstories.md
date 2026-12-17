# Einsatzplaner für Drohnenflug – Userstories (Vision 2)

## Vision
- Der Nutzer sieht in der App, wann, wie und wo er mit welcher Drohne fliegen kann.
- Beim Flug entsteht die Dokumentation automatisch im Hintergrund.

## Rollen (Annahme)
- **Pilot:** prüft Flugbarkeit, fliegt, bestätigt das Protokoll
- **Einsatzplaner:** plant Einsätze, weist Pilot und Drohne zu
- **Wartungstechniker:** pflegt Wartungsstatus, Akkus und Checklisten
- **Admin:** verwaltet Nutzer, Rollen, Datenquellen und Konfiguration
- **Auditor (nur lesen):** prüft Protokolle und Nachweise

## E1: Flugbarkeits-Check (Kernfunktion)

**US-1:** Als Pilot möchte ich für Ort, Datum und Drohne eine Ampel (grün/gelb/rot) mit Begründung sehen, damit ich schnell entscheiden kann, ob ich fliegen kann.
- Given Ort, Zeitfenster und Drohne, When ich "Prüfen" wähle, Then sehe ich das Gesamtergebnis und die Einzelfaktoren (Wetter, Geozone, Drohnenstatus, Pilotenqualifikation).
- Ein roter Faktor macht das Gesamtergebnis rot und nennt den Grund im Klartext.
- Wetterdaten werden mit Quelle und Abrufzeit angezeigt.

**US-2:** Als Pilot möchte ich die besten Flugfenster der nächsten Tage sehen, damit ich nicht jeden Slot einzeln prüfen muss.
- Die Liste zeigt Zeitfenster sortiert nach Eignung.
- Grenzwerte (Wind, Böen, Niederschlag, Temperatur, Sicht) kommen aus dem Drohnenprofil.

**US-3:** Als Pilot möchte ich auf einer Karte sehen, ob Geozonen oder Beschränkungen meine Route betreffen.
- Eine Route (CSV-Import oder manuell) wird gegen die Geozonen geprüft.
- Treffer werden mit Zonenname und Auflage angezeigt.

## E2: Einsatzplanung

**US-4:** Als Einsatzplaner möchte ich einen Einsatz mit Ort, Zeit, Route, Pilot und Drohne anlegen, damit Ressourcen nicht doppelt belegt werden.
- Das System warnt bei Doppelbuchung von Pilot oder Drohne.
- Das System warnt, wenn die Drohne im Zeitraum in Wartung ist oder die Qualifikation des Piloten fehlt.
- Es startet automatisch einen Flugbarkeits-Check und wiederholt ihn bei Wetteränderung.

**US-5:** Als Pilot möchte ich bei Wetter-Verschlechterung benachrichtigt werden, damit ich frühzeitig umplanen kann.

## E3: Wartung

**US-6:** Als Wartungstechniker möchte ich Wartungsintervalle (Flugstunden, Zyklen, Kalender) je Drohne und Akku pflegen, damit keine Drohne ohne gültige Wartung eingesetzt wird.
- Überfällige Wartung sperrt die Drohne für neue Einsätze.
- Nach jedem Flug aktualisieren sich Betriebsstunden und Zyklen automatisch.

**US-7:** Als Wartungstechniker möchte ich Wartungen und Prüfungen mit Checkliste, Foto und Unterschrift dokumentieren.

## E4: Automatische Dokumentation

**US-8:** Als Pilot möchte ich, dass das Flugprotokoll automatisch vorbefüllt wird (Ort, Zeit, Drohne, Wetter, Route, Checklisten), damit ich es nur noch prüfen und bestätigen muss.
- Der Pilot bestätigt mit einem Klick, danach ist das Protokoll gesperrt.
- Korrekturen sind nur als Nachtrag möglich.
- Die Pre-Flight-Checkliste ist Teil des Protokolls.

**US-9:** Als Auditor möchte ich Protokolle nach Zeit, Pilot, Drohne und Einsatz filtern und als PDF/CSV exportieren.

## E5: Rollen und Protokollierung

**US-10:** Als Admin möchte ich Nutzer und Rollen verwalten, damit jeder nur die Funktionen seiner Ebene sieht.

**US-11:** Als Admin/Auditor möchte ich ein Änderungsprotokoll (Audit-Log) sehen: wer hat wann was geändert, mit altem und neuem Wert.
- Das Log ist nicht editierbar und nicht löschbar.

## E6: Externe Datenquellen

**US-12:** Als Admin möchte ich CSV-Dateien (z. B. Flugrouten) importieren und Spalten auf Felder mappen.
- Fehlerhafte Zeilen werden mit Zeilennummer und Grund gemeldet.
- Gültige Zeilen werden importiert (oder der ganze Import bricht ab, per Option).
- Jeder Import steht im Audit-Log mit Datei, Nutzer und Zeilenanzahl.

**US-13:** Als Admin möchte ich Wetter- und Geozonen-Quellen als konfigurierbare Datenquellen (API oder Datei) einbinden, damit ich Anbieter wechseln kann.

## E7: Bedienung

**US-14:** Als Pilot möchte ich die App mobil und im Browser nutzen, auch mit schwachem Netz im Feld.
- Geplante Einsätze und Checklisten sind offline verfügbar und synchronisieren später.
- Die wichtigsten Funktionen sind mit maximal 3 Klicks erreichbar.

## Annahmen
- Die App ist eine Entscheidungshilfe, verantwortlich bleibt der Pilot (rechtlich zu klären).
- Umsetzung am ehesten als Web-App/PWA, die als App installierbar ist.
- Flugdaten kommen manuell oder per Import, nicht direkt aus der Drohnen-Telemetrie (erst später).

## E8: Nutzerspezifische Anforderungen und Rahmenbedingungen (ergänzt im Gespräch)

**US-15 (Lesbarkeit im Freien):** Als Pilot möchte ich eine saubere, helle Oberfläche mit sehr gutem Kontrast, damit ich Ergebnisse bei Tageslicht sicher erkenne.
- Heller Hintergrund, hoher Kontrast, kein Dunkelmodus als Standard.
- Status (Ampel) nie nur über Farbe, immer mit Symbol und Wort.
- Große Touch-Flächen (mindestens ca. 52 px), bedienbar mit Handschuhen.
- Corporate Design der Behörde wird berücksichtigt (Farben, Logo noch nachzureichen). Lesbarkeit und Ampelfarben haben Vorrang.

**Rahmenbedingungen (entschieden):**
- Einsatzumfeld: Behörde (DSGVO, Revisionssicherheit).
- Betrieb: eigenes On-Premise-Hosting, keine Cloud-KI.
- Modell (ab Phase 2): Gemma 5 27B auf RTX PRO 6000 Blackwell (96 GB).
- Anmeldung und Rollen: über das vorhandene Active Directory.
- Reihenfolge: Vision 2 ist das MVP, Vision 1 (KI/RAG) folgt als Phase 2.

## E9: Übergreifende Anforderungen an die Architektur (Endgeräte und Rollen)

**US-16 (Endgeräte und rollenspezifische Oberfläche):** Als Anwender möchte ich die Anwendung auf unterschiedlichen Endgeräten nutzen, sowohl mobil als auch am Desktop-Rechner mit mehreren Bildschirmen, damit ich je nach Rolle und Aufgabe mit einer passend zugeschnittenen Oberfläche arbeiten kann.
- Die Anwendung unterstützt mobile Endgeräte und Desktop-Rechner mit mehreren Bildschirmen.
- Die Anwender haben unterschiedliche Aufgaben und brauchen eine darauf angepasste Oberfläche.
- Nicht alle Funktionen müssen auf dem Smartphone verfügbar sein.
- Gilt übergreifend für alle Funktionen (E1 bis E8). Jede Umsetzung und jedes Ticket muss sich daran messen lassen.

*Akzeptanzkriterien:*

1. **Responsives Layout für Smartphone und Desktop**
   - Given: Ein Nutzer öffnet die Anwendung auf einem Smartphone oder auf einem Desktop-Rechner.
   - When: Die Viewport-Größe wechselt oder die Anwendung wird auf dem jeweiligen Endgerät geladen.
   - Then: Das Layout passt sich ohne horizontalen Scrollbalken und ohne abgeschnittene Elemente an. Kernaktionen und Navigation bleiben auf beiden Geräteklassen bedienbar.

2. **Multi-Monitor-Nutzung auf dem Desktop**
   - Given: Ein Nutzer arbeitet am Desktop-Rechner mit zwei oder mehr Bildschirmen und einer definierten Rolle.
   - When: Er eine unterstützte Ansicht oder einen Arbeitsbereich in ein separates Fenster auslagert oder auf einem zweiten Monitor öffnet.
   - Then: Zustand, Daten und Session-Kontext bleiben synchron, und die Ansicht lässt sich sinnvoll auf dem zusätzlichen Bildschirm nutzen.

3. **Aufgabenspezifische Oberfläche je Nutzerrolle**
   - Given: Verschiedene Nutzergruppen mit unterschiedlichen Aufgaben (z. B. Pilot und Einsatzplaner) sind angemeldet.
   - When: Sie die Startansicht oder ihre jeweiligen Arbeitsbereiche aufrufen.
   - Then: Die für ihre Aufgabe relevanten Ansichten, Felder und Aktionen werden vorrangig und prominent angeboten. Aufgabenfremde Elemente sind ausgeblendet oder zurückgestellt.

4. **Bewusste Funktionsreduktion auf dem Smartphone**
   - Given: Ein Nutzer greift über ein Smartphone auf die Anwendung zu.
   - When: Er die verfügbaren Funktionen und Menüs aufruft.
   - Then: Alle für den mobilen Einsatz vorgesehenen Kernfunktionen stehen zur Verfügung. Nicht für das Smartphone vorgesehene Desktop- oder Komplex-Funktionen sind klar ausgeblendet oder mit einem nachvollziehbaren Hinweis auf die Desktop-Nutzung versehen.

*Umsetzung:* T-023 (Layout), T-024 (Rollen und mobile Funktionsreduktion), T-025 (Multi-Monitor). Fragen dazu: F-013 bis F-015.

*Offen (Annahme):* Welche Funktionen je Rolle mobil entfallen und welche Ansichten auf einen zweiten Monitor ausgelagert werden können, ist noch nicht festgelegt. Als erste Annahme gelten Pilot und Feldfunktionen (E1, E4, US-14) als mobil, Planung, Wartungspflege, Import, Administration und Audit als Desktop.

---

# Abgleich mit Vision 1 (01-userstory.md)

| Thema | Vision 1 (Plattform/KI) | Vision 2 (Einsatzplaner) | Status |
|---|---|---|---|
| Ziel | Zentrale Verwaltung + KI-Assistenz | Flugbarkeit prüfen + Doku automatisch | **Anderer Schwerpunkt** |
| KI / RAG / Halluzinationsschutz | Kernanforderung | **Nicht erwähnt** | Klären: gehört RAG zu Phase 2? |
| Rollen | offen | Pilot, Planer, Techniker, Admin, Auditor | Vision 2 beantwortet die offene Frage |
| Audit-Log | ja | ja, unveränderbar | deckungsgleich |
| Externe Quellen | MCP allgemein | Wetter, Geozonen, CSV, konfigurierbar | konkreter |
| Wartung | ja | mit Intervallen und Sperre | konkreter |
| Mobil | ja | **Offline-fähig + Sync** | neue, harte Anforderung |
| Neu | – | Ampel-Check, Karte/Geozonen, Einsatzplanung mit Konflikterkennung, Benachrichtigungen, Checklisten mit Foto/Unterschrift, gesperrte Protokolle, PDF/CSV-Export, CSV-Import mit Mapping | in Vision 1 nicht enthalten |
| Lager/Logistik/Projektdaten | ja | **Nicht erwähnt** | Klären |
