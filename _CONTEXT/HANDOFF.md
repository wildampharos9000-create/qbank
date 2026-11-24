# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** Antigravity (Gemini 4 Neon) — batch 37 chunks 5-8 (resumed 2026-11-24 20:20)
**Last updated:** 2026-11-24 20:20 by Antigravity

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): batches **1–36** and **37 chunks 1–4** (Faires p1–480) are all added; bank is **24,158 cards**.
  - Added by Antigravity today: Batch 34 part 3 (`PIPE ALCO Book`, +223 cards, bank 23,730), Batch 37 chunk 3 (`Faires`, +105 cards, bank 23,835), Batch 37 chunk 4 (`Faires`, +71 cards, bank 23,906), Batch 35 (`Capote Mandawe Plant`, +252 cards, bank 24,158).

## Half-done (finish or undo this before starting anything else)
- Running now (Antigravity, resumed after quota reset): Batch 37 chunks 5–8 (`scripts-2026-11-24-faires-c5`, `-c6`, `-c7`, `-c8`, PDF p481–962). Each already saved 2–3 pieces before the earlier quota hit and is finishing its remaining pages.
- Bank cards that may be wrong, to settle with `answer-verification`: listed in `OPEN.md` (includes Batch 34c, Batch 35, Batch 36, and Faires c1–c3 disagreements).

## Next step
1. Apply finished Batch 37 chunks 5–8 one at a time via `py "QBank App\tools\finish_batch.py"` (move Faires PDF to `SOURCES\DONE` on Chunk 8 since Faires is REVIEW).
2. Batch 38 (Cengel and Boles solution manual, 2,041 pages) in chunks.
3. Wave B before Phase 3c (`S4`, `S5`, `S10`, study-writer `S1`, plus extraction `S1`/`S6` prompt updates), then Phase 3c writers.

## Notes for the other tool
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24 (John's Phase 3c rules, save to Claude memory): (1) self-updating `_CONTEXT\CONTENT-TYPES.md` + two writing modes (Mode A textbook-anchored: preserve chapter spine & layer board review on top; Mode B fragment-assembled via `CONTENT-TYPES.md`); (2) Authority & Conflict-Flagging Rule (textbook/modern standard prevails on physics/math/tables, local laws/PRC definitions prevail on codes, genuine convention splits always flagged explicitly in prose + Solving Guide + Appendix B); (3) free `tools\topic_brief.py` scan + `## Board-Exam Solving Guide (Under 3 Minutes)` inside every quantitative pack & `drillbank/*.json` `solvingGuide` (Drill screen `Guide` button); (4) formula sheets stay inside packs (`Appendix A`, no standalone course sheets); (5) lesson drills (`.drill.json` + `.md`) active now ONLY for Machine Design 1, Machine Design 2, Power Plant Engineering, and Industrial Plant Engineering (paused elsewhere until next semester).
- 2026-11-24 (John's progress-update rule, save to Claude memory): during long jobs in one session, report overall session progress concisely in 10% increments (just the percentage done).
