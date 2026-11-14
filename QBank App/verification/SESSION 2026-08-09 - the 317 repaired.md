# Session record — 9 August 2026

## What this session did

Worked the whole re-extraction queue: all 317 cards that were sitting at UNKNOWN. **17 remain.**

| | | Before | After |
|---|---|---|---|
| CONFIRMED | fact-checked true | 7,936 | **7,938** |
| UNCHECKED | faithful to the source; source is the authority | 289 | **608** |
| UNKNOWN | not dealt | 317 | **17** |

230 cards now carry a warning flag in the workbook and a plain-language note that the app prints
under the answer.

---

## The tool that made this possible

The 7 August failure — 47 stems restored from two-column PDFs, all 47 reverted because the
neighbouring column had spliced into them — was never a limit of the source. It was a limit of how
the source was being read.

`_work/coltext.py` finds the vertical gutter from the distribution of word left-edges, crops the
page into two halves, and extracts each half on its own. Reading order is then guaranteed by
construction rather than hoped for. `find_gutter` returns `None` when no clean gutter exists, so a
single-column page identifies itself instead of being assumed.

Three more layout traps had to be handled before the output was trustworthy:

- **Item boundaries differ by document.** Bulleted (U+F0B7), keyed (each item closes with
  `Answer: X`), or numbered. Trying them in the wrong order glues five questions into one. A
  densely numbered page must be split on numbers even when it also has answer lines, because
  several items there share a single key.
- **The page footer sits at the foot of the LEFT column.** An item running over the page break
  therefore ends with `9|P age` mid-column, not at the end of the page. Merging on the footer
  itself — rather than on a guess about the wording — makes the rejoin exact.
- **Column-break fragments.** Options at the foot of the left column with the answer at the head of
  the right arrive as two pieces. A piece opening with an option letter or an `Ans.` line is not a
  stem, so it belongs to the item before it.

The gate that decides whether a restoration is written at all rejects a proposal unless the stored
stem's opening still matches it, no answer or solution text leaked in, no second question number
appears inside it, and the growth is believable. 13 of 98 were rejected by the gate; five more were
rejected by eye after reading them.

**Where the text layer could not carry the item at all, the page was rasterised and read as a
picture.** That recovered three cards the text extraction had no chance at — two matrices printed
as graphics and one problem whose numbers live in an image.

---

## What the re-extraction actually found

**The headline: most of these were never extraction failures.**

Of the 98 cards whose stem was thought damaged, **66 turned out to have the stem exactly as the
source prints it — character for character.** Nothing was lost when the bank was built. What is
missing from the question is missing from the reviewer.

Of the 45 cards whose options were thought lost, **25 come from `IBONG TIRIRIT (PIPE 8).pdf`, which
is a direct-answer reviewer with no lettered options anywhere in the document.** Those cells are
empty because there is nothing to put in them.

That is worth stating plainly: the bank was in better shape than the audit thought. The audit was
measuring the reviewers' defects and attributing them to the extraction.

**What was genuinely recovered**

- Degree symbols lost from answers: `30C to 110C` → **3⁰C to 11⁰C**; `Above -20C` → **Above -2⁰C**.
- Three items that run over a page break, whose continuation had been stored as the answer — the
  rotary drier, the boiling water reactor, the dynamometer — are whole again.
- Two Bluebook combustion problems had lost the entire ultimate analysis (C, H, O, N, S, ash). Both
  restored, so both are solvable again.
- Eight cards on pages 25 and 30 of MDSP 7, where the reviewer labels its options **E, F, G, H**
  while still keying them "Ans. A". The same questions printed earlier in the document with A–D
  labels confirm the mapping is positional, so restoring the text into A–D is faithful.
- One card where the bank had simply stored the wrong letter: MDSP 845, where the source marks
  option **c** with its key asterisk and the bank held A. Corrected to the source.
- Two matrices and one crank problem read out of page images.

**Two errors of my own, found by recomputation**

- MDSP 356: the key answer is **318.3 mm**, not 31.83. The source lost a decimal place and its own
  printed working shows the same digits.
- MDSP 987: the bolt force is **867 N**, not 8,670. Strain of 0.004 mm in 100 mm is 4 × 10⁻⁵; times
  69 GPa times 314 mm² gives 867 N.

---

## How the buckets were settled

**A — 98 stems.** 66 matched the source exactly and are flagged *the defect is the source's*.
14 were restored verbatim. 18 are held.

**B1 — 45 option sets.** 25 are direct-answer items where empty cells are correct. 16 had real
options recovered. 2 have nothing at source. 2 have blank option lines printed in the source
itself.

**B2 — 6 duplicates.** All six confirmed identical **in the source**, so all six are left exactly as
printed, per instruction. The rescan turned up two extra defects worth knowing: on cards 2337 and
2688 the bank's stored key differed from the source's own key.

**B3 and D — 126 cards.** Flag and note, key left exactly as the source has it, status moved to
UNCHECKED so the app deals them again and the warning is seen. Leaving them at UNKNOWN would have
hidden the card and the warning with it.

**C — 3 keyless cards.** Two answered and confirmed. The third — spark plug voltage — has no
correct option: a plug needs 5,000–25,000 V and the four printed options are mains voltages.

**E — 39 cards.** Same treatment as D, because they are the same thing. See below.

---

## What bucket E meant

On 1 August a sweep found cards sitting at UNCHECKED — which meant the app was still dealing them —
while carrying positive evidence that the printed key was wrong. UNCHECKED means *faithful to the
source, source is the authority*; it does not mean *known to be wrong*. Dealing a card in that
state teaches the wrong answer with no warning attached.

They were moved to UNKNOWN as a stop-gap, because UNKNOWN is not dealt. That worked, but it threw
away the card along with the error.

They are now handled the way you asked for D: key kept as the source has it, warning flag set, note
stating the correct answer, status back to UNCHECKED so the app deals them. The card comes back and
the warning comes with it.

---

## The 17 still open

| Reason | Cards |
|---|---|
| Stem not recoverable — source itself is truncated and imaging did not help | 13 |
| Matched item is a different problem, so nothing was written | 2 |
| Figure or options never existed in the source row | 2 |

Every one of them carries a written note saying what was tried and why it failed.

---

## Verification run at the close

- Lint: **0 hard violations**, PASS.
- `build-data.js`: 8,563 questions, 41 primers.
- All three `bank.json` copies share one hash.
- Every one of the 230 warned cards has a note attached (checked, not assumed).
