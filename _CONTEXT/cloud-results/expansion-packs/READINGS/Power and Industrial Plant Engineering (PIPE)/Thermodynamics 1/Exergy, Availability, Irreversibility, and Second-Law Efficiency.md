---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Second law, entropy & availability"
subtopic:
  - "Entropy & availability"
semester: 2nd Year - 1st Semester
board-subject: PIPE
status: unread
concepts:
  - Dead state, environment, and immediate surroundings
  - Exergy (availability) and work potential of kinetic, potential, and thermal energy
  - Available energy vs. unavailable energy (Sta. Maria board convention)
  - Surroundings work and useful work in piston-cylinder vs. steady-flow devices
  - Reversible work and irreversibility (exergy destroyed)
  - Second-Law efficiency for heat engines, refrigerators, heat pumps, heaters, and steady-flow devices
  - Closed-system (nonflow) exergy and open-system (flow or stream) exergy
  - Exergy transfer by heat, work, and mass
  - Decrease of Exergy Principle and Gouy-Stodola theorem
  - Exergy balance for closed systems and extended systems
  - Exergy balance for steady-flow and unsteady-flow control volumes
sources:
  - "Çengel and Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 8 (§8-1 to §8-8, pp. 421–463; PDF pp. 448–490)"
  - "Hipolito B. Sta. Maria, Thermodynamics (National Book Store), Ch. 5 (p. 82; PDF p. 44)"
  - "Prior prerequisite packs: [[Entropy]] (§8) and [[First Law for Open Systems (Control Volumes)]]"
tags:
  - Second-law-entropy-and-availability
  - Entropy-and-availability
  - Exergy
  - Second-law-efficiency
needs:
  - "[[Entropy]]"
  - "[[First Law for Open Systems (Control Volumes)]]"
---

# Exergy, Availability, Irreversibility, and Second-Law Efficiency

> [!abstract] Overview
> - **Section 1 (Exergy, availability, and the dead state):** work potential of kinetic, potential, and thermal energy, the dead state $(T_0, P_0)$, Philippine board terminology (*available* vs. *unavailable* energy), and Worked Examples 1–2.
> - **Section 2 (Reversible work, surroundings work, and irreversibility):** boundary work vs. useful work $W_u = W - P_0(V_2 - V_1)$, reversible work $W_{\text{rev}}$, irreversibility $I$, and Worked Examples 3–4.
> - **Section 3 (Second-Law efficiency $\eta_{II}$):** unified exergy-recovered-over-expended definition, heat engines, refrigerators, heat pumps, electric resistance heaters, steady-flow devices, $\eta_{II}$ vs. isentropic efficiency, and Worked Example 5.
> - **Section 4 (Exergy of a fixed mass and a flowing stream):** derivations and properties of nonflow exergy $\phi$ and flow exergy $\psi = \phi + (P - P_0)v$, closed-form ideal-gas and incompressible shortcuts, and Worked Examples 6–7.
> - **Section 5 (Exergy transfer, Decrease of Exergy Principle, and Gouy-Stodola theorem):** exergy transfer by heat, work, and mass, proof of $X_{\text{destroyed}} = T_0 S_{\text{gen}}$, extended system boundaries at $T_0$, and Worked Example 8.
> - **Section 6 (Exergy balance for closed systems):** general closed-system exergy balance applied to steam expansion, paddle-wheel stirring, and quenching in Worked Examples 9–11.
> - **Section 7 (Exergy balance for control volumes):** steady-flow and unsteady-flow control-volume exergy accounting for turbines, compressors, throttling valves, heat exchangers, mixing chambers, and tank charging in Worked Examples 12–14.
> - **Section 8, Solving Guide, and Appendices A–C:** seven self-checks, six 3-minute board-exam problem patterns, formula sheet, twelve board traps, and source index.

**Sources.** Primary text: Yunus A. Çengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Chapter 8 (§8-1 through §8-8, pp. 421–463; PDF pp. 448–490), cited as *(Çengel Ch. 8, p. N)*. Philippine board terminology: Hipolito B. Sta. Maria, *Thermodynamics*, Ch. 5, p. 82 (PDF p. 44), cited as *(Sta. Maria, p. 82)*. Property values follow Çengel Appendix 1 and Appendix 2 steam, R-134a, and ideal-gas tables.

**How to read this pack.** Sections 1 through 3 establish the physical meaning of work potential, reversible work, irreversibility, and Second-Law efficiency. Section 4 translates those ideas into state properties ($\phi$ and $\psi$) for closed masses and flowing streams. Sections 5 through 7 assemble the full exergy balance for closed systems and control volumes, which is where multi-step board and university calculations live.

**Assumed background.** This pack builds directly on [[First Law for Open Systems (Control Volumes)]] (enthalpy $h = u + Pv$, steady-flow energy equation, control-volume mass balance, and unsteady tank charging) and [[Entropy]] (entropy change of pure substances, ideal gases, and incompressible solids, entropy generation $S_{\text{gen}}$, and isentropic efficiencies). Section 8 of [[Entropy]] introduced the dead state, Gouy-Stodola relation, and basic exergy expressions; this pack develops the complete work-potential, exergy-transfer, and control-volume balance framework in full detail.

---

## 1. Exergy, availability, and the dead state

### 1.1 Energy quantity versus energy quality

Consider two thermal reservoirs that store the exact same amount of internal energy, say $1000\ \text{MJ}$: a small tank of superheated steam at $450{}^\circ\text{C}$ and $3\ \text{MPa}$, and a large pond of warm water at $30{}^\circ\text{C}$ sitting in $25{}^\circ\text{C}$ ambient air. By the First Law, both hold $1000\ \text{MJ}$. Yet the steam can drive a power plant turbine and light a building, while the warm pond can barely turn a toy wheel. Energy has both **quantity** (governed by the First Law) and **quality** (governed by the Second Law).

To measure quality on an objective scale, thermodynamics asks one direct question: **what is the maximum useful shaft work that a system or energy stream can produce as it comes into equilibrium with the ambient environment?** That maximum useful work is called **exergy** (historically called **availability** in older textbooks and many Philippine board problems) *(Çengel Ch. 8, pp. 421–423)*.[^avail-term]

> [!info] Dead state, environment, and immediate surroundings
> A system is at the **dead state** when it is in complete thermal, mechanical, and chemical equilibrium with its specified **environment**: its temperature equals $T_0$, its pressure equals $P_0$, its velocity is zero ($V = 0$), and its elevation is zero ($z = 0$) relative to the environment.
>
> The **environment** is the large, undisturbed region outside the system whose intensive properties $(T_0, P_0)$ remain constant regardless of heat or work interactions with the system. The **immediate surroundings** are the portion of the surroundings affected by the process (for example, the warm air layer just outside a hot pipe wall where temperature drops from $T_{\text{surface}}$ to $T_0$).
>
> Standard reference dead state (when unstated): $T_0 = 25{}^\circ\text{C} = 298.15\ \text{K}$ ($77{}^\circ\text{F} = 537{}^\circ\text{R}$) and $P_0 = 1\ \text{atm} = 101.325\ \text{kPa}$ ($14.7\ \text{psia}$). At the dead state, **exergy is identically zero**.
>
> *(Çengel Ch. 8, pp. 422–423)*

> [!tip] Quick fact
> **Exergy is a combination property** of both the **system state** and the **environment state** $(T_0, P_0)$. Once the environment is fixed, exergy behaves as a state property: it depends only on the end states, never on the process path. Change the ambient temperature $T_0$, and the exergy of the exact same steam tank changes. *(Çengel Ch. 8, p. 423)*

Philippine board exam questions frequently draw from Hipolito Sta. Maria's *Thermodynamics*, which frames the work potential of heat using two paired terms *(Sta. Maria, p. 82)*:

> [!info] Available energy and unavailable energy (Philippine board convention)
> **Available energy** is the portion of a given heat supply $Q$ that can be converted into mechanical work by a reversible (Carnot) engine rejecting heat to the ambient sink $T_0$.
>
> **Unavailable energy** is the remainder of the heat supply that must be rejected to the sink $T_0$ even under completely reversible operation.
>
> Formula: $Q_{\text{avail}} = X_{\text{heat}} = \left(1 - \dfrac{T_0}{T_H}\right)Q$ and $Q_{\text{unavail}} = \left(\dfrac{T_0}{T_H}\right)Q = T_0 \Delta S$
>
> *(Sta. Maria, p. 82; Çengel Ch. 8, pp. 424–425)*

### 1.2 Work potential of different energy forms

Different forms of energy convert to shaft work at different theoretical limits *(Çengel Ch. 8, pp. 423–425)*:

1. **Kinetic energy ($x_{\text{ke}}$):** Macroscopic bulk motion is fully organized mechanical energy. An ideal turbine can decelerate a flowing stream to $V = 0$ (the dead-state velocity) and extract all of its kinetic energy as shaft work:
   $$x_{\text{ke}} = \text{ke} = \frac{V^2}{2} \qquad \left(\text{units: }\frac{\text{kJ}}{\text{kg}}\text{ when divided by }1000\ \frac{\text{m}^2/\text{s}^2}{\text{kJ/kg}}\right)$$
2. **Potential energy ($x_{\text{pe}}$):** Elevated mass in a gravitational field is also fully organized mechanical energy. An ideal hydraulic turbine lowering water from elevation $z$ to the dead-state datum $z_0 = 0$ extracts all of it:
   $$x_{\text{pe}} = \text{pe} = gz$$
3. **Thermal energy / heat transfer ($X_{\text{heat}}$):** Heat is disorganized microscopic motion. By the Carnot limit from [[Entropy]], heat $Q$ transferred from a constant-temperature reservoir at $T$ in an environment at $T_0$ can produce at most:
   $$X_{\text{heat}} = \left(1 - \frac{T_0}{T}\right)Q$$
   As $T$ rises far above $T_0$, the Carnot factor $(1 - T_0/T)$ approaches $1$ and heat quality rises. As $T \to T_0$, $(1 - T_0/T) \to 0$ and the heat becomes completely unavailable for work.
4. **Internal energy ($u$) and enthalpy ($h$):** Neither $u$ nor $h$ is wholly convertible to work because bringing a hot fluid to the dead state requires rejecting unavailable energy $T_0(s - s_0)$ to the environment (derived in Section 4).

![[exergy-01-dead-state-work-potential.webp|480]]
*Left: Work potential fraction $(1 - T_0/T)$ of heat transfer vs. source temperature $T$ at $T_0 = 298.15\ \text{K}$, which separates available energy from unavailable energy. Right: Area representation of available energy $(T_H - T_0)\Delta S$ and unavailable energy $T_0\Delta S$ on a $T$–$S$ diagram. (Based on Çengel Figs. 8–6 and Sta. Maria p. 82.)*

> [!example] Worked Example 1. Maximum power generation by a wind turbine (Çengel Example 8-1)
> A wind turbine with a $12\text{-m}$-diameter rotor is installed where wind blows steadily at an average velocity of $10\ \text{m/s}$. Determine the maximum power that can be generated by the wind turbine, and the actual electric power if the conversion efficiency is $30\%$. *(Çengel Ch. 8, pp. 424–425)*
>
> **Basis.** Ambient air at $1\ \text{atm}$ and $25{}^\circ\text{C}$ ($\rho = 1.18\ \text{kg/m}^3$); air is already at $(T_0, P_0)$, so its only exergy is kinetic energy.
>
> **Step 1. Compute specific kinetic exergy of the wind.**
> $$x_{\text{ke}} = \frac{V^2}{2} = \frac{(10\ \text{m/s})^2}{2} \left(\frac{1\ \text{kJ/kg}}{1000\ \text{m}^2/\text{s}^2}\right) = 0.0500\ \frac{\text{kJ}}{\text{kg}}$$
>
> **Step 2. Compute rotor swept area and air mass flow rate.**
> $$A = \frac{\pi D^2}{4} = \frac{\pi (12\ \text{m})^2}{4} = 113.10\ \text{m}^2$$
> $$\dot{m} = \rho A V = \left(1.18\ \frac{\text{kg}}{\text{m}^3}\right)(113.10\ \text{m}^2)\left(10\ \frac{\text{m}}{\text{s}}\right) = 1334.6\ \frac{\text{kg}}{\text{s}}$$
>
> **Step 3. Compute maximum available power and actual power at $30\%$ efficiency.**
> $$\dot{W}_{\text{max}} = \dot{m}\,x_{\text{ke}} = \left(1334.6\ \frac{\text{kg}}{\text{s}}\right)\left(0.0500\ \frac{\text{kJ}}{\text{kg}}\right) = 66.73\ \text{kW}$$
> $$\dot{W}_{\text{actual}} = (0.30)(66.73\ \text{kW}) = 20.02\ \text{kW}$$
>
> > [!success] Answer
> > $\dot{W}_{\text{max}} = 66.7\ \text{kW}$ ($66.8\ \text{kW}$ in Çengel using rounded $\dot{m} = 1335\ \text{kg/s}$); $\dot{W}_{\text{actual}} = 20.0\ \text{kW}$.

> [!note] Betz limit vs. thermodynamic exergy
> Although the kinetic exergy of the wind is $100\%$ of $\frac{1}{2}\dot{m}V^2$, a free-stream rotor cannot bring air to a complete stop ($V_2 = 0$) because stopped air would block incoming wind from passing through the rotor disc. By momentum theory (**Betz's law**), maximum aerodynamic extraction occurs when exit velocity drops to $V_1/3$, so no wind turbine can exceed $16/27 \approx 59.3\%$ of the wind's kinetic exergy *(Çengel Ch. 8, pp. 424–425)*.

> [!example] Worked Example 2. Exergy flow rate of furnace heat (Çengel Example 8-2)
> A large furnace transfers heat at a constant temperature of $2000{}^\circ\text{R}$ at a steady rate of $3000\ \text{Btu/s}$. Determine the rate of exergy flow (available energy rate) and the unavailable energy rate if the environment is at $77{}^\circ\text{F}$ ($537{}^\circ\text{R}$). *(Çengel Ch. 8, p. 425)*
>
> **Basis.** Constant-temperature heat source $T_H = 2000{}^\circ\text{R}$, dead state $T_0 = 537{}^\circ\text{R}$.
>
> **Step 1. Compute the Carnot work-potential fraction.**
> $$\eta_{\text{th,rev}} = 1 - \frac{T_0}{T_H} = 1 - \frac{537{}^\circ\text{R}}{2000{}^\circ\text{R}} = 0.7315$$
>
> **Step 2. Compute exergy transfer rate and unavailable energy rate.**
> $$\dot{X}_{\text{heat}} = \eta_{\text{th,rev}}\,\dot{Q} = (0.7315)\left(3000\ \frac{\text{Btu}}{\text{s}}\right) = 2194.5\ \frac{\text{Btu}}{\text{s}}$$
> $$\dot{Q}_{\text{unavail}} = \dot{Q} - \dot{X}_{\text{heat}} = 3000 - 2194.5 = 805.5\ \frac{\text{Btu}}{\text{s}}$$
>
> > [!success] Answer
> > $\dot{X}_{\text{heat}} = 2194.5\ \text{Btu/s}$ ($73.15\%$ available)[^ex802-round]; $\dot{Q}_{\text{unavail}} = 805.5\ \text{Btu/s}$ ($26.85\%$ unavailable).

---

## 2. Reversible work, surroundings work, and irreversibility

### 2.1 Surroundings work and useful work

When a gas expands inside a piston-cylinder assembly exposed to the atmosphere, part of the boundary work $W_b = \int_1^2 P\,dV$ goes into pushing atmospheric air out of the way. That atmospheric displacement cannot turn a crankshaft or lift a weight; it is recovered only if the piston later compresses back to $V_1$. Therefore, exergy analysis separates **total work** $W$ from **useful work** $W_u$ *(Çengel Ch. 8, pp. 425–426)*.

> [!info] Surroundings work ($W_{\text{surr}}$) and useful work ($W_u$)
> **Surroundings work** $W_{\text{surr}}$ is the work done by or against the constant-pressure environment $P_0$ as a moving boundary changes system volume from $V_1$ to $V_2$:
>
> $$W_{\text{surr}} = P_0(V_2 - V_1)$$
>
> **Useful work** $W_u$ is the portion of actual work delivered to (or supplied by) an external mechanical device after accounting for the atmosphere:
>
> $$W_u = W - W_{\text{surr}} = W - P_0(V_2 - V_1)$$
>
> Units: $\text{kJ}$ ($\text{Btu}$). For constant-volume rigid tanks, cyclic devices ($\Delta V = 0$), and steady-flow control volumes (turbines, compressors, pumps), $W_{\text{surr}} = 0$ and $W_u = W$.
>
> *(Çengel Ch. 8, p. 426)*

> [!tip] Quick fact
> When a closed system **compresses** ($V_2 < V_1$), $W_{\text{surr}} = P_0(V_2 - V_1)$ is negative: the atmosphere *helps* push the piston inward and reduces the useful work you must supply from outside. Never drop the sign of $(V_2 - V_1)$. *(Çengel Ch. 8, p. 426)*

### 2.2 Reversible work and irreversibility

Exergy measures maximum useful work when a system travels all the way to the dead state. Real engineering processes rarely end at the dead state: a steam turbine exhausts at $200\ \text{kPa}$ and $150{}^\circ\text{C}$, or a compressor raises air from $100\ \text{kPa}$ to $800\ \text{kPa}$. To benchmark any process between two specified states 1 and 2, we use **reversible work** $W_{\text{rev}}$ *(Çengel Ch. 8, pp. 426–427)*.

> [!info] Reversible work ($W_{\text{rev}}$) and Irreversibility ($I$)
> **Reversible work** $W_{\text{rev}}$ is the maximum amount of useful work that can be produced (or the minimum useful work that must be supplied) as a system undergoes a process between specified initial state 1 and final state 2 while exchanging heat only with the environment at $T_0$. When state 2 is the dead state, $W_{\text{rev}}$ equals the system's exergy $X_1$.
>
> **Irreversibility** $I$ (equivalently **exergy destroyed** $X_{\text{destroyed}}$ or **lost work**) is the difference between reversible useful work and actual useful work:
>
> $$I = X_{\text{destroyed}} = W_{\text{rev,out}} - W_{u,\text{out}} \quad (\text{work-producing devices})$$
> $$I = X_{\text{destroyed}} = W_{u,\text{in}} - W_{\text{rev,in}} \quad (\text{work-consuming devices})$$
>
> Units: $\text{kJ}$ ($\text{Btu}$), or $\text{kW}$ ($\text{Btu/s}$) in rate form ($\dot{I} = \dot{X}_{\text{destroyed}}$).
>
> *(Çengel Ch. 8, pp. 426–427)*

Irreversibility is always non-negative ($I \ge 0$). For a totally reversible process, $I = 0$. For an irreversible process with zero work interaction (such as heat leaking through a wall, or a hot metal block cooling in air), $W_u = 0$ and the entire reversible work potential is lost: $I = W_{\text{rev,out}}$.

![[exergy-02-surroundings-work-irreversibility.webp|480]]
*Left: Separation of total boundary work $W_b$ into surroundings work $W_{\text{surr}} = P_0(V_2 - V_1)$ and useful work $W_u$ in a piston-cylinder device. Right: Relationship between reversible work, actual useful work, and irreversibility $I = X_{\text{destroyed}}$ for work-producing and work-consuming devices. (Based on Çengel Figs. 8–8 and 8–9.)*

> [!example] Worked Example 3. Reversible power and irreversibility rate of a heat engine (Çengel Example 8-3)
> A heat engine receives heat from a source at $1200\ \text{K}$ at a rate of $500\ \text{kJ/s}$ and rejects waste heat to a sink at $300\ \text{K}$. The measured power output is $180\ \text{kW}$. Determine (a) the reversible power, (b) the rate of irreversibility, and (c) the First-Law and Second-Law efficiencies. *(Çengel Ch. 8, pp. 426–427)*
>
> **Basis.** Cyclic heat engine operating steadily between $T_H = 1200\ \text{K}$ and $T_0 = T_L = 300\ \text{K}$; $\dot{Q}_{\text{in}} = 500\ \text{kW}$, $\dot{W}_{u,\text{out}} = 180\ \text{kW}$.
>
> **Step 1. Compute reversible (Carnot) power output.**
> $$\dot{W}_{\text{rev,out}} = \left(1 - \frac{T_0}{T_H}\right)\dot{Q}_{\text{in}} = \left(1 - \frac{300\ \text{K}}{1200\ \text{K}}\right)(500\ \text{kW}) = (0.750)(500\ \text{kW}) = 375.0\ \text{kW}$$
>
> **Step 2. Compute irreversibility rate and cross-check via entropy generation.**
> $$\dot{I} = \dot{W}_{\text{rev,out}} - \dot{W}_{u,\text{out}} = 375.0\ \text{kW} - 180.0\ \text{kW} = 195.0\ \text{kW}$$
> Cross-check: $\dot{Q}_L = 500 - 180 = 320\ \text{kW}$, so $\dot{S}_{\text{gen}} = \dfrac{320\ \text{kW}}{300\ \text{K}} - \dfrac{500\ \text{kW}}{1200\ \text{K}} = 1.0667 - 0.4167 = 0.6500\ \text{kW/K}$, and $T_0\dot{S}_{\text{gen}} = (300\ \text{K})(0.6500\ \text{kW/K}) = 195.0\ \text{kW}$.
>
> **Step 3. Compute thermal and Second-Law efficiencies.**
> $$\eta_{\text{th}} = \frac{180\ \text{kW}}{500\ \text{kW}} = 0.360 \text{ (}36.0\%\text{)}, \qquad \eta_{II} = \frac{\dot{W}_{u,\text{out}}}{\dot{W}_{\text{rev,out}}} = \frac{180\ \text{kW}}{375\ \text{kW}} = 0.480 \text{ (}48.0\%\text{)}$$
>
> > [!success] Answer
> > (a) $\dot{W}_{\text{rev,out}} = 375\ \text{kW}$; (b) $\dot{I} = 195\ \text{kW}$; (c) $\eta_{\text{th}} = 36.0\%$, $\eta_{II} = 48.0\%$.

> [!example] Worked Example 4. Maximum heating potential of a hot iron block (Çengel Example 8-5)
> A $500\text{-kg}$ iron block ($c = 0.45\ \text{kJ}/(\text{kg}\cdot\text{K})$) initially at $200{}^\circ\text{C}$ is used to heat a house maintained at $27{}^\circ\text{C}$ when the outdoor air is at $5{}^\circ\text{C}$. Determine the maximum amount of heat that can be supplied to the house as the iron block cools to $27{}^\circ\text{C}$. *(Çengel Ch. 8, pp. 429–430)*
>
> **Basis.** Closed incompressible iron block cooling from $T_1 = 200 + 273 = 473\ \text{K}$ to $T_{\text{in}} = 27 + 273 = 300\ \text{K}$; outdoor dead state $T_{\text{out}} = 5 + 273 = 278\ \text{K}$. Directly placing the block in the house delivers only $Q_{\text{direct}} = mc(T_1 - T_{\text{in}}) = 38{,}925\ \text{kJ}$, and destroys its work potential through finite-$\Delta T$ heat transfer. To maximize heating, run a reversible heat engine between the block and the house, then use its work output to drive a reversible heat pump pulling ambient heat from outdoors into the house.
>
> **Step 1. Compute direct sensible heat and reversible work from cooling the block to $27{}^\circ\text{C}$.**
> $$Q_{\text{direct}} = m c (T_1 - T_{\text{in}}) = (500\ \text{kg})\left(0.45\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right)(473 - 300)\ \text{K} = 38{,}925\ \text{kJ}$$
> $$W_{\text{rev}} = \int_{T_{\text{in}}}^{T_1}\left(1 - \frac{T_{\text{in}}}{T}\right)mc\,dT = mc\left[(T_1 - T_{\text{in}}) - T_{\text{in}}\ln\frac{T_1}{T_{\text{in}}}\right]$$
> $$W_{\text{rev}} = (500)(0.45)\left[(473 - 300) - 300\ln\frac{473}{300}\right] = 8191.4\ \text{kJ}$$
>
> **Step 2. Compute heat rejected by the reversible engine directly to the house.**
> $$Q_{\text{rej,HE}} = Q_{\text{direct}} - W_{\text{rev}} = 38{,}925\ \text{kJ} - 8191.4\ \text{kJ} = 30{,}733.6\ \text{kJ}$$
>
> **Step 3. Compute reversible heat pump COP and heat delivered to the house.**
> $$\text{COP}_{\text{HP,rev}} = \frac{1}{1 - T_{\text{out}}/T_{\text{in}}} = \frac{1}{1 - 278\ \text{K}/300\ \text{K}} = 13.636$$
> $$Q_{\text{HP}} = W_{\text{rev}}\,\text{COP}_{\text{HP,rev}} = (8191.4\ \text{kJ})(13.636) = 111{,}701\ \text{kJ}$$
>
> **Step 4. Sum total maximum heat delivered to the house.**
> $$Q_{\text{max,house}} = Q_{\text{rej,HE}} + Q_{\text{HP}} = 30{,}733.6\ \text{kJ} + 111{,}701\ \text{kJ} = 142{,}434\ \text{kJ} \approx 142.4\ \text{MJ}$$
>
> > [!success] Answer
> > $Q_{\text{max,house}} = 142.4\ \text{MJ}$ ($142.1\ \text{MJ}$ in Çengel using rounded $\text{COP}_{\text{HP}} = 13.6$ and $W_{\text{rev}} = 8191\ \text{kJ}$), which is $3.66$ times the $38.9\ \text{MJ}$ obtained by direct cooling.

---

## 3. Second-Law efficiency ($\eta_{II}$)

### 3.1 Why First-Law efficiency misleads

First-Law thermal efficiency ($\eta_{\text{th}} = W_{\text{net}}/Q_{\text{in}}$) and coefficient of performance ($\text{COP}$) compare energy outputs to energy inputs without checking how close the device comes to the Second-Law ceiling. Two heat engines both rated at $\eta_{\text{th}} = 30\%$ look identical under the First Law, yet an engine operating between $600\ \text{K}$ and $300\ \text{K}$ (Carnot ceiling $50\%$) achieves $60\%$ of its theoretical maximum, while an engine operating between $1000\ \text{K}$ and $300\ \text{K}$ (Carnot ceiling $70\%$) achieves only $42.9\%$ *(Çengel Ch. 8, pp. 430–431)*.

Even sharper is an electric resistance space heater: $100\%$ of electrical energy becomes indoor heat ($\eta_I = 100\%$, $\text{COP} = 1$), yet it converts pure work potential directly into low-temperature heat, and destroys more than $90\%$ of its exergy.

> [!info] Second-Law efficiency ($\eta_{II}$)
> **Second-Law efficiency** (also called **exergy efficiency** or **effectiveness**) measures how closely an actual device or process approaches reversible operation under the same boundary conditions. Its universal form is:
>
> $$\eta_{II} = \frac{\text{Exergy recovered}}{\text{Exergy expended}} = 1 - \frac{X_{\text{destroyed}}}{X_{\text{expended}}}$$
>
> Range: $0 \le \eta_{II} \le 1$ ($0\%$ to $100\%$). A value of $100\%$ means zero exergy destruction ($S_{\text{gen}} = 0$).
>
> *(Çengel Ch. 8, pp. 430–433)*

> [!tip] Quick fact
> **Never confuse isentropic efficiency ($\eta_T, \eta_C$) with Second-Law efficiency ($\eta_{II}$).** Isentropic efficiency benchmarks an actual adiabatic device against an *isentropic* device between the same inlet state and exit *pressure* ($h_{2s}$ at $s_2 = s_1$). Second-Law efficiency benchmarks the actual device against a *reversible* device operating between the **same actual inlet and exit states** $(1 \to 2)$: $\eta_{II,\text{turb}} = (h_1 - h_2)/(\psi_1 - \psi_2)$. Because $h_2 > h_{2s}$, an adiabatic turbine's $\eta_{II}$ is always higher than its $\eta_T$ (the exit steam still retains part of the unextracted enthalpy as exit exergy). *(Çengel Ch. 8, pp. 456–457)*

### 3.2 Second-Law efficiency across engineering devices

Table 1 collects the exact $\eta_{II}$ expressions for every cyclic and steady-flow device tested on board exams *(Çengel Ch. 8, pp. 430–433, 456–457)*.

| Device | Exergy recovered | Exergy expended | Second-Law efficiency $\eta_{II}$ |
|---|---|---|---|
| **Heat engine** | $\dot{W}_{\text{net,out}}$ | $\dot{Q}_H(1 - T_0/T_H)$ | $\dfrac{\eta_{\text{th}}}{\eta_{\text{th,rev}}} = \dfrac{\dot{W}_{\text{net,out}}}{\dot{W}_{\text{rev,out}}}$ |
| **Refrigerator** | $\dot{Q}_L(T_0/T_L - 1)$ | $\dot{W}_{\text{net,in}}$ | $\dfrac{\text{COP}_R}{\text{COP}_{R,\text{rev}}} = \dfrac{\dot{W}_{\text{rev,in}}}{\dot{W}_{\text{net,in}}}$ |
| **Heat pump** | $\dot{Q}_H(1 - T_0/T_H)$ | $\dot{W}_{\text{net,in}}$ | $\dfrac{\text{COP}_{\text{HP}}}{\text{COP}_{\text{HP,rev}}} = \dfrac{\dot{W}_{\text{rev,in}}}{\dot{W}_{\text{net,in}}}$ |
| **Electric resistance heater** | $\dot{Q}_H(1 - T_0/T_H)$ | $\dot{W}_e = \dot{Q}_H$ | $\dfrac{1}{\text{COP}_{\text{HP,rev}}} = 1 - \dfrac{T_0}{T_H}$ |
| **Adiabatic turbine** ($\Delta\text{ke}, \Delta\text{pe} \approx 0$) | $w_{\text{out}} = h_1 - h_2$ | $\psi_1 - \psi_2 = w_{\text{rev,out}}$ | $\dfrac{w_{\text{out}}}{\psi_1 - \psi_2} = 1 - \dfrac{T_0 s_{\text{gen}}}{\psi_1 - \psi_2}$ |
| **Adiabatic compressor / pump** | $\psi_2 - \psi_1 = w_{\text{rev,in}}$ | $w_{\text{in}} = h_2 - h_1$ | $\dfrac{\psi_2 - \psi_1}{w_{\text{in}}} = 1 - \dfrac{T_0 s_{\text{gen}}}{w_{\text{in}}}$ |
| **Adiabatic heat exchanger** (hot $1 \to 2$, cold $3 \to 4$, $T_{\text{cold}} \ge T_0$) | $\dot{m}_c(\psi_4 - \psi_3)$ | $\dot{m}_h(\psi_1 - \psi_2)$ | $\dfrac{\dot{m}_c(\psi_4 - \psi_3)}{\dot{m}_h(\psi_1 - \psi_2)} = 1 - \dfrac{T_0\dot{S}_{\text{gen}}}{\dot{m}_h(\psi_1 - \psi_2)}$ |
| **Adiabatic mixing chamber** (hot $1$ + cold $2 \to 3$) | $\dot{m}_2(\psi_3 - \psi_2)$ | $\dot{m}_1(\psi_1 - \psi_3)$ | $\dfrac{\dot{m}_2(\psi_3 - \psi_2)}{\dot{m}_1(\psi_1 - \psi_3)} = 1 - \dfrac{T_0\dot{S}_{\text{gen}}}{\dot{m}_1(\psi_1 - \psi_3)}$ |

For a non-adiabatic heat exchanger losing $\dot{Q}_{\text{loss}}$ across an outer surface at $T_b > T_0$, the exergy carried out by that heat is $\dot{Q}_{\text{loss}}(1 - T_0/T_b)$. If the boundary is drawn at the outer surface ($T_b$), that term counts as exergy leaving rather than destroyed inside the exchanger; if the extended system boundary is drawn in the ambient air at $T_0$, the heat-loss exergy is destroyed outside the shell and lowers the overall $\eta_{II}$ *(Çengel Ch. 8, p. 457)*. When a cold stream stays below $T_0$ throughout a cryogenic heat exchanger, its exergy decreases as it warms toward $T_0$, so $\eta_{II}$ is written as $\sum \dot{X}_{\text{out}} / \sum \dot{X}_{\text{in}}$ instead *(Çengel Ch. 8, p. 457)*.

![[exergy-03-second-law-efficiency-comparison.webp|480]]
*Left: Two heat engines with identical $30\%$ First-Law efficiency have very different Second-Law efficiencies ($60.0\%$ vs. $42.9\%$) because of their source temperatures. Right: Second-Law efficiency of an electric resistance heater ($\text{COP} = 1$) vs. an actual heat pump ($\text{COP} = 3$) maintaining a $21{}^\circ\text{C}$ room across outdoor temperatures. (Based on Çengel Figs. 8–14, 8–15, and Example 8-6.)*

> [!example] Worked Example 5. Second-Law efficiency of an electric resistance heater (Çengel Example 8-6)
> An electric resistance heater advertises $100\%$ efficiency while maintaining an indoor space at $21{}^\circ\text{C}$ when the outdoor air is at $10{}^\circ\text{C}$. Determine its Second-Law efficiency, and compare it with a heat pump having $\text{COP}_{\text{HP}} = 3.0$ operating between the same temperatures. *(Çengel Ch. 8, pp. 432–433)*
>
> **Basis.** Steady heating between $T_H = 21 + 273 = 294\ \text{K}$ and $T_0 = T_L = 10 + 273 = 283\ \text{K}$; resistance heater has $\text{COP} = 1.0$.
>
> **Step 1. Compute reversible heat pump COP.**
> $$\text{COP}_{\text{HP,rev}} = \frac{1}{1 - T_0/T_H} = \frac{1}{1 - 283\ \text{K}/294\ \text{K}} = 26.73$$
>
> **Step 2. Compute Second-Law efficiency of the resistance heater.**
> $$\eta_{II,\text{heater}} = \frac{\text{COP}_{\text{heater}}}{\text{COP}_{\text{HP,rev}}} = \frac{1.0}{26.73} = 0.0374 \text{ (}3.74\%\text{)}$$
> Cross-check: $1 - T_0/T_H = 1 - 283/294 = 0.0374 = 3.74\%$.
>
> **Step 3. Compare with a $\text{COP}_{\text{HP}} = 3.0$ heat pump.**
> $$\eta_{II,\text{HP}} = \frac{3.0}{26.73} = 0.1122 \text{ (}11.2\%\text{)}$$
>
> > [!success] Answer
> > $\eta_{II,\text{heater}} = 3.74\%$ ($96.3\%$ of electrical exergy is destroyed); a heat pump with $\text{COP} = 3.0$ triples this to $\eta_{II,\text{HP}} = 11.2\%$.

---

## 4. Exergy of a fixed mass and a flowing stream

### 4.1 Nonflow (closed-system) exergy ($\phi$)

To find the work potential of a stationary closed system (mass $m$ at state $u, v, s$), imagine letting it expand reversibly in a piston-cylinder until it reaches the dead state $(u_0, v_0, s_0)$ at $(T_0, P_0)$, while any heat $\delta Q$ leaving the system drives an imaginary reversible Carnot engine rejecting heat to $T_0$ *(Çengel Ch. 8, pp. 433–435)*.

For a differential step of the closed system (sign convention: $\delta Q$ leaving the system is positive out):
- First Law on the system: $-\delta Q - \delta W_b = dU$, where total boundary work is $\delta W_b = P\,dV = P_0\,dV + \delta W_{u,b}$ (surroundings work plus useful boundary work).
- Reversible heat engine driven by $\delta Q$ produces useful work $\delta W_{\text{HE}} = \left(1 - \dfrac{T_0}{T}\right)\delta Q = \delta Q - T_0 \dfrac{\delta Q}{T}$.
- Because the system process is internally reversible, $\dfrac{\delta Q}{T} = -dS$ (heat leaves the system, lowering $S$), so $\delta W_{\text{HE}} = \delta Q + T_0\,dS$.
- Adding useful boundary work and Carnot engine work gives total useful work:
  $$\delta W_{u,\text{total}} = \delta W_{u,b} + \delta W_{\text{HE}} = (-dU - \delta Q - P_0\,dV) + (\delta Q + T_0\,dS) = -dU - P_0\,dV + T_0\,dS$$
- Integrating from the current state $(U, V, S)$ to the dead state $(U_0, V_0, S_0)$ and adding kinetic and potential energy yields **closed-system (nonflow) exergy** *(Çengel Ch. 8, pp. 434–435)*:

> [!info] Closed-system (nonflow) exergy ($\phi$, $X$)
> **Specific nonflow exergy** $\phi$ is the maximum useful work per unit mass obtainable as a closed system moves from its current state to the dead state $(T_0, P_0)$:
>
> $$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \frac{V^2}{2} + gz$$
> $$X = m\phi = (E - U_0) + P_0(V - V_0) - T_0(S - S_0)$$
>
> For a change between two arbitrary states 1 and 2, all dead-state properties ($u_0, v_0, s_0$) cancel out:
>
> $$\Delta\phi = \phi_2 - \phi_1 = (u_2 - u_1) + P_0(v_2 - v_1) - T_0(s_2 - s_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)$$
>
> Units: $\phi$ in $\text{kJ/kg}$ ($\text{Btu/lbm}$); $X$ in $\text{kJ}$ ($\text{Btu}$).
>
> *(Çengel Ch. 8, pp. 435–436)*

### 4.2 Flow (stream) exergy ($\psi$)

As established in [[First Law for Open Systems (Control Volumes)]], a fluid flowing across a control-volume boundary carries **flow work** $Pv$ per unit mass in addition to its internal energy $u$. Because the environment is already pushing back at pressure $P_0$, the **net useful flow work** carried by the stream is $(P - P_0)v$ *(Çengel Ch. 8, pp. 435–436)*.

Adding this net useful flow work to nonflow exergy $\phi$ gives **flow (stream) exergy** $\psi$:

$$\psi = \phi + (P - P_0)v = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + (Pv - P_0 v) + \frac{V^2}{2} + gz$$

Notice that $+P_0 v$ and $-P_0 v$ cancel cleanly, so the expression simplifies to $(u + Pv) - (u_0 + P_0 v_0) = h - h_0$.

> [!info] Open-system (flow or stream) exergy ($\psi$)
> **Specific flow exergy** $\psi$ is the total work potential per unit mass of a flowing fluid stream crossing a control-volume boundary:
>
> $$\psi = (h - h_0) - T_0(s - s_0) + \frac{V^2}{2} + gz$$
>
> Between two states 1 and 2 of a steady stream, dead-state values $(h_0, s_0)$ cancel:
>
> $$\Delta\psi = \psi_2 - \psi_1 = (h_2 - h_1) - T_0(s_2 - s_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)$$
>
> Units: $\psi$ in $\text{kJ/kg}$ ($\text{Btu/lbm}$); rate $\dot{X}_{\text{mass}} = \dot{m}\psi$ in $\text{kW}$ ($\text{Btu/s}$).
>
> *(Çengel Ch. 8, pp. 436–438)*

> [!tip] Quick fact
> **Positivity rule ($\phi$ vs. $\psi$):** Nonflow exergy $\phi$ is **always $\ge 0$** for every thermodynamic state (even a cold block below $T_0$ or an evacuated vacuum bottle below $P_0$, because atmospheric heat or atmospheric pressure can do useful work as the system equilibrates). Flow exergy $\psi$, however, **can be negative** when $P < P_0$ (for example, sub-atmospheric condenser steam or vacuum suction lines) because $(P - P_0)v < 0$. *(Çengel Ch. 8, pp. 435–436)*

### 4.3 Closed-form shortcuts for incompressible substances and ideal gases

When tables are not needed (solids, liquids, and ideal gases with constant specific heats), substituting the entropy relations from [[Entropy]] directly into $\phi$ and $\psi$ produces fast board-exam formulas *(Çengel Ch. 8, pp. 437, 452)*:

1. **Incompressible solid or liquid** ($v = v_0 = \text{const}$, $u - u_0 = c(T - T_0)$, $s - s_0 = c\ln(T/T_0)$):
   $$\phi = c\left(T - T_0 - T_0\ln\frac{T}{T_0}\right) \qquad \Delta\phi = c\left(T_2 - T_1 - T_0\ln\frac{T_2}{T_1}\right)$$
2. **Ideal gas with constant specific heats** (neglecting KE and PE):
   $$\Delta\phi = c_v(T_2 - T_1) + P_0(v_2 - v_1) - T_0\left(c_v\ln\frac{T_2}{T_1} + R\ln\frac{v_2}{v_1}\right)$$
   $$\Delta\psi = c_p(T_2 - T_1) - T_0\left(c_p\ln\frac{T_2}{T_1} - R\ln\frac{P_2}{P_1}\right)$$
3. **Isothermal ideal gas at environment temperature ($T = T_0$):**
   $$\phi = R T_0\left(\ln\frac{P}{P_0} + \frac{P_0}{P} - 1\right) \ge 0 \qquad \psi = R T_0\ln\frac{P}{P_0}$$

![[exergy-04-nonflow-vs-flow-exergy.webp|480]]
*Left: Structural relationship between nonflow exergy $\phi$ and flow exergy $\psi = \phi + (P - P_0)v$. Right: Dimensionless isothermal ideal-gas exergy vs. pressure ratio $P/P_0$ at $T = T_0$, showing that $\phi \ge 0$ for both vacuum ($P < P_0$) and pressurized ($P > P_0$) tanks while $\psi$ turns negative below $P_0$. (Based on Çengel §8-4 and Example 8-7.)*

> [!example] Worked Example 6. Nonflow exergy of compressed air in a rigid tank (Çengel Example 8-7)
> A $200\text{-m}^3$ rigid tank contains compressed air at $1\ \text{MPa}$ and $300\ \text{K}$. Determine the maximum useful work obtainable from this air if the environment is at $P_0 = 100\ \text{kPa}$ and $T_0 = 300\ \text{K}$. *(Çengel Ch. 8, p. 437)*
>
> **Basis.** Closed system of ideal-gas air ($R = 0.287\ \text{kJ}/(\text{kg}\cdot\text{K})$); $T_1 = T_0 = 300\ \text{K}$, so $u_1 - u_0 = 0$; $\text{ke} = \text{pe} = 0$.
>
> **Step 1. Compute the mass of air in the tank.**
> $$m_1 = \frac{P_1 V}{R T_1} = \frac{(1000\ \text{kPa})(200\ \text{m}^3)}{\left(0.287\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})\right)(300\ \text{K})} = 2322.9\ \text{kg}$$
>
> **Step 2. Evaluate specific nonflow exergy $\phi_1$ at $T_1 = T_0$.**
> $$\phi_1 = R T_0\left(\ln\frac{P_1}{P_0} + \frac{P_0}{P_1} - 1\right) = \left(0.287\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right)(300\ \text{K})\left(\ln\frac{1000\ \text{kPa}}{100\ \text{kPa}} + \frac{100\ \text{kPa}}{1000\ \text{kPa}} - 1\right)$$
> $$\phi_1 = (86.10\ \text{kJ/kg})(2.3026 + 0.1000 - 1) = 120.76\ \frac{\text{kJ}}{\text{kg}}$$
>
> **Step 3. Multiply by mass for total nonflow exergy $X_1$.**
> $$X_1 = m_1 \phi_1 = (2322.9\ \text{kg})\left(120.76\ \frac{\text{kJ}}{\text{kg}}\right) = 280{,}517\ \text{kJ} \approx 280.5\ \text{MJ}$$
>
> > [!success] Answer
> > $W_{\text{max,useful}} = X_1 = 280.5\ \text{MJ}$ ($281\ \text{MJ}$ in Çengel using rounded $m_1 = 2323\ \text{kg}$).

> [!example] Worked Example 7. Flow exergy change and minimum compression work (Çengel Example 8-8)
> Refrigerant-134a enters a steady-flow compressor at $0.14\ \text{MPa}$ and $-10{}^\circ\text{C}$ and leaves at $0.8\ \text{MPa}$ and $50{}^\circ\text{C}$. The environment is at $20{}^\circ\text{C}$ ($293\ \text{K}$) and $95\ \text{kPa}$. Neglecting kinetic and potential energy changes, determine (a) the change in flow exergy $\Delta\psi$ and (b) the minimum work input required per kilogram of refrigerant. *(Çengel Ch. 8, p. 438)*
>
> **Basis.** Steady-flow control volume; $T_0 = 20 + 273 = 293\ \text{K}$; Table A-13 superheated R-134a properties:
> - State 1 ($0.14\ \text{MPa}, -10{}^\circ\text{C}$): $h_1 = 246.37\ \text{kJ/kg}$, $s_1 = 0.9724\ \text{kJ}/(\text{kg}\cdot\text{K})$.
> - State 2 ($0.8\ \text{MPa}, 50{}^\circ\text{C}$): $h_2 = 286.71\ \text{kJ/kg}$, $s_2 = 0.9803\ \text{kJ}/(\text{kg}\cdot\text{K})$.
>
> **Step 1. Compute flow exergy change $\Delta\psi = \psi_2 - \psi_1$.**
> $$\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1)$$
> $$\Delta\psi = (286.71 - 246.37)\ \frac{\text{kJ}}{\text{kg}} - (293\ \text{K})(0.9803 - 0.9724)\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$\Delta\psi = 40.34\ \frac{\text{kJ}}{\text{kg}} - 2.315\ \frac{\text{kJ}}{\text{kg}} = 38.03\ \frac{\text{kJ}}{\text{kg}}$$
>
> **Step 2. Equate $\Delta\psi$ to minimum reversible work input.**
> $$w_{\text{in,min}} = w_{\text{rev,in}} = \psi_2 - \psi_1 = 38.03\ \frac{\text{kJ}}{\text{kg}}$$
>
> > [!success] Answer
> > (a) $\Delta\psi = 38.0\ \text{kJ/kg}$; (b) $w_{\text{in,min}} = 38.0\ \text{kJ/kg}$.

---

## 5. Exergy transfer, Decrease of Exergy Principle, and Gouy-Stodola theorem

### 5.1 Three mechanisms of exergy transfer

Just as energy crosses a system boundary by heat, work, and mass, exergy crosses a boundary by those exact same three mechanisms *(Çengel Ch. 8, pp. 438–440)*:

1. **Exergy transfer by heat ($X_{\text{heat}}$):**
   $$X_{\text{heat}} = \left(1 - \frac{T_0}{T}\right)Q \quad (\text{constant boundary }T), \qquad X_{\text{heat}} = \int_1^2\left(1 - \frac{T_0}{T}\right)\delta Q \quad (\text{variable }T)$$
   - When $T > T_0$, $(1 - T_0/T) > 0$: exergy flows in the **same direction** as heat.
   - When $T = T_0$, $X_{\text{heat}} = 0$: heat transferred at ambient temperature carries zero exergy.
   - When $T < T_0$ (a freezer or cold room), $(1 - T_0/T) < 0$: heat transferred *out* of the cold space carries exergy *into* the cold space (removing heat makes it colder and raises its work potential relative to $T_0$).
2. **Exergy transfer by work ($X_{\text{work}}$):**
   $$X_{\text{work}} = \begin{cases} W - W_{\text{surr}} = W - P_0(V_2 - V_1) & (\text{boundary work}) \\ W & (\text{shaft, electrical, or spring work}) \end{cases}$$
3. **Exergy transfer by mass ($X_{\text{mass}}$):**
   $$X_{\text{mass}} = m\psi, \qquad \dot{X}_{\text{mass}} = \dot{m}\psi$$
   For a closed system, no mass crosses the boundary, so $X_{\text{mass}} = 0$.

### 5.2 Decrease of Exergy Principle and the Gouy-Stodola theorem

Unlike energy, exergy is **not conserved**. Every real friction, throttling, mixing, or finite-$\Delta T$ heat transfer process permanently destroys exergy. To prove the exact destruction formula, take an **isolated system** (combining the system and its surroundings so $Q = 0$, $W = 0$, $\Delta V = 0$, and no mass crosses the outer boundary) *(Çengel Ch. 8, pp. 440–442)*:

- Energy balance on the isolated system: $E_{\text{in}} - E_{\text{out}} = \Delta E_{\text{isolated}} \implies \Delta E_{\text{isolated}} = 0$.
- Entropy balance on the isolated system: $S_{\text{in}} - S_{\text{out}} + S_{\text{gen}} = \Delta S_{\text{isolated}} \implies \Delta S_{\text{isolated}} = S_{\text{gen}} \ge 0$.
- Multiply the entropy balance by $-T_0$ and add it to the energy balance:
  $$\Delta E_{\text{isolated}} - T_0\Delta S_{\text{isolated}} = -T_0 S_{\text{gen}}$$
- Because $\Delta V_{\text{isolated}} = 0$, the left-hand side is $\Delta X_{\text{isolated}} = (E_2 - E_1) + P_0(V_2 - V_1) - T_0(S_2 - S_1)$. Therefore:

$$\Delta X_{\text{isolated}} = X_2 - X_1 = -T_0 S_{\text{gen}} \le 0$$

> [!info] Decrease of Exergy Principle and Gouy-Stodola theorem
> The **Decrease of Exergy Principle** states that the exergy of an isolated system during any process always decreases or, in the limiting case of a reversible process, remains constant ($\Delta X_{\text{isolated}} \le 0$).
>
> The **Gouy-Stodola theorem** equates exergy destroyed (irreversibility) directly to ambient temperature times total entropy generation:
>
> $$X_{\text{destroyed}} = I = T_0 S_{\text{gen}} \ge 0 \qquad \text{or} \qquad \dot{X}_{\text{destroyed}} = \dot{I} = T_0 \dot{S}_{\text{gen}} \ge 0$$
>
> Criteria: $X_{\text{destroyed}} > 0$ (irreversible process), $X_{\text{destroyed}} = 0$ (reversible process), $X_{\text{destroyed}} < 0$ (impossible process).
>
> *(Çengel Ch. 8, pp. 441–442)*

> [!tip] Quick fact
> **Choose the extended system boundary at $T_0$ whenever possible.** If you draw the system boundary right on a hot turbine casing at $T_b > T_0$, you get only *internal* exergy destruction and must still evaluate $\dot{Q}_{\text{loss}}(1 - T_0/T_b)$. If you draw the **extended system** boundary slightly outside the casing in the undisturbed ambient air at $T_0$, then $X_{\text{heat,env}} = \dot{Q}_{\text{loss}}(1 - T_0/T_0) = 0$ drops out completely, and your balance immediately yields the **total** exergy destruction (internal + external heat-loss irreversibility). *(Çengel Ch. 8, pp. 444–446)*

![[exergy-05-exergy-transfer-and-gouy-stodola.webp|480]]
*General exergy accounting across a system or control volume showing the three boundary transfer mechanisms ($X_{\text{heat}}$, $X_{\text{work}}$, $X_{\text{mass}}$), internal destruction $X_{\text{destroyed}} = T_0 S_{\text{gen}}$, and the extended system boundary at $T_0$ where $X_{\text{heat,env}} = 0$. (Based on Çengel §§8-5 to 8-7.)*

> [!example] Worked Example 8. Exergy destruction during steady heat conduction (Çengel Example 8-10)
> Steady heat transfers at $\dot{Q} = 1035\ \text{W}$ through a $5\ \text{m} \times 6\ \text{m}$ brick wall ($30\ \text{cm}$ thick) of a house maintained at $27{}^\circ\text{C}$ ($300\ \text{K}$) when outdoors is at $0{}^\circ\text{C}$ ($273\ \text{K}$). The inner and outer wall surface temperatures are $20{}^\circ\text{C}$ ($293\ \text{K}$) and $5{}^\circ\text{C}$ ($278\ \text{K}$). Determine (a) the rate of exergy destruction within the wall and (b) the total rate of exergy destruction associated with the heat loss. *(Çengel Ch. 8, p. 446)*
>
> **Basis.** Steady-state closed system ($dX_{\text{wall}}/dt = 0$, $\dot{W} = 0$); dead state $T_0 = 273\ \text{K}$.
>
> **Step 1. Apply the steady exergy balance to the brick wall alone ($T_{\text{in}} = 293\ \text{K}$, $T_{\text{out}} = 278\ \text{K}$).**
> $$\dot{X}_{\text{in}} - \dot{X}_{\text{out}} - \dot{X}_{\text{destroyed,wall}} = 0$$
> $$\dot{Q}\left(1 - \frac{T_0}{T_{\text{in}}}\right) - \dot{Q}\left(1 - \frac{T_0}{T_{\text{out}}}\right) - \dot{X}_{\text{destroyed,wall}} = 0$$
> $$\dot{X}_{\text{destroyed,wall}} = (1035\ \text{W})\left(1 - \frac{273\ \text{K}}{293\ \text{K}}\right) - (1035\ \text{W})\left(1 - \frac{273\ \text{K}}{278\ \text{K}}\right) = 70.65\ \text{W} - 18.62\ \text{W} = 52.03\ \text{W}$$
>
> **Step 2. Apply the steady exergy balance to the extended system (room air at $300\ \text{K}$ to outdoor air at $273\ \text{K}$).**
> $$\dot{X}_{\text{destroyed,total}} = (1035\ \text{W})\left(1 - \frac{273\ \text{K}}{300\ \text{K}}\right) - (1035\ \text{W})\left(1 - \frac{273\ \text{K}}{273\ \text{K}}\right) = 93.15\ \text{W} - 0 = 93.15\ \text{W}$$
>
> **Step 3. Interpret the difference.**
> $$\dot{X}_{\text{destroyed,air layers}} = 93.15\ \text{W} - 52.03\ \text{W} = 41.12\ \text{W}$$
>
> > [!success] Answer
> > (a) $\dot{X}_{\text{destroyed,wall}} = 52.0\ \text{W}$; (b) $\dot{X}_{\text{destroyed,total}} = 93.2\ \text{W}$ (with $41.1\ \text{W}$ destroyed in the convective air boundary layers on both sides of the wall).

---

## 6. Exergy balance for closed systems

### 6.1 General closed-system exergy balance

Combining the energy balance ($E_{\text{in}} - E_{\text{out}} = \Delta E$) and entropy balance ($S_{\text{in}} - S_{\text{out}} + S_{\text{gen}} = \Delta S$) for a closed system yields the **general closed-system exergy balance** *(Çengel Ch. 8, pp. 443–445)*:

$$X_{\text{in}} - X_{\text{out}} - X_{\text{destroyed}} = \Delta X_{\text{system}} = X_2 - X_1$$

Expanding each boundary transfer explicitly (positive $Q_k$ into the system at boundary temperature $T_k$, positive $W$ out of the system):

$$\sum\left(1 - \frac{T_0}{T_k}\right)Q_k - \left[W - P_0(V_2 - V_1)\right] - X_{\text{destroyed}} = X_2 - X_1$$

In rate form:

$$\sum\left(1 - \frac{T_0}{T_k}\right)\dot{Q}_k - \left(\dot{W} - P_0\frac{dV}{dt}\right) - \dot{X}_{\text{destroyed}} = \frac{dX_{\text{system}}}{dt}$$

> [!tip] Quick fact
> **Two fast ways to get $X_{\text{destroyed}}$ in a closed system:**
> 1. **Direct Gouy-Stodola route** (fastest when $S_2 - S_1$ and $Q$ are easy): compute $S_{\text{gen}} = (S_2 - S_1) + Q_{\text{out}}/T_0$ and multiply by $T_0$.
> 2. **Exergy-balance route** (fastest when $X_1, X_2$, and $W_u$ are already computed): $X_{\text{destroyed}} = X_1 - X_2 - W_{u,\text{out}}$ (for an extended boundary at $T_0$).
> Both routes must give the exact same number to the last digit; use one to check the other. *(Çengel Ch. 8, pp. 448–453)*

![[exergy-06-closed-system-exergy-balance.webp|480]]
*Closed-system exergy accounting for steam expansion in a piston-cylinder (Example 9): initial exergy $X_1 = 35.04\ \text{kJ}$ splits into final steam exergy $X_2 = 25.39\ \text{kJ}$, useful work $W_u = 5.32\ \text{kJ}$, and exergy destroyed $X_{\text{destroyed}} = 4.33\ \text{kJ}$, while $W_{\text{surr}} = 3.51\ \text{kJ}$ is spent pushing back the atmosphere. (Data from Example 9 / Çengel Example 8-11.)*

> [!example] Worked Example 9. Exergy destruction during expansion of steam (Çengel Example 8-11)
> A piston-cylinder device contains $0.05\ \text{kg}$ of steam at $1\ \text{MPa}$ and $300{}^\circ\text{C}$. The steam expands to $200\ \text{kPa}$ and $150{}^\circ\text{C}$ while losing $2\ \text{kJ}$ of heat to the surroundings at $T_0 = 25{}^\circ\text{C}$ ($298\ \text{K}$) and $P_0 = 100\ \text{kPa}$. Neglecting kinetic and potential energies, determine (a) initial and final exergies $X_1$ and $X_2$, (b) exergy change $\Delta X$, (c) exergy destroyed $X_{\text{destroyed}}$, and (d) Second-Law efficiency $\eta_{II}$. *(Çengel Ch. 8, pp. 447–449)*
>
> **Basis.** Closed system, $m = 0.05\ \text{kg}$, $Q_{\text{out}} = 2\ \text{kJ}$, $T_0 = 298\ \text{K}$, $P_0 = 100\ \text{kPa}$. Steam tables (Çengel Tables A-6 and A-4):
> - State 1 ($1\ \text{MPa}, 300{}^\circ\text{C}$): $u_1 = 2793.7\ \text{kJ/kg}$, $v_1 = 0.25799\ \text{m}^3/\text{kg}$, $s_1 = 7.1246\ \text{kJ}/(\text{kg}\cdot\text{K})$.
> - State 2 ($200\ \text{kPa}, 150{}^\circ\text{C}$): $u_2 = 2577.1\ \text{kJ/kg}$, $v_2 = 0.95986\ \text{m}^3/\text{kg}$, $s_2 = 7.2810\ \text{kJ}/(\text{kg}\cdot\text{K})$.
> - Dead state ($25{}^\circ\text{C}, 100\ \text{kPa}$, compressed liquid $\approx$ sat. liquid at $25{}^\circ\text{C}$): $u_0 = 104.83\ \text{kJ/kg}$, $v_0 = 0.001003\ \text{m}^3/\text{kg}$, $s_0 = 0.3672\ \text{kJ}/(\text{kg}\cdot\text{K})$.
>
> **Step 1. Compute initial and final nonflow exergies $X_1$ and $X_2$.**
> $$X_1 = m\left[(u_1 - u_0) - T_0(s_1 - s_0) + P_0(v_1 - v_0)\right]$$
> $$X_1 = (0.05\ \text{kg})\left[(2793.7 - 104.83) - 298(7.1246 - 0.3672) + 100(0.25799 - 0.001003)\right]\ \frac{\text{kJ}}{\text{kg}} = 35.04\ \text{kJ}$$
> $$X_2 = (0.05\ \text{kg})\left[(2577.1 - 104.83) - 298(7.2810 - 0.3672) + 100(0.95986 - 0.001003)\right]\ \frac{\text{kJ}}{\text{kg}} = 25.39\ \text{kJ}$$
>
> **Step 2. Compute exergy change $\Delta X$.**
> $$\Delta X = X_2 - X_1 = 25.39\ \text{kJ} - 35.04\ \text{kJ} = -9.65\ \text{kJ}$$
>
> **Step 3. Find total boundary work $W_b$ from First Law, then useful work $W_u$.**
> $$W_{b,\text{out}} = -Q_{\text{out}} - m(u_2 - u_1) = -2\ \text{kJ} - (0.05\ \text{kg})(2577.1 - 2793.7)\ \frac{\text{kJ}}{\text{kg}} = 8.83\ \text{kJ}$$
> $$W_{\text{surr}} = P_0 m(v_2 - v_1) = (100\ \text{kPa})(0.05\ \text{kg})(0.95986 - 0.25799)\ \frac{\text{m}^3}{\text{kg}} = 3.51\ \text{kJ}$$
> $$W_{u,\text{out}} = W_{b,\text{out}} - W_{\text{surr}} = 8.83\ \text{kJ} - 3.51\ \text{kJ} = 5.32\ \text{kJ}$$
>
> **Step 4. Compute exergy destroyed (extended boundary at $T_0$) and cross-check via $T_0 S_{\text{gen}}$.**
> $$X_{\text{destroyed}} = X_1 - X_2 - W_{u,\text{out}} = 35.04\ \text{kJ} - 25.39\ \text{kJ} - 5.32\ \text{kJ} = 4.33\ \text{kJ}$$
> Cross-check: $T_0 S_{\text{gen}} = (298\ \text{K})\left[(0.05)(7.2810 - 7.1246) + \dfrac{2}{298}\right] = (298)(0.00782 + 0.00671) = 4.33\ \text{kJ}$.
>
> **Step 5. Compute Second-Law efficiency.**
> $$\eta_{II} = \frac{W_{u,\text{out}}}{X_1 - X_2} = \frac{5.32\ \text{kJ}}{9.65\ \text{kJ}} = 0.551 \text{ (}55.1\%\text{)}$$
>
> > [!success] Answer
> > (a) $X_1 = 35.0\ \text{kJ}$, $X_2 = 25.4\ \text{kJ}$; (b) $\Delta X = -9.65\ \text{kJ}$; (c) $X_{\text{destroyed}} = 4.33\ \text{kJ}$; (d) $\eta_{II} = 55.1\%$ ($55.2\%$ in Çengel using rounded $5.3/9.6$).

> [!example] Worked Example 10. Exergy destroyed during paddle-wheel stirring (Çengel Example 8-12)
> An insulated rigid tank contains $2\ \text{lbm}$ of air at $20\ \text{psia}$ and $70{}^\circ\text{F}$. A paddle wheel inside the tank is rotated until the air temperature rises to $130{}^\circ\text{F}$. If the surroundings are at $T_0 = 70{}^\circ\text{F}$, determine (a) the exergy destroyed, (b) the reversible work input, and (c) the Second-Law efficiency of this heating process. *(Çengel Ch. 8, pp. 449–451)*
>
> **Basis.** Closed adiabatic rigid tank ($Q = 0$, $V_2 = V_1 \implies W_b = W_{\text{surr}} = 0$); ideal-gas air with $c_v = 0.172\ \text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$; $T_1 = T_0 = 70 + 460 = 530{}^\circ\text{R}$, $T_2 = 130 + 460 = 590{}^\circ\text{R}$.
>
> **Step 1. Compute entropy generation and exergy destroyed.**
> $$S_{\text{gen}} = \Delta S_{\text{air}} = m c_v \ln\frac{T_2}{T_1} = (2\ \text{lbm})\left(0.172\ \frac{\text{Btu}}{\text{lbm}\cdot{}^\circ\text{R}}\right)\ln\frac{590{}^\circ\text{R}}{530{}^\circ\text{R}} = 0.03689\ \frac{\text{Btu}}{{}^\circ\text{R}}$$
> $$X_{\text{destroyed}} = T_0 S_{\text{gen}} = (530{}^\circ\text{R})\left(0.03689\ \frac{\text{Btu}}{{}^\circ\text{R}}\right) = 19.55\ \text{Btu}$$
>
> **Step 2. Compute actual paddle-wheel work input and minimum reversible work input.**
> $$W_{\text{pw,in}} = \Delta U = m c_v(T_2 - T_1) = (2\ \text{lbm})\left(0.172\ \frac{\text{Btu}}{\text{lbm}\cdot{}^\circ\text{R}}\right)(130 - 70){}^\circ\text{F} = 20.64\ \text{Btu}$$
> $$W_{\text{rev,in}} = X_2 - X_1 = \Delta U - T_0\Delta S = 20.64\ \text{Btu} - 19.55\ \text{Btu} = 1.09\ \text{Btu}$$
>
> **Step 3. Compute Second-Law efficiency.**
> $$\eta_{II} = \frac{W_{\text{rev,in}}}{W_{\text{pw,in}}} = \frac{1.09\ \text{Btu}}{20.64\ \text{Btu}} = 0.0527 \text{ (}5.27\%\text{)}$$
>
> > [!success] Answer
> > (a) $X_{\text{destroyed}} = 19.6\ \text{Btu}$; (b) $W_{\text{rev,in}} = 1.09\ \text{Btu}$ ($1.0\ \text{Btu}$ in Çengel using rounded $20.6 - 19.6$); (c) $\eta_{II} = 5.27\%$ (a reversible heat pump could raise the tank to $130{}^\circ\text{F}$ using only $1.09\ \text{Btu}$ of work instead of $20.64\ \text{Btu}$).

> [!example] Worked Example 11. Exergy destroyed when quenching a hot iron block in water (Çengel Example 8-13)
> A $5\text{-kg}$ iron block ($c_i = 0.45\ \text{kJ}/(\text{kg}\cdot\text{K})$) initially at $350{}^\circ\text{C}$ is quenched in an insulated rigid tank holding $100\ \text{kg}$ of water ($c_w = 4.18\ \text{kJ}/(\text{kg}\cdot\text{K})$) at $30{}^\circ\text{C}$. The surroundings are at $T_0 = 20{}^\circ\text{C}$ ($293\ \text{K}$) and $100\ \text{kPa}$. Determine (a) the final equilibrium temperature $T_f$, (b) the initial and final exergies of the combined system, and (c) the exergy destroyed. *(Çengel Ch. 8, pp. 452–453)*
>
> **Basis.** Isolated composite closed system (iron + water): $Q = 0$, $W = 0$, incompressible solids/liquids ($\Delta V = 0$).
>
> **Step 1. Find final equilibrium temperature $T_f$ from energy conservation.**
> $$m_i c_i (T_f - T_{1,i}) + m_w c_w (T_f - T_{1,w}) = 0$$
> $$(5)(0.45)(T_f - 350{}^\circ\text{C}) + (100)(4.18)(T_f - 30{}^\circ\text{C}) = 0$$
> $$T_f = \frac{(2.25)(350) + (418)(30)}{2.25 + 418} = 31.71{}^\circ\text{C} \text{ (}304.71\ \text{K}\text{)}$$
>
> **Step 2. Compute initial exergy of iron and water ($T_{1,i} = 623\ \text{K}$, $T_{1,w} = 303\ \text{K}$, $T_0 = 293\ \text{K}$).**
> $$X_{1,\text{iron}} = m_i c_i\left[(T_{1,i} - T_0) - T_0\ln\frac{T_{1,i}}{T_0}\right] = (2.25)\left[(623 - 293) - 293\ln\frac{623}{293}\right] = 245.18\ \text{kJ}$$
> $$X_{1,\text{water}} = m_w c_w\left[(T_{1,w} - T_0) - T_0\ln\frac{T_{1,w}}{T_0}\right] = (418)\left[(303 - 293) - 293\ln\frac{303}{293}\right] = 69.75\ \text{kJ}$$
> $$X_{1,\text{total}} = 245.18 + 69.75 = 314.93\ \text{kJ}$$
>
> **Step 3. Compute final exergy at $T_f = 304.71\ \text{K}$.**
> $$X_{2,\text{iron}} = (2.25)\left[(304.71 - 293) - 293\ln\frac{304.71}{293}\right] = 0.51\ \text{kJ}$$
> $$X_{2,\text{water}} = (418)\left[(304.71 - 293) - 293\ln\frac{304.71}{293}\right] = 95.33\ \text{kJ}$$
> $$X_{2,\text{total}} = 0.51 + 95.33 = 95.85\ \text{kJ}$$
>
> **Step 4. Compute exergy destroyed ($X_{\text{in}} = X_{\text{out}} = 0$).**
> $$X_{\text{destroyed}} = X_{1,\text{total}} - X_{2,\text{total}} = 314.93\ \text{kJ} - 95.85\ \text{kJ} = 219.08\ \text{kJ}$$
> Cross-check: $T_0 S_{\text{gen}} = 293\left[2.25\ln(304.71/623) + 418\ln(304.71/303)\right] = 219.08\ \text{kJ}$.
>
> > [!success] Answer
> > (a) $T_f = 31.7{}^\circ\text{C}$; (b) $X_1 = 314.9\ \text{kJ}$, $X_2 = 95.9\ \text{kJ}$; (c) $X_{\text{destroyed}} = 219.1\ \text{kJ}$ ($219.4\ \text{kJ}$ in Çengel using rounded $T_f = 31.7{}^\circ\text{C}$).

---

## 7. Exergy balance for control volumes (steady and unsteady flow)

### 7.1 General and steady-flow control-volume exergy balance

For an open system (control volume) where fluid streams enter with flow exergy $\psi_i$ and exit with $\psi_e$, the rate form of the exergy balance is *(Çengel Ch. 8, pp. 454–456)*:

$$\sum\left(1 - \frac{T_0}{T_k}\right)\dot{Q}_k - \left(\dot{W} - P_0\frac{d\mathcal{V}_{\text{CV}}}{dt}\right) + \sum_{\text{in}}\dot{m}\psi - \sum_{\text{out}}\dot{m}\psi - \dot{X}_{\text{destroyed}} = \frac{dX_{\text{CV}}}{dt}$$

Most power plant and HVAC components (turbines, compressors, pumps, nozzles, throttling valves, heat exchangers, and mixing chambers) operate under **steady-flow conditions** ($dX_{\text{CV}}/dt = 0$ and $d\mathcal{V}_{\text{CV}}/dt = 0$), reducing the balance to:

$$\sum\left(1 - \frac{T_0}{T_k}\right)\dot{Q}_k - \dot{W} + \sum_{\text{in}}\dot{m}\psi - \sum_{\text{out}}\dot{m}\psi - \dot{X}_{\text{destroyed}} = 0$$

For a **single-stream** steady-flow device ($\dot{m}_1 = \dot{m}_2 = \dot{m}$) drawn as an extended system whose outer boundary sits at $T_0$ (so $\dot{X}_{\text{heat,env}} = 0$):

$$\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2) = \dot{m}\left[(h_1 - h_2) - T_0(s_1 - s_2) + \frac{V_1^2 - V_2^2}{2} + g(z_1 - z_2)\right]$$
$$\dot{X}_{\text{destroyed}} = \dot{W}_{\text{rev,out}} - \dot{W}_{\text{out}} = T_0\dot{S}_{\text{gen}}$$

> [!tip] Quick fact
> **Throttling valves conserve enthalpy ($h_2 = h_1$) but destroy exergy.** Because $\dot{W} = 0$ and $\dot{Q} = 0$ for an adiabatic throttling valve, $\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1) = -T_0(s_2 - s_1) < 0$. The exergy destroyed per unit mass is $x_{\text{destroyed}} = T_0(s_2 - s_1) = \psi_1 - \psi_2$. Never place a throttling valve upstream of a steam turbine unless load control demands it: every kilojoule of throttling exergy destruction is permanently lost shaft power. *(Çengel Ch. 8, pp. 455–456)*

### 7.2 Device-by-device steady-flow summary

Table 2 bridges the SFEE from [[First Law for Open Systems (Control Volumes)]], the entropy balance from [[Entropy]], and the steady-flow exergy balance for all five core plant devices (neglecting KE and PE except where noted, extended boundary at $T_0$).

| Device | First Law (SFEE) | Entropy generation $\dot{S}_{\text{gen}}$ | Exergy destroyed $\dot{X}_{\text{destroyed}} = T_0\dot{S}_{\text{gen}}$ | Reversible power |
|---|---|---|---|---|
| **Turbine** (losing $\dot{Q}_{\text{out}}$) | $\dot{W}_{\text{out}} = \dot{m}(h_1 - h_2) - \dot{Q}_{\text{out}}$ | $\dot{m}(s_2 - s_1) + \dfrac{\dot{Q}_{\text{out}}}{T_0}$ | $\dot{m}(\psi_1 - \psi_2) - \dot{W}_{\text{out}}$ | $\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2)$ |
| **Compressor / Pump** (losing $\dot{Q}_{\text{out}}$) | $\dot{W}_{\text{in}} = \dot{m}(h_2 - h_1) + \dot{Q}_{\text{out}}$ | $\dot{m}(s_2 - s_1) + \dfrac{\dot{Q}_{\text{out}}}{T_0}$ | $\dot{W}_{\text{in}} - \dot{m}(\psi_2 - \psi_1)$ | $\dot{W}_{\text{rev,in}} = \dot{m}(\psi_2 - \psi_1)$ |
| **Adiabatic throttling valve** | $h_2 = h_1$ ($\dot{W} = 0$) | $\dot{m}(s_2 - s_1)$ | $\dot{m}T_0(s_2 - s_1) = \dot{m}(\psi_1 - \psi_2)$ | $\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2)$ |
| **Adiabatic heat exchanger** | $\dot{m}_h(h_1 - h_2) = \dot{m}_c(h_4 - h_3)$ | $\dot{m}_h(s_2 - s_1) + \dot{m}_c(s_4 - s_3)$ | $\dot{m}_h(\psi_1 - \psi_2) - \dot{m}_c(\psi_4 - \psi_3)$ | $\dot{W}_{\text{rev,out}} = \dot{X}_{\text{destroyed}}$ |
| **Mixing chamber** (losing $\dot{Q}_{\text{out}}$) | $\dot{m}_1 h_1 + \dot{m}_2 h_2 = \dot{m}_3 h_3 + \dot{Q}_{\text{out}}$ | $\dot{m}_3 s_3 - \dot{m}_1 s_1 - \dot{m}_2 s_2 + \dfrac{\dot{Q}_{\text{out}}}{T_0}$ | $\dot{m}_1\psi_1 + \dot{m}_2\psi_2 - \dot{m}_3\psi_3$ | $\dot{W}_{\text{rev,out}} = \dot{X}_{\text{destroyed}}$ |

![[exergy-07-turbine-and-cv-exergy-flow.webp|480]]
*Steady-flow exergy accounting (Grassmann bar diagram) for the steam turbine in Example 12: of $9904\ \text{kW}$ inlet stream exergy, $4832\ \text{kW}$ leaves with the exhaust steam, $4306\ \text{kW}$ is recovered as shaft power, and $766\ \text{kW}$ is destroyed inside the extended system. (Data from Example 12 / Çengel Example 8-15.)*

> [!example] Worked Example 12. Complete Second-Law analysis of a steam turbine (Çengel Example 8-15)
> Steam enters a turbine steadily at $3\ \text{MPa}$ and $450{}^\circ\text{C}$ at a rate of $8\ \text{kg/s}$ and exits at $0.2\ \text{MPa}$ and $150{}^\circ\text{C}$. The turbine loses heat to surrounding air at $100\ \text{kPa}$ and $25{}^\circ\text{C}$ ($298\ \text{K}$) at a rate of $300\ \text{kW}$. Neglecting kinetic and potential energies, determine (a) actual power output, (b) reversible (maximum) power output, (c) Second-Law efficiency, (d) rate of exergy destruction, and (e) inlet stream exergy. *(Çengel Ch. 8, pp. 458–459)*
>
> **Basis.** Steady-flow extended control volume (outer boundary at $T_0 = 298\ \text{K}$, so $\dot{X}_{\text{heat,env}} = 0$); $\dot{m} = 8\ \text{kg/s}$, $\dot{Q}_{\text{out}} = 300\ \text{kW}$. Steam tables (Çengel Tables A-6 and A-4):
> - Inlet ($3\ \text{MPa}, 450{}^\circ\text{C}$): $h_1 = 3344.9\ \text{kJ/kg}$, $s_1 = 7.0856\ \text{kJ}/(\text{kg}\cdot\text{K})$.
> - Exit ($0.2\ \text{MPa}, 150{}^\circ\text{C}$): $h_2 = 2769.1\ \text{kJ/kg}$, $s_2 = 7.2810\ \text{kJ}/(\text{kg}\cdot\text{K})$.
> - Dead state ($25{}^\circ\text{C}, 100\ \text{kPa}$): $h_0 \approx h_{f @ 25{}^\circ\text{C}} = 104.83\ \text{kJ/kg}$, $s_0 \approx s_{f @ 25{}^\circ\text{C}} = 0.3672\ \text{kJ}/(\text{kg}\cdot\text{K})$.
>
> **Step 1. Compute actual power output from SFEE.**
> $$\dot{W}_{\text{out}} = \dot{m}(h_1 - h_2) - \dot{Q}_{\text{out}} = \left(8\ \frac{\text{kg}}{\text{s}}\right)(3344.9 - 2769.1)\ \frac{\text{kJ}}{\text{kg}} - 300\ \text{kW} = 4606.4 - 300 = 4306.4\ \text{kW}$$
>
> **Step 2. Compute reversible power output from steady exergy balance ($\dot{X}_{\text{destroyed}} = 0$).**
> $$\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2) = \dot{m}\left[(h_1 - h_2) - T_0(s_1 - s_2)\right]$$
> $$\dot{W}_{\text{rev,out}} = \left(8\ \frac{\text{kg}}{\text{s}}\right)\left[(3344.9 - 2769.1)\ \frac{\text{kJ}}{\text{kg}} - (298\ \text{K})(7.0856 - 7.2810)\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right]$$
> $$\dot{W}_{\text{rev,out}} = (8)(575.80 + 58.23) = 5072.2\ \text{kW}$$
>
> **Step 3. Compute Second-Law efficiency.**
> $$\eta_{II} = \frac{\dot{W}_{\text{out}}}{\dot{W}_{\text{rev,out}}} = \frac{4306.4\ \text{kW}}{5072.2\ \text{kW}} = 0.8490 \text{ (}84.9\%\text{)}$$
>
> **Step 4. Compute exergy destroyed and cross-check via $T_0\dot{S}_{\text{gen}}$.**
> $$\dot{X}_{\text{destroyed}} = \dot{W}_{\text{rev,out}} - \dot{W}_{\text{out}} = 5072.2\ \text{kW} - 4306.4\ \text{kW} = 765.8\ \text{kW}$$
> Cross-check: $\dot{S}_{\text{gen}} = 8(7.2810 - 7.0856) + 300/298 = 1.5632 + 1.0067 = 2.5699\ \text{kW/K}$, so $T_0\dot{S}_{\text{gen}} = (298)(2.5699) = 765.8\ \text{kW}$.[^ex815-typo]
>
> **Step 5. Compute specific and total inlet stream exergy.**
> $$\psi_1 = (h_1 - h_0) - T_0(s_1 - s_0) = (3344.9 - 104.83) - (298)(7.0856 - 0.3672) = 1238.0\ \frac{\text{kJ}}{\text{kg}}$$
> $$\dot{X}_1 = \dot{m}\psi_1 = \left(8\ \frac{\text{kg}}{\text{s}}\right)\left(1238.0\ \frac{\text{kJ}}{\text{kg}}\right) = 9904\ \text{kW}$$
>
> > [!success] Answer
> > (a) $\dot{W}_{\text{out}} = 4306\ \text{kW}$; (b) $\dot{W}_{\text{rev,out}} = 5072\ \text{kW}$; (c) $\eta_{II} = 84.9\%$; (d) $\dot{X}_{\text{destroyed}} = 766\ \text{kW}$; (e) $\psi_1 = 1238\ \text{kJ/kg}$ ($\dot{X}_1 = 9904\ \text{kW}$).

> [!example] Worked Example 13. Exergy destroyed during steady mixing of water and steam (Çengel Example 8-16)
> Liquid water at $20\ \text{psia}$ and $50{}^\circ\text{F}$ enters a mixing chamber at $\dot{m}_1 = 300\ \text{lbm/min}$ and mixes steadily with steam entering at $20\ \text{psia}$ and $240{}^\circ\text{F}$. The mixture leaves at $20\ \text{psia}$ and $130{}^\circ\text{F}$ while heat is lost to ambient air at $T_0 = 70{}^\circ\text{F}$ ($530{}^\circ\text{R}$) at $\dot{Q}_{\text{out}} = 180\ \text{Btu/min}$. Neglecting kinetic and potential energies, determine the steam mass flow rate $\dot{m}_2$, the reversible power, and the rate of exergy destruction. *(Çengel Ch. 8, pp. 459–461)*
>
> **Basis.** Steady-flow extended control volume ($\dot{W} = 0$, outer boundary at $T_0 = 530{}^\circ\text{R}$). English steam tables (Çengel Tables A-4E and A-6E):
> - State 1 (compressed liquid at $50{}^\circ\text{F}$): $h_1 \approx h_f = 18.07\ \text{Btu/lbm}$, $s_1 \approx s_f = 0.03609\ \text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$.
> - State 2 (superheated steam at $20\ \text{psia}, 240{}^\circ\text{F}$): $h_2 = 1162.3\ \text{Btu/lbm}$, $s_2 = 1.7406\ \text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$.
> - State 3 (compressed liquid at $130{}^\circ\text{F}$): $h_3 \approx h_f = 97.99\ \text{Btu/lbm}$, $s_3 \approx s_f = 0.18174\ \text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$.[^ex816-typo]
>
> **Step 1. Solve mass and energy balances for steam mass flow rate $\dot{m}_2$.**
> $$\dot{m}_3 = \dot{m}_1 + \dot{m}_2, \qquad \dot{m}_1 h_1 + \dot{m}_2 h_2 = (\dot{m}_1 + \dot{m}_2)h_3 + \dot{Q}_{\text{out}}$$
> $$\dot{m}_2 = \frac{\dot{Q}_{\text{out}} + \dot{m}_1(h_3 - h_1)}{h_2 - h_3} = \frac{180 + (300)(97.99 - 18.07)}{1162.3 - 97.99} = \frac{24{,}156}{1064.31} = 22.70\ \frac{\text{lbm}}{\text{min}}$$
> $$\dot{m}_3 = 300 + 22.70 = 322.70\ \frac{\text{lbm}}{\text{min}}$$
>
> **Step 2. Compute reversible power and exergy destruction ($\dot{W}_u = 0 \implies \dot{X}_{\text{destroyed}} = \dot{W}_{\text{rev,out}}$).**
> Because $\dot{m}_1 + \dot{m}_2 = \dot{m}_3$, the dead-state constant $(h_0 - T_0 s_0)$ cancels out of $\dot{m}_1\psi_1 + \dot{m}_2\psi_2 - \dot{m}_3\psi_3$:
> $$\dot{W}_{\text{rev,out}} = \dot{m}_1(h_1 - T_0 s_1) + \dot{m}_2(h_2 - T_0 s_2) - \dot{m}_3(h_3 - T_0 s_3)$$
> $$\dot{W}_{\text{rev,out}} = 300[18.07 - 530(0.03609)] + 22.70[1162.3 - 530(1.7406)] - 322.70[97.99 - 530(0.18174)]$$
> $$\dot{W}_{\text{rev,out}} = -317.3 + 5442.2 - 538.2 = 4586.7\ \frac{\text{Btu}}{\text{min}}$$
> Cross-check via Gouy-Stodola: $\dot{S}_{\text{gen}} = \dot{m}_3 s_3 - \dot{m}_1 s_1 - \dot{m}_2 s_2 + \dot{Q}_{\text{out}}/T_0 = 8.654\ \text{Btu}/(\text{min}\cdot{}^\circ\text{R})$, so $T_0\dot{S}_{\text{gen}} = (530)(8.654) = 4586.7\ \text{Btu/min}$.
>
> > [!success] Answer
> > $\dot{m}_2 = 22.7\ \text{lbm/min}$; $\dot{W}_{\text{rev,out}} = \dot{X}_{\text{destroyed}} = 4587\ \text{Btu/min}$ ($4588\ \text{Btu/min}$ in Çengel using rounded $\dot{m}_2 = 22.7$).

### 7.3 Unsteady-flow control volumes (charging and discharging)

When mass accumulates or depletes inside a rigid tank (as in the uniform-flow charging problems of [[First Law for Open Systems (Control Volumes)]]), integrating the control-volume exergy balance from initial state 1 to final state 2 with $d\mathcal{V}_{\text{CV}} = 0$ gives *(Çengel Ch. 8, pp. 461–463)*:

$$\sum\left(1 - \frac{T_0}{T_k}\right)Q_k - W + \sum_{\text{in}} m_i \psi_i - \sum_{\text{out}} m_e \psi_e - X_{\text{destroyed}} = (m_2\phi_2 - m_1\phi_1)_{\text{CV}}$$

Notice the clean distinction: mass **crossing the boundary** carries **flow exergy** $\psi$, while mass **stored inside the control volume** carries **nonflow exergy** $\phi$.

> [!example] Worked Example 14. Minimum work to charge a compressed-air storage tank (Çengel Example 8-17)
> A $200\text{-m}^3$ rigid tank initially contains atmospheric air at $100\ \text{kPa}$ and $300\ \text{K}$. A compressor draws ambient air at $P_0 = 100\ \text{kPa}$ and $T_0 = 300\ \text{K}$ and charges the tank until the air inside reaches $1\ \text{MPa}$ and $300\ \text{K}$. Determine the minimum work input required. *(Çengel Ch. 8, pp. 461–463)*
>
> **Basis.** Unsteady-flow extended control volume enclosing both compressor and tank (outer boundary at $T_0 = 300\ \text{K}$, so $X_{\text{heat,env}} = 0$); reversible limit ($X_{\text{destroyed}} = 0$); one inlet at dead state ($\psi_i = 0$), zero exits, and initial tank air at dead state ($\phi_1 = 0$).
>
> **Step 1. Reduce the unsteady-flow exergy balance.**
> $$W_{\text{rev,in}} + m_i \psi_i - 0 - 0 = m_2 \phi_2 - m_1 \phi_1$$
> Because $\psi_i = 0$ and $\phi_1 = 0$, this simplifies directly to:
> $$W_{\text{rev,in}} = m_2 \phi_2$$
>
> **Step 2. Evaluate final mass $m_2$ and final nonflow exergy $\phi_2$ (identical to Example 6).**
> $$m_2 = \frac{P_2 V}{R T_2} = \frac{(1000\ \text{kPa})(200\ \text{m}^3)}{(0.287\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K}))(300\ \text{K})} = 2322.9\ \text{kg}$$
> $$\phi_2 = R T_0\left(\ln\frac{P_2}{P_0} + \frac{P_0}{P_2} - 1\right) = (0.287)(300)\left(\ln 10 + 0.1 - 1\right) = 120.76\ \frac{\text{kJ}}{\text{kg}}$$
> $$W_{\text{rev,in}} = (2322.9\ \text{kg})\left(120.76\ \frac{\text{kJ}}{\text{kg}}\right) = 280{,}517\ \text{kJ} \approx 280.5\ \text{MJ}$$
>
> > [!success] Answer
> > $W_{\text{rev,in}} = 280.5\ \text{MJ}$ ($281\ \text{MJ}$ in Çengel). By exergy reversibility, the minimum work required to charge the tank from the dead state equals the maximum useful work extractable when discharging it back to the dead state (Example 6).

---

## 8. Self-checks

> [!question]- 1. Does a process with $W_{\text{rev}} = 0$ necessarily have zero irreversibility ($I = 0$)?
> > [!success]- Answer
> > No. For a work-consuming process or a process where $W_{\text{rev,out}} = 0$ (for example, an isothermal rigid tank that starts and ends at the same state while stirred by a paddle wheel and cooled at $T_0$), $W_{\text{rev}} = 0$ yet $W_{u,\text{in}} > 0$, so $I = W_{u,\text{in}} - 0 > 0$. Conversely, a process with zero irreversibility ($I = 0$) simply means $W_u = W_{\text{rev}}$, regardless of whether $W_{\text{rev}}$ is positive, negative, or zero.

> [!question]- 2. Why is nonflow exergy $\phi$ always non-negative, while flow exergy $\psi$ can be negative?
> > [!success]- Answer
> > Nonflow exergy $\phi$ measures work obtainable from a closed mass equilibrating with $(T_0, P_0)$. Any departure from $(T_0, P_0)$ (hotter, colder, higher pressure, or vacuum) allows a reversible engine or atmospheric piston to extract positive work, so $\phi \ge 0$. Flow exergy $\psi = \phi + (P - P_0)v$ adds the net flow work $(P - P_0)v$ needed to push fluid into the control volume; when $P < P_0$, that term is negative and can outweigh $\phi$, so $\psi < 0$.

> [!question]- 3. Two geothermal wells deliver water at the same rate and pressure, one at $90{}^\circ\text{C}$ and one at $180{}^\circ\text{C}$. If both have the same total enthalpy flow relative to $0{}^\circ\text{C}$ (by giving the $90{}^\circ\text{C}$ well double the mass flow rate), which well is more valuable for power generation?
> > [!success]- Answer
> > The $180{}^\circ\text{C}$ well. Although both carry the same thermal energy rate, the higher-temperature stream has a much larger Carnot work-potential factor $(1 - T_0/T)$, so a far higher fraction of its enthalpy is exergy (available energy) rather than unavailable energy.

> [!question]- 4. An adiabatic steam turbine has an isentropic efficiency $\eta_T = 85\%$. Will its Second-Law efficiency $\eta_{II}$ be greater than, equal to, or less than $85\%$?
> > [!success]- Answer
> > Greater than $85\%$. Isentropic efficiency compares $h_1 - h_{2a}$ against $h_1 - h_{2s}$ (same exit pressure $P_2$), whereas $\eta_{II}$ compares $h_1 - h_{2a}$ against $\psi_1 - \psi_{2a} = (h_1 - h_{2a}) + T_0(s_{2a} - s_1)$. Because the turbine's internal friction reheats the exhaust steam ($h_{2a} > h_{2s}$), part of the lost isentropic work remains as usable exergy at the exit state $2a$ (for downstream stages or process heating), so $\eta_{II} > \eta_T$.

> [!question]- 5. In a freezer maintained at $-18{}^\circ\text{C}$ ($255\ \text{K}$) in a $25{}^\circ\text{C}$ ($298\ \text{K}$) room, $10\ \text{kJ}$ of heat is removed from the freezer air. What is the sign and meaning of $X_{\text{heat}} = (1 - T_0/T)Q$?
> > [!success]- Answer
> > Here $1 - T_0/T = 1 - 298/255 = -0.1686 < 0$. With $Q_{\text{out}} = 10\ \text{kJ}$ leaving the freezer ($Q_{\text{in}} = -10\ \text{kJ}$), $X_{\text{heat,in}} = (-0.1686)(-10\ \text{kJ}) = +1.69\ \text{kJ}$. Removing heat from a sub-ambient space moves it *farther* from the dead state, so exergy flows **into** the cold space (opposite to the direction of heat flow).

> [!question]- 6. An adiabatic rigid tank holds compressed air at $500\ \text{kPa}, 300\ \text{K}$. A valve opens and air leaks out into the room ($100\ \text{kPa}, 300\ \text{K}$) until tank pressure reaches $100\ \text{kPa}$ with no work produced. How much exergy was destroyed?
> > [!success]- Answer
> > Exactly $100\%$ of the tank's initial exergy $X_1 = m_1 \phi_1$. Because no work was extracted and the final state is the dead state ($X_2 = 0$), the entire work potential $X_1$ was destroyed by irreversible throttling across the valve.

> [!question]- 7. Can a heat engine ever have a higher Second-Law efficiency $\eta_{II}$ than its First-Law thermal efficiency $\eta_{\text{th}}$?
> > [!success]- Answer
> > Yes, in fact $\eta_{II}$ is **always** greater than $\eta_{\text{th}}$ for every real heat engine. Because $\eta_{\text{th,rev}} = 1 - T_0/T_H < 1$ for any finite $T_H$, dividing $\eta_{\text{th}}$ by a number less than $1$ gives $\eta_{II} = \eta_{\text{th}} / \eta_{\text{th,rev}} > \eta_{\text{th}}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Available vs. unavailable energy of heat transfer
- **Spot it:** Given heat transfer $Q$ (or $\dot{Q}$) at source temperature $T_H$ and ambient sink $T_0$; asked for *available energy*, *unavailable energy*, *work potential*, or *exergy of heat*.
- **3-Minute Steps:**
  1. Convert $T_H$ and $T_0$ to **absolute** ($\text{K}$ or ${}^\circ\text{R}$). Use $T_0 = 298.15\ \text{K}$ ($25{}^\circ\text{C}$) or $537{}^\circ\text{R}$ ($77{}^\circ\text{F}$) if unstated.
  2. Available energy (exergy): $X_{\text{heat}} = (1 - T_0/T_H)Q$.
  3. Unavailable energy: $Q_{\text{unavail}} = (T_0/T_H)Q = Q - X_{\text{heat}}$.
- **Traps & conventions:** Never plug ${}^\circ\text{C}$ or ${}^\circ\text{F}$ into $T_0/T_H$. Sta. Maria calls $X_{\text{heat}}$ *available energy* and $(T_0/T_H)Q$ *unavailable energy*.
- **Sanity check:** $X_{\text{heat}} + Q_{\text{unavail}} = Q$, and $X_{\text{heat}} < Q$ for all finite $T_H > T_0$.

### Pattern 2: Irreversibility ($I$) and Gouy-Stodola shortcut
- **Spot it:** Keywords *irreversibility*, *lost work*, *exergy destroyed*, *wasted work potential*, or *reversible power*.
- **3-Minute Steps:**
  1. If $W_{\text{rev}}$ and $W_u$ are known: $I = W_{\text{rev,out}} - W_{u,\text{out}}$ (work-producing) or $I = W_{u,\text{in}} - W_{\text{rev,in}}$ (work-consuming).
  2. If $W_u = 0$ (heat conduction, quenching, mixing, throttling): $I = W_{\text{rev,out}} = T_0 S_{\text{gen}}$.
  3. Otherwise, find $S_{\text{gen}}$ from the entropy balance in [[Entropy]] and multiply by $T_0$: $I = T_0 S_{\text{gen}}$.
- **Traps & conventions:** Do not confuse waste heat rejected to the sink ($Q_L$) with irreversibility $I$. Even a reversible engine rejects $Q_L = (T_0/T_H)Q_H$ with $I = 0$.
- **Sanity check:** $I \ge 0$ always. If you get $I < 0$, check the sign of $Q_{\text{out}}/T_0$ or the order of $W_{\text{rev}}$ and $W_u$.

### Pattern 3: Second-Law efficiency ($\eta_{II}$) of cyclic devices and heaters
- **Spot it:** Given actual $\eta_{\text{th}}$, $\text{COP}$, or $\dot{W}$, plus reservoir temperatures $T_H$ and $T_L$ (or $T_0$); asked for $\eta_{II}$.
- **3-Minute Steps:**
  1. Compute the reversible benchmark: $\eta_{\text{th,rev}} = 1 - T_L/T_H$, $\text{COP}_{R,\text{rev}} = T_L/(T_H - T_L)$, or $\text{COP}_{\text{HP,rev}} = T_H/(T_H - T_L)$.
  2. Divide actual by reversible: $\eta_{II} = \eta_{\text{th}}/\eta_{\text{th,rev}}$ or $\eta_{II} = \text{COP}/\text{COP}_{\text{rev}}$.
  3. For an electric resistance heater ($\text{COP} = 1$): jump straight to $\eta_{II} = 1 - T_0/T_H$.
- **Traps & conventions:** Never flip the ratio for refrigerators/heat pumps: $\text{COP}$ is always smaller than $\text{COP}_{\text{rev}}$, so $\eta_{II} = \text{COP}/\text{COP}_{\text{rev}} \le 1$.
- **Sanity check:** $0\% \le \eta_{II} \le 100\%$, and for heat engines $\eta_{II} > \eta_{\text{th}}$.

### Pattern 4: Closed-system nonflow exergy ($\phi$) and useful work ($W_u$)
- **Spot it:** Piston-cylinder or rigid tank with steam, refrigerant, ideal gas, or hot solid block, asked for maximum useful work $X_1$, exergy change $\Delta X$, or $W_u$.
- **3-Minute Steps:**
  1. Choose the right $\phi$ formula: steam/refrigerant tables $\to (u - u_0) + P_0(v - v_0) - T_0(s - s_0)$; solid/liquid $\to c[T - T_0 - T_0\ln(T/T_0)]$; isothermal ideal gas at $T_0 \to RT_0[\ln(P/P_0) + P_0/P - 1]$.
  2. If a piston moves, subtract atmospheric work from total boundary work: $W_u = W_b - P_0(V_2 - V_1)$.
  3. For an extended boundary at $T_0$: $X_{\text{destroyed}} = X_1 - X_2 - W_{u,\text{out}}$ and $\eta_{II} = W_{u,\text{out}} / (X_1 - X_2)$.
- **Traps & conventions:** Forgetting $P_0(V_2 - V_1)$ on a piston-cylinder expansion overstates $W_u$ and understates $X_{\text{destroyed}}$. Check $1\ \text{kPa}\cdot\text{m}^3 = 1\ \text{kJ}$ (in English units, divide $\text{psia}\cdot\text{ft}^3$ by $778.17/144 = 5.40395$ to get $\text{Btu}$).
- **Sanity check:** $\phi \ge 0$ always, and $W_u < W_b$ during expansion ($V_2 > V_1$).

### Pattern 5: Steady-flow turbine, compressor, or throttling exergy analysis
- **Spot it:** Steam, air, or refrigerant flowing steadily through a turbine, compressor, pump, or valve with given inlet/exit $(P, T)$ and ambient $(T_0, P_0)$.
- **3-Minute Steps:**
  1. Look up $(h_1, s_1)$ and $(h_2, s_2)$ (or compute $\Delta h, \Delta s$ for an ideal gas).
  2. Compute flow exergy change: $\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1)$ (add $\Delta\text{ke} + \Delta\text{pe}$ if velocities/elevations are given).
  3. Reversible power: $\dot{W}_{\text{rev,out}} = \dot{m}(\psi_1 - \psi_2)$ (turbine) or $\dot{W}_{\text{rev,in}} = \dot{m}(\psi_2 - \psi_1)$ (compressor).
  4. Actual power from SFEE, then $\dot{X}_{\text{destroyed}} = |\dot{W}_{\text{rev}} - \dot{W}_{\text{actual}}|$ and $\eta_{II} = \dot{W}_{\text{out}}/\dot{W}_{\text{rev,out}}$ (or $\dot{W}_{\text{rev,in}}/\dot{W}_{\text{in}}$).
- **Traps & conventions:** Do not put $P_0(v_2 - v_1)$ into flow exergy $\psi$ (it is already folded into $h = u + Pv$). For throttling valves, $h_2 = h_1$ immediately gives $x_{\text{destroyed}} = T_0(s_2 - s_1)$.
- **Sanity check:** For an adiabatic turbine, $\eta_{II} > \eta_T$.

### Pattern 6: Heat exchangers, mixing chambers, and tank charging
- **Spot it:** Two fluid streams exchanging heat (unmixed or mixed), or a compressor charging a rigid storage tank from ambient air.
- **3-Minute Steps:**
  1. Solve mass and energy balances first to find any missing mass flow rate or exit temperature.
  2. For mixing or heat exchange (extended boundary at $T_0$, $\dot{W} = 0$): $\dot{X}_{\text{destroyed}} = \dot{W}_{\text{rev,out}} = \sum\dot{m}_i(h_i - T_0 s_i) - \sum\dot{m}_e(h_e - T_0 s_e)$.
  3. For adiabatic heat exchanger or mixing chamber $\eta_{II}$: $\eta_{II} = (\text{cold exergy gain})/(\text{hot exergy drop})$.
  4. For reversible tank charging from ambient air: $W_{\text{rev,in}} = m_2 \phi_2$ (when initial tank and inlet air are at the dead state).
- **Traps & conventions:** In unsteady tank charging, use flow exergy $\psi$ for inlet/exit streams and nonflow exergy $\phi$ for stored tank mass.
- **Sanity check:** $\dot{X}_{\text{destroyed}} = T_0\dot{S}_{\text{gen}} \ge 0$ must match the stream-exergy difference.

---

## Appendix A. Formula sheet

| Group | Relation | Symbols & Units (SI / English) |
|---|---|---|
| **Dead state** | Default $T_0 = 25{}^\circ\text{C} = 298.15\ \text{K}$ ($77{}^\circ\text{F} = 537{}^\circ\text{R}$), $P_0 = 101.325\ \text{kPa}$ ($14.7\ \text{psia}$) | At dead state: $\phi_0 = 0$, $\psi_0 = 0$, $V_0 = 0$, $z_0 = 0$ |
| **Exergy of KE, PE, Heat** | $x_{\text{ke}} = \dfrac{V^2}{2}$, $\quad x_{\text{pe}} = gz$, $\quad X_{\text{heat}} = \left(1 - \dfrac{T_0}{T}\right)Q$, $\quad Q_{\text{unavail}} = \dfrac{T_0}{T}Q$ | $V$ ($\text{m/s}$), $z$ ($\text{m}$), $T, T_0$ abs. ($\text{K}$ / ${}^\circ\text{R}$) |
| **Useful & surroundings work** | $W_{\text{surr}} = P_0(V_2 - V_1)$, $\quad W_u = W - P_0(V_2 - V_1)$ | $W_{\text{surr}} = 0$ for rigid tanks, cycles, steady flow |
| **Irreversibility (Gouy-Stodola)** | $I = X_{\text{destroyed}} = W_{\text{rev,out}} - W_{u,\text{out}} = W_{u,\text{in}} - W_{\text{rev,in}} = T_0 S_{\text{gen}} \ge 0$ | $I, X_{\text{destroyed}}$ in $\text{kJ}$ ($\text{Btu}$); rate in $\text{kW}$ ($\text{Btu/s}$) |
| **Second-Law efficiency** | $\eta_{II} = \dfrac{\text{Exergy recovered}}{\text{Exergy expended}} = 1 - \dfrac{X_{\text{destroyed}}}{X_{\text{expended}}}$ | $0 \le \eta_{II} \le 1$ (dimensionless or $\%$) |
| **Cyclic & heater $\eta_{II}$** | $\eta_{II,\text{HE}} = \dfrac{\eta_{\text{th}}}{\eta_{\text{th,rev}}}$, $\quad \eta_{II,R/\text{HP}} = \dfrac{\text{COP}}{\text{COP}_{\text{rev}}}$, $\quad \eta_{II,\text{elec heater}} = 1 - \dfrac{T_0}{T_H}$ | $\eta_{\text{th,rev}} = 1 - T_L/T_H$; $\text{COP}_{\text{HP,rev}} = 1/(1 - T_L/T_H)$ |
| **Steady-flow device $\eta_{II}$** | $\eta_{II,\text{turb}} = \dfrac{w_{\text{out}}}{\psi_1 - \psi_2}$, $\quad \eta_{II,\text{comp}} = \dfrac{\psi_2 - \psi_1}{w_{\text{in}}}$, $\quad \eta_{II,\text{HX}} = \dfrac{\dot{m}_c(\psi_4 - \psi_3)}{\dot{m}_h(\psi_1 - \psi_2)}$ | Adiabatic, $\Delta\text{ke} = \Delta\text{pe} = 0$ |
| **Nonflow exergy ($\phi$)** | $\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \dfrac{V^2}{2} + gz \ge 0$ | $\Delta\phi = (u_2 - u_1) + P_0(v_2 - v_1) - T_0(s_2 - s_1) + \Delta\text{ke} + \Delta\text{pe}$ |
| **Flow exergy ($\psi$)** | $\psi = \phi + (P - P_0)v = (h - h_0) - T_0(s - s_0) + \dfrac{V^2}{2} + gz$ | $\Delta\psi = (h_2 - h_1) - T_0(s_2 - s_1) + \Delta\text{ke} + \Delta\text{pe}$ |
| **Incompressible & ideal gas** | $\phi_{\text{inc}} = c\left(T - T_0 - T_0\ln\dfrac{T}{T_0}\right)$; $\quad \phi_{\text{IG}, T=T_0} = RT_0\left(\ln\dfrac{P}{P_0} + \dfrac{P_0}{P} - 1\right)$ | $c, R$ in $\text{kJ}/(\text{kg}\cdot\text{K})$ or $\text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$ |
| **Closed-system balance** | $\sum\left(1 - \dfrac{T_0}{T_k}\right)Q_k - \left[W - P_0(V_2 - V_1)\right] - X_{\text{destroyed}} = X_2 - X_1$ | Extended boundary at $T_0 \implies X_{\text{heat,env}} = 0$ |
| **Control-volume balance** | $\sum\left(1 - \dfrac{T_0}{T_k}\right)\dot{Q}_k - \left(\dot{W} - P_0\dfrac{d\mathcal{V}_{\text{CV}}}{dt}\right) + \sum_i\dot{m}_i\psi_i - \sum_e\dot{m}_e\psi_e - \dot{X}_{\text{destroyed}} = \dfrac{dX_{\text{CV}}}{dt}$ | Steady flow: $d\mathcal{V}_{\text{CV}}/dt = 0$, $dX_{\text{CV}}/dt = 0$ |

---

## Appendix B. Board traps

1. **Treating exergy as conserved:** Energy is conserved ($\Delta E_{\text{isolated}} = 0$), whereas exergy is destroyed by every irreversibility ($\Delta X_{\text{isolated}} = -T_0 S_{\text{gen}} \le 0$).
2. **Confusing *availability* with *available energy*:** In Philippine board questions following Sta. Maria, *available energy* refers to the Carnot work fraction $(1 - T_0/T_H)Q$ of heat, while *availability* in older US/Philippine textbooks is the older name for exergy ($\phi$ or $\psi$). Read the givens to see whether heat $Q$ or a fluid state $(P, T)$ is specified.
3. **Plugging ${}^\circ\text{C}$ or ${}^\circ\text{F}$ into $T_0$:** Every exergy formula ($1 - T_0/T$, $T_0 S_{\text{gen}}$, $T_0\Delta s$) requires absolute temperature in $\text{K}$ or ${}^\circ\text{R}$.
4. **Confusing waste heat $Q_L$ with irreversibility $I$:** A reversible Carnot engine rejects $Q_L = (T_0/T_H)Q_H$ to the sink and has $I = 0$. Only the *extra* work lost below $W_{\text{rev}}$ ($I = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}$) is irreversibility.
5. **Omitting surroundings work $P_0(V_2 - V_1)$ in piston-cylinder expansion:** Total boundary work $W_b$ includes atmospheric displacement; only $W_u = W_b - P_0(V_2 - V_1)$ enters the closed-system exergy balance and $\eta_{II}$.
6. **Adding $P_0(v_2 - v_1)$ to flow exergy $\psi$:** Flow exergy uses enthalpy $h = u + Pv$, which already accounts for flow work and surroundings pressure. Adding $P_0 \Delta v$ double-counts the pressure-volume term.
7. **Assuming flow exergy $\psi$ must be positive:** Nonflow exergy $\phi$ is always $\ge 0$, but flow exergy $\psi$ can be negative when $P < P_0$ (for example, vacuum lines or sub-atmospheric steam condensers).
8. **Equating turbine isentropic efficiency $\eta_T$ with Second-Law efficiency $\eta_{II}$:** $\eta_T$ uses isentropic exit state $2s$, while $\eta_{II}$ uses actual exit state $2a$ ($\eta_{II} = (h_1 - h_{2a})/(\psi_1 - \psi_{2a}) > \eta_T$).
9. **Assuming heat exergy always flows in the same direction as heat:** Above $T_0$, heat and heat exergy move together; below $T_0$ (refrigeration spaces), $1 - T_0/T < 0$, so heat leaving a cold space transfers exergy *into* the cold space.
10. **Mixing boundary temperature $T_b$ with ambient temperature $T_0$ in $X_{\text{destroyed}}$:** Drawing the boundary on a hot wall ($T_b > T_0$) gives only *internal* destruction; drawing the extended boundary at $T_0$ sets $X_{\text{heat,env}} = 0$ and gives *total* destruction.
11. **Using $\psi$ instead of $\phi$ for stored mass in unsteady tank charging:** Mass crossing the inlet/exit port carries flow exergy $\psi$, while mass sitting inside the tank carries nonflow exergy $\phi$.
12. **Forgetting unit conversion on $P_0 \Delta V$ in English units:** In SI, $1\ \text{kPa}\cdot\text{m}^3 = 1\ \text{kJ}$ directly. In English units, $\text{psia}\cdot\text{ft}^3$ must be multiplied by $144/778.17$ ($0.18505\ \text{Btu}/(\text{psia}\cdot\text{ft}^3)$) before adding to $\text{Btu}$.

---

## Appendix C. Source index

### Çengel & Boles (2015), *Thermodynamics: An Engineering Approach*, 8th ed.

| Chapter & Section | Book pp. (PDF pp.) | Topic | Mapped to pack section |
|---|---|---|---|
| Ch. 8 §8-1 | 421–425 (448–452) | Dead state, exergy of KE, PE, and heat; Examples 8-1, 8-2 | Section 1 (Worked Examples 1–2) |
| Ch. 8 §8-2 | 425–430 (452–457) | Surroundings work, reversible work, irreversibility; Examples 8-3, 8-4, 8-5 | Section 2 (Worked Examples 3–4; Ex. 8-4 already worked in [[Entropy]]) |
| Ch. 8 §8-3 | 430–433 (457–460) | Second-Law efficiency $\eta_{II}$; Example 8-6 | Section 3 (Worked Example 5) |
| Ch. 8 §8-4 | 433–438 (460–465) | Nonflow exergy $\phi$ and flow exergy $\psi$; Examples 8-7, 8-8 | Section 4 (Worked Examples 6–7) |
| Ch. 8 §8-5 | 438–440 (465–467) | Exergy transfer by heat, work, and mass | Section 5.1 |
| Ch. 8 §8-6 | 440–443 (467–470) | Decrease of Exergy Principle, Gouy-Stodola theorem | Section 5.2 |
| Ch. 8 §8-7 | 443–453 (470–480) | Exergy balance for closed systems; Examples 8-9 to 8-14 | Sections 5.2, 6 (Worked Examples 8–11; Ex. 8-9 derivation folded into §6.1; Ex. 8-14 similar to Ex. 8-13) |
| Ch. 8 §8-8 | 454–463 (481–490) | Exergy balance for control volumes, steady-flow $\eta_{II}$, unsteady charging; Examples 8-15 to 8-17 | Sections 3.2, 7 (Worked Examples 12–14) |
| Ch. 8 Topic of Special Interest & Problems | 463–484 (490–511) | Second-Law aspects of daily life and chapter problems | Not used (conceptual essays and end-of-chapter problem bank) |

### Sta. Maria and prerequisite packs

| Source & page | Topic | Mapped to pack section |
|---|---|---|
| Hipolito B. Sta. Maria, *Thermodynamics*, Ch. 5, p. 82 (PDF p. 44) | Available energy and unavailable energy definitions | Section 1.1, Appendix B |
| [[Entropy]] §8 | Initial overview of dead state, Gouy-Stodola, and Ex. 8-4 | Cross-linked in Assumed background and Sections 1, 2, 5, 6 |
| [[First Law for Open Systems (Control Volumes)]] §§2–5 | Flow work $Pv$, SFEE, steady-flow devices, unsteady charging | Cross-linked in Sections 4.2, 7.1–7.3 |

### Figure manifest (`.webp` assets in `Images/`)

| Figure file | Section | Content & data basis |
|---|---|---|
| `exergy-01-dead-state-work-potential.webp` | Section 1.2 | Carnot work-potential curve $(1 - T_0/T)$ at $T_0 = 298.15\ \text{K}$ and $T$–$S$ available vs. unavailable heat areas |
| `exergy-02-surroundings-work-irreversibility.webp` | Section 2.2 | Piston-cylinder $W_b, W_{\text{surr}}, W_u$ schematic and work-producing vs. work-consuming irreversibility bars |
| `exergy-03-second-law-efficiency-comparison.webp` | Section 3.2 | Two $30\%$ heat engines ($\eta_{II} = 60\%$ vs. $42.9\%$) and electric heater vs. heat pump $\eta_{II}$ vs. $T_0$ |
| `exergy-04-nonflow-vs-flow-exergy.webp` | Section 4.3 | $\phi$ vs. $\psi = \phi + (P - P_0)v$ diagram and ideal-gas isothermal $\phi/(RT_0)$ vs. $\psi/(RT_0)$ curve |
| `exergy-05-exergy-transfer-and-gouy-stodola.webp` | Section 5.2 | Heat, work, and mass exergy transfers, $X_{\text{destroyed}} = T_0 S_{\text{gen}}$, and extended boundary at $T_0$ |
| `exergy-06-closed-system-exergy-balance.webp` | Section 6.1 | Closed-system exergy waterfall for Example 9 steam expansion ($X_1 = 35.04\ \text{kJ}$) |
| `exergy-07-turbine-and-cv-exergy-flow.webp` | Section 7.2 | Steady-flow Grassmann bar diagram for Example 12 steam turbine ($\dot{m}\psi_1 = 9904\ \text{kW}$) |

[^avail-term]: Older American textbooks (such as Keenan, Van Wylen, and Sonntag) and Philippine board reviewers use **availability** for exergy and **available energy** for the Carnot work potential of heat. Modern editions of Çengel and Boles (6th–9th ed.) and Moran and Shapiro standardize on **exergy** ($X$, $\phi$, $\psi$).
[^ex802-round]: Çengel Example 8-2 (p. 425) rounds $\eta_{\text{th,rev}} = 0.7315$ to $0.732$ before multiplying by $3000\ \text{Btu/s}$, which gives $2196\ \text{Btu/s}$; the unrounded value is $2194.5\ \text{Btu/s}$.
[^ex815-typo]: Çengel Example 8-15 (p. 459, part d) prints $\dot{X}_{\text{destroyed}} = 5072 - 4306 = 776\ \text{kW}$, which is a subtraction misprint; $5072.2 - 4306.4 = 765.8\ \text{kW}$ ($\approx 766\ \text{kW}$), confirmed identically by $T_0\dot{S}_{\text{gen}} = (298)(2.5699) = 765.8\ \text{kW}$.
[^ex816-typo]: Çengel Example 8-16 (p. 460) prints two typographical slips in the problem setup: $s_3 = 0.08174\ \text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$ (then correctly substitutes $0.18174$ on p. 461) and $(310 + \dot{m}_2)$ instead of $(300 + \dot{m}_2)$ in the energy balance line (while solving with the correct $300$ to obtain $\dot{m}_2 = 22.7\ \text{lbm/min}$).
