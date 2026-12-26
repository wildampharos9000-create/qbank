---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Gas power cycles"
drill: thermo2-thermodynamic-property-relations
board-subject: PIPE
tags:
  - thermodynamics-2
  - property-relations
  - maxwell
  - clapeyron
  - joule-thomson
  - reviewer
---

# Thermodynamic Property Relations - Reviewer

> [!abstract] What this lesson asks for
> - Exact differentials, reciprocity and cyclic relations, Gibbs equations, Helmholtz and Gibbs functions, and the four Maxwell relations.
> - Exact Clapeyron equation for any phase change and the Clapeyron-Clausius equation for vapor pressure, boiling point, and $h_{fg}$.
> - General relations for $du$, $dh$, $ds$, volume expansivity $\beta$, isothermal compressibility $\alpha$, and $c_p - c_v$.
> - Adiabatic throttling ($h_1 = h_2$), the Joule-Thomson coefficient $\mu_{JT}$, and the inversion line and maximum inversion temperature.
> - Real-gas enthalpy, internal energy, and entropy changes via departure factors $Z_h$ and $Z_s$.

Full treatment, derivations, and complete worked steps: [[Thermodynamic Property Relations]].

## 1. Terms

- **State postulate:** Two independent intensive properties fix the state of a simple compressible substance, so any property is a function $z = z(x, y)$.
- **Exact differential:** Differential of a point function (property), where mixed partial derivatives are equal; this condition yields the four Maxwell relations.
- **Helmholtz ($a$) and Gibbs ($g$) functions:** Combination properties $a = u - Ts$ and $g = h - Ts$ ($\text{kJ/kg}$). At phase equilibrium along a saturation line, $g_f = g_g$.
- **Maxwell relations:** Four identities from the Gibbs equations that replace unmeasurable entropy derivatives with measurable $P$, $v$, and $T$ derivatives for simple compressible systems.
- **Clapeyron equation:** Exact phase-equilibrium relation linking the saturation-curve slope $(dP/dT)_{\text{sat}}$ on a $P$-$T$ diagram to latent enthalpy $h_{12}$ and volume change $v_{12}$ for vaporization, melting, or sublimation.
- **Clapeyron-Clausius equation:** Low-pressure integrated form of Clapeyron assuming $v_f \approx 0$, ideal-gas vapor ($v_g = RT/P$), and constant $h_{fg}$ over a small temperature span.
- **Volume expansivity ($\beta$):** Fractional volume rise per kelvin at constant pressure, $\beta = (1/v)(\partial v/\partial T)_P$ ($\text{K}^{-1}$). Liquid water has $\beta = 0$ near $4\ ^\circ\text{C}$ and $\beta < 0$ below $4\ ^\circ\text{C}$.
- **Isothermal compressibility ($\alpha$):** Fractional volume drop per unit pressure rise at constant temperature, $\alpha = -(1/v)(\partial v/\partial P)_T$ ($\text{kPa}^{-1}$ or $\text{Pa}^{-1}$); always positive.
- **Joule-Thomson coefficient ($\mu_{JT}$):** Slope $(\partial T/\partial P)_h$ of an isenthalpic line on a $T$-$P$ diagram during steady adiabatic throttling ($h_1 = h_2$). Because $\Delta P < 0$, $\mu_{JT} > 0$ cools, $\mu_{JT} = 0$ keeps $T$ constant (ideal gas), and $\mu_{JT} < 0$ warms.
- **Inversion line and $T_{\text{inv,max}}$:** Locus of $\mu_{JT} = 0$ points on a $T$-$P$ diagram; its $P = 0$ intercept is $T_{\text{inv,max}}$. Throttling can cool a gas only below $T_{\text{inv,max}}$ (about $205\ \text{K}$ for $\text{H}_2$, $608\ \text{K}$ for $\text{N}_2$).
- **Departure factors ($Z_h$, $Z_s$):** Dimensionless chart factors measuring how far real-gas enthalpy or entropy lies below the ideal-gas value at the same $T$ (and $P$ for $s$); both are zero for an ideal gas.

![[2.7-06-joule-thomson-inversion-nitrogen.png|420]]
*Constant-enthalpy lines and inversion curve for nitrogen on $T$-$P$ coordinates; throttling moves left, cooling inside the inversion line and warming outside it. After Cengel Fig. 12-13, p. 673.*

> [!tip] Quick fact
> 

> - Adiabatic throttling is constant enthalpy ($h_1 = h_2$), never constant entropy ($s_2 > s_1$).
> - Ideal gas: $h = h(T)$, $u = u(T)$, $c_p - c_v = R$, and $\mu_{JT} = 0$.
> - Saturated water at $100\ ^\circ\text{C}$ ($373.15\ \text{K}$): $g_f = 419.17 - 373.15(1.3072) = -68.6\ \text{kJ/kg}$ equals $g_g = 2675.6 - 373.15(7.3541) = -68.6\ \text{kJ/kg}$.

## 2. Formulas

Units: $T$ in $\text{K}$, $P$ in $\text{kPa}$, $v$ in $\text{m}^3/\text{kg}$, $u, h, a, g$ in $\text{kJ/kg}$, $s, c_p, c_v, R$ in $\text{kJ}/(\text{kg}\cdot\text{K})$ ($1\ \text{kJ} = 1\ \text{kPa}\cdot\text{m}^3$). Constants: $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$, $R_{\text{water}} = 0.4615$, $R_{\text{R-134a}} = 0.0815\ \text{kJ}/(\text{kg}\cdot\text{K})$.

### Partial derivatives, Gibbs equations, and Maxwell relations

$$dz = M,dx + N,dy, \quad \left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y, \quad \left(\frac{\partial x}{\partial y}\right)_z \left(\frac{\partial y}{\partial z}\right)_x \left(\frac{\partial z}{\partial x}\right)_y = -1$$

Reciprocity: $(\partial x/\partial z)_y = 1/(\partial z/\partial x)_y$. Potentials: $a = u - Ts$, $g = h - Ts$.

$$du = T,ds - P,dv, \quad dh = T,ds + v,dP, \quad da = -s,dT - P,dv, \quad dg = -s,dT + v,dP$$

![[2.7-02-gibbs-and-maxwell-relations.png|420]]
*Four Gibbs equations and the four Maxwell relations derived from exactness. Cengel Eqs. 12-10 to 12-19, pp. 661-662.*

Key Maxwell pair: $(\partial s/\partial v)_T = (\partial P/\partial T)_v$ and $(\partial s/\partial P)_T = -(\partial v/\partial T)_P$.

### Clapeyron and Clapeyron-Clausius equations

$$\left(\frac{dP}{dT}\right)_{\text{sat}} = \frac{s_{fg}}{v_{fg}} = \frac{h_{fg}}{T,v_{fg}}, \qquad \text{general: } \left(\frac{dP}{dT}\right)_{\text{sat}} = \frac{h_{12}}{T,v_{12}}$$

![[2.7-03-pt-diagram-clapeyron-slopes.png|420]]
*Phase-boundary slopes on a $P$-$T$ diagram; water's melting line slopes backward because $v_{if} < 0$. After Cengel Fig. 12-8, p. 663.*

$$\ln\frac{P_2}{P_1} \approx \frac{h_{fg}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)_{\text{sat}}, \qquad \frac{1}{T_2} = \frac{1}{T_1} - \frac{R}{h_{fg}}\ln\frac{P_2}{P_1}$$

![[2.7-04-ln-p-vs-inverse-t-water.png|420]]
*Linear trend of $\ln P$ against $1/T$ for water with slope $-h_{fg}/R$. IAPWS-95 data.*

### General $du$, $dh$, $ds$, $c_p - c_v$, and Joule-Thomson

$$du = c_v,dT + \left[T\left(\frac{\partial P}{\partial T}\right)_v - P\right]dv, \qquad dh = c_p,dT + \left[v - T\left(\frac{\partial v}{\partial T}\right)_P\right]dP$$

$$ds = \frac{c_v}{T},dT + \left(\frac{\partial P}{\partial T}\right)_v dv = \frac{c_p}{T},dT - \left(\frac{\partial v}{\partial T}\right)_P dP$$

$$c_p - c_v = T\left(\frac{\partial v}{\partial T}\right)_P \left(\frac{\partial P}{\partial T}\right)_v = -T\left(\frac{\partial v}{\partial T}\right)_P^2 \left(\frac{\partial P}{\partial v}\right)_T = \frac{vT\beta^2}{\alpha}$$

Because $\alpha > 0$ and $\beta^2 \ge 0$, $c_p \ge c_v$ always; for an ideal gas or $P(v - a) = RT$, $c_p - c_v = R$.

![[2.7-05-water-expansivity-cp-cv.png|420]]
*Volume expansivity $\beta$ and $c_p - c_v$ of liquid water at $101.325\ \text{kPa}$, both hitting zero near $4\ ^\circ\text{C}$. IAPWS-95 data.*

$$\mu_{JT} = \left(\frac{\partial T}{\partial P}\right)_h = -\frac{1}{c_p}\left[v - T\left(\frac{\partial v}{\partial T}\right)_P\right], \qquad \Delta T \approx \mu_{JT},\Delta P$$

Low-pressure van der Waals estimates: $\mu_{JT} \approx (2a/(R_u T) - b)/c_p$ and $T_{\text{inv,max}} = 2a/(R_u b)$.

### Real-gas departure equations

$$Z_h = \frac{(\bar{h}^* - \bar{h})_T}{R_u T_{\text{cr}}}, \qquad Z_s = \frac{(\bar{s}^* - \bar{s})_{T,P}}{R_u}$$

$$h_2 - h_1 = (h_2 - h_1)_{\text{ideal}} - R T_{\text{cr}}(Z_{h2} - Z_{h1}), \qquad s_2 - s_1 = (s_2 - s_1)_{\text{ideal}} - R(Z_{s2} - Z_{s1})$$

$$u_2 - u_1 = (h_2 - h_1) - R(Z_2 T_2 - Z_1 T_1)$$

## 3. Worked answers

**1. Exact Clapeyron: $h_{fg}$ of R-134a at $20\ ^\circ\text{C}$** (Cengel Ex. 12-5)

- Given: $T = 293.15\ \text{K}$, $v_f = 0.0008160$, $v_g = 0.036012\ \text{m}^3/\text{kg}$, $P_{\text{sat}}(16\ ^\circ\text{C}) = 504.58\ \text{kPa}$, $P_{\text{sat}}(24\ ^\circ\text{C}) = 646.18\ \text{kPa}$.
- $v_{fg} = 0.036012 - 0.0008160 = 0.035196\ \text{m}^3/\text{kg}$
- $(dP/dT)_{\text{sat}} \approx (646.18 - 504.58)/(24 - 16) = 17.70\ \text{kPa/K}$
- $h_{fg} = T v_{fg}(dP/dT)_{\text{sat}} = (293.15\ \text{K})(0.035196\ \text{m}^3/\text{kg})(17.70\ \text{kPa/K}) = \boxed{182.62\ \text{kJ/kg}}$

**2. Clapeyron-Clausius: boiling point of water at $70\ \text{kPa}$**

- Given: $P_1 = 101.42\ \text{kPa}$ at $T_1 = 373.15\ \text{K}$, $P_2 = 70\ \text{kPa}$, $h_{fg} = 2257\ \text{kJ/kg}$, $R = 0.4615\ \text{kJ}/(\text{kg}\cdot\text{K})$.
- $1/T_2 = 1/373.15 - (0.4615/2257)\ln(70/101.42) = 0.0026799 + 0.0000758 = 0.0027557\ \text{K}^{-1}$
- $T_2 = 1/0.0027557 = 362.88\ \text{K} = \boxed{89.7\ ^\circ\text{C}}$

**3. Clapeyron-Clausius: $h_{fg}$ of water from two vapor pressures**

- Given: $P_1 = 70.183\ \text{kPa}$ at $T_1 = 363.15\ \text{K}$, $P_2 = 101.42\ \text{kPa}$ at $T_2 = 373.15\ \text{K}$, $R = 0.4615\ \text{kJ}/(\text{kg}\cdot\text{K})$.
- $h_{fg} = R,\ln(P_2/P_1)/(1/T_1 - 1/T_2) = 0.4615,(0.36816)/(7.3796 \times 10^{-5}) = \boxed{2302\ \text{kJ/kg}}$

**4. General Mayer relation: $c_p - c_v$ of liquid water at $20\ ^\circ\text{C}$**

- Given: $T = 293.15\ \text{K}$, $v = 0.001002\ \text{m}^3/\text{kg}$, $\beta = 2.07 \times 10^{-4}\ \text{K}^{-1}$, $\alpha = 4.59 \times 10^{-10}\ \text{Pa}^{-1}$.
- $c_p - c_v = vT\beta^2/\alpha = (0.001002)(293.15)(2.07 \times 10^{-4})^2/(4.59 \times 10^{-10}) = 27.4\ \text{J}/(\text{kg}\cdot\text{K}) = \boxed{0.0274\ \text{kJ}/(\text{kg}\cdot\text{K})}$

**5. Joule-Thomson $\mu_{JT}$ and $T_{\text{inv,max}}$ of van der Waals $\text{N}_2$ at $300\ \text{K}$**

- Given: $T = 300\ \text{K}$, $a = 0.137\ \text{Pa}\cdot\text{m}^6/\text{mol}^2$, $b = 3.87 \times 10^{-5}\ \text{m}^3/\text{mol}$, $c_p = 29.1\ \text{J}/(\text{mol}\cdot\text{K})$, $R_u = 8.314\ \text{J}/(\text{mol}\cdot\text{K})$.
- $2a/(R_u T) = 2(0.137)/(8.314 \times 300) = 1.0985 \times 10^{-4}\ \text{m}^3/\text{mol}$
- $\mu_{JT} = (1.0985 \times 10^{-4} - 3.87 \times 10^{-5})/29.1 = 2.445 \times 10^{-6}\ \text{K/Pa} = \boxed{0.245\ \text{K/bar}}$
- $T_{\text{inv,max}} = 2a/(R_u b) = 2(0.137)/(8.314 \times 3.87 \times 10^{-5}) = \boxed{852\ \text{K}}$

## 4. Traps

- **Celsius in Clapeyron-Clausius or potentials:** Every $T$ in $(1/T_1 - 1/T_2)$, $g = h - Ts$, and $a = u - Ts$ must be absolute ($\text{K}$ or $\text{R}$).
- **Clapeyron vs. Clapeyron-Clausius:** Exact Clapeyron uses $v_{fg}$ and $(dP/dT)_{\text{sat}}$; Clapeyron-Clausius assumes $v_f \approx 0$, ideal vapor, and constant $h_{fg}$, failing near the critical point.
- **Mass $R$ vs. molar $R_u$:** Match mass $h_{fg}$ ($\text{kJ/kg}$) with $R = R_u / M$, or molar $\bar{h}_{fg}$ with $R_u = 8.314$.
- **Endpoint $h_{fg}$:** Reading $h_{fg}$ at one endpoint instead of the midpoint shifts water vapor-pressure estimates by $1$ to $2\ \%$ over $20\ \text{K}$.
- **Throttling signs:** Because $\Delta P < 0$, $\mu_{JT} > 0$ cools ($\Delta T < 0$) and $\mu_{JT} < 0$ warms ($\Delta T > 0$). An ideal gas has $\mu_{JT} = 0$ and never cools.
- **Isenthalpic, not isentropic:** Throttling holds $h_1 = h_2$ while $s_2 > s_1$.
- **$c_p - c_v = R$ for liquids:** That form holds only for ideal gases (or $P(v - a) = RT$). Liquids use $vT\beta^2/\alpha$, which is under $1\ \%$ of $c_p$ for water at $1\ \text{atm}$ and zero at $4\ ^\circ\text{C}$.
- **Backward melting slope:** Water, bismuth, and gallium have $v_{if} < 0$, giving a negative melting slope (ice: $-13.5\ \text{MPa/K}$, or $-0.0075\ \text{K/atm}$).
- **Symbol and naming splits:** Board items write "Clausius-Clapeyron" and "Joule-Thompson". Cengel uses $\alpha$ for compressibility and $a$ for Helmholtz function (others use $\kappa$ and $f$ or $A$) and calls $vT\beta^2/\alpha$ the Mayer relation (others reserve that for $c_p - c_v = R$).
- **Unit check on $vT\beta^2/\alpha$:** Entering $\alpha$ in $\text{Pa}^{-1}$ gives $\text{J}/(\text{kg}\cdot\text{K})$ (divide by $1000$ for $\text{kJ}$); $\alpha$ in $\text{kPa}^{-1}$ gives $\text{kJ}/(\text{kg}\cdot\text{K})$ directly.
- **Simple compressible limit and departures:** Maxwell relations apply only to simple compressible systems. Near the critical point, isothermal real-gas $\Delta h$ is nonzero and comes entirely from $-RT_{\text{cr}}(Z_{h2} - Z_{h1})$.
