# HANDOFF: where the last session stopped

Claude Code and Antigravity take turns on this project (rules in `Desktop\ME REVIEW\AGENTS.md` and `CLAUDE.md`). Whoever works keeps this file current, so the other can continue without the chat. Rewrite the sections below; do not let them grow into a log (history goes to `logs\`).

**Who is working now:** nobody
**Last updated:** 2026-11-25 by Claude Code

## Where things stopped
- Wave A of `SUGGESTIONS-2026-11-24.md` is complete and tested (`logs\tools.md`).
- Phase 3b card extraction (`PHASE3B-BATCHES.md`): **batches 1–37 are complete**; bank is **24,539 cards** (23,789 CONFIRMED, 750 UNCHECKED).
  - Finished by Antigravity on 2026-11-24 (+1,032 cards total):
    - Batch 34 part 3 (`PIPE ALCO Book`, +223 cards -> 360 total; BOTH source stays in `To extract`).
    - Batch 35 (`Capote Mandawe Plant`, +252 cards; BOTH source stays in `To extract`).
    - Batch 37 Chunks 3–8 (`Faires Machine Design Solutions`, +557 cards -> 740 total across all 8 chunks; REVIEW source moved to `SOURCES\DONE\Textbooks\Textbooks\MDSP`).
  - Closing sequence ran clean: `qbank_lint.py` PASS (0 hard violations, 24,539 rows), `build-data.js` wrote 24,539 questions, `test-logic.js` and `test-ui.js` passed with only the known pre-existing failures in `OPEN.md`.

## Half-done (finish or undo this before starting anything else)
- None running. The Gemini first-read maps of all four sampled books are complete (2026-11-25): Machine Design Reviewer 104/104, MD Elements 09 329/329, MACHINE DESIGN BOOK (Khurmi) 1,251/1,251, PIPE ALCO BOOK 225/225. Each is in `SOURCES\To extract\_READ\gemini\<book>\` (`MAP.md`, `map.json`). They are a first pass: `qbank-textbook` still has to spot-check each one and write its `PLAN.md`. Khurmi note: Gemini gave short answers on some 20-page pieces and the program counted them as done; those piece files are kept in `chunks\_partial-2026-11-25\` and the gaps were re-read in 10-page pieces. If a map ever shows NOT_READ pages again, move the piece file that covers them aside and rerun with `--pages-per-call 10 --pages A-B`, then rerun once without `--pages` to rebuild `MAP.md`.
- Bank cards flagged as possibly wrong during Phase 3b, to settle with `answer-verification`: listed in `OPEN.md`.

## Next step
1. One `qbank-textbook` helper per book (Machine Design Reviewer, MD Elements 09, Khurmi, PIPE ALCO): spot-check the map and write `PLAN.md` (the helper now also names writing mode A or B and the drill-subject flag). Then `gemini_draft.py` first drafts and the Phase 3c writers, in curriculum order (`WRITING-LADDER.md`).
2. Wave B is done (see `DECISIONS.md` "Wave B", `logs\tools.md`). Optional leftovers are in `OPEN.md`.
3. `answer-verification` on the flagged disagreements; app fixes.

## Notes for the other tool
- 2026-11-24: (Claude Code) the vault course folders are flat now: `N.0 Course Overview` first, packs `N.1`, `N.2` ... straight in the course folder, no `Reading Packs` folder. Reviewers, drills (`.drill.json`) and drill copies go to `QBANK\QBank App\study\<course>\`, never into READINGS (John's rule; in DECISIONS.md and AGENTS-relevant skills).
- 2026-11-24: `QBank App\skills\question-extraction\scripts\queue.py` and `QBank App\skills\card-builder\scripts\add_cards.py` were updated and copied to `C:\Users\mqrkd\.claude\skills\`. `QBank App/.cache/` was added to `QBANK\.gitignore`.
- 2026-11-24: (Claude Code) the two standing rules from the approved suggestions (opposite-word guard, targeted declauding edits) were saved to Claude memory and DECISIONS.md already has them; note cleared.
- 2026-11-24: the vault is now `READINGS` (was `PROJECT`), tutors are in `TUTORS`, and the workspace folder is `Desktop\ME REVIEW`. Primers are retired: never write new ones.
- 2026-11-24: Antigravity's biology and medical plugins were moved out to `C:\Users\mqrkd\.gemini\plugins-removed-2026-11-24`.
- 2026-11-24: (Claude Code) John's Phase 3c rules and progress-update rule were saved to Claude memory and are in `DECISIONS.md`; those notes are cleared.
