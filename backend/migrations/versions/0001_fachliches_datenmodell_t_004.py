"""T-004: fachliches Datenmodell (Drohne, Profil mit Grenzwerten, Akku, Pilot, Qualifikation,
Einsatz, Route, Wartung, Checkliste, Flugprotokoll). Ohne pgvector (erst Phase 2).

Revision ID: 0001
Revises: -
Create Date: 2026-12-17 13:18:12.146018
"""
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = '0001'
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table('drohnenprofil',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('bezeichnung', sa.String(length=80), nullable=False),
    sa.Column('bauart', sa.Enum('multicopter', 'starrfluegler', 'vtol', name='bauart', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('wechselakkus', sa.Boolean(), nullable=False),
    sa.Column('akkus_je_drohne', sa.Integer(), nullable=True),
    sa.Column('wind_max_kmh', sa.Numeric(precision=5, scale=1), nullable=False),
    sa.Column('boeen_max_kmh', sa.Numeric(precision=5, scale=1), nullable=False),
    sa.Column('niederschlag_max_mm_h', sa.Numeric(precision=5, scale=2), nullable=False),
    sa.Column('temperatur_min_c', sa.Numeric(precision=4, scale=1), nullable=False),
    sa.Column('temperatur_max_c', sa.Numeric(precision=4, scale=1), nullable=False),
    sa.Column('sicht_min_km', sa.Numeric(precision=5, scale=2), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('boeen_max_kmh >= wind_max_kmh', name=op.f('ck_drohnenprofil_boeen_ge_wind')),
    sa.CheckConstraint('temperatur_min_c < temperatur_max_c', name=op.f('ck_drohnenprofil_temperaturbereich')),
    sa.CheckConstraint('wind_max_kmh > 0 AND sicht_min_km >= 0 AND niederschlag_max_mm_h >= 0', name=op.f('ck_drohnenprofil_grenzwerte_positiv')),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_drohnenprofil')),
    sa.UniqueConstraint('bezeichnung', name=op.f('uq_drohnenprofil_bezeichnung'))
    )
    op.create_table('pilot',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('benutzername', sa.String(length=120), nullable=False),
    sa.Column('anzeigename', sa.String(length=120), nullable=False),
    sa.Column('aktiv', sa.Boolean(), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_pilot')),
    sa.UniqueConstraint('benutzername', name=op.f('uq_pilot_benutzername'))
    )
    op.create_table('qualifikationsart',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('bezeichnung', sa.String(length=120), nullable=False),
    sa.Column('gueltigkeit_monate', sa.Integer(), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_qualifikationsart')),
    sa.UniqueConstraint('bezeichnung', name=op.f('uq_qualifikationsart_bezeichnung'))
    )
    op.create_table('route',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(length=120), nullable=False),
    sa.Column('quelle', sa.Enum('manuell', 'csv', name='routenquelle', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('quelldatei', sa.String(length=255), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_route'))
    )
    op.create_table('checkliste',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(length=120), nullable=False),
    sa.Column('version', sa.Integer(), nullable=False),
    sa.Column('typ', sa.Enum('preflight', 'wartung', name='checklistentyp', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('profil_id', sa.Integer(), nullable=True),
    sa.Column('aktiv', sa.Boolean(), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['profil_id'], ['drohnenprofil.id'], name=op.f('fk_checkliste_profil_id_drohnenprofil'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_checkliste')),
    sa.UniqueConstraint('name', 'version', name='uq_checkliste_name_version')
    )
    op.create_table('drohne',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('kennung', sa.String(length=40), nullable=False),
    sa.Column('seriennummer', sa.String(length=80), nullable=True),
    sa.Column('profil_id', sa.Integer(), nullable=False),
    sa.Column('status', sa.Enum('einsatzbereit', 'gesperrt', 'ausser_dienst', name='drohnenstatus', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('in_betrieb_seit', sa.Date(), nullable=True),
    sa.Column('betriebsstunden', sa.Numeric(precision=8, scale=2), nullable=False),
    sa.Column('flugzyklen', sa.Integer(), nullable=False),
    sa.Column('propeller_stunden', sa.Numeric(precision=8, scale=2), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('betriebsstunden >= 0 AND flugzyklen >= 0', name=op.f('ck_drohne_zaehler_positiv')),
    sa.ForeignKeyConstraint(['profil_id'], ['drohnenprofil.id'], name=op.f('fk_drohne_profil_id_drohnenprofil'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_drohne')),
    sa.UniqueConstraint('kennung', name=op.f('uq_drohne_kennung'))
    )
    op.create_index(op.f('ix_drohne_profil_id'), 'drohne', ['profil_id'], unique=False)
    op.create_table('pilot_qualifikation',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('pilot_id', sa.Integer(), nullable=False),
    sa.Column('qualifikationsart_id', sa.Integer(), nullable=False),
    sa.Column('profil_id', sa.Integer(), nullable=True),
    sa.Column('erworben_am', sa.Date(), nullable=False),
    sa.Column('gueltig_bis', sa.Date(), nullable=True),
    sa.Column('nachweis', sa.String(length=200), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('gueltig_bis IS NULL OR gueltig_bis >= erworben_am', name=op.f('ck_pilot_qualifikation_gueltigkeit')),
    sa.ForeignKeyConstraint(['pilot_id'], ['pilot.id'], name=op.f('fk_pilot_qualifikation_pilot_id_pilot'), ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['profil_id'], ['drohnenprofil.id'], name=op.f('fk_pilot_qualifikation_profil_id_drohnenprofil'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['qualifikationsart_id'], ['qualifikationsart.id'], name=op.f('fk_pilot_qualifikation_qualifikationsart_id_qualifikationsart'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_pilot_qualifikation'))
    )
    op.create_index(op.f('ix_pilot_qualifikation_pilot_id'), 'pilot_qualifikation', ['pilot_id'], unique=False)
    op.create_table('profil_qualifikation',
    sa.Column('profil_id', sa.Integer(), nullable=False),
    sa.Column('qualifikationsart_id', sa.Integer(), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.ForeignKeyConstraint(['profil_id'], ['drohnenprofil.id'], name=op.f('fk_profil_qualifikation_profil_id_drohnenprofil'), ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['qualifikationsart_id'], ['qualifikationsart.id'], name=op.f('fk_profil_qualifikation_qualifikationsart_id_qualifikationsart'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('profil_id', 'qualifikationsart_id', name=op.f('pk_profil_qualifikation'))
    )
    op.create_table('routenpunkt',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('route_id', sa.Integer(), nullable=False),
    sa.Column('reihenfolge', sa.Integer(), nullable=False),
    sa.Column('breite', sa.Numeric(precision=9, scale=6), nullable=False),
    sa.Column('laenge', sa.Numeric(precision=9, scale=6), nullable=False),
    sa.Column('hoehe_m', sa.Numeric(precision=6, scale=1), nullable=True),
    sa.CheckConstraint('breite BETWEEN -90 AND 90 AND laenge BETWEEN -180 AND 180', name=op.f('ck_routenpunkt_koordinaten')),
    sa.ForeignKeyConstraint(['route_id'], ['route.id'], name=op.f('fk_routenpunkt_route_id_route'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_routenpunkt')),
    sa.UniqueConstraint('route_id', 'reihenfolge', name='uq_routenpunkt_route_reihenfolge')
    )
    op.create_table('wartungsintervall',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('profil_id', sa.Integer(), nullable=False),
    sa.Column('objekt', sa.Enum('drohne', 'propeller', 'akku', name='wartungsobjekt', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('flugstunden', sa.Numeric(precision=7, scale=1), nullable=True),
    sa.Column('zyklen', sa.Integer(), nullable=True),
    sa.Column('monate', sa.Integer(), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('flugstunden IS NOT NULL OR zyklen IS NOT NULL OR monate IS NOT NULL', name=op.f('ck_wartungsintervall_mindestens_ein_kriterium')),
    sa.ForeignKeyConstraint(['profil_id'], ['drohnenprofil.id'], name=op.f('fk_wartungsintervall_profil_id_drohnenprofil'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_wartungsintervall')),
    sa.UniqueConstraint('profil_id', 'objekt', name='uq_wartungsintervall_profil_objekt')
    )
    op.create_table('akku',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('kennung', sa.String(length=40), nullable=False),
    sa.Column('drohne_id', sa.Integer(), nullable=True),
    sa.Column('in_betrieb_seit', sa.Date(), nullable=True),
    sa.Column('ladezyklen', sa.Integer(), nullable=False),
    sa.Column('ausgemustert', sa.Boolean(), nullable=False),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('ladezyklen >= 0', name=op.f('ck_akku_ladezyklen_positiv')),
    sa.ForeignKeyConstraint(['drohne_id'], ['drohne.id'], name=op.f('fk_akku_drohne_id_drohne'), ondelete='SET NULL'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_akku')),
    sa.UniqueConstraint('kennung', name=op.f('uq_akku_kennung'))
    )
    op.create_index(op.f('ix_akku_drohne_id'), 'akku', ['drohne_id'], unique=False)
    op.create_table('checklistenpunkt',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('checkliste_id', sa.Integer(), nullable=False),
    sa.Column('reihenfolge', sa.Integer(), nullable=False),
    sa.Column('text', sa.String(length=300), nullable=False),
    sa.Column('pflicht', sa.Boolean(), nullable=False),
    sa.ForeignKeyConstraint(['checkliste_id'], ['checkliste.id'], name=op.f('fk_checklistenpunkt_checkliste_id_checkliste'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_checklistenpunkt')),
    sa.UniqueConstraint('checkliste_id', 'reihenfolge', name='uq_checklistenpunkt_liste_reihenfolge')
    )
    op.create_table('einsatz',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('titel', sa.String(length=200), nullable=False),
    sa.Column('ort', sa.String(length=200), nullable=False),
    sa.Column('ort_breite', sa.Numeric(precision=9, scale=6), nullable=True),
    sa.Column('ort_laenge', sa.Numeric(precision=9, scale=6), nullable=True),
    sa.Column('beginn', sa.DateTime(timezone=True), nullable=False),
    sa.Column('ende', sa.DateTime(timezone=True), nullable=False),
    sa.Column('status', sa.Enum('geplant', 'freigegeben', 'durchgefuehrt', 'abgebrochen', name='einsatzstatus', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('pilot_id', sa.Integer(), nullable=True),
    sa.Column('drohne_id', sa.Integer(), nullable=True),
    sa.Column('route_id', sa.Integer(), nullable=True),
    sa.Column('bemerkung', sa.Text(), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('ende > beginn', name=op.f('ck_einsatz_zeitraum')),
    sa.ForeignKeyConstraint(['drohne_id'], ['drohne.id'], name=op.f('fk_einsatz_drohne_id_drohne'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['pilot_id'], ['pilot.id'], name=op.f('fk_einsatz_pilot_id_pilot'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['route_id'], ['route.id'], name=op.f('fk_einsatz_route_id_route'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_einsatz'))
    )
    op.create_index(op.f('ix_einsatz_drohne_id'), 'einsatz', ['drohne_id'], unique=False)
    op.create_index(op.f('ix_einsatz_pilot_id'), 'einsatz', ['pilot_id'], unique=False)
    op.create_table('flugprotokoll',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('einsatz_id', sa.Integer(), nullable=True),
    sa.Column('pilot_id', sa.Integer(), nullable=False),
    sa.Column('drohne_id', sa.Integer(), nullable=False),
    sa.Column('akku_id', sa.Integer(), nullable=True),
    sa.Column('route_id', sa.Integer(), nullable=True),
    sa.Column('start', sa.DateTime(timezone=True), nullable=False),
    sa.Column('landung', sa.DateTime(timezone=True), nullable=True),
    sa.Column('ort', sa.String(length=200), nullable=False),
    sa.Column('wetter', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('status', sa.Enum('entwurf', 'bestaetigt', name='protokollstatus', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('bestaetigt_am', sa.DateTime(timezone=True), nullable=True),
    sa.Column('nachtrag_zu_id', sa.Integer(), nullable=True),
    sa.Column('bemerkung', sa.Text(), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint("(status = 'bestaetigt') = (bestaetigt_am IS NOT NULL)", name=op.f('ck_flugprotokoll_bestaetigung')),
    sa.CheckConstraint('landung IS NULL OR landung > start', name=op.f('ck_flugprotokoll_zeitraum')),
    sa.ForeignKeyConstraint(['akku_id'], ['akku.id'], name=op.f('fk_flugprotokoll_akku_id_akku'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['drohne_id'], ['drohne.id'], name=op.f('fk_flugprotokoll_drohne_id_drohne'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['einsatz_id'], ['einsatz.id'], name=op.f('fk_flugprotokoll_einsatz_id_einsatz'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['nachtrag_zu_id'], ['flugprotokoll.id'], name=op.f('fk_flugprotokoll_nachtrag_zu_id_flugprotokoll'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['pilot_id'], ['pilot.id'], name=op.f('fk_flugprotokoll_pilot_id_pilot'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['route_id'], ['route.id'], name=op.f('fk_flugprotokoll_route_id_route'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_flugprotokoll'))
    )
    op.create_index(op.f('ix_flugprotokoll_drohne_id'), 'flugprotokoll', ['drohne_id'], unique=False)
    op.create_index(op.f('ix_flugprotokoll_einsatz_id'), 'flugprotokoll', ['einsatz_id'], unique=False)
    op.create_index(op.f('ix_flugprotokoll_pilot_id'), 'flugprotokoll', ['pilot_id'], unique=False)
    op.create_index(op.f('ix_flugprotokoll_start'), 'flugprotokoll', ['start'], unique=False)
    op.create_table('wartung',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('objekt', sa.Enum('drohne', 'propeller', 'akku', name='wartungsobjekt', native_enum=False, create_constraint=True, length=30), nullable=False),
    sa.Column('drohne_id', sa.Integer(), nullable=True),
    sa.Column('akku_id', sa.Integer(), nullable=True),
    sa.Column('durchgefuehrt_am', sa.DateTime(timezone=True), nullable=False),
    sa.Column('durchgefuehrt_von', sa.String(length=120), nullable=False),
    sa.Column('betriebsstunden_stand', sa.Numeric(precision=8, scale=2), nullable=True),
    sa.Column('zyklen_stand', sa.Integer(), nullable=True),
    sa.Column('checkliste_id', sa.Integer(), nullable=True),
    sa.Column('bemerkung', sa.Text(), nullable=True),
    sa.Column('ist_testwert', sa.Boolean(), server_default='false', nullable=False),
    sa.Column('erstellt_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('geaendert_am', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.CheckConstraint('(drohne_id IS NULL) <> (akku_id IS NULL)', name=op.f('ck_wartung_genau_ein_objekt')),
    sa.ForeignKeyConstraint(['akku_id'], ['akku.id'], name=op.f('fk_wartung_akku_id_akku'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['checkliste_id'], ['checkliste.id'], name=op.f('fk_wartung_checkliste_id_checkliste'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['drohne_id'], ['drohne.id'], name=op.f('fk_wartung_drohne_id_drohne'), ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_wartung'))
    )
    op.create_index(op.f('ix_wartung_akku_id'), 'wartung', ['akku_id'], unique=False)
    op.create_index(op.f('ix_wartung_drohne_id'), 'wartung', ['drohne_id'], unique=False)
    op.create_table('checklistenergebnis',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('checklistenpunkt_id', sa.Integer(), nullable=False),
    sa.Column('wartung_id', sa.Integer(), nullable=True),
    sa.Column('flugprotokoll_id', sa.Integer(), nullable=True),
    sa.Column('erfuellt', sa.Boolean(), nullable=False),
    sa.Column('bemerkung', sa.String(length=300), nullable=True),
    sa.CheckConstraint('(wartung_id IS NULL) <> (flugprotokoll_id IS NULL)', name=op.f('ck_checklistenergebnis_genau_ein_bezug')),
    sa.ForeignKeyConstraint(['checklistenpunkt_id'], ['checklistenpunkt.id'], name=op.f('fk_checklistenergebnis_checklistenpunkt_id_checklistenpunkt'), ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['flugprotokoll_id'], ['flugprotokoll.id'], name=op.f('fk_checklistenergebnis_flugprotokoll_id_flugprotokoll'), ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['wartung_id'], ['wartung.id'], name=op.f('fk_checklistenergebnis_wartung_id_wartung'), ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_checklistenergebnis'))
    )
    op.create_index(op.f('ix_checklistenergebnis_flugprotokoll_id'), 'checklistenergebnis', ['flugprotokoll_id'], unique=False)
    op.create_index(op.f('ix_checklistenergebnis_wartung_id'), 'checklistenergebnis', ['wartung_id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_checklistenergebnis_wartung_id'), table_name='checklistenergebnis')
    op.drop_index(op.f('ix_checklistenergebnis_flugprotokoll_id'), table_name='checklistenergebnis')
    op.drop_table('checklistenergebnis')
    op.drop_index(op.f('ix_wartung_drohne_id'), table_name='wartung')
    op.drop_index(op.f('ix_wartung_akku_id'), table_name='wartung')
    op.drop_table('wartung')
    op.drop_index(op.f('ix_flugprotokoll_start'), table_name='flugprotokoll')
    op.drop_index(op.f('ix_flugprotokoll_pilot_id'), table_name='flugprotokoll')
    op.drop_index(op.f('ix_flugprotokoll_einsatz_id'), table_name='flugprotokoll')
    op.drop_index(op.f('ix_flugprotokoll_drohne_id'), table_name='flugprotokoll')
    op.drop_table('flugprotokoll')
    op.drop_index(op.f('ix_einsatz_pilot_id'), table_name='einsatz')
    op.drop_index(op.f('ix_einsatz_drohne_id'), table_name='einsatz')
    op.drop_table('einsatz')
    op.drop_table('checklistenpunkt')
    op.drop_index(op.f('ix_akku_drohne_id'), table_name='akku')
    op.drop_table('akku')
    op.drop_table('wartungsintervall')
    op.drop_table('routenpunkt')
    op.drop_table('profil_qualifikation')
    op.drop_index(op.f('ix_pilot_qualifikation_pilot_id'), table_name='pilot_qualifikation')
    op.drop_table('pilot_qualifikation')
    op.drop_index(op.f('ix_drohne_profil_id'), table_name='drohne')
    op.drop_table('drohne')
    op.drop_table('checkliste')
    op.drop_table('route')
    op.drop_table('qualifikationsart')
    op.drop_table('pilot')
    op.drop_table('drohnenprofil')
