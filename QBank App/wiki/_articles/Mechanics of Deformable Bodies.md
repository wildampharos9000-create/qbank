# Mechanics of Deformable Bodies

Statics treats bodies as rigid; this course lets them stretch, twist, and bend — and asks whether they survive it, and by how much. Strength of materials, as the subject is equally known, covers simple stress and strain with the elastic constants, torsion of shafts, bending of beams with their shear and moment diagrams, and the buckling of columns under combined loading.

The subject's results were bought expensively. Galileo opened it in 1638 with the cantilever problem (and got the stress distribution wrong); Hooke's 1678 law of proportionality gave it an axiom; Euler's 1744 column formula waited a century for structures slender enough to need it; and Navier finally assembled the correct bending theory in 1826. The payoff is the working language of every structure and machine part: stress as intensity of load, strain as intensity of deformation, and the section properties that decide where material actually earns its keep.

Board questions appear in both technical subjects — direct stress-strain and torsion numericals in the basics, beam and shaft applications inside machine design. The template is constant: geometry to section property, load to internal force, quotient to stress, comparison to allowable stress, with the factor of safety refereeing.

## Simple stress and strain

> [!summary]
> Stress is force intensity, strain is deformation intensity, and for elastic materials the two are proportional. Three stress types — axial, shear, bearing — and four elastic constants carry the entire opening chapter.

### Axial stress and deformation

$$\sigma = \frac{P}{A} \qquad \varepsilon = \frac{\delta}{L} \qquad \sigma = E\,\varepsilon \quad\Rightarrow\quad \delta = \frac{PL}{AE}$$

The deformation formula $\delta = PL/AE$ is the workhorse: elongation grows with load and length, shrinks with area and stiffness ($E = 200$ GPa for steel). Members in series add deformations; parallel members share load by stiffness. Thermal strain joins by superposition, $\delta_T = \alpha L\,\Delta T$ (steel: $\alpha = 11.7 \times 10^{-6}/°C$) — and a restrained bar heated $\Delta T$ carries stress $\sigma = E\alpha\,\Delta T$ with no load applied at all, the classic statically-indeterminate opener.

> [!example] Elongation of a hanger rod
> A 12 mm steel rod, 2.5 m long, carries 15 kN.
> $$A = \frac{\pi}{4}(0.012)^2 = 1.131 \times 10^{-4}\ \text{m}^2 \qquad \sigma = \frac{15{,}000}{1.131 \times 10^{-4}} = 132.6\ \text{MPa}$$
> $$\delta = \frac{PL}{AE} = \frac{15{,}000 \times 2.5}{1.131 \times 10^{-4} \times 200 \times 10^9} = 1.66\ \text{mm}$$
> Stress against yield first (safe for structural steel), then stretch — the two questions every axial member answers.

### Shear and bearing stress

**Shear stress** acts parallel to the section: $\tau = \dfrac{V}{A_s}$ — rivets and bolts in single or **double shear** (two planes, twice the area), punched holes shearing the plate around the punch perimeter. **Bearing stress** is contact crushing on the projected area, $\sigma_b = \dfrac{P}{t\,d}$ for a pin in a plate. A bolted joint is checked three ways — bolt shear, plate bearing, plate tension at the weakest net section — and the least of the three capacities rates the joint, exactly as the riveted-joint efficiency of pressure-vessel practice.

### Elastic constants and material response

The constant family: **E** (Young's modulus — axial stiffness), **G** (shear modulus), **K** (bulk), and **Poisson's ratio** $\nu$ — lateral contraction over axial stretch, ~0.3 for metals — tied together by

$$E = 2G(1 + \nu)$$

so any two determine the rest (steel: $G \approx 77$ GPa). The stress-strain curve's landmarks — proportional limit, yield, ultimate, rupture, and the resilience and toughness areas beneath it — translate directly from the materials course; **working stress** = strength over factor of safety closes every problem.

### Stress states

An axial pull is not purely axial inside the material: on a plane at angle $\theta$, normal and shear components appear, peaking in shear at 45° with $\tau_{max} = \sigma/2$ — why ductile tension specimens fail on 45° cup-and-cone planes and brittle chalk twists break on 45° helices. Biaxial states (thin-walled vessels: hoop $\dfrac{pD}{2t}$, longitudinal $\dfrac{pD}{4t}$) and the general plane-stress transformation belong to Mohr's circle, met fully in machine design; here the exam wants the 45°-shear insight and the vessel pair.

## Torsion

> [!summary]
> Twisting a shaft shears it, worst at the surface. One formula pair — stress and angle of twist — plus the power-torque link covers every board torsion item.

For a circular shaft under torque $T$:

$$\tau_{max} = \frac{T\,r}{J} = \frac{16\,T}{\pi d^3}\ \text{(solid)} \qquad \theta = \frac{T L}{J G}, \quad J = \frac{\pi d^4}{32}$$

Stress varies linearly from zero at the axis — material near the center is idle, which is the hollow shaft's argument: removing the lazy core saves weight at slight strength cost, with $J = \dfrac{\pi(d_o^4 - d_i^4)}{32}$. Power connects through $P = \dfrac{2\pi T N}{60}$, making "power at rpm to shaft diameter" a three-step chain. Close-coiled helical springs are torsion in disguise — the wire twists as the coil deflects — which is why spring formulas carry shear stress, met already in machine design.

> [!example] Twist of a drive shaft
> A 50 mm solid shaft, 1.8 m long, carries 2 kN·m. With $G = 77$ GPa:
> $$J = \frac{\pi (0.05)^4}{32} = 6.14 \times 10^{-7}\ \text{m}^4 \qquad \tau = \frac{2000 \times 0.025}{6.14 \times 10^{-7}} = 81.5\ \text{MPa}$$
> $$\theta = \frac{2000 \times 1.8}{6.14 \times 10^{-7} \times 77 \times 10^9} = 0.0762\ \text{rad} = 4.4^\circ$$
> Stress and stiffness are separate verdicts — a shaft can pass one and fail the other, and transmission practice often limits twist before strength.

## Beams and bending

> [!summary]
> A loaded beam carries internal shear and moment that vary along its span; the moment bends it, stressing the outer fibers most. Diagrams locate the worst section; the flexure formula prices it.

The analysis sequence is fixed. Reactions from statics; then the **shear diagram** (jumps at loads, slopes with distributed load) and **moment diagram** (slope equals shear, so the moment peaks where shear crosses zero — the single most used fact in the subject). Standard results worth memory:

- simply supported, center load: $M_{max} = \dfrac{PL}{4}$
- simply supported, uniform load: $M_{max} = \dfrac{wL^2}{8}$
- cantilever, end load: $M_{max} = PL$; uniform: $\dfrac{wL^2}{2}$

The **flexure formula** converts moment to stress through the section modulus $S = I/c$:

$$\sigma = \frac{M c}{I} = \frac{M}{S}$$

— tension one face, compression the other, zero at the neutral axis through the centroid. Section shape is everything: $I = \dfrac{bh^3}{12}$ for rectangles rewards depth cubed, and the I-beam exists to post material far from the axis. Transverse shear stress $\tau = \dfrac{VQ}{Ib}$ peaks *at* the neutral axis (1.5 V/A for rectangles) — maximum bending stress and maximum shear stress live at different points, a favorite conceptual check. Deflections follow standard cases ($\dfrac{PL^3}{48EI}$ center-loaded simple span, $\dfrac{5wL^4}{384EI}$ uniform, $\dfrac{PL^3}{3EI}$ cantilever tip) with stiffness $EI$ the currency throughout.

## Columns and combined loading

> [!summary]
> A short strut crushes; a slender column buckles — failing by geometry at a stress well below yield. Euler's formula rules the slender range, and eccentric loads bend while they compress.

**Euler's critical load** for an ideal pin-ended column:

$$P_{cr} = \frac{\pi^2 E I}{L_e^2}$$

with **effective length** $L_e$ encoding the ends: pinned-pinned $L$, fixed-fixed $0.5L$, fixed-pinned $0.7L$, fixed-free $2L$ — the flagpole is four times weaker than the pinned strut of its height. Validity is rationed by **slenderness ratio** $L_e/r$ (radius of gyration $r = \sqrt{I/A}$): Euler holds only while the critical stress stays below the proportional limit; shorter columns follow empirical laws (J.B. Johnson's parabola) down to simple crushing. Buckling happens about the axis of *least* $I$ — the yardstick bows the thin way — and doubling length quarters capacity, the inverse-square that makes bracing mid-height so profitable.

**Combined loading** superposes what each load causes alone: axial plus bending gives $\sigma = \dfrac{P}{A} \pm \dfrac{Mc}{I}$ — an eccentric load $P$ at offset $e$ being the standard case with $M = Pe$; one face doubles up, the other may relieve into tension, and the kern of a section marks the eccentricity beyond which tension appears (the middle-third rule of masonry). Shafts under bending plus torsion return the problem to Mohr's circle and the machine-design shaft formula — the two courses meeting at the same equation from opposite sides.

## Further study

Books, in the order a reviewer would reach for them:

- **Singer and Pytel, *Strength of Materials*** — the Philippine classroom standard; board items quote its notation and its problems.
- **Hibbeler, *Mechanics of Materials*** — the modern alternative with the clearest diagrams.
- **Timoshenko, *Strength of Materials*** — the classical depth reference.
- **MATHalino strength-of-materials modules** — Singer-style solved problems free online.

Video, for topics that resist reading:

- **The Efficient Engineer** — stress, bending, and buckling essays with the best animations in the field.
- **structurefree** — the long-running beam and Mohr's circle worked-problem channel.
- **Michel van Biezen** — axial, torsion, and beam playlists in board rhythm.
- **NPTEL Strength of Materials** — full derivations when the formula's origin matters.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
