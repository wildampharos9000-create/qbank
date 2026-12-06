# QBank Canonical Project Context, Status, and Handoff

This is the single live context, status, open-items, and handoff document for John's Mechanical Engineering board-exam study vault and QBank project. Claude Code and Antigravity take turns on it using the rules in `Desktop\ME REVIEW\AGENTS.md` and `Desktop\ME REVIEW\CLAUDE.md`. Keep this file current at the end of every session; move historical details into `QBANK\_CONTEXT\logs\`.

## 1. Session Lock and Links

- **Who is working now:** nobody
- **Last updated:** 2026-12-06 by Antigravity (Gemini 4 Neon)
- **Notion Roadmap (visual task list for John and every AI):** `https://app.notion.com/p/4236a668464681f2962df94bee6e39e2`
- **GitHub repositories:**
  - `wildampharos9000-create/qbank` (private, main project, branch `main`)
  - `wildampharos9000-create/qbank-aistudio` (slim 374-file copy for Google AI Studio Android native app work)
- **Archived context files:** `QBANK\docs\archive-context\` (all superseded status, workflow, prompt, and Drive-copy files moved on 2026-12-06; see its `README.md`)

---

## 2. Workspace Map and Active Reference Files

Workspace root: `C:\Users\mqrkd\Desktop\ME REVIEW\`

| Folder / File | Purpose |
|---|---|
| `QBANK\` | Git checkout of `qbank` (`main` branch). Holds `MASTER Question Bank.xlsx` (PC-only, not in Git), `TOPIC OUTLINE.md`, `TOPIC RULES.json`, `QBank App\` (web/Android app, scripts, skills, subagents, `study\` drills/reviewers, `backups\`), `Reports\`, `docs\archive-context\`, and `_CONTEXT\`. |
| `READINGS\` | Obsidian study vault (4 groups: `PIPE`, `MDSP`, `MESL`, `Other Subjects`). Flat course layout: `<Code>.0 Course Overview.md` + `<Code>.<n> <Title>.md` packs + `Images\`. Drills and reviewers live in `QBank App\study\<course>\`, never in `READINGS`. |
| `SOURCES\` | Outside Git (linked to Google Drive by John): `INBOX\`, `To extract\`, `DONE\`, `Reference\`. Holds Gemini maps and the 4 book `PLAN.md` files under `To extract\_READ\gemini\`. |
| `TUTORS\` | Tutor context files (`MATH TUTOR`, `MD TUTOR`, `PIPE TUTOR`). |
| `_Archive\` | Retired/old files moved here instead of deleting (workbook backups beyond newest 10, old scripts, `LOOKSFAM`, replaced files). |

### Active Files in `QBANK\_CONTEXT\` (only these remain live)

| File / Folder | Role |
|---|---|
| `HANDOFF.md` | This file: single canonical context, state, open items, next steps, and turn-taking lock. |
| `STATE.md` | Auto-rewritten by `QBank App\tools\context.py` at every sync (bank counts, app version, file md5s). Never edit by hand. |
| `WRITING-LADDER.md` | Auto-rewritten by `QBank App\tools\writing_ladder.py` (curriculum order of all 42 courses, pack/drill counts). |
| `DECISIONS.md` | Standing technical decisions and domain rules (dated entries; newer wins). |
| `CONTENT-TYPES.md`, `ROADMAP-ENGINEERING-MATH.md` | Active writing guides for reading packs. |
| `logs\` | Append-only history: `app.md`, `extraction.md`, `study-material.md`, `tools.md`, `auto-changes.md`. |
| `ANTIGRAVITY-HANDOVER\` | 7 durable reference manuals (`README.md`, `01-ARCHITECTURE.md` through `04-DOMAIN-RULES.md`, `06-HOW-TO-WORK-LIKE-CLAUDE.md`, `07-CLAUDE-MEMORY-EXPORT.md`). |
| `PC-PENDING\` | Staged 612 cloud files + `MANIFEST.json` waiting for `QBank App\APPLY-CLOUD-FILES.bat`. |
| `cloud-results\` | Cloud deliverables (`REPORT.md`, `packs-*\`, verdict batches, `drill-recheck`, `bank-audit`). |

---

## 3. Current State Snapshot (2026-12-06)

- **Question bank (`MASTER Question Bank.xlsx`):** **24,537 cards** across 154 sheets, last saved `2026-11-27 19:01`.
  - By group: `MD 7,451`, `MESL 7,939`, `PIPE 9,147`.
  - By status: `CONFIRMED 23,874`, `UNCHECKED 642`, `UNKNOWN 21` (`_QUARANTINE`: 103 rows).
  - Taxonomy: 4 levels (`Subject Area > Topic > Subtopic > Sub-subtopic`: 42 areas, 144 topics, 476 subtopics, 1,331 sub-subtopics), with `M`/`P`/`D` prerequisite ladder codes.
- **Study vault and phone app:**
  - PC `READINGS` currently holds **102 reading packs** across 19 of 42 courses (and 39 lesson drills in `QBank App\study\`).
  - **39 Claude cloud reading packs** (+ 566 figures and 8 updated Course Overviews across 8 courses) are staged in `QBANK\_CONTEXT\PC-PENDING\` waiting to be applied to `READINGS\` via `QBank App\APPLY-CLOUD-FILES.bat`.
  - Note on today's sync: when the PC came back online on `2026-12-06 11:50`, the scheduled "QBank Sync" pushed commits `5b60c131` and `28ccc289`, which temporarily removed the 39 cloud packs from GitHub `app/` and `notes/` because `READINGS\` on the PC did not have them yet. Nothing was lost; all 39 packs remain safely in `PC-PENDING\` and `cloud-results\`, and applying `PC-PENDING` restores them on the next sync.
  - **Unmerged Antigravity remote work:** 3 finished Materials Science packs (`D3D.3` to `D3D.5`, 57 figures) and 3 polished Thermodynamics 2 packs (`P2A.2`, `P2A.3`, `P2A.6`, 5 figures) are waiting in open GitHub PRs #23 and #24.
- **Native Android app (`qbank-aistudio`):** Phases 1 to 9 of `docs/BRIDGE-PLAN.md` / `docs/PHASE-GUIDE.md` are complete. Next is Phase 10a (bank problem cards as keypad drill items), then 10b to 10d, coded by Google AI Studio. Its bundled data predates the 39 cloud packs (refresh with `tools/sync_from_qbank.py` when John wants).
- **Local Git checkout (`QBANK`):** Repaired on `2026-12-06`. Google Drive had created duplicate conflict ref files inside `.git\refs\` (`main (1)`, `main(1)`, `remotes/origin/main (1)`, `remotes/origin/main(1)`), causing local `main` to sit on an orphan commit chain and `git-save.ps1` to fail every 30 minutes. The conflict refs were archived to `_Archive\Git-conflict-refs-2026-12-06\`, the old orphan head was saved on branch `backup/local-orphan-2026-12-06`, and local `main` was cleanly reset onto `origin/main` (`28ccc289`).

---

## 4. Complete Timeline of Work Done So Far

### A. PC Work Through 2026-11-29 Morning
- **Workflow and pipeline:** Workflow batches W1 to W6 completed (2026-11-19). Pipeline Run 1 Phase 1 (inventory), Phase 2 (139 confirmed, 1 parked), Phase 3a (topic map), and Phase 3b (card extraction batches 1 to 37) all completed. Waves A and B (tooling, Gemini-first scripts, skills, `finish_batch.py`) completed.
- **Cloud verdicts applied (2026-11-26):** Applied `key-check-v2`, `text-fix` (174 cards), `unchecked-pass` batches 1 to 7 (489+ cards examined, closing the first pass over all UNCHECKED cards), and `sample-check` (200-card audit showing ~1.6% error rate).
- **Drill recheck (2026-11-26):** Antigravity independently checked all 219 drill problems (`units-*` and `md1-*`) in Python: 0 arithmetic mismatches, 12 range/variety fixes applied.
- **Antigravity setup (2026-11-26):** Configured 8 native Antigravity custom subagents (`QBank App\agents-antigravity\` synced to `.agents\agents\`) and auto-discovered 7 skills (`.agents\skills.json`).
- **Taxonomy and card polish (2026-11-26 to 2026-11-27):** Curated 42 board-exam subjects (18 MESL, 12 PIPE, 12 MDSP), upgraded `TOPIC OUTLINE.md`, `MASTER Question Bank.xlsx`, PC tools, skills, and the app to 4 levels (`Sub-subtopic` added), introduced `M`/`P`/`D` prerequisite ladder numbering, and completed the 20-subject card polish pass (audit warnings dropped `277 -> 72`, 259 temperature signs cleaned, 1,009 `Sub-subtopic` cells filled).
- **App reskin and Course Overviews (2026-11-28):** Antigravity promoted the 2027 Material Expressive reskin into `QBank App\web\` and fixed 7 reported bugs (already live on the phone). Claude Code rewrote all 42 board Course Overviews into one standard layout (originals in `_Archive\Course Overviews before rewrite 2026-11-28\`).
- **PC-written reading packs (through 2026-11-29):** Filed Khurmi MD1/MD2 packs (`14.8`–`14.9`, `15.1`–`15.14`), PIPE ALCO packs + follow-ups (`7.2`), General Mathematics (5 packs), Calculus 1 (6), Chemistry for Engineers (8), Physics for Engineers (8), Calculus 2 (6), Statics of Rigid Bodies (8), Thermodynamics 1 (8 upgraded packs `1.1`–`1.8` alongside `1.9`), and Thermodynamics 2 (`P2A.5`).

### B. Claude Remote Project PRs on GitHub (2026-11-29 to 2026-12-01, while PC was away)

| PR | Branch | Status | Summary |
|---|---|---|---|
| **#8–#14** | `claude/project-thread-snoq7y` | Merged | Wrote reading packs and figures into `_CONTEXT/cloud-results/`: Thermodynamics 2 (`P2A.4`, `P2A.6`, `P2A.7`), Fluid Mechanics (`P2B.2`–`P2B.8`), Fluid Machineries (`P3C.3`–`P3C.6`), Mechanics of Deformable Bodies (`D3B.2`–`D3B.9`), Machine Elements (`D4A.1`–`D4A.5`), Engineering Economics (`M5B.1`–`M5B.5`), Engineering Management (`M6.1`–`M6.5`). |
| **#15** | `claude/project-thread-a7r8jt` | **OPEN** | Adds `_CONTEXT/cloud-results/study-roadmap/STUDY-ROADMAP.md` (`build.py`, `render.py`): full curriculum subtopic checklist and prerequisite chain. Optional merge. |
| **#16** | `claude/project-thread-snoq7y` | Merged | Saved Materials Science `D3D.1`–`D3D.2` finished + `D3D.3`–`D3D.5` partial scratch drafts and findings when John paused the run on 2026-11-30 11:00 UTC. |
| **#17** | `claude/project-thread-snoq7y` | Merged | Filed all 39 completed cloud packs (566 figures, 8 overviews) into GitHub `notes/` and `app/` (version `20261130-234822`). |
| **#18** | `claude/project-thread-xrmyky` | Merged | Wrote the complete Claude to Antigravity handover in `_CONTEXT/ANTIGRAVITY-HANDOVER/` (and Drive copy). |
| **#19–#20** | `claude/project-thread-xrmyky` | Merged | Packaged the 39 cloud packs, 566 figures, 8 Course Overviews, and new `AGENTS.md` into `_CONTEXT/PC-PENDING/` with `MANIFEST.json`, `QBank App/APPLY-CLOUD-FILES.bat`, and `QBank App/tools/apply_pc_pending.py`. |

### C. Claude Code Complete Handoff to Antigravity (2026-12-01)
- John handed primary project ownership from Claude Code to Antigravity on 2026-12-01.
- Claude Code's full handover manuals remain in `QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\` (`01-ARCHITECTURE.md` through `04-DOMAIN-RULES.md`, `06-HOW-TO-WORK-LIKE-CLAUDE.md`, `07-CLAUDE-MEMORY-EXPORT.md`).
- Both tools follow the same turn-taking lock (`Who is working now` in this file) and never edit `MASTER Question Bank.xlsx` concurrently.

### D. Antigravity Remote Conversations and Unmerged PRs (2026-12-02 to 2026-12-06)
Remote cloud sessions ("QBANK REMOTE") cannot push directly to `main`, write to `MASTER Question Bank.xlsx`, or copy files into PC `READINGS\`. Four completed remote jobs are waiting as open GitHub PRs:

| PR | Branch (Commit) | Status | Contents & Checks | Action on PC |
|---|---|---|---|---|
| **#21** | `antigravity/handover-setup-2026-12-02` (`bbec444c`) | **OPEN** | Fixes YAML frontmatter syntax error in `QBank App/skills/reading-pack-builder/SKILL.md` (unquoted colon in `description`), verifies cloud toolchain, and notes `agents-antigravity/*.md` PC tool-name mismatch in Cloud. | **Merge** into `main` |
| **#22** | `antigravity/materials-science-d3d3-d3d5` (`89375719`) | **OPEN** | Earlier Antigravity remote draft of `D3D.3`–`D3D.5` (2,534 insertions). | **Close without merging** (superseded by PR #24) |
| **#23** | `antigravity/thermo2-finish` (`516fbd1c`) | **OPEN** | Finishes missing items on Thermodynamics 2 `P2A.2`, `P2A.3`, `P2A.6`: adds Solving Guides, quick-fact callouts, and 5 PNG figures (`2.2-11`, `2.2-12`, `2.3-37`, `2.3-38`, `2.6-16`) in `_CONTEXT/cloud-results/packs-thermo2-finish/`. `pack_lint.py` passes with 0 errors, 0 warnings. | **Merge** and copy updated packs + 5 PNGs to `READINGS\...\Thermodynamics 2\` |
| **#24** | `antigravity/materials-science-packs` (`9cfd2100`) | **OPEN** | Completes Materials Science `D3D.3` (10,245 words, 21 figs), `D3D.4` (11,935 words, 16 figs), `D3D.5` (11,947 words, 20 figs) in `_CONTEXT/cloud-results/packs-materials-science/` with Python solver scripts, `OVERVIEW-ROWS.md`, and bank findings (`_work/card-findings.md`). `pack_lint.py` shows only the accepted Mode B `no slide/page citations found` error. | **Merge** and copy `D3D.3`–`D3D.5` + 57 PNGs (`4.3-*`..`4.5-*`) + overview rows into `READINGS\...\Materials Science and Engineering\` |

*Note on remote Antigravity edits unable to push:* Any remote Antigravity conversation edits that were not pushed to a GitHub branch remain only in their respective remote chat transcripts and are not in the `qbank` repository. Only the four branches above (`#21`–`#24`) reached GitHub.

---

## 5. Immediate Next Steps on PC (Exact Order)

### Step 1: Apply `PC-PENDING` (39 Claude cloud packs + 566 figures + 8 Course Overviews)
Staged in `QBANK\_CONTEXT\PC-PENDING\ME REVIEW\` with SHA-256 verification in `MANIFEST.json`:

| Course folder (under `Desktop\ME REVIEW\READINGS\`) | New packs | New figures (`Images\`) | Replaced overview |
|---|---|---|---|
| `PIPE\Thermodynamics 2\` | `P2A.4`, `P2A.6`, `P2A.7` | 39 | `P2A.0 Course Overview.md` |
| `PIPE\Fluid Mechanics\` | `P2B.2` to `P2B.8` | 95 | `P2B.0 Course Overview.md` |
| `PIPE\Fluid Machineries\` | `P3C.3` to `P3C.6` | 43 | `P3C.0 Course Overview.md` |
| `MDSP\Mechanics of Deformable Bodies\` | `D3B.2` to `D3B.9` | 111 | `D3B.0 Course Overview.md` |
| `MDSP\Machine Elements\` | `D4A.1` to `D4A.5` | 75 | `D4A.0 Course Overview.md` |
| `MDSP\Materials Science and Engineering\` | `D3D.1`, `D3D.2` | 30 | `D3D.0 Course Overview.md` |
| `MESL\Engineering Economics\` | `M5B.1` to `M5B.5` | 79 | `M5B.0 Course Overview.md` |
| `MESL\Engineering Management\` | `M6.1` to `M6.5` | 94 | `M6.0 Course Overview.md` |

How to run:
1. Close Excel and Obsidian. (Optionally pause the "QBank Sync" scheduled task while applying.)
2. Check first: `py "QBANK\QBank App\tools\apply_pc_pending.py"`
3. Apply: `py "QBANK\QBank App\tools\apply_pc_pending.py" --apply` (or double-click `QBANK\QBank App\APPLY-CLOUD-FILES.bat`). It moves replaced files and `READINGS\_cloud-packs-2026-11-30\` to `_Archive\PC-PENDING replaced <date>\`, writes `_CONTEXT\PC-PENDING\APPLIED.md`, and rebuilds `WRITING-LADDER.md`.

### Step 2: Merge and File Open Remote PRs (#21, #23, #24; close #22; optional #15)
1. Merge PR #21 (`antigravity/handover-setup-2026-12-02`), PR #23 (`antigravity/thermo2-finish`), and PR #24 (`antigravity/materials-science-packs`) on GitHub, then `git -C QBANK pull`. Close PR #22 (`antigravity/materials-science-d3d3-d3d5`) as superseded by #24. Optionally merge PR #15 (`STUDY-ROADMAP.md`).
2. Copy updated `P2A.2`, `P2A.3`, `P2A.6` and 5 PNGs from `_CONTEXT\cloud-results\packs-thermo2-finish\Thermodynamics 2\` into `READINGS\Power and Industrial Plant Engineering (PIPE)\Thermodynamics 2\`.
3. Copy `D3D.3`–`D3D.5` and 57 PNGs (`4.3-*` to `4.5-*`) from `_CONTEXT\cloud-results\packs-materials-science\Materials Science and Engineering\` into `READINGS\Machine Design, Materials and Shop Practice (MDSP)\Materials Science and Engineering\`, and apply `OVERVIEW-ROWS.md` to `D3D.0 Course Overview.md`.
4. Also compare cloud `P2A.4` and `P2A.6` against the PC's partial 2026-11-28 drafts in `_Archive\Old work files\scripts-2026-11-28-thermo2-partial\` and keep any stronger sections (do not copy unchecked numbers from the old `P2A.6` draft).

### Step 3: Closing Check and Phone Sync
1. Run:
   - `py "QBANK\QBank App\tools\writing_ladder.py"`
   - `py "QBANK\QBank App\tools\qbank_lint.py" "QBANK"` (must show 0 HARD violations)
   - In `QBANK\QBank App`: `node tools\build-data.js`, `node tools\test-logic.js`, `buildtools\node\node.exe --experimental-require-module tools\test-ui.js`
2. Ask John before running `QBANK\QBank App\SYNC.bat` (or re-enabling "QBank Sync").
3. Log the work in `_CONTEXT\logs\study-material.md`, update this file, tick completed boxes on Notion, and save with `git-save.ps1`.

### Step 4: Resume Priority Prerequisite Track (Remaining Order)
1. **Manufacturing and Industrial Processes** (prerequisite for Industrial Plant Engineering)
2. **Industrial Plant Engineering** (`PIPE ROADMAP` 11.1, 11.3 to 11.8 + lesson drills)
3. **Power Plant Design with Renewable Energy** (13 remaining lesson-text drills and formula lists: 9.1–9.10, 9.13–9.15)
4. **Machine Design 1** (`14.3`–`14.7` Khurmi additions/Solving Guides, 4 missing-figure sections, arithmetic second-check)
5. Remaining courses down `WRITING-LADDER.md` (with `topic_brief.py`, `study-writer`, Appendix A formula sheet in each pack, and drills only for MD1, MD2, PPE, IPE).

---

## 6. Open Items, Card Findings, and Known Small Problems

### Bank Verification and Tagging Follow-Ups
- **642 UNCHECKED cards:** Every UNCHECKED card was examined once in `unchecked-pass` batches 1 to 7; remaining cards need reviewer tables, Philippine Mechanical Code / PSME text, or maker terms not found online.
- **21 UNKNOWN cards:** Marked `[stem incomplete]` / `[question defect]`; not worked by default.
- **3 weak-source cards held back for John (2026-11-26):** `PIPE Bank 1-2399 #2081` (key D to B, console AC has no cooling tower), `Refresher Set 7 #6`, `Refresher Set 9 #45` (assumed standard steel constants). Confirm or leave.
- **Findings from cloud reading-pack jobs (unapplied to workbook; see `cloud-results\REPORT.md` Jobs 15–18 and `packs-materials-science\_work\card-findings.md`):**
  - `Day Problems 1849`: bond yield keyed 4.375%, yield to maturity is 5.49%.
  - `MESL Elements 1268`: minimum incorporators keyed 5 (old Corporation Code); RA 11232 allows 2.
  - `PIPE Bank 2746`: stem fused from two questions.
  - `Engineering Management.json` index 30 (speed of sound): stem missing "except" for key D.
  - 19 `PIPE Bank 1-2399` cards misfiled under Management (`20, 445, 476, 563, 570, 573, 643, 696, 1238, 1270, 1323, 1567, 2094, 2362, 2367, 2745, 2746, 3288, 3429`) -> `topic-tagging`.
  - 13 "twist drill" shop cards filed under Torsion -> `topic-tagging`.
  - Materials Science findings in `packs-materials-science\_work\card-findings.md`: `MD Terms Refresher #54`, `MD Elements & MCQ #922, #969, #970, #808, #912, #1007`, `Pang Malakasang MD Elements 08 #3, #4`, `MDSP IBONG #887`.
- **Older bank items:** `AERC Day Exams 2 #107` misfiled (Thread forms -> Sheet-metal & press work); `Feb 2022 Board Exam 51` and `PIPE Problems 4 #26` need a source; 8 phone-edited cards from 2026-11-12 have an area but no topic (leave unless John says); remaining `oC` cards outside the 20 polished subjects.

### Known Small Problems and Housekeeping
- **`test-ui.js` 2 old data-only failures:** `Calculus 2` row expected as an article (now has 6 packs); pack `P1.3` has a bad KaTeX string (`20\,^\circ\text{C}`).
- **Chapter-only citations (from cloud jobs with missing/oversized PDFs):** Fluid Mechanics (189 MB Hibbeler PDF unreadable in cloud), Machine Elements `D4A.1`–`D4A.3`, Engineering Management, and Materials Science (`D3D.1`–`D3D.5`). Add page numbers on the PC when textbooks are on hand.
- **Machine Design 1:** 4 sections lack a figure (`14.3` sections 2, 9, 12; `14.7` section 9); arithmetic not independently second-checked.
- **Housekeeping:** `OJT` in `READINGS\Other Subjects` lacks a `semester` property; 9 `Other Subjects` overviews are unnumbered; loose notes in `QBank App\` (`CURRICULUM CROSS-REFERENCE.md`, `PHASE-2-DATA-MODEL-PLAN.md`, `GEMINI-SETUP.md`, unused `TOPIC RULES.json`); frozen test repo `QBank-clone` (2026-11-18) to refresh or retire; `QBANK\.git` should stay excluded from Google Drive sync if possible so Drive conflict refs do not reappear.

---

## 7. Waiting on John (Do Not Chase; Mention Only When Relevant)

- Phone feedback on the Library, Drill, and card browser screens (batches B, C, D).
- Decision on running the 2 optional Khurmi exercise extractor jobs (~650 chapter-end exercises with printed answers in `MACHINE DESIGN BOOK\PLAN.md`; Notion Roadmap marks this "AI decides").
- Decision on the 3 weak-source cards held at UNCHECKED (`PIPE Bank 1-2399 #2081`, `Refresher Set 7 #6`, `Refresher Set 9 #45`).
- Open `Desktop\ME REVIEW\READINGS` as the Obsidian vault (and relink `SOURCES` in Google Drive if desired).

---

## 8. PC-Only Files, Turn-Taking Rules, and Notes for the Other Tool

- **Files only on this PC (not in Git):** Everything under `Desktop\ME REVIEW\SOURCES\` (source books, Gemini maps, 4 book `PLAN.md` files), `QBANK\MASTER Question Bank.xlsx`, `QBank App\backups\`, `_Archive\`, `publish-token.txt`, `gemini-key.txt`. Always work on the `main` checkout of `QBANK`, never a worktree.
- **Workbook safety:** Only the main session writes `MASTER Question Bank.xlsx` (one tool at a time, Excel closed, via `add_cards.py`, `apply_verdicts.py`, or `apply_tags.py`).

### Notes for the other tool
- **2026-12-06 (Antigravity):** Repaired the local `QBANK` Git checkout after Google Drive created duplicate ref files in `.git\refs\` (orphan local `main` saved on `backup/local-orphan-2026-12-06`; local `main` reset cleanly onto `origin/main`). Unified all context, status, and handoff Markdown files into this single canonical `QBANK\_CONTEXT\HANDOFF.md` and archived superseded files (`START-HERE.md`, `OPEN.md`, `README.md`, workflow/batch/prompt docs, `PC-PENDING-APPLY.md`, and 2026-12-01 Drive copies) to `QBANK\docs\archive-context\`. Updated `Desktop\ME REVIEW\AGENTS.md`, `QBANK\_CONTEXT\PC-PENDING\ME REVIEW\AGENTS.md`, and `QBANK\_CONTEXT\PC-PENDING\MANIFEST.json` to match.
- **2026-12-01 (Claude, cloud):** Antigravity is taking over the project. Read `_CONTEXT/ANTIGRAVITY-HANDOVER/README.md` once, then `06-HOW-TO-WORK-LIKE-CLAUDE.md`.
- **2026-11-26 (Antigravity):** 8 native Antigravity subagents in `QBank App\agents-antigravity\` (synced to `Desktop\ME REVIEW\.agents\agents\` via `sync-antigravity-config.ps1`) and `.agents\skills.json`.
- **2026-11-24 (Claude Code):** Vault course folders are flat (`N.0 Course Overview`, `N.1`, `N.2`, no `Reading Packs` folder). Drills and reviewers live in `QBank App\study\<course>\`, never `READINGS\`. Primers are retired.
