---
type: drill-set
generated: drill_to_md
drill: thermo2-non-reacting-gas-mixtures-dalton
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Non-Reacting Gas Mixtures (Dalton and Amagat Laws)"
companion: "[[Non-Reacting Gas Mixtures (Dalton and Amagat Laws) - Reviewer]]"
tags:
  - drill
---
# Non-Reacting Gas Mixtures (Dalton and Amagat Laws) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws) - Reviewer]].

## Formulas from memory

> [!question]- GMF1. Mass fraction $\text{mf}_i$ and mole fraction $y_i$ of component $i$ in a gas mixture
> $$\text{mf}_i = \frac{m_i}{m_m}, \qquad y_i = \frac{N_i}{N_m}$$ with $\sum_{i=1}^{k} \text{mf}_i = 1$ and $\sum_{i=1}^{k} y_i = 1$ (dimensionless).

> [!question]- GMF2. Conversion between mass fraction $\text{mf}_i$ and mole fraction $y_i$
> $$\text{mf}_i = y_i \frac{M_i}{M_m}$$ where $M_i$ is the component molar mass and $M_m$ is the apparent molar mass of the mixture (both in $\text{kg/kmol}$).

> [!question]- GMF3. Apparent (average) molar mass $M_m$ from mole fractions and from mass fractions
> $$M_m = \frac{m_m}{N_m} = \sum_{i=1}^{k} y_i M_i = \frac{1}{\sum_{i=1}^{k} (\text{mf}_i / M_i)}$$ in $\text{kg/kmol}$.

> [!question]- GMF4. Mixture gas constant $R_m$ from $M_m$ and from component gas constants $R_i$
> $$R_m = \frac{R_u}{M_m} = \sum_{i=1}^{k} \text{mf}_i R_i$$ in $\text{kJ/(kg}\cdot\text{K)}$, with $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- GMF5. Dalton's law of additive pressures and Amagat's law of additive volumes (general form)
> Dalton: $$P_m = \sum_{i=1}^{k} P_i(T_m, V_m)$$ Amagat: $$V_m = \sum_{i=1}^{k} V_i(T_m, P_m)$$ where $P_m$ is absolute pressure ($\text{kPa}$) and $V_m$ is total volume ($\text{m}^3$).

> [!question]- GMF6. Central ideal-gas mixture identity linking pressure fraction, volume fraction, and mole fraction
> $$\frac{P_i}{P_m} = \frac{V_i}{V_m} = \frac{N_i}{N_m} = y_i$$ so $P_i = y_i P_m$ (partial pressure) and $V_i = y_i V_m$ (partial volume).

> [!question]- GMF7. Real-gas mixture compressibility factor $Z_m$ and Kay's rule pseudocritical properties
> $$P_m V_m = Z_m N_m R_u T_m, \quad Z_m = \sum_{i=1}^{k} y_i Z_i$$ Kay's rule: $$T'_{\text{cr},m} = \sum_{i=1}^{k} y_i T_{\text{cr},i}, \quad P'_{\text{cr},m} = \sum_{i=1}^{k} y_i P_{\text{cr},i}$$

> [!question]- GMF8. Van der Waals equation-of-state mixing rules for mixture constants $a_m$ and $b_m$
> $$a_m = \left(\sum_{i=1}^{k} y_i a_i^{1/2}\right)^2, \qquad b_m = \sum_{i=1}^{k} y_i b_i$$ where $a_m$ captures pairwise attraction and $b_m$ captures excluded molecular volume.

> [!question]- GMF9. Mixture specific heats $c_{p,m}$, $c_{v,m}$, Mayer's relation, and specific heat ratio $k_m$
> $$c_{p,m} = \sum_{i=1}^{k} \text{mf}_i c_{p,i}, \quad c_{v,m} = \sum_{i=1}^{k} \text{mf}_i c_{v,i}, \quad c_{p,m} - c_{v,m} = R_m, \quad k_m = \frac{c_{p,m}}{c_{v,m}}$$

> [!question]- GMF10. Final equilibrium temperature $T_m$ for adiabatic mixing in an insulated rigid tank vs. a steady-flow mixing chamber
> Rigid tank ($\Delta U = 0$): $$T_m = \frac{\sum m_i c_{v,i} T_i}{\sum m_i c_{v,i}}$$ Steady-flow chamber ($\Delta H = 0$): $$T_m = \frac{\sum \dot{m}_i c_{p,i} T_i}{\sum \dot{m}_i c_{p,i}}$$

> [!question]- GMF11. Entropy of mixing $\Delta S_{\text{mix}}$ and minimum reversible work of separation $W_{\text{min,sep}}$ for distinct ideal gases at equal $T$ and $P$
> $$\Delta S_{\text{mix}} = -R_u \sum_{i=1}^{k} N_i \ln y_i > 0$$ $$W_{\text{min,sep}} = X_{\text{dest}} = T_0 \Delta S_{\text{mix}} = -R_u T_0 \sum_{i=1}^{k} N_i \ln y_i$$

> [!question]- GMF12. Real-gas mixture molar enthalpy change via enthalpy departure and Dalton-law moist-air humidity ratio $\omega$
> Real-gas departure: $$\bar{h}_{m,2} - \bar{h}_{m,1} = (\bar{h}_{m,2}^* - \bar{h}_{m,1}^*) - R_u T'_{\text{cr},m}(Z_{h,2} - Z_{h,1})$$ Moist air: $$P = P_a + P_v, \quad \omega = 0.622\frac{P_v}{P - P_v}, \quad \phi = \frac{P_v}{P_g(T)}$$


## Problems with fresh numbers

### GMP1

A non-reacting gas mixture consists of 3 kg of $\text{O}_2$ ($M = 32\ \text{kg/kmol}$), 12 kg of $\text{N}_2$ ($M = 28\ \text{kg/kmol}$), and 16 kg of $\text{CH}_4$ ($M = 16\ \text{kg/kmol}$). Use $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- Part 1. Find the mole fraction of $\text{CH}_4$.
> **Hint**
>
> Compute $N_i = m_i / M_i$ for each gas, sum to get $N_m$, then take $y_{\text{CH}_4} = N_{\text{CH}_4} / N_m$.
>
> **Work**
>
> $N_{\text{O}_2} = 3/32 = 0.0938$, $N_{\text{N}_2} = 12/28 = 0.4286$, $N_{\text{CH}_4} = 16/16 = 1.0000$ kmol; $N_m = 1.5223$ kmol; $y_{\text{CH}_4} = 1.0000 / 1.5223 = 0.6569$.
>
> **Answer:** $y_CH4 = 0.6569$

> [!question]- Part 2. Find the apparent molar mass $M_m$ in $\text{kg/kmol}$ and the mixture gas constant $R_m$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $M_m = m_m / N_m$ and $R_m = R_u / M_m$.
>
> **Work**
>
> $m_m = 3 + 12 + 16 = 31$ kg; $M_m = 31 / 1.5223 = 20.36\ \text{kg/kmol}$; $R_m = 8.314 / 20.364 = 0.408\ \text{kJ/(kg}\cdot\text{K)}$.
>
> **Answer:** $M_m = 20.36$ kg/kmol; $R_m = 0.4083$ kJ/(kg·K)

### GMP2

An ideal-gas mixture at 150 kPaa and 25 ${}^\circ\text{C}$ has a gravimetric (by weight) analysis of 20% $\text{CO}_2$ ($M = 44$) and 80% $\text{N}_2$ ($M = 28$). Use $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$ and $T = t + 273.15\ \text{K}$.

> [!question]- Part 1. Find the partial pressure of $\text{CO}_2$ in kPaa.
> **Hint**
>
> Convert mass fractions to mole fractions first on a $1\ \text{kg}$ basis, then apply $P_{\text{CO}_2} = y_{\text{CO}_2} P_m$.
>
> **Work**
>
> Basis $1\ \text{kg}$: $n_{\text{CO}_2} = 0.00455$, $n_{\text{N}_2} = 0.02857$, $n_m = 0.03312$ kmol; $y_{\text{CO}_2} = 0.1373$; $P_{\text{CO}_2} = (0.1373)(150) = 20.59$ kPaa.
>
> **Answer:** $P_CO2 = 20.59$ kPaa

> [!question]- Part 2. Find the mixture density $\rho_m$ in $\text{kg/m}^3$.
> **Hint**
>
> $M_m = 1 / n_m$, $R_m = 8.314 / M_m$, and $\rho_m = P_m / (R_m T_m)$.
>
> **Work**
>
> $M_m = 1 / 0.03312 = 30.20$ kg/kmol; $R_m = 8.314 / 30.20 = 0.2753$ kJ/(kg$\cdot$K); $\rho_m = 150 / ((0.2753)(298.15)) = 1.827\ \text{kg/m}^3$.
>
> **Answer:** $rho_m = 1.827$ kg/m^3

### GMP3

Insulated rigid Tank A ($V_A = 0.4\ \text{m}^3$) contains $\text{N}_2$ ($R = 0.2968$, $c_v = 0.743\ \text{kJ/(kg}\cdot\text{K)}$) at 200 kPa and 290 K. Insulated rigid Tank B ($V_B = 0.7\ \text{m}^3$) contains $\text{CO}_2$ ($R = 0.1889$, $c_v = 0.657\ \text{kJ/(kg}\cdot\text{K)}$) at 550 kPa and 440 K. The valve between them is opened until equilibrium is reached.

> [!question]- Part 1. Find the final equilibrium temperature $T_m$ in K.
> **Hint**
>
> For insulated rigid tanks ($Q = W = 0$, $\Delta U = 0$), weight $T_A$ and $T_B$ by $m_i c_{v,i}$.
>
> **Work**
>
> $m_{\text{N}_2} = 0.9295$ kg, $m_{\text{CO}_2} = 4.6321$ kg; $T_m = [(0.9295)(0.743)(290) + (4.6321)(0.657)(440)] / [(0.9295)(0.743) + (4.6321)(0.657)] = 412.3$ K.
>
> **Answer:** $T_m = 412.3$ K

> [!question]- Part 2. Find the final mixture pressure $P_m$ in kPa.
> **Hint**
>
> $P_m = N_m R_u T_m / (V_A + V_B)$ with $N_m = N_A + N_B$.
>
> **Work**
>
> $N_m = 0.03318 + 0.10524 = 0.13842$ kmol, $V_m = 1.10\ \text{m}^3$; $P_m = (0.13842)(8.314)(412.26) / 1.10 = 431.3$ kPa.
>
> **Answer:** $P_m = 431.3$ kPa

> [!question]- Part 3. Find the total entropy generated $S_{\text{gen}}$ in kJ/K.
> **Hint**
>
> Since $Q = 0$, $S_{\text{gen}} = \Delta S_{\text{N}_2} + \Delta S_{\text{CO}_2}$ with $\Delta S_i = m_i[c_{v,i}\ln(T_m/T_i) + R_i\ln(V_m/V_i)]$.
>
> **Work**
>
> $\Delta S_{\text{N}_2} = 0.5220$ kJ/K, $\Delta S_{\text{CO}_2} = 0.1973$ kJ/K; $S_{\text{gen}} = 0.5220 + 0.1973 = 0.719$ kJ/K.
>
> **Answer:** $S_gen = 0.7193$ kJ/K

### GMP4

A rigid tank contains 2 kmol of $\text{N}_2$ ($T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3.39\ \text{MPa}$) and 5 kmol of $\text{CO}_2$ ($T_{\text{cr}} = 304.2\ \text{K}$, $P_{\text{cr}} = 7.39\ \text{MPa}$) at 300 K and 10 MPa. From the compressibility chart at $(T_m, P_m)$ under Amagat's law, $Z_{\text{N}_2} = 1.00$ and $Z_{\text{CO}_2} = 0.34$.

> [!question]- Part 1. Find Kay's rule pseudocritical temperature $T'_{\text{cr},m}$ in K and pseudocritical pressure $P'_{\text{cr},m}$ in MPa.
> **Hint**
>
> $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$ and $P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}$.
>
> **Work**
>
> $y_{\text{N}_2} = 0.2857$, $y_{\text{CO}_2} = 0.7143$; $T'_{\text{cr},m} = (0.2857)(126.2) + (0.7143)(304.2) = 253.3$ K; $P'_{\text{cr},m} = (0.2857)(3.39) + (0.7143)(7.39) = 6.25$ MPa.
>
> **Answer:** $T'_cr,m = 253.3$ K; $P'_cr,m = 6.247$ MPa

> [!question]- Part 2. Using Amagat's law with the given $Z_i$ values, find $Z_m$ and the tank volume $V_m$ in $\text{m}^3$.
> **Hint**
>
> $Z_m = \sum y_i Z_i$ and $V_m = Z_m N_m R_u T_m / P_m$ (convert MPa to kPa).
>
> **Work**
>
> $Z_m = (0.2857)(1.00) + (0.7143)(0.34) = 0.529$; $V_{\text{ideal}} = (7)(8.314)(300) / (10 \times 1000) = 1.746\ \text{m}^3$; $V_m = (0.529)(1.746) = 0.923\ \text{m}^3$.
>
> **Answer:** $Z_m = 0.5286$; $V_m = 0.9229$ m^3

### GMP5

An ideal-gas mixture of $\text{O}_2$ ($c_p = 0.918$, $c_v = 0.658$), $\text{CO}_2$ ($c_p = 0.846$, $c_v = 0.657$), and $\text{He}$ ($c_p = 5.1926$, $c_v = 3.1156\ \text{kJ/(kg}\cdot\text{K)}$) with mass fractions 0.1500, 0.4500, and 0.4000 expands steadily in an adiabatic turbine from 700 kPa and 600 K to 150 kPa. The turbine isentropic efficiency is 88% and $T_0 = 298\ \text{K}$.

> [!question]- Part 1. Find the mixture specific heat ratio $k_m$.
> **Hint**
>
> Compute $c_{p,m} = \sum \text{mf}_i c_{p,i}$ and $c_{v,m} = \sum \text{mf}_i c_{v,i}$ first, then take $k_m = c_{p,m} / c_{v,m}$.
>
> **Work**
>
> $c_{p,m} = 2.5954$, $c_{v,m} = 1.6406\ \text{kJ/(kg}\cdot\text{K)}$; $k_m = 2.5954 / 1.6406 = 1.5820$.
>
> **Answer:** $k_m = 1.582$

> [!question]- Part 2. Find the actual turbine work output $w_{\text{out}}$ in kJ/kg.
> **Hint**
>
> Find $T_{2s} = T_1 (P_2 / P_1)^{(k_m - 1)/k_m}$, $T_2 = T_1 - \eta_T(T_1 - T_{2s})$, and $w_{\text{out}} = c_{p,m}(T_1 - T_2)$.
>
> **Work**
>
> $T_{2s} = 340.43$ K, $T_2 = 371.58$ K; $w_{\text{out}} = (2.5954)(600 - 371.58) = 592.9$ kJ/kg.
>
> **Answer:** $w_out = 592.9$ kJ/kg

> [!question]- Part 3. Find the exergy destruction $x_{\text{dest}}$ in kJ/kg.
> **Hint**
>
> Since composition is constant, $\Delta s = c_{p,m}\ln(T_2/T_1) - R_m\ln(P_2/P_1)$ with $R_m = c_{p,m} - c_{v,m}$, and $x_{\text{dest}} = T_0 \Delta s$.
>
> **Work**
>
> $R_m = 0.9548$ kJ/(kg$\cdot$K); $\Delta s = 0.2272$ kJ/(kg$\cdot$K); $x_{\text{dest}} = (298)(0.2272) = 67.7$ kJ/kg.
>
> **Answer:** $x_dest = 67.72$ kJ/kg

### GMP6

An insulated rigid tank is divided by a partition into two compartments holding 3 kmol of $\text{O}_2$ and 7 kmol of $\text{CO}_2$, both initially at 308 K and 250 kPa. The partition is removed and the ideal gases mix completely. Surroundings are at $T_0 = 308\ \text{K}$.

> [!question]- Part 1. Find the entropy of mixing $\Delta S_m$ in kJ/K.
> **Hint**
>
> $\Delta S_m = -R_u (N_1 \ln y_1 + N_2 \ln y_2)$ with $R_u = 8.314\ \text{kJ/(kmol}\cdot\text{K)}$.
>
> **Work**
>
> $N_m = 10$ kmol, $y_1 = 0.3000$, $y_2 = 0.7000$; $\Delta S_m = -8.314[(3)\ln(0.3000) + (7)\ln(0.7000)] = 50.79$ kJ/K.
>
> **Answer:** $Delta S_m = 50.79$ kJ/K

> [!question]- Part 2. Find the minimum reversible work of separation $W_{\text{min,sep}}$ in MJ.
> **Hint**
>
> $W_{\text{min,sep}} = X_{\text{dest}} = T_0 \Delta S_m$ (divide by 1000 to convert kJ to MJ).
>
> **Work**
>
> $W_{\text{min,sep}} = (308)(50.787) / 1000 = 15.64$ MJ.
>
> **Answer:** $W_min,sep = 15.64$ MJ

### GMP7

High-pressure air ($79\%$ $\text{N}_2$ with $T_{\text{cr}} = 126.2\ \text{K}$ and $21\%$ $\text{O}_2$ with $T_{\text{cr}} = 154.8\ \text{K}$ on a mole basis) is cooled steadily at $10\ \text{MPa}$ from 220 K to 170 K. Take $\bar{c}_p = 29.1\ \text{kJ/(kmol}\cdot\text{K)}$ and generalized enthalpy departure factors $Z_{h,1} = 1.1$ and $Z_{h,2} = 2.4$.

> [!question]- Part 1. Find the heat rejected per kmol of air using the ideal-gas approximation in kJ/kmol.
> **Hint**
>
> $q_{\text{out,ideal}} = \bar{c}_p (T_1 - T_2)$.
>
> **Work**
>
> $q_{\text{out,ideal}} = (29.1)(220 - 170) = 1,455$ kJ/kmol.
>
> **Answer:** $q_out,ideal = 1,455$ kJ/kmol

> [!question]- Part 2. Find the real-gas heat rejected per kmol of air via Kay's rule in kJ/kmol.
> **Hint**
>
> Compute $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$, then $q_{\text{out,real}} = q_{\text{out,ideal}} + R_u T'_{\text{cr},m}(Z_{h,2} - Z_{h,1})$.
>
> **Work**
>
> $T'_{\text{cr},m} = 0.79(126.2) + 0.21(154.8) = 132.21$ K; $q_{\text{out,real}} = 1,455 + (8.314)(132.21)(2.4 - 1.1) = 2,884$ kJ/kmol.
>
> **Answer:** $q_out,real = 2,884$ kJ/kmol

### GMP8

Atmospheric moist air is at a total pressure of 100.000 kPa with a water-vapor saturation pressure of $P_g = 2.3392\ \text{kPa}$ and relative humidity $\phi = 60\%$. Model the moist air as an ideal-gas mixture obeying Dalton's law.

> [!question]- Part 1. Find the vapor partial pressure $P_v$ and dry-air partial pressure $P_a$ in kPa.
> **Hint**
>
> $P_v = \phi P_g$ and $P_a = P - P_v$.
>
> **Work**
>
> $P_v = (0.60)(2.3392) = 1.404$ kPa; $P_a = 100.000 - 1.404 = 98.60$ kPa.
>
> **Answer:** $P_v = 1.404$ kPa; $P_a = 98.60$ kPa

> [!question]- Part 2. Find the humidity ratio $\omega$ in $\text{kg}_v/\text{kg}_a$.
> **Hint**
>
> $\omega = 0.622\,P_v / (P - P_v)$.
>
> **Work**
>
> $\omega = 0.622(1.404 / 98.60) = 0.0089\ \text{kg}_v/\text{kg}_a$.
>
> **Answer:** $omega = 0.008854$ kg_v/kg_a


## Terms

> [!question]- GMT1. Non-reacting gas mixture
> A homogeneous mixture of two or more gases in which no chemical reaction takes place during the process, so it behaves thermodynamically like a single pure substance as long as its composition stays fixed.

> [!question]- GMT2. Gravimetric analysis vs. molar (volumetric) analysis
> Gravimetric analysis specifies mixture composition by mass fraction ($\text{mf}_i$, % by weight), whereas molar analysis specifies it by mole fraction ($y_i$), which equals volumetric analysis (% by volume) for ideal gases.

> [!question]- GMT3. Apparent (average) molar mass $M_m$
> The ratio of total mixture mass to total mixture moles ($M_m = m_m / N_m = \sum y_i M_i$), representing the effective molar mass of the gas blend in $\text{kg/kmol}$.

> [!question]- GMT4. Component pressure $P_i(T_m, V_m)$ vs. partial pressure $y_i P_m$
> Component pressure is the pressure a gas would exert alone at $(T_m, V_m)$, whereas partial pressure is the product $y_i P_m$. They are equal for ideal-gas mixtures but generally differ for real gases.

> [!question]- GMT5. Component volume $V_i(T_m, P_m)$ vs. partial volume $y_i V_m$
> Component volume is the volume a gas would occupy alone at $(T_m, P_m)$, whereas partial volume is $y_i V_m$. They are equal for ideal-gas mixtures but generally differ for real gases.

> [!question]- GMT6. Kay's rule (pseudocritical temperature and pressure)
> A real-gas mixture approximation that treats the blend as one fictitious pure gas with mole-weighted pseudocritical constants $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$ and $P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}$, predicting $P$-$v$-$T$ behavior within about 10%.

> [!question]- GMT7. Gibbs-Dalton law
> In a non-reacting ideal-gas mixture, each component behaves as if it existed alone at the mixture temperature $T_m$ and mixture volume $V_m$ (equivalently at $T_m$ and its partial pressure $P_i$), so $u_i$ and $h_i$ depend only on $T_m$ while $s_i$ depends on $T_m$ and $P_i$.

> [!question]- GMT8. Entropy of mixing ($\Delta S_{\text{mix}}$)
> The strictly positive entropy increase $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ produced when distinct ideal gases at equal $T$ and $P$ diffuse irreversibly into one another, each expanding from $P$ to its partial pressure $y_i P$.

> [!question]- GMT9. Gibbs paradox
> The false positive entropy jump obtained if $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ is applied to identical gases separated by a partition at equal $T$ and $P$; the true entropy change for identical gases is zero.

> [!question]- GMT10. Minimum reversible work of separation ($W_{\text{min,sep}}$)
> The minimum work input required to separate a gas mixture back into pure components at $T_0$ and $P$, equal to the exergy destroyed during spontaneous mixing: $W_{\text{min,sep}} = X_{\text{dest}} = T_0 \Delta S_{\text{mix}}$.


## Theory check

> [!question]- GMC1. When is a component's mole fraction $y_i$ larger than its mass fraction $\text{mf}_i$?
> Whenever the component is lighter than the mixture average ($M_i < M_m$), because a small mass of light molecules contains a large number of moles (since $\text{mf}_i = y_i M_i / M_m$).

> [!question]- GMC2. Why is Amagat's law generally more accurate than Dalton's law for real-gas mixtures at high pressure?
> Amagat's law evaluates each component's $Z_i$ at the full mixture pressure $P_m$, capturing the tight molecular crowding caused by all species, whereas Dalton's law evaluates $Z_i$ alone at $V_m$ (artificially low density) and ignores crowding from other gases.

> [!question]- GMC3. Why is averaging component specific heat ratios directly ($\sum \text{mf}_i k_i$ or $\sum y_i k_i$) incorrect for finding $k_m$?
> Because $k_m = c_{p,m} / c_{v,m} = (\sum \text{mf}_i c_{p,i}) / (\sum \text{mf}_i c_{v,i})$, and a ratio of weighted sums does not equal a weighted sum of ratios. You must compute $c_{p,m}$ and $c_{v,m}$ first, then divide.

> [!question]- GMC4. Which specific heat ($c_v$ or $c_p$) weights the final equilibrium temperature in adiabatic mixing of two rigid tanks vs. a steady-flow mixing chamber?
> Insulated rigid tanks have $Q = W = 0$ so $\Delta U = 0$, weighting $T_m$ by $m_i c_{v,i}$. Adiabatic steady-flow chambers conserve enthalpy ($\Delta H = 0$), weighting $T_m$ by $\dot{m}_i c_{p,i}$.

> [!question]- GMC5. When computing $\Delta s_m$ for a fixed-composition ideal-gas mixture undergoing compression or expansion, do you need partial pressures $P_i$?
> No. When composition is constant ($y_{i,2} = y_{i,1}$), mole fractions cancel so $P_{i,2} / P_{i,1} = P_{m,2} / P_{m,1}$, and $\Delta s_m = c_{p,m}\ln(T_2/T_1) - R_m\ln(P_{m,2}/P_{m,1})$ uses total pressures directly.

> [!question]- GMC6. Why does using total pressure instead of partial pressure fail when calculating entropy of mixing at constant $T$ and $P$?
> At constant total pressure, $P_{m,2} / P_{m,1} = 1$ would falsely give $\Delta S = 0$. In reality, each component expands irreversibly from $P$ to its partial pressure $P_i = y_i P < P$, producing $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i > 0$.

> [!question]- GMC7. For a binary mixture of distinct ideal gases at equal $T$ and $P$, what composition maximizes molar entropy of mixing $\Delta \bar{s}_{\text{mix}}$, and does it depend on gas identity or pressure?
> An equimolar 50/50 split ($y_1 = y_2 = 0.5$) maximizes $\Delta \bar{s}_{\text{mix}}$ at $R_u \ln 2 \approx 5.763\ \text{kJ/(kmol}\cdot\text{K)}$. It depends only on mole fractions, not on gas identities, specific heats, or total pressure.

> [!question]- GMC8. What physical boundary separates dry non-reacting gas mixtures from moist-air psychrometrics?
> Condensation: dry non-reacting gases remain in the gas phase across normal engineering temperatures, whereas water vapor in moist air condenses whenever temperature drops below the dew point $T_{\text{dp}} = T_{\text{sat}}(P_v)$, changing mixture composition.
