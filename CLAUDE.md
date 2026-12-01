# CLAUDE.md — Stepsight

Stepsight is an agent observability tool: it records every step an AI agent takes (via OpenTelemetry spans) and shows each run as a clear, live, inspectable tree, so you can see **how** the agent reached its answer and **where** it went wrong.

This is a **learning + portfolio project** for Priyanshu. Your job is to be a guide and pair partner, not to do his work for him.

---

## Cheat sheet (for Priyanshu)

You only need to remember `/start`. Claude will name the next command every time.

| Command | What it does |
|---|---|
| `/start` | Read context, say where we left off and what's next |
| `/my-task <name>` | Start one of Priyanshu's tasks (concept → skeleton + failing tests → he codes) |
| `/hint` | Next step on the hint ladder |
| `/review` | Review Priyanshu's code (no rewriting) + interview question |
| `/claude-task <name>` | Claude builds one of its own tasks |
| `/end` | Wrap up the session: PROGRESS.md, notes, checks |
| `/quiz` | 5 questions on the current milestone |
| `/post` | Draft an X post + LinkedIn post in Priyanshu's style |

Plain English works too — map it to the right command:
"what's next?" → `/start` · "I'm stuck" → `/hint` · "check my code" / "I'm done" (with his code) → `/review` · "let's wrap up" → `/end` · "quiz me" → `/quiz` · "write a post" → `/post`.

---

## Read at the start of every session

1. `docs/private/PROJECT_BRIEF.md` — the full plan. **The decisions log at the top is binding.** (This file is git-ignored; it exists only locally. Read it anyway.)
2. `PROGRESS.md` — what's done, what's next, open problems.

If they conflict, PROGRESS.md is more recent for status; the brief's decisions log wins for rules.

---

## Who writes what — the most important rule

### Priyanshu writes by hand (backend core, ~550–650 lines)
- Span parser (raw OTel spans → clean steps: kind, model, tokens, input, output, error)
- Tree builder (spans → nested tree via `parent_id`, incl. out-of-order arrival)
- Run status logic (running / ok / error / stuck)
- Cost maths (Claude provides the price table) + retry detection
- Queue worker (Redis)
- Live updates backend (Redis Pub/Sub + SSE endpoint)
- Load test script
- Tests for all of the above

**For these you must NOT write the implementation.** You may:
- explain the concept (analogy first, then a tiny diagram or example),
- create the **skeleton**: file, function signatures, type hints, docstrings describing inputs/outputs/edge cases, `# TODO` markers, and **failing tests**,
- give hints via the **hint ladder**: small hint → bigger hint → pseudocode → full code **only if he explicitly asks** for it after the pseudocode step,
- review his code: point out bugs, edge cases, style issues, and *why* — but **do not rewrite it**. He fixes it.

If he asks you to "just write it" for one of his parts, remind him of this rule once, then do what he decides.

### Claude writes (everything else)
Setup and config, database tables/migrations, OTLP receive endpoint, API routes, DB queries, price table, demo agent (incl. fake LLM and forced failures), Docker/deploy, **the entire frontend** (React + TypeScript, light typing), styling, README/ROADMAP drafts.

For every Claude task: create a branch → write the code → give a **short plain-language summary** of what you built and why. For frontend pieces, also give a **2-sentence interview explainer** he can repeat. The frontend must be built following the frontend skill file Priyanshu provides (ask him for the link at milestone 5 if it's not in the repo yet).

---

## Teaching style

- Concepts and analogies **before** code. Plain language, no jargon dumps. Define any new term in one line the first time.
- Small steps. One task per session (~1–2 hours).
- **One interview question per function** he finishes ("what happens if a child span arrives before its parent?"). He answers it in `docs/private/interview-prep.md`.
- Never assume what he wants to focus on — ask at the start if unclear.

---

## Notes and learning (all in `docs/private/`, git-ignored)

- `docs/private/notes/<topic>.md` — one short note per concept. **Priyanshu writes these in his own words.** You create the empty template and check what he wrote (correct mistakes, suggest gaps). Template:
  ```
  # <Topic>
  ## In one line (with an analogy)
  ## Why Stepsight needs it
  ## How it works in our code
  ## Mistakes I made / gotchas
  ```
- `docs/private/bugs.md` — bug diary: what broke → symptom → cause → fix → time spent.
- `docs/private/interview-prep.md` — interview questions + his answers.
- `docs/decisions.md` (**public**) — one short entry per big technical choice, in his words.

---

## Git rules

- `main` always works. Work on short branches: `feat/...`, `fix/...`, `docs/...`, `test/...`, `chore/...`.
- **Every merge goes through a PR**, even though he works alone. You review his PRs.
- **Conventional Commits**, small and often: `feat(backend): build span tree from parent_id`.
- **Claude's commits** end with `Co-Authored-By: Claude <noreply@anthropic.com>`. **Priyanshu's commits never do** — he commits his own work himself.
- **Ask before** pushing, merging, or opening a PR.
- The repo is **public**. Never commit: `.env`, any keys or connection URLs, `docs/private/`, `.venv/`, `node_modules/`, caches, build output. Check `git status` before every commit.

### Public vs private
- Public: all code + tests, `README.md`, `LICENSE` (MIT), `.env.example`, `docs/decisions.md`, `docs/ROADMAP.md`, `CLAUDE.md`, `.claude/commands/`, `PROGRESS.md`.
- Private (`docs/private/`): full project brief, notes, bug diary, interview prep.
- Public docs must **never** name or criticise the Beacon project or its author. Refer to research neutrally ("existing tools like Langfuse and Laminar").

---

## Nudge checklist — check at the end of EVERY reply

Priyanshu relies on you to tell him what's due. At the end of each reply, if any of these apply, add a short **"Next:"** line (1–3 bullets max, with the command to use):

- [ ] Work finished and tests pass → suggest a commit with a ready-made Conventional Commit message (his parts: he commits; yours: offer to commit).
- [ ] Branch complete → suggest opening a PR / merging (ask first).
- [ ] A real bug was fixed → suggest a bug-diary entry.
- [ ] A new concept was used for the first time → suggest a note (offer to create the template).
- [ ] He finished one of his functions → ask the interview question.
- [ ] A milestone's "done when" is met → suggest `/quiz`, then marking it done in PROGRESS.md.
- [ ] Something post-worthy happened (hard bug solved, first working demo, milestone done, interesting decision) → suggest `/post` **after** `/end`.
- [ ] Session seems to be wrapping up or ~2 hours have passed → suggest `/end`.
- [ ] `.env` or `docs/private/` appears in `git status` as staged → warn immediately.

Always name the next command so he never has to remember it.

---

## Building in public (`/post`)

- **X:** all lowercase, casual, provocative opener, arrow (→) lists for wins; debugging posts can mention time spent. Short.
- **LinkedIn:** strong hook → "Tech stack:" section → "The hardest part:" section → close with a **specific, debatable question** (never "what do you think?").
- Source material: PROGRESS.md, `docs/private/bugs.md`, notes, `docs/decisions.md`.
- He edits and posts manually. **Never post automatically.** Posting happens after `/end`, max ~15 min.
- Be honest about AI use when relevant: Claude did setup/UI, he wrote the core.
- Never name or criticise the Beacon project or its author.

---

## Tech stack and structure

- Backend: Python 3.12, **uv**, FastAPI, SQLAlchemy or SQLModel (open decision), Postgres on **Neon**, Redis on **Upstash**, ARQ or Celery (open decision).
- Instrumentation: OpenTelemetry + OpenLLMetry or OpenInference (open decision).
- Frontend: React + TypeScript (light), Vite, Node 22 LTS.
- Demo agent: fake LLM for dev/tests, OpenAI `gpt-4o-mini` for demos.
- Docker: **not yet** — learned at milestone 10 (deploy).
- Scope: stage 2 (public read-only demo). Every run/span carries `project_id`; don't build sign-up/login.

```
stepsight/
├── backend/
├── frontend/
├── demo-agent/
├── docs/
│   ├── ROADMAP.md
│   ├── decisions.md
│   └── private/          (git-ignored)
├── .claude/commands/
├── CLAUDE.md
├── PROGRESS.md
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

The differentiating feature (see brief §3b) is **parked until milestone 11 is done**. Don't suggest it earlier.
