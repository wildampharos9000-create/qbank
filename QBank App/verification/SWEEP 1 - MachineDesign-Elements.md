# Sweep 1 closed - MachineDesign-Elements (2).xlsx

All 1144 rows from this document are CONFIRMED. Every one carries the sheet and
row it was checked against, or the reasoning that settled it, in the `Basis` column.

## How it broke down

| | rows |
|---|---|
| matched the document's printed key outright | 1,088 |
| letters agreed, earlier mismatch was Excel mangling in the source | 7 |
| bank disagreed with the document and the bank was right | 49 |
| **total** | **1144** |

## The document is not a reliable answer key

49 of its printed keys are wrong, about 4%. Not one of the disagreements went
the document's way. Whoever built the bank had already corrected these and never recorded
why, which is exactly why the old flags could not be trusted: real work and rubber stamps
looked identical on screen.

Worked examples of the document being wrong:

- *"The tool bit consists of face, nose, shank and ______"* keyed **Nose**, which the stem already names.
- *"A 20 deg straight-tooth bevel pinion, 14 teeth, drives a 42-tooth gear... find the pitch angle"* keyed **14.5 deg**, which is the pressure angle. atan(14/42) = 18.43 deg.
- *"...consumes 2 Hp in friction... determine viscosity"* keyed **1.641e-5**. Petroff gives 1.6424e-6, out by a decade.
- *"Which gives greater hardness and fine grain structure?"* and its neighbour on wear resistance: the document has vanadium and chromium swapped between the two.

## Evidence behind the 47 reversals

| grade | rows | what it means |
|---|---|---|
| standard definition | 37 | settled by the textbook definition of the term |
| shop-practice consensus (weaker) | 4 | conventional practice, no single citable page; the softest grade here |
| recomputed | 3 | worked through arithmetically; the working is in `Basis` |
| web-cited | 2 | an external source is named in `Basis` |
| stem-contradiction | 2 | the stem itself rules the document key out |
| indirect support (weaker) | 1 | supported by related reference material, nothing directly on point |

The five rows graded *weaker* are the ones to revisit first if any ever feels wrong in
study: MD Elements items 56, 259, 275, 322 and 839.

## Next

`python3 "QBank App/tools/qbank_sweep.py" --plan` - sweep 2 is `listahan.xlsx` (608 unchecked).
