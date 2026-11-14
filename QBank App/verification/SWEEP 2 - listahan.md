# Sweep 2 closed - listahan.xlsx

All 2,321 rows from this document are CONFIRMED.

| | rows |
|---|---|
| matched the printed key outright | 2,250 |
| letters agreed, mismatch was formatting or a fault in my own checker | 10 |
| bank disagreed with the document and the bank was right | 61 |
| **total** | **2,321** |

## Same finding as sweep 1

61 of this document's printed keys are wrong, about 2.6%, and again not one
disagreement went the document's way. Two reviewer sources now show the same pattern:
the earlier undocumented verification was doing real work, it just left no trace.

Clear cases of the document being wrong:

- *"The ratio of the gas constant to Avogadro's number is:"* keyed **Maxwell's constant**. It is the Boltzmann constant, by definition.
- *"Total entropy approaches zero as absolute temperature approaches zero"* keyed **second law**. That is the third law.
- *"Which of the following gives polytropic n?"* keyed log(P1/P2)/log(V1/V2), the negative of the right expression.
- *"Valves and piping in an ammonia system are made of:"* keyed **brass**. Ammonia attacks copper alloys; the answer is iron.
- *"A type of refrigerant that will not damage the ozone layer"* keyed **HCFCs**, which do deplete ozone.

## Two faults found in my own tooling

Both are fixed, and both are worth recording because they would have gone on producing
quiet errors:

1. **A numeric-zero fault.** The comparison used `str(value or "")`, which turns a numeric
   `0` into an empty string. Any answer whose value is zero would have been reported as a
   conflict forever. Four rows here were affected.
2. **A mis-keyed verdict.** My first pass matched verdicts to rows by `Orig Q#`, which is
   offset from the bank's own `No.`. Three rows received a correct status with **another
   question's reasoning** attached. Caught on review and repaired; verdicts are now keyed
   on `CardID`. This is precisely the defect the whole reset exists to prevent, and it was
   mine.

## Verification

Ten auto-confirmed rows drawn at random were re-checked against the document by hand:
stem, key letter and option text all agreed on ten of ten.

## Next

`python3 "QBank App/tools/qbank_sweep.py" --plan` - sweep 3 is `IBONG TIRIRIT (PIPE 8).pdf` (433 unchecked).
