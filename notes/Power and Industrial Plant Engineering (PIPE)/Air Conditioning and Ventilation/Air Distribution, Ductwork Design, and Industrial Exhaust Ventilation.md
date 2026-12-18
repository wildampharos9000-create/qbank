---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Ventilation & air distribution"
subtopic:
  - "Ducts & outlets"
  - "Ventilation requirements"
concepts:
  - "static pressure, velocity pressure, total pressure, Pitot tube, fan total pressure (FTP), fan static pressure (FSP)"
  - "Darcy-Weisbach friction loss, Fanning vs. Darcy friction factor, Fritzsche duct friction formula, duct friction chart"
  - "Huebscher rectangular equivalent diameter (De) vs. hydraulic diameter (Dh), aspect ratio penalty"
  - "dynamic losses in elbows, turning vanes, splitters, gradual and sudden enlargements, Borda-Carnot loss, static regain, contractions, divided-flow tees"
  - "duct pressure classifications, galvanized iron sheet gauges, velocity limits for noise control, duct leakage allowance"
  - "Velocity Reduction, Equal Friction, and Static Regain duct sizing methods, critical path (index run)"
  - "room air diffusion, occupied zone, draft equation, ADPI, primary/secondary/total air, induction ratio, throw, drop, spread, Coanda effect, ASHRAE outlet groups A-E, return air openings"
  - "clean rooms (conventional vs. laminar flow), HEPA filters, air locks, air curtains, air showers"
  - "fan-duct system resistance curve, resistances in series and parallel, fan speed and density scaling, fans in series and parallel, System Effect Factor (SEF)"
  - "industrial dilution ventilation, solvent evaporation TLV dilution, PSME machinery-room refrigerant exhaust and discharge clearances"
  - "local exhaust ventilation (LEV), DallaValle capture velocity equations (flanged, unflanged, slot), hood entry loss, hood static pressure, coefficient of entry (Ce), minimum transport velocity, static-pressure branch balancing vs. blast gates"
sources:
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (Tata McGraw-Hill, 2009), Ch. 21 Transmission and Distribution of Air (pp. 696-746), Ch. 22 Fans (Sec. 22.5-22.6, pp. 753-765)"
  - "R. S. Capote and J. A. Mandawe, Industrial Plant Engineering Reviewer, Ch. 6 Air Conditioning (pp. VI-19 to VI-23)"
  - "ASHRAE Handbook - Fundamentals (Duct Design, Space Air Diffusion) and ASHRAE Standard 62.1"
  - "ACGIH, Industrial Ventilation: A Manual of Recommended Practice for Design"
  - "Philippine Mechanical Engineering (PSME) Code"
status: unread
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - ductwork
  - air-distribution
  - industrial-exhaust
  - PIPE
semester: "4th Year - 1st Semester"
needs:
  - "[[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]]"
  - "[[Fans and Blowers]]"
  - "[[Pipe Flow, Losses and Networks]]"
---

# Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation

> [!abstract] Overview
> - **Section 1 (Pressures and duct flow):** Defines static, velocity, and total pressure in sheet-metal ducts, connects Bernoulli's energy equation to fan total pressure (FTP) and fan static pressure (FSP), and traces the full pressure grade line across an inlet-fan-outlet system.
> - **Section 2 (Friction loss and equivalent diameter):** Applies the Darcy-Weisbach and Fritzsche equations to straight ducts, clarifies the Darcy versus Fanning factor-of-4 split, and contrasts Huebscher's rectangular equivalent diameter ($D_e$) against the hydraulic diameter ($D_h$).
> - **Section 3 (Dynamic losses and static regain):** Evaluates local pressure losses in elbows, splitters, enlargements, contractions, suction inlets, and branch tees, with full treatment of static regain and the Borda-Carnot expansion loss.
> - **Section 4 (Construction and duct sizing methods):** Covers duct materials, pressure classes, sheet-metal gauges, noise-limited velocities, leakage allowances, and step-by-step sizing by Velocity Reduction, Equal Friction, and Static Regain.
> - **Section 5 (Room air diffusion and clean spaces):** Covers occupied-zone comfort limits, primary/secondary air entrainment, throw, drop, spread, Coanda attachment, ASHRAE outlet groups A to E, return placement, clean rooms, and air curtains.
> - **Section 6 (Fan-duct interaction and system effect):** Couples the duct parabolic resistance curve to fan curves for single, series, and parallel fans, speed/density changes, and AMCA System Effect losses.
> - **Section 7 (Industrial dilution and local exhaust ventilation):** Derives solvent evaporation dilution rates, PSME machinery-room exhaust and discharge clearances, DallaValle hood capture airflows, hood static pressure, minimum transport velocities, and balanced versus blast-gate exhaust networks.
> - **Section 8, Solving Guide, and Appendices A-C:** Eight folded self-checks, a 3-minute board-exam solving guide, a grouped formula sheet, fourteen board traps, and a source and figure index.

**Sources.** C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009), Ch. 21 (pp. 696-746) and Ch. 22 (pp. 753-765) *(Arora 3e)*; R. S. Capote and J. A. Mandawe, *Industrial Plant Engineering Reviewer*, Ch. 6 (pp. VI-19 to VI-23) *(Capote & Mandawe)*; ASHRAE *Handbook - Fundamentals* and Standard 62.1 *(ASHRAE)*; ACGIH *Industrial Ventilation: A Manual of Recommended Practice for Design* *(ACGIH)*; Philippine Mechanical Engineering Code *(PSME Code)*.

**How to read this pack.** Sections 1 through 4 build the hydraulic backbone of supply and return ductwork (pressures, straight friction, fittings, and sizing methods). Section 5 shifts to what happens after air leaves the diffuser and enters the room. Section 6 couples the completed duct network back to the fan. Section 7 extends duct hydraulics to industrial contaminant control, where capture velocity, hood suction, and minimum transport velocity govern the design.

**Assumed background.** You should already know how to compute room supply airflow ($\dot{Q}_v$) and outdoor ventilation rates from [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]], fan heads, air power, and fan affinity laws from [[Fans and Blowers]], and Darcy-Weisbach friction, Colebrook-White roughness, and series/parallel conduit networks from [[Pipe Flow, Losses and Networks]].

---

## 1. Air-side pressures and duct flow fundamentals

A central air-handling unit (AHU) pulls a mixture of outdoor air and recirculated room air through filters and a cooling coil, boosts its pressure across a centrifugal or axial fan, and pushes it through sheet-metal trunks and branches to ceiling diffusers or wall grilles. Because ducts sit above suspended ceilings or inside vertical shafts with tight clearances, every meter of run, elbow, transition, and damper resists airflow. Without enough fan pressure to overcome the highest-resistance path from intake to terminal outlet, the farthest rooms receive little air while rooms near the fan become noisy and drafty.

In low-pressure HVAC ductwork, total pressure changes are typically 100 to 1,500 Pa (about 0.1% to 1.5% of atmospheric pressure). Because that pressure variation is tiny compared to 101.325 kPa, air density stays nearly constant along the duct and the flow behaves as an incompressible fluid *(Arora 3e, Sec. 21.2, p. 706)*. Air ducts operate on the **principle of pressure difference**: air moves from a region of higher total pressure to a region of lower total pressure, and any energy dissipated by wall shear or turbulent eddies reduces total pressure permanently.

> [!tip] Quick fact
> - **Standard air density:** $\rho = 1.2\text{ kg/m}^3$ ($0.075\text{ lb/ft}^3$) at $20{}^\circ\text{C}$ ($68{}^\circ\text{F}$) and $101.325\text{ kPa}$.
> - **Pressure unit conversions:** $1\text{ mm H}_2\text{O} = 9.81\text{ Pa}$; $1\text{ cm H}_2\text{O} = 98.1\text{ Pa}$; $1\text{ in. wg} = 249.1\text{ Pa}$.
> - **Standard-air velocity pressure shortcuts:** $p_V = 0.6 C^2\text{ Pa}$ or $p_V = (C / 4.04)^2\text{ mm H}_2\text{O}$ ($C$ in m/s); in USCS, $p_V = (V / 4005)^2\text{ in. wg}$ ($V$ in fpm).
> - **Pitot-static tube:** Measures total pressure ($p_T$) at the nose tap and static pressure ($p_S$) at the side taps; the differential reading is velocity pressure ($p_V = p_T - p_S$).

### 1.1 Static pressure, velocity pressure, and total pressure

Starting from the steady-flow energy equation for adiabatic, frictionless, incompressible flow with negligible elevation change ($\Delta z \approx 0$), Bernoulli's equation in pressure units is:

$$p_S + \frac{1}{2}\rho C^2 = p_T = \text{constant}$$

*(Arora 3e, Eq. 21.14-21.16, p. 706)*

> [!info] Static, Velocity, and Total Pressure
> **Static pressure ($p_S$)** is the outward bursting (or inward collapsing) pressure exerted equally in all directions against the duct walls, measured perpendicular to the flow direction. It is positive (above atmospheric) on the discharge side of a fan and negative (vacuum, below atmospheric) on the suction side.
>
> **Velocity pressure ($p_V$)** is the kinetic energy per unit volume of the moving airstream and acts only in the direction of motion. It is always positive regardless of whether the duct is under suction or discharge pressure.
>
> **Total pressure ($p_T$)** is the algebraic sum of static pressure and velocity pressure, $p_T = p_S + p_V$. It measures the total mechanical energy per unit volume available in the airstream.
>
> Formulas (at standard air $\rho = 1.2\text{ kg/m}^3$):
> $$p_V = \frac{1}{2}\rho C^2 = 0.6 C^2\text{ Pa} = \left(\frac{C}{4.04}\right)^2\text{ mm H}_2\text{O}, \qquad C = 1.291\sqrt{p_V\text{ (Pa)}} = 4.04\sqrt{p_V\text{ (mm H}_2\text{O)}}$$
>
> Units: $p_S, p_V, p_T$ in Pa ($\text{N/m}^2$), $\text{mm H}_2\text{O}$, or $\text{in. wg}$; $C$ in m/s (or $V$ in fpm).
>
> *(Arora 3e, Sec. 21.2, Eqs. 21.15-21.20, pp. 706-707)*

### 1.2 Energy balance along a duct with a fan

In a real duct between sections 1 and 2, friction and fitting turbulence dissipate mechanical energy into an unnoticeable trace of heat, so total pressure always drops in the direction of flow unless a fan adds mechanical work:

$$p_{S1} + p_{V1} + \text{FTP} = p_{S2} + p_{V2} + \Delta p_L$$

*(Arora 3e, Eq. 21.26, p. 708)*

Here $\Delta p_L$ is the sum of all friction and dynamic pressure losses between sections 1 and 2, and **fan total pressure (FTP)** is the total pressure rise across the fan:

$$\text{FTP} = p_{T,\text{out}} - p_{T,\text{in}} = (p_{S,\text{out}} + p_{V,\text{out}}) - (p_{S,\text{in}} + p_{V,\text{in}})$$

Catalog fan ratings frequently quote **fan static pressure (FSP)**, defined by AMCA and ASHRAE as the fan total pressure minus the fan outlet velocity pressure:

$$\text{FSP} = \text{FTP} - p_{V,\text{out}} = p_{S,\text{out}} - p_{S,\text{in}} - p_{V,\text{in}}$$

Notice two physical consequences of these equations that appear repeatedly in board problems:
1. **Total pressure always steps down** across every duct run, coil, filter, elbow, and expansion, and jumps upward only across the fan.
2. **Static pressure can rise** in the direction of flow inside a diverging transition (diffuser), because velocity drops and converts velocity pressure back into static pressure (static regain).

![[acv-ad-01-duct-pressure-profiles.webp|480]]
*Total, static, and velocity pressure grade lines across an inlet duct, filter/coil, centrifugal fan, diffuser, and outlet duct, plotted from the verified values of Arora Example 21.6.*

> [!example] Worked Example 1. Fan Total Pressure and Duct Pressure Profile (Arora 3e, Example 21.6, pp. 734-737)
> A centrifugal fan with a $90\text{ cm} \times 70\text{ cm}$ outlet moves standard air at $\dot{Q}_v = 11.5\text{ m}^3/\text{s}$ through a system with a straight circular inlet duct ($D_1 = 90\text{ cm}$, $L_1 = 15\text{ m}$, Fanning friction factor $f_{F1} = 0.004$) and a straight circular outlet duct ($D_4 = 100\text{ cm}$, $L_4 = 60\text{ m}$, $f_{F4} = 0.0035$). Between the fan discharge and the $100\text{ cm}$ outlet duct sits a fan diffuser with pressure loss equal to one-third of the change in velocity pressure. The filter, damper, and cooling coil in the inlet duct have a combined pressure drop of $15\text{ mm H}_2\text{O}$, and the inlet entry loss is $0.5\,p_{V1}$. Air enters from and discharges to atmospheric pressure. Find: (a) the fan total pressure (FTP) and fan static pressure (FSP), and (b) the static pressures at the fan inlet and outlet.
>
> **Basis:** Standard air ($\rho = 1.2\text{ kg/m}^3$), $p_V = (C/4.04)^2\text{ mm H}_2\text{O}$, free exit to atmosphere ($p_{S4} = 0$). Note that Arora's friction factor $f_F$ is the Fanning factor ($\Delta p_f = 4 f_F (L/D) p_V$).
>
> **Step 1. Areas, velocities, and velocity pressures at inlet duct (1-2), fan outlet (3), and outlet duct (3'-4)**
> $$A_1 = \frac{\pi (0.90\text{ m})^2}{4} = 0.6362\text{ m}^2, \qquad C_1 = \frac{11.5\text{ m}^3/\text{s}}{0.6362\text{ m}^2} = 18.08\text{ m/s}$$
> $$p_{V1} = p_{V2} = \left(\frac{18.08}{4.04}\right)^2 = 20.02\text{ mm H}_2\text{O}$$
> $$A_3 = (0.90\text{ m})(0.70\text{ m}) = 0.6300\text{ m}^2, \qquad C_3 = \frac{11.5\text{ m}^3/\text{s}}{0.6300\text{ m}^2} = 18.25\text{ m/s}$$
> $$p_{V3} = \left(\frac{18.25}{4.04}\right)^2 = 20.42\text{ mm H}_2\text{O}$$
> $$A_4 = \frac{\pi (1.00\text{ m})^2}{4} = 0.7854\text{ m}^2, \qquad C_4 = \frac{11.5\text{ m}^3/\text{s}}{0.7854\text{ m}^2} = 14.64\text{ m/s}$$
> $$p_{V3'} = p_{V4} = \left(\frac{14.64}{4.04}\right)^2 = 13.14\text{ mm H}_2\text{O}$$
>
> **Step 2. Sum all pressure losses from atmospheric intake (0) to duct exit (4)**
> $$\Delta p_{\text{entry}} = 0.5(20.02\text{ mm H}_2\text{O}) = 10.01\text{ mm H}_2\text{O}$$
> $$\Delta p_{f,1\text{-}2} = 4(0.004)\left(\frac{15\text{ m}}{0.90\text{ m}}\right)(20.02\text{ mm H}_2\text{O}) = 5.34\text{ mm H}_2\text{O}$$
> $$\Delta p_{\text{apparatus}} = 15.00\text{ mm H}_2\text{O}$$
> $$\Delta p_{\text{diffuser}} = \frac{1}{3}(20.42 - 13.14)\text{ mm H}_2\text{O} = 2.43\text{ mm H}_2\text{O}$$
> $$\Delta p_{f,3'\text{-}4} = 4(0.0035)\left(\frac{60\text{ m}}{1.00\text{ m}}\right)(13.14\text{ mm H}_2\text{O}) = 11.03\text{ mm H}_2\text{O}$$
> $$\sum \Delta p_L = 10.01 + 5.34 + 15.00 + 2.43 + 11.03 = 43.81\text{ mm H}_2\text{O}$$
>
> **Step 3. Fan total pressure (FTP) and fan static pressure (FSP)**
> Since air enters at $p_{T0} = 0$ and exits to atmosphere with $p_{S4} = 0$ and kinetic energy $p_{V4} = 13.14\text{ mm H}_2\text{O}$ (dissipated after discharge):
> $$\text{FTP} = \sum \Delta p_L + p_{V4} = 43.81 + 13.14 = 56.95\text{ mm H}_2\text{O}\; (558.6\text{ Pa})$$
> $$\text{FSP} = \text{FTP} - p_{V3} = 56.95 - 20.42 = 36.53\text{ mm H}_2\text{O}\; (358.3\text{ Pa})$$
>
> **Step 4. Static pressures at fan inlet (2) and fan outlet (3)**
> $$p_{T2} = 0 - (\Delta p_{\text{entry}} + \Delta p_{f,1\text{-}2} + \Delta p_{\text{apparatus}}) = -(10.01 + 5.34 + 15.00) = -30.35\text{ mm H}_2\text{O}$$
> $$p_{S2} = p_{T2} - p_{V2} = -30.35 - 20.02 = -50.37\text{ mm H}_2\text{O}\text{ (vacuum)}$$
> $$p_{T3} = p_{T2} + \text{FTP} = -30.35 + 56.95 = +26.60\text{ mm H}_2\text{O}$$
> $$p_{S3} = p_{T3} - p_{V3} = 26.60 - 20.42 = +6.18\text{ mm H}_2\text{O}\text{ (positive gauge)}$$
>
> **Sanity check:** Across the diffuser, static pressure rises from $+6.18$ to $p_{S3'} = 26.60 - 2.43 - 13.14 = +11.03\text{ mm H}_2\text{O}$, which equals the exact friction drop $\Delta p_{f,3'\text{-}4} = 11.03\text{ mm H}_2\text{O}$ needed to reach $p_{S4} = 0$ at the exit.
>
> > [!success] Answer
> > $\text{FTP} = 56.95\text{ mm H}_2\text{O}$ ($558.6\text{ Pa}$), $\text{FSP} = 36.53\text{ mm H}_2\text{O}$, $p_{S2} = -50.37\text{ mm H}_2\text{O}$ (fan inlet), and $p_{S3} = +6.18\text{ mm H}_2\text{O}$ (fan outlet).[^ex21-6-round]

---

## 2. Straight-duct friction loss and rectangular equivalent diameter

When air slides along the galvanized steel wall of a straight duct, viscosity slows the boundary layer at the wall to zero velocity while the core moves at 5 to 15 m/s. That shear stress at the perimeter pulls backward on the entire airstream and converts static pressure steadily into heat along every meter of duct. A circular duct minimizes this drag because a circle has the smallest perimeter for a given cross-sectional area; any rectangular duct with the same airflow has more wall area touching the air and therefore more friction and sheet metal.

> [!tip] Quick fact
> - **Darcy vs. Fanning friction factor:** $f_{\text{Darcy}} = 4 f_{\text{Fanning}}$. Always check the magnitude: $f \approx 0.015$ to $0.04$ is Darcy ($\Delta p_f = f \frac{L}{D}\frac{\rho C^2}{2}$); $f_F \approx 0.003$ to $0.008$ is Fanning ($\Delta p_f = 4 f_F \frac{L}{D}\frac{\rho C^2}{2}$).
> - **Galvanized steel roughness:** $\varepsilon = 0.15\text{ mm}$ ($0.00015\text{ m}$ or $0.0005\text{ ft}$) for medium-smooth GI sheet metal with commercial joints *(Arora 3e, p. 710; ASHRAE)*.
> - **Huebscher's equivalent diameter:** $D_e = 1.30 \dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$ matches equal volumetric flow $\dot{Q}_v$ and equal friction rate $\Delta p_f / L$.
> - **Maximum recommended aspect ratio:** Keep $AR = a/b \le 4:1$ (ideally close to square) to avoid steep sheet-metal and friction penalties.

### 2.1 Darcy-Weisbach and Fritzsche friction relations

From [[Pipe Flow, Losses and Networks]], the straight-duct frictional pressure drop for a circular duct of diameter $D$ and length $L$ is given by the **Darcy-Weisbach equation**:

$$\Delta p_f = f \left(\frac{L}{D}\right) \left(\frac{\rho C^2}{2}\right) = f \left(\frac{L}{D}\right) p_V$$

where $f$ is the dimensionless **Darcy friction factor** *(Capote & Mandawe, p. VI-20; ASHRAE)*. In Arora 3e (Eq. 21.29, p. 710), the equation is written with the **Fanning friction factor** $f_F = f/4$ as $\Delta p_f = 4 f_F (L/D) p_V$. Both give the exact same pressure drop once you match the factor to its equation.

For turbulent flow in commercial galvanized iron (GI) ducts ($\varepsilon = 0.15\text{ mm}$), $f$ follows the Colebrook-White relation. Combining Colebrook-White with standard air properties yields **Fritzsche's empirical formula**, which underlies the ASHRAE and Arora duct friction charts *(Arora 3e, Eqs. 21.31-21.33, pp. 710-711)*:

$$\frac{\Delta p_f}{L} = 0.022243\,\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\;\left(\frac{\text{Pa}}{\text{m}}\right) = 0.002268\,\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\;\left(\frac{\text{mm H}_2\text{O}}{\text{m}}\right)$$

Solving explicitly for the required round duct diameter $D$ (in m) from airflow $\dot{Q}_v$ (in $\text{m}^3/\text{s}$) and target friction rate $\Delta p_f/L$:

$$D = 0.4652\,\frac{\dot{Q}_v^{0.372}}{(\Delta p_f/L\text{ in Pa/m})^{0.201}} = 0.2948\,\frac{\dot{Q}_v^{0.372}}{(\Delta p_f/L\text{ in mm H}_2\text{O/m})^{0.201}}$$

Look closely at the exponent $D^{-4.973} \approx D^{-5}$: shrinking a duct diameter by just 13% nearly **doubles** its frictional pressure drop per meter at the same airflow. When air density or temperature departs from standard conditions ($20{}^\circ\text{C}$, $101.325\text{ kPa}$), friction loss scales approximately as $\Delta p_f \propto \rho$ (for altitude/pressure changes at fixed volume flow) and $\Delta p_f \propto T^{-0.857}$ (for absolute temperature $T$ in K) *(Arora 3e, p. 712)*.

### 2.2 Rectangular equivalent diameter ($D_e$) vs. hydraulic diameter ($D_h$)

Buildings have flat ceilings and rectangular beams, so ducts are frequently fabricated with rectangular cross-sections of sides $a$ and $b$ (aspect ratio $AR = a/b \ge 1$). Two different "equivalent diameters" appear in engineering textbooks and Philippine ME board exams, and confusing them causes errors of 10% to 55%:

> [!info] Huebscher Equivalent Diameter ($D_e$) vs. Hydraulic Diameter ($D_h$)
> **Hydraulic diameter ($D_h$)** is a geometric ratio equal to four times cross-sectional area divided by wetted perimeter. It matches friction loss only when the rectangular and circular ducts have the **same mean velocity ($C$)** rather than the same volumetric flow rate.
> $$D_h = \frac{4A}{P} = \frac{2ab}{a+b}$$
>
> **Huebscher's equivalent diameter ($D_e$)** is the diameter of a circular duct that produces the **same friction loss per unit length ($\Delta p_f/L$)** at the **same volumetric flow rate ($\dot{Q}_v$)** as the $a \times b$ rectangular duct. Because the rectangular duct has a larger cross-sectional area and lower mean velocity than its Huebscher equivalent round duct, $D_e$ is always larger than $D_h$.
> $$D_e = 1.30\,\frac{(ab)^{0.625}}{(a+b)^{0.25}}$$
>
> Units: $a, b, D_h, D_e$ in the same length unit (m, mm, cm, or in.).
>
> *(Arora 3e, Sec. 21.3.1, Eq. 21.38, p. 713; ASHRAE Handbook - Fundamentals)*

> [!warning] Philippine ME Board Convention Split: $D_e$ vs. $D_h$
> In ASHRAE and Arora 3e, "equivalent diameter" of a rectangular air duct always means **Huebscher's $D_e$** (because duct sizing fixes $\dot{Q}_v$ and $\Delta p_f/L$, not velocity). In older Philippine reviewer problems (such as Capote & Mandawe Prob. 18, p. VI-21), "equivalent diameter" is sometimes computed using the **hydraulic diameter** $D_h = 2ab/(a+b)$.
> - Always compute Huebscher's $D_e$ first for air-duct sizing or duct-replacement problems (especially when aspect ratio is given).
> - If a problem explicitly states "hydraulic equivalent diameter" or provides the hint $R_h = D/4 = A/P$, use $D_h = 2ab/(a+b)$.

![[acv-ad-02-aspect-ratio-de.webp|480]]
*Left: Sheet-metal perimeter penalty of a rectangular duct relative to a circular duct carrying the same airflow at the same friction rate (from Huebscher's equation). Right: Divergence between Huebscher's $D_e$ and hydraulic diameter $D_h$ as aspect ratio increases.*

At an aspect ratio of $4:1$, a rectangular duct requires **54% more sheet metal** than a round duct of equal capacity and friction rate; at $8:1$, the penalty exceeds **108%**, and $D_e$ is 55% larger than $D_h$.

> [!example] Worked Example 2. Straight Circular Duct Friction Loss and Velocity (Capote & Mandawe, Ch. 6, Probs. 15-16, pp. VI-19 to VI-20)
> **(a)** Compute the pressure drop of $30{}^\circ\text{C}$ air flowing at a mean velocity of $8\text{ m/s}$ in a circular sheet-metal duct $300\text{ mm}$ in diameter and $15\text{ m}$ long. Use Darcy friction factor $f = 0.02$ and $\rho = 1.1644\text{ kg/m}^3$.
>
> **(b)** A pressure difference of $350\text{ Pa}$ is available to force $20{}^\circ\text{C}$ air ($\rho = 1.204\text{ kg/m}^3$) through a circular sheet-metal duct $450\text{ mm}$ in diameter and $25\text{ m}$ long with $f = 0.016$. Find the mean air velocity.
>
> **Basis:** Incompressible steady turbulent flow; Darcy-Weisbach friction formula (magnitude $f = 0.016$ to $0.02$ confirms Darcy convention).
>
> **Step 1. Part (a): Direct Darcy-Weisbach pressure drop**
> $$\Delta p_f = f\left(\frac{L}{D}\right)\left(\frac{\rho C^2}{2}\right)$$
> $$\Delta p_f = (0.02)\left(\frac{15\text{ m}}{0.30\text{ m}}\right)\left(\frac{(1.1644\text{ kg/m}^3)(8\text{ m/s})^2}{2}\right) = (1.0)(37.26\text{ Pa}) = 37.26\text{ Pa}$$
>
> **Step 2. Part (b): Solve Darcy-Weisbach for velocity $C$**
> $$C = \sqrt{\frac{2 D\,\Delta p_f}{f L \rho}}$$
> $$C = \sqrt{\frac{2(0.450\text{ m})(350\text{ Pa})}{(0.016)(25\text{ m})(1.204\text{ kg/m}^3)}} = \sqrt{\frac{315}{0.4816}} = \sqrt{654.07} = 25.57\text{ m/s}\; (83.91\text{ ft/s})$$
>
> > [!success] Answer
> > **(a)** $\Delta p_f = 37.26\text{ Pa}$; **(b)** $C = 25.57\text{ m/s}$ ($83.91\text{ ft/s}$).

> [!example] Worked Example 3. Rectangular Replacement Duct and $D_e$ vs. $D_h$ Comparison (Arora 3e Sec. 21.3.1; Capote & Mandawe Prob. 18, p. VI-21)
> **(a)** A round duct of diameter $D = 457\text{ mm}$ ($18\text{ in.}$) is to be replaced by a rectangular duct with an aspect ratio of $4:1$ carrying the same airflow at the same friction rate. Find the rectangular duct dimensions $a$ and $b$.
>
> **(b)** A rectangular aluminum duct measures $0.25\text{ m} \times 2.0\text{ m}$. Compute both its Huebscher equivalent diameter $D_e$ and its hydraulic diameter $D_h$.
>
> **Basis:** Equal flow and equal friction rate govern part (a) (Huebscher's equation). Part (b) compares both conventions directly.
>
> **Step 1. Part (a): Express Huebscher's equation in terms of $b$ and $AR = a/b = 4$**
> $$D_e = 1.30\,\frac{(ab)^{0.625}}{(a+b)^{0.25}} = 1.30\,\frac{(4 b^2)^{0.625}}{(5 b)^{0.25}} = 1.30\,\frac{4^{0.625}}{5^{0.25}}\,b = 1.30\left(\frac{2.3784}{1.4953}\right)b = 2.0677\,b$$
> $$b = \frac{457\text{ mm}}{2.0677} = 221.0\text{ mm}\; (8.70\text{ in.})$$
> $$a = 4b = 4(221.0\text{ mm}) = 884.1\text{ mm}\; (34.8\text{ in.})$$
>
> **Step 2. Part (b): Compare Huebscher $D_e$ and hydraulic $D_h$ for $0.25\text{ m} \times 2.0\text{ m}$**
> $$D_e = 1.30\,\frac{(2.0\text{ m} \times 0.25\text{ m})^{0.625}}{(2.0\text{ m} + 0.25\text{ m})^{0.25}} = 1.30\,\frac{(0.50)^{0.625}}{(2.25)^{0.25}} = 1.30\left(\frac{0.6484}{1.2247}\right) = 0.688\text{ m}\; (\approx 0.70\text{ m})$$
> $$D_h = \frac{2ab}{a+b} = \frac{2(2.0\text{ m})(0.25\text{ m})}{2.0\text{ m} + 0.25\text{ m}} = \frac{1.00}{2.25} = 0.444\text{ m}\; (1.46\text{ ft})$$
>
> > [!success] Answer
> > **(a)** $884\text{ mm} \times 221\text{ mm}$ ($35\text{ in.} \times 9\text{ in.}$ nominal); **(b)** Huebscher $D_e = 0.688\text{ m}$ ($\approx 0.70\text{ m}$), whereas hydraulic diameter $D_h = 0.444\text{ m}$ ($1.46\text{ ft}$).

---

## 3. Dynamic losses in fittings and static regain

Every time air turns a corner in an elbow, expands into a wider trunk, squeezes into a reducer, or splits off into a branch take-off, the streamlines separate from the duct wall and spin into turbulent eddies. Those eddies consume kinetic energy and convert it irreversibly into heat. Unlike straight-duct wall shear, these **dynamic (local) losses** scale directly with the local velocity pressure rather than duct length.

> [!tip] Quick fact
> - **Dynamic loss equation:** $\Delta p_d = C_0\,p_V = K\,p_V$, where $C_0$ (or $K$) is the dimensionless local loss coefficient referenced to the specified section velocity pressure.
> - **Equivalent length conversion:** $L_{\text{eq}} = K D / f$ (using Darcy $f$), useful for adding fitting losses directly into straight-duct friction runs.
> - **Static regain in an enlargement:** $\text{SR} = p_{S2} - p_{S1} = R(p_{V1} - p_{V2})$, with total pressure loss $\Delta p_L = (1 - R)(p_{V1} - p_{V2})$.
> - **Key suction/discharge coefficients:** Abrupt suction inlet $K = 0.85$; bell-mouth entry $K = 0.03$; abrupt contraction $K_2 = 0.50$; free discharge $K = 1.0$ (all exit $p_V$ is lost).

### 3.1 Elbows with turning vanes and splitters

In a curved elbow of width $W$ (in the plane of the turn), height $H$ (perpendicular to the turn), and centerline radius $R_c$, centrifugal force pushes high-speed air toward the outer heel while low-pressure separation eddies form at the inner throat. Two geometric ratios control the loss *(Arora 3e, Sec. 21.4.1, pp. 717-721)*:
- **Radius-to-width ratio ($R_c/W$):** Increasing $R_c/W$ from a sharp $0.5$ to $1.5$ cuts elbow loss sharply; above $R_c/W \approx 1.5$ to $2.0$, added radius gives diminishing returns.
- **Aspect ratio in the turn ($H/W$):** Turning a flat duct "the easy way" (large $H/W$) produces lower dynamic loss than turning it "the hard way" (small $H/W$).

When ceiling space forces a tight bend, installing **splitters** (curved sheet-metal vanes parallel to the bend) divides one wide, low-$R_c/W$ turn into several narrow, high-$R_c/W$ turns. For $n$ splitters inserted between throat radius $R_0$ and heel radius $R_{n+1}$ (overall curve ratio $k = R_0/R_{n+1}$), the equal-curve-ratio placement rule is *(Arora 3e, Sec. 21.4.1, pp. 720-721)*:

$$CR = k^{1/(n+1)}, \qquad R_1 = \frac{R_0}{CR}, \quad R_2 = \frac{R_1}{CR}, \dots$$

For a mitered ($90^\circ$ square) elbow or large aspect ratios, closely spaced **turning vanes** are used instead of curved splitters.[^ex21-3-typo]

### 3.2 Enlargements and static regain

When a duct enlarges from section 1 ($C_1$) to section 2 ($C_2 < C_1$), the airstream slows down. By Bernoulli's equation, the drop in velocity pressure $(p_{V1} - p_{V2})$ tries to convert into an increase in static pressure, called **static regain (SR)** *(Arora 3e, Sec. 21.4.2, pp. 721-723)*:

> [!info] Static Regain (SR) and Static Regain Factor ($R$)
> **Static regain** is the actual rise in static pressure $(p_{S2} - p_{S1})$ achieved when air decelerates in an enlargement or after a branch take-off.
>
> **Static regain factor ($R$)** is the fraction of the velocity pressure drop $(p_{V1} - p_{V2})$ actually recovered as static pressure; the remainder $(1 - R)$ is dissipated as turbulent total pressure loss $\Delta p_L$.
>
> Formulas:
> $$\text{SR} = p_{S2} - p_{S1} = (p_{V1} - p_{V2}) - \Delta p_L = R(p_{V1} - p_{V2})$$
> $$\Delta p_L = (1 - R)(p_{V1} - p_{V2})$$
>
> Typical values: $R = 1.0$ (ideal frictionless diffuser); $R = 0.75$ to $0.90$ (well-designed round straight-through take-off); $R = 0.50$ (poorly proportioned rectangular take-off).
>
> *(Arora 3e, Eqs. 21.43-21.44, pp. 721-722, 726)*

In a **sudden (abrupt) enlargement**, applying momentum balance $(p_{S1} - p_{S2})A_2 = \dot{m}(C_2 - C_1)$ gives the exact **Borda-Carnot total pressure loss** and the corresponding minimum static regain *(Arora 3e, Eqs. 21.47-21.49, pp. 722-723)*:

$$(\Delta p_L)_{\text{sudden}} = \frac{1}{2}\rho (C_1 - C_2)^2 = \left(\frac{A_2}{A_1} - 1\right)^2 p_{V2} = \left(1 - \frac{A_1}{A_2}\right)^2 p_{V1}$$

$$\text{SR}_{\text{sudden}} = p_{S2} - p_{S1} = \rho C_2 (C_1 - C_2) = \rho C_1^2 \left(\frac{A_1}{A_2}\right)\left(1 - \frac{A_1}{A_2}\right)$$

For a **gradual (conical) enlargement** with included angle $\theta$, the actual loss is a fraction $K_r$ of the sudden enlargement loss ($\Delta p_L = K_r (\Delta p_L)_{\text{sudden}}$): $K_r = 0.17$ at $\theta = 5{}^\circ$, $0.22$ at $7{}^\circ$, $0.28$ at $10{}^\circ$, $0.45$ at $20{}^\circ$, $0.59$ at $30{}^\circ$, and $0.73$ at $40{}^\circ$ *(Arora 3e, Table 21.5, p. 723)*. Keeping the divergence angle $\theta \le 20{}^\circ$ prevents flow separation from the diffuser walls.

![[acv-ad-03-enlargement-static-regain.webp|480]]
*Pressure-profile comparison between a $20{}^\circ$ gradual enlargement ($R = 0.55$) and a sudden enlargement (Borda-Carnot eddy loss) for deceleration from $C_1 = 20\text{ m/s}$ to $C_2 = 5\text{ m/s}$ (Arora Example 21.4a).*

### 3.3 Contractions, openings, and branch take-offs

- **Contractions:** Accelerating flow is much more stable than decelerating flow. A gradual contraction with included angle $\theta = 30{}^\circ, 45{}^\circ, 60{}^\circ$ has very small loss coefficients $K_2 = 0.02, 0.04, 0.07$ based on downstream velocity pressure $p_{V2}$. An abrupt contraction forms a vena contracta inside the smaller duct and carries $K_2 = 0.50$ *(Arora 3e, Sec. 21.4.3, Table 21.5, pp. 723-724)*.
- **Suction and discharge openings:** An abrupt duct suction entry from a room has $K = 0.85$, whereas a smooth bell-mouth entrance drops $K$ to $0.03$. At a free discharge into a room, all exit kinetic energy is dissipated in room eddies ($K = 1.0$, $\Delta p_{\text{exit}} = p_{V,\text{exit}}$) *(Arora 3e, Sec. 21.4.4, pp. 725-726)*.
- **Divided-flow tees (branch take-offs):** In the straight-through main duct, velocity drops from $C_1$ to $C_2$ and produces static regain with $R \approx 0.75$ (or Stoecker & Jones loss $\Delta p_{\text{main}} = 0.4(1 - V_d/V_u)^2 p_{Vd}$). For the branch take-off itself, a $45{}^\circ$ wye has far lower loss than a $90{}^\circ$ tee: at equal branch and main velocity ($V_b/V_m = 1.0$), $K_b = 1.5$ for $90{}^\circ$, $0.77$ for $60{}^\circ$, and $0.43$ for $45{}^\circ$ *(Arora 3e, Table 21.6, p. 726)*.

> [!example] Worked Example 4. Static Regain in Gradual vs. Sudden Enlargements (Arora 3e Ex. 21.4a, pp. 724-725; Capote & Mandawe Prob. 20, p. VI-23)
> **(a)** In a standard-air duct enlargement, velocity drops from $C_1 = 20\text{ m/s}$ to $C_2 = 5\text{ m/s}$. Find the pressure loss and static regain for: (i) a $20{}^\circ$ gradual enlargement where $\Delta p_L = 0.45(p_{V1} - p_{V2})$, and (ii) an abrupt enlargement.
>
> **(b)** A sudden enlargement in a circular duct expands from $D_1 = 0.20\text{ m}$ upstream to $D_2 = 0.40\text{ m}$ downstream. The measured static pressures are $p_{S1} = 150\text{ Pa}$ and $p_{S2} = 200\text{ Pa}$ for $20{}^\circ\text{C}$ air ($\rho = 1.2041\text{ kg/m}^3$). Find the volumetric airflow rate $\dot{Q}_v$.
>
> **Basis:** Standard air $\rho = 1.2\text{ kg/m}^3$ in (a); $\rho = 1.2041\text{ kg/m}^3$ in (b). Borda-Carnot momentum balance governs sudden enlargements.
>
> **Step 1. Part (a): Velocity pressures and gradual vs. abrupt static regain**
> $$p_{V1} = 0.5(1.2\text{ kg/m}^3)(20\text{ m/s})^2 = 240.0\text{ Pa}, \qquad p_{V2} = 0.5(1.2\text{ kg/m}^3)(5\text{ m/s})^2 = 15.0\text{ Pa}$$
> For the $20{}^\circ$ gradual enlargement:
> $$\Delta p_{L,\text{grad}} = 0.45(240.0 - 15.0)\text{ Pa} = 101.25\text{ Pa}$$
> $$\text{SR}_{\text{grad}} = (240.0 - 15.0) - 101.25 = 123.75\text{ Pa}$$
> For the abrupt enlargement:
> $$\Delta p_{L,\text{abrupt}} = \frac{1}{2}(1.2\text{ kg/m}^3)(20 - 5)^2\text{ m}^2/\text{s}^2 = 135.0\text{ Pa}$$
> $$\text{SR}_{\text{abrupt}} = (240.0 - 15.0) - 135.0 = 90.0\text{ Pa}$$
>
> **Step 2. Part (b): Exact momentum/Bernoulli static regain in the $0.20\text{ m} \to 0.40\text{ m}$ enlargement**
> Area ratio:
> $$\frac{A_1}{A_2} = \left(\frac{0.20\text{ m}}{0.40\text{ m}}\right)^2 = 0.25$$
> Static pressure rise across a sudden enlargement:
> $$p_{S2} - p_{S1} = \rho C_1^2 \left(\frac{A_1}{A_2}\right)\left(1 - \frac{A_1}{A_2}\right)$$
> $$200\text{ Pa} - 150\text{ Pa} = (1.2041\text{ kg/m}^3)\,C_1^2 (0.25)(1 - 0.25) = 0.22577\,C_1^2$$
> $$C_1 = \sqrt{\frac{50}{0.22577}} = 14.88\text{ m/s}$$
> $$\dot{Q}_v = A_1 C_1 = \frac{\pi (0.20\text{ m})^2}{4}(14.88\text{ m/s}) = 0.468\text{ m}^3/\text{s} \approx 0.47\text{ m}^3/\text{s}$$
>
> > [!success] Answer
> > **(a)** Gradual $20{}^\circ$: $\Delta p_L = 101.25\text{ Pa}$, $\text{SR} = 123.75\text{ Pa}$; Abrupt: $\Delta p_L = 135.0\text{ Pa}$, $\text{SR} = 90.0\text{ Pa}$. **(b)** $\dot{Q}_v = 0.47\text{ m}^3/\text{s}$.[^capote-prob20]

> [!example] Worked Example 5. Downstream Main-Duct Static Pressure at a $60{}^\circ$ Branch Take-Off (Capote & Mandawe, Ch. 6, Prob. 19, pp. VI-21 to VI-22)
> A $0.30\text{ m} \times 0.40\text{ m}$ branch duct leaves a $0.30\text{ m} \times 0.60\text{ m}$ main duct at $60{}^\circ$. The main duct keeps constant dimensions after the take-off. Upstream flow is $\dot{Q}_u = 2.7\text{ m}^3/\text{s}$ at $p_{Su} = 250\text{ Pa}$ gauge, and the branch takes $\dot{Q}_b = 1.3\text{ m}^3/\text{s}$ of $20{}^\circ\text{C}$ air ($\rho = 1.2041\text{ kg/m}^3$). Find the downstream static pressure $p_{Sd}$ in the main duct using the Stoecker-Jones straight-through loss correlation $\Delta p_{\text{loss}} = 0.4(1 - V_d/V_u)^2 p_{Vd}$.
>
> **Basis:** Incompressible steady flow; constant main-duct area $A_u = A_d = 0.18\text{ m}^2$.
>
> **Step 1. Continuity and velocities**
> $$\dot{Q}_d = \dot{Q}_u - \dot{Q}_b = 2.7 - 1.3 = 1.4\text{ m}^3/\text{s}$$
> $$V_u = \frac{2.7\text{ m}^3/\text{s}}{(0.30\text{ m})(0.60\text{ m})} = 15.00\text{ m/s}, \qquad V_d = \frac{1.4\text{ m}^3/\text{s}}{0.18\text{ m}^2} = 7.78\text{ m/s}$$
>
> **Step 2. Velocity pressures and straight-through dynamic loss**
> $$p_{Vu} = \frac{1}{2}(1.2041\text{ kg/m}^3)(15.00\text{ m/s})^2 = 135.46\text{ Pa}$$
> $$p_{Vd} = \frac{1}{2}(1.2041\text{ kg/m}^3)(7.78\text{ m/s})^2 = 36.42\text{ Pa}$$
> $$\Delta p_{\text{loss}} = 0.4\left(1 - \frac{7.78}{15.00}\right)^2 (36.42\text{ Pa}) = 0.4(0.2317)(36.42) = 3.38\text{ Pa}$$
>
> **Step 3. Bernoulli energy balance for downstream static pressure $p_{Sd}$**
> $$p_{Sd} = p_{Su} + (p_{Vu} - p_{Vd}) - \Delta p_{\text{loss}} = 250.0 + (135.46 - 36.42) - 3.38 = 345.66\text{ Pa} \approx 346\text{ Pa}$$
>
> *(Note: Using Arora's conservative regain factor $R = 0.75$ gives $\Delta p_{\text{loss}} = 0.25(135.46 - 36.42) = 24.76\text{ Pa}$ and $p_{Sd} = 324.3\text{ Pa}$. Know which correlation the problem specifies.)*
>
> > [!success] Answer
> > $p_{Sd} = 346\text{ Pa}$ gauge (a net static regain of $+96\text{ Pa}$ downstream of the branch).[^capote-prob19-typo]

---

## 4. Duct construction and sizing methods

Designing a duct system is an economic trade-off between **first cost** (sheet metal, hangers, insulation, and ceiling height) and **operating cost** (fan power over the life of the building), bounded by **acoustic limits** (air rushing too fast past dampers and grilles generates hiss and rumble). Smaller ducts save metal up front but drive velocity up, multiplying pressure drop roughly as $D^{-5}$ and pushing noise above office or theater limits.

> [!tip] Quick fact
> - **Pressure classes (Arora 3e, p. 730):** Low pressure: $C < 600\text{ mpm}$ ($10\text{ m/s}$) and $p_S \le 5\text{ cm H}_2\text{O}$ ($490\text{ Pa}$); Medium pressure: $p_S$ up to $15\text{ cm H}_2\text{O}$; High pressure: $C > 600\text{ mpm}$ or $p_S = 15$ to $25\text{ cm H}_2\text{O}$.
> - **Duct leakage allowance:** Common HVAC practice allows **5% to 10%** airflow leakage when supply ducts run outside the conditioned space.
> - **Critical path (index run):** The single path from fan to terminal outlet with the highest total pressure loss sets the required fan total pressure; shorter parallel branches have excess pressure that must be damped or resized.
> - **Three sizing methods:** Velocity Reduction (VR), Equal Friction (EF), and Static Regain (SR).

### 4.1 Duct materials and velocity limits

- **Materials:** **Galvanized iron (GI)** sheet metal is the standard for commercial HVAC; **aluminum** is chosen for lighter weight and moisture resistance; **heavy-gauge welded black steel** is mandatory for grease-laden kitchen exhaust; **fiberglass duct board** serves low-velocity runs needing built-in thermal and acoustic absorption; **cement-asbestos / PVC / FRP** handles underground or corrosive exhaust *(Arora 3e, Sec. 21.6.1, pp. 729-730)*.
- **GI sheet gauges (low-pressure rectangular ducts):** Gauge depends on the **longest side** because flat panels oil-can and bulge under internal static pressure: $\le 30\text{ cm}$ uses 26 ga; $30$ to $75\text{ cm}$ uses 24 ga; $75$ to $135\text{ cm}$ uses 22 ga; $135$ to $210\text{ cm}$ uses 20 ga; above $210\text{ cm}$ uses 18 ga (heavier gauges and tie-rod bracing are required for medium and high pressure) *(Arora 3e, Table 21.7, p. 730)*.

| Application | Noise-Controlled Main (mpm) | Friction-Controlled Supply Main (mpm) | Return Main (mpm) | Supply Branch (mpm) | Return Branch (mpm) |
|---|---:|---:|---:|---:|---:|
| Residences | 180 (3.0 m/s) | 300 | 240 | 180 | 180 |
| Apartments, hotel/hospital bedrooms | 300 (5.0 m/s) | 450 | 390 | 360 | 300 |
| Theatres | 240 (4.0 m/s) | 390 | 330 | 300 | 240 |
| Offices, libraries | 360 (6.0 m/s) | 600 | 450 | 480 | 360 |
| Stores, banks, restaurants | 450 (7.5 m/s) | 600 | 450 | 480 | 360 |
| Cafeterias | 540 (9.0 m/s) | 600 | 450 | 480 | 360 |

*Recommended maximum duct velocities for low-velocity systems (Arora 3e, Table 21.8, p. 731; divide mpm by 60 for m/s).*

### 4.2 Comparing the three classical duct sizing methods

| Method | Governing Rule | Advantages | Limitations | Typical Use |
|---|---|---|---|---|
| **Velocity Reduction (VR)** | Pick safe main velocity from noise table, then step velocity down arbitrarily after each branch. | Simple; guarantees velocities stay below noise limits. | Requires extensive designer experience; poor natural balancing; needs dampers everywhere. | Quick preliminary layouts, simple short runs. |
| **Equal Friction (EF)** | Keep friction loss per unit length ($\Delta p_f / L$) constant across every section (commonly $0.6$ to $1.0\text{ Pa/m}$, or $0.08\text{ mm H}_2\text{O/m}$). | Fast with friction chart or ductulator; velocity drops automatically downstream; symmetrical layouts self-balance. | Mixed short and long runs leave high excess pressure in short branches that must be throttled with dampers (noise risk). | Standard for low-velocity commercial and residential supply/return ducts. |
| **Static Regain (SR)** | Size each downstream section so static regain balances section losses: $R(p_{V1}-p_{V2}) = \Delta p_{f2} + \Delta p_{d2}$. | Maintains uniform static pressure at every branch and terminal; self-balancing without dampers; stable in VAV turndown. | Iterative calculation; produces larger downstream ducts and higher sheet-metal first cost. | Large commercial, high-velocity, and multi-branch VAV trunk systems. |

*(Modern computer optimization also uses the ASHRAE **T-Method**, which minimizes total life-cycle cost of sheet metal plus fan energy while ensuring hydraulic balance.)*

![[acv-ad-04-duct-sizing-methods.webp|480]]
*Left: Trunk-and-branch supply layout from Arora Example 21.7 showing the 37 m critical path (A-B-C-D-E). Right: Resulting round duct diameters comparing Equal Friction (EF) against Static Regain (SR), showing why SR produces larger downstream sections.*

> [!example] Worked Example 6. Equal Friction Trunk Sizing and Self-Balanced Branch (Arora 3e, Example 21.5, pp. 732-734)
> A fan at A feeds a main trunk A-B ($30\text{ m}$), B-C ($15\text{ m}$), and C-D ($75\text{ m}$ total run including an elbow), serving three outlets: branch B-E ($30\text{ m}$ long, $1\text{ m}^3/\text{s}$), branch C-F ($3\text{ m}^3/\text{s}$), and terminal D ($4\text{ m}^3/\text{s}$). Size sections AB, BC, and CD by the **Equal Friction method** at $\Delta p_f/L = 0.08\text{ mm H}_2\text{O/m}$ using Fritzsche's equation $\Delta p_f/L = 0.002268\,\dot{Q}_v^{1.852}/D^{4.973}\text{ mm H}_2\text{O/m}$. Find: (a) duct diameters for AB, BC, and CD; (b) total and static pressure at A (free exit plus outlet drop $\Delta p_O$); and (c) the diameter of branch BE so the installer needs no balancing damper. Dynamic losses: elbow $= 0.25\,p_V$, branch entry $= 0.20\,p_V + \text{elbow}$, straight-through fitting $= 0.25(p_{V1} - p_{V2})$.
>
> **Basis:** Standard air ($\rho = 1.2\text{ kg/m}^3$), $p_V = (C/4.04)^2\text{ mm H}_2\text{O}$.
>
> **Step 1. Airflow per section and Equal Friction diameter formula**
> $$\dot{Q}_{AB} = 1 + 3 + 4 = 8\text{ m}^3/\text{s}, \qquad \dot{Q}_{BC} = 3 + 4 = 7\text{ m}^3/\text{s}, \qquad \dot{Q}_{CD} = 4\text{ m}^3/\text{s}$$
> $$D = \left(\frac{0.002268}{0.08}\right)^{1/4.973}\dot{Q}_v^{1.852/4.973} = 0.4885\,\dot{Q}_v^{0.3724}$$
>
> | Section | $L$ (m) | $\dot{Q}_v$ ($\text{m}^3/\text{s}$) | $D$ (m) | $A$ ($\text{m}^2$) | $C$ (m/s) | $p_V$ ($\text{mm H}_2\text{O}$) | $\Delta p_f = 0.08 L$ ($\text{mm H}_2\text{O}$) |
> |---|---:|---:|---:|---:|---:|---:|---:|
> | AB | 30 | 8.0 | 1.060 | 0.882 | 9.07 | 5.04 | 2.40 |
> | BC | 15 | 7.0 | 1.008 | 0.798 | 8.77 | 4.71 | 1.20 |
> | CD | 75 | 4.0 | 0.819 | 0.526 | 7.60 | 3.54 | 6.00 |
> | **Total friction (A to D)** | **120** | | | | | | **9.60** |
>
> **Step 2. Dynamic losses and required pressures at A along index run A-D**
> $$\Delta p_{\text{exit},D} = p_{V,CD} = 3.54\text{ mm H}_2\text{O}$$
> $$\Delta p_{\text{elbow},CD} = 0.25(3.54) = 0.88\text{ mm H}_2\text{O}$$
> $$\Delta p_{\text{fit},B} = 0.25(5.04 - 4.71) = 0.08\text{ mm H}_2\text{O}, \qquad \Delta p_{\text{fit},C} = 0.25(4.71 - 3.54) = 0.29\text{ mm H}_2\text{O}$$
> $$\Delta p_{d,AD} = 3.54 + 0.88 + 0.08 + 0.29 = 4.80\text{ mm H}_2\text{O}$$
> $$p_{T,A} = \Delta p_{f,AD} + \Delta p_{d,AD} + \Delta p_O = 9.60 + 4.80 + \Delta p_O = 14.40\text{ mm H}_2\text{O} + \Delta p_O$$
> $$p_{S,A} = p_{T,A} - p_{V,AB} = 14.40 - 5.04 + \Delta p_O = 9.36\text{ mm H}_2\text{O} + \Delta p_O$$
>
> **Step 3. Self-balanced diameter for branch BE ($L = 30\text{ m}$, $\dot{Q}_{BE} = 1.0\text{ m}^3/\text{s}$)**
> Total pressure available at junction B:
> $$p_{T,B} = p_{T,A} - \Delta p_{f,AB} = (14.40 - 2.40) + \Delta p_O = 12.00\text{ mm H}_2\text{O} + \Delta p_O$$
> Branch BE loss equation (branch entry $0.20\,p_V$ + elbow $0.25\,p_V$ + exit $1.0\,p_V$ + friction):
> $$\Delta p_{BE} = 1.45\,p_{V,BE} + \Delta p_{f,BE} + \Delta p_O = 12.00 + \Delta p_O$$
> Trial at $D_{BE} = 0.40\text{ m}$ (smaller than the $0.489\text{ m}$ Equal Friction size so branch friction absorbs the excess pressure):
> $$C_{BE} = \frac{1.0}{\frac{\pi}{4}(0.40)^2} = 7.96\text{ m/s}, \qquad p_{V,BE} = \left(\frac{7.96}{4.04}\right)^2 = 3.88\text{ mm H}_2\text{O}$$
> $$\Delta p_{f,BE} = \frac{0.002268(1.0)^{1.852}}{(0.40)^{4.973}}(30) = 6.48\text{ mm H}_2\text{O}$$
> $$\Delta p_{BE} = 1.45(3.88) + 6.48 + \Delta p_O = 5.63 + 6.48 + \Delta p_O = 12.11\text{ mm H}_2\text{O} + \Delta p_O \approx 12.00 + \Delta p_O$$
>
> > [!success] Answer
> > **(a)** $D_{AB} = 1.06\text{ m}$, $D_{BC} = 1.01\text{ m}$, $D_{CD} = 0.82\text{ m}$; **(b)** $p_{T,A} = 14.40\text{ mm H}_2\text{O} + \Delta p_O$, $p_{S,A} = 9.36\text{ mm H}_2\text{O} + \Delta p_O$; **(c)** $D_{BE} = 0.40\text{ m}$ (balances the short branch without a damper).[^ex21-5-typo]

> [!example] Worked Example 7. Static Regain vs. Equal Friction Sizing Step (Arora 3e, Example 21.7, pp. 737-740)
> In the trunk layout of Figure 4 above, main section A ($L_A = 12\text{ m}$) carries $\dot{Q}_A = 4.0\text{ m}^3/\text{s}$ at $C_A = 450\text{ mpm}$ ($7.50\text{ m/s}$). Section B ($L_B = 11\text{ m}$) follows a branch take-off and carries $\dot{Q}_B = 3.0\text{ m}^3/\text{s}$. Using static regain factor $R = 0.75$ (fitting loss $0.25(p_{VA} - p_{VB})$), compare the diameter of section B obtained by **(a) Equal Friction** versus **(b) Static Regain**.
>
> **Basis:** Fritzsche friction rate $\Delta p_f/L = 0.002268\,\dot{Q}_v^{1.852}/D^{4.973}\text{ mm H}_2\text{O/m}$; standard air.
>
> **Step 1. Section A baseline**
> $$A_A = \frac{4.0}{7.50} = 0.5333\text{ m}^2, \qquad D_A = \sqrt{\frac{4(0.5333)}{\pi}} = 0.824\text{ m}\; (82.4\text{ cm})$$
> $$\left(\frac{\Delta p_f}{L}\right)_A = \frac{0.002268(4.0)^{1.852}}{(0.824)^{4.973}} = 0.0774\text{ mm H}_2\text{O/m}, \qquad p_{VA} = \left(\frac{7.50}{4.04}\right)^2 = 3.45\text{ mm H}_2\text{O}$$
>
> **Step 2. Part (a): Section B by Equal Friction (at $0.0774\text{ mm H}_2\text{O/m}$)**
> $$D_{B,\text{EF}} = \left(\frac{0.002268(3.0)^{1.852}}{0.0774}\right)^{1/4.973} = 0.740\text{ m}\; (74.0\text{ cm})$$
>
> **Step 3. Part (b): Section B by Static Regain ($R(p_{VA} - p_{VB}) \ge \Delta p_{f,B} + \Delta p_{\text{fit},B}$)**
> - Trial 1: $D_B = 0.78\text{ m} \implies C_B = 6.28\text{ m/s}$, $p_{VB} = 2.415\text{ mm H}_2\text{O}$, $\Delta p_{f,B} = 0.657$, $\Delta p_{\text{fit},B} = 0.25(3.45 - 2.415) = 0.258$. Total loss $= 0.915\text{ mm H}_2\text{O} > \text{Regain} = 0.75(3.45 - 2.415) = 0.776\text{ mm H}_2\text{O}$ (too small).
> - Trial 2: $D_B = 0.80\text{ m} \implies C_B = 5.97\text{ m/s}$, $p_{VB} = 2.182\text{ mm H}_2\text{O}$, $\Delta p_{f,B} = 0.579$, $\Delta p_{\text{fit},B} = 0.25(3.45 - 2.182) = 0.317$. Total loss $= 0.896\text{ mm H}_2\text{O} \le \text{Regain} = 0.75(3.45 - 2.182) = 0.951\text{ mm H}_2\text{O}$ (balanced).
>
> > [!success] Answer
> > **(a)** Equal Friction: $D_B = 74.0\text{ cm}$; **(b)** Static Regain: $D_B = 80.0\text{ cm}$ (a larger diameter decelerates the air more and converts velocity pressure into static pressure to cancel section B losses).[^ex21-7-typo]


---

## 5. Room air diffusion and clean spaces

A perfectly sized duct system still fails if cold supply air dumps straight onto an occupant's neck or short-circuits across the ceiling into a nearby return grille without mixing with the room. The job of a supply outlet (grille, register, slot diffuser, or ceiling diffuser) is to shoot a compact jet of chilled **primary air** above head height so that shear along the jet boundary pulls large volumes of warm room air (**secondary air**) into the stream. By the time the mixed **total air** slows down and settles into the **occupied zone** (from the floor to $1.8\text{ m}$ high), its temperature is within $1{}^\circ\text{C}$ of room set-point and its velocity is near $0.15\text{ m/s}$ ($9.1\text{ mpm}$ or $30\text{ fpm}$) *(Arora 3e, Sec. 21.1, pp. 697-698)*.

> [!tip] Quick fact
> - **Occupied zone:** Floor to $1.8\text{ m}$ ($6\text{ ft}$) above floor; target air velocity $0.15\text{ m/s}$ ($9.1\text{ mpm}$); max room temperature variation $\le 1{}^\circ\text{C}$; Air Diffusion Performance Index (**ADPI**) target $\ge 80\%$.
> - **Primary air definition:** Supply air moving at $150\text{ fpm}$ ($0.76\text{ m/s}$) or faster upon leaving the outlet.
> - **Throw (blow) $L$:** Horizontal distance from outlet to where jet centerline velocity decays to $0.25\text{ m/s}$ ($15\text{ mpm}$ or $50\text{ fpm}$); ideal throw is $\approx 75\%$ ($3/4$) of the distance to the opposite wall *(Arora 3e, p. 697)*.
> - **Register vs. grille:** A **grille** is a louvered covering with fixed or adjustable vanes (controls throw, spread, and direction); a **register** is a **grille equipped with an integral damper** for volume control *(Arora 3e, p. 699)*.
> - **ASHRAE Group A outlets:** Mounted in or near the ceiling and discharge air horizontally (high-sidewall grilles, ceiling diffusers, linear slots).

### 5.1 Draft and jet mechanics

**Draft** is an unwanted local cooling sensation caused by combined air velocity and temperature below the room set-point. Rydberg and Norback express the effective draft temperature difference $\Delta t_{\text{eff}}$ relative to a $24.4{}^\circ\text{C}$ room at $9.1\text{ mpm}$ as *(Arora 3e, Eq. 21.1, p. 697)*:

$$\Delta t_{\text{eff}} = (t - 24.4) - 0.1276\,(C - 9.1)$$

where $t$ is local temperature in ${}^\circ\text{C}$ and $C$ is local speed in mpm (a $1{}^\circ\text{C}$ drop feels equivalent to a $9.1\text{ mpm}$ velocity jump). **ADPI** is the percentage of test points in the occupied zone where $-1.7{}^\circ\text{C} \le \Delta t_{\text{eff}} \le +1.1{}^\circ\text{C}$ and $C \le 0.35\text{ m/s}$.

> [!info] Throw, Drop, Spread, Entrainment Ratio, and Coanda Effect
> **Throw (blow, $L$)** is the horizontal distance from an outlet to the point where centerline velocity slows to terminal velocity $C_x = 0.25\text{ m/s}$ ($15\text{ mpm}$ or $50\text{ fpm}$).
>
> **Drop** is the vertical distance the lower edge of a horizontal cooling jet falls below the outlet centerline by the end of its throw (due to cold air being denser than room air; the reverse tendency of warm air to rise and cold air to settle is **stratification**).
>
> **Spread** is the divergence angle of the air jet: straight vanes produce $\approx 19{}^\circ$ spread; converging vanes keep the same spread with $\approx 15\%$ longer throw; $45{}^\circ$ diverging vanes widen horizontal spread to $\approx 60{}^\circ$ and cut throw by $\approx 50\%$.
>
> **Induction (entrainment) ratio ($R$)** is the ratio of total moving air (primary + entrained secondary room air) to primary supply air, $R = \dot{Q}_x / \dot{Q}_v = 2 C_0 / C_x$ for circular jets.
>
> **Coanda (surface attachment) effect** occurs when a jet discharged within roughly $300\text{ mm}$ of a smooth ceiling creates a low-pressure region against the ceiling that pulls the jet upward, keeping cold air attached along the ceiling longer and preventing premature cold dump into the occupied zone.
>
> *(Arora 3e, Sec. 21.1, pp. 697-700; ASHRAE Handbook - Fundamentals)*

When air leaves a grille of **core area** $A_c$, passes through **free area** $A_{fa} = R_{fa} A_c$, and contracts at the **vena contracta** $A_0 = C_d A_{fa} = A_c R_{fa} C_d$, the centerline velocity in the main turbulent decay zone ($x = 25$ to $100$ outlet diameters) obeys *(Arora 3e, Eqs. 21.4-21.7, pp. 699-700)*:

$$C_x = \frac{K'\,C_0\sqrt{A_0}}{x} = \frac{K'\,\dot{Q}_v}{x\sqrt{A_c R_{fa} C_d}}, \qquad L = \frac{K'\,\dot{Q}_v}{0.25\sqrt{A_c R_{fa} C_d}}$$

where $K'$ is the throw constant ($K' \approx 4.1$ to $5.0$ for grilles, $5.0$ to $6.2$ for free round/square openings) and $C_c = \dot{Q}_v / A_c$ is the core velocity.

ASHRAE classifies supply outlets into five groups by mounting location and discharge direction *(ASHRAE; Arora 3e, Sec. 21.1.4)*:

| ASHRAE Group | Mounting Location | Discharge Direction | Typical Hardware and Best Use |
|---|---|---|---|
| **Group A** | In or near ceiling | Horizontal | Ceiling diffusers, high-sidewall grilles, linear slots; best all-around choice for cooling |
| **Group B** | In or near floor | Vertical, non-spreading jet | Floor registers |
| **Group C** | In or near floor | Vertical, spreading jet | Perimeter floor diffusers under windows; effective for heating |
| **Group D** | In or near floor | Horizontal | Low-sidewall diffusers; pools cold air near the floor during cooling |
| **Group E** | In or near ceiling | Vertical downward | Downflow ceiling diffusers, perforated ceiling panels, air-handling **troffers** |

**Return air openings** have very little effect on room air motion beyond one or two grille widths because suction velocity decays as $1/r^2$ in all directions. Locate returns in stagnant zones (often low on the same wall beneath a high-sidewall supply grille, or in the ceiling away from supply jets to avoid short-circuiting), and keep return grille face velocity low ($1.5$ to $2.5\text{ m/s}$) to prevent whistling and lint buildup *(Arora 3e, Sec. 21.1.5, p. 705)*.

![[acv-ad-05-room-air-diffusion.webp|480]]
*Cross-section of a high-sidewall cooling jet illustrating Coanda ceiling attachment, primary air core, secondary room air entrainment, throw $L$ to $0.25\text{ m/s}$, drop, occupied zone (0 to 1.8 m), and low-wall return placement.*

### 5.2 Clean rooms and air barriers

In semiconductor fabs, pharmaceutical plants, and hospital operating rooms, particulate count governs air distribution more than thermal load *(Arora 3e, Sec. 21.7-21.8, pp. 741-744)*:
- **HEPA filters** (High-Efficiency Particulate Air) remove at least $99.97\%$ of $0.3\ \mu\text{m}$ particles; **ULPA filters** reach $99.999\%$ at $0.12\ \mu\text{m}$. Pre-filters always sit upstream to extend HEPA life.
- **Conventional (turbulent-flow) clean rooms** supply filtered air through ceiling diffusers at high air-change rates (15 to 20 ACH) with positive room pressurization so leakage always flows outward.
- **Laminar (unidirectional) flow clean rooms** cover the entire ceiling (downflow) or one wall (crossflow) with HEPA filter banks that push air in parallel streamlines at $\approx 0.45\text{ m/s}$ ($90\text{ fpm}$) straight to floor or opposite-wall returns so shed particles never cross laterally onto clean workpieces.
- **Air locks** (interlocked double-door vestibules), **air curtains** (high-velocity downward/sideways air jets across open doorways that cut infiltration heat gain and insects), and **air showers** (high-velocity HEPA jets stripping lint from personnel garments) protect pressurized zones during entry and exit.

> [!example] Worked Example 8. Supply Grille Core Velocity, Airflow, and Entrainment (Arora 3e, Example 21.1, p. 701)
> A high-sidewall grille has a core area of $0.3\text{ m} \times 0.5\text{ m}$, a free-area ratio $R_{fa} = 0.90$, a discharge coefficient $C_d = 0.80$, and throw constant $K' = 5.0$. Find the core velocity $C_c$, volumetric airflow $\dot{Q}_v$, and entrainment ratio $R$ needed to produce a throw of $L = 15\text{ m}$ at terminal velocity $C_x = 0.25\text{ m/s}$.
>
> **Basis:** Turbulent free-jet decay relation (Arora Eq. 21.6) at standard air.
>
> **Step 1. Core area $A_c$ and vena contracta area $A_0$**
> $$A_c = (0.3\text{ m})(0.5\text{ m}) = 0.150\text{ m}^2$$
> $$A_0 = A_c R_{fa} C_d = (0.150\text{ m}^2)(0.90)(0.80) = 0.1080\text{ m}^2$$
>
> **Step 2. Centerline velocity ratio and vena contracta velocity $C_0$**
> $$\frac{C_x}{C_0} = \frac{K'\sqrt{A_0}}{x} = \frac{5.0\sqrt{0.1080\text{ m}^2}}{15\text{ m}} = 0.1095$$
> $$C_0 = \frac{C_x}{0.1095} = \frac{0.25\text{ m/s}}{0.1095} = 2.282\text{ m/s}$$
>
> **Step 3. Core velocity $C_c$, supply airflow $\dot{Q}_v$, and entrainment ratio $R$**
> $$C_c = C_0 R_{fa} C_d = (2.282\text{ m/s})(0.90)(0.80) = 1.643\text{ m/s}$$
> $$\dot{Q}_v = C_c A_c = (1.643\text{ m/s})(0.150\text{ m}^2) = 0.2465\text{ m}^3/\text{s}\; (14.79\text{ cmm})$$
> $$R = \frac{2 C_0}{C_x} = \frac{2(2.282)}{0.25} = 18.3\text{ (total air is 18.3 times primary supply air at end of throw)}$$
>
> > [!success] Answer
> > $C_c = 1.64\text{ m/s}$, $\dot{Q}_v = 0.247\text{ m}^3/\text{s}$ ($14.8\text{ cmm}$), and entrainment ratio $R = 18.3$.

---

## 6. Fan-duct system interaction and system effect

A fan never delivers an arbitrary airflow written on its nameplate; it delivers only the flow where its **pressure-volume characteristic curve** intersects the **duct system resistance curve**. Understanding this coupling prevents the two most common commissioning failures in buildings: oversizing a fan (wasting energy and creating duct noise) or connecting an elbow right onto the fan discharge (starving the building of air through System Effect).

> [!tip] Quick fact
> - **Duct system curve:** For fixed damper positions in turbulent flow, $\Delta p_{\text{sys}} = K \dot{Q}_v^2$ (a parabola through the origin).
> - **Series vs. parallel duct resistances:** Series adds constants ($K_{\text{eq}} = K_1 + K_2$); parallel combines as $\dfrac{1}{\sqrt{K_{\text{eq}}}} = \dfrac{1}{\sqrt{K_1}} + \dfrac{1}{\sqrt{K_2}}$ *(Arora 3e, Sec. 22.5.1, p. 754)*.
> - **Air density change at constant fan speed:** Both fan pressure ($\Delta p_{\text{fan}} \propto \rho$) and system resistance ($\Delta p_{\text{sys}} \propto \rho$) scale linearly with $\rho$, so **volumetric airflow $\dot{Q}_v$ stays constant** while pressure, mass flow, and shaft power scale directly with $\rho$ *(Arora 3e, Sec. 22.5.4, p. 756)*.
> - **Fans in series vs. parallel:** Series fans add pressures at equal flow (best for high-resistance systems); parallel fans add flows at equal pressure (best for low-resistance systems).

### 6.1 Operating point and System Effect Factor (SEF)

At constant duct geometry, every straight run and fitting obeys $\Delta p \propto C^2 \propto \dot{Q}_v^2$, so the entire duct network reduces to one **system resistance constant** $K = \Delta p_{\text{design}} / \dot{Q}_{\text{design}}^2$. Connecting this to the fan affinity laws from [[Fans and Blowers]]:
- **Changing fan speed ($N_1 \to N_2$)** shifts the fan curve along the **same system parabola**: $\dot{Q}_2/\dot{Q}_1 = N_2/N_1$, $\Delta p_2/\Delta p_1 = (N_2/N_1)^2$, and $\text{BP}_2/\text{BP}_1 = (N_2/N_1)^3$, while fan efficiency stays virtually constant. That is why variable frequency drives (VFDs) save far more power in VAV systems than throttling dampers.
- **Closing a damper** steepens the system parabola ($K$ increases) and shifts the operating point left and up along the constant-speed fan curve. Flow drops, pressure rises, and the damper dissipates excess fan energy as noise and heat.
- **System Effect Factor (SEF, AMCA 201):** Catalog fan curves are measured with long, straight, uniform inlet and outlet ducts. If an elbow, sudden transition, or spinning inlet vortex sits directly against the fan inlet or discharge, asymmetric flow inside the impeller housing creates an extra unmodeled pressure penalty (the **System Effect**), shifting the real system curve upward and delivering less airflow than designed. To avoid System Effect, provide **at least 2.5 to 3 equivalent duct diameters of straight duct** on the fan discharge before the first elbow or branch (and never let an elbow turn against the direction of wheel rotation).

![[acv-ad-06-fan-duct-system-curve.webp|480]]
*Fan-duct interaction showing the baseline operating point at 900 rpm, the cubic-power speed-up trajectory to 1093 rpm along the design parabola, and the airflow deficit caused by System Effect or damper throttling.*

> [!example] Worked Example 9. Fan-Duct Operating Point and Speed Scaling (Arora 3e, Sec. 22.5, Example 22.1 style, pp. 757-759)
> A duct system has a total pressure loss of $531\text{ Pa}$ when carrying $3.0\text{ m}^3/\text{s}$ of standard air. It is connected to a fan running at $N_1 = 900\text{ rpm}$ whose total pressure curve is $p_{T,\text{fan}} = 650 - 15\,\dot{Q}_v^2$ (with $p_T$ in Pa and $\dot{Q}_v$ in $\text{m}^3/\text{s}$) at total efficiency $\eta = 72\%$. Find: (a) the system resistance constant $K$, the operating point ($\dot{Q}_1, p_{T1}$), and shaft brake power $\text{BP}_1$; and (b) the new fan speed $N_2$, total pressure $p_{T2}$, and brake power $\text{BP}_2$ required to increase airflow to $\dot{Q}_2 = 3.60\text{ m}^3/\text{s}$.
>
> **Basis:** Turbulent parabolic duct resistance ($\Delta p_{\text{sys}} = K \dot{Q}_v^2$); constant air density; fan affinity laws apply along the same system curve.
>
> **Step 1. System resistance constant $K$ and baseline operating point**
> $$K = \frac{\Delta p_{\text{design}}}{\dot{Q}_{\text{design}}^2} = \frac{531\text{ Pa}}{(3.0\text{ m}^3/\text{s})^2} = 59.0\text{ Pa}/(\text{m}^3/\text{s})^2$$
> Set $p_{T,\text{fan}} = \Delta p_{\text{sys}}$:
> $$650 - 15\,\dot{Q}_1^2 = 59.0\,\dot{Q}_1^2 \implies 74.0\,\dot{Q}_1^2 = 650 \implies \dot{Q}_1 = \sqrt{\frac{650}{74.0}} = 2.964\text{ m}^3/\text{s}$$
> $$p_{T1} = 59.0\,(2.964)^2 = 518.2\text{ Pa}$$
> $$\text{BP}_1 = \frac{\dot{Q}_1\,p_{T1}}{\eta} = \frac{(2.964\text{ m}^3/\text{s})(518.2\text{ Pa})}{0.72} = 2133\text{ W} = 2.13\text{ kW}$$
>
> **Step 2. Fan speed scaling to reach $\dot{Q}_2 = 3.60\text{ m}^3/\text{s}$**
> $$N_2 = N_1\left(\frac{\dot{Q}_2}{\dot{Q}_1}\right) = 900\text{ rpm}\left(\frac{3.60}{2.964}\right) = 1093.2\text{ rpm}$$
> $$p_{T2} = p_{T1}\left(\frac{N_2}{N_1}\right)^2 = 518.2\text{ Pa}\left(\frac{1093.2}{900}\right)^2 = 764.6\text{ Pa}$$
> $$\text{BP}_2 = \text{BP}_1\left(\frac{N_2}{N_1}\right)^3 = 2.133\text{ kW}\left(\frac{1093.2}{900}\right)^3 = 3.82\text{ kW}$$
>
> **Sanity check:** Increasing airflow by $+21.5\%$ increases required fan shaft power by $(1.215)^3 - 1 = +79\%$ because fan power scales with the cube of speed.
>
> > [!success] Answer
> > **(a)** $K = 59.0\text{ Pa}/(\text{m}^3/\text{s})^2$, $\dot{Q}_1 = 2.96\text{ m}^3/\text{s}$, $p_{T1} = 518\text{ Pa}$, $\text{BP}_1 = 2.13\text{ kW}$; **(b)** $N_2 = 1093\text{ rpm}$, $p_{T2} = 765\text{ Pa}$, $\text{BP}_2 = 3.82\text{ kW}$.

---

## 7. Industrial dilution and local exhaust ventilation (LEV)

Inside a welding shop, spray-painting booth, plating room, or woodworking plant, air conditioning comfort is secondary to protecting workers from toxic vapors, silica dust, or explosive mists. You have two fundamentally different engineering strategies: **general (dilution) ventilation**, which floods the entire room with outdoor air to dilute contaminants below their **Threshold Limit Value (TLV)**, and **Local Exhaust Ventilation (LEV)**, which captures contaminants right at the point of generation with a suction hood before they ever reach the worker's breathing zone *(Arora 3e, Sec. 16.4.1, p. 521; ACGIH)*.

General dilution ventilation is practical **only** when contaminant toxicity is low, generation rates are small and uniform, and sources are scattered. For toxic, dusty, or high-rate point sources (grinding, welding, open solvent tanks, chemical plating), dilution requires enormous airflows and still exposes workers standing between the source and exhaust fan; **LEV is mandatory** *(ACGIH)*.

> [!tip] Quick fact
> - **PSME Code natural ventilation:** Minimum permanent wall opening $= 4\%$ of net occupied floor area ($8\%$ opening between rooms for interior spaces without direct outdoor walls); permanent gravity ventilation opening $\ge 2\text{ ft}^2$.
> - **PSME Code exhaust clearances:** Mechanical exhaust must discharge at least **$20\text{ ft}$ ($6.1\text{ m}$)** from any property line or building opening; window-type AC exhaust discharging into corridors or sidewalks must sit at least **$2.10\text{ m}$** above the floor; complete room air change at least every **20 minutes** where mechanical exhaust is mandated.
> - **PSME Code duct temperature & machinery room:** Non-HVAC ventilation ducts serving occupied areas carry air $\le 121{}^\circ\text{C}$ ($250{}^\circ\text{F}$); refrigerant-containing parts inside air ducts must withstand $700{}^\circ\text{F}$ ($371{}^\circ\text{C}$) without leakage; machinery-room emergency refrigerant exhaust is $Q = 100\,G^{0.5}\text{ cfm}$ ($G$ in lb) and free aperture $F = \sqrt{G}\text{ ft}^2$ (metric: $F = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$).
> - **Flanged hood savings:** Adding a flange around a plain capturing hood blocks unproductive suction from behind the hood and cuts required exhaust airflow by **25%**.

### 7.1 General dilution ventilation for evaporating solvents (ACGIH)

When a liquid solvent of specific gravity $\text{SG}$ and molecular weight $\text{MW}$ (kg/kmol or g/mol) evaporates steadily at rate $\dot{V}_{\text{liq}}$ (L/h) into a workspace at $25{}^\circ\text{C}$ and $1\text{ atm}$ (molar volume $24.45\text{ L/mol}$), the pure vapor volume rate is $\dot{Q}_{\text{vap}} = 24.45\,(\text{SG})(\dot{V}_{\text{liq}})/\text{MW}$ (in $\text{m}^3/\text{h}$). Because room mixing is imperfect, ACGIH multiplies the theoretical dilution airflow by a **mixing safety factor** $K_{\text{mix}}$ ($K_{\text{mix}} = 3$ for good mixing, $5$ to $6$ for average, up to $10$ for poor mixing):

$$\dot{Q}_{\text{air}}\;(\text{m}^3/\text{h}) = \frac{24.45 \times 10^6 \cdot K_{\text{mix}} \cdot \text{SG} \cdot \dot{V}_{\text{liq}}\,(\text{L/h})}{\text{MW} \cdot \text{TLV}\,(\text{ppm})}$$

In USCS units with evaporation rate in pints/h (using $403$ as the constant for $1\text{ pint}$ at $70{}^\circ\text{F}$, $1\text{ atm}$):

$$Q_{\text{air}}\;(\text{cfm}) = \frac{403 \times 10^6 \cdot K_{\text{mix}} \cdot \text{SG} \cdot (\text{pints/h})}{60 \cdot \text{MW} \cdot \text{TLV}\,(\text{ppm})}$$

When multiple solvents with **additive health effects** evaporate simultaneously in the same room, you must sum the individual required dilution airflows ($Q_{\text{total}} = \sum Q_i$) so that the mixture index satisfies $\sum (C_i / \text{TLV}_i) \le 1.0$ *(ACGIH)*.

### 7.2 Local exhaust hoods and hood static pressure

An industrial LEV system has four hardware parts in series: **(1) Hood** (captures contaminant at the source), **(2) Ductwork** (transports air fast enough that dust does not settle), **(3) Air cleaner** (cyclone, baghouse, wet scrubber, or electrostatic precipitator), and **(4) Exhauster fan and stack**. Placing the air cleaner **upstream** of the fan puts the fan on the clean-air side, protecting the impeller blades from abrasive wear and buildup (and keeping all contaminated ducts under negative pressure so any seam leak pulls room air *inward* instead of blowing toxic dust *outward*).

> [!info] Capture Velocity ($V_x$), DallaValle Equations, and Hood Static Pressure ($SP_h$)
> **Capture velocity ($V_x$)** is the air velocity needed at the farthest point of contaminant generation (distance $x$ in front of the hood face) to overcome room cross-drafts and pull the contaminant into the hood. Typical ranges: $0.25$ to $0.5\text{ m/s}$ (evaporation from open tanks, still air), $0.5$ to $1.0\text{ m/s}$ (welding, spray booths), $1.0$ to $2.5\text{ m/s}$ (active barrel filling, conveyor loading), $2.5$ to $10\text{ m/s}$ (grinding, abrasive blasting).
>
> **DallaValle capture airflow equations** (for face area $A$, capture distance $x$, slot length $L$):
> - Unflanged plain opening: $\dot{Q} = V_x\,(10 x^2 + A)$
> - Flanged plain opening: $\dot{Q} = 0.75\,V_x\,(10 x^2 + A)$
> - Freely suspended slot hood: $\dot{Q} = 3.7\,L\,V_x\,x$
> - Flanged / bench-mounted slot hood: $\dot{Q} = 2.8\,L\,V_x\,x$
>
> **Hood static pressure ($SP_h$)** is the suction vacuum (expressed as a positive magnitude in ACGIH tables, though negative gauge pressure) measured just downstream of the hood throat. It equals the duct velocity pressure needed to accelerate still room air to duct velocity $V_d$ **plus** the hood entry turbulence loss $h_e = F_h\,VP_d$:
> $$SP_h = VP_d + h_e = VP_d\,(1 + F_h), \qquad C_e = \sqrt{\frac{VP_d}{SP_h}} = \frac{1}{\sqrt{1 + F_h}}$$
>
> where $F_h$ is the hood entry loss factor ($F_h \approx 0.93$ for plain duct end; $0.49$ for flanged duct end; $0.25$ for smooth tapered hood) and $C_e$ is the **coefficient of entry** ($0 < C_e \le 1$; closer to $1.0$ means a more streamlined hood).
>
> *(ACGIH, Industrial Ventilation Manual)*

Look at the $10 x^2$ term in DallaValle's equation: **doubling the distance $x$ between the hood and the source quadruples the required exhaust airflow!** At just one hood width away ($x = \sqrt{A}$), an unflanged hood's centerline velocity has already dropped to $1/(10 + 1) = 9.1\%$ of its face velocity. That is why every industrial hygienist moves the hood as close to the source as physically possible and adds a flange whenever feasible.

![[acv-ad-07-lev-hood-capture.webp|480]]
*Left: Four-stage Local Exhaust Ventilation (LEV) layout with clean-air exhauster fan placement. Right: DallaValle centerline velocity decay ($V_x / V_0$) versus normalized distance ($x/\sqrt{A}$), illustrating rapid suction decay and the 25% airflow reduction from a flange.*

### 7.3 Minimum transport velocity and exhaust balancing

Unlike comfort HVAC ducts where low velocity prevents noise, industrial particulate exhaust ducts must stay **above a minimum transport (conveying) velocity** everywhere in the branch and main runs so suspended dust never settles out and plugs the duct:

| Contaminant Class | Examples | Minimum Transport Velocity (m/s) | Minimum Transport Velocity (fpm) |
|---|---|---:|---:|
| Vapors, gases, smoke | Solvent vapors, welding fumes | 5 to 10 | 1,000 to 2,000 |
| Light dry dusts & lint | Cotton lint, flour, light buffing dust | 13 to 15 | 2,500 to 3,000 |
| Average industrial dust | Grinding dust, sawdust, dry sand | 18 to 20 | 3,500 to 4,000 |
| Heavy or moist dust | Metal turnings, foundry sand, lead dust | 20 to 23 | 4,000 to 4,500 |

*(ACGIH, Industrial Ventilation Manual)*

When two exhaust branches meet at a junction, their static pressures **must be equal** at the junction. Industrial exhaust engineers use two balancing strategies *(ACGIH)*:
1. **Static-Pressure Balance Method (preferred for dusty/abrasive systems):** Resize the lower-resistance branch to a smaller diameter so its friction rises to match the governing branch (no dampers in the airstream to catch lint or erode). If the junction static-pressure mismatch is $\le 5\%$, the branches are considered balanced; if the mismatch is between **5% and 20%**, adjust the flow in the lower-pressure branch upward using:
   $$\dot{Q}_{\text{new}} = \dot{Q}_{\text{old}}\sqrt{\frac{SP_{\text{governing}}}{SP_{\text{calculated}}}}$$
   If the mismatch exceeds **20%**, redesign the branch diameter.
2. **Blast-Gate Method (clean gases/vapors only):** Size ducts for minimum transport velocity and throttle excess suction in short branches with sliding blast gates. Never use blast gates for explosive dusts, sticky mists, or heavy abrasives.

Finally, **every cubic meter of air exhausted must be replaced by tempered make-up air**. Without dedicated make-up air, building negative pressure starves exhaust hoods, slams doors shut, and can cause dangerous backdrafting of carbon monoxide from gas-fired water heaters or boilers.

> [!example] Worked Example 10. Solvent Dilution Ventilation and PSME Refrigerant Exhaust (ACGIH & PSME Code, Board-Format Example)
> **(a)** Liquid toluene ($\text{MW} = 92.14\text{ kg/kmol}$, $\text{SG} = 0.867$, $\text{TLV} = 20\text{ ppm}$) evaporates steadily at $0.50\text{ L/h}$ in a coating room with average mixing ($K_{\text{mix}} = 5$). Find the required general dilution airflow in $\text{m}^3/\text{s}$ and $\text{cfm}$.
>
> **(b)** Under the PSME Code, compute the required mechanical emergency exhaust airflow (in cfm) and free aperture area (in $\text{ft}^2$) for a refrigeration machinery room containing $G = 16\text{ lb}$ of refrigerant. Also verify the metric free aperture (in $\text{m}^2$) for $G = 9\text{ kg}$ of refrigerant.
>
> **Basis:** Standard ACGIH $25{}^\circ\text{C}$, $1\text{ atm}$ molar volume ($24.45\text{ L/mol}$); PSME Code machinery-room formulas $Q = 100\,G^{0.5}$ cfm, $F = \sqrt{G}\text{ ft}^2$, and $F = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$.
>
> **Step 1. Part (a): Pure toluene vapor rate and diluted outdoor airflow**
> $$\dot{Q}_{\text{vap}} = \frac{(0.50\text{ L/h})(0.867)(1000\text{ g/L})}{92.14\text{ g/mol}}(0.02445\text{ m}^3/\text{mol}) = 0.1150\text{ m}^3/\text{h}$$
> $$\dot{Q}_{\text{air}} = \frac{K_{\text{mix}}\,\dot{Q}_{\text{vap}}\times 10^6}{\text{TLV}} = \frac{5(0.1150\text{ m}^3/\text{h})(10^6)}{20} = 28,758\text{ m}^3/\text{h}$$
> $$\dot{Q}_{\text{air}} = \frac{28,758}{3600} = 7.99\text{ m}^3/\text{s}\; (16,926\text{ cfm})$$
> *(Notice how huge 7.99 m³/s is for just half a liter per hour of low-TLV solvent; this explains why a local exhaust hood is far more economical than room dilution.)*
>
> **Step 2. Part (b): PSME machinery-room refrigerant exhaust**
> For $G = 16\text{ lb}$:
> $$Q = 100\,(16)^{0.5} = 400\text{ cfm}, \qquad F = \sqrt{16} = 4.00\text{ ft}^2$$
> For $G = 9\text{ kg}$ (metric aperture):
> $$F = 0.138\sqrt{9} = 0.138(3) = 0.414\text{ m}^2$$
>
> > [!success] Answer
> > **(a)** $\dot{Q}_{\text{air}} = 7.99\text{ m}^3/\text{s}$ ($16,926\text{ cfm}$); **(b)** $Q = 400\text{ cfm}$ and $F = 4.00\text{ ft}^2$ for $16\text{ lb}$ ($F = 0.414\text{ m}^2$ for $9\text{ kg}$).

> [!example] Worked Example 11. Local Exhaust Hood Capture, Hood Static Pressure, and Branch Balancing (ACGIH, Board-Format Example)
> A benchtop grinding station requires a capture velocity of $V_x = 0.75\text{ m/s}$ at distance $x = 0.35\text{ m}$ in front of a rectangular capturing hood with face opening $0.40\text{ m} \times 0.25\text{ m}$ ($A = 0.10\text{ m}^2$). The hood is a tapered flanged design ($F_h = 0.25$) connected to a round exhaust branch carrying metal grinding dust (minimum transport velocity $18$ to $20\text{ m/s}$). Find: (a) required exhaust airflow for an unflanged vs. flanged hood; (b) standard round duct diameter, actual duct velocity, hood static pressure $SP_h$, and coefficient of entry $C_e$ for the flanged hood; and (c) the rebalanced branch flow if this branch meets a governing main branch at a junction where $SP_{\text{gov}} = 620\text{ Pa}$ while this branch calculates $SP_{\text{calc}} = 540\text{ Pa}$.
>
> **Basis:** Standard air ($\rho = 1.2\text{ kg/m}^3$); DallaValle hood equations; ACGIH static-pressure balance rule.
>
> **Step 1. Part (a): Unflanged vs. flanged DallaValle airflow**
> $$\dot{Q}_{\text{unflanged}} = V_x\,(10 x^2 + A) = (0.75\text{ m/s})\left[10(0.35\text{ m})^2 + 0.10\text{ m}^2\right] = 0.75(1.325) = 0.994\text{ m}^3/\text{s}$$
> $$\dot{Q}_{\text{flanged}} = 0.75\,\dot{Q}_{\text{unflanged}} = 0.75(0.9937\text{ m}^3/\text{s}) = 0.745\text{ m}^3/\text{s}\; (\text{25\% airflow reduction})$$
>
> **Step 2. Part (b): Duct sizing, velocity pressure, $SP_h$, and $C_e$**
> At target $V_d = 20.0\text{ m/s}$:
> $$D_{\text{req}} = \sqrt{\frac{4\,\dot{Q}_{\text{flanged}}}{\pi V_d}} = \sqrt{\frac{4(0.7453)}{\pi(20.0)}} = 0.2178\text{ m}\; (218\text{ mm})$$
> Select the next standard round duct $D = 225\text{ mm}$ ($0.225\text{ m}$):
> $$V_{d,\text{act}} = \frac{0.7453\text{ m}^3/\text{s}}{\frac{\pi}{4}(0.225\text{ m})^2} = 18.74\text{ m/s}\; (\text{safely above } 18\text{ m/s transport floor})$$
> $$VP_d = \frac{1}{2}(1.2\text{ kg/m}^3)(18.74\text{ m/s})^2 = 210.8\text{ Pa}$$
> $$h_e = F_h\,VP_d = 0.25(210.8\text{ Pa}) = 52.7\text{ Pa}$$
> $$SP_h = VP_d + h_e = 210.8 + 52.7 = 263.5\text{ Pa}\; (-263.5\text{ Pa gauge suction})$$
> $$C_e = \sqrt{\frac{VP_d}{SP_h}} = \sqrt{\frac{210.8}{263.5}} = 0.894$$
>
> **Step 3. Part (c): Static-pressure junction rebalance**
> Mismatch $= (620 - 540)/620 = 12.9\%$ (falls in the $5\%$ to $20\%$ adjustment band, so rebalance by scaling airflow):
> $$\dot{Q}_{B,\text{new}} = \dot{Q}_{\text{flanged}}\sqrt{\frac{SP_{\text{gov}}}{SP_{\text{calc}}}} = (0.7453\text{ m}^3/\text{s})\sqrt{\frac{620\text{ Pa}}{540\text{ Pa}}} = 0.799\text{ m}^3/\text{s}$$
>
> > [!success] Answer
> > **(a)** Unflanged $0.994\text{ m}^3/\text{s}$ vs. Flanged $0.745\text{ m}^3/\text{s}$; **(b)** $D = 225\text{ mm}$, $V_d = 18.74\text{ m/s}$, $SP_h = 263.5\text{ Pa}$ suction, $C_e = 0.894$; **(c)** $\dot{Q}_{B,\text{new}} = 0.799\text{ m}^3/\text{s}$.

---

## 8. Self-checks

> [!question]- 1. Why can static pressure rise in the direction of airflow inside a duct even when no fan is present, while total pressure cannot rise?
> > [!success]- Answer
> > In a diverging transition (or after a branch take-off), velocity drops, converting velocity pressure ($p_V$) into static pressure ($p_S$) via **static regain** ($p_{S2} - p_{S1} = R(p_{V1} - p_{V2})$). Total pressure ($p_T = p_S + p_V$), however, measures total mechanical energy per unit volume; by the second law of thermodynamics, wall friction and turbulent eddies always dissipate mechanical energy into heat, so $p_T$ must drop along every passive duct component.

> [!question]- 2. A rectangular duct ($a = 800\text{ mm}$, $b = 200\text{ mm}$, $AR = 4:1$) is replaced by a circular duct of equal hydraulic diameter $D_h = 320\text{ mm}$ instead of Huebscher's equivalent diameter $D_e = 414\text{ mm}$. What happens to the friction drop at the same airflow?
> > [!success]- Answer
> > Because friction scales roughly as $D^{-5}$, using the much smaller $D_h = 320\text{ mm}$ instead of $D_e = 414\text{ mm}$ would give $(414/320)^5 \approx 3.6$ times higher frictional pressure drop per meter than the rectangular duct! Hydraulic diameter $D_h$ matches friction only at equal velocity rather than at equal volumetric flow.

> [!question]- 3. Why does Arora's Example 21.6 use $\Delta p_f = 4 f (L/D) p_V$ with $f = 0.004$, whereas Capote & Mandawe uses $\Delta p_f = f (L/D) p_V$ with $f = 0.016$?
> > [!success]- Answer
> > Arora uses the **Fanning friction factor** ($f_F \approx 0.004$), while Capote & Mandawe and ASHRAE use the **Darcy friction factor** ($f_D = 4 f_F \approx 0.016$). Both expressions yield the exact same pressure drop; forgetting the factor of 4 changes the answer by a factor of 4.

> [!question]- 4. Compare Equal Friction and Static Regain duct sizing on a long commercial trunk with ten VAV boxes. Which needs more sheet metal, and which needs more balancing dampers?
> > [!success]- Answer
> > **Static Regain** needs more sheet metal (larger downstream ducts to decelerate air and recover static pressure) but needs virtually no balancing dampers because static pressure stays uniform at every branch. **Equal Friction** uses less sheet metal downstream, but upstream short branches have large excess static pressure and require heavy dampering.

> [!question]- 5. A high-sidewall supply grille is installed with $45{}^\circ$ diverging vanes instead of straight vanes. How do its horizontal spread and throw change?
> > [!success]- Answer
> > Horizontal spread increases from about $19{}^\circ$ to about $60{}^\circ$, and throw is reduced by roughly **50%** because the wide fan-shaped jet entrains room air much faster.

> [!question]- 6. A ventilation fan operates at constant speed in a hot boiler room where air density drops by 15% compared to standard air. How do volumetric flow rate ($\dot{Q}_v$), static pressure ($\Delta p_S$), and fan brake power ($\text{BP}$) change?
> > [!success]- Answer
> > **Volumetric flow rate $\dot{Q}_v$ stays unchanged** because both the fan pressure curve and the duct system curve drop by 15% linearly with $\rho$, so their intersection sits at the exact same $\dot{Q}_v$. Static pressure, mass flow rate, and brake power all drop by **15%**.

> [!question]- 7. A welding shop has an unflanged capturing hood placed $0.30\text{ m}$ from the arc. A worker moves the hood back to $0.60\text{ m}$ to get more elbow room. Roughly how much does capture velocity drop at the arc?
> > [!success]- Answer
> > By DallaValle's equation ($Q = V_x(10 x^2 + A)$), doubling $x$ multiplies $10 x^2$ by **4**, so at constant exhaust flow the capture velocity at the arc drops to roughly **one-fourth** of its design value, so fumes escape into the worker's breathing zone.

> [!question]- 8. Why should an industrial baghouse or cyclone collector be installed on the suction (upstream) side of the exhauster fan rather than the discharge side?
> > [!success]- Answer
> > Upstream placement puts the fan on the clean-air side (preventing abrasive dust wear and imbalance on the impeller) and keeps all contaminated branch and main ducts under negative gauge pressure (so any joint leak pulls clean room air inward rather than blowing toxic dust into the shop).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Straight-Duct Friction Drop or Available-Pressure Velocity
- **Spot it:** Gives duct $D$, $L$, $\rho$, $f$, and either $C$ (find $\Delta p_f$) or $\Delta p_f$ (find $C$).
- **3-Minute Steps:**
  1. Check the magnitude of $f$: if $f \ge 0.01$, use Darcy $\Delta p_f = f(L/D)(\rho C^2/2)$; if $f < 0.01$, check whether it is Fanning ($\Delta p_f = 4 f_F (L/D)(\rho C^2/2)$).
  2. Convert $D$ from mm/cm to m; check if answer is requested in Pa, $\text{mm H}_2\text{O}$ ($\div 9.81$), or ft/s ($\times 3.2808$).
  3. For velocity, compute $C = \sqrt{2 D\,\Delta p_f / (f L \rho)}$.
- **Traps & conventions:** Never plug Fanning $f_F$ into Darcy's formula without the 4, and never confuse $1\text{ mm H}_2\text{O} = 9.81\text{ Pa}$ with $1\text{ in. wg} = 249.1\text{ Pa}$.
- **Sanity check:** Typical low-velocity HVAC duct velocity is $3$ to $10\text{ m/s}$, and friction rate is $0.5$ to $1.5\text{ Pa/m}$.

### Pattern 2: Rectangular Equivalent Diameter ($D_e$ vs. $D_h$)
- **Spot it:** Gives rectangular duct $a \times b$ (find equivalent diameter) or round $D$ and aspect ratio $AR$ (find $a \times b$).
- **3-Minute Steps:**
  1. For standard air-duct sizing or replacing a round duct with a rectangular duct at aspect ratio $AR$: use Huebscher $D_e = 1.30 (ab)^{0.625}/(a+b)^{0.25}$. Substitute $a = AR \cdot b$ to solve directly for $b$, then $a = AR \cdot b$.
  2. If the stem explicitly says "hydraulic equivalent diameter" or gives $R_h = A/P = D/4$, compute $D_h = 2ab/(a+b)$.
- **Traps & conventions:** $D_e$ is always larger than $D_h$ (by $9\%$ for a square duct up to $29\%$ at $4:1$ and $55\%$ at $8:1$).
- **Sanity check:** For a square duct ($a=b$), $D_e = 1.093\,a$ while $D_h = a$.

### Pattern 3: Sudden Enlargement & Branch Take-Off Static Regain
- **Spot it:** Gives $D_1, D_2$ (or $C_1, C_2$) and asks for static regain, downstream $p_{S2}$, or airflow $\dot{Q}_v$.
- **3-Minute Steps:**
  1. Compute $p_{V1} = \frac{1}{2}\rho C_1^2$ and $p_{V2} = \frac{1}{2}\rho C_2^2$.
  2. For a **gradual enlargement** or **straight-through branch** with regain factor $R$: $\text{SR} = R(p_{V1} - p_{V2})$ and $\Delta p_L = (1-R)(p_{V1} - p_{V2})$.
  3. For a **sudden enlargement**: $\Delta p_L = \frac{1}{2}\rho (C_1 - C_2)^2$, and $p_{S2} - p_{S1} = \rho C_1^2 (A_1/A_2)(1 - A_1/A_2)$.
- **Traps & conventions:** Never equate static pressure rise $(p_{S2} - p_{S1})$ to Borda-Carnot head loss $\Delta p_L$; they are complementary parts of $(p_{V1} - p_{V2})$.
- **Sanity check:** Static regain cannot exceed $(p_{V1} - p_{V2})$, and for a sudden enlargement with $A_1/A_2 = 0.25$, $\text{SR}$ is always $0.375\,p_{V1}$ while $\Delta p_L = 0.5625\,p_{V1}$.

### Pattern 4: Complete Fan-Duct Pressure Profile (FTP & FSP)
- **Spot it:** Gives inlet duct, coil/filter loss, fan, diffuser, and outlet duct; asks for FTP, FSP, or fan inlet/outlet static pressure.
- **3-Minute Steps:**
  1. Sum every loss from atmospheric intake to exit ($\Delta p_{\text{entry}} + \Delta p_{f,\text{in}} + \Delta p_{\text{coil}} + \Delta p_{\text{diff}} + \Delta p_{f,\text{out}}$) plus the exit velocity pressure $p_{V,\text{exit}}$ (if discharging to atmosphere). That sum is **FTP**.
  2. Compute $\text{FSP} = \text{FTP} - p_{V,\text{fan out}}$.
  3. Work forward from $p_{T0} = 0$: on the suction side, $p_{T2} = -\sum \Delta p_{L,0\text{-}2}$ and $p_{S2} = p_{T2} - p_{V2}$ (more negative than $p_{T2}$!).
- **Traps & conventions:** On the suction side of a fan, $|p_S| > |p_T|$ because $p_T = p_S + p_V$ and $p_V > 0$.
- **Sanity check:** $p_{T,\text{exit}}$ must equal $p_{V,\text{exit}}$ so that $p_{S,\text{exit}} = 0$ gauge at free discharge.

### Pattern 5: Equal Friction & Static Regain Duct Sizing
- **Spot it:** Trunk-and-branch layout with flow rates per outlet; asks for diameters or fan pressure.
- **3-Minute Steps:**
  1. Sum outlet flows backward from the farthest terminal to the fan to get $\dot{Q}_v$ in every section.
  2. For **Equal Friction**, compute $\Delta p_f/L$ in the main trunk (or use the given rate), then size every section with $D \propto \dot{Q}_v^{0.372}$. Sum friction + dynamic losses along the **critical path (index run)** only.
  3. For **Static Regain**, iterate $D_2$ until $R(p_{V1} - p_{V2}) \ge \Delta p_{f2} + \Delta p_{d2}$.
- **Traps & conventions:** Never add parallel branch losses together; only the single highest-resistance path sets fan total pressure.
- **Sanity check:** Static Regain diameters are always larger than Equal Friction diameters downstream of branches.

### Pattern 6: Room Air Grille Throw & Entrainment
- **Spot it:** Gives grille core area $A_c$, $R_{fa}$, $C_d$, $K'$, and throw $L$ (or $C_x = 0.25\text{ m/s}$).
- **3-Minute Steps:**
  1. Compute vena contracta area $A_0 = A_c R_{fa} C_d$.
  2. Use $C_x / C_0 = K'\sqrt{A_0} / L$ to find $C_0$, then $C_c = C_0 R_{fa} C_d$ and $\dot{Q}_v = C_c A_c$.
  3. If asked for entrainment ratio: $R = 2 C_0 / C_x$.
- **Traps & conventions:** Core velocity $C_c$ is slower than vena contracta velocity $C_0$ ($C_c < C_{fa} < C_0$).
- **Sanity check:** Throw $L$ should be roughly $75\%$ of room length; entrainment ratio $R$ is typically $10$ to $25$.

### Pattern 7: Industrial dilution, PSME exhaust, and LEV hood capture
- **Spot it:** Gives solvent evaporation rate (MW, SG, TLV), refrigerant mass $G$, or capturing hood dimensions ($A$, $x$, $V_x$, $F_h$).
- **3-Minute Steps:**
  1. **Solvent dilution:** $\dot{Q}_{\text{air}}\;(\text{m}^3/\text{h}) = \frac{24.45 \times 10^6 \cdot K_{\text{mix}} \cdot \text{SG} \cdot \dot{V}_{\text{liq}}}{\text{MW} \cdot \text{TLV}}$; sum flows for additive mixtures.
  2. **PSME machinery room:** $Q = 100\,G_{\text{lb}}^{0.5}$ cfm, $F = \sqrt{G_{\text{lb}}}\text{ ft}^2$ (or $F = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$).
  3. **LEV hood:** $\dot{Q} = V_x(10 x^2 + A)$ (multiply by $0.75$ if flanged); size duct for $V_d \ge V_{\text{transport}}$; compute $SP_h = VP_d(1 + F_h)$ and $C_e = 1/\sqrt{1 + F_h}$.
- **Traps & conventions:** Do not forget $10^6$ for ppm conversion, and always verify $V_d \ge V_{\text{transport}}$ after picking a standard duct diameter.
- **Sanity check:** $C_e$ must lie between $0.70$ and $0.98$; flanged hood flow must be exactly $75\%$ of unflanged flow.

---

## Appendix A. Formula sheet

### A.1 Duct pressures and energy balance

| Quantity | Formula | Units / Basis |
|---|---|---|
| Total pressure | $p_T = p_S + p_V$ | Pa or $\text{mm H}_2\text{O}$ gauge |
| Velocity pressure (general) | $p_V = \dfrac{1}{2}\rho C^2$ | Pa ($\rho$ in $\text{kg/m}^3$, $C$ in m/s) |
| Velocity pressure (std. air) | $p_V = 0.6 C^2\text{ Pa} = \left(\dfrac{C}{4.04}\right)^2\text{ mm H}_2\text{O} = \left(\dfrac{V_{\text{fpm}}}{4005}\right)^2\text{ in. wg}$ | $\rho = 1.2\text{ kg/m}^3$ ($0.075\text{ lb/ft}^3$) |
| Duct energy balance | $p_{S1} + p_{V1} + \text{FTP} = p_{S2} + p_{V2} + \Delta p_L$ | Incompressible, $\Delta z \approx 0$ |
| Fan total & static pressure | $\text{FTP} = p_{T,\text{out}} - p_{T,\text{in}}$, $\quad \text{FSP} = \text{FTP} - p_{V,\text{out}}$ | Pa or $\text{mm H}_2\text{O}$ |

### A.2 Straight-duct friction and equivalent diameter

| Quantity | Formula | Units / Basis |
|---|---|---|
| Darcy-Weisbach friction drop | $\Delta p_f = f\left(\dfrac{L}{D}\right)\dfrac{\rho C^2}{2} = 4 f_F \left(\dfrac{L}{D}\right) p_V$ | Darcy $f = 4 f_F$ (Fanning) |
| Fritzsche friction rate (GI duct) | $\dfrac{\Delta p_f}{L} = 0.022243\,\dfrac{\dot{Q}_v^{1.852}}{D^{4.973}}\;\text{Pa/m} = 0.002268\,\dfrac{\dot{Q}_v^{1.852}}{D^{4.973}}\;\text{mm H}_2\text{O/m}$ | $\dot{Q}_v$ in $\text{m}^3/\text{s}$, $D$ in m, $\varepsilon = 0.15\text{ mm}$ |
| Huebscher equivalent diameter | $D_e = 1.30\,\dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$ | Equal $\dot{Q}_v$ and equal $\Delta p_f/L$ |
| Hydraulic diameter | $D_h = \dfrac{4A}{P} = \dfrac{2ab}{a+b}$ | Equal velocity $C$ only |

### A.3 Dynamic losses and static regain

| Quantity | Formula | Units / Basis |
|---|---|---|
| Local dynamic loss & equiv. length | $\Delta p_d = K\,p_V$, $\quad L_{\text{eq}} = \dfrac{K D}{f}$ | $K$ dimensionless, Darcy $f$ |
| Static regain & fitting loss | $\text{SR} = R(p_{V1} - p_{V2})$, $\quad \Delta p_L = (1 - R)(p_{V1} - p_{V2})$ | $R \approx 0.75$ to $0.90$ |
| Sudden enlargement (Borda-Carnot) | $\Delta p_L = \dfrac{1}{2}\rho(C_1 - C_2)^2$, $\quad \text{SR} = \rho C_1^2 \dfrac{A_1}{A_2}\left(1 - \dfrac{A_1}{A_2}\right)$ | Momentum + Bernoulli |
| Static Regain sizing balance | $R(p_{V1} - p_{V2}) = \Delta p_{f2} + \Delta p_{d2}$ | Iterate downstream $D_2$ |
| Elbow splitter curve ratio | $CR = \left(\dfrac{R_0}{R_{n+1}}\right)^{1/(n+1)}$, $\quad R_i = \dfrac{R_{i-1}}{CR}$ | $n$ splitters |

### A.4 Room air diffusion and industrial exhaust

| Quantity | Formula | Units / Basis |
|---|---|---|
| Effective draft temperature | $\Delta t_{\text{eff}} = (t - 24.4) - 0.1276\,(C - 9.1)$ | $t$ in ${}^\circ\text{C}$, $C$ in mpm |
| Grille throw & centerline decay | $C_x = \dfrac{K'\,\dot{Q}_v}{x\sqrt{A_c R_{fa} C_d}}$, $\quad L = \dfrac{K'\,\dot{Q}_v}{0.25\sqrt{A_c R_{fa} C_d}}$ | $C_x = 0.25\text{ m/s}$ at throw $L$ |
| Entrainment ratio (circular jet) | $R = \dfrac{\dot{Q}_x}{\dot{Q}_v} = \dfrac{2 C_0}{C_x}$ | Dimensionless |
| System curve & series/parallel | $\Delta p_{\text{sys}} = K \dot{Q}_v^2$; $\; K_{\text{ser}} = K_1 + K_2$; $\; K_{\text{par}}^{-1/2} = K_1^{-1/2} + K_2^{-1/2}$ | Turbulent fixed geometry |
| Solvent dilution airflow (ACGIH) | $\dot{Q}_{\text{air}}\;(\text{m}^3/\text{h}) = \dfrac{24.45 \times 10^6 \cdot K_{\text{mix}} \cdot \text{SG} \cdot \dot{V}_{\text{liq}}}{\text{MW} \cdot \text{TLV}}$ | $\dot{V}_{\text{liq}}$ in L/h, TLV in ppm |
| PSME refrigerant emergency exhaust | $Q = 100\,G_{\text{lb}}^{0.5}\text{ cfm}$, $\quad F = \sqrt{G_{\text{lb}}}\text{ ft}^2 = 0.138\sqrt{G_{\text{kg}}}\text{ m}^2$ | PSME Code |
| DallaValle hood capture airflow | Unflanged: $\dot{Q} = V_x(10 x^2 + A)$; Flanged: $\dot{Q} = 0.75\,V_x(10 x^2 + A)$ | Slot: $3.7 L V_x x$ (2.8 flanged) |
| Hood static pressure & entry coeff. | $SP_h = VP_d(1 + F_h)$, $\quad C_e = \sqrt{\dfrac{VP_d}{SP_h}} = \dfrac{1}{\sqrt{1 + F_h}}$ | $SP_h$ suction magnitude |
| Exhaust branch rebalance (5-20%) | $\dot{Q}_{\text{new}} = \dot{Q}_{\text{old}}\sqrt{\dfrac{SP_{\text{gov}}}{SP_{\text{calc}}}}$ | Static-pressure balance |

---

## Appendix B. Board traps

1. **Darcy vs. Fanning friction factor (factor of 4):** Arora 3e writes $\Delta p_f = 4 f_F (L/D) p_V$ with $f_F \approx 0.003$ to $0.006$, whereas Capote & Mandawe and ASHRAE write $\Delta p_f = f(L/D) p_V$ with $f \approx 0.015$ to $0.04$. Check the magnitude of $f$ before substituting.
2. **Huebscher $D_e$ vs. hydraulic diameter $D_h$:** Air-duct sizing uses Huebscher's $D_e = 1.30(ab)^{0.625}/(a+b)^{0.25}$ (equal $\dot{Q}_v$, equal $\Delta p_f/L$), whereas some older Philippine board items use $D_h = 2ab/(a+b)$ when the problem explicitly cites hydraulic radius.
3. **Equating static pressure rise to Borda-Carnot head loss:** In a sudden enlargement, $p_{S2} - p_{S1} = \rho C_1^2 (A_1/A_2)(1 - A_1/A_2)$, **not** $\frac{1}{2}\rho C_1^2 (1 - A_1/A_2)^2$. Equating static regain to head loss underpredicts flow by ~18% (see footnote on Capote Prob. 20).
4. **Suction-side static vs. total pressure sign:** Upstream of a fan, $p_S$ is **more negative** than $p_T$ because $p_S = p_T - p_V$ and $p_V$ is always positive.
5. **Forgetting exit velocity pressure in FTP:** When a duct discharges freely to atmosphere ($p_{S,\text{exit}} = 0$), the fan must supply all internal losses **plus** the exit kinetic energy $p_{V,\text{exit}}$.
6. **Summing parallel branch losses:** Fan total pressure equals the pressure loss along the single **critical path (index run)**, never the sum of all parallel branches.
7. **Confusing FSP with FTP:** $\text{FSP} = \text{FTP} - p_{V,\text{fan out}}$. Using FSP where FTP is needed drops the fan outlet velocity pressure.
8. **Density change at constant fan speed:** Dropping air density does **not** reduce volumetric airflow ($\dot{Q}_v$ stays constant on a fixed duct system); it reduces mass flow, pressure, and brake power linearly with $\rho$.
9. **Grille core velocity vs. vena contracta velocity:** $C_c = \dot{Q}_v / A_c$ is smaller than free-area velocity $C_{fa} = C_c / R_{fa}$ and smaller than vena contracta velocity $C_0 = C_c / (R_{fa} C_d)$.
10. **Register vs. grille:** A register has a built-in damper for volume control; a grille has only vanes for throw and spread.
11. **Unit-conversion slips in pressure:** $1\text{ mm H}_2\text{O} = 9.81\text{ Pa}$, $1\text{ cm H}_2\text{O} = 98.1\text{ Pa}$, $1\text{ in. wg} = 249.1\text{ Pa}$. Mixing cm and mm changes answers by a factor of 10.
12. **Forgetting the 25% flanged-hood factor:** A flanged capturing hood needs $0.75\,V_x(10 x^2 + A)$, not $V_x(10 x^2 + A)$.
13. **Undersizing LEV transport velocity:** Picking a larger standard duct diameter in an exhaust branch lowers velocity; always re-check $V_{d,\text{act}} \ge V_{\text{transport}}$ so dust cannot settle.
14. **PSME Code clearances:** Remember $20\text{ ft}$ ($6.1\text{ m}$) exhaust clearance from property lines/openings, $2.10\text{ m}$ height for window AC exhaust into corridors/sidewalks, $4\%$ ($8\%$ interior) natural ventilation opening, and $121{}^\circ\text{C}$ max ventilation duct temperature.

---

## Appendix C. Source index

### C.1 Source mapping

| Source | Pages / Sections Used | Pack Sections |
|---|---|---|
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.1 (pp. 697-705), Ex. 21.1 | Section 5, Worked Example 8 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.2 (pp. 705-709), Sec. 21.5, Ex. 21.6 (pp. 734-737) | Section 1, Worked Example 1 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.3 (pp. 709-713) | Section 2, Worked Example 3 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.4 (pp. 713-726), Ex. 21.3, Ex. 21.4 | Section 3, Worked Example 4 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.6 (pp. 729-741), Ex. 21.5, Ex. 21.7 | Section 4, Worked Examples 6-7 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 21, Sec. 21.7-21.8 (pp. 741-744) | Section 5.2 (Clean rooms, air curtains) |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 22, Sec. 22.5-22.6 (pp. 753-765), Ex. 22.1 | Section 6, Worked Example 9 |
| Capote & Mandawe, *Industrial Plant Engineering Reviewer* | Ch. 6, Probs. 15-20 (pp. VI-19 to VI-23) | Sections 2-3, Worked Examples 2-5 |
| ASHRAE *Handbook - Fundamentals* & Standard 62.1 | Duct Design, Space Air Diffusion, Ventilation | Sections 2, 4, 5, 6 |
| ACGIH, *Industrial Ventilation Manual* | Dilution ventilation, LEV hoods, transport velocities, balancing | Section 7, Worked Examples 10-11 |
| Philippine Mechanical Engineering (PSME) Code | Natural ventilation, exhaust clearances, machinery-room exhaust | Section 7, Worked Example 10 |

### C.2 Figure index

| File (`Images/`) | Section | Content & Data Basis |
|---|---|---|
| `acv-ad-01-duct-pressure-profiles.webp` | Section 1 | Total, static, and velocity pressure grade lines from verified Arora Example 21.6 |
| `acv-ad-02-aspect-ratio-de.webp` | Section 2 | Rectangular aspect ratio vs. sheet-metal perimeter penalty and $D_e/D_h$ divergence |
| `acv-ad-03-enlargement-static-regain.webp` | Section 3 | Gradual ($20{}^\circ$) vs. sudden enlargement pressure profiles from Arora Example 21.4a |
| `acv-ad-04-duct-sizing-methods.webp` | Section 4 | Trunk-and-branch layout and EF vs. SR diameter comparison from Arora Example 21.7 |
| `acv-ad-05-room-air-diffusion.webp` | Section 5 | High-sidewall cooling jet: Coanda effect, entrainment, throw, drop, occupied zone |
| `acv-ad-06-fan-duct-system-curve.webp` | Section 6 | Fan-duct operating point, speed-up trajectory, and System Effect shift |
| `acv-ad-07-lev-hood-capture.webp` | Section 7 | Four-stage LEV layout and DallaValle unflanged vs. flanged capture velocity decay |

[^ex21-6-round]: Arora 3e (pp. 735-737) rounds intermediate velocities slightly differently ($C_1 = 18.1\text{ m/s}$, $p_{V1} = 20.1\text{ mm H}_2\text{O}$), yielding $\text{FTP} = 57.01\text{ mm H}_2\text{O}$, $p_{S2} = -50.51\text{ mm H}_2\text{O}$, and $p_{S3} = 6.2\text{ mm H}_2\text{O}$, all within $0.3\%$ of the unrounded values shown here.
[^ex21-3-typo]: In Arora 3e Example 21.3 (p. 721), the splitter radius calculation prints $R_1 = 750 / 0.577 = 130\text{ mm}$, which is a decimal-place misprint; the actual quotient is $R_1 = 1300\text{ mm}$ (lying properly between throat radius $R_0 = 750\text{ mm}$ and heel radius $R_2 = 2250\text{ mm}$).
[^capote-prob20]: In Capote & Mandawe Ch. 6 Prob. 20 (p. VI-23), the printed solution sets $(200 - 150) = \frac{1}{2}(1.204)V_1^2(1 - 0.25)^2$ and obtains $Q = 0.38\text{ m}^3/\text{s}$ (and also misprints density as $1.02041\text{ kg/m}^3$ in the statement). That formula mistakenly equates static pressure **regain** to the Borda-Carnot **head loss**. Applying momentum balance and Bernoulli properly gives $p_{S2} - p_{S1} = \rho V_1^2 (A_1/A_2)(1 - A_1/A_2)$, yielding $V_1 = 14.88\text{ m/s}$ and $Q = 0.468 \approx 0.47\text{ m}^3/\text{s}$.
[^capote-prob19-typo]: Capote & Mandawe Prob. 19 (p. VI-22) prints $V_b = 10.43\text{ m/s}$ (actual $1.3/0.12 = 10.83\text{ m/s}$) and $1.02041$ in one denominator, though the final answer $P_d = 345.64 \approx 346\text{ Pa}$ is unaffected and matches the verified calculation.
[^ex21-5-typo]: In Arora 3e Example 21.5 (Table 21.9, pp. 733-734), the velocity in section AB is misprinted as $C_{AB} = 8/0.882 = 9.7\text{ m/s}$ instead of $9.07\text{ m/s}$ (inflating $p_{V,AB}$ from $5.04$ to $5.76\text{ mm H}_2\text{O}$), and the total pressure line then adds $9.6 + 5.76 = 15.4$ instead of $9.6 + 5.0$. The table and totals here use the corrected values ($p_{T,A} = 14.40\text{ mm H}_2\text{O} + \Delta p_O$, $p_{S,A} = 9.36\text{ mm H}_2\text{O} + \Delta p_O$); branch BE still balances cleanly at $D_{BE} = 0.40\text{ m}$.
[^ex21-7-typo]: In Arora 3e Example 21.7 (p. 739), the trial friction drop for $D_B = 0.78\text{ m}$ is printed as $0.781\text{ mm H}_2\text{O}$ (actual $0.657\text{ mm H}_2\text{O}$), though $0.78\text{ m}$ still fails the regain balance ($0.915 > 0.776$) and the converged result $D_B = 0.80\text{ m}$ ($\text{Loss} = 0.896$, $\text{Regain} = 0.951\text{ mm H}_2\text{O}$) is unchanged.
