# Machine Elements

A machine is a mechanism with a job: linked rigid bodies arranged so that a motion put in at one place comes out transformed at another, carrying force along with it from input to output. The course introduces the elements from the kinematic side — pairs, links, and degrees of freedom; the linkage family built on the four-bar chain; cams and followers; intermittent-motion devices; and the motion analysis of gears and trains — the geometry of machinery before the strength questions of machine design proper.

Kinematics of machinery is a nineteenth-century German invention: Franz Reuleaux catalogued mechanisms as chains of **kinematic pairs** in 1875 and gave the field its grammar, while Grashof's criterion sorted four-bar chains by what they could and could not do a decade earlier. The same handful of mechanisms recurs everywhere — the slider-crank inside every engine, the four-bar in door hinges and loaders, the Geneva wheel in indexing tables — because motion requirements repeat and the catalog is short.

Board items from this territory are definitional and diagrammatic: identify the pair, apply Grashof, name the mechanism from its description, count degrees of freedom, and run the small kinematics of crank-and-follower motion. They cluster in Machine Design, Materials and Shop Practices (30%), as the concept layer under the component questions.

## Machine element fundamentals

> [!summary]
> Machines decompose into links joined at kinematic pairs; degrees of freedom count what the joints leave free. The vocabulary — pair types, chains, inversions — is the exam's ground layer.

A **link** is a rigid body with at least two connection points; a **kinematic pair** is the joint between links, classified by contact: **lower pairs** touch on surfaces — revolute (pin), prismatic (slider), screw, cylindrical, spherical, planar — while **higher pairs** touch on lines or points — gear teeth, cam and follower, rolling wheel. A **kinematic chain** closes links and pairs into a loop; fixing one link makes it a **mechanism**; different choices of fixed link give the chain's **inversions**, each a different machine from the same skeleton (the slider-crank's inversions alone yield the engine, the oscillating-cylinder engine, and the quick-return).

Mobility comes from **Gruebler's equation** for planar mechanisms:

$$DOF = 3(n - 1) - 2j_1 - j_2$$

with $n$ links, $j_1$ lower pairs, $j_2$ higher pairs. One degree of freedom means one input drives everything — the definition of a constrained mechanism; zero is a structure; two needs two inputs (the differential's trick).

> [!example] Mobility of a four-bar chain
> Four links, four pin joints, no higher pairs:
> $$DOF = 3(4-1) - 2(4) - 0 = 9 - 8 = 1$$
> One crank input fully determines the motion — the arithmetic reason the four-bar is machinery's default building block.

The element families this course names and machine design later sizes: fasteners and joints (permanent versus detachable), shafts and their keys and couplings, bearings, the flexible drives (belts, chains, ropes), gears, springs, and the frame that grounds them — a catalog worth one careful reading because the recognition items sample it directly. The distinction underneath it all: a **machine** transmits force and does work, a **mechanism** transmits motion, and a **structure** transmits neither — three definitions the exam contrasts in one recurring question.

## Mechanisms and kinematics of machinery

> [!summary]
> The four-bar chain and its slider variant generate most practical motion; Grashof sorts their behavior; cams program motion arbitrarily; Geneva and ratchet mechanisms make it intermittent.

> [!info] Pairs decoded
> Lower pairs constrain by wrapping surfaces (a pin surrounds its hole — durable, load-spreading); higher pairs constrain by pressing curves together (gear tooth on gear tooth — point or line contact, high local stress, the reason contact fatigue governs gears and cams but not hinges). The contact geometry, not the shape of the parts, is what the classification reads.

### Kinematic fundamentals

Motion analysis proceeds from displacement to velocity to acceleration along the chain. Two workhorse facts: the **instantaneous center** — every rigid body in plane motion momentarily rotates about some point, and Kennedy's theorem lines up the centers of any three bodies — gives velocities by proportion without vectors; and relative-velocity polygons do the same graphically. Transmission quality is measured by the **transmission angle** (between coupler and driven link): near 90° transmits force cleanly, below about 40-45° the mechanism binds — the design rule of thumb the exam quotes.

### Linkages and the four-bar

The **four-bar linkage** — frame, crank (driver), coupler, follower — is classified by **Grashof's criterion**: if the shortest plus longest link lengths do not exceed the sum of the other two ($s + l \leq p + q$), at least one link can rotate fully. The cases: shortest link as crank gives the **crank-rocker** (motor-friendly: continuous input, oscillating output); shortest as frame gives the **double-crank** (drag link); shortest as coupler gives the **double-rocker**; non-Grashof chains rock everywhere. The **slider-crank** replaces the follower with a piston — the engine mechanism, whose piston displacement, velocity, and acceleration follow crank angle in the familiar near-harmonic series.

> [!example] Applying Grashof
> Links of 60, 90, 110, and 130 mm: $s + l = 60 + 130 = 190 \leq 90 + 110 = 200$ — Grashof satisfied. Fixing a link adjacent to the 60 mm shortest makes a crank-rocker: the 60 turns fully while the opposite link oscillates. Fix the 60 itself and both adjacent links revolve — a drag-link. Same four bars, different machines: inversion in one inequality.

Special linkages carry their own names into the exam: **Watt** and **Roberts** straight-line mechanisms and the exact **Peaucellier** cell; the **pantograph** copying paths at scale; **Scott Russell** exchanging straight lines; toggle mechanisms multiplying force near dead center (rock crushers, clamps); the **Ackermann** steering trapezoid pointing car wheels at a common turning center; and the **universal joint** with its speed fluctuation — canceled by paired joints at equal angles, as the coupling chapter of machine design repeats from the hardware side.

### Cams and followers

A **cam** is a profile that programs a follower's motion cycle directly — the valve timing of every engine. Classification by cam (plate/disc, cylindrical, translating) and follower (knife-edge, **roller**, flat-faced, mushroom; radial or offset; translating or oscillating). The follower's schedule assembles from standard motion laws: uniform velocity (harsh — infinite acceleration at the ends), modified uniform, **simple harmonic motion**, **parabolic** (constant acceleration), and **cycloidal** (zero acceleration at both ends — the smoothest, the high-speed choice); the displacement diagram plots the program, and the profile is constructed by inversion around the base circle. The **pressure angle** — between follower motion and the normal to the profile — plays the transmission-angle role: keep it under about 30° by enlarging the base circle, or the follower jams sideways.

### Intermittent and special mechanisms

Continuous input, stop-and-go output: the **Geneva mechanism** — a driving pin engaging radial slots — indexes a wheel one station per revolution with locking between (projector film advance, indexing tables), the slot count setting the dwell ratio. The **ratchet and pawl** permits motion one way and holds against the other (winches, jacks, one-way clutches); **escapements** meter motion tooth by tooth (clockwork); intermittent gearing leaves teeth off a wheel for dwell. The quick-return family — crank-shaper, Whitworth — makes the working stroke slow and the return fast, its **time ratio** read from the crank angles subtended by each stroke, the small computation this cluster contributes to the exam — a shaper stroking 200 mm with a 220° working arc returns in 140°, time ratio 220/140 = 1.57, and the return wastes that much less of the cycle.

### Gears and motion analysis

At the kinematic level a gear pair is rolling contact with a guarantee: the involute profile satisfies the **law of gearing** — the common normal at the contact point always cuts the line of centers at the fixed pitch point — so the angular-velocity ratio stays exactly $\dfrac{\omega_1}{\omega_2} = \dfrac{z_2}{z_1}$ throughout engagement. Contact ratio (average teeth in mesh, kept above ~1.2) measures smoothness; interference and undercutting reappear from the machine-design chapter as the small-pinion penalty. Train values, idlers, and the tabular solution of epicyclic trains complete the motion story that the strength chapters then price.

## Further study

Books, in the order a reviewer would reach for them:

- **Shigley and Uicker, *Theory of Machines and Mechanisms*** — the standard kinematics text; Grashof, cams, and trains in full.
- **Norton, *Design of Machinery*** — the modern alternative with the best linkage illustrations.
- **Faires, *Kinematics*** — the older classical treatment behind recycled board items.
- **Capote and Mandawe reviewers (MDSP)** — mechanism-recognition items as the board words them.

Video, for topics that resist reading:

- **thang010146** — hundreds of animated mechanism clips; the fastest way to make the catalog visual.
- **The Efficient Engineer** — four-bar and gear fundamentals cleanly animated.
- **Engineerguy (Bill Hammack)** — the Geneva drive and clockwork escapements explained beautifully.
- **NPTEL Theory of Machines** — full course when derivations are wanted.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
