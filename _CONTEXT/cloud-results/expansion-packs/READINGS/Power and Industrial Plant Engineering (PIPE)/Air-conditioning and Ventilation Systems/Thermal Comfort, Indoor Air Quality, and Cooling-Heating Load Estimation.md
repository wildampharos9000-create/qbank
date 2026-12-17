---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Air-conditioning and Ventilation Systems
topic: "Air conditioning systems & loads"
subtopic:
  - "Cooling loads & comfort"
  - "Comfort & ventilation"
  - "AC processes & control"
  - "Ventilation requirements"
concepts:
  - human thermal comfort, metabolic rate (met), clothing insulation (clo), effective temperature (ET, ET*), PMV and PPD
  - indoor air quality (IAQ), ASHRAE 62.1 ventilation rate procedure, steady-state CO2 mass balance, PSME natural ventilation and exhaust clearances
  - space heat gain, space cooling load, heat extraction rate, cooling coil load, radiative thermal storage and time lag
  - external loads, sol-air temperature, CLTD/ETD conduction, thermal bridges, solar fenestration (SHGF, SC, CLF)
  - internal gains (occupants, fluorescent ballast lighting, electric motors), infiltration (stack, wind crack, air-change, blower door), draw-through vs. blow-through fan heat
  - applied cooling-load psychrometrics, RSHF, ESHF, GSHF, bypassed outdoor air load, apparatus dew point, dehumidified supply air
  - winter steady-state heating load, slab-on-grade edge loss, degree-day fuel estimation, SEER annual cooling energy
sources:
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (Tata McGraw-Hill, 2009), Ch. 16 Design Conditions (pp. 514-528), Ch. 17 Solar Radiation (pp. 547-568), Ch. 18 Heat Transfer through Building Structures (pp. 574-614), Ch. 19 Load Calculations and Applied Psychrometrics (pp. 621-658)"
  - "R. S. Capote and J. A. Mandawe, Industrial Plant Engineering Reviewer, Ch. 6 Air Conditioning (pp. VI-1 to VI-17, VI-38 to VI-40)"
  - "ASHRAE Standard 55 (Thermal Environmental Conditions for Human Occupancy), ASHRAE Standard 62.1 (Ventilation for Acceptable Indoor Air Quality), ASHRAE Handbook - Fundamentals, and Philippine Mechanical Engineering (PSME) Code"
status: unread
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - thermal-comfort
  - indoor-air-quality
  - cooling-load
  - heating-load
needs:
  - "[[Psychrometrics and Air Conditioning Processes]]"
  - "[[Conduction, Convection, Radiation and Heat Exchangers]]"
---
# Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation

> [!abstract] Overview
> - **Section 1** establishes human thermal comfort physics, metabolic (`met`) and clothing (`clo`) units, Effective Temperature ($\text{ET}$ and $\text{ET}^*$), Fanger's PMV-PPD model, ASHRAE 55 zones, and Philippine Mechanical Engineering (PSME) Code indoor comfort targets.
> - **Section 2** covers Indoor Air Quality (IAQ), ASHRAE Standard 62.1 breathing-zone outdoor air rates, steady-state $\text{CO}_2$ mass balances, PSME Code natural ventilation and exhaust clearances, and contaminant dilution.
> - **Section 3** separates the four cooling-load rates (space heat gain, space cooling load, heat extraction rate, and cooling coil load) and explains why radiative gains experience time lag and peak damping in building thermal mass.
> - **Section 4** develops external envelope cooling loads: sol-air temperature, periodic wall and roof conduction via CLTD/ETD, thermal bridges, and glazed fenestration solar plus conduction gain.
> - **Section 5** quantifies internal gains (occupants, lighting with ballast factors, electric motors and efficiency upgrades), infiltration (stack effect, wind crack, air-change, and blower-door methods), outdoor ventilation air loads, and system gains (draw-through vs. blow-through fans and ducts).
> - **Section 6** ties load totals back to the psychrometric chart via bypassed outdoor air, RSHF, ESHF, GSHF, apparatus dew point, and a complete Python-verified office cooling-load estimate (Arora Example 19.1).
> - **Section 7** presents winter steady-state heating load estimation (envelope transmission, slab-on-grade edge loss, and infiltration without solar or internal credit), degree-day annual fuel estimation, and SEER/EER seasonal cooling energy calculations.

**Sources.** C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009), Chapters 16 to 19 (*Arora 3e*); R. S. Capote and J. A. Mandawe, *Industrial Plant Engineering Reviewer*, Chapter 6 (*Capote & Mandawe*); ASHRAE Standards 55 and 62.1 and *ASHRAE Handbook - Fundamentals* (*ASHRAE*); Philippine Mechanical Engineering Code (*PSME Code*).

**How to read this pack.** Sections 1 and 2 set the indoor target conditions (temperature, humidity, air motion, and fresh air rate). Section 3 explains the physical difference between heat gain and cooling load. Sections 4 and 5 build the individual load terms one by one. Section 6 assembles every term into a complete cooling-load sheet and sizes the cooling coil and supply fan. Section 7 covers winter heating loads and annual energy metrics.

**Assumed background.** Moist-air properties, the psychrometric chart, basic sensible heat factor, adiabatic mixing, and coil bypass factor are covered in [[Psychrometrics and Air Conditioning Processes]]. Steady-state composite wall $U$-values, film coefficients, convection, and thermal radiation are covered in [[Conduction, Convection, Radiation and Heat Exchangers]].

## 1. Human thermal comfort and design conditions

Before sizing any air-conditioning plant, the engineer must define the target indoor atmosphere. A human body is a steady-state heat engine that continuously oxidizes food at a metabolic rate $M$ (about 100 W to 115 W for a seated adult) and must reject that heat to the room so core body temperature stays near $37\ ^\circ\text{C}$. If the room air is too warm, too humid, or too still, the body cannot shed heat by convection, radiation, and sweat evaporation without physiological strain. If the room is too cold or drafty, heat loss exceeds metabolic production and occupants shiver.

> [!info] Comfort air conditioning
> **Comfort air conditioning** is the simultaneous control of air temperature, humidity, cleanliness (purity), and air movement (distribution) inside an enclosed space to satisfy the physiological comfort requirements of human occupants.
>
> *(Capote & Mandawe, Ch. 6, p. VI-1; Arora 3e, Sec. 16.1.3, p. 516)*

Six primary variables govern the human thermal balance: four environmental variables (air dry-bulb temperature $t_{db}$, mean radiant temperature $t_{mrt}$, relative humidity $\phi$, and relative air velocity $V$) and two personal variables (metabolic activity rate $M$ and clothing thermal insulation $I_{cl}$).

> [!info] Metabolic unit (met) and clothing unit (clo)
> - **1 met** is the metabolic heat production per unit skin area of a seated person at rest: $1\text{ met} = 58.2\text{ W/m}^2$ ($18.4\text{ Btu/(h}\cdot\text{ft}^2\text{)}$). For a standard adult body surface area of $1.8\text{ m}^2$ (DuBois area), $1\text{ met} \approx 105\text{ W}$ (Arora uses $58.1\text{ W/m}^2$ in Sec. 16.1.3 and $115\text{ W}$ total in Table 19.1).
> - **1 clo** is the thermal resistance of a uniform clothing layer equivalent to a typical business suit:
> $$1\text{ clo} = 0.155\ \text{m}^2\cdot\text{K/W} = 0.880\ {}^\circ\text{F}\cdot\text{ft}^2\cdot\text{h/Btu}$$
> Typical values: shorts and T-shirt $\approx 0.35\text{ clo}$; summer light office wear $\approx 0.5\text{ clo}$; typical indoor office attire $\approx 0.6\text{ clo}$; winter business suit $\approx 1.0\text{ clo}$.
>
> *(ASHRAE Standard 55; Arora 3e, Sec. 16.1.3, p. 517)*

### 1.1 Effective temperature and Fanger's PMV-PPD model

Because dry-bulb temperature, humidity, and air speed interact, early researchers combined them into a single comfort index.

> [!info] Effective Temperature ($\text{ET}$ and $\text{ET}^*$)
> **Effective temperature ($\text{ET}$)** is the temperature of still, saturated air ($100\%\text{ RH}$) that produces the same sensation of warmth or coolness as the actual unsaturated environment.
>
> **New Effective Temperature ($\text{ET}^*$)** is the dry-bulb temperature of a uniform enclosure at $50\%\text{ RH}$ that produces the same total heat loss from the skin as the actual environment.
>
> *(Arora 3e, Sec. 16.1.3, pp. 516-517)*

At low activity levels (seated office work), skin wettedness is low, so humidity has only a modest effect and constant $\text{ET}^*$ lines are steep on the psychrometric chart. As physical activity rises, sweating increases skin wettedness, and constant $\text{ET}^*$ lines flatten: high humidity then feels much warmer because sweat evaporates slowly. Increasing air velocity from $0.1\text{ m/s}$ to $0.3\text{ m/s}$ compensates for roughly a $2\ ^\circ\text{C}$ to $3\ ^\circ\text{C}$ rise in dry-bulb temperature *(Arora 3e, p. 516)*.

Modern comfort engineering (ASHRAE Standard 55 and ISO 7730) uses Fanger's **Predicted Mean Vote (PMV)** on a 7-point thermal sensation scale from $-3$ (cold) through $0$ (neutral) to $+3$ (hot). Because individual physiology varies, even at $\text{PMV} = 0$ about $5\%$ of a large group still feels dissatisfied. Fanger's **Predicted Percentage of Dissatisfied (PPD)** relates to PMV by:

$$\text{PPD} = 100 - 95 \exp\!\left(-0.03353\,\text{PMV}^4 - 0.2179\,\text{PMV}^2\right)$$

ASHRAE Standard 55 defines the acceptable comfort zone as $-0.5 \le \text{PMV} \le +0.5$, which corresponds to $\text{PPD} \le 10\%$ (at least $90\%$ occupant satisfaction), with an upper humidity ratio limit of $W \le 0.012\text{ kg/kg}$ ($12\text{ g/kg}$) for standard comfort spaces *(ASHRAE Standard 55)*.

![[ac-load-01-comfort-zone-pmv.webp|480]]
*Fig. 1. (a) ASHRAE 55 summer comfort envelope and PSME Code comfort band plotted on psychrometric coordinates alongside Manila outdoor design conditions; (b) Fanger's PMV-PPD thermal comfort curve showing the 5% dissatisfaction floor at PMV = 0. Basis: ASHRAE Standard 55, PSME Code, and Arora 3e Sec. 16.1.3.*

### 1.2 Philippine comfort standards, air stratification, and outdoor design conditions

Philippine Mechanical Engineering practice adopts specific comfort targets that appear frequently in licensing examinations alongside ASHRAE 55 guidelines.

| Parameter | PSME Code / Local Exam Convention | ASHRAE 55 Summer Standard ($0.5\text{ clo}$) | Physical Reason / Note |
|---|---|---|---|
| Effective / Dry-bulb temperature | $20\ ^\circ\text{C}$ to $24\ ^\circ\text{C}$ (also cited as $20\ ^\circ\text{C}$ to $23.3\ ^\circ\text{C}$) | $23.0\ ^\circ\text{C}$ to $26.5\ ^\circ\text{C}$ at $50\%\text{ RH}$ | Local exam code sits slightly cooler than modern ASHRAE summer energy-saving setpoints |
| Relative humidity ($\phi$) | $50\%$ to $60\%$ (often $55\%$ to $60\%$) | $30\%$ to $60\%$ ($W \le 12\text{ g/kg}$) | Below $30\%$ dries mucosa; above $60\%$ promotes mold and clamminess |
| Air movement in occupied zone | $4.6$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$; $15$ to $25\text{ fpm}$) | $\le 0.20\text{ m/s}$ ($12\text{ m/min}$) at rest | Too low feels stagnant; too high causes cold drafts on the neck |
| Thermal stratification | Minimum | $\le 3\ ^\circ\text{C}$ ankle-to-head | Warm air rises and cold air settles; supply warm air near the floor in heating mode |

> [!tip] Quick fact
> **PSME Code comfort numbers to memorize:** effective temperature $20\ ^\circ\text{C}$ to $24\ ^\circ\text{C}$ (or $20\ ^\circ\text{C}$ to $23.3\ ^\circ\text{C}$), relative humidity $50\%$ to $60\%$ (or $55\%$ to $60\%$), and air movement in the living zone $4.6\text{ m/min}$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$, about $0.076$ to $0.127\text{ m/s}$). **Air stratification** (warm air rising, cold air settling) must be kept minimum; for uniform heating, supply warm air near the floor *(PSME Code; Arora 3e, Sec. 16.1-16.2)*.

Outside design conditions are never taken as the all-time historical extreme temperature, because sizing a chiller for a temperature reached once in twenty years wastes capital and causes poor part-load humidity control. Instead, engineers use **0.4%, 1%, or 2% summer exceedance design conditions** (temperatures exceeded only that percentage of hours in a typical year). In the Philippine tropical climate (Manila / Metro Manila), typical summer outdoor design conditions sit near $35\ ^\circ\text{C}$ DB and $27\ ^\circ\text{C}$ WB ($W \approx 19.4\text{ g/kg}$), meaning outdoor air carries heavy moisture and **latent cooling load is often 30% to 50% of the total plant load**.

> [!example] Worked Example 1. Clothing/metabolic units, comfort check, and classroom AC sizing *(Board-format synthesis on ASHRAE 55, PSME Code, and Arora Table 19.1)*
> **(a)** An office worker wears light attire rated at $0.6\text{ clo}$ and works at $1.2\text{ met}$ (body surface area $A_D = 1.8\text{ m}^2$). Find the clothing thermal resistance in $\text{m}^2\cdot\text{K/W}$ and the total metabolic heat rate in W. Verify whether a room air speed of $0.10\text{ m/s}$ satisfies the PSME Code comfort air-movement range.
> **(b)** A classroom holds 40 seated students ($115\text{ W/person}$ total heat at rest), ten $40\text{ W}$ fluorescent tubes with magnetic ballasts (ballast factor $1.25$), and an envelope heat gain of $3.20\text{ kW}$. How many $5.0\text{ kW}$ window air-conditioning units are required?
>
> **Basis:** $1\text{ clo} = 0.155\text{ m}^2\cdot\text{K/W}$; $1\text{ met} = 58.2\text{ W/m}^2$; PSME air movement $4.6$ to $7.6\text{ m/min}$.
>
> **1. Clothing thermal resistance and metabolic rate**
>
> $$R_{cl} = I_{cl} \times 0.155\ \frac{\text{m}^2\cdot\text{K}}{\text{W}\cdot\text{clo}} = (0.6\text{ clo})\left(0.155\ \frac{\text{m}^2\cdot\text{K}}{\text{W}\cdot\text{clo}}\right) = 0.0930\ \text{m}^2\cdot\text{K/W}$$
>
> $$M = (1.2\text{ met})\left(58.2\ \frac{\text{W}}{\text{m}^2\cdot\text{met}}\right)(1.8\ \text{m}^2) = 125.7\text{ W}$$
>
> **2. PSME air-velocity check**
>
> $$V = \left(0.10\ \frac{\text{m}}{\text{s}}\right)\left(60\ \frac{\text{s}}{\text{min}}\right) = 6.0\ \text{m/min} = 6000\ \text{mm/min}$$
>
> Since $4.6 \le 6.0 \le 7.6\text{ m/min}$, the air movement satisfies the PSME Code comfort range.
>
> **3. Classroom cooling load and unit count**
>
> $$Q_{\text{occ}} = (40\text{ persons})(115\text{ W/person}) = 4600\text{ W} = 4.60\text{ kW}$$
>
> $$Q_{\text{lights}} = (10)(40\text{ W})(1.25) = 500\text{ W} = 0.50\text{ kW}$$
>
> $$Q_{\text{total}} = 4.60\text{ kW} + 0.50\text{ kW} + 3.20\text{ kW} = 8.30\text{ kW}$$
>
> $$N_{\text{units}} = \frac{8.30\text{ kW}}{5.0\text{ kW/unit}} = 1.66 \implies 2\text{ units}$$
>
> > [!success] Answer
> > (a) $R_{cl} = 0.0930\text{ m}^2\cdot\text{K/W}$, $M = 125.7\text{ W}$, and $V = 6.0\text{ m/min}$ meets the PSME comfort band. (b) Total load is $8.30\text{ kW}$, which requires **2 units** of $5.0\text{ kW}$ window AC.

## 2. Indoor air quality and ventilation standards

A sealed room kept at $23\ ^\circ\text{C}$ and $50\%\text{ RH}$ quickly becomes stale. Occupants exhale $\text{CO}_2$ and body bioeffluents, while carpets, paint, furniture, and printers emit volatile organic compounds (VOCs) and particulates. **Ventilation** is the controlled introduction of outdoor air (and removal of stale air) to dilute indoor contaminants to safe, odor-free levels. In mechanical engineering practice, outdoor air is both a health requirement and a major cooling load penalty in humid climates.

> [!info] Indoor Air Quality (IAQ) and Sensory Index
> **Acceptable Indoor Air Quality** (ASHRAE Standard 62.1) is air in which there are no known contaminants at harmful concentrations as determined by cognizant authorities and with which a substantial majority ($80\%$ or more) of the people exposed do not express dissatisfaction.
>
> The **sensory index** is a 9-point subjective scale used to assess occupant perception of air purity and odor intensity.
>
> *(ASHRAE Standard 62.1)*

![[ac-load-02-iaq-ventilation-balance.webp|480]]
*Fig. 2. Conditioned-zone IAQ control volume showing ASHRAE 62.1 outdoor air supply, recirculation, steady-state CO2 mass balance, and PSME Code exhaust and natural-ventilation clearances. Basis: ASHRAE Standard 62.1 and PSME Code.*

### 2.1 ASHRAE Standard 62.1 Ventilation Rate Procedure

Modern ventilation sizing separates contaminant sources into two physical parts: **people-related sources** (proportional to occupant count $P_z$) and **building-related sources** (off-gassing from floors, walls, and furnishings, proportional to net occupiable floor area $A_z$). The required breathing-zone outdoor airflow $V_{bz}$ is:

$$V_{bz} = R_p P_z + R_a A_z$$

where $R_p$ is the outdoor airflow rate required per person ($\text{L/(s}\cdot\text{person)}$ or $\text{cfm/person}$), $P_z$ is the zone design population, $R_a$ is the outdoor airflow rate required per unit floor area ($\text{L/(s}\cdot\text{m}^2\text{)}$ or $\text{cfm/ft}^2$), and $A_z$ is the net occupiable floor area ($\text{m}^2$ or $\text{ft}^2$). To account for imperfect mixing between supply diffusers and the breathing zone, the zone outdoor airflow delivered by the air handler is $V_{oz} = V_{bz} / E_z$, where $E_z$ is the zone air distribution effectiveness ($E_z = 1.0$ for ceiling supply of cool air; $E_z = 0.8$ for ceiling supply of warm air that short-circuits above occupants) *(ASHRAE Standard 62.1)*.

| Occupancy Category (ASHRAE 62.1 Table 6-1) | $R_p$ ($\text{cfm/person}$) | $R_p$ ($\text{L/(s}\cdot\text{person)}$) | $R_a$ ($\text{cfm/ft}^2$) | $R_a$ ($\text{L/(s}\cdot\text{m}^2\text{)}$) |
|---|---|---|---|---|
| Office space | $5$ | $2.5$ | $0.06$ | $0.30$ |
| Conference / meeting room | $5$ | $2.5$ | $0.06$ | $0.30$ |
| Lecture classroom | $7.5$ | $3.8$ | $0.06$ | $0.30$ |
| Restaurant dining room | $7.5$ | $3.8$ | $0.18$ | $0.90$ |
| Auditorium seating area | $5$ | $2.5$ | $0.06$ | $0.30$ |

> [!tip] Quick fact
> Older textbook tables (such as Arora Sec. 19.4, p. 627) use a single per-person rule of thumb: **$0.20\text{ cmm/person}$ ($3.3\text{ L/s}\cdot\text{person}$) minimum** for non-smoking offices, **$0.28\text{ cmm/person}$** for typical offices, and **$0.4$ to $0.7\text{ cmm/person}$** where smoking is permitted. Always check whether a problem gives a per-person rate (Arora style) or both $R_p$ and $R_a$ (ASHRAE 62.1 style).

### 2.2 Steady-state $\text{CO}_2$ mass balance and contaminant dilution

Carbon dioxide is not toxic at typical indoor concentrations, but it is a reliable tracer of human bioeffluent buildup. Performing a steady-state mass balance on a well-mixed zone with outdoor airflow $V_o$ (L/s), outdoor concentration $C_o$ (ppm, typically $400\text{ ppm}$), and total indoor $\text{CO}_2$ generation $N = P_z N_p$ (L/s, with $N_p \approx 0.0052\text{ L/s}$ per sedentary adult):

$$C_s = C_o + \frac{N \times 10^6}{V_o}$$

Note the unit conversion between volume fraction and parts per million: **$1\%\text{ by volume} = 10{,}000\text{ ppm}$**, so $0.06\%$ equals $600\text{ ppm}$. Maintaining indoor $\text{CO}_2$ below roughly $1000\text{ ppm}$ (about $600\text{ ppm}$ above outdoor ambient, or $700\text{ ppm}$ differential per ASHRAE 62.1 Appendix C) corresponds to about $7.5\text{ L/(s}\cdot\text{person)}$ ($15\text{ cfm/person}$) of outdoor air.

For industrial spaces releasing volatile solvents or hazardous vapors with a known **Threshold Limit Value (TLV)**, the required dilution ventilation rate is:

$$Q_{\text{dil}} = \frac{K \cdot G_{\text{vap}} \times 10^6}{\text{TLV}}$$

where $G_{\text{vap}}$ is the volumetric vapor generation rate (from liquid evaporation rate, specific gravity, and molecular weight via the ideal gas molar volume $24.45\text{ L/mol}$ at $25\ ^\circ\text{C}$, $1\text{ atm}$ or $387\text{ ft}^3/\text{lbmol}$ at $70\ ^\circ\text{F}$) and $K$ is a mixing safety factor (typically $3$ to $10$). When multiple additive contaminants are present, industrial hygiene applies the **mixture rule**: $\sum (C_i / \text{TLV}_i) \le 1.0$.

### 2.3 PSME Code natural ventilation, exhaust clearances, and machinery room rules

Philippine board examinations test specific statutory clearances from the PSME Code and National Building Code:

| Requirement | PSME Code / ASHRAE 15 Minimum | Basis / Notes |
|---|---|---|
| Natural ventilation (exterior wall) | $\ge 4\%$ of net occupied floor area | Permanent openable wall area |
| Natural ventilation (interior room) | $\ge 8\%$ of interior room floor area | Opening to adjoining naturally ventilated room |
| Mechanical exhaust discharge clearance | $\ge 20\text{ ft}$ ($6.0\text{ m}$) | From any property line or building opening |
| Window-type AC exhaust height | $\ge 2.10\text{ m}$ above floor/grade | When discharging into corridors, hallways, or sidewalks |
| Permanent gravity ventilation opening | $\ge 2\text{ ft}^2$ net free area | Direct or ducted to outdoors |
| Refrigeration machinery room exhaust | $Q = 100\sqrt{G_{\text{lb}}}\text{ cfm}$ ($0.07\sqrt{G_{\text{kg}}}\text{ m}^3/\text{s}$) | $G$ = refrigerant charge in largest system |
| Machinery room gravity free aperture | $A_{\text{free}} = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$ | Example: $G = 9\text{ kg} \implies 0.414\text{ m}^2$ |

> [!example] Worked Example 2. ASHRAE 62.1 ventilation, $\text{CO}_2$ balance, and PSME openings *(Board-format example on ASHRAE 62.1 and PSME Code)*
> A single-zone AC unit serves an interior $2000\text{ ft}^2$ ($185.81\text{ m}^2$) conference room designed for 100 people ($E_z = 1.0$).
> **(a)** Determine the required outdoor air rate $V_{bz}$ in cfm and L/s using ASHRAE 62.1 ($R_p = 5\text{ cfm/person}$, $R_a = 0.06\text{ cfm/ft}^2$).
> **(b)** If each seated occupant generates $N_p = 0.0052\text{ L/s}$ of $\text{CO}_2$ and outdoor air is at $400\text{ ppm}$, find the steady-state indoor $\text{CO}_2$ concentration in ppm.
> **(c)** If the room were instead naturally ventilated via an exterior wall or via an adjoining room, what are the minimum PSME Code opening areas?
>
> **Basis:** ASHRAE 62.1 Table 6-1; $1\text{ cfm} = 0.47195\text{ L/s}$; PSME natural ventilation ratios ($4\%$ exterior, $8\%$ interior).
>
> **1. ASHRAE 62.1 breathing-zone outdoor air rate**
>
> $$V_{bz} = R_p P_z + R_a A_z = (5\text{ cfm/person})(100\text{ persons}) + (0.06\text{ cfm/ft}^2)(2000\text{ ft}^2)$$
>
> $$V_{bz} = 500\text{ cfm} + 120\text{ cfm} = 620\text{ cfm}$$
>
> $$V_{bz,\text{SI}} = (620\text{ cfm})\left(0.47195\ \frac{\text{L/s}}{\text{cfm}}\right) = 292.6\text{ L/s}$$
>
> **2. Steady-state $\text{CO}_2$ concentration**
>
> $$N = P_z N_p = (100\text{ persons})(0.0052\text{ L/(s}\cdot\text{person)}) = 0.520\text{ L/s}$$
>
> $$C_s = C_o + \frac{N \times 10^6}{V_o} = 400\text{ ppm} + \frac{(0.520\text{ L/s})(10^6)}{292.6\text{ L/s}} = 400 + 1777 = 2177\text{ ppm}$$
>
> *(Note: High-density conference rooms at the code minimum often exceed $1000\text{ ppm}$ $\text{CO}_2$ at full capacity, which is why demand-controlled ventilation sensors are common.)*
>
> **3. PSME Code natural ventilation minimum opening areas**
>
> $$A_{\text{ext,min}} = 0.04\,A_z = 0.04(185.81\text{ m}^2) = 7.43\text{ m}^2$$
>
> $$A_{\text{int,min}} = 0.08\,A_z = 0.08(185.81\text{ m}^2) = 14.86\text{ m}^2$$
>
> > [!success] Answer
> > (a) $V_{bz} = 620\text{ cfm}$ ($292.6\text{ L/s}$). (b) $C_s = 2177\text{ ppm}$ ($0.218\%$ by volume). (c) $7.43\text{ m}^2$ (exterior wall) or $14.86\text{ m}^2$ (interior adjoining opening).

## 3. Cooling load fundamentals: heat gain, thermal storage, and load categories

A common mistake in HVAC engineering is treating heat entering a room as immediately equal to the cooling required by the air conditioner. Physically, heat enters a room by two mechanisms: **convection** (which warms the room air immediately) and **thermal radiation** (sunlight through glass, radiant output from lights, warm walls, and occupants). Room air is nearly transparent to thermal radiation. Radiant energy first strikes the floor slab, interior walls, and furniture and raises their surface temperatures. Only later do those warmed solid surfaces convect heat back into the room air.

Because concrete slabs and masonry walls have large thermal mass ($\rho c V$), they absorb peak midday radiation and release it hours later. This produces two effects: **time lag** (the room cooling peak occurs 1 to 3 hours after the solar heat-gain peak) and **peak damping** (the peak cooling load is smaller than the peak instantaneous heat gain).

> [!info] The four distinct load rates
> 1. **Space heat gain:** The instantaneous rate (W or Btu/h) at which heat enters a conditioned space from external sources or is released inside it from internal sources at a given moment.
> 2. **Space cooling load:** The rate (W or Btu/h) at which heat must be removed from the space air to maintain the design dry-bulb temperature and humidity. It equals the convective heat gain plus the delayed release of previously stored radiative gain.
> 3. **Heat extraction rate:** The actual rate (W or Btu/h) at which the cooling equipment removes heat from the space. It equals the space cooling load only when room temperature stays strictly constant.
> 4. **Cooling coil load (Grand Total Heat, GTH):** The total rate (W or Btu/h) of heat removal by chilled water or refrigerant at the cooling coil. It equals the space cooling load plus outdoor ventilation air load, fan heat, duct heat gain, and piping/pump gains.
>
> *(ASHRAE Handbook - Fundamentals; Arora 3e, Sec. 19.1 and 19.5, pp. 621-629)*

![[ac-load-03-heat-gain-vs-cooling-load.webp|480]]
*Fig. 3. (a) Relationship among space heat gain, convective/radiative split, space cooling load, and cooling coil load; (b) diurnal thermal mass lag and peak attenuation between instantaneous heat gain and actual space cooling load. Basis: ASHRAE Fundamentals and Arora 3e Sec. 18.3, 19.1.*

> [!tip] Quick fact
> **Latent heat gains have zero thermal storage lag.** Moisture from occupants, infiltration, and appliances mixes directly with room air and becomes an immediate latent cooling load. Only sensible radiative gains are delayed by building thermal mass *(ASHRAE Fundamentals)*.

Every cooling load calculation organizes heat sources into four groups and splits each into **sensible** (changes dry-bulb temperature) and **latent** (changes humidity ratio) components *(Arora 3e, Sec. 19.1, p. 622)*:

| Load Category | Sources | Sensible? | Latent? | Where Assigned |
|---|---|---|---|---|
| **External** | Sunlit walls, roof, glass solar radiation, glass conduction, partitions, floors | Yes | No (except minor vapor diffusion) | Room Sensible Heat (RSH) |
| **Internal** | Occupants, lights, electric motors, office equipment, cooking appliances | Yes | Yes (people, cooking, steam) | RSH and RLH |
| **Infiltration** | Outdoor air leaking through cracks, doors, stack and wind pressure | Yes | Yes | RSH and RLH |
| **System / Outdoor Air** | Mechanical ventilation outdoor air, supply/return fan heat, duct heat gain and leakage, pump heat | Yes | Yes (OA and duct leakage) | Split between ERSH/ERLH and Coil (GTH) |

## 4. External cooling loads: envelope conduction and solar fenestration

In [[Conduction, Convection, Radiation and Heat Exchangers]], heat transfer through a composite wall under steady conditions was written as $Q = U A (t_o - t_i)$. For a sunlit summer wall or roof, that steady-state equation fails for two reasons: (1) intense solar radiation heats the outer surface far above the outdoor air temperature $t_o$, and (2) both solar radiation and $t_o$ cycle over 24 hours, so the wall stores and releases heat periodically *(Arora 3e, Sec. 18.3, pp. 581-582)*.

### 4.1 Sol-air temperature and the CLTD / ETD method

To combine outdoor air convection and absorbed solar radiation into a single equivalent outdoor temperature, Mackey and Wright introduced the **sol-air temperature** *(Arora 3e, Sec. 18.3.1, p. 582)*:

> [!info] Sol-air temperature ($t_e$)
> The **sol-air temperature** is the hypothetical outdoor air temperature that, in the absence of all radiation exchanges, would produce the same rate of heat entry into the exterior surface as the actual combination of incident solar radiation, long-wave sky radiation, and convective air exchange:
> $$t_e = t_o + \frac{\alpha I_t}{h_o} - \frac{\varepsilon \Delta R}{h_o}$$
> where $t_o$ is outdoor dry-bulb temperature ($^\circ\text{C}$), $\alpha$ is exterior surface solar absorptivity ($0.45$ light to $0.90$ dark), $I_t$ is total incident solar radiation ($\text{W/m}^2$), $h_o$ is outside surface film coefficient (typically $22.7$ to $23\text{ W/(m}^2\cdot\text{K)}$ in summer), and $\varepsilon \Delta R / h_o$ is the long-wave sky radiation correction ($0\ ^\circ\text{C}$ for vertical walls; about $3.9\ ^\circ\text{C}$ or $7\ ^\circ\text{F}$ for horizontal roofs facing the open sky).
>
> *(Arora 3e, Sec. 18.3.1, p. 582; ASHRAE Fundamentals)*

Solving the unsteady one-dimensional heat diffusion equation $\partial t / \partial \tau = \alpha_{\text{diff}} \partial^2 t / \partial x^2$ across every wall layer by hand is impractical in routine design. ASHRAE and Arora combine the periodic sol-air wave, thermal diffusivity, time lag, and decrement factor into a tabulated **Cooling Load Temperature Difference (CLTD)**, also called **Equivalent Temperature Differential (ETD)** in Arora Sec. 18.5:

$$Q_{\text{opaque}} = U A \cdot \text{CLTD}_{\text{corr}}$$

Because standard CLTD tables are compiled for a fixed base condition (indoor $t_i = 25.5\ ^\circ\text{C}$ [$78\ ^\circ\text{F}$], outdoor mean daily temperature $t_{om} = 29.4\ ^\circ\text{C}$ [$85\ ^\circ\text{F}$], where $t_{om} = t_o - \text{DR}/2$ and $\text{DR}$ is the daily temperature range), the tabulated CLTD is corrected for actual design temperatures *(ASHRAE CLTD/CLF Method)*:

$$\text{CLTD}_{\text{corr}} = \text{CLTD}_{\text{table}} + (25.5 - t_i) + (t_{om} - 29.4) \qquad (\text{SI, } ^\circ\text{C})$$

$$\text{CLTD}_{\text{corr}} = \text{CLTD}_{\text{table}} + (78 - t_i) + (t_{om} - 85) \qquad (\text{IP, } ^\circ\text{F})$$

> [!info] Thermal bridge
> A **thermal bridge** is a localized area of a building envelope (such as an uninsulated steel beam, concrete column, or window mullion) that has a significantly higher thermal conductivity and heat-transfer rate than the surrounding insulated enclosure, creating a parallel low-resistance heat path and potential indoor condensation spot.
>
> *(ASHRAE Fundamentals)*

For interior partitions separating a conditioned space from an unconditioned adjacent space (such as a hallway or storage room), solar radiation is absent and steady-state conduction applies: $Q_{\text{part}} = U A (t_{\text{adj}} - t_i)$, where $t_{\text{adj}}$ is often estimated as $t_o - 2.5\ ^\circ\text{C}$ to $t_o - 5\ ^\circ\text{C}$ when unventilated *(Arora 3e, p. 634)*.

![[ac-load-04-envelope-solar-fenestration.webp|480]]
*Fig. 4. (a) Opaque composite wall under periodic solar radiation and outdoor convection using sol-air temperature and CLTD; (b) glazed fenestration energy balance splitting incident solar radiation into reflected, transmitted, and absorbed fractions plus air-to-air conduction. Basis: Arora 3e Fig. 17.13 (p. 548) and Fig. 18.5 (p. 582).*

### 4.2 Solar and conductive heat gain through fenestration

> [!info] Fenestration
> **Fenestration** refers to any glazed aperture in a building envelope, including the glazing material (glass or plastic), framing, mullions, dividers, and any internal or external shading devices.
>
> *(ASHRAE Fundamentals)*

Unlike an opaque wall, glass transmits short-wave solar radiation directly into the room at the speed of light. When solar radiation $I_t$ strikes a pane of glass, energy conservation gives $\tau + \rho + \alpha = 1$ (transmissivity + reflectivity + absorptivity). The absorbed fraction warms the glass pane, which then rejects an inward fraction $N_i = h_i / (h_i + h_o)$ to the room *(Arora 3e, Sec. 17.7, pp. 547-549)*. Simultaneously, heat conducts across the glass whenever $t_o > t_i$.

In the CLTD/SCL/CLF method, total cooling load through fenestration is the sum of **solar cooling load** and **conductive cooling load**:

$$Q_{\text{glass}} = A(\text{SHGF} \cdot \text{SC} \cdot \text{CLF}) + U A (t_o - t_i)$$

- **$\text{SHGF}$** ($\text{W/m}^2$ or $\text{Btu/(h}\cdot\text{ft}^2\text{)}$): Maximum Solar Heat Gain Factor for single-pane 3 mm clear reference glass at the building's latitude, month, and window orientation.
- **$\text{SC}$** (dimensionless): **Shading Coefficient**, the ratio of solar heat gain through the actual glazing/shading assembly to that through 3 mm clear reference glass ($\text{SC} = 1.0$ for clear single glass; $0.45$ to $0.65$ for tinted/reflective glass or Venetian blinds). Modern standards also use the **Solar Heat Gain Coefficient ($\text{SHGC}$)**, related by $\text{SHGC} \approx 0.87\,\text{SC}$.
- **$\text{CLF}$** (dimensionless, $0 < \text{CLF} \le 1$): **Cooling Load Factor**, which accounts for the storage of transmitted solar radiation in the room's floor and walls.

> [!tip] Quick fact
> **West-facing glass drives late-afternoon cooling peaks.** Direct solar radiation through west windows peaks between 3:00 p.m. and 5:00 p.m., coinciding with peak outdoor dry-bulb temperature and the delayed roof conduction wave *(Arora 3e, Sec. 19.1, p. 621)*.

> [!example] Worked Example 3. Sol-air temperature, CLTD wall conduction, and west fenestration load *(Board-format synthesis on Arora 3e Ch. 17-18 and ASHRAE CLTD/CLF)*
> A Manila office ($t_i = 24.0\ ^\circ\text{C}$, $t_o = 35.0\ ^\circ\text{C}$, daily range $\text{DR} = 9.0\ ^\circ\text{C}$) has a dark west-facing composite wall ($A_{\text{wall}} = 48.0\text{ m}^2$, $\alpha = 0.85$) made of $100\text{ mm}$ brick ($k = 1.32\text{ W/(m}\cdot\text{K)}$), $200\text{ mm}$ concrete block ($k = 1.73\text{ W/(m}\cdot\text{K)}$), and $12.5\text{ mm}$ interior plaster ($k = 8.65\text{ W/(m}\cdot\text{K)}$), with $h_o = 23\text{ W/(m}^2\cdot\text{K)}$ and $h_i = 7\text{ W/(m}^2\cdot\text{K)}$. At 4:00 p.m., incident solar radiation on the west wall is $I_t = 600\text{ W/m}^2$ and the base wall $\text{CLTD} = 14.0\ ^\circ\text{C}$. The wall also holds $16.0\text{ m}^2$ of double-glazed tinted glass ($U_g = 3.2\text{ W/(m}^2\cdot\text{K)}$, $\text{SC} = 0.55$, $\text{SHGF} = 680\text{ W/m}^2$, $\text{CLF} = 0.82$).
> Find: (a) the west-wall sol-air temperature, (b) the wall cooling load, and (c) the total window cooling load.
>
> **Basis:** Vertical wall long-wave sky term $\varepsilon \Delta R / h_o = 0$; ASHRAE SI CLTD correction.
>
> **1. Sol-air temperature of the west wall**
>
> $$t_e = t_o + \frac{\alpha I_t}{h_o} = 35.0\ ^\circ\text{C} + \frac{(0.85)(600\text{ W/m}^2)}{23\text{ W/(m}^2\cdot\text{K)}} = 35.0 + 22.17 = 57.17\ ^\circ\text{C}$$
>
> **2. Overall heat transfer coefficient $U$ and corrected CLTD of the wall**
>
> $$R_{\text{wall}} = \frac{1}{23} + \frac{0.10}{1.32} + \frac{0.20}{1.73} + \frac{0.0125}{8.65} + \frac{1}{7} = 0.0435 + 0.0758 + 0.1156 + 0.0014 + 0.1429 = 0.3791\ \text{m}^2\cdot\text{K/W}$$
>
> $$U_{\text{wall}} = \frac{1}{0.3791\ \text{m}^2\cdot\text{K/W}} = 2.638\ \text{W/(m}^2\cdot\text{K)}$$
>
> $$t_{om} = t_o - \frac{\text{DR}}{2} = 35.0 - \frac{9.0}{2} = 30.50\ ^\circ\text{C}$$
>
> $$\text{CLTD}_{\text{corr}} = 14.0 + (25.5 - 24.0) + (30.50 - 29.4) = 14.0 + 1.5 + 1.1 = 16.60\ ^\circ\text{C}$$
>
> $$Q_{\text{wall}} = U_{\text{wall}} A_{\text{wall}} \text{CLTD}_{\text{corr}} = (2.638\text{ W/(m}^2\cdot\text{K)})(48.0\text{ m}^2)(16.60\text{ K}) = 2102\text{ W} = 2.102\text{ kW}$$
>
> **3. West fenestration solar and conductive cooling load**
>
> $$Q_{\text{solar,glass}} = A_g (\text{SHGF} \cdot \text{SC} \cdot \text{CLF}) = (16.0\text{ m}^2)(680\text{ W/m}^2)(0.55)(0.82) = 4907\text{ W}$$
>
> $$Q_{\text{cond,glass}} = U_g A_g (t_o - t_i) = (3.2\text{ W/(m}^2\cdot\text{K)})(16.0\text{ m}^2)(35.0 - 24.0\text{ K}) = 563\text{ W}$$
>
> $$Q_{\text{glass}} = 4907\text{ W} + 563\text{ W} = 5470\text{ W} = 5.470\text{ kW}$$
>
> > [!success] Answer
> > (a) $t_e = 57.17\ ^\circ\text{C}$. (b) $Q_{\text{wall}} = 2.102\text{ kW}$. (c) $Q_{\text{glass}} = 5.470\text{ kW}$ (note that $16\text{ m}^2$ of glass delivers 2.6 times the cooling load of $48\text{ m}^2$ of masonry wall).

## 5. Internal, infiltration, ventilation, and system heat gains

In high-density commercial buildings (offices, classrooms, theaters, factories), internal sources and outdoor air often dwarf wall conduction.

### 5.1 Occupants, lighting, and electric motors

**Occupants.** Every person releases both sensible heat (convection and radiation from skin/clothing) and latent heat (evaporation of sweat and respiration). As room temperature rises or physical exertion increases, the body shifts a larger share into latent heat *(Arora 3e, Sec. 19.2.1, Table 19.1, p. 622)*:

| Activity Level (Arora Table 19.1) | Total Metabolic Rate (W) | At $24\ ^\circ\text{C}$ DB: Sensible (W) | At $24\ ^\circ\text{C}$ DB: Latent (W) | At $26\ ^\circ\text{C}$ DB: Sensible (W) | At $26\ ^\circ\text{C}$ DB: Latent (W) |
|---|---|---|---|---|---|
| Seated at rest (theater, classroom) | 115 | 75 | 40 | 65 | 50 |
| Office work (moderately active) | 140 | 80 | 60 | 70 | 70 |
| Standing / light retail | 150 | 82 | 68 | 72 | 78 |
| Eating in restaurant (includes food) | 160 | 85 | 75 | 75 | 85 |
| Light factory work | 235 | 100 | 135 | 80 | 155 |
| Dancing | 265 | 105 | 160 | 90 | 175 |

**Lighting.** All electrical power drawn by indoor fixtures eventually degrades into sensible heat inside the room:

$$Q_{\text{lights}} = W_{\text{lamp}} \cdot F_{ul} \cdot F_{sa} \cdot \text{CLF}$$

where $W_{\text{lamp}}$ is installed lamp wattage, $F_{ul}$ is the lighting use factor (fraction of fixtures on at peak, typically $1.0$), and $F_{sa}$ is the **special allowance (ballast) factor**: $1.00$ for incandescent or LED fixtures rated at input watts, and **$1.20$ (ASHRAE) to $1.25$ (Arora Sec. 19.2.2, p. 623)** for older magnetic-ballast fluorescent tubes (because the ballast dissipates $20\%$ to $25\%$ extra heat above lamp wattage).

**Electric motors and equipment.** What enters the room depends strictly on whether the motor and its driven machine sit inside or outside the conditioned space *(Arora 3e, Sec. 19.2.3, p. 623; ASHRAE Fundamentals)*:

| Motor and Driven Equipment Location | Space Sensible Heat Gain Equation | Physical Reason |
|---|---|---|
| Both motor and driven load inside space | $Q_m = (P_{\text{shaft}} / \eta_m) F_{um} F_{lm}$ | All electrical input degrades to heat inside the room |
| Motor outside, driven load inside space | $Q_m = P_{\text{shaft}} F_{um} F_{lm}$ | Motor inefficiency stays outside; only shaft work enters |
| Motor inside, driven load outside space | $Q_m = P_{\text{shaft}} \bigl((1 - \eta_m)/\eta_m\bigr) F_{um} F_{lm}$ | Shaft work leaves the room; only motor heat loss remains |

Replacing an older motor of efficiency $\eta_1$ with a high-efficiency motor of efficiency $\eta_2$ driving the same shaft load $P_{\text{shaft}}$ inside a conditioned space reduces both electrical input and space sensible cooling load by:

$$\Delta Q_m = P_{\text{shaft}} \left(\frac{1}{\eta_1} - \frac{1}{\eta_2}\right)$$

### 5.2 Infiltration and outdoor ventilation air loads

**Infiltration** is uncontrolled leakage of outdoor air through window/door cracks and door openings driven by **stack effect** (density difference between warm and cool air columns, causing infiltration at the top in summer and at the bottom in winter), **wind pressure** ($\Delta p = 0.00047\,C^2$ in $\text{cm H}_2\text{O}$ for wind speed $C$ in km/h), and door traffic *(Arora 3e, Sec. 18.6, pp. 606-607)*. Three estimation methods are tested:

1. **Crack method:** $\dot{V}_{\text{inf}} = (\text{total crack length } L) \times (\text{leakage per unit length from wind-pressure table})$.
2. **Air-change method:** $\dot{V}_{\text{inf}} = (\text{ACH} \times V_{\text{room}}) / 3600$ (in $\text{m}^3/\text{s}$; or $\text{ACH} \times V_{\text{ft}^3} / 60$ in cfm).
3. **Blower-door power law:** $Q = C (\Delta P)^n$, where $C$ is the flow coefficient, $\Delta P$ is pressure differential (Pa), and $n \approx 0.65$ is the flow exponent; $\text{ACH} = 60\,Q_{\text{cfm}} / V_{\text{ft}^3}$.

Once the outdoor air or infiltration volume flow rate is known, its sensible and latent heat loads follow directly from standard air properties ($\rho \approx 1.20\text{ kg/m}^3$, $c_p \approx 1.006\text{ kJ/(kg}\cdot\text{K)}$, $h_{fg} \approx 2501\text{ kJ/kg}$):

$$Q_s = \dot{m}_a c_p (t_o - t_i) = 1.21\,\dot{V}_{\text{m}^3/\text{s}}(t_o - t_i) \text{ kW} \approx 0.0204\,(\text{cmm})(t_o - t_i) \text{ kW} \qquad \text{(IP: } 1.08\,\text{cfm}\,\Delta t\text{ Btu/h)}$$

$$Q_L = \dot{m}_a h_{fg} (W_o - W_i) = 3000\,\dot{V}_{\text{m}^3/\text{s}}(W_o - W_i) \text{ kW} \approx 50\,(\text{cmm})(W_o - W_i) \text{ kW} \qquad \text{(IP: } 4840\,\text{cfm}\,\Delta W\text{ Btu/h)}$$

*(Arora 3e uses $20.4\text{ W/(cmm}\cdot\text{K)}$ and $50{,}000\text{ W/cmm}$ in Table 19.5, pp. 634-635, which correspond to $\rho = 1.2\text{ kg/m}^3$ and $c_p = 1.02\text{ kJ/(kg}\cdot\text{K)}$ for moist air.)*

### 5.3 System heat gains: fan placement, duct gains, and safety factor

Air-handling components add heat that must be booked in the correct place *(Arora 3e, Sec. 19.3, pp. 625-627)*:

- **Draw-through supply fan** (fan downstream of the cooling coil, most common): Fan shaft heat warms the cold supply air *after* the coil, so it **adds directly to Room Sensible Heat (RSH)** (typically estimated initially as $5\%$ of RSH).
- **Blow-through supply fan** (fan upstream of the cooling coil): Fan heat enters *before* the coil, so it **adds only to the Cooling Coil Load (GTH)** and does not reduce supply air cooling capacity in the room.
- **Supply duct heat gain and leakage** (outside conditioned space): Adds to RSH (and RLH for leakage); typically $0.5\%$ to $5\%$ of RSH if insulated.
- **Return duct heat gain, return air in-leakage, and chilled-water pump heat:** All occur *after* the room, so they add to **GTH (coil load)** only.
- **Safety factor:** Arora recommends adding $5\%$ to both RSH and RLH to cover estimation uncertainty *(Arora 3e, Sec. 19.3.5, p. 627)*.

![[ac-load-07-draw-vs-blow-through.webp|480]]
*Fig. 5. (a) Draw-through vs. blow-through fan placement showing whether fan heat adds to RSH or only to GTH; (b) the three electric motor placement cases governing sensible heat gain to the conditioned space. Basis: Arora 3e Sec. 19.2.3 and 19.3.2.*

> [!example] Worked Example 4. Internal gains, motor efficiency upgrade, and infiltration *(Board-format synthesis on Arora 3e Sec. 18.6, 19.2 and ASHRAE)*
> **(a)** An office at $24\ ^\circ\text{C}$ DB contains 60 office workers (Arora Table 19.1: $80\text{ W}$ sensible, $60\text{ W}$ latent per person) and $6000\text{ W}$ of fluorescent lamps with magnetic ballasts ($F_{sa} = 1.25$). Find the sensible and latent internal heat gains from people and lights.
> **(b)** Inside a conditioned plant room, a worn $75\text{ hp}$ electric motor operating at full load with $91.0\%$ efficiency is replaced by a high-efficiency $75\text{ hp}$ motor with $95.4\%$ efficiency. Calculate the reduction in space sensible heat gain in kW.
> **(c)** A single-room building ($40\text{ ft} \times 50\text{ ft} \times 8\text{ ft}$) has a blower-door leakage curve $Q = C(\Delta P)^n$ with $C = 110.2\text{ cfm/Pa}^n$ and $n = 0.65$. At a natural driving pressure of $\Delta P = 5.6\text{ Pa}$, find the infiltration rate in cfm and in air changes per hour (ACH).
>
> **Basis:** $1\text{ hp} = 0.7457\text{ kW}$; motor and driven load inside conditioned space.
>
> **1. Occupants and fluorescent lighting**
>
> $$Q_{\text{lights}} = (6000\text{ W})(1.25) = 7500\text{ W} = 7.50\text{ kW} \text{ (sensible)}$$
>
> $$Q_{\text{occ},s} = (60\text{ persons})(80\text{ W/person}) = 4800\text{ W} = 4.80\text{ kW}$$
>
> $$Q_{\text{occ},L} = (60\text{ persons})(60\text{ W/person}) = 3600\text{ W} = 3.60\text{ kW}$$
>
> **2. Motor efficiency upgrade heat-gain reduction**
>
> $$P_{\text{shaft}} = (75\text{ hp})(0.7457\text{ kW/hp}) = 55.928\text{ kW}$$
>
> $$\Delta Q_m = P_{\text{shaft}}\left(\frac{1}{\eta_1} - \frac{1}{\eta_2}\right) = (55.928\text{ kW})\left(\frac{1}{0.910} - \frac{1}{0.954}\right) = 61.459 - 58.624 = 2.835\text{ kW}$$
>
> **3. Blower-door infiltration and ACH**
>
> $$Q_{\text{inf}} = C(\Delta P)^n = (110.2)(5.6)^{0.65} = (110.2)(3.0644) = 337.7\text{ cfm}$$
>
> $$V_{\text{room}} = (40\text{ ft})(50\text{ ft})(8\text{ ft}) = 16{,}000\text{ ft}^3$$
>
> $$\text{ACH} = \frac{60\,Q_{\text{inf}}}{V_{\text{room}}} = \frac{(60\text{ min/h})(337.7\text{ ft}^3/\text{min})}{16{,}000\text{ ft}^3} = 1.27\text{ h}^{-1}$$
>
> > [!success] Answer
> > (a) Sensible: $7.50 + 4.80 = 12.30\text{ kW}$; Latent: $3.60\text{ kW}$. (b) Heat-gain reduction $= 2.84\text{ kW}$. (c) $Q_{\text{inf}} = 338\text{ cfm}$ and $\text{ACH} = 1.27\text{ h}^{-1}$.

## 6. Applied load psychrometrics: RSHF, ESHF, GSHF, and coil sizing

In [[Psychrometrics and Air Conditioning Processes]], you saw how a cooling coil with **bypass factor ($\text{BF}$)** and **apparatus dew point ($t_{\text{ADP}}$)** cools mixed air from state 1 to supply state 2. When outdoor ventilation air passes over a real coil with $\text{BF} > 0$, a fraction $\text{BF}$ of the outdoor air passes straight through untouched and acts physically just like room infiltration, while the remaining fraction $(1 - \text{BF})$ contacts the coil surface and is cooled directly *(Arora 3e, Sec. 19.4, pp. 627-628)*.

Splitting the outdoor ventilation load ($\text{OASH}$ and $\text{OALH}$) by $\text{BF}$ produces the **Effective Room Loads** that let you locate the coil's $t_{\text{ADP}}$ directly from the room design point $i$ on the psychrometric chart:

$$\text{ERSH} = \text{RSH} + (\text{OASH})(\text{BF})$$

$$\text{ERLH} = \text{RLH} + (\text{OALH})(\text{BF})$$

$$\text{ESHF} = \frac{\text{ERSH}}{\text{ERSH} + \text{ERLH}} = \frac{\text{ERSH}}{\text{ERTH}}$$

Meanwhile, the total load on the cooling coil (which does not depend on $\text{BF}$) defines the **Grand Sensible Heat Factor (GSHF)**:

$$\text{TSH} = \text{ERSH} + (\text{OASH})(1 - \text{BF}) + Q_{\text{sys,after-room}} = \text{RSH} + \text{OASH} + Q_{\text{sys,after-room}}$$

$$\text{TLH} = \text{ERLH} + (\text{OALH})(1 - \text{BF}) + Q_{\text{lat,after-room}} = \text{RLH} + \text{OALH} + Q_{\text{lat,after-room}}$$

$$\text{GTH} = \text{TSH} + \text{TLH} \qquad \text{GSHF} = \frac{\text{TSH}}{\text{GTH}}$$

![[ac-load-05-ershf-gshf-psychrometric.webp|480]]
*Fig. 6. Psychrometric chart for cooling-load coil selection showing the room line (RSHF: 2 to i), effective room line (ESHF: ADP to i), and coil line (GSHF: 1 to 2 to ADP) with bypass factor geometry. Basis: Arora 3e Fig. 19.2 (p. 636).*

Why is the ESHF line so powerful? On the psychrometric chart, drawing the **ESHF line** from the room state $i$ to the saturation curve locates the required **apparatus dew point ($t_{\text{ADP}}$)** directly, without trial-and-error mixing! Once $t_{\text{ADP}}$ and $\text{BF}$ are known, the required **dehumidified supply airflow** ($\text{cmm}_d$) follows algebraically from either the effective room load or the room sensible load *(Arora 3e, Sec. 19.7, pp. 635-636)*:

$$\text{cmm}_d = \frac{\text{ERSH}}{20.4\,(t_i - t_{\text{ADP}})(1 - \text{BF})} = \frac{\text{RSH}}{20.4\,(t_i - t_s)}$$

where $\text{ERSH}$ and $\text{RSH}$ are in watts (W), temperatures are in $^\circ\text{C}$, and $\text{cmm}_d$ is in $\text{m}^3/\text{min}$. (In kW and $\text{m}^3/\text{s}$, replace $20.4$ with $1.21\text{ kJ/(m}^3\cdot\text{K)}$.)

> [!tip] Quick fact
> **Three SHF lines compared:**
> - **RSHF** ($\text{RSH}/\text{RTH}$): slope from supply state $s$ to room state $i$.
> - **ESHF** ($\text{ERSH}/\text{ERTH}$): slope from saturation point $t_{\text{ADP}}$ to room state $i$. Always slightly steeper (lower value) than RSHF when outdoor air is more humid than room air.
> - **GSHF** ($\text{TSH}/\text{GTH}$): slope from $t_{\text{ADP}}$ through supply state $s$ to coil-entering mixed state $1$.

> [!example] Worked Example 5. Complete office cooling-load estimate and supply airflow *(Arora 3e, Example 19.1, pp. 630-635)*
> A single-story office ($27\text{ m} \times 17\text{ m} \times 4\text{ m}$ high, $V = 1836\text{ m}^3$) holds 100 people and $15{,}000\text{ W}$ of fluorescent lighting ($F_{sa} = 1.25$). Design conditions at peak load (5:00 p.m.): Outdoor $43\ ^\circ\text{C}$ DB, $27\ ^\circ\text{C}$ WB ($W_o = 0.016\text{ kg/kg}$, $h_o = 85.0\text{ kJ/kg}$); Room $25\ ^\circ\text{C}$ DB, $50\%\text{ RH}$ ($W_i = 0.010\text{ kg/kg}$, $h_i = 50.85\text{ kJ/kg}$), so $\Delta t = 18\ ^\circ\text{C}$ and $\Delta W = 0.006\text{ kg/kg}$.
> Ventilation rate is $0.28\text{ cmm/person}$ ($28.0\text{ cmm}$ total), infiltration is $19.8\text{ cmm}$, coil bypass factor is $\text{BF} = 0.15$, safety factor is $5\%$ on RSH and RLH, supply duct gain + leakage + draw-through fan HP total $6.0\%$ of RSH ($0.5\% + 0.5\% + 5.0\%$), and supply duct leakage adds $0.5\%$ to RLH. Using Arora's ETDs, solar gains, and $U$-values[^arora-ex19-u], compute RSH, RLH, ERSH, ERLH, ESHF, GTH (in kW and TR), and the dehumidified supply airflow $\text{cmm}_d$ if $t_{\text{ADP}} = 12.0\ ^\circ\text{C}$.
>
> **Basis:** Arora 3e Table 19.5 constants ($20.4\text{ W/(cmm}\cdot\text{K)}$ sensible; $50{,}000\text{ W/cmm}$ latent); $1\text{ TR} = 3.517\text{ kW}$; exact partition area $105 + 28 = 133\text{ m}^2$[^arora-ex19-part].
>
> **1. Room Sensible Heat (RSH) itemization**
>
> | Component | Calculation | Sensible Load (W) |
> |---|---|---|
> | Glass solar (West, North, South) | $12(492) + 3(91) + 6(32)$ | $6{,}369$ |
> | Exterior walls (W, N, S; $U = 3.5$) | $[96(16.5) + 34(11.3) + 59(17.4)](3.5)$ | $10{,}482$ |
> | Sunlit roof ($459\text{ m}^2$, $U = 2.13$, $\text{ETD} = 29.7$) | $(459)(29.7)(2.13)$ | $29{,}037$ |
> | Doors, glass conduction, partition, floor | $9(18)(0.63) + 21(18)(5.9) + 133(15.5)(1.86) + 459(2.5)(6.05)$ | $13{,}109$ |
> | Infiltration sensible ($19.8\text{ cmm}$) | $(19.8)(18)(20.4)$ | $7{,}271$ |
> | Occupants ($100 \times 75\text{ W}$) + Lights ($15{,}000 \times 1.25$) | $7{,}500 + 18{,}750$ | $26{,}250$ |
> | **Subtotal RSH** | | **$92{,}517$** |
> | Safety factor ($5\%$) | $0.05(92{,}517)$ | $4{,}626$ |
> | Supply duct gain/leakage + fan HP ($6\%$) | $0.06(92{,}517 + 4{,}626)$ | $5{,}829$ |
> | **Total Room Sensible Heat (RSH)** | | **$102{,}972$** |
>
> **2. Room Latent Heat (RLH) itemization**
>
> $$\text{Sub RLH} = (19.8\text{ cmm})(0.006)(50{,}000) + (100)(55\text{ W}) = 5940 + 5500 = 11{,}440\text{ W}$$
>
> $$\text{RLH} = (11{,}440\text{ W})(1.05)(1.005) = 12{,}072\text{ W}$$
>
> **3. Outdoor air breakup ($\text{BF} = 0.15$) and Effective Room Loads**
>
> $$\text{OASH} = (28.0\text{ cmm})(18\ ^\circ\text{C})(20.4) = 10{,}282\text{ W}$$
>
> $$\text{OALH} = (28.0\text{ cmm})(0.006)(50{,}000) = 8{,}400\text{ W}$$
>
> $$\text{ERSH} = 102{,}972 + (10{,}282)(0.15) = 102{,}972 + 1{,}542 = 104{,}514\text{ W}$$
>
> $$\text{ERLH} = 12{,}072 + (8{,}400)(0.15) = 12{,}072 + 1{,}260 = 13{,}332\text{ W}$$
>
> $$\text{ESHF} = \frac{104{,}514}{104{,}514 + 13{,}332} = \frac{104{,}514}{117{,}846} = 0.887$$
>
> **4. Grand Total Heat (GTH) and Refrigeration Capacity**
>
> $$\text{TSH} = 104{,}514 + (10{,}282)(0.85) = 113{,}253\text{ W}$$
>
> $$\text{TLH} = 13{,}332 + (8{,}400)(0.85) = 20{,}472\text{ W}$$
>
> $$\text{GTH} = 113{,}253 + 20{,}472 = 133{,}725\text{ W} = 133.73\text{ kW} = \frac{133.73\text{ kW}}{3.517\text{ kW/TR}} = 38.0\text{ TR}$$
>
> **5. Dehumidified supply airflow and supply temperature ($t_{\text{ADP}} = 12.0\ ^\circ\text{C}$)**
>
> $$\text{cmm}_d = \frac{\text{ERSH}}{20.4\,(t_i - t_{\text{ADP}})(1 - \text{BF})} = \frac{104{,}514\text{ W}}{(20.4)(25.0 - 12.0)(1 - 0.15)} = 463.6\text{ cmm} = 7.73\text{ m}^3/\text{s}$$
>
> $$t_m = \frac{(28.0)(43.0) + (463.6 - 28.0)(25.0)}{463.6} = 26.09\ ^\circ\text{C}$$
>
> $$t_s = t_{\text{ADP}} + \text{BF}(t_m - t_{\text{ADP}}) = 12.0 + 0.15(26.09 - 12.0) = 14.11\ ^\circ\text{C}$$
>
> *(Check: $20.4 \times 463.6 \times (25.0 - 14.11) = 102{,}972\text{ W} = \text{RSH}$ identically.)*
>
> > [!success] Answer
> > $\text{RSH} = 103.0\text{ kW}$, $\text{RLH} = 12.1\text{ kW}$, $\text{ERSH} = 104.5\text{ kW}$, $\text{ERLH} = 13.3\text{ kW}$, $\text{ESHF} = 0.887$, $\text{GTH} = 133.7\text{ kW}$ (**38.0 TR**), and dehumidified supply air $= 463.6\text{ cmm}$ ($7.73\text{ m}^3/\text{s}$) at $14.11\ ^\circ\text{C}$.

## 7. Winter heating load estimation and annual energy metrics

Winter peak heating load estimation is physically simpler than summer cooling load estimation because the worst-case heating demand occurs **just before sunrise on the coldest winter night**, when solar radiation is zero and the building is often unoccupied *(Arora 3e, Sec. 19.6, p. 630)*. Consequently, three conservative rules govern peak winter heating design:

1. **Steady-state transmission:** Ignore thermal lag and CLTD. Every wall, roof, door, and window loses heat by steady conduction: $Q_{\text{trans}} = U A (t_i - t_o)$.
2. **No solar credit:** Take solar heat gain as zero.
3. **No internal gain credit for peak sizing:** Occupants, lights, and equipment are normally omitted when sizing the boiler or furnace so the plant can warm up the unoccupied building on a cold morning *(Arora 3e, p. 630)*.

![[ac-load-06-heating-vs-cooling-load-balance.webp|480]]
*Fig. 7. Physical contrast between transient summer cooling load (all external, solar, internal, and air gains add up) and steady-state winter peak heating load (envelope, slab-edge, and air losses with no solar or internal credit). Basis: Arora 3e Sec. 19.5 and 19.6.*

### 7.1 Slab-on-grade floor edge heat loss

For a concrete floor slab resting directly on the ground, heat loss does not scale with floor area $A$, because the soil beneath the center of the slab warms up and acts as insulation. Instead, almost all heat escapes outward through the **exposed perimeter $P$** of the slab:

$$Q_{\text{slab}} = F_2 P (t_i - t_o)$$

where $P$ is the exposed perimeter length (m or ft) and $F_2$ is the **slab-edge heat-loss coefficient** ($\text{W/(m}\cdot\text{K)}$ or $\text{Btu/(h}\cdot\text{ft}\cdot{}^\circ\text{F)}$), which depends on edge insulation and climate (typically $0.8$ to $1.4\text{ W/(m}\cdot\text{K)}$ or $0.45$ to $0.85\text{ Btu/(h}\cdot\text{ft}\cdot{}^\circ\text{F)}$) *(ASHRAE Fundamentals)*.

### 7.2 Annual energy metrics: Heating Degree-Days and SEER

Peak load sizes the equipment; **annual energy metrics** size the utility bill.

> [!info] Heating Degree-Days ($\text{HDD}$) and Seasonal Energy Efficiency Ratio ($\text{SEER}$)
> - **Heating Degree-Days ($\text{HDD}$):** The cumulative sum over a heating season of $\max(0,\ t_{\text{base}} - t_{\text{avg,day}})$, where $t_{\text{base}} = 18.3\ ^\circ\text{C}$ ($65\ ^\circ\text{F}$). Annual heating fuel energy is estimated by the **Modified Degree-Day Method**:
> $$E_{\text{fuel}} = \frac{Q_{\text{design}}}{\Delta t_{\text{design}}} \cdot \frac{24 \cdot \text{HDD} \cdot C_D}{\eta_{\text{furnace}}}$$
> where $C_D$ is an empirical heating-effect correction factor (typically $0.6$ to $0.8$, or $1.0$ if omitted in a simplified board problem) and $\eta_{\text{furnace}}$ is seasonal furnace efficiency.
> - **SEER and EER:** Cooling efficiency in IP units is expressed as $\text{EER}$ (steady-state) or $\text{SEER}$ (seasonal):
> $$\text{SEER} = \frac{\text{Seasonal Cooling Output (Btu)}}{\text{Seasonal Electrical Input (Wh)}} \quad \left[\frac{\text{Btu}}{\text{Wh}}\right] \qquad \text{COP} = \frac{\text{EER}}{3.412}$$
>
> *(ASHRAE Fundamentals)*

> [!tip] Quick fact
> **Quick unit bridge for efficiency ratings:** $\text{EER} = 3.412 \times \text{COP}$ and $\text{kW/TR} = 3.517 / \text{COP} = 12.0 / \text{EER}$. A unit rated at $\text{SEER} = 13\text{ Btu/Wh}$ draws $P_{\text{elec}} = Q_{\text{Btu/h}} / 13$ watts of electrical power.

> [!example] Worked Example 6. Winter heating load, slab-edge loss, degree-day fuel cost, and SEER operating cost *(Board-format synthesis on Arora 3e Sec. 19.6 and ASHRAE)*
> **(a)** A single-story office ($15\text{ m} \times 10\text{ m} \times 3.2\text{ m}$ high, $V = 480\text{ m}^3$) is heated to $21\ ^\circ\text{C}$ when outdoor design temperature is $-5\ ^\circ\text{C}$. Envelope data: net walls $128\text{ m}^2$ ($U = 0.45\text{ W/(m}^2\cdot\text{K)}$), windows $32\text{ m}^2$ ($U = 2.40\text{ W/(m}^2\cdot\text{K)}$), roof $150\text{ m}^2$ ($U = 0.30\text{ W/(m}^2\cdot\text{K)}$), concrete slab exposed perimeter $P = 50\text{ m}$ ($F_2 = 0.95\text{ W/(m}\cdot\text{K)}$), and infiltration $0.60\text{ ACH}$. Find the peak winter heating load in kW.
> **(b)** A building has a design heating load of $200{,}000\text{ Btu/h}$ at $\Delta t_d = 70\ ^\circ\text{F}$ in a city with $4772\ {}^\circ\text{F}\cdot\text{days}$ per heating season. Using $C_D = 0.77$, furnace efficiency $\eta_f = 0.80$, fuel oil heating value $140{,}000\text{ Btu/gal}$, and fuel price $\text{USD } 3.50/\text{gal}$, estimate the seasonal heating fuel cost.
> **(c)** A window AC unit rated at $\text{SEER} = 13\text{ Btu/Wh}$ handles an $8000\text{ Btu/h}$ cooling load for $8\text{ h/day}$, $140\text{ days/yr}$. Find its annual electricity consumption (kWh/yr) and hourly operating cost at $\text{USD } 0.24/\text{kWh}$.
>
> **Basis:** Steady-state winter peak (no solar/internal credit); $\rho_a = 1.20\text{ kg/m}^3$, $c_p = 1006\text{ J/(kg}\cdot\text{K)}$.
>
> **1. Peak winter heating load**
>
> $$\Delta t = t_i - t_o = 21 - (-5) = 26\text{ K}$$
>
> $$Q_{\text{walls}} = (0.45)(128)(26) = 1497.6\text{ W}$$
>
> $$Q_{\text{glass}} = (2.40)(32)(26) = 1996.8\text{ W}$$
>
> $$Q_{\text{roof}} = (0.30)(150)(26) = 1170.0\text{ W}$$
>
> $$Q_{\text{slab}} = F_2 P \Delta t = (0.95\text{ W/(m}\cdot\text{K)})(50\text{ m})(26\text{ K}) = 1235.0\text{ W}$$
>
> $$\dot{V}_{\text{inf}} = \frac{(0.60\text{ h}^{-1})(480\text{ m}^3)}{3600\text{ s/h}} = 0.0800\text{ m}^3/\text{s}$$
>
> $$Q_{\text{inf}} = (1.20\text{ kg/m}^3)(1006\text{ J/(kg}\cdot\text{K)})(0.0800\text{ m}^3/\text{s})(26\text{ K}) = 2511.0\text{ W}$$
>
> $$Q_{\text{heat,total}} = 1497.6 + 1996.8 + 1170.0 + 1235.0 + 2511.0 = 8410.4\text{ W} = 8.41\text{ kW}$$
>
> **2. Degree-day seasonal heating fuel cost**
>
> $$E_{\text{fuel}} = \left(\frac{200{,}000\text{ Btu/h}}{70\ ^\circ\text{F}}\right) \frac{(24\text{ h/day})(4772\ {}^\circ\text{F}\cdot\text{day})(0.77)}{0.80} = 3.1495 \times 10^8\text{ Btu}$$
>
> $$V_{\text{oil}} = \frac{3.1495 \times 10^8\text{ Btu}}{140{,}000\text{ Btu/gal}} = 2249.7\text{ gal}$$
>
> $$\text{Cost} = (2249.7\text{ gal})(\text{USD } 3.50/\text{gal}) = \text{USD } 7873.80$$
>
> **3. SEER-13 annual cooling electricity and hourly cost**
>
> $$P_{\text{elec}} = \frac{8000\text{ Btu/h}}{13\text{ Btu/Wh}} = 615.4\text{ W} = 0.6154\text{ kW}$$
>
> $$E_{\text{annual}} = (0.6154\text{ kW})(8\text{ h/day})(140\text{ days/yr}) = 689.2\text{ kWh/yr}$$
>
> $$\text{Cost/h} = (0.6154\text{ kW})(\text{USD } 0.24/\text{kWh}) = \text{USD } 0.148/\text{h}$$
>
> > [!success] Answer
> > (a) Peak heating load $= 8.41\text{ kW}$. (b) Seasonal fuel cost $= \text{USD } 7874$ ($2250\text{ gal}$). (c) Annual electricity $= 689.2\text{ kWh/yr}$; hourly cost $= \text{USD } 0.15/\text{h}$.

## 8. Self-checks

> [!question]- 1. Why can two rooms at the exact same dry-bulb temperature ($25\ ^\circ\text{C}$) produce completely different thermal comfort votes?
> > [!success]- Answer
> > Human thermal balance depends on six variables, not dry-bulb temperature alone. Higher humidity reduces sweat evaporation, higher mean radiant temperature (e.g., sitting beside a sunlit window) increases radiant heat gain, lower air velocity reduces convective cooling, and higher metabolic activity or heavier clothing increases the body's required heat rejection.

> [!question]- 2. Why is the space cooling load at 2:00 p.m. usually smaller than the instantaneous space heat gain at 2:00 p.m.?
> > [!success]- Answer
> > A large fraction of solar radiation, lighting, and occupant heat enters as thermal radiation, which passes through room air without warming it directly. Interior walls, floors, and furniture absorb and store this radiant energy, then release it to the room air by convection 1 to 3 hours later. That thermal storage lags and damps the peak.

> [!question]- 3. Does latent heat gain from occupants experience the same thermal storage time lag as solar radiation through glass?
> > [!success]- Answer
> > No. Water vapor released by respiration and sweating mixes directly with the room air and creates an immediate latent cooling load with zero building-mass time lag.

> [!question]- 4. A designer moves a supply fan from a draw-through position (downstream of the cooling coil) to a blow-through position (upstream of the coil). How do RSH and GTH change?
> > [!success]- Answer
> > Room Sensible Heat (RSH) decreases by the fan heat amount, which allows a slightly smaller supply airflow or higher supply temperature. Grand Total Heat (GTH) on the cooling coil stays unchanged, because the coil must still remove the fan's motor/shaft energy from the airstream.

> [!question]- 5. In a summer cooling load calculation, a concrete floor slab rests on soil, while in a winter heating load calculation, slab-on-grade heat loss is written as $Q = F_2 P (t_i - t_o)$. Why does perimeter $P$ appear instead of floor area $A$?
> > [!success]- Answer
> > Deep soil beneath the center of a slab warms up and provides a very long, high-resistance conduction path to the cold outdoor air. Nearly all winter heat loss escapes along short curved paths near the exposed foundation edge, making the loss proportional to exposed perimeter $P$ rather than floor area $A$.

> [!question]- 6. Why is the Effective Sensible Heat Factor (ESHF) usually lower than the Room Sensible Heat Factor (RSHF) in Philippine summer air conditioning?
> > [!success]- Answer
> > Philippine outdoor air is hot and very humid, so its latent share is much higher than the room's internal latent share. When a fraction $\text{BF}$ of that humid outdoor air bypasses the cooling coil untouched, it adds proportionally more latent heat ($\text{OALH} \cdot \text{BF}$) than sensible heat ($\text{OASH} \cdot \text{BF}$) to the effective room load, pulling $\text{ESHF} = \text{ERSH}/(\text{ERSH} + \text{ERLH})$ below $\text{RSHF}$.

> [!question]- 7. Why are solar radiation and occupant internal heat gains omitted from peak winter heating load calculations?
> > [!success]- Answer
> > Peak winter heat loss occurs on cold, clear nights or early mornings before sunrise, when there is no sunlight and the building is often unoccupied. Leaving out solar and internal credits guarantees the heating plant can maintain design temperature and warm up the building before occupants arrive.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Thermal Comfort, `clo`/`met` Units, and PSME Code Targets
- **Spot it:** Keywords `effective temperature`, `clo`, `met`, `air movement`, `stratification`, `comfort condition`, or `window AC units for N people`.
- **3-Minute Steps:**
  1. Recall PSME comfort targets: $20\ ^\circ\text{C}$ to $24\ ^\circ\text{C}$ ET, $50\%$ to $60\%$ RH, air movement $4.6$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$).
  2. Convert units directly: $1\text{ clo} = 0.155\text{ m}^2\cdot\text{K/W} = 0.880\ {}^\circ\text{F}\cdot\text{ft}^2\cdot\text{h/Btu}$; $1\text{ met} = 58.2\text{ W/m}^2$.
  3. For quick room unit sizing, sum $Q_{\text{occ}} + Q_{\text{lights}} + Q_{\text{env}}$ and divide by single-unit kW capacity and round up to the next whole unit.
- **Traps and conventions:** Check whether air velocity is asked in $\text{m/min}$, $\text{mm/min}$, or $\text{fpm}$ ($1\text{ m/min} = 1000\text{ mm/min} = 3.281\text{ fpm}$).
- **Sanity check:** Seated adult total heat is $105$ to $120\text{ W}$; 40 seated people produce roughly $4.5\text{ kW}$ ($1.3\text{ TR}$).

### Pattern 2: ASHRAE 62.1 Ventilation, $\text{CO}_2$ ppm, and PSME Code Clearances
- **Spot it:** Given floor area $A_z$ and occupancy $P_z$, or $\text{CO}_2$ volume percent, or natural-ventilation wall opening / exhaust clearance / machinery-room refrigerant mass $G$.
- **3-Minute Steps:**
  1. ASHRAE 62.1: $V_{bz} = R_p P_z + R_a A_z$ (office/conference: $5\text{ cfm/person} + 0.06\text{ cfm/ft}^2$).
  2. Volume fraction to ppm: multiply percentage by $10{,}000$ ($0.06\% \times 10{,}000 = 600\text{ ppm}$).
  3. PSME Code openings: $4\%$ exterior wall, $8\%$ interior adjoining room, $20\text{ ft}$ exhaust clearance, $2.10\text{ m}$ window-AC corridor duct height, machinery room $A_{\text{free}} = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$.
- **Traps and conventions:** Do not forget the area term $R_a A_z$ in ASHRAE 62.1; it is frequently $15\%$ to $30\%$ of the total outdoor air rate.
- **Sanity check:** Conference rooms typically need $6$ to $10\text{ cfm/person}$ total ($3$ to $5\text{ L/(s}\cdot\text{person)}$).

### Pattern 3: Lighting Ballast and Motor Efficiency-Upgrade Heat Gains
- **Spot it:** Fluorescent lights with magnetic/coil ballasts, or replacing an old motor ($\eta_1$) with a high-efficiency motor ($\eta_2$) inside a conditioned room.
- **3-Minute Steps:**
  1. Lighting: $Q_{\text{lights}} = W_{\text{lamp}} \times F_{sa}$ ($F_{sa} = 1.20$ ASHRAE or $1.25$ Arora for fluorescent coil ballasts).
  2. Motor load inside space: $Q_m = (P_{\text{hp}} \times 0.7457 \times \text{load factor}) / \eta_m$ in kW (or $\times 2545 / \eta_m$ in Btu/h).
  3. Motor upgrade savings: $\Delta Q_m = P_{\text{shaft}}(1/\eta_1 - 1/\eta_2)$.
- **Traps and conventions:** Never multiply $P_{\text{shaft}}$ by $(\eta_2 - \eta_1)$ directly; heat input is proportional to $1/\eta$, not $\eta$.
- **Sanity check:** Upgrading a $75\text{ hp}$ ($56\text{ kW}$) motor by 4 to 5 percentage points saves about $2.5$ to $3.5\text{ kW}$.

### Pattern 4: Envelope CLTD, Glass Solar Gain, and Infiltration
- **Spot it:** Wall/roof $U$-value with CLTD or ETD, window SHGF/SC/CLF, or blower-door $Q = C\Delta P^n$ / ACH.
- **3-Minute Steps:**
  1. Opaque wall/roof: $\text{CLTD}_{\text{corr}} = \text{CLTD} + (25.5 - t_i) + (t_{om} - 29.4)$, then $Q = U A\,\text{CLTD}_{\text{corr}}$.
  2. Window: $Q_{\text{glass}} = A(\text{SHGF}\cdot\text{SC}\cdot\text{CLF}) + U A(t_o - t_i)$.
  3. Infiltration/OA sensible and latent: $Q_s = 1.21\,\dot{V}_{\text{m}^3/\text{s}}\Delta t$ (kW), $Q_L = 3000\,\dot{V}_{\text{m}^3/\text{s}}\Delta W$ (kW), or IP $1.08\,\text{cfm}\,\Delta t$ and $4840\,\text{cfm}\,\Delta W$ (Btu/h).
- **Traps and conventions:** In the CLTD correction, use **outdoor mean daily temperature** $t_{om} = t_o - \text{DR}/2$, not peak $t_o$. In $Q_L = 4840\,\text{cfm}\,\Delta W$, $\Delta W$ must be in $\text{lb/lb}$ (not grains/lb; divide grains by $7000$).
- **Sanity check:** $1\text{ m}^2$ of unshaded west glass delivers roughly $400$ to $600\text{ W}$ at afternoon peak.

### Pattern 5: RSHF, ESHF, GSHF, Supply Air, and Refrigeration Tonnage
- **Spot it:** Given RSH, RLH, outdoor air rate, bypass factor BF, and $t_{\text{ADP}}$ or supply temperature $t_s$; asked for ESHF, supply airflow, or coil capacity in TR.
- **3-Minute Steps:**
  1. Compute $\text{OASH}$ and $\text{OALH}$. Split by $\text{BF}$: add $\text{BF}$ share to RSH/RLH to get $\text{ERSH}$ and $\text{ERLH}$.
  2. $\text{ESHF} = \text{ERSH}/(\text{ERSH} + \text{ERLH})$; $\text{GTH} = \text{RSH} + \text{RLH} + \text{OASH} + \text{OALH} + Q_{\text{after-room}}$.
  3. $\text{TR} = \text{GTH}_{\text{kW}} / 3.517$ (or $\text{GTH}_{\text{Btu/h}} / 12{,}000$).
  4. Supply airflow: $\text{cmm}_d = \text{ERSH}_{\text{W}} / [20.4\,(t_i - t_{\text{ADP}})(1 - \text{BF})]$ or $\dot{m}_s = \text{RSH}_{\text{kW}} / [c_p(t_i - t_s)]$.
- **Traps and conventions:** Never use $\text{GTH}$ to find supply airflow $\dot{m}_s$ from $(t_i - t_s)$; supply airflow into the room is governed by **RSH** (with $t_i - t_s$) or **ERSH** (with $(1 - \text{BF})(t_i - t_{\text{ADP}})$).
- **Sanity check:** Typical office comfort cooling runs roughly $150$ to $300\text{ W/m}^2$ ($1\text{ TR}$ per $12$ to $25\text{ m}^2$ of floor area).

### Pattern 6: Winter Heating Load, Slab Edge, Degree-Days, and SEER
- **Spot it:** Cold outdoor temperature $t_o < t_i$, slab perimeter $P$ with $F_2$, degree-days $\text{HDD}$, or SEER rating.
- **3-Minute Steps:**
  1. Sum steady-state $U A(t_i - t_o)$ over walls, glass, roof + $F_2 P(t_i - t_o)$ + infiltration $1.21\,\dot{V}_{\text{m}^3/\text{s}}(t_i - t_o)$. Ignore solar and internal gains.
  2. Degree-day fuel: $E_{\text{fuel}} = (Q_d / \Delta t_d)(24 \cdot \text{HDD} \cdot C_D / \eta_f)$, then divide by fuel heating value.
  3. SEER power: $P_{\text{W}} = Q_{\text{Btu/h}} / \text{SEER}$; multiply by annual hours and divide by $1000$ for $\text{kWh/yr}$.
- **Traps and conventions:** Remember the factor of $24\text{ h/day}$ in the degree-day formula, because $Q_d$ is per hour while $\text{HDD}$ is in degree-days.
- **Sanity check:** A SEER-13 unit delivers $13\text{ Btu/Wh} \approx 3.81\text{ W}_{\text{cool}}/\text{W}_{\text{elec}}$ ($\text{COP} \approx 3.8$).

## Appendix A. Formula sheet

| Group | Equation | Symbols and Units |
|---|---|---|
| **Comfort units** | $1\text{ met} = 58.2\text{ W/m}^2$; $1\text{ clo} = 0.155\text{ m}^2\cdot\text{K/W} = 0.880\ {}^\circ\text{F}\cdot\text{ft}^2\cdot\text{h/Btu}$ | $A_D \approx 1.8\text{ m}^2$ adult skin area |
| **Fanger PPD** | $\text{PPD} = 100 - 95\exp(-0.03353\,\text{PMV}^4 - 0.2179\,\text{PMV}^2)$ | $\text{PMV} \in [-3, +3]$; comfort: $\lvert\text{PMV}\rvert \le 0.5$ ($\text{PPD} \le 10\%$) |
| **ASHRAE 62.1 OA** | $V_{bz} = R_p P_z + R_a A_z$; $V_{oz} = V_{bz}/E_z$ | $P_z$ people, $A_z$ floor area, $E_z$ zone effectiveness |
| **$\text{CO}_2$ balance** | $C_s = C_o + (N \times 10^6)/V_o$ | $C_s, C_o$ in ppm; $N, V_o$ in L/s; $1\% = 10{,}000\text{ ppm}$ |
| **Machinery room** | $Q = 100\sqrt{G_{\text{lb}}}\text{ cfm}$; $A_{\text{free}} = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$ | $G$ = refrigerant charge in largest system |
| **Sol-air temp.** | $t_e = t_o + \alpha I_t / h_o - \varepsilon \Delta R / h_o$ | $t_e, t_o$ in $^\circ\text{C}$; $I_t$ in $\text{W/m}^2$; $h_o$ in $\text{W/(m}^2\cdot\text{K)}$ |
| **CLTD conduction** | $Q = U A \cdot \text{CLTD}_{\text{corr}}$; $\text{CLTD}_{\text{corr}} = \text{CLTD} + (25.5 - t_i) + (t_{om} - 29.4)$ | $t_{om} = t_o - \text{DR}/2$ ($^\circ\text{C}$); IP: $78$ and $85\ ^\circ\text{F}$ |
| **Fenestration** | $Q_{\text{glass}} = A(\text{SHGF}\cdot\text{SC}\cdot\text{CLF}) + U A(t_o - t_i)$ | $\text{SHGC} \approx 0.87\,\text{SC}$; $\tau + \rho + \alpha = 1$ |
| **Lighting & motors** | $Q_L = W F_{ul} F_{sa} \text{CLF}$; $Q_m = (P_{\text{shaft}}/\eta_m) F_{um} F_{lm}$; $\Delta Q_m = P_{\text{shaft}}(1/\eta_1 - 1/\eta_2)$ | $F_{sa} = 1.20$ to $1.25$ (magnetic fluorescent) |
| **Infiltration** | $Q = C(\Delta P)^n$; $\text{ACH} = 3600\,\dot{V}_{\text{m}^3/\text{s}}/V_{\text{m}^3} = 60\,Q_{\text{cfm}}/V_{\text{ft}^3}$ | Wind $\Delta p = 0.00047\,C_{\text{km/h}}^2\text{ cm H}_2\text{O}$ |
| **Air loads (SI/IP)** | $Q_s = 1.21\,\dot{V}_{\text{m}^3/\text{s}}\Delta t = 0.0204\,\text{cmm}\,\Delta t\text{ kW}$; $Q_L = 3000\,\dot{V}_{\text{m}^3/\text{s}}\Delta W = 50\,\text{cmm}\,\Delta W\text{ kW}$ | IP: $Q_s = 1.08\,\text{cfm}\,\Delta t$; $Q_L = 4840\,\text{cfm}\,\Delta W\text{ Btu/h}$ |
| **Effective room loads** | $\text{ERSH} = \text{RSH} + \text{OASH}\cdot\text{BF}$; $\text{ERLH} = \text{RLH} + \text{OALH}\cdot\text{BF}$; $\text{ESHF} = \text{ERSH}/\text{ERTH}$ | $\text{BF}$ = coil bypass factor |
| **Supply airflow** | $\text{cmm}_d = \text{ERSH}_{\text{W}}/[20.4(t_i - t_{\text{ADP}})(1 - \text{BF})] = \text{RSH}_{\text{W}}/[20.4(t_i - t_s)]$ | $\text{TR} = \text{GTH}_{\text{kW}} / 3.517$ |
| **Winter heating** | $Q_{\text{heat}} = \sum U A(t_i - t_o) + F_2 P(t_i - t_o) + \dot{m}_{\text{inf}} c_p(t_i - t_o)$ | $P$ = exposed slab perimeter (m or ft) |
| **Degree-days & SEER** | $E_{\text{fuel}} = (Q_d / \Delta t_d)(24\,\text{HDD}\,C_D / \eta_f)$; $P_{\text{W}} = Q_{\text{Btu/h}} / \text{SEER}$ | $\text{EER} = 3.412\,\text{COP}$; $\text{kW/TR} = 12/\text{EER}$ |

## Appendix B. Board traps

1. **Confusing space heat gain with space cooling load:** Radiative heat gain is stored in floors and walls and enters the room air later; only convective and latent gains become immediate cooling loads.
2. **Confusing space cooling load with cooling coil load (GTH):** Coil load is always larger than space cooling load whenever outdoor ventilation air, return-duct gain, or blow-through fan heat is present.
3. **Sizing supply airflow from GTH instead of RSH/ERSH:** The air entering the room absorbs only the room load (RSH); outdoor air cooled directly by the coil never enters the room as a room sensible load.
4. **Misplacing draw-through vs. blow-through fan heat:** Draw-through fan heat adds to RSH; blow-through fan heat adds only to GTH (coil load).
5. **Using peak $t_o$ instead of mean daily temperature $t_{om}$ in CLTD corrections:** Always subtract half the daily temperature range ($t_{om} = t_o - \text{DR}/2$) before comparing with $29.4\ ^\circ\text{C}$ ($85\ ^\circ\text{F}$).
6. **Forgetting the ballast factor $F_{sa}$ on fluorescent lighting:** Magnetic coil ballasts add $20\%$ (ASHRAE) to $25\%$ (Arora) extra sensible heat above nominal lamp wattage.
7. **Computing motor upgrade savings as $P_{\text{shaft}}(\eta_2 - \eta_1)$:** Electrical input is $P_{\text{shaft}}/\eta$, so the exact heat-gain reduction is $P_{\text{shaft}}(1/\eta_1 - 1/\eta_2)$.
8. **Mixing grains/lb with lb/lb in the IP latent formula $Q_L = 4840\,\text{cfm}\,\Delta W$:** $\Delta W$ must be in $\text{lb}_w/\text{lb}_{da}$; if given in grains/lb, divide by $7000$ (or use $0.68\,\text{cfm}\,\Delta W_{\text{gr}}$).
9. **Mixing $\text{m/min}$ with $\text{m/s}$ or $\text{mm/min}$ in PSME comfort velocity:** $4.6$ to $7.6\text{ m/min}$ equals $4600$ to $7600\text{ mm/min}$ (printed in the code as $4570$ to $7620\text{ mm/min}$ from $15$ to $25\text{ fpm}$), not $4.6\text{ m/s}$!
10. **Applying floor area $A$ instead of perimeter $P$ for slab-on-grade winter heat loss:** Slab edge loss is $Q = F_2 P (t_i - t_o)$.
11. **Taking solar or occupant credits in peak winter heating load:** Peak winter design assumes pre-dawn unoccupied conditions (zero solar, zero internal credit).
12. **Forgetting the $24\text{ h/day}$ factor in Degree-Day energy calculations:** Design load $Q_d$ is in Btu/h (or kW), while $\text{HDD}$ is in degree-days, so multiplying by $24\text{ h/day}$ is mandatory.

## Appendix C. Source index

### C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009)

| Chapter / Pages | Content | Mapped Section |
|---|---|---|
| Ch. 16, Sec. 16.1-16.5 (pp. 514-528) | Inside/outside design conditions, Effective Temperature ($\text{ET}, \text{ET}^*$), comfort, activity & clothing | Section 1 |
| Ch. 17, Sec. 17.7-17.10 (pp. 547-568) | Glass solar transmissivity/absorptivity energy balance, shading devices, SHGF tables | Section 4.2 |
| Ch. 18, Sec. 18.1-18.5 (pp. 574-605) | Fabric heat gain, $U$-values, periodic heat transfer, sol-air temperature, ETD/CLTD | Section 4.1 |
| Ch. 18, Sec. 18.6 (pp. 606-610) | Natural ventilation via infiltration, stack effect, wind pressure, crack & air-change methods | Section 5.2 |
| Ch. 19, Sec. 19.1-19.3 (pp. 621-627) | Load categories, Table 19.1 occupancy heat, lighting ballast, motors, system fan/duct gains, safety factor | Sections 3, 5 |
| Ch. 19, Sec. 19.4-19.7, Ex. 19.1 (pp. 627-639) | Bypassed OA breakup, ESHF/GSHF, full office cooling load estimate (Table 19.5), winter heating rules, supply air | Sections 6, 7 |

### Capote & Mandawe, *Industrial Plant Engineering Reviewer*, Ch. 6

| Pages | Content | Mapped Section |
|---|---|---|
| pp. VI-1, VI-10 to VI-11 | Air conditioning definition, functions, sensible/latent and ventilation load balances | Sections 1, 6 |
| pp. VI-38 to VI-40 | Assembly hall outside-air and ventilation load problems (cross-linked to prerequisite pack) | Section 6 |

### Standards and Codes (ASHRAE & PSME Code)

| Standard / Code | Content | Mapped Section |
|---|---|---|
| ASHRAE Standard 55 | `clo`, `met`, PMV-PPD equation, summer comfort envelope ($W \le 12\text{ g/kg}$) | Section 1 |
| ASHRAE Standard 62.1 | Ventilation Rate Procedure ($V_{bz} = R_p P_z + R_a A_z$), Table 6-1 rates, $\text{CO}_2$ balance | Section 2 |
| ASHRAE Handbook - Fundamentals | Four load rate definitions, CLTD/CLF corrections, thermal bridges, slab edge $F_2$, HDD, SEER | Sections 3, 4, 7 |
| PSME Code / ASHRAE 15 | Comfort ranges ($20$ to $24\ ^\circ\text{C}$, $50\%$ to $60\%$ RH, $4.6$ to $7.6\text{ m/min}$), $4\%/8\%$ natural ventilation, $20\text{ ft}$ exhaust, $2.10\text{ m}$ window-AC height, machinery room ventilation | Sections 1.2, 2.3 |

[^arora-ex19-u]: In Example 19.1 (p. 631), Arora lists the outside wall resistance terms $1/23 + 0.1/1.32 + 0.2/1.73 + 0.0125/8.65 + 1/7$, which sum to $0.3791\text{ m}^2\cdot\text{K/W}$ ($U = 2.64\text{ W/(m}^2\cdot\text{K)}$, computed in Worked Example 3 above), but prints $U = 3.5\text{ W/(m}^2\cdot\text{K)}$ and carries $3.5$ into Table 19.5. Worked Example 5 retains $U = 3.5$ so every table row reconciles cleanly with Arora's printed example.
[^arora-ex19-part]: On p. 632 Arora computes East partition area as $(27)(4) - 3 = 105\text{ m}^2$ plus North partition $28\text{ m}^2$ ($133\text{ m}^2$ total), then enters $(108 + 28) = 136\text{ m}^2$ in Table 19.5 (p. 634), printing $3930\text{ W}$ for partition gain and $92{,}690\text{ W}$ for Subtotal RSH (giving $133{,}635\text{ W} = 38.0\text{ TR}$). Using the exact $133\text{ m}^2$ and unrounded arithmetic gives Subtotal RSH $= 92{,}517\text{ W}$ and GTH $= 133{,}725\text{ W}$ ($38.02\text{ TR}$), within $0.07\%$ of Arora's printed total.
