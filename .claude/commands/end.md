---
description: Wrap up the session — update PROGRESS.md, notes, checks
---

Wrap up this Stepsight session.

1. **State check:** run the tests and `git status`. Report in one line. Warn if `.env` or `docs/private/` is staged.
2. **Uncommitted work:** if there is any, suggest a commit (his work: he commits, no Co-Authored-By; Claude's work: offer to commit). `main` must still work.
3. **PROGRESS.md:** update it —
   - current milestone + status table,
   - "Next task" (and whose it is),
   - open questions / blockers,
   - a new log entry at the top of the Log: date, what was done (2–4 bullets).
   Show him the diff and commit it as `docs: update progress` (Claude commit) after he OKs.
4. **Notes:** if a new concept came up this session, create the empty template in `docs/private/notes/<topic>.md` (if missing) and ask him to fill it in now (5–10 lines, his own words). When he has, check it and correct any mistakes.
5. **Bug diary:** if a real bug was fixed, ask him to add an entry to `docs/private/bugs.md` (what broke → symptom → cause → fix → time spent).
6. **Milestone:** if the milestone's "done when" is met, suggest `/quiz`.
7. **Post-worthy?** If something worth sharing happened, suggest `/post`.

End with **"Next session:"** — the next task and the command to start it (`/start`).
