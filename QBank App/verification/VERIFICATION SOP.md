# Q-Bank daily verification - run sheet

**The governing document is the `answer-verification` skill: its SKILL.md (Iron Rule,
flag vocabulary, the five gates) and MANIFEST.md (the literal numbered checklist).
Read both every run.** This file only covers what the daily batching adds on top.

## Lane

Word problems first. They are far fewer than the MCQs, so clear them; when the
computational lane is empty `qbank_batch.py` falls through to theory automatically
and says so. Theory batch 300, computational 60. Do not inflate to hit a number.

    python3 tools/qbank_batch.py --status
    python3 tools/qbank_batch.py --lane computational   # falls through to theory when empty
    ... work the batch per the skill ...
    python3 tools/qbank_commit.py verdicts.json         # dry run - it validates
    python3 tools/qbank_commit.py verdicts.json --apply

Conflict-flagged rows are served first automatically - highest value.

## The gate

`qbank_commit.py` refuses the **whole batch** unless every verdict carries an Iron Rule
receipt - one of `RECOMPUTED:`, `SOURCE-CONFIRMED:`, `CONFIRMED vs twin`, `DEF:`. It also
blocks bare stamps, key changes with no key, computational verdicts with no worked
solution, and any basis containing `corrupt` / `needs review` / `dupe` / `conflicting key`
(those substrings mis-file the row via `parser.js statusFromFlag`).

**Do not work around the gate.** If it complains, the verdict was not good enough. It
emits John's canonical vocabulary for you: `FACT-CHECKED:`, `KEY CHANGED X->Y -`,
`SOLVED -> X -`, `UNCERTAIN:`, `NEEDS REVIEW:`.

## Rule zero, restated for this project

A recorded answer is not evidence - every row in the review pile already wore a badge.
**And neither are the solution manuals.** On 2026-07-28 the June 466-solution manual was
caught using 3^0.1379 = 1.179 (it is 1.1636), an expander pressure ratio of 0.6215 (it is
0.5994), and the uniform-WEAR clutch radius on a uniform-PRESSURE question. Recompute
first, compare second. Agreement is corroboration; disagreement gets logged as a manual
erratum, never silently adopted.

Theory key changes need **2-3 corroborating sources** (MANIFEST step 3). If you cannot
reach that bar, the verdict is `unresolved` and it goes to the decision queue - on
2026-07-28 a geothermal-efficiency key change was made on one source and had to be
reverted. Reverting is cheap; a wrong answer shown as correct is the worst outcome.

## Editing is fine. Inventing is not.

**Copy-editing is allowed and encouraged** - spelling, grammar, sentence construction, stray
line breaks from the extractor - *provided you understand the item*. A stem that reads
"The studs are used as coolant ingeneral machine shop consists of" should be tidied. Say so in
the flag, and note the source wording where it materially differs. Do not change numbers,
units, given data, or the sense of the question.

**Fabrication is the red flag.** On 2026-07-28 I wrote four plausible-sounding distractors into
PIPE Bank #2438 so the options would fit the stem. Once written, invented text is
indistinguishable from what the source printed - it is exactly the failure this project exists
to undo.

The commit gate draws the line there:

- **Light edits of existing text pass** - the gate compares against the current cell and lets
  through anything that is recognisably the same sentence.
- **NEW text must be transcription.** Filling an empty option cell, or replacing text with
  something substantially different, requires a named source document with page or slide, or a
  named twin row copied verbatim. Otherwise the batch is rejected.
- **If a row's own options are unrecoverable, clear the cells.** Let it stand as an open recall
  item with the answer in Answer text. An honest blank beats a plausible invention.
- **Options borrowed from a twin must say so in the flag, in those words** - they are not this
  row's printed options.
- If a mechanical check trips on faithful source text (the stem "R-22 is" read as a hard
  truncation), **fix the check, not the data.**

## Sources must be verifiable online resources

A receipt has to be checkable by John later, not taken on my word. `DEF: <something the
model believes>` is a receipt in form only - that is how the original bad pass happened.

- **Every key change on a theory item needs 2+ full URLs** recorded in the flag, under a
  `REFS:` section. The commit gate enforces this and will reject the batch without them.
  Pure recomputation from the stem, or a page-cited source document
  (`SOURCE-CONFIRMED: IBONG TIRIRIT (MDSP 3).pdf p3`), also satisfies it - those are
  independently checkable too.
- Prefer authorities that will still resolve later: standards bodies (IIAR, ASME, PSME),
  manufacturer documentation, university or government pages, published papers. Board-exam
  MCQ aggregator sites can be one of the references but should not be the only one.
- Paste the actual URL, not a description of where you looked.
- If you cannot produce checkable references, the verdict is `unresolved` and it goes to
  the decision queue. That is a normal, acceptable outcome - it is not a failed run.

## Worked solutions - append, never rebuild

Computational solutions go into the cumulative
`ME FILES V2/ME_Board_Computational_Solutions.pdf`:
build the run's pages with reportlab, then **pypdf-merge onto the existing file**.
Never regenerate it - it is the only durable cumulative record of the workings.

## MY NOTES

Any non-empty `MY NOTES` cell is an instruction from John. Resolve it, write
`[USER REVIEW] <outcome>` into the Flag, then clear the note with
`ws.cell(r,c).value = None` (`ws.cell(r,c,None)` does NOT clear).

## Close the run - mandatory

    python3 skills/answer-verification/scripts/qbank_lint.py "<ME FILES V2 folder>"

Must print `HARD violations ... 0`. It reads MASTER (patched 2026-07-28 - it used to scan
the frozen per-group workbooks and was guarding nothing). Warnings are tracked debt.

If any key changed, rebuild and sync:

    node tools/build-data.js && node tools/test-logic.js && node tools/test-ui.js
    cp -r web/data/* android/app/src/main/assets/data/

## Traps already paid for

- Never invent option text. If the printed distractors are unrecoverable, clear the cells
  and let the item stand as an open recall question.
- Compare twins by answer TEXT, never by letter - option order differs between sources.
- Open-problem sheets (`Ref Prob`, `MDSP Practice`, `Bluebook`, `More Practice Solving`)
  legitimately have no A-D. Missing options there is not damage.
- Two-column PDFs interleave: a stem starting mid-sentence often has its opening at the end
  of the previous item, and answers bleed across item boundaries.
- Excel mangles source data: `1/4` becomes a date, `50%` becomes `0.5`.
- Sources live in `ME FILES V2/DONE/`, not the empty `* Reviewer/` folders. `.doc` files
  convert with `soffice --headless --convert-to txt` (background it; it exceeds 45s).
