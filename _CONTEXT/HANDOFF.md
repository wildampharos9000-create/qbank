# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** nobody
**Roadmap for John (tick boxes here when a task is done):** Notion page "QBank Roadmap (where we are)" https://app.notion.com/p/4236a668464681f2962df94bee6e39e2
**Last updated:** 2026-11-26 01:42 by Antigravity (Gemini 4 Hydrogen Medium)

## Where things stopped
Read this section first; it is written so a fresh session needs no chat history.

**Done in the last two days (all recorded in `logs\` and `DECISIONS.md`):**
- **2026-11-26 cloud-verdicts pass finished:** Merged PR #7 (`1mgz2s`) and checked out `unchecked-pass/batch-3` (`e94b4c2`). Applied `key-check-v2` (steps 1 & 2; 1 quarantined), `text-fix` (174), `unchecked-pass` batches 1–7 (9, 1, 1, 56+1, 16, 10, 26), `sample-check` (3), and cleared redundant `Correction` on `PIPE|Ref Prob|99`. Bank is now **24,538 cards** (23,871 CONFIRMED, 639 UNCHECKED, 28 UNKNOWN). Updated `test-logic.js` and `test-ui.js` for the 28 `UNKNOWN` cards; `qbank_lint.py` (0 hard violations), `build-data.js`, `test-logic.js`, and `test-ui.js` all pass.
- Phase 3b card extraction is finished (batches 1-37, `PHASE3B-BATCHES.md`). Batch 38 (Cengel and Boles solution manual, 2,041 pages) was never started; it is not needed before Phase 3c.
- Wave A (bank tools) and **Wave B** (before Phase 3c) are done and tested: `SUGGESTIONS-2026-11-24.md`, `DECISIONS.md` section "Wave B", `logs\tools.md` entries of 2026-11-24 and 2026-11-25. In short: `reading-pack-builder` was slimmed (day mode, subject page, note tree, drill format and the poppler commands moved to its `references\`), `study-writer` no longer preloads `reviewer-builder`, extractor jobs are 30-50 pages with 2-3 helpers, `tools\sync-claude-config.ps1` copies skills and helpers to `C:\Users\mqrkd\.claude\` (`-DryRun`, `-Zip`).
- John's Phase 3c writing rules are wired into `reading-pack-builder`, `study-writer` and `qbank-textbook`, and live in `_CONTEXT\CONTENT-TYPES.md` and `DECISIONS.md`. In brief: Mode A (textbook-anchored) or Mode B (fragment-assembled); textbook/modern standard wins on physics, math and tables, Philippine laws and PRC definitions win on codes, real convention splits are always flagged (prose, Solving Guide, Appendix B); every quantitative pack has `## Board-Exam Solving Guide (Under 3 Minutes)` and mirrors it into `drillbank\<id>.json` `solvingGuide`; formula sheets stay inside the pack as Appendix A; lesson drills only for Machine Design 1, Machine Design 2, Power Plant Engineering and Industrial Plant Engineering. Run `tools\topic_brief.py` before drafting.
- The four sampled books are **fully mapped by Gemini, spot-checked by `qbank-textbook` helpers, and each has a `PLAN.md`** next to its `MAP.md` in `SOURCES\To extract\_READ\gemini\<book>\`:
  - `MACHINE DESIGN BOOK` (Khurmi, 1,251 pp): 29 writer jobs, all Mode A; this is the spine for Machine Design 1 and 2. Gemini label corrections are at the top of its plan. 2 optional extractor jobs (see Decision below).
  - `Machine Design Reviewer` (104 pp): 16 writer jobs, Mode B (layers onto Khurmi).
  - `MD Elements 09.pptx` (329 pp, flashcard glossary): 5 writer jobs, Mode B (materials glossary core, gear terms).
  - `PIPE ALCO BOOK` (225 pp, problems and solutions only): 20 writer jobs (17 stand-alone packs), Mode B; Power Plant and Industrial Plant Engineering material. Its pages 161-198 still need a look by the writer.
  - Gemini page-kind labels are unreliable for PIPE ALCO and parts of Khurmi; trust the corrections in each `PLAN.md`, not `MAP.md`.
- Khurmi map note: some 20-page pieces came back short from Gemini and were counted as done by `gemini_parse.py`. Workaround (also in `logs\tools.md`): move the piece file aside and rerun with `--pages-per-call 10 --pages A-B`, then run once without `--pages` to rebuild `MAP.md`. Set-aside files: `MACHINE DESIGN BOOK\chunks\_partial-2026-11-25\`.

## Half-done (finish or undo this before starting anything else)
- Nothing is running and nothing is half-written. No background jobs, no helpers, no unapplied card files.
- Saved and synced on 2026-11-25: `git-save.ps1` pushed the project files to GitHub, and the full sync (`QBank App\tools\sync.ps1`, the script `SYNC.bat` runs) finished OK (24,539 questions, manifest 20261125-173440; it said "only the build time changed; nothing uploaded", so the phone already had the Solving Guide button from an earlier sync). The "QBank Save Work" and "QBank Sync" jobs keep doing this every 30 minutes. Tip: `SYNC.bat` ends with `pause`, so in Code run `powershell -NoProfile -ExecutionPolicy Bypass -File "QBank App\tools\sync.ps1"` instead. Ask John before syncing.

## Files that exist only on this PC (not in Git, not on GitHub)
- Everything under `Desktop\ME REVIEW\SOURCES\`: the source books and decks, the Gemini reading output (`SOURCES\To extract\_READ\gemini\<book>\`: `MAP.md`, `map.json`, `chunks\`, `questions.json`) and the four book **`PLAN.md`** files. They are lost if this PC fails, unless John has linked `SOURCES` to Google Drive (he does that himself; ask him if it matters). The Git checkout is only `QBANK\`.
- Also outside Git: `_Archive\Old work files\scripts-*` (batch work files and `disagree.txt` lists), the workbook backups in `QBank App\backups`, and `QBANK\MASTER Question Bank.xlsx` itself (the app data in `QBANK` is rebuilt from it by the sync).
- Rule for a new session: do not assume a fresh clone or a worktree has these files. Work in the `main` checkout on this PC, and if a plan or map is needed, read it from `SOURCES\To extract\_READ\gemini\` there.

## Decision waiting on John
- Run the 2 optional Khurmi extractor jobs? About 650 chapter-end exercises with printed answers (E1: p45, about 320 items; E2: p50, about 330 items, in the Khurmi `PLAN.md`); the bank is thin on Khurmi topics; do the objective MCQs first. Textbook rule: only exercises with printed answers become cards; Khurmi's worked examples go into the packs, never into cards. If John says yes: one `qbank-extractor` per job, 30-50 pages each, 2-3 at a time, one result applied at a time with `finish_batch.py`.

## Next step
1. Start the working checks: read `START-HERE.md`, then `WRITING-LADDER.md`. The ladder (curriculum order) names **General Mathematics** as the next course with no packs, so Phase 3c writing starts there unless John names another lesson. For any course, ask `qbank-sorter` for its sources first. When the ladder reaches Machine Design 1 and 2, Power Plant Engineering or Industrial Plant Engineering, use the four `PLAN.md` files above (they already list jobs, modes, drill flags and conflict notes). Write with `study-writer` helpers, one per lesson, starting from `gemini_draft.py` drafts; each pack ends with its Appendix A; drills only for the four drill courses; save the finished pack in the vault (`READINGS\<group>\<course>\N.x ...md`) and the drill files in `QBank App\study\<course>\`; then `py QBank App\tools\writing_ladder.py` to rebuild the ladder.
2. In between: `verification` (renamed from answer-verification, see Notes for the other tool) on the bank cards flagged as possibly wrong (list in `OPEN.md`); optional leftovers in `OPEN.md` (classifier hint in `queue.py`, filler-phrase check in `pack_lint.py`, fix `gemini_parse.py` so a piece counts as read only when every page came back).
3. Keep the routine: log entry in `logs\`, trim `OPEN.md`, update this file and `START-HERE.md` before stopping.

## Setup for a new Claude session or Project (what carries over, what does not)
- The files carry over: this folder, `Desktop\ME REVIEW\CLAUDE.md`, the skills (`C:\Users\mqrkd\.claude\skills\`, master copies in `QBank App\skills\`) and the helpers (`C:\Users\mqrkd\.claude\agents\`, master copies in `QBank App\agents\`). If a skill or helper looks out of date, run `powershell -ExecutionPolicy Bypass -File "QBank App\tools\sync-claude-config.ps1"`.
- Chat memory does not carry over. The standing rules are in `DECISIONS.md`; John's progress rule is: during long jobs report overall progress as a bare percentage in 10% steps. John is not a developer: explain in plain words.
- Master workbook rules: one tool at a time, always from the `main` checkout, back it up first (`QBank App\backups`), and only the main session writes it.
- Tell John when a thread's work is done so he starts a new thread. Never open `publish-token.txt` or `gemini-key.txt`.
- Claude Projects (Beta) setup files live in `QBANK\_CONTEXT\claude-project-setup\`: `SETUP-GUIDE.md` (step-by-step), `PROJECT-INSTRUCTIONS.md` (paste into Project Instructions), and `PROJECT-REFERENCE.md` (optional static upload).


## Notes for the other tool
- 2026-11-25: (Antigravity) **`answer-verification` is now `verification`** (John's request). Claude: please save this to your memory as a standing rule and update memory notes that name `answer-verification` (e.g. `settle-conflicts-by-web-lookup.md`). What changed:
  - The skill does two jobs per card: (1) verify the question (complete, one reading, consistent, still current; name the reading or convention that decides the answer; repair or minimally reword a loose stem), then (2) verify the key against the question as settled.
  - The check method is open-ended: no fixed card types. Each card's check is built from what governs its answer; `skills\verification\references\check-kinds.md` is a starting list that grows when a new kind turns up.
  - **End goal (John):** a question item presents a question with a factual answer. When results conflict, that goal decides; a printed key is evidence, never the authority. The usual rules stay (own check per card, Python arithmetic, web lookup to settle conflicts, authority rule, UNCHECKED only when no source settles it).
  - New grades: `[checked; stem restored]`, `[checked; stem reworded to one reading]`, `[question defect]`; `apply_verdicts.py` now also accepts "reworded" / "clarified" for text changes. Scripts are unchanged otherwise.
  - Updated: `qbank-checker` helper, `card-builder`, `question-extraction` (+ `queue.py` comment), `README-INSTALL.md`, `agents\README.md`, `CLAUDE.md`, `AGENTS.md`, `DECISIONS.md`, `OPEN.md`, the two cloud prompts. Claude Code's copy: old `C:\Users\mqrkd\.claude\skills\answer-verification` moved to `_Archive\skills-before-2026-11-25\`, new copy installed with `sync-claude-config.ps1`. New `skills\verification.zip`; old zip archived. The Notion Skills page was renamed and rewritten (same page).
  - John still has to remove `answer-verification` from the Claude account (web/app) and upload `verification.zip` (steps in `README-INSTALL.md`).
- 2026-11-24: (Claude Code) the vault course folders are flat now: `N.0 Course Overview` first, packs `N.1`, `N.2` ... straight in the course folder, no `Reading Packs` folder. Reviewers, drills (`.drill.json`) and drill copies go to `QBANK\QBank App\study\<course>\`, never into READINGS (John's rule; in DECISIONS.md and AGENTS-relevant skills).
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24: (Claude Code) John's Phase 3c rules and progress-update rule were saved to Claude memory and are in `DECISIONS.md`; those notes are cleared.
