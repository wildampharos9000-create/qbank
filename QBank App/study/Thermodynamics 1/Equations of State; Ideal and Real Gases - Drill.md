---
type: drill-set
generated: drill_to_md
drill: thermo1-equations-of-state-ideal-and-real
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Equations of State; Ideal and Real Gases"
companion: "[[Equations of State; Ideal and Real Gases - Reviewer]]"
tags:
  - drill
---
# Equations of State; Ideal and Real Gases - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Equations of State; Ideal and Real Gases - Reviewer]].

## Formulas from memory

> [!question]- EOS1F1. Four equivalent forms of the ideal-gas equation of state (unit-mass, total-mass, molar, and molar specific volume)
> $$Pv = RT, \qquad PV = mRT, \qquad PV = N R_u T, \qquad P\bar{v} = R_u T$$ with absolute $P$ (kPa or psia), $V$ ($\text{m}^3$ or $\text{ft}^3$), absolute $T$ (K or ${}^\circ\text{R}$), and $\bar{v} = V/N$.

> [!question]- EOS1F2. Characteristic gas constant $R$ from $R_u$ and $M$, mass-mole relation $m = MN$, and key values of $R_u$
> $$R = \frac{R_u}{M}, \qquad m = M N$$ $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)} = 0.08206\ \text{L}\cdot\text{atm/(mol}\cdot\text{K)} = 1545.37\ \text{ft}\cdot\text{lbf/(lbmol}\cdot{}^\circ\text{R)} = 1.98588\ \text{Btu/(lbmol}\cdot{}^\circ\text{R)}$.

> [!question]- EOS1F3. Combined (general) gas law and the three fixed-mass classical gas laws (Boyle, Charles, Gay-Lussac)
> $$\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2}$$ Boyle ($T = C$): $P_1 V_1 = P_2 V_2$; Charles ($P = C$): $V_1 / T_1 = V_2 / T_2$; Gay-Lussac ($V = C$): $P_1 / T_1 = P_2 / T_2$ (fixed mass, absolute $P$ and $T$).

> [!question]- EOS1F4. Avogadro's law mass ratio and characteristic gas-constant ratio at identical $P$, $T$, and $V$
> $$N_1 = N_2 \implies \frac{m_1}{m_2} = \frac{M_1}{M_2}, \qquad \frac{R_1}{R_2} = \frac{M_2}{M_1}$$ Equal volumes at the same $P$ and $T$ hold equal moles; heavier gases carry more mass and have smaller $R$.

> [!question]- EOS1F5. Mayer's relation, specific heat ratio $k$, and explicit formulas for $c_v$ and $c_p$ in terms of $R$ and $k$
> $$c_p - c_v = R, \qquad k = \frac{c_p}{c_v}, \qquad c_v = \frac{R}{k - 1}, \qquad c_p = \frac{k R}{k - 1}$$ Molar form: $\bar{c}_p - \bar{c}_v = R_u$. All specific heats and $R$ share the same unit, such as $\text{kJ/(kg}\cdot\text{K)}$.

> [!question]- EOS1F6. Ideal-gas changes in internal energy $\Delta U$, enthalpy $\Delta H$, and entropy $\Delta S$ (constant specific heats)
> $$\Delta U = m c_v (T_2 - T_1), \qquad \Delta H = m c_p (T_2 - T_1)$$ $$\Delta S = m c_v \ln\frac{T_2}{T_1} + m R \ln\frac{V_2}{V_1} = m c_p \ln\frac{T_2}{T_1} - m R \ln\frac{P_2}{P_1}$$ All three hold for any ideal-gas process.

> [!question]- EOS1F7. Compressibility factor $Z$, reduced pressure $P_R$, reduced temperature $T_R$, and pseudo-reduced specific volume $v_R$
> $$Z = \frac{Pv}{RT} = \frac{v_{\text{actual}}}{v_{\text{ideal}}}, \qquad P_R = \frac{P}{P_{\text{cr}}}, \qquad T_R = \frac{T}{T_{\text{cr}}}, \qquad v_R = \frac{v_{\text{actual}}}{R T_{\text{cr}} / P_{\text{cr}}}$$ All four ratios are dimensionless and use absolute $P$ and $T$.

> [!question]- EOS1F8. Van der Waals equation of state and its constants $a$ and $b$ from critical properties
> $$\left(P + \frac{a}{v^2}\right)(v - b) = RT, \qquad a = \frac{27 R^2 T_{\text{cr}}^2}{64 P_{\text{cr}}}, \qquad b = \frac{R T_{\text{cr}}}{8 P_{\text{cr}}}$$ with $a$ in $\text{kPa}\cdot\text{m}^6/\text{kg}^2$ and $b$ in $\text{m}^3/\text{kg}$ on a mass basis.

> [!question]- EOS1F9. Redlich-Kwong equation of state and its constants $a$ and $b$ from critical properties
> $$P = \frac{RT}{v - b} - \frac{a}{T^{1/2} v(v + b)}, \qquad a = \frac{0.42748 R^2 T_{\text{cr}}^{2.5}}{P_{\text{cr}}}, \qquad b = \frac{0.08664 R T_{\text{cr}}}{P_{\text{cr}}}$$ Two-constant gas-phase EOS with temperature-dependent attraction term.

> [!question]- EOS1F10. Gas-mixture mass fraction $\text{mf}_i$, mole fraction $y_i$, conversion between them, apparent molar mass $M_m$, and mixture gas constant $R_m$
> $$\text{mf}_i = \frac{m_i}{m_m} = y_i \frac{M_i}{M_m}, \qquad y_i = \frac{N_i}{N_m}, \qquad M_m = \sum y_i M_i = \frac{1}{\sum (\text{mf}_i / M_i)}, \qquad R_m = \frac{R_u}{M_m} = \sum \text{mf}_i R_i$$

> [!question]- EOS1F11. Dalton's law of additive pressures, Amagat's law of additive volumes, and the ideal-gas fraction identity
> $$P_m = \sum_{i=1}^{k} P_i(T_m, V_m), \qquad V_m = \sum_{i=1}^{k} V_i(T_m, P_m)$$ For ideal-gas mixtures: $$\frac{P_i}{P_m} = \frac{V_i}{V_m} = \frac{N_i}{N_m} = y_i \implies P_i = y_i P_m, \quad V_i = y_i V_m$$

> [!question]- EOS1F12. Mass-weighted mixture specific heats ($c_{p,m}, c_{v,m}, k_m$), Kay's rule pseudocritical properties, and entropy of mixing $\Delta S_{\text{mix}}$
> $$c_{p,m} = \sum \text{mf}_i c_{p,i}, \quad c_{v,m} = \sum \text{mf}_i c_{v,i}, \quad k_m = \frac{c_{p,m}}{c_{v,m}}$$ $$P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}, \quad T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}, \quad \Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i > 0$$


## Problems with fresh numbers

### EOS1P1

The gage pressure of an automobile tire is 180 kPa before a trip and 196 kPa after the trip at a location where atmospheric pressure is 100 kPa. Assuming constant tire volume, fixed air mass, and an initial air temperature of 23 $^\circ\text{C}$ (use $T(\text{K}) = t(^\circ\text{C}) + 273$), find the final air temperature.

> [!question]- Part 1. Find the final absolute temperature $T_2$ in K and Celsius temperature $t_2$ in $^\circ\text{C}$.
> **Hint**
>
> Convert both pressures to absolute ($P = P_{\text{gage}} + P_{\text{atm}}$) and use Gay-Lussac's law $T_2 = T_1 (P_2 / P_1)$.
>
> **Work**
>
> $P_1 = 180 + 100 = 280.0\ \text{kPa}$, $P_2 = 196 + 100 = 296.0\ \text{kPa}$, $T_1 = 23 + 273 = 296\ \text{K}$. $T_2 = 296 \times (296.0 / 280.0) = 312.91\ \text{K}$, so $t_2 = 312.91 - 273 = 39.91\ ^\circ\text{C}$.
>
> **Answer:** $T_2 = 312.9$ K; $t_2 = 39.91$ degC

### EOS1P2

A rigid 2.0 $\text{m}^3$ tank holds oxygen ($\text{O}_2$, $M = 32\ \text{kg/kmol}$, $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)}$) at 600 kPaa and 29 $^\circ\text{C}$. Oxygen is bled until the final state settles at 200 kPaa and 15 $^\circ\text{C}$. (Use $T(\text{K}) = t(^\circ\text{C}) + 273.15$.)

> [!question]- Part 1. Find the initial mass $m_1$ and the mass of oxygen discharged $\Delta m_{\text{out}}$ in kg.
> **Hint**
>
> Mass changes, so compute $R = R_u / M$, then evaluate $m_1 = P_1 V / (R T_1)$ and $m_2 = P_2 V / (R T_2)$ separately.
>
> **Work**
>
> $R = 8.31447 / 32 = 0.2598\ \text{kJ/(kg}\cdot\text{K)}$. $m_1 = (600)(2.0) / ((0.2598)(302.15)) = 15.285\ \text{kg}$; $m_2 = (200)(2.0) / ((0.2598)(288.15)) = 5.343\ \text{kg}$; $\Delta m_{\text{out}} = 15.285 - 5.343 = 9.943\ \text{kg}$.
>
> **Answer:** $m_1 = 15.285$ kg; $dm_out = 9.943$ kg

> [!question]- Part 2. Find the percentage of initial oxygen discharged.
> **Hint**
>
> $\text{Percent removed} = (\Delta m_{\text{out}} / m_1) \times 100\%$
>
> **Work**
>
> $\text{Percent removed} = (9.943 / 15.285) \times 100 = 65.05\%$.
>
> **Answer:** $Percent removed = 65.05$ %

### EOS1P3

A closed system contains 4.0 kg of an ideal gas with $R = 0.240\ \text{kJ/(kg}\cdot\text{K)}$ and $k = 1.41$. Its temperature changes from 160 $^\circ\text{C}$ to 60 $^\circ\text{C}$.

> [!question]- Part 1. Find the constant-volume specific heat $c_v$ and constant-pressure specific heat $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $c_v = R / (k - 1)$ and $c_p = k R / (k - 1) = c_v + R$.
>
> **Work**
>
> $c_v = 0.240 / (1.41 - 1) = 0.5854\ \text{kJ/(kg}\cdot\text{K)}$; $c_p = (1.41)(0.5854) = 0.8254\ \text{kJ/(kg}\cdot\text{K)}$.
>
> **Answer:** $c_v = 0.5854$ kJ/(kg*K); $c_p = 0.8254$ kJ/(kg*K)

> [!question]- Part 2. Find the internal energy change $\Delta U$ and enthalpy change $\Delta H$ in kJ (include sign if cooling).
> **Hint**
>
> $\Delta U = m c_v (T_2 - T_1)$ and $\Delta H = m c_p (T_2 - T_1)$ hold for any ideal-gas process.
>
> **Work**
>
> $\Delta T = 60 - 160 = -100\ \text{K}$. $\Delta U = (4.0)(0.5854)(-100) = -234.15\ \text{kJ}$; $\Delta H = (4.0)(0.8254)(-100) = -330.15\ \text{kJ}$.
>
> **Answer:** $dU = -234.15$ kJ; $dH = -330.15$ kJ

### EOS1P4

Refrigerant-134a ($R = 0.0815\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})$, $P_{\text{cr}} = 4.059\ \text{MPa}$, $T_{\text{cr}} = 374.2\ \text{K}$) is at 0.9 MPa and 64 $^\circ\text{C}$ (use $T = t + 273$). At this reduced state, the generalized compressibility chart gives $Z = 0.84$.

> [!question]- Part 1. Find the reduced pressure $P_R$ and reduced temperature $T_R$.
> **Hint**
>
> $P_R = P / P_{\text{cr}}$ and $T_R = T / T_{\text{cr}}$ with absolute $T$ in K.
>
> **Work**
>
> $P_R = 0.9 / 4.059 = 0.222$; $T = 64 + 273 = 337\ \text{K}$, so $T_R = 337 / 374.2 = 0.901$.
>
> **Answer:** $P_R = 0.2217$; $T_R = 0.9006$

> [!question]- Part 2. Find the ideal-gas specific volume $v_{\text{ideal}}$ and the $Z$-corrected specific volume $v$ in $\text{m}^3/\text{kg}$.
> **Hint**
>
> $v_{\text{ideal}} = R T / P$ (with $P$ in kPa) and $v = Z v_{\text{ideal}}$.
>
> **Work**
>
> $v_{\text{ideal}} = (0.0815)(337) / 900 = 0.03052\ \text{m}^3/\text{kg}$; $v = (0.84)(0.03052) = 0.02563\ \text{m}^3/\text{kg}$.
>
> **Answer:** $v_ideal = 0.03052$ m^3/kg; $v = 0.02563$ m^3/kg

### EOS1P5

Water vapor ($R = 0.5956\ \text{psia}\cdot\text{ft}^3/(\text{lbm}\cdot{}^\circ\text{R})$, $P_{\text{cr}} = 3200\ \text{psia}$, $T_{\text{cr}} = 1164.8\ {}^\circ\text{R}$) is at 550 $^\circ\text{F}$ and $v = 0.64\ \text{ft}^3/\text{lbm}$ (use $T({}^\circ\text{R}) = t({}^\circ\text{F}) + 460$).

> [!question]- Part 1. Find the ideal-gas pressure estimate $P_{\text{ideal}}$ in psia.
> **Hint**
>
> $P_{\text{ideal}} = R T / v$ with $T$ in ${}^\circ\text{R}$.
>
> **Work**
>
> $T = 550 + 460 = 1010\ {}^\circ\text{R}$; $P_{\text{ideal}} = (0.5956)(1010) / 0.64 = 939.9\ \text{psia}$.
>
> **Answer:** $P_ideal = 939.9$ psia

> [!question]- Part 2. Find the pseudo-reduced specific volume $v_R$ and reduced temperature $T_R$ needed to read the compressibility chart without iteration.
> **Hint**
>
> $v_R = v / (R T_{\text{cr}} / P_{\text{cr}})$ and $T_R = T / T_{\text{cr}}$.
>
> **Work**
>
> $v_R = (0.64)(3200) / ((0.5956)(1164.8)) = 2.952$; $T_R = 1010 / 1164.8 = 0.867$.
>
> **Answer:** $v_R = 2.952$; $T_R = 0.8671$

### EOS1P6

Nitrogen gas ($\text{N}_2$: $R = 0.2968\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})$, $T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3390\ \text{kPa}$) is at $T = 205\ \text{K}$ and $v = 0.00375\ \text{m}^3/\text{kg}$.

> [!question]- Part 1. Predict the pressure $P_{\text{ideal}}$ in kPa using the ideal-gas equation.
> **Hint**
>
> $P_{\text{ideal}} = R T / v$.
>
> **Work**
>
> $P_{\text{ideal}} = (0.2968)(205) / 0.00375 = 16,225.1\ \text{kPa}$.
>
> **Answer:** $P_ideal = 16,225$ kPa

> [!question]- Part 2. Predict the pressure $P_{\text{vdW}}$ in kPa using the Van der Waals equation of state.
> **Hint**
>
> Compute $a = 27 R^2 T_{\text{cr}}^2 / (64 P_{\text{cr}})$ and $b = R T_{\text{cr}} / (8 P_{\text{cr}})$, then $P = RT/(v - b) - a/v^2$.
>
> **Work**
>
> $a = 0.17459\ \text{m}^6\cdot\text{kPa}/\text{kg}^2$, $b = 0.001381\ \text{m}^3/\text{kg}$. $P_{\text{vdW}} = (0.2968)(205)/(0.00375 - 0.001381) - 0.17459/(0.00375)^2 = 13,269.2\ \text{kPa}$.
>
> **Answer:** $P_vdW = 13,269$ kPa

### EOS1P7

A nonreacting gas mixture consists of 8 kg of $\text{O}_2$ ($M = 32$), 9 kg of $\text{N}_2$ ($M = 28$), and 7 kg of $\text{CH}_4$ ($M = 16$). Use $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- Part 1. Find the mole fraction of methane $y_{\text{CH}_4}$.
> **Hint**
>
> Compute $N_i = m_i / M_i$ for each gas, sum $N_m = \sum N_i$, then $y_{\text{CH}_4} = N_{\text{CH}_4} / N_m$.
>
> **Work**
>
> $N_{\text{O}_2} = 8/32 = 0.2500$, $N_{\text{N}_2} = 9/28 = 0.3214$, $N_{\text{CH}_4} = 7/16 = 0.4375$; $N_m = 1.0089\ \text{kmol}$, so $y_{\text{CH}_4} = 0.4375 / 1.0089 = 0.4336$.
>
> **Answer:** $y_CH4 = 0.4336$

> [!question]- Part 2. Find the apparent molar mass $M_m$ in kg/kmol and the mixture gas constant $R_m$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $M_m = m_m / N_m$ and $R_m = R_u / M_m$.
>
> **Work**
>
> $m_m = 24\ \text{kg}$; $M_m = 24 / 1.0089 = 23.79\ \text{kg/kmol}$; $R_m = 8.314 / 23.79 = 0.350\ \text{kJ/(kg}\cdot\text{K)}$.
>
> **Answer:** $M_m = 23.79$ kg/kmol; $R_m = 0.3495$ kJ/(kg*K)

### EOS1P8

An ideal-gas mixture at 140 kPaa has a gravimetric (mass) analysis of 26% $\text{CO}_2$ ($M = 44$, $c_p = 0.846$, $c_v = 0.657\ \text{kJ/(kg}\cdot\text{K)}$) and 74% $\text{N}_2$ ($M = 28$, $c_p = 1.039$, $c_v = 0.743\ \text{kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the mole fraction $y_{\text{CO}_2}$ and partial pressure $P_{\text{CO}_2}$ in kPaa.
> **Hint**
>
> On a 1 kg basis, $N_i = \text{mf}_i / M_i$, $y_{\text{CO}_2} = N_{\text{CO}_2} / N_m$, and $P_{\text{CO}_2} = y_{\text{CO}_2} P_m$.
>
> **Work**
>
> $N_{\text{CO}_2} = 0.26/44 = 0.005909$, $N_{\text{N}_2} = 0.74/28 = 0.026429$, $N_m = 0.032338$; $y_{\text{CO}_2} = 0.1827$ and $P_{\text{CO}_2} = (0.1827)(140) = 25.58\ \text{kPaa}$.
>
> **Answer:** $y_CO2 = 0.1827$; $P_CO2 = 25.58$ kPaa

> [!question]- Part 2. Find the mixture constant-pressure specific heat $c_{p,m}$ in $\text{kJ/(kg}\cdot\text{K)}$ and specific heat ratio $k_m$.
> **Hint**
>
> Weight mass-based specific heats by mass fractions: $c_{p,m} = \sum \text{mf}_i c_{p,i}$, $c_{v,m} = \sum \text{mf}_i c_{v,i}$, $k_m = c_{p,m}/c_{v,m}$.
>
> **Work**
>
> $c_{p,m} = (0.26)(0.846) + (0.74)(1.039) = 0.9888\ \text{kJ/(kg}\cdot\text{K)}$; $c_{v,m} = (0.26)(0.657) + (0.74)(0.743) = 0.7206\ \text{kJ/(kg}\cdot\text{K)}$; $k_m = 0.9888/0.7206 = 1.372$.
>
> **Answer:** $c_p,m = 0.9888$ kJ/(kg*K); $k_m = 1.372$


## Terms

> [!question]- EOS1T1. Equation of state
> Any mathematical relation $f(P, v, T) = 0$ connecting the pressure, specific volume, and temperature of a substance at equilibrium states.

> [!question]- EOS1T2. Ideal (perfect) gas
> An idealized substance that strictly obeys $Pv = RT$ and Boyle's and Charles' laws at all temperatures and pressures, with internal energy depending on temperature alone.

> [!question]- EOS1T3. Molar mass ($M$)
> The mass of one mole of a substance ($m = MN$). It has the same numerical value in SI ($\text{kg/kmol}$) and English ($\text{lbm/lbmol}$) units.

> [!question]- EOS1T4. Universal vs. characteristic gas constant ($R_u$ vs. $R$)
> $R_u$ is the molar proportionality constant identical for all ideal gases, whereas $R = R_u / M$ is the mass-basis proportionality constant for one specific gas.

> [!question]- EOS1T5. Compressibility factor ($Z$)
> The dimensionless ratio $Z = Pv/(RT) = v_{\text{actual}}/v_{\text{ideal}}$ measuring deviation from ideal-gas behavior ($Z = 1$ for an ideal gas).

> [!question]- EOS1T6. Principle of Corresponding States
> All gases have approximately the same compressibility factor $Z$ when evaluated at the same reduced pressure $P_R = P/P_{\text{cr}}$ and reduced temperature $T_R = T/T_{\text{cr}}$.

> [!question]- EOS1T7. Pseudo-reduced specific volume ($v_R$)
> Specific volume normalized by $R T_{\text{cr}} / P_{\text{cr}}$ (not by $v_{\text{cr}}$) so $P_R$ or $T_R$ can be read directly from the generalized compressibility chart without trial-and-error.

> [!question]- EOS1T8. Gravimetric vs. molar (volumetric) analysis
> Gravimetric analysis specifies gas-mixture composition by mass fractions ($\text{mf}_i = m_i/m_m$), whereas molar or volumetric analysis specifies it by mole fractions ($y_i = N_i/N_m$).

> [!question]- EOS1T9. Dalton's law vs. Amagat's law
> Dalton's law sums component pressures evaluated at $(T_m, V_m)$, whereas Amagat's law sums component volumes evaluated at $(T_m, P_m)$. Both are exact for ideal-gas mixtures.

> [!question]- EOS1T10. Kay's rule
> A real-gas mixture approximation (within about $10\%$) that treats the mixture as a pseudopure gas using mole-weighted pseudocritical properties $P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}$ and $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$.


## Theory check

> [!question]- EOS1C1. Why is $\Delta u = c_{v,\text{avg}}(T_2 - T_1)$ still valid during a constant-pressure expansion of an ideal gas?
> For an ideal gas, internal energy is a state property depending on temperature alone ($u = u(T)$). The subscript $v$ identifies $du/dT$, not a restriction on the process path; only heat transfer $Q$ depends on the path.

> [!question]- EOS1C2. When can water vapor be modeled as an ideal gas within $0.1\%$ error, and why does $Pv = RT$ fail for boiler steam?
> Below $10\ \text{kPa}$ (such as atmospheric humidity in psychrometrics), water vapor obeys $Pv = RT$ within $0.1\%$. High-pressure boiler steam sits close to saturation and the critical point, where ideal-gas error reaches $20$ to $150\%$.

> [!question]- EOS1C3. What physical effects cause $Z < 1$ versus $Z > 1$, and in which reduced-property regions does $Z \approx 1$?
> Intermolecular attraction pulls molecules closer so $v < v_{\text{ideal}}$ ($Z < 1$), whereas finite molecular volume resists compression at high pressure so $v > v_{\text{ideal}}$ ($Z > 1$). Gases approach $Z \approx 1$ at very low pressure ($P_R \ll 1$) or high temperature ($T_R > 2$).

> [!question]- EOS1C4. An air tank at $30\ \text{psig}$ and $50{}^\circ\text{F}$ warms to $100{}^\circ\text{F}$ at constant volume. Why does its gage pressure NOT double?
> Both pressure and temperature must be absolute. Absolute temperature rises only from $510{}^\circ\text{R}$ to $560{}^\circ\text{R}$ (under $10\%$), and $P_1 = 44.7\ \text{psia}$ rises to $49.08\ \text{psia}$ ($34.4\ \text{psig}$), not $60\ \text{psig}$.

> [!question]- EOS1C5. What do constants $a$ and $b$ represent in the Van der Waals EOS, and why is solving for $v$ harder than solving for $P$?
> $a/v^2$ corrects for intermolecular attraction and $b$ corrects for the finite volume occupied by molecules. Given $(T, v)$, $P$ is explicit, whereas given $(P, T)$, the equation is cubic (implicit) in $v$ and requires iteration.

> [!question]- EOS1C6. In an ideal-gas mixture of $50\%$ $\text{H}_2$ ($M = 2$) and $50\%$ $\text{O}_2$ ($M = 32$) by mass, which gas exerts the higher partial pressure?
> Hydrogen, by a $16:1$ ratio ($y_{\text{H}_2} = 16/17 = 94.1\%$). Equal mass yields $16$ times as many moles of light $\text{H}_2$, and partial pressure tracks mole fraction, never mass fraction.

> [!question]- EOS1C7. Why do mixture $c_{p,m}$ and $c_{v,m}$ (in $\text{kJ/(kg}\cdot\text{K)}$) use mass fractions while partial pressure $P_i$ and $M_m$ use mole fractions?
> Mass-basis intensive properties ($u_m, h_m, c_{p,m}, c_{v,m}, R_m$) weight per-kg component values by each component's share of total mass ($\text{mf}_i$), whereas $P_i$, $V_i$, and $M_m = \sum y_i M_i$ count molecules via mole fractions ($y_i$).

> [!question]- EOS1C8. For real-gas mixtures at high pressure, why is Amagat's law with individual $Z_i(T_m, P_m)$ usually more accurate than Dalton's law with $Z_i(T_m, V_m)$?
> Evaluating each $Z_i$ at total mixture pressure $P_m$ under Amagat's law reflects the tighter intermolecular spacing caused by all molecules present, whereas Dalton's law ignores other species when evaluating $Z_i$ at $(T_m, V_m)$.
