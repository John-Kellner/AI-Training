# OKR – KI-gestützte UAV-Management-Plattform

> Entwurf. Alle Zielwerte sind **Vorschläge** und müssen mit Markus/dem Team gegen eine Ist-Baseline kalibriert werden.

**Vision:** Eine zentrale, KI-gestützte Plattform, die alle UAV-Prozesse verbindet – nachvollziehbar, sicher und so einfach, dass Markus sie ohne KI-Kenntnisse nutzt.

---

## O1 – Eine zentrale Wahrheit für das gesamte UAV-Management

Verteilte Ablagen und Doppelpflege werden durch eine Plattform ersetzt.

| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 1.1 | Kernbereiche (Flugplanung, Wartung, Lager, Logistik, Dokumentation, Projekte) in der Plattform abgebildet | 6 von 6 |
| 1.2 | Bestehende Datenquellen/Ablagen, die redundant gepflegt werden | von *Baseline X* auf 0 |
| 1.3 | Zeitaufwand für administrative Routineaufgaben | −40 % ggü. Baseline |

## O2 – KI-Antworten, denen man vertrauen kann (Human-in-the-loop)

| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 2.1 | Antworten mit überprüfbarer Quellenangabe (Dokument + Stelle) | ≥ 95 % |
| 2.2 | Halluzinationsrate im Testset (≥ 100 Fachfragen mit bekannter Lösung) | ≤ 5 % |
| 2.3 | Unsichere/nicht belegbare Antworten korrekt als „unsicher" gekennzeichnet | 100 % |
| 2.4 | KI-erzeugte Dokumente/Entscheidungsvorlagen mit expliziter menschlicher Freigabe | 100 % |

## O3 – Sicher, nachvollziehbar, mehrbenutzerfähig

| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 3.1 | Automatisierte Rechte-Tests (Rolle sieht nur Freigegebenes), inkl. KI/RAG-Treffer | 100 % bestanden |
| 3.2 | Schreibende Aktionen mit Audit-Eintrag (Wer, Was, Wann, Alt/Neu) | 100 % |
| 3.3 | Gleichzeitige Nutzer bei p95-Antwortzeit < 500 ms (ohne KI) | ≥ 50 |

## O4 – Erweiterbar und überall bedienbar

| KR | Messgröße | Ziel (Vorschlag) |
|----|-----------|------------------|
| 4.1 | Externe Quellen/Tools modular per MCP angebunden (z. B. Wetter, Luftraum) | ≥ 2 im ersten Release |
| 4.2 | Kernaufgaben (≥ 5) auf Smartphone/Tablet und Desktop ausführbar | 5 von 5 |
| 4.3 | Usability: Markus erledigt Kernaufgaben ohne Schulung (SUS-Score) | ≥ 75 |

---

## Vorschlag: Zeitrahmen
- **MVP (Q1):** O1 Kernbereiche Wartung + Flugplanung, O3 Rollen/Audit-Grundlage, O2 RAG mit Quellenangabe.
- **Release 1 (Q2):** O1 vollständig, O4 MCP-Anbindungen + Mobile, O2 Qualitätsmessung.
