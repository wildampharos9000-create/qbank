---
type: drill-set
generated: drill_to_md
drill: thermo1-energy-work-heat-and-the-first-law
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Energy, Work, Heat, and the First Law for Closed Systems"
companion: "[[Energy, Work, Heat, and the First Law for Closed Systems - Reviewer]]"
tags:
  - drill
---
# Energy, Work, Heat, and the First Law for Closed Systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Energy, Work, Heat, and the First Law for Closed Systems - Reviewer]].

## Formulas from memory

> [!question]- FL1F1. Specific total energy $e$ and specific mechanical energy $e_{\text{mech}}$ of a fluid
> $$e = u + \frac{V^2}{2} + gz, \qquad e_{\text{mech}} = \frac{P}{\rho} + \frac{V^2}{2} + gz$$ with $1\ \text{kJ/kg} = 1000\ \text{m}^2/\text{s}^2$ and $g = 9.81\ \text{m/s}^2$.

> [!question]- FL1F2. Sensible heat $Q_s$ and latent heat $Q_L$ (with standard water reference values in SI)
> $$Q_s = mc\Delta T, \qquad Q_L = \pm mL$$ For water: $c_w = 4.186\ \text{kJ/(kg}\cdot\text{K)}$, $L_f = 334\ \text{kJ/kg}$, and $L_v = 2257\ \text{kJ/kg}$.

> [!question]- FL1F3. General energy balance, closed-system First Law (ME sign convention), and complete-cycle relation
> $$E_{\text{in}} - E_{\text{out}} = \Delta E_{\text{system}}, \qquad Q - W = \Delta U + \Delta\text{KE} + \Delta\text{PE}$$ For a complete cycle ($\Delta E = 0$): $Q_{\text{net,in}} = W_{\text{net,out}}$.

> [!question]- FL1F4. Enthalpy definition and the constant-pressure closed-system energy identity
> $$H = U + PV \quad (h = u + Pv)$$ For a quasi-equilibrium constant-pressure closed process: $$Q - W_{\text{other}} = \Delta U + W_b = \Delta H$$

> [!question]- FL1F5. Electrical power, rotating shaft power, and linear spring work
> $$\dot{W}_e = \mathbf{V}I = I^2 R = \frac{\mathbf{V}^2}{R}, \qquad \dot{W}_{\text{sh}} = 2\pi\dot{n}T, \qquad W_{\text{spring}} = \frac{1}{2}k(x_2^2 - x_1^2)$$ with $\dot{n}$ in rev/s ($\text{rpm}/60$), $T$ in $\text{N}\cdot\text{m}$, and $k$ in kN/m.

> [!question]- FL1F6. Surface tension work of a liquid film, gravitational raising power, and acceleration work
> $$W_{\text{surface}} = 2b\sigma_s\Delta x, \qquad \dot{W}_g = mgV_{\text{vertical}}, \qquad W_a = \frac{1}{2}m(V_2^2 - V_1^2)$$ The factor of $2$ accounts for both top and bottom liquid-air surfaces.

> [!question]- FL1F7. Nonflow reversible boundary work $W_n$ vs. steady-flow reversible shaft work $W_s$
> $$W_n = \int_1^2 P\,dV \quad (\text{closed system}), \qquad W_s = -\int_1^2 V\,dP \quad (\text{open steady-flow, } \Delta\text{KE} = \Delta\text{PE} = 0)$$

> [!question]- FL1F8. Moving-boundary work $W_b$ for constant-$V$, constant-$P$, isothermal ideal gas, and polytropic ($n \neq 1$) paths
> Constant $V$: $W_b = 0$. Constant $P$: $W_b = P_0(V_2 - V_1)$. Isothermal ideal gas: $W_b = P_1 V_1 \ln(V_2/V_1)$. Polytropic ($n \neq 1$): $$W_b = \frac{P_2 V_2 - P_1 V_1}{1 - n} = \frac{mR(T_2 - T_1)}{1 - n}$$

> [!question]- FL1F9. Ideal-gas $\Delta U$, $\Delta H$, and general two-term $\Delta S$ formulas (constant specific heats)
> $$\Delta U = m c_v (T_2 - T_1), \qquad \Delta H = m c_p (T_2 - T_1)$$ $$\Delta S = m c_v \ln\left(\frac{T_2}{T_1}\right) + mR\ln\left(\frac{V_2}{V_1}\right) = m c_p \ln\left(\frac{T_2}{T_1}\right) - mR\ln\left(\frac{P_2}{P_1}\right)$$

> [!question]- FL1F10. Polytropic process $T$-$P$-$V$ relations, polytropic specific heat $C_n$, and polytropic heat transfer $Q$ for an ideal gas
> $$\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{n-1} = \left(\frac{P_2}{P_1}\right)^{\frac{n-1}{n}}, \qquad C_n = c_v\left(\frac{k - n}{1 - n}\right), \qquad Q = m C_n (T_2 - T_1)$$

> [!question]- FL1F11. Incompressible substance $\Delta u$, $\Delta h$, compressed-liquid enthalpy estimate, and insulated calorimetry balance
> $$\Delta u = c_{\text{avg}}\Delta T, \qquad \Delta h = c_{\text{avg}}\Delta T + v\Delta P, \qquad h_{@P,T} \approx h_{f@T} + v_{f@T}(P - P_{\text{sat}@T})$$ Insulated mixing: $m_h c_h (T_h - T_{\text{eq}}) = m_c c_c (T_{\text{eq}} - T_c)$.

> [!question]- FL1F12. Combined pump-motor efficiency, combined turbine-generator efficiency, and annual electric energy saved by a high-efficiency motor
> $$\eta_{\text{pump-motor}} = \eta_p \eta_m = \frac{\Delta\dot{E}_{\text{mech,fluid}}}{\dot{W}_{\text{elec,in}}}, \qquad \eta_{\text{turbine-gen}} = \eta_t \eta_g = \frac{\dot{W}_{\text{elec,out}}}{|\Delta\dot{E}_{\text{mech,fluid}}|}$$ $$\Delta E = \dot{W}_{\text{shaft}} \cdot H \cdot LF \left(\frac{1}{\eta_{\text{st}}} - \frac{1}{\eta_{\text{eff}}}\right)$$


## Problems with fresh numbers

### FL1P1

A rotating drive shaft transmits a constant torque of 220 $\text{N}\cdot\text{m}$ while turning at 3000 rpm. Use $1\ \text{hp} = 0.7457\ \text{kW}$.

> [!question]- Part 1. Determine the shaft power transmitted in kW.
> **Hint**
>
> $\dot{W}_{\text{sh}} = 2\pi (N/60) T / 1000$
>
> **Work**
>
> $\dot{W}_{\text{sh}} = 2\pi (3000/60)(220) / 1000 = 69.12\ \text{kW}$
>
> **Answer:** $W_sh = 69.12$ kW

> [!question]- Part 2. Convert this shaft power to mechanical horsepower (hp).
> **Hint**
>
> $\dot{W}_{\text{hp}} = \dot{W}_{\text{kW}} / 0.7457$
>
> **Work**
>
> $\dot{W}_{\text{hp}} = 69.12 / 0.7457 = 92.7\ \text{hp}$
>
> **Answer:** $W_hp = 92.68$ hp

### FL1P2

A hydraulic turbine-generator sits 120 m below the free surface of a large reservoir supplying water at $\dot{m} = 1400\ \text{kg/s}$ (neglect exit kinetic energy; $g = 9.81\ \text{m/s}^2$). The turbine shaft delivers 1384 kW and the generator outputs 1315 kW of electricity.

> [!question]- Part 1. Find the rate of mechanical energy supplied by the water in kW.
> **Hint**
>
> $|\Delta\dot{E}_{\text{mech}}| = \dot{m} g \Delta z / 1000$
>
> **Work**
>
> $|\Delta\dot{E}_{\text{mech}}| = (1400)(9.81)(120) / 1000 = 1,648.1\ \text{kW}$
>
> **Answer:** $E_mech_dot = 1,648.1$ kW

> [!question]- Part 2. Determine the turbine mechanical efficiency in %.
> **Hint**
>
> $\eta_{\text{turbine}} = \dot{W}_{\text{shaft}} / |\Delta\dot{E}_{\text{mech}}|$
>
> **Work**
>
> $\eta_{\text{turbine}} = (1384 / 1,648.1) \times 100 = 84.0\%$
>
> **Answer:** $eta_t = 83.98$ %

> [!question]- Part 3. Determine the combined turbine-generator efficiency in %.
> **Hint**
>
> $\eta_{\text{turbine-gen}} = \dot{W}_{\text{elec}} / |\Delta\dot{E}_{\text{mech}}|$
>
> **Work**
>
> $\eta_{\text{turbine-gen}} = (1315 / 1,648.1) \times 100 = 79.8\%$
>
> **Answer:** $eta_tg = 79.79$ %

### FL1P3

A piston-cylinder device initially contains 0.45 $\text{m}^3$ of air at 180 kPa. The air is compressed isothermally in a quasi-equilibrium manner to 0.135 $\text{m}^3$. Treat air as an ideal gas.

> [!question]- Part 1. Find the final pressure $P_2$ in kPa.
> **Hint**
>
> Boyle's law: $P_1 V_1 = P_2 V_2$
>
> **Work**
>
> $P_2 = P_1 V_1 / V_2 = (180)(0.45) / (0.135) = 600.0\ \text{kPa}$
>
> **Answer:** $P_2 = 600.0$ kPa

> [!question]- Part 2. Find the boundary work $W_b$ in kJ using the ME sign convention ($W_{\text{out}} > 0$).
> **Hint**
>
> $W_b = P_1 V_1 \ln(V_2 / V_1)$ (negative for compression)
>
> **Work**
>
> $W_b = (180)(0.45) \ln(0.135 / 0.45) = -97.52\ \text{kJ}$
>
> **Answer:** $W_b = -97.52$ kJ

### FL1P4

A piston-cylinder device ($A = 0.20\ \text{m}^2$) contains 0.10 $\text{m}^3$ of gas at 220 kPa. A linear spring ($k = 200\ \text{kN/m}$) touches the piston with zero initial force. Heat is added until the volume expands to 0.150 $\text{m}^3$.

> [!question]- Part 1. Determine the final gas pressure $P_2$ in kPa.
> **Hint**
>
> $x_2 = (V_2 - V_1)/A$, $P_{\text{spring}} = k x_2 / A$, $P_2 = P_1 + P_{\text{spring}}$
>
> **Work**
>
> $x_2 = (0.150 - 0.10)/0.20 = 0.250\ \text{m}$, $P_2 = 220 + (200)(0.250)/0.20 = 470.0\ \text{kPa}$
>
> **Answer:** $P_2 = 470.0$ kPa

> [!question]- Part 2. Determine the total boundary work done by the gas in kJ.
> **Hint**
>
> Trapezoidal $P$-$V$ area: $W_{\text{total}} = \frac{1}{2}(P_1 + P_2)(V_2 - V_1)$
>
> **Work**
>
> $W_{\text{total}} = \frac{1}{2}(220 + 470.0)(0.150 - 0.10) = 17.25\ \text{kJ}$
>
> **Answer:** $W_total = 17.25$ kJ

> [!question]- Part 3. Determine the work done to compress the spring alone in kJ.
> **Hint**
>
> $W_{\text{spring}} = \frac{1}{2} k x_2^2$
>
> **Work**
>
> $W_{\text{spring}} = \frac{1}{2}(200)(0.250)^2 = 6.25\ \text{kJ}$
>
> **Answer:** $W_spring = 6.250$ kJ

### FL1P5

A piston-cylinder device initially contains 0.30 $\text{m}^3$ of nitrogen ($R = 0.297\ \text{kJ/(kg}\cdot\text{K)}$, $c_p = 1.039\ \text{kJ/(kg}\cdot\text{K)}$) at 250 kPa and 45 $^\circ\text{C}$. An internal resistance heater runs at 1.5 A and 120 V for 7 min while 6.8 kJ of heat escapes at constant pressure. Use $T(\text{K}) = t(^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the electrical work input $W_{e,\text{in}}$ in kJ.
> **Hint**
>
> $W_{e,\text{in}} = \mathbf{V} I \Delta t / 1000$ with $\Delta t$ in seconds
>
> **Work**
>
> $W_{e,\text{in}} = (120)(1.5)(7 \times 60) / 1000 = 75.60\ \text{kJ}$
>
> **Answer:** $W_e = 75.60$ kJ

> [!question]- Part 2. Determine the final temperature of the nitrogen in $^\circ\text{C}$.
> **Hint**
>
> Constant pressure: $W_{e,\text{in}} - Q_{\text{out}} = \Delta H = m c_p (t_2 - t_1)$, with $m = P_1 V_1 / (R T_1)$
>
> **Work**
>
> $m = (250)(0.30)/((0.297)(318)) = 0.794\ \text{kg}$; $t_2 = 45 + (75.60 - 6.8)/((0.794)(1.039)) = 128.39\ ^\circ\text{C}$
>
> **Answer:** $t_2 = 128.39$ degC

### FL1P6

A closed cylinder holds 2.2 kg of air ($R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.40$, $c_v = 0.7175\ \text{kJ/(kg}\cdot\text{K)}$) at 37 $^\circ\text{C}$. The air expands reversibly according to $PV^{ 1.15 } = C$ until $P_2 / P_1 = 0.30$. Use $T(\text{K}) = t(^\circ\text{C}) + 273.15$.

> [!question]- Part 1. Find the final absolute temperature $T_2$ in K.
> **Hint**
>
> $T_2 = T_1 (P_2 / P_1)^{(n-1)/n}$
>
> **Work**
>
> $T_2 = (310.15)(0.30)^{(1.15-1)/1.15} = 265.08\ \text{K}$
>
> **Answer:** $T_2 = 265.08$ K

> [!question]- Part 2. Find the polytropic nonflow boundary work $W_n$ in kJ.
> **Hint**
>
> $W_n = m R (T_2 - T_1) / (1 - n)$
>
> **Work**
>
> $W_n = (2.2)(0.287)(265.08 - 310.15) / (1 - 1.15) = 189.73\ \text{kJ}$
>
> **Answer:** $W_n = 189.73$ kJ

> [!question]- Part 3. Find the heat transferred $Q$ in kJ using $C_n = c_v (k - n)/(1 - n)$.
> **Hint**
>
> $Q = m C_n (T_2 - T_1)$ (matches $\Delta U + W_n$)
>
> **Work**
>
> $C_n = 0.7175(1.40 - 1.15)/(1 - 1.15) = -1.1958\ \text{kJ/(kg}\cdot\text{K)}$; $Q = (2.2)(-1.1958)(265.08 - 310.15) = 118.58\ \text{kJ}$
>
> **Answer:** $Q = 118.58$ kJ

### FL1P7

A 20-kg iron block ($c_{\text{iron}} = 0.45\ \text{kJ/(kg}\cdot^\circ\text{C)}$) at 95 $^\circ\text{C}$ is dropped into an insulated rigid tank containing 0.55 $\text{m}^3$ of liquid water ($c_{\text{water}} = 4.18\ \text{kJ/(kg}\cdot^\circ\text{C)}$, $v_{\text{water}} = 0.001\ \text{m}^3/\text{kg}$) at 30 $^\circ\text{C}$.

> [!question]- Part 1. Determine the final thermal equilibrium temperature $T_{\text{eq}}$ in $^\circ\text{C}$.
> **Hint**
>
> $m_w = V_w / v_w$ and $m_{\text{fe}} c_{\text{fe}} (T_{\text{fe}} - T_{\text{eq}}) = m_w c_w (T_{\text{eq}} - T_w)$
>
> **Work**
>
> $m_w = 0.55 / 0.001 = 550\ \text{kg}$; $T_{\text{eq}} = \frac{(20)(0.45)(95) + (550)(4.18)(30)}{(20)(0.45) + (550)(4.18)} = 30.25\ ^\circ\text{C}$
>
> **Answer:** $T_eq = 30.25$ degC

> [!question]- Part 2. Find the total heat transferred from the iron block to the water in kJ.
> **Hint**
>
> $Q = m_{\text{fe}} c_{\text{fe}} (T_{\text{fe}} - T_{\text{eq}})$
>
> **Work**
>
> $Q = (20)(0.45)(95 - 30.25) = 582.7\ \text{kJ}$
>
> **Answer:** $Q = 582.7$ kJ

### FL1P8

A piston-cylinder device initially contains 0.35 $\text{m}^3$ of air ($R = 0.287\ \text{kPa}\cdot\text{m}^3/\text{(kg}\cdot\text{K)}$) at 150 kPa and 17 $^\circ\text{C}$, resting on a set of stops. A pressure of 250 kPa is required to lift the piston. The air is heated until its volume reaches 0.875 $\text{m}^3$. Use $T(\text{K}) = t(^\circ\text{C}) + 273$.

> [!question]- Part 1. Determine the final temperature $T_3$ in K.
> **Hint**
>
> Combined ideal-gas law: $P_1 V_1 / T_1 = P_3 V_3 / T_3$ with $P_3 = P_{\text{lift}}$
>
> **Work**
>
> $T_3 = (290)(250)(0.875) / ((150)(0.35)) = 1,208.3\ \text{K}$
>
> **Answer:** $T_3 = 1,208.3$ K

> [!question]- Part 2. Determine the total boundary work done by the air in kJ.
> **Hint**
>
> $W_{12} = 0$ on the stops; $W_{23} = P_{\text{lift}}(V_3 - V_1)$
>
> **Work**
>
> $W_{13} = 0 + (250)(0.875 - 0.35) = 131.2\ \text{kJ}$
>
> **Answer:** $W_13 = 131.2$ kJ

> [!question]- Part 3. Find the mass of air inside the cylinder in kg.
> **Hint**
>
> $m = P_1 V_1 / (R T_1)$
>
> **Work**
>
> $m = (150)(0.35) / ((0.287)(290)) = 0.6308\ \text{kg}$
>
> **Answer:** $m = 0.6308$ kg


## Terms

> [!question]- FL1T1. Total energy ($E$) and macroscopic vs. microscopic energy
> Total energy $E$ is the sum of macroscopic energy (bulk kinetic $\text{KE}$ and potential $\text{PE}$ relative to an external frame) and microscopic internal energy ($U$, independent of external frames).

> [!question]- FL1T2. Four microscopic components of internal energy ($U$)
> Sensible energy (molecular kinetic motions), latent energy (intermolecular phase bonds), chemical energy (atomic bonds inside molecules), and nuclear energy (fission and fusion binding energy).

> [!question]- FL1T3. Mechanical energy ($e_{\text{mech}}$)
> The form of fluid energy ($P/\rho + V^2/2 + gz$) that an ideal mechanical device such as an ideal turbine can convert directly and completely into shaft work, excluding thermal energy.

> [!question]- FL1T4. Heat ($Q$) and adiabatic process
> Heat is energy transferred across a system boundary solely by virtue of a temperature difference. An adiabatic process is any process during which no heat crosses the boundary ($Q = 0$).

> [!question]- FL1T5. Sensible heat vs. latent heat
> Sensible heat changes a body's temperature without changing its phase ($Q_s = mc\Delta T$); latent heat changes a body's phase at constant temperature ($Q_L = \pm mL$).

> [!question]- FL1T6. Three physical modes of heat transfer
> Conduction (Fourier's law, adjacent particle collisions/lattice vibrations), convection (Newton's law of cooling, conduction plus bulk fluid motion), and radiation (Stefan-Boltzmann law, electromagnetic waves needing no medium).

> [!question]- FL1T7. Point function vs. path function
> Point functions (properties like $P, V, T, U, H, S$) depend only on state and have exact differentials ($dU$). Path functions (heat $Q$ and work $W$) depend on the process path and have inexact differentials ($\delta Q, \delta W$).

> [!question]- FL1T8. Quasi-equilibrium (quasi-static) process
> A sufficiently slow process in which the system remains infinitesimally close to equilibrium with uniform internal pressure at every instant, so boundary work equals $\int_1^2 P\,dV$.

> [!question]- FL1T9. Higher Heating Value (HHV) vs. Lower Heating Value (LHV)
> HHV assumes water formed in combustion products is condensed to liquid (releasing its latent heat); LHV assumes water leaves the flue gas as vapor.

> [!question]- FL1T10. Incompressible substance
> A solid or liquid modeled with constant specific volume ($v = \text{constant}$), so $P\,dv \approx 0$ and its constant-volume and constant-pressure specific heats are identical ($c_p = c_v = c$).


## Theory check

> [!question]- FL1C1. An electric resistance heater runs inside a perfectly insulated room. Is the energy entering the system heat or work if the boundary encloses (a) the air only, vs. (b) the room plus the heating wire?
> (a) Around the air only, no electrons cross the boundary and $\Delta T$ drives transfer from the hot wire, so it is heat ($Q_{\text{in}}$). (b) Around the room plus wire, electrons cross the boundary through the supply cord, so it is electrical work ($W_{e,\text{in}}$) with $Q = 0$.

> [!question]- FL1C2. Why is writing $\Delta W = W_2 - W_1$ physically invalid for a gas expanding in a cylinder?
> Work is a path function, not a state property. A system stores energy ($U, E$), never heat or work, so $W_1$ and $W_2$ have no meaning; write the path integral $W_{12} = \int_1^2 \delta W$.

> [!question]- FL1C3. Air in a cylinder rests on stops at 100 kPa, and 500 kPa is needed to lift the piston. If heat is added until pressure reaches 450 kPa, how much boundary work is done?
> Zero. Because $450\ \text{kPa} < 500\ \text{kPa}$, the piston never lifts off the stops, so volume stays constant ($dV = 0$) and $W_b = \int P\,dV = 0$.

> [!question]- FL1C4. When does the identity $Q - W_{\text{other}} = \Delta U + W_b = \Delta H$ hold, and why does it fail for a piston-on-stops process?
> It holds only when pressure stays constant throughout the entire process ($W_b = P_0\Delta V$). On stops, pressure rises at constant volume before lift-off, so $P_1 \neq P_3$ and $\Delta U + W_b \neq \Delta H$.

> [!question]- FL1C5. Why is adiabatic ($Q = 0$) not the same as isentropic ($\Delta S = 0$)? Give a standard counterexample.
> Isentropic requires a process to be both adiabatic and internally reversible. Throttling across a valve or stirring a fluid in an insulated tank has $Q = 0$ yet $\Delta S > 0$ because of irreversibilities.

> [!question]- FL1C6. Saturated steam expands isothermally in a piston-cylinder into the superheated region. Why is $Q = W_n$ wrong even though $\Delta T = 0$?
> $Q = W_n$ requires $\Delta U = 0$, which holds at constant $T$ only for an ideal gas ($u = u(T)$). For steam undergoing phase change or superheating at constant $T$, $\Delta u \neq 0$, so $W_n = Q - m(u_2 - u_1)$.

> [!question]- FL1C7. Why does unrestrained expansion of water or gas into an evacuated rigid tank produce zero boundary work even though the fluid volume increases?
> The external pressure resisting the expanding fluid across the vacuum is zero (and the rigid outer tank walls do not move), so $W_b = 0$ despite $V_2 > V_1$.

> [!question]- FL1C8. A 150-W electric fan runs continuously inside a sealed, perfectly insulated room. Does the room air cool down or heat up, and why?
> It heats up. Taking the sealed room as the closed system, $Q = 0$ and $W_b = 0$, while the motor adds $150\ \text{J/s}$ of electrical work ($W_{e,\text{in}}$) across the boundary, so $\Delta U = W_{e,\text{in}} > 0$.
