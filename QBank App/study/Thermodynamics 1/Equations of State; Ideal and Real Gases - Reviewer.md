---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Ideal gases & processes"
drill: thermo1-equations-of-state-ideal-and-real
lesson: "Equations of State; Ideal and Real Gases"
board-subject: PIPE
tags:
  - thermodynamics-1
  - reviewer
  - ideal-gases-and-processes
---

# Equations of State; Ideal and Real Gases - Reviewer

> [!abstract] What this lesson asks for
> - Solve ideal-gas state and process problems using $Pv = RT$, $PV = mRT = N R_u T$, and the combined/classical gas laws (Boyle, Charles, Gay-Lussac, Avogadro).
> - Convert between universal gas constant $R_u$, characteristic gas constant $R$, molar mass $M$, specific heats ($c_p, c_v$), and specific heat ratio $k$.
> - Evaluate ideal-gas $\Delta u$, $\Delta h$, and $\Delta s$ for any process path.
> - Apply the compressibility factor $Z$, reduced properties ($P_R, T_R$), pseudo-reduced volume $v_R$, and named real-gas equations of state (Van der Waals, Redlich-Kwong, Beattie-Bridgeman, BWR, Virial).
> - Convert gravimetric and molar/volumetric analyses of nonreacting gas mixtures and compute $M_m$, $R_m$, partial pressures, $c_{p,m}$, $c_{v,m}$, $k_m$, and real-gas mixture volume.

Full treatment, derivations, and all worked steps: [[Equations of State; Ideal and Real Gases]].

## 1. Terms

- **Equation of state:** A mathematical relation $f(P, v, T) = 0$ connecting pressure, specific volume, and temperature of a substance at equilibrium states.
- **Ideal (perfect) gas:** An idealized gas that strictly obeys $Pv = RT$ and Boyle's and Charles' laws at all temperatures and pressures, with internal energy depending on temperature alone. Real gases follow this model within about $1\%$ when density is low (far above $T_{\text{cr}}$ or far below $P_{\text{cr}}$); water vapor below $10\ \text{kPa}$ obeys it within $0.1\%$.
- **Molar mass ($M$):** The mass of one mole of a substance ($m = MN$). It has the same numerical value in SI ($\text{kg/kmol}$) and English ($\text{lbm/lbmol}$) units.
- **Universal vs. characteristic gas constant ($R_u$ vs. $R$):** $R_u$ is identical for all ideal gases on a molar basis, while $R = R_u / M$ applies on a mass basis to one specific gas.
- **Specific heats ($c_v, c_p$) and ratio ($k$):** For an ideal gas, $c_v = du/dT$ and $c_p = dh/dT$ depend on $T$ only, and $k = c_p / c_v$ is dimensionless (about $1.667$ monatomic, $1.40$ diatomic/air, $1.29\text{–}1.33$ triatomic/polyatomic).
- **Compressibility factor ($Z$):** The dimensionless ratio $Z = v_{\text{actual}}/v_{\text{ideal}} = Pv/(RT)$. $Z = 1$ for an ideal gas, $Z < 1$ when molecular attraction dominates, and $Z > 1$ when finite molecular volume dominates.
- **Principle of Corresponding States:** All gases have approximately the same $Z$ at the same reduced pressure $P_R = P/P_{\text{cr}}$ and reduced temperature $T_R = T/T_{\text{cr}}$.
- **Pseudo-reduced specific volume ($v_R$):** Specific volume normalized by $RT_{\text{cr}}/P_{\text{cr}}$ (not by $v_{\text{cr}}$) so $P_R$ or $T_R$ can be read from the compressibility chart without iteration.
- **Gravimetric vs. molar/volumetric analysis:** Gravimetric analysis lists mass fractions ($\text{mf}_i = m_i/m_m$). Molar or volumetric analysis lists mole fractions ($y_i = N_i/N_m$), which equal volume and pressure fractions for ideal-gas mixtures.
- **Dalton's vs. Amagat's law:** Dalton's law sums component pressures evaluated at $(T_m, V_m)$; Amagat's law sums component volumes evaluated at $(T_m, P_m)$. Both are exact for ideal gases.
- **Kay's rule:** Treats a real-gas mixture as a pseudopure gas using mole-weighted pseudocritical properties $P'_{\text{cr},m}$ and $T'_{\text{cr},m}$ (accuracy about $10\%$).

| Classical law | Held constant | Relation (fixed mass) |
| :---- | :---- | :---- |
| **Boyle's law** | $T$ | $P_1 V_1 = P_2 V_2$ |
| **Charles' law** | $P$ | $V_1/T_1 = V_2/T_2$ |
| **Gay-Lussac's law** | $V$ | $P_1/T_1 = P_2/T_2$ |
| **Avogadro's law** | Same $P, T, V$ | $N_1 = N_2,; m_1/m_2 = M_1/M_2,; R_1/R_2 = M_2/M_1$ |

![[1.4-01-ideal-gas-validity.png|420]]
*Left: ideal-gas isotherms on $P$-$v$. Right: reduced-property map showing the ideal-gas region versus high error near the critical point. From Çengel Ch. 3.*

## 2. Formulas

**Ideal-gas EOS and constants** ($P$ absolute in $\text{kPa}$ or $\text{psia}$, $V$ in $\text{m}^3$ or $\text{ft}^3$, $T$ absolute in $\text{K}$ or ${}^\circ\text{R}$):

$$Pv = RT \qquad PV = mRT = NR_u T \qquad P\bar{v} = R_u T \qquad \frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2}$$

$$R = \frac{R_u}{M} \qquad m = MN$$

Board constants: $R_u = 8.31447\ \text{kJ}/(\text{kmol}\cdot\text{K}) = 0.08206\ \text{L}\cdot\text{atm}/(\text{mol}\cdot\text{K}) = 1545.37\ \text{ft}\cdot\text{lbf}/(\text{lbmol}\cdot{}^\circ\text{R}) = 1.98588\ \text{Btu}/(\text{lbmol}\cdot{}^\circ\text{R}) = 10.7316\ \text{psia}\cdot\text{ft}^3/(\text{lbmol}\cdot{}^\circ\text{R})$. Air ($M = 28.97$): $R = 0.2870\ \text{kJ}/(\text{kg}\cdot\text{K}) = 53.34\ \text{ft}\cdot\text{lbf}/(\text{lbm}\cdot{}^\circ\text{R})$, $c_p = 1.005\ \text{kJ}/(\text{kg}\cdot\text{K})$, $c_v = 0.718\ \text{kJ}/(\text{kg}\cdot\text{K})$, $k = 1.400$. Oxygen ($M = 32$): $R = 0.2598\ \text{kJ}/(\text{kg}\cdot\text{K})$. Conversion: $1\ \text{Btu} = 778.17\ \text{ft}\cdot\text{lbf}$.

**Specific heats, Mayer's relation, and property changes** ($c_p, c_v, R$ in $\text{kJ}/(\text{kg}\cdot\text{K})$ or $\text{Btu}/(\text{lbm}\cdot{}^\circ\text{R})$):

$$c_p - c_v = R \qquad k = \frac{c_p}{c_v} \qquad c_v = \frac{R}{k - 1} \qquad c_p = \frac{kR}{k - 1}$$

$$\Delta u = c_{v,\text{avg}}(T_2 - T_1) \qquad \Delta h = c_{p,\text{avg}}(T_2 - T_1)$$

$$\Delta s = c_p \ln\frac{T_2}{T_1} - R\ln\frac{P_2}{P_1} = c_v \ln\frac{T_2}{T_1} + R\ln\frac{v_2}{v_1}$$

![[1.4-02-specific-heats.png|420]]
*Molar ideal-gas specific heat $\bar{c}_{p0}(T)$ for monatomic, diatomic, and polyatomic gases, and midpoint averaging over $[T_1, T_2]$. From Çengel Table A-2.*

**Compressibility factor and reduced properties** (dimensionless; $P, T$ absolute):

$$Z = \frac{Pv}{RT} = \frac{v_{\text{actual}}}{v_{\text{ideal}}} \qquad P_R = \frac{P}{P_{\text{cr}}} \qquad T_R = \frac{T}{T_{\text{cr}}} \qquad v_R = \frac{v_{\text{actual}}}{R T_{\text{cr}}/P_{\text{cr}}}$$

![[1.4-03-compressibility-chart.png|420]]
*Generalized compressibility chart isotherms. Gases approach $Z = 1$ at low $P_R$ or high $T_R$, and dip lowest near $P_R \approx 1, T_R \approx 1$. From Çengel Fig. A-15.*

**Real-gas equations of state** (gas phase only; mass basis uses $v, R$, molar basis uses $\bar{v}, R_u$):

- Van der Waals (2 constants): $\left(P + \dfrac{a}{v^2}\right)(v - b) = RT$, with $a = \dfrac{27 R^2 T_{\text{cr}}^2}{64 P_{\text{cr}}}$, $b = \dfrac{R T_{\text{cr}}}{8 P_{\text{cr}}}$.
- Redlich-Kwong (2 constants): $P = \dfrac{RT}{v-b} - \dfrac{a}{T^{1/2}v(v+b)}$, with $a = \dfrac{0.42748 R^2 T_{\text{cr}}^{2.5}}{P_{\text{cr}}}$, $b = \dfrac{0.08664 R T_{\text{cr}}}{P_{\text{cr}}}$.
- Beattie-Bridgeman (5 constants, $\rho \le 0.8,\rho_{\text{cr}}$): $P = \dfrac{R_u T}{\bar{v}^2}\left(1 - \dfrac{c}{\bar{v}T^3}\right)(\bar{v} + B) - \dfrac{A}{\bar{v}^2}$, where $A = A_0(1 - a/\bar{v})$, $B = B_0(1 - b/\bar{v})$ ($\bar{v}$ in $\text{m}^3/\text{kmol}$, $P$ in $\text{kPa}$, $T$ in $\text{K}$).
- BWR (8 constants, $\rho \le 2.5,\rho_{\text{cr}}$) and Virial series: $P = \dfrac{RT}{v} + \dfrac{a(T)}{v^2} + \dfrac{b(T)}{v^3} + \dots$

![[1.4-04-eos-comparison.png|420]]
*Pressure-volume isotherms for nitrogen at $175\ \text{K}$ from five equations of state compared with the experimental state. From Çengel Example 3-13.*

**Nonreacting gas mixtures** ($\sum \text{mf}_i = 1$, $\sum y_i = 1$):

$$\text{mf}_i = \frac{m_i}{m_m} = y_i \frac{M_i}{M_m} \qquad y_i = \frac{N_i}{N_m} = \frac{P_i}{P_m} = \frac{V_i}{V_m}$$

$$M_m = \frac{m_m}{N_m} = \sum y_i M_i = \frac{1}{\sum (\text{mf}_i/M_i)} \qquad R_m = \frac{R_u}{M_m} = \sum \text{mf}_i R_i$$

$$c_{p,m} = \sum \text{mf}_i c_{p,i} \qquad c_{v,m} = \sum \text{mf}_i c_{v,i} \qquad k_m = \frac{c_{p,m}}{c_{v,m}}$$

Real-gas mixtures: $Z_m = \sum y_i Z_i$; Kay's rule: $P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}$ and $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$. Entropy of mixing: $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i > 0$.

![[1.4-05-gas-mixtures.png|420]]
*Left: Dalton's additive pressures vs. Amagat's additive volumes. Right: mass vs. mole fractions for $\text{O}_2, \text{N}_2, \text{CH}_4$. From Çengel Example 13-1.*

## 3. Worked answers

**1. Rigid tire temperature rise (Gay-Lussac).** Given: $P_{g1} = 210\ \text{kPa}$, $P_{g2} = 220\ \text{kPa}$, $P_{\text{atm}} = 95\ \text{kPa}$, $t_1 = 25{}^\circ\text{C}$, constant $V$ and $m$. $P_1 = 210 + 95 = 305\ \text{kPa}$, $P_2 = 220 + 95 = 315\ \text{kPa}$ $T_1 = 25 + 273 = 298\ \text{K}$ $T_2 = T_1 (P_2 / P_1) = (298\ \text{K})(315/305) = \boxed{307.8\ \text{K}\ (34.8{}^\circ\text{C})}$

**2. Oxygen bled from a rigid tank ($m_1 \neq m_2$).** Given: $V = 1.5\ \text{m}^3$, $M = 32\ \text{kg/kmol}$, $P_1 = 600\ \text{kPaa}$, $t_1 = 27{}^\circ\text{C}$, $P_2 = 220\ \text{kPaa}$, $t_2 = 20{}^\circ\text{C}$. $R = R_u / M = 8.31447 / 32 = 0.2598\ \text{kJ}/(\text{kg}\cdot\text{K})$ $m_1 = \dfrac{(600\ \text{kPa})(1.5\ \text{m}^3)}{(0.25983\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K}))(300.15\ \text{K})} = 11.540\ \text{kg}$ $m_2 = \dfrac{(220\ \text{kPa})(1.5\ \text{m}^3)}{(0.25983\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K}))(293.15\ \text{K})} = 4.333\ \text{kg}$ $\Delta m_{\text{out}} = 11.540 - 4.333 = \boxed{7.208\ \text{kg}\ (62.46\%)}$

**3. Specific heats, $\Delta U$, and $\Delta H$ from $R$ and $k$.** Given: $m = 2.5\ \text{kg}$, $R = 0.320\ \text{kJ}/(\text{kg}\cdot\text{K})$, $k = 1.35$, $30{}^\circ\text{C} \to 180{}^\circ\text{C}$. $c_v = R/(k - 1) = 0.320 / 0.35 = \boxed{0.9143\ \text{kJ}/(\text{kg}\cdot\text{K})}$ $c_p = k c_v = (1.35)(0.9143) = \boxed{1.2343\ \text{kJ}/(\text{kg}\cdot\text{K})}$ $\Delta U = m c_v \Delta T = (2.5\ \text{kg})(0.9143)(150\ \text{K}) = \boxed{342.86\ \text{kJ}}$ $\Delta H = m c_p \Delta T = (2.5\ \text{kg})(1.2343)(150\ \text{K}) = \boxed{462.86\ \text{kJ}}$

**4. R-134a specific volume via $Z$-chart.** Given: $P = 1\ \text{MPa}$, $t = 50{}^\circ\text{C}$, $R = 0.0815\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})$, $P_{\text{cr}} = 4.059\ \text{MPa}$, $T_{\text{cr}} = 374.2\ \text{K}$, $v_{\text{actual}} = 0.021796\ \text{m}^3/\text{kg}$. $v_{\text{ideal}} = (0.0815)(323\ \text{K})/(1000\ \text{kPa}) = 0.026325\ \text{m}^3/\text{kg}\ (+20.8\%)$ $P_R = 1.0/4.059 = 0.246$, $T_R = 323/374.2 = 0.863 \implies Z \approx 0.84$ $v = Z v_{\text{ideal}} = (0.84)(0.026325) = \boxed{0.022113\ \text{m}^3/\text{kg}\ (+1.45\%)}$

**5. Nitrogen pressure via EOS (actual $= 10{,}000\ \text{kPa}$).** Given: $T = 175\ \text{K}$, $v = 0.00375\ \text{m}^3/\text{kg}$, $R = 0.2968\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})$, $T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3390\ \text{kPa}$. $P_{\text{ideal}} = (0.2968)(175)/0.00375 = \boxed{13{,}851\ \text{kPa}\ (+38.5\%)}$ $a = 27(0.2968)^2(126.2)^2/(64 \cdot 3390) = 0.17459$, $b = (0.2968)(126.2)/(8 \cdot 3390) = 0.001381$ $P_{\text{vdW}} = \dfrac{(0.2968)(175)}{0.00375 - 0.001381} - \dfrac{0.17459}{(0.00375)^2} = \boxed{9510\ \text{kPa}\ (-4.9\%)}$ (Redlich-Kwong gives $P = 10{,}088\ \text{kPa}$, $+0.88\%$.)

**6. Partial pressure and $c_{p,m}, c_{v,m}, k_m$ from gravimetric analysis.** Given: $35\%\ \text{CO}_2$ ($M = 44$, $c_p = 0.846$, $c_v = 0.657$) and $65\%\ \text{N}2$ ($M = 28$, $c_p = 1.039$, $c_v = 0.743$) by mass at $P_m = 101\ \text{kPaa}$. Basis: $1\ \text{kg}$. $N{\text{CO}2} = 0.35/44 = 0.007955\ \text{kmol}$, $N{\text{N}2} = 0.65/28 = 0.023214\ \text{kmol}$, $N_m = 0.031169\ \text{kmol}$ $y{\text{CO}2} = 0.007955/0.031169 = 0.2552 \implies P{\text{CO}2} = (0.2552)(101) = \boxed{25.78\ \text{kPaa}}$ $M_m = 1/0.031169 = \boxed{32.08\ \text{kg/kmol}}$, $R_m = 8.31447/32.083 = \boxed{0.2592\ \text{kJ}/(\text{kg}\cdot\text{K})}$ $c{p,m} = 0.35(0.846) + 0.65(1.039) = \boxed{0.9715\ \text{kJ}/(\text{kg}\cdot\text{K})}$ $c_{v,m} = 0.35(0.657) + 0.65(0.743) = \boxed{0.7129\ \text{kJ}/(\text{kg}\cdot\text{K})}$, $k_m = 0.9715/0.7129 = \boxed{1.363}$

**7. Real-gas mixture volume (Kay's rule and Amagat's law).** Given: $2\ \text{kmol}\ \text{N}_2$ ($T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3.39\ \text{MPa}$) and $6\ \text{kmol}\ \text{CO}_2$ ($T_{\text{cr}} = 304.2\ \text{K}$, $P_{\text{cr}} = 7.39\ \text{MPa}$) at $300\ \text{K}$ and $15\ \text{MPa}$. $y_{\text{N}_2} = 0.25$, $y_{\text{CO}_2} = 0.75$, $N_m = 8\ \text{kmol}$ $V_{\text{ideal}} = (8)(8.314)(300)/15{,}000 = \boxed{1.330\ \text{m}^3}$ Kay: $T'_{\text{cr},m} = 259.7\ \text{K}$, $P'_{\text{cr},m} = 6.39\ \text{MPa}$, $T_R = 1.16$, $P_R = 2.35 \implies Z_m \approx 0.49$, $V_m = \boxed{0.652\ \text{m}^3}$ Amagat: $Z_{\text{N}_2} \approx 1.02$, $Z_{\text{CO}_2} \approx 0.30 \implies Z_m = 0.25(1.02) + 0.75(0.30) = 0.48$, $V_m = \boxed{0.639\ \text{m}^3}$

## 4. Traps

1. **Gauge pressure and relative temperature in gas laws:** Never plug `psig`, `kPag`, ${}^\circ\text{C}$, or ${}^\circ\text{F}$ into $PV = mRT$ or ratios. Always add $P_{\text{atm}}$ and convert to $\text{K}$ or ${}^\circ\text{R}$. Only $\Delta T$ matches between ${}^\circ\text{C}$ and $\text{K}$ (or ${}^\circ\text{F}$ and ${}^\circ\text{R}$).
2. **Combined gas law on a leaking or vented tank:** $P_1 V_1/T_1 = P_2 V_2/T_2$ requires constant mass. When gas enters or leaves, calculate $m_1$ and $m_2$ separately.
3. **$R_u$ unit slips:** Use $0.08206 \approx 0.0821\ \text{L}\cdot\text{atm}/(\text{mol}\cdot\text{K})$, never $0.821$. In English units, $1545.37\ \text{ft}\cdot\text{lbf}/(\text{lbmol}\cdot{}^\circ\text{R})$ is per **lbmol**, not per lbm; divide by $M$ before multiplying by mass in $\text{lbm}$.
4. **Lower-case $k$ vs. capital $\text{K}$:** $k = c_p/c_v$ is dimensionless; $\text{K}$ is Kelvin.
5. **Gay-Lussac vs. Charles naming:** Constant-volume $P \propto T$ is Gay-Lussac's (Amontons') law; constant-pressure $V \propto T$ is Charles' law, even when older local reviewers group them together.
6. **Path-independence of $\Delta u$ and $\Delta h$:** For an ideal gas, $\Delta u = c_v \Delta T$ and $\Delta h = c_p \Delta T$ hold for **every** process, not just constant volume or constant pressure.
7. **One-term entropy change:** Never drop $-R\ln(P_2/P_1)$ or $+R\ln(v_2/v_1)$ in $\Delta s$ for a general ideal-gas process. For mixture components, use partial pressures $P_{i,2}/P_{i,1}$ whenever composition changes.
8. **Ideal-gas law on boiler steam or refrigerants:** Near saturation or the critical point, ideal-gas error reaches $20\text{–}150\%$. Use steam/refrigerant tables or the $Z$-chart.
9. **$v_R$ denominator:** Pseudo-reduced volume divides $v_{\text{actual}}$ by $RT_{\text{cr}}/P_{\text{cr}}$, never by $v_{\text{cr}}$.
10. **Mixing mass and mole fractions:** Partial pressure $P_i = y_i P_m$ and $V_i = y_i V_m$ use **mole fractions**; mass-based $c_{p,m}$ and $c_{v,m}$ use **mass fractions**.
11. **Molar basis in real-gas EOS:** Çengel Table 3-4 constants for Beattie-Bridgeman and BWR require $\bar{v} = Mv$ in $\text{m}^3/\text{kmol}$, $P$ in $\text{kPa}$, $T$ in $\text{K}$, and $R_u = 8.314$.
