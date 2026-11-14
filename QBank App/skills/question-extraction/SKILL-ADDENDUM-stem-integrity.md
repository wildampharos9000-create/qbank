# Question-Extraction hardening — STEM INTEGRITY

Add-on to the existing question-extraction skill. The single most damaging extraction
defect is a **truncated stem**: the question loses its opening and becomes unreadable
("sewage is known as:") yet still carries options and a key, so it looks complete and
later gets rubber-stamped "verified". Prevent it at the source.

## Rules

1. **A stem must be a complete question.** Before writing a row, check the stem:
   - It must not start mid-sentence. A stem whose first non-space character is a
     lowercase letter has almost certainly lost its opening — recover it from the
     source before saving. (Numeral-led "10 to the..." and fill-in "_____ is..." are
     fine; a lowercase word-start is not.)
   - It must not be a bare fragment ("R-22 is", "Dressing", "10°"), contain a
     spreadsheet error (`#VALUE!`), or be under ~6 real characters.
   - Options must not have bled into the stem, and the stem must not have bled into an
     option cell (watch for `Answer:` or a following question inside option D).

2. **Two-column / interleaved layouts (IBONG-style).** `pdftotext -layout` + a column
   split (auto-detect the gap column) is reliable; plain `pdftotext` is not. Answer
   lines attach to the item ABOVE them. Rasterize (`pdftoppm`) and read the image when
   the split is ambiguous or equations are image objects.

3. **Self-check with the audit before handing off.** After extraction, run
   `qbank_audit.py` (shared with answer-verification) and resolve every
   `STEM_TRUNC_HARD`, `STEM_TRUNC_SOFT`, `STEM_VALUE_ERR`, `OPTION_BLEED`,
   `FEW_OPTIONS` finding — from the source — before the sheet goes to verification. A
   stem you cannot complete from the source is marked `CORRUPTED:`, never shipped as a
   normal row.

4. **Preserve traceability.** Keep `Source` + `Orig Q#` on every row so a stem lost in
   extraction can be recovered later against the original page.

## Worked example
`#721` was extracted as "sewage is known as:" (options Lime / Copper sulfate /
Sulfuric acid / Methylene blue). The audit flagged it `STEM_TRUNC_SOFT`. The source
(`IBONG TIRIRIT (PIPE 2).pdf` p39) gave the real stem: "The chemical most commonly
used to speed sedimentation of sewage is known as:" — key Lime confirmed. The fix was
in the extraction, not the answer.
