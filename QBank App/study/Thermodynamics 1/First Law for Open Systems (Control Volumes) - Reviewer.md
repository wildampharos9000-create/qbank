---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "First law & energy analysis"
drill: thermo1-first-law-for-open-systems-control
board-subject: PIPE
tags:
  - thermodynamics-1
  - first-law
  - open-systems
  - steady-flow
  - reviewer
---

# First Law for Open Systems (Control Volumes) - Reviewer

> [!abstract] What this lesson asks for
> - Apply continuity to find $\dot{m}$, $\dot{\mathcal{V}}$, and velocity for liquids and gases.
> - Compute flow work ($Pv$), enthalpy ($h = u + Pv$), and total flowing energy ($\theta$).
> - Solve steady-flow devices: nozzles, diffusers, turbines, compressors, throttling valves, mixing chambers, heat exchangers, and heated ducts.
> - Balance mass and energy for uniform-flow unsteady tank charging and discharging.

Full treatment, derivations, and every worked step: [[First Law for Open Systems (Control Volumes)]].

## 1. Terms

- **Control volume:** Open region where mass crosses the boundary at inlets and outlets.
- **Mass and volume flow rates ($\dot{m}, \dot{\mathcal{V}}$):** Mass or volume per unit time; $\dot{\mathcal{V}}$ avoids confusion with heat transfer $Q$.
- **Average velocity ($V$):** Uniform speed across area $A_c$ giving the same flow rate as the actual velocity profile.
- **Steady flow:** Properties at any fixed point inside the control volume do not change with time ($dm_{\text{CV}}/dt = 0$, $dE_{\text{CV}}/dt = 0$).
- **Flow work ($Pv$):** Work required to push a fluid element across a control surface against local pressure. Stationary fluid inside a tank has zero flow work.
- **Enthalpy ($h = u + Pv$):** Sum of internal energy and flow work carried by a flowing stream; replaces $u$ so $W$ counts shaft and electrical work only.
- **Total flowing energy ($\theta$):** Unit-mass energy crossing a boundary, $\theta = h + V^2/2 + gz$.
- **Nozzle and diffuser:** Ducts trading pressure and velocity with $\dot{W} = 0$. Subsonic nozzles converge ($V_2 > V_1$, $P_2 < P_1$); subsonic diffusers diverge ($V_2 < V_1$, $P_2 > P_1$). Supersonic shapes reverse.
- **Turbine, compressor, pump, fan:** Turbines produce shaft work; fans (low-$\Delta P$ gas), compressors (high-$\Delta P$ gas), and pumps (liquid) consume work.
- **Throttling valve:** Flow restriction giving a sharp pressure drop with $\dot{W} = 0$ and $\dot{Q} \approx 0$. Isenthalpic ($h_2 = h_1$), never isentropic ($s_2 > s_1$).
- **Mixing chamber and heat exchanger:** Mixing chambers combine streams at a common pressure; heat exchangers transfer heat across a wall without mixing.
- **Uniform-flow process:** Unsteady idealization with spatially uniform tank properties at each instant and constant stream states across ports.

![[1.6-01-mass-conservation-continuity.png|420]]
*Velocity profile versus average velocity (left) and steady-flow air compressor showing conserved mass flow with lower exit volume flow (right). Çengel Figs. 5-3, 5-4, 5-9.*

> [!tip] Quick fact Liquid water: $\rho \approx 1000\ \text{kg/m}^3 = 1.0\ \text{kg/L}$ ($\dot{\mathcal{V}}$ in L/s equals $\dot{m}$ in kg/s). $1\ \text{US gal} = 3.7854\ \text{L}$; $1\ \text{hp} = 0.7457\ \text{kW}$.

## 2. Formulas

Symbols: $\dot{m}$ (kg/s or lbm/s), $\dot{\mathcal{V}}$ ($\text{m}^3$/s or $\text{ft}^3$/s), $V$ (m/s or ft/s), $A_c$ ($\text{m}^2$ or $\text{ft}^2$), $P$ (kPa or psia), $v = 1/\rho$ ($\text{m}^3$/kg or $\text{ft}^3$/lbm), $u, h$ (kJ/kg or Btu/lbm), $z$ (m or ft), $\dot{Q}, \dot{W}$ (kW or Btu/s).

### Continuity and flow energy

$$\dot{m} = \rho\dot{\mathcal{V}} = \frac{\dot{\mathcal{V}}}{v} = \rho V A_c = \frac{V A_c}{v}, \qquad \sum_{\text{in}}\dot{m} - \sum_{\text{out}}\dot{m} = \frac{dm_{\text{CV}}}{dt}$$

Steady single stream: $\rho_1 V_1 A_1 = \rho_2 V_2 A_2$. Liquids only: $V_1 A_1 = V_2 A_2$.

$$w_{\text{flow}} = Pv, \qquad h = u + Pv, \qquad \theta = h + \frac{V^2}{2} + gz, \qquad \dot{E}_{\text{mass}} = \dot{m}\theta$$

![[1.6-02-flow-work-and-theta.png|420]]
*Flow work pushing a fluid element into a control volume (left) and nonflowing $e$ versus flowing $\theta$ (right). Çengel Figs. 5-12, 5-15.*

### Steady-Flow Energy Equation (SFEE)

$$\dot{Q} - \dot{W} = \sum_{\text{out}}\dot{m}\left(h + \frac{V^2}{2} + gz\right) - \sum_{\text{in}}\dot{m}\left(h + \frac{V^2}{2} + gz\right)$$

Single stream ($\dot{Q} = \dot{Q}_{\text{in}} - \dot{Q}_{\text{out}}$, $\dot{W} = \dot{W}_{\text{out}} - \dot{W}_{\text{in}}$):

$$q - w = (h_2 - h_1) + \frac{V_2^2 - V_1^2}{2C} + \frac{g(z_2 - z_1)}{C}$$

Board stream form (all positive as drawn): $PE_1 + KE_1 + H_1 + Q = PE_2 + KE_2 + H_2 + W$.

Conversion factor $C$: $1000\ \text{m}^2/\text{s}^2$ per kJ/kg (SI, $g = 9.81\ \text{m/s}^2$); $25{,}037\ \text{ft}^2/\text{s}^2$ per Btu/lbm for KE and $g/g_c$ divided by $778.17\ \text{ft}\cdot\text{lbf/Btu}$ for PE (English).

![[1.6-03-sfee-control-volume.png|420]]
*Steady-flow control volume under textbook sign convention ($\dot{Q}{\text{net,in}} > 0$, $\dot{W}{\text{net,out}} > 0$). Çengel §5-3.*

### Steady-flow devices

| Device | Working SFEE |
| :---- | :---- |
| Nozzle / Diffuser | $h_1 + \frac{V_1^2}{2C} = h_2 + \frac{V_2^2}{2C} + q_{\text{out}}$ |
| Turbine (adiabatic) | $\dot{W}_{\text{out}} = \dot{m}(h_1 - h_2)$ |
| Compressor / Pump | $\dot{W}_{\text{in}} = \dot{m}(h_2 - h_1) + \dot{Q}_{\text{out}}$ (pump: $\Delta h \approx v\Delta P$) |
| Throttling valve | $h_2 = h_1$ (wet: $x_2 = \frac{h_1 - h_{f2}}{h_{fg2}}$; ideal gas: $T_2 = T_1$) |
| Mixing chamber | $\dot{m}_1 + \dot{m}_2 = \dot{m}_3$, $\dot{m}_1 h_1 + \dot{m}_2 h_2 = \dot{m}_3 h_3$ |
| Heat exchanger (full) | $\dot{m}_A(h_{A2} - h_{A1}) = \dot{m}_B(h_{B1} - h_{B2})$ ($\dot{Q}_{\text{CV}} = 0$) |
| Pipe / Duct | $\dot{Q}_{\text{net}} + \dot{W}_{\text{net,in}} = \dot{m}(h_2 - h_1)$ (gas: $c_p\Delta T$) |

![[1.6-04-nozzle-diffuser-turbomachinery.png|420]]
*Subsonic nozzle and diffuser (top) alongside adiabatic turbine and compressor/pump control volumes (bottom). Çengel §5-4.1, §5-4.2.*

![[1.6-05-throttling-mixing-hx.png|420]]
*Throttling valve enthalpy balance (left) and heat exchanger control-volume choices (right). Çengel Figs. 5-34, 5-39.*

### Uniform-flow unsteady processes

$$m_i - m_e = m_2 - m_1, \qquad Q - W = \sum_{\text{out}}m_e h_e - \sum_{\text{in}}m_i h_i + (m_2 u_2 - m_1 u_1)_{\text{CV}}$$

Adiabatic evacuated rigid tank charging ($Q = W = m_1 = m_e = 0$): $u_2 = h_i$; ideal gas: $T_2 = kT_i$.

![[1.6-06-unsteady-tank-charging.png|420]]
*Adiabatic charging of an evacuated tank (left) and constant-temperature heated discharge (right). Çengel Figs. 5-50, 5-52.*

## 3. Worked answers

**1. Hose nozzle (Ex. 5-1).** Given: $10\ \text{gal}$ in $50\ \text{s}$, $D_e = 0.8\ \text{cm}$, $\rho = 1\ \text{kg/L}$. $$\dot{\mathcal{V}} = (10/50)(3.7854) = \boxed{0.757\ \text{L/s}}, \quad \dot{m} = \boxed{0.757\ \text{kg/s}}$$ $$V_e = \frac{0.7571\times10^{-3}\ \text{m}^3/\text{s}}{\pi(0.004\ \text{m})^2} = \boxed{15.1\ \text{m/s}}$$

**2. Air diffuser (Ex. 5-4).** Given: $283\ \text{K}$, $80\ \text{kPa}$, $V_1 = 200\ \text{m/s}$, $A_1 = 0.4\ \text{m}^2$, $V_2 \approx 0$. $$v_1 = \frac{0.287(283)}{80} = 1.0153\ \text{m}^3/\text{kg}, \quad \dot{m} = \frac{200(0.4)}{1.0153} = \boxed{78.8\ \text{kg/s}}$$ $$h_2 = 283.14 + \frac{200^2}{2000} = 303.14\ \text{kJ/kg} \xrightarrow{\text{A-17}} T_2 = \boxed{302.9\ \text{K}}$$

**3. Steam nozzle (Ex. 5-5).** Given: $250\ \text{psia}, 700^\circ\text{F}$ ($v_1 = 2.6883$, $h_1 = 1371.4$), $A_1 = 0.2\ \text{ft}^2$, $\dot{m} = 10\ \text{lbm/s}$, $V_2 = 900\ \text{ft/s}$, $q_{\text{out}} = 1.2\ \text{Btu/lbm}$, $P_2 = 200\ \text{psia}$. $$V_1 = \frac{10(2.6883)}{0.2} = \boxed{134.4\ \text{ft/s}}, \quad h_2 = 1371.4 - 1.2 - \frac{900^2 - 134.41^2}{2(25{,}037)} = 1354.38\ \text{Btu/lbm}$$ $$T_2 = 600 + \frac{1354.38 - 1322.3}{1374.1 - 1322.3}(100) = \boxed{661.9^\circ\text{F}}$$ *Footnote: Çengel rounds $h_2$ to $1354.4\ \text{Btu/lbm}$ and prints $662.0^\circ\text{F}$.*

**4. Cooled compressor (Ex. 5-6).** Given: $\dot{m} = 0.02\ \text{kg/s}$, $h_1 = 280.13$, $h_2 = 400.98$, $q_{\text{out}} = 16\ \text{kJ/kg}$. $$\dot{W}_{\text{in}} = 0.02(16 + 400.98 - 280.13) = \boxed{2.74\ \text{kW}}$$

**5. Steam turbine (Ex. 5-7).** Given: $\dot{W}_{\text{out}} = 5000\ \text{kW}$, $h_1 = 3248.4$, $h_2 = 225.94 + 0.90(2372.3) = 2361.01\ \text{kJ/kg}$, $V_1 = 50$, $V_2 = 180\ \text{m/s}$, $z_1 = 10$, $z_2 = 6\ \text{m}$. $$\Delta\text{ke} = \frac{180^2 - 50^2}{2000} = 14.95\ \text{kJ/kg}, \quad \Delta\text{pe} = \frac{9.81(6-10)}{1000} = -0.04\ \text{kJ/kg}$$ $$w_{\text{out}} = 3248.4 - 2361.01 - 14.95 + 0.04 = \boxed{872.48\ \text{kJ/kg}}, \quad \dot{m} = \frac{5000}{872.48} = \boxed{5.73\ \text{kg/s}}$$

**6. R-134a throttle (Ex. 5-8).** Given: $h_1 = h_f(0.8\ \text{MPa}) = 95.48\ \text{kJ/kg}$, $T_1 = 31.31^\circ\text{C}$; at $0.12\ \text{MPa}$: $h_f = 22.47, h_g = 236.99, T_{\text{sat}} = -22.32^\circ\text{C}$. $$x_2 = \frac{95.48 - 22.47}{236.99 - 22.47} = \boxed{0.340}, \quad \Delta T = -22.32 - 31.31 = \boxed{-53.63^\circ\text{C}}$$

**7. Shower mixer (Ex. 5-9) and condenser (Ex. 5-10).** $$y = \frac{\dot{m}_1}{\dot{m}_2} = \frac{78.02 - 18.07}{107.99 - 78.02} = \boxed{2.00}$$ $$\dot{m}_w = \frac{6(303.87 - 100.88)}{104.83 - 62.982} = \boxed{29.1\ \text{kg/min}}, \quad \dot{Q}_{w,\text{in}} = 29.10(104.83 - 62.982) = \boxed{1218\ \text{kJ/min}\ (20.3\ \text{kW})}$$

**8. Evacuated tank charging (Ex. 5-12) and constant-$T$ discharge (Ex. 5-13).** $$u_2 = h_i = 3051.6\ \text{kJ/kg} \xrightarrow{\text{1 MPa, A-6}} T_2 = 400 + \frac{3051.6 - 2957.9}{3125.0 - 2957.9}(100) = \boxed{456.1^\circ\text{C}}$$ $$m_1 = 41.81\ \text{kg}, \quad m_2 = 13.94\ \text{kg}, \quad m_e = 27.87\ \text{kg}$$ $$W_{e,\text{in}} = 27.87(400.98) + 13.94(286.16) - 41.81(286.16) = \boxed{3201\ \text{kJ}\ (0.889\ \text{kWh})}$$ *Footnote: Ideal-gas shortcut $m_e R T$ gives $3200\ \text{kJ}$; the $0.6\ \text{kJ}$ gap comes from Table A-17 rounding.*

## 4. Traps

- **Volume conservation for gases:** Continuity conserves $\dot{m}$, never $\dot{\mathcal{V}}$. Only liquids obey $V_1 A_1 = V_2 A_2$.
- **Missing $1000$ or $25{,}037$:** $V^2/2$ in $\text{m}^2/\text{s}^2$ equals J/kg, not kJ/kg (a $1000\times$ error).
- **Specific versus rate units:** Always multiply $\Delta h$ (kJ/kg) by $\dot{m}$ (kg/s) to get kW.
- **Using $c_v$ in open systems:** Flowing ideal gases change enthalpy, so use $\Delta h = c_p\Delta T$.
- **Sign errors on $\dot{Q}$ and $\dot{W}$:** Writing $\dot{E}_{\text{in}} = \dot{E}_{\text{out}}$ avoids double-negative slips on heat loss and compressor input.
- **Throttling misconceptions:** Constant $h$, never constant $s$ ($s_2 > s_1$). Two-phase fluids cool sharply; only ideal gases stay isothermal.
- **Double-counting $\dot{Q}$ in heat exchangers:** Over the whole insulated shell, heat stays internal ($\dot{Q}_{\text{CV}} = 0$).
- **Compressed-liquid lookup:** Approximate enthalpy by $h_f(T)$, not $h_f(P)$.
- **Swapping $u$ and $h$ in tanks:** Fluid crossing the valve carries $h$; fluid stored in the tank holds $u$.
- **Assuming $T_2 = T_i$ in tank charging:** Flow work converts to internal energy, so an evacuated insulated ideal-gas tank heats to $T_2 = kT_i$.
- **Gauge pressure or Celsius in $v = RT/P$:** Always use absolute pressure and Kelvin (or Rankine).
- **Dropping non-zero $V_1$ in nozzles:** Check $(V_1/V_2)^2$ before neglecting inlet velocity.
