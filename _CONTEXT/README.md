# _CONTEXT: the work record of the QBANK project

Everything done on this project is recorded here, so any new chat (or John) can see what exists, how it works and why it is that way. Started 2026-11-12; the older project docs were folded into the logs on that day.

## What is here

| File | Written by | What it holds |
|---|---|---|
| `STATE.md` | `QBank App\tools\context.py`, at the end of every sync | How things stand right now: bank count by group / status / type, app version, last sync, phone edits waiting, reading program and classifier status, vault counts, md5 of every app and tool file. Rewritten each time; never edit by hand. |
| `logs\auto-changes.md` | `context.py` | One dated entry for each sync in which an app or tool file, the bank count, the app version or the vault changed. Catches changes made outside a chat too. |
| `OPEN.md` | Claude | Everything open: bugs, things waiting on John, possible bank errors, unfinished work. An item is deleted when it is closed (and the closing is written in a log). |
| `DECISIONS.md` | Claude | Standing technical decisions and conventions (how the app, sync and data are meant to work). Changed only when a decision changes. |
| `logs\app.md` | Claude | App development: each change, files and md5s, version published, tests run and their result. |
| `logs\extraction.md` | Claude | Question extraction batches: source file, cards added, keys changed, skipped items, bank repairs, where it stopped. |
| `logs\tools.md` | Claude | PC programs: sync, reading program, classifier, batch files, folder moves, this record. |
| `logs\study-material.md` | Claude | Reading packs, reviewers, drills, primers. |
| `.state\snapshot.json` | `context.py` | What the last run saw (used to find changes). |

A copy of the summary is kept in the claude.ai project as `claude/START-HERE.md`, so a chat can start even when this PC is off.

## The routine for Claude

Start of a thread: read the project's `START-HERE.md`; if the PC is connected, read `STATE.md` (top part) and `OPEN.md`, and the log for the kind of work about to be done (only its last few entries).

End of every piece of work, before reporting back:
1. Append one entry to the matching log (template below). Several kinds of work = one entry in each log.
2. Update `OPEN.md` (add new items; delete closed ones).
3. Update `DECISIONS.md` if a standing decision was made or changed.
4. Update the project copy `claude/START-HERE.md` (bank count, latest app version, what is next, waiting on John).
4a. After extracting a source file or folder, move it to `QBANK\DONE` yourself (same path as under `To extract`; create folders as needed; move, never delete). John asked for this on 2026-11-13; do not ask him to do it.
5. Commit the edited files under `_CONTEXT` back to the PC and check their md5.

Log entry template:

```
## YYYY-MM-DD - short title
What: what was done, in plain words.
Why: the request or problem behind it.
Files: changed files with md5 (and where they were written: PC, GitHub).
Published: app version / commit, if any.
Checks: tests run and their result; what was not tested.
Left open: anything unfinished (also put in OPEN.md).
```

Rules: plain language, no shorthand; newest entry at the bottom; never rewrite an old entry (add a correction entry instead).
