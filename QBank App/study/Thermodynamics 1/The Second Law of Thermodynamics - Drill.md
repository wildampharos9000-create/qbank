---
type: drill-set
generated: drill_to_md
drill: thermo1-the-second-law-of-thermodynamics
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "The Second Law of Thermodynamics"
companion: "[[The Second Law of Thermodynamics - Reviewer]]"
tags:
  - drill
---
# The Second Law of Thermodynamics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[The Second Law of Thermodynamics - Reviewer]].

## Formulas from memory

> [!question]- SL2F1. Cyclic First Law energy balance for a heat engine (net work output from work and heat magnitudes)
> $$W_{\text{net,out}} = W_{\text{out}} - W_{\text{in}} = Q_H - Q_L$$ where $Q_H, Q_L, W_{\text{out}}, W_{\text{in}}$ are positive energy magnitudes in $\text{kJ}$ (or rates in $\text{kW}$).

> [!question]- SL2F2. Thermal efficiency of any heat engine ($\eta_{\text{th}}$)
> $$\eta_{\text{th}} = \frac{W_{\text{net,out}} }{Q_H} = \frac{Q_H - Q_L}{Q_H} = 1 - \frac{Q_L}{Q_H}$$ Dimensionless (or percent), always $0 \le \eta_{\text{th}} < 100\%$.

> [!question]- SL2F3. Required heat input rate ($\dot{Q}_H$) and fuel mass flow rate ($\dot{m}_{\text{fuel}}$) from net power, efficiency, and heating value
> $$\dot{Q}_H = \frac{\dot{W}_{\text{net,out}} }{\eta_{\text{th}} }, \qquad \dot{m}_{\text{fuel}} = \frac{\dot{Q}_H}{\text{HV}}$$ with consistent energy-rate units ($\text{kW}$ with $\text{kJ/kg}$, or $\text{Btu/h}$ with $\text{Btu/lbm}$; $1\text{ hp} = 2545\text{ Btu/h}$).

> [!question]- SL2F4. Coefficient of performance of a refrigerator ($\text{COP}_R$)
> $$\text{COP}_R = \frac{Q_L}{W_{\text{net,in}} } = \frac{Q_L}{Q_H - Q_L} = \frac{1}{Q_H/Q_L - 1}$$ where $W_{\text{net,in}} = Q_H - Q_L$.

> [!question]- SL2F5. Coefficient of performance of a heat pump ($\text{COP}_{\text{HP}}$) and its exact link to $\text{COP}_R$
> $$\text{COP}_{\text{HP}} = \frac{Q_H}{W_{\text{net,in}} } = \frac{Q_H}{Q_H - Q_L} = \frac{1}{1 - Q_L/Q_H} = \text{COP}_R + 1$$ for the same cycle operating between the same reservoirs.

> [!question]- SL2F6. Board conversions for Ton of Refrigeration ($\text{TR}$) and Energy Efficiency Ratio ($\text{EER}$)
> $$1\text{ TR} = 3.517\text{ kW} = 211\text{ kJ/min} = 12{,}000\text{ Btu/h}, \qquad \text{EER} = 3.412\,\text{COP}_R$$

> [!question]- SL2F7. Kelvin thermodynamic temperature scale relation for reversible cycles
> $$\left(\frac{Q_H}{Q_L}\right)_{\text{rev}} = \frac{T_H}{T_L}$$ Valid only for totally reversible cycles, with $T_H$ and $T_L$ in absolute units ($\text{K}$ or ${}^\circ\text{R}$).

> [!question]- SL2F8. Carnot (maximum theoretical) thermal efficiency ($\eta_{\text{th,rev}}$)
> $$\eta_{\text{th,rev}} = 1 - \frac{T_L}{T_H} = \frac{T_H - T_L}{T_H}$$ where $T_H$ and $T_L$ must be absolute temperatures ($\text{K}$ or ${}^\circ\text{R}$).

> [!question]- SL2F9. Carnot refrigerator and Carnot heat pump COPs ($\text{COP}_{R,\text{rev}}$ and $\text{COP}_{\text{HP,rev}}$)
> $$\text{COP}_{R,\text{rev}} = \frac{1}{T_H/T_L - 1} = \frac{T_L}{T_H - T_L}, \qquad \text{COP}_{\text{HP,rev}} = \frac{1}{1 - T_L/T_H} = \frac{T_H}{T_H - T_L} = \text{COP}_{R,\text{rev}} + 1$$ with $T_H, T_L$ in absolute units.

> [!question]- SL2F10. Ideal-gas Carnot cycle volume-ratio identity and efficiency in terms of volumes
> $$\frac{V_2}{V_1} = \frac{V_3}{V_4}, \qquad \eta_{\text{th,rev}} = 1 - \left(\frac{V_2}{V_3}\right)^{k-1} = 1 - \left(\frac{V_1}{V_4}\right)^{k-1}$$ where $1 \to 2$ is isothermal expansion at $T_H$, $2 \to 3$ is isentropic expansion, and $k = c_p/c_v$.

> [!question]- SL2F11. Intermediate temperature $T_2$ and overall efficiency for two Carnot engines in series between $T_1$ and $T_3$
> Equal efficiencies ($\eta_A = \eta_B$): $T_2 = \sqrt{T_1 T_3}$. Equal work outputs ($W_A = W_B$): $T_2 = \dfrac{T_1 + T_3}{2}$. Overall efficiency: $\eta_{\text{tot}} = 1 - \dfrac{T_3}{T_1} = \eta_A + \eta_B - \eta_A \eta_B$.

> [!question]- SL2F12. Second-law efficiency ($\eta_{II}$) and isolated-system entropy criterion
> $$\eta_{II} = \frac{\eta_{\text{th}} }{\eta_{\text{th,rev}} } \text{ (heat engine)}, \qquad \eta_{II} = \frac{\text{COP}}{\text{COP}_{\text{rev}} } \text{ (R/HP)}, \qquad \Delta S_{\text{isolated}} \ge 0$$


## Problems with fresh numbers

### SL2P1

Heat is transferred to a steam power plant heat engine from a furnace at a rate of 150 MW. Waste heat is rejected to a nearby river at a rate of 90 MW.

> [!question]- Part 1. Determine the net power output $\dot{W}_{\text{net,out}}$ in MW.
> **Hint**
>
> $\dot{W}_{\text{net,out}} = \dot{Q}_H - \dot{Q}_L$
>
> **Work**
>
> $\dot{W}_{\text{net,out}} = 150 - 90 = 60.0\text{ MW}$
>
> **Answer:** $W_net = 60.00$ MW

> [!question]- Part 2. Determine the thermal efficiency $\eta_{\text{th}}$ in percent.
> **Hint**
>
> $\eta_{\text{th}} = (\dot{W}_{\text{net,out}} / \dot{Q}_H) \times 100\%$
>
> **Work**
>
> $\eta_{\text{th}} = \frac{ 60.0 }{ 150 } \times 100\% = 40.00\%$
>
> **Answer:** $eta_th = 40.00$ %

### SL2P2

An automotive engine delivers a steady power output of 125 hp at a thermal efficiency of 20%. The fuel has a heating value of 18000 Btu/lbm (use $1\text{ hp} = 2545\text{ Btu/h}$).

> [!question]- Part 1. Find the required rate of heat input $\dot{Q}_H$ in Btu/h.
> **Hint**
>
> $\dot{Q}_H = (\dot{W}_{\text{net,out}} / \eta_{\text{th}}) \times 2545$
>
> **Work**
>
> $\dot{Q}_H = \frac{ 125 }{ 0.20 } (2545) = 1,590,625\text{ Btu/h}$
>
> **Answer:** $Q_H = 1,590,625$ Btu/h

> [!question]- Part 2. Find the fuel consumption rate $\dot{m}_{\text{fuel}}$ in lbm/h.
> **Hint**
>
> $\dot{m}_{\text{fuel}} = \dot{Q}_H / \text{HV}$
>
> **Work**
>
> $\dot{m}_{\text{fuel}} = \frac{ 1,590,625 }{ 18000 } = 88.37\text{ lbm/h}$
>
> **Answer:** $m_fuel = 88.37$ lbm/h

### SL2P3

The food compartment of a refrigerator is cooled by removing heat at a steady rate of 390 kJ/min while the compressor draws 4.0 kW of electrical power.

> [!question]- Part 1. Determine the coefficient of performance $\text{COP}_R$ of the refrigerator.
> **Hint**
>
> Convert $\dot{W}_{\text{in}}$ to $\text{kJ/min}$ (multiply kW by 60), then use $\text{COP}_R = \dot{Q}_L / \dot{W}_{\text{in}}$.
>
> **Work**
>
> $\dot{W}_{\text{in}} = (4.0)(60) = 240.0\text{ kJ/min}$; $\text{COP}_R = \frac{ 390 }{ 240.0 } = 1.62$
>
> **Answer:** $COP_R = 1.625$

> [!question]- Part 2. Determine the rate of heat rejection $\dot{Q}_H$ to the room in kJ/min and in kW.
> **Hint**
>
> $\dot{Q}_H = \dot{Q}_L + \dot{W}_{\text{in}}$
>
> **Work**
>
> $\dot{Q}_H = 390 + 240.0 = 630.0\text{ kJ/min} = 10.50\text{ kW}$
>
> **Answer:** $Q_H = 630.0$ kJ/min; $Q_H = 10.50$ kW

### SL2P4

A heat pump maintains a house at a comfortable indoor temperature on a cold day when the house loses heat at a steady rate of 95000 kJ/h. The heat pump operates with $\text{COP}_{\text{HP}} = 3.6$.

> [!question]- Part 1. Determine the power input $\dot{W}_{\text{net,in}}$ consumed by the heat pump in kW.
> **Hint**
>
> $\dot{W}_{\text{net,in}} = \dot{Q}_H / \text{COP}_{\text{HP}}$, then divide $\text{kJ/h}$ by $3600\text{ s/h}$ for $\text{kW}$.
>
> **Work**
>
> $\dot{W}_{\text{net,in}} = \frac{ 95000 }{ 3.6 } = 26,389\text{ kJ/h} = \frac{ 26,389 }{3600} = 7.33\text{ kW}$
>
> **Answer:** $W_in = 7.330$ kW

> [!question]- Part 2. Determine the rate of heat absorbed from the cold outdoor air $\dot{Q}_L$ in kJ/h.
> **Hint**
>
> $\dot{Q}_L = \dot{Q}_H - \dot{W}_{\text{net,in}}$
>
> **Work**
>
> $\dot{Q}_L = 95000 - 26,389 = 68,611\text{ kJ/h}$
>
> **Answer:** $Q_L = 68,611$ kJ/h

### SL2P5

A Carnot heat engine receives 1050 kJ of heat per cycle from a high-temperature source at 625 ${}^\circ$C and rejects waste heat to a low-temperature sink at 50 ${}^\circ$C (use $T(\text{K}) = t({}^\circ\text{C}) + 273$).

> [!question]- Part 1. Determine the thermal efficiency $\eta_{\text{th,rev}}$ of this Carnot engine in percent.
> **Hint**
>
> Convert both temperatures to Kelvin first, then use $\eta_{\text{th,rev}} = (1 - T_L / T_H) \times 100\%$.
>
> **Work**
>
> $T_H = 625 + 273 = 898\text{ K}$, $T_L = 50 + 273 = 323\text{ K}$; $\eta_{\text{th,rev}} = (1 - 323/898) \times 100\% = 64.03\%$
>
> **Answer:** $eta_rev = 64.03$ %

> [!question]- Part 2. Determine the heat rejected $Q_{L,\text{rev}}$ per cycle in kJ.
> **Hint**
>
> $Q_{L,\text{rev}} = Q_H (T_L / T_H)$
>
> **Work**
>
> $Q_{L,\text{rev}} = (1050)(323/898) = 377.7\text{ kJ}$
>
> **Answer:** $Q_L = 377.7$ kJ

### SL2P6

An ideal-gas Carnot engine uses air ($k = 1.40$) as the working fluid. Beginning with isothermal heat addition ($1 \to 2$) at $T_H = 900$ K, the cycle volumes are $V_1 = 0.20\text{ m}^3$, $V_2 = 0.40\text{ m}^3$, and $V_3 = 2.00\text{ m}^3$.

> [!question]- Part 1. Determine the volume $V_4$ at the start of isentropic compression in $\text{m}^3$.
> **Hint**
>
> Use the Carnot volume-ratio identity $V_2/V_1 = V_3/V_4$.
>
> **Work**
>
> $V_4 = V_3 (V_1 / V_2) = (2.00)(0.20 / 0.40) = 1.000\text{ m}^3$
>
> **Answer:** $V_4 = 1.000$ m^3

> [!question]- Part 2. Determine the low-temperature sink temperature $T_L$ in K.
> **Hint**
>
> $T_L = T_H (V_2 / V_3)^{k - 1}$ along isentropic expansion $2 \to 3$.
>
> **Work**
>
> $T_L = (900)(0.40 / 2.00)^{0.4} = 472.8\text{ K}$
>
> **Answer:** $T_L = 472.8$ K

> [!question]- Part 3. Determine the Carnot thermal efficiency $\eta_{\text{th}}$ in percent.
> **Hint**
>
> $\eta_{\text{th}} = (1 - T_L / T_H) \times 100\%$
>
> **Work**
>
> $\eta_{\text{th}} = (1 - 472.8 / 900) \times 100\% = 47.47\%$
>
> **Answer:** $eta_th = 47.47$ %

### SL2P7

Two Carnot heat engines A and B operate in series between a high-temperature reservoir at $T_1 = 1200$ K and a low-temperature reservoir at $T_3 = 425$ K. Engine A receives $\dot{Q}_1 = 550$ kW and rejects heat at intermediate temperature $T_2$ directly to Engine B.

> [!question]- Part 1. Find the intermediate temperature $T_2$ in K if both engines have equal thermal efficiencies ($\eta_A = \eta_B$).
> **Hint**
>
> Equal efficiencies give the geometric mean: $T_2 = \sqrt{T_1 T_3}$.
>
> **Work**
>
> $T_2 = \sqrt{(1200)(425)} = 714.14\text{ K}$
>
> **Answer:** $T_2 (equal eta) = 714.14$ K

> [!question]- Part 2. Find the intermediate temperature $T_2$ in K if both engines deliver equal power ($\dot{W}_A = \dot{W}_B$).
> **Hint**
>
> Equal power outputs give the arithmetic mean: $T_2 = (T_1 + T_3) / 2$.
>
> **Work**
>
> $T_2 = \frac{ 1200 + 425 }{2} = 812.5\text{ K}$
>
> **Answer:** $T_2 (equal W) = 812.5$ K

> [!question]- Part 3. Find the combined total power output $\dot{W}_{\text{total}}$ of the two engines in kW.
> **Hint**
>
> Overall efficiency is $\eta_{\text{tot}} = 1 - T_3 / T_1$, so $\dot{W}_{\text{total}} = \dot{Q}_1 (1 - T_3 / T_1)$.
>
> **Work**
>
> $\dot{W}_{\text{total}} = (550)(1 - 425 / 1200) = 355.2\text{ kW}$
>
> **Answer:** $W_total = 355.2$ kW

### SL2P8

A Carnot heat pump maintains a house at 25 ${}^\circ$C during winter when the outdoor air is at 6 ${}^\circ$C. The house loses heat at a rate of 90000 kJ/h (use $T(\text{K}) = t({}^\circ\text{C}) + 273$).

> [!question]- Part 1. Determine the reversible coefficient of performance $\text{COP}_{\text{HP,rev}}$.
> **Hint**
>
> Convert both temperatures to Kelvin, then use $\text{COP}_{\text{HP,rev}} = T_H / (T_H - T_L)$.
>
> **Work**
>
> $T_H = 25 + 273 = 298\text{ K}$, $T_L = 6 + 273 = 279\text{ K}$; $\text{COP}_{\text{HP,rev}} = \frac{ 298 }{ 298 - 279 } = 15.68$
>
> **Answer:** $COP_HP,rev = 15.68$

> [!question]- Part 2. Determine the minimum power required to drive the heat pump in kW.
> **Hint**
>
> Convert $\dot{Q}_H$ to kW (divide by 3600), then divide by $\text{COP}_{\text{HP,rev}}$.
>
> **Work**
>
> $\dot{Q}_H = \frac{ 90000 }{3600} = 25.00\text{ kW}$; $\dot{W}_{\text{net,in,min}} = \frac{ 25.00 }{ 15.68 } = 1.59\text{ kW}$
>
> **Answer:** $W_min = 1.594$ kW


## Terms

> [!question]- SL2T1. Thermal energy reservoir (source vs. sink)
> A hypothetical body with a large thermal energy capacity ($mc$) that can supply or absorb finite heat without changing temperature. A source supplies heat ($Q_H$ at $T_H$) and a sink absorbs waste heat ($Q_L$ at $T_L$).

> [!question]- SL2T2. Heat engine
> A cyclic device that receives heat $Q_H$ from a high-temperature source, converts part of it into net work $W_{\text{net,out}}$, and rejects the remaining waste heat $Q_L > 0$ to a low-temperature sink while returning its working fluid to its initial state.

> [!question]- SL2T3. Kelvin-Planck statement of the Second Law
> It is impossible for any device that operates on a cycle to receive heat from a single reservoir and produce a net amount of work (equivalently, no cyclic heat engine can have $100\%$ thermal efficiency).

> [!question]- SL2T4. Refrigerator vs. heat pump
> Both are work-driven reversed cyclic devices that move heat from $T_L$ to $T_H$, differing only in desired output: a refrigerator keeps a cold space cool (desired output $Q_L$), whereas a heat pump keeps a warm space warm (desired output $Q_H$).

> [!question]- SL2T5. Clausius statement of the Second Law
> It is impossible to construct a device that operates in a cycle and produces no effect other than the transfer of heat from a lower-temperature body to a higher-temperature body (a refrigerator or heat pump requires external work input).

> [!question]- SL2T6. Perpetual-motion machine of the first kind (PMM1) vs. second kind (PMM2)
> A PMM1 violates the First Law by creating energy from nothing. A PMM2 satisfies the First Law (energy balances) but violates the Second Law, such as a single-reservoir $100\%$ heat engine or a work-free refrigerator.

> [!question]- SL2T7. Reversible process and irreversibilities
> A reversible process can be reversed without leaving any trace on the surroundings (zero net heat and work change). Irreversibilities are physical effects that prevent reversal: friction, unrestrained expansion, heat transfer across a finite $\Delta T$, mixing, electrical resistance, inelastic deformation, and chemical reactions.

> [!question]- SL2T8. Internally, externally, and totally reversible processes
> Internally reversible means no irreversibilities occur inside the system boundary; externally reversible means none occur outside (heat transfer crosses $dT \to 0$); totally reversible means both hold simultaneously.

> [!question]- SL2T9. Carnot cycle (four processes)
> A totally reversible cycle made of two reversible isothermal processes (heat addition at $T_H$, heat rejection at $T_L$) and two reversible adiabatic (isentropic) processes (expansion $T_H \to T_L$ and compression $T_L \to T_H$).

> [!question]- SL2T10. Carnot principles (two statements)
> (1) The efficiency of an irreversible heat engine is always less than that of a reversible engine between the same two reservoirs. (2) All reversible heat engines operating between the same two reservoirs have the exact same efficiency, regardless of working fluid.

> [!question]- SL2T11. Thermodynamic (Kelvin) temperature scale and thermal pollution
> The Kelvin scale is an absolute temperature scale independent of any working substance, defined by $(Q_H/Q_L)_{\text{rev}} = T_H/T_L$ with $T_{\text{tp}} = 273.16\text{ K}$. Thermal pollution is the ecological disruption caused by dumping unmanaged waste heat into rivers or lakes.


## Theory check

> [!question]- SL2C1. Why does an isothermal expansion of an ideal gas convert $100\%$ of heat into work ($Q = W_n$) without violating the Kelvin-Planck statement?
> Kelvin-Planck forbids $100\%$ heat-to-work conversion only for a cyclic device returning to its initial state. A single isothermal expansion is non-cyclic and leaves the gas at a larger volume and lower pressure.

> [!question]- SL2C2. How are the Kelvin-Planck and Clausius statements related, and how is that shown?
> They are logically equivalent: coupling a hypothetical $100\%$ Kelvin-Planck-violating engine to an ordinary refrigerator moves heat from $T_L$ to $T_H$ with zero net external work, violating the Clausius statement (and vice versa).

> [!question]- SL2C3. An inventor claims a cyclic power plant receives $500\text{ kW}$ at $1200\text{ K}$, rejects $100\text{ kW}$ at $300\text{ K}$, and outputs $400\text{ kW}$. Which law(s) does it satisfy or violate?
> It satisfies the First Law ($500 - 100 = 400\text{ kW}$), but its claimed efficiency ($400/500 = 80\%$) exceeds the Carnot ceiling ($1 - 300/1200 = 75\%$), so it violates the Second Law (an impossible PMM2).

> [!question]- SL2C4. Which raises Carnot efficiency $\eta_{\text{th,rev}} = 1 - T_L/T_H$ more: lowering sink temperature $T_L$ by $1\text{ K}$ or raising source temperature $T_H$ by $1\text{ K}$?
> Lowering $T_L$ by $1\text{ K}$ raises $\eta_{\text{th,rev}}$ more, because $|\partial \eta / \partial T_L| = 1/T_H$ is always larger than $\partial \eta / \partial T_H = T_L/T_H^2$ since $T_L < T_H$.

> [!question]- SL2C5. Why is calling the Carnot cycle 'the most efficient thermodynamic cycle' without qualification false?
> Carnot's theorem applies only between the same two constant-temperature reservoirs ($T_H$ and $T_L$). A real engine running between wide temperature limits can easily beat a Carnot cycle running between narrow limits, and ideal Stirling and Ericsson cycles match Carnot efficiency between the same $T_H$ and $T_L$.

> [!question]- SL2C6. Why can you NOT use $Q_H/Q_L = T_H/T_L$ on a real (irreversible) heat engine or refrigerator?
> The equality $(Q_H/Q_L)_{\text{rev}} = T_H/T_L$ holds strictly for totally reversible (Carnot) cycles. For any actual irreversible cycle, use First Law energy balance ($Q_H = Q_L + W_{\text{net}}$) with the actual $\eta_{\text{th}}$ or $\text{COP}$.

> [!question]- SL2C7. Why is boiling water at constant pressure in a frictionless piston-cylinder internally reversible yet externally irreversible when heated by a furnace $10{}^\circ\text{C}$ hotter?
> Inside the boundary, the fluid changes phase in quasi-equilibrium at constant temperature (internally reversible), but outside the boundary heat crosses a finite temperature difference $\Delta T = 10{}^\circ\text{C}$ (externally irreversible).

> [!question]- SL2C8. Why does a heat pump always outperform $1:1$ electric resistance heating, and why does its COP drop sharply at cryogenic temperatures?
> Since $\text{COP}_{\text{HP}} = \text{COP}_R + 1$ and $\text{COP}_R > 0$, a heat pump always delivers more heat than the work input ($\text{COP}_{\text{HP}} > 1$, beating resistance heating's $\text{COP} = 1$). As $T_L \to 0\text{ K}$, $\text{COP}_{R,\text{rev}} = T_L/(T_H - T_L) \to 0$, so required work per unit cooling approaches infinity.

> [!question]- SL2C9. What does 'quality of thermal energy' mean, and what happens when $100\text{ kJ}$ of heat transfers from $1000\text{ K}$ to $300\text{ K}$ across a metal wall?
> Higher-temperature thermal energy has higher quality because a larger fraction can be converted into work. Transferring $100\text{ kJ}$ across that $700\text{ K}$ drop conserves the $100\text{ kJ}$ quantity (First Law) but destroys its $70\text{ kJ}$ Carnot work potential (irreversible energy degradation, $\Delta S_{\text{total}} > 0$).
