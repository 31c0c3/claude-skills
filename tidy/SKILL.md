---
name: tidy
description: A light quality pass on the session's changed code, fixed on one yes. Offer it when the work is done and changed code; run it on yes.
---

# Tidy

A quick pass over the code this session changed, for **cruft**: what makes
working code harder to read or keep.

1. Read the session's diff: `git diff HEAD`, then `git log` for the
   session's commits; our hunks only.
2. Check every hunk against each angle; done when each hunk has met all five:
   - **Reuse**: new code rebuilding a helper the repo has. Grep for it; name it.
   - **Simplification**: dead code and leftovers (debug prints, commented-out
     lines, scratch files), near-copies, derivable state, deep nesting.
   - **Efficiency**: repeated I/O or API calls, independent calls run in turn.
   - **Altitude**: a special case patched onto shared code that should change
     at its root.
   - **Conventions**: a rule of the repo's `AGENTS.md` the diff breaks.
3. Keep a finding only when sure, and its fix keeps behaviour and stays in
   the diff. At most five, most valuable first.
4. Reply with each: `file:line`, the cruft in a few words, the fix. One
   closing line counts what was dropped. None kept: say the code is clean.
5. On my yes, apply them all.
