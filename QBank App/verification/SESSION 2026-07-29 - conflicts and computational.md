# Verification Session 2026-07-29 — cross-source conflicts + computational layer

Counts: **444 → 1,103 CONFIRMED** / 6,070 → 5,450 UNCHECKED / 2,049 → 2,010 UNKNOWN (8,563 total).
(Session ran in three parts: conflicts + MATH/Ref Prob/Bluebook, then MDSP IBONG, then
More Practice Solving + stragglers. **The computational layer is closed** — every
problem-solving row in the bank is now either fact-verified by recomputation or carries a
written reason it cannot be: 4 source-only (Bluebook 75, Ref Prob 99–101), the rest of the
open ones defective-as-printed with the defect named.)
Every new CONFIRMED carries an evidence grade and a written basis; worked math is in
`solutions/SOLUTIONS 2026-07-29.md`. Backup taken before writing:
`backups/master-pre-conflict-fix-20260729/`.

## 1. Cross-source conflict batch — all 60 groups closed

The 60 stem-groups where independent sources disagreed (from the cross-source screen) are
now all resolved except two left honestly open:

- **Decided with citations/recomputation** — 109 rows confirmed across the groups.
  Highlights: PSME pipe-sleeve rule settled at **3× anchor bolt** (pinoybix PSME Code Pt 3
  Q115) against IBONG PIPE 7's printed key; turbine head up to 300 m = **Francis** (Deriaz
  is 20–100 m); Rankine condenser-pressure item settled by actual steam-table computation
  (q_out 2013→1952 kJ/kg); ammonia litmus items settled on chemistry (ammonia is alkaline
  → blue); lowest-water-level 1/3 rule cited to PSME Code Pt 3 Q133.
- **17 wrong printed keys corrected** (each Basis names the superseded key and the evidence),
  plus 2 open-card answer corrections (clinker, open system) where the source paired the
  stem with a factually wrong answer.
- **11 rows marked UNKNOWN as defective-as-printed** (correct option not printed, options
  garbled, or stem/option mismatch) — fact carried by their confirmed twins.
- **2 left open, no authority found**: No.6 fuel-oil strainer cleaning interval (24 h printed
  vs an uncited prior guess of 8 h) and the ammonia crossover-connection use (sources split
  1–1). Searched; nothing independent found. Not guessed.

## 2. Computational recomputation

- **MATH: 76 of 78 confirmed** by recomputation (all arithmetic re-verified by script,
  tolerance 1%). 2 defective: MATH 30/31 lost their matrix operand in extraction.
- **Ref Prob: 12 confirmed** (Carnot set, expander turbine, ME-board items with in-stem data).
  124 left open: source prints garbled "a20 gpm" (=120); key is right for 120 — stem repair
  is John's call. 125 left open: printed key fails recomputation by >10× and **no option is
  correct**. 99–101 stay source-only (need full refrigerant-table interpolation).
- **Bluebook: 86 of 94 confirmed**, including the polytropic-work item 16 (62.6 kW) and the
  unit-discrimination items 52/80-style. Found and fixed **1 wrong key** (47: printed key
  neglects the SG its own stem supplies; re-keyed B→A with recomputation). 7 left open:
  8/62 (coal analysis lost from stem), 56 (k-values lost; key sound), 60 (stem prints
  k=0.133 for white pine, true 0.113 — key follows the true value), 67 (keyed answer
  physically impossible: gross < net head), 71 and 80 (keys not reproducible from the stem).
  75 left source-only (height-interpretation dependent).

## 2b. MDSP IBONG computational batch — 185 of 188 settled

All 188 UNCHECKED problem-solving rows in `MD|MDSP IBONG` worked: **185 confirmed** by
recomputation (machine-design formula set: shafts, keys, couplings, springs, belts, bands,
clutches, worms, bevels, bearings, screws, flywheels), **1 wrong key corrected** (card 346:
flange-coupling bolt circle recomputes to 227.4 mm = option A, corroborated by identical
twin card 320; printed key D superseded), **3 left open** (311 beam length lost, 343 stem
breaks off mid-sentence, 1130 options lost + underdetermined). Recorded source quirks:
card 5 keys deg-per-inch against a per-foot stem (per-foot twin is card 258); card 255's
"3 in" width must be 3 ft; card 277's ID is cm not mm; card 308's FS clause is inert.
Chain-drive cards 1064/1065/1127/1129 had lost their options — answers recovered from the
standard and recomputation, loss noted. Details in Part V of the solutions file.

## 2c. More Practice Solving — all 186 confirmed

Open cards; every previously transcribed answer survived independent recomputation
(thermo fundamentals: gas laws, work forms, first-law balances, entropy, steam tables,
mixtures, calorimetry, availability). Two stem quirks noted, none fatal (garbled "work
posses" card answers the flow work; a p-V diagram card whose figure was never extracted
but whose answer is definitional). Stragglers MDSP Practice 1/16/19 and IBONG PIPE 541/591
also closed. Part VI of the solutions file.

## 2d. Theory layer, part 1 (evening) — 541 more confirmed

- **Twin-inheritance pass (205 rows):** UNCHECKED rows whose stem and answer match an
  already fact-verified row inherit its verification, with the twin's CardID cited and a
  key-coherence guard (letter must point at the matching option). Zero guard failures.
- **MATH theory (210):** 209 confirmed — each read and judged individually; recomputations
  for the numeric ones (nonagon from n(n−3)/2 = 27, ladder, clock-style problems, double
  integral = 40, etc.). 1 defective: card 235's stem drops a minus sign (roots 1/3 and 3/2
  give 6x²−11x+3, not offered; keyed C is right for −3/2). Weaker-grade honesty notes on
  256 (all four printed limit statements are true; key rests on textbook enumeration),
  259, 264.
- **Ref Prob theory + board problems (135):** 127 confirmed (definitional refrigeration
  glossary + ME-board items recomputed: Carnot set, COP chains, ice/meat cooling loads).
  Notable: cards 159/160/161 are orphaned sub-answers that all match card 130's system
  solved with SHORT tons (9072 kg) — internally consistent chain (0.0562 kg/s, 77.0 kW,
  16.8 kW) — while 130's own printed 17.94 kW matches neither reading → 130 left open.
  122 left open: source misprints hg(5 °C) as 253.6 for 353.6 (R-12 table proves it; with
  353.6 the printed 11.46 gpm recomputes exactly). 155 underdetermined as printed.
  99–101, 128, 136 stay source-only with notes.

Counts after part 4: **1,644 CONFIRMED / 4,905 UNCHECKED / 2,014 UNKNOWN.**

## 2e. Theory layer, part 2 — small pools cleared (MDSL, ALCO, MDSP Practice, Pinoybix)

181 more confirmed; the five whole sheets ALCO / MDSL / MDSP Practice / Pinoybix / Bluebook
are now finished except intentional leftovers. MDSL problems recomputed (shafts through
wire rope, plus the Hamrock glossary block); ALCO recomputed end-to-end including the
dual cycle (η = 0.687), the boiler-fuel item everyone trips on (asks per DAY: 24/5 × the
5-hour steam mass → exactly 224.16 short tons), and the hydro set (specific-speed items use
the metric→English ÷3.813 convention consistently). New defects found and left open with
receipts: MDSL 10 (all four options are digit-scrambles of the true 227.4 mm — twins
prove it), MDSL 20/32/33 (keys not reproducible; band-brake pair off by 5×), ALCO 2
(stem lost the Cengel piston data m = 4 kg / A = 35 cm², which reproduce the key exactly).
ALCO 46 left source-only (mid-sentence stem).

Counts after part 5: **1,825 CONFIRMED / 4,719 UNCHECKED / 2,019 UNKNOWN.**

## 2f. Theory layer, part 3 — MD Elements & MCQ pool (946 rows)

All 946 read and judged individually: **875 confirmed** (springs/flywheels/belts/chains
handbook block, the machine-shop and ITI glossary blocks, materials & metallurgy,
electrical basics), 65 left source-only where no independent ground existed (obscure
handbook footnotes, "A and C"-style keys whose options aren't recoverable, warehouse
color codes), **7 defective-open** with named defects, and **2 wrong keys corrected
against their own printed options** (109: the bed-bridging carriage part is the SADDLE,
not the compound rest; 250: the non-member of a combination set is the DIAL GAGE — the
scale is its backbone). Notable defects: 214 (dilatometer's measurand not among options),
252/257 (option sets belong to different stems), 467 (form-relieved cutters are face-
ground; correct answer unprinted), 640 (two options are synonyms of the right answer;
key names a third). Also corrected an earlier slip of mine: MDSP IBONG 1064 now inherits
21 teeth (high-speed sprocket minimum) from this pool's keyed twin card 91 — the 25 I
wrote earlier came from a different reference lineage; the bank's own twin governs.

Counts after part 6: **2,700 CONFIRMED / 3,837 UNCHECKED / 2,026 UNKNOWN.**

## 2g. Theory layer, part 4 — MDSP IBONG pool (821 rows)

All 821 read and judged: **794 confirmed** (Hamrock/Faires design glossary, tolerances/
fits, bearings/lubrication, gears/springs/screws, materials, machine-shop/hand-tools,
kinematics; plus ~70 embedded board problems all recomputed — steering gear, flywheel
clutch engagement, hollow-shaft equivalence pairs, key stresses: card 1155's 997 psi is
the key shear and 882's 2990 psi the reviewer's shaft chain, both now traceable).
**4 defective/wrong keys left open**: 891 (Vickers apex is 136°, keyed 40°), 991
(described ratio is reduction of area, keyed % elongation), 936 (spherical-bearing
misalignment appears to drop a digit vs Shigley's 0.087 rad), 1037 (stem prints 2200
ft-lb where the keyed 334 lb requires the twins' 2250). **1 re-key**: 793 (headstock,
per its own options and verified twin). 23 rows left source-only (A-or-C keys, conflicting
speed conventions between reviewer lineages, mid-sentence stems).

Counts after part 7: **3,494 CONFIRMED / 3,039 UNCHECKED / 2,030 UNKNOWN.**
Remaining theory: IBONG PIPE (~611) and PIPE Bank (~2,300), then the UNKNOWN pool.

## 3. Tooling / hygiene

- All verdicts keyed by **CardID** (the Orig Q# trap from the repair memory avoided).
- One application slip caught by the post-commit spot check and fixed: Bluebook 47's basis
  failed to write on the first pass (malformed tuple in the apply script).
- Lint: **0 hard violations**, 436 warnings (280 topic-leak + 153 mid-sentence stems, the
  known debt, + 3 benign twin-variant warnings on unit/phrasing twins).
- build-data + test-logic + test-ui all green; `web/data` and Android assets synced.
- HOW VERIFICATION WORKS.md counts line updated.

## 4. What remains (next sessions, in value order)

1. **MDSP IBONG computational (188)** and **More Practice Solving (186)** — same recompute
   method; MDSP 1 PDF prints worked solutions (check before hand-solving, per the daily-runs
   memory).
2. **Theory UNCHECKED (~5,400)** — the definitional subset can be batch-confirmed the way
   the conflict groups were; the rest stay honestly source-only.
3. **UNKNOWN pool (2,007)** — mostly the 2026-07-17 "prior verification unreliable" legacy;
   drainable by the same source-sweep + twin-lookup method.
4. Stem repairs awaiting John's call: Ref Prob 124 ("a20"→120 gpm), Bluebook 60
   (k 0.133→0.113), Bluebook 8/56/62 (re-extract lost data blocks from source).
