"""Engine und Session. Die Verbindung kommt ausschließlich aus der Umgebung (DATABASE_URL)."""
import os
from collections.abc import Iterator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.db.audit import audit_aktivieren


def database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError(
            "DATABASE_URL ist nicht gesetzt, z. B. "
            "postgresql+psycopg://<user>:<passwort>@localhost:5432/<db>"
        )
    return url


def engine_erstellen(url: str | None = None) -> Engine:
    return create_engine(url or database_url(), pool_pre_ping=True)


_engine: Engine | None = None


def db_session() -> Iterator[Session]:
    """FastAPI-Abhängigkeit: eine Session je Anfrage (Engine wird beim ersten Zugriff erzeugt).
    Tests ersetzen sie über ``app.dependency_overrides``."""
    global _engine
    if _engine is None:
        _engine = engine_erstellen()
    with session_factory(_engine)() as s:
        yield s


def session_factory(engine: Engine) -> sessionmaker[Session]:
    """Session-Factory, deren Schreibzugriffe durch den Audit-Anknüpfungspunkt laufen."""
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    audit_aktivieren(factory)
    return factory
