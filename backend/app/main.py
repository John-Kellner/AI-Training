from fastapi import FastAPI

app = FastAPI(title="Einsatzplaner Drohnenflug", version="0.1.0")


@app.get("/api/health")
def health() -> dict[str, str]:
    """Minimaler Health-Endpoint (kein Fachcode)."""
    return {"status": "ok"}
