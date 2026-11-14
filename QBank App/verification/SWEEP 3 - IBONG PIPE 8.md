# Sweep 3 closed - IBONG TIRIRIT (PIPE 8).pdf

430 of 467 rows confirmed. 33 remain unchecked and 4 are flagged.

This is the first PDF source, and it needed a different tool from the two spreadsheets.

## The layout traps, and how each was handled

| trap | handling |
|---|---|
| two-column interleaved pages | `pdftotext -layout`, then split every physical line at the gutter, reading the whole left column before the right. Plain `pdftotext` interleaves the columns and destroys the pairing. |
| the answer belongs to the item ABOVE it | stems and answers paired as an ordered stream, never by proximity |
| an answer can land at the top of the next column or the next page | pairing carries across both boundaries, so a stem at the foot of page 6 still collects its answer from page 7 |
| page footers parsed as answers | footers dropped, in both the `7|Page` and spaced `11 | P a g e` forms |
| stems with lost beginnings | matched on stem similarity across the whole document rather than trusting the recorded page |
| units written out | "800 to 1000 F" and "800 to 1000 degrees F" compared as equal, likewise `~165` and `about 165` |

## Results

| | rows |
|---|---|
| matched the answer printed beneath the item | 415 |
| resolved after reading the page as an image | 11 |
| answered from a confirmed twin elsewhere in the bank | 4 |
| **confirmed** | **430** |
| page carries the stem but prints no answer, and no twin exists | 33 |
| defective source or defective row | 4 |

## Six rows had the stem and answer split in the wrong place

The bank's stem had been cut short and its tail stored as the answer, so the card was
unanswerable and quietly wrong. For example the bank held *"The peak power that can be
produced on an"* with the answer *"occasional basis"*. The page actually reads *"The peak
power that can be produced on an occasional basis"* and answers **Intermittent Rating**.

Pages 6 and 8 were rasterised and read as images before anything was written, and the
other four were confirmed against the extracted page text. Both cells were then taken
verbatim from the page. Nothing was composed.

## Two genuine defects, left honest

- **No.1117** - the PDF pairs *"An instrument used in the study of the properties of air"*
  with **Hydrometer**. A hydrometer measures the specific gravity of a liquid, and this
  same PDF uses it correctly for exactly that on p18. The instrument for air properties is
  a psychrometer. The source is wrong and prints no correct answer, so the row is left
  unanswered rather than guessed.
- **No.1337** - an MCQ whose options were extracted into the answer cell, with no key on
  the page. Needs its options re-extracted before it can be answered.

## Verification

Ten confirmed rows drawn at random were re-checked against the parsed page: ten of ten
agreed. (One flagged initially by the spot-check script, No.1056, differs only by
"F" versus "degrees F" - a limitation of the check, not of the data.)

## Next

`python3 "QBank App/tools/qbank_sweep.py" --plan` - sweep 4 is `IBONG TIRIRIT (MDSP 3).pdf` (275 unchecked).
The PDF tooling built here should carry straight over to the other IBONG decks.
