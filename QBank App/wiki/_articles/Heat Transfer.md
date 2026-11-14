# Heat Transfer

Thermodynamics says how much heat must move; heat transfer says how fast, through what, and at what temperature cost. The course covers the three mechanisms — conduction through solids, convection between surfaces and fluids, radiation between surfaces at a distance — their combination into overall coefficients, and the heat-exchanger analysis that turns coefficients into equipment.

The laws arrived in the nineteenth century wearing their discoverers' names: Fourier's conduction law (1822) — flow proportional to the temperature gradient; Newton's cooling law for convection; and the Stefan-Boltzmann fourth-power law (1879-84) that prices radiation. Every boiler tube, condenser, insulation blanket, and electronics heatsink is these three laws composed — and the composition, the thermal-resistance series, behaves exactly like resistors, which is why the subject computes so cleanly.

Board items appear in both major technical subjects: conduction through composite walls and lagged pipes, film coefficients, LMTD sizing of exchangers, and radiation between surfaces — one governing law each, with the resistance chain as the universal method.

## Conduction

> [!summary]
> Heat diffuses down the temperature gradient through matter. Fourier's law prices it; resistance networks organize it; insulation exploits it in reverse.

### Conductivity concepts

**Fourier's law**, steady one-dimensional form:

$$Q = \frac{k\,A\,\Delta T}{x}$$

with **thermal conductivity** $k$ (W/m·K) the material's signature: copper ~385, steel ~50, water 0.6, insulation 0.03-0.05, air 0.026 — five orders of magnitude between conductor and insulator, all because still air trapped in a fibrous blanket barely conducts. Conductivity varies with temperature (metals fall, insulations rise), and anisotropy (wood, laminates) fills the conceptual questions.

### Plane and composite walls

Define **thermal resistance** $R = \dfrac{x}{kA}$ and Ohm's analogy takes over: resistances in series add, temperature drops divide in proportion, and

$$Q = \frac{\Delta T_{overall}}{\sum R} = U\,A\,\Delta T, \qquad \frac{1}{U} = \sum \frac{x_i}{k_i} + \frac{1}{h_i} + \frac{1}{h_o}$$

— the **overall coefficient** $U$ folding wall layers and both surface films into one number.

> [!example] A two-layer furnace wall
> A furnace wall: 115 mm firebrick ($k = 1.1$) backed by 230 mm insulating brick ($k = 0.25$), inner face 900°C, outer face 90°C, per square meter:
> $$R = \frac{0.115}{1.1} + \frac{0.230}{0.25} = 0.1045 + 0.920 = 1.025\ \text{K/W} \qquad Q = \frac{900 - 90}{1.025} = 790\ \text{W/m}^2$$
> The interface temperature falls out of the same chain: $900 - 790 \times 0.1045 = 817°C$ — the insulating brick takes nearly the whole drop, which is what it is for.

### Cylinders and insulation

A pipe's curvature stretches the path — the resistance of a cylindrical layer:

$$R = \frac{\ln(r_2/r_1)}{2\pi k L}$$

stacked for lagging exactly like plane layers. One counterintuitive result earns its exam slot: for small pipes and wires there is a **critical radius of insulation**, $r_c = \dfrac{k_{ins}}{h}$ — below it, adding insulation *increases* heat loss, because the growing outer surface gains convection faster than the added layer resists conduction. Economic insulation thickness balances lagging cost against the fuel it saves: each added centimeter buys less heat than the last (diminishing returns along the logarithm), so the optimum sits where the marginal peso of insulation equals the marginal peso of fuel over the payback period — a curve-crossing the exam sketches conceptually rather than computes. Surface temperature limits for personnel protection (touchable below about 60°C) often set the practical minimum before economics does.

## Convection, radiation and combined heat transfer

> [!summary]
> Convection moves heat with the fluid; radiation needs no medium at all. Each has a one-line law and a coefficient that hides the physics; combined problems add the mechanisms in parallel.

### Convection and film coefficients

**Newton's law of cooling**:

$$Q = h\,A\,(T_s - T_\infty)$$

with the **film coefficient** $h$ (W/m²·K) carrying all the fluid mechanics: free (natural) convection in air 5-25, forced air 25-250, forced water 500-10,000, boiling and condensing water 2,500-100,000 — orders of magnitude that explain why steam heats so fiercely and why fans exist. The dimensionless machinery behind $h$ — Nusselt number correlations in Reynolds and **Prandtl** numbers ($Nu = \dfrac{hL}{k}$, e.g. Dittus-Boelter $Nu = 0.023\,Re^{0.8}Pr^{0.4}$ for turbulent pipes) — appears at recognition depth: which numbers matter and what each compares.

### Radiation

Every surface above absolute zero radiates by **Stefan-Boltzmann**:

$$Q = \varepsilon\,\sigma\,A\,T^4, \qquad \sigma = 5.67 \times 10^{-8}\ \text{W/m}^2\text{K}^4$$

with **emissivity** $\varepsilon$ grading real surfaces against the blackbody (polished metal 0.05, oxidized steel ~0.8, most nonmetals 0.9+); Kirchhoff's law equates good absorbers with good emitters, and **view factors** apportion exchange by geometry. Net exchange between a small body and large surroundings: $Q = \varepsilon\sigma A(T_1^4 - T_2^4)$ — absolute temperatures, fourth powers, the two non-negotiables. Wien's displacement law ($\lambda_{max}T = 2898\ \mu\text{m}\cdot \text{K}$) explains why hot things glow red then white; radiation shields cut exchange by inserting low-emissivity layers — each shield roughly halving it.

> [!example] Radiation from a hot surface
> An oxidized steel surface ($\varepsilon = 0.8$), 2 m², at 400°C in a 30°C room:
> $$Q = 0.8 \times 5.67 \times 10^{-8} \times 2 \times (673^4 - 303^4) = 17.8\ \text{kW}$$
> Kelvin before fourth powers — the Celsius shortcut is the classic wrong-answer generator, and at these temperatures radiation outruns natural convection several times over.

> [!warning] Which mechanism governs
> Combined problems add mechanisms where they act in parallel (a hot surface loses by convection *and* radiation to the same room — sum the two) and chain them where they act in series (fluid film, wall, fluid film — sum the resistances). Adding what should be chained, or chaining what should be added, is the structural error behind most wrong answers; a one-line sketch of the heat path before any arithmetic settles it.

> [!tip] Estimate the controlling resistance first
> In a chain, the largest resistance owns the problem: a gas-side film at $h = 25$ beside a water-side film at $h = 5{,}000$ makes the gas side 200 times the resistance — the wall and water side barely matter, and fins go on the gas side for exactly this reason. Spotting the controlling resistance turns many multi-layer questions into one-layer arithmetic within exam accuracy.

## Heat exchangers

> [!summary]
> An exchanger is area sold at a temperature difference. LMTD sizes it when terminal temperatures are known; effectiveness-NTU rates it when they are not.

### Types and configuration

By flow arrangement: **parallel flow** (both streams enter together — temperature gap collapses fast), **counterflow** (opposed — sustains the difference, least area for the duty, permits the cold stream to leave hotter than the hot stream leaves), **crossflow** (economical ducting), and by construction: double-pipe, **shell-and-tube** (the industrial default — baffles, passes, tube pitch), plate exchangers (compact, serviceable), and the direct-contact and regenerative kinds. **Fouling factors** add resistance for the scale and film that service deposits — the design margin between clean and dirty $U$.

### Sizing and performance with LMTD

The design equation:

$$Q = U\,A\,\Delta T_{lm}, \qquad \Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$$

the **log-mean temperature difference** of the two terminal differences (a correction factor derates it for multi-pass and crossflow geometries; it equals the arithmetic mean within a few percent when the two differences are close, and equals either one when they are equal — condensers and evaporators, where one stream holds constant temperature).

> [!example] LMTD sizing
> Oil cools from 90°C to 50°C against water heated 25°C to 40°C in counterflow, duty 120 kW, $U = 350\ \text{W/m}^2\text{K}$.
> $$\Delta T_1 = 90 - 40 = 50, \quad \Delta T_2 = 50 - 25 = 25 \qquad \Delta T_{lm} = \frac{50 - 25}{\ln(50/25)} = 36.1\ \text{K}$$
> $$A = \frac{Q}{U\,\Delta T_{lm}} = \frac{120{,}000}{350 \times 36.1} = 9.5\ \text{m}^2$$
> Terminal differences from the flow arrangement first — parallel flow's pairing would give a smaller LMTD and demand more area for the same duty.

### LMTD and effectiveness

When outlet temperatures are unknown, the **effectiveness-NTU** method rates a given exchanger directly: effectiveness $\varepsilon = \dfrac{Q_{actual}}{Q_{max}}$, with $Q_{max} = C_{min}\,(T_{h,in} - T_{c,in})$ set by the smaller heat-capacity stream, and $\varepsilon$ a function of $NTU = \dfrac{UA}{C_{min}}$ and the capacity ratio. Energy balances close every problem either way: $Q = \dot{m}_h c_h \Delta T_h = \dot{m}_c c_c \Delta T_c$ — the check that catches most slips.

## Mass transfer

> [!summary]
> Mass diffuses down concentration gradients exactly as heat diffuses down temperature gradients — same mathematics, different diffusivity. One law and one analogy open the whole subject.

Where a temperature difference moves energy, a **concentration difference moves matter**: water evaporating into air, oxygen crossing into boiler condensate, carburizing carbon soaking into steel — the materials course's case hardening is mass transfer at furnace temperature. The governing relation is **Fick's law**, conduction's twin:

$$J = -D\,\frac{dC}{dx}$$

— flux proportional to the concentration gradient, with **diffusivity** $D$ (m²/s) playing conductivity's role (gas pairs ~$10^{-5}$, liquids ~$10^{-9}$, solids far smaller — why gases mix in seconds and steel carburizes in hours). Convective mass transfer mirrors Newton's cooling with a **mass-transfer coefficient**, and the **heat-mass analogy** (Lewis relation) lets one measured coefficient estimate the other — the working shortcut of cooling-tower and drying analysis, where both transfers happen on the same wet surface at once. The evaporative examples already met — the cooling tower's approach to wet-bulb, the psychrometric chart's constant-wet-bulb line — are simultaneous heat and mass transfer wearing plant clothes; a wet surface reads the wet-bulb temperature precisely because the two fluxes balance there. Boundaries with the benchmark curricula run through this territory rather than the exam's: mass transfer underlies distillation, humidification, and membrane processes, and its vocabulary — flux, diffusivity, transfer coefficient, the Sherwood number as the Nusselt analog — completes the transport-phenomena triad of momentum, heat, and mass on which chemical and mechanical engineering jointly stand.

## Further study

Books, in the order a reviewer would reach for them:

- **Holman, *Heat Transfer*** — the compact classic; its examples set the exam's difficulty.
- **Cengel and Ghajar, *Heat and Mass Transfer*** — the modern standard with the clearest figures.
- **Incropera, *Fundamentals of Heat and Mass Transfer*** — the depth reference for correlations.
- **Capote and Mandawe reviewers (IPE/PPE)** — board-phrased wall, pipe, and exchanger numericals.

Video, for topics that resist reading:

- **The Efficient Engineer** — conduction, convection, radiation, and exchanger essays with precise animation.
- **Michel van Biezen** — worked composite-wall and LMTD problem playlists.
- **NPTEL Heat Transfer** — full derivations of the correlations and NTU method.
- **The Engineering Mindset** — exchanger hardware walkthroughs matching the theory to the metal.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
