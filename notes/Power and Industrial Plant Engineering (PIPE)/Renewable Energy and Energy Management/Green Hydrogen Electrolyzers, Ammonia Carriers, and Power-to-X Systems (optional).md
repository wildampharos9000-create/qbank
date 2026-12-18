---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Green Hydrogen Electrolyzers, Ammonia Carriers, and Power-to-X Systems (optional)"
subtopic:
  - "Water Electrolysis & Electrolyzers"
  - "Green Ammonia & Hydrogen Carriers"
  - "Power-to-X Synthetic Fuels"
semester: "3rd Year - 2nd Semester"
board-subject: PIPE
status: unread
concepts:
  - Temperature and pressure dependence of reversible and thermoneutral water-splitting voltages (Nernst equation)
  - Electrolyzer polarization curve (activation, ohmic, and concentration overpotentials), Faraday efficiency, and stack waste heat
  - Alkaline (AEL), PEM, Anion Exchange Membrane (AEM), and Solid Oxide (SOEC) electrolyzer hardware and operating envelopes
  - Electrolyzer Balance-of-Plant (BoP): rectifiers, RO/EDI demineralized water, DeOxo gas purification, and part-load H2-in-O2 crossover limits
  - Real-gas multistage intercooled hydrogen compression (compressibility factor Z > 1) and cryogenic liquefaction (ortho-para heat)
  - Hydrogen carrier gravimetric and volumetric trade-offs (compressed gas, LH2, liquid NH3, LOHC, e-methanol)
  - Electric Haber-Bosch green ammonia synthesis stoichiometry, ASU/PSA nitrogen separation, and loop energy balance
  - Endothermic ammonia cracking, PSA purification, direct ammonia co-firing, combustion kinetics, and toxicity/NOx controls
  - Carbon-based Power-to-X pathways: Sabatier e-methane, e-methanol, and rWGS + Fischer-Tropsch e-SAF
  - Point-source amine CO2 capture versus Direct Air Capture (DAC) energy penalties
  - Levelized Cost of Hydrogen (LCOH), capacity-factor versus electricity-price optimization, and Philippine DOE hydrogen policy (DC2024-01-0001)
sources:
  - "IRENA (2020), Green Hydrogen Cost Reduction: Scaling up Electrolysers to Meet the 1.5°C Climate Goal"
  - "IRENA & AEA (2022), Innovation Outlook: Renewable Ammonia"
  - "IEA (2023/2024), Global Hydrogen Review & The Future of Hydrogen"
  - "Smolinka, T. & Garche, J. (eds.), Electrochemical Power Sources: Fundamentals, Systems, and Applications - Hydrogen Production by Water Electrolysis (Elsevier, 2022)"
  - "Huggins, R. A., Energy Storage: Fundamentals, Materials and Applications (2nd ed.), Ch. 14"
  - "Masters, G. M., Renewable and Efficient Electric Power Systems (2nd ed.), Ch. 9"
  - "ISO 14687:2019 (Hydrogen Fuel Quality), ASME B31.12 (Hydrogen Piping and Pipelines), NFPA 2"
  - "Philippine DOE Department Circular No. DC2024-01-0001 & DC2026-07-0016 (National Hydrogen Policy, Framework, Roadmap, and Guidelines)"
tags:
  - green-hydrogen
  - electrolyzers
  - green-ammonia
  - power-to-x
  - e-fuels
  - lcoh
  - renewable-energy-and-energy-management
  - optional-topic
  - reading-pack
needs:
  - "[[Energy storage & grid integration]]"
---

# Green Hydrogen Electrolyzers, Ammonia Carriers, and Power-to-X Systems (optional)

> [!abstract] Overview
> - **Section 1** extends the water-splitting fundamentals from [[Energy storage & grid integration]] into cell-level electrochemistry: Nernst temperature and pressure shifts, polarization overpotentials, Faraday efficiency, stack sizing, and cooling loads (Worked Example 1).
> - **Section 2** compares Alkaline (AEL), PEM, AEM, and Solid Oxide (SOEC) electrolyzer hardware, details Balance-of-Plant subsystems (rectifiers, water treatment, gas drying), and derives part-load turndown limits from $\text{H}_2$-in-$\text{O}_2$ crossover safety (Worked Example 2).
> - **Section 3** evaluates hydrogen conditioning and long-distance transport carriers, contrasting multistage real-gas compression ($Z > 1$) against cryogenic liquefaction and chemical storage density (Worked Example 3).
> - **Section 4** develops the electric Haber-Bosch green ammonia plant mass-energy balance, cryogenic storage, endothermic cracking for hydrogen recovery, direct ammonia combustion in turbines and boilers, and toxicity/$\text{NO}_x$ controls (Worked Example 4).
> - **Section 5** examines carbon-based Power-to-X synthesis (Sabatier e-methane, e-methanol, and rWGS plus Fischer-Tropsch e-SAF) alongside point-source versus Direct Air Capture $\text{CO}_2$ energy penalties (Worked Example 5).
> - **Section 6** formulates the Levelized Cost of Hydrogen (LCOH), maps the capacity-factor versus electricity-price trade-off, and situates Power-to-X within the Philippine DOE hydrogen framework (Worked Example 6).
> - **Section 7, Solving Guide, and Appendices** provide seven folded self-checks, a 3-minute board solving guide, a consolidated formula sheet, twelve board traps, and the source and figure index.

**Sources.** Electrolyzer electrochemistry, polarization modeling, and stack hardware follow Tom Smolinka and Jurgen Garche (eds.), *Electrochemical Power Sources: Hydrogen Production by Water Electrolysis* (cited as *Smolinka & Garche*), Robert A. Huggins, *Energy Storage: Fundamentals, Materials and Applications* (2nd ed., cited as *Huggins*), and Gilbert M. Masters, *Renewable and Efficient Electric Power Systems* (2nd ed., cited as *Masters*). Industrial plant benchmarks, green ammonia synthesis, and Power-to-X techno-economics follow *IRENA (2020), Green Hydrogen Cost Reduction*, *IRENA & AEA (2022), Innovation Outlook: Renewable Ammonia*, and *IEA Global Hydrogen Review*. Piping, purity, and local policy rules follow *ISO 14687:2019*, *ASME B31.12*, *NFPA 2*, and Philippine Department of Energy *DC2024-01-0001* (amended by *DC2026-07-0016*).

**How to read this pack.** Sections 1 and 2 focus on the electrolyzer plant itself, from cell overpotentials to Balance-of-Plant utilities. Sections 3 through 5 follow the hydrogen molecule downstream into compression, liquefaction, green ammonia synthesis, and synthetic carbon fuels. Section 6 pulls the engineering metrics into capital and operating cost equations. Work through the six examples in order, because stack SEC, stoichiometric mass ratios, and heating-value consistency carry across every section.

**Assumed background.** Reversible voltage ($E^\circ_{\text{rev}} = 1.229\text{ V}$), thermoneutral voltage ($E^\circ_{\text{tn}} = 1.481\text{ V}$), hydrogen heating values ($\text{LHV} = 120.0\text{ MJ/kg} = 33.33\text{ kWh/kg}$; $\text{HHV} = 141.8\text{ MJ/kg} = 39.39\text{ kWh/kg}$), Specific Energy Consumption ($\text{SEC}$), and the baseline Power-to-$\text{H}_2$-to-Power round-trip efficiency ($28\%\text{--}42\%$) are established in [[Energy storage & grid integration]]. Faraday's constant ($F = 96{,}485\text{ C/mol }e^-$) and half-cell polarity come from [[Electrochemistry and Corrosion]]; gas compression and real-gas compressibility connect to [[Thermodynamics 2]]; and capital recovery discounting connects to [[Power Plant Economics]].

## 1. Water electrolysis electrochemistry and polarization physics

A utility-scale water electrolyzer stack resembles a heavy steel filter press bolted together by tie-rods on a steel skid. Inside the stack, hundreds of thin electrochemical cells sit in electrical series between two copper busbars fed by a high-current DC rectifier. Each cell sandwiches a separator or solid polymer membrane between two porous catalyst-coated electrodes and stamped metallic bipolar plates that distribute deionized water while sweeping away evolved $\text{H}_2$ and $\text{O}_2$ gas bubbles. Without active cooling and strict membrane hydration, local current hot spots thin the membrane, let hydrogen cross into the oxygen stream, and force an emergency plant trip *(Smolinka & Garche Ch. 2, 4)*.

### 1.1 Temperature and pressure effects on thermodynamic voltages

Section 4 of [[Energy storage & grid integration]] defined the standard $25\ ^\circ\text{C}$, $1\text{ bar}$ water-splitting potentials: $E^\circ_{\text{rev}} = \Delta G^\circ / (2F) = 1.229\text{ V}$ and $E^\circ_{\text{tn}} = \Delta H^\circ / (2F) = 1.481\text{ V}$. Because the total enthalpy change splits into electrical work ($\Delta G$) and thermal energy ($T\Delta S$) via $\Delta H(T) = \Delta G(T) + T\Delta S(T)$, raising the operating temperature alters the balance between electricity and heat *(Smolinka & Garche Ch. 2; Huggins Ch. 14)*:

- **Liquid-water regime ($25\ ^\circ\text{C}$ to $100\ ^\circ\text{C}$):** Because $\Delta S > 0$ for splitting liquid water into gas, $\Delta G(T)$ falls steadily with temperature while $\Delta H(T)$ barely moves. At $80\ ^\circ\text{C}$ ($1\text{ bar}$), $E_{\text{rev}} \approx 1.184\text{ V}$ and $E_{\text{tn}} \approx 1.473\text{ V}$.
- **Vaporization step ($100\ ^\circ\text{C}$):** Supplying steam instead of liquid water avoids the latent heat of vaporization ($h_{fg} \approx 40.66\text{ kJ/mol}$). This drops $E_{\text{tn}}$ sharply from $\sim 1.47\text{ V}$ to $\sim 1.253\text{ V}$.
- **High-temperature steam regime ($700\ ^\circ\text{C}$ to $850\ ^\circ\text{C}$):** In a Solid Oxide Electrolyzer Cell (SOEC), thermal energy $T\Delta S$ supplies up to $25\%\text{--}30\%$ of the reaction enthalpy. As a result, $E_{\text{rev}}$ falls to $\sim 0.95\text{--}1.00\text{ V}$ and $E_{\text{tn}}$ sits near $1.28\text{--}1.30\text{ V}$.

Operating at elevated gas pressure ($p_{\text{H}_2}$, $p_{\text{O}_2}$) raises the reversible voltage according to the **Nernst equation** *(Smolinka & Garche Ch. 2)*:

$$E_{\text{rev}}(T,p) = E_{\text{rev}}(T,p_0) + \frac{R_u T}{2F} \ln\left[\left(\frac{p_{\text{H}_2}}{p_0}\right)\left(\frac{p_{\text{O}_2}}{p_0}\right)^{1/2}\right]$$

where $R_u = 8.3145\text{ J/mol}\cdot\text{K}$ and $p_0 = 1\text{ bar}$. Raising balanced cell pressure from $1\text{ bar}$ to $30\text{ bar}$ at $80\ ^\circ\text{C}$ increases $E_{\text{rev}}$ by only $\sim 0.078\text{ V}$, which is smaller than the mechanical work saved by eliminating the first stage of downstream mechanical compression.

![[re-gh2-01-electrolyzer-polarization-and-thermodynamics.webp|540]]
*Thermodynamic reversible ($E_{\text{rev}}$) and thermoneutral ($E_{\text{tn}}$) voltages as a function of temperature at 1 bar (left), and representative cell polarization curves comparing AEL, PEM, and SOEC stacks with Worked Example 1 marked (right).*

> [!tip] Quick fact
> **Electrochemical compression advantage:** Pressurizing water liquid feed with a small centrifugal pump takes negligible shaft work compared with compressing gaseous $\text{H}_2$. Running a PEM stack at $30\text{ bar}$ costs $\sim 0.08\text{ V}$ ($\approx 2.1\text{ kWh/kg H}_2$ theoretical Nernst penalty, partly offset by smaller gas bubbles reducing ohmic resistance) while delivering dry gas straight to $30\text{ bar}$ storage or the second stage of a compressor.

### 1.2 Polarization overpotentials and stack waste heat

When current density $j = I / A_{\text{cell}}$ ($\text{A/cm}^2$) flows through a cell, irreversible losses push the actual cell voltage $V_{\text{cell}}$ above $E_{\text{rev}}$ *(Smolinka & Garche Ch. 2)*:

$$V_{\text{cell}}(j) = E_{\text{rev}}(T,p) + \eta_{\text{act}}(j) + \eta_{\text{ohm}}(j) + \eta_{\text{conc}}(j)$$

> [!info] Electrolyzer overpotentials
> - **Activation overpotential ($\eta_{\text{act}}$):** The kinetic voltage barrier required to drive electron transfer at the anode (Oxygen Evolution Reaction, OER, which is sluggish and dominates $\eta_{\text{act}}$) and cathode (Hydrogen Evolution Reaction, HER). At moderate-to-high current densities it follows the Tafel relation $\eta_{\text{act}} = a + b\ln(j/j_0)$.
> - **Ohmic overpotential ($\eta_{\text{ohm}}$):** Linear resistive drop across the electrolyte membrane, catalyst layers, bipolar plates, and contact interfaces: $\eta_{\text{ohm}} = j \cdot R_{\text{ohm}}$, where $R_{\text{ohm}}$ is the Area-Specific Resistance (ASR, in $\Omega\cdot\text{cm}^2$).
> - **Concentration overpotential ($\eta_{\text{conc}}$):** Mass-transport loss at high current density when gas bubbles blanket catalyst pores and starve the electrode of fresh liquid water.
>
> *(Smolinka & Garche Ch. 2; Huggins Ch. 14)*

Every mole of $\text{H}_2$ ($M_{\text{H}_2} = 2.016\text{ g/mol}$) requires $n = 2\text{ mol }e^-$. Across a series stack of $N_{\text{cell}}$ cells carrying current $I$ ($\text{A}$), the hydrogen mass production rate follows Faraday's law scaled by the **Faraday (current) efficiency** $\eta_F$ (typically $96\%\text{--}99.5\%$ at rated load; losses arise from shunt currents in alkaline manifolds and dissolved gas permeation):

$$\dot{m}_{\text{H}_2} = \eta_F \frac{N_{\text{cell}}\, I\, M_{\text{H}_2}}{2 F} \qquad (\text{g/s}, \text{ multiply by } 3.6 \text{ for kg/h})$$

Three distinct efficiency definitions govern stack design:
- **Voltage efficiency (HHV/thermoneutral basis):** $\eta_V = E_{\text{tn}} / V_{\text{cell}}$.
- **Stack DC Specific Energy Consumption:** $\text{SEC}_{\text{stack}} = P_{\text{stack}} / \dot{m}_{\text{H}_2}$, where $P_{\text{stack}} = N_{\text{cell}} V_{\text{cell}} I$.
- **System AC Specific Energy Consumption:** $\text{SEC}_{\text{sys}} = P_{\text{AC}} / \dot{m}_{\text{H}_2} = \text{SEC}_{\text{stack}} / \eta_{\text{BoP}}$, accounting for rectifier conversion losses ($\sim 3\%\text{--}5\%$) and auxiliary pumps, blowers, and dryers ($\sim 3\%\text{--}5\%$).

Because the thermoneutral voltage $E_{\text{tn}}$ represents the exact enthalpy required for isothermal water splitting, any operating voltage above $E_{\text{tn}}$ rejects waste heat that the stack cooling loop must remove continuously:

$$\dot{Q}_{\text{cool}} = N_{\text{cell}}\, I\, (V_{\text{cell}} - E_{\text{tn}})$$

> [!tip] Quick fact
> **Endothermic vs. exothermic operation:** Low-temperature AEL and PEM stacks always operate above $E_{\text{tn}} \approx 1.48\text{ V}$ (typically $1.75\text{--}2.05\text{ V}$), so they are net **heat generators** requiring cooling towers or heat recovery. High-temperature SOEC stacks can run right at $E_{\text{tn}} \approx 1.29\text{ V}$ (thermoneutral mode) or slightly below it (endothermic mode) when fed waste heat from industrial or nuclear steam.

> [!example] Worked Example 1. PEM Electrolyzer Stack Sizing, Polarization Voltage, and Cooling Load
> *(Engineering design example aligned to Smolinka & Garche Ch. 2, 4 and [[Energy storage & grid integration]])*
>
> A $2.0\text{ MW}$ (DC) PEM electrolyzer stack operates at $80\ ^\circ\text{C}$ and $1\text{ bar}$ equivalent reference potential ($E_{\text{rev}} = 1.184\text{ V}$, $E_{\text{tn}} = 1.473\text{ V}$) at a rated current density of $j = 2.0\text{ A/cm}^2$. Each cell has an active area $A_{\text{cell}} = 1{,}000\text{ cm}^2$, activation overpotential $\eta_{\text{act}} = 0.285\text{ V}$, area-specific ohmic resistance $R_{\text{ohm}} = 0.165\ \Omega\cdot\text{cm}^2$, and concentration overpotential $\eta_{\text{conc}} = 0.046\text{ V}$. Assume Faraday efficiency $\eta_F = 98.5\%$ and combined rectifier plus Balance-of-Plant efficiency $\eta_{\text{BoP}} = 92.0\%$. Determine (a) the operating cell voltage $V_{\text{cell}}$ and required cell count $N_{\text{cell}}$, (b) hydrogen production rate ($\text{kg/h}$), stack DC SEC, system AC SEC, and system LHV efficiency, and (c) stack cooling load ($\text{kW}_{\text{th}}$) and stoichiometric demineralized water feed rate ($\text{kg/h}$).
>
> **Basis:** $F = 96{,}485\text{ C/mol }e^-$; $M_{\text{H}_2} = 2.016\text{ g/mol}$; $M_{\text{H}_2\text{O}} = 18.015\text{ g/mol}$; $\text{LHV}_{\text{H}_2} = 33.33\text{ kWh/kg}$; $\text{HHV}_{\text{H}_2} = 39.39\text{ kWh/kg}$.
>
> **Step 1. Compute cell current, ohmic drop, cell voltage, and cell count (Part a).**
> $$I = j \cdot A_{\text{cell}} = (2.0\text{ A/cm}^2)(1{,}000\text{ cm}^2) = 2{,}000\text{ A}$$
> $$\eta_{\text{ohm}} = j \cdot R_{\text{ohm}} = (2.0\text{ A/cm}^2)(0.165\ \Omega\cdot\text{cm}^2) = 0.330\text{ V}$$
> $$V_{\text{cell}} = E_{\text{rev}} + \eta_{\text{act}} + \eta_{\text{ohm}} + \eta_{\text{conc}} = 1.184 + 0.285 + 0.330 + 0.046 = 1.845\text{ V}$$
> $$P_{\text{cell}} = V_{\text{cell}} \cdot I = (1.845\text{ V})(2{,}000\text{ A}) = 3{,}690\text{ W} = 3.690\text{ kW/cell}$$
> $$N_{\text{cell}} = \text{round}\left(\frac{2{,}000\text{ kW}}{3.690\text{ kW/cell}}\right) = 542\text{ cells}$$
> $$V_{\text{stack}} = (542)(1.845\text{ V}) = 999.99\text{ V DC}, \qquad P_{\text{stack}} = (542)(3.690\text{ kW}) = 1{,}999.98\text{ kW DC}$$
>
> **Step 2. Compute hydrogen mass flow rate, SEC, and system efficiency (Part b).**
> $$\dot{m}_{\text{H}_2} = \eta_F \frac{N_{\text{cell}}\,I\,M_{\text{H}_2}}{2 F} = (0.985)\frac{(542)(2{,}000\text{ A})(2.016\text{ g/mol})}{2(96{,}485\text{ C/mol})} = 11.155\text{ g/s}$$
> $$\dot{m}_{\text{H}_2} = (11.155\text{ g/s})(3.6\text{ kg}\cdot\text{s/g}\cdot\text{h}) = 40.16\text{ kg/h}$$
> $$\text{SEC}_{\text{stack}} = \frac{P_{\text{stack}}}{\dot{m}_{\text{H}_2}} = \frac{1{,}999.98\text{ kW}}{40.16\text{ kg/h}} = 49.80\text{ kWh}_{\text{DC}}\text{/kg H}_2$$
> $$P_{\text{AC}} = \frac{P_{\text{stack}}}{\eta_{\text{BoP}}} = \frac{1{,}999.98\text{ kW}}{0.920} = 2{,}173.89\text{ kW AC}$$
> $$\text{SEC}_{\text{sys}} = \frac{P_{\text{AC}}}{\dot{m}_{\text{H}_2}} = \frac{2{,}173.89\text{ kW}}{40.16\text{ kg/h}} = 54.13\text{ kWh}_{\text{AC}}\text{/kg H}_2$$
> $$\eta_{\text{sys,LHV}} = \frac{\text{LHV}_{\text{H}_2}}{\text{SEC}_{\text{sys}}} = \frac{33.33\text{ kWh/kg}}{54.13\text{ kWh/kg}} = 0.6157 = 61.57\%$$
> (Check: stack voltage efficiency $\eta_V = 1.473 / 1.845 = 79.84\%$; stack HHV efficiency $= 39.39 / 49.80 = 79.09\%$.)
>
> **Step 3. Compute stack cooling load and stoichiometric water feed (Part c).**
> $$\dot{Q}_{\text{cool}} = \frac{N_{\text{cell}}\,I\,(V_{\text{cell}} - E_{\text{tn}})}{1{,}000} = \frac{(542)(2{,}000\text{ A})(1.845\text{ V} - 1.473\text{ V})}{1{,}000} = 403.25\text{ kW}_{\text{th}}$$
> $$\dot{m}_{\text{H}_2\text{O,stoich}} = \dot{m}_{\text{H}_2}\left(\frac{M_{\text{H}_2\text{O}}}{M_{\text{H}_2}}\right) = (40.16\text{ kg/h})\left(\frac{18.015}{2.016}\right) = 358.85\text{ kg/h}$$
>
> > [!success] Answer
> > (a) $V_{\text{cell}} = 1.845\text{ V}$, $N_{\text{cell}} = 542\text{ cells}$ ($1{,}000\text{ V DC}$ stack); (b) $\dot{m}_{\text{H}_2} = 40.16\text{ kg/h}$, $\text{SEC}_{\text{stack}} = 49.80\text{ kWh}_{\text{DC}}\text{/kg}$, $\text{SEC}_{\text{sys}} = 54.13\text{ kWh}_{\text{AC}}\text{/kg}$, $\eta_{\text{sys,LHV}} = 61.57\%$; (c) $\dot{Q}_{\text{cool}} = 403.3\text{ kW}_{\text{th}}$, stoichiometric water feed $358.9\text{ kg/h}$.

## 2. Electrolyzer hardware and balance-of-plant

Walking into a 20 MW green hydrogen facility reveals that the electrolyzer stacks occupy only a fraction of the building floor. Surrounding them stand medium-voltage step-down transformers, liquid-cooled AC-to-DC rectifiers, reverse-osmosis water skids, tall stainless-steel gas-liquid separator vessels, catalytic deoxidizers, twin-tower desiccant dryers, and outdoor cooling towers. Selecting the electrolyzer technology dictates not only stack capital cost, but also how tightly the plant can follow variable solar or wind output *(IRENA 2020, Ch. 2; Smolinka & Garche Ch. 3–6)*.

### 2.1 Four electrolyzer architectures compared

| Parameter | Alkaline (AEL) | PEM | Anion Exchange Membrane (AEM) | Solid Oxide (SOEC) |
|---|---|---|---|---|
| **Electrolyte / Separator** | $25\%\text{--}30\%$ aqueous $\text{KOH}$ + porous Zirfon diaphragm | Solid perfluorosulfonic acid polymer (Nafion) | Solid quaternary-ammonium polymer membrane | Dense yttria-stabilized zirconia (YSZ) ceramic |
| **Charge carrier** | $\text{OH}^-$ (cathode $\to$ anode) | $\text{H}^+$ (anode $\to$ cathode) | $\text{OH}^-$ (cathode $\to$ anode) | $\text{O}^{2-}$ (cathode $\to$ anode) |
| **Operating temperature** | $60\text{--}80\ ^\circ\text{C}$ | $50\text{--}80\ ^\circ\text{C}$ | $50\text{--}70\ ^\circ\text{C}$ | $700\text{--}850\ ^\circ\text{C}$ |
| **Operating pressure** | $1\text{--}30\text{ bar}$ | $20\text{--}50\text{ bar}$ (differential) | $10\text{--}35\text{ bar}$ | $1\text{--}10\text{ bar}$ |
| **Nominal current density** | $0.2\text{--}0.8\text{ A/cm}^2$ | $1.0\text{--}2.5\text{ A/cm}^2$ | $0.5\text{--}1.5\text{ A/cm}^2$ | $0.5\text{--}1.2\text{ A/cm}^2$ |
| **System AC SEC ($\text{kWh/kg H}_2$)** | $50\text{--}56$ | $50\text{--}58$ | $52\text{--}60$ (emerging) | $38\text{--}45$ (electrical + external steam) |
| **Minimum turndown load** | $15\%\text{--}25\%$ | $5\%\text{--}10\%$ | $10\%\text{--}20\%$ | $10\%\text{--}20\%$ (hot standby) |
| **Cold start / Warm ramp** | $30\text{--}60\text{ min}$ / minutes | $5\text{--}15\text{ min}$ / seconds | $10\text{--}20\text{ min}$ / seconds | Hours / thermal-shock limited |
| **Stack lifetime** | $60{,}000\text{--}90{,}000\text{ h}$ | $50{,}000\text{--}80{,}000\text{ h}$ | $15{,}000\text{--}35{,}000\text{ h}$ | $20{,}000\text{--}40{,}000\text{ h}$ |
| **Catalyst / Critical metals** | Raney Ni, stainless steel (no PGM) | Ir / $\text{IrO}_2$ anode, Pt cathode, Ti plates | Non-PGM Ni-Fe / Ni-Mo | Ni-YSZ cermet, LSM/LSCF perovskite |

Why each architecture occupies a specific engineering niche *(IRENA 2020, pp. 26–35)*:
- **Alkaline (AEL)** uses cheap nickel-plated steel electrodes and zero platinum-group metals (PGMs). That gives it the lowest stack capital cost and longest operating track record. Its large liquid $\text{KOH}$ inventory creates thermal inertia and requires careful pressure balancing across the porous diaphragm.
- **PEM** runs at $3\times$ to $5\times$ higher current density than AEL, shrinking stack footprint and allowing rapid second-scale load following for solar PV and wind. Its acidic polymer membrane demands corrosion-resistant titanium bipolar plates and **iridium** anode catalyst; global iridium supply ($\sim 7\text{--}9\text{ t/yr}$) is a primary manufacturing bottleneck for multi-hundred-GW PEM scaling *(IRENA 2020, p. 11)*.
- **AEM** combines PEM's compact solid-membrane architecture with AEL's alkaline environment so non-precious nickel-iron catalysts replace iridium and titanium, though membrane chemical durability remains under active development.
- **SOEC** slashes electrical SEC to $38\text{--}45\text{ kWh/kg}$ by replacing electrical work with industrial waste steam or nuclear process heat, and can also run in reverse as a Solid Oxide Fuel Cell (SOFC) or co-electrolyze $\text{H}_2\text{O} + \text{CO}_2$ directly into syngas ($\text{H}_2 + \text{CO}$).

![[re-gh2-02-electrolyzer-architectures-and-bop.webp|540]]
*Charge-carrier transport directions across AEL, PEM, and SOEC cells (left), and part-load anode $\text{H}_2$-in-$\text{O}_2$ crossover concentration alongside system AC SEC versus load fraction (right).*

### 2.2 Balance-of-Plant (BoP) subsystems

At utility scale ($>10\text{ MW}$), the electrolyzer stack accounts for roughly $35\%\text{--}45\%$ of total plant Capex; the remaining $55\%\text{--}65\%$ lies in Balance-of-Plant hardware *(IRENA 2020, Ch. 3)*:

1. **Power supply (Transformer + Rectifier):** Steps medium voltage ($13.8\text{ kV}$ or $34.5\text{ kV}$) down to high-current DC ($500\text{--}1{,}500\text{ V DC}$). Thyristor rectifiers have lower cost but draw lagging reactive power and inject harmonics at part load; **IGBT rectifiers** maintain near-unity power factor ($\text{PF} \ge 0.95$) and low harmonic distortion across the full operating range.
2. **Water purification:** Stoichiometric splitting consumes $M_{\text{H}_2\text{O}} / M_{\text{H}_2} = 18.015 / 2.016 = 8.94\text{ kg H}_2\text{O/kg H}_2$. PEM stacks require ultrapure water (conductivity $< 0.1\ \mu\text{S/cm}$, ASTM Type I/II) produced by Reverse Osmosis (RO) plus Electrodeionization (EDI). Including RO brine reject ($70\%\text{--}80\%$ recovery on municipal/brackish feed, $45\%\text{--}50\%$ on seawater) and evaporative cooling tower makeup, total raw water withdrawal reaches **$15\text{--}25\text{ kg H}_2\text{O/kg H}_2$**.
3. **Gas conditioning and purification:** Wet $\text{H}_2$ leaving the stack passes through knock-out drums (removing entrained liquid droplets or $\text{KOH}$ mist), a **DeOxo catalytic bed** (recombining trace $\text{O}_2$ back into water over a Pd/Pt catalyst), and a dual-bed **Temperature Swing Adsorption (TSA)** molecular-sieve dryer to reach **ISO 14687 Grade D** fuel-cell purity ($\ge 99.97\%\text{ H}_2$, $< 5\text{ ppm H}_2\text{O}$, $< 5\text{ ppm O}_2$).

### 2.3 Part-load operation and the $\text{H}_2$-in-$\text{O}_2$ crossover limit

At part load, stack voltage $V_{\text{cell}}$ drops along the polarization curve (improving stack efficiency), yet system SEC begins to climb below $\sim 20\%\text{--}25\%$ load because fixed BoP parasitic loads (circulating pumps, control power, rectifier standby) divide by a shrinking $\text{H}_2$ flow. More critically, gas crossover sets a hard safety floor *(Smolinka & Garche Ch. 3, 4)*:

> [!info] Hydrogen-in-oxygen crossover limit
> Dissolved $\text{H}_2$ permeates across the diaphragm or membrane into the anode $\text{O}_2$ stream at a nearly constant diffusion rate proportional to cathode partial pressure. As electrical load drops, $\text{O}_2$ production falls linearly while $\text{H}_2$ permeation stays nearly constant, so the volume fraction of $\text{H}_2$ in $\text{O}_2$ rises inversely with load fraction $L$:
> $$y_{\text{H}_2\text{ in O}_2}(L) \approx \frac{y_{\text{H}_2,\text{rated}}}{L}$$
> Because the Lower Flammability Limit (LFL) of $\text{H}_2$ in $\text{O}_2$ is **$4.0\%\text{ vol}$**, safety interlocks trip the electrolyzer at **$2.0\%\text{ vol}$** ($50\%$ of LFL).
>
> *(Smolinka & Garche Ch. 3; ISO 22734)*

> [!tip] Quick fact
> **Modular turndown trick:** A single 20 MW AEL stack hits its crossover trip near $20\%$ load ($4\text{ MW}$). Splitting the plant into four independent $5\text{ MW}$ stacks lets the controller shut down three stacks during cloudy hours and run one stack at $20\%$ ($1\text{ MW}$). Plant-level turndown then reaches $5\%$ without crossing the $2.0\%\text{ vol}$ safety trip.

> [!example] Worked Example 2. 20 MW Electrolyzer Plant Water Demand, Rectifier Sizing, and Part-Load Safety
> *(Plant engineering example aligned to IRENA 2020 and Smolinka & Garche Ch. 3)*
>
> A $20.0\text{ MW}$ (AC) alkaline electrolyzer plant runs at a rated system Specific Energy Consumption of $\text{SEC}_{\text{sys}} = 53.0\text{ kWh}_{\text{AC}}\text{/kg H}_2$. The plant uses IGBT rectifiers operating at $\text{PF} = 0.95$. Process demineralized water demand (including purge and regeneration losses) is $10.0\text{ kg/kg H}_2$, supplied by a brackish-water RO+EDI train at $75\%$ recovery, plus $5.0\text{ kg/kg H}_2$ of raw water for evaporative cooling makeup. At $100\%$ rated load, anode $\text{H}_2$-in-$\text{O}_2$ impurity measures $0.35\%\text{ vol}$. Calculate (a) rated hydrogen output ($\text{kg/h}$ and $\text{t/day}$), (b) total daily raw water withdrawal ($\text{m}^3\text{/day}$) and rectifier transformer rating ($\text{MVA}$), and (c) whether a single-stack plant can safely operate at $20\%$ load and $15\%$ load against the $2.0\%\text{ vol}$ trip limit.
>
> **Basis:** Water density $\rho_w = 1{,}000\text{ kg/m}^3$; constant diffusion flux crossover approximation at constant operating pressure.
>
> **Step 1. Compute rated hydrogen production rate (Part a).**
> $$\dot{m}_{\text{H}_2} = \frac{P_{\text{AC}}}{\text{SEC}_{\text{sys}}} = \frac{20{,}000\text{ kW}}{53.0\text{ kWh/kg H}_2} = 377.36\text{ kg/h}$$
> $$m_{\text{H}_2,\text{day}} = (377.36\text{ kg/h})(24\text{ h/day}) = 9{,}056.6\text{ kg/day} = 9.057\text{ t/day}$$
>
> **Step 2. Compute total raw water withdrawal and rectifier apparent power (Part b).**
> $$w_{\text{raw,elec}} = \frac{w_{\text{DI}}}{\text{RO recovery}} = \frac{10.0\text{ kg/kg}}{0.75} = 13.33\text{ kg raw water/kg H}_2$$
> $$w_{\text{raw,total}} = 13.33 + 5.00 = 18.33\text{ kg raw water/kg H}_2$$
> $$V_{\text{raw,day}} = \frac{(9{,}056.6\text{ kg H}_2\text{/day})(18.333\text{ kg H}_2\text{O/kg H}_2)}{1{,}000\text{ kg/m}^3} = 166.04\text{ m}^3\text{/day}$$
> $$S_{\text{rect}} = \frac{P_{\text{AC}}}{\text{PF}} = \frac{20.0\text{ MW}}{0.95} = 21.05\text{ MVA}$$
>
> **Step 3. Check anode $\text{H}_2$-in-$\text{O}_2$ concentration at $20\%$ and $15\%$ load (Part c).**
> $$y_{\text{H}_2}(0.20) = \frac{0.35\%}{0.20} = 1.75\%\text{ vol} < 2.0\%\text{ vol (Safe)}$$
> $$y_{\text{H}_2}(0.15) = \frac{0.35\%}{0.15} = 2.33\%\text{ vol} > 2.0\%\text{ vol (Trips safety interlock)}$$
>
> > [!success] Answer
> > (a) $\dot{m}_{\text{H}_2} = 377.4\text{ kg/h}$ ($9.06\text{ t/day}$); (b) Raw water withdrawal $166.0\text{ m}^3\text{/day}$, rectifier rating $21.05\text{ MVA}$; (c) Safe at $20\%$ load ($1.75\%\text{ vol}$), but trips at $15\%$ load ($2.33\%\text{ vol} > 2.0\%\text{ vol}$ limit).

## 3. Hydrogen compression and transport carriers

At atmospheric pressure and $0\ ^\circ\text{C}$, hydrogen gas has a density of just $0.0899\text{ kg/m}^3$. Its volumetric lower heating value is $0.0108\text{ MJ/L}$, compared with $34.2\text{ MJ/L}$ for diesel fuel. Transporting meaningful energy as hydrogen forces engineers to pack the molecule tightly via high-pressure compression, deep cryogenic liquefaction, or chemical bonding onto a heavier carrier molecule. Meanwhile, hydrogen's tiny molecular diameter allows atomic hydrogen to diffuse into carbon-steel pipe walls and trigger **hydrogen embrittlement** (loss of ductility and sub-critical crack growth), governed by **ASME B31.12** material and weld-hardness rules *(Huggins Ch. 14; IEA Hydrogen Review)*.

### 3.1 Multistage real-gas compression ($Z > 1$) and cryogenic liquefaction

Unlike heavier gases, hydrogen exhibits a compressibility factor **$Z > 1$** across ambient compression pressures ($Z \approx 1.02$ at $30\text{ bar}$, $Z \approx 1.24$ at $350\text{ bar}$, and $Z \approx 1.46$ at $700\text{ bar}$ at $25\ ^\circ\text{C}$) because intermolecular repulsion dominates. Treating hydrogen as an ideal gas ($Z = 1$) underpredicts compressor shaft power by $10\%\text{--}25\%$ at high pressure. Furthermore, because hydrogen has a low molar mass ($R_{\text{H}_2} = R_u / M_{\text{H}_2} = 4.124\text{ kJ/kg}\cdot\text{K}$) and high ratio of specific heats ($\gamma \approx 1.405$), single-stage compression causes extreme discharge temperatures that destroy piston rings and seals. Industrial reciprocating and diaphragm hydrogen compressors therefore split compression into $N$ equal-pressure-ratio stages ($r_p = (P_2 / P_1)^{1/N}$) with intercooling back to $T_1$ *(Thermodynamics 2; Huggins Ch. 14)*:

$$w_{\text{comp,actual}} = \frac{N\, Z_{\text{avg}}\, R_{\text{H}_2}\, T_1}{\eta_{\text{is}}\,\eta_{\text{mech}}} \left(\frac{\gamma}{\gamma - 1}\right)\left[r_p^{(\gamma-1)/\gamma} - 1\right]$$

For **cryogenic liquid hydrogen ($\text{LH}_2$)** at $-252.9\ ^\circ\text{C}$ ($20.3\text{ K}$, density $70.8\text{ kg/m}^3$), two thermodynamic hurdles drive liquefaction electricity consumption to **$10\text{--}12\text{ kWh/kg H}_2$** ($\sim 30\%\text{--}36\%$ of $\text{LHV}_{\text{H}_2}$):
1. **Negative Joule-Thomson coefficient at ambient temperature:** Hydrogen's maximum inversion temperature is $202\text{ K}$ ($-71\ ^\circ\text{C}$). Throttling hydrogen at room temperature actually **heats** it up, so liquefiers must pre-cool the gas with liquid nitrogen ($77\text{ K}$) before expansion cooling works.
2. **Ortho-to-para spin conversion heat:** Normal hydrogen at room temperature is $75\%$ *ortho*-$\text{H}_2$ (parallel nuclear spins) and $25\%$ *para*-$\text{H}_2$ (antiparallel). At $20\text{ K}$, equilibrium shifts to $99.8\%$ *para*-$\text{H}_2$, releasing **$703\text{ kJ/kg}$** of conversion heat, which exceeds hydrogen's latent heat of vaporization ($446\text{ kJ/kg}$). Without catalytic ortho-to-para beds inside the liquefier, slow spontaneous conversion inside the storage tank boils away over $50\%$ of the liquid within days *(Huggins Ch. 14)*.

### 3.2 Hydrogen carrier comparison for maritime and industrial transport

| Carrier | Storage conditions | Pure-fluid gravimetric $\text{H}_2$ ($\text{wt}\%$) | Volumetric $\text{H}_2$ density ($\text{kg H}_2\text{/m}^3$) | Volumetric LHV ($\text{MJ/L}$) | Conditioning / Synthesis energy | Reconversion / Release step |
|---|---|---|---|---|---|---|
| **Compressed $\text{H}_2$ (350 bar)** | $350\text{ bar}$, $25\ ^\circ\text{C}$, Type IV composite | $100\%$ ($5.5\%$ w/ tank) | $23.3$ | $2.8$ | $1.5\text{--}3.5\text{ kWh/kg H}_2$ | Pressure regulator (none) |
| **Compressed $\text{H}_2$ (700 bar)** | $700\text{ bar}$, $25\ ^\circ\text{C}$, Type IV composite | $100\%$ ($5.2\%$ w/ tank) | $39.2$ | $4.7$ | $2.5\text{--}4.5\text{ kWh/kg H}_2$ | Pressure regulator + pre-cooling |
| **Liquid $\text{H}_2$ ($\text{LH}_2$)** | $1\text{ bar}$, $-252.9\ ^\circ\text{C}$, vacuum sphere | $100\%$ | $70.8$ | $8.5$ | $10\text{--}12\text{ kWh/kg H}_2$ | Ambient vaporizer; $0.2\%\text{--}0.5\%$/day BOG |
| **Liquid Ammonia ($\text{NH}_3$)** | $1\text{ bar}$, $-33.3\ ^\circ\text{C}$ (or $8.6\text{ bar}$, $20\ ^\circ\text{C}$) | $17.8\%$ | $121.0$ | $12.7$ | $\sim 5.3\text{ kWh/kg H}_2$ (ASU+HB) | Direct fuel or $500\text{--}650\ ^\circ\text{C}$ cracker |
| **LOHC (Dibenzyltoluene)** | $1\text{ bar}$, ambient liquid | $6.2\%$ | $57.0$ | $6.8$ | Exothermic hydrogenation | Endothermic $300\ ^\circ\text{C}$ dehydrogenation ($\sim 9\text{ kWh}_{\text{th}}\text{/kg H}_2$) |
| **e-Methanol ($\text{CH}_3\text{OH}$)** | $1\text{ bar}$, ambient liquid | $12.6\%$ | $99.0$ | $15.8$ | $\text{CO}_2$ capture + synthesis | Direct fuel/chemical or steam reforming |

![[re-gh2-03-hydrogen-carrier-density-and-compression.webp|540]]
*Volumetric hydrogen storage density across physical and chemical carriers (left), and multistage intercooled real-gas compression shaft work versus discharge pressure compared with cryogenic liquefaction (right, Worked Example 3).*

> [!tip] Quick fact
> **Why liquid ammonia holds more hydrogen per cubic meter than liquid hydrogen:** Pure liquid $\text{H}_2$ at $-253\ ^\circ\text{C}$ has a density of $70.8\text{ kg/m}^3$. Liquid ammonia at $-33.3\ ^\circ\text{C}$ has a density of $682\text{ kg/m}^3$ and is $17.76\%$ hydrogen by mass. Each cubic meter holds $682 \times 0.1776 = 121.1\text{ kg H}_2\text{/m}^3$ ($71\%$ denser in hydrogen than cryogenic $\text{LH}_2$) at a temperature $220\ ^\circ\text{C}$ warmer.

> [!example] Worked Example 3. Three-Stage Real-Gas Hydrogen Compression vs. Cryogenic Liquefaction
> *(Thermodynamic conditioning example aligned to Huggins Ch. 14 and [[Thermodynamics 2]])*
>
> Hydrogen leaves a PEM electrolyzer dryer at $P_1 = 30\text{ bar}$ and enters a three-stage intercooled reciprocating compressor ($N = 3$) discharging to tube-trailer storage at $P_2 = 350\text{ bar}$. Intercoolers return the gas to $T_1 = 35\ ^\circ\text{C}$ ($308.15\text{ K}$) before each stage. Take average real-gas compressibility $Z_{\text{avg}} = 1.11$, $R_{\text{H}_2} = 4.1243\text{ kJ/kg}\cdot\text{K}$, $\gamma = 1.405$, stage isentropic efficiency $\eta_{\text{is}} = 72\%$, and combined mechanical/motor efficiency $\eta_{\text{mech}} = 94\%$. Calculate (a) the equal per-stage pressure ratio $r_p$ and actual per-stage discharge temperature, (b) total actual electrical compression work in $\text{kJ/kg}$ and $\text{kWh/kg H}_2$ (and percentage of $\text{LHV}_{\text{H}_2}$), and (c) the energy ratio compared with a cryogenic liquefier consuming $10.5\text{ kWh/kg H}_2$.
>
> **Basis:** Equal pressure ratio per stage; negligible intercooler pressure drop; $\text{LHV}_{\text{H}_2} = 33.33\text{ kWh/kg}$.
>
> **Step 1. Compute stage pressure ratio and actual discharge temperature (Part a).**
> $$r_p = \left(\frac{P_2}{P_1}\right)^{1/N} = \left(\frac{350\text{ bar}}{30\text{ bar}}\right)^{1/3} = (11.6667)^{1/3} = 2.2680$$
> $$T_{\text{dis,is}} = T_1\,r_p^{(\gamma-1)/\gamma} = (308.15\text{ K})(2.2680)^{0.405/1.405} = (308.15\text{ K})(1.26624) = 390.19\text{ K}\ (117.0\ ^\circ\text{C})$$
> $$T_{\text{dis,act}} = T_1 + \frac{T_{\text{dis,is}} - T_1}{\eta_{\text{is}}} = 308.15\text{ K} + \frac{390.19 - 308.15}{0.72} = 422.10\text{ K}\ (148.9\ ^\circ\text{C})$$
> (Staying below $150\ ^\circ\text{C}$ protects PTFE piston rider bands and diaphragm elastomers.)
>
> **Step 2. Compute total isentropic and actual electrical compression work (Part b).**
> $$w_{\text{stage,is}} = Z_{\text{avg}}\,R_{\text{H}_2}\,T_1\left(\frac{\gamma}{\gamma - 1}\right)\left[r_p^{(\gamma-1)/\gamma} - 1\right]$$
> $$w_{\text{stage,is}} = (1.11)(4.1243\text{ kJ/kg}\cdot\text{K})(308.15\text{ K})\left(\frac{1.405}{0.405}\right)(1.26624 - 1) = 1{,}302.97\text{ kJ/kg}$$
> $$w_{\text{total,is}} = (3)(1{,}302.97\text{ kJ/kg}) = 3{,}908.91\text{ kJ/kg}$$
> $$w_{\text{actual}} = \frac{w_{\text{total,is}}}{\eta_{\text{is}}\,\eta_{\text{mech}}} = \frac{3{,}908.91\text{ kJ/kg}}{(0.72)(0.94)} = 5{,}775.6\text{ kJ/kg} = \frac{5{,}775.6}{3{,}600} = 1.604\text{ kWh/kg H}_2$$
> $$\text{Fraction of LHV} = \frac{1.604\text{ kWh/kg}}{33.33\text{ kWh/kg}} = 0.0481 = 4.81\%$$
>
> **Step 3. Compare against cryogenic liquefaction (Part c).**
> $$\text{LH}_2\text{ fraction of LHV} = \frac{10.50\text{ kWh/kg}}{33.33\text{ kWh/kg}} = 31.50\%, \qquad \text{Ratio} = \frac{10.50}{1.604} = 6.54\times$$
>
> > [!success] Answer
> > (a) $r_p = 2.268$, actual stage discharge temperature $148.9\ ^\circ\text{C}$; (b) Actual compression work $5{,}776\text{ kJ/kg}$ ($1.60\text{ kWh/kg H}_2$, or $4.81\%$ of $\text{LHV}_{\text{H}_2}$); (c) Cryogenic liquefaction consumes $31.5\%$ of $\text{LHV}_{\text{H}_2}$, which is $6.54\times$ the shaft electricity needed for $30 \to 350\text{ bar}$ compression.

## 4. Green ammonia synthesis and utilization

A green ammonia plant replaces the natural-gas steam reformer of a conventional fertilizer complex with three electric process islands: a water electrolyzer producing pure $\text{H}_2$, an **Air Separation Unit (ASU)** or Pressure Swing Adsorption (PSA) skid extracting pure $\text{N}_2$ from air, and a high-pressure **Haber-Bosch synthesis loop**. Inside the thick-walled steel converter, compressed $3:1$ $\text{H}_2/\text{N}_2$ synthesis gas passes over promoted iron catalyst beds at $400\text{--}450\ ^\circ\text{C}$ and $150\text{--}250\text{ bar}$. Because single-pass conversion reaches only $15\%\text{--}25\%$, effluent gas is chilled to condense out liquid $\text{NH}_3$ while unreacted $\text{H}_2$ and $\text{N}_2$ recycle back to the converter *(IRENA & AEA 2022, Ch. 2–3)*.

### 4.1 Electric Haber-Bosch stoichiometry and plant energy balance

Ammonia synthesis is exothermic and volume-reducing:

$$\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g), \qquad \Delta H^\circ_{\text{rxn}} = -92.4\text{ kJ/mol N}_2\ (-46.2\text{ kJ/mol NH}_3)$$

By Le Chatelier's principle, high pressure shifts equilibrium toward $\text{NH}_3$ (four moles of gas shrink to two), while lower temperature also favors equilibrium; however, breaking the strong $\text{N}\equiv\text{N}$ triple bond requires $400\text{--}450\ ^\circ\text{C}$ for adequate catalyst kinetics. Using molar masses $M_{\text{H}_2} = 2.016$, $M_{\text{N}_2} = 28.014$, and $M_{\text{NH}_3} = 17.031\text{ g/mol}$, the exact stoichiometric mass fractions are:
- **Hydrogen:** $(3 \times 2.016) / (2 \times 17.031) = 17.76\%$ ($177.6\text{ kg H}_2\text{/t NH}_3$; loop purge losses raise this to $\sim 180\text{--}182\text{ kg/t}$).
- **Nitrogen:** $28.014 / (2 \times 17.031) = 82.24\%$ ($822.4\text{ kg N}_2\text{/t NH}_3$).

Liquid ammonia has an LHV of **$18.60\text{ MJ/kg}$ ($5.167\text{ kWh/kg} = 5.167\text{ MWh/t NH}_3$)**. In an all-electric green ammonia plant, total electricity demand lands around **$9.5\text{--}11.0\text{ MWh}_e\text{/t NH}_3$**: roughly $90\%$ powers the electrolyzer, $3\%\text{--}4\%$ drives the cryogenic ASU or PSA nitrogen generator ($\sim 0.25\text{--}0.35\text{ MWh/t NH}_3$), and $6\%\text{--}7\%$ runs the syngas compressor, recycle circulator, and ammonia refrigeration loop ($\sim 0.55\text{--}0.75\text{ MWh/t NH}_3$) *(IRENA & AEA 2022, Ch. 3)*. Because the Haber-Bosch loop hates rapid thermal cycling (catalyst sintering and vessel fatigue), renewable-fed plants install a pressurized $\text{H}_2$ buffer tank and small BESS between the variable electrolyzer and the steady synthesis loop.

![[re-gh2-04-green-ammonia-plant-and-energy-flow.webp|540]]
*All-electric green ammonia plant block flow diagram showing mass and electricity flows per metric ton of $\text{NH}_3$ (left), and end-to-end energy retention cascade from renewable electricity through ammonia synthesis, cracking, and power reconversion (right, Worked Example 4).*

### 4.2 Ammonia cracking vs. direct utilization and safety

Once liquid ammonia arrives by refrigerated tanker ($-33.3\ ^\circ\text{C}$ at $1\text{ bar}$, using existing global maritime LPG/$\text{NH}_3$ ship designs), two downstream paths exist *(IRENA & AEA 2022, Ch. 4; IEA Hydrogen Review)*:

1. **Endothermic cracking back to $\text{H}_2$:** Running the Haber-Bosch reaction backward ($2\text{NH}_3 \to \text{N}_2 + 3\text{H}_2$, $\Delta H^\circ = +46.2\text{ kJ/mol NH}_3$) inside a fired or electric reformer at $500\text{--}650\ ^\circ\text{C}$ over ruthenium or nickel catalysts, followed by PSA purification to remove trace $\text{NH}_3$ ($< 0.1\text{ ppm}$ for PEM fuel cells, since ammonia poisons acidic Nafion membranes). Burning part of the ammonia or tail gas to supply the endothermic cracking heat plus PSA slip drops cracker efficiency to **$70\%\text{--}82\%$ LHV**.
2. **Direct utilization (avoiding the cracker):** Using green ammonia directly as fertilizer feedstock (zero carbon footprint vs. $\sim 1.8\text{--}2.4\text{ t CO}_2\text{/t NH}_3$ from grey natural-gas/coal plants), marine bunker fuel in two-stroke dual-fuel ship engines, direct-ammonia SOFCs, or **$20\%\text{--}50\%$ thermal co-firing in existing coal-fired boilers** and dedicated ammonia gas turbines.

Ammonia poses distinct combustion and safety constraints compared with hydrocarbons:
- **Toxicity:** Ammonia is corrosive and acutely toxic. **OSHA PEL** is $50\text{ ppm}$ (8-hour TWA), **NIOSH IDLH** (Immediately Dangerous to Life or Health) is **$300\text{ ppm}$**, and NFPA 704 rates anhydrous ammonia Health = 3, Flammability = 1. Fortunately, its sharp odor is detectable below $5\text{ ppm}$. That provides an early warning before toxic levels accumulate.
- **Sluggish combustion and fuel-$\text{NO}_x$:** Pure ammonia has a laminar flame speed of just **$7\text{ cm/s}$** (vs. $38\text{ cm/s}$ for methane and $290\text{ cm/s}$ for $\text{H}_2$), a high autoignition temperature ($651\ ^\circ\text{C}$), and a narrow flammability range ($15\%\text{--}28\%\text{ vol}$ in air). Because every $\text{NH}_3$ molecule contains bound nitrogen, direct burning generates high **fuel-$\text{NO}_x$** and **$\text{N}_2\text{O}$** (a greenhouse gas with $273\times$ the GWP of $\text{CO}_2$) unless controlled via rich-lean two-stage combustion, pilot fuel ($\text{H}_2$ or diesel), and Selective Catalytic Reduction (SCR).

> [!tip] Quick fact
> **Avoid reconversion when possible:** Converting renewable electricity into green ammonia ($\sim 50\%$ LHV), shipping and cracking it back to pure $\text{H}_2$ ($\sim 76\%$), and burning that $\text{H}_2$ in a $55\%$ combined-cycle turbine leaves only **$20\%\text{--}22\%$** of the original electricity. Direct use of green ammonia as fertilizer, shipping fuel, or coal-boiler co-firing bypasses the cracking loss completely.

> [!example] Worked Example 4. Green Ammonia Plant Mass-Energy Balance and Cracking Chain
> *(Process plant example aligned to IRENA & AEA 2022, Ch. 3–4)*
>
> A coastal green ammonia plant is sized to produce $100\text{ metric tons per day}$ ($\text{t/day}$) of liquid $\text{NH}_3$ ($\text{LHV}_{\text{NH}_3} = 18.60\text{ MJ/kg} = 5.167\text{ kWh/kg}$). The Haber-Bosch synthesis loop achieves $98\%$ hydrogen utilization ($2\%$ purge loss) and $99\%$ nitrogen utilization. The electrolyzer array operates at $\text{SEC}_{\text{sys}} = 52.0\text{ kWh}_{\text{AC}}\text{/kg H}_2$, the cryogenic ASU consumes $0.30\text{ MWh}_e\text{/t NH}_3$, and the Haber-Bosch compression and refrigeration loop consumes $0.65\text{ MWh}_e\text{/t NH}_3$.
> (a) Calculate the required $\text{H}_2$ and $\text{N}_2$ feed per metric ton of $\text{NH}_3$, the specific electrical consumption ($\text{MWh}_e\text{/t NH}_3$), the required average plant electrical power ($\text{MW}$), and the Power-to-Ammonia efficiency ($\eta_{\text{P2NH}_3}$, LHV basis).
> (b) If the exported ammonia is thermally cracked and PSA-purified at an import terminal at $\eta_{\text{crack}} = 76\%$ (LHV basis), and the recovered $\text{H}_2$ generates power in a $55\%$ LHV combined-cycle gas turbine, find the Power-to-$\text{NH}_3$-to-$\text{H}_2$ and Power-to-$\text{NH}_3$-to-Power efficiencies.
>
> **Basis:** $M_{\text{H}_2} = 2.016$, $M_{\text{N}_2} = 28.014$, $M_{\text{NH}_3} = 17.031\text{ g/mol}$; shipping fuel oil neglected in terminal conversion efficiency.
>
> **Step 1. Compute actual $\text{H}_2$ and $\text{N}_2$ feed rates per metric ton of $\text{NH}_3$ (Part a).**
> $$f_{\text{H}_2,\text{stoich}} = \frac{3(2.016)}{2(17.031)} = 0.17756 \implies m_{\text{H}_2} = \frac{1{,}000\text{ kg}(0.17756)}{0.98} = 181.18\text{ kg H}_2\text{/t NH}_3$$
> $$f_{\text{N}_2,\text{stoich}} = \frac{28.014}{2(17.031)} = 0.82244 \implies m_{\text{N}_2} = \frac{1{,}000\text{ kg}(0.82244)}{0.99} = 830.75\text{ kg N}_2\text{/t NH}_3$$
>
> **Step 2. Compute electrical energy per metric ton of $\text{NH}_3$, average power, and synthesis efficiency.**
> $$E_{\text{elec}} = \frac{(181.18\text{ kg H}_2\text{/t NH}_3)(52.0\text{ kWh/kg H}_2)}{1{,}000\text{ kWh/MWh}} = 9.421\text{ MWh}_e\text{/t NH}_3$$
> $$E_{\text{total}} = E_{\text{elec}} + E_{\text{ASU}} + E_{\text{HB}} = 9.421 + 0.30 + 0.65 = 10.371\text{ MWh}_e\text{/t NH}_3$$
> $$P_{\text{plant}} = \frac{(10.371\text{ MWh}_e\text{/t})(100\text{ t/day})}{24\text{ h/day}} = 43.21\text{ MW}$$
> $$\eta_{\text{P2NH}_3,\text{LHV}} = \frac{5.167\text{ MWh}_{\text{LHV}}\text{/t NH}_3}{10.371\text{ MWh}_e\text{/t NH}_3} = 0.4982 = 49.82\%$$
>
> **Step 3. Cascade cracking and power-reconversion efficiencies (Part b).**
> $$\eta_{\text{P2NH}_3\to\text{H}_2} = \eta_{\text{P2NH}_3,\text{LHV}} \cdot \eta_{\text{crack}} = (0.4982)(0.76) = 0.3786 = 37.86\%$$
> $$\eta_{\text{P2NH}_3\to\text{P}} = \eta_{\text{P2NH}_3\to\text{H}_2} \cdot \eta_{\text{CCGT}} = (0.3786)(0.55) = 0.2082 = 20.82\%$$
>
> > [!success] Answer
> > (a) $181.2\text{ kg H}_2$ and $830.8\text{ kg N}_2$ per $\text{t NH}_3$; total electricity $10.37\text{ MWh}_e\text{/t NH}_3$ ($43.2\text{ MW}$ average); $\eta_{\text{P2NH}_3} = 49.8\%$; (b) Delivered cracked-$\text{H}_2$ efficiency $37.9\%$; full Power-to-$\text{NH}_3$-to-Power efficiency $20.8\%$.

## 5. Carbon-based Power-to-X fuels

Long-haul commercial jets, container ships, and petrochemical plants cannot easily run on batteries or cryogenic hydrogen because wing fuel tanks and legacy turbines demand high-energy-density liquid hydrocarbons. **Power-to-X (PtX)** bridges this gap by combining green hydrogen with captured carbon dioxide ($\text{CO}_2$) inside catalytic reactors to synthesize drop-in **electrofuels (e-fuels)**. To qualify as carbon-neutral over a closed lifecycle, the carbon feedstock must come from biogenic sources (biogas, biomass flue gas) or **Direct Air Capture (DAC)** rather than unabated fossil combustion *(IEA Hydrogen Review; Eyberg et al., Energy Conversion and Management 2024)*.

### 5.1 Carbon capture feedstocks and thermodynamic energy penalties

Capturing $\text{CO}_2$ is governed by the minimum isothermal separation work from a mixture at mole fraction $y_{\text{CO}_2}$:

$$\Delta G_{\min} = -R_u T \ln(y_{\text{CO}_2})$$

- **Industrial point-source capture (cement, biogas upgrading, biomass boilers):** Flue gas holds $10\%\text{--}15\%\text{ vol CO}_2$ ($y \approx 0.12$); $\Delta G_{\min}$ is about $5.3\text{ kJ/mol}$ ($\approx 0.033\text{ MWh/t CO}_2$). Real amine scrubbing (MEA) requires $\sim 1.0\text{--}1.3\text{ MWh}_{\text{th}}$ of low-grade reboiler heat ($120\ ^\circ\text{C}$) plus $0.15\text{--}0.35\text{ MWh}_e\text{/t CO}_2$ for blowers and compression.
- **Direct Air Capture (DAC):** Ambient air holds only $\sim 420\text{ ppm CO}_2$ ($y = 4.2 \times 10^{-4}$), raising the thermodynamic floor nearly fourfold to $\Delta G_{\min} \approx 19.3\text{ kJ/mol}$ ($\approx 0.122\text{ MWh/t CO}_2$). Real solid-sorbent DAC systems consume **$0.35\text{--}0.50\text{ MWh}_e$** (fans, vacuum pumps) plus **$1.5\text{--}2.0\text{ MWh}_{\text{th}}$** (sorbent regeneration at $80\text{--}100\ ^\circ\text{C}$, which can be supplied by electric heat pumps or exothermic synthesis waste heat) per metric ton of $\text{CO}_2$.

### 5.2 Three flagship Power-to-X synthesis pathways

1. **Power-to-Methane (Sabatier methanation):** Reacts $\text{CO}_2$ and $\text{H}_2$ over a Ni or Ru catalyst at $250\text{--}400\ ^\circ\text{C}$ and $5\text{--}30\text{ bar}$:
   $$\text{CO}_2 + 4\text{H}_2 \to \text{CH}_4 + 2\text{H}_2\text{O}, \qquad \Delta H^\circ = -165\text{ kJ/mol}$$
   Because the reaction is strongly exothermic, $17\%$ of the hydrogen's chemical heating value converts straight into steam heat (usable for DAC or SOEC steam generation). Overall electricity-to-SNG efficiency reaches **$50\%\text{--}55\%$ LHV**. The product can be injected directly into existing natural-gas pipelines.
2. **Power-to-Methanol (e-Methanol):** Reacts $\text{CO}_2$ and $\text{H}_2$ over a $\text{Cu/ZnO/Al}_2\text{O}_3$ catalyst at $220\text{--}280\ ^\circ\text{C}$ and $50\text{--}80\text{ bar}$:
   $$\text{CO}_2 + 3\text{H}_2 \to \text{CH}_3\text{OH} + \text{H}_2\text{O}, \qquad \Delta H^\circ = -49.5\text{ kJ/mol}$$
   Liquid e-methanol ($\text{LHV} = 19.90\text{ MJ/kg} = 5.528\text{ kWh/kg}$) stores at ambient temperature and pressure, serves directly as a marine bunker fuel and chemical feedstock, or upgrades via Methanol-to-Jet (MtJ) into Sustainable Aviation Fuel (SAF). Overall efficiency lands at **$45\%\text{--}52\%$ LHV**.
3. **Power-to-Liquids (rWGS + Fischer-Tropsch e-SAF / e-Diesel):** Because Fischer-Tropsch (FT) catalysts require carbon monoxide ($\text{CO}$) rather than $\text{CO}_2$, the plant first runs an endothermic **Reverse Water-Gas Shift (rWGS)** reactor above $800\ ^\circ\text{C}$ ($\text{CO}_2 + \text{H}_2 \rightleftharpoons \text{CO} + \text{H}_2\text{O}$, $\Delta H^\circ = +41.2\text{ kJ/mol}$) or uses high-temperature **SOEC co-electrolysis** to produce syngas ($\text{H}_2/\text{CO} \approx 2.1$). The FT reactor then polymerizes syngas over Co or Fe catalysts at $200\text{--}240\ ^\circ\text{C}$ and $20\text{--}25\text{ bar}$:
   $$n\text{CO} + (2n+1)\text{H}_2 \to \text{C}_n\text{H}_{2n+2} + n\text{H}_2\text{O}$$
   Hydrocracking the resulting syncrude yields ASTM-certified drop-in jet fuel ($\text{C}_8\text{--}\text{C}_{16}$). Stacking electrolysis, DAC, rWGS, FT synthesis, and refining caps overall electricity-to-liquid efficiency at **$35\%\text{--}45\%$ LHV**. Every $1\text{ MWh}_{\text{LHV}}$ of e-SAF therefore requires $2.2\text{--}2.8\text{ MWh}_e$ of renewable electricity.

![[re-gh2-05-power-to-x-pathways-and-efficiencies.webp|540]]
*Comparative electricity-to-fuel LHV conversion efficiencies across Power-to-X pathways (left), and primary renewable electricity multiplier required per unit of delivered fuel LHV (right).*

> [!tip] Quick fact
> **The "hydrogen ladder" efficiency principle:** Direct electrification (heat pumps, EVs, rail) uses $\sim 75\%\text{--}90\%$ of renewable electricity. Direct green $\text{H}_2$ retains $\sim 58\%\text{--}64\%$, e-methanol and green $\text{NH}_3$ retain $\sim 45\%\text{--}50\%$, and FT e-SAF retains $\sim 35\%\text{--}42\%$. Reserve carbon-based e-fuels for sectors that cannot electrify directly (aviation, deep-sea shipping, high-heat chemicals).

> [!example] Worked Example 5. e-Methanol Synthesis Mass-Energy Balance (Point-Source vs. DAC $\text{CO}_2$)
> *(Power-to-X process example aligned to IEA Hydrogen Review and Eyberg et al. 2024)*
>
> An e-methanol synthesis plant targets $1.00\text{ metric ton}$ ($1{,}000\text{ kg}$) of pure $\text{CH}_3\text{OH}$ ($\text{LHV}_{\text{MeOH}} = 19.90\text{ MJ/kg} = 5.528\text{ kWh/kg}$) via $\text{CO}_2 + 3\text{H}_2 \to \text{CH}_3\text{OH} + \text{H}_2\text{O}$. Overall synthesis-loop conversion efficiency (accounting for purge gas) is $96\%$ for both $\text{H}_2$ and $\text{CO}_2$. Electrolyzer $\text{SEC}_{\text{sys}} = 52.0\text{ kWh}_e\text{/kg H}_2$, and synthesis-loop compression plus distillation requires $0.45\text{ MWh}_e\text{/t MeOH}$.
> (a) Compute stoichiometric and actual $\text{H}_2$ and $\text{CO}_2$ feed masses per metric ton of e-methanol.
> (b) Compute total electricity input ($\text{MWh}_e\text{/t MeOH}$) and Power-to-Methanol LHV efficiency for **Case A (point-source $\text{CO}_2$)** requiring $0.35\text{ MWh}_e\text{/t CO}_2$ (reboiler heat met by synthesis waste heat), and **Case B (DAC $\text{CO}_2$)** requiring $0.45\text{ MWh}_e\text{/t CO}_2$ plus $1.60\text{ MWh}_{\text{th}}\text{/t CO}_2$ supplied by an electric heat pump at $\text{COP} = 2.5$.
>
> **Basis:** $M_{\text{H}_2} = 2.016$, $M_{\text{CO}_2} = 44.010$, $M_{\text{MeOH}} = 32.042\text{ g/mol}$.
>
> **Step 1. Compute stoichiometric and actual reactant masses (Part a).**
> $$m_{\text{H}_2,\text{stoich}} = \frac{3(2.016)}{32.042}(1{,}000\text{ kg}) = 188.75\text{ kg H}_2\text{/t MeOH}$$
> $$m_{\text{CO}_2,\text{stoich}} = \frac{44.010}{32.042}(1{,}000\text{ kg}) = 1{,}373.51\text{ kg CO}_2\text{/t MeOH}$$
> $$m_{\text{H}_2,\text{act}} = \frac{188.75}{0.96} = 196.62\text{ kg H}_2\text{/t MeOH}, \qquad m_{\text{CO}_2,\text{act}} = \frac{1{,}373.51}{0.96} = 1{,}430.74\text{ kg CO}_2\text{/t MeOH}$$
>
> **Step 2. Compute electrolysis and synthesis electricity.**
> $$E_{\text{H}_2} = \frac{(196.62\text{ kg/t})(52.0\text{ kWh/kg})}{1{,}000\text{ kWh/MWh}} = 10.224\text{ MWh}_e\text{/t MeOH}$$
> $$E_{\text{syn}} = 0.450\text{ MWh}_e\text{/t MeOH}$$
>
> **Step 3. Evaluate Case A (point-source $\text{CO}_2$) and Case B (DAC + heat pump) (Part b).**
> $$E_{\text{CO}_2,\text{pt}} = (1.4307\text{ t CO}_2\text{/t MeOH})(0.35\text{ MWh}_e\text{/t CO}_2) = 0.501\text{ MWh}_e\text{/t MeOH}$$
> $$E_{\text{tot,pt}} = 10.224 + 0.450 + 0.501 = 11.175\text{ MWh}_e\text{/t MeOH} \implies \eta_{\text{MeOH,pt}} = \frac{5.528}{11.175} = 49.47\%$$
> For Case B, total electrical equivalent per metric ton of DAC $\text{CO}_2$ is:
> $$e_{\text{DAC}} = 0.45 + \frac{1.60}{2.5} = 0.45 + 0.64 = 1.09\text{ MWh}_e\text{/t CO}_2$$
> $$E_{\text{CO}_2,\text{DAC}} = (1.4307\text{ t CO}_2\text{/t MeOH})(1.09\text{ MWh}_e\text{/t CO}_2) = 1.560\text{ MWh}_e\text{/t MeOH}$$
> $$E_{\text{tot,DAC}} = 10.224 + 0.450 + 1.560 = 12.234\text{ MWh}_e\text{/t MeOH} \implies \eta_{\text{MeOH,DAC}} = \frac{5.528}{12.234} = 45.19\%$$
>
> > [!success] Answer
> > (a) Actual feed: $196.6\text{ kg H}_2$ and $1{,}431\text{ kg CO}_2$ per $\text{t MeOH}$; (b) Point-source case: $11.18\text{ MWh}_e\text{/t}$ ($\eta_{\text{LHV}} = 49.5\%$); DAC + heat-pump case: $12.23\text{ MWh}_e\text{/t}$ ($\eta_{\text{LHV}} = 45.2\%$).

## 6. Levelized cost of hydrogen and Philippine deployment

Just as Levelized Cost of Storage (LCOS) in [[Energy storage & grid integration]] benchmarks grid batteries, the **Levelized Cost of Hydrogen (LCOH)** governs whether green hydrogen can compete with grey steam-methane-reforming hydrogen ($\sim \$1.50\text{--}\$2.20/\text{kg H}_2$ depending on natural gas price).

### 6.1 Levelized Cost of Hydrogen (LCOH) and the capacity-factor trade-off

> [!info] Levelized Cost of Hydrogen (LCOH)
> **LCOH** is the annualized total cost of producing green hydrogen (capital recovery, fixed O&M, stack replacement reserve, electricity, and demineralized water) divided by annual hydrogen mass output:
> $$\text{LCOH} = \frac{C_{\text{capex}}\cdot\text{CRF} + C_{\text{O\&M,yr}}}{m_{\text{H}_2,\text{yr}}} + c_{\text{elec}}\cdot\text{SEC}_{\text{sys}} + c_{\text{water}}\cdot w_{\text{H}_2\text{O}}$$
> where $\text{CRF} = \dfrac{r(1+r)^n}{(1+r)^n - 1}$, $m_{\text{H}_2,\text{yr}} = \dfrac{P_{\text{AC}}\cdot 8{,}760\cdot\text{CF}}{\text{SEC}_{\text{sys}}}$, and $\text{CF}$ is the electrolyzer capacity factor.
>
> Units: $\text{USD/kg H}_2$ (or $\text{PHP/kg H}_2$).
>
> *(IRENA 2020, Ch. 1; [[Power Plant Economics]])*

Examining the two dominant terms exposes the core economic trade-off of green hydrogen plant design:
- **Electricity term ($c_{\text{elec}}\cdot\text{SEC}_{\text{sys}}$):** Independent of capacity factor. At $\text{SEC}_{\text{sys}} = 52\text{ kWh/kg}$, every $\$0.01/\text{kWh}$ jump in electricity price adds **$\$0.52/\text{kg H}_2$** permanently. Running on expensive $\$0.085/\text{kWh}$ industrial grid power sets an electricity floor of $\$4.42/\text{kg}$ before paying a single dollar of Capex.
- **Capital recovery term ($C_{\text{capex}}\cdot\text{CRF} / m_{\text{H}_2,\text{yr}}$):** Inversely proportional to capacity factor ($\propto 1/\text{CF}$). Running an electrolyzer solely on free curtailed midday solar ($\text{CF} \approx 10\%\text{--}15\%$) spreads fixed equipment cost over too few kilograms. That creates a steep **Capex knee** below $\text{CF} \approx 30\%$.

The lowest LCOH therefore occurs at an intermediate optimum ($\text{CF} \approx 45\%\text{--}65\%$) by coupling oversized **wind-plus-solar hybrid** farms (where evening wind complements midday solar) with dedicated low-LCOE power purchase agreements, rather than relying on standalone solar PV ($\text{CF} \approx 20\%\text{--}25\%$) or expensive grid retail tariffs *(IRENA 2020, Ch. 1, 4)*.

![[re-gh2-06-lcoh-sensitivity-and-capacity-factor.webp|540]]
*LCOH cost-component breakdown across solar-only, wind-plus-solar hybrid, and grid-baseload scenarios (left, Worked Example 6), and LCOH sensitivity curves versus electrolyzer capacity factor across three electricity prices (right).*

### 6.2 Philippine policy framework and Power-to-X outlook

The Philippines established its national hydrogen regulatory framework under **DOE Department Circular No. DC2024-01-0001** (*Providing a National Policy and General Framework, Roadmap, and Guidelines for Hydrogen in the Energy Sector*, amended in July 2026 by **DC2026-07-0016**). Three local engineering realities shape Philippine Power-to-X deployment:
1. **High retail grid tariffs vs. dedicated renewables:** Philippine industrial grid electricity frequently exceeds $\text{PHP }7\text{--}10/\text{kWh}$ ($\$0.12\text{--}\$0.18/\text{kWh}$). Grid-fed electrolysis is therefore uneconomic at retail rates. Viable domestic projects must co-locate with dedicated utility-scale solar PV, geothermal baseload steam (ideal for SOEC), or future **offshore wind** zones (Northern Luzon, Northern Samar, Guimaras Strait) where capacity factors exceed $45\%$.
2. **Coal-plant ammonia co-firing:** Because coal supplies over half of Philippine bulk generation, utilities and the DOE evaluate **$20\%$ thermal green-ammonia co-firing** in existing pulverized-coal boilers as a transitional decarbonization pathway, paired with SCR upgrades to control $\text{NO}_x$.
3. **Island microgrid and maritime hubs:** Archipelagic shipping routes and off-grid missionary areas (SPUG grids) provide long-term niches for imported or locally synthesized green ammonia and e-methanol once global green-fuel costs decline.

> [!tip] Quick fact
> **Rule-of-thumb electricity sensitivity:** At $\text{SEC}_{\text{sys}} = 50\text{ kWh/kg H}_2$, electricity cost in $\text{USD/kg H}_2$ is simply $50 \times c_{\text{elec}}$. Achieving sub-$\$2.00/\text{kg}$ green hydrogen requires both cheap renewable power ($\le \$0.025/\text{kWh}$ for $\$1.25/\text{kg}$) and installed electrolyzer Capex below $\$500\text{--}\$600/\text{kW}$ at $\text{CF} \ge 50\%$.

> [!example] Worked Example 6. Levelized Cost of Hydrogen (LCOH) Across Three Power Supply Regimes
> *(Techno-economic sizing example aligned to IRENA 2020 and [[Power Plant Economics]])*
>
> A $50.0\text{ MW}$ (AC) PEM electrolyzer plant has an installed capital cost of $\$1{,}200/\text{kW}$ ($\$60.0\text{ million}$ total), annual fixed O&M plus stack-replacement reserve equal to $3.0\%$ of Capex ($\text{USD }1.80\text{ million/yr}$), a $20\text{-year}$ project life at an $8.0\%$ discount rate, system $\text{SEC}_{\text{sys}} = 52.0\text{ kWh/kg H}_2$, and demineralized water cost $c_{\text{water}}\cdot w = \$0.04/\text{kg H}_2$. Compute the annual hydrogen output ($\text{kt/yr}$) and LCOH ($\text{USD/kg H}_2$) for three power-supply cases:
> - **Case A (Solar-only):** $\text{CF} = 25\%$, $c_{\text{elec}} = \$0.035/\text{kWh}$.
> - **Case B (Wind + Solar hybrid):** $\text{CF} = 55\%$, $c_{\text{elec}} = \$0.040/\text{kWh}$.
> - **Case C (Grid baseload):** $\text{CF} = 85\%$, $c_{\text{elec}} = \$0.085/\text{kWh}$.
>
> **Basis:** Constant SEC across cases; zero salvage value; stack replacement annualized inside fixed O&M.
>
> **Step 1. Compute Capital Recovery Factor (CRF) and annualized fixed costs.**
> $$\text{CRF} = \frac{r(1+r)^n}{(1+r)^n - 1} = \frac{0.08(1.08)^{20}}{(1.08)^{20} - 1} = \frac{0.08(4.66096)}{3.66096} = 0.101852\text{ yr}^{-1}$$
> $$C_{\text{capex,yr}} = (\text{USD }60{,}000{,}000)(0.101852\text{ yr}^{-1}) = \text{USD }6{,}111{,}133/\text{yr}$$
> $$C_{\text{O\&M,yr}} = (0.03)(\text{USD }60{,}000{,}000) = \text{USD }1{,}800{,}000/\text{yr}$$
>
> **Step 2. Evaluate Case A (Solar-only, $\text{CF} = 25\%$, $c_{\text{elec}} = \$0.035/\text{kWh}$).**
> $$m_{\text{H}_2,A} = \frac{(50{,}000\text{ kW})(8{,}760\text{ h/yr})(0.25)}{52.0\text{ kWh/kg}} = 2{,}105{,}769\text{ kg/yr} = 2.106\text{ kt/yr}$$
> $$\text{LCOH}_A = \frac{6{,}111{,}133 + 1{,}800{,}000}{2{,}105{,}769} + (0.035)(52.0) + 0.04 = 2.90 + 0.85 + 1.82 + 0.04 = \text{USD }5.62/\text{kg H}_2$$
>
> **Step 3. Evaluate Case B (Wind + Solar hybrid, $\text{CF} = 55\%$, $c_{\text{elec}} = \$0.040/\text{kWh}$).**
> $$m_{\text{H}_2,B} = \frac{(50{,}000\text{ kW})(8{,}760\text{ h/yr})(0.55)}{52.0\text{ kWh/kg}} = 4{,}632{,}692\text{ kg/yr} = 4.633\text{ kt/yr}$$
> $$\text{LCOH}_B = \frac{6{,}111{,}133 + 1{,}800{,}000}{4{,}632{,}692} + (0.040)(52.0) + 0.04 = 1.32 + 0.39 + 2.08 + 0.04 = \text{USD }3.83/\text{kg H}_2$$
>
> **Step 4. Evaluate Case C (Grid baseload, $\text{CF} = 85\%$, $c_{\text{elec}} = \$0.085/\text{kWh}$).**
> $$m_{\text{H}_2,C} = \frac{(50{,}000\text{ kW})(8{,}760\text{ h/yr})(0.85)}{52.0\text{ kWh/kg}} = 7{,}159{,}615\text{ kg/yr} = 7.160\text{ kt/yr}$$
> $$\text{LCOH}_C = \frac{6{,}111{,}133 + 1{,}800{,}000}{7{,}159{,}615} + (0.085)(52.0) + 0.04 = 0.85 + 0.25 + 4.42 + 0.04 = \text{USD }5.56/\text{kg H}_2$$
>
> > [!success] Answer
> > Case A (Solar $25\%$): $2.11\text{ kt/yr}$, $\text{LCOH} = \$5.62/\text{kg}$; Case B (Hybrid $55\%$): $4.63\text{ kt/yr}$, $\text{LCOH} = \$3.83/\text{kg}$ (lowest cost); Case C (Grid $85\%$): $7.16\text{ kt/yr}$, $\text{LCOH} = \$5.56/\text{kg}$.

## 7. Self-checks

> [!question]- 1. A $100\text{-cell}$ electrolyzer stack operates at $\eta_F = 98\%$ and must deliver $10.0\text{ kg/h}$ of $\text{H}_2$. What DC stack current $I$ is required?
> > [!success]- Answer
> > Convert flow to $\text{g/s}$: $\dot{m} = 10.0 / 3.6 = 2.778\text{ g/s}$. From Faraday's law, $I = \dfrac{2 F \dot{m}}{\eta_F N_{\text{cell}} M_{\text{H}_2}} = \dfrac{2(96{,}485)(2.778)}{(0.98)(100)(2.016)} = 2{,}713\text{ A}$.

> [!question]- 2. Why does a Solid Oxide Electrolyzer Cell (SOEC) achieve an electrical SEC of $38\text{--}45\text{ kWh/kg H}_2$ even though the standard HHV of hydrogen is $39.39\text{ kWh/kg}$?
> > [!success]- Answer
> > SOEC does not violate the First Law of Thermodynamics. It receives **steam** plus high-temperature external heat ($700\text{--}850\ ^\circ\text{C}$), so thermal energy $T\Delta S$ and vaporization heat supply $20\%\text{--}30\%$ of the total enthalpy $\Delta H$. That lowers the electrical work requirement $\Delta G$.

> [!question]- 3. Why does operating a single alkaline electrolyzer stack at $12\%$ load trigger a safety shutdown even though cell voltage efficiency is higher at low current density?
> > [!success]- Answer
> > Dissolved $\text{H}_2$ permeates across the porous diaphragm into the anode $\text{O}_2$ stream at a nearly constant pressure-driven flux, while $\text{O}_2$ evolution drops linearly with load. At $12\%$ load, $\text{H}_2$-in-$\text{O}_2$ concentration rises above the **$2.0\%\text{ vol}$** safety trip ($50\%$ of the $4.0\%$ LFL).

> [!question]- 4. A maritime vessel needs to carry $100\text{ MWh}$ (LHV) of zero-carbon fuel. Compare the fuel mass required if carried as liquid $\text{NH}_3$ ($\text{LHV} = 5.167\text{ kWh/kg}$) versus liquid $\text{H}_2$ ($\text{LHV} = 33.33\text{ kWh/kg}$), and explain why ships still favor ammonia.
> > [!success]- Answer
> > Ammonia mass $= 100{,}000 / 5.167 = 19.35\text{ t}$, while $\text{LH}_2$ mass $= 100{,}000 / 33.33 = 3.00\text{ t}$ ($6.45\times$ lighter). Ships still favor ammonia because its **volumetric** energy density is $12.7\text{ MJ/L}$ vs. $8.5\text{ MJ/L}$ for $\text{LH}_2$, and it stores at $-33.3\ ^\circ\text{C}$ with minimal boil-off instead of $-252.9\ ^\circ\text{C}$.

> [!question]- 5. Using the Sabatier reaction ($\text{CO}_2 + 4\text{H}_2 \to \text{CH}_4 + 2\text{H}_2\text{O}$), calculate the stoichiometric masses of $\text{H}_2$ and $\text{CO}_2$ needed to produce $1{,}000\text{ kg}$ of synthetic methane ($M_{\text{CH}_4} = 16.043\text{ g/mol}$).
> > [!success]- Answer
> > $m_{\text{H}_2} = \dfrac{4(2.016)}{16.043}(1{,}000) = 502.6\text{ kg H}_2$; $m_{\text{CO}_2} = \dfrac{44.010}{16.043}(1{,}000) = 2{,}743\text{ kg CO}_2$.

> [!question]- 6. If an electrolyzer operates at $\text{SEC}_{\text{sys}} = 54\text{ kWh/kg H}_2$ and pays $\$0.050/\text{kWh}$ for electricity, what is the electricity-only floor of its LCOH, and why can even a zero-Capex electrolyzer never beat that number?
> > [!success]- Answer
> > Electricity floor $= (\$0.050/\text{kWh})(54\text{ kWh/kg}) = \$2.70/\text{kg H}_2$. Because electricity consumption scales linearly with every kilogram of $\text{H}_2$ produced, even free hardware cannot lower LCOH below $c_{\text{elec}}\cdot\text{SEC}_{\text{sys}}$.

> [!question]- 7. Why does a $25\%$ capacity factor solar-only electrolyzer often produce more expensive hydrogen than a $55\%$ capacity factor wind-plus-solar hybrid even when solar LCOE is slightly lower?
> > [!success]- Answer
> > Annualized Capex and fixed O&M divide by annual hydrogen output ($\propto 1/\text{CF}$). Cutting CF from $55\%$ to $25\%$ more than doubles the capital charge per kilogram of $\text{H}_2$. That increase outweighs a small $\$0.005/\text{kWh}$ electricity savings.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Electrolyzer stack voltage and cooling load
- **Spot it:** Given $j$ ($\text{A/cm}^2$), $A_{\text{cell}}$, $E_{\text{rev}}$, $E_{\text{tn}}$, overpotentials or $R_{\text{ohm}}$, $N_{\text{cell}}$, $\eta_F$, and $\eta_{\text{BoP}}$.
- **3-Minute Steps:**
  1. $I = j A_{\text{cell}}$; $V_{\text{cell}} = E_{\text{rev}} + \eta_{\text{act}} + j R_{\text{ohm}} + \eta_{\text{conc}}$; $P_{\text{stack}} = N_{\text{cell}} V_{\text{cell}} I$.
  2. $\dot{m}_{\text{H}_2}\ (\text{kg/h}) = 3.6\,\eta_F (N_{\text{cell}} I M_{\text{H}_2}) / (2 F)$ with $M_{\text{H}_2} = 2.016$, $F = 96{,}485$.
  3. $\text{SEC}_{\text{stack}} = P_{\text{stack,kW}} / \dot{m}_{\text{H}_2}$; $\text{SEC}_{\text{sys}} = \text{SEC}_{\text{stack}} / \eta_{\text{BoP}}$; $\dot{Q}_{\text{cool}} = N_{\text{cell}} I (V_{\text{cell}} - E_{\text{tn}})$.
- **Traps & conventions:** Using $E_{\text{rev}}$ instead of $E_{\text{tn}}$ when computing stack cooling load (overstates waste heat because $E_{\text{tn}} - E_{\text{rev}}$ is absorbed endothermically by $T\Delta S$).
- **Sanity check:** PEM/AEL $V_{\text{cell}} \approx 1.75\text{--}2.05\text{ V}$; $\text{SEC}_{\text{sys}} \approx 50\text{--}58\text{ kWh/kg}$; cooling load is roughly $18\%\text{--}25\%$ of DC stack power.

### Pattern 2: Multistage real-gas hydrogen compression
- **Spot it:** Inlet $P_1$, outlet $P_2$ ($350$ or $700\text{ bar}$), stage count $N$, intercooled $T_1$, compressibility $Z_{\text{avg}}$, $\eta_{\text{is}}$, $\eta_{\text{mech}}$.
- **3-Minute Steps:**
  1. $r_p = (P_2 / P_1)^{1/N}$; exponent $k_{\text{exp}} = (\gamma - 1)/\gamma \approx 0.2883$ for $\gamma = 1.405$.
  2. $w_{\text{tot,is}} = N Z_{\text{avg}} R_{\text{H}_2} T_1 (\gamma/(\gamma-1))(r_p^{k_{\text{exp}}} - 1)$ with $R_{\text{H}_2} = 4.124\text{ kJ/kg}\cdot\text{K}$.
  3. Divide by $\eta_{\text{is}}\eta_{\text{mech}}$ for $\text{kJ/kg}$, then divide by $3{,}600$ for $\text{kWh/kg H}_2$.
- **Traps & conventions:** Using $T_1$ in $^\circ\text{C}$ instead of $\text{K}$, omitting $Z_{\text{avg}} > 1$, or forgetting to multiply one stage's work by $N$.
- **Sanity check:** $30 \to 350\text{ bar}$ compression takes $\sim 1.5\text{--}2.0\text{ kWh/kg}$; $1 \to 700\text{ bar}$ takes $\sim 3.5\text{--}4.5\text{ kWh/kg}$; liquefaction takes $\sim 10\text{--}12\text{ kWh/kg}$.

### Pattern 3: Green ammonia synthesis and cracking cascade
- **Spot it:** Target $\text{NH}_3$ production ($\text{t/day}$), electrolyzer SEC, ASU and Haber-Bosch loop $\text{MWh/t}$, optional cracking and turbine/FC efficiency.
- **3-Minute Steps:**
  1. $m_{\text{H}_2} = 177.6 / u_{\text{H}_2}\ \text{kg/t NH}_3$ ($\sim 181\text{ kg/t}$ at $98\%$ loop utilization).
  2. $E_{\text{total}} = (m_{\text{H}_2}\cdot\text{SEC}/1{,}000) + E_{\text{ASU}} + E_{\text{HB}}$ ($\text{MWh}_e\text{/t NH}_3$).
  3. $\eta_{\text{P2NH}_3} = 5.167 / E_{\text{total}}$; multiply by $\eta_{\text{crack}}$ and $\eta_{\text{reconv}}$ if reconverted.
- **Traps & conventions:** Confusing $\text{LHV}_{\text{NH}_3} = 18.6\text{ MJ/kg}$ ($5.167\text{ kWh/kg}$) with $\text{LHV}_{\text{H}_2} = 33.33\text{ kWh/kg}$, or forgetting loop purge losses.
- **Sanity check:** Green ammonia total electricity is always near $9.5\text{--}11.0\text{ MWh}_e\text{/t NH}_3$ and $\eta_{\text{P2NH}_3} \approx 47\%\text{--}54\%$ LHV.

### Pattern 4: Power-to-X ($\text{CO}_2$ + $\text{H}_2$) stoichiometry and efficiency
- **Spot it:** Target e-methane ($\text{CH}_4$) or e-methanol ($\text{CH}_3\text{OH}$) mass, molar stoichiometry, loop yield, $\text{CO}_2$ capture energy (point-source vs. DAC).
- **3-Minute Steps:**
  1. Balance moles: $\text{CO}_2 + 3\text{H}_2 \to \text{CH}_3\text{OH} + \text{H}_2\text{O}$ (or $+4\text{H}_2 \to \text{CH}_4 + 2\text{H}_2\text{O}$).
  2. Convert molar ratio to mass ratio per $1{,}000\text{ kg}$ product and divide by loop yield $\eta_{\text{loop}}$.
  3. Sum $E_{\text{H}_2} + E_{\text{syn}} + E_{\text{CO}_2}$ (converting DAC heat to electrical equivalent via $Q_{\text{th}}/\text{COP}$ if heat-pump driven) and divide $\text{LHV}_{\text{fuel}}$ by $E_{\text{total}}$.
- **Traps & conventions:** Adding $\text{MWh}_{\text{th}}$ directly to $\text{MWh}_e$ without stating whether heat is supplied by a heat pump ($\div \text{COP}$) or waste heat.
- **Sanity check:** $1\text{ t e-MeOH}$ needs $\sim 195\text{ kg H}_2$ and $\sim 1.43\text{ t CO}_2$; electricity-to-fuel efficiency lands at $45\%\text{--}52\%$ LHV.

### Pattern 5: Levelized Cost of Hydrogen (LCOH)
- **Spot it:** Electrolyzer MW, Capex ($\$/\text{kW}$), $r$, $n$, fixed O&M %, capacity factor $\text{CF}$, $\text{SEC}_{\text{sys}}$, electricity price $c_{\text{elec}}$.
- **3-Minute Steps:**
  1. $\text{CRF} = r(1+r)^n / [(1+r)^n - 1]$; annual fixed cost $= C_{\text{capex}}\cdot\text{CRF} + C_{\text{O\&M,yr}}$.
  2. $m_{\text{H}_2,\text{yr}} = (P_{\text{kW}}\cdot 8{,}760\cdot\text{CF}) / \text{SEC}_{\text{sys}}$.
  3. $\text{LCOH} = (\text{annual fixed cost} / m_{\text{H}_2,\text{yr}}) + c_{\text{elec}}\cdot\text{SEC}_{\text{sys}} + c_{\text{water}} w$.
- **Traps & conventions:** Dividing electricity cost by $\text{CF}$ (electricity per kg does NOT depend on CF), or using $P_{\text{MW}}$ without converting to $\text{kW}$ when multiplying by $\text{SEC}$ in $\text{kWh/kg}$.
- **Sanity check:** Typical 2026 green hydrogen LCOH sits in the $\$3.00\text{--}\$6.50/\text{kg}$ band; electricity alone is roughly $50 \times c_{\text{elec}}$.

## Appendix A. Formula sheet

### Electrochemistry and stack sizing
| Quantity | Formula | Units / Constants |
|---|---|---|
| Nernst reversible voltage | $E_{\text{rev}}(T,p) = E_{\text{rev}}(T,p_0) + \dfrac{R_u T}{2F}\ln\!\left[\left(\dfrac{p_{\text{H}_2}}{p_0}\right)\left(\dfrac{p_{\text{O}_2}}{p_0}\right)^{1/2}\right]$ | $\text{V}$; $R_u = 8.3145\text{ J/mol}\cdot\text{K}$; $F = 96{,}485\text{ C/mol}$ |
| Cell polarization voltage | $V_{\text{cell}} = E_{\text{rev}} + \eta_{\text{act}} + j R_{\text{ohm}} + \eta_{\text{conc}}$ | $\text{V}$; $j$ in $\text{A/cm}^2$; $R_{\text{ohm}}$ in $\Omega\cdot\text{cm}^2$ |
| Faraday $\text{H}_2$ production rate | $\dot{m}_{\text{H}_2} = \eta_F \dfrac{N_{\text{cell}}\,I\,M_{\text{H}_2}}{2 F}$ | $\text{g/s}$ ($\times 3.6$ for $\text{kg/h}$); $M_{\text{H}_2} = 2.016\text{ g/mol}$ |
| Stack & system SEC | $\text{SEC}_{\text{stack}} = \dfrac{P_{\text{stack}}}{\dot{m}_{\text{H}_2}}, \quad \text{SEC}_{\text{sys}} = \dfrac{\text{SEC}_{\text{stack}}}{\eta_{\text{BoP}}}$ | $\text{kWh/kg H}_2$ |
| Stack waste-heat cooling load | $\dot{Q}_{\text{cool}} = N_{\text{cell}}\,I\,(V_{\text{cell}} - E_{\text{tn}})$ | $\text{W}$ ($\div 1{,}000$ for $\text{kW}_{\text{th}}$) |
| Part-load crossover scaling | $y_{\text{H}_2\text{ in O}_2}(L) \approx y_{\text{H}_2,\text{rated}} / L$ | $\% \text{ vol}$; safety trip $= 2.0\%\text{ vol}$ ($50\%$ LFL) |

### Compression, green ammonia, and Power-to-X
| Quantity | Formula | Units / Constants |
|---|---|---|
| Multistage real-gas compression | $w_{\text{act}} = \dfrac{N Z_{\text{avg}} R_{\text{H}_2} T_1}{\eta_{\text{is}}\eta_{\text{mech}}}\left(\dfrac{\gamma}{\gamma-1}\right)\left[r_p^{(\gamma-1)/\gamma} - 1\right]$ | $\text{kJ/kg}$ ($\div 3{,}600$ for $\text{kWh/kg}$); $R_{\text{H}_2} = 4.124\text{ kJ/kg}\cdot\text{K}$ |
| Green $\text{NH}_3$ stoichiometry | $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$ ($177.6\text{ kg H}_2 + 822.4\text{ kg N}_2 \to 1\text{ t NH}_3$) | $\text{LHV}_{\text{NH}_3} = 18.60\text{ MJ/kg} = 5.167\text{ kWh/kg}$ |
| Power-to-$\text{NH}_3$ efficiency | $\eta_{\text{P2NH}_3,\text{LHV}} = \dfrac{\text{LHV}_{\text{NH}_3}}{E_{\text{elec}} + E_{\text{ASU}} + E_{\text{HB}}}$ | dimensionless or $\%$ |
| e-Methanol stoichiometry | $\text{CO}_2 + 3\text{H}_2 \to \text{CH}_3\text{OH} + \text{H}_2\text{O}$ ($188.8\text{ kg H}_2 + 1{,}374\text{ kg CO}_2 \to 1\text{ t}$) | $\text{LHV}_{\text{MeOH}} = 19.90\text{ MJ/kg} = 5.528\text{ kWh/kg}$ |
| Minimum $\text{CO}_2$ separation work | $\Delta G_{\min} = -R_u T \ln(y_{\text{CO}_2})$ | $\text{J/mol CO}_2$ ($\approx 19.3\text{ kJ/mol}$ for $420\text{ ppm}$ air) |
| Levelized Cost of Hydrogen | $\text{LCOH} = \dfrac{C_{\text{capex}}\cdot\text{CRF} + C_{\text{O\&M,yr}}}{m_{\text{H}_2,\text{yr}}} + c_{\text{elec}}\cdot\text{SEC}_{\text{sys}} + c_{\text{water}} w$ | $\text{USD/kg H}_2$; $m_{\text{H}_2,\text{yr}} = \dfrac{P_{\text{kW}}\cdot 8{,}760\cdot\text{CF}}{\text{SEC}_{\text{sys}}}$ |

## Appendix B. Board traps

1. **Using $E_{\text{rev}}$ instead of $E_{\text{tn}}$ for stack cooling load:** Heat rejected by an electrolyzer stack is $N I (V_{\text{cell}} - E_{\text{tn}})$, because the gap $E_{\text{tn}} - E_{\text{rev}} = T\Delta S / (2F)$ is absorbed as reaction entropy.
2. **Assuming SOEC electrical SEC below $39.39\text{ kWh/kg}$ violates energy conservation:** SOEC draws external thermal energy (steam at $700\text{--}850\ ^\circ\text{C}$), so total energy (electrical plus thermal) still exceeds $\text{HHV}_{\text{H}_2}$.
3. **Confusing stoichiometric water ($8.94\text{ kg/kg H}_2$) with raw plant water withdrawal:** RO brine reject and cooling tower evaporation raise real raw water withdrawal to $15\text{--}25\text{ kg/kg H}_2$.
4. **Ignoring part-load $\text{H}_2$-in-$\text{O}_2$ crossover:** Even though stack efficiency rises at low current density, gas permeation sets a hard safety floor ($2.0\%\text{ vol}$ trip) near $15\%\text{--}25\%$ load on AEL stacks.
5. **Treating high-pressure hydrogen as an ideal gas ($Z = 1$):** At $350\text{--}700\text{ bar}$, hydrogen compressibility exceeds $1.2\text{--}1.45$, so ideal-gas formulas underpredict compressor shaft power significantly.
6. **Assuming Joule-Thomson throttling cools hydrogen at room temperature:** Hydrogen's inversion temperature is $-71\ ^\circ\text{C}$ ($202\text{ K}$); throttling at ambient temperature warms hydrogen up and requires liquid-nitrogen pre-cooling.
7. **Forgetting ortho-to-para conversion heat in $\text{LH}_2$ storage:** Unconverted normal hydrogen releases $703\text{ kJ/kg}$ as it relaxes to *para*-$\text{H}_2$. That exceeds the $446\text{ kJ/kg}$ latent heat of vaporization.
8. **Assuming liquid $\text{H}_2$ stores more hydrogen per cubic meter than liquid ammonia:** Liquid $\text{NH}_3$ holds $121\text{ kg H}_2\text{/m}^3$ at $-33.3\ ^\circ\text{C}$. That is $71\%$ denser than liquid $\text{H}_2$ ($70.8\text{ kg H}_2\text{/m}^3$ at $-252.9\ ^\circ\text{C}$).
9. **Forgetting that ammonia cracking is endothermic:** Splitting $\text{NH}_3$ back into pure $\text{H}_2$ absorbs heat and suffers PSA slip. Those losses discard $18\%\text{--}30\%$ of the ammonia's LHV.
10. **Treating ammonia combustion as zero-emission:** While ammonia is carbon-free (zero $\text{CO}_2$), bound nitrogen creates high fuel-$\text{NO}_x$ and $\text{N}_2\text{O}$ without staged combustion and SCR.
11. **Adding thermal MWh directly to electrical MWh in DAC Power-to-X balances:** Low-grade DAC heat ($80\text{--}100\ ^\circ\text{C}$) must be converted via heat-pump COP or matched against exothermic synthesis waste heat before computing electrical efficiency.
12. **Thinking free curtailed solar guarantees cheap green hydrogen:** At $10\%\text{--}15\%$ capacity factor, annualized electrolyzer Capex alone exceeds $\$4\text{--}\$6/\text{kg H}_2$; low LCOH requires both cheap power and $\text{CF} \ge 45\%\text{--}55\%$.

## Appendix C. Source index

### Authoritative references and standards mapping

| Source | Chapters / Sections / Scope | Where used in this pack |
|---|---|---|
| Smolinka & Garche (eds.), *Hydrogen Production by Water Electrolysis* (Elsevier, 2022) | Chs. 2–6 (thermodynamics, polarization, AEL, PEM, AEM, SOEC, BoP, crossover) | Sections 1, 2 (Nernst shift, overpotentials, Faraday law, cooling load, crossover limit, Worked Examples 1 & 2) |
| *IRENA (2020), Green Hydrogen Cost Reduction* | Chs. 1–4 (electrolyzer stack vs. BoP Capex, iridium limits, LCOH sensitivity) | Sections 2, 6 (architecture table, BoP split, LCOH trade-offs, Worked Example 6) |
| *IRENA & AEA (2022), Innovation Outlook: Renewable Ammonia* | Chs. 2–4 (electric Haber-Bosch, ASU/PSA, cryogenic storage, cracking, direct use) | Section 4 (ammonia mass-energy balance, cracking cascade, Worked Example 4) |
| *IEA Global Hydrogen Review (2023/2024)* & Eyberg et al. (*ECM*, 2024) | Hydrogen carriers, DAC, Sabatier, e-methanol, rWGS + Fischer-Tropsch SAF | Sections 3, 5 (carrier comparison, PtX pathways, DAC penalty, Worked Example 5) |
| Huggins, *Energy Storage* (2nd ed.) & Masters, *Renewable and Efficient Electric Power Systems* (2nd ed.) | Huggins Ch. 14; Masters Ch. 9 | Sections 1, 3 (electrochemistry continuity with [[Energy storage & grid integration]], real-gas compression, ortho-para $\text{LH}_2$) |
| *ISO 14687:2019*, *ISO 22734*, *ASME B31.12*, *NFPA 2*, OSHA/NIOSH | Fuel purity, electrolyzer safety, $\text{H}_2$ embrittlement piping, $\text{NH}_3$ toxicity | Sections 2, 3, 4 (Grade D purity, $2\%$ LFL trip, piping embrittlement, PEL/IDLH) |
| Philippine DOE *DC2024-01-0001* & *DC2026-07-0016* | National Hydrogen Policy, Framework, Roadmap, and Guidelines | Section 6 (Philippine tariff context, offshore wind/geothermal pairing, coal co-firing) |

### Figure inventory

| Figure file | Section | Description / Data basis |
|---|---|---|
| `re-gh2-01-electrolyzer-polarization-and-thermodynamics.webp` | Section 1 | Thermodynamic $E_{\text{rev}}$ and $E_{\text{tn}}$ vs. temperature ($25\text{--}900\ ^\circ\text{C}$) and AEL/PEM/SOEC polarization curves with Worked Example 1 operating point |
| `re-gh2-02-electrolyzer-architectures-and-bop.webp` | Section 2 | Charge-carrier transport schematic ($\text{OH}^-$, $\text{H}^+$, $\text{O}^{2-}$) and part-load $\text{H}_2$-in-$\text{O}_2$ crossover trip boundary vs. system SEC |
| `re-gh2-03-hydrogen-carrier-density-and-compression.webp` | Section 3 | Volumetric $\text{H}_2$ storage density across 6 carriers and multistage real-gas compression work ($Z > 1$) vs. liquefaction (Worked Example 3) |
| `re-gh2-04-green-ammonia-plant-and-energy-flow.webp` | Section 4 | All-electric green ammonia plant block flow diagram and end-to-end energy retention cascade (Worked Example 4) |
| `re-gh2-05-power-to-x-pathways-and-efficiencies.webp` | Section 5 | Power-to-X electricity-to-fuel LHV efficiencies and primary electricity multipliers across 6 pathways |
| `re-gh2-06-lcoh-sensitivity-and-capacity-factor.webp` | Section 6 | LCOH stacked cost breakdown for Worked Example 6 and capacity-factor sensitivity curves across three electricity prices |
