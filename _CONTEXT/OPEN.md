# Open items

Delete an item when it is closed, and say in the matching log how it was closed. Newest items at the bottom of each section.

## Waiting on John
- After the rename to `Desktop\ME REVIEW` (2026-11-24): open `READINGS` as the Obsidian vault (and remove the old `Desktop\Claude` vault from Obsidian's list), and relink `SOURCES` in Google Drive if it was linked.
- Phone feedback on batches B, C and D (published; not yet reviewed on the phone):
  - Library (batch B): year groups, bar icons, Pin, Edit names.
  - Drill (batch C): choices made without asking — Units and Dimensions under Physics for Engineers 1, Power Plant topics under Power Plant Design with Renewable Energy, degrees for trig, 1 to 500 problems, max 4 scratch pads, empty topics hidden.
  - Card browser (batch D): Options button + filter pills, single row column (due by default), Theory labelled MCQ in the app, Find and replace on selected cards only, no bulk Status edit.

## Pipeline run 1 (2026-11-19) & Workflow improvements
- Phase 3b card extraction (`_CONTEXT\PHASE3B-BATCHES.md`, "Checkpoint 2026-11-24"): batches 1-33 and 36 done (bank 23,324). Still open: batch 34 part 3 (`PIPE ALCO Book`), batch 35 (`Capote Plant`), batch 37 (`Faires` chunks 1-8), and batch 38 (`Cengel` chunks 1-10) in smaller 30-50 page chunks.
- Before Phase 3c (writing packs):
  - Full map for four sampled books: `MD Elements 09`, `Machine Design Reviewer`, `Khurmi's Machine Design`, `PIPE ALCO Book`.
  - Wave B of `SUGGESTIONS-2026-11-24.md` (approved by John 2026-11-24): `gemini_draft.py` `--mode textbook|fragments` (S5), `study-writer` S1/S5/Phase 3c-1 updates, `_CONTEXT\CONTENT-TYPES.md`, `tools\topic_brief.py`, and the Drill Solving Guide UI (`md1-keys` seeded) are done. Still to finish before Phase 3c: S4 (slim skill/agent files, keep drill format & card-builder rules), S10 (`sync-claude-config.ps1` with `-Zip`), plus extraction S1/S6 prompt updates.

## Cards still UNCHECKED & bank repairs
- Bank text/display repairs still open:
  - Lost degree signs (`59°` shown as `590`): only 6 cards fixed on 2026-11-15; whole bank not yet searched for more.
  - `PIPE|PIPE Bank 1-2399|778` (UNCHECKED, gas turbine size): option reads "100 to 200 mv" where the key says "mw"; fix option text and check key.
  - `PIPE|PIPE Bank 1-2399|3274` has options from a different question; quarantine next time.
  - `PIPE|Ref Prob|99` (Problem solving, no options): 18 cm answer recomputes to ~15.5 cm (needs R-12 table).
  - Misfiled: `AERC Day Exams 2 #107` is under Thread forms, belongs under Sheet-metal & press work.
  - `PIPE|PIPE PPE|6` (UNCHECKED) can be CONFIRMED: AERC Day stem adds "25 API", key C reproduces (612.9 kg/hr).
- Bank cards flagged as possibly wrong during Phase 3b (to settle with `answer-verification`, full details in each batch's `disagree.txt` under `_Archive\Old work files\`):
  - Wave 1-2 (`scripts-2026-11-20-we3`, `scripts-2026-11-21-refri221`, `scripts-2026-11-21-aerc-pipe`): IBONG PIPE 464 (lost minus sign on -20.5 C, key B not C), IBONG PIPE 24, 264, 932; MDSP IBONG 308; MDSL ATM Bank 207; PIPE 2HVAC 1 #16-18, card 1656, 150-ton condenser-water family; MESL Day Problems 486 (bank hole: no options or key).
  - Batches 26, 31, 32, 33 (`mdexam1-prob2`, `mdfound1-el14`, `mdel-multi`, `bluebook`): IBONG 1030, 1073, 1219, 1330, 1139, 1394, 1072, 1218, 1329 (+~15 more); MD Problems 3 #322; nut height (0.8d vs 0.7d) & short-column limit (80 vs 32); IBONG PIPE 464, 349, 66, 76, 73, 101, 8.
  - Batches 34 & 36 (`alco-book`, `capote-math`): PIPE Bank 2058, 842, 592, 1158, 1980, 399, 391, 1370, ALCO Problem Sets 22 & 68; MESL Day Problems 834, AERC Problem Sets 305, and 8 hole cards (MESL Day Problems 462, 463, 474, 485, 489, 115, 68, 69).
  - Batch 37 (`faires-c1`, `-c2`, `-c3`): MDSL ATM Bank 14; MDSP IBONG 860, 861; MD Problems 3 #371-374.
- UNCHECKED cards in the bank (723 total per `STATE.md`):
  - 577 older UNCHECKED after 2026-11-18 (mostly book/table values not online: PIPE Bank 1-2399 121, MD Terms Refresher 72, Machine Elements Past Board 47, MDSP IBONG 44, MESL Elements 35, PIPE 2HVAC 1 32, PIPE Elements 5/12/101 80, IBONG PIPE 25; includes AERC Day Exams 2 ADE-119/128/133/191, MD 500 Elements 10, MD Problems 3 13, RS1-83, RS2-21). Twin pairs still keyed differently: PIPE Bank 1611 vs 3194; MD Terms Refresher 79 vs Machine Elements Past Board 145; MDSL ATM Bank 202/210 vs 191.
  - Phase 3b UNCHECKED cards (letters filled): Weekly Exams 2/5/6/8/9, Refresher Sets 7/8/9/10, PSE 22.1 #18/#63, MDSP Screenshots #80, AERC Problem Sets (11), MD1 Mastery (2), plus Wave 2-3 UNCHECKED cards listed in `PHASE3B-BATCHES.md`.
- Big books remaining without full Gemini question copies (Capote Industrial Plant pages 41+, Faires, Cengel): run `gemini_parse.py` (now with S9 auto-bisect on refusals) within free daily limits, or read directly from PDF text/scans.

## App & tests
- Old test failures (none from Phase 3b; give to `qbank-coder` / `topic-tagging` in its own thread):
  - `test-logic.js`: "no question appears twice in outline tree" (25 older cards — 19 in `ME414 L5-L6 New Cards` and 6 in `PIPE Bank 1-2399` — carry two Gas turbine plants subtopics).
  - `test-ui.js`: "axis header shows the live total", "all 548 drill answers are well-formed", "editor shows Filed under pickers with the current subject area".
- Drill:
  - 13 remaining power plant lessons (9.1-9.10, 9.13-9.15) and other subjects still need formula lists + Easy/Average/Exam problems.
  - 178 generated problems (Units and Dimensions 116, Machine Design 1 62) have had no independent second check of their arithmetic; a few generated problems still offer fewer than 10 number sets.

## PC programs & housekeeping
- 13 cards have a subject area but no topic (`logs\tools.md` 2026-11-15): 8 were edited on the phone on 2026-11-12 (PIPE Bank 1-2399 #285, 544, 823, 1487, 1503, 1527, 2639, 2937 — leave unless John says so); 5 can be tagged any time (`MD Elements & MCQ #1`, `PIPE Bank #3142`, `IBONG PIPE #609`, `ALCO Problem Sets #86, 87`).
- `study-writer` helper has not yet run on a real pack (verify on first Phase 3c pack).
- Loose notes in `QBank App` (`CURRICULUM CROSS-REFERENCE.md`, `PHASE-2-DATA-MODEL-PLAN.md`, `GEMINI-SETUP.md`, `topic-check.json`) not grouped yet; `TOPIC RULES.json` is unused (archive when John agrees).
- Archived unique PIPE TUTOR study notes live in `_Archive\Vault tidy 2026-11-19\PROJECT\PIPE TUTOR` (restore any John wants back on the phone).
- Test repo `QBank-clone` is a frozen copy of 2026-11-18; decide whether to refresh or retire it.
- Hand-started `SYNC.bat` stopping an already-running background sync has not been exercised live yet.

## Study material
- Retired PIPE Week 1 primers (1.1-1.6) are in `_Archive\Vault reorganization 2026-11-24\Primers`; salvage their content into Thermodynamics 1 reading packs when written.
- `OJT` in `READINGS\Other Subjects` has no `semester` property; add one if John specifies the term.
- Machine Design 1 packs: arithmetic not independently second-checked yet; 2026-11-15 lesson diagrams not yet viewed in Obsidian or on the phone; 4 sections still lack a figure (14.3 sections 2, 9, 12; 14.7 section 9 — lint warnings only).
