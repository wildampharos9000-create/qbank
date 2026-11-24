# START HERE

Every thread reads this first (one screen). Open other files only when the work needs them. Counts and versions are in `STATE.md`, which the sync rewrites; this file holds no numbers so it never goes stale.

## The two projects
- **Question Bank** (`QBANK`): the master workbook `MASTER Question Bank.xlsx`, the phone app (`QBank App`), the PC programs and the GitHub sync.
- **Study vault** (`READINGS`, reorganized 2026-11-24): Obsidian notes, later Notion; four group folders, each course with Reading Packs, Notes, Images, Reference. Tutor projects in `TUTORS`.

## How work flows (since 2026-11-19)
1. Identify: big files (100+ pages) vs small ones.
2. Organize: review / mixed / lesson. Big files are cut into equal chunks; small files of one kind and subject are batched together.
3. Map topics first (board exam mode PIPE / MESL / MDSP, plus undergrad year-and-semester mode), then extract cards and write notes.
4. Deliver: cards and drills in the app, notes in the vault, everything synced through GitHub.

Free tools first: Gemini (`tools\gemini_parse.py` for maps and question copies of books, photo folders and small PDFs; `tools\gemini_draft.py` for first drafts of notes) and the PC programs do the first pass (always within Gemini's free limits; the programs count the day's calls themselves), Sonnet helpers solve, check and finish, Haiku only runs and counts, the main session plans and writes the workbook. Batched jobs keep per-item checks. Writing: reading packs only until next semester.

## Where to look
| Need | File |
|---|---|
| Where the last session stopped (Claude or Antigravity) | `HANDOFF.md`: read it first |
| Standing rules | `DECISIONS.md` |
| Open to-dos (live items only) | `OPEN.md` |
| Which course gets packs next | `WRITING-LADDER.md` (rebuilt by `tools\writing_ladder.py`) |
| Plan for the current batches | `WORKFLOW-2026-11-19.md` (W1 to W6), `EDITS-2026-11-14.md` (A to G) |
| What was done and why | `logs\app.md`, `extraction.md`, `tools.md`, `study-material.md` |
| Helpers and skills | `QBank App\agents\README.md`, `QBank App\skills\README-INSTALL.md` |

## Current batches
- Workflow update: W1 (records), W2 (Gemini first), W3 (folder move: `Desktop\ME REVIEW\SOURCES`, `_Archive`) W4 (vault tidy: notes and their pictures only; one taxonomy pair) W5 (NEUST course names as labels in the outline, all four years) and W6 (writing ladder: reading packs only, in curriculum order, `WRITING-LADDER.md`; Markdown copy of each lesson drill) done 2026-11-19.
- Pipeline run 1 on everything in `SOURCES\To extract` (John, 2026-11-19: start again at Phase 1): `PIPELINE-RUN-2026-11-19.md`. Phase 1 and Phase 2 done (Phase 2 closed 2026-11-20 12:00: 139 CONFIRMED, 1 parked; results in `To extract\_READ\PHASE2.md`, looks in `QBank App\phase2-looks.json`). Phase 3a (topic map) done 2026-11-20: `To extract\_READ\MAP.md`, missing topics added to the outline. Now: Phase 3b, card extraction, 38 batches with progress marks in `PHASE3B-BATCHES.md` (21 of 38 batches done by 2026-11-22, bank 21,745; read its "Checkpoint 2026-11-22" section first: six batches to finish, then the MD decks, then the books); then 3c, writers. Nothing reaches an extractor or writer unless `phase2.py confirm` marks it CONFIRMED. Writing packs waits until the mapper is done so textbook chapters can feed them.
- Edit list of 2026-11-14: A to F done; waiting for John's feedback from the phone on B, C and D.

## Waiting on John
- Run `Desktop\RENAME TO ME REVIEW.bat` with Claude, Antigravity and Obsidian closed (renames `Desktop\Claude` to `Desktop\ME REVIEW`); then open `READINGS` as the Obsidian vault.
- `TUTORS\PIPE TUTOR` now holds only the tutor project's context file; its outputs are in `_Archive`. Obsidian may need a restart to drop its cached file list.
- Link `Desktop\ME REVIEW\SOURCES` to Google Drive yourself (your choice); new phone files should land in `SOURCES\INBOX`.
- Phone feedback on the Library, Drill and card browser screens.

## Keep this file current
At the end of each batch: update "Current batches" and "Waiting on John" here, trim `OPEN.md`, write the log entry.
