# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** nobody
**Last updated:** 2026-11-24 by Claude Code (Opus 5.5)

## Where things stopped
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): 33 of 38 batches added. Batch 34 (PIPE ALCO Book) is part-done: 53 cards added; the rest of its candidates are in `cards2.json` in `_Archive\Old work files\scripts-2026-11-23-alco-book` (PDF pages 101-120 and 161-174 not read yet). Batches 35-38 (the big books) are waiting.

## Half-done (finish or undo this before starting anything else)
- Batch 34: `cards2.json` has not been checked or added. Check it the way `qbank-extractor` says, then add it with the add step in the "Checkpoint" section of `PHASE3B-BATCHES.md`.
- Three bank cards that may be wrong, from batch 34: PIPE Bank 2058, PIPE Bank 842, ALCO Problem Sets 68 (`disagree.txt` in the same folder). Settle them with the answer-verification skill.

## Next step
1. Finish batch 34 (above).
2. Batches 35-38, books, in equal chunks (`PHASE3B-BATCHES.md`, Wave 3).
3. Then Phase 3c, the writers.

## Notes for the other tool
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is being renamed to `Desktop\ME REVIEW` by John. Layout in `CLAUDE.md` (Folders). Primers are retired: never write new ones.
- (New standing rules from John, files the other tool should know about, things Claude should save to its memory.)
- 2026-11-24: Antigravity was set up to share the work. Its biology and medical plugins were moved out of its plugins folder to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
