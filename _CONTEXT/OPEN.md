# Open items

Delete an item when it is closed, and say in the matching log how it was closed. Newest items at the bottom of each section.

## Waiting on John
- LOOKSFAM: each file needs a decision (bank real questions, skip gibberish).
- `To extract\PIPE Reviewer\IPE\PtPx`: not opened yet; problem set or lesson?
- Possible bank errors found, not changed:
  - AERC Day Exams #180 (geothermal 52 MW): key 3176.5 kg/s, the method gives about 2545.
  - IBONG PIPE #98 (foundation 12x14x15 ft): ATM copy says 16 ft, which fits 598 sacks.
  - PIPE Bank #539 vs ATM E557 (kinetic energy in the closed-system first law): opposite answers.
  - Ref Prob #130 (17.94 kW): already flagged in its Basis.
  - MDSP IBONG #931 (punch 3 in hole in 1/4 in plate): key 45 tons, D x t x 80 rule gives 60 tons.
  - MDSP IBONG #876 (band brake): key 4.24 kN, 60 kW at 250 rpm on a 900 mm drum gives 5.09 kN.
  - MDSP IBONG #1126 (chain sprocket): key 291.66 lb is the input-side force; output with 85% efficiency is 248 lb.
  - MESL 5 #32: prints 42,200 psi; Exam 2 copy has 42,000 psi, which gives option D exactly.
  - MD Elements & MCQ #322 (tapered shanks): key "shank will not turn" vs ATM, MD Exam 3 and MD 500 ELEMENTS "forced out with a drift" (three sources now key B).
  - AERC Problem Sets #785: satellite 7985 m/s is not among the options.
  - MD Elements & MCQ #808 (stainless chromium): CONFIRMED with 0.08 (8%); about 11% is right and its option 0.011 looks like a misprint of 0.11. Recommend: fix option to 0.11 and key it.
  - MD Elements & MCQ #209 (ornaments are cast by): keyed gravity casting; pressed (Corthias) casting fits better.
  - PME Code MD #71 (flatness to ten-thousandths of a cm): keyed planimeter, which measures area; an optical flat is the right tool (not among its options).
  - Machine Elements Past Board #289 (alloy materials for metal-working tools): keyed high carbon steel; vanadium, chromium, molybdenum fits the wording better.
  - Sources disagree: MD Elements & MCQ #57 sprocket ratio 8 times vs MD TERMS 1-500 #324 10 times; MD Terms Refresher #212 weld stress relief by normalizing vs MD TERMS 1-500 #352 tempering.
  - MD Elements & MCQ #208: 'load pipes' typo for lead pipes.
  - From MD 500 ELEMENTS (2026-11-13): display faults in bank text: MD Elements & MCQ #427 and #368 show 3:2 as 03:02:00 (options too); lost degree signs on MDSP IBONG #692 (590), #734 and E&MCQ #382 (900 and 450), #749 (47.50), #757 (10 for 1 deg), E&MCQ #386 (600). Recommend a repair pass.
  - MDSP IBONG #710 (lengthening a bar keyed upsetting; it is drawing out, not among its options), #774 (gauge-block question carries the wheel-glazing options), #787 (belt creep keyed Feeler gauge; all options are gauges), MD Elements & MCQ #257 (knurling keyed chamfering). Recommend quarantine or rewrite; correct twins exist (E&MCQ #525, #514, #941).
  - Cutting speed of brass: MDSP IBONG #719 keys 60 m/min, MD Elements & MCQ #224 keys 40 m/min; MD 500 ELEMENTS also keys 40.
  - From MD Problems 3 (2026-11-13): Feb 2020 Board Exam #44 keyed 23.6 mm, computed circular pitch 23.94 mm; MDSP IBONG #40 keyed 7660 N, computed 7958 N; MESL Day Problems #1962 keyed 100 m/s^2, computed 102; MDSP IBONG #390 answer shows 1341, computed stress area 0.1134 in^2.
  - From REFRESHER SET 1 (2026-11-13): MDSP IBONG #356 (flat key, UNCHECKED) prints 20 MPa; REFRESHER SET 1 #99 prints 200 MPa, which gives its keyed 31.83 mm. Recommend: change to 200 MPa and confirm. IBONG PIPE #109 (449.42 F, straight line) and ALCO PIPE Refresher #182 (286.7 F, steam table) are the same boiling-point problem keyed differently; pick one treatment. IBONG PIPE #14 and #811 (UNCHECKED) key 106.33 x 10^6 dynes; the force is 1.063 x 10^9 dynes.
  - From REFRESHER SET 2 (2026-11-13): IBONG PIPE #96 (chimney gas pressure, R printed 0.267, keyed 98 kPa; with R = 0.287 the answer is 117 kPa, RS2-28 added). IBONG PIPE #142 (can under water): stem cut off and key printed as 12.12 cm; should be 2.12 cm (RS2-60 added as the complete version). IBONG PIPE #47 and #50 (UNCHECKED) are truncated stems of the problems now on RS2-34 and RS2-37; consider quarantining them.
  - From AERC DAY EXAMS photos (2026-11-13): MDSL ATM Bank #72 (rectangular key, 100 kW at 1000 rpm, 50 mm shaft, f 0.4) keys 30.55 kN counting both faces; one face gives 15.28 kN. MDSP IBONG #1348 and #1098 (UNCHECKED) key 1.310 kW; digits swapped, 1.031 kW. MDSP IBONG #374 keys 14.68 deg, computed 14.62. MATH #111 prints 113 mm, computed 112.4 mm. MD Problems 3 #392 option 1.274 vs 1.273 (minor).
  - New AERC Day Exams 2 cards UNCHECKED (key rests on an assumption): ADE-52, 119, 128, 133, 191, 194, 233 (brake force direction not stated), 251 (clutch type not stated; uniform wear assumed). Photos 218 and 221 skipped (handbook table needed; no data printed).
- Classifier: SUGGESTIONS.xlsx still has about 1,070 card types for John to decide (Y = change, K = keep). The topic and subtopic suggestions were decided by Claude on 2026-11-15 (see logs/tools.md); the file is out of date until the next full run (CLASSIFY-CARDS.bat).

## Edit list of 2026-11-14 (app screens, skills, reading packs)
- John's list and its split into batches A to G are in `_CONTEXT\EDITS-2026-11-14.md`. One batch per thread; tick the batch there when done. Batch A done 2026-11-14.
- Next: batch B (Library screen). It also adds Pin, and pinned reading packs must then show in Recents on Today (`QBUI.recent` in `ui.js`).
- Batch A was not pushed to GitHub from the chat (attaching the repo was refused). Check after the next background sync that the phone shows the new bottom bar (Today, Library, Review, Drill, Cards) and that `sync\last-sync.log` shows "Reviewer notes: N (M from ...PIPE TUTOR)".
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
- Possible bank key errors found in SET 3 (bank cards NOT changed): Bluebook #85 and IBONG PIPE #428 (kerosene 4 cm hose, 8 m/s, 900 kg/m3: key 8.06 kg/s, correct 9.05; added as RS3-18); IBONG PIPE #199 (UNCHECKED, 87.6% vs 95.57% for the 36 L/s version); IBONG PIPE #250 (23.2 ft vs 25.15 ft); IBONG PIPE #189 (5.8% is the rounded 5.76%; RS3-49); ALCO PIPE Refresher #22 and IBONG PIPE #200 (81 or 80 hp; arithmetic gives about 40 hp if 14,726 cm3 is total displacement, ambiguous); IBONG PIPE #187 is a different problem (200 kW). ALCO PIPE Refresher #38 (flywheel, 224.8 lb) is right but this source's options had no correct value (RS3-86 replaced option B). ALCO PIPE Refresher #41 (ACME screw 9.82%): my check gives about 9.7%, within rounding of the thread-angle convention; left as is.
- WEEKLY EXAM 1 (2026-11-13): 82 new cards (sheet "Weekly Exam 1", CardID MESL|Weekly Exam 1|1-82) all CONFIRMED (own solutions); 3 skipped as same-numbers duplicates (WE1-59, 68, 85). Bank 20,493 cards (md5 8a780d98bc505789b64e1aa00d6d8717); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\WEEKLY EXAMS\WEEKLY EXAM 1. Backup: QBank App\backups\master-pre-we1-20261113.xlsx.
- WEEKLY EXAM 1 judgement calls: #67 keyed population SD 1.63 (sample SD 2.0 not offered); #15 option C printed '5i + 2k + 3k', corrected to 5i + 2j + 3k; #47 question reworded to ask seats per row before the change (30); #75 keyed $4.66 (exact 4.667); #19 keyed Infinity.

- REFRESHER SET 4 (2026-11-13): 44 new cards (sheet "Refresher Set 4", CardID PIPE|Refresher Set 4|1-44) all CONFIRMED (own solutions); 56 skipped as same-numbers duplicates. Bank now 20,537 cards together with WEEKLY EXAM 1 (82 cards, other thread); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\REFRESHERS\REFRESHER SET 4.
- Possible bank key errors found in SET 4 (bank cards NOT changed): Bluebook #67 (UNCHECKED, head water elevation: net head 30 m, loss 5% of gross head) keys 528.57 m, correct 531.58 m (added as RS4-95). IBONG PIPE #402 (condenser load) lost its heat rejection factor; its key 21,780 fits 1.32, while SET 4 prints 1.42 (RS4-35, 23,430 Btu/hr).
- REFRESHER SET 4 RS4-40 has a rewritten option C (13.71, no printed option was correct).

- REFRESHER SET 5 (2026-11-13): 33 new cards (sheet "Refresher Set 5") all CONFIRMED (own solutions); 67 skipped as same-numbers duplicates. Bank 20,796 cards (md5 ec0524bbc9adb6a31687f6584acaab12); check after the next sync. Lint/build/tests not run from the chat. Moved to DONE\ALL REVIEWERS\MIXED\REFRESHERS\REFRESHER SET 5. RS5-66 option D rewritten (0.05 m3/s). Source misprints seen on photos 58 (hg at 23 C) and 62 (cv 0.1786); bank cards AERC Day Exams #349 and More Practice Solving #133 unchanged.

## App
- Phone tag renames are not yet applied to TOPIC OUTLINE.md on the PC.
- Old test failures: test-ui (axis header live total, drill answers well-formed, editor "Filed under", sync upload crash at the end); test-logic (one card counted twice in the outline).
- Tests not yet run since the classifier changed 15,512 card types on the PC (2026-11-12 18:56; now about 7,400 problem-solving cards).
- Drill tab (2026-11-13, version 20261113-195632): waiting for John's feedback from the phone. test-ui.js has no checks for the Drill tab yet and was not run on the full bank after this change.
- Drill topics still to write (formula list + Easy/Average/Exam problems): the other 13 power plant lessons (9.1 to 9.10, 9.13 to 9.15), then other subjects. Until then those topics offer the Difficult level only (bank problems).
- Drill: the 178 new problems (Units and Dimensions 116, Machine Design 1 62) have had no independent second check of their arithmetic.
- Drill: the `drillbank` folder is on the PC only (GitHub gets the built `app/www/data/drillbank.json`).

## PC programs
- test-ui.js does not start on the PC: Node v22.11.0 cannot load jsdom's `@exodus/bytes` part (ERR_REQUIRE_ESM). Fix: newer Node (22.12 or later) in `buildtools\node`, or an older jsdom. Until then the screen tests cannot be run here.
- Git save step (2026-11-14): check `sync\last-sync.log` after a background sync for the line "Project files: ...".
- Loose outline and log files in `QBANK` and `QBank App` still to be grouped into one folder; do it with the skills batch, because the skills read them by path.
- The 7 (not 10) PIPE TUTOR notes listed on Review: not checked which three were left out.
- GitHub connector in Claude Code cannot see `qbank` (404); Git with the token file works.
- Classifier in the sync (2026-11-14): sure card types are now written by every sync. Not yet seen changing a card (none were due); check `sync\last-sync.log` for "Checking the card types" after new cards are added. Topic and subtopic suggestions: all decided by Claude on 2026-11-15.
- 189 cards are filed under a topic or subtopic that is not in TOPIC OUTLINE.md (older than the 2026-11-15 run): mostly Power Plant Design topics missing from the outline (Gas turbine plants 84, Hydroelectric power plants 48, Geothermal Power Plants 31, Combined Cycle Power Plants 9), plus 12 Thermodynamics/Machine Elements cards with no topic. Decide: add these topics to the outline, or move the cards to outline topics.
- A topic that is wrong for a whole family of similar cards is not caught by the classifier.
- The PowerShell changes of 2026-11-12 (batch files, progress bars, sync step for the work record) have not been seen running in a chat; check `sync\last-sync.log` after the next background sync.

## Study material
- Machine Design 1 packs: no independent second check of the arithmetic yet; figures are generated, none taken from the slides.
