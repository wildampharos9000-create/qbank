# ME 414 Power Plant Engineering — Problem Set 1
## Case 4: Two Open Feedwater Heaters, Balanced

### Given

- Main steam: 15 MPa, 600°C
- Pre-reheat extraction / reheat pressure: 4 MPa, reheat to 600°C
- Post-reheat extraction: 0.5 MPa
- Condenser pressure: 10 kPa
- Feedwater leaves each open FWH as saturated liquid at the extraction pressure

### Assumptions

- All turbines and pumps isentropic; no pressure drop in piping, boiler, or heat exchangers (given).
- Pump work: w_p = v_f(P_exit − P_inlet), v evaluated at the pump inlet.
- Main steam, reheat, and condenser conditions match Cases 1–3, so states 1, 2, 3, 5, and 6 carry over directly.
- The 0.5 MPa extraction state and its saturated-liquid properties are identical to Case 3's state 5 / state 12, since both sit on the same s = 7.3688 kJ/kg·K expansion line at the same pressure — reused directly rather than re-interpolated.

### Cycle configuration

Main steam expands through the HP turbine from state 1 to state 2 (4 MPa). A fraction m₁ is extracted there to the high-pressure open FWH; the rest is reheated to state 3 (4 MPa, 600°C) and enters the IP/LP turbine. A second extraction, m₂, is taken at state 4 (0.5 MPa) to the low-pressure open FWH. The remainder, (1 − m₁ − m₂), continues to state 5 and condenses at state 6. Condensate is pumped to 0.5 MPa, mixes with the m₂ extraction in the low-pressure heater, is pumped to 4 MPa, mixes with the m₁ extraction in the high-pressure heater, and the full 1 kg is raised to the main steam pressure by the boiler feed pump at state 11.

### a. State properties

| State | Location | P (MPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | Phase |
|---|---|---|---|---|---|---|
| 1 | Main steam / HP turbine inlet | 15 | 600 | 3582.30 | 6.6776 | superheated |
| 2 | HP turbine exit / extraction 1 / reheater inlet | 4 | 374.8 | 3153.20 | 6.6776 | superheated |
| 3 | Reheater exit / IP-LP turbine inlet | 4 | 600 | 3674.40 | 7.3688 | superheated |
| 4 | Extraction 2 (post-reheat) | 0.5 | 275.6 | 3014.06 | 7.3688 | superheated |
| 5 | Turbine exhaust / condenser inlet | 0.01 | 45.81 (sat) | 2335.36 | 7.3688 | wet, x = 0.8958 |
| 6 | Condenser exit | 0.01 | 45.81 (sat) | 191.83 | 0.6493 | saturated liquid |
| 7 | Condensate pump exit | 0.5 | — | 192.33 | ≈0.6493 | compressed liquid |
| 8 | Low-pressure OFWH exit | 0.5 | 151.8 (sat) | 640.23 | 1.8607 | saturated liquid |
| 9 | Pump exit | 4 | — | 644.06 | ≈1.8607 | compressed liquid |
| 10 | High-pressure OFWH exit | 4 | 250.40 (sat) | 1087.31 | 2.7964 | saturated liquid |
| 11 | Boiler feed pump exit / boiler inlet | 15 | — | 1101.08 | ≈2.7964 | compressed liquid |

### State-property derivations

**States 1, 2, 3 — carried over** (identical main steam and reheat conditions):
h₁ = 3582.30 kJ/kg, s₁ = 6.6776 kJ/kg·K
h₂ = 3153.20 kJ/kg, s₂ = 6.6776 kJ/kg·K
h₃ = 3674.40 kJ/kg, s₃ = 7.3688 kJ/kg·K

**State 4 — 0.5 MPa, isentropic from state 3 (s₄ = s₃ = 7.3688 kJ/kg·K)**
Same interpolation as Case 3's state 5 (identical pressure, identical entropy):

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 250 | 2961.0 | 7.272 |
| 300 | 3064.6 | 7.461 |

fraction = (7.3688 − 7.272)/(7.461 − 7.272) = 0.0968/0.189 = 0.5122
h₄ = 2961.0 + 0.5122(3064.6 − 2961.0) = 2961.0 + 53.06 = **3014.06 kJ/kg**
T₄ = 250 + 0.5122(50) = **275.6°C**

**State 5 — 10 kPa, same isentropic expansion line (s₅ = s₃ = 7.3688 kJ/kg·K)**
Identical to Case 1's state 4: x = 0.8958, h₅ = 2335.36 kJ/kg.

**State 6 — condenser exit, saturated liquid at 10 kPa**
h₆ = 191.83 kJ/kg, v_f6 = 1.0102×10⁻³ m³/kg (same as Case 1)

**State 7 — condensate pump exit, 10 kPa → 0.5 MPa**
w_pA = v_f6(P₇ − P₆) = (1.0102×10⁻³)(500 − 10) = 0.495 kJ/kg
h₇ = 191.83 + 0.50 = **192.33 kJ/kg**

**State 8 — low-pressure OFWH exit, saturated liquid at 0.5 MPa**
h₈ = h_f@0.5MPa = **640.23 kJ/kg**, v_f8 = 1.093×10⁻³ m³/kg, T_sat = 151.8°C (same as Case 3)

**State 9 — pump exit, 0.5 MPa → 4 MPa**
w_pB = v_f8(P₉ − P₈) = (1.093×10⁻³)(4000 − 500) = 3.83 kJ/kg
h₉ = 640.23 + 3.83 = **644.06 kJ/kg**

**State 10 — high-pressure OFWH exit, saturated liquid at 4 MPa**
h₁₀ = h_f@4MPa = **1087.31 kJ/kg** (same as Case 1)

**State 11 — boiler feed pump exit, 4 MPa → 15 MPa**
w_pC = v_f10(P₁₁ − P₁₀) = (1.2522×10⁻³)(15000 − 4000) = 13.77 kJ/kg
h₁₁ = 1087.31 + 13.77 = **1101.08 kJ/kg** (same as Case 1)

### b. Mass extraction fractions

Two heaters, solved top-down as in Cases 2 and 3.

**High-pressure heater (4 MPa):** receives m₁ kg at h₂ and (1 − m₁) kg at h₉; discharges the full 1 kg at h₁₀.

m₁h₂ + (1 − m₁)h₉ = h₁₀
m₁ = (h₁₀ − h₉)/(h₂ − h₉) = (1087.31 − 644.06)/(3153.20 − 644.06) = 443.25/2509.14

**m₁ = 0.1767 kg per kg of main steam**

**Low-pressure heater (0.5 MPa):** receives m₂ kg at h₄ and (1 − m₁ − m₂) kg at h₇; discharges (1 − m₁) kg at h₈.

m₂ = (1 − m₁)(h₈ − h₇)/(h₄ − h₇) = (0.8233)(640.23 − 192.33)/(3014.06 − 192.33) = (0.8233)(447.90)/(2821.73) = 368.76/2821.73

**m₂ = 0.1307 kg per kg of main steam**

Fraction reaching the condenser: 1 − m₁ − m₂ = 1 − 0.1767 − 0.1307 = **0.6926 kg**

### c. Total heat added, q_A

q_A = (h₁ − h₁₁) + (1 − m₁)(h₃ − h₂)
q_A = (3582.30 − 1101.08) + 0.8233(3674.40 − 3153.20)
q_A = 2481.22 + 0.8233(521.20)
q_A = 2481.22 + 429.10

**q_A = 2910.32 kJ/kg**

### d. Total heat rejected, q_R

q_R = (1 − m₁ − m₂)(h₅ − h₆) = 0.6926(2335.36 − 191.83) = 0.6926(2143.53)

**q_R = 1484.61 kJ/kg**

### e. Total turbine work, w_T

w_T = (h₁ − h₂) + (1 − m₁)(h₃ − h₄) + (1 − m₁ − m₂)(h₄ − h₅)

w_T = 429.10 + 0.8233(3674.40 − 3014.06) + 0.6926(3014.06 − 2335.36)

w_T = 429.10 + 0.8233(660.34) + 0.6926(678.70)

w_T = 429.10 + 543.66 + 470.06

**w_T = 1442.82 kJ/kg**

### f. Total pump work, w_P

w_P = (1 − m₁ − m₂)w_pA + (1 − m₁)w_pB + (1)w_pC

w_P = 0.6926(0.495) + 0.8233(3.825) + 13.774

w_P = 0.343 + 3.149 + 13.774

**w_P = 17.27 kJ/kg**

### g. Net work, w_net

w_net = w_T − w_P = 1442.82 − 17.27

**w_net = 1425.55 kJ/kg**

Check: q_A − q_R = 2910.32 − 1484.61 = 1425.71 kJ/kg, within 0.16 kJ/kg of w_net — consistent within table-interpolation rounding.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1425.55/2910.32

**η_th = 0.4898 = 48.98%**

Lower than Case 2 or Case 3 (both three-heater designs, 49.6% and 49.3%) but higher than Case 1's single heater (47.38%) — two regenerative stages recover roughly half the efficiency gain of three, which is the expected pattern of diminishing returns as more feedwater heaters are added.

### i. Second law efficiency, η_II

Same Carnot reference: T_H = 873 K, T_L = 318.81 K, η_Carnot = 63.48%.

η_II = η_th/η_Carnot = 0.4898/0.6348

**η_II = 0.7716 = 77.16%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 17.27/1442.82

**BWR = 0.0120 (1.20%)**

### k. Work ratio

Work Ratio = w_net/w_T = 1425.55/1442.82 = 1 − BWR

**Work Ratio = 0.9880**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4898

**Heat Rate = 7349.9 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1425.55

**SSC = 2.525 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction, HP heater (4 MPa) | m₁ | 0.1767 |
| Extraction fraction, LP heater (0.5 MPa) | m₂ | 0.1307 |
| Fraction to condenser | — | 0.6926 |
| Heat added | q_A | 2910.32 kJ/kg |
| Heat rejected | q_R | 1484.61 kJ/kg |
| Turbine work | w_T | 1442.82 kJ/kg |
| Pump work | w_P | 17.27 kJ/kg |
| Net work | w_net | 1425.55 kJ/kg |
| Thermal efficiency | η_th | 48.98% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 77.16% |
| Back work ratio | BWR | 0.0120 |
| Work ratio | — | 0.9880 |
| Heat rate | HR | 7349.9 kJ/kWh |
| Specific steam consumption | SSC | 2.525 kg/kWh |
