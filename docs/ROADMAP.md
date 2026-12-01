# Stepsight roadmap

## Goal

Make an AI agent's run **understandable at a glance and debuggable in one click**.

**Who it's for:** developers building LLM agents (LangGraph, OpenAI/Anthropic SDKs, custom loops)
who need to know why a run failed, or why it was slow or expensive.

## How it works

1. An agent runs a task.
2. OpenTelemetry auto-instrumentation writes a **span** (one step) for each LLM call, tool call and sub-agent.
3. Spans are sent over OTLP/HTTP to the Stepsight API, which replies "got it" straight away.
4. The API puts them on a Redis queue.
5. A worker saves the spans to Postgres, then publishes "new span in run X".
6. The React dashboard listens over SSE and adds each step to the tree as it arrives.

## Tech stack

| Layer | Choice |
|---|---|
| Instrumentation | OpenTelemetry + OpenLLMetry or OpenInference (Python) |
| API | FastAPI (Python 3.12, uv) |
| Queue | Redis (Upstash) + ARQ or Celery |
| Database | Postgres (Neon) + SQLAlchemy or SQLModel |
| Live updates | Redis Pub/Sub + Server-Sent Events |
| Frontend | React + TypeScript + Vite |

## Data model (first draft)

**projects:** `id`, `name`, `api_key_hash`, `created_at`

**runs:** `id` (trace id), `project_id`, `name`, `status` (running / ok / error / stuck),
`started_at`, `ended_at`, `total_tokens`, `total_cost`, `error_count`

**spans:** `id` (span id), `run_id`, `parent_id` (builds the tree), `name`, `kind` (llm / tool / agent / other),
`status`, `started_at`, `ended_at`, `duration_ms`, `input`, `output`, `error`,
`model`, `tokens_in`, `tokens_out`, `cost`, `attributes`

Every run and span carries `project_id`, so multi-user support can be added later without a rewrite.

## Run page

- **Top bar:** run name, status badge, total time, tokens, cost.
- **Left:** nested step tree in time order, with an icon for each kind of step. Failed steps are red and retries are labelled.
- **Right:** details for the selected step: input, output, error, timing, model and tokens.
- **Actions:** jump to the next error, replay the run.

## Milestones

| # | Milestone | Done when |
|---|---|---|
| 0 | Setup: repo, structure, backend skeleton | Backend starts and says "hello" |
| 1 | OpenTelemetry basics | A tiny script prints spans with IDs, parents, times, attributes |
| 2 | Demo agent (fake LLM + real `gpt-4o-mini`) | Running it prints real LLM + tool spans |
| 3 | Receive and save: OTLP endpoint → span parser → Postgres | Rows appear in the database after running the agent |
| 4 | Tree and status | `/runs/{id}` returns the correct tree, even with out-of-order spans |
| 5 | Dashboard v1 | Click a run → see its tree and each step's input/output |
| 6 | Failures and cost | A failed run clearly shows where, why, and what it cost |
| 7 | Queue and worker | 500 spans sent at once, none lost |
| 8 | Live updates (SSE) | Steps appear one by one while the agent runs |
| 9 | Replay and polish | A finished run plays back step by step |
| 10 | Deploy | Public read-only demo with example runs |
| 11 | Load test and launch | README has architecture, decisions and real numbers |

## Out of scope for now

User accounts beyond a single API key, teams, billing, SDKs for other languages, mobile layout.
