"""Tests der Wetterprüfung (T-021) mit nachgebildeten Quellen. Kein Netz nötig."""
import httpx
import pytest
from fastapi.testclient import TestClient

from app import api_wetter
from app.main import app
from app.wetter.bewertung import Grenzwerte, Messwerte, bewerte_faktoren, gesamtstatus
from app.wetter.dienst import Wetterdienst
from app.wetter.quellen import BrightSkyDwd, OpenMeteoOrtssuche, QuelleNichtErreichbar

G = Grenzwerte(30, 38, 0, -10, 40, 1.0)  # TEST-MC-S (E-016)


def status(m: Messwerte) -> str:
    return gesamtstatus(bewerte_faktoren(m, G))[0]


GUT = Messwerte(temperatur_c=10, wind_kmh=5, boeen_kmh=10, niederschlag_mm_h=0, sicht_km=20)


def test_alles_gut_ist_gruen():
    assert status(GUT) == "ok"


@pytest.mark.parametrize("aenderung,erwartet", [
    ({"wind_kmh": 23.9}, "ok"),       # 79,7 % des Grenzwerts
    ({"wind_kmh": 24}, "warn"),       # genau 80 %
    ({"wind_kmh": 30}, "warn"),       # genau am Grenzwert, noch nicht überschritten
    ({"wind_kmh": 30.1}, "bad"),
    ({"boeen_kmh": 39}, "bad"),
    ({"niederschlag_mm_h": 0.1}, "bad"),  # Profil verträgt keinen Niederschlag
    ({"temperatur_c": -9}, "warn"),
    ({"temperatur_c": -11}, "bad"),
    ({"sicht_km": 1.1}, "warn"),
    ({"sicht_km": 0.9}, "bad"),
])
def test_ampelregel(aenderung, erwartet):
    werte = {**GUT.__dict__, **aenderung}
    assert status(Messwerte(**werte)) == erwartet


def test_fehlender_wert_ist_nie_gruen():
    assert status(Messwerte(temperatur_c=10, wind_kmh=5, boeen_kmh=10, niederschlag_mm_h=0, sicht_km=None)) == "unknown"
    assert status(Messwerte()) == "unknown"


def test_rot_schlaegt_unbekannt():
    assert status(Messwerte(wind_kmh=99)) == "bad"


GEO = {"results": [
    {"name": "Rosenheim", "latitude": 47.85637, "longitude": 12.12247, "elevation": 448.0, "country": "Deutschland",
     "admin1": "Bayern", "admin3": "Kreisfreie Stadt Rosenheim"},
    {"name": "Rosenheim", "latitude": 50.7, "longitude": 7.85, "country": "Deutschland", "admin1": "Rheinland-Pfalz"},
]}
JETZT = {"weather": {"source_id": 1, "timestamp": "2026-12-17T12:30:00+00:00", "temperature": 6.7,
                      "wind_speed_10": 12.0, "wind_gust_speed_10": 20.0, "wind_gust_speed_30": 28.0,
                      "wind_gust_speed_60": 25.0, "precipitation_60": 0.0, "visibility": 75000,
                      "condition": "dry", "cloud_cover": 100, "pressure_msl": 1018.9},
         "sources": [{"id": 1, "station_name": "Teststation ", "distance": 11532}]}


def stunde(h, wind):
    return {"timestamp": f"2099-01-01T{h:02d}:00:00+00:00", "temperature": 5, "wind_speed": wind,
            "wind_gust_speed": wind + 5, "precipitation": 0.0, "visibility": 20000, "condition": "dry"}


VORHER = {"weather": [stunde(h, 5 + 2 * h) for h in range(24)]}


def mock_client(ausfall=False):
    def handler(req: httpx.Request) -> httpx.Response:
        if ausfall and "brightsky" in str(req.url):
            return httpx.Response(503)
        if "geocoding" in str(req.url):
            return httpx.Response(200, json=GEO if "Rosenheim" in str(req.url) else {})
        if req.url.path.endswith("current_weather"):
            return httpx.Response(200, json=JETZT)
        return httpx.Response(200, json=VORHER)
    return httpx.Client(transport=httpx.MockTransport(handler))


@pytest.fixture
def api():
    c = mock_client()
    api_wetter.dienst_setzen(Wetterdienst(OpenMeteoOrtssuche(c), BrightSkyDwd(c)))
    yield TestClient(app)
    api_wetter.dienst_setzen(None)


def test_pruefung_rosenheim(api):
    r = api.get("/api/wetter/pruefung", params={"ort": "Rosenheim", "profil": "TEST-MC-S"})
    assert r.status_code == 200
    d = r.json()
    assert d["ort"]["name"] == "Rosenheim" and d["ort"]["region"].endswith("Bayern")
    assert len(d["weitere_treffer"]) == 2
    assert d["quelle"]["station"] == "Teststation" and d["quelle"]["entfernung_km"] == 11.5
    boeen = next(f for f in d["faktoren"] if f["id"] == "boeen")
    assert boeen["wert"] == 28.0  # Spitze der letzten Stunde
    assert d["gesamt"]["status"] == "ok"
    assert len(d["verlauf"]) == 24
    assert d["verlauf"][0]["status"] == "ok" and d["verlauf"][-1]["status"] == "bad"  # Wind 51 km/h > 30


def test_anderes_profil_ist_toleranter(api):
    d = api.get("/api/wetter/pruefung", params={"ort": "Rosenheim", "profil": "TEST-VTOL"}).json()
    assert d["profil"] == "TEST-VTOL"


def test_unbekannter_ort_und_profil(api):
    assert api.get("/api/wetter/pruefung", params={"ort": "Nirgendwo"}).status_code == 404
    assert api.get("/api/wetter/pruefung", params={"ort": "Rosenheim", "profil": "X"}).status_code == 404


def test_quellenausfall_gibt_502_nie_gruen():
    c = mock_client(ausfall=True)
    api_wetter.dienst_setzen(Wetterdienst(OpenMeteoOrtssuche(c), BrightSkyDwd(c)))
    try:
        r = TestClient(app).get("/api/wetter/pruefung", params={"ort": "Rosenheim"})
    finally:
        api_wetter.dienst_setzen(None)
    assert r.status_code == 502 and "unbekannt" in r.json()["detail"]


def test_profilliste(api):
    namen = [p["bezeichnung"] for p in api.get("/api/wetter/profile").json()]
    assert namen == ["TEST-MC-S", "TEST-MC-M", "TEST-VTOL"]


def test_adapter_meldet_ausfall():
    with pytest.raises(QuelleNichtErreichbar):
        BrightSkyDwd(mock_client(ausfall=True)).aktuell(OpenMeteoOrtssuche(mock_client()).suche("Rosenheim")[0])
