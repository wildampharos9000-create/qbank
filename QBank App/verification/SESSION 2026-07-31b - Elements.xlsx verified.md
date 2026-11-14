# Session record — 2026-07-31b: the 612 Elements.xlsx cards, verified

The previous entry recovered a hidden answer key and stopped there. That was only half the
job. All **612 cards** have now been checked on the facts, not just matched to the source.

Backup: `QBank App/backups/master-pre-elements-verify-20260731-203810/`.

Counts: **6,230 → 6,797 CONFIRMED**, 244 → 277 UNCHECKED, 2,089 → 1,489 UNKNOWN.
**79.4% of the bank is now fact-verified**, against 41% on the morning of the 29th.

Of the 612: **559 confirmed, 37 left source-only, 16 moved to UNKNOWN.** No answer key was
changed. Where a printed key looked wrong the row was moved to UNKNOWN with the finding
written out, rather than re-keyed on a single reading.

## 1. What made this pool easy, and what that means

The confirmation rate here was 91%, the highest of any pool so far. That is not because the
cards were checked less carefully — it is because Elements.xlsx is the **cleanest transcription
in the bank**. Where the same question appears in the older sheets it is usually garbled there
and readable here, so this pool spent most of its time settling arguments the rest of the bank
had left open.

**Earlier flags this pool closed:**

| Earlier flag | Settled by |
|---|---|
| 1713 — thermostat keyed as a *back-pressure*-operated switch | **2604** and **3210** both key it *temperature*-operated. With card 545 that is three to one. |
| 1501 — a substance that absorbs liquids keyed "cohesive" | **3177** keys *absorbent*, agreeing with 1553. |
| 1041 — "Tri-cooling tower", stem destroyed | **2462** is the readable version: *direct dry-cooling tower*. |
| 1027 — stem prints "shaft" where it means shock | **2477** prints *shock* and keys the same answer. |
| 993 — "30 °C to 110 °C" for chiller temperature difference | **2513** prints *3 to 11 °C*, confirming the lost decimal points. |
| 504 — chiller vs evaporator, keyed the other way | **2490** and **2583** both make water-cooling the defining test for a chiller. |
| 1305 — demand factor confusion | **2917**, **2918**, **2919** and **2924** define the whole family cleanly. |
| 1003 / 1040 / 1039 and others | readable twins at 2424, 2460, 2461. |

## 2. Two corrections to my own earlier work

**Card 1925 carried a false citation.** Its basis said superheating reduces the COP, "the same
fact as card 205". Card 205 in the IBONG sheet is an unrelated ammonia tonnage calculation and
says nothing about superheat. The citation has been removed and the physics left to stand on
its own.

**Card 1980 was held back for the wrong reason.** It was marked UNKNOWN for contradicting cards
1925 and 205. Neither contradiction is real: 205 is the unrelated problem above, and 1925 asks
about superheat *during compression* — suction-line superheat, which adds compressor work for
nothing — while 1980 asks the generic question, where superheat picked up in the evaporator
adds useful refrigerating effect. Cards 2056 and 3098 both key it the way 1980 does. The card
stays UNKNOWN, but now for its actual defect: option B reads "Ammonia", which is not an answer
to the stem, so one choice is missing.

This is the second time a written basis has turned out to cite something that does not support
it. Cross-references should be spot-read, not trusted.

## 3. Corrupted option sets found by comparing twins

Six cards were confirmed-looking but had lost the correct option in extraction. In each case a
readable twin elsewhere in the bank showed what the real option set was:

- **3174** — "turbulent or laminar can be ascertained by". Card 1482 offers *Reynolds number*
  and keys it. This card's options are "flow of velocity / flow of current / flow of density /
  flow of water" and Reynolds number is not among them.
- **2769** — superheated steam at 6 bar g. Card 747 offers *"has a temperature greater than
  165 °C"*, which is exactly right (saturation at 7 bar absolute is 164.96 °C). This card lost
  that option and duplicated "must not be used as a heat transfer medium" into both C and D.
- **2360** — "the first and second laws of thermodynamics are". Card 550 keys *energy
  equations*, which appears nowhere in this card's choices.
- **3189** — Sutherland's relation. Card 1594 keys *thermal conductivities of gases*, which
  confirms the relation concerns gases and has nothing to do with the ferrous metals this
  card's options talk about.
- **3343** — speedometer drive. The answer text says *gear box*, two sources agree, and the
  stored options offer dynamo, flywheel, fan belt and front wheel. None is the gearbox.
- **3165** — hexane. C₆H₁₄ is not among the options at all; C₆H₁₂ is hexene or cyclohexane.
  Card 2687 applies the same alkane rule correctly for butane, which shows the source knows it.

The pattern is worth naming: **a card can match its source perfectly and still be unanswerable**,
because the loss happened in extraction rather than in the reviewer. Only a twin catches it.

## 4. Keys that fail on the physics

- **3139** — "what is absorbed by sulphites in boiler water treatment" keyed *impurities settled
  in the mud drum*. Sodium sulphite is an **oxygen scavenger**; oxygen is offered as option B.
  Mud-drum sludge is what blowdown removes (card 2810).
- **3090** — heat flow normal to the isothermal surface keyed *non-isotropic*. That behaviour is
  the definition of an **isotropic** material; in an anisotropic one the conductivity is a tensor
  and the flux is generally not normal to the isotherm. The key is exactly backwards.
- **3166** — lowering the source temperature of a Carnot cycle, "which is not affected", keyed
  *heat added*. With the entropy change unchanged the heat added is T_H·ΔS and falls; the
  quantity left untouched is the heat **rejected**, T_L·ΔS.
- **2748** — the four air-pollution warning stages keyed "early, moderate, severe, toxic". The
  published set is **forecast, alert, warning, emergency**, offered verbatim as option B.
- **3104** — what is cleaned annually on a window unit, keyed *motor and compressor*. A sealed
  motor-compressor is not cleaned. Card 3216 confirms this from the other side.
- **2744** — hydrostatic test overpressure keyed 2%. The boiler code clause gives **6%**, offered
  as option B. Left source-only rather than re-keyed, pending a look at the code.

## 5. Defective as multiple choice

**2711** offers 1 atmosphere, 100 kPa and 1 bar as three separate choices — they agree within 1%.
**2755** collapses to two values, each printed twice with different wording. **3218** offers
"swamp cooling" and "evaporative cooling", which are the same device. **2704** has options C and
D identical and both truncated mid-sentence. **2559** has all four options mangled into times by
the spreadsheet (04:20:00, 09:20:00…), the same trap recorded elsewhere in this project.
**3058** is a p-V^1.2 problem whose printed data give −285 kJ, not the keyed 9.71 kJ, and whose
volume falls when the stem calls it an expansion.

## 6. Recomputed, not recognised

**2697** is the nicest of these: ASME assigns 55,000 psi to steel of unknown strength and 45,000
psi to wrought iron; both convert to the printed 379 MPa and 310 MPa exactly, which is what fixes
the answer. Also worked through: **2574** (1.055 kg/cm² = 15.0 psi, the power-boiler threshold),
**2690** (405 mm and 1,065 mm are 16 in and 42 in, the miniature-boiler limits), **2754**
(ammonia saturates at 19.6 psig at 5 °F and 154.5 psig at 86 °F — both printed figures exact),
**2966** (34.5 × 970.3 = 33,475 Btu/h), **2735** (3.516/0.7457 = 4.715 hp per ton), **2757**
(4 discharge strokes against 3), **2807** (Bi < 1 means r < k/h, below the critical radius),
**2921**, **3143**, **3221**, **2687**, **2945**, **3092**, **2772**.

**3172** deserves a note: its option A reads "m/hr", which is not a diffusivity unit. Card 1474
prints the same option as "M^2/hr". The superscript was lost in extraction — the same failure
mode as the missing decimal points on cards 993 and 2514.

**2509** is confirmed with a warning attached. The arithmetic gives the printed 18 kg, but there
are only 10 kg of water in the vessel, so the item is physically impossible as set. The answer
is what the intended working produces; it is not a reachable mass.

## 7. Repairs to ten pre-existing rows

The linter failed on ten rows where a confirmed card's answer-text cell disagreed with the option
its letter points to. Nine were cosmetic — a reworded or differently punctuated copy — and were
fixed by copying the **stored option verbatim** into the answer cell. No text was invented, and
where the option itself is truncated in the source (card 554) the truncation was preserved and
noted rather than repaired from a guess. The tenth, card 3343, was a real conflict and went to
UNKNOWN.

## 8. Hygiene

- All verdicts keyed on **CardID**; applied in one commit after a fresh backup.
- Invariants: **0** CONFIRMED rows with an empty `Basis`, **0** with no answer.
- Lint: **0 hard violations**, 646 warnings (the known debt, down from 649).
- `build-data` green, 8,563 rows. `test-logic` did not finish inside the sandbox timeout and was
  not confirmed green this run. `test-ui` still cannot run — it needs `jsdom` and there is no
  registry access.
- `web/data` and both Android asset copies synced, one md5 across all three.
- Post-commit spot check: 16 rows re-read from the built `bank.json`, covering every finding in
  sections 3 and 4 — all correct.
- Text wrapping, column widths, frozen header and filter arrows all preserved on every write.

## 9. What remains

1. **The 1,489 UNKNOWN pool** — now the largest block by far and the natural next target. It
   breaks down roughly into cards with an undocumented "fact-checked" claim, cards showing
   working that can simply be re-derived, source conflicts, genuinely broken items, and cards
   with no answer at all.
2. **The IBONG TIRIRIT PDFs** — around 1,000 cards still hidden, where `Ans. X` binds to the item
   *above* it.
3. **The worked-solutions PDF has still not been touched.** Several hundred computational items
   have been solved across these sessions with the working written into `Basis` and nowhere else.
   That is step 4 of the agreed workflow and it remains undone.
4. **Re-extraction queue for John** — this pass adds cards 3174, 2769, 2360, 3189, 3343, 3165,
   2559, 2704, 2711, 2755, 3058, 3106 and 3218 to the existing list.
5. **The two skill files are still stale.** Both describe three workbooks with a 15-column header
   and treat `Flag` as the trust field. Reality is one workbook, 21 columns, trust in `Status`
   and `Basis`. `question-extraction` also still fails to record that the Elements.xlsx answer
   key lives in column F.
6. **App suggestion still open** — shuffle option order at deal time.
