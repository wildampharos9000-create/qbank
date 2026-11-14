# Answer Verification

Make a question bank trustworthy, one document at a time, and never claim more
than was actually checked.

**A wrong answer displayed as correct is the worst outcome** - worse than an
admitted "I could not settle this one." Bias toward recording uncertainty.

## The one thing that matters most

Trust is a **field**, not a sentence. It lives in the `Status` column, which holds
exactly one of three words, and `Basis`, which says in one line why.

| Status | What it claims | Shown in the app as |
|---|---|---|
| `CONFIRMED` | **The fact itself was checked** - recomputed, cited to an external authority, settled by definition, or found in a second independent source document that agrees. | "fact verified", dealt normally |
| `UNCHECKED` | Faithfully copied from a named source page. The source is the only authority behind it; the fact has not been checked. | "source only", dealt normally |
| `UNKNOWN` | A defect has been found and its disposition is not decided yet. **A working card should never be left here** - see "What to do with a card whose key is wrong". | "no verified answer", never dealt by default |

`Flag` is **not** a trust column and must never be read to decide a status - every
version of this project that stored trust as English prose ended with tools guessing
meaning by substring match. Since 2026-08-09 it has one narrow job instead: it carries
a short warning on cards whose printed key is wrong but which are still dealt, in the
fixed form `<WARNING> - see MY NOTES`. The warnings in use are `KEY WRONG AS PRINTED`,
`KEY DISPUTED`, `SOURCE DEFECTIVE`, `STEM DAMAGED`, `STEM VALUE WRONG`,
`SOURCES DISAGREE`, `DUPLICATE OPTION IN SOURCE`. **Do not clear these.**

**"Matches what the source prints" is not "is true."** These reviewers print wrong
keys 2-4% of the time, measured across three separate documents. A faithful
transcription of a wrong key is `UNCHECKED`, never `CONFIRMED`.

## The workbook

One file: `MASTER Question Bank.xlsx`, sheet `Questions`, 8,546 rows, 21 columns:

```
CardID | No. | Question | A | B | C | D | Answer | Answer text | Type |
Subject Area | Topic | Subtopic | Group | Sheet | Source | Orig Q# |
Flag | MY NOTES | Status | Basis
```

- `CardID` is `Group|Sheet|No.` and is **the only safe key**. `No.` and `Orig Q#`
  are offset from each other (row No.573 carries Orig Q# 588). Keying verdicts on
  `Orig Q#` has already written one card's reasoning into another card's Basis.
- The per-group `MATH` / `MD` / `PIPE Question Bank.xlsx` files are **frozen
  backups** from before the Phase-2 merge. Never verify against them; a gate
  pointed at a frozen file guards nothing.
- A second sheet, `_QUARANTINE`, holds 17 cards that cannot be studied from: their
  source is itself broken and re-extraction, column-aware and then by imaging, could
  not repair them. **Any sheet whose name starts with `_` is workbook-only** - the app
  parser and `qbank_audit.py` both skip it, so a quarantined card is neither dealt nor
  counted as debt. Keep that convention; do not delete quarantined rows, because the
  row records which source page failed and what was tried.
- `Type` is populated on only about 16% of rows and **does not tell you what needs
  solving**. One pool carried 240 board problems filed as `Direct answer` or blank.
  Judge from the stem.
- `MY NOTES` is shown to the reader in the app, under the revealed answer. It has
  two kinds of content and they are told apart by what they say. A short instruction
  from the bank's owner is to be resolved and then cleared (`ws.cell(r,c).value =
  None`; `ws.cell(r,c,None)` does *not* clear). A **warning note** - one that opens
  "The printed key is wrong", "The source itself is defective", "The printed key is
  disputed" or similar, and is paired with a `Flag` - is permanent. Never clear those;
  they are the only thing standing between the reader and a wrong answer.

## Evidence grades

Every `CONFIRMED` row opens its `Basis` with a grade in square brackets, so the
strength of a claim is visible without re-deriving it:

| Grade | Means |
|---|---|
| `[recomputed]` | worked through from the printed data |
| `[recomputed; one stem datum recovered - weaker]` | a missing stem value was fitted to the answer and came out clean - real but circumstantial |
| `[web-cited]`, `[ASHRAE ...]`, `[ASME ...]`, `[steam tables]` | checked against a named external authority |
| `[settled by definition]`, `[settled by theory]`, `[standard definition]` | follows from the definition or the governing law |
| `[stem-contradiction]` | the stem itself rules the printed key out |
| `[inherited from verified twin]` | an exact-stem twin was fact-verified and agrees |
| `[standard practice]`, `[shop-practice consensus (weaker)]` | professional convention, not derivable |
| anything ending `- weaker` | the claim holds, but the evidence is indirect |

`UNCHECKED` and `UNKNOWN` rows write the reason instead: what is truncated, what is
disputed, which source page is the only authority.

## The workflow, per card

This is the order the bank's owner asked for, and the July passes skipped step 2
on 82 cards whose source was sitting on disk the whole time.

1. **Assess the current status.** What does the card already claim, and on what?
2. **If the question or the answer is unclear, open the ORIGINAL source file and
   re-extract that item.** Do not reason around a broken stem. Most "no key in
   source" claims turned out to be false - the key was in the document and the
   original extraction never read it. Skip this step only when nothing was lost.

   Read a two-column PDF **column-aware**: crop the page at the gutter and extract
   each half separately. Flattening the page interleaves the columns and splices a
   neighbouring sentence into the middle of the stem - 47 stems were restored that
   way once and all 47 had to be reverted. Where the text layer cannot carry the item
   at all (a matrix printed as a graphic), rasterise the page and read the picture.
   Gate every restoration: the stored stem's opening must still match, no answer or
   solution text may have leaked in, no second question number may appear inside it,
   and the growth must be believable. **Then read the accepted ones too** - the gate
   is a filter, not a verdict.

   Expect most "damage" to be the source's. Of 98 stems believed damaged, 66 matched
   the reviewer character for character. A card whose text matches its source is not
   broken; the reviewer is. Flag it and say so rather than trying to repair it.
3. **Verify the answer itself** - recompute it, cite it, or settle it by
   definition. Write the grade and the reasoning into `Basis`.
4. **Put worked solutions into the companion PDF**
   (`_References/ME_Board_Computational_Solutions*.pdf`), appended with reportlab +
   pypdf. **Never rebuild it** - it is the only durable cumulative record.

### The standard for conflicts

**Decide the conflicts yourself, checking online sources. Only record something as
unverifiable after genuinely finding nothing.** Do not hand the user a decision
list to tick - that is what made the earlier attempts collapse. Record the evidence
grade so the decision can be audited later.

## The method: sweep by source document, not card by card

The bank records about 5,250 distinct `Source` strings, but they collapse to **82
real documents**, all present in `DONE/`. Verifying one document settles every row
that came from it, and the concentration is heavy enough to be finishable: the top
5 documents cover 62% of what is left, the top 12 cover 86%.

```
python3 scripts/qbank_sweep.py --plan                 # what to do next, ranked
python3 scripts/qbank_sweep.py --doc "<filename>"     # every row from one document
```

Running one sweep: list the rows, open the document once, compare each row against
what the document prints, then apply verdicts in a single commit. Transcription
checking goes fast; it is the problem solving that is slow, so separate the two.

A sweep closes a document out. Daily batches never closed anything, because they
scattered across sources - do not go back to them.

## The cheapest evidence in the bank is the bank itself

Before judging a card, check whether the same question appears elsewhere. This
sheet asks the same thing twice all over the place, and duplicates settle each
other. Nine long-standing flags were closed this way in one session.

Two hard rules learned by nearly getting them wrong:

- **Exact-stem twins only. Never auto-inherit on stem similarity.** A fuzzy pass
  would have inherited a verified platinum card onto a tungsten card and certified
  a false statement. Read near-twin matches individually before using any.
- **A self-contradiction is the best defect detector available.** When one card
  keys "gauge" and two others say absolute, or a card keys 1774 C for tungsten
  while its neighbour keys 3370 C for platinum (the two element names are
  transposed - both keys are right for the *other* card), the bank has told you
  where the error is.

## The workflow, per pass

**Step 0 - audit first. Never verify against an unaudited sheet.**

```
python3 scripts/qbank_audit.py "<folder with MASTER Question Bank.xlsx>" --out audit
```

Writes `audit/audit-findings.json` (keyed on CardID) and `audit/audit-report.md`.
Findings are graded HARD / WARN / INFO. Work the findings list, not an intuition
about which rows look fine.

**Step 1 - stem gate. It always precedes the answer.** You cannot verify an answer
to a question you cannot fully read.

- `STEM_VALUE_ERR`, `STEM_TRUNC_HARD` - the stem is broken. Recover it from the
  source page and cite it. If the source prints the same broken stem, say so and flag
  the card; if it cannot be repaired at all, move it to `_QUARANTINE`. Never CONFIRMED.
- `STEM_TRUNC_SOFT` - the opening was lost at extraction. Restore it from source.
- `STEM_TAIL_IN_ANSWER` - the stem was cut and its tail parked in the answer cell.
  Rasterise the page, read it as an image, and take both cells verbatim.
- `OPTIONS_IN_ANSWER`, `OPTION_BLEED` - hand back to **question-extraction**; these
  cannot be repaired from inside the bank.

**Step 2 - key gate.**

- Recompute every computational item from the stem. Do not trust a keyed numeric.
- Corroborate theory items against two or three independent sources before
  changing a key.
- When you change a key, update `Answer` **and** `Answer text` together, and say
  `key changed X -> Y` in `Basis` with the reason.
- A defective item - no correct option printed, options that are digit-scrambles of
  each other, an answer that contradicts the stem - stays `UNCHECKED` with the printed
  key untouched, and carries a `Flag` and a `MY NOTES` warning that states the real
  answer. Do not pick the least-bad option and do not hide the card.

**Step 3 - topics are not this skill's job.** `TOPIC_LEAK` / `TOPIC_MISSING` /
`TOPIC_PENDING` go to the **topic-tagging** skill. They are warnings here, not
blockers: a leaked topic mis-files a card, it does not make its answer wrong.

**Step 4 - lint to close. The pass is not done until this exits 0.**

```
python3 scripts/qbank_lint.py "<folder with MASTER Question Bank.xlsx>"
```

It re-runs the audit and fails if any `CONFIRMED` row has no Basis, no answer, a
broken stem, no key, a key letter that disagrees with its answer text, or a twin
that genuinely disagrees with nothing written to explain it. **Check the row count
in the output.** A pass line that does not say `8546 rows scanned` means the linter
found the wrong file, which is how a previous version scanned zero rows and printed
PASS. (8,546 is the deck; the 17 quarantined rows are not scanned.)

## Rules that do not bend

- **Never write question or option text.** If a row's options are unrecoverable,
  clear the cells. An honest blank beats a plausible invention.
- **Do not correct the source.** Typos and bad grammar stay exactly as printed.
- **No status without a basis.** `CONFIRMED` requires something checkable.
- **When a check trips on faithful source text, fix the check, not the data.**
- **Solution manuals are not authoritative.** Recompute first, compare second.
- **Key every verdict on `CardID`.**
- **Re-read a sample of applied rows after every commit.** A tuple slip in an apply
  script has silently dropped a `Basis` write before; the spot-check caught it.

## Traps this bank actually contains

- **Excel-mangled ratios and fractions.** Sources store `40:1` as `1 day, 16:01:00`,
  `3/4` as `2026-03-04`, `3:2` as `03:02:00`. When the text side is mangled,
  **compare option letters, not text.**
- **Unit artefacts masquerading as conflicts.** kW against hp, seconds against
  minutes, psia against psig, kW against tons of refrigeration, a degC span labelled
  K. Fold the units before calling a disagreement.
- **Percent against decimal.** Extract numbers from the raw string; a normaliser
  that strips the decimal point turns `0.88` into `0 88` and `980.66` into the same
  string as `9.8066`.
- **Numeric zero read as blank.** `str(s or '')` turns a zero-valued answer into an
  empty string, and every such row false-conflicts for ever. Use
  `'' if s is None else str(s)`.
- **Whole runs keyed A.** In `PIPE Bank 1-2399`, cards ~500-799 key A 193 times out
  of 320 - the source printed the correct option first. The answers are fine; the
  cards are useless as multiple choice. The fix is to **shuffle options at deal time
  in the app**, not to touch the data.
- **Digit-scramble option sets.** All four options are permutations of the same
  digits and the printed key points at a scramble. Always recompute.
- **Conflicting reviewer conventions between lineages** (belt speeds 4000-4500
  against 6000-7500; initial tensions 71 against 75 lb/in). Leave both source-only.
  Do not pick a side.

## Writing to the workbook

- **Back up first**: copy MASTER to `QBank App/backups/<label>-<timestamp>/`.
- **Never write a workbook that is open in Excel.** Write a copy and swap it in
  after the user confirms the file is closed.
- **Preserve the formatting.** MASTER has `wrap_text` on for every cell, column
  widths set, the header row bold and frozen at A2, and autofilter on. Loading and
  saving with openpyxl keeps this, but any cell whose value you change needs
  `Alignment(wrap_text=True, vertical='top')` set again.
- Spreadsheet row = `No.` + 1 (header row). State which one you mean.
- Apply scripts should **skip rows that already carry the verdict** so a re-run is
  harmless.
- Treat temp directories as ephemeral; recreate apply scripts each session rather
  than reusing a stale copy of unknown origin.

## Bundled scripts

In `scripts/`:

- `qbank_audit.py` - the deterministic defect scan. Reads MASTER, keys on CardID,
  grades findings HARD / WARN / INFO.
- `qbank_lint.py` - the closing gate. Fails on any CONFIRMED row the audit still
  flags hard. Requires `qbank_audit.py` beside it.
- `qbank_sweep.py` - `--plan` ranks source documents by how much a sweep would
  clear; `--doc` lists the rows from one document.
- `qbank_sweep_xlsx.py` - sweep helper for spreadsheet sources. `listahan.xlsx` has
  no header row: `--layout "q=2,opts=3:4:5:6,key=7,first=2"`.
- `qbank_sweep_pdf.py` - sweep helper for the two-column IBONG decks. Auto-detects
  the gutter as the widest always-blank column run, reads the whole left column
  before the right, pairs stem and answer as an ordered stream that carries across
  column *and* page boundaries, drops `7|Page` and `11 | P a g e` footers, knows the
  bullet is U+F0A7. Match bank rows by **stem similarity across the whole document,
  not by the recorded page** - page attribution drifts by plus or minus one. Use a
  token-Jaccard prefilter to the top 8 candidates before running difflib, or a
  400-row document times out. Cache the parse to JSON.

`openpyxl` is required (`pip install openpyxl --break-system-packages`).

**Read `MANIFEST.md` for the literal checklist to follow on every run, and
`PROJECT-PROFILE.md` for the ME-board specifics: current counts, formulas, the
recovery queue, and the defects still open.**

## What to do with a card whose key is wrong

Finding that a printed key is wrong is not a reason to hide the card. A hidden card
teaches nothing and the error is forgotten. Since 2026-08-09 the disposition is:

| Situation | Status | Flag | MY NOTES |
|---|---|---|---|
| Key wrong, text sound | `UNCHECKED` | `KEY WRONG AS PRINTED - see MY NOTES` | the right answer, and how to see it |
| No printed option is right | `UNCHECKED` | `SOURCE DEFECTIVE - see MY NOTES` | the real answer, stated plainly |
| Recomputation and key disagree, neither settled | `UNCHECKED` | `KEY DISPUTED - see MY NOTES` | both readings and why |
| Two sources in the bank disagree | `UNCHECKED` | `SOURCES DISAGREE - see MY NOTES` | what each says |
| Text unrepairable after re-extraction and imaging | move to `_QUARANTINE` | — | what was tried and why it failed |

**Leave the printed key exactly as the source has it.** The reader is being taught to
recognise a bad item, not handed a silently corrected one. `UNKNOWN` is now reserved
for the moment between finding a defect and deciding its disposition; a card should
not be left sitting in it.
