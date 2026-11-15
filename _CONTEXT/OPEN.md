# Open items

Delete an item when it is closed, and say in the matching log how it was closed. Newest items at the bottom of each section.

## Waiting on John
- LOOKSFAM: each file needs a decision (bank real questions, skip gibberish).
- `To extract\PIPE Reviewer\IPE\PtPx`: not opened yet; problem set or lesson?
- Drill screen (batch C, overnight): defaults taken without asking are listed under "Edit list of 2026-11-14" below (where the three old subjects now sit, degrees for trig, 1 to 500 problems, four scratch pads, hidden empty topics).
- Bank key repair batch done 2026-11-15 (see logs/extraction.md). Still open, all UNCHECKED with the letter kept; need a source or John's call:
  - PIPE Bank 1-2399 #539 (first law, closed system): this deck keys kinetic energy, ATM E557 keys another option.
  - MD Elements & MCQ #57 (sprocket ratio): 8 times here, 10 times in MD TERMS 1-500 #324.
  - MDSP IBONG #931 (punch 3 in hole, 1/4 in plate): key 45 tons; handbook rule D x t x 80 gives 60 tons.
  - MDSP IBONG #876 (band brake): stem lost the kW; key 4.24 kN needs 50 kW.
  - MDSL ATM Bank #72 (key, force to remove shaft): 30.55 kN counts both key faces; one face gives 15.28 kN.
  - Brass cutting speed: MDSP IBONG #719 keys 60 m/min, MD Elements & MCQ #224 keys 40 m/min.
  - PIPE Bank 1-2399 #2559: options restored from clock times to scales (1:200, 1:500, 1:1000, 1:100); keyed 1:200 not checked against the Mechanical Code.
  - Lost degree signs (59° shown as 590): only the 6 listed cards were fixed; the whole bank has not been searched for more. (Ratios shown as clock times: whole bank searched, all 5 fixed.)
  - New AERC Day Exams 2 cards UNCHECKED (key rests on an assumption): ADE-52, 119, 128, 133, 191, 194, 233 (brake force direction not stated), 251 (clutch type not stated; uniform wear assumed). Photos 218 and 221 skipped (handbook table needed; no data printed).

## Edit list of 2026-11-14 (app screens, skills, reading packs)
- John's list and its split into batches A to G are in `_CONTEXT\EDITS-2026-11-14.md`. One batch per thread; tick the batch there when done. Batch A done 2026-11-14.
- Batch B (Library screen) done 2026-11-15. Waiting for John's feedback from the phone (year groups, bar icons, Pin, Edit names).
- Batch C (Drill screen) done 2026-11-15 (overnight run). Published 20261115-060023 by the 06:00 sync. Not yet seen in a browser or on the phone.
- Batch C, choices made without John (say if any should change): Units and Dimensions topics are listed under Physics for Engineers 1 and Power Plant Engineering topics under Power Plant Design with Renewable Energy (taken from their bank entries); trig keys work in degrees; a round can have 1 to 500 problems; at most four scratch pads; topics with nothing at the chosen level are hidden, not greyed.
- Batch D (card browser) done 2026-11-15 (overnight run). Published 20261115-103022 by the 10:30 sync. Next: F at 15:00. Not yet seen in a browser or on the phone.
- Batch D, choices made without John (say if any should change): the filters (subject area, topic, card type, answer status, flag colour, source file, duplicates) sit behind one Options button beside the search box, and what is in use shows as removable pills; the old subject and topic boxes are gone from the screen. Each row shows one chosen column (due by default). "Theory" cards are labelled MCQ everywhere in the app; the workbook still says Theory. Find and replace works on selected cards only, never on the whole bank at once. Answer status cannot be changed in bulk (to keep checked keys safe).
- Batch A was not pushed to GitHub from the chat (attaching the repo was refused). Check after the next background sync that the phone shows the new bottom bar (Today, Library, Review, Drill, Cards) and that `sync\last-sync.log` shows "Reviewer notes: N (M from ...PIPE TUTOR)".
- Batch E done 2026-11-15 (E1 writing skills, E2 bank skills). For John: on the Claude account, remove the July question-extraction, answer-verification and topic-tagging and upload the three new zips from `QBank App\skills` (steps in its README-INSTALL.md).
- E2 skills tested on copies only; not yet used on a real batch. The first real extraction (for example REFRESHER SET 6: 51 new questions, 6 look like same-numbers duplicates) is the first full run; note there anything the scripts get wrong.
- Batch F done 2026-11-15 (overnight run): 6 sentences reworded in 5 Machine Design 1 and Power Plant packs; F2 report written. Batch G (self-updating project) stays open; it is done a little in every batch.
- Batch A, waiting for John's feedback from the phone: the Review tab lists every note in PIPE TUTOR (reading packs, formula sheets, drill sets written as notes, a problem set solution). If some kinds should not be there, say which.

## Extraction still to do (order suggested 2026-11-12)
1. Photo sets next (AERC DAY EXAMS done 2026-11-13: 226 new of 262; MD 500 ELEMENTS done 2026-11-13: 59 new of 502; MD Problems 3 done 2026-11-13; REFRESHER SET 1 done 2026-11-13: 47 new of 100; REFRESHER SET 2 done 2026-11-13: 38 new of 100).
2. Photo sets: MIXED\REFRESHERS (SET 6 to SET 12 left (SET 5 done 2026-11-13: 33 new of 100), no keys; SET 4 done 2026-11-13: 44 new of 100; SET 1 repeated ALCO PIPE Refresher heavily), WEEKLY EXAMS (WEEKLY EXAM 1 done 2026-11-13; EXAM 2 to 10 left, about 540 photos, no keys), AERC Day Exams (228), AERC Problem Sets (137), MD Foundation 1 (112), REFRI problem set (100), MD Problems 2 (89), Elements 14/11 (33/28), quiz screenshots (25), small ones.
- MD Elements 01 after slide 712 (`el01next.py 712 100`; 93 cards done).
- Decks the reading program cannot read: MD Elements 01/05/07/09 (keys are animations), Elements 06/08 and Hard Terms 1-3 (old .ppt).
- Note: the reading program's "new" count includes many reworded bank cards; real new is probably 2,000-2,500.

- MD Exam 3: 69 new cards on sheet "Machine Elements Past Board" are UNCHECKED (reviewer-only table values and rules); list in `logs\extraction.md` 2026-11-12.
- MD Terms Refresher (2026-11-12): 68 new cards on sheet "MD Terms Refresher" are UNCHECKED (reviewer-only values); list in `logs\extraction.md`.
- MD TERMS 1-500 (2026-11-13): 51 new cards (MD Terms Refresher #439-588) are UNCHECKED; list in `logs\extraction.md`.
- The closing sequence (lint, build, tests) was not run from the chat for MD Exam 3, TERMS REFRESHER or MD TERMS 1-500 (no shell on the PC); the background sync builds the app data. Not run for MD Problems 3 either. Check after the next sync that the bank shows 20,283 cards.
- Moved to DONE 2026-11-13 (by Claude): MD Exam 3.pdf, TERMS REFRESHER folder, MD Problems 3.pdf, MD 500 ELEMENTS.pdf (now under DONE\ALL REVIEWERS\MDSP), REFRESHER SET 1 and SET 2 (now under DONE\ALL REVIEWERS\MIXED\REFRESHERS).
- STANDING RULE (John, 2026-11-13): after extracting a source file or folder, Claude moves it to QBANK\DONE itself, mirroring its path under To extract (create the folders as needed; move, never delete). John is not asked to do it.
- MD 500 ELEMENTS (2026-11-13): 10 new cards (sheet "MD 500 Elements") are UNCHECKED; list in `logs\extraction.md`. Lint/build/tests not run from the chat.
- MD Problems 3 (2026-11-13): 21 new cards (sheet "MD Problems 3") are UNCHECKED; list in `logs\extraction.md`.
- REFRESHER SET 2 (2026-11-13): 1 new card (sheet "Refresher Set 2", RS2-21) is UNCHECKED. Lint/build/tests not run from the chat; check after the next sync that the bank shows 20,368 cards.
- REFRESHER SET 1 (2026-11-13): 2 new cards (sheet "Refresher Set 1", RS1-54 and RS1-83) are UNCHECKED. Lint/build/tests not run from the chat; check after the next sync that the bank shows 20,330 cards.
- REFRESHER SET 3 (2026-11-13): 43 new cards (sheet "Refresher Set 3", CardID <group>|Refresher Set 3|1-43) all CONFIRMED (own solutions); 57 skipped as same-numbers duplicates. Bank 20,411 cards; check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\REFRESHERS\REFRESHER SET 3.
- WEEKLY EXAM 1 (2026-11-13): 82 new cards (sheet "Weekly Exam 1", CardID MESL|Weekly Exam 1|1-82) all CONFIRMED (own solutions); 3 skipped as same-numbers duplicates (WE1-59, 68, 85). Bank 20,493 cards (md5 8a780d98bc505789b64e1aa00d6d8717); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\WEEKLY EXAMS\WEEKLY EXAM 1. Backup: QBank App\backups\master-pre-we1-20261113.xlsx.
- WEEKLY EXAM 1 judgement calls: #67 keyed population SD 1.63 (sample SD 2.0 not offered); #15 option C printed '5i + 2k + 3k', corrected to 5i + 2j + 3k; #47 question reworded to ask seats per row before the change (30); #75 keyed $4.66 (exact 4.667); #19 keyed Infinity.

- REFRESHER SET 4 (2026-11-13): 44 new cards (sheet "Refresher Set 4", CardID PIPE|Refresher Set 4|1-44) all CONFIRMED (own solutions); 56 skipped as same-numbers duplicates. Bank now 20,537 cards together with WEEKLY EXAM 1 (82 cards, other thread); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\REFRESHERS\REFRESHER SET 4.
- REFRESHER SET 4 RS4-40 has a rewritten option C (13.71, no printed option was correct).

- REFRESHER SET 5 (2026-11-13): 33 new cards (sheet "Refresher Set 5") all CONFIRMED (own solutions); 67 skipped as same-numbers duplicates. Bank 20,796 cards (md5 ec0524bbc9adb6a31687f6584acaab12); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\REFRESHERS\REFRESHER SET 5. RS5-66 option D rewritten (0.05 m3/s). Source misprints seen on photos 58 (hg at 23 C) and 62 (cv 0.1786); bank cards AERC Day Exams #349 and More Practice Solving #133 unchanged.

## App
- Old test failures: test-ui (axis header live total, drill answers well-formed, editor "Filed under", sync upload crash at the end); test-logic (one card counted twice in the outline).
- Tests not yet run since the classifier changed 15,512 card types on the PC (2026-11-12 18:56; now about 7,400 problem-solving cards).
- Drill tab: waiting for John's feedback from the phone (batch C changed it again on 2026-11-15). test-ui.js now checks the Drill tab, set editor and solving screen.
- Drill: a few generated problems still give fewer than 10 different number sets (they draw from fixed lists of standard sizes); widen those lists by hand if they feel repetitive.
- Drill topics still to write (formula list + Easy/Average/Exam problems): the other 13 power plant lessons (9.1 to 9.10, 9.13 to 9.15), then other subjects. Until then those topics offer the Difficult level only (bank problems).
- Drill: the 178 new problems (Units and Dimensions 116, Machine Design 1 62) have had no independent second check of their arithmetic.
- Drill: the `drillbank` folder is on the PC only (GitHub gets the built `app/www/data/drillbank.json`).

## PC programs
- test-ui.js runs on the PC with `buildtools\node\node.exe --experimental-require-module tools\test-ui.js` (Node 22.11 needs the flag for jsdom). A newer Node (22.12 or later) would make the flag unnecessary.
- Workflow split (2026-11-15): sync, save and reader tasks tested OK. Not yet seen: a hand-started SYNC.bat stopping a running sync; and `sync\last-read.log` moving past "MD Problems 2.pptx" (set aside after two cut-off runs).
- Loose outline and log files in `QBANK` and `QBank App` still to be grouped into one folder; do it with the skills batch, because the skills read them by path.
- The 7 (not 10) PIPE TUTOR notes listed on Review: not checked which three were left out.
- GitHub connector in Claude Code cannot see `qbank` (404); Git with the token file works.
- Classifier in the sync (2026-11-14): sure card types are now written by every sync. Not yet seen changing a card (none were due); check `sync\last-sync.log` after new cards are added. Topic and subtopic suggestions: all decided by Claude on 2026-11-15.
- 13 cards have a subject area but no topic (Thermodynamics 1: 5, Thermodynamics 2: 6, Fluid Mechanics: 1, Machine Elements: 1; ids in logs/tools.md 2026-11-15). Were these left blank on purpose in the app? If not, Claude can tag them. Found 2026-11-15 (E2): 8 of them were edited on the phone on 2026-11-12 (PIPE Bank 1-2399 #285, 544, 823, 1487, 1503, 1527, 2639, 2937), so the topic-tagging skill will not move them unless John says so; the other 5 (MD Elements & MCQ #1, PIPE Bank #3142, IBONG PIPE #609, ALCO Problem Sets #86, 87) can be tagged any time.
- Outline: lines added by outline_sync carry a comment and sit at the end of their topic; reorder them by hand if wanted.
- A topic that is wrong for a whole family of similar cards is not caught by the classifier.
- The PowerShell changes of 2026-11-12 (batch files, progress bars, sync step for the work record) have not been seen running in a chat; check `sync\last-sync.log` after the next background sync.

## Study material
- Machine Design 1 packs: no independent second check of the arithmetic yet. Lesson diagrams added 2026-11-15 (see logs/study-material.md); not yet looked at in Obsidian or on the phone. 14.3 (5 sections) and 14.7 (2 sections) still have sections with no figure; a redrawn figure could be added there if wanted.
- MD One Night Reading Pack (2026-11-15): now has 44 figures reused from the 14.x packs and 40 quick-fact boxes. Still open: 16 sections with no matching lesson figure (A3, A7, A8, B4, B6, B7, B8, C3, C5 to C9, E2, E6, E9; would need redrawing from Khurmi Ch. 4 to 6 and 14), and 5 `pack_lint.py` errors from its older layout (no `[!abstract]` overview, no folded self-checks, formula sheet, errata and self-check in Part F instead of Appendices A to C). Fixing the layout means restructuring the pack: John's call.
- 14.3 sections 2, 9 and 12 and 14.7 section 9 still have no figure (lint warnings only); 14.3 section 12 was marked worth drawing (solid and hollow cross-sections), but 14.3-02 already shows hollow against solid in section 3.
