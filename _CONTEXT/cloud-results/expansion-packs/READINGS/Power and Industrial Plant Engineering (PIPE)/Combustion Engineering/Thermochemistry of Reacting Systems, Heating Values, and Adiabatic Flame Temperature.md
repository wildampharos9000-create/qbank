---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
subtopic:
  - "Combustion chemistry & air requirements"
  - "Heating value"
  - "Excess air & losses"
concepts:
  - Standard reference state (25 C, 1 atm) and common enthalpy datum
  - Enthalpy of formation and enthalpy of reaction
  - Enthalpy of combustion, higher heating value (HHV), and lower heating value (LHV)
  - Constant-pressure vs. constant-volume heating values and calorimetry
  - First-law energy balance for steady-flow reacting systems
  - First-law energy balance for closed (constant-volume) reacting systems
  - Adiabatic flame temperature and iterative ideal-gas table solution
  - Effect of excess air, incomplete combustion, preheating, and dissociation on flame temperature
  - Third Law absolute entropy and partial-pressure correction for gas mixtures
  - Entropy generation, exergy destruction, and reversible work in combustion
sources:
  - "Çengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 15 (§§15-3 to 15-7, pp. 770-792) and Tables A-18 to A-23, A-26, A-27"
  - "PIPE Reviewer, Day 5 Lesson: Fuels and Combustion (pp. 70-88)"
  - "Capote & Mandawe, Power Plant Engineering Reviewer, Ch. 3 Fuels and Combustion (pp. 255-262, via prerequisite packs)"
status: unread
board-subject: PIPE
tags:
  - Combustion-and-flue-gas-analysis
  - Thermochemistry
  - Heating-value
  - Adiabatic-flame-temperature
  - Reacting-systems
needs:
  - "[[Fuels and Their Properties]]"
  - "[[Energy, Thermochemistry, and Chemical Thermodynamics]]"
  - "[[First Law for Open Systems (Control Volumes)]]"
---

# Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature

> [!abstract] Overview
> - **Section 1** establishes the common enthalpy datum at $25\ ^\circ\text{C}$ and $1\ \text{atm}$, defines enthalpy of formation ($\bar{h}_f^\circ$), and shows how total molar enthalpy separates chemical and sensible energy.
> - **Section 2** connects enthalpy of combustion ($\bar{h}_C$) directly to higher and lower heating values (HHV and LHV), compares constant-pressure and constant-volume calorimetry, and reconciles exact thermochemistry with Philippine board empirical formulas.
> - **Section 3** extends the steady-flow energy equation from [[First Law for Open Systems (Control Volumes)]] to reacting burners and furnaces, including incomplete combustion to $\text{CO}$.
> - **Section 4** formulates the closed-system reacting energy balance for rigid bombs and engine cylinders using $\bar{u} = \bar{h} - R_u T$.
> - **Section 5** derives the adiabatic flame temperature ($T_{\text{ad}}$), demonstrates the iterative table method on liquid octane across rich, stoichiometric, lean, and preheated cases, and explains metallurgical limits and dissociation.
> - **Section 6** applies the Third Law and Second Law to reacting systems to quantify entropy generation ($S_{\text{gen}}$), exergy destruction ($X_{\text{destroyed}}$), and maximum reversible work ($W_{\text{rev}}$).
> - **Worked examples** cover Çengel & Boles Examples 15-5, 15-6, 15-7 (SI equivalent), 15-8, and 15-10, plus a board-format air-preheating example.

**Sources.** Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Ch. 15, §§15-3 to 15-7, pp. 770-792, and Appendix 1 Tables A-18 to A-23, A-26, A-27 (*Çengel 8e*); PIPE Reviewer, Day 5 Lesson: *Fuels and Combustion*, pp. 70-88 (*PIPE Day 5*); and continuity data from [[Fuels and Their Properties]] and [[Combustion and Flue Gas Analysis]].

**How to read this pack.** Sections 1 and 2 build the property framework linking chemistry to engineering heating values. Sections 3 through 6 are computational: work through the table setups and Python-verified substitutions step by step, then use the Board-Exam Solving Guide and Appendix A to drill speed.

**Assumed background.** Fuel classifications, ultimate analysis, and calorimeter hardware from [[Fuels and Their Properties]]; Hess's law, bond energy, and chemical sign conventions from [[Energy, Thermochemistry, and Chemical Thermodynamics]]; steady-flow energy balances from [[First Law for Open Systems (Control Volumes)]]; and stoichiometric air-fuel balancing from [[Combustion and Flue Gas Analysis]].

## 1. Chemical Energy, Standard Reference State, and Enthalpy of Formation

Inside a boiler firebox or a gas-turbine combustor, room-temperature fuel oil and ambient air enter through separate nozzles, and flue gas exits at over $1500\ \text{K}$ even with zero electric heating elements present. The temperature rise comes from molecular bond rearrangement. Breaking the weaker $\text{C}-\text{H}$ and $\text{O}=\text{O}$ bonds in the reactants absorbs less energy than forming the tighter $\text{C}=\text{O}$ and $\text{O}-\text{H}$ bonds in $\text{CO}_2$ and $\text{H}_2\text{O}$, so the surplus chemical energy converts directly into sensible thermal energy of the product gases. *(Çengel 8e, §15-3, pp. 770-771)*

In non-reacting processes ([[First Law for Open Systems (Control Volumes)]]), the working fluid keeps its chemical identity from inlet to outlet, so any arbitrary zero-enthalpy datum cancels out in $h_2 - h_1$. In a reacting system, the inlet molecules disappear and different outlet molecules take their place. Without a single shared energy datum across every element and compound, subtracting product enthalpy from reactant enthalpy would be meaningless. Excluding nuclear reactions and kinetic or potential energy changes, the total energy change of a reacting system splits into a state change and a composition change *(Çengel 8e, Eq. 15-4, p. 771)*:

$$\Delta E_{\text{sys}} = \Delta E_{\text{state}} + \Delta E_{\text{chem}}$$

> [!info] Standard reference state
> The common baseline condition chosen for all reacting-system property tables, fixed at **$25\ ^\circ\text{C}$ ($298.15\ \text{K}$, $77\ ^\circ\text{F}$) and $1\ \text{atm}$ ($101.325\ \text{kPa}$)**.
>
> Properties evaluated at this state carry a degree superscript ($^\circ$), such as $\bar{h}^\circ$, $\bar{h}_f^\circ$, and $\bar{s}^\circ$. Every chemically stable element in its natural form at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ (such as $\text{C(s)}$ graphite, $\text{H}_2\text{(g)}$, $\text{O}_2\text{(g)}$, and $\text{N}_2\text{(g)}$) is assigned an enthalpy of formation of zero.
>
> *(Çengel 8e, §15-3, pp. 771-772)*

> [!info] Enthalpy of formation ($\bar{h}_f^\circ$)
> The enthalpy of a substance at the standard reference state ($25\ ^\circ\text{C}$, $1\ \text{atm}$) due to its chemical composition, equal to the heat transferred when $1\ \text{kmol}$ of the compound is formed from its stable elements in a steady-flow process at $25\ ^\circ\text{C}$ and $1\ \text{atm}$.
>
> A **negative** $\bar{h}_f^\circ$ means forming the compound from its elements releases heat (exothermic formation). A **positive** $\bar{h}_f^\circ$ means forming the compound absorbs heat (endothermic formation), which stores extra chemical energy inside its bonds.
>
> Formula: $\bar{h}_f^\circ = Q_{\text{formation}}$ at $25\ ^\circ\text{C}, 1\ \text{atm}$
>
> Units: $\text{kJ/kmol}$ (or $\text{Btu/lbmol}$)
>
> Example: $\text{C(s)} + \text{O}_2\text{(g)} \rightarrow \text{CO}_2\text{(g)}$ at $25\ ^\circ\text{C}$, $1\ \text{atm}$ rejects $393{,}520\ \text{kJ/kmol}$, so $\bar{h}_{f,\text{CO}_2}^\circ = -393{,}520\ \text{kJ/kmol}$.
>
> *(Çengel 8e, §15-3, pp. 772-773)*

> [!tip] Quick fact
> Stable elements at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ have $\bar{h}_f^\circ = 0$: $\text{C(s)}$ (graphite, not diamond), $\text{O}_2\text{(g)}$ (not monatomic $\text{O}$), $\text{N}_2\text{(g)}$, and $\text{H}_2\text{(g)}$. Monatomic species like $\text{O(g)}$ ($+249{,}190\ \text{kJ/kmol}$) and $\text{H(g)}$ ($+218{,}000\ \text{kJ/kmol}$) carry large positive enthalpies of formation. *(Çengel 8e, pp. 772-773, Table A-26)*

To evaluate the total molar enthalpy of any component at temperature $T$ while keeping standard ideal-gas tables (Tables A-18 through A-23) usable, add its enthalpy of formation at $298\ \text{K}$ to its **sensible enthalpy change relative to $298\ \text{K}$** *(Çengel 8e, §15-4, p. 775)*:

$$\bar{h}_{\text{total}}(T) = \bar{h}_f^\circ + \left(\bar{h}(T) - \bar{h}^\circ\right) \qquad [\text{kJ/kmol}]$$

Here $\bar{h}(T)$ and $\bar{h}^\circ = \bar{h}(298\ \text{K})$ both come from the same ideal-gas table, so whatever internal datum that table used cancels cleanly in the difference $\bar{h}(T) - \bar{h}^\circ$. For instance, $\text{N}_2$ at $500\ \text{K}$ has $\bar{h}(500\ \text{K}) - \bar{h}^\circ = 14{,}581 - 8{,}669 = 5{,}912\ \text{kJ/kmol}$ *(Çengel 8e, p. 771)*.

![[thermochem-01-bond-energy-reference.webp|620]]
*A. Steady-flow formation of $\text{CO}_2$ at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ defining $\bar{h}_f^\circ = -393{,}520\ \text{kJ/kmol}$. B. Decomposition of total molar enthalpy into chemical enthalpy at $298\ \text{K}$ plus sensible enthalpy above $298\ \text{K}$. Based on Çengel 8e, Figs. 15-17 and 15-20.*

The table below lists standard enthalpies of formation, Gibbs functions of formation, and absolute entropies for fuels and combustion species frequently tested on the board exam.

| Substance | Formula (phase) | $\bar{h}_f^\circ$ ($\text{kJ/kmol}$) | $\bar{g}_f^\circ$ ($\text{kJ/kmol}$) | $\bar{s}^\circ$ ($\text{kJ/kmol}\cdot\text{K}$) |
|---|---|---|---|---|
| Carbon (graphite) | $\text{C(s)}$ | $0$ | $0$ | $5.74$ |
| Hydrogen | $\text{H}_2\text{(g)}$ | $0$ | $0$ | $130.68$ |
| Nitrogen | $\text{N}_2\text{(g)}$ | $0$ | $0$ | $191.61$ |
| Oxygen | $\text{O}_2\text{(g)}$ | $0$ | $0$ | $205.04$ |
| Carbon monoxide | $\text{CO(g)}$ | $-110{,}530$ | $-137{,}150$ | $197.65$ |
| Carbon dioxide | $\text{CO}_2\text{(g)}$ | $-393{,}520$ | $-394{,}360$ | $213.80$ |
| Water vapor | $\text{H}_2\text{O(g)}$ | $-241{,}820$ | $-228{,}590$ | $188.83$ |
| Liquid water | $\text{H}_2\text{O}(\ell)$ | $-285{,}830$ | $-237{,}180$ | $69.92$ |
| Methane | $\text{CH}_4\text{(g)}$ | $-74{,}850$ | $-50{,}790$ | $186.16$ |
| Acetylene | $\text{C}_2\text{H}_2\text{(g)}$ | $+226{,}730$ | $+209{,}170$ | $200.85$ |
| Ethane | $\text{C}_2\text{H}_6\text{(g)}$ | $-84{,}680$ | $-32{,}890$ | $229.49$ |
| Propane (gas) | $\text{C}_3\text{H}_8\text{(g)}$ | $-103{,}850$ | $-23{,}490$ | $269.91$ |
| Propane (liquid) | $\text{C}_3\text{H}_8(\ell)$ | $-118{,}910$ | - | - |
| n-Butane | $\text{C}_4\text{H}_{10}\text{(g)}$ | $-126{,}150$ | $-15{,}710$ | $310.12$ |
| n-Octane (gas) | $\text{C}_8\text{H}_{18}\text{(g)}$ | $-208{,}450$ | $+16{,}530$ | $466.73$ |
| n-Octane (liquid) | $\text{C}_8\text{H}_{18}(\ell)$ | $-249{,}950$ | $+6{,}610$ | $360.79$ |
| Benzene (gas) | $\text{C}_6\text{H}_6\text{(g)}$ | $+82{,}930$ | $+129{,}660$ | $269.20$ |
| Methyl alcohol (liquid) | $\text{CH}_3\text{OH}(\ell)$ | $-238{,}660$ | $-166{,}360$ | $126.80$ |
| Ethyl alcohol (liquid) | $\text{C}_2\text{H}_5\text{OH}(\ell)$ | $-277{,}690$ | $-174{,}890$ | $160.70$ |

*Standard thermochemical properties at $25\ ^\circ\text{C}$ and $1\ \text{atm}$. Data: Çengel 8e, Table A-26, p. 938; liquid propane $\bar{h}_f^\circ$ from Çengel 8e, Example 15-6, p. 778.*

Notice two engineering details in this table. First, acetylene ($\text{C}_2\text{H}_2$) has $\bar{h}_f^\circ = +226{,}730\ \text{kJ/kmol}$ because its triple bond stores energy above its elements; when burned with oxygen in a welding torch, that stored energy adds to the $\text{CO}_2$ and $\text{H}_2\text{O}$ formation heat and produces flames hot enough to cut steel. Second, liquid water ($\bar{h}_f^\circ = -285{,}830\ \text{kJ/kmol}$) sits exactly $44{,}010\ \text{kJ/kmol}$ lower than water vapor ($-241{,}820\ \text{kJ/kmol}$), which is the molar latent heat of vaporization $\bar{h}_{fg}$ of water at $25\ ^\circ\text{C}$ ($44{,}010 / 18.015 = 2443\ \text{kJ/kg}$; steam table value $2441.7\ \text{kJ/kg}$).[^hfg-water] *(Çengel 8e, p. 773)*

## 2. Enthalpy of Combustion, Heating Values (HHV vs. LHV), and Calorimetry

When an engineer specifies fuel for a power boiler or a diesel generator, the first number checked is how much heat $1\ \text{kg}$ of fuel releases upon complete combustion. In an industrial boiler, the flue gas exits the stack hot (typically $150\text{–}200\ ^\circ\text{C}$) to avoid sulfuric-acid corrosion, so the water formed from fuel hydrogen escapes as vapor and carries its latent heat out the chimney. In a laboratory oxygen bomb calorimeter, the sealed vessel is cooled back to near $25\ ^\circ\text{C}$, so that same water condenses to liquid and surrenders its latent heat to the water jacket. That physical phase difference of the product $\text{H}_2\text{O}$ separates the **lower heating value (LHV)** from the **higher heating value (HHV)**. *(Çengel 8e, §15-3, pp. 772-773; [[Fuels and Their Properties]])*

> [!info] Enthalpy of reaction ($\bar{h}_R$) and enthalpy of combustion ($\bar{h}_C$)
> **Enthalpy of reaction** is the difference between the total enthalpy of the products at a specified state and the total enthalpy of the reactants at the same state for a complete reaction. For combustion processes, this property is called the **enthalpy of combustion** ($\bar{h}_C$).
>
> Formula: $\bar{h}_R = \bar{h}_C = H_{\text{prod}} - H_{\text{react}} = \sum N_p \bar{h}_{f,p}^\circ - \sum N_r \bar{h}_{f,r}^\circ$ (at $25\ ^\circ\text{C}, 1\ \text{atm}$)
>
> Units: $\text{kJ/kmol fuel}$ or $\text{kJ/kg fuel}$ (always negative for exothermic combustion)
>
> *(Çengel 8e, Eq. 15-6, p. 772)*

> [!info] Heating value (HHV and LHV)
> The **heating value** (calorific value) of a fuel is the magnitude of the heat released when a unit mass of fuel burns completely in a steady-flow process and the products return to the reactant state ($25\ ^\circ\text{C}$, $1\ \text{atm}$). It equals the absolute value of the enthalpy of combustion: $\text{Heating value} = |h_C|$.
>
> - **Higher heating value (HHV, $Q_h$):** water in the products is in the **liquid** phase.
> - **Lower heating value (LHV, $Q_L$):** water in the products is in the **vapor** phase.
>
> Formula: $\text{HHV} = \text{LHV} + m_w h_{fg,\text{H}_2\text{O}}$
>
> Units: $\text{kJ/kg fuel}$ (or $\text{kJ/m}^3$ for gases)
>
> *(Çengel 8e, Eq. 15-7, p. 773; PIPE Day 5, p. 80)*

> [!tip] Quick fact
> Every $1\ \text{kg}$ of hydrogen in a fuel produces $9\ \text{kg}$ of $\text{H}_2\text{O}$. With fuel moisture mass fraction $M$ and hydrogen mass fraction $H$, the water formed per kg of fuel is $m_w = 9H + M$, so $Q_L = Q_h - 2442(9H + M)\ \text{kJ/kg}$. For petroleum fuels without ultimate analysis, Philippine board reviewers approximate percent hydrogen as $H_2 = 26 - 15(\text{SG})$ in percent, so $Q_L = Q_h - 9 H_2 (2442)$ with $H_2$ entered as a decimal fraction. *(PIPE Day 5, p. 80; [[Fuels and Their Properties]])*

### 2.1 Fuel Phase and Constant-Volume vs. Constant-Pressure Heating Values

Two subtle effects shift the measured heating value of the same chemical fuel:

1. **Phase of the entering fuel.** Burning gaseous octane ($\text{C}_8\text{H}_{18}\text{(g)}$, $\bar{h}_f^\circ = -208{,}450\ \text{kJ/kmol}$) releases $41{,}500\ \text{kJ/kmol}$ ($363\ \text{kJ/kg}$) **more** heat than burning liquid octane ($\text{C}_8\text{H}_{18}(\ell)$, $\bar{h}_f^\circ = -249{,}950\ \text{kJ/kmol}$), because the liquid fuel must absorb its enthalpy of vaporization ($h_{fg,\text{fuel}} = 363\ \text{kJ/kg}$) before reacting. *(Çengel 8e, Example 15-5, p. 774; Table A-27, p. 939)*
2. **Constant-pressure ($Q_p$) vs. constant-volume ($Q_v$) calorimetry.** A steady-flow gas calorimeter (Junkers type) measures heat at constant pressure, which equals $-\Delta H_R = -\bar{h}_C$. A rigid oxygen bomb calorimeter measures heat at constant volume, which equals $-\Delta U_R = -\bar{u}_C$ ([[Energy, Thermochemistry, and Chemical Thermodynamics]]). Treating gaseous species as ideal gases and neglecting liquid/solid volumes connects the two directly:

$$\Delta H_R = \Delta U_R + \Delta(PV) = \Delta U_R + \Delta n_{\text{gas}} R_u T$$

where $\Delta n_{\text{gas}} = N_{p,\text{gas}} - N_{r,\text{gas}}$ is the change in moles of **gaseous** components only, and $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$. For solid carbon ($\text{C(s)} + \text{O}_2\text{(g)} \rightarrow \text{CO}_2\text{(g)}$), $\Delta n_{\text{gas}} = 1 - 1 = 0$, so $\text{HHV}_p = \text{HHV}_v$. For hydrocarbons with liquid water in the products, $\Delta n_{\text{gas}} < 0$, so $\text{HHV}_p$ exceeds $\text{HHV}_v$ by a small amount (about $0.2\%$ for liquid octane, verified in Worked Example 1).[^bomb-cv]

![[thermochem-02-hhv-lhv-energy-diagram.webp|600]]
*Enthalpy-level diagram for stoichiometric octane combustion at $25\ ^\circ\text{C}$ and $1\ \text{atm}$, showing the $41.5\ \text{MJ/kmol}$ fuel-phase gap and the $396.1\ \text{MJ/kmol}$ water-condensation gap separating LHV from HHV. Computed from Çengel 8e, Table A-26.*

### 2.2 Philippine Board Empirical Formulas vs. Exact Thermochemistry

When a fuel is a pure compound (methane, propane, octane, carbon monoxide), exact enthalpies of formation from Table A-26 give the authoritative heating value. Commercial coals and petroleum fuel oils are complex mixtures whose exact molecular composition varies by mine or refinery, so engineers rely on calorimeter measurements or empirical correlations *(Çengel 8e, p. 774; PIPE Day 5, p. 80)*:

| Fuel class | Formula (SI, $Q_h$ in $\text{kJ/kg}$) | Scope and source |
|---|---|---|
| Coal (ultimate analysis) | $Q_h = 33{,}820\,C + 144{,}212\left(H - \frac{O}{8}\right) + 9{,}304\,S$ | Dulong's formula; $C, H, O, S$ mass fractions *(PIPE Day 5, p. 80)* |
| Petroleum liquids (${}^\circ\text{API}$) | $Q_h = 41{,}130 + 139.6({}^\circ\text{API})$ | ASME formula for fuel oils *(PIPE Day 5, p. 80)* |
| Petroleum liquids (SG) | $Q_h = 51{,}716 - 8{,}793.8(\text{SG})^2$ | U.S. Bureau of Standards formula *(PIPE Day 5, p. 80)* |
| Pure hydrocarbons ($\text{C}_n\text{H}_m$) | $Q_h = 13{,}500\,C + 60{,}890\,H$ ($\text{Btu/lb}$) | Board approximation *(PIPE Day 5, p. 80)* |

> [!note] Authority and convention flag
> For pure chemical fuels ($\text{CH}_4$, $\text{C}_3\text{H}_8$, $\text{C}_8\text{H}_{18}$), **exact $\bar{h}_f^\circ$ calculations** and Çengel Table A-27 govern over empirical correlations. For Philippine ME board problems giving only coal ultimate analysis or fuel-oil ${}^\circ\text{API}$ / $\text{SG}$, use the **Dulong, ASME, or Bureau of Standards** formulas above, and charge steam boilers on the **HHV** basis unless the problem explicitly specifies LHV. *(PIPE Day 5, p. 80; [[Fuels and Their Properties]])*

> [!example] Worked Example 1. Enthalpy of combustion, HHV, LHV, and constant-volume $\text{HHV}_v$ of liquid octane (Çengel Example 15-5, p. 774)
> Determine the enthalpy of combustion and higher heating value of liquid octane ($\text{C}_8\text{H}_{18}(\ell)$) at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ using enthalpy-of-formation data from Table A-26. Also find (b) the lower heating value, (c) the HHV if octane enters as a gas, and (d) the constant-volume $\text{HHV}_v$ measured in a bomb calorimeter.
>
> **Basis.** Complete stoichiometric combustion at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$) and $1\ \text{atm}$; molar mass $M_{\text{C}_8\text{H}_{18}} = 114.231\ \text{kg/kmol}$ (Çengel Table A-27); $\bar{h}_f^\circ$ from Table A-26: $\text{CO}_2 = -393{,}520$, $\text{H}_2\text{O}(\ell) = -285{,}830$, $\text{H}_2\text{O(g)} = -241{,}820$, $\text{C}_8\text{H}_{18}(\ell) = -249{,}950$, $\text{C}_8\text{H}_{18}\text{(g)} = -208{,}450\ \text{kJ/kmol}$.
>
> **Step 1. Balance the stoichiometric equation**
> $$\text{C}_8\text{H}_{18}(\ell) + 12.5(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 8\,\text{CO}_2 + 9\,\text{H}_2\text{O} + 47\,\text{N}_2$$
>
> **Step 2. Enthalpy of combustion and HHV for liquid octane (liquid $\text{H}_2\text{O}$ products)**
> $$\bar{h}_C = \sum N_p \bar{h}_{f,p}^\circ - \sum N_r \bar{h}_{f,r}^\circ$$
> $$\bar{h}_C = (8\ \text{kmol})(-393{,}520\ \text{kJ/kmol}) + (9\ \text{kmol})(-285{,}830\ \text{kJ/kmol}) - (1\ \text{kmol})(-249{,}950\ \text{kJ/kmol})$$
> $$\bar{h}_C = -3{,}148{,}160 - 2{,}572{,}470 + 249{,}950 = -5{,}470{,}680\ \text{kJ/kmol}\ \text{C}_8\text{H}_{18}$$
> $$\text{HHV}_{\text{liq}} = \frac{|\bar{h}_C|}{M} = \frac{5{,}470{,}680\ \text{kJ/kmol}}{114.231\ \text{kg/kmol}} = 47{,}891\ \text{kJ/kg}$$
>
> **Step 3. Lower heating value (vapor $\text{H}_2\text{O}$ products)**
> $$\bar{h}_{C,\text{LHV}} = (8)(-393{,}520) + (9)(-241{,}820) - (1)(-249{,}950) = -5{,}074{,}590\ \text{kJ/kmol}$$
> $$\text{LHV}_{\text{liq}} = \frac{5{,}074{,}590\ \text{kJ/kmol}}{114.231\ \text{kg/kmol}} = 44{,}424\ \text{kJ/kg}$$
>
> **Step 4. HHV if octane enters as a gas**
> $$\bar{h}_{C,\text{gas}} = (8)(-393{,}520) + (9)(-285{,}830) - (1)(-208{,}450) = -5{,}512{,}180\ \text{kJ/kmol}$$
> $$\text{HHV}_{\text{gas}} = \frac{5{,}512{,}180\ \text{kJ/kmol}}{114.231\ \text{kg/kmol}} = 48{,}255\ \text{kJ/kg}$$
>
> **Step 5. Constant-volume $\text{HHV}_v$ in a bomb calorimeter (liquid octane, liquid $\text{H}_2\text{O}$)**
> Gaseous moles change from $12.5\ \text{kmol}\ \text{O}_2$ (plus $47\ \text{kmol}\ \text{N}_2$ inert) to $8\ \text{kmol}\ \text{CO}_2$ (plus $47\ \text{kmol}\ \text{N}_2$), so $\Delta n_{\text{gas}} = 8 - 12.5 = -4.5\ \text{kmol}$:
> $$\bar{u}_C = \bar{h}_C - \Delta n_{\text{gas}} R_u T = -5{,}470{,}680 - (-4.5)(8.31447\ \text{kJ/kmol}\cdot\text{K})(298.15\ \text{K}) = -5{,}459{,}525\ \text{kJ/kmol}$$
> $$\text{HHV}_v = \frac{5{,}459{,}525\ \text{kJ/kmol}}{114.231\ \text{kg/kmol}} = 47{,}794\ \text{kJ/kg}$$
>
> > [!success] Answer
> > (a) $\bar{h}_C = -5{,}470{,}680\ \text{kJ/kmol}$, $\text{HHV}_{\text{liq}} = 47{,}891\ \text{kJ/kg}$ (Table A-27: $47{,}890\ \text{kJ/kg}$); (b) $\text{LHV}_{\text{liq}} = 44{,}424\ \text{kJ/kg}$ (Table A-27: $44{,}430\ \text{kJ/kg}$); (c) $\text{HHV}_{\text{gas}} = 48{,}255\ \text{kJ/kg}$; (d) $\text{HHV}_v = 47{,}794\ \text{kJ/kg}$ ($97.7\ \text{kJ/kg}$ or $0.20\%$ below $\text{HHV}_p$).

## 3. First-Law Analysis of Steady-Flow Reacting Systems

In a real steam generator, kiln, or industrial heater, reactants rarely enter at $25\ ^\circ\text{C}$ and products almost never exit at $25\ ^\circ\text{C}$. Combustion air may be cold ambient air at $7\ ^\circ\text{C}$ or preheated air from an air preheater at $500\ \text{K}$, while flue gases leave the furnace at $1200\text{–}1800\ \text{K}$. Applying the steady-flow energy equation from [[First Law for Open Systems (Control Volumes)]] ($\dot{E}_{\text{in}} = \dot{E}_{\text{out}}$) with negligible kinetic and potential energy changes gives the steady-flow reacting energy balance on a rate basis *(Çengel 8e, Eq. 15-8, p. 775)*:

$$\dot{Q}_{\text{in}} + \dot{W}_{\text{in}} + \sum \dot{n}_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r = \dot{Q}_{\text{out}} + \dot{W}_{\text{out}} + \sum \dot{n}_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p$$

Dividing every term by the molar flow rate of the fuel ($\dot{n}_{\text{fuel}}$) puts the entire balance on a **per-kmol-of-fuel** basis, where $N_r$ and $N_p$ are simply the stoichiometric coefficients read directly from the balanced reaction equation ($N_{\text{fuel}} = 1$). Using the standard thermodynamic sign convention ($Q$ positive into the control volume, $W$ positive out) *(Çengel 8e, Eqs. 15-10 and 15-11, p. 775)*:

$$Q - W = H_{\text{prod}} - H_{\text{react}} = \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p - \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r \qquad [\text{kJ/kmol fuel}]$$

For a typical steady-flow combustion chamber with no shaft work ($W = 0$) and net heat output ($Q_{\text{out}} = -Q$) *(Çengel 8e, Eq. 15-13, p. 776)*:

$$Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}} = \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r - \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p$$

When the reaction is complete and $\bar{h}_C^\circ$ is already known for the fuel, the formation terms simplify into $\bar{h}_C^\circ$ *(Çengel 8e, Eq. 15-12, p. 776)*:

$$Q - W = \bar{h}_C^\circ + \sum N_p \left(\bar{h} - \bar{h}^\circ\right)_p - \sum N_r \left(\bar{h} - \bar{h}^\circ\right)_r$$

> [!tip] Quick fact
> Every kmol of carbon that burns only to $\text{CO}$ ($\bar{h}_f^\circ = -110{,}530\ \text{kJ/kmol}$) instead of $\text{CO}_2$ ($\bar{h}_f^\circ = -393{,}520\ \text{kJ/kmol}$) leaves **$282{,}990\ \text{kJ/kmol}$** ($71.9\%$ of carbon's heating value) unburned in the flue gas. You cannot use the $\bar{h}_C^\circ$ shortcut (Eq. 15-12) when combustion is incomplete; you must use the full $\bar{h}_f^\circ$ form. *(Çengel 8e, pp. 772, 777)*

![[thermochem-03-steady-flow-energy-balance.webp|600]]
*Steady-flow reacting control volume for Worked Example 2 (liquid propane burned with $50\%$ excess air at $7\ ^\circ\text{C}$, $10\%$ carbon forming $\text{CO}$, products leaving at $1500\ \text{K}$). Based on Çengel 8e, Fig. 15-22.*

Two practical checks prevent errors in steady-flow balances:
- **Inlet temperatures below $25\ ^\circ\text{C}$:** when combustion air enters below $298\ \text{K}$ (such as $7\ ^\circ\text{C} = 280\ \text{K}$), its sensible enthalpy term $\bar{h}(T) - \bar{h}^\circ$ is **negative**.
- **Exit temperatures below the dew point:** if the products cool below the water-vapor dew point (computed from $P_v = y_{\text{H}_2\text{O}} P_{\text{total}}$ in [[Combustion and Flue Gas Analysis]]), split the product $\text{H}_2\text{O}$ into $N_v$ kmol of vapor using $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ$ and $N_\ell = N_{\text{H}_2\text{O}} - N_v$ kmol of liquid using $\bar{h}_{f,\text{H}_2\text{O}(\ell)}^\circ$.

> [!example] Worked Example 2. Steady-flow incomplete combustion of liquid propane (Çengel Example 15-6, pp. 777-778)
> Liquid propane ($\text{C}_3\text{H}_8(\ell)$) enters a steady-flow combustion chamber at $25\ ^\circ\text{C}$ at a rate of $0.05\ \text{kg/min}$ and burns with $50\%$ excess air entering at $7\ ^\circ\text{C}$ ($280\ \text{K}$). All hydrogen burns to $\text{H}_2\text{O}$, while $90\%$ of the carbon burns to $\text{CO}_2$ and $10\%$ forms $\text{CO}$. If the combustion products exit at $1500\ \text{K}$, determine (a) the mass flow rate of air and (b) the rate of heat transfer from the combustion chamber.
>
> **Basis.** Steady flow, $W = 0$, $\Delta KE = \Delta PE = 0$; air and flue gases are ideal gases; $M_{\text{air}} = 29\ \text{kg/kmol}$ and $M_{\text{C}_3\text{H}_8} = 44\ \text{kg/kmol}$ (matching Çengel 8e). Property values from Tables A-18 to A-23 and A-26:
>
> | Substance | $\bar{h}_f^\circ$ ($\text{kJ/kmol}$) | $\bar{h}_{280\ \text{K}}$ ($\text{kJ/kmol}$) | $\bar{h}_{298\ \text{K}}$ ($\text{kJ/kmol}$) | $\bar{h}_{1500\ \text{K}}$ ($\text{kJ/kmol}$) |
> |---|---|---|---|---|
> | $\text{C}_3\text{H}_8(\ell)$ | $-118{,}910$ | - | - | - |
> | $\text{O}_2$ | $0$ | $8{,}150$ | $8{,}682$ | $49{,}292$ |
> | $\text{N}_2$ | $0$ | $8{,}141$ | $8{,}669$ | $47{,}073$ |
> | $\text{H}_2\text{O(g)}$ | $-241{,}820$ | - | $9{,}904$ | $57{,}999$ |
> | $\text{CO}_2$ | $-393{,}520$ | - | $9{,}364$ | $71{,}078$ |
> | $\text{CO}$ | $-110{,}530$ | - | $8{,}669$ | $47{,}517$ |
>
> **Step 1. Balance stoichiometric and actual combustion equations**
> Stoichiometric: $\text{C}_3\text{H}_8(\ell) + 5(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 3\,\text{CO}_2 + 4\,\text{H}_2\text{O} + 18.8\,\text{N}_2$.
> With $50\%$ excess air ($1.5 \times 5 = 7.5\ \text{kmol}\ \text{O}_2$) and $10\%$ of $3\ \text{kmol}\ \text{C}$ forming $\text{CO}$ ($0.3\ \text{kmol}\ \text{CO}$, $2.7\ \text{kmol}\ \text{CO}_2$), an oxygen balance gives $N_{\text{O}_2,p} = 7.5 - 2.7 - 0.15 - 2.0 = 2.65\ \text{kmol}$:
> $$\text{C}_3\text{H}_8(\ell) + 7.5(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 2.7\,\text{CO}_2 + 0.3\,\text{CO} + 4\,\text{H}_2\text{O} + 2.65\,\text{O}_2 + 28.2\,\text{N}_2$$
>
> **Step 2. Air-fuel ratio and mass flow rate of air**
> $$\text{AF} = \frac{m_{\text{air}}}{m_{\text{fuel}}} = \frac{(7.5 \times 4.76\ \text{kmol})(29\ \text{kg/kmol})}{44\ \text{kg}} = \frac{1{,}035.3\ \text{kg}}{44\ \text{kg}} = 23.53\ \text{kg air/kg fuel}$$[^ex15-6-af]
> $$\dot{m}_{\text{air}} = (\text{AF})(\dot{m}_{\text{fuel}}) = (23.53\ \text{kg air/kg fuel})(0.05\ \text{kg fuel/min}) = 1.18\ \text{kg/min}$$
>
> **Step 3. Total enthalpy of reactants ($H_{\text{react}}$)**
> $$H_{\text{react}} = (1)(-118{,}910 + 0) + (7.5)(8{,}150 - 8{,}682) + (28.2)(8{,}141 - 8{,}669)$$
> $$H_{\text{react}} = -118{,}910 - 3{,}990 - 14{,}889.6 = -137{,}789.6\ \text{kJ/kmol}\ \text{C}_3\text{H}_8$$
>
> **Step 4. Total enthalpy of products ($H_{\text{prod}}$)**
> $$H_{\text{prod}} = 2.7(-393{,}520 + 71{,}078 - 9{,}364) + 0.3(-110{,}530 + 47{,}517 - 8{,}669) + 4(-241{,}820 + 57{,}999 - 9{,}904) + 2.65(49{,}292 - 8{,}682) + 28.2(47{,}073 - 8{,}669)$$
> $$H_{\text{prod}} = -895{,}876.2 - 21{,}504.6 - 774{,}900 + 107{,}616.5 + 1{,}082{,}992.8 = -501{,}671.5\ \text{kJ/kmol}\ \text{C}_3\text{H}_8$$
>
> **Step 5. Heat transfer per kmol, per kg, and rate $\dot{Q}_{\text{out}}$**
> $$Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}} = -137{,}789.6 - (-501{,}671.5) = 363{,}882\ \text{kJ/kmol}\ \text{C}_3\text{H}_8$$
> $$q_{\text{out}} = \frac{363{,}882\ \text{kJ/kmol}}{44\ \text{kg/kmol}} = 8{,}270\ \text{kJ/kg}\ \text{C}_3\text{H}_8$$
> $$\dot{Q}_{\text{out}} = \dot{m}_{\text{fuel}}\,q_{\text{out}} = (0.05\ \text{kg/min})(8{,}270\ \text{kJ/kg}) = 413.5\ \text{kJ/min} = 6.89\ \text{kW}$$
>
> > [!success] Answer
> > (a) $\dot{m}_{\text{air}} = 1.18\ \text{kg/min}$; (b) $\dot{Q}_{\text{out}} = 413.5\ \text{kJ/min}$ ($6.89\ \text{kW}$).

## 4. First-Law Analysis of Closed Reacting Systems (Constant-Volume Combustion)

Inside a rigid steel bomb calorimeter or an internal-combustion engine cylinder near top dead center, no mass crosses the boundary and the volume stays fixed ($W = 0$). Because the gases cannot expand as the temperature jumps from $300\ \text{K}$ to over $1500\ \text{K}$, the pressure spikes sharply inside the vessel. For a stationary closed reacting system, the First Law reads *(Çengel 8e, Eq. 15-14, p. 776)*:

$$Q - W = U_{\text{prod}} - U_{\text{react}} \qquad [\text{kJ/kmol fuel}]$$

Property tables do not tabulate an internal energy of formation $\bar{u}_f^\circ$. Instead, we eliminate $\bar{u}$ using the definition of enthalpy, $\bar{u} = \bar{h} - P\bar{v}$, so every component's total internal energy uses the same $\bar{h}_f^\circ$ and $\bar{h}(T)$ tables *(Çengel 8e, Eq. 15-15, p. 776)*:

$$Q - W = \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_p - \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_r$$

For **ideal gases**, substitute $P\bar{v} = R_u T$ (with $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$). For **solids and liquids**, $P\bar{v}$ is three orders of magnitude smaller than the enthalpy terms and is dropped. Notice that if a closed system expands or compresses quasi-statically at constant pressure ($P = \text{const}$), the boundary work $W_b = P\Delta V$ combines with $\Delta U$ to recover $Q = H_{\text{prod}} - H_{\text{react}}$ *(Çengel 8e, p. 776)*.

For a rigid vessel ($V = \text{const}$) holding ideal gases before and after combustion, the final pressure follows directly from the ideal-gas law:

$$P_{\text{prod}} = P_{\text{react}}\left(\frac{N_{\text{prod,gas}}}{N_{\text{react,gas}}}\right)\left(\frac{T_{\text{prod}}}{T_{\text{react}}}\right)$$

> [!tip] Quick fact
> In a constant-volume combustion chamber with $W = 0$, every gaseous term carries a **$-R_u T$** subtraction inside the bracket, while solid and liquid fuel terms drop $P\bar{v} \approx 0$. If the reactants are already at $298\ \text{K}$, $(\bar{h} - \bar{h}^\circ)_r = 0$, but the $-R_u T_r$ term for gaseous reactants is **not** zero ($R_u T_r \approx 2{,}479\ \text{kJ/kmol}$ at $298.15\ \text{K}$). *(Çengel 8e, pp. 776, 779)*

![[thermochem-04-closed-vs-open-combustion.webp|620]]
*Comparison of open steady-flow combustion (enthalpy balance, flow work included in $\bar{h}$) and closed rigid-vessel combustion (internal-energy balance with $-R_u T$ ideal-gas correction and constant-volume pressure rise). Based on Çengel 8e, Figs. 15-21 and 15-23.*

> [!example] Worked Example 3. Constant-volume combustion of methane in a rigid bomb (SI equivalent of Çengel Example 15-7, pp. 778-779)
> A rigid constant-volume tank holds $1\ \text{kmol}$ of methane ($\text{CH}_4\text{(g)}$) and $3\ \text{kmol}$ of $\text{O}_2\text{(g)}$ at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$) and $1\ \text{atm}$. The mixture is ignited and burns completely. If the final temperature of the products is $1000\ \text{K}$, determine (a) the final pressure in the tank and (b) the heat transfer from the tank per kmol and per kg of methane.
>
> **Basis.** Rigid closed system ($V = \text{const}$, $W = 0$); complete combustion; all species are ideal gases ($T_2 = 1000\ \text{K}$, so $\text{H}_2\text{O}$ is vapor); $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$; $M_{\text{CH}_4} = 16.043\ \text{kg/kmol}$. Properties from Tables A-19, A-20, A-23, and A-26:
>
> | Substance | $\bar{h}_f^\circ$ ($\text{kJ/kmol}$) | $\bar{h}_{298\ \text{K}}$ ($\text{kJ/kmol}$) | $\bar{h}_{1000\ \text{K}}$ ($\text{kJ/kmol}$) |
> |---|---|---|---|
> | $\text{CH}_4\text{(g)}$ | $-74{,}850$ | - | - |
> | $\text{O}_2$ | $0$ | $8{,}682$ | $31{,}389$ |
> | $\text{CO}_2$ | $-393{,}520$ | $9{,}364$ | $42{,}769$ |
> | $\text{H}_2\text{O(g)}$ | $-241{,}820$ | $9{,}904$ | $35{,}882$ |
>
> **Step 1. Balance the combustion equation**
> $$\text{CH}_4\text{(g)} + 3\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O(g)} + \text{O}_2$$
> Here $N_{\text{react}} = 1 + 3 = 4\ \text{kmol}$ and $N_{\text{prod}} = 1 + 2 + 1 = 4\ \text{kmol}$.
>
> **Step 2. Final pressure in the rigid tank**
> $$P_2 = P_1\left(\frac{N_{\text{prod}}}{N_{\text{react}}}\right)\left(\frac{T_2}{T_1}\right) = (1\ \text{atm})\left(\frac{4\ \text{kmol}}{4\ \text{kmol}}\right)\left(\frac{1000\ \text{K}}{298.15\ \text{K}}\right) = 3.35\ \text{atm}\ (339.8\ \text{kPa})$$
>
> **Step 3. Internal energy of reactants ($U_{\text{react}}$ at $298.15\ \text{K}$)**
> Since reactants enter at $298.15\ \text{K}$, $(\bar{h} - \bar{h}^\circ)_r = 0$, and $R_u T_1 = (8.31447)(298.15) = 2{,}479.0\ \text{kJ/kmol}$:
> $$U_{\text{react}} = (1)(-74{,}850 - 2{,}479.0) + (3)(0 - 2{,}479.0) = -77{,}329.0 - 7{,}436.9 = -84{,}765.8\ \text{kJ/kmol}\ \text{CH}_4$$
>
> **Step 4. Internal energy of products ($U_{\text{prod}}$ at $1000\ \text{K}$)**
> With $R_u T_2 = (8.31447)(1000) = 8{,}314.5\ \text{kJ/kmol}$:
> $$U_{\text{prod}} = 1(-393{,}520 + 42{,}769 - 9{,}364 - 8{,}314.5) + 2(-241{,}820 + 35{,}882 - 9{,}904 - 8{,}314.5) + 1(0 + 31{,}389 - 8{,}682 - 8{,}314.5)$$
> $$U_{\text{prod}} = -368{,}429.5 - 448{,}312.9 + 14{,}392.5 = -802{,}349.9\ \text{kJ/kmol}\ \text{CH}_4$$
>
> **Step 5. Heat transfer out of the tank**
> $$Q_{\text{out}} = U_{\text{react}} - U_{\text{prod}} = -84{,}765.8 - (-802{,}349.9) = 717{,}584\ \text{kJ/kmol}\ \text{CH}_4$$
> $$q_{\text{out}} = \frac{717{,}584\ \text{kJ/kmol}}{16.043\ \text{kg/kmol}} = 44{,}729\ \text{kJ/kg}\ \text{CH}_4$$
> *(In the original English-unit version of Çengel Example 15-7 at $1800\ \text{R} = 1000\ \text{K}$, $P_2 = 3.35\ \text{atm}$ and $Q_{\text{out}} = 308{,}730\ \text{Btu/lbmol} = 19{,}300\ \text{Btu/lbm}$.)*
>
> > [!success] Answer
> > (a) $P_2 = 3.35\ \text{atm}$ ($339.8\ \text{kPa}$); (b) $Q_{\text{out}} = 717{,}584\ \text{kJ/kmol}$ ($44{,}729\ \text{kJ/kg}\ \text{CH}_4$).

## 5. Adiabatic Flame Temperature ($T_{\text{ad}}$)

Inside a gas-turbine combustor, the fuel nozzle sprays kerosene or natural gas into compressed air inside a perforated nickel-alloy liner. If the flame ran near stoichiometric conditions, the gas temperature would reach roughly $2400\ \text{K}$, melting the turbine's first-stage blades (which even with internal cooling channels top out around $1300\text{–}1700\ \text{K}$). To set the thermal ceiling of any combustor, furnace, or rocket chamber, engineers calculate the **adiabatic flame temperature**: the maximum product temperature reached when $Q = 0$ and $W = 0$, so every kilojoule of chemical energy goes into raising the sensible enthalpy of the product gases. *(Çengel 8e, §15-5, p. 780; [[Gas Turbine Power Plants]])*

> [!info] Adiabatic flame temperature ($T_{\text{ad}}$)
> The temperature attained by the combustion products when a fuel burns in a perfectly insulated chamber with no heat loss ($Q = 0$) and no work ($W = 0$).
>
> Formula (steady flow, constant pressure): $H_{\text{prod}}(T_{\text{ad}}) = H_{\text{react}}$, or $\sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p = \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r$
>
> Formula (closed rigid vessel, constant volume): $U_{\text{prod}}(T_{\text{ad},v}) = U_{\text{react}}$
>
> Units: $\text{K}$ (or $^\circ\text{C}$, $\text{R}$)
>
> Example: liquid octane burned completely with $100\%$ theoretical air at $25\ ^\circ\text{C}$ gives $T_{\text{ad}} = 2395\ \text{K}$ (Worked Example 4).
>
> *(Çengel 8e, Eqs. 15-16 and 15-17, p. 780)*

> [!tip] Quick fact
> The adiabatic flame temperature of a fuel is **not a single fixed property**. It depends on (1) the state (temperature and phase) of the reactants, (2) the degree of completion of the reaction, and (3) the amount of air or oxidant supplied. For a given reactant state, $T_{\text{ad}}$ peaks at **complete combustion with $100\%$ theoretical air** ($\phi = 1$). *(Çengel 8e, p. 780)*

### 5.1 Iterative Solution Method (Ideal-Gas Tables)

Because product molar enthalpies $\bar{h}_i(T)$ are nonlinear functions of temperature (especially for triatomic $\text{CO}_2$ and $\text{H}_2\text{O}$ whose specific heats rise steeply with $T$), solving $H_{\text{prod}}(T_{\text{ad}}) = H_{\text{react}}$ requires trial and error *(Çengel 8e, pp. 780-782)*:

1. **Isolate the unknown enthalpy sum.** Move every known formation enthalpy and reference enthalpy $\bar{h}_{298}$ to the right-hand side so the equation reads:
   $$\sum N_p \bar{h}_p(T_{\text{ad}}) = \text{RHS}$$
2. **Make an "all-$\text{N}_2$" first guess.** Divide $\text{RHS}$ by the total product moles $N_{\text{prod}} = \sum N_p$ to get an average molar enthalpy $\bar{h}_{\text{avg}}$. Look up the temperature corresponding to $\bar{h}_{\text{avg}}$ in the $\text{N}_2$ table (Table A-18), then step down by $100\text{–}250\ \text{K}$ because $\text{CO}_2$ and $\text{H}_2\text{O}$ absorb more enthalpy per mole than $\text{N}_2$.
3. **Bracket and interpolate.** Evaluate $\sum N_p \bar{h}_p(T)$ at two adjacent table temperatures $T_1$ and $T_2$ that bracket $\text{RHS}$, then interpolate linearly:
   $$T_{\text{ad}} = T_1 + \frac{\text{RHS} - S(T_1)}{S(T_2) - S(T_1)}(T_2 - T_1)$$

### 5.2 Physical Controls on Flame Temperature and Why Real Flames Run Cooler

Five physical factors move $T_{\text{ad}}$ up or down:

- **Excess air (fuel-lean, $\phi < 1$):** Adding excess air dilutes the products with extra $\text{N}_2$ and $\text{O}_2$ that absorb heat without releasing any; for octane, $400\%$ theoretical air drops $T_{\text{ad}}$ from $2395\ \text{K}$ to $962\ \text{K}$. Gas-turbine combustors deliberately run at $300\text{–}400\%$ theoretical air to pull $T_{\text{ad}}$ down into the metallurgical window of turbine blades.
- **Incomplete combustion (fuel-rich, $\phi > 1$):** Starving the flame of oxygen converts part of the carbon to $\text{CO}$ instead of $\text{CO}_2$, cutting heat release by $282{,}990\ \text{kJ/kmol}$ of $\text{CO}$ formed and lowering $T_{\text{ad}}$.
- **Reactant preheating:** Preheating combustion air (using a boiler air preheater or gas-turbine regenerator) adds sensible enthalpy $\sum N_r(\bar{h} - \bar{h}^\circ)_r > 0$ to $H_{\text{react}}$ and raises $T_{\text{ad}}$ (quantified in Worked Example 5).
- **Oxygen enrichment:** Removing atmospheric $\text{N}_2$ (which accounts for $79\%$ of air by volume and absorbs over $60\%$ of the combustion heat) pushes oxy-fuel flame temperatures well above $3000\ \text{K}$.
- **Constant-volume vs. constant-pressure combustion:** In a rigid vessel, no flow work $P\Delta V$ is done and $c_v < c_p$, so the constant-volume adiabatic flame temperature $T_{\text{ad},v}$ is typically $300\text{–}500\ \text{K}$ **higher** than the constant-pressure value $T_{\text{ad},p}$ for the same mixture.

Even in a well-insulated stoichiometric burner, the **actual measured flame temperature** always sits below the ideal $T_{\text{ad}}$ for three reasons: radiative and convective heat loss to chamber walls, incomplete mixing/combustion, and **high-temperature dissociation** ($\text{CO}_2 \rightleftharpoons \text{CO} + \frac{1}{2}\text{O}_2$ and $\text{H}_2\text{O} \rightleftharpoons \text{H}_2 + \frac{1}{2}\text{O}_2$). Above roughly $2000\ \text{K}$, these endothermic reverse reactions absorb substantial energy, capping real stoichiometric hydrocarbon-air flames around $2200\text{–}2270\ \text{K}$ instead of $2330\text{–}2400\ \text{K}$. *(Çengel 8e, p. 780; Table A-28)*

![[thermochem-05-adiabatic-flame-temp-octane.webp|600]]
*Computed adiabatic flame temperature of liquid octane ($\text{C}_8\text{H}_{18}(\ell)$) vs. percent theoretical air for unpreheated air ($298\ \text{K}$) and preheated air ($500\ \text{K}$), with Worked Examples 4 and 5 and the gas-turbine blade-inlet temperature band marked. Computed from Çengel 8e, Tables A-18 to A-23 and A-26.*

> [!example] Worked Example 4. Adiabatic flame temperature of liquid octane across stoichiometric, lean, and rich regimes (Çengel Example 15-8, pp. 781-782)
> Liquid octane ($\text{C}_8\text{H}_{18}(\ell)$) at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ burns steadily in an adiabatic gas-turbine combustor with air entering at $25\ ^\circ\text{C}$ and $1\ \text{atm}$. Determine the adiabatic flame temperature for (a) complete combustion with $100\%$ theoretical air, (b) complete combustion with $400\%$ theoretical air, and (c) incomplete combustion with $90\%$ theoretical air (all $\text{H}$ to $\text{H}_2\text{O}$, remaining $\text{O}_2$ splits $\text{C}$ between $\text{CO}_2$ and $\text{CO}$).
>
> **Basis.** Steady flow, $Q = 0$, $W = 0$, ideal gases, reactants at $298\ \text{K}$ so $(\bar{h} - \bar{h}^\circ)_r = 0$ and $H_{\text{react}} = \bar{h}_{f,\text{C}_8\text{H}_{18}(\ell)}^\circ = -249{,}950\ \text{kJ/kmol}$. Reference values at $298\ \text{K}$ (Tables A-18 to A-23, A-26): $\text{CO}_2$ ($\bar{h}_f^\circ = -393{,}520$, $\bar{h}^\circ = 9{,}364$), $\text{CO}$ ($-110{,}530$, $8{,}669$), $\text{H}_2\text{O(g)}$ ($-241{,}820$, $9{,}904$), $\text{O}_2$ ($0$, $8{,}682$), $\text{N}_2$ ($0$, $8{,}669\ \text{kJ/kmol}$).
>
> **Part (a): Complete combustion with $100\%$ theoretical air**
> $$\text{C}_8\text{H}_{18}(\ell) + 12.5(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 8\,\text{CO}_2 + 9\,\text{H}_2\text{O} + 47\,\text{N}_2$$
> Setting $H_{\text{prod}} = H_{\text{react}}$:
> $$8(-393{,}520 + \bar{h}_{\text{CO}_2} - 9{,}364) + 9(-241{,}820 + \bar{h}_{\text{H}_2\text{O}} - 9{,}904) + 47(0 + \bar{h}_{\text{N}_2} - 8{,}669) = -249{,}950$$
> $$8\bar{h}_{\text{CO}_2} + 9\bar{h}_{\text{H}_2\text{O}} + 47\bar{h}_{\text{N}_2} = 5{,}646{,}081\ \text{kJ}$$
> First guess: $5{,}646{,}081 / (8 + 9 + 47) = 88{,}220\ \text{kJ/kmol}$ ($\approx 2650\ \text{K}$ for $\text{N}_2$); stepping down gives $2400\ \text{K}$. Bracketing rows from Tables A-18, A-20, A-23:
>
> | $T$ ($\text{K}$) | $8\bar{h}_{\text{CO}_2}$ ($\text{kJ}$) | $9\bar{h}_{\text{H}_2\text{O}}$ ($\text{kJ}$) | $47\bar{h}_{\text{N}_2}$ ($\text{kJ}$) | Sum $S(T)$ ($\text{kJ}$) |
> |---|---|---|---|---|
> | $2350$ | $8(122{,}091) = 976{,}728$ | $9(100{,}846) = 907{,}614$ | $47(77{,}496) = 3{,}642{,}312$ | $5{,}526{,}654$ |
> | **$2394.5$** | - | - | - | **$5{,}646{,}081$** |
> | $2400$ | $8(125{,}152) = 1{,}001{,}216$ | $9(103{,}508) = 931{,}572$ | $47(79{,}320) = 3{,}728{,}040$ | $5{,}660{,}828$ |
>
> $$f = \frac{5{,}646{,}081 - 5{,}526{,}654}{5{,}660{,}828 - 5{,}526{,}654} = \frac{119{,}427}{134{,}174} = 0.8901$$
> $$T_{\text{ad,a}} = 2350 + (0.8901)(50) = 2394.5\ \text{K} \approx 2395\ \text{K}$$
>
> **Part (b): Complete combustion with $400\%$ theoretical air**
> $$\text{C}_8\text{H}_{18}(\ell) + 50(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 8\,\text{CO}_2 + 9\,\text{H}_2\text{O} + 37.5\,\text{O}_2 + 188\,\text{N}_2$$
> Isolating the temperature-dependent enthalpies gives:
> $$8\bar{h}_{\text{CO}_2} + 9\bar{h}_{\text{H}_2\text{O}} + 37.5\bar{h}_{\text{O}_2} + 188\bar{h}_{\text{N}_2} = 7{,}193{,}985\ \text{kJ}$$
> First guess: $7{,}193{,}985 / 242.5 = 29{,}666\ \text{kJ/kmol}$ ($\approx 985\ \text{K}$ for $\text{N}_2$). Bracketing rows:
>
> | $T$ ($\text{K}$) | $8\bar{h}_{\text{CO}_2}$ | $9\bar{h}_{\text{H}_2\text{O}}$ | $37.5\bar{h}_{\text{O}_2}$ | $188\bar{h}_{\text{N}_2}$ | Sum $S(T)$ ($\text{kJ}$) |
> |---|---|---|---|---|---|
> | $960$ | $8(40{,}607)$ | $9(34{,}247)$ | $37.5(29{,}999)$ | $188(28{,}826)$ | $7{,}177{,}330$ |
> | **$962.0$** | - | - | - | - | **$7{,}193{,}985$** |
> | $970$ | $8(41{,}145)$ | $9(34{,}653)$ | $37.5(30{,}345)$ | $188(29{,}151)$ | $7{,}259{,}362$ |
>
> $$f = \frac{7{,}193{,}985 - 7{,}177{,}330}{7{,}259{,}362 - 7{,}177{,}330} = 0.2030 \implies T_{\text{ad,b}} = 960 + (0.2030)(10) = 962.0\ \text{K}$$
>
> **Part (c): Incomplete combustion with $90\%$ theoretical air**
> $$\text{C}_8\text{H}_{18}(\ell) + 11.25(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 5.5\,\text{CO}_2 + 2.5\,\text{CO} + 9\,\text{H}_2\text{O} + 42.3\,\text{N}_2$$
> Isolating the temperature-dependent enthalpies:
> $$5.5\bar{h}_{\text{CO}_2} + 2.5\bar{h}_{\text{CO}} + 9\bar{h}_{\text{H}_2\text{O}} + 42.3\bar{h}_{\text{N}_2} = 4{,}896{,}124\ \text{kJ}$$
> Bracketing rows from Tables A-18, A-20, A-21, A-23:
>
> | $T$ ($\text{K}$) | $5.5\bar{h}_{\text{CO}_2}$ | $2.5\bar{h}_{\text{CO}}$ | $9\bar{h}_{\text{H}_2\text{O}}$ | $42.3\bar{h}_{\text{N}_2}$ | Sum $S(T)$ ($\text{kJ}$) |
> |---|---|---|---|---|---|
> | $2250$ | $5.5(115{,}984)$ | $2.5(74{,}516)$ | $9(95{,}562)$ | $42.3(73{,}856)$ | $4{,}808{,}369$ |
> | **$2286.0$** | - | - | - | - | **$4{,}896{,}124$** |
> | $2300$ | $5.5(119{,}035)$ | $2.5(76{,}345)$ | $9(98{,}199)$ | $42.3(75{,}676)$ | $4{,}930{,}441$ |
>
> $$f = \frac{4{,}896{,}124 - 4{,}808{,}369}{4{,}930{,}441 - 4{,}808{,}369} = 0.7189 \implies T_{\text{ad,c}} = 2250 + (0.7189)(50) = 2286\ \text{K}$$[^ex15-8c]
>
> > [!success] Answer
> > (a) $100\%$ theoretical air: $T_{\text{ad}} = 2395\ \text{K}$; (b) $400\%$ theoretical air: $T_{\text{ad}} = 962\ \text{K}$; (c) $90\%$ theoretical air (incomplete): $T_{\text{ad}} = 2286\ \text{K}$.

> [!example] Worked Example 5. Effect of air preheating on adiabatic flame temperature (board-format extension of Çengel Example 15-8)
> Repeat Worked Example 4(a) (liquid octane at $25\ ^\circ\text{C}$ with $100\%$ theoretical air), except the combustion air is preheated to $500\ \text{K}$ before entering the combustor. Determine the new adiabatic flame temperature and the temperature gain from preheating.
>
> **Basis.** Same reaction and tables as Worked Example 4(a), now with sensible enthalpy added to the incoming air at $500\ \text{K}$: $\bar{h}_{\text{O}_2}(500\ \text{K}) = 14{,}770\ \text{kJ/kmol}$, $\bar{h}_{\text{N}_2}(500\ \text{K}) = 14{,}581\ \text{kJ/kmol}$.
>
> **Step 1. Sensible enthalpy carried in by preheated air**
> $$\Delta H_{\text{air}} = 12.5(14{,}770 - 8{,}682) + 47(14{,}581 - 8{,}669) = 76{,}100 + 277{,}864 = 353{,}964\ \text{kJ/kmol}\ \text{C}_8\text{H}_{18}$$
>
> **Step 2. Updated right-hand side**
> $$8\bar{h}_{\text{CO}_2} + 9\bar{h}_{\text{H}_2\text{O}} + 47\bar{h}_{\text{N}_2} = 5{,}646{,}081 + 353{,}964 = 6{,}000{,}045\ \text{kJ}$$
>
> **Step 3. Bracket and interpolate**
>
> | $T$ ($\text{K}$) | $8\bar{h}_{\text{CO}_2}$ | $9\bar{h}_{\text{H}_2\text{O}}$ | $47\bar{h}_{\text{N}_2}$ | Sum $S(T)$ ($\text{kJ}$) |
> |---|---|---|---|---|
> | $2500$ | $8(131{,}290)$ | $9(108{,}868)$ | $47(82{,}981)$ | $5{,}930{,}239$ |
> | **$2525.8$** | - | - | - | **$6{,}000{,}045$** |
> | $2550$ | $8(134{,}368)$ | $9(111{,}565)$ | $47(84{,}814)$ | $6{,}065{,}287$ |
>
> $$f = \frac{6{,}000{,}045 - 5{,}930{,}239}{6{,}065{,}287 - 5{,}930{,}239} = 0.5169 \implies T_{\text{ad}} = 2500 + (0.5169)(50) = 2525.8\ \text{K} \approx 2526\ \text{K}$$
>
> **Step 4. Temperature gain**
> $$\Delta T_{\text{ad}} = 2525.8 - 2394.5 = +131.3\ \text{K}$$
> Notice that raising the inlet air by $202\ \text{K}$ lifts $T_{\text{ad}}$ by only $131\ \text{K}$, because the product mixture at $2500\ \text{K}$ has a much higher heat capacity than air at $400\ \text{K}$.
>
> > [!success] Answer
> > $T_{\text{ad}} = 2526\ \text{K}$ (a gain of $+131\ \text{K}$ over unpreheated air).

## 6. Entropy Change, Gibbs Function, and Second-Law Analysis of Reacting Systems

An insulated combustion chamber burning fuel completely has $100\%$ First-Law combustion efficiency: zero energy leaves the box. Yet if you compare the maximum work you could extract from the raw fuel before burning with the maximum work extractable from the hot flue gas afterward, roughly one-third of the fuel's work potential vanishes permanently inside the flame front. Unrestrained chemical reaction across huge chemical-potential and temperature gradients is the single largest source of exergy destruction in any steam or gas-turbine power plant. *(Çengel 8e, §§15-6 and 15-7, pp. 782-788)*

Just as enthalpy needed a shared zero datum across species, entropy needs an absolute baseline so $S_{\text{prod}} - S_{\text{react}}$ is meaningful when species change. The **Third Law of Thermodynamics** supplies it: the entropy of a pure crystalline substance at absolute zero ($0\ \text{K}$) is zero *(Çengel 8e, §15-6, p. 783; [[Energy, Thermochemistry, and Chemical Thermodynamics]])*. Tables A-18 through A-26 list **absolute molar entropies** $\bar{s}^\circ(T, P_0)$ at standard pressure $P_0 = 1\ \text{atm}$.

Unlike ideal-gas enthalpy, ideal-gas entropy depends on both temperature and **partial pressure** $P_i = y_i P_m$. For component $i$ in an ideal-gas mixture at temperature $T$ and total mixture pressure $P_m$ *(Çengel 8e, Eq. 15-22, p. 784)*:

$$\bar{s}_i(T, P_i) = \bar{s}_i^\circ(T, P_0) - R_u \ln\left(\frac{y_i P_m}{P_0}\right) \qquad [\text{kJ/kmol}\cdot\text{K}]$$

where $y_i = N_i / N_{\text{mix}}$ is the mole fraction of component $i$ in the gas mixture (air or products) and $P_0 = 1\ \text{atm}$.

> [!info] Entropy generation and exergy destruction in reacting systems
> For a steady-flow or closed reacting system exchanging heat $Q_k$ across boundaries at temperature $T_k$ (per kmol of fuel):
>
> Formula: $S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}} - \sum \frac{Q_k}{T_k} \ge 0$, where $S_{\text{prod}} = \sum N_p \bar{s}_p$ and $S_{\text{react}} = \sum N_r \bar{s}_r$
>
> For an **adiabatic** combustor ($Q = 0$): $S_{\text{gen,adiabatic}} = S_{\text{prod}} - S_{\text{react}} \ge 0$
>
> **Exergy destruction (irreversibility):** $X_{\text{destroyed}} = T_0 S_{\text{gen}}$
>
> Units: $S_{\text{gen}}$ in $\text{kJ/kmol}\cdot\text{K}$; $X_{\text{destroyed}}$ in $\text{kJ/kmol}$ (or $\text{MJ/kmol}$)
>
> *(Çengel 8e, Eqs. 15-19, 15-20, 15-23, pp. 783-784)*

The maximum possible work extractable from a steady-flow chemical reaction interacting only with an environment at $T_0$ is the **reversible work** *(Çengel 8e, Eq. 15-24, p. 784)*:

$$W_{\text{rev}} = \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - T_0 \bar{s}\right)_r - \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - T_0 \bar{s}\right)_p$$

In the special isothermal case where reactants, products, and surroundings are all at $T_0 = 25\ ^\circ\text{C}$ and each pure species is at $1\ \text{atm}$, $\bar{h} - T_0\bar{s}$ becomes the **Gibbs function of formation** $\bar{g}_f^\circ$ (Table A-26) *(Çengel 8e, Eq. 15-27, p. 785)*:

$$W_{\text{rev}} = \sum N_r \bar{g}_{f,r}^\circ - \sum N_p \bar{g}_{f,p}^\circ = -\Delta G^\circ$$

> [!tip] Quick fact
> For pure $\text{C(s)} + \text{O}_2\text{(g)} \rightarrow \text{CO}_2\text{(g)}$ at $25\ ^\circ\text{C}$ and $1\ \text{atm}$, $W_{\text{rev}} = -\bar{g}_{f,\text{CO}_2}^\circ = 394{,}360\ \text{kJ/kmol}$, slightly higher than its heating value ($393{,}520\ \text{kJ/kmol}$). Fuel cells approach this electrochemical Gibbs limit directly without burning fuel into a flame and avoid both combustion irreversibility and the Carnot ceiling. *(Çengel 8e, Example 15-9, p. 785)*

![[thermochem-06-exergy-destruction-combustion.webp|620]]
*A. Exergy budget for adiabatic methane combustion with $50\%$ excess air (Worked Example 6): $287.9\ \text{MJ/kmol}$ ($35.2\%$) of fuel chemical exergy is destroyed inside the flame. B. Increasing excess air lowers $T_{\text{ad}}$ while monotonically increasing entropy generation $S_{\text{gen}}$. Computed from Çengel 8e, Example 15-10 and Tables A-18 to A-26.*

> [!example] Worked Example 6. Second-Law analysis of adiabatic methane combustion (Çengel Example 15-10, pp. 786-788)
> Methane gas ($\text{CH}_4\text{(g)}$) enters a steady-flow adiabatic combustion chamber at $25\ ^\circ\text{C}$ ($298\ \text{K}$) and $1\ \text{atm}$ and burns completely with $50\%$ excess air also entering separately at $25\ ^\circ\text{C}$ and $1\ \text{atm}$. Products exit at $1\ \text{atm}$. Taking $T_0 = 298\ \text{K}$, determine (a) the adiabatic flame temperature, (b) the entropy generation $S_{\text{gen}}$, and (c) the exergy destruction $X_{\text{destroyed}}$ and reversible work $W_{\text{rev}}$.
>
> **Basis.** Steady flow, $Q = 0$, $W = 0$, ideal gases, $P_m = P_0 = 1\ \text{atm}$; $\text{CH}_4$ enters pure ($y_{\text{CH}_4} = 1$), air enters as a $21\%\ \text{O}_2 / 79\%\ \text{N}_2$ mixture ($y_{\text{O}_2} = 3/14.28 = 0.2101$, $y_{\text{N}_2} = 11.28/14.28 = 0.7899$).
>
> **Step 1. Balanced combustion equation**
> $$\text{CH}_4\text{(g)} + 3(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O(g)} + \text{O}_2 + 11.28\,\text{N}_2$$
> Total product moles: $N_{\text{prod}} = 1 + 2 + 1 + 11.28 = 15.28\ \text{kmol}$.
>
> **Step 2. Adiabatic flame temperature ($H_{\text{prod}} = H_{\text{react}}$)**
> $$1(-393{,}520 + \bar{h}_{\text{CO}_2} - 9{,}364) + 2(-241{,}820 + \bar{h}_{\text{H}_2\text{O}} - 9{,}904) + 1(\bar{h}_{\text{O}_2} - 8{,}682) + 11.28(\bar{h}_{\text{N}_2} - 8{,}669) = -74{,}850$$
> $$\bar{h}_{\text{CO}_2} + 2\bar{h}_{\text{H}_2\text{O}} + \bar{h}_{\text{O}_2} + 11.28\bar{h}_{\text{N}_2} = 937{,}950\ \text{kJ}$$
> Iterating Tables A-18, A-19, A-20, and A-23 gives $T_{\text{ad}} = 1789\ \text{K}$.
>
> **Step 3. Absolute entropy of reactants ($298\ \text{K}$, $1\ \text{atm}$) and products ($1789\ \text{K}$, $1\ \text{atm}$)**
> Using $\bar{s}_i = \bar{s}_i^\circ(T) - R_u \ln(y_i P_m / P_0)$ with $P_m/P_0 = 1$ and interpolated $\bar{s}_i^\circ(1789\ \text{K})$ from Tables A-18 to A-23:
>
> | Stream / Species | $N_i$ ($\text{kmol}$) | $y_i$ | $\bar{s}_i^\circ(T)$ ($\text{kJ/kmol}\cdot\text{K}$) | $-R_u \ln y_i$ ($\text{kJ/kmol}\cdot\text{K}$) | $N_i \bar{s}_i$ ($\text{kJ/K}$) |
> |---|---|---|---|---|---|
> | Reactants: $\text{CH}_4$ | $1$ | $1.0000$ | $186.16$ | $0.00$ | $186.16$ |
> | Reactants: $\text{O}_2$ | $3$ | $0.2101$ | $205.04$ | $12.97$ | $654.04$ |
> | Reactants: $\text{N}_2$ | $11.28$ | $0.7899$ | $191.61$ | $1.96$ | $2{,}183.48$ |
> | **Total $S_{\text{react}}$** | - | - | - | - | **$3{,}023.68$** |
> | Products: $\text{CO}_2$ | $1$ | $0.0654$ | $302.52$ | $22.67$ | $325.19$ |
> | Products: $\text{H}_2\text{O(g)}$ | $2$ | $0.1309$ | $258.96$ | $16.90$ | $551.72$ |
> | Products: $\text{O}_2$ | $1$ | $0.0654$ | $264.47$ | $22.67$ | $287.14$ |
> | Products: $\text{N}_2$ | $11.28$ | $0.7382$ | $247.98$ | $2.52$ | $2{,}825.65$ |
> | **Total $S_{\text{prod}}$** | - | - | - | - | **$3{,}989.70$** |
>
> **Step 4. Entropy generation, exergy destruction, and reversible work**
> $$S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}} = 3{,}989.70 - 3{,}023.68 = 966.0\ \text{kJ/kmol}\cdot\text{K}$$
> $$X_{\text{destroyed}} = T_0 S_{\text{gen}} = (298\ \text{K})(966.0\ \text{kJ/kmol}\cdot\text{K}) = 287{,}870\ \text{kJ/kmol} \approx 288\ \text{MJ/kmol}\ \text{CH}_4$$
> Because actual work $W_{\text{actual}} = 0$, the reversible work equals the exergy destroyed: $W_{\text{rev}} = X_{\text{destroyed}} = 288\ \text{MJ/kmol}\ \text{CH}_4$.
>
> > [!success] Answer
> > (a) $T_{\text{ad}} = 1789\ \text{K}$; (b) $S_{\text{gen}} = 966.0\ \text{kJ/kmol}\cdot\text{K}$; (c) $X_{\text{destroyed}} = W_{\text{rev}} = 288\ \text{MJ/kmol}\ \text{CH}_4$.

## 7. Self-checks

> [!question]- 1. Why does the enthalpy of formation of $\text{H}_2\text{O}(\ell)$ equal $-285{,}830\ \text{kJ/kmol}$ while $\text{H}_2\text{O(g)}$ equals $-241{,}820\ \text{kJ/kmol}$ at the same $25\ ^\circ\text{C}$ reference temperature?
> > [!success]- Answer
> > The difference is $44{,}010\ \text{kJ/kmol}$ ($2442\ \text{kJ/kg}$), which is the latent heat of vaporization $\bar{h}_{fg}$ of water at $25\ ^\circ\text{C}$. Condensing vapor water into liquid water releases that latent heat, dropping the enthalpy of liquid water $44{,}010\ \text{kJ/kmol}$ below vapor water.

> [!question]- 2. Which has a higher HHV per kilogram: liquid octane ($\text{C}_8\text{H}_{18}(\ell)$) or gaseous octane ($\text{C}_8\text{H}_{18}\text{(g)}$), and by how much?
> > [!success]- Answer
> > Gaseous octane has the higher HHV ($48{,}255\ \text{kJ/kg}$ vs. $47{,}891\ \text{kJ/kg}$), higher by exactly its enthalpy of vaporization at $25\ ^\circ\text{C}$ ($h_{fg} = 363\ \text{kJ/kg}$, or $41{,}500\ \text{kJ/kmol}$). Liquid octane must absorb that heat to vaporize before burning.

> [!question]- 3. A coal sample is burned in a rigid bomb calorimeter at $25\ ^\circ\text{C}$. Does the bomb directly measure $\text{HHV}_p$ or $\text{HHV}_v$, and when are the two equal?
> > [!success]- Answer
> > A rigid bomb directly measures constant-volume $\text{HHV}_v = -\Delta U_R$. The two are related by $\Delta H_R = \Delta U_R + \Delta n_{\text{gas}} R_u T$ and are exactly equal only when $\Delta n_{\text{gas}} = 0$ (as in pure solid carbon burning to $\text{CO}_2$). For hydrocarbons, they differ by less than $0.3\%$, which is why routine engineering tests report the bomb reading as HHV.

> [!question]- 4. Why can you not use the simplified steady-flow formula $Q - W = \bar{h}_C^\circ + \sum N_p(\bar{h} - \bar{h}^\circ)_p - \sum N_r(\bar{h} - \bar{h}^\circ)_r$ when $10\%$ of the carbon forms $\text{CO}$?
> > [!success]- Answer
> > $\bar{h}_C^\circ$ is defined strictly for **complete** combustion (all $\text{C}$ to $\text{CO}_2$, all $\text{H}$ to $\text{H}_2\text{O}$). When $\text{CO}$ appears in the products, using $\bar{h}_C^\circ$ overestimates heat release by $282{,}990\ \text{kJ}$ per kmol of $\text{CO}$; you must evaluate $\sum N_p \bar{h}_{f,p}^\circ - \sum N_r \bar{h}_{f,r}^\circ$ term by term.

> [!question]- 5. A student estimates the adiabatic flame temperature of stoichiometric methane-air combustion using a constant flue-gas specific heat of $c_p = 1.1\ \text{kJ/kg}\cdot\text{K}$. Will the estimate be too high or too low?
> > [!success]- Answer
> > Much too high (by roughly $450\text{–}500\ \text{K}$). The specific heats of $\text{CO}_2$ and $\text{H}_2\text{O}$ increase strongly with temperature, raising the average product $c_p$ over $298\text{–}2328\ \text{K}$ to about $1.36\ \text{kJ/kg}\cdot\text{K}$.

> [!question]- 6. For the same stoichiometric fuel-air mixture at $25\ ^\circ\text{C}$, which is higher: the constant-pressure adiabatic flame temperature $T_{\text{ad},p}$ or the constant-volume adiabatic flame temperature $T_{\text{ad},v}$?
> > [!success]- Answer
> > Constant-volume $T_{\text{ad},v}$ is higher (typically by $300\text{–}500\ \text{K}$). At constant volume, no boundary or flow work is done during heating, so the entire chemical energy goes into internal energy ($c_v < c_p$).

> [!question]- 7. Why does adding excess air to an adiabatic combustor lower $T_{\text{ad}}$ while **increasing** entropy generation $S_{\text{gen}}$?
> > [!success]- Answer
> > Excess air dilutes the flame and lowers the temperature at which the thermal energy is stored. From the Second Law, degrading the same chemical energy into a lower-temperature thermal reservoir reduces its work potential (exergy) and increases irreversible mixing, so $S_{\text{gen}}$ and $X_{\text{destroyed}} = T_0 S_{\text{gen}}$ both rise.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Heating Value from $\bar{h}_f^\circ$ or HHV-LHV Conversion
- **Spot it:** Given a pure fuel formula ($\text{CH}_4$, $\text{C}_3\text{H}_8$, $\text{C}_8\text{H}_{18}$) with $\bar{h}_f^\circ$ values, OR given HHV and ultimate analysis / SG / ${}^\circ\text{API}$ and asked for LHV.
- **3-Minute Steps:**
  1. Balance complete combustion per $1\ \text{kmol}$ fuel ($\text{O}_2$ and $\text{N}_2$ have $\bar{h}_f^\circ = 0$).
  2. Pick $\bar{h}_{f,\text{H}_2\text{O}}^\circ$: use $-285{,}830\ \text{kJ/kmol}$ for **HHV** (liquid) or $-241{,}820\ \text{kJ/kmol}$ for **LHV** (vapor).
  3. Compute $\bar{h}_C = \sum N_p \bar{h}_{f,p}^\circ - \bar{h}_{f,\text{fuel}}^\circ$, take $|\bar{h}_C|$, and divide by molar mass $M_{\text{fuel}}$ to get $\text{kJ/kg}$.
  4. For direct conversion: $Q_L = Q_h - 2442(9H + M)$ (or $Q_L = Q_h - m_w h_{fg}$).
- **Traps and conventions:** Check the phase of the fuel ($\ell$ vs. $g$). For petroleum oils without $H$, use $H_2 = 26 - 15(\text{SG})$ in percent, then divide by $100$ before multiplying by $9 \times 2442$.
- **Sanity check:** Hydrocarbon HHVs cluster around $45{,}000\text{–}55{,}500\ \text{kJ/kg}$ (methane highest at $55{,}530\ \text{kJ/kg}$, fuel oil near $44{,}000\text{–}46{,}000\ \text{kJ/kg}$, bituminous coal $25{,}000\text{–}34{,}000\ \text{kJ/kg}$).

### Pattern 2: Steady-Flow Heat Transfer from a Combustor ($Q_{\text{out}}$)
- **Spot it:** Fuel and air enter steadily at given temperatures (with excess air or incomplete $\text{CO}$), flue gas exits at a known $T_{\text{prod}}$, find $Q_{\text{out}}$ or $\dot{Q}_{\text{out}}$.
- **3-Minute Steps:**
  1. Write the actual balanced reaction per $1\ \text{kmol}$ fuel (check C, H, and O atom balances).
  2. Build a 3-column mini-table: $\bar{h}_f^\circ$, $\bar{h}_{298}$, and $\bar{h}(T)$ for each species.
  3. Compute $H_{\text{react}} = \sum N_r(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ)_r$ and $H_{\text{prod}} = \sum N_p(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ)_p$.
  4. Compute $Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}}$ ($\text{kJ/kmol}$), divide by $M_{\text{fuel}}$ for $\text{kJ/kg}$, and multiply by $\dot{m}_{\text{fuel}}$ for $\text{kW}$.
- **Traps and conventions:** Never forget to subtract $\bar{h}_{298}$ from $\bar{h}(T)$ for every gas, including $\text{N}_2$ and excess $\text{O}_2$. If air enters below $25\ ^\circ\text{C}$, $(\bar{h} - \bar{h}^\circ)_r$ is negative.
- **Sanity check:** $Q_{\text{out}}$ must be strictly smaller than the fuel's LHV (for hot vapor exhaust), because the hot flue gas carries away sensible enthalpy.

### Pattern 3: Closed-System Constant-Volume Bomb Combustion
- **Spot it:** Keywords "rigid tank", "constant-volume bomb", or "closed vessel" with initial $(P_1, T_1)$ and final $T_2$.
- **3-Minute Steps:**
  1. Balance the reaction and count gaseous moles $N_{r,\text{gas}}$ and $N_{p,\text{gas}}$.
  2. Find final pressure: $P_2 = P_1 (N_{p,\text{gas}}/N_{r,\text{gas}})(T_2/T_1)$ (use absolute $\text{K}$ or $\text{R}$).
  3. Compute $U_{\text{react}}$ and $U_{\text{prod}}$ by subtracting $R_u T$ from every **gaseous** species bracket ($\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - R_u T$).
  4. Compute $Q_{\text{out}} = U_{\text{react}} - U_{\text{prod}}$.
- **Traps and conventions:** Dropping $-R_u T_1$ for gaseous reactants at $298\ \text{K}$ is a classic slip; only $(\bar{h} - \bar{h}^\circ)_r$ vanishes at $298\ \text{K}$, not $R_u T_1$. Omit $P\bar{v}$ for solid or liquid fuels.
- **Sanity check:** For $T_2 \approx 1000\ \text{K}$ starting from $298\ \text{K}$ with $N_p = N_r$, $P_2 / P_1 \approx 3.35$.

### Pattern 4: Adiabatic Flame Temperature ($T_{\text{ad}}$)
- **Spot it:** "Adiabatic combustion chamber", "maximum temperature", or "$Q = 0, W = 0$" with unknown $T_{\text{prod}}$.
- **3-Minute Steps:**
  1. Balance the reaction (stoichiometric, lean with excess $\text{O}_2$, or rich with $\text{CO}$).
  2. Set $H_{\text{prod}} = H_{\text{react}}$ and move all $\bar{h}_f^\circ$ and $\bar{h}_{298}$ constants to the right-hand side: $\sum N_p \bar{h}_p(T_{\text{ad}}) = \text{RHS}$.
  3. Compute $\bar{h}_{\text{avg}} = \text{RHS} / \sum N_p$, look up $T$ in the $\text{N}_2$ table, and guess $150\text{–}250\ \text{K}$ lower.
  4. Bracket $\text{RHS}$ with two adjacent table rows and linearly interpolate $T_{\text{ad}}$.
- **Traps and conventions:** Always use $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820\ \text{kJ/kmol}$ (water is always vapor at flame temperatures). Do not forget the sensible enthalpy of preheated air if $T_{\text{air}} > 298\ \text{K}$.
- **Sanity check:** Stoichiometric hydrocarbon-air $T_{\text{ad}} \approx 2300\text{–}2400\ \text{K}$; $400\%$ theoretical air drops it near $950\text{–}1000\ \text{K}$.

### Pattern 5: Entropy Generation and Exergy Destruction
- **Spot it:** Asked for $S_{\text{gen}}$, irreversibility $I$, exergy destroyed $X_{\text{destroyed}}$, or reversible work $W_{\text{rev}}$ of a combustion process.
- **3-Minute Steps:**
  1. Find $T_{\text{prod}}$ (if adiabatic) from Pattern 4.
  2. Compute mole fractions $y_i$ for air ($0.21\ \text{O}_2$, $0.79\ \text{N}_2$) and for every product gas ($N_i / N_{\text{prod}}$).
  3. Compute $\bar{s}_i = \bar{s}_i^\circ(T) - R_u \ln(y_i P_m / P_0)$ for each species, sum $S_{\text{react}}$ and $S_{\text{prod}}$, then $S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}} - Q/T_0$.
  4. Multiply by $T_0$: $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.
- **Traps and conventions:** Never use $\bar{s}_i^\circ(T)$ alone for a gas mixture; omitting $-R_u \ln y_i$ underestimates product entropy significantly because $y_i < 1$ makes $-\ln y_i > 0$. Note whether fuel and air enter separately ($y_{\text{fuel}} = 1$) or premixed.
- **Sanity check:** $S_{\text{gen}}$ must be strictly positive; adiabatic hydrocarbon combustion typically destroys $25\text{–}35\%$ of the fuel's chemical exergy.

## Appendix A. Formula sheet

### Thermochemical Properties and Heating Values
- Total molar enthalpy of species $i$: $\bar{h}_{\text{total},i}(T) = \bar{h}_{f,i}^\circ + \left(\bar{h}_i(T) - \bar{h}_i^\circ\right)$ [$\text{kJ/kmol}$]
- Enthalpy of reaction / combustion ($25\ ^\circ\text{C}, 1\ \text{atm}$): $\bar{h}_R = \bar{h}_C = \sum N_p \bar{h}_{f,p}^\circ - \sum N_r \bar{h}_{f,r}^\circ$ [$\text{kJ/kmol fuel}$]
- Heating value: $\text{HHV} = |h_C|_{\text{H}_2\text{O}(\ell)}$, $\quad \text{LHV} = |h_C|_{\text{H}_2\text{O(g)}}$ [$\text{kJ/kg fuel}$]
- HHV and LHV relation: $\text{HHV} = \text{LHV} + m_w h_{fg,\text{H}_2\text{O}}$, with $m_w = 9H + M$ and $h_{fg,\text{H}_2\text{O}} = 2442\ \text{kJ/kg}$ at $25\ ^\circ\text{C}$
- Constant-pressure vs. constant-volume heating value: $\Delta H_R = \Delta U_R + \Delta n_{\text{gas}} R_u T$ [$\text{kJ/kmol}$]
- Dulong's formula (coal): $Q_h = 33{,}820\,C + 144{,}212(H - O/8) + 9{,}304\,S$ [$\text{kJ/kg}$]
- ASME formula (petroleum): $Q_h = 41{,}130 + 139.6({}^\circ\text{API})$ [$\text{kJ/kg}$]
- Bureau of Standards (petroleum): $Q_h = 51{,}716 - 8{,}793.8(\text{SG})^2$ [$\text{kJ/kg}$]

### First-Law Energy Balances (Per kmol Fuel)
- Steady-flow general: $Q - W = \sum N_p\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p - \sum N_r\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r$ [$\text{kJ/kmol}$]
- Steady-flow using $\bar{h}_C^\circ$ (complete combustion only): $Q - W = \bar{h}_C^\circ + \sum N_p(\bar{h} - \bar{h}^\circ)_p - \sum N_r(\bar{h} - \bar{h}^\circ)_r$
- Steady-flow combustor ($W = 0$): $Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}}$ [$\text{kJ/kmol}$]; $\dot{Q}_{\text{out}} = \dot{m}_{\text{fuel}}(Q_{\text{out}}/M_{\text{fuel}})$ [$\text{kW}$]
- Closed reacting system: $Q - W = \sum N_p\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_p - \sum N_r\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_r$ (replace $P\bar{v} = R_u T$ for ideal gases; drop for solids/liquids)
- Rigid-vessel final pressure: $P_2 = P_1 (N_{p,\text{gas}}/N_{r,\text{gas}})(T_2/T_1)$

### Adiabatic Flame Temperature and Second Law
- Steady-flow $T_{\text{ad}}$: $\sum N_p\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p = \sum N_r\left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r$
- Constant-volume $T_{\text{ad},v}$: $U_{\text{prod}}(T_{\text{ad},v}) = U_{\text{react}}$
- Ideal-gas mixture absolute entropy: $\bar{s}_i(T, P_i) = \bar{s}_i^\circ(T, P_0) - R_u \ln(y_i P_m / P_0)$ [$\text{kJ/kmol}\cdot\text{K}$]
- Entropy balance: $S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}} - \sum Q_k / T_k \ge 0$ [$\text{kJ/kmol}\cdot\text{K}$]
- Exergy destruction: $X_{\text{destroyed}} = T_0 S_{\text{gen}}$ [$\text{kJ/kmol}$]
- Reversible work ($T = T_0 = 25\ ^\circ\text{C}$, pure species at $1\ \text{atm}$): $W_{\text{rev}} = \sum N_r \bar{g}_{f,r}^\circ - \sum N_p \bar{g}_{f,p}^\circ$ [$\text{kJ/kmol}$]

**Constants:** $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$ ($1.986\ \text{Btu/lbmol}\cdot\text{R}$); $P_0 = 1\ \text{atm} = 101.325\ \text{kPa}$; $T_0 = 298.15\ \text{K}$ ($25\ ^\circ\text{C}$).

## Appendix B. Board traps

1. **Wrong phase for $\text{H}_2\text{O}$ in $\bar{h}_f^\circ$:** Using $-285{,}830\ \text{kJ/kmol}$ (liquid) in a $1500\ \text{K}$ furnace or $T_{\text{ad}}$ problem adds $44{,}010\ \text{kJ/kmol}$ of phantom heat per mole of water. At flame and exhaust temperatures above the dew point, water is always vapor ($-241{,}820\ \text{kJ/kmol}$).
2. **Wrong phase for liquid fuels:** Using gaseous octane ($-208{,}450\ \text{kJ/kmol}$) when liquid octane ($-249{,}950\ \text{kJ/kmol}$) is specified overestimates heat release by $41{,}500\ \text{kJ/kmol}$ ($363\ \text{kJ/kg}$).
3. **Forgetting to subtract $\bar{h}^\circ$ ($298\ \text{K}$) from ideal-gas table $\bar{h}(T)$:** Tables A-18 to A-23 are referenced to $0\ \text{K}$, not $298\ \text{K}$. Leaving out $-\bar{h}_{298}$ adds $\sim 8{,}669\ \text{kJ/kmol}$ to every mole of $\text{N}_2$ and wrecks the balance.
4. **Sign flip between $\bar{h}_C$ and $Q_{\text{out}}$:** Enthalpy of combustion is **negative** ($\bar{h}_C = H_{\text{prod}} - H_{\text{react}} < 0$), whereas heating value and $Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}}$ are **positive**. Mixing the two conventions flips the sign of sensible terms.
5. **Using $\bar{h}_C^\circ$ when $\text{CO}$ is present:** Incomplete combustion invalidates Eq. 15-12; you must sum $\bar{h}_f^\circ$ for $\text{CO}_2$ and $\text{CO}$ separately.
6. **Dropping $-R_u T_1$ in closed-system combustion at $25\ ^\circ\text{C}$:** At $298\ \text{K}$, $(\bar{h} - \bar{h}^\circ)_r = 0$, but $P\bar{v} = R_u T_1 = 2{,}479\ \text{kJ/kmol}$ still applies to every gaseous reactant.
7. **Applying $-R_u T$ to liquid or solid fuels in a bomb:** Only ideal gases use $P\bar{v} = R_u T$; for liquid octane or solid coal, $P\bar{v}$ is negligible.
8. **Constant-$c_p$ shortcut for $T_{\text{ad}}$:** Using room-temperature or stack-temperature $c_p \approx 1.1\ \text{kJ/kg}\cdot\text{K}$ overpredicts $T_{\text{ad}}$ by $400\text{–}500\ \text{K}$ because $c_p$ of $\text{CO}_2$ and $\text{H}_2\text{O}$ climbs sharply above $1000\ \text{K}$.
9. **Assuming $T_{\text{ad}}$ is a fixed fuel property:** $T_{\text{ad}}$ shifts strongly with excess air, incomplete combustion, air preheating, and constant-volume vs. constant-pressure operation.
10. **Omitting $-R_u \ln(y_i P_m / P_0)$ in entropy calculations:** Tabulated $\bar{s}^\circ(T)$ applies to pure gas at $1\ \text{atm}$. Because each component in air or flue gas has $y_i < 1$, $-R_u \ln y_i$ is always positive and large.
11. **Premixed vs. separate fuel-air inlets in Second-Law problems:** If fuel and air enter separately, $y_{\text{fuel}} = 1$ (no fuel mixing entropy in $S_{\text{react}}$); if they enter premixed, $y_{\text{fuel}} < 1$, which raises $S_{\text{react}}$ and lowers $S_{\text{gen}}$.
12. **HHV vs. LHV basis in plant efficiency:** Philippine boiler board problems charge fuel on **HHV** unless stated otherwise; gas turbines and IC engines often quote **LHV** efficiency, which is numerically higher for the same fuel consumption.

## Appendix C. Source index

### Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015)

| Pages | Topic / Example | Where used in this pack |
|---|---|---|
| pp. 770-773 | §15-3 Chemical energy, standard reference state, $\bar{h}_f^\circ$, $\bar{h}_C$, HHV/LHV | Sections 1 and 2 |
| p. 774 | Example 15-5 (enthalpy of combustion of liquid octane) | Worked Example 1 |
| pp. 775-776 | §15-4 First-law analysis of steady-flow and closed reacting systems | Sections 3 and 4 |
| pp. 777-778 | Example 15-6 (steady-flow incomplete combustion of liquid propane) | Worked Example 2 |
| pp. 778-779 | Example 15-7 (constant-volume bomb combustion of methane) | Worked Example 3 (SI equivalent) |
| pp. 780-782 | §15-5 Adiabatic flame temperature; Example 15-8 (liquid octane) | Section 5, Worked Examples 4 and 5 |
| pp. 782-788 | §§15-6 and 15-7 Entropy change, reversible work, Examples 15-9 and 15-10 | Section 6, Worked Example 6 |
| pp. 788-792 | Example 15-11 (isothermal combustion with condensation), summary | Cross-referenced in Section 3 |
| pp. 930-939 | Tables A-18 to A-23 (ideal-gas properties), A-26 ($\bar{h}_f^\circ, \bar{g}_f^\circ, \bar{s}^\circ$), A-27 (fuels) | Tables and all Worked Examples |

### PIPE Reviewer, Day 5 Lesson: *Fuels and Combustion*

| Pages | Topic | Where used in this pack |
|---|---|---|
| pp. 70-79 | Fuel classes, stoichiometry, proximate/ultimate analysis, API/SG | Covered in [[Fuels and Their Properties]] and [[Combustion and Flue Gas Analysis]] |
| pp. 80-81 | HHV, LHV, Dulong, ASME, Bureau of Standards, hydrocarbon formulas | Section 2.2, Appendix A |
| pp. 82-88 | Solid and hydrocarbon air-fuel ratios, equivalence ratio | Cross-referenced in Section 5 |

### Figure index

| File (`.webp` in `Images/`) | Section | Basis / Source |
|---|---|---|
| `thermochem-01-bond-energy-reference.webp` | Section 1 | Redrawn from Çengel 8e, Figs. 15-17 and 15-20 |
| `thermochem-02-hhv-lhv-energy-diagram.webp` | Section 2 | Computed from Çengel 8e, Table A-26 (octane enthalpy levels) |
| `thermochem-03-steady-flow-energy-balance.webp` | Section 3 | Redrawn from Çengel 8e, Fig. 15-22 (Example 15-6) |
| `thermochem-04-closed-vs-open-combustion.webp` | Section 4 | Redrawn from Çengel 8e, Figs. 15-21 and 15-23 |
| `thermochem-05-adiabatic-flame-temp-octane.webp` | Section 5 | Computed from Çengel 8e, Tables A-18 to A-23 and A-26 |
| `thermochem-06-exergy-destruction-combustion.webp` | Section 6 | Computed from Çengel 8e, Example 15-10 and Tables A-18 to A-26 |

[^hfg-water]: At $25\ ^\circ\text{C}$, the steam table (Çengel Table A-4) gives $h_{fg} = 2441.7\ \text{kJ/kg}$ ($43{,}987\ \text{kJ/kmol}$), while $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ - \bar{h}_{f,\text{H}_2\text{O}(\ell)}^\circ = 44{,}010\ \text{kJ/kmol}$ ($2443.0\ \text{kJ/kg}$). Philippine board reviewers round this to $2442\ \text{kJ/kg}$ (PIPE Day 5, p. 80) or $2442.3\ \text{kJ/kg}$ (Agulan L4.0 PS, p. 5). The $0.05\%$ spread does not affect 3-significant-figure answers.
[^bomb-cv]: Strictly, a rigid bomb calorimeter measures constant-volume heating value $\text{HHV}_v = -\Delta U_R$, whereas steady-flow heating value is $\text{HHV}_p = -\Delta H_R = \text{HHV}_v - \Delta n_{\text{gas}} R_u T$. Because $\Delta n_{\text{gas}} R_u T$ is typically under $0.3\%$ of HHV for solid and liquid fuels, practical engineering tests treat bomb calorimeter readings directly as HHV.
[^ex15-6-af]: Çengel & Boles 8th ed. (p. 777, Example 15-6) contains a typographical error printing $\text{AF} = 25.53\ \text{kg air/kg fuel}$ on the result line, then immediately uses the correct value $23.53\ \text{kg air/kg fuel}$ on the next line to obtain $\dot{m}_{\text{air}} = 1.18\ \text{kg/min}$.
[^ex15-8c]: Çengel & Boles 8th ed. (p. 782, Example 15-8c) prints $T_{\text{prod}} = 2236\ \text{K}$ for $90\%$ theoretical air without showing the bracketing rows. Direct evaluation of $5.5\bar{h}_{\text{CO}_2} + 2.5\bar{h}_{\text{CO}} + 9\bar{h}_{\text{H}_2\text{O}} + 42.3\bar{h}_{\text{N}_2} = 4{,}896{,}124\ \text{kJ}$ against Çengel's own Tables A-18, A-20, A-21, and A-23 gives $4{,}808{,}369\ \text{kJ}$ at $2250\ \text{K}$ and $4{,}930{,}441\ \text{kJ}$ at $2300\ \text{K}$, which interpolates to **$2286\ \text{K}$**.
