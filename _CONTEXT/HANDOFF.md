# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** Antigravity (Gemini 4 Neon) — batches 34 part 3, 35, 37 chunks 3-4 (started 2026-11-24 18:29)
**Last updated:** 2026-11-24 18:33 by Antigravity

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): batches 1–33, 36, and 37 chunks 1–2 (Faires p1–240, +183 cards) added; bank is **23,507 cards**.
- Claude Code hit its usage limit at 18:28 mid-way through batch 34 part 3, batch 35, and batch 37 chunk 3. Antigravity took over and launched four `qbank-extractor` subagents on batch 34 part 3 (`alco-book`), batch 35 (`capote-plant`), and batch 37 chunks 3–4 (`faires-c3`, `faires-c4`).

## Half-done (finish or undo this before starting anything else)
- Running now (Antigravity):
  - Batch 34 part 3 (`scripts-2026-11-23-alco-book`, `cards3.json` had 165 cards + 75 `gt_items.json` from pages 103–174). Ignore `scripts-2026-11-23-alco-book2\cards.json` (duplicate of part b).
  - Batch 35 (`scripts-2026-11-24-capote-plant`, `items.json` had 318 items through scan p134/137; finishing p138–219 and live bank dedup).
  - Batch 37 chunk 3 (`scripts-2026-11-24-faires-c3`, PDF p241–360) and chunk 4 (`scripts-2026-11-24-faires-c4`, PDF p361–480).
- Bank cards that may be wrong, to settle with `answer-verification`: PIPE Bank 2058, 842, ALCO Problem Sets 68 (batch 34); MESL Day Problems 834, AERC Problem Sets 305 and 8 hole cards (batch 36, `disagree.txt` in `scripts-2026-11-24-capote-math`); MDSL ATM Bank 14 (Faires c1); MDSP IBONG 860, 861 (Faires c2).

## Next step
1. Apply finished batches 34 part 3, 35, and 37 chunks 3–4 one at a time via `py "QBank App\tools\finish_batch.py"`.
2. Finish batch 37 chunks 5–8 (Faires p481–962), then batch 38 (Cengel, 2,041 pages) in chunks.
3. Wave B before Phase 3c (`S4`, `S5`, `S10`, study-writer `S1`, plus extraction `S1`/`S6` prompt updates), then Phase 3c writers.

## Notes for the other tool
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24 (John's Phase 3c rules, save to Claude memory): (1) self-updating `_CONTEXT\CONTENT-TYPES.md` + two writing modes (Mode A textbook-anchored: preserve chapter spine & layer board review on top; Mode B fragment-assembled via `CONTENT-TYPES.md`); (2) Authority & Conflict-Flagging Rule (textbook/modern standard prevails on physics/math/tables, local laws/PRC definitions prevail on codes, genuine convention splits always flagged explicitly in prose + Solving Guide + Appendix B); (3) free `tools\topic_brief.py` scan + `## Board-Exam Solving Guide (Under 3 Minutes)` inside every quantitative pack & `drillbank/*.json` `solvingGuide` (Drill screen `Guide` button); (4) formula sheets stay inside packs (`Appendix A`, no standalone course sheets); (5) lesson drills (`.drill.json` + `.md`) active now ONLY for Machine Design 1, Machine Design 2, Power Plant Engineering, and Industrial Plant Engineering (paused elsewhere until next semester).
