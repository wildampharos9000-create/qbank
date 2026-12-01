# PC-PENDING-APPLY: what to do on John's PC when it is back

**Read this first if you are the AI (or the person) opening this project on John's PC after 2026-12-01.** It needs no other context. Written 2026-12-01 by Claude (cloud), at John's request, because the PC has been away since 2026-11-29 and John may no longer have Claude when it returns.

## Why this file exists

While the PC was away, the cloud wrote work that belongs on the PC but could not be put there: 39 reading packs with their figures, 8 updated Course Overviews, and a new `AGENTS.md` for the workspace folder. All of them are already in GitHub, gathered in one folder, laid out exactly as they go on the PC:

- Files: `QBANK\_CONTEXT\PC-PENDING\ME REVIEW\` (it mirrors `C:\Users\mqrkd\Desktop\ME REVIEW\`)
- List with sizes and SHA-256 checksums, and whether each is new or replaces an old file: `QBANK\_CONTEXT\PC-PENDING\MANIFEST.json`
- A program that puts them in place: `QBANK\QBank App\tools\apply_pc_pending.py`, started by double-clicking `QBANK\QBank App\APPLY-CLOUD-FILES.bat`
- On Google Drive there are only notes, with dated names so they can never clash with a real file: `ME REVIEW\PC-PENDING-APPLY (Drive copy 2026-12-01).md` (this file), `ME REVIEW\AGENTS-2026-12-01.md` (the new rulebook, same text as the `AGENTS.md` in PC-PENDING) and the folder `ME REVIEW\ANTIGRAVITY-HANDOVER (copy of GitHub, 2026-12-01)`. There is also `ME REVIEW\READINGS\_cloud-packs-2026-11-30\` (a README only, left by the cloud reading-pack thread on 2026-11-30; the build skips folders starting with `_`). The program moves all four to `_Archive` once the real files are in place.

The program never deletes. Where a file is replaced, the old one moves to `Desktop\ME REVIEW\_Archive\PC-PENDING replaced <date and time>\` with the same sub-path.

## Drive and GitHub: which copy wins, and how conflicts are avoided

When the PC is back, Google Drive syncs `Desktop\ME REVIEW` with Drive, and Git syncs `Desktop\ME REVIEW\QBANK` with GitHub. To keep the two from fighting:

1. **GitHub wins for everything inside `QBANK`.** The cloud never wrote anything into the Drive copy of `QBANK`, and nobody should: change `QBANK` files only through Git (`git pull`, `git-save.ps1`).
2. **Each file has one real home.** The packs, overviews and new `AGENTS.md` live in GitHub (`QBANK\_CONTEXT\PC-PENDING\`) and reach their places on the PC only through the program. Drive holds no second copy of them.
3. **Drive notes have dated names** (`... 2026-12-01 ...`), so no Drive file has the same name and place as a GitHub or PC file. They are instructions only; if one disagrees with the GitHub copy, the GitHub copy wins. They go to `_Archive` after the program runs.
4. **Safe order:** let Drive finish syncing first (its notes arrive), then `git pull` (the save job does it), then run the program, then sync the app. Do not edit files in the Drive website while the PC is catching up.
5. The old `Desktop\ME REVIEW\AGENTS.md` is replaced by the new one; the old copy and `AGENTS-2026-12-01.md` both go to `_Archive`. Nothing is deleted.

## Steps for John (no AI needed), about 10 minutes


1. Turn the laptop on and connect to the internet. Wait until Google Drive says it is up to date, and about 45 minutes in all. In that time the "QBank Save Work" job downloads the latest project files from GitHub by itself.
2. Open `Desktop\ME REVIEW\QBANK\QBank App\`. If the file `APPLY-CLOUD-FILES.bat` is there, go to step 3. If not, the download has not happened yet: wait another 30 minutes, or open PowerShell, paste this line and press Enter:
   `& "C:\Program Files\Git\cmd\git.exe" -C "$env:USERPROFILE\Desktop\ME REVIEW\QBANK" pull --rebase origin main`
3. Close Excel and Obsidian. Double-click `APPLY-CLOUD-FILES.bat`. It first lists what it will copy (about 612 new files, 9 replacements). Type `Y` and press Enter. It should end with "Done: ... 0 problems."
4. Double-click `QBANK\QBank App\SYNC.bat` and wait until it says "Sync finished OK". The phone then gets the new packs (Settings, Check for updates).

Expect this: the automatic sync may run once before step 3 and briefly remove the new packs from the phone app. They come back after steps 3 and 4. Nothing is lost; every file is also kept in GitHub.

## Steps for an AI (Antigravity, Claude Code or any other)

Follow the project's rules first: `Desktop\ME REVIEW\CLAUDE.md` (and `AGENTS.md`), then `QBANK\_CONTEXT\HANDOFF.md`. Set "Who is working now" before you start. Never delete; never write the workbook except through its scripts.

1. **Get the files.** Make sure `QBANK` is up to date with GitHub `main` (`git -C QBANK pull --rebase origin main`; the save job also does this every 30 minutes). Check that `QBANK\_CONTEXT\PC-PENDING\MANIFEST.json` exists.
2. **Optional but best:** before the first sync, pause the scheduled task "QBank Sync" (Task Scheduler) so it does not build the app without the new packs. Turn it back on after step 4.
3. **Check, then apply.** In `QBANK\QBank App\tools`: `py apply_pc_pending.py` (check only), read the list, then `py apply_pc_pending.py --apply`. It copies new files, archives and replaces changed ones, moves the dated Drive notes to `_Archive`, writes `QBANK\_CONTEXT\PC-PENDING\APPLIED.md`, and rebuilds `WRITING-LADDER.md`. If it reports problems, a file in `PC-PENDING` does not match its checksum: get it again from GitHub and rerun.
4. **Closing check.** `py "QBANK\QBank App\tools\qbank_lint.py" "QBANK"`, then in `QBANK\QBank App`: `node tools\build-data.js` (the pack count should rise by 39 from 103), `node tools\test-logic.js`, `buildtools\node\node.exe --experimental-require-module tools\test-ui.js` (2 old known failures: the Calculus 2 article row and a KaTeX string in P1.3). Then ask John before `SYNC.bat` (or turn the "QBank Sync" task back on).
5. **Records.** Log entry in `_CONTEXT\logs\study-material.md`; in `HANDOFF.md` mark this done; tick the matching Notion roadmap task; `git-save.ps1 -Message "Applied PC-PENDING files"`.

### What the files are, and what each replaces

All paths below are relative to `Desktop\ME REVIEW\READINGS\`. Packs and `Images\` files are **new** (nothing to replace). Each course's `<Code>.0 Course Overview.md` **replaces** the PC's older copy: the new one adds the cloud packs to its pack table; the old copy goes to `_Archive`.

| Course folder | New packs | New figures in `Images\` | Replaced |
|---|---|---|---|
| `Power and Industrial Plant Engineering (PIPE)\Thermodynamics 2\` | P2A.4 Refrigeration and Heat Pump Cycles, P2A.6 Introductory Compressible Flow, P2A.7 Thermodynamic Property Relations | 39 | `P2A.0 Course Overview.md` |
| `Power and Industrial Plant Engineering (PIPE)\Fluid Mechanics\` | P2B.2 to P2B.8 | 95 | `P2B.0 Course Overview.md` |
| `Power and Industrial Plant Engineering (PIPE)\Fluid Machineries\` | P3C.3 to P3C.6 | 43 | `P3C.0 Course Overview.md` |
| `Machine Design, Materials and Shop Practice (MDSP)\Mechanics of Deformable Bodies\` | D3B.2 to D3B.9 | 111 | `D3B.0 Course Overview.md` |
| `Machine Design, Materials and Shop Practice (MDSP)\Machine Elements\` | D4A.1 to D4A.5 | 75 | `D4A.0 Course Overview.md` |
| `Machine Design, Materials and Shop Practice (MDSP)\Materials Science and Engineering\` | D3D.1, D3D.2 | 30 | `D3D.0 Course Overview.md` |
| `Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)\Engineering Economics\` | M5B.1 to M5B.5 | 79 | `M5B.0 Course Overview.md` |
| `Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)\Engineering Management\` | M6.1 to M6.5 | 94 | `M6.0 Course Overview.md` |

Outside READINGS: `Desktop\ME REVIEW\AGENTS.md` is **replaced** by the new version (Antigravity's PC rulebook: it points first to this file, then to the handover in `QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\`). The old one goes to `_Archive`, and so does the Drive note `AGENTS-2026-12-01.md` (same text as the new file).

Everything inside `QBANK` itself (handover docs, `HANDOFF.md`, `START-HERE.md`, `AGENTS.md`, cloud reports) arrives by `git pull` and needs no copying.

### If the program cannot run

Copy by hand: for each file in `QBANK\_CONTEXT\PC-PENDING\ME REVIEW\`, copy it to the same sub-path under `Desktop\ME REVIEW\`. Before overwriting one of the 9 files marked `replace` in `MANIFEST.json`, move the existing file to `Desktop\ME REVIEW\_Archive\PC-PENDING replaced <date>\` with the same sub-path. Then do steps 4 and 5.

## Already done (nothing to do on the PC)

Older notes may still list these as waiting for the PC. They are finished:
- Cloud card verdicts (key-check-v2, text-fix, unchecked-pass batches 1 to 7, sample-check) and the Job 9 closing check: applied to the workbook on 2026-11-26.
- Second check of the generated drill problems: done by Antigravity on 2026-11-26 (219 problems, 0 arithmetic mismatches).
- The verification skill rename: done everywhere; nothing for John to remove or upload.

## Optional follow-ups after the files are in place (any AI, in any order)

1. **Thermodynamics 2 drafts.** Compare the new P2A.4 and P2A.6 with the PC's partial drafts in `_Archive\Old work files\scripts-2026-11-28-thermo2-partial\` and fold in anything better (the cloud versions are complete and checked; the old P2A.6 draft has unchecked numbers).
2. **Page numbers.** Fluid Mechanics packs cite Hibbeler by chapter only; Machine Elements D4A.1 to D4A.3, Engineering Management and Materials Science packs cite standard texts by chapter only. Add page numbers if the books are on the PC.
3. **Card fixes found while writing packs** (use the `verification` and `topic-tagging` skills; details in `QBANK\_CONTEXT\cloud-results\REPORT.md` Jobs 15 to 18 and `cloud-results\packs-materials-science\_work\card-findings.md`): Day Problems 1849 (bond yield keyed 4.375 %, yield to maturity is 5.49 %); MESL Elements 1268 (minimum incorporators: 2 under RA 11232); PIPE Bank 2746 (stem fused from two questions); 19 PIPE Bank 1-2399 cards misfiled under Management (ids 20, 445, 476, 563, 570, 573, 643, 696, 1238, 1270, 1323, 1567, 2094, 2362, 2367, 2745, 2746, 3288, 3429); 13 "twist drill" shop cards filed under Torsion.
4. **Unfinished packs** (can be done in the cloud too): Materials Science D3D.3 to D3D.5, partly drafted in `QBANK\_CONTEXT\cloud-results\packs-materials-science\` (resume with `_work\BRIEF.md`). Then the Notion roadmap order: Manufacturing and Industrial Processes, Industrial Plant Engineering, Power Plant drills, Machine Design 1 follow-ups.

## Where this work came from

The packs were written by the cloud thread "Work through Notion roadmap tasks" (2026-11-29 to 2026-11-30, pull requests 8 to 17), paused by John on 2026-11-30 at 11:00 UTC. Its full log is the Notion page "Handoff (cloud run while the PC is away)" (https://app.notion.com/p/4276a668464681af8123ea99f74b4776) and `QBANK\_CONTEXT\cloud-results\REPORT.md` Jobs 12 to 18. Each course's source packs, figures and `OVERVIEW-ROWS.md` are also kept in `QBANK\_CONTEXT\cloud-results\packs-*\` (do not copy those into READINGS as well; the PC-PENDING copies are the ones to use). Courses with no textbook on Drive were written in Mode B, cite chapters only, and keep one accepted lint error ("no slide/page citations found").

## Where the rest of the context is

`QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\README.md`: the full handover (how John wants the work done, the project's layout, every script, the skills and helpers, the rules, the state on 2026-12-01).
