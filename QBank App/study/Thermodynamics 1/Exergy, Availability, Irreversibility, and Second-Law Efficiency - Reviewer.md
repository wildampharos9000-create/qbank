---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Second law, entropy & availability"
drill: thermo1-exergy-availability-irreversibility
board-subject: PIPE
tags:
  - thermodynamics-1
  - exergy
  - second-law-efficiency
  - reviewer
---

# Exergy, Availability, Irreversibility, and Second-Law Efficiency - Reviewer

> [!abstract] What this lesson asks for
> - Compute available and unavailable energy of heat and work potential of kinetic and potential energy.
> - Split boundary work into surroundings work and useful work for moving-boundary systems.
> - Find reversible work, irreversibility (exergy destroyed), and entropy generation via the Gouy-Stodola theorem.
> - Compute Second-Law efficiency ($\eta_{II}$) for heat engines, refrigerators, heat pumps, heaters, and steady-flow devices.
> - Evaluate nonflow exergy ($\phi$) and flow exergy ($\psi$), including incompressible and ideal-gas shortcuts.
> - Apply closed-system, steady-flow, and unsteady-flow exergy balances to turbines, compressors, valves, heat exchangers, and tanks.

Full treatment, derivations, and complete worked steps: [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]].

## 1. Terms

- **Exergy (availability):** Maximum useful shaft work obtainable as a system equilibrates with its environment; a combination property of system state and $(T_0, P_0)$.
- **Dead state:** Thermal, mechanical, and chemical equilibrium with the environment ($T = T_0$, $P = P_0$, $V = 0$, $z = 0$), where exergy is zero.
- **Environment vs. immediate surroundings:** The environment stays at fixed $(T_0, P_0)$; immediate surroundings are the local region affected by the process.
- **Available and unavailable energy (Sta. Maria):** Available energy is $(1 - T_0/T_H)Q$ of heat at $T_H$; unavailable energy is $(T_0/T_H)Q$ rejected to $T_0$.
- **Surroundings work ($W_{\text{surr}}$) and useful work ($W_u$):** $W_{\text{surr}} = P_0(V_2 - V_1)$ displaces the atmosphere; $W_u = W - W_{\text{surr}}$ reaches the load.
- **Reversible work ($W_{\text{rev}}$) and irreversibility ($I$):** $W_{\text{rev}}$ is the maximum useful output (or minimum input) between states 1 and 2 with heat exchange only at $T_0$; $I = X_{\text{destroyed}}$ is the gap between $W_{\text{rev}}$ and $W_u$.
- **Second-Law efficiency ($\eta_{II}$):** Exergy recovered divided by exergy expended ($0 \le \eta_{II} \le 1$).
- **Nonflow ($\phi$) vs. flow ($\psi$) exergy:** $\phi$ is closed-mass work potential ($\phi \ge 0$); $\psi = \phi + (P - P_0)v$ adds net flow work and can be negative when $P < P_0$.
- **Decrease of Exergy Principle and Gouy-Stodola theorem:** For an isolated system, $\Delta X_{\text{isolated}} = -T_0 S_{\text{gen}} \le 0$, and $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.

>
> [!tip] Quick fact Default dead state: $T_0 = 25{}^\circ\text{C} = 298.15\ \text{K}$ ($77{}^\circ\text{F} = 537{}^\circ\text{R}$), $P_0 = 101.325\ \text{kPa}$ ($14.7\ \text{psia}$).

![[exergy-01-dead-state-work-potential.webp|420]]
*Carnot fraction $(1 - T_0/T)$ at $T_0 = 298.15\ \text{K}$ and $T$-$S$ available vs. unavailable heat. Çengel Fig. 8-6; Sta. Maria p. 82.*

## 2. Formulas

Symbols: $T, T_0$ ($\text{K}$ or ${}^\circ\text{R}$); $P, P_0$ ($\text{kPa}$ or $\text{psia}$); $V$ ($\text{m/s}$ or $\text{m}^3$); $v$ ($\text{m}^3/\text{kg}$); $u, h$ ($\text{kJ/kg}$); $s$ ($\text{kJ}/(\text{kg}\cdot\text{K})$); $Q, W, X, I$ ($\text{kJ}$ or $\text{Btu}$).

### Work potential, useful work, and irreversibility

$$x_{\text{ke}} = \frac{V^2}{2}, \qquad x_{\text{pe}} = gz, \qquad X_{\text{heat}} = \left(1 - \frac{T_0}{T}\right)Q, \qquad Q_{\text{unavail}} = \frac{T_0}{T}Q$$

$$W_{\text{surr}} = P_0(V_2 - V_1), \qquad W_u = W - P_0(V_2 - V_1)$$

$$I = X_{\text{destroyed}} = W_{\text{rev,out}} - W_{u,\text{out}} = W_{u,\text{in}} - W_{\text{rev,in}} = T_0 S_{\text{gen}} \ge 0$$

For rigid tanks, cycles, and steady-flow devices, $W_{\text{surr}} = 0$ and $W_u = W$.

![[exergy-02-surroundings-work-irreversibility.webp|420]]
*Boundary work split ($W_b = W_{\text{surr}} + W_u$) and relation among $W_{\text{rev}}$, $W_u$, and $I$. Çengel Figs. 8-8, 8-9.*

### Second-Law efficiency ($\eta_{II}$)

$$\eta_{II} = \frac{\text{Exergy recovered}}{\text{Exergy expended}} = 1 - \frac{X_{\text{destroyed}}}{X_{\text{expended}}}$$

| Device | $\eta_{II}$ | Reversible benchmark |
| :---- | :---- | :---- |
| Heat engine | $\eta_{\text{th}}/\eta_{\text{th,rev}} = \dot{W}_{\text{net,out}}/\dot{W}_{\text{rev,out}}$ | $\eta_{\text{th,rev}} = 1 - T_L/T_H$ |
| Refrigerator / Heat pump | $\text{COP}/\text{COP}_{\text{rev}} = \dot{W}_{\text{rev,in}}/\dot{W}_{\text{net,in}}$ | $\text{COP}_{R,\text{rev}} = \frac{T_L}{T_H - T_L}$, $\text{COP}_{\text{HP,rev}} = \frac{T_H}{T_H - T_L}$ |
| Electric heater | $1/\text{COP}_{\text{HP,rev}} = 1 - T_0/T_H$ | $\text{COP}_{\text{heater}} = 1$ |
| Adiabatic turbine | $w_{\text{out}}/(\psi_1 - \psi_2)$ | $w_{\text{rev,out}} = \psi_1 - \psi_2$ |
| Adiabatic compressor / pump | $(\psi_2 - \psi_1)/w_{\text{in}}$ | $w_{\text{rev,in}} = \psi_2 - \psi_1$ |
| Adiabatic HX ($T_c \ge T_0$) | $\dot{m}_c(\psi_4 - \psi_3)/\left[\dot{m}_h(\psi_1 - \psi_2)\right]$ | $\dot{X}_{\text{destroyed}} = T_0\dot{S}_{\text{gen}}$ |

![[exergy-03-second-law-efficiency-comparison.webp|420]]
*$\eta_{II}$ of two $30\%$ heat engines and of an electric heater vs. a heat pump ($\text{COP} = 3$). Çengel Figs. 8-14, 8-15, Ex. 8-6.*

### Nonflow ($\phi$) and flow ($\psi$) exergy

$$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \frac{V^2}{2} + gz \ge 0$$

$$\psi = \phi + (P - P_0)v = (h - h_0) - T_0(s - s_0) + \frac{V^2}{2} + gz$$

Between states 1 and 2, dead-state terms cancel: $\Delta\phi = \Delta u + P_0\Delta v - T_0\Delta s + \Delta\text{ke} + \Delta\text{pe}$ and $\Delta\psi = \Delta h - T_0\Delta s + \Delta\text{ke} + \Delta\text{pe}$.

- Incompressible solid/liquid: $\phi = c\left(T - T_0 - T_0\ln\frac{T}{T_0}\right)$
- Isothermal ideal gas ($T = T_0$): $\phi = RT_0\left(\ln\frac{P}{P_0} + \frac{P_0}{P} - 1\right)$, $\psi = RT_0\ln\frac{P}{P_0}$

![[exergy-04-nonflow-vs-flow-exergy.webp|420]]
*$\psi = \phi + (P - P_0)v$ and isothermal ideal-gas exergy vs. $P/P_0$ ($\phi \ge 0$, $\psi < 0$ below $P_0$). Çengel §8-4, Ex. 8-7.*

### Closed-system and control-volume exergy balances

$$\sum\left(1 - \frac{T_0}{T_k}\right)Q_k - \left[W - P_0(V_2 - V_1)\right] - X_{\text{destroyed}} = X_2 - X_1$$

$$\sum\left(1 - \frac{T_0}{T_k}\right)\dot{Q}_k - \left(\dot{W} - P_0\frac{d\mathcal{V}_{\text{CV}}}{dt}\right) + \sum_{\text{in}}\dot{m}\psi - \sum_{\text{out}}\dot{m}\psi - \dot{X}_{\text{destroyed}} = \frac{dX_{\text{CV}}}{dt}$$

With an extended boundary at $T_0$, ambient heat loss carries zero exergy ($X_{\text{heat,env}} = 0$). For reversible rigid-tank charging from ambient air ($\psi_i = \phi_1 = 0$), $W_{\text{rev,in}} = m_2\phi_2$. For adiabatic throttling ($h_2 = h_1$), $x_{\text{destroyed}} = T_0(s_2 - s_1) = \psi_1 - \psi_2$.

![[exergy-05-exergy-transfer-and-gouy-stodola.webp|420]]
*Exergy transfer by heat, work, and mass, Gouy-Stodola destruction $T_0 S_{\text{gen}}$, and extended boundary at $T_0$. Çengel §§8-5 to 8-7.*

## 3. Worked answers

**1. Furnace heat (Çengel Ex. 8-2).** Given: $\dot{Q} = 3000\ \text{Btu/s}$, $T_H = 2000{}^\circ\text{R}$, $T_0 = 537{}^\circ\text{R}$.

- $\eta_{\text{th,rev}} = 1 - 537/2000 = 0.7315$
- $\dot{X}_{\text{heat}} = (0.7315)(3000\ \text{Btu/s}) = \boxed{2194.5\ \text{Btu/s}}$ [^1]
- $\dot{Q}_{\text{unavail}} = 3000 - 2194.5 = \boxed{805.5\ \text{Btu/s}}$

**2. Heat engine (Çengel Ex. 8-3).** Given: $T_H = 1200\ \text{K}$, $T_0 = 300\ \text{K}$, $\dot{Q}_{\text{in}} = 500\ \text{kW}$, $\dot{W}_{u,\text{out}} = 180\ \text{kW}$.

- $\dot{W}_{\text{rev,out}} = (1 - 300/1200)(500\ \text{kW}) = \boxed{375.0\ \text{kW}}$
- $\dot{I} = 375.0 - 180.0 = \boxed{195.0\ \text{kW}}$
- $\eta_{\text{th}} = 180/500 = \boxed{36.0\%}$, $\quad \eta_{II} = 180/375 = \boxed{48.0\%}$

**3. Electric heater vs. heat pump (Çengel Ex. 8-6).** Given: $T_H = 294\ \text{K}$, $T_0 = 283\ \text{K}$, $\text{COP}_{\text{heater}} = 1.0$, $\text{COP}_{\text{HP}} = 3.0$.

- $\text{COP}_{\text{HP,rev}} = 1/(1 - 283/294) = 26.73$
- $\eta_{II,\text{heater}} = 1.0/26.73 = \boxed{3.74\%}$, $\quad \eta_{II,\text{HP}} = 3.0/26.73 = \boxed{11.2\%}$

**4. Compressed air tank and charging (Çengel Ex. 8-7 & 8-17).** Given: $V = 200\ \text{m}^3$, $P_1 = 1000\ \text{kPa}$, $P_0 = 100\ \text{kPa}$, $T_1 = T_0 = 300\ \text{K}$, $R = 0.287\ \text{kJ}/(\text{kg}\cdot\text{K})$.

- $m = (1000\ \text{kPa})(200\ \text{m}^3)/[(0.287)(300)] = 2322.9\ \text{kg}$
- $\phi = (0.287)(300)(\ln 10 + 0.1 - 1) = 120.76\ \text{kJ/kg}$
- $X = W_{\text{rev,in}} = (2322.9\ \text{kg})(120.76\ \text{kJ/kg}) = \boxed{280.5\ \text{MJ}}$

**5. Closed-system steam expansion (Çengel Ex. 8-11).** Given: $m = 0.05\ \text{kg}$, $Q_{\text{out}} = 2\ \text{kJ}$, $T_0 = 298\ \text{K}$, $P_0 = 100\ \text{kPa}$; state 1 ($u_1 = 2793.7$, $v_1 = 0.25799$, $s_1 = 7.1246$); state 2 ($u_2 = 2577.1$, $v_2 = 0.95986$, $s_2 = 7.2810$); dead state ($u_0 = 104.83$, $v_0 = 0.001003$, $s_0 = 0.3672$), SI.

- $X_1 = 0.05[(2793.7 - 104.83) - 298(7.1246 - 0.3672) + 100(0.25799 - 0.001003)] = \boxed{35.04\ \text{kJ}}$
- $X_2 = 0.05[(2577.1 - 104.83) - 298(7.2810 - 0.3672) + 100(0.95986 - 0.001003)] = \boxed{25.39\ \text{kJ}}$
- $W_{b,\text{out}} = -2 - 0.05(2577.1 - 2793.7) = 8.83\ \text{kJ}$
- $W_{\text{surr}} = (100\ \text{kPa})(0.05\ \text{kg})(0.95986 - 0.25799)\ \text{m}^3/\text{kg} = 3.51\ \text{kJ}$
- $W_{u,\text{out}} = 8.83 - 3.51 = 5.32\ \text{kJ}$
- $X_{\text{destroyed}} = 35.04 - 25.39 - 5.32 = \boxed{4.33\ \text{kJ}}$
- $\eta_{II} = 5.32/(35.04 - 25.39) = \boxed{55.1\%}$

**6. Steady-flow steam turbine (Çengel Ex. 8-15).** Given: $\dot{m} = 8\ \text{kg/s}$, $\dot{Q}_{\text{out}} = 300\ \text{kW}$, $T_0 = 298\ \text{K}$; $h_1 = 3344.9$, $s_1 = 7.0856$; $h_2 = 2769.1$, $s_2 = 7.2810$; $h_0 = 104.83$, $s_0 = 0.3672$ (SI).

- $\dot{W}_{\text{out}} = (8\ \text{kg/s})(3344.9 - 2769.1)\ \text{kJ/kg} - 300\ \text{kW} = \boxed{4306.4\ \text{kW}}$
- $\dot{W}_{\text{rev,out}} = (8\ \text{kg/s})[(3344.9 - 2769.1) - 298(7.0856 - 7.2810)] = \boxed{5072.2\ \text{kW}}$
- $\eta_{II} = 4306.4/5072.2 = \boxed{84.9\%}$
- $\dot{X}_{\text{destroyed}} = 5072.2 - 4306.4 = \boxed{765.8\ \text{kW}}$ [^2]
- $\dot{X}_1 = (8\ \text{kg/s})[(3344.9 - 104.83) - 298(7.0856 - 0.3672)] = \boxed{9904\ \text{kW}}$

## 4. Traps

- **Treating exergy as conserved:** Energy is conserved ($\Delta E_{\text{isolated}} = 0$); every irreversibility destroys exergy ($\Delta X_{\text{isolated}} = -T_0 S_{\text{gen}} \le 0$).
- **Confusing available energy with availability:** Sta. Maria uses available energy for $(1 - T_0/T_H)Q$; older texts use availability for exergy ($\phi, \psi$).
- **Using ${}^\circ\text{C}$ or ${}^\circ\text{F}$ for $T_0$:** Always use $\text{K}$ or ${}^\circ\text{R}$ in $1 - T_0/T$, $T_0 S_{\text{gen}}$, and $T_0\Delta s$.
- **Confusing waste heat $Q_L$ with irreversibility $I$:** A reversible engine rejects $Q_L = (T_0/T_H)Q_H$ with $I = 0$; irreversibility is $W_{\text{rev}} - W_u = T_0 S_{\text{gen}}$.
- **Omitting $P_0(V_2 - V_1)$ or English conversion:** Only $W_u = W_b - P_0(V_2 - V_1)$ enters the closed-system balance (multiply $\text{psia}\cdot\text{ft}^3$ by $144/778.17 = 0.18505$ for $\text{Btu}$).
- **Adding $P_0\Delta v$ to $\psi$, or assuming $\psi \ge 0$:** Enthalpy already includes flow work; unlike $\phi \ge 0$, $\psi$ turns negative when $P < P_0$.
- **Equating turbine $\eta_T$ with $\eta_{II}$:** $\eta_T$ uses isentropic exit $2s$, while $\eta_{II}$ uses actual exit $2a$; for an adiabatic turbine, $\eta_{II} > \eta_T$.
- **Reversing heat-exergy sign below $T_0$:** Below $T_0$ (freezers), $1 - T_0/T < 0$, so heat leaving the cold space adds exergy to it.
- **Mixing wall temperature $T_b$ with $T_0$:** A hot-wall boundary gives internal destruction only; the extended boundary at $T_0$ sets $X_{\text{heat,env}} = 0$ and gives total destruction.
- **Using $\psi$ for stored tank mass:** Mass crossing a port carries $\psi$; mass stored inside a tank carries $\phi$.

[^1]: Çengel Example 8-2 (p. 425) rounds $\eta_{\text{th,rev}} = 0.7315$ to $0.732$ and prints $2196\ \text{Btu/s}$.

[^2]: Çengel Example 8-15 (p. 459) prints $5072 - 4306 = 776\ \text{kW}$, a subtraction misprint; exact value is $765.8\ \text{kW}$ ($\approx 766\ \text{kW}$), confirmed by $T_0\dot{S}_{\text{gen}} = (298)(2.5699) = 765.8\ \text{kW}$.
