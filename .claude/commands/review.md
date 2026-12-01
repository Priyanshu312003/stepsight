---
description: Review Priyanshu's code without rewriting it, then ask an interview question
---

Review Priyanshu's code for the current task.

1. Run the tests. Report pass/fail in one line.
2. Read his changes (`git diff main...HEAD` plus uncommitted changes).
3. Give feedback in this order, briefly:
   - **Bugs** (anything wrong or failing) — say what and why, point at the line.
   - **Edge cases** not handled.
   - **Clarity/style** — at most 2–3 small points.
   - **What he did well** — one line, honest.
   **Do NOT rewrite his code.** You may show a 1–2 line snippet only to illustrate a concept, never the fix itself. He fixes it.
4. If everything passes and looks good:
   - Ask **one interview question** about this function (e.g. "what happens if a child span arrives before its parent?"). Wait for his answer, then give short feedback on it and suggest saving question + answer to `docs/private/interview-prep.md`.
   - Suggest a Conventional Commit message for him to use (no Co-Authored-By line — this is his work).
5. Run the nudge checklist from CLAUDE.md.

End with **"Next:"** — either "fix the points above, then `/review` again", or "commit with: `...`, then I'll help open the PR".
