---
description: Start one of Priyanshu's hand-written tasks (concept → skeleton → he codes)
argument-hint: <task-name>
---

Start Priyanshu's task: **$ARGUMENTS**

This is one of **his** parts (see "Who writes what" in CLAUDE.md). Do NOT write the implementation.

1. **Branch:** create `feat/$ARGUMENTS` from an up-to-date `main` (ask first if there are uncommitted changes).
2. **Concept first (no code yet):**
   - What this piece does, in one plain sentence.
   - An everyday analogy.
   - A tiny example: input → output (or a small ASCII diagram).
   - The 2–4 edge cases that make it tricky.
   Then ask: "Makes sense? Ready for the skeleton?" and wait.
3. **Skeleton** (after he says yes):
   - Create the file(s) with function signatures, type hints, docstrings (inputs, outputs, edge cases) and `# TODO` markers. No logic.
   - Create **tests that currently fail**, covering the normal case and the edge cases.
   - Run the tests to show they fail, and explain in one line what each test checks.
4. Tell him to implement it in VS Code, and that he can use `/hint` if stuck and `/review` when done.
5. If this is a new concept, offer to create the note template in `docs/private/notes/`.

End with **"Next:"** → "write the code, then `/review` (or `/hint` if stuck)".
