"""T-003a: Audit-Tabelle, append-only per Trigger (UPDATE, DELETE und TRUNCATE werden abgewiesen).

Hinweis: Ein Datenbank-Superuser kann Trigger deaktivieren. Für den Betrieb gehört deshalb zusätzlich
ein eigenes Anwendungskonto ohne Besitzerrechte dazu (siehe Review-Hinweise in T-003).

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-17
"""
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0002"
down_revision: str | Sequence[str] | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "audit_eintrag",
        sa.Column("id", sa.BigInteger(), sa.Identity(always=False), nullable=False),
        sa.Column("zeitpunkt", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("akteur", sa.String(length=100), nullable=False),
        sa.Column("tabelle", sa.String(length=80), nullable=False),
        sa.Column("aktion", sa.String(length=20), nullable=False),
        sa.Column("schluessel", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("alt", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("neu", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.CheckConstraint("aktion in ('anlegen', 'aendern', 'loeschen')", name=op.f("ck_audit_eintrag_aktion_gueltig")),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_audit_eintrag")),
    )
    op.create_index("ix_audit_eintrag_zeitpunkt", "audit_eintrag", ["zeitpunkt"])
    op.create_index("ix_audit_eintrag_tabelle", "audit_eintrag", ["tabelle"])
    op.create_index("ix_audit_eintrag_akteur", "audit_eintrag", ["akteur"])
    op.execute(
        """
        create function audit_eintrag_append_only() returns trigger language plpgsql as $$
        begin
            raise exception 'audit_eintrag ist append-only: % nicht erlaubt', tg_op
                using errcode = 'restrict_violation';
        end;
        $$
        """
    )
    op.execute(
        "create trigger audit_eintrag_zeile before update or delete on audit_eintrag "
        "for each row execute function audit_eintrag_append_only()"
    )
    op.execute(
        "create trigger audit_eintrag_truncate before truncate on audit_eintrag "
        "for each statement execute function audit_eintrag_append_only()"
    )


def downgrade() -> None:
    # Trigger zuerst entfernen: Die Tabelle selbst darf nur über die Migration gelöscht werden.
    op.execute("drop trigger audit_eintrag_truncate on audit_eintrag")
    op.execute("drop trigger audit_eintrag_zeile on audit_eintrag")
    op.drop_table("audit_eintrag")
    op.execute("drop function audit_eintrag_append_only()")
