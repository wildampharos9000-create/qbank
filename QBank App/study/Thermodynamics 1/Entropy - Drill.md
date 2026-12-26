---
type: drill-set
generated: drill_to_md
drill: thermo1-entropy
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Entropy"
companion: "[[Entropy - Reviewer]]"
tags:
  - drill
---
# Entropy - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Entropy - Reviewer]].

## Formulas from memory

> [!question]- EN1F1. Clausius inequality, differential definition of entropy, and isothermal internally reversible entropy change
> $$\oint \frac{\delta Q}{T} \le 0, \qquad dS = \left(\frac{\delta Q}{T}\right)_{\text{int rev}}, \qquad \Delta S_{\text{isothermal}} = \frac{Q}{T_0}$$ with $T$ and $T_0$ in absolute units ($\text{K}$ or ${}^\circ\text{R}$), $S$ in $\text{kJ/K}$ ($\text{Btu}/{}^\circ\text{R}$).

> [!question]- EN1F2. Increase of Entropy Principle and entropy generation $S_{\text{gen}}$ criteria
> $$S_{\text{gen}} = \Delta S_{\text{total}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$$ Criteria: $S_{\text{gen}} > 0$ (irreversible), $S_{\text{gen}} = 0$ (reversible), $S_{\text{gen}} < 0$ (impossible).

> [!question]- EN1F3. Specific entropy and quality of a saturated liquid-vapor mixture, plus the compressed-liquid approximation
> $$s = s_f + x\,s_{fg}, \qquad x = \frac{s - s_f}{s_{fg}}, \qquad s_{\text{comp liq}}(P, T) \approx s_{f @ T}$$ Always verify $s_f < s < s_g$ before computing $x$, and evaluate compressed-liquid $s_f$ at temperature $T$, never at $P$.

> [!question]- EN1F4. First and second $T\,ds$ (Gibbs) relations
> $$T\,ds = du + P\,dv \qquad \text{and} \qquad T\,ds = dh - v\,dP$$ Valid for all processes (reversible or irreversible) and all simple compressible systems (closed or open) because they contain only properties.

> [!question]- EN1F5. Boltzmann microscopic entropy relation and the Third Law of Thermodynamics
> $$S = k \ln W, \qquad \lim_{T \to 0\ \text{K}} S_{\text{perfect crystal}} = 0$$ where $k = 1.3806 \times 10^{-23}\text{ J/K}$ and $W$ is the number of microstates.

> [!question]- EN1F6. Entropy change of an incompressible solid or liquid with average specific heat $c_{\text{avg}}$
> $$\Delta s = c_{\text{avg}} \ln\frac{T_2}{T_1}, \qquad \Delta S = m c_{\text{avg}} \ln\frac{T_2}{T_1}$$ with $T_1, T_2$ in absolute units. For an isentropic incompressible process ($\Delta s = 0$), $T_2 = T_1$.

> [!question]- EN1F7. Ideal-gas specific entropy change: both constant-specific-heat forms and the variable-specific-heat $s^\circ$ form
> $$\Delta s = c_{v,\text{avg}} \ln\frac{T_2}{T_1} + R \ln\frac{v_2}{v_1} = c_{p,\text{avg}} \ln\frac{T_2}{T_1} - R \ln\frac{P_2}{P_1}$$ Variable $c_p$ (Table A-17): $$\Delta s = s^\circ_2 - s^\circ_1 - R \ln\frac{P_2}{P_1}$$

> [!question]- EN1F8. Ideal-gas isentropic relations for constant $k$ and variable specific heats ($P_r, v_r$)
> Constant $k$: $$\frac{T_2}{T_1} = \left(\frac{v_1}{v_2}\right)^{k-1} = \left(\frac{P_2}{P_1}\right)^{(k-1)/k}, \qquad \frac{P_2}{P_1} = \left(\frac{v_1}{v_2}\right)^k$$ Variable $c_p$: $$\frac{P_2}{P_1} = \frac{P_{r2}}{P_{r1}}, \qquad \frac{v_2}{v_1} = \frac{v_{r2}}{v_{r1}}$$

> [!question]- EN1F9. Reversible steady-flow work (general and incompressible pump), ideal-gas polytropic/isothermal compressor work, and optimal two-stage interstage pressure
> $$w_{\text{rev}} = -\int_1^2 v\,dP - \Delta\text{ke} - \Delta\text{pe}, \qquad w_{\text{pump,rev}} = v(P_2 - P_1)$$ Polytropic/isothermal compressor: $$w_{\text{comp,in}} = \frac{nRT_1}{n-1}\left[\left(\frac{P_2}{P_1}\right)^{(n-1)/n} - 1\right], \quad w_{\text{iso}} = RT\ln\frac{P_2}{P_1}, \quad P_x = \sqrt{P_1 P_2}$$

> [!question]- EN1F10. Isentropic efficiencies of a turbine ($\eta_T$), compressor ($\eta_C$), pump ($\eta_P$), and nozzle ($\eta_N$)
> $$\eta_T = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}, \quad \eta_C = \frac{h_{2s} - h_1}{h_{2a} - h_1}, \quad \eta_P = \frac{v(P_2 - P_1)}{h_{2a} - h_1}, \quad \eta_N = \frac{V_{2a}^2 / 2}{V_{2s}^2 / 2} \approx \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$$

> [!question]- EN1F11. General entropy balance for a closed system and for a steady-flow control volume
> Closed system: $$\sum \frac{Q_k}{T_k} + S_{\text{gen}} = (S_2 - S_1)_{\text{sys}}$$ Steady-flow control volume: $$\dot{S}_{\text{gen}} = \sum \dot{m}_e s_e - \sum \dot{m}_i s_i - \sum \frac{\dot{Q}_k}{T_k}$$

> [!question]- EN1F12. Gouy-Stodola irreversibility theorem, nonflow exergy ($\phi$), flow exergy ($\psi$), and Second-Law efficiency ($\eta_{II}$)
> $$I = X_{\text{destroyed}} = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}, \qquad \eta_{II} = \frac{\eta_{\text{th}}}{\eta_{\text{th,rev}}} = \frac{W_u}{W_{\text{rev}}} = \frac{\text{COP}}{\text{COP}_{\text{rev}}}$$ Exergy: $$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \text{ke} + \text{pe}, \qquad \psi = (h - h_0) - T_0(s - s_0) + \text{ke} + \text{pe}$$


## Problems with fresh numbers

### EN1P1

A constant-temperature heat source at 800 K transfers 1400 kJ of heat to a constant-temperature heat sink at 550 K.

> [!question]- Part 1. Find the entropy change of the heat source $\Delta S_{\text{source}}$ in kJ/K.
> **Hint**
>
> Heat leaves the source ($Q_{\text{source}} = -Q$), so $\Delta S_{\text{source}} = -Q / T_H$.
>
> **Work**
>
> $\Delta S_{\text{source}} = \frac{-1400\text{ kJ}}{800\text{ K}} = -1.750\text{ kJ/K}$
>
> **Answer:** $dS_source = -1.750$ kJ/K

> [!question]- Part 2. Find the entropy change of the sink $\Delta S_{\text{sink}}$ and the total entropy generated $S_{\text{gen}}$ in kJ/K.
> **Hint**
>
> $\Delta S_{\text{sink}} = +Q / T_L$, and $S_{\text{gen}} = \Delta S_{\text{source}} + \Delta S_{\text{sink}}$.
>
> **Work**
>
> $\Delta S_{\text{sink}} = \frac{+1400}{550} = 2.545\text{ kJ/K}$, $S_{\text{gen}} = -1.750 + 2.545 = 0.795\text{ kJ/K}$
>
> **Answer:** $dS_sink = 2.545$ kJ/K; $S_gen = 0.7955$ kJ/K

### EN1P2

Air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $c_{p,\text{avg}} = 1.005\text{ kJ/(kg}\cdot\text{K)}$) is compressed from 120 kPa and 16 ${}^\circ$C to 900 kPa and 115 ${}^\circ$C. Use $T(\text{K}) = t({}^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the specific entropy change $\Delta s = s_2 - s_1$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> Convert both temperatures to Kelvin, then use $\Delta s = c_{p,\text{avg}}\ln(T_2/T_1) - R\ln(P_2/P_1)$.
>
> **Work**
>
> $T_1 = 16 + 273 = 289\text{ K}$, $T_2 = 115 + 273 = 388\text{ K}$; $\Delta s = (1.005)\ln\left(\frac{388}{289}\right) - (0.287)\ln\left(\frac{900}{120}\right) = -0.2822\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $ds = -0.2822$ kJ/(kg·K)

### EN1P3

An ideal gas ($k = 1.667$) is compressed reversibly and adiabatically from 14 psia and 65 ${}^\circ$F to 320 ${}^\circ$F. Use $T({}^\circ\text{R}) = t({}^\circ\text{F}) + 460$.

> [!question]- Part 1. Find the final pressure $P_2$ in psia.
> **Hint**
>
> Convert both temperatures to Rankine, then use $P_2 = P_1 (T_2/T_1)^{k/(k-1)}$.
>
> **Work**
>
> $T_1 = 65 + 460 = 525\ {}^\circ\text{R}$, $T_2 = 320 + 460 = 780\ {}^\circ\text{R}$; $P_2 = (14)\left(\frac{780}{525}\right)^{1.667/(1.667-1)} = 37.66\text{ psia}$
>
> **Answer:** $P2 = 37.66$ psia

> [!question]- Part 2. Find the volume compression ratio $r_v = v_1/v_2$.
> **Hint**
>
> For an isentropic ideal gas, $v_1/v_2 = (T_2/T_1)^{1/(k-1)}$.
>
> **Work**
>
> $r_v = \left(\frac{780}{525}\right)^{1/(1.667-1)} = 1.810$
>
> **Answer:** $r_v = 1.810$

### EN1P4

Air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$) enters a reversible steady-flow compressor at 120 kPa and 285 K and is compressed to 900 kPa.

> [!question]- Part 1. Find the optimal interstage pressure $P_x$ (in kPa) for two-stage compression with perfect intercooling back to 285 K.
> **Hint**
>
> Minimum two-stage work occurs at equal pressure ratios: $P_x = \sqrt{P_1 P_2}$.
>
> **Work**
>
> $P_x = \sqrt{(120)(900)} = 328.6\text{ kPa}$
>
> **Answer:** $P_x = 328.6$ kPa

> [!question]- Part 2. Find the total work input $w_{\text{2-stage}}$ for ideal two-stage polytropic compression ($n = 1.35$) and compare it with reversible isothermal compression work $w_{\text{iso}}$, both in kJ/kg.
> **Hint**
>
> $w_{\text{2-stage}} = 2 \cdot \frac{nRT_1}{n-1}[(P_x/P_1)^{(n-1)/n} - 1]$ and $w_{\text{iso}} = RT_1\ln(P_2/P_1)$.
>
> **Work**
>
> $w_{\text{2-stage}} = 2 \cdot \frac{(1.35)(0.287)(285)}{1.35-1}\left[\left(\frac{328.63}{120}\right)^{(1.35-1)/1.35} - 1\right] = 188.3\text{ kJ/kg}$; $w_{\text{iso}} = (0.287)(285)\ln\left(\frac{900}{120}\right) = 164.8\text{ kJ/kg}$
>
> **Answer:** $w_2-stage = 188.3$ kJ/kg; $w_iso = 164.8$ kJ/kg

### EN1P5

Air ($c_p = 1.11\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.349$) enters an adiabatic nozzle at 320 kPa and 1050 K with negligible velocity and expands to 140 kPa. The nozzle isentropic efficiency is $\eta_N = 88\%$.

> [!question]- Part 1. Find the isentropic exit temperature $T_{2s}$ (in K) and maximum possible exit velocity $V_{2s}$ (in m/s).
> **Hint**
>
> $T_{2s} = T_1(P_2/P_1)^{(k-1)/k}$ and $V_{2s} = \sqrt{2000\,c_p(T_1 - T_{2s})}$.
>
> **Work**
>
> $T_{2s} = (1050)\left(\frac{140}{320}\right)^{0.349/1.349} = 847.8\text{ K}$; $V_{2s} = \sqrt{2000(1.11)(1050 - 847.8)} = 669.9\text{ m/s}$
>
> **Answer:** $T_2s = 847.8$ K; $V_2s = 669.9$ m/s

> [!question]- Part 2. Find the actual exit temperature $T_{2a}$ (in K) and actual exit velocity $V_{2a}$ (in m/s).
> **Hint**
>
> $T_{2a} = T_1 - \eta_N(T_1 - T_{2s})$ and $V_{2a} = \sqrt{\eta_N}\,V_{2s}$ (remember the square root on $\eta_N$).
>
> **Work**
>
> $T_{2a} = 1050 - (88/100)(1050 - 847.8) = 872.1\text{ K}$; $V_{2a} = \sqrt{88/100}(669.9) = 628.5\text{ m/s}$
>
> **Answer:** $T_2a = 872.1$ K; $V_2a = 628.5$ m/s

### EN1P6

Steady heat transfers at $\dot{Q} = 675\text{ W}$ through a brick wall whose inner and outer surfaces are at 21 ${}^\circ$C and 9 ${}^\circ$C, while the room air is at 29 ${}^\circ$C and outdoor air is at -2 ${}^\circ$C. Use $T(\text{K}) = t({}^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the rate of entropy generation within the wall alone ($\dot{S}_{\text{gen,wall}}$) in W/K.
> **Hint**
>
> Apply the steady-state entropy balance to the wall boundaries: $\dot{S}_{\text{gen,wall}} = \dot{Q}/T_{w2} - \dot{Q}/T_{w1}$.
>
> **Work**
>
> $\dot{S}_{\text{gen,wall}} = \frac{675}{282} - \frac{675}{294} = 0.0977\text{ W/K}$
>
> **Answer:** $Sdot_gen,wall = 0.09770$ W/K

> [!question]- Part 2. Find the total rate of entropy generation for the extended system including both air films ($\dot{S}_{\text{gen,total}}$) in W/K.
> **Hint**
>
> Extend the boundary to room and outdoor temperatures: $\dot{S}_{\text{gen,total}} = \dot{Q}/T_{\text{out}} - \dot{Q}/T_{\text{in}}$.
>
> **Work**
>
> $\dot{S}_{\text{gen,total}} = \frac{675}{271} - \frac{675}{302} = 0.2557\text{ W/K}$
>
> **Answer:** $Sdot_gen,total = 0.2557$ W/K

### EN1P7

An iron casting of mass 60 kg ($c_{\text{avg}} = 0.45\text{ kJ/(kg}\cdot\text{K)}$) initially at 580 K is quenched in a large lake at 285 K until it reaches thermal equilibrium.

> [!question]- Part 1. Find the entropy change of the iron casting $\Delta S_{\text{iron}}$ in kJ/K.
> **Hint**
>
> For an incompressible solid, $\Delta S_{\text{iron}} = m c_{\text{avg}}\ln(T_{\text{lake}}/T_1)$.
>
> **Work**
>
> $\Delta S_{\text{iron}} = (60)(0.45)\ln\left(\frac{285}{580}\right) = -19.185\text{ kJ/K}$
>
> **Answer:** $dS_iron = -19.185$ kJ/K

> [!question]- Part 2. Find the entropy change of the lake $\Delta S_{\text{lake}}$ and the total entropy generated $S_{\text{gen}}$ in kJ/K.
> **Hint**
>
> $Q_{\text{out}} = m c_{\text{avg}}(T_1 - T_{\text{lake}})$, $\Delta S_{\text{lake}} = Q_{\text{out}}/T_{\text{lake}}$, and $S_{\text{gen}} = \Delta S_{\text{iron}} + \Delta S_{\text{lake}}$.
>
> **Work**
>
> $Q_{\text{out}} = (60)(0.45)(580 - 285) = 7,965.0\text{ kJ}$, $\Delta S_{\text{lake}} = \frac{7,965.0}{285} = 27.947\text{ kJ/K}$, $S_{\text{gen}} = -19.185 + 27.947 = 8.763\text{ kJ/K}$
>
> **Answer:** $dS_lake = 27.947$ kJ/K; $S_gen = 8.763$ kJ/K

### EN1P8

A steady-state heat engine receives 800 kW of heat from a furnace at 1500 K, rejects waste heat to the environment at 290 K, and delivers 232.3 kW of actual power.

> [!question]- Part 1. Find the reversible power output $\dot{W}_{\text{rev}}$ and the irreversibility rate $\dot{I}$ in kW.
> **Hint**
>
> $\dot{W}_{\text{rev}} = (1 - T_0/T_H)\dot{Q}_{\text{in}}$ and $\dot{I} = \dot{W}_{\text{rev}} - \dot{W}_u$.
>
> **Work**
>
> $\dot{W}_{\text{rev}} = \left(1 - \frac{290}{1500}\right)(800) = 645.3\text{ kW}$; $\dot{I} = 645.3 - 232.3 = 413.0\text{ kW}$
>
> **Answer:** $Wdot_rev = 645.3$ kW; $Idot = 413.0$ kW

> [!question]- Part 2. Find the Second-Law efficiency $\eta_{II}$ in %.
> **Hint**
>
> $\eta_{II} = (\dot{W}_u / \dot{W}_{\text{rev}}) \times 100\%$.
>
> **Work**
>
> $\eta_{II} = \frac{232.3}{645.3} \times 100\% = 36.0\%$
>
> **Answer:** $eta_II = 36.00$ %


## Terms

> [!question]- EN1T1. Clausius inequality
> The statement that the cyclic integral $\oint \delta Q/T$ around any thermodynamic cycle is always $\le 0$ (equal to $0$ for internally reversible cycles, $< 0$ for irreversible cycles, and $> 0$ is impossible).

> [!question]- EN1T2. Entropy ($S$, $s$)
> An extensive thermodynamic state property defined by $dS = (\delta Q/T)_{\text{int rev}}$; microscopically, a measure of molecular disorder or randomness, and macroscopically, a tracker of energy quality degradation.

> [!question]- EN1T3. Entropy generation ($S_{\text{gen}}$)
> The entropy created inside a system boundary solely by irreversibilities (friction, unrestrained expansion, mixing, finite-$\Delta T$ heat transfer); always $\ge 0$ and not a thermodynamic property.

> [!question]- EN1T4. Isentropic process
> A constant-entropy process ($s_2 = s_1$, $\Delta s = 0$); customarily achieved by an internally reversible and adiabatic process, serving as the ideal benchmark for turbines, compressors, pumps, and nozzles.

> [!question]- EN1T5. Mollier diagram ($h$-$s$ diagram)
> An enthalpy-entropy property chart where vertical distance ($\Delta h$) directly measures adiabatic steady-flow work and horizontal shift ($\Delta s$) directly measures irreversibility.

> [!question]- EN1T6. Third Law of Thermodynamics (Nernst-Planck statement)
> The entropy of a pure perfect crystalline substance approaches zero as the absolute thermodynamic temperature approaches zero ($S \to 0$ as $T \to 0\text{ K}$), establishing an absolute zero reference for entropy.

> [!question]- EN1T7. Relative pressure ($P_r$) and relative specific volume ($v_r$)
> Dimensionless temperature-only functions tabulated for air in Table A-17 ($P_r = \exp(s^\circ/R)$, $v_r = T/P_r$) used strictly for exact variable-specific-heat isentropic processes of ideal gases (not reduced properties $P/P_{\text{cr}}$).

> [!question]- EN1T8. Dead state
> The reference state in which a system is in thermal, mechanical, and chemical equilibrium with its environment ($T_0, P_0$, zero relative velocity and elevation; default $25{}^\circ\text{C}, 101.325\text{ kPa}$), where exergy equals zero.

> [!question]- EN1T9. Exergy (availability), nonflow ($\phi$) vs. flow ($\psi$)
> The maximum useful work obtainable as a system comes into equilibrium with the dead state; nonflow exergy $\phi$ applies to stored closed-system mass, while flow exergy $\psi = \phi + (P - P_0)v$ applies to a flowing stream.

> [!question]- EN1T10. Irreversibility ($I$ or $X_{\text{destroyed}}$)
> The wasted work potential caused by irreversibilities during a process, equal to $W_{\text{rev}} - W_u$ (or $T_0 S_{\text{gen}}$ by the Gouy-Stodola theorem).


## Theory check

> [!question]- EN1C1. Does an adiabatic process ($Q = 0$) automatically mean an isentropic process ($s_2 = s_1$)?
> No. Isentropic requires both adiabatic and internally reversible conditions. An adiabatic throttling valve or a real turbine with friction has $Q = 0$ yet generates entropy, so $s_2 > s_1$.

> [!question]- EN1C2. Can the entropy of a closed system decrease during a real process without violating the Second Law?
> Yes. Cooling a system (rejecting heat) lowers its entropy ($\Delta S_{\text{sys}} < 0$). The Second Law requires only that total entropy generation $S_{\text{gen}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$.

> [!question]- EN1C3. What does the area under a process curve on a $T$-$s$ diagram represent for (a) an internally reversible process and (b) an irreversible process?
> (a) For an internally reversible process, $\int T\,ds$ equals the heat transfer $q_{\text{int rev}}$. (b) For an irreversible process, the area has no direct physical meaning as heat transfer because it exceeds actual $q$ by $\int T\,\delta s_{\text{gen}}$.

> [!question]- EN1C4. Why is a constant-volume line steeper than a constant-pressure line passing through the same state on an ideal-gas $T$-$s$ diagram?
> From the $T\,ds$ relations, $(\partial T/\partial s)_v = T/c_v$ and $(\partial T/\partial s)_P = T/c_p$. Because $c_p = c_v + R > c_v$, we always have $T/c_v > T/c_p$.

> [!question]- EN1C5. Why do steam power plants condense steam to liquid before pumping it to boiler pressure instead of compressing vapor directly?
> Reversible steady-flow work equals $\int v\,dP$, which scales directly with specific volume $v$. Because vapor has roughly $1000\times$ the specific volume of liquid at low pressure, compressing vapor consumes over $500\times$ more shaft work.

> [!question]- EN1C6. How does entropy cross a control volume boundary, and how much entropy is transferred by shaft or boundary work?
> Entropy crosses a boundary only with heat transfer ($Q/T$) and mass flow ($m s$). Work is organized energy transfer and carries zero entropy ($S_{\text{work}} = 0$).

> [!question]- EN1C7. Why does an electric resistance heater with $100\%$ First-Law efficiency have a very low Second-Law efficiency (around $3\text{ to }6\%$)?
> It converts high-grade electrical work (100% exergy) directly into low-temperature room heat, whose exergy fraction is only $1 - T_0/T_H$; a reversible heat pump would deliver $\text{COP}_{\text{HP,rev}} = T_H/(T_H - T_0)$ times as much heat per unit work.

> [!question]- EN1C8. Why is waste heat $Q_L$ rejected to the environment not the same thing as irreversibility $I$, and can nonflow exergy $\phi$ ever be negative?
> Even a reversible Carnot engine must reject unavailable heat $Q_L = (T_0/T_H)Q_H$ with $I = 0$; irreversibility is only the lost work potential $I = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}$. Nonflow exergy $\phi$ is always $\ge 0$ (even for cold ice or vacuum), whereas flow exergy $\psi$ can be negative when $P < P_0$.
