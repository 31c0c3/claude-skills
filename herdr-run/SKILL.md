---
name: herdr-run
description: Inside Herdr (HERDR_ENV=1): the user watching your commands live in the right pane (herdr-mirror), or Claude in a new tab or split (a reviewer). Load it before the full herdr skill, which covers the rest.
---

# Herdr run

## Commands mirrored in the right pane

```sh
herdr-mirror commands on    # the user closed it and asks for it back
herdr-mirror commands off   # the user asks to stop
```

The `commands` pane right of yours shows each Bash command you run, live, with its output and `exit N` on failure. A `SessionStart` hook in `~/.claude/settings.json` opens it when a Claude session starts or resumes in Herdr; `/clear` and compaction leave a closed pane closed. Run commands as plain Bash calls: the mirror is automatic.

- The pane is narrow: one step per call.
- A script you write for the pane prints a short line before each slow step (`flush=True` in Python), so the user sees it working, and one item per line to fit the pane, addresses in full. A filter piped after it flushes per line too, as `grep --line-buffered`.

## Claude in a new tab or split

```sh
herdr-agent <label> '<prompt>' [--split] [--send]
```

Opens a tab labelled `<label>` in your workspace, or with `--split` a pane right of yours, starts Claude there and types the prompt into its input box unsent; the user reviews it and presses Enter. Returns with the pane id once Claude is up, in a few seconds. `--send` is for when the user asks for the agent to start working: Claude starts with the prompt already submitted, and the call returns at once.

Once the user has started it, check on it with `herdr agent read <pane-id> --source visible`; close it with `herdr pane close <pane-id>` when the user asks.

## Anything else

Sessions, workspaces, renames, moving panes, driving an existing agent: load the full `herdr` skill.

## Editing the scripts

`herdr-agent` lives in `~/Library/Mobile Documents/com~apple~CloudDocs/Productivity/`, symlinked from `~/.local/bin/`, so an edit there is live at once. `herdr-mirror` is edited here, in `herdr-run/herdr-mirror`, then checked with `zsh -n` (every Bash call goes through it) and installed with `install -m 755 herdr-run/herdr-mirror ~/.local/bin/herdr-mirror`. The installed one is a copy, not a symlink: a session working in `claude-tooling` can write here, and Claude Code ignores a shell prefix that resolves into a directory the session can write.
