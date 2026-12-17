"""Checklisten, Wartung und Flugprotokoll (US-6 bis US-8).

Sperre nach Bestätigung und Nachträge (US-8) setzt T-014 fachlich um; hier liegen nur die Felder.
"""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Numeric, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Testwert, Zeitstempel
from app.models.typen import ChecklistenTyp, ProtokollStatus, WartungsObjekt, text_enum


class Checkliste(Testwert, Zeitstempel, Base):
    """Vorlage, z. B. Pre-Flight-Sichtprüfung oder Wartungscheckliste. Optional je Drohnentyp."""

    __tablename__ = "checkliste"
    __table_args__ = (UniqueConstraint("name", "version", name="uq_checkliste_name_version"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    version: Mapped[int] = mapped_column(default=1)
    typ: Mapped[ChecklistenTyp] = mapped_column(text_enum(ChecklistenTyp, "checklistentyp"))
    profil_id: Mapped[int | None] = mapped_column(ForeignKey("drohnenprofil.id", ondelete="RESTRICT"))
    aktiv: Mapped[bool] = mapped_column(default=True)

    punkte: Mapped[list[Checklistenpunkt]] = relationship(
        back_populates="checkliste", cascade="all, delete-orphan", order_by="Checklistenpunkt.reihenfolge"
    )


class Checklistenpunkt(Base):
    __tablename__ = "checklistenpunkt"
    __table_args__ = (
        UniqueConstraint("checkliste_id", "reihenfolge", name="uq_checklistenpunkt_liste_reihenfolge"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    checkliste_id: Mapped[int] = mapped_column(ForeignKey("checkliste.id", ondelete="CASCADE"))
    reihenfolge: Mapped[int]
    text: Mapped[str] = mapped_column(String(300))
    pflicht: Mapped[bool] = mapped_column(default=True)

    checkliste: Mapped[Checkliste] = relationship(back_populates="punkte")


class Wartung(Testwert, Zeitstempel, Base):
    """Durchgeführte Wartung an genau einer Drohne oder einem Akku."""

    __tablename__ = "wartung"
    __table_args__ = (
        CheckConstraint("(drohne_id IS NULL) <> (akku_id IS NULL)", name="genau_ein_objekt"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    objekt: Mapped[WartungsObjekt] = mapped_column(text_enum(WartungsObjekt, "wartungsobjekt"))
    drohne_id: Mapped[int | None] = mapped_column(ForeignKey("drohne.id", ondelete="RESTRICT"), index=True)
    akku_id: Mapped[int | None] = mapped_column(ForeignKey("akku.id", ondelete="RESTRICT"), index=True)
    durchgefuehrt_am: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    durchgefuehrt_von: Mapped[str] = mapped_column(String(120))  # AD-Anmeldename
    betriebsstunden_stand: Mapped[Decimal | None] = mapped_column(Numeric(8, 2))
    zyklen_stand: Mapped[int | None]
    checkliste_id: Mapped[int | None] = mapped_column(ForeignKey("checkliste.id", ondelete="RESTRICT"))
    bemerkung: Mapped[str | None] = mapped_column(Text)
    # Foto und Unterschrift (US-7) folgen mit T-006

    ergebnisse: Mapped[list[Checklistenergebnis]] = relationship(back_populates="wartung")


class Flugprotokoll(Testwert, Zeitstempel, Base):
    __tablename__ = "flugprotokoll"
    __table_args__ = (
        CheckConstraint("landung IS NULL OR landung > start", name="zeitraum"),
        CheckConstraint(
            "(status = 'bestaetigt') = (bestaetigt_am IS NOT NULL)", name="bestaetigung"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    einsatz_id: Mapped[int | None] = mapped_column(ForeignKey("einsatz.id", ondelete="RESTRICT"), index=True)
    pilot_id: Mapped[int] = mapped_column(ForeignKey("pilot.id", ondelete="RESTRICT"), index=True)
    drohne_id: Mapped[int] = mapped_column(ForeignKey("drohne.id", ondelete="RESTRICT"), index=True)
    akku_id: Mapped[int | None] = mapped_column(ForeignKey("akku.id", ondelete="RESTRICT"))
    route_id: Mapped[int | None] = mapped_column(ForeignKey("route.id", ondelete="RESTRICT"))
    start: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    landung: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    ort: Mapped[str] = mapped_column(String(200))
    # Wetter zum Flugzeitpunkt mit Quelle und Abrufzeit (US-1, US-8), Struktur folgt mit T-007
    wetter: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    status: Mapped[ProtokollStatus] = mapped_column(
        text_enum(ProtokollStatus, "protokollstatus"), default=ProtokollStatus.ENTWURF
    )
    bestaetigt_am: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    nachtrag_zu_id: Mapped[int | None] = mapped_column(
        ForeignKey("flugprotokoll.id", ondelete="RESTRICT")
    )  # Korrekturen nur als Nachtrag (US-8)
    bemerkung: Mapped[str | None] = mapped_column(Text)

    ergebnisse: Mapped[list[Checklistenergebnis]] = relationship(back_populates="flugprotokoll")


class Checklistenergebnis(Base):
    """Abgehakter Punkt, gehört zu genau einer Wartung oder einem Flugprotokoll."""

    __tablename__ = "checklistenergebnis"
    __table_args__ = (
        CheckConstraint("(wartung_id IS NULL) <> (flugprotokoll_id IS NULL)", name="genau_ein_bezug"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    checklistenpunkt_id: Mapped[int] = mapped_column(ForeignKey("checklistenpunkt.id", ondelete="RESTRICT"))
    wartung_id: Mapped[int | None] = mapped_column(ForeignKey("wartung.id", ondelete="CASCADE"), index=True)
    flugprotokoll_id: Mapped[int | None] = mapped_column(
        ForeignKey("flugprotokoll.id", ondelete="CASCADE"), index=True
    )
    erfuellt: Mapped[bool]
    bemerkung: Mapped[str | None] = mapped_column(String(300))

    wartung: Mapped[Wartung | None] = relationship(back_populates="ergebnisse")
    flugprotokoll: Mapped[Flugprotokoll | None] = relationship(back_populates="ergebnisse")
