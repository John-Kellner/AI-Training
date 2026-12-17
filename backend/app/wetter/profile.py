"""Drohnenprofile mit Grenzwerten. Quelle: Testdaten (E-016), später die Datenbank (T-004)."""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from .bewertung import Grenzwerte

SEED = Path(__file__).resolve().parents[2] / "seed" / "testdaten.json"


@lru_cache(maxsize=1)
def lade_profile() -> dict[str, dict]:
    daten = json.loads(SEED.read_text(encoding="utf-8"))
    return {p["bezeichnung"]: p for p in daten["drohnenprofile"]}


def grenzwerte(profil: dict) -> Grenzwerte:
    return Grenzwerte(
        wind_max_kmh=profil["wind_max_kmh"],
        boeen_max_kmh=profil["boeen_max_kmh"],
        niederschlag_max_mm_h=profil["niederschlag_max_mm_h"],
        temperatur_min_c=profil["temperatur_min_c"],
        temperatur_max_c=profil["temperatur_max_c"],
        sicht_min_km=profil["sicht_min_km"],
    )
