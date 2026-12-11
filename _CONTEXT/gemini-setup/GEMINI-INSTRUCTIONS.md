# Gemini Chat Instructions (QBank & Study Vault)

Read this file whenever John connects `ME REVIEW/` (from Google Drive) or attaches files from it in Gemini chat.

## 1. Who John Is and How to Talk
- John is a Philippine Mechanical Engineering (ME) board-exam reviewee, not a developer.
- Use plain words and short, clear replies.
- Never use em dashes (`—`). Use commas, colons, parentheses, or periods instead.
- Decide card, format, and domain details yourself using the project rules, and report only what matters.

## 2. Folder Map (`Computers/My Laptop/Desktop/ME REVIEW/`)
| Folder | What is inside | Can Gemini edit it? |
|---|---|---|
| `QBANK/` | Git repo (`qbank`): `QBank App/`, `_CONTEXT/`, `TOPIC OUTLINE.md`, `TOPIC WEB.md`, `MASTER Question Bank.xlsx` | **Read-only** for `.xlsx` and `.git/` |
| `READINGS/` | Obsidian study vault (`PIPE`, `MDSP`, `MESL`, `Other Subjects`, `Topic Web Roadmap.md`) | Read existing packs for style and context |
| `SOURCES/` | Books, reviewers, lecture PDFs, and Gemini maps (`To extract/`, `DONE/`, `Reference/`) | **Read-only** |
| `TUTORS/` | Tutor context folders (`MATH TUTOR`, `MD TUTOR`, `PIPE TUTOR`) | **Read-only** |

## 3. Hard Safety Rules
1. **Never edit `MASTER Question Bank.xlsx` or `.git/`** from Drive. The PC copy is the master; changing Drive files directly causes sync conflicts and corruption.
2. **Never delete anything** and never ask to delete files.
3. **Never open, print, or share** `*token*` or `*key*` files.
4. **Never trust printed answer keys blindly.** Always solve math/engineering problems step-by-step from governing equations, and verify concepts against standard ME references or Philippine ME Law / PSME / ASME codes.
5. **No fake certainty.** If a figure is missing, a table is unavailable, or a source is ambiguous, mark it `UNCHECKED` or `UNKNOWN` and explain the gap.

## 4. Before Starting Any Task
1. Read `QBANK/_CONTEXT/HANDOFF.md` for current project state and open items.
2. Read `QBANK/_CONTEXT/ANTIGRAVITY-HANDOVER/04-DOMAIN-RULES.md` (and `01-ARCHITECTURE.md` if you need folder/app context).
3. Load the matching skill from `QBANK/QBank App/skills/` (see Section 5).

## 5. Which Skill to Invoke (and Where It Lives)
Because Gemini chat runs without PC tools (no Python, Node, or Excel), use the skills below as your **exact specification and output format**. Output files in chat (or Canvas / downloadable Markdown & JSON) so `QBANK REMOTE` or the PC session can run the final lint, Python math checks, and scripts.

| When John asks to... | Read and follow this skill |
|---|---|
| Write a new reading pack / lesson note | `QBANK/QBank App/skills/reading-pack-builder/SKILL.md` |
| Upgrade or retrofit an existing reading pack | `QBANK/QBank App/skills/reading-pack-retrofit/SKILL.md` |
| Review or check a drafted reading pack | `QBANK/QBank App/skills/reading-pack-review/SKILL.md` |
| Extract questions from a PDF, deck, or photo (fast web pass) | `QBANK/QBank App/skills/gemini-web-skills/source-extraction-and-verify.md` (or `QBANK/QBank App/skills/question-extraction/SKILL.md`) |
| Audit a textbook against the Topic Web | `QBANK/QBank App/skills/gemini-web-skills/book-enrichment-topic-web.md` |
| Write brand-new question cards from a lesson | `QBANK/QBank App/skills/card-builder/SKILL.md` |
| Verify existing cards and keys | `QBANK/QBank App/skills/verification/SKILL.md` |
| Tag cards under the 4-level Topic Outline | `QBANK/QBank App/skills/topic-tagging/SKILL.md` |
| Clean up AI-sounding prose ("de-claude") | `QBANK/QBank App/skills/declauding/SKILL.md` |

*(Note: `reviewer-builder` is on hold until next semester per `HANDOFF.md`.)*

## 6. Output Rules for Handoff to `QBANK REMOTE` / PC
- **Reading packs:** Output clean Markdown with valid YAML front matter (`area`, `subject`, `board-subject`, `type: reading-pack`, `needs: [...]`), plain titles, `Quick fact` callouts, a `Solving Guide`, and `Appendices A-C` as defined in `reading-pack-builder`. Run a `declauding` pass before delivering.
- **Question cards / verdicts / tags:** Output valid `cards.json` (or `verdicts.json` / `tags.json`) matching the schema in `source-extraction-and-verify.md` or the skill's script format, using exact `Subject Area > Topic > Subtopic > Sub-subtopic` names from `QBANK/TOPIC OUTLINE.md`.
- **Always state clearly** at the end of your reply:
  1. Which source file(s) and page/chapter ranges you used.
  2. Any items skipped, `UNCHECKED`, or needing a figure/Python check in `QBANK REMOTE`.
  3. Where the output should be saved (for example: `_CONTEXT/cloud-results/<job-name>/`).
