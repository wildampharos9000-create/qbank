# ME 414 Power Plant Engineering — Problem Set 1
## Case 1: Single Open Feedwater Heater

### Cycle configuration

Main steam enters the HP turbine at state 1 (15 MPa, 600°C) and expands isentropically to 4 MPa, state 2. At state 2 a fraction *m* of the flow is extracted and routed to an open feedwater heater (OFWH). The remaining fraction (1 − *m*) passes to the reheater, where it is heated at constant pressure back to 600°C, state 3, then expands isentropically through the LP turbine to the condenser pressure of 10 kPa, state 4. The exhaust condenses to saturated liquid, state 5, and a condensate pump raises its pressure to 4 MPa, state 6. Streams 2 and 6 mix in the OFWH; because feedwater leaves an open heater as saturated liquid at the extraction pressure, the mixture leaves as saturated liquid at 4 MPa, state 7. A boiler feed pump raises this to the main steam pressure, state 8, closing the cycle back to state 1.

### a. State properties

| State | Location | P (MPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | Phase |
|---|---|---|---|---|---|---|
| 1 | HP turbine inlet | 15 | 600 | 3582.30 | 6.6776 | superheated |
| 2 | HP turbine exit / extraction / reheater inlet | 4 | 374.8 | 3153.20 | 6.6776 | superheated |
| 3 | Reheater exit / LP turbine inlet | 4 | 600 | 3674.40 | 7.3688 | superheated |
| 4 | LP turbine exit / condenser inlet | 0.01 | 45.81 (sat) | 2335.36 | 7.3688 | wet, x = 0.8958 |
| 5 | Condenser exit | 0.01 | 45.81 (sat) | 191.83 | 0.6493 | saturated liquid |
| 6 | Condensate pump exit / OFWH inlet | 4 | — | 195.86 | ≈0.6493 | compressed liquid |
| 7 | OFWH exit / boiler feed pump inlet | 4 | 250.40 (sat) | 1087.31 | — | saturated liquid |
| 8 | Boiler feed pump exit / boiler inlet | 15 | — | 1101.08 | — | compressed liquid |

States 2 and 4 are fixed by isentropic expansion (s = s of the upstream turbine inlet) and located in the superheated table (state 2) or by quality interpolation between sf and sg (state 4). States 6 and 8 follow from the pump relation, incompressible liquid: h_exit = h_inlet + v(P_exit − P_inlet).

### b. Mass extraction fraction

Energy balance on the OFWH, adiabatic, no work:

m·h₂ + (1 − m)·h₆ = h₇

m = (h₇ − h₆)/(h₂ − h₆) = (1087.31 − 195.86)/(3153.20 − 195.86) = 891.45/2957.34

**m = 0.3014 kg per kg of main steam** (1 − m = 0.6986 kg continues to the reheater, LP turbine, and condenser)

### c. Total heat added, q_A

Two additions: boiler (state 8 to state 1) and reheater (state 2 to state 3, on the (1 − m) fraction only).

q_A = (h₁ − h₈) + (1 − m)(h₃ − h₂)
q_A = (3582.30 − 1101.08) + 0.6986(3674.40 − 3153.20)
q_A = 2481.22 + 364.11

**q_A = 2845.33 kJ/kg**

### d. Total heat rejected, q_R

Condenser, on the (1 − m) fraction that reaches state 4:

q_R = (1 − m)(h₄ − h₅) = 0.6986(2335.36 − 191.83) = 0.6986(2143.53)

**q_R = 1497.47 kJ/kg**

### e. Total turbine work, w_T

HP turbine (full mass) plus LP turbine ((1 − m) fraction):

w_T = (h₁ − h₂) + (1 − m)(h₃ − h₄)
w_T = (3582.30 − 3153.20) + 0.6986(3674.40 − 2335.36)
w_T = 429.10 + 935.45

**w_T = 1364.55 kJ/kg**

### f. Total pump work, w_P

Condensate pump acts on (1 − m) only; boiler feed pump acts on the full 1 kg:

w_P1 = v₅(P₆ − P₅) = (1.0102×10⁻³)(4000 − 10) = 4.03 kJ/kg
w_P2 = v₇(P₈ − P₇) = (1.2522×10⁻³)(15000 − 4000) = 13.77 kJ/kg

w_P = (1 − m)w_P1 + w_P2 = 0.6986(4.03) + 13.77 = 2.82 + 13.77

**w_P = 16.59 kJ/kg**

### g. Net work, w_net

w_net = w_T − w_P = 1364.55 − 16.59

**w_net = 1347.96 kJ/kg**

Check: q_A − q_R = 2845.33 − 1497.47 = 1347.86 kJ/kg, within 0.1 kJ/kg of w_net above. The small gap is rounding carried through the table interpolations, not an error in the energy balance.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1347.96/2845.33

**η_th = 0.4738 = 47.38%**

### i. Second law efficiency, η_II

Carnot reference: T_H taken at the reheat/main-steam temperature, 600°C = 873 K; T_L at the condenser saturation temperature, 45.81°C = 318.81 K.

η_Carnot = 1 − T_L/T_H = 1 − 318.81/873 = 0.6348 = 63.48%

η_II = η_th/η_Carnot = 0.4738/0.6348

**η_II = 0.7463 = 74.63%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 16.59/1364.55

**BWR = 0.0122 (1.22%)**

### k. Work ratio

Work Ratio = w_net/w_T = 1347.96/1364.55 = 1 − BWR

**Work Ratio = 0.9878**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4738

**Heat Rate = 7599.6 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1347.96

**SSC = 2.671 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction | m | 0.3014 |
| Heat added | q_A | 2845.33 kJ/kg |
| Heat rejected | q_R | 1497.47 kJ/kg |
| Turbine work | w_T | 1364.55 kJ/kg |
| Pump work | w_P | 16.59 kJ/kg |
| Net work | w_net | 1347.96 kJ/kg |
| Thermal efficiency | η_th | 47.38% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 74.63% |
| Back work ratio | BWR | 0.0122 |
| Work ratio | — | 0.9878 |
| Heat rate | HR | 7599.6 kJ/kWh |
| Specific steam consumption | SSC | 2.671 kg/kWh |
