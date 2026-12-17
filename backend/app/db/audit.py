"""Anknüpfungspunkt für das Audit-Log (T-003).

Jede Session aus ``app.db.session.session_factory`` meldet bei jedem Flush alle Schreibzugriffe
(Anlegen, Ändern, Löschen mit altem und neuem Wert) an den registrierten ``AuditSink``.
Bis T-003 umgesetzt ist, verwirft der Standard-Sink die Einträge. T-003 ersetzt ihn über
``audit_sink_setzen`` durch einen Sink, der in die nicht änderbare Audit-Tabelle schreibt
(in derselben Transaktion, damit Änderung und Protokoll gemeinsam gelingen oder scheitern).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Protocol

from sqlalchemy import event, inspect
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


_sink: AuditSink = VerwerfenderSink()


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
