---
type: drill-set
generated: drill_to_md
drill: ppe-condensers-cooling-towers-bfp
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Condensers, Cooling Towers and Feedwater Pumps"
companion: "[[Condensers, Cooling Towers and Feedwater Pumps]]"
tags:
  - drill
---
# Condensers, Cooling Towers and Feedwater Pumps - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Condensers, Cooling Towers and Feedwater Pumps]].

## Formulas from memory

> [!question]- mem-vac-eff. Write the formula for **vacuum efficiency** ($e_v$) in terms of $P_{\text{atm}}$, $P_{\text{total}}$, and $P_{\text{sat}}$.
> $e_v = \dfrac{P_{\text{atm}} - P_{\text{total}}}{P_{\text{atm}} - P_{\text{sat}}} = \dfrac{\text{actual vacuum}}{\text{ideal vacuum}}$ (always $\le 1$, never inverted).

> [!question]- mem-corr-vac. How do you compute **corrected vacuum** ($V_{\text{corr}}$) referred to a standard 760 mmHg barometer?
> $V_{\text{corr}} = 760 - (P_{\text{barometer}} - V_{\text{actual}})$ in mmHg.

> [!question]- mem-cond-eff. Write the formula for **condenser efficiency** ($\eta_c$) and **terminal temperature difference** (TTD).
> $\eta_c = \dfrac{t_2 - t_1}{T_{\text{sat}} - t_1} = 1 - \dfrac{\theta_2}{\theta_1}$; $\quad \text{TTD} = \theta_2 = T_{\text{sat}} - t_2$.

> [!question]- mem-cond-tubes. Write the relations for condenser **heat-transfer surface** $A$, **tubes per pass** $n$, **total tubes** $N$, and **tube length** $L$.
> $A = \dfrac{\dot Q}{U\cdot\text{LMTD}}$; $\quad n = \dfrac{\dot V_w}{(\pi/4)d_i^2 V_w}$; $\quad N = (\text{passes})\,n$; $\quad L = \dfrac{A}{N\pi d_o}$.

> [!question]- mem-ct-perf. Write the cooling tower **range**, **approach**, **effectiveness**, and **blowdown** (neglecting drift) at $C$ cycles of concentration.
> $\text{Range} = t_{\text{hot}} - t_{\text{cold}}$; $\quad \text{Approach} = t_{\text{cold}} - t_{wb}$; $\quad \eta_{ct} = \dfrac{\text{Range}}{\text{Range} + \text{Approach}}$; $\quad \dot m_{\text{blowdown}} = \dfrac{\dot m_{\text{evap}}}{C - 1}$.

> [!question]- mem-bfp-work. Write the **isentropic pump work** $w_{p,s}$ and **actual pump power input** $W_{p,\text{in}}$ for a boiler feed pump.
> $w_{p,s} = v_1(P_2 - P_1)$ in kJ/kg (with $P$ in kPa); $\quad W_{p,\text{in}} = \dfrac{\dot m\,w_{p,s}}{e_p}$ in kW.


## Terms and theory checks

> [!question]- th-air-coolest. Why is non-condensable air drawn off from the **coolest part** of a surface condenser?
> Total pressure $P_c = P_s + P_a$ is nearly uniform. Where temperature is lowest, $P_s = P_{\text{sat}}(T)$ is lowest, so $P_a$ and the air-to-steam ratio are highest there. Extracting at that point removes the most air with the least steam, reducing ejector load.

> [!question]- th-barometric-leg. Why must a **barometric (high-level) jet condenser** stand more than about 10.3 m above its hot well?
> The water column in the tail pipe balances atmospheric pressure against the condenser vacuum: $h = (P_{\text{atm}} - P_c)/(\rho g) \le 10.33\ \text{m}$. If the pipe were shorter, atmospheric pressure would push water up into the condenser and flood the turbine.

> [!question]- th-surf-vs-jet. Compare **surface** and **jet** condensers on condensate purity, cooling water quality, and cooling water quantity.
> Surface: pure condensate returned to boiler, impure cooling water allowed, larger cooling water flow. Jet: streams mix so condensate is wasted unless cooling water is pure, smaller cooling water flow, lower vacuum.

> [!question]- th-ct-wetbulb. Why does a cooling tower's **condenser pressure** rise in the wet season even when the tower's **approach** stays at 4 °C?
> Approach is measured above the wet-bulb temperature, which is higher in humid weather. Leaving water is 4 °C above a higher wet bulb, so condenser cooling water is warmer, raising $T_{\text{sat}}$ and condenser back pressure.

> [!question]- th-bfp-deaerator. Why is the **deaerator** placed well above the boiler feed pump suction?
> Water leaving the deaerator is saturated liquid ($P_0 = P_v$). Static elevation above the pump suction provides the $\text{NPSH}_A$ needed to prevent flashing and cavitation at the first-stage impeller eye.


## Worked examples with fresh numbers

### num-vac-eff

Vacuum efficiency and partial pressure of air

A surface condenser operates at a vacuum of 640 mmHg with exhaust steam entering at 45.81 °C ($P_{\text{sat}} = 10.00\ \text{kPa}$). The barometric reading is 765 mmHg.

> [!question]- Part 1. Find the vacuum efficiency in %.
> **Hint**
>
> Convert $P_{\text{sat}} = 10\ \text{kPa}$ to mmHg using $760/101.325$, then divide actual vacuum by $(P_{\text{bar}} - P_{\text{sat}})$.
>
> **Work**
>
> $P_{\text{sat}} = 10(760/101.325) = 75.01\ \text{mmHg}$. $e_v = 640/(765 - 75.01) = 92.75\%$.
>
> **Answer:** $e_v = 92.75445237$ %

> [!question]- Part 2. Find the partial pressure of the air in kPa.
> **Hint**
>
> Find total absolute pressure $P_{\text{total}} = P_{\text{bar}} - \text{vacuum}$, convert to kPa, and subtract $P_{\text{sat}}$.
>
> **Work**
>
> $P_{\text{total}} = (765 - 640)(101.325/760) = 16.67\ \text{kPa}$; $P_a = 16.67 - 10.00 = 6.67\ \text{kPa}$.
>
> **Answer:** $P_a = 6.665296053$ kPa

### num-cond-trial

Condenser trial: corrected vacuum, condenser efficiency, and exhaust enthalpy

During a condenser trial, the observed vacuum is 665 mmHg at a barometer reading of 762 mmHg. Condensing steam temperature is 36.2 °C, hot-well temperature is 30.0 °C ($h_f = 125.74\ \text{kJ/kg}$), condensate flow is 1,840 kg/h, and 1,150 kg/min of cooling water warms from 20 °C to 33 °C ($c_{pw} = 4.186\ \text{kJ/kg·K}$).

> [!question]- Part 1. Find the corrected vacuum referred to a 760 mmHg barometer (in mmHg).
> **Hint**
>
> Subtract the absolute pressure $(P_{\text{bar}} - V_{\text{actual}})$ from 760 mmHg.
>
> **Work**
>
> $V_{\text{corr}} = 760 - (762 - 665) = 663.0\ \text{mmHg}$.
>
> **Answer:** $V_corr = 663$ mmHg

> [!question]- Part 2. Find the condenser efficiency in %.
> **Hint**
>
> Divide the cooling water rise $(t_2 - t_1)$ by the maximum possible rise $(T_{\text{sat}} - t_1)$.
>
> **Work**
>
> $\eta_c = \dfrac{33 - 20}{36.2 - 20} = 80.25\%$.
>
> **Answer:** $eta_c = 80.24691358$ %

> [!question]- Part 3. Find the enthalpy of the exhaust steam entering the condenser (in kJ/kg).
> **Hint**
>
> Equate $\dot Q = \dot m_w c_{pw}(t_2 - t_1)$ in kJ/h to $\dot m_s(h_s - h_f)$.
>
> **Work**
>
> $\dot Q = 1,150(60)(4.186)(33 - 20) = 3,754,842\ \text{kJ/h}$; $h_s = 125.74 + 3,754,842/1,840 = 2,166.41\ \text{kJ/kg}$.
>
> **Answer:** $h_s = 2166.415$ kJ/kg

### num-cond-design

Surface condenser heat balance, LMTD, and two-pass tube sizing

A two-pass surface condenser receives 45 kg/s of exhaust steam with enthalpy 2,240 kJ/kg and condenses it at $T_{\text{sat}} = 45.81\ ^\circ\text{C}$ ($h_f = 191.81\ \text{kJ/kg}$). Cooling water ($c_{pw} = 4.187\ \text{kJ/kg·K}$, $\rho = 995\ \text{kg/m}^3$) enters at 26 °C and leaves at 34 °C at a tube velocity of 2.2 m/s. Tubes have $d_o = 25\ \text{mm}$ and $d_i = 22\ \text{mm}$, and $U = 3,600\ \text{W/m}^2\text{·K}$.

> [!question]- Part 1. Find the cooling water mass flow rate in kg/s.
> **Hint**
>
> $\dot m_w = \dot m_s(h_s - h_f) / [c_{pw}(t_2 - t_1)]$.
>
> **Work**
>
> $\dot Q = 45(2,240 - 191.81) = 92,168.6\ \text{kW}$; $\dot m_w = 92,168.6/[4.187(34 - 26)] = 2,751.6\ \text{kg/s}$.
>
> **Answer:** $m_w = 2751.628553$ kg/s

> [!question]- Part 2. Find the required heat-transfer surface area in m².
> **Hint**
>
> Compute $\theta_1 = 45.81 - t_1$, $\theta_2 = 45.81 - t_2$, $\text{LMTD}$, and $A = \dot Q/(U\cdot\text{LMTD})$ (converting $\dot Q$ to W).
>
> **Work**
>
> $\theta_1 = 19.81\ ^\circ\text{C}$, $\theta_2 = 11.81\ ^\circ\text{C}$, $\text{LMTD} = 15.47\ ^\circ\text{C}$; $A = (92,168.6\times 1000)/(3,600\times 15.47) = 1,655.3\ \text{m}^2$.
>
> **Answer:** $A = 1655.322293$ m²

> [!question]- Part 3. Find the total number of tubes in the two-pass condenser.
> **Hint**
>
> Divide $\dot V_w = \dot m_w/\rho$ by $a_t V_w$ (using $d_i = 0.022\ \text{m}$), then multiply by 2 passes.
>
> **Work**
>
> $a_t = \tfrac{\pi}{4}(0.022)^2 = 0.000380\ \text{m}^2$; $N = 2\times \dfrac{2.765}{(0.000380)(2.2)} = 6,614\ \text{tubes}$.
>
> **Answer:** $N = 6613.613306$ tubes

> [!question]- Part 4. Find the required tube length in m.
> **Hint**
>
> Use $L = A / (N \pi d_o)$ with $d_o = 0.025\ \text{m}$.
>
> **Work**
>
> $L = \dfrac{1,655.3}{(6,614)\pi(0.025)} = 3.19\ \text{m}$.
>
> **Answer:** $L = 3.186793218$ m

### num-ct-perf

Cooling tower range, approach, effectiveness, and blowdown

A cooling tower cools circulating water from 36 °C to 29 °C when the entering air wet-bulb temperature is 25 °C. Evaporation loss is 1.20 kg/s, drift is neglected, and the tower runs at 4 cycles of concentration.

> [!question]- Part 1. Find the cooling tower effectiveness in %.
> **Hint**
>
> $\eta_{ct} = \text{Range}/(\text{Range} + \text{Approach})$.
>
> **Work**
>
> $\text{Range} = 36 - 29 = 7\ ^\circ\text{C}$; $\text{Approach} = 29 - 25 = 4\ ^\circ\text{C}$; $\eta_{ct} = 7/(7 + 4) = 63.64\%$.
>
> **Answer:** $eta_ct = 63.63636364$ %

> [!question]- Part 2. Find the total make-up water flow rate in kg/s.
> **Hint**
>
> Compute blowdown $= \dot m_{\text{evap}}/(C - 1)$ and add it to evaporation.
>
> **Work**
>
> $\dot m_{\text{blowdown}} = 1.20/(4 - 1) = 0.400\ \text{kg/s}$; $\dot m_{\text{makeup}} = 1.20 + 0.400 = 1.600\ \text{kg/s}$.
>
> **Answer:** $m_makeup = 1.6$ kg/s

### num-bfp-work

Boiler feed pump work with line pressure loss and power input

A boiler feed pump draws 160 kg/s of saturated water at $P_1 = 7\ \text{kPa}$ ($v_1 = 0.0010074\ \text{m}^3/\text{kg}$) and delivers it to a turbine inlet at 14.5 MPa. Pressure losses across the feed line, boiler, and superheater total 2.0 MPa, and pump efficiency is 75 %.

> [!question]- Part 1. Find the actual pump work in kJ/kg.
> **Hint**
>
> Add the line loss to turbine inlet pressure to get $P_2$, compute $w_{p,s} = v_1(P_2 - P_1)$, then divide by $e_p$.
>
> **Work**
>
> $P_2 = (14.5 + 2.0)\times 1000 = 16,500\ \text{kPa}$; $w_{p,s} = 0.0010074(16,500 - 7) = 16.62\ \text{kJ/kg}$; $w_p = 16.62/(75/100) = 22.15\ \text{kJ/kg}$.
>
> **Answer:** $w_p = 22.1533976$ kJ/kg

> [!question]- Part 2. Find the pump power input in kW.
> **Hint**
>
> Multiply actual specific work $w_p$ by mass flow rate $\dot m$.
>
> **Work**
>
> $W_{p,\text{in}} = (160)(22.15) = 3,545\ \text{kW}$.
>
> **Answer:** $W_p,in = 3544.543616$ kW
