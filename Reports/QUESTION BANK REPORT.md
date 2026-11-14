# Question Bank Extraction Report
_Generated 2026-07-03; **flag recheck completed 2026-07-03 — see "Flag recheck" section at the end.**_

## Workbooks created

- `MATH Question Bank.xlsx`
- `MD Question Bank.xlsx`
- `PIPE Question Bank.xlsx`

Row schema: No. | Question | A | B | C | D | Answer | Answer text | Type | Flag | MY NOTES | Source | Orig Q#

## MATH

```
MATH: 300 rows | 283 keyed | 341 exact dupes ditched | 40 flagged
```

## MD

```
MD Elements & MCQ: 1084 rows | 1049 keyed | 1880 exact dupes ditched | 40 flagged
MDSL Problems: 100 rows | 100 keyed | 0 exact dupes ditched | 0 flagged
MDSP IBONG: 1429 rows | 1396 keyed | 826 exact dupes ditched | 75 flagged
MDSP Practice: 26 rows | 26 keyed | 161 exact dupes ditched | 5 flagged
```

## PIPE

```
PIPE Bank 1-2399: 3440 rows | 3222 keyed | 4277 exact dupes ditched | 274 flagged
IBONG PIPE: 1412 rows | 1368 keyed | 466 exact dupes ditched | 149 flagged
Bluebook: 95 rows | 0 keyed | 401 exact dupes ditched | 95 flagged
Pinoybix REFRI: 30 rows | 30 keyed | 359 exact dupes ditched | 9 flagged
ALCO Problem Sets: 279 rows | 278 keyed | 9 exact dupes ditched | 10 flagged
Ref Prob: 167 rows | 31 keyed | 8 exact dupes ditched | 136 flagged
More Practice Solving: 198 rows | 0 keyed | 0 exact dupes ditched | 198 flagged
```

## Notes

- "exact dupes ditched" = identical questions (or near-identical typo variants with matching answers) collapsed to one row.
- Keyless rows are flagged `no key in source`; problem-solving rows carry Type = Problem solving with the worked answer in Answer text when the source gave one.
- See `ANSWER CONFLICTS.md` for duplicate questions whose sources disagree on the answer.
- See `UNEXTRACTABLE ITEMS.md` for items with equations/figures that could not be transcribed.

## File dispositions

- Extracted question files → `DONE/` (mirrors original folder structure).
- Lecture/reference files left in place: MD Reference Books & Reviewers; PIPE Lesson, PtPx (formula notes), ALCO Handouts & SOLUTIONS, REFRI Refrigeration System (videos & note images); _References/FORMULA.pdf; LOOKSFAM.
- `IBONG_TIRIRIT_MDSP_11.pdf` and `IBONG_TIRIRIT_MDSP_21.pdf` are exact duplicates of MDSP 1 and 2 (verified) — extracted once, files in DONE.
- PIPE PPTX Ch1-19: 14 files are slide-for-slide duplicates of IPE Reviewers files (verified by content hash); Ch2/3/4/9/10 were extracted directly. All in DONE.
- No files were wholly unextractable, so no UNEXTRACTABLES folder was needed; partial items are listed in UNEXTRACTABLE ITEMS.md instead.

## Flag recheck (2026-07-03)

Every flagged row in all three workbooks was rechecked against its source file after two
false flags were reported (ALCO Problem Sets No.3 "missing stem" and Pinoybix REFRI No.21
"missing options A/B"). The audit confirmed the extraction flags were largely wrong and
rebuilt the affected rows from the sources.

**What was found and fixed**

- ~250 rows flagged `extraction: no stem / missing options` were re-extracted. In almost all
  cases the content WAS in the source: options lettered E-H/I-L instead of A-D, two-column
  layouts read in the wrong order, options split across pages, side-by-side option pairs,
  "C.O.P."-style text misread as option letters, option letters typo-ed in the source
  (two c's, no b), stems in slide text boxes the extractor skipped, and formula options
  that needed page-image transcription (MATH matrix/limit/radian items).
- 6 questions that had been swallowed into neighboring rows' cells were recovered and added
  as new rows (IBONG PIPE No.1413-1414; MDSP IBONG No.1430-1433).
- ~30 answer keys were corrected where the recheck showed the extracted key was
  mis-attributed from an adjacent item (interleaved-column sources) or contradicted the key
  printed/bolded/starred in the source (e.g. MATH MARR item: A -> B per bold key; MDSP
  No.794 rotary attachment; MDSP No.623 half-round; MATH 1-mil items -> B).
- 12 spurious "dupe: conflicting answer" flags were cleared: both sources actually give the
  same answer text (letters differed only because option order differs between sources), or
  the "conflicting" key was a mis-attribution. Real conflicts remain flagged; two are marked
  REVIEW where the source contains a worked solution contradicting the kept key
  (MDSL No.44 bevel pinion) or an unverifiable kept key (PIPE Bank No.3101).
- "no key in source" claims were verified at the source level: More Practice Solving.xlsx
  (198 rows) is a questions-only file; Ref Prob .doc files contain no keys; PIPE Ch2.pptx and
  the terms decks carry no key markings; IBONG no-key items print "Ans." with no letter or
  "(No given answer)". Bluebook rows were re-worded: the PDF DOES print a worked solution
  after every problem (formula images) — 4 were solved this pass, 90 remain solvable by
  reading the pages.
- UNEXTRACTABLE ITEMS.md was rewritten: of 265 listed items, only ~12 are genuinely
  defective at the source (blank item, empty option lines, equation-object options, one
  corrupted xlsx row). Everything else was recovered.
- Worked solutions for items solved during the recheck are in
  `ME_Board_Computational_Solutions.pdf`.

**Flag distribution after recheck**

### MATH

| Sheet | Total | verified/blank | corrected | answered | solution in PDF | uncertain | corrupted | error | no key | dupe conflict |
|---|---|---|---|---|---|---|---|---|---|---|
| MATH | 300 | 261 | 34 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |

### MD

| Sheet | Total | verified/blank | corrected | answered | solution in PDF | uncertain | corrupted | error | no key | dupe conflict |
|---|---|---|---|---|---|---|---|---|---|---|
| MD Elements & MCQ | 1084 | 1046 | 7 | 0 | 0 | 0 | 0 | 0 | 27 | 4 |
| MDSL Problems | 100 | 99 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MDSP IBONG | 1433 | 1346 | 53 | 0 | 0 | 0 | 0 | 1 | 16 | 17 |
| MDSP Practice | 26 | 21 | 1 | 0 | 0 | 0 | 3 | 0 | 0 | 1 |

### PIPE

| Sheet | Total | verified/blank | corrected | answered | solution in PDF | uncertain | corrupted | error | no key | dupe conflict |
|---|---|---|---|---|---|---|---|---|---|---|
| PIPE Bank 1-2399 | 3440 | 3168 | 44 | 2 | 0 | 1 | 2 | 0 | 184 | 39 |
| IBONG PIPE | 1414 | 1265 | 126 | 2 | 0 | 0 | 0 | 0 | 12 | 9 |
| Bluebook | 95 | 1 | 0 | 0 | 4 | 0 | 0 | 0 | 90 | 0 |
| Pinoybix REFRI | 30 | 21 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| ALCO Problem Sets | 279 | 269 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ref Prob | 167 | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 136 | 0 |
| More Practice Solving | 198 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 198 | 0 |
Flag legend: `corrected` = row was fixed and re-verified against the source (details in the
row's Flag cell); `answered` = answer filled with stated basis where the source had no key;
`uncertain` / `corrupted` / `error` = see the row's Flag cell; `REVIEW` markers inside dupe
flags = kept answer is questionable, worth a human look.

## Answer fact-verification (started 2026-07-03, in progress)

Every keyed answer is being verified for FACTUAL correctness (recomputation for numeric
items; standard references, board-exam materials and web sources for theory items), per-row
results appended to the Flag column:

- `FACT-CHECKED: ...` = verified (with basis: recomputed / standard fact / handbook value /
  N sources agree)
- `FACT-CHECK: key changed X->Y - <reason>` = the keyed answer was factually wrong and has
  been corrected (reason + sources named in the flag)
- `FACT-CHECK uncertain: ...` = item is defective/ambiguous in the source; key kept, review

**Progress so far**

- MATH (300/300 rows) - COMPLETE. 11 keys corrected (e.g. sum of roots -b/a; hyperbola foci
  2c=12.8 m; featherbedding; capital recovery; equipment bond; QII signs; Sta.Rosa-Lopez
  225 km; induction->deduction; leasing flexibility; the ARE unit), several keyless rows
  answered with worked basis, ~6 garbled stems restored.
- MD / MD Elements & MCQ (1084/1084 rows) - COMPLETE. ~30 keys corrected (cutting-edge
  nomenclature, shaper column/lathe tools, drawing-out vs upsetting, foundry terms: gate,
  sprue, permeability, draft, chaplets, vent wire; sine bar + slip gauges; softer material ->
  more top rake; spark-test colors; reamer size+roundness (settles both documented
  conflicts); cold chisel = high carbon steel; V vs Cr alloying effects (swapped keys);
  crevice corrosion; tungsten contacts; cesium photocathodes; kerosene = aluminum coolant,
  etc.). 17 keyless duplicates answered from their keyed twins; 9 shifted-extraction
  fragments flagged `error` (clean copies exist); 3 Excel-garbled ratio option sets restored
  (40:1 dividing head, 3:2 shaper, CI compressive strength).
- REMAINING (to resume): MD / MDSL Problems (100), MDSP IBONG (1433), MDSP Practice (26);
  PIPE Question Bank (all sheets, ~5,600 rows). Resume rule: any row whose Flag lacks a
  FACT-CHECK entry still needs verification.
