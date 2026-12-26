---
type: drill-set
generated: drill_to_md
drill: ref-multi-stage-cascade-and-absorption
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Multi-Stage, Cascade, and Absorption Refrigeration"
companion: "[[Multi-Stage, Cascade, and Absorption Refrigeration - Reviewer]]"
tags:
  - drill
---
# Multi-Stage, Cascade, and Absorption Refrigeration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Multi-Stage, Cascade, and Absorption Refrigeration - Reviewer]].

## Formulas from memory

> [!question]- MCAF1. Optimum intermediate pressure for minimum total work in a two-stage compression system
> $$P_2 = \sqrt{P_1 P_4}$$ where $P_1$ is absolute evaporator pressure and $P_4$ is absolute condenser pressure (same form $P_2 = \sqrt{P_1 P_6}$ for a direct-contact cascade condenser).

> [!question]- MCAF2. Low-stage and high-stage refrigerant mass flow rates in a two-stage flash-intercooled cycle (one evaporator)
> $$m_1 = \frac{Q_A}{h_1 - h_8}, \qquad m_3 = m_1 \frac{h_2 - h_7}{h_3 - h_6}$$ where $h_8 = h_7 = h_f$ at $P_2$ and $h_6 = h_5 = h_f$ at $P_4$.

> [!question]- MCAF3. Total compressor power and COP for a two-stage vapor-compression system with one evaporator
> $$W_{\text{total}} = m_1(h_2 - h_1) + m_3(h_4 - h_3), \qquad \text{COP} = \frac{Q_A}{W_{\text{total}}}$$

> [!question]- MCAF4. Cascade condenser energy balance and high-temperature loop mass flow rate
> $$m_1(h_2 - h_3) = m_5(h_5 - h_8) \implies m_5 = m_1 \frac{h_2 - h_3}{h_5 - h_8}$$ with low-temperature loop flow $m_1 = Q_A / (h_1 - h_4)$.

> [!question]- MCAF5. Isentropic temperature-pressure ratio relation for an ideal air-cycle (reversed Brayton) refrigerator
> $$\frac{T_2}{T_1} = \frac{T_3}{T_4} = \left(\frac{P_2}{P_1}\right)^{(k-1)/k} = r_p^{(k-1)/k}$$ using absolute temperatures (K or $^{\circ}\text{R}$) and $k = 1.4$ for air.

> [!question]- MCAF6. Refrigerating effect, net shaft work, and ideal COP of an air-cycle (reversed Brayton) system
> $$RE = \dot{m} c_p (T_1 - T_4), \qquad W_{\text{net}} = W_C - W_E, \qquad \text{COP} = \frac{1}{r_p^{(k-1)/k} - 1} = \frac{1}{(T_2/T_1) - 1}$$ with $c_p = 1.0062\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- MCAF7. Chilled-water mass flow rate in a steam-jet vacuum refrigeration plant
> $$\dot{m}_c = \frac{Q_A}{c_w (t_{\text{return}} - t_{\text{chilled}})}$$ where $c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$ and $1\text{ TR} = 3.516\text{ kW}$.

> [!question]- MCAF8. Flashed vapor mass flow rate and volume flow rate in a steam-jet vacuum refrigeration system
> $$\dot{n} = \frac{Q_A}{h_3 - h_4}, \qquad \dot{V}_{\text{vap}} = \dot{n} v_3$$ where $h_3 = h_f + x(h_g - h_f)$ is the vapor enthalpy leaving the flash chamber and $h_4 = h_f$ of the makeup water.

> [!question]- MCAF9. Generator mass balance, generator heat input $Q_G$, and actual COP of a vapor-absorption cycle
> $$m_1 = m_2 + m_3, \qquad Q_G = m_3 h_3 + m_2 h_2 - m_1 h_1, \qquad \text{COP} = \frac{Q_E}{Q_G}$$ (neglecting solution pump work $W_p$).

> [!question]- MCAF10. Maximum (reversible) COP of a heat-driven vapor-absorption refrigeration system
> $$\text{COP}_{\max} = \left(1 - \frac{T_0}{T_G}\right)\left(\frac{T_E}{T_0 - T_E}\right)$$ with $T_G$, $T_0$, and $T_E$ all in Kelvin.


## Problems with fresh numbers

### MCAP1

A two-stage vapor-compression system with a flash intercooler delivers 24 TR of cooling ($1\text{ TR} = 3.516\text{ kW}$) between evaporator pressure $P_1 = 200\text{ kPa}$ and condenser pressure $P_4 = 1100\text{ kPa}$. Given: $h_1 = 239.0\text{ kJ/kg}$, $h_2 = 258.0\text{ kJ/kg}$, $h_3 = 254.0\text{ kJ/kg}$, $h_4 = 271.0\text{ kJ/kg}$, $h_5 = h_6 = 110.0\text{ kJ/kg}$, and $h_7 = h_8 = 64.0\text{ kJ/kg}$.

> [!question]- Part 1. Find the optimum intermediate pressure $P_2$ in kPa.
> **Hint**
>
> $P_2 = \sqrt{P_1 P_4}$
>
> **Work**
>
> $P_2 = \sqrt{(200)(1100)} = 469.0\text{ kPa}$
>
> **Answer:** $P_2 = 469.0$ kPa

> [!question]- Part 2. Find the low-stage mass flow rate $m_1$ and high-stage mass flow rate $m_3$ in kg/s.
> **Hint**
>
> $m_1 = Q_A/(h_1 - h_8)$ and $m_3 = m_1(h_2 - h_7)/(h_3 - h_6)$
>
> **Work**
>
> $Q_A = 24(3.516) = 84.38\text{ kW}$; $m_1 = 84.38/(239.0 - 64.0) = 0.4822\text{ kg/s}$; $m_3 = 0.4822(258.0 - 64.0)/(254.0 - 110.0) = 0.6496\text{ kg/s}$
>
> **Answer:** $m_1 = 0.4822$ kg/s; $m_3 = 0.6496$ kg/s

> [!question]- Part 3. Find the total compressor power $W_{\text{total}}$ in kW and the cycle COP.
> **Hint**
>
> $W_{\text{total}} = m_1(h_2 - h_1) + m_3(h_4 - h_3)$ and $\text{COP} = Q_A / W_{\text{total}}$
>
> **Work**
>
> $W_{\text{low}} = 0.4822(258.0 - 239.0) = 9.16\text{ kW}$; $W_{\text{high}} = 0.6496(271.0 - 254.0) = 11.04\text{ kW}$; $W_{\text{total}} = 20.21\text{ kW}$; $\text{COP} = 84.38/20.21 = 4.18$
>
> **Answer:** $W_total = 20.21$ kW; $COP = 4.176$

### MCAP2

A cascade refrigeration system delivers $Q_A = 85\text{ kW}$ at the low-temperature evaporator. Low-temperature loop enthalpies: $h_1 = 230.0\text{ kJ/kg}$, $h_2 = 252.0\text{ kJ/kg}$, $h_3 = h_4 = 48.0\text{ kJ/kg}$. High-temperature loop enthalpies: $h_5 = 258.0\text{ kJ/kg}$, $h_6 = 280.0\text{ kJ/kg}$, $h_7 = h_8 = 108.0\text{ kJ/kg}$.

> [!question]- Part 1. Determine the mass flow rate in the low-temperature loop ($m_1$) and high-temperature loop ($m_5$) in kg/s.
> **Hint**
>
> $m_1 = Q_A / (h_1 - h_4)$ and $m_5 = m_1(h_2 - h_3)/(h_5 - h_8)$
>
> **Work**
>
> $m_1 = 85/(230.0 - 48.0) = 0.4670\text{ kg/s}$; $m_5 = 0.4670(252.0 - 48.0)/(258.0 - 108.0) = 0.6352\text{ kg/s}$
>
> **Answer:** $m_1 = 0.4670$ kg/s; $m_5 = 0.6352$ kg/s

> [!question]- Part 2. Find the total compressor power $W_{\text{total}}$ in kW and the overall COP.
> **Hint**
>
> $W_{\text{total}} = m_1(h_2 - h_1) + m_5(h_6 - h_5)$ and $\text{COP} = Q_A / W_{\text{total}}$
>
> **Work**
>
> $W_1 = 0.4670(252.0 - 230.0) = 10.27\text{ kW}$; $W_2 = 0.6352(280.0 - 258.0) = 13.97\text{ kW}$; $W_{\text{total}} = 24.25\text{ kW}$; $\text{COP} = 85/24.25 = 3.51$
>
> **Answer:** $W_total = 24.25$ kW; $COP = 3.505$

### MCAP3

In an ideal (reversed Joule cycle) air-refrigerating system, air enters the compression cylinder at $t_1 = 65\ ^\circ\text{F}$, enters the after-cooler at $t_2 = 165\ ^\circ\text{F}$, and enters the brine tank after expansion at $t_4 = 15\ ^\circ\text{F}$. Use $^{\circ}\text{R} = {}^{\circ}\text{F} + 459.7$.

> [!question]- Part 1. Calculate the temperature $t_3$ of the air leaving the after-cooler in $^{\circ}\text{F}$.
> **Hint**
>
> Convert to Rankine and use $T_3/T_4 = T_2/T_1$.
>
> **Work**
>
> $T_1 = 524.7\ ^\circ\text{R}$, $T_2 = 624.7\ ^\circ\text{R}$, $T_4 = 474.7\ ^\circ\text{R}$; $T_3 = 474.7(624.7/524.7) = 565.2\ ^\circ\text{R} = 105.5\ ^\circ\text{F}$
>
> **Answer:** $t_3 = 105.5$ F

> [!question]- Part 2. Calculate the ideal COP of the air-cycle system.
> **Hint**
>
> $\text{COP} = 1 / [(T_2/T_1) - 1]$
>
> **Work**
>
> $\text{COP} = 1 / [(624.7/524.7) - 1] = 5.25$
>
> **Answer:** $COP = 5.247$

### MCAP4

An ideal air-cycle (reversed Brayton) aircraft cooling unit circulates $\dot{m} = 0.7\text{ kg/s}$ of air ($c_p = 1.0062\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.4$) with a compressor pressure ratio of $r_p = P_2/P_1 = 3.0$. Air enters the compressor at $t_1 = 10\ ^\circ\text{C}$ and leaves the after-cooler at $t_3 = 38\ ^\circ\text{C}$.

> [!question]- Part 1. Find the air temperature $t_4$ leaving the expander turbine in $^{\circ}\text{C}$.
> **Hint**
>
> $T_4 = T_3 / r_p^{(k-1)/k}$ with $T$ in Kelvin.
>
> **Work**
>
> $T_3 = 311.15\text{ K}$; $r_p^{(k-1)/k} = 3.0^{0.4/1.4} = 1.3687$; $T_4 = 311.15/1.3687 = 227.33\text{ K} = -45.8\ ^\circ\text{C}$
>
> **Answer:** $t_4 = -45.82$ C

> [!question]- Part 2. Find the refrigerating effect $RE$ in kW and the ideal COP.
> **Hint**
>
> $RE = \dot{m} c_p (T_1 - T_4)$ and $\text{COP} = 1 / (r_p^{(k-1)/k} - 1)$
>
> **Work**
>
> $RE = (0.7)(1.0062)(283.15 - 227.33) = 39.32\text{ kW}$; $\text{COP} = 1/(1.3687 - 1) = 2.71$
>
> **Answer:** $RE = 39.32$ kW; $COP = 2.712$

### MCAP5

A steam-jet vacuum refrigeration plant delivers 80 TR of cooling ($1\text{ TR} = 3.516\text{ kW}$). Warm return water enters the flash chamber at $t_{\text{in}} = 15\ ^\circ\text{C}$ and chilled water leaves at $t_{\text{out}} = 4\ ^\circ\text{C}$ ($h_f = 16.8\text{ kJ/kg}$, $h_g = 2508.7\text{ kJ/kg}$, $v_g = 157.23\text{ m}^3/\text{kg}$). Flashed vapor leaves at quality $x = 0.97$, and makeup water enters at $15\ ^\circ\text{C}$ ($h_4 = 62.8\text{ kJ/kg}$). Use $c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$ and $\rho_w = 1000\text{ kg/m}^3$.

> [!question]- Part 1. Find the chilled-water volume flow rate $\dot{V}_c$ in $\text{m}^3/\text{min}$.
> **Hint**
>
> $\dot{m}_c = Q_A / [4.187(t_{\text{in}} - t_{\text{out}})]$, then $\dot{V}_c = (\dot{m}_c / 1000) \times 60$.
>
> **Work**
>
> $Q_A = 80(3.516) = 281.28\text{ kW}$; $\dot{m}_c = 281.28/[4.187(15 - 4)] = 6.107\text{ kg/s}$; $\dot{V}_c = (6.107/1000)(60) = 0.366\text{ m}^3/\text{min}$
>
> **Answer:** $V_c = 0.3664$ m^3/min

> [!question]- Part 2. Find the flashed vapor mass flow rate $\dot{n}$ in kg/s and the wet-vapor volume flow rate $\dot{V}_{\text{vap}} = \dot{n}(x v_g)$ in $\text{m}^3/\text{s}$.
> **Hint**
>
> $h_3 = h_f + x(h_g - h_f)$ and $\dot{n} = Q_A / (h_3 - h_4)$.
>
> **Work**
>
> $h_3 = 16.8 + 0.97(2508.7 - 16.8) = 2,433.9\text{ kJ/kg}$; $\dot{n} = 281.28/(2,433.9 - 62.8) = 0.1186\text{ kg/s}$; $\dot{V}_{\text{vap}} = 0.1186(0.97)(157.23) = 18.1\text{ m}^3/\text{s}$
>
> **Answer:** $n_dot = 0.1186$ kg/s; $V_vap = 18.09$ m^3/s

### MCAP6

An absorption chiller provides $Q_E = 230\text{ kW}$ of cooling at $t_E = 2\ ^\circ\text{C}$ while rejecting heat to surroundings at $t_0 = 26\ ^\circ\text{C}$. The generator receives heat at $t_G = 140\ ^\circ\text{C}$, and the actual COP is $0.70$.

> [!question]- Part 1. Find the required generator heat input $Q_G$ in kW.
> **Hint**
>
> $Q_G = Q_E / \text{COP}$
>
> **Work**
>
> $Q_G = 230 / 0.70 = 328.57\text{ kW}$
>
> **Answer:** $Q_G = 328.57$ kW

> [!question]- Part 2. Find the maximum (reversible) theoretical COP.
> **Hint**
>
> $\text{COP}_{\max} = (1 - T_0/T_G)[T_E/(T_0 - T_E)]$ with temperatures in Kelvin.
>
> **Work**
>
> $T_E = 275.15\text{ K}$, $T_0 = 299.15\text{ K}$, $T_G = 413.15\text{ K}$; $\text{COP}_{\max} = (1 - 299.15/413.15)(275.15/(299.15 - 275.15)) = 3.16$
>
> **Answer:** $COP_max = 3.163$


## Terms

> [!question]- MCAT1. Flash tank / intercooler (in two-stage vapor compression)
> An intermediate-pressure vessel that desuperheats low-stage discharge vapor to saturated vapor while flashing condenser liquid so flash vapor bypasses the evaporator and enters the high-stage compressor.

> [!question]- MCAT2. Cascade refrigeration system
> Two independent vapor-compression cycles coupled thermally by a cascade condenser, allowing different refrigerants in each loop to reach temperatures below $-46\ ^\circ\text{C}$ down to about $-100\ ^\circ\text{C}$.

> [!question]- MCAT3. Cascade condenser
> The heat exchanger linking a cascade system's two loops, where the condenser of the low-temperature loop rejects heat directly to the evaporator of the high-temperature loop.

> [!question]- MCAT4. Air-cycle (reversed Brayton / Bell-Coleman) refrigerator
> A gas-phase refrigeration cycle using air without phase change through a compressor, constant-pressure after-cooler, work-recovering expander turbine, and refrigerated space.

> [!question]- MCAT5. Steam-jet vacuum refrigeration
> A refrigeration system using water as the refrigerant, where high-velocity motive steam through a nozzle maintains a deep vacuum in a flash chamber so chilled water boils at $4\ ^\circ\text{C}$ to $10\ ^\circ\text{C}$.

> [!question]- MCAT6. Vapor-absorption refrigeration system
> A heat-driven refrigeration cycle that replaces the mechanical vapor compressor with an absorber, liquid solution pump, and generator, requiring external heat ($Q_G$) instead of large shaft work.

> [!question]- MCAT7. Absorber (in an absorption cycle)
> The vessel cooled by cooling water where weak solution absorbs low-pressure refrigerant vapor from the evaporator to form a strong solution.

> [!question]- MCAT8. Generator (in an absorption cycle)
> The heat exchanger where external heat ($Q_G$) boils off high-pressure refrigerant vapor from the strong solution, leaving weak solution behind.

> [!question]- MCAT9. Regenerator (solution heat exchanger)
> A heat exchanger in an absorption cycle that partially preheats the strong solution entering the generator using heat from the hot weak solution returning to the absorber.

> [!question]- MCAT10. Analyzer and rectifier (dephlegmator)
> The analyzer sits above the generator to begin separating water vapor from ammonia vapor; the rectifier is cooled downstream to perform the final removal of water vapor before the condenser.


## Theory check

> [!question]- MCAC1. Why does a single-stage compressor suffer across a large temperature lift, and how does two-stage flash intercooling help?
> A large lift causes a high pressure ratio (low volumetric efficiency and high discharge temperature) and heavy throttling losses. Two-stage flash intercooling lowers each stage's pressure ratio, cuts total work, and removes flash vapor before the evaporator.

> [!question]- MCAC2. How does a multi-stage vapor-compression system differ from a cascade refrigeration system in refrigerant choice?
> A multi-stage system circulates the same refrigerant through both compressors, whereas a closed cascade system separates the loops at a cascade condenser so two different refrigerants can match their respective temperature ranges.

> [!question]- MCAC3. In what temperature ranges are cascade refrigeration systems used versus specialized cryogenic cycles?
> Cascade systems cool objects below $-46\ ^\circ\text{C}$ down to about $-100\ ^\circ\text{C}$, while cryogenic temperatures from $-250\ ^\circ\text{F}$ to $-459\ ^\circ\text{F}$ (about $-157\ ^\circ\text{C}$ to $-273\ ^\circ\text{C}$) require specialized cryogenic cycles.

> [!question]- MCAC4. Why is air-cycle refrigeration used in aircraft, and why does it use an expander turbine instead of a throttling valve?
> Air-cycle hardware is lightweight and compact for aircraft cabins. Because air stays a single-phase gas, work-producing expansion in a turbine produces a sharp temperature drop and recovers shaft work ($W_{\text{net}} = W_C - W_E$).

> [!question]- MCAC5. Why can a steam-jet vacuum refrigeration system not provide sub-zero cooling?
> Water is the refrigerant, and it freezes at $0\ ^\circ\text{C}$, limiting chilled-water operation to temperatures above freezing (typically $4\ ^\circ\text{C}$ to $10\ ^\circ\text{C}$).

> [!question]- MCAC6. Identify the refrigerant, absorbent, and rectifier requirement for $\text{NH}_3$-$\text{H}_2\text{O}$ versus $\text{H}_2\text{O}$-LiBr absorption systems.
> In $\text{NH}_3$-$\text{H}_2\text{O}$, ammonia is the refrigerant, water is the absorbent, and an analyzer plus rectifier are needed to strip water vapor. In $\text{H}_2\text{O}$-LiBr, water is the refrigerant, LiBr is the non-volatile absorbent, and no rectifier is needed.

> [!question]- MCAC7. What is the physical difference between an absorbent and an adsorbent?
> An absorbent takes gases or liquids into its bulk volume (such as liquid water absorbing ammonia), whereas an adsorbent binds them onto its solid surface (such as silica gel).

> [!question]- MCAC8. What is the typical actual COP of a single-effect absorption system, and when is it economical?
> Actual COP is typically less than 1 (around $0.5$ to $0.8$), so it is economical mainly where low-cost waste heat, process steam, or solar heat is available and quiet operation is valued.
