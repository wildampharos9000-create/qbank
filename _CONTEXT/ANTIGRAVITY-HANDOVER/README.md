# Antigravity handover (written 2026-12-01 by Claude, at John's request)

John asked for a complete handover of the QBank project to Antigravity, so that Antigravity can carry on the work the way Claude did, with nothing left in Claude's head. This folder is that handover. It does not replace the live records (`HANDOFF.md`, `START-HERE.md`, `DECISIONS.md`, `OPEN.md`, the logs); it explains them, fills the gaps between them, and writes down the habits and memory that until now lived only in Claude's memory store.

## Read in this order

| # | File | What it gives you |
|---|---|---|
| 1 | `06-HOW-TO-WORK-LIKE-CLAUDE.md` | How to talk to John, how to decide, how to stay safe. Read this first even if you skip the rest. |
| 2 | `05-CURRENT-STATE.md` | Where the project is on 2026-12-01, what is half-done, what the PC must do first when it is back, what is waiting on John. |
| 3 | `01-ARCHITECTURE.md` | Where everything lives (PC, GitHub, Google Drive, Notion, phone) and how data moves between them. |
| 4 | `02-AUTOMATIONS-AND-SCRIPTS.md` | Every script and scheduled job: what it does, when it runs, how to run it, what it must never do. |
| 5 | `03-SKILLS-HELPERS-PLUGINS-PORTING.md` | The 7 skills, the 8 helpers, the plugins and connectors, and step-by-step porting to Antigravity (PC and cloud). |
| 6 | `04-DOMAIN-RULES.md` | The rules of the work itself: cards, verification, extraction, tagging, reading packs, drills, taxonomy. |
| 7 | `07-CLAUDE-MEMORY-EXPORT.md` | Everything Claude had saved in its own memory about John and the project, copied out so Antigravity has it too. |
| 8 | `PC-RULEBOOK-UPDATES.md` | Text to paste into the PC-only rulebook `Desktop\ME REVIEW\AGENTS.md` (it is not in Git, so it cannot be changed from here). |

## Where the truth lives when files disagree

1. What John says in the current conversation.
2. `DECISIONS.md` (standing rules, each with a date; the newer entry wins).
3. `HANDOFF.md` and the Notion roadmap for state.
4. The skill and helper files for method.
5. This folder, which is a snapshot of 2026-12-01 and will age. If it disagrees with a newer dated record, trust the newer record and fix this folder.

## Copies

- GitHub: `wildampharos9000-create/qbank`, folder `_CONTEXT/ANTIGRAVITY-HANDOVER/` (master copy).
- Google Drive: the same files in the folder `ANTIGRAVITY-HANDOVER (copy of GitHub, 2026-12-01)` at the top of the Drive copy of `ME REVIEW`. It sits outside `QBANK` on purpose: a Drive copy inside the Git checkout would clash with `git pull` on the PC. Once the PC has pulled `main`, the GitHub copy in `QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\` is the one to keep current; the Drive copy can be moved to `_Archive`.
