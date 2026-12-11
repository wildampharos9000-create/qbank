# Gemini Chat Setup Guide (Quick Steps for John)

Everything you need to run **Gemini Chat** alongside **`QBANK REMOTE`** lives in this folder (`QBANK/_CONTEXT/gemini-setup/`).

## 1. Create your Gemini Gem (or Custom Chat)
1. Open Gemini (`gemini.google.com`) and create a new **Gem** (for example, name it **QBank Study Partner**).
2. Open [GEMINI-PERSONA-PROMPT.md](GEMINI-PERSONA-PROMPT.md), copy the prompt inside the code box, and paste it into the Gem's **Instructions**.
3. Connect your Google Drive folder **`ME REVIEW`** (currently under `Computers/My Laptop/Desktop/ME REVIEW`, or `My Drive/ME REVIEW` once you move it later) as Knowledge / attached Drive context.
4. Also attach [GEMINI-AGENT-GUIDE.md](GEMINI-AGENT-GUIDE.md) if you want Gemini to keep the full rulebook always loaded.

## 2. Install the Skills in Gemini
All active project skills have been packaged into `QBANK/_CONTEXT/gemini-setup/skills/`:
- **Single-file `.md` copies** (`skills/*.md`): ready to attach directly to a Gem or paste into Gemini's Custom Skills page (`gemini.google.com/customize/skills`).
- **Installable `.zip` bundles** (`skills/zips/*.zip`): ready if Gemini's Skills uploader asks for a `.zip` package (includes each skill's `SKILL.md` and `references/`).

Recommended core skills to install first (so you don't hit any skill-slot limit):
1. `reading-pack-builder` (writing reading packs + priority drills)
2. `declauding` (plain professor-grade prose polish)
3. `source-extraction-and-verify` (extracting, solving, and 4-level tagging cards from `SOURCES/`)
4. `book-enrichment-topic-web` (auditing textbooks for missing Topic Web topics and pack upgrades)
5. `reading-pack-retrofit` (upgrading older packs to Axler + Physical-First)
6. `verification` (checking existing bank cards)
7. Optional extras in `skills/`: `reading-pack-review`, `card-builder`, `question-extraction`, `topic-tagging`, and `reviewer-builder` (currently on hold until next semester).

## 3. How the Handoff Works (Gemini Chat -> `QBANK REMOTE`)
1. Give Gemini Chat a task (for example: *"Draft the reading pack for X from `SOURCES/Reference/...`"* or *"Extract and verify cards from `SOURCES/To extract/...`"*).
2. Gemini saves (or outputs for you to drop) the finished files into **`ME REVIEW/GEMINI-OUT/`**:
   - `GEMINI-OUT/reading-packs/<course-slug>/`
   - `GEMINI-OUT/cards/<batch-id>/`
   - `GEMINI-OUT/verdicts/<batch-id>/`
   - `GEMINI-OUT/enrichment/<batch-id>/`
3. Open **`QBANK REMOTE`** in Antigravity and tell it:
   *"Pull and verify `ME REVIEW/GEMINI-OUT/<subfolder>/<batch-id>/`."*
4. `QBANK REMOTE` reads the batch from Drive, runs the automated checks (`pack_lint.py`, `declaude_lint.py`, `drill_check.js`, Python math checks, bank dedupe), commits the verified output to a GitHub branch, pushes it immediately, and opens a Pull Request.
5. On your PC, merge the PR and run `SYNC.bat` whenever you want the update on your phone.
