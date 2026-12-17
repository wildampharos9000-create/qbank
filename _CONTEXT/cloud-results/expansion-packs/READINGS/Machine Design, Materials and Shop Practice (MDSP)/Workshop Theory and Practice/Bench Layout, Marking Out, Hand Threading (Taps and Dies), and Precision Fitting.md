---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting"
subtopic:
  - Bench Layout & Marking Out
  - Screw Thread Geometry & Identification
  - Hand Tapping & Tap Drill Sizing
  - External Hand Threading & Pipe Dies
  - Precision Filing, Hand Reaming & Key/Dowel Fitting
  - Hand Scraping, Three-Plate Flatness & Bench Lapping
concepts:
  - granite and cast-iron surface plate grades (AA, A, B)
  - layout dye, copper sulfate, chalk, and aluminum pencil marking
  - baseline datum layout, angle plates, and 90-degree V-block centerline height
  - polar-to-Cartesian bolt-circle coordinate layout and witness circles
  - ISO metric, Unified 60-degree, Whitworth 55-degree, and 1:16 NPT pipe threads
  - straight-flute, spiral-point (gun), spiral-flute, and thread-forming (roll) taps
  - percent thread engagement, tapping torque curve, and cutting vs. forming tap drill sizes
  - blind-hole drill depth allowance, cutting fluids, broken-tap removal, and wire inserts
  - round split adjustable dies, solid rethreading dies, blank undersizing, and pipe stocks
  - draw filing, knife-edge straightedge light-gap test, hand reaming allowances, and taper pins
  - Prussian blue spotting, high-spot count, frosting, Whitworth three-plate flatness, and bench lapping
sources:
  - "Krar, Gill & Smid, Technology of Machine Tools, 8th ed., Sec. 3-5"
  - "Hajra Choudhury, Elements of Workshop Technology, Vol. 1, Ch. 16"
  - "Chapman, Workshop Technology, Part 1, Ch. 3-4"
  - "Oberg et al., Machinery's Handbook, 31st ed. (Surface Plates, Threading, Tap Drills, Reamers, Lapping)"
  - "Llovido, Machine Design Reviewer (Lecture), Sec. V (pp. 98-99)"
status: unread
board-subject: MD
tags:
  - workshop-theory-and-practice
  - bench-layout
  - hand-threading
  - precision-fitting
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Hand tools & bench work]]"
  - "[[Units, Dimensions, Conversions, and Measurement]]"
---
# Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting

> [!abstract] Overview
> - **Section 1** deepens **bench layout and marking out** beyond [[Hand tools & bench work]]: surface plate grades (AA, A, B), material-specific layout coatings, datum-based height-gauge setups, $90^\circ$ V-block shaft centerline geometry, witness circles, and polar-to-Cartesian bolt-circle layout (Worked Example 1).
> - **Section 2** builds the **screw thread geometry** needed before picking a tap or die: major, pitch, and minor diameters, lead vs. pitch, $60^\circ$ ISO/Unified vs. $55^\circ$ Whitworth profiles, $1:16$ NPT pipe taper, and bench thread identification with pitch gauges.
> - **Section 3** covers **hand tapping and tap drill sizing**: straight-flute, spiral-point, spiral-flute, and thread-forming (roll) taps, the torque-vs-strength trade-off behind $65\ \%\text{ to }75\ \%$ thread engagement, cutting vs. forming tap drill formulas, blind-hole depth allowances, cutting fluids, broken-tap extraction, and wire thread inserts (Worked Example 2).
> - **Section 4** treats **external hand threading with dies**: split adjustable vs. solid rethreading dies, blank rod undersizing and $45^\circ$ lead chamfering, pipe die stocks, and NPT taper diameter change over engagement length (Worked Example 3).
> - **Section 5** examines **precision bench fitting**: draw filing, knife-edge straightedge light-gap checks, hand reaming stock allowances, left-hand spiral reamer geometry, ISO $1:50$ vs. US $1:48$ taper pins, and fitting sunk keys and dowels to [[Tolerances, fits & standards]] clearances (Worked Example 4).
> - **Section 6** explains **hand scraping, Whitworth's three-plate flatness origination, and bench lapping**: Prussian-blue spotting counts, frosting for oil retention, why three plates guarantee a true plane where two plates fail, and loose-abrasive lapping vs. honing (Worked Example 5).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Krar, Gill & Smid, *Technology of Machine Tools* (8th ed., Sections 3 to 5), cited as *(Krar Sec. n)*; Hajra Choudhury, *Elements of Workshop Technology* (Vol. 1, Chapter 16), cited as *(Hajra Choudhury Vol. 1, Ch. 16)*; Chapman, *Workshop Technology* (Part 1, Chapters 3 and 4), cited as *(Chapman Pt. 1, Ch. n)*; Oberg et al., *Machinery's Handbook* (31st ed., Surface Plates, Threading, Tap Drills, Reamers, and Lapping sections), cited as *(Machinery's Handbook)*; and Llovido, *Machine Design Reviewer (Lecture)*, Section V (pp. 98 to 99), cited as *(Llovido Sec. V, p. n)*.

**How to read this pack.** Sections 1, 3.2, 4.2, 5.2, and 6.1 pair bench mechanisms with direct workshop calculations (bolt-circle coordinates, V-block heights, cutting vs. forming tap drill sizes, blind-hole depths, pipe and pin tapers, reaming allowances, and scraping pass counts). Sections 2, 3.1, 3.3, 4.1, 5.1, 5.3, and 6.2 to 6.3 build the physical and geometric rules tested on board multiple-choice questions.

**Assumed background.** Workshop safety, basic layout tools, file anatomy, and basic tap-drill rules from [[Hand tools & bench work]]; SI and English length conversions and significant-figure discipline from [[Units, Dimensions, Conversions, and Measurement]]. Precision metrology instruments live in [[Measuring tools & metrology]]; ISO 286 limits and fits live in [[Tolerances, fits & standards]]; powered machining continues in [[Machine tools & operations]].

## 1. Bench layout and marking-out systems

A raw steel block sawed from bar stock or a sand-cast iron housing arrives at the workbench with rough edges, mill scale, and no physical lines showing where holes, slots, or shoulders belong. **Marking out** (or **bench layout**) transfers the engineering drawing onto the metal surface so the machinist has a visible geometric map before drilling, sawing, or filing removes material permanently. In [[Hand tools & bench work]], basic layout tools and divider chord stepping were introduced; here we develop the full precision setup on a surface plate, including surface plate grades, material-specific layout coatings, V-block centerline geometry, and Cartesian coordinate layout. *(Krar Sec. 4; Chapman Pt. 1, Ch. 3)*

> [!tip] Quick fact
> - **Layout accuracy tiers:** Semi-precision layout (steel rule, scriber, combination square) holds roughly $\pm 0.25\text{ mm}$ ($\pm 0.010\text{ in.}$); precision surface-plate layout (Vernier height gauge, gauge blocks, angle plate) holds $\pm 0.025\text{ mm}$ ($\pm 0.001\text{ in.}$). *(Krar Sec. 4)*
> - **Aluminum marking rule:** Mark aluminum workpieces with a **soft lead pencil**, never a hardened steel scriber. A steel scriber scores through the protective oxide layer and leaves sharp notch cracks that trigger fatigue failure and corrosion in aluminum alloys. *(Hajra Choudhury Vol. 1, Ch. 16; Krar Sec. 4)*[^aluminum-marking]
> - **Trammel use:** Large circles and arcs whose radius exceeds standard spring-divider capacity are scribed with a **trammel** (beam compass). *(Krar Sec. 4)*

### 1.1 Surface plates, accuracy grades, and layout media

A **surface plate** is a thick, stress-relieved slab of close-grained **cast iron** or **black granite** finished to a reference plane of known flatness. Every vertical height taken with a surface gauge or Vernier height gauge is measured upward from this face, so any twist or wear hollow in the plate copies straight into the workpiece. Modern shops standardize on black diabase granite because it does not rust, stays non-magnetic, expands less with room temperature swings, and chips inward if a tool drops onto it instead of throwing up a raised metal burr. *(Krar Sec. 4; Machinery's Handbook)*

Under Federal Specification GGG-P-463c and ASME B89.3.7, granite surface plates are classified into three accuracy grades based on overall flatness tolerance across the diagonal $D_p$:

| Surface Plate Grade | Shop Role | Relative Flatness Tolerance | Typical Use |
|---|---|---|---|
| **Grade AA (Laboratory)** | Master calibration | Tightest (baseline $1\times$) | Metrology labs, master gauge calibration |
| **Grade A (Inspection)** | Quality control | $2\times$ Grade AA tolerance | Final part inspection, height-gauge checks |
| **Grade B (Tool Room)** | Shop floor and bench | $4\times$ Grade AA tolerance | Daily marking out, layout, and setup |

*(Machinery's Handbook; Krar Sec. 4)*

Bare machined steel reflects overhead shop light so thin scribed grooves are hard to see. Before scribing, the bench worker degreases the face with solvent and applies a thin, uniform **layout medium** matched to the metal surface:

| Layout Coating | Target Workpiece Surface | How It Works | Practical Caution |
|---|---|---|---|
| **Layout dye (Dykem blue)** | Bright machined steel, brass, cast iron | Fast-drying alcohol lacquer; scriber exposes bright silver line | Apply one thin coat; thick dye flakes off under the scriber |
| **Copper sulfate solution** ($\text{CuSO}_4$ + trace $\text{H}_2\text{SO}_4$) | Clean, oil-free machined steel or iron | Deposits a thin adherent copper film by chemical displacement | Wipe off excess and rinse after layout; acidic residue corrodes tools |
| **Chalk, whiting, or whitewash** | Rough castings, forgings, hot-rolled mill scale | Fills coarse pores with dull white background | Rubs off easily during handling; punch witness marks promptly |
| **Soft lead pencil (graphite)** | Aluminum and Alclad sheet | Leaves a dark visible line without scratching the surface | Never score aluminum with a steel scriber |

*(Krar Sec. 4; Hajra Choudhury Vol. 1, Ch. 16)*

### 1.2 Datum-based setups: angle plates, V-blocks, and height gauges

Every precision layout begins by establishing two mutually perpendicular **datum edges** (or datum faces) on the workpiece that correspond to the baseline datums on the engineering drawing. If a machinist chains dimensions from one scribed line to the next, small setting errors add together across the part (**tolerance stack-up**). Measuring every line from the same datum edge keeps each feature's error independent. *(Krar Sec. 4; Chapman Pt. 1, Ch. 3)*

For prismatic blocks and plates, the workpiece is clamped squarely against a precision $90^\circ$ **angle plate** resting on the granite surface plate, with its primary datum edge seated directly on the surface plate or on matched **parallel strips**. Horizontal lines are scribed with a **Vernier height gauge** fitted with a hardened **offset carbide scriber** (or a **universal surface gauge** set against a steel rule for semi-precision work). Rotating the angle plate $90^\circ$ onto its adjacent finished face brings the second datum edge to the bottom so all perpendicular lines can be scribed without unclamping the workpiece. *(Krar Sec. 4)*

![[bl-01-surface-plate-and-vblock-layout.webp|480]]
*Datum-based layout using a Vernier height gauge and angle plate on a granite surface plate (a), and centerline height geometry for a cylindrical shaft resting in a $90^\circ$ V-block (b). (Krar Sec. 4; Chapman Pt. 1, Ch. 3.)*

Cylindrical shafts cannot rest stably on a flat surface plate. They are supported in a single **$90^\circ$ V-block** (for short blanks) or a **matched pair of V-blocks** (for long shafts) so the shaft axis stays strictly parallel to the surface plate. Because a cylinder of diameter $D$ (radius $R = D/2$) touches both $45^\circ$ walls of a V-groove of included angle $\theta$ at tangent points, the right triangle formed by the V-vertex, the shaft center, and either tangent point gives the exact height of the shaft centerline above the surface plate:

$$h_c = h_v + \frac{R}{\sin(\theta/2)} = h_v + \frac{D}{2\sin(\theta/2)}$$

For the standard shop **$90^\circ$ V-block** ($\theta/2 = 45^\circ$, $\sin 45^\circ = 1/\sqrt{2}$), this simplifies to:

$$h_c = h_v + \frac{D}{\sqrt{2}} \approx h_v + 0.7071\,D$$

where $h_v$ is the height of the theoretical V-groove vertex above the surface plate (usually stamped on the V-block or measured with a calibrated master pin) and $D$ is the shaft diameter. Once $h_c$ is known, the height gauge is set to $h_c$ to scribe the true horizontal centerline across the end face, or set to $h_c \pm w/2$ to mark keyway edges of width $w$. *(Chapman Pt. 1, Ch. 3; Krar Sec. 4)*

> [!info] Combination set heads
> A **combination set** mounts three interchangeable heads onto one graduated steel rule (blade):
> - **Square head:** Checks and lays out **$90^\circ$ and $45^\circ$** angles and includes a spirit level and small scriber.
> - **Center head:** Forms a $90^\circ$ V whose bisector aligns with the blade edge; scribing two intersecting diameters across the end of a round bar locates its exact center.
> - **Protractor head:** Swivels through $180^\circ$ (graduated in $1^\circ$ increments) to lay out or check arbitrary angles.
>
> A dial gauge is **not** part of a combination set. *(Krar Sec. 3–4; Hajra Choudhury Vol. 1, Ch. 16)*

Two other layout tools fill gaps between the surface plate and the vise:
- **Hermaphrodite (odd-leg or Jenny) caliper:** Combines one bent caliper leg with one straight scriber leg. Holding the bent leg against a machined edge scribes a line parallel to that edge; sweeping four arcs from the perimeter of a round bar locates its center at the small central square.
- **Trammel (beam compass):** Replaces spring dividers whenever the arc radius exceeds about $150\text{ mm}$ ($6\text{ in.}$). Two sliding scriber heads lock onto a rigid steel beam to scribe large bolt circles or sheet-metal developments. *(Krar Sec. 4; Chapman Pt. 1, Ch. 3)*

### 1.3 Two-stage punching, witness circles, and coordinate bolt-circle layout

Layout dye wears off under oily hands and cutting fluid, so critical intersections and contour lines are preserved with **witness marks** before machining starts. Recall from [[Hand tools & bench work]] that a **prick punch** has a slender **$30^\circ\text{ to }60^\circ$** point while a **center punch** has a blunter **$90^\circ$** point. Precision bench work uses both in sequence:

1. **Prick-punch lightly** at the exact intersection of the scribed crosshairs and inspect under a magnifying loupe. Because the first dimple is tiny, a slightly off-center mark can still be nudged back to the crosshair by tilting the prick punch and tapping gently.
2. **Scribe a witness circle** with dividers centered in the prick-punch dimple, matching the final drill diameter (plus an optional concentric check ring $1\text{ mm}$ larger). When the twist drill starts cutting on the drill press, its conical spot must stay centered inside the witness circle; if the drill drifts off-center, the machinist catches it before reaching full diameter and draws the spot back with a small round-nose chisel.
3. **Center-punch at $90^\circ$** directly over the verified prick-punch mark. The wider $90^\circ$ cone seats the chisel edge of a standard $118^\circ$ twist drill cleanly without letting it skate. *(Krar Sec. 4; Chapman Pt. 1, Ch. 3)*

For equally spaced bolt-circle holes where dividers alone accumulate step-off error (or where a 5-hole or 7-hole pattern has awkward angles), bench and jig layouts convert polar coordinates $(R, \theta_k)$ directly into **Cartesian coordinates** $(x_k, y_k)$ measured from datum edges $x = 0$ and $y = 0$:

$$x_k = x_0 + R\cos\theta_k, \qquad y_k = y_0 + R\sin\theta_k$$

where $(x_0, y_0)$ is the bolt-circle center relative to the two datum edges and $R = D_{\text{PCD}}/2$ is the pitch circle radius. As a cross-check, the straight-line chord between any two adjacent equally spaced holes on an $n$-hole circle must equal $c = 2R\sin(\pi/n)$. *(Krar Sec. 4; Machinery's Handbook)*

> [!example] Worked Example 1: Coordinate layout of a 5-hole flange and V-block centerline height
> **(a)** A steel cover plate has two machined datum edges ($x = 0$ on the left, $y = 0$ on the bottom). A 5-hole bolt circle of pitch circle diameter $D_{\text{PCD}} = 160\text{ mm}$ is centered at $(x_0, y_0) = (100.0\text{ mm}, 90.0\text{ mm})$, with Hole 1 located at $\theta_1 = 18^\circ$ above the $+x$ axis and the remaining holes spaced equally counterclockwise. Compute the Cartesian height-gauge coordinates $(x_k, y_k)$ for all 5 holes and the divider chord check $c$.
> **(b)** A round shaft of diameter $D = 2.500\text{ in.}$ rests in a $90^\circ$ V-block whose theoretical V-vertex sits $h_v = 25.00\text{ mm}$ above the granite surface plate. Compute the Vernier height-gauge setting $h_c$ in millimeters to scribe the horizontal centerline across the shaft end. *(Adapted from Krar Sec. 4; Chapman Pt. 1, Ch. 3)*
>
> **Basis:** Exact planar trigonometry; unit conversion $1\text{ in.} = 25.4\text{ mm}$ exact from [[Units, Dimensions, Conversions, and Measurement]].
>
> **Part (a): Bolt-circle radius, angular step, and chord check**
>
> $R = \dfrac{D_{\text{PCD}}}{2} = \dfrac{160.0\text{ mm}}{2} = 80.0\text{ mm}$
>
> $\Delta\theta = \dfrac{360^\circ}{5} = 72.0^\circ$
>
> $c = 2R\sin\!\left(\dfrac{180^\circ}{5}\right) = 2(80.0\text{ mm})\sin(36^\circ) = 160.0 \times 0.58779 = 94.05\text{ mm}$
>
> **Hole coordinates $(x_k = 100.0 + 80.0\cos\theta_k,\; y_k = 90.0 + 80.0\sin\theta_k)$**
>
> Hole 1 ($\theta_1 = 18^\circ$): $x_1 = 100.0 + 80.0\cos(18^\circ) = 176.08\text{ mm}$, $\quad y_1 = 90.0 + 80.0\sin(18^\circ) = 114.72\text{ mm}$
>
> Hole 2 ($\theta_2 = 90^\circ$): $x_2 = 100.0 + 80.0\cos(90^\circ) = 100.00\text{ mm}$, $\quad y_2 = 90.0 + 80.0\sin(90^\circ) = 170.00\text{ mm}$
>
> Hole 3 ($\theta_3 = 162^\circ$): $x_3 = 100.0 + 80.0\cos(162^\circ) = 23.92\text{ mm}$, $\quad y_3 = 90.0 + 80.0\sin(162^\circ) = 114.72\text{ mm}$
>
> Hole 4 ($\theta_4 = 234^\circ$): $x_4 = 100.0 + 80.0\cos(234^\circ) = 52.98\text{ mm}$, $\quad y_4 = 90.0 + 80.0\sin(234^\circ) = 25.28\text{ mm}$
>
> Hole 5 ($\theta_5 = 306^\circ$): $x_5 = 100.0 + 80.0\cos(306^\circ) = 147.02\text{ mm}$, $\quad y_5 = 90.0 + 80.0\sin(306^\circ) = 25.28\text{ mm}$
>
> **Part (b): Shaft diameter in millimeters and V-block centerline height**
>
> $D = 2.500\text{ in.} \times \dfrac{25.4\text{ mm}}{1\text{ in.}} = 63.50\text{ mm}$
>
> $h_c = h_v + \dfrac{D}{2\sin(45^\circ)} = 25.00\text{ mm} + \dfrac{63.50\text{ mm}}{\sqrt{2}} = 25.00 + 44.901 = 69.90\text{ mm}$
>
> > [!success] Answer
> > - **(a) 5-hole coordinates (mm):** Hole 1 $(176.08, 114.72)$, Hole 2 $(100.00, 170.00)$, Hole 3 $(23.92, 114.72)$, Hole 4 $(52.98, 25.28)$, Hole 5 $(147.02, 25.28)$; adjacent chord check $c = \mathbf{94.05\text{ mm}}$.
> > - **(b) V-block centerline height:** $h_c = \mathbf{69.90\text{ mm}}$ above the surface plate.

## 2. Screw thread geometry and identification for bench work

Hold an ordinary hex bolt next to its nut and turn it one full revolution: the nut advances axially by one groove spacing along a helical ridge wrapped around a cylinder. Physically, a screw thread is an inclined plane wrapped around a shaft so a small tangential wrench force produces a large axial clamping load. Before a machinist can tap a mating hole or chase a damaged stud at the bench, they must identify the thread's **diameter**, **pitch**, **form angle**, and **tolerance class** unambiguously, because an M10 bolt and a $3/8\text{ in.}$ bolt look nearly identical by eye yet bind and strip each other within two turns. *(Krar Sec. 5; Machinery's Handbook)*

> [!tip] Quick fact
> - **ISO Metric and Unified flank angle:** Both ISO metric (`M`) and Unified (`UNC/UNF/UNEF`) V-threads use a **$60^\circ$ included thread angle**. *(Machinery's Handbook)*
> - **Whitworth flank angle:** British Standard Whitworth (`BSW/BSF`) and British Standard Pipe (`BSP/BSPT`) threads use a **$55^\circ$ included angle** with rounded crests and roots. *(Hajra Choudhury Vol. 1, Ch. 16)*
> - **NPT pipe taper:** American National Standard Taper Pipe Thread (`NPT`) has a **$60^\circ$ thread angle** and tapers at **1 in 16 on diameter** ($3/4\text{ in./ft}$, or $1^\circ 47'$ half-angle to the pipe axis) so metal-to-metal wedging seals fluid pressure. *(Machinery's Handbook; Llovido Sec. V, p. 99)*

### 2.1 Thread nomenclature and standard bench thread forms

> [!info] Pitch ($P$), Lead ($L$), and Pitch Diameter ($d_2$)
> **Pitch ($P$)** is the axial distance from a point on one thread to the corresponding point on the adjacent thread, measured parallel to the axis. In the Unified inch system, pitch is stated by its reciprocal, **threads per inch ($n = 1/P$)**.
>
> **Lead ($L$)** is the axial distance a screw advances in one complete $360^\circ$ revolution. For a single-start thread, $L = P$; for a multi-start thread with $m$ starts, $L = mP$.
>
> **Pitch diameter ($d_2$ or $E$)** is the diameter of an imaginary coaxial cylinder whose surface passes through the thread flanks where the thread groove width equals the thread ridge width. Pitch diameter controls whether an external bolt fits its internal nut.
>
> Formula: $L = mP$, $\qquad P = \dfrac{1}{n}$, $\qquad \tan\lambda = \dfrac{L}{\pi d_2}$
>
> Units: $P, L, d_2$ in $\text{mm}$ or $\text{in.}$; $n$ in $\text{TPI}$ ($\text{in.}^{-1}$); helix angle $\lambda$ in degrees.
>
> *(Krar Sec. 5; Machinery's Handbook)*

For a $60^\circ$ sharp-V theoretical triangle of base $P$, the full triangle height is $H = \frac{\sqrt{3}}{2}P = 0.86603\,P$. Real threads cannot keep razor-sharp crests and roots because sharp crests burr easily and sharp roots create severe stress concentrations. ISO metric and Unified standards therefore truncate the crest by $H/8$ and the internal root by $H/4$, leaving a basic radial overlap of $\frac{5}{8}H = 0.54127\,P$ (while the $100\ \%$ tap-drill reference height is $\frac{3}{4}H = 0.64952\,P$, giving a double depth of $1.29904\,P$). *(Machinery's Handbook)*

![[bl-02-thread-forms-and-geometry.webp|480]]
*ISO Metric and Unified $60^\circ$ basic thread profile with crest and root truncations (a), contrasted with the $55^\circ$ rounded Whitworth profile and the $1:16$ NPT taper pipe thread (b). (Machinery's Handbook; Krar Sec. 5.)*

| Thread Standard | Designation Example | Flank Angle | Pitch Definition | Crest / Root Geometry | Primary Bench Application |
|---|---|---|---|---|---|
| **ISO Metric** | `M12 × 1.75 - 6H` | $60^\circ$ | Direct pitch $P$ ($\text{mm}$) | Flat crest ($H/8$), flat/rounded root | General metric machinery, automotive, PH shop standard |
| **Unified Inch** | `1/2-13 UNC - 2B` | $60^\circ$ | $n$ threads per inch ($P = 1/n$) | Flat/rounded crest and root | North American machinery, imported plant equipment |
| **Whitworth** | `1/2-12 BSW` | $55^\circ$ | $n$ threads per inch | Rounded crest and root ($r = 0.1373P$) | Older British machinery, legacy fittings |
| **NPT (Pipe)** | `1/2-14 NPT` | $60^\circ$ | $n$ TPI on $1:16$ taper | Flattened crest/root; tapered wedge seal | Pressurized water, air, steam, and oil piping |
| **BSPT (Pipe)** | `R 1/2` / `Rc 1/2` | $55^\circ$ | $n$ TPI on $1:16$ taper | Rounded Whitworth form on $1:16$ taper | ISO/British/Asian industrial piping |

*(Machinery's Handbook; Hajra Choudhury Vol. 1, Ch. 16)*

### 2.2 Reading callouts and bench thread identification

A complete thread callout tells the bench worker both the nominal size and the fit class (which connects directly to [[Tolerances, fits & standards]]):
- **Unified callout (`3/8-16 UNC - 2B`):** Nominal major diameter $D = 3/8\text{ in.}$ ($0.375\text{ in.}$), $n = 16\text{ TPI}$, Unified National Coarse series (`UNC`; `UNF` for fine, `UNEF` for extra fine, formerly `NC`/`NF`), Class `2` medium commercial fit (`1` = loose, `2` = standard general purpose, `3` = close precision fit), and **`B`** for **internal** thread (**`A`** = external thread).
- **ISO metric callout (`M10 × 1.5 - 6H`):** Metric `M`, nominal major diameter $D = 10\text{ mm}$, pitch $P = 1.5\text{ mm}$ (often omitted for standard coarse series, always written for fine series such as `M10 × 1.25`), tolerance grade `6` (medium general purpose), and uppercase **`H`** for **internal** thread (lowercase **`g`** or **`h`** = external thread). *(Machinery's Handbook)*

To identify an unmarked bolt or tapped hole at the bench:
1. Measure the outside major diameter with a Vernier caliper (remembering that external bolts typically measure $0.1\text{ to }0.2\text{ mm}$ slightly under nominal size for clearance).
2. Press leaves of a **screw pitch gauge** against the thread crests and hold the pair up to shop light. The correct leaf seats cleanly with zero light gap across all teeth.
3. If no pitch gauge is at hand, lay a steel rule along the crests and count full pitches over $1\text{ in.}$ (for TPI) or measure the span of 10 full pitches in millimeters and divide by 10 to cancel single-pitch reading error. *(Krar Sec. 3; Krar Sec. 5)*

## 3. Hand tapping, tap geometry, and tap drill sizing

When a machinist twists a hand tap into a drilled hole, three or four hardened steel cutting edges shear thin ribbons of metal simultaneously around the bore circumference. Because the tap sits completely surrounded by solid workpiece walls with narrow chip space, a tiny misalignment or clogged flute spikes torque almost instantaneously and snaps the brittle high-speed steel (HSS) shank flush inside the hole. Proper tap geometry, percent thread engagement, and cutting fluid prevent that failure. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3)*

> [!tip] Quick fact
> - **Tap chamfer sequence:** **Taper** (7–10 chamfered threads, $\approx 4^\circ\text{–}5^\circ$ per side) starts straight; **Plug** (3–5 threads, $\approx 8^\circ\text{–}10^\circ$) cuts general through-holes; **Bottoming** (1–2 threads, $\approx 30^\circ\text{–}35^\circ$) finishes threads to the bottom of a blind hole. *(Krar Sec. 5)*
> - **Why $75\ \%$ thread engagement is standard:** Increasing thread height from $75\ \%$ to $100\ \%$ adds **less than $5\ \%$** static stripping strength while roughly **tripling** tapping torque and breakage risk. *(Machinery's Handbook)*
> - **Cutting fluid rule by metal:** Use sulfurized cutting oil for steel, kerosene or specialized tapping fluid for aluminum, and tap **cast iron and free-machining brass dry**. *(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

### 3.1 Hand tap anatomy and flute types

The three-piece straight-flute hand tap set (taper, plug, bottoming) was introduced in [[Hand tools & bench work]]. Beyond standard straight flutes, bench and machine-shop practice relies on four distinct flute designs matched to hole type and workpiece ductility:

| Tap Type | Geometry & Cutting Action | Chip Flow Direction | Best Application |
|---|---|---|---|
| **Straight-flute hand tap** | 3 or 4 straight longitudinal grooves | Chips pack into flutes; must reverse $1/4$ turn to break | General hand tapping in cast iron, brass, and short holes |
| **Spiral-point (gun) tap** | Straight flutes with angled shear ground at the leading point | Pushes chips **forward** ahead of the tap | **Through-holes** only; strong core cross-section, high speed |
| **Spiral-flute (helical) tap** | Right-hand helical flutes (like a twist drill) | Pulls stringy chips **upward and out** of the hole | **Blind holes** in ductile metals (aluminum, mild steel, stainless) |
| **Thread-forming (roll / chipless) tap** | Fluteless lobed cross-section; no cutting edges | **Zero chips**; cold-forms metal plastically into thread profile | Ductile non-ferrous metals and low-carbon steel; produces stronger cold-worked threads |

*(Krar Sec. 5; Machinery's Handbook)*

![[bl-03-tap-geometry-and-engagement-curve.webp|480]]
*Chip evacuation paths for straight-flute, spiral-point, and spiral-flute taps (a), and the trade-off between relative stripping strength and tapping torque across $50\ \%$ to $100\ \%$ thread engagement (b). (Machinery's Handbook; Krar Sec. 5.)*

Notice why a **spiral-point (gun) tap** must never be driven to the bottom of a shallow blind hole: its angled point shoots chips straight down to the hole bottom, where they pack solid and snap the tap. Conversely, a **spiral-flute tap** lifts stringy steel or aluminum ribbons upward out of a blind hole, though its deep helical flutes leave a thinner core that snaps more easily if bent sideways by hand. *(Krar Sec. 5)*

### 3.2 Percent thread engagement, cutting TDS, and forming TDS

A **cutting tap** removes metal from the pilot bore wall outward to the major diameter $D$. From Section 2.1, a $100\ \%$ basic $60^\circ$ double thread depth equals $2(0.64952\,P) = 1.29904\,P$. For any target **percent thread engagement** $\%T$:

$$\text{TDS}_{\text{cut}} = D - \frac{\%T}{100}\,(1.29904\,P) = D - 0.01299\,(\%T)\,P \qquad (\text{ISO metric, mm})$$

$$\text{TDS}_{\text{cut}} = D - \frac{0.01299\,(\%T)}{n} \qquad (\text{Unified inch, in.})$$

Rearranging for the actual percent thread engagement produced by any standard drill diameter $d_{\text{drill}}$:

$$\%T_{\text{cut}} = \frac{D - d_{\text{drill}}}{1.29904\,P} \times 100 = \frac{n\,(D - d_{\text{drill}})}{1.29904} \times 100$$

For standard $75\ \%$ engagement, $0.01299 \times 75 = 0.9743$, so metric shops use the fast approximation $\text{TDS} \approx D - P$ (which yields $76.98\ \%$ engagement).[^metric-tds-77] For deep holes ($> 1.5D$) or tough stainless steels, shops deliberately open the tap drill slightly to **$60\ \%\text{ to }65\ \%$ engagement** so tapping torque stays safe while still exceeding the tensile strength of the mating bolt. *(Machinery's Handbook)*

A **thread-forming (roll) tap** does not cut chips; its smooth lobes push metal radially inward from the thread roots to raise the thread crests. Because displaced metal flows inward into the bore, a forming tap requires a **significantly larger pilot hole** than a cutting tap of the same thread size:

$$\text{TDS}_{\text{form}} = D - 0.0068\,(\%T)\,P \qquad (\text{ISO metric, mm})$$

$$\text{TDS}_{\text{form}} = D - \frac{0.0068\,(\%T)}{n} \qquad (\text{Unified inch, in.})$$

Using a cutting-tap drill size with a thread-forming tap will seize and shatter the tap almost immediately. *(Machinery's Handbook)*

For legacy **$55^\circ$ Whitworth (BSW/BSF)** cutting taps, the sharp-V height is $H = \frac{P}{2\tan(27.5^\circ)} = 0.96049\,P$ and the basic double depth is $1.28065\,P$, giving $\text{TDS}_{\text{BSW}} = D - \frac{0.01281\,(\%T)}{n}$. *(Hajra Choudhury Vol. 1, Ch. 16)*

### 3.3 Bench tapping procedure, blind-hole allowance, and broken-tap recovery

Accurate hand tapping depends on square alignment, the right cutting fluid, and regular chip breaking:
1. **Countersink the pilot hole** lightly ($90^\circ$ countersink to roughly $1.05D$) so the taper tap enters smoothly without raising a top burr.
2. **Select the wrench:** Use a **T-handle tap wrench** for small taps (under about $\text{M6}$ or $1/4\text{ in.}$) to keep finger feel sensitive, and a **straight-bar tap wrench** gripped symmetrically with both hands for larger taps so no bending moment acts on the shank.
3. **Check squareness** after the first 2 turns by placing a small machinist's try square against the tap shank in two perpendicular planes ($90^\circ$ apart). Correct any tilt immediately while the threads are still shallow; once full threads bite, forcing the tap sideways snaps it.
4. **Cut and break chips:** Rotate clockwise **$1/2\text{ to }3/4$ turn**, then reverse counterclockwise **$1/4$ turn** until you feel the chip snap cleanly. Clear packed chips from blind holes frequently with a brush or magnet (never bare compressed air directed at your face). *(Krar Sec. 5; Chapman Pt. 1, Ch. 3)*

| Workpiece Material | Recommended Tapping Fluid | Shop Reason |
|---|---|---|
| **Mild / Carbon steel** | Sulfurized cutting oil or lard oil | Reduces flank welding and built-up edge |
| **Stainless / Alloy steel** | Heavy-duty EP (chlorinated/sulfurized) tapping paste | High work-hardening rate demands extreme-pressure film |
| **Aluminum alloys** | Kerosene, mineral spirits, or aluminum tapping fluid | Prevents gummy galling and torn threads |
| **Cast iron** | **Dry** (no oil) | Graphite flakes self-lubricate; oil turns iron dust into abrasive paste |
| **Free-machining brass** | **Dry** (or light paraffin oil for tough bronze) | Short brittle chips clear cleanly without fluid |

*(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

For **blind holes**, the drilled cylindrical depth $L_{\text{cyl}}$ must exceed the required full-thread engagement length $L_{\text{full}}$ to accommodate both the tap's unthreaded chamfer lead $L_{\text{chamfer}}$ and a chip clearance pocket $L_{\text{chip}}$ at the bottom (typically $2P\text{ to }3P$):

$$L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}}$$

If the drill-press depth stop is set from the drill tip rather than the full-diameter shoulder, add the standard $118^\circ$ twist-drill point cone length $L_{\text{cone}} = \frac{d_{\text{drill}}}{2\tan(59^\circ)} \approx 0.300\,d_{\text{drill}}$:

$$L_{\text{tip}} = L_{\text{cyl}} + \frac{d_{\text{drill}}}{2\tan(59^\circ)}$$

*(Krar Sec. 5; Machinery's Handbook)*

If a tap still snaps inside a hole, recovery follows an escalating sequence:
- **Fluted tap extractor (Walton extractor):** Hardened steel fingers slide down the broken tap's flutes so a wrench can back the stub out (works only when the tap is not wedged solid).
- **Welding a nut** onto a protruding stub (heat also relaxes interference slightly).
- **Electrical Discharge Machining (EDM / tap disintegrator):** Erodes the hardened HSS core cleanly without damaging the surrounding thread walls.
- **Carbide drill-out or chemical dissolution** (alum solution dissolves steel taps stuck in aluminum or brass without attacking the non-ferrous housing).

When internal threads strip out in soft aluminum or cast iron, permanent repair uses a **helical wire thread insert (Heli-Coil)**: the damaged hole is drilled oversize, tapped with a dedicated STI (Screw Thread Insert) tap, and fitted with a coiled stainless-steel diamond-wire insert that restores the original nominal thread size with higher wear resistance. *(Krar Sec. 5; Machinery's Handbook)*

> [!example] Worked Example 2: Cutting vs. forming tap drill sizes and blind-hole depth
> **(a)** For an `M10 × 1.5` internal thread, compute the exact **cutting tap drill size** at $75\ \%$ engagement, compare it with the standard $8.5\text{ mm}$ drill bit (finding actual $\%T$), and compute the **thread-forming (roll) tap drill size** at $65\ \%$ engagement (selecting the nearest $0.1\text{ mm}$ drill).
> **(b)** For a `3/8-16 UNC` thread, compute the $75\ \%$ cutting tap drill size in inches and verify the actual percent thread produced by a standard $5/16\text{ in.}$ drill.
> **(c)** A blind `M10 × 1.5` hole requires $L_{\text{full}} = 20.0\text{ mm}$ of full thread using a plug tap ($4P$ chamfer) and $2P$ chip clearance. Calculate the required cylindrical drill depth $L_{\text{cyl}}$ and total drill-tip depth $L_{\text{tip}}$ for an $8.5\text{ mm}$ twist drill ($118^\circ$ point). *(Krar Sec. 5; Machinery's Handbook)*
>
> **Basis:** ISO/Unified $60^\circ$ thread form; $100\ \%$ cutting double depth $= 1.29904\,P$; forming factor $= 0.0068\,(\%T)\,P$.
>
> **Part (a): `M10 × 1.5` cutting vs. forming TDS ($D = 10.0\text{ mm}$, $P = 1.5\text{ mm}$)**
>
> Cutting tap at $75\ \%$:
> $\text{TDS}_{\text{cut},75} = 10.0\text{ mm} - 0.01299(75)(1.5\text{ mm}) = 10.0 - 1.461 = 8.539\text{ mm}$
>
> Actual $\%T$ with standard $8.5\text{ mm}$ drill (matching the $D - P = 8.5\text{ mm}$ rule):
> $\%T = \dfrac{10.0 - 8.5}{1.29904 \times 1.5} \times 100 = \dfrac{1.5}{1.9486} \times 100 = 77.0\ \%$
>
> Thread-forming tap at $65\ \%$:
> $\text{TDS}_{\text{form},65} = 10.0\text{ mm} - 0.0068(65)(1.5\text{ mm}) = 10.0 - 0.663 = 9.337\text{ mm}$
>
> Nearest $0.1\text{ mm}$ drill $= 9.3\text{ mm}$, giving $\%T_{\text{form}} = \dfrac{10.0 - 9.3}{0.0068 \times 1.5} = 68.6\ \%$.
>
> **Part (b): `3/8-16 UNC` cutting TDS ($D = 0.3750\text{ in.}$, $n = 16\text{ TPI}$)**
>
> $\text{TDS}_{75} = 0.3750\text{ in.} - \dfrac{0.01299(75)}{16} = 0.3750 - 0.06089 = 0.3141\text{ in.}$
>
> Standard $5/16\text{ in.} = 0.3125\text{ in.}$ drill actual engagement:
> $\%T = \dfrac{16\,(0.3750 - 0.3125)}{1.29904} \times 100 = \dfrac{1.0000}{1.29904} \times 100 = 77.0\ \%$
>
> **Part (c): Blind-hole drill depth for `M10 × 1.5` ($d_{\text{drill}} = 8.5\text{ mm}$)**
>
> $L_{\text{chamfer}} = 4P = 4(1.5\text{ mm}) = 6.0\text{ mm}$, $\qquad L_{\text{chip}} = 2P = 2(1.5\text{ mm}) = 3.0\text{ mm}$
>
> $L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}} = 20.0 + 6.0 + 3.0 = 29.0\text{ mm}$
>
> $L_{\text{cone}} = \dfrac{d_{\text{drill}}}{2\tan(59^\circ)} = \dfrac{8.5\text{ mm}}{2(1.6643)} = 2.55\text{ mm}$
>
> $L_{\text{tip}} = 29.0\text{ mm} + 2.55\text{ mm} = 31.55\text{ mm}$
>
> > [!success] Answer
> > - **(a) `M10 × 1.5`:** Cutting $75\ \%$ TDS $= \mathbf{8.54\text{ mm}}$ (standard **$8.5\text{ mm}$** drill gives $77.0\ \%$); forming $65\ \%$ TDS $= \mathbf{9.34\text{ mm}}$ (use **$9.3\text{ mm}$** drill, $0.8\text{ mm}$ larger than cutting drill).
> > - **(b) `3/8-16 UNC`:** $75\ \%$ TDS $= \mathbf{0.3141\text{ in.}}$; standard **$5/16\text{ in.}$** drill gives $77.0\ \%$ thread.
> > - **(c) Blind-hole depth:** Cylindrical depth $L_{\text{cyl}} = \mathbf{29.0\text{ mm}}$; drill-tip depth $L_{\text{tip}} = \mathbf{31.6\text{ mm}}$ (with a bottoming tap finishing the last $3P$, $L_{\text{cyl}}$ could shrink by $\approx 3\text{ to }4\text{ mm}$).

## 4. External hand threading with dies and pipe stocks

External threads on round rods, studs, and pipes are cut at the bench using a hardened **threading die** clamped inside a two-handled **die stock**. Unlike a tap surrounded by workpiece metal, a die surrounds the rod; its main failure modes are starting crooked (producing drunken, tilted threads) and tearing the thread crests because the starting rod was too large or unchamfered. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3)*

> [!tip] Quick fact
> - **Blank rod undersizing:** Turn or file the rod **$0.05\text{ to }0.15\text{ mm}$ ($0.002\text{ to }0.005\text{ in.}$) smaller** than the nominal major diameter $D$ before threading with a die so the metal does not crowd the die roots and tear crests. *(Krar Sec. 5; Machinery's Handbook)*
> - **Pipe threading tool:** The bench tool used to cut tapered external threads on steel pipe is called a **pipe stock** (or **pipe die stock**). *(Hajra Choudhury Vol. 1, Ch. 16)*
> - **Die orientation:** Always start a threading die with its **chamfered lead side** (usually stamped with the thread size) facing the workpiece. *(Krar Sec. 5)*

### 4.1 Threading die types and adjustment

| Die Type | Construction | Adjustability | Primary Bench Role |
|---|---|---|---|
| **Round split (button) die** | Hardened ring with 3–5 chip clearance holes and one radial split | Adjustable ($\pm 0.1\text{ mm}$) via center tapered screw or outer stock screws | Standard external thread cutting; opened for rough pass, closed for finish pass |
| **Solid hexagonal die (die nut)** | Rigid hex nut with cutting flutes; no split | Non-adjustable | **Rethreading / chasing** bruised or rusted existing threads; driven with a wrench |
| **Two-piece adjustable die** | Two separate hardened half-dies seated in a collet guide | Wide pitch-diameter adjustment | Heavy manual threading with superior axial alignment from the collet bushing |
| **Pipe die stock (ratcheting)** | Interchangeable tapered chasers or solid NPT/BSPT die heads in a ratchet handle | Fixed taper ($1:16$); some heads adjustable | Cutting external NPT or BSPT threads on steel and galvanized pipe |

*(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

![[bl-04-threading-die-and-blank-prep.webp|480]]
*Top view of a round split adjustable die showing chip clearance holes and pitch-diameter adjusting screw (a), and cross-section of a die starting squarely onto a $45^\circ$-chamfered, slightly undersized rod (b). (Krar Sec. 5; Chapman Pt. 1, Ch. 3.)*

### 4.2 Rod preparation, die technique, and pipe taper geometry

Before starting a round split die onto a mild-steel rod:
1. **Undersize the blank:** Reduce the rod diameter to $d_{\text{blank}} = D - (0.05\text{ to }0.15\text{ mm})$. As the die's cutting flanks plow through ductile steel, metal flows slightly outward toward the crests; an exact-nominal or oversize blank crowds the die root, raises cutting torque, and tears the thread crests.
2. **Chamfer the leading end at $45^\circ$** down to roughly the thread minor diameter ($D - 1.23P$). The chamfer is a conical pilot that centers the die's chamfered lead teeth automatically.
3. **Open the split die slightly** for the first pass, clamp the rod vertically in soft vise jaws, apply cutting oil, press straight down while turning clockwise until 2 to 3 full threads catch, then apply the same chip-breaking rhythm ($1/2$ turn forward, $1/4$ turn back).
4. **Close the die to final size** for a light finishing pass until a **thread ring gauge** or standard mating nut spins smoothly along the full thread length with no wobble. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3)*

For **NPT** ($60^\circ$) and **BSPT** ($55^\circ$) tapered pipe threads, the pitch cone tapers at **$1\text{ in }16$ on diameter** ($0.0625\text{ in./in.}$, or $3/4\text{ in./ft}$). Over an axial engagement length $L$, the diameter changes by:

$$\Delta D = \frac{L}{16} = 0.0625\,L, \qquad \alpha_{\text{taper}} = \arctan\!\left(\frac{1}{32}\right) = 1.7899^\circ \approx 1^\circ 47'$$

where $\alpha_{\text{taper}}$ is the half-angle between the tapered pitch cone and the pipe centerline. Hand-threading stops when the end of the pipe sits flush with the face of the pipe die (standard gauge length); over-threading cuts the pipe undersize so the fitting bottoms out before sealing. *(Machinery's Handbook; Krar Sec. 5)*

> [!example] Worked Example 3: External die blank sizing and NPT pipe taper change
> **(a)** A machinist must cut an `M16 × 2.0` external thread on a mild-steel stud using a round split die. Determine the recommended blank rod diameter $d_{\text{blank}}$ (using a $0.10\text{ mm}$ undersize) and the approximate minor diameter $d_3$ to which the $45^\circ$ lead chamfer should extend.
> **(b)** A `1/2-14 NPT` steel pipe has a nominal outside diameter $D_{\text{OD}} = 0.840\text{ in.}$ at the gauge plane and an effective external thread length $L_2 = 0.534\text{ in.}$ Compute the total diameter reduction $\Delta D$ from the gauge plane to the small end and verify the NPT taper half-angle. *(Machinery's Handbook; Krar Sec. 5)*
>
> **Basis:** Blank undersize $= 0.05\text{ to }0.15\text{ mm}$; ISO external minor diameter $d_3 = D - 1.2269\,P$; NPT taper $= 1:16$ on diameter.
>
> **Part (a): `M16 × 2.0` blank diameter and lead chamfer**
>
> $d_{\text{blank}} = D - 0.10\text{ mm} = 16.00\text{ mm} - 0.10\text{ mm} = 15.90\text{ mm}$
>
> $d_3 = D - 1.2269\,P = 16.00 - 1.2269(2.0) = 16.00 - 2.454 = 13.55\text{ mm}$
>
> **Part (b): `1/2-14 NPT` taper reduction and half-angle**
>
> $\Delta D = \dfrac{L_2}{16} = \dfrac{0.534\text{ in.}}{16} = 0.0334\text{ in.}$
>
> $d_{\text{small}} = D_{\text{OD}} - \Delta D = 0.840\text{ in.} - 0.0334\text{ in.} = 0.8066\text{ in.}$
>
> $\alpha_{\text{taper}} = \arctan\!\left(\dfrac{1}{2 \times 16}\right) = \arctan(0.03125) = 1.7899^\circ = 1^\circ 47.4'$
>
> > [!success] Answer
> > - **(a) `M16 × 2.0` stud:** Turn blank to **$15.90\text{ mm}$** and chamfer the leading end at $45^\circ$ down to **$\approx 13.5\text{ mm}$**.
> > - **(b) `1/2-14 NPT` pipe:** Diameter reduces by **$\Delta D = 0.0334\text{ in.}$** to **$0.8066\text{ in.}$** at the small end; taper half-angle $= \mathbf{1^\circ 47'}$.

## 5. Precision bench fitting: filing, reaming, and key/dowel assembly

Even after a part leaves a drill press, shaper, or milling machine, mating components often require **bench fitting** so keys seat without rock, dowel pins align housings repeatably, and sliding gibs move without binding. Precision fitting combines controlled hand metal removal (draw filing and hand reaming) with immediate geometric verification using straightedges, squares, feeler gauges, and limit tolerances from [[Tolerances, fits & standards]]. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3–4)*

> [!tip] Quick fact
> - **Draw filing finish:** Grasping a **single-cut smooth file** at both ends and pulling/pushing it sideways perpendicular to the blade (**draw filing**) removes cross-file ridges and produces a smooth, flat finish to size. *(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*
> - **Safe-edge files:** A **hand file** (parallel width, tapered thickness) or **pillar file** (narrower, for slots and keyways) carries one smooth **safe edge** with no teeth so the worker can file one wall of a $90^\circ$ corner without scarring the adjacent face. *(Krar Sec. 5)*
> - **Light-gap sensitivity:** Holding a **knife-edge straightedge** or **try square** against a filed face in front of a bright light reveals flatness or squareness errors down to roughly **$0.005\text{ mm}$ ($0.0002\text{ in.}$)** by eye alone. *(Chapman Pt. 1, Ch. 3)*

### 5.1 Precision filing, flatness, and squareness checks

Basic file anatomy (length measured **point to heel**, excluding the unhardened **tang**; single-cut vs. double-cut; pinning cleared with a **file card**) was covered in [[Hand tools & bench work]]. When filing a mating face to a tight fit, technique shifts through three controlled stages:
1. **Cross-filing (roughing):** Push a double-cut bastard or second-cut file diagonally across the work at roughly $30^\circ\text{ to }45^\circ$, alternating diagonals every few strokes. Crossing the lay immediately reveals high spots where the new scratch direction cuts across the old one.
2. **Draw-filing (sizing and smoothing):** Switch to a **single-cut smooth** or **dead-smooth file** rubbed lightly with chalk to prevent **pinning** (embedded metal chips that gouge deep scratches). Grip the file near both ends with thumbs behind the blade and draw it smoothly along the workpiece axis, lifting slightly on the return stroke.
3. **Verification:** Wipe chips clean and place a **knife-edge straightedge** across the face lengthwise, crosswise, and along both diagonals against a light source. Check adjacent $90^\circ$ faces with a hardened **machinist's try square** and quantify any gap with **feeler (thickness) gauges** (typically $0.03\text{ to }1.00\text{ mm}$ blades). *(Krar Sec. 5; Chapman Pt. 1, Ch. 3)*

### 5.2 Hand reaming for precision bores and taper-pin holes

A standard twist drill cuts slightly oversize, leaves spiral feed marks, and rarely holds roundness tighter than $\pm 0.08\text{ mm}$. Whenever a drawing specifies an ISO **H7** locating bore (for a dowel pin, press-fit bushing, or precision pivot), the hole is drilled undersize by a controlled **reaming allowance** and finished with a **hand reamer**. *(Krar Sec. 5; Machinery's Handbook)*

| Nominal Hole Diameter $D$ | Recommended Hand-Reaming Stock Allowance | Pre-Ream Drill Size |
|---|---|---|
| $D \le 10\text{ mm}$ ($< 3/8\text{ in.}$) | $0.10\text{ to }0.15\text{ mm}$ ($0.004\text{ to }0.006\text{ in.}$) | $D - 0.1\text{ mm}$ |
| $10 < D \le 25\text{ mm}$ ($3/8\text{ to }1\text{ in.}$) | $0.15\text{ to }0.25\text{ mm}$ ($0.006\text{ to }0.010\text{ in.}$) | $D - 0.2\text{ mm}$ |
| $D > 25\text{ mm}$ ($> 1\text{ in.}$) | $0.25\text{ to }0.40\text{ mm}$ ($0.010\text{ to }0.015\text{ in.}$) | $D - 0.3\text{ mm}$ |

*(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

Why do quality hand reamers use **left-hand spiral flutes** (for a right-hand clockwise cut)? A right-hand spiral flute acts like a corkscrew when turned clockwise, pulling the reamer aggressively forward into the bore until it jams and chatters. A **left-hand spiral flute** pushes gently backward against the feed, giving smooth, chatter-free hand control and bridging keyways or oil grooves smoothly without dropping a tooth into the slot. Remember the ironclad rule from [[Hand tools & bench work]]: **never rotate a hand reamer backward (counterclockwise)**, even while withdrawing it from a finished bore, because reversing traps chips behind the cylindrical margins and chips the razor edges. *(Krar Sec. 5)*

![[bl-05-hand-reaming-and-precision-fitting.webp|480]]
*Hand reamer anatomy showing the square drive tang, left-hand spiral flutes, and long tapered starting lead (a), alongside the knife-edge straightedge light-gap test and feeler-gauge keyway check (b). (Krar Sec. 5; Chapman Pt. 1, Ch. 3.)*

**Taper-pin hand reamers** finish conical bores for solid tapered locating pins. Standard taper ratios differ by system:
- **ISO Metric taper pins (ISO 2339):** **$1:50$ taper on diameter** ($\Delta D = L/50$).
- **American Standard taper pins (ASME B18.8.2):** **$1:48$ taper on diameter** ($1/4\text{ in./ft}$, $\Delta D = L/48$).[^taper-pin-split]

For any taper ratio $T = \frac{D_{\text{large}} - D_{\text{small}}}{L}$, the small-end diameter is:

$$D_{\text{small}} = D_{\text{large}} - T\,L$$

*(Machinery's Handbook)*

### 5.3 Fitting keys, dowels, and mating assemblies

In [[Tolerances, fits & standards]], fits between cylindrical shafts and bores are divided into **clearance fits** (shaft always smaller than hole, e.g., `H7/g6` sliding), **transition fits** (slight clearance or slight interference, e.g., `H7/k6` push/locating), and **interference fits** (shaft always larger than hole, e.g., `H7/p6` press). At the bench, two classic fitting jobs apply these tolerances directly:
- **Sunk key and gib-head key fitting:** A parallel sunk key must have a **snug side-to-side fit** in both shaft and hub keyways (zero rotational backlash) with a slight **top clearance** ($0.05\text{ to }0.15\text{ mm}$, checked with a feeler gauge) so the key transmits torque through its sides rather than cocking the hub off-center. A **taper key** (standard **$1:100$ taper** on its top face) is hand-filed and spotted with bearing blue until $70\ \%+$ of its tapered top bears evenly against the hub slot while driving home.
- **Dowel-pin assembly:** Two hardened dowel pins fix the exact position of split gearboxes or die shoes before bolts carry the clamping load. One mating plate is reamed for a **press fit** (retaining the pin), while the matching plate is reamed for a **slip/sliding fit** so the housing can be disassembled cleanly. In blind dowel holes, either grind a narrow **air-vent flat** along the pin or drill a small bleed hole; otherwise trapped air or oil compresses like a hydraulic piston and prevents the pin from seating. *(Chapman Pt. 1, Ch. 4; Machinery's Handbook)*

> [!example] Worked Example 4: Hand reaming an H7/g6 locating bore and sizing an ISO taper pin
> **(a)** A bearing housing requires a $20\text{ mm}$ hand-reamed locating bore to mate with a shaft in an ISO `20 H7/g6` clearance fit, where `20 H7` $= 20.000\text{ to }20.021\text{ mm}$ and `20 g6` $= 19.980\text{ to }19.993\text{ mm}$. Select the pre-ream twist drill diameter and compute the minimum and maximum radial clearances of the assembled fit.
> **(b)** An ISO $1:50$ taper pin has a large-end diameter $D_{\text{large}} = 8.00\text{ mm}$ and length $L = 60.0\text{ mm}$. Compute its small-end diameter $D_{\text{small}}$ and the starting pilot drill diameter needed before hand-reaming with a $1:50$ taper-pin reamer. *(Machinery's Handbook; Krar Sec. 5)*
>
> **Basis:** Hand-reaming allowance for $10 < D \le 25\text{ mm}$ is $0.15\text{ to }0.25\text{ mm}$ (use $0.20\text{ mm}$); clearance limits from [[Tolerances, fits & standards]].
>
> **Part (a): Pre-ream drill size and `20 H7/g6` diametral clearances**
>
> Pre-ream drill diameter:
> $d_{\text{drill}} = D - \text{allowance} = 20.00\text{ mm} - 0.20\text{ mm} = 19.80\text{ mm}$
>
> Minimum diametral clearance (tightest fit: smallest hole $-$ largest shaft):
> $C_{\min} = H_{\min} - S_{\max} = 20.000\text{ mm} - 19.993\text{ mm} = 0.007\text{ mm}$ ($7\ \mu\text{m}$)
>
> Maximum diametral clearance (loosest fit: largest hole $-$ smallest shaft):
> $C_{\max} = H_{\max} - S_{\min} = 20.021\text{ mm} - 19.980\text{ mm} = 0.041\text{ mm}$ ($41\ \mu\text{m}$)
>
> **Part (b): ISO $1:50$ taper pin small-end diameter**
>
> $D_{\text{small}} = D_{\text{large}} - T\,L = 8.00\text{ mm} - \left(\dfrac{1}{50}\right)(60.0\text{ mm}) = 8.00 - 1.20 = 6.80\text{ mm}$
>
> Pilot drill before taper-pin reaming: drill slightly below $D_{\text{small}}$, e.g., **$6.6\text{ to }6.7\text{ mm}$**, so the taper reamer cleans up the entire conical wall down to the small end.
>
> > [!success] Answer
> > - **(a) `20 H7/g6` bore:** Pre-ream drill $= \mathbf{19.80\text{ mm}}$ ($0.20\text{ mm}$ allowance); diametral clearance ranges from **$0.007\text{ mm}$ to $0.041\text{ mm}$**.
> > - **(b) ISO $1:50$ taper pin:** Small-end diameter $D_{\text{small}} = \mathbf{6.80\text{ mm}}$; pilot drill **$\approx 6.6\text{ to }6.7\text{ mm}$**.

## 6. Hand scraping, three-plate flatness generation, and bench lapping

A milled or ground cast-iron machine-tool bedway looks smooth to the eye, yet under a master straightedge it still carries waviness from cutting forces, thermal distortion, and clamping spring-back. When a lathe saddle must glide smoothly over a bedway for decades without rocking or seizing, or when a metrology shop must generate a dead-flat reference plate from scratch, machinists turn to **hand scraping** and **bench lapping**. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3–4; Machinery's Handbook)*

> [!tip] Quick fact
> - **Scraping cut depth:** A single pass of a carbide-tipped flat hand scraper removes only **$0.005\text{ to }0.015\text{ mm}$ ($0.0002\text{ to }0.0006\text{ in.}$)** of metal per stroke. *(Krar Sec. 5)*
> - **Precision bearing-spot density:** Precision machine-tool ways and surface plates target **20 to 25+ Prussian-blue bearing spots per square inch** ($25\text{ mm} \times 25\text{ mm}$) covering **$40\ \%\text{ to }60\ \%$** of the total contact area. *(Machinery's Handbook; Chapman Pt. 1, Ch. 4)*
> - **Lapping hardness rule:** The **lap must always be softer than the workpiece** (typically close-grained cast iron, copper, brass, or lead) so loose abrasive grains embed ("charge") into the lap and micro-cut the harder workpiece instead of vice versa. *(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

### 6.1 Hand scraping, Prussian-blue spotting, and frosting

Recall from [[Hand tools & bench work]] the three hand scraper shapes: **flat scraper** (flat ways and plates), **half-round scraper** (concave babbitt or bronze journal bearings), and **three-square (triangular) scraper** (three sharp edges for deburring holes and scraping small curved bores).

The spotting-and-scraping cycle works as follows:
1. **Apply bearing blue thinly:** Roll an ultra-thin film (just a few micrometers thick) of **Prussian blue** (or oil-soluble spotting ink) onto the master surface plate or mating shaft. A thick coat transfers onto valleys as well as peaks and hides true geometry.
2. **Rub lightly and inspect:** Slide the workpiece gently across the blued master plate without rocking. Dark blue transfer patches mark the microscopic high spots.
3. **Scrape at $30^\circ\text{ to }45^\circ$:** Shave off only the blue patches with short, controlled push strokes (using a slightly crowned blade edge so corners never dig grooves).
4. **Alternate stroke direction by $90^\circ$** on every subsequent pass (checkerboard pattern) so tiny tool chatter marks never align into periodic waves.
5. **Frosting (flaking):** Once the surface hits the target spot density (20 to 25+ spots per $25\text{ mm} \times 25\text{ mm}$ square), many machine builders cut shallow crescent-shaped pockets across the flat bearing islands (**frosting**). Those microscopic pockets trap lubricating oil so the mating carriage floats on a continuous oil film instead of wringing dry and suffering stick-slip chatter. *(Chapman Pt. 1, Ch. 4; Machinery's Handbook)*

### 6.2 Whitworth's three-plate method (originating flatness without a master)

Suppose you have no master surface plate at all and must manufacture one from three rough cast-iron slabs. Why can you not simply rub **two** plates ($A$ and $B$) together with Prussian blue and scrape high spots until they show $100\ \%$ contact?

The answer is pure geometry: **a concave sphere and a convex sphere of equal radius mate with $100\ \%$ contact everywhere**, yet neither plate is flat. If curvature is denoted by $\kappa$, rubbing two plates together enforces only one equation:

$$\kappa_A + \kappa_B = 0 \implies \kappa_A = -\kappa_B$$

which has infinitely many curved solutions ($\kappa_A = +c$, $\kappa_B = -c$).

In 1840, Joseph Whitworth solved this foundational metrology problem with the **three-plate method** using three plates ($A$, $B$, and $C$):
1. Spot and scrape $A$ against $B$ until they mate evenly ($\kappa_A = -\kappa_B$).
2. Spot and scrape $C$ against $A$ until they mate evenly ($\kappa_C = -\kappa_A$). Now $B$ and $C$ both have the same sign of curvature ($\kappa_B = \kappa_C$).
3. Spot $B$ directly against $C$. Any shared concavity or convexity immediately doubles into a glaring contact mismatch (two convex faces rock on the center; two concave faces touch only at the rim). Scrape $B$ and $C$ equally to bring them into contact ($\kappa_B = -\kappa_C$).
4. Repeat the cycle ($A\text{–}B$, $B\text{–}C$, $C\text{–}A$). The only surface that satisfies all three pairwise equations simultaneously is a true plane:

$$\kappa_A = -\kappa_B, \quad \kappa_B = -\kappa_C, \quad \kappa_C = -\kappa_A \implies \kappa_A = \kappa_B = \kappa_C = 0$$

*(Chapman Pt. 1, Ch. 3; Machinery's Handbook)*

![[bl-06-three-plate-method-and-scraping.webp|480]]
*Why two plates can mate perfectly while curved versus Whitworth's three-plate cycle forcing zero curvature (a), and Prussian-blue bearing-spot progression from rough contact to a precision machine way (b). (Chapman Pt. 1, Ch. 3–4; Machinery's Handbook.)*

### 6.3 Bench lapping and honing fundamentals

When a flat seal face, gauge block, or hardened valve seat requires flatness tighter than scraping can achieve ($\le 0.0005\text{ mm}$) and a mirror finish ($R_a \approx 0.025\text{ to }0.1\ \mu\text{m}$), the bench worker uses **hand lapping**.

> [!info] Lapping vs. Honing
> **Lapping** is a low-speed, low-pressure, **three-body abrasive** process in which loose abrasive powder (silicon carbide, aluminum oxide, or diamond paste) suspended in a light oil or kerosene vehicle is **charged** (embedded) into a **softer grooved lap plate** (cast iron, copper, brass, or lead). Moving the harder workpiece in a continuous **figure-eight path** across the charged lap distributes wear evenly across the plate and produces non-directional, ultra-flat surfaces.
>
> **Honing** is a **bonded-abrasive** process using fine abrasive sticks mounted in an expanding mandrel that simultaneously rotates and reciprocates inside a cylindrical bore (such as an engine cylinder or hydraulic barrel). That motion leaves a **$45^\circ$ cross-hatch** oil-retention finish.
>
> *(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16; Machinery's Handbook)*

Never apply heavy downward force during lapping: excessive pressure crushes abrasive grains and overheats the workpiece so thin parts warp once they cool. Similarly, never rub a workpiece back and forth in one straight track on a cast-iron lapping plate, because a straight path wears a hollow groove into the lap and destroys its flatness. *(Machinery's Handbook)*

> [!example] Worked Example 5: Hand scraping pass count and bearing-area percentage
> A cast-iron machine slideway measures $0.060\text{ mm}$ convex along its length against a master straightedge.
> **(a)** If each scraping pass removes an average of $0.008\text{ mm}$ from the high zone, estimate the minimum number of full scraping passes required to bring the way flat.
> **(b)** After finishing, a $25\text{ mm} \times 25\text{ mm}$ inspection square shows **24 uniformly distributed Prussian-blue spots** with an average individual spot area of $12.5\text{ mm}^2$. Compute the bearing-contact percentage and judge whether it meets precision machine-way standards ($20\text{–}25+$ spots/in², $40\ \%\text{–}60\ \%$ bearing area). *(Adapted from Chapman Pt. 1, Ch. 4; Machinery's Handbook)*
>
> **Basis:** Uniform average cut depth per pass; $25\text{ mm} \times 25\text{ mm} = 625\text{ mm}^2$ standard metric spotting grid (equivalent to $1\text{ in.}^2$).
>
> **Part (a): Minimum number of scraping passes**
>
> $N_{\text{passes}} = \dfrac{e_{\text{flat}}}{t_{\text{pass}}} = \dfrac{0.060\text{ mm}}{0.008\text{ mm/pass}} = 7.50\text{ passes} \implies \mathbf{8\text{ passes}}$
>
> **Part (b): Bearing-contact area percentage**
>
> $A_{\text{grid}} = 25.0\text{ mm} \times 25.0\text{ mm} = 625.0\text{ mm}^2$
>
> $A_{\text{contact}} = n_{\text{spots}} \times A_{\text{spot}} = 24 \times 12.5\text{ mm}^2 = 300.0\text{ mm}^2$
>
> $\%A_{\text{bearing}} = \dfrac{A_{\text{contact}}}{A_{\text{grid}}} \times 100 = \dfrac{300.0\text{ mm}^2}{625.0\text{ mm}^2} \times 100 = 48.0\ \%$
>
> > [!success] Answer
> > - **(a) Scraping passes:** **$8\text{ passes}$** minimum (alternating stroke angle by $90^\circ$ each pass).
> > - **(b) Bearing contact:** **$48.0\ \%$** with **24 spots** per $25 \times 25\text{ mm}$ square, which satisfies both precision machine-way criteria ($20\text{–}25+$ spots and $40\ \%\text{–}60\ \%$ contact area).

## 7. Self-checks

> [!question]- 1. Why must aluminum sheet or plate be marked out with a soft lead pencil instead of a hardened steel scriber?
> > [!success]- Answer
> > A hardened steel scriber scratches through aluminum's protective oxide film and creates sharp surface grooves that concentrate stress and trigger fatigue cracks or localized corrosion under load. A soft lead pencil leaves a clear dark line without scoring the metal.

> [!question]- 2. A round steel shaft of diameter $D = 40.0\text{ mm}$ sits in a $90^\circ$ V-block whose theoretical V-vertex is $20.0\text{ mm}$ above the surface plate. What is the height of the shaft's top surface above the surface plate?
> > [!success]- Answer
> > Centerline height $h_c = h_v + \frac{D}{\sqrt{2}} = 20.0 + \frac{40.0}{1.4142} = 20.0 + 28.28 = 48.28\text{ mm}$. Top surface height $h_{\text{top}} = h_c + \frac{D}{2} = 48.28 + 20.00 = \mathbf{68.28\text{ mm}}$.

> [!question]- 3. Why does a thread-forming (roll) tap require a larger pilot hole than a cutting tap of the exact same nominal thread size?
> > [!success]- Answer
> > A cutting tap removes metal outward to form the thread valleys, whereas a thread-forming tap has no cutting edges and plastically displaces metal radially **inward** to build the thread crests. A larger pilot hole ($\text{TDS}_{\text{form}} = D - 0.0068\,(\%T)\,P$) provides the exact volume for inward metal flow without seizing the tap.

> [!question]- 4. A machinist drills a blind hole in mild steel and tries to tap it with a spiral-point (gun) tap. What physical failure will occur, and which tap should have been used instead?
> > [!success]- Answer
> > A spiral-point (gun) tap drives chips **forward** ahead of the tool; in a blind hole, chips pack solid against the bottom until torque spikes and snaps the tap. Use a **spiral-flute tap** (which pulls stringy chips upward out of the blind hole) or a standard 3-piece hand tap set (taper, plug, bottoming) with frequent chip clearing.

> [!question]- 5. Why is a round blank turned $0.05\text{ to }0.15\text{ mm}$ smaller than nominal major diameter $D$ before external threading with a hand die?
> > [!success]- Answer
> > During die cutting, ductile metal flows slightly outward toward the crests. Starting with an exact-nominal or oversize blank crowds the die roots, raises torque, and tears the finished thread crests.

> [!question]- 6. What happens if you rotate a hand reamer counterclockwise while pulling it out of a finished bore?
> > [!success]- Answer
> > Turning a hand reamer backward wedges metal chips between the bore wall and the back of the cutting lands. Those trapped chips fracture the cutting edges and score the bore. Always rotate clockwise both while feeding in and while withdrawing.

> [!question]- 7. Why can rubbing two cast-iron plates together with Prussian blue fail to produce a true flat surface, and how does Whitworth's three-plate method eliminate that error?
> > [!success]- Answer
> > Two plates can mate with $100\ \%$ contact while one is concave ($-\kappa$) and the other is equally convex ($+\kappa$). Introducing a third plate $C$ and spotting all three pairs ($A\text{–}B$, $B\text{–}C$, $C\text{–}A$) enforces $\kappa_A = -\kappa_B$, $\kappa_B = -\kappa_C$, and $\kappa_C = -\kappa_A$, whose only solution is $\kappa_A = \kappa_B = \kappa_C = 0$ (zero curvature).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Bolt-Circle Coordinates & V-Block Centerline Height
- **Spot it:** Keywords `bolt circle`, `PCD`, `equally spaced holes`, `divider chord`, `Cartesian coordinates`, `V-block`, `90-degree V`, `height gauge`.
- **3-Minute Steps:**
  1. Convert any inch shaft or PCD dimension to millimeters ($1\text{ in.} = 25.4\text{ mm}$) if mixed units appear.
  2. For $n$ holes on radius $R = D_{\text{PCD}}/2$: chord $c = 2R\sin(180^\circ/n)$; hole coordinates $x_k = x_0 + R\cos\theta_k$, $y_k = y_0 + R\sin\theta_k$.
  3. For a cylinder of diameter $D$ in a $\theta$-degree V-block: $h_c = h_v + \frac{D}{2\sin(\theta/2)}$ (for $\theta = 90^\circ$, $h_c = h_v + 0.7071\,D$).
- **Traps & conventions:** Using $D$ instead of $R = D/2$ inside $x_k$ and $y_k$, or forgetting to add $D/2$ when the question asks for the **top** of the shaft rather than the centerline.
- **Sanity check:** For $n = 6$, chord $c = R$ exactly. For a $90^\circ$ V-block, the center sits $\approx 0.707\,D$ above the V-vertex (always larger than $0.5\,D$).

### Pattern 2: Cutting vs. Forming Tap Drill Size & Percent Thread Engagement
- **Spot it:** Keywords `tap drill size`, `TDS`, `M10 × 1.5`, `3/8-16 UNC`, `percent thread`, `forming tap`, `roll tap`.
- **3-Minute Steps:**
  1. Confirm whether the tap is a **cutting tap** ($0.01299$ factor) or a **forming/roll tap** ($0.0068$ factor).
  2. Metric cutting: $\text{TDS} = D - 0.01299\,(\%T)\,P$ (or quick rule $D - P$ at $77\ \%$). Unified cutting: $\text{TDS} = D - \frac{0.01299\,(\%T)}{n}$.
  3. To check actual $\%T$ of a given drill bit $d_{\text{drill}}$: $\%T = \frac{D - d_{\text{drill}}}{1.29904\,P} \times 100$.
- **Traps & conventions:** Plugging TPI $n$ where pitch $P = 1/n$ belongs, or using the cutting formula for a chipless forming tap.
- **Sanity check:** Cutting TDS is roughly $D - P$; forming TDS is roughly $D - 0.45P$ to $D - 0.5P$ (always larger than cutting TDS, smaller than $D$).

### Pattern 3: Blind-Hole Drill Depth & Pipe / Taper-Pin Geometry
- **Spot it:** Keywords `blind hole`, `full thread depth`, `chamfer`, `drill point cone`, `NPT`, `1:16 taper`, `taper pin`, `1:50`, `1:48`.
- **3-Minute Steps:**
  1. Blind hole cylindrical depth: $L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}}$ (plug tap $\approx 4P$, bottoming $\approx 2P$; chip space $\approx 2P\text{–}3P$). Add $L_{\text{cone}} \approx 0.300\,d_{\text{drill}}$ only if asked for total drill-tip depth.
  2. Pipe taper (NPT/BSPT): $\Delta D = L/16$, half-angle $= 1^\circ 47'$.
  3. Taper pin: $D_{\text{small}} = D_{\text{large}} - T\,L$ with $T = 1/50$ (ISO metric) or $T = 1/48$ (US standard).
- **Traps & conventions:** Confusing taper on **diameter** ($1:16$) with taper on **radius** ($1:32$), which doubles the calculated half-angle error.
- **Sanity check:** NPT half-angle is always $1^\circ 47'$ (never $3^\circ 35'$). For any taper pin, $D_{\text{small}} < D_{\text{large}}$ by a few tenths to a couple of millimeters.

### Pattern 4: Hand-Reaming Allowance & Scraping / Fitting Verification
- **Spot it:** Keywords `hand reamer`, `reaming allowance`, `H7/g6`, `clearance`, `scraping passes`, `Prussian blue`, `bearing area`.
- **3-Minute Steps:**
  1. Pre-ream drill $= D - \text{allowance}$ ($0.10\text{–}0.15\text{ mm}$ for $D \le 10\text{ mm}$; $0.15\text{–}0.25\text{ mm}$ for $10\text{–}25\text{ mm}$; $0.25\text{–}0.40\text{ mm}$ for $> 25\text{ mm}$).
  2. Clearance fit limits: $C_{\min} = H_{\min} - S_{\max}$ and $C_{\max} = H_{\max} - S_{\min}$.
  3. Scraping passes $= \lceil e_{\text{flat}} / t_{\text{pass}} \rceil$; bearing area $\% = \frac{n_{\text{spots}} A_{\text{spot}}}{A_{\text{grid}}} \times 100$.
- **Traps & conventions:** Leaving too much stock for a hand reamer (over $0.5\text{ mm}$ overloads the flutes and tears the bore) or swapping $H_{\min}$ and $H_{\max}$ in clearance formulas.
- **Sanity check:** Typical precision bearing area is $40\ \%\text{ to }60\ \%$ (never $100\ \%$ on a scraped way, because valleys must remain to hold oil).

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| **Bolt-circle chord** | $c = 2R\sin\!\left(\dfrac{180^\circ}{n}\right) = D_{\text{PCD}}\sin\!\left(\dfrac{180^\circ}{n}\right)$ | $D_{\text{PCD}} = 2R$ pitch circle dia. ($\text{mm}$), $n$ holes |
| **Bolt-circle coordinates** | $x_k = x_0 + R\cos\theta_k, \quad y_k = y_0 + R\sin\theta_k$ | $(x_0, y_0)$ center from datums ($\text{mm}$), $\theta_k$ ($^\circ$) |
| **V-block shaft centerline height** | $h_c = h_v + \dfrac{D}{2\sin(\theta/2)} \xrightarrow{\theta=90^\circ} h_v + \dfrac{D}{\sqrt{2}}$ | $h_v$ vertex height, $D$ shaft dia. ($\text{mm}$), $\theta$ V-angle |
| **Thread lead and helix angle** | $L = mP, \quad P = \dfrac{1}{n}, \quad \tan\lambda = \dfrac{L}{\pi d_2}$ | $m$ starts, $P$ pitch, $n$ TPI, $d_2$ pitch dia. |
| **Cutting tap drill size ($60^\circ$)** | $\text{TDS}_{\text{cut}} = D - 0.01299\,(\%T)\,P = D - \dfrac{0.01299\,(\%T)}{n}$ | $D$ major dia., $\%T$ thread engagement (std. $75$) |
| **Metric quick tap drill rule** | $\text{TDS} \approx D - P$ | Gives $76.98\ \%$ thread engagement ($\text{mm}$) |
| **Forming (roll) tap drill size** | $\text{TDS}_{\text{form}} = D - 0.0068\,(\%T)\,P = D - \dfrac{0.0068\,(\%T)}{n}$ | Larger pilot hole for chipless cold forming |
| **Whitworth ($55^\circ$) cutting TDS** | $\text{TDS}_{\text{BSW}} = D - \dfrac{0.01281\,(\%T)}{n}$ | BSW/BSF $55^\circ$ profile ($H = 0.9605\,P$) |
| **Blind-hole drill depth** | $L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}}, \quad L_{\text{cone}} = \dfrac{d_{\text{drill}}}{2\tan(59^\circ)}$ | $118^\circ$ drill point: $L_{\text{cone}} \approx 0.300\,d_{\text{drill}}$ |
| **NPT / BSPT pipe taper** | $\Delta D = \dfrac{L}{16}, \quad \alpha_{\text{taper}} = \arctan\!\left(\dfrac{1}{32}\right) = 1^\circ 47'$ | $1:16$ taper on diameter ($3/4\text{ in./ft}$) |
| **Taper-pin small-end diameter** | $D_{\text{small}} = D_{\text{large}} - T\,L$ | $T = 1/50$ (ISO metric) or $1/48$ (US standard) |
| **Clearance fit limits** | $C_{\min} = H_{\min} - S_{\max}, \quad C_{\max} = H_{\max} - S_{\min}$ | $H$ hole limits, $S$ shaft limits ($\text{mm}$) |
| **Scraping passes & bearing area** | $N_{\text{passes}} = \left\lceil\dfrac{e_{\text{flat}}}{t_{\text{pass}}}\right\rceil, \quad \%A = \dfrac{n_{\text{spots}}\,A_{\text{spot}}}{A_{\text{grid}}}\times 100$ | $t_{\text{pass}} \approx 0.005\text{–}0.015\text{ mm}$, $A_{\text{grid}} = 625\text{ mm}^2$ |

## Appendix B. Board Traps

1. **Aluminum marking tool:** Use a **soft lead pencil**, not a steel scriber, to mark aluminum workpieces so the oxide layer is not notched.
2. **Combination set components:** Contains a **blade, square head ($90^\circ/45^\circ$), center head, and protractor head**. A **dial gauge** is never part of a combination set.
3. **Granite vs. cast-iron surface plates:** Black granite is preferred because it is non-magnetic, rust-free, thermally stable, and chips inward rather than raising a burr when nicked.
4. **Surface plate grade order:** **Grade AA** is the tightest (laboratory), **Grade A** is inspection ($2\times$ AA), and **Grade B** is tool room ($4\times$ AA). Do not reverse the alphabet.
5. **ISO/Unified vs. Whitworth angle:** ISO Metric and Unified threads are **$60^\circ$**; British Whitworth (`BSW/BSF/BSPT`) is **$55^\circ$**.
6. **External vs. internal callout letters:** In Unified threads, **`A` = external** and **`B` = internal** (`2A/2B`). In ISO metric, **lowercase = external** (`6g`) and **uppercase = internal** (`6H`).
7. **Spiral-point vs. spiral-flute taps:** **Spiral-point (gun)** taps push chips **forward** (through-holes only); **spiral-flute** taps pull chips **upward** (blind holes).
8. **Why $75\ \%$ thread engagement beats $100\ \%$:** Going from $75\ \%$ to $100\ \%$ adds under $5\ \%$ strength while roughly tripling tapping torque and tap breakage.
9. **Forming tap pilot holes:** Thread-forming (roll) taps require a **larger** drill than cutting taps because displaced metal flows inward.
10. **Tapping cast iron and brass:** Tap **dry** (no cutting oil); oil mixes with cast-iron dust into a grinding paste.
11. **Solid hex die purpose:** A solid hex die nut is for **chasing/cleaning** damaged threads, not cutting new full-depth threads from solid bar stock.
12. **Hand reamer rotation:** **Never** rotate a hand reamer counterclockwise, even during withdrawal; left-hand spiral flutes are used on clockwise-cutting reamers to stop self-feeding.
13. **Two-plate vs. three-plate flatness:** Rubbing only two plates can yield matching concave/convex curves; **three plates** ($A$, $B$, $C$) are required to originate a true plane.
14. **Lapping plate hardness:** The lap must always be **softer** than the workpiece so loose abrasive embeds in the lap rather than in the finished part.

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Sections / Pages | Pack Sections |
|---|---|---|
| Krar, Gill & Smid, *Technology of Machine Tools* (8th ed.) | Sec. 3 (Measurement), Sec. 4 (Layout), Sec. 5 (Benchwork, Taps, Dies, Reamers, Scrapers, Lapping) | Sections 1–6, Worked Examples 1–4 |
| Hajra Choudhury, *Elements of Workshop Technology*, Vol. 1 | Ch. 16 (Fitting, Marking Out, Threading, Reaming, Scraping, Lapping) | Sections 1–6 |
| Chapman, *Workshop Technology*, Part 1 | Ch. 3 (Marking Out, Three-Plate Method, Taps, Dies), Ch. 4 (Fitting, Scraping, Keys, Dowels) | Sections 1, 3–6, Worked Examples 1, 5 |
| Oberg et al., *Machinery's Handbook* (31st ed.) | Surface Plates (GGG-P-463c / ASME B89.3.7), Screw Threads, Tap Drill Sizes, Forming Taps, Taper Pins, Lapping | Sections 1–6, Worked Examples 2–5 |
| Llovido, *Machine Design Reviewer (Lecture)* | Sec. V (Machine Shop Practice, pp. 98–99) | Sections 2, 3, 4 |

### Figure Specifications (`Images/`)

All six figures are saved as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `bl-01-surface-plate-and-vblock-layout.webp` | Section 1.2 | (a) Datum-based layout on a granite surface plate with angle plate, dyed workpiece, and Vernier height gauge; (b) $90^\circ$ V-block shaft centerline height geometry ($h_c = h_v + D/\sqrt{2}$) |
| `bl-02-thread-forms-and-geometry.webp` | Section 2.1 | (a) ISO Metric and Unified $60^\circ$ basic thread profile with $H/8$ and $H/4$ truncations, pitch diameter $d_2$, and $0.5413P$ basic overlap; (b) $55^\circ$ rounded Whitworth profile and $1:16$ NPT taper pipe thread ($1^\circ 47'$ half-angle) |
| `bl-03-tap-geometry-and-engagement-curve.webp` | Section 3.1 | (a) Chip flow directions for straight-flute, spiral-point (gun), and spiral-flute taps; (b) Plot of relative static stripping strength and relative tapping torque vs. percent thread engagement ($50\ \%$ to $100\ \%$) |
| `bl-04-threading-die-and-blank-prep.webp` | Section 4.1 | (a) Round split adjustable die face view with chip clearance holes and adjusting screw; (b) Cross-section of die stock starting squarely onto a $45^\circ$-chamfered, slightly undersized rod |
| `bl-05-hand-reaming-and-precision-fitting.webp` | Section 5.2 | (a) Hand reamer geometry showing square drive tang, left-hand spiral flutes, tapered starting lead, and unidirectional clockwise rule; (b) Knife-edge straightedge light-gap test and feeler-gauge keyway check |
| `bl-06-three-plate-method-and-scraping.webp` | Section 6.2 | (a) Why two plates mate while curved vs. Whitworth's three-plate cycle ($A\text{–}B$, $B\text{–}C$, $C\text{–}A$) converging to zero curvature; (b) Prussian-blue spotting progression from 4 spots/in² to 25 precision spots/in² |

[^aluminum-marking]: While painted or anodized layout blue can be used on thick aluminum plate if marked with a brass or plastic scribe, standard workshop and PRC ME board convention specifies a **soft lead pencil** for marking aluminum workpieces so the metal surface is never scored.

[^metric-tds-77]: Because $1/1.29904 = 0.7698$, the common metric shop shortcut $\text{TDS} = D - P$ corresponds to **$77.0\ \%$** thread engagement, matching ISO 2306 standard drill charts within $0.05\text{ to }0.10\text{ mm}$ across common coarse sizes (M3 to M24).

[^taper-pin-split]: Philippine mechanical engineering board questions draw from both US textbooks (Krar, *Machinery's Handbook*, using **$1:48$** or $1/4\text{ in./ft}$ American Standard taper pins) and ISO/metric workshop texts (Hajra Choudhury, Chapman, using **$1:50$** ISO 2339 metric taper pins). Always check whether the problem specifies inches ($1:48$) or millimeters ($1:50$).
