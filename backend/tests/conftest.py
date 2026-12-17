"""Datenbank-Fixtures. DB-Tests laufen nur mit TEST_DATABASE_URL (eigene Datenbank, Name endet auf _test),
weil sie das Schema löschen und neu anlegen. Ohne die Variable werden sie übersprungen."""
import os
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url

BACKEND = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def test_db_url() -> str:
    url = os.environ.get("TEST_DATABASE_URL")
    if not url:
        pytest.skip("TEST_DATABASE_URL nicht gesetzt")
    if not (make_url(url).database or "").endswith("_test"):
        pytest.fail("TEST_DATABASE_URL muss auf eine Datenbank mit Endung _test zeigen")
    return url


@pytest.fixture(scope="session")
def alembic_cfg(test_db_url, monkeypatch_session) -> Config:
    monkeypatch_session.setenv("DATABASE_URL", test_db_url)
    return Config(str(BACKEND / "alembic.ini"))


@pytest.fixture(scope="session")
def monkeypatch_session():
    mp = pytest.MonkeyPatch()
    yield mp
    mp.undo()


@pytest.fixture(scope="session")
def engine(test_db_url, alembic_cfg):
    command.downgrade(alembic_cfg, "base")
    command.upgrade(alembic_cfg, "head")
    eng = create_engine(test_db_url)
    yield eng
    eng.dispose()


@pytest.fixture()
def session(engine):
    """Session mit Audit-Hook in einer Transaktion, die am Ende zurückgerollt wird."""
    from app.db.session import session_factory

    verbindung = engine.connect()
    transaktion = verbindung.begin()
    s = session_factory(engine)(bind=verbindung, join_transaction_mode="create_savepoint")
    yield s
    s.close()
    transaktion.rollback()
    verbindung.close()
