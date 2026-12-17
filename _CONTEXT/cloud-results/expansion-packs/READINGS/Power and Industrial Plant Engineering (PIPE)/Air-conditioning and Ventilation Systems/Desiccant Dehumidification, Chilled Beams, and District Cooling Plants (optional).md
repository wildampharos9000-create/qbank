---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Air conditioning systems & loads"
subtopic:
  - "AC systems & equipment"
  - "AC processes & control"
concepts:
  - "sensible-latent load decoupling, Sensible Heat Ratio (SHR), and overcooling-reheat energy penalty in humid tropical climates"
  - "solid desiccant dehumidification physics, vapor-pressure equilibrium, adsorption isotherms, and rotary honeycomb desiccant wheels"
  - "ASHRAE Standard 139 rating metrics (MRC, MRR, moisture mass balance, RSHI, thermal COP, dehumidification effectiveness) and hybrid desiccant trains"
  - "liquid desiccant dehumidifiers (LiCl, LiBr, CaCl2), internally cooled vs. adiabatic conditioners, solution heat exchangers, crystallization, and low-grade heat regeneration"
  - "passive chilled beams (buoyancy convection) and active chilled beams (DOAS primary induction, Coanda ceiling jet, EN 14518, EN 15116, AHRI Standard 1240)"
  - "high-temperature chilled water (14 to 17 deg C), room dew-point safety margins, condensation sensors, and tropical DOAS integration"
  - "chiller lift reduction, Carnot COP boost at elevated evaporator temperatures, and hydronic vs. all-air VAV transport energy savings"
  - "district cooling plants (DCP), load diversity factor, high-delta-T buried distribution mains, Energy Transfer Stations (ETS), plate heat exchangers, BTU metering, and low-delta-T penalties"
  - "cool thermal energy storage (TES): stratified chilled-water tanks (thermocline, Figure of Merit) vs. ice thermal storage, and load-leveling vs. full-storage dispatch"
sources:
  - "ASHRAE Handbook - HVAC Systems and Equipment (2020/2024), Ch. 24 Desiccant Dehumidification and Pressure-Drying Equipment, Ch. 20 Space Air Diffusion, and Ch. 12 District Heating and Cooling"
  - "ANSI/ASHRAE Standard 139-2022, Method of Testing for Rating Desiccant Dehumidifiers Utilizing Heat for the Regeneration Process"
  - "ASHRAE, Active and Passive Beam Application Design Guide (2014), AHRI Standard 1240, EN 14518, and EN 15116"
  - "ASHRAE, District Cooling Guide, 2nd ed. (2019)"
  - "ASHRAE, Design Guide for Cool Thermal Storage, 2nd ed. (2019)"
  - "W. F. Stoecker and J. W. Jones, Refrigeration and Air Conditioning, 2nd ed. (McGraw-Hill, 1982); C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (Tata McGraw-Hill, 2009); Philippine Mechanical Engineering (PSME) Code"
status: unread
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - desiccant-dehumidification
  - chilled-beams
  - district-cooling
  - thermal-energy-storage
  - optional-topic
  - PIPE
semester: "4th Year - 1st Semester"
needs:
  - "[[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]]"
---

# Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional)

> [!abstract] Overview
> - **Section 1 (Decoupling latent and sensible cooling loads):** Quantifies why conventional cooling-coil overcooling and reheat wastes energy in low-SHR spaces and tropical climates, establishing the thermodynamic case for separating moisture removal from sensible cooling.
> - **Section 2 (Solid desiccant dehumidification and rotary wheels):** Covers vapor-pressure adsorption physics, rotary honeycomb wheel geometry (process, regeneration, and purge sectors), near-isenthalpic psychrometric paths, ASHRAE Standard 139 performance metrics ($\text{MRC}$, $\text{RSHI}$, $\text{COP}_{\text{th}}$), and hybrid post-cooling trains.
> - **Section 3 (Liquid desiccant dehumidification systems):** Examines aqueous halide salt solutions ($\text{LiCl}$, $\text{LiBr}$, $\text{CaCl}_2$), falling-film and packed-bed conditioners, internal cooling advantages, crystallization and droplet carryover limits, and low-grade thermal regeneration.
> - **Section 4 (Passive and active chilled beams):** Extends air-water induction units to ceiling-mounted dry sensible heat exchangers, contrasting buoyancy-driven passive beams against DOAS-fed active beams, Coandă ceiling distribution, EN 14518 / EN 15116 / AHRI 1240 capacity relations, and dew-point condensation protection.
> - **Section 5 (High-temperature chilled water, chiller lift, and transport energy):** Derives how elevating chilled-water supply temperature from $6.7\ ^\circ\text{C}$ to $14.5\ ^\circ\text{C}$ raises chiller $\text{COP}$ by $25\%$ to $36\%$, explains why mixing loops forfeit that gain without dedicated high-temperature chillers, and compares fan-plus-pump power against all-air VAV.
> - **Section 6 (District cooling plants, diversity, and Energy Transfer Stations):** Scales central chilled-water plants to campus and business-district networks, covering load diversity factors, high-$\Delta T$ buried mains, plate heat exchanger ETS hydraulic isolation, custody-transfer BTU metering, and low-$\Delta T$ contractual penalties.
> - **Section 7 (Cool thermal energy storage and district plant dispatch):** Sizes stratified chilled-water tanks (thermocline physics, Figure of Merit) against ice thermal storage, and evaluates full-storage versus load-leveling dispatch under peak-demand electricity tariffs.
> - **Section 8, Solving Guide, and Appendices A to C:** Eight folded self-checks, five 3-minute calculation templates, a grouped formula sheet, twelve engineering traps, and a full reference and figure index.

**Sources.** ASHRAE Handbook - HVAC Systems and Equipment (Ch. 12, Ch. 20, Ch. 24); ANSI/ASHRAE Standard 139-2022; ASHRAE *Active and Passive Beam Application Design Guide* (2014); AHRI Standard 1240; EN 14518 and EN 15116; ASHRAE *District Cooling Guide*, 2nd ed. (2019); ASHRAE *Design Guide for Cool Thermal Storage*, 2nd ed. (2019); W. F. Stoecker & J. W. Jones, *Refrigeration and Air Conditioning*, 2nd ed.; C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed.; Philippine Mechanical Engineering (PSME) Code.

**How to read this pack.** Sections 1, 2, 3, and 4 develop the air-side and room-terminal physics of decoupled moisture removal and dry sensible cooling. Sections 5, 6, and 7 shift to the central-plant and urban-utility scale, linking chiller thermodynamics, hydronic transport, and thermal energy storage. Read the physical setup and diagram before tracing each worked example line by line.

**Assumed background.** All-air CAV/VAV configurations, air-water induction units, Dedicated Outdoor Air Systems (DOAS), central chilled-water plant loops ($6.7\ ^\circ\text{C} / 12.2\ ^\circ\text{C}$), 2-way vs. 3-way valves, low-$\Delta T$ syndrome, and AHRI 550/590 IPLV ratings from [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]].

---

## 1. Decoupling latent and sensible cooling loads

In a conventional all-air HVAC system, one chilled-water or DX cooling coil inside an air-handling unit must simultaneously remove **sensible heat** (lowering dry-bulb temperature) and **latent heat** (condensing water vapor below its dew point). That single-coil arrangement works reasonably well when sensible loads dominate (high Sensible Heat Ratio, $\text{SHR} \ge 0.75$). In humid tropical climates like the Philippines, or in spaces with high occupant density, open refrigeration cases, or strict $30\%$ to $45\%$ relative humidity targets (hospitals, supermarkets, pharmaceutical packaging rooms, museums), the room $\text{SHR}$ drops to $0.45$ to $0.65$. To condense enough water vapor on a cold coil, the AHU must overcool the entire supply airstream down to $8\text{ to }10\ ^\circ\text{C}$ and then **reheat** it back up to $15\text{ to }18\ ^\circ\text{C}$ so the room does not freeze *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24, pp. 24.1-24.4; Stoecker & Jones Ch. 5, pp. 88-102)*.

> [!tip] Quick fact
> **Why conventional coils waste energy at low $\text{SHR}$:**
> - **Overcooling penalty:** Every $1\ \text{kW}$ of terminal reheat requires $1\ \text{kW}$ of unnecessary cooling at the chiller *plus* $1\ \text{kW}$ of heating energy (a $2\times$ thermal penalty).
> - **Chiller lift penalty:** Condensing moisture requires chilled water at $5\text{ to }7\ ^\circ\text{C}$ even when $70\%$ of the building cooling load is purely sensible and could be met with $14\text{ to }17\ ^\circ\text{C}$ water.
> *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

> [!info] Sensible-latent decoupling
> **Sensible-latent decoupling** is an HVAC design architecture that assigns moisture removal (latent load) and dry-bulb temperature control (sensible load) to separate, independently controlled equipment.
>
> A dedicated moisture-removal stage (a desiccant dehumidifier or a low-dew-point DOAS) dries the ventilation air, while a separate high-temperature sensible stage (chilled beams, radiant panels, or dry sensible coils) removes room sensible heat without ever condensing water inside the occupied space.
>
> Formula: $\text{SHR} = \dfrac{\dot{Q}_s}{\dot{Q}_s + \dot{Q}_l} = \dfrac{\dot{Q}_s}{\dot{Q}_{\text{total}}}$
>
> Units: dimensionless (0 to 1)
>
> *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

Three advanced HVAC technologies work together across this decoupled architecture:

1. **Desiccant dehumidifiers** (Sections 2 and 3) strip water vapor from air using vapor-pressure attraction rather than deep refrigeration, avoiding sub-dew-point overcooling and running on thermal energy (natural gas, solar thermal, or waste heat) instead of peak grid electricity.
2. **Passive and active chilled beams** (Sections 4 and 5) handle space sensible loads using elevated chilled-water temperatures ($14\text{ to }17\ ^\circ\text{C}$). This raises chiller $\text{COP}$ and reduces fan transport power.
3. **District cooling plants with thermal energy storage** (Sections 6 and 7) aggregate diverse building loads into a single high-$\Delta T$ central utility. Thermal storage shifts chiller electricity away from peak utility demand windows.

![[adv-hvac-01-decoupling-psychrometrics.webp|480]]
*Psychrometric comparison of conventional cooling-coil overcooling with terminal reheat (red and amber path M to C to S) against decoupled desiccant dehumidification followed by dry sensible cooling (teal and blue path M to D to S). Based on ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24.*

> [!example] Worked Example 1. Quantifying the overcooling-reheat penalty in a humid tropical clinic
> A tropical outpatient clinic room is maintained at $T_r = 24.0\ ^\circ\text{C}$ and $50\%\ \text{RH}$ ($W_r = 9.30\ \text{g/kg}$, $h_r = 47.81\ \text{kJ/kg}$, $T_{\text{dp},r} = 12.95\ ^\circ\text{C}$). Space cooling loads are $\dot{Q}_s = 18.0\ \text{kW}$ sensible and $\dot{Q}_l = 12.0\ \text{kW}$ latent ($\text{SHR} = 0.60$). A conventional all-air AHU supplies $\dot{m}_{\text{da}} = 2.00\ \text{kg/s}$ of dry air, formed by mixing $25\%$ outdoor air ($33.0\ ^\circ\text{C}$, $W_o = 18.60\ \text{g/kg}$, $h_o = 80.70\ \text{kJ/kg}$) with $75\%$ return air. To hold room humidity, the cooling coil cools the mixed air to $T_c = 9.5\ ^\circ\text{C}$ and $W_c = 6.90\ \text{g/kg}$ ($h_c = 26.93\ \text{kJ/kg}$), followed by a reheat coil.
> Calculate: **(a)** the required supply dry-bulb temperature $T_s$ and enthalpy $h_s$, **(b)** the conventional cooling coil load $\dot{Q}_{\text{coil}}$ and reheat load $\dot{Q}_{\text{reheat}}$, and **(c)** the percentage of excess cooling caused by overcooling-reheat compared to the net cooling load required without reheat.
> *(Basis: $c_{p,\text{moist}} = 1.02\ \text{kJ/(kg}\cdot\text{K)}$, $h_{fg} = 2{,}501\ \text{kJ/kg}$, $h = 1.006\,T + W(2{,}501 + 1.86\,T)$ in $\text{kJ/kg}$.)*
>
> **1. Part (a): Required supply state to satisfy room sensible and latent loads**
> $$W_s = W_r - \frac{\dot{Q}_l}{\dot{m}_{\text{da}} h_{fg}} = 0.00930 - \frac{12.0\ \text{kW}}{(2.00\ \text{kg/s})(2{,}501\ \text{kJ/kg})} = 0.00690\ \text{kg/kg}\ (6.90\ \text{g/kg})$$
> $$T_s = T_r - \frac{\dot{Q}_s}{\dot{m}_{\text{da}} c_{p,\text{moist}}} = 24.0\ ^\circ\text{C} - \frac{18.0\ \text{kW}}{(2.00\ \text{kg/s})(1.02\ \text{kJ/(kg}\cdot\text{K)})} = 15.18\ ^\circ\text{C}$$
> $$h_s = 1.006(15.18) + 0.00690\,[2{,}501 + 1.86(15.18)] = 32.72\ \text{kJ/kg}$$
>
> **2. Part (b): Mixed air state, conventional coil load, and reheat load**
> $$h_m = 0.25\,h_o + 0.75\,h_r = 0.25(80.70) + 0.75(47.81) = 56.03\ \text{kJ/kg}$$
> *(Exact mixing from $T_m = 26.25\ ^\circ\text{C}$ and $W_m = 11.62\ \text{g/kg}$ gives $h_m = 56.05\ \text{kJ/kg}$.)*
> $$\dot{Q}_{\text{coil}} = \dot{m}_{\text{da}}(h_m - h_c) = (2.00\ \text{kg/s})(56.05 - 26.93\ \text{kJ/kg}) = 58.24\ \text{kW}$$
> $$\dot{Q}_{\text{reheat}} = \dot{m}_{\text{da}}(h_s - h_c) = (2.00\ \text{kg/s})(32.72 - 26.93\ \text{kJ/kg}) = 11.58\ \text{kW}$$
>
> **3. Part (c): Net cooling requirement and overcooling penalty**
> $$\dot{Q}_{\text{net}} = \dot{m}_{\text{da}}(h_m - h_s) = (2.00\ \text{kg/s})(56.05 - 32.72\ \text{kJ/kg}) = 46.66\ \text{kW}$$
> $$\text{Excess cooling fraction} = \frac{\dot{Q}_{\text{reheat}}}{\dot{Q}_{\text{net}}} \times 100\% = \frac{11.58}{46.66} \times 100\% = 24.8\%$$
> Total thermal input (cooling plus reheat) is $58.24 + 11.58 = 69.82\ \text{kW}$, which is $49.6\%$ higher than the $46.66\ \text{kW}$ net enthalpy change.
>
> > [!success] Answer
> > **(a)** $T_s = \mathbf{15.18\ ^\circ\text{C}}$, $h_s = \mathbf{32.72\ \text{kJ/kg}}$ ($W_s = 6.90\ \text{g/kg}$).
> > **(b)** Conventional coil load $= \mathbf{58.2\ \text{kW}}$; terminal reheat load $= \mathbf{11.6\ \text{kW}}$.
> > **(c)** Overcooling adds **$\mathbf{24.8\%}$ unnecessary chiller load** plus an equal $11.6\ \text{kW}$ of reheat energy.

---

## 2. Solid desiccant dehumidification and rotary wheels

A **rotary desiccant wheel** looks like a thick, porous aluminum or fiberglass honeycomb drum (typically $200\text{ to }400\ \text{mm}$ deep and $0.6\text{ to }4.0\ \text{m}$ in diameter) mounted vertically inside an air-handling casing and turned slowly by a perimeter drive belt at **$8\text{ to }15\ \text{rph}$** (revolutions per hour). The corrugated flute walls are coated or impregnated with a hygroscopic solid desiccant such as **silica gel**, **molecular sieve (zeolite)**, or **lithium chloride ($\text{LiCl}$)**. Rubber brush seals split the wheel face into two counterflow ducts: humid **process air** flows through roughly $75\%$ of the face area ($270^\circ$), while heated **regeneration (reactivation) air** flows backward through the remaining $25\%$ sector ($90^\circ$) to bake the trapped moisture out and exhaust it outdoors. If the perimeter seal leaks or the wheel rotates too fast, hot regeneration air carries over into the supply stream and degrades dehumidification *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*.

### 2.1 Adsorption physics and near-isenthalpic drying

Solid desiccants remove moisture by **physical adsorption**: water molecules migrate from humid air into microscopic pores on the desiccant surface because the **water vapor partial pressure in the air ($p_v$) exceeds the equilibrium vapor pressure at the desiccant surface ($p_{v,\text{surf}}$)**. Unlike a cooling coil, the wheel forms no bulk liquid condensate and requires no drain pan.

As water vapor adsorbs onto the solid matrix, it releases its **latent heat of vaporization ($h_{fg} \approx 2{,}501\ \text{kJ/kg}$)** plus an extra **heat of adsorption ($\Delta h_{\text{ads}}$, typically $5\%$ to $15\%$ of $h_{fg}$)** directly back into the process airstream. Consequently, the air leaves the desiccant wheel much drier in humidity ratio ($W_{p,2} \ll W_{p,1}$) but significantly hotter in dry-bulb temperature ($T_{p,2} \gg T_{p,1}$). On a psychrometric chart, the process follows a line nearly parallel to constant enthalpy, sloping slightly above the constant-$h$ line due to $\Delta h_{\text{ads}}$ and sensible heat carried over by the hot wheel matrix rotating out of the regeneration sector *(ASHRAE Handbook, Ch. 24)*.

> [!tip] Quick fact
> **Rotary desiccant wheel vs. enthalpy recovery wheel (common board confusion):**
> - **Active desiccant dehumidification wheel:** Turns slowly at **$8\text{ to }15\ \text{rph}$**, uses an asymmetric **$75\% / 25\%$** process/regeneration split, requires a dedicated **$90\text{ to }140\ ^\circ\text{C}$** regeneration heater, and achieves ultra-low dew points down to **$-40\ ^\circ\text{C}$**.
> - **Enthalpy (total energy) recovery wheel:** Turns much faster at **$10\text{ to }20\ \text{rpm}$** (roughly $80\times$ faster), uses a **$50\% / 50\%$** outdoor/exhaust split, uses no heater, and only transfers heat and moisture passively between building exhaust and outdoor air.
> *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24 & Ch. 26)*

> [!info] Purge sector
> A **purge sector** is a narrow ($5^\circ\text{ to }10^\circ$) pie-shaped wedge located immediately after the regeneration sector where a small slipstream of cool air passes through the freshly reactivated honeycomb matrix before it enters the process airstream.
>
> The purge sector cools the hot desiccant matrix down so its surface vapor pressure drops before contacting humid process air, increasing moisture capacity and cutting sensible heat carryover into the supply duct.
>
> *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

| Solid Desiccant Material | Typical Regeneration Temperature | Minimum Achievable Dew Point | Primary Engineering Application |
|---|---|---|---|
| **Silica gel ($\text{SiO}_2$)** | $65\text{ to }120\ ^\circ\text{C}$ | $-10\text{ to }0\ ^\circ\text{C}$ | Commercial HVAC, supermarkets, solar/low-grade heat desiccant wheels |
| **Molecular sieve (synthetic zeolite)** | $140\text{ to }220\ ^\circ\text{C}$ | $-60\text{ to }-40\ ^\circ\text{C}$ | Lithium-ion battery dry rooms, pharmaceutical lyophilization, compressed-air dryers |
| **Lithium chloride ($\text{LiCl}$ on substrate)** | $80\text{ to }130\ ^\circ\text{C}$ | $-20\text{ to }-5\ ^\circ\text{C}$ | High-capacity industrial dehumidifiers (must avoid $100\%$ RH saturation to prevent salt wash-off) |
| **Titanium silicate / polymer desiccants** | $60\text{ to }95\ ^\circ\text{C}$ | $0\text{ to }5\ ^\circ\text{C}$ | Low-temperature heat-pump or condenser-waste-heat regenerated wheels |

*(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

![[adv-hvac-02-rotary-desiccant-wheel.webp|480]]
*Face geometry of a rotary desiccant wheel showing the 75% process sector, 25% regeneration sector, and 5 to 10 degree purge sector (left), paired with a hybrid desiccant wheel and sensible post-cooling air train (right). Based on ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24.*

### 2.2 Rating metrics under ANSI/ASHRAE Standard 139-2022

**ANSI/ASHRAE Standard 139-2022** establishes the test method and performance figures of merit for heat-regenerated desiccant dehumidifiers *(standard air density $\rho_{\text{std}} = 1.20\ \text{kg/m}^3$ at $21\ ^\circ\text{C}$, $101.325\ \text{kPa}$)*:

1. **Moisture Removal Capacity ($\text{MRC}$):** The rate at which water vapor is stripped from the process airstream:
   $$\text{MRC} = \dot{m}_p\,(W_{p,1} - W_{p,2}) \quad [\text{kg}_w/\text{s}\ \text{or}\ \text{kg}_w/\text{h}]$$
2. **Moisture Removal Rate ($\text{MRR}$) and Mass Balance Validity:** The rate of water vapor picked up by the regeneration airstream, $\text{MRR} = \dot{m}_{\text{reg}}(W_{\text{reg},2} - W_{\text{reg},1})$. Under ASHRAE Standard 139, a laboratory test is valid only when the moisture mass balance ratio satisfies $0.95 \le \text{MRC}/\text{MRR} \le 1.05$.
3. **Regeneration Specific Heat Input ($\text{RSHI}$):** The thermal energy supplied per kilogram of water removed:
   $$\text{RSHI} = \frac{\dot{Q}_{\text{reg}}}{\text{MRC}} \quad [\text{kJ/kg}_w]$$
   Typical commercial solid desiccant wheels operate at $\text{RSHI} = 3{,}200\text{ to }4{,}800\ \text{kJ/kg}_w$.
4. **Thermal Coefficient of Performance ($\text{COP}_{\text{th}}$):** The ratio of latent cooling accomplished to regeneration heat supplied:
   $$\text{COP}_{\text{th}} = \frac{\dot{Q}_{\text{lat}}}{\dot{Q}_{\text{reg}}} = \frac{\text{MRC} \cdot h_{fg}}{\dot{Q}_{\text{reg}}} = \frac{h_{fg}}{\text{RSHI}}$$
   Because $\text{RSHI} > h_{fg}$, single-stage solid desiccant wheels typically achieve $\text{COP}_{\text{th}} = 0.50\text{ to }0.78$.
5. **Dehumidification (Latent) Effectiveness ($\varepsilon_W$):** The actual humidity-ratio drop divided by the maximum possible drop to a bone-dry limit (or to equilibrium at the inlet enthalpy), often expressed in component design as $\varepsilon_W = (W_{p,1} - W_{p,2})/(W_{p,1} - W_{\text{eq}})$.

Because the process air leaves hot, a solid desiccant wheel never provides net sensible cooling by itself. In practice, engineers pair it in a **hybrid desiccant train**: (a) a pre-cooling coil (optional, to shrink wheel size), (b) the rotary desiccant wheel, (c) a **sensible heat recovery wheel** (or indirect evaporative cooler) to dump the heat of adsorption into building exhaust air, and (d) a **dry sensible post-cooling coil** fed by high-temperature chilled water ($12\text{ to }16\ ^\circ\text{C}$).

> [!example] Worked Example 2. Sizing a rotary desiccant wheel for a pharmaceutical packaging room
> A pharmaceutical packaging facility in Laguna processes $\dot{V}_p = 1.50\ \text{m}^3/\text{s}$ of standard outdoor air ($\rho = 1.20\ \text{kg/m}^3$) at $T_{p,1} = 33.0\ ^\circ\text{C}$ and $W_{p,1} = 20.0\ \text{g/kg}$ ($h_{p,1} = 84.45\ \text{kJ/kg}$). A silica-gel rotary desiccant wheel dries the air to $W_{p,2} = 8.0\ \text{g/kg}$ and $T_{p,2} = 65.0\ ^\circ\text{C}$ ($h_{p,2} = 86.37\ \text{kJ/kg}$). A dry sensible post-cooling coil then cools the air at constant humidity ratio to $T_{p,3} = 20.0\ ^\circ\text{C}$ ($h_{p,3} = 40.43\ \text{kJ/kg}$). Regeneration uses $\dot{m}_{\text{reg}} = 0.90\ \text{kg/s}$ of outdoor air ($W_{\text{reg},1} = 20.0\ \text{g/kg}$) heated from $33.0\ ^\circ\text{C}$ to $120.0\ ^\circ\text{C}$ ($c_{p,\text{reg}} = 1.04\ \text{kJ/(kg}\cdot\text{K)}$).
> Compute: **(a)** Moisture Removal Capacity ($\text{MRC}$) in $\text{kg/h}$ and latent load removed ($\text{kW}$), **(b)** post-cooling sensible coil load ($\text{kW}$), **(c)** regeneration heater input ($\text{kW}$), $\text{RSHI}$, and $\text{COP}_{\text{th}}$, and **(d)** the ideal regeneration exhaust humidity ratio $W_{\text{reg},2}$ under an exact ASHRAE 139 mass balance.
> *(Basis: $\rho_{\text{std}} = 1.20\ \text{kg/m}^3$, $h_{fg} = 2{,}501\ \text{kJ/kg}$.)*
>
> **1. Part (a): Process mass flow, MRC, and latent cooling removed**
> $$\dot{m}_p = \rho\,\dot{V}_p = (1.20\ \text{kg/m}^3)(1.50\ \text{m}^3/\text{s}) = 1.80\ \text{kg/s}$$
> $$\text{MRC} = \dot{m}_p(W_{p,1} - W_{p,2}) = (1.80\ \text{kg/s})(0.0200 - 0.0080\ \text{kg}_w/\text{kg}_{\text{da}}) = 0.02160\ \text{kg}_w/\text{s}$$
> $$\text{MRC}_{\text{hourly}} = (0.02160\ \text{kg}_w/\text{s})(3{,}600\ \text{s/h}) = 77.76\ \text{kg}_w/\text{h}$$
> $$\dot{Q}_{\text{lat}} = \text{MRC} \cdot h_{fg} = (0.02160\ \text{kg}_w/\text{s})(2{,}501\ \text{kJ/kg}_w) = 54.02\ \text{kW}$$
>
> **2. Part (b): Post-cooling sensible coil load**
> $$\dot{Q}_{\text{post}} = \dot{m}_p(h_{p,2} - h_{p,3}) = (1.80\ \text{kg/s})(86.37 - 40.43\ \text{kJ/kg}) = 82.69\ \text{kW}$$
> *(Note: Because the coil stays above the $10.7\ ^\circ\text{C}$ dew point of $8.0\ \text{g/kg}$ air, high-temperature chilled water or a sensible recovery wheel upstream can handle most of this $82.7\ \text{kW}$.)*
>
> **3. Part (c): Regeneration heat input, RSHI, and thermal COP**
> $$\dot{Q}_{\text{reg}} = \dot{m}_{\text{reg}}\,c_{p,\text{reg}}\,(T_{\text{reg,hot}} - T_{\text{reg,in}}) = (0.90\ \text{kg/s})(1.04\ \text{kJ/(kg}\cdot\text{K)})(120.0 - 33.0\ \text{K}) = 81.43\ \text{kW}$$
> $$\text{RSHI} = \frac{\dot{Q}_{\text{reg}}}{\text{MRC}} = \frac{81.43\ \text{kW}}{0.02160\ \text{kg}_w/\text{s}} = 3{,}770\ \text{kJ/kg}_w$$
> $$\text{COP}_{\text{th}} = \frac{\dot{Q}_{\text{lat}}}{\dot{Q}_{\text{reg}}} = \frac{54.02\ \text{kW}}{81.43\ \text{kW}} = 0.663$$
>
> **4. Part (d): Ideal regeneration exhaust humidity ratio**
> Setting $\text{MRR} = \text{MRC}$:
> $$W_{\text{reg},2} = W_{\text{reg},1} + \frac{\text{MRC}}{\dot{m}_{\text{reg}}} = 0.0200 + \frac{0.02160\ \text{kg}_w/\text{s}}{0.90\ \text{kg/s}} = 0.0440\ \text{kg/kg}\ (44.0\ \text{g/kg})$$
>
> > [!success] Answer
> > **(a)** $\text{MRC} = \mathbf{77.8\ \text{kg}_w/\text{h}}$ ($\dot{Q}_{\text{lat}} = \mathbf{54.0\ \text{kW}}$).
> > **(b)** Post-cooling sensible coil load $= \mathbf{82.7\ \text{kW}}$.
> > **(c)** $\dot{Q}_{\text{reg}} = \mathbf{81.4\ \text{kW}}$, $\text{RSHI} = \mathbf{3{,}770\ \text{kJ/kg}_w}$, $\text{COP}_{\text{th}} = \mathbf{0.663}$.
> > **(d)** Regeneration exhaust humidity ratio $W_{\text{reg},2} = \mathbf{44.0\ \text{g/kg}}$.

---

## 3. Liquid desiccant dehumidification systems

A **liquid desiccant dehumidifier** looks like two compact cooling towers connected by thin chemical-resistant piping. Inside the first tower, called the **conditioner (absorber)**, a concentrated aqueous salt brine (usually **$35\%$ to $42\%$ lithium chloride, $\text{LiCl}$**, or lithium bromide $\text{LiBr}$ / calcium chloride $\text{CaCl}_2$) trickles downward over structured plastic packing or parallel falling-film plates while humid process air flows upward or across it. The diluted brine pumps through a **solution-to-solution heat exchanger** to the second tower, called the **regenerator (desorber)**, where low-grade hot water ($60\text{ to }85\ ^\circ\text{C}$ from solar collectors, CHP jacket water, or chiller condenser heat) warms the brine so water evaporates into a scavenger exhaust airstream. If salt concentration rises too high at a cold spot, solid salt crystals precipitate and plug the piping; if air face velocity exceeds roughly $1.5\text{ to }2.5\ \text{m/s}$, salt droplets carry over into the supply duct and corrode downstream metalwork *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*.

### 3.1 Vapor-pressure suppression and internally cooled conditioners

Liquid desiccants work by **chemical absorption**: dissolving an ionic halide salt in water sharply lowers the equilibrium water-vapor pressure above the liquid surface (Raoult's law with strong ionic activity depression). At $25\ ^\circ\text{C}$, a $40\%$ by mass $\text{LiCl}$ solution maintains an equilibrium relative humidity near **$18\%\ \text{RH}$** (vapor pressure $\approx 0.57\ \text{kPa}$ vs. $3.17\ \text{kPa}$ for pure water). Any humid air above $18\%\ \text{RH}$ spontaneously transfers water vapor into the salt film.

An **adiabatic conditioner** operates like a rotary wheel: the heat of absorption warms the salt film and air. That temperature rise elevates the film's surface vapor pressure and limits dehumidification. Modern commercial units therefore use **internally cooled conditioners**, in which cooling-tower water or chilled water ($20\text{ to }26\ ^\circ\text{C}$) flows inside thin polymer or titanium plates behind the falling liquid film. Removing the heat of absorption *while absorption happens* keeps the salt film cool, preserves a steep vapor-pressure driving force, and lets the process air leave both **drier and cooler** than it entered.

> [!tip] Quick fact
> **Key engineering advantages and hazards of liquid desiccants:**
> - **Low regeneration temperature ($60\text{ to }85\ ^\circ\text{C}$):** Operates on flat-plate solar thermal, CHP jacket water, or heat-recovery chillers where solid wheels often need $100\text{ to }140\ ^\circ\text{C}$.
> - **Built-in chemical energy storage:** Concentrated brine stored in an uninsulated ambient tank holds latent cooling potential indefinitely with zero thermal stand-by loss.
> - **Corrosion and carryover:** Halide salts corrode copper and carbon steel rapidly; wetted heat exchangers require **titanium or polymer** construction, and high-efficiency **mist eliminators** are mandatory.
> *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

| Feature | Conventional Cooling Coil | Solid Desiccant Wheel | Internally Cooled Liquid Desiccant |
|---|---|---|---|
| **Moisture removal mechanism** | Condensation below air dew point | Surface adsorption in porous solid | Absorption into aqueous salt film |
| **Leaving air dry-bulb temp** | Cold ($8\text{ to }13\ ^\circ\text{C}$, often needs reheat) | Hot ($45\text{ to }70\ ^\circ\text{C}$, needs post-cooling) | Cool/moderate ($20\text{ to }27\ ^\circ\text{C}$) |
| **Primary driving energy** | Electric compressor ($5\text{ to }7\ ^\circ\text{C}$ CHW) | Thermal heat ($90\text{ to }140\ ^\circ\text{C}$) | Low-grade thermal heat ($60\text{ to }85\ ^\circ\text{C}$) |
| **Typical thermal $\text{COP}_{\text{th}}$** | N/A (electric $\text{COP} \approx 3.0\text{ to }5.5$) | $0.50\text{ to }0.78$ | $0.65\text{ to }0.90$ (with SHX) |
| **Air-side pressure drop** | $150\text{ to }250\ \text{Pa}$ | $150\text{ to }300\ \text{Pa}$ | $80\text{ to }150\ \text{Pa}$ (low face velocity) |
| **Primary operational hazard** | Coil frosting below $0\ ^\circ\text{C}$, condensate mold | Seal leakage, sensible heat carryover | Salt crystallization, droplet carryover corrosion |

*(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24)*

![[adv-hvac-03-liquid-desiccant-loop.webp|480]]
*Process schematic of an internally cooled liquid desiccant dehumidifier showing the falling-film conditioner, titanium/polymer solution heat exchanger (SHX), and low-grade-heat regenerator. Based on ASHRAE Handbook - HVAC Systems and Equipment, Ch. 24.*

> [!example] Worked Example 3. Mass and energy balance on an internally cooled LiCl conditioner
> An internally cooled $\text{LiCl}$ liquid desiccant conditioner treats $\dot{m}_a = 2.50\ \text{kg/s}$ of humid Manila outdoor air entering at $T_{a,1} = 34.0\ ^\circ\text{C}$, $W_{a,1} = 21.0\ \text{g/kg}$ ($h_{a,1} = 88.05\ \text{kJ/kg}$) and leaving at $T_{a,2} = 26.0\ ^\circ\text{C}$, $W_{a,2} = 10.0\ \text{g/kg}$ ($h_{a,2} = 51.65\ \text{kJ/kg}$). Strong $\text{LiCl}$ solution enters the conditioner at $\dot{m}_{\text{sol},1} = 1.20\ \text{kg/s}$ with mass fraction $X_1 = 38.0\%$ anhydrous $\text{LiCl}$. Internal cooling water enters at $22.0\ ^\circ\text{C}$ and leaves at $26.0\ ^\circ\text{C}$. The regenerator operates at $\text{RSHI} = 3{,}400\ \text{kJ/kg}_w$ using $75\ ^\circ\text{C}$ waste hot water.
> Find: **(a)** the Moisture Removal Capacity ($\text{kg/h}$), **(b)** the leaving weak-solution mass flow rate and salt concentration $X_2$ ($\%$), **(c)** the required internal cooling-water flow rate ($\text{L/s}$) assuming isothermal solution flow, and **(d)** the regeneration heat input ($\text{kW}$) and thermal $\text{COP}_{\text{th}}$.
> *(Basis: $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $h_{fg} = 2{,}501\ \text{kJ/kg}$, isothermal solution with negligible heat of dilution so $\dot{Q}_{\text{cw}} \approx \dot{m}_a(h_{a,1} - h_{a,2})$.)*
>
> **1. Part (a): Moisture Removal Capacity**
> $$\text{MRC} = \dot{m}_a(W_{a,1} - W_{a,2}) = (2.50\ \text{kg/s})(0.0210 - 0.0100\ \text{kg}_w/\text{kg}_{\text{da}}) = 0.02750\ \text{kg}_w/\text{s}$$
> $$\text{MRC}_{\text{hourly}} = (0.02750\ \text{kg}_w/\text{s})(3{,}600\ \text{s/h}) = 99.0\ \text{kg}_w/\text{h}$$
>
> **2. Part (b): Salt conservation and leaving solution concentration**
> Anhydrous $\text{LiCl}$ salt does not evaporate into the airstream, so $\dot{m}_{\text{salt}}$ is conserved:
> $$\dot{m}_{\text{salt}} = X_1\,\dot{m}_{\text{sol},1} = (0.380)(1.20\ \text{kg/s}) = 0.4560\ \text{kg}_{\text{salt}}/\text{s}$$
> $$\dot{m}_{\text{sol},2} = \dot{m}_{\text{sol},1} + \text{MRC} = 1.20 + 0.02750 = 1.2275\ \text{kg/s}$$
> $$X_2 = \frac{\dot{m}_{\text{salt}}}{\dot{m}_{\text{sol},2}} = \frac{0.4560}{1.2275} = 0.3715\ (37.15\%\ \text{LiCl})$$
> *(Sanity check: Because the solution flow rate is high relative to $\text{MRC}$, concentration drops by less than $1$ percentage point. The solution therefore maintains a low surface vapor pressure from top to bottom of the conditioner.)*
>
> **3. Part (c): Internal cooling-water flow rate**
> $$\dot{Q}_{\text{cw}} = \dot{m}_a(h_{a,1} - h_{a,2}) = (2.50\ \text{kg/s})(88.05 - 51.65\ \text{kJ/kg}) = 91.00\ \text{kW}$$
> $$\dot{V}_{\text{cw}} = \frac{\dot{Q}_{\text{cw}}}{c_{p,w}\Delta T_{\text{cw}}} = \frac{91.00\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(26.0 - 22.0\ \text{K})} = 5.43\ \text{L/s}$$
>
> **4. Part (d): Regeneration heat input and thermal COP**
> $$\dot{Q}_{\text{reg}} = \text{MRC} \cdot \text{RSHI} = (0.02750\ \text{kg}_w/\text{s})(3{,}400\ \text{kJ/kg}_w) = 93.50\ \text{kW}$$
> $$\text{COP}_{\text{th}} = \frac{\text{MRC} \cdot h_{fg}}{\dot{Q}_{\text{reg}}} = \frac{(0.02750)(2{,}501)}{93.50} = \frac{2{,}501}{3{,}400} = 0.736$$
>
> > [!success] Answer
> > **(a)** $\text{MRC} = \mathbf{99.0\ \text{kg}_w/\text{h}}$.
> > **(b)** Leaving weak solution $= \mathbf{1.228\ \text{kg/s}}$ at **$X_2 = \mathbf{37.15\%}$ $\text{LiCl}$**.
> > **(c)** Internal cooling-water flow $= \mathbf{5.43\ \text{L/s}}$.
> > **(d)** Regeneration heat input $= \mathbf{93.5\ \text{kW}}$; $\text{COP}_{\text{th}} = \mathbf{0.736}$.

---

## 4. Passive and active chilled beams

A **chilled beam** is a long, slim ceiling-mounted finned-tube chilled-water heat exchanger ($1.2\text{ to }3.6\ \text{m}$ long, $300\text{ to }600\ \text{mm}$ wide) flush with or suspended beneath a suspended ceiling grid. Unlike a fan-coil unit ([[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]], Section 6.1), a chilled beam contains **no electric fan, no air filter, no moving parts, and no condensate drain pan**. Because there is no drain pan, the chilled water flowing through its copper tubes must stay **above the room dew-point temperature at all times** ($14\text{ to }17\ ^\circ\text{C}$ entering water vs. $6.7\ ^\circ\text{C}$ in a standard AHU). If humid outdoor air enters through an open window or the DOAS fails to dehumidify, water condenses directly onto the overhead coil and drips onto occupants and office equipment *(ASHRAE Active and Passive Beam Application Design Guide, 2014, Ch. 2-4; Arora 3e, pp. 789-792)*.

### 4.1 Passive vs. active chilled beams

Chilled beams come in two physical architectures, directly extending the air-water induction principle introduced in [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]] (Section 6.2):

1. **Passive Chilled Beams (PCB):** Contain only the finned chilled-water coil inside an open-top, open-bottom casing. Warm room air rises naturally to the ceiling, contacts the cold fins, becomes denser, and sinks back into the occupied zone by **natural buoyancy convection**. Cooling output is modest (**$150\text{ to }350\ \text{W/m}$** of beam length), and ventilation air must be delivered separately by a DOAS diffuser. Passive beams are silent and use zero terminal air pressure, but a downward cold plume directly above a seated worker can cause drafts if beam capacity exceeds roughly $300\ \text{W/m}$.
2. **Active Chilled Beams (ACB):** Combine the finned chilled-water coil with an integrated **DOAS primary-air plenum** and precision nozzles. Dry, conditioned primary ventilation air enters at low static pressure (**$50\text{ to }150\ \text{Pa}$**, far lower than the $300\text{ to }750\ \text{Pa}$ required by legacy perimeter induction cabinets) and jets through the nozzles, creating a low-pressure region that draws (**induces**) warm room air upward through the dry chilled-water coil at an **induction ratio $\text{IR} = 2\text{ to }5$**. The mixed airstream discharges horizontally across the ceiling via the **Coandă effect** (a wall-attached jet that clings to the ceiling before gently dropping into the room), preventing drafts and delivering **$400\text{ to }1{,}200\ \text{W/m}$** of total sensible cooling.

> [!info] Coandă effect (ceiling jet attachment)
> The **Coandă effect** is the tendency of a fluid jet discharged parallel to a nearby flat surface (such as an office ceiling) to entrain ambient air only on its exposed underside, creating a low-pressure zone between the jet and the ceiling that pulls the jet tight against the ceiling.
>
> In an active chilled beam, the Coandă effect allows cool mixed air ($17\text{ to }19\ ^\circ\text{C}$) to travel $2\text{ to }4\ \text{m}$ horizontally across the ceiling and mix thoroughly with warm room air before descending into the occupied zone at comfortable velocities ($\le 0.25\ \text{m/s}$).
>
> *(ASHRAE Active and Passive Beam Application Design Guide, 2014)*

![[adv-hvac-04-chilled-beams.webp|480]]
*Cross-section comparison of a passive chilled beam relying on buoyancy-driven natural convection (left) and an active chilled beam using DOAS primary-air induction and horizontal Coandă ceiling discharge (right). Based on ASHRAE Active and Passive Beam Application Design Guide (2014).*

### 4.2 Rating standards, capacity equation, and condensation safeguards

Chilled beams are tested and rated under **EN 14518** (passive beams), **EN 15116** (active beams in Europe), and **AHRI Standard 1240** (active beams in North America). Water-side sensible cooling output is correlated against the **mean water-to-room temperature difference ($\Delta T_m$)**:

$$\Delta T_m = T_{\text{room}} - \frac{T_{w,\text{in}} + T_{w,\text{out}}}{2}, \qquad \dot{Q}_{\text{beam,w}} = K\,(\Delta T_m)^n$$

For a passive chilled beam governed by natural convection, the exponent is **$n \approx 1.3\text{ to }1.5$**; for an active chilled beam governed by forced induction over the coil, the exponent is nearly linear (**$n \approx 1.0$**). Typical chilled-water temperature rise across a beam coil is **$\Delta T_w = 2.0\text{ to }3.5\ ^\circ\text{C}$** (for example, $14.5\ ^\circ\text{C}$ entering, $17.5\ ^\circ\text{C}$ leaving).

Because the beam has no drain pan, three mandatory layers protect against condensation in humid climates like the Philippines:

1. **Dew-point safety margin:** Keep entering chilled-water temperature **$T_{w,\text{in}} \ge T_{\text{dp,room}} + 1.5\text{ to }2.0\ ^\circ\text{C}$**. At $24\ ^\circ\text{C}$ and $50\%\ \text{RH}$, $T_{\text{dp,room}} = 12.95\ ^\circ\text{C}$, so $T_{w,\text{in}} \ge 14.5\ ^\circ\text{C}$.
2. **Active condensation monitoring:** Strap-on condensation sensors mounted on the coldest entering water pipe of each zone signal the building management system (BMS) to close the 2-way zone valve or raise the secondary mixing-loop temperature setpoint before droplets form.
3. **Envelope and ventilation interlocks:** Pair chilled beams with a continuous **100% outdoor-air DOAS** (keeping the building slightly positively pressurized to block humid tropical infiltration) and wire magnetic contact switches on any operable windows to shut off chilled-water flow whenever a window opens.

> [!tip] Quick fact
> **Active chilled beam design benchmarks (ASHRAE / AHRI 1240 / EN 15116):**
> - **Water temperatures:** $14\text{ to }17\ ^\circ\text{C}$ entering, $17\text{ to }20\ ^\circ\text{C}$ leaving ($\Delta T_w = 2\text{ to }3.5\ ^\circ\text{C}$).
> - **Primary air nozzle pressure:** $50\text{ to }150\ \text{Pa}$; induction ratio $\text{IR} = 2\text{ to }5$.
> - **Sensible load split:** Typically **$65\%$ to $75\%$** handled by the dry beam water coil and **$25\%$ to $35\%$** by the cool DOAS primary air; **$100\%$ of room latent load** handled by the DOAS primary air.
> *(ASHRAE Active and Passive Beam Application Design Guide, 2014)*

> [!example] Worked Example 4. Sizing an active chilled beam array for a tropical office zone
> A $60\ \text{m}^2$ enclosed office zone in Makati is maintained at $T_r = 24.0\ ^\circ\text{C}$ and $50\%\ \text{RH}$ ($W_r = 9.30\ \text{g/kg}$, $T_{\text{dp},r} = 12.95\ ^\circ\text{C}$). Design room loads are $\text{RSH} = 4.20\ \text{kW}$ ($70\ \text{W/m}^2$) and $\text{RLH} = 0.75\ \text{kW}$. A DOAS supplies $\dot{V}_p = 100\ \text{L/s}$ ($0.100\ \text{m}^3/\text{s}$) of dry primary air at $T_p = 13.0\ ^\circ\text{C}$ to ceiling active chilled beams ($\text{IR} = 4.0$). Chilled water enters the beams at $T_{w,\text{in}} = 14.5\ ^\circ\text{C}$ and leaves at $T_{w,\text{out}} = 17.5\ ^\circ\text{C}$. Each $2.4\ \text{m}$ active beam has a catalog water-side sensible capacity of $720\ \text{W}$ at $\Delta T_m = 8.0\ \text{K}$.
> Determine: **(a)** the condensation safety margin and mean temperature difference $\Delta T_m$, **(b)** the required DOAS primary-air humidity ratio $W_p$ and dew point to remove $100\%$ of $\text{RLH}$, **(c)** the sensible load split between primary air and beam water coils and the number of beams required, and **(d)** the total chilled-water flow rate ($\text{L/s}$) and total room supply airflow ($\text{L/s}$).
> *(Basis: $\rho = 1.20\ \text{kg/m}^3$, $c_{p,a} = 1.006\ \text{kJ/(kg}\cdot\text{K)}$, $h_{fg} = 2{,}501\ \text{kJ/kg}$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$.)*
>
> **1. Part (a): Condensation safety margin and $\Delta T_m$**
> $$\text{Safety margin} = T_{w,\text{in}} - T_{\text{dp},r} = 14.5 - 12.95 = 1.55\ ^\circ\text{C} \ge 1.5\ ^\circ\text{C}\ (\text{safe})$$
> $$\Delta T_m = T_r - \frac{T_{w,\text{in}} + T_{w,\text{out}}}{2} = 24.0 - \frac{14.5 + 17.5}{2} = 24.0 - 16.0 = 8.00\ \text{K}$$
>
> **2. Part (b): Required DOAS primary-air humidity ratio**
> $$\dot{m}_p = \rho\,\dot{V}_p = (1.20\ \text{kg/m}^3)(0.100\ \text{m}^3/\text{s}) = 0.120\ \text{kg/s}$$
> Because the beam coils remain dry, the DOAS primary air carries $100\%$ of $\text{RLH}$ (the exact moisture balance from [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]], Section 6.2):
> $$W_p = W_r - \frac{\text{RLH}}{\dot{m}_p h_{fg}} = 0.00930 - \frac{0.75\ \text{kW}}{(0.120\ \text{kg/s})(2{,}501\ \text{kJ/kg})} = 0.00680\ \text{kg/kg}\ (6.80\ \text{g/kg})$$
> At $101.325\ \text{kPa}$, $W_p = 6.80\ \text{g/kg}$ corresponds to a primary-air dew point of **$T_{\text{dp},p} = 8.31\ ^\circ\text{C}$** (achievable by a low-temperature DOAS cooling coil or a desiccant-assisted DOAS).
>
> **3. Part (c): Sensible load split and beam count**
> $$\dot{Q}_{s,\text{pri}} = \dot{m}_p c_{p,a}(T_r - T_p) = (0.120\ \text{kg/s})(1.006\ \text{kJ/(kg}\cdot\text{K)})(24.0 - 13.0\ \text{K}) = 1.328\ \text{kW}\ (31.6\%)$$
> $$\dot{Q}_{s,\text{water}} = \text{RSH} - \dot{Q}_{s,\text{pri}} = 4.20 - 1.328 = 2.872\ \text{kW}\ (68.4\%)$$
> $$N_{\text{beams}} = \frac{\dot{Q}_{s,\text{water}}}{q_{\text{beam}}} = \frac{2.872\ \text{kW}}{0.720\ \text{kW/beam}} = 3.99 \longrightarrow \mathbf{4\ \text{beams}}\ (\text{2.4 m each})$$
>
> **4. Part (d): Chilled-water flow rate and total room supply airflow**
> $$\dot{V}_w = \frac{\dot{Q}_{s,\text{water}}}{c_{p,w}(T_{w,\text{out}} - T_{w,\text{in}})} = \frac{2.872\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(17.5 - 14.5\ \text{K})} = 0.229\ \text{L/s}\ (0.057\ \text{L/s per beam})$$
> $$\dot{V}_{\text{induced}} = \text{IR}\cdot\dot{V}_p = (4.0)(100\ \text{L/s}) = 400\ \text{L/s}, \qquad \dot{V}_{\text{supply}} = 100 + 400 = 500\ \text{L/s}$$
>
> > [!success] Answer
> > **(a)** Dew-point safety margin $= \mathbf{1.55\ ^\circ\text{C}}$; $\Delta T_m = \mathbf{8.00\ \text{K}}$.
> > **(b)** Required DOAS primary air $W_p = \mathbf{6.80\ \text{g/kg}}$ ($T_{\text{dp},p} = \mathbf{8.31\ ^\circ\text{C}}$).
> > **(c)** Primary air removes $\mathbf{1.33\ \text{kW}}$ ($31.6\%$); beam coils remove $\mathbf{2.87\ \text{kW}}$ ($68.4\%$); install **$\mathbf{4\ \text{active chilled beams}}$**.
> > **(d)** Total CHW flow $= \mathbf{0.229\ \text{L/s}}$; total room supply airflow $= \mathbf{500\ \text{L/s}}$.

---

## 5. High-temperature chilled water, chiller lift reduction, and system integration

When a central plant supplies chilled water to chilled beams at $14.5\ ^\circ\text{C}$ instead of a conventional AHU coil at $6.7\ ^\circ\text{C}$, the chiller evaporator refrigerant temperature rises by roughly $7.8\ ^\circ\text{C}$ (from $\approx 4.5\ ^\circ\text{C}$ to $\approx 12.3\ ^\circ\text{C}$). In a vapor-compression chiller, compressor shaft work is directly proportional to **temperature lift** ($T_{\text{cond}} - T_{\text{evap}}$). Shrinking that lift lowers the compressor pressure ratio and increases the chiller's actual $\text{COP}$ by roughly **$2.5\%$ to $3.5\%$ per $^\circ\text{C}$** of evaporator temperature rise, producing a **$20\%$ to $36\%$ reduction in chiller compressor power** for the sensible cooling fraction *(ASHRAE Handbook - HVAC Systems and Equipment, Ch. 43; Stoecker & Jones Ch. 10, pp. 195-210)*.

### 5.1 Carnot lift relation and the secondary mixing-loop trap

Modeling a real water-cooled centrifugal chiller as a fixed fraction $f_C$ (typically $0.55\text{ to }0.62$ at design conditions) of the reversed Carnot cycle makes the thermodynamic gain transparent:

$$\text{COP}_{\text{actual}} = f_C \cdot \text{COP}_{\text{Carnot}} = f_C \left(\frac{T_{\text{evap}}}{T_{\text{cond}} - T_{\text{evap}}}\right)$$

where $T_{\text{evap}}$ and $T_{\text{cond}}$ are absolute refrigerant saturation temperatures in kelvin ($\text{K}$).

> [!warning] The secondary mixing-loop trap
> Many buildings generate all chilled water at $6.7\ ^\circ\text{C}$ in one central chiller plant and then use a **3-way mixing valve** (or secondary heat exchanger) to blend $6.7\ ^\circ\text{C}$ supply water with warm $17.5\ ^\circ\text{C}$ return water to feed chilled beams at $14.5\ ^\circ\text{C}$. While this protects the beams from condensation, **irreversible thermal mixing destroys the chiller $\text{COP}$ gain**: the chiller still runs at the cold $4.5\ ^\circ\text{C}$ evaporator lift. To capture the $25\%$ to $35\%$ chiller energy savings, the plant must either install a **dedicated high-temperature chiller** for the chilled-beam loop or pipe two chillers in **series** (producing $14.5\ ^\circ\text{C}$ water after the first chiller for the beams, and chilling only the smaller DOAS stream down to $6.7\ ^\circ\text{C}$ in the second chiller).

### 5.2 Transport energy: DOAS + chilled beams vs. all-air VAV

In [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]] (Section 1), we established that liquid water carries roughly $3{,}470\times$ more heat per unit volume than air at equal $\Delta T$. Moving $70\%$ to $80\%$ of a building's sensible cooling load through small chilled-water pipes instead of giant sheet-metal VAV supply ducts cuts total **air-plus-water transport power** ($\dot{W}_{\text{fan}} + \dot{W}_{\text{pump}}$) by **$60\%$ to $80\%$**, while reducing floor-to-floor structural height by $300\text{ to }450\ \text{mm}$ per story.

![[adv-hvac-05-chiller-lift-and-transport.webp|480]]
*Effect of raising chilled-water supply temperature on chiller COP and kW/TR (left) and total chiller-plus-transport electric power comparison for a 500 kW office sensible load served by all-air VAV vs. DOAS with active chilled beams (right).*

> [!example] Worked Example 5. Chiller lift savings and transport power: VAV vs. DOAS + Active Chilled Beams
> An office building has a $500\ \text{kW}$ sensible cooling load ($\text{RSH} = 500\ \text{kW}$) with $T_r = 24.0\ ^\circ\text{C}$. Compare two central-plant designs operating at the same condensing refrigerant temperature $T_{\text{cond}} = 36.5\ ^\circ\text{C}$ ($309.65\ \text{K}$), evaporator approach $2.2\ ^\circ\text{C}$, and Carnot efficiency ratio $f_C = 0.58$:
> - **Case A (All-Air VAV):** Chiller supplies $6.7\ ^\circ\text{C}$ CHW ($\Delta T_w = 5.5\ \text{K}$, pump $\Delta P = 180\ \text{kPa}$, $\eta_{\text{pump}} = 0.72$). AHU supplies $13.0\ ^\circ\text{C}$ air ($\Delta P_{\text{fan}} = 1{,}100\ \text{Pa}$, $\eta_{\text{fan}} = 0.65$).
> - **Case B (DOAS + Active Chilled Beams):** Dedicated high-temperature chiller supplies $14.5\ ^\circ\text{C}$ CHW ($\Delta T_w = 3.5\ \text{K}$, pump $\Delta P = 180\ \text{kPa}$, $\eta_{\text{pump}} = 0.72$) carrying $80\%$ of the sensible load ($400\ \text{kW}$). DOAS moves only $20\%$ of the VAV airflow ($\Delta P_{\text{doas}} = 650\ \text{Pa}$, $\eta_{\text{fan}} = 0.65$).
> Calculate: **(a)** chiller $\text{COP}$, $\text{kW/TR}$, and compressor power for both cases (evaluating the full $500\ \text{kW}$ at each lift), **(b)** fan, pump, and total transport power for both cases, and **(c)** combined plant-plus-transport power savings.
> *(Basis: $\rho_a = 1.20\ \text{kg/m}^3$, $c_{p,a} = 1.006\ \text{kJ/(kg}\cdot\text{K)}$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $1\ \text{TR} = 3.516\ \text{kW}$.)*
>
> **1. Part (a): Chiller lift and compressor power**
> - Case A ($T_{\text{evap},A} = 6.7 - 2.2 = 4.5\ ^\circ\text{C} = 277.65\ \text{K}$):
> $$\text{COP}_A = 0.58 \left(\frac{277.65}{309.65 - 277.65}\right) = (0.58)(8.677) = 5.03 \quad \left(\frac{3.516}{5.03} = 0.699\ \text{kW/TR}\right)$$
> $$\dot{W}_{\text{ch},A} = \frac{500\ \text{kW}}{5.03} = 99.4\ \text{kW}$$
> - Case B ($T_{\text{evap},B} = 14.5 - 2.2 = 12.3\ ^\circ\text{C} = 285.45\ \text{K}$):
> $$\text{COP}_B = 0.58 \left(\frac{285.45}{309.65 - 285.45}\right) = (0.58)(11.795) = 6.84 \quad \left(\frac{3.516}{6.84} = 0.514\ \text{kW/TR}\right)$$
> $$\dot{W}_{\text{ch},B} = \frac{500\ \text{kW}}{6.84} = 73.1\ \text{kW}$$
> Chiller compressor power drops by $99.4 - 73.1 = 26.3\ \text{kW}$ (**$26.4\%$ savings**; $\text{COP}$ rises **$35.9\%$**).
>
> **2. Part (b): Transport power (fans + chilled-water pumps)**
> - Case A (All-Air VAV):
> $$\dot{V}_{\text{air,VAV}} = \frac{500\ \text{kW}}{(1.20\ \text{kg/m}^3)(1.006\ \text{kJ/(kg}\cdot\text{K)})(24.0 - 13.0\ \text{K})} = 37.65\ \text{m}^3/\text{s}$$
> $$\dot{W}_{\text{fan,VAV}} = \frac{\dot{V}_{\text{air,VAV}}\,\Delta P_{\text{fan}}}{\eta_{\text{fan}}} = \frac{(37.65\ \text{m}^3/\text{s})(1{,}100\ \text{Pa})}{(0.65)(1{,}000\ \text{W/kW})} = 63.72\ \text{kW}$$
> $$\dot{V}_{w,\text{VAV}} = \frac{500\ \text{kW}}{(4.187)(5.5\ \text{K})} = 21.71\ \text{L/s}, \qquad \dot{W}_{\text{pump,VAV}} = \frac{(0.02171\ \text{m}^3/\text{s})(180\ \text{kPa})}{0.72} = 5.43\ \text{kW}$$
> $$\dot{W}_{\text{trans,VAV}} = 63.72 + 5.43 = 69.15\ \text{kW}$$
> - Case B (DOAS + Active Chilled Beams):
> $$\dot{V}_{\text{DOAS}} = 0.20(37.65) = 7.53\ \text{m}^3/\text{s}, \qquad \dot{W}_{\text{fan,DOAS}} = \frac{(7.53)(650)}{(0.65)(1{,}000)} = 7.53\ \text{kW}$$
> $$\dot{V}_{w,\text{ACB}} = \frac{400\ \text{kW}}{(4.187)(3.5\ \text{K})} = 27.30\ \text{L/s}, \qquad \dot{W}_{\text{pump,ACB}} = \frac{(0.02730\ \text{m}^3/\text{s})(180\ \text{kPa})}{0.72} = 6.82\ \text{kW}$$
> $$\dot{W}_{\text{trans,ACB}} = 7.53 + 6.82 = 14.35\ \text{kW}$$
> Transport power drops by $69.15 - 14.35 = 54.80\ \text{kW}$ (**$79.2\%$ savings**).
>
> **3. Part (c): Combined plant-plus-transport power**
> $$\dot{W}_{\text{total},A} = 99.36 + 69.15 = 168.5\ \text{kW}, \qquad \dot{W}_{\text{total},B} = 73.08 + 14.35 = 87.4\ \text{kW}$$
> $$\text{Total power reduction} = \frac{168.5 - 87.4}{168.5} \times 100\% = 48.1\%$$
>
> > [!success] Answer
> > **(a)** Case A: $\text{COP} = \mathbf{5.03}$ ($\mathbf{0.699\ \text{kW/TR}}$, $\mathbf{99.4\ \text{kW}}$); Case B: $\text{COP} = \mathbf{6.84}$ ($\mathbf{0.514\ \text{kW/TR}}$, $\mathbf{73.1\ \text{kW}}$) (a **$26.4\%$** chiller power reduction).
> > **(b)** Transport power falls from **$\mathbf{69.2\ \text{kW}}$** (VAV) to **$\mathbf{14.4\ \text{kW}}$** (DOAS + ACB), a **$79.2\%$** reduction.
> > **(c)** Combined power drops from **$\mathbf{168.5\ \text{kW}}$** to **$\mathbf{87.4\ \text{kW}}$** (**$48.1\%$ total savings**).

---

## 6. District cooling plants (DCP), load diversity, and Energy Transfer Stations (ETS)

A **District Cooling Plant (DCP)** scales the single-building central chilled-water plant ([[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]], Section 7) into an urban thermal utility. One industrial plant housing large centrifugal chillers ($2{,}000\text{ to }5{,}000\ \text{TR}$ per machine, totaling $10{,}000\text{ to }100{,}000+\ \text{TR}$), cooling towers, and thermal storage tanks pumps chilled water through pairs of buried, pre-insulated carbon-steel or HDPE distribution mains ($300\text{ to }1{,}200\ \text{mm}$ diameter) beneath city streets to dozens of office towers, malls, hospitals, and condominiums. In the Philippines, major business districts such as Bonifacio Global City (BGC) and Filinvest City Alabang operate commercial district cooling networks, eliminating rooftop cooling towers and plant rooms from individual customer towers *(ASHRAE District Cooling Guide, 2nd ed., 2019)*.

### 6.1 Load diversity factor and high-$\Delta T$ distribution

Two physical principles make a district cooling plant far more economical than separate building chiller rooms:

1. **Load Diversity Factor ($D_F$):** Different building types hit peak cooling demand at different hours. Office towers peak at 2:00 PM on weekdays, retail malls peak on weekend afternoons, and hotels or residential towers peak in the evening. The coincident district peak is therefore smaller than the arithmetic sum of individual building peaks:
   $$D_F = \frac{\dot{Q}_{\text{coincident peak}}}{\sum_{i=1}^{N} \dot{Q}_{\text{peak},i}}$$
   Mixed-use commercial districts typically achieve **$D_F = 0.65\text{ to }0.85$**, cutting installed chiller capital cost and eliminating redundant $N+1$ standby chillers in every single building.
2. **High-$\Delta T$ Distribution ($8\text{ to }10\ ^\circ\text{C}$ vs. conventional $5.5\ ^\circ\text{C}$):** Because distribution mains run kilometers underground, pipe trenching and pumping power dominate lifecycle cost. District plants therefore supply colder water (**$4.0\text{ to }5.5\ ^\circ\text{C}$**) and require warmer return water (**$13.0\text{ to }15.0\ ^\circ\text{C}$**) for a design spread of **$\Delta T_{\text{DCP}} = 8.0\text{ to }10.0\ ^\circ\text{C}$** ($14\text{ to }18\ ^\circ\text{F}$). Since $\dot{V}_w = \dot{Q}/(\rho_w c_{p,w}\Delta T)$, a $9.0\ ^\circ\text{C}$ spread instead of $5.5\ ^\circ\text{C}$ cuts volumetric flow to $61\%$ of standard flow and reduces pumping power to $(0.61)^3 \approx 23\%$ in an identical pipe network.

> [!tip] Quick fact
> **District cooling high-$\Delta T$ hydronic rule of thumb:**
> - Standard single-building CHW ($\Delta T = 5.56\ ^\circ\text{C} / 10\ ^\circ\text{F}$): **$0.151\ \text{L/(s}\cdot\text{TR)}$** ($2.4\ \text{gpm/TR}$).
> - District cooling high-$\Delta T$ ($\Delta T = 9.0\ ^\circ\text{C} / 16.2\ ^\circ\text{F}$): **$0.093\ \text{L/(s}\cdot\text{TR)}$** ($1.48\ \text{gpm/TR}$), which cuts distribution flow by nearly **$40\%$**.
> *(ASHRAE District Cooling Guide, 2nd ed., 2019)*

### 6.2 Energy Transfer Stations (ETS), BTU metering, and low-$\Delta T$ penalties

At each customer building's basement mechanical room, the buried district mains terminate at an **Energy Transfer Station (ETS)** rather than connecting directly into the building's risers. The core of an indirect ETS is a stainless-steel **plate-and-frame heat exchanger** sized for a tight **$1.0\text{ to }1.5\ ^\circ\text{C}$ approach temperature** ($T_{\text{sec,supply}} - T_{\text{pri,supply}}$). Hydraulic isolation via an ETS prevents a 50-story building's static water head ($\approx 1{,}500\text{ to }2{,}000\ \text{kPa}$) from over-pressurizing low-rise neighbors on the district loop, protects the central utility from building-side water contamination or leaks, and establishes a clear ownership boundary.

> [!info] Custody-transfer BTU meter (thermal energy meter)
> A **BTU meter** (or thermal energy meter) measures the exact cooling power and cumulative refrigeration ton-hours delivered to a customer building at the ETS primary side using an inline electromagnetic or ultrasonic flowmeter paired with matched platinum RTD temperature sensors on the supply and return pipes.
>
> Formula: $\dot{Q}_{\text{ETS}} = \rho_w\,c_{p,w}\,\dot{V}_{\text{pri}}\,(T_{\text{pri,ret}} - T_{\text{pri,sup}})$, integrated over time as $E = \int \dot{Q}_{\text{ETS}}\,dt$ (billed in $\text{TR}\cdot\text{h}$ or $\text{kWh}_{\text{th}}$).
>
> *(ASHRAE District Cooling Guide, 2nd ed., 2019)*

Because a single building suffering from **low-$\Delta T$ syndrome** (leaky 3-way valves, fouled AHU coils, or oversized pumps returning cold water to the district main) forces the utility to pump excessive flow and start extra chillers, district cooling contracts enforce strict **minimum return-temperature / $\Delta T$ clauses**. If a customer's primary return temperature drops below the contracted threshold (for instance, below $12.5\ ^\circ\text{C}$), the ETS control valve either throttles flow or triggers a financial low-$\Delta T$ surcharge.

![[adv-hvac-06-district-cooling-ets.webp|480]]
*District cooling architecture showing the central plant with series-counterflow chillers and thermal storage, buried pre-insulated high-Delta-T mains, custody-transfer BTU meter, and a building Energy Transfer Station (ETS) providing hydraulic isolation through a plate-and-frame heat exchanger. Based on ASHRAE District Cooling Guide, 2nd ed. (2019).*

> [!example] Worked Example 6. Sizing a District Cooling Plant, high-$\Delta T$ mains, and building ETS
> A mixed-use district development comprises four buildings with individual non-coincident peak cooling loads: Office Tower ($3{,}200\ \text{TR}$), Retail Mall ($2{,}800\ \text{TR}$), Hotel ($1{,}600\ \text{TR}$), and Residential Tower ($2{,}400\ \text{TR}$). The district load diversity factor is $D_F = 0.78$. The central plant distributes chilled water at $4.5\ ^\circ\text{C}$ supply and $13.5\ ^\circ\text{C}$ return ($\Delta T_{\text{DCP}} = 9.0\ ^\circ\text{C}$).
> **(a)** Calculate the coincident peak plant load ($\text{TR}$ and $\text{kW}$) and the required main distribution flow rate ($\text{L/s}$), comparing it and its relative pumping power (in an identical pipe network) against a standard $\Delta T = 5.5\ ^\circ\text{C}$ loop.
> **(b)** At the Retail Mall ETS ($2{,}800\ \text{TR}$), primary water arrives at $4.8\ ^\circ\text{C}$ ($0.3\ ^\circ\text{C}$ pipe heat gain) and leaves at $13.8\ ^\circ\text{C}$. The plate heat exchanger has a $1.2\ ^\circ\text{C}$ approach temperature, and the mall secondary loop returns at $12.6\ ^\circ\text{C}$. Find the ETS primary flow rate, secondary supply temperature, and secondary flow rate.
> **(c)** If poorly tuned mall coils cause primary return temperature to fall to $10.8\ ^\circ\text{C}$ ($\Delta T_{\text{pri}} = 6.0\ ^\circ\text{C}$) at full $2{,}800\ \text{TR}$ load, calculate the percentage jump in primary water flow demanded from the district utility.
> *(Basis: $1\ \text{TR} = 3.516\ \text{kW}$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $1\ \text{kg/s} = 1\ \text{L/s}$.)*
>
> **1. Part (a): Coincident peak load, main flow, and high-$\Delta T$ pumping ratio**
> $$\sum \dot{Q}_{\text{peak}} = 3{,}200 + 2{,}800 + 1{,}600 + 2{,}400 = 10{,}000\ \text{TR}$$
> $$\dot{Q}_{\text{coinc}} = D_F \sum \dot{Q}_{\text{peak}} = (0.78)(10{,}000\ \text{TR}) = 7{,}800\ \text{TR} = (7{,}800)(3.516) = 27{,}425\ \text{kW}$$
> $$\dot{V}_{\text{high-}\Delta T} = \frac{27{,}424.8\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(9.0\ \text{K})} = 727.8\ \text{L/s}$$
> $$\dot{V}_{\text{std-}\Delta T} = \frac{27{,}424.8\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(5.5\ \text{K})} = 1{,}190.9\ \text{L/s}$$
> $$\frac{\dot{V}_{\text{high-}\Delta T}}{\dot{V}_{\text{std-}\Delta T}} = \frac{5.5}{9.0} = 0.6111, \qquad \frac{\dot{W}_{\text{pump,high-}\Delta T}}{\dot{W}_{\text{pump,std}}} = (0.6111)^3 = 0.228\ (\mathbf{77.2\%\ \text{pumping power reduction}})$$
>
> **2. Part (b): Retail Mall ETS primary and secondary loops**
> $$\dot{Q}_{\text{mall}} = (2{,}800\ \text{TR})(3.516\ \text{kW/TR}) = 9{,}844.8\ \text{kW}$$
> $$\dot{V}_{\text{ETS,pri}} = \frac{9{,}844.8\ \text{kW}}{(4.187)(13.8 - 4.8\ \text{K})} = 261.3\ \text{L/s}$$
> $$T_{\text{sec,sup}} = T_{\text{pri,sup}} + \Delta T_{\text{approach}} = 4.8 + 1.2 = 6.0\ ^\circ\text{C}$$
> $$\dot{V}_{\text{ETS,sec}} = \frac{9{,}844.8\ \text{kW}}{(4.187)(12.6 - 6.0\ \text{K})} = 356.3\ \text{L/s}$$
>
> **3. Part (c): Low-$\Delta T$ primary flow surge**
> $$\dot{V}_{\text{ETS,low-}\Delta T} = \frac{9{,}844.8\ \text{kW}}{(4.187)(10.8 - 4.8\ \text{K})} = 391.9\ \text{L/s}$$
> $$\text{Flow increase} = \frac{391.9 - 261.3}{261.3} \times 100\% = \left(\frac{9.0}{6.0} - 1\right) \times 100\% = +50.0\%$$
>
> > [!success] Answer
> > **(a)** Coincident peak $= \mathbf{7{,}800\ \text{TR}}$ ($\mathbf{27{,}425\ \text{kW}}$); high-$\Delta T$ main flow $= \mathbf{727.8\ \text{L/s}}$ vs. $1{,}191\ \text{L/s}$ at $5.5\ ^\circ\text{C}$ (**$77.2\%$ pumping power cut** for identical pipes).
> > **(b)** Mall ETS primary flow $= \mathbf{261.3\ \text{L/s}}$; secondary supply $= \mathbf{6.0\ ^\circ\text{C}}$; secondary flow $= \mathbf{356.3\ \text{L/s}}$.
> > **(c)** Dropping primary $\Delta T$ from $9.0\ ^\circ\text{C}$ to $6.0\ ^\circ\text{C}$ forces a **$\mathbf{+50.0\%}$ surge** in primary district flow ($391.9\ \text{L/s}$).

---

## 7. Cool thermal energy storage (TES) and district plant optimization

A **stratified chilled-water Thermal Energy Storage (TES) tank** looks like a giant insulated cylindrical water silo ($12\text{ to }25\ \text{m}$ tall, holding $5{,}000\text{ to }30{,}000\ \text{m}^3$ of water) standing beside a district cooling plant. Inside, there are no mechanical baffles or membranes separating cold and warm water. Instead, natural buoyancy keeps cold, dense $4.5\ ^\circ\text{C}$ water ($\rho = 999.97\ \text{kg/m}^3$, right near water's $4\ ^\circ\text{C}$ maximum density) cleanly at the bottom beneath warmer, lighter $13.5\ ^\circ\text{C}$ return water ($\rho = 999.31\ \text{kg/m}^3$) at the top. A thin horizontal transition band called the **thermocline** ($0.5\text{ to }1.0\ \text{m}$ thick) moves upward during nighttime charging and downward during daytime discharging. If inlet diffuser velocities are too high, turbulent jet mixing destroys the thermocline and ruins the tank's usable cooling capacity *(ASHRAE Design Guide for Cool Thermal Storage, 2nd ed., 2019)*.

### 7.1 Stratified chilled-water TES vs. ice thermal storage

Engineers evaluate two dominant cool TES technologies:

1. **Stratified Chilled-Water TES (Sensible Storage):** Uses standard water chillers running at normal evaporator temperatures ($4.0\text{ to }5.5\ ^\circ\text{C}$) with **no efficiency penalty**. Low-velocity radial or octagonal slot diffusers keep the inlet **Froude number** low ($\text{Fr} \le 1.0\text{ to }2.0$) and the **Richardson number** high ($\text{Ri} > 0.25$) so buoyancy suppresses vertical mixing. The usable fraction of geometric tank volume is captured by the **Figure of Merit ($\text{FOM}$)**, typically **$0.85\text{ to }0.95$** for well-engineered tanks:
   $$V_{\text{CHW tank}} = \frac{E_{\text{TES}}}{\rho_w\,c_{p,w}\,\Delta T \cdot \text{FOM}}$$
   At $\Delta T = 9.0\ ^\circ\text{C}$ and $\text{FOM} = 0.90$, a stratified CHW tank requires roughly **$0.37\ \text{m}^3/(\text{TR}\cdot\text{h})$** ($13\ \text{ft}^3/\text{ton}\cdot\text{h}$). Because volume scales inversely with $\Delta T$, stratified tanks are most economical in high-$\Delta T$ district cooling plants ($\Delta T \ge 8\ ^\circ\text{C}$).
2. **Ice Thermal Storage (Latent Storage):** Freezes water around submerged glycol coils (internal-melt ice-on-coil) or inside plastic spheres (encapsulated ice) using $-6\text{ to }-4\ ^\circ\text{C}$ ethylene/propylene glycol. Water's latent heat of fusion (**$h_{sf} = 333.5\ \text{kJ/kg}$** or $144\ \text{Btu/lb}$) packs **$4\text{ to }6\times$ more cooling per cubic meter** than sensible chilled water. Tank volume therefore falls to **$0.068\text{ to }0.10\ \text{m}^3/(\text{TR}\cdot\text{h})$** ($2.4\text{ to }3.5\ \text{ft}^3/\text{ton}\cdot\text{h}$). The trade-off is a **$25\%$ to $35\%$ chiller $\text{COP}$ penalty** during ice-making mode because the evaporator must run near $-8\ ^\circ\text{C}$ instead of $+3\ ^\circ\text{C}$.

> [!tip] Quick fact
> **When to choose Stratified CHW TES vs. Ice TES:**
> - **Stratified CHW TES:** Best for large district cooling plants and campuses ($> 2{,}000\ \text{TR}\cdot\text{h}$) with available ground area and high $\Delta T$ ($8\text{ to }11\ ^\circ\text{C}$); zero chiller ice-making $\text{COP}$ penalty and doubles as fire-protection water reserve.
> - **Ice TES:** Best for space-constrained urban basements and retrofit towers where footprint is scarce and utility peak/off-peak tariff spread justifies the lower nighttime ice-making $\text{COP}$.
> *(ASHRAE Design Guide for Cool Thermal Storage, 2nd ed., 2019)*

### 7.2 Dispatch strategies and series-counterflow chillers

Under Philippine Time-of-Use (TOU) electricity tariffs and monthly peak-demand charges (measured in $\text{PHP/kW}\cdot\text{month}$ over the highest 15-minute demand interval), TES operates under two main dispatch strategies:

- **Full Storage:** Chillers stay completely **off** during the entire on-peak tariff window (for example, 08:00 to 18:00), and TES supplies $100\%$ of on-peak cooling. This yields maximum peak electric demand savings ($100\%$ chiller demand shaved) but requires the largest TES tank and enough off-peak chiller capacity to recharge in $10\text{ to }14\ \text{h}$.
- **Partial Storage (Load-Leveling):** Chillers run at a **constant average output 24 hours per day** ($\dot{Q}_{\text{chiller}} = E_{\text{daily}} / 24\ \text{h}$). During low-load nighttime hours, surplus chiller capacity charges the TES tank; during daytime peak hours, the tank discharges alongside the chillers to cover the peak above the average line. Load-leveling minimizes **both** installed chiller tonnage (often cutting chiller plant size by $40\%$ to $50\%$) and TES tank size.
- **Series-Counterflow Chillers:** In high-$\Delta T$ district plants ($4.5\ ^\circ\text{C} / 13.5\ ^\circ\text{C}$), piping two chillers in **series on both evaporator and condenser sides** (counterflow) lets the upstream chiller operate at a higher evaporator temperature ($9.0\ ^\circ\text{C}$ leaving) and lower condensing temperature, trimming total plant $\text{kW/TR}$ by **$5\%$ to $8\%$** compared to parallel chillers.

![[adv-hvac-07-tes-stratified-and-dispatch.webp|480]]
*Stratified chilled-water thermal energy storage tank showing warm return water above the thermocline and dense 4.5 deg C stored water below (left), paired with a 24-hour district load-leveling dispatch profile (right). Based on ASHRAE Design Guide for Cool Thermal Storage, 2nd ed. (2019).*

> [!example] Worked Example 7. Sizing a stratified CHW TES tank vs. ice TES under load-leveling dispatch
> A district cooling campus has a 24-hour design cooling load totaling $E_{\text{daily}} = 144{,}000\ \text{TR}\cdot\text{h}$ with a daytime peak of $12{,}000\ \text{TR}$. During the 10-hour on-peak tariff window (08:00 to 18:00), the campus consumes $E_{\text{peak}} = 100{,}000\ \text{TR}\cdot\text{h}$ (average $10{,}000\ \text{TR}$); during the 14-hour off-peak window, it consumes $44{,}000\ \text{TR}\cdot\text{h}$. The plant uses **load-leveling partial storage** with a stratified chilled-water tank ($\Delta T = 9.0\ ^\circ\text{C}$, $\text{FOM} = 0.90$, tank height $H = 18.0\ \text{m}$). Chiller plant efficiency is $0.62\ \text{kW/TR}$, and the utility peak demand charge is $\text{PHP } 750/\text{kW}\cdot\text{month}$.
> Compute: **(a)** the required load-leveling chiller capacity ($\text{TR}$) and TES storage capacity ($\text{TR}\cdot\text{h}$ and $\text{GJ}$), **(b)** the stratified CHW tank volume ($\text{m}^3$), specific volume ($\text{m}^3/\text{TR}\cdot\text{h}$), and cylindrical diameter $D$ ($\text{m}$), **(c)** the equivalent ice storage tank volume ($\text{m}^3$) assuming $h_{sf} = 333.5\ \text{kJ/kg}$, $9.0\ ^\circ\text{C}$ sensible warming of melted ice, $\rho_{\text{ice}} = 917\ \text{kg/m}^3$, and $55\%$ ice packing factor, and **(d)** the peak electric demand shaved ($\text{kW}$) and annual demand-charge savings ($\text{PHP}$).
> *(Basis: $1\ \text{TR} = 3.516\ \text{kW}$, $1\ \text{TR}\cdot\text{h} = 12{,}657.6\ \text{kJ}$, $\rho_w = 1{,}000\ \text{kg/m}^3$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$.)*
>
> **1. Part (a): Load-leveling chiller capacity and required TES energy**
> $$\dot{Q}_{\text{chiller,LL}} = \frac{E_{\text{daily}}}{24\ \text{h}} = \frac{144{,}000\ \text{TR}\cdot\text{h}}{24\ \text{h}} = 6{,}000\ \text{TR}\ (\text{50\% smaller than 12,000 TR peak})$$
> During the 10-hour on-peak window, the chillers supply $(6{,}000\ \text{TR})(10\ \text{h}) = 60{,}000\ \text{TR}\cdot\text{h}$, so the TES tank must discharge:
> $$E_{\text{TES}} = 100{,}000 - 60{,}000 = 40{,}000\ \text{TR}\cdot\text{h}$$
> *(Check off-peak recharge: $(6{,}000\ \text{TR})(14\ \text{h}) - 44{,}000 = 84{,}000 - 44{,}000 = 40{,}000\ \text{TR}\cdot\text{h}$, exact daily balance.)*
> $$E_{\text{TES,kJ}} = (40{,}000\ \text{TR}\cdot\text{h})(3.516\ \text{kW/TR})(3{,}600\ \text{s/h}) = 5.0630 \times 10^8\ \text{kJ} = 506.30\ \text{GJ}$$
>
> **2. Part (b): Stratified chilled-water tank volume and diameter**
> $$V_{\text{CHW}} = \frac{E_{\text{TES,kJ}}}{\rho_w\,c_{p,w}\,\Delta T \cdot \text{FOM}} = \frac{5.0630 \times 10^8\ \text{kJ}}{(1{,}000\ \text{kg/m}^3)(4.187\ \text{kJ/(kg}\cdot\text{K)})(9.0\ \text{K})(0.90)} = 14{,}929\ \text{m}^3$$
> $$\text{Specific volume} = \frac{14{,}929\ \text{m}^3}{40{,}000\ \text{TR}\cdot\text{h}} = 0.373\ \text{m}^3/(\text{TR}\cdot\text{h})$$
> $$D = \sqrt{\frac{4\,V_{\text{CHW}}}{\pi\,H}} = \sqrt{\frac{4(14{,}929\ \text{m}^3)}{\pi(18.0\ \text{m})}} = 32.50\ \text{m}$$
>
> **3. Part (c): Equivalent ice storage tank volume**
> Total cooling per kg of ice melted and warmed by $9.0\ ^\circ\text{C}$:
> $$q_{\text{ice}} = h_{sf} + c_{p,w}\Delta T = 333.5 + (4.187)(9.0) = 371.2\ \text{kJ/kg}$$
> $$m_{\text{ice}} = \frac{5.0630 \times 10^8\ \text{kJ}}{371.2\ \text{kJ/kg}} = 1.364 \times 10^6\ \text{kg}\ (1{,}364\ \text{tonnes})$$
> $$V_{\text{ice tank}} = \frac{m_{\text{ice}}}{\rho_{\text{ice}}\cdot\text{IPF}} = \frac{1.364 \times 10^6\ \text{kg}}{(917\ \text{kg/m}^3)(0.55)} = 2{,}705\ \text{m}^3\ \left(0.068\ \text{m}^3/(\text{TR}\cdot\text{h})\right)$$
> The ice tank is $14{,}929 / 2{,}705 = \mathbf{5.52\times}$ smaller in volume than the stratified CHW tank.
>
> **4. Part (d): Peak electric demand shaved and annual demand-charge savings**
> $$\Delta \dot{W}_{\text{peak}} = (12{,}000 - 6{,}000\ \text{TR})(0.62\ \text{kW/TR}) = 3{,}720\ \text{kW}$$
> $$\text{Annual savings} = (3{,}720\ \text{kW})(\text{PHP } 750/\text{kW}\cdot\text{month})(12\ \text{months/yr}) = \text{PHP } 33.48\ \text{million/yr}$$
>
> > [!success] Answer
> > **(a)** Load-leveling chiller $= \mathbf{6{,}000\ \text{TR}}$; TES capacity $= \mathbf{40{,}000\ \text{TR}\cdot\text{h}}$ ($\mathbf{506.3\ \text{GJ}}$).
> > **(b)** Stratified CHW tank $= \mathbf{14{,}929\ \text{m}^3}$ ($\mathbf{0.373\ \text{m}^3/\text{TR}\cdot\text{h}}$), diameter $D = \mathbf{32.5\ \text{m}}$ at $18\ \text{m}$ height.
> > **(c)** Equivalent ice TES tank $= \mathbf{2{,}705\ \text{m}^3}$ (**$5.52\times$ smaller**).
> > **(d)** Peak demand shaved $= \mathbf{3{,}720\ \text{kW}}$; annual demand savings $= \mathbf{\text{PHP } 33.48\ \text{million/yr}}$.

---

## 8. Self-checks

> [!question]- 1. Why does air leaving a rotary solid desiccant wheel emerge significantly hotter than the entering humid air even though no heater sits in the process duct?
> > [!success]- Answer
> > Adsorption converts water vapor into an adsorbed phase on the desiccant pores, releasing the latent heat of vaporization ($h_{fg} \approx 2{,}501\ \text{kJ/kg}$) plus the heat of adsorption ($\Delta h_{\text{ads}}$) directly into the process airstream. Combined with sensible heat carried over by the rotating wheel matrix from the regeneration sector, this makes the drying process near-isenthalpic (slightly above constant enthalpy), so dry-bulb temperature rises sharply as humidity ratio drops.

> [!question]- 2. An engineer specifies an enthalpy recovery wheel rotating at 15 rpm to dry outdoor air down to a 4 deg C dew point for a dry room. What is wrong with this selection?
> > [!success]- Answer
> > A fast-rotating enthalpy recovery wheel ($10\text{ to }20\ \text{rpm}$) has no regeneration heater and only exchanges heat and moisture passively between outdoor air and building exhaust; it cannot dry outdoor air below the exhaust air's humidity ratio. Achieving a $4\ ^\circ\text{C}$ dew point requires an active desiccant dehumidification wheel rotating slowly at $8\text{ to }15\ \text{rph}$ with a dedicated $90\text{ to }140\ ^\circ\text{C}$ regeneration sector.

> [!question]- 3. Why does an internally cooled liquid desiccant conditioner achieve lower leaving humidity ratios than an adiabatic liquid desiccant tower using the same salt concentration?
> > [!success]- Answer
> > Equilibrium water-vapor pressure over a $\text{LiCl}$ or $\text{LiBr}$ solution rises strongly with temperature. In an adiabatic conditioner, the heat of absorption warms the salt film and raises its surface vapor pressure and shrinks the vapor-pressure driving force. Internal cooling removes the heat of absorption continuously, keeping the film cool and maintaining a steep vapor-pressure gradient along the entire contactor height.

> [!question]- 4. A room with active chilled beams is held at $24\ ^\circ\text{C}$ and $55\%\ \text{RH}$ ($T_{\text{dp}} = 14.4\ ^\circ\text{C}$). A technician sets the chilled-beam entering water temperature to $13.5\ ^\circ\text{C}$ to boost sensible capacity. What physical failure follows?
> > [!success]- Answer
> > Because $13.5\ ^\circ\text{C}$ is below the $14.4\ ^\circ\text{C}$ room dew point, water vapor condenses directly on the chilled-beam fins and headers. Since chilled beams have no condensate drain pans, droplets will drip from the ceiling onto occupants and equipment. Entering water must stay at least $1.5\text{ to }2.0\ ^\circ\text{C}$ above the room dew point ($\ge 16.0\ ^\circ\text{C}$ at $55\%\ \text{RH}$), or the DOAS must lower room relative humidity to $50\%$ ($T_{\text{dp}} = 12.95\ ^\circ\text{C}$).

> [!question]- 5. A designer installs active chilled beams using $15\ ^\circ\text{C}$ water but generates that water by blending $6.7\ ^\circ\text{C}$ chiller supply with $18\ ^\circ\text{C}$ return water through a 3-way mixing valve. Does the building capture the $25\%$ to $35\%$ chiller lift efficiency gain?
> > [!success]- Answer
> > No. Blending cold $6.7\ ^\circ\text{C}$ water with warm return water is an irreversible thermal mixing process; the central chiller still operates at its cold $4.5\ ^\circ\text{C}$ evaporator temperature and full compressor lift. The building still captures the fan transport savings of chilled beams, but capturing the chiller $\text{COP}$ boost requires a dedicated high-temperature chiller or series-piped chillers.

> [!question]- 6. Why do district cooling utilities enforce strict contractual penalties on customer buildings whose Energy Transfer Station (ETS) returns water at a low $\Delta T$?
> > [!success]- Answer
> > At constant cooling load $\dot{Q}$, required water flow scales inversely with $\Delta T$ ($\dot{V}_w = \dot{Q}/(\rho_w c_{p,w}\Delta T)$). Dropping primary $\Delta T$ from $9\ ^\circ\text{C}$ to $6\ ^\circ\text{C}$ forces a $50\%$ jump in primary district flow, which increases main distribution pumping power along the cube law, exhausts main pipe hydraulic capacity, and forces the central plant to run extra chillers at inefficient part load.

> [!question]- 7. Why is $4.5\ ^\circ\text{C}$ a nearly ideal storage temperature for a stratified chilled-water TES tank, and what happens if the bottom diffuser velocity is oversized?
> > [!success]- Answer
> > Liquid water reaches its maximum density at $4.0\ ^\circ\text{C}$, so $4.5\ ^\circ\text{C}$ water provides the largest possible density difference beneath $13.5\ ^\circ\text{C}$ warm return water without risking evaporator freezing. Oversized diffuser velocity raises the inlet Froude number and generates turbulent plumes that thicken or break the thermocline. That mixing lowers the tank's Figure of Merit ($\text{FOM}$) and usable cooling capacity.

> [!question]- 8. Compare the installed chiller capacity and TES tank volume of a **load-leveling** partial-storage plant against a **full-storage** plant serving the same 24-hour cooling profile.
> > [!success]- Answer
> > A load-leveling plant runs its chillers at a constant 24-hour average rate ($E_{\text{daily}}/24$), yielding the **smallest possible chiller plant** and a smaller TES tank (storing only the daytime load exceeding the 24-hour average). A full-storage plant shuts chillers off completely during the on-peak window, requiring a **much larger TES tank** ($100\%$ of on-peak energy) and larger chillers than load-leveling (sized to recharge during off-peak hours), in exchange for $100\%$ on-peak chiller electric demand elimination.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Desiccant Wheel MRC, RSHI, and Thermal COP (ASHRAE 139)

- **Spot it:** Given process airflow ($\text{m}^3/\text{s}$ or $\text{kg/s}$), inlet/outlet humidity ratios $W_1, W_2$ ($\text{g/kg}$), and regeneration airflow and heater temperatures.
- **3-Minute Steps:**
  1. Convert volumetric standard airflow to mass flow: $\dot{m}_p = 1.20\,\dot{V}_p$ ($\text{kg/s}$).
  2. Convert $W$ from $\text{g/kg}$ to $\text{kg/kg}$ ($\div 1{,}000$) and compute $\text{MRC} = \dot{m}_p(W_1 - W_2)$ in $\text{kg}_w/\text{s}$ ($\times 3{,}600$ for $\text{kg}_w/\text{h}$).
  3. Compute latent cooling $\dot{Q}_{\text{lat}} = \text{MRC} \cdot 2{,}501\ \text{kW}$ and regeneration heat $\dot{Q}_{\text{reg}} = \dot{m}_{\text{reg}} c_p \Delta T_{\text{reg}}$.
  4. Divide: $\text{RSHI} = \dot{Q}_{\text{reg}}/\text{MRC}$ ($\text{kJ/kg}_w$) and $\text{COP}_{\text{th}} = \dot{Q}_{\text{lat}}/\dot{Q}_{\text{reg}} = 2{,}501/\text{RSHI}$.
- **Traps & conventions:** Do not confuse $\text{g/kg}$ with $\text{kg/kg}$ (off by $1{,}000\times$). Never use $\dot{Q}_{\text{post}} = \dot{m}_p(h_2 - h_3)$ as the latent load; $h_2 - h_3$ is the *sensible* post-cooling load after the wheel.
- **Sanity check:** For a single-stage desiccant wheel, $\text{COP}_{\text{th}}$ must lie between $0.45$ and $0.85$ ($\text{RSHI}$ between $2{,}900$ and $5{,}500\ \text{kJ/kg}_w$).

### Pattern 2: Active Chilled Beam Sizing and Dew-Point Verification

- **Spot it:** Given room $T_r$, $\text{RH}$, $\text{RSH}$, $\text{RLH}$, DOAS primary airflow $\dot{V}_p$, primary temperature $T_p$, and chilled-beam water temperatures $T_{w,\text{in}}/T_{w,\text{out}}$.
- **3-Minute Steps:**
  1. Check condensation safety: confirm $T_{w,\text{in}} - T_{\text{dp},r} \ge 1.5\ ^\circ\text{C}$.
  2. Compute required primary humidity ratio for $100\%$ latent removal: $W_p = W_r - \text{RLH}/(\dot{m}_p \cdot 2{,}501)$.
  3. Split sensible load: $\dot{Q}_{s,\text{pri}} = \dot{m}_p (1.006)(T_r - T_p)$, then $\dot{Q}_{s,\text{water}} = \text{RSH} - \dot{Q}_{s,\text{pri}}$.
  4. Size beam count $N = \lceil \dot{Q}_{s,\text{water}} / q_{\text{beam}} \rceil$ and beam water flow $\dot{V}_w = \dot{Q}_{s,\text{water}} / (4.187\,\Delta T_w)$.
- **Traps & conventions:** Never divide $\text{RLH}$ by total induced airflow $\dot{V}_{\text{supply}}$; the dry beam coil removes zero moisture, so only primary mass flow $\dot{m}_p$ removes room latent heat.
- **Sanity check:** Water-side beam cooling typically carries $60\%$ to $75\%$ of $\text{RSH}$, and $\Delta T_w$ across chilled beams is $2\text{ to }3.5\ ^\circ\text{C}$.

### Pattern 3: High-Temperature Chiller Lift Boost and Transport Power

- **Spot it:** Comparing low-temperature CHW ($6.7\ ^\circ\text{C}$) all-air VAV against high-temperature CHW ($14.5\ ^\circ\text{C}$) chilled beams for the same cooling load.
- **3-Minute Steps:**
  1. Convert $T_{\text{evap}} = T_{\text{CHWS}} - \Delta T_{\text{app}} + 273.15$ and $T_{\text{cond}}$ to kelvin ($\text{K}$).
  2. Compute $\text{COP} = f_C\,T_{\text{evap}}/(T_{\text{cond}} - T_{\text{evap}})$ and $\dot{W}_{\text{ch}} = \dot{Q}/\text{COP}$.
  3. Compute fan power $\dot{W}_{\text{fan}} = \dot{V}_{\text{air}}\Delta P_{\text{fan}} / (1{,}000\,\eta_{\text{fan}})$ and pump power $\dot{W}_{\text{pump}} = \dot{V}_w\Delta P_{\text{pump}} / \eta_{\text{pump}}$ (with $\dot{V}_w$ in $\text{m}^3/\text{s}$ and $\Delta P$ in $\text{kPa}$).
- **Traps & conventions:** Always use **kelvin** in the Carnot $\text{COP}$ numerator; using $^\circ\text{C}$ yields nonsense. Keep $\text{Pa} \times \text{m}^3/\text{s} = \text{W}$ and $\text{kPa} \times \text{m}^3/\text{s} = \text{kW}$.
- **Sanity check:** Raising $T_{\text{CHWS}}$ by $8\ ^\circ\text{C}$ should lift $\text{COP}$ by roughly $25\%$ to $38\%$ ($3\%$ to $4\%$ per $^\circ\text{C}$).

### Pattern 4: District Cooling Diversity, High-$\Delta T$ Mains, and ETS Sizing

- **Spot it:** Multiple buildings with peak $\text{TR}$ loads, diversity factor $D_F$, district supply/return temperatures, and ETS plate heat exchanger approach temperature.
- **3-Minute Steps:**
  1. Sum peaks and multiply by diversity: $\dot{Q}_{\text{coinc}} = D_F \sum \dot{Q}_{\text{peak}}$ ($\times 3.516$ for $\text{kW}$).
  2. Compute main flow $\dot{V}_w = \dot{Q}_{\text{coinc}} / (4.187\,\Delta T_{\text{DCP}})$ ($\text{L/s}$).
  3. For pumping ratio at equal pipe size, use $\dot{W}_2/\dot{W}_1 = (\Delta T_1 / \Delta T_2)^3$.
  4. At the ETS: $T_{\text{sec,sup}} = T_{\text{pri,sup}} + \Delta T_{\text{approach}}$; compute primary and secondary flows from their respective $\Delta T$ values.
- **Traps & conventions:** Do not forget the pipe heat gain ($0.2\text{ to }0.5\ ^\circ\text{C}$) if given at the ETS primary inlet, and never confuse primary $\Delta T$ with secondary building $\Delta T$.
- **Sanity check:** At $\Delta T = 9\ ^\circ\text{C}$, main flow is near $0.093\ \text{L/(s}\cdot\text{TR)}$ ($1.48\ \text{gpm/TR}$).

### Pattern 5: Stratified CHW TES Tank Volume and Load-Leveling Chiller Sizing

- **Spot it:** Given 24-hour total cooling energy ($\text{TR}\cdot\text{h}$), on-peak cooling energy ($\text{TR}\cdot\text{h}$) and window length ($t_{\text{peak}}$), tank $\Delta T$, and Figure of Merit ($\text{FOM}$).
- **3-Minute Steps:**
  1. For load-leveling: $\dot{Q}_{\text{ch}} = E_{\text{daily}} / 24\ \text{h}$, then $E_{\text{TES}} = E_{\text{peak}} - \dot{Q}_{\text{ch}}\,t_{\text{peak}}$ ($\text{TR}\cdot\text{h}$).
  2. Convert $E_{\text{TES}}$ to $\text{kJ}$: multiply $\text{TR}\cdot\text{h}$ by $3.516 \times 3{,}600 = 12{,}657.6\ \text{kJ/TR}\cdot\text{h}$.
  3. Compute stratified CHW volume: $V = E_{\text{TES,kJ}} / (1{,}000 \times 4.187 \times \Delta T \times \text{FOM})$ ($\text{m}^3$).
  4. For cylindrical tank diameter at height $H$: $D = \sqrt{4V / (\pi H)}$.
- **Traps & conventions:** Never omit $\text{FOM}$ in the denominator (omitting it under-sizes the tank by $10\%$ to $15\%$). Remember $1\ \text{TR}\cdot\text{h} = 3.516\ \text{kWh}_{\text{th}} = 12{,}657.6\ \text{kJ}$.
- **Sanity check:** Stratified CHW specific volume at $\Delta T = 8\text{ to }10\ ^\circ\text{C}$ sits between $0.33$ and $0.45\ \text{m}^3/(\text{TR}\cdot\text{h})$; ice TES sits between $0.065$ and $0.10\ \text{m}^3/(\text{TR}\cdot\text{h})$.

---

## Appendix A. Formula sheet

### Desiccant dehumidification (ASHRAE Standard 139-2022)

| Quantity | Formula | Units / Typical Values |
|---|---|---|
| Sensible Heat Ratio | $\text{SHR} = \dfrac{\dot{Q}_s}{\dot{Q}_s + \dot{Q}_l}$ | dimensionless ($0.45\text{ to }0.65$ low-SHR) |
| Moisture Removal Capacity | $\text{MRC} = \dot{m}_p\,(W_{p,1} - W_{p,2})$ | $\text{kg}_w/\text{s}$ ($\times 3{,}600 = \text{kg}_w/\text{h}$) |
| Moisture Removal Rate (regen) | $\text{MRR} = \dot{m}_{\text{reg}}\,(W_{\text{reg},2} - W_{\text{reg},1})$ | Valid test: $0.95 \le \text{MRC}/\text{MRR} \le 1.05$ |
| Latent cooling rate | $\dot{Q}_{\text{lat}} = \text{MRC} \cdot h_{fg}$ | $\text{kW}$ ($h_{fg} \approx 2{,}501\ \text{kJ/kg}_w$) |
| Regeneration Specific Heat Input | $\text{RSHI} = \dfrac{\dot{Q}_{\text{reg}}}{\text{MRC}}$ | $\text{kJ/kg}_w$ ($3{,}200\text{ to }4{,}800$ typical) |
| Thermal COP | $\text{COP}_{\text{th}} = \dfrac{\dot{Q}_{\text{lat}}}{\dot{Q}_{\text{reg}}} = \dfrac{h_{fg}}{\text{RSHI}}$ | dimensionless ($0.50\text{ to }0.90$) |
| Liquid desiccant salt balance | $X_2 = \dfrac{X_1\,\dot{m}_{\text{sol},1}}{\dot{m}_{\text{sol},1} + \text{MRC}}$ | mass fraction ($35\%$ to $42\%$ $\text{LiCl}$) |

### Chilled beams, chiller lift, and transport power

| Quantity | Formula | Units / Typical Values |
|---|---|---|
| Condensation safety margin | $T_{w,\text{in}} \ge T_{\text{dp,room}} + (1.5\text{ to }2.0\ ^\circ\text{C})$ | $T_{w,\text{in}} = 14\text{ to }17\ ^\circ\text{C}$ |
| Mean water-to-room $\Delta T_m$ | $\Delta T_m = T_{\text{room}} - \dfrac{T_{w,\text{in}} + T_{w,\text{out}}}{2}$ | $\text{K}$ ($6\text{ to }10\ \text{K}$ typical) |
| Beam water-side capacity | $\dot{Q}_{\text{beam,w}} = K\,(\Delta T_m)^n$ | $n \approx 1.3\text{ to }1.5$ (PCB); $n \approx 1.0$ (ACB) |
| Induction ratio & supply flow | $\text{IR} = \dfrac{\dot{V}_{\text{induced}}}{\dot{V}_p}, \quad \dot{V}_{\text{supply}} = \dot{V}_p(1 + \text{IR})$ | $\text{IR} = 2\text{ to }5$ |
| DOAS primary moisture balance | $W_p = W_r - \dfrac{\text{RLH}}{\dot{m}_p\,h_{fg}}$ | $\text{kg}_w/\text{kg}_{\text{da}}$ |
| Practical chiller lift COP | $\text{COP}_{\text{act}} = f_C \left(\dfrac{T_{\text{evap}}}{T_{\text{cond}} - T_{\text{evap}}}\right)$ | $T$ in $\text{K}$; $f_C \approx 0.55\text{ to }0.62$ |
| Fan / pump shaft power | $\dot{W} = \dfrac{\dot{V}\,\Delta P}{\eta}$ | $\text{kW}$ ($\text{m}^3/\text{s} \times \text{kPa}$) |

### District cooling plants and cool thermal energy storage (TES)

| Quantity | Formula | Units / Typical Values |
|---|---|---|
| Load Diversity Factor | $D_F = \dfrac{\dot{Q}_{\text{coincident peak}}}{\sum \dot{Q}_{\text{peak},i}}$ | $0.65\text{ to }0.85$ (mixed-use) |
| Hydronic flow & BTU meter | $\dot{Q} = \rho_w c_{p,w} \dot{V}_w (T_R - T_S) = 4.187\,\dot{V}_w\,\Delta T$ | $\text{kW}$ ($\dot{V}_w$ in $\text{L/s}$, $\Delta T$ in $\text{K}$) |
| High-$\Delta T$ pumping ratio | $\dfrac{\dot{W}_{\text{pump},2}}{\dot{W}_{\text{pump},1}} = \left(\dfrac{\dot{V}_2}{\dot{V}_1}\right)^3 = \left(\dfrac{\Delta T_1}{\Delta T_2}\right)^3$ | identical pipe geometry |
| ETS secondary supply temp | $T_{\text{sec,sup}} = T_{\text{pri,sup}} + \Delta T_{\text{approach}}$ | $\Delta T_{\text{approach}} = 1.0\text{ to }1.5\ ^\circ\text{C}$ |
| Load-leveling chiller capacity | $\dot{Q}_{\text{ch,LL}} = \dfrac{E_{\text{daily}}}{24\ \text{h}}, \quad E_{\text{TES}} = E_{\text{peak}} - \dot{Q}_{\text{ch,LL}}\,t_{\text{peak}}$ | $\text{TR}$ and $\text{TR}\cdot\text{h}$ |
| Stratified CHW tank volume | $V_{\text{CHW}} = \dfrac{E_{\text{TES}}}{\rho_w\,c_{p,w}\,\Delta T \cdot \text{FOM}}$ | $\text{m}^3$ ($\text{FOM} = 0.85\text{ to }0.95$) |
| Ice storage tank volume | $V_{\text{ice}} = \dfrac{E_{\text{TES}}}{\rho_{\text{ice}}\,(h_{sf} + c_{p,w}\Delta T)\cdot\text{IPF}}$ | $h_{sf} = 333.5\ \text{kJ/kg}$; $\text{IPF} = 0.50\text{ to }0.65$ |

---

## Appendix B. Board traps

1. **Confusing rotary desiccant wheels with enthalpy recovery wheels.** Active desiccant wheels turn slowly ($8\text{ to }15\ \text{rph}$) with a $75\%/25\%$ split and a regeneration heater; enthalpy wheels turn fast ($10\text{ to }20\ \text{rpm}$) with a $50\%/50\%$ split and no heater.
2. **Assuming a desiccant wheel cools the air.** Adsorption releases $h_{fg} + \Delta h_{\text{ads}}$ into the process stream, so air leaves the wheel dry but **hot** ($45\text{ to }70\ ^\circ\text{C}$) and always needs downstream sensible cooling.
3. **Mixing up $\text{g/kg}$ and $\text{kg/kg}$ in $\text{MRC}$ calculations.** Humidity ratio in $\text{MRC} = \dot{m}_p(W_1 - W_2)$ must be in $\text{kg}_w/\text{kg}_{\text{da}}$ (divide $\text{g/kg}$ by $1{,}000$) before multiplying by $h_{fg} = 2{,}501\ \text{kJ/kg}_w$.
4. **Treating solid desiccant $\text{COP}_{\text{th}}$ like vapor-compression electric $\text{COP}$.** A desiccant wheel's $\text{COP}_{\text{th}} \approx 0.65$ is based on low-grade *thermal* heat (which can be free waste heat or solar), not high-grade grid electricity; compare them on a primary-energy or cost basis, never directly.
5. **Using copper or carbon steel in liquid desiccant loops.** Concentrated aqueous $\text{LiCl}$, $\text{LiBr}$, and $\text{CaCl}_2$ rapidly corrode copper and steel; wetted components require titanium or polymer surfaces and mist eliminators.
6. **Selecting chilled-beam water temperature equal to room dew point.** Zero margin invites sweating during transient humidity spikes; always maintain $T_{w,\text{in}} \ge T_{\text{dp,room}} + 1.5\text{ to }2.0\ ^\circ\text{C}$.
7. **Dividing room latent load by total active-beam supply flow.** The chilled-beam water coil stays dry and removes zero moisture; $100\%$ of room latent load must be removed by the DOAS **primary** airflow $\dot{m}_p$ alone.
8. **Claiming chiller $\text{COP}$ savings when using a 3-way mixing valve for chilled beams.** Blending $6.7\ ^\circ\text{C}$ water up to $14.5\ ^\circ\text{C}$ wastes the exergy of the cold chiller; a dedicated high-temperature chiller or series chillers are needed to capture the evaporator lift savings.
9. **Using Celsius instead of Kelvin in Carnot chiller lift formulas.** Always convert $T_{\text{evap}}$ and $T_{\text{cond}}$ to $\text{K}$ ($+273.15$) before evaluating $T_{\text{evap}}/(T_{\text{cond}} - T_{\text{evap}})$.
10. **Applying conventional $2.4\ \text{gpm/TR}$ ($0.151\ \text{L/(s}\cdot\text{TR)}$) to high-$\Delta T$ district cooling mains.** District plants operate at $\Delta T = 8\text{ to }10\ ^\circ\text{C}$ ($\approx 0.093\ \text{L/(s}\cdot\text{TR)}$ at $9\ ^\circ\text{C}$), not $5.5\ ^\circ\text{C}$.
11. **Omitting the Figure of Merit ($\text{FOM}$) when sizing a stratified CHW TES tank.** Thermocline thickness and diffuser dead zones leave $5\%$ to $15\%$ of geometric tank volume unusable; always divide theoretical volume by $\text{FOM} \approx 0.85\text{ to }0.95$.
12. **Forgetting the ice-making chiller $\text{COP}$ penalty.** Ice TES shrinks tank volume by $4\text{ to }6\times$ compared to chilled water, but making ice with $-5\ ^\circ\text{C}$ glycol cuts nighttime chiller efficiency by $25\%$ to $35\%$ compared to $4.5\ ^\circ\text{C}$ water chilling.

---

## Appendix C. Source and figure index

### Authoritative references

| Reference | Scope Used in This Pack | Sections |
|---|---|---|
| ASHRAE Handbook - HVAC Systems and Equipment (2020/2024), Ch. 24 | Sensible-latent decoupling, solid desiccant wheels, liquid desiccant conditioners, regeneration temperatures | Sections 1, 2, 3 |
| ANSI/ASHRAE Standard 139-2022 | Desiccant testing standard air ($1.20\ \text{kg/m}^3$), $\text{MRC}$, $\text{MRR}$, $0.95\text{ to }1.05$ mass balance, $\text{RSHI}$, $\text{COP}_{\text{th}}$ | Section 2, 3 |
| ASHRAE, *Active and Passive Beam Application Design Guide* (2014); AHRI 1240; EN 14518 / EN 15116 | Passive vs. active chilled beam mechanics, Coandă effect, $\Delta T_m$ capacity law, dew-point safety margins, condensation controls | Section 4, 5 |
| W. F. Stoecker & J. W. Jones, *Refrigeration and Air Conditioning*, 2nd ed.; C. P. Arora, 3rd ed. | Psychrometric energy balances, induction ratio notation, chiller Carnot lift thermodynamics | Sections 1, 4, 5 |
| ASHRAE, *District Cooling Guide*, 2nd ed. (2019) | Load diversity factor, high-$\Delta T$ buried distribution mains, plate HX Energy Transfer Stations (ETS), BTU metering, low-$\Delta T$ penalties | Section 6 |
| ASHRAE, *Design Guide for Cool Thermal Storage*, 2nd ed. (2019) | Stratified CHW thermocline physics, Figure of Merit ($\text{FOM}$), ice TES latent storage, full vs. load-leveling dispatch | Section 7 |
| Philippine Mechanical Engineering (PSME) Code & Philippine TOU tariff conventions | Tropical outdoor design context, demand-charge economics, local commercial DCP practice | Sections 1, 6, 7 |

### Figure inventory (`Images/`)

| Figure | File (`Images/`) | Section | Description |
|---|---|---|---|
| Fig. 1 | `adv-hvac-01-decoupling-psychrometrics.webp` | Section 1 | Psychrometric comparison of conventional overcooling-reheat vs. decoupled desiccant + dry sensible cooling |
| Fig. 2 | `adv-hvac-02-rotary-desiccant-wheel.webp` | Section 2 | Rotary desiccant wheel face sectors (process, regeneration, purge) and hybrid post-cooling air train |
| Fig. 3 | `adv-hvac-03-liquid-desiccant-loop.webp` | Section 3 | Internally cooled $\text{LiCl}$ liquid desiccant conditioner, titanium/polymer SHX, and low-grade-heat regenerator |
| Fig. 4 | `adv-hvac-04-chilled-beams.webp` | Section 4 | Side-by-side cross-sections of passive chilled beam (buoyancy plume) and active chilled beam (DOAS induction + Coandă jet) |
| Fig. 5 | `adv-hvac-05-chiller-lift-and-transport.webp` | Section 5 | Chiller $\text{COP}$ and $\text{kW/TR}$ vs. $T_{\text{CHWS}}$ lift reduction and 500 kW VAV vs. DOAS + ACB power breakdown |
| Fig. 6 | `adv-hvac-06-district-cooling-ets.webp` | Section 6 | District cooling plant, buried high-$\Delta T$ mains, BTU meter, and indirect plate HX Energy Transfer Station (ETS) |
| Fig. 7 | `adv-hvac-07-tes-stratified-and-dispatch.webp` | Section 7 | Stratified chilled-water TES tank (thermocline & diffusers) and 24-hour load-leveling dispatch profile |
