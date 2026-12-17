"""Route mit Wegpunkten und Einsatz (US-3, US-4)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Numeric, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Testwert, Zeitstempel
from app.models.typen import EinsatzStatus, RoutenQuelle, text_enum

# Koordinaten in WGS84 als Dezimalgrad. Geometrie-Typen (PostGIS) erst, wenn T-011 sie braucht.
Breite = Numeric(9, 6)
Laenge = Numeric(9, 6)


class Route(Testwert, Zeitstempel, Base):
    __tablename__ = "route"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    quelle: Mapped[RoutenQuelle] = mapped_column(
        text_enum(RoutenQuelle, "routenquelle"), default=RoutenQuelle.MANUELL
    )
    quelldatei: Mapped[str | None] = mapped_column(String(255))  # Dateiname beim CSV-Import

    punkte: Mapped[list[Routenpunkt]] = relationship(
        back_populates="route", cascade="all, delete-orphan", order_by="Routenpunkt.reihenfolge"
    )


class Routenpunkt(Base):
    __tablename__ = "routenpunkt"
    __table_args__ = (
        UniqueConstraint("route_id", "reihenfolge", name="uq_routenpunkt_route_reihenfolge"),
        CheckConstraint("breite BETWEEN -90 AND 90 AND laenge BETWEEN -180 AND 180", name="koordinaten"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    route_id: Mapped[int] = mapped_column(ForeignKey("route.id", ondelete="CASCADE"))
    reihenfolge: Mapped[int]
    breite: Mapped[Decimal] = mapped_column(Breite)
    laenge: Mapped[Decimal] = mapped_column(Laenge)
    hoehe_m: Mapped[Decimal | None] = mapped_column(Numeric(6, 1))  # über Grund

    route: Mapped[Route] = relationship(back_populates="punkte")


class Einsatz(Testwert, Zeitstempel, Base):
    __tablename__ = "einsatz"
    __table_args__ = (CheckConstraint("ende > beginn", name="zeitraum"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    titel: Mapped[str] = mapped_column(String(200))
    ort: Mapped[str] = mapped_column(String(200))
    ort_breite: Mapped[Decimal | None] = mapped_column(Breite)
    ort_laenge: Mapped[Decimal | None] = mapped_column(Laenge)
    beginn: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    ende: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[EinsatzStatus] = mapped_column(
        text_enum(EinsatzStatus, "einsatzstatus"), default=EinsatzStatus.GEPLANT
    )
    pilot_id: Mapped[int | None] = mapped_column(ForeignKey("pilot.id", ondelete="RESTRICT"), index=True)
    drohne_id: Mapped[int | None] = mapped_column(ForeignKey("drohne.id", ondelete="RESTRICT"), index=True)
    route_id: Mapped[int | None] = mapped_column(ForeignKey("route.id", ondelete="RESTRICT"))
    bemerkung: Mapped[str | None] = mapped_column(Text)

    pilot: Mapped["Pilot | None"] = relationship()  # noqa: F821
    drohne: Mapped["Drohne | None"] = relationship()  # noqa: F821
    route: Mapped[Route | None] = relationship()
