---
type: drill-set
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Geothermal and Combined Cycle Power Plants"
companion: "[[Geothermal and Combined Cycle - 2 Day Study Pack]]"
status: unread
board-subject: PIPE
tags:
  - ME414
  - geothermal
  - combined-cycle
  - drill
---
# Geothermal and Combined Cycle - Formula Drill Set

> [!abstract] How to use this
> - **One formula per question.** Every property is given, so you don't need the tables.
> - Write the **formula first**, then substitute, then the answer. Open the fold to check.
> - Each question takes **1 to 2 min**. Part 0 takes 5 min; each part after it takes about 15 to 25 min.
> - Mark a ✗ beside any you miss and redo only those tomorrow.
> - Symbols are defined in the symbol keys of the [[Geothermal and Combined Cycle - 2 Day Study Pack|study pack]] (Day 1 §2.5, Day 2 §2.3).

---

## Part 0. Write the formula from memory (5 min)

Cover the answers. Write each formula, then check.

> [!question]- G-a. Steam fraction after throttling
> $x_2 = (h_1 - h_{f2}) / h_{fg2}$

> [!question]- G-b. Steam flow and brine flow from the well-water flow
> $\dot m_s = x_2 * \dot m_g$
>
> $\dot m_b = (1 - x_2) * \dot m_g$

> [!question]- G-c. Isentropic exhaust quality and enthalpy
> $x_4 = (s_3 - s_{f4}) / s_{fg4}$
>
> $h_4 = h_{f4} + x_4 * h_{fg4}$

> [!question]- G-d. Actual turbine power
> $W_T' = \dot m_s * (h_3 - h_4) * e_t$

> [!question]- G-e. Power chain from the turbine to the generator terminals
> $BP = e_m * W_T'$
>
> $EP = e_g * BP$

> [!question]- G-f. Cooling-water flow
> $\dot m_w = \dot m_s * (h_4' - h_5) / [c_{pw} * (t_{w2} - t_{w1})]$

> [!question]- G-g. Geothermal thermal efficiency
> $e_{th}' = W_T' / (\dot m_g * h_1)$

> [!question]- C-a. HRSG mass ratio
> $\dot m_s / \dot m_a = (h_4 - h_5) / (h_A - h_D)$

> [!question]- C-b. Compressor and gas-turbine exit enthalpy with efficiencies
> $h_2 = h_1 + (h_{2s} - h_1) / e_C$
>
> $h_4 = h_3 - e_T * (h_3 - h_{4s})$

> [!question]- C-c. Pump work with efficiency
> $w_P = v_f * (P_D - P_C) / e_P$

> [!question]- C-d. Two cycles in series
> $e_{cc} = e_1 + e_2 - e_1 * e_2$

> [!question]- C-e. Mercury per kg of steam
> $m = h_{fg,steam} / (h_b - h_c)$

> [!question]- C-f. Utilization factor
> $\varepsilon_u = (W_{net} + Q_p) / Q_{in}$

---

## Part 1. Geothermal: flash and flows (5 questions)

> [!example] G1
> Well water $h_1 = 1200$ kJ/kg is flashed to a pressure where $h_f = 800$ and $h_{fg} = 2000$ kJ/kg. Find $x_2$.

> [!success]- Answer G1
> $x_2 = (h_1 - h_{f2}) / h_{fg2}$
>
> $x_2 = (1200 - 800) / 2000$
>
> $\boxed{x_2 = 0.20}$

> [!example] G2
> $\dot m_g = 300$ kg/s, $x_2 = 0.25$. Find the steam flow to the turbine.

> [!success]- Answer G2
> $\dot m_s = x_2 * \dot m_g$
>
> $\dot m_s = 0.25 * 300$
>
> $\boxed{\dot m_s = 75\ \text{kg/s}}$

> [!example] G3
> $\dot m_g = 250$ kg/s, $x_2 = 0.18$. Find the brine flow to the injection well.

> [!success]- Answer G3
> $\dot m_b = (1 - x_2) * \dot m_g$
>
> $\dot m_b = (1 - 0.18) * 250$
>
> $\boxed{\dot m_b = 205\ \text{kg/s}}$

> [!example] G4
> The turbine needs 40 kg/s of steam and $x_2 = 0.16$. How much well water is needed?

> [!success]- Answer G4
> $\dot m_g = \dot m_s / x_2$
>
> $\dot m_g = 40 / 0.16$
>
> $\boxed{\dot m_g = 250\ \text{kg/s}}$

> [!example] G5
> The condenser reads 700 mmHg vacuum; atmosphere is 760 mmHg. Find the absolute pressure in kPa.

> [!success]- Answer G5
> $P_{abs} = P_{atm} - P_{vac}$
>
> $P_{abs} = 760 - 700 = 60\ \text{mmHg}$
>
> $P_{abs} = 60 * (101.325 / 760)$
>
> $\boxed{P_{abs} = 8.0\ \text{kPa}}$

---

## Part 2. Geothermal: turbine and power (9 questions)

> [!example] G6
> $s_3 = 6.5$ kJ/kg·K. At the condenser pressure $s_f = 0.8$ and $s_{fg} = 7.2$ kJ/kg·K. Find $x_4$.

> [!success]- Answer G6
> $x_4 = (s_3 - s_{f4}) / s_{fg4}$
>
> $x_4 = (6.5 - 0.8) / 7.2$
>
> $\boxed{x_4 = 0.7917}$

> [!example] G7
> Using $x_4 = 0.7917$, with $h_f = 230$ and $h_{fg} = 2370$ kJ/kg, find $h_4$.

> [!success]- Answer G7
> $h_4 = h_{f4} + x_4 * h_{fg4}$
>
> $h_4 = 230 + 0.7917 * 2370$
>
> $\boxed{h_4 = 2106.33\ \text{kJ/kg}}$

> [!example] G8
> $\dot m_s = 50$ kg/s, $h_3 = 2780$, $h_4 = 2150$ kJ/kg. Find the ideal turbine power.

> [!success]- Answer G8
> $W_T = \dot m_s * (h_3 - h_4)$
>
> $W_T = 50 * (2780 - 2150)$
>
> $\boxed{W_T = 31{,}500\ \text{kW}}$

> [!example] G9
> Same as G8 with turbine efficiency 80 %. Find the actual turbine power.

> [!success]- Answer G9
> $W_T' = \dot m_s * (h_3 - h_4) * e_t$
>
> $W_T' = 50 * 630 * 0.80$
>
> $\boxed{W_T' = 25{,}200\ \text{kW}}$

> [!example] G10
> Same as G8 with turbine efficiency 80 %. Find the actual exhaust enthalpy $h_4'$.

> [!success]- Answer G10
> $h_4' = h_3 - e_t * (h_3 - h_4)$
>
> $h_4' = 2780 - 0.80 * 630$
>
> $\boxed{h_4' = 2276\ \text{kJ/kg}}$

> [!example] G11
> $h_3 = 2800$, ideal $h_4 = 2100$, actual $h_4' = 2300$ kJ/kg. Find the turbine efficiency.

> [!success]- Answer G11
> $e_t = (h_3 - h_4') / (h_3 - h_4)$
>
> $e_t = (2800 - 2300) / (2800 - 2100)$
>
> $\boxed{e_t = 71.4\ \%}$

> [!example] G12
> $W_T' = 20{,}000$ kW; mechanical loss is 2 % of the shaft power. Find the brake power.

> [!success]- Answer G12
> $e_m = 1 - 0.02 = 0.98$
>
> $BP = e_m * W_T'$
>
> $BP = 0.98 * 20{,}000$
>
> $\boxed{BP = 19{,}600\ \text{kW}}$

> [!example] G13
> $BP = 19{,}600$ kW, generator efficiency 96 %. Find the electric power.

> [!success]- Answer G13
> $EP = e_g * BP$
>
> $EP = 0.96 * 19{,}600$
>
> $\boxed{EP = 18{,}816\ \text{kW}}$

> [!example] G14
> The plant delivers $EP = 18{,}000$ kW; $e_m = 0.97$, $e_g = 0.95$. Find the turbine power.

> [!success]- Answer G14
> $W_T' = EP / (e_m * e_g)$
>
> $W_T' = 18{,}000 / (0.97 * 0.95)$
>
> $\boxed{W_T' = 19{,}533.4\ \text{kW}}$

---

## Part 3. Geothermal: wells, condenser, efficiency (5 questions)

> [!example] G15
> The plant needs 500 kg/s of well water; each well gives 70 kg/s. How many wells?

> [!success]- Answer G15
> $n = \dot m_g / \dot m_{well}$
>
> $n = 500 / 70 = 7.14$
>
> $\boxed{n = 8\ \text{wells}}$ (round up)

> [!example] G16
> $\dot m_s = 30$ kg/s, $h_4' = 2250$, condensate $h_5 = 200$ kJ/kg. Find the heat rejected.

> [!success]- Answer G16
> $Q_R = \dot m_s * (h_4' - h_5)$
>
> $Q_R = 30 * (2250 - 200)$
>
> $\boxed{Q_R = 61{,}500\ \text{kW}}$

> [!example] G17
> $Q_R = 61{,}500$ kW; the cooling water rises 8 °C; $c_{pw} = 4.187$ kJ/kg·°C. Find the cooling-water mass flow.

> [!success]- Answer G17
> $\dot m_w = Q_R / [c_{pw} * (t_{w2} - t_{w1})]$
>
> $\dot m_w = 61{,}500 / (4.187 * 8)$
>
> $\boxed{\dot m_w = 1836.04\ \text{kg/s}}$

> [!example] G18
> Convert $\dot m_w = 1836.04$ kg/s to a volume flow ($\rho_w = 1000$ kg/m³).

> [!success]- Answer G18
> $\dot V_w = \dot m_w / \rho_w$
>
> $\dot V_w = 1836.04 / 1000$
>
> $\boxed{\dot V_w = 1.836\ \text{m}^3/\text{s}}$

> [!example] G19
> $\dot m_g = 300$ kg/s, $h_1 = 1100$ kJ/kg, $W_T' = 20{,}000$ kW, $EP = 18{,}500$ kW. Find the thermal efficiency and the overall efficiency.

> [!success]- Answer G19
> $\dot m_g * h_1 = 300 * 1100 = 330{,}000\ \text{kW}$
>
> $e_{th}' = W_T' / (\dot m_g * h_1)$
>
> $e_{th}' = 20{,}000 / 330{,}000$
>
> $\boxed{e_{th}' = 6.06\ \%}$
>
> $e_{overall} = EP / (\dot m_g * h_1)$
>
> $e_{overall} = 18{,}500 / 330{,}000$
>
> $\boxed{e_{overall} = 5.61\ \%}$

---

## Part 4. Geothermal: binary plant (4 questions)

> [!example] G20
> 100 kg/s of geothermal water enters the heat exchanger with $h = 650$ kJ/kg and leaves with $h = 400$ kJ/kg. Find the heat input.

> [!success]- Answer G20
> $Q_{in} = \dot m_{geo} * (h_{w,in} - h_{w,out})$
>
> $Q_{in} = 100 * (650 - 400)$
>
> $\boxed{Q_{in} = 25{,}000\ \text{kW}}$

> [!example] G21
> $Q_{in} = 25{,}000$ kW. Working fluid: turbine inlet $h_1 = 760$, pump exit $h_4 = 280$ kJ/kg. Find the working-fluid flow.

> [!success]- Answer G21
> $\dot m_{wf} = Q_{in} / (h_1 - h_4)$
>
> $\dot m_{wf} = 25{,}000 / (760 - 280)$
>
> $\boxed{\dot m_{wf} = 52.08\ \text{kg/s}}$

> [!example] G22
> $\dot m_{wf} = 52.08$ kg/s; $h_1 = 760$, $h_2 = 690$, $h_3 = 280$, $h_4 = 286$ kJ/kg; fans take 15 % of the turbine output. Find the net power.

> [!success]- Answer G22
> $W_T = \dot m_{wf} * (h_1 - h_2) = 52.08 * 70 = 3645.6\ \text{kW}$
>
> $W_P = \dot m_{wf} * (h_4 - h_3) = 52.08 * 6 = 312.5\ \text{kW}$
>
> $W_{fan} = 0.15 * 3645.6 = 546.8\ \text{kW}$
>
> $W_{net} = W_T - W_P - W_{fan}$
>
> $W_{net} = 3645.6 - 312.5 - 546.8$
>
> $\boxed{W_{net} = 2786.3\ \text{kW}}$

> [!example] G23
> Using G20 and G22, find the binary-cycle efficiency.

> [!success]- Answer G23
> $e_{th} = W_{net} / Q_{in}$
>
> $e_{th} = 2786.3 / 25{,}000$
>
> $\boxed{e_{th} = 11.15\ \%}$

---

## Part 5. Combined cycle: gas side (7 questions)

> [!example] C1
> $P_{r1} = 1.386$, pressure ratio 10. Find $P_{r2}$ for the ideal compression.

> [!success]- Answer C1
> $P_{r2} = r_p * P_{r1}$
>
> $P_{r2} = 10 * 1.386$
>
> $\boxed{P_{r2} = 13.86}$

> [!example] C2
> $h_1 = 300$, $h_{2s} = 580$ kJ/kg, $e_C = 85\ \%$. Find the compressor work and $h_2$.

> [!success]- Answer C2
> $w_C = (h_{2s} - h_1) / e_C$
>
> $w_C = (580 - 300) / 0.85$
>
> $w_C = 329.41\ \text{kJ/kg}$
>
> $h_2 = h_1 + w_C = 300 + 329.41$
>
> $\boxed{h_2 = 629.41\ \text{kJ/kg}}$

> [!example] C3
> $h_3 = 1500$, $h_{4s} = 800$ kJ/kg, $e_T = 88\ \%$. Find $h_4$.

> [!success]- Answer C3
> $h_4 = h_3 - e_T * (h_3 - h_{4s})$
>
> $h_4 = 1500 - 0.88 * (1500 - 800)$
>
> $\boxed{h_4 = 884\ \text{kJ/kg}}$

> [!example] C4
> Using C2 and C3 ($h_1 = 300$, $h_2 = 629.41$, $h_3 = 1500$, $h_4 = 884$), find the net work per kg of air.

> [!success]- Answer C4
> $w_{net,gas} = (h_3 - h_4) - (h_2 - h_1)$
>
> $w_{net,gas} = (1500 - 884) - (629.41 - 300)$
>
> $\boxed{w_{net,gas} = 286.59\ \text{kJ/kg}}$

> [!example] C5
> Cold-air standard: $T_1 = 300$ K, $r_p = 10$, $k = 1.4$. Find $T_{2s}$.

> [!success]- Answer C5
> $T_{2s} = T_1 * r_p^{(k-1)/k}$
>
> $T_{2s} = 300 * 10^{0.2857}$
>
> $T_{2s} = 300 * 1.9307$
>
> $\boxed{T_{2s} = 579.21\ \text{K}}$

> [!example] C6
> $T_1 = 300$ K, $T_{2s} = 579.21$ K, $e_C = 85\ \%$. Find the actual $T_2$.

> [!success]- Answer C6
> $T_2 = T_1 + (T_{2s} - T_1) / e_C$
>
> $T_2 = 300 + (579.21 - 300) / 0.85$
>
> $\boxed{T_2 = 628.48\ \text{K}}$

> [!example] C7
> Cold-air standard: $T_3 = 1400$ K, $r_p = 10$, $k = 1.4$, $e_T = 88\ \%$. Find $T_{4s}$ and the actual $T_4$.

> [!success]- Answer C7
> $T_{4s} = T_3 / r_p^{(k-1)/k}$
>
> $T_{4s} = 1400 / 1.9307$
>
> $T_{4s} = 725.13\ \text{K}$
>
> $T_4 = T_3 - e_T * (T_3 - T_{4s})$
>
> $T_4 = 1400 - 0.88 * (1400 - 725.13)$
>
> $\boxed{T_4 = 806.11\ \text{K}}$

---

## Part 6. Combined cycle: steam side and link (6 questions)

> [!example] C8
> $v_f = 0.00101$ m³/kg; the pump raises water from 10 kPa to 8000 kPa; $e_P = 85\ \%$. Find the pump work.

> [!success]- Answer C8
> $w_P = v_f * (P_D - P_C) / e_P$
>
> $w_P = 0.00101 * (8000 - 10) / 0.85$
>
> $\boxed{w_P = 9.49\ \text{kJ/kg}}$

> [!example] C9
> $h_C = 191.81$ kJ/kg and $w_P = 9.49$ kJ/kg. Find $h_D$.

> [!success]- Answer C9
> $h_D = h_C + w_P$
>
> $h_D = 191.81 + 9.49$
>
> $\boxed{h_D = 201.30\ \text{kJ/kg}}$

> [!example] C10
> $h_A = 3400$, $h_{Bs} = 2150$ kJ/kg, $e_{ST} = 88\ \%$. Find the steam-turbine work.

> [!success]- Answer C10
> $w_{ST} = e_{ST} * (h_A - h_{Bs})$
>
> $w_{ST} = 0.88 * (3400 - 2150)$
>
> $\boxed{w_{ST} = 1100\ \text{kJ/kg}}$

> [!example] C11
> Gas enters the HRSG at $h_4 = 820$ and leaves at $h_5 = 420$ kJ/kg. Steam goes from $h_D = 200$ to $h_A = 3200$ kJ/kg. Find $\dot m_s / \dot m_a$.

> [!success]- Answer C11
> $\dot m_s / \dot m_a = (h_4 - h_5) / (h_A - h_D)$
>
> $\dot m_s / \dot m_a = (820 - 420) / (3200 - 200)$
>
> $\boxed{\dot m_s / \dot m_a = 0.13333}$

> [!example] C12
> Net output 50 MW; $w_{net,gas} = 300$ kJ/kg air; $w_{net,steam} = 1000$ kJ/kg steam; $\dot m_s / \dot m_a = 0.13333$. Find both flows.

> [!success]- Answer C12
> $W_{net} = \dot m_a * [w_{net,gas} + (\dot m_s / \dot m_a) * w_{net,steam}]$
>
> $50{,}000 = \dot m_a * [300 + 0.13333 * 1000]$
>
> $50{,}000 = \dot m_a * 433.33$
>
> $\boxed{\dot m_a = 115.39\ \text{kg/s}}$
>
> $\dot m_s = 0.13333 * 115.39$
>
> $\boxed{\dot m_s = 15.38\ \text{kg/s}}$

> [!example] C13
> For C12, $h_2 = 700$ and $h_3 = 1500$ kJ/kg. Find the heat input and the combined efficiency.

> [!success]- Answer C13
> $Q_{in} = \dot m_a * (h_3 - h_2)$
>
> $Q_{in} = 115.39 * (1500 - 700)$
>
> $Q_{in} = 92{,}312\ \text{kW}$
>
> $e_{cc} = W_{net} / Q_{in}$
>
> $e_{cc} = 50{,}000 / 92{,}312$
>
> $\boxed{e_{cc} = 54.2\ \%}$

---

## Part 7. Combined cycle: series, mercury, cogeneration (7 questions)

> [!example] C14
> Topping cycle 32 %, bottoming cycle 30 %, all rejected heat passed on. Find the combined efficiency.

> [!success]- Answer C14
> $e_{cc} = e_1 + e_2 - e_1 * e_2$
>
> $e_{cc} = 0.32 + 0.30 - 0.32 * 0.30$
>
> $\boxed{e_{cc} = 52.4\ \%}$

> [!example] C15
> Same cycles as C14, but the HRSG recovers only 80 % of the rejected heat ($e_{HR} = 0.80$). Find the combined efficiency.

> [!success]- Answer C15
> $e_{cc} = e_1 + e_2 * e_{HR} * (1 - e_1)$
>
> $e_{cc} = 0.32 + 0.30 * 0.80 * (1 - 0.32)$
>
> $\boxed{e_{cc} = 48.3\ \%}$
>
> ($e_{HR}$ = fraction of the topping cycle's rejected heat that the HRSG recovers.)

> [!example] C16
> Water's $h_{fg}$ at the boiler pressure is 1700 kJ/kg. Mercury leaves its turbine at $h_b = 270$ and its condenser at $h_c = 40$ kJ/kg. Find kg of mercury per kg of water.

> [!success]- Answer C16
> $m = h_{fg,steam} / (h_b - h_c)$
>
> $m = 1700 / (270 - 40)$
>
> $\boxed{m = 7.39\ \text{kg Hg/kg water}}$

> [!example] C17
> For C16 ($m = 7.3913$), mercury enters its boiler at $h_d = 40$ and leaves at $h_a = 360$ kJ/kg. The economizer adds 900 kJ and the superheater 400 kJ per kg of water. Find the total heat supplied per kg of water.

> [!success]- Answer C17
> $q_{in} = m * (h_a - h_d) + q_{econ} + q_{SH}$
>
> $q_{in} = 7.3913 * (360 - 40) + 900 + 400$
>
> $\boxed{q_{in} = 3665.2\ \text{kJ/kg water}}$

> [!example] C18
> A cogeneration plant: $W_{net} = 4000$ kW, $Q_p = 6000$ kW, $Q_{in} = 15{,}000$ kW. Find the utilization factor.

> [!success]- Answer C18
> $\varepsilon_u = (W_{net} + Q_p) / Q_{in}$
>
> $\varepsilon_u = (4000 + 6000) / 15{,}000$
>
> $\boxed{\varepsilon_u = 66.7\ \%}$

> [!example] C19
> Using the lesson's cogeneration split, a plant burns fuel at 20,000 kW. How much goes to electricity, useful heat, and waste?

> [!success]- Answer C19
> Electricity $= 0.33 * 20{,}000 = 6600\ \text{kW}$
>
> Heat $= 0.53 * 20{,}000 = 10{,}600\ \text{kW}$
>
> Waste $= 0.14 * 20{,}000 = 2800\ \text{kW}$

> [!example] C20
> 3 kg/s of extracted steam at $h = 2600$ kJ/kg leaves the process heater as liquid at $h = 250$ kJ/kg. Find the process heat.

> [!success]- Answer C20
> $Q_p = \dot m_p * (h_{in} - h_{out})$
>
> $Q_p = 3 * (2600 - 250)$
>
> $\boxed{Q_p = 7050\ \text{kW}}$

---

## Score tracker

| Part | Questions | Date 1 score | Date 2 score | Missed (redo) |
|---|---|---|---|---|
| 0. Recall | 13 | / 13 | / 13 | |
| 1. Flash and flows | 5 | / 5 | / 5 | |
| 2. Turbine and power | 9 | / 9 | / 9 | |
| 3. Wells, condenser, efficiency | 5 | / 5 | / 5 | |
| 4. Binary plant | 4 | / 4 | / 4 | |
| 5. Gas side | 7 | / 7 | / 7 | |
| 6. Steam side and link | 6 | / 6 | / 6 | |
| 7. Series, mercury, cogeneration | 7 | / 7 | / 7 | |

**When Parts 1 to 7 are all correct twice,** move on to the timed drills in the study pack (Drills 1-A to 2-C).
