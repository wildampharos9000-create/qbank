# Session record — 2026-07-31: PIPE Bank finished

Completes `SESSION 2026-07-29c - PIPE Bank (part 1).md`. The remaining **893 rows** were
read and judged, which closes the last large theory pool in the bank.

Backup: `QBank App/backups/master-pre-pipebank2-20260731-145613/`.

Counts: **5,373 → 6,186 CONFIRMED**, 1,113 → 288 UNCHECKED, 2,077 → 2,089 UNKNOWN.
**72% of the bank is now fact-verified**, against 41% at the start of the 29th.

Of the 893: **812 confirmed**, 69 left source-only with the reason written into `Basis`,
12 moved to UNKNOWN. Again no re-keys — where a printed key looked wrong the row was left
UNKNOWN with the finding recorded rather than changed on one reading.

## 1. The bank checked itself

The productive pattern from part 1 held and got stronger: this half of the sheet repeatedly
asks the *same question twice*, and the duplicates settle each other. Six earlier flags were
closed this way — in both directions.

**Flags confirmed by a second card:**

| Earlier flag | Settled by |
|---|---|
| IBONG 727 — Freon in the eye, keyed the wrong action | **2756** asks it identically and correctly keys *rubbing* as the thing not to do. The safety flag was right. |
| IBONG 1040 — bleed-off keyed "drift" | **2281** keys the same concept *bleed-off*. |
| IBONG 1305 — demand factor keyed "capacity factor" | **2268** defines the capacity factor correctly as average load over rated capacity. |
| 1370 — continuity keyed "steady flow" | **2399** asks the identical stem and keys *continuous flow*. |
| IBONG 168 — "hydrograph" for a humidity recorder | **2182** spells it *hygrograph*. |
| IBONG 994 — "above -20 °C" for chiller freeze protection | **2514** prints *above -2 °C*, confirming the lost decimal point. |
| IBONG 1386 — highest critical temperature, options unrecorded | **1934** offers R-11 and keys it; R-11's 198 °C is the highest. |
| IBONG 1153 — corrupted answer cell | **2102** and **2521** ask it cleanly and key *relative humidity*. |
| IBONG 1070 — destroyed stem | **2129** is the readable version: *gravity chimney*. |

**New contradictions found the same way:**

- **1713** keys a thermostat as a *back-pressure*-operated switch. Card 545, fact-verified,
  has the identical stem and option set keyed *temperature-operated*.
- **1899** keys "none of the above" for what actuates the water regulating valve. Cards
  1796 and 1866 both say the refrigerant discharge pressure — printed here as option A.
- **1501** keys "cohesive" for a substance that absorbs liquids; **1553** asks the identical
  question and keys *absorbent*.
- **1880** puts the scale trap on the suction side; cards 1615, 1620 and 1625 all put it in
  the liquid line.
- **2190 / 2213** give 1500 rpm for station generators where **831** and **2733** give 3000.
- **2667** keys *cloud point* for a heating residue; **3431** uses cloud point correctly for
  the wax-clouding temperature, which is what makes 2667 wrong.

## 2. Keys that fail on the physics

- **2229** — "a very large pipe diameter also means **high** pressure drop." A larger bore
  means lower velocity and therefore *lower* pressure drop; that is the whole trade-off the
  stem sets up against cost.
- **1321** — the volumetric change of a fluid under load keyed **"adhesion"**. It is
  volumetric strain, or compressibility.
- **1437** — a close-coupled vertical turbine pump installed underground keyed *horizontal
  split case pump*. It is a **submersible**, offered as option B.
- **2188** — ebb current keyed "none of the above" when option B states it exactly.
- **1771** — greatest temperature drop keyed *evaporator*; the evaporator is nearly
  isothermal. **1855**, which does offer the expansion valve, keys it correctly.
- **1656** — a sweating crankcase keyed "too much oil". It is liquid floodback, which
  **1873** confirms by attributing a cold crankcase to too much refrigerant.
- **1980** — superheating keyed as *raising* the COP, against **1925** and IBONG 205, which
  both have it falling. Its option B ("Ammonia") is not an answer to the stem at all.

## 3. Defective option sets → UNKNOWN

**2361** and **553** are the same defect: only one of four options is a correct value of one
atmosphere. **2337** has both "253 °C" options positive and byte-identical, so hydrogen's
−253 °C cannot be selected. **2298** asks 60 tubes in two passes (30 per pass) and offers
15, with two options reduced to Excel artefacts "6 C" and "3 C". **2203** splices a toaster
and a desert cooler into a question about power plants. **3062** runs a sentence about
respirator canisters into the booster-pump definition of card 1436. **2322**'s answer
*letter* says "Increase" while its answer *text* says "None".

## 4. Recomputed, and one unit caught

Worked through rather than recognised: **2584** (Otto with 12% clearance → 59.1%),
**2640** (C16H32 with 20 kg gas/kg fuel → 29.2% excess air), **2727** (claimed COP 2.0
against a Carnot limit of 11.1 → valid), **3435** (API of water = 10), **3056**, **2506–2508**,
**3384**, **2152**, **2318**.

**3068** is worth flagging: a 0.5 m sphere dissipating 100 W radiates to 230 — but 230
**kelvin**, not the 230 °C the option prints. At 230 °C the emission would be about 1.2 kW,
twelve times the dissipation. Confirmed with the unit correction in `Basis`.

**3153** recovers a cut-off datum exactly: P₂ = P₁ × 20^1.4 = 66.28 P₁, and the printed
7,955 kPa is precisely P₁ = 120 kPa. Tagged `one stem datum recovered - weaker` so the
inference stays visible.

## 5. What was left honestly source-only

The 69 UNCHECKED rows are mostly two kinds:

- **Foundation and stack design tables** (2112–2154) — bolt diameters, reinforcement
  percentages, guy-wire dimensions, fan speeds. These are the source's own design rules and
  no code or handbook was found that fixes them. One is worse than uncorroborated: **2110**
  prints a safe soil bearing pressure of 4,890 kg/cm², which is 480 MPa — the unit must be
  kg/m².
- **Service intervals and settings** (thermostat cut-outs, strainer cleaning, cranking
  speeds, battery self-discharge). Real practice, but practice varies and nothing citable
  was found.

## 6. Hygiene

- All verdicts keyed on **CardID**; applied in one commit after a fresh backup.
- Twin-inheritance rerun: 1 further row.
- Invariants: **0** CONFIRMED rows with an empty `Basis`, **0** with no answer.
- Lint: **0 hard violations**, 436 warnings (the unchanged known debt).
- `build-data` and `test-logic` green. `test-ui` still cannot run — it needs `jsdom` and the
  sandbox has no registry access. `web/data` and both Android asset copies synced, one md5
  across all three.
- Post-commit spot check: 16 rows re-read from the built `bank.json`, covering every UNKNOWN
  finding above — all correct.

## 7. Later the same day — the last 95 unexamined cards

The 95 cards that had never been looked at are now done: 65 in MD Elements & MCQ, 23 in
MDSP IBONG, 5 in Ref Prob, 1 Bluebook, 1 ALCO. **44 confirmed, 51 left UNCHECKED.**

Counts after: **6,230 CONFIRMED, 244 UNCHECKED, 2,089 UNKNOWN.**
Backup: `backups/master-pre-last95-20260731-…/`.

The confirmation rate here was 46%, against roughly 90% in the big pools. That is expected —
these are the leftovers, and they are mostly two kinds of thing I cannot check:

- **Shop-practice numbers with no citable source.** Belt speeds and tensions, drill point
  angles, cutting speeds, colour codes for alloy steel bar, stress-relieving temperatures,
  electrochemical machining current densities. Real workshop figures, but they vary by
  supplier and textbook and nothing was found that fixes them.
- **Stems cut off before the data.** Card 172 loses the bearing life, card 262 loses the
  quantity asked for, card 972 loses the spring load, card 1020 loses half the question.

Three findings worth naming:

- **Cards 71/72 against 1107/1108** — the belt-speed cards contradict each other *inside the
  bank*. Card 72 keys fabric belts at "2,000 and more ft/min"; card 1108 asks the identical
  question and keys 4,000-5,000. Two reviewer lineages with different conventions, both
  copied in. All four left source-only rather than picking a side.
- **Cards 392 and 738** — both ask what a stud is and both key "none of the above", but a
  stud does require a nut, which is offered. Same defect in two sheets.
- **Cards 805 and 245** — stress relieving at 450-550 °F for cast steel and cast iron. The
  published ranges are 1,100-1,250 °F and 900-1,200 °F. Both left source-only.

Confirmed by recomputation: leather belt density 0.035 lb/in³ (0.95 g/cm³ checks out),
rubber 0.045, babbitt melting near 650 °F, and card 1073's saw blade — 687.55 rpm on a 50 in
blade is exactly 9,000 ft/min at the rim, which recovers the peripheral speed the stem lost.

The spreadsheet also had **text wrapping turned on for every cell**, at John's request, with
column widths set, the header frozen and filter arrows added. Long text was spilling
sideways across neighbouring columns; it now stays inside its own cell. Any future write
must preserve this.

## 8. What remains

1. **MD Elements & MCQ (65)** and **MDSP IBONG (23)** — small pools, same method.
2. **The 2,089 UNKNOWN pool** — mostly the 2026-07-17 legacy, now plus this pass's findings.
   This is the largest remaining block and the natural next target.
3. **Re-extraction queue for John** — the corrupted cells from the 29th (stems cut with
   their tail in the answer cell; option lists dumped into answers), plus this pass's
   463/470 element swap, 314's mismatched option set, 2322's answer cell, 3062 and 2203.
4. **App suggestion still open** — shuffle option order at deal time. Whole runs of this
   sheet key A because the source printed the correct option first; the content is sound but
   those cards are useless as multiple choice until the order is randomised.
