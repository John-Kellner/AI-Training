"""Zusammenspiel von Ortssuche, Wetterquelle und Bewertung, mit kleinem Zwischenspeicher."""
from __future__ import annotations

import time
from datetime import datetime, timezone
from typing import Callable

from .bewertung import Grenzwerte, bewerte_faktoren, gesamtstatus
from .quellen import Ort, Ortssuche, QuelleNichtErreichbar, Wetterquelle


class OrtNichtGefunden(Exception):
    pass


class _Cache:
    def __init__(self, ttl: float):
        self.ttl = ttl
        self.daten: dict = {}

    def hole(self, key, erzeuge: Callable):
        jetzt = time.monotonic()
        treffer = self.daten.get(key)
        if treffer and jetzt - treffer[0] < self.ttl:
            return treffer[1]
        wert = erzeuge()
        self.daten[key] = (jetzt, wert)
        return wert


class Wetterdienst:
    def __init__(self, ortssuche: Ortssuche, quelle: Wetterquelle, ttl_wetter: float = 300, ttl_orte: float = 86400):
        self.ortssuche = ortssuche
        self.quelle = quelle
        self._orte = _Cache(ttl_orte)
        self._wetter = _Cache(ttl_wetter)

    def pruefe(self, ortsname: str, profil: dict, grenzen: Grenzwerte, treffer: int = 0) -> dict:
        orte = self._orte.hole(ortsname.strip().lower(), lambda: self.ortssuche.suche(ortsname.strip()))
        if not orte or treffer >= len(orte):
            raise OrtNichtGefunden(ortsname)
        ort: Ort = orte[treffer]
        schluessel = (round(ort.lat, 3), round(ort.lon, 3))
        aktuell = self._wetter.hole(("aktuell",) + schluessel, lambda: self.quelle.aktuell(ort))
        try:
            stunden = self._wetter.hole(("vorhersage",) + schluessel, lambda: self.quelle.vorhersage(ort))
        except QuelleNichtErreichbar:
            stunden = []  # Vorhersage fehlt: aktuelle Lage bleibt bewertbar, Verlauf bleibt leer

        faktoren = bewerte_faktoren(aktuell.messwerte, grenzen)
        status, grund = gesamtstatus(faktoren)
        verlauf = []
        for h in stunden:
            f = bewerte_faktoren(h.messwerte, grenzen)
            s, g = gesamtstatus(f)
            verlauf.append({
                "zeit": h.zeit, "status": s, "grund": g, "bedingung": h.bedingung,
                "temperatur_c": h.messwerte.temperatur_c, "wind_kmh": h.messwerte.wind_kmh,
                "boeen_kmh": h.messwerte.boeen_kmh, "niederschlag_mm_h": h.messwerte.niederschlag_mm_h,
            })
        return {
            "ort": {"name": ort.name, "region": ort.region, "land": ort.land, "lat": ort.lat, "lon": ort.lon,
                    "hoehe_m": ort.hoehe_m},
            "weitere_treffer": [{"index": i, "name": o.name, "region": o.region} for i, o in enumerate(orte)],
            "profil": profil["bezeichnung"],
            "quelle": {
                "name": self.quelle.name,
                "station": aktuell.station,
                "entfernung_km": None if aktuell.entfernung_km is None else round(aktuell.entfernung_km, 1),
                "messzeit": aktuell.zeitpunkt,
                "abgerufen": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            },
            "aktuell": {
                "bedingung": aktuell.bedingung,
                "bewoelkung_prozent": aktuell.bewoelkung_prozent,
                "luftdruck_hpa": aktuell.luftdruck_hpa,
            },
            "gesamt": {"status": status, "grund": grund},
            "faktoren": faktoren,
            "verlauf": verlauf,
        }
