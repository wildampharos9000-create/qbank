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
