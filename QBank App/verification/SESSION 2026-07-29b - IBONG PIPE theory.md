# Session record — 2026-07-29 (part 2): the IBONG PIPE pool

Continues `SESSION 2026-07-29 - conflicts and computational.md`. That session closed the
computational layer and four theory pools and left two named next targets: **IBONG PIPE
(~611)** and **PIPE Bank (~2,300)**. This session took the first of them.

Counts: **3,494 → 4,068 CONFIRMED**, 3,039 → 2,435 UNCHECKED, 2,030 → 2,060 UNKNOWN.
Backup taken first: `QBank App/backups/master-pre-ibongpipe-20260729-150013/`.

## 1. What the pool actually was

The 611 rows were carried as theory, but 240 of them print A–D options and most of those
are board **problems** — thermodynamics, fluids, power plant, refrigeration, psychrometrics.
They had slipped past the earlier computational sweep because their `Type` column reads
`Direct answer` or is blank rather than `Problem solving`. So "the computational layer is
closed" was true of the rows *labelled* computational, not of every row that needs solving.
Worth remembering: **the Type column is not a reliable filter for what needs recomputation.**

Every one of the 611 was read and judged individually.

- **537 confirmed** — 117 by recomputation from the printed data, the rest by recomputation
  with a recovered stem value, by settled definition, or against a named standard (ASHRAE,
  ASME I, ASTM D388, Montreal Protocol, the steam tables).
- **44 left source-only** with the reason written into `Basis` — mostly stems truncated at
  the value the question turns on, plus a few where two answers are genuinely defensible.
- **30 moved to UNKNOWN** — defective as printed, or the printed key demonstrably wrong.
- **2 re-keyed** against the item's own printed options.
- A twin-inheritance rerun then picked up **37 further rows** elsewhere in the bank that
  share a stem and answer with something confirmed here.

## 2. The two re-keys

**Card 163** (closed pan, paddle wheel, C → A). The question asks for the *final energy of
the system*: E₂ = E₁ + Q_in − Q_out + W_in = 10 + 30 − 5 + 0.5 = **35.5 kJ**, which is
printed as option A. The keyed 25.5 kJ is 30 − 5 + 0.5, i.e. the net energy *transfer* with
the 10 kJ initial energy left out. Unambiguous.

**Card 522** (heating value at SG 0.997, A → D). Qh = 41,130 + 139.6·API with
API = 141.5/0.997 − 131.5 = 10.426 gives **42,585 kJ/kg**. Option D (42,579) is that number
to rounding; the keyed A (42,975) would require SG 0.978. All four options are digit
permutations of one another, which is exactly how the wrong one gets keyed.

## 3. Wrong keys found and left open (not re-keyed on one reading)

These went to UNKNOWN with the finding written out, so they are not dealt as fact:

| Card | Finding |
|---|---|
| 160 | Every printed option rests on A = 4πD² (diameter used as radius). A sphere's area is πD² = 0.00785 m², giving 8.20 W total. The option set is internally consistent with the wrong area: 23.56 W convection, 9.22 W radiation, 32.77 W total. |
| 492 | The keyed 31.97 kg/s is 15,000/471.4 — the **turbine** work, with the compressor work never subtracted. Net work is 299.5 kJ/kg, so 50.1 kg/s. A Brayton cycle between 293 K and 1273 K cannot deliver 469 kJ/kg net at any pressure ratio. |
| 911 | The definition given ("more than one useful form of energy from the same source") is **cogeneration**. Regeneration — the keyed answer — is internal heat recovery, which is what cards 927 and 1018 correctly describe. None of the four options is right. |
| 1177 | A two-thermometer wet-and-dry-bulb instrument is a **psychrometer**; the key says barometer. Card 1151 in this same sheet gives the sling psychrometer correctly. |
| 1094 | Converting radiant energy into stored thermal energy is **absorption**; the key says "radiation". Decisive because cards 1095 and 1097 are reflection and transmission — absorption is the missing third of the triad. |
| 1111, 1174 | Actual vapour pressure ÷ saturation pressure is **relative humidity**; both are keyed "humidity ratio". Card 1022 gives that exact definition with the right answer. |
| 1305 | Peak demand ÷ connected load is the **demand factor**, not the capacity factor. |
| 1040 | Bleeding water off to hold TDS down is **blowdown**; "drift" is the windage the stem names as the *other* mechanism. Looks like an answer mis-assigned across an item boundary. |
| 1372 | CO + ½O₂ → CO₂ gives 11/7 kg CO₂ per kg CO. The stored "77/7" is 11 kg — more than the total reactant mass. |
| 1374 | Carbon per kg of flue gas is (3/11)CO₂ + (3/7)CO. The stored answer prints 11/3 for the first term; the second is right, so the inversion is a transcription slip. |
| 727 | Safety item. First aid for liquid refrigerant in the eye turns on one rule — **never rub** — which makes option B the thing you should not do. The key names D. Kept out of the deck deliberately. |
| 135, 325, 830, 349, 179 | Recomputation lands on a value no printed option carries. |
| 620, 682 | No unique answer as printed: 620's options A and B are byte-identical (the inequality symbols were lost), and 682 offers "1 Bar" and "100 kPa", which are the same pressure. |

## 4. Corrupted cells found — need re-extraction from the source page

Not repaired here, because repairing them means writing text and the source page is the only
legitimate origin for it.

- **1128, 1238, 1283** — stem cut mid-sentence and its **tail stored in the answer cell**.
  Same defect as sweep 3. Intended answers (rotary dryer, BWR, dynamometer) are not recorded.
- **975** — reads "-400" with the next item's stem run in. Correct value is −40°.
- **1091** — "Thermal Conduction Radiation": the wrong mode spliced into the term.
- **1153** — option text run together instead of an answer.
- **1001, 1170, 1383** — a stray word or the next item's answer appended; term still legible,
  so these are confirmed with the contamination named.
- **1113, 1178, 1326, 1392** — the whole option list is sitting in the answer cell.

## 5. Stem defects that recomputation identified

Several stems are wrong in a way the arithmetic exposes exactly, which is itself evidence
the printed answer is sound:

- **88** — "velocity … is 0 m/sec" must be 8 m/s: 380/9.81 + 8²/19.62 + z = 45 gives z = 3.0 m exactly.
- **451** — "compression ratio of 1.0" is a dropped digit for 10; at r = 10 the efficiency is 52.23%, the printed key.
- **306** — "cooled at 10 °C" has lost a minus sign; to −10 °C gives 24.4 TOR exactly.
- **466** — "14%" should be 24% (Cengel's original); at 24% the fuel rate is 36.3 lb/h, the printed key.
- **29** — "115 MPa" is a digit insertion for 15 MPa.
- **87** — "6.15%" is a dropped digit for 36.15%.
- **478** — "230 percent" lost in the compressor: a loss above 100% is impossible; 35% (the
  figure its twin card 308 uses) reproduces the key.
- **266** — "4 to 17" is a corrupted 4-to-1 head ratio: 5²·4^1.5 = 200 exactly.

A weaker but useful class: **8 rows** where one stem datum is missing entirely and the printed
answer is reproduced *exactly* by a clean round value (card 583's 25 mm tube, 606's 33 mm²
card area, 552's 4 cylinders, 556's 30 °C, 557's 4 g, 564's 2 kg, 305's 8 °C, 533's 82%).
These are confirmed but the Basis says `one stem datum recovered - weaker` so the inference
is visible and auditable — the value was fitted to the answer, and the evidence is only that
it came out clean.

## 6. Tooling: a gate that was guarding nothing

`qbank_lint.py` defaulted its workbook folder to `"."`. Run from inside `QBank App/` — the
natural place to run it — it found no workbook, scanned **0 rows, and printed PASS**. Same
class of defect as the 2026-07-28 "lint scans the frozen per-group files" bug: the gate
reported success on an empty set.

Fixed two ways: the folder now resolves from the script's own location, and **zero rows
scanned is now a hard FAIL** rather than a pass.

Also fixed a recurring friction: `tools/build-data.js` requires `xlsx`, the sandbox has no
npm registry, and every session was rediscovering this and setting `NODE_PATH` by hand.
The repo already vendors the full SheetJS bundle for the Android WebView, so
`QBank App/node_modules/xlsx/` is now a small shim that evaluates that same file and
re-exports it. `node tools/build-data.js` works from a clean checkout.

## 7. Hygiene

- All verdicts keyed on **CardID** (the `Orig Q#` offset trap avoided).
- Post-commit spot check: 12 applied rows re-read out of the built `bank.json`, including
  both re-keys — status, basis, answer letter and answer text all correct.
- Lint: **0 hard violations**, 436 warnings (the known 280 topic-leak + 153 mid-sentence-stem
  debt, unchanged).
- `build-data` green, `test-logic` green. **`test-ui` could not run** — it needs `jsdom` and
  the sandbox has no registry access. Not a regression; it simply did not execute.
- `web/data` and both Android asset copies synced (md5 identical).

## 8. What remains

1. **PIPE Bank 1-2399 (2,333 UNCHECKED)** — the last large theory pool, and the largest
   single block left in the bank. Same method.
2. **MD Elements & MCQ (65)**, **MDSP IBONG (23)**, and a handful of stragglers.
3. **UNKNOWN pool (2,060)** — mostly the 2026-07-17 legacy, now plus this session's 30.
4. **Re-extraction queue for John** — the corrupted cells in §4 need their source pages
   reopened; they cannot be fixed from inside the bank.
5. Earlier stem repairs still awaiting John's call: Ref Prob 124 ("a20"→120 gpm),
   Bluebook 60 (k 0.133→0.113), Bluebook 8/56/62 (lost data blocks).
