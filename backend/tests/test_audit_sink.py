"""T-003b: Der Sink schreibt Änderungen in derselben Transaktion ins Audit-Log.

Erwartungen laut Testorakel (vom Nutzer bestätigt, 2026-12-17); als Beispieltabelle dient ``drohnenprofil``.
"""
from decimal import Decimal

from sqlalchemy import select

from app.db.audit import als_akteur
from app.models import AuditEintrag, DrohnenProfil
from app.models.typen import Bauart


def _profil(**abweichung):
    werte = dict(
        bezeichnung="AUDIT-T", bauart=Bauart.MULTICOPTER, wind_max_kmh=Decimal(10), boeen_max_kmh=Decimal(12),
        niederschlag_max_mm_h=Decimal(0), temperatur_min_c=Decimal(-5), temperatur_max_c=Decimal(30),
        sicht_min_km=Decimal(1),
    )
    werte.update(abweichung)
    return DrohnenProfil(**werte)


def _eintraege(session):
    return list(session.scalars(select(AuditEintrag).order_by(AuditEintrag.id)))


def test_anlegen_erzeugt_einen_eintrag_mit_system_akteur(session):
    profil = _profil()
    session.add(profil)
    session.commit()
    (e,) = _eintraege(session)
    assert (e.tabelle, e.aktion, e.akteur) == ("drohnenprofil", "anlegen", "system")
    assert e.alt is None
    assert e.schluessel == [profil.id]
    assert e.neu["bezeichnung"] == "AUDIT-T"
    assert e.neu["wind_max_kmh"] == "10"  # Decimal wird als Text gespeichert, ohne Genauigkeitsverlust
    assert e.neu["bauart"] == "multicopter"
    assert e.zeitpunkt is not None


def test_aendern_protokolliert_nur_die_geaenderte_spalte(session):
    profil = _profil()
    session.add(profil)
    session.commit()
    profil.wind_max_kmh = Decimal(11)
    session.commit()
    anlegen, aendern = _eintraege(session)
    assert aendern.aktion == "aendern"
    assert aendern.alt == {"wind_max_kmh": "10"}
    assert aendern.neu == {"wind_max_kmh": "11"}


def test_loeschen_protokolliert_alle_alten_spalten(session):
    profil = _profil()
    session.add(profil)
    session.commit()
    session.delete(profil)
    session.commit()
    *_, loeschen = _eintraege(session)
    assert loeschen.aktion == "loeschen"
    assert loeschen.neu is None
    assert loeschen.alt["bezeichnung"] == "AUDIT-T"


def test_rollback_hinterlaesst_keinen_eintrag(session):
    session.add(_profil())
    session.flush()
    session.rollback()
    assert _eintraege(session) == []


def test_audit_eintraege_werden_nicht_selbst_protokolliert(session):
    session.add(AuditEintrag(akteur="a", tabelle="drohnenprofil", aktion="anlegen"))
    session.commit()
    assert [e.tabelle for e in _eintraege(session)] == ["drohnenprofil"]  # nur der von Hand angelegte


def test_akteur_aus_kontext(session):
    with als_akteur("m.mueller"):
        session.add(_profil())
        session.commit()
    (e,) = _eintraege(session)
    assert e.akteur == "m.mueller"


def test_akteur_faellt_nach_dem_kontext_zurueck(session):
    with als_akteur("m.mueller"):
        pass
    session.add(_profil())
    session.commit()
    (e,) = _eintraege(session)
    assert e.akteur == "system"
