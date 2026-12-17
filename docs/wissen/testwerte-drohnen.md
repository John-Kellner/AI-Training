# Testwerte: Drohnen, Grenzwerte, Wartung, Qualifikationen

> **ANNAHME / TESTWERTE (E-016).** Alle Werte hier sind erfunden und dienen nur dazu, T-004 und T-005 zu bauen und zu testen. Sie sind **nicht** fachlich geprüft und gelten nicht für echte Einsätze. Echte Werte liefert der Nutzer nach (F-003). Im Code sind sie Seed-Daten bzw. Konfiguration, kein fest verdrahteter Wert.

## Drohnentypen (fiktiv)
| Typ | Bauart | Anzahl (Seed) | Wechselakkus |
|---|---|---|---|
| TEST-MC-S | Multicopter klein | 3 | ja, 4 je Drohne |
| TEST-MC-M | Multicopter mittel | 2 | ja, 6 je Drohne |
| TEST-VTOL | Starrflügler mit Senkrechtstart | 1 | ja, 2 je Drohne |

## Grenzwerte je Typ (fiktiv)
| Typ | Wind max | Böen max | Niederschlag | Temperatur | Sicht min |
|---|---|---|---|---|---|
| TEST-MC-S | 30 km/h | 38 km/h | keiner | −10 bis +40 °C | 1,0 km |
| TEST-MC-M | 40 km/h | 50 km/h | bis 1 mm/h | −20 bis +45 °C | 1,0 km |
| TEST-VTOL | 50 km/h | 60 km/h | keiner | −10 bis +40 °C | 2,0 km |

**Ampel-Regel (Vorschlag für T-009):** grün unterhalb von 80 % eines Grenzwerts, gelb zwischen 80 % und 100 %, rot ab Überschreitung.

## Wartungsintervalle (fiktiv)
Es gilt jeweils, was **zuerst** eintritt.
| Objekt | Flugstunden | Zyklen | Kalender |
|---|---|---|---|
| Drohne (Grundwartung) | 50 h | 200 Flüge | 6 Monate |
| Propeller | 25 h | – | 12 Monate |
| Akku | – | 200 Ladezyklen | 12 Monate |

Vor jedem Flug: Pre-Flight-Checkliste (Sichtprüfung). Sie ist Teil des Flugprotokolls (US-8), kein Wartungsintervall.

## Pilotenqualifikationen (fiktive Testwerte)
| Qualifikation | Gültigkeit (Testwert) |
|---|---|
| EU-Kompetenznachweis A1/A3 | 5 Jahre |
| EU-Fernpilotenzeugnis A2 | 5 Jahre |
| STS-Kenntnisnachweis | 5 Jahre |
| Interne Einweisung je Drohnentyp | 12 Monate |

Die Bezeichnungen orientieren sich an der EU-Drohnenverordnung. Gültigkeitsdauern und welche Qualifikation für welchen Typ nötig ist, sind **nicht geprüft** und vor dem Echtbetrieb fachlich zu bestätigen.

**Zuordnung (Testwert):** TEST-MC-S braucht A1/A3 und Einweisung. TEST-MC-M braucht A2 und Einweisung. TEST-VTOL braucht STS und Einweisung.
