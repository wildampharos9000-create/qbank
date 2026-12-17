---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Coordinate Measuring Machines (CMM), Optical Comparators, and Laser Interferometry (optional)"
subtopic:
  - "Coordinate Measuring Machine (CMM) Architectures and Probing"
  - "CMM 3-2-1 Datum Alignment, Feature Fitting, and ISO 10360"
  - "Optical Comparators (Profile Projectors) and Telecentric Optics"
  - "Laser Interferometry and Edlen Environmental Compensation"
  - "Laser Alignment Errors, Deadpath Drift, and Metrology Selection"
concepts:
  - moving-bridge, fixed-bridge, cantilever, gantry and horizontal-arm CMMs
  - air bearings, linear glass scales and granite surface tables
  - touch-trigger probes, analog scanning probes, stylus ball materials and shanking
  - effective tip radius qualification and pre-travel lobing
  - 3-2-1 datum alignment constraining six degrees of freedom
  - least-squares, minimum-zone, maximum inscribed and minimum circumscribed fitting
  - ISO 10360-2 volumetric error E0,MPE, E150,MPE, repeatability R0,MPL and ISO 10360-5
  - telecentric projection lens, contour vs. surface illumination and magnification accuracy
  - Michelson and heterodyne Zeeman-split He-Ne laser interferometry
  - Edlen air refractive index compensation for temperature, pressure and humidity
  - laser cosine misalignment error and deadpath refractive drift
sources:
  - "Jain, Engineering Metrology, 20th ed., Ch. 4, 8, 12 (Optical Projectors, Interferometry, CMM)"
  - "Galyer & Shotbolt, Metrology for Engineers, 5th ed., Ch. 4, 7, 8 (Optical Projectors, Interferometry, Coordinate Metrology)"
  - "Oberg et al., Machinery's Handbook, 31st ed. (Coordinate Measuring Machines, Optical Comparators, Laser Interferometry)"
  - "ISO 10360-2:2009 / ASME B89.4.10360.2 (Acceptance and Reverification Tests for CMMs) and ISO 10360-5"
  - "JIS B 7184 (Profile Projectors) and ASME Y14.5 (Dimensioning and Tolerancing)"
  - "Edlen (1966) / Birch & Downs (1993) Refractive Index of Air for He-Ne Laser Interferometry"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - metrology
  - cmm
  - optical-comparator
  - laser-interferometry
  - optional
  - reading-pack
needs:
  - "[[Measuring tools & metrology]]"
  - "[[Tolerances, fits & standards]]"
---

# Coordinate Measuring Machines (CMM), Optical Comparators, and Laser Interferometry (optional)

> [!abstract] Overview
> - **Section 1** covers Coordinate Measuring Machine (CMM) structural frames, porous air bearings, linear scales, and touch-trigger versus scanning probe mechanics including effective tip radius compensation and shanking checks (Worked Example 1).
> - **Section 2** develops the 3-2-1 datum alignment rule across six degrees of freedom, compares geometric feature-fitting algorithms, and applies ISO 10360-2 volumetric error ($E_{0,\text{MPE}}$) alongside the 1:5 and 1:10 uncertainty rules (Worked Example 2).
> - **Section 3** explains optical comparators (profile projectors), telecentric lens optics, contour versus surface illumination, and stage coordinate geometry (Worked Example 3).
> - **Section 4** develops Michelson and heterodyne Zeeman-split He-Ne laser interferometry, fringe-to-displacement conversion, and Edlen refractive-index compensation paired with $20\ {}^{\circ}\text{C}$ workpiece normalization (Worked Example 4).
> - **Section 5** isolates laser cosine misalignment and deadpath drift, then consolidates an instrument selection hierarchy across shop and laboratory metrology (Worked Example 5).
> - **Section 6** provides six folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Jain, *Engineering Metrology* (20th ed., Chapters 4, 8, and 12), cited as *(Jain Ch. n)*; Galyer & Shotbolt, *Metrology for Engineers* (5th ed., Chapters 4, 7, and 8), cited as *(Galyer & Shotbolt Ch. n)*; Oberg et al., *Machinery's Handbook* (31st ed.), cited as *(Machinery's Handbook)*; ISO 10360-2:2009 / ASME B89.4.10360.2 and ISO 10360-5, cited as *(ISO 10360)*; JIS B 7184 (*Profile Projectors*); ASME Y14.5 (*Dimensioning and Tolerancing*); and Birch & Downs / Edlen refractive-index equations for air, cited as *(Edlen / NIST)*.

**How to read this pack.** Sections 1.1, 2.1 to 2.2, 3.1 to 3.2, and 5.3 establish physical machine architectures, optical principles, and inspection selection rules. Sections 1.3, 2.3, 3.3, 4.1 to 4.3, and 5.1 to 5.2 pair those mechanisms with direct calculations: stylus tip compensation, shanking clearance, ISO 10360 volumetric limits, optical stage geometry, laser fringe counting, Edlen air correction, cosine error, and deadpath drift.

**Assumed background.** This optional extension builds directly on [[Measuring tools & metrology]] (Abbe's alignment principle, cosine error, ISO 1 $20\ {}^{\circ}\text{C}$ thermal expansion, optical flat interference fringes, and optical projectors) and [[Tolerances, fits & standards]] (ISO IT tolerance grades, Feature Control Frames, and the 3-2-1 datum reference frame).

---

## 1. Coordinate Measuring Machines (CMM): architecture and probing mechanics

A bridge-type Coordinate Measuring Machine sits inside a temperature-controlled inspection room on pneumatic vibration isolators. A thick granite surface plate supports the workpiece while a rigid bridge glides along the $Y$-axis on thin films of compressed air, carrying an $X$-carriage and a vertical $Z$-ram tipped with a synthetic ruby ball. Whenever that ruby sphere touches a machined bore or flange face, the machine records the instantaneous $(X, Y, Z)$ encoder coordinates so software can reconstruct circles, planes, and cylinders in three dimensions. Without a CMM, inspecting complex 3D GD&T callouts such as true position across angled faces would require days of custom surface-plate setups with sine bars, gauge blocks, and dial indicators. *(Jain Ch. 12; Machinery's Handbook)*

### 1.1 Structural architectures and motion systems

Every CMM guides a probe along three mutually perpendicular axes ($X$, $Y$, and $Z$), each fitted with a precision linear glass or steel scale read to $0.1\ \mu\text{m}$ to $0.5\ \mu\text{m}$ resolution. The frame layout trades off measuring volume, workpiece access, and structural stiffness against Abbe offset error. *(Galyer & Shotbolt Ch. 8; Machinery's Handbook)*

| CMM Architecture | Structural Layout | Typical Measuring Volume & Role | Primary Mechanical Trade-Off |
|---|---|---|---|
| **Moving bridge** | Bridge straddles a stationary granite table and rides along $Y$ | Medium ($500\ \text{mm}$ to $1500\ \text{mm}$); standard general-purpose shop/lab CMM | Bridge yaw ("walking") if driven from only one leg |
| **Fixed bridge** | Bridge is bolted rigidly to the base; granite table moves along $Y$ | Small-to-medium high-precision lab metrology | Table mass limits acceleration and workpiece weight |
| **Cantilever** | Moving arm supported at one end only overhangs the table | Small parts needing 3-side open loading access | Arm deflection grows with $X$-reach (cantilever bending) |
| **Gantry** | Elevated bridge rides on high side rails above a floor-level bed | Very large castings, aerospace wings, automotive bodies | High capital cost and large thermal-gradient exposure |
| **Horizontal arm** | Ram extends horizontally from a vertical column along a side rail | Sheet-metal car bodies and large weldments | Largest Abbe offset and gravitational droop on extended arm |

> [!tip] Quick fact
> - **Moving-bridge CMMs** dominate general mechanical inspection because the heavy workpiece stays stationary on the granite table while only the lightweight bridge moves.
> - **Porous graphite or orifice air bearings** float the CMM carriages on a $3\ \mu\text{m}$ to $10\ \mu\text{m}$ pressurized air film, eliminating stick-slip friction and guideway wear.
> *(Machinery's Handbook; Jain Ch. 12)*

Granite is selected for CMM tables and guideways for three physical reasons: high compressive stiffness, low thermal expansion ($\alpha_{\text{granite}} \approx 6 \times 10^{-6}\ {}^{\circ}\text{C}^{-1}$, roughly half that of steel), and zero corrosion or burr formation if a heavy casting scratches the surface. Because air bearings require clean, dry air, oil or moisture in the supply line clogs porous pads and causes guideway drag. *(Jain Ch. 12)*

### 1.2 Probing systems: touch-trigger, scanning, and stylus mechanics

The probe head is the physical sensor that turns surface contact into a coordinate reading. Two contact probe families serve different inspection tasks.

> [!info] Touch-trigger probe
> **A touch-trigger probe** is a kinematic switching sensor whose stylus rests on three precision-ground cylindrical seats (six contact points) under light spring preload. Deflecting the stylus in any direction breaks electrical contact at one or more seats, latching the $(X, Y, Z)$ scale counters at that instant.
>
> Used for discrete point-by-point inspection of bores, planes, and hole positions.
>
> *(Jain Ch. 12; Machinery's Handbook)*

By contrast, an **analog scanning probe** uses internal flexural springs and LVDT or optical transducers to measure continuous deflection while the stylus slides smoothly across a profile. Scanning probes capture thousands of points per second, which makes them essential for form callouts (roundness, profile of a surface, gear tooth involutes) where 4 to 8 discrete hits would miss localized lobes. *(Machinery's Handbook)*

![[cmm-01-bridge-architecture-and-probing.webp|480]]
*(a) Moving-bridge CMM showing granite base, air-bearing legs, $X$-carriage, $Z$-ram, and coordinate axes; (b) normal stylus contact compensated by effective tip radius $r_{\text{eff}}$ versus stem shanking error on a deep edge.*

A CMM stylus consists of a spherical tip bonded to a rigid stem. **Synthetic ruby** ($\text{Al}_2\text{O}_3$, Mohs hardness 9) is the standard ball material for steel and cast iron because of its wear resistance and low friction. When scanning **aluminum** parts, ruby can experience adhesive material transfer (galling), so **silicon nitride** ($\text{Si}_3\text{N}_4$) or zirconia balls are used instead. Standard stems use **tungsten carbide** for stiffness; long extensions ($> 50\ \text{mm}$) use **carbon fiber** or ceramic stems to minimize mass and bending deflection. *(Machinery's Handbook)*

### 1.3 Effective tip radius qualification and shanking

A CMM encoder tracks the **center** of the stylus ball, not the contact point on the workpiece surface. Before measuring any part, the operator qualifies the stylus by probing a certified **master calibration sphere** (typically $20\ \text{mm}$ or $25\ \text{mm}$ diameter) at multiple angles.

Because a touch-trigger stylus must bend slightly and travel a tiny **pre-travel distance** before the kinematic seat opens, the **effective tip radius** $r_{\text{eff}}$ determined during qualification is always slightly **smaller** than the physical ball radius $r_{\text{ball}}$:
$$r_{\text{eff}} = r_{\text{ball}} - \delta_{\text{pre-travel}}$$
This pre-travel varies slightly with approach direction relative to the three kinematic seats, producing a three-lobed directional error called **probe lobing** (typically $0.5\ \mu\text{m}$ to $2\ \mu\text{m}$ on kinematic probes, eliminated on strain-gauge probes). *(Jain Ch. 12; Machinery's Handbook)*

When measuring an internal bore along a single axis, the software adds $r_{\text{eff}}$ outward along the surface normal at each hit:
$$D_{\text{bore}} = \left| x_{+X} - x_{-X} \right| + 2\,r_{\text{eff}}$$
For an external boss or web width, the software subtracts $2\,r_{\text{eff}}$:
$$W_{\text{boss}} = \left| x_{\text{right}} - x_{\text{left}} \right| - 2\,r_{\text{eff}}$$

**Probe shanking** occurs when the stylus stem touches a deep feature wall or sharp corner before the ball does, generating a false trigger that makes a bore look smaller or a boss look larger. Preventing shanking requires a radial clearance $(d_{\text{ball}} - d_{\text{stem}})/2$ larger than any alignment tilt offset $h \tan\theta$ along the probed depth $h$.

> [!tip] Quick fact
> - **Effective tip radius ($r_{\text{eff}}$)** is smaller than the physical ball radius because of kinematic pre-travel deflection before trigger switch opening.
> - **Minimum stylus rule:** Always choose a ball diameter larger than the stem diameter ($d_{\text{ball}} > d_{\text{stem}}$) and qualify the stylus on the master sphere whenever a tip or extension is changed.

> [!example] Worked Example 1. Stylus Tip Compensation, Shanking Check, and 3D Distance
> A CMM uses a stylus with a nominal ball diameter $d_{\text{ball}} = 4.000\ \text{mm}$ and a tungsten-carbide stem diameter $d_{\text{stem}} = 2.500\ \text{mm}$. Qualification on a master sphere gives an effective tip radius $r_{\text{eff}} = 1.992\ \text{mm}$.
> (a) Probing an internal bore at four orthogonal points yields ball-center coordinates $(143.018, 80.000)$, $(96.982, 80.000)$, $(120.000, 103.018)$, and $(120.000, 56.982)\ \text{mm}$. Find the compensated bore diameter $D_{\text{bore}}$.
> (b) Check whether probing a $15.0\ \text{mm}$ deep vertical wall tilted by $\theta = 0.8^\circ$ causes shanking.
> (c) Compute the 3D center-to-center distance between this bore center $(120.000, 80.000, 25.000)\ \text{mm}$ and a second bore center $(195.015, 130.020, 40.000)\ \text{mm}$.
>
> **Basis:** Orthogonal internal probing adds $2r_{\text{eff}}$; radial stem clearance is $(d_{\text{ball}} - d_{\text{stem}})/2$; 3D Euclidean distance applies between fitted centers.
>
> **Step 1. Compute ball-center span and compensated bore diameter:**
> $$\Delta x_{\text{center}} = 143.018 - 96.982 = 46.036\ \text{mm}$$
> $$D_{\text{bore}} = \Delta x_{\text{center}} + 2\,r_{\text{eff}} = 46.036 + 2(1.992) = 46.036 + 3.984 = 50.020\ \text{mm}$$
>
> **Step 2. Check radial clearance against wall tilt offset:**
> $$c_{\text{rad}} = \frac{d_{\text{ball}} - d_{\text{stem}}}{2} = \frac{4.000 - 2.500}{2} = 0.750\ \text{mm}$$
> $$e_{\text{tilt}} = h \tan\theta = (15.0\ \text{mm}) \tan(0.8^\circ) = 15.0(0.013963) = 0.209\ \text{mm}$$
> Since $0.209\ \text{mm} < 0.750\ \text{mm}$, the ball clears the wall and shanking does not occur.
>
> **Step 3. Compute 3D center-to-center distance:**
> $$L_{3\text{D}} = \sqrt{(195.015 - 120.000)^2 + (130.020 - 80.000)^2 + (40.000 - 25.000)^2}$$
> $$L_{3\text{D}} = \sqrt{75.015^2 + 50.020^2 + 15.000^2} = \sqrt{5627.250 + 2502.000 + 225.000} = 91.4016\ \text{mm}$$
>
> > [!success] Answer
> > **(a)** $D_{\text{bore}} = 50.020\ \text{mm}$; **(b)** Safe from shanking ($0.209\ \text{mm} < 0.750\ \text{mm}$ radial clearance); **(c)** $L_{3\text{D}} = 91.402\ \text{mm}$.

---

## 2. CMM datum alignment, geometric fitting, and ISO 10360 accuracy

A machined casting placed arbitrarily on a CMM granite table does not line up with the machine's $(X, Y, Z)$ guideways. Before any feature tolerance can be evaluated, the CMM software must lock a **Part Coordinate System (PCS)** onto the workpiece's blueprint datums. If the program aligns to an uncalibrated outer edge instead of the drawing's Datum B, every downstream hole-position reading will be referenced to the wrong axis. *(ASME Y14.5; Machinery's Handbook)*

### 2.1 The 3-2-1 datum alignment rule

As established in [[Tolerances, fits & standards]], a rigid body in 3D space has six degrees of freedom (DOF): three translations ($T_x, T_y, T_z$) and three rotations ($R_x, R_y, R_z$). The **3-2-1 datum alignment** constrains all six DOF in strict datum precedence:

| Alignment Step | Feature Probed | Minimum Points | Degrees of Freedom Constrained |
|---|---|---|---|
| **1. Primary Datum [A] (Level)** | Datum plane | **3** non-collinear points | **3 DOF:** $T_z$ translation, $R_x$ and $R_y$ tilts |
| **2. Secondary Datum [B] (Rotate)** | Datum edge or cylinder axis | **2** points along a line | **2 DOF:** $T_y$ translation, $R_z$ in-plane rotation |
| **3. Tertiary Datum [C] (Origin)** | Perpendicular stop face or hole | **1** point (or center) | **1 DOF:** $T_x$ translation |

Once all six DOF are locked ($3 + 2 + 1 = 6$), the physical part matches the CAD coordinate frame, and subsequent measurements are immune to how the part was clamped on the table. *(ASME Y14.5)*

![[cmm-02-321-datum-and-iso10360.webp|480]]
*(a) 3-2-1 datum alignment constraining all six degrees of freedom on a prismatic block; (b) ISO 10360-2 volumetric error envelope $\pm E_{0,\text{MPE}}$ growing linearly with measured length $L$.*

### 2.2 Feature-fitting algorithms and point distribution

A CMM never measures a "circle" or "cylinder" directly; it collects $(X, Y, Z)$ point coordinates and fits a mathematical substitute feature. Choosing the wrong fitting algorithm gives misleading pass/fail verdicts:

- **Gaussian Least-Squares (LSQ):** Minimizes the sum of squared radial deviations from the fitted feature. It is stable against isolated dirt specks and is the default for position and center-distance checks.
- **Minimum Circumscribed (MC) / Maximum Inscribed (MI):** Fits the smallest circle enclosing a shaft (MC, matching a GO ring gauge) or the largest circle fitting inside a bore (MI, matching a GO plug gauge). These directly enforce **Taylor's Principle** and **ASME Y14.5 Rule #1** from [[Measuring tools & metrology]] and [[Tolerances, fits & standards]].
- **Minimum Zone (Chebyshev):** Fits two concentric circles or parallel planes with the smallest radial separation enclosing all points; required for reporting true **circularity**, **flatness**, and **cylindricity** values.

> [!tip] Quick fact
> - **Minimum mathematical points** define a geometric primitive (3 for a circle, 3 for a plane, 5 for a cylinder), **not** an inspection sample: probing only 3 or 4 clustered points misses ovality and trilobe chatter.
> - **Prime-number point counts** (e.g., 7, 11, or 13 evenly spaced points around a bore) avoid harmonic aliasing with 2-, 3-, or 4-jaw chuck lobing.

### 2.3 ISO 10360 volumetric accuracy and the gauge maker's rule

CMM accuracy cannot be stated as a single fixed number because geometric guideway errors (pitch, yaw, roll, squareness) and scale thermal drift grow with travel distance. **ISO 10360-2:2009** (harmonized with **ASME B89.4.10360.2**) tests volumetric length error by measuring five calibrated lengths in seven spatial orientations (three axes plus four space diagonals), repeated three times each ($5 \times 7 \times 3 = 105$ measurements). *(ISO 10360)*

The **Maximum Permissible Error of length measurement** ($E_{0,\text{MPE}}$) is specified as a linear envelope in micrometers ($\mu\text{m}$):
$$E_{0,\text{MPE}} = A + \frac{L}{K} \quad \text{or} \quad E_{0,\text{MPE}} = A + \frac{B \cdot L}{1000}\ (\mu\text{m})$$
where $A$ is the fixed probe-and-scale floor ($\mu\text{m}$), $L$ is the measured length ($\text{mm}$), and $B$ (or $1000/K$) is the length-dependent slope ($\mu\text{m/m}$). Three companion parameters complete the ISO 10360 specification:
1. **$E_{150,\text{MPE}}$:** Length error measured with a $150\ \text{mm}$ lateral stylus offset perpendicular to the ram axis, directly exposing Z-ram roll and Abbe error.
2. **$R_{0,\text{MPL}}$:** Maximum permissible repeatability range across each set of three repeat measurements.
3. **$P_{\text{FTU,MPE}}$ (ISO 10360-5):** Single-stylus probing form error across 25 points distributed over a calibrated test hemisphere. *(ISO 10360; Mitutoyo CMM Hand-Out, p. 13)*

To verify a part tolerance $T$ reliably without false rejects, metrology practice requires the **Gauge Maker's Rule** (test uncertainty ratio): machine MPE should be at most **$1/5$** of the part tolerance, and ideally **$1/10$** ($T / E_{0,\text{MPE}} \ge 5\text{ to }10$).

> [!example] Worked Example 2. ISO 10360-2 Volumetric Verification and Tolerance Ratio
> A moving-bridge CMM carries a specification of $E_{0,\text{MPE}} = (1.7 + 3L/1000)\ \mu\text{m}$ with $L$ in $\text{mm}$.
> (a) During periodic verification, a calibrated $250.000\ \text{mm}$ step gauge reads $250.0023\ \text{mm}$. Does the CMM pass its ISO 10360-2 specification at this length?
> (b) Can this CMM inspect a $50\ \text{mm}$ **H7** bore (tolerance $T_{\text{H7}} = 25\ \mu\text{m}$) and a $50\ \text{mm}$ **IT5** bore ($T_{\text{IT5}} = 11\ \mu\text{m}$) under the $1:5$ and $1:10$ uncertainty rules?
>
> **Basis:** Evaluate $E_{0,\text{MPE}}$ at the test length $L$ and compute the tolerance-to-MPE ratio $T / E_{0,\text{MPE}}$.
>
> **Step 1. Evaluate $E_{0,\text{MPE}}$ at $L = 250.0\ \text{mm}$:**
> $$E_{0,\text{MPE}} = 1.7 + \frac{3(250.0)}{1000} = 1.7 + 0.75 = 2.45\ \mu\text{m}$$
> $$e_{\text{meas}} = 250.0023 - 250.0000 = +0.0023\ \text{mm} = +2.3\ \mu\text{m}$$
> Since $|+2.3\ \mu\text{m}| \le 2.45\ \mu\text{m}$, the reading passes.
>
> **Step 2. Evaluate $E_{0,\text{MPE}}$ at $L = 50.0\ \text{mm}$:**
> $$E_{0,\text{MPE}}(50) = 1.7 + \frac{3(50.0)}{1000} = 1.7 + 0.15 = 1.85\ \mu\text{m}$$
>
> **Step 3. Check tolerance-to-MPE ratios:**
> $$\text{Ratio}_{\text{H7}} = \frac{25\ \mu\text{m}}{1.85\ \mu\text{m}} = 13.51 \ge 10 \quad (\text{passes } 1:10 \text{ ideal rule})$$
> $$\text{Ratio}_{\text{IT5}} = \frac{11\ \mu\text{m}}{1.85\ \mu\text{m}} = 5.95 \quad (\text{passes } 1:5 \text{ minimum, fails } 1:10)$$
>
> > [!success] Answer
> > **(a)** Passes ($+2.3\ \mu\text{m}$ is within $\pm 2.45\ \mu\text{m}$); **(b)** Meets the ideal $1:10$ rule for the **H7** bore ($13.51:1$), and meets only the $1:5$ minimum for **IT5** ($5.95:1$).

---

## 3. Optical comparators (profile projectors) and telecentric metrology

An optical comparator, also called a **profile projector** (JIS B 7184) or **shadowgraph**, sits on a toolroom bench or floor stand with a precision $X$-$Y$ micrometer stage in front of a large circular ground-glass screen. A collimated beam passes past a small part such as a screw thread, stamped cam, or form-milling cutter, casting a magnified silhouette onto the screen where crosshairs and a rotating protractor ring measure angles and profiles without touching the part. Delicate rubber seals, thin sheet stampings, and sharp tool edges would deform under a micrometer anvil or CMM probe force; non-contact optical projection inspects them in seconds. *(Jain Ch. 4; Galyer & Shotbolt Ch. 4)*

### 3.1 Optical path and telecentric lenses

In a horizontal or vertical profile projector, light passes sequentially through a **lamp/LED source**, a **condenser lens** (making rays parallel), the **workpiece stage**, a **telecentric projection lens**, folding **mirrors**, and onto the **translucent viewing screen**.

> [!info] Telecentric lens
> **A telecentric projection lens** places its aperture stop at the rear focal plane of the objective lens so that only chief rays parallel to the optical axis pass through to the screen.
>
> Because parallel chief rays do not diverge with object distance, a small shift in workpiece focus position blurs the edge slightly but **does not change the magnified image size**.
>
> *(Jain Ch. 4; JIS B 7184)*

A conventional camera lens suffers from perspective error: moving a stepped shaft closer to the lens makes it look larger than a step farther back. Telecentricity eliminates that perspective distortion, allowing accurate 2D measurement across parts with mild thickness variations. *(Galyer & Shotbolt Ch. 4)*

![[cmm-03-optical-comparator-telecentric.webp|480]]
*(a) Optical path of a horizontal profile projector from condenser through telecentric lens and mirror to the protractor screen; (b) comparison showing constant magnification across focus depth with a telecentric stop versus perspective scaling error in a standard lens.*

### 3.2 Illumination modes, magnification, and image orientation

Optical comparators provide two primary illumination modes and standardized interchangeable lenses:

- **Contour (transmitted / diascopic) illumination:** Light shines from behind the workpiece, producing a sharp dark silhouette on a bright field (often filtered green to reduce eye strain). Magnification accuracy is tighter, typically **$\pm 0.1\%$** of nominal magnification. Used for external profiles, gear teeth, screw-thread pitch and flank angles, and tool radii.
- **Surface (reflected / episcopic) illumination:** Light shines down onto the top face of the part via a half-silvered mirror or twin fiber-optic guides, revealing blind holes, scribed layout lines, engraved markings, and counterbores. Magnification accuracy is slightly looser, typically **$\pm 0.15\%$**.
- **Image orientation:** Depending on the number of folding mirrors, many horizontal projectors produce an **erect but horizontally reversed** image (vertical stage motion moves the image the same way, while horizontal motion moves opposite). Operators verify stage direction before recording coordinates. *(Jain Ch. 4; Machinery's Handbook)*

| Nominal Magnification ($M$) | Typical Screen Field of View ($350\ \text{mm}$ screen) | Primary Shop Inspection Application |
|---|---|---|
| **$10\times$** | $35.0\ \text{mm}$ | Large stampings, coarse threads, general form profiles |
| **$20\times$** | $17.5\ \text{mm}$ | Medium gears, standard Unified/ISO screw threads, cutters |
| **$25\times$ / $31.25\times$** | $14.0\ \text{mm}$ / $11.2\ \text{mm}$ | Precision aerospace profiles and inch-decimal overlay charts |
| **$50\times$** | $7.0\ \text{mm}$ | Fine pitch threads, tool nose radii, micro-electronic leads |
| **$100\times$** | $3.5\ \text{mm}$ | Watch/instrument pinions, cutting-edge chamfers |

### 3.3 Measurement workflows: overlays, digital stage, and edge detection

There are two distinct ways to read dimensions on an optical comparator, and they carry very different error sources:
1. **Screen overlay comparison:** A transparent Mylar master chart drawn at $M \times$ scale (with upper and lower tolerance bands) is clipped onto the screen. The entire magnified silhouette must fall between the bands. Here, lens magnification accuracy ($\pm 0.1\%$) directly limits feature accuracy.
2. **Zero-center stage translation (preferred for accuracy):** The operator aligns one edge of the silhouette to the fixed screen **crosshair**, zeros the $X$-$Y$ stage Digital Readout (DRO, typically $1\ \mu\text{m}$ resolution), and translates the stage until the opposite edge crosses the exact same crosshair. Because the crosshair never moves off the optical axis, lens magnification error drops out completely and accuracy equals the stage encoder accuracy. Adding an optical **edge detector** removes human eye judgment on the shadow boundary. *(Galyer & Shotbolt Ch. 4; Machinery's Handbook)*

> [!tip] Quick fact
> - **Crosshair-and-stage translation** eliminates lens magnification error ($\pm 0.1\%$) because both edges are measured at the same center point on the screen.
> - **Screen protractor rings** typically resolve to **$1\ \text{arc-minute}$ ($1' = 1/60^\circ$)** for measuring thread flank angles and chamfers.

> [!example] Worked Example 3. Optical Comparator Field of View, Stage Chord, and Overlay Error
> A profile projector equipped with a $350\ \text{mm}$ diameter screen uses a $20\times$ telecentric lens rated at $\pm 0.10\%$ contour magnification accuracy.
> (a) What is the maximum workpiece field of view visible on the screen at once?
> (b) Using the screen crosshair and $X$-$Y$ stage DRO, the operator translates from hole center 1 to hole center 2 by $\Delta X = 4.250\ \text{mm}$ and $\Delta Y = 2.454\ \text{mm}$. Find the true center-to-center chord distance $C$ and angle $\alpha$ relative to the $X$-axis.
> (c) If instead the operator measures a $12.000\ \text{mm}$ feature directly against a $20\times$ Mylar overlay chart, what is the maximum error introduced by the $\pm 0.10\%$ magnification tolerance?
>
> **Basis:** Field of view equals screen diameter divided by magnification $M$; stage translation obeys Euclidean geometry; overlay error scales linearly with magnification tolerance.
>
> **Step 1. Compute field of view:**
> $$\text{FOV} = \frac{D_{\text{screen}}}{M} = \frac{350\ \text{mm}}{20} = 17.50\ \text{mm}$$
>
> **Step 2. Compute stage chord distance and angle:**
> $$C = \sqrt{\Delta X^2 + \Delta Y^2} = \sqrt{4.250^2 + 2.454^2} = \sqrt{18.0625 + 6.0221} = 4.9076\ \text{mm}$$
> $$\alpha = \arctan\left(\frac{\Delta Y}{\Delta X}\right) = \arctan\left(\frac{2.454}{4.250}\right) = 30.00^\circ$$
>
> **Step 3. Compute overlay magnification error:**
> $$e_{\text{mag}} = \pm L_{\text{feat}} \times \left(\frac{0.10}{100}\right) = \pm (12.000\ \text{mm})(0.0010) = \pm 0.0120\ \text{mm} = \pm 12.0\ \mu\text{m}$$
>
> > [!success] Answer
> > **(a)** $\text{FOV} = 17.50\ \text{mm}$; **(b)** $C = 4.908\ \text{mm}$ at $\alpha = 30.00^\circ$; **(c)** $\pm 12.0\ \mu\text{m}$ magnification error on the overlay chart.

---

## 4. Laser interferometry: wavefront physics and heterodyne displacement

To calibrate the $1000\ \text{mm}$ leadscrew of a CNC machining center or verify a CMM's linear scale, a metrologist sets up a stabilized Helium-Neon (He-Ne) laser head on a tripod beside the machine bed. A polarizing beamsplitter bolts to the stationary table, and a glass corner-cube retroreflector mounts to the moving spindle nose. As the spindle travels, coherent red laser light interferes with a stationary reference beam, counting half-wavelength fringes down to $10\ \text{nm}$ ($0.01\ \mu\text{m}$) resolution over tens of meters. Unlike gauge blocks or glass scales, the laser beam has no mechanical wear and scales directly from the atomic wavelength of light. *(Jain Ch. 8; Galyer & Shotbolt Ch. 7)*

### 4.1 Interference physics and optical path multiplier

In [[Measuring tools & metrology]], an optical flat produced dark interference bands whenever the air gap changed by $\lambda/2$. A displacement laser interferometer applies that exact same **Michelson** principle over long distances using a **retroreflector** (corner cube) that reflects an incoming beam strictly parallel back toward the source regardless of small pitch or yaw tilts.

When the moving corner cube translates by $\Delta x$, the round-trip optical path changes by $2\,\Delta x$ (for a **single-pass** system, $k_{\text{pass}} = 1$). One complete light-to-dark-to-light fringe cycle occurs every time the round-trip path changes by one air wavelength $\lambda_{\text{air}}$:
$$\Delta x = \frac{N \cdot \lambda_{\text{air}}}{2\,k_{\text{pass}}}$$
where $N$ is the total fringe count, $\lambda_{\text{air}}$ is the laser wavelength in ambient air, and $k_{\text{pass}} = 1$ for a standard single-pass corner cube (or $k_{\text{pass}} = 2$ for a double-pass plane-mirror interferometer, which doubles resolution to $\lambda_{\text{air}}/4$ per fringe). *(Jain Ch. 8; Machinery's Handbook)*

### 4.2 Homodyne vs. heterodyne (Zeeman-split) interferometers

Industrial displacement interferometers use one of two detection schemes:

- **Homodyne (single-frequency):** Uses one laser frequency $f_0$. Interference intensity varies sinusoidally as the mirror moves; two detectors shifted by $90^\circ$ (quadrature) distinguish forward from backward motion. Because it relies on DC intensity levels, air turbulence or dust dimming the beam can cause count loss.
- **Heterodyne (dual-frequency Zeeman-split):** An axial magnetic field splits the He-Ne laser output into two orthogonal circular/linear polarizations separated by a slight frequency offset ($f_1$ and $f_2$, typically $\Delta f_0 = f_1 - f_2 \approx 2\ \text{MHz}$ to $20\ \text{MHz}$). The polarizing beamsplitter sends $f_1$ to the fixed reference cube and $f_2$ to the moving measurement cube. Moving the cube at velocity $v$ introduces a **Doppler frequency shift** $\pm \Delta f_{\text{D}}$ on $f_2$. Comparing the beat frequency $(f_1 - f_2 \pm \Delta f_{\text{D}})$ against the reference beat $(f_1 - f_2)$ measures displacement purely by **AC phase/frequency counting**, making heterodyne systems immune to DC light-intensity fluctuations. *(Machinery's Handbook; Galyer & Shotbolt Ch. 7)*

![[cmm-04-laser-interferometer-optics.webp|480]]
*Heterodyne single-pass laser interferometer showing the stabilized He-Ne head ($f_1, f_2$), polarizing beamsplitter, fixed reference retroreflector, moving measurement retroreflector, and return path to the photodetector.*

### 4.3 Wavelength in air and Edlen environmental compensation

A stabilized He-Ne laser has a fixed vacuum wavelength $\lambda_0 = 632.991354\ \text{nm}$ ($0.632991\ \mu\text{m}$). Because shop measurements take place in air rather than vacuum, light slows down by the air refractive index $n_{\text{air}}$, shortening the effective wavelength:
$$\lambda_{\text{air}} = \frac{\lambda_0}{n_{\text{air}}}$$
At standard metrology reference conditions ($T = 20\ {}^{\circ}\text{C}$, $P = 101.325\ \text{kPa} = 1013.25\ \text{hPa}$, $\text{RH} = 50\%$, $0.04\%\ \text{CO}_2$), $n_{\text{std}} \approx 1.0002718$ (giving $\lambda_{\text{air,std}} \approx 632.819\ \text{nm}$). *(Edlen / NIST)*

Using **Edlen's linearized sensitivity coefficients** around standard laboratory conditions, shifts in air temperature ($\Delta T_{\text{air}} = T_{\text{air}} - 20\ {}^{\circ}\text{C}$), barometric pressure ($\Delta P = P - 1013.25\ \text{hPa}$), and relative humidity ($\Delta \text{RH} = \text{RH} - 50\%$) alter $n_{\text{air}}$ in parts per million ($\text{ppm} = 10^{-6}$):
$$\Delta n_{\text{ppm}} \approx -0.93\,\Delta T_{\text{air}} + 0.27\,\Delta P_{\text{hPa}} - 0.01\,\Delta \text{RH}$$
$$n_{\text{air}} = n_{\text{std}} + \Delta n_{\text{ppm}} \times 10^{-6}$$

> [!tip] Quick fact
> - **Standard He-Ne vacuum wavelength:** $\lambda_0 = 632.991\ \text{nm}$ ($\approx 0.633\ \mu\text{m}$); each single-pass fringe equals $\lambda_{\text{air}}/2 \approx 0.3164\ \mu\text{m}$.
> - **Barometric pressure is the sneaky error:** A $10\ \text{hPa}$ ($1\ \text{kPa}$) weather front shifts $n_{\text{air}}$ by $2.7\ \text{ppm}$ ($2.7\ \mu\text{m/m}$), even inside an air-conditioned $20\ {}^{\circ}\text{C}$ metrology room!
> - **Material thermal expansion still applies:** Compensating $\lambda_{\text{air}}$ gives the true geometric travel at room temperature; normalizing a steel scale or part back to ISO 1 ($20\ {}^{\circ}\text{C}$) requires dividing by $[1 + \alpha_{\text{part}}(T_{\text{part}} - 20)]$.

> [!example] Worked Example 4. Laser Fringe Displacement and Edlen Environmental Compensation
> A single-pass ($k_{\text{pass}} = 1$) stabilized He-Ne interferometer ($\lambda_0 = 632.991354\ \text{nm}$) calibrates a steel CNC machine axis in a shop where $T_{\text{air}} = 24.0\ {}^{\circ}\text{C}$, $P = 100.325\ \text{kPa}$ ($1003.25\ \text{hPa}$), and $\text{RH} = 60\%$. The counter records $N = 3{,}160{,}400$ fringes, while the steel machine scale sits at $T_{\text{part}} = 23.0\ {}^{\circ}\text{C}$ ($\alpha_{\text{steel}} = 11.5 \times 10^{-6}\ {}^{\circ}\text{C}^{-1}$).
> (a) Find the actual air refractive index $n_{\text{air}}$ and wavelength $\lambda_{\text{air}}$.
> (b) Compute the raw travel $L_{\text{raw}}$ at $23.0\ {}^{\circ}\text{C}$ and the ISO 1 normalized length $L_{20}$ at $20.0\ {}^{\circ}\text{C}$.
>
> **Basis:** Standard air $n_{\text{std}} = 1.0002718$ at $20\ {}^{\circ}\text{C}$, $1013.25\ \text{hPa}$, $50\%\ \text{RH}$; Edlen linearized coefficients apply.
>
> **Step 1. Compute environmental deltas and refractive index shift:**
> $$\Delta T_{\text{air}} = 24.0 - 20.0 = +4.0\ {}^{\circ}\text{C}$$
> $$\Delta P_{\text{hPa}} = 1003.25 - 1013.25 = -10.0\ \text{hPa}$$
> $$\Delta \text{RH} = 60 - 50 = +10\%$$
> $$\Delta n_{\text{ppm}} = -0.93(4.0) + 0.27(-10.0) - 0.01(10) = -3.72 - 2.70 - 0.10 = -6.52\ \text{ppm}$$
> $$n_{\text{air}} = 1.0002718 - 6.52 \times 10^{-6} = 1.0002653$$
>
> **Step 2. Compute wavelength in shop air and raw displacement:**
> $$\lambda_{\text{air}} = \frac{632.991354\ \text{nm}}{1.0002653} = 632.823479\ \text{nm} = 632.823479 \times 10^{-6}\ \text{mm}$$
> $$L_{\text{raw}} = \frac{N \cdot \lambda_{\text{air}}}{2(1)} = \frac{3{,}160{,}400 \times 632.823479 \times 10^{-6}\ \text{mm}}{2} = 999.98766\ \text{mm}$$
>
> **Step 3. Normalize steel scale length to $20\ {}^{\circ}\text{C}$:**
> $$L_{20} = \frac{L_{\text{raw}}}{1 + \alpha_{\text{steel}}(T_{\text{part}} - 20.0)} = \frac{999.98766\ \text{mm}}{1 + (11.5 \times 10^{-6})(3.0)} = \frac{999.98766}{1.0000345} = 999.95316\ \text{mm}$$
>
> > [!success] Answer
> > **(a)** $n_{\text{air}} = 1.0002653$, $\lambda_{\text{air}} = 632.8235\ \text{nm}$; **(b)** $L_{\text{raw}} = 999.9877\ \text{mm}$, normalized $L_{20} = 999.9532\ \text{mm}$.

---

## 5. Laser alignment errors, deadpath, and instrument selection

Even a wavelength-compensated laser interferometer loses accuracy if the beam is misaligned with the machine's axis of motion or if a long uncompensated air gap sits between the beamsplitter and the retroreflector at the zero datum. Understanding these two geometric errors, along with knowing when to choose a CMM, comparator, or laser, completes the shop metrology toolkit. *(Machinery's Handbook; Jain Ch. 8)*

### 5.1 Cosine alignment error in laser interferometry

If the laser beam makes an angle $\theta$ with the true axis of carriage travel $L$, the retroreflector moves perpendicular to the beam as well as along it. Only the projection $L \cos\theta$ changes the optical path length:
$$L_{\text{meas}} = L \cos\theta$$
$$\Delta L_{\text{cos}} = L_{\text{meas}} - L = -L(1 - \cos\theta) \approx -\frac{1}{2} L \theta^2 \quad (\theta \text{ in radians})$$
Notice the physical sign: **a misaligned laser beam always reads shorter than the true travel** because $\cos\theta < 1$. Aligning the beam so the return spot stays centered on the laser aperture across the full stroke keeps $\theta$ below $0.05^\circ$ ($< 0.4\ \text{ppm}$). *(Galyer & Shotbolt Ch. 7)*

### 5.2 Deadpath error

**Deadpath ($L_{\text{dead}}$)** is the physical air distance remaining between the polarizing beamsplitter and the moving retroreflector when the interferometer counter is zeroed ($x = 0$). If air temperature or barometric pressure shifts by $\Delta n$ during the measurement run, the wavelength changes inside that $L_{\text{dead}}$ air column even though the carriage did not move there, introducing a zero-offset drift:
$$e_{\text{dead}} = L_{\text{dead}} \cdot \frac{\Delta n}{n_{\text{air}}} \approx L_{\text{dead}} \cdot \Delta n_{\text{ppm}} \times 10^{-6}$$
To minimize deadpath error, mount the beamsplitter as close to the retroreflector's zero position as mechanical clearance allows. *(Machinery's Handbook)*

![[cmm-05-cosine-deadpath-and-hierarchy.webp|480]]
*(a) Laser cosine misalignment causing measured length $L\cos\theta$ to under-read true travel $L$; (b) log-scale resolution comparison across shop metrology instruments from Vernier calipers to laser interferometers.*

### 5.3 Metrology instrument selection hierarchy

| Instrument | Typical Resolution | Typical Range | Contact / Geometry | Best Shop Application |
|---|---|---|---|---|
| **Vernier caliper** | $20\ \mu\text{m}$ ($0.02\ \text{mm}$) | $0\text{ to }300\ \text{mm}$ | Contact, 1D (Abbe offset) | Quick rough/semi-finish shop checks |
| **Micrometer** | $1\ \mu\text{m}$ to $10\ \mu\text{m}$ | $25\ \text{mm}$ spans | Contact, 1D (Abbe compliant) | Precision shaft diameters and bore sizes |
| **Optical comparator** | $1\ \mu\text{m}$ stage / $1'$ angle | $50\text{ to }250\ \text{mm}$ | Non-contact, 2D silhouette | Soft/thin parts, screw threads, cutter profiles |
| **Bridge CMM** | $0.1\ \mu\text{m}$ to $0.5\ \mu\text{m}$ | $0.5\text{ to }2\ \text{m}$ | Contact/scanning, full 3D | Complex prismatic GD&T, datum-referenced bores |
| **Laser interferometer** | $0.01\ \mu\text{m}$ ($10\ \text{nm}$) | Up to $40\ \text{m}$ | Non-contact, 1D axis | Machine-tool leadscrew & CMM calibration |

> [!example] Worked Example 5. Laser Cosine Error and Deadpath Drift
> During a 4-hour calibration of an $L = 800.0\ \text{mm}$ milling-machine axis, the laser beam is misaligned by $\theta = 0.25^\circ$. The beamsplitter sits $L_{\text{dead}} = 150.0\ \text{mm}$ away from the retroreflector at zero, and atmospheric pressure drops by $\Delta P = -12.0\ \text{hPa}$ at constant room temperature.
> (a) Compute the cosine error $\Delta L_{\text{cos}}$ in $\mu\text{m}$.
> (b) Compute the magnitude of the deadpath drift $e_{\text{dead}}$ in $\mu\text{m}$.
>
> **Basis:** $\Delta L_{\text{cos}} = -L(1 - \cos\theta)$; Edlen pressure coefficient $+0.27\ \text{ppm/hPa}$.
>
> **Step 1. Compute cosine misalignment error:**
> $$\theta_{\text{rad}} = 0.25^\circ \times \frac{\pi}{180^\circ} = 0.0043633\ \text{rad}$$
> $$\Delta L_{\text{cos}} = -800.0\ \text{mm} \left(1 - \cos 0.25^\circ\right) = -800.0(9.519 \times 10^{-6}) = -0.00762\ \text{mm} = -7.62\ \mu\text{m}$$
>
> **Step 2. Compute deadpath refractive drift:**
> $$\Delta n_{\text{ppm}} = 0.27\ \frac{\text{ppm}}{\text{hPa}} \times (-12.0\ \text{hPa}) = -3.24\ \text{ppm}$$
> $$|e_{\text{dead}}| = (150.0\ \text{mm})(3.24 \times 10^{-6}) = 0.000486\ \text{mm} = 0.486\ \mu\text{m}$$
>
> > [!success] Answer
> > **(a)** Cosine error $= -7.62\ \mu\text{m}$ (reads shorter); **(b)** Deadpath drift $= 0.486\ \mu\text{m}$.

---

## 6. Self-checks

> [!question]- 1. Why is a qualified effective tip radius $r_{\text{eff}}$ on a CMM touch-trigger probe always slightly smaller than the physical ruby ball radius $r_{\text{ball}}$?
> > [!success]- Answer
> > A kinematic touch-trigger probe must deflect slightly through a **pre-travel distance** $\delta_{\text{pre-travel}}$ after initial surface contact before its internal seat breaks electrical continuity and latches the $(X, Y, Z)$ encoders. Qualification on a certified master sphere absorbs this pre-travel into $r_{\text{eff}} = r_{\text{ball}} - \delta_{\text{pre-travel}}$.

> [!question]- 2. A CMM operator probes four points clustered inside one $90^\circ$ arc of a $40\ \text{mm}$ bore and reports a tight diameter, while a GO/NOT-GO plug gauge fails to enter. What two metrological errors explain the discrepancy?
> > [!success]- Answer
> > First, clustering points in one $90^\circ$ arc fits a best-fit circle that misses out-of-roundness or lobe errors elsewhere on the circumference. Second, a Gaussian least-squares fit reports an average diameter rather than the **maximum inscribed** diameter (Taylor's Principle) enforced by a physical GO plug gauge.

> [!question]- 3. Why does a telecentric lens on an optical comparator prevent magnification changes when a part shifts slightly along the optical axis?
> > [!success]- Answer
> > Placing the aperture stop at the rear focal plane restricts image formation to **chief rays parallel to the optical axis**. Because parallel rays do not diverge with object-to-lens distance, small focus shifts blur the edge slightly without altering the projected silhouette size.

> [!question]- 4. During an optical comparator check, why is translating the workpiece across a fixed screen crosshair using the $X$-$Y$ stage more accurate than reading a feature directly against a Mylar overlay chart?
> > [!success]- Answer
> > Translating between two edges at the exact same fixed screen crosshair eliminates lens magnification error (typically $\pm 0.1\%$ to $\pm 0.15\%$), leaving only the precision stage encoder error.

> [!question]- 5. A stabilized He-Ne laser interferometer operates in a shop at $20\ {}^{\circ}\text{C}$, but a storm lowers barometric pressure by $20\ \text{hPa}$. Without pressure compensation, does the apparent measured length increase or decrease?
> > [!success]- Answer
> > Lower pressure reduces air density and lowers $n_{\text{air}}$ ($\Delta n = +0.27(-20) = -5.4\ \text{ppm}$), which **increases** $\lambda_{\text{air}} = \lambda_0 / n_{\text{air}}$. Because each fringe now spans a longer physical distance while the uncompensated controller assumes standard $\lambda_{\text{air,std}}$, fewer fringes are counted and the **apparent measured length decreases** (under-reads by $5.4\ \mu\text{m/m}$).

> [!question]- 6. Which non-contact instrument would you select to calibrate the $1200\ \text{mm}$ $X$-axis positioning accuracy of a CNC vertical machining center to sub-micron precision, and why?
> > [!success]- Answer
> > A **heterodyne He-Ne laser interferometer**, because it resolves $10\ \text{nm}$ ($0.01\ \mu\text{m}$) over meter-scale travels with zero contact wear, whereas micrometers lack range, optical comparators are limited to small 2D silhouettes, and CMMs require removing the machine axis or cannot span large machine beds.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: CMM Stylus Compensation and Shanking Check
- **Spot it:** Given raw ball-center coordinates $(x_1, x_2)$, effective tip radius $r_{\text{eff}}$ (or ball/stem diameters $d_{\text{ball}}, d_{\text{stem}}$), wall depth $h$, and tilt $\theta$.
- **3-Minute Steps:**
  1. Internal bore: $D = |x_2 - x_1| + 2r_{\text{eff}}$. External web: $W = |x_2 - x_1| - 2r_{\text{eff}}$.
  2. Radial stem clearance: $c_{\text{rad}} = (d_{\text{ball}} - d_{\text{stem}})/2$. Compare against $e_{\text{tilt}} = h\tan\theta$.
  3. 3D hole spacing: $L_{3\text{D}} = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$.
- **Traps & conventions:** Never add $2r_{\text{eff}}$ to an external boss (it must be subtracted), and never use physical $r_{\text{ball}}$ when qualified $r_{\text{eff}}$ is given.
- **Sanity check:** Compensated bore diameter must be larger than the center-to-center probe span by $d_{\text{ball}}$.

### Pattern 2: ISO 10360-2 Volumetric Error and Uncertainty Ratio
- **Spot it:** Formula $E_{0,\text{MPE}} = A + B \cdot L/1000\ (\mu\text{m})$ with a measured length $L$ ($\text{mm}$) and a part tolerance $T$.
- **3-Minute Steps:**
  1. Plug $L$ in $\text{mm}$ into $E_{0,\text{MPE}}$ to get the permissible limit in $\mu\text{m}$.
  2. Compare $|L_{\text{meas}} - L_{\text{true}}|$ (converted to $\mu\text{m}$) against $E_{0,\text{MPE}}$.
  3. Compute $T / E_{0,\text{MPE}}$ and check against $5$ (minimum) and $10$ (ideal).
- **Traps & conventions:** Watch units: $L$ is in $\text{mm}$, while $E_{0,\text{MPE}}$ outputs $\mu\text{m}$ ($1\ \text{mm} = 1000\ \mu\text{m}$).
- **Sanity check:** $E_{0,\text{MPE}}$ must exceed the base floor $A$ and grow linearly at roughly $2\text{ to }5\ \mu\text{m}$ per meter.

### Pattern 3: Optical Comparator Magnification and Stage Geometry
- **Spot it:** Screen diameter $D_{\text{screen}}$, lens magnification $M$ ($10\times, 20\times, 50\times$), magnification accuracy ($\pm 0.1\%$), or stage translations $(\Delta X, \Delta Y)$.
- **3-Minute Steps:**
  1. Max field of view: $\text{FOV} = D_{\text{screen}} / M$.
  2. Overlay error: $e_{\text{mag}} = \pm L_{\text{feat}} \times (\text{accuracy}\% / 100)$.
  3. Stage chord and angle: $C = \sqrt{\Delta X^2 + \Delta Y^2}$ and $\alpha = \arctan(\Delta Y / \Delta X)$.
- **Traps & conventions:** Do not apply lens magnification error to crosshair-to-crosshair stage DRO measurements; stage error governs those.
- **Sanity check:** Higher magnification $M$ shrinks FOV proportionally ($20\times$ sees half the width of $10\times$).

### Pattern 4: Laser Interferometer Fringe, Edlen, and Alignment Errors
- **Spot it:** Vacuum wavelength $\lambda_0 = 632.991\ \text{nm}$, fringe count $N$, single/double pass $k_{\text{pass}}$, air $T, P, \text{RH}$, misalignment $\theta$, or deadpath $L_{\text{dead}}$.
- **3-Minute Steps:**
  1. Compute $\Delta n_{\text{ppm}} = -0.93\Delta T_{\text{air}} + 0.27\Delta P_{\text{hPa}} - 0.01\Delta \text{RH}$, then $n_{\text{air}} = 1.0002718 + \Delta n_{\text{ppm}} \times 10^{-6}$.
  2. $\lambda_{\text{air}} = \lambda_0 / n_{\text{air}}$, and $L_{\text{raw}} = N \lambda_{\text{air}} / (2 k_{\text{pass}})$.
  3. Normalize part temperature if needed: $L_{20} = L_{\text{raw}} / [1 + \alpha(T_{\text{part}} - 20)]$.
  4. Cosine error: $\Delta L_{\text{cos}} = -L(1 - \cos\theta)$. Deadpath drift: $e_{\text{dead}} = L_{\text{dead}} \cdot \Delta n_{\text{ppm}} \times 10^{-6}$.
- **Traps & conventions:** Convert $\text{kPa}$ to $\text{hPa}$ ($\times 10$) before using $0.27\ \text{ppm/hPa}$, and keep $\Delta T_{\text{air}}$ (affecting $n_{\text{air}}$) separate from $\Delta T_{\text{part}}$ (affecting metal expansion $\alpha$).
- **Sanity check:** For $N \approx 3.16 \times 10^6$ single-pass He-Ne fringes, $L$ is close to $1000\ \text{mm}$ ($1\ \text{m}$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| **Effective stylus tip radius** | $r_{\text{eff}} = r_{\text{ball}} - \delta_{\text{pre-travel}}$ | $r_{\text{eff}}, r_{\text{ball}}$: effective & physical ball radius ($\text{mm}$); $\delta_{\text{pre-travel}}$: pre-travel ($\text{mm}$) |
| **Compensated 1D bore / boss** | $D_{\text{bore}} = \Delta x_{\text{center}} + 2r_{\text{eff}}$; $W_{\text{boss}} = \Delta x_{\text{center}} - 2r_{\text{eff}}$ | $\Delta x_{\text{center}}$: ball-center span ($\text{mm}$) |
| **Stylus shanking clearance** | $c_{\text{rad}} = \dfrac{d_{\text{ball}} - d_{\text{stem}}}{2} > h\tan\theta$ | $d_{\text{ball}}, d_{\text{stem}}$: ball & stem dia. ($\text{mm}$); $h$: wall depth ($\text{mm}$); $\theta$: tilt |
| **ISO 10360-2 volumetric MPE** | $E_{0,\text{MPE}} = A + \dfrac{B \cdot L}{1000}$ | $E_{0,\text{MPE}}, A$: $\mu\text{m}$; $L$: measured length ($\text{mm}$); $B$: slope ($\mu\text{m/m}$) |
| **Gauge maker's ratio** | $\text{TUR} = \dfrac{T}{E_{0,\text{MPE}}} \ge 5\text{ (min) or }10\text{ (ideal)}$ | $T$: feature tolerance ($\mu\text{m}$) |
| **Comparator field of view** | $\text{FOV} = \dfrac{D_{\text{screen}}}{M}$ | $D_{\text{screen}}$: screen diameter ($\text{mm}$); $M$: lens magnification |
| **Comparator stage chord** | $C = \sqrt{\Delta X^2 + \Delta Y^2}$, $\alpha = \arctan(\Delta Y/\Delta X)$ | $\Delta X, \Delta Y$: stage travel ($\text{mm}$); $\alpha$: angle |
| **Interferometer displacement** | $\Delta x = \dfrac{N \cdot \lambda_{\text{air}}}{2\,k_{\text{pass}}}$ | $N$: fringe count; $\lambda_{\text{air}}$: wavelength in air ($\text{nm}$); $k_{\text{pass}} = 1\text{ or }2$ |
| **Air wavelength & Edlen shift** | $\lambda_{\text{air}} = \dfrac{\lambda_0}{n_{\text{air}}}$, $\Delta n_{\text{ppm}} \approx -0.93\Delta T + 0.27\Delta P_{\text{hPa}} - 0.01\Delta \text{RH}$ | $\lambda_0 = 632.991354\ \text{nm}$; $n_{\text{std}} = 1.0002718$ ($20\ {}^{\circ}\text{C}$, $1013.25\ \text{hPa}$, $50\%$) |
| **Part thermal normalization** | $L_{20} = \dfrac{L_{\text{raw}}}{1 + \alpha(T_{\text{part}} - 20)}$ | $\alpha$: thermal coeff. ($\text{K}^{-1}$); $T_{\text{part}}$: part temp (${}^{\circ}\text{C}$) |
| **Laser cosine error** | $\Delta L_{\text{cos}} = -L(1 - \cos\theta) \approx -\dfrac{1}{2}L\theta^2$ | $L$: true axis travel ($\text{mm}$); $\theta$: beam misalignment ($\text{rad}$) |
| **Laser deadpath drift** | $e_{\text{dead}} = L_{\text{dead}} \cdot \Delta n_{\text{ppm}} \times 10^{-6}$ | $L_{\text{dead}}$: zero-datum air gap ($\text{mm}$) |

---

## Appendix B. Board traps

1. **Adding $2r_{\text{eff}}$ to an external width:** Internal bores add $2r_{\text{eff}}$ to the ball-center span; external bosses and webs subtract $2r_{\text{eff}}$.
2. **Using physical $r_{\text{ball}}$ instead of $r_{\text{eff}}$:** Touch-trigger pre-travel shrinks the effective tip radius; always use the qualified $r_{\text{eff}}$.
3. **Probing 3 or 4 points and trusting bore roundness:** Minimum mathematical point counts build a substitute feature but cannot detect ovality or lobing.
4. **Confusing least-squares (LSQ) with GO-gauge fit:** LSQ averages form error; Taylor's Principle and Rule #1 correspond to Maximum Inscribed (bore) and Minimum Circumscribed (shaft).
5. **Misreading $L$ units in $E_{0,\text{MPE}}$:** In $E_{0,\text{MPE}} = A + B \cdot L/1000$, $L$ enters in **millimeters**, while the resulting error is in **micrometers**.
6. **Applying overlay magnification error to stage translation:** Lens magnification tolerance ($\pm 0.1\%$) affects Mylar overlay charts, not crosshair-to-crosshair $X$-$Y$ stage DRO readings.
7. **Forgetting the factor of $2$ in single-pass interferometry:** A single-pass retroreflector shifts optical path by $2\,\Delta x$, so one fringe equals $\lambda_{\text{air}}/2$, not $\lambda_{\text{air}}$.
8. **Mixing up $\text{kPa}$ and $\text{hPa}$ in Edlen's formula:** Standard atmospheric pressure is $101.325\ \text{kPa} = 1013.25\ \text{hPa}$; the $+0.27\ \text{ppm}$ coefficient is per **$\text{hPa}$** ($1\ \text{mbar}$), or $+2.7\ \text{ppm/kPa}$.
9. **Sign of laser cosine error:** Unlike contact probes tilted against a surface, a misaligned laser beam always **under-reads** true axis travel ($L\cos\theta < L$).
10. **Ignoring pressure changes inside a $20\ {}^{\circ}\text{C}$ lab:** Even at constant $20\ {}^{\circ}\text{C}$, barometric weather swings alter air refractive index and cause both wavelength error and deadpath drift.

---

## Appendix C. Source index

### Reference Mapping

| Source | Scope in This Pack | Sections |
|---|---|---|
| **Jain, *Engineering Metrology* (20th ed.)** | Optical projectors (Ch. 4), laser interferometry (Ch. 8), CMM architecture & probing (Ch. 12) | Sections 1, 3, 4, 5 |
| **Galyer & Shotbolt, *Metrology for Engineers* (5th ed.)** | Profile projectors (Ch. 4), heterodyne laser interferometry (Ch. 7), coordinate metrology (Ch. 8) | Sections 1, 3, 4, 5 |
| **Oberg et al., *Machinery's Handbook* (31st ed.)** | Stylus materials, scanning vs. trigger probes, comparator workflows, laser alignment | Sections 1 to 5 |
| **ISO 10360-2:2009 / ASME B89.4.10360.2 & ISO 10360-5** | Volumetric length error $E_{0,\text{MPE}}$, $E_{150,\text{MPE}}$, repeatability $R_{0,\text{MPL}}$, probing error $P_{\text{FTU,MPE}}$ | Section 2 |
| **Mitutoyo *Understanding CMM Specifications and Calibration*** | $E_{0,\text{MPE}}$ volume equation example (p. 13) | Section 2 |
| **JIS B 7184 & ASME Y14.5** | Profile projector telecentricity/magnification; 3-2-1 datum alignment & Rule #1 | Sections 2, 3 |
| **Edlen / Birch & Downs (NIST)** | Stabilized He-Ne vacuum wavelength $\lambda_0$ and linearized air refractive index coefficients | Sections 4, 5 |

### Figure Index

| File (in `Images/`) | Section | Description & Technical Basis |
|---|---|---|
| `cmm-01-bridge-architecture-and-probing.webp` | Section 1.2 | Moving-bridge CMM axes, granite base, air bearings, effective tip radius $r_{\text{eff}}$, and stem shanking |
| `cmm-02-321-datum-and-iso10360.webp` | Section 2.1 | 3-2-1 datum alignment (6 DOF) and ISO 10360-2 volumetric error envelope $\pm E_{0,\text{MPE}}$ |
| `cmm-03-optical-comparator-telecentric.webp` | Section 3.1 | Horizontal profile projector optical path and telecentric vs. perspective focus-shift comparison |
| `cmm-04-laser-interferometer-optics.webp` | Section 4.2 | Heterodyne Zeeman-split He-Ne interferometer with polarizing beamsplitter and corner cubes |
| `cmm-05-cosine-deadpath-and-hierarchy.webp` | Section 5.2 | Laser cosine misalignment ($\Delta L_{\text{cos}} = -L(1-\cos\theta)$) and metrology resolution hierarchy |
