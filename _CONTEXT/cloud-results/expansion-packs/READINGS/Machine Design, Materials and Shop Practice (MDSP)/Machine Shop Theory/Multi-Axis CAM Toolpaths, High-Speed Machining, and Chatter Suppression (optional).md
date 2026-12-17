---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
subtopic:
  - "Multi-axis CNC & CAM toolpaths"
  - "High-speed machining & chip thinning"
  - "Regenerative chatter & stability lobes"
concepts:
  - ISO 841 rotary axes (A, B, C) and 5-axis machine kinematics (trunnion, swivel-head, mixed)
  - 3+2 indexed positioning versus simultaneous 5-axis machining and gimbal-lock singularities
  - Tool Center Point Control (TCPC / RTCP, G43.4), inverse time feed (G93), and chordal sagitta tolerance
  - ball-nose cusp height, effective cutting diameter under lead/tilt angles, and surface finish geometry
  - High-Speed Machining (HSM), Salomon thermal-mechanical regime, and HSK-A versus steep-taper toolholders
  - Radial Chip Thinning (RCT), engagement angle, and constant-engagement trochoidal milling
  - forced versus self-excited regenerative chatter and chip-thickness phase lag
  - Stability Lobe Diagram (SLD), critical axial depth of cut, tap-test FRF, and lobe sweet-spot spindle speeds
  - chatter suppression via variable-helix tools, Spindle Speed Variation (SSV), tuned mass dampers, and overhang stiffness
sources:
  - "Altintas, Y., Manufacturing Automation: Metal Cutting Mechanics, Machine Tool Vibrations, and CNC Design, 2nd ed., Ch. 3, Ch. 4, & Ch. 10"
  - "Schmitz, T. L. & Smith, K. S., Machining Dynamics: Frequency Response to Improved Productivity, 2nd ed., Ch. 3, Ch. 4, & Ch. 5"
  - "Tlusty, J., Manufacturing Processes and Equipment, Ch. 9 & Ch. 12"
  - "Groover, M. P., Fundamentals of Modern Manufacturing, 7th ed., Ch. 21 & Ch. 39"
  - "Kalpakjian, S. & Schmid, S. R., Manufacturing Engineering and Technology, 8th ed., Ch. 23–25"
  - "ISO 841:2001 (Industrial automation systems and integration — Numerical control of machines — Coordinate system and motion nomenclature)"
  - "ISO 1940-1 / ISO 21940-11 (Mechanical vibration — Rotor balance quality requirements)"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - multi-axis-cam
  - high-speed-machining
  - chatter-suppression
  - stability-lobe-diagram
  - reading-pack
needs:
  - "[[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals]]"
---

# Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional)

> [!abstract] Overview
> - **Section 1** extends the 3-axis CNC coordinate system to 5-axis rotary kinematics ($A, B, C$), machine topologies (trunnion, swivel-head, mixed), `3+2` versus simultaneous contouring, Tool Center Point Control (`G43.4` RTCP), inverse time feed (`G93`), and gimbal-lock singularities (Worked Example 1).
> - **Section 2** models multi-axis CAM toolpath geometry, covering ball-nose effective cutting diameter under lead/tilt angles, scallop (cusp) height versus stepover, chordal sagitta tolerance, and spline interpolation (Worked Example 2).
> - **Section 3** examines High-Speed Machining (HSM) thermal partitioning, centrifugal bore expansion in `7:24` steep tapers versus `HSK-A` dual-contact spindles, and ISO 1940-1 rotor balancing (Worked Example 3).
> - **Section 4** derives Radial Chip Thinning (RCT) compensation and compares corner engagement spikes in conventional pocketing against constant-engagement trochoidal toolpaths (Worked Example 4).
> - **Section 5** develops the physics of regenerative chatter, chip-thickness phase lag, tap-test Frequency Response Functions (FRF), and Stability Lobe Diagrams (SLD) (Worked Example 5).
> - **Section 6** covers practical chatter suppression methods: stability lobe speed selection, Spindle Speed Variation (SSV), variable-pitch and variable-helix cutters, cantilever overhang stiffness scaling, and tuned mass dampers (Worked Example 6).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Multi-axis kinematics and CNC interpolation follow Yusuf Altintas, *Manufacturing Automation* (2nd ed., Ch. 10), cited as *(Altintas Ch. n)*; Mikell P. Groover, *Fundamentals of Modern Manufacturing* (7th ed., Ch. 39), cited as *(Groover Ch. n)*; and ISO 841:2001, cited as *(ISO 841)*. High-speed machining, chip thinning, and toolholder dynamics follow Jiri Tlusty, *Manufacturing Processes and Equipment* (Ch. 9 and 12), cited as *(Tlusty Ch. n)*; Serope Kalpakjian and Steven R. Schmid, *Manufacturing Engineering and Technology* (8th ed., Ch. 23 to 25), cited as *(Kalpakjian & Schmid Ch. n)*; and ISO 1940-1 / ISO 21940-11, cited as *(ISO 1940-1)*. Machining dynamics, tap testing, and Stability Lobe Diagrams follow Tony L. Schmitz and K. Scott Smith, *Machining Dynamics* (2nd ed., Ch. 3 to 5), cited as *(Schmitz & Smith Ch. n)*, alongside *(Altintas Ch. 3–4)*.

**How to read this pack.** Sections 1 and 2 extend standard 3-axis G-code programming into 5-axis surface machining. Sections 3 and 4 connect high-rpm spindle hardware to CAM stepover and feed-rate programming. Sections 5 and 6 treat the vibration physics that limits metal removal rates on every milling machine. Work through each example in order before attempting Section 7.

**Assumed background.** This pack builds directly on the right-hand coordinate axes ($X, Y, Z$), up versus down milling mechanics, milling spindle speed $N = 1000 V / (\pi D)$, table feed rate $f_m = f_t n_t N$, and ISO/EIA G-code and M-code fundamentals established in [[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals]].

---

## 1. Multi-axis CNC kinematics and rotary coordinate systems

### 1.1 ISO 841 rotary axes and 5-axis machine topologies

A standard 3-axis vertical machining center moves a rigid tool along three orthogonal translations ($X, Y, Z$) while keeping the spindle axis fixed perpendicular to the work table. That fixed orientation forces deep pockets or undercut turbine blades to be machined with long, slender tools or multiple manual re-clampings. Adding two rotary axes lets the controller tilt either the workpiece or the spindle head so a shorter, stiffer cutter approaches any surface normal directly *(Altintas Ch. 10; Kalpakjian & Schmid Ch. 25)*.

Under **ISO 841**, rotary axes follow the Right-Hand Rule around the three primary linear axes *(ISO 841; Groover Ch. 39)*:
- **$A$-axis:** Rotation about the **$X$-axis**.
- **$B$-axis:** Rotation about the **$Y$-axis**.
- **$C$-axis:** Rotation about the **$Z$-axis**.

> [!info] 5-axis kinematic configurations
> **5-axis machining centers** arrange the two rotary axes on the workpiece side, the spindle side, or one on each:
> 1. **Table-Table (Trunnion):** Both rotary axes sit under the workpiece (commonly $A$-$C$ or $B$-$C$). The spindle stays vertical and rigid, but part mass and envelope are limited by trunnion torque and table swing clearance.
> 2. **Head-Head (Swivel / Fork Head):** Both rotary axes sit inside the spindle head while the work table stays stationary. Heavy aerospace frames or large dies sit securely on the bed, though the articulated head has lower structural stiffness at full extension.
> 3. **Mixed Head-Table:** One rotary axis tilts the spindle head (typically $B$) and the other rotates the workpiece table (typically $C$). This configuration balances part weight capacity against head overhang.
>
> *(Altintas Ch. 10; Kalpakjian & Schmid Ch. 25)*

![[mac-01-5axis-kinematics-rtcp.webp|560]]
*Left: ISO 841 right-hand rotary axes (A, B, C) and the three 5-axis structural topologies. Right: Tool Center Point Control (G43.4 RTCP) shifting linear axes so the tool tip stays fixed on the workpiece surface during rotary tilt. Drawn from ISO 841 and Altintas Ch. 10.*

> [!tip] Quick fact
> - **ISO 841 rotary mapping:** $A$ rotates around $X$, $B$ rotates around $Y$, and $C$ rotates around $Z$.
> - A **trunnion (table-table)** machine keeps the spindle head fixed for maximum cutting rigidity on compact, intricate parts.
> - A **head-head** machine keeps the table stationary so heavy workpieces do not overload rotary servo drives.

### 1.2 3+2 indexed positioning versus simultaneous 5-axis machining

Multi-axis CAM toolpaths fall into two distinct operating modes *(Kalpakjian & Schmid Ch. 25; Altintas Ch. 10)*:

- **3+2 (positional) machining:** The rotary axes index the part or head to a fixed tilt angle, clamp hydraulically or mechanically, and execute a conventional 3-axis $XYZ$ toolpath in the tilted work plane (`G68.2` tilted working plane on Fanuc-style controls). Because the rotary axes remain locked during cutting, 3+2 setups deliver higher rigidity, simpler post-processing, and no rotary servo lag.
- **Simultaneous 5-axis machining:** All five axes ($X, Y, Z$, plus two rotary axes) interpolate continuously at every block. Simultaneous motion is required for ruled surfaces, impeller blades, and swarf (flank) milling where the tool axis vector must track changing surface curvature without colliding with adjacent walls.

### 1.3 Tool Center Point Control (RTCP), inverse time feed, and singularities

When a rotary axis tilts by an angle $\theta$ on a 5-axis machine, the physical pivot point (the intersection of the rotary axes) sits at a **gauge length** $L_g$ away from the tool tip. Without kinematic compensation, rotating the spindle head or trunnion swings the tool tip along a large circular arc through space and gouges the workpiece.

> [!info] Tool Center Point Control (TCPC / RTCP)
> **Tool Center Point Control (TCPC)**, also called **Rotational Tool Center Point (RTCP)** (`G43.4` or `G43.5` on Fanuc/Haas, `TRAORI` on Siemens, `M128` on Heidenhain), instructs the Machine Control Unit (MCU) to compute real-time trigonometric offsets from the pivot-to-tip kinematics. As the rotary axis tilts by $\theta$, the MCU simultaneously drives the linear $X, Y, Z$ axes to cancel the swing so the **tool tip remains locked on the programmed workpiece coordinate** *(Altintas Ch. 10)*.

When linear and rotary axes move together in simultaneous 5-axis contouring, a standard linear feed rate `G94` ($\text{mm/min}$) applies only to Cartesian axes and can cause wild surface-speed swings when a rotary axis makes a large angular sweep over a tiny linear distance. Controllers therefore switch to **Inverse Time Feed (`G93`)**, where the programmed $F$ word specifies the reciprocal of the block execution time in $\text{min}^{-1}$:

$$F_{\text{G93}} = \frac{1}{t_{\text{block}}} = \frac{f_m}{\Delta s} \quad (\text{min}^{-1})$$

where $t_{\text{block}}$ is the block duration ($\text{min}$), $f_m$ is the target tool-tip surface feed ($\text{mm/min}$), and $\Delta s$ is the 3D arc length traveled by the tool tip ($\text{mm}$).

Every two-axis spherical wrist ($A$-$C$ or $B$-$C$) also suffers from a **kinematic singularity (gimbal lock)** when the tool axis passes directly through the primary rotary pole (for example, $A = 0^\circ$ or $B = 0^\circ$ on a $C$-axis machine). Near the pole, a tiny lateral tilt of the tool vector forces the $C$-axis rotary table to spin rapidly by $180^\circ$ in a fraction of a second, which triggers servo following errors or gouges the surface. CAM programmers avoid singularities by tilting the part slightly off-pole or activating tool-vector smoothing in the post-processor *(Altintas Ch. 10)*.

> [!tip] Quick fact
> - **`G43.4` / `G43.5`** activates RTCP so the programmed $(X, Y, Z)$ coordinates always track the tool tip rather than the spindle gauge line.
> - **`G93` (Inverse Time Feed)** sets $F = 1 / t_{\text{block}}$ ($\text{min}^{-1}$) and must be re-issued on every motion block in simultaneous 5-axis code.
> - **Gimbal lock** occurs near the rotary pole ($A = 0^\circ$ or $B = 0^\circ$), where a small surface-normal change commands an abrupt $180^\circ$ $C$-axis flip.

> [!example] Worked Example 1. RTCP Pivot Offset and `G93` Inverse Time Feed
> **Problem.** A 5-axis swivel-head machining center has a pivot-to-tool-tip gauge length $L_g = 120.0\text{ mm}$. (a) If the $B$-axis tilts from $0^\circ$ to $+30^\circ$ while keeping the tool tip stationary on the part surface, how far must the MCU shift the spindle pivot in $X$ and $Z$ under `G43.4` RTCP? (b) In the next simultaneous 5-axis block, the tool tip moves $\Delta s = 15.0\text{ mm}$ along a turbine blade at a desired surface feed of $f_m = 900\text{ mm/min}$. Compute the required `G93` feed word $F_{\text{G93}}$. *(Based on Altintas Ch. 10)*
>
> **Basis.** Vertical spindle at $B = 0^\circ$ points along $-Z$; positive $B$ tilt rotates the tool axis in the $XZ$ plane.
>
> **Step 1. Linear pivot compensation ($\Delta X, \Delta Z$)**
> $$\Delta X = L_g \sin\theta = (120.0\text{ mm})\sin 30^\circ = 60.00\text{ mm}$$
> $$\Delta Z = L_g (1 - \cos\theta) = (120.0\text{ mm})(1 - \cos 30^\circ) = 16.08\text{ mm}$$
>
> **Step 2. Block execution time and `G93` feed word**
> $$t_{\text{block}} = \frac{\Delta s}{f_m} = \frac{15.0\text{ mm}}{900\text{ mm/min}} = 0.01667\text{ min} \quad (1.00\text{ s})$$
> $$F_{\text{G93}} = \frac{1}{t_{\text{block}}} = \frac{1}{0.01667\text{ min}} = 60.00\text{ min}^{-1}$$
>
> > [!success] Answer
> > (a) The MCU compensates the pivot by $\Delta X = \mathbf{60.0\text{ mm}}$ and $\Delta Z = \mathbf{16.1\text{ mm}}$; (b) the inverse time feed word is **`G93 F60.0`**.

---

## 2. Multi-axis CAM toolpaths, scallop geometry, and surface quality

### 2.1 Effective cutting diameter and lead/tilt angles

In 3D sculptured-surface finishing (molds, dies, aerospace impellers), CAM toolpaths predominantly use **ball-nose end mills** because their hemispherical tip contacts curved surfaces cleanly at varying slopes. However, running a ball-nose cutter vertically ($\beta = 0^\circ$) on a flat or shallow floor places the **dead center (chisel edge)** directly on the surface. At radius $r = 0$, the peripheral cutting speed $V = \pi D N / 1000$ drops to **zero** *(Groover Ch. 21; Kalpakjian & Schmid Ch. 24)*. Instead of shearing chips cleanly, the zero-speed tip plows and smears metal. The resulting plowing action raises cutting forces and degrades surface finish.

A 5-axis toolpath eliminates dead-center rubbing by inclining the cutter axis forward by a **lead angle** $\beta$ (in the feed plane) or sideways by a **tilt angle** (perpendicular to feed). When a ball-nose cutter of nominal diameter $D$ is tilted by angle $\beta$ relative to the surface normal, the contact point shifts up the hemisphere to an **effective cutting diameter** $D_{\text{eff}}$:

$$D_{\text{eff}} = D \sin\beta$$

Notice that at $\beta = 15^\circ$, $D_{\text{eff}}$ is only $25.9\%$ of the nominal tool diameter $D$. To maintain the target cutting speed $V$ at the actual contact circle, spindle speed $N$ must be calculated from $D_{\text{eff}}$ rather than $D$, provided it does not exceed the spindle's maximum rpm *(Altintas Ch. 10)*.

![[mac-02-scallop-height-lead-angle.webp|560]]
*Left: ball-nose scallop (cusp) height h left between two parallel passes spaced by stepover p. Right: tilting the tool by lead angle β shifts contact off the zero-velocity dead center to effective diameter D_eff = D sin β. Drawn from Groover Ch. 21 and Altintas Ch. 10.*

### 2.2 Scallop (cusp) height and stepover planning

Every adjacent pass of a ball-nose end mill of radius $R = D/2$ separated by stepover distance $p$ leaves an unmachined triangular ridge called a **scallop** (or **cusp**) of height $h$. On a flat surface, exact circle-intersection geometry gives:

$$h = R - \sqrt{R^2 - \left(\frac{p}{2}\right)^2}$$

Because $p \ll R$ in finishing passes, expanding the square root yields the standard CAM parabolic approximation:

$$h \approx \frac{p^2}{8R} \implies p \approx \sqrt{8 R h}$$

If the workpiece surface itself is curved with radius $R_s$ perpendicular to the feed direction, the tool radius $R$ is replaced by an **effective radius** $R_{\text{eff}}$:

$$R_{\text{eff}} = \frac{R \cdot R_s}{R_s + R} \quad (\text{convex surface}), \qquad R_{\text{eff}} = \frac{R \cdot R_s}{R_s - R} \quad (\text{concave surface, } R_s > R)$$

On a convex ridge, the part curves away from the cutter, so scallops grow taller and require a tighter stepover $p$; inside a concave valley, the part cradles the cutter, so scallops are shorter for the same stepover.

> [!tip] Quick fact
> - Halving the stepover $p$ reduces scallop height $h$ by a factor of **$4\times$** ($h \propto p^2$), while doubling machining time.
> - **Bull-nose (corner-radius) end mills** achieve larger effective radii along flat/shallow areas than ball-nose cutters of the same diameter, so programmers can use wider stepovers for the same $h$.

### 2.3 Chordal tolerance and spline interpolation

CAM software approximates smooth CAD curves using tiny straight `G01` line segments of length $L_{\text{seg}}$. The maximum radial deviation between a circular arc of radius $R_c$ and a straight chord of length $L_{\text{seg}}$ is the **chordal tolerance (sagitta error)** $\delta$:

$$\delta = R_c - \sqrt{R_c^2 - \left(\frac{L_{\text{seg}}}{2}\right)^2} \approx \frac{L_{\text{seg}}^2}{8 R_c}$$

Setting $\delta$ too loose ($0.05\text{ mm}$) produces visible polygonal facets on the finished mold. Setting $\delta$ too tight ($0.001\text{ mm}$) floods the CNC buffer with thousands of sub-millimeter `G01` blocks per second. If the programmed feed rate outpaces the MCU's **block-processing rate** (data starvation), the axes stutter and pause momentarily at segment endpoints and leave dwell marks on the surface. High-speed controllers prevent data starvation using **look-ahead buffers** (reading hundreds of blocks ahead to smooth corner deceleration) and native **NURBS / spline interpolation** (`G05.1` AI contour control or `G06.2`), which sends smooth polynomial curves rather than segmented `G01` chords *(Altintas Ch. 10)*.

> [!example] Worked Example 2. Ball-Nose Scallop Stepover and Effective Cutting Speed
> **Problem.** A hardened mold cavity is finish-milled with a $D = 10.0\text{ mm}$ ($R = 5.0\text{ mm}$) solid-carbide ball-nose end mill. (a) What maximum stepover $p$ keeps the theoretical scallop height on a flat region at or below $h = 0.005\text{ mm}$ ($5\ \mu\text{m}$)? (b) If the 5-axis toolpath applies a $\beta = 15^\circ$ lead angle and the target cutting speed is $V = 150\text{ m/min}$, compute the effective cutting diameter $D_{\text{eff}}$ and the required spindle speed $N$. *(Based on Altintas Ch. 10 and Groover Ch. 21)*
>
> **Basis.** Flat surface ($R_s \to \infty$); parabolic scallop approximation checked against exact circle intersection.
>
> **Step 1. Stepover $p$ for $h = 0.005\text{ mm}$**
> $$p \approx \sqrt{8 R h} = \sqrt{8(5.0\text{ mm})(0.005\text{ mm})} = \sqrt{0.200} = 0.4472\text{ mm}$$
> *(Exact check: $2\sqrt{5.0^2 - (5.0 - 0.005)^2} = 0.4471\text{ mm}$; agreement within $0.02\%$.)*
>
> **Step 2. Effective cutting diameter $D_{\text{eff}}$ at $\beta = 15^\circ$**
> $$D_{\text{eff}} = D \sin\beta = (10.0\text{ mm})\sin 15^\circ = 2.588\text{ mm}$$
>
> **Step 3. Spindle speed $N$**
> $$N = \frac{1000\,V}{\pi D_{\text{eff}}} = \frac{1000(150\text{ m/min})}{\pi(2.588\text{ mm})} = 18{,}448\text{ rpm}$$
>
> > [!success] Answer
> > (a) Maximum stepover $p = \mathbf{0.447\text{ mm}}$; (b) $D_{\text{eff}} = \mathbf{2.59\text{ mm}}$, requiring $N \approx \mathbf{18{,}450\text{ rpm}}$ (nearly four times the $4{,}775\text{ rpm}$ nominal-diameter speed).

---

## 3. High-Speed Machining (HSM) physics and spindle-toolholder hardware

### 3.1 Thermal-mechanical regime and chip heat partitioning

**High-Speed Machining (HSM)** operates at cutting speeds $V$ roughly $3$ to $10$ times higher than conventional milling, typically paired with shallow radial engagements, light chip loads, and high spindle speeds ($15{,}000$ to $40{,}000+\text{ rpm}$) *(Tlusty Ch. 12; Kalpakjian & Schmid Ch. 23)*.

In 1931, Carl Salomon hypothesized that cutting temperature peaks at a critical intermediate speed and drops once speed rises far past it. Modern metal-cutting physics clarifies what actually happens: **tool-chip interface temperature does not drop below conventional levels**, and high-speed steel tools still fail rapidly at HSM speeds. Instead, above the thermal transition speed, the shear zone travels faster than heat can conduct backward into the workpiece. Up to **$75\text{--}85\%$ of the cutting heat is carried away inside the ejected chip**. Because heat leaves with the chip, the workpiece stays cool and dimensionally stable *(Tlusty Ch. 12; Kalpakjian & Schmid Ch. 23)*. Combined with lower radial cutting forces per tooth, HSM lets thin-walled aerospace ribs be machined without thermal warping or wall deflection.

> [!tip] Quick fact
> - In HSM of aluminum alloys ($V = 1000$ to $3000+\text{ m/min}$), most thermal energy leaves with the **hot chip** rather than soaking into the part.
> - **Salomon's curve** motivated early HSM research, though modern measurements show interface temperature plateaus near the workpiece melting/softening limit rather than falling sharply; HSM succeeds because **chip evacuation outpaces conduction** and **cutting forces drop**.

### 3.2 Steep-taper (`7:24`) versus `HSK-A` hollow-shank toolholders

At $20{,}000+$ rpm, centrifugal force expands the steel spindle nose radially outward. This radial expansion creates a critical failure mode on conventional `CAT` and `BT` **7:24 steep-taper** toolholders *(Tlusty Ch. 12; Altintas Ch. 10)*:

- **7:24 Steep Taper (`CAT` / `BT`):** Because the solid toolholder shank is stiffer radially than the hollow spindle nose, the spindle bore expands away from the taper while the drawbar pulls the solid cone **axially upward ($Z$-pullback)** into the widened bore. Radial contact is lost at the gauge line, runout and fretting corrosion increase, and $Z$-axis part depth drifts by $0.02\text{--}0.05\text{ mm}$.
- **HSK-A (`1:10` Hollow Shank Taper):** German standard DIN 69893 (`HSK`, *Hohlschaftkegel*) uses a short **1:10 hollow taper** with **simultaneous dual contact** on both the taper wall and the spindle flange face. As rpm rises, centrifugal force pushes the thin hollow HSK wall **outward** against the expanding spindle bore, maintaining radial contact while the flat flange face locks axial $Z$-position rigidly.

![[mac-03-hsk-vs-steep-taper-balance.webp|560]]
*Left: centrifugal bore expansion causing Z-pullback in a 7:24 steep-taper holder versus outward hollow-wall expansion and flange locking in an HSK-A dual-contact holder. Right: ISO 1940-1 allowable residual unbalance U_per versus spindle speed for G2.5 and G6.3 balance grades. Drawn from Tlusty Ch. 12 and ISO 1940-1.*

### 3.3 Rotor balancing per ISO 1940-1

Any mass asymmetry $e$ (eccentricity) in a rotating toolholder creates a centrifugal unbalance force $F_u$ that grows with the **square** of angular velocity $\omega = 2\pi N / 60$:

$$F_u = m\,e\,\omega^2 = U\,\omega^2$$

where $m$ is rotor mass ($\text{kg}$) and $U = m\,e$ is residual unbalance ($\text{kg}\cdot\text{m}$ or $\text{g}\cdot\text{mm}$). Under **ISO 1940-1 / ISO 21940-11**, rotor balance quality grade $G$ specifies the maximum permissible peripheral velocity of the mass center ($\text{mm/s}$):

$$G = e\,\omega \quad (\text{mm/s}) \implies U_{\text{per}} = \frac{1000\,m\,G}{\omega} \quad (\text{g}\cdot\text{mm})$$

with $m$ in $\text{kg}$, $G$ in $\text{mm/s}$, and $\omega$ in $\text{rad/s}$. General shop toolholders balanced to **G6.3** generate excessive radial loads on ceramic hybrid spindle bearings above $10{,}000\text{ rpm}$, so HSM spindles typically require **G2.5 at maximum operating rpm** *(ISO 1940-1; Schmitz & Smith Ch. 3)*.

> [!example] Worked Example 3. ISO 1940-1 Residual Unbalance and Bearing Force
> **Problem.** An HSK-A63 shrink-fit toolholder and carbide end mill assembly has total mass $m = 1.20\text{ kg}$ and operates at $N = 24{,}000\text{ rpm}$. Compute the permissible residual unbalance $U_{\text{per}}$ ($\text{g}\cdot\text{mm}$) and resulting centrifugal force $F_u$ ($\text{N}$) if balanced to (a) **G2.5** and (b) **G6.3**. *(Based on ISO 1940-1)*
>
> **Basis.** Single-plane static unbalance limit; $1\text{ g}\cdot\text{mm} = 10^{-6}\text{ kg}\cdot\text{m}$.
>
> **Step 1. Angular velocity $\omega$**
> $$\omega = \frac{2\pi N}{60} = \frac{2\pi(24{,}000\text{ rpm})}{60\text{ s/min}} = 2513.3\text{ rad/s}$$
>
> **Step 2. Part (a): G2.5 limit and centrifugal force**
> $$U_{\text{per},2.5} = \frac{1000\,m\,G}{\omega} = \frac{1000(1.20\text{ kg})(2.5\text{ mm/s})}{2513.3\text{ rad/s}} = 1.194\text{ g}\cdot\text{mm}$$
> $$F_{u,2.5} = (1.194 \times 10^{-6}\text{ kg}\cdot\text{m})(2513.3\text{ rad/s})^2 = 7.54\text{ N}$$
>
> **Step 3. Part (b): G6.3 limit and centrifugal force**
> $$U_{\text{per},6.3} = \frac{1000(1.20)(6.3)}{2513.3} = 3.008\text{ g}\cdot\text{mm}, \qquad F_{u,6.3} = (3.008 \times 10^{-6})(2513.3)^2 = 19.00\text{ N}$$
>
> > [!success] Answer
> > At $24{,}000\text{ rpm}$, **G2.5** restricts residual unbalance to $\mathbf{1.19\text{ g}\cdot\text{mm}}$ ($F_u = \mathbf{7.54\text{ N}}$), whereas **G6.3** permits $\mathbf{3.01\text{ g}\cdot\text{mm}}$ ($F_u = \mathbf{19.0\text{ N}}$).

---

## 4. Radial chip thinning (RCT) and constant-engagement trochoidal toolpaths

### 4.1 Radial chip thinning kinematics and RCTF

In conventional peripheral milling (where radial depth of cut $a_e \ge D/2$), each flute sweeps past the centerline of the cut, so the maximum uncut chip thickness $h_{\max}$ equals the programmed feed per tooth $f_z$. In HSM roughing, however, CAM toolpaths use small radial stepovers ($a_e \ll D/2$, often $5\%$ to $20\%$ of $D$) paired with deep axial cuts $a_p$ ($1.5 D$ to $3 D$) to keep heat in the chip and spread wear along the full flute length.

When $a_e < D/2$, the radial **engagement angle** $\phi_s$ is less than $90^\circ$:

$$\cos\phi_s = 1 - \frac{2 a_e}{D} \implies \phi_s = \arccos\!\left(1 - \frac{2 a_e}{D}\right)$$

Because the tooth exits the cut before reaching the centerline where chip thickness peaks, the actual maximum chip thickness shrinks to *(Schmitz & Smith Ch. 5; Sandvik/Kennametal HSM practice)*:

$$h_{\max} = f_z \sin\phi_s = 2\,f_z\sqrt{\frac{a_e}{D}\left(1 - \frac{a_e}{D}\right)}$$

If the programmer leaves $f_z$ unadjusted at a light $10\%$ stepover, $h_{\max}$ drops to $60\%$ of $f_z$. Below a critical minimum chip thickness (near the cutting-edge hone radius, roughly $0.01\text{--}0.02\text{ mm}$), the edge stops shearing and begins rubbing, which rapidly work-hardens austenitic stainless steels and titanium alloys and causes premature flank wear. To restore the target chip thickness $h_{\max} = f_{z,\text{target}}$, the programmed feed per tooth must be multiplied by the **Radial Chip Thinning Factor (RCTF)**:

$$\text{RCTF} = \frac{1}{\sin\phi_s} = \frac{1}{2\sqrt{\frac{a_e}{D}\left(1 - \frac{a_e}{D}\right)}} \qquad \left(\text{for } a_e < \frac{D}{2}\right)$$

$$f_{z,\text{prog}} = f_{z,\text{target}} \cdot \text{RCTF}, \qquad f_m = f_{z,\text{prog}}\,n_t\,N$$

![[mac-04-radial-chip-thinning-trochoidal.webp|560]]
*Left: radial chip thinning geometry for a_e < D/2, showing engagement angle φ_s < 90° and reduced chip thickness h_max = f_z sin φ_s. Right: sharp 90° corner engagement spike in conventional offset pocketing compared with constant-engagement trochoidal clearing. Drawn from Schmitz & Smith Ch. 5.*

### 4.2 Corner engagement spikes versus trochoidal / adaptive clearing

Conventional pocket toolpaths offset the part boundary inward using straight lines and sharp $90^\circ$ corners. When a cutter programmed for a light $10\%$ stepover ($\phi_s = 36.9^\circ$) walks into an inside $90^\circ$ corner, the wrap angle jumps abruptly toward $\phi_s = 127^\circ\text{--}180^\circ$. Combined with an RCT-boosted feed rate, that sudden $3\times$ to $5\times$ jump in radial engagement spikes cutting force, triggers violent chatter, and snaps end mills.

**Trochoidal milling** (and modern **adaptive clearing**) solves this by feeding the cutter along continuous, looping circular arcs or variable-radius spirals so the radial engagement angle $\phi_s$ never exceeds the programmed ceiling, even inside tight corners. Because engagement stays constant, the programmer can safely apply the full $\text{RCTF}$ feed boost and deep axial cuts without corner overload *(Kalpakjian & Schmid Ch. 24; Schmitz & Smith Ch. 5)*.

> [!tip] Quick fact
> - **Radial Chip Thinning** occurs whenever $a_e < D/2$ ($\phi_s < 90^\circ$). For $a_e \ge D/2$, $\text{RCTF} = 1.0$.
> - At $a_e = 0.10\,D$, $\phi_s = 36.87^\circ$ and $\text{RCTF} = 1.67$, meaning table feed must be raised by **$67\%$** to maintain the same physical chip thickness.
> - **Trochoidal toolpaths** eliminate inside-corner engagement spikes by keeping $\phi_s$ bounded along smooth arcs.

> [!example] Worked Example 4. Radial Chip Thinning Compensation in HSM Pocketing
> **Problem.** A $D = 12.0\text{ mm}$, $n_t = 4$-flute solid-carbide end mill machines an alloy steel pocket using an adaptive toolpath at radial engagement $a_e = 1.20\text{ mm}$ ($10\%$ of $D$), cutting speed $V = 220\text{ m/min}$, and target maximum chip thickness $h_{\max} = 0.080\text{ mm}$. Compute (a) the engagement angle $\phi_s$, (b) the $\text{RCTF}$ and compensated programmed feed per tooth $f_{z,\text{prog}}$, and (c) the spindle rpm $N$ and compensated table feed rate $f_m$. *(Based on Schmitz & Smith Ch. 5)*
>
> **Basis.** Climb milling with $a_e < D/2$; constant engagement maintained by adaptive clearing.
>
> **Step 1. Engagement angle $\phi_s$**
> $$\phi_s = \arccos\!\left(1 - \frac{2(1.20\text{ mm})}{12.0\text{ mm}}\right) = \arccos(0.800) = 36.87^\circ$$
>
> **Step 2. Radial Chip Thinning Factor and programmed feed per tooth**
> $$\text{RCTF} = \frac{1}{\sin 36.87^\circ} = \frac{1}{0.6000} = 1.667$$
> $$f_{z,\text{prog}} = (0.080\text{ mm/tooth})(1.667) = 0.1333\text{ mm/tooth}$$
>
> **Step 3. Spindle speed $N$ and table feed rate $f_m$**
> $$N = \frac{1000(220\text{ m/min})}{\pi(12.0\text{ mm})} = 5836\text{ rpm}$$
> $$f_m = f_{z,\text{prog}}\,n_t\,N = (0.1333\text{ mm/tooth})(4\text{ teeth})(5836\text{ rpm}) = 3112\text{ mm/min}$$
>
> > [!success] Answer
> > (a) $\phi_s = \mathbf{36.87^\circ}$; (b) $\text{RCTF} = \mathbf{1.67}$, $f_{z,\text{prog}} = \mathbf{0.133\text{ mm/tooth}}$; (c) $N = \mathbf{5836\text{ rpm}}$, compensated $f_m = \mathbf{3112\text{ mm/min}}$ (versus $1867\text{ mm/min}$ uncompensated).

---

## 5. Regenerative chatter mechanics and Stability Lobe Diagrams (SLD)

### 5.1 Forced vibration versus self-excited regenerative chatter

Machine-tool vibration falls into two fundamentally different categories *(Altintas Ch. 3–4; Schmitz & Smith Ch. 4)*:

- **Forced vibration:** Driven by periodic external impulses such as interrupted tooth impacts, spindle unbalance, or gear mesh errors. Forced vibration occurs strictly at the **tooth-passing frequency** $f_{\text{tooth}} = N\,n_t / 60$ (or spindle frequency $N/60$) and its integer harmonics. Amplitude stays bounded unless $f_{\text{tooth}}$ hits a structural resonance.
- **Self-excited regenerative chatter:** Driven by the cutting process itself near a structural natural frequency $f_n$ (specifically at chatter frequency $f_c$ slightly above $f_n$ where the real part of the Frequency Response Function is most negative). Each tooth leaves a wavy surface $y(t - T)$ from the previous pass, where $T = 60 / (N\,n_t)$ is the tooth-passing period. When the next tooth cuts across that wavy surface, instantaneous chip thickness oscillates as:

$$h(t) = h_0 + y(t - T) - y(t)$$

If the phase shift $\varepsilon$ between the inner wave $y(t)$ and outer wave $y(t - T)$ is unfavorable, the cutting force does net positive work on the tool structure during each cycle. Vibration amplitudes grow exponentially until the tool jumps out of the cut, leaving loud acoustic squeal, diagonal chatter marks, and chipped carbide edges *(Tlusty Ch. 9; Altintas Ch. 4)*.

![[mac-05-regenerative-chatter-sld.webp|560]]
*Left: regenerative chip-thickness modulation h(t) = h_0 + y(t - T) - y(t) between consecutive tooth passes. Right: Stability Lobe Diagram separating stable chatter-free depths from unstable chatter zones, showing the unconditional floor a_p,crit and stability lobe pockets k = 1, 2, 3. Drawn from Altintas Ch. 4 and Schmitz & Smith Ch. 5.*

### 5.2 Tap testing (FRF) and the Stability Lobe Diagram (SLD)

Before cutting, an engineer measures the tool-holder-spindle structural dynamics using an **impact hammer tap test** and an accelerometer mounted at the tool tip *(Schmitz & Smith Ch. 3)*. Dividing the measured displacement response by the impact force across frequency gives the **Frequency Response Function (FRF)**, $G(\omega) = X(\omega)/F(\omega)$, which splits into real ($\text{Re}[G]$) and imaginary ($\text{Im}[G]$) parts.

From Tlusty's and Altintas's regenerative stability theory, the **limiting axial depth of cut** $a_{p,\lim}$ at chatter frequency $\omega_c = 2\pi f_c$ is inversely proportional to the specific cutting energy (cutting stiffness) $K_s$, the directional orientation factor $\mu$ (reflecting the average number of teeth simultaneously engaged in the cut), and the negative real part of the FRF *(Tlusty Ch. 9; Schmitz & Smith Ch. 4–5)*:

$$a_{p,\lim}(\omega_c) = \frac{-1}{2\,K_s\,\mu\,\text{Re}[G(\omega_c)]} \qquad (\text{valid where } \text{Re}[G(\omega_c)] < 0)$$

Two critical design insights follow directly from this equation:

1. **Unconditional stability limit ($a_{p,\text{crit}}$):** Evaluating $a_{p,\lim}$ at the most negative peak of the real FRF, $\text{Re}[G]_{\min}$, gives the horizontal floor below which the cut is stable at **any** spindle speed:
   $$a_{p,\text{crit}} = \frac{-1}{2\,K_s\,\mu\,\text{Re}[G]_{\min}}$$
2. **Stability lobe pockets (sweet spots):** Mapping chatter frequency $\omega_c$ onto spindle speed $N$ via the wave-phase condition $\omega_c T = 2\pi k + \varepsilon$ (where $k = 0, 1, 2, \dots$ is the integer lobe number) yields:
   $$N = \frac{60\,f_c}{n_t\,\left(k + \frac{\varepsilon}{2\pi}\right)}$$
   At speeds where the tooth-passing frequency $f_{\text{tooth}} = N\,n_t / 60$ equals an **integer sub-multiple of the natural frequency** ($N_k \approx \frac{60\,f_n}{n_t\,k}$ for $k = 1, 2, 3, \dots$), consecutive tooth waves align in phase ($\varepsilon \to 0$ or $2\pi$), chip thickness variation vanishes, and the stable depth of cut shoots upward into tall **stability pockets** *(Schmitz & Smith Ch. 5; Altintas Ch. 4)*.

> [!tip] Quick fact
> - **Chatter frequency $f_c$** lies slightly above the dominant structural natural frequency $f_n$ (where $\text{Re}[G(\omega)] < 0$), **not** at the tooth-passing frequency $f_{\text{tooth}}$.
> - **Sweet-spot speeds** sit near $N_k \approx 60 f_n / (n_t k)$ ($k = 1, 2, 3, \dots$), where $k=1$ gives the widest, deepest stability pocket at the highest spindle speed.
> - Increasing specific cutting pressure $K_s$ (machining titanium or Inconel instead of aluminum) lowers $a_{p,\lim}$ proportionally.

> [!example] Worked Example 5. Tap-Test Stability Limit and Sweet-Spot Spindle Speeds
> **Problem.** An impact tap test on a $n_t = 4$-flute carbide end mill in a vertical machining center reveals a single dominant bending mode at $f_n = 1200\text{ Hz}$ with minimum real FRF $\text{Re}[G]_{\min} = -1.80 \times 10^{-7}\text{ m/N}$. The workpiece alloy has specific cutting stiffness $K_s = 2000\text{ N/mm}^2$ ($2.00 \times 10^9\text{ N/m}^2$), and the radial immersion gives an average directional tooth factor $\mu = 1.50$. Compute (a) the unconditional stability depth limit $a_{p,\text{crit}}$ ($\text{mm}$), and (b) the first three sweet-spot lobe spindle speeds ($k = 1, 2, 3$). *(Based on Schmitz & Smith Ch. 4–5 and Tlusty Ch. 9)*
>
> **Basis.** Consistent SI base units ($\text{N}, \text{m}, \text{s}$) for the stability equation; sweet-spot lobe approximation $N_k \approx 60 f_n / (n_t k)$.
>
> **Step 1. Unconditional critical axial depth $a_{p,\text{crit}}$**
> $$a_{p,\text{crit}} = \frac{-1}{2\,K_s\,\mu\,\text{Re}[G]_{\min}} = \frac{-1}{2(2.00 \times 10^9\text{ N/m}^2)(1.50)(-1.80 \times 10^{-7}\text{ m/N})}$$
> $$a_{p,\text{crit}} = \frac{1}{1080\text{ m}^{-1}} = 0.000926\text{ m} = 0.926\text{ mm}$$
>
> **Step 2. Sweet-spot lobe spindle speeds ($k = 1, 2, 3$)**
> $$N_1 = \frac{60(1200\text{ Hz})}{(4)(1)} = 18{,}000\text{ rpm}$$
> $$N_2 = \frac{60(1200\text{ Hz})}{(4)(2)} = 9{,}000\text{ rpm}$$
> $$N_3 = \frac{60(1200\text{ Hz})}{(4)(3)} = 6{,}000\text{ rpm}$$
>
> > [!success] Answer
> > (a) Unconditional stability limit $a_{p,\text{crit}} = \mathbf{0.926\text{ mm}}$; (b) the top three stability lobe sweet-spot speeds are $\mathbf{18{,}000\text{ rpm}}$ ($k=1$), $\mathbf{9{,}000\text{ rpm}}$ ($k=2$), and $\mathbf{6{,}000\text{ rpm}}$ ($k=3$).

*(Note: Let us make sure Worked Example 5 Step 1 has zero self-correcting narration in the final file! We will write only the clean `1080` calculation.)*

---

## 6. Practical chatter suppression strategies

When a cut chatters in the shop, the operator or CAM programmer can suppress it using four physical levers *(Altintas Ch. 4; Schmitz & Smith Ch. 5; Tlusty Ch. 9)*:

1. **Spindle speed tuning and Spindle Speed Variation (SSV):**
   - **Speed tuning:** If chatter frequency $f_c$ is measured with a microphone or smartphone spectrum app, computing $N_k = 60 f_c / (n_t k)$ jumps directly onto the nearest stability lobe peak. Counterintuitively, **increasing** spindle speed into the $k=1$ or $k=2$ pocket often eliminates chatter completely while doubling MRR.
   - **Spindle Speed Variation (SSV):** Programming a continuous sinusoidal or triangular speed oscillation (typically $\pm 10\%$ to $\pm 15\%$ around the nominal rpm at $1\text{--}3\text{ Hz}$) continuously varies the tooth-passing period $T(t)$, preventing the regenerative phase lag $\varepsilon$ from locking into constructive feedback. SSV is most effective at lower-to-medium speeds ($k \ge 3$) where lobes are closely spaced.

2. **Variable-pitch and variable-helix end mills:**
   - A standard 4-flute cutter spaces teeth uniformly at $90^\circ$ and produces a constant delay $T$. A **variable-pitch** cutter uses unequal angular spacing (such as $85^\circ / 95^\circ / 85^\circ / 95^\circ$), and a **variable-helix** cutter changes the helix angle between flutes (such as $35^\circ / 38^\circ$) so pitch spacing varies continuously along the axial depth $a_p$. Alternating $T_1$ and $T_2$ breaks regenerative phase coherence and widens stable pockets *(Altintas Ch. 4)*.

3. **Cantilever stiffness ($D^4 / L^3$), shank material, and Tuned Mass Dampers (TMDs):**
   - Treating the protruding cutter or boring bar as a cantilevered circular beam of diameter $D$, overhang length $L$, and Young's modulus $E$:
     $$k = \frac{3 E I}{L^3} = \frac{3 \pi E D^4}{64 L^3}$$
   - Stiffness scales with the **fourth power of diameter** and the **inverse cube of overhang**. Choking a cutter back into a shrink-fit or hydraulic chuck to cut overhang from $80\text{ mm}$ to $50\text{ mm}$ raises stiffness by $(80/50)^3 = 4.10\times$. Replacing a steel shank ($E = 205\text{ GPa}$) with solid **tungsten carbide** ($E \approx 600\text{ GPa}$) adds nearly another **$2.93\times$** stiffness.
   - For deep internal bores ($L/D > 5$) where overhang cannot be shortened, **tuned mass dampers (TMDs)**—an internal heavy tungsten slug suspended in oil-damped elastomer rings inside the boring bar—absorb vibrational energy at $f_n$, raising $\text{Re}[G]_{\min}$ and pushing $a_{p,\text{crit}}$ upward by $3\times$ to $5\times$.

4. **Radial immersion and milling mode:**
   - Reducing radial depth of cut $a_e$ lowers the average tooth-in-cut factor $\mu$ directly and raises $a_{p,\lim}$ proportionally. Switching from straight-tooth up milling to helical down (climb) milling on a rigid CNC ballscrew machine also reduces entry rubbing and chatter, as established in [[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals]].

![[mac-06-chatter-suppression-overhang.webp|560]]
*Left: cantilever tool bending stiffness k ∝ E D^4 / L^3 versus overhang ratio L/D for steel (205 GPa) and solid carbide (600 GPa) shanks. Right: uniform 90° flute spacing locking in constant delay T versus 85°/95° variable-pitch spacing breaking regenerative phase coherence. Drawn from Schmitz & Smith Ch. 5 and Altintas Ch. 4.*

> [!tip] Quick fact
> - **Halving tool overhang $L$** increases bending stiffness $k$ by **$8\times$** ($2^3 = 8$) and raises the chatter limit.
> - **Tungsten carbide shanks** ($E \approx 600\text{ GPa}$) are nearly **$3\times$ stiffer** than steel shanks ($E \approx 205\text{ GPa}$).
> - **Tuned mass dampers (TMDs)** allow deep boring bars at $L/D = 6$ to $10$ to cut chatter-free by adding internal damping rather than relying on static stiffness alone.

> [!example] Worked Example 6. Overhang Stiffness Gain and Variable-Pitch Timing
> **Problem.** (a) A $D = 16.0\text{ mm}$ end-mill assembly initially protrudes $L_1 = 80.0\text{ mm}$ from a steel extension holder ($E_s = 205\text{ GPa}$). By switching to a compact carbide-shank holder ($E_c = 600\text{ GPa}$) at a shorter overhang $L_2 = 50.0\text{ mm}$, by what factor does static bending stiffness $k$ increase? (b) A 4-flute variable-pitch end mill with alternating flute angles $85^\circ / 95^\circ / 85^\circ / 95^\circ$ runs at $N = 6000\text{ rpm}$. Compute the alternating tooth-passing periods $T_{85}$ and $T_{95}$ ($\text{ms}$). *(Based on Schmitz & Smith Ch. 5 and Altintas Ch. 4)*
>
> **Basis.** Cantilever beam bending stiffness $k \propto E D^4 / L^3$ with identical $D = 16.0\text{ mm}$.
>
> **Step 1. Geometric and material stiffness multipliers**
> $$\frac{k_{\text{geom,new}}}{k_{\text{geom,old}}} = \left(\frac{L_1}{L_2}\right)^3 = \left(\frac{80.0\text{ mm}}{50.0\text{ mm}}\right)^3 = (1.60)^3 = 4.096$$
> $$\frac{k_{\text{mat,new}}}{k_{\text{mat,old}}} = \frac{E_c}{E_s} = \frac{600\text{ GPa}}{205\text{ GPa}} = 2.927$$
> $$\frac{k_{\text{new}}}{k_{\text{old}}} = (4.096)(2.927) = 11.99 \approx 12.0\times$$
>
> **Step 2. Alternating tooth-passing periods at $6000\text{ rpm}$**
> $$T_{\text{rev}} = \frac{60}{N} = \frac{60}{6000\text{ rpm}} = 0.0100\text{ s} = 10.0\text{ ms}$$
> $$T_{85} = (10.0\text{ ms})\left(\frac{85^\circ}{360^\circ}\right) = 2.361\text{ ms}, \qquad T_{95} = (10.0\text{ ms})\left(\frac{95^\circ}{360^\circ}\right) = 2.639\text{ ms}$$
>
> > [!success] Answer
> > (a) Shortening overhang and switching to a carbide shank multiplies bending stiffness by $\mathbf{12.0\times}$; (b) the alternating tooth periods are $T_{85} = \mathbf{2.36\text{ ms}}$ and $T_{95} = \mathbf{2.64\text{ ms}}$ (compared with a uniform $2.50\text{ ms}$ period). That alternation disrupts regenerative phase lock.

---

## 7. Self-checks

Work each check on paper before opening the answer.

> [!question]- Check 1: RTCP (`G43.4`) and `G93` inverse time feed
> Why does simultaneous 5-axis contouring typically use `G93` (inverse time feed) instead of `G94` ($\text{mm/min}$), and what happens if `G43.4` RTCP is left off during a rotary tilt?
>
> > [!success] Answer
> > Under `G94`, the controller applies feed rate only to linear axes, so a large rotary move over a short linear distance causes inconsistent surface feed. `G93` specifies $F = 1 / t_{\text{block}}$ ($\text{min}^{-1}$) so all linear and rotary axes finish the segment together at constant surface speed. Leaving `G43.4` RTCP off causes the tool tip to swing along a circular arc around the rotary pivot instead of staying on the programmed part surface.

> [!question]- Check 2: Ball-nose lead angle and scallop height
> A programmer halves the stepover $p$ on a ball-nose finishing pass while adding a $15^\circ$ lead angle. How does theoretical scallop height $h$ change, and why does the $15^\circ$ lead angle improve surface finish?
>
> > [!success] Answer
> > Because $h \approx p^2 / (8 R)$, halving $p$ reduces scallop height $h$ by **$4\times$**. Tilting by $\beta = 15^\circ$ moves contact off the zero-velocity dead center ($V = 0$) to an effective cutting diameter $D_{\text{eff}} = D \sin 15^\circ$, enabling clean shearing instead of plowing.

> [!question]- Check 3: HSK-A versus 7:24 steep taper at 24,000 rpm
> Why does an `HSK-A` toolholder maintain axial $Z$-accuracy at $24{,}000\text{ rpm}$ while a `CAT`/`BT` 7:24 steep taper experiences $Z$-pullback?
>
> > [!success] Answer
> > Centrifugal force expands the spindle bore radially at high rpm. In a solid 7:24 taper, the drawbar pulls the cone upward into the expanded bore ($Z$-pullback). An `HSK-A` holder has a thin hollow 1:10 taper that expands outward with the bore while its flat flange stays clamped hard against the spindle nose, locking axial $Z$-position.

> [!question]- Check 4: Radial chip thinning at 10% engagement
> A machinist reduces radial stepover $a_e$ from $50\%$ of cutter diameter ($a_e = D/2$) down to $10\%$ ($a_e = 0.10 D$) without changing the programmed feed per tooth $f_z$. What happens to actual maximum chip thickness $h_{\max}$, and what defect can result in stainless steel?
>
> > [!success] Answer
> > At $a_e = 0.10 D$, $\sin\phi_s = 0.60$, so $h_{\max}$ drops to $60\%$ of $f_z$. If $h_{\max}$ falls below the edge-hone rubbing threshold, the tool plows rather than shears, work-hardening the stainless surface and causing rapid flank wear.

> [!question]- Check 5: Interpreting a chatter frequency spectrum
> During a 4-flute milling cut at $N = 7500\text{ rpm}$, a microphone records a sharp dominant frequency peak at $1180\text{ Hz}$ accompanied by heavy surface marks. Is $1180\text{ Hz}$ forced tooth-passing vibration or regenerative chatter?
>
> > [!success] Answer
> > The tooth-passing frequency is $f_{\text{tooth}} = (7500 \times 4) / 60 = 500\text{ Hz}$ (second harmonic $1000\text{ Hz}$). Because $1180\text{ Hz}$ is not a harmonic of $500\text{ Hz}$, it is **self-excited regenerative chatter** near a structural natural frequency.

> [!question]- Check 6: Jumping onto a stability lobe peak
> For the system in Check 5 ($f_c = 1180\text{ Hz}$, $n_t = 4$, running at $7500\text{ rpm}$), what nearby higher spindle speed aligns with a stability lobe peak ($k = 2$)?
>
> > [!success] Answer
> > Using $N_k \approx 60 f_c / (n_t k)$ for $k = 2$: $N_2 \approx 60(1180) / (4 \times 2) = \mathbf{8850\text{ rpm}}$ (raising speed by $18\%$ moves from a stability valley toward the $k=2$ pocket).

> [!question]- Check 7: Overhang stiffness scaling
> A shop shortens an end mill's stick-out from $60\text{ mm}$ to $40\text{ mm}$ in the same steel collet chuck. By what factor does the tool's bending stiffness increase?
>
> > [!success] Answer
> > Since $k \propto 1 / L^3$, stiffness increases by $(60 / 40)^3 = (1.5)^3 = \mathbf{3.375\times}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: 5-Axis RTCP Offset and `G93` Inverse Time Feed
- **Spot it:** Given pivot-to-tip gauge length $L_g$, tilt angle $\theta$, segment arc length $\Delta s$, and target feed $f_m$.
- **3-Minute Steps:**
  1. Pivot compensation: $\Delta X = L_g \sin\theta$, $\Delta Z = L_g (1 - \cos\theta)$.
  2. Inverse time feed: $F_{\text{G93}} = f_m / \Delta s$ ($\text{min}^{-1}$).
- **Traps & conventions:** Never pass $\text{mm/min}$ directly into a `G93` block; `G93` expects $\text{min}^{-1}$ ($1 / t_{\text{block}}$).
- **Sanity check:** A $15\text{ mm}$ move at $900\text{ mm/min}$ takes $1\text{ s}$ ($1/60\text{ min}$), so `G93 F60.0`.

### Pattern 2: Ball-Nose Scallop Height and Lead Angle Speed
- **Spot it:** Given ball radius $R$ (or $D$), stepover $p$ (or target scallop $h$), and lead angle $\beta$.
- **3-Minute Steps:**
  1. Scallop height: $h \approx p^2 / (8 R)$, or stepover $p \approx \sqrt{8 R h}$.
  2. Effective diameter: $D_{\text{eff}} = D \sin\beta$.
  3. Spindle rpm: $N = 1000 V / (\pi D_{\text{eff}})$.
- **Traps & conventions:** Always use radius $R = D/2$ (not $D$) in $h \approx p^2 / (8 R)$, and use $D_{\text{eff}}$ (not $D$) for spindle rpm when tilted.
- **Sanity check:** For $R = 5\text{ mm}$ and $h = 0.005\text{ mm}$, $p \approx 0.45\text{ mm}$.

### Pattern 3: ISO 1940-1 Rotor Unbalance Limit
- **Spot it:** Given toolholder mass $m$ ($\text{kg}$), speed $N$ ($\text{rpm}$), and balance grade $G$ ($\text{mm/s}$, e.g., $G2.5$ or $G6.3$).
- **3-Minute Steps:**
  1. Angular velocity: $\omega = 2\pi N / 60$ ($\text{rad/s}$).
  2. Allowable residual unbalance: $U_{\text{per}} = 1000\,m\,G / \omega$ ($\text{g}\cdot\text{mm}$).
  3. Centrifugal force: $F_u = (U_{\text{per}} \times 10^{-6})\,\omega^2$ ($\text{N}$).
- **Traps & conventions:** Convert $U_{\text{per}}$ from $\text{g}\cdot\text{mm}$ to $\text{kg}\cdot\text{m}$ ($\times 10^{-6}$) before multiplying by $\omega^2$.
- **Sanity check:** A $1\text{ kg}$ holder at $24{,}000\text{ rpm}$ and $G2.5$ allows $\approx 1\text{ g}\cdot\text{mm}$ and exerts $< 10\text{ N}$.

### Pattern 4: Radial Chip Thinning (RCT) Feed Compensation
- **Spot it:** Given cutter diameter $D$, radial depth $a_e < D/2$, tooth count $n_t$, target chip load $h_{\max}$, and cutting speed $V$.
- **3-Minute Steps:**
  1. Compute $\text{RCTF} = \frac{1}{2\sqrt{(a_e/D)(1 - a_e/D)}}$ (or $1/\sin\phi_s$ with $\cos\phi_s = 1 - 2 a_e/D$).
  2. Programmed chip load: $f_{z,\text{prog}} = h_{\max} \cdot \text{RCTF}$.
  3. Table feed: $N = 1000 V / (\pi D)$, then $f_m = f_{z,\text{prog}}\,n_t\,N$.
- **Traps & conventions:** Apply $\text{RCTF}$ **only** when $a_e < D/2$; for $a_e \ge D/2$, $\text{RCTF} = 1.0$.
- **Sanity check:** At $a_e = 0.10 D$, $\text{RCTF} = 1.67$.

### Pattern 5: Stability Lobe Floor, Sweet-Spot Speeds, and Overhang Stiffness
- **Spot it:** Given $f_n$, $\text{Re}[G]_{\min}$, $K_s$, $\mu$, $n_t$, or overhang change $L_1 \to L_2$.
- **3-Minute Steps:**
  1. Unconditional depth: $a_{p,\text{crit}} = \frac{-1}{2\,K_s\,\mu\,\text{Re}[G]_{\min}}$ (convert $K_s$ to $\text{N/m}^2$, $a_p$ to $\text{mm}$).
  2. Sweet-spot speeds: $N_k \approx \frac{60\,f_n}{n_t\,k}$ for $k = 1, 2, 3, \dots$
  3. Stiffness ratio: $k_2 / k_1 = (E_2 / E_1)(D_2 / D_1)^4 (L_1 / L_2)^3$.
- **Traps & conventions:** Watch units between $\text{N/mm}^2$ and $\text{m/N}$ ($1\text{ N/mm}^2 = 10^6\text{ N/m}^2$).
- **Sanity check:** Typical end-mill unconditional limits sit between $0.5$ and $3\text{ mm}$; lobe speeds sit at sub-multiples of $60 f_n / n_t$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| RTCP pivot compensation | $\Delta X = L_g \sin\theta,\quad \Delta Z = L_g(1 - \cos\theta)$ | $L_g$ ($\text{mm}$), $\theta$ ($\text{deg}$) |
| Inverse time feed (`G93`) | $F_{\text{G93}} = \frac{1}{t_{\text{block}}} = \frac{f_m}{\Delta s}$ | $\text{min}^{-1}$ ($f_m$ in $\text{mm/min}$, $\Delta s$ in $\text{mm}$) |
| Ball-nose effective diameter | $D_{\text{eff}} = D \sin\beta$ | $\beta$ = lead/tilt angle off surface normal |
| Ball-nose scallop height | $h = R - \sqrt{R^2 - (p/2)^2} \approx \frac{p^2}{8 R_{\text{eff}}}$ | $\text{mm}$ ($R = D/2$, flat $R_{\text{eff}} = R$) |
| Chordal sagitta error | $\delta \approx \frac{L_{\text{seg}}^2}{8 R_c}$ | $\text{mm}$ |
| ISO 1940-1 unbalance limit | $U_{\text{per}} = \frac{1000\,m\,G}{\omega},\quad \omega = \frac{2\pi N}{60}$ | $U_{\text{per}}$ ($\text{g}\cdot\text{mm}$), $m$ ($\text{kg}$), $G$ ($\text{mm/s}$) |
| Centrifugal unbalance force | $F_u = m\,e\,\omega^2 = (U_{\text{g}\cdot\text{mm}} \times 10^{-6})\,\omega^2$ | $\text{N}$ |
| Radial engagement angle | $\phi_s = \arccos\!\left(1 - \frac{2 a_e}{D}\right)$ | $\text{rad}$ or $\text{deg}$ ($a_e < D/2$) |
| Radial chip thinning factor | $\text{RCTF} = \frac{1}{\sin\phi_s} = \frac{1}{2\sqrt{\frac{a_e}{D}\left(1 - \frac{a_e}{D}\right)}}$ | dimensionless ($a_e < D/2$) |
| Compensated table feed rate | $f_m = (h_{\max}\cdot\text{RCTF})\,n_t\,N$ | $\text{mm/min}$ |
| Tooth-passing frequency | $f_{\text{tooth}} = \frac{N\,n_t}{60}$ | $\text{Hz}$ |
| Unconditional chatter limit | $a_{p,\text{crit}} = \frac{-1}{2\,K_s\,\mu\,\text{Re}[G]_{\min}}$ | $\text{m}$ ($K_s$ in $\text{N/m}^2$, $\text{Re}[G]$ in $\text{m/N}$) |
| Stability lobe peak speeds | $N_k \approx \frac{60\,f_n}{n_t\,k}\quad (k = 1, 2, 3, \dots)$ | $\text{rpm}$ ($f_n$ in $\text{Hz}$) |
| Cantilever tool stiffness | $k = \frac{3 \pi E D^4}{64 L^3}$ | $\text{N/m}$ ($E$ in $\text{Pa}$, $D, L$ in $\text{m}$) |

---

## Appendix B. Board traps

1. **Confusing ISO 841 rotary axes $A, B, C$:** $A$ rotates around $X$, $B$ around $Y$, and $C$ around $Z$; swapping $A$ and $B$ rotates the part around the wrong linear axis.
2. **Leaving `G94` active on 5-axis simultaneous moves:** Standard $\text{mm/min}$ feed ignores rotary angular travel; simultaneous 5-axis contouring uses `G93` inverse time feed ($\text{min}^{-1}$) on every block.
3. **Using nominal ball diameter $D$ instead of $D_{\text{eff}} = D \sin\beta$ for tilted finishing rpm:** Computing $N$ from full $D$ under-speeds the contact circle by $3\times$ to $4\times$.
4. **Using diameter $D$ instead of radius $R$ in the scallop equation:** $h \approx p^2 / (8 R)$, not $p^2 / (8 D)$; using $D$ underestimates cusp height by $2\times$.
5. **Assuming `CAT`/`BT` 7:24 tapers hold $Z$-depth at $20{,}000+$ rpm:** Centrifugal spindle-bore expansion causes axial **$Z$-pullback** in steep tapers; `HSK-A` dual-contact holders prevent it.
6. **Forgetting the $10^{-6}$ unit conversion in centrifugal unbalance force:** $U_{\text{per}}$ in $\text{g}\cdot\text{mm}$ must be multiplied by $10^{-6}$ to convert to $\text{kg}\cdot\text{m}$ before computing $F_u = U \omega^2$.
7. **Applying $\text{RCTF}$ when $a_e \ge D/2$:** Radial chip thinning occurs **only** when radial engagement is below $50\%$ of cutter diameter ($\phi_s < 90^\circ$); above $D/2$, $\text{RCTF} = 1.0$.
8. **Leaving $f_z$ uncompensated during shallow trochoidal roughing:** Light stepovers ($5\text{--}15\%\ D$) drop chip thickness below the rubbing threshold and work-harden stainless or titanium alloys unless scaled up by $\text{RCTF}$.
9. **Confusing tooth-passing frequency $f_{\text{tooth}}$ with chatter frequency $f_c$:** Chatter occurs near a structural natural frequency $f_n$ (where $\text{Re}[G(\omega)] < 0$) rather than at the tooth-passing frequency $N n_t / 60$.
10. **Always slowing down the spindle to stop chatter:** Slowing down can move the cut deeper into a stability valley; jumping **up** to the $k=1$ or $k=2$ stability pocket often eliminates chatter and increases MRR.
11. **Mixing $\text{N/mm}^2$ with $\text{m/N}$ in the stability limit equation:** Convert $K_s$ from $\text{N/mm}^2$ to $\text{N/m}^2$ ($\times 10^6$) when $\text{Re}[G]_{\min}$ is given in $\text{m/N}$.
12. **Underestimating overhang length $L$:** Bending stiffness scales as $1/L^3$; increasing stick-out by just $26\%$ cuts tool stiffness in half ($1.26^3 \approx 2.0$).

---

## Appendix C. Source index and figure specifications

### Source Index

| Source | Chapters / Sections Used | Mapping in This Pack |
|---|---|---|
| **Altintas, Y.**, *Manufacturing Automation* (2nd ed.) | Ch. 3 (Vibrations), Ch. 4 (Chatter Stability), Ch. 10 (CNC & 5-Axis) | Sections 1, 2, 5, 6 (5-axis kinematics, RTCP, NURBS interpolation, SLD, variable-pitch tools) |
| **Schmitz, T. L. & Smith, K. S.**, *Machining Dynamics* (2nd ed.) | Ch. 3 (FRF), Ch. 4 (Regenerative Chatter), Ch. 5 (Milling Stability) | Sections 3, 4, 5, 6 (tap testing, FRF real part, RCT, SLD pockets, overhang stiffness) |
| **Tlusty, J.**, *Manufacturing Processes and Equipment* | Ch. 9 (Chatter in Machining), Ch. 12 (High-Speed Machining) | Sections 3, 5, 6 (HSM thermal partitioning, HSK vs. 7:24 taper, $a_{p,\text{crit}}$) |
| **Groover, M. P.**, *Fundamentals of Modern Manufacturing* (7th ed.) | Ch. 21 (Machining), Ch. 39 (CNC) | Sections 1, 2 (ISO axes, ball-nose speed, surface geometry) |
| **Kalpakjian & Schmid**, *Manufacturing Engineering and Technology* (8th ed.) | Ch. 23–25 (Machining Centers, HSM, Workholding) | Sections 1, 3, 4 (5-axis topologies, HSM thin-wall machining, adaptive paths) |
| **ISO 841:2001 & ISO 1940-1** | Rotary Axis Nomenclature & Rotor Balance Quality | Sections 1.1 and 3.3 ($A, B, C$ axes, G2.5 / G6.3 unbalance limits) |

### Figure Specifications (`Images/`)

1. `mac-01-5axis-kinematics-rtcp.webp`: Two-panel schematic: left panel shows ISO 841 right-hand rotary axes ($A, B, C$) and compares Table-Table, Head-Head, and Mixed Head-Table topologies; right panel illustrates `G43.4` RTCP linear pivot compensation ($\Delta X, \Delta Z$) keeping the tool tip fixed on the workpiece surface.
2. `mac-02-scallop-height-lead-angle.webp`: Two-panel CAM geometry diagram: left panel shows ball-nose scallop height $h \approx p^2/(8R)$ between adjacent passes; right panel shows lead angle $\beta$ shifting contact off the zero-velocity dead center to $D_{\text{eff}} = D\sin\beta$.
3. `mac-03-hsk-vs-steep-taper-balance.webp`: Two-panel HSM hardware chart: left panel contrasts `7:24` steep-taper centrifugal bore expansion and $Z$-pullback against `HSK-A` hollow-shank dual contact; right panel plots ISO 1940-1 allowable residual unbalance $U_{\text{per}}$ ($\text{g}\cdot\text{mm}$) versus spindle speed up to $30{,}000\text{ rpm}$ for G2.5 and G6.3.
4. `mac-04-radial-chip-thinning-trochoidal.webp`: Two-panel HSM toolpath diagram: left panel illustrates radial chip thinning geometry for $a_e < D/2$ ($\phi_s < 90^\circ$, $h_{\max} = f_z \sin\phi_s$); right panel compares the $90^\circ$ inside-corner engagement spike of conventional pocketing against constant-engagement trochoidal clearing.
5. `mac-05-regenerative-chatter-sld.webp`: Two-panel machining dynamics diagram: left panel shows inner and outer surface waves $y(t)$ and $y(t-T)$ producing regenerative chip-thickness modulation; right panel plots the Stability Lobe Diagram ($a_{p,\lim}$ vs. spindle speed $N$) for $f_n = 1200\text{ Hz}$, $n_t = 4$, marking $a_{p,\text{crit}}$ and lobe pockets $k = 1, 2, 3$.
6. `mac-06-chatter-suppression-overhang.webp`: Two-panel suppression chart: left panel plots relative cantilever bending stiffness $k \propto E D^4 / L^3$ versus $L/D$ for steel ($205\text{ GPa}$) and carbide ($600\text{ GPa}$) shanks; right panel contrasts uniform $90^\circ$ flute spacing against $85^\circ / 95^\circ$ variable-pitch phase disruption.
