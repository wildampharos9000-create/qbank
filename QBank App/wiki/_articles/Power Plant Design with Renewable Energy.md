# Power Plant Design with Renewable Energy

A power plant is thermodynamics built at civic scale: fuel or falling water in, electricity out, and every efficiency percentage worth millions over a plant's life. The course covers the analysis and design of generation systems — steam plants on the Rankine cycle with their boilers, turbines, condensers, and feedwater heaters; gas-turbine and combined-cycle plants on the Brayton cycle; internal-combustion engine plants; hydroelectric stations; and the renewable family of solar, wind, geothermal, and biomass — together with plant economics, load analysis, and the foundations and installation practice that put machinery on the ground.

The industry is Edison's Pearl Street station (1882) grown up: reciprocating engines gave way to Parsons's steam turbine (1884), pressures and temperatures climbed decade by decade, and the grid knitted stations into systems where load curves, not nameplates, decide what runs. The Philippine mix makes the local exam distinctive: the country is among the world's largest geothermal producers, hydro carries the Cordillera and Mindanao, coal and gas base-load the Luzon grid, and the renewable buildout is national policy — so the board asks renewables as working technology, not as a footnote.

This is the heart of Industrial and Power Plant Engineering, 35% of the Mechanical Engineer Licensure Examination. The style: definitions of plant factors, boiler ratings and auxiliaries, cycle efficiencies, engine performance arithmetic, hydro power from head and flow, and the recall questions of practice — safety devices, water treatment, foundations.

## Plant load, capacity and economics

> [!summary]
> A plant is sized by its peak but paid by its average. The factor definitions — load, capacity, use, demand, diversity — are one-line ratios the exam asks constantly, and plant economics is those ratios priced.

### Load curves and factors

The **load curve** plots demand against time; its area is energy delivered. From it, the factor family:

- **load factor** $= \dfrac{\text{average load}}{\text{peak load}}$ — how steadily the demand runs
- **capacity factor** $= \dfrac{\text{energy generated}}{\text{rated capacity} \times \text{time}}$ — how hard the plant works against its nameplate
- **use (utilization) factor** $= \dfrac{\text{peak load}}{\text{rated capacity}}$
- **demand factor** $= \dfrac{\text{maximum demand}}{\text{connected load}}$
- **diversity factor** $= \dfrac{\sum \text{individual maximum demands}}{\text{system maximum demand}}$ — greater than one, because peaks do not coincide
- **reserve** — capacity above peak; **plant use factor** corrects capacity factor for hours actually operated

> [!example] Load and capacity factors
> A 50 MW plant serves a peak demand of 40 MW and generates 21,600 MWh in a 30-day month (720 hours).
> $$\text{average load} = \frac{21{,}600\ \text{MWh}}{720\ \text{h}} = 30\ \text{MW}$$
> $$\text{load factor} = \frac{30}{40} = 0.75 \qquad \text{capacity factor} = \frac{30}{50} = 0.60 \qquad \text{use factor} = \frac{40}{50} = 0.80$$
> The built-in sanity ladder: average below peak, peak below capacity. A factor above 1.0 means two quantities swapped places.

### Power economics

Cost splits into **fixed charges** (capital recovery, taxes, insurance — paid whether or not the plant runs) and **operating costs** (fuel, water, wages, maintenance). Fuel dominates thermal plants, which is why **heat rate** — kJ of fuel per kWh generated — is the operating scoreboard: $\text{heat rate} = \dfrac{3600}{\eta_{overall}}$ kJ/kWh, so 25% efficiency means 14,400 kJ/kWh. High-load-factor demand deserves low-fuel-cost base-load plants; peaks go to cheap-capital, fast-start machines (gas turbines, pumped hydro) — the economic dispatch logic behind every grid.

## Boilers and steam generators

> [!summary]
> A boiler converts fuel heat into steam at pressure. Its family tree (fire-tube vs water-tube), its accessories, its safety fittings, and its performance ratings supply more board questions than any other plant component.

### Boiler types and construction

**Fire-tube boilers** pass hot gases through tubes surrounded by water (Scotch marine, locomotive, vertical) — simple, cheap, limited to modest pressures and sizes by the shell that must contain the water mass. **Water-tube boilers** put the water in the tubes and the fire outside (Babcock and Wilcox straight-tube, Stirling bent-tube, modern membrane-wall units) — higher pressures, faster steaming, the utility standard. **Packaged boilers** arrive factory-built; **once-through supercritical units** abandon the drum entirely above the critical point. Circulation is natural (density difference) or forced (pumps) as pressure climbs toward critical, where the density difference vanishes.

### Superheaters, economizers and accessories

The flue-gas path is mined for efficiency in order: **superheater** raises steam above saturation (dry blades, higher cycle efficiency), **reheater** does it again between turbine stages, **economizer** preheats feedwater, and the **air preheater** warms combustion air last. Each recovers heat the stack would waste; together they push modern boiler efficiency to 85-90%.

### Fittings and safety devices

By law and by sense, the boiler carries: **safety valves** (spring-loaded, sized to relieve full generation, the non-negotiable device), **water gauge glasses** (two, so a broken one cannot mislead), pressure gauges, **fusible plugs** (melt on low water over the fire), blowdown valves (remove sludge and control solids), feed check valves, and the main steam stop. Low-water cutoffs and flame safeguards protect fired packages. The catastrophic failure mode — low water uncovering heating surface, then feed on an overheated crown — is the scenario most safety questions circle.

### Draft, stacks and firing

**Draft** is the pressure difference that moves air and flue gas. **Natural draft** comes from stack buoyancy — proportional to height and the density difference between hot gas and ambient air; **mechanical draft** uses fans: **forced** (pushes air in, furnace above atmosphere), **induced** (pulls gas out, furnace below), **balanced** (both, furnace near zero). Firing ranges from stokers on coal through pulverized-coal burners to oil and gas guns; excess air — needed for complete combustion, wasteful beyond that — is tuned by flue-gas analysis.

### Feedwater and water treatment

Raw water scales, corrodes, and foams. Treatment attacks each: **external** (softening by lime-soda or zeolite ion exchange, deaeration to strip dissolved oxygen) and **internal** (phosphate to precipitate hardness harmlessly, sulfite or hydrazine to scavenge oxygen, amines for pH). **Scale** insulates heating surface — a millimeter costs several percent of fuel and overheats tubes; **blowdown**, continuous or intermittent, holds dissolved solids below carryover limits.

### Performance and rating

The rating vocabulary:

- **boiler horsepower**: the evaporation of 15.65 kg/h of steam from and at 100°C — equivalent to $35{,}322\ \text{kJ/h} \approx 9.81\ \text{kW}$
- **factor of evaporation**: $FE = \dfrac{h_s - h_f}{2257}$ — actual heat per kilogram against the from-and-at standard
- **equivalent evaporation**: actual steam rate × FE, the tonnage corrected to standard conditions
- **boiler efficiency**: $\eta = \dfrac{m_s\,(h_s - h_f)}{m_f\,HV}$ — steam energy out over fuel energy in
- percent rating: developed boiler hp over rated hp, historically from 0.91 m² of heating surface per hp

> [!example] Equivalent evaporation and efficiency
> A boiler generates 5,000 kg/h of steam at $h_s = 2780\ \text{kJ/kg}$ from feedwater at $h_f = 420\ \text{kJ/kg}$, burning 500 kg/h of coal with heating value 30,000 kJ/kg.
> $$FE = \frac{2780 - 420}{2257} = 1.046 \qquad m_e = 5000 \times 1.046 = 5{,}229\ \text{kg/h}$$
> $$\eta = \frac{5000 \times (2780 - 420)}{500 \times 30{,}000} = \frac{11.8\ \text{GJ/h}}{15.0\ \text{GJ/h}} = 78.7\%$$
> Boiler efficiencies live in the 75-90% range; an answer far outside it usually means a transposed digit or a mixed unit, and the range check catches what the algebra will not.

### Operation, inspection and practice

Boiler codes (ASME and the Philippine Mechanical Code) govern construction, safety-valve capacity, and the **annual internal inspection** that licenses operation. Operating discipline: warm up slowly (thermal stress), blow down the gauge glass each shift, test safety valves, never feed a dry overheated boiler, and lay up idle boilers wet (treated, full) or dry (desiccant) to stop off-season corrosion.

## Steam engines and turbines

> [!summary]
> The turbine converts steam enthalpy to shaft work through nozzles and blades: pressure drops in nozzles (impulse) or continuously across moving blades (reaction). Staging tames the velocities; governing holds the speed.

### Turbine types and staging

**Impulse** turbines (De Laval; Curtis velocity-compounded; Rateau pressure-compounded) drop pressure in fixed nozzles and harvest kinetic energy on buckets. **Reaction** turbines (Parsons) drop pressure in the moving blades too, half the enthalpy per stage, and dominate the low-pressure ends of large machines — which in practice are impulse-reaction hybrids stage by stage. By steam path: condensing vs **back-pressure** (exhaust feeds process heat — cogeneration), **extraction** (bleeds for feed heating), reheat, and tandem- or cross-compound shaft arrangements.

### Nozzles and blading

The nozzle converts enthalpy drop to velocity, $V = \sqrt{2\,\Delta h}$ (with $\Delta h$ in J/kg) — about 1,000 m/s for a 500 kJ/kg drop; convergent-divergent shapes carry the expansion past the critical pressure ratio (0.577 for saturated steam). Blade speed near half the jet speed maximizes an impulse stage's capture, which is exactly why velocities are compounded across stages rather than survived in one.

### Governing and control

The **governor** holds speed as load swings: **throttle governing** (a valve chokes inlet pressure — simple, wasteful at part load) versus **nozzle governing** (shut off nozzle groups — efficient, standard on utility machines), with **bypass governing** for overloads. Behind the governor: overspeed trip at ~110%, solenoid trips on low oil pressure and high back pressure — the turbine's last defenses.

### Performance and testing

The scoreboard: **steam rate** (kg of steam per kWh), **heat rate**, stage and internal efficiencies against the isentropic ideal, and the **Willans line** — steam flow versus load, straight over the working range — from which no-load steam and incremental rates read off directly.

### Steam engines

The reciprocating steam engine survives in the exam's vocabulary: slide valves and Corliss gear, cutoff ratio, **mean effective pressure** from the indicator diagram, and power by $P = p_m L A N$ per working stroke — arithmetic shared with the diesel section below. Compound and uniflow designs chased the same losses (condensation on cold cylinder walls) that the turbine finally sidestepped.

## Condensers, feedwater heaters and cooling towers

> [!summary]
> The condenser buys the vacuum that stretches the turbine's enthalpy drop; feed heaters recycle bled steam into feedwater; the cooling tower rejects the whole story to the atmosphere.

### Condensers

**Surface condensers** (shell-and-tube; steam outside, cooling water inside) preserve the condensate for reuse — the utility standard; **jet/contact condensers** mix the streams and surrender the condensate. Operating near 5-10 kPa absolute, the condenser's vacuum adds the last, cheapest enthalpy drop; **air ejectors** or vacuum pumps evict the air leakage that would otherwise blanket tubes, and cooling-water rise runs 8-12°C with terminal differences of a few degrees.

### Feedwater heaters and deaerators

**Regenerative feed heating** bleeds partly-expanded steam to warm feedwater — the single biggest Rankine-cycle efficiency lever, worth several percent across a heater train. **Closed heaters** are shell-and-tube with cascading drains; the **open (direct-contact) heater is the deaerator**, mixing steam and feedwater to strip oxygen to parts-per-billion while heating — every plant carries exactly one, feeding the boiler feed pump a saturated, gas-free suction.

### Cooling towers and ponds

The tower rejects heat by **evaporation** — about 1% of flow evaporated per 6°C of cooling. Vocabulary: **range** (water in minus water out), **approach** (water out minus ambient **wet-bulb** — the theoretical floor), effectiveness = range/(range + approach). Types: natural-draft hyperbolics at utilities; mechanical **induced-draft crossflow/counterflow** elsewhere; makeup replaces evaporation, drift, and the blowdown that controls solids concentration.

## Diesel and gas engine power plants

> [!summary]
> The internal-combustion plant is the grid's utility infielder — island grids, standby, peaking. Its exam presence is the performance arithmetic: indicated versus brake power, MEP, and the efficiency ladder from fuel to shaft.

### Engine types and construction

Four-stroke versus two-stroke (the crankcase-scavenged small engine and the giant uniflow marine diesel); trunk-piston versus crosshead; naturally aspirated versus **turbocharged** (exhaust-driven, the standard route to doubled output) with aftercooling. **Diesel versus spark (Otto)**: compression ignition at 14-22:1 versus spark at 8-12:1 — the compression ratio difference is the efficiency difference.

### Performance: MEP, power and efficiency

The arithmetic chain:

$$P_{ind} = p_{mi}\,L\,A\,N' \qquad P_{brake} = \frac{2\pi T N}{60} \qquad \eta_{mech} = \frac{P_{brake}}{P_{ind}}$$

with $N'$ the working strokes per second (crank rpm ÷ 2 for four-stroke, ×1 for two-stroke, × cylinders). Downstream: **brake thermal efficiency** $\eta_{bt} = \dfrac{P_{brake}}{\dot{m}_f\,HV}$, **specific fuel consumption** (kg/kWh, the inverse scoreboard), and volumetric efficiency for the air side. Friction power is the indicated-brake gap, found by Morse test (cut cylinders one at a time) or motoring.

> [!example] Brake power and BMEP
> A four-stroke, six-cylinder engine, 150 mm bore × 180 mm stroke, delivers 400 N·m of torque at 1,800 rpm.
> $$P_b = \frac{2\pi (400)(1800)}{60} = 75.4\ \text{kW}$$
> $$p_{mb} = \frac{P_b}{L\,A\,N'} = \frac{75{,}400}{0.18 \times \frac{\pi}{4}(0.15)^2 \times \frac{1800}{120} \times 6} = 263\ \text{kPa}$$
> Torque gives power in one line; MEP then grades how hard each liter of displacement works.

### Fuel injection and ignition

Diesel fuel systems meter, pressurize, and atomize: jerk pumps and unit injectors historically, **common-rail** electronics now; injection advance plays the role spark timing plays in Otto engines. **Cetane number** rates diesel ignition readiness (knock from *late* ignition); **octane** rates gasoline's knock *resistance* (from early autoignition) — the two scales run in opposite directions, a favorite exam contrast.

### Engine auxiliaries and systems

The plant around the engine: fuel storage and day tanks with transfer and purification (centrifuges for heavy fuel), jacket-water cooling through radiators or heat exchangers, lube-oil circulation with coolers and filters, starting air at 1.7-3 MPa (or electric starters), intake filters and exhaust **silencers**, and waste-heat recovery boilers on the exhaust where cogeneration pays.

### Automotive and vehicle

The exam borrows automotive items: engine classifications, firing orders, cooling and lubrication systems, transmission efficiency to the wheels, and road-load power — the same $P = Fv$ and efficiency-ladder reasoning at passenger scale.

## Gas turbine plants

> [!summary]
> The Brayton cycle in metal: compress air, burn continuously, expand hot gas through a turbine that drives its own compressor and the load — light, fast-starting, and at its best when its exhaust feeds a steam bottoming cycle.

Air-standard efficiency depends on pressure ratio alone:

$$\eta_{Brayton} = 1 - \frac{1}{r_p^{\,(k-1)/k}}$$

— 48% ideal at $r_p = 10$ with $k = 1.4$, though real machines pay compressor and turbine losses and a large **back-work ratio** (half the turbine's output feeds the compressor). Efficiency improvers mirror the steam side: **regeneration** (exhaust preheats compressed air), **intercooling** between compressor stages, **reheat** between turbine stages. The decisive modern move is the **combined cycle (CCGT)**: gas-turbine exhaust at 500-600°C raises steam in a heat-recovery steam generator for a bottoming Rankine cycle, and plant efficiency climbs to 55-62% — the best heat engines ever fielded commercially. Simple-cycle units peak and provide standby; combined cycles carry intermediate and base load on gas.

## Hydroelectric power plants

> [!summary]
> Hydropower is potential energy cashed at the turbine: head times flow times gravity. Turbine choice follows head — Pelton high, Francis middle, Kaplan low — and the storage scheme sets the plant's role on the grid.

### Head, flow and power

$$P = \rho\,g\,Q\,H\,\eta = 9.81\,Q\,H\,\eta \quad [\text{kW, with } Q\ \text{in m}^3/\text{s},\ H\ \text{in m}]$$

**Gross head** is reservoir-to-tailrace elevation; **net (effective) head** subtracts friction losses in the penstock. Overall efficiency (turbine × generator) runs 80-90% — hydraulic machines are the most efficient prime movers built.

> [!example] Plant output
> A plant takes 20 m³/s through a net head of 85 m at 87% overall efficiency:
> $$P = 9.81 \times 20 \times 85 \times 0.87 = 14{,}500\ \text{kW} \approx 14.5\ \text{MW}$$
> One line — which is why the exam decorates it with unit changes (liters per second, feet of head) rather than harder physics.

### Types and schemes

**Impoundment** (dam and reservoir — storage smooths seasonal flow), **run-of-river** (little storage, output follows the stream), and **pumped storage** (pump uphill on cheap surplus, generate at peak — the grid's big battery, round-trip ~70-80%). Flow-duration and mass curves size the reservoir against the hydrograph.

### Plant components and layout

Water's path: intake with trash racks and gates, **penstock** (the pressure conduit; **water hammer** on sudden closure is tamed by the **surge tank**), spiral casing, turbine, **draft tube** (recovers exit kinetic energy and permits setting the runner above tailwater), tailrace. Turbine selection by head: **Pelton** impulse wheels above ~200 m, **Francis** mixed-flow 20-300 m (the workhorse), **Kaplan** adjustable-blade propellers below ~30 m. **Specific speed** formalizes the choice, rising as head falls; cavitation limits the runner setting through Thoma's sigma.

## Nonconventional and nuclear energy

> [!summary]
> The non-fossil portfolio: fission heat in reactors, direct and thermal solar, wind through the Betz window, and the geothermal steam the Philippines taps at world scale.

### Nuclear power

Fission of **U-235** releases ~200 MeV per atom — a kilogram outperforms thousands of tonnes of coal. The reactor's parts: fuel (enriched UO₂ pellets in cladding), **moderator** slowing neutrons (light water, heavy water, graphite), **control rods** absorbing them (boron, cadmium), coolant carrying heat. **PWR** keeps its primary loop liquid at ~15 MPa and raises steam in a separate generator; **BWR** boils in the vessel and sends its steam straight to the turbine. Beyond the reactor, the plant is a Rankine plant; the issues beyond the plant — refueling cycles, spent-fuel storage, decommissioning — carry the social weight.

### Solar energy

Two roads from the same resource (~1 kW/m² peak at the surface): **photovoltaics** convert photons to DC directly (cell efficiencies 15-23% commercial; inverters, net metering, capacity factors ~15-20%), and **solar thermal** — flat-plate and evacuated-tube collectors for heat, or concentrating troughs and towers driving Rankine cycles with molten-salt storage. Sizing arithmetic runs on peak-sun-hours: panel kW × hours × performance ratio = daily energy.

### Wind, tidal and ocean

The wind resource is cubic in speed:

$$P = \frac{1}{2}\rho A V^3 C_p, \qquad C_{p,max} = \frac{16}{27} = 59.3\%$$

— the **Betz limit**; real three-blade machines reach $C_p$ ≈ 0.35-0.45 between cut-in (~3 m/s) and cut-out (~25 m/s) speeds. Doubling wind speed multiplies power by eight, which is the entire siting business. Tidal barrages and stream turbines, wave devices, and OTEC (ocean thermal, running a heat engine on a 20°C surface-to-depth difference) round out the marine family — proven physics, niche economics.

### Geothermal and biomass

Geothermal fields flash hot brine to steam (single- and double-flash), run dry steam directly, or drive **binary** organic Rankine cycles from lower temperatures — steady, high-capacity-factor base load, with the Philippines among the world's largest producers (Tiwi, Makban, Leyte, Palinpinon). **Biomass** burns or gasifies crop residue — bagasse cogeneration at sugar mills is the local staple — and biogas digesters turn waste to methane at farm scale.

## Machine foundations and installation

> [!summary]
> The foundation is the machine's silent partner: mass to absorb vibration, bearing area to spread load, anchors to hold alignment.

### Foundation design and materials

Rules of practice: foundation weight **3-5 times** the machine weight for reciprocating machinery (less for rotating), bearing pressure checked against soil capacity with generous margin, concrete in the classic **1:2:4** cement-sand-stone proportion, cured wet before load. The resonance check is the real engineering: the foundation-soil natural frequency must clear the machine's operating and exciting frequencies.

### Anchoring and installation

**Anchor bolts** are set in pipe sleeves (adjustment room) to a template, embedded 30-40 diameters; the machine is leveled on wedges or jack screws, aligned, then **grouted** — cement or epoxy — to full bedding before final torque. Alignment of driver to driven (dial indicator or laser, rim-and-face) is the installation step that decides bearing and coupling life.

### Vibration and isolation

Isolators (cork, rubber, springs) work by making the mounted natural frequency far *below* the disturbing frequency — transmissibility falls only when the frequency ratio exceeds $\sqrt{2}$; a stiff mount amplifies instead. Trenching around foundations quarantines vibration from neighbors; balancing at the source remains the cheapest isolation of all.

### Stacks and supports

Steel stacks stand guyed or self-supporting, checked for wind (and the vortex-shedding oscillation that helical strakes cure); their height serves draft and dispersion both. Pipe supports, hangers, and expansion loops carry thermal growth — a power plant moves centimeters between cold and hot, and the supports are designed for the journey.

## Further study

Books, in the order a reviewer would reach for them:

- **Morse, *Power Plant Engineering*** — the classical text the board's plant questions descend from; factors, boilers, and auxiliaries in exam idiom.
- **El-Wakil, *Powerplant Technology*** — modern coverage including nuclear and renewables.
- **Capote and Mandawe, *Power Plant Engineering* reviewer** — local board phrasing and solved numericals.
- **Culp, *Principles of Energy Conversion*** — the renewable and unconventional systems in one engineering frame.

Video, for topics that resist reading:

- **The Efficient Engineer** — Rankine, Brayton, and combined-cycle explainers with clean animations.
- **Practical Engineering** — dams, hydro, and grid operation from the civil side.
- **Real Engineering** — wind, solar, and energy-transition analyses with numbers.
- **Big Sky Engineering / power-plant walkthrough channels** — boiler and turbine hall tours that make the auxiliaries concrete.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
