---
name: answer-verification
description: >-
  Verify the answers in a multiple-choice question bank and flag every row by
  status. Use this after questions have been extracted into a spreadsheet (see
  the question-extraction skill), or whenever the user wants to "check the
  answers", "verify the answer key", "flag the questions", "find which items
  have no answer", "solve the ones without a key", or clean up a question-bank
  .xlsx before studying from it. Applies a fixed flag taxonomy, records a
  verification token on every row, solves keyless-but-solvable items and records
  worked solutions, fixes option-redistribution problems, honors the user's MY
  NOTES column, and produces a per-sheet status report. Trigger this for any
  exam or board-review question bank where answer correctness and completeness
  need auditing, even if the user doesn't say the word "verify".
---

# Answer Verification

Audit a question bank so the user can trust it to study from. Every row ends with a
flag describing its state, no answer is asserted without a basis, and the gaps that
remain are named honestly rather than papered over. **A wrong answer silently
presented as correct is the worst possible outcome** - worse than an admitted
"couldn't solve this one" - so bias toward marking uncertainty over guessing.

This skill assumes rows already exist in the standard schema the question-extraction
skill produces:

```
No. | Question | A | B | C | D | Answer | Answer text | Type | Flag | MY NOTES | Source | Orig Q#
```

`Type` is the question format (e.g. computational vs definition). All verification
notes live in the `Flag` column.

## Two layers: flag state, and the verification pass

Two distinct things happen in an audit; keep them separate.

1. **Flag taxonomy** - the *state* of a row (clean, corrected, unsolved,
   corrupted...). Use it while first triaging a freshly extracted sheet.
2. **Verification pass** - actively confirming or correcting each answer, and
   recording a token that proves the row was checked. This is the layer that
   determines trust.

**Resume rule: a row is "done" only when its `Flag` carries a verification token.**
A row with an answer but no verification token has not been checked - treat it as
outstanding.

## The verification protocol

For every row, confirm the answer is actually correct - do not trust the stored key.
The rigid rules:

- **Recompute every computational item independently, from the stem.** Do not accept
  a keyed numeric answer without reproducing it. Show enough work that the result is
  auditable.
- **Corroborate factual / theory items against independent sources** - as a rule,
  require two to three independent sources before *changing* a factual key.
- **Correct wrong keys and record the change** - update `Answer` and `Answer text`,
  don't merely annotate.

Record the outcome in `Flag` with a small, consistent token vocabulary. Use plain
ASCII (e.g. `->`, not typographic arrows or HTML entities) so tokens survive
round-trips through scripts and exports. A workable set:

- `VERIFIED:` - answer confirmed correct as keyed.
- `KEY CHANGED X->Y - <reason>` - you corrected the key; state old->new and why.
- `UNCERTAIN: <reason>` - defective/ambiguous item, or an approximation you don't
  fully trust (conflicting reference values, lost stem data, rounding ambiguity).
  Keep the best answer and say why it's uncertain.

Whatever exact token strings a given project adopts, keep them consistent across
every sheet so a status report means the same thing everywhere.

## Flag taxonomy (triage vocabulary)

Assign one of these for triage, or for states the verification tokens don't cover:

- **(blank) / verified** - stem, options and answer all clean and confirmed.
- **corrected** - you fixed a mis-parsed option, wrong key, or misplaced option and
  the row is now right. Note what changed so it's auditable.
- **solution recorded** - source had no key, item is solvable; you solved it and the
  worked computation lives in the companion solutions document. These are NOT skips -
  reclassify any skip you solve into this.
- **answered** - an MCQ whose source text was garbled but the correct option was
  still recoverable; answer filled, flagged so it's revisitable.
- **uncertain** - answer approximated and not fully trusted (mirrors `UNCERTAIN:`).
  Record why.
- **error** - the question itself is flawed in the source (no correct option,
  contradictory data). Broken, not merely unanswered.
- **corrupted** - extraction fused multiple questions into one row, or the text is
  mangled beyond reliable recovery. Needs the original document. Mark it; do not
  fake a reconstruction.
- **SKIP** - a holding state only. By the end of a pass there should be (almost)
  none: each skip should have become *solution recorded*, *answered*, *error*, or
  *corrupted*. A lingering skip means "not yet triaged" - say so.

When the user has written something in `MY NOTES`, treat it as an instruction.
Resolve it, write the outcome to `Flag` prefixed `[USER REVIEW]`, then clear the note.

## Deliverables per solved/corrected item (all of them, not just the flag)

Fixing an item means updating several things, not one:

1. The `Flag` note (verification token or taxonomy flag).
2. The `Answer` **and** `Answer text` columns - for every correction AND every
   keyless-solved item. Do not leave a keyless answer blank, and do not leave a
   correction still showing the old letter. (Option-less items get the value in
   `Answer text` only, no letter.)
3. For a computational item, the worked solution recorded in the companion
   solutions document.

### Keep the companion solutions document append-only

If the project maintains a cumulative worked-solutions document, treat it as
append-only. Build a new addendum and merge it onto the existing file; do not
regenerate the whole document from scratch, because the inputs that produced earlier
entries (scratch scripts, intermediate JSON) may no longer exist - the accumulated
document is often the only durable record. Recreate any build/apply scripts fresh
each session rather than assuming they persist.

## Look for systematic error patterns

Answer-key errors in a given source are rarely random - they cluster and repeat.
Finding the pattern turns a slow item-by-item slog into targeted checking. General
tactics:

- **Localized bad-key clusters.** A particular section or item range may have a much
  higher wrong-key rate than the rest. Once you spot one, scrutinize its neighbors.
- **Distractor-shaped wrong keys.** A wrong key often points at a specific *kind* of
  distractor (a digit-transposed value, a plausible-but-inverted definition, an
  off-by-one-category answer). Learn the shape and you can predict where to look.
- **Repeating twins.** The same question often appears in multiple places, sometimes
  with conflicting keys. When you correct one instance, search the workbook for its
  twins and fix them together; resolve conflicting keys by computation and
  cross-reference the item numbers.
- **Back-solve lost data.** When a stem is truncated (a missing quantity, a lost
  opening clause), the missing datum can frequently be recovered by back-solving the
  keyed answer's arithmetic.

(A concrete illustration of these patterns from one domain is in the appendix - use
it as a model for the *kind* of pattern to hunt, not as rules to apply blindly.)

## Workflow

1. **Triage by whether a key exists.** Split rows into keyed vs keyless; get the
   current flag distribution first.
2. **Verify keyed rows.** Recompute numerics, corroborate theory. Watch for
   option-redistribution problems (options bleeding into `Question`; an empty middle
   option with a filled later one from a missing marker; a legitimately long
   sentence-option that only *looks* like bleed - don't "fix" those). Mark
   corrected, or write the verification token.
3. **Resolve keyless rows.** Solvable -> solve, fill answer, record the solution,
   flag *solution recorded*. Garbled-but-recoverable MCQ -> *answered*. Approximate
   only -> *uncertain*. Flawed -> *error*. Mangled -> *corrupted*. Option-less twins
   -> answer from the verified twin, value in `Answer text`.
4. **Honor MY NOTES.** Resolve, write `[USER REVIEW]` outcome to `Flag`, clear the note.
5. **Report.** Produce the per-sheet status table and update any companion reports.

Per-sheet status table format:

```
Sheet | Total | Verified | corrected | solution recorded | answered | uncertain | error | corrupted | SKIP
```

Then call out the real gaps in plain language (e.g. "N items are corrupted at the
source and need the original document", "M items remain untriaged"). The point of
reporting is to make remaining data-quality debt visible, not to hide it behind a
green number.

## Operational gotchas

- With `openpyxl`, `ws.cell(r, c, None)` does **not** clear a cell - `None` is
  silently ignored. Always clear with `ws.cell(r, c).value = None`. This matters
  most when clearing `MY NOTES`.
- **Never write a workbook that's open in the spreadsheet application** (lock file
  present) - write a copy and overwrite in place only after the user confirms it's
  closed; leave exactly one clean copy.
- **Treat temp/working directories as ephemeral** - recreate apply/build scripts
  each session; don't reuse a stale copy of unknown origin.
- **Keep `Source` + `Orig Q#` intact** - they're how a corrupted row gets fixed later
  against the original.
- Mind the row-offset convention: with a header row, spreadsheet row = item number +
  1. State which you mean when listing corrected items.

**Bundled helper scripts** (in `scripts/`): `flag_report.py` prints the per-sheet
flag distribution table; `xlsx_flags.py` provides importable helpers -
`set_flag(ws, row, flag, note=None)`, `clear_cell(ws, row, col)` (the correct
cell-clear), `set_answer(ws, row, letter, text=None)`, and the canonical flag list.
Reuse these so the flag vocabulary and the cell-clear stay consistent.

---

## Project profile - ME board-exam question bank (and similar reviewers)

Everything above is general. This section carries the concrete specifics for the
mechanical-engineering board-exam bank this skill was built on; apply it directly to
that project, and use it as a model when a new bank resembles it. On an unrelated bank
with no context, ignore this section and work from the generic method alone.

**The token vocabulary this project uses.** Instead of the generic tokens above, this
bank records verification results in `Flag` as:

- `FACT-CHECKED:` - answer confirmed correct as keyed.
- `FACT-CHECK: key changed X->Y - <reason>` - corrected key; state old->new and why.
- `FACT-CHECK uncertain: <reason>` - defective/ambiguous item or an approximation not
  fully trusted (e.g. steam-table vs CoolProp disagreement, lost stem data).

Plain ASCII (`->`) only. **Resume rule for this project: verify any row whose `Flag`
lacks a `FACT-CHECK` token** - all corrections and notes live in the Flag column
itself.

**The workbooks and domains:** `MATH Question Bank.xlsx`; `MD Question Bank.xlsx`
(machine design); `PIPE Question Bank.xlsx` (thermodynamics / power plant /
refrigeration). Full 13-column schema. As of the last pass the entire bank is
fact-checked; new work is re-extraction of known-bad tails or re-review of the
`FACT-CHECK uncertain` rows against the original PDFs.

**The companion solutions PDF is `ME_Board_Computational_Solutions.pdf`** - append-only.
Build a reportlab addendum and pypdf-merge it onto the existing file; never rebuild
(the per-session build scripts and their JSON inputs live in a scratch dir that is
wiped between sessions, so the PDF itself is the only durable, cumulative artifact).
Recreate the apply/build scripts fresh each session.

**Other companion files to keep current:** `QUESTION BANK REPORT.md`,
`ANSWER CONFLICTS.md`, `UNEXTRACTABLE ITEMS.md`, and per-domain reports such as
`PIPE BANK FACT-CHECK REPORT.md` and `MDSP IBONG FACT-CHECK REPORT.md`.

**Wrong-key patterns proven in this bank** (check these first, but still verify each):

- **IBONG computational items, roughly item #300-395: the stored key is almost always
  option D, which is a digit-scramble of the correct value; the clean correct value is
  usually A/B/C.** Always recompute; never trust a keyed D on a numeric IBONG item
  (e.g. HHV 43,852 keyed as the scramble 48,352).
- **Psychrometric definition trios** (dry-bulb = sensible, wet-bulb = total heat,
  dew-point = latent) are often mis-keyed.
- **Steam-trap and refrigerant-control definitions** get swapped (priming/foaming,
  refrigerant-control vs expansion valve, trap-type definitions).
- **Distractor traps:** PMM2 vs PMM3, 3000-rpm turbines, and ratio options mangled by
  Excel into datetimes (e.g. `40:1` stored as a date) - read them back to the ratio.
- **Twins repeat across sheets.** The same wrong-key recurs on duplicated copies of a
  question. When you correct one, `grep` the workbook for its twins and fix them
  together; duplicate stems sometimes carry *conflicting* keys - resolve by
  computation and cross-reference both item numbers.
- **Back-solve lost stems.** IBONG / "PIPE 8"-sourced items often lose the BEGINNING of
  the stem (mid-sentence starts); the missing datum is frequently recoverable by
  back-solving the keyed answer's arithmetic (e.g. a lost temperature or power figure).

**Recompute reference (mechanical engineering).** Pull the sheet to a JSON, compute in
Python, stage flags in a JSON, apply with a script that skips already-flagged rows.
Recurring formulas: shaft power `P = D^3 N / 80` (main shaft) / `53.5` (line shaft) /
`38` (short shaft); thick-wall Lame stress when the pressure-to-stress ratio is high;
precision-gear dynamic load `Ft*(78+sqrt v)/78`. Verify theory from ME knowledge;
web-check only key changes. Note: spreadsheet row = item number + 1.

The transferable lesson, for any project: build a running list of the specific error
shapes a source exhibits, and check new items against that list first.
