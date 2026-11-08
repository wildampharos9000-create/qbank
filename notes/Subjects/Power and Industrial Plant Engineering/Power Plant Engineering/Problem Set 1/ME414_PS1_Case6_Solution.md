# ME 414 Power Plant Engineering — Problem Set 1
## Case 6: Closed Feedwater Heaters, Cascaded Forward

### Given

- Main steam: 15 MPa, 600°C
- Extraction locations reused from Case 4: 4 MPa (pre-reheat) and 0.5 MPa (post-reheat)
- Condenser pressure: 10 kPa
- Closed FWH, TTD = 0°C: feedwater leaves each heater at the saturation temperature of the extracted steam
- Drains pumped forward: the 0.5 MPa heater's drain is pumped forward into the feedwater line just after that heater; the 4 MPa heater's drain is pumped forward into the main line just before the boiler

### What changes from Case 5

The drains no longer cascade backward toward the condenser — each one gets its own small pump and rejoins the feedwater line right after the heater it came from, at that heater's own pressure raised to the line pressure. Two structural consequences follow:

1. **The condenser only has to condense the fraction that was never extracted**, (1 − m₁ − m₂), not the full 1 kg. The main feedwater pump downstream of the condenser correspondingly only carries that same reduced fraction — it's a smaller pump than Case 5's, working on a smaller flow.
2. **The feedwater line's mass grows as it moves toward the boiler.** It starts at (1 − m₁ − m₂) kg out of the condenser, picks up m₂ kg when the LP drain is pumped in, and picks up m₁ kg when the HP drain is pumped in — arriving at the boiler as the full 1 kg, exactly reconstituting the flow that will leave as main steam.

There's a clean consequence of TTD = 0 worth noting before working the numbers: the LP drain, pumped from saturated liquid at 0.5 MPa up to 15 MPa, lands at the *same* enthalpy as the feedwater stream it's about to join — because both are evaluated at T = T_sat(0.5 MPa) and P = 15 MPa, via the same compressed-liquid approximation. The two streams mix at matched temperatures, so the mixing itself is lossless (no exergy destroyed by mixing streams at different temperatures) — a genuine thermodynamic advantage over Case 5's throttling. The same holds at the HP drain's mixing point. This is why forward-pumped closed heaters are the design utilities actually favor.

### Assumptions

- All turbines and pumps isentropic; no pressure drop in piping, boiler, or heat exchangers (given).
- Pump work: w_p = v_f(P_exit − P_inlet), v evaluated at the pump inlet, applied separately to the main feedwater pump and each drain pump.
- Compressed-liquid approximation for feedwater/drain states at 15 MPa: h(T, P) ≈ h_f(T) + v_f(T)[P − P_sat(T)], same as Case 5.
- Each closed heater's drain leaves as saturated liquid at that heater's own shell pressure.
- Main steam, reheat, and turbine states are unchanged from Case 4/5.

### Cycle configuration

Main steam expands to state 2 (4 MPa); m₁ is extracted to the HP heater shell. The rest reheats to state 3 and expands to state 4 (0.5 MPa), where m₂ is extracted to the LP heater shell. The remainder, (1 − m₁ − m₂), continues to state 5 and condenses at state 6. This reduced flow is pumped once to 15 MPa (state 7) and passes through the LP heater's tube side to state 8. The LP heater's drain (state 9, saturated liquid at 0.5 MPa) is pumped forward to 15 MPa (state 10) and mixed into the line, giving state 11 — now (1 − m₁) kg. That stream passes through the HP heater's tube side to state 12. The HP heater's drain (state 13, saturated liquid at 4 MPa) is pumped forward to 15 MPa (state 14) and mixed in, giving state 15 — the full 1 kg — which enters the boiler.

### a. State properties

| State | Location                                            | P (MPa) | T (°C)       | h (kJ/kg) | s (kJ/kg·K) | Mass fraction | Phase             |
| ----- | --------------------------------------------------- | ------- | ------------ | --------- | ----------- | ------------- | ----------------- |
| 1     | Main steam / HP turbine inlet                       | 15      | 600          | 3582.30   | 6.6776      | 1             | superheated       |
| 2     | HP turbine exit / extraction 1                      | 4       | 374.8        | 3153.20   | 6.6776      | 1             | superheated       |
| 3     | Reheater exit / IP-LP turbine inlet                 | 4       | 600          | 3674.40   | 7.3688      | 1 − m₁        | superheated       |
| 4     | Extraction 2                                        | 0.5     | 275.6        | 3014.06   | 7.3688      | 1 − m₁        | superheated       |
| 5     | Turbine exhaust (into condenser)                    | 0.01    | 45.81 (sat)  | 2335.36   | 7.3688      | 1 − m₁ − m₂   | wet, x = 0.8958   |
| 6     | Condenser exit                                      | 0.01    | 45.81 (sat)  | 191.83    | 0.6493      | 1 − m₁ − m₂   | saturated liquid  |
| 7     | Main feedwater pump exit                            | 15      | ≈45.8        | 206.97    | 0.6493      | 1 − m₁ − m₂   | compressed liquid |
| 8     | Feedwater exit, LP closed heater (tube)             | 15      | 151.8        | 656.08    | 1.8607      | 1 − m₁ − m₂   | compressed liquid |
| 9     | LP heater drain (shell outlet)                      | 0.5     | 151.8 (sat)  | 640.23    | 1.8607      | m₂            | saturated liquid  |
| 10    | State 9 after drain pump                            | 15      | 151.8        | 656.08    | 1.8607      | m₂            | compressed liquid |
| 11    | Feedwater line after LP-drain mixing                | 15      | 151.8        | 656.08    | 1.8607      | 1 − m₁        | compressed liquid |
| 12    | Feedwater exit, HP closed heater (tube)             | 15      | 250.40       | 1101.08   | 2.7964      | 1 − m₁        | compressed liquid |
| 13    | HP heater drain (shell outlet)                      | 4       | 250.40 (sat) | 1087.31   | 2.7964      | m₁            | saturated liquid  |
| 14    | State 13 after drain pump                           | 15      | 250.40       | 1101.08   | 2.7964      | m₁            | compressed liquid |
| 15    | Feedwater line after HP-drain mixing / boiler inlet | 15      | 250.40       | 1101.08   | 2.7964      | 1             | compressed liquid |

**Entropy, state by state:** states 1–5 are the same isentropic turbine expansion as Case 4/5. From state 6 on, every pump here (main, and both drain pumps) is isentropic, so entropy carries straight through unchanged: s₇ = s₆, s₁₀ = s₉, s₁₄ = s₁₃. Every heat-exchanger tube exit uses the same s ≈ s_f(T) approximation as Case 5. Notice states 8, 10, and 11 all land on exactly 1.8607, and states 12, 14, and 15 all land on exactly 2.7964 — that's not a coincidence, it's the entropy-side confirmation of the same fact noted earlier for enthalpy: with TTD = 0, a forward-pumped drain rejoins the feedwater line at a state that's identical to the line's own state, so the mixing generates zero entropy. That's the formal second-law statement of why this design beats Case 5's throttled cascade.

### State-property derivations

**States 1–6 — carried over from Case 4/5** (identical main steam, reheat, extraction, and condenser conditions).

**State 7 — main feedwater pump, 10 kPa → 15 MPa, carrying only (1 − m₁ − m₂) kg**
w_p,main = v_f6(P₇ − P₆) = (1.0102×10⁻³)(15000 − 10) = 15.14 kJ/kg (per kg through this pump)
h₇ = 191.83 + 15.14 = **206.97 kJ/kg**

**State 8 — feedwater leaving the LP closed heater, TTD = 0 at 0.5 MPa**
Same target as Case 5: h₈ = h_f(151.8°C) + v_f(151.8°C)(15000 − 500) = 640.23 + 15.85 = **656.08 kJ/kg**

**State 9/14 — LP heater drain, saturated liquid at 0.5 MPa**
h₉ = h_f@0.5MPa = **640.23 kJ/kg**

**State 10/15 — state 9 pumped forward to 15 MPa**
w_p,D2 = v_f9(15000 − 500) = (1.093×10⁻³)(14500) = 15.85 kJ/kg
h₁₀ = 640.23 + 15.85 = **656.08 kJ/kg** — identical to h₈, as expected: both are saturated liquid at 0.5 MPa's temperature, raised to 15 MPa by the same approximation.

**State 11/9 — feedwater line after mixing states 8 and 10/15**
Since h₈ = h₁₀ = 656.08, the mixture is trivially at the same enthalpy:
**h₁₁ = 656.08 kJ/kg**, mass = (1 − m₁ − m₂) + m₂ = **(1 − m₁) kg**

**State 12/10 — feedwater leaving the HP closed heater, TTD = 0 at 4 MPa**
h₁₂ = h_f(250.40°C) + v_f(250.40°C)(15000 − 4000) = 1087.31 + 13.77 = **1101.08 kJ/kg**

**State 13/12 — HP heater drain, saturated liquid at 4 MPa**
h₁₃ = h_f@4MPa = **1087.31 kJ/kg**

**State 14/13 — state 13 pumped forward to 15 MPa**
w_p,D1 = v_f13(15000 − 4000) = (1.2522×10⁻³)(11000) = 13.77 kJ/kg
h₁₄ = 1087.31 + 13.77 = **1101.08 kJ/kg** — identical to h₁₂, same reasoning as state 10.

**State 15/11 — boiler inlet, after mixing states 12 and 14**
**h₁₅ = 1101.08 kJ/kg**, mass = (1 − m₁) + m₁ = **1 kg** (fully reunited)

### b. Mass extraction fractions

**High-pressure heater (4 MPa):** the only unknown is m₁, since h₁₁ (656.08) is already fixed independent of the flow split.

m₁h₂ + (1 − m₁)h₁₁ = m₁h₁₃ + (1 − m₁)h₁₅
m₁(h₂ − h₁₃) = (1 − m₁)(h₁₅ − h₁₁)
m₁ = (h₁₅ − h₁₁)/[(h₂ − h₁₃) + (h₁₅ − h₁₁)]
m₁ = (1101.08 − 656.08)/[(3153.20 − 1087.31) + (1101.08 − 656.08)]
m₁ = 445.00/[2065.89 + 445.00] = 445.00/2510.89

**m₁ = 0.1772 kg per kg of main steam**

**Low-pressure heater (0.5 MPa):**

m₂h₄ + (1 − m₁ − m₂)h₇ = m₂h₉ + (1 − m₁ − m₂)h₈
m₂(h₄ − h₉) = (1 − m₁ − m₂)(h₈ − h₇)

With (1 − m₁) = 0.8228 known:
m₂(h₄ − h₉) + m₂(h₈ − h₇) = (1 − m₁)(h₈ − h₇)
m₂ = (1 − m₁)(h₈ − h₇)/[(h₄ − h₉) + (h₈ − h₇)]
m₂ = 0.8228(656.08 − 206.97)/[(3014.06 − 640.23) + (656.08 − 206.97)]
m₂ = 0.8228(449.11)/[2373.83 + 449.11] = 369.53/2822.94

**m₂ = 0.1309 kg per kg of main steam**

Fraction reaching the condenser: 1 − m₁ − m₂ = 1 − 0.1772 − 0.1309 = **0.6919 kg**

These fractions land almost exactly on Case 4's open-FWH values (0.1767 and 0.1307) — expected, since TTD = 0 forward-pumped closed heaters are thermodynamically very close to open heaters at the same extraction pressures.

### c. Total heat added, q_A

q_A = (h₁ − h₁₅) + (1 − m₁)(h₃ − h₂)
q_A = (3582.30 − 1101.08) + 0.8228(3674.40 − 3153.20)
q_A = 2481.22 + 0.8228(521.20)
q_A = 2481.22 + 428.84

**q_A = 2910.06 kJ/kg**

### d. Total heat rejected, q_R

Only the (1 − m₁ − m₂) fraction reaches the condenser in this design:

q_R = (1 − m₁ − m₂)(h₅ − h₆) = 0.6919(2335.36 − 191.83) = 0.6919(2143.53)

**q_R = 1483.11 kJ/kg**

### e. Total turbine work, w_T

w_T = (h₁ − h₂) + (1 − m₁)(h₃ − h₄) + (1 − m₁ − m₂)(h₄ − h₅)

w_T = 429.10 + 0.8228(3674.40 − 3014.06) + 0.6919(3014.06 − 2335.36)

w_T = 429.10 + 0.8228(660.34) + 0.6919(678.70)

w_T = 429.10 + 543.33 + 469.59

**w_T = 1442.02 kJ/kg**

### f. Total pump work, w_P

Three pumps now: the main feedwater pump (carrying only the condensate fraction) plus the two drain pumps (each carrying only its own extraction fraction, through a much smaller pressure rise):

w_P = (1 − m₁ − m₂)w_p,main + m₂·w_p,D2 + m₁·w_p,D1

w_P = 0.6919(15.14) + 0.1309(15.85) + 0.1772(13.77)

w_P = 10.48 + 2.07 + 2.44

**w_P = 14.99 kJ/kg**

This is lower than Case 5's single-pump total (15.14 kJ/kg), even with three pumps instead of one — because the m₁ and m₂ fractions here are only pumped across their own (small) pressure gap up to 15 MPa, rather than being carried through the full 10 kPa → 15 MPa rise the way the entire mass was in Case 5.

### g. Net work, w_net

w_net = w_T − w_P = 1442.02 − 14.99

**w_net = 1427.03 kJ/kg**

Check: q_A − q_R = 2910.06 − 1483.11 = 1426.95 kJ/kg, within 0.08 kJ/kg of w_net.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1427.03/2910.06

**η_th = 0.4904 = 49.04%**

This comes in above Case 5 (47.18%) by a wide margin, and even slightly above Case 4's open-FWH result (48.98%). The gap over Case 5 is the throttling loss avoided by pumping forward instead of cascading backward. The (small) edge over Case 4 comes from the pump-work saving identified above: an idealized (TTD = 0) forward-pumped closed heater reproduces an open heater's heat transfer performance without paying to re-pressurize the full mass flow from condenser pressure at every stage. In practice, real closed heaters have TTD > 0, which erodes this advantage — the idealization here is doing some of the work.

### i. Second law efficiency, η_II

Same Carnot reference: T_H = 873 K, T_L = 318.81 K, η_Carnot = 63.48%.

η_II = η_th/η_Carnot = 0.4904/0.6348

**η_II = 0.7725 = 77.25%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 14.99/1442.02

**BWR = 0.0104 (1.04%)**

The lowest BWR of all six cases — direct consequence of the reduced total pump work.

### k. Work ratio

Work Ratio = w_net/w_T = 1427.03/1442.02 = 1 − BWR

**Work Ratio = 0.9896**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4904

**Heat Rate = 7341.0 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1427.03

**SSC = 2.523 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction, HP heater (4 MPa) | m₁ | 0.1772 |
| Extraction fraction, LP heater (0.5 MPa) | m₂ | 0.1309 |
| Fraction to condenser | — | 0.6919 |
| Heat added | q_A | 2910.06 kJ/kg |
| Heat rejected | q_R | 1483.11 kJ/kg |
| Turbine work | w_T | 1442.02 kJ/kg |
| Pump work | w_P | 14.99 kJ/kg |
| Net work | w_net | 1427.03 kJ/kg |
| Thermal efficiency | η_th | 49.04% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 77.25% |
| Back work ratio | BWR | 0.0104 |
| Work ratio | — | 0.9896 |
| Heat rate | HR | 7341.0 kJ/kWh |
| Specific steam consumption | SSC | 2.523 kg/kWh |

---

### Cross-case comparison (all six configurations)

| Case | Configuration | η_th | η_II |
|---|---|---|---|
| 1 | Single open FWH | 47.38% | 74.63% |
| 2 | Three open FWHs, early extraction | 49.61% | 78.15% |
| 3 | Three open FWHs, late extraction | 49.33% | 77.71% |
| 4 | Two open FWHs, balanced | 48.98% | 77.16% |
| 5 | Closed FWH, cascaded backward | 47.18% | 74.32% |
| 6 | Closed FWH, cascaded forward | 49.04% | 77.25% |

The pattern worth remembering for the board exam: efficiency rises with more regenerative stages (Case 1 → 4 → 2/3), open and ideal forward-pumped closed heaters perform almost identically at matched extraction pressures (Case 4 vs. 6), and cascading a closed heater's drains backward to the condenser instead of pumping them forward is the one design choice here that actively costs efficiency (Case 5 sits at the bottom of the table, even below the single-heater Case 1) — the throttling loss involved outweighs the benefit of the second heater entirely.
