---
name: anki-deck-builder
description: >-
  Generate Anki decks (.apkg or importable TSV) from a question-bank
  spreadsheet, with a DISTINCT note type per question format - multiple-choice
  theory, multiple-choice computational, open computational, and open theory
  cards each get their own model, styling and answer layout. Use when the user
  wants to "make an Anki deck", "generate flashcards", "export the questions to
  Anki", "build my review deck", or plan spaced-repetition study from a
  question bank. Cards carry hierarchical tags (group/area/topic/subtopic) so
  filtered decks can mirror a study plan or taxonomy, and stable GUIDs so
  regeneration updates cards instead of duplicating them.
---

# Anki Deck Builder

Turn a verified question bank into a study-grade Anki deck. The deck must be
faithful (never contradict the verified answer key), navigable (tags mirror the
project's topic taxonomy), and regenerable (running the export again after bank
edits updates existing cards in place).

## Core principle: one note type per question format

Different question formats need different recall behavior, so each gets its own
Anki model - never flatten everything into one template:

1. **MCQ - Theory** (options present, keyed, definitional): front shows the stem
   and the lettered options; back reveals the correct letter + answer text.
   Recognition-style recall is correct here - the exam is multiple choice.
2. **MCQ - Computational** (options present, keyed, requires solving): front
   shows stem + options with a "solve before peeking" cue; back gives letter,
   answer text, and the worked-solution pointer. The options stay on the front
   because distractors on these items are digit-scrambles and unit traps - part
   of what must be trained.
3. **Open - Computational** (no options; answer is a value): front is the bare
   problem; back is the numeric answer (+ units) and the solution pointer.
4. **Open - Theory** (no options; answer is a phrase): front is the stem; back
   is the answer text.

Classify each row by: does it have options (>=2 of A-D filled)? is it keyed
(`Answer` letter or `Answer text` present)? is it computational (project `Type`
column when filled; else infer - numbers/units/"compute|determine|find" in the
stem)? Rows that are corrupted or unkeyed-and-unanswerable are EXCLUDED by
default and reported, never silently dropped.

## Field & content rules

- Preserve the verified answer exactly (`Answer` + `Answer text` columns). If a
  flag note marks the item defective/uncertain, carry that warning onto the
  card back - the user must know a card is disputed.
- Include a `Source` field (sheet + item number, e.g. `PIPE Bank 1-2399 #123`)
  on every card back, so any card can be traced to its row and original page.
- Worked solutions: link/point to the project's solutions document; include the
  Flag column's short computation note when present.
- Plain-text hygiene: strip Excel artifacts (stray line breaks, `_x000D_`),
  render options as an ordered A/B/C/D list, HTML-escape then re-add minimal
  markup. Do not "fix" stem wording - cards must match the bank verbatim.

## Tags & deck structure

- Deck tree by study group: `ME Board::PIPE`, `ME Board::MD`, `ME Board::MATH`
  (or the project's grouping) - one subdeck per group keeps daily new-card
  quotas controllable per track.
- Tags per card: `Group::Area::Topic::Subtopic` from the project's taxonomy
  columns/mapping (spaces -> underscores). This makes ANY taxonomy node a
  filtered deck - a study plan's weekly topic list maps 1:1.
- Quality tags from verification flags: `trap::key_changed` (the printed key
  was wrong - highest review value), `trap::keyless_solved`,
  `quality::uncertain`, `quality::twin`. Weight these in review.

## Stability & regeneration

- **GUIDs must be stable across runs**: derive each note's GUID from
  `workbook|sheet|item#`, NOT from content. Re-exporting after bank edits then
  updates card contents in place instead of creating duplicates.
- Model IDs and deck IDs are fixed constants per project - changing them
  orphans scheduling history.
- Never reimport as a "fresh" deck once study has begun; scheduling data lives
  in the user's collection and must survive updates.

## Workflow

1. Read the bank; classify every row into the four formats; report counts per
   format and the excluded rows (corrupted/unanswerable) with reasons.
2. Build the four models with visually distinct styling (color accent per
   format) and fields: Question, Options, Answer, AnswerText, Solution,
   Source, Warning, Tags-carried metadata.
3. Attach deck + tags per row from the taxonomy mapping.
4. Export `.apkg` via `genanki` (`pip install genanki --break-system-packages`);
   if genanki is unavailable or the user prefers, emit per-model TSV files
   (Anki imports one note type per file; state the field order in a header
   comment).
5. Verify: parse the produced .apkg (zip+sqlite - check note counts), or count
   TSV lines; spot-render a few cards of each type; report final counts per
   deck and format.

Scheduler suggestions to give the user (never configure for them): FSRS on,
per-subdeck new-card limits matching their study-plan quota, low leech
threshold (4) with leeches routed back into their topic notes.

**Bundled script** (`scripts/gen_anki.py`) implements all of the above for the
standard 15-column schema (`No. | Question | A-D | Answer | Answer text | Type
| Flag | MY NOTES | Source | Orig Q# | Topic | Subtopic`). Run with `-h`;
adapt field indexes for other schemas rather than rewriting from scratch.

---

## Project profile - ME board-exam question bank

- Workbooks: `MATH/MD/PIPE Question Bank.xlsx` in `ME FILES V2`; Topic (col 14)
  & Subtopic (col 15) are tagged; area/group mapping lives in
  `TOPIC RULES.json` (`areas`) and the group split follows `TAXONOMY.md`
  (MATH / PIPE / MD, board convention).
- `Type` is only ~30% filled ("Problem solving"/"Direct answer") - trust when
  present, infer otherwise. Format census 2026-07: ~7,800 MCQ-keyed, ~270
  open-computational, ~470 open-theory, ~30 unkeyed-defective (exclude+report).
- Exclude rows whose Flag contains `CORRUPTED` or `dupe`. After the 2026-07-17 honest
  re-flag the Flag column also carries `NEEDS REVIEW` (verification was undocumented,
  ~3,362 rows) - INCLUDE these as cards but tag them `status::needs_review` so the
  learner sees they aren't confirmed; reserve full trust for rows whose Flag has a real
  receipt (`FACT-CHECKED: <reason>`, `KEY CHANGED`, `SOLVED`). Status maps exactly to
  the app's parser.js `statusFromFlag` (single source of truth).
- Exclude rows whose Flag contains `CORRUPTED`. Option-less IBONG-tail rows
  answered via twins are Open cards whose answer may live in the Flag note
  (`answered:`/twin cross-refs) - parse it out.
- Solutions pointer: `ME_Board_Computational_Solutions.pdf`.
- John's plan (2026-07): subdecks PIPE/MD/MATH; ~100 new/day sprint to 65%
  coverage before Sep 16 midterms; 0 new on Mondays; leeches get a note in the
  matching vault topic note.
