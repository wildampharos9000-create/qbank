# ME 414 Power Plant Engineering — Problem Set 1
## Case 2: Three Open Feedwater Heaters, Early Extraction

### Given

- Main steam: 15 MPa, 600°C
- Pre-reheat extraction / reheat pressure: 4 MPa, reheat to 600°C
- Post-reheat extractions: 1 MPa and 0.2 MPa
- Condenser pressure: 10 kPa
- Feedwater leaves each open FWH as saturated liquid at the extraction pressure

### Assumptions

- All turbines and pumps isentropic (given).
- No pressure drop in piping, boiler, or heat exchangers (given).
- Pump work computed as w_p = v_f(P_exit − P_inlet), incompressible liquid, v evaluated at the pump inlet.
- Main steam, reheat, and condenser conditions are identical to Case 1, so states 1, 2, 3, 6, and 7 carry over unchanged.
- Steam table: the states shared with Case 1 (15 MPa/600°C, 4 MPa saturation and 4 MPa/600°C superheat, 10 kPa saturation) use the values already established there. States at 1 MPa and 0.2 MPa are taken from a standard IAPWS-based steam table, cross-checked against the Case 1 table at the shared 4 MPa state (agreement within about 0.03%), since the exact page of your Keenan & Keyes edition covering those two pressures was not available to me. If your own table gives slightly different entries, the method and the resulting trends will still hold; only the last digit or two of each answer would shift.

### Cycle configuration

Main steam expands through the HP turbine from state 1 to state 2 (4 MPa). At state 2 a fraction m₁ is extracted to the highest-pressure open FWH; the rest is reheated to state 3 (4 MPa, 600°C) and enters the IP/LP turbine. A second extraction, m₂, is taken at state 4 (1 MPa) to the mid-pressure open FWH; a third, m₃, at state 5 (0.2 MPa) to the low-pressure open FWH. The remainder, (1 − m₁ − m₂ − m₃), continues to state 6 and condenses at state 7. Condensate is pumped up through the three feedwater heaters in sequence, low to high pressure, mixing with the corresponding extraction at each stage, before the boiler feed pump raises the fully recombined flow to the main steam pressure at state 14.

### a. State properties

| State | Location | P (MPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | Phase |
|---|---|---|---|---|---|---|
| 1 | Main steam / HP turbine inlet | 15 | 600 | 3582.30 | 6.6776 | superheated |
| 2 | HP turbine exit / extraction 1 / reheater inlet | 4 | 374.8 | 3153.20 | 6.6776 | superheated |
| 3 | Reheater exit / IP-LP turbine inlet | 4 | 600 | 3674.40 | 7.3688 | superheated |
| 4 | Extraction 2 | 1 | 370.1 | 3200.85 | 7.3688 | superheated |
| 5 | Extraction 3 | 0.2 | 169.3 | 2808.39 | 7.3688 | superheated |
| 6 | Turbine exhaust / condenser inlet | 0.01 | 45.81 (sat) | 2335.36 | 7.3688 | wet, x = 0.8958 |
| 7 | Condenser exit | 0.01 | 45.81 (sat) | 191.83 | 0.6493 | saturated liquid |
| 8 | Condensate pump exit | 0.2 | — | 192.02 | ≈0.6493 | compressed liquid |
| 9 | Low-pressure OFWH exit | 0.2 | 120.2 (sat) | 504.70 | 1.5302 | saturated liquid |
| 10 | Pump exit | 1 | — | 505.55 | ≈1.5302 | compressed liquid |
| 11 | Mid-pressure OFWH exit | 1 | 179.9 (sat) | 762.50 | 2.1381 | saturated liquid |
| 12 | Pump exit | 4 | — | 765.88 | ≈2.1381 | compressed liquid |
| 13 | High-pressure OFWH exit | 4 | 250.40 (sat) | 1087.31 | 2.7964 | saturated liquid |
| 14 | Boiler feed pump exit / boiler inlet | 15 | — | 1101.08 | ≈2.7964 | compressed liquid |

### State-property derivations

**States 1, 2, 3 — carried over from Case 1** (identical main steam and reheat conditions):
h₁ = 3582.30 kJ/kg, s₁ = 6.6776 kJ/kg·K
h₂ = 3153.20 kJ/kg, s₂ = 6.6776 kJ/kg·K (isentropic expansion 1→2 to 4 MPa)
h₃ = 3674.40 kJ/kg, s₃ = 7.3688 kJ/kg·K (reheat to 600°C at 4 MPa)

**State 4 — 1 MPa, isentropic from state 3 (s₄ = s₃ = 7.3688 kJ/kg·K)**
Saturated-vapor entropy at 1 MPa is s_g = 6.5850 kJ/kg·K; since s₄ > s_g, state 4 is superheated.

1 MPa superheated table:

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 350 | 3158.2 | 7.303 |
| 400 | 3264.5 | 7.467 |

Interpolating for s = 7.3688:
fraction = (7.3688 − 7.303)/(7.467 − 7.303) = 0.0658/0.164 = 0.4012
h₄ = 3158.2 + 0.4012(3264.5 − 3158.2) = 3158.2 + 42.65 = **3200.85 kJ/kg**
T₄ = 350 + 0.4012(50) = **370.1°C**

**State 5 — 0.2 MPa, isentropic from state 3 (s₅ = s₃ = 7.3688 kJ/kg·K)**
Saturated-vapor entropy at 0.2 MPa is s_g = 7.1269 kJ/kg·K; since s₅ > s_g, state 5 is superheated.

0.2 MPa superheated table:

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 150 | 2769.1 | 7.281 |
| 200 | 2870.7 | 7.508 |

Interpolating for s = 7.3688:
fraction = (7.3688 − 7.281)/(7.508 − 7.281) = 0.0878/0.227 = 0.3868
h₅ = 2769.1 + 0.3868(2870.7 − 2769.1) = 2769.1 + 39.29 = **2808.39 kJ/kg**
T₅ = 150 + 0.3868(50) = **169.3°C**

**State 6 — 10 kPa, same isentropic expansion line (s₆ = s₃ = 7.3688 kJ/kg·K)**
The extractions at states 4 and 5 remove mass without changing the specific state of the steam that continues expanding, so state 6 lies on the same s = 7.3688 line as Case 1's state 4: x = 0.8958, h₆ = 2335.36 kJ/kg (interpolation shown in the Case 1 solution).

**State 7 — condenser exit, saturated liquid at 10 kPa**
h₇ = 191.83 kJ/kg, v_f7 = 1.0102×10⁻³ m³/kg (same as Case 1)

**State 8 — condensate pump exit, 10 kPa → 0.2 MPa**
w_pA = v_f7(P₈ − P₇) = (1.0102×10⁻³)(200 − 10) = 0.192 kJ/kg
h₈ = h₇ + w_pA = 191.83 + 0.19 = **192.02 kJ/kg**

**State 9 — low-pressure OFWH exit, saturated liquid at 0.2 MPa**
h₉ = h_f@0.2MPa = **504.70 kJ/kg**, v_f9 = 1.061×10⁻³ m³/kg, T_sat = 120.2°C

**State 10 — pump exit, 0.2 MPa → 1 MPa**
w_pB = v_f9(P₁₀ − P₉) = (1.061×10⁻³)(1000 − 200) = 0.849 kJ/kg
h₁₀ = h₉ + w_pB = 504.70 + 0.85 = **505.55 kJ/kg**

**State 11 — mid-pressure OFWH exit, saturated liquid at 1 MPa**
h₁₁ = h_f@1MPa = **762.50 kJ/kg**, v_f11 = 1.127×10⁻³ m³/kg, T_sat = 179.9°C

**State 12 — pump exit, 1 MPa → 4 MPa**
w_pC = v_f11(P₁₂ − P₁₁) = (1.127×10⁻³)(4000 − 1000) = 3.38 kJ/kg
h₁₂ = h₁₁ + w_pC = 762.50 + 3.38 = **765.88 kJ/kg**

**State 13 — high-pressure OFWH exit, saturated liquid at 4 MPa**
h₁₃ = h_f@4MPa = **1087.31 kJ/kg** (same as Case 1 state 7)

**State 14 — boiler feed pump exit, 4 MPa → 15 MPa**
w_pD = v_f13(P₁₄ − P₁₃) = (1.2522×10⁻³)(15000 − 4000) = 13.77 kJ/kg
h₁₄ = h₁₃ + w_pD = 1087.31 + 13.77 = **1101.08 kJ/kg** (same as Case 1 state 8)

### b. Mass extraction fractions

Each open FWH mixes an extraction stream with the pumped feedwater stream and discharges saturated liquid at its own pressure; that discharge enthalpy is fixed by the table regardless of how the mass splits. Working from the highest-pressure heater down, each balance introduces exactly one new unknown.

**High-pressure heater (4 MPa):** receives m₁ kg at h₂ and (1 − m₁) kg at h₁₂; discharges the full 1 kg at h₁₃.

m₁h₂ + (1 − m₁)h₁₂ = h₁₃
m₁(h₂ − h₁₂) = h₁₃ − h₁₂
m₁ = (h₁₃ − h₁₂)/(h₂ − h₁₂) = (1087.31 − 765.88)/(3153.20 − 765.88) = 321.43/2387.32

**m₁ = 0.1346 kg per kg of main steam**

**Mid-pressure heater (1 MPa):** receives m₂ kg at h₄ and (1 − m₁ − m₂) kg at h₁₀; discharges (1 − m₁) kg at h₁₁.

m₂h₄ + (1 − m₁ − m₂)h₁₀ = (1 − m₁)h₁₁
m₂(h₄ − h₁₀) = (1 − m₁)(h₁₁ − h₁₀)
m₂ = (1 − m₁)(h₁₁ − h₁₀)/(h₄ − h₁₀) = (0.8654)(762.50 − 505.55)/(3200.85 − 505.55) = (0.8654)(256.95)/(2695.30) = 222.37/2695.30

**m₂ = 0.0825 kg per kg of main steam**

**Low-pressure heater (0.2 MPa):** receives m₃ kg at h₅ and (1 − m₁ − m₂ − m₃) kg at h₈; discharges (1 − m₁ − m₂) kg at h₉.

m₃h₅ + (1 − m₁ − m₂ − m₃)h₈ = (1 − m₁ − m₂)h₉
m₃(h₅ − h₈) = (1 − m₁ − m₂)(h₉ − h₈)
m₃ = (1 − m₁ − m₂)(h₉ − h₈)/(h₅ − h₈) = (0.7829)(504.70 − 192.02)/(2808.39 − 192.02) = (0.7829)(312.68)/(2616.37) = 244.80/2616.37

**m₃ = 0.0936 kg per kg of main steam**

Fraction reaching the condenser: 1 − m₁ − m₂ − m₃ = 1 − 0.1346 − 0.0825 − 0.0936 = **0.6893 kg**

### c. Total heat added, q_A

Boiler (state 14 to 1, full mass) plus reheater (state 2 to 3, on the (1 − m₁) fraction not extracted before reheat):

q_A = (h₁ − h₁₄) + (1 − m₁)(h₃ − h₂)
q_A = (3582.30 − 1101.08) + 0.8654(3674.40 − 3153.20)
q_A = 2481.22 + 0.8654(521.20)
q_A = 2481.22 + 451.05

**q_A = 2932.27 kJ/kg**

### d. Total heat rejected, q_R

Condenser, on the fraction that survives all three extractions:

q_R = (1 − m₁ − m₂ − m₃)(h₆ − h₇) = 0.6893(2335.36 − 191.83) = 0.6893(2143.53)

**q_R = 1477.54 kJ/kg**

### e. Total turbine work, w_T

Four expansion segments, each carrying the mass flow remaining after the extractions upstream of it:

w_T = (h₁ − h₂) + (1 − m₁)(h₃ − h₄) + (1 − m₁ − m₂)(h₄ − h₅) + (1 − m₁ − m₂ − m₃)(h₅ − h₆)

w_T = (3582.30 − 3153.20) + 0.8654(3674.40 − 3200.85) + 0.7829(3200.85 − 2808.39) + 0.6893(2808.39 − 2335.36)

w_T = 429.10 + 0.8654(473.55) + 0.7829(392.46) + 0.6893(473.03)

w_T = 429.10 + 409.81 + 307.26 + 326.06

**w_T = 1472.23 kJ/kg**

### f. Total pump work, w_P

Four pumps, each carrying only the mass flow that passes through it:

w_P = (1 − m₁ − m₂ − m₃)w_pA + (1 − m₁ − m₂)w_pB + (1 − m₁)w_pC + (1)w_pD

w_P = 0.6893(0.192) + 0.7829(0.849) + 0.8654(3.381) + 13.774

w_P = 0.132 + 0.664 + 2.927 + 13.774

**w_P = 17.50 kJ/kg**

### g. Net work, w_net

w_net = w_T − w_P = 1472.23 − 17.50

**w_net = 1454.73 kJ/kg**

Check: q_A − q_R = 2932.27 − 1477.54 = 1454.73 kJ/kg, matching w_net exactly — confirms the mass balance and the heat/work bookkeeping are consistent.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1454.73/2932.27

**η_th = 0.4961 = 49.61%**

Regenerating through three heaters instead of one raises the average temperature at which heat is added to the cycle, which is why this thermal efficiency (49.61%) is higher than Case 1's single-heater result (47.38%).

### i. Second law efficiency, η_II

Same Carnot reference as Case 1, since the main-steam and condenser conditions are unchanged: T_H = 600 + 273 = 873 K, T_L = 45.81 + 273 = 318.81 K.

η_Carnot = 1 − T_L/T_H = 1 − 318.81/873 = 0.6348 = 63.48%

η_II = η_th/η_Carnot = 0.4961/0.6348

**η_II = 0.7815 = 78.15%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 17.50/1472.23

**BWR = 0.0119 (1.19%)**

### k. Work ratio

Work Ratio = w_net/w_T = 1454.73/1472.23 = 1 − BWR

**Work Ratio = 0.9881**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4961

**Heat Rate = 7256.4 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1454.73

**SSC = 2.475 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction, HP heater | m₁ | 0.1346 |
| Extraction fraction, mid heater | m₂ | 0.0825 |
| Extraction fraction, low heater | m₃ | 0.0936 |
| Fraction to condenser | — | 0.6893 |
| Heat added | q_A | 2932.27 kJ/kg |
| Heat rejected | q_R | 1477.54 kJ/kg |
| Turbine work | w_T | 1472.23 kJ/kg |
| Pump work | w_P | 17.50 kJ/kg |
| Net work | w_net | 1454.73 kJ/kg |
| Thermal efficiency | η_th | 49.61% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 78.15% |
| Back work ratio | BWR | 0.0119 |
| Work ratio | — | 0.9881 |
| Heat rate | HR | 7256.4 kJ/kWh |
| Specific steam consumption | SSC | 2.475 kg/kWh |
