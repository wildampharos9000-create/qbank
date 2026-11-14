# Project profile — ME board-exam question bank

Concrete specifics for the mechanical-engineering board bank this skill was built on.
On an unrelated bank, ignore this and use the generic method.

## Workbooks & domains
`MATH Question Bank.xlsx`; `MD Question Bank.xlsx` (machine design); `PIPE Question
Bank.xlsx` (thermodynamics / power plant / refrigeration). 15-column schema (Topic +
Subtopic are the last two). Phone target: OPPO Reno 13F 4G. The app that consumes
this bank is `ME FILES V2/QBank App` (see its README).

## 2026-07-17 audit state (read this before trusting flags)
The prior "100% fact-checked" claim was unreliable: ~3,228 rows carried a bare
`FACT-CHECKED:` with no receipt. After the honest re-flag: ~4,691 genuinely verified
(documented), ~3,362 `NEEDS REVIEW`, ~414 uncertain, ~54 corrupted, ~992 topics
quarantined to `Unclassified (pending re-tag)`. The lint passes (0 hard violations);
160 verified rows still have mid-sentence stems (tracked warning). MATH keys are
genuinely documented (worked arithmetic) but MATH TOPICS were 72% scrambled — MATH
needs a full topic rebuild via the topic-tagging skill.

## Token vocabulary this project uses
`FACT-CHECKED: <receipt>`, `FACT-CHECK: key changed X->Y - <reason>`,
`FACT-CHECK uncertain: <reason>`, `FACT-CHECK: SOLVED -> X - <reason>`,
`CORRUPTED: <reason>`, `NEEDS REVIEW: <reason>`. Plain ASCII (`->`) only.
Resume rule: verify any row whose Flag lacks a real receipt (a bare token is NOT a
receipt).

## Recompute reference (ME)
Shaft power `P = D^3 N / 80` (main) / `53.5` (line) / `38` (short countershaft);
thick-wall Lamé when p/σ high; precision-gear dynamic load `Ft (78 + sqrt v)/78`;
boiler hp = 35,322 kJ/hr (34.5 lb/hr from-and-at 212 °F); 1 TR = 3.517 kW = 12,000
Btu/hr; hp/TR = 4.715/COP; EER = 3.412·COP; hydro `P = 9.81 Q H η`; hydraulic-turbine
specific speed keys to ENGLISH units `Ns = N sqrt(hp) / H[ft]^1.25` (redo in English
if SI misses every option).

## Proven wrong-key patterns (check first, still verify each)
- IBONG computational items ~#300–395: stored key almost always points at option D, a
  digit-scramble of the correct value (correct usually A/B/C). ALWAYS recompute.
- Digit-scramble keys (HHV 43,852 keyed as 48,352); Cengel-derived twins keyed one
  option off.
- Psychrometric definition trios (dry-bulb=sensible, wet-bulb=total heat,
  dew-point=latent) often mis-keyed.
- Steam-trap / refrigerant-control definition swaps; PMM2 vs PMM3; utility turbines
  run 3000/3600 rpm; kW-vs-hp / psia-vs-psig unit twins; Excel datetime-mangled ratios
  (`40:1` stored as a date).
- Twins repeat across sheets with conflicting keys (resolved pairs cross-ref'd, e.g.
  #170/#22, #279/#303, #760/#2782, #800/#203, #833/#512). Correct one → grep the
  workbook for its twins.

## Source quirks
- IBONG TIRIRIT PDFs are two-column interleaved: `pdftotext -layout` + column split;
  answer lines attach to the item ABOVE. Rasterize (`pdftoppm`) when ambiguous.
- "PIPE 8"/IBONG items lose the BEGINNING of the stem (mid-sentence starts) —
  back-solve the keyed answer's arithmetic to recover the lost datum, or restore from
  source (this is exactly the STEM_TRUNC_SOFT class).
- Bluebook-family sources print worked solutions as Word/image objects (invisible to
  pdftotext) — rasterize the mapped page and read the boxed answer; printed answer is
  the key even when the method is loose.
- Known-corrupted rows: MD #263 ('m s'), #276 ('x psi'), MDSL #45/#47 (#VALUE! stems).
- Companion files to keep current: `QUESTION BANK REPORT.md`, `ANSWER CONFLICTS.md`,
  `UNEXTRACTABLE ITEMS.md`, `PIPE BANK FACT-CHECK REPORT.md`, and the append-only
  `ME_Board_Computational_Solutions.pdf`.
