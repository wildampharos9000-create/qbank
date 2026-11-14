---
name: question-extraction
description: >-
  Extract multiple-choice exam/review questions from source documents (scanned
  or digital PDFs, and tabular files) into a clean, structured spreadsheet. Use
  this whenever the user wants to pull questions out of a question booklet,
  reviewer, board-exam PDF, or any document where MCQs need to become rows in an
  .xlsx question bank. Triggers on phrases like "extract these questions", "turn
  this reviewer into a spreadsheet", "add this set to my question bank", "pull
  the questions and choices out of this PDF", or naming a source document plus a
  target sheet. Handles two-column interleaved layouts, full-width single-column
  layouts, and option-less problem sets; detects the answer-key style; and
  preserves traceability back to the source. After extraction, the companion
  answer-verification skill checks and flags the rows.
---

# Question Extraction

Turn a raw question-source document into clean, traceable rows in a spreadsheet
question bank. The job is not "OCR the document" - it is to reconstruct each
question as a structured record (stem + options + answer) without text bleeding
between fields, while keeping a pointer back to where each item came from.

The single most common cause of a bad question bank is skipping inspection and
assuming a layout. Sources are laid out differently, and a parser that works on
one will silently scramble another (interleaving columns, merging two questions
into one row, dropping an option, binding an answer to the wrong item). So always
look first, and confirm your assumptions on a known item before trusting them
across the whole document.

## Standard row schema

Every extracted question becomes one row with these columns, in this order:

```
No. | Question | A | B | C | D | Answer | Answer text | Type | Flag | MY NOTES | Source | Orig Q#
```

- `No.` - sequential 1..N within the sheet, assigned after extraction.
- `Question` - the stem only. No option text, no answer line, no trailing
  "Answer:" tail.
- `A`-`D` - the options, each in its own cell, in original order. Some sources are
  option-less (see below); those rows have blank A-D. (Widen to more columns only
  if a source genuinely uses five or more options.)
- `Answer` - the option letter when the source provides a key; else blank.
- `Answer text` - the text of the correct option, when known. For option-less
  (open / worked-example) items this holds the answer value with no letter.
- `Type` - the question *format*, e.g. "Problem solving" (computational) vs
  "Direct answer" (definition/theory). Fill it where obvious; it need not be on
  every row.
- `Flag` - left blank here; the answer-verification skill fills it.
- `MY NOTES` - the user's instruction column; never overwrite it during extraction.
- `Source` - the source filename (and page, if helpful).
- `Orig Q#` - the question number as printed in the source, so every row traces back.

`Source` + `Orig Q#` are non-negotiable: they are what let anyone go back to the
original when a row looks wrong later. If you append to an existing workbook, match
its header exactly rather than imposing a different column set.

## Workflow

### Step 1 - Inspect before extracting

Rasterize a handful of representative pages to images and actually look at them
(for PDFs, `pdftoppm -png -r 200 <pdf> <prefix>`, then read the PNGs). Determine
four things:

1. **Layout.** Is it (a) *two-column interleaved* - two narrow columns side by
   side, read down the left then down the right; or (b) *full-width single-column*?
   Column counts can vary page to page - do not decide from the first page alone.

2. **Answer-key style.** How is the correct answer marked? Common forms: an
   `Answer:` / `Ans.` line; a trailing bare letter; an asterisk, bold, or
   highlight on the correct option; a separate answer-key section; worked solutions
   printed alongside; or **no key at all**. Decide this up front - whether a source
   even *has* a key changes everything downstream.

3. **Option markers.** How are options delimited - `a)` `b)`, `A.` `B.`, `(a)`,
   numerals? Note the exact pattern; the parser keys off it.

4. **Are there options at all?** Some sources are open problems or worked examples
   with no lettered choices. Detect this now - those become option-less rows, not
   rows with invented choices.

Write down what you found before moving on. If the layout varies across the
document, plan to detect it per page rather than globally.

### Step 2 - Extract per layout

**Two-column interleaved** -> use a layout-preserving text extraction (for PDFs,
`pdftotext -layout`) and then split each line into left/right halves at the column
gutter (detect the whitespace valley between the columns; it is usually stable
within a document). Do NOT use naive full-width text extraction - it interleaves
the two columns line-by-line into nonsense. When the split is ambiguous on a page,
rasterize it and read the image to recover the true reading order.

**Full-width single-column** -> extract the line text directly, then split on the
option markers you identified. The hazard here is options packed onto one line.

**Verify the answer-key binding direction.** In some layouts an answer marker binds
to the item *above* it rather than the one below (or vice versa). Before trusting it
across the document, check the binding on an item whose answer you can confirm
independently. Getting the direction wrong mis-keys an entire run of rows.

In all cases, separate stem from options cleanly. The stem ends where the first
option marker begins. Do not let option text leak into `Question`, and do not let a
trailing answer line leak into the last option.

### Step 3 - Handle missing, running, or malformed markers

Real sources drop, continue, or scramble markers. Recover **positionally** rather
than blindly shifting:

- **Missing marker.** A line like `a) 0.868  0.688  c) 0.886  d) 0.986` is missing
  its `b)`. The right reconstruction is `A=0.868, B=0.688, C=0.886, D=0.986` - the
  second value belongs to B even though its marker is absent. Do NOT shift C into B
  and leave D empty.
- **Running / continuing letters.** Some sources continue the option letters across
  consecutive items (e.g. `e) f) g) h)` for the next question), print options as
  side-by-side pairs, or scramble them (two of the same letter, a skipped letter).
  Map them positionally back to A-D per item - the Nth through (N+3)th options in a
  run are the A-D of that question.
- **Marker false positives.** An abbreviation containing a period (for example
  `C.O.P.`, `B.T.U.`, initials) can be misread as an option marker. Be suspicious of
  a lone capital-letter-plus-punctuation embedded mid-line, and of an answer line
  bleeding into the last option cell - such bleed can swallow whole runs of the
  following questions, so presence-check that every expected item still appears as
  its own row.
- **Fused questions.** If two questions were fused into one block, do not invent a
  split you are unsure of. Extract what is unambiguous and leave the rest for the
  verification pass to flag as corrupted - a wrong guess is worse than an honest gap.

### Step 4 - Non-PDF and option-less sources

- **Tabular sources.** Some sources are spreadsheets or tables themselves. Their
  cells often already contain fused options and truncated stems - treat them with
  the same suspicion as OCR output, not as clean input.
- **Option-less items.** For open problems or worked examples, leave A-D blank, put
  the answer in `Answer text` with no letter in `Answer`, and set `Type` to the
  computational label. The verification skill will solve or record these.
- **Duplicate tails.** Some sources end in a duplicated or triplicated run of items
  that already appear elsewhere. Extract them, but expect verification to
  cross-reference them to their verified twins rather than re-solve from scratch.

### Step 5 - Load into the workbook

Append rows to the target sheet, creating it with the standard header if absent.
Number rows 1..N as you load.

Operational rules that prevent data loss:

- **Never overwrite a workbook that is open in the spreadsheet application.** Many
  apps hold a lock file while a workbook is open; writing in place can fail or
  corrupt. If the target is open, write to a copy and overwrite in place only after
  the user confirms the original is closed.
- **Leave exactly one clean copy.** Remove interim/backup/lock leftovers once the
  user confirms - the goal is a single source of truth.
- With `openpyxl`, `ws.cell(r, c, None)` does **not** clear a cell - `None` is
  ignored. To clear, assign `ws.cell(r, c).value = None`.
- **Treat any temp/working directory as ephemeral.** Loader or apply scripts you
  write to a scratch directory may not survive between sessions - recreate them
  rather than assuming they persist, and do not reuse a stale copy of unknown origin.

### Step 6 - Hand off

Extraction stops at clean rows with `Answer` / `Answer text` filled where the
source provided them and blank where it did not. Report the counts - rows added,
how many came with a key, how many are keyless, how many are option-less - and
note that the answer-verification skill is the next step to flag and, where needed,
solve the keyless items.

## Tooling notes

Typical toolchain: a layout-preserving PDF text extractor (`pdftotext -layout` from
poppler), a rasterizer for inspecting ambiguous pages (`pdftoppm -png`), and
`openpyxl` for loading. Install what is missing (e.g.
`pip install openpyxl --break-system-packages`, poppler utilities via the system
package manager). These are starting points - adapt per source, but reuse a
consistent approach so each new set does not reinvent gutter detection or safe
loading.

**Bundled helper scripts** (in `scripts/`, optional starting points you can adapt):
`render_pages.py` rasterizes pages for inspection; `detect_gutter.py` finds the
two-column gutter by projecting ink density; `crop_columns.py` splits a page at its
gutter into left/right crops; `load_to_xlsx.py` appends schema rows and refuses to
write when a lock file is present. Run any with `-h` for options.

---

## Project profile - ME board-exam question bank (and similar reviewers)

Everything above is general. This section carries the concrete specifics for the
mechanical-engineering board-exam bank this skill was built on; apply it directly to
that project, and use it as a model when a new source resembles these. If you are
working on an unrelated bank with no context, you can ignore this section.

**The workbooks.** Three master files - `MATH Question Bank.xlsx`,
`MD Question Bank.xlsx` (machine design), `PIPE Question Bank.xlsx` (power/thermo/
refrigeration) - each using the full 13-column header exactly as in the schema
above. `Type` is populated only partially (~30%) and only ever holds "Problem
solving" or "Direct answer". Match the existing header when appending; do not
reintroduce an older 11/12-column layout.

**Source families and their traps:**

- **IBONG TIRIRIT PDFs** (MATH / MDSP / PIPE sets) are two-column interleaved.
  `pdftotext -layout` + a column split auto-detecting the gutter around character
  columns ~40-130 is reliable; plain `pdftotext` is not. In these, the **answer line
  binds to the item ABOVE it** (`Ans. X`, `Answer: x) text`, a bare trailing letter,
  or a `*` on the option). Rasterize (`pdftoppm`) and read the image whenever a page
  is ambiguous.
- **Running / paired / scrambled option letters.** Letters run E-H, I-L across
  consecutive items (PIPE 1), appear as side-by-side pairs (PIPE 2), or are
  typo-scrambled (two c's, no b). Map positionally to A-D per item.
- **Abbreviation false markers.** `C.O.P.`, `B.T.U.` and similar get read as option
  markers. Watch cells matching `\s[BCD][.)]\s` for fused options, and watch for an
  `Answer[s]:` line bleeding inside an option-D cell - that bleed can swallow whole
  runs of the following questions, so always presence-check embedded items against
  the bank.
- **Spreadsheet sources.** `Elements.xlsx` and `listahan.xlsx` are source files whose
  cells already contain fused options and truncated stems - treat as suspect input.
- **Option-less sources.** `Ref Prob`, `More Practice Solving`, the `ALCO` problem
  sets, and some IBONG tails are open problems / worked examples with no A-D options -
  answer goes in `Answer text`, no letter, `Type = Problem solving`.
- **Duplicated tails.** Some sheets end in duplicated/triplicated runs (e.g. an MDSP
  IBONG tail around items ~1182-1429 whose options were mis-extracted into the stem as
  E-H/I-L, leaving A-D blank) - cross-reference to their verified twins rather than
  re-solving; a targeted re-extraction can recover real A-D options if the user wants it.

**Companion files kept alongside the workbooks:** `QUESTION BANK REPORT.md`,
`ANSWER CONFLICTS.md`, `UNEXTRACTABLE ITEMS.md`, and the shared worked-solutions PDF
`ME_Board_Computational_Solutions.pdf`. The answer-verification skill maintains these.
