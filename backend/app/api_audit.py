"""Lesende HTTP-Schnittstelle für das Audit-Log (T-003c, US-11).

Nur GET: Das Log ist nicht änderbar. Die Rollenprüfung (Admin und Auditor) kommt mit T-002;
bis dahin ist der Endpunkt NICHT geschützt und darf nicht aus dem Entwicklungsnetz heraus erreichbar sein.
"""
from __future__ import annotations

import re
from datetime import UTC, datetime
from typing import Annotated, Any, Literal

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, BeforeValidator, ConfigDict
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .db.session import db_session
from .models.audit import AuditEintrag

router = APIRouter(prefix="/api/audit", tags=["audit"])


class AuditEintragAusgabe(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    zeitpunkt: datetime
    akteur: str
    tabelle: str
    aktion: Literal["anlegen", "aendern", "loeschen"]
    schluessel: list[Any] | None
    alt: dict[str, Any] | None
    neu: dict[str, Any] | None


class AuditSeite(BaseModel):
    items: list[AuditEintragAusgabe]
    gesamt: int
    limit: int
    offset: int


_ISO = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})?")


def _nur_iso(wert: object) -> object:
    """Nur ISO-8601-Zeitpunkte, keine Unix-Zeitstempel oder Zahlen (pydantic nähme sie sonst an)."""
    if isinstance(wert, str) and _ISO.fullmatch(wert):
        return wert
    raise ValueError("kein ISO-8601-Zeitpunkt, z. B. 2026-12-17T08:30:00Z")


Zeitpunkt = Annotated[datetime, BeforeValidator(_nur_iso)]


def _utc(wert: datetime | None) -> datetime | None:
    """Zeitangaben ohne Zone gelten als UTC, damit die Abfrage nicht von der Serverzone abhängt."""
    if wert is not None and wert.tzinfo is None:
        return wert.replace(tzinfo=UTC)
    return wert


@router.get("", response_model=AuditSeite, summary="Audit-Einträge lesen und filtern")
def audit_lesen(
    db: Annotated[Session, Depends(db_session)],
    tabelle: Annotated[str | None, Query(max_length=80)] = None,
    aktion: Literal["anlegen", "aendern", "loeschen"] | None = None,
    akteur: Annotated[str | None, Query(max_length=100)] = None,
    von: Annotated[Zeitpunkt | None, Query(description="ab, einschließlich (ohne Zone = UTC)")] = None,
    bis: Annotated[Zeitpunkt | None, Query(description="bis, einschließlich (ohne Zone = UTC)")] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0, le=1_000_000)] = 0,
) -> AuditSeite:
    bedingungen = []
    if tabelle is not None:
        bedingungen.append(AuditEintrag.tabelle == tabelle)
    if aktion is not None:
        bedingungen.append(AuditEintrag.aktion == aktion)
    if akteur is not None:
        bedingungen.append(AuditEintrag.akteur == akteur)
    if (von := _utc(von)) is not None:
        bedingungen.append(AuditEintrag.zeitpunkt >= von)
    if (bis := _utc(bis)) is not None:
        bedingungen.append(AuditEintrag.zeitpunkt <= bis)

    gesamt = db.scalar(select(func.count()).select_from(AuditEintrag).where(*bedingungen)) or 0
    zeilen = db.scalars(
        select(AuditEintrag)
        .where(*bedingungen)
        .order_by(AuditEintrag.zeitpunkt.desc(), AuditEintrag.id.desc())
        .limit(limit)
        .offset(offset)
    ).all()
    return AuditSeite(
        items=[AuditEintragAusgabe.model_validate(z) for z in zeilen], gesamt=gesamt, limit=limit, offset=offset
    )
