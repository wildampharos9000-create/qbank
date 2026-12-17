---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Air-conditioning and Ventilation Systems
topic: "Air conditioning systems & loads"
subtopic:
  - "AC systems & equipment"
  - "AC fundamentals & definitions"
  - "AC processes & control"
concepts:
  - thermal distribution classification (unitary/DX, all-air, all-water, air-water) and air vs. water heat-conveying capacity
  - unitary and direct-expansion (DX) equipment (window, split, multi-split, packaged RTU, VRF/VRV)
  - energy efficiency ratings (COP, EER, SEER, CSPF, kW/TR) and PSME Code installation clearances
  - air-handling units (AHU), cooling coil face velocity, multi-row bypass factor, air-side economizers, and return-air face-and-bypass control
  - constant-air-volume (CAV) all-air systems (single-zone, terminal reheat, dual-duct and multizone)
  - variable-air-volume (VAV) systems, VFD fan affinity cube law, static-pressure reset, minimum ventilation damper stop, and terminal acoustics
  - all-water and air-water systems (2-pipe vs. 4-pipe fan-coil units, DOAS pairing, high-pressure induction units)
  - central chilled-water hydronics (primary-secondary decoupled loops, variable primary flow, 2-way vs. 3-way valves, chiller staging, AHRI 550/590 IPLV/NPLV)
sources:
  - "W. F. Stoecker and J. W. Jones, Refrigeration and Air Conditioning, 2nd ed. (McGraw-Hill, 1982), Ch. 5 Air-Conditioning Systems (pp. 88-102) and Ch. 7 Pumps and Piping (pp. 130-134)"
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (Tata McGraw-Hill, 2009), Ch. 19 Load Calculations and Applied Psychrometrics (pp. 640-651), Ch. 22 Fans (pp. 753-760), and Ch. 23 Refrigeration and Air Conditioning Control (pp. 783-795)"
  - "R. S. Capote and J. A. Mandawe, Industrial Plant Engineering Reviewer, Ch. 6 Air Conditioning"
  - "ASHRAE Handbook - HVAC Systems and Equipment, AHRI Standard 550/590 (Water-Chilling Packages), and Philippine Mechanical Engineering (PSME) Code"
status: unread
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - hvac-systems
  - unitary-dx
  - cav-vav
  - chilled-water-hydronics
semester: 4th Year - 1st Semester
needs:
  - "[[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]]"
  - "[[Vapor Compression Refrigeration]]"
---

# HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics

> [!abstract] Overview
> - **Section 1** classifies HVAC thermal distribution into unitary/DX, all-air, all-water, and air-water systems, and derives why chilled water needs far less conduit cross-section than supply air for the same cooling load.
> - **Section 2** covers unitary and direct-expansion (DX) equipment (window units, ductless split/multi-split, packaged rooftop units, and VRF/VRV), efficiency conversions ($\text{COP}$, $\text{EER}$, $\text{SEER}$, $\text{kW/TR}$), and PSME Code installation rules.
> - **Section 3** examines air-handling units (AHU), coil face area, multi-row bypass factors, air-side economizers, and part-load face-and-bypass control (including Arora Example 23.2).
> - **Section 4** analyzes constant-air-volume (CAV) all-air systems: single-zone, terminal reheat, and dual-duct/multizone mixing boxes, and quantifies simultaneous cooling and heating penalties.
> - **Section 5** develops variable-air-volume (VAV) systems, fan affinity laws, VFD cube-law power savings against damper throttling (Arora Example 22.1), minimum ventilation stops, and VAV box noise.
> - **Section 6** covers all-water fan-coil units (2-pipe vs. 4-pipe) and air-water induction systems (Arora Example 23.3).
> - **Section 7** presents central chilled-water plants, chilled-water and condenser-water flow rules, 2-way vs. 3-way valves, primary-secondary decoupled loops, chiller staging, and AHRI 550/590 IPLV/NPLV ratings.
> - **Section 8**, the **Board-Exam Solving Guide**, and **Appendices A to C** consolidate self-checks, rapid solution templates, formulas, board traps, and source mappings.

**Sources.** W. F. Stoecker & J. W. Jones, *Refrigeration and Air Conditioning*, 2nd ed., Ch. 5 (pp. 88-102) and Ch. 7 (pp. 130-134); C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed., Ch. 19 (pp. 640-651), Ch. 22 (pp. 753-760), and Ch. 23 (pp. 783-795); R. S. Capote & J. A. Mandawe, *Industrial Plant Engineering Reviewer*, Ch. 6; ASHRAE Handbook - HVAC Systems and Equipment; AHRI Standard 550/590; Philippine Mechanical Engineering (PSME) Code.

**How to read this pack.** Sections 1, 2, 4, and 6 pair physical equipment architecture with direct energy-balance calculations. Sections 3, 5, and 7 carry the heavier quantitative analysis on psychrometric part-load control, fan power curves, and central chilled-water hydronics. Read the physical setup and diagram first in every section, then trace the worked example line by line.

**Assumed background.** Cooling load estimation, sensible heat factors ($\text{RSHF}$, $\text{ESHF}$, $\text{GSHF}$), apparatus dew point ($\text{ADP}$), and ASHRAE 62.1 ventilation rates from [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]]; vapor-compression refrigeration cycles, $\text{COP}$, $\text{TR}$, and basic evaporator/condenser water balances from [[Vapor Compression Refrigeration]].

## 1. Thermal distribution classification and heat-conveying media

Every air-conditioning installation solves two distinct engineering problems. First, a refrigeration machine absorbs heat at low temperature and rejects it outdoors, as developed in [[Vapor Compression Refrigeration]]. Second, a **thermal distribution system** transports that cooling effect from the refrigeration equipment into every occupied room, where sensible and latent loads appear continuously *(Stoecker & Jones Ch. 5, pp. 88-89)*. In a small bedroom, the compressor sits directly behind the room wall and refrigerant evaporates inside the room itself. In a 30-story office tower, running refrigerant lines to every desk is impractical, so a central plant chills water or air and distributes that secondary fluid through vertical shafts and ceiling plenums.

> [!info] Thermal distribution system
> A **thermal distribution system** is the network of ducts, pipes, fans, pumps, coils, and terminal units that conveys cooling or heating from the central refrigeration or heating plant to the conditioned spaces and returns the warmed fluid to the plant.
>
> ASHRAE classifies central and decentralized HVAC systems into four primary categories according to the fluid entering the conditioned zone: **unitary/direct-expansion (DX)**, **all-air**, **all-water**, and **air-water**.
>
> *(Stoecker & Jones Ch. 5, pp. 88-89; ASHRAE Handbook - HVAC Systems and Equipment)*

![[hvac-sys-01-distribution-classification.webp|480]]
*Four primary HVAC thermal distribution classes and true relative cross-sectional scale of an air duct versus a chilled-water pipe carrying 100 kW of cooling. Based on Stoecker & Jones Ch. 5 & Ch. 7.*

> [!tip] Quick fact
> At equal temperature difference, **liquid water carries about 3,470 times as much thermal energy per unit volume as dry air** ($\rho_w c_{p,w} \approx 4{,}187\ \text{kJ/(m}^3\cdot\text{K)}$ vs. $\rho_a c_{p,a} \approx 1.206\ \text{kJ/(m}^3\cdot\text{K)}$). Even when air operates at twice the temperature rise of chilled water ($11\ ^\circ\text{C}$ vs. $5.5\ ^\circ\text{C}$) and three times the conduit velocity ($6\ \text{m/s}$ vs. $2\ \text{m/s}$), an air duct still requires **roughly 580 times the cross-sectional area** of a chilled-water pipe for the same cooling rate *(Stoecker & Jones Ch. 7, pp. 130-131)*.

The physical reason building designers choose hydronic (water) distribution in high-rise towers follows straight from the steady-flow sensible heat equation. For any single-phase fluid transporting heat rate $\dot{Q}$ across a temperature change $\Delta T$, the required volumetric flow rate $\dot{V}$ and conduit cross-sectional area $A$ are:

$$\dot{V} = \frac{\dot{Q}}{\rho\, c_p\, \Delta T}, \qquad A = \frac{\dot{V}}{v} = \frac{\dot{Q}}{\rho\, c_p\, \Delta T\, v}$$

Because air density ($\rho_a \approx 1.20\ \text{kg/m}^3$) is nearly three orders of magnitude smaller than water density ($\rho_w \approx 1{,}000\ \text{kg/m}^3$) and air specific heat ($c_{p,a} \approx 1.005\ \text{kJ/(kg}\cdot\text{K)}$) is roughly one-quarter of water specific heat ($c_{p,w} \approx 4.187\ \text{kJ/(kg}\cdot\text{K)}$), moving a large cooling load with air demands massive sheet-metal ducts that consume valuable floor-to-floor ceiling height and fan shaft power. Water pipes slip easily into compact risers, which is why tall buildings pair a central chilled-water plant with either local floor AHUs or room fan-coil units.

| System Class | Fluid Entering Zone | Typical Applications | Main Advantage | Main Limitation |
|---|---|---|---|---|
| **Unitary / DX** | Refrigerant to local coil (air blown directly into room) | Homes, small shops, classrooms, low-rise offices | Lowest first cost; no central plant room; fast installation | Limited filtration/OA control (window/split); shorter compressor life |
| **All-Air (CAV / VAV)** | Conditioned air only (via supply/return ducts) | Large offices, malls, auditoriums, hospitals, cleanrooms | Central maintenance; high-grade filtration; air-side economizer | Large duct shafts and ceiling plenums; higher fan transport energy |
| **All-Water (FCU)** | Chilled or hot water only (via small pipes) | Hotels, apartments, high-rise perimeter offices, retrofits | Minimal shaft space; individual room control; low transport power | Condensate pans above occupied ceilings; separate ventilation needed |
| **Air-Water (Induction / FCU+DOAS)** | Both conditioned primary OA duct and chilled-water pipes | High-rise perimeter zones, hotels, hospitals | Combines compact water piping with positive central OA dehumidification | Higher piping and primary-duct coordination cost; two networks to balance |

*(Stoecker & Jones Ch. 5, pp. 88-102; ASHRAE Handbook - HVAC Systems and Equipment)*

> [!example] Worked Example 1. Air duct versus chilled-water pipe sizing for a 100 kW load
> A building floor requires $\dot{Q} = 100\ \text{kW}$ of sensible cooling. Compare the required volumetric flow rate, conduit cross-sectional area, and equivalent round diameter for **(a)** an all-air supply duct operating with $\Delta T_a = 11.0\ \text{K}$ and duct velocity $v_a = 6.0\ \text{m/s}$, and **(b)** a chilled-water supply pipe operating with $\Delta T_w = 5.5\ \text{K}$ and pipe velocity $v_w = 2.0\ \text{m/s}$. *(Basis: Stoecker & Jones Ch. 7, pp. 130-131; standard air $\rho_a = 1.20\ \text{kg/m}^3$, $c_{p,a} = 1.005\ \text{kJ/(kg}\cdot\text{K)}$; water $\rho_w = 1{,}000\ \text{kg/m}^3$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$.)*
>
> **1. Volumetric heat-capacity ratio at equal $\Delta T$**
> $$\frac{\rho_w c_{p,w}}{\rho_a c_{p,a}} = \frac{(1{,}000\ \text{kg/m}^3)(4.187\ \text{kJ/(kg}\cdot\text{K)})}{(1.20\ \text{kg/m}^3)(1.005\ \text{kJ/(kg}\cdot\text{K)})} = 3{,}471.8$$
>
> **2. All-air supply duct flow rate, area, and diameter**
> $$\dot{m}_a = \frac{\dot{Q}}{c_{p,a}\,\Delta T_a} = \frac{100\ \text{kJ/s}}{(1.005\ \text{kJ/(kg}\cdot\text{K)})(11.0\ \text{K})} = 9.046\ \text{kg/s}$$
> $$\dot{V}_a = \frac{\dot{m}_a}{\rho_a} = \frac{9.046\ \text{kg/s}}{1.20\ \text{kg/m}^3} = 7.538\ \text{m}^3\text{/s}$$
> $$A_{\text{duct}} = \frac{\dot{V}_a}{v_a} = \frac{7.538\ \text{m}^3\text{/s}}{6.0\ \text{m/s}} = 1.2563\ \text{m}^2$$
> $$D_{\text{duct}} = \sqrt{\frac{4 A_{\text{duct}}}{\pi}} = \sqrt{\frac{4(1.2563\ \text{m}^2)}{\pi}} = 1.265\ \text{m} = 1{,}265\ \text{mm}$$
>
> **3. Chilled-water pipe flow rate, area, and diameter**
> $$\dot{m}_w = \frac{\dot{Q}}{c_{p,w}\,\Delta T_w} = \frac{100\ \text{kJ/s}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(5.5\ \text{K})} = 4.342\ \text{kg/s}$$
> $$\dot{V}_w = \frac{4.342\ \text{kg/s}}{1{,}000\ \text{kg/m}^3} = 0.004342\ \text{m}^3\text{/s} = 4.342\ \text{L/s}$$
> $$A_{\text{pipe}} = \frac{\dot{V}_w}{v_w} = \frac{0.004342\ \text{m}^3\text{/s}}{2.0\ \text{m/s}} = 0.002171\ \text{m}^2 = 21.71\ \text{cm}^2$$
> $$D_{\text{pipe}} = \sqrt{\frac{4(0.002171\ \text{m}^2)}{\pi}} = 0.0526\ \text{m} = 52.6\ \text{mm}$$
>
> **4. Cross-sectional area ratio**
> $$\frac{A_{\text{duct}}}{A_{\text{pipe}}} = \frac{1.2563\ \text{m}^2}{0.002171\ \text{m}^2} = 578.6$$
>
> > [!success] Answer
> > **(a) Air duct:** $\dot{V}_a = \mathbf{7.54\ \text{m}^3\text{/s}}$, $A_{\text{duct}} = \mathbf{1.26\ \text{m}^2}$, $D_{\text{duct}} = \mathbf{1{,}265\ \text{mm}}$.
> > **(b) Chilled-water pipe:** $\dot{V}_w = \mathbf{4.34\ \text{L/s}}$, $A_{\text{pipe}} = \mathbf{21.7\ \text{cm}^2}$, $D_{\text{pipe}} = \mathbf{52.6\ \text{mm}}$ (nominal 50 mm / 2 in. pipe). The air duct requires **579 times** the cross-sectional area of the chilled-water pipe.

---

## 2. Unitary and direct-expansion (DX) systems

A **unitary** or **direct-expansion (DX)** air conditioner places the refrigerant evaporator coil directly in the room airstream and removes the chilled-water loop altogether *(Stoecker & Jones Ch. 5, pp. 100-101)*. Factory engineers assemble, charge, and test the compressor, condenser, expansion device, and evaporator as matched packages. In Philippine residences, retail shops, classrooms, and small-to-medium offices, four DX configurations dominate:

1. **Window (through-the-wall) air conditioner.** A single self-contained metal cabinet mounts through an exterior wall opening. The indoor half holds the evaporator coil, centrifugal blower, and washable filter; the outdoor half holds the hermetic compressor, air-cooled condenser coil, and propeller fan. The cabinet must be installed with a **slight downward slant toward the outside** (about $1^\circ$ to $2^\circ$) so condensate drains outward rather than leaking onto the indoor floor.
2. **Ductless split and multi-split system.** Separating the noisy compressor and condenser into an outdoor condensing unit on a concrete pad or wall bracket leaves only a quiet evaporator coil, cross-flow blower, and electronic expansion valve (EEV) inside the room, linked by insulated copper liquid and suction lines. A **multi-split (multizone ductless split) system** connects one outdoor condensing unit to two to five independent indoor evaporators, each with its own thermostat.
3. **Packaged rooftop unit (RTU).** Commercial single-story buildings (supermarkets, warehouses, restaurants) mount a weatherproof steel cabinet directly on the roof slab. Supply and return air ducts drop straight through a roof curb into the ceiling plenum, while an integrated economizer hood pulls in outdoor air when ambient conditions are favorable.
4. **Variable Refrigerant Flow (VRF / VRV) system.** Large multi-zone buildings bridge the gap between split DX and central chillers by connecting an **inverter-driven variable-speed compressor** bank outdoors to dozens of indoor units via shared copper refrigerant headers and branch selectors. Each indoor unit modulates its EEV to match its exact zone load. Three-pipe **heat-recovery VRF** systems can cool a sunlit perimeter room while simultaneously transferring that rejected heat to a chilly interior or north-facing room.

![[hvac-sys-02-unitary-dx-vrf.webp|480]]
*Four unitary and direct-expansion (DX) system architectures: window unit, ductless split/multi-split, packaged rooftop unit (RTU), and heat-recovery VRF. Based on Stoecker & Jones Ch. 5 & ASHRAE Handbook.*

> [!tip] Quick fact
> **PSME Code and standard window-AC rules tested on the Philippine ME board:**
> - **Placement:** Slant a window air-conditioning unit slightly **toward the outside** so condensate drains away from the room.
> - **Owner maintenance:** Clean or replace air filters **semi-annually** (or more often in dusty spaces), and clean coils/fans annually.
> - **Exhaust duct clearance (PSME Code):** Window air conditioners discharging into corridors, hallways, arcades, or sidewalks must have exhaust ducts installed at **not less than 2.10 m** above the floor or sidewalk.
> - **Condensate drain sizing (PSME Code):** Condensate drain piping from air-conditioning equipment must be at least **19 mm (3/4 in.) nominal pipe size**, made of copper, galvanized steel, or other corrosion-resistant material.
> *(PSME Code; Capote & Mandawe Ch. 6)*

### 2.1 Efficiency ratings: COP, EER, SEER, CSPF, and kW/TR

Board problems and equipment catalogues quote unitary cooling efficiency in four different unit systems. All four express the same physical ratio: **useful cooling output divided by electrical power input**.

> [!info] Energy Efficiency Ratio (EER) and Seasonal EER (SEER)
> **Energy Efficiency Ratio (EER)** is the steady-state ratio of net cooling capacity in $\text{Btu/h}$ to total electrical power input in watts ($\text{W}$) at a single rated test condition (typically $35\ ^\circ\text{C}$ / $95\ ^\circ\text{F}$ outdoor DB, $26.7\ ^\circ\text{C}$ / $80\ ^\circ\text{F}$ indoor DB, $19.4\ ^\circ\text{C}$ / $67\ ^\circ\text{F}$ indoor WB).
>
> **Seasonal Energy Efficiency Ratio (SEER)** is the total cooling output ($\text{Btu}$) delivered over a typical cooling season divided by the total electrical energy consumed ($\text{Wh}$) over that same season so that part-load and cycling behavior are included. In the Philippines, the Department of Energy (DOE) Philippine Energy Labeling Program (PELP) uses the metric **Cooling Seasonal Performance Factor (CSPF)** in $\text{Wh}_{\text{cooling}}/\text{Wh}_{\text{electric}}$ (dimensionless seasonal COP).
>
> Formulas: $\text{EER} = \dfrac{\dot{Q}\ [\text{Btu/h}]}{\dot{W}_{\text{elec}}\ [\text{W}]} = 3.412\,\text{COP}$, $\quad \dfrac{\text{kW}}{\text{TR}} = \dfrac{3.516}{\text{COP}} = \dfrac{12}{\text{EER}}$
>
> Units: $\text{EER}$ and $\text{SEER}$ in $\text{Btu/(W}\cdot\text{h)}$; $\text{COP}$ and $\text{CSPF}$ dimensionless; specific power in $\text{kW/TR}$.
>
> *(ASHRAE Handbook; Capote & Mandawe Ch. 6)*

Because $1\ \text{W} = 3.41214\ \text{Btu/h}$ and $1\ \text{TR} = 12{,}000\ \text{Btu/h} \approx 3.516\ \text{kW}$ (Philippine board convention)[^tr-conv], converting between $\text{COP}$, $\text{EER}$, and $\text{kW/TR}$ takes one multiplication or division. [^eer-conv]

$$\text{EER} = 3.412\,\text{COP} \quad (\text{board short form: } 3.41\,\text{COP})$$

$$\frac{\text{kW}}{\text{TR}} = \frac{3.516}{\text{COP}} = \frac{12}{\text{EER}}$$

> [!tip] Quick fact
> **Refrigerant evolution in unitary DX:** Older Philippine board questions cite **R-22** (HCFC-22) as the historical refrigerant in window units. Under the Montreal Protocol and Philippine DENR phase-out schedule, modern split and VRF units use **R-410A** or lower-GWP **R-32**. Know both: R-22 for legacy board theory stems, and R-32 / R-410A for modern equipment design.

> [!example] Worked Example 2. Unitary EER, window-unit sizing, and seasonal energy cost
> **(a)** A commercial split air conditioner delivers $4.0\ \text{kW}$ of cooling while drawing $1.05\ \text{kW}$ of electrical power. Determine its $\text{COP}$, $\text{EER}$, and specific power in $\text{kW/TR}$.
> **(b)** A window air conditioner draws $1.0\ \text{hp}$ of electrical input and carries an $\text{EER}$ of $11.1\ \text{Btu/(W}\cdot\text{h)}$. Find its cooling capacity in tons of refrigeration ($\text{TR}$).
> **(c)** A classroom holds 40 students (each dissipating $360\ \text{kJ/h}$), ten $100\ \text{W}$ lamps, and an envelope heat gain of $2.5\ \text{kW}$. How many $3.5\ \text{kW}$ window air-conditioning units are required?
> **(d)** A split unit rated at $\text{SEER} = 13\ \text{Btu/(W}\cdot\text{h)}$ handles an average cooling load of $8{,}000\ \text{Btu/h}$ for $8\ \text{h/day}$ over $140\ \text{days/year}$. At an electricity tariff of PHP 11.50/kWh, compute the annual energy consumption and annual operating cost.
> *(Basis: Board-format synthesis using $1\ \text{W} = 3.412\ \text{Btu/h}$, $1\ \text{TR} = 12{,}000\ \text{Btu/h} = 3.516\ \text{kW}$, $1\ \text{hp} = 745.7\ \text{W}$.)*
>
> **1. Part (a): $\text{COP}$, $\text{EER}$, and $\text{kW/TR}$**
> $$\text{COP} = \frac{\dot{Q}}{\dot{W}_{\text{elec}}} = \frac{4.0\ \text{kW}}{1.05\ \text{kW}} = 3.810$$
> $$\text{EER} = 3.412\,\text{COP} = 3.412(3.810) = 13.00\ \text{Btu/(W}\cdot\text{h)}$$
> $$\frac{\text{kW}}{\text{TR}} = \frac{3.516}{\text{COP}} = \frac{3.516}{3.810} = 0.923\ \text{kW/TR}$$
>
> **2. Part (b): Window-unit capacity in $\text{TR}$**
> $$\dot{W}_{\text{elec}} = (1.0\ \text{hp})(745.7\ \text{W/hp}) = 745.7\ \text{W}$$
> $$\dot{Q} = \text{EER} \times \dot{W}_{\text{elec}} = (11.1\ \text{Btu/(W}\cdot\text{h)})(745.7\ \text{W}) = 8{,}277\ \text{Btu/h}$$
> $$\text{TR} = \frac{8{,}277\ \text{Btu/h}}{12{,}000\ \text{Btu/(h}\cdot\text{TR)}} = 0.690\ \text{TR}$$
>
> **3. Part (c): Classroom total load and unit count**
> $$\dot{Q}_{\text{occ}} = 40 \times \frac{360\ \text{kJ/h}}{3{,}600\ \text{s/h}} = 4.00\ \text{kW}$$
> $$\dot{Q}_{\text{light}} = 10 \times 0.100\ \text{kW} = 1.00\ \text{kW}$$
> $$\dot{Q}_{\text{total}} = \dot{Q}_{\text{occ}} + \dot{Q}_{\text{light}} + \dot{Q}_{\text{env}} = 4.00 + 1.00 + 2.50 = 7.50\ \text{kW}$$
> $$N_{\text{units}} = \left\lceil \frac{7.50\ \text{kW}}{3.5\ \text{kW/unit}} \right\rceil = \lceil 2.14 \rceil = 3\ \text{units}$$
>
> **4. Part (d): Annual electrical energy and cost**
> $$\dot{W}_{\text{avg}} = \frac{\dot{Q}}{\text{SEER}} = \frac{8{,}000\ \text{Btu/h}}{13\ \text{Btu/(W}\cdot\text{h)}} = 615.4\ \text{W}$$
> $$t_{\text{annual}} = (8\ \text{h/day})(140\ \text{days/yr}) = 1{,}120\ \text{h/yr}$$
> $$E_{\text{annual}} = (615.4\ \text{W})(1{,}120\ \text{h/yr}) = 689{,}231\ \text{Wh/yr} = 689.2\ \text{kWh/yr}$$
> $$\text{Cost} = (689.2\ \text{kWh/yr})(11.50\ \text{PHP/kWh}) = 7{,}926\ \text{PHP/yr}$$
>
> > [!success] Answer
> > **(a)** $\text{COP} = \mathbf{3.81}$, $\text{EER} = \mathbf{13.0\ \text{Btu/(W}\cdot\text{h)}}$, specific power $= \mathbf{0.923\ \text{kW/TR}}$.
> > **(b)** Capacity $= \mathbf{0.690\ \text{TR}}$.
> > **(c)** Total load $= 7.50\ \text{kW}$, requiring **3 window units** (always round up to whole units).
> > **(d)** Annual energy $= \mathbf{689.2\ \text{kWh/yr}}$; annual cost $= \mathbf{\text{PHP } 7{,}926\text{/yr}}$.

---

## 3. Air-handling units, cooling coils, and economizer sections

Walk into a commercial mechanical room and the largest sheet-metal box on the floor is the **air-handling unit (AHU)**. Inside its insulated steel casing, air travels sequentially through four functional sections: a **mixing box** (where outdoor ventilation air blends with recirculated return air), a **filter bank** (removing dust before it fouls the coil fins), a **cooling and dehumidifying coil** (chilled-water or DX finned copper tubes sitting above a sloped, trapped condensate drain pan), and a **supply fan** that pushes conditioned air into the supply duct trunk.

When the supply fan sits **downstream** of the cooling coil, the AHU is a **draw-through** unit: the fan pulls air evenly across the coil face, and fan motor heat enters the supply air *after* the coil and adds directly to the room sensible load. When the fan sits **upstream** of the coil, the AHU is a **blow-through** unit: fan heat is absorbed by the cooling coil itself, and blow-through layouts are required in multizone and dual-duct units where air splits into parallel hot and cold decks after the fan *(see [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]], Section 5.3)*.

![[hvac-sys-03-ahu-economizer-bypass.webp|480]]
*Cutaway of a draw-through AHU with three-damper air-side economizer and return-air-only face-and-bypass dampers, paired with the part-load bypass psychrometric comparison. Based on Arora 3e Figs. 23.16-23.19.*

### 3.1 Coil face velocity and multi-row bypass factor

A cooling coil cannot be shrunk arbitrarily to save space. If air rushes across the finned tubes too fast, aerodynamic drag strips condensed water droplets off the fins and blows them downstream into the fan and supply ducts (**condensate carryover**). Therefore, cooling coils are sized by limiting the **face velocity** $v_f$ to $2.0\text{ to }2.5\ \text{m/s}$ ($400\text{ to }500\ \text{fpm}$):

$$A_f = \frac{\dot{V}}{v_f}$$

where $A_f$ is the gross coil face area ($\text{m}^2$ or $\text{ft}^2$) and $\dot{V}$ is the volumetric airflow rate ($\text{m}^3\text{/s}$ or $\text{cfm}$).

Air passing through a finned coil does not all touch the cold tube-and-fin surface. As defined in [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]], the fraction that passes through thermally untouched is the **bypass factor ($\text{BF}$)** (and $1 - \text{BF}$ is the **contact factor**). Adding more tube rows in the direction of airflow (**rows in series**) gives the bypassed fraction repeated chances to contact cold metal, so the overall bypass factor decays exponentially with the number of identical rows $n$ *(Arora 3e Section 19.8, Table 19.7, pp. 641-643)*:

$$\text{BF}_n = (\text{BF}_1)^n \quad (\text{for } n \text{ identical rows in series})$$

Conversely, placing identical coils side by side (**in parallel** across a wider duct) splits the airflow without increasing depth, so the bypass factor stays equal to a single coil's $\text{BF}$.

> [!tip] Quick fact
> **Coil sizing and bypass factor rules:**
> - **Face velocity limit:** Keep cooling coil face velocity near **$2.0\text{ to }2.5\ \text{m/s}$ ($400\text{ to }500\ \text{fpm}$)** to prevent moisture carryover off the wet fins.
> - **Series vs. parallel rows:** For $n$ identical coil rows in **series** along the airflow, $\text{BF}_n = (\text{BF}_1)^n$. For coils in **parallel** side by side, $\text{BF}$ does not change.
> - **High vs. low SHF:** Low-SHF (humid) spaces need a low ADP and therefore a **low bypass factor** (6 to 8 rows deep, closer fin spacing). High-SHF (dry) spaces tolerate a higher bypass factor (3 to 4 rows) *(Arora 3e p. 643)*.

### 3.2 Air-side economizer and face-and-bypass part-load control

> [!info] Air-side economizer section
> An **air-side economizer** is the intake mixing assembly of an AHU consisting of three mechanically or electronically coordinated dampers: the **outdoor air (OA) damper**, the **return air (RA) damper**, and the **relief (exhaust) air damper**.
>
> When outdoor air is cooler (dry-bulb economizer) or has lower total enthalpy (differential enthalpy economizer) than return air, the OA and relief dampers open up to 100% while the RA damper closes. The AHU then delivers free cooling without running the chiller. In hot, humid Philippine lowland climates, enthalpy economizers save energy mainly during cool night or early-morning hours and in highland locations (such as Baguio or Tagaytay), whereas dry-bulb economizers alone can pull in excessive outdoor latent moisture.
>
> *(Stoecker & Jones Ch. 5, pp. 90-91; ASHRAE Handbook)*

At part load, when the room sensible heat ($\text{RSH}$) drops while the room latent heat ($\text{RLH}$) stays nearly constant (for example, when clouds block afternoon sun over a crowded hall), throttling the chilled-water valve raises the coil surface temperature ($\text{ADP}$) and weakens dehumidification. A classic alternative is **face-and-bypass damper control**: linked dampers divert part of the airflow around the cooling coil so the remaining air still sees the full cold coil surface and dehumidifies effectively *(Arora 3e Section 23.6.2, pp. 783-787)*.

One physical rule governs damper placement: **bypass recirculated return air only, never outdoor air or mixed air**. If humid outdoor air bypasses the cooling coil, its moisture enters the room directly and drives indoor relative humidity upward, as shown by state $i''$ versus state $i'$ in Figure 3B *(Arora 3e Fig. 23.18, p. 785)*. Because reduced airflow over a DX coil also lowers suction pressure and risks coil frosting at high bypass ratios, DX systems pair face-and-bypass dampers with a liquid-line solenoid **pump-down cycle**.

> [!example] Worked Example 3. Coil face area, multi-row bypass factor, and part-load face-and-bypass control
> **(a)** An AHU cooling coil handles $2{,}500\ \text{cfm}$ at a design face velocity of $400\ \text{fpm}$. Find the required coil face area. If a single row of finned tubing has a bypass factor of $1/3$, compute the theoretical bypass factor for 4 identical rows in series.
> **(b)** *(Arora 3e, Example 23.2, pp. 786-787)* An air-conditioning plant maintains a room at $24\ ^\circ\text{C}\ \text{DB}$ and $50\%\ \text{RH}$ ($h_i = 48.1\ \text{kJ/kg}$) against outdoor conditions of $40\ ^\circ\text{C}\ \text{DB}$ and $25\ ^\circ\text{C}\ \text{WB}$ ($h_o = 76.2\ \text{kJ/kg}$). Design room sensible heat is $40\ \text{kW}$, room latent heat is $10\ \text{kW}$, ventilation air is $25\%$ of supply air, and coil $\text{BF} = 0$.
> 1. At full load, find the supply air rate ($\text{cmm}$), ventilation rate, and cooling coil duty ($\text{GTH}$).
> 2. At part load, outdoor DB drops to $34\ ^\circ\text{C}$ (same $25\ ^\circ\text{C}\ \text{WB}$), room sensible heat drops to $50\%$ ($20\ \text{kW}$), and latent heat stays $10\ \text{kW}$. Using return-air face-and-bypass dampers with constant coil ADP ($t_S = 11\ ^\circ\text{C}$), find the bypassed return airflow, the dry-bulb temperature of air entering the coil, and the new $\text{RSHF}'$.
> *(Basis: Arora 3e standard air factors: $\text{RSH} = 0.0204\,(\text{cmm})\,\Delta t$ and $\text{OATH} = 0.02\,(\text{cmm})_o\,(h_o - h_i)$ in kW.)*
>
> **1. Part (a): Face area and 4-row series bypass factor**
> $$A_f = \frac{\dot{V}}{v_f} = \frac{2{,}500\ \text{ft}^3\text{/min}}{400\ \text{ft/min}} = 6.25\ \text{ft}^2$$
> $$\text{BF}_4 = (\text{BF}_1)^4 = \left(\frac{1}{3}\right)^4 = \frac{1}{81} = 0.0123 \approx 0.012$$
>
> **2. Part (b.1): Full-load supply airflow and coil duty**
> $$\text{RSHF} = \frac{40\ \text{kW}}{40\ \text{kW} + 10\ \text{kW}} = 0.80$$
> From the psychrometric chart, the $0.80\ \text{RSHF}$ line through $(24\ ^\circ\text{C},\ 50\%\ \text{RH})$ intersects saturation at $t_S = 11\ ^\circ\text{C}$ (supply state $S$, since $\text{BF} = 0$).
> $$(\text{cmm})_d = \frac{\text{RSH}}{0.0204\,(t_i - t_S)} = \frac{40\ \text{kW}}{(0.0204\ \text{kW/(cmm}\cdot\text{K)})(24 - 11\ \text{K})} = 150.8\ \text{cmm}$$
> $$(\text{cmm})_o = 0.25(150.8\ \text{cmm}) = 37.7\ \text{cmm}, \qquad (\text{cmm})_i = 150.8 - 37.7 = 113.1\ \text{cmm}$$
> $$\text{OATH} = 0.02\,(\text{cmm})_o\,(h_o - h_i) = (0.02)(37.7)(76.2 - 48.1) = 21.19\ \text{kW}$$
> $$\text{GTH} = \text{RSH} + \text{RLH} + \text{OATH} = 40 + 10 + 21.19 = 71.19\ \text{kW}$$
>
> **3. Part (b.2): Part-load bypassed return airflow and coil entering temperature**
> At $50\%$ sensible load with constant total supply airflow ($150.8\ \text{cmm}$), the required supply temperature is halfway between $t_S$ and $t_i$:
> $$t_s = \frac{t_i + t_S}{2} = \frac{24 + 11}{2} = 17.5\ ^\circ\text{C}$$
> $$(\text{cmm})_{\text{bypassed}} = \frac{t_s - t_S}{t_i - t_S}\,(\text{cmm})_d = \frac{17.5 - 11}{24 - 11}(150.8\ \text{cmm}) = 75.4\ \text{cmm}$$
> Total air passing through the cooling coil is $150.8 - 75.4 = 75.4\ \text{cmm}$, consisting of all $37.7\ \text{cmm}$ of outdoor air plus $75.4 - 37.7 = 37.7\ \text{cmm}$ of return air.[^arora-ex23-2]
> $$t_1' = \frac{(37.7\ \text{cmm})(24\ ^\circ\text{C}) + (37.7\ \text{cmm})(34\ ^\circ\text{C})}{75.4\ \text{cmm}} = 29.0\ ^\circ\text{C}$$
> $$\text{RSHF}' = \frac{20\ \text{kW}}{20\ \text{kW} + 10\ \text{kW}} = 0.667$$
>
> > [!success] Answer
> > **(a)** $A_f = \mathbf{6.25\ \text{ft}^2}$; 4-row series bypass factor $\text{BF}_4 = \mathbf{0.0123}$.
> > **(b)** Full-load supply $= \mathbf{150.8\ \text{cmm}}$, ventilation $= \mathbf{37.7\ \text{cmm}}$, coil duty $\text{GTH} = \mathbf{71.2\ \text{kW}}$. At $50\%$ sensible part load, bypassed return air $= \mathbf{75.4\ \text{cmm}}$, coil entering temperature $t_1' = \mathbf{29.0\ ^\circ\text{C}}$, and new $\text{RSHF}' = \mathbf{0.667}$ (raising room RH toward $\approx 60\%$ at constant ADP).

---

## 4. Constant-air-volume (CAV) all-air systems: single-zone, terminal reheat, and dual-duct

In a **constant-air-volume (CAV)** system, the supply fan runs at fixed speed and delivers a constant volumetric flow rate $\dot{V}$ to every zone at all hours *(Stoecker & Jones Ch. 5, pp. 89-96)*. Because $\dot{m}_a$ is fixed, the only way to match a changing zone sensible load $\dot{Q}_s = \dot{m}_a c_{p,a}(t_i - t_s)$ is to **vary the supply air temperature $t_s$**. How the system adjusts $t_s$ across one or many zones defines the three classic CAV configurations.

![[hvac-sys-04-cav-reheat-dualduct.webp|480]]
*Three constant-air-volume (CAV) all-air configurations: single-zone CAV, terminal-reheat CAV showing the reheat energy penalty, and dual-duct CAV with mechanically linked hot/cold deck mixing dampers. Based on Stoecker & Jones Ch. 5.*

### 4.1 Single-zone CAV

One central AHU serves one open thermal zone (an auditorium, gymnasium, lecture hall, or open-plan retail floor). A single room thermostat modulates the chilled-water valve, DX compressor stages, or face-and-bypass dampers to vary $t_s$. The hardware is simple and inexpensive, and constant airflow keeps room air circulation uniform at all loads. Its fatal weakness appears as soon as a building has **multiple zones with non-coincident loads**: when afternoon sun heats the west perimeter while the east perimeter sits in shade, one thermostat cannot satisfy both spaces.

### 4.2 Terminal-reheat CAV

To serve multiple zones from one constant-volume AHU, a **terminal-reheat system** cools the entire building airstream at the central coil to a low temperature (typically $12\text{ to }13\ ^\circ\text{C}$) capable of satisfying the single warmest or most humid zone. Downstream, each zone branch carries its own small **reheat coil** (hot water, steam, or electric resistance) controlled by that zone's thermostat *(Stoecker & Jones Ch. 5, pp. 93-94; Arora 3e Section 23.6.4, pp. 788-789)*.

For any zone operating below its peak sensible load $\dot{Q}_{s,\text{peak}}$ at actual load $\dot{Q}_{s,\text{part}}$, the central coil still removes $\dot{Q}_{s,\text{peak}}$ from that zone's air, so the terminal reheat coil must add back the difference:

$$\dot{Q}_{\text{reheat}} = \dot{m}_z c_{p,a}(t_{s,\text{req}} - t_c) = \dot{Q}_{s,\text{peak}} - \dot{Q}_{s,\text{part}}$$

Because the building pays twice (first electricity to overcool the air at the chiller, then fuel or electricity to warm it back up at the terminal), engineers call this simultaneous cooling and heating **bucking**. Modern energy codes (ASHRAE 90.1) prohibit constant-volume terminal reheat for general office comfort, restricting it to spaces where strict relative humidity control and constant air-change rates override energy cost, such as hospital operating rooms, pharmaceutical laboratories, and museums.

### 4.3 Dual-duct and multizone CAV

A **dual-duct CAV system** places a blow-through supply fan upstream of two parallel coils: a **cold deck** (typically $12\text{ to }13\ ^\circ\text{C}$) and a **hot deck** (typically $35\text{ to }45\ ^\circ\text{C}$). Two separate main supply ducts run throughout the building to each zone's **mixing box**. Inside the mixing box, the hot-air damper and cold-air damper are **mechanically linked and driven by a common actuator** so that as one opens, the other closes proportionally: **hot airflow varies inversely with cold airflow**, which holds total zone airflow constant *(Stoecker & Jones Ch. 5, pp. 94-96)*.

For a zone requiring total mass flow $\dot{m}_z$ at target supply temperature $t_s$ from cold deck $t_c$ and hot deck $t_h$, adiabatic mixing gives the hot-deck mass fraction directly:

$$\frac{\dot{m}_h}{\dot{m}_z} = \frac{t_s - t_c}{t_h - t_c}, \qquad \dot{m}_c = \dot{m}_z - \dot{m}_h$$

A **multizone unit** executes the exact same cold-deck/hot-deck mixing logic, except all zone dampers sit right at the central AHU discharge and individual single ducts run out to each zone (practical only up to about 8 to 12 zones). Both dual-duct and multizone CAV systems suffer from the same thermodynamic **mixing loss** (simultaneous heating and cooling at part load) as terminal reheat, plus high sheet-metal and ceiling-space cost for double ductwork.

> [!tip] Quick fact
> In a **dual-duct CAV mixing box**, the hot-air and cold-air dampers are mechanically linked on one actuator so that **hot airflow is inversely proportional to cold airflow**, keeping the total supply volume to the room constant while blending the supply temperature.

> [!example] Worked Example 4. Terminal-reheat energy penalty and dual-duct flow split
> An office floor has two identical zones, Zone A (sunlit interior/west peak sensible load $24.0\ \text{kW}$) and Zone B (shaded east part-load sensible load $10.0\ \text{kW}$), both maintained at $24.0\ ^\circ\text{C}$ with a central cold-coil leaving temperature of $13.0\ ^\circ\text{C}$. Each zone's constant-volume airflow is sized for its $24.0\ \text{kW}$ peak load.
> **(a)** In a **terminal-reheat CAV** system, find each zone's mass airflow rate, the required supply temperature for Zone B, and the reheat power wasted in Zone B.
> **(b)** If the building instead uses a **dual-duct CAV** system with cold deck $t_c = 13.0\ ^\circ\text{C}$ and hot deck $t_h = 38.0\ ^\circ\text{C}$, find the hot-deck and cold-deck mass flow rates entering Zone B's mixing box.
> *(Basis: Stoecker & Jones Ch. 5, pp. 93-96; $c_{p,a} = 1.005\ \text{kJ/(kg}\cdot\text{K)}$.)*
>
> **1. Design zone mass airflow (sized for $24.0\ \text{kW}$ peak at $\Delta T = 24.0 - 13.0 = 11.0\ \text{K}$)**
> $$\dot{m}_z = \frac{\dot{Q}_{s,\text{peak}}}{c_{p,a}\,(t_i - t_c)} = \frac{24.0\ \text{kJ/s}}{(1.005\ \text{kJ/(kg}\cdot\text{K)})(11.0\ \text{K})} = 2.171\ \text{kg/s}$$
>
> **2. Part (a): Zone B required supply temperature and reheat penalty**
> $$t_{s,B} = t_i - \frac{\dot{Q}_{s,B}}{\dot{m}_z c_{p,a}} = 24.0\ ^\circ\text{C} - \frac{10.0\ \text{kJ/s}}{(2.171\ \text{kg/s})(1.005\ \text{kJ/(kg}\cdot\text{K)})} = 19.42\ ^\circ\text{C}$$
> $$\dot{Q}_{\text{reheat},B} = \dot{m}_z c_{p,a}(t_{s,B} - t_c) = (2.171\ \text{kg/s})(1.005\ \text{kJ/(kg}\cdot\text{K)})(19.42 - 13.0\ \text{K}) = 14.00\ \text{kW}$$
> *(Sanity check: $\dot{Q}_{s,\text{peak}} - \dot{Q}_{s,B} = 24.0 - 10.0 = 14.0\ \text{kW}$. The central chiller removes $24\ \text{kW}$ from Zone B's air, and the reheat coil puts $14\ \text{kW}$ right back.)*
>
> **3. Part (b): Dual-duct CAV mixing-box split for Zone B**
> $$\frac{\dot{m}_h}{\dot{m}_z} = \frac{t_{s,B} - t_c}{t_h - t_c} = \frac{19.42 - 13.0}{38.0 - 13.0} = \frac{6.42}{25.0} = 0.257\ (25.7\%)$$
> $$\dot{m}_h = 0.257(2.171\ \text{kg/s}) = 0.557\ \text{kg/s}$$
> $$\dot{m}_c = 2.171 - 0.557 = 1.614\ \text{kg/s}$$
>
> > [!success] Answer
> > **(a)** Zone airflow $\dot{m}_z = \mathbf{2.17\ \text{kg/s}}$, Zone B supply temperature $t_{s,B} = \mathbf{19.4\ ^\circ\text{C}}$, reheat penalty $\dot{Q}_{\text{reheat}} = \mathbf{14.0\ \text{kW}}$.
> > **(b)** Dual-duct Zone B flows: $\dot{m}_h = \mathbf{0.557\ \text{kg/s}}$ ($25.7\%$ hot deck) and $\dot{m}_c = \mathbf{1.614\ \text{kg/s}}$ ($74.3\%$ cold deck).

---

## 5. Variable-air-volume (VAV) all-air systems and fan part-load power

A **variable-air-volume (VAV)** system flips the CAV control equation on its head. Instead of holding airflow constant and reheating overcooled air, a VAV central AHU delivers supply air at a **constant cold temperature** (typically $12.8\text{ to }13.5\ ^\circ\text{C}$), and a motorized **VAV terminal box** in each zone throttles the volumetric airflow $\dot{V}_z$ downward in direct proportion to that zone's sensible cooling load *(Stoecker & Jones Ch. 5, pp. 96-98; Arora 3e Section 23.6.5, p. 789)*:

$$\dot{V}_z = \frac{\dot{Q}_{s,z}}{\rho_a c_{p,a}(t_i - t_s)}$$

When zone boxes close down at part load, static pressure builds inside the main supply duct. A **duct static-pressure sensor**, mounted roughly **two-thirds of the way down the longest duct run**, detects that pressure rise and signals a **variable-frequency drive (VFD)** on the central supply fan motor to slow down. Slowing the fan cuts electrical power sharply because of the **fan affinity laws** *(Arora 3e Section 22.5, pp. 753-759)*:

$$\frac{\dot{V}_2}{\dot{V}_1} = \frac{N_2}{N_1}, \qquad \frac{\Delta p_2}{\Delta p_1} = \left(\frac{N_2}{N_1}\right)^2, \qquad \frac{\dot{W}_2}{\dot{W}_1} = \left(\frac{N_2}{N_1}\right)^3 = \left(\frac{\dot{V}_2}{\dot{V}_1}\right)^3$$

![[hvac-sys-05-vav-fan-power.webp|480]]
*Single-duct VAV system with VFD static-pressure control (left) and computed fan shaft power curves comparing outlet damper throttling, inlet guide vanes, VFD with 20% fixed static pressure, and the ideal cube law (right). Based on Arora 3e Ch. 22 & ASHRAE Handbook.*

Compare how three fan modulation methods behave when building airflow drops to $60\%$ of design:

1. **Outlet (discharge) damper throttling.** The fan stays at full speed $N_1$ and rides up its pressure curve while the damper burns off excess static pressure $\Delta p_{\text{damper}} = \Delta p_{\text{fan}} - \Delta p_{\text{sys}}$ as turbulence and noise. Power drops only slightly (to roughly $74\%$ of full load), and the damper wastes $\Delta \dot{W} = \dot{V}\,\Delta p_{\text{damper}}$.
2. **Inlet guide vanes (IGV).** Pre-swirling air entering the impeller cuts fan power better than an outlet damper (to roughly $54\%$ at $60\%$ flow), though mechanical linkages wear and efficiency still lags speed control.
3. **Variable-frequency drive (VFD).** Under an ideal parabolic system curve ($\Delta p \propto \dot{V}^2$), the cube law drops fan shaft power to $(0.60)^3 = 21.6\%$ of design, a $78.4\%$ power reduction. In a real VAV duct held at a fixed static-pressure setpoint $\Delta p_{\text{min}}$ (say $20\%$ of design total pressure so terminal boxes stay pressurized), the power fraction becomes:

$$\frac{\dot{W}}{\dot{W}_1} = \left(\frac{\dot{V}}{\dot{V}_1}\right)\left[\frac{\Delta p_{\text{min}}}{\Delta p_1} + \left(1 - \frac{\Delta p_{\text{min}}}{\Delta p_1}\right)\left(\frac{\dot{V}}{\dot{V}_1}\right)^2\right]$$

At $60\%$ flow with a $20\%$ fixed static-pressure floor, VFD power sits at $29.3\%$ instead of $21.6\%$. Modern building automation uses **static-pressure reset** (trim-and-respond control) to lower $\Delta p_{\text{min}}$ until the most open VAV damper sits near $85\%\text{ to }90\%$. Real VFD performance then tracks close to the ideal cube curve.

### 5.1 VAV minimum ventilation stop, perimeter reheat, and box acoustics

Two physical limits prevent a VAV box from shutting completely to zero airflow:
- **Minimum airflow stop ($20\%\text{ to }30\%$ of design flow).** Closing a VAV damper too far starves occupants of ASHRAE 62.1 outdoor ventilation air and reduces diffuser discharge velocity so cold $13\ ^\circ\text{C}$ air loses its Coanda ceiling attachment and **dumps** directly onto occupants below.
- **Perimeter reheat and fan-powered VAV boxes.** Once a perimeter zone hits its minimum damper stop ($20\%\text{ to }30\%$ flow) and still needs less cooling (or needs heating in cool weather), a small **VAV reheat coil** activates at that reduced flow, cutting reheat waste by $70\%\text{ to }80\%$ compared with CAV terminal reheat. **Fan-powered VAV terminals** add a small local blower that draws warm ceiling-plenum air to keep room circulation strong at minimum primary flow.
- **VAV box sound power.** Acoustic noise radiated from a VAV terminal box depends on **supply airflow rate**, **box size and internal configuration** (including downstream flexible ducts and diffusers), and the **static pressure difference across the VAV box** (measured in $\text{in. w.g.}$ or $\text{Pa}$). High upstream static pressure forces the damper nearly shut and generates loud aerodynamic hiss.

> [!tip] Quick fact
> **VAV diversity bonus:** Because interior and perimeter zones peak at different hours of the day, a VAV central AHU fan and cooling coil are sized for the **block (coincident) peak load** rather than the sum of individual zone peaks, typically trimming AHU capacity by **$15\%\text{ to }25\%$** relative to a CAV system *(Stoecker & Jones Ch. 5, p. 97)*.

> [!example] Worked Example 5. Damper throttling waste versus VAV VFD fan power savings
> **(a)** *(Arora 3e, Example 22.1, pp. 757-759)* A duct system has a design total pressure loss of $531\ \text{Pa}$ at $\dot{V}_1 = 3.0\ \text{m}^3\text{/s}$. When an outlet damper throttles flow down to $\dot{V}_2 = 2.0\ \text{m}^3\text{/s}$ at constant fan speed, the fan curve produces $\Delta p_B = 433\ \text{Pa}$. Compute the system resistance constant $R$, the unthrottled system pressure loss at $2.0\ \text{m}^3\text{/s}$, the pressure drop across the damper, and the air power wasted across the damper.
> **(b)** An office floor VAV supply fan draws $\dot{W}_1 = 15.0\ \text{kW}$ at design flow $\dot{V}_1 = 10.0\ \text{m}^3\text{/s}$. During an overcast afternoon, floor sensible load drops to $60\%$ of design at constant supply temperature, reducing flow to $\dot{V}_2 = 6.0\ \text{m}^3\text{/s}$. Calculate the VFD fan power and power saved under **(i)** ideal cube-law speed control and **(ii)** VFD control holding a fixed static-pressure setpoint equal to $20\%$ of design total pressure.
> *(Basis: Arora 3e Ch. 22, pp. 753-759; parabolic duct resistance $\Delta p = R\dot{V}^2$.)*
>
> **1. Part (a): Damper throttling pressure drop and wasted air power**
> $$R = \frac{\Delta p_1}{\dot{V}_1^2} = \frac{531\ \text{Pa}}{(3.0\ \text{m}^3\text{/s})^2} = 59.0\ \text{Pa}\cdot\text{s}^2\text{/m}^6$$
> $$\Delta p_C = R\,\dot{V}_2^2 = (59.0\ \text{Pa}\cdot\text{s}^2\text{/m}^6)(2.0\ \text{m}^3\text{/s})^2 = 236.0\ \text{Pa}$$
> $$\Delta p_{\text{damper}} = \Delta p_B - \Delta p_C = 433.0 - 236.0 = 197.0\ \text{Pa}$$
> $$\Delta \dot{W}_{\text{waste}} = \dot{V}_2\,\Delta p_{\text{damper}} = (2.0\ \text{m}^3\text{/s})(197.0\ \text{N/m}^2) = 394\ \text{W}$$
>
> **2. Part (b.i): Ideal VFD cube-law fan power at $60\%$ flow ($f = \dot{V}_2/\dot{V}_1 = 0.60$)**
> $$\dot{W}_{\text{VFD,ideal}} = \dot{W}_1\,f^3 = (15.0\ \text{kW})(0.60)^3 = (15.0)(0.216) = 3.24\ \text{kW}$$
> $$\text{Power saved} = 15.0 - 3.24 = 11.76\ \text{kW}\ (78.4\%)$$
>
> **3. Part (b.ii): VFD fan power with $20\%$ fixed static-pressure floor**
> $$\dot{W}_{\text{VFD,SP}} = \dot{W}_1\,f\left[0.20 + 0.80\,f^2\right] = (15.0\ \text{kW})(0.60)\left[0.20 + 0.80(0.60)^2\right]$$
> $$\dot{W}_{\text{VFD,SP}} = (9.0\ \text{kW})(0.20 + 0.288) = (9.0)(0.488) = 4.39\ \text{kW}$$
> $$\text{Power saved} = 15.0 - 4.39 = 10.61\ \text{kW}\ (70.7\%)$$
>
> > [!success] Answer
> > **(a)** $R = \mathbf{59.0\ \text{Pa}\cdot\text{s}^2\text{/m}^6}$, $\Delta p_C = \mathbf{236\ \text{Pa}}$, $\Delta p_{\text{damper}} = \mathbf{197\ \text{Pa}}$, wasted air power $= \mathbf{394\ \text{W}}$.
> > **(b)** At $60\%$ VAV flow: ideal VFD power $= \mathbf{3.24\ \text{kW}}$ (saves $\mathbf{11.76\ \text{kW}}$ or $78.4\%$); VFD with $20\%$ fixed static pressure $= \mathbf{4.39\ \text{kW}}$ (saves $\mathbf{10.61\ \text{kW}}$ or $70.7\%$).

---

## 6. All-water and air-water systems: fan-coil units (FCU) and induction units

In multi-story hotels, condominiums, and high-rise perimeter offices, running large supply and return air ducts to every room eats up floor-to-floor height and creates cross-room odor and noise transmission. **All-water** and **air-water** systems move the bulk of the cooling load through compact chilled-water pipes instead *(Stoecker & Jones Ch. 5, pp. 98-100; Arora 3e Section 23.7, pp. 789-795)*.

### 6.1 Fan-coil units (FCU): 2-pipe vs. 4-pipe piping

A **fan-coil unit (FCU)** is a compact terminal box mounted above a hotel foyer ceiling or under a window sill. Inside sit a small multi-speed blower, a washable filter, a finned-tube water coil, a control valve, and a condensate drain pan. Room air recirculates across the coil directly inside each room, so rooms stay hydraulically isolated from each other's odors.

| Feature | 2-Pipe Changeover FCU | 4-Pipe FCU |
|---|---|---|
| **Pipes to each unit** | 1 supply + 1 return (shared by chiller and boiler) | 2 chilled-water (CHWS/CHWR) + 2 hot-water (HWS/HWR) |
| **Coils inside FCU** | Single water coil | Two separate coils (cooling coil + heating coil) |
| **Simultaneous heating & cooling** | **No**; entire building must be in cooling OR heating mode | **Yes**; sunlit room cools while shaded room heats |
| **First cost & space** | Lower piping cost; standard in tropical cooling-only buildings | Higher piping and valve cost; standard in temperate 4-season hotels/hospitals |

*(Stoecker & Jones Ch. 5, pp. 98-100; ASHRAE Handbook)*

Historical **3-pipe FCU systems** (separate chilled-water and hot-water supply pipes sharing one common return pipe) are obsolete because mixing cold and hot return water in a single return header wastes energy at both the chiller and the boiler. In the Philippines, where space heating is rarely needed, cooling-only **2-pipe FCU** layouts are standard. Because an FCU alone only recirculates room air, modern designs pair FCUs with a **Dedicated Outdoor Air System (DOAS)**, a small central AHU that pre-cools and dehumidifies 100% outdoor ventilation air to room dew point before delivering it to each room (converting the system into an **air-water** hybrid).

![[hvac-sys-06-fcu-induction.webp|480]]
*Comparison of 2-pipe changeover and 4-pipe simultaneous hydronic fan-coil units (left) and cutaway of a high-pressure air-water induction unit (right). Based on Stoecker & Jones Ch. 5 & Arora 3e Fig. 23.22.*

### 6.2 Air-water induction systems

An **induction unit** replaces the electric blower inside a room cabinet with aerodynamic entrainment *(Arora 3e Section 23.7, pp. 789-792)*. A central plant conditions **100% outdoor (primary) air** to a low dew point (around $10\text{ to }12\ ^\circ\text{C}$) and drives it at high pressure through compact circular ducts to perimeter induction cabinets. Inside each cabinet, the primary air shoots through high-velocity **nozzles**, creating a low-pressure jet that pulls (**induces**) **secondary room air** across a chilled-water sensible coil before the two streams blend and discharge into the room.

> [!info] Induction ratio (IR)
> The **induction ratio ($\text{IR}$)** is the volumetric (or mass) ratio of induced secondary room air to high-pressure primary air supplied to an induction unit:
>
> $$\text{IR} = \frac{\dot{V}_{\text{secondary}}}{\dot{V}_{\text{primary}}}, \qquad \dot{V}_{\text{supply}} = \dot{V}_{\text{primary}}(1 + \text{IR})$$
>
> Typical values: $\text{IR} = 3\text{ to }5$ (commonly $4$). Because the room coil performs **sensible cooling only** (water temperature stays above room dew point so no condensation forms on the room coil), **all room latent moisture is removed by the dry primary outdoor air** from the central plant.
>
> *(Arora 3e Section 23.7, pp. 789-791)*

Because the room coil stays dry ($W_2 = W_i$), the room moisture balance links the room humidity ratio $W_i$ directly to the primary airflow $\dot{V}_1$ and primary humidity ratio $W_1$:

$$\text{RLH} = 50\,(\text{cmm})_1\,(W_i - W_1) \quad [\text{kW}]$$

*(where $W$ is in $\text{kg}_w/\text{kg}_{\text{d.a.}}$ and $50 \approx \frac{1.20}{60} \times 2{,}500\ \text{kJ/kg}$.)*

> [!example] Worked Example 6. Air-water induction system mass, moisture, and energy balance (Arora Ex. 23.3)
> *(Arora 3e, Example 23.3, pp. 790-792)* A building's central plant cools fresh outdoor air from $43\ ^\circ\text{C}\ \text{DB},\ 24\ ^\circ\text{C}\ \text{WB}$ ($h_o = 68.0\ \text{kJ/kg}$) to primary air state 1 at $12\ ^\circ\text{C}\ \text{DB},\ 11\ ^\circ\text{C}\ \text{WB}$ ($W_1 = 0.0077\ \text{kg/kg}$, $h_1 = 31.5\ \text{kJ/kg}$). A room induction unit ($\text{IR} = 4$ by volume) receives $(\text{cmm})_1 = 8\ \text{cmm}$ of primary air and maintains the room at $24\ ^\circ\text{C}\ \text{DB}$ by sensible-only cooling in the room coil. Room sensible heat is $\text{RSH} = 5\ \text{kW}$ and room latent heat is $\text{RLH} = 1\ \text{kW}$. Calculate: **(a)** room humidity ratio and relative humidity, **(b)** cooling loads on the room induction coil and the central primary-air plant, and **(c)** grand total heat ($\text{GTH}$).
> *(Basis: Arora 3e standard air factors $\text{RSH} = 0.0204\,(\text{cmm})\,\Delta t$, $\text{RLH} = 50\,(\text{cmm})\,\Delta W$, $\dot{Q} = 0.02\,(\text{cmm})\,\Delta h$ in kW.)*
>
> **1. Airflow rates and supply air temperature**
> $$(\text{cmm})_2 = \text{IR}\cdot(\text{cmm})_1 = 4(8\ \text{cmm}) = 32\ \text{cmm}$$
> $$(\text{cmm})_s = (\text{cmm})_1 + (\text{cmm})_2 = 8 + 32 = 40\ \text{cmm}$$
> $$t_s = t_i - \frac{\text{RSH}}{0.0204\,(\text{cmm})_s} = 24\ ^\circ\text{C} - \frac{5\ \text{kW}}{(0.0204)(40\ \text{cmm})} = 17.87\ ^\circ\text{C} \approx 17.9\ ^\circ\text{C}$$
>
> **2. Part (a): Room humidity ratio and relative humidity**
> Since the room coil cools sensibly ($W_2 = W_i$), mixing gives $W_s = \frac{32 W_i + 8 W_1}{40}$, so $W_i - W_s = \frac{8}{40}(W_i - W_1)$ and the room latent balance simplifies to primary air alone:
> $$W_i = W_1 + \frac{\text{RLH}}{50\,(\text{cmm})_1} = 0.0077 + \frac{1\ \text{kW}}{50(8\ \text{cmm})} = 0.0077 + 0.0025 = 0.0102\ \text{kg/kg d.a.}$$
> From the psychrometric chart at $t_i = 24\ ^\circ\text{C}$ and $W_i = 0.0102\ \text{kg/kg}$, $\text{RH}_i = 53.5\%$ and $h_i = 50.0\ \text{kJ/kg}$.
>
> **3. Part (b): Air leaving room coil (state 2) and cooling loads**
> $$t_2 = \frac{(\text{cmm})_s t_s - (\text{cmm})_1 t_1}{(\text{cmm})_2} = \frac{(40)(17.87) - (8)(12.0)}{32} = 19.34\ ^\circ\text{C} \approx 19.4\ ^\circ\text{C}$$
> At $t_2 = 19.4\ ^\circ\text{C}$ and $W_2 = 0.0102\ \text{kg/kg}$, $h_2 = 45.0\ \text{kJ/kg}$ (sensible enthalpy drop $5.0\ \text{kJ/kg}$).
> $$\dot{Q}_{\text{room coil}} = 0.02\,(\text{cmm})_2\,(h_i - h_2) = (0.02)(32)(50.0 - 45.0) = 3.20\ \text{kW}$$[^arora-ex23-3]
> $$\dot{Q}_{\text{central plant}} = 0.02\,(\text{cmm})_1\,(h_o - h_1) = (0.02)(8)(68.0 - 31.5) = 5.84\ \text{kW}$$
>
> **4. Part (c): Grand total heat**
> $$\text{GTH} = \dot{Q}_{\text{room coil}} + \dot{Q}_{\text{central plant}} = 3.20 + 5.84 = 9.04\ \text{kW}$$
>
> > [!success] Answer
> > **(a)** $W_i = \mathbf{0.0102\ \text{kg/kg}}$, room $\text{RH} = \mathbf{53.5\%}$.
> > **(b)** Room induction coil load $= \mathbf{3.20\ \text{kW}}$; central primary-air plant load $= \mathbf{5.84\ \text{kW}}$.
> > **(c)** Grand total heat $\text{GTH} = \mathbf{9.04\ \text{kW}}$.

---

## 7. Central chilled-water plants, hydronic loops, and chiller performance

Large commercial towers, hospitals, airports, and shopping malls replace dozens of small DX compressors with a **central chilled-water plant** housed in a basement or rooftop plant room. A **chiller** is simply a large vapor-compression (or absorption) refrigeration machine whose evaporator cools liquid water instead of room air. Two distinct water circuits connect to every water-cooled chiller *(see [[Vapor Compression Refrigeration]], Section 3)*:

1. **Chilled-water (CHW) loop.** Cold water leaves the chiller evaporator at **$6.7\ ^\circ\text{C}$ ($44\ ^\circ\text{F}$)**, travels through insulated supply risers to building AHUs and FCUs, absorbs room heat, and returns to the chiller at **$12.2\ ^\circ\text{C}$ ($54\ ^\circ\text{F}$)**, giving a design temperature difference of **$\Delta T_{\text{CHW}} = 5.5\ ^\circ\text{C}$ ($10\ ^\circ\text{F}$)**.
2. **Condenser-water (CW) loop.** Cooling water enters the chiller condenser from the cooling tower basin at **$29.4\ ^\circ\text{C}$ ($85\ ^\circ\text{F}$)**, absorbs both the evaporator cooling load *and* the compressor shaft work ($\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}}$), leaves at **$35.0\ ^\circ\text{C}$ ($95\ ^\circ\text{F}$)**, and sprays over the cooling tower fill to reject heat outdoors by evaporation.

![[hvac-sys-07-chilled-water-plant.webp|480]]
*Central chilled-water plant showing parallel chillers in a constant-flow primary loop, hydraulic decoupler (bypass bridge), variable-flow VFD secondary loop with 2-way coil valves, and condenser-water cooling tower loop. Based on ASHRAE Handbook - HVAC Systems and Equipment.*

### 7.1 Chilled-water and condenser-water flow rules

Applying $\dot{Q} = \dot{m}_w c_{p,w} \Delta T$ with $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$ ($\rho_w \approx 1{,}000\ \text{kg/m}^3$, so $1\ \text{kg/s} \approx 1\ \text{L/s}$) yields the two standard hydronic sizing rules used across the HVAC industry:

$$\dot{V}_w\ [\text{L/s}] = \frac{\dot{Q}\ [\text{kW}]}{4.187\,\Delta T\ [\text{K}]}, \qquad \dot{V}_w\ [\text{gpm}] = \frac{\dot{Q}\ [\text{Btu/h}]}{500\,\Delta T\ [{}^\circ\text{F}]}$$

> [!tip] Quick fact
> **Standard central-plant water flow rules of thumb (at $\Delta T = 10\ ^\circ\text{F} \approx 5.56\ ^\circ\text{C}$):**
> - **Chilled water (evaporator):** $\mathbf{2.4\ \text{gpm/TR}}$ ($\mathbf{0.151\ \text{L/(s}\cdot\text{TR)}}$), derived from $12{,}000 / (500 \times 10) = 2.4$.
> - **Condenser water (cooling tower):** $\mathbf{3.0\ \text{gpm/TR}}$ ($\mathbf{0.189\ \text{L/(s}\cdot\text{TR)}}$), derived from a $1.25$ heat rejection factor ($15{,}000\ \text{Btu/(h}\cdot\text{TR)}$ rejected at the condenser divided by $500 \times 10 = 3.0$).
> *(ASHRAE Handbook; Capote & Mandawe Ch. 5 & Ch. 6)*

### 7.2 Control valves, piping layouts, and primary-secondary vs. VPF loops

How chilled water flows through coils and returns to the chiller governs pump electricity consumption and chiller reliability:

- **Direct-return vs. reverse-return piping.** In **direct-return** piping, the first coil supplied is the first coil returned. Unequal path lengths then require balancing valves on every branch. In **reverse-return** piping, a third return header runs backward so every coil sees nearly identical total pipe length (self-balancing), at the cost of extra pipe.
- **3-way vs. 2-way modulating valves.** A **3-way valve** maintains constant system flow by diverting unneeded chilled water straight into the return line around the coil; pump power never drops at part load, and bypassing cold water directly into the return header causes **low-$\Delta T$ syndrome** (diluted return temperature forcing extra chillers to run). A **2-way valve** throttles coil flow downward as load drops, letting a VFD pump slow down along the cube law while keeping return water warm.
- **Primary-secondary (decoupled) loop.** Older chillers require constant evaporator water velocity to prevent tube freezing or drop into laminar heat transfer, whereas building coils use 2-way valves for variable flow. A **primary-secondary loop** solves this conflict with a short, zero-pressure-drop pipe called a **hydraulic decoupler (bypass bridge)** connecting the supply and return headers between the constant-flow **primary chiller pumps** and the variable-flow VFD **secondary building pumps** *(Figure 7)*. When primary flow exceeds secondary demand ($\dot{V}_{\text{pri}} > \dot{V}_{\text{sec}}$), surplus cold water flows down the decoupler from supply to return and lowers the chiller entering water temperature. When $\dot{V}_{\text{sec}} > \dot{V}_{\text{pri}}$, warm return water flows upward through the decoupler and mixes into the supply header (a sign that another chiller must be staged on).
- **Variable Primary Flow (VPF).** Modern centrifugal and screw chillers equipped with fast electronic flow controls tolerate variable evaporator flow (typically down to $40\%\text{ to }50\%$ design flow), allowing a single set of VFD primary pumps to serve the entire building with a small minimum-flow bypass valve. This layout reduces both pump capital cost and pumping energy.
- **Multiple-chiller staging.** Plants install two or more chillers (usually in **parallel** for equal entering water temperatures and independent isolation, or occasionally in **series** for high-$\Delta T$ thermal storage). Staging chillers on or off is governed by **building cooling load**, **chilled-water flow rate / decoupler flow direction**, and **part-load chiller efficiency curves** (staging a second chiller when two chillers at $45\%$ load draw less total kW than one chiller at $90\%$ load).

### 7.3 Chiller part-load rating: IPLV and NPLV (AHRI Standard 550/590)

Chillers spend less than $2\%$ of their operating year at $100\%$ design load and most of their life between $40\%$ and $80\%$ load. Judging a chiller solely by full-load $\text{kW/TR}$ misleads buyers. **AHRI Standard 550/590** defines the **Integrated Part-Load Value (IPLV)** at standard rating conditions (and **Non-Standard Part-Load Value, NPLV**, at site-specific conditions) by weighting four operating load points: **$1\%$ at $100\%$ load ($A$), $42\%$ at $75\%$ load ($B$), $45\%$ at $50\%$ load ($C$), and $12\%$ at $25\%$ load ($D$)**.

> [!warning] Harmonic mean trap in IPLV calculations
> When chiller ratings $A, B, C, D$ are given in **$\text{COP}$ or $\text{EER}$** (higher is better), IPLV is a **weighted arithmetic mean**:
> $$\text{IPLV}_{\text{COP or EER}} = 0.01\,A + 0.42\,B + 0.45\,C + 0.12\,D$$
> When ratings $A, B, C, D$ are given in **$\text{kW/TR}$** (lower is better), IPLV is a **weighted harmonic mean**, NOT an arithmetic mean:
> $$\text{IPLV}_{\text{kW/TR}} = \frac{1}{\dfrac{0.01}{A} + \dfrac{0.42}{B} + \dfrac{0.45}{C} + \dfrac{0.12}{D}}$$
> *(AHRI Standard 550/590)*

> [!example] Worked Example 7. Central chilled-water plant sizing, decoupler mixing, and AHRI IPLV
> A commercial building operates a $300\ \text{TR}$ water-cooled centrifugal chiller with full-load $\text{COP} = 5.5$. Chilled water is supplied at $6.7\ ^\circ\text{C}$ and returns at $12.2\ ^\circ\text{C}$. Condenser water enters from the cooling tower at $29.4\ ^\circ\text{C}$ and leaves at $35.0\ ^\circ\text{C}$.
> **(a)** Calculate the evaporator load ($\text{kW}$), compressor power ($\text{kW}$ and $\text{kW/TR}$), cooling tower heat rejection ($\text{kW}$), and required chilled-water and condenser-water flow rates in $\text{L/s}$ and $\text{gpm}$.
> **(b)** In a primary-secondary decoupled loop, the constant-flow primary pump holds $\dot{V}_{\text{pri}} = 45.80\ \text{L/s}$ while building 2-way valves reduce secondary flow to $\dot{V}_{\text{sec}} = 30.0\ \text{L/s}$ (still returning at $12.2\ ^\circ\text{C}$). Find the decoupler bypass flow rate, its direction, and the chiller entering water temperature ($\text{EWT}$).
> **(c)** The chiller manufacturer reports AHRI 550/590 part-load power consumption of $A = 0.64$, $B = 0.52$, $C = 0.44$, and $D = 0.58\ \text{kW/TR}$ at $100\%$, $75\%$, $50\%$, and $25\%$ load. Compute the chiller's $\text{IPLV}$ in $\text{kW/TR}$ and equivalent $\text{IPLV}_{\text{COP}}$.
> *(Basis: $1\ \text{TR} = 3.516\ \text{kW}$, $c_{p,w} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $1\ \text{kg/s} = 1\ \text{L/s}$, $1\ \text{US gal} = 3.7854\ \text{L}$.)*
>
> **1. Part (a): Evaporator, compressor, condenser, and water flow rates**
> $$\dot{Q}_{\text{evap}} = (300\ \text{TR})(3.516\ \text{kW/TR}) = 1{,}054.8\ \text{kW}$$
> $$\dot{W}_{\text{comp}} = \frac{\dot{Q}_{\text{evap}}}{\text{COP}} = \frac{1{,}054.8\ \text{kW}}{5.5} = 191.8\ \text{kW} \quad \left(\frac{191.8}{300} = 0.639\ \text{kW/TR}\right)$$
> $$\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}} = 1{,}054.8 + 191.8 = 1{,}246.6\ \text{kW}$$
> $$\dot{V}_{\text{CHW}} = \frac{1{,}054.8\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(12.2 - 6.7\ \text{K})} = 45.80\ \text{L/s} = 45.80 \times \frac{60}{3.7854} = 726.0\ \text{gpm}\ (2.42\ \text{gpm/TR})$$
> $$\dot{V}_{\text{CW}} = \frac{1{,}246.6\ \text{kW}}{(4.187\ \text{kJ/(kg}\cdot\text{K)})(35.0 - 29.4\ \text{K})} = 53.17\ \text{L/s} = 53.17 \times \frac{60}{3.7854} = 842.7\ \text{gpm}\ (2.81\ \text{gpm/TR})$$
>
> **2. Part (b): Primary-secondary decoupler bypass flow and chiller EWT**
> Since $\dot{V}_{\text{pri}} > \dot{V}_{\text{sec}}$, surplus cold water flows **from the supply header down to the return header**:
> $$\dot{V}_{\text{bypass}} = \dot{V}_{\text{pri}} - \dot{V}_{\text{sec}} = 45.80 - 30.0 = 15.80\ \text{L/s}\ (\text{supply to return})$$
> Energy balance at the return mixing tee into the chiller evaporator:
> $$T_{\text{EWT}} = \frac{\dot{V}_{\text{sec}}(12.2\ ^\circ\text{C}) + \dot{V}_{\text{bypass}}(6.7\ ^\circ\text{C})}{\dot{V}_{\text{pri}}} = \frac{(30.0)(12.2) + (15.80)(6.7)}{45.80} = 10.30\ ^\circ\text{C}$$
> *(Check: chiller $\Delta T$ drops from $5.5\ ^\circ\text{C}$ to $10.30 - 6.7 = 3.60\ ^\circ\text{C}$, matching $30.0/45.80 = 65.5\%$ load.)*
>
> **3. Part (c): AHRI 550/590 IPLV (harmonic mean for $\text{kW/TR}$)**
> $$\frac{1}{\text{IPLV}_{\text{kW/TR}}} = \frac{0.01}{0.64} + \frac{0.42}{0.52} + \frac{0.45}{0.44} + \frac{0.12}{0.58} = 0.01563 + 0.80769 + 1.02273 + 0.20690 = 2.05294\ \text{TR/kW}$$
> $$\text{IPLV}_{\text{kW/TR}} = \frac{1}{2.05294} = 0.487\ \text{kW/TR}$$
> $$\text{IPLV}_{\text{COP}} = \frac{3.516}{0.487} = 7.22$$
>
> > [!success] Answer
> > **(a)** $\dot{Q}_{\text{evap}} = \mathbf{1{,}055\ \text{kW}}$, $\dot{W}_{\text{comp}} = \mathbf{191.8\ \text{kW}}$ ($\mathbf{0.639\ \text{kW/TR}}$), $\dot{Q}_{\text{cond}} = \mathbf{1{,}247\ \text{kW}}$, $\dot{V}_{\text{CHW}} = \mathbf{45.8\ \text{L/s}}$ ($\mathbf{726\ \text{gpm}}$), $\dot{V}_{\text{CW}} = \mathbf{53.2\ \text{L/s}}$ ($\mathbf{843\ \text{gpm}}$).
> > **(b)** Bypass flow $= \mathbf{15.8\ \text{L/s}}$ from **supply to return**; chiller $\text{EWT} = \mathbf{10.30\ ^\circ\text{C}}$.
> > **(c)** $\text{IPLV} = \mathbf{0.487\ \text{kW/TR}}$ (equivalent $\text{IPLV}_{\text{COP}} = \mathbf{7.22}$).

---

## 8. Self-checks

> [!question]- 1. Why does an air-conditioning designer switch from an all-air distribution system to chilled-water hydronics in a 35-story office tower?
> > [!success]- Answer
> > Liquid water carries roughly **3,470 times** more thermal energy per unit volume than air at equal $\Delta T$. Even accounting for typical duct versus pipe velocities and temperature differences, an air duct requires **500 to 600 times** the cross-sectional area of a chilled-water pipe for the same cooling rate, consuming prohibitively large vertical shaft space and fan transport power in tall buildings.

> [!question]- 2. A technician installs a face-and-bypass damper on an AHU so that mixed air (outdoor air plus return air) bypasses the cooling coil at part load. What happens to room relative humidity, and how should the bypass duct be routed instead?
> > [!success]- Answer
> > Bypassing mixed air sends unconditioned, humid outdoor air straight into the supply fan, raising supply humidity ratio and driving **room relative humidity higher** at part load. The bypass duct must carry **recirculated return air only**, forcing 100% of outdoor ventilation air through the cold dehumidifying coil *(Arora 3e Section 23.6.2, Fig. 23.18)*.

> [!question]- 3. Two identical cooling coils, each with a bypass factor of $0.50$, are installed in an AHU. What is the combined bypass factor if they are placed **(a)** in series along the airflow, and **(b)** in parallel side by side?
> > [!success]- Answer
> > **(a) In series:** $\text{BF}_2 = (0.50)^2 = \mathbf{0.25}$ (the air sees two consecutive chances to contact cold fins). **(b) In parallel:** $\text{BF} = \mathbf{0.50}$ (each airstream passes through only one coil depth).

> [!question]- 4. A dual-duct CAV mixing box serves a conference room whose sensible cooling load drops by half. How do the hot-air and cold-air dampers move, and why does this system waste energy?
> > [!success]- Answer
> > The mechanically linked actuator opens the hot-air damper while closing the cold-air damper by the same proportion (**hot airflow varies inversely with cold airflow**) so total supply airflow remains constant. It wastes energy because the central plant simultaneously cools air in the cold deck and heats air in the hot deck, then cancels both out by mixing them together.

> [!question]- 5. A VAV supply fan equipped with a VFD slows from $100\%$ flow to $50\%$ flow along a purely parabolic duct curve. By what percentage does shaft power drop? Why is the real savings slightly smaller if the duct static-pressure sensor holds a fixed setpoint?
> > [!success]- Answer
> > Under the ideal cube law, $\dot{W}_2/\dot{W}_1 = (0.50)^3 = 0.125$, an **$87.5\%$ power reduction**. With a fixed duct static-pressure setpoint $\Delta p_{\text{min}} > 0$, total pressure cannot fall all the way as $\dot{V}^2$, so the fan must still maintain $\Delta p_{\text{min}}$ at the sensor, lifting part-load power above the ideal cube curve unless static-pressure reset is used.

> [!question]- 6. In a high-pressure air-water induction unit, the room chilled-water coil is sized for sensible cooling only. Where is the room's latent heat load removed?
> > [!success]- Answer
> > **All room latent moisture is removed at the central primary-air plant**, which dehumidifies 100% outdoor air to a low humidity ratio $W_1$ well below room $W_i$. Keeping the room coil dry avoids condensate pans and drain piping inside perimeter room cabinets.

> [!question]- 7. In a primary-secondary chilled-water loop, a technician notices water flowing upward through the hydraulic decoupler from the return header into the supply header. What does this indicate physically?
> > [!success]- Answer
> > Secondary building demand exceeds primary chiller flow ($\dot{V}_{\text{sec}} > \dot{V}_{\text{pri}}$). Warm return water is blending into the chilled-water supply header and raises supply water temperature to the building coils. The plant must **stage on an additional chiller and its primary pump** to restore $\dot{V}_{\text{pri}} \ge \dot{V}_{\text{sec}}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Unitary EER, COP, kW/TR, and Window-Unit Count
- **Spot it:** Given cooling capacity ($\text{kW}$, $\text{Btu/h}$, or $\text{TR}$), electrical power ($\text{W}$, $\text{kW}$, or $\text{hp}$), or $\text{EER}$ / $\text{SEER}$, plus room heat gains for unit count.
- **3-Minute Steps:**
  1. Convert power to $\text{kW}$ ($1\ \text{hp} = 0.7457\ \text{kW}$) and cooling to $\text{kW}$ ($1\ \text{TR} = 3.516\ \text{kW} = 12{,}000\ \text{Btu/h}$).
  2. Apply $\text{COP} = \dot{Q}/\dot{W}$, $\text{EER} = 3.412\,\text{COP}$, and $\text{kW/TR} = 3.516/\text{COP} = 12/\text{EER}$.
  3. For room unit counts, sum occupant, lighting, and envelope gains in $\text{kW}$, divide by one unit's capacity, and **round up** to the next integer.
- **Traps & conventions:** Some board stems use $\text{EER} = 3.41\,\text{COP}$ (within $0.06\%$ of $3.412$). Always convert $\text{kJ/h}$ per occupant to $\text{kW}$ by dividing by $3{,}600$.
- **Sanity check:** Typical unitary AC has $\text{COP} = 2.8\text{ to }4.5$, $\text{EER} = 9.5\text{ to }15$, and specific power $= 0.8\text{ to }1.25\ \text{kW/TR}$.

### Pattern 2: Cooling Coil Face Area and Multi-Row Bypass Factor
- **Spot it:** Given coil airflow ($\text{cfm}$ or $\text{m}^3\text{/s}$) and face velocity ($\text{fpm}$ or $\text{m/s}$), or single-row bypass factor with $n$ rows.
- **3-Minute Steps:**
  1. Face area: $A_f = \dot{V}/v_f$ (watch unit pairing: $\text{cfm}/\text{fpm} = \text{ft}^2$; $(\text{m}^3\text{/s})/(\text{m/s}) = \text{m}^2$).
  2. Multi-row bypass factor in **series**: $\text{BF}_n = (\text{BF}_1)^n$.
  3. Single-coil $\text{BF}$ from temperatures: $\text{BF} = (t_{\text{out}} - t_{\text{coil}})/(t_{\text{in}} - t_{\text{coil}})$.
- **Traps & conventions:** Coils placed **in parallel** (side by side) keep the same $\text{BF}$; only rows **in series** multiply as $(\text{BF}_1)^n$.
- **Sanity check:** Face velocity stays near $400\text{ to }500\ \text{fpm}$ ($2.0\text{ to }2.5\ \text{m/s}$); $\text{BF}$ always lies strictly between $0$ and $1$.

### Pattern 3: CAV Reheat, Dual-Duct Mixing, and Face-and-Bypass Split
- **Spot it:** Constant airflow with part-load sensible drop, hot/cold deck temperatures, or bypass fraction.
- **3-Minute Steps:**
  1. Find constant zone mass flow from peak load: $\dot{m}_z = \dot{Q}_{s,\text{peak}}/[c_{p,a}(t_i - t_c)]$.
  2. Find required part-load supply temperature: $t_s = t_i - \dot{Q}_{s,\text{part}}/(\dot{m}_z c_{p,a})$.
  3. Terminal reheat: $\dot{Q}_{\text{reheat}} = \dot{m}_z c_{p,a}(t_s - t_c) = \dot{Q}_{s,\text{peak}} - \dot{Q}_{s,\text{part}}$.
  4. Dual-duct hot fraction: $\dot{m}_h/\dot{m}_z = (t_s - t_c)/(t_h - t_c)$.
- **Traps & conventions:** In return-air bypass, never add outdoor air twice when computing the coil entering mixture temperature.
- **Sanity check:** Dual-duct hot fraction must lie between $0$ and $1$; terminal reheat power at zero sensible load equals full peak sensible load.

### Pattern 4: VAV Fan Affinity Cube Law and Damper Throttling Loss
- **Spot it:** Airflow turndown ratio $\dot{V}_2/\dot{V}_1$, VFD fan power savings, or pressure loss across a throttling damper.
- **3-Minute Steps:**
  1. Ideal VFD power: $\dot{W}_2 = \dot{W}_1(\dot{V}_2/\dot{V}_1)^3$.
  2. Fixed static-pressure VFD: $\dot{W}_2 = \dot{W}_1\,f\,[p_{\text{frac}} + (1 - p_{\text{frac}})f^2]$ where $f = \dot{V}_2/\dot{V}_1$.
  3. Damper waste: $\Delta p_{\text{sys},2} = \Delta p_1(\dot{V}_2/\dot{V}_1)^2$; $\Delta p_{\text{damper}} = \Delta p_{\text{fan},2} - \Delta p_{\text{sys},2}$; $\Delta\dot{W} = \dot{V}_2\,\Delta p_{\text{damper}}$.
- **Traps & conventions:** Fan shaft power scales with the **cube** of flow/speed, pressure with the **square**, and airflow **linearly**. Do not apply the cube law to outlet damper throttling.
- **Sanity check:** At $50\%$ flow, ideal VFD power is $12.5\%$ of design; at $80\%$ flow, it is $51.2\%$ of design.

### Pattern 5: Central Chilled-Water Plant Flows, Decoupler, and AHRI IPLV
- **Spot it:** Chiller tonnage ($\text{TR}$), $\text{COP}$ or $\text{kW/TR}$, chilled/condenser water $\Delta T$, bypass flow, or 4-point IPLV table ($100\%, 75\%, 50\%, 25\%$).
- **3-Minute Steps:**
  1. $\dot{Q}_{\text{evap}} = 3.516\,\text{TR}$; $\dot{W}_c = \dot{Q}_{\text{evap}}/\text{COP}$; $\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_c$.
  2. Water flow: $\dot{V}_w\ [\text{L/s}] = \dot{Q}/(4.187\,\Delta T)$ or US shortcut $2.4\ \text{gpm/TR}$ (CHW) and $3.0\ \text{gpm/TR}$ (CW) at $\Delta T = 10\ ^\circ\text{F}$.
  3. IPLV in $\text{kW/TR}$: take the **harmonic mean** $1/(0.01/A + 0.42/B + 0.45/C + 0.12/D)$.
- **Traps & conventions:** Never use an arithmetic mean for $\text{IPLV}$ in $\text{kW/TR}$, and never forget to add $\dot{W}_c$ to $\dot{Q}_{\text{evap}}$ for condenser water flow.
- **Sanity check:** Centrifugal water-cooled chillers run $0.55\text{ to }0.70\ \text{kW/TR}$ at full load and $0.38\text{ to }0.52\ \text{kW/TR}$ IPLV; condenser water flow is always about $20\%\text{ to }25\%$ larger than chilled-water flow at equal $\Delta T$.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols & Units |
|---|---|---|
| **Fluid conduit sizing** | $\dot{V} = \dfrac{\dot{Q}}{\rho\, c_p\, \Delta T}$, $\quad A = \dfrac{\dot{V}}{v}$ | $\dot{Q}$ [$\text{kW}$], $\rho$ [$\text{kg/m}^3$], $c_p$ [$\text{kJ/(kg}\cdot\text{K)}$], $\Delta T$ [$\text{K}$], $v$ [$\text{m/s}$] |
| **Unitary efficiency** | $\text{COP} = \dfrac{\dot{Q}}{\dot{W}_{\text{elec}}}$, $\quad \text{EER} = 3.412\,\text{COP}$, $\quad \dfrac{\text{kW}}{\text{TR}} = \dfrac{3.516}{\text{COP}} = \dfrac{12}{\text{EER}}$ | $\text{EER}$ [$\text{Btu/(W}\cdot\text{h)}$], $\text{COP}$ [$-$], $1\ \text{TR} = 3.516\ \text{kW} = 12{,}000\ \text{Btu/h}$ |
| **Seasonal energy** | $E_{\text{annual}} = \dfrac{\dot{Q}_{\text{avg}}}{\text{SEER}}\cdot t_{\text{annual}}$ | $\dot{Q}_{\text{avg}}$ [$\text{Btu/h}$], $\text{SEER}$ [$\text{Btu/(W}\cdot\text{h)}$], $E$ [$\text{Wh/yr}$] |
| **Coil face area & BF** | $A_f = \dfrac{\dot{V}}{v_f}$, $\quad \text{BF}_n = (\text{BF}_1)^n\ \text{(series)}$ | $v_f \approx 2.0\text{ to }2.5\ \text{m/s}$ ($400\text{ to }500\ \text{fpm}$), $n$ = rows deep |
| **Terminal reheat CAV** | $\dot{Q}_{\text{reheat}} = \dot{m}_z c_{p,a}(t_s - t_c) = \dot{Q}_{s,\text{peak}} - \dot{Q}_{s,\text{part}}$ | $\dot{m}_z$ [$\text{kg/s}$], $t_c$ = cold coil leaving temp [$\ ^\circ\text{C}$] |
| **Dual-duct CAV split** | $\dfrac{\dot{m}_h}{\dot{m}_z} = \dfrac{t_s - t_c}{t_h - t_c}$, $\quad \dot{m}_c = \dot{m}_z - \dot{m}_h$ | $t_c, t_h$ = cold/hot deck temps [$\ ^\circ\text{C}$] |
| **VAV fan affinity laws** | $\dfrac{\dot{V}_2}{\dot{V}_1} = \dfrac{N_2}{N_1}$, $\quad \dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{N_2}{N_1}\right)^2$, $\quad \dfrac{\dot{W}_2}{\dot{W}_1} = \left(\dfrac{\dot{V}_2}{\dot{V}_1}\right)^3$ | Ideal parabolic duct curve ($\Delta p = R\dot{V}^2$) |
| **VFD with fixed SP** | $\dfrac{\dot{W}}{\dot{W}_1} = f\left[\dfrac{\Delta p_{\text{min}}}{\Delta p_1} + \left(1 - \dfrac{\Delta p_{\text{min}}}{\Delta p_1}\right)f^2\right]$ | $f = \dot{V}/\dot{V}_1$, $\Delta p_{\text{min}}$ = static-pressure setpoint |
| **Damper power waste** | $\Delta\dot{W}_{\text{waste}} = \dot{V}\,(\Delta p_{\text{fan}} - \Delta p_{\text{sys}})$ | $\dot{V}$ [$\text{m}^3\text{/s}$], $\Delta p$ [$\text{Pa}$], $\Delta\dot{W}$ [$\text{W}$] |
| **Induction unit** | $\text{IR} = \dfrac{\dot{V}_{\text{sec}}}{\dot{V}_{\text{pri}}}$, $\quad \text{RLH} = 50\,(\text{cmm})_1\,(W_i - W_1)$ | $\text{IR} \approx 3\text{ to }5$, $W$ [$\text{kg/kg}$], $\text{RLH}$ [$\text{kW}$] |
| **Hydronic water flow** | $\dot{V}_w\ [\text{L/s}] = \dfrac{\dot{Q}\ [\text{kW}]}{4.187\,\Delta T\ [\text{K}]}$, $\quad \dot{V}_w\ [\text{gpm}] = \dfrac{\dot{Q}\ [\text{Btu/h}]}{500\,\Delta T\ [{}^\circ\text{F}]}$ | Standard: $2.4\ \text{gpm/TR}$ CHW; $3.0\ \text{gpm/TR}$ CW at $10\ ^\circ\text{F}$ |
| **Chiller heat rejection** | $\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}} = \dot{Q}_{\text{evap}}\left(1 + \dfrac{1}{\text{COP}}\right)$ | $\dot{Q}_{\text{cond}} > \dot{Q}_{\text{evap}}$ always |
| **AHRI 550/590 IPLV** | $\text{IPLV}_{\text{kW/TR}} = \left(\dfrac{0.01}{A} + \dfrac{0.42}{B} + \dfrac{0.45}{C} + \dfrac{0.12}{D}\right)^{-1}$ | Harmonic mean for $\text{kW/TR}$; arithmetic mean for $\text{COP}$ or $\text{EER}$ |

---

## Appendix B. Board traps

1. **Arithmetic vs. harmonic mean for IPLV.** Averaging $0.01A + 0.42B + 0.45C + 0.12D$ directly on $\text{kW/TR}$ values gives the wrong answer; use the harmonic mean for $\text{kW/TR}$ and the arithmetic mean only for $\text{COP}$ or $\text{EER}$.
2. **Omitting compressor work in condenser-water flow.** Condenser water rejects $\dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}}$, not $\dot{Q}_{\text{evap}}$ alone. That is why condenser water needs $\approx 3.0\ \text{gpm/TR}$ while chilled water needs $2.4\ \text{gpm/TR}$ at $\Delta T = 10\ ^\circ\text{F}$.
3. **Series vs. parallel coil bypass factor.** Putting 4 identical coil rows in series gives $\text{BF}_4 = (\text{BF}_1)^4$; placing 4 coils in parallel across a wider face leaves $\text{BF}$ unchanged.
4. **Bypassing mixed air instead of return air.** In face-and-bypass control, bypassing outdoor air raises room relative humidity. Only recirculated return air should bypass the cooling coil.
5. **Applying the VFD cube law to damper throttling.** Outlet dampers hold fan speed constant and burn excess head across the damper; the cube law applies only when impeller speed changes along a parabolic system curve.
6. **Forgetting the VAV minimum ventilation stop.** A VAV box cannot close to $0\%$ flow during occupied hours without violating ASHRAE 62.1 outdoor air minimums and causing cold-air dumping from diffusers.
7. **Rounding down unitary AC counts.** If a classroom load requires $2.14$ units of $3.5\ \text{kW}$ capacity, you must install **3 units**, never 2.
8. **Mixing $\text{EER}$ and $\text{COP}$ units.** $\text{EER}$ is in $\text{Btu/(W}\cdot\text{h)}$ while $\text{COP}$ is dimensionless ($\text{W/W}$); forgetting the $3.412$ factor offends capacity by more than a factor of 3.
9. **Window-unit tilt direction.** A window AC must slant slightly **toward the outside** for condensate drainage; tilting inward floods the room.
10. **PSME Code minimum clearances and pipe sizes.** Remember **2.10 m** minimum height for window-AC exhaust ducts discharging over corridors/sidewalks and **19 mm (3/4 in.)** minimum nominal pipe size for condensate drains.
11. **Dual-duct CAV damper linkage.** Hot and cold dampers move **inversely** on a linked actuator so total zone volume stays constant; they do not open and close together.
12. **3-way valves in variable-flow chilled-water plants.** Installing 3-way valves on a VFD secondary loop bypasses cold supply water into the return header. That dilution triggers **low-$\Delta T$ syndrome** and prevents pump speed reduction.

---

## Appendix C. Source index

### Textbooks, reviewers, and standards

| Source | Chapters / Sections Used | Mapped Reading Pack Sections |
|---|---|---|
| W. F. Stoecker & J. W. Jones, *Refrigeration and Air Conditioning*, 2nd ed. (1982) | Ch. 5 Air-Conditioning Systems (pp. 88-102); Ch. 7 Pumps and Piping (pp. 130-134) | Sections 1, 2, 4, 5, 6 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009) | Ch. 19 Sec. 19.8 (pp. 640-651); Ch. 22 Sec. 22.5 (pp. 753-760, Ex. 22.1); Ch. 23 Sec. 23.6-23.7 (pp. 783-795, Ex. 23.2-23.3) | Sections 3, 4, 5, 6 |
| R. S. Capote & J. A. Mandawe, *Industrial Plant Engineering Reviewer* | Ch. 5 Refrigeration & Ch. 6 Air Conditioning (efficiency ratings, water flow rules, board conventions) | Sections 2, 7 |
| ASHRAE Handbook - HVAC Systems and Equipment & AHRI Standard 550/590 | System classifications, VRF, DOAS, primary-secondary / VPF hydronics, IPLV/NPLV | Sections 1, 2, 5, 6, 7 |
| Philippine Mechanical Engineering (PSME) Code | Window-AC exhaust duct height ($\ge 2.10\ \text{m}$), condensate drain size ($\ge 19\ \text{mm}$) | Sections 2, 3 |

### Figures Index

| Figure | File | Section | Basis / Notes |
|---|---|---|---|
| Fig. 1 | `hvac-sys-01-distribution-classification.webp` | Section 1 | Redrawn schematic of 4 distribution classes + true relative conduit area scale (100 kW, Worked Ex. 1) |
| Fig. 2 | `hvac-sys-02-unitary-dx-vrf.webp` | Section 2 | Redrawn schematics of window unit, split/multi-split, RTU, and 3-pipe heat-recovery VRF |
| Fig. 3 | `hvac-sys-03-ahu-economizer-bypass.webp` | Section 3 | Redrawn draw-through AHU with economizer and RA-only bypass + psychrometric comparison (Arora Figs. 23.16-23.19) |
| Fig. 4 | `hvac-sys-04-cav-reheat-dualduct.webp` | Section 4 | Redrawn schematics of Single-Zone CAV, Terminal-Reheat CAV, and Dual-Duct CAV (Stoecker & Jones Ch. 5) |
| Fig. 5 | `hvac-sys-05-vav-fan-power.webp` | Section 5 | Redrawn VAV schematic + computed fan shaft power curves (Damper, IGV, Fixed-SP VFD, Ideal Cube Law) |
| Fig. 6 | `hvac-sys-06-fcu-induction.webp` | Section 6 | Redrawn 2-pipe vs. 4-pipe FCU piping + high-pressure induction unit (Arora Fig. 23.22) |
| Fig. 7 | `hvac-sys-07-chilled-water-plant.webp` | Section 7 | Redrawn central plant: parallel chillers, primary-secondary decoupler, VFD secondary loop, cooling tower |

[^tr-conv]: Philippine ME board reviewers (Capote & Mandawe, ALCO) fix $1\ \text{TR} = 3.516\ \text{kW}$, whereas ASHRAE Fundamentals uses $3.51685\ \text{kW}$ ($12{,}000\ \text{Btu/h}$ using the IT Btu). The $0.024\%$ difference does not affect three-significant-figure answers.
[^eer-conv]: Exact conversion gives $1\ \text{W} = 3.41214\ \text{Btu/h}$, so $\text{EER} = 3.412\,\text{COP}$. Many Philippine ME board multiple-choice keys round the factor to $\text{EER} = 3.41\,\text{COP}$.
[^arora-ex23-2]: In Arora 3e Example 23.2 (p. 787), the text sets bypassed return air to $75.4\ \text{cmm}$ and then writes $(\text{cmm})_{i,\text{apparatus}} = 150.8 - 75.4 = 75.4\ \text{cmm}$, before adding $37.7\ \text{cmm}$ of outdoor air to get $t_1' = (75.4 \times 24 + 37.7 \times 34)/(75.4 + 37.7) = 27.3\ ^\circ\text{C}$. That step double-counts the $37.7\ \text{cmm}$ of outdoor air (giving $113.1\ \text{cmm}$ through the coil plus $75.4\ \text{cmm}$ bypassed $= 188.5\ \text{cmm} \neq 150.8\ \text{cmm}$). Using the exact mass balance ($37.7\ \text{cmm}$ return air $+ 37.7\ \text{cmm}$ outdoor air $= 75.4\ \text{cmm}$ through the coil) gives $t_1' = 29.0\ ^\circ\text{C}$.
[^arora-ex23-3]: In Arora 3e Example 23.3 (p. 791), the psychrometric chart readings are stated as $h_i = 50.0\ \text{kJ/kg}$ and $h_2 = 45.0\ \text{kJ/kg}$, but on p. 792 the printed substitution accidentally writes $0.02(32)(50 - 40) = 6.4\ \text{kW}$ (yielding $\text{GTH} = 12.24\ \text{kW}$). Using the stated $h_2 = 45.0\ \text{kJ/kg}$ gives $\dot{Q}_{\text{room coil}} = 0.02(32)(50.0 - 45.0) = 3.20\ \text{kW}$ (consistent with the sensible check $0.0204 \times 32 \times (24 - 19.34) = 3.04\ \text{kW}$) and $\text{GTH} = 9.04\ \text{kW}$.
