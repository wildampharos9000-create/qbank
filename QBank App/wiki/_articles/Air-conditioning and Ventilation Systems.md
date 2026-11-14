# Air-conditioning and Ventilation Systems

Air conditioning is atmosphere engineering: holding a space's temperature, humidity, cleanliness, and motion where people and processes need them. The course covers psychrometrics — the properties and processes of moist air — the load calculations and comfort criteria of conditioned spaces, the system types and their equipment, and the ventilation and duct-distribution practice that delivers the air.

The discipline dates itself precisely: Willis Carrier's 1902 system for a Brooklyn printing plant controlled humidity so paper would hold register, and his 1911 psychrometric chart gave the field its working map — the same chart, barely altered, that answers exam questions today. In the tropics the subject is not a comfort luxury but the enabling technology of offices, hospitals, cold chains, and electronics; in the Philippine setting, design conditions sit near 35°C dry-bulb with humidity that makes the latent load — the moisture — half the story.

Board coverage lands in Industrial and Power Plant Engineering (35%), tightly coupled to the refrigeration material that makes the cooling. The exam's favorites: chart lookups and mixing problems, sensible-latent load splits, the sensible heat ratio, ventilation air changes, and duct velocity selections.

## Psychrometrics

> [!summary]
> Moist air is two gases sharing a duct: dry air and water vapor. Seven properties locate any state on the chart, and every conditioning process is a straight line between states.

### Psychrometric properties

The vocabulary, each a coordinate on Carrier's chart:

- **dry-bulb temperature** $T_{db}$ — the ordinary thermometer
- **wet-bulb temperature** $T_{wb}$ — the evaporating thermometer; carries the enthalpy information
- **dew point** $T_{dp}$ — where cooling first condenses moisture; equal to $T_{db}$ only at saturation
- **humidity ratio** $W$ — kg of moisture per kg of dry air; from partial pressures $W = 0.622\dfrac{p_v}{p - p_v}$
- **relative humidity** $\phi = \dfrac{p_v}{p_{sat}}$ — how full the air is at its temperature
- **enthalpy** $h \approx 1.006\,T + W(2501 + 1.86\,T)$ kJ/kg dry air — sensible plus latent in one number
- **specific volume** — near 0.83-0.89 m³/kg d.a. at ambient

All ratios ride on **dry air mass**, which survives every process unchanged — the accounting trick that makes the arithmetic linear.

### Psychrometric processes

On the chart, each process is a direction:

- **sensible heating/cooling** — horizontal (constant $W$)
- **cooling with dehumidification** — down-left to the apparatus dew point along the coil's condition line
- **humidification** — vertical (steam) or along constant wet-bulb (evaporative — the swamp cooler's near-constant-enthalpy slide)
- **chemical dehumidification** — along constant enthalpy toward drier, warmer air
- **adiabatic mixing** of two streams — the state lands on the straight line between them, dividing it inversely as the dry-air masses

$$T_{mix} = \frac{\dot{m}_1 T_1 + \dot{m}_2 T_2}{\dot{m}_1 + \dot{m}_2} \qquad W_{mix} = \frac{\dot{m}_1 W_1 + \dot{m}_2 W_2}{\dot{m}_1 + \dot{m}_2}$$

> [!example] Mixing return and outdoor air
> 3 kg/s of return air at 24°C, $W = 0.0095$, mixes with 1 kg/s of outdoor air at 34°C, $W = 0.0180$.
> $$T = \frac{3(24) + 1(34)}{4} = 26.5^\circ\text{C} \qquad W = \frac{3(0.0095) + 1(0.0180)}{4} = 0.0116\ \text{kg/kg}$$
> Mass-weighted averages on both coordinates — the mixed state then reads its other properties off the chart.

### Chart and calculations

The working load equations, with $\dot{V}$ in m³/s of standard air:

$$Q_{sensible} = 1.2\,\dot{V}\,\Delta T\ \text{kW} \qquad Q_{latent} = 3.0\,\dot{V}\,\Delta W \times 10^3\ \text{kW} \qquad Q_{total} = \dot{m}_{da}\,\Delta h$$

and the **sensible heat ratio** $SHR = \dfrac{Q_s}{Q_s + Q_L}$ — the slope of the coil's process line, matching equipment to load character (0.75-0.8 comfort, lower where people and moisture dominate).

## Air conditioning systems and loads

> [!summary]
> The load is the sum of everything warming the space; the system is the machinery matched against it; comfort is the target band both serve.

### AC fundamentals and definitions

The definitional set the exam quotes: **air conditioning** — simultaneous control of temperature, humidity, cleanliness, and distribution (all four, or the definition is incomplete); **ton of refrigeration** — 3.517 kW, the cooling currency shared with refrigeration; **sensible heat** changes temperature, **latent heat** changes moisture; **standard air** — 1.2 kg/m³ at 21°C, the density inside the shortcut load constants; **zone** — any region controlled by one thermostat. Unit families divide by where the refrigeration happens: **direct-expansion** (refrigerant coil meets the room air) versus **chilled-water** systems (refrigeration made centrally, cold delivered by pumped water).

> [!example] Sensible load to airflow
> A room's sensible gain is 12 kW; supply air enters at 14°C against a 25°C room.
> $$\dot{V} = \frac{Q_s}{1.2\,\Delta T} = \frac{12}{1.2 \times (25 - 14)} = 0.91\ \text{m}^3/\text{s}$$
> The 1.2 constant is density times specific heat of standard air ($1.2 \times 1.006 \approx 1.2$ kW per m³/s per K) — airflow follows from the sensible load and the chosen supply differential, and duct sizing follows from airflow.

### Cooling loads and comfort

The load ledger: **transmission** through walls, roof, and glass ($Q = UA\,\Delta T$, with solar gains time-lagged through mass), **solar radiation** through glazing (the dominating tropical term — shading is the cheapest tonnage ever bought), **infiltration and ventilation** outdoor air (sensible and latent both), **occupants** (~70 W sensible + 45 W latent seated; more working), **lights and equipment** (their wattage, eventually, entirely). Comfort's target: 23-26°C, 50-60% relative humidity, air motion 0.1-0.25 m/s — the ASHRAE comfort envelope the effective-temperature scales formalize.

### AC systems and equipment

By architecture: **window and split units** (direct expansion, the residential norm), **packaged units**, **central chilled-water plants** (chillers, cooling towers, air-handling units, fan-coil units — the large-building standard), and **VRF** multi-splits modulating refrigerant to many indoor units. The air-handling unit's anatomy — filters, cooling coil, heating coil where used, humidifier, supply fan — executes the chart processes in sheet-metal order. Control holds the space with thermostats staging compressors, chilled-water valves, or variable-speed fans (VAV — varying air volume against a constant supply temperature).

### AC processes and control

The classic single-zone cycle on the chart: mix return with required outdoor air, cool-dehumidify to the supply state along the coil line to the **apparatus dew point**, deliver; the space's sensible and latent gains ride the air back to the return state. **Bypass factor** names the fraction of air that misses the coil surface; reheat handles low-SHR zones; economizer cycles ventilate free cooling when outdoor enthalpy permits — rarely in the tropics, routinely in the exam.

## Ventilation and air distribution

> [!summary]
> Ventilation dilutes what occupancy adds; distribution delivers it without draft or roar. Air changes size the flow, and duct velocity balances noise against sheet metal.

### Ventilation requirements

Fresh-air rates arrive three ways: per person (7.5-10 L/s office practice), per floor area, or as **air changes per hour**:

$$ACH = \frac{3600\,\dot{V}}{V_{room}}$$

— with tabulated targets by occupancy (6-10 for kitchens and toilets by exhaust, 2-6 general). CO₂ concentration is the modern proxy for adequacy; industrial exhaust (hoods, local capture) handles heat and contaminants at the source; makeup air replaces what exhaust removes, or doors whistle.

### Ducts and outlets

Duct sizing trades pressure against size and sound: main-duct velocities 5-8 m/s in quiet buildings (higher industrially), the **equal-friction method** (constant Pa/m, typically ~1 Pa/m) the standard sizing recipe, with the velocity-reduction and static-regain methods as alternatives. Round duct carries the most air per metal and pressure drop; rectangular fits ceilings, converted by equivalent diameter $D_e = 1.3\,\dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$. Terminal hardware — diffusers, grilles, registers — is selected on **throw** and noise criteria so conditioned air arrives mixed, not aimed; dampers balance branches, and fire dampers guard wall penetrations by code.

> [!warning] The latent half of the tropics
> Sizing tropical systems on sensible load alone undersizes them badly: ventilation air at 34°C and 75% relative humidity carries roughly as much latent as sensible load, and a coil selected without the moisture share runs cold, dehumidifies poorly, and leaves the space clammy at set-point. The SHR — not the dry-bulb difference — chooses the coil, and outdoor-air quantity is the knob that moves the latent bill most.

> [!tip] Chart fluency is speed
> Most psychrometric exam items are two chart reads and one subtraction. Practicing ten mixing, cooling, and reheat problems directly on a printed chart builds more points per hour than any formula sheet — the chart is the formula sheet.

## Further study

Books, in the order a reviewer would reach for them:

- **Stoecker and Jones, *Refrigeration and Air Conditioning*** — psychrometrics and load chapters in the exam's own depth.
- **Carrier, *Handbook of Air Conditioning System Design*** — the field's foundational reference tables.
- **ASHRAE Handbook — Fundamentals** — psychrometrics, comfort, and load method behind every other book.
- **Sta. Maria / Capote and Mandawe reviewers** — board-phrased psychrometric and load numericals.

Video, for topics that resist reading:

- **HVAC School** — psychrometrics and airflow practice from the working trade.
- **The Engineering Mindset** — AHU, chiller-plant, and duct-system walkthrough animations.
- **AC Service Tech** — charging and airflow diagnostics grounding the theory.
- **0x speeds of Carrier chart tutorial channels (e.g. HVAC Simplified)** — chart-reading drills worth an evening.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
