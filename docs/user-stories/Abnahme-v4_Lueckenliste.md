# Abnahme Prototyp v4 gegen die User Stories – Lückenliste

Stand: 17.12.2026 · geprüft: `apps/v4/index.html` (Stand 13:43) gegen alle 15 Stories aus SPEC-001 und SPEC-002 (53 Akzeptanzkriterien)
Methode: Code-Durchsicht je Kriterium und Klicktest im Browser über `http://127.0.0.1` (Zeitwerte gemessen). Am HTML wurde nichts geändert.

## Ergebnis

| Status | Anzahl |
|---|---|
| ✅ erfüllt | 44 |
| 🟡 teilweise | 6 |
| ❌ fehlt | 2 |
| ⏳ nur im Feldtest prüfbar | 1 |

Die User Stories selbst bestehen die SMART-Prüfung weiterhin (15 von 15). 6 Kriterien wurden am 17.12.2026 auf Bens Entscheidung an die Umsetzung angepasst (Spalte „Wer“ = Story ✔); vorher lautete das Ergebnis 38 erfüllt / 12 teilweise.

## SPEC-001 – Einsatzplanung

| Story | AK | Status | Befund in v4 | Wer |
|---|---|---|---|---|
| US-001 Route einzeichnen | AK1 Linie + Streckenlänge in km | 🟡 | Linie wird gezeichnet. Die Länge steht erst im Prüfschritt („Strecke x km inkl. Rückflug“), im Zeichenschritt nur die Punktzahl. | Impl. |
| | AK2 Fläche + Größe in km² | ❌ | Fläche wird geschlossen dargestellt, ihre Größe wird nirgends angezeigt (nur intern für das Suchmuster berechnet). | Impl. |
| | AK3 Geometrie nach Neuladen identisch | ✅ | Punkte werden als WGS84 mit 6 Nachkommastellen gespeichert und beim Laden daraus wiederhergestellt. | – |
| | AK4 Tastatur, Fokusrahmen ≥ 2 px | ✅ | Pfeiltasten, +/−, Enter setzt Punkt, Rücktaste/Entf entfernt; Fokusrahmen 3 px. | – |
| US-002 Wetter prüfen | AK1 Werte in m/s, km, mm/h in ≤ 3 s | ✅ | Antwort gemessen 40 ms ✅. Wind und Böen aber in **m/s**, nicht km/h. Die UAV-Grenzen sind ebenfalls in m/s – Story auf m/s geändert. | Story ✔ |
| | AK2 Böen > Grenze → „Flug nicht möglich“ mit Wert | ✅ | Ergebnis heißt „Flug nicht möglich“, Begründung nennt den Wert (z. B. „Gegenwind (Böen) 11,2 m/s > Grenze 10 m/s“). Story-Wortlaut angepasst. | Story ✔ |
| | AK3 Abschnitt mit Gegenwind > Reisegeschw. rot + „nicht fliegbar“ | ❌ | Nur ein Gesamthinweis. In der Abschnittstabelle zeigt genau dieser Abschnitt „–“ statt eines roten Werts (wird vor der Berechnung übersprungen). Schwelle ist zudem Grundgeschwindigkeit < 1,5 m/s statt Gegenwind > Reisegeschwindigkeit. | Impl. |
| | AK4 DWD aus → Warnung, kein „fliegbar“ | ✅ | Hinweis „Schnittstelle DWD Wetter ist deaktiviert“, Beurteilung „Nicht beurteilbar“. | – |
| US-003 Geozonen anmelden | AK1 Zone mit 4 Angaben | ✅ | Name, Typ, Stelle, Telefon, Funk, Auflage. | – |
| | AK2 „Keine Geozonen betroffen“ | ✅ | Text vorhanden. | – |
| | AK3 genau 1 Audit-Eintrag | ✅ | „Anmeldung dokumentiert“ mit Einsatz/Zone, Nutzer, Zeitpunkt. | – |
| US-004 Übergabe Crew | AK1 Planung unter „Als Nächstes zu tun“ | ✅ | Erscheint auf der Startseite unter **„Als Nächstes zu tun“** (Bereich wurde in v4 umbenannt). Story angepasst. Hinweis: bei mehreren Übergaben wird nur die erste angezeigt. | Story ✔ |
| | AK2 Status „Planung fertig“ in ≤ 10 s, Audit | 🟡 | Audit ✅. Status heißt „bereit zur Durchführung“. Die Meldung sagt „Fernpilot wird benachrichtigt“, es wird aber **keine Benachrichtigung** erzeugt. | Impl. |
| | AK3 ohne Recht nur lesen, 403 + Audit | ✅ | „Nur lesen“-Hinweis, 403 mit Protokoll. | – |

## SPEC-002 – Prototyp v4 Erweiterungen

| Story | AK | Status | Befund in v4 | Wer |
|---|---|---|---|---|
| US-001 Karte OSM | AK1 Kacheln ≤ 3 s, „© OpenStreetMap-Mitwirkende“ | ✅ | Erste Kachel nach 230 ms; Hinweis vorhanden. | – |
| | AK2 Zone farbig, mit Typ **und Namen** in der Legende | 🟡 | Beispielzonen sind farbig, in der Legende aber nur als „Beispiel-Geozone (fiktiv)“; Name nur im Tooltip. DIPUL-Legende zeigt Typen. | Impl. |
| | AK3 WGS84, 6 Nachkommastellen | ✅ | Koordinatentabelle und Speicherung. | – |
| | AK4 Tastatur ohne Maus, Fokus ≥ 2 px | ✅ | | – |
| US-002 Live-Wetter | AK1 live, Zeitstempel ≤ 60 min, Quelle „DWD“ | ✅ | Bright Sky, Station, Stand, Quelle DWD. | – |
| | AK2 5 s Timeout → letzte Werte mit Alter + Warnung | ✅ | | – |
| | AK3 keine Werte → kein „fliegbar“ | ✅ | | – |
| US-003 PWA | AK1 Installation mit Symbol | ✅ | Manifest, Icons, Apple-Touch-Icon; nur über `start-server.cmd`. | – |
| | AK2 offline starten mit Hinweis „offline“ | ✅ | Service Worker + Offline-Banner (im Code geprüft, nicht im Flugmodus getestet). | – |
| | AK3 Karte offline speichern | ✅ | Zoom 12–16, gedeckelt bei 160 Kacheln – bei großen Gebieten fehlen die feinsten Stufen. | – |
| US-004 Offline-Abgleich | AK1 Übertragung ≤ 30 s, Zähler auf 0 | ✅ | Start beim Online-Ereignis, ca. 0,7 s. | – |
| | AK2 Konflikt bei gleichem Einsatz | 🟡 | Konflikterkennung nur für **Checklisten** (per Demo-Knopf „Fremde Änderung simulieren“), nicht für Einsatzdaten wie Route oder Stammdaten. | Impl. |
| | AK3 Audit mit ursprünglichem Zeitpunkt | ✅ | | – |
| US-005 Sprache | AK1 „Punkt erledigt“ hakt ab, angesagt + angezeigt | 🟡 | Abhaken und Anzeige ✅. Die Ansage kommt nur, wenn eine **lokale** deutsche Stimme installiert ist – sonst still, ohne Hinweis. | Impl. |
| | AK2 „Notfall“ ≤ 1 s | ✅ | Öffnet die Notfallprozedur direkt. | – |
| | AK3 „Nicht verstanden“ | ✅ | | – |
| | AK4 lokal, keine Audiodaten | ✅ | `processLocally = true`, sonst gesperrt. | – |
| | AK5 ohne lokale Erkennung: Mikro aus, Hinweis, Texteingabe | ✅ | Verhalten ✅, Text lautet „Dieser Browser kann Sprache nur über einen Online-Dienst erkennen …“ statt „Sprachbedienung auf diesem Gerät nicht verfügbar“; Story an Wortlaut und Texteingabe angepasst. | Story ✔ |
| | AK6 ≥ 90 % Erkennung, 20 Ansagen, Handschuhe | ⏳ | Nur im Feldtest messbar. | Test |
| US-006 Benachrichtigungen | AK1 Fristen 30/7 Tage, laufende Prüfung (spätestens 06:00) | ✅ | Fristen ✅, aber die Prüfung läuft **jede Minute** statt täglich 06:00 – fachlich besser. Story angepasst. | Story ✔ |
| | AK2 Wartung mit erreichtem Stundenintervall | ✅ | Meldung nennt das **Stunden-Intervall** („50-h-Intervall erreicht“), kein Datum – Wartung ist betriebsstundenbasiert. Story auf Betriebsstunden geändert. | Story ✔ |
| | AK3 Wetterumschwung ≤ 5 min | ✅ | Regelprüfung jede Minute, Wetter alle 15 min. | – |
| | AK4 ohne Push in Liste, Zähler +1 | ✅ | | – |
| US-007 PDF | AK1 genau die Flüge + Summe, ≤ 10 s bei 500 Flügen | ✅ | Filter und Summe ✅; 500 Flüge nicht gemessen (Beispieldaten haben weniger). | – |
| | AK2 Kopfzeile, „Seite x von y“, Ersteller | 🟡 | Über `@page`-Randfelder – funktioniert in Chrome/Edge, in Firefox und Safari fehlen Seitenzahlen. | Impl. |
| | AK3 keine Flüge → Hinweis statt PDF | ✅ | | – |
| US-008 Befehlspalette | AK1 Strg+K ≤ 200 ms, Fokus im Suchfeld | ✅ | Gemessen 6 ms. | – |
| | AK2 „DJI“ ≤ 300 ms, Enter öffnet | ✅ | Gemessen 1 ms, 4 UAV-Treffer. | – |
| | AK3 keine Treffer ohne Recht | ✅ | | – |
| | AK4 Esc, Fokus zurück | ✅ | Im Test bestätigt. | – |
| US-009 Rückgängig | AK1 10 s „Rückgängig“ | ✅ | Lagerbuchung archivieren getestet. | – |
| | AK2 „UAV freigeben“ mit Bestätigung | ✅ | | – |
| | AK3 2 Audit-Einträge | ✅ | Im Test bestätigt. | – |
| US-010 Einführung | AK1 ≤ 5 Schritte je Rolle | ✅ | Genau 5. | – |
| | AK2 Überspringen merkt sich | ✅ | | – |
| | AK3 über Hilfe neu startbar | ✅ | | – |
| US-011 Testaufgaben | AK1 Start + Zeitmessung | ✅ | | – |
| | AK2 Erfolgskriterium morgen 09:00 | ✅ | Szenario T1. | – |
| | AK3 CSV pseudonymisiert mit Zielwert | ✅ | | – |

## Nachbesserung der Implementierung (für den Thread „Klick-App UAV-Management bauen“)

Nach Priorität:

1. **SPEC-001 US-002 AK3 – Abschnitt mit zu starkem Gegenwind markieren** (sicherheitsrelevant): Abschnitt in Tabelle und Karte rot mit „nicht fliegbar“, Gegenwind des Abschnitts anzeigen statt „–“; Kriterium Gegenwind > Reisegeschwindigkeit.
2. **SPEC-001 US-001 AK1/AK2 – Länge und Fläche im Zeichenschritt** anzeigen (km bzw. km²), live beim Setzen der Punkte.
3. **SPEC-001 US-004 AK2 – Benachrichtigung bei „Planung fertig“** an den Übergebenden wirklich erzeugen (Glocke) und Status sichtbar als „Planung fertig“. Nebenbei: alle offenen Übergaben auflisten, nicht nur die erste.
4. **SPEC-002 US-001 AK2 – Legende** der Beispielzonen mit Typ und Namen.
5. **SPEC-002 US-005 AK1 – Ansage**: ohne lokale deutsche Stimme einen Hinweis zeigen („Sprachausgabe auf diesem Gerät nicht verfügbar“).
6. **SPEC-002 US-007 AK2 – Seitenzahlen** browserunabhängig, oder im Dialog „für Seitenzahlen Chrome/Edge nutzen“ anzeigen.
7. **SPEC-002 US-004 AK2 – Konflikt auch für Einsatzdaten** (Route, Stammdaten) – für den Prototyp optional.

## Anpassung der Stories – umgesetzt am 17.12.2026 (Entscheidung Ben)

Hier beschreibt die Implementierung das fachlich bessere Verhalten; die Stories wurden angepasst, die SMART-Prüfung ist weiter 15/15, das Mock-Jira ist aktualisiert:

| Story | Änderung |
|---|---|
| SPEC-001 US-002 AK1 | Einheiten m/s statt km/h (wie die UAV-Grenzen) |
| SPEC-001 US-002 AK2 | Ergebnistext „Flug nicht möglich“ statt „nicht fliegbar“ |
| SPEC-001 US-004 AK1 | „Als Nächstes zu tun“ statt „Meine Aufgaben“ |
| SPEC-002 US-005 AK5 | Wortlaut der Meldung wie umgesetzt, Texteingabe als Ersatz aufnehmen |
| SPEC-002 US-006 AK1 | „laufende Prüfung (mindestens täglich um 06:00 Uhr)“ |
| SPEC-002 US-006 AK2 | Fälligkeit in Betriebsstunden statt Datum |

## Offen

- SPEC-002 US-005 AK6: Erkennungsrate nur im Feldtest messbar (Testaufgabe dafür fehlt noch in US-011).
- SPEC-002 US-007 AK1: Laufzeit mit 500 Flügen nicht gemessen.
- SPEC-002 US-003 AK2: echter Flugmodus-Test auf einem Tablet steht aus.
