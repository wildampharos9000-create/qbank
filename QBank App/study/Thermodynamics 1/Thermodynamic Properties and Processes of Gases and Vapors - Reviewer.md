---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Ideal gases & processes"
drill: thermo1-thermodynamic-properties-and
board-subject: PIPE
tags:
  - thermodynamics-1
  - ideal-gas
  - steam-properties
  - reviewer
---

# Thermodynamic Properties and Processes of Gases and Vapors - Reviewer

> [!abstract] What this lesson asks for
> - Convert absolute, gage, and vacuum pressures, absolute temperatures (K and R), density, specific volume, and specific gravity.
> - Solve ideal gas state, tank, and mass-removal problems with $pV = mRT$ and the combined gas law.
> - Compute final state, work, heat, $\Delta U$, and $\Delta H$ for constant-volume, constant-pressure, isothermal, isentropic, and polytropic gas processes.
> - Solve calorimetry mixing balances and entropy changes for constant-$c$ bodies and isothermal heat transfers.
> - Evaluate wet-steam properties ($v, u, h, s$) from quality or moisture, including rigid-vessel and constant-pressure heating.
> - Compute Carnot efficiency and air-standard Otto states, compression ratio, and efficiency.

Full treatment, derivations, and complete worked steps: [[Thermodynamic Properties and Processes of Gases and Vapors]].

## 1. Terms

- **Absolute, gage, and vacuum pressure:** Absolute pressure ($p_{\text{abs}}$) is measured above perfect vacuum; gage ($p_{\text{gage}}$) is above local atmosphere; vacuum ($p_{\text{vac}}$) is below local atmosphere.
- **Density ($\rho$), specific volume ($v$), specific gravity (SG):** $\rho = m/V$, $v = 1/\rho$, and $\text{SG} = \rho/\rho_{\text{water}}$ with $\rho_{\text{water}} = 1000\ \text{kg/m}^3$ ($62.4\ \text{lb/ft}^3$).
- **Flow energy and enthalpy ($h$):** Flow energy is $pv$ per unit mass; enthalpy is $h = u + pv$.
- **Ideal gas constant ($R$):** Gas-specific constant $R = R_u/M$.
- **Specific heats ($c_p, c_v$) and ratio ($k$):** Heat per unit mass per degree at constant pressure or constant volume. For an ideal gas, $c_p > c_v$ by $R$ because constant-pressure heating also supplies expansion work.
- **Quality ($x$) and moisture ($y$):** Vapor mass fraction $x = m_g/(m_f + m_g)$ in a saturated liquid-vapor mixture; liquid mass fraction $y = 1 - x$.
- **Carnot cycle:** Reversible engine cycle of two isotherms ($T_H, T_L$) and two isentropes; sets the upper efficiency limit between two reservoirs.
- **Air-standard Otto cycle:** Isentropic compression (1-2), constant-volume heat addition (2-3), isentropic expansion (3-4), and constant-volume heat rejection (4-1).

![[thermo-01-pressure-scales.png|420]]
*Gage, vacuum, and absolute pressure measured from the atmospheric line.*

> [!tip] Quick fact Standard atmosphere: $101.325\ \text{kPa} = 14.7\ \text{psia} = 760\ \text{mm Hg} = 29.92\ \text{in Hg}$. Air: $R = 0.287\ \text{kJ}/(\text{kg}\cdot\text{K}) = 53.3\ \text{ft}\cdot\text{lb}/(\text{lb}\cdot\text{R})$, $c_p = 1.005\ \text{kJ}/(\text{kg}\cdot\text{K})$ (often $1.0$ in older board keys), $c_v = 0.718\ \text{kJ}/(\text{kg}\cdot\text{K})$, $k = 1.4$. Water: $c_{\text{water}} = 4.187\ \text{kJ}/(\text{kg}\cdot\text{K}) = 1\ \text{Btu}/(\text{lb}\cdot{}^\circ\text{F})$.

## 2. Formulas

Symbols: $p$ absolute pressure (kPa or psf), $V$ volume ($\text{m}^3$ or $\text{ft}^3$), $m$ mass (kg or lb), $T$ absolute temperature (K or R), $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$, $W$ work, $Q$ heat, $U$ internal energy, $H$ enthalpy, $S$ entropy, $r$ compression ratio.

### Pressure, temperature, and ideal gas law

$$p_{\text{abs}} = p_{\text{atm}} + p_{\text{gage}}, \qquad p_{\text{abs}} = p_{\text{atm}} - p_{\text{vac}}, \qquad p = \rho g h = \gamma h$$

$$T(\text{K}) = t({}^\circ\text{C}) + 273\ (273.15), \qquad T(\text{R}) = t({}^\circ\text{F}) + 460, \qquad t({}^\circ\text{F}) = \tfrac{9}{5}t({}^\circ\text{C}) + 32$$

$$pV = mRT, \qquad pv = RT, \qquad R = \frac{R_u}{M}, \qquad \frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$$

### Ideal gas processes and specific heats

![[thermo-02-pv-gas-processes.png|420]]
*The five ideal gas processes drawn from one state on the p-V plane.*

| Process | $p$-$V$-$T$ relation | Work $W = \int p,dV$ | Heat $Q$ |
| :---- | :---- | :---- | :---- |
| Constant volume | $p_1/T_1 = p_2/T_2$ | $0$ | $mc_v\Delta T = \Delta U$ |
| Constant pressure | $V_1/T_1 = V_2/T_2$ | $p(V_2 - V_1) = mR\Delta T$ | $mc_p\Delta T = \Delta H$ |
| Isothermal | $p_1 V_1 = p_2 V_2$ | $p_1 V_1 \ln(V_2/V_1) = p_1 V_1 \ln(p_1/p_2)$ | $Q = W$, $\Delta U = 0$ |
| Isentropic | $p_1 V_1^k = p_2 V_2^k$ | $(p_2 V_2 - p_1 V_1)/(1 - k)$ | $0$ |
| Polytropic | $p_1 V_1^n = p_2 V_2^n$ | $(p_2 V_2 - p_1 V_1)/(1 - n)$ | $mc_n\Delta T$ |

$$\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{n-1} = \left(\frac{p_2}{p_1}\right)^{(n-1)/n} \quad (\text{use } k \text{ for isentropic})$$

$$c_p - c_v = R, \qquad c_v = \frac{R}{k - 1}, \qquad c_p = \frac{kR}{k - 1}, \qquad \Delta U = mc_v\Delta T, \qquad \Delta H = mc_p\Delta T$$

### Calorimetry, entropy, and wet steam

$$m_h c_h (t_h - t_f) = m_c c_c (t_f - t_c), \qquad \Delta S_{\text{iso}} = \frac{Q}{T}, \qquad \Delta S = mc \ln\frac{T_2}{T_1}$$

![[thermo-03-saturation-dome.png|420]]
*Saturation dome showing a wet mixture state between saturated liquid f and saturated vapor g.*

$$h = h_f + x h_{fg}, \qquad v = v_f + x v_{fg}, \qquad u = u_f + x u_{fg}, \qquad s = s_f + x s_{fg}, \qquad x = \frac{v - v_f}{v_{fg}}$$

Rigid vessel ($V = \text{const}$): $W = 0$, $Q = \Delta U$. Constant pressure: $Q = \Delta H$, $W = p\Delta V$.

### Carnot and air-standard Otto cycles

![[thermo-05-carnot-ts.png|420]]
*Carnot cycle on the T-s plane: two isotherms and two isentropes.*

$$e_{\text{Carnot}} = \frac{W}{Q_A} = 1 - \frac{Q_R}{Q_A} = \frac{T_H - T_L}{T_H}$$

![[thermo-04-otto-cycle.png|420]]
*Air-standard Otto cycle on the p-V and T-s planes.*

$$r = \frac{V_1}{V_2} = 1 + \frac{V_D}{V_c}, \qquad V_D = \frac{\pi}{4}D^2 L, \qquad e_{\text{Otto}} = 1 - \frac{1}{r^{k-1}}, \qquad p_2 = p_1 r^k, \qquad T_2 = T_1 r^{k-1}$$

## 3. Worked answers

**1. Air tank at constant temperature (ALCO No. 69)** Given: $V=3\ \text{m}^3$, $p_1=700\ \text{kPa}$, $p_2=180\ \text{kPa}$, $T=301\ \text{K}$, $R=0.287\ \text{kJ}/(\text{kg}\cdot\text{K})$. $m_1 = \dfrac{(700\ \text{kPa})(3\ \text{m}^3)}{(0.287)(301\ \text{K})} = 24.31\ \text{kg}, \quad m_2 = \dfrac{(180\ \text{kPa})(3\ \text{m}^3)}{(0.287)(301\ \text{K})} = 6.25\ \text{kg}$ $\text{Fraction used} = \dfrac{24.31 - 6.25}{24.31} = \dfrac{700 - 180}{700} = \boxed{74.29\%}$

**2. Polytropic air compression (ALCO No. 80)** Given: $pV^{1.4}=C$, $p_1=101.3\ \text{kPa}$, $p_{2,\text{gage}}=405\ \text{kPa}$, $T_1=4+273=277\ \text{K}$. $p_2 = 405 + 101.3 = 506.3\ \text{kPa}$ $T_2 = (277\ \text{K})\left(\dfrac{506.3\ \text{kPa}}{101.3\ \text{kPa}}\right)^{0.4/1.4} = 438.67\ \text{K}$ $t_2 = 438.67 - 273 = \boxed{165.7,{}^\circ\text{C}}$

**3. Constant-pressure heating of ammonia (ALCO No. 65)** Given: $m=22\ \text{kg}$, $M=17\ \text{kg/kmol}$, $p=413\ \text{kPa}$, $T_1=311\ \text{K}$, $T_2=373\ \text{K}$, $Q=2900\ \text{kJ}$. $R = 8.3143/17 = 0.4891\ \text{kJ}/(\text{kg}\cdot\text{K})$ $W = mR(T_2 - T_1) = (22\ \text{kg})(0.4891)(62\ \text{K}) = \boxed{667.1\ \text{kJ}}$[^1] $\Delta U = Q - W = 2900 - 667.1 = \boxed{2232.9\ \text{kJ}}$

**4. Metal specific heat by mixing (ALCO No. 133)** Given: $m_m=0.20\ \text{kg}$ at $100,{}^\circ\text{C}$, $m_w=0.04\ \text{kg}$ at $20,{}^\circ\text{C}$, $c_w=4.19\ \text{kJ}/(\text{kg}\cdot\text{K})$, $t_f=48,{}^\circ\text{C}$. $c_m = \dfrac{(0.04\ \text{kg})(4.19)(48 - 20\ \text{K})}{(0.20\ \text{kg})(100 - 48\ \text{K})} = \boxed{0.451\ \text{kJ}/(\text{kg}\cdot\text{K})}$

**5. Iron in water: equilibrium and entropy (ALCO No. 135)** Given: $30\ \text{kg}$ iron ($c=0.4\ \text{kJ}/(\text{kg}\cdot\text{K})$, $220,{}^\circ\text{C}=493.15\ \text{K}$); $14.33\ \text{kg}$ water ($c=4.187$, $10,{}^\circ\text{C}=283.15\ \text{K}$). $12(220 - t_f) = 60.0(t_f - 10) \implies t_f = \boxed{45.0,{}^\circ\text{C}}$ ($318.15\ \text{K}$) $\Delta S_{\text{Fe}} = 12\ln(318.15/493.15) = -5.26\ \text{kJ/K}, \quad \Delta S_w = 60.0\ln(318.15/283.15) = +6.99\ \text{kJ/K}$ $\Delta S_{\text{net}} = -5.26 + 6.99 = \boxed{+1.73\ \text{kJ/K}}$[^2]

**6. Enthalpy of wet steam (ALCO No. 103)** Given: $p=100\ \text{psi}$, $x=0.97$, $h_f=298.55\ \text{Btu/lb}$, $h_{fg}=889.119\ \text{Btu/lb}$. $h = 298.55 + 0.97(889.119) = \boxed{1161.0\ \text{Btu/lb}}$ ($2700.5\ \text{kJ/kg}$)

**7. Half-liquid, half-vapor steam tank (ALCO No. 111)** Given: $1\ \text{kg}$ water at $1\ \text{MPa}$, $V_f=V_g=0.5V$, $v_f=0.0011273$, $v_g=0.1944\ \text{m}^3/\text{kg}$, $h_f=762.81$, $h_{fg}=2015.3\ \text{kJ/kg}$. $m_f = 0.5V/0.0011273 = 443.54V, \quad m_g = 0.5V/0.1944 = 2.572V$ $x = 2.572/(2.572 + 443.54) = 0.005765\ (0.58\%)$ $h = 762.81 + 0.005765(2015.3) = \boxed{774.4\ \text{kJ/kg}}$[^3]

**8. Air-standard Otto cycle (ALCO Nos. 64 and 84)** **(a)** $r=6$, $p_1=101.3\ \text{kPa}$, $T_1=293\ \text{K}$, $k=1.4$: $p_2 = 101.3(6)^{1.4} = \boxed{1244.6\ \text{kPa}}, \quad T_2 = 293(6)^{0.4} = \boxed{600.0\ \text{K}}$ ($327.0,{}^\circ\text{C}$), $\quad e = 1 - 6^{-0.4} = \boxed{51.16\%}$ **(b)** $D=15\ \text{cm}$, $L=45\ \text{cm}$, $V_c=2000\ \text{cm}^3$: $V_D = \tfrac{\pi}{4}(15\ \text{cm})^2(45\ \text{cm}) = 7952.16\ \text{cm}^3, \quad r = (2000 + 7952.16)/2000 = 4.976$ $e = 1 - (4.976)^{-0.4} = \boxed{47.37\%}$[^4]

## 4. Traps

- **Gage pressure in gas laws:** Convert to absolute before using $pV = mRT$ or $p_1 V_1/T_1 = p_2 V_2/T_2$, then subtract $p_{\text{atm}}$ if gage is asked. A tire at 30 psig heated from $50,{}^\circ\text{F}$ to $75,{}^\circ\text{F}$ at constant volume gives $(44.7)(535/510) - 14.7 = 32.19\ \text{psig}$.
- **Absolute temperatures in ratios:** Gas laws, polytropic relations, Carnot efficiency, and entropy require K or R. Between $157,{}^\circ\text{C}$ and $100,{}^\circ\text{C}$, Carnot efficiency is $(430 - 373)/430 = 13.26\%$, not $36\%$.
- **Quality vs. moisture and volume fraction:** Quality is vapor mass fraction ($x = 1 - y$). Half liquid by volume at 1 MPa is $x = 0.58\%$, not $50\%$.
- **English unit consistency:** Pair kPa with kJ and $\text{lb/ft}^2$ with $\text{ft}\cdot\text{lb}$. Convert $R$ to Btu via $778\ \text{ft}\cdot\text{lb/Btu}$, and divide $\text{ft}\cdot\text{lb/min}$ by $33{,}000$ for hp.
- **Adiabatic means isentropic:** Board gas problems treat "adiabatic" as reversible $pV^k = C$ with cold-air $k = 1.4$.
- **Table and $c_p$ splits:** Older ALCO keys use $c_p = 1.0\ \text{kJ}/(\text{kg}\cdot\text{K})$ and Keenan-Keyes tables; Cengel uses $1.005$ and IAPWS-IF97. Follow the values given in the problem.
- **Rigid vessel vs. constant pressure:** Rigid steam tanks have $W = 0$, so $Q = \Delta U$, not $\Delta H$.
- **Isolated-system entropy:** Sum $\Delta S = mc\ln(T_2/T_1)$ for both bodies; never use $Q/T_{\text{final}}$ for a body whose temperature changes.
- **Latent heat distractors:** Ignore latent heat in calorimetry when no phase change occurs.

[^1]: ALCO No. 65 printed choices (630, 304, 420, 502) omit 667 kJ (665.9 kJ for $M = 17.031$).

[^2]: ALCO No. 135 choice D ($-6.6\ \text{kJ/K}$) computes $-2100/318$ for iron alone instead of summing $mc\ln(T_2/T_1)$ for both bodies.

[^3]: ALCO No. 111 prints $v_{fg} = 0.1944$ but uses it as $v_g$; IAPWS-IF97 gives $774.1\ \text{kJ/kg}$.

[^4]: ALCO No. 84 printed choices (46.2, 44.2, 45.4, 40.3%) omit 47.37%.
