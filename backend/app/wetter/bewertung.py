"""Ampelbewertung der Wetterfaktoren gegen die Grenzwerte eines Drohnenprofils.

Regel (Testwerte, E-016, Vorschlag für T-009): grün unterhalb von 80 % eines Grenzwerts,
gelb zwischen 80 % und 100 %, rot bei Überschreitung. Fehlende Werte sind "unknown" und
machen das Gesamtergebnis nie grün (E-011).
"""
from __future__ import annotations

from dataclasses import dataclass

WARN_ANTEIL = 0.8
TEMPERATUR_RAND_C = 3.0


@dataclass(frozen=True)
class Grenzwerte:
    wind_max_kmh: float
    boeen_max_kmh: float
    niederschlag_max_mm_h: float
    temperatur_min_c: float
    temperatur_max_c: float
    sicht_min_km: float


@dataclass(frozen=True)
class Messwerte:
    temperatur_c: float | None = None
    wind_kmh: float | None = None
    boeen_kmh: float | None = None
    niederschlag_mm_h: float | None = None
    sicht_km: float | None = None


def _hoechstwert(wert: float | None, grenze: float) -> tuple[str, float | None]:
    """Status und Anteil für einen Wert, der den Grenzwert nicht überschreiten darf."""
    if wert is None:
        return "unknown", None
    if grenze <= 0:
        return ("bad" if wert > 0 else "ok"), (None if wert <= 0 else 1.0)
    anteil = wert / grenze
    if wert > grenze:
        return "bad", anteil
    if anteil >= WARN_ANTEIL:
        return "warn", anteil
    return "ok", anteil


def _faktor(fid: str, titel: str, wert: float | None, einheit: str, grenze_text: str,
            status: str, anteil: float | None, texte: dict[str, str]) -> dict:
    return {
        "id": fid,
        "titel": titel,
        "wert": None if wert is None else round(wert, 1),
        "einheit": einheit,
        "grenzwert": grenze_text,
        "anteil": None if anteil is None else round(anteil, 3),
        "status": status,
        "text": texte[status],
    }


def bewerte_faktoren(m: Messwerte, g: Grenzwerte) -> list[dict]:
    faktoren: list[dict] = []

    s, a = _hoechstwert(m.wind_kmh, g.wind_max_kmh)
    faktoren.append(_faktor("wind", "Wind", m.wind_kmh, "km/h", f"max. {g.wind_max_kmh:g} km/h", s, a, {
        "ok": "Wind deutlich unter dem Grenzwert.",
        "warn": "Wind nahe am Grenzwert. Bitte sorgfältig abwägen.",
        "bad": "Wind über dem Grenzwert dieser Drohne.",
        "unknown": "Keine Winddaten verfügbar.",
    }))

    s, a = _hoechstwert(m.boeen_kmh, g.boeen_max_kmh)
    faktoren.append(_faktor("boeen", "Böen", m.boeen_kmh, "km/h", f"max. {g.boeen_max_kmh:g} km/h", s, a, {
        "ok": "Böen deutlich unter dem Grenzwert.",
        "warn": "Böen nahe am Grenzwert. Bitte sorgfältig abwägen.",
        "bad": "Böen über dem Grenzwert dieser Drohne.",
        "unknown": "Keine Böendaten verfügbar.",
    }))

    s, a = _hoechstwert(m.niederschlag_mm_h, g.niederschlag_max_mm_h)
    nieder_grenze = "kein Niederschlag" if g.niederschlag_max_mm_h <= 0 else f"max. {g.niederschlag_max_mm_h:g} mm/h"
    faktoren.append(_faktor("niederschlag", "Niederschlag", m.niederschlag_mm_h, "mm/h", nieder_grenze, s, a, {
        "ok": "Kein relevanter Niederschlag.",
        "warn": "Niederschlag nahe am Grenzwert.",
        "bad": "Niederschlag, den diese Drohne nicht verträgt.",
        "unknown": "Keine Niederschlagsdaten verfügbar.",
    }))

    t = m.temperatur_c
    if t is None:
        s, a = "unknown", None
    elif t < g.temperatur_min_c or t > g.temperatur_max_c:
        s, a = "bad", None
    elif t < g.temperatur_min_c + TEMPERATUR_RAND_C or t > g.temperatur_max_c - TEMPERATUR_RAND_C:
        s, a = "warn", None
    else:
        s, a = "ok", None
    faktoren.append(_faktor("temperatur", "Temperatur", t, "°C",
                            f"{g.temperatur_min_c:g} bis {g.temperatur_max_c:g} °C", s, a, {
        "ok": "Temperatur im zulässigen Bereich.",
        "warn": "Temperatur nahe der Grenze des zulässigen Bereichs.",
        "bad": "Temperatur außerhalb des zulässigen Bereichs.",
        "unknown": "Keine Temperaturdaten verfügbar.",
    }))

    sicht = m.sicht_km
    if sicht is None:
        s, a = "unknown", None
    elif sicht < g.sicht_min_km:
        s, a = "bad", g.sicht_min_km / sicht if sicht > 0 else None
    elif sicht < g.sicht_min_km / WARN_ANTEIL:
        s, a = "warn", g.sicht_min_km / sicht
    else:
        s, a = "ok", g.sicht_min_km / sicht
    faktoren.append(_faktor("sicht", "Sicht", sicht, "km", f"min. {g.sicht_min_km:g} km", s, a, {
        "ok": "Sicht ausreichend.",
        "warn": "Sicht nahe am Mindestwert.",
        "bad": "Sicht unter dem Mindestwert.",
        "unknown": "Keine Sichtdaten verfügbar.",
    }))
    return faktoren


def gesamtstatus(faktoren: list[dict]) -> tuple[str, str]:
    """Schlechtester Faktor entscheidet. Unbekannt schlägt grün und gelb (E-011)."""
    def mit(status: str) -> list[dict]:
        return [f for f in faktoren if f["status"] == status]

    for status in ("bad", "unknown", "warn"):
        treffer = mit(status)
        if treffer:
            return status, " ".join(f"{f['titel']}: {f['text']}" for f in treffer)
    return "ok", "Alle Wetterfaktoren im grünen Bereich."
