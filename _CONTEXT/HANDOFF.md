# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** nobody
**Last updated:** 2026-11-24 20:46 by Antigravity (Gemini 4 Neon)

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): **batches 1–37 are complete**; bank is **24,539 cards** (23,789 CONFIRMED, 750 UNCHECKED).
  - Finished by Antigravity on 2026-11-24 (+1,032 cards total):
    - Batch 34 part 3 (`PIPE ALCO Book`, +223 cards -> 360 total; BOTH source stays in `To extract`).
    - Batch 35 (`Capote Mandawe Plant`, +252 cards; BOTH source stays in `To extract`).
    - Batch 37 Chunks 3–8 (`Faires Machine Design Solutions`, +557 cards -> 740 total across all 8 chunks; REVIEW source moved to `SOURCES\DONE\Textbooks\Textbooks\MDSP`).
  - Closing sequence ran clean: `qbank_lint.py` PASS (0 hard violations, 24,539 rows), `build-data.js` wrote 24,539 questions, `test-logic.js` and `test-ui.js` passed with only the known pre-existing failures in `OPEN.md`.

## Half-done (finish or undo this before starting anything else)
- None (no running helpers or unadded card files).
- Bank cards flagged as possibly wrong during Phase 3b, to settle with `answer-verification`: listed in `OPEN.md` (including Batch 34c, Batch 35, Batch 36, and Faires c1–c3 disagreements).

## Next step
1. **Wave B** before Phase 3c (`S4`, `S5`, `S10`, study-writer `S1`, plus extraction `S1`/`S6` prompt updates, and wiring John's 2026-11-24 Phase 3c rules below into the writer skills/helpers).
2. **Full map for the 4 sampled books** (`MD Elements 09`, `Machine Design Reviewer`, `Khurmi's Machine Design`, `PIPE ALCO Book` — in `OPEN.md`).
3. **Phase 3c writers** (reading packs in curriculum order) + remaining app/bank work (`answer-verification` on flagged disagreements, app fixes).

## Notes for the other tool
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24 (John's Phase 3c rules, save to Claude memory): (1) self-updating `_CONTEXT\CONTENT-TYPES.md` + two writing modes (Mode A textbook-anchored: preserve chapter spine & layer board review on top; Mode B fragment-assembled via `CONTENT-TYPES.md`); (2) Authority & Conflict-Flagging Rule (textbook/modern standard prevails on physics/math/tables, local laws/PRC definitions prevail on codes, genuine convention splits always flagged explicitly in prose + Solving Guide + Appendix B); (3) free `tools\topic_brief.py` scan + `## Board-Exam Solving Guide (Under 3 Minutes)` inside every quantitative pack & `drillbank/*.json` `solvingGuide` (Drill screen `Guide` button); (4) formula sheets stay inside packs (`Appendix A`, no standalone course sheets); (5) lesson drills (`.drill.json` + `.md`) active now ONLY for Machine Design 1, Machine Design 2, Power Plant Engineering, and Industrial Plant Engineering (paused elsewhere until next semester).
- 2026-11-24 (John's progress-update rule, save to Claude memory): during long jobs in one session, report overall session progress concisely in 10% increments (just the percentage done).
- 2026-11-24 (John's non-priority rule, save to Claude memory): deferred non-priority jobs are filed in `QBANK\_CONTEXT\Non-Priority\NON-PRIORITY-JOBS.md` (Phase 3b is closed at batches 1–37). Do NOT mention or suggest anything in `Non-Priority\` in any conversation until the app is finished.
