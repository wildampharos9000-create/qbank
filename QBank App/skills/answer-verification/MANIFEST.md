# Answer-Verification MANIFEST — follow this literally, every run

A numbered checklist. Do the steps in order. Do not skip. Each step says exactly
what to run and what "done" looks like. If a step's exit condition is not met, you
are not finished with that step.

## 0. Set up
- [ ] Confirm the workbook folder path (the 3 .xlsx files).
- [ ] Back up the workbooks to `backups/<timestamp>/` (copy, do not move).

## 1. Audit
- [ ] Run: `python3 scripts/qbank_audit.py "<folder>" --out audit`
- [ ] Open `audit/audit-report.md`. Note the counts.
- [ ] DONE when `audit/audit-findings.json` exists.

## 2. Work the findings — one defect class at a time, not row-by-row browsing
Process every row that appears in `audit-findings.json`. For each finding code:

- [ ] `STEM_VALUE_ERR`, `STEM_TRUNC_HARD` → open the `Source` PDF page; restore the
      stem and cite the page, OR set Flag `CORRUPTED: <reason>`. NEVER verify.
- [ ] `STEM_TRUNC_SOFT` → restore the lost opening from source; cite it. If only
      cosmetic and answer already solved, keep answer + note "stem clipped".
- [ ] `MCQ_NO_KEY` → solve it (fill Answer + Answer text) with `SOLVED -> X - reason`,
      or mark `UNCERTAIN`/`error`. It must not stay verified-with-no-answer.
- [ ] `DUP_CONFLICT` → open both twins; resolve by recomputation/source; set the
      SAME correct key on both; cross-reference the item numbers in both flags.
- [ ] `OPTION_BLEED`, `FEW_OPTIONS` → re-extract options from source (hand to the
      question-extraction skill if needed).
- [ ] `TOPIC_LEAK`, `TOPIC_MISSING`, `TOPIC_PENDING` → hand to the **topic-tagging**
      skill. Do not hand-guess topics here.
- [ ] `EMPTY_STAMP`, `NO_FLAG` → these have no receipt; verify from scratch per the
      Iron Rule, or run the honest re-flag (`qbank_reflag.py`) to downgrade to
      `NEEDS REVIEW` in bulk.

## 3. Verify keys (the rows that survived the stem gate)
- [ ] Recompute every computational item from the stem; write the arithmetic in the
      Flag receipt.
- [ ] Corroborate theory items with 2–3 sources before changing any key.
- [ ] Update Answer AND Answer text for every correction/solve.
- [ ] Add worked solutions to the append-only solutions PDF.

## 4. My Notes
- [ ] Resolve every non-empty `MY NOTES`; write `[USER REVIEW] <outcome>` to Flag;
      clear the note with `ws.cell(r,c).value = None`.

## 5. Lint to close — MANDATORY
- [ ] Run: `python3 scripts/qbank_lint.py "<folder>"`
- [ ] It MUST print `HARD violations ... 0` and exit 0.
- [ ] If it exits 1, fix every listed row and run again. Warnings (mid-sentence
      stems) are tracked debt and may remain, but note the count.

## 6. Report
- [ ] Per-sheet status table (Total / verified / needs review / uncertain /
      corrupted / dupe). State the remaining debt in plain language — do not hide it
      behind a green number.

RULE OF THUMB: if you ever type `FACT-CHECKED:` and the next character is the end of
the cell, you have made the original mistake. Write the receipt or don't claim it.
