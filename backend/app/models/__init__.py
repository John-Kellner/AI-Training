"""Fachliches Datenmodell (T-004). Alle Modelle hier importieren, damit Alembic sie kennt."""
from app.db.base import Base
from app.models.audit import AuditEintrag
from app.models.drohne import Akku, Drohne, DrohnenProfil, ProfilQualifikation, Wartungsintervall
from app.models.einsatz import Einsatz, Route, Routenpunkt
from app.models.personal import Pilot, PilotQualifikation, Qualifikationsart
from app.models.protokoll import (
    Checkliste,
    Checklistenergebnis,
    Checklistenpunkt,
    Flugprotokoll,
    Wartung,
)

__all__ = [
    "Akku",
    "AuditEintrag",
    "Base",
    "Checkliste",
    "Checklistenergebnis",
    "Checklistenpunkt",
    "Drohne",
    "DrohnenProfil",
    "Einsatz",
    "Flugprotokoll",
    "Pilot",
    "PilotQualifikation",
    "ProfilQualifikation",
    "Qualifikationsart",
    "Route",
    "Routenpunkt",
    "Wartung",
    "Wartungsintervall",
]
