# Question Extraction

Turn a raw question source into clean, traceable rows. The job is not "OCR the
document" - it is to reconstruct each question as a structured record, stem plus
options plus key, with nothing bleeding between fields and a pointer back to where
it came from.

The most common cause of a bad question bank is assuming a layout. Sources are laid
out differently, and a parser that works on one will silently scramble another:
interleaving columns, fusing two questions into one row, dropping an option,
binding an answer to the wrong item. **Look first. Confirm your reading on an item
you can check by eye before trusting it across the document.**

## Two jobs, not one

**New extraction** - a document that is not in the bank yet becomes rows.

**Re-extraction** - a single item already in the bank is broken (stem cut, options
missing, no key) and you go back to the source page to recover what was lost. This
is now the more common job, and it is the step that was skipped for months. Before
concluding that an item cannot be answered, **open the source and check whether the
answer was there all along.** On this bank it usually was.

## The standard row schema

One workbook: `MASTER Question Bank.xlsx`, sheet `Questions`, 22 columns. A second
sheet, `_QUARANTINE`, holds cards whose source is broken beyond repair; **any sheet
whose name starts with `_` is workbook-only** and is skipped by the app build and the
audit. Re-extraction may pull a card back out of it, but nothing should be written
into the deck from it without a fresh reading of the source.

```
CardID | No. | Question | A | B | C | D | Answer | Answer text | Type |
Subject Area | Topic | Subtopic | Group | Sheet | Source | Orig Q# |
Flag | MY NOTES | Status | Basis | Correction
```

Extraction fills: `Question`, `A`-`D`, `Answer`, `Answer text`, `Type`, `Source`,
`Orig Q#`, and the routing fields `Group` / `Sheet` / `Subject Area`.

- `CardID` is `Group|Sheet|No.` and is the key everything downstream joins on. It
  must be unique. `No.` and `Orig Q#` are **not** interchangeable - they drift apart
  (row No.573 carries Orig Q# 588), so never key anything on `Orig Q#`.
- `Question` is the stem only. No option text, no answer line, no trailing tail.
- `A`-`D` are the options in original order, one per cell. Option-less sources leave
  them blank.
- `Answer` is the option letter when the source prints a key; `Answer text` is the
  text of the correct option. For option-less items the value goes in `Answer text`
  with no letter.
- `Type` is the format - "Problem solving" or "Direct answer". It is populated on
  only about 16% of the bank and is **not reliable enough to decide what needs
  solving**. Fill it where obvious; do not lean on it.
- `Topic` / `Subtopic` are left blank here. The **topic-tagging** skill fills them
  from a closed vocabulary.
- `Status` / `Basis` are left blank here. The **answer-verification** skill owns
  them. New rows arrive as `UNCHECKED` (source-only) or `UNKNOWN` (no answer),
  never as `CONFIRMED`.
- `Flag`, `MY NOTES` and `Correction` are the warning trio on a card whose printed key is
  wrong: a short machine-readable warning, the reasoning, and the corrected answer stated on
  its own. Extraction writes none of them and must **never clear them** - they are what
  stands between a reader and a wrong answer.

`Source` and `Orig Q#` are non-negotiable - they are what lets anyone go back to
the original when a row looks wrong later. **Put the page number in `Source`.** A
later pass will want to rasterise exactly the right page without hunting.

## Stem integrity - the defect that does the most damage

A truncated stem that still carries options and a key looks complete, and later
gets rubber-stamped as verified. This happened: `"sewage is known as:"` was really
`"The chemical most commonly used to speed sedimentation of sewage is known as:"`.
The audit flagged it, the source gave the real stem, and the key (Lime) was fine.
The fix belonged in the extraction, not the answer.

A stem must be a complete question:

- It must not start mid-sentence. A first non-space character that is a lowercase
  letter has almost certainly lost its opening. (Numeral-led "10 to the ..." and
  fill-in "_____ is ..." are complete and fine.)
- It must not be a bare fragment ("Dressing", "10 deg"), contain a spreadsheet error
  (`#VALUE!`), or run under about six real characters.
- Options must not have bled into the stem, and the stem must not have bled into an
  option cell - watch for `Answer:` or a following question inside option D.
- The stem must not have been **cut with its tail stored as the answer**. Real case:
  the bank held `"The peak power that can be produced on an"` with answer
  `"occasional basis"`, when the page reads "...on an occasional basis" and the
  answer is "Intermittent Rating". When you see this pattern, rasterise the page and
  read it as an image before writing anything.

After extraction, run `qbank_audit.py` (shared with answer-verification) and
recover every `STEM_TRUNC_HARD` / `STEM_TRUNC_SOFT` / `STEM_VALUE_ERR` /
`OPTION_BLEED` / `OPTIONS_IN_ANSWER` finding from the source. A stem you cannot
complete from the source is left honestly broken, never shipped as a normal row.

## Workflow

### Step 1 - Inspect before extracting

Rasterise a few representative pages and actually look at them
(`pdftoppm -png -r 200 <pdf> <prefix>`, then read the PNGs). Settle five things:

1. **Layout.** Two-column interleaved, or full-width single-column? Column counts
   vary page to page - do not decide from the first page.
2. **Answer-key style.** An `Answer:` / `Ans. X` line, a trailing bare letter, an
   asterisk or bold on the correct option, a separate key section, a **separate
   column in a spreadsheet**, worked solutions printed alongside, or no key at all.
   Decide this before anything else. **Check every column of a tabular source** -
   the single biggest failure in this project's history was reading columns A-E of
   `Elements.xlsx` and never noticing the answer key sat in column F, which left
   612 cards looking keyless for months.
3. **Option markers.** `a)` `b)`, `A.` `B.`, `(a)`, numerals - note the exact
   pattern; the parser keys off it.
4. **Are there options at all?** Open problems and worked examples become
   option-less rows, not rows with invented choices.
5. **Is content invisible to text extraction?** Word-generated PDFs (`pdfinfo`
   Creator says "Microsoft Word") often embed equations and boxed final answers as
   drawing objects, so `pdftotext` returns blank gaps exactly where the answer is.
   Those pages must be rasterised and read as images.

Write down what you found before moving on. If the layout varies, detect it per
page rather than globally.

### Step 2 - Extract per layout

**Two-column interleaved** - use `pdftotext -layout` and split each line at the
gutter. Detect the gutter as the widest column run that is blank on every line of
the page; it is usually stable within a document. Read the **whole left column
before the right**. Plain `pdftotext` without `-layout` interleaves the two columns
line by line into nonsense.

**Full-width single-column** - extract line text directly and split on the option
markers. The hazard here is several options packed onto one line.

**Verify the key binding direction** on an item you can check independently. In the
IBONG decks the answer line binds to the item **above** it. Getting the direction
wrong mis-keys an entire run.

**Treat stem and answer as an ordered stream**, not as page-local pairs. An answer
at the top of page 7 can belong to a stem at the foot of page 6, and the pairing
has to carry across column and page boundaries.

Separate stem from options cleanly. The stem ends where the first option marker
begins. Guard both ends: some extractions lose the beginning of stems. If a run of
stems starts with lowercase fragments, the opening lines were dropped - re-extract
that page region rather than accepting them.

### Step 3 - Missing, running, or malformed markers

Recover **positionally**, never by blindly shifting:

- **Missing marker.** `a) 0.868  0.688  c) 0.886  d) 0.986` is missing its `b)`.
  The right reading is A=0.868, B=0.688, C=0.886, D=0.986. Do not shift C into B
  and leave D empty.
- **Running letters.** Some sources continue letters across consecutive items
  (`e) f) g) h)` for the next question), print options as side-by-side pairs, or
  scramble them (two c's, no b). Map positionally: the Nth through (N+3)th options
  in a run are that question's A-D.
- **False markers.** An abbreviation with periods - `C.O.P.`, `B.T.U.`, initials -
  reads as an option marker. Be suspicious of a lone capital-plus-punctuation
  mid-line. An `Answer:` line bleeding into option D can swallow whole runs of
  following questions, so presence-check that every expected item became its own row.
- **Fused questions.** Do not invent a split you are unsure of. Extract what is
  unambiguous and leave the rest honestly broken - a wrong guess is worse than an
  admitted gap.

### Step 3b - Value-level garbles, caught while the source is still open

Fixing these later costs a full audit pass:

- **Percents divided by 100** - `2%` arriving as `0.02`.
- **Ratios and fractions re-parsed as dates or times** - `40:1` stored as
  `1 day, 16:01:00`, `3/4` as `2026-03-04`, `3:2` as `03:02:00`. Endemic in the
  spreadsheet sources. When the text is mangled, the option **letter** is still good.
- **Lost minus signs and exponents** - `-253 C` becoming `253 C`; `10^7` flattened
  so the whole option set is one power of ten off; `x 10-3` losing its caret.
- **Lost sub- and superscripts** - `NH3` -> `NH`, `CO2` -> `CO`, `m3` -> `m`.
- **Duplicated options.** Two identical options almost always mean a lost sign or
  subscript, not a source that printed a duplicate. 88 rows in the current bank
  carry this.

### Step 4 - Non-PDF and option-less sources

- **Tabular sources** already contain fused options and truncated stems. Treat them
  with the same suspicion as OCR output, and **read every column** before deciding
  a key is absent.
- **Option-less items** - leave A-D blank, put the value in `Answer text` with no
  letter, set `Type` to the computational label.
- **Duplicate tails.** Some sheets end in a duplicated or triplicated run of items
  that appear elsewhere, sometimes with options mis-extracted into the stem as
  running E-H / I-L letters, sometimes lost entirely. Extract them, but
  presence-check the run against the rest of the bank first - their verified twins
  usually carry the answers, and a targeted re-extraction of just those pages can
  restore real options.

### Step 5 - Load into the workbook

Append to `MASTER Question Bank.xlsx`, matching the existing 22-column header
exactly. Assign `No.` sequentially within the sheet and build `CardID` from
`Group|Sheet|No.`.

Operational rules that prevent data loss:

- **Back up MASTER before writing.** Copy it to
  `QBank App/backups/<label>-<timestamp>/`.
- **Never overwrite a workbook that is open in the spreadsheet application.** Write
  a copy and swap it in after the user confirms the original is closed.
- **Preserve the formatting.** MASTER has `wrap_text` on for every cell, column
  widths set, the header bold and frozen at A2, and autofilter on. openpyxl keeps
  this on a load-and-save, but any cell you write needs
  `Alignment(wrap_text=True, vertical='top')` applied again.
- With openpyxl, `ws.cell(r, c, None)` does **not** clear a cell - `None` is
  ignored. Clear with `ws.cell(r, c).value = None`.
- **Leave exactly one clean copy.** Remove interim and lock leftovers once the user
  confirms.
- Treat temp directories as ephemeral. Recreate loader scripts rather than reusing
  a stale copy of unknown origin. If images must be viewed by a tool that cannot
  reach the scratch directory, copy them into the shared workspace first.

### Step 6 - Hand off

Extraction stops at clean rows with the answer filled where the source provided one
and blank where it did not. Report the counts - rows added or repaired, how many
came with a key, how many are keyless, how many are option-less - and hand to
**answer-verification**, which decides `Status` and `Basis`, and to
**topic-tagging**, which fills `Topic` and `Subtopic`.

## Tooling

`pdftotext -layout` (poppler) for layout-preserving text, `pdftoppm -png` for
rasterising ambiguous pages, `openpyxl` for loading
(`pip install openpyxl --break-system-packages`).

Bundled in `scripts/`, all optional starting points: `render_pages.py` rasterises
pages for inspection; `detect_gutter.py` finds the two-column gutter by projecting
ink density; `crop_columns.py` splits a page at its gutter; `load_to_xlsx.py`
appends schema rows and refuses to write when a lock file is present. Run any with
`-h`.

The verification skill's `qbank_sweep_pdf.py` already parses the IBONG two-column
decks correctly - gutter detection, left-column-first ordering, cross-page stem and
answer pairing, footer stripping in both `7|Page` and `11 | P a g e` forms, and the
U+F0A7 bullet character. Reuse it rather than writing a fourth parser.

---

## Project profile - ME board-exam question bank

Everything above is general. This section is the concrete detail for the bank this
skill was built on.

**The workbook.** One file, `ME FILES V2/MASTER Question Bank.xlsx`, 8,546 rows in `Questions` plus 17 in `_QUARANTINE`,
the 22-column header above. The old per-group `MATH` / `MD` / `PIPE Question
Bank.xlsx` files are frozen backups from before the Phase-2 merge - do not append
to them. Sources live in `ME FILES V2/DONE/`; all 82 of them are on disk.

**Where the answer keys actually are.** This is the finding that reframed the whole
project - roughly 1,600 cards looked keyless and were not:

- `DONE/PIPE Reviewer/IPE/Elements.xlsx` - **the key is in column F**, and 2,287 of
  its 2,291 rows have an A/B/C/D there. The original extraction read columns A-E.
  624 hidden cards traced to this file; 612 already agreed with column F.
- `DONE/PIPE Reviewer/PIPE/IBONG TIRIRIT (PIPE 1-8).pdf` and the MDSP decks - each
  item prints **`Ans. X`** on its own line after the options, binding to the item
  above. Around 1,000 more cards. Two-column layout.
- Five of those Elements rows are broken in the **source spreadsheet itself**
  (option bleed at row 1214, duplicate options at 1220, wrong option set at 853).
  Re-extraction cannot fix those; they need the original printed book.

**Source families and their traps:**

- **IBONG TIRIRIT PDFs** (MATH / MDSP / PIPE) - two-column interleaved,
  `pdftotext -layout` plus a gutter split around character columns 35-120. The
  answer line binds to the item **above**. Page attribution in the bank drifts by
  plus or minus one, so match rows by stem similarity across the whole document,
  not by the recorded page.
- **"PIPE 8"-family items lose the BEGINNING of stems** - runs of items starting
  mid-sentence because the opening line was dropped. Six of them had the stem cut
  with its tail stored as the answer.
- **Running, paired and scrambled option letters** - letters run E-H then I-L across
  consecutive items (PIPE 1), appear as side-by-side pairs (PIPE 2), or are
  typo-scrambled (two c's, no b).
- **Abbreviation false markers** - `C.O.P.`, `B.T.U.`. Watch cells matching
  `\s[BCD][.)]\s` for fused options, and watch for an `Answer:` line bleeding into
  option D, which can swallow whole runs of following questions.
- **Word-generated solution books** (Bluebook Problems) - the worked solution after
  each item, including the bold final answer, is an equation object invisible to
  `pdftotext`. Confirm with `pdfinfo`. Rasterise only the pages you need, mapped
  through `Source`; about 100-110 dpi is comfortably readable for US letter.
- **Spreadsheet sources** - `Elements.xlsx`, `MachineDesign-Elements (2).xlsx` and
  `listahan.xlsx` already contain fused options and truncated stems. `listahan.xlsx`
  has **no header row**: `q=2, opts=3:4:5:6, key=7, first=2`.
  `More Practice Solving.xlsx` is a bare single-column list of stems - every row
  becomes an option-less open problem.
- **Option-less sources** - `Ref Prob`, `More Practice Solving`, the ALCO
  `Problem-Set-PPE-Day-*.pdf` sets, and some IBONG tails.
- **Duplicated tails** - the MDSP IBONG tail (items ~1182-1429), whose options were
  mis-extracted into the stem as running E-H / I-L letters, and the IBONG PIPE tail
  (items ~946-1412), whose option cells were lost entirely while the stems duplicate
  keyed PIPE Bank items. Both have verified twins in the bank; cross-reference
  rather than re-solve, and consider re-extracting just those source pages.

**The re-extraction queue was worked to completion on 2026-08-09.** All 317 cards
that had been sitting unresolved were re-read from their own sources, column-aware,
with imaging where the text layer failed. What it found is worth carrying forward:

- **66 of 98 "damaged" stems matched the source character for character.** Nothing
  had been lost; the reviewer prints them that way. Those cards are flagged
  `DEFECT IS THE SOURCE'S`, not repaired.
- **25 of 45 "lost" option sets came from `IBONG TIRIRIT (PIPE 8).pdf`, which prints
  no lettered options anywhere** - it is a direct-answer reviewer. Empty option cells
  are correct there.
- Genuinely recovered: lost degree symbols in answers (`30C to 110C` was
  `3 deg C to 11 deg C`), three items whose continuation had been stored as the
  answer because they run over a page break, two Bluebook combustion problems that
  had lost their whole ultimate analysis, and eight items on MDSP 7 pages 25 and 30
  where the reviewer labels options **E, F, G, H** while still keying "Ans. A" - the
  mapping is positional and the same questions printed earlier with A-D labels prove
  it.
- 17 cards could not be repaired by any means and were moved to the `_QUARANTINE`
  sheet with a written record of what was tried.

**The lesson to carry:** check the source before believing a defect is yours. The
audit had been measuring the reviewers' defects and attributing them to the
extraction.

## Reading a two-column PDF

Flattening a two-column page interleaves the columns, so a stem comes out with a
sentence from its neighbour spliced through the middle. Once, 47 stems were restored
that way and all 47 had to be reverted.

Crop the page at the gutter and extract each half separately. Find the gutter from
the distribution of word left-edges - the widest run in the middle third that no word
starts in or crosses, with a fair share of words on each side. If no clean gutter
exists, the page is single-column and says so; do not assume either way.

Three more traps, all of which have bitten:

1. **Item boundaries differ by document** - bulleted (U+F0B7), keyed (each item closes
   with `Answer: X`), or numbered. Try numbered first on a densely numbered page even
   when it also has answer lines, because several items there share one key.
2. **The page footer sits at the foot of the LEFT column**, so an item running over the
   break ends mid-column, not at the end of the page. Merge on the footer itself.
3. **Column-break fragments** - a piece opening with an option letter or an `Ans.` line
   is not a stem and belongs to the item before it.

Where the text layer cannot carry the item at all - a matrix printed as a graphic -
rasterise the page and read the picture. That is the fallback, not a last resort.

**Gate every restoration** before writing: the stored stem's opening must still match,
no answer or solution text may have leaked in, no second question number may appear
inside it, and the growth must be believable. Then read the accepted ones by eye. The
gate is a filter, not a verdict.

**Expect most "damage" to belong to the source.** Of 98 stems believed damaged in one
pass, 66 matched the reviewer character for character, and of 45 option sets believed
lost, 25 came from a direct-answer reviewer that prints no options at all. Check the
source before believing the defect is yours.
