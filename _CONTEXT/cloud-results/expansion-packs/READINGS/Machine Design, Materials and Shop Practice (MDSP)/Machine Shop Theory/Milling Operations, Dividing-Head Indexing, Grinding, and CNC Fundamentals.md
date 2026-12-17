---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
subtopic:
  - "Milling & indexing"
  - "Speeds, feeds & machining time"
  - "Grinding & surface finishing"
  - "Jigs, fixtures & gear cutting"
concepts:
  - column-and-knee horizontal, universal, vertical, and bed-type milling machines
  - milling cutters, arbor proportions, form-relieved cutter resharpening, and tooth count
  - up (conventional) versus down (climb) milling kinematics, chip thickness, forces, and backlash
  - slab, face, end, straddle, gang, abreast, angular, form, and saw milling operations
  - milling spindle speed, table feed rate, approach distance, machining time, MRR, and motor power
  - 40:1 universal dividing head, direct, simple, angular, compound, and differential indexing, and helical milling
  - grinding mechanics, ANSI/ISO 5-element wheel marking code, wheel grade selection rule, glazing, loading, dressing, truing, and G-ratio
  - surface, cylindrical, internal, universal, and centerless grinders, tool and cutter grinding, and snagging
  - abrasive superfinishing (honing, lapping, superfinishing, polishing, buffing)
  - jigs versus fixtures, 3-2-1 locating principle, slip bushings, and conventional gear cutting (form milling, hobbing, shaping)
  - CNC architecture, open-loop stepper versus closed-loop servo control, BLU resolution, right-hand axes, and ISO/EIA G-code and M-code programming
sources:
  - "Krar, S. F., Gill, A. R. & Smid, P., Technology of Machine Tools, 8th ed., Sec. 11 (Milling), Sec. 13 (Grinding), Sec. 14 (Jigs & Fixtures), & Sec. 15 (CNC)"
  - "Groover, M. P., Fundamentals of Modern Manufacturing, 7th ed., Ch. 21 (Machining Operations and Machine Tools), Ch. 25 (Grinding and Other Abrasive Processes), & Ch. 39 (Automation and CNC)"
  - "Kalpakjian, S. & Schmid, S. R., Manufacturing Engineering and Technology, 8th ed., Ch. 24 (Milling, Broaching, Sawing, Filing, and Gear Manufacturing), Ch. 25 (Machining Centers and Workholding), & Ch. 26 (Abrasive Machining and Finishing)"
  - "Oberg, E. et al., Machinery's Handbook, 31st ed. (Milling Cutters, Speeds and Feeds, Dividing-Head Indexing, Grinding Wheels, CNC Programming)"
  - "Chapman, W. A. J., Workshop Technology, Part 2 & Part 3 (Milling Machines, Indexing, Grinding, Jigs and Fixtures)"
  - "Machine Design with Machine Shop Practice References, Lec24 (Machine Shop Practice, p. 62)"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - milling
  - dividing-head-indexing
  - grinding
  - abrasive-finishing
  - cnc-machining
  - reading-pack
needs:
  - "[[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]"
---

# Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals

> [!abstract] Overview
> - **Section 1** introduces horizontal, universal, vertical, and bed-type milling machines, workholding accessories, cutter anatomy, arbor proportions, and form-relieved cutter resharpening.
> - **Section 2** contrasts up (conventional) and down (climb) milling through chip-thickness progression, vertical force direction, chatter, and leadscrew backlash, then classifies standard shop milling operations.
> - **Section 3** derives milling spindle speed, table feed rate, slab and face approach distances, machining time, material removal rate, and motor power (Worked Examples 1 and 2).
> - **Section 4** develops the 40:1 universal dividing head across direct, simple, angular, compound, and differential indexing, plus helical milling gear trains (Worked Example 3).
> - **Section 5** covers grinding mechanics, the ANSI/ISO 5-element grinding wheel marking system, the inverse grade-selection rule, wheel wear modes (glazing and loading), dressing, truing, balancing, and the grinding ratio (Worked Example 4).
> - **Section 6** covers surface, cylindrical, internal, universal, and centerless grinding machines along with honing, lapping, polishing, and buffing (Worked Example 5).
> - **Section 7** bridges workholding (jigs, fixtures, and the 3-2-1 locating principle) and gear cutting (form milling, hobbing, and shaping) into CNC architecture, open-loop vs. closed-loop drives, BLU resolution, right-hand axes, and ISO/EIA G-code and M-code programming (Worked Example 6).
> - **Section 8** provides eight folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Machine-tool construction, indexing tables, grinding practice, and CNC fundamentals follow Krar, Gill, and Smid, *Technology of Machine Tools* (8th ed., Sec. 11, 13, 14, and 15), cited as *(Krar Sec. n)*; Mikell P. Groover, *Fundamentals of Modern Manufacturing* (7th ed., Ch. 21, 25, and 39), cited as *(Groover Ch. n)*; Serope Kalpakjian and Steven R. Schmid, *Manufacturing Engineering and Technology* (8th ed., Ch. 24 to 26), cited as *(Kalpakjian & Schmid Ch. n)*; W. A. J. Chapman, *Workshop Technology* (Parts 2 and 3), cited as *(Chapman Pt. n)*; Oberg et al., *Machinery's Handbook* (31st ed.), cited as *(Machinery's Handbook)*; and *Machine Design with Machine Shop Practice References*, Lec24 (p. 62), cited as *(MDSP Ref. p. 62)*.

**How to read this pack.** Sections 1, 2, 5, 6, and the first half of Section 7 explain physical mechanisms, wheel codes, and machine-tool terminology that appear frequently in conceptual exam questions. Sections 3, 4, 5.4, 6.2, and 7.4 contain the quantitative models (milling time and power, dividing-head indexing, grinding speed and $G$-ratio, centerless through-feed rate, and CNC step resolution and G-code toolpaths). Work every example in sequence before testing yourself on Section 8.

**Assumed background.** This pack builds directly on the orthogonal cutting wedge, rake and clearance angles, tool materials, specific cutting energy $u$, cutting speed $V$, spindle speed $N$, material removal rate $\text{MRR}$, and cutting fluids established in [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]], as well as surface roughness $R_a$ and ISO IT tolerance grades from [[Tolerances, fits & standards]]. For a compact cross-machine survey alongside lathe and shaper work, see [[Machine tools & operations]].

---

## 1. Milling machine architecture, workholding, and cutter geometry

### 1.1 Column-and-knee and bed-type milling machines

A **milling machine** shapes flat planes, slots, keyways, pockets, helical flutes, and gear teeth by feeding a clamped workpiece slowly into a fast-rotating **multi-point cutter** *(Krar Sec. 11; Groover Ch. 21)*. In contrast to single-point turning from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]], each tooth on a milling cutter enters the workpiece for only a fraction of a revolution and cools in air or flood coolant during the remaining arc. This interrupted cutting action lets milling remove metal rapidly while producing prismatic geometries that a lathe cannot generate.

The standard general-purpose shop mill is a **column-and-knee machine**. A heavy cast-iron **base** supports a vertical **column** housing the drive motor, speed gearbox, and spindle. A horizontal **knee** slides vertically ($Z$-axis) along machined dovetail ways on the front of the column, supported from below by an elevating screw. Mounted atop the knee is a cross-moving **saddle** ($Y$-axis), which in turn carries the T-slotted longitudinal **work table** ($X$-axis) where the vise or fixture bolts down *(Krar Sec. 11; Chapman Pt. 3)*.

![[mgc-01-milling-machines-cutters.webp|560]]
*Left: horizontal column-and-knee milling machine showing column, overarm, arbor support, knee, saddle, and table. Right: six standard milling operations and cutter setups. Drawn from Krar Sec. 11 and Groover Ch. 21.*

Milling machines are classified by spindle orientation and bed rigidity *(Krar Sec. 11; Kalpakjian & Schmid Ch. 24)*:

- **Plain horizontal milling machine:** The spindle axis lies horizontal (parallel to the table surface). A heavy **overarm** slides along machined dovetail ways on top of the column and carries one or more **arbor supports** that steady the outer end of the horizontal cutter **arbor**. Table motion is restricted to three orthogonal axes ($X, Y, Z$).
- **Universal horizontal milling machine:** Identical to a plain horizontal mill except that a swiveling housing between the saddle and table allows the table to swivel up to $\pm 45^\circ$ in the horizontal plane. Swiveling the table aligns the workpiece feed with the helix angle when cutting helical gears, twist-drill flutes, or spiral reamers with a dividing head.
- **Vertical milling machine:** The spindle axis stands **vertical (perpendicular to the work table)**, mounted in a movable quill or ram head (as in a Bridgeport-style turret mill). Vertical mills excel at face milling, end milling, slot and keyway cutting, pocket machining, and die sinking.
- **Planer-type (bed-type) milling machine:** Replaces the cantilevered knee with a massive, fixed horizontal bed supporting the table, while one or more heavy spindle heads travel vertically on rigid columns or a cross-rail. Planer-type mills are built specifically for **heavy-duty** production cuts on large castings and welded frames.

> [!tip] Quick fact
> - The **overarm** mounts on the top of the column along machined dovetail ways and supports the outer end of the **arbor** (preventing cutter deflection and chatter).
> - A **universal horizontal mill** differs from a plain horizontal mill by its **swiveling table** ($\pm 45^\circ$) for helical milling.
> - A **planer-type milling machine** is built for **heavy-duty** work where a cantilevered knee would deflect.
> - Typical motor power of a medium-large universal milling machine (1270 mm longitudinal, 355 mm cross, 508 mm vertical travel) is **11 to 15 kW** *(Machinery's Handbook)*.

### 1.2 Workholding accessories and attachments

Because milling forces are intermittent and change direction as each tooth sweeps through the arc of cut, rigid workholding and cutter mounting are critical *(Krar Sec. 11; Chapman Pt. 3)*:

- **Milling machine arbors:** Hardened alloy-steel shafts tapered at one end to seat in the spindle nose (Standard Milling Machine Taper, 3.5 in./ft, held by a drawbar) and keyed to **hold and drive** horizontal cutters. Spacing collars position the cutter axially along the arbor.
- **Milling machine vise:** Plain, swivel-base, or universal vise bolted to the table T-slots to clamp prismatic stock.
- **Collets and end-mill holders:** Spring collets (such as R8 or ER collets) and solid Weldon-shank holders grip straight-shank end mills concentrically on vertical mills.
- **Rotary (circular) milling attachment:** A circular T-slotted table bolted onto the main table of a plain or universal mill to cut circular slots, arcs, cams, and bolt circles.
- **Slotting attachment:** Bolts to a horizontal mill column and converts spindle rotation into **reciprocating vertical motion** for a single-point tool to cut internal keyways or slots.
- **Vertical milling attachment:** Clamps to a horizontal mill column so a horizontal machine can perform vertical end-milling operations.

### 1.3 Milling cutters, arbor proportions, and resharpening

Milling cutters are multi-tooth rotary tools made primarily of high-speed steel (**HSS**, hardened to roughly **62 HRC** for end mills) or steel bodies fitted with indexable **cemented carbide** or coated inserts *(Krar Sec. 11; Groover Ch. 21)*.

> [!info] Plain cutter diameter-to-arbor proportion and tooth count
> To keep a horizontal arbor rigid under bending and torsional cutting loads while maintaining sufficient tooth depth, the outside diameter $D$ of a plain milling cutter is proportioned to the arbor diameter $d_{\text{arbor}}$ as:
>
> $$D \approx 2.5\,d_{\text{arbor}} \text{ to } 3\,d_{\text{arbor}}$$
>
> For plain helical milling cutters in US customary shop practice, an empirical tooth-count estimate is:
>
> $$T = \frac{12.6\,D \cos A}{D + 4d}$$
>
> where $D$ is cutter diameter (in.), $A$ is cutter helix angle, and $d$ is depth of cut (in.) *(MDSP Ref. p. 62)*.

Cutters fall into two resharpening families that govern how a toolroom maintains them *(Chapman Pt. 3; Krar Sec. 11)*:

1. **Profile-sharpened (conventional) cutters** (plain slab cutters, side mills, end mills, slitting saws): Sharpened on a **tool and cutter grinder** by grinding the **clearance (flank) land** behind each cutting edge.
2. **Form-relieved cutters** (involute gear cutters, concave/convex radius cutters, corner-rounding cutters): Manufactured with an eccentric relief curve behind each tooth so the cross-sectional profile stays identical from front to back. Form-relieved cutters are **always resharpened on the front face of the teeth** (never on the periphery or flank) so the machined contour stays exact throughout the cutter's life.

> [!tip] Quick fact
> - Approximate hardness of an HSS end mill cutter: **62 HRC**.
> - **Form-relieved cutters** are resharpened strictly on the **front face of the teeth**; milling cutters are sharpened on a **tool and cutter grinder**.
> - **Helical (spiral) teeth** engage the workpiece gradually rather than slamming across the full width at once. That gradual entry reduces vibration and chatter compared with straight teeth.

---

## 2. Up milling, down milling, and milling operations

### 2.1 Up (conventional) milling versus down (climb) milling

In peripheral (slab) and end milling, the relative direction between cutter tooth motion at the cutting zone and workpiece table feed defines two distinct cutting regimes *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24; Krar Sec. 11)*.

![[mgc-02-up-vs-down-milling-mechanics.webp|560]]
*Up (conventional) milling versus down (climb) milling showing cutter rotation relative to table feed, comma-shaped chip-thickness progression, and vertical cutting-force direction. Drawn from Groover Ch. 21 and Kalpakjian & Schmid Ch. 24.*

In **up milling (conventional milling)**, the cutter rotates **against** the direction of workpiece feed at the point of contact. Each tooth enters the freshly machined surface at **zero uncut chip thickness** ($t_0 = 0$). Because no real cutting edge is infinitely sharp, the tooth initially rubs, elastically compresses, and burnishes the metal until the chip thickness grows enough to initiate shear. Chip thickness reaches its maximum just as the tooth exits the uncut top surface. The tangential cutting force pushes **upward** and tends to lift the workpiece out of the vise.

In **down milling (climb milling)**, the cutter rotates **with** the direction of workpiece feed at the point of contact. Each tooth strikes the top of the uncut stock at **maximum chip thickness** and shears smoothly downward to zero thickness at exit. Because there is no initial rubbing phase, climb milling generates less work-hardening, lower heat, longer tool life, and a cleaner surface finish. The vertical force pushes **downward** and seats the workpiece firmly against the table or vise parallels.

However, climb milling carries one strict mechanical requirement: the horizontal cutting force pulls the workpiece **in the same direction as the table feed**. On an older manual milling machine with clearance (**backlash**) between the Acme leadscrew and nut, the cutter can grab the table and jerk it forward into the teeth, which snaps the cutter or ruins the part. Climb milling therefore requires either a **backlash eliminator** on a manual mill or preloaded zero-backlash **ballscrews** on a CNC machining center *(Krar Sec. 11; Groover Ch. 21)*.

| Feature | Up (Conventional) Milling | Down (Climb) Milling |
|---|---|---|
| **Cutter vs. table motion at cut** | Cutter moves **opposite** to table feed | Cutter moves **in the same direction** as table feed |
| **Chip thickness progression** | Starts at **zero** at entry, peaks at **maximum** at exit | Starts at **maximum** at entry, tapers to **zero** at exit |
| **Vertical cutting force** | **Upward** (tends to lift workpiece from vise) | **Downward** (seats workpiece firmly onto table) |
| **Surface finish and wear** | Initial rubbing burnishes and work-hardens surface; faster flank wear | Clean immediate shear; smoother finish and longer tool life |
| **Chatter tendency** | **Highest** when using a **straight-tooth cutter** in up milling | Lower chatter on rigid, backlash-free setups |
| **Hard casting scale** | Preferred (tooth cuts from underneath clean metal outward) | Avoid on rough sand castings (tooth impacts hard abrasive scale at entry) |
| **Machine requirement** | Safe on manual mills with leadscrew backlash | Requires a **backlash eliminator** or CNC ballscrew |

*(Groover Ch. 21; Kalpakjian & Schmid Ch. 24; Chapman Pt. 3)*

> [!tip] Quick fact
> - **Chatter marks** are most likely during **up-cut milling with a straight-tooth cutter**.
> - **Face milling** (when the cutter spans the workpiece width) combines **both up milling and down milling simultaneously** across opposite halves of the cut arc; a **shell end mill** cutting a full slot also cuts up on one side and down on the other.

### 2.2 Classification of milling operations

| Operation | Cutter and Setup | Surface Produced |
|---|---|---|
| **Plain (slab) milling** | Cylindrical cutter on horizontal arbor; axis parallel to machined surface | Flat horizontal surfaces |
| **Face milling** | Multi-insert cutter on vertical or horizontal spindle; axis perpendicular to machined surface | Large flat surfaces with high MRR and good finish |
| **End milling** | Shank-mounted cutter with both peripheral and end cutting teeth | Slots, keyways, pockets, shoulders, and contoured profiles |
| **Straddle milling** | **Two side milling cutters** spaced by collars on one horizontal arbor | Two parallel opposite vertical faces simultaneously (e.g., hex flats, tangs) |
| **Gang milling** | **Group of two or more different cutters** mounted on the same arbor | Complex multi-stepped or contoured profile in one pass |
| **Form milling** | **Form-relieved cutter** ground to a specific curve or tooth space | Irregular curved contours, semicircular grooves, or gear teeth |
| **Saw (slitting) milling** | Thin circular metal-slitting saw on horizontal arbor | Narrow slots, grooves, or parting off stock |
| **Angular milling** | Single- or double-angle cutter | Flat surfaces inclined at an angle other than $90^\circ$ to spindle axis (dovetails, V-grooves) |
| **Abreast milling** | Multiple identical parts clamped in a row parallel to the cutter axis | Simultaneous machining of several workpieces in one pass |
| **Helical (spiral) milling** | Universal mill with swiveled table geared to a dividing head | Helical gear teeth, twist-drill flutes, and spiral milling cutters |

*(Krar Sec. 11; Chapman Pt. 3; Groover Ch. 21)*

---

## 3. Milling speeds, feeds, approach distance, machining time, and power

### 3.1 Cutting speed, spindle rpm, and table feed rate

In milling, the cutting speed $V$ is the peripheral linear speed of the rotating cutter teeth, using the same speed-rpm relationship established in [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]. The two main factors determining the required spindle rpm $N$ are the **workpiece material** (which sets allowable $V$ for a given cutter material) and the **cutter diameter $D$** *(Krar Sec. 11; MDSP Ref. p. 62)*:

$$N = \frac{1000\,V}{\pi D} \quad (\text{SI: } V\text{ in m/min, } D\text{ in mm}) \qquad\qquad N = \frac{12\,V}{\pi D} \approx \frac{4V}{D} \quad (\text{US: } V\text{ in fpm, } D\text{ in in.})$$

Because a milling cutter carries $n_t$ teeth around its periphery and each tooth takes a chip load (feed per tooth) $f_t$, the table advances by $f_{\text{rev}} = f_t n_t$ per spindle revolution. Multiplying by the spindle speed $N$ gives the **table feed rate** $f_m$ *(Groover Ch. 21; MDSP Ref. p. 62)*:

$$f_m = f_t\,n_t\,N$$

where $f_t$ is in $\text{mm/tooth}$ (or $\text{in./tooth}$), $n_t$ is the number of cutter teeth, $N$ is in $\text{rpm}$, and $f_m$ is in $\text{mm/min}$ (or $\text{in./min}$).

| Workpiece Material | HSS Cutter Speed $V$ ($\text{m/min}$ / $\text{fpm}$) | Carbide Cutter Speed $V$ ($\text{m/min}$ / $\text{fpm}$) | Typical Feed per Tooth $f_t$ ($\text{mm/tooth}$) |
|---|---|---|---|
| **Aluminum alloys** | 180 to 240 / 600 to 800 | 300 to 600 / 1000 to 2000 | 0.15 to 0.40 |
| **Free-cutting brass / bronze** | 60 to 90 / 200 to 300 | 150 to 250 / 500 to 800 | 0.12 to 0.30 |
| **Mild steel (low carbon)** | 25 to 35 / 80 to 115 | 100 to 160 / 330 to 525 | 0.10 to 0.25 |
| **Gray cast iron** | 20 to 30 / 65 to 100 | 80 to 120 / 260 to 400 | 0.10 to 0.25 |
| **Hardened alloy steel (300 BHN)** | 12 to 18 / 40 to 60 | 50 to 90 / 165 to 300 | 0.05 to 0.15 |

*(Krar Sec. 11; Machinery's Handbook; Groover Ch. 21)*

### 3.2 Approach distance, overtravel, and machining time

A milling cutter cannot jump instantaneously to full depth at the leading edge of the block. The table must travel an extra **approach distance** $A$ from initial tooth contact until the cutter center reaches full depth, plus any **overtravel** $O$ required to clear the trailing edge *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*.

![[mgc-03-milling-approach-geometry.webp|560]]
*Geometric derivation of approach distance $A$ for plain (slab) milling (left) and centered face milling (right). Drawn from Groover Ch. 21.*

From the right triangle formed by cutter radius $D/2$, vertical leg $(D/2 - d)$, and horizontal approach $A$ in **plain (slab) milling**:

$$\left(\frac{D}{2}\right)^2 = \left(\frac{D}{2} - d\right)^2 + A^2 \implies A = \sqrt{d(D - d)}$$

In **face milling** with a cutter of diameter $D$ centered over a workpiece of width $W \le D$:
- **Minimum full-width entry** (when $W < D$): $A_{\min} = \frac{1}{2}\left(D - \sqrt{D^2 - W^2}\right)$.
- **Full cutter-radius entry** (or when $W = D$): $A = D/2$.
- **Complete pass-through** (cutter clears trailing edge completely): add overtravel $O = D/2$ for a total travel of $L + D$.

The machining time for one pass across workpiece length $L$ is:

$$t_m = \frac{L + A + O}{f_m}$$

> [!warning] Board-exam convention on keyway milling time
> In rigorous textbook problems (Groover, Kalpakjian), approach distance $A$ is always included when cutter diameter $D$ and depth $d$ are given. However, many Philippine ME board keyway problems omit cutter diameter $D$ and depth $d$ (giving only keyway length $L$, tooth count $n_t$, rpm $N$, and $f_t$). In those problems, set $A = O = 0$ and compute $t_m = L / (f_t n_t N)$ directly.

### 3.3 Material removal rate and milling power

Regardless of whether the cut is slab, face, or end milling, the volume of metal swept out per unit time equals the rectangular cross-sectional area of the cut ($W \times d$) times the table feed rate $f_m$ *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*:

$$\text{MRR} = W\,d\,f_m$$

Using the specific cutting energy $u$ (in $\text{J/mm}^3 = \text{W}\cdot\text{s/mm}^3$) and machine-tool mechanical efficiency $\eta_m$ (typically $0.75$ to $0.85$) from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]:

$$P_c = u \cdot \text{MRR}_{\text{s}} = u \left(\frac{W\,d\,f_m}{60}\right) \qquad\text{and}\qquad P_m = \frac{P_c}{\eta_m}$$

In US customary units, with $\text{MRR}$ in $\text{in.}^3/\text{min}$ and unit power $K_p$ in $\text{hp}/(\text{in.}^3/\text{min})$ (where $1\text{ hp}/(\text{in.}^3/\text{min}) \approx 2.73\text{ J/mm}^3$):

$$\text{hp}_c = K_p \cdot \text{MRR} \qquad\text{and}\qquad \text{hp}_m = \frac{\text{hp}_c}{\eta_m}$$

> [!example] Worked Example 1. Slab Milling Time, Approach Distance, MRR, and Motor Power
> **Problem.** A mild steel block $L = 400\text{ mm}$ long and $W = 80\text{ mm}$ wide is slab-milled in a single pass at depth of cut $d = 4\text{ mm}$ using a $D = 100\text{ mm}$ diameter plain helical cutter with $n_t = 12$ teeth. Cutting speed is $V = 32\text{ m/min}$, feed per tooth is $f_t = 0.12\text{ mm/tooth}$, overtravel is $O = 10\text{ mm}$, specific cutting energy is $u = 2.8\text{ J/mm}^3$, and machine efficiency is $\eta_m = 80\%$. Determine (a) spindle speed $N$, (b) table feed rate $f_m$, (c) approach distance $A$ and machining time $t_m$, and (d) $\text{MRR}$, net cutting power $P_c$, and motor power $P_m$. *(Board-style example based on Groover Ch. 21 and Krar Sec. 11)*
>
> **Basis.** Plain slab milling geometry $A = \sqrt{d(D-d)}$; consistent SI units ($\text{mm}$ and $\text{s}$ for power).
>
> **Step 1. Spindle speed $N$ and table feed rate $f_m$**
> $$N = \frac{1000\,V}{\pi D} = \frac{1000(32\text{ m/min})}{\pi(100\text{ mm})} = 101.86\text{ rpm}$$
> $$f_m = f_t\,n_t\,N = (0.12\text{ mm/tooth})(12\text{ teeth})(101.86\text{ rpm}) = 146.68\text{ mm/min}$$
>
> **Step 2. Approach distance $A$ and machining time $t_m$**
> $$A = \sqrt{d(D - d)} = \sqrt{(4\text{ mm})(100\text{ mm} - 4\text{ mm})} = \sqrt{384}\text{ mm} = 19.60\text{ mm}$$
> $$t_m = \frac{L + A + O}{f_m} = \frac{400\text{ mm} + 19.60\text{ mm} + 10\text{ mm}}{146.68\text{ mm/min}} = 2.93\text{ min}$$
> *(Note: neglecting overtravel $O$ gives $t_m = 419.60 / 146.68 = 2.86\text{ min}$.)*
>
> **Step 3. Material removal rate and power**
> $$\text{MRR} = W\,d\,f_m = (80\text{ mm})(4\text{ mm})(146.68\text{ mm/min}) = 46{,}937\text{ mm}^3/\text{min} = 782.28\text{ mm}^3/\text{s}$$
> $$P_c = u \cdot \text{MRR}_{\text{s}} = \left(2.8\ \frac{\text{W}\cdot\text{s}}{\text{mm}^3}\right)\left(782.28\ \frac{\text{mm}^3}{\text{s}}\right) = 2190.4\text{ W} = 2.19\text{ kW}$$
> $$P_m = \frac{P_c}{\eta_m} = \frac{2.1904\text{ kW}}{0.80} = 2.74\text{ kW}$$
>
> > [!success] Answer
> > (a) $N = \mathbf{101.9\text{ rpm}}$; (b) $f_m = \mathbf{146.7\text{ mm/min}}$; (c) $A = \mathbf{19.6\text{ mm}}$, $t_m = \mathbf{2.93\text{ min}}$; (d) $\text{MRR} = \mathbf{46{,}937\text{ mm}^3/\text{min}}$, $P_c = \mathbf{2.19\text{ kW}}$, $P_m = \mathbf{2.74\text{ kW}}$.

> [!example] Worked Example 2. Face Milling Motor Power and Shaft Keyway Milling Time
> **Problem.** (a) An 8-tooth face milling cutter of diameter $D = 150\text{ mm}$ runs at $N = 200\text{ rpm}$ with feed $f_t = 0.325\text{ mm/tooth}$ across a 300 BHN steel block ($W = 100\text{ mm}$, $L = 300\text{ mm}$, $d = 3\text{ mm}$). Specific cutting energy is $u = 3.6\text{ J/mm}^3$ and drive efficiency is $80\%$. Find the table feed rate, minimum centered approach $A_{\min}$, full pass-through time (with $A = O = D/2$), and required motor power in kW and hp. (b) Calculate the time in seconds to mill a $0.75\text{ in.} \times 2.0\text{ in.}$ long keyway in a $3\text{ in.}$ shaft using a 24-tooth cutter at $100\text{ rpm}$ and $f_t = 0.005\text{ in./tooth}$ (neglecting approach). *(Board-style example based on Groover Ch. 21 and MDSP Ref. p. 62)*
>
> **Basis.** Part (a): $1\text{ hp} = 0.7457\text{ kW}$. Part (b): board shortcut with $A = O = 0$.
>
> **Step 1. Face milling feed rate and approach**
> $$f_m = f_t\,n_t\,N = (0.325\text{ mm/tooth})(8\text{ teeth})(200\text{ rpm}) = 520.0\text{ mm/min}$$
> $$A_{\min} = \frac{1}{2}\left(D - \sqrt{D^2 - W^2}\right) = \frac{1}{2}\left(150 - \sqrt{150^2 - 100^2}\right) = \frac{150 - 111.80}{2} = 19.10\text{ mm}$$
> $$t_{m,\text{full}} = \frac{L + D}{f_m} = \frac{300\text{ mm} + 150\text{ mm}}{520.0\text{ mm/min}} = 0.865\text{ min}$$
>
> **Step 2. Face milling MRR and motor power**
> $$\text{MRR} = W\,d\,f_m = (100\text{ mm})(3\text{ mm})(520.0\text{ mm/min}) = 156{,}000\text{ mm}^3/\text{min} = 2600\text{ mm}^3/\text{s}$$
> $$P_c = u \cdot \text{MRR}_{\text{s}} = \left(3.6\ \frac{\text{W}\cdot\text{s}}{\text{mm}^3}\right)\left(2600\ \frac{\text{mm}^3}{\text{s}}\right) = 9360\text{ W} = 9.36\text{ kW}$$
> $$P_m = \frac{9.36\text{ kW}}{0.80} = 11.70\text{ kW} = \frac{11.70\text{ kW}}{0.7457\text{ kW/hp}} = 15.69\text{ hp}$$
>
> **Step 3. Keyway milling time**
> $$f_{m,\text{kw}} = (0.005\text{ in./tooth})(24\text{ teeth})(100\text{ rpm}) = 12.0\text{ in./min}$$
> $$t_{m,\text{kw}} = \frac{L}{f_{m,\text{kw}}} = \frac{2.0\text{ in.}}{12.0\text{ in./min}} = 0.1667\text{ min} = 10.0\text{ s}$$
>
> > [!success] Answer
> > (a) $f_m = \mathbf{520\text{ mm/min}}$, $A_{\min} = \mathbf{19.1\text{ mm}}$, $t_{m,\text{full}} = \mathbf{0.865\text{ min}}$, $P_m = \mathbf{11.70\text{ kW}}$ ($\mathbf{15.69\text{ hp}}$); (b) keyway milling time $= \mathbf{10.0\text{ s}}$ ($\mathbf{0.167\text{ min}}$).

---

## 4. Dividing-head construction and indexing methods

### 4.1 The 40:1 universal dividing head

When a machinist needs to cut 36 equally spaced gear teeth, 6 hexagonal bolt flats, or 53 prime-numbered splines around a cylindrical blank, eyeballing a protractor produces cumulative angular error. A **universal dividing head (indexing head)** bolts onto the milling table (paired with a matching **footstock** center to support the far end of the work) and turns the workpiece through exact angular increments *(Krar Sec. 11; Chapman Pt. 3)*.

Inside every standard dividing head, a single-start **worm** on the crank shaft meshes with a **40-tooth worm wheel** keyed to the workpiece spindle. This **40:1 worm-gear reduction** means that 40 full turns of the index crank rotate the workpiece by 1 full revolution ($360^\circ$). Consequently, **1 full crank turn rotates the workpiece by $360^\circ / 40 = 9^\circ$**. Fractional crank turns are metered accurately by dropping a spring-loaded **index pin** into concentric circles of holes drilled into interchangeable **index plates**, while two adjustable **sector arms** bracket the required number of hole spaces so the operator never has to recount holes *(Krar Sec. 11)*.

![[mgc-04-dividing-head-indexing.webp|560]]
*Left: 40:1 worm-and-worm-wheel drive train of a standard dividing head. Right: differential indexing feedback loop using change gears between the workpiece spindle and an unlocked index plate. Drawn from Chapman Pt. 3 and Krar Sec. 11.*

> [!info] Standard Brown & Sharpe index plates
> Three interchangeable plates cover standard simple indexing on a 40:1 dividing head *(Krar Sec. 11; Machinery's Handbook)*:
> - **Plate 1:** 15, 16, 17, 18, 19, 20 holes
> - **Plate 2:** 21, 23, 27, 29, 31, 33 holes
> - **Plate 3:** 37, 39, 41, 43, 47, 49 holes
>
> *(Cincinnati dividing heads use one reversible plate with 11 circles per side: 24, 25, 28, 30, 34, 37, 38, 39, 41, 42, 43 on side 1; 46, 47, 49, 51, 53, 54, 57, 58, 59, 62, 66 on side 2.)*

### 4.2 Direct, simple, angular, compound, and differential indexing

Five indexing methods handle progressively harder division counts *(Chapman Pt. 3; Machinery's Handbook)*:

1. **Direct (rapid) indexing:** The worm is disengaged from the worm wheel, and the workpiece spindle is rotated by hand using a 24-, 30-, or 36-hole direct index plate mounted straight on the spindle nose. Useful only for divisions $N_{\text{div}}$ that evenly divide the nose-plate hole count ($H = N_{\text{plate}} / N_{\text{div}}$, such as 2, 3, 4, 6, 8, 12, or 24 on a 24-hole plate).
2. **Simple (plain) indexing:** The index plate is locked stationary by a back pin, and the crank turns per division are:
   $$T = \frac{40}{N_{\text{div}}}$$
   Split $T$ into whole turns plus a reduced fraction, then multiply numerator and denominator by an integer so the denominator matches an available Brown & Sharpe hole circle.
3. **Angular indexing:** To rotate the workpiece by a specified angle $\theta$ (rather than $N_{\text{div}}$ equal spaces), use the fact that 1 crank turn $= 9^\circ = 540'$:
   $$T = \frac{\theta\ (\text{degrees})}{9^\circ} = \frac{\theta\ (\text{minutes})}{540'}$$
4. **Compound indexing:** Uses **two separate crank movements** on two different hole circles of the same index plate (one movement rotating the crank relative to the plate, the second rotating both plate and crank via the back lock pin):
   $$T = \frac{40}{N_{\text{div}}} = \frac{n_1}{H_1} \pm \frac{n_2}{H_2}$$
   Compound indexing is largely superseded by differential indexing because it is prone to operator counting mistakes.
5. **Differential indexing:** Required for prime or large division counts (such as 51, 53, 57, 67, or 97) that cannot be factored into any standard Brown & Sharpe hole circle. Pick a nearby number $N'$ that *can* be simple-indexed ($T' = 40 / N'$), release the index plate back lock pin, and connect the workpiece spindle back to the index plate through a **change-gear train**. As the spindle turns $1/N_{\text{div}}$ revolution, the gear train rotates the index plate by the exact correction needed:
   $$R = \frac{\text{Driver teeth (on spindle)}}{\text{Driven teeth (on worm shaft)}} = \frac{40(N' - N_{\text{div}})}{N'}$$
   - If $N' > N_{\text{div}}$ ($R > 0$), the index plate must rotate in the **same direction** as the crank (use **1 idler gear** in a simple gear train).
   - If $N' < N_{\text{div}}$ ($R < 0$), the index plate must rotate in the **opposite direction** to the crank (use **2 idler gears** in a simple gear train).
   - Standard Brown & Sharpe change-gear set: **24 (two), 28, 32, 40, 44, 48, 56, 64, 72, 86, 100 teeth** *(Machinery's Handbook; Chapman Pt. 3)*.

### 4.3 Helical (spiral) milling setup

To mill a helical flute or gear of lead $L_w$ on a universal horizontal mill, the table leadscrew (pitch $p_{\text{ls}}$, typically $1/4\text{ in.}$) is geared to the dividing-head worm shaft. The **lead of the milling machine** $L_m$ is the table travel for 1 full revolution of the workpiece when 1:1 gears are installed:

$$L_m = 40\,p_{\text{ls}} \qquad (\text{typically } 40 \times 0.25\text{ in.} = 10\text{ in.})$$

The required gear ratio from table leadscrew (driver) to dividing-head worm shaft (driven) and the table swivel angle $\psi$ are *(Krar Sec. 11; Chapman Pt. 3)*:

$$\frac{\text{Driven}}{\text{Driver}} = \frac{L_w}{L_m} \qquad\text{and}\qquad \tan\psi = \frac{\pi D}{L_w}$$

> [!tip] Quick fact
> - **Standard dividing-head ratio:** **40:1** (1 full crank turn $= 9^\circ = 540'$).
> - **Frequent board question:** On a standard 40:1 dividing head, **3 holes on a 27-hole circle** index $(3/27) \times 9^\circ = \mathbf{1^\circ}$.
> - **Compound indexing** is defined by **two different movements of the crank** on two hole circles.
> - **Always count hole spaces, not holes**: set the sector arms to span the required number of *spaces* (so $k$ spaces enclose $k+1$ holes including the starting hole).

> [!example] Worked Example 3. Simple, Angular, and Differential Indexing
> **Problem.** On a standard 40:1 Brown & Sharpe dividing head, determine the indexing setup for: (a) $N_{\text{div}} = 36$ equal gear teeth, (b) an angular spacing of $\theta = 38^\circ 40'$, and (c) $N_{\text{div}} = 53$ prime divisions using differential indexing with standard Brown & Sharpe change gears. *(Board-style example based on Chapman Pt. 3 and Krar Sec. 11)*
>
> **Basis.** 40:1 worm ratio; Brown & Sharpe Plates 1–3; standard change gears {24, 24, 28, 32, 40, 44, 48, 56, 64, 72, 86, 100}.
>
> **Step 1. Part (a): Simple indexing for $N_{\text{div}} = 36$**
> $$T = \frac{40}{36} = 1\frac{4}{36} = 1\frac{1}{9}$$
> Match an available hole circle by multiplying numerator and denominator by 2 (Plate 1, 18-hole circle) or by 3 (Plate 2, 27-hole circle):
> $$T = 1\frac{2}{18} \quad\text{or}\quad 1\frac{3}{27}$$
>
> **Step 2. Part (b): Angular indexing for $\theta = 38^\circ 40'$**
> Convert the angle entirely to minutes:
> $$\theta = 38(60') + 40' = 2320'$$
> $$T = \frac{\theta}{540'} = \frac{2320}{540} = \frac{116}{27} = 4\frac{8}{27}$$
> The denominator 27 sits directly on **Plate 2**.
>
> **Step 3. Part (c): Differential indexing for $N_{\text{div}} = 53$**
> Since 53 is prime and not on any Brown & Sharpe plate, choose a nearby indexable number $N' = 55$:
> $$T' = \frac{40}{55} = \frac{8}{11} = \frac{24}{33} \quad (\text{24 holes on 33-hole circle, Plate 2})$$
> Compute the required spindle-to-worm change-gear ratio:
> $$R = \frac{40(N' - N_{\text{div}})}{N'} = \frac{40(55 - 53)}{55} = \frac{80}{55} = \frac{16}{11} = \frac{64}{44}$$
> Both **64T** (driver on workpiece spindle) and **44T** (driven on worm shaft) are in the standard gear set. Because $N' > N_{\text{div}}$ ($R > 0$), use **1 idler gear** so the plate rotates in the **same direction** as the crank.
> *Verification:* Each division moves the crank $8/11$ rev relative to the plate plus $(16/11)(1/53)$ rev carried by the plate: $\frac{8}{11} + \frac{16}{11(53)} = \frac{424 + 16}{583} = \frac{440}{583} = \frac{40}{53}$ rev (exact).
>
> > [!success] Answer
> > (a) **1 full turn + 2 holes on 18-hole circle** (Plate 1) or **3 holes on 27-hole circle** (Plate 2); (b) **4 full turns + 8 holes on 27-hole circle** (Plate 2); (c) **$N' = 55$, 24 holes on 33-hole circle (Plate 2), 64T driver on spindle, 44T driven on worm shaft, 1 idler gear** (plate rotates with crank).

---

## 5. Grinding mechanics, wheel specification, and wheel maintenance

### 5.1 Grinding as high-speed negative-rake micro-cutting

**Grinding** is an abrasive metal-finishing process that removes tiny chips using a bonded wheel containing thousands of hard, randomly oriented abrasive grains *(Groover Ch. 25; Krar Sec. 13)*. Because each grain has a random crystal shape, its effective rake angle is **strongly negative** (typically $-30^\circ$ to $-60^\circ$). Combined with ultra-thin uncut chips (a few micrometers) and high wheel surface speeds ($V_s = 25$ to $35\text{ m/s}$, or $5000$ to $6500\text{ fpm}$), grinding exhibits a **specific cutting energy roughly 10 times higher** than turning or milling *(Kalpakjian & Schmid Ch. 26)*.

That extra energy converts almost entirely into heat along the **arc of contact** (the portion of the wheel circumference touching the workpiece). Without proper wheel selection and flood grinding fluid, surface temperatures exceed the tempering or austenitizing threshold of hardened steel, causing **grinding burn** (discoloration, soft tempered zones, tensile residual stress, and micro-cracking). This is also why a machinist sharpening an HSS tool bit on a dry bench grinder dips the tip frequently into water: to prevent **annealing (losing the temper of) the cutting edge** *(Krar Sec. 13)*.

In return for high specific energy, grinding machines hardened steels ($> 55\text{ HRC}$) that single-point tools cannot cut, holds dimensional accuracy on the order of **$0.0025\text{ mm}$** (IT4 to IT6), and achieves surface roughness $R_a = 0.2$ to $0.8\ \mu\text{m}$ *(Groover Ch. 25)*.

### 5.2 Size specification and the ANSI/ISO 5-element wheel marking code

The physical size of a straight grinding wheel is specified by three dimensions in order: **outside diameter $\times$ width (face thickness) $\times$ arbor bore diameter** ($D_s \times T_s \times H$) *(Krar Sec. 13)*.

Every conventional bonded abrasive wheel carries a standardized **five-element ANSI/ISO marking code** (flanked by optional manufacturer prefix and suffix codes), such as **`51 A 46 L 5 V 23`** *(Machinery's Handbook; Groover Ch. 25)*:

![[mgc-05-grinding-wheel-marking-code.webp|560]]
*Top: five-element ANSI/ISO grinding wheel marking code breakdown. Bottom: healthy sharp abrasive grains compared with glazed grains and loaded pores. Drawn from Machinery's Handbook and Groover Ch. 25.*

| Position | Example | Parameter | Standard Meanings and Selection Rules |
|---|---|---|---|
| **Prefix** | `51` | Manufacturer prefix | Optional factory code for abrasive subtype |
| **1** | `A` | **Abrasive type** | **`A` = Aluminum oxide ($\text{Al}_2\text{O}_3$, trade name Aloxite):** tough, for **high-tensile steels** (carbon, alloy, HSS). **`C` = Silicon carbide (SiC):** harder and more friable, for **low-tensile materials** (gray cast iron, brass, aluminum, copper, carbides). **`D` = Diamond** (carbides, ceramics, glass; never steel). **`B` = Cubic boron nitride (CBN)** (hardened steels $> 50\text{ HRC}$) |
| **2** | `46` | **Grain (grit) size** | Mesh screen number per inch: **Coarse** (10 to 24, rapid stock removal/snagging); **Medium** (30 to 60, general surface and cylindrical grinding); **Fine** (70 to 180, smooth finishing and tool sharpening); **Very fine** (220 to 600, honing/superfinishing) |
| **3** | `L` | **Grade (bond hardness)** | Letters **`A` (softest) to `Z` (hardest)**: measures how strongly the bond holds grains before they pull out (not the hardness of the abrasive mineral itself). Soft: A–H; Medium: I–P; Hard: Q–Z |
| **4** | `5` | **Structure (grain spacing)** | Numbers **`1` (densest) to `16` (most open)**: measures pore space between grains for chip clearance and coolant flow. Open structures prevent loading on soft, ductile metals |
| **5** | `V` | **Bond type** | **`V` = Vitrified** (clay + water fired in kiln; **most common**, rigid, porous, unaffected by water/oil coolants); **`B` = Resinoid** (organic resin; high-speed snagging and cut-off); **`R` = Rubber** (flexible wet cut-off, centerless regulating wheels); **`E` = Shellac** (cool, fine mirror finishes on mill rolls); **`S` = Silicate** (releases grains easily for **cool wet grinding** of edge tools); **`M` = Metal** (diamond/CBN wheels) |
| **Suffix** | `23` | Manufacturer record | Optional factory batch or modification symbol |

*(Machinery's Handbook; Groover Ch. 25; Krar Sec. 13)*

> [!important] The golden rule of grinding wheel grade
> Select a **hard-grade wheel for soft materials** and a **soft-grade wheel for hard materials** *(Groover Ch. 25; Krar Sec. 13)*. On a hard steel workpiece, abrasive grains dull quickly; a softer bond lets dulled grains fracture away under rising cutting force and expose fresh sharp corners (**self-sharpening**). On a soft material, grains stay sharp much longer, so a harder bond retains them and prevents wasteful wheel wear.

### 5.3 Wheel wear, glazing, loading, dressing, truing, and balancing

Four shop terms describe how a grinding wheel degrades and how an operator restores it *(Krar Sec. 13; Chapman Pt. 3)*:

- **Glazing:** The shiny, smooth dulling of abrasive grain tips that causes rubbing, heat burn, and a drop in cutting rate. Caused by a **wheel grade that is too hard**, **grit that is too fine**, or **wheel speed that is too fast**.
- **Loading:** The clogging of pore spaces between grains with adhering chips of soft, ductile metal (aluminum, brass, copper, mild steel), which stops further cutting.
- **Dressing:** Cleaning the wheel face with a **wheel dresser** (star-wheel or single-point diamond dresser) to strip away glazed grains and loaded metal and restore sharp cutting edges.
- **Truing:** Reshaping the wheel periphery with a fixed diamond tool so the outside diameter runs **concentric** with the spindle and holds the exact required profile. (In practice, a diamond dresser performs both dressing and truing simultaneously.)
- **Balancing:** Equalizing the mass distribution around the wheel circumference using adjustable flange weights so the wheel spins smoothly without centrifugal vibration or chatter marks.
- **Grinding fluids:** Flood coolant in grinding serves three jobs simultaneously: **reduces friction** between grains and work, **flushes away microscopic chips** and grit, and **prevents wheel loading** and thermal burn *(Krar Sec. 13)*.

> [!tip] Quick fact
> - In `51A 46L 5V 23`, **`A`** is aluminum oxide, **`46`** is medium grit, **`L`** is medium grade (bond hardness), **`5`** is **structure**, and **`V`** is **vitrified bond** (clay and water).
> - **Silicon carbide (`C`)** is selected for **low-tensile materials** (cast iron, brass, aluminum); **diamond wheels** grind **carbide and ceramic tools** at **5000 to 6000 fpm**.
> - **Silicate bond (`S`)** is suited for cool **wet grinding** of edge tools; **vitrified bond (`V`)** is the most commonly used bond overall.

### 5.4 Wheel peripheral speed, MRR, and grinding ratio ($G$-ratio)

Wheel surface speed $V_s$ ($\text{m/s}$) relates to wheel outside diameter $D_s$ ($\text{mm}$) and spindle speed $N_s$ ($\text{rpm}$) by:

$$V_s = \frac{\pi D_s N_s}{60{,}000} \implies N_s = \frac{60{,}000\,V_s}{\pi D_s}$$

For surface grinding with cross-feed width $b$ ($\text{mm}$), downfeed depth $d$ ($\text{mm}$), and workpiece table speed $v_w$ ($\text{m/min}$):

$$\text{MRR}_g = b\,d\,(1000\,v_w) \quad (\text{mm}^3/\text{min})$$

Wheel wear efficiency is measured by the dimensionless **grinding ratio** $G$ *(Groover Ch. 25; Kalpakjian & Schmid Ch. 26)*:

$$G = \frac{V_{\text{work}}}{V_{\text{wheel}}}$$

where $V_{\text{work}}$ is the volume of workpiece material removed and $V_{\text{wheel}}$ is the volume of grinding wheel worn away. Typical values range from $G \approx 20$ to $80$ for conventional aluminum-oxide grinding of steels, down to $2$ to $5$ for tough titanium or nickel superalloys, and over $1000$ for CBN wheels.

> [!example] Worked Example 4. Grinding Wheel Decoding, Speed, MRR, and Grinding Ratio
> **Problem.** A surface grinder mounts a $350 \times 50 \times 127\text{ mm}$ grinding wheel marked **`51A 46L 5V 23`** running at a peripheral speed of $V_s = 30\text{ m/s}$. The machine grinds a steel plate using width of cut $b = 25\text{ mm}$, downfeed $d = 0.025\text{ mm}$, and table speed $v_w = 12\text{ m/min}$. After removing $V_{\text{work}} = 60{,}000\text{ mm}^3$ of steel, the wheel outside diameter decreases from $350.00\text{ mm}$ to $349.92\text{ mm}$. (a) Decode the wheel marking and physical size. (b) Find the required wheel spindle speed $N_s$, material removal rate $\text{MRR}_g$, and grinding ratio $G$. *(Board-style example based on Groover Ch. 25 and Machinery's Handbook)*
>
> **Basis.** Wheel wears uniformly across its $T_s = 50\text{ mm}$ face width.
>
> **Step 1. Decode wheel size and marking**
> - Size $350 \times 50 \times 127\text{ mm}$: outside diameter $D_s = 350\text{ mm}$, face width $T_s = 50\text{ mm}$, arbor bore $H = 127\text{ mm}$.
> - Marking `51A 46L 5V 23`: `51` manufacturer prefix, `A` aluminum oxide (for steel), `46` medium grit, `L` medium grade (bond hardness), `5` dense-to-medium structure, `V` vitrified bond, `23` manufacturer record.
>
> **Step 2. Wheel spindle speed $N_s$**
> $$N_s = \frac{60{,}000\,V_s}{\pi D_s} = \frac{60{,}000(30\text{ m/s})}{\pi(350\text{ mm})} = 1637.0\text{ rpm}$$
>
> **Step 3. Grinding MRR**
> $$\text{MRR}_g = b\,d\,(1000\,v_w) = (25\text{ mm})(0.025\text{ mm})(12{,}000\text{ mm/min}) = 7500\text{ mm}^3/\text{min} = 125.0\text{ mm}^3/\text{s}$$
>
> **Step 4. Wheel wear volume and grinding ratio $G$**
> $$V_{\text{wheel}} = \frac{\pi}{4}\left(D_s^2 - D_{s,\text{after}}^2\right) T_s = \frac{\pi}{4}\left(350.00^2 - 349.92^2\right)(50\text{ mm}) = 2198.9\text{ mm}^3$$
> $$G = \frac{V_{\text{work}}}{V_{\text{wheel}}} = \frac{60{,}000\text{ mm}^3}{2198.9\text{ mm}^3} = 27.3$$
>
> > [!success] Answer
> > (a) $350\text{ mm OD} \times 50\text{ mm width} \times 127\text{ mm bore}$; Aluminum oxide (`A`), 46 medium grit, `L` medium grade, `5` structure, vitrified bond (`V`); (b) $N_s = \mathbf{1637\text{ rpm}}$, $\text{MRR}_g = \mathbf{7500\text{ mm}^3/\text{min}}$, $G = \mathbf{27.3}$.

---

## 6. Grinding machines and abrasive superfinishing processes

### 6.1 Grinding machine families and centerless grinding kinematics

Shops match the grinder geometry to the workpiece shape *(Krar Sec. 13; Groover Ch. 25; Chapman Pt. 3)*:

- **Surface grinder:** Finishes flat planes held magnetically on an electromagnetic chuck. The most common shop form uses a **horizontal wheel spindle** with a reciprocating table; heavy production units use a vertical wheel spindle with a rotary table.
- **Plain cylindrical grinder:** Finishes external cylindrical diameters and gentle tapers on shafts mounted between dead centers. If a workpiece is **loosely fitted between centers**, cutting pressure shifts the shaft axis and produces an **out-of-round** part.
- **Internal cylindrical grinder:** Grinds precision internal bores held in a chuck. To prevent the wheel from climbing and grabbing inside the bore, the wheel and workpiece rotate in **opposite directions** (relative surface velocities oppose at the contact zone) *(Krar Sec. 13)*.
- **Universal cylindrical grinder:** Swiveling headstock, wheelhead, and table allow **both external and internal** cylindrical and steep taper grinding on one machine.
- **Tool and cutter grinder:** Universal precision grinder with swiveling heads and indexing fixtures used to resharpen milling cutters, reamers, and taps (**taps** are resharpened by grinding their **flutes**; single-point tool bits are finished after grinding by **stoning with an oilstone** to remove micro-burrs).
- **Snagging and fluting:** **Snagging** is rough offhand or heavy grinding to remove gates, fins, and sprues from castings. **Fluting** is grinding the spiral grooves of a twist drill or tap.

![[mgc-06-centerless-cylindrical-grinding.webp|560]]
*Left: centerless grinding setup showing grinding wheel, work-rest blade, elevated workpiece center, and tilted rubber-bonded regulating wheel. Right: internal cylindrical grinding rotation and honed bore cross-hatch pattern. Drawn from Krar Sec. 13 and Groover Ch. 25.*

In **centerless grinding**, cylindrical pins, bearing rollers, and shafts are ground without center holes or chucks. The workpiece rests on an angled **work-rest blade** between a large, fast **grinding wheel** ($25$ to $35\text{ m/s}$) and a smaller, slow, **rubber-bonded regulating wheel** ($15$ to $60\text{ m/min}$) that controls workpiece rotation and prevents it from spinning at wheel speed. The workpiece centerline is set slightly **above** the line joining the wheel centers so any high spot gets ground away progressively for high roundness (setting it on-center allows 3-lobed "tri-lobing").

Centerless grinding operates in three feed modes *(Groover Ch. 25; Kalpakjian & Schmid Ch. 26)*:
1. **Through-feed grinding:** For straight cylinders (pins, rods). The regulating wheel tilts by a small angle $\alpha_r$ ($1^\circ$ to $5^\circ$), giving an axial workpiece feed rate:
   $$v_f = \pi\,d_r\,N_r\,\sin\alpha_r$$
   where $d_r$ is regulating wheel diameter and $N_r$ is regulating wheel rpm.
2. **In-feed (plunge) grinding:** For headed, stepped, or shouldered parts (engine valves, stepped shafts) that cannot pass straight through; the regulating wheel advances radially against a stop.
3. **End-feed grinding:** For tapered parts; the workpiece feeds axially until it hits an end stop.

> [!example] Worked Example 5. Centerless Through-Feed Grinding Rate and Batch Time
> **Problem.** Hardened dowel pins $L_{\text{pin}} = 120\text{ mm}$ long are finish-ground end-to-end on a through-feed centerless grinder. The rubber-bonded regulating wheel has diameter $d_r = 250\text{ mm}$, runs at $N_r = 35\text{ rpm}$, and is tilted at $\alpha_r = 3^\circ$. Calculate the axial through-feed velocity $v_f$, the grinding time per pin, and the total time to grind a batch of 50 pins fed continuously. *(Board-style example based on Groover Ch. 25 and Kalpakjian & Schmid Ch. 26)*
>
> **Basis.** Continuous end-to-end feeding with zero slip between workpiece and regulating wheel.
>
> **Step 1. Axial through-feed velocity $v_f$**
> $$v_f = \pi\,d_r\,N_r\,\sin\alpha_r = \pi(250\text{ mm})(35\text{ rpm})\sin 3^\circ = (27{,}488.9\text{ mm/min})(0.052336) = 1438.7\text{ mm/min}$$
>
> **Step 2. Grinding time per pin and for 50 pins**
> $$t_{\text{pin}} = \frac{L_{\text{pin}}}{v_f} = \frac{120\text{ mm}}{1438.7\text{ mm/min}} = 0.0834\text{ min} = 5.00\text{ s}$$
> $$t_{\text{batch}} = 50 \times 0.0834\text{ min} = 4.17\text{ min}$$
>
> > [!success] Answer
> > Axial feed velocity $v_f = \mathbf{1439\text{ mm/min}}$, time per pin $= \mathbf{5.00\text{ s}}$, and 50-pin batch time $= \mathbf{4.17\text{ min}}$.

### 6.2 Abrasive superfinishing processes

When a part requires tighter geometry or smoother texture than grinding can hold ($R_a < 0.2\ \mu\text{m}$, IT3 to IT5), shops apply low-speed micro-abrasive finishing *(Kalpakjian & Schmid Ch. 26; Chapman Pt. 3; Krar Sec. 13)*:

| Process | Abrasive Medium | Motion and Stock Removal | Primary Purpose and Typical Parts |
|---|---|---|---|
| **Honing** | **Bonded abrasive sticks** (stones) mounted on an expanding mandrel | Slow rotation + axial reciprocation; removes **$< 0.125\text{ mm}$** ($0.001$ to $0.005\text{ in.}$) | Sizing and finishing **internal bores** (engine cylinders, hydraulic barrels) to tight tolerance with an oil-retaining **cross-hatch** lay ($30^\circ$ to $60^\circ$) |
| **Lapping** | **Loose fine abrasive slurry** (oil + grit) charged into a **softer lap** (gray cast iron, copper, brass, lead) | Random figure-8 or planetary rubbing under light pressure; removes $< 0.025\text{ mm}$ | Extreme flatness, size control, and mirror accuracy ($R_a < 0.1\ \mu\text{m}$) on gauge blocks, optical flats, and mating valve seats |
| **Superfinishing (microhoning)** | Fine bonded stone oscillating at high frequency ($> 1000\text{ strokes/min}$) with light pressure | Short axial oscillation on rotating shaft under flood lubricant; removes $0.005$ to $0.025\text{ mm}$ | Removes amorphous "smear" metal left by grinding on bearing journals and crankshaft pins |
| **Polishing** | Fine abrasive glued to a flexible leather, felt, or canvas wheel | High-speed flexible contact | Removes scratches and tool marks for smooth surface appearance (minimal dimensional control) |
| **Buffing** | Ultra-fine compound (rouge, tripoli, lime) on a soft stitched cotton or muslin wheel | High-speed wiping; virtually zero stock removal | Produces a **lustrous, mirror-bright appearance** for decorative or low-drag parts |

*(Kalpakjian & Schmid Ch. 26; Chapman Pt. 3)*

> [!tip] Quick fact
> - **Lap material rule:** The lap must always be **softer than the workpiece** so the loose abrasive grains embed ("charge") into the lap rather than into the finished part.
> - **Honing** is the standard method to finish a **bore to a very close tolerance** while removing **less than $0.125\text{ mm}$** of metal.
> - **Buffing** creates a lustrous mirror appearance; **polishing** removes scratches and tool marks; **lapping** achieves both ultra-fine finish and precise size/flatness control.

---

## 7. Workholding (jigs and fixtures), gear cutting, and CNC fundamentals

### 7.1 Jigs, fixtures, and the 3-2-1 locating principle

In batch and mass production, laying out every workpiece with a height gauge and clamping it by eye wastes time and introduces error. Dedicated production tooling solves this problem using **jigs** and **fixtures** *(Chapman Pt. 3; Krar Sec. 14; Kalpakjian & Schmid Ch. 25)*.

> [!info] Jig versus Fixture
> - A **jig** is a production workholding device that **holds and locates** the workpiece **and guides the cutting tool** into exact position, usually via hardened **tool-steel drill bushings**. When two or more tools (such as a drill followed by a reamer) pass through the same hole, interchangeable **slip bushings** are used.
> - A **fixture** is a rigid production workholding device bolted to a machine table (milling, turning, grinding, or broaching) that **holds and locates** the workpiece securely against cutting forces **without guiding the cutting tool**. Cutter position is set using a setting block and feeler gauge. Fixture clamps are commonly made of **case-hardened mild steel**, and quick-acting **toggle clamps** are widely used for rapid loading.
>
> *(Chapman Pt. 3; Krar Sec. 14)*

Every rigid prismatic part in three-dimensional space has **6 degrees of freedom (DOF)**: three linear translations ($T_x, T_y, T_z$) and three rotations ($R_x, R_y, R_z$). To locate the part uniquely without over-constraining or rocking it, tooling designers apply the **3-2-1 locating principle** *(Kalpakjian & Schmid Ch. 25)*:

1. **3 primary locating pins** (non-collinear) beneath the base plane constrain **3 DOF** ($T_z, R_x, R_y$).
2. **2 secondary locating pins** against a perpendicular side plane constrain **2 DOF** ($T_y, R_z$).
3. **1 tertiary locating pin** against the third orthogonal end plane constrains the final **1 DOF** ($T_x$).

Clamps then press the workpiece strictly **toward** the six locating pins so cutting forces push the part into rigid supports rather than against the clamps.

### 7.2 Conventional gear cutting processes

Gear teeth are machined by either **forming** (copying a cutter's exact silhouette) or **generating** (rolling a cutter and blank in synchronized mesh to sweep out a true involute curve) *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*:

- **Form milling:** Uses a profiled involute **form-relieved cutter** on a horizontal mill with a dividing head. Slow and approximate (standard 8-cutter sets cover ranges of tooth counts), reserved for repair or one-off parts.
- **Gear hobbing:** Continuous **generating** process using a gashed, worm-like helical cutter (**hob**) rotating in timed synchronization with the blank. Fastest and most accurate high-production method for external spur, helical, and worm gears, but **cannot cut internal gears** or gears tight against a flange/shoulder because of hob overtravel.
- **Gear shaping (Fellows method):** Generating process using a reciprocating hardened **pinion-shaped cutter** rotating in mesh with the blank. Uniquely able to cut **internal gears**, cluster gears, and gears adjacent to shoulders.
- **Gear finishing:** **Gear shaving** (before heat treatment, removing thin hair-like chips) and **gear grinding** (after case hardening) correct distortion for quiet, high-speed gears.

### 7.3 CNC architecture, servo loops, and BLU resolution

**Computer Numerical Control (CNC)** replaces manual handwheels and mechanical cams with a dedicated digital **Machine Control Unit (MCU)** that reads a part program and commands precision ballscrew axes simultaneously *(Krar Sec. 15; Groover Ch. 39)*. Operators can load programs via network/USB (**DNC**, Distributed Numerical Control) or type short commands directly at the console via **MDI (Manual Data Input)**.

CNC axis drives fall into two control architectures *(Groover Ch. 39; Krar Sec. 15)*:

- **Open-loop control:** Uses **stepper motors** driven by digital pulses with **no position feedback**. Each pulse rotates the motor by one fixed step angle (commonly $1.8^\circ$, or 200 steps/rev). Simple and low-cost, but if heavy cutting load causes the motor to stall and miss steps, the controller never detects the position error.
- **Closed-loop control:** Uses **DC or AC servo motors** paired with rotary **optical encoders** (on the ballscrew) or **linear glass scales** (on the table). The feedback transducer continuously compares actual axis position against commanded position and drives the servo to zero error in real time. Closed-loop control is standard on industrial CNC machining centers and turning centers.

The smallest programmable linear increment an axis can move is the **Basic Length Unit (BLU)** (or control resolution) *(Groover Ch. 39)*:

$$\text{BLU} = \frac{p_{\text{screw}}}{g_r \cdot n_s}$$

where $p_{\text{screw}}$ is the ballscrew pitch ($\text{mm/rev}$), $g_r$ is the gear reduction ratio (motor revolutions per ballscrew revolution), and $n_s$ is the number of stepper pulses (or encoder counts) per motor revolution. To move the table at a programmed feed rate $f_m$ ($\text{mm/min}$), the controller emits pulses at frequency:

$$f_p = \frac{f_m}{60 \cdot \text{BLU}} \quad (\text{pulses/s or Hz})$$

CNC motion control is grouped into three capability levels: **point-to-point (PTP)** (rapid positioning between holes for drilling/tapping with no cutting during travel), **straight-cut** (axis-parallel milling along one axis at a time), and **continuous-path (contouring)** (simultaneous multi-axis linear and circular interpolation along 2D or 3D curves).

### 7.4 Coordinate axes and ISO/EIA G-code and M-code programming

Every CNC machine assigns its orthogonal axes using the **Right-Hand Rule** anchored to the spindle *(Krar Sec. 15; Machinery's Handbook)*:

1. The **$Z$-axis** is always parallel to the **main cutting spindle**, with **$+Z$ moving the tool away from the workpiece** (safety convention so a positive $Z$ move retracts clear of the part).
2. On a **vertical machining center (VMC)** facing the machine, **$+X$** points to the operator's **right**, **$+Y$** points **away** from the operator, and **$+Z$** points **upward**.
3. On a **CNC lathe**, **$+Z$** runs along the spindle axis toward the tailstock and **$+X$** runs radially outward from the centerline.

![[mgc-07-cnc-axes-closed-loop-gcode.webp|560]]
*Left: vertical machining center right-hand coordinate axes ($X, Y, Z$) and closed-loop servo-encoder feedback loop. Right: plotted XY toolpath of Worked Example 6 showing rapid (`G00`), linear (`G01`), and counterclockwise circular (`G03`) moves. Drawn from Krar Sec. 15 and Groover Ch. 39.*

Part programs follow **word-address format**, where each line (block) contains letter-number words such as `N040 G01 X80.0 Y0.0 F600`:
- `N` sequence (block) number; `G` preparatory function (motion/mode); `X, Y, Z` axis coordinates; `I, J, K` incremental arc-center offsets from the arc start point along $X, Y, Z$; `F` feed rate; `S` spindle speed (rpm); `T` tool number; `M` miscellaneous (machine auxiliary) function.

| Code | Group | Standard Function |
|---|---|---|
| `G00` | Motion | **Rapid positioning** (non-cutting traverse at maximum axis speed) |
| `G01` | Motion | **Linear interpolation** (straight-line cutting at programmed feed `F`) |
| `G02` / `G03` | Motion | **Circular interpolation**: `G02` clockwise (CW), `G03` counterclockwise (CCW) |
| `G04` | Timing | **Dwell (rest)** for a programmed pause (`P` in ms or `X` in seconds) |
| `G17` / `G18` / `G19` | Plane | Select interpolation plane: `G17` $XY$ (VMC default), `G18` $XZ$ (lathe), `G19` $YZ$ |
| `G20` / `G21` | Units | `G20` inch programming; `G21` metric (mm) programming |
| `G28` | Reference | Return axes to **machine home (zero)** reference point |
| `G40` / `G41` / `G42` | Tool Comp | Cutter radius compensation: `G40` cancel, `G41` cutter left, `G42` cutter right |
| `G43` | Tool Comp | Tool length offset compensation (positive, paired with `H` register) |
| `G54` | Work Offset | Select primary **workpiece coordinate origin** (Work Zero) |
| `G81` / `G83` / `G80` | Canned Cycles | `G81` standard drilling, `G83` peck drilling, `G80` cancel canned cycle |
| `G90` / `G91` | Coordinates | `G90` **absolute** coordinates (from `G54` origin); `G91` **incremental** (from current point) |
| `M00` / `M01` | Program Stop | `M00` unconditional program stop; `M01` optional stop |
| `M03` / `M04` / `M05` | Spindle | `M03` spindle ON CW; `M04` spindle ON CCW; `M05` spindle STOP |
| `M06` | Tooling | Automatic **tool change** (paired with `T` word) |
| `M08` / `M09` | Coolant | `M08` flood coolant ON; `M09` coolant OFF |
| `M30` | Program End | **End of program and rewind** to start |

*(Krar Sec. 15; Machinery's Handbook; Groover Ch. 39)*

> [!tip] Quick fact
> - **CNC** stands for **Computer Numerical Control**; **MDI** stands for **Manual Data Input** (typing commands directly at the machine console).
> - **High-frequency board G/M codes:** `G00` rapid traverse, `G01` linear interpolation, `G02` CW arc, `G03` CCW arc, `G04` dwell/rest, `G90` absolute, `G91` incremental, `M03` spindle CW, `M06` tool change, `M08` coolant ON, `M30` end & rewind.

> [!example] Worked Example 6. CNC Step Resolution (BLU), Pulse Rate, and Vertical-Mill G-Code Contour
> **Problem.** (a) A CNC vertical milling table is driven by a stepper motor with $n_s = 200\text{ steps/rev}$ through a $g_r = 2:1$ gear reduction onto a precision ballscrew of pitch $p_{\text{screw}} = 5.0\text{ mm/rev}$. Compute the Basic Length Unit ($\text{BLU}$), the pulse frequency $f_p$ (Hz), and motor speed $N_{\text{motor}}$ (rpm) required for a table feed of $f_m = 600\text{ mm/min}$. (b) Write an absolute metric (`G90 G21`) CNC contour program to trace the closed path in Figure 7: start at `P1(0,0)`, cut straight to `P2(80,0)`, straight to `P3(80,40)`, counterclockwise quarter-circle arc of radius $R = 20\text{ mm}$ centered at `(60,40)` to `P4(60,60)`, straight to `P5(0,60)`, and close back to `P1(0,0)` at $Z = -3.0\text{ mm}$, $S = 1500\text{ rpm}$, $F = 600\text{ mm/min}$. Compute the total contour cutting time. *(Board-style example based on Groover Ch. 39 and Krar Sec. 15)*
>
> **Basis.** Cutter centerline follows the programmed path; `G54` origin at `P1(0,0)` on top face ($Z = 0$).
>
> **Step 1. Part (a): BLU, pulse frequency, and motor rpm**
> $$\text{BLU} = \frac{p_{\text{screw}}}{g_r \cdot n_s} = \frac{5.0\text{ mm/rev}}{(2)(200\text{ pulses/rev})} = 0.0125\text{ mm/pulse} \quad (12.5\ \mu\text{m})$$
> $$f_p = \frac{f_m}{60 \cdot \text{BLU}} = \frac{600\text{ mm/min}}{(60\text{ s/min})(0.0125\text{ mm/pulse})} = 800.0\text{ Hz}$$
> $$N_{\text{motor}} = \left(\frac{f_m}{p_{\text{screw}}}\right) g_r = \left(\frac{600\text{ mm/min}}{5.0\text{ mm/rev}}\right)(2) = 240.0\text{ rpm}$$
>
> **Step 2. Part (b): Annotated G-code block listing**
> ```gcode
> N010 G21 G17 G90 G40 G80 G54   (Metric, XY plane, Absolute, Cancel comp/cycles, Work zero)
> N020 T01 M06                   (Select Tool 1, Automatic tool change)
> N030 S1500 M03                 (Spindle 1500 rpm CW)
> N040 G00 X0.0 Y0.0 Z25.0 M08   (Rapid above P1, Flood coolant ON)
> N050 G00 Z2.0                  (Rapid to 2 mm clearance plane)
> N060 G01 Z-3.0 F150            (Plunge slowly to 3 mm depth)
> N070 G01 X80.0 Y0.0 F600       (Cut P1 -> P2, length 80 mm)
> N080 G01 X80.0 Y40.0           (Cut P2 -> P3, length 40 mm)
> N090 G03 X60.0 Y60.0 I-20.0 J0.0 (CCW arc P3 -> P4; center offset I = 60-80 = -20, J = 40-40 = 0)
> N100 G01 X0.0 Y60.0            (Cut P4 -> P5, length 60 mm)
> N110 G01 X0.0 Y0.0             (Cut P5 -> P1, length 60 mm)
> N120 G00 Z25.0 M09             (Retract clear, Coolant OFF)
> N130 M05                       (Spindle STOP)
> N140 G28 G91 Z0.0              (Return Z to machine home)
> N150 M30                       (End program and rewind)
> ```
>
> **Step 3. Total XY contour length and cutting time**
> $$L_{\text{contour}} = 80 + 40 + \frac{\pi(20)}{2} + 60 + 60 = 240 + 31.42 = 271.42\text{ mm}$$
> $$t_{\text{contour}} = \frac{L_{\text{contour}}}{f_m} = \frac{271.42\text{ mm}}{600\text{ mm/min}} = 0.4524\text{ min} = 27.14\text{ s}$$
>
> > [!success] Answer
> > (a) $\text{BLU} = \mathbf{0.0125\text{ mm/pulse}}$, $f_p = \mathbf{800\text{ Hz}}$, $N_{\text{motor}} = \mathbf{240\text{ rpm}}$; (b) `G03 X60.0 Y60.0 I-20.0 J0.0` completes the CCW arc; total XY contour length $= \mathbf{271.4\text{ mm}}$ and cutting time $= \mathbf{27.1\text{ s}}$.

---

## 8. Self-checks

Work each check on paper before opening the answer.

> [!question]- Check 1: Up milling versus down milling on an older manual mill
> Why is climb (down) milling usually avoided on an older manual horizontal milling machine that lacks a backlash eliminator, even though climb milling produces a better finish?
>
> > [!success] Answer
> > In climb milling, the cutter teeth pull the workpiece in the same direction as the table feed. Any clearance (backlash) between the leadscrew and nut lets the cutter snatch the table forward into the teeth and causes sudden overload, gouging, or cutter breakage.

> [!question]- Check 2: Resharpening form-relieved gear cutters
> A machinist needs to sharpen a dull involute form-relieved gear cutter. Should it be ground on the outer periphery (flank) or on the front face of each tooth, and why?
>
> > [!success] Answer
> > Always grind on the **front face of the teeth**. Form-relieved cutters have an eccentric relief profile behind the cutting edge; grinding the front face keeps the exact tooth profile unchanged, whereas grinding the periphery destroys the involute contour.

> [!question]- Check 3: Dividing-head angular indexing shortcut
> On a standard 40:1 dividing head, how many degrees does the workpiece rotate when the index crank moves by 3 holes on a 27-hole circle?
>
> > [!success] Answer
> > One full crank turn equals $360^\circ / 40 = 9^\circ$. Moving 3 holes on a 27-hole circle is $3/27 = 1/9$ of a crank turn, which rotates the workpiece by $(1/9)(9^\circ) = \mathbf{1^\circ}$.

> [!question]- Check 4: Decoding an ANSI grinding wheel code
> A grinding wheel is stamped `51A 46L 5V 23`. What does the `5` represent, and what kind of workpiece material is this wheel intended to grind?
>
> > [!success] Answer
> > The `5` represents the **structure** (grain spacing, dense-to-medium). Because the abrasive is `A` (aluminum oxide) with medium grit (`46`), medium grade (`L`), and vitrified bond (`V`), it is a general-purpose wheel for **high-tensile steels** (such as mild or alloy steel).

> [!question]- Check 5: Grinding wheel grade selection
> A shop switches from grinding soft low-carbon steel to hardened tool steel ($62\text{ HRC}$) and notices the wheel surface turning shiny and burning the part. What wheel defect has occurred, and should the operator switch to a harder or softer wheel grade?
>
> > [!success] Answer
> > The wheel is **glazing** (grains have worn flat and shiny without fracturing out). By the golden rule of grinding wheel grade, the operator must switch to a **softer grade** so dulled grains break away cleanly and expose fresh sharp edges (self-sharpening).

> [!question]- Check 6: Honing versus lapping versus buffing
> Match each requirement to the correct abrasive finishing process: (a) sizing an engine cylinder bore with an oil-retaining cross-hatch pattern, (b) finishing a precision gauge block flat to $R_a < 0.05\ \mu\text{m}$ using a loose abrasive slurry, and (c) giving a stainless trim piece a mirror shine with zero dimensional control.
>
> > [!success] Answer
> > (a) **Honing** (bonded sticks, $< 0.125\text{ mm}$ stock removal); (b) **Lapping** (loose slurry on a softer cast-iron or copper lap); (c) **Buffing** (fine compound on a soft cotton/muslin wheel).

> [!question]- Check 7: Jig versus fixture and gear cutting
> (a) A drill press operator must drill and then ream 500 identical holes in a cast housing using the same locating tool. What type of workholding device and bushing are used? (b) Why can a gear shaper cut an internal ring gear whereas a gear hobber cannot?
>
> > [!success] Answer
> > (a) A **drill jig** fitted with hardened tool-steel **slip bushings** (so the drill bushing can be swapped for the reamer bushing). (b) A **gear shaper (Fellows)** uses a reciprocating pinion cutter that works inside an internal bore with minimal clearance, whereas a rotating cylindrical **hob** requires axial overtravel and cannot fit inside an internal gear blank.

> [!question]- Check 8: Reading a CNC G-code arc block
> In a vertical-mill program running in `G90 G21 G17`, the tool sits at `X80.0 Y40.0` and executes `G03 X60.0 Y60.0 I-20.0 J0.0`. What is the arc direction, center coordinate, and radius?
>
> > [!success] Answer
> > `G03` commands a **counterclockwise (CCW)** arc. Because `I` and `J` are incremental offsets from the start point `(80, 40)`, the center lies at $(80 - 20,\, 40 + 0) = \mathbf{(60, 40)}$ with radius $R = \sqrt{(-20)^2 + 0^2} = \mathbf{20\text{ mm}}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Milling Spindle RPM, Table Feed Rate, and Machining Time
- **Spot it:** Given cutter diameter $D$, cutting speed $V$ (or rpm $N$), tooth count $n_t$, feed per tooth $f_t$, workpiece length $L$, and depth $d$.
- **3-Minute Steps:**
  1. Find rpm: $N = 1000 V / (\pi D)$ (SI) or $N = 12 V / (\pi D)$ (US).
  2. Find table feed rate: $f_m = f_t\,n_t\,N$.
  3. Find approach $A$: slab milling $A = \sqrt{d(D-d)}$; centered face milling $A = D/2$ (full) or $\frac{1}{2}(D - \sqrt{D^2 - W^2})$ (partial); keyway shortcut without $D, d$ sets $A = 0$.
  4. Compute time: $t_m = (L + A + O) / f_m$ (multiply by $60$ if asked in seconds).
- **Traps & conventions:** Never confuse feed per tooth $f_t$ with feed per revolution $f_{\text{rev}} = f_t n_t$. Check whether the problem asks for minutes or seconds.
- **Sanity check:** A 2 in. keyway takes seconds (around $8$ to $15\text{ s}$); a 400 to 500 mm slab pass takes a few minutes.

### Pattern 2: Milling MRR and Motor Power
- **Spot it:** Given width of cut $W$, depth $d$, feed rate $f_m$ (or $f_t, n_t, N$), specific cutting energy $u$ (or unit power $K_p$), and efficiency $\eta_m$.
- **3-Minute Steps:**
  1. Compute $\text{MRR} = W\,d\,f_m$ ($\text{mm}^3/\text{min}$ or $\text{in.}^3/\text{min}$).
  2. Convert SI $\text{MRR}$ to $\text{mm}^3/\text{s}$ by dividing by $60$.
  3. Compute cutting power $P_c = u \cdot \text{MRR}_{\text{s}}$ (watts; divide by $1000$ for kW) or $\text{hp}_c = K_p \cdot \text{MRR}$.
  4. Divide by efficiency: $P_m = P_c / \eta_m$.
- **Traps & conventions:** Forgetting to divide $\text{mm}^3/\text{min}$ by $60$ inflates power by $60\times$. Always divide (never multiply) by $\eta_m$ so $P_m > P_c$.
- **Sanity check:** Typical shop milling cuts draw $1$ to $15\text{ kW}$ ($1.5$ to $20\text{ hp}$).

### Pattern 3: Dividing-Head Indexing (Simple, Angular, Differential)
- **Spot it:** Given number of divisions $N_{\text{div}}$ or angle $\theta$ on a 40:1 Brown & Sharpe dividing head.
- **3-Minute Steps:**
  1. Simple: $T = 40 / N_{\text{div}}$; reduce fraction and scale denominator to a B&S circle (Plate 1: 15–20; Plate 2: 21, 23, 27, 29, 31, 33; Plate 3: 37, 39, 41, 43, 47, 49).
  2. Angular: $T = \theta^\circ / 9^\circ = \theta' / 540'$; reduce and match a hole circle.
  3. Differential (prime $N_{\text{div}}$): pick nearby indexable $N'$, compute $T' = 40/N'$, compute $R = 40(N' - N_{\text{div}})/N'$, factor into standard B&S gears {24, 24, 28, 32, 40, 44, 48, 56, 64, 72, 86, 100}; $R > 0 \implies 1$ idler (same direction), $R < 0 \implies 2$ idlers (opposite).
- **Traps & conventions:** Count hole *spaces*, not holes. Remember 3 holes on 27-hole circle $= 1^\circ$.
- **Sanity check:** For $N_{\text{div}} < 40$, $T > 1$ full turn; for $N_{\text{div}} > 40$, $T < 1$ full turn.

### Pattern 4: Grinding Wheel Code, Speed, and Centerless Feed
- **Spot it:** Given a 5-element wheel code (`51A 46L 5V 23`), wheel speed $V_s$ and diameter $D_s$, or centerless regulating wheel ($d_r, N_r, \alpha_r$).
- **3-Minute Steps:**
  1. Read the 5 core positions in order: **A**brasive – **G**rit – **G**rade – **S**tructure – **B**ond (ignore optional leading/trailing factory numbers).
  2. Wheel rpm: $N_s = 60{,}000 V_s / (\pi D_s)$ when $V_s$ is in $\text{m/s}$ and $D_s$ in $\text{mm}$.
  3. Centerless axial feed: $v_f = \pi\,d_r\,N_r\,\sin\alpha_r$.
- **Traps & conventions:** Wheel speed is normally given in **$\text{m/s}$** (25 to 35 m/s), not $\text{m/min}$, so use $60{,}000$ in the numerator rather than $1000$.
- **Sanity check:** A 300 to 400 mm grinding wheel at $30\text{ m/s}$ spins at $1400$ to $1900\text{ rpm}$.

### Pattern 5: CNC BLU Resolution and G/M-Code Reading
- **Spot it:** Given ballscrew pitch $p_{\text{screw}}$, gear ratio $g_r$, steps/rev $n_s$, or a G/M-code block.
- **3-Minute Steps:**
  1. $\text{BLU} = p_{\text{screw}} / (g_r \cdot n_s)$; pulse rate $f_p = f_m / (60 \cdot \text{BLU})$.
  2. Check modal states first: `G90` (absolute) vs. `G91` (incremental), `G20` (in.) vs. `G21` (mm).
  3. For arcs (`G02` CW, `G03` CCW), compute center from start point: $(X_c, Y_c) = (X_{\text{start}} + I,\, Y_{\text{start}} + J)$.
- **Traps & conventions:** `I` and `J` are almost always **incremental** from the arc start point even in `G90` absolute mode.
- **Sanity check:** Typical industrial CNC BLU lies between $0.001$ and $0.025\text{ mm/pulse}$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| Milling spindle speed (SI) | $N = \frac{1000\,V}{\pi D}$ | $V$ ($\text{m/min}$), $D$ ($\text{mm}$), $N$ ($\text{rpm}$) |
| Milling spindle speed (US) | $N = \frac{12\,V}{\pi D} \approx \frac{4V}{D}$ | $V$ ($\text{fpm}$), $D$ ($\text{in.}$), $N$ ($\text{rpm}$) |
| Table feed rate | $f_m = f_t\,n_t\,N = f_{\text{rev}}\,N$ | $\text{mm/min}$ or $\text{in./min}$ |
| Plain cutter arbor rule | $D \approx 2.5\,d_{\text{arbor}}\text{ to }3\,d_{\text{arbor}}$ | $d_{\text{arbor}}$ = arbor diameter |
| Empirical milling tooth count | $T = \frac{12.6\,D\cos A}{D + 4d}$ | $D, d$ in in.; $A$ = helix angle *(MDSP Ref. p. 62)* |
| Slab milling approach | $A = \sqrt{d(D - d)}$ | $\text{mm}$ or $\text{in.}$ |
| Face milling approach (centered) | $A_{\min} = \frac{1}{2}\left(D - \sqrt{D^2 - W^2}\right)$; $A_{\text{full}} = \frac{D}{2}$ | $W \le D$ |
| Milling machining time | $t_m = \frac{L + A + O}{f_m}$ | $\text{min}$ (board keyway shortcut: $A=O=0$) |
| Milling MRR | $\text{MRR} = W\,d\,f_m$ | $\text{mm}^3/\text{min}$ or $\text{in.}^3/\text{min}$ |
| Cutting & motor power (SI) | $P_c = u\left(\frac{\text{MRR}}{60}\right)$; $P_m = \frac{P_c}{\eta_m}$ | $u$ ($\text{J/mm}^3$), $P$ ($\text{W}$), $\eta_m \approx 0.75$–$0.85$ |
| Simple dividing-head indexing | $T = \frac{40}{N_{\text{div}}}$ | crank turns per division (40:1 head) |
| Angular indexing | $T = \frac{\theta^\circ}{9^\circ} = \frac{\theta'}{540'}$ | 1 crank turn $= 9^\circ = 540'$ |
| Differential indexing gear ratio | $R = \frac{\text{Driver}}{\text{Driven}} = \frac{40(N' - N_{\text{div}})}{N'}$ | $R>0$: 1 idler (same dir); $R<0$: 2 idlers (opp) |
| Helical milling lead & swivel | $L_m = 40\,p_{\text{ls}}$; $\frac{\text{Driven}}{\text{Driver}} = \frac{L_w}{L_m}$; $\tan\psi = \frac{\pi D}{L_w}$ | standard $L_m = 10\text{ in.}$ |
| Grinding wheel spindle speed | $N_s = \frac{60{,}000\,V_s}{\pi D_s}$ | $V_s$ ($\text{m/s}$), $D_s$ ($\text{mm}$) |
| Surface grinding MRR | $\text{MRR}_g = b\,d\,(1000\,v_w)$ | $b, d$ ($\text{mm}$), $v_w$ ($\text{m/min}$) |
| Grinding ratio ($G$-ratio) | $G = \frac{V_{\text{work}}}{V_{\text{wheel}}}$ | dimensionless |
| Centerless through-feed rate | $v_f = \pi\,d_r\,N_r\,\sin\alpha_r$ | $\text{mm/min}$ |
| CNC Basic Length Unit (BLU) | $\text{BLU} = \frac{p_{\text{screw}}}{g_r \cdot n_s}$ | $\text{mm/pulse}$ |
| CNC pulse frequency | $f_p = \frac{f_m}{60 \cdot \text{BLU}}$ | $\text{Hz}$ ($\text{pulses/s}$) |

---

## Appendix B. Board traps

1. **Using $1000$ instead of $60{,}000$ for grinding wheel rpm:** Milling speed $V$ is quoted in $\text{m/min}$ ($1000 V / \pi D$), but grinding wheel speed $V_s$ is quoted in **$\text{m/s}$** ($60{,}000 V_s / \pi D_s$). Missing the factor of 60 understates wheel rpm by $60\times$.
2. **Reversing the grinding wheel grade rule:** Hard materials require a **soft-grade wheel** (for self-sharpening); soft materials require a **hard-grade wheel**. Picking a hard wheel for hardened steel causes immediate glazing and grinding burn.
3. **Confusing grinding wheel `A` and `C` abrasives:** `A` (aluminum oxide, Aloxite) is for **high-tensile steels**; `C` (silicon carbide) is for **low-tensile cast iron, brass, aluminum, and carbides**.
4. **Misreading the 5-element wheel code positions when a prefix is present:** In `51A 46L 5V 23`, the `51` is an optional manufacturer prefix; the five standard positions start at `A` (1 = abrasive, 2 = grit `46`, 3 = grade `L`, 4 = structure `5`, 5 = bond `V`).
5. **Confusing glazing with loading:** **Glazing** is dull, shiny abrasive tips (hard wheel, fine grit, high speed); **loading** is pores clogged with soft, ductile metal chips.
6. **Counting holes instead of hole spaces on a dividing head:** Moving 3 holes on a 27-hole circle means spanning 3 *spaces* (4 holes including the starting pin hole). Counting the starting hole as "1" shortens every division by one space.
7. **Forgetting $n_t$ in milling table feed:** Turning feed rate is $f N$, but milling table feed rate is $f_m = f_t\,n_t\,N$. Dropping $n_t$ makes the computed machining time $n_t$ times too long.
8. **Confusing straddle milling with gang milling:** **Straddle milling** uses **two side milling cutters** to machine two opposite parallel faces; **gang milling** uses a **group of two or more cutters** on one arbor to machine a complex multi-stepped profile.
9. **Resharpening a form-relieved cutter on the flank:** Form-relieved cutters are sharpened strictly on the **front face of the teeth**, never on the periphery or flank.
10. **Confusing a jig with a fixture:** A **jig** holds the work **and guides the cutting tool** (drill bushings); a **fixture** holds and locates the work **without guiding the tool**.
11. **Choosing a harder lap than the workpiece:** A lap must always be **softer** than the workpiece so loose abrasive grit embeds in the lap rather than scratching and charging into the part.
12. **Swapping `G02` and `G03` or `G90` and `G91`:** `G02` is **clockwise (CW)** and `G03` is **counterclockwise (CCW)** when viewed from the $+Z$ axis; `G90` is **absolute** and `G91` is **incremental**.

---

## Appendix C. Source index and figure specifications

### Source Index

| Source | Chapters / Sections Used | Mapping in This Pack |
|---|---|---|
| **Krar, Gill & Smid**, *Technology of Machine Tools* (8th ed.) | Sec. 11 (Milling), Sec. 13 (Grinding), Sec. 14 (Jigs & Fixtures), Sec. 15 (CNC) | Sections 1 to 7 (machines, cutters, indexing, wheel codes, grinders, workholding, CNC G/M codes) |
| **Groover, M. P.**, *Fundamentals of Modern Manufacturing* (7th ed.) | Ch. 21 (Machining Operations), Ch. 25 (Grinding & Abrasive Processes), Ch. 39 (Automation & CNC) | Sections 1 to 7 (milling approach/MRR/power, grinding mechanics & $G$-ratio, centerless feed, CNC BLU & servo loops) |
| **Kalpakjian & Schmid**, *Manufacturing Engineering and Technology* (8th ed.) | Ch. 24 (Milling & Gear Manufacturing), Ch. 25 (Workholding), Ch. 26 (Abrasive Machining & Finishing) | Sections 2, 5, 6, 7 (up vs. down milling, superfinishing, 3-2-1 locating, gear hobbing & shaping) |
| **Oberg et al.**, *Machinery's Handbook* (31st ed.) | Milling Speeds & Feeds, Dividing-Head Indexing, Grinding Wheel Markings, CNC Programming | Sections 1, 3, 4, 5, 7 (B&S plates & change gears, ANSI wheel code, standard G/M codes) |
| **Chapman, W. A. J.**, *Workshop Technology* (Parts 2 & 3) | Milling Machines, Indexing, Grinding, Jigs & Fixtures | Sections 1, 2, 4, 6, 7 (dividing-head mechanics, form-relieved resharpening, honing/lapping, jigs & fixtures) |
| **Machine Design with Machine Shop Practice References** | Lec24, p. 62 (Machine Shop Practice) | Sections 1.3 and 3 (milling tooth-count formula $T = 12.6 D \cos A / (D + 4d)$, milling feed rate $f_m = f_t n_t N$) |

### Figure Specifications (`Images/`)

1. `mgc-01-milling-machines-cutters.webp`: Two-panel engineering schematic: left panel shows a horizontal column-and-knee milling machine (base, column, overarm, arbor support, spindle, arbor, cutter, knee, saddle, work table); right panel illustrates six core milling operations (plain/slab, face, end, straddle, gang, form).
2. `mgc-02-up-vs-down-milling-mechanics.webp`: Side-by-side kinematic and force diagram contrasting up (conventional) milling and down (climb) milling, illustrating cutter rotation relative to workpiece feed, comma-shaped chip-thickness progression, and vertical lifting versus seating forces.
3. `mgc-03-milling-approach-geometry.webp`: Two-panel geometric derivation of milling approach distance $A$: left panel shows the slab-milling right triangle yielding $A = \sqrt{d(D-d)}$; right panel shows centered face-milling top view comparing full entry ($A = D/2$) and partial-width entry ($A_{\min} = \frac{1}{2}(D - \sqrt{D^2 - W^2})$).
4. `mgc-04-dividing-head-indexing.webp`: Two-panel dividing-head diagram: left panel shows the 40:1 single-start worm and 40-tooth worm wheel drive train with index plate and crank; right panel shows the differential indexing change-gear feedback loop and idler sign rule.
5. `mgc-05-grinding-wheel-marking-code.webp`: Two-panel abrasive wheel visual: top panel decodes the ANSI/ISO `51A 46L 5V 23` 5-element marking system; bottom panel compares microscopic cross-sections of sharp, glazed, and loaded grinding wheel surfaces.
6. `mgc-06-centerless-cylindrical-grinding.webp`: Two-panel grinding schematic: left panel shows centerless grinding geometry (fast grinding wheel, angled work-rest blade, elevated workpiece center, tilted rubber regulating wheel); right panel shows internal cylindrical grinding rotation and a honed bore cross-hatch pattern.
7. `mgc-07-cnc-axes-closed-loop-gcode.webp`: Two-panel CNC diagram: left panel shows vertical machining center Right-Hand Rule axes ($X, Y, Z$) with `G02`/`G03` arc directions and a closed-loop servo-encoder block diagram; right panel plots the exact XY G-code contour from Worked Example 6.
