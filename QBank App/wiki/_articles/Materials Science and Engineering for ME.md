# Materials Science and Engineering for ME

Every design decision ends in a material: something must actually carry the load, hold the pressure, resist the wear. Materials science explains why materials behave as they do — atomic bonding, crystal structure, defects, phase transformations — and materials engineering turns that understanding into selection and treatment: which steel, what heat treatment, what protection against corrosion. The course spans structure and properties, the mechanical property tests, phase diagrams, the heat treatment of metals, corrosion, and the selection of metals, polymers, ceramics, and composites for mechanical service.

The subject professionalized what was once craft secrecy. Blacksmiths hardened and tempered steel for three millennia without knowing why; the microscope work of Sorby and the phase-diagram science of Roberts-Austen and Roozeboom in the late nineteenth century revealed the iron-carbon system, and names like austenite and martensite entered the vocabulary. Modern practice adds systematic testing — Brinell's ball indenter (1900), Charpy's pendulum (1901) — so that materials are specified by number, not by reputation.

On the Mechanical Engineer Licensure Examination this material concentrates in Machine Design, Materials and Shop Practices (30%), with corrosion and material selection surfacing in plant-engineering items as well. The exam leans heavily on recall organized by system: steel numbering, alloying-element effects, heat-treatment purposes, hardness scales, and which material family serves which service.

## Material properties and testing

> [!summary]
> Properties are defined by the tests that measure them. The tension test yields strength and ductility; indenters yield hardness; the pendulum yields toughness; cyclic and hot tests yield fatigue and creep.

### Mechanical properties

The tension test draws the **stress-strain curve**, and the named points on it are the working vocabulary:

- **proportional limit** — end of the straight line; below it, Hooke's law $\sigma = E\varepsilon$ holds, with $E$ (modulus of elasticity) the line's slope — about **200 GPa for steel**, 70 for aluminum
- **elastic limit** — maximum stress with full spring-back
- **yield strength** — onset of permanent set, defined at 0.2% offset for metals without a sharp yield point
- **ultimate tensile strength** — the curve's peak
- **rupture strength** — stress at fracture

**Ductility** is percent elongation or reduction of area at fracture; a brittle material shows little of either. **Toughness** is energy absorbed to fracture (the area under the curve); **resilience** is the elastic part of that area, $u_r = \dfrac{\sigma_y^2}{2E}$. **Fatigue** is failure under repeated stress below the static strength — characterized by the S-N curve, and for steels an **endurance limit** (roughly half the ultimate strength) below which life is indefinite; nonferrous metals have no such limit. **Creep** is slow permanent deformation under stress at high temperature, the design limiter for boilers and turbines.

### Hardness and destructive testing

Hardness — resistance to indentation — is the quickest, cheapest window into strength:

- **Brinell (BHN)** — 10 mm ball, load over the spherical indentation area; for steels the convenient estimate $\sigma_{ult} \approx 3.45 \times \text{BHN}$ (MPa)
- **Rockwell** — depth-based, direct-reading; **HRC** (diamond cone, 150 kg) for hardened steel, **HRB** (ball, 100 kg) for soft
- **Vickers (HV)** — diamond pyramid, one continuous scale for all materials, small enough for case-depth surveys
- **Shore scleroscope** — rebound height, portable
- file test and Mohs scratch scale as shop expedients

> [!example] Strength from a hardness reading
> A shaft steel tests at 220 BHN. Estimate its ultimate tensile strength.
> $$\sigma_{ult} \approx 3.45 \times 220 = 759\ \text{MPa}$$
> The 3.45 factor (or 500 in psi units) turns a two-minute hardness test into a strength estimate good to about ±10% for steels — the reason hardness is the shop's first acceptance check.

Impact toughness is measured on notched bars by the **Charpy** and **Izod** pendulums; body-centered-cubic steels show a **ductile-to-brittle transition temperature** — the effect behind Liberty-ship fractures and the reason low-temperature service specifies nickel steels. Nondestructive counterparts (dye penetrant, magnetic particle, ultrasonic, radiography) find flaws without sacrificing the part.

## Metals, alloys and steel classification

> [!summary]
> Iron and carbon make steel; the carbon percentage and the alloying menu set everything else. The SAE-AISI number is a recipe card: first digits name the alloy family, last two give carbon in hundredths of a percent.

### Steel grades and classification

**Steel** is iron with up to about 2% carbon; beyond that, cast iron. By carbon: **low-carbon/mild** (below 0.30% — structural shapes, sheet, weldable), **medium-carbon** (0.30-0.60% — shafts, gears, heat-treatable), **high-carbon** (0.60-1.4% — springs, tools, files). The **SAE-AISI four-digit system**:

$$\underbrace{10}_{\text{plain carbon}}\underbrace{45}_{0.45\%\ C} \qquad
\underbrace{41}_{\text{Cr-Mo}}\underbrace{40}_{0.40\%\ C} \qquad
\underbrace{43}_{\text{Ni-Cr-Mo}}\underbrace{40}_{0.40\%\ C}$$

Series worth recognizing on sight: 10xx plain carbon, 11xx resulfurized free-machining, 2xxx nickel, 3xxx nickel-chromium, 41xx chromoly, 43xx Ni-Cr-Mo, 52100 bearing steel, 6150 spring steel. **Stainless steels** carry at least 10.5% chromium: **304/316 austenitic** (18-8, nonmagnetic, best corrosion resistance; 316 adds molybdenum for chlorides), **430 ferritic** (magnetic, trim), **410/420 martensitic** (hardenable — cutlery, valves). Tool steels go by letter: W water-hardening, O oil, A air, D high-carbon high-chromium, **H** hot-work, **M/T** high-speed.

### Alloying elements and effects

The menu and what each buys:

- **carbon** — hardness and strength, at the cost of ductility and weldability
- **manganese** — deoxidizes, counters sulfur brittleness, deepens hardening
- **silicon** — deoxidizer; electrical-sheet magnetic properties
- **nickel** — toughness, low-temperature impact strength
- **chromium** — hardenability, wear and corrosion resistance (carbide former)
- **molybdenum** — hot strength, kills temper embrittlement, deep hardening
- **vanadium** — fine grain, tough carbides
- **tungsten** — red-hardness for cutting tools
- **sulfur and phosphorus** — impurities held low, except deliberately in free-machining grades
- **cobalt** — hot hardness in super high-speed steels; **boron** — potent hardenability in ppm doses

### Nonferrous metals and alloys

**Copper** and its families: **brass** (Cu-Zn — cartridge 70-30, muntz 60-40; dezincification the failure mode) and **bronze** (Cu-Sn originally, now tin, aluminum, silicon, and phosphor bronzes — bearings, marine hardware). **Aluminum**: light ($\rho = 2.7$ vs steel's 7.87 g/cm³), naturally passivated, strengthened by age-hardening in the 2xxx (Cu), 6xxx (Mg-Si), 7xxx (Zn) wrought series — aircraft's metal. **Babbitt** (tin- or lead-base) lines plain bearings — soft matrix, hard cuboids, embeds grit and conforms. **Zinc** die-casts cheaply; **magnesium** is lighter still; **titanium** gives steel strength at 57% of the weight with superb corrosion resistance; **lead and tin** serve solders and sheathing; **nickel alloys** (Monel, Inconel) hold strength hot and resist attack.

### Cast and wrought irons

Above ~2% carbon the iron family divides by how the carbon appears: **gray iron** — graphite flakes; cheap, castable, machinable, damps vibration, weak in tension (machine bases); **white iron** — carbon as cementite; glass-hard, wear parts, and the precursor to **malleable iron** by long annealing; **ductile (nodular) iron** — magnesium treatment balls the graphite into spheroids; near-steel strength with cast convenience (crankshafts, pipe). **Wrought iron** — nearly pure iron with slag fibers, the blacksmith's material — survives mostly in exam questions and ornamental work.

## Heat treatment

> [!summary]
> Steel's properties are set by which phases the iron-carbon system forms and how fast austenite is allowed to change. Heat into austenite, then choose the cooling: slow for soft, oil or water for hard, reheat to trade hardness back for toughness.

### Structures and phase transformations

The iron-carbon diagram's cast of characters:

- **ferrite (α)** — nearly pure BCC iron; soft, ductile, magnetic
- **cementite (Fe₃C)** — iron carbide; hard and brittle
- **pearlite** — the lamellar ferrite-cementite mixture formed at the **eutectoid**: 0.77-0.8% C, 727°C
- **austenite (γ)** — FCC iron, stable hot, dissolves carbon freely; the starting phase for all hardening
- **martensite** — carbon-trapped body-centered-tetragonal phase from quenching austenite; hardest, most brittle
- **bainite** — intermediate structure from interrupted cooling; **spheroidite** — globular carbides, softest high-carbon condition

Hypoeutectoid steels (below 0.8% C) show ferrite plus pearlite; hypereutectoid show pearlite plus carbide networks. The TTT (time-temperature-transformation) diagram maps which structure each cooling path produces — the quench must beat the pearlite "nose" to make martensite.

### Hardening and quenching

Heat 30-50°C into the austenite range, hold to soak, then quench faster than the critical cooling rate. Quench media by severity: **brine > water > oil > air** — and the gentler the medium that still hardens, the less distortion and crack risk. **Hardenability** — depth to which a section hardens — is what alloying buys (the Jominy end-quench test measures it); plain-carbon steel hardens a skin, 4340 hardens through. Cracking risk peaks with high carbon, sharp corners, and drastic quenches — the reason oil-hardening tool steels exist.

### Tempering and case hardening

As-quenched martensite is too brittle to use. **Tempering** — reheating below the critical range (150-650°C) — surrenders hardness gradually for toughness; springs temper high, cutting edges low. **Martempering** and **austempering** interrupt the quench to cut distortion (austempering yields bainite directly, no temper needed).

When only the skin must be hard: **case hardening**. **Carburizing** packs, gas-feeds, or liquid-feeds carbon into low-carbon steel at ~900°C, then hardens the case; **nitriding** diffuses nitrogen at ~500°C into alloy steels — no quench, minimal distortion, glass-hard case; **carbonitriding and cyaniding** blend the two; **flame and induction hardening** simply austenitize and quench the surface of a medium-carbon part — gear teeth and ways, hard outside, tough core.

### Annealing and normalizing

The softening family, distinguished by cooling path: **full annealing** — austenitize and furnace-cool; softest, coarse pearlite, best machinability for high-carbon grades. **Normalizing** — austenitize and *air*-cool; finer pearlite, stronger and more uniform than annealed, the usual pre-hardening condition. **Process (stress-relief) annealing** — subcritical heat that recrystallizes cold-worked material or relaxes welding stresses without phase change. **Spheroidize annealing** — long subcritical soak that balls the carbides for machinability of high-carbon steel.

## Nonmetallic and engineering materials

> [!summary]
> Beyond metals: polymers that trade strength for formability, ceramics that trade toughness for temperature, composites that split the difference — and corrosion, the tax collected on all of them, managed rather than abolished.

### Plastics and polymers

Two families by thermal behavior: **thermoplastics** soften on every reheat (polyethylene, PVC, nylon, acrylic, polycarbonate, PTFE) — formed by injection molding and extrusion, recyclable; **thermosets** cure once into a network and char rather than melt (epoxy, phenolic, polyester, bakelite) — moldings, adhesives, laminates. **Elastomers** stretch elastically by hundreds of percent; vulcanization cross-links rubber with sulfur. Selection notes the exam favors: nylon and PTFE for low-friction bushings, polycarbonate for impact glazing, phenolic for heat-resistant electrical parts.

### Ceramics, glass, refractories and composites

Ceramics are ionic-covalent compounds — alumina, silicon carbide, zirconia — hard, hot-strong, chemically inert, and brittle: strong in compression, unreliable in tension. **Refractories** line furnaces: acidic silica against acid slags, **basic** magnesite against basic slags, neutral chromite and fireclay in between — matching lining to slag chemistry is a stock question. **Glass** is amorphous silica, annealed to remove stresses or deliberately tempered to lock the surface in compression. **Composites** put a strong fiber in a tough matrix: GFRP, CFRP, and fiber-reinforced concrete; properties follow the rule of mixtures along the fibers, and the design pays for anisotropy.

### Corrosion and protection

Corrosion is electrochemistry: anode dissolves, cathode is spared, electrolyte closes the circuit. The galvanic series ranks metals — magnesium and zinc anodic (sacrificial), gold and platinum noble — and any dissimilar-metal couple in an electrolyte becomes a battery that eats the anodic member. Named forms the exam lists: uniform, **galvanic**, **pitting** (chlorides on stainless), crevice, intergranular (sensitized stainless welds), stress-corrosion cracking, erosion-corrosion, and **dezincification** of brass. Protection strategies: material selection, coatings (paint, **galvanizing** — zinc as both barrier and sacrificial anode), **cathodic protection** (sacrificial anodes or impressed current on pipelines and hulls), inhibitors in closed loops, and design that drains rather than traps moisture.

### Insulating and special materials; wood, rubber and others

Thermal insulators — glass wool, mineral wool, calcium silicate, expanded plastics — work by trapping still air; conductivity $k$ around 0.03-0.05 W/m·K against steel's ~50. Electrical insulation grades by temperature class (A 105°C through H 180°C), mica and porcelain at the hot end. **Wood** is nature's fiber composite — strong along the grain, seasoned to ~12-15% moisture for stability; **rubber** (natural and synthetic — neoprene for oil, nitrile for fuels, silicone for heat) seals and isolates vibration; cork, felt, leather, and gasket sheet fill the traditional joints of machine practice.

## Further study

Books, in the order a reviewer would reach for them:

- **Callister and Rethwisch, *Materials Science and Engineering: An Introduction*** — the standard text for structure, properties, and phase diagrams.
- **Avner, *Introduction to Physical Metallurgy*** — the classic for steels and heat treatment, closest to board phrasing.
- **Kalpakjian and Schmid, *Manufacturing Engineering and Technology*** — materials in processing context.
- **Capote and Mandawe reviewers (MDSP)** — steel numbers, alloy effects, and treatment recall drilled the exam's way.

Video, for topics that resist reading:

- **The Efficient Engineer** — stress-strain, fatigue, and material-property explainers with clean animation.
- **Steve Mould and Practical Engineering** — corrosion and material-failure demonstrations that stick.
- **AvE / This Old Tony** — hands-on heat-treating and hardness testing in shop context.
- **NPTEL Materials Science lectures** — full university treatment when a chapter needs depth.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
