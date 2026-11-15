# Study material log

Newest at the bottom. Older history (primers, 23 reading packs up to 2026-10) is in memory files and the vault itself.

## 2026-11-12 - Machine Design 1 (exam 18 or 19 Nov 2026, all 7 lessons)
What: in `PROJECT\Subjects\Machine design\Machine Design 1\`:
- `Lesson\01_...` to `07_...`: original lesson files (moved from Downloads).
- `14.1` to `14.7 <title>.md`: seven reading packs (type reading-pack); figures in `Images\14.n-NN-*.png`; `MD Index.md` lists them.
- `Reading Packs\<Lesson> - Reviewer.md`: seven reviewers (type reviewer, `drill: md1-*`): terms, formula sheet, worked answers, traps.
- `Reading Packs\md1-intro|tolerances|shafts|keys|fasteners|power-screws|springs.drill.json`: seven drills (Formulas from memory, Problems with fresh numbers (41 in total), Terms, Theory check).
- `_work\PLAN.md`: decisions and status.
Source corrections footnoted: 14.1 carbon ranges; 14.2 H8/f8; 14.3 camshaft slide, 25 % hollow saving; 14.4 Example 13.10; 14.5 thread crushing area, safety-valve fulcrum M56 vs M20; 14.7 plain-and-ground ends.
Published: reviewers and drills in app version 20261112-081101.
Checks: packs format-checked and every slide mapped; each fresh-number problem reproduces the lecture answer within 0.3 % and was drawn 300 times through `QBDrill.instantiate` with no failures.
Left open: no independent second check of the pack arithmetic; figures are generated. Generator scripts (`md1/gen/build.py`, `numeric.py`) lived in the cloud work folder only.

## 2026-11-15 - Machine Design 1: lesson diagrams added to packs and reviewers
What: every Machine Design 1 reading pack and reviewer now carries the diagrams from Mallare's lesson slides (rule of 2026-11-15).
- Survey: `fig_extract.py survey` on the 7 lesson PDFs in `Downloads\drive-download-20261115T020431Z-1-001`; renders and pictures in `Machine Design 1\_work\figs\01` to `07` (03 used the "with solution" PDF).
- Figure lists (one row per slide picture: extract, redraw or skip with reason): `_work\figures-14.1.md` to `figures-14.7.md`.
- Packs, figures from the slides now embedded (plus the 7 redrawn ones kept): 14.1 36, 14.2 26, 14.3 35, 14.4 26, 14.5 33, 14.6 12, 14.7 19 = 187 new images in `Images\14.n-NN-*.png`. Each sits at the point of discussion with an italic caption naming the slide. Worked examples carry their slide drawing just before the example.
- Reviewers: 5 or 6 key diagrams each (39 in all), reused from the packs, width 420, placed after the formula table they explain.
- Skipped on purpose: stock photos, title pictures, transparent background panels saved as pictures, typeset formula strips (re-typeset already), tables (already in markdown), repeats.
- Caption notes: 14.4 slide 16 labels the crushing stress S_s (caption says it is S_c); 14.7 slide 20 buckling chart has no vertical-axis label (caption says so).
Checks: `pack_lint.py --vault --figures` 0 errors on all 7 packs (warnings: 14.3 five sections and 14.7 two sections still without a figure: power and torque, rigidity, design procedure, pure-torsion examples, deflection, worked examples); `reviewer_lint.py` 0 errors, 0 warnings on all 7 reviewers. Every crop was opened and checked; the four spring crops were redone once.
Not done: no separate declauding pass on the captions (short factual lines); not yet seen in Obsidian or in the app (the next sync shrinks the images to WebP).
Scripts and spec files: `QBANK\Set aside (not for extraction)\Old work files\scripts-2026-11-15-md1-diagrams` (`figtool.py`, `spec_14_N.py`, `reviewer_figs.py`; copies of the notes before the change in `before\`).

## 2026-11-15 - Edit list batch F: declauding and content check of the MD1 and PPE packs
Why: batch F of John's edit list of 2026-11-14 (`EDITS-2026-11-14.md`), done in the unattended run of 15:00. Scope as John narrowed it: the Machine Design 1 packs (14.1 to 14.7 and the MD One Night Reading Pack) and the Power Plant Engineering packs (9.1 to 9.15). Other packs left alone.
F1 (declauding):
- Ran the declauding scan on all 23 packs, plus a scan of short paragraph closers, the opening paragraphs, and a word count of filler words. The packs were already plain: no em dashes in the lesson prose, no stock phrases, and the flagged headers and "X, not Y" lines are labels and board traps that carry content.
- Changed 6 sentences in 5 packs: 9.1 (two: "It is worth keeping them apart" and "actually computes with"), 9.11 ("What is new is the bookkeeping"), 9.2 ("this is what lets it reach"), 14.2 ("The work is in choosing"), MD One Night ("really a stress limit in disguise"). No facts, numbers, formulas, links, callouts or file names were touched; the declauding diff check found every claim kept and nothing added.
- The other 18 packs are unchanged (byte-identical to the copies in `before\`). Line endings briefly changed during the edit and were put back (LF, as before).
F2 (content standard): report in `_CONTEXT\F2-pack-check-2026-11-15.md`. In short: no pack has `[!tip] Quick fact` boxes yet (the facts exist as bold rule lines, tables and traps, ready to lift); discussion and worked examples meet the standard everywhere; diagrams are mostly in place, with the sections without a figure listed and the ones worth drawing marked. The MD One Night pack has no figures at all. Three PPE figures (9.5, 9.8 twice, 9.9) have no italic caption.
Checks: `pack_lint.py` on the 22 lesson packs, 0 errors before and after (warnings only for sections without a figure and the 3 missing captions).
Published: 20261115-153023 by the background QBank Sync at 15:30 (the 5 changed packs uploaded; "Sync finished OK").
Not done (needs John): adding the quick-fact boxes and the missing figures; John asked for a report first.
Scripts: `Set aside (not for extraction)\Old work files\scripts-2026-11-15-batchF` (`f1_edits.py`, `f2_survey.py`, `closers.py`, `lf_fix.py`, scan results in `lint\`, copies of the 23 packs before the change in `before\`).
