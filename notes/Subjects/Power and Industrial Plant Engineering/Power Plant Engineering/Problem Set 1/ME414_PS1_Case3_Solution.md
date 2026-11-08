# ME 414 Power Plant Engineering — Problem Set 1
## Case 3: Three Open Feedwater Heaters, Late Extraction

### Given

- Main steam: 15 MPa, 600°C
- All steam goes to the reheater at 4 MPa (no extraction before reheat), reheated to 600°C
- Post-reheat extractions: 2 MPa, 0.5 MPa, and 0.1 MPa
- Condenser pressure: 10 kPa
- Feedwater leaves each open FWH as saturated liquid at the extraction pressure

### Assumptions

- All turbines and pumps isentropic; no pressure drop in piping, boiler, or heat exchangers (given).
- Pump work: w_p = v_f(P_exit − P_inlet), v evaluated at the pump inlet.
- Because no steam is pulled off before the reheater, the full 1 kg passes through both the boiler and the reheater — unlike Case 2, the reheat term in q_A carries no extraction-fraction weight.
- States 1, 2, 3, 7, 8 are identical to Case 1/2 (same main steam, reheat, and condenser conditions) and are carried over directly.
- Steam table: shared states use the values already established in Case 1. The three new extraction pressures (2 MPa, 0.5 MPa, 0.1 MPa) are read from the same standard IAPWS-based table used for Case 2, which tracked your book within about 0.03% at the states already checked. The 0.5 MPa saturated-liquid line wasn't listed directly in that table's pressure grid, so h_f, s_f, and v_f there are taken from the standard reference value at 0.5 MPa (consistent with the table's own saturated-vapor entry at that pressure, which did match).

### Cycle configuration

Main steam expands through the HP turbine from state 1 to state 2 (4 MPa) with no extraction. The full flow is reheated to state 3 (4 MPa, 600°C) and enters the IP/LP turbine. Three extractions follow along the same expansion line: m₁ at state 4 (2 MPa) to the highest-pressure open FWH, m₂ at state 5 (0.5 MPa) to the mid-pressure heater, m₃ at state 6 (0.1 MPa) to the low-pressure heater. The remainder, (1 − m₁ − m₂ − m₃), continues to state 7 and condenses at state 8. Condensate is pumped up through the three heaters in sequence, low to high pressure, mixing with the corresponding extraction at each stage; the full 1 kg is reunited at the highest-pressure heater (state 14) before the boiler feed pump raises it to the main steam pressure at state 15.

### a. State properties

| State | Location | P (MPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | Phase |
|---|---|---|---|---|---|---|
| 1 | Main steam / HP turbine inlet | 15 | 600 | 3582.30 | 6.6776 | superheated |
| 2 | HP turbine exit / reheater inlet | 4 | 374.8 | 3153.20 | 6.6776 | superheated |
| 3 | Reheater exit / IP-LP turbine inlet | 4 | 600 | 3674.40 | 7.3688 | superheated |
| 4 | Extraction 1 | 2 | 477.8 | 3419.42 | 7.3688 | superheated |
| 5 | Extraction 2 | 0.5 | 275.6 | 3014.06 | 7.3688 | superheated |
| 6 | Extraction 3 | 0.1 | 101.5 | 2678.90 | 7.3688 | superheated (barely — only ≈1.9°C above T_sat) |
| 7 | Turbine exhaust / condenser inlet | 0.01 | 45.81 (sat) | 2335.36 | 7.3688 | wet, x = 0.8958 |
| 8 | Condenser exit | 0.01 | 45.81 (sat) | 191.83 | 0.6493 | saturated liquid |
| 9 | Condensate pump exit | 0.1 | — | 191.92 | ≈0.6493 | compressed liquid |
| 10 | Low-pressure OFWH exit | 0.1 | 99.6 (sat) | 417.50 | 1.3028 | saturated liquid |
| 11 | Pump exit | 0.5 | — | 417.92 | ≈1.3028 | compressed liquid |
| 12 | Mid-pressure OFWH exit | 0.5 | 151.8 (sat) | 640.23 | 1.8607 | saturated liquid |
| 13 | Pump exit | 2 | — | 641.87 | ≈1.8607 | compressed liquid |
| 14 | High-pressure OFWH exit | 2 | 212.4 (sat) | 908.50 | 2.4468 | saturated liquid |
| 15 | Boiler feed pump exit / boiler inlet | 15 | — | 923.80 | ≈2.4468 | compressed liquid |

### State-property derivations

**States 1, 2, 3 — carried over** (identical main steam and reheat conditions to Case 1/2):
h₁ = 3582.30 kJ/kg, s₁ = 6.6776 kJ/kg·K
h₂ = 3153.20 kJ/kg, s₂ = 6.6776 kJ/kg·K
h₃ = 3674.40 kJ/kg, s₃ = 7.3688 kJ/kg·K

**State 4 — 2 MPa, isentropic from state 3 (s₄ = s₃ = 7.3688 kJ/kg·K)**

2 MPa superheated table:

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 450 | 3358.2 | 7.287 |
| 500 | 3468.2 | 7.434 |

fraction = (7.3688 − 7.287)/(7.434 − 7.287) = 0.0818/0.147 = 0.5565
h₄ = 3358.2 + 0.5565(3468.2 − 3358.2) = 3358.2 + 61.22 = **3419.42 kJ/kg**
T₄ = 450 + 0.5565(50) = **477.8°C**

**State 5 — 0.5 MPa, isentropic from state 3 (s₅ = s₃ = 7.3688 kJ/kg·K)**

0.5 MPa superheated table:

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 250 | 2961.0 | 7.272 |
| 300 | 3064.6 | 7.461 |

fraction = (7.3688 − 7.272)/(7.461 − 7.272) = 0.0968/0.189 = 0.5122
h₅ = 2961.0 + 0.5122(3064.6 − 2961.0) = 2961.0 + 53.06 = **3014.06 kJ/kg**
T₅ = 250 + 0.5122(50) = **275.6°C**

**State 6 — 0.1 MPa, isentropic from state 3 (s₆ = s₃ = 7.3688 kJ/kg·K)**

Saturated-vapor entropy at 0.1 MPa is s_g = 7.3588 kJ/kg·K — only 0.010 kJ/kg·K below s₆, so this state sits just barely on the superheated side of the dome.

0.1 MPa superheated table:

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 100 | 2675.8 | 7.361 |
| 150 | 2776.6 | 7.615 |

fraction = (7.3688 − 7.361)/(7.615 − 7.361) = 0.0078/0.254 = 0.0307
h₆ = 2675.8 + 0.0307(2776.6 − 2675.8) = 2675.8 + 3.09 = **2678.90 kJ/kg**
T₆ = 100 + 0.0307(50) = **101.5°C** (T_sat at 0.1 MPa is 99.6°C, so this is about 1.9°C of superheat)

**State 7 — 10 kPa, same isentropic expansion line (s₇ = s₃ = 7.3688 kJ/kg·K)**
Identical to Case 1's state 4: x = 0.8958, h₇ = 2335.36 kJ/kg.

**State 8 — condenser exit, saturated liquid at 10 kPa**
h₈ = 191.83 kJ/kg, v_f8 = 1.0102×10⁻³ m³/kg (same as Case 1)

**State 9 — condensate pump exit, 10 kPa → 0.1 MPa**
w_pA = v_f8(P₉ − P₈) = (1.0102×10⁻³)(100 − 10) = 0.091 kJ/kg
h₉ = 191.83 + 0.09 = **191.92 kJ/kg**

**State 10 — low-pressure OFWH exit, saturated liquid at 0.1 MPa**
h₁₀ = h_f@0.1MPa = **417.50 kJ/kg**, v_f10 = 1.043×10⁻³ m³/kg, T_sat = 99.6°C

**State 11 — pump exit, 0.1 MPa → 0.5 MPa**
w_pB = v_f10(P₁₁ − P₁₀) = (1.043×10⁻³)(500 − 100) = 0.417 kJ/kg
h₁₁ = 417.50 + 0.42 = **417.92 kJ/kg**

**State 12 — mid-pressure OFWH exit, saturated liquid at 0.5 MPa**
h₁₂ = h_f@0.5MPa = **640.23 kJ/kg**, v_f12 = 1.093×10⁻³ m³/kg, T_sat = 151.8°C

**State 13 — pump exit, 0.5 MPa → 2 MPa**
w_pC = v_f12(P₁₃ − P₁₂) = (1.093×10⁻³)(2000 − 500) = 1.64 kJ/kg
h₁₃ = 640.23 + 1.64 = **641.87 kJ/kg**

**State 14 — high-pressure OFWH exit, saturated liquid at 2 MPa**
h₁₄ = h_f@2MPa = **908.50 kJ/kg**, v_f14 = 1.177×10⁻³ m³/kg, T_sat = 212.4°C

**State 15 — boiler feed pump exit, 2 MPa → 15 MPa**
w_pD = v_f14(P₁₅ − P₁₄) = (1.177×10⁻³)(15000 − 2000) = 15.30 kJ/kg
h₁₅ = 908.50 + 15.30 = **923.80 kJ/kg**

### b. Mass extraction fractions

Same top-down logic as Case 2: each heater's discharge enthalpy is fixed by the saturation table, so solving from the heater nearest the boiler down leaves exactly one unknown at each step.

**High-pressure heater (2 MPa):** receives m₁ kg at h₄ and (1 − m₁) kg at h₁₃; discharges the full 1 kg at h₁₄.

m₁h₄ + (1 − m₁)h₁₃ = h₁₄
m₁ = (h₁₄ − h₁₃)/(h₄ − h₁₃) = (908.50 − 641.87)/(3419.42 − 641.87) = 266.63/2777.55

**m₁ = 0.0960 kg per kg of main steam**

**Mid-pressure heater (0.5 MPa):** receives m₂ kg at h₅ and (1 − m₁ − m₂) kg at h₁₁; discharges (1 − m₁) kg at h₁₂.

m₂ = (1 − m₁)(h₁₂ − h₁₁)/(h₅ − h₁₁) = (0.9040)(640.23 − 417.92)/(3014.06 − 417.92) = (0.9040)(222.31)/(2596.14) = 200.97/2596.14

**m₂ = 0.0774 kg per kg of main steam**

**Low-pressure heater (0.1 MPa):** receives m₃ kg at h₆ and (1 − m₁ − m₂ − m₃) kg at h₉; discharges (1 − m₁ − m₂) kg at h₁₀.

m₃ = (1 − m₁ − m₂)(h₁₀ − h₉)/(h₆ − h₉) = (0.8266)(417.50 − 191.92)/(2678.90 − 191.92) = (0.8266)(225.58)/(2486.98) = 186.46/2486.98

**m₃ = 0.0750 kg per kg of main steam**

Fraction reaching the condenser: 1 − m₁ − m₂ − m₃ = 1 − 0.0960 − 0.0774 − 0.0750 = **0.7516 kg**

### c. Total heat added, q_A

Full mass through both the boiler and the reheater (no extraction occurs before reheat in this case):

q_A = (h₁ − h₁₅) + (h₃ − h₂)
q_A = (3582.30 − 923.80) + (3674.40 − 3153.20)
q_A = 2658.50 + 521.20

**q_A = 3179.70 kJ/kg**

### d. Total heat rejected, q_R

q_R = (1 − m₁ − m₂ − m₃)(h₇ − h₈) = 0.7516(2335.36 − 191.83) = 0.7516(2143.53)

**q_R = 1611.08 kJ/kg**

### e. Total turbine work, w_T

Five expansion segments — HP turbine, the reheat-to-first-extraction segment (still full mass), and three progressively lighter segments after each extraction:

w_T = (h₁ − h₂) + (h₃ − h₄) + (1 − m₁)(h₄ − h₅) + (1 − m₁ − m₂)(h₅ − h₆) + (1 − m₁ − m₂ − m₃)(h₆ − h₇)

w_T = 429.10 + 254.98 + 0.9040(405.36) + 0.8266(335.16) + 0.7516(343.54)

w_T = 429.10 + 254.98 + 366.45 + 277.04 + 258.20

**w_T = 1585.77 kJ/kg**

### f. Total pump work, w_P

w_P = (1 − m₁ − m₂ − m₃)w_pA + (1 − m₁ − m₂)w_pB + (1 − m₁)w_pC + (1)w_pD

w_P = 0.7516(0.091) + 0.8266(0.417) + 0.9040(1.640) + 15.301

w_P = 0.068 + 0.345 + 1.482 + 15.301

**w_P = 17.20 kJ/kg**

### g. Net work, w_net

w_net = w_T − w_P = 1585.77 − 17.20

**w_net = 1568.57 kJ/kg**

Check: q_A − q_R = 3179.70 − 1611.08 = 1568.62 kJ/kg, within 0.05 kJ/kg of w_net — consistent within table-interpolation rounding.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1568.57/3179.70

**η_th = 0.4933 = 49.33%**

Close to Case 2's 49.61%, slightly lower here because pulling the first extraction after reheat (rather than before it, as in Case 2) sends less steam through the reheater at full mass advantage — the choice of extraction pressures also plays a role, but the two designs land in the same neighborhood because both use three regenerative stages.

### i. Second law efficiency, η_II

Same Carnot reference: T_H = 873 K, T_L = 318.81 K, η_Carnot = 63.48% (unchanged from Case 1/2, since main-steam and condenser conditions are the same).

η_II = η_th/η_Carnot = 0.4933/0.6348

**η_II = 0.7771 = 77.71%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 17.20/1585.77

**BWR = 0.0108 (1.08%)**

### k. Work ratio

Work Ratio = w_net/w_T = 1568.57/1585.77 = 1 − BWR

**Work Ratio = 0.9892**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4933

**Heat Rate = 7297.6 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1568.57

**SSC = 2.295 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction, HP heater (2 MPa) | m₁ | 0.0960 |
| Extraction fraction, mid heater (0.5 MPa) | m₂ | 0.0774 |
| Extraction fraction, low heater (0.1 MPa) | m₃ | 0.0750 |
| Fraction to condenser | — | 0.7516 |
| Heat added | q_A | 3179.70 kJ/kg |
| Heat rejected | q_R | 1611.08 kJ/kg |
| Turbine work | w_T | 1585.77 kJ/kg |
| Pump work | w_P | 17.20 kJ/kg |
| Net work | w_net | 1568.57 kJ/kg |
| Thermal efficiency | η_th | 49.33% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 77.71% |
| Back work ratio | BWR | 0.0108 |
| Work ratio | — | 0.9892 |
| Heat rate | HR | 7297.6 kJ/kWh |
| Specific steam consumption | SSC | 2.295 kg/kWh |
