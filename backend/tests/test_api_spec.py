"""T-003c: Qualitätstest gegen die Spec (Vertrag).

1. Die versionierte Spec ``docs/api/openapi.json`` entspricht der Spec der App.
2. Das Audit-Log ist in der Spec nur lesbar (kein POST, PUT, PATCH, DELETE).
3. Schemathesis erzeugt aus der Spec Eingaben (auch ungültige) und prüft: Statuscode und Antwort passen
   zur Spec, kein 500er, keine Schemaverletzung.
"""
import json

import pytest
import schemathesis
from hypothesis import HealthCheck, settings
from sqlalchemy import insert

from app.db.session import db_session
from app.main import app
from app.models import AuditEintrag
from app.openapi_export import SPEC_DATEI, spec_text


def test_spec_datei_ist_aktuell():
    assert SPEC_DATEI.exists(), "docs/api/openapi.json fehlt: python -m app.openapi_export"
    assert json.loads(SPEC_DATEI.read_text(encoding="utf-8")) == json.loads(spec_text()), (
        "Spec veraltet: python -m app.openapi_export ausführen und mit einchecken"
    )


def test_audit_ist_in_der_spec_nur_lesbar():
    methoden = set(app.openapi()["paths"]["/api/audit"])
    assert methoden == {"get"}


@pytest.fixture()
def audit_mit_daten(session):
    """Echte Datenbank mit ein paar Einträgen in einer Transaktion, die am Ende zurückgerollt wird
    (das Log ist append-only, Testdaten dürfen dort nicht bleiben)."""
    session.execute(insert(AuditEintrag.__table__), [
        {"akteur": "a.meier", "tabelle": "drohne", "aktion": "anlegen", "schluessel": [1], "alt": None, "neu": {"k": 1}},
        {"akteur": "b.mueller", "tabelle": "pilot", "aktion": "aendern", "schluessel": [2], "alt": {"k": 1}, "neu": {"k": 2}},
    ])
    session.flush()
    app.dependency_overrides[db_session] = lambda: session
    yield
    app.dependency_overrides.pop(db_session, None)


schema = schemathesis.openapi.from_asgi("/openapi.json", app)


@schema.include(path_regex=r"^/api/audit$").parametrize()
@settings(max_examples=100, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
def test_audit_entspricht_der_spec(case, audit_mit_daten):
    case.call_and_validate()
