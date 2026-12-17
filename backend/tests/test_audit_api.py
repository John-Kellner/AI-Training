"""T-003c: lesende REST-API für das Audit-Log.

Erwartungen laut Testorakel (vom Nutzer bestätigt, 2026-12-17): Seite mit items, gesamt, limit, offset,
neueste zuerst, Standard limit=50 (höchstens 200), Filter wirken per UND, ungültige Werte -> 422,
nur lesend (andere Methoden -> 405).
"""
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import insert

from app.db.session import db_session
from app.main import app
from app.models import AuditEintrag


def _t(tag: int, stunde: int = 12) -> datetime:
    return datetime(2026, 12, tag, stunde, 0, tzinfo=UTC)


@pytest.fixture()
def client(session):
    app.dependency_overrides[db_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.pop(db_session, None)


@pytest.fixture()
def daten(session):
    """Vier Einträge mit festen Zeitpunkten (älteste zuerst eingefügt)."""
    zeilen = [
        dict(zeitpunkt=_t(1), akteur="a.meier", tabelle="drohne", aktion="anlegen", neu={"k": 1}),
        dict(zeitpunkt=_t(2), akteur="b.mueller", tabelle="drohne", aktion="aendern", alt={"k": 1}, neu={"k": 2}),
        dict(zeitpunkt=_t(3), akteur="a.meier", tabelle="pilot", aktion="anlegen", neu={"k": 3}),
        dict(zeitpunkt=_t(4), akteur="b.mueller", tabelle="drohne", aktion="loeschen", alt={"k": 2}),
    ]
    zeilen = [{"alt": None, "neu": None, **z} for z in zeilen]
    session.execute(insert(AuditEintrag.__table__), zeilen)
    session.flush()


def _ids_tage(antwort) -> list[int]:
    return [datetime.fromisoformat(i["zeitpunkt"]).day for i in antwort.json()["items"]]


def test_liste_neueste_zuerst_mit_seitenangaben(client, daten):
    r = client.get("/api/audit")
    assert r.status_code == 200
    k = r.json()
    assert (k["gesamt"], k["limit"], k["offset"]) == (4, 50, 0)
    assert _ids_tage(r) == [4, 3, 2, 1]
    assert set(k["items"][0]) == {"id", "zeitpunkt", "akteur", "tabelle", "aktion", "schluessel", "alt", "neu"}


def test_seitenaufteilung(client, daten):
    r = client.get("/api/audit", params={"limit": 2, "offset": 1})
    assert _ids_tage(r) == [3, 2]
    assert r.json()["gesamt"] == 4


@pytest.mark.parametrize(
    ("filter_", "erwartet"),
    [
        ({"tabelle": "pilot"}, [3]),
        ({"aktion": "anlegen"}, [3, 1]),
        ({"akteur": "b.mueller"}, [4, 2]),
        ({"tabelle": "drohne", "akteur": "b.mueller", "aktion": "aendern"}, [2]),
        ({"von": "2026-12-02T00:00:00Z", "bis": "2026-12-03T23:59:59Z"}, [3, 2]),
        ({"von": "2026-12-04T12:00:00Z"}, [4]),  # Grenzen sind einschließlich
        ({"tabelle": "gibt_es_nicht"}, []),
    ],
)
def test_filter(client, daten, filter_, erwartet):
    r = client.get("/api/audit", params=filter_)
    assert r.status_code == 200
    assert _ids_tage(r) == erwartet
    assert r.json()["gesamt"] == len(erwartet)


@pytest.mark.parametrize(
    "params",
    [
        {"aktion": "zerstoeren"},
        {"von": "gestern"},
        {"von": "0.5"},  # vom Spec-Test gefunden: Zahl wurde als Zeitstempel akzeptiert
        {"bis": "2026-12-02"},  # nur Datum ohne Uhrzeit ist kein date-time
        {"bis": "2026-13-45"},
        {"limit": 0},
        {"limit": 201},
        {"offset": -1},
        {"offset": 9223372036854775808},  # vom Spec-Test gefunden: bigint-Überlauf lieferte 500
        {"limit": "viele"},
    ],
)
def test_ungueltige_werte_liefern_422(client, params):
    assert client.get("/api/audit", params=params).status_code == 422


@pytest.mark.parametrize("methode", ["post", "put", "patch", "delete"])
def test_nur_lesend(client, methode):
    assert getattr(client, methode)("/api/audit").status_code == 405


def test_leeres_log_ist_kein_fehler(client):
    r = client.get("/api/audit")
    assert r.status_code == 200
    assert r.json()["items"] == [] and r.json()["gesamt"] == 0
