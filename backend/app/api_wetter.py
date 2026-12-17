"""HTTP-Schnittstelle der Wetterprüfung (T-021)."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query

from .wetter.dienst import OrtNichtGefunden, Wetterdienst
from .wetter.profile import grenzwerte, lade_profile
from .wetter.quellen import BrightSkyDwd, OpenMeteoOrtssuche, QuelleNichtErreichbar

router = APIRouter(prefix="/api/wetter", tags=["wetter"])

_dienst: Wetterdienst | None = None


def dienst() -> Wetterdienst:
    global _dienst
    if _dienst is None:
        _dienst = Wetterdienst(OpenMeteoOrtssuche(), BrightSkyDwd())
    return _dienst


def dienst_setzen(neu: Wetterdienst | None) -> None:
    """Für Tests: eigenen Dienst mit nachgebildeten Quellen einsetzen."""
    global _dienst
    _dienst = neu


@router.get("/profile")
def profile() -> list[dict]:
    return [
        {"bezeichnung": k, "bauart": p["bauart"], "grenzwerte": {
            "wind_max_kmh": p["wind_max_kmh"], "boeen_max_kmh": p["boeen_max_kmh"],
            "niederschlag_max_mm_h": p["niederschlag_max_mm_h"],
            "temperatur_min_c": p["temperatur_min_c"], "temperatur_max_c": p["temperatur_max_c"],
            "sicht_min_km": p["sicht_min_km"]}}
        for k, p in lade_profile().items()
    ]


@router.get("/pruefung")
def pruefung(ort: str = Query(min_length=2, max_length=80), profil: str = "TEST-MC-S", treffer: int = Query(0, ge=0, le=9)) -> dict:
    profile_ = lade_profile()
    if profil not in profile_:
        raise HTTPException(404, f"Unbekanntes Drohnenprofil: {profil}")
    try:
        return dienst().pruefe(ort, profile_[profil], grenzwerte(profile_[profil]), treffer)
    except OrtNichtGefunden:
        raise HTTPException(404, f"Ort nicht gefunden: {ort}")
    except QuelleNichtErreichbar as fehler:
        # Nie grün bei Ausfall (E-011): Frontend zeigt „unbekannt"
        raise HTTPException(502, "Wetterdienst nicht erreichbar. Status unbekannt.") from fehler
