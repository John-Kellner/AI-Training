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
| F-012 | Wo laufen Container in der Entwicklung: Linux-Entwicklungsserver der IT oder geschachtelte Virtualisierung für diese VM? Ist Podman auf den Servern erlaubt? | T-001 (Compose-Kriterium), T-002, T-003, T-004 | teilweise: Entwicklung mit portablem PostgreSQL (E-018), Container-Ort weiter offen |
