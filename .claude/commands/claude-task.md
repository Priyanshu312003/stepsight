---
description: Claude builds one of its own tasks (setup, plumbing, frontend, demo agent)
argument-hint: <task-name>
---

Build Claude's task: **$ARGUMENTS**

First check "Who writes what" in CLAUDE.md. If this task is actually one of **Priyanshu's** parts, stop and say so, and suggest `/my-task $ARGUMENTS` instead.

1. **Branch:** create `feat/$ARGUMENTS` (or `chore/...` for setup) from an up-to-date `main`.
2. **Plan:** in 3–5 bullets, say what you'll build. Wait for a quick OK if it's a big piece.
3. **Build** it in small, working steps. For frontend work, follow the frontend skill file Priyanshu provided.
4. **Check** it works: run tests / start the app / show output.
5. **Explain** in plain language (short):
   - what you built and why it's built that way,
   - how it connects to his parts,
   - for frontend or anything he might be asked about: a **2-sentence interview explainer**.
6. **Commit** in small Conventional Commits ending with `Co-Authored-By: Claude <noreply@anthropic.com>`. Check `git status` first — never commit `.env` or `docs/private/`.
7. Ask before pushing / opening a PR.

End with **"Next:"** → e.g. "open the PR?", then the next task and its command.
