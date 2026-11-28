---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: Gas power cycles
subtopic:
  - Gas Mixtures
  - Psychrometrics
  - Psychrometric Chart & Processes
concepts:
  - Mass fraction, mole fraction, apparent molar mass, apparent gas constant
  - Dalton's law of additive pressures and Amagat's law of additive volumes
  - Partial pressure, partial volume, volumetric (Orsat) analysis
  - Real-gas mixtures, compressibility factor, Kay's rule
  - u, h, cp, cv and s of ideal-gas mixtures (Gibbs-Dalton law)
  - Entropy of mixing and exergy destruction in mixing
  - Dry air, water vapor, moist air
  - Humidity ratio, relative humidity, degree of saturation
  - Dry-bulb, wet-bulb, dew-point and adiabatic saturation temperature
  - Enthalpy and specific volume of moist air per kg dry air
  - Psychrometric chart reading
  - Sensible heating and cooling, heating with humidification, cooling with dehumidification
  - Evaporative cooling
  - Adiabatic mixing of airstreams
  - Wet cooling tower, range, approach, make-up water
sources:
  - "Cengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 13 Gas Mixtures: pp. 687-724"
  - "Cengel & Boles, 8th ed., Ch. 14 Gas-Vapor Mixtures and Air-Conditioning: pp. 725-758"
  - "Capote & Mandawe, Industrial Plant Engineering Reviewer, Ch. 6 Air Conditioning: pp. VI-1 to VI-3, VI-6 to VI-7, VI-10 to VI-11"
status: unread
board-subject: PIPE
tags:
  - gas-mixtures
  - psychrometrics
  - cooling-tower
semester: 2nd Year - 2nd Semester
---

# Non-Reacting Gas Mixtures and Psychrometrics

> [!abstract] Overview
> - **Sections 1 to 3:** composition of a gas mixture (mass and mole fractions, apparent molar mass and gas constant), Dalton's and Amagat's laws, partial pressure and volumetric analysis, and real-gas mixtures by compressibility factor and Kay's rule.
> - **Sections 4 and 5:** the internal energy, enthalpy, specific heats and entropy of ideal-gas mixtures, a mixture expanding in a turbine, and the entropy generated when gases mix.
> - **Sections 6 and 7:** atmospheric air as a mixture of dry air and water vapor: vapor pressure, humidity ratio, relative humidity, degree of saturation, dew point, enthalpy and specific volume per kilogram of dry air, wet-bulb temperature and adiabatic saturation.
> - **Section 8:** the psychrometric chart, with a chart-reading workflow and a check of chart values against the equations.
> - **Section 9:** the air-conditioning processes as steady-flow balances: sensible heating and cooling, heating with humidification, cooling with dehumidification, evaporative cooling, adiabatic mixing.
> - **Section 10:** wet cooling towers: range, approach, effectiveness, air flow and make-up water.
> - **Worked examples:** twelve examples from Cengel and Boles (Examples 13-1 to 13-4, 14-1 to 14-6, 14-8 and 14-9 of the text) and eight board-style problems, every number recomputed in Python from IAPWS water properties.

**Sources.** Yunus A. Cengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, 8th edition (2015), Chapter 13, *Gas Mixtures*, and Chapter 14, *Gas-Vapor Mixtures and Air-Conditioning*, cited *(Cengel p. n)* with the printed page. Philippine board material is Capote and Mandawe, *Industrial Plant Engineering Reviewer*, Chapter 6, *Air Conditioning*, cited *(Capote p. VI-n)*. Worked examples taken from Cengel keep his numbering and are marked with the book page; board-style problems are built on the relations of the section they sit in.

**How to read this pack.** Sections 1 to 5 are the gas-mixture half and need only the ideal-gas equation. Sections 6 to 10 apply it to the one mixture the board asks about most, moist air. Every moist-air problem reduces to the same four balances: **mass of dry air**, **mass of water**, **energy** (enthalpy per kilogram of dry air) and, for cooling towers, **water heat equals air heat**. The applied side of the same material (room loads, sensible heat factor, bypass factor, coil selection, dryers) is in [[P4B.1 Psychrometrics and Air Conditioning Processes]]; this pack keeps to the thermodynamics and uses the same symbols ($\omega$ or $w$ for humidity ratio, $h$ per kg dry air, $t_{wb}$ for wet bulb). Cooling towers as plant equipment (fill, draft, sizing, water treatment) are in [[P4C.5 Condensers, Cooling Towers and Feedwater Pumps]].

**Assumed background.** The ideal-gas equation and compressibility factor ([[P1.4 Equations of State; Ideal and Real Gases]]), the steady-flow energy equation ([[P1.6 First Law for Open Systems (Control Volumes)]]), entropy of ideal gases and exergy destruction ([[P1.8 Entropy]]), and saturated-water tables ([[P1.3 Properties of Pure Compressible Substances]]).

**Property basis.** Saturation pressures, $h_g$ and $h_f$ of water come from IAPWS-95 (the values printed in Cengel's Table A-4 to the digits shown), enthalpy of liquid water is zero at 0.01 deg C, and every moist-air state is at 101.325 kPa unless a problem gives another pressure. Where Cengel reads a value off the psychrometric chart, the equation value is given beside it.

---

## 1. Composition of a gas mixture

A **gas mixture** is a homogeneous blend of gases that do not react. Its properties depend on the properties of the components and on the amount of each. The amounts are given in one of two ways *(Cengel p. 688)*:

> [!info] Molar analysis and gravimetric analysis
> **Molar analysis** gives the number of kilomoles $N_i$ of each component. **Gravimetric analysis** gives the mass $m_i$ of each. The totals are
>
> $$m_m=\sum m_i \qquad N_m=\sum N_i$$
>
> The **mass fraction** and the **mole fraction** of component $i$ are
>
> $$mf_i=\frac{m_i}{m_m} \qquad y_i=\frac{N_i}{N_m} \qquad \sum mf_i=1 \qquad \sum y_i=1$$
>
> Subscript $m$ denotes the mixture and $i$ a single component. Units: dimensionless.
>
> *(Cengel p. 688)*

Because $m=NM$, the mixture behaves in many respects as one gas with an **apparent (average) molar mass** and **apparent gas constant**:

$$M_m=\frac{m_m}{N_m}=\sum y_iM_i=\frac{1}{\sum mf_i/M_i}\qquad R_m=\frac{R_u}{M_m}\qquad mf_i=y_i\frac{M_i}{M_m}$$

The first form of $M_m$ is used when the analysis is by moles (or by volume, Section 2); the second when it is by mass. The universal gas constant is $R_u=8.314$ kJ/kmol$\cdot$K *(Cengel p. 688)*.

> [!tip] Quick fact
> - Properties **per unit mass** of a mixture are weighted by **mass fractions**; properties **per kmol** are weighted by **mole fractions**. Mixing the two weightings is the commonest mistake in this chapter.
> - Dry air as a mixture: about 79 % N$_2$ and 21 % O$_2$ by volume gives $M_m=28.85$ kg/kmol; the tabulated value for air, **28.97 kg/kmol** ($R=0.287$ kJ/kg$\cdot$K), includes argon and is the one used for air in every problem below *(standard textbook result)*.

![[p2a5-09-mass-vs-mole-fraction.png|420]]
*Fig. 1. Mass fractions and mole fractions of the same mixture differ: the light gas (CH$_4$) carries 60 % of the mass but 73 % of the moles. Data of Example 1 (Cengel Example 13-1, p. 689).*

### 1.1 Worked examples

> [!example] Worked Example 1. Mass and mole fractions of a gas mixture (Cengel Example 13-1, p. 689)
> A mixture consists of 3 kg O$_2$, 5 kg N$_2$ and 12 kg CH$_4$. Find (a) the mass fraction of each component, (b) the mole fractions, (c) the average molar mass and gas constant.
>
> **Basis:** $M$ = 32, 28 and 16 kg/kmol as in the book.
>
> **(a) Mass fractions.** $m_m=3+5+12=20$ kg.
>
> $mf_{O_2}=3/20=0.15$, $mf_{N_2}=5/20=0.25$, $mf_{CH_4}=12/20=0.60$
>
> **(b) Mole fractions.** $N_i=m_i/M_i$:
>
> $N_{O_2}=3/32=0.09375$ kmol, $N_{N_2}=5/28=0.17857$ kmol, $N_{CH_4}=12/16=0.75$ kmol
>
> $N_m=0.09375+0.17857+0.75=1.02232$ kmol
>
> $y_{O_2}=0.09375/1.02232=0.0917$, $y_{N_2}=0.1747$, $y_{CH_4}=0.7336$
>
> **(c) Average molar mass and gas constant.**
>
> $M_m=m_m/N_m=20/1.02232=19.56$ kg/kmol
>
> Check by the mass-fraction form: $M_m=1/(0.15/32+0.25/28+0.60/16)=19.56$ kg/kmol
>
> $R_m=R_u/M_m=8.314/19.56=0.4250$ kJ/kg$\cdot$K
>
> > [!success] Answer
> > $mf$ = 0.15, 0.25, 0.60; $y$ = 0.092, 0.175, 0.734; $M_m$ = 19.6 kg/kmol; $R_m$ = 0.425 kJ/kg$\cdot$K.
>
> Cengel rounds the intermediate mole numbers to three figures and prints $R_m=0.424$.[^cengel-rounding]

> [!example] Worked Example 2. Volumetric and gravimetric conversions, partial pressure and density (board-style problem, built on Section 1 and Section 2)
> (a) A gas mixture has the volumetric analysis 15 % CO$_2$, 5 % O$_2$, 78 % N$_2$, 2 % CO. Find the mass fraction of each component, $M_m$, $R_m$, the partial pressure of each at 150 kPa total, and the density at 150 kPa and 300 K. (b) A mixture is 35 % CO$_2$ and 65 % CH$_4$ by mass. Find the percent by volume of CO$_2$.
>
> **Basis:** $M$ = 44, 32, 28, 28 for CO$_2$, O$_2$, N$_2$, CO; CH$_4$ = 16. Percent by volume is percent by mole for an ideal gas (Section 2).
>
> **(a)** $M_m=\sum y_iM_i=0.15(44)+0.05(32)+0.78(28)+0.02(28)=6.60+1.60+21.84+0.56=30.60$ kg/kmol
>
> $R_m=8.314/30.60=0.2717$ kJ/kg$\cdot$K
>
> $mf_i=y_iM_i/M_m$:
>
> | Component | $y_i$ | $y_iM_i$, kg/kmol | $mf_i$ | $P_i=y_iP$, kPa |
> |---|---|---|---|---|
> | CO$_2$ | 0.15 | 6.60 | 0.2157 | 22.5 |
> | O$_2$ | 0.05 | 1.60 | 0.0523 | 7.5 |
> | N$_2$ | 0.78 | 21.84 | 0.7137 | 117.0 |
> | CO | 0.02 | 0.56 | 0.0183 | 3.0 |
> | Sum | 1.00 | 30.60 | 1.0000 | 150.0 |
>
> $\rho=\dfrac{PM_m}{R_uT}=\dfrac{150(30.60)}{8.314(300)}=1.840$ kg/m$^3$
>
> **(b)** Per 100 kg: $N_{CO_2}=35/44=0.7955$ kmol, $N_{CH_4}=65/16=4.0625$ kmol, $N_m=4.8580$ kmol.
>
> $y_{CO_2}=0.7955/4.8580=0.1637$; check $M_m=100/4.8580=20.58$ kg/kmol.
>
> > [!success] Answer
> > (a) $mf$ = 0.216, 0.052, 0.714, 0.018; $M_m$ = 30.6 kg/kmol; $R_m$ = 0.272 kJ/kg$\cdot$K; partial pressures 22.5, 7.5, 117, 3.0 kPa; $\rho$ = 1.84 kg/m$^3$. (b) 16.4 % CO$_2$ by volume.

## 2. P-v-T behavior of gas mixtures: Dalton's and Amagat's laws

When two or more ideal gases are mixed, the behavior of a molecule is not changed by the others, so the mixture is itself an ideal gas. Air is the standard case. For real gases the prediction is harder, and two models are used *(Cengel p. 690)*.

![[p2a5-01-dalton-amagat.png|520]]
*Fig. 2. Dalton's law (left of the equals sign, each gas alone at the mixture volume and temperature) and Amagat's law (each gas alone at the mixture pressure and temperature). Numbers follow Cengel Fig. 13-7: 100 kPa, 400 K, 1 m$^3$ of O$_2$ + N$_2$.*

> [!info] Dalton's law of additive pressures
> The pressure of a gas mixture equals the sum of the pressures each gas would exert if it existed alone at the **mixture temperature and volume**.
>
> Formula: $P_m=\sum P_i(T_m,V_m)$
>
> $P_i$ is the **component pressure**.
>
> *(Cengel p. 690)*

> [!info] Amagat's law of additive volumes
> The volume of a gas mixture equals the sum of the volumes each gas would occupy if it existed alone at the **mixture temperature and pressure**.
>
> Formula: $V_m=\sum V_i(T_m,P_m)$
>
> $V_i$ is the **component volume**. It is not the volume the component occupies in the mixture; in a vessel each component fills the whole vessel.
>
> *(Cengel p. 691)*

Both laws hold **exactly for ideal-gas mixtures** and only approximately for real gases, where intermolecular forces matter at high density. For ideal gases they give identical results, and for each component

$$\frac{P_i}{P_m}=\frac{V_i}{V_m}=\frac{N_i}{N_m}=y_i$$

so that the **mole fraction, pressure fraction and volume fraction are the same number**. The quantity $y_iP_m$ is the **partial pressure** and $y_iV_m$ the **partial volume** *(Cengel p. 691)*. For an ideal gas each component then satisfies $P_iV_m=N_iR_uT_m$, and the sum of these over all components gives $P_mV_m=N_mR_uT_m$.

> [!tip] Quick fact
> - **Percent by volume = percent by mole = pressure fraction**, for ideal gases only. The Orsat flue-gas analysis reports percent by volume, so it is a molar analysis *(Cengel p. 691)*.
> - A component's partial pressure is $y_iP_m$. It is the pressure that component alone would exert in the whole vessel, never the pressure of the mixture times its **mass** fraction.
> - Moist air is the one mixture in this pack where the partial pressure of one component, the water vapor, is fixed by physics: it cannot exceed the saturation pressure at the mixture temperature (Section 6).

### 2.1 Orsat analysis

The composition of a combustion gas is found by passing a sample of known volume, pressure and temperature through reagents that absorb one gas at a time and measuring the volume that remains at the original pressure and temperature. The volume lost divided by the sample volume is the volume fraction, which by the relation above is the mole fraction of that gas *(Cengel p. 691)*. This links to the flue-gas calculations of Combustion Engineering.

> [!example] Worked Example 3. Partial pressures in a rigid tank (board-style problem, built on Section 2)
> A 0.5 m$^3$ rigid tank holds 2 kg of N$_2$ and 3 kg of CO$_2$ at 40 deg C. Find the partial pressure of each gas, the total pressure, $M_m$ and the mole fraction of N$_2$.
>
> **Basis:** ideal gases; $M_{N_2}=28.013$, $M_{CO_2}=44.01$ kg/kmol.
>
> $N_{N_2}=2/28.013=0.07140$ kmol, $N_{CO_2}=3/44.01=0.06817$ kmol, $N_m=0.13957$ kmol
>
> Each gas fills the 0.5 m$^3$ at 313.15 K, so $P_i=N_iR_uT/V$:
>
> $P_{N_2}=0.07140(8.314)(313.15)/0.5=371.8$ kPa
>
> $P_{CO_2}=0.06817(8.314)(313.15)/0.5=354.9$ kPa
>
> $P_m=371.8+354.9=726.7$ kPa, which equals $N_mR_uT/V=0.13957(8.314)(313.15)/0.5=726.7$ kPa.
>
> $M_m=5/0.13957=35.83$ kg/kmol, $y_{N_2}=0.07140/0.13957=0.5116$.
>
> > [!success] Answer
> > $P_{N_2}$ = 372 kPa, $P_{CO_2}$ = 355 kPa, $P_m$ = 727 kPa; $M_m$ = 35.8 kg/kmol; $y_{N_2}$ = 0.512.

## 3. Real-gas mixtures: compressibility factor and Kay's rule

For real gases the component pressures and volumes in Dalton's and Amagat's laws must be evaluated with an equation of state or with the compressibility factor $Z$, where $PV=ZNR_uT$. Applying this to either law gives the mixture's compressibility factor as the mole-fraction average *(Cengel p. 692)*:

$$Z_m=\sum y_iZ_i$$

For **Amagat's law** each $Z_i$ is read at the mixture temperature and **mixture pressure**; for **Dalton's law** at the mixture temperature and **mixture volume**, which is the unknown, so the solution is iterative. The two do not give the same answer. Amagat's law accounts for the influence of unlike molecules through the mixture pressure and is the better choice at **high pressure**. Dalton's law ignores that influence, tends to underpredict the pressure for a given $V_m$ and $T_m$, and suits **low pressure** *(Cengel p. 692)*.

![[p2a5-10-kay-rule.png|520]]
*Fig. 3. Kay's rule applied to the nitrogen and carbon dioxide mixture of Example 4 (Cengel Example 13-2, pp. 693-694).*

A second method treats the mixture as a **pseudopure substance** with pseudocritical properties, **Kay's rule** (W. B. Kay, 1936):

> [!info] Kay's rule
> The mixture is assigned pseudocritical properties equal to the mole-fraction averages of the component critical properties, and the generalized compressibility chart is read at the pseudoreduced state.
>
> $$P'_{cr,m}=\sum y_iP_{cr,i}\qquad T'_{cr,m}=\sum y_iT_{cr,i}\qquad T_R=\frac{T_m}{T'_{cr,m}}\qquad P_R=\frac{P_m}{P'_{cr,m}}$$
>
> Then $Z_m$ is read from the chart at $(T_R,P_R)$ and $P_mV_m=Z_mN_mR_uT_m$.
>
> Kay's rule is simple and usually accurate to a few percent, except near the critical point or for mixtures of very unlike molecules.
>
> *(Cengel pp. 692-693)*

Compressibility factors for individual gases account for the influence of **like** molecules only; the influence of unlike molecules is largely unaccounted for, so a mixture property predicted this way can differ noticeably from experiment *(Cengel p. 692)*.

> [!example] Worked Example 4. P-v-T behavior of a nonideal gas mixture (Cengel Example 13-2, pp. 693-695)
> A rigid tank holds 2 kmol N$_2$ and 6 kmol CO$_2$ at 300 K and 15 MPa. Estimate the tank volume by (a) the ideal-gas equation, (b) Kay's rule, (c) compressibility factors with Amagat's law, (d) compressibility factors with Dalton's law.
>
> **Basis:** $T_{cr}$ and $P_{cr}$: N$_2$ 126.2 K, 3.39 MPa; CO$_2$ 304.2 K, 7.39 MPa (Cengel Table A-1). $Z$ read from the Nelson-Obert generalized chart, Cengel Fig. A-15, to two figures as printed. $y_{N_2}=2/8=0.25$, $y_{CO_2}=0.75$.
>
> **(a) Ideal gas.** $V_m=\dfrac{N_mR_uT_m}{P_m}=\dfrac{8(8.314)(300)}{15{,}000}=1.330$ m$^3$
>
> **(b) Kay's rule.**
>
> $T'_{cr,m}=0.25(126.2)+0.75(304.2)=259.7$ K, $P'_{cr,m}=0.25(3.39)+0.75(7.39)=6.39$ MPa
>
> $T_R=300/259.7=1.155$, $P_R=15/6.39=2.347$; chart: $Z_m=0.49$
>
> $V_m=Z_mV_{ideal}=0.49(1.330)=0.652$ m$^3$
>
> **(c) Amagat.** Each gas at 300 K and 15 MPa:
>
> | Gas | $T_R$ | $P_R$ | $Z$ (chart) |
> |---|---|---|---|
> | N$_2$ | 300/126.2 = 2.377 | 15/3.39 = 4.425 | 1.02 |
> | CO$_2$ | 300/304.2 = 0.986 | 15/7.39 = 2.030 | 0.30 |
>
> $Z_m=0.25(1.02)+0.75(0.30)=0.48$, $V_m=0.48(1.330)=0.638$ m$^3$
>
> **(d) Dalton.** The $Z_i$ are read at $T_m$ and the pseudoreduced volume $v_R=\bar v/(R_uT_{cr}/P_{cr})$, which depends on the unknown $V_m$. Starting from $V_m=1.330$ m$^3$, Cengel iterates and converges to $V_m=0.648$ m$^3$ after four passes.
>
> > [!success] Answer
> > Ideal gas 1.33 m$^3$; Kay's rule 0.652 m$^3$; Amagat 0.638 m$^3$; Dalton 0.648 m$^3$.
>
> The three real-gas methods agree within 2 %, while the ideal-gas value is about twice too large. At 15 MPa and 300 K CO$_2$ is far from ideal ($Z$ = 0.30).

## 4. Properties of gas mixtures: u, h, cp, cv and s

An extensive property of a nonreacting mixture is the sum of the contributions of the components *(Cengel p. 695)*:

$$U_m=\sum m_iu_i=\sum N_i\bar u_i\qquad H_m=\sum m_ih_i=\sum N_i\bar h_i\qquad S_m=\sum m_is_i=\sum N_i\bar s_i$$

An intensive property is a **weighted average**: mass fractions for per-mass properties, mole fractions for per-mole properties:

$$u_m=\sum mf_iu_i\quad h_m=\sum mf_ih_i\quad s_m=\sum mf_is_i\quad c_{v,m}=\sum mf_ic_{v,i}\quad c_{p,m}=\sum mf_ic_{p,i}$$

$$\bar u_m=\sum y_i\bar u_i\quad \bar h_m=\sum y_i\bar h_i\quad \bar s_m=\sum y_i\bar s_i\quad \bar c_{v,m}=\sum y_i\bar c_{v,i}\quad \bar c_{p,m}=\sum y_i\bar c_{p,i}$$

![[p2a5-11-weighted-average-properties.png|480]]
*Fig. 4. Extensive properties add; intensive properties are weighted averages (after Cengel Figs. 13-11 and 13-12, p. 695).*

These are exact for ideal-gas mixtures and approximate for real gases. For an ideal-gas mixture the **Gibbs-Dalton law** applies: each component behaves as if it alone occupied the mixture volume at the mixture temperature, so $u$, $h$, $c_v$ and $c_p$ of a component depend on temperature only and $P_i=y_iP_m$ *(Cengel p. 696)*. The mixture then satisfies $c_{p,m}-c_{v,m}=R_m$ and $k_m=c_{p,m}/c_{v,m}$, so the isentropic relations of an ideal gas apply to the mixture with $k_m$.

**Entropy needs partial pressures.** The entropy of an ideal gas depends on pressure as well as temperature, so for each component

$$\Delta s_i=c_{p,i}\ln\frac{T_{i,2}}{T_{i,1}}-R_i\ln\frac{P_{i,2}}{P_{i,1}}\qquad P_{i}=y_iP_m$$

The **partial pressure** of the component enters the logarithm, never the mixture pressure *(Cengel p. 697)*. If the composition does not change during the process, $y_i$ cancels in the ratio and the mixture can be treated as one gas, $\Delta s_m=c_{p,m}\ln(T_2/T_1)-R_m\ln(P_2/P_1)$. The partial pressures matter when the composition changes, as in mixing (Section 5).

> [!tip] Quick fact
> - Mixture $c_p$, $c_v$, $u$ and $h$ use **mass fractions** per kg and **mole fractions** per kmol. Check by computing $R_m=c_{p,m}-c_{v,m}$ and comparing it with $R_u/M_m$.
> - For a mixture of ideal gases of constant specific heats the isentropic expansion is $T_{2s}=T_1(P_2/P_1)^{(k_m-1)/k_m}$ with the **mixture** $k_m$.

> [!example] Worked Example 5. Expansion of an ideal-gas mixture in a turbine (Cengel Example 13-3, pp. 697-698)
> A mixture of O$_2$, CO$_2$ and He with mass fractions 0.0625, 0.625 and 0.3125 enters an adiabatic turbine at 1000 kPa and 600 K and expands to 100 kPa. The isentropic efficiency is 90 %. Find (a) the work per unit mass of mixture, (b) the exergy destruction and second-law efficiency, with $T_0=25$ deg C.
>
> **Basis:** constant specific heats at room temperature (Cengel Table A-2a), kJ/kg$\cdot$K:
>
> | Gas | $c_p$ | $c_v$ |
> |---|---|---|
> | O$_2$ | 0.918 | 0.658 |
> | CO$_2$ | 0.846 | 0.657 |
> | He | 5.1926 | 3.1156 |
>
> **(a) Mixture properties.**
>
> $c_p=0.0625(0.918)+0.625(0.846)+0.3125(5.1926)=2.2088$ kJ/kg$\cdot$K
>
> $c_v=0.0625(0.658)+0.625(0.657)+0.3125(3.1156)=1.4254$ kJ/kg$\cdot$K
>
> $R=c_p-c_v=0.7834$ kJ/kg$\cdot$K, $k=2.2088/1.4254=1.5496$
>
> $T_{2s}=600\left(\dfrac{100}{1000}\right)^{0.5496/1.5496}=265.1$ K
>
> $T_2=T_1-\eta_T(T_1-T_{2s})=600-0.90(600-265.1)=298.6$ K
>
> $w_{out}=c_p(T_1-T_2)=2.2088(600-298.6)=665.7$ kJ/kg
>
> **(b) Entropy generation and exergy.**
>
> $s_2-s_1=c_p\ln\dfrac{T_2}{T_1}-R\ln\dfrac{P_2}{P_1}=2.2088\ln\dfrac{298.6}{600}-0.7834\ln\dfrac{100}{1000}=0.2627$ kJ/kg$\cdot$K
>
> $x_{dest}=T_0(s_2-s_1)=298(0.2627)=78.3$ kJ/kg
>
> $x_{expended}=w_{out}+x_{dest}=665.7+78.3=744.0$ kJ/kg
>
> $\eta_{II}=665.7/744.0=0.895$
>
> > [!success] Answer
> > $w_{out}$ = 666 kJ/kg; $x_{dest}$ = 78.3 kJ/kg; $\eta_{II}$ = 89.5 %.
>
> Composition does not change in the turbine, so the single-gas form of the entropy change is exact here. Cengel prints $s_2-s_1=0.2658$, $x_{dest}=79.2$ and $\eta_{II}=89.4$ %.[^cengel-ds]

> [!example] Worked Example 6. Adiabatic mixing of two gases in connected rigid tanks (board-style problem, built on Section 4)
> Tank A (2 kg N$_2$ at 400 K and 300 kPa) is connected through a valve to tank B (3 kg CO$_2$ at 300 K and 150 kPa). The tanks are insulated and rigid. The valve is opened and the gases mix. Find the final temperature and pressure.
>
> **Basis:** ideal gases, constant specific heats: N$_2$ $c_v$ = 0.743, $R$ = 0.2968; CO$_2$ $c_v$ = 0.657, $R$ = 0.1889 kJ/kg$\cdot$K (Cengel Table A-2a). The mixture is a closed system with $Q=W=0$, so $\Delta U=0$.
>
> **Volumes.** $V_A=mRT/P=2(0.2968)(400)/300=0.7915$ m$^3$, $V_B=3(0.1889)(300)/150=1.1334$ m$^3$
>
> **Energy.** $m_Ac_{v,A}(T_f-400)+m_Bc_{v,B}(T_f-300)=0$
>
> $T_f=\dfrac{2(0.743)(400)+3(0.657)(300)}{2(0.743)+3(0.657)}=\dfrac{594.4+591.3}{3.457}=343.0$ K
>
> **Pressure.** $P_f=\dfrac{(m_AR_A+m_BR_B)T_f}{V_A+V_B}=\dfrac{(0.5936+0.5667)(343.0)}{1.9249}=206.7$ kPa
>
> > [!success] Answer
> > $T_f$ = 343 K (69.8 deg C), $P_f$ = 207 kPa.
>
> The final temperature is a **heat-capacity-weighted** average of the initial temperatures, not a mass-weighted one: the CO$_2$ (low $c_v$) is pulled further than its mass alone suggests.

## 5. Entropy of mixing and exergy destruction

Consider two ideal gases, each at the same temperature $T$ and pressure $P$, separated by a partition in an insulated rigid vessel. When the partition is removed the mixture is at the same $T$ and $P$ (the proof is a one-line energy and ideal-gas balance), but each gas now exerts only its partial pressure $y_iP$ instead of $P$. Since the entropy of an ideal gas rises as its partial pressure falls, the entropy change of the system is

$$\Delta S_m=\sum N_i\Delta\bar s_i=-R_u\sum N_i\ln y_i\qquad \Delta\bar s_{mix}=-R_u\sum y_i\ln y_i\ \text{per kmol of mixture}$$

*(Cengel p. 699)*. Three consequences:

- $\Delta S_m>0$ always, because every $y_i<1$. Mixing is irreversible. The entropy generated equals the system change because the vessel is adiabatic, so $X_{dest}=T_0\Delta S_m$.
- The change depends only on the **mole fractions**, not on which gases are mixed, and it is largest for equal moles ($y=0.5$), where $\Delta\bar s_{mix}=R_u\ln 2=5.76$ kJ/kmol$\cdot$K for two components.
- If the **same** gas in two chambers at equal $T$ and $P$ is mixed, the entropy change is **zero**. The formula assumes the gases are different (distinguishable) species *(Cengel p. 699)*.

![[p2a5-08-mixing-entropy.png|420]]
*Fig. 5. Entropy of mixing per kmol of a two-component ideal-gas mixture at constant T and P, from $\Delta\bar s=-R_u[y\ln y+(1-y)\ln(1-y)]$; the marked point is Example 7.*

> [!example] Worked Example 7. Exergy destruction during mixing of ideal gases (Cengel Example 13-4, pp. 699-700)
> An insulated rigid tank is divided by a partition. One side holds 3 kmol O$_2$, the other 5 kmol CO$_2$, both at 25 deg C and 200 kPa. The partition is removed. Find the entropy change and the exergy destruction, with surroundings at 25 deg C.
>
> **Basis:** ideal gases; the final state is 25 deg C and 200 kPa.
>
> $N_m=3+5=8$ kmol, $y_{O_2}=3/8=0.375$, $y_{CO_2}=5/8=0.625$
>
> $\Delta S_m=-R_u(N_{O_2}\ln y_{O_2}+N_{CO_2}\ln y_{CO_2})=-8.314[3\ln0.375+5\ln0.625]$
>
> $=-8.314[3(-0.9808)+5(-0.4700)]=44.0$ kJ/K
>
> $X_{dest}=T_0\Delta S_m=298(44.0)=13{,}100$ kJ $=13.1$ MJ
>
> > [!success] Answer
> > $\Delta S$ = 44.0 kJ/K; $X_{dest}$ = 13.1 MJ.
>
> Per kmol of mixture, $\Delta\bar s=44.0/8=5.50$ kJ/kmol$\cdot$K. Mixing destroys a large amount of exergy: the work that could in principle be extracted by letting each gas expand into its partial pressure through semipermeable membranes is lost.

## 6. Dry air, water vapor and moist air

**Atmospheric air** is a mixture of dry air and water vapor. The composition of dry air is nearly constant, but the water content changes with evaporation and condensation, and it governs comfort and many industrial processes. It is therefore convenient to treat atmospheric air as two components, dry air (subscript $a$) and water vapor (subscript $v$) *(Cengel p. 726)*. Capote and Mandawe call this a **binary mixture**: dry air is the non-condensing part, and the vapor is the condensable part that may be saturated or superheated *(Capote p. VI-1)*.

### 6.1 Why the ideal-gas model works

Between about -10 and 50 deg C dry air is an ideal gas with constant $c_p=1.005$ kJ/kg$\cdot$K, with an error below 0.2 %. At 50 deg C the saturation pressure of water is only 12.3 kPa, and below that pressure water vapor, even saturated, obeys $Pv=RT$ to within 0.2 %. So the mixture is an **ideal-gas mixture** and Dalton's law applies *(Cengel p. 726)*:

$$P=P_a+P_v$$

$P_v$ is the **vapor pressure**: the pressure the vapor would exert if it existed alone at the temperature and volume of the air. Because the vapor is an ideal gas, its enthalpy depends on temperature alone, which is why the lines of constant $h$ coincide with lines of constant $T$ on the water T-s diagram at low pressure. The enthalpy of the vapor in the air therefore equals the enthalpy of **saturated** vapor at the same temperature *(Cengel p. 726)*:

$$h_v(T,\text{low }P)\approx h_g(T)\approx 2500.9+1.82\,T\ \ [\text{kJ/kg},\ T\text{ in deg C}]$$

The linear fit is good to 0.6 kJ/kg between -10 and 50 deg C *(Cengel p. 727)*. Enthalpy of dry air is $h_a=c_pT=1.005\,T$ kJ/kg with $T$ in deg C, a zero at 0 deg C; only differences in $h$ matter in air-conditioning, so the choice of reference point has no effect.

> [!info] Moist air and its parts (Capote definitions)
> - **Dry air:** the non-condensing components, mainly nitrogen and oxygen. **Vapor:** the condensable component, water.
> - **Saturated air:** air in which any drop in temperature condenses vapor. **Unsaturated air:** air holding superheated vapor.
> - **Psychrometry:** the study of the properties of air-water vapor mixtures; a **psychrometer** is the instrument.
>
> *(Capote p. VI-1)*

### 6.2 Humidity ratio, relative humidity and degree of saturation

> [!info] Humidity ratio (specific humidity, absolute humidity, moisture content)
> The **humidity ratio** $\omega$ (written $w$ by Capote) is the mass of water vapor per unit mass of **dry air**. Applying $m=PV/RT$ to each component at the same $V$ and $T$:
>
> $$\omega=\frac{m_v}{m_a}=\frac{P_vV/R_vT}{P_aV/R_aT}=\frac{R_a}{R_v}\frac{P_v}{P_a}=0.622\,\frac{P_v}{P-P_v}$$
>
> where $0.622=R_a/R_v=M_v/M_a=18.02/28.97$, with $R_a=0.287$ and $R_v=0.4615$ kJ/kg$\cdot$K.
>
> Units: kg water vapor per kg dry air (dimensionless); some charts print grams per kg or grains per lb.
>
> *(Cengel p. 727; Capote p. VI-2)*

> [!info] Relative humidity
> The **relative humidity** $\phi$ is the ratio of the vapor in the air to the most the air could hold at the same temperature and total pressure:
>
> $$\phi=\frac{m_v}{m_g}=\frac{P_v}{P_g}\qquad P_g=P_{sat}@T_{db}$$
>
> Combining with the humidity ratio:
>
> $$\phi=\frac{\omega P}{(0.622+\omega)P_g}\qquad \omega=\frac{0.622\,\phi P_g}{P-\phi P_g}$$
>
> $\phi=0$ for dry air and 1 for saturated air. The saturation pressure is taken at the **dry-bulb** temperature.
>
> *(Cengel p. 728; Capote p. VI-2)*

Relative humidity changes with temperature even when $\omega$ is constant, because the moisture capacity of air, $P_g(T)$, rises steeply with temperature.

> [!info] Degree of saturation
> The **degree of saturation** $\mu$ is the ratio of the humidity ratio of the air to the humidity ratio of **saturated** air at the same temperature and pressure:
>
> $$\mu=\frac{\omega}{\omega_g}=\phi\,\frac{P-P_g}{P-P_v}$$
>
> It is slightly smaller than $\phi$ for unsaturated air and equals it at 0 and 100 %.
>
> *(Capote p. VI-3)*

> [!tip] Quick fact
> - **Humidity ratio** is on a **dry-air** basis, so mass flows in psychrometric problems are flows of **dry air**.
> - At 25 deg C and 101.325 kPa, saturated air has $\omega_g=0.0201$ kg/kg; at 0 deg C, 0.00377; at 30 deg C, 0.0272 (computed from $P_g$ of water).
> - Vapor pressure and humidity ratio are one-to-one at fixed total pressure, so a vertical axis of $\omega$ doubles as a scale of $P_v$.

### 6.3 Enthalpy and specific volume per kilogram of dry air

In nearly every process the mass of **dry air** is constant while the mass of vapor changes, so the enthalpy of atmospheric air is expressed per **kg of dry air** *(Cengel p. 728)*:

$$h=h_a+\omega h_v\approx c_pT+\omega h_g\ \ \text{[kJ/kg dry air]}$$

Capote writes $H=C_pt+wh_g$ with $h_g$ the enthalpy of saturated vapor at the dry-bulb temperature *(Capote p. VI-3)*.

> [!info] Specific volume of moist air
> The **specific volume** $v$ is the volume of mixture per kg of **dry air**. The dry air alone occupies the volume at its own partial pressure, so
>
> $$v=\frac{V}{m_a}=\frac{R_aT}{P_a}=\frac{R_aT}{P-P_v}=\frac{R_aT(1+1.608\,\omega)}{P}\ \ [\text{m}^3/\text{kg dry air}]$$
>
> with $T$ in K and $1.608=1/0.622$. The **density** $1/v$ is the density of the **dry air component** (kg dry air per m$^3$); the density of the mixture is $(1+\omega)/v$.
>
> *(Capote p. VI-3)*

![[p2a5-02-dew-point-ts.png|480]]
*Fig. 6. A parcel of air at 20 deg C and 75 % relative humidity ($P_v$ = 1.754 kPa) cooled at constant total pressure: the vapor follows the constant-$P_v$ line until it meets the saturated-vapor line at the dew point (Cengel Fig. 14-8, redrawn from IAPWS data).*

### 6.4 Dew-point temperature

> [!info] Dew-point temperature
> The **dew-point temperature** $T_{dp}$ is the temperature at which condensation begins when air is cooled at constant pressure. It is the saturation temperature of water at the vapor pressure:
>
> $$T_{dp}=T_{sat}@P_v$$
>
> During cooling the vapor pressure and humidity ratio stay fixed until the dew point; below it, vapor condenses and the air remains saturated, following the 100 % curve. For saturated air the dry-bulb, wet-bulb and dew-point temperatures are equal.
>
> *(Cengel p. 730; Capote p. VI-2)*

A cold drink sweats, and a window fogs, when the surface is below the dew point of the surrounding air.

### 6.5 Worked examples

> [!example] Worked Example 8. The amount of water vapor in room air (Cengel Example 14-1, pp. 728-729)
> A 5 m $\times$ 5 m $\times$ 3 m room contains air at 25 deg C and 100 kPa at 75 % relative humidity. Find (a) the partial pressure of dry air, (b) the humidity ratio, (c) the enthalpy per kg dry air, (d) the masses of dry air and water vapor.
>
> **Basis:** ideal gases; $c_p=1.005$ kJ/kg$\cdot$K; at 25 deg C $P_g=3.1699$ kPa and $h_g=2546.5$ kJ/kg.
>
> **(a)** $P_v=\phi P_g=0.75(3.1699)=2.377$ kPa; $P_a=100-2.377=97.62$ kPa
>
> **(b)** $\omega=0.622\dfrac{P_v}{P-P_v}=0.622\dfrac{2.377}{97.62}=0.01515$ kg/kg
>
> **(c)** $h=c_pT+\omega h_g=1.005(25)+0.01515(2546.5)=25.13+38.58=63.70$ kJ/kg dry air
>
> **(d)** $V=5(5)(3)=75$ m$^3$ for both components.
>
> $m_a=\dfrac{P_aV}{R_aT}=\dfrac{97.62(75)}{0.287(298.15)}=85.6$ kg, $m_v=\dfrac{P_vV}{R_vT}=\dfrac{2.377(75)}{0.4615(298.15)}=1.30$ kg
>
> Check: $m_v=\omega m_a=0.01515(85.6)=1.30$ kg.
>
> > [!success] Answer
> > $P_a$ = 97.6 kPa; $\omega$ = 0.0152; $h$ = 63.7 kJ/kg dry air; $m_a$ = 85.6 kg; $m_v$ = 1.30 kg.
>
> Cengel's 63.8 kJ/kg uses $\omega$ rounded to 0.0152.

> [!example] Worked Example 9. Fogging of windows (Cengel Example 14-2, pp. 730-731)
> A house holds air at 20 deg C and 75 % relative humidity. At what window temperature does moisture start to condense?
>
> **Basis:** $P_g$ at 20 deg C = 2.3393 kPa. Total pressure and vapor pressure are uniform; only the local temperature near the glass is lower.
>
> $P_v=0.75(2.3393)=1.7545$ kPa
>
> $T_{dp}=T_{sat}@1.7545\ \text{kPa}=15.4$ deg C
>
> > [!success] Answer
> > Condensation starts when the inner surface of the window falls below **15.4 deg C**.

> [!example] Worked Example 10. Moist-air properties at 30 deg C and 70 % (board-style problem, built on Sections 6.1 to 6.4)
> Air at 30 deg C dry bulb and 70 % relative humidity is at 101.325 kPa. Find $P_v$, $\omega$, $h$, $v$, dew point, degree of saturation and the wet-bulb temperature.
>
> **Basis:** $P_g$ at 30 deg C = 4.247 kPa, $h_g$ = 2555.5 kJ/kg; $c_p=1.005$ kJ/kg$\cdot$K.
>
> $P_v=0.70(4.247)=2.973$ kPa
>
> $\omega=0.622\dfrac{2.973}{101.325-2.973}=0.01880$ kg/kg
>
> $h=1.005(30)+0.01880(2555.5)=30.15+48.05=78.20$ kJ/kg dry air
>
> $v=\dfrac{R_aT}{P-P_v}=\dfrac{0.287(303.15)}{98.352}=0.8846$ m$^3$/kg dry air
>
> $T_{dp}=T_{sat}@2.973\ \text{kPa}=23.9$ deg C
>
> $\omega_g=0.622\dfrac{4.247}{101.325-4.247}=0.02721$, $\mu=\omega/\omega_g=0.01880/0.02721=0.691$
>
> Check with $\mu=\phi(P-P_g)/(P-P_v)=0.70(97.078)/98.352=0.691$.
>
> $T_{wb}$ (from the adiabatic-saturation balance of Section 7) = 25.5 deg C.
>
> > [!success] Answer
> > $P_v$ = 2.97 kPa; $\omega$ = 0.0188 kg/kg; $h$ = 78.2 kJ/kg; $v$ = 0.885 m$^3$/kg dry air; $T_{dp}$ = 23.9 deg C; $\mu$ = 0.691; $T_{wb}$ = 25.5 deg C.
>
> Convention check: the ASHRAE form $h=1.006\,t+\omega(2501+1.86\,t)$ gives 78.25 and Capote's $c_p$ = 1.0 gives 78.05 kJ/kg; both lie within 0.3 % of 78.20. Using 0.62198 in place of 0.622 changes $\omega$ by 0.003 %.[^conventions]

## 7. Adiabatic saturation and the wet-bulb temperature

Relative humidity and humidity ratio are not directly measurable, but dry-bulb temperature and pressure are, and so is one more quantity: the temperature reached when air evaporates water. Two related definitions follow.

### 7.1 The adiabatic saturation process

Air of unknown humidity ratio $\omega_1$ at temperature $T_1$ flows through a long, insulated channel over a pool of water. Some water evaporates into the air; the latent heat comes from the air, so the **air cools and its humidity rises**. If the channel is long enough, the air leaves **saturated** at temperature $T_2$, the **adiabatic saturation temperature**. Make-up water enters at $T_2$ at the rate it evaporates *(Cengel p. 731)*.

![[p2a5-03-adiabatic-saturator.png|520]]
*Fig. 7. The adiabatic saturator as a steady-flow system with two inlets and one outlet (Cengel Fig. 14-11, redrawn).*

With no heat or work and negligible kinetic and potential energy:

- **Mass of dry air:** $\dot m_{a1}=\dot m_{a2}=\dot m_a$.
- **Mass of water:** $\dot m_f=\dot m_a(\omega_2-\omega_1)$.
- **Energy:** $\dot m_ah_1+\dot m_fh_{f2}=\dot m_ah_2$, or $h_1+(\omega_2-\omega_1)h_{f2}=h_2$.

Substituting $h=c_pT+\omega h_g$ and solving for the unknown $\omega_1$ *(Cengel p. 732)*:

$$\omega_1=\frac{c_p(T_2-T_1)+\omega_2h_{fg2}}{h_{g1}-h_{f2}}\qquad \omega_2=\frac{0.622\,P_{g2}}{P-P_{g2}}$$

If the incoming air is already saturated, $T_2=T_1$ and $\omega_1=\omega_2$. In general the adiabatic saturation temperature lies between the dry-bulb and dew-point temperatures.

### 7.2 Wet-bulb temperature

The **wet-bulb temperature** $T_{wb}$ is the temperature of a thermometer whose bulb is covered by a water-saturated wick, with air blown over it (a sling psychrometer whirls the pair of thermometers). The water cools by evaporation until heat gained from the air equals the heat lost by evaporation; the reading then stabilizes *(Cengel p. 732; Capote p. VI-1)*. The **wet-bulb depression** is $t_{db}-t_{wb}$, the difference of the two readings *(Capote p. VI-1)*.

> [!note] Wet bulb and adiabatic saturation are not the same physical quantity
> Heat and mass transfer at a wick are governed by a ratio of diffusivities *(standard textbook result)*. For **air and water vapor at atmospheric pressure** that ratio happens to make the wet-bulb temperature approximately equal to the adiabatic saturation temperature, so $T_{wb}$ can be used for $T_2$ in the equation above *(Cengel p. 733)*. The board uses the two as equal. The difference is small but not zero: Example 11 gives $\omega_1$ = 0.00653 by this equation and 0.00656 from the full psychrometric relation, a 0.5 % difference.

> [!tip] Quick fact
> - **Order of temperatures:** $T_{dp}\le T_{wb}\le T_{db}$, with equality of all three at saturation.
> - Dry-bulb and wet-bulb readings fix the state of the air at a given pressure. A dry-bulb reading with the same wet-bulb reading at a different barometric pressure is a different state.
> - A wet-bulb **depression** is a temperature **difference**: convert it between scales by the factor 1.8 only, never by the $+32$ offset. A depression of 17 deg C is 30.6 deg F.

> [!example] Worked Example 11. Specific and relative humidity from a sling psychrometer (Cengel Example 14-3, pp. 733-734)
> Dry-bulb and wet-bulb temperatures of air at 101.325 kPa are 25 and 15 deg C. Find (a) the humidity ratio, (b) the relative humidity, (c) the enthalpy.
>
> **Basis:** wet bulb used as adiabatic saturation temperature. At 15 deg C: $P_g$ = 1.7058 kPa, $h_f$ = 62.98, $h_{fg}$ = 2465.4 kJ/kg; at 25 deg C: $P_g$ = 3.1699 kPa, $h_g$ = 2546.5 kJ/kg.
>
> **(a)** $\omega_2=0.622\dfrac{1.7058}{101.325-1.7058}=0.010651$ kg/kg
>
> $\omega_1=\dfrac{c_p(T_2-T_1)+\omega_2h_{fg2}}{h_{g1}-h_{f2}}=\dfrac{1.005(15-25)+0.010651(2465.4)}{2546.5-62.98}=\dfrac{-10.05+26.26}{2483.5}=0.006526$ kg/kg
>
> **(b)** $\phi_1=\dfrac{\omega_1P}{(0.622+\omega_1)P_g}=\dfrac{0.006526(101.325)}{(0.628526)(3.1699)}=0.332$
>
> **(c)** $h_1=1.005(25)+0.006526(2546.5)=25.13+16.62=41.74$ kJ/kg dry air
>
> > [!success] Answer
> > $\omega$ = 0.00653 kg/kg; $\phi$ = 33.2 %; $h$ = 41.7 kJ/kg dry air.
>
> The psychrometric relation for the actual wet-bulb process gives $\omega$ = 0.00656 and $\phi$ = 33.2 %; the small difference is the departure between wet bulb and adiabatic saturation noted above.

## 8. The psychrometric chart

The state of moist air at a given pressure is fixed by **two independent intensive properties**; every other property follows from the relations of Section 6. Because air-conditioning calculations repeat endlessly, the results are plotted once on a **psychrometric chart**. Cengel's Fig. A-31 is for 101.325 kPa; charts for other pressures (high altitude) exist *(Cengel p. 734)*.

![[p2a5-04-psychro-chart-reading.png|640]]
*Fig. 8. Skeleton of the psychrometric chart at 101.325 kPa, drawn from IAPWS data: constant relative humidity (grey), constant wet bulb (blue dashed), constant enthalpy (green dotted), constant specific volume (orange). The marked state is the one of Example 12, with its readings.*

### 8.1 Anatomy

- **Horizontal axis:** dry-bulb temperature. **Vertical axis:** humidity ratio $\omega$ (some charts add a vapor-pressure scale).
- **Saturation curve** on the upper left: the 100 % relative-humidity line, where $T_{db}=T_{wb}=T_{dp}$. Other **constant-$\phi$ curves** have the same shape.
- **Constant wet-bulb lines** slope downward to the right. **Constant enthalpy lines** are almost parallel to them, so many charts use the wet-bulb lines to read enthalpy on a scale outside the saturation curve.
- **Constant specific-volume lines** (m$^3$/kg dry air) are similar but steeper.
- Heating or cooling without moisture change is a **horizontal line**; any vertical component means moisture is added or removed.

*(Cengel p. 734)*

> [!note] Chart-reading workflow
> Start from the **two known properties**, mark the state, then read the rest by the line that **passes through the state**. Move only along the line named; reading the wrong family is the common slip.
>
> | To read | Move from the state | Read at |
> |---|---|---|
> | Humidity ratio $\omega$ | horizontally to the right | right-hand $\omega$ axis |
> | Dew point $T_{dp}$ | horizontally to the **left** (constant $\omega$) | saturation curve, then straight down to the $T_{db}$ axis |
> | Wet bulb $T_{wb}$ | along the constant-wet-bulb line, **up and to the left** | saturation curve, then read the wet-bulb value on the curve |
> | Enthalpy $h$ | parallel to the constant-$h$ lines, up and to the left | enthalpy scale outside the saturation curve |
> | Specific volume $v$ | interpolate between the two adjacent constant-$v$ lines | by eye |
> | Relative humidity $\phi$ | none: read the $\phi$ curve through the state, interpolating | by eye |
>
> **Procedure:** (1) Find the state from two known properties (for example $T_{db}$ and $\phi$, or $T_{db}$ and $T_{wb}$). (2) Read $\omega$ to the right. (3) Read $T_{dp}$ to the left. (4) Follow the wet-bulb line to the saturation curve. (5) For a process, plot the end states and apply the balances of Section 9 with the $h$, $\omega$ and $v$ read.
>
> **Accuracy:** values read from the chart carry reading error and are of limited accuracy *(Cengel p. 735)*. For answers that must agree to four figures, calculate with the equations (Section 6) and use the chart only to see the process.

### 8.2 Chart against equations

> [!example] Worked Example 12. The use of the psychrometric chart (Cengel Example 14-4, p. 735)
> Air at 1 atm, 35 deg C and 40 % relative humidity. Find (a) humidity ratio, (b) enthalpy, (c) wet bulb, (d) dew point, (e) specific volume.
>
> **Basis:** chart readings of Cengel; the equation values below are computed from $P_g$ at 35 deg C = 5.629 kPa and IAPWS properties.
>
> | Property | Cengel chart reading | Equation value | Relation used |
> |---|---|---|---|
> | $\omega$, kg/kg | 0.0142 | 0.01414 | $0.622\phi P_g/(P-\phi P_g)$, $\phi P_g=2.252$ kPa |
> | $h$, kJ/kg dry air | 71.5 | 71.43 | $1.005(35)+0.01414\,h_g(35)$, $h_g=2564.5$ |
> | $T_{wb}$, deg C | 24 | 23.9 | adiabatic-saturation balance, solved for $T_2$ |
> | $T_{dp}$, deg C | 19.4 | 19.4 | $T_{sat}@2.252$ kPa |
> | $v$, m$^3$/kg dry air | 0.893 | 0.8927 | $R_aT/(P-P_v)=0.287(308.15)/99.073$ |
>
> > [!success] Answer
> > $\omega$ = 0.0142 kg/kg; $h$ = 71.5 kJ/kg; $T_{wb}$ = 24 deg C; $T_{dp}$ = 19.4 deg C; $v$ = 0.893 m$^3$/kg dry air.
>
> The two columns agree to the third figure. Chart values inevitably involve reading error; a board answer built from the chart may differ from one built from the equations in the last printed digit.[^chart-vs-equation]

## 9. Air-conditioning processes

Most air-conditioning processes are **steady-flow** processes. Let state 1 be the inlet and state 2 the outlet, with $\dot m_a$ the mass flow of **dry air** (constant through the device) and $\dot m_w$ the water added ($+$) or removed ($-$) as liquid *(Cengel p. 737)*:

> [!info] Steady-flow balances for moist air
> - **Dry air:** $\dot m_{a1}=\dot m_{a2}=\dot m_a$
> - **Water:** $\dot m_a\omega_1+\dot m_{w,in}=\dot m_a\omega_2+\dot m_{w,out}$, so the liquid added or removed is $\dot m_a(\omega_2-\omega_1)$
> - **Energy:** $\dot Q-\dot W=\sum\dot m_{out}h_{out}-\sum\dot m_{in}h_{in}$, with each stream's enthalpy per kg dry air, $h=c_pT+\omega h_g$, and any liquid water carrying its own $h_f$
>
> Kinetic and potential energy are neglected. The work term is usually the fan, small against the other terms. Volume flow of the moist air is $\dot V=\dot m_av$ (with $v$ per kg dry air).
>
> *(Cengel p. 737)*

![[p2a5-05-process-lines.png|640]]
*Fig. 9. The processes of Section 9 on the psychrometric chart at 101.325 kPa. States: 1-2-3 heating with steam humidification (Example 14); 4-x-5 cooling and dehumidification (Example 15); 6-7 evaporative cooling (Example 16); 8-9 sensible heating (Example 13).*

Capote lists the eight basic processes by their direction on the chart: sensible heating (right), sensible cooling (left), humidifying (up), dehumidifying (down), and the four combinations *(Capote p. VI-4, set out in [[P4B.1 Psychrometrics and Air Conditioning Processes]])*. The rest of this section works the thermodynamics of each.

### 9.1 Simple heating and cooling

With no humidification, $\omega_1=\omega_2$ and the process is a horizontal line. The energy balance is

$$\dot Q=\dot m_a(h_2-h_1)\qquad\text{or}\qquad q=h_2-h_1\ \text{[kJ/kg dry air]}$$

During **heating** the dry-bulb temperature rises, the **relative humidity falls** (the moisture capacity grows while the moisture stays fixed) and the dew point is unchanged, which is why heated winter air feels dry. During **cooling** the opposite holds, and cooling stops short of the saturation curve; below the dew point it becomes dehumidification (Section 9.3) *(Cengel p. 737)*. Capote writes the sensible load as $Q_s=\dot m_sC_p(t_2-t_1)$ with $C_p$ = 1.0062 kJ/kg$\cdot$K for the air stream *(Capote p. VI-10)*.

> [!example] Worked Example 13. Sensible heating of an airstream (board-style problem, built on Section 9.1)
> Air at 15 deg C and 70 % relative humidity, 101.325 kPa, flows at 2 m$^3$/s through a heater that raises it to 30 deg C. Find the heating rate and the final relative humidity.
>
> **Basis:** $P_g$ at 15 deg C = 1.7058 kPa; at 30 deg C = 4.247 kPa; $\omega$ constant.
>
> $P_v=0.70(1.7058)=1.1941$ kPa, $\omega=0.622\dfrac{1.1941}{101.325-1.1941}=0.007417$ kg/kg
>
> $v_1=\dfrac{0.287(288.15)}{101.325-1.1941}=0.8259$ m$^3$/kg dry air, $\dot m_a=2/0.8259=2.422$ kg/s
>
> $h_1=1.005(15)+0.007417(2528.3)=15.08+18.75=33.83$ kJ/kg
>
> $h_2=1.005(30)+0.007417(2555.5)=30.15+18.96=49.11$ kJ/kg
>
> $\dot Q=\dot m_a(h_2-h_1)=2.422(49.11-33.83)=37.0$ kW
>
> $\phi_2=P_v/P_{g,30}=1.1941/4.247=0.281$
>
> > [!success] Answer
> > $\dot Q$ = 37.0 kW; $\phi_2$ = 28.1 %.
>
> Using only the dry-air specific heat gives $2.422(1.005)(15)=36.5$ kW, and Capote's $C_p$ = 1.0062 gives 36.5 kW: the moist-air enthalpy form is 1.3 % larger because the vapor is heated too.

### 9.2 Heating with humidification

Heating alone leaves the air too dry. The air is heated (1-2) and then humidified (2-3), by **steam** or by a **water spray**. Steam injection adds moisture and some heat, so the dry bulb rises ($T_3>T_2$); a water spray takes its latent heat from the air, so the air is cooled ($T_3<T_2$) and must be heated to a higher temperature in the first step to compensate *(Cengel p. 738)*.

> [!example] Worked Example 14. Heating and humidification of air (Cengel Example 14-5, pp. 739-740)
> Outdoor air at 10 deg C and 30 % relative humidity enters at 45 m$^3$/min. It is heated to 22 deg C and then humidified with steam to 25 deg C and 60 % relative humidity, all at 100 kPa. Find (a) the heat supplied, (b) the steam required.
>
> **Basis:** $h_g$ at 10 deg C = 2519.2, at 22 deg C = 2541.1 kJ/kg; $P_g$ at 10 deg C = 1.2282 kPa, at 25 deg C = 3.1699 kPa.
>
> **(a) Heating section** ($\omega_1=\omega_2$).
>
> $P_{v1}=0.30(1.2282)=0.3685$ kPa, $P_{a1}=100-0.3685=99.63$ kPa
>
> $v_1=\dfrac{R_aT_1}{P_{a1}}=\dfrac{0.287(283.15)}{99.63}=0.8156$ m$^3$/kg, $\dot m_a=45/0.8156=55.17$ kg/min
>
> $\omega_1=0.622\dfrac{0.3685}{99.63}=0.002300$
>
> $h_1=1.005(10)+0.002300(2519.2)=15.84$ kJ/kg, $h_2=1.005(22)+0.002300(2541.1)=27.96$ kJ/kg
>
> $\dot Q=\dot m_a(h_2-h_1)=55.17(27.96-15.84)=668$ kJ/min $=11.1$ kW
>
> **(b) Humidifying section.** At the exit $P_{v3}=0.60(3.1699)=1.902$ kPa:
>
> $\omega_3=0.622\dfrac{1.902}{100-1.902}=0.01206$
>
> $\dot m_w=\dot m_a(\omega_3-\omega_2)=55.17(0.01206-0.002300)=0.538$ kg/min
>
> > [!success] Answer
> > Heat supply 668 kJ/min (11.1 kW); steam 0.538 kg/min.
>
> The steam requirement is nearly one tonne per day, which is significant. Cengel's printed 673 kJ/min comes from rounding $h_1$ and $h_2$ to 15.8 and 28.0 before subtracting.[^cengel-ex145]

### 9.3 Cooling with dehumidification

If air is cooled below its dew point, moisture condenses. Hot, moist air enters the coil at state 1 and cools at constant $\omega$ to the dew point (state x, saturated); further cooling condenses water and keeps the air **saturated**, so the path follows the 100 % curve to state 2. The condensate leaves at (assumed) the exit temperature $T_2$ with enthalpy $h_{f2}$ *(Cengel p. 740)*:

$$\dot m_w=\dot m_a(\omega_1-\omega_2)\qquad \dot Q_{out}=\dot m_a(h_1-h_2)-\dot m_wh_{f2}$$

> [!example] Worked Example 15. Cooling and dehumidification of air (Cengel Example 14-6, p. 741)
> Air enters a window air conditioner at 1 atm, 30 deg C and 80 % relative humidity at 10 m$^3$/min and leaves as saturated air at 14 deg C. The condensate leaves at 14 deg C. Find the rates of heat and moisture removal.
>
> **Basis:** $P_g$ at 30 deg C = 4.247 kPa, at 14 deg C = 1.599 kPa; $h_f$ at 14 deg C = 58.79 kJ/kg. Cengel reads $\omega$ and $h$ from the chart; the equation values are used here.
>
> $\omega_1=0.622\dfrac{0.80(4.247)}{101.325-3.398}=0.02158$, $\omega_2=0.622\dfrac{1.599}{101.325-1.599}=0.009973$
>
> $h_1=1.005(30)+0.02158(2555.5)=85.30$ kJ/kg, $h_2=1.005(14)+0.009973(2526.5)=39.27$ kJ/kg
>
> $v_1=\dfrac{0.287(303.15)}{101.325-3.398}=0.8885$ m$^3$/kg, $\dot m_a=10/0.8885=11.26$ kg/min
>
> $\dot m_w=11.26(0.02158-0.009973)=0.1306$ kg/min
>
> $\dot Q_{out}=11.26(85.30-39.27)-0.1306(58.79)=518.1-7.7=510.4$ kJ/min
>
> > [!success] Answer
> > Moisture removal 0.131 kg/min; heat removal 510 kJ/min (8.51 kW, 2.42 TR).
>
> The equations agree with Cengel's chart-based 0.131 kg/min and 511 kJ/min. The condensate term, 7.7 kJ/min, is 1.5 % of the total; the common board shortcut $\dot m_a(h_1-h_2)$ alone gives 518 kJ/min. Conversion to tons: 8.51 kW $\div$ 3.516 kW/TR = 2.42 TR.

### 9.4 Evaporative cooling

Where the air is hot and dry, water can cool it without a refrigeration cycle. Air passes through a spray or wetted pad; water evaporates, absorbing its latent heat from the air and from the water itself, so the air temperature falls and its humidity rises. At the limit the air leaves saturated at the wet-bulb temperature, the **lowest temperature the process can reach** *(Cengel pp. 741-742)*.

The process is essentially the adiabatic saturation process, so it runs along a line of **constant wet bulb**. Because constant-wet-bulb lines nearly coincide with constant-enthalpy lines, $h_1\approx h_2$ is a good approximation. The performance of a real cooler is its **effectiveness** (saturation efficiency):

$$\varepsilon=\frac{T_1-T_2}{T_1-T_{wb}}$$

The same expression is the **efficiency of an air washer** with recirculated water.

> [!tip] Quick fact
> - Evaporative cooling: **$T_{wb}$ is the floor**; $h$ is nearly constant; $\omega$ rises; $\phi$ rises.
> - The temperature of a water-soaked cloth in dry air is the wet-bulb temperature (Cengel Example 14-7: on a desert at 120 deg F and 10 % relative humidity the wrapped head is cooled as much as 46 deg F) *(Cengel p. 743)*.
> - Air washer: dry bulb 33 deg C, wet bulb 19 deg C, exit dry bulb 23 deg C gives $\varepsilon=(33-23)/(33-19)=71.4$ %.

> [!example] Worked Example 16. Evaporative cooler (board-style problem, built on Section 9.4)
> Air at 38 deg C and 20 % relative humidity, 101.325 kPa, passes through an evaporative cooler of effectiveness 0.80. Find the exit temperature, the exit humidity ratio and relative humidity, and the water evaporated per 10 m$^3$/s of entering air.
>
> **Basis:** wet-bulb process; $P_g$ at 38 deg C = 6.633 kPa.
>
> $\omega_1=0.622\dfrac{0.20(6.633)}{101.325-1.327}=0.008251$ kg/kg
>
> **Wet bulb.** The adiabatic-saturation balance (Section 7) solved for the temperature with $\omega_1=0.008251$ gives $T_{wb}=20.7$ deg C.
>
> $T_2=T_1-\varepsilon(T_1-T_{wb})=38-0.80(38-20.73)=24.18$ deg C
>
> The exit state lies on the same wet-bulb line at 24.18 deg C: $\omega_2=0.01400$, $\phi_2=73.6$ %, and $h_1=59.40$, $h_2=59.93$ kJ/kg (equal within 1 %).
>
> $\Delta\omega=0.01400-0.008251=0.005748$ kg/kg
>
> $v_1=\dfrac{0.287(311.15)}{101.325-1.327}=0.8930$ m$^3$/kg, $\dot m_a=10/0.8930=11.20$ kg/s
>
> $\dot m_w=11.20(0.005748)=0.0644$ kg/s $=232$ kg/h
>
> > [!success] Answer
> > $T_2$ = 24.2 deg C; $\omega_2$ = 0.0140; $\phi_2$ = 74 %; water evaporated 0.0644 kg/s.
>
> The air is cooled 13.8 deg C and nearly saturated, with no refrigeration work.

### 9.5 Adiabatic mixing of airstreams

Large buildings, process plants and hospitals mix conditioned air with a fraction of fresh outside air. Heat transfer to the surroundings is small, there is no work, so the mixing section is adiabatic *(Cengel p. 743)*. With states 1 and 2 mixing to state 3:

> [!info] Adiabatic mixing of two airstreams
> - **Dry air:** $\dot m_{a1}+\dot m_{a2}=\dot m_{a3}$
> - **Water:** $\dot m_{a1}\omega_1+\dot m_{a2}\omega_2=\dot m_{a3}\omega_3$
> - **Energy:** $\dot m_{a1}h_1+\dot m_{a2}h_2=\dot m_{a3}h_3$
>
> Eliminating $\dot m_{a3}$:
>
> $$\frac{\dot m_{a1}}{\dot m_{a2}}=\frac{\omega_2-\omega_3}{\omega_3-\omega_1}=\frac{h_2-h_3}{h_3-h_1}$$
>
> *(Cengel p. 743)*

![[p2a5-06-adiabatic-mixing.png|640]]
*Fig. 10. Adiabatic mixing of two airstreams: schematic and the straight-line rule on the chart, state 3 between 1 and 2 with $\overline{13}/\overline{32}=\dot m_{a2}/\dot m_{a1}$ (states of Example 17; Cengel Fig. 14-29, redrawn).*

Each ratio equates the slope of the line 1-3 to the slope of 3-2, so **state 3 lies on the straight line joining states 1 and 2**, and its distance from state 1 is proportional to the mass flow of stream 2 *(Cengel p. 743)*. The mass-weighted average of the dry-bulb temperatures is a good approximation of $T_3$ (a good estimate when the humidity ratios are small). Because the saturation curve is concave, two states near saturation can join in a line that crosses the curve; state 3 then lies in the fog region, **water condenses**, and the mixture is saturated with liquid droplets *(Cengel p. 743)*.

> [!example] Worked Example 17. Mixing of conditioned air with outdoor air (Cengel Example 14-8, pp. 744-745)
> Saturated air at 14 deg C leaves a cooling section at 50 m$^3$/min and is mixed adiabatically at 1 atm with outside air at 32 deg C and 60 % relative humidity at 20 m$^3$/min. Find the humidity ratio, relative humidity, dry-bulb temperature and volume flow of the mixture.
>
> **Basis:** $P_g$ at 14 deg C = 1.599 kPa, at 32 deg C = 4.7596 kPa; equation values (Cengel's chart readings in parentheses).
>
> | State | $\omega$ | $h$, kJ/kg | $v$, m$^3$/kg |
> |---|---|---|---|
> | 1 (14 deg C, 100 %) | 0.009973 (0.0100) | 39.27 (39.4) | 0.8264 (0.826) |
> | 2 (32 deg C, 60 %) | 0.01804 (0.0182) | 78.32 (79.0) | 0.8894 (0.889) |
>
> $\dot m_{a1}=50/0.8264=60.50$ kg/min, $\dot m_{a2}=20/0.8894=22.49$ kg/min, $\dot m_{a3}=82.99$ kg/min
>
> $\omega_3=\dfrac{60.50(0.009973)+22.49(0.01804)}{82.99}=0.01216$
>
> $h_3=\dfrac{60.50(39.27)+22.49(78.32)}{82.99}=49.85$ kJ/kg
>
> Solving $h_3=1.005T_3+\omega_3h_g(T_3)$: $T_3=18.9$ deg C; the mass-weighted average temperature is 18.88 deg C.
>
> $P_{v3}=\dfrac{P\omega_3}{0.622+\omega_3}=\dfrac{101.325(0.01216)}{0.63416}=1.943$ kPa, $P_g$ at 18.93 deg C = 2.188 kPa, $\phi_3=1.943/2.188=0.888$
>
> $v_3=\dfrac{0.287(292.08)}{101.325-1.943}=0.8435$ m$^3$/kg
>
> $\dot V_3=\dot m_{a3}v_3=82.99(0.8435)=70.0$ m$^3$/min
>
> > [!success] Answer
> > $\omega_3$ = 0.0122 kg/kg; $\phi_3$ = 89 %; $T_3$ = 18.9 deg C; $\dot V_3$ = 70.0 m$^3$/min.
>
> The volume flow of the mixture nearly equals the sum of the entering flows (70 against 70 m$^3$/min), which is typical of air-conditioning work.

> [!example] Worked Example 18. Recirculated and fresh air in a duct (board-style problem, built on Section 9.5)
> Room air at 26 deg C and 50 % relative humidity is mixed with outdoor air at 35 deg C and 60 % relative humidity so that **25 % of the dry-air mass** comes from outdoors, at 101.325 kPa. Find the state of the mixture.
>
> **Basis:** equation values; $P_g$ at 26 deg C = 3.364 kPa, at 35 deg C = 5.629 kPa.
>
> $\omega_r=0.010499$, $h_r=52.89$ kJ/kg; $\omega_o=0.021448$, $h_o=90.18$ kJ/kg
>
> $\omega_3=0.75(0.010499)+0.25(0.021448)=0.013236$
>
> $h_3=0.75(52.89)+0.25(90.18)=62.21$ kJ/kg
>
> $T_3$ from $h_3=1.005T_3+\omega_3h_g(T_3)$: **28.3 deg C** (the weighted average of dry bulbs is 28.25 deg C)
>
> $\phi_3=P_{v3}/P_g(28.3)=0.549$
>
> > [!success] Answer
> > $\omega$ = 0.0132 kg/kg; $h$ = 62.2 kJ/kg; $T_{db}$ = 28.3 deg C; $\phi$ = 55 %.

## 10. Wet cooling towers

Power plants and large air-conditioning systems reject large amounts of waste heat. When water supply is limited or thermal pollution matters, the heat is rejected to the atmosphere with **cooling water** recirculating between the heat source (the condenser) and the sink (the air). A **wet cooling tower** is a semi-enclosed **evaporative cooler**: warm water sprayed into a rising airstream is cooled mainly by the **evaporation of a small fraction**, usually a few percent, while the air warms and humidifies *(Cengel p. 745; Capote p. VI-6)*.

![[p2a5-07-cooling-tower.png|560]]
*Fig. 11. Induced-draft counterflow wet cooling tower with the flows of Example 19, and the temperature scale for range and approach (Cengel Fig. 14-30; Capote p. VI-6, redrawn).*

Warm water is pumped to the top and sprayed over fill; air enters at the bottom and leaves at the top; **drift eliminators** above the spray catch droplets; the cooled water collects in the basin and returns to the condenser. **Make-up water** replaces what is evaporated and carried off as drift *(Cengel p. 745)*.

### 10.1 Types

- **Forced or induced draft:** a fan moves the air. The tower of Fig. 11 is induced-draft counterflow.
- **Natural-draft:** the moist tower air is lighter than outside air, so it rises as in a chimney; no fan power, but a much higher construction cost. The hyperbolic profile, often over 100 m high, is for **structural strength, not thermodynamic reasons** *(Cengel p. 745)*.
- **Spray pond:** water sprayed into the air above a pond; it needs 25 to 50 times the area of a tower and loses much water to drift. A still **cooling pond** needs about 20 times the area of a spray pond *(Cengel p. 746)*.

### 10.2 Range, approach and effectiveness

> [!info] Range, approach and tower efficiency
> With $t_3$ the hot water entering, $t_4$ the cold water leaving, and $t_{wb1}$ the wet bulb of the **entering air**:
>
> - **Range** $=t_3-t_4$: the temperature drop of the water.
> - **Approach** $=t_4-t_{wb1}$: how close the cold water comes to the wet bulb of the entering air. It is never zero.
> - **Efficiency** $e=\dfrac{t_3-t_4}{t_3-t_{wb1}}=\dfrac{\text{range}}{\text{range}+\text{approach}}$.
>
> *(Capote pp. VI-6 to VI-7)*

> [!tip] Quick fact
> - **The wet bulb of the entering air is the theoretical limit** to which water can be cooled; the approach measures how far the tower falls short.
> - Typical make-up is a **few percent** of the circulating water (Example 19: 1.8 %; Example 20: 1.5 %).
> - Make-up water replaces the water evaporated into the air, $\dot m_a(\omega_2-\omega_1)$, plus drift; drift is neglected in the balances.

### 10.3 Balances

Take the whole tower as the control volume, neglect fan work, and let the water leave as liquid at $t_4$:

- **Dry air:** $\dot m_{a1}=\dot m_{a2}=\dot m_a$.
- **Water evaporated (make-up):** $\dot m_{makeup}=\dot m_a(\omega_2-\omega_1)$; the liquid leaving is $\dot m_4=\dot m_3-\dot m_a(\omega_2-\omega_1)$.
- **Energy:** $\dot m_ah_1+\dot m_3h_{w3}=\dot m_ah_2+\dot m_4h_{w4}$, which gives

$$\dot m_a=\frac{\dot m_3(h_{w3}-h_{w4})}{(h_2-h_1)-(\omega_2-\omega_1)h_{w4}}$$

The enthalpies $h_{w3}$ and $h_{w4}$ are those of saturated liquid water at $t_3$ and $t_4$ *(Cengel p. 746)*. Capote's working form neglects the make-up term and uses $c_p=4.187$ kJ/kg$\cdot$K for the water:

$$\dot m_a(h_2-h_1)=\dot m_3c_{p,w}(t_3-t_4)$$

*(Capote p. VI-7)*. The full energy balance with the make-up stream written out is the last equation on that page, $m_1h_1+m_3h_3+(m_3-m_4)h_5=m_1h_2+m_4h_4$. The exact and simplified forms differ by a few percent in the air flow (Example 20).

> [!example] Worked Example 19. Cooling of a power plant by a cooling tower (Cengel Example 14-9, pp. 746-747)
> Cooling water leaves the condenser and enters a wet cooling tower at 35 deg C at 100 kg/s. It is cooled to 22 deg C by air entering at 1 atm, 20 deg C, 60 % relative humidity and leaving saturated at 30 deg C. Neglect fan power. Find (a) the volume flow of air entering and (b) the make-up water.
>
> **Basis:** $h_f$ at 35 deg C = 146.63, at 22 deg C = 92.28 kJ/kg (Cengel 146.64 and 92.28); adiabatic tower; equation values for the air states (Cengel chart readings in parentheses).
>
> | State | $\omega$ | $h$, kJ/kg dry air | $v$, m$^3$/kg |
> |---|---|---|---|
> | 1 (20 deg C, 60 %) | 0.008737 (0.0087) | 42.27 (42.2) | 0.8420 (0.842) |
> | 2 (30 deg C, saturated) | 0.02721 (0.0273) | 99.69 (100.0) | |
>
> **(a)** $\dot m_a=\dfrac{100(146.63-92.28)}{(99.69-42.27)-(0.02721-0.008737)(92.28)}=\dfrac{5435}{57.42-1.705}=97.5$ kg/s
>
> $\dot V_1=\dot m_av_1=97.5(0.8420)=82.1$ m$^3$/s
>
> **(b)** $\dot m_{makeup}=\dot m_a(\omega_2-\omega_1)=97.5(0.02721-0.008737)=1.80$ kg/s
>
> > [!success] Answer
> > Air entering 82 m$^3$/s (97.5 kg/s dry air); make-up water 1.80 kg/s.
>
> Over 98 % of the cooling water is saved and recirculated. Cengel's chart-based $\dot m_a$ = 96.9 kg/s and 81.6 m$^3$/s differ by 0.7 %, from reading $\omega_2$ and $h_2$ off the chart.[^cengel-ex149]

> [!example] Worked Example 20. Range, approach, effectiveness, air flow and make-up (board-style problem, built on Section 10)
> A cooling tower receives 50 kg/s of water at 40 deg C and cools it to 30 deg C. The entering air is at 30 deg C dry bulb and 25 deg C wet bulb (101.325 kPa); the air leaves saturated at 36 deg C. Find the range, approach, efficiency, heat rejected, air flow and make-up water.
>
> **Basis:** $c_{p,w}=4.187$ kJ/kg$\cdot$K for the heat rate; exact enthalpies for the air balance.
>
> **Range** $=40-30=10$ K. **Approach** $=30-25=5$ K. **Efficiency** $e=10/(10+5)=66.7$ %.
>
> $\dot Q=\dot m_wc_{p,w}(t_3-t_4)=50(4.187)(10)=2093.5$ kW
>
> **Entering air** (30 deg C dry bulb, 25 deg C wet bulb): $\omega_1=0.01804$, $\phi_1=67.0$ %, $h_1=76.25$ kJ/kg, $v_1=0.8836$ m$^3$/kg.
>
> **Leaving air** (saturated, 36 deg C, $P_g=5.948$ kPa): $\omega_2=0.622\dfrac{5.948}{101.325-5.948}=0.03879$, $h_2=1.005(36)+0.03879(2566.3)=135.73$ kJ/kg.
>
> **Air flow, Capote's simplified form:** $\dot m_a=\dfrac{2093.5}{135.73-76.25}=35.20$ kg/s
>
> **Air flow, full balance:** $\dot m_a=\dfrac{50(167.53-125.73)}{(135.73-76.25)-(0.03879-0.01804)(125.73)}=\dfrac{2090}{56.87}=36.75$ kg/s
>
> $\dot V_1=36.75(0.8836)=32.5$ m$^3$/s; $L/G=50/36.75=1.36$
>
> **Make-up water** $=36.75(0.03879-0.01804)=0.763$ kg/s $=1.53$ % of the circulating water (simplified air flow: 0.730 kg/s).
>
> > [!success] Answer
> > Range 10 K; approach 5 K; efficiency 66.7 %; heat rejected 2094 kW; air 36.8 kg/s (32.5 m$^3$/s); make-up 0.763 kg/s.
>
> The simplified form of Capote understates the air flow by 4 % and the make-up by the same fraction. State which form is used; given only $c_{p,w}$, the range and the two air enthalpies, the simplified form is the one the data support.

## 11. Self-checks

> [!question]- 1. A mixture is 40 % He and 60 % N$_2$ by mass. A student takes the partial pressure of He as 0.40 times the total pressure. What is wrong, and what is the correct fraction?
> > [!success]- Answer
> > Partial pressure is $y_iP$, the **mole** fraction, not the mass fraction. $y_{He}=(0.40/4.003)/(0.40/4.003+0.60/28.013)=0.09993/(0.09993+0.02142)=0.8235$. Helium is light, so a mixture that is 40 % He by mass is 82 % He by moles and the helium carries 82 % of the pressure.

> [!question]- 2. Why does Dalton's law become a poor model at high pressure while Amagat's law holds up better?
> > [!success]- Answer
> > Dalton's law gives each gas the whole volume at the mixture temperature and ignores the forces between unlike molecules, so it tends to underpredict the pressure when molecules are close together. Amagat's law evaluates each component at the **mixture pressure**, which already carries the influence of the other molecules. For ideal gases they agree exactly.

> [!question]- 3. Two different ideal gases at equal $T$ and $P$ are mixed in an insulated vessel. What happens to $T$, $P$ and the entropy of the system? What if both chambers held the same gas?
> > [!success]- Answer
> > $T$ and $P$ are unchanged; the entropy rises by $-R_u\sum N_i\ln y_i>0$, so exergy $T_0\Delta S$ is destroyed. For the **same gas** nothing changes: $\Delta S=0$.

> [!question]- 4. Air at 25 deg C is cooled at constant pressure from 60 % relative humidity to 15 deg C without condensing. Which of $\omega$, $\phi$, $T_{dp}$ and $v$ change?
> > [!success]- Answer
> > $\omega$ and $T_{dp}$ stay constant (no moisture is added or removed). $\phi$ rises, since $P_g$ falls while $P_v$ is fixed, and $v=R_aT/(P-P_v)$ falls with $T$.

> [!question]- 5. A sling psychrometer reads the same temperature on both thermometers. What is the relative humidity and what is the dew point?
> > [!success]- Answer
> > The depression is zero, so the air is saturated: $\phi=100$ %, and the dew point equals the dry-bulb temperature.

> [!question]- 6. Why is the enthalpy of moist air written per kg of **dry air**, and what is the mass flow in a psychrometric balance?
> > [!success]- Answer
> > The mass of dry air is the only constant through a process; the mass of vapor changes with evaporation and condensation. All flows in the balances are flows of dry air, and $h$, $\omega$, $v$ are per kg dry air. Volume flow is $\dot m_av$.

> [!question]- 7. In Example 15 the condensate term is only 1.5 % of the heat removal. When may it not be neglected?
> > [!success]- Answer
> > The term is $\dot m_w h_{f2}$. It grows with the moisture removed and with the coil-exit temperature. A problem that supplies $h_f$ of the condensate intends it to be included; one that does not, intends it to be neglected.

> [!question]- 8. A cooling tower is specified with a 4 K approach and a 12 K range. What is its efficiency, and what is the lowest temperature to which it can cool the water?
> > [!success]- Answer
> > $e=12/(12+4)=75$ %. It cannot cool the water below the wet bulb of the entering air, $t_{wb1}=t_4-4$ K.

## Board-Exam Solving Guide (Under 3 Minutes)

**Pattern 1. Composition, molecular mass and partial pressure of a gas mixture**

- **Spot it:** an analysis "by volume" or "by mass"; a request for $M$, $R$, density, mass or mole fraction, partial pressure, or conversion between analyses.
- **3-Minute Steps:**
  1. Convert everything to **kmol** per 100 kg (mass analysis) or per 100 kmol (volume analysis): $N_i=m_i/M_i$.
  2. $y_i=N_i/N_m$; $M_m=\sum y_iM_i$ (or $100/\sum N_i$ per 100 kg).
  3. Mass fraction $=y_iM_i/M_m$.
  4. Partial pressure $P_i=y_iP$ (ideal gas); density $\rho=PM_m/(R_uT)$; $R_m=8.314/M_m$.
- **Traps and conventions:** percent by volume = percent by mole = pressure fraction (ideal gas); never weight $P_i$ by mass fraction. Use $M$ = 28.97 for air and round $M$ the way the problem does (28 for N$_2$ and CO, 44 CO$_2$, 32 O$_2$, 16 CH$_4$).
- **Sanity check:** $\sum y_i=1$ and $\sum mf_i=1$; the light gas has the larger mole fraction than mass fraction.

**Pattern 2. Gas mixture in a tank or a process (final T, P; work; entropy)**

- **Spot it:** two or more gases in tanks, "connected by a valve", "mixture expands in a turbine", "find $c_p$, $c_v$, $k$ of the mixture".
- **3-Minute Steps:**
  1. $c_{p,m}=\sum mf_ic_{p,i}$, $c_{v,m}=\sum mf_ic_{v,i}$; $R_m=c_{p,m}-c_{v,m}$; $k_m=c_{p,m}/c_{v,m}$.
  2. Closed insulated rigid mixing: $\sum m_ic_{v,i}(T_f-T_i)=0$, then $P_f=(\sum m_iR_i)T_f/V_{total}$.
  3. Turbine or compressor of a mixture: use $k_m$ in $T_{2s}=T_1(P_2/P_1)^{(k-1)/k}$ and the efficiency definition.
  4. Mixing entropy at equal $T$ and $P$: $\Delta S=-R_u\sum N_i\ln y_i$.
- **Traps and conventions:** the final temperature is **heat-capacity** weighted; use partial pressures in $\Delta s_i$ when the composition changes; real gas at high $P$: use $Z_m=\sum y_iZ_i$ (Amagat) or Kay's rule, not the ideal-gas equation.
- **Sanity check:** the final $T$ lies between the initial temperatures; mixing entropy is positive and at most $R_u\ln2$ per kmol for two gases.

**Pattern 3. Moist-air properties from two readings**

- **Spot it:** "dry-bulb", "wet-bulb", "relative humidity", "dew point", "humidity ratio", "specific volume", "enthalpy of the air".
- **3-Minute Steps:**
  1. $P_g=P_{sat}@T_{db}$; from $\phi$: $P_v=\phi P_g$.
  2. $\omega=0.622P_v/(P-P_v)$.
  3. $h=1.005\,t+\omega h_g(t)$ (or $1.005t+\omega(2501+1.86t)$); $v=0.287\,T/(P-P_v)$.
  4. Dew point $=T_{sat}@P_v$. Wet bulb given: $\omega_1=[c_p(T_{wb}-T_{db})+\omega_{wb}h_{fg}]/(h_{g1}-h_{f,wb})$, $\omega_{wb}$ from $P_g@T_{wb}$.
  5. Degree of saturation $\mu=\omega/\omega_g=\phi(P-P_g)/(P-P_v)$.
- **Traps and conventions:** per kg of **dry** air; $v$ is not the inverse of the mixture density; at altitude use the actual $P$; wet-bulb depression converts by 1.8 only; $c_p$ = 1.005 (Cengel), 1.006 (ASHRAE), 1.0062 (Capote), 1.0 (some answer keys); 0.622 against 0.62198 is immaterial.
- **Sanity check:** $T_{dp}\le T_{wb}\le T_{db}$; $\omega\le\omega_g$; at 25 deg C, 60 % relative humidity, $\omega$ is about 0.012.

**Pattern 4. Heating, cooling and dehumidifying load on an airstream**

- **Spot it:** "air is heated/cooled from state 1 to state 2", "moisture removed", "coil load in kW or TR", "steam required".
- **3-Minute Steps:**
  1. $\dot m_a=\dot V_1/v_1$ with $v_1$ per kg dry air.
  2. Sensible only ($\omega$ constant): $\dot Q=\dot m_a(h_2-h_1)\approx\dot m_a(1.005+1.82\omega)\Delta t$.
  3. Humidification: $\dot m_w=\dot m_a(\omega_3-\omega_2)$; the steam also adds energy.
  4. Dehumidifying coil (air leaves saturated): $\dot m_w=\dot m_a(\omega_1-\omega_2)$, $\dot Q=\dot m_a(h_1-h_2)-\dot m_wh_{f2}$; $\mathrm{TR}=\dot Q/3.516$.
- **Traps and conventions:** the board units kJ/min, kg/min versus kW, kg/s; condensate enthalpy is often neglected; 1 TR = 3.516 kW; sensible heat factor and bypass factor are in [[P4B.1 Psychrometrics and Air Conditioning Processes]].
- **Sanity check:** heating at constant $\omega$ lowers $\phi$; the moisture removed per kg of dry air is a few grams.

**Pattern 5. Mixing, evaporative cooling and air washers**

- **Spot it:** "fresh air mixed with recirculated air", "evaporative cooler", "air washer", "saturation efficiency".
- **3-Minute Steps:**
  1. Mixing: $\omega_3,h_3$ are **mass-of-dry-air** weighted averages; find $T_3$ from $h_3$ and $\omega_3$ (or use the weighted dry bulb as an estimate).
  2. Mixing ratio from the chart: $\overline{13}/\overline{32}=\dot m_{a2}/\dot m_{a1}$.
  3. Evaporative cooler: $T_2=T_1-\varepsilon(T_1-T_{wb})$ along the constant-wet-bulb line; water $=\dot m_a(\omega_2-\omega_1)$.
- **Traps and conventions:** weight by **dry-air mass**, not by volume flow, unless specific volumes are equal; evaporation cools along constant $T_{wb}$ (about constant $h$), never to below $T_{wb}$; check for fog if the mixing states are near saturation.
- **Sanity check:** $T_3$ lies on the segment between the two dry bulbs; $\varepsilon\le1$.

**Pattern 6. Cooling tower**

- **Spot it:** "range", "approach", "efficiency of the tower", "make-up water", "air flow required", "hot water in at ... cold water out at ...".
- **3-Minute Steps:**
  1. Range $=t_3-t_4$; approach $=t_4-t_{wb1}$; $e=\text{range}/(\text{range}+\text{approach})$.
  2. Heat rejected $\dot Q=\dot m_wc_{p,w}(t_3-t_4)$, $c_{p,w}$ = 4.187.
  3. Air flow: $\dot m_a=\dot Q/(h_2-h_1)$; Cengel exact form adds $-(\omega_2-\omega_1)h_{w4}$ to the denominator.
  4. Make-up $=\dot m_a(\omega_2-\omega_1)$.
- **Traps and conventions:** approach refers to the wet bulb of the **entering** air; the board form neglects the make-up enthalpy (difference of a few percent).
- **Sanity check:** make-up is a few percent of the circulating water (Examples 19 and 20: 1.8 % and 1.5 %); the cold water cannot fall below the entering wet bulb.

## Appendix A. Formula sheet

**Gas mixtures**

| Quantity | Relation |
|---|---|
| Mass and mole fractions | $mf_i=m_i/m_m$; $y_i=N_i/N_m$; $\sum mf_i=\sum y_i=1$ |
| Apparent molar mass | $M_m=\sum y_iM_i=1/\sum(mf_i/M_i)$, kg/kmol |
| Apparent gas constant | $R_m=R_u/M_m$; $R_u=8.314$ kJ/kmol$\cdot$K |
| Fraction conversion | $mf_i=y_iM_i/M_m$ |
| Dalton | $P_m=\sum P_i(T_m,V_m)$; ideal gas: $P_i=y_iP_m$ |
| Amagat | $V_m=\sum V_i(T_m,P_m)$; ideal gas: $V_i=y_iV_m$ |
| Mixture compressibility | $Z_m=\sum y_iZ_i$; $PV=Z_mNR_uT$ |
| Kay's rule | $P'_{cr}=\sum y_iP_{cr,i}$; $T'_{cr}=\sum y_iT_{cr,i}$ |
| Mixture properties | $u_m,h_m,s_m,c_{p,m},c_{v,m}=\sum mf_i(\cdot)_i$; per kmol with $y_i$ |
| Specific-heat relations | $c_{p,m}-c_{v,m}=R_m$; $k_m=c_{p,m}/c_{v,m}$ |
| Entropy change of component | $\Delta s_i=c_{p,i}\ln(T_2/T_1)-R_i\ln(P_{i,2}/P_{i,1})$, $P_i=y_iP_m$ |
| Mixing at equal $T,P$ | $\Delta S=-R_u\sum N_i\ln y_i$; $X_{dest}=T_0\Delta S$ |

**Moist air** (per kg dry air; $T$ in deg C in $h$ formulas)

| Quantity | Relation |
|---|---|
| Total pressure | $P=P_a+P_v$ |
| Relative humidity | $\phi=P_v/P_g$, $P_g=P_{sat}@T_{db}$ |
| Humidity ratio | $\omega=0.622P_v/(P-P_v)=0.622\phi P_g/(P-\phi P_g)$ |
| Relative humidity from $\omega$ | $\phi=\omega P/[(0.622+\omega)P_g]$ |
| Degree of saturation | $\mu=\omega/\omega_g=\phi(P-P_g)/(P-P_v)$ |
| Dew point | $T_{dp}=T_{sat}@P_v$ |
| Enthalpy | $h=c_pT+\omega h_g$; $c_p=1.005$; $h_g\approx2500.9+1.82T$ (ASHRAE: $1.006T+\omega(2501+1.86T)$) |
| Specific volume | $v=R_aT/(P-P_v)=R_aT(1+1.608\omega)/P$; $R_a=0.287$, $R_v=0.4615$ |
| Adiabatic saturation | $\omega_1=[c_p(T_2-T_1)+\omega_2h_{fg2}]/(h_{g1}-h_{f2})$ |
| Steady-flow balances | $\dot m_{a1}=\dot m_{a2}$; $\dot m_w=\dot m_a(\omega_2-\omega_1)$; $\dot Q=\dot m_a(h_2-h_1)\mp\dot m_wh_f$ |
| Mixing of airstreams | $\dot m_{a1}/\dot m_{a2}=(\omega_2-\omega_3)/(\omega_3-\omega_1)=(h_2-h_3)/(h_3-h_1)$ |
| Evaporative cooler | $\varepsilon=(T_1-T_2)/(T_1-T_{wb})$ |
| Cooling tower | range $=t_3-t_4$; approach $=t_4-t_{wb1}$; $e=\mathrm{range}/(\mathrm{range}+\mathrm{approach})$ |
| Tower air flow | $\dot m_a=\dot m_3(h_{w3}-h_{w4})/[(h_2-h_1)-(\omega_2-\omega_1)h_{w4}]$; simple: $\dot m_a(h_2-h_1)=\dot m_wc_{p,w}(t_3-t_4)$ |
| Make-up water | $\dot m_{makeup}=\dot m_a(\omega_2-\omega_1)$ |
| Refrigeration ton | 1 TR = 3.516 kW |

## Appendix B. Board traps

1. **Mole fraction against mass fraction.** Partial pressure and volume fraction use $y_i$ (moles). Mass fraction gives a different, wrong number for the lighter gas.
2. **"By volume" means by mole**, for an ideal gas only. For a real gas at high pressure, Amagat's law with $Z$ is needed.
3. **Mixture averages.** Per-mass properties use mass fractions, per-mole properties use mole fractions; $c_{p,m}$ in kJ/kg$\cdot$K never takes mole fractions.
4. **Entropy of a component uses its partial pressure**, not the mixture pressure, when the composition changes.
5. **Heat-capacity-weighted final temperature** in adiabatic mixing of different gases; averaging by mass is wrong unless the $c_v$ values are equal.
6. **Everything in moist-air problems is per kg of dry air.** $v$ is m$^3$ per kg dry air, and $1/v$ is the dry-air density, not the mixture density.
7. **$P_g$ is at the dry-bulb temperature**, not the wet bulb, in $\phi=P_v/P_g$. The wet-bulb temperature is used only in the adiabatic-saturation equation.
8. **Relative humidity changes with temperature at constant $\omega$**; the dew point stays constant.
9. **Wet-bulb depression** is a difference: 17 deg C = 30.6 deg F, not 62.6.
10. **Barometric pressure.** Charts at 101.325 kPa apply at sea level only; at altitude compute with the given pressure ($\omega$ at 85 kPa, 25 deg C, 60 % is 0.0142 against 0.0119 at sea level).
11. **Enthalpy conventions differ** in $c_p$ (1.005, 1.006, 1.0062, 1.0) and $h_g$ (table, $2500.9+1.82t$, $2501+1.86t$, or Capote's 2442 kJ/kg latent value); the answers agree within 0.3 % and an answer key's choice can sit on either side.[^conventions]
12. **Chart value against equation value.** The third digit disagrees; compute exactly when the choices are close, read the chart only to see the process.[^chart-vs-equation]
13. **Cooling tower approach** is $t_4-t_{wb1}$ with the **entering-air** wet bulb; efficiency is range over (range plus approach), not the fraction of heat removed.
14. **Simplified tower balance** (Capote) neglects the make-up enthalpy; exact and simplified air flows differ by about 4 % in Example 20.
15. **Dehumidifying coil.** Air leaves along the saturation curve; moisture removed is $\dot m_a(\omega_1-\omega_2)$ even though the dry bulb falls; the condensate enthalpy term is small but not zero.

## Appendix C. Source index

**Cengel and Boles, *Thermodynamics: An Engineering Approach*, 8th edition (2015)** (printed page = PDF page minus 27)

| Pages | Content | Section |
|---|---|---|
| 687-688 | Chapter 13 opener; composition, mass and mole fractions | 1 |
| 689-690 | Example 13-1; P-v-T behavior of mixtures | 1.1, 2 |
| 690-692 | Dalton, Amagat, partial pressure, Orsat analysis, Z of mixtures | 2, 3 |
| 692-695 | Kay's rule, Example 13-2 | 3 |
| 695-698 | Properties of gas mixtures, Gibbs-Dalton law, Example 13-3 | 4 |
| 699-700 | Mixing entropy, Example 13-4; real-gas mixtures | 5, 3 |
| 701-724 | Real-gas mixture properties, Example 13-5, partial molar properties, chemical potential and Example 13-6 | not used (beyond the scope of this pack) |
| 725-727 | Dry and atmospheric air, ideal-gas model, $h_g$ fit | 6.1 |
| 727-728 | Humidity ratio, relative humidity, enthalpy of air | 6.2, 6.3 |
| 728-729 | Example 14-1 | Example 8 |
| 729-731 | Dew point, Example 14-2 | 6.4, Example 9 |
| 731-734 | Adiabatic saturation, wet bulb, Example 14-3 | 7, Example 11 |
| 734-735 | Psychrometric chart, Example 14-4 | 8 |
| 735-737 | Human comfort and air-conditioning | not used (applied; see [[P4B.1 Psychrometrics and Air Conditioning Processes]]) |
| 737-741 | Air-conditioning processes; Examples 14-5 (pp. 739-740), 14-6 (p. 741) | 9.1 to 9.3 |
| 741-743 | Evaporative cooling, Example 14-7 (p. 743) | 9.4 |
| 743-745 | Adiabatic mixing, Example 14-8 | 9.5 |
| 745-747 | Wet cooling towers (types, pp. 745-746), Example 14-9 | 10 |
| 748-758 | Summary and problems | not used |

**Capote and Mandawe, *Industrial Plant Engineering Reviewer*, Chapter 6** (scanned; read from page renders)

| Pages | Content | Section |
|---|---|---|
| VI-1 | Definitions: air conditioning, psychrometry, saturated and unsaturated air, moist air, dry air, vapor, temperatures | 6, 7.2 |
| VI-2 to VI-3 | Dew point, pressure, humidity ratio, relative humidity, specific volume, density, enthalpy, degree of saturation | 6.2 to 6.4 |
| VI-4 to VI-5 | Chart processes, cooling load | 9 (via [[P4B.1 Psychrometrics and Air Conditioning Processes]]) |
| VI-6 to VI-7 | Cooling tower: range, approach, efficiency, make-up, balances | 10 |
| VI-8 to VI-10 | Dryers, hygroscopic materials, sensible heat load | 9.1; dryers not used (see [[P4B.1 Psychrometrics and Air Conditioning Processes]]) |
| VI-11 | Latent load, SHR, mixing, ventilation load | not used (applied loads; [[P4B.1 Psychrometrics and Air Conditioning Processes]]) |

**Other sources.** Hipolito Sta. Maria, *Thermodynamics* (79-page PDF): the text layer contains no gas-mixture or psychrometric material, so it is not cited. The PIPE ALCO board book is cited only through [[P4B.1 Psychrometrics and Air Conditioning Processes]] (ALCO Nos. 31 to 35) for the enthalpy convention.

[^cengel-rounding]: Cengel computes $N_m=1.023$ kmol from three-figure mole numbers and prints $R_m=8.314/19.6=0.424$ kJ/kg$\cdot$K; with unrounded numbers $M_m=19.563$ and $R_m=0.4250$. *(Cengel p. 690)*

[^cengel-ds]: Cengel prints $s_2-s_1=0.2658$ kJ/kg$\cdot$K, $x_{dest}=79.2$ kJ/kg and $\eta_{II}=89.4$ %. Its own inputs ($c_p=2.209$, $R=0.7836$, $T_2/T_1=298.5/600$, $P_2/P_1=0.1$) give $0.2627$ kJ/kg$\cdot$K by $c_p\ln(T_2/T_1)-R\ln(P_2/P_1)$: $-1.5413+1.8040$. The corrected values are used in the text. *(Cengel p. 698)*

[^conventions]: Cengel uses $c_p=1.005$ kJ/kg$\cdot$K and $h_g$ from Table A-4 or $2500.9+1.82T$; ASHRAE uses 1.006 and $2501+1.86t$; Capote uses $C_p=1.0062$ for sensible load and $h_v=2442$ kJ/kg as an average latent value (*Capote pp. VI-10, VI-11*); board solution books often use $h=1.0\,t+\omega h_g$ (see [[P4B.1 Psychrometrics and Air Conditioning Processes]], "Enthalpy convention"). At 30 deg C and $\omega=0.015$ the enthalpy is 68.50 (ASHRAE), 68.48 (Cengel), 68.52 (Capote $C_p$ with table $h_g$) or 68.33 (with $C_p=1.0$) kJ/kg: all within 0.3 %. Textbook physics prevails in the text; the board's choice is flagged here, in Pattern 3 of the Solving Guide and in Appendix B.

[^chart-vs-equation]: Cengel reads $\omega$ = 0.0142, $h$ = 71.5, $T_{wb}$ = 24 deg C for 35 deg C and 40 % (Example 14-4, *Cengel p. 735*); the equations give 0.01414, 71.43 and 23.9 deg C. The chart is plotted from the same relations, so the differences are reading and printing error, not physics. Board solution books that read the chart or an older table differ from Cengel and ASHRAE in the third digit (see [[P4B.1 Psychrometrics and Air Conditioning Processes]]).

[^cengel-ex145]: Example 14-5 prints $h_1$ = 15.8 and $h_2$ = 28.0 kJ/kg and $\dot Q=55.2(28.0-15.8)=673$ kJ/min. Unrounded, $h_2-h_1=12.11$ kJ/kg and $\dot Q$ = 668 kJ/min; the printed steam rate (0.539 kg/min) and the unrounded one (0.538) agree. *(Cengel pp. 739-740)*

[^cengel-ex149]: Example 14-9 reads $\omega_2$ = 0.0273 and $h_2$ = 100.0 kJ/kg off the chart; the equations at 30 deg C saturated give 0.02721 and 99.69. This shifts $\dot m_a$ from 97.5 to 96.9 kg/s and the volume flow from 82.1 to 81.6 m$^3$/s, and leaves the make-up at 1.80 kg/s. *(Cengel p. 747)*
