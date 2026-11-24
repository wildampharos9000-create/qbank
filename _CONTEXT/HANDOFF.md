# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** nobody
**Last updated:** 2026-11-24 21:30 by Claude Code

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): **batches 1–37 are complete**; bank is **24,539 cards** (23,789 CONFIRMED, 750 UNCHECKED).
  - Finished by Antigravity on 2026-11-24 (+1,032 cards total):
    - Batch 34 part 3 (`PIPE ALCO Book`, +223 cards -> 360 total; BOTH source stays in `To extract`).
    - Batch 35 (`Capote Mandawe Plant`, +252 cards; BOTH source stays in `To extract`).
    - Batch 37 Chunks 3–8 (`Faires Machine Design Solutions`, +557 cards -> 740 total across all 8 chunks; REVIEW source moved to `SOURCES\DONE\Textbooks\Textbooks\MDSP`).
  - Closing sequence ran clean: `qbank_lint.py` PASS (0 hard violations, 24,539 rows), `build-data.js` wrote 24,539 questions, `test-logic.js` and `test-ui.js` passed with only the known pre-existing failures in `OPEN.md`.

## Half-done (finish or undo this before starting anything else)
- Book maps are only partly done: Gemini answered "busy" (HTTP 503, its servers, not our limit) on 2026-11-24 evening. Read so far: Machine Design Reviewer 20 of 104 pages (more may have landed on the last retry), MACHINE DESIGN BOOK (Khurmi) 47 of 1,251, MD Elements 09 0 of 329. Run again later from `QBank App	ools` (the pieces already read are kept): `py gemini_parse.py "<pdf>" --map-only` for `SOURCES\To extract\For reading packs\MDSP\Machine Design Reviewer.pdf`, `SOURCES\To extract\_READ\converted\ALL REVIEWERS\MDSP\MD Elements 09.pptx.pdf`, `SOURCES\To extract\Reference books (from MD Reviewer)\MACHINE DESIGN BOOK.pdf`. `PIPE ALCO BOOK` is already fully mapped.
- Bank cards flagged as possibly wrong during Phase 3b, to settle with `answer-verification`: listed in `OPEN.md`.

## Next step
1. When the three maps finish: one `qbank-textbook` helper per book to spot-check and write `PLAN.md` (the helper now also names writing mode A or B and the drill-subject flag). Then `gemini_draft.py` first drafts and the Phase 3c writers, in curriculum order (`WRITING-LADDER.md`).
2. Wave B is done (see `DECISIONS.md` "Wave B", `logs\tools.md`). Optional leftovers are in `OPEN.md`.
3. `answer-verification` on the flagged disagreements; app fixes.

## Notes for the other tool
- 2026-11-24: (Claude Code) the vault course folders are flat now: `N.0 Course Overview` first, packs `N.1`, `N.2` ... straight in the course folder, no `Reading Packs` folder. Reviewers, drills (`.drill.json`) and drill copies go to `QBANK\QBank App\study\<course>\`, never into READINGS (John's rule; in DECISIONS.md and AGENTS-relevant skills).
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24: (Claude Code) John's Phase 3c rules and progress-update rule were saved to Claude memory and are in `DECISIONS.md`; those notes are cleared.
