"""Pilot und Qualifikationen. Personenbezug minimal: Anmeldename aus dem AD (T-002), Anzeigename."""
from __future__ import annotations

from datetime import date

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Testwert, Zeitstempel


class Qualifikationsart(Testwert, Zeitstempel, Base):
    __tablename__ = "qualifikationsart"

    id: Mapped[int] = mapped_column(primary_key=True)
    bezeichnung: Mapped[str] = mapped_column(String(120), unique=True)
    gueltigkeit_monate: Mapped[int | None]  # None = unbefristet


class Pilot(Testwert, Zeitstempel, Base):
    __tablename__ = "pilot"

    id: Mapped[int] = mapped_column(primary_key=True)
    benutzername: Mapped[str] = mapped_column(String(120), unique=True)  # AD-Anmeldename (T-002)
    anzeigename: Mapped[str] = mapped_column(String(120))
    aktiv: Mapped[bool] = mapped_column(default=True)

    qualifikationen: Mapped[list[PilotQualifikation]] = relationship(
        back_populates="pilot", cascade="all, delete-orphan"
    )


class PilotQualifikation(Testwert, Zeitstempel, Base):
    """Nachweis einer Qualifikation mit Gültigkeit (für die Ampel und US-4)."""

    __tablename__ = "pilot_qualifikation"
    __table_args__ = (
        CheckConstraint("gueltig_bis IS NULL OR gueltig_bis >= erworben_am", name="gueltigkeit"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    pilot_id: Mapped[int] = mapped_column(ForeignKey("pilot.id", ondelete="CASCADE"), index=True)
    qualifikationsart_id: Mapped[int] = mapped_column(
        ForeignKey("qualifikationsart.id", ondelete="RESTRICT")
    )
    # Einweisungen gelten je Drohnentyp, andere Qualifikationen allgemein (profil_id leer)
    profil_id: Mapped[int | None] = mapped_column(ForeignKey("drohnenprofil.id", ondelete="RESTRICT"))
    erworben_am: Mapped[date]
    gueltig_bis: Mapped[date | None]
    nachweis: Mapped[str | None] = mapped_column(String(200))  # z. B. Aktenzeichen, keine Datei

    pilot: Mapped[Pilot] = relationship(back_populates="qualifikationen")
    qualifikationsart: Mapped[Qualifikationsart] = relationship()
    profil: Mapped["DrohnenProfil | None"] = relationship()  # noqa: F821
