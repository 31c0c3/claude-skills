---
name: wrap-up
description: Wrap up a session before closing: what it was about and what's left. Use when I ask to wrap up or say I'm closing the session.
---

# Wrap-up

I'm about to close this session and may not remember what it was about.
Closing loses the chat; files and commits stay.

1. Check every message of mine, from the first, for a **loose end**:
   something started, asked or promised and not finished:
   - a request not done or half done
   - a proposal or question waiting on my answer; an offer I never
     answered whose work closing would lose, such as `commit`
   - a background task, agent or loop still running
   - our changes uncommitted: `git status --short` in each repo touched
   - a branch, worktree or temp file made for this session
   - a follow-up said only in chat

   Work another session owns stays off the list: a tab opened by
   `herdr-handoff`, or a session that took the work on, as one I briefed
   that answered with its plan. Its own chat holds it.

   A **blocker** is a loose end closing destroys: a task still running, or
   work I asked for or agreed to that lives only in this chat. Files on
   disk, uncommitted ones too, and offers I never took up stay loose ends.
2. Reply in this shape:
   **Session:** one line: what it was about and what got done.
   **Left:** each loose end, costliest to lose first: what it is and the
   action that closes it. Omit it when there's none.
   **Suggested:** optional, never a loose end: `distill` when the session
   left a lesson the repo doesn't keep yet, `tidy` when it changed code,
   `writing-for-agents` when a `.md`, docstring or comment changed without
   it, one line each on why.
   Omit it when none fits.
   **Bottom line:** the verdict alone, on its own line after a blank line,
   exactly one of:
   - `✓ Safe to close`: no blocker, whatever Left holds
   - `✗ Not safe to close: <blockers, a few words each>`

   Reasons and checks behind the verdict go in Session or Left.
3. On my yes, close them in order; a follow-up I defer goes to the repo's
   `TODO.md`. Then reply again in step 2's shape.
