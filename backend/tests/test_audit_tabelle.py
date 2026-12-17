"""T-003a: Audit-Tabelle ist append-only (kein UPDATE, DELETE, TRUNCATE).

Erwartungen laut Testorakel (vom Nutzer bestätigt, 2026-12-17):
INSERT gelingt und setzt zeitpunkt; UPDATE, DELETE und TRUNCATE scheitern; Pflichtfelder fehlen -> Fehler.
Die Tests laufen mit dem Besitzer-Konto der Datenbank: Ein Superuser kann Trigger deaktivieren
(Hinweis für die Review, siehe Ticket T-003).
"""
import pytest
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError, IntegrityError


@pytest.fixture()
def verbindung(engine):
    """Eigene Verbindung mit Rollback, damit die Tests keine Einträge hinterlassen."""
    with engine.connect() as v:
        t = v.begin()
        yield v
        t.rollback()


def _eintrag(v, akteur="tester", tabelle="drohne", aktion="anlegen"):
    return v.execute(
        text(
            "insert into audit_eintrag (akteur, tabelle, aktion, neu) "
            "values (:akteur, :tabelle, :aktion, '{\"a\": 1}'::jsonb) returning id, zeitpunkt"
        ),
        {"akteur": akteur, "tabelle": tabelle, "aktion": aktion},
    ).one()


def test_insert_gelingt_und_setzt_zeitpunkt(verbindung):
    eintrag = _eintrag(verbindung)
    assert eintrag.id is not None
    assert eintrag.zeitpunkt is not None


def test_update_scheitert_und_eintrag_bleibt(verbindung):
    eintrag = _eintrag(verbindung)
    with pytest.raises(DBAPIError, match="append-only"):
        with verbindung.begin_nested():
            verbindung.execute(text("update audit_eintrag set akteur = 'x' where id = :i"), {"i": eintrag.id})
    assert verbindung.scalar(text("select akteur from audit_eintrag where id = :i"), {"i": eintrag.id}) == "tester"


def test_delete_scheitert_und_eintrag_bleibt(verbindung):
    eintrag = _eintrag(verbindung)
    with pytest.raises(DBAPIError, match="append-only"):
        with verbindung.begin_nested():
            verbindung.execute(text("delete from audit_eintrag where id = :i"), {"i": eintrag.id})
    assert verbindung.scalar(text("select count(*) from audit_eintrag where id = :i"), {"i": eintrag.id}) == 1


def test_truncate_scheitert(verbindung):
    _eintrag(verbindung)
    with pytest.raises(DBAPIError, match="append-only"):
        with verbindung.begin_nested():
            verbindung.execute(text("truncate audit_eintrag"))


@pytest.mark.parametrize("fehlt", ["akteur", "tabelle", "aktion"])
def test_pflichtfeld_fehlt(verbindung, fehlt):
    werte = {"akteur": "tester", "tabelle": "drohne", "aktion": "anlegen"}
    werte[fehlt] = None
    with pytest.raises(IntegrityError):
        with verbindung.begin_nested():
            verbindung.execute(
                text("insert into audit_eintrag (akteur, tabelle, aktion) values (:akteur, :tabelle, :aktion)"),
                werte,
            )


def test_ungueltige_aktion_wird_abgelehnt(verbindung):
    with pytest.raises(IntegrityError):
        with verbindung.begin_nested():
            _eintrag(verbindung, aktion="zerstoeren")
