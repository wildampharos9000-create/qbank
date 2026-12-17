---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
subtopic:
  - "Lathe & turning"
  - "Speeds, feeds & machining time"
concepts:
  - engine lathe construction, cast-iron bed ways, headstock back gear, carriage, apron, feed rod, lead screw and lathe size specification
  - bench, engine, toolroom, turret, capstan, Swiss-type automatic and vertical turret lathes
  - lathe workholding, 3-jaw universal and 4-jaw independent chucks, collets, faceplates, centers, lathe dogs, mandrels, steady and follower rests
  - straight turning, facing, boring, grooving, parting-off, chamfering, knurling and tool center-height alignment
  - taper geometry, taper per foot, Morse, Brown and Sharpe, Jarno, Jacobs and self-releasing standard tapers
  - taper turning by tailstock set-over, compound rest swivel, taper attachment and broad-nose form tool
  - single-point screw thread cutting, thread geometry, pitch vs. lead, multiple-start threads, compound infeed at 29 to 29.5 degrees, change-gear ratio and thread chasing dial
  - turning, facing, boring and multi-pass machining time, exact vs. approximate MRR, cutting power and ideal surface roughness
sources:
  - "Krar, S. F., Gill, A. R. & Smid, P., Technology of Machine Tools, 8th ed., Sec. 10 (The Engine Lathe)"
  - "Groover, M. P., Fundamentals of Modern Manufacturing, 7th ed., Ch. 21 (Machining Operations and Machine Tools)"
  - "Kalpakjian, S. & Schmid, S. R., Manufacturing Engineering and Technology, 8th ed., Ch. 23 (Machining Processes Used to Produce Round Shapes)"
  - "Oberg, E. et al., Machinery's Handbook, 31st ed. (Standard Tapers, Screw Threads, Lathe Change Gears, Turning Speeds and Feeds)"
  - "Chapman, W. A. J., Workshop Technology, Part 2 (Centre Lathe Construction, Workholding, Taper Turning, Screw Cutting)"
  - "Machine Design with Machine Shop Practice References, Lec24 (Machine Shop Practice, p. 62)"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - lathe
  - turning
  - taper-turning
  - screw-threading
  - workholding
  - reading-pack
needs:
  - "[[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]"
---

# Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting

> [!abstract] Overview
> The engine lathe is the primary machine tool for generating axisymmetric components: stepped shafts, bearing journals, flat flanges, concentric bores, precision tapers, and external or internal screw threads. This pack connects the single-point cutting mechanics from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]] directly to the machine that executes them. Section 1 covers engine lathe architecture, size specifications, and production lathe variants. Section 2 explains workholding devices, centers, mandrels, and slender-shaft rests. Section 3 details standard turning operations and the geometry of tool center-height errors. Section 4 develops taper definitions, standard taper systems, and the four taper turning methods. Section 5 covers screw thread geometry, compound rest infeed at $29^\circ$ to $29.5^\circ$, change-gear trains (including the 127-tooth metric transposing gear), and the thread chasing dial. Section 6 calculates single-pass, multi-pass, facing, and threading cycle times alongside exact versus approximate material removal rate, motor power, surface roughness, and common turning defects.

**Sources.** Drawn from Krar, Gill, and Smid (*Technology of Machine Tools*, 8th ed., Sec. 10), Groover (*Fundamentals of Modern Manufacturing*, 7th ed., Ch. 21), Kalpakjian and Schmid (*Manufacturing Engineering and Technology*, 8th ed., Ch. 23), *Machinery's Handbook* (31st ed.), Chapman (*Workshop Technology*, Part 2), and *Machine Design with Machine Shop Practice References* (Lec24, p. 62).

**How to read.** Read Sections 1 and 2 as the structural foundation: every dimensional error on a turned shaft traces back to bed rigidity, spindle runout, or workholding deflection. Sections 3 through 5 build the three core board calculation domains: center-height geometry, taper turning (especially tailstock set-over), and screw thread change gears. Section 6 ties all lathe operations into machining time, power, and finish checks. Work every example in sequence before attempting the folded self-checks in Section 7.

**Assumed background.** You should already be comfortable with single-point ASA tool geometry, positive versus negative rake, nose-radius surface roughness ($R_a \approx f^2 / (32 r_n)$), cutting speed and spindle rpm ($N = 1000V/(\pi D)$), specific cutting energy $u$, and cutting fluids from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]], plus IT7 to IT8 shaft tolerances and `2A/2B` or `6g/6H` thread fit classes from [[Tolerances, fits & standards]].

---

## 1. Engine lathe construction and machine variants

An engine lathe looks like a heavy horizontal iron bridge resting on two floor pedestals. On the left sits a powered gearbox that spins a horizontal spindle; on the right sits a sliding support block; between them, a movable tool carriage glides along precision-ground steel tracks. Every rotational part in a machine (pump shafts, valve stems, bushings, stepped axles) starts on this geometry: the workpiece spins continuously around a fixed axis while a rigid single-point cutting tool feeds parallel or perpendicular to that axis. If the bed flexes or vibrates under cutting forces, the tool chatters and the finished shaft goes out of round *(Krar Sec. 10; Chapman Pt. 2)*.

![[ltt-01-engine-lathe-anatomy.webp|560]]
*Figure 1.1: Left: principal assemblies of a standard engine lathe, showing separate feed rod and lead screw paths. Right: end view defining center height $H_c$, swing over bed, and swing over cross-slide. Drawn from Krar Sec. 10 and Chapman Pt. 2.*

### 1.1 Principal assemblies of the engine lathe

A standard center (engine) lathe is built from six coordinated subassemblies *(Krar Sec. 10; Groover Ch. 21)*:

1. **Bed and ways:** The bed is a heavy, internally ribbed **gray cast-iron** casting. Gray cast iron is chosen over structural steel because its flake-graphite microstructure absorbs cutting vibration (high damping capacity) and holds its shape over decades of thermal cycling. The top of the bed carries precision-ground **ways**, usually a combination of **inverted-V ways** (which self-center the carriage and tailstock while shedding chips) and flat ways.
2. **Headstock:** Bolted permanently to the left end of the bed, the headstock houses the hollow main **spindle** (allowing long bar stock to pass straight through its bore), spindle bearings, and speed-change gear train. Engaging the **back gear** disconnects the spindle from direct drive and routes power through a reduction countershaft, lowering spindle rpm while multiplying torque for heavy roughing, large diameters, or single-point threading.
3. **Quick-change gearbox:** Mounted directly below the headstock, this gearbox links the main spindle to the feed rod and lead screw through sliding tumbler gears. Shifting external levers selects exact feed rates ($\text{mm/rev}$ or $\text{in/rev}$) or thread pitches without manually swapping loose change gears.
4. **Carriage:** The carriage bridges the bed ways and controls all tool positioning. It consists of five parts: the **saddle** (an H-shaped casting riding directly on the bed ways), the **cross-slide** (mounted on dovetail ways on the saddle for radial depth of cut and facing), the **compound rest** (a short swiveling slide on top of the cross-slide graduated in degrees for short steep tapers and angled thread infeed), the **tool post** (clamping the toolholder), and the **apron** (hanging down the front of the saddle to house feed clutches, handwheels, and the **split half-nut**).
5. **Tailstock:** Rides on its own pair of bed ways at the right end of the lathe and clamps in place with a locking lever. Its internal **quill** (spindle) carries an internal Morse taper socket for holding dead centers, live centers, drill chucks, or reamers. The upper body of the tailstock sits on a base plate with lateral adjusting screws so it can be offset toward or away from the operator for taper turning.
6. **Feed rod and lead screw:** Both shafts run along the front of the bed from the quick-change gearbox through the apron, yet they serve strictly separate jobs. The **feed rod** (keyed smooth shaft) drives routine longitudinal and cross power feeds through friction clutches in the apron. The **lead screw** (precision Acme-threaded shaft) is engaged only by closing the split half-nut during screw thread cutting so that routine turning does not wear down its pitch accuracy *(Krar Sec. 10; Chapman Pt. 2)*.

> [!info] Engine lathe size specification
> An engine lathe's physical capacity is specified by two primary dimensions:
> 1. **Swing over bed:** the largest workpiece diameter that can rotate without striking the bed ways, equal to twice the **center height** $H_c$ measured from the bed ways to the spindle centerline ($\text{Swing} = 2 H_c$).
> 2. **Maximum distance between centers:** the longest shaft that can be mounted between the headstock and tailstock centers.
>
> Secondary ratings include **swing over cross-slide** (smaller than swing over bed, governing long shafts that must pass over the carriage), **spindle bore diameter**, **bed length**, and **drive motor power**. *(Krar Sec. 10; Machinery's Handbook 31st ed.)*

> [!tip] Quick fact
> - **Bed material:** Gray cast iron is standard for lathe beds because of its high **damping capacity**, compressive strength, and wear resistance on scraped or induction-hardened ways.
> - **Back gear function:** Engaging the back gear **reduces spindle speed** and **increases torque** at the spindle nose.
> - **Lead screw rule:** Never use the lead screw for normal longitudinal turning; reserve it exclusively for thread cutting so its thread flanks stay accurate.
> - **Lathe size trap:** In US and Philippine shop practice, a "$14 \times 40$" lathe means **$14\text{ in}$ swing over bed** (maximum workpiece radius $7\text{ in}$) and **$40\text{ in}$ maximum distance between centers** (not bed length).

### 1.2 Lathe types and production variants

Standard engine lathes excel at one-off parts and repair work, where an operator changes tools manually between cuts. When batch size grows or part geometry becomes massive, specialized lathe architectures replace manual tool changes with indexed turrets or automated cams *(Groover Ch. 21; Kalpakjian & Schmid Ch. 23)*:

| Lathe type | Structural distinction | Primary application |
|---|---|---|
| **Bench lathe** | Small, lightweight engine lathe bolted onto a workbench | Light instrument parts, model making, small pins ($< 250\text{ mm}$ swing) |
| **Toolroom lathe** | High-precision engine lathe with tighter spindle bearings, finer lead screw, taper attachment, and wider speed range | Precision gauges, dies, master shafts, prototype tooling |
| **Turret lathe (saddle type)** | Tailstock replaced by a heavy **hexagonal turret** mounted directly on bed ways; carries 6 pre-set tools that index in sequence | Medium-to-large batch production of heavy bar or chucked components |
| **Capstan (ram-type turret) lathe** | Hexagonal turret sits on a short sliding **ram** atop a clamped saddle rather than moving the full saddle mass | Fast, light-to-medium repetitive bar work requiring quick turret strokes |
| **Single- and multi-spindle automatic (screw machine)** | Cam-driven or CNC-controlled automatic bar feed and simultaneous tool slides; multi-spindle units machine 4 to 8 bars at once | High-volume mass production of fasteners, pins, fittings, and bushings |
| **Swiss-type sliding-headstock lathe** | Bar stock feeds axially through a **guide bushing** right next to the cutting tool while the headstock slides | Ultra-slender precision shafts (watch parts, medical screws) with minimal bending |
| **Vertical turret lathe (VTL) / vertical boring mill** | Spindle axis is **vertical** with a large horizontal rotary table (chuck) instead of a cantilevered horizontal spindle | Massive, large-diameter, short parts (flywheels, turbine casings, gear blanks) whose weight would sag on a horizontal spindle |

---

## 2. Workholding devices, centers, mandrels, and rests

A cutting tool exerts substantial tangential ($F_c$), feed ($F_f$), and radial ($F_r$) forces on the spinning workpiece. If the workpiece slips in its jaws, runs eccentrically, or bends away from the tool under $F_r$, the finished diameter will be tapered, out of round, or off-center. Choosing the right workholding setup matches the shape of the raw stock, the concentricity tolerance, and the shaft's slenderness ratio $L/D$ *(Krar Sec. 10; Chapman Pt. 2)*.

![[ltt-02-workholding-and-rests.webp|560]]
*Figure 2.1: Core lathe workholding setups: (a) 3-jaw universal scroll chuck vs. 4-jaw independent chuck; (b) between-centers mounting with bent-tail lathe dog; (c) solid tapered mandrel for concentric OD turning; (d) 3-jaw steady rest vs. 2-jaw follower rest. Drawn from Krar Sec. 10 and Chapman Pt. 2.*

### 2.1 Chucks and faceplates

Chucks mount directly onto the headstock spindle nose (threaded, tapered-key, or cam-lock) and grip short or cantilevered parts without needing a tailstock support:

- **3-jaw universal (self-centering) chuck:** An internal spiral scroll plate moves all three jaws radially in unison when a single pinion key is turned. It grips round and hexagonal bar stock rapidly, though wear in the scroll limits repeatability to roughly $0.05\text{ mm}$ to $0.10\text{ mm}$ runout.
- **4-jaw independent chuck:** Each of its four reversible jaws is driven by its own radial screw. It holds square, rectangular, octagonal, or irregular castings and can be trued with a dial test indicator to less than $0.01\text{ mm}$ concentricity, or deliberately set eccentric to turn crankpins and cams.
- **Collet chuck:** A hardened, split tapered steel sleeve (typical external taper angle $15^\circ$ to $30^\circ$) pulled into a matching conical nose to clamp tightly around the full circumference of smooth bar stock. Collets deliver rapid clamping and superior concentricity ($< 0.015\text{ mm}$), though each collet fits only one nominal bar diameter within $\pm 0.1\text{ mm}$.
- **Faceplate:** A large flat cast-iron disk with radial T-slots bolted to the spindle nose. Asymmetric castings that cannot fit any chuck (such as a $90^\circ$ pipe elbow flange or bearing housing) are bolted to the faceplate using T-bolts, strap clamps, angle plates, and opposing **counterweights** to prevent unbalance vibration.

### 2.2 Driving between centers

When a long shaft must be turned end-to-end with strict concentricity across multiple shoulders, clamping in a 3-jaw chuck introduces runout whenever the part is flipped. Mounting the shaft **between $60^\circ$ centers** solves this: because both ends are pre-drilled with a **combined drill and countersink (center drill)** forming $60^\circ$ conical seats, removing and reversing the shaft preserves the exact rotational axis *(Krar Sec. 10)*.

Torque from the spindle reaches the shaft through a **drive plate** and a **lathe dog** (bent-tail or straight-tail clamp fastened around the shaft). Three specialized tailstock centers serve distinct jobs:

- **Dead center:** A solid hardened $60^\circ$ steel point (often carbide-tipped) that stays stationary in the tailstock quill while the workpiece spins around it. Because sliding friction occurs at the conical seat, a dead center **must be lubricated** (white lead, heavy grease, or high-pressure center lube) and checked for binding as the shaft heats up and expands axially.
- **Live center:** Houses internal ball or roller bearings so the $60^\circ$ point rotates together with the workpiece and avoids sliding friction at high cutting speeds.
- **Half center and pipe center:** A **half center** has nearly half its conical tip ground flat so a facing tool can clear the center and face right up to the center hole. A **pipe center** (bull-nose center) has a wide rotating cone that supports the open bore of hollow tubes and pipes.

### 2.3 Mandrels and slender-shaft supports

When a hollow component such as a gear blank, pulley, or bronze bushing already has a finished bore and requires its outside diameter to be turned strictly concentric with that bore, it is pressed onto a **lathe mandrel** using an arbor press and mounted between centers *(Krar Sec. 10; Chapman Pt. 2)*.

> [!info] Lathe mandrel
> A **lathe mandrel** is a hardened, ground steel shaft with a slight standard taper (typically **$0.0005\text{ in/in}$**, or roughly **$1:2000$**) pressed into a finished bore to hold hollow workpieces between lathe centers so external surfaces are turned concentric with the bore.
>
> Standard mandrel types are **solid (plain)**, **expanding**, **gang** (holding multiple disks at once), and **taper** (or threaded) mandrels. *(Krar Sec. 10; Machinery's Handbook 31st ed.)*

For slender shafts where the length-to-diameter ratio exceeds **$L/D > 10$** (and even above $L/D > 6$ under heavy cuts), radial cutting force $F_r$ bends the shaft outward like a beam, causing chatter and a barrel-shaped diameter (thickest at midspan where deflection is largest). Two supports counteract this bending:

- **Steady rest (center rest):** A rigid cast-iron ring bolted directly to the **bed ways**, carrying **three adjustable jaws** (bronze or roller-tipped) spaced around the shaft. It stays stationary at one axial location to support long shafts at midspan or to support the free end of a long pipe during end-facing or boring.
- **Follower rest:** A C-shaped frame bolted directly to the **carriage saddle** with **two adjustable jaws** positioned directly opposite and above the cutting tool. It travels continuously with the tool along the entire cut, preventing slender shafts from springing away from the tool tip during turning or thread cutting.

> [!tip] Quick fact
> - **Classic board trap on mandrels:** Standard mandrel types are solid (plain), expanding, gang, and taper. A **"contraction mandrel"** does not exist.
> - **Center-drilling rule:** Always center-drill a workpiece with a $60^\circ$ combined drill and countersink before mounting it on a $60^\circ$ dead or live center.
> - **Steady vs. follower rest:** Steady rest = **3 jaws**, bolted to **bed** (stationary). Follower rest = **2 jaws**, bolted to **saddle** (moves with tool).

> [!example] Worked Example 1. Slender-Shaft Deflection and Workholding Selection
> **Problem.** A solid AISI 1045 steel shaft ($E = 200\text{ GPa}$) of diameter $D = 25\text{ mm}$ and unsupported length $L = 320\text{ mm}$ is subjected to a radial turning force $F_r = 350\text{ N}$. (a) Check the slenderness ratio $L/D$. (b) Calculate the maximum elastic radial deflection if held as a cantilever in a chuck alone ($\delta_{\text{cant}} = \frac{F_r L^3}{3 E I}$), compared with mounting between centers ($\delta_{\text{ss}} = \frac{F_r L^3}{48 E I}$ at midspan) and adding a steady rest at midspan (effective span $L/2$). *(Board-style example integrating Krar Sec. 10 and beam bending mechanics)*
>
> **Basis.** Solid circular shaft $I = \pi D^4 / 64$; elastic beam bending under point radial load $F_r$.
>
> **Step 1. Slenderness ratio and area moment of inertia**
> $$\frac{L}{D} = \frac{320\text{ mm}}{25\text{ mm}} = 12.80 > 10 \quad (\text{slender shaft: requires tailstock and steady/follower support})$$
> $$I = \frac{\pi D^4}{64} = \frac{\pi (25\text{ mm})^4}{64} = 19\,174.76\text{ mm}^4$$
>
> **Step 2. Cantilever deflection (chuck only, load at free end)**
> With $E = 200\text{ GPa} = 200\,000\text{ N/mm}^2$:
> $$\delta_{\text{cant}} = \frac{F_r L^3}{3 E I} = \frac{(350\text{ N})(320\text{ mm})^3}{3 (200\,000\text{ N/mm}^2)(19\,174.76\text{ mm}^4)} = 0.9969\text{ mm}$$
>
> **Step 3. Between-centers deflection (simply supported, load at midspan)**
> $$\delta_{\text{ss}} = \frac{F_r L^3}{48 E I} = \frac{0.9969\text{ mm}}{16} = 0.0623\text{ mm}$$
>
> **Step 4. Between-centers plus midspan steady rest (effective span $L/2 = 160\text{ mm}$)**
> Halving the unsupported span divides cubic deflection by $2^3 = 8$:
> $$\delta_{\text{rest}} = \frac{F_r (L/2)^3}{48 E I} = \frac{0.0623\text{ mm}}{8} = 0.0078\text{ mm}$$
>
> > [!success] Answer
> > (a) $L/D = \mathbf{12.8}$ (exceeds the $10$ threshold). (b) Deflection drops from $\mathbf{0.997\text{ mm}}$ (cantilever, nearly $2\text{ mm}$ diameter error) to $\mathbf{0.062\text{ mm}}$ between centers ($16\times$ stiffer), and to $\mathbf{0.0078\text{ mm}}$ ($7.8\ \mu\text{m}$) with a midspan steady rest ($128\times$ stiffer than cantilever).

---

## 3. Standard turning operations and tool center-height alignment

Once the workpiece is gripped securely, the single-point tool (whose ASA angles and rake selection were established in [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]) generates every cylindrical, flat, grooved, or patterned feature by changing only its feed direction and edge profile *(Krar Sec. 10; Groover Ch. 21)*.

![[ltt-03-lathe-operations-center-height.webp|560]]
*Figure 3.1: Left: six standard lathe operations with tool profiles and feed vectors. Right: geometry showing how setting a turning tool above center by $+h$ tilts the tangent plane by $\theta = \arcsin(2h/D)$, which increases effective rake and reduces effective clearance. Drawn from Krar Sec. 10 and Chapman Pt. 2.*

### 3.1 Primary chip-removal and forming operations

- **Straight (cylindrical) turning:** Feeds the tool parallel to the spindle axis to reduce diameter $D_1$ to $D_2$. Because material is removed symmetrically around the entire circumference, the **radial depth of cut** is half the diameter reduction:
  $$d_{\text{cut}} = \frac{D_1 - D_2}{2}$$
  A roughing pass removes bulk stock at deep $d_{\text{cut}}$ and heavier feed ($0.25$ to $0.60\text{ mm/rev}$); a finishing pass takes a light cut ($0.25$ to $0.75\text{ mm}$) at higher speed and fine feed ($0.05$ to $0.15\text{ mm/rev}$) to meet IT7 to IT8 size and surface finish.
- **Facing:** Feeds the tool radially across the end of the workpiece to generate a flat surface perpendicular to the axis. As the tool approaches the centerline, the instantaneous radius shrinks toward zero, so cutting speed $V = \pi D N / 1000$ drops to zero at the exact center on a constant-rpm manual lathe. The tool point must be set **dead on center height**; any vertical error leaves an uncut pip (nub) at the center.
- **Boring:** Uses a cantilevered single-point **boring bar** feeding axially inside an existing drilled or cored hole to enlarge it. Unlike reaming (which follows the path of an existing crooked hole), **boring generates a true cylinder coaxial with the lathe spindle** and corrects hole runout and axis drift.
- **Grooving, necking, and parting-off (cutoff):** Plunges a narrow square-nose blade radially into the workpiece. **Necking** (undercutting) cuts a narrow recess adjacent to a shoulder to provide runout clearance for a threading tool or grinding wheel. **Parting-off** continues the radial plunge to the centerline to sever the finished part from the bar stock; it requires reduced cutting speed ($\sim 50\%$ of turning speed), ample cutting fluid, minimal tool overhang, and exact center-height alignment to prevent blade binding and snap-off.
- **Chamfering:** Bevels sharp end corners (commonly $45^\circ$) to remove burrs, prevent cuts during handling, and guide mating parts or threading dies during assembly.
- **Knurling:** Presses hardened steel rollers with angled or straight teeth radially against the rotating shaft under high pressure to raise a **diamond** or **straight** textured grip pattern. Knurling is a **cold-forming (plastic displacement) process**, not a chip-removal operation; because metal is displaced outward into the peaks of the pattern, knurling slightly **increases** the finished outside diameter (typically by $0.3$ to $0.5$ times the knurl pitch) *(Krar Sec. 10)*.

> [!tip] Quick fact
> - **Knurling is forming, not cutting:** It produces no chips and slightly **increases** shaft diameter. Use low spindle speed ($\sim 1/4$ to $1/3$ of turning speed) and flood oil to flush metal flakes.
> - **Boring vs. reaming:** Boring uses a single-point tool to **true hole concentricity** and enlarge holes to arbitrary sizes; reaming is a multi-tooth finishing operation that improves size and finish but **cannot correct a drifted hole axis**.
> - **Depth of cut vs. diameter reduction:** Moving the cross-slide inward by $2\text{ mm}$ removes $4\text{ mm}$ off the shaft diameter ($D_1 - D_2 = 2 d_{\text{cut}}$).

### 3.2 Effect of tool center-height error

On a flat workpiece, the tool's ground back rake $\alpha_0$ and end clearance $\gamma_0$ act directly against a vertical cutting plane. On a cylindrical lathe workpiece of diameter $D$, the true tangent plane at the cutting point is vertical **only when the tool tip sits exactly on the spindle centerline** ($h = 0$).

If the tool is set vertically off center by height $h$, the radius vector to the contact point tilts by an angle $\theta$ from the horizontal:

$$\sin\theta = \frac{h}{D/2} = \frac{2h}{D} \qquad\Longrightarrow\qquad \theta = \arcsin\left(\frac{2h}{D}\right)$$

Rotating the tangent plane by $\theta$ shifts the effective cutting angles as follows *(Chapman Pt. 2; Kalpakjian & Schmid Ch. 23)*:

- **Tool set ABOVE center ($+h$):** The tangent plane tilts toward the tool flank, so **effective rake increases** ($\alpha_{\text{eff}} = \alpha_0 + \theta$) and **effective clearance decreases** ($\gamma_{\text{eff}} = \gamma_0 - \theta$). If $\theta$ approaches or exceeds $\gamma_0$, the tool flank rubs heavily against the workpiece and causes burnishing, heat, and chatter.
- **Tool set BELOW center ($-h$):** The tangent plane tilts away from the tool flank, so **effective rake decreases** ($\alpha_{\text{eff}} = \alpha_0 - \theta$) and **effective clearance increases** ($\gamma_{\text{eff}} = \gamma_0 + \theta$). Cutting forces rise, the tool tends to dig under the workpiece if toolholder rigidity is low, and during facing the tool passes under the center and leaves an uncut cylindrical nub.
- Notice that for a given height error $h$, the angular error $\theta = \arcsin(2h/D)$ grows **rapidly as workpiece diameter $D$ becomes small** (which is why center height is most critical on small shafts and during facing near the center).

> [!example] Worked Example 2. Center-Height Error and Radial Depth of Cut
> **Problem.** (a) A single-point HSS turning tool ground with back rake $\alpha_0 = 8^\circ$ and end clearance $\gamma_0 = 7^\circ$ is accidentally mounted $h = 2.0\text{ mm}$ above the spindle centerline while turning a $D = 40\text{ mm}$ shaft. Compute the angular shift $\theta$ and the resulting effective rake and clearance angles, then compare with setting it $2.0\text{ mm}$ below center. (b) A $64\text{ mm}$ bar is turned down to $52\text{ mm}$ in two equal roughing passes; determine the radial depth of cut per pass. *(Board-style example based on Chapman Pt. 2 and Krar Sec. 10)*
>
> **Basis.** Rigid workpiece; angle shift $\theta = \arcsin(2h/D)$.
>
> **Step 1. Angular shift of the tangent plane**
> $$\theta = \arcsin\left(\frac{2h}{D}\right) = \arcsin\left(\frac{2(2.0\text{ mm})}{40\text{ mm}}\right) = \arcsin(0.100) = 5.74^\circ$$
>
> **Step 2. Effective angles when set $2.0\text{ mm}$ above center ($+h$)**
> $$\alpha_{\text{eff}} = \alpha_0 + \theta = 8^\circ + 5.74^\circ = 13.74^\circ$$
> $$\gamma_{\text{eff}} = \gamma_0 - \theta = 7^\circ - 5.74^\circ = 1.26^\circ \quad (\text{dangerously close to flank rubbing!})$$
>
> **Step 3. Effective angles when set $2.0\text{ mm}$ below center ($-h$)**
> $$\alpha_{\text{eff}} = \alpha_0 - \theta = 8^\circ - 5.74^\circ = 2.26^\circ$$
> $$\gamma_{\text{eff}} = \gamma_0 + \theta = 7^\circ + 5.74^\circ = 12.74^\circ$$
>
> **Step 4. Radial depth of cut per pass (Part b)**
> $$\text{Total radial removal} = \frac{D_1 - D_2}{2} = \frac{64\text{ mm} - 52\text{ mm}}{2} = 6.00\text{ mm}$$
> $$d_{\text{cut}} = \frac{6.00\text{ mm}}{2\text{ passes}} = 3.00\text{ mm/pass}$$
>
> > [!success] Answer
> > (a) $\theta = \mathbf{5.74^\circ}$; above center gives $\alpha_{\text{eff}} = \mathbf{13.74^\circ}$ and $\gamma_{\text{eff}} = \mathbf{1.26^\circ}$ (near rubbing); below center gives $\alpha_{\text{eff}} = \mathbf{2.26^\circ}$ and $\gamma_{\text{eff}} = \mathbf{12.74^\circ}$. (b) Radial depth of cut per pass is $\mathbf{3.00\text{ mm}}$.

---

## 4. Taper geometry, standard tapers, and taper turning methods

A **taper** is a uniform linear change in diameter along the axis of a shaft or bore. Machine tools rely on precision tapers everywhere: a twist drill shank locks into a tailstock quill, a lathe center seats in a spindle nose, and a milling arbor centers inside a spindle without keys or bolts simply because a shallow cone wedged into a mating conical socket develops enough radial friction to transmit torque and self-center to within microns *(Krar Sec. 10; Machinery's Handbook 31st ed.)*.

![[ltt-04-taper-turning-methods.webp|560]]
*Figure 4.1: Left: top view of tailstock set-over taper turning showing why offset $S$ scales with total bar length $L$ rather than tapered length $l$. Right: compound rest swivel for short steep tapers and taper attachment guide bar for production external or internal tapers. Drawn from Krar Sec. 10 and MDSP Ref. p. 62.*

### 4.1 Taper definitions and standard taper systems

Let $D$ be the large diameter, $d$ be the small diameter, and $l$ be the axial length of the tapered section (note that $d$ denotes small taper diameter throughout Section 4, distinct from radial depth of cut $d_{\text{cut}}$).

> [!info] Taper per unit length, taper per foot (TPF), and half-angle
> - **Taper per unit length (conicity or taper ratio):**
>   $$T = \frac{D - d}{l} \qquad (\text{expressed as } \text{mm/mm}, \text{ in/in}, \text{ or ratio } 1:k \text{ where } k = l/(D-d))$$
> - **Taper per foot (US customary):**
>   $$\text{TPF} = 12\left(\frac{D - d}{l}\right) \quad (\text{in/ft, with } D, d, l \text{ in inches})$$
> - **Taper half-angle ($\alpha$) and included angle ($2\alpha$):**
>   $$\tan\alpha = \frac{D - d}{2l} = \frac{T}{2} = \frac{\text{TPF}}{24}$$
> *(Krar Sec. 10; Machinery's Handbook 31st ed.; MDSP Ref. p. 62)*

Standard machine tapers fall into two mechanical classes: **self-holding tapers** (small half-angle under $\sim 3^\circ$, where friction locks the shank in place under axial thrust so no drawbar is needed) and **self-releasing (steep) tapers** (large angle, used on milling spindles with a drawbar and drive keys so toolholders pop free immediately when unclamped) *(Machinery's Handbook 31st ed.; Krar Sec. 10)*:

| Standard taper system | Approximate taper (in/ft) | Key geometric rule and primary use |
|---|---|---|
| **Morse taper (MT #0 to #7)** | $\approx 0.600$ to $0.631\text{ in/ft}$ ($\sim 1:20$) | Self-holding; varies slightly by number (MT #2 $= 0.5994\text{ in/ft}$). Universal on lathe centers, tailstock quills, and twist drill shanks |
| **Brown & Sharpe (B&S #1 to #18)** | $0.500\text{ in/ft}$ ($1:24$) | Self-holding; all sizes are $0.500\text{ in/ft}$ **except #10** ($0.5161\text{ in/ft}$). Older milling spindles and arbors |
| **Jarno taper (#2 to #20)** | Exactly $0.600\text{ in/ft}$ ($1:20$) | Self-holding; exact formulas from taper number $N$: $D = N/8\text{ in}$, $d = N/10\text{ in}$, $l = N/2\text{ in}$ |
| **American Standard taper pins** | $0.250\text{ in/ft}$ ($1:48$) | Self-holding; dowel and locking pins for hubs and collars |
| **Jacobs taper (JT)** | Varies ($0.591$ to $0.979\text{ in/ft}$) | Short self-holding tapers mounting drill chucks onto arbors |
| **ASA / NMTB / CAT steep taper** | $3.500\text{ in/ft}$ ($7:24$, $16^\circ 35'39''$ included) | **Self-releasing**; CNC and milling machine spindles requiring rapid automatic tool changes |

### 4.2 Four methods of turning a taper on a lathe

1. **Tailstock set-over (offset) method:** The upper body of the tailstock is shifted laterally toward the operator by distance $S$ while the workpiece sits between centers and the carriage feeds parallel to the lathe bed. Because the centers sit at the extreme ends of the workpiece separated by **total bar length $L$**, tilting the shaft axis by half-angle $\alpha$ produces the exact and shop-standard offset relations *(Krar Sec. 10; MDSP Ref. p. 62)*:
   $$S = L \sin\alpha \qquad\text{(exact)} \qquad\text{and}\qquad S = \frac{L(D - d)}{2l} = \frac{L \cdot \text{TPF}}{24} \qquad\text{(standard small-angle formula)}$$
   Notice why the shop formula $S = \frac{L(D-d)}{2l}$ replaces $\sin\alpha$ with $\tan\alpha$: for shallow tapers ($\alpha \le 8^\circ$), $\sin\alpha$ and $\tan\alpha$ agree to within $1\%$. This method works **only for external tapers** between centers and is limited to shallow tapers ($\alpha \lesssim 8^\circ$) because larger offsets cause uneven bearing contact and scoring inside the $60^\circ$ center holes.
2. **Compound rest swivel method:** The compound rest is unlocked, swiveled to the taper **half-angle $\alpha$** (verify whether the swivel base reads $0^\circ$ parallel or perpendicular to the bed, setting $\alpha$ or $90^\circ - \alpha$ accordingly), and fed **by hand** along the angled slide. Because compound rest travel is short (typically $75$ to $125\text{ mm}$), this method is ideal for **short, steep external or internal tapers** such as bevels, valve seats, and lathe center points.
3. **Taper attachment:** A rigid swivel guide bar bolted to the rear of the lathe bed is set directly to the taper half-angle $\alpha$ (or TPF). The cross-slide nut is disengaged from the cross-feed screw and linked to a sliding shoe riding on the guide bar. As the carriage feeds longitudinally under power, the guide bar steers the tool smoothly along the taper while the workpiece remains strictly coaxial on centers (or held in a chuck). This is the best manual method for **accurate production external and internal tapers** up to about $10^\circ$ to $12^\circ$ half-angle.
4. **Broad-nose form tool:** A cutting edge ground directly to the required taper angle plunges radially into the work. Because wide edge engagement invites chatter, form tools are restricted to very short chamfers and tapers (typically under $20$ to $25\text{ mm}$ long).

> [!tip] Quick fact
> - **Tailstock offset length trap:** Always put the **total workpiece length $L$** between centers in the numerator of $S = \frac{L(D-d)}{2l}$, never the shorter tapered length $l$ (unless the entire bar is tapered, $L = l$).
> - **Jarno taper shortcut:** For Jarno taper number $N$: $D = N/8$, $d = N/10$, $l = N/2$ (all in inches), and $\text{TPF} = 0.600\text{ in/ft}$ always.
> - **Self-releasing milling taper:** Standard ASA/NMTB/CAT steep taper is **$3.5\text{ in/ft}$** ($7:24$).

> [!example] Worked Example 3. Tailstock Set-Over, Compound Rest Angle, and Jarno Taper
> **Problem.** (a) A steel shaft of total length $L = 360\text{ mm}$ mounted between centers requires an external taper of length $l = 150\text{ mm}$ reducing from $D = 54\text{ mm}$ to $d = 42\text{ mm}$. Compute the taper ratio, half-angle $\alpha$, included angle $2\alpha$, standard tailstock set-over $S$, and compare with the exact $L\sin\alpha$. (b) Find the large diameter, small diameter, length, and taper per foot of a standard **Jarno No. 12** taper. *(Board-style example based on Krar Sec. 10, Machinery's Handbook 31st ed., and MDSP Ref. p. 62)*
>
> **Basis.** External taper between centers; small-angle shop formula compared against exact $\sin\alpha$.
>
> **Step 1. Taper per unit length and ratio (Part a)**
> $$T = \frac{D - d}{l} = \frac{54\text{ mm} - 42\text{ mm}}{150\text{ mm}} = 0.0800\text{ mm/mm} \quad \left(\text{ratio } 1:12.5\right)$$
>
> **Step 2. Taper half-angle $\alpha$ and included angle $2\alpha$**
> $$\tan\alpha = \frac{D - d}{2l} = \frac{54 - 42}{2(150)} = 0.0400$$
> $$\alpha = \arctan(0.0400) = 2.291^\circ \qquad\Longrightarrow\qquad 2\alpha = 4.58^\circ$$
>
> **Step 3. Tailstock set-over $S$ (standard vs. exact)**
> $$S_{\text{std}} = \frac{L(D - d)}{2l} = \frac{(360\text{ mm})(54\text{ mm} - 42\text{ mm})}{2(150\text{ mm})} = 14.400\text{ mm}$$
> $$S_{\text{exact}} = L\sin\alpha = (360\text{ mm})\sin(2.291^\circ) = 14.388\text{ mm} \quad (\text{difference } 0.012\text{ mm, or } 0.08\%)$$
>
> **Step 4. Jarno No. 12 taper dimensions (Part b)**
> With $N = 12$:
> $$D = \frac{N}{8} = \frac{12}{8} = 1.500\text{ in}, \qquad d = \frac{N}{10} = \frac{12}{10} = 1.200\text{ in}, \qquad l = \frac{N}{2} = \frac{12}{2} = 6.000\text{ in}$$
> $$\text{TPF} = 12\left(\frac{1.500 - 1.200}{6.000}\right) = 0.600\text{ in/ft}$$
>
> > [!success] Answer
> > (a) Taper $= \mathbf{1:12.5}$, half-angle $\alpha = \mathbf{2.29^\circ}$ (included $\mathbf{4.58^\circ}$), tailstock offset $S = \mathbf{14.40\text{ mm}}$ ($14.39\text{ mm}$ exact). (b) Jarno #12: $D = \mathbf{1.500\text{ in}}$, $d = \mathbf{1.200\text{ in}}$, $l = \mathbf{6.000\text{ in}}$, $\text{TPF} = \mathbf{0.600\text{ in/ft}}$.

---

## 5. Screw thread geometry and single-point lathe thread cutting

Cutting a screw thread on a lathe is a problem of strict kinematic synchronization. While the workpiece completes exactly one revolution, the cutting tool must advance axially by exactly one **lead** $L_t$. If the carriage slips even a fraction of a millimeter relative to spindle rotation between passes, the next pass strips away the crests of the previous pass. The engine lathe achieves this rigid mechanical lock by gearing the main spindle directly to the precision **lead screw** and clamping the carriage onto that lead screw with the **split half-nut** *(Krar Sec. 10; Chapman Pt. 2)*.

![[ltt-05-thread-cutting-kinematics.webp|560]]
*Figure 5.1: Left: ISO/Unified $60^\circ$ external thread profile showing pitch $p$, depth $h_{\text{ext}} = 0.6134p$, pitch line $D_p$, and $29.5^\circ$ compound rest infeed. Right: spindle-to-lead-screw change-gear train and split half-nut engagement. Drawn from Krar Sec. 10 and Machinery's Handbook 31st ed.*

### 5.1 Screw thread nomenclature and standard forms

> [!info] Core screw thread parameters
> - **Major diameter ($D$):** largest diameter of an external or internal thread (nominal size, e.g., $20\text{ mm}$ for `M20 x 2.5`).
> - **Minor (root) diameter ($D_1$):** smallest diameter at the root of an external thread or crest of an internal thread.
> - **Pitch diameter ($D_p$):** diameter of an imaginary coaxial cylinder where the thread groove width equals the thread ridge width; thread fit classes (`2A/2B`, `6g/6H` in [[Tolerances, fits & standards]]) are controlled primarily at $D_p$.
> - **Pitch ($p$):** axial distance between corresponding points on adjacent threads ($p = 1/\text{TPI}$ in inches, or $p = 25.4/\text{TPI}$ in mm).
> - **Lead ($L_t$):** axial distance a nut advances in **one complete revolution**. For a single-start thread, $L_t = p$; for a multiple-start thread with $k$ starts, $L_t = k p$.
> - **Lead (helix) angle ($\lambda$):** inclination of the thread helix at the pitch cylinder:
>   $$\tan\lambda = \frac{L_t}{\pi D_p}$$
> *(Machinery's Handbook 31st ed.; Krar Sec. 10)*

Common thread profiles cut on a lathe include:

| Thread profile | Included angle | Sharp triangle height $H$ | Standard external depth ($h_{\text{ext}}$) | Typical use |
|---|---|---|---|---|
| **ISO Metric & Unified (UNC/UNF)** | $60^\circ$ | $0.86603\,p$ | $0.6134\,p$ (ISO external; Unified $\approx 0.6134p$ to $0.6495p$) | General fasteners and machine bolts |
| **British Standard Whitworth (BSW)** | $55^\circ$ | $0.96049\,p$ | $0.6403\,p$ | Legacy British machinery, pipe fittings (BSP) |
| **American National Acme** | $29^\circ$ | $1.9334\,p$ | $0.5\,p + \text{clearance}$ | Lathe lead screws, vises, power transmission |
| **Square thread** | $90^\circ$ ($0^\circ$ flank) | N/A | $0.5\,p$ | High-efficiency power screws, jacks (harder to cut than Acme) |
| **Buttress thread** | $45^\circ$ / $7^\circ$ (or $52^\circ$) | N/A | $\approx 0.6\,p$ to $0.75\,p$ | Heavy unidirectional axial thrust (presses, breech blocks) |

### 5.2 Compound rest infeed at $29^\circ$ to $29.5^\circ$

A common beginner mistake when cutting a $60^\circ$ V-thread is feeding the tool straight in radially using only the cross-slide. Radial infeed forces both cutting edges of the $60^\circ$ tool to cut at the same time. Two chips then collide in the narrow groove, radial force doubles, and the cut breaks into severe chatter and torn flanks.

Instead, the machinist swivels the **compound rest to $29^\circ$ to $29.5^\circ$** from the cross-slide axis (just shy of the $30^\circ$ half-angle of the thread) and advances depth of cut using the compound rest micrometer dial *(Krar Sec. 10)*. This makes the leading edge do almost all the cutting while the trailing edge takes a light skimming shave ($0.5^\circ$ to $1^\circ$ clearance) that keeps the back flank smooth. Because the tool moves along an inclined path at angle $\phi_c = 29.5^\circ$, the required **compound rest infeed reading** $d_{\text{comp}}$ to reach radial thread depth $h_{\text{ext}}$ is:

$$d_{\text{comp}} = \frac{h_{\text{ext}}}{\cos 29.5^\circ} \approx 1.149\,h_{\text{ext}}$$

At the end of the threaded length, a **thread relief groove (undercut)** machined to slightly below the minor diameter lets the tool exit cleanly without snapping its tip against a solid shoulder. Threading is always performed at **$\frac{1}{3}$ to $\frac{1}{2}$ of normal turning speed** so the operator has time to disengage the half-nut accurately at the end of each pass, taking multiple light passes (typically 6 to 15 passes, decreasing in depth toward the final spring passes).

### 5.3 Change-gear ratio and the thread chasing dial

On any lathe (whether using loose change gears or an internal quick-change gearbox), the ratio of driver gear teeth to driven gear teeth between the spindle stud and the lead screw must satisfy:

> [!info] Lathe change-gear ratio
> $$\frac{\text{Product of Driver Teeth}}{\text{Product of Driven Teeth}} = \frac{\text{Lead of thread to be cut } (L_t)}{\text{Lead of lathe lead screw } (L_{\text{ls}})} = \frac{\text{TPI of lead screw}}{\text{TPI of thread to be cut}}$$
>
> **Inch-to-metric conversion (127-tooth transposing gear):** Because $1\text{ in} = 25.4\text{ mm} = \frac{127}{5}\text{ mm}$ exactly, cutting a metric thread of lead $L_t$ (in mm) on an inch lead screw of pitch $\text{TPI}_{\text{ls}}$ uses:
> $$\frac{\text{Drivers}}{\text{Driven}} = \frac{L_t}{25.4 / \text{TPI}_{\text{ls}}} = \frac{5\,L_t\,\text{TPI}_{\text{ls}}}{127}$$
> *(Krar Sec. 10; Chapman Pt. 2; Machinery's Handbook 31st ed.)*

An **idler gear** placed between a driver and a driven gear changes the direction of lead screw rotation (right-hand vs. left-hand thread) without changing the numerical speed ratio.

Between passes, if the operator opens the split half-nut to return the carriage manually to the start, the tool must re-engage the lead screw in phase with the already-cut helix. The **thread chasing dial** (a small worm-driven numbered dial on the apron) tells the operator when re-engagement is safe for standard inch threads on an even-TPI lead screw *(Krar Sec. 10)*:

- **Even number of threads per inch** (e.g., 8, 10, 12, 20 TPI): close the half-nut on **any line** (numbered or unnumbered).
- **Odd number of threads per inch** (e.g., 7, 9, 11, 13 TPI): close the half-nut on **any numbered line** (1, 2, 3, 4).
- **Fractional half-threads** (e.g., $11\frac{1}{2}$ TPI pipe thread): close the half-nut on **opposite numbered lines** (1 and 3, or 2 and 4).
- **Metric thread on an inch lead screw (or inch thread on a metric lead screw):** **Never disengage the half-nut** between passes; because $25.4$ does not divide evenly into the dial worm teeth, opening the half-nut loses synchronization permanently. Instead, retract the tool, keep the half-nut locked, and **reverse the spindle** back to the starting point.

> [!tip] Quick fact
> - **127-tooth gear:** Exists specifically because $25.4\text{ mm/in} = 127/5\text{ mm}$ is exact. That ratio makes exact metric thread cutting possible on an inch lead screw.
> - **Compound rest angle for $60^\circ$ threads:** Set to **$29^\circ$ to $29.5^\circ$** (never $30^\circ$ flat, which causes the trailing edge to rub, and never $0^\circ$ radial plunge on coarse threads).
> - **Multiple-start trap:** Always use **lead $L_t = k p$** in the change-gear ratio, never pitch $p$ alone. A double-start thread with $2\text{ mm}$ pitch requires gears for a $4\text{ mm}$ lead.

> [!example] Worked Example 4. Lathe Change Gears and ISO Metric Compound Infeed
> **Problem.** A lathe has a $4\text{ TPI}$ inch lead screw and a standard change-gear set from $20$ to $120$ teeth in steps of $5$, plus a $127$-tooth transposing gear. (a) Select a simple gear train to cut an $11\text{ TPI}$ single-start thread. (b) Select a compound gear train to cut an $18\text{ TPI}$ thread using gears between $20$ and $100$ teeth. (c) Select gears to cut an `M20 x 2.5` single-start metric thread on this $4\text{ TPI}$ lathe, and compute the external thread depth $h_{\text{ext}}$, the compound rest infeed reading $d_{\text{comp}}$ at $29.5^\circ$, and the helix angle $\lambda$ at the pitch diameter. *(Board-style example based on Krar Sec. 10 and Machinery's Handbook 31st ed.)*
>
> **Basis.** Single-start threads ($L_t = p$); exact $1\text{ in} = 25.4\text{ mm}$; ISO metric $h_{\text{ext}} = 0.61343\,p$ and $D_p = D - 0.64952\,p$.
>
> **Step 1. Simple gear train for $11\text{ TPI}$ on $4\text{ TPI}$ lead screw (Part a)**
> $$\frac{\text{Driver}}{\text{Driven}} = \frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}} = \frac{4}{11} = \frac{4 \times 5}{11 \times 5} = \frac{20}{55} \quad \left(\text{or } \frac{40}{110}\right)$$
>
> **Step 2. Compound gear train for $18\text{ TPI}$ on $4\text{ TPI}$ lead screw (Part b)**
> $$\frac{\text{Drivers}}{\text{Driven}} = \frac{4}{18} = \frac{2}{9} = \left(\frac{1}{3}\right)\left(\frac{2}{3}\right) = \left(\frac{20}{60}\right)\left(\frac{30}{45}\right)$$
> Check: $\frac{20 \times 30}{60 \times 45} = \frac{600}{2700} = \frac{2}{9} = \frac{4}{18}$ (drivers $20\text{T}, 30\text{T}$; driven $60\text{T}, 45\text{T}$).
>
> **Step 3. Transposing gear train for `M20 x 2.5` ($p = 2.5\text{ mm}$) on $4\text{ TPI}$ lead screw (Part c)**
> Lead of lead screw: $L_{\text{ls}} = \frac{25.4\text{ mm}}{4} = 6.35\text{ mm} = \frac{127}{20}\text{ mm}$.
> $$\frac{\text{Drivers}}{\text{Driven}} = \frac{5\,L_t\,\text{TPI}_{\text{ls}}}{127} = \frac{5(2.5)(4)}{127} = \frac{50}{127}$$
> Mount a $50\text{T}$ driver on the spindle stud and the $127\text{T}$ driven gear on the lead screw (keep half-nut engaged throughout all passes).
>
> **Step 4. Thread depth, compound rest infeed, and helix angle for `M20 x 2.5`**
> $$H = \frac{\sqrt{3}}{2} p = 0.86603(2.5\text{ mm}) = 2.165\text{ mm}$$
> $$h_{\text{ext}} = 0.61343\,p = 0.61343(2.5\text{ mm}) = 1.534\text{ mm}$$
> $$d_{\text{comp}} = \frac{h_{\text{ext}}}{\cos 29.5^\circ} = \frac{1.5336\text{ mm}}{0.87036} = 1.762\text{ mm}$$
> $$D_p = D - 0.64952\,p = 20.0\text{ mm} - 0.64952(2.5\text{ mm}) = 18.376\text{ mm}$$
> $$\lambda = \arctan\left(\frac{p}{\pi D_p}\right) = \arctan\left(\frac{2.5}{\pi \times 18.376}\right) = \arctan(0.04331) = 2.48^\circ$$
>
> > [!success] Answer
> > (a) Simple train: **20T driver / 55T driven** (or 40T / 110T). (b) Compound train: **20T & 30T drivers / 60T & 45T driven**. (c) Metric train: **50T driver / 127T driven**; $h_{\text{ext}} = \mathbf{1.534\text{ mm}}$, compound rest infeed $d_{\text{comp}} = \mathbf{1.762\text{ mm}}$, helix angle $\lambda = \mathbf{2.48^\circ}$.

---

## 6. Turning machining time, MRR, power, and defect control

In [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]], cutting speed $V$, spindle rpm $N$, feed velocity $v_f = f N$, and motor power $P_m = P_c / \eta_m$ were established for single-point cutting. Here we apply them to full multi-pass lathe cycles: straight turning, boring, facing, and threading *(Groover Ch. 21; MDSP Ref. p. 62)*.

![[ltt-06-turning-time-mrr-passes.webp|560]]
*Figure 6.1: Left: multi-pass cylindrical turning geometry with approach $A$, cut length $L$, and overtravel $O$. Right: spindle speed $N = 1000V/(\pi D)$ versus workpiece diameter across HSS and carbide cutting speeds, with Worked Example 5 passes marked. Computed in Python.*

### 6.1 Turning, boring, facing, and threading time

> [!info] Lathe machining time equations
> - **Single-pass straight turning or boring** (cut length $L$, approach $A$, overtravel $O$):
>   $$t_m = \frac{L + A + O}{f N}$$
> - **Multi-pass turning** from $D_1$ to $D_2$ with maximum radial depth of cut $d_{\max}$:
>   $$n_p = \left\lceil \frac{D_1 - D_2}{2 d_{\max}} \right\rceil, \qquad t_{\text{total}} = \sum_{i=1}^{n_p} \frac{L + A + O}{f N_i}$$
>   If spindle speed $N$ stays constant across all passes, $t_{\text{total}} = n_p \frac{L + A + O}{f N}$. If $N_i$ is increased after each pass to maintain constant cutting speed $V$ at the shrinking diameter $D_i$, compute each pass time separately.
> - **Facing at constant spindle rpm $N$:**
>   $$t_{\text{face}} = \frac{D/2 + A}{f N} \quad (\text{solid bar}) \qquad\text{or}\qquad t_{\text{face}} = \frac{(D_o - D_i)/2 + A}{f N} \quad (\text{hollow tube})$$
> - **Single-point thread cutting** ($n_{\text{passes}}$ total cutting passes at lead $L_t$ and threading speed $N_{\text{thread}}$):
>   $$t_{\text{thread}} = n_{\text{passes}} \left(\frac{L + A + O}{L_t N_{\text{thread}}}\right)$$
> *(Groover Ch. 21; Kalpakjian & Schmid Ch. 23; MDSP Ref. p. 62)*

### 6.2 Exact vs. approximate turning MRR and surface finish

For shallow cuts ($d_{\text{cut}} \ll D_1$), the shop approximation from [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]] gives $\text{MRR}_{\text{approx}} = 1000 V f d_{\text{cut}}$ ($\text{mm}^3/\text{min}$, with $V$ in $\text{m/min}$ at outer diameter $D_1$). For deep roughing cuts where $d_{\text{cut}}$ is a noticeable fraction of $D_1$, the exact annular volume swept per minute uses the **mean diameter** $D_{\text{avg}} = \frac{D_1 + D_2}{2} = D_1 - d_{\text{cut}}$:

$$\text{MRR}_{\text{exact}} = \frac{\pi}{4}\left(D_1^2 - D_2^2\right) f N = \pi D_{\text{avg}} d_{\text{cut}} f N$$

Because $D_1 > D_{\text{avg}}$, the outer-diameter approximation overestimates true MRR by the fraction $\frac{d_{\text{cut}}}{D_1 - d_{\text{cut}}}$. Always convert $\text{MRR}$ to $\text{mm}^3/\text{s}$ (divide by $60$) before multiplying by specific cutting energy $u$ ($\text{J/mm}^3$) to compute cutting power $P_c = u \cdot \text{MRR}$ and required motor power $P_m = P_c / \eta_m$.

To verify that the selected feed $f$ meets the surface roughness drawing callout (from [[Tolerances, fits & standards]]), apply the ideal turning roughness relation derived in [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]]:

$$R_{\max} \approx \frac{f^2}{8 r_n} \qquad\text{and}\qquad R_a \approx \frac{f^2}{32 r_n}$$

> [!example] Worked Example 5. Multi-Pass Turning, Facing, Exact MRR, Motor Power, and Roughness
> **Problem.** An AISI 1045 steel bar ($u = 2.4\text{ J/mm}^3$) of initial diameter $D_1 = 60\text{ mm}$ is turned down to $D_2 = 48\text{ mm}$ over a length $L = 240\text{ mm}$ (combined approach and overtravel $A + O = 10\text{ mm}$) using a carbide insert with nose radius $r_n = 0.80\text{ mm}$ at $V = 100\text{ m/min}$, feed $f = 0.25\text{ mm/rev}$, and maximum depth of cut $d_{\max} = 3.0\text{ mm}$. Machine drive efficiency is $\eta_m = 0.80$. Find: (a) number of passes and total turning time if spindle speed is readjusted to maintain $V = 100\text{ m/min}$ on each pass, (b) time to face one end of the finished $48\text{ mm}$ shaft ($A_{\text{face}} = 2\text{ mm}$, $V = 100\text{ m/min}$ at OD), (c) exact vs. approximate MRR and required motor power during Pass 1, and (d) ideal surface roughness $R_{\max}$ and $R_a$. *(Board-style example based on Groover Ch. 21 and MDSP Ref. p. 62)*
>
> **Basis.** Two equal radial passes ($60 \to 54 \to 48\text{ mm}$); constant $V$ updated at the start diameter of each pass; constant rpm during facing.
>
> **Step 1. Number of passes and total turning time (Part a)**
> $$n_p = \frac{D_1 - D_2}{2 d_{\max}} = \frac{60\text{ mm} - 48\text{ mm}}{2(3.0\text{ mm})} = 2\text{ passes} \quad (d_{\text{cut}} = 3.0\text{ mm each})$$
> Pass 1 ($60\text{ mm} \to 54\text{ mm}$):
> $$N_1 = \frac{1000 V}{\pi D_1} = \frac{1000(100\text{ m/min})}{\pi(60\text{ mm})} = 530.52\text{ rpm}$$
> $$t_1 = \frac{L + A + O}{f N_1} = \frac{240 + 10\text{ mm}}{(0.25\text{ mm/rev})(530.52\text{ rpm})} = 1.885\text{ min} = 113.1\text{ s}$$
> Pass 2 ($54\text{ mm} \to 48\text{ mm}$):
> $$N_2 = \frac{1000 V}{\pi (54\text{ mm})} = 589.46\text{ rpm}$$
> $$t_2 = \frac{250\text{ mm}}{(0.25\text{ mm/rev})(589.46\text{ rpm})} = 1.696\text{ min} = 101.8\text{ s}$$
> $$t_{\text{turn}} = t_1 + t_2 = 1.885 + 1.696 = 3.581\text{ min} = 214.9\text{ s}$$
>
> **Step 2. Facing time on finished $48\text{ mm}$ end (Part b)**
> $$N_{\text{face}} = \frac{1000(100\text{ m/min})}{\pi(48\text{ mm})} = 663.15\text{ rpm}$$
> $$t_{\text{face}} = \frac{D_2/2 + A_{\text{face}}}{f N_{\text{face}}} = \frac{24 + 2\text{ mm}}{(0.25\text{ mm/rev})(663.15\text{ rpm})} = 0.157\text{ min} = 9.4\text{ s}$$
>
> **Step 3. Exact vs. approximate MRR and motor power in Pass 1 (Part c)**
> Mean diameter in Pass 1: $D_{\text{avg}} = (60 + 54)/2 = 57.0\text{ mm}$.
> $$\text{MRR}_{\text{exact}} = \pi D_{\text{avg}} d_{\text{cut}} f N_1 = \pi(57.0)(3.0)(0.25)(530.52) = 71\,250\text{ mm}^3/\text{min} = 1187.5\text{ mm}^3/\text{s}$$
> $$P_{c,\text{exact}} = u \cdot \text{MRR}_{\text{exact}} = (2.4\text{ J/mm}^3)(1187.5\text{ mm}^3/\text{s}) = 2850\text{ W} = 2.85\text{ kW}$$
> $$P_{m,\text{exact}} = \frac{P_{c,\text{exact}}}{\eta_m} = \frac{2.85\text{ kW}}{0.80} = 3.56\text{ kW}$$
> Shop approximation using outer $V$: $\text{MRR}_{\text{approx}} = 1000(100)(0.25)(3.0) = 75\,000\text{ mm}^3/\text{min}$ ($1250\text{ mm}^3/\text{s}$). That yields $P_{c,\text{approx}} = 3.00\text{ kW}$ and $P_{m,\text{approx}} = 3.75\text{ kW}$ ($+5.26\%$ conservative overestimate).
>
> **Step 4. Ideal surface roughness on finished pass (Part d)**
> $$R_{\max} \approx \frac{f^2}{8 r_n} = \frac{(0.25\text{ mm})^2}{8(0.80\text{ mm})} = 0.00977\text{ mm} = 9.77\ \mu\text{m}$$
> $$R_a \approx \frac{f^2}{32 r_n} = \frac{9.77\ \mu\text{m}}{4} = 2.44\ \mu\text{m}$$
>
> > [!success] Answer
> > (a) $n_p = \mathbf{2\text{ passes}}$, $t_{\text{turn}} = \mathbf{3.58\text{ min}}$ ($\mathbf{215\text{ s}}$). (b) $t_{\text{face}} = \mathbf{9.4\text{ s}}$ ($0.157\text{ min}$). (c) Exact $\text{MRR} = \mathbf{71.25\text{ cm}^3/\text{min}}$, $P_m = \mathbf{3.56\text{ kW}}$ (shop approximation gives $\mathbf{3.75\text{ kW}}$, $+5.3\%$). (d) $R_{\max} = \mathbf{9.77\ \mu\text{m}}$, $R_a = \mathbf{2.44\ \mu\text{m}}$.

### 6.3 Common turning defects, chatter, and dimensional control

When a turned part fails inspection, the defect pattern points directly to its mechanical root cause *(Krar Sec. 10; Kalpakjian & Schmid Ch. 23)*:

| Defect observed on workpiece | Mechanical root cause | Corrective shop action |
|---|---|---|
| **Unintended taper on straight cut** | Tailstock center out of alignment; worn bed ways near headstock; slender shaft bending away from tool | Re-align tailstock using test bar and dial indicator; add steady or follower rest; take light spring finishing pass |
| **Chatter (regular wavy marks)** | Excessive tool or workpiece overhang; loose cross-slide gibs; too large a nose radius or excessive cutting speed | Shorten tool overhang; tighten gibs; reduce nose radius or speed; add damping/steady rest |
| **Uncut pip (nub) at center of faced end** | Cutting tool set above or below spindle centerline | Re-align tool tip dead on center height against the $60^\circ$ tailstock center point |
| **Torn, rough finish on ductile steel** | Built-up edge (BUE) at low speed; dull cutting edge; excessive feed for nose radius | Raise cutting speed out of BUE zone; regrind or index insert; apply emulsion coolant; reduce feed $f$ |
| **Scored or burned tailstock center hole** | Dry dead center; thermal expansion of shaft locking the dead center too tightly | Lubricate dead center (or switch to live center); relieve tailstock quill pressure periodically during heavy roughing |

---

## 7. Self-checks

> [!question]- 1. Why is an engine lathe bed cast from gray cast iron rather than welded from mild steel plate?
> > [!success]- Answer
> > Gray cast iron has high internal **vibration damping capacity** (from its flake graphite microstructure), high compressive strength, and good wear resistance on precision-ground ways. Welded mild steel rings and transmits chatter vibrations directly into the cutting edge.

> [!question]- 2. A machinist needs to turn the outside diameter of a bronze bushing strictly concentric with its already-finished $30\text{ mm}$ bore. Which workholding device should be used, and why is "contraction mandrel" a trap answer?
> > [!success]- Answer
> > Press the bushing onto a hardened **solid (or expanding) lathe mandrel** ($\sim 1:2000$ taper) and turn it between centers so the OD is generated coaxial with the bore. Standard mandrel types are solid, expanding, gang, and taper; a "contraction mandrel" does not exist.

> [!question]- 3. While facing a steel shaft, an uncut cylindrical nub remains at the exact center of the face. What caused it, and what happens to effective rake and clearance if a turning tool is set above center?
> > [!success]- Answer
> > The tool tip was not set **dead on center height** (above or below center leaves a nub). Setting a turning tool **above center ($+h$)** tilts the tangent plane by $\theta = \arcsin(2h/D)$, which **increases effective rake** ($\alpha_0 + \theta$) and **decreases effective clearance** ($\gamma_0 - \theta$). That loss of clearance risks flank rubbing.

> [!question]- 4. A shaft of total length $L = 400\text{ mm}$ between centers needs a tapered section of length $l = 100\text{ mm}$ reducing from $D = 50\text{ mm}$ to $d = 40\text{ mm}$. What is the required tailstock set-over $S$, and what error occurs if a student mistakenly uses $l$ instead of $L$?
> > [!success]- Answer
> > $S = \frac{L(D - d)}{2l} = \frac{400(50 - 40)}{2(100)} = \mathbf{20.0\text{ mm}}$. Using $l = 100\text{ mm}$ instead of $L = 400\text{ mm}$ yields $5.0\text{ mm}$ (only one-quarter of the true offset), which cuts a taper four times too shallow.

> [!question]- 5. A double-start metric thread has a pitch of $p = 2.0\text{ mm}$ and must be cut on a lathe with a $4\text{ TPI}$ inch lead screw. What change-gear ratio is required, and should the half-nut be opened between passes?
> > [!success]- Answer
> > For a double-start thread ($k = 2$), the **lead** is $L_t = 2(2.0\text{ mm}) = 4.0\text{ mm}$. Lead of the $4\text{ TPI}$ lead screw is $25.4/4 = 6.35\text{ mm}$. Ratio $= \frac{5(4.0)(4)}{127} = \mathbf{\frac{80}{127}}$ ($80\text{T}$ driver, $127\text{T}$ driven). **Never open the half-nut** when cutting metric threads on an inch lead screw; retract the tool and reverse the spindle instead.

> [!question]- 6. How long does it take to face the solid end of an $80\text{ mm}$ diameter bar at $N = 400\text{ rpm}$ and $f = 0.20\text{ mm/rev}$ (neglect approach)?
> > [!success]- Answer
> > Radial travel to the centerline is $D/2 = 40\text{ mm}$, so $t_{\text{face}} = \frac{40\text{ mm}}{(0.20\text{ mm/rev})(400\text{ rpm})} = \mathbf{0.50\text{ min}} = \mathbf{30\text{ s}}$. (Using full diameter $80\text{ mm}$ doubles the answer by mistake.)

> [!question]- 7. Why does a $60^\circ$ single-point threading tool use a compound rest swiveled to $29^\circ$ to $29.5^\circ$ instead of feeding straight in radially at $0^\circ$?
> > [!success]- Answer
> > Feeding at $29^\circ$ to $29.5^\circ$ forces the **leading cutting edge** to do nearly all the cutting while the trailing edge takes only a light skimming cut. Straight radial infeed cuts on both flanks at once and triggers colliding chips, high radial force, and chatter.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Turning, Boring, and Facing Time (Single & Multi-Pass)
- **Spot it:** Given diameter(s) $D_1, D_2$, cutting speed $V$, feed $f$, length $L$ (plus approach $A$/overtravel $O$), and optional max depth of cut $d_{\max}$; asks for $N$, pass count $n_p$, or machining time $t_m$.
- **3-Minute Steps:**
  1. Compute $N = \frac{1000 V}{\pi D}$ (SI: $V$ in $\text{m/min}$, $D$ in $\text{mm}$) or $N = \frac{12 V}{\pi D}$ (US: $V$ in $\text{fpm}$, $D$ in $\text{in}$).
  2. For multi-pass turning, find $n_p = \lceil (D_1 - D_2)/(2 d_{\max}) \rceil$.
  3. Straight turning/boring: $t_m = (L + A + O)/(f N)$ per pass. Facing a solid bar: $t_{\text{face}} = (D/2 + A)/(f N)$.
  4. Multiply minutes by $60$ if choices are in seconds.
- **Traps & conventions:** Dividing by $D$ instead of $D/2$ in facing; forgetting factor of $2$ between diameter reduction $(D_1 - D_2)$ and radial depth of cut $d_{\text{cut}}$; forgetting to update $N$ per pass when constant $V$ is specified.
- **Sanity check:** Facing a $50\text{ mm}$ bar takes only $25\text{ mm}$ of radial travel, much shorter than turning a $200\text{ mm}$ length at the same feed and rpm.

### Pattern 2: Taper Geometry, Tailstock Set-Over, and Standard Tapers
- **Spot it:** Given $D$, $d$, tapered length $l$, and total bar length $L$ (or Jarno/Morse/B&S taper number); asks for taper ratio, TPF, half-angle $\alpha$, or tailstock offset $S$.
- **3-Minute Steps:**
  1. Taper per unit length $T = (D - d)/l$; US $\text{TPF} = 12(D - d)/l$.
  2. Half-angle $\alpha = \arctan\left(\frac{D - d}{2l}\right)$; included angle $= 2\alpha$.
  3. Tailstock set-over: $S = \frac{L(D - d)}{2l} = \frac{L \cdot \text{TPF}}{24}$ (or exact $S = L\sin\alpha$).
  4. For Jarno #$N$: $D = N/8$, $d = N/10$, $l = N/2$ (in inches), $\text{TPF} = 0.600\text{ in/ft}$.
- **Traps & conventions:** Putting tapered length $l$ instead of **total bar length $L$** in the numerator of $S$; forgetting the factor of $2$ in $\tan\alpha = (D-d)/(2l)$ (gives included angle instead of half-angle).
- **Sanity check:** For a full-length taper ($L = l$), $S = (D - d)/2$ (half the diameter difference); when $L > l$, $S$ must be strictly larger than $(D - d)/2$.

### Pattern 3: Screw Thread Change Gears and Compound Infeed
- **Spot it:** Given work thread TPI or metric pitch $p$ (and number of starts $k$) plus lathe lead screw TPI or pitch; asks for driver/driven gears, compound infeed $d_{\text{comp}}$, or helix angle $\lambda$.
- **3-Minute Steps:**
  1. Compute thread lead $L_t = k p$ (or $k / \text{TPI}_{\text{work}}$).
  2. Inch-on-inch: $\frac{\text{Drivers}}{\text{Driven}} = \frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}}$ (multiply by $k$ for $k$-start). Metric-on-inch: $\frac{\text{Drivers}}{\text{Driven}} = \frac{5\,L_t\,\text{TPI}_{\text{ls}}}{127}$.
  3. Scale numerator and denominator to match available gear teeth (factor into two ratios for a compound train if needed).
  4. Compound infeed for $60^\circ$ ISO external thread: $h_{\text{ext}} = 0.61343\,p$, $d_{\text{comp}} = h_{\text{ext}} / \cos 29.5^\circ$.
- **Traps & conventions:** Inverting the TPI ratio (always lead screw TPI on top, work TPI on bottom); using pitch $p$ instead of lead $L_t = k p$ on multi-start threads; forgetting that $d_{\text{comp}} > h_{\text{ext}}$.
- **Sanity check:** Cutting a finer thread (more TPI than lead screw) requires a **slower** lead screw, so $\text{Drivers} < \text{Driven}$ (ratio $< 1$).

### Pattern 4: Turning MRR, Motor Power, and Center-Height / Roughness Checks
- **Spot it:** Given $D_1, D_2$ (or $d_{\text{cut}}$), $V, f, u, \eta_m$, tool nose radius $r_n$, or center-height error $h$.
- **3-Minute Steps:**
  1. Exact MRR: $\text{MRR} = \pi D_{\text{avg}} d_{\text{cut}} f N / 60$ ($\text{mm}^3/\text{s}$); shop approx: $1000 V f d_{\text{cut}} / 60$.
  2. Cutting power $P_c = u \cdot \text{MRR}$ ($\text{W}$); motor power $P_m = P_c / \eta_m$.
  3. Ideal roughness: $R_{\max} \approx f^2/(8 r_n)$, $R_a \approx f^2/(32 r_n)$ (multiply mm by $1000$ for $\mu\text{m}$).
  4. Center-height shift: $\theta = \arcsin(2h/D)$; above center adds $\theta$ to rake and subtracts $\theta$ from clearance.
- **Traps & conventions:** Forgetting to divide $\text{mm}^3/\text{min}$ by $60$ before multiplying by $u$ ($\text{J/mm}^3$); multiplying instead of dividing by $\eta_m$.
- **Sanity check:** $P_m > P_c$ always; exact MRR is always slightly smaller than $1000 V_{\text{outer}} f d_{\text{cut}}$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / notes |
|---|---|---|
| Swing over bed | $\text{Swing} = 2 H_c$ | $H_c$ = center height above bed ways |
| Radial depth of cut | $d_{\text{cut}} = \frac{D_1 - D_2}{2}$ | Half the diameter reduction |
| Center-height angular shift | $\theta = \arcsin\left(\frac{2h}{D}\right)$ | Above center ($+h$): $\alpha_{\text{eff}} = \alpha_0 + \theta$, $\gamma_{\text{eff}} = \gamma_0 - \theta$ |
| Taper per unit length & TPF | $T = \frac{D - d}{l}$, $\quad \text{TPF} = 12\left(\frac{D - d}{l}\right)$ | $D$ large dia, $d$ small dia, $l$ taper length |
| Taper half-angle | $\tan\alpha = \frac{D - d}{2l} = \frac{T}{2} = \frac{\text{TPF}}{24}$ | Included angle $= 2\alpha$ |
| Tailstock set-over (offset) | $S = \frac{L(D - d)}{2l} = \frac{L \cdot \text{TPF}}{24}$ (exact: $L\sin\alpha$) | $L$ = **total bar length** between centers |
| Jarno taper #$N$ | $D = \frac{N}{8}$, $\quad d = \frac{N}{10}$, $\quad l = \frac{N}{2}$ | All in inches; $\text{TPF} = 0.600\text{ in/ft}$ |
| Thread lead & helix angle | $L_t = k p$, $\quad \tan\lambda = \frac{L_t}{\pi D_p}$ | $k$ = number of starts, $D_p$ = pitch diameter |
| ISO $60^\circ$ thread depth | $H = 0.86603\,p$, $\quad h_{\text{ext}} = 0.61343\,p$ | $D_p = D - 0.64952\,p$ |
| Compound rest thread infeed | $d_{\text{comp}} = \frac{h_{\text{ext}}}{\cos 29.5^\circ} \approx 1.149\,h_{\text{ext}}$ | Compound swiveled $29^\circ$ to $29.5^\circ$ |
| Change-gear ratio (inch) | $\frac{\text{Drivers}}{\text{Driven}} = \frac{L_t}{L_{\text{ls}}} = \frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}}$ (single-start) | Multiply by $k$ for $k$-start thread |
| Change-gear ratio (metric on inch) | $\frac{\text{Drivers}}{\text{Driven}} = \frac{5\,L_t\,\text{TPI}_{\text{ls}}}{127}$ | $L_t$ in mm; uses 127T transposing gear |
| Spindle rpm (SI / US) | $N = \frac{1000 V}{\pi D}$ (SI); $\quad N = \frac{12 V}{\pi D} \approx \frac{4V}{D}$ (US) | $V$ in m/min or fpm; $D$ in mm or in |
| Turning / boring time | $t_m = \frac{L + A + O}{f N}$ | Multi-pass: $n_p = \lceil (D_1 - D_2)/(2 d_{\max}) \rceil$ |
| Facing time (constant rpm) | $t_{\text{face}} = \frac{D/2 + A}{f N}$ (solid); $\quad \frac{(D_o - D_i)/2 + A}{f N}$ (tube) | Radial travel is half the diameter |
| Threading cutting time | $t_{\text{thread}} = n_{\text{passes}}\left(\frac{L + A + O}{L_t N_{\text{thread}}}\right)$ | $N_{\text{thread}} \approx \frac{1}{3}$ to $\frac{1}{2}$ of turning rpm |
| Turning MRR (exact vs. shop) | $\text{MRR}_{\text{exact}} = \pi D_{\text{avg}} d_{\text{cut}} f N$; $\quad \text{MRR}_{\text{approx}} \approx 1000 V f d_{\text{cut}}$ | $\text{mm}^3/\text{min}$; divide by $60$ for $\text{mm}^3/\text{s}$ |
| Cutting & motor power | $P_c = u \cdot \text{MRR}$, $\quad P_m = \frac{P_c}{\eta_m}$ | $u$ in $\text{J/mm}^3$, $\text{MRR}$ in $\text{mm}^3/\text{s}$, $P_c$ in W |
| Ideal turning roughness | $R_{\max} \approx \frac{f^2}{8 r_n}$, $\quad R_a \approx \frac{f^2}{32 r_n}$ | Same length unit as $f$ and $r_n$ |

---

## Appendix B. Board traps

1. **Using tapered length $l$ instead of total bar length $L$ in tailstock set-over:** Because the lathe centers grip the ends of the entire workpiece, $S = \frac{L(D-d)}{2l}$ always uses total length $L$ in the numerator.
2. **Confusing half-angle $\alpha$ with included angle $2\alpha$:** Both the compound rest swivel and the taper attachment are set to the **half-angle $\alpha$** ($\tan\alpha = (D-d)/(2l)$), never the full included angle.
3. **Picking "contraction mandrel" as a valid mandrel type:** Standard lathe mandrels are solid (plain), expanding, gang, and taper; contraction mandrel is a classic distractor.
4. **Calling knurling a metal-cutting operation:** Knurling is **cold plastic forming** with no chips, and it slightly **increases** the shaft's outside diameter.
5. **Using full diameter $D$ instead of radius $D/2$ in facing time:** On a solid bar, the tool stops at the centerline, so its cutting travel is the radius $D/2$ plus approach $A$.
6. **Inverting the thread change-gear ratio:** $\frac{\text{Drivers}}{\text{Driven}} = \frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}}$. Cutting a finer thread (higher TPI) slows the lead screw down (ratio $< 1$).
7. **Forgetting the number of starts $k$ on multiple-start threads:** Change gears and threading time depend on **lead $L_t = k p$** rather than pitch $p$.
8. **Disengaging the half-nut when cutting metric threads on an inch lead screw:** Always keep the half-nut locked and reverse the spindle between passes, or phase synchronization is lost permanently.
9. **Using the lead screw for routine longitudinal turning:** Routine feeds must use the **feed rod**; the lead screw is reserved strictly for thread cutting to preserve its pitch accuracy.
10. **Confusing steady rest and follower rest jaws and mounting:** Steady rest has **3 jaws** and bolts to the **bed** (stationary); follower rest has **2 jaws** and bolts to the **saddle** (travels with the tool).
11. **Confusing depth of cut with diameter reduction:** Turning a $50\text{ mm}$ bar to $44\text{ mm}$ is a $6\text{ mm}$ diameter reduction but only a **$3\text{ mm}$ radial depth of cut**.
12. **Assuming swing over bed equals center height:** Swing over bed is the maximum workpiece **diameter**, which is **twice** the center height ($2 H_c$).

---

## Appendix C. Source index and figure specifications

### Source Index

| Source | Chapters / Pages | Mapped Pack Sections |
|---|---|---|
| Krar, S. F., Gill, A. R. & Smid, P., *Technology of Machine Tools* (8th ed.) | Sec. 10 (Engine Lathe Construction, Workholding, Operations, Taper Turning, Thread Cutting) | Sections 1–6, Worked Examples 1–4 |
| Groover, M. P., *Fundamentals of Modern Manufacturing* (7th ed.) | Ch. 21 (Turning, Lathe Variants, Machining Time, MRR, Boring) | Sections 1, 3, 6, Worked Example 5 |
| Kalpakjian, S. & Schmid, S. R., *Manufacturing Engineering and Technology* (8th ed.) | Ch. 23 (Lathe Types, Center Height, Turning Mechanics, Defects) | Sections 1, 3, 6 |
| Oberg, E. et al., *Machinery's Handbook* (31st ed.) | Standard Tapers (Morse, B&S, Jarno, ASA), Screw Thread Geometry, Change Gears, Turning Speeds | Sections 1, 4, 5, Worked Examples 3–4, Appendix A |
| Chapman, W. A. J., *Workshop Technology* (Part 2) | Centre Lathe Construction, Mandrels, Center-Height Effect, Taper Turning, Screw Cutting | Sections 1–5, Worked Examples 2, 4 |
| *Machine Design with Machine Shop Practice References* | Lec24: Machine Shop Practice (p. 62) | Sections 4, 6, Worked Examples 3, 5, Appendix A |

### Figure Specifications (`Images/`)

| Figure File | Section | Description |
|---|---|---|
| `ltt-01-engine-lathe-anatomy.webp` | Section 1.1 | Front elevation of engine lathe principal assemblies (bed, headstock, quick-change gearbox, carriage/apron, tailstock, feed rod, lead screw) and end view showing center height $H_c$, swing over bed, and swing over cross-slide |
| `ltt-02-workholding-and-rests.webp` | Section 2.1 | Four-panel workholding diagram: (a) 3-jaw universal vs. 4-jaw independent chuck, (b) between-centers mounting with bent-tail lathe dog, (c) solid tapered mandrel for concentric OD turning, and (d) 3-jaw steady rest vs. 2-jaw follower rest |
| `ltt-03-lathe-operations-center-height.webp` | Section 3.1 | Left panel: six standard lathe operations (turning, facing, boring, grooving/parting, chamfering, knurling) with feed vectors; right panel: geometry of tool center-height error ($+h$) shifting effective rake and clearance by $\theta = \arcsin(2h/D)$ |
| `ltt-04-taper-turning-methods.webp` | Section 4.1 | Left panel: top view of tailstock set-over geometry ($L$, $l$, $D$, $d$, offset $S$, half-angle $\alpha$); right panel: compound rest swivel for short steep tapers and taper attachment guide bar for production tapers |
| `ltt-05-thread-cutting-kinematics.webp` | Section 5.1 | Left panel: ISO/Unified $60^\circ$ external thread profile ($p$, $h_{\text{ext}} = 0.6134p$, pitch diameter $D_p$) with $29.5^\circ$ compound rest infeed vector; right panel: spindle-to-lead-screw compound change-gear train with 127-tooth transposing gear and split half-nut |
| `ltt-06-turning-time-mrr-passes.webp` | Section 6.1 | Left panel: multi-pass turning cross-section ($D_1$, $D_2$, $d_{\text{cut}}$, $A$, $L$, $O$) and facing travel; right panel: spindle speed $N = 1000V/(\pi D)$ versus workpiece diameter across HSS and carbide speeds with Worked Example 5 passes plotted |
