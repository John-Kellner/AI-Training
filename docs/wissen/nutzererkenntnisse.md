# Nutzererkenntnisse

Format: `N-NNN · Datum · Quelle` mit Erkenntnis und Konsequenz fürs Produkt.

## N-001 · 2026-12-17 · Nutzergespräch – Persona Markus
- **Erkenntnis:** Markus plant, organisiert und verwaltet UAV-Einsätze. Er braucht wenig Verwaltungsaufwand und nachvollziehbare Dokumentation, ohne KI-Vorkenntnisse.
- **Konsequenz:** Bedienung intuitiv, KI nur unterstützend (Phase 2).

## N-002 · 2026-12-17 · Nutzergespräch – Rollen
- **Erkenntnis (Annahme):** Pilot, Einsatzplaner, Wartungstechniker, Admin, Auditor (nur lesen).
- **Konsequenz:** 5 Rollen im Rechtekonzept, Mapping auf AD-Gruppen. Gruppennamen offen.

## N-003 · 2026-12-17 · Nutzergespräch – Arbeit im Hellen
- **Erkenntnis:** Es wird oft bei Tageslicht gearbeitet.
- **Konsequenz:** Heller Hintergrund, hoher Kontrast, redundante Statusanzeige (US-15).

## N-004 · 2026-12-17 · Vision 2 – Feldeinsatz
- **Erkenntnis (Annahme aus Userstory):** Schwaches Netz im Feld.
- **Konsequenz:** Offline-Verfügbarkeit von Einsätzen und Checklisten, spätere Synchronisation (US-14).

## N-005 · 2026-12-17 · Vision 2 – Verantwortung
- **Erkenntnis:** Die App ist Entscheidungshilfe, verantwortlich bleibt der Pilot (rechtlich zu klären). Auch in Vision 1: Die fachliche Bewertung bleibt beim Menschen.
- **Konsequenz:** Hinweistext in der UI, Bestätigung durch Menschen, KI nur Entwürfe.

## N-006 · 2026-12-17 · Vision 2 – Dokumentation
- **Erkenntnis:** Dokumentation soll im Hintergrund automatisch entstehen, der Pilot bestätigt nur.
- **Konsequenz:** Protokoll wird vorbefüllt, nach Bestätigung gesperrt, Korrektur nur als Nachtrag (US-8).

## N-007 · 2026-12-17 · Technische Prüfung – Entwicklungsrechner ohne Container
- **Erkenntnis:** Der Entwicklungsrechner ist selbst eine virtuelle Maschine (QEMU) ohne durchgereichte Hardware-Virtualisierung (keine VM-Monitor-Erweiterungen, kein SLAT). WSL2 und damit Podman (und Docker Desktop) können dort nicht starten (`HCS_E_SERVICE_NOT_AVAILABLE`).
- **Konsequenz:** Container laufen nicht auf diesem Rechner. Sie brauchen einen Linux-Entwicklungsserver oder aktivierte geschachtelte Virtualisierung beim Host. Python und Node laufen lokal. Die gescheiterte Podman-VM ist wieder entfernt (ca. 1 GB).

## N-008 · 2026-12-17 · Nutzergespräch – Endgeräte und rollenspezifische Oberfläche
- **Erkenntnis:** Die Anwendung wird auf unterschiedlichen Endgeräten genutzt: mobil (Smartphone, Tablet) und am Desktop-Rechner mit mehreren Bildschirmen. Die Rollen haben verschiedene Aufgaben und brauchen eine darauf zugeschnittene Oberfläche. Nicht alle Funktionen müssen auf dem Smartphone verfügbar sein.
- **Konsequenz:** Übergreifende Anforderung US-16 (E9): responsives Layout, Multi-Monitor-Unterstützung mit synchronem Zustand, rollenspezifische Start- und Arbeitsansichten, bewusste Funktionsreduktion mobil. Wirkt auf Frontend-Architektur (T-017, T-022), Rollenmodell (T-002) und PWA (T-016).
- **Annahme:** Welche Funktionen je Rolle mobil entfallen und was auf einen zweiten Monitor ausgelagert wird, ist nicht festgelegt. Erste Annahme: Pilot und Feldfunktionen mobil, Planung, Wartungspflege, Import, Administration und Audit am Desktop.
- **Quelle:** Nutzerangabe (Userstory mit vier Akzeptanzkriterien).
