---
type: drill-set
generated: drill_to_md
drill: ipe-plant-air
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE 11.3 Compressed Air and Industrial Gas Systems"
companion: "[[Compressed Air and Industrial Gas Systems]]"
tags:
  - drill
---
# Compressed Air and Industrial Gas Systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Compressed Air and Industrial Gas Systems]].

## Formulas from memory

> [!question]- IPA_F1. Site intake FAD from standard air demand
> $Q_{\text{site}} = Q_{\text{std}}\left(\dfrac{P_{\text{std}}}{P_1}\right)\left(\dfrac{T_1}{T_{\text{std}}}\right)$, with absolute pressures and temperatures

> [!question]- IPA_F2. Plant compressed-air design demand with load, simultaneity, leak, and expansion factors
> $Q_{\text{design}} = \left(\sum N_i Q_i LF_i\right) u_{\text{sim}} (1 + f_{\text{leak}})(1 + f_{\text{exp}})$

> [!question]- IPA_F3. Air receiver storage volume for a given hold time and pressure drop
> $V = \dfrac{Q_{\text{net}}\,P_{\text{atm}}\,t}{P_{\max} - P_{\min}}$ ($Q_{\text{net}}$ in free air rate, consistent time and pressure units)

> [!question]- IPA_F4. Receiver pump-up (charging) time between two pressures
> $t_{\text{pump}} = \dfrac{V\,(P_2 - P_1)}{Q_{\text{FAD}}\,P_{\text{atm}}}$

> [!question]- IPA_F5. ASME Section VIII Div. 1 (UG-27) cylindrical shell thickness
> $t = \dfrac{P\,R}{S\,E - 0.6\,P} + C$, where $R$ is inside radius and $E$ is longitudinal weld joint efficiency

> [!question]- IPA_F6. Elementary thin-wall hoop stress shortcut for a cylindrical air receiver
> $t = \dfrac{P\,D}{2\,S}$ (or $\dfrac{P\,D}{2\,S\,E} + C$)

> [!question]- IPA_F7. Industrial air and gas piping minimum wall thickness (up to 232 °C)
> $t_m = \dfrac{P\,D_o}{2\,S + 0.8\,P} + C$, with nominal wall $t = \tfrac{8}{7}t_m$ for $12.5\%$ mill tolerance

> [!question]- IPA_F8. Humidity ratio of moist air from vapor partial pressure
> $\omega = 0.622\,\dfrac{P_v}{P - P_v}$, where $P_v = \phi\,P_{\text{sat}}(T)$

> [!question]- IPA_F9. Condensate mass removed in an aftercooler and moisture separator
> $\dot{m}_{\text{cond}} = \dot{m}_a\,(\omega_1 - \omega_2)$, with $\dot{m}_a = \dfrac{(P_1 - P_{v1})Q_1}{R_a T_1}$

> [!question]- IPA_F10. Choked orifice air leak mass flow rate ($P_{\text{atm}}/P_{\text{abs}} < 0.5283$)
> $\dot{m}_{\text{leak}} = C_d\,A\,P_{\text{abs}}\sqrt{\dfrac{k}{R\,T_{\text{line}}}\left(\dfrac{2}{k+1}\right)^{\frac{k+1}{k-1}}}$

> [!question]- IPA_F11. Board rule of thumb for compressor power reduction from cooler intake air
> $1\%$ power reduction for every $3\ ^\circ\text{C}$ ($5\ ^\circ\text{F}$) drop in inlet air temperature at fixed mass flow


## Problems with fresh numbers

### IPA_P1

A shop operates 8 impact wrenches (0.45 m³/min FAD, LF = 0.4), 4 rotary grinders (0.85 m³/min FAD, LF = 0.55), and 2 clamping stations (0.6 m³/min FAD, LF = 0.8), all rated at standard conditions (101.325 kPa, 20 °C). Apply a simultaneity factor of 0.8, leakage allowance of 0.1, and expansion margin of 0.2. Site intake air is at 95 kPa and 38 °C.

> [!question]- Part 1. Find the sum of the load-factored demands in m³/min.
> **Hint**
>
> $\sum N_i Q_i LF_i$
>
> **Work**
>
> $\sum N_i Q_i LF_i = 8(0.45)(0.4) + 4(0.85)(0.55) + 2(0.6)(0.8) = 4.270$ m³/min
>
> **Answer:** $Q_LF = 4.270$ m³/min

> [!question]- Part 2. Find the design demand at standard conditions in m³/min FAD.
> **Hint**
>
> $Q_{\text{std}} = Q_{\text{LF}}\,u_{\text{sim}}(1+f_{\text{leak}})(1+f_{\text{exp}})$
>
> **Work**
>
> $Q_{\text{std}} = 4.270(0.8)(1+0.1)(1+0.2) = 4.509$ m³/min
>
> **Answer:** $Q_std = 4.509$ m³/min

> [!question]- Part 3. Find the required compressor site intake capacity in m³/min FAD.
> **Hint**
>
> $Q_{\text{site}} = Q_{\text{std}}(101.325/P_{\text{site}})(T_{\text{site}}/293.15)$
>
> **Work**
>
> $Q_{\text{site}} = 4.509(101.325/95)((38+273.15)/293.15) = 5.105$ m³/min
>
> **Answer:** $Q_site = 5.105$ m³/min

### IPA_P2

An air receiver must supply a net free-air drawdown of 15 m³/min FAD for 1 min while receiver gauge pressure drops from 850 kPa(g) to 650 kPa(g). Take atmospheric pressure as 101.325 kPa and assume isothermal receiver air.

> [!question]- Part 1. Find the required air receiver volume in m³.
> **Hint**
>
> $V = \dfrac{Q_{\text{net}}\,P_{\text{atm}}\,t}{P_{\max} - P_{\min}}$
>
> **Work**
>
> $\Delta P = 850 - 650 = 200.0$ kPa; $V = (15)(101.325)(1)/200.0 = 7.60$ m³
>
> **Answer:** $V = 7.599$ m³

### IPA_P3

A vertical cylindrical air receiver has an inside diameter of 1500 mm, internal design pressure of 0.75 MPa, allowable plate stress of 138 MPa, longitudinal weld joint efficiency of 1, and corrosion allowance of 1.5 mm.

> [!question]- Part 1. Find the minimum required shell thickness by ASME Section VIII Div. 1 (UG-27) in mm.
> **Hint**
>
> $t = \dfrac{P R}{S E - 0.6 P} + C$, with $R = D_i/2$
>
> **Work**
>
> $R = 750$ mm; $t = \dfrac{(0.75)(750)}{(138)(1) - 0.6(0.75)} + 1.5 = 5.59$ mm
>
> **Answer:** $t_ASME = 5.589$ mm

> [!question]- Part 2. Find the corresponding thickness using the thin-wall hoop formula with $E$ and $C$ in mm.
> **Hint**
>
> $t = \dfrac{P D_i}{2 S E} + C$
>
> **Work**
>
> $t_{\text{thin}} = \dfrac{(0.75)(1500)}{2(138)(1)} + 1.5 = 5.58$ mm
>
> **Answer:** $t_thin = 5.576$ mm

### IPA_P4

A compressor delivering 4.306 m³/min of free air charges a 25 m³ air reservoir from 15 bar(g) to 30 bar(g) at constant temperature, with atmospheric pressure 1.01 bar.

> [!question]- Part 1. Find the free-air volume required to raise the tank pressure in m³.
> **Hint**
>
> $\Delta V_{\text{free}} = V\,\dfrac{P_2 - P_1}{P_{\text{atm}}}$
>
> **Work**
>
> $\Delta V_{\text{free}} = (25)(30 - 15)/1.01 = 371.29$ m³
>
> **Answer:** $ΔV_free = 371.29$ m³

> [!question]- Part 2. Find the pump-up time in minutes.
> **Hint**
>
> $t = \Delta V_{\text{free}} / Q_{\text{FAD}}$
>
> **Work**
>
> $t = 371.29 / 4.306 = 86.23$ min
>
> **Answer:** $t = 86.23$ min

### IPA_P5

An air compressor takes in 12 m³/min of ambient air at 101.325 kPa, 32 °C ($P_{\text{sat}} = 4.758$ kPa), and 0.75 relative humidity (as a fraction). It compresses the air to 800 kPa abs and cools it in an aftercooler to 35 °C ($P_{\text{sat}} = 5.627$ kPa) where it leaves saturated. Take $R_a = 0.287\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the dry air mass flow rate in kg/min.
> **Hint**
>
> $\dot{m}_a = \dfrac{(P_1 - \phi_1 P_{\text{sat},1})Q_1}{R_a T_1}$
>
> **Work**
>
> $P_{v1} = 3.569$ kPa; $\dot{m}_a = \dfrac{(97.757)(12)}{0.287(305.15)} = 13.395$ kg/min
>
> **Answer:** $ṁ_a = 13.395$ kg/min

> [!question]- Part 2. Find the rate of moisture condensed in the aftercooler in kg/h.
> **Hint**
>
> $\dot{m}_{\text{cond}} = \dot{m}_a(\omega_1 - \omega_2) \times 60$
>
> **Work**
>
> $\omega_1 = 0.02271$, $\omega_2 = 0.00441$; $\dot{m}_{\text{cond}} = 13.395(0.02271 - 0.00441)(60) = 14.71$ kg/h
>
> **Answer:** $ṁ_cond = 14.71$ kg/h

### IPA_P6

A compressed-air leak equivalent to a 4 mm diameter orifice ($C_d = 0.65$) discharges from a 700 kPa(g) header at 30 °C to ambient air ($101.325$ kPa, $25$ °C). Compressor specific power is 7 kW per m³/min FAD, operating 5000 h/yr at PHP 9.5/kWh.

> [!question]- Part 1. Find the free-air leak rate in m³/min FAD.
> **Hint**
>
> Choked flow ($k=1.4$, $R=287$ J/kg·K); divide $\dot{m}_{\text{leak}}$ by $\rho_{\text{atm}}$
>
> **Work**
>
> $\dot{m}_{\text{leak}} = 0.01519$ kg/s; $Q_{\text{leak}} = (0.01519/1.1841)(60) = 0.770$ m³/min
>
> **Answer:** $Q_leak = 0.7699$ m³/min

> [!question]- Part 2. Find the wasted compressor power in kW.
> **Hint**
>
> $P_{\text{waste}} = Q_{\text{leak}} \times \text{specific power}$
>
> **Work**
>
> $P_{\text{waste}} = 0.770 \times 7 = 5.39$ kW
>
> **Answer:** $P_waste = 5.389$ kW

> [!question]- Part 3. Find the annual electricity cost of the leak in PHP/yr.
> **Hint**
>
> $\text{Cost} = P_{\text{waste}} \times \text{hours} \times \text{rate}$
>
> **Work**
>
> $\text{Cost} = 5.39(5000)(9.5) = 255,991$ PHP/yr
>
> **Answer:** $Cost = 255,991$ PHP/yr


## Terms

> [!question]- IPA_T1. Free Air Delivered (FAD)
> The actual volume flow rate delivered by a compressor, converted to the ambient pressure and temperature at the compressor intake.

> [!question]- IPA_T2. Load factor vs. simultaneity (diversity) factor in plant air demand
> Load factor is the fraction of cycle time one tool draws air; simultaneity factor ($\le 1$) is the fraction of load-factored tools running together at peak plant demand.

> [!question]- IPA_T3. Unloader
> A compressor control device that relieves cylinder pressure during startup or holds intake valves open / closes the inlet at $P_{\max}$ so the compressor idles without stopping the motor.

> [!question]- IPA_T4. Aftercooler
> A heat exchanger downstream of the final compressor stage that cools hot compressed air near ambient temperature primarily to condense out moisture.

> [!question]- IPA_T5. Pressure Dew Point (PDP)
> The temperature at which compressed air becomes saturated and begins to condense liquid water at its operating line pressure.

> [!question]- IPA_T6. Desiccant (regenerative) dryer
> A twin-tower dryer using solid adsorbents (activated alumina, silica gel, or molecular sieve) to reach $-40\ ^\circ\text{C}$ to $-70\ ^\circ\text{C}$ PDP while alternating drying and regeneration.

> [!question]- IPA_T7. Coalescing filter vs. activated carbon filter
> A coalescing filter merges sub-micron oil and water aerosols into droplets that drain; an activated carbon filter adsorbs hydrocarbon oil vapor.

> [!question]- IPA_T8. ISO 8573-1:2010 class notation [Solid : Water : Oil]
> International air purity standard ranking Solid particle counts/mass, Water pressure dew point (Class 4 = $+3\ ^\circ\text{C}$, Class 2 = $-40\ ^\circ\text{C}$, Class 1 = $-70\ ^\circ\text{C}$), and Total Oil.

> [!question]- IPA_T9. Ring-main header
> A closed-loop distribution main feeding branches from two directions, cutting pressure drop up to 75% and allowing sectional valve isolation.

> [!question]- IPA_T10. Condensate drip leg and top-takeoff gooseneck
> A sloped header (1:100 in flow direction) feeds tools from a top-mounted $180^\circ$ gooseneck while gravity drains water into full-diameter bottom drip legs with strainers and auto traps.


## Theory check

> [!question]- IPA_Q1. What pressure are plant air headers kept at to serve 70 to 90 psig pneumatic tools?
> **110 to 130 psig** so that tools still receive 70 to 90 psig after dryer, filter, header, and hose pressure losses.

> [!question]- IPA_Q2. What two mandatory fittings must every compressed air receiver have?
> A **safety (pressure relief) valve** set at or below MAWP (with no shutoff between vessel and valve) and a **bottom drain valve** for condensed water and oil.

> [!question]- IPA_Q3. Why can a refrigerated air dryer not produce a Pressure Dew Point below +2 to +3 °C?
> Water freezes at $0\ ^\circ\text{C}$, so cooling below $+2\text{ to }+3\ ^\circ\text{C}$ forms ice inside the evaporator heat exchanger and blocks airflow.

> [!question]- IPA_Q4. Why does compressing humid air cause water to condense in the aftercooler even though compressor discharge temperature is high?
> $P_{\text{sat}}(T)$ depends only on temperature, not total pressure; compressing raises water partial pressure roughly by the pressure ratio, so once the aftercooler cools the air back near ambient, $P_v$ exceeds $P_{\text{sat}}(T_2)$.

> [!question]- IPA_Q5. Give the pipe color codes for compressed air, gases, acetylene, ammonia, and fire lines under Philippine board conventions.
> Air: **light blue**; general gases: **yellow ochre**; acetylene: **orange** (PD 1096); ammonia: **yellow** (new PSME Code); fire fighting: **safety red**.

> [!question]- IPA_Q6. Why are unalloyed copper and brass banned in acetylene and ammonia piping, and oil banned in oxygen piping?
> Acetylene forms explosive **copper acetylide** with $>62\%$ Cu; moist ammonia corrodes copper/brass; oil autoignites violently in pure pressurized oxygen.

> [!question]- IPA_Q7. What modern instrument locates compressed air leaks in noisy plants, and why does it work?
> An **ultrasonic (acoustic) leak detector**, which picks up high-frequency ($\sim 40\text{ kHz}$) turbulence from choked orifice leaks above audible factory noise.

> [!question]- IPA_Q8. How much does compressor power drop for each 3 °C reduction in intake air temperature?
> **1 percent** per $3\ ^\circ\text{C}$ ($5\ ^\circ\text{F}$) drop at a fixed mass flow rate, because cooler intake air is denser.
