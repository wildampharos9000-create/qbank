---
name: source-extraction-and-verify
description: >-
  Extract, solve, verify, and 4-level topic-tag ME board-exam questions from
  source files in Google Drive GEMINI-READING-PACKS-BUNDLE/04-SOURCES/,
  writing structured cards.json and summary.md to 06-PARSED/<batch-id>/.
---

# Source Extraction, Verification, and Topic-Tagging (Gemini Spark)

Use this skill whenever extracting questions from a reviewer PDF, handout, slide deck, or problem set in `GEMINI-READING-PACKS-BUNDLE/04-SOURCES/`.

## Reference Files on Google Drive
- Taxonomy (4 levels: `Subject Area > Topic > Subtopic > Sub-subtopic`): `GEMINI-READING-PACKS-BUNDLE/03-CONTEXT-AND-RULES/TOPIC OUTLINE.md`
- Domain & grading rules: `GEMINI-READING-PACKS-BUNDLE/03-CONTEXT-AND-RULES/04-DOMAIN-RULES.md`

## Workflow (One Pass)

1. **Classify the source file:**
   - Label as `review` (questions/tests/exams), `lesson` (notes/lectures), `mixed`, or `non-parsable` (no extractable questions, e.g. pure formula sheet or corrupted scan).
   - If `non-parsable`, skip `cards.json` and write `summary.md` explaining what the file contains.
2. **Extract every complete question:**
   - Preserve exact numbers, units, and wording; fix obvious OCR typos (`oC` -> `°C`, split words) only when unambiguous.
   - Skip incomplete stems or items that depend on missing/unreadable figures (log them in `summary.md` under `Skipped / Incomplete`).
   - Record source filename, page/slide number, and original item number.
3. **Solve and verify every key independently (never trust printed keys blindly):**
   - For math/engineering problems: solve step-by-step from governing equations.
   - For term/concept/code items: verify against standard ME references or Philippine ME Law / PSME / ASME codes.
   - **Grades (`status`):**
     - `CONFIRMED`: Question has one clear factual reading and the key agrees with your independent solution.
     - `UNCHECKED`: Reviewer-only fact, missing code table, or source conflict that cannot be settled with certainty (still fill the printed `answer` letter and explain the gap in `basis`).
     - `UNKNOWN`: Stem incomplete or fatally defective.
   - **Wrong key:** Change `answer` to the verified letter and explain why in `basis` (and `notes`).
   - **No right option:** Keep `status: "UNCHECKED"` or note the rewrite needed in `notes`.
4. **4-Level Topic Tagging (`TOPIC OUTLINE.md`):**
   - Assign exact names from `TOPIC OUTLINE.md`: `subject_area`, `topic`, `subtopic`, `sub_subtopic` (1 to 3 semicolon-separated values).
   - Set `card_type`: `MCQ` (conceptual/recall/4-option) or `Problem solving` (numerical calculation).

## Output Format (`GEMINI-READING-PACKS-BUNDLE/06-PARSED/<batch-id>/`)

Write two files in `GEMINI-READING-PACKS-BUNDLE/06-PARSED/<batch-id>/`:

1. `cards.json` — JSON array of objects with keys:
```json
[
  {
    "source_file": "relative/path/from/04-SOURCES",
    "source_item": "p.4 #12",
    "subject_area": "Thermodynamics 1",
    "topic": "First Law of Thermodynamics",
    "subtopic": "Closed systems",
    "sub_subtopic": "Polytropic work and heat transfer",
    "card_type": "Problem solving",
    "question": "...",
    "a": "...",
    "b": "...",
    "c": "...",
    "d": "...",
    "answer": "B",
    "answer_text": "...",
    "status": "CONFIRMED",
    "basis": "[solved] W = (P2*V2 - P1*V1)/(1 - n) = ...",
    "notes": ""
  }
]
```

2. `summary.md` — concise report with:
   - File classification (`review` / `lesson` / `mixed` / `non-parsable`)
   - Total items found, extracted, `CONFIRMED`, `UNCHECKED`, and skipped/incomplete
   - Any wrong printed keys repaired or source conflicts flagged
   - Any new subtopics/topics encountered that are missing from `TOPIC OUTLINE.md`
