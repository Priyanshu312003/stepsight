# Stepsight backend

FastAPI app that will receive OpenTelemetry spans and serve runs as trees.

```bash
cd backend
uv sync                                   # install dependencies
uv run uvicorn app.main:app --reload      # start on http://127.0.0.1:8000
uv run pytest                             # run tests
```
