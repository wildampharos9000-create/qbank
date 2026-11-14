# Machine Shop Theory

Machining is the controlled removal of metal: a hardened cutting edge, moving relative to the work, shears off chips until the drawing's shape and finish remain. The course covers the theory and practice of the machining operations — cutting-tool geometry and tool materials, cutting forces and chip formation, speeds-and-feeds calculations, the lathe family of operations, milling, drilling and reaming, grinding — together with the measuring tools that verify the result, the tolerance system that defines "correct," and an introduction to CNC machining.

The machine shop is where interchangeable manufacture was invented. Maudslay's screw-cutting lathe (1797) made accurate threads repeatable; Whitworth pushed measurement to the millionth of an inch and standardized the thread forms that carry his name; Frederick Taylor's twenty years of cutting experiments around 1900 produced high-speed steel and the scientific speeds-and-feeds tables that replaced foreman's folklore. Every modern factory — CNC included — still runs on the same underlying arithmetic of cutting speed, feed, and depth of cut.

The board treats this subject as core trade knowledge inside Machine Design, Materials and Shop Practices (30% of the Mechanical Engineer Licensure Examination). Questions split between recognition (name the operation, the tool angle, the instrument, the fit) and computation (spindle rpm, machining time, indexing turns) — quick items that reward a technician's fluency more than derivation.

## Measuring tools and metrology

> [!summary]
> Nothing is machined better than it can be measured. Metrology supplies the instruments, the gauges, and the standards that decide whether a part is a part or scrap.

### Linear and angular measurement

The instrument ladder, in increasing precision:

- **steel rule** — 0.5 mm at best
- **vernier caliper** — 0.05 mm (or 0.02 mm); reads outside, inside, depth, and step on one frame
- **micrometer** — 0.01 mm standard, 0.001 mm with vernier sleeve; one instrument per 25 mm range
- **dial indicator** — comparative measurement: runout, flatness, setup alignment
- **gauge blocks (Jo blocks)** — the shop's length standards, wrung together to build any size

Angles fall to the **bevel protractor** (5 arc-minutes with vernier), the **sine bar** — where the workpiece angle comes from $\sin\theta = \dfrac{H}{L}$ with gauge blocks setting $H$ over a standard 100 or 200 mm bar — and **angle gauge blocks**.

> [!example] Reading a metric micrometer
> The sleeve shows 12.5 mm; the thimble line 28 aligns with the datum. The reading is
> $$12.5 + 28 \times 0.01 = 12.78\ \text{mm}$$
> Sleeve gives half-millimeters, thimble gives hundredths — misreading the exposed half-millimeter line is the standard error.

### Instruments and practice

Good practice is temperature, cleanliness, and feel: the international reference temperature for measurement is **20°C**, instruments and work are wiped before contact, and micrometers use the ratchet for repeatable pressure. Calibration traces every shop instrument back through gauge blocks to national standards — the chain that makes parts from different shops assemble.

### Gauges and standards

Production checks parts with **limit gauges** rather than measurements: a **GO** end that must enter (checks the maximum-material limit) and a **NO-GO** end that must not (checks the other limit). Plug gauges check holes, ring and snap gauges check shafts, thread plugs check threads. Taylor's principle assigns full-form checking to GO and point checking to NO-GO. The gauge answers pass or fail in one motion — no number, no operator judgment.

### Surface and form metrology

Surface roughness is quantified as **Ra**, the arithmetic average deviation of the profile, in micrometers: rough machining leaves 6.3-25 μm, finish turning 0.8-3.2, grinding 0.2-0.8, lapping below 0.1. Form errors — flatness, roundness, concentricity — are caught with dial indicators, surface plates, and V-blocks; the surface plate is the shop's flatness datum.

## Tolerances, fits and standards

> [!summary]
> A tolerance admits the inevitable variation of manufacture; a fit assigns tolerances to a hole and shaft pair so assemblies behave — clearance to slide, interference to grip.

No dimension is made exact; the drawing states a **basic size** with a **tolerance**, the permitted spread between limits. Two dimensioning systems: **unilateral** (all tolerance one side of basic, e.g. $25.000^{+0.021}_{-0.000}$) and **bilateral** (split both ways). Mating pairs form **fits**:

- **clearance fit** — shaft always smaller than hole; shafts that must slide or rotate
- **interference (press/force) fit** — shaft always larger; bearings pressed on, bushings driven in
- **transition fit** — may be either; location fits keyed by light tapping

The ISO system writes fits as a hole letter-grade and shaft letter-grade, e.g. **H7/g6** (close-running clearance) or **H7/p6** (press). The **hole-basis** system (capital H hole, shaft varied) dominates because holes are made with fixed-size tools — reamers and drills — while shafts turn to any diameter. Allowance is the tightest intentional clearance (or maximum interference): $\text{allowance} = \text{smallest hole} - \text{largest shaft}$.

## Machine tools and operations

> [!summary]
> Every machine tool is one idea: hold the work, hold the tool, and move one past the other at controlled speed, feed, and depth. Master the speed-feed-time arithmetic once and it prices every operation from turning to grinding.

### Cutting tools and tool geometry

Metal cutting is shearing: the edge drives a shear plane ahead of it and the metal leaves as chips — **continuous** (ductile work, good finish), **discontinuous** (brittle work), or **continuous with built-up edge** (the finish-ruining weld of soft steel at low speed). The single-point tool's geometry:

- **rake angle** — tilts the chip-bearing face; positive rake cuts freely, negative rake strengthens the edge for carbide interrupted cuts
- **relief (clearance) angle** — keeps the flank from rubbing, typically 5-8°
- **cutting-edge angles and nose radius** — set chip flow and finish ($R_a$ improves with larger nose radius, finer feed)

Tool materials, in order of hot-hardness: high-carbon steel (obsolete), **high-speed steel** (drills, taps, form tools), **cemented carbides** (the production standard, often coated with TiN or Al₂O₃), **ceramics**, **CBN**, and **diamond** for nonferrous finishing. Taylor's tool-life equation prices the speed trade-off:

$$VT^n = C$$

with $n \approx 0.1$ for HSS and 0.25-0.3 for carbide — carbide tolerates speed; HSS trades life for it steeply.

### Speeds, feeds and machining time

The arithmetic that runs the shop:

$$V = \pi D N \quad\Rightarrow\quad N = \frac{V}{\pi D}$$

with $V$ the cutting speed (m/min, chosen from tables by work and tool material), $D$ the work or tool diameter (m), $N$ spindle rpm. Feed and time:

- feed rate: $f_m = f\,N$ (mm/min) for lathe and drill ($f$ per rev); $f_m = f_t\,z\,N$ for milling ($f_t$ per tooth, $z$ teeth)
- machining time: $t = \dfrac{L + \text{approach}}{f_m}$
- material removal rate (turning): $MRR = V \cdot f \cdot d$ with depth of cut $d$

> [!example] Spindle speed and turning time
> Turn a 50 mm bar, 300 mm long, at cutting speed 90 m/min with feed 0.25 mm/rev. Find rpm and the time per pass.
>
> $$N = \frac{90}{\pi (0.050)} = 573\ \text{rpm} \qquad
> t = \frac{300}{0.25 \times 573} = 2.09\ \text{min}$$
> Diameter in meters inside the speed formula, millimeters everywhere else — the units mix is deliberate and the exam counts on it.

### Lathe and turning

The engine lathe rotates the work against a fixed tool. Its operations: **turning** (cylindrical surfaces), **facing** (flat ends), **boring** (enlarging internal diameters), **parting**, **knurling**, **taper turning** (compound rest for short steep tapers, tailstock offset for long shallow ones — offset $= \dfrac{L\,(D-d)}{2\,l}$ — or a taper attachment), and **thread cutting**, where the lead screw ties carriage travel to spindle revolutions and the gear ratio equals the ratio of lead-screw pitch to thread pitch. Work holding: three-jaw universal chuck (self-centering), four-jaw independent (offset and irregular work), collets (precision bar), faceplate and centers with dog for between-centers accuracy.

### Drilling, boring and reaming

The hole sequence and what each step buys: **center drill** (location), **twist drill** (the hole; standard point angle **118°**, heavy-duty 135° split point), **boring** (trues location and size), **reaming** (final size and finish, removing 0.2-0.5 mm), **tapping** (internal threads; tap-drill diameter ≈ nominal minus pitch for metric threads), **counterboring/countersinking/spot-facing** (seats for fasteners). Drilling machines run the same $V = \pi D N$ arithmetic on the drill diameter; deep holes demand peck cycles for chip clearance.

### Milling and indexing

Milling rotates a multi-tooth cutter against fed work. **Peripheral (slab)** milling on horizontal machines, **face and end** milling on vertical ones. Direction matters: **up (conventional) milling** opposes the feed — safe on old machines with backlash; **down (climb) milling** pulls the work with the cut — better finish and tool life, but only with backlash eliminated. The **dividing (index) head** turns the milling machine into a gear cutter: its 40:1 worm makes

$$\text{crank turns per division} = \frac{40}{N}$$

> [!example] Indexing a gear
> Cut 24 teeth: $\dfrac{40}{24} = 1\dfrac{16}{24} = 1\dfrac{2}{3}$ turns — one full turn plus 12 holes on an 18-hole circle (or any circle divisible by 3). The hole-plate fraction is the entire trick; simplify, then find a matching circle.

### Shaping, planing and broaching

The straight-line machines: the **shaper** strokes a single-point tool over stationary work (small flats, keyways; quick-return mechanism so the idle stroke wastes less time), the **planer** moves the work under fixed tools (very large flats), and the **broach** carries an entire staircase of teeth — rough to finish — through the work in one stroke, the fastest producer of internal keyways and splines. Sawing (power hack, band, circular) does the stock cutting ahead of them all.

### Grinding and surface finishing

Grinding cuts with bonded abrasive grains — thousands of microscopic edges — reaching hardened materials and finishes no lathe touches. Wheel designation strings abrasive (A alumina for steels, C silicon carbide for carbide and nonferrous), grit size, grade (bond hardness: soft wheels for hard work, the standard inversion), structure, and bond. Operations: surface, cylindrical, centerless (through-feed production rounds), and internal grinding. **Dressing** re-sharpens the wheel face; **balancing** kills chatter. Beyond grinding, the ultra-finishing family: honing (bores), lapping (flats and gauges), superfinishing — each an order of magnitude finer.

### Jigs, fixtures and gear cutting

A **fixture** holds the work; a **jig** holds the work *and guides the tool* (the drill bushing is the giveaway). Both rest on the **3-2-1 location principle**: three points fix a plane, two a line, one the last slide — six points, all six degrees of freedom. Gear manufacture: **form milling** with an involute cutter (dividing head, one tooth space at a time), **hobbing** (continuous generation, the production method), **shaping** with a reciprocating pinion cutter (internal gears and shouldered work), followed by shaving or grinding for accuracy classes.

### CNC machining

Numerical control replaces handwheels with servo axes executing coded blocks: **G-codes** for motion (G00 rapid, G01 linear feed, G02/G03 circular), **M-codes** for machine functions (M03 spindle on, M06 tool change), coordinates absolute (G90) or incremental (G91). Machining centers add automatic tool changers; turning centers do the lathe's work under program. The speeds-and-feeds arithmetic is unchanged — the program merely spells $N$ and $f_m$ explicitly, which is why the manual computations above remain board material in the CNC era.

## Further study

Books, in the order a reviewer would reach for them:

- **Krar, Gill and Smid, *Technology of Machine Tools*** — the shop-practice standard; instruments, machines, and operations exactly as the exam frames them.
- **Kalpakjian and Schmid, *Manufacturing Engineering and Technology*** — the engineering treatment of cutting theory, tool materials, and processes.
- **DeGarmo, Black and Kohser, *Materials and Processes in Manufacturing*** — strong on chip formation and process selection.
- **Capote and Mandawe, *Machine Design and Shop Practice* reviewers** — board-phrased recall and numericals.

Video, for topics that resist reading:

- **This Old Tony** — machining fundamentals with genuine shop insight; the lathe and milling explainers especially.
- **Blondihacks** — methodical beginner-to-competent lathe and mill technique.
- **TITANS of CNC** — modern CNC workflow from print to part.
- **Stefan Gotteswinter** — precision work, grinding, and metrology practice.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
