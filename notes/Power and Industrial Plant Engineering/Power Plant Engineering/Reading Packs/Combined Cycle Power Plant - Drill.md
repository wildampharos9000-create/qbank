---
type: drill-set
generated: drill_to_md
drill: combined-cycle
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "Lesson 8.0"
companion: "[[Combined Cycle Power Plant - Reviewer]]"
board-subject: PIPE
tags:
  - drill
---
# Combined Cycle Power Plant - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Combined Cycle Power Plant - Reviewer]].

## Formulas from memory

> [!question]- C-a. HRSG mass ratio $\dot m_s/\dot m_a$.
> $\dot m_s/\dot m_a = (h_4 - h_5)/(h_A - h_D)$

> [!question]- C-b. Compressor and gas-turbine exit enthalpy with efficiencies.
> $h_2 = h_1 + (h_{2s} - h_1)/e_C$
>
> $h_4 = h_3 - e_T(h_3 - h_{4s})$

> [!question]- C-c. Pump work with efficiency.
> $w_P = v_f(P_D - P_C)/e_P$

> [!question]- C-d. Two cycles in series (all rejected heat passed on).
> $e_{cc} = e_1 + e_2 - e_1 e_2$

> [!question]- C-e. Mercury circulated per kg of steam.
> $m = h_{fg,steam}/(h_b - h_c)$

> [!question]- C-f. Utilization factor of a cogeneration plant.
> $\varepsilon_u = (W_{net} + Q_p)/Q_{in}$

> [!question]- C-g. Combined-cycle net power and efficiency.
> $W_{net} = \dot m_a w_{net,gas} + \dot m_s w_{net,steam}$
>
> $e_{cc} = W_{net}/[\dot m_a(h_3 - h_2)]$ (heat from outside only)

> [!question]- C-h. Relative-pressure rule for the air table.
> $P_{r2} = r_p P_{r1}$ (compressor, up); $P_{r4} = P_{r3}/r_p$ (turbine, down)


## Gas side

### C1

$P_{r1} = 1.386$, pressure ratio 10.

> [!question]- Part 1. Find $P_{r2}$ for the ideal compression.
> **Hint**
>
> $P_{r2} = r_p P_{r1}$
>
> **Work**
>
> $P_{r2} = 10 \times 1.386 = 13.86$
>
> **Answer:** $P_{r2} = 13.86$

### C2

$h_1 = 300$, $h_{2s} = 580$ kJ/kg, $e_C = 85\ \%$.

> [!question]- Part 1. Find the compressor work and $h_2$.
> **Hint**
>
> $w_C = (h_{2s} - h_1)/e_C$; $h_2 = h_1 + w_C$
>
> **Work**
>
> $w_C = 280/0.85 = 329.41$ kJ/kg
>
> $h_2 = 629.41$ kJ/kg
>
> **Answer:** $w_C = 329.411765$ kJ/kg; $h_2 = 629.411765$ kJ/kg

### C3

$h_3 = 1500$, $h_{4s} = 800$ kJ/kg, $e_T = 88\ \%$.

> [!question]- Part 1. Find $h_4$.
> **Hint**
>
> $h_4 = h_3 - e_T(h_3 - h_{4s})$
>
> **Work**
>
> $h_4 = 1500 - 0.88 \times 700 = 884$ kJ/kg
>
> **Answer:** $h_4 = 884$ kJ/kg

### C4

$h_1 = 300$, $h_2 = 629.41$, $h_3 = 1500$, $h_4 = 884$ kJ/kg.

> [!question]- Part 1. Find the net work per kg of air.
> **Hint**
>
> $w_{net} = (h_3 - h_4) - (h_2 - h_1)$
>
> **Work**
>
> $w_{net} = 616 - 329.41 = 286.59$ kJ/kg
>
> **Answer:** $w_{net,gas} = 286.59$ kJ/kg

### C5

Cold-air standard: $T_1 = 300$ K, $r_p = 10$, $k = 1.4$.

> [!question]- Part 1. Find $T_{2s}$.
> **Hint**
>
> $T_{2s} = T_1 r_p^{(k-1)/k}$
>
> **Work**
>
> $10^{0.2857} = 1.9307$
>
> $T_{2s} = 579.21$ K
>
> **Answer:** $T_{2s} = 579.209319$ K

### C6

$T_1 = 300$ K, $T_{2s} = 579.21$ K, $e_C = 85\ \%$.

> [!question]- Part 1. Find the actual $T_2$.
> **Hint**
>
> $T_2 = T_1 + (T_{2s} - T_1)/e_C$
>
> **Work**
>
> $T_2 = 300 + 279.21/0.85 = 628.48$ K
>
> **Answer:** $T_2 = 628.482353$ K

### C7

Cold-air standard: $T_3 = 1400$ K, $r_p = 10$, $k = 1.4$, $e_T = 88\ \%$.

> [!question]- Part 1. Find $T_{4s}$ and the actual $T_4$.
> **Hint**
>
> $T_{4s} = T_3/r_p^{(k-1)/k}$; $T_4 = T_3 - e_T(T_3 - T_{4s})$
>
> **Work**
>
> $T_{4s} = 1400/1.9307 = 725.13$ K
>
> $T_4 = 1400 - 0.88(674.87) = 806.11$ K
>
> **Answer:** $T_{4s} = 725.126455$ K; $T_4 = 806.11128$ K


## Steam side and the HRSG link

### C8

$v_f = 0.00101$ m³/kg; the pump raises water from 10 kPa to 8000 kPa; $e_P = 85\ \%$.

> [!question]- Part 1. Find the pump work.
> **Hint**
>
> $w_P = v_f(P_D - P_C)/e_P$
>
> **Work**
>
> $w_P = 0.00101 \times 7990/0.85 = 9.49$ kJ/kg
>
> **Answer:** $w_P = 9.494$ kJ/kg

### C9

$h_C = 191.81$ kJ/kg and $w_P = 9.49$ kJ/kg.

> [!question]- Part 1. Find $h_D$.
> **Hint**
>
> $h_D = h_C + w_P$
>
> **Work**
>
> $h_D = 201.30$ kJ/kg
>
> **Answer:** $h_D = 201.3$ kJ/kg

### C10

$h_A = 3400$, $h_{Bs} = 2150$ kJ/kg, $e_{ST} = 88\ \%$.

> [!question]- Part 1. Find the steam-turbine work.
> **Hint**
>
> $w_{ST} = e_{ST}(h_A - h_{Bs})$
>
> **Work**
>
> $w_{ST} = 0.88 \times 1250 = 1100$ kJ/kg
>
> **Answer:** $w_{ST} = 1100$ kJ/kg

### C11

Gas enters the HRSG at $h_4 = 820$ and leaves at $h_5 = 420$ kJ/kg. Steam goes from $h_D = 200$ to $h_A = 3200$ kJ/kg.

> [!question]- Part 1. Find $\dot m_s/\dot m_a$.
> **Hint**
>
> $\dot m_s/\dot m_a = (h_4 - h_5)/(h_A - h_D)$
>
> **Work**
>
> $= 400/3000 = 0.13333$
>
> **Answer:** $\dot m_s/\dot m_a = 0.13333$

### C12

Net output 50 MW; $w_{net,gas} = 300$ kJ/kg air; $w_{net,steam} = 1000$ kJ/kg steam; $\dot m_s/\dot m_a = 0.13333$.

> [!question]- Part 1. Find both flows.
> **Hint**
>
> $W_{net} = \dot m_a[w_{net,gas} + (\dot m_s/\dot m_a)w_{net,steam}]$
>
> **Work**
>
> $50{,}000 = \dot m_a \times 433.33$
>
> $\dot m_a = 115.39$ kg/s; $\dot m_s = 15.38$ kg/s
>
> **Answer:** $\dot m_a = 115.385503$ kg/s; $\dot m_s = 15.384349$ kg/s

### C13

A combined-cycle plant delivers 50 MW net with an air flow of $\dot m_a = 115.39$ kg/s. Air enters the combustor at $h_2 = 700$ and leaves at $h_3 = 1500$ kJ/kg.

> [!question]- Part 1. Find the heat input and the combined efficiency.
> **Hint**
>
> $Q_{in} = \dot m_a(h_3 - h_2)$; $e_{cc} = W_{net}/Q_{in}$
>
> **Work**
>
> $Q_{in} = 115.39 \times 800 = 92,312$ kW
>
> $e_{cc} = 54.2$ %
>
> **Answer:** $Q_{in} = 92312$ kW; $e_{cc} = 54.16$ %


## Series cycles, mercury and cogeneration

### C14

Topping cycle 32 %, bottoming cycle 30 %, all rejected heat passed on.

> [!question]- Part 1. Find the combined efficiency.
> **Hint**
>
> $e_{cc} = e_1 + e_2 - e_1 e_2$
>
> **Work**
>
> $e_{cc} = 0.32 + 0.30 - 0.096 = 52.4$ %
>
> **Answer:** $e_{cc} = 52.40$ %

### C15

A topping cycle of 32 % efficiency feeds a bottoming cycle of 30 % efficiency, but the HRSG passes on only 80 % of the heat the topping cycle rejects.

> [!question]- Part 1. Find the combined efficiency.
> **Hint**
>
> $e_{cc} = e_1 + e_2\,e_{HR}(1 - e_1)$
>
> **Work**
>
> $e_{cc} = 0.32 + 0.30 \times 0.80 \times 0.68 = 48.3$ %
>
> **Answer:** $e_{cc} = 48.32$ %

### C16

Water's $h_{fg}$ at the boiler pressure is 1700 kJ/kg. Mercury leaves its turbine at $h_b = 270$ and its condenser at $h_c = 40$ kJ/kg.

> [!question]- Part 1. Find kg of mercury per kg of water.
> **Hint**
>
> $m = h_{fg,steam}/(h_b - h_c)$
>
> **Work**
>
> $m = 1700/230 = 7.3913$
>
> **Answer:** $m = 7.391304$ kg/kg

### C17

$m = 7.3913$; mercury enters its boiler at $h_d = 40$ and leaves at $h_a = 360$ kJ/kg. The economizer adds 900 kJ and the superheater 400 kJ per kg of water.

> [!question]- Part 1. Find the total heat supplied per kg of water.
> **Hint**
>
> $q_{in} = m(h_a - h_d) + q_{econ} + q_{SH}$
>
> **Work**
>
> $q_{in} = 7.3913 \times 320 + 900 + 400 = 3665.2$ kJ/kg
>
> **Answer:** $q_{in} = 3665.216$ kJ/kg

### C18

Cogeneration plant: $W_{net} = 4000$ kW, $Q_p = 6000$ kW, $Q_{in} = 15{,}000$ kW.

> [!question]- Part 1. Find the utilization factor.
> **Hint**
>
> $\varepsilon_u = (W_{net} + Q_p)/Q_{in}$
>
> **Work**
>
> $\varepsilon_u = 10{,}000/15{,}000 = 66.7$ %
>
> **Answer:** $\varepsilon_u = 66.67$ %

### C19

A cogeneration plant burns fuel at 20,000 kW. Of the fuel energy, 33 % becomes electricity, 53 % becomes useful heat and 14 % is wasted.

> [!question]- Part 1. How much goes to electricity, useful heat, and waste?
> **Hint**
>
> Multiply the fuel rate by each share
>
> **Work**
>
> $0.33 \times 20{,}000 = 6600$; $0.53 \times 20{,}000 = 10{,}600$; $0.14 \times 20{,}000 = 2800$ kW
>
> **Answer:** $\text{electricity} = 6600$ kW; $\text{heat} = 10600$ kW; $\text{waste} = 2800$ kW

### C20

3 kg/s of extracted steam at $h = 2600$ kJ/kg leaves the process heater as liquid at $h = 250$ kJ/kg.

> [!question]- Part 1. Find the process heat.
> **Hint**
>
> $Q_p = \dot m_p(h_{in} - h_{out})$
>
> **Work**
>
> $Q_p = 3 \times 2350 = 7050$ kW
>
> **Answer:** $Q_p = 7050$ kW


## Lesson problems, step by step

### CP1. Problem 1. GT-ST combined cycle

Net output 45 MW. Air enters the compressor at 100 kPa, 300 K, compressed to 1200 kPa, $e_C = 84\ \%$. Gas-turbine inlet 1200 kPa, 1400 K; $e_T = 88\ \%$; expands to 100 kPa; leaves the heat exchanger at 400 K. Steam enters the turbine at 8 MPa, 400 °C; condenser 8 kPa; saturated liquid enters the pump. $e_{ST} = 90\ \%$, $e_P = 80\ \%$.

Air table: 300 K $h_1 = 300.19$, $P_{r1} = 1.3860$; 600 K $h = 607.02$, $P_r = 16.28$; 610 K $h = 617.53$, $P_r = 17.30$; 1400 K $h_3 = 1515.42$, $P_{r3} = 450.5$; 750 K $h = 767.29$, $P_r = 37.35$; 760 K $h = 778.18$, $P_r = 39.27$; 400 K $h_5 = 400.98$. Steam: 8 MPa, 400 °C $h_A = 3139.31$, $s_A = 6.3657$. 7.5 kPa: $h_f = 168.76$, $h_{fg} = 2405.30$, $s_f = 0.5763$, $s_{fg} = 7.6739$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$. $v_f = 0.001008$.

> [!question]- Part 1. Compressor: find $h_{2s}$ and the actual compressor work.
> **Hint**
>
> $P_{r2} = r_p P_{r1}$, interpolate; $w_C = (h_{2s} - h_1)/e_C$
>
> **Work**
>
> $P_{r2} = 12 \times 1.386 = 16.632$
>
> $h_{2s} = 610.65$ kJ/kg
>
> $w_C = 310.46/0.84 = 369.59$ kJ/kg
>
> **Answer:** $h_{2s} = 610.64698$ kJ/kg; $w_C = 369.591643$ kJ/kg

> [!question]- Part 2. Gas turbine: find $h_4$ and the net gas work per kg of air.
> **Hint**
>
> $P_{r4} = P_{r3}/r_p$; $w_T = e_T(h_3 - h_{4s})$
>
> **Work**
>
> $P_{r4} = 450.5/12 = 37.542$; $h_{4s} = 768.38$
>
> $w_T = 0.88 \times 747.04 = 657.40$; $h_4 = 858.02$
>
> $w_{net,gas} = 287.81$ kJ/kg
>
> **Answer:** $h_4 = 858.022256$ kJ/kg; $w_{net,gas} = 287.8061$ kJ/kg

> [!question]- Part 3. Steam side: find $h_{Bs}$ and the net steam work per kg of steam.
> **Hint**
>
> $x_{Bs} = (s_A - s_f)/s_{fg}$ at 8 kPa (interpolate 7.5 and 10 kPa); $w_P = v_f\Delta P/e_P$
>
> **Work**
>
> $x_{Bs} = 0.75596$; $h_{Bs} = 1989.68$
>
> $w_{ST} = 0.90 \times 1149.63 = 1034.67$
>
> $w_P = 0.001008 \times 7992/0.80 = 10.07$; $h_D = 183.44$
>
> $w_{net,steam} = 1024.60$ kJ/kg
>
> **Answer:** $h_{Bs} = 1989.679123$ kJ/kg; $w_{net,steam} = 1024.597869$ kJ/kg

> [!question]- Part 4. HRSG link: find $\dot m_s/\dot m_a$.
> **Hint**
>
> $(h_4 - h_5)/(h_A - h_D)$
>
> **Work**
>
> $= 457.04/2955.87 = 0.15462$
>
> **Answer:** $\dot m_s/\dot m_a = 0.15462$

> [!question]- Part 5. Find the air and steam flows.
> **Hint**
>
> $45{,}000 = \dot m_a[w_{net,gas} + (\dot m_s/\dot m_a)w_{net,steam}]$
>
> **Work**
>
> $\dot m_a = 45{,}000/446.23 = 100.84$ kg/s
>
> $\dot m_s = 15.59$ kg/s
>
> **Answer:** $\dot m_a = 100.844546$ kg/s; $\dot m_s = 15.592776$ kg/s

> [!question]- Part 6. Find the net power of the gas turbine and of the steam turbine.
> **Hint**
>
> $W = \dot m \times w_{net}$
>
> **Work**
>
> $W_{GT} = 29.02$ MW; $W_{ST} = 15.98$ MW
>
> (Extra: $Q_{in} = 85,278$ kW, $e_{cc} = 52.8$ %)
>
> **Answer:** $W_{GT} = 29.023675$ MW; $W_{ST} = 15.976325$ MW

### CP2. Problem 2. Mercury-steam binary cycle

Steam cycle: boiler outlet 40 bar, 400 °C; condenser 40 °C. Mercury condensing at 0.2 bar gives the latent heat to the water. Mercury enters its turbine as saturated vapor at 10 bar. Turbines and pumps ideal.

Mercury: 10 bar $h_f = 72.23$, $h_g = 363.0$, $s_g = 0.5167$; 0.2 bar $h_f = 38.35$, $h_g = 336.55$, $s_f = 0.0967$, $s_g = 0.6385$, $v_f = 77.4\times10^{-6}$. Steam: 4 MPa, 400 °C $h_1 = 3214.37$, $s_1 = 6.7712$; 4 MPa row $h_f = 1087.43$, $h_{fg} = 1713.47$, $h_g = 2800.90$; 40 °C $h_f = 167.54$, $h_{fg} = 2406.0$, $s_f = 0.5724$, $s_{fg} = 7.6832$, $P_{sat} = 7.38$ kPa, $v_f = 0.001008$.

> [!question]- Part 1. Mercury turbine exit: find $h_b$.
> **Hint**
>
> $x_b = (s_a - s_f)/(s_g - s_f)$ at 0.2 bar
>
> **Work**
>
> $x_b = 0.4200/0.5418 = 0.7752$
>
> $h_b = 38.35 + 0.7752 \times 298.20 = 269.51$ kJ/kg
>
> **Answer:** $h_b = 269.512791$ kJ/kg

> [!question]- Part 2. (a) Find kg of mercury per kg of water.
> **Hint**
>
> $m = h_{fg,steam}/(h_b - h_c)$ at 4 MPa
>
> **Work**
>
> $m = 1713.47/231.16 = 7.4124$
>
> **Answer:** $m = 7.412395$ kg/kg

> [!question]- Part 3. Find the heat supplied per kg of water (mercury boiler + economizer + superheater).
> **Hint**
>
> $q_{in} = m(h_a - h_d) + (h_f - h_4) + (h_1 - h_g)$
>
> **Work**
>
> $h_d = 38.43$; $h_4 = 171.56$
>
> $q_{in} = 2405.9 + 915.9 + 413.5 = 3735.2$ kJ
>
> **Answer:** $q_{in} = 3735.207352$ kJ/kg

> [!question]- Part 4. (b) Find the combined efficiency.
> **Hint**
>
> $w_{net} = m(h_a - h_b) + (h_1 - h_2) - \text{pumps}$
>
> **Work**
>
> $x_2 = 0.8068$; $h_2 = 2108.70$
>
> $w_{net} = 693.0 + 1105.7 - 4.59 = 1794.0$ kJ
>
> $e_{cc} = 48.0$ %
>
> **Answer:** $e_{cc} = 48.03$ %

### CP3. Problem 3. Cogeneration binary cycle (steam and R-12)

Steam 5 kg/s enters the turbine at 40 bar, 440 °C, expands isentropically to 1.5 bar. Half is extracted at 1.5 bar for process heat. The rest condenses in a heat exchanger (the R-12 boiler), leaving as saturated liquid at 1 bar, and mixes with the process return at 60 °C, 1 bar; the mixture is pumped isentropically to the steam generator. R-12: ideal Rankine, turbine inlet 16 bar, 100 °C; saturated liquid leaves the condenser at 9 bar.

Steam 4 MPa: 400 °C $h = 3214.37$, $s = 6.7712$; 450 °C $h = 3330.99$, $s = 6.9383$. 150 kPa: $h_f = 467.08$, $h_{fg} = 2226.03$, $s_f = 1.4335$, $s_{fg} = 5.7894$. $h_f$ at 60 °C $= 251.15$; $h_f$ at 1 bar $= 417.44$; mixture $v = 0.001029$. R-12: 16 bar, 100 °C $h = 242.37$; turbine exit $h = 230.11$; sat. liquid 9 bar $h = 72.74$, $v = 0.000791$.

> [!question]- Part 1. Find the turbine exit enthalpy at 1.5 bar.
> **Hint**
>
> Interpolate 440 °C; $x_2 = (s_1 - s_f)/s_{fg}$
>
> **Work**
>
> $h_1 = 3307.67$, $s_1 = 6.9049$
>
> $x_2 = 0.94507$; $h_2 = 2570.83$ kJ/kg
>
> **Answer:** $h_2 = 2570.830997$ kJ/kg

> [!question]- Part 2. (c) Find the heat to the process.
> **Hint**
>
> $Q_p = \dot m_p(h_2 - h_f@60°C)$
>
> **Work**
>
> $Q_p = 2.5(2570.83 - 251.15) = 5799.2$ kW
>
> **Answer:** $Q_p = 5799.202492$ kW

> [!question]- Part 3. (a) Find the heat to the steam generator.
> **Hint**
>
> Mix, pump, then $Q_{SG} = \dot m(h_1 - h_4)$
>
> **Work**
>
> $h_{mix} = 334.30$; $w_P = 4.01$; $h_4 = 338.31$
>
> $Q_{SG} = 5(3307.67 - 338.31) = 14,846.8$ kW
>
> **Answer:** $Q_{SG} = 14846.7895$ kW

> [!question]- Part 4. Find the R-12 flow.
> **Hint**
>
> $Q_{HX} = 2.5(h_2 - h_f@1\,bar)$; $\dot m_R = Q_{HX}/(h_{R1} - h_{R4})$
>
> **Work**
>
> $Q_{HX} = 5383.5$ kW; $h_{R4} = 73.29$
>
> $\dot m_R = 5383.5/169.08 = 31.84$ kg/s
>
> **Answer:** $\dot m_R = 31.840521$ kg/s

> [!question]- Part 5. (b) Find the net power of the binary cycle.
> **Hint**
>
> $W_{net} = W_{T,steam} - W_{P,steam} + W_{net,R12}$
>
> **Work**
>
> $W_T = 3684.2$; $W_P = 20.1$; $W_{net,R} = 372.7$
>
> $W_{net} = 4036.8$ kW (utilization factor 66.3 %)
>
> **Answer:** $W_{net} = 4036.844207$ kW


## Timed-drill problems

### 2A. Drill 2-A. GT-ST plant, cold-air standard

A GT-ST combined plant has a net output of 60 MW. Air enters the compressor at 100 kPa, 300 K; pressure ratio 10; $e_C = 85\ \%$. Gas-turbine inlet 1300 K; $e_T = 88\ \%$. Gas leaves the HRSG at 420 K. Steam enters the turbine at 6 MPa, 450 °C; condenser 10 kPa; $e_{ST} = 88\ \%$; $e_P = 85\ \%$. Air: $c_p = 1.005$ kJ/kg·K, $k = 1.4$.

Steam: 6 MPa, 450 °C $h_A = 3302.76$, $s_A = 6.7216$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$, $v_f = 0.00101$.

> [!question]- Part 1. Gas side: find $T_2$, $T_4$ and the net gas work per kg of air.
> **Hint**
>
> $T_{2s} = T_1 r_p^{0.2857}$; $T_4 = T_3 - e_T(T_3 - T_{4s})$; $w = c_p\Delta T$
>
> **Work**
>
> $T_{2s} = 579.21$; $T_2 = 628.48$ K
>
> $T_{4s} = 673.33$; $T_4 = 748.53$ K
>
> $w_C = 330.12$; $w_T = 554.23$; $w_{net,gas} = 224.10$
>
> **Answer:** $T_2 = 628.481551$ K; $T_4 = 748.531903$ K; $w_{net,gas} = 224.101478$ kJ/kg

> [!question]- Part 2. Steam side: find the net steam work per kg of steam.
> **Hint**
>
> $x_{Bs}$, $h_{Bs}$, $w_{ST} = e_{ST}(h_A - h_{Bs})$, $w_P = v_f\Delta P/e_P$
>
> **Work**
>
> $h_{Bs} = 2128.63$; $w_{ST} = 1033.23$; $w_P = 7.12$
>
> $w_{net,steam} = 1026.11$ kJ/kg
>
> **Answer:** $w_{net,steam} = 1026.112539$ kJ/kg

> [!question]- Part 3. Find the air and steam flows.
> **Hint**
>
> $\dot m_s/\dot m_a = c_p(T_4 - T_5)/(h_A - h_D)$
>
> **Work**
>
> ratio $= 0.10638$
>
> $\dot m_a = 60{,}000/333.26 = 180.04$; $\dot m_s = 19.15$ kg/s
>
> **Answer:** $\dot m_a = 180.04196$ kg/s; $\dot m_s = 19.152218$ kg/s

> [!question]- Part 4. Find the power of each cycle and the combined efficiency.
> **Hint**
>
> $Q_{in} = \dot m_a c_p(T_3 - T_2)$
>
> **Work**
>
> $W_{GT} = 40,348$ kW; $W_{ST} = 19,652$ kW
>
> $Q_{in} = 121,506$ kW; $e_{cc} = 49.4$ %
>
> **Answer:** $W_{GT} = 40347.66924$ kW; $W_{ST} = 19652.33076$ kW; $e_{cc} = 49.38$ %

### 2B. Drill 2-B. Mercury-steam with turbine efficiencies

A mercury cycle (saturated vapor at 10 bar into the turbine, condensing at 0.2 bar) supplies the latent heat to a steam cycle with boiler pressure 30 bar, superheat to 400 °C, condenser 10 kPa. Mercury turbine efficiency 85 %; steam turbine efficiency 85 %; pumps ideal.

Mercury table of Problem 2 ($h_a = 363.0$, $h_{bs} = 269.51$, $h_c = 38.35$, $h_d = 38.43$, pump 0.076 kJ/kg). Steam: 3 MPa, 400 °C $h_1 = 3231.57$, $s_1 = 6.9233$; 3 MPa row $h_f = 1008.37$, $h_{fg} = 1794.89$, $h_g = 2803.26$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$, $v_f = 0.00101$.

> [!question]- Part 1. Find the actual mercury turbine exit enthalpy $h_b$.
> **Hint**
>
> $h_b = h_a - e_T(h_a - h_{bs})$, $h_{bs} = 269.51$
>
> **Work**
>
> $w_{T,Hg} = 0.85 \times 93.49 = 79.47$
>
> $h_b = 283.53$ kJ/kg
>
> **Answer:** $h_b = 283.5335$ kJ/kg

> [!question]- Part 2. (a) Find kg of mercury per kg of steam.
> **Hint**
>
> $m = h_{fg}/(h_b - h_c)$ with the ACTUAL $h_b$
>
> **Work**
>
> $m = 1794.89/245.18 = 7.3206$
>
> **Answer:** $m = 7.320599$ kg/kg

> [!question]- Part 3. (b) Find the combined efficiency.
> **Hint**
>
> $q_{in} = m(h_a - h_d) + q_{econ} + q_{SH}$; $e = w_{net}/q_{in}$
>
> **Work**
>
> $h_{2s} = 2192.97$; $w_{T,s} = 882.81$; $h_4 = 194.83$
>
> $q_{in} = 3617.9$ kJ; $w_{net} = 1461.0$ kJ
>
> $e_{cc} = 40.4$ %
>
> **Answer:** $e_{cc} = 40.38$ %

### 2C. Drill 2-C. Cogeneration and utilization factor

A cogeneration plant: 10 kg/s of steam at 6 MPa, 450 °C expands isentropically. 4 kg/s is extracted at 500 kPa for a process heater and returns as liquid at 40 °C. The rest expands to 10 kPa and leaves the condenser as saturated liquid. Both streams mix at 10 kPa and are pumped isentropically to 6 MPa.

6 MPa, 450 °C: $h_1 = 3302.76$, $s_1 = 6.7216$. 500 kPa: $h_f = 640.19$, $h_{fg} = 2107.92$, $s_f = 1.8606$, $s_{fg} = 4.9600$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$. $h_f$ at 40 °C $= 167.54$; $v = 0.001009$.

> [!question]- Part 1. Find the process heat.
> **Hint**
>
> $Q_p = 4(h_2 - h_f@40°C)$
>
> **Work**
>
> $x_2 = 0.9800$; $h_2 = 2706.04$
>
> $Q_p = 4(2706.04 - 167.54) = 10,154.0$ kW
>
> **Answer:** $Q_p = 10153.98639$ kW

> [!question]- Part 2. Find the net power.
> **Hint**
>
> $W_T = 10(h_1 - h_2) + 6(h_2 - h_3)$; minus pump
>
> **Work**
>
> $h_3 = 2128.63$; $W_T = 9,431.6$
>
> $w_P = 6.04$; $W_{net} = 9,371.2$ kW
>
> **Answer:** $W_{net} = 9371.204981$ kW

> [!question]- Part 3. Find the heat to the steam generator and the utilization factor.
> **Hint**
>
> $Q_{SG} = 10(h_1 - h_5)$; $\varepsilon_u = (W_{net} + Q_p)/Q_{SG}$
>
> **Work**
>
> $h_{mix} = 182.10$; $h_5 = 188.15$
>
> $Q_{SG} = 31,146.1$ kW; $\varepsilon_u = 62.7$ %
>
> **Answer:** $Q_{SG} = 31146.1409$ kW; $\varepsilon_u = 62.69$ %


## Quick problems, Moran & Shapiro style

### MS-C1

An ideal Brayton cycle (cold-air standard, $k = 1.4$) has a pressure ratio of 12.

> [!question]- Part 1. Find the thermal efficiency.
> **Hint**
>
> $\eta = 1 - r_p^{-(k-1)/k}$
>
> **Work**
>
> $\eta = 1 - 12^{-0.2857} = 50.8$ %
>
> **Answer:** $\eta = 50.83$ %

### MS-C2

Ideal Brayton cycle, $T_{min} = 300$ K, $T_{max} = 1400$ K, $k = 1.4$.

> [!question]- Part 1. Find the pressure ratio that gives the most net work.
> **Hint**
>
> $r_{p,opt} = (T_{max}/T_{min})^{k/[2(k-1)]}$
>
> **Work**
>
> $r_p = (1400/300)^{1.75} = 14.82$
>
> **Answer:** $r_p = 14.82$

### MS-C3

Ideal Brayton cycle, $T_1 = 300$ K, $T_3 = 1300$ K, $r_p = 10$, $k = 1.4$.

> [!question]- Part 1. Find the back work ratio.
> **Hint**
>
> $bwr = (T_2 - T_1)/(T_3 - T_4)$
>
> **Work**
>
> $T_2 = 579.2$ K; $T_4 = 673.3$ K
>
> $bwr = 279.2/626.7 = 44.6$ %
>
> **Answer:** $bwr = 44.55$ %

### MS-C4

Air leaves the compressor at 550 K; turbine exhaust is at 800 K. The regenerator effectiveness is 80 %.

> [!question]- Part 1. Find the air temperature entering the combustor.
> **Hint**
>
> $T_x = T_2 + \varepsilon(T_4 - T_2)$
>
> **Work**
>
> $T_x = 550 + 0.8 \times 250 = 750$ K
>
> **Answer:** $T_x = 750$ K

### MS-C5

Ideal Brayton with an ideal regenerator: $T_1 = 300$ K, $T_3 = 1400$ K, $r_p = 8$, $k = 1.4$.

> [!question]- Part 1. Find the thermal efficiency.
> **Hint**
>
> $\eta = 1 - (T_1/T_3)\,r_p^{(k-1)/k}$
>
> **Work**
>
> $\eta = 1 - (300/1400)(8^{0.2857}) = 61.2$ %
>
> **Answer:** $\eta = 61.18$ %

### MS-C6

Two-stage compression from 100 kPa to 1600 kPa with perfect intercooling.

> [!question]- Part 1. Find the intermediate pressure for least work.
> **Hint**
>
> $P_i = \sqrt{P_1 P_2}$
>
> **Work**
>
> $P_i = \sqrt{100 \times 1600} = 400$ kPa
>
> **Answer:** $P_i = 400$ kPa

### MS-C7

80 kg/s of gas ($c_p = 1.1$ kJ/kg·K) passes through an HRSG, cooling from 820 K to 430 K. Water enters at $h = 200$ and leaves as steam at $h = 3375$ kJ/kg.

> [!question]- Part 1. Find the steam flow.
> **Hint**
>
> $\dot m_g c_p \Delta T = \dot m_s \Delta h$
>
> **Work**
>
> $\dot m_s = 80(1.1)(390)/3175 = 10.81$ kg/s
>
> **Answer:** $\dot m_s = 10.809449$ kg/s

### MS-C8

A gas turbine of 38 % efficiency feeds an HRSG that recovers 85 % of its exhaust heat for a steam cycle of 32 % efficiency.

> [!question]- Part 1. Find the combined efficiency.
> **Hint**
>
> $\eta = \eta_1 + \eta_2\,e_{HR}(1 - \eta_1)$
>
> **Work**
>
> $\eta = 0.38 + 0.32(0.85)(0.62) = 54.9$ %
>
> **Answer:** $\eta_{cc} = 54.86$ %

### MS-C9

A combined-cycle plant has a heat rate of 6500 kJ/kWh.

> [!question]- Part 1. Find its thermal efficiency.
> **Hint**
>
> $\eta = 3600/HR$
>
> **Work**
>
> $\eta = 3600/6500 = 55.4$ %
>
> **Answer:** $\eta = 55.38$ %

### MS-C10

A cogeneration plant makes 5 MW of electricity at 30 % electrical efficiency and also delivers 8 MW of process heat.

> [!question]- Part 1. Find the fuel energy rate.
> **Hint**
>
> $\dot Q_{in} = \dot W/\eta_e$
>
> **Work**
>
> $\dot Q_{in} = 5000/0.30 = 16,667$ kW
>
> **Answer:** $\dot Q_{in} = 16666.66667$ kW

> [!question]- Part 2. Find the utilization factor.
> **Hint**
>
> $\varepsilon_u = (\dot W + \dot Q_p)/\dot Q_{in}$
>
> **Work**
>
> $\varepsilon_u = 13{,}000/16,667 = 78.0$ %
>
> **Answer:** $\varepsilon_u = 78.00$ %


## Full problems, Moran & Shapiro style

### MS-CF1. Full 1. Regenerative gas turbine

A regenerative gas turbine (cold-air standard, $c_p = 1.005$, $k = 1.4$): $T_1 = 300$ K, $r_p = 10$, $T_3 = 1350$ K, compressor 85 %, turbine 88 %, regenerator effectiveness 80 %.

> [!question]- Part 1. Find the actual compressor and turbine exit temperatures.
> **Hint**
>
> $T_2 = T_1 + (T_{2s} - T_1)/\eta_c$; $T_4 = T_3 - \eta_t(T_3 - T_{4s})$
>
> **Work**
>
> $T_{2s} = 579.2$; $T_2 = 628.5$ K
>
> $T_{4s} = 699.2$; $T_4 = 777.3$ K
>
> **Answer:** $T_2 = 628.481551$ K; $T_4 = 777.321592$ K

> [!question]- Part 2. Find the net work per kg of air.
> **Hint**
>
> $w_{net} = c_p[(T_3 - T_4) - (T_2 - T_1)]$
>
> **Work**
>
> $w_t = 575.54$; $w_c = 330.12$; $w_{net} = 245.42$
>
> **Answer:** $w_{net} = 245.417841$ kJ/kg

> [!question]- Part 3. Find the regenerator exit temperature.
> **Hint**
>
> $T_x = T_2 + \varepsilon(T_4 - T_2)$
>
> **Work**
>
> $T_x = 747.6$ K
>
> **Answer:** $T_x = 747.553584$ K

> [!question]- Part 4. Find the thermal efficiency with and without the regenerator.
> **Hint**
>
> $\eta = w_{net}/[c_p(T_3 - T_{in})]$
>
> **Work**
>
> with: $q_{in} = 605.46$, $\eta = 40.5$ %
>
> without: $q_{in} = 725.13$, $\eta = 33.8$ %
>
> **Answer:** $\eta_{regen} = 40.53$ %; $\eta_{simple} = 33.84$ %

### MS-CF2. Full 2. Gas-steam combined cycle, 200 MW

A combined cycle produces 200 MW net. Gas side (cold-air standard, $c_p = 1.005$, $k = 1.4$): $T_1 = 300$ K, $r_p = 14$, $T_3 = 1450$ K, compressor 86 %, turbine 89 %; gas leaves the HRSG at 450 K. Steam side: 10 MPa, 500 °C into the turbine (86 %), condenser 10 kPa, pump 80 %.

Steam: 10 MPa, 500 °C $h_A = 3375.06$, $s_A = 6.5993$. 10 kPa: $h_f$ = 191.81, $h_{fg}$ = 2392.07, $s_f$ = 0.6492, $s_{fg}$ = 7.4997, $v_f = 0.00101$.

> [!question]- Part 1. Find the gas-turbine exit temperature and the net gas work.
> **Hint**
>
> Cold-air relations with the efficiencies
>
> **Work**
>
> $T_2 = 692.6$ K; $T_4 = 766.6$ K
>
> $w_{net,gas} = 292.18$ kJ/kg
>
> **Answer:** $T_4 = 766.645605$ K; $w_{net,gas} = 292.184868$ kJ/kg

> [!question]- Part 2. Find the net steam work per kg of steam.
> **Hint**
>
> $w_{ST} = \eta(h_A - h_{Bs})$; $w_P = v_f\Delta P/\eta_p$
>
> **Work**
>
> $x_{Bs} = 0.7934$; $h_{Bs} = 2089.63$
>
> $w_{ST} = 1105.47$; $w_P = 12.61$; $w_{net} = 1092.86$
>
> **Answer:** $w_{net,steam} = 1092.860286$ kJ/kg

> [!question]- Part 3. Find the steam-to-air mass ratio.
> **Hint**
>
> $c_p(T_4 - T_5)/(h_A - h_D)$
>
> **Work**
>
> $h_D = 204.42$
>
> ratio $= 318.23/3170.64 = 0.1004$
>
> **Answer:** $\dot m_s/\dot m_a = 0.1004$

> [!question]- Part 4. Find the air and steam flows.
> **Hint**
>
> $\dot W = \dot m_a[w_{net,gas} + \text{ratio}\,w_{net,steam}]$
>
> **Work**
>
> $\dot m_a = 497.7$; $\dot m_s = 49.9$ kg/s
>
> **Answer:** $\dot m_a = 497.670312$ kg/s; $\dot m_s = 49.949903$ kg/s

> [!question]- Part 5. Find the power of each turbine set and the combined efficiency.
> **Hint**
>
> $\dot Q_{in} = \dot m_a c_p(T_3 - T_2)$
>
> **Work**
>
> $W_{GT} = 145.4$ MW; $W_{ST} = 54.6$ MW
>
> $\dot Q_{in} = 378,809$ kW; $\eta = 52.8$ %
>
> **Answer:** $W_{GT} = 145.411734$ MW; $W_{ST} = 54.588266$ MW; $\eta_{cc} = 52.80$ %

### MS-CF3. Full 3. Intercooling, reheat and regeneration

An ideal gas turbine (cold-air standard, $c_p = 1.005$, $k = 1.4$) has two-stage compression with perfect intercooling to 300 K, two-stage expansion with reheat to 1400 K, and an ideal regenerator. The overall pressure ratio is 9, split equally.

> [!question]- Part 1. Find the temperature after each compression stage and after each expansion stage.
> **Hint**
>
> Each stage has $r = \sqrt 9 = 3$; $T_2 = T_1 r^{(k-1)/k}$, $T_4 = T_3/r^{(k-1)/k}$
>
> **Work**
>
> $3^{0.2857} = 1.3687$
>
> $T_2 = 410.6$ K; $T_4 = 1022.8$ K
>
> **Answer:** $T_2 = 410.621432$ K; $T_4 = 1022.839938$ K

> [!question]- Part 2. Find the net work per kg of air.
> **Hint**
>
> $w_{net} = 2c_p(T_3 - T_4) - 2c_p(T_2 - T_1)$
>
> **Work**
>
> $w_t = 758.09$; $w_c = 222.35$; $w_{net} = 535.74$
>
> **Answer:** $w_{net} = 535.742647$ kJ/kg

> [!question]- Part 3. Find the thermal efficiency, and compare with a simple cycle of the same pressure ratio.
> **Hint**
>
> Ideal regenerator: heat is added from $T_4$ to $T_3$ in the combustor and in the reheater
>
> **Work**
>
> $q_{in} = 2c_p(T_3 - T_4) = 758.09$
>
> $\eta = 70.7$ %; simple $= 1 - 9^{-0.2857} = 46.6$ %
>
> **Answer:** $\eta = 70.67$ %; $\eta_{simple} = 46.62$ %


## Theory check

> [!question]- CT1. What is a combined cycle?
> Heat engines working in tandem off the same heat source; the exhaust of one engine is the heat source of the next.

> [!question]- CT2. Why combine a topping unit with a steam plant?
> Steam temperature is limited to about 600 °C but the furnace is about 1300 °C; a high-temperature topping unit uses that gap first.

> [!question]- CT3. Topping vs bottoming cycle.
> Topping receives heat at the highest temperature (gas turbine, mercury, MHD); bottoming takes its rejected heat and rejects to surroundings (usually steam/Rankine).

> [!question]- CT4. Name the six combined-cycle plant types.
> Thermionic-steam; thermoelectric-steam; MHD-steam; nuclear-steam (helium GT + HTGR); gas turbine-steam turbine; MHD-gas turbine.

> [!question]- CT5. GT-ST plant: topping cycle, number of generators, lesson efficiency.
> Brayton topping, Rankine bottoming; two generators; about 45 %.

> [!question]- CT6. MHD-gas turbine plant efficiency in the lesson.
> About 70 to 72 %.

> [!question]- CT7. MHD-steam plant temperatures.
> Gas enters the MHD duct at about 3000 °C; MHD exhaust at about 2000 °C raises steam.

> [!question]- CT8. Thermionic generator in one line.
> Heated emitter releases electrons across a vacuum gap to a cooled collector; current returns through the load. Tungsten or rhenium emitters; MHD exhaust (~1900 °C) can heat it.

> [!question]- CT9. The Seebeck effect belongs to which combined plant?
> Thermoelectric-steam (P and N semiconductor thermocouple).

> [!question]- CT10. Nuclear-steam combined plant.
> Closed helium gas turbine heated by a high-temperature gas-cooled reactor (HTGR) as topping; Rankine bottoming. Both closed.

> [!question]- CT11. Cogeneration split in the lesson.
> 33 % electricity, 53 % useful heat, 14 % waste. Steam raised in the HRSG; used for process heating, absorption cooling, space heating.

> [!question]- CT12. Topping vs bottoming cogeneration.
> Topping: electricity first, then rejected heat to process (most used). Bottoming: process heat first, then power from rejected heat.

> [!question]- CT13. PFBC or IGCC: which gasifies the coal?
> IGCC (coal, petroleum or biomass to syngas; cleaned of S, Hg, particulates). PFBC: GT compressor supplies high-pressure air to a fluidized-bed boiler; gas cleaned in cyclones.

> [!question]- CT14. Binary vapor cycle (mercury-steam).
> Mercury expands in its turbine, then condenses in a heat exchanger that boils the water; steam is superheated by flue gas.

> [!question]- CT15. Eight advantages of combined cycles.
> Low environmental effect; small water need; low investment cost; higher efficiency than open-cycle GT; less smoke than steam plants; simple operation; great flexibility; high power-to-fuel ratio.

> [!question]- CT16. Steam plant vs hydro plant (lesson).
> Steam: lower initial cost, near load centre, shorter construction and life, higher generation cost, not for peak load. Hydro: the reverse, suits peak load.

> [!question]- CT17. Diesel vs gas turbine efficiency (lesson).
> Diesel 25 to 35 %; gas turbine 20 to 42 %.

> [!question]- CT18. Heat supplied in a combined cycle counts what?
> Only heat from outside (combustor, furnace, supplementary firing). Heat passed between cycles is internal.

> [!question]- CT19. Compressor vs turbine efficiency.
> Compressor efficiency divides the ideal work; turbine efficiency multiplies it.
