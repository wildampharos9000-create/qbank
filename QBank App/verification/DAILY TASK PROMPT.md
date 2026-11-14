# Daily verification task - prompt (not scheduled yet)

Paste this into a scheduled task when you want it running. Suggested cadence: daily.
Nothing here depends on the schedule, so it also works as a one-off "do today's batch".

---

Run one daily verification batch on John's ME board-exam question bank.

## Read first, every run - do not skip, do not improvise a procedure
1. The **answer-verification skill**: its `SKILL.md` (Iron Rule, flag vocabulary, the five
   gates) and `MANIFEST.md` (the literal numbered checklist). **These govern.** Also
   `PROJECT-PROFILE.md` for ME-board specifics.
2. `ME FILES V2\QBank App\verification\VERIFICATION SOP.md` - what the daily batching adds.
3. Project memory: qbank-repair-2026-07-28, qbank-data-quality-audit, qbank-source-quirks.

Work in `ME FILES V2\QBank App\`. Do all workbook edits via bash + python - the Write/Edit
tools truncate files on this mount.

## Lane
`python3 tools/qbank_batch.py --status`, then `python3 tools/qbank_batch.py --lane computational`.

Word problems first - they are far fewer than the MCQs, so clear them. When the
computational lane empties the script falls through to theory on its own and says so; carry
on with MCQs from there. Theory 300, computational 60. Do not inflate to hit a number.
Conflict-flagged rows are served first automatically.

## Work the batch per the skill's gates
Rule zero: the recorded answer is not evidence - every row in this pile already wore a badge
that meant nothing. **Neither are the solution manuals**: the June 466-solution manual has
proven arithmetic errors (3^0.1379 as 1.179, expander ratio 0.6215, uniform-wear clutch
radius on a uniform-pressure question). Recompute first, compare second, log manual errata.

- **Computational:** recompute from the stem; put the arithmetic in the receipt. Then match
  the keyed option.
- **Theory:** answer cold, twin-check by answer TEXT (never by letter - option order differs
  between sources), and corroborate with **2-3 sources before changing any key**. If you
  cannot reach that bar the verdict is `unresolved`, not a guess.
- Never invent option text. If printed distractors are unrecoverable, clear the cells and let
  it stand as an open recall item.
- Resolve any non-empty `MY NOTES` as an instruction: write `[USER REVIEW] <outcome>` to the
  Flag, then clear the note with `ws.cell(r,c).value = None`.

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

## Commit
Write `verdicts.json` per the schema in `tools/qbank_commit.py`. Dry-run first - it validates
and refuses the **whole batch** unless every verdict carries an Iron Rule receipt
(`RECOMPUTED:`, `SOURCE-CONFIRMED:`, `CONFIRMED vs twin`, or `DEF:`). **Do not work around
the gate**; if it complains, the verdict was not good enough. Then `--apply`.

## Close the run
1. Worked solutions -> build the run's pages with reportlab and **pypdf-merge onto the
   existing** `ME FILES V2\ME_Board_Computational_Solutions.pdf`. Append only, never rebuild.
2. Decision queue: the commit script writes it. Lay out the competing evidence so John can
   settle each in seconds.
3. **Mandatory:** `python3 skills/answer-verification/scripts/qbank_lint.py "<ME FILES V2>"`
   must print `HARD violations ... 0`. If it fails, fix the listed rows and re-run.
4. If any key changed: `node tools/build-data.js && node tools/test-logic.js &&
   node tools/test-ui.js`, then `cp -r web/data/* android/app/src/main/assets/data/`.
5. Update the project memory file with anything that would change a future run.

## Report back
Short and concrete: lane and batch size; confirmed vs keys changed vs defective vs
unresolved; the most interesting corrections; any manual errata; lint result; items remaining
per lane. Present the decision queue and the solutions PDF as files.
