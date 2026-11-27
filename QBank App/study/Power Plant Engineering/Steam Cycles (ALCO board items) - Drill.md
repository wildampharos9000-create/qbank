---
type: drill-set
generated: drill_to_md
drill: ppe-steam-cycles-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "ALCO Steam Cycles 1 to 33"
companion: "[[P4C.2 Steam Power Plant Layout, Circuits and Components]]"
board-subject: PIPE
tags:
  - drill
---
# Steam Cycles (ALCO board items) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.2 Steam Power Plant Layout, Circuits and Components]].

## Formulas from memory

> [!question]- SCF1. Quality after isentropic expansion
> $x_2 = (s_1 - s_f)/s_{fg}$, then $h_2 = h_f + x_2 h_{fg}$

> [!question]- SCF2. Pump work and feedwater enthalpy
> $W_P = v_f(P_4 - P_3)$, $h_4 = h_3 + W_P$ ($v$ in m³/kg, $P$ in kPa)

> [!question]- SCF3. Rankine cycle efficiency
> $\eta = \dfrac{(h_1 - h_2) - (h_4 - h_3)}{h_1 - h_4}$

> [!question]- SCF4. Reheat cycle: heat added and turbine work
> $Q_A = (h_1 - h_6) + (h_3 - h_2)$; $W_T = (h_1 - h_2) + (h_3 - h_4)$

> [!question]- SCF5. Stage efficiency, actual exit and reheat heat
> $h_{2a} = h_1 - \eta(h_1 - h_{2s})$; reheat heat uses $h_3 - h_{2a}$

> [!question]- SCF6. Fraction bled to an open feedwater heater
> $m = (h_6 - h_5)/(h_2 - h_5)$

> [!question]- SCF7. Work of a regenerative cycle with one open heater
> $W_T = (h_1 - h_2) + (1-m)(h_2 - h_3)$; $Q_A = h_1 - h_7$

> [!question]- SCF8. Cogeneration efficiency
> $\eta_{cog} = (W_T + Q_{process})/Q_A$

> [!question]- SCF9. Condenser cooling water
> $\dot m_w = \dot m_s(h_1 - h_2)/(c_p\Delta t)$

> [!question]- SCF10. Carnot efficiency between two saturation states
> $1 - T_L/T_H$ with absolute temperatures

> [!question]- SCF11. Boiler steam to fuel
> $\dot m_f = \dot m_s(h_1 - h_4)/(\eta_b Q_h)$


## Problems with fresh numbers

### SCA1

An ideal Rankine cycle has turbine inlet $h_1$ = 3240.5 kJ/kg and $s_1$ = 6.7 kJ/kg·K. Boiler pressure 4100 kPa, condenser pressure 100 kPa. At the condenser pressure: $s_f$ = 1.091, $s_{fg}$ = 6.0249, $h_f$ = 340.49, $h_{fg}$ = 2254.4, $v_f$ = 0.00103 m³/kg.

> [!question]- Part 1. Find the exhaust quality and enthalpy.
> **Hint**
>
> $x = (s_1 - s_f)/s_{fg}$
>
> **Work**
>
> $x_2 = 0.9310$; $h_2 = 2,439.27$ kJ/kg
>
> **Answer:** $x_2 = 0.9310$; $h_2 = 2,439.27$ kJ/kg

> [!question]- Part 2. Find the pump work.
> **Hint**
>
> $v_f(P_b - P_c)$
>
> **Work**
>
> $W_P = 4.120$ kJ/kg
>
> **Answer:** $W_P = 4.120$ kJ/kg

> [!question]- Part 3. Find the cycle efficiency.
> **Hint**
>
> net work over heat added
>
> **Work**
>
> $\eta = (801.23 - 4.120)/2,895.89 = 27.53$ %
>
> **Answer:** $η = 27.53$ %

### SCA2

A steam plant has 3 turbo-generators of 25 MW each. The average load factor is 0.8, the steam rate 5 kg/kWh, the boiler efficiency 0.8 and the fuel heating value 31150 kJ/kg. Throttle steam $h_1$ = 3200 kJ/kg and feedwater $h_4$ = 160 kJ/kg.

> [!question]- Part 1. Find the steam flow.
> **Hint**
>
> average load times steam rate
>
> **Work**
>
> $\text{Average load} = 60,000$ kW; $\dot m_s = 300,000$ kg/h
>
> **Answer:** $steam = 300,000$ kg/h

> [!question]- Part 2. Find the metric tons of fuel per 24 hours.
> **Hint**
>
> $\dot m_f = \dot m_s(h_1 - h_4)/(\eta_b Q_h)$
>
> **Work**
>
> $\dot m_f = 36,597$ kg/h; per day $878.3$ t
>
> **Answer:** $fuel = 878.3$ t/day

### SCA3

An ideal reheat cycle: $h_1$ = 3300, exit of the high-pressure turbine $h_2$ = 2950, reheated steam $h_3$ = 3548.5, exhaust $h_4$ = 2450, condensate $h_5$ = 191.83 kJ/kg. Pump work 10 kJ/kg.

> [!question]- Part 1. Find the heat added.
> **Hint**
>
> $(h_1 - h_6) + (h_3 - h_2)$ with $h_6 = h_5 + W_P$
>
> **Work**
>
> $h_6 = 201.83$; $Q_A = 3,696.67$ kJ/kg
>
> **Answer:** $Q_A = 3,696.67$ kJ/kg

> [!question]- Part 2. Find the cycle efficiency.
> **Hint**
>
> $(W_T - W_P)/Q_A$
>
> **Work**
>
> $W_T = 1,448.50$; $\eta = 38.91$ %
>
> **Answer:** $η = 38.91$ %

### SCA4

A reheat cycle has $h_1$ = 3434.1 kJ/kg; the high-pressure turbine isentropic exit is $h_{2s}$ = 2974.91. The reheated steam is $h_3$ = 3550, and the low-pressure isentropic exit is $h_{4s}$ = 2250. Each turbine has an engine efficiency of 0.8. Pump work 13.89 kJ/kg, condensate $h_5$ = 109.84 kJ/kg.

> [!question]- Part 1. Find the actual state returning to the reheater.
> **Hint**
>
> $h_{2a} = h_1 - \eta(h_1 - h_{2s})$
>
> **Work**
>
> $h_{2a} = 3,066.75$ kJ/kg
>
> **Answer:** $h_2a = 3,066.75$ kJ/kg

> [!question]- Part 2. Find the cycle efficiency (reheat heat from the actual state).
> **Hint**
>
> $Q_A = (h_1 - h_6) + (h_3 - h_{2a})$
>
> **Work**
>
> $W_T = 1,407.35$; $Q_A = 3,793.62$; $\eta = 36.73$ %
>
> **Answer:** $η = 36.73$ %

### SCA5

An ideal regenerative cycle with one open heater: $h_1$ = 3663.3, extraction state $h_2$ = 2900, exhaust $h_3$ = 2189.3, pump 1 outlet $h_5$ = 130.57, heater outlet (saturated liquid) $h_6$ = 908.79, boiler feed $h_7$ = 675.84 kJ/kg. Total pump work 8 kJ/kg.

> [!question]- Part 1. Find the fraction of steam bled to the heater.
> **Hint**
>
> $m = (h_6 - h_5)/(h_2 - h_5)$
>
> **Work**
>
> $m = 0.2810$
>
> **Answer:** $m = 0.2810$

> [!question]- Part 2. Find the cycle efficiency.
> **Hint**
>
> $W_T = (h_1 - h_2) + (1-m)(h_2 - h_3)$
>
> **Work**
>
> $W_T = 1,274.29$; $Q_A = 2,987.46$; $\eta = 42.39$ %
>
> **Answer:** $η = 42.39$ %

### SCA6

A steam plant exhausts to a heating system. Inlet $h_1$ = 3250 kJ/kg, isentropic exhaust $h_2$ = 2650, condensate returned $h_3$ = 250 kJ/kg. The turbine efficiency is 0.75, the heating system uses 0.85 of the energy it receives, the boiler efficiency is 0.8. Neglect pump work.

> [!question]- Part 1. Find the turbine work and process heat.
> **Hint**
>
> $W_T = \eta_T(h_1 - h_2)$; $Q_R = \eta_p(h_2 - h_3)$
>
> **Work**
>
> $W_T = 450.00$; $Q_R = 2,040.00$ kJ/kg
>
> **Answer:** $W_T = 450.00$ kJ/kg; $Q_R = 2,040.00$ kJ/kg

> [!question]- Part 2. Find the cogeneration efficiency.
> **Hint**
>
> $(W_T + Q_R)/Q_A$ with $Q_A = (h_1 - h_3)/\eta_b$
>
> **Work**
>
> $Q_A = 3,750.00$; $\eta = 66.40$ %
>
> **Answer:** $η = 66.40$ %

### SCA7

A condenser receives 8 kg/s of steam at 2600 kJ/kg and discharges condensate at 150 kJ/kg. Cooling water enters at 12 °C and rises by 11 °C ($c_p$ = 4.187 kJ/kg·K).

> [!question]- Part 1. Find the cooling water flow.
> **Hint**
>
> heat released by steam equals heat taken by water
>
> **Work**
>
> $\dot m_w = 8(2600 - 150)/(4.187\times11) = 425.6$ kg/s
>
> **Answer:** $m_w = 425.6$ kg/s

### SCA8

An adiabatic feed pump delivers saturated liquid ($v_f$ = 0.0011 m³/kg) from 900 kPa to 10000 kPa. The power supplied to the pump is 60 kW.

> [!question]- Part 1. Find the mass flow rate.
> **Hint**
>
> $\dot m = \dot W/[v_f(P_2 - P_1)]$
>
> **Work**
>
> $\Delta h = 10.010$ kJ/kg; $\dot m = 5.99$ kg/s
>
> **Answer:** $m = 5.994$ kg/s


## Terms

> [!question]- SCT1. Cycle efficiency, net or gross?
> Net subtracts the pump work (or the auxiliary power in a plant item).

> [!question]- SCT2. Regenerative cycle
> Feedwater heated by steam bled from the turbine.

> [!question]- SCT3. Reheat
> Steam returned to the boiler after part of its expansion, then expanded again.

> [!question]- SCT4. Cogeneration
> Power and process heat from the same steam.

> [!question]- SCT5. Open feedwater heater
> Bled steam mixes directly with feedwater; leaves as saturated liquid.

> [!question]- SCT6. Effectiveness of a process (ALCO No. 17)
> Work done over work done plus lost work, with lost work $T_0(s_2 - s_1)$ (ALCO takes $T_0$ = 15 °C).

> [!question]- SCT7. Back pressure turbine
> Exhausts at a pressure above the condenser pressure, to a process.

> [!question]- SCT8. Supercritical boiler
> Pressure above 22.06 MPa; no drum.


## Theory check

> [!question]- SCQ1. Does the reheater use the isentropic or the actual high-pressure exit?
> The actual exit when a stage efficiency is given.

> [!question]- SCQ2. What if $x_2$ comes out above 1?
> The state is superheated; read $h$ from the superheat table.

> [!question]- SCQ3. Short tons or metric tons?
> ALCO No. 8 uses 907 kg; check which the choices match.

> [!question]- SCQ4. Why does the boiler efficiency in ALCO No. 8 not matter?
> The station efficiency uses the fuel heat, so the boiler efficiency is a distractor.

> [!question]- SCQ5. Heat rejected in the condenser, per kg
> $h_2 - h_3$; with flow, $\dot m(h_2 - h_3)$.

> [!question]- SCQ6. Why is pump work small?
> Liquid is nearly incompressible: $v\,\Delta P$ is under 1 % of the turbine work.
