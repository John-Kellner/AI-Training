"""Audit-Log (T-003): nicht änderbare Protokolltabelle. Append-only wird in der Datenbank per Trigger
erzwungen (Migration 0002), nicht im Anwendungscode."""
from datetime import datetime
from typing import Any

from sqlalchemy import BigInteger, CheckConstraint, DateTime, Identity, Index, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class AuditEintrag(Base):
    __tablename__ = "audit_eintrag"
    __table_args__ = (
        CheckConstraint("aktion in ('anlegen', 'aendern', 'loeschen')", name="aktion_gueltig"),
        Index("ix_audit_eintrag_zeitpunkt", "zeitpunkt"),
        Index("ix_audit_eintrag_tabelle", "tabelle"),
        Index("ix_audit_eintrag_akteur", "akteur"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(), primary_key=True)
    zeitpunkt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    akteur: Mapped[str] = mapped_column(String(100), nullable=False)  # AD-Kennung, bis T-002 "system"
    tabelle: Mapped[str] = mapped_column(String(80), nullable=False)
    aktion: Mapped[str] = mapped_column(String(20), nullable=False)
    schluessel: Mapped[list[Any] | None] = mapped_column(JSONB)
    alt: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    neu: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
