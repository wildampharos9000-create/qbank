# Mechanical Engineering: Mechanics, Materials, Manufacturing & Machine Design Roadmap

A comprehensive, topic-by-topic collegiate curriculum guide covering all 13 core subjects in engineering graphics, mechanics, materials science, shop practice, manufacturing, machine design, and vibrations—arranged in logical study order.

---

# Part I: Engineering Graphics & Design Documentation

## 1. Engineering Drawing

### 1.1 Drafting Standards, Instruments, and Basics
* **Standards & Conventions:** ISO, ANSI/ASME Y14 series, paper sizes (A0–A4, ANSI A–E), title blocks, revision blocks, bill of materials (BOM), drawing scales (full, enlarged, reduced)
* **Alphabet of Lines:** Visible/object lines, hidden lines, centerlines, dimension/extension lines, cutting-plane lines, section lines, phantom lines, break lines, leader lines
* **Lettering & Sketching:** Single-stroke gothic lettering (vertical and inclined), freehand technical sketching, proportioning techniques

### 1.2 Geometric Constructions
* **Basic Constructions:** Bisecting lines and angles, dividing lines into equal parts, constructing regular polygons (inscribed/circumscribed)
* **Tangencies & Curves:** Lines tangent to circles, arcs tangent to lines and circles (ogees/reverse curves), constructing ellipses (concentric circle, four-center, trammel methods), parabolas, hyperbolas, involutes, cycloids, and spirals

### 1.3 Orthographic Projection (Multiview Drawing)
* **Projection Theory:** Glass-box concept, six principal views (front, top, right, left, rear, bottom), selection of necessary views
* **Projection Systems:** Third-angle projection (ASME/US) vs. first-angle projection (ISO/European) and standard projection symbols
* **View Alignment & Visibility:** Precedence of lines (visible > hidden > center), hidden-line conventions, runouts, fillets, rounds, conventional breaks, partial views, enlarged detail views

### 1.4 Auxiliary Views and Descriptive Geometry
* **Auxiliary Views:** Primary auxiliary views (height, width, depth) for inclined surfaces; secondary auxiliary views for oblique surfaces
* **Descriptive Geometry:** True length (TL) and bearing/slope of oblique lines, point view of a line, edge view and true shape/size (TS) of oblique planes, shortest distance between skew lines, piercing points, dihedral angles
* **Intersections and Developments:** Line of intersection between prisms, cylinders, cones, and pyramids; parallel-line, radial-line, and triangulation methods for sheet metal pattern developments

### 1.5 Sectional Views
* **Sectioning Fundamentals:** Cutting-plane lines, hatch/section lining patterns by material (cast iron, steel, brass, aluminum, concrete, wood)
* **Types of Sections:** Full sections, half sections, offset sections, aligned sections, broken-out sections, revolved sections, removed sections
* **Special Conventions:** Non-sectioned features (ribs, webs, spokes, shafts, bolts, pins, keys, ball bearings) when cut longitudinally

### 1.6 Pictorial Drawings
* **Axonometric Projection:** Isometric drawings (isometric vs. non-isometric lines, four-center ellipse method for isometric circles, isometric sections), dimetric, and trimetric projections
* **Oblique Projection:** Cavalier, cabinet, and general oblique drawings; positioning rules for circular and irregular features
* **Perspective Projection:** One-point, two-point, and three-point perspectives; horizon line, station point, vanishing points

### 1.7 Dimensioning, Fasteners, and Working Drawings
* **Dimensioning Rules:** Unidirectional vs. aligned systems, baseline/datum, chain, coordinate, and tabular dimensioning; dimensioning holes, counterbores, countersinks, spotfaces, chamfers, tapers, and arcs
* **Threaded Fasteners & Symbols:** Detailed, schematic, and simplified thread representations; Unified (UNC/UNF) and Metric thread callouts; standard welding and surface finish symbols
* **Working Drawings:** Detail drawings (individual parts), assembly drawings (general, outline, exploded, sub-assembly), balloon callouts, parts lists

---

## 2. Computer-Aided Drafting (CAD)

### 2.1 2D CAD Fundamentals
* **Workspace & Coordinate Systems:** World Coordinate System (WCS), User Coordinate System (UCS), absolute, relative, and polar coordinates; object snaps (OSNAP), ortho, polar tracking, grids
* **Draw & Modify Commands:** Lines, polylines, arcs, circles, ellipses, splines, polygons; move, copy, rotate, scale, mirror, trim, extend, fillet, chamfer, offset, rectangular/polar/path arrays, stretch
* **Organization & Annotation:** Layer management (color, linetype, lineweight, freeze/lock), hatching/gradients, text styles, dimension styles (DIMSTYLE), multileaders, tables
* **Reusable Content & Plotting:** Blocks, dynamic blocks, block attributes, external references (XREFs); Model Space vs. Paper Space (layouts), viewports, annotative scaling, CTB/STB plot styles

### 2.2 3D Parametric Solid Modeling
* **2D Sketching for 3D:** Geometric constraints (coincident, concentric, tangent, parallel, perpendicular, symmetric) and dimensional constraints; fully defined vs. under/over-defined sketches
* **Feature-Based Modeling:** Extrude (boss/cut), revolve, sweep (with guide curves), loft, boundary features, draft angles, shells, ribs, holes (Hole Wizard), fillets, chamfers, linear/circular/mirror feature patterns
* **Design Intent & Parametrics:** Reference geometry (planes, axes, coordinate systems), equations/global variables, design tables, configurations, feature tree management

### 2.3 Assembly Modeling
* **Assembly Constraints (Mates):** Standard mates (coincident, concentric, parallel, tangent, distance, angle), mechanical mates (gear, rack-and-pinion, cam, hinge, screw, slot), degrees of freedom (DOF)
* **Assembly Design Approaches:** Bottom-up vs. top-down (in-context) design, sub-assemblies, standard component libraries (Toolbox/Content Center)
* **Validation & Visualization:** Interference/clearance detection, collision detection, dynamic motion simulation, mass properties, exploded views, bill of materials (BOM)

### 2.4 Specialized CAD Modules & Documentation
* **Surface Modeling Basics:** Extruded, revolved, lofted, and boundary surfaces; trimming, knitting/stitching, thickening into solids
* **Sheet Metal CAD:** Base flange, edge flange, miter flange, hems, jogs, bends, K-factor and bend allowance, flat pattern generation
* **2D Drawing Generation from 3D:** Automated orthographic, projected, auxiliary, section, and detail views; associative dimensions, centermarks, ballooning
* **GD&T in CAD:** Geometric Dimensioning and Tolerancing (ASME Y14.5)—datum reference frames, feature control frames, form/orientation/location/runout tolerances, Maximum/Least Material Condition (MMC/LMC), limits and fits
* **Data Exchange & Rendering:** Neutral CAD formats (STEP, IGES, Parasolid, STL, DXF/DWG), photorealistic rendering, basic walkthroughs

---

# Part II: Engineering Mechanics

## 3. Statics of Rigid Bodies

### 3.1 Force Vectors and Particle Equilibrium
* **Vector Mechanics:** Scalars vs. vectors, parallelogram law, triangle rule, resolution into rectangular components in 2D and 3D
* **3D Vector Operations:** Cartesian vector notation ($\mathbf{i}, \mathbf{j}, \mathbf{k}$), direction cosines ($\cos\alpha, \cos\beta, \cos\gamma$), position vectors, unit vectors, dot product (angle between vectors and vector projection)
* **Equilibrium of a Particle:** Free-Body Diagrams (FBDs), springs ($F = ks$), cables and frictionless pulleys, coplanar ($\sum F_x = 0, \sum F_y = 0$) and 3D ($\sum \mathbf{F} = \mathbf{0}$) equilibrium

### 3.2 Force System Resultants
* **Moments:** Moment of a force about a point (scalar $M = Fd$ and vector $\mathbf{M} = \mathbf{r} \times \mathbf{F}$), Varignon's Theorem (Principle of Moments), moment of a force about a specified axis ($M_a = \mathbf{u}_a \cdot (\mathbf{r} \times \mathbf{F})$)
* **Couples & Reduction:** Moment of a couple, equivalent force-couple systems, wrench resultants (force and collinear couple)
* **Distributed Loads:** Reduction of rectangular, triangular, trapezoidal, and general functional loads $w(x)$ to a single resultant force acting at the centroid

### 3.3 Equilibrium of Rigid Bodies
* **Supports & Connections:** Idealizations and reaction forces/moments for rollers, pins, hinges, fixed supports, cables, smooth surfaces, ball-and-socket joints, journal/thrust bearings
* **Equations of Equilibrium:** 2D and 3D equilibrium ($\sum \mathbf{F} = \mathbf{0}, \sum \mathbf{M} = \mathbf{0}$), two-force and three-force members, static determinacy, redundancy, and improper constraints

### 3.4 Structural Analysis
* **Plane & Space Trusses:** Assumptions of simple trusses, Method of Joints, zero-force members, Method of Sections, compound trusses
* **Frames and Machines:** Pin-connected multi-force members, dismembering FBDs, internal pin reactions

### 3.5 Internal Forces and Cables
* **Beams:** Internal normal force ($N$), shear force ($V$), and bending moment ($M$); shear and moment equations; graphical relationships ($\frac{dV}{dx} = w$, $\frac{dM}{dx} = V$); Shear Force and Bending Moment Diagrams (SFD/BMD)
* **Cables:** Cables subjected to concentrated loads, parabolic cables (uniform horizontal load), catenary cables (uniform load along arc length)

### 3.6 Friction
* **Dry (Coulomb) Friction:** Static vs. kinetic friction ($F_s \le \mu_s N$, $F_k = \mu_k N$), angle of friction, tipping vs. slipping problems
* **Applications:** Wedges, square-threaded screws (self-locking, raising/lowering torque), flat belt friction ($T_2 / T_1 = e^{\mu \beta}$), thrust/collar bearings, journal bearings (friction circle), rolling resistance

### 3.7 Geometric Properties of Areas and Masses
* **Centroids & Center of Gravity:** Integration and composite-body methods for lines, areas, and volumes; Theorems of Pappus and Guldinus; fluid pressure on submerged flat and curved surfaces
* **Moments of Inertia:** Area moment of inertia ($I_x, I_y, J_O$), Parallel-Axis Theorem ($I = \bar{I} + Ad^2$), radius of gyration ($k = \sqrt{I/A}$), composite areas, product of inertia ($I_{xy}$), principal axes and Mohr's Circle for moments of inertia, Mass Moment of Inertia ($I_m$)

### 3.8 Virtual Work
* **Principle of Virtual Work:** Virtual displacement, virtual work for connected rigid-body systems, potential energy and stability of equilibrium (stable, unstable, neutral)

---

## 4. Dynamics of Rigid Bodies

### 4.1 Kinematics of Particles
* **Rectilinear Motion:** Position, velocity, acceleration ($v = ds/dt$, $a = dv/dt$, $a\,ds = v\,dv$); constant and variable acceleration; erratic motion ($s$-$t$, $v$-$t$, $a$-$t$, $a$-$s$, $v$-$s$ graphs)
* **Curvilinear Motion:**
  * Rectangular components ($x, y, z$) and projectile motion
  * Normal and tangential ($n$-$t$) components ($a_t = \dot{v}$, $a_n = v^2/\rho$)
  * Cylindrical and polar ($r$-$\theta$-$z$) components ($a_r = \ddot{r} - r\dot{\theta}^2$, $a_\theta = r\ddot{\theta} + 2\dot{r}\dot{\theta}$)
* **Constrained & Relative Motion:** Absolute dependent motion of connected particles (pulley systems), relative motion analysis using translating axes

### 4.2 Kinetics of Particles
* **Force and Acceleration:** Newton's Second Law ($\sum \mathbf{F} = m\mathbf{a}$) in rectangular, $n$-$t$, and cylindrical coordinates; central-force motion and orbital mechanics basics
* **Work and Energy:** Work of constant, variable, spring, and gravitational forces; Principle of Work and Energy ($T_1 + \sum U_{1-2} = T_2$); power and mechanical efficiency; conservative forces, potential energy, Conservation of Energy
* **Impulse and Momentum:** Linear impulse-momentum ($\mathbf{L}_1 + \int \mathbf{F}\,dt = \mathbf{L}_2$); conservation of linear momentum; central and oblique impact, coefficient of restitution ($e$); angular momentum and angular impulse; steady fluid streams and variable-mass systems (rockets, conveyor belts)

### 4.3 Planar Kinematics of Rigid Bodies
* **Types of Motion:** Rectilinear/curvilinear translation, rotation about a fixed axis ($\omega, \alpha$), general plane motion
* **Velocity Analysis:** Absolute motion analysis, relative velocity ($\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$), Instantaneous Center of Zero Velocity (ICZV)
* **Acceleration Analysis:** Relative acceleration ($\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} - \omega^2 \mathbf{r}_{B/A}$), motion relative to rotating axes (Coriolis acceleration $2\boldsymbol{\omega} \times \mathbf{v}_{\text{rel}}$)

### 4.4 Planar Kinetics of Rigid Bodies
* **Mass Moment of Inertia:** Radius of gyration, parallel-axis theorem, composite rigid bodies
* **Equations of Motion:** Translation ($\sum \mathbf{F} = m\mathbf{a}_G$), rotation about a fixed axis ($\sum M_O = I_O \alpha$), general plane motion ($\sum M_G = I_G \alpha$), rolling with and without slipping
* **Work and Energy:** Kinetic energy ($T = \frac{1}{2}mv_G^2 + \frac{1}{2}I_G\omega^2$), work of forces and couples, conservation of energy
* **Impulse and Momentum:** Linear and angular momentum of rigid bodies, conservation of momentum, eccentric impact of rigid bodies

### 4.5 Three-Dimensional Dynamics of Rigid Bodies *(Introductory/Advanced)*
* **3D Kinematics:** Rotation about a fixed point, angular velocity and acceleration vectors, general 3D motion
* **3D Kinetics:** Inertia tensor (moments and products of inertia), principal axes, angular momentum in 3D, Euler's equations of motion, steady precession and gyroscopic motion

---

## 5. Mechanics of Deformable Bodies (Strength of Materials)

### 5.1 Stress, Strain, and Mechanical Properties
* **Stress:** Average normal stress ($\sigma = P/A$), average shear stress ($\tau = V/A$), single vs. double shear, bearing stress ($\sigma_b = P/td$), allowable stress design, factor of safety (FS)
* **Strain:** Normal strain ($\epsilon$), shear strain ($\gamma$)
* **Material Behavior:** Stress-strain diagrams (ductile vs. brittle), proportional limit, elastic limit, yield strength (0.2% offset), ultimate strength, rupture; Hooke's Law ($E$), modulus of resilience and toughness, Poisson's ratio ($\nu$), shear modulus ($G = \frac{E}{2(1+\nu)}$), bulk modulus ($K$), generalized Hooke's Law

### 5.2 Axial Loading
* **Deformation:** Saint-Venant's principle, elastic axial deformation ($\delta = \int \frac{P(x)\,dx}{A(x)E(x)}$), superposition
* **Indeterminate & Thermal Systems:** Statically indeterminate axial members (force and displacement methods), thermal expansion ($\delta_T = \alpha \Delta T L$) and thermal stress, stress concentrations ($K_t$), inelastic/plastic axial deformation and residual stresses

### 5.3 Torsion
* **Circular Shafts:** Torsional shear strain and stress ($\tau = Tc/J$), angle of twist ($\phi = \int \frac{T(x)\,dx}{J(x)G(x)}$), power transmission ($P = T\omega$), solid vs. hollow shafts
* **Advanced Torsion:** Statically indeterminate shafts, stress concentrations at shoulder fillets, inelastic torsion, non-circular solid shafts (rectangular, elliptical), thin-walled closed tubes (shear flow $q = T/2A_m$, Bredt-Batho formula)

### 5.4 Bending
* **Shear & Moment Diagrams:** Review of SFD/BMD with distributed loads, point loads, and applied couples
* **Flexure:** Bending deformation, neutral axis, flexure formula ($\sigma = -My/I$), section modulus ($S = I/c$), economic beam sections
* **Special Bending:** Unsymmetric bending, composite beams (transformed-section method), reinforced concrete beams, curved beams (Winkler-Bach formula), inelastic bending and plastic hinge/moment ($M_p$)

### 5.5 Transverse Shear
* **Shear in Straight Beams:** Shear formula ($\tau = VQ/It$), shear stress distribution in rectangular, circular, and wide-flange (I-beam) cross-sections
* **Shear Flow:** Built-up members ($q = VQ/I$), sizing and spacing of nails, bolts, and welds; shear flow in thin-walled open sections and finding the **shear center**

### 5.6 Combined Loadings
* **Thin-Walled Pressure Vessels:** Cylindrical ($\sigma_1 = pr/t$, $\sigma_2 = pr/2t$) and spherical ($\sigma = pr/2t$) vessels, factor of safety against bursting
* **Combined Stress Analysis:** Superposition of normal and shear stresses from simultaneous axial, torsional, bending, transverse shear, and pressure loads; eccentric axial loading (kern of a section)

### 5.7 Stress and Strain Transformation
* **Plane Stress:** Stress transformation equations, principal stresses ($\sigma_1, \sigma_2$), principal planes, maximum in-plane shear stress ($\tau_{\max}$), absolute maximum shear stress (3D Mohr's circle)
* **Mohr's Circle:** Construction and interpretation for plane stress and plane strain
* **Strain Measurement:** Plane strain transformation, strain rosettes ($45^\circ$ rectangular and $60^\circ$ delta rosettes)

### 5.8 Deflection of Beams
* **Analytical Methods:** Elastic curve differential equation ($EI \frac{d^2v}{dx^2} = M(x)$), Double Integration Method, Macaulay's Method (singularity functions)
* **Geometric & Energy Methods:** Moment-Area Theorems (First and Second), Method of Superposition, Castigliano's Second Theorem, strain energy (axial, shear, torsion, bending), impact loading
* **Statically Indeterminate Beams:** Propped cantilevers, fixed-fixed beams, continuous beams (Three-Moment Equation)

### 5.9 Buckling of Columns
* **Ideal Columns:** Euler's buckling formula ($P_{cr} = \frac{\pi^2 EI}{(KL)^2}$), effective length factor ($K$) for pinned-pinned, fixed-free, fixed-fixed, and fixed-pinned ends, critical stress and slenderness ratio ($KL/r$)
* **Real & Eccentric Columns:** Secant formula for eccentric loading, inelastic buckling (tangent-modulus theory), empirical column formulas (AISC, Johnson's parabolic formula for intermediate columns)

---

# Part III: Materials, Shop Practice & Manufacturing

## 6. Materials Science and Engineering

### 6.1 Atomic Structure, Bonding, and Crystallography
* **Atomic Bonding:** Primary bonds (ionic, covalent, metallic), secondary bonds (van der Waals, hydrogen), bond energy vs. physical properties (melting point, stiffness, thermal expansion)
* **Crystal Structures:** Unit cells, Simple Cubic (SC), Body-Centered Cubic (BCC), Face-Centered Cubic (FCC), Hexagonal Close-Packed (HCP); coordination number, Atomic Packing Factor (APF), theoretical density, polymorphism/allotropy
* **Crystallographic Geometry:** Point coordinates, crystallographic directions $[uvw]$, crystallographic planes $(hkl)$ (Miller and Miller-Bravais indices), linear and planar densities, close-packed directions/planes
* **X-Ray Diffraction:** Bragg's Law ($n\lambda = 2d\sin\theta$) and crystal structure determination

### 6.2 Imperfections and Diffusion in Solids
* **Defects:** Point defects (vacancies, self-interstitials, substitutional/interstitial solid solutions, Hume-Rothery rules), line defects (edge, screw, and mixed dislocations; Burgers vector), interfacial defects (external surfaces, grain boundaries, twin boundaries), bulk/volume defects
* **Microscopy & Grain Size:** Optical/SEM/TEM basics, ASTM grain size number ($N = 2^{n-1}$)
* **Diffusion:** Vacancy and interstitial mechanisms, Fick's First Law (steady-state), Fick's Second Law (non-steady-state, error function solutions), Arrhenius temperature dependence ($D = D_0 e^{-Q_d/RT}$), industrial carburizing

### 6.3 Mechanical Properties, Dislocations, and Strengthening
* **Testing & Properties:** Engineering vs. true stress-strain, hardness tests (Brinell, Rockwell, Vickers, Knoop), impact testing (Charpy/Izod, ductile-to-brittle transition temperature—DBTT), fracture mechanics, fatigue, creep
* **Plastic Deformation:** Slip systems, resolved shear stress (Schmid's Law), twinning
* **Strengthening Mechanisms:** Grain-size reduction (Hall-Petch equation $\sigma_y = \sigma_0 + k_y d^{-1/2}$), solid-solution strengthening, strain hardening (cold work %), recovery, recrystallization, and grain growth

### 6.4 Phase Diagrams and Phase Transformations
* **Phase Equilibrium:** Solubility limit, phases, Gibbs Phase Rule ($P + F = C + N$), binary isomorphous systems, Lever Rule, nonequilibrium solidification (coring)
* **Invariant Reactions:** Eutectic, eutectoid, peritectic, monotectic, and congruent transformations
* **The Iron-Iron Carbide ($\text{Fe-Fe}_3\text{C}$) System:** $\alpha$-ferrite, $\gamma$-austenite, $\delta$-ferrite, cementite ($\text{Fe}_3\text{C}$), pearlite, ledeburite; hypoeutectoid, eutectoid, and hypereutectoid steels; proeutectoid phases
* **Kinetics & Heat Treatment:** Nucleation and growth (Avrami equation), Isothermal Transformation (TTT) diagrams, Continuous Cooling Transformation (CCT) diagrams; coarse/fine pearlite, spheroidite, bainite, martensite, tempered martensite
* **Industrial Heat Treating:** Full annealing, process annealing, stress-relief annealing, normalizing, spheroidizing, quenching media, tempering, hardenability (Jominy End-Quench Test), precipitation (age) hardening, surface/case hardening (carburizing, nitriding, carbonitriding, flame and induction hardening)

### 6.5 Engineering Materials and Corrosion
* **Ferrous Alloys:** Plain-carbon steels (low, medium, high), AISI/SAE numbering system, HSLA steels, tool steels, stainless steels (austenitic, ferritic, martensitic, duplex, PH), cast irons (gray, ductile/nodular, white, malleable, compacted graphite)
* **Non-Ferrous Alloys:** Aluminum (wrought/cast designations, temper codes), copper (brasses, bronzes), magnesium, titanium, nickel superalloys, refractory and noble metals
* **Ceramics & Glasses:** Crystal structures (AX, silicate), mechanical/thermal properties, glass transition, tempering, refractories, abrasives, advanced ceramics
* **Polymers:** Polymerization (addition, condensation), molecular weight and structure (linear, branched, cross-linked, networked), crystallinity, glass transition ($T_g$) vs. melting ($T_m$), thermoplastics, thermosets, elastomers, viscoelasticity
* **Composites:** Particle-reinforced (large-particle, dispersion-strengthened), fiber-reinforced (continuous/discontinuous, longitudinal/transverse rule of mixtures), structural composites (laminates, sandwich panels)
* **Corrosion & Degradation:** Electrochemical cells, standard EMF and galvanic series, polarization, passivation; forms of corrosion (uniform, galvanic, crevice, pitting, intergranular, selective leaching, erosion-corrosion, stress-corrosion cracking, hydrogen embrittlement); corrosion prevention (cathodic protection, coatings, inhibitors, material selection)

---

## 7. Workshop Theory and Practice

### 7.1 Workshop Safety, Organization, and Standards
* **Safety Protocols:** Occupational Safety and Health (OSH) rules, Personal Protective Equipment (PPE), machine guarding, lockout/tagout (LOTO), electrical safety, compressed gas cylinder handling
* **Housekeeping & Fire Safety:** 5S methodology, fire triangle, fire classes (A, B, C, D, K), extinguisher types and operation, first aid for shop injuries

### 7.2 Engineering Metrology and Layout
* **Linear & Angular Measurement:** Steel rules, calipers (outside, inside, hermaphrodite), Vernier calipers (metric and imperial), micrometers (outside, inside, depth), dial test indicators, Vernier height gauges, bevel protractors, sine bars
* **Gauging & Inspection:** Slip/gauge blocks (wringing), feeler gauges, radius/fillet gauges, screw pitch gauges, telescopic gauges, limit gauges (Go/No-Go plug and ring gauges), surface roughness comparators
* **Layout Practice:** Surface plates, scribers, dividers, trammels, center/prick punches, V-blocks, angle plates, layout dye, datum-based marking out

### 7.3 Benchwork and Hand Tools
* **Holding & Driving Tools:** Bench vises, pipe vises, C-clamps, parallel clamps; hammers (ball-peen, cross-peen, soft-faced mallets), screwdrivers, wrenches (open-end, box, combination, socket, torque, adjustable, Allen/hex keys), pliers
* **Hand Cutting & Shaping:** Hacksaws (blade pitch/TPI, set, material), files (cut types, coarseness, shapes, cross-filing and draw-filing), cold chisels (flat, cape, diamond-point, round-nose), hand scrapers
* **Hand Threading & Hole Finishing:** Taps (taper, plug, bottoming), tap drill size calculations, dies and die stocks, hand reamers, screw extractors

### 7.4 Sheet Metal Work
* **Materials & Gauges:** Galvanized iron (GI), black iron, tinplate, aluminum, copper, stainless steel; Brown & Sharpe (B&S) and US Standard sheet metal gauges
* **Operations & Equipment:** Tin snips (straight, aviation), squaring shears, box-and-pan brakes, slip-roll formers, stakes and hammers; cutting, bending, hemming, wiring, seaming (grooved, Pittsburgh, double seams), punching, pop and solid riveting

### 7.5 Metal Joining Practice (Foundations)
* **Soldering & Brazing:** Soft soldering vs. hard soldering/brazing, filler metals, fluxes, joint clearance, capillary action, heating methods
* **Oxy-Acetylene Welding & Cutting:** Equipment setup, regulators, hoses, torches, flame types (neutral, carburizing, oxidizing), welding techniques, oxy-fuel cutting principle
* **Shielded Metal Arc Welding (SMAW):** AC/DC welding machines, polarity (DCEP/DCEN), AWS electrode classification (e.g., E6010, E7018), striking/maintaining an arc, joint types (butt, lap, T, corner, edge), welding positions (1G–4G, 1F–4F), common weld defects

### 7.6 Carpentry, Patternmaking, Foundry, Forging, and Piping Basics
* **Woodworking & Patternmaking:** Hand saws, planes, wood chisels, wood joints; foundry patterns (solid, split, match-plate), core boxes, pattern allowances (shrinkage, draft, machining, shake, distortion)
* **Bench Foundry Practice:** Molding sands, flasks (cope and drag), ramming, gating systems, melting furnaces, pouring, fettling
* **Blacksmithing / Hand Forging:** Hearth/forge, anvil parts, tongs, swages, fullers; upsetting, drawing out, bending, punching, drifting, forge welding
* **Piping & Plumbing Practice:** Pipe schedules and nominal pipe size (NPS), pipe cutters, reamers, pipe threaders (NPT), fittings (elbows, tees, unions, couplings, reducers), valves, PTFE tape and pipe dope

---

## 8. Machine Shop Theory

### 8.1 Theory of Metal Cutting
* **Cutting Mechanics:** Orthogonal vs. oblique cutting, shear plane angle ($\phi$), chip thickness ratio ($r$), chip types (continuous, discontinuous, continuous with built-up edge—BUE, serrated)
* **Forces & Power:** Merchant's force circle (cutting force $F_c$, thrust force $F_t$, friction and shear forces), specific cutting energy, horsepower/kilowatt calculations
* **Cutting Tool Geometry & Materials:** Single-point tool nomenclature (back/side rake, end/side relief, end/side cutting-edge angles, nose radius); tool materials (carbon steel, HSS, cast cobalt, cemented carbides, cermets, ceramics, CBN, PCD)
* **Tool Wear, Life, & Fluids:** Flank wear, crater wear, Taylor's Tool Life Equation ($VT^n = C$), machinability ratings, cutting fluids (straight oils, soluble oils, synthetics, semi-synthetics) and application methods

### 8.2 Engine Lathe and Turning Operations
* **Lathe Construction:** Bed, headstock, spindle, quick-change gearbox, carriage (saddle, cross-slide, compound rest, apron), lead screw, feed rod, tailstock
* **Workholding:** 3-jaw universal chuck, 4-jaw independent chuck, collet chuck, faceplate, lathe dog and centers, mandrels, steady rest, follower rest
* **Operations & Calculations:** Facing, straight/step turning, chamfering, grooving, parting-off, knurling, drilling, boring, reaming; taper turning methods (compound rest, tailstock set-over, taper attachment, form tool); single-point thread cutting (gear train, threading dial, $60^\circ$ compound angle)
* **Machining Parameters:** Cutting speed ($V = \pi D N$), spindle RPM ($N$), feed rate ($f$), depth of cut ($d$), Material Removal Rate ($\text{MRR}$), machining time ($T_m$)

### 8.3 Drilling, Reaming, and Boring Machines
* **Drilling Machines:** Sensitive, upright, radial-arm, gang, and multi-spindle drill presses
* **Twist Drill Geometry:** Flute, helix angle, margin, web, chisel edge, point angle ($118^\circ$ standard), lip clearance
* **Operations:** Center drilling, drilling, reaming, counterboring, countersinking, spotfacing, tapping, trepanning; horizontal and vertical boring mills, jig borers

### 8.4 Milling Machines and Operations
* **Machine Types:** Horizontal (plain, universal) and vertical knee-and-column milling machines, bed-type mills, turret mills
* **Milling Mechanics & Cutters:** Conventional (up) milling vs. climb (down) milling; cutters (plain/slab, side-and-face, end mills, face mills, T-slot, dovetail, Woodruff, involute gear cutters)
* **Indexing & Dividing Head:** Direct (rapid), simple (plain), angular, compound, and differential indexing; helical/spiral milling lead calculations
* **Milling Parameters:** Tooth load (feed per tooth $f_t$), table feed ($f_m = f_t Z N$), approach/overtravel allowances, MRR, machining time

### 8.5 Shaping, Planing, Slotting, Broaching, and Sawing
* **Reciprocating Machines:** Horizontal shaper (crank-and-slotted-link quick-return mechanism, cutting-to-return stroke ratio), vertical slotter, double-housing and open-side planers
* **Broaching:** Internal (keyways, splines, holes) and external/surface broaching; broach tooth design (roughing, semi-finishing, finishing, rise per tooth)
* **Power Sawing:** Power hacksaws, vertical and horizontal band saws, circular cold saws, abrasive cutoff machines

### 8.6 Grinding and Abrasive Finishing
* **Grinding Wheels:** Abrasive types ($\text{Al}_2\text{O}_3$, $\text{SiC}$, CBN, diamond), ANSI standard wheel marking system (abrasive, grit size, grade, structure, bond type), wheel balancing, truing, and dressing
* **Grinding Machines:** Surface (horizontal/vertical spindle), cylindrical (external/internal), centerless (through-feed, in-feed), tool-and-cutter grinders
* **Superfinishing Processes:** Honing, lapping, superfinishing, polishing, buffing, tumbling/barrel finishing

### 8.7 CNC Machining Fundamentals
* **CNC Architecture:** Open-loop vs. closed-loop control, axis conventions (right-hand rule, 3-axis to 5-axis), machine zero vs. work zero (G54–G59), tool length and cutter radius compensation (G41/G42/G43)
* **G-Code & M-Code Programming:** Absolute (G90) vs. incremental (G91), rapid positioning (G00), linear/circular interpolation (G01/G02/G03), canned cycles (drilling, peck drilling, tapping, turning roughing), subprograms, CAD/CAM workflow

---

## 9. Manufacturing and Industrial Processes

### 9.1 Production Systems and Process Selection
* **Classification:** Job shop, batch, mass/flow, and continuous production; make-to-stock vs. make-to-order; Design for Manufacturing and Assembly (DFMA)

### 9.2 Metal Casting Processes
* **Solidification & Fluidity:** Pouring temperature, fluidity, Bernoulli's & continuity equations for gating, Chvorinov's Rule ($t_s = C_m (V/A)^n$), riser design, shrinkage allowances
* **Expendable-Mold Casting:** Green-sand and dry-sand casting, shell molding, vacuum molding, expanded polystyrene (lost-foam), investment (lost-wax) casting, plaster and ceramic-mold casting
* **Permanent-Mold Casting:** Gravity permanent-mold, slush casting, high-pressure die casting (hot-chamber and cold-chamber), squeeze casting, centrifugal casting (true, semi-centrifugal, centrifuging)
* **Casting Quality:** Furnaces (cupola, electric arc, induction, crucible), casting defects (misruns, cold shuts, shrinkage cavities, hot tears, blowholes), casting design guidelines

### 9.3 Bulk Deformation (Metal Forming)
* **Forming Fundamentals:** Cold, warm, and hot working; flow stress ($\bar{Y}_f = K \epsilon^n$), friction and lubrication in metalworking
* **Rolling:** Flat rolling (draft, bite angle, roll force, torque, power), shape rolling, ring rolling, thread rolling, roll-stand configurations (2-high, 4-high, cluster/Sendzimir)
* **Forging:** Open-die forging (barreling, shape factor), impression-die (closed-die) forging with flash, flashless/precision forging, heading/upsetting, swaging, coining, forging presses and hammers
* **Extrusion & Drawing:** Direct, indirect, hydrostatic, and impact extrusion; extrusion ratio and pressure; wire, rod, and tube drawing (area reduction, die angle, drawing force)

### 9.4 Sheet Metal Forming Processes
* **Shearing Operations:** Blanking, piercing/punching, notching, slitting, trimming, lancing; die clearance, cutting force ($F = S t L$), progressive and compound dies
* **Bending:** V-bending, edge bending, bend allowance, neutral axis shift, springback compensation, bending force
* **Deep Drawing & Others:** Cup drawing, Limiting Drawing Ratio (LDR), blank-holder force, defects (wrinkling, tearing, earing); stretch forming, spinning (conventional, shear, tube), roll forming, hydroforming, explosive/electromagnetic forming

### 9.5 Powder Metallurgy, Polymer, and Composite Processing
* **Powder Metallurgy (PM):** Powder production (atomization, reduction, electrolysis), blending, die compaction, isostatic pressing, sintering, sizing/coining, infiltration, Metal Injection Molding (MIM)
* **Polymer Processing:** Extrusion (pipes, films, sheets), injection molding (cycle, mold design, defects), blow molding (extrusion, injection, stretch), thermoforming, compression and transfer molding, rotational molding, calendering, foaming
* **Composite Manufacturing:** Open-mold (hand lay-up, spray-up), closed-mold (compression, Resin Transfer Molding—RTM), filament winding, pultrusion, prepreg lay-up and autoclave curing

### 9.6 Advanced Joining and Welding Processes
* **Fusion Welding:** SMAW, Gas Metal Arc Welding (GMAW/MIG), Flux-Cored Arc Welding (FCAW), Gas Tungsten Arc Welding (GTAW/TIG), Submerged Arc Welding (SAW), Plasma Arc Welding (PAW), Electroslag, Thermit
* **High-Energy & Resistance Welding:** Laser Beam Welding (LBW), Electron Beam Welding (EBW); Resistance Spot Welding (RSW), Seam Welding (RSEW), Projection Welding, Flash/Upset Welding
* **Solid-State Welding:** Cold welding, roll welding, friction welding, Friction Stir Welding (FSW), ultrasonic welding, diffusion bonding, explosion welding
* **Welding Metallurgy:** Heat-Affected Zone (HAZ), fusion zone, carbon equivalent, weldability, residual stresses and distortion, destructive and Non-Destructive Testing (NDT: VT, PT, MT, UT, RT, ET)

### 9.7 Non-Traditional Machining and Additive Manufacturing
* **Non-Traditional Machining:**
  * Mechanical: Ultrasonic Machining (USM), Water Jet (WJM), Abrasive Water Jet (AWJM), Abrasive Jet (AJM)
  * Thermal: Electrical Discharge Machining (sinker EDM and Wire-EDM), Laser Beam Machining (LBM), Electron Beam Machining (EBM), Plasma Arc Cutting (PAC)
  * Chemical & Electrochemical: Chemical Milling (CHM), Photochemical Machining (PCM), Electrochemical Machining (ECM), Electrochemical Grinding (ECG)
* **Additive Manufacturing (3D Printing):** Vat photopolymerization (SLA/DLP), Material Extrusion (FDM/FFF), Powder Bed Fusion (SLS, DMLS, SLM, EBM), Binder Jetting, Material Jetting, Directed Energy Deposition (DED), post-processing and support structures

### 9.8 Surface Engineering, Automation, and Quality Systems
* **Surface Treatments:** Mechanical cleaning (shot peening, sandblasting), chemical cleaning, electroplating, electroless plating, anodizing, hot-dip galvanizing, PVD/CVD, thermal spraying, organic coatings/powder coating
* **Manufacturing Automation:** Fixed, programmable, and flexible automation; Numerical Control, Industrial Robotics, Automated Material Handling (AGVs, AS/RS), Group Technology (GT), Cellular Manufacturing, Flexible Manufacturing Systems (FMS), Computer-Integrated Manufacturing (CIM), Industry 4.0
* **Quality & Operations:** Statistical Process Control (SPC—$\bar{X}$, $R$, $p$, $c$ charts), process capability ($C_p, C_{pk}$), Lean Manufacturing (Toyota Production System, Kanban, JIT, Kaizen, SMED, Poka-Yoke), Six Sigma (DMAIC)

---

# Part IV: Kinematics, Machine Design & Vibrations

## 10. Machine Elements (Kinematics & Dynamics of Machinery)

### 10.1 Fundamentals of Mechanisms and Mobility
* **Kinematic Definitions:** Links (binary, ternary, quaternary), kinematic pairs (lower pairs: revolute, prismatic, screw, cylindrical, spherical, planar; higher pairs: cam, gear), kinematic chains, mechanisms vs. machines
* **Mobility & Degrees of Freedom:** Gruebler's / Kutzbach's Equation ($M = 3(L - 1) - 2J_1 - J_2$), paradoxes and idle degrees of freedom
* **Linkages & Inversions:** Grashof's Law ($S + L \le P + Q$: crank-rocker, double-crank, double-rocker, change-point), inversions of four-bar and slider-crank mechanisms (Whitworth, crank-and-slotted-link quick-return, Scotch yoke, Oldham coupling)
* **Special Mechanisms:** Straight-line mechanisms (Watt, Chebyshev, Peaucellier, Hoeken), toggle mechanisms, steering mechanisms (Ackermann, Davis), intermittent motion (Geneva wheel, ratchet-and-pawl), universal (Hooke's/Cardan) joints and constant-velocity (CV) joints

### 10.2 Position, Velocity, and Acceleration Analysis
* **Position Analysis:** Graphical layouts, analytical vector-loop equations (complex-number method), transmission angle, dead-center/toggle positions, mechanical advantage
* **Velocity Analysis:**
  * Graphical velocity polygons (relative velocity method)
  * Instantaneous Centers of Velocity (IC), number of ICs ($N = n(n-1)/2$), Aronhold-Kennedy Theorem of Three Centers, velocity ratios via ICs
  * Analytical differentiation of vector loops
* **Acceleration Analysis:**
  * Graphical acceleration polygons (normal, tangential, and Coriolis acceleration components for sliding contacts on rotating links)
  * Analytical second-derivative vector-loop solutions

### 10.3 Cam Design and Analysis
* **Cam Fundamentals:** Classification of cams (disk/plate, cylindrical, translating) and followers (knife-edge, roller, flat-faced, spherical; radial vs. offset, translating vs. oscillating)
* **Follower Motion Programs (SVAJ Diagrams):** Fundamental Law of Cam Design (continuity of displacement, velocity, acceleration, finite jerk); constant velocity, parabolic (constant acceleration), Simple Harmonic Motion (SHM), cycloidal motion, modified trapezoidal, polynomial (3-4-5, 4-5-6-7) motions
* **Cam Sizing & Profile Synthesis:** Base circle, prime circle, pitch curve, pressure angle limits ($\le 30^\circ$ for translating followers), radius of curvature (avoiding undercutting/cusps), graphical and analytical cam profile generation

### 10.4 Gears and Gear Trains
* **Fundamental Law of Gearing:** Conjugate action, involute tooth geometry, base circle, pitch circle, pressure angle ($\phi$), module ($m$) and diametral pitch ($P_d$), addendum, dedendum, clearance, backlash
* **Meshing Geometry:** Path of contact, arc of contact, contact ratio ($m_p$), interference and minimum number of teeth to avoid undercutting
* **Gear Trains:** Simple gear trains (idler gears), compound gear trains, reverted gear trains, epicyclic (planetary) gear trains (tabular method and relative-velocity formula method), automotive differentials

### 10.5 Dynamic Force Analysis, Balancing, and Flywheels
* **Force Analysis of Mechanisms:** Static force analysis (superposition, graphical polygons, matrix formulation); dynamic force analysis using D'Alembert's Principle (inertia forces $-m\mathbf{a}_G$ and inertia torques $-I_G\boldsymbol{\alpha}$), shaking forces and shaking moments
* **Balancing of Rotating Masses:** Static balancing (single plane) vs. dynamic balancing (two correction planes), analytical and graphical (force and couple polygons) methods, field balancing basics
* **Balancing of Reciprocating Machinery:** Slider-crank piston acceleration harmonics, primary and secondary shaking forces and moments, balancing of inline multi-cylinder engines (2, 3, 4, 6-cylinder firing orders), V-engines, and radial engines
* **Flywheels:** Turning-moment ($T$-$\theta$) diagrams, maximum fluctuation of energy ($\Delta E$), coefficient of fluctuation of speed ($C_s$), sizing flywheel inertia ($I = \Delta E / (C_s \omega_{\text{avg}}^2)$)

---

## 11. Machine Design 1

### 11.1 Engineering Design Foundations
* **Design Methodology:** Problem definition, synthesis, analysis, optimization, safety, economics, liability; engineering codes and standards (ASME, AGMA, ASTM, AISI/SAE, ISO, ANSI, AWS)
* **Tolerances, Fits, and Reliability:** Preferred numbers (Renard series), unilateral/bilateral tolerances, ANSI/ISO limits and fits (clearance, transition, interference fits; hole-basis vs. shaft-basis), design factor ($n_d$) vs. factor of safety ($n$), probabilistic/reliability design

### 11.2 Static Failure Theories and Fracture Mechanics
* **Stress Concentrations:** Theoretical stress concentration factors ($K_t, K_{ts}$) for fillets, holes, grooves, and notches; localized yielding in ductile materials
* **Ductile Material Theories:** Maximum Shear Stress Theory (Tresca), Distortion Energy Theory (von Mises, $\sigma'$), Ductile Coulomb-Mohr Theory
* **Brittle Material Theories:** Maximum Normal Stress Theory (Rankine), Brittle Coulomb-Mohr Theory, Modified Mohr Theory
* **Linear Elastic Fracture Mechanics (LEFM):** Crack modes (I, II, III), stress intensity factor ($K_I = \beta \sigma \sqrt{\pi a}$), plane-strain fracture toughness ($K_{Ic}$), critical crack length

### 11.3 Fatigue Failure Under Variable Loading
* **Fatigue Fundamentals:** Stress-life ($S$-$N$) approach, strain-life approach, LEFM crack-growth (Paris's Law $da/dN = C(\Delta K)^m$); low-cycle vs. high-cycle fatigue
* **Endurance Limit ($S_e$):** Rotating-beam endurance limit ($S_e'$), Marin modifying factors ($k_a$ surface, $k_b$ size, $k_c$ loading, $k_d$ temperature, $k_e$ reliability, $k_f$ miscellaneous); finite-life strength ($S_f = aN^b$)
* **Notch Sensitivity:** Notch sensitivity ($q, q_s$) and fatigue stress concentration factor ($K_f = 1 + q(K_t - 1)$)
* **Fluctuating Stresses:** Mean stress ($\sigma_m$), alternating/amplitude stress ($\sigma_a$), stress ratio ($R$); failure criteria—Soderberg, Modified Goodman, Gerber, ASME-Elliptic, Langer first-cycle yield check
* **Complex Fatigue:** Combined multiaxial fluctuating stresses (von Mises $\sigma'_a$ and $\sigma'_m$), cumulative fatigue damage (Palmgren-Miner Linear Damage Rule $\sum n_i/N_i = 1$)

### 11.4 Design of Shafts and Shaft Components
* **Shaft Layout & Loading:** Gear/pulley/bearing placement, 3D bending moment and torque diagrams, shoulder fillets, retaining grooves
* **Shaft Stress Design:** Static yielding check, fatigue design equations (DE-Goodman, DE-Gerber, DE-ASME Elliptic, DE-Soderberg), ASME Code for Transmission Shafting
* **Deflection & Critical Speeds:** Lateral deflection and slope limits at gears and bearings, torsional windup; critical speeds of rotating shafts (Rayleigh's equation, Dunkerley's equation)
* **Shaft Components:** Parallel/square/flat keys, tapered/Woodruff keys (shear and crushing failure checks), splines, dowel/shear pins, setscrews, retaining rings, shrink and press fits (contact pressure and torque capacity)

### 11.5 Power Screws, Threaded Fasteners, and Non-Permanent Joints
* **Thread Standards:** Unified (UNC/UNF/UNEF) and Metric (M) thread profiles, tensile-stress area ($A_t$), root/pitch/major diameters
* **Power Screws:** Square, Acme, and Buttress threads; torque to raise ($T_R$) and lower ($T_L$) loads, collar friction, self-locking condition ($\mu > \tan\lambda$), efficiency ($e$), thread bearing/shear/buckling stresses
* **Bolted Tension Joints:** Bolt stiffness ($k_b$), member/frustum stiffness ($k_m$), joint stiffness constant ($C = k_b / (k_b + k_m)$), bolt preload ($F_i$) and torque-preload relation ($T = K F_i d$), static yielding, joint separation factor ($n_0$), fatigue loading of preloaded bolts, gasketed joints
* **Bolted & Riveted Shear Joints:** Centroid of fastener group, direct (primary) shear, torsional (secondary) shear under eccentric in-plane loading; bolt tearing, bearing, and shear checks; eccentric out-of-plane (bracket) loading

### 11.6 Welding, Bonding, and Permanent Joints
* **Welded Joints:** Butt and fillet welds, AWS welding symbols, throat thickness ($t = 0.707h$), parallel and transverse fillet welds
* **Eccentrically Loaded Welds:** Treating welds as a line—unit polar moment of inertia ($J_u$) for torsion and unit moment of inertia ($I_u$) for bending; static strength (AISC/AWS allowable stresses) and fatigue strength of welds
* **Adhesive & Riveted Joints:** Lap, scarf, and stepped adhesive joints (peel vs. shear stress), structural hot/cold riveting

### 11.7 Mechanical Springs
* **Helical Compression Springs:** Spring index ($C = D/d$), Wahl ($K_W$) and Bergsträsser ($K_B$) shear stress correction factors, spring rate ($k = d^4 G / 8 D^3 N_a$), end types (plain, ground, squared), solid height, clash allowance, stability/buckling, surge frequency, static and fatigue design (Zimmerli data)
* **Other Spring Types:** Helical extension springs (initial tension, end-hook bending/torsion stresses), helical torsion springs (bending stress, angular deflection), multi-leaf (laminated) springs (nipping, graduated vs. full-length leaves), Belleville (conical disk) springs, torsion bars, spiral springs

---

## 12. Machine Design 2

### 12.1 Rolling-Contact Bearings
* **Bearing Types & Selection:** Deep-groove ball, angular-contact, self-aligning, thrust ball; cylindrical, tapered, spherical, and needle roller bearings
* **Life & Load Ratings:** Fatigue life ($L_{10}$), Catalog Basic Dynamic Load Rating ($C_{10}$), load-life equation ($F L^{1/a} = \text{const}$), Weibull reliability adjustment ($R > 90\%$), static load rating ($C_0$)
* **Combined & Variable Loading:** Equivalent radial load ($P = X V F_r + Y F_a$), tapered roller bearing induced thrust, variable-load equivalent cubic/10/3-mean load, application factors, mounting fits, enclosures, and lubrication

### 12.2 Lubrication and Journal Bearings
* **Lubrication Regimes:** Hydrodynamic (thick-film), hydrostatic, elastohydrodynamic (EHL), boundary, and solid-film lubrication; Stribeck curve, viscosity (absolute $\mu$, kinematic $\nu$, SAE/ISO VG grades, viscosity index)
* **Hydrodynamic Theory:** Petroff's Equation (lightly loaded concentric bearing), Reynolds Equation for 1D/2D pressure distribution
* **Design of Journal Bearings:** Raimondi and Boyd design charts, Sommerfeld number ($S = (r/c)^2 \mu N / P$), minimum film thickness ($h_0$), eccentricity ratio ($\varepsilon$), coefficient of friction, power loss, oil flow ($Q$) and side leakage ($Q_s$), thermal balance and temperature rise ($\Delta T$), boundary-lubricated bushings ($PV$ limits)

### 12.3 Spur and Helical Gears
* **Force Analysis:** Transmitted/tangential load ($W^t$), radial separating load ($W^r$), axial thrust load ($W^a$ for helical gears), pitch-line velocity ($V$), efficiency
* **Bending Strength:** Lewis bending equation, Lewis form factor ($Y$), Barth velocity factor; AGMA Bending Stress Equation ($\sigma = W^t K_o K_v K_s \frac{P_d}{F} \frac{K_m K_B}{J}$) and Allowable Bending Stress ($S_t$ with $Y_N, K_T, K_R$)
* **Contact (Pitting) Strength:** Hertzian contact stress, AGMA Contact Stress Equation ($\sigma_c = C_p \sqrt{W^t K_o K_v K_s \frac{K_m}{d_P F} \frac{C_f}{I}}$) and Allowable Contact Stress ($S_c$ with $Z_N, C_H, K_T, K_R$)
* **Gear Design & Materials:** Bending safety factor ($S_F$) vs. pitting safety factor ($S_H$), helical gear geometry (normal vs. transverse plane, virtual number of teeth), gear steels, surface hardening, lubrication

### 12.4 Bevel and Worm Gears
* **Bevel Gears:** Straight, spiral, Zerol, and hypoid bevel gears; pitch cone angles, mean pitch radius, force analysis ($W^t, W^r, W^a$), AGMA bending and contact stress ratings, mounting and bearing loads
* **Worm Gearing:** Single and multi-start worms, lead ($L$), lead angle ($\lambda$), pitch diameters, velocity ratio, force analysis including sliding friction, efficiency ($e$), self-locking condition, AGMA wear/strength capacity, thermal heat dissipation (natural vs. fan-cooled housings)

### 12.5 Flexible Mechanical Elements
* **Flat Belts & V-Belts:** Belt geometry, open vs. crossed drives, arc of contact ($\theta_d$), tension ratio with centrifugal tension ($\frac{F_1 - F_c}{F_2 - F_c} = e^{f\phi}$), initial tension ($F_i$), classical/narrow V-belt selection (rated power, correction factors, service factors, belt life)
* **Timing Belts & Roller Chains:** Synchronous timing belts; ANSI roller chain numbering, chordal (polygonal) action, horsepower ratings (link-plate fatigue, roller-bushing impact, pin-bushing galling), lubrication types (I, II, III), multiple-strand factors
* **Wire Ropes:** Construction ($6 \times 19$, $6 \times 37$, regular vs. Lang lay), tensile load, bending stress over sheaves/drums, bearing pressure ($p = 2F/dD$), fatigue life and static safety factors

### 12.6 Clutches, Brakes, Couplings, and Flywheels
* **Brakes & Clutches Fundamentals:** Torque capacity, actuation force, stopping time and revolutions, kinetic energy absorbed, thermal capacity and temperature rise ($\Delta T = E / c m$)
* **Drum (Rim) Brakes & Clutches:** Internal expanding and external contracting hinged-shoe brakes; pressure distribution, self-energizing vs. de-energizing shoes, self-locking condition
* **Band Brakes:** Simple and differential band brakes, belt-friction torque relations, self-locking
* **Disk (Axial) & Cone Clutches/Brakes:** Uniform Wear Theory (worn-in) vs. Uniform Pressure Theory (new/rigid); single and multi-plate clutches, caliper disk brakes, cone clutch actuation and torque
* **Couplings & Flywheel Stresses:** Rigid (flange, sleeve), flexible (jaw, grid, gear, Oldham, chain), and fluid couplings; stresses in rotating thin and thick flywheel rims (centrifugal hoop stress, arm bending)

### 12.7 Pressure Vessels, Cylinders, and Machine Frames
* **Thick-Walled Cylinders:** Lamé's equations for radial ($\sigma_r$) and tangential/hoop ($\sigma_t$) stresses under internal and external pressure, longitudinal stress, open vs. closed ends
* **Compound Cylinders & Rotating Disks:** Shrink-fit compound cylinders, interface pressure, autofrettage; stresses in solid and hollow rotating disks
* **ASME Pressure Vessel Design:** ASME Boiler and Pressure Vessel Code (BPVC) Section VIII Div. 1 basics—shell thickness, heads (hemispherical, ellipsoidal, torispherical, flat), joint efficiency ($E$), corrosion allowance, nozzle reinforcement, bolted flange gaskets
* **Machine Frames:** C-frames, press frames, crane hooks (curved beam stresses), cast iron vs. welded steel frame design, stiffening ribs

---

## 13. Vibration Engineering

### 13.1 Fundamentals of Mechanical Vibrations
* **Basic Concepts:** Importance of vibration analysis, classification (free/forced, undamped/damped, linear/nonlinear, deterministic/random), Degrees of Freedom (DOF)
* **Elements of Vibratory Systems:** Mass/inertia elements, spring/stiffness elements (translational, torsional, beam/shaft stiffness, series and parallel combinations), damping elements (viscous, Coulomb, structural/hysteretic), equivalent mass, stiffness, and damping
* **Harmonic Motion:** Vector/phasor representation, complex notation ($X e^{i\omega t}$), beat phenomenon, Fourier series representation of general periodic excitations

### 13.2 Free Vibration of Single-Degree-of-Freedom (SDOF) Systems
* **Undamped Free Vibration:** Equation of motion via Newton's Second Law, D'Alembert's Principle, Energy Method, and Rayleigh's Method; natural circular frequency ($\omega_n = \sqrt{k/m}$), period ($\tau_n$), initial-value response; torsional and compound pendulum systems
* **Viscously Damped Free Vibration:** Critical damping ($c_c = 2\sqrt{km}$), damping ratio ($\zeta = c/c_c$); underdamped ($\zeta < 1$, damped frequency $\omega_d = \omega_n \sqrt{1 - \zeta^2}$), critically damped ($\zeta = 1$), overdamped ($\zeta > 1$); logarithmic decrement ($\delta = \ln(x_1/x_2)$)
* **Non-Viscous Damping:** Coulomb (dry-friction) damping (linear amplitude decay, dead zone/stopping position), structural/hysteretic damping (complex stiffness $k(1 + i\eta)$)

### 13.3 Harmonically Excited Vibration of SDOF Systems
* **Forced Response:** Undamped forced vibration (beating and resonance at $r = \omega/\omega_n = 1$); damped forced vibration—homogeneous (transient) vs. particular (steady-state) solution, Magnification Factor ($M$), phase angle ($\phi$), half-power bandwidth ($Q$-factor)
* **Engineering Excitations:**
  * Rotating unbalance ($m_0 e \omega^2$)
  * Whirling of rotating shafts (critical speed, synchronous whirl, internal damping)
  * Base/support excitation—absolute motion, relative motion, displacement transmissibility ($T_d$), force transmissibility ($T_f$)
* **Vibration Measurement:** Seismic instruments—vibrometers ($\omega \gg \omega_n$) and accelerometers ($\omega \ll \omega_n$), phase distortion
* **Energy Dissipation:** Work done per cycle by viscous, Coulomb, and hysteretic dampers; equivalent viscous damping ($c_{\text{eq}}$)

### 13.4 Vibration Under General Forcing Conditions
* **Periodic Forcing:** Steady-state response using Fourier series superposition
* **Non-Periodic / Transient Forcing:** Unit impulse response $h(t)$, Duhamel's Convolution Integral ($x(t) = \int_0^t F(\tau) h(t - \tau)\,d\tau$), Laplace Transform method (transfer functions), step/ramp/rectangular/half-sine pulse excitations, Shock Response Spectrum (SRS)

### 13.5 Two-Degree-of-Freedom (2-DOF) Systems
* **Formulation:** Equations of motion in matrix form ($[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{F}(t)$), mass and stiffness matrices
* **Free Vibration:** Characteristic (frequency) equation, natural frequencies ($\omega_1, \omega_2$), normal mode shapes ($\mathbf{X}^{(1)}, \mathbf{X}^{(2)}$), initial-value response, beat phenomenon in coupled pendulums
* **Coordinate Coupling:** Static coupling, dynamic coupling, principal (normal) coordinates
* **Forced Vibration & Vibration Absorbers:** Harmonic response of 2-DOF systems, undamped dynamic vibration absorber (Frahm damper—tuning and bandwidth), damped vibration absorbers (optimal tuning and damping)

### 13.6 Multi-Degree-of-Freedom (MDOF) Systems
* **Analytical Formulation:** Generalized coordinates, Lagrange's Equations ($\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}_i}\right) - \frac{\partial T}{\partial q_i} + \frac{\partial V}{\partial q_i} + \frac{\partial D}{\partial \dot{q}_i} = Q_i$), stiffness ($k_{ij}$) and flexibility ($a_{ij}$) influence coefficients, Maxwell's Reciprocity Theorem
* **Modal Analysis:** Eigenvalue problem ($[K]\mathbf{X} = \omega^2 [M]\mathbf{X}$), orthogonality of normal modes, mass-normalized modal matrix, modal superposition (uncoupling equations of motion), proportional (Rayleigh) damping ($[C] = \alpha [M] + \beta [K]$)
* **Approximate & Numerical Methods:** Dunkerley's formula (lower bound on $\omega_1$), Rayleigh's quotient (upper bound on $\omega_1$), Matrix Iteration Method (power/inverse iteration with sweeping), Holzer's Method (torsional systems), Jacobi's Method

### 13.7 Vibration of Continuous Systems
* **1D Wave & Beam Equations:** Derivation via PDEs and separation of variables; boundary conditions, characteristic equations, eigenfunctions (mode shapes), and orthogonality
* **Systems Covered:** Transverse vibration of taut strings, longitudinal vibration of uniform rods, torsional vibration of circular shafts, transverse vibration of Euler-Bernoulli beams (pinned-pinned, fixed-free, fixed-fixed, free-free)
* **Approximate Methods:** Rayleigh's Energy Method and the Rayleigh-Ritz Method for continuous systems

### 13.8 Vibration Control and Machinery Diagnostics
* **Vibration Control:** Source modification, balancing, passive vibration isolation (elastomers, springs, air mounts—selecting $r > \sqrt{2}$), active vibration control basics, viscoelastic damping treatments (free-layer and constrained-layer)
* **Condition Monitoring & Fault Diagnostics:** Time-domain vs. frequency-domain (FFT spectrum) analysis, ISO vibration severity standards; diagnostic spectral signatures for rotor unbalance ($1\times\text{RPM}$), shaft misalignment ($2\times\text{RPM}$), mechanical looseness, rolling-element bearing fault frequencies (BPFO, BPFI, BSF, FTF), and gear mesh frequency (GMF)