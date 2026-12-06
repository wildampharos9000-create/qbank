# 05. Current state (snapshot of 2026-12-01)

Read `HANDOFF.md` and the Notion roadmap for anything newer than this date.

## In one paragraph

Card extraction is finished (batches 1 to 37) and every cloud card check has been applied to the workbook (2026-11-26). The bank is about 24,537 cards: 23,874 CONFIRMED, 642 UNCHECKED, 21 UNKNOWN. The current phase is **Phase 3c, reading packs**, on John's Priority Prerequisite Track. While John's PC was away (2026-11-29 to about 2026-12-05), Claude cloud threads wrote 39 packs for 8 courses and filed them into GitHub `notes/` and the phone app (PR 17, app version `20261130-234822`). Work was **paused by John on 2026-11-30 at 11:00 UTC** in the middle of Materials Science. No helper, thread or scheduled run is active. Nobody is writing the workbook.

## Where the PC is

- The PC was with someone else and offline from 2026-11-29 to about 2026-12-05. The three scheduled jobs (sync, reading program, save) did not run in that time.
- The Drive copy of `ME REVIEW` dates from about 2026-11-28; it does not have the cloud work.
- `HANDOFF.md` "Who is working now": nobody.

## First things the PC must do when it is back (in this order)

**Update (later on 2026-12-01):** steps 1, 2 and the AGENTS.md paste are now packaged: follow `QBANK/PC-PENDING-APPLY.md` (files in `_CONTEXT/PC-PENDING/`, program `QBank App/tools/apply_pc_pending.py`, double-click `QBank App/APPLY-CLOUD-FILES.bat`).

1. **Pull `main` before anything else.** `git -C QBANK pull` (or let the save job do it). It brings PRs 8 to 17 and this handover.
2. **Copy the cloud packs into `READINGS` before the next sync.** PR 17 put 39 packs and their figures into GitHub `notes/` and the app, but the PC's own build reads `READINGS`, which does not have them. If the "QBank Sync" job runs first, its build drops those packs from the phone app. Two ways: pause the "QBank Sync" task until the copy is done, or copy at once. Copy each course folder from GitHub `notes/<group>/<course>/` (packs, `Images\`, updated `<Code>.0 Course Overview.md`) into the same place in `READINGS`. Courses: Thermodynamics 2 (P2A.4, P2A.6, P2A.7), Fluid Mechanics (P2B.2 to P2B.8), Fluid Machineries (P3C.3 to P3C.6), Mechanics of Deformable Bodies (D3B.2 to D3B.9), Machine Elements (D4A.1 to D4A.5), Engineering Economics (M5B.1 to M5B.5), Engineering Management (M6.1 to M6.5), Materials Science (D3D.1, D3D.2). The cloud packs and their `OVERVIEW-ROWS.md` files are also in `_CONTEXT/cloud-results/packs-*/`. Note: the Drive connector can upload only about 3 MB per call and cannot edit PC files, so this copy is a PC job (for example a `git` sparse checkout of `notes/`), not a Drive job.
3. Compare the cloud P2A.4 and P2A.6 with the PC's partial drafts in `_Archive\Old work files\scripts-2026-11-28-thermo2-partial\` and keep the better parts.
4. Run `writing_ladder.py`, then the closing check (lint, build, test-logic, test-ui). Then ask John before `SYNC.bat`, or let the scheduled sync run once the copy is in place.
5. Rewrite `HANDOFF.md` (its "Where things stopped" still describes 2026-11-29), trim `OPEN.md`, update `START-HERE.md` "Current batches", log in `logs\study-material.md`.

## Half-done work

- **Materials Science and Engineering for ME (D3D.1 to D3D.5, MDSP ROADMAP 4.1 to 4.5, Mode B).** D3D.1 and D3D.2 finished and filed (PR 17). D3D.3 Mechanical Properties, Dislocations and Strengthening; D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment; D3D.5 Engineering Materials and Corrosion are partly done: figures made, text drafts started. Everything is in `_CONTEXT/cloud-results/packs-materials-science/` (`_work/BRIEF.md` is the shared writer brief, `_work/card-findings.md` the bank notes, `_work/d3d3` to `d3d5` the scratch drafts and number checks). Resume by giving each unfinished pack to one `study-writer` with the brief.

## Next tasks (Notion roadmap, Priority Prerequisite Track, in order)

1. Finish Materials Science D3D.3 to D3D.5.
2. Manufacturing and Industrial Processes (prerequisite for Industrial Plant Engineering).
3. Industrial Plant Engineering: PIPE ROADMAP 11.1, 11.3 to 11.8, plus lesson drills.
4. Power Plant Design with Renewable Energy: 13 remaining lesson-text drills and formula lists (lessons 9.1 to 9.10, 9.13 to 9.15).
5. Machine Design 1: Khurmi additions and Solving Guides on 14.3 to 14.7, 4 sections missing a figure (14.3 sections 2, 9, 12; 14.7 section 9), arithmetic second check.
6. Then the rest of the writing ladder (`WRITING-LADDER.md`; it was last rebuilt on the PC on 2026-11-29 and does not count the cloud packs yet).

Done earlier on the track: Calculus 2, Statics, Thermodynamics 1 and 2, Fluid Mechanics, Fluid Machineries, Mechanics of Deformable Bodies, Machine Elements, Engineering Economics, Engineering Management; 20-subject card polish.

## Card work waiting (all in `OPEN.md` and `REPORT.md`)

- 642 UNCHECKED cards remain; every one was examined once. The rest need reviewer tables, Philippine Mechanical Code or PSME text, or maker terms not found online.
- 21 UNKNOWN cards (`[stem incomplete]` / `[question defect]`), not worked by default.
- Bank findings from the cloud pack jobs, to run through `verification` or `topic-tagging` on the PC: see `REPORT.md` Jobs 15 to 18 and `packs-materials-science/_work/card-findings.md`. Examples: Day Problems 1849 bond yield keyed 4.375 % where the yield to maturity is 5.49 %; MESL Elements 1268 (minimum incorporators keyed 5; RA 11232 allows 2); PIPE Bank 2746 (stem fused from two questions); 19 PIPE Bank cards misfiled under Management (ids 20, 445, 476, 563, 570, 573, 643, 696, 1238, 1270, 1323, 1567, 2094, 2362, 2367, 2745, 2746, 3288, 3429); 13 "twist drill" shop cards filed under Torsion.
- Older items: `AERC Day Exams 2 #107` misfiled (belongs under Sheet-metal and press work); `Feb 2022 Board Exam 51`, `PIPE Problems 4 #26` need a source; 8 phone-edited cards with an area but no topic (leave unless John says).

## Known small problems

- `test-ui.js`: 2 old data-only failures (Calculus 2 row expected as an article; bad KaTeX string in pack P1.3, `20\,^\circ\text{C}`).
- Fluid Mechanics packs cite Hibbeler by chapter only (the 189 MB PDF could not be read in the cloud). Machine Elements D4A.1 to D4A.3, Engineering Management and Materials Science packs cite standard texts by chapter only; page numbers can be added on the PC if the books are there.
- The memory note "PC must apply key-check-v2, text-fix, unchecked-pass 1 to 7" is out of date: all of those were applied on 2026-11-26. The drill recheck (219 problems) was done by Antigravity on 2026-11-26.

## Waiting on John (do not chase; mention only if relevant)

- Phone check of the Library, Drill and card browser screens (batches B, C, D).
- Open `READINGS` as the Obsidian vault; relink `SOURCES` in Google Drive if he wants.
- The 2 optional Khurmi exercise extractions (about 650 items with printed answers). The Notion roadmap marks this "AI decides"; nothing has been run.
- The three weak-source cards held at UNCHECKED (PIPE Bank 1-2399 #2081, Refresher Set 7 #6, Refresher Set 9 #45): confirm or leave.
- Whether to add Khurmi sections and Solving Guides to MD1 14.3 to 14.7 (now on the roadmap as an AI task).
- `OJT` in `READINGS\Other Subjects` has no `semester`; the 9 Other Subjects overviews are unnumbered.

## The native app (`qbank-aistudio`)

Phases 1 to 9 of its plan are done. Next: Phase 10a of `docs/PHASE-GUIDE.md` (bank problem cards as keypad drill items), then 10b, 10c, 10d, one lettered step per request, coded by Google AI Studio. Its bundled content predates the 39 cloud packs; refresh with `tools/sync_from_qbank.py` when John wants it.

## Not to be raised

`_CONTEXT\Non-Priority\NON-PRIORITY-JOBS.md` holds parked jobs. Never mention, suggest or schedule anything in it until the app is finished.
