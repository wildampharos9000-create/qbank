# Manufacturing and Industrial Processes

Between raw material and machined part lie the primary processes: metal poured into molds, squeezed through rolls and dies, and fused along joints. The course covers casting and foundry practice, the deformation family — forging, rolling, extrusion, drawing, sheet-metal work, powder metallurgy — and the welding and joining processes, each with its equipment, its defects, and its selection logic.

These are humanity's oldest industries wearing modern controls. Bronze was cast five thousand years before iron was machined; the blacksmith's hammer became the drop forge; and welding — barely a century old in its electric forms — replaced the rivet in a single generation of ships and pressure vessels. The engineering content is the matching game: every process has a geometry it loves, a material range it tolerates, a defect list it threatens, and a quantity at which it becomes the cheap choice.

Board coverage sits in Machine Design, Materials and Shop Practices (30%), almost entirely as recognition: name the casting defect, pick the forging operation, identify the welding process from its electrode and shielding — vocabulary questions that reward one careful pass through the catalog.

## Casting and foundry

> [!summary]
> Casting pours liquid metal into a shaped cavity and lets solidification do the forming — the route to complex shapes in one step. The mold, the pattern, the gating, and the shrinkage allowances are the craft; the defects are the exam.

### Patterns, cores and molds

The **pattern** is the cavity's template, oversized by the **allowances**: shrinkage (the shake-out rule per metal — about 1% for cast iron, 2% for steel), machining stock, draft for withdrawal, and distortion correction. Types: solid (loose), split, match-plate (production), cope-and-drag plates, and the expendable patterns of investment and full-mold processes. **Cores** — baked or chemically bonded sand shapes — form internal passages, seated on core prints and sometimes propped by chaplets that fuse into the casting. The sand mold itself: green sand (moist clay-bonded, cheapest, reusable), dry sand and skin-dried for heavy work, CO₂-sodium silicate and resin-bonded systems for precision; molding sand is graded by grain fineness, permeability (venting the steam), green strength, and refractoriness — properties in deliberate tension, since fine sand gives finish but chokes venting.

### Gating, risering and solidification

The liquid's path — pouring basin, **sprue** (tapered to keep the stream full), runner, **gates** — is sized to fill fast without turbulence, entraining neither air nor slag. Metal shrinks three times: liquid cooling, **solidification shrinkage** (the one that matters), and solid contraction. **Risers** — reservoirs of still-liquid metal — feed the solidification shrinkage; they must freeze *last*, which Chvorinov's rule arranges: solidification time grows with $(V/A)^2$, so risers are made compact of modulus larger than the sections they feed, and **chills** accelerate freezing where directional solidification needs a push. Directional solidification — freezing marching from far ends toward the riser — is the whole strategy of sound castings.

### Casting processes and equipment

Beyond sand: **shell molding** (resin-bonded shells, fine finish), **investment (lost-wax)** — wax patterns, ceramic shells, the route to turbine blades and jewelry-grade detail; **permanent mold** (gravity die) casting into reusable metal molds; **die casting** — metal injected under pressure, the high-volume zinc-aluminum process of thin walls and inserts; **centrifugal casting** spinning pipes and liners to density. Furnace roll call: the **cupola** (the foundry's coke-fired shaft furnace for iron), crucible, electric arc and induction furnaces for steels and precise alloys. Cleaning and finishing — shakeout, shot blasting, fettling of gates and fins — close the foundry loop.

### Casting defects and practice

The defect vocabulary, each with its cause: **blowholes and porosity** (trapped gas, wet or impermeable sand), **shrinkage cavities** (starved feeding — riser failure), **misrun and cold shut** (metal too cold or too slow, streams meeting without fusing), **hot tears** (restrained contraction while weak), **sand inclusions and scabs** (mold erosion), **swell and drop** (weak molds), mismatch (shifted cope and drag). The diagnosis pattern is fixed: gas defects blame sand and venting, shrinkage defects blame feeding, fusion defects blame temperature and gating — and the exam asks the mapping in both directions.

> [!example] Chvorinov's rule sizing a riser
> A plate casting has solidification modulus $V/A = 1.2$ cm. Chvorinov gives freezing time $t = B(V/A)^2$, so a cylindrical riser sized to modulus 1.5 cm freezes
> $$\frac{t_{riser}}{t_{casting}} = \left(\frac{1.5}{1.2}\right)^2 = 1.56$$
> — half again longer than the casting, staying liquid to feed the shrinkage. The practice rule of a riser modulus 1.2 times the casting's is this square law with margin.

> [!example] Press force for blanking
> Blanking a 60 mm × 40 mm rectangle from 2 mm steel of 300 MPa shear strength:
> $$F = L\,t\,\tau = (2 \times (60+40))\,(2)\,(300) = 200 \times 2 \times 300 = 120{,}000\ \text{N} = 120\ \text{kN}$$
> Perimeter, not area — the punched edge is a shear surface around the blank's outline, and shear-strength-times-cut-area is the whole computation.

## Forming, forging and other processes

> [!summary]
> Deformation processing squeezes solid metal to shape, hot or cold. Hot working refines and flows freely but scales and wanders dimensionally; cold working holds size and strain-hardens. Every process in the family is that trade at a different geometry.

### Forging

Working metal by localized compression — the process that aligns grain flow along the part's shape, which is why forged crankshafts and hooks outlast machined ones. The ladder: hand and **smith forging** (open dies), **drop forging** (impression dies under repeated hammer blows, flash squeezed out and trimmed), **press forging** (single squeeze, better for deep sections), **upset forging** (gathering bolt heads from bar). Operations vocabulary: drawing out (lengthening), upsetting (thickening), fullering, edging, swaging, punching. Forgeable metals need ductility at temperature — steels forge near 1,100-1,250°C, finishing above the recrystallization floor so the grain stays refined.

### Rolling, extrusion and drawing

**Rolling** — the mill's process — reduces thickness between rolls: hot rolling breaks down ingots to blooms, billets, and slabs, then to structural shapes, plate, and bar; cold rolling finishes sheet to gauge with strength and surface. Roll bite limits reduction per pass; two-high, three-high, four-high (backed working rolls), and cluster mills trade force for stand count. **Extrusion** pushes a billet through a die — direct or indirect — producing constant cross-sections aluminum lives by; hydrostatic and impact variants fill niches (toothpaste tubes are impact-extruded). **Drawing** pulls wire, rod, and tube through dies in tandem reductions, cold, with patenting anneals between; deep drawing (a sheet process despite the name) forms cups and shells with punch and die, its formability rationed by the drawing ratio.

### Sheet-metal and press work

The press-shop verbs: **shearing, blanking** (the piece is the product) versus **punching/piercing** (the hole is), with clearance a few percent of thickness deciding edge quality; **bending** with springback compensated by overbend, bend allowance computed on the neutral axis; **forming, embossing, coining** (the severest — surface detail under crushing pressure); progressive dies chaining operations at each stroke. Shear force arithmetic $F = L\,t\,\tau_{shear}$ — perimeter times thickness times shear strength — is the one press computation the exam sets.

### Powder metallurgy and special processes

The press-and-sinter route: powders blended, compacted in dies, **sintered** below melting so particles bond by diffusion — the source of self-lubricating porous bronze bearings, carbide tool tips, and gears too tedious to machine. Density and strength ride on compaction pressure and sintering practice; infiltration and sizing operations finish. The family's logic: no melting, no machining, near-net shapes, controlled porosity — economical exactly where those clauses pay.

## Welding and joining processes

> [!summary]
> Welding fuses parts into one piece — by arc, flame, resistance, or pressure. The process families, the electrode codes, and the defect list carry the exam's questions.

The arc family: **SMAW** (stick — flux-coated electrodes, the E6013/E7018 numbering where the first two digits are tensile strength in ksi, the third position, the last flux-and-current class), **GMAW/MIG** (continuous wire, gas-shielded, production speed), **GTAW/TIG** (tungsten electrode, separate filler, the precision process for stainless and aluminum), **SAW** (submerged arc under granular flux — long straight seams, boiler drums), **FCAW** (flux-cored wire). **Oxy-acetylene** welding and cutting run on flame chemistry: neutral, carburizing, and oxidizing flames near 3,200°C, with cutting a burn of iron in oxygen. **Resistance welding** — spot, seam, projection — fuses by $I^2Rt$ at clamped interfaces, the sheet-metal joining of car bodies. Solid-state kin (friction, forge welding) and the lower-temperature relatives — **brazing** above 450°C filler, **soldering** below, both wetting rather than melting the base — complete the joining spectrum with adhesives.

Weld geometry and defects: joint types (butt, lap, tee, corner, edge) and positions (flat through overhead, the 1G-4G codes); defect list — porosity (moisture, contamination), slag inclusion, **undercut** (excess current gouging the toe), **incomplete penetration and lack of fusion**, cracking (hydrogen, restraint — cured by preheat and low-hydrogen electrodes kept in ovens), distortion (unbalanced heat, tamed by sequence and fixturing). Inspection borrows the NDT kit — visual, penetrant, radiography for buried flaws — and the exam borrows the whole vocabulary.

## Further study

Books, in the order a reviewer would reach for them:

- **Kalpakjian and Schmid, *Manufacturing Engineering and Technology*** — the standard survey of every process above.
- **DeGarmo, Black and Kohser, *Materials and Processes in Manufacturing*** — the alternative standard, strong on casting and forming theory.
- **Campbell, *Castings Practice: The Ten Rules of Castings*** — the foundry's modern classic on gating and defects.
- **Capote and Mandawe reviewers (MDSP)** — the process-recognition items as the board asks them.

Video, for topics that resist reading:

- **This Old Tony** — welding processes explained with working footage and honest technique.
- **Practical foundry channels (VOGMAN, Luckygen)** — casting practice, gating, and defects visible in sand.
- **Weld.com** — SMAW/MIG/TIG technique and electrode selection from working welders.
- **How It's Made** — rolling, extrusion, and press work at production scale, one process per segment.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
