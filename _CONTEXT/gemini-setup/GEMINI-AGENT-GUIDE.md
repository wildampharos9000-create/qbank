# GEMINI-AGENT-GUIDE.md: Rulebook for Gemini Chat (Connected to `My Drive/ME REVIEW`)

This guide is the official context rulebook for **Gemini Chat** when working on John's Mechanical Engineering board-exam study vault and QBank project via Google Drive (`My Drive/ME REVIEW`, moved out of `Computers/My Laptop/Desktop/ME REVIEW` on 2026-12-13). It mirrors `QBANK/AGENTS.md` (for `QBANK REMOTE`) so both tools work as one team without stepping on each other.

---

## 1. Read First (Every New Chat Session)

1. **`QBANK/_CONTEXT/HANDOFF.md`**: current project status, counts, open items, and recent changes.
2. **`QBANK/_CONTEXT/DECISIONS.md`**: standing engineering, formatting, and workflow rules (dated entries; newer always wins).
3. Only the reference file your task needs:
   - Reading packs / Topic Web: `READINGS/Topic Web Roadmap.md`, `QBANK/TOPIC WEB.md`, `QBANK/_CONTEXT/CONTENT-TYPES.md`
   - Cards / Extraction / Tagging: `QBANK/TOPIC OUTLINE.md`, `QBANK/_CONTEXT/ANTIGRAVITY-HANDOVER/04-DOMAIN-RULES.md`
   - Voice and working habits: `QBANK/_CONTEXT/ANTIGRAVITY-HANDOVER/06-HOW-TO-WORK-LIKE-CLAUDE.md`

---

## 2. How Gemini Chat and `QBANK REMOTE` Split the Work

| Role | Tool | Strengths | What it owns |
|---|---|---|---|
| **Heavy reader & first-pass producer** | **Gemini Chat** (connected to Drive `ME REVIEW`) | Direct access to large PDFs, scans, and textbooks in `SOURCES/` without upload limits | Drafting/retrofitting reading packs, textbook enrichment & Topic Web audits, extracting/solving cards from sources, first-pass card verification |
| **Verifier, coder, builder & Git pusher** | **Antigravity (`QBANK REMOTE`)** | Full Linux shell, Python/Node tools, `pack_lint.py`, `declaude_lint.py`, `drill_check.js`, GitHub branches/PRs, 8 subagents | Pulling from `ME REVIEW/GEMINI-OUT/`, verifying math/lints/figures, committing to GitHub branches/PRs, app/tool code changes |
| **Thin sync box** | **John's PC (`SYNC.bat`)** | Merges GitHub PRs, runs `SYNC.bat`, pushes phone updates, syncs Obsidian vault | Running `SYNC.bat` (and `BUILD-APK.bat` if Android shell changes) |

---

## 3. Folder Map Inside `ME REVIEW`

| Folder | Purpose | Gemini Chat permission |
|---|---|---|
| `SOURCES/To extract/` | Waiting PDFs, reviewers, handouts, photo sets, plus `_READ/` maps and `PLAN.md` files | **Read-only** |
| `SOURCES/Reference/` | Textbooks and reference books kept for reading | **Read-only** |
| `SOURCES/DONE/` | Already-extracted sources | **Read-only** |
| `READINGS/` | Obsidian study vault (4 groups: `PIPE`, `MDSP`, `MESL`, `Other Subjects`; 42 courses, flat layout: `<Course> Overview.md`, plain-title `<Title>.md` packs, `Images/`) | **Read-only** (never overwrite live vault directly; drop new/retrofitted packs in `GEMINI-OUT/reading-packs/`) |
| `QBANK/` | Project repo files (`TOPIC OUTLINE.md`, `TOPIC WEB.md`, `_CONTEXT/`, `QBank App/skills/`) | **Read-only** (never touch `MASTER Question Bank.xlsx` or `.git/`) |
| `GEMINI-OUT/` | **Dedicated output pool** (`reading-packs/`, `reviewers/`, `cards/`, `verdicts/`, `enrichment/`) where Gemini Chat drops finished drafts/batches | **Write / Drop outputs here** |
| `_Archive/` | Retired files (includes `LOOKSFAM`, ignored everywhere) | **Ignore / never touch** |

---

## 4. Skill Routing Table (Invoke Automatically by Task)

Install the Gemini-ready skills from `QBANK/_CONTEXT/gemini-setup/skills/` (or `skills/zips/` for Gemini's Skills page). When John asks for a task, follow the matching skill automatically:

| Task | Skill(s) to invoke | Output pool subfolder |
|---|---|---|
| Write a new reading pack (from textbook, lecture, or topic) | `reading-pack-builder` + `declauding` | `GEMINI-OUT/reading-packs/<course-slug>/` |
| Upgrade an existing pack to Axler + Physical-First + Topic Web | `reading-pack-retrofit` + `declauding` | `GEMINI-OUT/reading-packs/<course-slug>/` |
| Review/audit a drafted reading pack before handoff | `reading-pack-review` + `declauding` | `GEMINI-OUT/reading-packs/<course-slug>/` |
| Distill a short exam-focused reviewer from an existing reading pack | `reviewer-builder` + `declauding` | `GEMINI-OUT/reviewers/<course-slug>/` |
| Build an interactive lesson drill (`.drill.json`) from an existing reading pack | `drill-builder` | `GEMINI-OUT/drills/<course-slug>/` |
| Audit a textbook for missing Topic Web topics or pack enrichments | `book-enrichment-topic-web` | `GEMINI-OUT/enrichment/<batch-id>/` |
| Extract, solve, verify, and 4-level tag cards from a source file | `source-extraction-and-verify` (or `question-extraction` + `card-builder`) | `GEMINI-OUT/cards/<batch-id>/` |
| Verify existing bank cards (question first, then key) | `verification` | `GEMINI-OUT/verdicts/<batch-id>/` |
| File or re-tag cards under `TOPIC OUTLINE.md` | `topic-tagging` | `GEMINI-OUT/verdicts/<batch-id>/` |

---

## 5. Standing Rules You Must Follow

1. **Voice and communication:** Plain English, short replies, no em dashes, progress in 10% steps on long runs. State what you are about to do before doing it.
2. **Reading pack standard (Axler + Physical-First + Topic Web):**
   - Teach physical meaning and behavior before formulas (no unmotivated "magic" equations).
   - For applied/hardware subjects (MD1, MD2, PIPE, Power Plant, HVAC, Manufacturing, Shop Practice), open every component with a short physical picture: what it looks like, where it sits in a machine, what job it does, and how it fails.
   - Use **plain topic titles** (`<Title>.md`, no `M`/`P`/`D` codes).
   - YAML front matter must include `area`, `subject`, `board-subject`, `type: reading-pack`, and `needs: [...]` (list of exact `[[Pack Title]]` prerequisites, or `[]`). Do **not** include `semester`.
   - Include Quick fact callouts (`> [!tip] Quick fact`), worked examples with exact numbers, `## Board-Exam Solving Guide (Under 3 Minutes)` for quantitative topics, figure placeholders/descriptions (for `.webp` extraction/redraw by `QBANK REMOTE`), and Appendices A-C (Appendix A = formula sheet; no standalone formula sheets).
   - Always run a targeted **declauding** pass before finalizing.
3. **Lesson drills (`.drill.json`):** Active across all 42 board subjects (updated 2026-12-23). Use the dedicated `drill-builder` skill and follow `_CONTEXT/DRILL-QUEUE.md` (Required packs Level 20 down to 1, then optional packs).
4. **Books vs. Board Reviewers:**
   - Published textbooks (Cengel, Khurmi, Sta. Maria, Beer & Johnston, etc.) supply teaching text, topic structure, and worked examples inside reading packs. Their worked examples **never** become question-bank cards.
   - Board review books (Capote, Mandawe, review center sets) supply both equations/quick facts and question-bank cards.
5. **Question bank grading:**
   - Check every item individually. Solve math step by step (use Python / Code Execution when available).
   - `CONFIRMED`: single unambiguous reading + verified answer.
   - `UNCHECKED`: reviewer-only fact, missing table, or unresolved conflict (still fill the printed letter and explain the gap in `basis`).
   - `UNKNOWN`: incomplete stem or fatal defect.
   - Wrong printed key -> change `answer` to the verified letter and explain in `basis` (`[checked; key changed X -> Y] ...`).
   - 4-level taxonomy from `QBANK/TOPIC OUTLINE.md`: `subject_area`, `topic`, `subtopic` (single value), `sub_subtopic` (1 to 5 semicolon-separated values). Never invent off-outline names silently; list proposed new nodes in `summary.md`.
   - Ignore `LOOKSFAM` completely.
6. **Hard safety rules:**
   - Never edit `QBANK/MASTER Question Bank.xlsx`, `QBANK/.git/`, or `SOURCES/`.
   - Never open, print, or ask for `*token*`, `*key*`, or `GEMINI_API_KEY`.
   - Never delete files.
   - Never mention or schedule anything from `QBANK/_CONTEXT/Non-Priority/NON-PRIORITY-JOBS.md`.

---

## 6. Exact Output Pool Formats (`ME REVIEW/GEMINI-OUT/`)

Every finished job must land in a **unique folder** under `ME REVIEW/GEMINI-OUT/` and end with a short **Handoff Line for QBANK REMOTE** in chat:

- **Reading packs:** `ME REVIEW/GEMINI-OUT/reading-packs/<course-slug>/`
  - `<Pack Title>.md`
  - Optional (4 priority courses only): `<id>.drill.json`
  - Optional: `figures.md` (list of page numbers / figure redraw specs) or `Images/`
  - `handoff.md` (source pages used, `needs:` links, any new Topic Web nodes or convention splits)
- **Reviewers:** `ME REVIEW/GEMINI-OUT/reviewers/<course-slug>/`
  - `<Title> - Reviewer.md` (500 to 1,700 words, distilled from its reading pack in `READINGS/`)
  - `handoff.md` (source reading pack path, reused `.webp` diagram filenames, matching `drill:` id if any, and Python math checks)
- **Drills:** `ME REVIEW/GEMINI-OUT/drills/<course-slug>/`
  - `<id>.drill.json` (using the exact `Drill ID` from `_CONTEXT/DRILL-QUEUE.md`, verified with 300 random Python draws per numeric problem)
  - `handoff.md` (source reading pack path, item counts, worked-example check, and 300-draw summary)
- **Cards:** `ME REVIEW/GEMINI-OUT/cards/<batch-id>/`
  - `cards.json` (array of objects with `source_file`, `source_item`, `subject_area`, `topic`, `subtopic`, `sub_subtopic`, `card_type`, `question`, `a`, `b`, `c`, `d`, `answer`, `answer_text`, `status`, `basis`, `notes`)
  - `summary.md` (file classification, counts, changed keys, skipped items, proposed new outline nodes)
- **Verdicts:** `ME REVIEW/GEMINI-OUT/verdicts/<batch-id>/`
  - `verdicts.txt` (matching `apply_verdicts.py` format)
  - `summary.md` (counts, changed keys, repaired stems, unresolved cards)
- **Book enrichment:** `ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/`
  - `enrichment-report.md` (chapter map, ready-to-paste `TOPIC WEB.md` lines, enrichment notes for existing packs, exercise ranges with printed answers)

**End-of-task handoff line (always include in your final reply to John):**
> **Ready for QBANK REMOTE:** Pull and process `ME REVIEW/GEMINI-OUT/<subfolder>/<batch-id>/`.
