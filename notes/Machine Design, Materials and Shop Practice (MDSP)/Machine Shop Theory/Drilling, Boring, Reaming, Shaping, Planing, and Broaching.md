---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
subtopic:
  - "Drilling, boring & reaming"
  - "Shaping, planing & broaching"
needs:
  - "[[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]"
concepts:
  - sensitive, upright, radial, gang, multi-spindle, and deep-hole drilling machines
  - Morse taper shanks, tang, drift, drill chucks, and drill jigs with hardened bushings
  - twist drill anatomy, helix angle, margin, body clearance, web tapering, chisel edge, web thinning, point angle, and lip clearance
  - drill cone approach allowance, through-hole vs. blind-hole travel, drilling MRR, spindle torque, axial thrust, and motor power
  - boring vs. reaming alignment, boring bar overhang stiffness, left-hand spiral fluted reamers, and reaming speed/feed rules
  - center drilling, counterboring, countersinking, spotfacing, trepanning, three-tap sets, tap drill size, and tapping time
  - horizontal shaper, double-housing and open-side planers, divided-table planers, vertical slotter, clapper box lift, and return-stroke cross-feed
  - crank-and-slotted-lever and Whitworth quick-return kinematics, cutting-to-return time ratio, hydraulic shaper constant speed, and shaper/planer machining time
  - progressive pull and push broaching, tooth pitch, rise per tooth, chip gullet, engaged teeth, broaching force, and stroke time
  - power hacksaw, bandsaw, circular cold saw, minimum 2-to-3 tooth pitch rule, and saw blade set patterns
sources:
  - "Groover, M. P., Fundamentals of Modern Manufacturing, 7th ed., Ch. 21 (Machining Operations and Machine Tools)"
  - "Kalpakjian, S. & Schmid, S. R., Manufacturing Engineering and Technology, 8th ed., Ch. 23-24 (Machining Processes Used to Produce Round Shapes & Various Shapes)"
  - "Krar, S. F., Gill, A. R. & Smid, P., Technology of Machine Tools, 8th ed., Sec. 8 (Saws), Sec. 9 (Drilling Machines), & Sec. 12 (Shapers/Planers)"
  - "Oberg, E. et al., Machinery's Handbook, 31st ed. (Drilling, Reaming, Tapping, Planing, Broaching)"
  - "Chapman, W. A. J., Workshop Technology, Part 2 (Drilling, Boring, Shaping, Planing, Slotting, Broaching)"
  - "Machine Design with Machine Shop Practice References, Lec24 (Machine Shop Practice, p. 62)"
  - "Machine tools & operations (existing vault overview pack, Sec. 4 & Sec. 6)"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - drilling
  - boring
  - reaming
  - shaping
  - planing
  - broaching
---

# Drilling, Boring, Reaming, Shaping, Planing, and Broaching

> [!abstract] Overview
> - **Section 1 (Drilling machines and twist drill geometry):** Classifies shop drilling machines and workholding, dissects twist drill anatomy (shank, body, web, margin, point, chisel edge), and connects point angle and lip clearance to hole quality and failure modes.
> - **Section 2 (Drilling kinematics, forces, torque, and machining time):** Derives the cone approach allowance $A$, compares through-hole and blind-hole travel, computes drilling material removal rate, spindle torque, and motor power, and explains why the chisel edge carries roughly half of the axial thrust.
> - **Section 3 (Boring, reaming, secondary hole operations, and tapping):** Contrasts boring (axis correction) against reaming (sizing and finish), details counterboring, countersinking, spotfacing, and trepanning, and works through tap drill size and tapping time.
> - **Section 4 (Shaping, planing, and slotting):** Compares reciprocating machine kinematics, clapper box tool lift, and tool geometry against lathe tools, derives the crank-and-slotted-lever quick-return ratio, and solves SI and US customary machining-time problems.
> - **Section 5 (Broaching and power sawing):** Explains single-pass progressive tooth geometry (roughing, semi-finishing, finishing), computes tooth pitch, engaged teeth, peak broaching force, and cycle time, and covers power saw types and the 2-to-3 tooth pitch rule.
> - **Section 6 (Process selection and tolerance comparison):** Maps achievable ISO tolerance grades and surface roughness across all six core processes.
> - **Section 7, Solving Guide, and Appendices A-C:** Seven self-check problems, a 3-minute board-exam solving guide, a grouped formula sheet, twelve board traps, and source/figure specifications.

**Sources.** Groover *Fundamentals of Modern Manufacturing* 7th ed. Ch. 21 (*Groover Ch. 21*); Kalpakjian & Schmid *Manufacturing Engineering and Technology* 8th ed. Ch. 23-24 (*Kalpakjian & Schmid Ch. 23-24*); Krar, Gill & Smid *Technology of Machine Tools* 8th ed. Sec. 8, 9, 12 (*Krar Sec. 8, 9, 12*); Oberg et al. *Machinery's Handbook* 31st ed. (*Machinery's Handbook*); Chapman *Workshop Technology* Part 2 (*Chapman Pt. 2*); Machine Design with Machine Shop Practice References Lec24 p. 62 (*MDSP Ref. p. 62*).

**How to read this pack.** Sections 1, 3.1, 3.2, 4.1, and 5.3 are hardware and mechanism descriptions; read them for shop terminology, tool geometry, and physical failure modes. Sections 2, 3.3, 4.2, 4.3, 5.1, and 5.2 carry the calculations and worked examples for speeds, cone approach, torque, quick-return ratios, machining time, tap drill sizing, and broaching forces.

**Assumed background.** This pack builds directly on the cutting-speed relation ($V = \pi D N / 1000$), specific cutting energy ($P_c = u \cdot \text{MRR}$), rake and clearance angles, tool materials, and cutting fluids established in [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]. Tolerance grades (IT6 through IT13) and hole-basis fits (`H7`) follow [[Tolerances, fits & standards]], and bore inspection instruments follow [[Measuring tools & metrology]].

## 1. Drilling machines and twist drill geometry

A **drilling machine** (drill press) holds a cylindrical metal plate or casting stationary on a cast-iron worktable while a rotating vertical spindle drives a fluted cutting tool axially into the solid stock. Without a rigid spindle, aligned table, and properly clamped workpiece, the spinning drill grabs on breakthrough and whips the plate around the column. Drilling removes bulk metal quickly to create a starting hole, typically holding **IT10 to IT13** tolerances, so precision bearing seats or dowel holes must later be bored or reamed *(Krar Sec. 9; Groover Ch. 21)*.

### 1.1 Drilling machines and workholding

Shop drilling machines differ in how they move the spindle relative to the work and how they deliver feed force *(Krar Sec. 9; Chapman Pt. 2)*:

| Machine type | Feed and positioning | Typical capacity and shop role |
|---|---|---|
| **Sensitive drill press** | Hand-operated quill lever only; no power feed | Small holes ($\le 12\text{ mm}$); operator feels cutting resistance directly to prevent snapping fragile drills |
| **Upright drill press** | Geared head with power axial feed; heavier column and table | Medium general-purpose shop holes ($12$ to $50\text{ mm}$) in castings, plates, and weldments |
| **Radial drilling machine** | Heavy radial arm swivels on a column and carries a sliding spindle head | Large, heavy workpieces (engine blocks, pump casings) bolted to the floor base because moving the spindle is easier than moving the casting |
| **Gang drilling machine** | Multiple independent upright spindles mounted side by side on one long table | Sequential operations (center drill, drill, counterbore, ream) on one part without changing tools |
| **Multi-spindle drill head** | Single drive head turns many adjustable spindles simultaneously | Mass production of bolt-hole circles (flanges, cylinder heads) in one downward stroke |
| **Deep-hole / gun drilling machine** | Horizontal high-speed spindle with pressurized coolant pumped through the drill body | Depth-to-diameter ratios $L/D > 5$ (up to $100:1$) such as oil galleries, hydraulic manifolds, and rifle barrels |

Small drills up to $13\text{ mm}$ ($1/2\text{ in}$) normally have a **straight shank** gripped in a three-jaw **drill chuck**. Larger drills carry a **Morse taper shank** (a self-holding taper of roughly $1:20$, or $\approx 0.6\text{ in/ft}$) that locks directly into the spindle bore by friction. At the upper end of the taper sits a flat **tang** that engages a slot in the spindle to transmit heavy torque and prevent the taper from spinning and galling. When a drill shank is smaller than the spindle taper, a **drill sleeve** adapts it upward; when the shank is larger, an extension **drill socket** adapts it downward. Removing a taper-shank drill requires driving a tapered steel wedge called a **drift** through the spindle slot above the tang *(Krar Sec. 9; Chapman Pt. 2)*.

> [!tip] Quick fact
> - **Sensitive drill press:** Named "sensitive" because hand feed lets the operator feel torque spikes on small drills ($\le 12\text{ mm}$).
> - **Radial drill:** Used for large, heavy workpieces where the spindle moves to the hole location instead of shifting the work.
> - **Morse taper ejection:** Use a tapered steel **drift** (never a screwdriver or hammer blow on the drill tip) to remove a taper-shank drill from its spindle or sleeve.
> - **Workholding safety:** Clamp every workpiece with a drill vise, V-block (for round bars), or strap clamps and step blocks. Never hold sheet metal or plates by hand, and never wear gloves near a rotating spindle.
> - **Drill jigs:** Production drilling uses a **drill jig** fitted with hardened **tool-steel drill bushings** that locate and guide the drill directly onto the workpiece without layout lines *(Krar Sec. 9)*.

### 1.2 Twist drill anatomy and cutting geometry

A standard two-flute **twist drill** is a solid rod of high-speed steel (HSS) or cemented carbide ground into three functional zones: **shank**, **body**, and **point** *(MDSP Ref. p. 62; Machinery's Handbook)*.

![[dbr-01-twist-drill-geometry-and-point-angles.webp|520]]
*Figure 1.1: Standard taper-shank twist drill nomenclature (left) and point angle geometry showing cone approach allowance $A$ for $90{}^\circ$, $118{}^\circ$, and $135{}^\circ$ points (right). Drawn from MDSP Ref. p. 62 and Krar Sec. 9.*

> [!info] Twist drill body and point elements
> - **Flutes:** Two helical grooves milled along the body. They form the cutting **rake face** at the point, channel chips upward out of the hole, and admit cutting fluid to the lips. Standard **helix angle** is about $30{}^\circ$ (lower $12{}^\circ$ to $22{}^\circ$ for hard cast iron or brass to prevent grabbing; higher $35{}^\circ$ to $40{}^\circ$ for soft aluminum to evacuate stringy chips).
> - **Margin and body clearance:** The **margin** is the narrow, full-diameter cylindrical strip running along the leading edge of each land; it sets the hole diameter and guides the drill straight. Behind the margin, the land is relieved to a smaller diameter (**body clearance**) to stop the drill body from rubbing and overheating against the hole wall.
> - **Web:** The central metal spine separating the two flutes. The web **thickens progressively toward the shank** to resist torsional twisting and bending.
> - **Cutting lips and chisel edge:** Two symmetrical **cutting lips** meet at the center in a short flat line called the **chisel edge** (the end of the web). Because the chisel edge has zero cutting speed at the exact center and a severe negative rake angle ($\approx -55{}^\circ$), it extrudes metal rather than shearing it cleanly.
> - **Web thinning (point thinning):** As a drill is resharpened repeatedly, grinding moves back into the thicker web. This widens the chisel edge and drives up axial thrust. Grinding a small notch at the flute base reduces the chisel-edge width back to normal.
>
> *(MDSP Ref. p. 62; Groover Ch. 21; Krar Sec. 9)*

Two angles at the drill point govern cutting behavior:
1. **Point angle ($\theta$):** The included angle between the two cutting lips. The general-purpose standard is **$118{}^\circ$** ($59{}^\circ$ per lip) for mild steel and cast iron. Hard alloy steels and stainless steels use a flatter **$135{}^\circ$ to $140{}^\circ$** point (often with a split point) so the cutting lips are shorter, thicker, and less prone to chipping. Soft plastics, wood, and thin sheet metal use a sharper **$90{}^\circ$** (or $60{}^\circ$ to $90{}^\circ$) point to enter cleanly with low axial thrust *(Krar Sec. 9; Machinery's Handbook)*.
2. **Lip clearance angle:** The relief ground behind each cutting lip, normally **$8{}^\circ$ to $12{}^\circ$** at the outer periphery (closer to $8{}^\circ$ for hard steels so the edge stays supported; closer to $12{}^\circ$ to $15{}^\circ$ for soft metals like aluminum and copper). With zero lip clearance, the heel rubs on the hole bottom and the drill refuses to feed; with excessive clearance, the lip edge weakens and chips immediately.

Commercial twist drills are stocked in four sizing systems: **metric** (in $0.1\text{ mm}$ or $0.5\text{ mm}$ steps), **fractional inch** ($1/64\text{ in}$ increments), **number (wire-gauge) drills** running from **#80** ($0.0135\text{ in}$, smallest) up to **#1** ($0.2280\text{ in}$, largest), and **letter drills** running from **A** ($0.2340\text{ in}$) up to **Z** ($0.4130\text{ in}$) *(Krar Sec. 9)*.

> [!tip] Quick fact
> - **Standard point angle:** **$118{}^\circ$** for general steel and cast iron; **$135{}^\circ$ to $140{}^\circ$** for hard/stainless steel; **$90{}^\circ$** for soft plastics and thin sheet.
> - **Lip clearance angle:** **$8{}^\circ$ to $12{}^\circ$** behind the cutting lips.
> - **Oversize hole cause:** Unequal lip lengths or unequal lip angles shift the chisel edge off-center and force the drill to sweep an **oversize hole**.
> - **Burned outer corners:** Running at too high a cutting speed ($N$ too high) overheats the outer corners of the lips first because peripheral speed $V = \pi D N / 1000$ is highest at the outer diameter.
> - **Squealing or chattering:** Signals a dull drill, insufficient lip clearance, lack of coolant, or a loose workpiece setup.

## 2. Drilling kinematics, forces, torque, and machining time

In [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]], cutting speed $V$ was defined at the largest active diameter $D$. For a twist drill, the cutting speed varies linearly from zero at the center axis to its maximum value $V$ at the outer margin, so the outer corners control both tool life and recommended spindle speed.

### 2.1 Cutting speed, feed, cone approach, and drilling time

With drill diameter $D$ ($\text{mm}$), recommended cutting speed $V$ ($\text{m/min}$), and axial feed per revolution $f$ ($\text{mm/rev}$, which is the longitudinal advance of the drill per turn), the spindle speed $N$ and linear feed velocity $v_f$ are *(MDSP Ref. p. 62; Groover Ch. 21)*:

$$N = \frac{1000 V}{\pi D} \quad\text{(SI)} \qquad\text{or}\qquad N = \frac{12 V}{\pi D} \quad\text{(US, } V \text{ in fpm, } D \text{ in in)}$$

$$v_f = f N$$

Notice that for a **fixed spindle rpm $N$**, increasing the drill diameter $D$ **increases** the cutting speed $V$ proportionally. To hold the same safe cutting speed when switching to a larger drill, the operator must step down the spindle rpm.

Because a twist drill ends in a cone of included angle $\theta$ rather than a flat face, drilling a **through-hole** across a plate of thickness $L$ requires the drill point to travel past the bottom surface by the **cone approach allowance** $A$ before the full diameter $D$ breaks through *(Groover Ch. 21; Machinery's Handbook)*:

> [!info] Cone approach allowance and drilling machining time
> From the right triangle formed by the drill radius $D/2$ and half-point angle $\theta/2$:
> $$A = \frac{D}{2 \tan(\theta / 2)}$$
> For the standard $\theta = 118{}^\circ$ point ($\theta/2 = 59{}^\circ$), $\frac{1}{2\tan 59{}^\circ} = 0.3004 \approx 0.30$, giving the standard shop rule $A \approx 0.30\,D$.
>
> **Through-hole machining time** (plate thickness $L$, optional air-gap approach $a$):
> $$t_m = \frac{L + A}{f N} \quad\text{(or } \frac{L + A + a}{f N} \text{ if an air approach } a \text{ is specified)}$$
> **Blind-hole machining time** (depth $L$ specified to the full-diameter cylindrical shoulder):
> $$t_m = \frac{L}{f N}$$
> *(Groover Ch. 21; Kalpakjian & Schmid Ch. 23)*

![[dbr-02-drilling-approach-and-force-profile.webp|520]]
*Figure 2.1: Effective axial travel for a through-hole versus a blind hole measured to the full-diameter shoulder (left), and typical distribution of cutting torque and axial thrust across the main lips, chisel edge, and margins (right). Drawn from Groover Ch. 21 and Kalpakjian & Schmid Ch. 23.*

Why does a blind hole measured to the cylindrical shoulder NOT add $A$? At the instant the cone tip touches the top face, the drill starts feeding. By the time the full-diameter shoulder reaches depth $L$ below the top face, the cone tip sits at depth $L + A$; the drill body has moved axially by exactly $L$. Only when a problem defines blind-hole depth to the **cone tip** or asks for a **through-hole** does $A$ enter the travel equation.

### 2.2 Material removal rate, thrust force, torque, and power

Once the full drill diameter $D$ is engaged, each revolution sweeps a circular cylinder of cross-sectional area $\frac{\pi D^2}{4}$ and axial thickness $f$. Multiplying by the spindle speed $N$ gives the **material removal rate** *(Groover Ch. 21; Kalpakjian & Schmid Ch. 23)*:

$$\text{MRR} = \frac{\pi D^2}{4} f N$$

Using the specific cutting energy $u$ from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]] (in $\text{J/mm}^3 = \text{W}\cdot\text{s/mm}^3$), the spindle cutting power $P_c$, required motor power $P_m$ (at drive efficiency $\eta_m$), and spindle **torque** $T$ are:

$$P_c = u \cdot \text{MRR} \qquad\text{and}\qquad P_m = \frac{P_c}{\eta_m}$$

$$T = \frac{P_c}{\omega} = \frac{60 P_c}{2\pi N} \quad\text{(} P_c \text{ in W, } N \text{ in rpm, } T \text{ in N}\cdot\text{m)}$$

As shown in Figure 2.1 (right), the two main cutting lips generate roughly **$80\%$ to $85\%$ of the cutting torque** (because they act at a large moment arm out to radius $D/2$), whereas the blunt **chisel edge** contributes only about $10\%$ of the torque (tiny radius) but **$50\%$ to $60\%$ of the total axial thrust force $F_{\text{th}}$**. Pre-drilling a small **pilot hole** slightly wider than the web eliminates chisel-edge extrusion and cuts the required thrust force roughly in half *(Kalpakjian & Schmid Ch. 23; Shaw)*.

> [!example] Worked Example 1. Through-Hole vs. Blind-Hole Drilling Time, MRR, Torque, and Motor Power
> **Problem.** A $24\text{ mm}$ diameter HSS twist drill with a standard $118{}^\circ$ point drills into mild steel at a cutting speed of $V = 28\text{ m/min}$ and feed $f = 0.25\text{ mm/rev}$. Take specific cutting energy $u = 2.2\text{ W}\cdot\text{s/mm}^3$ and mechanical efficiency $\eta_m = 0.80$. Compute: (a) spindle speed $N$ and feed rate $v_f$, (b) machining time for a $36\text{ mm}$ thick through-hole, (c) machining time for a $30\text{ mm}$ deep blind hole measured to the full-diameter shoulder, and (d) material removal rate, cutting power, required motor power, and spindle torque. *(Board-style example based on Groover Ch. 21 and Kalpakjian & Schmid Ch. 23)*
>
> **Basis.** Standard $118{}^\circ$ point ($\theta/2 = 59{}^\circ$); zero air-gap approach; steady full-diameter cutting for MRR and power.
>
> **Step 1. Spindle speed $N$ and linear feed rate $v_f$**
> $$N = \frac{1000 V}{\pi D} = \frac{1000(28\text{ m/min})}{\pi(24\text{ mm})} = 371.36\text{ rpm}$$
> $$v_f = f N = (0.25\text{ mm/rev})(371.36\text{ rev/min}) = 92.84\text{ mm/min}$$
>
> **Step 2. Cone approach $A$ and through-hole machining time**
> $$A = \frac{D}{2\tan(\theta / 2)} = \frac{24\text{ mm}}{2\tan 59{}^\circ} = \frac{12}{1.6643} = 7.21\text{ mm}$$
> $$L_{\text{eff}} = L + A = 36 + 7.21 = 43.21\text{ mm}$$
> $$t_{m,\text{through}} = \frac{L_{\text{eff}}}{v_f} = \frac{43.21\text{ mm}}{92.84\text{ mm/min}} = 0.4654\text{ min} = 27.93\text{ s}$$
>
> **Step 3. Blind-hole machining time (measured to shoulder)**
> $$t_{m,\text{blind}} = \frac{L_{\text{blind}}}{v_f} = \frac{30\text{ mm}}{92.84\text{ mm/min}} = 0.3231\text{ min} = 19.39\text{ s}$$
>
> **Step 4. Material removal rate, power, and spindle torque**
> $$\text{MRR} = \frac{\pi D^2}{4} f N = \frac{\pi (24\text{ mm})^2}{4} (0.25\text{ mm/rev})(371.36\text{ rev/min}) = 42\,000\text{ mm}^3/\text{min} = 700.0\text{ mm}^3/\text{s}$$
> $$P_c = u \cdot \text{MRR} = (2.2\text{ W}\cdot\text{s/mm}^3)(700.0\text{ mm}^3/\text{s}) = 1540\text{ W} = 1.54\text{ kW}$$
> $$P_m = \frac{P_c}{\eta_m} = \frac{1.54\text{ kW}}{0.80} = 1.925\text{ kW} = \frac{1925\text{ W}}{745.7\text{ W/hp}} = 2.58\text{ hp}$$
> $$T = \frac{60 P_c}{2\pi N} = \frac{60(1540\text{ W})}{2\pi(371.36\text{ rpm})} = 39.60\text{ N}\cdot\text{m}$$
>
> > [!success] Answer
> > (a) $N = \mathbf{371\text{ rpm}}$, $v_f = \mathbf{92.8\text{ mm/min}}$; (b) $t_{m,\text{through}} = \mathbf{27.9\text{ s}}$; (c) $t_{m,\text{blind}} = \mathbf{19.4\text{ s}}$; (d) $\text{MRR} = \mathbf{42.0\text{ cm}^3/\text{min}}$, $P_c = \mathbf{1.54\text{ kW}}$, $P_m = \mathbf{1.93\text{ kW}}$ ($\mathbf{2.58\text{ hp}}$), $T = \mathbf{39.6\text{ N}\cdot\text{m}}$.

## 3. Boring, reaming, counterboring, countersinking, spotfacing, and tapping

A twist drill is slender and self-guiding, so its tip wanders slightly whenever it meets hard spots, blowholes, or an uneven entry face. Finishing a hole to tight geometry, true center position, or internal threads requires dedicated secondary operations.

### 3.1 Boring vs. reaming: accuracy, alignment, and tooling

**Boring** enlarges an existing drilled or cored hole using a **single-point cutting tool** mounted on a rigid **boring bar** (on a lathe, horizontal boring mill, vertical boring mill, or precision jig borer). Because the single-point tool follows the rigid machine-tool spindle axis rather than the rough drilled wall, boring is the **only standard hole-finishing process that corrects a misaligned hole axis**, restoring concentricity, straightness, and true position to **IT7 to IT9** *(Groover Ch. 21; Krar Sec. 9)*.

The primary physical limitation of boring is **cantilever deflection** of the boring bar, which scales with $(L/D)^3$. Steel boring bars begin to chatter above an overhang ratio $L/D \approx 4$; deeper bores require stiffer **solid tungsten-carbide bars** (elastic modulus roughly $3\times$ steel, usable up to $L/D \approx 6$ to $7$) or internally damped boring bars *(Kalpakjian & Schmid Ch. 23)*.

**Reaming** passes a **multi-flute rotary tool** (a reamer) through a previously drilled or bored hole to remove a thin finishing stock of **$0.1$ to $0.4\text{ mm}$** on diameter. Because its multiple cutting edges are supported around the full circumference of the hole wall, a reamer **follows the existing hole centerline**: it brings diameter, roundness, and surface finish to **IT6 to IT7** (standard `H7` hole-basis fits, $R_a \approx 0.4$ to $1.6\ \mu\text{m}$), but it **cannot correct hole location or straightness** *(MDSP Ref. p. 62; Krar Sec. 9)*.

Key shop rules for reamers *(Krar Sec. 9; Chapman Pt. 2; Machinery's Handbook)*:
- **Left-hand spiral flutes:** Machine spiral-fluted reamers are normally ground with **left-hand spirals** (opposite to right-hand cutting rotation). A right-hand spiral acts like a screw and pulls ("corkscrews") the reamer into the hole, causing chatter and tearing; a left-hand spiral pushes chips forward and prevents self-feeding.
- **Speed and feed:** Run a reamer at roughly **$50\%$ to $65\%$ of the drilling cutting speed** (lower speed prevents chatter and built-up edge) and **$2\times$ to $3\times$ the drilling feed** (too fine a feed rubs and glazes the hole wall instead of shearing cleanly).
- **Withdrawal rule:** **Never reverse the spindle** when withdrawing a reamer. Turning a reamer backward wedges chips between the narrow land and the finished wall, which chips the cutting edges and scores the bore. Withdraw it while rotating forward (or pull straight out if stopped).
- **Reamer classes:** **Hand reamers** (long starting taper, square tang for a tap wrench), **chucking (machine) reamers** (fluted type cuts on chamfered nose and finishes with lands; **rose reamer** cuts only on its $45{}^\circ$ beveled end and removes heavier stock), **shell reamers** (interchangeable heads mounted on an arbor for large diameters), **adjustable/expansion reamers**, and **taper reamers** (for Morse taper sockets and taper pins).

> [!tip] Quick fact
> - **Boring vs. reaming:** **Boring** uses a single-point bar and corrects **hole axis position, alignment, and concentricity**. **Reaming** uses a multi-flute tool and corrects **diameter size, roundness, and surface finish** only.
> - **Spiral reamer hand:** Spiral-fluted reamers use **left-hand spirals** to prevent corkscrewing into the work.
> - **Reaming stock and speed:** Leave $0.1$ to $0.4\text{ mm}$ ($0.005$ to $0.015\text{ in}$) for machine reaming; cut at $\frac{1}{2}$ to $\frac{2}{3}$ of drilling speed and about $2\times$ drilling feed. Never turn a reamer backward.

### 3.2 Secondary hole operations: center drilling, counterboring, countersinking, spotfacing, and trepanning

![[dbr-03-hole-finishing-profiles-and-taps.webp|520]]
*Figure 3.1: Six standard secondary hole cross-sections (left) and chamfer length comparison for a standard three-tap set (right). Drawn from MDSP Ref. p. 62 and Krar Sec. 9.*

| Operation | Tool and geometry | Physical purpose | Standard angle / note |
|---|---|---|---|
| **Center drilling** | Short, rigid combined drill and countersink | Cuts a true starting dimple so a twist drill does not wander, or cuts a $60{}^\circ$ seat for a lathe center | $60{}^\circ$ included angle |
| **Counterboring** | Multi-flute **piloted counterbore** (pilot guides in existing hole) | Enlarges the top of a hole with a flat $90{}^\circ$ shoulder to a specified depth | Seats a **socket-head cap screw** or hex bolt flush below the surface |
| **Countersinking** | Conical multi-flute countersink | Cuts a beveled cone at the mouth of a hole | **$82{}^\circ$** (US flat-head screws), **$90{}^\circ$** (metric flat-head screws), **$60{}^\circ$** (lathe centers) |
| **Spotfacing** | Shallow counterbore or fly cutter | Squares and smooths a thin flat circular pad on a rough cast or forged surface around a hole | Provides a flat, square bearing seat for a nut, bolt head, or washer |
| **Trepanning** | Hollow rotary cutter with peripheral cutting teeth | Cuts an annular groove to produce a large-diameter hole, leaving a solid salvageable center core | Used for large holes ($> 50\text{ mm}$) where solid twist drilling wastes power and metal |

*(MDSP Ref. p. 62; Groover Ch. 21; Krar Sec. 9)*

### 3.3 Internal tapping and tap drill size

**Tapping** cuts internal screw threads inside a pre-drilled hole using a hardened, fluted threading tool called a **tap** *(MDSP Ref. p. 62; Krar Sec. 9)*. Standard hand taps come in a **three-tap set** (Figure 3.1, right):
- **Taper tap:** Chamfered over the first **8 to 10 threads**; aligns easily and starts the cut gradually.
- **Plug tap:** Chamfered over **3 to 5 threads**; standard general-purpose tap for through-holes and deep holes.
- **Bottoming tap:** Chamfered over only **1 to 1.5 threads**; follows a taper or plug tap to cut full-depth threads right to the bottom of a **blind hole**.

Taps are resharpened by grinding their **flutes** or chamfer relief, never by grinding the outside thread diameter.

Before tapping, the hole must be drilled to the **tap drill size (TDS)**. Cutting $100\%$ full theoretical thread depth generates extreme torque and breaks taps while adding almost no extra stripping strength; shop practice targets **$75\%$ thread engagement** *(Machinery's Handbook; Krar Sec. 9)*:

> [!info] Tap drill size (TDS) and tapping machining time
> **Metric $60{}^\circ$ threads** ($D$ = major diameter in mm, $p$ = pitch in mm; yields $\approx 77\%$ thread):
> $$\text{TDS}_{\text{metric}} \approx D - p$$
> **US Unified ($60{}^\circ$) threads** ($D$ in in, $\text{TPI}$ = threads per inch, $n_{\%}$ = desired percent thread, typically $75\%$):
> $$\text{TDS}_{\text{US}} = D - \frac{n_{\%}}{76.98 \times \text{TPI}} \qquad\text{(quick shop rule for 75\%: } \text{TDS}_{\text{US}} \approx D - \frac{1}{\text{TPI}}\text{)}$$
> **Tapping machining time (forward cutting stroke):** Because the tap advances by exactly one pitch $p$ per revolution ($f = p$, with $p = 25.4 / \text{TPI}$ in mm):
> $$t_{\text{tap}} = \frac{L}{p N}$$
> *(Machinery's Handbook; Groover Ch. 21)*

> [!example] Worked Example 2. Reaming Setup, Tap Drill Size, and Tapping Time
> **Problem.** (a) A $20.0\text{ mm}$ H7 through-hole is to be machine-reamed in a $40\text{ mm}$ thick mild-steel plate. The drilling speed for HSS in this steel is $30\text{ m/min}$ and drilling feed is $0.20\text{ mm/rev}$. Using a $0.30\text{ mm}$ reaming allowance, $60\%$ of drilling speed, $2\times$ drilling feed, and a $2.0\text{ mm}$ reamer chamfer approach, find the pre-drill diameter, reaming rpm, and reaming time in seconds. (b) Determine the tap drill size for an $\text{M16} \times 2.0$ metric thread and for a $3/4\text{-}10\text{ UNC}$ thread at $75\%$ engagement. (c) Compute the forward tapping time in seconds to tap the $\text{M16} \times 2.0$ hole to a depth of $32\text{ mm}$ at $120\text{ rpm}$. *(Board-style example based on Krar Sec. 9 and Machinery's Handbook)*
>
> **Basis.** Reamer speed $V_{\text{ream}} = 0.60\,V_{\text{drill}}$; reamer feed $f_{\text{ream}} = 2\,f_{\text{drill}}$; metric TDS rule $D - p$; US $75\%$ thread formula.
>
> **Step 1. Pre-drill size, reaming speed, and reaming time**
> $$D_{\text{pre}} = D_{\text{ream}} - \text{allowance} = 20.0 - 0.30 = 19.70\text{ mm}$$
> $$V_{\text{ream}} = 0.60(30\text{ m/min}) = 18.0\text{ m/min}, \qquad f_{\text{ream}} = 2(0.20\text{ mm/rev}) = 0.40\text{ mm/rev}$$
> $$N_{\text{ream}} = \frac{1000 V_{\text{ream}}}{\pi D_{\text{ream}}} = \frac{1000(18.0\text{ m/min})}{\pi(20.0\text{ mm})} = 286.48\text{ rpm}$$
> $$t_{\text{ream}} = \frac{L + A_{\text{ream}}}{f_{\text{ream}} N_{\text{ream}}} = \frac{40 + 2.0\text{ mm}}{(0.40\text{ mm/rev})(286.48\text{ rev/min})} = 0.3665\text{ min} = 21.99\text{ s}$$
>
> **Step 2. Metric and US tap drill sizes**
> $$\text{TDS}_{\text{M16}\times 2.0} = D - p = 16.0 - 2.0 = 14.0\text{ mm}$$
> $$\text{TDS}_{3/4\text{-}10\text{ UNC}} = 0.750 - \frac{75}{76.98 \times 10} = 0.750 - 0.0974 = 0.6526\text{ in} \approx \frac{21}{32}\text{ in}\ (0.6563\text{ in})$$
> *(Quick rule $D - 1/\text{TPI} = 0.750 - 0.100 = 0.650\text{ in}$, matching within $0.003\text{ in}$.)*
>
> **Step 3. Forward tapping time for $\text{M16} \times 2.0$**
> $$t_{\text{tap}} = \frac{L}{p N} = \frac{32\text{ mm}}{(2.0\text{ mm/rev})(120\text{ rev/min})} = 0.1333\text{ min} = 8.00\text{ s}$$
>
> > [!success] Answer
> > (a) Pre-drill $= \mathbf{19.70\text{ mm}}$, $N_{\text{ream}} = \mathbf{286\text{ rpm}}$, $t_{\text{ream}} = \mathbf{22.0\text{ s}}$; (b) $\text{M16}\times 2.0$: $\mathbf{14.0\text{ mm}}$, $3/4\text{-}10\text{ UNC}$: $\mathbf{0.653\text{ in}}$ ($\mathbf{21/32\text{ in}}$); (c) $t_{\text{tap}} = \mathbf{8.00\text{ s}}$.

## 4. Shaping, planing, and slotting

When a shop needs flat horizontal planes, dovetails, T-slots, or internal keyways using inexpensive single-point cutting tools instead of costly milling cutters, it uses reciprocating linear-motion machines: the **shaper**, **planer**, and **slotter**. All three cut metal in straight strokes only on the forward pass and lose time on an idle return pass *(Chapman Pt. 2; Krar Sec. 12)*.

### 4.1 Machine architecture and kinematics: shaper, planer, and slotter

A **horizontal shaper** holds a small-to-medium workpiece clamped on a box table while an overhead cast-iron **ram** reciprocates back and forth carrying a single-point tool head. Its five principal structural parts are the **base**, **column**, **ram**, **table** (mounted on a cross-rail), and **tool head / slide**. A **planer** flips the kinematics for massive castings (machine-tool beds, press frames) that are too heavy to sit on a cantilevered shaper table: the **worktable reciprocates** on long bed ways while one or more stationary tool heads on a bridge cross-rail index sideways. Planers are built as **double-housing planers** (maximum rigidity, limited work width between columns), **open-side planers** (single column allows oversized castings to overhang one side), or **divided-table planers** (**two separate tables** on one bed so the operator can set up a second casting while the first is being machined and reduce idle setup time). A **slotter** (vertical shaper) reciprocates its ram **vertically** over a circular worktable equipped with **three feeding movements** (longitudinal, transverse/cross, and rotary), making it ideal for internal keyways, splines, and curved vertical contours *(Chapman Pt. 2; Groover Ch. 21)*.

| Machine tool | Primary cutting motion ($V_c$) | Feed motion ($f$, $\text{mm/stroke}$) | Typical work and key features |
|---|---|---|---|
| **Horizontal shaper** | **Tool (ram)** reciprocates horizontally | **Workpiece (table)** feeds transversely at end of return stroke | Small-to-medium flat surfaces, grooves, dovetails, gear teeth (using a **form tool**) |
| **Planer** | **Workpiece (table)** reciprocates horizontally | **Tool head(s)** on cross-rail feed transversely at end of return stroke | Long, heavy flat surfaces (machine beds, ways); double-housing, open-side, or divided-table |
| **Slotter** | **Tool (ram)** reciprocates vertically | **Workpiece (table)** has longitudinal, cross, and rotary feeds | Internal keyways, internal splines, vertical slots, concave curves (using a **convex tool**) |

*(Chapman Pt. 2; Krar Sec. 12; Groover Ch. 21)*

Because cutting occurs only during the forward stroke, dragging the sharp tool edge backward across the freshly cut metal on the return stroke would chip the edge and mar the finish. Every shaper and planer tool head therefore mounts the toolpost on a hinged **clapper box** (Figure 4.1, right): during the forward cut, cutting force seats the clapper block solidly against its rigid backing; during the return stroke, light contact swings the block outward on its hinge pin so the tool lifts clear of the workpiece. **Cross-feed takes place strictly at the end of the return stroke** (never during the cut) so the tool indexes into fresh metal while clear of the work *(Chapman Pt. 2)*.

Shaper and planer single-point tools differ from standard lathe turning tools in three practical ways *(Chapman Pt. 2; Krar Sec. 12)*:
- **Less front and side clearance ($3{}^\circ$ to $5{}^\circ$):** Reciprocating cuts are intermittent impact cuts (the tool slams into the workpiece edge on every stroke), so smaller clearance angles leave a stronger wedge to resist shock.
- **Short tool overhang ($\le 15\text{ mm}$):** Extending a shaper tool bit too far out of its holder causes elastic springing and chatter; shop practice limits overhang to roughly $15\text{ mm}$ (or minimum needed to clear the work).
- **Gooseneck finishing tool:** For finishing cuts on tough steels, a **gooseneck (spring) tool** places the cutting edge slightly behind the vertical pivot axis so any sudden load flexes the edge *up and away* from the workpiece instead of digging deeper into it.

> [!tip] Quick fact
> - **Shaper vs. planer kinematics:** In a **shaper**, the **tool** reciprocates and the work feeds. In a **planer**, the **worktable** reciprocates and the tool feeds.
> - **Feed timing and units:** Cutting speed is in $\text{m/min}$ (or $\text{fpm}$); feed is in **$\text{mm/stroke}$** (or $\text{in/stroke}$) and occurs **at the end of the return stroke**. Automatic shaper feed is increased by moving the feed crankpin **away from the center** of the crank disc.
> - **Planer tool vs. lathe tool:** Planer tools have **less front and side clearance** ($3{}^\circ$ to $5{}^\circ$) and heavier shanks to absorb intermittent entry impact.
> - **Slotter table:** Has **three feeds** (longitudinal, cross, and rotary) and commonly uses a **Whitworth** or hydraulic quick-return drive.

### 4.2 Quick-return mechanisms and velocity ratio

On a mechanical shaper, a constant-speed electric motor drives a large **bull gear** carrying an adjustable crankpin (radius $r$) that slides inside a **slotted rocker arm** pivoted at fixed point $O_2$ below the bull gear center $O_4$ (center distance $C$). As shown in Figure 4.1 (left), the extreme left and right reversals of the ram occur when the rocker arm is tangent to the crankpin circle. Because the crankpin sweeps a **larger central angle $\alpha_c$** during the forward cutting stroke and a **smaller central angle $\alpha_r$** during the return stroke while turning at constant angular velocity, the return stroke finishes faster than the cutting stroke *(Chapman Pt. 2; Groover Ch. 21)*.

![[dbr-04-shaper-quick-return-and-clapper-box.webp|520]]
*Figure 4.1: Crank-and-slotted-lever quick-return kinematics showing bull-gear cutting angle $\alpha_c$ and return angle $\alpha_r$ (left), and clapper-box tool lifting action on the idle return stroke (right). Drawn from Chapman Pt. 2 and Groover Ch. 21.*

> [!info] Quick-return time ratio ($R_t$)
> From the right triangle formed by $O_2$, $O_4$, and the tangent point of the rocker arm:
> $$\cos\!\left(\frac{\alpha_r}{2}\right) = \frac{r}{C} \qquad\text{and}\qquad \alpha_c = 360{}^\circ - \alpha_r$$
> Because the bull gear rotates at constant rpm, the **cutting-to-return time ratio** $R_t$ equals both the angle ratio and the average **return-to-cutting velocity ratio**:
> $$R_t = \frac{t_c}{t_r} = \frac{\alpha_c}{\alpha_r} = \frac{360{}^\circ - \alpha_r}{\alpha_r} = \frac{V_r}{V_c}$$
> Standard shop shapers operate near a **$3:2$ cutting-to-return time ratio** ($R_t = 1.5$, so $V_r = 1.5\,V_c$). Increasing the crank radius $r$ lengthens the ram stroke $L_s$ and increases $R_t$.
>
> *(Chapman Pt. 2; Groover Ch. 21)*

In a crank-driven shaper, the ram velocity varies sinusoidally across the stroke (zero at both ends, maximum near mid-stroke). A **hydraulic-driven shaper** drives the ram with a hydraulic cylinder, delivering a **uniform (constant) cutting speed** across almost the entire stroke, smooth reversals without shock, and built-in overload protection via a pressure relief valve *(Krar Sec. 12; Chapman Pt. 2)*.

### 4.3 Shaping and planing machining time, MRR, and power

Let $L_s = L_{\text{work}} + a + o$ be the total ram or table stroke length (workpiece length plus approach and overtravel, typically $25$ to $50\text{ mm}$ total for shapers and $150$ to $300\text{ mm}$ for planers), $V_c$ the average cutting speed, $V_r = R_t V_c$ the average return speed, $W_{\text{eff}}$ the effective cross-feed width (work width plus side clearances), and $f$ the cross-feed per stroke *(Groover Ch. 21; MDSP Ref. p. 62)*:

$$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{L_s}{V_c}\left(1 + \frac{1}{R_t}\right) \qquad\text{and}\qquad N_s = \frac{1}{t_{\text{stroke}}}$$

$$n_{\text{strokes}} = \frac{W_{\text{eff}}}{f} \qquad\text{and}\qquad t_m = n_{\text{strokes}} \cdot t_{\text{stroke}} = \frac{W_{\text{eff}} L_s}{f V_c}\left(1 + \frac{V_c}{V_r}\right)$$

> [!note] Philippine board formula for planing time (*MDSP Ref. p. 62*)
> Some older US-unit board references write planing time in minutes with stroke $L$ in $\text{ft}$, width $W$ in $\text{in}$, feed $f$ in $\text{in/stroke}$, and speeds $V_c, V_r$ in $\text{fpm}$ as:
> $$T = \frac{W}{f}\left[ L\left(\frac{1}{V_c} + \frac{1}{V_r}\right) + 0.025 \right]$$
> where $0.025\text{ min/stroke}$ ($1.5\text{ s}$) is an empirical table-reversal deceleration/acceleration allowance for heavy mechanical planers.[^planer-rev] Use the clean kinematic formula $t_m = (W_{\text{eff}}/f)(L_s/V_c + L_s/V_r)$ unless a problem explicitly specifies a reversal allowance.

During the active cutting stroke, the **instantaneous (cutting-stroke) MRR** and peak cutting power $P_c$ (which sizes the drive motor) are:

$$\text{MRR}_c = V_c f d \qquad\text{and}\qquad P_c = u \cdot \text{MRR}_c \qquad\text{and}\qquad P_m = \frac{P_c}{\eta_m}$$

Note that the **cycle-averaged MRR** over a full double stroke is lower than $\text{MRR}_c$ by the cutting-time duty fraction $t_c / (t_c + t_r) = R_t / (1 + R_t)$ because no metal is removed during the return stroke.

> [!example] Worked Example 3. Shaper Quick-Return Ratio, Stroke Rate, Time, and Peak Power
> **Problem.** A horizontal crank shaper has a crank radius $r = 120\text{ mm}$ and a fixed pivot-to-bull-gear center distance $C = 300\text{ mm}$. It machines a gray cast-iron block $260\text{ mm}$ long and $180\text{ mm}$ wide. Total approach plus overtravel is $40\text{ mm}$, side clearance is $10\text{ mm}$ on each side, average cutting speed is $V_c = 18\text{ m/min}$, cross-feed is $f = 0.40\text{ mm/stroke}$, depth of cut is $d = 2.5\text{ mm}$, specific cutting energy is $u = 1.6\text{ W}\cdot\text{s/mm}^3$, and drive efficiency is $\eta_m = 0.80$. Find: (a) return angle $\alpha_r$, cutting angle $\alpha_c$, and time ratio $R_t$, (b) return speed $V_r$ and stroke rate $N_s$, (c) machining time for one pass, and (d) cutting-stroke MRR and required motor power. *(Board-style example based on Chapman Pt. 2 and Groover Ch. 21)*
>
> **Basis.** $L_s = 260 + 40 = 300\text{ mm} = 0.300\text{ m}$; $W_{\text{eff}} = 180 + 2(10) = 200\text{ mm}$; steady cutting-stroke power governs motor size.
>
> **Step 1. Quick-return angles and time ratio**
> $$\cos\!\left(\frac{\alpha_r}{2}\right) = \frac{r}{C} = \frac{120\text{ mm}}{300\text{ mm}} = 0.400 \implies \frac{\alpha_r}{2} = 66.42{}^\circ \implies \alpha_r = 132.84{}^\circ$$
> $$\alpha_c = 360{}^\circ - 132.84{}^\circ = 227.16{}^\circ$$
> $$R_t = \frac{\alpha_c}{\alpha_r} = \frac{227.16{}^\circ}{132.84{}^\circ} = 1.710$$
>
> **Step 2. Return speed, time per double stroke, and stroke rate**
> $$V_r = R_t V_c = (1.710)(18\text{ m/min}) = 30.78\text{ m/min}$$
> $$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{0.300\text{ m}}{18\text{ m/min}} + \frac{0.300\text{ m}}{30.78\text{ m/min}} = 0.01667 + 0.00975 = 0.02641\text{ min/stroke}$$
> $$N_s = \frac{1}{t_{\text{stroke}}} = \frac{1}{0.02641\text{ min/stroke}} = 37.86\text{ strokes/min}$$
>
> **Step 3. Number of strokes and one-pass machining time**
> $$n_{\text{strokes}} = \frac{W_{\text{eff}}}{f} = \frac{200\text{ mm}}{0.40\text{ mm/stroke}} = 500\text{ strokes}$$
> $$t_m = (500\text{ strokes})(0.02641\text{ min/stroke}) = 13.21\text{ min}$$
>
> **Step 4. Cutting-stroke MRR and motor power**
> Convert $V_c = 18\text{ m/min} = 18\,000 / 60 = 300\text{ mm/s}$.
> $$\text{MRR}_c = V_c f d = (300\text{ mm/s})(0.40\text{ mm})(2.5\text{ mm}) = 300.0\text{ mm}^3/\text{s}$$
> $$P_c = u \cdot \text{MRR}_c = (1.6\text{ W}\cdot\text{s/mm}^3)(300.0\text{ mm}^3/\text{s}) = 480\text{ W}$$
> $$P_m = \frac{P_c}{\eta_m} = \frac{480\text{ W}}{0.80} = 600\text{ W} = 0.600\text{ kW}$$
>
> > [!success] Answer
> > (a) $\alpha_r = \mathbf{132.8{}^\circ}$, $\alpha_c = \mathbf{227.2{}^\circ}$, $R_t = \mathbf{1.71}$; (b) $V_r = \mathbf{30.8\text{ m/min}}$, $N_s = \mathbf{37.9\text{ strokes/min}}$; (c) $t_m = \mathbf{13.2\text{ min}}$; (d) $\text{MRR}_c = \mathbf{300\text{ mm}^3/\text{s}}$, $P_m = \mathbf{0.60\text{ kW}}$.

> [!example] Worked Example 4. Double-Housing Planer Time in US Customary Units
> **Problem.** A cast-iron machine bed $4.5\text{ ft}$ long and $24\text{ in}$ wide is planed on a double-housing planer using a single tool head. Approach plus overtravel is $0.5\text{ ft}$, side clearance is $1\text{ in}$ on each side, cutting speed is $V_c = 40\text{ fpm}$, return speed is $V_r = 80\text{ fpm}$, and cross-feed is $f = 1/16\text{ in/stroke}$ ($0.0625\text{ in/stroke}$). Calculate the machining time for one pass and for two passes (rough and finish), neglecting reversal pause. *(Board-style example based on MDSP Ref. p. 62 and Machinery's Handbook)*
>
> **Basis.** $L_s = 4.5 + 0.5 = 5.0\text{ ft}$; $W_{\text{eff}} = 24 + 2(1) = 26\text{ in}$; $V_c$ and $V_r$ in $\text{ft/min}$ match $L_s$ in $\text{ft}$, while $W_{\text{eff}}$ and $f$ are both in $\text{in}$.
>
> **Step 1. Time per double stroke**
> $$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{5.0\text{ ft}}{40\text{ ft/min}} + \frac{5.0\text{ ft}}{80\text{ ft/min}} = 0.1250 + 0.0625 = 0.1875\text{ min/stroke}$$
>
> **Step 2. Number of strokes per pass**
> $$n_{\text{strokes}} = \frac{W_{\text{eff}}}{f} = \frac{26\text{ in}}{0.0625\text{ in/stroke}} = 416\text{ strokes}$$
>
> **Step 3. One-pass and two-pass machining time**
> $$t_{1\text{ pass}} = (416\text{ strokes})(0.1875\text{ min/stroke}) = 78.00\text{ min}$$
> $$t_{2\text{ passes}} = 2 \times 78.00\text{ min} = 156.0\text{ min} = 2.60\text{ h}$$
>
> > [!success] Answer
> > One-pass time $= \mathbf{78.0\text{ min}}$; two-pass time $= \mathbf{156.0\text{ min}}$ ($\mathbf{2.60\text{ h}}$).

## 5. Broaching and power sawing

When a factory must cut thousands of identical internal keyways, involute splines, square holes, or complex external profiles in seconds per part, single-point slotting or shaping is far too slow. **Broaching** encodes the entire sequence of roughing, semi-finishing, and finishing cuts into the physical shape of one multi-tooth bar so the part is completed in a **single linear stroke** *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*.

### 5.1 Broach anatomy, tooth progression, and broaching machines

A **broach** is a hardened HSS or carbide-tipped steel bar lined with rows of progressively taller cutting teeth (Figure 5.1, left). Because each tooth stands slightly higher than the tooth ahead of it by the **rise per tooth** ($\text{RPT}$, or uncut chip thickness $t_c$), the feed is built directly into the tool geometry. No separate cross-feed mechanism is needed on the machine *(Groover Ch. 21; Chapman Pt. 2)*.

![[dbr-05-broach-tooth-geometry-and-saw-set.webp|520]]
*Figure 5.1: Progressive tooth geometry of a pull broach showing roughing, semi-finishing, and finishing zones (left), and the 2-to-3 tooth pitch rule for power sawing thin versus thick sections (right). Drawn from Groover Ch. 21 and Krar Sec. 8.*

A standard internal pull broach consists of six sequential sections along its length *(Chapman Pt. 2; Kalpakjian & Schmid Ch. 24)*:
1. **Pull end (shank):** Locks into the hydraulic puller head of the broaching machine.
2. **Front pilot:** Smooth cylinder matching the pre-drilled starting hole; aligns the broach before the first tooth engages the workpiece.
3. **Roughing teeth:** Take the largest rise per tooth (typically $0.05$ to $0.15\text{ mm/tooth}$ in steel, larger in cast iron/brass) to strip out bulk metal. Often notched with staggered **chip-breaker grooves** so wide ribbons break into narrow, manageable chips.
4. **Semi-finishing teeth:** Smaller rise per tooth ($0.02$ to $0.05\text{ mm/tooth}$) to smooth out roughing marks.
5. **Finishing (sizing) teeth:** Typically $3$ to $6$ teeth of **identical height** ($\text{RPT} = 0$) that burnish and size the final profile to **IT6 to IT8** ($R_a \approx 0.8$ to $3.2\ \mu\text{m}$). As the front finishing teeth wear, the trailing identical teeth preserve exact part size.
6. **Rear pilot / follower rest:** Supports the trailing end of the broach as the last finishing teeth exit the workpiece so the tool does not drop and gouge the bore.

**Pull broaching** loads the long, slender bar in **tension**. Because tension avoids column buckling, pull broaches can be long and take deep total cuts. **Push broaching** puts the bar in **compression**, so push broaches must be short and stubby (commonly used on an arbor press or vertical hydraulic press for shallow keyways). **Surface (external) broaching** passes flat or contoured broaches across external faces such as automotive connecting-rod caps and engine-block bearing saddles. Because a custom broach is expensive to manufacture and grind, broaching is economical primarily for **medium-to-high production volumes** *(Groover Ch. 21)*.

> [!tip] Quick fact
> - **Single-pass finish:** A broach completes roughing, semi-finishing, and finishing in **one single linear stroke** to **IT6 to IT8** accuracy.
> - **Pull vs. push broach:** **Pull broaches** work in tension (no buckling, longer length, deeper cuts); **push broaches** work in compression (short, stubby, lighter cuts).
> - **Finishing teeth:** Have **zero rise per tooth** (all equal height) to size the final hole and maintain accuracy as leading teeth wear.
> - **Chip gullet:** The curved space between adjacent teeth must be large enough to hold the entire curled chip for the full workpiece length $L_w$; if chips pack the gullet, the broach jams and snaps.

### 5.2 Broaching force, stroke length, power, and cycle time

To prevent the broach from chattering or losing alignment inside the workpiece, **at least 2 to 3 teeth must stay engaged simultaneously** across the workpiece length $L_w$, yet the pitch $p$ must stay large enough to provide an adequate chip gullet and limit peak pulling force. Standard empirical pitch guidelines are *(Kalpakjian & Schmid Ch. 24; Machinery's Handbook)*:

> [!info] Broaching pitch, tooth count, force, power, and cycle time
> **Empirical tooth pitch** ($L_w$ = length of cut along the workpiece):
> $$p \approx 1.75\sqrt{L_w} \quad\text{(mm, with } L_w \text{ in mm)} \qquad\text{or}\qquad p \approx 0.35\sqrt{L_w} \quad\text{(in, with } L_w \text{ in in)}$$
> **Simultaneously engaged teeth:**
> $$n_e = \frac{L_w}{p} \qquad\text{(use } n_{e,\max} = \lceil L_w / p \rceil \text{ for peak pulling force)}$$
> **Number of roughing teeth** (total roughing depth $H_{\text{rough}}$, rise per tooth $t_c = \text{RPT}$):
> $$n_{\text{rough}} = \left\lceil \frac{H_{\text{rough}}}{t_c} \right\rceil$$
> **Peak broaching force and power** ($w$ = width of cut, $u$ = specific cutting energy in $\text{N/mm}^2 = \text{J/mm}^3$, $V_b$ = broaching speed):
> $$F_{\max} = n_{e,\max}\, w\, t_c\, u \qquad\text{and}\qquad P_b = F_{\max} V_b$$
> **Cutting stroke time** (stroke length $L_{\text{stroke}} = L_{\text{toothed}} + L_w$):
> $$t_b = \frac{L_{\text{stroke}}}{V_b}$$
> *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*

> [!example] Worked Example 5. Internal Keyway Broaching: Pitch, Teeth, Force, Power, and Time
> **Problem.** An internal keyway $w = 10\text{ mm}$ wide and $H = 4.50\text{ mm}$ deep is pull-broached through a steel gear hub of length $L_w = 60\text{ mm}$. Roughing teeth take a rise per tooth of $t_c = 0.075\text{ mm/tooth}$, followed by $2$ semi-finishing teeth at $0.025\text{ mm/tooth}$ each and $4$ finishing teeth at zero rise. Take specific cutting energy $u = 2.8\text{ J/mm}^3$ ($2800\text{ N/mm}^2$) and broaching speed $V_b = 6.0\text{ m/min}$. Determine: (a) empirical tooth pitch $p$ (round up to the nearest millimeter) and maximum engaged teeth $n_{e,\max}$, (b) total number of teeth on the broach, (c) peak pulling force $F_{\max}$ and cutting power $P_b$, and (d) active cutting time $t_b$. *(Board-style example based on Groover Ch. 21 and Kalpakjian & Schmid Ch. 24)*
>
> **Basis.** $u = 2.8\text{ J/mm}^3 = 2800\text{ N/mm}^2$; peak force occurs when $n_{e,\max}$ roughing teeth engage simultaneously; active stroke length $L_{\text{stroke}} = n_{\text{total}} p + L_w$.
>
> **Step 1. Tooth pitch and simultaneously engaged teeth**
> $$p_{\text{calc}} = 1.75\sqrt{L_w} = 1.75\sqrt{60} = 13.56\text{ mm} \implies \text{select } p = 14.0\text{ mm}$$
> $$n_{e,\text{avg}} = \frac{L_w}{p} = \frac{60\text{ mm}}{14.0\text{ mm}} = 4.29 \implies n_{e,\max} = 5\text{ teeth}$$
> *(Exceeds the 2-to-3 minimum tooth engagement rule for smooth cutting.)*
>
> **Step 2. Roughing, semi-finishing, finishing, and total teeth**
> $$H_{\text{semi}} = (2\text{ teeth})(0.025\text{ mm/tooth}) = 0.05\text{ mm}$$
> $$H_{\text{rough}} = 4.50 - 0.05 = 4.45\text{ mm}$$
> $$n_{\text{rough}} = \left\lceil \frac{4.45\text{ mm}}{0.075\text{ mm/tooth}} \right\rceil = \lceil 59.33 \rceil = 60\text{ teeth}$$
> $$n_{\text{total}} = 60 + 2 + 4 = 66\text{ teeth}$$
>
> **Step 3. Peak broaching force and cutting power**
> $$F_{\text{tooth}} = w\, t_c\, u = (10\text{ mm})(0.075\text{ mm})(2800\text{ N/mm}^2) = 2100\text{ N}$$
> $$F_{\max} = n_{e,\max}\, F_{\text{tooth}} = (5)(2100\text{ N}) = 10\,500\text{ N} = 10.50\text{ kN}$$
> Convert $V_b = 6.0\text{ m/min} = 0.10\text{ m/s}$:
> $$P_b = F_{\max} V_b = (10.50\text{ kN})(0.10\text{ m/s}) = 1.05\text{ kW}$$
>
> **Step 4. Toothed length, stroke length, and cutting time**
> $$L_{\text{toothed}} = n_{\text{total}}\, p = (66)(14.0\text{ mm}) = 924\text{ mm}$$
> $$L_{\text{stroke}} = L_{\text{toothed}} + L_w = 924 + 60 = 984\text{ mm} = 0.984\text{ m}$$
> $$t_b = \frac{L_{\text{stroke}}}{V_b} = \frac{0.984\text{ m}}{0.10\text{ m/s}} = 9.84\text{ s}$$
>
> > [!success] Answer
> > (a) $p = \mathbf{14.0\text{ mm}}$, $n_{e,\max} = \mathbf{5\text{ teeth}}$; (b) $n_{\text{total}} = \mathbf{66\text{ teeth}}$; (c) $F_{\max} = \mathbf{10.5\text{ kN}}$, $P_b = \mathbf{1.05\text{ kW}}$; (d) $t_b = \mathbf{9.84\text{ s}}$.

### 5.3 Power sawing: hacksaw, bandsaw, and circular cold saw

**Power sawing** cuts raw bar stock to length and parts rough contours using a narrow multi-tooth blade that produces a thin slot called the **kerf** *(Krar Sec. 8; Groover Ch. 21)*:
- **Power hacksaw:** Reciprocating straight blade that cuts on the forward stroke and lifts slightly on the return stroke (like a miniature shaper). Low cost and rigid, but slower due to the idle return stroke.
- **Horizontal and vertical bandsaw:** Continuous flexible steel loop blade running over two or more drive wheels. Cuts continuously with no idle stroke and leaves the **narrowest kerf** (least wasted metal). Horizontal bandsaws cut bar stock to length; vertical contour bandsaws cut curved profiles and internal cutouts (by welding the blade loop through a drilled starter hole).
- **Circular cold saw:** Rigid toothed disc rotating at low speed with flood coolant; delivers fast, square, smooth cutoff faces on solid bars and structural sections, with a wider kerf than a bandsaw.

To keep the blade from binding inside the slot, saw teeth are bent slightly outward left and right (**blade set**) so the kerf is wider than the blade backing. Common set patterns are **alternate set** (every other tooth bent opposite, for soft metals), **raker set** (left, right, straight raker tooth to clear chips, for general steel), and **wavy set** (groups of fine teeth waved side to side, for thin sheet and tubing).

> [!tip] Quick fact
> - **Saw tooth pitch rule:** Always keep **at least 2 to 3 teeth** in contact with the workpiece cross-section at all times (Figure 5.1, right). If a tooth straddles a thin tube wall, it catches and strips the blade.
> - **Blade TPI selection:** Use coarse **4 to 6 TPI** for thick, soft solid stock (large gullets for chips); **10 to 14 TPI** for general medium steel; and fine **18 to 32 TPI** for thin-walled tubing and sheet metal *(Krar Sec. 8)*.

## 6. Process selection, tolerances, and machine-shop comparison

Selecting among hole-making and linear-cutting processes depends on geometry, axis accuracy, surface roughness, and batch size. Figure 6.1 and the table below summarize typical shop capabilities *(Groover Ch. 21; Kalpakjian & Schmid Ch. 23-24; Machinery's Handbook)*.

![[dbr-06-process-tolerance-and-mrr-comparison.webp|520]]
*Figure 6.1: Achievable ISO tolerance grade ranges (left, lower grade = tighter tolerance) and typical surface roughness $R_a$ ranges (right) across drilling, shaping, planing, slotting, boring, broaching, and reaming. Compiled from Groover Ch. 21 and Kalpakjian & Schmid Ch. 23-24.*

| Process | Tooling type | Primary motion | Typical ISO tolerance | Typical $R_a$ ($\mu\text{m}$) | Best shop role |
|---|---|---|---|---|---|
| **Drilling** | Two-flute twist drill | Tool rotates and feeds axially | IT10 to IT13 | $1.6$ to $6.3$ | Fast hole origination in solid stock |
| **Boring** | Single-point boring bar | Tool or work rotates; axial feed | IT7 to IT9 | $0.8$ to $3.2$ | Enlarging holes and **correcting axis alignment** |
| **Reaming** | Multi-flute reamer | Tool rotates and feeds axially | IT6 to IT7 | $0.4$ to $1.6$ | Sizing and smoothing holes to `H7` precision |
| **Shaping** | Single-point shaper tool | Tool (ram) reciprocates horizontally | IT8 to IT11 | $1.6$ to $12.5$ | Small/medium flat faces, grooves, dovetails (low volume) |
| **Planing** | Single-point planer tool | Worktable reciprocates horizontally | IT8 to IT11 | $1.6$ to $12.5$ | Large, long castings and machine beds |
| **Slotting** | Single-point slotter tool | Tool (ram) reciprocates vertically | IT9 to IT11 | $3.2$ to $12.5$ | Low-volume internal keyways, splines, vertical slots |
| **Broaching** | Progressive multi-tooth bar | Single linear pull or push pass | IT6 to IT8 | $0.8$ to $3.2$ | High-volume internal keyways, splines, and contours |

## 7. Self-checks

> [!question]- 1. A $16\text{ mm}$ diameter twist drill ($118{}^\circ$ point) drills through a $30\text{ mm}$ steel plate at $V = 25\text{ m/min}$ and $f = 0.20\text{ mm/rev}$. What is the drilling time in seconds, and why must the cone approach $A$ be added?
> > [!success]- Answer
> > $N = 1000(25)/(\pi \times 16) = 497.4\text{ rpm}$, $A = 16/(2\tan 59{}^\circ) = 4.81\text{ mm}$, so $L_{\text{eff}} = 30 + 4.81 = 34.81\text{ mm}$ and $t_m = 34.81 / (0.20 \times 497.4) = 0.350\text{ min} = \mathbf{21.0\text{ s}}$. The allowance $A$ must be added because the full cylindrical diameter $D$ does not exit the bottom of the plate until the conical tip clears the back face by distance $A$.

> [!question]- 2. A drilled hole is $0.5\text{ mm}$ off its blueprint centerline. Can a machine reamer bring the hole back to true position? Explain.
> > [!success]- Answer
> > **No.** A multi-flute reamer is guided by the existing hole walls and follows the crooked or offset centerline; it improves diameter size, roundness, and surface finish only. To correct axis position and concentricity, the hole must first be **bored** with a rigid single-point boring bar aligned to the machine spindle, then reamed to final size.

> [!question]- 3. Why are spiral-fluted machine reamers ground with left-hand spirals, and what happens if you reverse the spindle to withdraw a reamer?
> > [!success]- Answer
> > Left-hand spiral flutes oppose the right-hand cutting rotation so the reamer cannot screw ("corkscrew") itself into the hole and chatter. Reversing the spindle during withdrawal wedges chips between the narrow land and the bore wall; this chips the cutting edges and scores the finished hole.

> [!question]- 4. Why does a twist drill's web thicken toward the shank, and what machining problem develops after repeated resharpening if web thinning is skipped?
> > [!success]- Answer
> > The web thickens toward the shank to increase torsional and bending stiffness against buckling. As resharpening grinds the point back into the thicker web, the chisel edge widens; because the chisel edge extrudes metal with a large negative rake angle, axial thrust force spikes sharply, causing overheating, wandering, or drill breakage unless web thinning is performed.

> [!question]- 5. A crank-and-slotted-lever shaper has crank radius $r = 100\text{ mm}$ and center distance $C = 200\text{ mm}$. Compute its cutting-to-return time ratio $R_t$.
> > [!success]- Answer
> > $\cos(\alpha_r / 2) = r / C = 100 / 200 = 0.50 \implies \alpha_r / 2 = 60{}^\circ \implies \alpha_r = 120{}^\circ$. Then $\alpha_c = 360{}^\circ - 120{}^\circ = 240{}^\circ$, so $R_t = \alpha_c / \alpha_r = 240{}^\circ / 120{}^\circ = \mathbf{2.0}$ (a $2:1$ cutting-to-return time ratio, meaning $V_r = 2\,V_c$).

> [!question]- 6. What mechanical function does the clapper box perform on a shaper or planer, and when during the cycle does cross-feed occur?
> > [!success]- Answer
> > The hinged **clapper box** locks rigidly against its backing during the forward cutting stroke and pivots outward on the return stroke so the tool edge lifts clear of the workpiece without dragging or chipping. Cross-feed indexes strictly **at the end of the return stroke** while the tool is clear of the metal.

> [!question]- 7. Why are pull broaches preferred over push broaches for long internal cuts, and what happens if a power hacksaw blade with 6 TPI is used to cut $1.5\text{ mm}$ thick steel tubing?
> > [!success]- Answer
> > A pull broach loads the slender bar in **tension**, eliminating column buckling and permitting longer broaches with deeper total removal; a push broach is loaded in compression and must stay short. Using a coarse 6 TPI blade (tooth pitch $4.2\text{ mm}$) on a $1.5\text{ mm}$ tube wall violates the 2-to-3 engaged teeth rule: the wall falls between adjacent teeth and strips them off the blade.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Drilling Time, Cone Approach, MRR, and Spindle Torque
- **Spot it:** Given drill diameter $D$, plate thickness or hole depth $L$, cutting speed $V$, feed $f$, and optionally point angle $\theta$ and specific energy $u$.
- **3-Minute Steps:**
  1. Compute $N = 1000V/(\pi D)$ (SI) or $12V/(\pi D)$ (US).
  2. Check **through-hole vs. blind hole**: for through-hole add $A = D/[2\tan(\theta/2)]$ ($0.30\,D$ for $118{}^\circ$); for blind hole to shoulder use $L_{\text{eff}} = L$.
  3. Compute $t_m = L_{\text{eff}}/(fN)$ (convert min to s by $\times 60$ if asked).
  4. If power/torque asked: $\text{MRR} = \frac{\pi D^2}{4} f N$ (convert $\text{mm}^3/\text{min} \to \text{mm}^3/\text{s}$ by $\div 60$), $P_c = u \cdot \text{MRR}$, $P_m = P_c/\eta_m$, and $T = 60 P_c/(2\pi N)$.
- **Traps & conventions:** Forgetting to add $A$ on through-holes; adding $A$ on blind holes measured to the shoulder; mixing $\text{m/min}$ with $\text{mm}$ without the $1000$ factor.
- **Sanity check:** For $D = 20$ to $25\text{ mm}$ in mild steel with HSS, $N \approx 350$ to $500\text{ rpm}$, $A \approx 6$ to $7.5\text{ mm}$, and $t_m$ for a $25$ to $40\text{ mm}$ plate is $15$ to $35\text{ s}$.

### Pattern 2: Reaming Speed/Feed, Tap Drill Size, and Tapping Time
- **Spot it:** Given nominal thread size ($\text{M}D \times p$ or $D\text{-TPI}$), tapping rpm $N$, depth $L$, or reaming setup from a base drilling speed.
- **3-Minute Steps:**
  1. For metric TDS: $\text{TDS} = D - p$. For US $75\%$ thread: $\text{TDS} = D - 75/(76.98 \times \text{TPI})$ (or quick $D - 1/\text{TPI}$).
  2. For tapping time: convert TPI to pitch ($p = 1/\text{TPI}$ in in, or $25.4/\text{TPI}$ in mm) and compute $t_{\text{tap}} = L/(p N)$.
  3. For reaming: $V_{\text{ream}} \approx 0.5\text{ to }0.65\,V_{\text{drill}}$, $f_{\text{ream}} \approx 2\,f_{\text{drill}}$, allowance $0.1$ to $0.4\text{ mm}$.
- **Traps & conventions:** Using $N = 1000V/(\pi D)$ with the tap's pitch instead of $D$, or plugging TPI directly into $L/(pN)$ instead of $1/\text{TPI}$.
- **Sanity check:** Tap drill diameter is always smaller than nominal major diameter $D$ by roughly one pitch ($p$ or $1/\text{TPI}$).

### Pattern 3: Shaper / Planer Quick-Return Ratio and Machining Time
- **Spot it:** Given stroke length $L_s$ (or work length plus approach/overtravel), width $W$, cross-feed $f$ ($\text{mm/stroke}$ or $\text{in/stroke}$), cutting speed $V_c$, and either return speed $V_r$, ratio $R_t$, or crank geometry ($r, C$).
- **3-Minute Steps:**
  1. If $r$ and $C$ are given: $\alpha_r = 2\arccos(r/C)$, $\alpha_c = 360{}^\circ - \alpha_r$, $R_t = \alpha_c/\alpha_r$, $V_r = R_t V_c$.
  2. Compute $t_{\text{stroke}} = L_s/V_c + L_s/V_r$ (ensure $L_s$ and $V_c, V_r$ share the same length unit: $\text{m}$ with $\text{m/min}$, or $\text{ft}$ with $\text{fpm}$).
  3. Compute $n_{\text{strokes}} = W_{\text{eff}}/f$ (both in $\text{mm}$ or both in $\text{in}$).
  4. Multiply $t_m = n_{\text{strokes}} \cdot t_{\text{stroke}}$ (and $\times$ number of passes if multi-pass).
- **Traps & conventions:** Mixing $L_s$ in $\text{mm}$ with $V_c$ in $\text{m/min}$ (off by $1000\times$); inverting $3:2$ cutting-to-return time ratio (return is *faster*, so $V_r > V_c$ and $t_r < t_c$).
- **Sanity check:** Shaper stroke rate $N_s = 1/t_{\text{stroke}}$ is typically $20$ to $60\text{ strokes/min}$; heavy planers run $4$ to $15\text{ strokes/min}$.

### Pattern 4: Broaching Teeth, Pitch, Force, and Cycle Time
- **Spot it:** Given workpiece length $L_w$, cut width $w$, total depth $H$, rise per tooth $t_c$, specific cutting energy $u$, and broaching speed $V_b$.
- **3-Minute Steps:**
  1. Pitch $p \approx 1.75\sqrt{L_w}$ (mm); engaged teeth $n_{e,\max} = \lceil L_w / p \rceil$ (verify $\ge 2$ to $3$).
  2. Roughing teeth $n_{\text{rough}} = \lceil H_{\text{rough}}/t_c \rceil$; add semi-finishing and finishing teeth for $n_{\text{total}}$.
  3. Peak force $F_{\max} = n_{e,\max}\, w\, t_c\, u$; power $P_b = F_{\max} V_b$ (with $V_b$ in $\text{m/s}$).
  4. Cycle time $t_b = (n_{\text{total}} p + L_w) / V_b$.
- **Traps & conventions:** Computing force for only 1 tooth instead of $n_{e,\max}$ simultaneously engaged teeth; forgetting $L_w$ in the total stroke length.
- **Sanity check:** A steel keyway broach pulls $5$ to $30\text{ kN}$ at $3$ to $10\text{ m/min}$ and finishes the cut in $5$ to $20\text{ s}$.

## Appendix A. Formula sheet

| Group | Quantity | Formula | Units / Notes |
|---|---|---|---|
| **Drilling** | Spindle rpm | $N = \dfrac{1000 V}{\pi D}$ (SI) ; $\dfrac{12 V}{\pi D}$ (US) | $V$: $\text{m/min}$ ($\text{fpm}$), $D$: $\text{mm}$ ($\text{in}$) |
| | Cone approach allowance | $A = \dfrac{D}{2\tan(\theta/2)}$ | $\theta = 118{}^\circ \implies A \approx 0.30\,D$ |
| | Through-hole / blind time | $t_m = \dfrac{L + A}{f N}$ (through) ; $\dfrac{L}{f N}$ (blind to shoulder) | $f$: $\text{mm/rev}$, $t_m$: $\text{min}$ |
| | Drilling MRR | $\text{MRR} = \dfrac{\pi D^2}{4} f N$ | $\text{mm}^3/\text{min}$ ($\div 60 \to \text{mm}^3/\text{s}$) |
| | Cutting power & torque | $P_c = u \cdot \text{MRR}$ ; $T = \dfrac{60 P_c}{2\pi N}$ ; $P_m = \dfrac{P_c}{\eta_m}$ | $P_c$: $\text{W}$, $T$: $\text{N}\cdot\text{m}$ |
| **Tapping** | Metric tap drill size | $\text{TDS} \approx D - p$ | $D, p$: $\text{mm}$ ($\approx 77\%$ thread) |
| | US tap drill size | $\text{TDS} = D - \dfrac{n_{\%}}{76.98 \times \text{TPI}} \approx D - \dfrac{1}{\text{TPI}}$ | $D$: $\text{in}$, $n_{\%} = 75$ |
| | Tapping time | $t_{\text{tap}} = \dfrac{L}{p N}$ | $p = 25.4 / \text{TPI}$ (mm) |
| **Shaping & Planing** | Quick-return angle & ratio | $\cos\!\left(\dfrac{\alpha_r}{2}\right) = \dfrac{r}{C}$ ; $R_t = \dfrac{\alpha_c}{\alpha_r} = \dfrac{V_r}{V_c}$ | $\alpha_c = 360{}^\circ - \alpha_r$; std. $3:2$ |
| | Time per double stroke | $t_{\text{stroke}} = \dfrac{L_s}{V_c} + \dfrac{L_s}{V_r} = \dfrac{L_s}{V_c}\left(1 + \dfrac{1}{R_t}\right)$ | $L_s = L + a + o$, $N_s = 1/t_{\text{stroke}}$ |
| | Pass machining time | $t_m = \left(\dfrac{W_{\text{eff}}}{f}\right) t_{\text{stroke}}$ | $W_{\text{eff}}, f$ in same length unit |
| | Cutting-stroke MRR | $\text{MRR}_c = V_c f d$ | Peak power $P_c = u \cdot \text{MRR}_c$ |
| **Broaching** | Empirical tooth pitch | $p \approx 1.75\sqrt{L_w}$ (mm) ; $0.35\sqrt{L_w}$ (in) | Keep $n_e = L_w/p \ge 2$ to $3$ |
| | Peak force & power | $F_{\max} = n_{e,\max}\, w\, t_c\, u$ ; $P_b = F_{\max} V_b$ | $n_{e,\max} = \lceil L_w / p \rceil$ |
| | Broaching stroke time | $t_b = \dfrac{n_{\text{total}}\, p + L_w}{V_b}$ | Single linear stroke |

## Appendix B. Board traps

1. **Adding cone approach $A$ to a blind hole:** If blind-hole depth $L$ is specified to the full-diameter cylindrical shoulder, $L_{\text{eff}} = L$ with no extra $A$. Add $A = D/[2\tan(\theta/2)]$ only for through-holes (or when depth is measured to the drill tip).
2. **Thinking a reamer fixes hole position:** A reamer follows the existing hole axis and corrects only diameter, roundness, and finish. Only **boring** (single-point bar) corrects a misaligned centerline.
3. **Right-hand vs. left-hand spiral reamer:** Machine spiral-fluted reamers use **left-hand spirals** to prevent corkscrewing into the work, even though they rotate right-handed (clockwise).
4. **Reversing a reamer on withdrawal:** Turning a reamer backward traps chips under the land, which chips the tool and scores the bore. Always withdraw rotating forward.
5. **Fixed rpm with larger drill diameter:** Because $V = \pi D N / 1000$, keeping $N$ fixed while increasing $D$ **increases** cutting speed $V$ and burns the outer corners of the lips first.
6. **Unequal drill lips:** Unequal lip lengths or lip angles do not make a smaller hole; they force the drill to run eccentrically and cut an **oversize hole**.
7. **Confusing shaper and planer kinematics:** On a **shaper**, the tool (ram) reciprocates and the table feeds; on a **planer**, the workpiece (table) reciprocates and the tool head feeds.
8. **Inverting the $3:2$ quick-return ratio:** The cutting stroke is slower and takes *more* time ($t_c : t_r = 3:2$), so return speed is *higher* ($V_r = 1.5\,V_c$).
9. **Wrong cross-feed timing on shapers and planers:** Cross-feed occurs **at the end of the return stroke**, never during the cutting stroke or the start of the return stroke.
10. **Planer tool vs. lathe tool clearance:** Planer and shaper tools have **less front and side clearance** ($3{}^\circ$ to $5{}^\circ$) than lathe tools to withstand intermittent entry impact.
11. **Single-tooth broaching force:** Peak broaching force is the sum of forces across **all simultaneously engaged teeth** $n_{e,\max} = \lceil L_w / p \rceil$.
12. **Coarse saw blade on thin tubing:** Fewer than 2 to 3 teeth in contact lets the thin wall fall between teeth and strip the blade; use fine **18 to 32 TPI** for thin tubing and sheet.

## Appendix C. Source index and figure specifications

### Source Index

| Source | Sections / pages used | Mapped pack sections |
|---|---|---|
| Groover, *Fundamentals of Modern Manufacturing*, 7th ed., Ch. 21 | Drilling, boring, reaming, shaping, planing, broaching, sawing kinematics and equations | Sec. 1, 2, 3, 4, 5, 6 |
| Kalpakjian & Schmid, *Manufacturing Engineering and Technology*, 8th ed., Ch. 23-24 | Drill forces/torque, boring bar stiffness, broach pitch and force, tolerance/roughness ranges | Sec. 2, 3, 5, 6 |
| Krar, Gill & Smid, *Technology of Machine Tools*, 8th ed., Sec. 8, 9, 12 | Power saws (Sec. 8), drill presses, drill geometry, reamers, taps (Sec. 9), shapers/planers (Sec. 12) | Sec. 1, 3, 4, 5.3 |
| Oberg et al., *Machinery's Handbook*, 31st ed. | Drill sizing, point angles, tap drill size formulas, planer and broach shop practice | Sec. 1.2, 2.1, 3.3, 4.3, 5.2 |
| Chapman, *Workshop Technology*, Part 2 | Morse tapers, quick-return geometry, clapper box, slotter feeds, broaching sections | Sec. 1.1, 3.1, 4.1, 4.2, 5.1 |
| *Machine Design with Machine Shop Practice References*, Lec24, p. 62 | Drill-press standard operations, twist drill parts, cutting speed/time, planing time formula | Sec. 1.2, 2.1, 3.2, 3.3, 4.3 |
| Existing vault pack: `Machine tools & operations.md`, Sec. 4 & Sec. 6 | Baseline coverage of drilling, reaming, tapping, shaper/planer/slotter, broaching, sawing | Expanded across Sec. 1-6 |

### Figure Specifications (`Images/`)

1. `dbr-01-twist-drill-geometry-and-point-angles.webp`: Two-panel engineering schematic: Panel A labels the shank (Morse taper), tang, neck, body, helical flutes, margin, land/body clearance, cutting lip, and chisel edge; Panel B compares $90{}^\circ$, $118{}^\circ$, and $135{}^\circ$ point angles with their cone approach allowance $A = D/[2\tan(\theta/2)]$.
2. `dbr-02-drilling-approach-and-force-profile.webp`: Two-panel diagram: Panel A contrasts through-hole travel ($L_{\text{eff}} = L + A$) against blind-hole travel to the full-diameter shoulder ($L_{\text{eff}} = L$); Panel B plots the typical percentage split of cutting torque and axial thrust across the main cutting lips, chisel edge, and margins.
3. `dbr-03-hole-finishing-profiles-and-taps.webp`: Two-panel schematic: Panel A shows cross-sections of center drilling, boring (axis correction), reaming (IT6-IT7 sizing), counterboring, countersinking, and spotfacing; Panel B compares chamfer lengths of taper (8-10 threads), plug (3-5 threads), and bottoming (1-1.5 threads) taps.
4. `dbr-04-shaper-quick-return-and-clapper-box.webp`: Two-panel mechanical diagram: Panel A illustrates the crank-and-slotted-lever quick-return geometry ($O_2$, $O_4$, $r$, $C$, $\alpha_c$, $\alpha_r$, ram stroke $L_s$); Panel B shows the clapper box locked during the forward cut and hinged clear on the return stroke.
5. `dbr-05-broach-tooth-geometry-and-saw-set.webp`: Two-panel schematic: Panel A details a pull broach tooth profile (pitch $p$, rise per tooth $t_c$, chip gullet, roughing/semi-finishing/finishing zones); Panel B contrasts proper power-saw tooth engagement ($\ge 3$ teeth) against a coarse blade straddling a thin tube wall.
6. `dbr-06-process-tolerance-and-mrr-comparison.webp`: Two-panel horizontal range chart comparing achievable ISO tolerance grades (IT6 to IT13) and typical surface roughness $R_a$ ($\mu\text{m}$, log scale) across drilling, shaping/planing, slotting, boring, broaching, and reaming.

[^planer-rev]: *MDSP Ref. p. 62* prints the planing time formula as $T = \frac{W}{f}\left[L\left(\frac{1}{V_c} + \frac{1}{V_r}\right) + 0.025\right]$ (with minor typographical distortion on the bracketed factor in older print copies). Modern textbooks (*Groover Ch. 21*) omit the $0.025\text{ min/stroke}$ mechanical-belt reversal constant because modern hydraulic and variable-frequency drive planers reverse rapidly.
