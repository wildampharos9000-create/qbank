---
type: drill-set
generated: drill_to_md
drill: thermo1-exergy-availability-irreversibility
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Exergy, Availability, Irreversibility, and Second-Law Efficiency"
companion: "[[Exergy, Availability, Irreversibility, and Second-Law Efficiency - Reviewer]]"
tags:
  - drill
---
# Exergy, Availability, Irreversibility, and Second-Law Efficiency - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Exergy, Availability, Irreversibility, and Second-Law Efficiency - Reviewer]].

## Formulas from memory

> [!question]- EX1F1. Specific exergy of kinetic energy ($x_{\text{ke}}$) and potential energy ($x_{\text{pe}}$)
> $$x_{\text{ke}} = \frac{V^2}{2}, \qquad x_{\text{pe}} = gz$$ Both are $100\%$ convertible to shaft work. In SI, divide $V^2/2$ (in $\text{m}^2/\text{s}^2$) by $1000$ to obtain $\text{kJ/kg}$.

> [!question]- EX1F2. Available energy (exergy of heat transfer $X_{\text{heat}}$) and unavailable energy ($Q_{\text{unavail}}$) for heat $Q$ at constant temperature $T$
> $$X_{\text{heat}} = Q_{\text{avail}} = \left(1 - \frac{T_0}{T}\right)Q, \qquad Q_{\text{unavail}} = \frac{T_0}{T}Q = T_0 \Delta S$$ with $T$ and $T_0$ in absolute units ($\text{K}$ or ${}^\circ\text{R}$).

> [!question]- EX1F3. Surroundings work ($W_{\text{surr}}$) and useful work ($W_u$) for a moving-boundary closed system
> $$W_{\text{surr}} = P_0(V_2 - V_1), \qquad W_u = W - W_{\text{surr}} = W - P_0(V_2 - V_1)$$ For rigid tanks, cyclic devices, and steady-flow devices, $W_{\text{surr}} = 0$ and $W_u = W$.

> [!question]- EX1F4. Irreversibility ($I = X_{\text{destroyed}}$) in terms of reversible work, useful work, and the Gouy-Stodola theorem
> $$I = X_{\text{destroyed}} = W_{\text{rev,out}} - W_{u,\text{out}} = W_{u,\text{in}} - W_{\text{rev,in}} = T_0 S_{\text{gen}} \ge 0$$ In rate form: $\dot{I} = \dot{X}_{\text{destroyed}} = T_0 \dot{S}_{\text{gen}}$.

> [!question]- EX1F5. Universal definition of Second-Law efficiency ($\eta_{II}$)
> $$\eta_{II} = \frac{\text{Exergy recovered}}{\text{Exergy expended}} = 1 - \frac{X_{\text{destroyed}}}{X_{\text{expended}}}$$ with $0 \le \eta_{II} \le 1$ ($0\%$ to $100\%$).

> [!question]- EX1F6. Second-Law efficiency ($\eta_{II}$) of a heat engine, refrigerator/heat pump, and electric resistance heater
> $$\eta_{II,\text{HE}} = \frac{\eta_{\text{th}}}{\eta_{\text{th,rev}}}, \qquad \eta_{II,R/\text{HP}} = \frac{\text{COP}}{\text{COP}_{\text{rev}}}, \qquad \eta_{II,\text{heater}} = \frac{1}{\text{COP}_{\text{HP,rev}}} = 1 - \frac{T_0}{T_H}$$

> [!question]- EX1F7. Second-Law efficiency ($\eta_{II}$) of an adiabatic turbine, adiabatic compressor/pump, and adiabatic heat exchanger
> $$\eta_{II,\text{turb}} = \frac{w_{\text{out}}}{\psi_1 - \psi_2}, \qquad \eta_{II,\text{comp}} = \frac{\psi_2 - \psi_1}{w_{\text{in}}}, \qquad \eta_{II,\text{HX}} = \frac{\dot{m}_c(\psi_4 - \psi_3)}{\dot{m}_h(\psi_1 - \psi_2)}$$ (neglecting $\Delta\text{ke}$ and $\Delta\text{pe}$, with $T_{\text{cold}} \ge T_0$ for the heat exchanger).

> [!question]- EX1F8. Specific nonflow (closed-system) exergy ($\phi$) and its change between states 1 and 2 ($\Delta\phi$)
> $$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \frac{V^2}{2} + gz \ge 0$$ $$\Delta\phi = (u_2 - u_1) + P_0(v_2 - v_1) - T_0(s_2 - s_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)$$

> [!question]- EX1F9. Specific flow (stream) exergy ($\psi$), its change ($\Delta\psi$), and its relation to nonflow exergy ($\phi$)
> $$\psi = \phi + (P - P_0)v = (h - h_0) - T_0(s - s_0) + \frac{V^2}{2} + gz$$ $$\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)$$

> [!question]- EX1F10. Closed-form nonflow exergy ($\phi$) for an incompressible solid/liquid and for an isothermal ideal gas at $T = T_0$
> Incompressible solid or liquid: $$\phi = c\left(T - T_0 - T_0\ln\frac{T}{T_0}\right)$$ Isothermal ideal gas at $T = T_0$: $$\phi = R T_0\left(\ln\frac{P}{P_0} + \frac{P_0}{P} - 1\right)$$

> [!question]- EX1F11. General closed-system exergy balance (finite process form)
> $$\sum\left(1 - \frac{T_0}{T_k}\right)Q_k - \left[W - P_0(V_2 - V_1)\right] - X_{\text{destroyed}} = X_2 - X_1$$ With an extended boundary at $T_0$, heat loss to the environment has $X_{\text{heat,env}} = 0$.

> [!question]- EX1F12. Steady-flow control-volume exergy balance and unsteady-flow rigid-tank charging balance
> Steady flow: $$\sum\left(1 - \frac{T_0}{T_k}\right)\dot{Q}_k - \dot{W} + \sum_{\text{in}}\dot{m}\psi - \sum_{\text{out}}\dot{m}\psi - \dot{X}_{\text{destroyed}} = 0$$ Unsteady rigid-tank charging/discharging: $$\sum\left(1 - \frac{T_0}{T_k}\right)Q_k - W + \sum_{\text{in}}m_i\psi_i - \sum_{\text{out}}m_e\psi_e - X_{\text{destroyed}} = (m_2\phi_2 - m_1\phi_1)_{\text{CV}}$$


## Problems with fresh numbers

### EX1P1

A wind turbine with a 22-m-diameter rotor operates where wind blows steadily at 12 m/s. Ambient air density is $\rho = 1.18$ $\text{kg/m}^3$ at the dead state $(T_0, P_0)$, and the turbine-generator conversion efficiency is 25\%.

> [!question]- Part 1. Find the specific kinetic exergy of the wind $x_{\text{ke}}$ (in kJ/kg) and the maximum available wind power $\dot{W}_{\text{max}}$ (in kW).
> **Hint**
>
> $x_{\text{ke}} = V^2 / (2 \times 1000)$, $A = \pi D^2 / 4$, $\dot{m} = \rho A V$, and $\dot{W}_{\text{max}} = \dot{m} x_{\text{ke}}$.
>
> **Work**
>
> $x_{\text{ke}} = 12^2 / 2000 = 0.0720\text{ kJ/kg}$; $A = \pi(22)^2/4 = 380.13\text{ m}^2$; $\dot{m} = (1.18)(380.13)(12) = 5,382.7\text{ kg/s}$; $\dot{W}_{\text{max}} = (5,382.7)(0.0720) = 387.6\text{ kW}$.
>
> **Answer:** $x_ke = 0.07200$ kJ/kg; $Wdot_max = 387.6$ kW

> [!question]- Part 2. Find the actual electric power output $\dot{W}_{\text{actual}}$ (in kW).
> **Hint**
>
> $\dot{W}_{\text{actual}} = \eta \dot{W}_{\text{max}}$.
>
> **Work**
>
> $\dot{W}_{\text{actual}} = (25/100)(387.6) = 96.9\text{ kW}$.
>
> **Answer:** $Wdot_actual = 96.89$ kW

### EX1P2

A large industrial furnace transfers heat at a constant temperature of 2100 ${}^\circ\text{R}$ at a steady rate of 2750 Btu/s. The ambient environment is at 68 ${}^\circ\text{F}$ (use $T({}^\circ\text{R}) = T({}^\circ\text{F}) + 460$).

> [!question]- Part 1. Find the rate of exergy flow (available energy rate $\dot{X}_{\text{heat}}$) in Btu/s.
> **Hint**
>
> $\dot{X}_{\text{heat}} = (1 - T_0/T_H)\dot{Q}$ with absolute temperatures in ${}^\circ\text{R}$.
>
> **Work**
>
> $T_0 = 68 + 460 = 528\ {}^\circ\text{R}$; $\dot{X}_{\text{heat}} = (1 - 528/2100)(2750) = 2,058.6\text{ Btu/s}$.
>
> **Answer:** $Xdot_heat = 2,058.6$ Btu/s

> [!question]- Part 2. Find the unavailable energy rate $\dot{Q}_{\text{unavail}}$ in Btu/s.
> **Hint**
>
> $\dot{Q}_{\text{unavail}} = (T_0/T_H)\dot{Q} = \dot{Q} - \dot{X}_{\text{heat}}$.
>
> **Work**
>
> $\dot{Q}_{\text{unavail}} = 2750 - 2,058.6 = 691.4\text{ Btu/s}$.
>
> **Answer:** $Qdot_unavail = 691.4$ Btu/s

### EX1P3

A steady-state heat engine receives heat at $\dot{Q}_{\text{in}} = 800$ kW from a source at 1000 K and rejects waste heat to a sink at 310 K. Its measured net power output is 353.3 kW.

> [!question]- Part 1. Find the reversible power output $\dot{W}_{\text{rev,out}}$ and the rate of irreversibility $\dot{I}$ (both in kW).
> **Hint**
>
> $\dot{W}_{\text{rev,out}} = (1 - T_0/T_H)\dot{Q}_{\text{in}}$ and $\dot{I} = \dot{W}_{\text{rev,out}} - \dot{W}_{\text{out}}$.
>
> **Work**
>
> $\dot{W}_{\text{rev,out}} = (1 - 310/1000)(800) = 552.0\text{ kW}$; $\dot{I} = 552.0 - 353.3 = 198.7\text{ kW}$.
>
> **Answer:** $Wdot_rev = 552.0$ kW; $Idot = 198.7$ kW

> [!question]- Part 2. Find the First-Law thermal efficiency $\eta_{\text{th}}$ and Second-Law efficiency $\eta_{II}$ (both in \%).
> **Hint**
>
> $\eta_{\text{th}} = \dot{W}_{\text{out}}/\dot{Q}_{\text{in}}$ and $\eta_{II} = \dot{W}_{\text{out}}/\dot{W}_{\text{rev,out}}$.
>
> **Work**
>
> $\eta_{\text{th}} = (353.3/800)\times 100 = 44.2\%$; $\eta_{II} = (353.3/552.0)\times 100 = 64.0\%$.
>
> **Answer:** $eta_th = 44.16$ %; $eta_II = 64.00$ %

### EX1P4

An indoor space is maintained at 21 ${}^\circ\text{C}$ when the outdoor air is at 8 ${}^\circ\text{C}$ (use $T(\text{K}) = T({}^\circ\text{C}) + 273$). Compare an electric resistance heater ($\text{COP} = 1.0$) with a heat pump having $\text{COP}_{\text{HP}} = 4.2$.

> [!question]- Part 1. Find the reversible heat pump coefficient of performance $\text{COP}_{\text{HP,rev}}$.
> **Hint**
>
> $\text{COP}_{\text{HP,rev}} = 1 / (1 - T_0/T_H)$ with $T_0, T_H$ in K.
>
> **Work**
>
> $T_H = 294\text{ K}$, $T_0 = 281\text{ K}$; $\text{COP}_{\text{HP,rev}} = 1/(1 - 281/294) = 22.62$.
>
> **Answer:** $COP_HP,rev = 22.62$

> [!question]- Part 2. Find the Second-Law efficiency of the electric heater $\eta_{II,\text{heater}}$ and of the heat pump $\eta_{II,\text{HP}}$ (both in \%).
> **Hint**
>
> $\eta_{II} = \text{COP} / \text{COP}_{\text{HP,rev}}$.
>
> **Work**
>
> $\eta_{II,\text{heater}} = (1.0/22.62)\times 100 = 4.42\%$; $\eta_{II,\text{HP}} = (4.2/22.62)\times 100 = 18.6\%$.
>
> **Answer:** $eta_II,heater = 4.422$ %; $eta_II,HP = 18.57$ %

### EX1P5

A 175-$\text{m}^3$ rigid tank holds compressed air ($R = 0.287$ kJ/(kg$\cdot$K)) at 1.5 MPa and 298 K. The surrounding environment is at $P_0 = 95$ kPa and $T_0 = 298$ K.

> [!question]- Part 1. Find the air mass $m_1$ (in kg) and the specific nonflow exergy $\phi_1$ (in kJ/kg).
> **Hint**
>
> $m_1 = P_1 V / (R T_0)$ and for an isothermal ideal gas at $T = T_0$, $\phi_1 = R T_0 [\ln(P_1/P_0) + P_0/P_1 - 1]$.
>
> **Work**
>
> $m_1 = (1,500)(175)/[(0.287)(298)] = 3,069.2\text{ kg}$; $\phi_1 = (0.287)(298)[\ln(1,500/95) + 95/1,500 - 1] = 155.89\text{ kJ/kg}$.
>
> **Answer:** $m_1 = 3,069.2$ kg; $phi_1 = 155.89$ kJ/kg

> [!question]- Part 2. Find the total maximum useful work obtainable $X_1$ (in MJ), which also equals the minimum reversible work to charge the tank from the dead state.
> **Hint**
>
> $X_1 = m_1 \phi_1 / 1000$.
>
> **Work**
>
> $X_1 = (3,069.2)(155.89)/1000 = 478.5\text{ MJ}$.
>
> **Answer:** $X_1 = 478.5$ MJ

### EX1P6

Steady heat transfers at $\dot{Q} = 700$ W through a brick wall separating a heated room at 26 ${}^\circ\text{C}$ from outdoor air at 4 ${}^\circ\text{C}$. The inner and outer wall surface temperatures are 22 ${}^\circ\text{C}$ and 9 ${}^\circ\text{C}$ (use $T(\text{K}) = T({}^\circ\text{C}) + 273$).

> [!question]- Part 1. Find the rate of exergy destruction within the wall itself $\dot{X}_{\text{destroyed,wall}}$ (in W).
> **Hint**
>
> $\dot{X}_{\text{destroyed,wall}} = \dot{Q}(1 - T_0/T_{\text{in}}) - \dot{Q}(1 - T_0/T_{\text{out}})$.
>
> **Work**
>
> $\dot{X}_{\text{destroyed,wall}} = 700(1 - 277/295) - 700(1 - 277/282) = 30.3\text{ W}$.
>
> **Answer:** $Xdot_dest,wall = 30.30$ W

> [!question]- Part 2. Find the total rate of exergy destruction $\dot{X}_{\text{destroyed,total}}$ for the extended system from room air to outdoor air (in W).
> **Hint**
>
> At the outer boundary $T_0$, $X_{\text{heat,out}} = 0$, so $\dot{X}_{\text{destroyed,total}} = \dot{Q}(1 - T_0/T_{\text{room}})$.
>
> **Work**
>
> $\dot{X}_{\text{destroyed,total}} = 700(1 - 277/299) = 51.5\text{ W}$.
>
> **Answer:** $Xdot_dest,total = 51.51$ W

### EX1P7

An insulated rigid tank contains 4.0 lbm of air ($c_v = 0.172$ Btu/(lbm$\cdot{}^\circ\text{R}$)) initially at 65 ${}^\circ\text{F}$, equal to the surrounding temperature $T_0 = 65$ ${}^\circ\text{F}$. A paddle wheel stirs the air until its temperature rises to 175 ${}^\circ\text{F}$ (use $T({}^\circ\text{R}) = T({}^\circ\text{F}) + 460$).

> [!question]- Part 1. Find the exergy destroyed $X_{\text{destroyed}}$ (in Btu).
> **Hint**
>
> Adiabatic rigid tank: $S_{\text{gen}} = \Delta S_{\text{air}} = m c_v \ln(T_2/T_1)$ and $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.
>
> **Work**
>
> $T_1 = T_0 = 525\ {}^\circ\text{R}$, $T_2 = 635\ {}^\circ\text{R}$; $S_{\text{gen}} = (4.0)(0.172)\ln(635/525) = 0.1309\text{ Btu}/{}^\circ\text{R}$; $X_{\text{destroyed}} = (525)(0.1309) = 68.71\text{ Btu}$.
>
> **Answer:** $X_dest = 68.71$ Btu

> [!question]- Part 2. Find the minimum reversible work input $W_{\text{rev,in}}$ (in Btu) and the Second-Law efficiency $\eta_{II}$ (in \%).
> **Hint**
>
> $W_{\text{pw,in}} = \Delta U = m c_v (T_2 - T_1)$, $W_{\text{rev,in}} = W_{\text{pw,in}} - X_{\text{destroyed}}$, and $\eta_{II} = W_{\text{rev,in}} / W_{\text{pw,in}}$.
>
> **Work**
>
> $W_{\text{pw,in}} = (4.0)(0.172)(175 - 65) = 75.68\text{ Btu}$; $W_{\text{rev,in}} = 75.68 - 68.71 = 6.97\text{ Btu}$; $\eta_{II} = (6.97/75.68)\times 100 = 9.21\%$.
>
> **Answer:** $W_rev,in = 6.970$ Btu; $eta_II = 9.210$ %

### EX1P8

Steam enters a steady-flow turbine at $\dot{m} = 11$ kg/s with $h_1 = 3,500.0$ kJ/kg, $s_1 = 6.90$ kJ/(kg$\cdot$K) and exits with $h_2 = 2,950.0$ kJ/kg, $s_2 = 7.16$ kJ/(kg$\cdot$K). The turbine loses heat at $\dot{Q}_{\text{out}} = 150$ kW to ambient air at $T_0 = 293$ K. Neglect kinetic and potential energy changes.

> [!question]- Part 1. Find the specific flow exergy change $\Delta\psi = \psi_2 - \psi_1$ (in kJ/kg; include the sign).
> **Hint**
>
> $\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1)$.
>
> **Work**
>
> $\Delta\psi = (2,950.0 - 3,500.0) - (293)(7.16 - 6.90) = -626.18\text{ kJ/kg}$.
>
> **Answer:** $Delta_psi = -626.18$ kJ/kg

> [!question]- Part 2. Find the actual power output $\dot{W}_{\text{out}}$ and the reversible power output $\dot{W}_{\text{rev,out}}$ (both in kW).
> **Hint**
>
> $\dot{W}_{\text{out}} = \dot{m}(h_1 - h_2) - \dot{Q}_{\text{out}}$ and $\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2) = -\dot{m}\Delta\psi$.
>
> **Work**
>
> $\dot{W}_{\text{out}} = (11)(3,500.0 - 2,950.0) - 150 = 5,900.0\text{ kW}$; $\dot{W}_{\text{rev,out}} = (11)(-(-626.18)) = 6,888.0\text{ kW}$.
>
> **Answer:** $Wdot_out = 5,900.0$ kW; $Wdot_rev = 6,888.0$ kW

> [!question]- Part 3. Find the rate of exergy destruction $\dot{X}_{\text{destroyed}}$ (in kW) and the Second-Law efficiency $\eta_{II}$ (in \%).
> **Hint**
>
> $\dot{X}_{\text{destroyed}} = \dot{W}_{\text{rev,out}} - \dot{W}_{\text{out}}$ and $\eta_{II} = \dot{W}_{\text{out}} / \dot{W}_{\text{rev,out}}$.
>
> **Work**
>
> $\dot{X}_{\text{destroyed}} = 6,888.0 - 5,900.0 = 988.0\text{ kW}$; $\eta_{II} = (5,900.0/6,888.0)\times 100 = 85.7\%$.
>
> **Answer:** $Xdot_dest = 988.0$ kW; $eta_II = 85.66$ %


## Terms

> [!question]- EX1T1. Exergy (availability)
> The maximum useful shaft work obtainable as a system or energy stream comes into complete equilibrium with its ambient environment. It is a combination property of both the system state and $(T_0, P_0)$.

> [!question]- EX1T2. Dead state
> The state where a system is in thermal, mechanical, and chemical equilibrium with its environment ($T = T_0$, $P = P_0$, $V = 0$, $z = 0$), where exergy is identically zero. Standard default: $25{}^\circ\text{C}$ ($298.15\ \text{K}$) and $101.325\ \text{kPa}$ ($14.7\ \text{psia}$).

> [!question]- EX1T3. Environment vs. immediate surroundings
> The environment is the large, undisturbed region outside the system whose intensive properties $(T_0, P_0)$ stay constant; the immediate surroundings are the local region affected by the process (such as the warm air boundary layer outside a hot pipe).

> [!question]- EX1T4. Available energy vs. unavailable energy (Sta. Maria convention)
> Available energy is the fraction $(1 - T_0/T_H)Q$ of heat at $T_H$ convertible to work by a reversible engine; unavailable energy is the remainder $(T_0/T_H)Q = T_0\Delta S$ that must be rejected to $T_0$.

> [!question]- EX1T5. Surroundings work ($W_{\text{surr}}$) and useful work ($W_u$)
> Surroundings work $W_{\text{surr}} = P_0(V_2 - V_1)$ is boundary work spent displacing the atmosphere; useful work $W_u = W - W_{\text{surr}}$ is the portion actually delivered to or supplied by an external load.

> [!question]- EX1T6. Reversible work ($W_{\text{rev}}$)
> The maximum useful work output (or minimum useful work input) as a system moves between two specified states 1 and 2 while exchanging heat only with the environment at $T_0$. When state 2 is the dead state, $W_{\text{rev}} = X_1$.

> [!question]- EX1T7. Irreversibility ($I$) or exergy destroyed ($X_{\text{destroyed}}$)
> The wasted work potential caused by internal or external irreversibilities, equal to the gap between reversible work and actual useful work ($I = T_0 S_{\text{gen}} \ge 0$).

> [!question]- EX1T8. Second-Law efficiency ($\eta_{II}$)
> Also called exergy efficiency or effectiveness: the ratio of exergy recovered to exergy expended ($0 \le \eta_{II} \le 1$), measuring how close an actual device comes to reversible operation under the same boundary conditions.

> [!question]- EX1T9. Nonflow exergy ($\phi$) vs. flow (stream) exergy ($\psi$)
> Nonflow exergy $\phi$ is the work potential per unit mass of a closed fixed mass ($\phi \ge 0$); flow exergy $\psi = \phi + (P - P_0)v$ adds net useful flow work for a stream crossing a control-volume boundary and can be negative when $P < P_0$.

> [!question]- EX1T10. Decrease of Exergy Principle and Gouy-Stodola theorem
> The Decrease of Exergy Principle states that the exergy of an isolated system always decreases or stays constant ($\Delta X_{\text{isolated}} \le 0$); the Gouy-Stodola theorem quantifies the loss directly as $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.


## Theory check

> [!question]- EX1C1. Why is exergy called a combination property rather than a property of the system alone?
> Exergy depends on both the system's state $(u, v, s, V, z)$ and the specified environment dead state $(T_0, P_0)$. Changing the ambient temperature $T_0$ changes the exergy of the exact same steam tank, even though the tank itself did not change.

> [!question]- EX1C2. Why is nonflow exergy $\phi$ always non-negative, while flow exergy $\psi$ can be negative?
> Any closed mass departing from $(T_0, P_0)$ (even colder than $T_0$ or under vacuum) can drive a reversible engine or atmospheric piston to yield positive work, so $\phi \ge 0$. Flow exergy adds net flow work $(P - P_0)v$, which is negative when $P < P_0$ and can make $\psi < 0$.

> [!question]- EX1C3. For an adiabatic steam turbine, is Second-Law efficiency $\eta_{II}$ greater than, equal to, or less than its isentropic efficiency $\eta_T$, and why?
> Greater than $\eta_T$. Isentropic efficiency benchmarks against isentropic exit state $2s$, whereas $\eta_{II}$ benchmarks against reversible work between actual states $1$ and $2a$; because friction reheats the exhaust ($h_{2a} > h_{2s}$), part of the unextracted energy remains as usable exit exergy.

> [!question]- EX1C4. When heat is removed from a freezer kept below ambient temperature ($T < T_0$), in which direction does exergy transfer by heat flow?
> Opposite to the heat flow (into the freezer). Because $1 - T_0/T < 0$ when $T < T_0$, removing heat moves the cold space farther from the dead state and increases its work potential.

> [!question]- EX1C5. Why does an electric resistance space heater with $100\%$ First-Law efficiency have a very low Second-Law efficiency?
> It converts pure work potential (electricity) directly into low-temperature room heat whose Carnot work potential is only $(1 - T_0/T_H)$, destroying over $90\%$ of the supplied exergy.

> [!question]- EX1C6. Does a reversible heat engine rejecting waste heat $Q_L$ to the environment have positive irreversibility $I$?
> No, $I = 0$. Waste heat $Q_L = (T_0/T_H)Q_H$ is unavailable energy required by the Second Law even in reversible operation; irreversibility is only the extra work lost below $W_{\text{rev}}$ ($I = T_0 S_{\text{gen}}$).

> [!question]- EX1C7. What is the advantage of choosing an extended system boundary located in the undisturbed ambient air at $T_0$?
> At $T_b = T_0$, the Carnot factor $(1 - T_0/T_b) = 0$, so heat loss to the environment carries zero exergy out of the boundary and the exergy balance directly yields total exergy destruction (internal plus external boundary-layer irreversibility).

> [!question]- EX1C8. How does an adiabatic throttling valve affect enthalpy $h$ versus flow exergy $\psi$?
> Enthalpy is conserved ($h_2 = h_1$), but entropy rises ($s_2 > s_1$), so flow exergy drops by $\psi_1 - \psi_2 = T_0(s_2 - s_1) = x_{\text{destroyed}} > 0$. Every kilojoule destroyed by throttling is permanently lost shaft-work potential.
