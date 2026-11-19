# Unextractable Items Reference
_Rewritten 2026-07-03 after the full flag recheck._

The original version of this file listed 265 items as unextractable. A row-by-row recheck
against the source files showed that the overwhelming majority were extraction misses, not
unextractable content (stems and options present as plain text, options lettered E-H/I-L,
side-by-side option layouts, options split across columns/pages, or option letters typo-ed
in the source). All of those have been re-extracted and fixed in the banks — see
QUESTION BANK REPORT.md for the recheck summary.

What remains genuinely unextractable or defective at the source:

## MD Question Bank

- **MDSP IBONG No.519** (IBONG TIRIRIT (MDSP 3).pdf p30, orig #294) — the item number is
  printed with NO question after it. Blank in the source itself. Flag: `error`.
- **MDSP IBONG No.657** (MDSP 5 p6, orig #84) — source prints empty option lines
  ("A. / B. / C. Grit / D."). Only the keyed option C ("Grit") has text. Distractors unrecoverable.
- **MDSP IBONG No.769** (MDSP 6 p10, orig #187) — option B is printed empty in the source
  ("b." with nothing). Key D (all of the above, starred in source) intact.
- **MDSP IBONG No.1174** (MDSP 7 p30, orig #398) — source prints only three options (A-C).
  Key C intact.
- **MDSP IBONG No.1433** (recovered micrometer item, MDSP 4 p4-5) — source option values
  appear typo-ed (.25/.205/.0205/.2005 vs the physically standard 0.025 in). Source key C kept.
- **MDSP Practice No.1, No.16, No.19** (MDSP Practice Problems .doc files) — options are
  Word equation objects that do not survive text extraction. Items were solved instead;
  keys and computed answers are recorded in the row and in ME_Board_Computational_Solutions.pdf.

## PIPE Question Bank

- **PIPE Bank No.2623** (Elements.xlsx row1153) — option cells are truncated mid-sentence in
  the source xlsx and option B is blank. Keyed answer D intact. Flag: `corrupted`.
- **PIPE Bank No.3285** (353 t 684.pptx slide156) — the slide has four option boxes all
  labeled "A" containing only two distinct values. Options rebuilt with the two values;
  answered (c = 2.9979 x 10^10 cm/s).
- **PIPE Bank No.1061 / No.1078 (MD bank)** — milling-cutter/arbor-diameter item: options
  restored from the slides, but no key exists in either source deck; pre-existing key D
  could not be verified. Flag: `uncertain`.
- **IBONG PIPE No.352** (IBONG TIRIRIT (PIPE 1).pdf p49, orig #354) — the source literally
  prints "(No given choices)" and supplies only the answer (59.5 kg air/kg fuel). No options exist.
- **Bluebook sheet (90 rows)** — no answer-key lines, but a worked solution IS printed after
  every problem in the PDF as formula images that are not machine-readable. Answers are
  recoverable by reading the pages; four were solved during this pass (see solutions PDF).

## MATH Question Bank

- None. All 33 previously-listed items were recovered (formula stems/options transcribed
  from page images; keys taken from the bold/highlighted markings and inline solutions).
