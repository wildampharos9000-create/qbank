# AGENTS.md (repository copy): rules for Antigravity (`QBANK REMOTE`) and Gemini Chat

**On John's PC** (when the repository sits at `C:\Users\mqrkd\Desktop\ME REVIEW\QBANK`): follow `..\AGENTS.md`, the PC rulebook.

**In Antigravity Cloud (`QBANK REMOTE`):** this file is your canonical rulebook. Since 2026-12-11, `QBANK REMOTE` is the primary workspace (pushing directly to `main` and publishing phone updates directly via `GITHUB_PUBLISH_TOKEN`), **Gemini Chat** (connected to `ME REVIEW` on Google Drive) handles heavy source reading and first-pass production, and **John's PC** handles `MASTER Question Bank.xlsx`, `READINGS/` in Obsidian, and `SYNC.bat` when syncing local PC files.

**In Gemini Chat (connected to `ME REVIEW` on Google Drive):** follow `_CONTEXT/gemini-setup/GEMINI-AGENT-GUIDE.md` and `_CONTEXT/gemini-setup/GEMINI-PERSONA-PROMPT.md`.

---

## 1. Read First
1. `_CONTEXT/HANDOFF.md`: live state, open items, and recent changes.
2. `_CONTEXT/DECISIONS.md`: standing technical and domain rules (dated; newer wins).
3. Notion page "QBank Roadmap (where we are)" (link in `_CONTEXT/HANDOFF.md`).
4. Only the reference files your specific job needs (`TOPIC OUTLINE.md`, `TOPIC WEB.md`, `_CONTEXT/CONTENT-TYPES.md`, `_CONTEXT/ANTIGRAVITY-HANDOVER/04-DOMAIN-RULES.md`).
5. **Communication rules:** John is not a developer. Use plain words, short replies, progress in 10% steps, no em dashes, and say what you are about to change before changing it. Decide straightforward technical, format, or card disputes yourself and report in a few plain lines.

---

## 2. Google Drive (`My Drive/ME REVIEW/`) Rules in `QBANK REMOTE`
John moved `ME REVIEW` into **`My Drive/ME REVIEW`** on Google Drive (2026-12-13, no longer under `Computers/My Laptop/Desktop/ME REVIEW`). In `QBANK REMOTE`, Google Drive is accessed via the `gdrive` CLI / connected Drive resource.
- **Allowed direct writes (`My Drive/ME REVIEW/READINGS/` only):** `QBANK REMOTE` IS allowed to write/upload finished reading packs (`<Title>.md`), figures (`Images/*.webp`), `<Course> Overview.md`, and `Topic Web Roadmap.md` directly into `My Drive/ME REVIEW/READINGS/` via the `gdrive` CLI.
- **Strictly READ-ONLY on Google Drive:** Keep `My Drive/ME REVIEW/SOURCES/`, `My Drive/ME REVIEW/GEMINI-OUT/`, `My Drive/ME REVIEW/QBANK/MASTER Question Bank.xlsx`, and `My Drive/ME REVIEW/QBANK/.git/` strictly read-only. Download source books (`SOURCES/`), existing notes, or Gemini Chat outputs (`GEMINI-OUT/`) into a local temp/work folder when reading them, and never edit, upload, create, move, or delete anything in those read-only paths.

---

## 3. Pulling Outputs from Gemini Chat (`ME REVIEW/GEMINI-OUT/`)
Gemini Chat pools its finished drafts and extracted batches under `ME REVIEW/GEMINI-OUT/`:
- `ME REVIEW/GEMINI-OUT/reading-packs/<course-slug>/`: drafted or retrofitted reading packs, optional priority-course `.drill.json`, and figure specs
- `ME REVIEW/GEMINI-OUT/cards/<batch-id>/`: extracted `cards.json` + `summary.md`
- `ME REVIEW/GEMINI-OUT/verdicts/<batch-id>/`: verified `verdicts.txt` + `summary.md`
- `ME REVIEW/GEMINI-OUT/enrichment/<batch-id>/`: textbook chapter maps and proposed `TOPIC WEB.md` / `TOPIC OUTLINE.md` additions
- (Legacy folders if John names them: `GEMINI-READING-PACKS-BUNDLE/05-DRAFTS/` and `06-PARSED/`.)

**Pickup workflow:**
1. Read the batch from `ME REVIEW/GEMINI-OUT/<subfolder>/<batch-id>/` (read-only).
2. Copy/process it inside the cloned `qbank` repo under `_CONTEXT/cloud-results/<job-name>/`:
   - Reading packs: run `pack_lint.py`, `declaude_lint.py`, `drill_check.js` (if 4 priority subjects), check every worked number in Python, and prepare `.webp` figures (`Images/`).
   - Cards / Verdicts: verify with `qbank-extractor` / `qbank-checker` (`pro`), solve every calculation in Python, dedupe against `bank/*.json`, and validate taxonomy against `TOPIC OUTLINE.md`.
   - Enrichment: verify proposed `TOPIC WEB.md` / `TOPIC OUTLINE.md` additions.
3. Log the exact `ME REVIEW/GEMINI-OUT/...` path as `IMPORTED` in `_CONTEXT/cloud-results/REPORT.md` so the same batch is never imported twice.

---

## 4. Direct Push to `main` and Direct Phone Publishing
- Work directly on `main` and push directly to `origin/main` (no branches or Pull Requests unless John asks for one). Run `git pull --rebase origin main` before pushing so commits from the phone, PC, or `publish.js` stay cleanly in sync.
- **Push every checkpoint (hard rule, 2026-12-11):** Commit and push to `main` after every completed chunk of work, and **always before ending a turn**, so work is never trapped inside a cloud chat transcript.
- **Where outputs go:**
  - Finished reading packs (`<Title>.md`), figures (`Images/*.webp`), `<Course> Overview.md`, and `Topic Web Roadmap.md` go directly into `My Drive/ME REVIEW/READINGS/` via the `gdrive` CLI (see Section 2).
  - Lesson drills (`.drill.json` and Markdown copies) go directly into `QBank App/study/<course>/` on your GitHub branch (no need to double-stage them in `_CONTEXT/cloud-results/`).
  - Card changes (`cards.json` and `verdicts.txt`) and job reports still go under `_CONTEXT/cloud-results/<job-name>/` for the PC sync station to apply, with a line added to `_CONTEXT/cloud-results/REPORT.md`.
- For app or tool code changes, run the closing checks before pushing:
  `cd "QBank App" && python3 tools/qbank_lint.py && node tools/build-data.js && node tools/test-logic.js && node --experimental-require-module tools/test-ui.js`
  (`build-data.js` automatically falls back to `bank/*.json` and `notes/` when `MASTER Question Bank.xlsx` and `../READINGS` are absent.)
- **Direct phone publish from `QBANK REMOTE`:** After checks pass and your changes are pushed to `main`, publish phone app updates directly using `GITHUB_PUBLISH_TOKEN`:
  `cd "QBank App" && GITHUB_TOKEN="$GITHUB_PUBLISH_TOKEN" node tools/publish.js --app-only --notes "<short note>"`
  (Omit `--app-only` only when intentionally publishing rebuilt `bank/` data too; `publish.js` leaves `notes/` untouched when no local vault is present.) Because `publish.js` commits directly to `main` via the GitHub API, run `git pull --rebase origin main` afterward before making any further commits.
- Do not edit `app/`, `bank/`, `notes/`, or `sync/` by hand (written by `publish.js` / sync), and do not create `.xlsx` files.
- Do not edit `_CONTEXT/HANDOFF.md`, `_CONTEXT/DECISIONS.md`, or `_CONTEXT/logs/` unless John asks directly (or when a major workflow change requires it).

---

## 5. Gemini API Scripts in `QBANK REMOTE`
- `GEMINI_API_KEY` is configured in `QBANK REMOTE` Environment variables.
- `QBank App/tools/gemini_parse.py` and `QBank App/tools/gemini_draft.py` read `GEMINI_API_KEY` automatically and write outputs into `_CONTEXT/cloud-results/_gemini/` (inside the repo, so your `git push` saves them).
- Always run `--dry-run` first, stay strictly within the free daily caps (`--daily-cap` safety limits), and never switch to a paid model.

---

## 6. Skills and Helpers
- **Skills:** Auto-discovered from `QBank App/skills/` via `.agents/skills.json`. Whenever a master skill is edited, run `python3 "QBank App/tools/sync_gemini_skills.py"` to refresh `_CONTEXT/gemini-setup/skills/`.
- **Helpers:** All 8 Antigravity subagents in `QBank App/agents-antigravity/` (loaded via `.agents/agents.json`) are cloud-ready (`python3`, `node`, `Workspace="inherit"`). Claude Code is retired (2026-12-08); do not maintain `.claude/` or `QBank App/agents/`.

---

## 7. Safety
- Never open, print, echo, or commit `*token*`, `*key*`, `GEMINI_API_KEY`, or `GITHUB_PUBLISH_TOKEN`.
- Never delete anything.
- Never mention or schedule items in `_CONTEXT/Non-Priority/NON-PRIORITY-JOBS.md` until the app is finished.
- No `SYNC.bat`, `BUILD-APK.bat`, or Windows scheduled tasks from the cloud.
