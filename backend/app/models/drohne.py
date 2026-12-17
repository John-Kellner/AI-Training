"""Drohnenprofil (Typ) mit Grenzwerten und Wartungsintervallen, Drohne, Akku."""
from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Testwert, Zeitstempel
from app.models.typen import Bauart, DrohnenStatus, WartungsObjekt, text_enum


class DrohnenProfil(Testwert, Zeitstempel, Base):
    """Drohnentyp. Die Grenzwerte für den Flugbarkeits-Check (US-2) stehen hier, nicht im Code."""

    __tablename__ = "drohnenprofil"
    __table_args__ = (
        CheckConstraint("temperatur_min_c < temperatur_max_c", name="temperaturbereich"),
        CheckConstraint("boeen_max_kmh >= wind_max_kmh", name="boeen_ge_wind"),
        CheckConstraint(
            "wind_max_kmh > 0 AND sicht_min_km >= 0 AND niederschlag_max_mm_h >= 0",
            name="grenzwerte_positiv",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    bezeichnung: Mapped[str] = mapped_column(String(80), unique=True)
    bauart: Mapped[Bauart] = mapped_column(text_enum(Bauart, "bauart"))
    wechselakkus: Mapped[bool] = mapped_column(default=True)
    akkus_je_drohne: Mapped[int | None]
    # Grenzwerte (E-016: Seed enthält nur fiktive Testwerte)
    wind_max_kmh: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    boeen_max_kmh: Mapped[Decimal] = mapped_column(Numeric(5, 1))
    niederschlag_max_mm_h: Mapped[Decimal] = mapped_column(Numeric(5, 2))  # 0 = kein Niederschlag
    temperatur_min_c: Mapped[Decimal] = mapped_column(Numeric(4, 1))
    temperatur_max_c: Mapped[Decimal] = mapped_column(Numeric(4, 1))
    sicht_min_km: Mapped[Decimal] = mapped_column(Numeric(5, 2))

    drohnen: Mapped[list[Drohne]] = relationship(back_populates="profil")
    wartungsintervalle: Mapped[list[Wartungsintervall]] = relationship(
        back_populates="profil", cascade="all, delete-orphan"
    )
    qualifikationen: Mapped[list[ProfilQualifikation]] = relationship(
        back_populates="profil", cascade="all, delete-orphan"
    )


class Wartungsintervall(Testwert, Zeitstempel, Base):
    """Intervall je Profil und Objekt. Es gilt, was zuerst eintritt; leere Felder zählen nicht."""

    __tablename__ = "wartungsintervall"
    __table_args__ = (
        UniqueConstraint("profil_id", "objekt", name="uq_wartungsintervall_profil_objekt"),
        CheckConstraint(
            "flugstunden IS NOT NULL OR zyklen IS NOT NULL OR monate IS NOT NULL",
            name="mindestens_ein_kriterium",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    profil_id: Mapped[int] = mapped_column(ForeignKey("drohnenprofil.id", ondelete="CASCADE"))
    objekt: Mapped[WartungsObjekt] = mapped_column(text_enum(WartungsObjekt, "wartungsobjekt"))
    flugstunden: Mapped[Decimal | None] = mapped_column(Numeric(7, 1))
    zyklen: Mapped[int | None]  # Flüge bzw. Ladezyklen beim Akku
    monate: Mapped[int | None]

    profil: Mapped[DrohnenProfil] = relationship(back_populates="wartungsintervalle")


class ProfilQualifikation(Testwert, Base):
    """Welche Qualifikation ein Pilot für diesen Drohnentyp braucht."""

    __tablename__ = "profil_qualifikation"

    profil_id: Mapped[int] = mapped_column(
        ForeignKey("drohnenprofil.id", ondelete="CASCADE"), primary_key=True
    )
    qualifikationsart_id: Mapped[int] = mapped_column(
        ForeignKey("qualifikationsart.id", ondelete="RESTRICT"), primary_key=True
    )

    profil: Mapped[DrohnenProfil] = relationship(back_populates="qualifikationen")
    qualifikationsart: Mapped["Qualifikationsart"] = relationship()  # noqa: F821


class Drohne(Testwert, Zeitstempel, Base):
    __tablename__ = "drohne"
    __table_args__ = (
        CheckConstraint("betriebsstunden >= 0 AND flugzyklen >= 0", name="zaehler_positiv"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    kennung: Mapped[str] = mapped_column(String(40), unique=True)
    seriennummer: Mapped[str | None] = mapped_column(String(80))
    profil_id: Mapped[int] = mapped_column(ForeignKey("drohnenprofil.id", ondelete="RESTRICT"), index=True)
    status: Mapped[DrohnenStatus] = mapped_column(
        text_enum(DrohnenStatus, "drohnenstatus"), default=DrohnenStatus.EINSATZBEREIT
    )
    in_betrieb_seit: Mapped[date | None]
    betriebsstunden: Mapped[Decimal] = mapped_column(Numeric(8, 2), default=Decimal("0"))
    flugzyklen: Mapped[int] = mapped_column(default=0)
    # Propeller werden getrennt gewartet (Wartungsintervall objekt=propeller)
    propeller_stunden: Mapped[Decimal] = mapped_column(Numeric(8, 2), default=Decimal("0"))

    profil: Mapped[DrohnenProfil] = relationship(back_populates="drohnen")
    akkus: Mapped[list[Akku]] = relationship(back_populates="drohne")


class Akku(Testwert, Zeitstempel, Base):
    __tablename__ = "akku"
    __table_args__ = (CheckConstraint("ladezyklen >= 0", name="ladezyklen_positiv"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    kennung: Mapped[str] = mapped_column(String(40), unique=True)
    drohne_id: Mapped[int | None] = mapped_column(ForeignKey("drohne.id", ondelete="SET NULL"), index=True)
    in_betrieb_seit: Mapped[date | None]
    ladezyklen: Mapped[int] = mapped_column(default=0)
    ausgemustert: Mapped[bool] = mapped_column(default=False)

    drohne: Mapped[Drohne | None] = relationship(back_populates="akkus")
