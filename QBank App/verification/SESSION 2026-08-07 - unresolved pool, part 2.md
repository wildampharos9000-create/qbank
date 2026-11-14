# Session record — 2026-08-07: the unresolved pool, part 2

Continues `SESSION 2026-08-02 - the unresolved pool, part 1.md`.

Counts: 7,174 → **7,495 CONFIRMED**, 267 → 289 UNCHECKED, 1,122 → **779 UNKNOWN**.
**87.5 % of the bank is now fact-verified**, from 41 % on the morning of 29 July.

Backup: `QBank App/backups/master-pre-alco-20260807-060616/`.

## 1. The twin sweep — 238 cards settled at once

The IBONG PIPE and MDSP IBONG sheets turned out to carry large numbers of questions that also
appear, with their opening clause intact, elsewhere in the bank. A match on **option set plus
recorded answer** found 283 candidates.

That match is a *finder*, not a verdict. Every pair was then read side by side, and **eight were
rejected** as different questions that happen to share an option set:

| Rejected | Because |
|---|---|
| MD Elements 152 | "upsetting test" vs a pipe-coiling test |
| MDSP IBONG 774 | cleaning gauge blocks vs grinding-wheel glazing |
| MDSP IBONG 787 | belt movement on a rim vs a feeler gauge |
| MDSP IBONG 1279 | turning time vs tool-sharpening cycle |
| PIPE Bank 314 | water-tube boiler vs gauge glass |
| PIPE Bank 3062 | respirator canisters vs booster pump (already known spliced) |
| IBONG PIPE 365 | already held for carrying another question's option set |
| PIPE Bank 2558 | asks about reheat **and** intercooling; its twin asks about intercooling alone |

The remaining 238 were inherited, each `Basis` naming its specific twin and that twin's evidence
grade. A post-application audit re-read all 238 and confirmed **zero** answer or option
mismatches, and that every named twin is itself CONFIRMED.

## 2. The ALCO problem sets — sources found and stems restored

All eight `Problem Set PPE Day N.pdf` files are on disk. Parsing them yielded **351 numbered
problems**, and 174 of the 177 unresolved ALCO cards matched one at ≥ 0.55 similarity. **49
stems were restored verbatim** where the source gave more text than the bank held.

That turned an unreadable block into solvable problems. Confirmed by full recomputation: 80, 81,
82, 83, 84, 85, 87, 88, 89, 90, 92, 93, 94, 95, 96, 97, 98, 100, 102, 103, 104, 105, 106, 108,
109, 110, plus 20, 41, 43, 44, 48, 49, 50, 52, 53, 63, 64, 66, 70, 73, 75, 76, 77, 79.

**Card 93 is worth studying.** It distinguishes *brake thermal* efficiency (3,600/heat rate =
36 %) from *brake engine* efficiency (that divided by the ideal cycle efficiency = 78.7 %). Two
different quantities with similar names, and the option set contains both regions.

**Card 53 gives itself away through its options.** It asks what happens when 1 kg of hydrogen is
heated 10 °C in a piston-cylinder. Options A and B print 143 and 102 kJ — which are m·c_p·ΔT and
m·c_v·ΔT. The key is 41 kJ, which is m·R·ΔT: the question wants the **boundary work**, not the
heat.

## 3. Three cards that fight their own answers

- **ALCO 91** — Otto expansion temperature. The answer is T₄ = 1,473.15/10^0.4 = 586.5 K =
  **313.4 °C**, and **card 79 in the same sheet asks the identical question and keys exactly
  that**. Card 91 keys 4,081 °C, which matches no state in the cycle.
- **ALCO 113** — combustor efficiency. The stated data give **80 %**, which is printed as option
  C. The key says 92 %. And **card 73 in the IBONG sheet is the same problem keyed at 75.38 %** —
  so the bank carries three different answers for one question.
- **ALCO 17** — a new temperature scale with water freezing at 1000 °N and boiling at 5000 °N.
  One Celsius degree is 40 °N, so absolute zero sits at 1000 + 40(−273.15) = **−9,926 °N**. The
  keyed −992.6 is that figure divided by ten, and no option carries the right value.

## 4. One card confirmed on its arithmetic with a warning attached

**ALCO 108** gives four corner temperatures for a Brayton cycle and asks for the efficiency. The
arithmetic is unambiguous — (1200 − 370)/900 = 92.22 % — and the key is right *on the formula*.
But 92 % exceeds the Carnot limit for those end temperatures (80.7 %), so the four temperatures
cannot describe a real machine. Confirmed, with that recorded in the `Basis` so it is studied as
a formula drill rather than believed as physics.

## 5. Hygiene

- Backup before the ALCO pass; all verdicts keyed on CardID.
- Bulk twin operation **audited after the fact**: 238 rows re-read, 0 mismatches.
- Lint: **0 hard violations**, 809 warnings (tracked debt, rising with the confirmed count as
  described in part 1 §10).
- `build-data` green, 8,563 rows; `web/data` and both Android asset copies synced, one md5.
- Spot check: 8 rows re-read from the built `bank.json` — all correct.
- Stems restored are verbatim copies from the named source PDF, never reconstructed.

## 6. What remains

**779 unresolved**: MDSP IBONG 239, IBONG PIPE 165, PIPE Bank 143, ALCO 143, MD Elements 36,
and a tail of about 50 across the smaller pools.

Then the 964 worked solutions, of which 56 are drafted.
