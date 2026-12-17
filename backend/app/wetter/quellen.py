"""Adapter für Ortssuche und Wetterquelle (E-024, Annahme). Austauschbar über Protokolle.

Es werden nur Ortsname bzw. Koordinaten übertragen. Der Proxy kommt aus HTTPS_PROXY (E-011).
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Protocol

import httpx

from .bewertung import Messwerte

USER_AGENT = "einsatzplaner-dev"
TIMEOUT = httpx.Timeout(10.0)


class QuelleNichtErreichbar(Exception):
    """Dienst nicht erreichbar oder unbrauchbare Antwort. Führt zu Status 'unbekannt', nie zu grün."""


@dataclass(frozen=True)
class Ort:
    name: str
    region: str
    land: str
    lat: float
    lon: float
    hoehe_m: float | None


@dataclass(frozen=True)
class Aktuell:
    messwerte: Messwerte
    zeitpunkt: str
    station: str
    entfernung_km: float | None
    bedingung: str | None
    bewoelkung_prozent: float | None
    luftdruck_hpa: float | None


@dataclass(frozen=True)
class Stunde:
    zeit: str
    messwerte: Messwerte
    bedingung: str | None


class Ortssuche(Protocol):
    def suche(self, name: str, anzahl: int = 5) -> list[Ort]: ...


class Wetterquelle(Protocol):
    name: str

    def aktuell(self, ort: Ort) -> Aktuell: ...

    def vorhersage(self, ort: Ort, stunden: int = 24) -> list[Stunde]: ...


def _get(client: httpx.Client, url: str, params: dict) -> dict:
    try:
        antwort = client.get(url, params=params)
        antwort.raise_for_status()
        return antwort.json()
    except (httpx.HTTPError, ValueError) as fehler:
        raise QuelleNichtErreichbar(f"{url}: {fehler}") from fehler


def _km(meter: float | None) -> float | None:
    return None if meter is None else meter / 1000


class OpenMeteoOrtssuche:
    URL = "https://geocoding-api.open-meteo.com/v1/search"

    def __init__(self, client: httpx.Client | None = None):
        self.client = client or httpx.Client(timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})

    def suche(self, name: str, anzahl: int = 5) -> list[Ort]:
        daten = _get(self.client, self.URL, {"name": name, "count": anzahl, "language": "de", "countryCode": "DE"})
        return [
            Ort(
                name=r["name"],
                region=", ".join(x for x in (r.get("admin3") or r.get("admin2"), r.get("admin1")) if x),
                land=r.get("country", ""),
                lat=r["latitude"],
                lon=r["longitude"],
                hoehe_m=r.get("elevation"),
            )
            for r in daten.get("results", [])
        ]


class BrightSkyDwd:
    """DWD Open Data, aufbereitet durch Bright Sky. Einheiten 'dwd': km/h, mm, °C, Sicht in m."""

    name = "DWD Open Data (über Bright Sky)"
    BASIS = "https://api.brightsky.dev"

    def __init__(self, client: httpx.Client | None = None):
        self.client = client or httpx.Client(timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})

    def aktuell(self, ort: Ort) -> Aktuell:
        daten = _get(self.client, f"{self.BASIS}/current_weather", {"lat": ort.lat, "lon": ort.lon, "units": "dwd"})
        w = daten.get("weather")
        if not w:
            raise QuelleNichtErreichbar("Keine aktuellen Werte in der Antwort")
        quelle = next((s for s in daten.get("sources", []) if s.get("id") == w.get("source_id")), {})
        boeen = [w.get(k) for k in ("wind_gust_speed_10", "wind_gust_speed_30", "wind_gust_speed_60")]
        boeen = [b for b in boeen if b is not None]
        m = Messwerte(
            temperatur_c=w.get("temperature"),
            wind_kmh=w.get("wind_speed_10"),
            boeen_kmh=max(boeen) if boeen else None,  # Spitze der letzten Stunde, vorsichtig
            niederschlag_mm_h=w.get("precipitation_60"),
            sicht_km=_km(w.get("visibility")),
        )
        return Aktuell(
            messwerte=m,
            zeitpunkt=w["timestamp"],
            station=quelle.get("station_name", "unbekannt").strip(),
            entfernung_km=_km(quelle.get("distance")),
            bedingung=w.get("condition"),
            bewoelkung_prozent=w.get("cloud_cover"),
            luftdruck_hpa=w.get("pressure_msl"),
        )

    def vorhersage(self, ort: Ort, stunden: int = 24) -> list[Stunde]:
        jetzt = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
        daten = _get(self.client, f"{self.BASIS}/weather", {
            "lat": ort.lat, "lon": ort.lon, "units": "dwd",
            "date": jetzt.date().isoformat(),
            "last_date": (jetzt + timedelta(days=2)).date().isoformat(),
        })
        ergebnis = []
        for w in daten.get("weather", []):
            zeit = datetime.fromisoformat(w["timestamp"])
            if zeit < jetzt:
                continue
            ergebnis.append(Stunde(
                zeit=w["timestamp"],
                messwerte=Messwerte(
                    temperatur_c=w.get("temperature"),
                    wind_kmh=w.get("wind_speed"),
                    boeen_kmh=w.get("wind_gust_speed"),
                    niederschlag_mm_h=w.get("precipitation"),
                    sicht_km=_km(w.get("visibility")),
                ),
                bedingung=w.get("condition"),
            ))
            if len(ergebnis) >= stunden:
                break
        return ergebnis
