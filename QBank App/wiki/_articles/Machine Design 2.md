# Machine Design 2

Where the first design course sizes the members that carry load, the second designs the elements that transmit motion: bearings that let shafts turn, gears and flexible drives that carry power between them, clutches and brakes that connect and stop it, flywheels that smooth it, and the vessels and joints that contain pressure. The course covers rolling-element bearing selection and life, journal bearings and lubrication theory, gear design across the spur-helical-bevel-worm family, belt and chain drives, clutches and brakes, and flywheel design, with design-for-manufacture woven through.

These elements carry the oldest engineering pedigrees. Leonardo sketched roller bearings; Euler and the capstan equation (1760s) still govern every belt drive; the involute tooth that Euler also analyzed became the universal gear profile because it forgives center-distance error; and Osborne Reynolds explained in 1886 why a rotating shaft can float on an oil wedge — hydrodynamic lubrication, the reason engine crankshafts survive. Modern standards (ISO 281 bearing life, AGMA gear ratings) are those classical results dressed in reliability statistics.

On the board, this material is the numerical backbone of Machine Design, Materials and Shop Practices (30%): belt tensions and capstan ratios, gear-train speeds and tooth loads, bearing life at the ten-percent failure line, brake torques, and flywheel energy — formula problems with one twist each, fast if the governing relation is recognized on sight.

## Belts, chains and wire ropes

> [!summary]
> Flexible elements carry power between distant shafts: belts by friction (the capstan law rules), chains by positive engagement (no slip, fixed ratio), wire ropes by tension over sheaves (bending stress rules).

### Flat and V-belts

Friction transmits the pull, so the two sides differ: tight tension $T_1$, slack $T_2$. The capstan (Euler) relation caps the ratio:

$$\frac{T_1}{T_2} = e^{f\theta} \qquad (\text{V-belt: } e^{f\theta/\sin(\beta/2)})$$

with $\theta$ the wrap angle in radians; the V-groove's wedging multiplies effective friction, which is the V-belt's whole advantage. Power and speed:

$$P = (T_1 - T_2)\,V \qquad V = \frac{\pi D N}{60}$$

At high speed, centrifugal tension $T_c = \rho' V^2$ (per unit-length mass) eats capacity — maximum power lands at $V = \sqrt{T_{max}/(3\rho')}$. Practical items: belt length and center-distance formulas, open versus crossed drives, slip and creep distinguished (slip is gross sliding; creep is the elastic crawl that makes the driven pulley run a fraction slow), and standard V sections A through E with multiple belts sharing load.

> [!example] Belt tensions from power
> A V-belt transmits 7.5 kW at a belt speed of 15 m/s with $e^{f\theta/\sin(\beta/2)} = 5$.
> $$T_1 - T_2 = \frac{P}{V} = \frac{7500}{15} = 500\ \text{N}, \qquad T_1 = 5\,T_2$$
> $$4T_2 = 500 \Rightarrow T_2 = 125\ \text{N}, \quad T_1 = 625\ \text{N}$$
> Two equations — the power difference and the friction ratio — solve every belt-tension question on the board.

### Chains and sprockets

The roller chain engages sprocket teeth positively: no slip, exact ratio, 95-98% efficiency, oil required. Geometry runs on **pitch** $p$: sprocket pitch diameter $D = \dfrac{p}{\sin(180^\circ/z)}$, chain speed $V = \dfrac{p\,z\,N}{60}$ (mm and rpm to m/min with care). Small sprockets suffer **chordal action** — the polygon's speed ripple — so practice keeps $z \geq 17$ (and odd-even tooth/link pairing spreads wear). Silent (inverted-tooth) chains trade cost for smoothness; multiple strands share load with a derating factor.

### Wire ropes

Rope designation counts strands × wires (6×19 hoisting, 6×7 haulage, more wires = more flexible); cores are fiber (flexible) or steel (strong, heat-resistant). Total rope load stacks dead load, acceleration ($F = \dfrac{W}{g}a$), and the **bending load** the sheave imposes — equivalent stress $\sigma_b = \dfrac{E\,d_w}{D_s}$ per wire, the term that makes sheave diameter a design variable (practice: $D_s \geq 40$-$60\,d_{rope}$ for hoists). Factors of safety run 5 (haulage) to 8-12 (elevators); drum and sheave grooves, fleet angle, and periodic discard criteria (broken-wire counts) fill the practice questions.

## Gears

> [!summary]
> Gears transmit power positively through conjugate teeth; the involute profile keeps the ratio exact even with center-distance error. Terminology, train ratios, and the Lewis tooth-strength form are the exam's three pillars.

### Gear geometry, types and terminology

The size currency is **module** $m = \dfrac{D}{z}$ (mm per tooth) — or diametral pitch $P_d = \dfrac{z}{D}$ in inch practice, with **circular pitch** $p_c = \pi m$ tying them together. Standard proportions (full-depth involute): addendum $= m$, dedendum $= 1.25m$, working depth $2m$, clearance $0.25m$; pressure angles 20° standard (14.5° legacy). Center distance of an external pair: $C = \dfrac{m(z_1 + z_2)}{2}$. The family by shaft arrangement: **spur** (parallel, straight teeth), **helical** (parallel, angled teeth — quieter, but axial thrust; herringbone cancels it), **bevel** (intersecting, cones), **worm** (crossed at 90°, screw meshing a wheel — big ratio in one stage, self-locking below the friction lead angle, bronze wheel against hardened steel), **rack** (infinite radius), and internal gears. Backlash is the deliberate looseness that lets teeth breathe and oil enter; interference on small pinions is relieved by undercutting or profile shift, with minimum tooth counts (~17 at 20°) to avoid it.

### Gear trains and ratios

Speed ratio follows tooth counts, inverting at each external mesh:

$$\frac{N_{driven}}{N_{driver}} = \frac{z_{driver}}{z_{driven}} \qquad \text{train value} = \prod \frac{\text{driver teeth}}{\text{driven teeth}}$$

**Idlers** change direction, not magnitude. Compound trains stack ratios on shared shafts; **epicyclic (planetary)** trains — sun, planets, ring, carrier — are solved by the tabulation (lock-and-roll) method or the formula $\dfrac{N_{sun} - N_{carrier}}{N_{ring} - N_{carrier}} = -\dfrac{z_{ring}}{z_{sun}}$, and they put big ratios and shared tooth loads in a small drum, which is why automatic transmissions are full of them.

> [!example] A compound train
> Gear A (20 T) drives B (60 T); on B's shaft, C (25 T) drives D (75 T). With A at 1,800 rpm:
> $$N_D = 1800 \times \frac{20}{60} \times \frac{25}{75} = 1800 \times \frac{1}{3} \times \frac{1}{3} = 200\ \text{rpm}$$
> Multiply driver-over-driven mesh by mesh; count external meshes for the final rotation sense.

### Gear strength and dynamics

The transmitted (tangential) load comes from power: $F_t = \dfrac{P}{V}$ with $V = \dfrac{\pi D N}{60}$; the separating load $F_r = F_t \tan\phi$. Tooth bending strength follows the **Lewis form**:

$$F_t = \sigma_d\, b\, y\, p_c \quad\text{(or } \sigma_d\, b\, m\, Y\text{)}$$

with face width $b$ (kept 9-13 m) and form factor $y$ from tooth count — the tooth modeled as a cantilever of parabolic strength. Dynamic effects enter through the Barth velocity factor $\left(\dfrac{3}{3+V}\right)$-style derations, and surface durability (pitting) through Buckingham's wear load $F_w = D_p\, b\, Q\, K$ — the check that usually governs hardened pairs. AGMA ratings systematize both with service, geometry, and reliability factors.

### Gear manufacturing and finishing

Generation (hobbing, shaping) dominates production; form milling serves the job shop; **shaving**, grinding, and lapping finish hardened teeth. Accuracy classes trade cost for speed and noise — and the exam likes the pairing logic: hardened pinion against softer wheel evens wear, since the pinion's teeth mesh more often by the ratio.

## Bearings and lubrication

> [!summary]
> Bearings referee the contest between load and motion. Rolling elements make life a statistics problem (the cube law of ISO 281); journal bearings make it a fluid-film problem (Reynolds' oil wedge); lubricants make both possible.

### Bearing types and selection

**Rolling-element**: deep-groove ball (the universal default; radial plus some thrust), angular-contact (combined loads, in preloaded pairs), cylindrical roller (high radial), tapered roller (heavy combined — wheel hubs), spherical (misalignment), needle (radial in thin space), thrust races. **Plain (journal/sleeve)**: quiet, cheap, damping, unlimited life if the film holds — the crankshaft's choice. Selection logic: speed and life favor rolling; shock, damping, and space favor plain.

### Rolling-element bearings and life

Life is statistical. The **basic rating life** — reached or exceeded by 90% of a population — follows the load-life law:

$$L_{10} = \left(\frac{C}{P}\right)^{k} \times 10^6\ \text{revolutions}, \qquad k = 3\ \text{(ball)},\ \frac{10}{3}\ \text{(roller)}$$

with $C$ the dynamic capacity and $P$ the equivalent load $P = XF_r + YF_a$. In hours: $L_h = \dfrac{L_{10}}{60N}$.

> [!example] Bearing life from load
> A ball bearing with $C = 30\ \text{kN}$ carries 6 kN at 1,500 rpm.
> $$L_{10} = \left(\frac{30}{6}\right)^3 = 125 \times 10^6\ \text{rev} \qquad L_h = \frac{125 \times 10^6}{60 \times 1500} = 1{,}389\ \text{h}$$
> The cube bites both ways: halving load gives eight times the life; a 26% overload halves it.

### Journal bearings and hydrodynamics

A rotating journal drags oil into the converging clearance and floats on the pressure wedge — **hydrodynamic lubrication**, full-film, metal never touching. The design variables assemble into the **Sommerfeld/bearing modulus** $\dfrac{\mu N}{p}$ (viscosity × speed ÷ unit load): high values ride the film, low values slide into **boundary lubrication** where additives fight wear — the bathtub friction curve (McKee) with its minimum at the transition. Working vocabulary: diametral clearance ratios ~0.001 mm/mm, eccentricity, length-to-diameter 0.5-2, bearing unit pressure $p = \dfrac{F}{LD}$, and **hydrostatic** bearings that buy the film with a pump when speed cannot make one.

### Lubricants and lubrication

Oil's ruling property is **viscosity** — resistance to shear — graded by SAE/ISO numbers and flattened against temperature by the **viscosity index**; multigrades (10W-40) behave thin cold and thick hot. Greases (oil in soap thickener, graded by NLGI consistency) lubricate where oil will not stay; solid films (graphite, MoS₂) survive extremes. Delivery systems run from splash and rings through pressure-fed circuits with coolers and filters; additives (anti-wear ZDDP, EP sulfur-phosphorus for hypoid gears, detergents, anti-foam) patch the boundary regime.

## Clutches and brakes

> [!summary]
> Both are friction torque devices — the clutch connects shafts gently, the brake stops them — and both compute the same way: normal force × friction × effective radius × surfaces.

The **plate clutch**'s torque, $n$ friction surfaces under axial force $F_a$:

$$T = n\,f\,F_a\,r_m$$

with $r_m$ the mean radius — $\dfrac{r_o + r_i}{2}$ under the **uniform-wear** assumption (the conservative, worn-in standard) or $\dfrac{2}{3}\dfrac{r_o^3 - r_i^3}{r_o^2 - r_i^2}$ for uniform pressure. **Cone clutches** multiply the normal force by $\dfrac{1}{\sin\alpha}$; centrifugal clutches engage with speed. Brakes reuse the algebra: **band brakes** are the capstan law again ($\frac{T_1}{T_2} = e^{f\theta}$, torque = $(T_1 - T_2)r$, self-energizing in one rotation sense), **block and internal-shoe (drum) brakes** balance moments on the shoe lever, and disc brakes are plate clutches gripped by calipers. Energy is the sizing reality: a stop converts $\frac{1}{2}I\omega^2$ into friction heat, and lining area is chosen by allowable $pV$ product as much as by torque.

## Flywheels and governors

> [!summary]
> The flywheel is kinetic-energy storage smoothing the speed *within* a cycle; the governor is a feedback controller holding mean speed *across* load changes. The exam contrasts them and computes the flywheel.

A flywheel of moment of inertia $I = mk^2$ (rim flywheels: $k \approx$ mean radius) exchanges energy with speed:

$$\Delta E = \frac{1}{2}I\left(\omega_1^2 - \omega_2^2\right) = I\,\omega_{mean}^2\,C_s$$

where the **coefficient of fluctuation** $C_s = \dfrac{\omega_1 - \omega_2}{\omega_{mean}}$ names the permitted ripple (punch presses ~0.1, generators ~0.005). Sizing reads the turning-moment diagram: the largest area between the torque curve and its mean is the $\Delta E$ the wheel must swallow. Rim stress caps the speed: $\sigma = \rho v^2$ for a free ring — cast iron rims stay below ~35 m/s, steel plates go faster. **Governors** (Watt, Porter, Hartnell — flyball mechanisms) throttle the prime mover as load shifts; their vocabulary of sensitivity, stability, isochronism, and **hunting** is definitional exam ground.

## Pressure vessels and thick cylinders

> [!summary]
> Thin shells average the stress across the wall; thick ones cannot. The membrane formulas with a joint efficiency serve boilers and tanks; Lamé's equations take over when the wall passes a tenth of the radius.

**Thin-walled** ($t < D/20$): hoop and longitudinal stresses

$$\sigma_h = \frac{pD}{2t} \qquad \sigma_l = \frac{pD}{4t}$$

— hoop doubles longitudinal, which is why cylinders split lengthwise and why the code formula $t = \dfrac{pD}{2\sigma_d E_j} + c$ carries the **joint efficiency** $E_j$ of the welded or riveted seam plus a corrosion allowance $c$. Spheres, stressed $\dfrac{pD}{4t}$ everywhere, are the efficient shape. **Thick cylinders** obey Lamé: maximum hoop stress at the bore,

$$\sigma_{h,max} = p\,\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$$

always exceeding the pressure itself; compounding (shrink fits) and autofrettage pre-compress the bore to fight it — gun-barrel technology serving hydraulic presses. Supports (saddles for horizontal drums, skirts for columns), heads (ellipsoidal, torispherical, hemispherical in descending stress order), and code hydrotest at 1.3-1.5× design pressure complete the practice picture.

## Welded and riveted joints

> [!summary]
> A joint is a load path with an efficiency: the fraction of the solid plate's strength that survives the holes or the weld throat.

**Riveted joints** (lap, butt; chain or zigzag pitch) fail four ways — rivet shear, plate tearing between holes, plate bearing, and edge shear — and the design checks each; **joint efficiency** is the least failure load over the solid plate's, the number the vessel formula consumes. **Welded joints** replace holes with fusion: butt welds carry plate strength at quality; **fillet welds** carry shear on the **throat** $t = 0.707\,h$ of leg $h$, so a length $L$ resists $F = 0.707\,h\,L\,\tau_d$. Eccentric weld groups add torsional shear vectorially — the classic bracket problem — and weld symbols on drawings are read as recall items.

## Further study

Books, in the order a reviewer would reach for them:

- **Faires, *Design of Machine Elements*** — the board's source for belts, gears, bearings, and the classical constants in the exam's own notation.
- **Shigley (Budynas and Nisbett), *Mechanical Engineering Design*** — modern treatments of bearing life, gear rating, and welded joints.
- **Black and Adams, *Machine Design*** — the older text behind many recycled items.
- **Capote and Mandawe, *Machine Design* reviewer** — solved board numericals keyed to Faires.

Video, for topics that resist reading:

- **The Efficient Engineer** — bearings, gears, and belt-drive explainers with exact engineering depth.
- **driving 4 answers** — gear trains and drivetrain elements made visual.
- **NPTEL Machine Design lectures** — full derivations of Lewis, Sommerfeld, and bearing-life theory.
- **How It's Made / factory channels** — gear hobbing, rope laying, and bearing assembly for the process questions.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
