# Was noch fehlt, um ein Codegerüst zu bauen

Bitte pro Punkt kurz antworten ("Default ok" reicht, wo ein Vorschlag steht).

## 1. Rahmen & Betrieb
- [x] **Einsatzumfeld:** Behörde (entschieden). Folgen: strenge DSGVO-/Datenschutzvorgaben, vermutlich BSI-Grundschutz-Anforderungen, Nachvollziehbarkeit/Revisionssicherheit, Datenhaltung in DE/EU, Cloud-LLMs nur nach Freigabe.
- [x] **Hosting:** Eigenes Hosting (On-Premise) mit eigenem, selbst betriebenem LLM (entschieden). Keine Cloud-LLM-APIs. Offen: GPU-Hardware vorhanden? Internetzugang für MCP-Quellen erlaubt?
- [ ] **Nutzerzahl & Rollen:** Wie viele Nutzer? Welche Rollen (z. B. Admin, Einsatzleiter, Techniker, Lagerist, Leser)?
- [ ] **Team, Budget, Zeitplan:** Wer entwickelt, bis wann soll ein MVP stehen?
- [ ] **Sprache der UI/KI:** nur Deutsch oder mehrsprachig?

- [x] **Benutzerverzeichnis:** Active Directory vorhanden (entschieden). Plan: Anmeldung über AD (Keycloak als Broker per LDAP/Kerberos oder ADFS/OIDC), AD-Gruppen werden auf Rollen gemappt. Offen: Welche AD-Gruppen/Rollen? Kerberos-SSO gewünscht? Anbindung per LDAPS erlaubt?
- [ ] **Netz/Internet für MCP-Quellen:** direkt, nur über Proxy oder gar nicht? (offen)

## 2. Fachliches Domänenmodell
- [ ] Welche **Objekte** gibt es genau? Vorschlag: UAV/Flugzeug, Komponenten (Akku, Motor, Payload), Einsatz/Mission, Flugplan, Wartungsauftrag, Lagerartikel/Bestand, Transport/Logistik, Dokument, Projekt, Person/Pilot.
- [ ] **Wartungsregeln:** Intervalle nach Flugstunden/Zyklen/Kalender?
- [ ] **Regulatorik:** z. B. EU-Drohnenverordnung 2019/947, SORA, Betriebsgenehmigungen, Pilotenlizenzen – muss die Plattform das prüfen/abbilden?
- [ ] **Beispieldaten/-dokumente:** 5–10 echte (anonymisierte) Flugplanungsunterlagen, Wartungsprotokolle, Lagerlisten.
- [ ] **Bestehende Systeme:** Excel, SAP, Ticketsystem, SharePoint…? Migration/Import nötig?

## 3. KI / RAG
- [x] **LLM:** Gemma 5 27B, lokal selbst betrieben (entschieden). GPU: RTX PRO 6000 Blackwell (entschieden, 96 GB VRAM). Offen: Betriebsumgebung (Vorschlag vLLM), Quantisierung (bf16/FP8 möglich), Anzahl GPUs, Embedding-Modell, Tool-Calling-Fähigkeit für MCP prüfen.
- [ ] **Dokumenttypen für RAG:** PDF, Word, Excel, Scans (OCR nötig?), Bilder?
- [ ] **Datenmenge:** ca. Anzahl Dokumente / GB.
- [ ] **Halluzinationsschutz konkret:** Antwort nur bei Treffer über Schwellwert? Zitat mit Seitenzahl? Anzeige "unsicher" als Ampel? *Vorschlag: Pflichtzitate + Schwellwert + "Ich weiß es nicht".*
- [ ] **Rechte im RAG:** Suche muss nach Rolle filtern (Vorschlag: Metadatenfilter pro Dokument).
- [ ] **KI-Aktionen:** Darf die KI nur lesen/vorschlagen oder auch schreiben? *Vorschlag: nur Entwürfe, Freigabe durch Mensch.*

## 4. Externe Quellen (MCP)
- [ ] Welche zuerst? Vorschläge: Wetter (DWD), Luftraum/Flugbeschränkungen (z. B. DFS/dipul), NOTAMs, Lieferanten-/Herstellerportale.
- [ ] Brauchen diese API-Keys/Lizenzen? Wer stellt sie?

## 5. Technik-Stack (Vorschlag, bitte bestätigen oder ändern)
| Bereich | Vorschlag |
|---|---|
| Backend | Python + FastAPI (gut für KI/RAG) |
| Datenbank | PostgreSQL + pgvector (Relational + Vektorsuche in einem) |
| Frontend | React/Next.js als responsive **PWA** (mobil ohne native App) |
| Auth | OIDC/SSO (z. B. Keycloak) + RBAC |
| Audit | Append-only Audit-Tabelle |
| MCP | MCP-Client im Backend, Tools als Plugins |
| Deployment | Docker Compose, später Kubernetes |
| Tests | pytest, Playwright |

- [ ] Gibt es **Vorgaben/Präferenzen** (Sprache, Firmenstandard, Team-Skills)?
- [ ] **Mobil:** reicht PWA oder native App (iOS/Android) gewünscht? Offline-Fähigkeit im Feld?

## 5b. Nicht-funktionale Anforderungen
- [ ] Verfügbarkeit, Backup, Aufbewahrungsfristen für Audit-Logs
- [ ] DSGVO/Löschkonzepte, Verschlüsselung
- [ ] Barrierefreiheit

## 6. Priorisierung
- [ ] Welcher **Anwendungsfall zuerst** (Vorschlag: Wartung + Flugplanung mit RAG-Suche)?
- [ ] Was ist **Muss** fürs MVP, was später?

## Was ich daraus baue (sobald geklärt)
1. Repo-Struktur (`backend/`, `frontend/`, `infra/`, `docs/`)
2. Datenmodell + Migrationen
3. Auth/Rollen + Audit-Log-Mechanik
4. RAG-Pipeline (Ingestion, Chunking, Retrieval mit Rechtefilter, Antwort mit Quellen)
5. MCP-Plugin-Schnittstelle mit einem Beispiel-Connector
6. Responsive UI-Grundgerüst (Login, Dashboard, Suche/Chat, Detailansichten)
7. Docker Compose + Tests (inkl. Rechte- und Halluzinations-Testset)
