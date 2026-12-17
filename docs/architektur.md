# Architektur (Mermaid)

Soll-Architektur des MVP (Einsatzplaner, Vision 2) und Ausblick auf Phase 2. Grundlage sind die Entscheidungen in `docs/wissen/entscheidungen.md`. Die Diagramme rendern auf GitHub und in gängigen Markdown-Vorschauen. Gepflegt in Ticket T-019. Ändert sich eine Entscheidung, werden die Diagramme im selben Commit angepasst.

## 1. Systemübersicht

```mermaid
flowchart LR
    subgraph Feld["Endgerät (Tablet/Handy)"]
        PWA["React-PWA<br/>Offline-Cache + Sync (T-016)"]
    end

    subgraph Netz["Eigenes Netz der Behörde (On-Premise, E-002)"]
        API["Backend FastAPI<br/>Rollen aus AD-Gruppen (E-013)"]
        DB[("PostgreSQL 16<br/>pgvector erst Phase 2")]
        AD["Active Directory<br/>LDAPS (E-021)"]
        PROXY["Behörden-Proxy (E-011)"]
        LLM["Modell-Schnittstelle (austauschbar)<br/>Phase 2: Gemma 5 27B auf RTX PRO 6000"]
    end

    subgraph Extern["Internet"]
        DWD["DWD Wetter (E-012)"]
        DFS["DFS / dipul Geozonen (E-012)"]
    end

    PWA -- "HTTPS /api" --> API
    API -- "Anmeldung per LDAPS-Bind" --> AD
    API --> DB
    API -- "Wetter, Geozonen" --> PROXY
    PROXY --> DWD
    PROXY --> DFS
    API -. "Phase 2 (RAG)" .-> LLM
    LLM -.-> DB
```

Hinweise: Kein Keycloak (E-021), Login läuft direkt gegen das AD. Keine Cloud-KI (E-002). Internet gibt es nur über den Proxy. Die Phase-2-Elemente sind gestrichelt.

## 2. Datenmodell (T-004)

Es sind nur Tabellen und Beziehungen dargestellt. Spalten stehen in `backend/app/models/`. Alle `0..1`-Beziehungen sind in der Datenbank optional (Fremdschlüssel nullbar).

```mermaid
erDiagram
    drohnenprofil ||--o{ wartungsintervall : "hat"
    drohnenprofil ||--o{ profil_qualifikation : "verlangt"
    qualifikationsart ||--o{ profil_qualifikation : ""
    drohnenprofil ||--o{ drohne : "Typ von"
    drohne |o--o{ akku : "zugeordnet"

    pilot ||--o{ pilot_qualifikation : "besitzt"
    qualifikationsart ||--o{ pilot_qualifikation : ""
    drohnenprofil |o--o{ pilot_qualifikation : "Einweisung je Profil"

    route ||--o{ routenpunkt : "besteht aus"
    einsatz }o--o| pilot : ""
    einsatz }o--o| drohne : ""
    einsatz }o--o| route : ""

    drohnenprofil |o--o{ checkliste : "gilt für"
    checkliste ||--o{ checklistenpunkt : "enthält"
    wartung }o--o| drohne : ""
    wartung }o--o| akku : ""
    wartung }o--o| checkliste : "nutzt"

    flugprotokoll }o--o| einsatz : ""
    flugprotokoll }o--|| pilot : ""
    flugprotokoll }o--|| drohne : ""
    flugprotokoll }o--o| akku : ""
    flugprotokoll }o--o| route : ""
    flugprotokoll |o--o| flugprotokoll : "Nachtrag zu"

    checklistenergebnis }o--|| checklistenpunkt : ""
    checklistenergebnis }o--o| wartung : "bei Wartung"
    checklistenergebnis }o--o| flugprotokoll : "bei Flug"
```

Hinweis: Das Audit-Log (T-003) ist noch keine Tabelle. Der Anknüpfungspunkt steht in `backend/app/db/audit.py`.

## 3. Entwicklungsumgebung (modular, E-019)

```mermaid
flowchart TB
    subgraph Standard["Standard: WSL2 + Podman (E-017)"]
        PM["Podman-VM"] --> CDB[("Container db<br/>127.0.0.1:5432")]
        PM --> CBE["Container backend"]
        PM --> CFE["Container frontend"]
    end

    subgraph Leicht["Leicht, ohne Container (E-018)"]
        PG[("Portables PostgreSQL 16<br/>.tools/pgsql")]
    end

    subgraph Nativ["Nativ (infra\dev.ps1)"]
        NBE["Backend (Python 3.12)"]
        NFE["Frontend (Node 22, Vite)"]
    end

    NBE --> CDB
    NBE --> PG
    NFE -- "/api" --> NBE
    CDB -. "nie gleichzeitig: Port 5432" .- PG
```

Jeder startet nur die Bausteine, die sein Ticket braucht. Details und Ressourcenbedarf: `infra/README.md`. Der Compose-Start ist noch nicht praktisch geprüft (F-012, T-018).
