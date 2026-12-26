---
type: drill-set
generated: drill_to_md
drill: thermo2-refrigeration-and-heat-pump-cycles
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Refrigeration and Heat Pump Cycles"
companion: "[[Refrigeration and Heat Pump Cycles - Reviewer]]"
tags:
  - drill
---
# Refrigeration and Heat Pump Cycles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Refrigeration and Heat Pump Cycles - Reviewer]].

## Formulas from memory

> [!question]- RH1F1. First-law energy balance for a refrigerator or heat pump cycle, plus $\text{COP}_R$, $\text{COP}_{HP}$, and their link for the same cycle
> $$Q_H = Q_L + W_{\text{net,in}}, \qquad \text{COP}_R = \frac{Q_L}{W_{\text{net,in}}}, \qquad \text{COP}_{HP} = \frac{Q_H}{W_{\text{net,in}}} = \text{COP}_R + 1$$ The $+1$ relation holds only for the same cycle operating between the same states.

> [!question]- RH1F2. Reversed Carnot COP for a refrigerator and for a heat pump
> $$\text{COP}_{R,\text{Carnot}} = \frac{T_L}{T_H - T_L}, \qquad \text{COP}_{HP,\text{Carnot}} = \frac{T_H}{T_H - T_L}$$ Both $T_L$ and $T_H$ must be absolute temperatures in K.

> [!question]- RH1F3. Board-fixed equivalents of 1 ton of refrigeration (TR), EER, kW/TR, and hp/TR
> $$1\ \text{TR} = 12{,}000\ \text{Btu/h} = 200\ \text{Btu/min} = 211\ \text{kJ/min} = 3.517\ \text{kW}$$ $$\text{EER} = 3.412\,\text{COP}_R, \qquad \text{kW/TR} = \frac{3.517}{\text{COP}_R}, \qquad \text{hp/TR} = \frac{4.715}{\text{COP}_R}$$

> [!question]- RH1F4. Ideal vapor-compression cycle specific quantities ($q_L$, $w_{\text{in}}$, $q_H$), throttling relation, and $\text{COP}_R$ / $\text{COP}_{HP}$
> $$q_L = h_1 - h_4, \quad w_{\text{in}} = h_2 - h_1, \quad q_H = h_2 - h_3, \quad h_4 = h_3$$ $$\text{COP}_R = \frac{h_1 - h_4}{h_2 - h_1}, \qquad \text{COP}_{HP} = \frac{h_2 - h_3}{h_2 - h_1}$$

> [!question]- RH1F5. Mass flow rate $\dot{m}$, compressor power $\dot{W}$, condenser heat $\dot{Q}_H$, and compressor suction volume flow $\dot{V}_1$
> $$\dot{m} = \frac{\dot{Q}_L}{h_1 - h_4}, \qquad \dot{W} = \dot{m}(h_2 - h_1), \qquad \dot{Q}_H = \dot{m}(h_2 - h_3) = \dot{Q}_L + \dot{W}, \qquad \dot{V}_1 = \dot{m} v_1$$ with $\dot{m}$ in kg/s, $h$ in kJ/kg, $\dot{Q}$ and $\dot{W}$ in kW, and $v_1$ in $\text{m}^3/\text{kg}$.

> [!question]- RH1F6. Compressor isentropic efficiency $\eta_C$, actual discharge enthalpy $h_2$, and cycle second-law efficiency $\eta_{II}$
> $$\eta_C = \frac{h_{2s} - h_1}{h_2 - h_1} \implies h_2 = h_1 + \frac{h_{2s} - h_1}{\eta_C}, \qquad \eta_{II} = \frac{\text{COP}}{\text{COP}_{\text{rev}}}$$

> [!question]- RH1F7. ASHRAE R-number formula for saturated halocarbons ($\text{C}_m\text{H}_n\text{F}_p\text{Cl}_q$) and for inorganic refrigerants (R-7xx)
> $$\text{R-}(m-1)(n+1)(p) \quad \text{with} \quad q = 2m + 2 - n - p$$ Drop a leading zero. Inorganic refrigerants use $700 + M$, where $M$ is molar mass (R-717 ammonia, R-718 water, R-744 $\text{CO}_2$).

> [!question]- RH1F8. Cascade refrigeration heat-exchanger coupling balance and overall $\text{COP}_R$
> $$\dot{m}_H(h_1 - h_4) = \dot{m}_L(h_6 - h_7), \qquad \text{COP}_R = \frac{\dot{m}_L(h_5 - h_8)}{\dot{m}_L(h_6 - h_5) + \dot{m}_H(h_2 - h_1)}$$ States 1 to 4 are the upper loop and 5 to 8 are the lower loop.

> [!question]- RH1F9. Two-stage vapor-compression cycle with flash chamber: intermediate pressure $P_m$, flash fraction $x$, mixing-chamber enthalpy $h_3$, $q_L$, and $w_{\text{in}}$
> $$P_m \approx \sqrt{P_e P_c}, \qquad x = \frac{h_6 - h_7}{h_9 - h_7}, \qquad h_3 = (1 - x)h_2 + x h_9$$ $$q_L = (1 - x)(h_1 - h_8), \qquad w_{\text{in}} = (1 - x)(h_2 - h_1) + (h_4 - h_3)$$ per kg flowing through the condenser and high-stage compressor.

> [!question]- RH1F10. Single compressor serving two evaporators (A and B) with a back-pressure valve, and Linde-Hampson liquefaction yield $y$
> $$\dot{m}_A = \frac{\dot{Q}_A}{h_A - h_3}, \quad \dot{m}_B = \frac{\dot{Q}_B}{h_B - h_3}, \quad h_1 = \frac{\dot{m}_A h_A + \dot{m}_B h_B}{\dot{m}_A + \dot{m}_B}$$ $$y = \frac{h_1 - h_2}{h_1 - h_f}$$ where $h_1$ and $h_2$ are gas enthalpies at ambient temperature (low and high pressure).

> [!question]- RH1F11. Ideal gas refrigeration (reversed Brayton) cycle temperatures, $q_L$, $w_{\text{net,in}}$, $\text{COP}_R$, and regenerator balance
> $$\frac{T_2}{T_1} = \frac{T_3}{T_4} = r^{(k-1)/k}, \quad q_L = c_p(T_1 - T_4), \quad w_{\text{net,in}} = c_p(T_2 - T_1) - c_p(T_3 - T_4)$$ $$\text{COP}_R = \frac{1}{r^{(k-1)/k} - 1}; \qquad \text{with regenerator: } T_3 - T_4 = T_1 - T_6, \quad q_L = c_p(T_6 - T_5)$$

> [!question]- RH1F12. Actual and reversible COP of an absorption refrigeration system
> $$\text{COP}_{\text{abs}} = \frac{Q_L}{Q_{\text{gen}} + W_{\text{pump}}} \approx \frac{Q_L}{Q_{\text{gen}}}, \qquad \text{COP}_{\text{abs,rev}} = \left(1 - \frac{T_0}{T_s}\right)\left(\frac{T_L}{T_0 - T_L}\right)$$ with $T_s$ (heat source), $T_0$ (surroundings), and $T_L$ (cold space) in K.


## Problems with fresh numbers

### RH1P1

A reversed Carnot cycle operates between a cold space at -20 $^\circ\text{C}$ and a hot sink at 35 $^\circ\text{C}$. As a refrigerator, it carries a cooling load of 7.5 TR (use $1\ \text{TR} = 3.517\ \text{kW}$ and $\text{hp/TR} = 4.715/\text{COP}_R$).

> [!question]- Part 1. Find the COP as a refrigerator ($\text{COP}_R$) and as a heat pump ($\text{COP}_{HP}$).
> **Hint**
>
> Convert both temperatures to kelvin first, then use $\text{COP}_R = T_L/(T_H - T_L)$ and $\text{COP}_{HP} = \text{COP}_R + 1$.
>
> **Work**
>
> $T_L = 253.15\ \text{K}$, $T_H = 308.15\ \text{K}$. $\text{COP}_R = 253.15/(308.15 - 253.15) = 4.60$; $\text{COP}_{HP} = 4.60 + 1 = 5.60$.
>
> **Answer:** $COP_R = 4.603$; $COP_HP = 5.603$

> [!question]- Part 2. Find the compressor power input $\dot{W}$ and the condenser heat rejection $\dot{Q}_H$, both in kW.
> **Hint**
>
> $\dot{Q}_L = \text{TR} \times 3.517$, $\dot{W} = \dot{Q}_L/\text{COP}_R$, and $\dot{Q}_H = \dot{Q}_L + \dot{W}$.
>
> **Work**
>
> $\dot{Q}_L = 7.5 \times 3.517 = 26.38\ \text{kW}$; $\dot{W} = 26.38/4.603 = 5.73\ \text{kW}$; $\dot{Q}_H = 26.38 + 5.73 = 32.11\ \text{kW}$.
>
> **Answer:** $W = 5.731$ kW; $Q_H = 32.11$ kW

> [!question]- Part 3. Find the power per ton in kW/TR and in hp/TR.
> **Hint**
>
> $\text{kW/TR} = 3.517/\text{COP}_R$ and $\text{hp/TR} = 4.715/\text{COP}_R$.
>
> **Work**
>
> $\text{kW/TR} = 3.517/4.603 = 0.764$; $\text{hp/TR} = 4.715/4.603 = 1.024$.
>
> **Answer:** $kW/TR = 0.7641$ kW/TR; $hp/TR = 1.024$ hp/TR

### RH1P2

An ideal vapor-compression plant delivers 80 kW of cooling. The refrigerant enthalpies are $h_1 = 390$ kJ/kg at the compressor inlet, $h_2 = 418$ kJ/kg at the condenser entrance, and $h_3 = 244$ kJ/kg at the condenser exit.

> [!question]- Part 1. Find the refrigerant mass flow rate $\dot{m}$ (in kg/s) and the compressor power $\dot{W}$ (in kW).
> **Hint**
>
> Set $h_4 = h_3$, then $\dot{m} = \dot{Q}_L/(h_1 - h_4)$ and $\dot{W} = \dot{m}(h_2 - h_1)$.
>
> **Work**
>
> $q_L = 390 - 244 = 146\ \text{kJ/kg}$; $\dot{m} = 80/146 = 0.548\ \text{kg/s}$; $\dot{W} = 0.5479(418 - 390) = 15.34\ \text{kW}$.
>
> **Answer:** $m_dot = 0.5479$ kg/s; $W = 15.34$ kW

> [!question]- Part 2. Find the cooling $\text{COP}_R$ and the energy efficiency ratio ($\text{EER}$ in Btu/(h$\cdot$W)).
> **Hint**
>
> $\text{COP}_R = (h_1 - h_4)/(h_2 - h_1)$ and $\text{EER} = 3.412\,\text{COP}_R$.
>
> **Work**
>
> $\text{COP}_R = 146/(418 - 390) = 5.21$; $\text{EER} = 3.412 \times 5.214 = 17.79$.
>
> **Answer:** $COP_R = 5.214$; $EER = 17.79$ Btu/(h*W)

> [!question]- Part 3. Find the rate of heat rejection in the condenser $\dot{Q}_H$ (in kW).
> **Hint**
>
> $\dot{Q}_H = \dot{m}(h_2 - h_3) = \dot{Q}_L + \dot{W}$.
>
> **Work**
>
> $\dot{Q}_H = 80 + 15.34 = 95.34\ \text{kW}$.
>
> **Answer:** $Q_H = 95.34$ kW

### RH1P3

An actual vapor-compression refrigerator carrying 12 TR ($1\ \text{TR} = 3.517\ \text{kW}$) operates between saturation temperatures of -20 $^\circ\text{C}$ and 45 $^\circ\text{C}$. Superheated vapor enters the compressor at $h_1 = 256$ kJ/kg, isentropic compression gives $h_{2s} = 300$ kJ/kg, subcooled liquid leaves the condenser at $h_3 = 96$ kJ/kg, and the compressor isentropic efficiency is $\eta_C = 0.84$.

> [!question]- Part 1. Find the actual compressor discharge enthalpy $h_2$ (in kJ/kg).
> **Hint**
>
> $h_2 = h_1 + (h_{2s} - h_1)/\eta_C$.
>
> **Work**
>
> $h_2 = 256 + (300 - 256)/0.84 = 308.38\ \text{kJ/kg}$.
>
> **Answer:** $h_2 = 308.38$ kJ/kg

> [!question]- Part 2. Find the actual $\text{COP}_R$ and compressor power input $\dot{W}$ (in kW).
> **Hint**
>
> $q_L = h_1 - h_3$, $w_{\text{in}} = h_2 - h_1$, $\text{COP}_R = q_L/w_{\text{in}}$, and $\dot{W} = \dot{Q}_L/\text{COP}_R$.
>
> **Work**
>
> $q_L = 256 - 96 = 160.00\ \text{kJ/kg}$; $w_{\text{in}} = 308.38 - 256 = 52.38\ \text{kJ/kg}$; $\text{COP}_R = 160.00/52.38 = 3.05$; $\dot{W} = (12 \times 3.517)/3.055 = 13.82\ \text{kW}$.
>
> **Answer:** $COP_R = 3.055$; $W = 13.82$ kW

> [!question]- Part 3. Find the second-law efficiency $\eta_{II}$ (in %) relative to a reversed Carnot cycle between -20 $^\circ\text{C}$ and 45 $^\circ\text{C}$.
> **Hint**
>
> $\text{COP}_{\text{Carnot}} = T_L/(T_H - T_L)$ in K, and $\eta_{II} = (\text{COP}_R/\text{COP}_{\text{Carnot}}) \times 100\%$.
>
> **Work**
>
> $\text{COP}_{\text{Carnot}} = 253.15/(318.15 - 253.15) = 3.895$; $\eta_{II} = (3.055/3.895) \times 100 = 78.4\%$.
>
> **Answer:** $eta_II = 78.43$ %

### RH1P4

A house loses heat at 48000 kJ/h in winter. A heat pump with $\text{COP}_{HP} = 4.0$ holds the indoor space at 23 $^\circ\text{C}$ while outdoor air is at -6 $^\circ\text{C}$.

> [!question]- Part 1. Find the electric power input $\dot{W}$ and the heat rate absorbed from outdoors $\dot{Q}_L$, both in kW.
> **Hint**
>
> Convert $\dot{Q}_H$ from kJ/h to kW by dividing by 3600, then $\dot{W} = \dot{Q}_H/\text{COP}_{HP}$ and $\dot{Q}_L = \dot{Q}_H - \dot{W}$.
>
> **Work**
>
> $\dot{Q}_H = 48000/3600 = 13.33\ \text{kW}$; $\dot{W} = 13.33/4.0 = 3.33\ \text{kW}$; $\dot{Q}_L = 13.33 - 3.33 = 10.00\ \text{kW}$.
>
> **Answer:** $W = 3.333$ kW; $Q_L = 10.00$ kW

> [!question]- Part 2. What percentage of electricity does the heat pump save compared with electric resistance heating ($\text{COP} = 1$)?
> **Hint**
>
> Savings $= (1 - 1/\text{COP}_{HP}) \times 100\%$.
>
> **Work**
>
> $\text{Savings} = (1 - 1/4.0) \times 100 = 75.00\%$.
>
> **Answer:** $Savings = 75.00$ %

> [!question]- Part 3. Find the maximum possible (Carnot) heating COP between these two temperatures.
> **Hint**
>
> $\text{COP}_{HP,\max} = T_H/(T_H - T_L)$ in K.
>
> **Work**
>
> $\text{COP}_{HP,\max} = 296.15/(296.15 - 267.15) = 10.21$.
>
> **Answer:** $COP_HP,max = 10.21$

### RH1P5

A two-stage vapor-compression refrigerator with a flash chamber and mixing chamber operates between $P_e = 110$ kPa and $P_c = 1250$ kPa at the geometric-mean intermediate pressure $P_m$. Per kg through the high-stage loop, the enthalpies are: low-stage inlet $h_1 = 238$ kJ/kg, low-stage exit $h_2 = 272$ kJ/kg, flash vapor $h_9 = 248$ kJ/kg, flash liquid $h_7 = h_8 = 56$ kJ/kg, condenser exit $h_5 = h_6 = 104$ kJ/kg, and high-stage compressor rise $h_4 - h_3 = 22$ kJ/kg.

> [!question]- Part 1. Find the intermediate pressure $P_m$ (in kPa) and the flash fraction $x$.
> **Hint**
>
> $P_m = \sqrt{P_e P_c}$ and $x = (h_6 - h_7)/(h_9 - h_7)$.
>
> **Work**
>
> $P_m = \sqrt{ 110 \times 1250 } = 370.8\ \text{kPa}$; $x = (104 - 56)/(248 - 56) = 0.250$.
>
> **Answer:** $P_m = 370.8$ kPa; $x = 0.2500$

> [!question]- Part 2. Find the mixed suction enthalpy $h_3$ entering the high-pressure compressor (in kJ/kg).
> **Hint**
>
> $h_3 = (1 - x)h_2 + x h_9$.
>
> **Work**
>
> $h_3 = (1 - 0.2500)(272) + (0.2500)(248) = 266.00\ \text{kJ/kg}$.
>
> **Answer:** $h_3 = 266.00$ kJ/kg

> [!question]- Part 3. Find the cooling effect per high-stage kg $q_L$ (in kJ/kg) and the cycle $\text{COP}_R$.
> **Hint**
>
> $q_L = (1 - x)(h_1 - h_8)$ and $w_{\text{in}} = (1 - x)(h_2 - h_1) + (h_4 - h_3)$.
>
> **Work**
>
> $q_L = (1 - 0.2500)(238 - 56) = 136.50\ \text{kJ/kg}$; $w_{\text{in}} = (1 - 0.2500)(272 - 238) + 22 = 47.50\ \text{kJ/kg}$; $\text{COP}_R = 136.50/47.50 = 2.87$.
>
> **Answer:** $q_L = 136.50$ kJ/kg; $COP_R = 2.874$

### RH1P6

An air-standard gas refrigeration (reversed Brayton) cycle operates at a pressure ratio of $r = 3.0$. Air ($c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$) enters the compressor at $T_1 = -5\ ^\circ\text{C}$ and leaves the heat exchanger at $T_3 = 30\ ^\circ\text{C}$. For the actual cycle, $\eta_C = 0.90$ and $\eta_T = 0.82$.

> [!question]- Part 1. For the ideal cycle, find the turbine exit temperature $T_4$ (in $^\circ\text{C}$) and $\text{COP}_{R,\text{ideal}}$.
> **Hint**
>
> $T_4 = T_3 / r^{(k-1)/k}$ in K, then subtract 273.15; $\text{COP}_{R,\text{ideal}} = 1/(r^{(k-1)/k} - 1)$.
>
> **Work**
>
> $r^{(k-1)/k} = 3.0^{0.2857} = 1.3687$; $T_4 = 303.15/1.3687 = 221.48\ \text{K} = -51.7\ ^\circ\text{C}$; $\text{COP}_{R,\text{ideal}} = 1/(1.3687 - 1) = 2.71$.
>
> **Answer:** $T_4 = -51.67$ deg C; $COP_ideal = 2.712$

> [!question]- Part 2. For the actual cycle, find the turbine exit temperature $T_{4a}$ (in $^\circ\text{C}$) and the actual $\text{COP}_R$.
> **Hint**
>
> $T_{2a} = T_1 + (T_2 - T_1)/\eta_C$, $T_{4a} = T_3 - \eta_T(T_3 - T_4)$, then $\text{COP}_R = (T_1 - T_{4a})/[(T_{2a} - T_1) - (T_3 - T_{4a})]$.
>
> **Work**
>
> $T_{2a} = 378.01\ \text{K}$, $T_{4a} = 236.18\ \text{K} = -37.0\ ^\circ\text{C}$; $q_L = 32.1\ \text{kJ/kg}$, $w_{\text{net}} = 43.1\ \text{kJ/kg}$, $\text{COP}_R = 0.75$.
>
> **Answer:** $T_4a = -36.97$ deg C; $COP_actual = 0.7453$

### RH1P7

An absorption refrigeration plant removes 110 kW from a cold space at -15 $^\circ\text{C}$, rejects heat to surroundings at 24 $^\circ\text{C}$, and receives heat in the generator from a source at 120 $^\circ\text{C}$. Its actual COP is 0.65.

> [!question]- Part 1. Find the maximum reversible absorption COP ($\text{COP}_{\text{abs,rev}}$) and the minimum required generator heat input $\dot{Q}_{\text{gen,min}}$ (in kW).
> **Hint**
>
> $\text{COP}_{\text{abs,rev}} = (1 - T_0/T_s)\,T_L/(T_0 - T_L)$ in K, then $\dot{Q}_{\text{gen,min}} = \dot{Q}_L/\text{COP}_{\text{abs,rev}}$.
>
> **Work**
>
> $\text{COP}_{\text{abs,rev}} = (1 - 297.15/393.15)(258.15/(297.15 - 258.15)) = 1.62$; $\dot{Q}_{\text{gen,min}} = 110/1.616 = 68.1\ \text{kW}$.
>
> **Answer:** $COP_abs,rev = 1.616$; $Q_gen,min = 68.06$ kW

> [!question]- Part 2. Find the actual generator heat input $\dot{Q}_{\text{gen}}$ (in kW).
> **Hint**
>
> $\dot{Q}_{\text{gen}} \approx \dot{Q}_L/\text{COP}_{\text{abs}}$.
>
> **Work**
>
> $\dot{Q}_{\text{gen}} = 110/0.65 = 169.2\ \text{kW}$.
>
> **Answer:** $Q_gen = 169.2$ kW


## Terms

> [!question]- RH1T1. Refrigerator vs. heat pump
> Both are cyclic devices that absorb $Q_L$ from a cold space using work $W_{\text{net,in}}$ and reject $Q_H = Q_L + W_{\text{net,in}}$ to a hot space. A refrigerator targets cooling ($Q_L$), while a heat pump targets heating ($Q_H$).

> [!question]- RH1T2. Coefficient of performance (COP)
> The dimensionless ratio of desired heat transfer ($Q_L$ or $Q_H$) to net work input $W_{\text{net,in}}$. It is an energy ratio, not a thermal efficiency, and can exceed 1.

> [!question]- RH1T3. Ton of refrigeration (TR)
> A board-fixed cooling rate equal to 12,000 Btu/h, 200 Btu/min, 211 kJ/min, or 3.517 kW (the rate of heat needed to melt one short ton of ice in 24 hours).

> [!question]- RH1T4. Energy efficiency ratio (EER)
> The cooling rate in Btu/h divided by the electric power input in watts: $\text{EER} = 3.412\,\text{COP}_R$.

> [!question]- RH1T5. Refrigerating effect ($q_L$)
> The heat absorbed in the evaporator per kilogram of refrigerant, $q_L = h_1 - h_4$. Flash vapor formed during throttling lowers it below the full latent heat $h_{fg}$.

> [!question]- RH1T6. Superheating and subcooling in a vapor-compression cycle
> Superheating warms evaporator-exit vapor above saturation so no liquid slugs enter the compressor. Subcooling cools condenser-exit liquid below saturation, lowering $h_3 = h_4$ and raising $q_L$.

> [!question]- RH1T7. Ozone depletion potential (ODP) and global-warming potential (GWP)
> ODP measures ozone destruction per kg relative to R-11 (ODP = 1) and comes from chlorine in the molecule. GWP measures warming effect per kg relative to $\text{CO}_2$ over a set horizon (usually 100 years).

> [!question]- RH1T8. Four-way reversing valve
> A valve in a heat pump that swaps which coil acts as the evaporator and which acts as the condenser so one unit can heat in winter and cool in summer without reversing compressor flow.

> [!question]- RH1T9. Cascade refrigeration system
> Two or more complete vapor-compression cycles coupled in series by a cascade heat exchanger (condenser of the lower loop, evaporator of the upper loop) for temperatures below about $-40\ ^\circ\text{C}$.

> [!question]- RH1T10. Flash chamber and back-pressure valve (BPV)
> A flash chamber is an intermediate-pressure separator that removes flash vapor before the evaporator so only liquid fraction $(1 - x)$ flows to the evaporator. A back-pressure valve throttles vapor from a warmer evaporator down to a colder evaporator's suction pressure in a single-compressor plant.

> [!question]- RH1T11. Linde-Hampson system and absorption refrigeration
> The Linde-Hampson system liquefies a real gas by compression, ambient cooling, counterflow heat exchange, and throttling below its inversion temperature. Absorption refrigeration replaces compressor work with heat using an absorber, liquid pump, and generator (ammonia-water or LiBr-water).


## Theory check

> [!question]- RH1C1. Why is the reversed Carnot cycle not built in practice for vapor refrigeration?
> Isentropic compression (1-2) would compress a wet two-phase mixture, which damages the compressor with liquid droplets and is hard to control, and isentropic expansion (3-4) would require a costly two-phase turbine whose small recovered work does not justify its cost.

> [!question]- RH1C2. What happens to refrigerating effect, compressor work, COP, and suction volume flow when evaporator temperature drops at fixed condensing temperature?
> Refrigerating effect falls (more flash vapor at the valve), compressor work per kg rises (higher pressure ratio), COP drops sharply (about 3% per kelvin near $-10\ ^\circ\text{C}$), and suction specific volume rises, requiring a larger compressor.

> [!question]- RH1C3. Why does subcooling condenser liquid almost always improve COP, whereas superheating suction vapor is done mainly for safety?
> Subcooling lowers $h_3 = h_4$ and increases $q_L = h_1 - h_4$ with zero extra compressor work. Superheating increases suction specific volume and compressor work; its primary job is preventing liquid slugging in the compressor.

> [!question]- RH1C4. Why should a refrigerant's normal boiling point be lower than the lowest evaporator temperature?
> A boiling point below the evaporator temperature keeps the evaporator pressure above atmospheric (101.3 kPa), preventing outside air and moisture from leaking into the system.

> [!question]- RH1C5. What makes ammonia (R-717) and carbon dioxide (R-744) stand out in refrigerant selection?
> Ammonia has a very high enthalpy of vaporization (about 1,300 kJ/kg at $-10\ ^\circ\text{C}$) and zero ODP/GWP, but it is toxic (class B2L) and attacks copper alloys. $\text{CO}_2$ has a low critical temperature ($31.0\ ^\circ\text{C}$), so warm-air plants must run transcritical or use it in the low stage of a cascade.

> [!question]- RH1C6. Why can the lower loop of a cascade system not condense at the exact same temperature as the upper loop's evaporator?
> Heat flows only down a temperature gradient, so the lower loop must condense 5 to 10 K above the upper loop's evaporating temperature to drive heat across the cascade heat exchanger.

> [!question]- RH1C7. Why does a Linde-Hampson system produce zero liquid for an ideal gas?
> The liquefaction yield is $y = (h_1 - h_2)/(h_1 - h_f)$. For an ideal gas, enthalpy depends only on temperature, so $h_1 = h_2$ at ambient temperature and $y = 0$; real gases liquefy only below their inversion temperature where $(\partial h/\partial P)_T < 0$.

> [!question]- RH1C8. In a gas refrigeration (reversed Brayton) cycle, how does raising the pressure ratio affect COP, and what is the real purpose of adding a regenerator?
> Raising the pressure ratio lowers the ideal COP because $\text{COP}_R = 1/(r^{(k-1)/k} - 1)$, though it reaches a colder turbine exit temperature. Adding a regenerator does not raise COP; it lowers the minimum temperature the cycle can reach for cryogenic cooling.

> [!question]- RH1C9. How do ammonia-water and LiBr-water absorption systems differ, and which vessels reject vs. absorb heat?
> Ammonia-water uses ammonia as refrigerant (works below $0\ ^\circ\text{C}$ and needs a rectifier to strip water vapor), while LiBr-water uses water as refrigerant (stays above $0\ ^\circ\text{C}$ for air conditioning). The evaporator and generator absorb heat; the absorber and condenser reject heat.
