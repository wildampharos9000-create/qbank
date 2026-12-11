# Antigravity Custom Subagents (Helpers)

These are the Antigravity custom subagent definitions (`QBank App/agents-antigravity/*.md`). They work in **both** `QBANK REMOTE` (Linux/cloud via `.agents/agents.json` in the `qbank` repo) and PC (Windows, synced into `Desktop\ME REVIEW\.agents\agents\` via `QBank App\tools\sync-antigravity-config.ps1`).

All project skills in `QBank App/skills/` are auto-discovered via `.agents/skills.json`.

The main session plans, decides disputed points, pulls outputs from `ME REVIEW/GEMINI-OUT/` when running in `QBANK REMOTE`, merges and applies changes to the bank, pushes every checkpoint to GitHub, and updates `_CONTEXT` and Notion. Helpers work in their own fresh context (`Workspace="inherit"`) and send back short reports.

| Helper | Model tier | Can delegate further? | Pipeline step | Cloud output (`QBANK REMOTE`) |
|---|---|---|---|---|
| `qbank-runner` | `flash_lite` | No (leaf worker) | lint, build, tests, audits, counts, log reading | nothing |
| `qbank-sorter` | `flash_lite` | Yes (`qbank-runner`, parallel `qbank-sorter`) | 1. sort waiting files (`gemini_parse.py --map-only`, PyMuPDF) | `_CONTEXT/cloud-results/sort/SORT.md` |
| `qbank-textbook` | `flash` | Yes (`qbank-textbook`, `research`, `qbank-runner`) | 1b. big mixed books (100-500+ pp): Gemini map, spot-check, `PLAN.md` | `_CONTEXT/cloud-results/_gemini/<book>/` |
| `qbank-mapper` | `flash` | Yes (parallel `qbank-mapper`, `qbank-runner`) | 2. map topics (`TOPIC OUTLINE.md`), topic-tagging decisions | `_CONTEXT/cloud-results/<job>/` |
| `qbank-coder` | `flash` | Yes (`qbank-runner`, `research`, parallel `qbank-coder`) | app and tool code changes + closing checks | app code, tests on branch |
| `study-writer` | `flash` | Yes (`qbank-runner`, `qbank-checker`, parallel `study-writer`) | 3b. reading packs + lesson drills (4 priority courses), `declauding` | `_CONTEXT/cloud-results/<job>/` (PC: `READINGS/`, `study/`) |
| `qbank-extractor` | `pro` | Yes (parallel `qbank-extractor`, `qbank-runner`) | 3a. extract/verify cards from source or `GEMINI-OUT/cards/` | `_CONTEXT/cloud-results/<job>/cards.json` |
| `qbank-checker` | `pro` | Yes (parallel `qbank-checker`, `qbank-runner`) | card verification (question first, then key), one 40-card page | `_CONTEXT/cloud-results/<job>/verdicts.txt` |

## Why these model tiers
- **`flash_lite`** (`qbank-runner`, `qbank-sorter`): cheap and fast for running scripts, counting, sorting, and boiling down long command output.
- **`flash`** (`qbank-textbook`, `qbank-mapper`, `qbank-coder`, `study-writer`): balanced workhorse for reading maps, tagging topics, writing code/tests, and drafting long reading packs with Python checks.
- **`pro`** (`qbank-extractor`, `qbank-checker`): highest reasoning accuracy reserved for work where a mistake could put a wrong answer into the question bank.

## Safety and delegation rules
- **Never write `MASTER Question Bank.xlsx` from a subagent.**
- **In `QBANK REMOTE`, never edit, move, or delete anything inside the mounted `ME REVIEW/` Drive folder.** Read from `ME REVIEW/` (including `ME REVIEW/GEMINI-OUT/`) and write only inside the cloned `qbank` repo.
- **Always use `Workspace="inherit"`.** Never use `branch` or `share` worktrees.
- **Never give two helpers the same file or work folder.**
- **Free tools first:** `gemini_parse.py` and `gemini_draft.py` use `GEMINI_API_KEY` (in `QBANK REMOTE` Environment variables) or `gemini-key.txt` (on PC) with daily safety caps.
- **Claude Code is retired (2026-12-08):** do not maintain `QBank App/agents/*.md` or `.claude/`.
