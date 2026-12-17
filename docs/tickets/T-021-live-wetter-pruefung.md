# T-021 · Live-Wetterprüfung für einen Ort (Prototyp)

| Feld | Wert |
|---|---|
| Status | Review |
| Phase | MVP |
| Userstory | US-1, US-13 |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | 2026-12-17, Claude |

## Ziel
Der Pilot gibt einen Ort ein (z. B. Rosenheim) und sieht live die aktuellen DWD-Wetterdaten, die Ampel je Faktor gegen die Grenzwerte eines Drohnenprofils und den Verlauf der nächsten 24 Stunden. Erster Schritt von T-007 (Adapter) und T-009 (Ampel); Geozonen, Wartung und Qualifikation sind nicht enthalten.

## Akzeptanzkriterien
- [x] `GET /api/wetter/pruefung?ort=…&profil=…` liefert Ort, Quelle mit Abrufzeit, Messwerte, Faktoren mit Status und Gesamtstatus
- [x] Wetterquelle und Ortssuche hinter einer austauschbaren Schnittstelle (Adapter), Proxy per `HTTPS_PROXY` (E-011)
- [x] Ausfall der Quelle oder fehlende Werte ergeben „unbekannt", nie grün (E-011)
- [x] Grenzwerte aus den Testwerten (E-016, `backend/seed/testdaten.json`), Ampelregel 80 % / 100 %
- [x] Frontend: Ortseingabe, Profilwahl, Ergebnis mit Ampel, Faktoren, Quelle/Abrufzeit, 24-h-Verlauf
- [x] Tests mit nachgebildeten Antworten (kein Netz nötig), Live-Prüfung für Rosenheim

## Hinweise für die Session
Quellen sind eine *Annahme* (E-024): Bright Sky (DWD Open Data) und Open-Meteo-Geokodierung, beide ohne Schlüssel. Nutzungsbedingungen nicht verifiziert. Es werden nur Ortsname und Koordinaten gesendet. Testwerte E-016, Ampelregel aus `docs/wissen/testwerte-drohnen.md`.

## Übergabe und Protokoll
2026-12-17 · Stand: Review. Backend `app/wetter/` (Adapter, Bewertung, Dienst mit 5-Min-Cache), `app/api_wetter.py`; 21 Backend-Tests grün. Frontend `Pruefung.jsx`, 6 neue Playwright-Tests. Live für Rosenheim geprüft (DWD-Station Vogtareuth, 11,6 km). Nicht enthalten: Geozonen, Wartung, Qualifikation, Auswahl einer echten Drohne (kommt mit T-009/T-007). Dienstwahl ist eine Annahme (E-024). Hinweis: T-021 und T-022 wurden in einer Session bearbeitet.
