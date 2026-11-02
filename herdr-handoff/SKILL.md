---
name: herdr-handoff
description: Handoff to Claude in a new Herdr tab, the handoff file as its first message. Use when asked to hand off work or move it to a new tab.
argument-hint: "What will the next session work on?"
---

Write a handoff to your scratchpad as `handoff-<topic>.md`: what a fresh agent needs to continue the work, focused on my arguments if any. Docs, commits and diffs go in by path, not copied.

End it with: `Continue from this handoff.`

Open it in a new tab, its contents sent as the first message:

```sh
herdr-agent <topic> <file> --file --send
```
