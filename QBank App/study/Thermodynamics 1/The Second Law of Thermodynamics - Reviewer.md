---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Second law, entropy & availability"
drill: thermo1-the-second-law-of-thermodynamics
board-subject: PIPE
tags:
  - thermodynamics-1
  - second-law
  - carnot-cycle
  - heat-engines
  - reviewer
---

# The Second Law of Thermodynamics - Reviewer

> [!abstract] What this lesson asks for
> - Identify valid process directions, thermal energy reservoirs (sources and sinks), and entropy changes of isolated systems.
> - Solve heat engine net work, thermal efficiency ($\eta_{\text{th}}$), and fuel consumption rate ($\dot{m}_{\text{fuel}}$).
> - Compute refrigerator and heat pump COPs, apply $\text{COP}_{\text{HP}} = \text{COP}_R + 1$, and convert $\text{TR}$ and $\text{EER}$.
> - State and distinguish Kelvin–Planck vs. Clausius statements, PMM1 vs. PMM2, and internal, external, and total reversibility.
> - Compute Carnot limits ($\eta_{\text{th,rev}}$, $\text{COP}_{R,\text{rev}}$, $\text{COP}_{\text{HP,rev}}$), test feasibility claims, and find second-law efficiency ($\eta_{II}$).
> - Solve ideal-gas Carnot volume-ratio cycles and two Carnot engines operating in series.

Full treatment, derivations, and all worked steps: [[The Second Law of Thermodynamics]].

## 1. Terms

- **Second Law of Thermodynamics:** Requires both energy conservation (First Law) and valid process direction; defines energy quality and cycle limits.
- **Entropy ($S$):** Detects second-law violations and lost work potential. Isolated system: $\Delta S_{\text{isolated}} \ge 0$ (0 reversible, $>0$ actual).
- **Thermal energy reservoir:** Large isothermal body ($mc$ large) that supplies or absorbs finite heat without changing temperature. A **source** supplies heat ($Q_H$ at $T_H$); a **sink** absorbs waste heat ($Q_L$ at $T_L$).
- **Heat engine:** Cyclic device that receives $Q_H$ from a source, converts part into net work $W_{\text{net,out}}$, and rejects $Q_L > 0$ to a sink.
- **Kelvin–Planck statement:** No cyclic device can receive heat from a single reservoir and produce a net amount of work. No heat engine can reach $100\%$ efficiency.
- **Refrigerator and heat pump:** Reversed cyclic devices driven by work input $W_{\text{net,in}}$ to move heat from $T_L$ to $T_H$. A refrigerator keeps $T_L$ cold (desired $Q_L$); a heat pump keeps $T_H$ warm (desired $Q_H$).
- **Clausius statement:** No cyclic device can transfer heat from a colder body to a warmer body without external work input. Logically equivalent to Kelvin–Planck.
- **Perpetual-motion machines (PMM1 and PMM2):** **PMM1** violates the First Law by creating energy from nothing. **PMM2** conserves energy but violates the Second Law (single-reservoir $100\%$ engine or work-free refrigerator).
- **Reversibility and irreversibilities:** A **reversible process** leaves no trace on the surroundings upon reversal. Irreversibilities: friction, unrestrained expansion, finite-$\Delta T$ heat transfer, mixing, electrical resistance, inelastic deformation, and chemical reactions.
- **Internal, external, and total reversibility:** **Internal:** none inside the boundary. **External:** none outside ($\Delta T \to 0$). **Total:** both.
- **Carnot cycle:** Totally reversible cycle of two isothermal steps ($T_H, T_L$) and two isentropic steps. All reversible cycles between the same $T_H$ and $T_L$ share the same efficiency (Carnot principles).
- **Thermodynamic (Kelvin) temperature scale:** Absolute temperature scale defined independent of any working fluid via $(Q_H/Q_L)_{\text{rev}} = T_H/T_L$.

![[1.7-01-second-law-directionality-reservoirs.png|420]]
*Spontaneous heat flow direction (left) and thermal energy source/sink reservoir model (right). Çengel Ch. 6, Figs. 6-1 to 6-7.*

> [!tip] Quick fact Typical efficiencies: $\sim 25\%$ (gasoline), $\le 40\%$ (diesel/gas turbine), $\le 60\%$ (combined cycle). Lowering $T_L$ by $1\ \text{K}$ raises $\eta_{\text{th,rev}}$ more than raising $T_H$ by $1\ \text{K}$.

## 2. Formulas

Symbols: $Q_H, Q_L, W$ positive heat and work magnitudes ($\text{kJ}$ or $\text{Btu}$; rate form $\text{kW}$ or $\text{Btu/h}$); $T_H, T_L$ **absolute** temperatures ($\text{K}$ or ${}^\circ\text{R}$); $\dot{m}_{\text{fuel}}$ fuel flow ($\text{kg/s}$ or $\text{lbm/h}$); $\text{HV}$ heating value ($\text{kJ/kg}$ or $\text{Btu/lbm}$); $V$ volume ($\text{m}^3$); $k = c_p/c_v$.

### Heat engines and fuel rate

$$W_{\text{net,out}} = W_{\text{out}} - W_{\text{in}} = Q_H - Q_L, \qquad \eta_{\text{th}} = \frac{W_{\text{net,out}}}{Q_H} = 1 - \frac{Q_L}{Q_H}$$

$$\dot{Q}_H = \frac{\dot{W}_{\text{net,out}}}{\eta_{\text{th}}}, \qquad \dot{m}_{\text{fuel}} = \frac{\dot{Q}_H}{\text{HV}}$$

![[1.7-02-heat-engine-kelvin-planck.png|420]]
*Two-reservoir heat engine (left) and impossible single-reservoir engine violating Kelvin–Planck (right). Çengel Figs. 6-13, 6-18.*

### Refrigerators and heat pumps

$$W_{\text{net,in}} = Q_H - Q_L, \qquad \text{COP}_R = \frac{Q_L}{W_{\text{net,in}}} = \frac{1}{Q_H/Q_L - 1}, \qquad \text{COP}_{\text{HP}} = \frac{Q_H}{W_{\text{net,in}}} = \frac{1}{1 - Q_L/Q_H}$$

$$\text{COP}_{\text{HP}} = \text{COP}_R + 1 \quad \text{(same cycle and temperatures)}$$

Board unit conversions: $1\ \text{TR} = 3.517\ \text{kW} = 211\ \text{kJ/min} = 12{,}000\ \text{Btu/h}$; $\text{EER} = 3.412,\text{COP}_R$; $1\ \text{hp} = 2545\ \text{Btu/h} = 0.7457\ \text{kW}$.

![[1.7-03-refrigerator-heat-pump-clausius.png|420]]
*Refrigerator (left), heat pump (center), and impossible work-free Clausius violation (right). Çengel Figs. 6-20, 6-21, 6-25.*

![[1.7-04-pmm-and-irreversibilities.png|420]]
*PMM1 vs. PMM2 schematics (left) and totally reversible $dT \to 0$ vs. externally irreversible finite $\Delta T$ heat transfer (right). Çengel Figs. 6-27, 6-28, 6-35.*

### Carnot limits, feasibility, and second-law efficiency

$$\left(\frac{Q_H}{Q_L}\right)_{\text{rev}} = \frac{T_H}{T_L}, \qquad \eta_{\text{th,rev}} = 1 - \frac{T_L}{T_H} = \frac{T_H - T_L}{T_H}$$

$$\text{COP}_{R,\text{rev}} = \frac{T_L}{T_H - T_L} = \frac{1}{T_H/T_L - 1}, \qquad \text{COP}_{\text{HP,rev}} = \frac{T_H}{T_H - T_L} = \frac{1}{1 - T_L/T_H}$$

$$\eta_{II} = \frac{\eta_{\text{th}}}{\eta_{\text{th,rev}}} \quad (\text{HE}), \qquad \eta_{II} = \frac{\text{COP}}{\text{COP}_{\text{rev}}} \quad (\text{R/HP})$$

Feasibility at fixed $(T_H, T_L)$: actual $<$ rev (possible), $=$ rev (Carnot), $>$ rev (**impossible**, PMM2). $T(\text{K}) = t({}^\circ\text{C}) + 273.15$ (often $+273$); $T({}^\circ\text{R}) = t({}^\circ\text{F}) + 460$.

![[1.7-05-carnot-cycle-pv-ts-scale.png|420]]
*Carnot cycle on $P$-$V$ and $T$-$s$ diagrams ($T_H = 900\ \text{K}$, $T_L = 450\ \text{K}$, air $k = 1.4$). Clockwise for engine, counterclockwise for reversed cycle.*

### Ideal-gas Carnot volume cycle and series engines

Isothermal expansion $1 \to 2$ ($T_H$), isentropic expansion $2 \to 3$, isothermal compression $3 \to 4$ ($T_L$), isentropic compression $4 \to 1$:

$$\frac{V_2}{V_1} = \frac{V_3}{V_4}, \qquad \eta_{\text{th,rev}} = 1 - \left(\frac{V_2}{V_3}\right)^{k-1} = 1 - \left(\frac{V_1}{V_4}\right)^{k-1}$$

Two Carnot engines A and B in series ($T_1 > T_2 > T_3$):

$$T_2 = \sqrt{T_1 T_3} \quad (\text{equal }\eta_A = \eta_B), \qquad T_2 = \frac{T_1 + T_3}{2} \quad (\text{equal }W_A = W_B), \qquad \eta_{\text{total}} = 1 - \frac{T_3}{T_1}$$

![[1.7-06-carnot-limits-energy-quality.png|420]]
*Carnot efficiency vs. source temperature $T_H$ at $T_L = 303\ \text{K}$ (left) and Carnot COPs vs. cold temperature $T_L$ at $T_H = 300\ \text{K}$ (right).*

## 3. Worked answers

**1. Heat engine efficiency (Çengel Ex. 6-1).** Given: $\dot{Q}_H = 80\ \text{MW}$, $\dot{Q}L = 50\ \text{MW}$. $$\dot{W}{\text{net,out}} = 80\ \text{MW} - 50\ \text{MW} = \boxed{30\ \text{MW}}$$ $$\eta_{\text{th}} = \frac{30\ \text{MW}}{80\ \text{MW}} = 0.375 = \boxed{37.5\%}$$

**2. Car fuel consumption rate (Çengel Ex. 6-2).** Given: $\dot{W}_{\text{net,out}} = 65\ \text{hp}$, $\eta_{\text{th}} = 0.24$, $\text{HV} = 19{,}000\ \text{Btu/lbm}$. $$\dot{Q}_H = \frac{65\ \text{hp}}{0.24} \times 2545\ \frac{\text{Btu/h}}{\text{hp}} = 689{,}271\ \text{Btu/h}$$ $$\dot{m}_{\text{fuel}} = \frac{689{,}271\ \text{Btu/h}}{19{,}000\ \text{Btu/lbm}} = \boxed{36.3\ \text{lbm/h}}$$

**3. Refrigerator COP and heat rejection (Çengel Ex. 6-3).** Given: $\dot{Q}_L = 360\ \text{kJ/min}$, $\dot{W}_{\text{net,in}} = 2\ \text{kW}$. $$\dot{W}_{\text{net,in}} = (2\ \text{kW})(60\ \text{s/min}) = 120\ \text{kJ/min}$$ $$\text{COP}_R = \frac{360\ \text{kJ/min}}{120\ \text{kJ/min}} = \boxed{3.00}$$ $$\dot{Q}_H = 360\ \text{kJ/min} + 120\ \text{kJ/min} = \boxed{480\ \text{kJ/min}\ (8.00\ \text{kW})}$$

**4. Heat pump power and outdoor heat (Çengel Ex. 6-4).** Given: $\dot{Q}_H = 80{,}000\ \text{kJ/h}$, $\text{COP}_{\text{HP}} = 2.5$. $$\dot{W}_{\text{net,in}} = \frac{80{,}000\ \text{kJ/h}}{2.5} = 32{,}000\ \text{kJ/h} = \frac{32{,}000}{3600}\ \text{kW} = \boxed{8.89\ \text{kW}}$$ $$\dot{Q}_L = 80{,}000\ \text{kJ/h} - 32{,}000\ \text{kJ/h} = \boxed{48{,}000\ \text{kJ/h}}$$

**5. Carnot heat engine (Çengel Ex. 6-5).** Given: $Q_H = 500\ \text{kJ}$, $t_H = 652{}^\circ\text{C}$, $t_L = 30{}^\circ\text{C}$ ($+273$ offset). $$T_H = 652 + 273 = 925\ \text{K}, \qquad T_L = 30 + 273 = 303\ \text{K}$$ $$\eta_{\text{th,rev}} = 1 - \frac{303\ \text{K}}{925\ \text{K}} = 0.6724 = \boxed{67.2\%}$$ $$Q_L = \left(\frac{303\ \text{K}}{925\ \text{K}}\right)(500\ \text{kJ}) = \boxed{163.8\ \text{kJ}}$$

**6. Ideal-gas Carnot volume cycle.** Given: air ($k = 1.40$), $T_H = 900\ \text{K}$, $V_1 = 0.15\ \text{m}^3$, $V_2 = 0.30\ \text{m}^3$, $V_3 = 1.80\ \text{m}^3$. $$V_4 = (1.80\ \text{m}^3)\left(\frac{0.15\ \text{m}^3}{0.30\ \text{m}^3}\right) = \boxed{0.900\ \text{m}^3}$$ $$T_L = (900\ \text{K})\left(\frac{0.30\ \text{m}^3}{1.80\ \text{m}^3}\right)^{0.40} = \boxed{439.5\ \text{K}}$$ $$\eta_{\text{th,rev}} = 1 - \frac{439.5\ \text{K}}{900\ \text{K}} = \boxed{51.16\%}$$

**7. Two Carnot engines in series.** Given: $T_1 = 1200\ \text{K}$, $T_3 = 450\ \text{K}$, $\dot{Q}_1 = 400\ \text{kW}$. $$\dot{W}_{\text{total}} = (400\ \text{kW})\left(1 - \frac{450\ \text{K}}{1200\ \text{K}}\right) = \boxed{250.0\ \text{kW}}$$

- Equal $\eta_A = \eta_B$: $T_2 = \sqrt{(1200)(450)} = \boxed{734.85\ \text{K}}$, $\eta_A = \eta_B = \boxed{38.76\%}$.
- Equal $\dot{W}_A = \dot{W}_B$: $T_2 = (1200 + 450)/2 = \boxed{825.0\ \text{K}}$, $\eta_A = 31.25\%$, $\eta_B = 45.45\%$, $\dot{W}_A = \dot{W}_B = \boxed{125.0\ \text{kW}}$.

**8. Carnot refrigeration cycle in the saturation dome (Çengel Ex. 6-6).** Given: $m = 0.8\ \text{kg}$ R-134a, $t_H = 20{}^\circ\text{C}$, $t_L = -8{}^\circ\text{C}$, $W_{\text{net,in}} = 15\ \text{kJ}$, $h_{fg@-8{}^\circ\text{C}} = 204.59\ \text{kJ/kg}$, $P_{\text{sat}@20{}^\circ\text{C}} = 572.1\ \text{kPa}$. $$T_H = 293\ \text{K}, \qquad T_L = 265\ \text{K}, \qquad \text{COP}_{R,\text{rev}} = \frac{1}{293/265 - 1} = 9.464$$ $$Q_L = (9.464)(15\ \text{kJ}) = 141.96\ \text{kJ}$$ $$m_{\text{evap}} = \frac{141.96\ \text{kJ}}{204.59\ \text{kJ/kg}} = 0.6939\ \text{kg}, \qquad \frac{m_{\text{evap}}}{m} = \frac{0.6939}{0.8} = \boxed{86.7\%}[^1]$$ $$P_4 = P_{\text{sat}@20{}^\circ\text{C}} = \boxed{572.1\ \text{kPa}}$$

**9. Carnot heat pump minimum power (Çengel Ex. 6-7).** Given: $\dot{Q}_H = 135{,}000\ \text{kJ/h} = 37.50\ \text{kW}$, $t_H = 21{}^\circ\text{C}$, $t_L = -5{}^\circ\text{C}$. $$T_H = 294\ \text{K}, \qquad T_L = 268\ \text{K}, \qquad \text{COP}_{\text{HP,rev}} = \frac{1}{1 - 268/294} = 11.31$$ $$\dot{W}_{\text{net,in,min}} = \frac{37.50\ \text{kW}}{11.31} = \boxed{3.32\ \text{kW}}$$

## 4. Traps

- **Relative temperatures in Carnot formulas:** Never substitute ${}^\circ\text{C}$ or ${}^\circ\text{F}$ into $1 - T_L/T_H$ or $\text{COP}_{\text{rev}}$. Between $300{}^\circ\text{C}$ and $40{}^\circ\text{C}$, true Kelvin gives $45.4\%$; Celsius wrongly gives $86.7\%$.
- **Using $Q_H/Q_L = T_H/T_L$ on real cycles:** Valid only for reversible (Carnot) cycles. For actual cycles, use $Q_H = Q_L + W_{\text{net}}$ with actual $\eta_{\text{th}}$ or $\text{COP}$.
- **Swapping $\text{COP}_R$ and $\text{COP}_{\text{HP}}$:** Refrigerator desired output is $Q_L$; heat pump desired output is $Q_H$. For the same reservoirs, $\text{COP}_{\text{HP}} = \text{COP}_R + 1$.
- **Forgetting the cycle qualifier on Kelvin–Planck:** Isothermal ideal-gas expansion converts $100\%$ of heat to work ($Q=W$) because it is non-cyclic; Kelvin–Planck applies only to cycles.
- **Confusing PMM1 and PMM2:** PMM1 creates energy (First Law). PMM2 balances energy but breaks the Second Law (single-reservoir engine or work-free refrigerator).
- **Unconditional "Carnot is most efficient":** It holds only between the same fixed $T_H$ and $T_L$.
- **Dividing shaft power directly by heating value:** Fuel burn rate uses $\dot{Q}_H = \dot{W}_{\text{net}}/\eta_{\text{th}}$, not $\dot{W}_{\text{net}}$.
- **Geometric vs. arithmetic mean in series engines:** Equal efficiency gives $T_2 = \sqrt{T_1 T_3}$; equal work gives $T_2 = (T_1 + T_3)/2$.
- **Wrong volume ratio in ideal-gas Carnot:** Raise the isentropic ratio ($V_3/V_2$ or $V_4/V_1$) to $k - 1$, never the isothermal ratio ($V_2/V_1$).
- **Mismatched time bases in refrigeration:** Convert $\text{kJ/min}$, $\text{kJ/h}$, and $\text{kW}$ ($\text{kJ/s}$) to one time base before dividing.

[^1]: Unrounded $\text{COP}_{R,\text{rev}} = 9.4643$ gives $86.74\%$ ($86.7\%$); rounding $Q_L = 142\ \text{kJ}$ first gives $86.8\%$ (Çengel Ex. 6-6).
