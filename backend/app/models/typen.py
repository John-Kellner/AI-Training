"""Gemeinsame Spaltentypen. Aufzählungen als Text mit CHECK-Constraint (kein nativer PG-Enum),
damit Migrationen ohne eigene Typ-Objekte vor und zurück laufen."""
import enum

from sqlalchemy import Enum


def text_enum(klasse: type[enum.Enum], name: str) -> Enum:
    return Enum(
        klasse,
        name=name,
        native_enum=False,
        create_constraint=True,
        length=30,
        values_callable=lambda e: [m.value for m in e],
    )


class Bauart(enum.Enum):
    MULTICOPTER = "multicopter"
    STARRFLUEGLER = "starrfluegler"
    VTOL = "vtol"


class DrohnenStatus(enum.Enum):
    EINSATZBEREIT = "einsatzbereit"
    GESPERRT = "gesperrt"
    AUSSER_DIENST = "ausser_dienst"


class WartungsObjekt(enum.Enum):
    DROHNE = "drohne"
    PROPELLER = "propeller"
    AKKU = "akku"


class EinsatzStatus(enum.Enum):
    GEPLANT = "geplant"
    FREIGEGEBEN = "freigegeben"
    DURCHGEFUEHRT = "durchgefuehrt"
    ABGEBROCHEN = "abgebrochen"


class RoutenQuelle(enum.Enum):
    MANUELL = "manuell"
    CSV = "csv"


class ChecklistenTyp(enum.Enum):
    PREFLIGHT = "preflight"
    WARTUNG = "wartung"


class ProtokollStatus(enum.Enum):
    ENTWURF = "entwurf"
    BESTAETIGT = "bestaetigt"
