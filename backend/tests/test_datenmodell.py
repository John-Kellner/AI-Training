"""T-004: Migrationen, Seed-Daten, Constraints und Audit-Anknüpfungspunkt."""
from datetime import UTC, date, datetime
from decimal import Decimal

import pytest
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
from sqlalchemy import func, inspect, select, text
from sqlalchemy.exc import IntegrityError

from app.db.audit import audit_sink_setzen
from app.db.base import Base
from app.models import Akku, Drohne, DrohnenProfil, Pilot, Wartung, Wartungsintervall
from app.models.typen import Bauart, WartungsObjekt
from app.seed import einspielen, laden

ENTITAETEN = {
    "drohnenprofil", "wartungsintervall", "profil_qualifikation", "drohne", "akku", "pilot",
    "qualifikationsart", "pilot_qualifikation", "einsatz", "route", "routenpunkt", "wartung",
    "checkliste", "checklistenpunkt", "checklistenergebnis", "flugprotokoll",
}


def test_migration_runter_und_wieder_hoch(engine, alembic_cfg):
    command.downgrade(alembic_cfg, "base")
    assert set(inspect(engine).get_table_names()) <= {"alembic_version"}
    command.upgrade(alembic_cfg, "head")
    assert ENTITAETEN <= set(inspect(engine).get_table_names())


def test_migration_entspricht_den_modellen(engine):
    with engine.connect() as verbindung:
        diff = compare_metadata(MigrationContext.configure(verbindung), Base.metadata)
    assert diff == []


def test_kein_pgvector(engine):
    with engine.connect() as verbindung:
        assert verbindung.scalar(text("select count(*) from pg_extension where extname = 'vector'")) == 0


def test_seed_testdaten(session):
    daten = laden()
    neu = einspielen(session, daten)
    session.flush()
    assert neu["drohnenprofil"] == len(daten["drohnenprofile"])
    assert neu["drohne"] == sum(p["anzahl_drohnen"] for p in daten["drohnenprofile"])
    assert neu["akku"] == sum(p["anzahl_drohnen"] * p["akkus_je_drohne"] for p in daten["drohnenprofile"])
    # alles als Testwert gekennzeichnet
    for modell in (DrohnenProfil, Drohne, Akku, Pilot, Wartungsintervall):
        assert session.scalar(select(func.count()).where(modell.ist_testwert.is_(False))) == 0
    # Grenzwerte stehen im Profil
    mcs = session.scalar(select(DrohnenProfil).filter_by(bezeichnung="TEST-MC-S"))
    assert (mcs.wind_max_kmh, mcs.boeen_max_kmh, mcs.sicht_min_km) == (Decimal("30.0"), Decimal("38.0"), Decimal("1.00"))
    assert len(mcs.wartungsintervalle) == 3
    # idempotent
    assert sum(einspielen(session, daten).values()) == 0


def _profil(**abweichung):
    werte = dict(
        bezeichnung="X", bauart=Bauart.MULTICOPTER, wind_max_kmh=Decimal(10), boeen_max_kmh=Decimal(12),
        niederschlag_max_mm_h=Decimal(0), temperatur_min_c=Decimal(-5), temperatur_max_c=Decimal(30),
        sicht_min_km=Decimal(1),
    )
    werte.update(abweichung)
    return DrohnenProfil(**werte)


def test_grenzwerte_werden_geprueft(session):
    session.add(_profil(temperatur_min_c=Decimal(40), temperatur_max_c=Decimal(10)))
    with pytest.raises(IntegrityError):
        session.flush()


def test_wartung_braucht_genau_ein_objekt(session):
    profil = _profil()
    drohne = Drohne(kennung="X-01", profil=profil)
    akku = Akku(kennung="X-01-A1", drohne=drohne)
    session.add_all([profil, drohne, akku])
    session.flush()
    session.add(Wartung(objekt=WartungsObjekt.DROHNE, drohne_id=drohne.id, akku_id=akku.id,
                        durchgefuehrt_am=datetime(2026, 12, 1, tzinfo=UTC), durchgefuehrt_von="test"))
    with pytest.raises(IntegrityError):
        session.flush()


class _Sammler:
    def __init__(self):
        self.aenderungen = []

    def schreiben(self, session, aenderungen):
        self.aenderungen.extend(aenderungen)


def test_schreibzugriffe_laufen_durch_audit_hook(session):
    sammler = _Sammler()
    alt = audit_sink_setzen(sammler)
    try:
        profil = _profil(bezeichnung="AUDIT")
        session.add(profil)
        session.flush()
        profil.wind_max_kmh = Decimal(11)
        session.flush()
        session.delete(profil)
        session.flush()
    finally:
        audit_sink_setzen(alt)

    aktionen = [(a.tabelle, a.aktion) for a in sammler.aenderungen]
    assert aktionen == [("drohnenprofil", "anlegen"), ("drohnenprofil", "aendern"), ("drohnenprofil", "loeschen")]
    anlegen, aendern, _ = sammler.aenderungen
    assert anlegen.primaerschluessel == (profil.id,)
    assert aendern.alt == {"wind_max_kmh": Decimal(10)} and aendern.neu == {"wind_max_kmh": Decimal(11)}


def test_seed_datum_berechnung():
    from app.seed import _plus_monate

    assert _plus_monate(date(2026, 1, 31), 1) == date(2026, 2, 28)
    assert _plus_monate(date(2025, 3, 1), 60) == date(2030, 3, 1)
