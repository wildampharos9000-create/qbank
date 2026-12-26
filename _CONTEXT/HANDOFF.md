# QBank Canonical Project Context, Status, and Handoff

This is the single live context, status, open-items, and handoff document for John's Mechanical Engineering board-exam study vault and QBank project. Claude Code and Antigravity take turns on it using the rules in `Desktop\ME REVIEW\AGENTS.md` and `Desktop\ME REVIEW\CLAUDE.md`. Keep this file current at the end of every session; move historical details into `QBANK\_CONTEXT\logs\`.

## 1. Session Lock and Links

- **Who is working now:** nobody
- **Last updated:** 2026-12-26 04:35 by Antigravity (`QBANK REMOTE`)
- **Notion Roadmap (visual task list for John and every AI):** `https://app.notion.com/p/4236a668464681f2962df94bee6e39e2`
- **GitHub repositories:**
  - `wildampharos9000-create/qbank` (private, main project, branch `main`)
  - `wildampharos9000-create/qbank-aistudio` (native Android Compose app, branch `main`; `app/src/main/assets/` stays cleared for Google AI Studio limits and syncs live from `qbank`)
- **Archived context files:** `QBANK\docs\archive-context\` (all superseded status, workflow, prompt, and Drive-copy files moved on 2026-12-06; see its `README.md`)

---

## 2. Workspace Map and Active Reference Files

Workspace root: `QBANK REMOTE` (PC retired on 2026-12-17; no local PC folder or `SYNC.bat`). Google Drive root is `My Drive/ME REVIEW/`.

| Folder / File | Purpose |
|---|---|
| `qbank/` (`main` branch) | Live master project. Holds `bank/*.json` (live master card bank, 39 files, 24,537 cards), `TOPIC OUTLINE.md`, `notes/` (375 reading packs + figures), `QBank App/` (tools, skills, subagents, `study/` drills and reviewers, `web/`, `backups/`), `app/` (published phone bundle), `Reports/`, `docs/archive-context/`, and `_CONTEXT/`. |
| `My Drive/ME REVIEW/READINGS/` | Live Obsidian study vault (direct writes allowed from `QBANK REMOTE`). Drills and reviewers live in `QBank App/study/<course>/`, never in `READINGS`. |
| `My Drive/ME REVIEW/SOURCES/` | Strictly read-only on Google Drive. |
| `My Drive/ME REVIEW/GEMINI-OUT/` | Strictly read-only output pool (`reading-packs/`, `drills/`, `cards/`, `verdicts/`, `enrichment/`) where Gemini Chat drops finished drafts/batches for `QBANK REMOTE` to pull and verify. |
| `TUTORS/` | Tutor context files (`MATH TUTOR`, `MD TUTOR`, `PIPE TUTOR`). |
| `_Archive/` | Retired/old files moved here instead of deleting. |

### Active Files in `QBANK\_CONTEXT\` (only these remain live)

| File / Folder | Role |
|---|---|
| `HANDOFF.md` | This file: single canonical context, state, open items, next steps, and turn-taking lock. |
| `STATE.md` | Auto-rewritten by `QBank App/tools/context.py` at every sync (bank counts, app version, file md5s). Never edit by hand. |
| `DRILL-QUEUE.md` & `DRILL-WAVE-PROMPTS.md` | Prioritized Lesson Drill queue across all 375 reading packs (282 matched DONE, 17 REQUIRED pending, 76 OPTIONAL pending) plus ready-to-paste wave prompts for Gemini Chat. |
| `TOPIC WEB.md` (in `qbank/`) | Planned topics for unwritten courses with their `needs:` lists; feeds `QBank App/tools/topic_web.py` -> `Topic Web Roadmap.md`. |
| `DECISIONS.md` | Standing technical decisions and domain rules (dated entries; newer wins). |
| `CONTENT-TYPES.md` | Active writing guide for reading packs. |
| `logs/` | Append-only history: `app.md`, `extraction.md`, `study-material.md`, `tools.md`, `auto-changes.md`. |
| `ANTIGRAVITY-HANDOVER/` | 7 durable reference manuals (`README.md`, `01-ARCHITECTURE.md` through `04-DOMAIN-RULES.md`, `06-HOW-TO-WORK-LIKE-CLAUDE.md`, `07-CLAUDE-MEMORY-EXPORT.md`). |
| `gemini-setup/` | Complete Gemini Chat setup (`README.md`, `GEMINI-PERSONA-PROMPT.md`, `GEMINI-AGENT-GUIDE.md`, and 13 packaged skills in `skills/*.md` and `skills/zips/*.zip` including `drill-builder.zip` and refreshed `qbank-assistant.zip`, built by `tools/sync_gemini_skills.py`). |

---

## 3. Current State Snapshot (2026-12-26)

- **Workflow:** PC retired on 2026-12-17. `QBANK REMOTE` is the sole workspace, `bank/*.json` is the live master card bank, and all 11 card/audit/outline/context/skill Python tools now run natively against `bank/*.json` via `QBank App/tools/bank_json_store.py` (with `openpyxl` optional).
- **Question bank (`bank/*.json`, 39 files):** **24,537 cards** across 154 sheets (`MD 7,451`, `MESL 7,939`, `PIPE 9,147`).
  - By status: `CONFIRMED 23,874`, `UNCHECKED 642`, `UNKNOWN 21` (`_QUARANTINE`: 0 rows).
  - By type: `Problem solving 12,367`, `Theory 11,505`, `Direct answer 665` (0 blank types; 915 blank types classified on 2026-12-23).
  - Taxonomy: 4 levels (`42` subject areas, `144` topics, `477` subtopics, `1,333` sub-subtopics; `0` missing topics, `0` missing subtopics after filling 8 missing topics and 19 missing subtopics plus replaying 6 phone `tagChanges`).
  - `qbank_lint.py`: `PASS`, `0` hard violations, `186` tracked-debt warnings.
  - `06-PARSED` audit (2026-12-23): all 423 cards across the 10 `cards.json` batches audited against `bank/*.json` (`0` net-new cards added because all `CONFIRMED` items already exist in the bank; `3,125` raw rows in `excel-new-candidates.json` logged as `QUEUED` in `_CONTEXT/cloud-results/REPORT.md`).
- **Study vault and phone app:**
  - `notes/` holds **375 reading packs** (with **3,130 WebP figures**), `QBank App/study/` holds **291 Exam Reviewers** and **286 Lesson Drills** (10,939 items; 282 / 299 required packs covered = 94%, with 17 required + 76 optional remaining).
  - Reviewer math repair (2026-12-23): fixed **1,694** corrupted subscript `*` characters across 149+ reviewers (`0` remaining) and added `*` subscript lint guards to `pack_lint.py` and `reviewer_lint.py`. Note: 117 potential stripped `_`/`^` before `{` in reviewers were left untouched to avoid guessing subscripts vs exponents.
  - Drill import wave 1 (2026-12-26): pulled **218** unique `.drill.json` files from the 5 `GEMINI-OUT/drills/` folders, normalized 73 `ensure` expressions across 35 files for immediate Android APK compatibility, fixed integer `exact: true` sampling on `AWP1P3`, passed **286 / 286** drills with `drill_check.js --draws 300`, linked all **218** matching Exam Reviewers (`drill: <id>`), and generated all **218** companion `* - Drill.md` files (fixed `ReL_1e5` scientific-notation regex in `drill_to_md.py`). Also hardened `drill.js`, `drill_to_md.py`, `DrillMathEngine.kt`, and `drill-builder/SKILL.md` (`zips/drill-builder.zip` rebuilt).
  - **Published live:** App version **`20261226-043448`** (3,214 files, `Add 218 interactive lesson drills across 38 subjects`). All `test-logic.js` tests pass.
- **Native Android app (`qbank-aistudio`, commit `06fc278`):** Active daily driver (`app/src/main/assets/` intentionally cleared to stay under AI Studio limits; syncs live from `qbank`). Added subject-grouped Review tab (`ReviewGrouping`) with search and `All` / `Unread` / `With drill` chips, Subject-wide Formula Sheet & formula search (`SubjectFormulaSheetEngine`, `SubjectFormulaSheetModal`), and `==`/`!=`/`&&`/`||` support in `DrillMathEngine.calcFormula`. Compiles cleanly and passes all 155 JVM unit tests. (All 218 new drills run over the air on the existing APK; the new UI screens appear on the next APK build.)
- **Phone `tagChanges` sync:** `QBank App/tools/cloud_sync.py` now replays `tagChanges` chronologically (`[2a/6]`) before card field edits (`[2b/6]`), and the 6 pending phone `tagChanges` have been applied to `bank/*.json` and `TOPIC OUTLINE.md`.
- **Web app (`QBank App/web/js/reskin.js`):** Updated Review tab to show Exam Reviewers directly under collapsed subject groups and updated Library Lesson Reviewers grouping to Board Group (`MESL`, `PIPE`, `MDSP`).
- **Dropped/deferred items (2026-12-08):** P2b (`intake` / remaining `UNCHECKED` / `oC` cards) set aside; P4a (page-number citations on chapter-only cloud packs) dropped.
- **Local Git checkout (`QBANK`):** Repaired on `2026-12-06` (old conflict refs archived to `_Archive\Git-conflict-refs-2026-12-06\`).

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
| **#15** | `claude/project-thread-a7r8jt` | **ABANDONED** | Adds `_CONTEXT/cloud-results/study-roadmap/STUDY-ROADMAP.md` (`build.py`, `render.py`). Abandoned per John (2026-12-06). |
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
| **#21** | `antigravity/handover-setup-2026-12-02` (`bbec444c`) | **MERGED** | Fixes YAML frontmatter syntax error in `QBank App/skills/reading-pack-builder/SKILL.md` (unquoted colon in `description`), verifies cloud toolchain, and notes `agents-antigravity/*.md` PC tool-name mismatch in Cloud. | Merged into `main` (2026-12-06) |
| **#22** | `antigravity/materials-science-d3d3-d3d5` (`89375719`) | **SUPERSEDED** | Earlier Antigravity remote draft of `D3D.3`–`D3D.5` (2,534 insertions). | Close without merging on GitHub (superseded by #24) |
| **#23** | `antigravity/thermo2-finish` (`516fbd1c`) | **MERGED** | Finishes missing items on Thermodynamics 2 `P2A.2`, `P2A.3`, `P2A.6`: adds Solving Guides, quick-fact callouts, and 5 PNG figures (`2.2-11`, `2.2-12`, `2.3-37`, `2.3-38`, `2.6-16`) in `_CONTEXT/cloud-results/packs-thermo2-finish/`. | Merged and filed into `READINGS\...\Thermodynamics 2\` (2026-12-06) |
| **#24** | `antigravity/materials-science-packs` (`9cfd2100`) | **MERGED** | Completes Materials Science `D3D.3` (10,245 words, 21 figs), `D3D.4` (11,935 words, 16 figs), `D3D.5` (11,947 words, 20 figs) in `_CONTEXT/cloud-results/packs-materials-science/` with Python solver scripts, `OVERVIEW-ROWS.md`, and bank findings (`_work/card-findings.md`). | Merged and filed `D3D.3`–`D3D.5` + 57 PNGs + `D3D.0` rows into `READINGS\...\Materials Science and Engineering\` (2026-12-06) |

*Note on remote Antigravity edits unable to push:* Any remote Antigravity conversation edits that were not pushed to a GitHub branch remain only in their respective remote chat transcripts and are not in the `qbank` repository. Only the four branches above (`#21`–`#24`) reached GitHub.

---

## 5. Immediate Next Steps on PC (Exact Order)

### Step 1–3: `PC-PENDING`, Remote PRs (#21, #23, #24), and Closing Checks (Done 2026-12-06; John syncing phone)
- `PC-PENDING` applied (`605` files, `8` overviews).
- PRs #21, #23, and #24 merged into `main` and filed into `READINGS\` (`P2A.2`, `P2A.3`, `P2A.6` + 5 PNGs; `D3D.3`–`D3D.5` + 57 PNGs + `D3D.0` overview). Old `P2A.2`, `P2A.3`, `P2A.6` archived to `_Archive\Replaced-by-PR23-24-2026-12-06\`. PR #15 abandoned per John; PR #22 can be closed on GitHub.
- `writing_ladder.py` (42 courses, 23 with packs), `qbank_lint.py` (0 hard violations), `build-data.js` (24,537 questions, 144 packs, 1,629 WebP figures), `test-logic.js` (ALL PASS), and `test-ui.js` (only the 2 known data-only failures) all ran cleanly.
- **Pending user action:** John will run `QBANK\QBank App\SYNC.bat` himself to push the rebuilt data and packs to the phone app.

### Step 4: Priority Prerequisite Track & Vault Status (Done 2026-12-08)
1. ~~**Manufacturing and Industrial Processes**~~ (Done 2026-12-06: `D4B.1`–`D4B.8`, 49 PNG figures, `D4B.0` overview, all checks clean)
2. ~~**Industrial Plant Engineering**~~ (Done 2026-12-07 & 2026-12-08: 7 new packs + 2 retrofitted ALCO packs + drills, all checks clean)
3. ~~**Power Plant Design with Renewable Energy**~~ (Done 2026-12-08: all 15 packs retrofitted with Axler + Physical-First + Quick Facts + companion drills via Gemini + `reading-pack-review`, filed and synced live)
4. ~~**Machine Design 1 & Machine Design 2**~~ (Done 2026-12-08: MD1 `Introduction to Machine Design` + 8 retrofits, MD2 14 retrofits + drills filed and synced live)
5. ~~**Remaining Topic Web courses**~~ (Done 2026-12-08: all 52 new Gemini drafts reviewed and filed; `Topic Web Roadmap.md` at 210/210 topics with 0 planned).

---

## 6. Open Items, Card Findings, and Known Small Problems

### Bank Verification and Tagging Follow-Ups
- **642 UNCHECKED cards:** Every UNCHECKED card was examined once in `unchecked-pass` batches 1 to 7; remaining cards need reviewer tables, Philippine Mechanical Code / PSME text, or maker terms not found online.
- **21 UNKNOWN cards:** Marked `[stem incomplete]` / `[question defect]`; not worked by default.
- **3 weak-source cards held back for John (2026-11-26):** `PIPE Bank 1-2399 #2081` (key D to B, console AC has no cooling tower), `Refresher Set 7 #6`, `Refresher Set 9 #45` (assumed standard steel constants). Confirm or leave.
- **Cloud reading-pack card findings (applied 2026-12-08):** All 6 verdicts and 33 topic-tag fixes from `cloud-results\REPORT.md` Jobs 15-18 and `packs-materials-science\_work\card-findings.md` have been applied to `MASTER Question Bank.xlsx`.
- **Deferred/older bank items:** Remaining `UNCHECKED` / `oC` cards and `intake` (P2b) are set aside per John (2026-12-08). 8 phone-edited cards from 2026-11-12 have an area but no topic (leave unless John says).

### Known Small Problems and Housekeeping
- **Image/figure & `test-ui.js` fixes (2026-12-08):** MD1 figure links and legacy PNG/`study/` leftovers cleaned up; `test-ui.js` updated.
- **P3 Axler / Solving Guide audit (2026-12-08):** Audit showed 210/210 lesson packs are on the Axler standard, and Solving Guides were appended to the final 3 PIPE packs (`Combustion and Flue Gas Analysis.md`, `Fuels and Their Properties.md`, `Fans and Blowers.md`) for 210/210 parity.
- **Gemini Spark `04-SOURCES` pipeline (2026-12-09 19:32, PAUSED):** Completed 8 calibration runs (`Cal-1`..`Cal-8`) + **Plan Wave 1** (`PW1-1`..`PW1-5`: 12% 5h, +22 cards) + **Plan Wave 2** (`PW2-1`..`PW2-5`: 18% 5h, +227 cards) + **Plan Wave 3** (`PW3-1`..`PW3-5`: 14% 5h, +92 cards; **423 total cards** in `06-PARSED/` so far + 3,125 Excel candidates in `06-PARSED\excel-new-candidates.json`; Gemini weekly at 37% before 9:32 PM reset). **Paused** per John to save Antigravity weekly quota (`~18%` remaining). **Plan Wave 4** (`PW4-1`..`PW4-3` at 10 PM–12 AM, plus `PW4-4`/`PW4-5` at 1–2 AM) was queued on `gemini.google.com/scheduled` for overnight execution. **Next when resuming:** (1) Check `06-PARSED/` for `P1-GRP-051`, `P1-GRP-047`, `P1-REV-002`, `P1-REV-009`, `P1-REV-011`; (2) check `gemini.google.com/usage` (`--current-used`) before & after each wave; (3) continue `QUEUE-SOURCES.md` (`81` batches remaining) and import verified `cards.json` + `excel-new-candidates.json` via `add_cards.py`.
- **Housekeeping:** 9 `Other Subjects` overviews are unnumbered; frozen test repo `QBank-clone` (2026-11-18) to refresh or retire; `QBANK\.git` should stay excluded from Google Drive sync if possible so Drive conflict refs do not reappear.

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
- **2026-12-26 (Antigravity, `QBANK REMOTE`):** Pulled all 218 unique `.drill.json` files from the 5 `My Drive/ME REVIEW/GEMINI-OUT/drills/` folders (`1_ecdyD8yARtsEkW6UBpzQitoE2A3i6nk`, `1R7Jeffvq0BMYuX2ewXpL1MQajiymXjsu`, `1RiRBLbx6R_EW4Q6iIpe7Xk34IldAUdlk`, `16GE-Qk3plSQ07_GsNOB_SdXt-LcqFPZ4`, `136o_Y-_XwBSE6zBHoqbKdAd0qFN3Oh0O`). Rewrote 73 `ensure` expressions across 35 files to legacy universal syntax (`abs(L - R) > 1e-9`, `< 1e-9`, split `&&`, `max(...) > 0`) so all 218 drills run immediately over the air on the existing Android APK. Added `"exact": true` to integer ranges on `AWP1P3` (`gmath-algebraic-word-problems-and-rate.drill.json`, verified 1,000 draws). Validated **286 / 286** active drills with `drill_check.js --draws 300`, linked `drill: <id>` in all **218** matching `* - Reviewer.md` files, and generated all **218** companion `* - Drill.md` notes (fixed `ReL_1e5` scientific-notation regex and complex/bool handling in `drill_to_md.py`). Also added `==`, `!=`, `&&`, `||` support to `QBank App/web/js/drill.js` and `qbank-aistudio` `DrillMathEngine.kt` (`06fc278`, 155/155 JVM unit tests passing, zero changes in `app/src/main/assets/`), updated `drill-builder/SKILL.md` (and rebuilt `zips/drill-builder.zip`), refreshed `_CONTEXT/DRILL-QUEUE.md` (286 active drills, 282 matched DONE, 17 REQUIRED pending, 76 OPTIONAL pending) and `_CONTEXT/DRILL-WAVE-PROMPTS.md`, logged `gemini-drills-import-1` in `_CONTEXT/cloud-results/REPORT.md`, passed `qbank_lint.py` (0 hard violations) and `test-logic.js` (all pass), and published live app version **`20261226-043448`** (3,214 files, 375 packs, 291 reviewers, 286 drills / 10,939 items, 3,130 WebP figures).
- **2026-12-23 (Antigravity, `QBANK REMOTE`):** Completed immediate fixes, drill queue setup, native Android UI upgrade, and bank/tool cleanup after PC retirement (2026-12-17). Merged Power Plant drills into `Power Plant Engineering/` (23/23 passing `drill_check.js`), added `drill-builder` skill (+ `drill-builder.zip`, 13 Gemini skills packaged), generated `_CONTEXT/DRILL-QUEUE.md` and `_CONTEXT/DRILL-WAVE-PROMPTS.md` for local PC Gemini Chat browser runs. Repaired 1,694 corrupted subscript `*` characters across 149+ Exam Reviewers (0 left; 117 potential stripped `_`/`^` before `{` left untouched to avoid guessing) and added `*` subscript lint guards to `pack_lint.py` and `reviewer_lint.py`. Added `apply_tag_changes_to_bank` to `cloud_sync.py` and replayed 6 pending phone `tagChanges`. Migrated 11 card/audit/outline/context/skill Python tools off retired `MASTER Question Bank.xlsx` onto `bank/*.json` via `bank_json_store.py`. Cleaned 8 missing topics, 19 missing subtopics, and 915 blank types (`0` remaining each), synced `TOPIC OUTLINE.md` and `bank/README.md`, audited all 423 cards across the 10 `06-PARSED` batches (`0` net-new cards added; `3,125` raw `excel-new-candidates.json` rows logged as `QUEUED` in `_CONTEXT/cloud-results/REPORT.md`). Updated `QBank App/web/js/reskin.js` Review/Library grouping, pushed `qbank-aistudio` `fd49b64` (subject-grouped Review tab + Subject-wide Formula Sheet & search; 154/154 JVM unit tests passing, zero changes under `app/src/main/assets/`), passed `qbank_lint.py` (0 hard violations) and `test-logic.js` (all pass), and published live app version `20261223-060019` (3,214 files, 375 packs, 291 reviewers, 68 drills, 3,130 WebP figures).
- **2026-12-13 (Antigravity, Google Drive path update):** John moved `ME REVIEW` on Google Drive from `Computers/My Laptop/Desktop/ME REVIEW` to **`My Drive/ME REVIEW`**. Updated all live references in `QBANK\AGENTS.md`, `Desktop\ME REVIEW\AGENTS.md`, `GEMINI-OUT\README.md`, `QBANK\_CONTEXT\gemini-setup\*` (and rebuilt all 12 Gemini skills including `qbank-assistant.zip`), `QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\01-ARCHITECTURE.md` / `03-SKILLS-HELPERS-PLUGINS-PORTING.md` / `07-CLAUDE-MEMORY-EXPORT.md`, `DECISIONS.md`, and `logs\tools.md`. Also clarified in `QBANK\AGENTS.md` that `QBANK REMOTE` reads `My Drive/ME REVIEW/` via the `gdrive` CLI / Drive resource strictly read-only.
- **2026-12-11 (Antigravity, QBANK REMOTE + Gemini Chat migration):** Configured the remote-first Option A workflow so primary work moves to `QBANK REMOTE` while Gemini Chat offloads heavy reading/drafting into `ME REVIEW\GEMINI-OUT\` (`reading-packs\`, `cards\`, `verdicts\`, `enrichment\`). Created `QBANK\_CONTEXT\gemini-setup\` (`README.md`, `GEMINI-PERSONA-PROMPT.md`, `GEMINI-AGENT-GUIDE.md`, and 11 Gemini-ready `.md` + `.zip` skills generated by `tools\sync_gemini_skills.py`) and updated `QBank App\skills\gemini-web-skills\`. Updated `gemini_parse.py` and `gemini_draft.py` (cloud auto-output to `_CONTEXT/cloud-results/_gemini/`, `--out` flag, `GEMINI_API_KEY` env var), updated `build-data.js` (`bank/*.json` + `notes/` cloud fallback), updated all 8 helpers in `QBank App\agents-antigravity\` for dual cloud/PC execution (synced via `sync-antigravity-config.ps1`), and updated `QBANK\AGENTS.md`, `Desktop\ME REVIEW\AGENTS.md`, `DECISIONS.md`, and `logs\tools.md` (including the hard commit-and-push-every-checkpoint rule). All checks pass (`qbank_lint.py` 0 hard, `build-data.js` 24,537 cards / 210 packs, `test-logic.js` ALL PASS).
- **2026-12-10 (Antigravity, Topic Web dependent files):** Updated all 42 `<Course> Overview.md` files in `READINGS\` with their written reading packs (replacing stale "No reading packs written yet." lines on 16 courses) and a `### Planned and optional topics (Topic Web)` section listing the 79 required planned topics and 87 `(optional)` topics from `QBANK\TOPIC WEB.md`. Updated `READINGS\ME BOARDS - Master Topic Index.md` (376 topics), `QBANK\_CONTEXT\DECISIONS.md`, and synced `TOPIC WEB.md` + the 4 Topic Web maps to `GEMINI-READING-PACKS-BUNDLE\`. No new reading packs written yet. Re-ran `topic_web.py`, `qbank_lint.py`, `build-data.js`, and `test-logic.js` (all passing).
- **2026-12-12 (Antigravity):** **Refreshed `H:\My Drive\GEMINI-READING-PACKS-BUNDLE` for the expanded `TOPIC WEB.md` (376 topics total: 210 existing + 79 new core/bridge + 87 new `(optional)`).** Rebuilt `READINGS\Topic Web Roadmap.md`, mirrored `READINGS\` into `01-READING-PACKS\`, refreshed `02-SKILLS\` and `03-CONTEXT-AND-RULES\`, and updated `README-START-HERE.md` so core/bridge topics pull from `01-READING-PACKS/` + `04-SOURCES/` while `(optional)` topics use research/deep-research skills (no tasks scheduled yet).
- **2026-12-10 (Antigravity, Topic Web expansion):** Expanded `QBANK\TOPIC WEB.md` across all 42 courses with **79 required prerequisite-bridge and Machine-Design-style split topics** (Refrigeration +5, Air-Conditioning +4, Heat Transfer +5, Machine Shop Theory +4, Advanced Math +4, Physics +3, Dynamics +3, General Math +3, Materials Science +2, Combustion +2, Control +2, Vibration +2, Engineering Drawing +2, Workshop +2, Basic Electrical +2, Basic Electronics +2, DC/AC Machinery +2, EDA +2, Engineering Management +2, ME Laws +2, MD2 +2, Thermo 2 +2, and 1 bridge topic each in Thermo 1, Fluid Mechanics, Fluid Machineries, PPE, IPE, Renewable Energy, CAD, Deformable Bodies, Machine Elements, Manufacturing, Mechatronics, MD1, Calc 1, Calc 2, DE, CFP, Chemistry, Statics, Engineering Economics, BOSH) plus **87 `(optional)` expanded-learning topics** (2 to 3 per course on all 42 courses). Rewired `needs:` on 6 packs (`OSH legislation, HIRAC & industrial hygiene` -> Level 2, `Fire protection & industrial safety` -> Level 5, plus `Gas Power Cycles`, `Refrigeration and Heat Pump Cycles`, `Fuels and Their Properties`, and `Compressors` un-bottlenecked from Thermo 1's ALCO synthesis pack while keeping both the Thermo 1 and Fluid Mechanics ALCO packs intact for their 89 worked Philippine Board problems). Updated `topic_web.py` to label and count `(optional)` topics separately.
- **2026-12-10 (Antigravity):** Updated `topic_web.py` to also generate dedicated per-group Topic Webs (`MESL Topic Web.md` with 77 topics, `PIPE Topic Web.md` with 67 topics, `MDSP Topic Web.md` with 66 topics) inside each group folder and linked them from `Topic Web Roadmap.md` and `Home.md`.
- **2026-12-10 (Antigravity):** Archived the 3 old group roadmaps (`MDSP ROADMAP.md`, `MESL ROADMAP.md`, `PIPE ROADMAP.md`), `WRITING-LADDER.md`, `ROADMAP-ENGINEERING-MATH.md`, and `tools\writing_ladder.py` to `_Archive\Old-Roadmaps-2026-12-10\`. Updated `READINGS\Home.md`, `How To Use This Vault.md`, `ME BOARDS - Master Topic Index.md`, and 9 Course Overviews to point to `Topic Web Roadmap.md` instead of the old roadmaps/ladder codes. Rebuilt `topic_web.py` (210/210), `qbank_lint.py` (0 hard violations), `build-data.js`, and `test-logic.js` (ALL PASS).
- **2026-12-08 (Antigravity):** **All Gemini Spark drafts and 4-priority-subject retrofits reviewed, filed, and synced live (`20261208-160407`).** Added new project skills `reading-pack-review` and `reading-pack-retrofit` in `QBank App\skills\`. Filed all 52 new planned-topic packs (46 on 2026-12-07 + 6 on 2026-12-08) and all 39 priority retrofits (8 MD1, 14 MD2, 15 PPE, 2 IPE + drills) into `READINGS\` and `QBank App\study\`. Fixed `topic_web.py` (`:`/`-` normalization) and merged the two duplicate MESL folders (`Advanced Engineering Mathematics` -> `Advanced Mathematics for ME`, `ME Laws, Contracts, and Ethics` -> `ME Laws, Ethics, Codes and Standards`); `Topic Web Roadmap.md` is now **210/210 topics placed, 0 planned, 0 missing needs, 0 loops**. Note: `build-data.js` flags `pack image not found` on some `.webp` image links in 5 MD1 packs (`Cotter and Knuckle Joints`, `Keys and Couplings`, `Mechanical Springs`, `Shaft Design`, `Variable Stresses and Fatigue`) and 2 PPE packs (`Power Plant Economics`, `Variable Load Problems`) whose files in `Images\` are still `.png` or differently named — worth checking next.
- **2026-12-07 (Antigravity):** **Gemini Spark (`Task` mode) cloud reading-pack pipeline set up on Google Drive (`H:\My Drive\GEMINI-READING-PACKS-BUNDLE`, local copy at `Desktop\ME REVIEW\GEMINI-READING-PACKS-BUNDLE`).**
  - Bundle layout: `01-READING-PACKS\` (159 packs + figures + `Topic Web Roadmap.md`), `02-SKILLS\` (`reading-pack-builder`, `declauding`, `agents/study-writer.md`, `agents/qbank-textbook.md`, `.zip` packages), `03-CONTEXT-AND-RULES\` (`CLAUDE.md`, `AGENTS.md`, `HANDOFF.md`, `DECISIONS.md`, `CONTENT-TYPES.md`, `TOPIC WEB.md`, `TOPIC OUTLINE.md`, `04-DOMAIN-RULES.md`, `06-HOW-TO-WORK-LIKE-CLAUDE.md`), `04-SOURCES\` (full copy of `SOURCES\`), `05-DRAFTS\` (output drop folder), `README-START-HERE.md`, and `QUEUE.md`.
  - Updated Gemini's saved Skills (`https://gemini.google.com/customize/skills`) to match the 2026-12-06 PC masters: `reading-pack-builder` (35,753 chars), `declauding` (23,701 chars), and `study-writer` (6,966 chars).
  - **Existing drafts in `05-DRAFTS\`:** 10 folders already drafted (`Engineering drawing & standards`, `ME laws, codes & professional practice`, `Electrical fundamentals & circuits`, `Probability & statistics`, `ODE Fundamentals and Qualitative Analysis`, `Advanced math- matrices, vectors & complex numbers`, `Energy resources & Philippine framework`, `Kinematics of particles`, `Energy management & auditing`, plus `Machine Design 1\Introduction to Machine Design (raw).md` + `md1-intro.drill.json` which passed `pack_lint.py` 0 errors/0 warnings and `drill_check.js`; `Computer fundamentals` only has `.gdoc` / `.drill.json` and is queued for clean `.md` rewrite).
  - **Active Gemini Cloud runs & schedule (`https://gemini.google.com/scheduled`):** Wave 0 running now (`Hand tools & bench work`, `First-Order ODEs`); 23 tasks scheduled in Gemini Cloud (`Wave 1` Dec 7 8:00 AM x7, `Wave 2` Dec 7 2:00 PM x7, `Wave 3` Dec 7 8:00 PM x7 finishing all priority-4 prerequisites, `Wave 4` Dec 8 2:00 AM x2); 17 remaining tasks (`Wave 4` x5, `Wave 5` x7, `Wave 6` x5) paused as `PENDING` in `QUEUE.md` per John. Once drafts land in `05-DRAFTS\`, run `pack_lint.py`, `declaude_lint.py`, `.webp` figure checks, file into `READINGS\`, and rebuild `topic_web.py`.
- **2026-12-06 (Antigravity):** **Topic Web replaced `M`/`P`/`D` ladder codes and `WRITING-LADDER.md`.** All 152 packs and 42 Course Overviews in `READINGS\` now use plain titles (`<Title>.md`, `<Course> Overview.md`) and `needs:` front matter; `READINGS\Topic Web Roadmap.md` (203 topics, 20 levels) is rebuilt by `QBank App\tools\topic_web.py` from pack `needs:` and `QBANK\TOPIC WEB.md`. Archived all 40 legacy `Notes\` topic-index folders to `_Archive\Notes-topic-indexes-2026-12-06`. **Claude Code:** please update `QBank App\agents\study-writer.md` to reference `READINGS\Topic Web Roadmap.md` and plain pack titles instead of `WRITING-LADDER.md`.
- **2026-12-06 (Antigravity):** Updated `reading-pack-builder\SKILL.md` (and synced to `.claude\skills`) with John's new **Axler + Physical-First** writing approach: teach meaning/behavior before formulas, open every hardware/machine part with a short physical picture (what it looks like, where it lives, what job it does, how it breaks), and tie materials/proportions/practical details to *why*. Also logged the standing rule in `DECISIONS.md` and queued a retrofit pass for all 152 previously written packs after the current writing run finishes.
- **2026-12-06 (Antigravity):** Repaired the local `QBANK` Git checkout after Google Drive created duplicate ref files in `.git\refs\` (orphan local `main` saved on `backup/local-orphan-2026-12-06`; local `main` reset cleanly onto `origin/main`). Unified all context, status, and handoff Markdown files into this single canonical `QBANK\_CONTEXT\HANDOFF.md` and archived superseded files (`START-HERE.md`, `OPEN.md`, `README.md`, workflow/batch/prompt docs, `PC-PENDING-APPLY.md`, and 2026-12-01 Drive copies) to `QBANK\docs\archive-context\`. Updated `Desktop\ME REVIEW\AGENTS.md`, `QBANK\_CONTEXT\PC-PENDING\ME REVIEW\AGENTS.md`, and `QBANK\_CONTEXT\PC-PENDING\MANIFEST.json` to match.
- **2026-12-01 (Claude, cloud):** Antigravity is taking over the project. Read `_CONTEXT/ANTIGRAVITY-HANDOVER/README.md` once, then `06-HOW-TO-WORK-LIKE-CLAUDE.md`.
- **2026-11-26 (Antigravity):** 8 native Antigravity subagents in `QBank App\agents-antigravity\` (synced to `Desktop\ME REVIEW\.agents\agents\` via `sync-antigravity-config.ps1`) and `.agents\skills.json`.
- **2026-11-24 (Claude Code):** Vault course folders are flat (no `Reading Packs` folder; since 2026-12-06, `<Course> Overview.md` and plain-title `<Title>.md` packs with no `M`/`P`/`D` codes). Drills and reviewers live in `QBank App\study\<course>\`, never `READINGS\`. Primers are retired.
