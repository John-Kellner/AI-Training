# Entscheidungen

Format: `E-NNN · Datum · Status (gültig / ersetzt durch E-NNN)`. Neueste unten. Nie löschen, nur ersetzen.

## E-001 · 2026-12-17 · gültig – Einsatzumfeld Behörde
- **Entscheidung:** Das System wird für eine Behörde gebaut.
- **Folgen:** DSGVO, Revisionssicherheit, Datenhaltung im eigenen Netz, vermutlich BSI-Grundschutz-Anforderungen (zu bestätigen).
- **Quelle:** Nutzerantwort im Gespräch.

## E-002 · 2026-12-17 · gültig – Eigenes On-Premise-Hosting, kein Cloud-LLM
- **Folgen:** Container müssen offline installierbar sein. Keine externen KI-APIs.
- **Quelle:** Nutzerantwort.

## E-003 · 2026-12-17 · gültig – LLM Gemma 5 27B auf RTX PRO 6000 Blackwell (96 GB)
- **Gilt ab:** Phase 2 (KI/RAG).
- **Folgen:** Modell hinter austauschbarer, OpenAI-kompatibler Schnittstelle (Vorschlag vLLM). FP8 oder bf16 möglich. Embedding und Reranking lokal.
- **Annahme:** Modelldetails von Gemma 5 sind nicht geprüft, Hardwarewerte sind Richtwerte.
- **Quelle:** Nutzerantwort.

## E-004 · 2026-12-17 · gültig – Active Directory für Login und Rollen
- **Hinweis:** Keycloak-Teil ersetzt durch E-021 (Backend meldet direkt am AD an).
- **Folgen:** Kein eigenes Benutzerverzeichnis. Vorschlag: Keycloak als Broker per LDAPS, AD-Gruppen werden auf Rollen gemappt. Audit-Log speichert die AD-Kennung.
- **Quelle:** Nutzerantwort.

## E-005 · 2026-12-17 · gültig – Vision 2 ist das MVP, Vision 1 folgt als Phase 2
- **Folgen:** Datenbank mit pgvector vorsehen und Dokumente mit Metadaten und Rollen speichern, damit Phase 2 nichts umbaut.
- **Siehe:** `docs/05-okr-mvp-und-roadmap.md`
- **Quelle:** Nutzerantwort.

## E-006 · 2026-12-17 · gültig – Helles Outdoor-Design, Corporate Design der Behörde berücksichtigt
- **Entscheidung:** Hell, hoher Kontrast, große Touch-Ziele, Status mit Symbol und Wort. Es gibt ein Corporate Design, Farben/Logo/Schrift stehen aus. Lesbarkeit und Ampelfarben haben Vorrang vor dem CD.
- **Siehe:** `prototyp/prototyp-flugbarkeit.html`, US-15
- **Quelle:** Nutzerantwort. Die Vorrang-Regel ist ein Vorschlag von Claude, vom Nutzer nicht ausdrücklich bestätigt.

## E-007 · 2026-12-17 · gültig – Git lokal, Branch `main`, kein Remote
- **Folgen:** Projektordner `C:\Users\kursadmin\Documents\Drohne`. Push erst nach Freigabe und Remote-Adresse.
- **Quelle:** Nutzeranweisung („Git nutzen"), „Vorerst lokal".

## E-008 · 2026-12-17 · gültig – Wissensboard im Repo pflegen
- **Entscheidung:** Neue Nutzer- und Wissenserkenntnisse werden mit dem Skill `wissensboard` in `AGENTS.md` bzw. `docs/wissen/` festgehalten, als Board für Agents und Entwickler.
- **Quelle:** Nutzeranweisung.

## E-009 · 2026-12-17 · gültig – Ticketsystem im Repo, eine Session pro Ticket
- **Entscheidung:** Tickets als Markdown in `docs/tickets/`, Skill `ticket`. Jedes Ticket wird in einer eigenen Session bearbeitet. Erste 17 MVP-Tickets (T-001 bis T-017) aus den Userstories angelegt.
- **Annahme:** Die Session-Größe orientiert sich an ca. 400k Token (Autocompact-Schwelle). Eine feste Grenze von 450k ist nicht belegt.
- **Folgen:** Später Übertragung auf Issues eines Git-Servers möglich, sobald es einen Remote gibt.
- **Quelle:** Nutzerantwort („Tickets im Repo mit Session pro Ticket").


## E-010 · 2026-12-17 · gültig – Tech-Stack bestätigt
- **Hinweis:** Keycloak-Teil ersetzt durch E-021 (Backend meldet direkt am AD an).
- **Entscheidung:** Backend FastAPI (Python), PostgreSQL mit pgvector, Frontend React als responsive PWA, Keycloak für Login (AD-Anbindung), Docker Compose für den Betrieb. Tests mit pytest und Playwright.
- **Folgen:** T-001 ist nicht mehr blockiert. Beantwortet F-010. Alle Container-Images müssen offline installierbar sein (E-002).
- **Quelle:** Nutzerantwort („Stack passt") auf den Vorschlag von Claude.

## E-011 · 2026-12-17 · gültig – Internetzugang nur über Behörden-Proxy
- **Entscheidung:** Der Server ruft externe Datenquellen nur über den Proxy der Behörde auf freigegebene Adressen ab.
- **Folgen:** Proxy-Einstellungen konfigurierbar (z. B. `HTTPS_PROXY`), Zieladressen für die Freigabe dokumentieren. Bei Ausfall der Quelle nie „grün" anzeigen. Beantwortet F-001.
- **Quelle:** Nutzerantwort (Empfehlung von Claude gewählt).

## E-012 · 2026-12-17 · gültig – Datenquellen: DWD (Wetter) und DFS/dipul (Geozonen)
- **Folgen:** T-007 baut je einen Adapter. Nutzungsbedingungen und Abrufwege der Dienste sind in T-007 zu prüfen (nicht verifiziert). Beantwortet F-002.
- **Quelle:** Nutzerantwort (Empfehlung von Claude gewählt).

## E-013 · 2026-12-17 · gültig – AD-Gruppen nach Vorschlag, konfigurierbar
- **Entscheidung:** `UAV-Pilot`, `UAV-Einsatzplaner`, `UAV-Wartung`, `UAV-Admin`, `UAV-Auditor`. Das Mapping Gruppe → Rolle ist konfigurierbar, damit die IT die Namen ändern kann.
- **Folgen:** Beantwortet F-004.
- **Quelle:** Nutzerantwort („Vorschlag übernehmen").

## E-014 · 2026-12-17 · gültig – Start mit normalem AD-Login, Kerberos-SSO später
- **Hinweis:** Keycloak-Teil ersetzt durch E-021 (Backend meldet direkt am AD an).
- **Entscheidung:** Anmeldung mit AD-Benutzername und Passwort über Keycloak. Kerberos-SSO wird später mit der IT geklärt und kann in Keycloak nachgerüstet werden.
- **Folgen:** F-005 bleibt teilweise offen, blockiert T-002 aber nicht mehr.
- **Quelle:** Nutzerantwort („Weiß ich nicht"), Vorgehen nach Vorschlag von Claude.

## E-015 · 2026-12-17 · Annahme – Versionen und Gerüst-Details aus T-001
- **Annahme:** Python 3.12, Node 22, PostgreSQL 16 (`pgvector/pgvector:pg16`), Keycloak 26.0, nginx 1.27; Frontend mit Vite und `vite-plugin-pwa`. Versionen sind gewählt, nicht gegen die Vorgaben der Behörden-IT geprüft.
- **Folgen:** `docker compose up` und `pytest` sind noch nicht ausgeführt, weil auf dem Entwicklungsrechner Docker und Python fehlen (siehe Protokoll T-001). Offline-Anleitung: `infra/README.md`.
- **Quelle:** Umsetzung T-001, nicht vom Nutzer bestätigt.

## E-016 · 2026-12-17 · gültig – Testwerte für Drohnen, Grenzwerte, Wartung und Qualifikationen
- **Entscheidung:** Bis echte Werte vorliegen, wird mit fiktiven Testwerten aus `docs/wissen/testwerte-drohnen.md` gebaut.
- **Folgen:** Werte nur als Seed-Daten oder Konfiguration, nie fest im Code. T-004 und T-005 sind nicht mehr blockiert. F-003 bleibt offen, bis echte Werte da sind.
- **Annahme:** Alle Testwerte sind erfunden und fachlich ungeprüft.
- **Quelle:** Nutzerantwort („Erst Testwerte").

## E-017 · 2026-12-17 · für DEV ersetzt durch E-023 – Container-Laufzeit Podman statt Docker
- **Entscheidung:** Für Container wird Podman genutzt (frei, Apache-2.0). Auf dem Windows-Entwicklungsrechner so wenig wie möglich installieren: WSL2 ohne Distribution, Podman-Kommandozeile ohne Desktop-App, `podman-compose` projektlokal in `.tools/`.
- **Folgen:** Image-Namen voll qualifiziert (`docker.io/...`). Compose-Datei bleibt Docker-kompatibel. Anleitung und Rückbau in `infra/README.md`. Ergänzt E-010 (dort stand „Docker Compose").
- **Offen:** Ob Podman auch auf den Servern der Behörde erlaubt ist, ist mit der IT zu klären.
- **Quelle:** Nutzerantwort („lass uns Podman nehmen … ich will mein Dev-System nicht zumüllen").

## E-018 · 2026-12-17 · gültig – Portables PostgreSQL für die Entwicklung (ohne Container)
- **Entscheidung:** Solange auf dem Entwicklungsrechner keine Container laufen (N-007), wird PostgreSQL 16.16 portabel genutzt: offizielle Windows-Binaries von EnterpriseDB (Link von postgresql.org) in `.tools/pgsql`, Daten in `.tools/pgdata`, ohne Windows-Dienst. Bedienung über `infra/dev-db.ps1` (init, start, status, psql, stop).
- **Folgen:** Nur auf `localhost`, Anmeldung mit scram-sha-256, Zugangsdaten aus `infra/.env` (sonst Platzhalter aus `.env.example`). Kein pgvector (erst Phase 2). Rückbau: stoppen und `.tools/pgsql` sowie `.tools/pgdata` löschen. Betrieb und Compose-Test bleiben bei Containern (E-017, F-012).
- **Quelle:** Nutzerantwort („PostgreSQL portabel").
- **Geltungsbereich (präzisiert durch E-019):** Gilt nur für schwache Rechner bzw. Rechner ohne Virtualisierung wie den des Nutzers (N-007). Standard für Kollegen ist WSL2 + Podman.

## E-019 · 2026-12-17 · teilweise ersetzt durch E-023 – Modulare Entwicklungsumgebung, Podman als Standard
- **Entscheidung:** Standard für alle Entwickler ist WSL2 + Podman (E-017). Die Entwicklungsumgebung ist modular: Jeder startet nur die Bausteine, die er braucht (z. B. nur Datenbank, Backend nativ, Frontend ohne Keycloak). Keycloak liegt im Compose-Profil `auth`, die Datenbank ist auf `127.0.0.1:5432` erreichbar. Für schwache Rechner gibt es die leichte Variante mit portablem PostgreSQL (E-018).
- **Folgen:** `infra/README.md` listet Bausteine mit Ressourcenbedarf (Richtwerte, nicht gemessen) und typische Kombinationen. Container-`db` und portables PostgreSQL nie gleichzeitig (beide Port 5432). Der modulare Compose-Start ist noch nicht praktisch geprüft (F-012).
- **Quelle:** Nutzervorgabe, aus einer Nebensession weitergeleitet: Kollegen arbeiten am Repo, „aber nicht jeder hat in seiner VM die Ressourcen für alles".

## E-020 · 2026-12-17 · gültig (Vorschlag) – Kontrastziele im Designsystem, zwei Prototyp-Farben abgedunkelt
- **Entscheidung:** Text braucht mindestens 7:1 (WCAG AAA), Formen ohne Schrift (Rahmen, Fokus, Buttonflächen) mindestens 3:1. Alle Farben liegen zentral in `frontend/src/design/tokens.css`. `npm run kontrast` und ein Playwright-Test prüfen die Werte. Gemessen haben zwei Prototyp-Farben das Ziel verfehlt: Ampel-Grün #0A6B2B (6,66:1 mit Weiß, neu #0A5C25 mit 8,17:1) und Fokus-Orange #FF8A00 (2,36:1 auf Weiß, neu #9A3D00 mit 6,90:1).
- **Folgen:** Das Corporate Design (F-006) muss dieselben Ziele einhalten, sonst gilt Lesbarkeit vor CD (E-006). Werte und Tabelle: `frontend/DESIGNSYSTEM.md`.
- **Quelle:** Das Ziel 7:1 stammt aus dem Arbeitsauftrag für T-017. Das Ziel 3:1 für Formen und die neuen Farbwerte sind ein *Vorschlag* von Claude, vom Nutzer nicht bestätigt.

## E-021 · 2026-12-17 · gültig – Kein Keycloak: Backend meldet direkt am Active Directory an
- **Entscheidung:** Keycloak entfällt im ganzen Projekt (Entwicklung und Betrieb). Das Backend prüft Anmeldungen direkt gegen das AD (LDAPS-Bind) und liest die Rollen aus den AD-Gruppen (E-013).
- **Folgen:** Ein Dienst weniger, kein Java nötig. Compose, `.env.example`, `infra/README.md`, AGENTS.md und T-002 angepasst. Sitzungs- bzw. Token-Verwaltung baut das Backend selbst (T-002). Kerberos-SSO (F-005) wäre später direkt im Backend nachzurüsten. Ersetzt den Keycloak-Teil von E-004, E-010 und E-014.
- **Lokal:** Alles läuft ohne Container mit `infra\dev.ps1` (portables PostgreSQL, Backend und Frontend nativ). Geprüft: Backend `/api/health` ok, Frontend mit `/api`-Weiterleitung ok.
- **Quelle:** Nutzerantwort („wir brauchen kein Keycloak", auf Rückfrage: ganz streichen).

## E-022 · 2026-12-17 · gültig (Vorschlag) – Konventionen für Datenmodell, Migrationen und Seed
- **Entscheidung:** SQLAlchemy 2 + Alembic in `backend/`. Verbindung nur über `DATABASE_URL`. Aufzählungen (Status, Bauart …) als Text mit CHECK-Constraint statt nativer PostgreSQL-Enums, damit Migrationen sauber vor und zurück laufen. Grenzwerte und Wartungsintervalle liegen im Drohnenprofil in der Datenbank. Seed-Daten als JSON (`backend/seed/testdaten.json`) außerhalb von `app/`, jede Zeile mit `ist_testwert = true`, Einspielen idempotent mit `python -m app.seed`. Datenbank-Tests nur gegen eine eigene Datenbank mit Endung `_test` (`TEST_DATABASE_URL`).
- **Audit-Anknüpfung:** Jede Session aus `session_factory` meldet nach jedem Flush alle Änderungen (Tabelle, Aktion, Schlüssel, alt/neu) an einen austauschbaren Sink (`app/db/audit.py`). Bis T-003 verwirft der Sink die Einträge; T-003 schreibt sie in derselben Transaktion ins Audit-Log.
- **Folgen:** T-005, T-007, T-008 und folgende bauen auf diesen Tabellen auf. Geometrie (PostGIS) und pgvector sind bewusst noch nicht enthalten.
- **Quelle:** Vorschlag von Claude in T-004, Bestätigung durch den Nutzer im Review steht aus.

## E-023 · 2026-12-17 · gültig – Kein Podman in der Entwicklung (DEV nativ ohne Container)
- **Ersetzt:** den Teil „Standard WSL2 + Podman" aus E-019 und die Dev-Nutzung aus E-017. Das Modulprinzip aus E-019 (jeder startet nur nötige Bausteine) bleibt.
- **Entscheidung:** In der Entwicklung wird kein Podman genutzt. Standard ist `infra\dev.ps1`: portables PostgreSQL (E-018), Backend und Frontend nativ. Das gilt als Standard für alle, nicht nur für schwache Rechner (präzisiert E-018).
- **Folgen:** Architekturdiagramm (`docs/architektur.md`) und AGENTS.md angepasst. `infra/README.md`, Compose-Dateien und T-018 (Compose-Start mit Podman prüfen) sind noch auf den alten Stand und müssen nachgezogen werden. F-012 (Container in der Entwicklung) ist für DEV hinfällig.
- **Annahme:** Podman/Container bleiben für den Betrieb auf den Servern denkbar (E-017, mit der IT zu klären). Bestätigung durch den Nutzer steht aus.
- **Quelle:** Nutzerantwort („wir nutzen kein Podman in der DEV").

## E-024 · 2026-12-17 · gültig (Annahme) – Wetter-Prototyp: Bright Sky (DWD) und Open-Meteo-Ortssuche
- **Entscheidung:** Für den ersten Live-Wetter-Prototyp (T-021) liefert Bright Sky (`api.brightsky.dev`, bereitet DWD Open Data auf, ohne Schlüssel) die Messwerte und Vorhersage. Die Ortssuche (Name zu Koordinaten) macht die Geokodierung von Open-Meteo (ohne Schlüssel). Beide stehen hinter austauschbaren Adaptern im Backend.
- **Folgen:** Es werden nur Ortsname und Koordinaten übertragen, keine Nutzerdaten. Abruf nur über das Backend, Proxy per `HTTPS_PROXY` (E-011). Für den Betrieb zu klären: direkt DWD abrufen, eine eigene Bright-Sky-Instanz im Haus betreiben (quelloffen, selbst hostbar) und eine interne Ortssuche. Nutzungsbedingungen sind nicht geprüft. Konkretisiert E-012, T-007 baut darauf auf.
- **Annahme:** Die Wahl der beiden Dienste ist ein Vorschlag von Claude zum Ausprobieren, vom Nutzer nicht bestätigt. Die Ampel-Grenzwerte sind Testwerte (E-016).
- **Quelle:** Nutzerwunsch („echte Wetterdaten, Rosenheim live sehen"), Dienstwahl durch Claude.


## E-025 · 2026-12-17 · gültig – Arbeitsweise Spec → Test → Code → Review (5 Phasen)
- **Entscheidung:** Für die Zusammenarbeit mit Agents gilt ein fester Ablauf. Der Nutzer ist Software-Director (Architektur, Abnahme, Test-Orakel), der Agent setzt in kleinen, prüfbaren Schritten um.
  1. **Ziel und Schnitt:** OKRs geben die Richtung, hängen aber nie an Mini-Tasks. Arbeit wird in kleine Stories/Tasks nach SMART und INVEST geschnitten (Baby Steps, keine Riesen-Refactorings). Ist eine Anfrage unklar oder zu groß: kurz stoppen, Zerlegung vorschlagen, Spec und erwartetes Ergebnis klären.
  2. **Spec vor Code:** Verträge, Schnittstellen (REST/OpenAPI), Datenmodell, Struktur und Architekturentscheidungen vorher klären und dokumentieren. Spec und Entscheidungen werden im Gleichschritt mit dem Code (im selben PR) geändert.
  3. **Tests und Testdaten:** Risikobasiertes TDD. Logik und APIs gründlich testen, für Triviales keine Tests erzwingen. Der Agent liefert Testdaten, Grenzfälle und Tests, formuliert aber Input und erwartetes Outcome so, dass der Nutzer es bestätigt. Fachliche Erwartungswerte nie stillschweigend erfinden.
  4. **Code, PR, CI:** Ein Task = ein kleiner Branch/PR. Kein unaufgefordertes Over-Engineering. Sicherheit und NFRs (Auth, Rechte, Eingabeprüfung, Datenschutz) von Anfang an mitdenken.
  5. **Review und Freigabe:** Nach jedem Schritt eine kompakte Zusammenfassung: was geändert wurde, welche Tests es gibt und ob sie die Grenzfälle abdecken, worauf der Mensch besonders achten soll. Sicherheits-, Performance- und Randfall-Risiken werden proaktiv genannt.
- **Maß:** So wenig Prozess wie nötig, so viel Prüfung wie das Risiko verlangt. Wegwerf-Prototypen dürfen schlanker sein, Richtung Produktion gilt die volle Strenge.
- **Folgen:** Ergänzt das Ticketsystem (ein Ticket = eine Session = ein Task). Passt zu E-016 (erfundene Testwerte sind als solche gekennzeichnet). Als Arbeitsregel 9 in `AGENTS.md`.
- **Quelle:** Vorgabe des Nutzers im Gespräch (Arbeitsanweisung „Spec → Test → Code → Review").


## E-026 · 2026-12-17 · gültig (Teile Annahme) – GitHub ist die Hauptablage, Arbeit über Branches und Pull Requests
- **Entscheidung:** GitHub (`John-Kellner/AI-Training`) ist die Hauptablage des Projekts. Das Netz-Repo (`\\tsclient\VIBE-51\repo`) ist eine Kopie. Push-Reihenfolge: erst GitHub, dann Netz-Repo (nur nach Freigabe des Nutzers).
- **Folgen:** Neue Arbeit entsteht auf einem Branch pro Ticket und kommt per Pull Request nach `main`, der Nutzer prüft und mergt. Kein direkter Push auf `main` durch Mitentwickler. Ins Netz-Repo geht der Stand auf einen eigenen Branch `github-main`, nicht auf `main` dort (Pack-Datei-Umweg, normaler Push scheitert dort; Stand 2026-12-17 festgelegt). Dort liegende Branches anderer werden nicht angefasst. Agents prüfen vor einem Push, ob Mitentwickler auf `main` oder in eigenen Branches gepusht haben.
- **Annahme:** Dass dieselbe Regel für alle Mitentwickler gilt und `main` auf GitHub per Branch-Schutz gesperrt wird, ist ein Vorschlag von Claude. Beides muss der Nutzer als Repo-Owner einstellen und mit den Kollegen absprechen, bestätigt ist es nicht. Auslöser: Am 2026-12-17 hat ein Mitentwickler zweimal direkt auf `origin/main` im Netz-Repo geschrieben, so dass unser `main` auseinanderlief und per Merge zusammengeführt werden musste.
- **Quelle:** Nutzerantwort („GitHub ist meine Hauptablage"), Konsequenzen als Vorschlag von Claude.
