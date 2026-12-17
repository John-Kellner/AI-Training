"""Anknüpfungspunkt für das Audit-Log (T-003).

Jede Session aus ``app.db.session.session_factory`` meldet bei jedem Flush alle Schreibzugriffe
(Anlegen, Ändern, Löschen mit altem und neuem Wert) an den registrierten ``AuditSink``.
Standard-Sink ist seit T-003b der ``TabellenSink``; der ``VerwerfenderSink`` bleibt für Tests. Ersetzbar über
``audit_sink_setzen``. Er schreibt in die nicht änderbare Audit-Tabelle
(in derselben Transaktion, damit Änderung und Protokoll gemeinsam gelingen oder scheitern).
"""
from __future__ import annotations

import json
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any, Literal, Protocol

from sqlalchemy import event, inspect, insert
from sqlalchemy.orm import Session, sessionmaker

Aktion = Literal["anlegen", "aendern", "loeschen"]


@dataclass(frozen=True)
class Aenderung:
    tabelle: str
    aktion: Aktion
    primaerschluessel: tuple[Any, ...] | None
    alt: dict[str, Any] = field(default_factory=dict)
    neu: dict[str, Any] = field(default_factory=dict)


class AuditSink(Protocol):
    def schreiben(self, session: Session, aenderungen: list[Aenderung]) -> None: ...


class VerwerfenderSink:
    """Platzhalter bis T-003: nimmt Änderungen an und verwirft sie."""

    def schreiben(self, session: Session, aenderungen: list[Aenderung]) -> None:
        return None


AKTEUR_SYSTEM = "system"
_akteur: ContextVar[str] = ContextVar("audit_akteur", default=AKTEUR_SYSTEM)


@contextmanager
def als_akteur(kennung: str) -> Iterator[None]:
    """Setzt die AD-Kennung für alle Änderungen im Block. T-002 ruft das pro Anfrage auf."""
    token = _akteur.set(kennung)
    try:
        yield
    finally:
        _akteur.reset(token)


def _json_wert(wert: Any) -> Any:
    """JSON-tauglich machen; Decimal, Datum und Enum als Text, damit nichts an Genauigkeit verliert."""
    if wert is None:
        return None
    return json.loads(json.dumps(wert, default=lambda o: getattr(o, "value", None) or str(o)))


class TabellenSink:
    """Schreibt jede Änderung in ``audit_eintrag``, in derselben Transaktion wie die Änderung selbst."""

    def schreiben(self, session: Session, aenderungen: list[Aenderung]) -> None:
        from app.models.audit import AuditEintrag  # lokal, sonst Import-Schleife über app.db

        tabelle = AuditEintrag.__table__
        zeilen = [
            {
                "akteur": _akteur.get(),
                "tabelle": a.tabelle,
                "aktion": a.aktion,
                "schluessel": _json_wert(list(a.primaerschluessel)) if a.primaerschluessel else None,
                "alt": _json_wert(a.alt) if a.alt else None,
                "neu": _json_wert(a.neu) if a.neu else None,
            }
            for a in aenderungen
            if a.tabelle != tabelle.name  # das Audit-Log protokolliert sich nicht selbst
        ]
        if zeilen:
            # Core-Insert über die Verbindung der Session: kein neuer Flush, keine Endlosschleife
            session.connection().execute(insert(tabelle), zeilen)


_sink: AuditSink = TabellenSink()


def audit_sink_setzen(sink: AuditSink) -> AuditSink:
    """Setzt den Sink und gibt den bisherigen zurück (für Tests und T-003)."""
    global _sink
    alt, _sink = _sink, sink
    return alt


def _spalten(obj: Any) -> dict[str, Any]:
    zustand = inspect(obj)
    # nur geladene Werte lesen, damit im Flush kein Nachladen (SELECT) ausgelöst wird
    return {a.key: zustand.dict[a.key] for a in zustand.mapper.column_attrs if a.key in zustand.dict}


def _pk(obj: Any) -> tuple[Any, ...] | None:
    zustand = inspect(obj)
    werte = tuple(zustand.dict.get(spalte.key) for spalte in zustand.mapper.primary_key)
    return None if all(w is None for w in werte) else werte


def aenderungen_sammeln(session: Session) -> list[Aenderung]:
    ergebnis: list[Aenderung] = []
    for obj in session.new:
        ergebnis.append(Aenderung(obj.__tablename__, "anlegen", _pk(obj), neu=_spalten(obj)))
    for obj in session.dirty:
        if not session.is_modified(obj, include_collections=False):
            continue
        alt: dict[str, Any] = {}
        neu: dict[str, Any] = {}
        zustand = inspect(obj)
        for attr in zustand.mapper.column_attrs:
            hist = zustand.attrs[attr.key].history
            if hist.has_changes():
                alt[attr.key] = hist.deleted[0] if hist.deleted else None
                neu[attr.key] = hist.added[0] if hist.added else None
        if neu:
            ergebnis.append(Aenderung(obj.__tablename__, "aendern", _pk(obj), alt=alt, neu=neu))
    for obj in session.deleted:
        ergebnis.append(Aenderung(obj.__tablename__, "loeschen", _pk(obj), alt=_spalten(obj)))
    return ergebnis


def _nach_flush(session: Session, flush_context: Any) -> None:
    # after_flush: SQL ist ausgeführt (Primärschlüssel bekannt), die Transaktion ist noch offen,
    # session.new/dirty/deleted und die Attribut-Historie zeigen noch den Stand vor dem Flush.
    aenderungen = aenderungen_sammeln(session)
    if aenderungen:
        _sink.schreiben(session, aenderungen)


def audit_aktivieren(factory: sessionmaker[Session]) -> None:
    if not event.contains(factory, "after_flush", _nach_flush):
        event.listen(factory, "after_flush", _nach_flush)
