# Gemini Chat Setup Guide (Current Gemini Skills & Customize Hub)

Google phased out **Gems** and replaced them with the modular **Customize -> Skills** system (`gemini.google.com/customize/skills`), where skills use standard `SKILL.md` packages and can be stacked inside any normal chat or scheduled task.

Everything you need to run **Gemini Chat** alongside **`QBANK REMOTE`** lives in this folder (`QBANK/_CONTEXT/gemini-setup/`).

---

## 1. Turn On Google Drive Connection (One Time)
1. Open [gemini.google.com](https://gemini.google.com) -> **Menu -> Customize -> Connected Apps**.
2. Make sure **Google Workspace / Google Drive** is enabled (and **Gemini Activity** is turned ON so Connected Apps can access your Drive files).
3. Your workspace folder is on Google Drive at **`My Drive/ME REVIEW`** (moved from `Computers/My Laptop/Desktop/ME REVIEW` on 2026-12-13).

---

## 2. Install Your Persona as a Master Skill (`qbank-assistant`)
Because Gems are gone, your QBank persona is now packaged as a **master Skill** (`qbank-assistant`) that bundles both the persona instructions (`SKILL.md`) and the full rulebook (`references/GEMINI-AGENT-GUIDE.md`).

1. Open [gemini.google.com/customize/skills](https://gemini.google.com/customize/skills).
2. Click **Add / Upload Skill** and upload **`skills/zips/qbank-assistant.zip`** (or paste `skills/qbank-assistant.md` if creating a skill manually).
3. Why a Skill instead of putting everything in Saved Info? A Skill activates cleanly whenever you work on QBank / `ME REVIEW` (via `/qbank-assistant` or contextually) without forcing ME board-exam rules onto your unrelated personal chats.

### Optional: Add a 2-Line Trigger in Saved Info / Instructions for Gemini
In Gemini **Settings -> Saved Info (Instructions for Gemini)**, you can add one short standing rule so Gemini remembers automatically even if you forget to type `/qbank-assistant`:

```text
When I attach or mention files from Google Drive "ME REVIEW" (or ask about QBank, ME board review, reading packs, or question cards), automatically invoke my "qbank-assistant" skill and follow QBANK/_CONTEXT/gemini-setup/GEMINI-AGENT-GUIDE.md.
```

---

## 3. Install the Task Skills (Stackable with `qbank-assistant`)
Upload the task skill `.zip` bundles from **`QBANK/_CONTEXT/gemini-setup/skills/zips/`** (or `.md` copies from `skills/`) at [gemini.google.com/customize/skills](https://gemini.google.com/customize/skills).

Install the core skills first (you can stack them with `qbank-assistant` in any chat via `/` commands or let Gemini invoke them automatically):
1. **`qbank-assistant.zip`** (your main persona + full `GEMINI-AGENT-GUIDE.md`)
2. **`reading-pack-builder.zip`** (writing reading packs + priority drills, includes all `references/`)
3. **`declauding.zip`** (plain professor-grade prose polish)
4. **`source-extraction-and-verify.zip`** (extracting, solving, and 4-level tagging cards from `SOURCES/`)
5. **`book-enrichment-topic-web.zip`** (auditing textbooks for missing Topic Web topics and pack upgrades)
6. **`reading-pack-retrofit.zip`** (upgrading older packs to Axler + Physical-First)
7. **`verification.zip`** (checking existing bank cards)

Additional skills also packaged in `skills/zips/`: `reading-pack-review.zip`, `card-builder.zip`, `question-extraction.zip`, `topic-tagging.zip`, and `reviewer-builder.zip` (currently on hold until next semester).

---

## 4. How to Run a Task (Gemini Chat -> `QBANK REMOTE`)
1. Open **any normal chat** (or a Scheduled Task at `gemini.google.com/scheduled`).
2. Attach the source file or folder from Google Drive (`ME REVIEW/SOURCES/...`) and invoke `/qbank-assistant` (plus the specific task skill if you want to force it, e.g. `/qbank-assistant /reading-pack-builder` or `/qbank-assistant /source-extraction-and-verify`).
3. Gemini pools finished outputs under **`ME REVIEW/GEMINI-OUT/`**:
   - `GEMINI-OUT/reading-packs/<course-slug>/`
   - `GEMINI-OUT/cards/<batch-id>/`
   - `GEMINI-OUT/verdicts/<batch-id>/`
   - `GEMINI-OUT/enrichment/<batch-id>/`
4. Open **`QBANK REMOTE`** in Antigravity and say:
   *"Pull and verify `ME REVIEW/GEMINI-OUT/<subfolder>/<batch-id>/`."*
5. `QBANK REMOTE` reads the batch from Drive (read-only), runs `pack_lint.py` / `declaude_lint.py` / `drill_check.js` / Python verification, commits and pushes its branch to GitHub immediately, and opens a Pull Request.
6. On your PC, merge the PR and run `SYNC.bat` whenever you want updates on your phone.

---

## Keeping Skills Updated
Whenever a master skill in `QBank App/skills/` or `GEMINI-PERSONA-PROMPT.md` changes, run:
```bash
python3 "QBank App/tools/sync_gemini_skills.py"
```
This rebuilds all `.md` and `.zip` skill packages in `_CONTEXT/gemini-setup/skills/` automatically.
