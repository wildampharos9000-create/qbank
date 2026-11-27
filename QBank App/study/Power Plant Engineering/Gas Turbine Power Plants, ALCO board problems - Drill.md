---
type: drill-set
generated: drill_to_md
drill: ppe-gas-turbine-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "9.9 Gas Turbine Power Plants (ALCO additions)"
companion: "[[P4C.9 Gas Turbine Power Plants]]"
board-subject: PIPE
tags:
  - drill
---
# Gas Turbine Power Plants, ALCO board problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.9 Gas Turbine Power Plants]].

## Formulas from memory

> [!question]- GTF1. Ideal Brayton efficiency, two forms
> $\eta = 1 - r_p^{-(k-1)/k} = 1 - T_1/T_2 = 1 - T_4/T_3$

> [!question]- GTF2. Temperature ratios of the ideal cycle
> $T_2/T_1 = T_3/T_4 = r_p^{(k-1)/k}$, so $T_2 = T_1T_3/T_4$

> [!question]- GTF3. Actual compressor exit from its work
> $T_2' = T_1 + w_C'/c_p$; $\eta_C = (T_{2s} - T_1)/(T_2' - T_1)$

> [!question]- GTF4. Heat added in a real cycle
> $q_A = c_p(T_3 - T_2')$, from the actual compressor exit

> [!question]- GTF5. Turbine pressure ratio with a combustor pressure drop
> $P_3 = r_pP_1 - \Delta P$; turbine ratio $= P_3/P_4$

> [!question]- GTF6. Combustor efficiency with kinetic energy
> $\eta_{cc} = \dfrac{c_p(T_{out} - T_{in}) + (V_{out}^2 - V_{in}^2)/2000}{(F/A)\,Q_h}$

> [!question]- GTF7. Mass flow of air
> From power: $P_{net}/w_{net}$; from heat input: $Q_A/(c_p(T_3 - T_2))$; from volume flow: $PV/RT$

> [!question]- GTF8. The ALCO constants
> $c_p = 1.0$ kJ/kg·K, $k = 1.4$, $R = 0.287$ kJ/kg·K


## Problems with fresh numbers

### GTN1

An air-standard Brayton cycle ($c_p$ = 1.0 kJ/kg·K, $k$ = 1.4) has a pressure ratio of 12, $T_1$ = 303 K and a maximum temperature $T_3$ = 1300 K.

> [!question]- Part 1. Find the net work per kg of air.
> **Hint**
>
> $T_2 = T_1r_p^{0.2857}$, $T_4 = T_3/r_p^{0.2857}$
>
> **Work**
>
> $T_2 = 616.3$; $T_4 = 639.2$ K; $w_{net} = 660.8 - 313.3 = 347.6$ kJ/kg
>
> **Answer:** $w_net = 347.6$ kJ/kg

> [!question]- Part 2. Find the cycle efficiency.
> **Hint**
>
> $\eta = w_{net}/(T_3 - T_2)$
>
> **Work**
>
> $\eta = 50.83$ %
>
> **Answer:** $η = 50.83$ %

### GTN2

An air-standard Brayton cycle ($k$ = 1.4) has air leaving the high-temperature heat exchanger at 900 °C and leaving the turbine at 330 °C.

> [!question]- Part 1. Find the thermal efficiency.
> **Hint**
>
> $\eta = 1 - T_4/T_3$
>
> **Work**
>
> $\eta = 1 - 603/1,173 = 48.59$ %
>
> **Answer:** $η = 48.59$ %

> [!question]- Part 2. Find the pressure ratio.
> **Hint**
>
> $r_p = (T_3/T_4)^{k/(k-1)}$
>
> **Work**
>
> $r_p = 10.27$
>
> **Answer:** $r_p = 10.27$

### GTN3

An air-standard Brayton cycle ($c_p$ = 1.0 kJ/kg·K) delivers 150 kW net. Air enters the compressor at 20 °C, leaves the high-temperature heat exchanger at 800 °C and leaves the turbine at 300 °C.

> [!question]- Part 1. Find the compressor exit temperature.
> **Hint**
>
> $T_2/T_1 = T_3/T_4$
>
> **Work**
>
> $T_2 = 293(1,073/573) = 548.7$ K
>
> **Answer:** $T_2 = 548.7$ K

> [!question]- Part 2. Find the air mass flow in kg/h.
> **Hint**
>
> $\dot m = P/w_{net}$
>
> **Work**
>
> $w_{net} = 244.3$ kJ/kg; $\dot m = 2,210$ kg/h
>
> **Answer:** $m = 2,210$ kg/h

### GTN4

An actual compressor ($c_p$ = 1.0 kJ/kg·K, $k$ = 1.4) requires 300 kJ/kg of work to raise the pressure 6-fold. The inlet air is at 100 °C.

> [!question]- Part 1. Find the actual exit temperature.
> **Hint**
>
> $T_2' = T_1 + w_C'/c_p$
>
> **Work**
>
> $T_2' = 373 + 300 = 673$ K
>
> **Answer:** $T_2' = 673.0$ K

> [!question]- Part 2. Find the compressor efficiency.
> **Hint**
>
> $\eta_C = (T_{2s} - T_1)/w_C'$
>
> **Work**
>
> $T_{2s} = 622.4$ K; $\eta_C = 83.12$ %
>
> **Answer:** $η_C = 83.12$ %

### GTN5

Air enters a Brayton compressor at 300 K and 100 kPa ($c_p$ = 1.0 kJ/kg·K, $k$ = 1.4). The pressure ratio is 8, $T_3$ = 1300 K, the compressor and turbine efficiencies are 0.85 and 0.88, and the pressure drop between compressor discharge and turbine inlet is 27 kPa. The turbine exhausts at 100 kPa.

> [!question]- Part 1. Find the actual compressor exit temperature and the compressor work.
> **Hint**
>
> $T_2' = T_1 + (T_{2s} - T_1)/\eta_C$
>
> **Work**
>
> $T_{2s} = 543.4$; $T_2' = 586.4$ K; $w_C' = 286.4$ kJ/kg
>
> **Answer:** $T_2' = 586.4$ K; $w_C' = 286.4$ kJ/kg

> [!question]- Part 2. Find the turbine work, with the pressure drop.
> **Hint**
>
> $P_3 = 100r_p - \Delta P$; $T_{4s} = T_3(100/P_3)^{0.2857}$
>
> **Work**
>
> $P_3 = 773$ kPa; $T_{4s} = 724.7$; $T_4' = 793.8$ K; $w_T' = 506.2$ kJ/kg
>
> **Answer:** $w_T' = 506.2$ kJ/kg

> [!question]- Part 3. Find the cycle efficiency.
> **Hint**
>
> $q_A = c_p(T_3 - T_2')$
>
> **Work**
>
> $q_A = 713.6$ kJ/kg; $\eta = 30.81$ %
>
> **Answer:** $η = 30.81$ %

### GTN6

Air enters a combustor at 250 °C and 40 m/s; the products leave at 1050 °C and 150 m/s ($c_p$ = 1.0 kJ/kg·K). The fuel has a heating value of 43000 kJ/kg and the fuel-air ratio is 0.022.

> [!question]- Part 1. Find the heat absorbed per kg of air.
> **Hint**
>
> enthalpy rise plus kinetic-energy rise
>
> **Work**
>
> $q = (1050 - 250) + (150^2 - 40^2)/2000 = 810.5$ kJ/kg
>
> **Answer:** $q = 810.5$ kJ/kg

> [!question]- Part 2. Find the combustor efficiency.
> **Hint**
>
> $\eta_{cc} = q/((F/A)Q_h)$
>
> **Work**
>
> $q_f = 946.0$; $\eta_{cc} = 85.7$ %
>
> **Answer:** $η_cc = 85.67$ %

### GTN7

Air enters a gas turbine compressor at 100 kPa and 300 K at 4 m³/s ($R$ = 0.287 kJ/kg·K; $c_p$ = 1.0; $k$ = 1.4). The pressure ratio is 10 with an isentropic efficiency of 0.8. The turbine inlet is at 950 kPa and 1400 K, the turbine efficiency is 0.85 and it exhausts at 100 kPa.

> [!question]- Part 1. Find the mass flow, the compressor power and the turbine power.
> **Hint**
>
> $\dot m = PV/RT$
>
> **Work**
>
> $\dot m = 4.65$ kg/s; $\dot W_C' = 1,621$ kW; $\dot W_T' = 2,623$ kW
>
> **Answer:** $m = 4.646$ kg/s; $W_C' = 1,621$ kW; $W_T' = 2,623$ kW

> [!question]- Part 2. Find the thermal efficiency (heat added from the actual compressor exit).
> **Hint**
>
> $\dot Q_A = \dot m c_p(T_3 - T_2')$
>
> **Work**
>
> $W_{net} = 1,001$ kW; $Q_A = 3,489$ kW; $\eta = 28.70$ %
>
> **Answer:** $η = 28.70$ %


## Terms

> [!question]- GTT1. Air-standard Brayton cycle
> Ideal gas cycle with isentropic compression and expansion and constant-pressure heat addition and rejection, on constant $c_p$ and $k$.

> [!question]- GTT2. Isentropic temperature relation
> $T_2/T_1 = r_p^{(k-1)/k}$, 0.2857 for $k = 1.4$.

> [!question]- GTT3. Actual compressor exit $T_2'$
> Higher than the isentropic $T_{2s}$; heat is added from it.

> [!question]- GTT4. Combustor efficiency
> Heat absorbed by the gas divided by the fuel energy supplied.


## Theory check

> [!question]- GTQ1. Does the ideal Brayton efficiency depend on the turbine inlet temperature?
> No; only on the pressure ratio (and $k$). The inlet temperature changes the work.

> [!question]- GTQ2. The ALCO key takes $c_p$ = 1.0 and the pack 1.005. What changes?
> Works, heat and flows by 0.5 %; every efficiency is unchanged.

> [!question]- GTQ3. In a real cycle, from which temperature is the heat added?
> The actual compressor exit $T_2'$, not the isentropic $T_2$.

> [!question]- GTQ4. ALCO No. 13 prints 31.19 %. What is the corrected value and why?
> 33.2 %; the key computed the heat added from the isentropic exit.

> [!question]- GTQ5. ALCO No. 12 prints 277 °C but solves with 227 °C. Which gives the keyed 79.8 %?
> 227 °C.
