# Offene Fragen

Format: `F-NNN · Datum · Blockiert`. Beantwortete Fragen als Entscheidung in `entscheidungen.md` eintragen und hier auf „beantwortet in E-NNN" setzen.

| ID | Frage | Blockiert | Status |
|---|---|---|---|
| F-001 | Darf der Server für Wetter/Geozonen ins Internet (direkt, Proxy, gar nicht)? | US-1, US-13 | beantwortet in E-011 |
| F-002 | Passen DWD (Wetter) und DFS/dipul (Geozonen) als Quellen? | US-1, US-3 | beantwortet in E-012 |
| F-003 | Welche Drohnenmodelle, Grenzwerte (Wind, Böen, Sicht, Temperatur), Wartungsintervalle, Pilotenqualifikationen? | Datenmodell, US-2, US-6 | teilweise: Testwerte (E-016), echte Werte nachreichen |
| F-004 | Wie heißen die AD-Gruppen für die 5 Rollen? | US-10 | beantwortet in E-013 |
| F-005 | Kerberos-SSO im Behördennetz gewünscht? | Login | teilweise: Start ohne SSO (E-014), SSO mit IT klären |
| F-006 | Corporate Design: Farben, Logo, Schrift | UI | offen |
| F-007 | Git-Remote (Server der Behörde)? | Zusammenarbeit | offen, aktuell bewusst lokal |
| F-008 | Rechtliche Verantwortung/Haftungstext für die Entscheidungshilfe | UI-Hinweis | offen |
| F-009 | Gehören Lager, Logistik, Projektdaten (nur Vision 1) in Phase 2? | Roadmap | offen |
| F-010 | Tech-Stack bestätigen (Vorschlag: FastAPI, PostgreSQL mit pgvector, React-PWA, Keycloak, Docker Compose)? | T-001, alle Folgetickets | beantwortet in E-010 |
| F-011 | Benachrichtigungskanal im Behördennetz (in-App, E-Mail, Push)? | T-013 | offen |
| F-012 | Sind Container (Podman oder Docker) im Betrieb auf den Servern der Behörde erlaubt? (Ursprünglich auch: Container in der DEV, seit E-023 entfallen.) | T-018 (Compose-Start), T-002 (Keycloak) | für die DEV hinfällig (E-023, kein Podman). Offen bleibt nur: Sind Container im Betrieb auf den Behörden-Servern erlaubt? |
| F-013 | Welche Funktionen stehen je Rolle auf dem Smartphone zur Verfügung, welche nur am Desktop? (Annahme aus US-16: Pilot und Feldfunktionen mobil, Planung, Wartungspflege, Import, Administration und Audit am Desktop) | T-024 | offen |
| F-014 | Welche Ansichten sollen sich auf einen zweiten Monitor auslagern lassen, und für welche Rollen (z. B. Karte, Einsatzliste, Ampel)? | T-025 | offen |
| F-015 | Welche Endgeräte, Browser und Mindestbildschirmgrößen sind Pflicht (Annahme: aktuelles Chrome und Edge, ab 320 px)? Muss die PWA installierbar sein? | T-023 (Annahme reicht zum Start) | offen |
