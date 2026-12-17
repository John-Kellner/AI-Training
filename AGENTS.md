# AGENTS.md – Einsatzplaner für Drohnenflug

Einstiegspunkt für alle Agents und Entwickler. Kurz halten: Details stehen im Wissensboard (`docs/wissen/`).

## Projekt in drei Sätzen
Web-App/PWA für Behörden-UAV-Einsätze: Der Pilot sieht, wann, wie und wo er mit welcher Drohne fliegen kann (Ampel), und die Flugdokumentation entsteht automatisch. **MVP = Vision 2 (Einsatzplaner)**, **Phase 2 = Vision 1 (KI/RAG-Plattform)**. Der Mensch trägt die Verantwortung, die App ist eine Entscheidungshilfe.

## Feste Rahmenbedingungen (Details: `docs/wissen/entscheidungen.md`)
- Behörde: DSGVO, Revisionssicherheit, Daten bleiben im eigenen Netz.
- Eigenes On-Premise-Hosting, **keine Cloud-KI**. Modell ab Phase 2: Gemma 5 27B auf RTX PRO 6000 Blackwell (96 GB), hinter austauschbarer Schnittstelle.
- Login und Rollen direkt über das vorhandene Active Directory per LDAPS (E-021, Gruppen E-013, zunächst ohne SSO E-014).
- Internet nur über den Behörden-Proxy (E-011). Datenquellen: DWD, DFS/dipul (E-012).
- Tech-Stack (E-010, E-021): FastAPI, PostgreSQL mit pgvector, React-PWA, Compose. Kein Keycloak: Login direkt gegen das AD im Backend. Container nur für den Betrieb denkbar (E-017, mit IT zu klären), Compose bleibt Docker-kompatibel.
- Entwicklungsumgebung (E-023, ersetzt E-019-Standard): **kein Podman in der DEV.** Alles nativ mit `infra\dev.ps1` (portables PostgreSQL 16, E-018; Backend und Frontend nativ), jeder startet nur die nötigen Bausteine. Details: `infra/README.md` (dort noch alter Stand, siehe E-023).
- UI: hell, sehr hoher Kontrast, große Touch-Ziele, Status nie nur über Farbe (Nutzung im Freien bei Tageslicht).
- Offline-fähig im Feld (PWA mit Sync).

## Wo liegt was
| Pfad | Inhalt |
|---|---|
| `docs/01…05-*.md` | Userstories beider Visionen, OKR, MVP-Roadmap, Checkliste fürs Codegerüst |
| `docs/wissen/` | **Wissensboard**: Entscheidungen, Nutzererkenntnisse, offene Fragen |
| `prototyp/` | klickbarer UI-Prototyp (Demo-Daten) |
| `docs/tickets/` | **Ticketsystem**: ein Ticket pro Arbeitspaket, Index und Session-Regeln in der README dort |
| `.claude/skills/wissensboard/` | Skill zum Pflegen des Boards |
| `.claude/skills/ticket/` | Skill für Tickets (anlegen, Session starten, übergeben, abschließen) |

## Arbeitsregeln
1. **Neue Nutzer- oder Wissenserkenntnis = Board aktualisieren.** Dafür den Skill `wissensboard` nutzen, im selben Commit wie die Änderung.
2. Entscheidungen nie stillschweigend ändern: neuen Eintrag anlegen, alten als „ersetzt" markieren.
3. Unbestätigtes als *Annahme* kennzeichnen, nicht als Fakt eintragen.
4. Keine personenbezogenen Daten, Zugangsdaten oder echten Einsatzdaten ins Repo.
5. Userstories in `docs/` mitziehen, wenn eine Erkenntnis sie ändert.
6. **Eine Session pro Ticket** (`docs/tickets/`). Skill `ticket` nutzen: erst Ticket lesen, Status setzen, nur den Ticket-Umfang bearbeiten, am Ende übergeben oder auf `Review` setzen. `erledigt` setzt der Nutzer.
7. Commits klein, mit klarer Nachricht. Kein Push ohne Freigabe des Nutzers. GitHub ist die Hauptablage (E-026): erst GitHub, dann Netz-Repo. Arbeit auf Branches mit Pull Request, nie direkt auf `main`.
8. Mehrere Sessions arbeiten im selben Ordner: nur eigene Dateien stagen (`git add <pfade>`, nie `git add -A`), kein stash, reset oder Branch-Wechsel ohne Absprache.
9. **Arbeitsweise Spec → Test → Code → Review** (E-025): Ziel in kleine SMART-Tasks schneiden, erst Spec, dann Tests mit Input und erwartetem Outcome (der Nutzer bestätigt das fachliche Ergebnis, nie still erfinden), dann Code, am Ende kompakte Review-Zusammenfassung mit Risiken. Prozess so schlank wie das Risiko erlaubt, Prototypen dürfen schlanker sein.
