---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Gas power cycles"
subtopic:
  - "Gas Mixtures"
concepts:
  - Gravimetric and molar analysis of non-reacting gas mixtures
  - Mass fraction, mole fraction, apparent molar mass, and mixture gas constant
  - Dalton's law of additive pressures and partial pressure
  - Amagat's law of additive volumes and partial volume
  - Real-gas mixture P-v-T models (Dalton + Z, Amagat + Z, Kay's rule, van der Waals mixing rules)
  - Gibbs-Dalton law and extensive and intensive mixture properties (U, H, S, cp, cv, k)
  - Adiabatic mixing of ideal-gas tanks and steady-flow streams
  - Entropy change of gas mixtures, entropy of mixing, Gibbs paradox, and minimum work of separation
  - Real-gas mixture enthalpy departures and Dalton bridge to moist air psychrometrics
sources:
  - "Çengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 13 Gas Mixtures, pp. 687-704 (PDF pp. 714-728)"
  - "PIPE Reviewer, Day 3: Power Cycle and Mixture of Gas, pp. 14-16"
  - "Capote & Mandawe, Power Plant Engineering Reviewer, pp. 8, 17"
  - "Prerequisite packs: [[Equations of State; Ideal and Real Gases]] (§5), [[Entropy]] (§4, §8)"
status: unread
board-subject: PIPE
semester: 2nd Year - 2nd Semester
needs:
  - "[[Equations of State; Ideal and Real Gases]]"
  - "[[Entropy]]"
tags:
  - gas-mixtures
  - dalton-law
  - amagat-law
  - kays-rule
  - entropy-of-mixing
  - thermodynamics-2
---

# Non-Reacting Gas Mixtures (Dalton and Amagat Laws)

> [!abstract] Overview
> - **Section 1:** gravimetric vs. molar analysis, mass-to-mole conversions, apparent molar mass $M_m$, and mixture gas constant $R_m$ (building on [[Equations of State; Ideal and Real Gases]] §5).
> - **Section 2:** Dalton's law of additive pressures and Amagat's law of additive volumes for ideal-gas mixtures, partial pressures and volumes, and adiabatic mixing of rigid tanks and steady-flow streams.
> - **Section 3:** real-gas mixture $P$-$v$-$T$ behavior using Amagat + $Z$, iterative Dalton + $Z$, Kay's rule pseudocritical properties, and van der Waals mixing rules.
> - **Section 4:** Gibbs-Dalton law, extensive and intensive mixture properties ($u_m, h_m, c_{p,m}, c_{v,m}, k_m$), and First-Law plus Second-Law analysis of a gas-mixture turbine.
> - **Section 5:** entropy change of ideal-gas mixtures via partial pressures, entropy of mixing, exergy destruction, minimum work of gas separation, and the Gibbs paradox.
> - **Section 6:** high-pressure real-gas mixture cooling via enthalpy departures and the direct Dalton-law bridge to moist-air psychrometrics.
> - **Section 7 and Appendices:** folded self-checks, 3-Minute Board-Exam Solving Guide, formula sheet (Appendix A), board traps (Appendix B), and source index (Appendix C).

**Sources.** Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Ch. 13, pp. 687-704 (`Çengel Ch. 13`); PIPE Reviewer, Day 3: *Power Cycle and Mixture of Gas*, pp. 14-16 (`PIPE Day 3`); Capote & Mandawe, *Power Plant Engineering Reviewer*, pp. 8, 17 (`Capote & Mandawe`).

**How to read this pack.** Sections 1 and 2 establish the composition conversions and ideal-gas $P$-$v$-$T$ laws tested on nearly every board exam. Section 3 covers real-gas mixture models at high pressure. Sections 4 and 5 apply the First and Second Laws to mixture processes and irreversible mixing. Section 6 connects real-gas departures to [[Thermodynamic Property Relations]] and links Dalton's law directly to [[Psychrometrics and Air Conditioning Processes]].

**Assumed background.** Ideal-gas equation of state, compressibility factor $Z$, and introductory mixture definitions from [[Equations of State; Ideal and Real Gases]]; ideal-gas entropy relations, isentropic efficiency, and exergy destruction ($X_{\text{dest}} = T_0 S_{\text{gen}}$) from [[Entropy]].

## 1. Composition of a Non-Reacting Gas Mixture: Gravimetric and Molar Analysis

In a power plant or industrial facility, pure single-component gases are rare. Boiler exhaust ducts carry $\text{N}_2$, $\text{CO}_2$, $\text{H}_2\text{O}$, and $\text{O}_2$; compressed breathing cylinders blend $\text{O}_2$ with $\text{He}$ or $\text{N}_2$; natural gas headers carry $\text{CH}_4$ with heavier hydrocarbons; air-conditioning ducts move dry air mixed with water vapor. Preparing dedicated property tables for every possible blend is impossible because composition varies continuously. Thermodynamics solves this by computing mixture properties from two inputs: the properties of each pure constituent (from standard gas tables) and the proportion of each constituent present *(Çengel Ch. 13, p. 687)*.

A homogeneous, **non-reacting gas mixture** (no chemical reaction occurs during the process) behaves thermodynamically like a single pure substance as long as its composition stays fixed. Liquid or solid mixtures are termed **solutions** and require separate phase-equilibrium treatment *(Çengel Ch. 13, p. 687)*.

> [!info] Gravimetric analysis vs. molar (volumetric) analysis
> **Gravimetric analysis** specifies the composition of a gas mixture by the mass (or mass fraction) of each component. **Molar analysis** specifies composition by the number of moles (or mole fraction) of each component; for an ideal-gas mixture, molar analysis is identical to **volumetric analysis** (% by volume).
>
> Formula: $\text{mf}_i = \dfrac{m_i}{m_m}$, $\quad y_i = \dfrac{N_i}{N_m}$, $\quad \sum_{i=1}^{k} \text{mf}_i = 1$, $\quad \sum_{i=1}^{k} y_i = 1$
>
> Units: dimensionless (often stated as % by weight or % by volume).
>
> *(Çengel Ch. 13, p. 688; PIPE Day 3, p. 15)*

For a mixture of $k$ components, total mass $m_m$ and total mole number $N_m$ sum directly across components *(Çengel Ch. 13, p. 688)*:

$$m_m = \sum_{i=1}^{k} m_i \qquad \text{and} \qquad N_m = \sum_{i=1}^{k} N_i$$

Because $m_i = N_i M_i$, the **apparent (average) molar mass** $M_m$ and **mixture gas constant** $R_m$ follow directly from the definition $M_m = m_m / N_m$ (introduced in [[Equations of State; Ideal and Real Gases]] §5.1) *(Çengel Ch. 13, p. 688; PIPE Day 3, p. 15)*:

$$M_m = \frac{m_m}{N_m} = \sum_{i=1}^{k} y_i M_i = \frac{1}{\sum_{i=1}^{k} (\text{mf}_i / M_i)}$$

$$R_m = \frac{R_u}{M_m} = \sum_{i=1}^{k} \text{mf}_i R_i$$

where $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$ (more precisely $8.31447\ \text{kJ}/(\text{kmol}\cdot\text{K})$), $M_i$ is in $\text{kg/kmol}$, and $R_m$ is in $\text{kJ}/(\text{kg}\cdot\text{K})$. Notice the structural symmetry: $M_m$ is a **mole-weighted arithmetic average** of $M_i$ (or a mass-weighted **harmonic** average), whereas $R_m$ is a **mass-weighted arithmetic average** of $R_i$.

Mass fraction and mole fraction convert through the molar mass ratio *(Çengel Ch. 13, p. 688)*:

$$\text{mf}_i = \frac{m_i}{m_m} = \frac{N_i M_i}{N_m M_m} = y_i \frac{M_i}{M_m}$$

A component lighter than the mixture average ($M_i < M_m$) always has a **larger mole fraction than mass fraction** ($y_i > \text{mf}_i$), because a small mass of light molecules contains a large number of particles. Conversely, a heavy gas ($M_i > M_m$) holds a larger mass fraction than mole fraction.

![[gas-mixtures-01-composition-conversion.webp|480]]
*Left: comparison of gravimetric ($\text{mf}_i$) and molar ($y_i$) percentages for Worked Example 1 ($\text{O}_2$, $\text{N}_2$, $\text{CH}_4$); light $\text{CH}_4$ ($M = 16$) dominates on a mole basis. Right: two-way conversion workflow used on board exams. Data from Çengel Example 13-1.*

> [!tip] Quick fact
> Standard dry air is approximately **$21\%\ \text{O}_2$ and $79\%\ \text{N}_2$ by volume (mole)**, which converts to **$23.2\%\ \text{O}_2$ and $76.8\%\ \text{N}_2$ by mass (gravimetric)**, with $M_{\text{air}} \approx 28.97\ \text{kg/kmol}$ and $R_{\text{air}} = 0.287\ \text{kJ}/(\text{kg}\cdot\text{K})$. *(Çengel Ch. 13, p. 688; Capote & Mandawe, p. 17)*

> [!tip] Quick fact
> On Philippine board problems, "analysis by volume" means **mole fraction** $y_i$ (assuming ideal gases), while "analysis by weight" means **mass fraction** $\text{mf}_i$. To convert volume to mass, multiply each fraction by $M_i$ and normalize; to convert mass to volume, divide each fraction by $M_i$ and normalize. *(PIPE Day 3, p. 15)*

| Common gas | Chemical formula | Molar mass $M_i$ ($\text{kg/kmol}$) | Gas constant $R_i$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) | Room-temp $c_p$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) | Room-temp $c_v$ ($\text{kJ}/(\text{kg}\cdot\text{K})$) |
|---|---|---|---|---|---|
| Hydrogen | $\text{H}_2$ | $2.016$ ($2$) | $4.124$ | $14.307$ | $10.183$ |
| Helium | $\text{He}$ | $4.003$ ($4$) | $2.0769$ | $5.1926$ | $3.1156$ |
| Methane | $\text{CH}_4$ | $16.043$ ($16$) | $0.5182$ | $2.2537$ | $1.7354$ |
| Water vapor | $\text{H}_2\text{O}$ | $18.015$ ($18$) | $0.4615$ | $1.8723$ | $1.4108$ |
| Nitrogen | $\text{N}_2$ | $28.013$ ($28$) | $0.2968$ | $1.039$ | $0.743$ |
| Air (dry) | $\text{N}_2/\text{O}_2$ | $28.97$ ($29$) | $0.2870$ | $1.005$ | $0.718$ |
| Oxygen | $\text{O}_2$ | $31.999$ ($32$) | $0.2598$ | $0.918$ | $0.658$ |
| Carbon dioxide | $\text{CO}_2$ | $44.01$ ($44$) | $0.1889$ | $0.846$ | $0.657$ |

*(Çengel Table A-1 and Table A-2a; integer molar masses in parentheses are standard board-exam values.)*

> [!example] Worked Example 1. Gravimetric-to-molar conversion and mixture gas constant (Çengel Example 13-1 & PIPE Day 3 #1-2)
> (Part A, Çengel Example 13-1) A gas mixture consists of $3\ \text{kg}$ of $\text{O}_2$, $5\ \text{kg}$ of $\text{N}_2$, and $12\ \text{kg}$ of $\text{CH}_4$. Determine (a) the mass fraction of each component, (b) the mole fraction of each component, and (c) the average molar mass and gas constant of the mixture. *(Çengel Ch. 13, pp. 689-690)*
>
> (Part B, PIPE Day 3 #1-2) An ideal-gas mixture consists of $2\ \text{kmol}$ of $\text{N}_2$ and $6\ \text{kmol}$ of $\text{CO}_2$. Determine the mass fraction of $\text{CO}_2$ and the apparent gas constant of the mixture. *(PIPE Day 3, p. 16)*
>
> **Basis.** Integer molar masses $M_{\text{O}_2} = 32$, $M_{\text{N}_2} = 28$, $M_{\text{CH}_4} = 16$, $M_{\text{CO}_2} = 44\ \text{kg/kmol}$; $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$.
>
> **Step 1. Part A(a): Total mass and mass fractions.**
> $$m_m = m_{\text{O}_2} + m_{\text{N}_2} + m_{\text{CH}_4} = 3\ \text{kg} + 5\ \text{kg} + 12\ \text{kg} = 20\ \text{kg}$$
> $$\text{mf}_{\text{O}_2} = \frac{3\ \text{kg}}{20\ \text{kg}} = 0.15, \qquad \text{mf}_{\text{N}_2} = \frac{5\ \text{kg}}{20\ \text{kg}} = 0.25, \qquad \text{mf}_{\text{CH}_4} = \frac{12\ \text{kg}}{20\ \text{kg}} = 0.60$$
>
> **Step 2. Part A(b): Mole numbers and mole fractions.**
> $$N_{\text{O}_2} = \frac{3\ \text{kg}}{32\ \text{kg/kmol}} = 0.09375\ \text{kmol}$$
> $$N_{\text{N}_2} = \frac{5\ \text{kg}}{28\ \text{kg/kmol}} = 0.17857\ \text{kmol}$$
> $$N_{\text{CH}_4} = \frac{12\ \text{kg}}{16\ \text{kg/kmol}} = 0.75000\ \text{kmol}$$
> $$N_m = 0.09375 + 0.17857 + 0.75000 = 1.02232\ \text{kmol}$$
> $$y_{\text{O}_2} = \frac{0.09375}{1.02232} = 0.0917, \qquad y_{\text{N}_2} = \frac{0.17857}{1.02232} = 0.1747, \qquad y_{\text{CH}_4} = \frac{0.75000}{1.02232} = 0.7336$$
>
> **Step 3. Part A(c): Apparent molar mass and gas constant.**
> $$M_m = \frac{m_m}{N_m} = \frac{20\ \text{kg}}{1.02232\ \text{kmol}} = 19.56\ \text{kg/kmol}$$
> $$R_m = \frac{R_u}{M_m} = \frac{8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})}{19.563\ \text{kg/kmol}} = 0.4250\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
>
> **Step 4. Part B: Molar-to-gravimetric conversion for $2\ \text{kmol N}_2 + 6\ \text{kmol CO}_2$.**
> $$m_{\text{N}_2} = (2\ \text{kmol})(28\ \text{kg/kmol}) = 56\ \text{kg}, \qquad m_{\text{CO}_2} = (6\ \text{kmol})(44\ \text{kg/kmol}) = 264\ \text{kg}$$
> $$m_m = 56\ \text{kg} + 264\ \text{kg} = 320\ \text{kg}$$
> $$\text{mf}_{\text{CO}_2} = \frac{264\ \text{kg}}{320\ \text{kg}} = 0.825$$
> $$M_m = \frac{320\ \text{kg}}{2\ \text{kmol} + 6\ \text{kmol}} = 40.0\ \text{kg/kmol}$$
> $$R_m = \frac{8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})}{40.0\ \text{kg/kmol}} = 0.2079 \approx 0.208\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
>
> > [!success] Answer
> > Part A: $\text{mf} = (0.15, 0.25, 0.60)$; $y = (0.0917, 0.1747, 0.7336)$; $M_m = 19.56\ \text{kg/kmol}$, $R_m = 0.425\ \text{kJ}/(\text{kg}\cdot\text{K})$[^ex1-round]. Part B: $\text{mf}_{\text{CO}_2} = 0.825$, $R_m = 0.208\ \text{kJ}/(\text{kg}\cdot\text{K})$.

## 2. $P$-$v$-$T$ Behavior of Ideal-Gas Mixtures: Dalton's Law and Amagat's Law

In an ideal gas, molecules have negligible volume compared to the container and exert zero intermolecular forces on one another. Because each molecule moves independently of its neighbors, it makes no physical difference whether a molecule collides with walls alongside identical molecules or alongside molecules of a different gas. Two classical $P$-$v$-$T$ models follow from this independence *(Çengel Ch. 13, pp. 690-691)*:

> [!info] Dalton's law of additive pressures
> The pressure of a gas mixture equals the sum of the pressures each component gas would exert if it existed alone at the mixture temperature $T_m$ and mixture volume $V_m$.
>
> Formula: $P_m = \sum_{i=1}^{k} P_i(T_m, V_m)$
>
> Units: $\text{kPa}$ (absolute pressure, $\text{kPaa}$ or $\text{psia}$).
>
> *(Çengel Ch. 13, pp. 690-691; Capote & Mandawe, p. 8)*

> [!info] Amagat's law of additive volumes
> The volume of a gas mixture equals the sum of the volumes each component gas would occupy if it existed alone at the mixture temperature $T_m$ and mixture pressure $P_m$.
>
> Formula: $V_m = \sum_{i=1}^{k} V_i(T_m, P_m)$
>
> Units: $\text{m}^3$ ($\text{ft}^3$).
>
> *(Çengel Ch. 13, pp. 690-691; Capote & Mandawe, p. 17)*

In general, $P_i(T_m, V_m)$ is the **component pressure** and $V_i(T_m, P_m)$ is the **component volume**. The ratio $P_i / P_m$ is the **pressure fraction**, and $V_i / V_m$ is the **volume fraction**.

![[gas-mixtures-02-dalton-vs-amagat.webp|480]]
*Left: Dalton's law adds component pressures evaluated at common $T_m$ and $V_m$. Right: Amagat's law adds component volumes evaluated at common $T_m$ and $P_m$. Both hold exactly for ideal-gas mixtures. Based on Çengel Figs. 13-5 and 13-6.*

### 2.1 Ideal-gas mixtures: equality of mole, pressure, and volume fractions

For an ideal-gas mixture, every component obeys $P_i V_m = N_i R_u T_m$ (at $T_m, V_m$) and $P_m V_i = N_i R_u T_m$ (at $T_m, P_m$), while the mixture as a whole obeys $P_m V_m = N_m R_u T_m$. Dividing component relations by the mixture equation gives the central identity of ideal-gas mixtures *(Çengel Ch. 13, p. 691; PIPE Day 3, p. 15)*:

$$\frac{P_i(T_m, V_m)}{P_m} = \frac{V_i(T_m, P_m)}{V_m} = \frac{N_i}{N_m} = y_i$$

Therefore, for ideal-gas mixtures only:

$$P_i = y_i P_m \qquad \text{and} \qquad V_i = y_i V_m$$

The quantity $y_i P_m$ is called the **partial pressure**, and $y_i V_m$ is called the **partial volume**. For ideal gases, partial pressure equals component pressure and partial volume equals component volume; for real gases, they generally differ *(Çengel Ch. 13, p. 691)*.

> [!tip] Quick fact
> For an ideal-gas mixture, **mole fraction = pressure fraction = volume fraction** ($y_i = P_i / P_m = V_i / V_m$). Mass fraction $\text{mf}_i$ is **never** equal to $P_i / P_m$ unless all components have the same molar mass. *(Çengel Ch. 13, p. 691)*

### 2.2 Adiabatic mixing of ideal-gas tanks and steady-flow streams

Board problems frequently connect two insulated rigid tanks containing different ideal gases at initial states $(P_1, V_1, T_1)$ and $(P_2, V_2, T_2)$ through an open valve, or merge two steady gas streams in an insulated mixing chamber.

1. **Insulated rigid tanks (closed system, $Q = 0$, $W = 0$, $V_m = V_1 + V_2$):** The First Law gives $\Delta U = 0$, so $U_{\text{final}} = U_{\text{initial}}$. With constant specific heats $c_{v,i}$:
   $$\sum_{i=1}^{k} m_i c_{v,i} (T_m - T_i) = 0 \implies T_m = \frac{\sum_{i=1}^{k} m_i c_{v,i} T_i}{\sum_{i=1}^{k} m_i c_{v,i}} = \frac{\sum_{i=1}^{k} N_i \bar{c}_{v,i} T_i}{\sum_{i=1}^{k} N_i \bar{c}_{v,i}}$$
   Once $T_m$ is known, the final mixture pressure follows from the ideal-gas law:
   $$P_m = \frac{N_m R_u T_m}{V_1 + V_2} = \frac{\left(\sum m_i R_i\right) T_m}{V_1 + V_2}$$
   and each final partial pressure is $P_{i,\text{final}} = y_i P_m = N_i R_u T_m / (V_1 + V_2)$.

2. **Adiabatic steady-flow mixing chamber ($\dot{Q} = 0$, $\dot{W} = 0$, $\Delta ke \approx \Delta pe \approx 0$):** Energy conservation gives $\sum \dot{m}_i h_i = \dot{m}_m h_m$, so enthalpy replaces internal energy and $c_{p,i}$ replaces $c_{v,i}$:
   $$T_m = \frac{\sum_{i=1}^{k} \dot{m}_i c_{p,i} T_i}{\sum_{i=1}^{k} \dot{m}_i c_{p,i}} = \frac{\sum_{i=1}^{k} \dot{N}_i \bar{c}_{p,i} T_i}{\sum_{i=1}^{k} \dot{N}_i \bar{c}_{p,i}}$$

> [!warning] Rigid tank vs. steady-flow mixer
> Use **$c_{v,i}$** for adiabatic mixing inside a **rigid tank** ($\Delta U = 0$). Use **$c_{p,i}$** for adiabatic mixing in a **steady-flow chamber** ($\Delta H = 0$). Swapping $c_v$ and $c_p$ is a classic board error when the gases have different $k_i$ values.

> [!example] Worked Example 2. Partial pressures and density from gravimetric analysis (PIPE Day 3 #3)
> Determine the partial pressure of $\text{CO}_2$, the partial pressure of $\text{N}_2$, and the mixture density for a gas mixture at $101\ \text{kPaa}$ and $25{}^\circ\text{C}$ having a gravimetric (by weight) analysis of $35\%\ \text{CO}_2$ and $65\%\ \text{N}_2$. *(PIPE Day 3, p. 16)*
>
> **Basis.** $1\ \text{kg}$ of mixture; ideal-gas behavior; $M_{\text{CO}_2} = 44\ \text{kg/kmol}$, $M_{\text{N}_2} = 28\ \text{kg/kmol}$; $T_m = 25 + 273.15 = 298.15\ \text{K}$; $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$.
>
> **Step 1. Convert mass fractions to mole fractions.**
> $$n_{\text{CO}_2} = \frac{0.35\ \text{kg}}{44\ \text{kg/kmol}} = 0.007955\ \text{kmol}$$
> $$n_{\text{N}_2} = \frac{0.65\ \text{kg}}{28\ \text{kg/kmol}} = 0.023214\ \text{kmol}$$
> $$n_m = 0.007955 + 0.023214 = 0.031169\ \text{kmol}$$
> $$y_{\text{CO}_2} = \frac{0.007955}{0.031169} = 0.2552, \qquad y_{\text{N}_2} = \frac{0.023214}{0.031169} = 0.7448$$
>
> **Step 2. Compute partial pressures via Dalton's law.**
> $$P_{\text{CO}_2} = y_{\text{CO}_2} P_m = (0.2552)(101\ \text{kPaa}) = 25.78\ \text{kPaa}$$
> $$P_{\text{N}_2} = y_{\text{N}_2} P_m = (0.7448)(101\ \text{kPaa}) = 75.22\ \text{kPaa}$$
> Check: $25.78 + 75.22 = 101.00\ \text{kPaa}$.
>
> **Step 3. Apparent molar mass, $R_m$, and mixture density.**
> $$M_m = \frac{1\ \text{kg}}{0.031169\ \text{kmol}} = 32.08\ \text{kg/kmol}$$
> $$R_m = \frac{8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})}{32.083\ \text{kg/kmol}} = 0.2591\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$\rho_m = \frac{P_m}{R_m T_m} = \frac{101\ \text{kPa}}{\left(0.2591\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})\right)(298.15\ \text{K})} = 1.307\ \frac{\text{kg}}{\text{m}^3}$$
>
> > [!success] Answer
> > $P_{\text{CO}_2} = 25.78\ \text{kPaa}$ (closest board choice A: $25.75\ \text{kPaa}$[^ex2-board]), $P_{\text{N}_2} = 75.22\ \text{kPaa}$, $\rho_m = 1.307\ \text{kg/m}^3$.

> [!example] Worked Example 3. Adiabatic mixing of two rigid tanks (Board-format problem)
> Insulated rigid Tank A ($V_A = 0.4\ \text{m}^3$) contains $\text{N}_2$ at $300\ \text{kPa}$ and $300\ \text{K}$. Insulated rigid Tank B ($V_B = 0.6\ \text{m}^3$) contains $\text{CO}_2$ at $500\ \text{kPa}$ and $450\ \text{K}$. The valve connecting the two tanks is opened and the gases reach thermal and mechanical equilibrium. Determine (a) the final equilibrium temperature $T_m$, (b) the final mixture pressure $P_m$ and partial pressures, and (c) the total entropy generated $S_{\text{gen}}$.
>
> **Basis.** Ideal gases with constant room-temperature specific heats (Table A-2a): $\text{N}_2$ ($R = 0.2968$, $c_v = 0.743\ \text{kJ}/(\text{kg}\cdot\text{K})$); $\text{CO}_2$ ($R = 0.1889$, $c_v = 0.657\ \text{kJ}/(\text{kg}\cdot\text{K})$); $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$. System = both tanks ($Q = 0$, $W = 0$).
>
> **Step 1. Mass and mole number in each tank.**
> $$m_{\text{N}_2} = \frac{P_A V_A}{R_{\text{N}_2} T_A} = \frac{(300\ \text{kPa})(0.4\ \text{m}^3)}{\left(0.2968\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})\right)(300\ \text{K})} = 1.3477\ \text{kg}$$
> $$m_{\text{CO}_2} = \frac{P_B V_B}{R_{\text{CO}_2} T_B} = \frac{(500\ \text{kPa})(0.6\ \text{m}^3)}{\left(0.1889\ \text{kPa}\cdot\text{m}^3/(\text{kg}\cdot\text{K})\right)(450\ \text{K})} = 3.5292\ \text{kg}$$
> $$N_{\text{N}_2} = \frac{(300)(0.4)}{(8.314)(300)} = 0.04811\ \text{kmol}, \qquad N_{\text{CO}_2} = \frac{(500)(0.6)}{(8.314)(450)} = 0.08019\ \text{kmol}$$
> $$N_m = 0.04811 + 0.08019 = 0.12830\ \text{kmol}$$
>
> **Step 2. (a) Final equilibrium temperature from $\Delta U = 0$.**
> $$T_m = \frac{m_{\text{N}_2} c_{v,\text{N}_2} T_A + m_{\text{CO}_2} c_{v,\text{CO}_2} T_B}{m_{\text{N}_2} c_{v,\text{N}_2} + m_{\text{CO}_2} c_{v,\text{CO}_2}}$$
> $$T_m = \frac{(1.3477)(0.743)(300) + (3.5292)(0.657)(450)}{(1.3477)(0.743) + (3.5292)(0.657)} = \frac{300.40 + 1043.41}{1.0013 + 2.3187} = 404.8\ \text{K}$$
>
> **Step 3. (b) Final mixture pressure and partial pressures.**
> $$V_m = V_A + V_B = 0.4 + 0.6 = 1.00\ \text{m}^3$$
> $$P_m = \frac{N_m R_u T_m}{V_m} = \frac{(0.12830\ \text{kmol})\left(8.314\ \text{kPa}\cdot\text{m}^3/(\text{kmol}\cdot\text{K})\right)(404.76\ \text{K})}{1.00\ \text{m}^3} = 431.7\ \text{kPa}$$
> $$y_{\text{N}_2} = \frac{0.04811}{0.12830} = 0.3750, \qquad y_{\text{CO}_2} = \frac{0.08019}{0.12830} = 0.6250$$
> $$P_{\text{N}_2} = (0.3750)(431.74\ \text{kPa}) = 161.9\ \text{kPa}, \qquad P_{\text{CO}_2} = (0.6250)(431.74\ \text{kPa}) = 269.8\ \text{kPa}$$
>
> **Step 4. (c) Total entropy generated ($S_{\text{gen}} = \Delta S_{\text{N}_2} + \Delta S_{\text{CO}_2}$ since $Q = 0$).**
> $$\Delta S_{\text{N}_2} = m_{\text{N}_2}\left(c_{v,\text{N}_2}\ln\frac{T_m}{T_A} + R_{\text{N}_2}\ln\frac{V_m}{V_A}\right) = 1.3477\left(0.743\ln\frac{404.76}{300} + 0.2968\ln\frac{1.00}{0.40}\right) = 0.6664\ \frac{\text{kJ}}{\text{K}}$$
> $$\Delta S_{\text{CO}_2} = m_{\text{CO}_2}\left(c_{v,\text{CO}_2}\ln\frac{T_m}{T_B} + R_{\text{CO}_2}\ln\frac{V_m}{V_B}\right) = 3.5292\left(0.657\ln\frac{404.76}{450} + 0.1889\ln\frac{1.00}{0.60}\right) = 0.0949\ \frac{\text{kJ}}{\text{K}}$$
> $$S_{\text{gen}} = 0.6664 + 0.0949 = 0.761\ \frac{\text{kJ}}{\text{K}}$$
>
> > [!success] Answer
> > (a) $T_m = 404.8\ \text{K}$; (b) $P_m = 431.7\ \text{kPa}$ ($P_{\text{N}_2} = 161.9\ \text{kPa}$, $P_{\text{CO}_2} = 269.8\ \text{kPa}$); (c) $S_{\text{gen}} = 0.761\ \text{kJ/K}$.

## 3. Real-Gas Mixtures: Compressibility Models, Kay's Rule, and Mixing Rules

At high pressures or temperatures near the critical point, molecules sit close enough that finite molecular volume and intermolecular attraction alter the $P$-$v$-$T$ relation, so $PV = Z N R_u T$ with $Z \neq 1$ (see [[Equations of State; Ideal and Real Gases]] §3). Under these conditions, Dalton's law and Amagat's law are no longer exact, and they give **different** predictions *(Çengel Ch. 13, pp. 691-693)*.

The physical reason for the difference is the state at which each component's compressibility factor $Z_i$ is evaluated:
- **Dalton's law + $Z_i$:** Each component is evaluated alone at $(T_m, V_m)$. Because component $i$ occupies the entire tank volume $V_m$ by itself, its density is artificially low, which **ignores the crowding caused by the other gas species**. Dalton's law therefore works best at **low to moderate pressures**.
- **Amagat's law + $Z_i$:** Each component is evaluated alone at $(T_m, P_m)$. Evaluating $Z_i$ at the full mixture pressure $P_m$ forces each component's molecules into the same tight spacing they experience in the real mixture. Amagat's law is therefore **more accurate at high pressures** *(Çengel Ch. 13, p. 692)*.

In both models, substituting $P_i = Z_i N_i R_u T_m / V_m$ (Dalton) or $V_i = Z_i N_i R_u T_m / P_m$ (Amagat) into the additive law yields the same mixture compressibility formula *(Çengel Ch. 13, p. 692)*:

$$P_m V_m = Z_m N_m R_u T_m \qquad \text{with} \qquad Z_m = \sum_{i=1}^{k} y_i Z_i$$

Three practical engineering methods are used to find $Z_m$ or $P$-$v$-$T$ states of real-gas mixtures:

1. **Amagat's law with generalized compressibility chart (Fig. A-15):** Compute $T_{R,i} = T_m / T_{\text{cr},i}$ and $P_{R,i} = P_m / P_{\text{cr},i}$ for each component, read $Z_i$, and take $Z_m = \sum y_i Z_i$. Non-iterative when $T_m$ and $P_m$ are given.
2. **Dalton's law with generalized compressibility chart:** When $T_m$ and $P_m$ are given and $V_m$ is unknown, $Z_i$ depends on $V_m$ via the pseudo-reduced specific volume $v_{R,i} = \bar{v}_i / (R_u T_{\text{cr},i} / P_{\text{cr},i})$ where $\bar{v}_i = V_m / N_i$. This requires **iteration**: guess $V_m$ (starting from $V_{\text{ideal}}$ or $V_{\text{Amagat}}$), compute $v_{R,i}$, read $Z_i$, update $Z_m = \sum y_i Z_i$ and $V_m = Z_m V_{\text{ideal}}$, and repeat until $V_m$ converges *(Çengel Ch. 13, p. 694)*.
3. **Kay's rule (pseudopure substance):** Treat the entire mixture as one fictitious pure gas with mole-weighted **pseudocritical temperature** $T'_{\text{cr},m}$ and **pseudocritical pressure** $P'_{\text{cr},m}$, then read $Z_m$ once from Fig. A-15 *(Çengel Ch. 13, pp. 692-693)*:
   $$T'_{\text{cr},m} = \sum_{i=1}^{k} y_i T_{\text{cr},i} \qquad \text{and} \qquad P'_{\text{cr},m} = \sum_{i=1}^{k} y_i P_{\text{cr},i}$$
   $$T_{R,m} = \frac{T_m}{T'_{\text{cr},m}}, \qquad P_{R,m} = \frac{P_m}{P'_{\text{cr},m}}$$

> [!tip] Quick fact
> **Kay's rule** predicts real-gas mixture $P$-$v$-$T$ behavior within about **10%** over a wide range of pressures and temperatures while requiring only a single compressibility-chart lookup. *(Çengel Ch. 13, p. 693)*

4. **Equation-of-state mixing rules (van der Waals / Redlich-Kwong):** When using an analytical equation of state such as van der Waals, the mixture constants $a_m$ (attraction) and $b_m$ (excluded volume) are combined from pure-component constants via *(Çengel Ch. 13, p. 693)*:
   $$a_m = \left(\sum_{i=1}^{k} y_i a_i^{1/2}\right)^2 \qquad \text{and} \qquad b_m = \sum_{i=1}^{k} y_i b_i$$
   Notice why $a_m$ uses a quadratic geometric mean (pairwise interactions between unlike molecules scale with $\sqrt{a_i a_j}$), whereas $b_m$ adds linearly (hard-sphere volumes add directly).

![[gas-mixtures-03-real-gas-models.webp|480]]
*Left: predicted volume of $2\ \text{kmol N}_2 + 6\ \text{kmol CO}_2$ at $300\ \text{K}$ and $15\ \text{MPa}$ across four models; ideal-gas assumptions overpredict volume by more than $100\%$. Right: under Amagat's model, $\text{CO}_2$ sits near its critical temperature ($T_R = 0.99$) with $Z = 0.30$ and pulls $Z_m$ down to $0.48$. Data from Çengel Example 13-2.*

> [!example] Worked Example 4. Real-gas mixture volume via all four models (Çengel Example 13-2)
> A rigid tank contains $2\ \text{kmol}$ of $\text{N}_2$ and $6\ \text{kmol}$ of $\text{CO}_2$ at $300\ \text{K}$ and $15\ \text{MPa}$. Estimate the tank volume using (a) the ideal-gas equation, (b) Kay's rule, (c) compressibility factors with Amagat's law, and (d) compressibility factors with Dalton's law. *(Çengel Ch. 13, pp. 693-694)*
>
> **Basis.** Table A-1 critical constants: $\text{N}_2$ ($T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3.39\ \text{MPa}$); $\text{CO}_2$ ($T_{\text{cr}} = 304.2\ \text{K}$, $P_{\text{cr}} = 7.39\ \text{MPa}$). Total moles $N_m = 2 + 6 = 8\ \text{kmol}$; $y_{\text{N}_2} = 0.25$, $y_{\text{CO}_2} = 0.75$.
>
> **Step 1. (a) Ideal-gas equation.**
> $$V_{\text{ideal}} = \frac{N_m R_u T_m}{P_m} = \frac{(8\ \text{kmol})\left(8.314\ \text{kPa}\cdot\text{m}^3/(\text{kmol}\cdot\text{K})\right)(300\ \text{K})}{15{,}000\ \text{kPa}} = 1.330\ \text{m}^3$$
>
> **Step 2. (b) Kay's rule.**
> $$T'_{\text{cr},m} = 0.25(126.2\ \text{K}) + 0.75(304.2\ \text{K}) = 259.7\ \text{K}$$
> $$P'_{\text{cr},m} = 0.25(3.39\ \text{MPa}) + 0.75(7.39\ \text{MPa}) = 6.39\ \text{MPa}$$
> $$T_{R,m} = \frac{300\ \text{K}}{259.7\ \text{K}} = 1.16, \qquad P_{R,m} = \frac{15\ \text{MPa}}{6.39\ \text{MPa}} = 2.35 \implies Z_m = 0.49 \text{ (Fig. A-15b)}$$
> $$V_m = Z_m V_{\text{ideal}} = (0.49)(1.330\ \text{m}^3) = 0.652\ \text{m}^3$$
>
> **Step 3. (c) Amagat's law + $Z_i$ evaluated at $(T_m, P_m)$.**
> For $\text{N}_2$: $T_{R,\text{N}_2} = 300/126.2 = 2.38$, $P_{R,\text{N}_2} = 15/3.39 = 4.42 \implies Z_{\text{N}_2} = 1.02$ (Fig. A-15b).
> For $\text{CO}_2$: $T_{R,\text{CO}_2} = 300/304.2 = 0.99$, $P_{R,\text{CO}_2} = 15/7.39 = 2.03 \implies Z_{\text{CO}_2} = 0.30$ (Fig. A-15b).
> $$Z_m = (0.25)(1.02) + (0.75)(0.30) = 0.480$$
> $$V_m = Z_m V_{\text{ideal}} = (0.480)(1.330\ \text{m}^3) = 0.638\ \text{m}^3$$
>
> **Step 4. (d) Dalton's law + $Z_i$ evaluated at $(T_m, V_m)$ (iterative).**
> At trial $V_m = 0.648\ \text{m}^3$:
> $$\bar{v}_{\text{N}_2} = \frac{0.648\ \text{m}^3}{2\ \text{kmol}} = 0.324\ \frac{\text{m}^3}{\text{kmol}} \implies v_{R,\text{N}_2} = \frac{0.324}{(8.314)(126.2)/3390} = 1.05$$
> $$\bar{v}_{\text{CO}_2} = \frac{0.648\ \text{m}^3}{6\ \text{kmol}} = 0.108\ \frac{\text{m}^3}{\text{kmol}} \implies v_{R,\text{CO}_2} = \frac{0.108}{(8.314)(304.2)/7390} = 0.316$$
> Reading Fig. A-15 at $(T_{R,\text{N}_2} = 2.38, v_{R,\text{N}_2} = 1.05)$ gives $Z_{\text{N}_2} \approx 0.99$, and at $(T_{R,\text{CO}_2} = 0.99, v_{R,\text{CO}_2} = 0.316)$ gives $Z_{\text{CO}_2} \approx 0.32$:
> $$Z_m = (0.25)(0.99) + (0.75)(0.32) = 0.4875$$
> $$V_m = (0.4875)(1.3302\ \text{m}^3) = 0.6485 \approx 0.648\ \text{m}^3 \text{ (converged)}$$
>
> > [!success] Answer
> > (a) $1.330\ \text{m}^3$ (ideal gas, overpredicts by $>100\%$); (b) $0.652\ \text{m}^3$ (Kay's rule); (c) $0.638\ \text{m}^3$ (Amagat + $Z$); (d) $0.648\ \text{m}^3$ (Dalton + $Z$).

## 4. Thermodynamic Properties and First-Law Processes of Ideal-Gas Mixtures

Every extensive property ($U$, $H$, $S$) of a non-reacting gas mixture equals the sum of the extensive properties of its components at the mixture state *(Çengel Ch. 13, pp. 695-696)*:

$$U_m = \sum_{i=1}^{k} m_i u_i = \sum_{i=1}^{k} N_i \bar{u}_i, \qquad H_m = \sum_{i=1}^{k} m_i h_i = \sum_{i=1}^{k} N_i \bar{h}_i, \qquad S_m = \sum_{i=1}^{k} m_i s_i = \sum_{i=1}^{k} N_i \bar{s}_i$$

Dividing by $m_m$ yields **mass-weighted intensive properties** ($\text{kJ/kg}$ or $\text{kJ}/(\text{kg}\cdot\text{K})$); dividing by $N_m$ yields **mole-weighted molar intensive properties** ($\text{kJ/kmol}$ or $\text{kJ}/(\text{kmol}\cdot\text{K})$) *(Çengel Ch. 13, p. 696)*:

$$u_m = \sum_{i=1}^{k} \text{mf}_i u_i, \qquad h_m = \sum_{i=1}^{k} \text{mf}_i h_i, \qquad s_m = \sum_{i=1}^{k} \text{mf}_i s_i$$

$$\bar{u}_m = \sum_{i=1}^{k} y_i \bar{u}_i, \qquad \bar{h}_m = \sum_{i=1}^{k} y_i \bar{h}_i, \qquad \bar{s}_m = \sum_{i=1}^{k} y_i \bar{s}_i$$

Differentiating $u_m$ and $h_m$ with respect to temperature yields the mixture specific heats *(Çengel Ch. 13, p. 696; Capote & Mandawe, p. 17)*:

$$c_{v,m} = \sum_{i=1}^{k} \text{mf}_i c_{v,i}, \qquad c_{p,m} = \sum_{i=1}^{k} \text{mf}_i c_{p,i}$$

$$\bar{c}_{v,m} = \sum_{i=1}^{k} y_i \bar{c}_{v,i}, \qquad \bar{c}_{p,m} = \sum_{i=1}^{k} y_i \bar{c}_{p,i}$$

> [!info] Gibbs-Dalton law
> In a non-reacting ideal-gas mixture, each component behaves as if it existed alone at the mixture temperature $T_m$ and mixture volume $V_m$ (equivalently, at $T_m$ and its partial pressure $P_i = y_i P_m$). Because ideal-gas $u_i$, $h_i$, $c_{v,i}$, and $c_{p,i}$ depend on temperature alone, they are evaluated directly at $T_m$, whereas $s_i$ depends on both $T_m$ and $P_i$.
>
> *(Çengel Ch. 13, p. 696)*

Because $c_{p,i} - c_{v,i} = R_i$ for every ideal gas, taking the mass-weighted sum confirms that the mixture obeys Mayer's relation and has its own specific heat ratio $k_m$:

$$c_{p,m} - c_{v,m} = \sum_{i=1}^{k} \text{mf}_i (c_{p,i} - c_{v,i}) = \sum_{i=1}^{k} \text{mf}_i R_i = R_m$$

$$k_m = \frac{c_{p,m}}{c_{v,m}} = \frac{\bar{c}_{p,m}}{\bar{c}_{v,m}}$$

> [!warning] Never average $k_i$ directly
> The mixture specific heat ratio $k_m$ is **not** $\sum \text{mf}_i k_i$ and **not** $\sum y_i k_i$. Always compute $c_{p,m}$ and $c_{v,m}$ first (or $\bar{c}_{p,m}$ and $\bar{c}_{v,m}$), then divide $k_m = c_{p,m} / c_{v,m}$. In Worked Example 5 below, the true $k_m$ is $1.550$, whereas $\sum \text{mf}_i k_i$ gives $1.413$ (an $8.8\%$ error that corrupts $T_{2s}$ and work output).

Once $c_{p,m}$, $c_{v,m}$, $R_m$, and $k_m$ are determined for a fixed-composition ideal-gas mixture, every closed-system and steady-flow process equation from [[Equations of State; Ideal and Real Gases]] and [[Entropy]] applies without modification: isentropic relations $T_{2s}/T_1 = (P_2/P_1)^{(k_m - 1)/k_m}$, turbine work $w_{\text{out}} = c_{p,m}(T_1 - T_2)$, and isentropic efficiency $\eta_T = (T_1 - T_2)/(T_1 - T_{2s})$.

![[gas-mixtures-04-turbine-expansion-ts.webp|480]]
*$T$-$s$ diagram for the adiabatic turbine expansion of the $\text{O}_2$-$\text{CO}_2$-$\text{He}$ mixture in Worked Example 5. The plot marks isentropic outlet state $2s$ ($265.1\ \text{K}$), actual outlet state $2$ ($298.6\ \text{K}$), and exergy destruction $x_{\text{dest}} = T_0 \Delta s = 78.3\ \text{kJ/kg}$. Data from Çengel Example 13-3.*

> [!example] Worked Example 5. Adiabatic turbine expanding an ideal-gas mixture (Çengel Example 13-3)
> A gas mixture of $\text{O}_2$, $\text{CO}_2$, and $\text{He}$ with mass fractions $0.0625$, $0.625$, and $0.3125$ enters an adiabatic turbine at $1000\ \text{kPa}$ and $600\ \text{K}$ and expands to $100\ \text{kPa}$. The turbine isentropic efficiency is $90\%$, and the surroundings are at $T_0 = 25{}^\circ\text{C}$ ($298\ \text{K}$). Determine (a) the work output per unit mass of mixture, and (b) the exergy destruction and Second-Law efficiency. *(Çengel Ch. 13, pp. 697-698)*
>
> **Basis.** Constant room-temperature specific heats (Table A-2a): $\text{O}_2$ ($c_p = 0.918$, $c_v = 0.658$), $\text{CO}_2$ ($c_p = 0.846$, $c_v = 0.657$), $\text{He}$ ($c_p = 5.1926$, $c_v = 3.1156\ \text{kJ}/(\text{kg}\cdot\text{K})$); steady-flow adiabatic turbine, negligible $\Delta ke$ and $\Delta pe$.
>
> **Step 1. Mixture specific heats, $R_m$, and $k_m$ (mass-weighted).**
> $$c_{p,m} = (0.0625)(0.918) + (0.625)(0.846) + (0.3125)(5.1926) = 2.2088\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$c_{v,m} = (0.0625)(0.658) + (0.625)(0.657) + (0.3125)(3.1156) = 1.4254\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$R_m = c_{p,m} - c_{v,m} = 2.2088 - 1.4254 = 0.7834\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$k_m = \frac{c_{p,m}}{c_{v,m}} = \frac{2.2088}{1.4254} = 1.5496$$
>
> **Step 2. (a) Isentropic outlet temperature $T_{2s}$, actual $T_2$, and turbine work.**
> $$T_{2s} = T_1 \left(\frac{P_2}{P_1}\right)^{(k_m - 1)/k_m} = (600\ \text{K})\left(\frac{100\ \text{kPa}}{1000\ \text{kPa}}\right)^{(1.5496 - 1)/1.5496} = 265.13\ \text{K}$$
> $$T_2 = T_1 - \eta_T(T_1 - T_{2s}) = 600 - (0.90)(600 - 265.13) = 298.62\ \text{K}$$
> $$w_{\text{out}} = c_{p,m}(T_1 - T_2) = \left(2.2088\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right)(600 - 298.62)\ \text{K} = 665.7\ \frac{\text{kJ}}{\text{kg}}$$
>
> **Step 3. (b) Entropy change, exergy destruction, and Second-Law efficiency.**
> Because composition is unchanged between inlet and outlet, $P_{i,2}/P_{i,1} = P_2/P_1$, so mixture entropy change uses total pressures directly:
> $$\Delta s = c_{p,m}\ln\frac{T_2}{T_1} - R_m\ln\frac{P_2}{P_1} = (2.2088)\ln\frac{298.62}{600} - (0.7834)\ln\frac{100}{1000} = 0.2627\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}$$
> $$x_{\text{dest}} = T_0 s_{\text{gen}} = T_0 \Delta s = (298\ \text{K})\left(0.2627\ \frac{\text{kJ}}{\text{kg}\cdot\text{K}}\right) = 78.3\ \frac{\text{kJ}}{\text{kg}}$$
> $$\eta_{II} = \frac{w_{\text{out}}}{w_{\text{out}} + x_{\text{dest}}} = \frac{665.7}{665.7 + 78.3} = 0.895 \text{ or } 89.5\%$$
>
> > [!success] Answer
> > (a) $w_{\text{out}} = 665.7\ \text{kJ/kg}$; (b) $x_{\text{dest}} = 78.3\ \text{kJ/kg}$, $\eta_{II} = 89.5\%$[^ex5-round].

## 5. Entropy Change, Entropy of Mixing, and Second-Law Analysis

In [[Entropy]] §4, the entropy change of a single ideal gas between states 1 and 2 was derived from the second $T\,ds$ relation. By the Gibbs-Dalton law, each component $i$ in an ideal-gas mixture behaves as if it existed alone at the mixture temperature $T_m$ and its **partial pressure** $P_i = y_i P_m$. Substituting $P_i$ into the ideal-gas entropy relation gives *(Çengel Ch. 13, p. 697)*:

$$\Delta s_i = s_{i,2}^\circ - s_{i,1}^\circ - R_i \ln\frac{P_{i,2}}{P_{i,1}} \approx c_{p,i} \ln\frac{T_{m,2}}{T_{m,1}} - R_i \ln\frac{P_{i,2}}{P_{i,1}}$$

$$\Delta \bar{s}_i = \bar{s}_{i,2}^\circ - \bar{s}_{i,1}^\circ - R_u \ln\frac{P_{i,2}}{P_{i,1}} \approx \bar{c}_{p,i} \ln\frac{T_{m,2}}{T_{m,1}} - R_u \ln\frac{P_{i,2}}{P_{i,1}}$$

where $P_{i,1} = y_{i,1} P_{m,1}$ and $P_{i,2} = y_{i,2} P_{m,2}$. Look closely at the pressure ratio $P_{i,2} / P_{i,1}$:
- **Constant composition ($y_{i,2} = y_{i,1}$):** The mole fractions cancel ($P_{i,2}/P_{i,1} = P_{m,2}/P_{m,1}$), which is why Worked Example 5 used total pressures $P_2/P_1$.
- **Changing composition (mixing or separation, $y_{i,2} \neq y_{i,1}$):** Each component's partial pressure changes even if total pressure stays constant. Using total pressure instead of partial pressure drops the mixing irreversibility completely.

### 5.1 Entropy of mixing and minimum work of separation

Consider $k$ distinct ideal gases initially separated by partitions inside an insulated rigid tank, all at the same temperature $T$ and pressure $P$. When the partitions are removed, the gases diffuse into one another until a uniform mixture forms. Because $Q = 0$, $W = 0$, and ideal-gas internal energy depends only on $T$, the final mixture stays at the same $T$ and $P$. However, each component $i$ expands irreversibly from initial pressure $P_{i,1} = P$ to final partial pressure $P_{i,2} = y_i P < P$. Substituting $T_{m,2} = T_{m,1}$ and $P_{i,2}/P_{i,1} = y_i$ into the molar entropy equation gives the **entropy of mixing** *(Çengel Ch. 13, pp. 698-699)*:

$$\Delta S_{\text{mix}} = \sum_{i=1}^{k} N_i \Delta \bar{s}_i = -R_u \sum_{i=1}^{k} N_i \ln y_i > 0$$

Per kmol of mixture:

$$\Delta \bar{s}_{\text{mix}} = -R_u \sum_{i=1}^{k} y_i \ln y_i > 0$$

Because $0 < y_i < 1$, every $\ln y_i$ is negative, so $\Delta S_{\text{mix}}$ is **strictly positive**. For a binary mixture ($y_1 + y_2 = 1$), $\Delta \bar{s}_{\text{mix}}$ reaches its maximum at an equimolar $50/50$ split ($y_1 = y_2 = 0.5$), where $\Delta \bar{s}_{\text{mix}} = R_u \ln 2 \approx 5.763\ \text{kJ}/(\text{kmol}\cdot\text{K})$.

By the Gouy-Stodola theorem from [[Entropy]] §8, this spontaneous mixing destroys exergy equal to $X_{\text{dest}} = T_0 S_{\text{gen}} = T_0 \Delta S_{\text{mix}}$. Reversing the process (separating a gas mixture back into pure components at $T_0$ and $P$, as in an air-separation plant producing pure $\text{O}_2$ and $\text{N}_2$) requires a **minimum reversible work input** equal to the exergy destroyed during mixing:

$$W_{\text{min,sep}} = T_0 \Delta S_{\text{mix}} = -R_u T_0 \sum_{i=1}^{k} N_i \ln y_i = R_u T_0 \sum_{i=1}^{k} N_i \ln\left(\frac{1}{y_i}\right)$$

> [!info] Gibbs paradox
> The entropy-of-mixing formula $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ applies **only when the mixed gases are chemically distinct**. If the two compartments hold the **same gas** (for example, $\text{N}_2$ on both sides of the partition at equal $T$ and $P$), removing the partition causes no physical change in state and produces $\Delta S = 0$. Treating identical molecules as distinguishable produces a false positive entropy jump known as the **Gibbs paradox**.

![[gas-mixtures-05-entropy-of-mixing.webp|480]]
*Left: dimensionless molar entropy of mixing $\Delta\bar{s}_{\text{mix}}/R_u$ for a binary ideal-gas mixture at constant $T$ and $P$. The curve peaks at $y_1 = 0.50$ ($\ln 2 \approx 0.693$), with Worked Example 6 marked at $y_{\text{O}_2} = 0.375$. Right: partitioned tank schematic for Worked Example 6. Data from Çengel Example 13-4.*

> [!tip] Quick fact
> When distinct ideal gases at the same $T$ and $P$ mix adiabatically, $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ depends **only on the mole numbers and mole fractions**, not on the identities of the gases, their specific heats, or the pressure $P$. *(Çengel Ch. 13, p. 699)*

> [!example] Worked Example 6. Entropy of mixing, exergy destruction, and separation work (Çengel Example 13-4)
> An insulated rigid tank is divided into two compartments by a partition. One compartment holds $3\ \text{kmol}$ of $\text{O}_2$ and the other holds $5\ \text{kmol}$ of $\text{CO}_2$, both initially at $25{}^\circ\text{C}$ and $200\ \text{kPa}$. The partition is removed and the gases mix. Determine (a) the entropy change of the mixture, (b) the exergy destroyed if $T_0 = 25{}^\circ\text{C}$ ($298\ \text{K}$), and (c) the minimum reversible work needed to separate the mixture back into pure $\text{O}_2$ and $\text{CO}_2$ at $25{}^\circ\text{C}$ and $200\ \text{kPa}$. *(Çengel Ch. 13, pp. 699-700)*
>
> **Basis.** Ideal-gas behavior; $Q = 0$, $W = 0$, so $T_2 = T_1 = 298\ \text{K}$ and $P_2 = P_1 = 200\ \text{kPa}$; $R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$.
>
> **Step 1. Total moles and mole fractions.**
> $$N_m = N_{\text{O}_2} + N_{\text{CO}_2} = 3\ \text{kmol} + 5\ \text{kmol} = 8\ \text{kmol}$$
> $$y_{\text{O}_2} = \frac{3}{8} = 0.375, \qquad y_{\text{CO}_2} = \frac{5}{8} = 0.625$$
>
> **Step 2. (a) Entropy of mixing.**
> $$\Delta S_m = -R_u \left(N_{\text{O}_2}\ln y_{\text{O}_2} + N_{\text{CO}_2}\ln y_{\text{CO}_2}\right)$$
> $$\Delta S_m = -\left(8.314\ \frac{\text{kJ}}{\text{kmol}\cdot\text{K}}\right)\left[(3\ \text{kmol})\ln(0.375) + (5\ \text{kmol})\ln(0.625)\right] = 44.00\ \frac{\text{kJ}}{\text{K}}$$
>
> **Step 3. (b) Exergy destruction and (c) minimum work of separation.**
> Since the tank is adiabatic, $S_{\text{gen}} = \Delta S_m = 44.00\ \text{kJ/K}$:
> $$X_{\text{dest}} = T_0 S_{\text{gen}} = (298\ \text{K})\left(44.002\ \frac{\text{kJ}}{\text{K}}\right) = 13{,}113\ \text{kJ} = 13.11\ \text{MJ}$$
> $$W_{\text{min,sep}} = X_{\text{dest}} = 13.11\ \text{MJ} \quad \left(\text{or } 1{,}639\ \frac{\text{kJ}}{\text{kmol mixture}}\right)$$
>
> > [!success] Answer
> > (a) $\Delta S_m = 44.0\ \text{kJ/K}$; (b) $X_{\text{dest}} = 13.11\ \text{MJ}$; (c) $W_{\text{min,sep}} = 13.11\ \text{MJ}$.

## 6. Real-Gas Mixture Property Changes and the Bridge to Moist Air

### 6.1 Enthalpy and entropy changes of real-gas mixtures

At high pressures where $Z_m$ departs significantly from $1$, internal energy and enthalpy of a gas mixture depend on **both temperature and pressure**. Using the generalized enthalpy departure chart (Fig. A-29, derived in [[Thermodynamic Property Relations]] §6) together with Kay's rule pseudocritical properties $T'_{\text{cr},m}$ and $P'_{\text{cr},m}$, the molar enthalpy change of a real-gas mixture between states 1 and 2 is *(Çengel Ch. 13, pp. 700-701)*:

$$\bar{h}_{m,2} - \bar{h}_{m,1} = (\bar{h}_{m,2}^* - \bar{h}_{m,1}^*) - R_u T'_{\text{cr},m}(Z_{h,2} - Z_{h,1})$$

where $\bar{h}^*$ is the ideal-gas molar enthalpy and $Z_h = (\bar{h}^* - \bar{h}) / (R_u T'_{\text{cr},m})$ is the dimensionless enthalpy departure factor read at $(T_{R,m}, P_{R,m})$. Equivalently, under Amagat's law, each component's real enthalpy change is evaluated at $(T_m, P_m)$ and summed with mole-fraction weights. Advanced equation-of-state fugacity and activity-coefficient models for non-ideal fluid mixtures are developed further in *Equations of State for Real Fluid Mixtures and Fugacity-Activity Models (optional)*.

### 6.2 The Dalton-law bridge to moist air and combustion gases

The single most frequent industrial application of Dalton's law in Philippine ME board exams is **atmospheric moist air**, modeled as a two-component ideal-gas mixture of dry air ($M_a = 28.97\ \text{kg/kmol}$) and water vapor ($M_v = 18.015\ \text{kg/kmol}$) *(Çengel Ch. 14; [[Psychrometrics and Air Conditioning Processes]])*:

$$P = P_a + P_v$$

Applying the ideal-gas law to both components at common $(T, V)$ directly produces the defining psychrometric relations:
- **Humidity ratio ($\omega$):** ratio of water-vapor mass to dry-air mass:
  $$\omega = \frac{m_v}{m_a} = \frac{P_v V / (R_v T)}{P_a V / (R_a T)} = \frac{M_v}{M_a} \frac{P_v}{P_a} = 0.622 \frac{P_v}{P - P_v}$$
- **Relative humidity ($\phi$):** ratio of actual vapor partial pressure to saturation pressure at the same temperature:
  $$\phi = \frac{P_v}{P_g(T)}$$
- **Dew-point temperature ($T_{\text{dp}}$):** saturation temperature corresponding to the vapor partial pressure, $T_{\text{dp}} = T_{\text{sat}}(P_v)$.

The key physical boundary between this pack and [[Psychrometrics and Air Conditioning Processes]] is **condensation**: dry non-reacting gases stay in the gas phase across normal engineering temperatures, whereas water vapor condenses whenever $T$ falls below $T_{\text{dp}}$ and alters the mixture composition. Likewise, boiler and engine exhaust gases apply Section 1-4 composition and partial-pressure rules directly to flue gas analysis in [[Combustion and Flue Gas Analysis]].

![[gas-mixtures-06-moist-air-bridge.webp|480]]
*Left: heat rejected when cooling high-pressure air ($10\ \text{MPa}$) from $220\ \text{K}$ to $160\ \text{K}$, where enthalpy departure doubles the cooling load over the ideal-gas prediction (Worked Example 7). Right: how Dalton's law ($P = P_a + P_v$) directly generates humidity ratio $\omega$, relative humidity $\phi$, and dew point $T_{\text{dp}}$ for moist air.*

> [!example] Worked Example 7. High-pressure air cooling via Kay's rule and a moist-air Dalton check (Çengel Example 13-5)
> (Part A, Çengel Example 13-5) Air ($79\%\ \text{N}_2$, $21\%\ \text{O}_2$ on a mole basis) is cooled steadily at $10\ \text{MPa}$ from $220\ \text{K}$ to $160\ \text{K}$. Determine the heat rejected per kmol of air using (a) the ideal-gas approximation and (b) Kay's rule with generalized enthalpy departure factors ($Z_{h,1} = 1.0$, $Z_{h,2} = 2.6$ from Fig. A-29). *(Çengel Ch. 13, pp. 701-702)*
>
> (Part B, Moist-air bridge) Moist air at $101.325\ \text{kPa}$ and $30{}^\circ\text{C}$ ($P_g = 4.2469\ \text{kPa}$) has a relative humidity of $60\%$. Use Dalton's law to find $P_v$, $P_a$, vapor mole fraction $y_v$, and humidity ratio $\omega$.
>
> **Basis.** Table A-1: $\text{N}_2$ ($T_{\text{cr}} = 126.2\ \text{K}$, $P_{\text{cr}} = 3.39\ \text{MPa}$); $\text{O}_2$ ($T_{\text{cr}} = 154.8\ \text{K}$, $P_{\text{cr}} = 5.08\ \text{MPa}$); $\bar{c}_{p,\text{air}} \approx 29.1\ \text{kJ}/(\text{kmol}\cdot\text{K})$ between $160\ \text{K}$ and $220\ \text{K}$.
>
> **Step 1. Part A(a): Ideal-gas heat rejection.**
> $$q_{\text{out,ideal}} = \bar{h}_1^* - \bar{h}_2^* \approx \bar{c}_p (T_1 - T_2) = \left(29.1\ \frac{\text{kJ}}{\text{kmol}\cdot\text{K}}\right)(220 - 160)\ \text{K} = 1{,}746\ \frac{\text{kJ}}{\text{kmol}}$$
>
> **Step 2. Part A(b): Real-gas heat rejection via Kay's rule.**
> $$T'_{\text{cr},m} = 0.79(126.2\ \text{K}) + 0.21(154.8\ \text{K}) = 132.21\ \text{K}$$
> $$P'_{\text{cr},m} = 0.79(3.39\ \text{MPa}) + 0.21(5.08\ \text{MPa}) = 3.745\ \text{MPa}$$
> $$T_{R,1} = \frac{220}{132.21} = 1.66, \qquad T_{R,2} = \frac{160}{132.21} = 1.21, \qquad P_R = \frac{10}{3.745} = 2.67$$
> From Fig. A-29, $Z_{h,1} = 1.0$ and $Z_{h,2} = 2.6$:
> $$q_{\text{out,real}} = (\bar{h}_1^* - \bar{h}_2^*) + R_u T'_{\text{cr},m}(Z_{h,2} - Z_{h,1})$$
> $$q_{\text{out,real}} = 1{,}746 + (8.314)(132.21)(2.6 - 1.0) = 1{,}746 + 1{,}759 = 3{,}505\ \frac{\text{kJ}}{\text{kmol}}$$
>
> **Step 3. Part B: Moist-air partial pressures and humidity ratio.**
> $$P_v = \phi P_g = (0.60)(4.2469\ \text{kPa}) = 2.548\ \text{kPa}$$
> $$P_a = P - P_v = 101.325 - 2.548 = 98.78\ \text{kPa}$$
> $$y_v = \frac{P_v}{P} = \frac{2.548}{101.325} = 0.0251 \text{ (2.51\% by mole)}$$
> $$\omega = 0.622 \frac{P_v}{P - P_v} = 0.622 \left(\frac{2.548}{98.78}\right) = 0.01604\ \frac{\text{kg}_v}{\text{kg}_a}$$
>
> > [!success] Answer
> > Part A: $1{,}746\ \text{kJ/kmol}$ (ideal gas) vs. $3{,}505\ \text{kJ/kmol}$ (real gas via Kay's rule, nearly double due to high-pressure enthalpy departure). Part B: $P_v = 2.548\ \text{kPa}$, $P_a = 98.78\ \text{kPa}$, $y_v = 2.51\%$, $\omega = 0.0160\ \text{kg}_v/\text{kg}_a$.

## 7. Self-checks

> [!question]- 1. A gas mixture contains equal masses ($5\ \text{kg}$ each) of $\text{H}_2$ ($M = 2$) and $\text{O}_2$ ($M = 32$) at $170\ \text{kPa}$. Which gas exerts the higher partial pressure, and what is it?
> > [!success]- Answer
> > Hydrogen exerts the much higher partial pressure. Moles are $N_{\text{H}_2} = 5/2 = 2.5\ \text{kmol}$ and $N_{\text{O}_2} = 5/32 = 0.15625\ \text{kmol}$, so $y_{\text{H}_2} = 2.5 / 2.65625 = 0.9412$. Thus $P_{\text{H}_2} = 0.9412(170) = 160.0\ \text{kPa}$ and $P_{\text{O}_2} = 10.0\ \text{kPa}$.

> [!question]- 2. Why is Amagat's law generally more accurate than Dalton's law for real-gas mixtures at high pressure?
> > [!success]- Answer
> > Under Amagat's law, each component's compressibility factor $Z_i$ is evaluated at the full mixture pressure $P_m$, which reflects the tight molecular spacing caused by all molecules in the container. Under Dalton's law, $Z_i$ is evaluated at the full mixture volume $V_m$ alone (artificially low density), which neglects intermolecular crowding from the other species.

> [!question]- 3. A student averages the specific heat ratios of $\text{He}$ ($k = 1.667$) and $\text{CO}_2$ ($k = 1.289$) by mass fraction to get $k_m$ for a turbine calculation. Why is this wrong?
> > [!success]- Answer
> > $k_m = c_{p,m}/c_{v,m} = (\sum \text{mf}_i c_{p,i}) / (\sum \text{mf}_i c_{v,i})$. The ratio of weighted sums does not equal the weighted sum of ratios. You must compute $c_{p,m}$ and $c_{v,m}$ (or $\bar{c}_{p,m}$ and $\bar{c}_{v,m}$) first, then divide.

> [!question]- 4. Two insulated compartments hold $4\ \text{kmol}$ of $\text{N}_2$ and $4\ \text{kmol}$ of $\text{N}_2$ at the same $300\ \text{K}$ and $100\ \text{kPa}$. What is $\Delta S$ when the partition is removed?
> > [!success]- Answer
> > $\Delta S = 0$. Both sides hold the same gas at the same temperature and pressure, so removing the partition causes no physical change in state. Applying $-R_u \sum N_i \ln y_i$ here is the Gibbs paradox error.

> [!question]- 5. Two ideal gases at different temperatures mix adiabatically inside a rigid tank vs. inside a steady-flow mixing chamber. Which specific heat ($c_v$ or $c_p$) weights the final temperature $T_m$ in each case?
> > [!success]- Answer
> > Rigid tank ($Q = W = 0$): $\Delta U = 0$, so $T_m$ is weighted by $m_i c_{v,i}$. Steady-flow mixing chamber ($\dot{Q} = \dot{W} = 0$): $\Delta H = 0$, so $T_m$ is weighted by $\dot{m}_i c_{p,i}$.

> [!question]- 6. If a fixed-composition ideal-gas mixture is compressed isothermally from $100\ \text{kPa}$ to $500\ \text{kPa}$, do you need each component's partial pressure to compute $\Delta s_m$?
> > [!success]- Answer
> > No. Because composition is constant ($y_{i,2} = y_{i,1}$), the partial-pressure ratio $P_{i,2}/P_{i,1} = (y_i P_{m,2})/(y_i P_{m,1}) = P_{m,2}/P_{m,1} = 5$, so $\Delta s_m = -R_m \ln(P_{m,2}/P_{m,1})$ works directly.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Gravimetric-to-Molar Conversion and Partial Pressure
- **Spot it:** Given "% by weight" (or masses in $\text{kg}$) and total pressure $P_m$; asked for partial pressure $P_i$, volume %, $M_m$, or $R_m$.
- **3-Minute Steps:**
  1. Assume $100\ \text{kg}$ (or $1\ \text{kg}$) of mixture so $m_i = \text{mf}_i$.
  2. Divide each mass by its molar mass: $N_i = m_i / M_i$, then sum $N_m = \sum N_i$.
  3. Compute $y_i = N_i / N_m$, $M_m = m_m / N_m$, $R_m = 8.314 / M_m$, and $P_i = y_i P_m$.
- **Traps & conventions:** Never multiply $\text{mf}_i$ directly by $P_m$. Always check whether $P_m$ is gauge or absolute ($\text{kPaa} = \text{kPag} + 101.325$).
- **Sanity check:** Lighter gas ($M_i < M_m$) must have $y_i > \text{mf}_i$; sum of all $P_i$ must equal $P_m$.

### Pattern 2: Molar/Volumetric Analysis to Mass Fraction, $M_m$, and $R_m$
- **Spot it:** Given "% by volume", "% by mole", or $\text{kmol}$ counts; asked for mass fraction $\text{mf}_i$, $M_m$, $R_m$, or density $\rho_m$.
- **3-Minute Steps:**
  1. Assume $100\ \text{kmol}$ (or use given $N_i$); compute $m_i = N_i M_i$ and $m_m = \sum m_i$.
  2. Get $\text{mf}_i = m_i / m_m$, $M_m = m_m / N_m = \sum y_i M_i$, and $R_m = 8.314 / M_m$.
  3. If density is asked: $\rho_m = P_m / (R_m T_m)$ with $P_m$ in $\text{kPaa}$ and $T_m$ in $\text{K}$.
- **Traps & conventions:** Use absolute temperature ($T = t + 273.15\ \text{K}$, or $t + 273$ if matching older board keys).
- **Sanity check:** $M_m$ must lie strictly between the smallest $M_i$ and largest $M_i$ in the mixture.

### Pattern 3: Mixture Specific Heats ($c_{p,m}, c_{v,m}, k_m$) and Turbine/Compressor Process
- **Spot it:** Given composition (mass or mole basis) entering a turbine, compressor, or rigid tank process; asked for $c_{p,m}$, $k_m$, $T_2$, $w$, or $q$.
- **3-Minute Steps:**
  1. Convert to mass fractions $\text{mf}_i$ if given molar data (since Table A-2a $c_p, c_v$ are per $\text{kg}$).
  2. Compute $c_{p,m} = \sum \text{mf}_i c_{p,i}$ and $c_{v,m} = \sum \text{mf}_i c_{v,i}$.
  3. Compute $R_m = c_{p,m} - c_{v,m}$ and $k_m = c_{p,m} / c_{v,m}$, then run standard ideal-gas process equations.
- **Traps & conventions:** Never average $k_i$ directly. Verify $c_{p,m} - c_{v,m}$ matches $8.314 / M_m$.
- **Sanity check:** $k_m$ must fall between the lowest and highest component $k_i$ (typically $1.28$ to $1.67$).

### Pattern 4: Adiabatic Mixing of Two Ideal-Gas Tanks or Streams
- **Spot it:** Two vessels (or streams) with different gases, $P$, $T$, and $V$ (or $\dot{m}$) are mixed adiabatically.
- **3-Minute Steps:**
  1. Find each mass $m_i = P_i V_i / (R_i T_i)$ (or mole $N_i = P_i V_i / (R_u T_i)$).
  2. Compute $T_m = \sum (m_i c_{v,i} T_i) / \sum (m_i c_{v,i})$ for rigid tanks, or use $c_{p,i}$ for steady-flow mixers.
  3. Compute $P_m = (N_m R_u T_m) / (V_1 + V_2)$ and $P_{i,\text{final}} = y_i P_m$.
- **Traps & conventions:** Mixing rigid tanks uses $c_v$, not $c_p$. Keep all $T_i$ in Kelvin for $P_m$ (ratio in $T_m$ works in either ${}^\circ\text{C}$ or $\text{K}$).
- **Sanity check:** $T_m$ must lie between $T_1$ and $T_2$, pulled closer to the gas with larger thermal capacity $m_i c_{v,i}$.

### Pattern 5: Entropy of Mixing and Exergy Destruction
- **Spot it:** Partition removed between distinct ideal gases at equal $(T, P)$; asked for $\Delta S_{\text{mix}}$, $S_{\text{gen}}$, $X_{\text{dest}}$, or minimum separation work.
- **3-Minute Steps:**
  1. Compute $N_m = \sum N_i$ and mole fractions $y_i = N_i / N_m$.
  2. Evaluate $\Delta S_{\text{mix}} = -8.314 \sum N_i \ln y_i$ ($\text{kJ/K}$).
  3. Multiply by $T_0$ ($\text{K}$): $X_{\text{dest}} = W_{\text{min,sep}} = T_0 \Delta S_{\text{mix}}$.
- **Traps & conventions:** Confirm the gases are chemically distinct (if identical, $\Delta S = 0$). Use natural log $\ln$, never $\log_{10}$.
- **Sanity check:** $\Delta S_{\text{mix}}$ must be strictly positive; per kmol of binary mixture, it cannot exceed $R_u \ln 2 = 5.763\ \text{kJ}/(\text{kmol}\cdot\text{K})$.

## Appendix A. Formula sheet

### Composition and apparent gas constants
| Quantity | Formula | Units |
|---|---|---|
| Total mass and moles | $m_m = \sum_{i=1}^k m_i$, $\quad N_m = \sum_{i=1}^k N_i$ | $\text{kg}$, $\text{kmol}$ |
| Mass and mole fractions | $\text{mf}_i = m_i / m_m$, $\quad y_i = N_i / N_m$ | dimensionless |
| Mass-mole conversion | $\text{mf}_i = y_i (M_i / M_m)$ | dimensionless |
| Apparent molar mass | $M_m = m_m / N_m = \sum y_i M_i = \left[\sum (\text{mf}_i / M_i)\right]^{-1}$ | $\text{kg/kmol}$ |
| Mixture gas constant | $R_m = R_u / M_m = \sum \text{mf}_i R_i$ ($R_u = 8.314\ \text{kJ}/(\text{kmol}\cdot\text{K})$) | $\text{kJ}/(\text{kg}\cdot\text{K})$ |

### $P$-$v$-$T$ behavior (ideal and real gas mixtures)
| Quantity | Formula | Units |
|---|---|---|
| Dalton's law (general) | $P_m = \sum_{i=1}^k P_i(T_m, V_m)$ | $\text{kPa}$ |
| Amagat's law (general) | $V_m = \sum_{i=1}^k V_i(T_m, P_m)$ | $\text{m}^3$ |
| Ideal-gas identity | $P_i / P_m = V_i / V_m = N_i / N_m = y_i$ | dimensionless |
| Real-gas compressibility | $P_m V_m = Z_m N_m R_u T_m$, $\quad Z_m = \sum y_i Z_i$ | dimensionless ($Z_m$) |
| Kay's rule pseudocritical | $T'_{\text{cr},m} = \sum y_i T_{\text{cr},i}$, $\quad P'_{\text{cr},m} = \sum y_i P_{\text{cr},i}$ | $\text{K}$, $\text{MPa}$ |
| Van der Waals mixing rules | $a_m = \left(\sum y_i a_i^{1/2}\right)^2$, $\quad b_m = \sum y_i b_i$ | $\text{kPa}\cdot\text{m}^6/\text{kmol}^2$, $\text{m}^3/\text{kmol}$ |

### Mixture properties, mixing temperature, and entropy
| Quantity | Formula | Units |
|---|---|---|
| Mass-basis properties | $u_m = \sum \text{mf}_i u_i$, $\quad h_m = \sum \text{mf}_i h_i$, $\quad c_{p,m} = \sum \text{mf}_i c_{p,i}$, $\quad c_{v,m} = \sum \text{mf}_i c_{v,i}$ | $\text{kJ/kg}$, $\text{kJ}/(\text{kg}\cdot\text{K})$ |
| Molar-basis properties | $\bar{u}_m = \sum y_i \bar{u}_i$, $\quad \bar{h}_m = \sum y_i \bar{h}_i$, $\quad \bar{c}_{p,m} = \sum y_i \bar{c}_{p,i}$, $\quad \bar{c}_{v,m} = \sum y_i \bar{c}_{v,i}$ | $\text{kJ/kmol}$, $\text{kJ}/(\text{kmol}\cdot\text{K})$ |
| Mixture $k_m$ and Mayer | $k_m = c_{p,m} / c_{v,m} = \bar{c}_{p,m} / \bar{c}_{v,m}$, $\quad R_m = c_{p,m} - c_{v,m}$ | dimensionless, $\text{kJ}/(\text{kg}\cdot\text{K})$ |
| Adiabatic mixing $T_m$ | Rigid tank: $\dfrac{\sum m_i c_{v,i} T_i}{\sum m_i c_{v,i}}$; Steady flow: $\dfrac{\sum \dot{m}_i c_{p,i} T_i}{\sum \dot{m}_i c_{p,i}}$ | $\text{K}$ |
| Component entropy change | $\Delta s_i \approx c_{p,i}\ln(T_2/T_1) - R_i\ln(P_{i,2}/P_{i,1})$ | $\text{kJ}/(\text{kg}\cdot\text{K})$ |
| Entropy of mixing (same $T, P$) | $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ | $\text{kJ/K}$ |
| Exergy destroyed / min sep. work | $X_{\text{dest}} = W_{\text{min,sep}} = T_0 \Delta S_{\text{mix}}$ | $\text{kJ}$ |
| Moist-air Dalton bridge | $P = P_a + P_v$, $\quad \omega = 0.622\,P_v / (P - P_v)$, $\quad \phi = P_v / P_g$ | $\text{kPa}$, $\text{kg}_v/\text{kg}_a$, dimensionless |

## Appendix B. Board traps

1. **Multiplying mass fraction by total pressure ($P_i = \text{mf}_i P_m$).** Partial pressure always uses **mole fraction** ($P_i = y_i P_m$). Always convert gravimetric % to molar % first.
2. **Averaging $k_i$ directly ($k_m = \sum \text{mf}_i k_i$ or $\sum y_i k_i$).** Wrong. Always compute $c_{p,m}$ and $c_{v,m}$ first, then take $k_m = c_{p,m} / c_{v,m}$.
3. **Mixing mass fractions with molar properties (or vice versa).** Mass-basis $c_{p,i}, u_i, h_i, R_i$ (per $\text{kg}$) require **mass fractions** $\text{mf}_i$; molar $\bar{c}_{p,i}, \bar{u}_i, \bar{h}_i, M_i$ (per $\text{kmol}$) require **mole fractions** $y_i$.
4. **Using arithmetic average of $M_i$ with mass fractions.** $M_m = \sum y_i M_i$ uses mole fractions; with mass fractions you must use the harmonic form $M_m = 1 / \sum (\text{mf}_i / M_i)$.
5. **Using total pressure $P_m$ instead of partial pressure $P_i$ in entropy of mixing.** During mixing at constant total $P$, $P_{m,2}/P_{m,1} = 1$, which falsely yields $\Delta S = 0$. Each component expands from $P$ to $P_i = y_i P$.
6. **Applying $\Delta S_{\text{mix}} = -R_u \sum N_i \ln y_i$ to identical gases (Gibbs paradox).** Mixing two samples of the same gas at equal $T$ and $P$ gives $\Delta S = 0$.
7. **Using $\log_{10}$ instead of natural log $\ln$ in entropy formulas.** Always use $\ln$.
8. **Swapping $c_v$ and $c_p$ in adiabatic mixing problems.** Rigid insulated tanks conserve $U$ (use $c_v$); steady-flow adiabatic chambers conserve $H$ (use $c_p$).
9. **Using gauge pressure or Celsius in $PV = mRT$ or $T_R = T/T_{\text{cr}}$.** Always convert to absolute pressure ($\text{kPaa}$, $\text{psia}$) and absolute temperature ($\text{K}$, ${}^\circ\text{R}$).
10. **Applying Dalton's law without $Z$ at high pressure.** At $15\ \text{MPa}$ (Example 4), ideal-gas Dalton overpredicts tank volume by over $100\%$; use Amagat + $Z$ or Kay's rule when $P_R$ is high and $T_R$ is near $1$.
11. **Confusing component pressure with partial pressure for real gases.** They are equal only for ideal-gas mixtures; for real gases, $P_i(T_m, V_m) \neq y_i P_m$.
12. **Integer vs. exact molar masses and $T_0 = 273$ vs. $273.15$.** Philippine board keys typically use integer molar masses ($\text{O}_2 = 32$, $\text{N}_2 = 28$, $\text{CO}_2 = 44$, $\text{CH}_4 = 16$) and $R_u = 8.314$; small $0.1\%$ rounding differences against Çengel or NIST values are normal.

## Appendix C. Source index

### Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Ch. 13
| Pages (book / PDF) | Topic | Section in pack |
|---|---|---|
| p. 687 (PDF p. 714) | Chapter 13 introduction, non-reacting mixtures vs. solutions | Section 1 |
| pp. 688-690 (PDF pp. 715-717) | §13-1 Composition: $\text{mf}_i, y_i, M_m, R_m$, Example 13-1 | Section 1, Worked Example 1 |
| pp. 690-694 (PDF pp. 717-722) | §13-2 Dalton's law, Amagat's law, real-gas $Z_m$, Kay's rule, mixing rules, Example 13-2 | Sections 2 and 3, Worked Example 4 |
| pp. 695-700 (PDF pp. 722-727) | §13-3 Gibbs-Dalton law, extensive/intensive properties, Examples 13-3 and 13-4 | Sections 4 and 5, Worked Examples 5 and 6 |
| pp. 700-702 (PDF p. 728) | Real-gas mixture enthalpy departure, Example 13-5 | Section 6, Worked Example 7 |

### PIPE Reviewer, Day 3: *Power Cycle and Mixture of Gas*
| Pages | Topic | Section in pack |
|---|---|---|
| pp. 1-13 | Power cycles (Carnot, Otto, Diesel, Brayton, Dual) | Covered in [[Gas Power Cycles]] |
| pp. 14-15 | Gas mixture partial pressure, % volume, % mass, conversions, $M_m, R_m$ | Sections 1 and 2 |
| p. 16 | Board problems #1, #2 ($\text{N}_2/\text{CO}_2$ molar), #3 ($\text{CO}_2/\text{N}_2$ gravimetric) | Worked Examples 1 (Part B) and 2 |

### Capote & Mandawe, *Power Plant Engineering Reviewer* & Prerequisite Packs
| Source | Coverage | Section in pack |
|---|---|---|
| Capote & Mandawe, pp. 8, 17 | Dalton's law, Amagat's law, gravimetric/molar air conventions, mixture specific heats | Sections 1, 2, 4, Appendix B |
| [[Equations of State; Ideal and Real Gases]] (§5) | Introductory ideal/real gas EOS and §5 mixture overview | Direct prerequisite; extended in Sections 1-3 |
| [[Entropy]] (§4, §6, §8) | Ideal-gas entropy relations, isentropic efficiency, Gouy-Stodola exergy destruction | Direct prerequisite; applied in Sections 4 and 5 |

### Figure manifest
| Figure file | Placement | Content and basis |
|---|---|---|
| `gas-mixtures-01-composition-conversion.webp` | Section 1 | Mass vs. mole fractions for Example 1 ($\text{O}_2$-$\text{N}_2$-$\text{CH}_4$) and conversion workflow |
| `gas-mixtures-02-dalton-vs-amagat.webp` | Section 2 | Side-by-side Dalton additive pressures vs. Amagat additive volumes schematic (Çengel Figs. 13-5, 13-6) |
| `gas-mixtures-03-real-gas-models.webp` | Section 3 | Tank volume comparison across Ideal, Kay, Dalton+$Z$, Amagat+$Z$ and component $Z_i$ breakdown (Example 4) |
| `gas-mixtures-04-turbine-expansion-ts.webp` | Section 4 | $T$-$s$ diagram of adiabatic $\text{O}_2$-$\text{CO}_2$-$\text{He}$ turbine expansion and exergy destruction (Example 5) |
| `gas-mixtures-05-entropy-of-mixing.webp` | Section 5 | Binary $\Delta\bar{s}_{\text{mix}}/R_u$ curve and partitioned-tank schematic (Example 6) |
| `gas-mixtures-06-moist-air-bridge.webp` | Section 6 | High-pressure air cooling enthalpy departure (Example 7) and Dalton bridge to moist air |

[^ex1-round]: Çengel Example 13-1 rounds intermediate component mole numbers to 3 decimal places ($0.094$, $0.179$, $0.750\ \text{kmol}$, sum $1.023\ \text{kmol}$) and reports $M_m = 19.6\ \text{kg/kmol}$ and $R_m = 0.424\ \text{kJ}/(\text{kg}\cdot\text{K})$. Full-precision division gives $19.56\ \text{kg/kmol}$ and $0.425\ \text{kJ}/(\text{kg}\cdot\text{K})$. *(Çengel Ch. 13, pp. 689-690)*
[^ex2-board]: PIPE Day 3 problem #3 lists option A as $25.75\ \text{kPaa}$ (from rounding $y_{\text{CO}_2}$ to $0.255$); full precision gives $y_{\text{CO}_2} = 0.25521$ and $P_{\text{CO}_2} = 25.78\ \text{kPaa}$. *(PIPE Day 3, p. 16)*
[^ex5-round]: Çengel Example 13-3 rounds intermediate values to $c_p = 2.209$, $R = 0.7836$, $k = 1.550$, $T_{2s} = 265.0\ \text{K}$, and $T_2 = 298.5\ \text{K}$ and reports $w_{\text{out}} = 666.0\ \text{kJ/kg}$, $\Delta s = 0.2658\ \text{kJ}/(\text{kg}\cdot\text{K})$, $x_{\text{dest}} = 79.2\ \text{kJ/kg}$, and $\eta_{II} = 89.4\%$. Keeping full precision yields $665.7\ \text{kJ/kg}$, $78.3\ \text{kJ/kg}$, and $89.5\%$. *(Çengel Ch. 13, pp. 697-698)*
