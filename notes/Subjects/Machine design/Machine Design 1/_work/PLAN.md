# Machine Design 1 lesson packs - plan and status

Request (John, 2026-11-11): synthesize the 7 Mallare lesson decks into reading packs, reviewers and drills. Exam covers all 7 lessons, Wednesday or Thursday 18-19 Nov 2026. Order chosen by John: reading packs first, then reviewers, then drills.

## Decisions
- Mode: continuous, one note per lesson, filed at `Subjects\Machine design\Machine Design 1\`.
- Prefix 14.x (no earlier prefix existed for this subject): 14.1 Introduction to Machine Design, 14.2 Tolerances and Manufacturing Allowances, 14.3 Shaft Design, 14.4 Keys and Couplings, 14.5 Screws and Fasteners, 14.6 Power Screws, 14.7 Mechanical Springs.
- Frontmatter: type reading-pack, area Machine Design, subject Machine Design 1, board-subject MD, topic = the question-bank topic.
- Citations: *(Mallare L0n, slide k)*. Figures: `Images\14.n-NN-description.png`.
- Sources moved from Downloads to `Machine Design 1\Lesson\0n_...` on 2026-11-11.
- Reviewers go in `Machine Design 1\Reading Packs\<Lesson> - Reviewer.md` (type reviewer, drill: id); drills as `<id>.drill.json` beside them, using the fresh-number format (vars / calc / {{name}}) of web/js/drill.js.

## Status log
- 2026-11-11: all seven reading packs written, format-checked, slide coverage complete, numbers computed in scripts, links checked, and filed. Words: 14.1 7,400; 14.2 5,000; 14.3 8,200; 14.4 5,300; 14.5 4,100; 14.6 3,800; 14.7 about 6,000. MD Index updated.
- Corrections footnoted: 14.1 carbon ranges, gap length; 14.2 close running fit H8/f8; 14.3 "crankshaft" slide that describes a camshaft, standard size rounding, 25 % hollow saving; 14.4 Example 13.10 shaft stress; 14.5 thread crushing area, lever safety valve fulcrum (deck M56, statics gives M20); 14.7 plain-and-ground ends, Problem 1 rounding.
- Lesson 07's three classroom problems have no solutions in the deck; they are solved in 14.7 Section 9.
- NOT done: independent arithmetic check by a second pass; figures taken from the slides themselves (only generated figures are embedded).

NEXT: reviewers (`Reading Packs\<Lesson> - Reviewer.md`, type reviewer, drill: id), one per lesson, then drills (`<id>.drill.json`, fresh-number format).

## 2026-11-12
- Reviewers (7) and drills (7) written to `Reading Packs\`: `<Lesson> - Reviewer.md` and `md1-*.drill.json`.
- Each drill: formulas from memory, problems with fresh numbers (41 in total), terms, theory check.
- Every fresh-number problem reproduces the lecture answer at the lecture's numbers and was run 300 times with the app's own drill code.
- Generator: cloud work folder `md1/gen/build.py` + `numeric.py` (not on the PC).
- NEXT: independent second check of pack arithmetic; reading-program fix for single-question screenshots.
