# MVP-OKR und Roadmap

**Entscheidung:** Vision 2 (Einsatzplaner, siehe 04) ist das **MVP**. Vision 1 (KI/RAG-Plattform, siehe 01/02) folgt als **Phase 2**.

> Zielwerte sind Vorschläge und müssen gegen eine Baseline kalibriert werden.

## MVP-OKR: "Flugbarkeit klar, Dokumentation automatisch"

### O1 – Pilot weiß in Sekunden, ob und wann er fliegen kann
| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 1.1 | Zeit von App-Start bis Ampel-Ergebnis (US-1) | ≤ 3 Klicks, ≤ 10 s |
| 1.2 | Jedes Ergebnis zeigt alle 4 Einzelfaktoren mit Klartext-Begründung und Wetterquelle + Abrufzeit | 100 % |
| 1.3 | Konflikte (Doppelbuchung, Wartung, fehlende Qualifikation) werden bei der Einsatzanlage erkannt (US-4) | 100 % im Testset |

### O2 – Dokumentation entsteht automatisch und ist belastbar
| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 2.1 | Felder des Flugprotokolls, die automatisch vorbefüllt sind (US-8) | ≥ 90 % |
| 2.2 | Bestätigte Protokolle sind gesperrt, Änderungen nur per Nachtrag | 100 % |
| 2.3 | Überfällige Wartung sperrt Drohne automatisch (US-6) | 100 % im Testset |
| 2.4 | Audit-Log: jede schreibende Aktion mit Alt-/Neuwert, nicht änderbar/löschbar (US-11) | 100 % |

### O3 – Sicher und im Feld nutzbar
| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 3.1 | Rollen-Tests (5 Rollen, Anmeldung via AD) bestanden | 100 % |
| 3.2 | Geplante Einsätze und Checklisten offline verfügbar, Sync ohne Datenverlust (US-14) | 100 % im Testlauf |
| 3.3 | Wetter-/Geozonen-Quelle per Konfiguration austauschbar, ohne Codeänderung (US-13) | ja |

## Roadmap
**MVP (Vision 2), Reihenfolge nach Abhängigkeit:**
1. Fundament: Auth über AD, Rollen, Audit-Log, Datenmodell (Drohne, Akku, Pilot, Qualifikation, Einsatz, Wartung)
2. Wartung und Drohnenprofil mit Grenzwerten (E3)
3. Datenquellen-Schnittstelle, Wetter, Geozonen, CSV-Import (E6)
4. Flugbarkeits-Check, Flugfenster, Karte (E1)
5. Einsatzplanung mit Konflikterkennung, Benachrichtigung (E2)
6. Automatisches Flugprotokoll, Sperre, Export (E4)
7. Offline-PWA mit Sync (E7)

**Phase 2 (Vision 1):** RAG-Suche über Protokolle und Dokumente, KI-Assistenz mit Quellen und Halluzinationsschutz (Gemma 5 27B), Lager/Logistik/Projekte, MCP-Anbindungen.

**Heute schon vorbereiten, damit Phase 2 nicht umbaut:** Dokumente und Protokolle mit Metadaten und Rollen speichern, Postgres mit pgvector wählen, Modell-Anbindung als austauschbare Schnittstelle vorsehen.
