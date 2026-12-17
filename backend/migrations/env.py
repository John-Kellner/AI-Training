"""Alembic-Umgebung. Verbindung aus DATABASE_URL (app.db.session.database_url)."""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

import app.models  # noqa: F401  (registriert alle Tabellen)
from app.db.base import Base
from app.db.session import database_url

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=database_url(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    verbindung = config.attributes.get("connection")
    if verbindung is not None:  # von Tests übergeben
        _ausfuehren(verbindung)
        return
    abschnitt = config.get_section(config.config_ini_section, {})
    abschnitt["sqlalchemy.url"] = database_url()
    engine = engine_from_config(abschnitt, prefix="sqlalchemy.", poolclass=pool.NullPool)
    with engine.connect() as verbindung:
        _ausfuehren(verbindung)


def _ausfuehren(verbindung) -> None:
    context.configure(connection=verbindung, target_metadata=target_metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
