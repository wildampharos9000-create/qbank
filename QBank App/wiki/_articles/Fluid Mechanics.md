# Fluid Mechanics

A fluid cannot hold its shape: it deforms continuously under any shear, and that single property makes its mechanics different from a solid's. The course covers the properties of fluids; fluid statics — pressure, manometry, forces on submerged surfaces, buoyancy; the conservation equations of continuity, momentum, and energy with Bernoulli's equation at the center; pipe flow with the Darcy-Weisbach law and the Moody diagram; flow measurement; and the openings of dimensional analysis, boundary-layer theory, and compressible flow.

The subject's monuments span two millennia. Archimedes weighed the king's crown with buoyancy; Pascal established that pressure at a point pushes equally in all directions; Bernoulli tied pressure to speed in 1738; and Osborne Reynolds' dye experiment of 1883 drew the line — his dimensionless number — between orderly laminar flow and turbulence, the distinction that still organizes every pipe calculation. Engineering practice runs on these results daily: waterworks, pump stations, lubrication films, aircraft, and the piping that veins every plant.

On the Mechanical Engineer Licensure Examination the material serves two masters: direct questions in the mathematics-and-basics subject, and the working foundation for fluid machineries and plant piping in Industrial and Power Plant Engineering. The style is compact numericals — a manometer, a Bernoulli pair of points, a Reynolds number, a head loss — each one line once the governing equation is chosen.

## Fluid properties

> [!summary]
> Four numbers describe a fluid before it moves: density, specific weight, viscosity, and surface tension. Water's values anchor the lot.

### Density and specific gravity

- **density** $\rho = \dfrac{m}{V}$ — water 1000 kg/m³, air 1.2 kg/m³ at ambient
- **specific weight** $\gamma = \rho g$ — water $9.81\ \text{kN/m}^3$
- **specific gravity** $SG = \dfrac{\rho}{\rho_{water}}$ — mercury 13.6, the number that makes mercury manometers compact
- **specific volume** $v = \dfrac{1}{\rho}$

### Viscosity

Viscosity is a fluid's resistance to shear — Newton's law of viscosity defines it:

$$\tau = \mu \frac{du}{dy}$$

shear stress proportional to the velocity gradient, with **dynamic viscosity** $\mu$ (Pa·s) the constant. **Kinematic viscosity** $\nu = \dfrac{\mu}{\rho}$ (m²/s, or the stoke) appears wherever inertia and viscosity compete — inside the Reynolds number. Liquids thin with temperature; gases thicken. Fluids obeying Newton's law are **Newtonian** (water, air, oils); slurries, paints, and blood are not.

### Surface tension and other properties

**Surface tension** $\sigma$ (N/m) makes drops spherical and pulls liquid up capillaries ($h = \dfrac{4\sigma\cos\theta}{\gamma d}$ — rising for wetting water, depressed for mercury). **Vapor pressure** is the boiling threshold at a given temperature; local pressure falling below it causes **cavitation**, the bubble-collapse erosion that pump designers dodge. The **bulk modulus** ($\approx 2.2$ GPa for water) measures the slight compressibility that water hammer exploits.

## Fluid statics and pressure

> [!summary]
> A fluid at rest transmits pressure that grows linearly with depth. Everything in statics — manometers, gate forces, floating bodies — is that one relation applied with bookkeeping.

### Pressure-depth relations

$$p = \gamma h = \rho g h$$

measured from the free surface; 10.33 m of water or 760 mm of mercury equals one atmosphere. **Pascal's law** — pressure applied to a confined fluid transmits undiminished — is the hydraulic press: $\dfrac{F_2}{F_1} = \dfrac{A_2}{A_1}$, force multiplied by area ratio.

### Manometry and pressure measurement

A manometer converts pressure to column height. The reading rule: start at one end, **add $\gamma h$ going down, subtract going up**, arrive at the other end. A U-tube with mercury over water, a differential manometer between two pipes, an inclined tube stretching small readings — all fall to the same traverse.

> [!example] A U-tube manometer
> A U-tube on a water pipe shows mercury deflection $h = 250$ mm, with the water-mercury interface 400 mm below the pipe axis. Gauge pressure at the axis:
> $$p_A = \gamma_{Hg} h - \gamma_w(0.400) = 13.6 \times 9.81 \times 0.250 - 9.81 \times 0.400 = 33.4 - 3.92 = 29.4\ \text{kPa}$$
> Down adds, up subtracts, and the mercury leg carries its 13.6.

### Hydrostatic force and buoyancy

On a submerged plane surface: resultant $F = \gamma \bar{h} A$ (pressure at the centroid times area), acting below the centroid at the **center of pressure**, $y_{cp} = \bar{y} + \dfrac{I_c}{\bar{y}A}$ — the depth-weighting shifts the push downward, which is why dam gates hinge where they do. Curved surfaces split into a horizontal component (force on the vertical projection) and a vertical one (weight of the fluid above).

**Archimedes' principle**: buoyant force equals the weight of displaced fluid, $F_b = \gamma V_{disp}$. A body floats when it can displace its own weight before submerging; stability of floating bodies turns on the **metacenter** — stable while the metacentric height is positive. Hydrometers, ship drafts, and the crown problem are all this one principle.

## Fluid flow and energy equations

> [!summary]
> Three conservation laws run all of ideal flow: mass (continuity), energy (Bernoulli), and momentum (jet forces). Bernoulli is the exam's favorite equation in any subject.

### Continuity and Bernoulli

Mass conservation in a stream tube:

$$Q = A_1 V_1 = A_2 V_2$$

— half the area, twice the speed. Energy conservation along a streamline of ideal flow, in head form:

$$\frac{p_1}{\gamma} + \frac{V_1^2}{2g} + z_1 = \frac{p_2}{\gamma} + \frac{V_2^2}{2g} + z_2$$

pressure head, velocity head, elevation head — a constant total. Fast means low pressure: the airfoil, the carburetor, the shower curtain. With losses and machines the equation grows honest: $+h_{pump} - h_{turbine} - h_{loss}$ joins the right side, and it becomes the working energy equation of every piping problem. **Torricelli's theorem** is Bernoulli applied to a tank orifice: $V = \sqrt{2gh}$.

> [!example] Velocity from a pressure drop
> Water flows horizontally from a 100 mm pipe ($V_1 = 2$ m/s) into a 50 mm throat. Continuity: $V_2 = 2 \times (100/50)^2 = 8$ m/s. Pressure drop:
> $$\Delta p = \frac{\rho}{2}(V_2^2 - V_1^2) = \frac{1000}{2}(64 - 4) = 30\ \text{kPa}$$
> Area ratio squared sets the speed; the speeds squared set the pressure — the venturi in two lines.

### Jets, momentum and forces

Newton's second law for a steady stream:

$$F = \rho Q\,\Delta V$$

— the force to turn or stop a jet equals mass flow times velocity change, taken as vectors. A jet striking a fixed flat plate normally: $F = \rho Q V$; a vane turning the jet through 180° doubles it; a moving vane sees the *relative* velocity — the doorway to turbine blading. Nozzle reactions, pipe-bend anchor forces, and rocket thrust are the same equation pointed different ways.

### Drag, lift and compressible flow

Bodies in a stream pay $F_D = C_D\,\frac{\rho V^2}{2}A$ (drag) and collect $F_L = C_L\,\frac{\rho V^2}{2}A$ (lift) — coefficients from shape and Reynolds number; terminal velocity balances drag against weight. When speeds approach sound ($c = \sqrt{kRT}$, ~343 m/s in ambient air), density changes join the problem: the **Mach number** $M = V/c$ classifies subsonic, sonic, and supersonic regimes, and nozzles choke at the critical pressure ratio — the compressible preview the course closes with.

## Pipe flow and losses

> [!summary]
> Real pipes tax the flow. Reynolds number names the regime, Darcy-Weisbach prices the friction, and minor-loss coefficients bill the fittings.

### Reynolds number and flow regimes

$$Re = \frac{\rho V D}{\mu} = \frac{VD}{\nu}$$

Below ~2,000 the flow is **laminar** — layered, orderly, friction independent of roughness; above ~4,000 it is **turbulent** — mixing, eddying, the engineering norm; between lies transition. Laminar pipe flow obeys Hagen-Poiseuille exactly ($f = \dfrac{64}{Re}$); turbulence takes its friction factor from the **Moody diagram** as a function of $Re$ and relative roughness $\varepsilon/D$.

### Friction and head losses

The **Darcy-Weisbach equation**:

$$h_f = f\,\frac{L}{D}\,\frac{V^2}{2g}$$

— friction head grows with length, inverse diameter, and velocity squared. Waterworks practice also keeps **Hazen-Williams** ($V = 0.849\,C\,R^{0.63}S^{0.54}$, $C \approx 130$ for new cast iron) for water only. **Minor losses** bill each disturbance a velocity head: $h_m = K\dfrac{V^2}{2g}$ with K ≈ 0.5 for a sharp entrance, 1.0 for an exit, ~10 for a globe valve — or, equivalently, each fitting is an "equivalent length" of straight pipe.

> [!example] Head loss in a line
> Water at 2.5 m/s runs 200 m through a 150 mm pipe with $f = 0.02$:
> $$h_f = 0.02 \times \frac{200}{0.15} \times \frac{2.5^2}{2 \times 9.81} = 26.7 \times 0.3186 = 8.5\ \text{m}$$
> Pump sizing then owes static lift plus this friction head — the coupling into the energy equation.

### Pipe networks and channels

Pipes **in series** add head losses at common flow; **in parallel** split flow to equalize head loss — the hydraulic mirror of resistors, solved iteratively (Hardy Cross) in networks. **Open channels** flow by gravity with a free surface: Manning's equation $V = \dfrac{1}{n}R^{2/3}S^{1/2}$ (roughness $n$, hydraulic radius $R = A/P$, slope $S$) sizes canals and part-full sewers; best hydraulic sections maximize $R$ for the area.

## Flow measurement

> [!summary]
> Measurement converts a pressure difference, a velocity probe, or a crest height into flow rate — always through a coefficient that admits the real fluid.

### Differential-pressure meters

The **venturi** (smooth, $C_d \approx 0.98$), the **flow nozzle**, and the sharp **orifice plate** (cheap, $C_d \approx 0.61$) all read flow from Bernoulli across a constriction:

$$Q = C_d\,A_2\sqrt{\frac{2\,\Delta p/\rho}{1 - (A_2/A_1)^2}}$$

— the denominator's velocity-of-approach correction and the discharge coefficient are the difference between the ideal equation and a working instrument.

### Meter coefficients

The coefficient family the exam defines: **contraction** $C_c = \dfrac{A_{jet}}{A_{orifice}}$ (the vena contracta's shrinkage, ~0.62 sharp-edged), **velocity** $C_v \approx 0.98$ (friction's toll on Torricelli), and **discharge** $C_d = C_c \times C_v$ — measured jet trajectory or catch-tank tests recover them in the laboratory.

### Velocity and open-channel measurement

The **pitot-static tube** reads velocity from stagnation rise, $V = \sqrt{2g\,\Delta h}$; current meters and anemometers count rotations. Open channels use **weirs** — rectangular ($Q = 1.84\,L\,H^{3/2}$, Francis) and the 90° V-notch ($Q = 1.4\,H^{5/2}$) — where a crest height read once gives the flow, and the head exponent is the recall item.

## Further study

Books, in the order a reviewer would reach for them:

- **Giles, Evett and Liu, *Fluid Mechanics and Hydraulics* (Schaum's)** — the solved-problem bank closest to board phrasing.
- **White, *Fluid Mechanics*** — the standard text for concepts, Moody-chart work, and momentum problems.
- **Cengel and Cimbala, *Fluid Mechanics: Fundamentals and Applications*** — figures and worked examples that build intuition fast.
- **MATHalino hydraulics modules** — Philippine board-style statics and pipe-flow problems.

Video, for topics that resist reading:

- **The Efficient Engineer** — Bernoulli, boundary layers, and the Moody chart in tight animated essays.
- **Practical Engineering** — water hammer, open channels, and real waterworks contexts.
- **Michel van Biezen** — manometry through pipe-friction worked example playlists.
- **NPTEL Fluid Mechanics** — full-length derivations when a concept needs rebuilding.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
