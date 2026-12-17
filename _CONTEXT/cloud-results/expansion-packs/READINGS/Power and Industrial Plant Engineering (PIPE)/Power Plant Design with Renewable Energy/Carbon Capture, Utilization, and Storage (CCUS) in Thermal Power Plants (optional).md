---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Gas turbine plants"
subtopic:
  - Combined cycle power plants
  - Carbon capture, utilization, and storage (CCUS)
concepts:
  - Thermodynamic minimum work of CO2 separation; Gibbs free energy of mixing; second-law separation efficiency
  - Post-combustion, pre-combustion (IGCC), and oxy-fuel capture pathways
  - Chemical absorption with amines (MEA, hindered amines); absorber, lean/rich heat exchanger, stripper, reboiler
  - Steam-cycle thermal integration; IP/LP crossover steam extraction; power loss factor
  - Integrated gasification combined cycle (IGCC) with water-gas shift and physical solvents (Selexol, Rectisol)
  - Oxy-fuel combustion; cryogenic air separation unit (ASU); flue gas recycle; Allam-Fetvedt supercritical CO2 cycle
  - CO2 phase behavior; critical point; multistage intercooled compression and dense-phase pumping
  - CO2 utilization (EOR, chemical synthesis, mineralization) and geological storage trapping mechanisms
  - Plant energy penalty; efficiency derating; CO2 captured vs CO2 avoided; cost of CO2 avoided
sources:
  - "IPCC, Special Report on Carbon Dioxide Capture and Storage (SRCCS, 2005)"
  - "U.S. DOE / NETL, Cost and Performance Baseline for Fossil Energy Plants, Vol. 1: Bituminous Coal and Natural Gas to Electricity (Rev. 4a / 2022-2025)"
  - "Rubin, Davison & Herzog, The Cost of CO2 Capture and Storage, International Journal of Greenhouse Gas Control 40 (2015), pp. 378-400"
  - "IEA, CCUS in Clean Energy Transitions (2020) and IEAGHG Technical Reports on Post-Combustion and Pre-Combustion Capture"
status: unread
board-subject: PIPE
tags:
  - Gas-turbine-plants
  - Combined-cycle
  - CCUS
  - Emissions-control
  - Optional
semester: 4th Year - 1st Semester
needs:
  - "[[Combined Cycle Power Plants]]"
---

# Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional)

> [!abstract] Overview
> - **Thermodynamic floor of capture:** why separating dilute $\text{CO}_2$ from nitrogen-rich flue gas requires work, how the Gibbs free energy of mixing sets the minimum separation work $w_{\min}$, and why natural gas combined cycle (NGCC) flue gas is thermodynamically harder to separate per kilogram than coal flue gas.
> - **Three capture pathways:** post-combustion chemical scrubbing, pre-combustion syngas separation in integrated gasification combined cycle (IGCC) plants, and oxy-fuel combustion including the Allam-Fetvedt supercritical $\text{CO}_2$ cycle.
> - **Amine scrubbing and steam-cycle integration:** how an absorber-stripper loop couples to the intermediate-pressure/low-pressure (IP/LP) turbine crossover, why sulfur dioxide must be scrubbed below 10 ppmv, and how reboiler duty translates into lost electrical output.
> - **Pre-combustion and oxy-fuel cycles:** water-gas shift (WGS) conversion, physical solvents (Selexol and Rectisol), cryogenic air separation unit (ASU) power demand, flue gas recycle, and transcritical $\text{CO}_2$ recuperation.
> - **Compression, transport, utilization, and storage:** moving $\text{CO}_2$ past its critical point (7.38 MPa, 31.1 °C) via intercooled compression and dense-phase pumping, dehydration limits, enhanced oil recovery (EOR), and the four geological trapping mechanisms.
> - **Plant energy penalty and economics:** total power loss accounting, net efficiency derating, why $\text{CO}_2$ captured per MWh is always larger than $\text{CO}_2$ avoided per MWh, and the distinction between cost of $\text{CO}_2$ captured and cost of $\text{CO}_2$ avoided.
> - **Worked examples:** four complete quantitative problems covering minimum separation work, IP/LP steam extraction on a 500 MW coal plant, 90% capture on a 600 MW NGCC plant, and 4-stage $\text{CO}_2$ compression with avoided-cost economics.

**Sources.** Intergovernmental Panel on Climate Change, *Special Report on Carbon Dioxide Capture and Storage* (cited as IPCC SRCCS 2005); U.S. Department of Energy National Energy Technology Laboratory, *Cost and Performance Baseline for Fossil Energy Plants, Volume 1: Bituminous Coal and Natural Gas to Electricity* (cited as NETL Baseline Vol. 1); E. S. Rubin, J. E. Davison, and H. J. Herzog, *The Cost of CO2 Capture and Storage*, *Int. J. Greenhouse Gas Control* 40, 2015 (cited as Rubin et al. 2015); and International Energy Agency / IEAGHG technical reports on post-combustion amine integration and pre-combustion IGCC capture (cited as IEA / IEAGHG). This optional reading pack extends [[Combined Cycle Power Plants]] (especially its HRSG mass-energy balance and IGCC overview in Section 5) into carbon capture engineering.

**How to read this pack.** Sections 1 to 6 develop the physics, plant hardware, cycle integration, and economic definitions in order from the stack back to the turbine hall and down to the storage reservoir. Section 7 works four complete numerical problems that mirror real thermal-plant integration studies. Section 8 checks conceptual traps, and the Solving Guide plus Appendices A to C collect the equations, exam traps, and reference basis.

**Assumed background.** Gas turbine and combined-cycle plant layouts, HRSG energy balances, and IGCC fundamentals ([[Combined Cycle Power Plants]]); Rankine steam-cycle expansion and extraction ([[Steam Power Plant Layout, Circuits and Components]] and [[Vapor and Combined Power Cycles]]); gas mixtures and compressor work ([[Gas Turbine Power Plants]]).

---

## 1. Why thermal power plants need CCUS and the thermodynamic floor

Stand behind the flue gas desulfurization (FGD) scrubber of a 500 MW coal-fired steam station and look at the concrete chimney rising 150 meters above the yard. Every second, that stack discharges roughly 600 kg of warm, wet exhaust gas at near-atmospheric pressure, and only about 12 to 14 % of its molecules are carbon dioxide. The rest is mostly nitrogen from the combustion air, along with water vapor and leftover oxygen. Catching that carbon dioxide before it enters the atmosphere means building a chemical processing plant almost as large as the boiler island itself right beside the turbine hall, and paying for the separation with steam and electricity drawn straight from the power cycle.

> [!info] Carbon capture, utilization, and storage (CCUS)
> **CCUS** is an integrated chain of engineering processes that separates $\text{CO}_2$ from a large point source (such as a thermal power plant), compresses and dehydrates it to dense-phase pipeline conditions, and either converts it into a commercial product (**utilization**) or injects it into a deep underground geological formation for permanent isolation (**storage**) *(IPCC SRCCS 2005, Ch. 1)*.

**Why combustion air dilutes the problem.** Fossil fuels burn in air, which is roughly 79 % nitrogen by volume. Nitrogen passes through the furnace or gas turbine combustor largely unchanged, acting as a thermal diluent that carries away heat and lowers the mole fraction of $\text{CO}_2$ in the exhaust. In a pulverized-coal (PC) boiler operating with 15 to 20 % excess air, dry flue gas contains **12 to 14 mol % $\text{CO}_2$**. In a natural gas combined cycle ([[Combined Cycle Power Plants]]), the gas turbine operates with roughly 200 % excess air to keep blade metal temperatures within metallurgical limits, so the HRSG stack gas contains only **3 to 4 mol % $\text{CO}_2$** *(NETL Baseline Vol. 1; IPCC SRCCS 2005, Ch. 3)*.

> [!tip] Quick fact
> Typical dry $\text{CO}_2$ concentration by volume: **NGCC flue gas 3 to 4 %**, **pulverized coal flue gas 12 to 14 %**, **IGCC shifted syngas 35 to 40 %** (at 2 to 4 MPa), and **oxy-fuel dry flue gas 80 to 95 %**.

**The thermodynamic minimum work of separation.** Unmixing a gas mixture is the thermodynamic opposite of spontaneous mixing, so the second law of thermodynamics sets a strict lower bound on the work required. For an ideal gas mixture at ambient temperature $T_0$, separating a feed stream of 1 kmol with $\text{CO}_2$ mole fraction $y_{\text{in}}$ into a pure $\text{CO}_2$ product stream (capture fraction $\eta_c$, mole fraction $y_p = 1$) and a depleted vent stream (mole fraction $y_{\text{vent}}$) requires a minimum reversible work equal to the change in Gibbs free energy:

$$w_{\min} = \frac{R_u T_0}{\eta_c \, y_{\text{in}}} \left[ n_{\text{vent}} \left( y_{\text{vent}} \ln y_{\text{vent}} + (1 - y_{\text{vent}}) \ln (1 - y_{\text{vent}}) \right) - \left( y_{\text{in}} \ln y_{\text{in}} + (1 - y_{\text{in}}) \ln (1 - y_{\text{in}}) \right) \right]$$

where $R_u = 8.3145\ \text{kJ/(kmol}\cdot\text{K)}$, $n_{\text{vent}} = 1 - \eta_c y_{\text{in}}$, and $y_{\text{vent}} = (1 - \eta_c) y_{\text{in}} / (1 - \eta_c y_{\text{in}})$. Dividing $w_{\min}$ (in $\text{kJ/kmol}\ \text{CO}_2$) by the molar mass of carbon dioxide ($M_{\text{CO}_2} = 44.01\ \text{kg/kmol}$) gives the minimum specific work in $\text{kJ/kg}\ \text{CO}_2$ *(IPCC SRCCS 2005, Ch. 3; DOE/NETL)*.

Because $\ln y$ grows more negative as $y$ shrinks, **a more dilute gas always costs more minimum work per kilogram of $\text{CO}_2$ captured**. At $T_0 = 298.15\ \text{K}$ and 90 % capture of pure $\text{CO}_2$:
- IGCC shifted syngas at 38 mol % $\text{CO}_2$ requires $w_{\min} = 85.5\ \text{kJ/kg}\ \text{CO}_2$.
- Coal PC flue gas at 13 mol % $\text{CO}_2$ requires $w_{\min} = 153.4\ \text{kJ/kg}\ \text{CO}_2$.
- NGCC flue gas at 4 mol % $\text{CO}_2$ requires $w_{\min} = 222.2\ \text{kJ/kg}\ \text{CO}_2$, which is 45 % higher than coal.

Real separation plants consume roughly four to six times this thermodynamic floor because of finite driving forces in absorbers, heat transfer temperature differences in reboilers, and pressure drops across packing. The ratio of the theoretical minimum work to the actual equivalent electrical work of separation $w_{\text{eq,sep}}$ defines the **second-law separation efficiency**:

$$\eta_{\text{II}} = \frac{w_{\min}}{w_{\text{eq,sep}}}$$

Commercial amine plants typically operate at $\eta_{\text{II}} \approx 18\ \text{to}\ 28\ \%$ *(NETL Baseline Vol. 1; IEAGHG)*.

![[ccus-01-flue-gas-min-work.webp|560]]
*Minimum thermodynamic work of $\text{CO}_2$ separation versus feed gas $\text{CO}_2$ mole fraction at $T_0 = 298.15\ \text{K}$ for 90 % and 95 % capture of pure $\text{CO}_2$. Computed from the Gibbs free energy of mixing.*

> [!tip] Quick fact
> NGCC produces less than half as much $\text{CO}_2$ per MWh as a coal plant (~0.35 vs ~0.85 t/MWh), so its total plant efficiency penalty is smaller even though its dilute flue gas costs more energy per kilogram of $\text{CO}_2$ separated.

---

## 2. The three capture pathways in thermal power plants

Every fossil-fueled power station puts carbon and oxygen together to release heat. Capture engineering splits into three architectural routes depending on **when** the carbon is separated from the nitrogen in the air: after combustion (post-combustion), before combustion (pre-combustion), or by removing nitrogen from the air before it ever enters the furnace (oxy-fuel combustion).

![[ccus-02-three-capture-pathways.webp|680]]
*Block comparison of the three primary $\text{CO}_2$ capture pathways in thermal power plants: post-combustion chemical scrubbing, pre-combustion IGCC physical absorption, and oxy-fuel combustion with cryogenic air separation. Compiled from IPCC SRCCS (2005) and NETL Baseline Vol. 1.*

> [!info] Post-combustion capture
> **Post-combustion capture** removes $\text{CO}_2$ from the flue gas downstream of the boiler or HRSG, at near-atmospheric pressure (0.1 MPa) and low $\text{CO}_2$ partial pressure (3 to 15 kPa). Because the partial pressure is too low for physical absorption, it relies on **chemical solvents** (aqueous amines) that form a weak chemical bond with $\text{CO}_2$ and require low-pressure steam to break that bond during regeneration *(IPCC SRCCS 2005, Ch. 3)*.

> [!info] Pre-combustion capture
> **Pre-combustion capture** converts the primary fuel into synthesis gas ($\text{CO} + \text{H}_2$) in a pressurized gasifier or reformer, shifts the $\text{CO}$ with steam into $\text{CO}_2 + \text{H}_2$, and removes the $\text{CO}_2$ at high pressure (2 to 4 MPa) and high concentration (35 to 40 mol %) before firing the remaining hydrogen-rich fuel in a combined-cycle gas turbine *(IPCC SRCCS 2005, Ch. 3; IEAGHG)*.

> [!info] Oxy-fuel combustion
> **Oxy-fuel combustion** separates oxygen from air in an air separation unit (ASU) upstream of the furnace and burns the fuel in a mixture of high-purity $\text{O}_2$ (95 to 99 %) and recycled flue gas. Removing nitrogen yields a flue gas composed mainly of $\text{CO}_2$ and $\text{H}_2\text{O}$; cooling the exhaust condenses out the water and leaves an 80 to 95 % dry $\text{CO}_2$ stream ready for purification and compression *(IPCC SRCCS 2005, Ch. 3; NETL)*.

**Comparison of the three capture pathways** *(IPCC SRCCS 2005; NETL Baseline Vol. 1; Rubin et al. 2015)*

| Feature | Post-Combustion | Pre-Combustion (IGCC) | Oxy-Fuel Combustion |
|---|---|---|---|
| **Applicable plants** | Existing & new Coal PC, NGCC | New Coal IGCC, natural gas reformers | New or heavily repowered PC, Allam cycle |
| **Retrofit feasibility** | High (end-of-pipe tie-in + steam tap) | Very low (requires gasifier & $\text{H}_2$ turbine) | Moderate (boiler air-leakage & FGR overhaul) |
| **$\text{CO}_2$ partial pressure** | Very low (3 to 15 kPa) | High (700 to 1,500 kPa) | High after condensation (80 to 95 kPa) |
| **Separation mechanism** | Chemical absorption (amines) | Physical absorption (Selexol, Rectisol) | Cryogenic ASU upstream + $\text{H}_2\text{O}$ condensation |
| **Dominant energy penalty** | LP steam extraction for reboiler | Gasification + WGS steam + ASU | Cryogenic ASU electric power (~200 to 250 kWh/t $\text{O}_2$) |
| **Net efficiency drop (HHV)** | 9 to 11 pts (PC); 6 to 8 pts (NGCC) | 6 to 8 pts (vs non-capture IGCC) | 8 to 10 pts (oxy-PC); low net penalty in Allam |

> [!tip] Quick fact
> Post-combustion amine scrubbing is the only commercially mature pathway that can be bolted onto an existing pulverized-coal boiler or NGCC HRSG without rebuilding the furnace or gas turbine.

---

## 3. Post-combustion chemical absorption and steam-cycle integration

Walk into a post-combustion capture island beside a thermal power plant and two vertical steel towers dominate the skyline. The first is the **absorber column**, often 30 to 45 meters tall and packed with corrugated stainless-steel structured packing. Cooled flue gas enters the bottom and flows upward while lean aqueous amine cascades downward over the packing and scrubs out 90 to 95 % of the $\text{CO}_2$. The second tower is the **stripper (regenerator)**, perched above a shell-and-tube **reboiler** heated by low-pressure steam tapped from the power plant's steam turbine. Without that continuous steam tap, the rich solvent never releases its $\text{CO}_2$ and the capture loop stalls; without deep upstream sulfur removal, the amine turns into irreversible heat-stable salts and fouls the reboiler tubes.

![[ccus-03-amine-ip-lp-integration.webp|680]]
*Post-combustion chemical absorption loop integrated with the IP/LP crossover of a thermal power plant steam turbine. Extracted steam supplies the reboiler heat duty $q_{\text{reb}}$ and returns as condensate to the feedwater heating train. Drawn from IEAGHG and Linnenberg et al. (2011).*

### 3.1 Chemistry and solvent choices

In a conventional 30 wt % aqueous **monoethanolamine (MEA)** system, $\text{CO}_2$ dissolves in water and reacts reversibly with the primary amine at 40 to 60 °C to form a carbamate ion:

$$2\,\text{RNH}_2 + \text{CO}_2 \rightleftharpoons \text{RNHCOO}^- + \text{RNH}_3^+ \quad (\Delta H_{\text{abs}} \approx -85\ \text{kJ/mol}\ \text{CO}_2)$$

Because the reaction is exothermic, low temperatures (40 to 50 °C) favor absorption in the absorber column. The $\text{CO}_2$-loaded (**rich**) solvent is pumped through a **lean/rich cross heat exchanger**, where hot regenerated solvent returning from the stripper preheats it to about 100 °C. Inside the stripper column (110 to 125 °C, 1.5 to 2.0 bar), the reboiler supplies heat to reverse the reaction, strip $\text{CO}_2$ overhead, and boil water vapor that sweeps $\text{CO}_2$ out of the packing. An overhead condenser cools the gas to knock out water and leaves a > 99 % pure $\text{CO}_2$ stream for the compressor.

The **specific reboiler duty** ($q_{\text{reb}}$, in $\text{MJ}_{\text{th}}/\text{kg}\ \text{CO}_2$) is the sum of three thermal loads:
1. **Heat of desorption** (breaking the chemical $\text{CO}_2$-amine bond).
2. **Sensible heat** (raising the rich solvent temperature across the lean/rich exchanger approach).
3. **Heat of vaporization** (generating stripping water vapor in the stripper).

First-generation 30 wt % MEA requires $q_{\text{reb}} \approx 3.6\ \text{to}\ 4.0\ \text{MJ}_{\text{th}}/\text{kg}\ \text{CO}_2$. Modern proprietary solvents such as Mitsubishi Heavy Industries **KS-1 / KS-21** (sterically hindered amines) and Shell **Cansolv DC-103** lower the heat of reaction and increase cyclic loading capacity. Those improvements cut $q_{\text{reb}}$ to **2.4 to 3.0 $\text{MJ}_{\text{th}}/\text{kg}\ \text{CO}_2$** *(IEAGHG; NETL Baseline Vol. 1)*.

### 3.2 Flue gas pretreatment requirements

Amine solvents degrade rapidly when exposed to acid gases and oxygen in raw flue gas:
- Sulfur dioxide ($\text{SO}_2$) reacts irreversibly with amines to form **heat-stable salts (HSS)** that cannot be regenerated in the reboiler. Coal plants must run a high-efficiency wet FGD unit plus a caustic polishing direct-contact cooler (DCC) to push $\text{SO}_2$ below **10 ppmv** (and often below 2 to 5 ppmv for advanced amines) *(IEAGHG; Linnenberg et al. 2011)*.
- Flue gas temperature leaving the FGD or HRSG (60 to 120 °C) must drop in the DCC to **40 to 45 °C** before the absorber, because higher temperatures shift the absorption equilibrium backward and raise solvent vapor losses.
- Fly ash causes foaming in the packing, and $\text{NO}_2$ promotes oxidative amine degradation and nitrosamine formation, so selective catalytic reduction (SCR) and electrostatic precipitators or baghouses sit upstream.

### 3.3 Steam-cycle integration at the IP/LP crossover

The reboiler operates at 120 to 125 °C, so saturated condensing steam at roughly **130 to 140 °C (2.7 to 3.6 bar)** provides the 10 to 15 °C pinch temperature difference needed across the reboiler tubes. In a utility steam turbine ([[Steam Power Plant Layout, Circuits and Components]]), the **IP/LP crossover pipe** sits at 3.5 to 6.0 bar and is the standard extraction point.

Because steam extracted at the IP/LP crossover never expands through the low-pressure (LP) turbine to the condenser (~5 to 10 kPa), the plant loses electrical output. The required reboiler thermal duty is:

$$\dot Q_{\text{reb}} = \dot m_{\text{CO}_2,\text{cap}} \, q_{\text{reb}}$$

The extracted steam mass flow rate $\dot m_{s,\text{ext}}$ is fixed by the energy balance on the reboiler, where steam enters at enthalpy $h_{\text{ext}}$ and leaves as saturated condensate at $h_{\text{reb,out}}$:

$$\dot m_{s,\text{ext}} = \frac{\dot Q_{\text{reb}}}{h_{\text{ext}} - h_{\text{reb,out}}}$$

The lost electrical power in the LP turbine is:

$$\Delta \dot W_{\text{steam}} = \dot m_{s,\text{ext}} \left( h_{\text{ext}} - h_{\text{LP,out}} \right) \eta_{\text{mg}}$$

where $h_{\text{LP,out}}$ is the enthalpy of steam at the LP turbine exhaust and $\eta_{\text{mg}}$ is the mechanical-generator efficiency (~0.98). Engineers summarize this steam-to-electricity trade-off with the **power loss factor (PLF)**, also called the equivalent work factor:

$$\text{PLF} = \frac{\Delta \dot W_{\text{steam}}}{\dot Q_{\text{reb}}} \approx 0.20\ \text{to}\ 0.26\ \frac{\text{MW}_e}{\text{MW}_{\text{th}}}$$

If the IP/LP crossover pressure is higher than the reboiler needs (for example, 5.5 bar when the reboiler needs 3.2 bar), throttling the extracted steam across a valve wastes exergy; installing a small **back-pressure letdown turbine** on the extraction line recovers part of that pressure drop as electricity. A **pressure-maintaining valve (PMV)** stays in the crossover upstream of the LP turbine to keep extraction pressure stable during part-load operation *(Linnenberg et al. 2011)*.

> [!note] Commercial operating lessons: Boundary Dam Unit 3 and Petra Nova
> Two commercial-scale coal post-combustion projects proved the hardware at utility scale. **Boundary Dam Unit 3** (SaskPower, Canada, 2014) retrofitted a 140 MW lignite unit with Shell Cansolv capture; net output dropped to about **115 to 120 MW** while capturing up to 1 Mt $\text{CO}_2$/yr (~90 % of unit emissions) for EOR and saline storage *(SaskPower)*. **Petra Nova** (Texas, USA, 2017) took a different thermal integration route on a 240 MW slipstream of the W. A. Parish coal station: instead of tapping the main coal steam turbine, it installed a dedicated 75 MW natural-gas-fired cogeneration turbine with an HRSG to supply steam and power for its MHI KS-1 capture unit; the plant captured 1.4 Mt $\text{CO}_2$/yr for EOR *(U.S. DOE / NETL)*.

> [!tip] Quick fact
> Every 1 $\text{MW}_{\text{th}}$ of steam extracted from the IP/LP crossover for the amine reboiler costs roughly **0.20 to 0.26 $\text{MW}_e$** of lost LP turbine electrical output.

---

## 4. Pre-combustion IGCC capture and oxy-fuel cycles

### 4.1 Pre-combustion capture in IGCC plants

Recall from [[Combined Cycle Power Plants#5. Coal-based combined cycle plants|Section 5 of Combined Cycle Power Plants]] that an **integrated gasification combined cycle (IGCC)** converts coal into synthesis gas ($\text{CO} + \text{H}_2$) inside a pressurized gasifier before burning it in a gas turbine. Adding pre-combustion $\text{CO}_2$ capture inserts two chemical stages between the gasifier and the gas turbine combustor *(IEAGHG; IPCC SRCCS 2005, Ch. 3)*:

1. **Water-gas shift (WGS) reactor:** steam is added to the syngas over a catalyst (cobalt-molybdenum for sour shift before sulfur removal, or iron-chromium for sweet shift after sulfur removal) to convert carbon monoxide into carbon dioxide and extra hydrogen:
   $$\text{CO} + \text{H}_2\text{O} \rightleftharpoons \text{CO}_2 + \text{H}_2 \quad (\Delta H^\circ_{298} = -41.2\ \text{kJ/mol})$$
2. **Physical solvent acid-gas removal (AGR):** because the shifted syngas sits at **2 to 4 MPa** and contains **35 to 40 mol % $\text{CO}_2$**, its $\text{CO}_2$ partial pressure exceeds 700 kPa. At that high partial pressure, **physical solvents** such as **Selexol** (dimethyl ethers of polyethylene glycol) or **Rectisol** (chilled methanol at $-40\ ^\circ\text{C}$) absorb $\text{CO}_2$ and $\text{H}_2\text{S}$ by Henry's law without forming chemical bonds. Regenerating a physical solvent only requires flashing the liquid down in pressure stages rather than boiling a steam reboiler, which sharply cuts thermal energy loss.

The cleaned fuel gas leaving the AGR unit is **85 to 95 % hydrogen** (diluted with nitrogen from the ASU or steam to control flame temperature and $\text{NO}_x$) and fires the topping gas turbine of the combined cycle. Because the $\text{CO}_2$ flashes off the Selexol drum at intermediate pressures (up to 0.5 to 1.5 MPa instead of 0.1 MPa), the downstream $\text{CO}_2$ compressor also uses less power than a post-combustion compressor. The penalty in IGCC capture shifts away from reboiler steam and into the **exothermic loss of the WGS reaction** (~8 to 10 % of syngas heating value degrades to medium-grade steam), WGS steam consumption, and $\text{H}_2$ gas-turbine firing modifications.

### 4.2 Oxy-fuel combustion and flue gas recycle

In an oxy-fuel pulverized-coal boiler, the air intake fan is replaced by a **cryogenic air separation unit (ASU)** that cools air to $-185\ ^\circ\text{C}$ and distills it into 95 to 99 % pure $\text{O}_2$ and vented $\text{N}_2$. Burning coal in pure oxygen without nitrogen would push adiabatic flame temperatures above 3,000 °C and melt the boiler waterwalls. To restore normal furnace heat transfer and keep flame temperatures around 1,600 to 1,800 °C, roughly **65 to 75 % of the cooled flue gas** ($\text{CO}_2$-rich) is looped back to the burners as **flue gas recycle (FGR)**.

The remaining 25 to 35 % net exhaust is cooled in a direct-contact condenser to remove water vapor, then sent to a **gas purification unit (GPU)** (a low-temperature partial-condensation train) that strips non-condensable impurities ($\text{N}_2$, $\text{O}_2$, $\text{Ar}$) to achieve > 95 % $\text{CO}_2$ purity. There is **no amine solvent and no reboiler steam extraction**. Instead, the largest single power load is the cryogenic ASU, which consumes **200 to 250 $\text{kWh}_e/\text{t}\ \text{O}_2$** and takes roughly **5 to 6 percentage points** off net plant efficiency, plus another 3 points for the GPU and $\text{CO}_2$ compression *(IPCC SRCCS 2005, Ch. 3; Rubin et al. 2015)*.

### 4.3 The Allam-Fetvedt supercritical $\text{CO}_2$ oxy-combustion cycle

Conventional steam and combined-cycle plants treat $\text{CO}_2$ as an unwanted exhaust gas to be scrubbed after power generation. The **Allam-Fetvedt cycle** flips the architecture by making **supercritical $\text{CO}_2$ ($\text{sCO}_2$)** the working fluid of a high-pressure, recuperated semi-closed Brayton cycle.

![[ccus-04-allam-igcc-comparison.webp|680]]
*Allam-Fetvedt transcritical supercritical $\text{CO}_2$ oxy-combustion cycle. Roughly 95 % of the $\text{CO}_2$ recirculates at up to 30 MPa; the net combustion-derived $\text{CO}_2$ (~3 to 5 % slipstream) exits directly at pipeline pressure without a separate capture island. Adapted from Allam et al. / NET Power.*

Inside the pressurized oxy-combustor, natural gas (or coal syngas) burns with 99.5 % pure $\text{O}_2$ from a cryogenic ASU inside a massive stream of recycled hot $\text{sCO}_2$ (~95 % of total mass flow) at **~30 MPa** and **~1,150 °C**. The mixture (~97 % $\text{CO}_2$, 3 % $\text{H}_2\text{O}$) expands through a single compact $\text{sCO}_2$ turbine across a pressure ratio of 6 to 12 and exhausts at roughly 3 MPa and 700 °C. That hot exhaust flows through a **multi-stream recuperator** that preheats the returning high-pressure $\text{CO}_2$ recycle stream, then cools below 65 °C so combustion water condenses out as liquid. The remaining dry $\text{CO}_2$ is compressed to ~8 MPa, cooled into the dense liquid-like phase (> 500 $\text{kg/m}^3$), and **pumped** to 30 MPa. Because the specific heat capacity of high-pressure $\text{CO}_2$ is much higher than that of low-pressure $\text{CO}_2$ near the critical point, low-grade compression heat from the ASU (100 to 400 °C) is fed into the cold end of the recuperator to balance the heat exchanger.

A slipstream equal to the net $\text{CO}_2$ formed by combustion (~3 to 5 % of the loop flow) is tapped directly off the high-pressure discharge at pipeline pressure, achieving **near-100 % capture** with projected natural-gas net efficiencies of **55 to 59 % (LHV)** (roughly 50 to 53 % HHV) *(Allam et al.; NET Power)*.

> [!tip] Quick fact
> Physical solvents (Selexol, Rectisol) work in IGCC pre-combustion because shifted syngas has a high $\text{CO}_2$ partial pressure (> 700 kPa); they fail on atmospheric flue gas where chemical amines are required.

---

## 5. $\text{CO}_2$ compression, transport, utilization, and geological storage

### 5.1 Phase behavior and compression to dense phase

Pure $\text{CO}_2$ leaving an amine stripper sits near 0.15 to 0.20 MPa and 40 °C as a low-density gas (~3 $\text{kg/m}^3$). Pumping a low-density gas hundreds of kilometers through a pipeline would require huge pipe diameters and massive booster stations. Instead, capture plants compress $\text{CO}_2$ past its **critical point** ($P_c = 7.38\ \text{MPa}$, $T_c = 31.1\ ^\circ\text{C}$) into the **supercritical (dense) phase** at **11 to 15 MPa**, where its density jumps to **600 to 800 $\text{kg/m}^3$** (close to liquid water) while its viscosity remains gas-like.

> [!info] Supercritical (dense-phase) $\text{CO}_2$
> Above its critical pressure ($7.38\ \text{MPa}$) and critical temperature ($31.1\ ^\circ\text{C}$), $\text{CO}_2$ exists as a single **supercritical fluid** with no distinct liquid-vapor phase boundary. Pipelines operate above 8.5 to 11 MPa (typically 11 to 15 MPa) to keep a safety margin above the critical pressure and avoid destructive two-phase slugging *(IPCC SRCCS 2005, Ch. 4)*.

**Multistage intercooled compression plus dense-phase pumping.** Compressing $\text{CO}_2$ from 0.16 MPa to 15 MPa in a single stage would produce extreme discharge temperatures and huge work input. Industrial $\text{CO}_2$ trains use **4 to 6 integrally geared centrifugal compressor stages with intercooling** (cooling back to ~35 to 40 °C after each stage) up to **7.5 to 8.5 MPa**. For $N$ equal-pressure-ratio stages with ideal stage ratio $r_p = (P_{\text{int}}/P_1)^{1/N}$, average compressibility factor $Z_{\text{avg}}$, and isentropic efficiency $\eta_c$, the specific compressor work is:

$$w_{\text{comp}} = \frac{N}{\eta_c} \left( \frac{k}{k - 1} \right) Z_{\text{avg}} R_{\text{CO}_2} T_{\text{in}} \left[ r_p^{(k-1)/k} - 1 \right]$$

where $R_{\text{CO}_2} = R_u / M_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$ and $k \approx 1.29$. Once the $\text{CO}_2$ crosses 8.0 MPa and is cooled into the dense phase ($\rho \approx 700\ \text{to}\ 750\ \text{kg/m}^3$), a **multistage centrifugal liquid pump** boosts the pressure from 8.0 MPa to 15.0 MPa for a tiny fraction of the work:

$$w_{\text{pump}} = \frac{P_{\text{final}} - P_{\text{int}}}{\rho_{\text{dense}} \, \eta_p}$$

Total compression and pumping energy for post-combustion $\text{CO}_2$ is typically **80 to 110 $\text{kWh}_e/\text{t}\ \text{CO}_2$** ($0.29\ \text{to}\ 0.40\ \text{MJ}_e/\text{kg}\ \text{CO}_2$) *(NETL Baseline Vol. 1; IPCC SRCCS 2005, Ch. 4)*.

**Dehydration and corrosion control.** Free liquid water mixed with high-pressure $\text{CO}_2$ forms **carbonic acid** ($\text{H}_2\text{CO}_3$), which corrodes carbon-steel pipelines at millimeters per year, and can form solid ice-like **$\text{CO}_2$ clathrate hydrates** that plug valves. A triethylene glycol (TEG) or molecular-sieve dehydrator sits between compression stages (typically around 2.5 to 3.5 MPa, where water solubility in $\text{CO}_2$ reaches a minimum) to dry the gas below **50 ppmv $\text{H}_2\text{O}$** *(IPCC SRCCS 2005, Ch. 4)*.

![[ccus-05-co2-phase-compression-trapping.webp|700]]
*Left: $\text{CO}_2$ pressure-temperature phase diagram showing the critical point (31.1 °C, 7.38 MPa), 4-stage intercooled compression to 8 MPa, and dense-phase pumping to 15 MPa. Right: relative contribution of the four geological storage trapping mechanisms over 1 to 10,000 years (adapted from IPCC SRCCS 2005, Ch. 5).*

### 5.2 Utilization vs. permanent geological storage

Captured $\text{CO}_2$ can be routed to **utilization (CCU)** or **geological storage (CCS)**:
- In **enhanced oil recovery ($\text{CO}_2$-EOR)**, supercritical $\text{CO}_2$ is injected into mature oil fields where it mixes with crude oil, lowers oil viscosity, and swells the oil so more flows to production wells. Roughly 0.3 to 0.6 t of $\text{CO}_2$ remains trapped underground per barrel of oil recovered, and oil sales provided the revenue stream that financed Boundary Dam and Petra Nova *(IEA 2020)*.
- In **chemical and fuel synthesis**, combining $\text{CO}_2$ with ammonia makes urea fertilizer, while combining $\text{CO}_2$ with electrolytic green hydrogen makes synthetic methanol or aviation fuel (e-fuels). Synthetic fuels release their $\text{CO}_2$ back to the air when burned, so they recycle carbon rather than permanently removing it.
- In **mineralization and concrete curing**, reacting $\text{CO}_2$ with alkaline industrial wastes (steel slag, fly ash) or fresh concrete locks carbon permanently into solid calcium and magnesium carbonates.

Because global power-plant emissions (over 13 Gt $\text{CO}_2$/yr) vastly exceed industrial chemical demand, large-scale decarbonization relies on **deep geological storage** in **deep saline aquifers** (the largest global capacity) or **depleted oil and gas reservoirs**. Injection wells target porous sandstone or carbonate formations at depths **greater than 800 m**. Under normal hydrostatic (~10 MPa/km) and geothermal (~25 to 30 °C/km) gradients, depths beyond 800 m keep $\text{CO}_2$ above its critical point (7.38 MPa, 31.1 °C), maintaining a high density (~600 to 700 $\text{kg/m}^3$) that maximizes pore-space storage and lowers upward buoyancy force.

Once injected, four physical and chemical mechanisms lock the $\text{CO}_2$ underground in order of increasing permanence *(IPCC SRCCS 2005, Ch. 5)*:
1. **Structural and stratigraphic trapping (immediate):** an impermeable shale or evaporite **caprock** above the reservoir physically blocks buoyant $\text{CO}_2$ from rising.
2. **Residual (capillary) trapping (years to decades):** as the $\text{CO}_2$ plume migrates, tiny disconnected droplets snap off and lock inside microscopic rock pores by capillary forces.
3. **Solubility trapping (decades to centuries):** $\text{CO}_2$ dissolves into the salty formation brine; $\text{CO}_2$-saturated brine is slightly denser than fresh brine, so it sinks downward instead of rising.
4. **Mineral trapping (centuries to millennia):** dissolved $\text{CO}_2$ reacts with calcium, magnesium, and iron minerals in the host rock to precipitate solid carbonate rock permanently.

> [!tip] Quick fact
> $\text{CO}_2$ critical point: **$P_c = 7.38\ \text{MPa}$, $T_c = 31.1\ ^\circ\text{C}$**. Storage reservoirs must sit deeper than **800 m** so hydrostatic pressure keeps $\text{CO}_2$ in the dense supercritical state.

---

## 6. Plant energy penalty, efficiency derating, and CCUS economics

### 6.1 Thermodynamic accounting of the energy penalty

For a reference thermal power plant receiving fuel thermal input $\dot Q_{\text{fuel}}$ and delivering net electrical power $\dot W_{\text{ref}}$ at net efficiency $e_{\text{ref}} = \dot W_{\text{ref}} / \dot Q_{\text{fuel}}$, adding a CCUS island imposes three direct power penalties:

$$\Delta \dot W_{\text{total}} = \Delta \dot W_{\text{steam}} + \dot W_{\text{comp}} + \dot W_{\text{aux}}$$

where $\Delta \dot W_{\text{steam}}$ is lost turbine work from steam extraction (or ASU power in oxy-fuel), $\dot W_{\text{comp}}$ is $\text{CO}_2$ compression and dense-phase pumping power, and $\dot W_{\text{aux}}$ covers flue gas booster blowers, solvent circulation pumps, and extra cooling-tower fans. Keeping fuel input constant, the new net output and net thermal efficiency are:

$$\dot W_{\text{CCS}} = \dot W_{\text{ref}} - \Delta \dot W_{\text{total}}, \qquad e_{\text{CCS}} = \frac{\dot W_{\text{CCS}}}{\dot Q_{\text{fuel}}}$$

The **efficiency penalty** is reported in **percentage points**:

$$\Delta e = e_{\text{ref}} - e_{\text{CCS}}$$

To deliver the **same net electrical output** as the reference plant, a capture-equipped plant must burn more fuel per net MWh generated. That **fuel-input energy penalty** (fractional increase in fuel per net MWh) is:

$$\text{Fuel penalty} = \frac{e_{\text{ref}}}{e_{\text{CCS}}} - 1 = \frac{\Delta e}{e_{\text{CCS}}}$$

Notice the denominator is $e_{\text{CCS}}$, not $e_{\text{ref}}$. If a coal plant drops from 40 % to 30 % efficiency ($\Delta e = 10$ percentage points), its fuel consumption per net MWh rises by $40/30 - 1 = 33.3\ \%$ (not 25 %).

![[ccus-06-energy-penalty-breakdown.webp|640]]
*Net thermal efficiency (HHV) and component breakdown of the energy penalty at 90 % $\text{CO}_2$ capture across supercritical PC, NGCC, coal IGCC, and oxy-fuel PC power plants. Compiled from NETL Baseline Vol. 1 and Rubin et al. (2015).*

### 6.2 $\text{CO}_2$ captured vs. $\text{CO}_2$ avoided

Because a CCUS plant burns extra fuel to power its own capture and compression island, **the mass of $\text{CO}_2$ captured per net MWh is always greater than the net $\text{CO}_2$ emissions avoided per MWh** relative to a non-capture plant.

Let $E_{\text{ref}}$ and $E_{\text{CCS}}$ be the specific $\text{CO}_2$ emission rates (in $\text{t CO}_2/\text{MWh}$) of the reference plant and the capture plant, and let $C_{\text{cap}}$ be the $\text{CO}_2$ captured per net MWh ($\text{t CO}_2/\text{MWh}$):

$$E_{\text{ref}} = \frac{3.6 \, \dot m_{\text{CO}_2,\text{gen}}}{\dot W_{\text{ref}}}, \qquad E_{\text{CCS}} = \frac{3.6 \, (1 - \eta_c)\,\dot m_{\text{CO}_2,\text{gen}}}{\dot W_{\text{CCS}}}, \qquad C_{\text{cap}} = \frac{3.6 \, \eta_c\,\dot m_{\text{CO}_2,\text{gen}}}{\dot W_{\text{CCS}}}$$

(The factor $3.6$ converts $\text{kg/s}$ per $\text{MW}$ into $\text{t/MWh}$, since $3600\ \text{s/h} \div 1000\ \text{kg/t} = 3.6$.)

The **$\text{CO}_2$ avoided per net MWh** is the net reduction in atmospheric emissions per unit of useful electricity delivered:

$$C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$$

Because $E_{\text{CCS}}$ includes the uncaptured 10 % of the *extra* fuel burned to run the capture unit, a **90 % capture rate** yields only **85 to 89 % net $\text{CO}_2$ avoidance** per MWh (lower for coal because coal's efficiency penalty is larger, higher for NGCC).

### 6.3 Cost of $\text{CO}_2$ captured vs. cost of $\text{CO}_2$ avoided

In [[Power Plant Economics]], competing plants are compared using the **levelized cost of electricity (LCOE)** in USD/MWh. Two carbon-cost metrics appear in engineering reports, and confusing them is a classic mistake *(Rubin et al. 2015; IPCC SRCCS 2005)*:

> [!info] Cost of $\text{CO}_2$ captured vs. Cost of $\text{CO}_2$ avoided
> $$\text{Cost of CO}_2\text{ captured} = \frac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{C_{\text{cap}}} \quad \left(\frac{\text{USD}}{\text{t CO}_2\text{ captured}}\right)$$
> $$\text{Cost of CO}_2\text{ avoided} = \frac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{E_{\text{ref}} - E_{\text{CCS}}} \quad \left(\frac{\text{USD}}{\text{t CO}_2\text{ avoided}}\right)$$
>
> **Cost of $\text{CO}_2$ captured** measures the price needed to sell captured $\text{CO}_2$ as a commodity (for example, to an EOR operator). **Cost of $\text{CO}_2$ avoided** measures the carbon tax or credit needed to make building the CCUS plant break even against the reference plant without capture. Because $C_{\text{cap}} > E_{\text{ref}} - E_{\text{CCS}}$, **cost of $\text{CO}_2$ avoided is always higher than cost of $\text{CO}_2$ captured** *(Rubin et al. 2015, p. 381)*.

**Benchmark performance and cost comparison (90 % capture)** *(NETL Baseline Vol. 1; Rubin et al. 2015)*

| Metric (HHV basis) | Supercritical Coal PC | Natural Gas Combined Cycle (NGCC) | Coal IGCC (Pre-Combustion) |
|---|---|---|---|
| **Ref. net efficiency, $e_{\text{ref}}$ (%)** | 39 to 41 | 54 to 58 | 39 to 40 |
| **CCS net efficiency, $e_{\text{CCS}}$ (%)** | 29 to 31 | 47 to 51 | 32 to 33 |
| **Efficiency penalty, $\Delta e$ (pts)** | 9 to 11 | 6 to 8 | 6 to 8 |
| **Ref. emissions, $E_{\text{ref}}$ (t/MWh)** | 0.80 to 0.86 | 0.32 to 0.36 | 0.80 to 0.85 |
| **CCS emissions, $E_{\text{CCS}}$ (t/MWh)** | 0.10 to 0.12 | 0.036 to 0.042 | 0.095 to 0.11 |
| **Net $\text{CO}_2$ avoided per MWh (%)** | 85 to 87 | 88 to 89 | 86 to 88 |
| **Typical cost of $\text{CO}_2$ avoided (USD/t)** | 60 to 85 | 75 to 110 | 65 to 95 |

> [!tip] Quick fact
> NGCC has a lower LCOE increase per MWh than coal PC, yet its **cost per tonne of $\text{CO}_2$ avoided** is often higher because natural gas has less than half as much $\text{CO}_2$ per MWh in the denominator ($E_{\text{ref}} - E_{\text{CCS}}$).

---

## 7. Worked examples

All four examples below are built directly on the governing equations of Sections 1 to 6 and verified numerically in Python.

> [!example] Worked Example 1. Minimum work of separation and second-law efficiency (Coal PC vs. NGCC)
> Compare the minimum thermodynamic work of separating 90 % of the $\text{CO}_2$ as a pure product ($y_p = 1.0$) at $T_0 = 298.15\ \text{K}$ from (a) pulverized-coal flue gas with $y_{\text{in}} = 0.13$ (13 mol % dry) and (b) NGCC flue gas with $y_{\text{in}} = 0.04$ (4 mol % dry). Then (c) find the second-law separation efficiency $\eta_{\text{II}}$ of an MEA capture unit on the coal plant if its specific reboiler duty is $q_{\text{reb}} = 3{,}600\ \text{kJ}_{\text{th}}/\text{kg}\ \text{CO}_2$ and the steam-cycle power loss factor is $\text{PLF} = 0.22\ \text{kW}_e/\text{kW}_{\text{th}}$ (excluding compression).
>
> **Basis.** Ideal binary gas mixture ($\text{CO}_2$ + $\text{N}_2$), $R_u = 8.3145\ \text{kJ/(kmol}\cdot\text{K)}$, $M_{\text{CO}_2} = 44.01\ \text{kg/kmol}$, basis = 1 kmol feed gas.
>
> **Part (a): Coal PC flue gas ($y_{\text{in}} = 0.13$, $\eta_c = 0.90$)**
>
> Captured $\text{CO}_2$ moles per kmol feed:
> $$n_{\text{cap}} = \eta_c \, y_{\text{in}} = 0.90 \times 0.13 = 0.1170\ \text{kmol}$$
>
> Vent stream moles and vent $\text{CO}_2$ mole fraction:
> $$n_{\text{vent}} = 1 - 0.1170 = 0.8830\ \text{kmol}$$
> $$y_{\text{vent}} = \frac{(1 - 0.90)(0.13)}{0.8830} = \frac{0.0130}{0.8830} = 0.01472$$
>
> Entropy-of-mixing terms:
> $$y_{\text{in}}\ln y_{\text{in}} + (1 - y_{\text{in}})\ln(1 - y_{\text{in}}) = 0.13\ln(0.13) + 0.87\ln(0.87) = -0.38637$$
> $$y_{\text{vent}}\ln y_{\text{vent}} + (1 - y_{\text{vent}})\ln(1 - y_{\text{vent}}) = 0.01472\ln(0.01472) + 0.98528\ln(0.98528) = -0.07668$$
>
> Minimum work per kmol and per kg of $\text{CO}_2$ captured:
> $$w_{\min,\text{coal}} = \frac{8.3145 \times 298.15}{0.1170} \left[ 0.8830(-0.07668) - (-0.38637) \right] = 21{,}187.7 \times 0.31866 = 6{,}751.3\ \text{kJ/kmol}$$
> $$w_{\min,\text{coal}} = \frac{6{,}751.3\ \text{kJ/kmol}}{44.01\ \text{kg/kmol}} = 153.40\ \text{kJ/kg}\ \text{CO}_2$$
>
> **Part (b): NGCC flue gas ($y_{\text{in}} = 0.04$, $\eta_c = 0.90$)**
>
> $$n_{\text{cap}} = 0.90 \times 0.04 = 0.0360\ \text{kmol}, \qquad n_{\text{vent}} = 0.9640\ \text{kmol}, \qquad y_{\text{vent}} = \frac{0.0040}{0.9640} = 0.004149$$
>
> $$y_{\text{in}}\ln y_{\text{in}} + (1 - y_{\text{in}})\ln(1 - y_{\text{in}}) = 0.04\ln(0.04) + 0.96\ln(0.96) = -0.16794$$
> $$y_{\text{vent}}\ln y_{\text{vent}} + (1 - y_{\text{vent}})\ln(1 - y_{\text{vent}}) = 0.004149\ln(0.004149) + 0.995851\ln(0.995851) = -0.02689$$
>
> $$w_{\min,\text{NGCC}} = \frac{8.3145 \times 298.15}{0.0360} \left[ 0.9640(-0.02689) - (-0.16794) \right] = 9{,}779.0\ \text{kJ/kmol}$$
> $$w_{\min,\text{NGCC}} = \frac{9{,}779.0\ \text{kJ/kmol}}{44.01\ \text{kg/kmol}} = 222.20\ \text{kJ/kg}\ \text{CO}_2$$
>
> Ratio: $222.20 / 153.40 = 1.448$ (NGCC requires 44.8 % more minimum work per kg of $\text{CO}_2$).
>
> **Part (c): Second-law separation efficiency on the coal plant**
>
> Equivalent electrical work consumed by the amine reboiler:
> $$w_{\text{eq,sep}} = q_{\text{reb}} \times \text{PLF} = 3{,}600\ \text{kJ}_{\text{th}}/\text{kg} \times 0.22\ \text{kJ}_e/\text{kJ}_{\text{th}} = 792.0\ \text{kJ}_e/\text{kg}\ \text{CO}_2$$
>
> $$\eta_{\text{II}} = \frac{w_{\min,\text{coal}}}{w_{\text{eq,sep}}} = \frac{153.40}{792.0} = 0.1937 = 19.37\ \%$$
>
> > [!success] Answer
> > (a) Coal PC: $w_{\min} = \mathbf{153.4\ \text{kJ/kg}\ \text{CO}_2}$ ($6{,}751\ \text{kJ/kmol}$).
> > (b) NGCC: $w_{\min} = \mathbf{222.2\ \text{kJ/kg}\ \text{CO}_2}$ ($9{,}779\ \text{kJ/kmol}$), 44.8 % higher.
> > (c) Second-law separation efficiency: $\eta_{\text{II}} = \mathbf{19.4\ \%}$.

---

> [!example] Worked Example 2. Post-combustion amine integration on a 500 MW coal power plant
> A supercritical pulverized-coal power plant delivers $\dot W_{\text{ref}} = 500\ \text{MW}_e$ net at a net thermal efficiency $e_{\text{ref}} = 40.0\ \%$ (HHV). The coal produces $0.095\ \text{kg CO}_2/\text{MJ}_{\text{th}}$ (HHV). A post-combustion advanced-amine unit captures $\eta_c = 90\ \%$ of the $\text{CO}_2$ with a specific reboiler duty $q_{\text{reb}} = 3.20\ \text{MJ}_{\text{th}}/\text{kg}\ \text{CO}_2$. Steam is extracted at the IP/LP crossover with $h_{\text{ext}} = 2{,}817.6\ \text{kJ/kg}$ (0.4 MPa, 180 °C) and returns from the reboiler as saturated liquid at $h_{\text{reb,out}} = 584.3\ \text{kJ/kg}$ (0.35 MPa). Had that steam stayed in the LP turbine, it would have expanded to $h_{\text{LP,out}} = 2{,}240.0\ \text{kJ/kg}$ ($\eta_{\text{mg}} = 0.98$). $\text{CO}_2$ compression requires $0.36\ \text{MJ}_e/\text{kg}\ \text{CO}_2$ ($100\ \text{kWh/t}$) and capture auxiliaries require $0.08\ \text{MJ}_e/\text{kg}\ \text{CO}_2$.
>
> Find: (a) $\text{CO}_2$ mass flow generated and captured, (b) reboiler thermal duty and extracted steam flow, (c) total power loss, net plant output, and net efficiency penalty, and (d) specific $\text{CO}_2$ captured and avoided per net MWh.
>
> **Basis.** Constant fuel thermal input $\dot Q_{\text{fuel}}$; IAPWS-IF97 enthalpies given; $1\ \text{MW} = 1\ \text{MJ/s}$.
>
> **Step 1. Fuel thermal input and $\text{CO}_2$ mass flows**
> $$\dot Q_{\text{fuel}} = \frac{\dot W_{\text{ref}}}{e_{\text{ref}}} = \frac{500\ \text{MW}}{0.40} = 1{,}250.0\ \text{MW}_{\text{th}}$$
> $$\dot m_{\text{CO}_2,\text{gen}} = 1{,}250.0\ \text{MJ/s} \times 0.095\ \text{kg/MJ} = 118.75\ \text{kg/s}$$
> $$\dot m_{\text{CO}_2,\text{cap}} = 0.90 \times 118.75\ \text{kg/s} = 106.875\ \text{kg/s}, \qquad \dot m_{\text{CO}_2,\text{emit}} = 11.875\ \text{kg/s}$$
>
> **Step 2. Reboiler thermal duty and IP/LP steam extraction flow**
> $$\dot Q_{\text{reb}} = 106.875\ \text{kg/s} \times 3.20\ \text{MJ}_{\text{th}}/\text{kg} = 342.00\ \text{MW}_{\text{th}}$$
> $$\dot m_{s,\text{ext}} = \frac{342{,}000\ \text{kJ/s}}{(2{,}817.6 - 584.3)\ \text{kJ/kg}} = \frac{342{,}000}{2{,}233.3} = 153.14\ \text{kg/s}$$
>
> **Step 3. Power penalties and net derated efficiency**
> Lost LP turbine electrical work:
> $$\Delta \dot W_{\text{steam}} = 153.14\ \text{kg/s} \times (2{,}817.6 - 2{,}240.0)\ \text{kJ/kg} \times 0.98 \div 1{,}000 = 86.68\ \text{MW}_e$$
> (Check: $\text{PLF} = 86.68 / 342.00 = 0.2535\ \text{MW}_e/\text{MW}_{\text{th}}$, right in the expected 0.20 to 0.26 band.)
>
> Compression and auxiliary electric loads:
> $$\dot W_{\text{comp}} = 106.875\ \text{kg/s} \times 0.36\ \text{MJ}_e/\text{kg} = 38.48\ \text{MW}_e$$
> $$\dot W_{\text{aux}} = 106.875\ \text{kg/s} \times 0.08\ \text{MJ}_e/\text{kg} = 8.55\ \text{MW}_e$$
>
> Total penalty, net output, and net efficiency:
> $$\Delta \dot W_{\text{total}} = 86.68 + 38.48 + 8.55 = 133.71\ \text{MW}_e \quad (26.74\ \%\text{ output loss})$$
> $$\dot W_{\text{CCS}} = 500.0 - 133.71 = 366.29\ \text{MW}_e$$
> $$e_{\text{CCS}} = \frac{366.29\ \text{MW}_e}{1{,}250.0\ \text{MW}_{\text{th}}} = 0.2930 = 29.30\ \%, \qquad \Delta e = 40.00 - 29.30 = 10.70\ \text{percentage points}$$
>
> **Step 4. Specific $\text{CO}_2$ emissions, captured, and avoided per net MWh**
> $$E_{\text{ref}} = \frac{3.6 \times 118.75}{500.0} = 0.8550\ \text{t/MWh}, \qquad E_{\text{CCS}} = \frac{3.6 \times 11.875}{366.29} = 0.1167\ \text{t/MWh}$$
> $$C_{\text{cap}} = \frac{3.6 \times 106.875}{366.29} = 1.0504\ \text{t/MWh}$$
> $$C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}} = 0.8550 - 0.1167 = 0.7383\ \text{t/MWh} \quad (86.35\ \%\text{ net reduction})$$
>
> > [!success] Answer
> > (a) $\dot m_{\text{CO}_2,\text{gen}} = \mathbf{118.75\ \text{kg/s}}$; $\dot m_{\text{CO}_2,\text{cap}} = \mathbf{106.88\ \text{kg/s}}$.
> > (b) $\dot Q_{\text{reb}} = \mathbf{342.0\ \text{MW}_{\text{th}}}$; $\dot m_{s,\text{ext}} = \mathbf{153.1\ \text{kg/s}}$.
> > (c) $\Delta \dot W_{\text{total}} = \mathbf{133.7\ \text{MW}_e}$; $\dot W_{\text{CCS}} = \mathbf{366.3\ \text{MW}_e}$; $e_{\text{CCS}} = \mathbf{29.30\ \%}$ ($\Delta e = \mathbf{10.70\ \text{pts}}$).
> > (d) $C_{\text{cap}} = \mathbf{1.050\ \text{t/MWh}}$; $C_{\text{avoid}} = \mathbf{0.738\ \text{t/MWh}}$ ($\mathbf{86.35\ \%}$ net reduction).

---

> [!example] Worked Example 3. 600 MW NGCC combined cycle with 90 % post-combustion CCUS
> A natural gas combined cycle plant (like the GT-ST layout in [[Combined Cycle Power Plants#3. The gas turbine-steam turbine combined cycle|Section 3 of Combined Cycle Power Plants]]) delivers $\dot W_{\text{ref}} = 600\ \text{MW}_e$ net at $e_{cc,\text{ref}} = 56.0\ \%$ (HHV). Natural gas has a carbon emission factor of $0.0503\ \text{kg CO}_2/\text{MJ}_{\text{th}}$ (HHV). A 90 % post-combustion capture and compression island imposes a total equivalent electrical work of $w_{\text{eq,tot}} = 1.35\ \text{MJ}_e/\text{kg}\ \text{CO}_2$ (covering HRSG steam extraction, large flue-gas booster fans, and $\text{CO}_2$ compression).
>
> Find: (a) $\text{CO}_2$ captured, (b) net output, net efficiency, and efficiency penalty in percentage points, (c) percentage increase in fuel input per net MWh, and (d) $\text{CO}_2$ captured and avoided per net MWh.
>
> **Basis.** Constant natural gas fuel input $\dot Q_{\text{fuel}}$.
>
> **Step 1. Fuel input and $\text{CO}_2$ mass flows**
> $$\dot Q_{\text{fuel}} = \frac{600\ \text{MW}}{0.56} = 1{,}071.43\ \text{MW}_{\text{th}}$$
> $$\dot m_{\text{CO}_2,\text{gen}} = 1{,}071.43\ \text{MJ/s} \times 0.0503\ \text{kg/MJ} = 53.893\ \text{kg/s}$$
> $$\dot m_{\text{CO}_2,\text{cap}} = 0.90 \times 53.893 = 48.504\ \text{kg/s}, \qquad \dot m_{\text{CO}_2,\text{emit}} = 5.389\ \text{kg/s}$$
>
> **Step 2. Power penalty, net efficiency, and fuel penalty**
> $$\Delta \dot W_{\text{total}} = 48.504\ \text{kg/s} \times 1.35\ \text{MJ}_e/\text{kg} = 65.48\ \text{MW}_e$$
> $$\dot W_{\text{CCS}} = 600.0 - 65.48 = 534.52\ \text{MW}_e$$
> $$e_{cc,\text{CCS}} = \frac{534.52\ \text{MW}_e}{1{,}071.43\ \text{MW}_{\text{th}}} = 0.4989 = 49.89\ \%, \qquad \Delta e = 56.00 - 49.89 = 6.11\ \text{percentage points}$$
> $$\text{Fuel penalty} = \frac{0.5600}{0.4989} - 1 = 0.1225 = 12.25\ \%\ \text{more fuel per net MWh}$$
>
> **Step 3. Specific emissions, captured, and avoided**
> $$E_{\text{ref}} = \frac{3.6 \times 53.893}{600.0} = 0.3234\ \text{t/MWh}, \qquad E_{\text{CCS}} = \frac{3.6 \times 5.389}{534.52} = 0.0363\ \text{t/MWh}$$
> $$C_{\text{cap}} = \frac{3.6 \times 48.504}{534.52} = 0.3267\ \text{t/MWh}$$
> $$C_{\text{avoid}} = 0.3234 - 0.0363 = 0.2871\ \text{t/MWh} \quad (88.77\ \%\text{ net reduction})$$
>
> > [!success] Answer
> > (a) $\dot m_{\text{CO}_2,\text{cap}} = \mathbf{48.50\ \text{kg/s}}$.
> > (b) $\dot W_{\text{CCS}} = \mathbf{534.5\ \text{MW}_e}$; $e_{cc,\text{CCS}} = \mathbf{49.89\ \%}$ ($\Delta e = \mathbf{6.11\ \text{pts}}$).
> > (c) Fuel penalty = $\mathbf{+12.25\ \%}$ per net MWh.
> > (d) $C_{\text{cap}} = \mathbf{0.327\ \text{t/MWh}}$; $C_{\text{avoid}} = \mathbf{0.287\ \text{t/MWh}}$ ($\mathbf{88.77\ \%}$ net reduction).

---

> [!example] Worked Example 4. Multistage $\text{CO}_2$ compression, dense-phase pumping, and avoided cost
> **(a)** Pure $\text{CO}_2$ leaves an amine stripper overhead condenser at $P_1 = 0.16\ \text{MPa}$ and is compressed in $N = 4$ equal-pressure-ratio intercooled stages to $P_{\text{int}} = 8.0\ \text{MPa}$ (just above the critical pressure $P_c = 7.38\ \text{MPa}$). Each stage enters at $T_{\text{in}} = 310\ \text{K}$ with $k = 1.29$, $Z_{\text{avg}} = 0.88$, $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$, and $\eta_c = 0.82$. After cooling into the dense phase ($\rho_{\text{dense}} = 720\ \text{kg/m}^3$), a multistage pump raises the pressure from $8.0\ \text{MPa}$ to $15.0\ \text{MPa}$ at $\eta_p = 0.78$. Find the total specific compression and pumping work in $\text{kJ/kg}$ and $\text{kWh/t}\ \text{CO}_2$.
>
> **(b)** For the coal plant in Worked Example 2 ($C_{\text{cap}} = 1.0504\ \text{t/MWh}$, $C_{\text{avoid}} = 0.7383\ \text{t/MWh}$), adding CCUS plus transport and storage raises the LCOE from $65.0\ \text{USD/MWh}$ to $112.0\ \text{USD/MWh}$. Compute both the cost of $\text{CO}_2$ captured and the cost of $\text{CO}_2$ avoided.
>
> **Basis.** Equal stage pressure ratios; incompressible dense-phase pumping; $1\ \text{kWh/t} = 3.6\ \text{kJ/kg}$.
>
> **Part (a): Compression and dense-phase pumping work**
> Stage pressure ratio:
> $$r_p = \left( \frac{8.0\ \text{MPa}}{0.16\ \text{MPa}} \right)^{1/4} = 50^{0.25} = 2.6591$$
>
> Exponent $(k - 1)/k = 0.29 / 1.29 = 0.22481$, and $k/(k - 1) = 4.4483$:
> $$w_{\text{stage,ideal}} = 4.4483 \times 0.88 \times 0.18892\ \text{kJ/(kg}\cdot\text{K)} \times 310\ \text{K} \times \left( 2.6591^{0.22481} - 1 \right)$$
> $$w_{\text{stage,ideal}} = 229.25 \times (1.24588 - 1) = 56.37\ \text{kJ/kg}$$
>
> Actual 4-stage compressor work:
> $$w_{\text{comp}} = \frac{4 \times 56.37\ \text{kJ/kg}}{0.82} = 275.00\ \text{kJ/kg}$$
>
> Dense-phase pump work from 8.0 to 15.0 MPa:
> $$w_{\text{pump}} = \frac{(15.0 - 8.0) \times 1{,}000\ \text{kPa}}{720\ \text{kg/m}^3 \times 0.78} = 12.46\ \text{kJ/kg}$$
>
> Total specific work:
> $$w_{\text{total}} = 275.00 + 12.46 = 287.46\ \text{kJ/kg} = \frac{287.46}{3.6} = 79.85\ \text{kWh/t}\ \text{CO}_2$$
>
> **Part (b): Cost of $\text{CO}_2$ captured vs. cost of $\text{CO}_2$ avoided**
> $$\Delta\text{LCOE} = 112.0 - 65.0 = 47.00\ \text{USD/MWh}$$
> $$\text{Cost of CO}_2\text{ captured} = \frac{47.00\ \text{USD/MWh}}{1.0504\ \text{t/MWh}} = 44.75\ \text{USD/t}\ \text{CO}_2$$
> $$\text{Cost of CO}_2\text{ avoided} = \frac{47.00\ \text{USD/MWh}}{0.7383\ \text{t/MWh}} = 63.66\ \text{USD/t}\ \text{CO}_2$$
>
> > [!success] Answer
> > (a) $w_{\text{comp}} = 275.0\ \text{kJ/kg}$, $w_{\text{pump}} = 12.5\ \text{kJ/kg}$; $w_{\text{total}} = \mathbf{287.5\ \text{kJ/kg}}$ ($\mathbf{79.9\ \text{kWh/t}\ \text{CO}_2}$).
> > (b) Cost of $\text{CO}_2$ captured = $\mathbf{44.75\ \text{USD/t}}$; Cost of $\text{CO}_2$ avoided = $\mathbf{63.66\ \text{USD/t}}$ (42.3 % higher).

---

## 8. Self-checks

> [!question]- 1. Why does separating 1 kg of $\text{CO}_2$ from NGCC flue gas have a higher thermodynamic minimum work than separating 1 kg from coal flue gas, even though NGCC has a smaller overall plant efficiency penalty?
> > [!success]- Answer
> > NGCC flue gas is much more dilute (3 to 4 mol % $\text{CO}_2$ vs. 12 to 14 mol % for coal), so the Gibbs free energy of unmixing per kg of $\text{CO}_2$ is about 45 % higher ($222$ vs. $153\ \text{kJ/kg}$). However, an NGCC plant burns methane (lower carbon per MJ) at a much higher base efficiency (~56 % vs. ~40 %), so it generates less than half as much $\text{CO}_2$ per MWh (~0.32 vs. ~0.85 t/MWh). Multiplying a slightly higher work per kg by less than half the mass flow yields a smaller overall efficiency drop (6 to 8 pts vs. 9 to 11 pts).

> [!question]- 2. Why cannot physical solvents like Selexol or Rectisol replace chemical amines on an atmospheric pulverized-coal boiler?
> > [!success]- Answer
> > Physical solvent loading follows Henry's law and scales directly with $\text{CO}_2$ partial pressure. In an atmospheric PC boiler, $\text{CO}_2$ partial pressure is only 12 to 15 kPa, so physical solvents hold almost no $\text{CO}_2$ and would require impractical circulation rates. Chemical amines bond chemically with $\text{CO}_2$ and maintain high loading even at low partial pressure. Physical solvents are practical in IGCC pre-combustion because shifted syngas is pressurized (2 to 4 MPa) with a $\text{CO}_2$ partial pressure above 700 kPa.

> [!question]- 3. Why is reboiler steam extracted from the IP/LP crossover instead of the boiler main steam header?
> > [!success]- Answer
> > An amine reboiler only needs condensing steam at 130 to 140 °C (~3 bar). Extracting high-pressure superheated main steam (540 to 600 °C, 16 to 25 MPa) and throttling it down to 3 bar would throw away the entire work potential of the HP and IP turbines. Taking steam at the IP/LP crossover lets the steam do useful work in the HP and IP stages first and sacrifices only the remaining LP expansion (~0.20 to 0.26 $\text{MW}_e$ per $\text{MW}_{\text{th}}$).

> [!question]- 4. A coal plant retrofits a 90 % post-combustion capture unit and drops from 40 % to 30 % net efficiency. Is its net $\text{CO}_2$ emission per MWh reduced by 90 %?
> > [!success]- Answer
> > No. Because efficiency dropped from 40 % to 30 %, the plant burns $40/30 = 1.333$ times as much coal per net MWh. The uncaptured 10 % of that larger fuel input equals $0.10 \times 1.333 = 0.1333$ of the original emissions per MWh, so the net $\text{CO}_2$ reduction (avoidance) is $1 - 0.1333 = \mathbf{86.7\ \%}$, not 90 %.

> [!question]- 5. Why do $\text{CO}_2$ compression trains switch from centrifugal gas compressors to a liquid pump once pressure passes 8 MPa?
> > [!success]- Answer
> > Above the critical pressure (7.38 MPa) and cooled near 35 to 40 °C, $\text{CO}_2$ enters the dense phase with a density around 700 $\text{kg/m}^3$. Pumping an almost incompressible dense fluid across 7 MPa takes only ~12 to 15 kJ/kg, whereas gas-phase compression over a comparable pressure ratio takes an order of magnitude more shaft work and causes large temperature rises.

> [!question]- 6. What happens inside a carbon-steel $\text{CO}_2$ pipeline if the dehydration unit fails and water content exceeds saturation?
> > [!success]- Answer
> > Free water dissolves high-pressure $\text{CO}_2$ to form carbonic acid ($\text{H}_2\text{CO}_3$), causing rapid internal corrosion of carbon steel, and at low ambient temperatures or across throttling valves it can form solid $\text{CO}_2$ clathrate hydrates that block the line. Dehydration keeps water below 50 ppmv.

> [!question]- 7. Why does geological storage in a saline aquifer become *more* secure over thousands of years rather than less?
> > [!success]- Answer
> > Immediately after injection, buoyant supercritical $\text{CO}_2$ is held mainly by the physical caprock (structural trapping). Over decades to millennia, capillary forces immobilize droplets (residual trapping), $\text{CO}_2$ dissolves into brine to form denser sinking fluid (solubility trapping), and dissolved carbonate ions react with host rock to form permanent solid carbonate minerals (mineral trapping).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Post-Combustion Steam Extraction and Efficiency Penalty
- **Spot it:** Given reference power $\dot W_{\text{ref}}$, reference efficiency $e_{\text{ref}}$, fuel emission factor, capture fraction $\eta_c$, specific reboiler duty $q_{\text{reb}}$, and steam enthalpies ($h_{\text{ext}}$, $h_{\text{reb,out}}$, $h_{\text{LP,out}}$) or PLF.
- **3-Minute Steps:**
  1. Find fuel input: $\dot Q_{\text{fuel}} = \dot W_{\text{ref}} / e_{\text{ref}}$ (keep in MW = MJ/s).
  2. Find captured $\text{CO}_2$: $\dot m_{\text{CO}_2,\text{cap}} = \eta_c \, \dot Q_{\text{fuel}} \, \text{EF}$.
  3. Find reboiler duty and steam flow: $\dot Q_{\text{reb}} = \dot m_{\text{CO}_2,\text{cap}} \, q_{\text{reb}}$; $\dot m_{s,\text{ext}} = \dot Q_{\text{reb}} / (h_{\text{ext}} - h_{\text{reb,out}})$ (watch kJ vs MJ!).
  4. Find lost LP power: $\Delta \dot W_{\text{steam}} = \dot m_{s,\text{ext}}(h_{\text{ext}} - h_{\text{LP,out}})\eta_{\text{mg}}/1000$.
  5. Add compression + aux power ($\dot m_{\text{CO}_2,\text{cap}} (w_{\text{comp}} + w_{\text{aux}})$), subtract from $\dot W_{\text{ref}}$, divide by $\dot Q_{\text{fuel}}$ for $e_{\text{CCS}}$.
- **Traps & conventions:** Divide by $\dot Q_{\text{fuel}}$ (not $\dot W_{\text{ref}}$) when computing $e_{\text{CCS}}$. Remember $1\ \text{MW} = 1\ \text{MJ/s} = 1{,}000\ \text{kJ/s}$.
- **Sanity check:** $\Delta e$ should land near 9 to 11 percentage points for coal PC and 6 to 8 points for NGCC; $\text{PLF} = \Delta \dot W_{\text{steam}} / \dot Q_{\text{reb}}$ should be 0.20 to 0.26.

### Pattern 2: Fuel Penalty and $\text{CO}_2$ Captured vs. Avoided
- **Spot it:** Given $e_{\text{ref}}$, $e_{\text{CCS}}$, $\eta_c$, and $E_{\text{ref}}$ (t/MWh); asks for extra fuel %, $E_{\text{CCS}}$, $C_{\text{cap}}$, or $C_{\text{avoid}}$.
- **3-Minute Steps:**
  1. Fuel ratio per net MWh: $r_f = e_{\text{ref}} / e_{\text{CCS}}$; fuel penalty % = $(r_f - 1) \times 100$.
  2. Specific emissions with CCS: $E_{\text{CCS}} = (1 - \eta_c) \, r_f \, E_{\text{ref}}$.
  3. Captured per net MWh: $C_{\text{cap}} = \eta_c \, r_f \, E_{\text{ref}}$.
  4. Avoided per net MWh: $C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$.
- **Traps & conventions:** Never assume 90 % capture equals 90 % avoided; never divide $\Delta e$ by $e_{\text{ref}}$ for the fuel penalty (always divide by $e_{\text{CCS}}$).
- **Sanity check:** Always verify $C_{\text{cap}} > C_{\text{avoid}}$ and $E_{\text{CCS}} + C_{\text{cap}} = r_f \, E_{\text{ref}}$.

### Pattern 3: Cost of $\text{CO}_2$ Captured vs. Cost of $\text{CO}_2$ Avoided
- **Spot it:** Given $\text{LCOE}_{\text{ref}}$, $\text{LCOE}_{\text{CCS}}$, and emission rates ($E_{\text{ref}}$, $E_{\text{CCS}}$, $C_{\text{cap}}$).
- **3-Minute Steps:**
  1. Compute $\Delta\text{LCOE} = \text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}$ (USD/MWh).
  2. Cost captured = $\Delta\text{LCOE} / C_{\text{cap}}$.
  3. Cost avoided = $\Delta\text{LCOE} / (E_{\text{ref}} - E_{\text{CCS}})$.
- **Traps & conventions:** Using $C_{\text{cap}}$ when the question asks for avoided cost understates the break-even carbon price by 20 to 45 %.
- **Sanity check:** Cost avoided must always be strictly larger than cost captured.

### Pattern 4: Multistage $\text{CO}_2$ Compression and Dense-Phase Pumping
- **Spot it:** Given $P_1$, $P_{\text{int}}$ (near 7.5 to 8.5 MPa), $P_{\text{final}}$ (11 to 15 MPa), stage count $N$, $T_{\text{in}}$, $k$, $Z$, $\eta_c$, $\rho_{\text{dense}}$, $\eta_p$.
- **3-Minute Steps:**
  1. Stage ratio: $r_p = (P_{\text{int}}/P_1)^{1/N}$.
  2. Compressor work: $w_{\text{comp}} = (N/\eta_c)[k/(k-1)] Z R_{\text{CO}_2} T_{\text{in}} (r_p^{(k-1)/k} - 1)$ with $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$.
  3. Dense-phase pump work: $w_{\text{pump}} = (P_{\text{final}} - P_{\text{int}})\times 1000 / (\rho_{\text{dense}} \eta_p)$ (for $P$ in MPa).
  4. Sum and divide by $3.6$ to convert $\text{kJ/kg}$ to $\text{kWh/t}\ \text{CO}_2$.
- **Traps & conventions:** Using $R_{\text{air}} = 0.287$ instead of $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$, or forgetting $1\ \text{kWh/t} = 3.6\ \text{kJ/kg}$.
- **Sanity check:** Total compression + pumping from atmospheric stripper pressure to 15 MPa lands between 75 and 115 $\text{kWh/t}\ \text{CO}_2$ ($270\ \text{to}\ 415\ \text{kJ/kg}$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| **Minimum work of separation** (pure $\text{CO}_2$) | $w_{\min} = \dfrac{R_u T_0}{\eta_c y_{\text{in}} M_{\text{CO}_2}} \left[ n_v (y_v \ln y_v + (1-y_v)\ln(1-y_v)) - (y_{\text{in}}\ln y_{\text{in}} + (1-y_{\text{in}})\ln(1-y_{\text{in}})) \right]$ | $\text{kJ/kg}\ \text{CO}_2$; $n_v = 1 - \eta_c y_{\text{in}}$ |
| **Second-law separation efficiency** | $\eta_{\text{II}} = \dfrac{w_{\min}}{w_{\text{eq,sep}}}$ | dimensionless (typical 18 to 28 %) |
| **Reboiler thermal duty** | $\dot Q_{\text{reb}} = \dot m_{\text{CO}_2,\text{cap}} \, q_{\text{reb}}$ | $\text{MW}_{\text{th}}$ ($\dot m$ in kg/s, $q_{\text{reb}}$ in MJ/kg) |
| **Extracted steam mass flow** | $\dot m_{s,\text{ext}} = \dfrac{\dot Q_{\text{reb}}}{h_{\text{ext}} - h_{\text{reb,out}}}$ | kg/s (match kJ/s and kJ/kg) |
| **Lost LP turbine electrical power** | $\Delta \dot W_{\text{steam}} = \dot m_{s,\text{ext}} (h_{\text{ext}} - h_{\text{LP,out}}) \eta_{\text{mg}}$ | kW or MW |
| **Power loss factor (PLF)** | $\text{PLF} = \dfrac{\Delta \dot W_{\text{steam}}}{\dot Q_{\text{reb}}}$ | $\text{MW}_e/\text{MW}_{\text{th}}$ (0.20 to 0.26) |
| **Total capture power penalty** | $\Delta \dot W_{\text{total}} = \Delta \dot W_{\text{steam}} + \dot W_{\text{comp}} + \dot W_{\text{aux}}$ | $\text{MW}_e$ |
| **Net efficiency with CCUS** | $e_{\text{CCS}} = \dfrac{\dot W_{\text{ref}} - \Delta \dot W_{\text{total}}}{\dot Q_{\text{fuel}}}, \quad \Delta e = e_{\text{ref}} - e_{\text{CCS}}$ | fraction or % (penalty in pts) |
| **Fuel-input energy penalty** | $\text{Fuel penalty} = \dfrac{e_{\text{ref}}}{e_{\text{CCS}}} - 1 = \dfrac{\Delta e}{e_{\text{CCS}}}$ | fractional increase per net MWh |
| **Specific emissions & captured** | $E = \dfrac{3.6\,\dot m_{\text{CO}_2,\text{emit}}}{\dot W_{\text{net}}}, \quad C_{\text{cap}} = \dfrac{3.6\,\dot m_{\text{CO}_2,\text{cap}}}{\dot W_{\text{CCS}}}$ | $\text{t CO}_2/\text{MWh}$ |
| **$\text{CO}_2$ avoided per MWh** | $C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$ | $\text{t CO}_2/\text{MWh}$ |
| **Cost of $\text{CO}_2$ captured** | $\text{Cost}_{\text{cap}} = \dfrac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{C_{\text{cap}}}$ | $\text{USD/t}\ \text{CO}_2$ captured |
| **Cost of $\text{CO}_2$ avoided** | $\text{Cost}_{\text{avoid}} = \dfrac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{E_{\text{ref}} - E_{\text{CCS}}}$ | $\text{USD/t}\ \text{CO}_2$ avoided |
| **Multistage $\text{CO}_2$ compression** | $w_{\text{comp}} = \dfrac{N}{\eta_c}\dfrac{k}{k-1} Z_{\text{avg}} R_{\text{CO}_2} T_{\text{in}} \left(r_p^{(k-1)/k} - 1\right)$ | $\text{kJ/kg}$; $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$ |
| **Dense-phase $\text{CO}_2$ pumping** | $w_{\text{pump}} = \dfrac{P_{\text{final}} - P_{\text{int}}}{\rho_{\text{dense}} \, \eta_p}$ | $\text{kJ/kg}$ ($P$ in kPa, $\rho$ in $\text{kg/m}^3$) |
| **Specific work unit conversion** | $1\ \text{kWh/t}\ \text{CO}_2 = 3.6\ \text{kJ/kg}\ \text{CO}_2$ | exact conversion |

---

## Appendix B. Board traps

1. **Equating capture rate with avoidance rate:** a 90 % capture unit does *not* reduce net $\text{CO}_2$/MWh by 90 %; extra fuel burned for capture leaves 85 to 89 % net avoidance.
2. **Confusing cost captured with cost avoided:** cost of $\text{CO}_2$ avoided is always higher than cost of $\text{CO}_2$ captured because $C_{\text{avoid}} < C_{\text{cap}}$.
3. **Dividing $\Delta e$ by $e_{\text{ref}}$ for the fuel penalty:** the fractional increase in fuel per net MWh is $\Delta e / e_{\text{CCS}}$, not $\Delta e / e_{\text{ref}}$.
4. **Treating reboiler thermal duty as electrical loss:** $q_{\text{reb}} = 3.2\ \text{MJ}_{\text{th}}/\text{kg}$ is *thermal* heat; multiply by the power loss factor ($\approx 0.20\ \text{to}\ 0.26$) to convert it into lost LP turbine electrical work.
5. **Using $R_{\text{air}}$ for $\text{CO}_2$ compression:** $R_{\text{CO}_2} = 8.3145 / 44.01 = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$, not $0.287\ \text{kJ/(kg}\cdot\text{K)}$.
6. **Mixing $\text{kJ/kg}$ and $\text{kWh/t}$:** $1\ \text{kWh/t} = 3{,}600\ \text{kJ} / 1{,}000\ \text{kg} = 3.6\ \text{kJ/kg}$.
7. **Mixing HHV and LHV efficiencies:** NETL U.S. baselines report net efficiency on an HHV basis (~56 % NGCC, ~40 % coal PC), whereas European IEA/IEAGHG reports often quote LHV (~60 to 63 % NGCC, ~42 to 44 % coal PC). Never subtract an HHV efficiency from an LHV efficiency.
8. **Forgetting $\text{SO}_2$ polishing before amine absorbers:** standard FGD exit levels (50 to 100 ppmv $\text{SO}_2$) still destroy amine solvents via heat-stable salts; polishing to $< 10\ \text{ppmv}$ is mandatory.
9. **Assuming NGCC capture is cheaper per tonne avoided than coal capture:** NGCC has a smaller efficiency drop, but its lower $\text{CO}_2$ concentration and smaller denominator ($E_{\text{ref}} - E_{\text{CCS}}$) frequently make its avoided cost per tonne higher than coal PC.
10. **Applying physical solvents to atmospheric flue gas:** Selexol and Rectisol need high $\text{CO}_2$ partial pressure (IGCC pre-combustion); atmospheric flue gas needs chemical absorption.
11. **Ignoring $\text{CO}_2$ critical pressure in pipeline design:** operating a $\text{CO}_2$ pipeline below 7.38 MPa risks two-phase flow and cavitation; pipelines stay at 11 to 15 MPa.
12. **Treating e-fuels as permanent storage:** synthetic fuels made from captured $\text{CO}_2$ release that carbon back when burned; permanent abatement requires geological storage or mineralization.

---

## Appendix C. Source index and figure specifications

### Authoritative engineering references

| Reference | Scope used in this pack | Sections |
|---|---|---|
| **IPCC SRCCS (2005)**, *Special Report on Carbon Dioxide Capture and Storage* (Ch. 1, 3, 4, 5) | Three capture pathways, flue gas compositions, supercritical pipeline transport, dehydration limits, 800 m storage depth, four geological trapping mechanisms | Sections 1, 2, 4, 5, 6 |
| **U.S. DOE / NETL**, *Cost and Performance Baseline for Fossil Energy Plants, Vol. 1* (Rev. 4a / 2022-2025) | Supercritical PC, NGCC, and IGCC net efficiencies (HHV), advanced amine reboiler duties, $\text{CO}_2$ compression energy, and benchmark performance table | Sections 1, 2, 3, 5, 6 |
| **Rubin, Davison & Herzog (2015)**, *IJGGC* 40, pp. 378-400 | Standardized definitions and benchmark ranges for LCOE, cost of $\text{CO}_2$ captured, and cost of $\text{CO}_2$ avoided | Sections 2, 6, 7 |
| **IEAGHG & Linnenberg et al. (2011)**, *Energy Procedia* 4, pp. 1385-1394 | IP/LP crossover steam extraction, pressure-maintaining valve (PMV), power loss factor (PLF), and $\text{SO}_2 < 10\ \text{ppmv}$ pretreatment | Sections 3, 6, 7 |
| **SaskPower (Boundary Dam Unit 3) & U.S. DOE (Petra Nova)** | Commercial utility-scale post-combustion retrofit operating data (Cansolv vs. MHI KS-1, steam-cycle integration vs. dedicated cogen) | Section 3 |
| **Allam et al. / NET Power** | Allam-Fetvedt transcritical $\text{sCO}_2$ oxy-combustion cycle (~30 MPa combustor, multi-stream recuperator, ASU heat integration) | Section 4 |
| **[[Combined Cycle Power Plants]]** (Prerequisite pack) | GT-ST combined cycle efficiency, HRSG energy balance, and IGCC coal gasification context | Sections 1, 4, 7 |

### Figure specifications (`.webp` files in `Images/`)

| Figure file | Embedded in | Description & data basis |
|---|---|---|
| `ccus-01-flue-gas-min-work.webp` | Section 1 | Plot of minimum separation work $w_{\min}$ ($\text{kJ/kg}\ \text{CO}_2$) vs. dry $\text{CO}_2$ mole fraction (1 to 50 %) at 298.15 K for 90 % and 95 % capture with markers for NGCC (4 %), Coal PC (13 %), and IGCC shifted syngas (38 %). Computed from Gibbs free energy of mixing. |
| `ccus-02-three-capture-pathways.webp` | Section 2 | Three-row block schematic comparing post-combustion chemical scrubbing, pre-combustion IGCC physical absorption, and oxy-fuel combustion with cryogenic ASU. |
| `ccus-03-amine-ip-lp-integration.webp` | Section 3 | Process flow diagram coupling the steam turbine IP/LP crossover and feedwater train to the amine absorber, lean/rich exchanger, stripper, and reboiler. |
| `ccus-04-allam-igcc-comparison.webp` | Section 4 | Cycle schematic of the Allam-Fetvedt transcritical $\text{sCO}_2$ oxy-combustion cycle (~30 MPa combustor, $\text{sCO}_2$ turbine, multi-stream recuperator, ASU heat integration, and pipeline slipstream). |
| `ccus-05-co2-phase-compression-trapping.webp` | Section 5 | Two-panel figure: (left) $\text{CO}_2$ P-T phase diagram with critical point (31.1 °C, 7.38 MPa), 4-stage intercooled compression to 8 MPa, and dense-phase pumping to 15 MPa; (right) stacked IPCC geological trapping mechanisms over 1 to 10,000 years. |
| `ccus-06-energy-penalty-breakdown.webp` | Section 6 | Stacked bar chart comparing reference vs. 90 % CCUS net HHV efficiency and penalty components (steam/WGS, ASU, compression, auxiliaries) across supercritical PC, NGCC, IGCC, and oxy-fuel PC. |
