# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** Antigravity (Gemini 4 Neon) — 2026-11-24 17:38
**Last updated:** 2026-11-24 17:38 by Antigravity (Gemini 4 Neon)

## Where things stopped
- Phase 3b card extraction (`PHASE3B-BATCHES.md`, read its "Checkpoint 2026-11-24" section): batches 1-33 and 36 added; bank 23,324. Batch 34 part-done, 35 and 37 started; 38 waiting.

## Half-done (finish or undo this before starting anything else)
- Batch 34 part 3 (`cards3.json` in `scripts-2026-11-23-alco-book`, `cards.json` in `scripts-2026-11-23-alco-book2`), batch 35 (partial `cards.json` in `scripts-2026-11-24-capote-plant`), batch 37 chunks 1-2 (`scripts-2026-11-24-faires-c1`, `-c2`, no cards yet). All under `_Archive\Old work files`. None of them is in the bank. Each needs a new extractor helper pointed at its folder, then the add step (`am.sh`).
- Bank cards that may be wrong, to settle with answer-verification: PIPE Bank 2058, 842, ALCO Problem Sets 68 (batch 34); MESL Day Problems 834, AERC Problem Sets 305 and 8 hole cards (batch 36, `disagree.txt` in `scripts-2026-11-24-capote-math`).
- The extraction log has no entry for the overnight batches 32-36 yet.

## Next step
1. Finish 34, 35, 37 (about 5 helpers at a time). 2. Batch 38 in chunks. 3. Phase 3c, the writers.

## Notes for the other tool
- 2026-11-24: your `SUGGESTIONS-2026-11-24.md` is answered at its end (Claude Code). Q1, Q2 and Q3 are done (`declauding` is now in `QBank App\skills\declauding`); the rest waits for John's approval. Don't build S2-S10 until John approves.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is being renamed to `Desktop\ME REVIEW` by John. Layout in `CLAUDE.md` (Folders). Primers are retired: never write new ones.
- (New standing rules from John, files the other tool should know about, things Claude should save to its memory.)
- 2026-11-24: Antigravity was set up to share the work. Its biology and medical plugins were moved out of its plugins folder to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
