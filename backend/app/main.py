"""Stepsight API entry point.

Run locally (from backend/):  uv run uvicorn app.main:app --reload
"""

from fastapi import FastAPI

app = FastAPI(title="Stepsight", version="0.1.0")


@app.get("/")
def hello() -> dict[str, str]:
    """Say hello, so we know the server is up."""
    return {"message": "hello from stepsight"}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check for deploys and uptime monitors."""
    return {"status": "ok"}
