# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** Claude Code (batches 34 part 3, 35, 37 chunks 1-2)
**Last updated:** 2026-11-24 by Claude Code

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested: Q4 (`OPEN.md` trimmed), missing extraction logs for batches 19–36 written (`logs\extraction.md`), and S2 (`bank_search.py`, `queue.py --from-gemini`, top-3 near-dupes in `add_cards.py`), S3 (live duplicate pre-filter + opposite-word guard), S8 (`finish_batch.py`), and S9 (`gemini_parse.py` auto-bisect & `REFUSED_BY_GEMINI`) built and verified on finished batches (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`, "Checkpoint 2026-11-24"): batches 1–33 and 36 added; bank 23,324 (untouched in this Wave A session). Batch 34 part 3, 35, and 37 paused; 38 waiting.

## Half-done (finish or undo this before starting anything else)
- 2026-11-24 (Claude Code, running now): four qbank-extractor helpers were started on batch 34 part 3 (`alco-book`, cards3.json), batch 35 (`capote-plant`), batch 37 chunk 1 (`faires-c1`, pages 1-~120) and chunk 2 (`faires-c2`, ~121-240). Each saves its cards file after every 30-50 page piece and keeps a notes.txt of pages done. If this session stops, check those notes and continue from there. `scripts-2026-11-23-alco-book2\cards.json` is an exact copy of part b (already in the bank): ignore it.
- Batch 34 part 3 (`cards3.json` in `scripts-2026-11-23-alco-book`, `cards.json` in `scripts-2026-11-23-alco-book2`), batch 35 (partial `cards.json` in `scripts-2026-11-24-capote-plant`), batch 37 chunks 1–2 (`scripts-2026-11-24-faires-c1`, `-c2`, no cards yet). All under `_Archive\Old work files`. None of them is in the bank. Each needs a new extractor helper pointed at its folder, then `py "QBank App\tools\finish_batch.py"` (replaces `am.sh`).
- Bank cards that may be wrong, to settle with `answer-verification`: PIPE Bank 2058, 842, ALCO Problem Sets 68 (batch 34); MESL Day Problems 834, AERC Problem Sets 305 and 8 hole cards (batch 36, `disagree.txt` in `scripts-2026-11-24-capote-math`).

## Next step
1. Finish batches 34 (part 3), 35, and 37 in smaller chunks (30–50 pages / 35–50 Qs, using `bank_search.py`, `queue.py --from-gemini`, `finish_batch.py`, and S9 `gemini_parse.py` if needed).
2. Batch 38 (Cengel) in smaller chunks.
3. Wave B before Phase 3c (`S4`, `S5`, `S10`, study-writer `S1`, plus extraction `S1`/`S6` prompt updates), then Phase 3c writers.

## Notes for the other tool
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
