# T-002 · Anmeldung über Active Directory und Rollen

| Feld | Wert |
|---|---|
| Status | offen |
| Phase | MVP |
| Userstory | US-10 |
| Abhängig von | T-001 |
| Blockiert durch | – |
| Session | – |

## Ziel
Nutzer melden sich über das AD an und sehen nur die Funktionen ihrer Rolle.

## Akzeptanzkriterien
- [ ] Login über AD (Vorschlag: Keycloak mit LDAPS)
- [ ] Rollen Pilot, Einsatzplaner, Wartungstechniker, Admin, Auditor aus AD-Gruppen gemappt
- [ ] Oberfläche und API zeigen nur erlaubte Funktionen
- [ ] Automatisierte Rollen-Tests je Rolle

## Hinweise für die Session
Vor dem Start lesen: `AGENTS.md`, `docs/tickets/README.md` (Session-Regeln), `docs/04-vision-einsatzplaner-userstories.md` (US-10), passende Einträge in `docs/wissen/`.
Relevante Entscheidungen: E-004 (AD), E-013 (Gruppen `UAV-Pilot`, `UAV-Einsatzplaner`, `UAV-Wartung`, `UAV-Admin`, `UAV-Auditor`, konfigurierbar), E-014 (normaler Login, Kerberos-SSO später).

## Übergabe und Protokoll
_noch leer_
