# Refrigeration Systems

Refrigeration is heat pumped uphill. Left alone, heat flows from hot to cold; a refrigeration system spends work to drive it the other way, holding a cold space below its surroundings. The course covers the vapor-compression cycle and its refrigerants (properties, environmental impact, and the alternatives that replaced the CFCs), the system components — compressors, condensers, evaporators, expansion devices — refrigerating effect and COP, multistage and cascade arrangements, absorption refrigeration, load estimation, and the industrial applications from cold storage to ice making. Thermodynamics 2 is the prerequisite: the cycle is the reversed heat engine of the second law, run for cooling instead of work.

Mechanical refrigeration is barely a century and a half old. Jacob Perkins patented the first vapor-compression machine in 1834; ammonia plants froze meat for export by the 1880s; Willis Carrier's air conditioning followed in 1902; and the synthetic refrigerants of the 1930s made the household refrigerator universal — until the discovery that chlorinated refrigerants were thinning the ozone layer forced the global phase-outs of the Montreal Protocol in 1987, a treaty that reshaped the industry and is still doing so through its successive amendments on global-warming grounds.

The subject is a board heavyweight. Refrigeration and its applications sit squarely in Industrial and Power Plant Engineering (35% of the Mechanical Engineer Licensure Examination) and lean on the thermodynamics threaded through the mathematics subject as well. The exam asks definitions and history, refrigerant identification by number, tons-of-refrigeration conversions, cycle analysis with enthalpies, compressor displacement, and servicing practice — a mix of theory and shop floor that rewards breadth.

## Refrigeration fundamentals and refrigerants

> [!summary]
> A refrigerant carries heat by evaporating cold and condensing hot. Everything about the subject — the unit of capacity, the numbering system, the safety classes, the environmental rules — exists to manage that carrier.

### Terms, definitions and history

**Refrigeration** is the removal of heat from a space or substance to hold it below ambient temperature. The working definitions the exam quotes:

- **refrigerating effect (RE)** — heat absorbed per kilogram of refrigerant in the evaporator
- **capacity** — rate of heat removal, in kW or tons of refrigeration
- **ton of refrigeration (TR)** — the rate that freezes one short ton of water at 0°C in 24 hours:

$$1\ \text{TR} = 3.517\ \text{kW} = 211\ \text{kJ/min} = 12{,}000\ \text{BTU/hr}$$

The ton is a fossil of the ice trade — mechanical plants were sold by how much harvested ice they replaced — and it remains the industry's sizing unit.

### Refrigerant properties and numbering

A good refrigerant evaporates at useful cold temperatures under moderate pressure, condenses at ambient under moderate pressure, carries a large latent heat, and stays safe and stable. The ASHRAE numbering system encodes chemistry:

- **R-11, R-12** — CFCs, fully halogenated, ozone killers, phased out
- **R-22** — HCFC, transitional, phased out in new equipment
- **R-134a** — HFC, zero ozone depletion, the automotive and domestic standard of the 1990s onward
- **R-410A** — HFC blend for air conditioning (the zeotropic 400-series are blends)
- **R-717** — ammonia, the industrial workhorse: cheap, efficient, toxic; the 700-series numbers inorganics as 700 + molecular mass (ammonia, $M = 17$)
- **R-744** — carbon dioxide ($M = 44$), returning in transcritical systems
- **R-290 / R-600a** — propane and isobutane, hydrocarbons in small charges

**Safety classes** pair a toxicity letter (A low, B high) with a flammability number (1 none to 3 high): R-134a is A1, ammonia B2, propane A3.

### Refrigerant safety, handling and the environment

Two indices govern modern selection: **ODP** (ozone depletion potential, R-11 = 1.0 as the yardstick; zero for HFCs and naturals) and **GWP** (global-warming potential, CO₂ = 1; R-134a ≈ 1430, ammonia ≈ 0). The Montreal Protocol retired the CFCs and HCFCs for ozone; the Kigali Amendment now schedules the high-GWP HFCs down as well, which is why hydrocarbons, ammonia, and CO₂ keep reappearing. Handling rules follow the safety class: recover rather than vent, ventilate machine rooms, and treat ammonia's pungency as the built-in leak detector it is.

### Cooling performance and effects

Cooling loads add up from **sensible heat** (temperature change, $Q = mc\,\Delta T$), **latent heat** (phase change, $Q = m\,h_{fg}$ — 335 kJ/kg to freeze water), and product respiration or infiltration allowances. The staple computation chains them:

$$Q = m\,c_{water}\,(T_1 - 0) + m\,(335) + m\,c_{ice}\,(0 - T_2)$$

with $c_{water} = 4.187$ and $c_{ice} \approx 2.1\ \text{kJ/kg}\cdot \text{K}$ — cool, freeze, then subcool the ice.

> [!example] Sizing in tons
> What refrigeration capacity freezes 2000 kg of water at 25°C into ice at −5°C in 10 hours?
>
> Per kilogram: $4.187 \times 25 + 335 + 2.1 \times 5 = 104.7 + 335 + 10.5 = 450.2\ \text{kJ/kg}$.
> Total: $2000 \times 450.2 = 900{,}400\ \text{kJ}$ over 10 h → $\dot{Q} = \dfrac{900{,}400}{10 \times 3600} = 25.0\ \text{kW}$.
> $$\frac{25.0}{3.517} = 7.1\ \text{TR}$$
> Three heat terms, one time division, one unit conversion — the pattern behind every load question.

### Systems and applications

By temperature range: **air conditioning** (evaporators near 5°C), **commercial refrigeration** (−5 to −20°C for storage and display), **industrial/low-temperature** (−20 to −45°C for freezing and process work), and **cryogenics** below that, where cascade or gas-liquefaction cycles take over. By method: vapor-compression dominates; absorption trades electricity for heat; steam-jet and air-cycle systems fill niches (the air cycle survives in aircraft cabins, where bleed air is free).

### Heat pumps and reversed cycles

The same cycle warms instead of cools when the condenser faces the conditioned space. Because the heat rejected is the sum of what was absorbed and the work put in,

$$COP_{hp} = COP_{ref} + 1$$

— a heat pump always delivers more heat than the work it consumes, which is its entire selling point. Reversing valves in split-type units switch the roles of the two coils seasonally.

### System components and accessories

The four essential organs — evaporator, compressor, condenser, expansion device — are joined by the supporting cast: receiver (liquid storage after the condenser), filter-drier (moisture and debris), sight glass (charge and moisture indicator), accumulator (protects the compressor from liquid slugs), and oil separator (returns lubricant). Their order around the loop, and what state the refrigerant holds at each point, is asked constantly and is best memorized as the cycle of the next section.

## The vapor-compression cycle

> [!summary]
> Four processes in a loop: evaporate cold, compress hot, condense, throttle. Enthalpies at the four corners answer every quantitative question — refrigerating effect, work, heat rejected, COP.

### Cycle components and processes

Number the corners: **1** — saturated (or slightly superheated) vapor leaving the evaporator; **2** — high-pressure superheated vapor after isentropic compression; **3** — saturated (or subcooled) liquid leaving the condenser; **4** — the two-phase mixture after the expansion device. The processes:

- **1 → 2**: isentropic compression, $w = h_2 - h_1$
- **2 → 3**: constant-pressure heat rejection, $q_{rej} = h_2 - h_3$
- **3 → 4**: throttling, $h_4 = h_3$ (enthalpy conserved — the steady-flow valve result)
- **4 → 1**: constant-pressure evaporation, $RE = h_1 - h_4$

On the pressure-enthalpy ($p$-$h$) diagram the cycle is a slanted rectangle, and every quantity is a horizontal distance — the reason the $p$-$h$ chart, not the $T$-$s$ chart, is refrigeration's working drawing.

### Cycle analysis and COP

$$COP = \frac{RE}{w} = \frac{h_1 - h_4}{h_2 - h_1}$$

against the Carnot ceiling $COP_{max} = \dfrac{T_L}{T_H - T_L}$ in absolute temperatures. Mass flow follows from capacity, and power from mass flow:

$$\dot{m} = \frac{\text{capacity}}{RE} \qquad \dot{W} = \dot{m}\,(h_2 - h_1)$$

> [!example] A complete cycle computation
> An R-134a plant runs with $h_1 = 405$, $h_2 = 435$, $h_3 = h_4 = 255\ \text{kJ/kg}$, and must deliver 10 TR. Find RE, COP, mass flow, and compressor power.
>
> $$RE = 405 - 255 = 150\ \text{kJ/kg} \qquad COP = \frac{150}{435 - 405} = 5.0$$
> $$\dot{m} = \frac{10 \times 3.517}{150} = 0.2345\ \text{kg/s} \qquad \dot{W} = 0.2345 \times 30 = 7.03\ \text{kW}$$
> Four enthalpies in, four answers out — the board's favorite refrigeration template.

### Refrigerating effect and capacity

RE per kilogram is fixed by the enthalpy corners; **subcooling** the liquid before the valve lowers $h_4$ and buys extra RE for free, while **superheating** the suction vapor protects the compressor but raises $h_1$ and the discharge temperature. Both appear as small shifts on the $p$-$h$ rectangle, and questions probe whether each helps or hurts capacity and COP.

### Cycle modifications

When one compression stage cannot span the pressure ratio economically:

- **multistage compression with intercooling and flash gas removal** — a flash chamber at intermediate pressure feeds vapor to the high stage, cutting both work and discharge temperature;
- **cascade systems** — two complete loops with different refrigerants share a heat exchanger, reaching −60°C and below where one fluid's pressure range cannot;
- **multiple evaporators** at different temperatures share one compressor through pressure-reducing valves.

The intermediate pressure that minimizes two-stage work is the geometric mean, $p_i = \sqrt{p_1 p_2}$ — the same result compressed-air practice uses.

## Compressors

> [!summary]
> The compressor sets the plant's capacity and consumes its power. Displacement is geometry times speed; actual flow is displacement times volumetric efficiency; power is mass flow times enthalpy rise.

### Compressor types

- **reciprocating** — pistons in cylinders; the classic machine, dominant in the board's numericals
- **rotary** (rolling piston, vane) — small hermetic units
- **scroll** — two nested spirals; quiet, few parts, the modern split-type standard
- **screw** — twin meshing rotors for large industrial duty
- **centrifugal** — dynamic compression for very large chillers

By enclosure: **hermetic** (motor and compressor sealed together, domestic), **semi-hermetic** (bolted, serviceable), **open** (shaft through a seal, industrial ammonia).

### Capacity and displacement

For a reciprocating machine with bore $D$, stroke $L$, $N$ cylinders at $n$ rpm:

$$V_D = \frac{\pi}{4}D^2 L\,N\,n \quad [\text{m}^3/\text{min}]$$

Actual induced volume falls short by the **volumetric efficiency**, dominated by clearance re-expansion:

$$\eta_v = 1 + c - c\left(\frac{p_2}{p_1}\right)^{1/n}$$

with clearance ratio $c$ typically 3-5%. Mass flow is then $\dot{m} = \dfrac{\eta_v V_D}{v_1}$ with $v_1$ the suction specific volume — and capacity follows as $\dot{m} \times RE$.

> [!example] Displacement to capacity
> A twin-cylinder compressor, 100 mm bore, 120 mm stroke, runs at 900 rpm with $\eta_v = 0.82$. Suction specific volume is $0.065\ \text{m}^3/\text{kg}$ and RE is 150 kJ/kg. Find the capacity.
>
> $$V_D = \frac{\pi}{4}(0.1)^2(0.12)(2)(900) = 1.696\ \text{m}^3/\text{min}$$
> $$\dot{m} = \frac{0.82 \times 1.696}{0.065} = 21.4\ \text{kg/min} \qquad
> Q = \frac{21.4 \times 150}{60} = 53.5\ \text{kW} = 15.2\ \text{TR}$$

### Power and performance

Compression work rises with pressure ratio, which is why condenser fouling (raising head pressure) or evaporator starvation (dropping suction pressure) both show up first on the ammeter. Indicated, brake, and motor powers stack through mechanical and electrical efficiencies exactly as in engine practice, and the **energy efficiency ratio (EER)** — BTU/hr of cooling per watt — is the marketing face of COP ($EER = 3.412 \times COP$).

### Parts, valves and service

Suction and discharge **reed valves** answer to pressure differences alone; broken reeds show as lost capacity and a warm cylinder head. Service items the exam names: shaft seals on open machines, crankcase heaters (boil refrigerant out of the oil before start), unloaders for capacity control, and the drive line — direct coupling or belts — whose alignment and tension are standard trade questions.

## Refrigerant controls and accessories

> [!summary]
> The expansion device meters liquid into the evaporator; controls and switches guard the machine; piping accessories keep liquid, vapor, and oil where they belong.

### Expansion devices

- **capillary tube** — a fixed restriction; cheap, no moving parts, charge-critical; domestic units
- **thermostatic expansion valve (TXV)** — modulates flow to hold constant evaporator **superheat** via a sensing bulb on the suction line; the commercial standard
- **automatic (constant-pressure) valve** — holds evaporator pressure; small steady loads
- **float valves** (high- and low-side) — liquid-level control in flooded evaporators
- **electronic expansion valve** — stepper-driven, the modern TXV

A TXV hunting or starving traces to bulb charge, location, or a plugged equalizer — trade-practice questions the board recycles.

### Controls and switches

**Thermostats** cycle on temperature; **low-pressure switches** double as freeze and pump-down control; **high-pressure cutouts** protect against condenser failure; **oil-pressure differential switches** guard forced-fed bearings. Motor protection (overloads, relays, capacitors on single-phase hermetics) rounds out the electrical side.

### Valves and piping accessories

Service valves, king valve on the receiver, check valves, solenoids for pump-down, vibration eliminators at the compressor, P-traps and double risers on suction lines that must carry oil uphill — each exists to move refrigerant and return oil. Sizing rule of thumb: suction lines are sized for pressure drop equivalent to about 1 K of saturation change; liquid lines for enough subcooling to prevent flashing before the valve.

### System practice and servicing

The service sequence the exam expects: **leak test** (nitrogen and soap or electronic detector), **evacuate** to below 500 microns to remove air and moisture, **charge** by weight or by superheat/subcooling readings, and verify by gauge pressures against saturation tables. Moisture is the enemy — it freezes at the valve and forms acids with the oil — hence the filter-drier and the sight-glass moisture indicator.

## Absorption and special systems

> [!summary]
> Absorption replaces the compressor with a chemical loop driven by heat: the refrigerant is soaked up cold, pumped as liquid, and boiled back out hot.

The vapor-compression cycle's compressor becomes four components: an **absorber** where the refrigerant vapor dissolves into a carrier solution (rejecting heat), a **pump** that raises the rich solution's pressure for a fraction of a compressor's work, a **generator** where external heat boils the refrigerant back out, and the familiar condenser-valve-evaporator path thereafter. Two working pairs dominate: **ammonia-water** (water absorbs ammonia; needs a rectifier to dry the vapor) and **lithium bromide-water** (water *is* the refrigerant; limited above freezing, standard in large chillers driven by waste heat or steam). Performance is measured against the heat input, $COP = \dfrac{RE}{Q_{gen}}$, typically 0.6-0.8 for single-effect machines — poor beside vapor compression until the heat is free. The gas-flame household refrigerator (Electrolux-Servel) adds hydrogen as a pressure-equalizing inert and runs with no pump at all.

## Cold storage and ice plants

> [!summary]
> Industrial refrigeration's classic duties: hold produce at its storage point, freeze water by the ton, and distribute cold through brines when direct expansion will not reach.

### Ice making

Block ice freezes in brine-immersed cans over 8-30 hours; the empirical sizing rule scales with can thickness squared. Flake, tube, and plate machines freeze continuously on refrigerated surfaces and harvest mechanically. The load computation is the sensible-latent-sensible chain already shown, plus pull-down and losses; ice plants are rated in tons of ice per day, a production rate distinct from the TR of the machinery producing it.

### Brines and secondary refrigerants

Where direct expansion is unsafe or unwieldy, a pumped **secondary refrigerant** carries the cold: sodium chloride brine (to about −18°C), calcium chloride (to −40°C), and glycols for food-safe service. Brine concentration balances freezing-point depression against viscosity and corrosion; the eutectic point marks the lowest usable temperature.

### Cold storage and food preservation

Each commodity has its storage design point — around 0°C high-humidity for most produce, −18°C and below for frozen goods — and the room load adds transmission through insulation, air changes, product pull-down ($mc\,\Delta T$ again), respiration heat for living produce, and internals (lights, fans, people). Insulation thickness is a straightforward conduction computation at the design temperature difference; vapor barriers go on the warm side, because the cold wall would otherwise condense and freeze migrating moisture inside the insulation.

## Further study

Books, in the order a reviewer would reach for them:

- **Stoecker and Jones, *Refrigeration and Air Conditioning*** — the standard text; cycle analysis and component chapters map directly onto the exam's numericals.
- **Dossat, *Principles of Refrigeration*** — the trade-practice classic; strongest on controls, service, and applications.
- **Sta. Maria, *Refrigeration Engineering* reviewer** — board-style solved problems in local phrasing.
- **ASHRAE Handbook — Refrigeration volume** — the reference behind load and storage design values.

Video, for topics that resist reading:

- **HVAC School** — component-level explanations of valves, controls, superheat and subcooling; the working technician's channel.
- **AC Service Tech** — charging, gauges, and service procedure demonstrations.
- **The Engineering Mindset** — animated system walk-throughs of cycles and components.
- **Michel van Biezen** — worked vapor-compression cycle problems with enthalpies.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
