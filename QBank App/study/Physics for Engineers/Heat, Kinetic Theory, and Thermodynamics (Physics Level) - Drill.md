---
type: drill-set
generated: drill_to_md
drill: phys-heat-kinetic-theory-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Heat, Kinetic Theory, and Thermodynamics (Physics Level)"
companion: "[[Heat, Kinetic Theory, and Thermodynamics (Physics Level) - Reviewer]]"
tags:
  - drill
---
# Heat, Kinetic Theory, and Thermodynamics (Physics Level) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Heat, Kinetic Theory, and Thermodynamics (Physics Level) - Reviewer]].

## Formulas from memory

> [!question]- HTF1. Temperature point conversions ($^\circ\text{F}$, $\text{K}$, $^\circ\text{R}$) and temperature interval equivalence
> $$t_{\text{F}} = \frac{9}{5}t_{\text{C}} + 32, \quad T_{\text{K}} = t_{\text{C}} + 273.15, \quad T_{\text{R}} = t_{\text{F}} + 459.67, \quad \Delta T_{\text{K}} = \Delta t_{\text{C}} = \frac{5}{9}\Delta t_{\text{F}}$$ (no additive offset on intervals $\Delta T$).

> [!question]- HTF2. Absolute pressure from gauge pressure and vacuum pressure
> $$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gauge}} = P_{\text{atm}} - P_{\text{vac}}$$ with sea-level $P_{\text{atm}} = 101.325\ \text{kPa} = 14.696\ \text{psi} = 760\ \text{mm Hg}$.

> [!question]- HTF3. Linear, area, volume thermal expansion of an isotropic solid, and apparent liquid overflow in a vessel
> $$\Delta L = \alpha L_0 \Delta T, \quad \Delta A = 2\alpha A_0 \Delta T, \quad \Delta V = 3\alpha V_0 \Delta T, \quad \Delta V_{\text{app}} = (\beta_{\text{liq}} - 3\alpha_{\text{vessel}})V_0\Delta T$$ with $\alpha$ and $\beta_{\text{liq}}$ in $1/^\circ\text{C}$ ($1/\text{K}$).

> [!question]- HTF4. Restrained thermal stress $\sigma_{\text{th}}$, axial force $F_{\text{th}}$, and stress with an initial expansion gap $\delta_{\text{gap}}$
> $$\sigma_{\text{th}} = E\alpha\Delta T, \quad F_{\text{th}} = EA\alpha\Delta T, \quad \sigma = E\left(\alpha\Delta T - \frac{\delta_{\text{gap}}}{L_0}\right)$$ valid when $\delta_{\text{gap}} < \alpha L_0 \Delta T$ ($E, \sigma$ in Pa or MPa).

> [!question]- HTF5. Sensible heat $Q_s$, latent heat $Q_L$, and isolated calorimeter energy balance
> $$Q_s = mc\Delta T, \quad Q_L = \pm mL, \quad \sum_i Q_i = 0 \iff Q_{\text{gained}} = Q_{\text{lost}}$$ with water $c_w = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $L_f = 335\ \text{kJ/kg}$, and $L_v = 2257\ \text{kJ/kg}$.

> [!question]- HTF6. Fourier's law of conduction, Newton's law of cooling, series thermal resistance $R_{\text{tot}}$, and overall coefficient $U$
> $$\dot{Q}_{\text{cond}} = \frac{kA\Delta T}{L} = \frac{\Delta T}{R_{\text{cond}}}, \quad \dot{Q}_{\text{conv}} = hA(T_s - T_\infty) = \frac{\Delta T}{R_{\text{conv}}}, \quad R_{\text{tot}} = \frac{1}{h_1 A} + \sum \frac{L_i}{k_i A} + \frac{1}{h_2 A}, \quad U = \frac{1}{R_{\text{tot}} A}$$

> [!question]- HTF7. Stefan-Boltzmann emitted power and net radiative heat transfer for a gray surface in large surroundings
> $$P_{\text{emit}} = \varepsilon\sigma A T^4, \qquad P_{\text{net}} = \varepsilon\sigma A\left(T^4 - T_{\text{surr}}^4\right)$$ with $\sigma = 5.67 \times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$ and both $T$ and $T_{\text{surr}}$ in K.

> [!question]- HTF8. Ideal gas equation of state (molar, molecular, and mass forms) and specific gas constant $R$
> $$PV = nR_u T = Nk_B T = mRT, \qquad R = \frac{R_u}{M}$$ with $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$, $k_B = 1.3806 \times 10^{-23}\ \text{J/K}$, and absolute $P, T$.

> [!question]- HTF9. Kinetic pressure, average translational kinetic energy $K_{\text{avg}}$, Maxwell-Boltzmann speeds ($v_{\text{mp}}, v_{\text{avg}}, v_{\text{rms}}$), and mean free path $\lambda$
> $$P = \frac{1}{3}\rho v_{\text{rms}}^2, \quad K_{\text{avg}} = \frac{3}{2}k_B T, \quad v_{\text{mp}} = \sqrt{\frac{2R_u T}{M}}, \quad v_{\text{avg}} = \sqrt{\frac{8R_u T}{\pi M}}, \quad v_{\text{rms}} = \sqrt{\frac{3R_u T}{M}}, \quad \lambda = \frac{k_B T}{\sqrt{2}\pi d^2 P}$$

> [!question]- HTF10. Equipartition molar specific heats, Mayer's relation, and mass-basis $c_v, c_p$ in terms of $R$ and $k$
> $$C_v = \frac{f}{2}R_u, \quad C_p = \frac{f+2}{2}R_u, \quad \gamma = k = 1 + \frac{2}{f}, \quad c_p - c_v = R, \quad c_v = \frac{R}{k-1}, \quad c_p = \frac{kR}{k-1}$$

> [!question]- HTF11. First Law (closed system), enthalpy, isothermal work, and reversible adiabatic ideal-gas relations and work
> $$\Delta U = Q - W, \quad H = U + PV, \quad W_{\text{iso}} = P_1 V_1\ln\!\left(\frac{V_2}{V_1}\right), \quad PV^k = C, \quad TV^{k-1} = C, \quad W_{\text{adiab}} = \frac{P_1 V_1 - P_2 V_2}{k-1}$$

> [!question]- HTF12. Carnot heat engine efficiency, Carnot refrigerator and heat pump COPs, and ideal-gas entropy change $\Delta S$
> $$\eta_C = 1 - \frac{T_C}{T_H}, \quad \text{COP}_{R,C} = \frac{T_C}{T_H - T_C}, \quad \text{COP}_{HP,C} = \text{COP}_{R,C} + 1 = \frac{T_H}{T_H - T_C}, \quad \Delta S = mc_p\ln\!\left(\frac{T_2}{T_1}\right) - mR\ln\!\left(\frac{P_2}{P_1}\right)$$


## Problems with fresh numbers

### HTP1

A 18.0 m steel rail ($A = 60\ \text{cm}^2$, $E = 207\ \text{GPa}$, $\alpha = 11.7 \times 10^{-6}\ /^\circ\text{C}$) is laid at 12.5$^\circ\text{C}$ and heats up to 40.0$^\circ\text{C}$.

> [!question]- Part 1. Find the temperature rise in $^\circ\text{F}$ and the free thermal expansion $\Delta L_{\text{free}}$ in mm.
> **Hint**
>
> $\Delta T_{\text{F}} = \frac{9}{5}\Delta T_{\text{C}}$ (no $+32$), and $\Delta L_{\text{free}} = \alpha L_0 \Delta T_{\text{C}}$.
>
> **Work**
>
> $\Delta T_{\text{C}} = 40.0 - 12.5 = 27.5^\circ\text{C}$, $\Delta T_{\text{F}} = \frac{9}{5}(27.5) = 49.5^\circ\text{F}$; $\Delta L_{\text{free}} = (11.7 \times 10^{-6})(18.0)(1000)(27.5) = 5.791\ \text{mm}$.
>
> **Answer:** $dT_F = 49.50$ degF; $dL_free = 5.791$ mm

> [!question]- Part 2. Find the fully restrained compressive stress $\sigma_{\text{full}}$ in MPa.
> **Hint**
>
> $\sigma_{\text{full}} = E\alpha\Delta T_{\text{C}}$ with $E = 207{,}000\ \text{MPa}$.
>
> **Work**
>
> $\sigma_{\text{full}} = (207{,}000)(11.7 \times 10^{-6})(27.5) = 66.60\ \text{MPa}$.
>
> **Answer:** $sigma_full = 66.60$ MPa

> [!question]- Part 3. If a 2.5 mm expansion gap is provided, find the resulting compressive stress $\sigma_{\text{gap}}$ (MPa) and axial force $F_{\text{gap}}$ (kN).
> **Hint**
>
> $\sigma_{\text{gap}} = E(\alpha\Delta T_{\text{C}} - \delta_{\text{gap}}/L_0)$ and $F_{\text{gap}} = \sigma_{\text{gap}} A$.
>
> **Work**
>
> $\sigma_{\text{gap}} = 207{,}000\left((11.7 \times 10^{-6})(27.5) - \frac{2.5}{18.0\times 1000}\right) = 37.85\ \text{MPa}$; $F_{\text{gap}} = (37.85)(60)(0.1) = 227.1\ \text{kN}$.
>
> **Answer:** $sigma_gap = 37.85$ MPa; $F_gap = 227.1$ kN

### HTP2

An insulated aluminum calorimeter ($m_{\text{Al}} = 0.35\ \text{kg}$, $c_{\text{Al}} = 0.900\ \text{kJ/(kg}\cdot\text{K)}$) holds $m_w = 0.50\ \text{kg}$ of liquid water at 28.0$^\circ\text{C}$. An ice block ($m_{\text{ice}} = 0.22\ \text{kg}$) at $-15.0^\circ\text{C}$ is dropped in. Use $c_w = 4.187$, $c_{\text{ice}} = 2.094\ \text{kJ/(kg}\cdot\text{K)}$, and $L_f = 335\ \text{kJ/kg}$.

> [!question]- Part 1. Find the maximum heat $Q_{\text{avail}}$ (kJ) available as the water and calorimeter cool to $0^\circ\text{C}$.
> **Hint**
>
> $Q_{\text{avail}} = (m_w c_w + m_{\text{Al}} c_{\text{Al}})(T_w - 0)$.
>
> **Work**
>
> $Q_{\text{avail}} = [(0.50)(4.187) + (0.35)(0.900)](28.0) = 67.44\ \text{kJ}$.
>
> **Answer:** $Q_avail = 67.44$ kJ

> [!question]- Part 2. Because $Q_{\text{warm ice}} < Q_{\text{avail}} < Q_{\text{warm ice}} + m_{\text{ice}}L_f$, the equilibrium temperature is $0^\circ\text{C}$. Find the mass of ice remaining $m_{\text{ice, rem}}$ and final liquid water mass $m_{\text{liq, final}}$ in kg.
> **Hint**
>
> $m_{\text{melted}} = (Q_{\text{avail}} - m_{\text{ice}}c_{\text{ice}}|T_{\text{ice}}|)/L_f$.
>
> **Work**
>
> $Q_{\text{warm}} = (0.22)(2.094)(15.0) = 6.91\ \text{kJ}$; $m_{\text{melted}} = (67.44 - 6.91)/335 = 0.1807\ \text{kg}$; $m_{\text{ice, rem}} = 0.22 - 0.1807 = 0.0393\ \text{kg}$; $m_{\text{liq, final}} = 0.50 + 0.1807 = 0.6807\ \text{kg}$.
>
> **Answer:** $m_ice_rem = 0.03932$ kg; $m_liq_final = 0.6807$ kg

### HTP3

A furnace room wall of area $A = 20.0\ \text{m}^2$ consists of 100 mm brick ($k_1 = 0.72\ \text{W/(m}\cdot\text{K)}$) outside, 60 mm fiberglass insulation ($k_2 = 0.040\ \text{W/(m}\cdot\text{K)}$), and 10 mm gypsum board ($k_3 = 0.17\ \text{W/(m}\cdot\text{K)}$) inside. Outside air is at $T_o = 40.0^\circ\text{C}$ ($h_o = 25.0\ \text{W/(m}^2\cdot\text{K)}$) and inside air is at $T_i = 22.0^\circ\text{C}$ ($h_i = 8.0\ \text{W/(m}^2\cdot\text{K)}$).

> [!question]- Part 1. Find the total thermal resistance $R_{\text{tot}}$ (K/W) and overall heat transfer coefficient $U$ ($\text{W/(m}^2\cdot\text{K)}$).
> **Hint**
>
> $R_{\text{tot}} = \frac{1}{h_o A} + \frac{L_1}{k_1 A} + \frac{L_2}{k_2 A} + \frac{L_3}{k_3 A} + \frac{1}{h_i A}$ and $U = 1/(R_{\text{tot}} A)$.
>
> **Work**
>
> $R_{\text{tot}} = 0.00200 + 0.00694 + 0.07500 + 0.00294 + 0.00625 = 0.09314\ \text{K/W}$; $U = 1/[(0.09314)(20.0)] = 0.5369\ \text{W/(m}^2\cdot\text{K)}$.
>
> **Answer:** $R_tot = 0.09314$ K/W; $U = 0.5369$ W/(m^2*K)

> [!question]- Part 2. Find the steady heat transfer rate $\dot{Q}$ (W) and the brick-fiberglass interface temperature $T_{12}$ ($^\circ\text{C}$).
> **Hint**
>
> $\dot{Q} = (T_o - T_i)/R_{\text{tot}}$ and $T_{12} = T_o - \dot{Q}(R_o + R_1)$.
>
> **Work**
>
> $\dot{Q} = (40.0 - 22.0)/0.09314 = 193.27\ \text{W}$; $T_{12} = 40.0 - (193.27)(0.00200 + 0.00694) = 38.27^\circ\text{C}$.
>
> **Answer:** $Qdot = 193.27$ W; $T_12 = 38.27$ degC

### HTP4

An uninsulated horizontal steam pipe ($D = 200\ \text{mm}$, $L = 2.5\ \text{m}$) has an outer surface temperature of $T_s = 120^\circ\text{C}$ and emissivity $\varepsilon = 0.90$ in a room whose air and walls are at $T_{\text{surr}} = 30^\circ\text{C}$. The convection coefficient is $h = 10.0\ \text{W/(m}^2\cdot\text{K)}$ ($\sigma = 5.67 \times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$).

> [!question]- Part 1. Find the convective heat loss rate $\dot{Q}_{\text{conv}}$ and radiative heat loss rate $\dot{Q}_{\text{rad}}$ in kW.
> **Hint**
>
> Compute $A = \pi D L$ and convert $T_s, T_{\text{surr}}$ to Kelvin before using $\varepsilon\sigma A(T_s^4 - T_{\text{surr}}^4)$.
>
> **Work**
>
> $A = \pi(200/1000)(2.5) = 1.5708\ \text{m}^2$; $\dot{Q}_{\text{conv}} = (10.0)(1.5708)(120 - 30)/1000 = 1.414\ \text{kW}$; $\dot{Q}_{\text{rad}} = (0.90)(5.67\times 10^{-8})(1.5708)(393.15^4 - 303.15^4)/1000 = 1.238\ \text{kW}$.
>
> **Answer:** $Q_conv = 1.414$ kW; $Q_rad = 1.238$ kW

> [!question]- Part 2. Find the total heat loss rate $\dot{Q}_{\text{total}}$ in kW.
> **Hint**
>
> $\dot{Q}_{\text{total}} = \dot{Q}_{\text{conv}} + \dot{Q}_{\text{rad}}$.
>
> **Work**
>
> $\dot{Q}_{\text{total}} = 1.414 + 1.238 = 2.652\ \text{kW}$.
>
> **Answer:** $Q_total = 2.652$ kW

### HTP5

A rigid $0.40\ \text{m}^3$ tank at $17.0^\circ\text{C}$ holds $1.20\ \text{kg}$ of $\text{O}_2$ ($M = 32.0\ \text{kg/kmol}$) and $1.00\ \text{kg}$ of $\text{N}_2$ ($M = 28.0\ \text{kg/kmol}$). Use $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$, $k_B = 1.3806 \times 10^{-23}\ \text{J/K}$, and collision diameter $d = 3.70 \times 10^{-10}\ \text{m}$.

> [!question]- Part 1. Find the total pressure $P_{\text{tot}}$ in kPa using Dalton's Law.
> **Hint**
>
> $P_{\text{tot}} = (n_{\text{O}_2} + n_{\text{N}_2})R_u T / V$ with $T = t_{\text{C}} + 273.15$.
>
> **Work**
>
> $T = 290.15\ \text{K}$; $n_{\text{O}_2} = 0.03750\ \text{kmol}$, $n_{\text{N}_2} = 0.03571\ \text{kmol}$; $P_{\text{tot}} = 226.15 + 215.38 = 441.54\ \text{kPa}$.
>
> **Answer:** $P_tot = 441.54$ kPa

> [!question]- Part 2. Find the average speed $v_{\text{avg}}$ and root-mean-square speed $v_{\text{rms}}$ of $\text{N}_2$ in m/s.
> **Hint**
>
> Use $M = 0.028\ \text{kg/mol}$ in $v_{\text{avg}} = \sqrt{8R_u T/(\pi M)}$ and $v_{\text{rms}} = \sqrt{3R_u T/M}$.
>
> **Work**
>
> $v_{\text{avg}} = \sqrt{\frac{8(8.314)(290.15)}{\pi(0.028)}} = 468.4\ \text{m/s}$; $v_{\text{rms}} = \sqrt{\frac{3(8.314)(290.15)}{0.028}} = 508.4\ \text{m/s}$.
>
> **Answer:** $v_avg = 468.4$ m/s; $v_rms = 508.4$ m/s

> [!question]- Part 3. Estimate the mean free path $\lambda$ in nm at $P_{\text{tot}}$.
> **Hint**
>
> $\lambda = k_B T / (\sqrt{2}\pi d^2 P_{\text{tot}})$ with $P_{\text{tot}}$ in Pa.
>
> **Work**
>
> $\lambda = \frac{(1.3806\times 10^{-23})(290.15)}{\sqrt{2}\pi(3.70\times 10^{-10})^2(441.54\times 1000)} \times 10^9 = 14.92\ \text{nm}$.
>
> **Answer:** $lambda = 14.92$ nm

### HTP6

Air of mass $m = 0.80\ \text{kg}$ ($R = 0.287$, $c_v = 0.718$, $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $k = c_p/c_v$) starts at $P_1 = 120\ \text{kPa}$ and $T_1 = 310\ \text{K}$. It undergoes: (1 to 2) reversible adiabatic compression to $P_2 = 1,020\ \text{kPa}$; (2 to 3) isobaric heating back to $V_3 = V_1$; (3 to 1) isochoric cooling back to State 1.

> [!question]- Part 1. Find $T_2$ (K) and the adiabatic compression work $W_{12}$ (kJ, include sign).
> **Hint**
>
> $T_2 = T_1(P_2/P_1)^{(k-1)/k}$ and $W_{12} = (P_1 V_1 - P_2 V_2)/(k - 1)$ (negative for compression).
>
> **Work**
>
> $V_1 = 0.5931\ \text{m}^3$, $V_2 = 0.1286\ \text{m}^3$, $T_2 = 310(8.5)^{(k-1)/k} = 571.19\ \text{K}$; $W_{12} = [(120)(0.5931) - (1,020)(0.1286)]/(k-1) = -150.03\ \text{kJ}$.
>
> **Answer:** $T_2 = 571.19$ K; $W_12 = -150.03$ kJ

> [!question]- Part 2. Find the cycle net work $W_{\text{net}}$ (kJ) and thermal efficiency $\eta$ (%).
> **Hint**
>
> $W_{23} = P_2(V_1 - V_2)$, $W_{31} = 0$, $Q_{\text{in}} = Q_{23} = mc_p(T_3 - T_2)$ with $T_3 = T_1(P_2/P_1)$, and $\eta = W_{\text{net}}/Q_{23}$.
>
> **Work**
>
> $W_{23} = 473.85\ \text{kJ}$, $W_{\text{net}} = -150.03 + 473.85 = 323.83\ \text{kJ}$; $Q_{23} = (0.80)(1.005)(2,635.0 - 571.19) = 1,659.31\ \text{kJ}$; $\eta = 100(323.83/1,659.31) = 19.52\%$.
>
> **Answer:** $W_net = 323.83$ kJ; $eta = 19.52$ %

### HTP7

A Carnot heat engine receives $Q_H = 900\ \text{kJ}$ per cycle at $T_H = 577^\circ\text{C}$ and rejects heat at $T_C = 27^\circ\text{C}$. Its net work output drives a Carnot refrigerator operating between $-23^\circ\text{C}$ and $27^\circ\text{C}$. Use exact Kelvin conversion ($T_{\text{K}} = t_{\text{C}} + 273.15$).

> [!question]- Part 1. Find the Carnot engine efficiency $\eta_C$ (%) and net work output $W_{\text{eng}}$ (kJ).
> **Hint**
>
> $\eta_C = 1 - T_{C,e}/T_{H,e}$ (in Kelvin) and $W_{\text{eng}} = \eta_C Q_H$.
>
> **Work**
>
> $T_{H,e} = 850.15\ \text{K}$, $T_{C,e} = 300.15\ \text{K}$; $\eta_C = 1 - 300.15/850.15 = 64.69\%$; $W_{\text{eng}} = (0.64694)(900) = 582.25\ \text{kJ}$.
>
> **Answer:** $eta_C = 64.69$ %; $W_eng = 582.25$ kJ

> [!question]- Part 2. Find the refrigerator $\text{COP}_R$ and the heat removed from the cold space $Q_{L,r}$ (kJ) per cycle.
> **Hint**
>
> $\text{COP}_R = T_{C,r}/(T_{H,r} - T_{C,r})$ and $Q_{L,r} = \text{COP}_R \cdot W_{\text{eng}}$.
>
> **Work**
>
> $T_{C,r} = 250.15\ \text{K}$, $T_{H,r} = 300.15\ \text{K}$; $\text{COP}_R = 250.15/(300.15 - 250.15) = 5.003$; $Q_{L,r} = (5.0030)(582.25) = 2,913.0\ \text{kJ}$.
>
> **Answer:** $COP_R = 5.003$; $Q_L_r = 2,913.0$ kJ

### HTP8

(a) $1.5\ \text{kg}$ of water at $90^\circ\text{C}$ is mixed adiabatically at constant pressure with $5.0\ \text{kg}$ of water at $10^\circ\text{C}$ ($c_w = 4.187\ \text{kJ/(kg}\cdot\text{K)}$). (b) Separately, $3.0\ \text{kg}$ of air ($c_p = 1.005$, $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$) is compressed from $P_1 = 120\ \text{kPa}, T_1 = 290\ \text{K}$ to $P_2 = 600\ \text{kPa}, T_2 = 400\ \text{K}$.

> [!question]- Part 1. For part (a), find the equilibrium mixing temperature $T_f$ ($^\circ\text{C}$), the hot-water entropy change $\Delta S_1$ (kJ/K, include sign), and $\Delta S_{\text{univ}}$ (kJ/K).
> **Hint**
>
> $T_f = (m_1 T_1 + m_2 T_2)/(m_1 + m_2)$ and $\Delta S_i = m_i c_w \ln(T_f/T_i)$ with Kelvin temperatures.
>
> **Work**
>
> $T_f = 301.61\ \text{K} = 28.46^\circ\text{C}$; $\Delta S_1 = (1.5)(4.187)\ln(301.61/363.15) = -1.1661\ \text{kJ/K}$; $\Delta S_2 = 1.3223\ \text{kJ/K}$; $\Delta S_{\text{univ}} = 0.1562\ \text{kJ/K}$.
>
> **Answer:** $T_f = 28.46$ degC; $dS_1 = -1.1661$ kJ/K; $dS_univ = 0.1562$ kJ/K

> [!question]- Part 2. For part (b), find the entropy change $\Delta S$ of the air in kJ/K (include sign).
> **Hint**
>
> $\Delta S = m[c_p\ln(T_2/T_1) - R\ln(P_2/P_1)]$.
>
> **Work**
>
> $\Delta S = (3.0)\left[1.005\ln\!\left(\frac{400}{290}\right) - 0.287\ln\!\left(\frac{600}{120}\right)\right] = -0.4162\ \text{kJ/K}$.
>
> **Answer:** $dS_air = -0.4162$ kJ/K


## Terms

> [!question]- HTT1. Zeroth Law of Thermodynamics
> If body $A$ and body $B$ are each in thermal equilibrium with a third body $C$ (the thermometer), then $A$ and $B$ are in thermal equilibrium with each other. This defines temperature as a scalar state variable.

> [!question]- HTT2. Absolute zero
> The lower thermodynamic temperature limit ($0\ \text{K}$, $-273.15^\circ\text{C}$, $-459.67^\circ\text{F}$, $0^\circ\text{R}$) where classical molecular translational motion ceases (quantum zero-point energy remains).

> [!question]- HTT3. Anomalous expansion of water
> Liquid water contracts when warmed from $0^\circ\text{C}$ to $4^\circ\text{C}$ as open ice-like hydrogen-bonded clusters collapse, reaching its maximum density ($1000\ \text{kg/m}^3$) at $4^\circ\text{C}$.

> [!question]- HTT4. Bimetallic strip
> Two bonded metal layers with different linear expansion coefficients ($\alpha_1 > \alpha_2$) that bend toward the lower-$\alpha$ metal when heated and toward the higher-$\alpha$ metal when cooled.

> [!question]- HTT5. Heat ($Q$) versus internal energy ($U$)
> Heat is energy in transit across a system boundary driven solely by a temperature difference. Internal energy is the microscopic kinetic and potential energy stored inside a body.

> [!question]- HTT6. Triple point and critical point of water
> Triple point ($0.01^\circ\text{C} = 273.16\ \text{K}$, $0.6113\ \text{kPa}$): ice, liquid, and vapor coexist in equilibrium. Critical point ($373.95^\circ\text{C} = 647.1\ \text{K}$, $22.064\ \text{MPa}$): liquid-vapor distinction vanishes.

> [!question]- HTT7. Conduction, convection, and thermal radiation
> Conduction transfers heat via molecular collisions and free electrons without bulk flow; convection combines surface conduction with moving fluid circulation; radiation transfers heat by electromagnetic waves and requires no medium.

> [!question]- HTT8. Blackbody and emissivity ($\varepsilon$)
> A blackbody ($\varepsilon = 1$) is an ideal emitter and absorber radiating the maximum possible power at temperature $T$. Real gray surfaces have emissivity $0 < \varepsilon \le 1$.

> [!question]- HTT9. Equipartition theorem and mean free path ($\lambda$)
> Equipartition assigns $\frac{1}{2}k_B T$ per molecule ($\frac{1}{2}R_u T$ per mole) to each active quadratic degree of freedom ($f = 3$ monatomic, $5$ diatomic at $300\ \text{K}$, $6$ nonlinear polyatomic). Mean free path $\lambda$ is the average distance a molecule travels between collisions.

> [!question]- HTT10. Kelvin-Planck, Clausius, and Third Law statements
> Kelvin-Planck: no cyclic engine can convert heat from a single reservoir completely into work ($\eta < 100\%$). Clausius: no cyclic device can move heat from cold to hot without external work input. Third Law: entropy of a pure perfect crystal approaches zero as $T \to 0\ \text{K}$.


## Theory check

> [!question]- HTC1. At what temperature do Celsius and Fahrenheit give the exact same numerical reading, and why do you never add $32$ to a temperature interval $\Delta T$?
> They match at $-40^\circ\text{C} = -40^\circ\text{F}$. In a difference $t_{\text{F}2} - t_{\text{F}1}$, the $+32$ offset cancels out, leaving $\Delta T_{\text{F}} = \frac{9}{5}\Delta T_{\text{C}}$.

> [!question]- HTC2. Does a circular hole drilled through a flat steel plate grow larger or smaller when the plate is heated uniformly, and why?
> It grows larger ($\Delta D = \alpha D_0 \Delta T > 0$). Every interatomic spacing expands by $(1 + \alpha\Delta T)$, so the ring bordering the hole expands outward just like a solid disk of the same diameter.

> [!question]- HTC3. Two restrained steel bars of lengths $2\ \text{m}$ and $6\ \text{m}$ with identical cross-sectional area are heated by $40^\circ\text{C}$. Which develops higher thermal stress and higher wall force?
> Both develop the exact same thermal stress ($\sigma_{\text{th}} = E\alpha\Delta T$) and axial force ($F_{\text{th}} = EA\alpha\Delta T$), because suppressed strain $\Delta L_{\text{free}}/L_0 = \alpha\Delta T$ is independent of length $L_0$.

> [!question]- HTC4. What happens if $1\ \text{g}$ of ice at $0^\circ\text{C}$ is dropped into a large insulated tank of liquid water at $0^\circ\text{C}$?
> No phase change occurs. Both ice and water are already at thermal equilibrium ($0^\circ\text{C}$), so zero heat flows and the ice mass remains unchanged.

> [!question]- HTC5. Why does water's solid-liquid fusion curve on a $P$-$T$ diagram have a negative slope ($dP/dT < 0$)?
> Ice ($\rho \approx 917\ \text{kg/m}^3$) is less dense than liquid water ($\rho \approx 1000\ \text{kg/m}^3$), so raising pressure favors the denser liquid phase and lowers the melting point.

> [!question]- HTC6. If a blackened plate's absolute temperature doubles from $400\ \text{K}$ to $800\ \text{K}$ inside a $300\ \text{K}$ vacuum chamber, by what factor does its emitted power rise, and does net heat loss scale by the same factor?
> Emitted power $P_{\text{emit}} \propto T^4$ rises by $2^4 = 16$ times. Net heat loss scales as $T^4 - T_{\text{surr}}^4$, which rises by $(800^4 - 300^4)/(400^4 - 300^4) \approx 22.9$ times, not $16$.

> [!question]- HTC7. At $300\ \text{K}$, compare Helium ($M = 4\ \text{g/mol}$) and Nitrogen ($M = 28\ \text{g/mol}$) in terms of average translational kinetic energy $K_{\text{avg}}$, $v_{\text{rms}}$ ratio, and molar $C_v$.
> Both share the same $K_{\text{avg}} = \frac{3}{2}k_B T$. Helium is faster by $\sqrt{28/4} = \sqrt{7} \approx 2.65$. Monatomic He ($f=3$) has $C_v = \frac{3}{2}R_u$, while diatomic $\text{N}_2$ ($f=5$) has $C_v = \frac{5}{2}R_u$.

> [!question]- HTC8. One kilomole of an ideal gas expands freely into an evacuated half of an insulated rigid tank ($V_2 = 2V_1$). What are $Q$, $W$, $\Delta U$, $\Delta T$, and $\Delta S_{\text{univ}}$?
> Insulated gives $Q = 0$ and free expansion against zero pressure gives $W = 0$, so $\Delta U = 0$ and $\Delta T = 0$. Because the process is irreversible and $S$ is a state function, $\Delta S_{\text{univ}} = nR_u\ln(V_2/V_1) = 8.314\ln(2) = +5.76\ \text{kJ/K} > 0$.
