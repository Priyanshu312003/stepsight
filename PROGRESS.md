# Progress

_Updated at the end of every session via `/end`. Newest entries at the top of the log._

## Current status

- **Current milestone:** 0 — Setup
- **Next task:** Claude sets up the repo (structure, `.gitignore`, uv backend that says "hello", `.env.example`, `LICENSE`, `docs/ROADMAP.md`, `docs/decisions.md` stub). Priyanshu creates Neon + Upstash accounts.
- **Blocked / waiting on:** nothing

## Milestones

| # | Milestone | Status |
|---|---|---|
| 0 | Setup | ⏳ in progress |
| 1 | OpenTelemetry basics (Priyanshu) | ⬜ |
| 2 | Demo agent | ⬜ |
| 3 | Receive and save (Priyanshu: span parser) | ⬜ |
| 4 | Tree and status (Priyanshu: tree builder + status) | ⬜ |
| 5 | Dashboard v1 | ⬜ |
| 6 | Failures and cost (Priyanshu: cost maths + retry detection) | ⬜ |
| 7 | Queue and worker (Priyanshu) | ⬜ |
| 8 | Live updates (Priyanshu: SSE backend) | ⬜ |
| 9 | Replay and polish | ⬜ |
| 10 | Deploy (+ Docker basics) | ⬜ |
| 11 | Load test and launch (Priyanshu) | ⬜ |

## Open questions

- [ ] Link to the frontend skill file (needed by milestone 5)
- [ ] OpenLLMetry vs OpenInference — decide at milestone 2
- [ ] SQLModel vs SQLAlchemy — decide at milestone 3
- [ ] ARQ vs Celery — decide at milestone 7
- [ ] Hosting provider — decide at milestone 10

## Log

### 30 Nov 2026 — Planning done (in claude.ai chat)
- Studied Beacon (bootcamp showcase project) and the wider tool landscape (Langfuse, Laminar, AgentOps, Phoenix, OpenLLMetry).
- Named the project **Stepsight**.
- Made all 8 planning decisions (see decisions log in `docs/private/PROJECT_BRIEF.md`).
- Created `PROJECT_BRIEF.md`, `CLAUDE.md`, `PROGRESS.md`, and the slash commands.
