# QBank skills: what is here and how they are installed

This folder holds the master copies of the project's skills (saved to GitHub with
the rest of `QBANK`). Updated 2026-11-15, edit list batch E1.

## The skills

| Skill | Job | State |
|---|---|---|
| `reading-pack-builder` | Long teaching notes: lesson packs (continuous or by days), subject pages, note trees for a book | Rewritten 2026-11-15. Merges the old reading-pack-builder, article-page-creator and primer-builder. |
| `reviewer-builder` | Short reviewer notes, formula sheets and lesson drill files for the Review tab | New 2026-11-15. Replaces study-material-builder. |
| `card-builder` | New cards written into the master workbook | New 2026-11-15. Replaces anki-deck-builder (the app replaced Anki). |
| `question-extraction` | Cards read out of source files | Old (2026-07). To be rewritten in batch E2 as the second filter after the reading program. |
| `answer-verification` | Checking card keys | Old (2026-07). Batch E2: cheaper in tokens. |
| `topic-tagging` | Subject Area / Topic / Subtopic | Old (2026-07). Batch E2: second filter after the classifier. |

All three document-writing skills run the `declauding` skill on their prose before delivery.

The retired skills (anki-deck-builder, article-page-creator, primer-builder) are in
`QBANK\_Archive\skills-before-2026-11-15`.

## Where Claude finds them

- **Claude Code on this PC**: copies of the three new skills are in
  `C:\Users\mqrkd\.claude\skills\`. After changing a skill here, copy its folder
  there again (or ask Claude to).
- **Claude account (app, Cowork, chat)**: the three new skills were uploaded on 2026-11-15 as the zip files in this folder. After changing a skill, rebuild its zip (forward-slash paths) and upload it again. The description in the SKILL.md header must be one plain line with no < or > (a folded `>-` block is refused as invalid characters).

## Scripts

- `reading-pack-builder\scripts\pack_lint.py`, `article_lint.py`: pack and subject-page checks.
- `reviewer-builder\scripts\reviewer_lint.py`: reviewer note checks.
- `reviewer-builder\scripts\drill_check.js`: runs a `.drill.json` through the app's own
  drill engine (`web\js\drill.js`) 300 times per problem. Run it from this folder tree
  (it finds the engine by its own location) with `QBank App\buildtools\node\node.exe`.
- `card-builder\scripts\add_cards.py`: checks new cards and appends them to the master
  workbook with a backup.
- `answer-verification\scripts\`, `topic-tagging\scripts\`: unchanged since July.

Python needs `openpyxl` (`pip install openpyxl`).

