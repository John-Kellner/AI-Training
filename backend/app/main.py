from fastapi import FastAPI

from .api_audit import router as audit_router
from .api_wetter import router as wetter_router

app = FastAPI(title="Einsatzplaner Drohnenflug", version="0.1.0")
app.include_router(wetter_router)
app.include_router(audit_router)


@app.get("/api/health")
def health() -> dict[str, str]:
    """Minimaler Health-Endpoint (kein Fachcode)."""
    return {"status": "ok"}
