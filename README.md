# Stepsight

**See every step your agent takes.**

Stepsight is an observability tool for AI agents. It records every step an agent takes
(LLM calls, tool calls, sub-agents) as OpenTelemetry spans and shows each run as a live,
inspectable tree — so you can see *how* the agent reached its answer and *where* it went wrong.

> 🚧 Early development. See [docs/ROADMAP.md](docs/ROADMAP.md) for the plan and [PROGRESS.md](PROGRESS.md) for status.

## How it works

```
agent ──OTel spans──▶ FastAPI (OTLP/HTTP) ──▶ Redis queue ──▶ worker ──▶ Postgres
                                                               │
                                          Redis Pub/Sub ◀──────┘
                                               │
                              React dashboard ◀─ SSE (live tree)
```

## Repo layout

| Folder | What's in it |
|---|---|
| `backend/` | FastAPI app (Python 3.12, uv) |
| `frontend/` | React + TypeScript dashboard (Vite) |
| `demo-agent/` | Example agent that sends traces to Stepsight |
| `docs/` | Roadmap and technical decisions |

## Quick start (backend)

```bash
cp .env.example .env          # fill in your own values
cd backend
uv sync
uv run uvicorn app.main:app --reload
# open http://127.0.0.1:8000  →  {"message": "hello from stepsight"}
```

Run tests with `uv run pytest`.

## License

[MIT](LICENSE)
