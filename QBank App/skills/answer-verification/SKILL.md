---
name: answer-verification
description: Check the answer keys of cards already in John's MASTER Question Bank.xlsx and record each verdict in Status and Basis, cheaply - a script picks only the cards that need it (by CardID list, status, sheet, or an audit finding) into compact 40-card pages with their twins, every number is solved in one Python file per page, and a second script checks the verdicts and writes them with a backup. Use when the user asks to check or verify answers or keys, fix wrong keys, work the UNCHECKED cards, settle cards a reviewer disagrees with, or close the possible-bank-errors list in OPEN.md. New cards from a source belong to question-extraction; filing belongs to topic-tagging.
---

# Answer verification (token-lean)

A card's trust lives in two columns of `QBANK\MASTER Question Bank.xlsx`, sheet
`Questions`: **Status** and **Basis**. This skill changes them, and the key and text
when they are wrong. It replaces the July method (long receipts with fixed tokens,
URLs, a solutions PDF, `qbank_batch.py` / `qbank_commit.py`): that cost many tokens per
card and is retired. The cost now goes into solving, not into writing.

## The three statuses

| Status | Means |
|---|---|
| `CONFIRMED` | The answer itself was checked: recomputed, settled by a definition or governing rule, or agrees with a twin that was checked. |
| `UNCHECKED` | Copied faithfully, letter filled, but only the source stands behind it: a reviewer-only value, an assumption, or sources that disagree. |
| `UNKNOWN` | No answer, or a known defect nobody can repair yet. Not dealt by default. |

`UNCHECKED` means "could not verify", never "checked and wrong". If the basis says the
key is wrong, fix the key (or rewrite an option); if that cannot be done, `UNKNOWN`.

Basis grades (the bracket at the start): `[checked]`, `[checked; key changed B -> C]`,
`[checked; printed text corrected]`, `[checked; no printed option was correct, option C rewritten]`,
`[settled; more than one option accepted]`, `[reviewer answer]`, `[source conflict]`,
`[stem incomplete]`. The script builds `[checked; key changed X -> Y]` by itself.

## Rules (John's, `_CONTEXT\DECISIONS.md`)

- Every card gets its own check. A shared reason tag says where to look, never the answer.
- Wrong key: change it and say why. No printed option right: rewrite the most-wrong
  option to the right value and key it. Several right: accept all (`key: B,D`).
  Misprint: fix the text and say so.
- Source conflict or reviewer-only fact: `UNCHECKED`, letter kept, the conflict named.
- Change a theory key only on a clear rule or definition, or two agreeing sources.
  When in doubt, `UNCHECKED` with the reason.

## How tokens are saved

1. **Pick, do not browse.** `pick.py` reads the workbook; the chat never sees more than
   the worksheet page in hand. Never print the bank or a whole sheet.
2. **Pages of 40.** Read one page, write its verdicts, apply, then the next page. Do
   not re-read a page or a file already read.
3. **Twins first.** The worksheet shows cards with the same stem and their keys. A twin
   with the same numbers that is `CONFIRMED` with a written basis settles the card in
   one line ("Same problem and numbers as <CardID>, checked: ...").
4. **All arithmetic in one `calc.py` per page**, one printed line per card (value and the
   option it matches). Never work a solution out in prose, never print intermediate
   tables. Steam and refrigerant properties: use the values the stem gives; if it gives
   none, take them from the card's twins or the reviewer's own tables, and say so.
5. **Short basis.** One or two plain sentences, about 250 characters: the rule or the
   computation in short (`T = 30P/(pi n) = 3,581 N-m; L = 2T/(D Ss b) = 31.8 mm, B`) and
   its source when it is not arithmetic. No solutions file.
6. **Chat stays short**: counts and the cards that need John.

## Workflow

Scripts: `QBank App\skills\answer-verification\scripts\`. Python is `py`; Excel closed.

1. Read `_CONTEXT\STATE.md` (top), `OPEN.md` and the last entries of the log for the
   kind of work (`logs\extraction.md` for bank repairs). Agree the scope with John.
2. **Pick**, for example:
   - a list of cards in OPEN.md or a file: `py pick.py --ids-file list.txt`
   - the disagreements question-extraction found: `py pick.py --ids-file <work>\disagree.txt`
   - a sheet's UNCHECKED cards: `py pick.py --status UNCHECKED --sheet "MD Problems 3"`
   - audit findings: `py pick.py --audit KEY_TEXT_MISMATCH,MCQ_NO_KEY`
   It prints the work folder (`Set aside (not for extraction)\Old work files\scripts-<date>-verify-<name>`).
3. **Verdicts.** For each page write `calc.py`, run it, then add the page's blocks to
   `verdicts.txt` (format in `apply_verdicts.py`'s header):
   ```
   @ MD|MDSP IBONG|356
   grade: checked; printed text corrected
   set Question: A 75 mm diameter shaft ... allowable shearing stress is 200 MPa ...
   basis: REFRESHER SET 1 #99 prints 200 MPa. T = 3,581 N-m; F = 95,504 N; L = 31.83 mm, option B.
   ```
   A card picked but left without a block is simply not changed. Cut-off stems: restore
   them from a twin or the source page (`Source` and `Orig Q#`; render a PDF page with
   question-extraction's `look.py`). An item that cannot be repaired at all
   (stem and options from two different questions): `quarantine: <why>`.
   Run the `declauding` skill on the basis lines; check no number changed.
4. **Check, then write**: `py apply_verdicts.py <work>` lists every change and every
   problem; fix and repeat until it is clean. Then
   `py apply_verdicts.py <work> --apply --tag verify-<name>` (backup in
   `QBank App\backups`). Read the `changes-<time>.txt` it leaves: each reason must sit
   on its own card.
5. **Close**: `py "QBank App\tools\qbank_lint.py" "<QBANK>"` must pass (no CONFIRMED
   card with a hard defect). Then in `QBank App`: `buildtools\node\node.exe tools\build-data.js`
   and `buildtools\node\node.exe tools\test-logic.js`. Ask before `SYNC.bat`.
6. **Record**: entry in `_CONTEXT\logs\extraction.md` (keys changed, text fixed, set
   UNCHECKED, quarantined, backup, work folder, checks). Remove settled cards from
   `OPEN.md`; add the ones that need a source or John's call.

## Where wrong keys hide (look here first, still check each card)

- Runs of bad keys in one stretch of a source; option sets whose four values are the
  same digits in another order (the key points at a scramble).
- Unit traps: kW and hp, psia and psig, kW and TR, degC labelled K, short and metric ton.
- Straight-line interpolation where the property is not linear (boiling point vs
  pressure); keyed values that are the source's rounding of a different formula.
- Psychrometric and steam-trap or refrigerant-control definitions swapped between twins.
- The same question on two sheets with different keys: settle both together, citing each other.
- Stems that lost a number (the key only works with a value the stem no longer gives):
  back-solve it, restore it from a twin, or `[stem incomplete]` and UNCHECKED.
