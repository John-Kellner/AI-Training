# SMART-Prüfung aller User Stories

Stand: 17.12.2026 · geprüft: 15 Stories (SPEC-001: 4, SPEC-002: 11)

## Maßstab

| Buchstabe | Bedeutung für eine User Story | Automatische Prüfung in `pipeline.py pruefen` |
|---|---|---|
| **S** – spezifisch | eindeutige Rolle, Funktion und Ergebnis, keine Wischiwaschi-Begriffe | Titel, Story-Satz und AK frei von vagen Begriffen („schnell“, „sofort“, „rechtzeitig“, „intuitiv“, „unterstützter“ …) |
| **M** – messbar | jedes Akzeptanzkriterium hat einen prüfbaren Wert | jedes AK enthält Zahl/Grenzwert, Mengenangabe oder exakten UI-Text in „…“ |
| **A** – erreichbar | in einem Sprint machbar, technisch möglich | ≤ 8 SP; Teilaufgaben-SP = Story-SP; Sprintlast je Person in `zuweisung.md` |
| **R** – relevant | klarer Nutzen, Bezug zur Spec | „damit …“ mit ≥ 3 Wörtern; `anforderungen` gesetzt und in der Spec vorhanden |
| **T** – terminiert | fester Fälligkeitstermin | `sprint` gesetzt, in `config/sprints.toml` vorhanden, Sprintende nicht vorbei |

Die automatische Prüfung ist eine Heuristik. Ob ein Wert fachlich sinnvoll ist, bleibt Teil des Reviews; die Punkte unter „Manuelle Befunde“ hat die Automatik nicht erkannt.

## Ergebnis vorher → nachher

| Story | vorher S M A R T | Mangel vorher | nachher |
|---|---|---|---|
| SPEC-001 US-001 Route einzeichnen | ✓ ✗ ✓ ✓ ✗ | AK3 „wieder sichtbar“ ohne Toleranz; AK4 Tastatur/Fokus ohne Kriterium | ✓ ✓ ✓ ✓ ✓ (0 m Abweichung; Tasten benannt, Fokusrahmen ≥ 2 px, Kontrast ≥ 3:1) |
| SPEC-001 US-002 Wetter prüfen | ✓ ✗ ✓ ✓ ✗ | AK1 ohne Einheiten/Antwortzeit; AK3 „markiert“ unklar | ✓ ✓ ✓ ✓ ✓ (Einheiten, ≤ 3 s; rote Markierung „nicht fliegbar“) |
| SPEC-001 US-003 Geozonen anmelden | ✓ ✗ ✓ ✓ ✗ | AK1/AK3 ohne prüfbare Vollständigkeit | ✓ ✓ ✓ ✓ ✓ (alle 4 Angaben gefüllt; genau 1 Audit-Eintrag) |
| SPEC-001 US-004 Übergabe Crew | ✗ ✓ ✓ ✓ ✗ | Nutzen „rechtzeitig“; AK2 ohne Zeitangabe | ✓ ✓ ✓ ✓ ✓ (fertig bei Ankunft am Startplatz; Status ≤ 10 s) |
| SPEC-002 US-001 Karte OSM | ✓ ✗ ✓ ✓ ✗ | AK1/2/4 ohne Werte | ✓ ✓ ✓ ✓ ✓ (≤ 3 s, Lizenztext, Kontrast, Tastenbelegung) |
| SPEC-002 US-002 Live-Wetter | ✓ ✗ ✓ ✓ ✗ | AK1 „live“ ohne Aktualitätsgrenze | ✓ ✓ ✓ ✓ ✓ (Daten ≤ 60 min alt) |
| SPEC-002 US-003 PWA | ✗ ✓ ✓ ✓ ✗ | „unterstützter Browser“ | ✓ ✓ ✓ ✓ ✓ (Chrome/Edge ≥ 120 Android, Safari ≥ iOS 17) |
| SPEC-002 US-004 Offline-Abgleich | ✓ ✓* ✓ ✓ ✗ | *„ohne mein Zutun“ ohne Zeitgrenze (manuell) | ✓ ✓ ✓ ✓ ✓ (≤ 30 s) |
| SPEC-002 US-005 Sprachbedienung | ✓ ✓* ✗* ✓ ✗ | *keine Erkennungsrate; Datenschutz-AK technisch nicht gesichert (manuell) | ✓ ✓ ✓ ✓ ✓ (≥ 90 % bei 20 Ansagen; lokale Erkennung + Rückfall AK5) |
| SPEC-002 US-006 Benachrichtigungen | ✗ ✗ ✓ ✓ ✗ | „Rechtzeitig“, „sofort“; AK2/AK4 ohne Werte | ✓ ✓ ✓ ✓ ✓ (06:00 Uhr, ≤ 5 min, Zähler +1) |
| SPEC-002 US-007 PDF-Berichte | ✓ ✓* ✓ ✓ ✗ | *keine Erzeugungszeit (manuell) | ✓ ✓ ✓ ✓ ✓ (≤ 10 s bei 500 Flügen) |
| SPEC-002 US-008 Befehlspalette | ✗ ✗ ✓ ✓ ✗ | Nutzen „schnell“; AK ohne Werte | ✓ ✓ ✓ ✓ ✓ (≤ 3 Tastendrücke, 200/300 ms) |
| SPEC-002 US-009 Rückgängig | ✗ ✗ ✓ ✓ ✗ | „sofort“, „kurz danach“; AK3 ohne Wert | ✓ ✓ ✓ ✓ ✓ (10 s, 2 Audit-Einträge) |
| SPEC-002 US-010 Einführung | ✓ ✓ ✓ ✓ ✗ | nur Termin fehlte | ✓ ✓ ✓ ✓ ✓ |
| SPEC-002 US-011 Testaufgaben | ✓ ✓ ✓ ✓ ✗ | nur Termin fehlte | ✓ ✓ ✓ ✓ ✓ |

**Vorher:** 0 von 15 Stories vollständig SMART. T fehlte überall, M bei 9 Stories (davon 3 nur manuell erkannt), S bei 5, A bei 1.
**Nachher:** 15 von 15 bestehen die automatische Prüfung; die manuellen Befunde sind eingearbeitet.

## Manuelle Befunde (über die Automatik hinaus)

1. **US-005 Sprachbedienung – Erreichbarkeit (A).** Die Web Speech API erkennt Sprache standardmäßig auf einem Server. Das widerspricht „keine Audiodaten übertragen“ und dem Offline-Betrieb. Lokal geht es nur mit `processLocally` und installiertem Sprachpaket; Microsoft dokumentiert Deutsch für Edge, für Chrome ist der Stand nicht belegt. → AK4 präzisiert, AK5 (Rückfall ohne lokale Erkennung) ergänzt, Spike-Hinweis in der Story, Einplanung in Sprint 3.
2. **US-004 Offline-Abgleich – mit 8 SP an der Obergrenze.** Bleibt eine Story, weil Warteschlange und Konfliktanzeige nur zusammen prüfbar sind. Falls die Schätzung im Refinement steigt: Konfliktanzeige als eigene Story abtrennen.
3. **Kapazität (A auf Teamebene).** Ohne Sprints lagen 3 von 4 Personen über ihrer Kapazität. Mit der Sprintplanung liegt niemand mehr darüber; Mehmet Yılmaz ist in Sprint 1 mit 15 / 15 SP voll ausgelastet.

## Sprintplanung (Mock, `config/sprints.toml`)

| Sprint | Zeitraum | Stories |
|---|---|---|
| Sprint 1 | 04.01.–15.01.2027 | SPEC-001 US-001–004; SPEC-002 US-001 Karte, US-002 Live-Wetter, US-011 Testaufgaben |
| Sprint 2 | 18.01.–29.01.2027 | SPEC-002 US-003 PWA, US-004 Abgleich, US-006 Benachrichtigungen, US-008 Befehlspalette, US-009 Rückgängig |
| Sprint 3 | 01.02.–12.02.2027 | SPEC-002 US-005 Sprache, US-007 PDF-Berichte, US-010 Einführung |

Je Spec erzeugt `pipeline.py pruefen` zusätzlich `docs/user-stories/SPEC-NNN/_smart-pruefung.md` mit dem aktuellen Stand.
