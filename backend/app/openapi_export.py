"""Schreibt die OpenAPI-Spec nach ``docs/api/openapi.json`` (Vertrag, im Repo versioniert).

Aufruf aus ``backend``:  python -m app.openapi_export
Ein Test vergleicht die Datei mit der Spec der laufenden App; ändert sich die API, muss die Datei
im selben Commit neu geschrieben werden (Spec und Code im Gleichschritt, E-025).
"""
import json
from pathlib import Path

from app.main import app

SPEC_DATEI = Path(__file__).resolve().parents[2] / "docs" / "api" / "openapi.json"


def spec_text() -> str:
    return json.dumps(app.openapi(), indent=2, ensure_ascii=False, sort_keys=True) + "\n"


if __name__ == "__main__":
    SPEC_DATEI.parent.mkdir(parents=True, exist_ok=True)
    SPEC_DATEI.write_text(spec_text(), encoding="utf-8", newline="\n")
    print(f"geschrieben: {SPEC_DATEI}")
