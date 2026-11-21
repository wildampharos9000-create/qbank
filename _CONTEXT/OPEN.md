# Open items

Delete an item when it is closed, and say in the matching log how it was closed. Newest items at the bottom of each section.

## Waiting on John
- Drill screen (batch C, overnight): defaults taken without asking are listed under "Edit list of 2026-11-14" below (where the three old subjects now sit, degrees for trig, 1 to 500 problems, four scratch pads, hidden empty topics).
- Bank key repair: the 9 disputed cards were settled by web lookup on 2026-11-15 (logs/extraction.md). Still open:
  - Lost degree signs (59Â° shown as 590): only the 6 listed cards were fixed; the whole bank has not been searched for more. (Ratios shown as clock times: whole bank searched, all 5 fixed.)
  - AERC Day Exams 2 cards still UNCHECKED (key rests on an assumption): ADE-119, 128, 133, 191. ADE-52, 194, 233 and 251 were settled on 2026-11-16 (logs/extraction.md). Photos 218 and 221 skipped (handbook table needed; no data printed).
  - Card `PIPE|PIPE Bank 1-2399|778` (UNCHECKED, gas turbine size): an option reads "100 to 200 mv" where the key says "mw"; found by the audit on 2026-11-19 (the lint does not catch it). Fix the option text and check the key.

## Workflow update of 2026-11-19 (John's canvas)
- Plan and batches in `_CONTEXT\WORKFLOW-2026-11-19.md`. W1 to W6 all done 2026-11-19 (W6: writing ladder, `_CONTEXT\WRITING-LADDER.md`). Writing waits for pipeline run 1 (below).
- Pipeline run 1 (started 2026-11-19, `_CONTEXT\PIPELINE-RUN-2026-11-19.md`): Phase 1 and Phase 2 done (Phase 2 closed 2026-11-20 12:00: 139 of 140 sources confirmed, 1 parked). Phase 3a (topic map) done 2026-11-20: `_READ\MAP.md`, 18 outline lines added. Next: Phase 3b, card extraction in 38 batches (`_CONTEXT\PHASE3B-BATCHES.md`), then writers (3c). Before writers use them, four sampled books need a full map: MD Elements 09, Machine Design Reviewer, Khurmi's Machine Design book, PIPE ALCO Book. John's answers are in it (content decides; calculator files moved out).

## Edit list of 2026-11-14 (app screens, skills, reading packs)
- John's list and its split into batches A to G are in `_CONTEXT\EDITS-2026-11-14.md`. One batch per thread; tick the batch there when done. Batch A done 2026-11-14.
- Batch B (Library screen) done 2026-11-15. Waiting for John's feedback from the phone (year groups, bar icons, Pin, Edit names).
- Batch C (Drill screen) done 2026-11-15 (overnight run). Published 20261115-060023 by the 06:00 sync. Not yet seen in a browser or on the phone.
- Batch C, choices made without John (say if any should change): Units and Dimensions topics are listed under Physics for Engineers 1 and Power Plant Engineering topics under Power Plant Design with Renewable Energy (taken from their bank entries); trig keys work in degrees; a round can have 1 to 500 problems; at most four scratch pads; topics with nothing at the chosen level are hidden, not greyed.
- Batch D (card browser) done 2026-11-15 (overnight run). Published 20261115-103022 by the 10:30 sync. Next: F at 15:00. Not yet seen in a browser or on the phone.
- Batch D, choices made without John (say if any should change): the filters (subject area, topic, card type, answer status, flag colour, source file, duplicates) sit behind one Options button beside the search box, and what is in use shows as removable pills; the old subject and topic boxes are gone from the screen. Each row shows one chosen column (due by default). "Theory" cards are labelled MCQ everywhere in the app; the workbook still says Theory. Find and replace works on selected cards only, never on the whole bank at once. Answer status cannot be changed in bulk (to keep checked keys safe).
- Batch A was not pushed to GitHub from the chat (attaching the repo was refused). Check after the next background sync that the phone shows the new bottom bar (Today, Library, Review, Drill, Cards) and that `sync\last-sync.log` shows "Reviewer notes: N (M from ...PIPE TUTOR)".
- Batch A, waiting for John's feedback from the phone: the Review tab lists every note in PIPE TUTOR (reading packs, formula sheets, drill sets written as notes, a problem set solution). If some kinds should not be there, say which.

## Extraction still to do (order suggested 2026-11-12)
- Photo sets: MIXED\REFRESHERS SET 7 to SET 12 (no keys), WEEKLY EXAMS 2 to 10 (about 540 photos, no keys), AERC Day Exams (228), AERC Problem Sets (137), MD Foundation 1 (112), REFRI problem set (100), MD Problems 2 (89), Elements 14/11 (33/28), quiz screenshots (25), small ones. Full list sorted by the qbank-sorter helper on 2026-11-17: `To extract\_READ\SORT.md`.
- MD Elements 01 after slide 712 (`el01next.py 712 100`; 93 cards done).
- `PIPE Reviewer\IPE\PtPx` (checked 2026-11-15): a 5-part thermodynamics lesson series (1-3 slides, 4-5 PDF) with worked problems (gas laws, Otto, Diesel, Brayton, gas mixtures) and one solution picture. Extract its problems with the rest; extraction is postponed by John.
- Decks the reading program cannot read: MD Elements 01/05/07/09 (keys are animations), Elements 06/08 and Hard Terms 1-3 (old .ppt).
- Note: the reading program's "new" count includes many reworded bank cards; real new is probably 2,000-2,500.

## Cards still UNCHECKED
- Phase 3b (2026-11-20), cards UNCHECKED with the letter filled: Weekly Exam 2 #42 (figure missing from the photo), Weekly Exam 6 #61 and #67 (stems leave out a force and constant speed), Weekly Exam 5 #37 (tangent point not on the curve) and #76 (inflation with interest), Weekly Exam 8 #10 (fan law: option A rewritten to 234.38 kW, intended key uncertain), Weekly Exam 9 #3, #35, #38 (missing data), Refresher Set 8 #57 (modulus printed 21 GN/mm2), Refresher Set 7 #52 (which gear is "internal": bank cards AERC Day Exams 2 #4, VIQ MD Recall #3 and Weekly Exam 7 #11 disagree) and #63 (no G given), Refresher Set 10 #88 and #97 (compounding not stated). Bank cards worth a look (Refresher Set 8 helper): IBONG PIPE 24 (keyed 68 kW, exact 66.96), MDSP IBONG 308 (punch with FS 4: 30 or 60 mm), MDSL ATM Bank 207 (key holds only for "bearings"). Misfiled: AERC Day Exams 2 #107 is under Thread forms, belongs under Sheet-metal & press work. Bank card found wrong: IBONG PIPE 464 (stem lost the minus sign of -20.5 C; key should be B, 50 kPa, not C), from the Weekly Exam 3 helper (`_Archive\Old work files\scripts-2026-11-20-we3\disagree.txt`); check with `answer-verification`.
- MD 500 Elements: 10 cards still UNCHECKED (workshop MCQ keys; #11 rubber elongation: sources disagree).
- MD Problems 3: 13 cards still UNCHECKED (spring and bolt design-chart answers, garbled #168). 8 settled on 2026-11-16 (key changed on #75, option rewritten on #323).
- Refresher Set 2 RS2-21 and Refresher Set 1 RS1-83 still UNCHECKED (turbine head convention; sprocket centre-distance rule). RS1-54 settled 2026-11-16.
- UNCHECKED cards: 577 left of 1,059 after the 2026-11-18 batch (logs/extraction.md). What is left needs book pages or source pictures that are not online: PIPE Bank 1-2399 121, MD Terms Refresher 72, Machine Elements Past Board 47, MDSP IBONG 44, MESL Elements 35, PIPE 2HVAC 1 32 (slides print "......" for the numbers), PIPE Elements 5/12/101 80, IBONG PIPE 25, others under 20 each. Twin pairs that still key differently, all UNCHECKED: PIPE Bank 1611 (A) vs 3194 (B); MD Terms Refresher 79 vs Machine Elements Past Board 145; MDSL ATM Bank 202/210 (0.063 Dr) vs 191 (0.067 Dr). PIPE Bank 3274 has options from a different question (like quarantined 2215); quarantine it next time. PIPE|Ref Prob|99 is typed Problem solving with no options and its 18 cm answer recomputes to about 15.5 cm (needs an R-12 table). Some fixed cards still carry an old Flag (e.g. PIPE Bank 483 "KEY DISPUTED"); flags were left alone.

## App
- Old test failures: test-ui (axis header live total, drill answers well-formed, editor "Filed under", sync upload crash at the end; "Back from a Recents entry returns to Today" can fail on a busy PC, waits only 80 ms, passed on a rerun 2026-11-17); test-logic (one card counted twice in the outline: a card filed under several subtopics is listed under each, by design). The 'taxonomy tree counts' check was fixed in W4 (`store.js`, counts different cards); reaches the phone with the next SYNC.bat.
- Tests not yet run since the classifier changed 15,512 card types on the PC (2026-11-12 18:56; now about 7,400 problem-solving cards).
- Drill tab: waiting for John's feedback from the phone (batch C changed it again on 2026-11-15). test-ui.js now checks the Drill tab, set editor and solving screen.
- Drill: a few generated problems still give fewer than 10 different number sets (they draw from fixed lists of standard sizes); widen those lists by hand if they feel repetitive.
- Drill topics still to write (formula list + Easy/Average/Exam problems): the other 13 power plant lessons (9.1 to 9.10, 9.13 to 9.15), then other subjects. Until then those topics offer the Difficult level only (bank problems).
- Drill: the 178 new problems (Units and Dimensions 116, Machine Design 1 62) have had no independent second check of their arithmetic.
- Drill: the `drillbank` folder is on the PC only (GitHub gets the built `app/www/data/drillbank.json`).

## PC programs
- Helpers (subagents): qbank-sorter, qbank-extractor and qbank-runner used on a real job on 2026-11-17 and worked (logs/tools.md). Not yet used: qbank-checker (next: IBONG PIPE pages 4-5), qbank-mapper, study-writer, qbank-coder. Note anything a helper gets wrong in logs/tools.md and fix its file in `QBank App\agents` (then copy to `C:\Users\mqrkd\.claude\agents`).
- test-ui.js runs on the PC with `buildtools\node\node.exe --experimental-require-module tools\test-ui.js` (Node 22.11 needs the flag for jsdom). A newer Node (22.12 or later) would make the flag unnecessary.
- Workflow split (2026-11-15): sync, save and reader tasks tested OK. Not yet seen: a hand-started SYNC.bat stopping a running sync; and `sync\last-read.log` moving past "MD Problems 2.pptx" (set aside after two cut-off runs).
- Loose notes in `QBank App` (`CURRICULUM CROSS-REFERENCE.md`, `PHASE-2-DATA-MODEL-PLAN.md`, `GEMINI-SETUP.md`, `topic-check.json`) still not grouped. The outline pair (`TOPIC OUTLINE.md`, `TOPIC RULES.json`) stays in `QBANK` (skills and programs read it by path). Nothing reads `TOPIC RULES.json` any more (July classifier rules): keep it for now, archive it when John agrees.
- App Review tab fell from 22 to 12 notes after the PIPE TUTOR outputs were archived (2026-11-19); published only after John's next sync. Unique study notes among them (Gas Turbine and Hydroelectric formula sheet, drill set, solving methods, 3 Day pack; the Chimney/Draft summary) are in `_Archive\Vault tidy 2026-11-19\PROJECT\PIPE TUTOR`; restore any John wants back on the phone.
- The 7 (not 10) PIPE TUTOR notes listed on Review: not checked which three were left out.
- GitHub connector in Claude Code cannot see `qbank` (404); Git with the token file works.
- Textbook helper (2026-11-19): `qbank-textbook` + `tools\gemini_parse.py` key works; tested on two books, labels, questions and highlighted answers right (logs/tools.md). Next: one long mixed book end to end through the helper (MAP, spot-check, PLAN.md); switch the default to Flash only if Flash-Lite does poorly on a hard scan.
- Gemini trial (2026-11-19): handoff written into the test repository `QBank-clone` (logs/tools.md). That repository is a frozen copy of 2026-11-18 and gets no syncs; if the trial goes on, decide whether to refresh it from `qbank` and how Gemini's work folders (`gemini-work/`) come back to the PC.
- Classifier in the sync (2026-11-14): sure card types are now written by every sync. Not yet seen changing a card (none were due); check `sync\last-sync.log` after new cards are added. Topic and subtopic suggestions: all decided by Claude on 2026-11-15.
- 13 cards have a subject area but no topic (Thermodynamics 1: 5, Thermodynamics 2: 6, Fluid Mechanics: 1, Machine Elements: 1; ids in logs/tools.md 2026-11-15). Were these left blank on purpose in the app? If not, Claude can tag them. Found 2026-11-15 (E2): 8 of them were edited on the phone on 2026-11-12 (PIPE Bank 1-2399 #285, 544, 823, 1487, 1503, 1527, 2639, 2937), so the topic-tagging skill will not move them unless John says so; the other 5 (MD Elements & MCQ #1, PIPE Bank #3142, IBONG PIPE #609, ALCO Problem Sets #86, 87) can be tagged any time.
- Outline: lines added by outline_sync carry a comment and sit at the end of their topic; reorder them by hand if wanted.
- A topic that is wrong for a whole family of similar cards is not caught by the classifier.
- The PowerShell changes of 2026-11-12 (batch files, progress bars, sync step for the work record) have not been seen running in a chat; check `sync\last-sync.log` after the next background sync.

## Study material
- Machine Design 1 packs: no independent second check of the arithmetic yet. Lesson diagrams added 2026-11-15 (see logs/study-material.md); not yet looked at in Obsidian or on the phone. 14.3 (5 sections) and 14.7 (2 sections) still have sections with no figure; a redrawn figure could be added there if wanted.
- 14.3 sections 2, 9 and 12 and 14.7 section 9 still have no figure (lint warnings only); 14.3 section 12 was marked worth drawing (solid and hollow cross-sections), but 14.3-02 already shows hollow against solid in section 3.
