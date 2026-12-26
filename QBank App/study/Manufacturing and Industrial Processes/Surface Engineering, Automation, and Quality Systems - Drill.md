---
type: drill-set
generated: drill_to_md
drill: mfg-surface-engineering-automation-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Surface Engineering, Automation, and Quality Systems"
companion: "[[Surface Engineering, Automation, and Quality Systems - Reviewer]]"
tags:
  - drill
---
# Surface Engineering, Automation, and Quality Systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Surface Engineering, Automation, and Quality Systems - Reviewer]].

## Formulas from memory

> [!question]- SEF1. Faraday's law for electroplated metal mass $m$ including cathode current efficiency $\eta_c$
> $$m = \frac{\eta_c\, I\, t\, M}{n\, F} = \eta_c\, Z\, I\, t$$ with $I$ in $\text{A}$, $t$ in $\text{s}$, $M$ in $\text{g/mol}$, valence $n$, and $F = 96{,}485\ \text{C/mol}$.

> [!question]- SEF2. Average electroplated coating thickness $\delta$ from deposited mass $m$ (or current density $J$)
> $$\delta = \frac{m}{\rho\, A} = \frac{\eta_c\, J\, t\, M}{\rho\, n\, F}$$ with $\rho$ in $\text{g/cm}^3$, $A$ in $\text{cm}^2$, $\delta$ in $\text{cm}$ ($1\ \text{cm} = 10^4\ \mu\text{m}$).

> [!question]- SEF3. Plating current density $J$ and unit conversion from $\text{cm}^2$ to $\text{dm}^2$
> $$J = \frac{I}{A}$$ where $1\ \text{dm}^2 = 100\ \text{cm}^2$ so $J$ is commonly reported in $\text{A/dm}^2$.

> [!question]- SEF4. Robot linear-axis control resolution $CR_1$ for travel range $L_r$ and $B$-bit encoder
> $$CR_1 = \frac{L_r}{2^B - 1} \approx \frac{L_r}{2^B}$$ in $\text{mm}$, with $2^B$ addressable points and $2^B - 1$ intervals.

> [!question]- SEF5. Robot spatial accuracy and repeatability in terms of control resolution $CR_1$ and mechanical scatter $\sigma_{\text{mech}}$
> $$\text{Accuracy} = \frac{1}{2} CR_1 + 3\sigma_{\text{mech}}, \qquad \text{Repeatability} = \pm 3\sigma_{\text{mech}}$$ so repeatability is always smaller (tighter) than accuracy.

> [!question]- SEF6. Shewhart $R$-chart control limits ($UCL_R$, $CL_R$, $LCL_R$)
> $$UCL_R = D_4 \bar{R}, \qquad CL_R = \bar{R}, \qquad LCL_R = D_3 \bar{R}$$ where $D_3 = 0$ for subgroup size $n \le 6$.

> [!question]- SEF7. Shewhart $\bar{X}$-chart control limits ($UCL_{\bar{X}}$, $CL_{\bar{X}}$, $LCL_{\bar{X}}$) and estimated process standard deviation $\hat{\sigma}$
> $$UCL_{\bar{X}} = \bar{\bar{X}} + A_2 \bar{R}, \qquad CL_{\bar{X}} = \bar{\bar{X}}, \qquad LCL_{\bar{X}} = \bar{\bar{X}} - A_2 \bar{R}, \qquad \hat{\sigma} = \frac{\bar{R}}{d_2}$$

> [!question]- SEF8. Attributes $p$-chart control limits for fraction nonconforming (sample size $n$)
> $$\bar{p} = \frac{\sum d_i}{\sum n_i}, \qquad UCL_p = \bar{p} + 3\sqrt{\frac{\bar{p}(1 - \bar{p})}{n}}, \qquad LCL_p = \max\!\left(0,\ \bar{p} - 3\sqrt{\frac{\bar{p}(1 - \bar{p})}{n}}\right)$$

> [!question]- SEF9. Attributes $c$-chart control limits for defect count per constant inspection unit
> $$\bar{c} = \frac{1}{k}\sum_{i=1}^{k} c_i, \qquad UCL_c = \bar{c} + 3\sqrt{\bar{c}}, \qquad LCL_c = \max\!\left(0,\ \bar{c} - 3\sqrt{\bar{c}}\right)$$

> [!question]- SEF10. Potential process capability index $C_p$ and centered capability index $C_{pk}$
> $$C_p = \frac{USL - LSL}{6\sigma}, \qquad C_{pk} = \min\!\left(\frac{USL - \mu}{3\sigma},\ \frac{\mu - LSL}{3\sigma}\right)$$ with $C_{pk} \le C_p$ always.

> [!question]- SEF11. Required number of Kanban containers $N_{\text{kan}}$ and maximum authorized Kanban inventory $WIP_{\max}$
> $$N_{\text{kan}} = \left\lceil \frac{D\, L\, (1 + \alpha)}{C} \right\rceil, \qquad WIP_{\max} = N_{\text{kan}}\, C$$ with $D$ and $L$ in matching time units and rounded up.

> [!question]- SEF12. Little's Law for average steady-state work-in-process ($WIP_{\text{avg}}$)
> $$WIP_{\text{avg}} = \lambda\, L$$ where $\lambda$ is steady-state throughput rate (e.g., $\text{units/h}$) and $L$ is manufacturing lead time (e.g., $\text{h}$).


## Problems with fresh numbers

### SEP1

A cylindrical steel pin of diameter $D = 26$ mm and length $L = 80$ mm (with both flat ends masked so plating occurs only on the lateral cylindrical surface) is electroplated with nickel ($M = 58.69\ \text{g/mol}$, valence $n = 2$, density $\rho = 8.90\ \text{g/cm}^3$) at steady current $I = 8.0$ A for $t = 45$ min. The cathode current efficiency is $\eta_c = 98\%$. Use $F = 96{,}485\ \text{C/mol}$.

> [!question]- Part 1. Find the plated lateral surface area $A$ in $\text{cm}^2$ and the current density $J$ in $\text{A/dm}^2$.
> **Hint**
>
> $A = \pi D L$ (in $\text{cm}^2$), $1\ \text{dm}^2 = 100\ \text{cm}^2$, and $J = I/A_{\text{dm}^2}$.
>
> **Work**
>
> $A = \pi(26/10)(80/10) = 65.35\ \text{cm}^2 = 0.6535\ \text{dm}^2$; $J = 8.0/0.6535 = 12.24\ \text{A/dm}^2$.
>
> **Answer:** $A = 65.35$ cm^2; $J = 12.24$ A/dm^2

> [!question]- Part 2. Find the deposited nickel mass $m$ in $\text{g}$ via Faraday's law.
> **Hint**
>
> Convert time to seconds ($t = 60 t_{\text{min}}$), then $m = \eta_c I t M / (n F)$.
>
> **Work**
>
> $t = 45 \times 60 = 2700\ \text{s}$; $m = (0.98)(8.0)(2700)(58.69)/(2 \times 96{,}485) = 6.44\ \text{g}$.
>
> **Answer:** $m = 6.438$ g

> [!question]- Part 3. Find the average nickel coating thickness $\delta$ in $\mu\text{m}$.
> **Hint**
>
> $\delta_{\text{cm}} = m/(\rho A)$, then multiply by $10^4$ to convert $\text{cm}$ to $\mu\text{m}$.
>
> **Work**
>
> $\delta = [6.438 / (8.90 \times 65.35)] \times 10^4 = 110.7\ \mu\text{m}$.
>
> **Answer:** $delta = 110.7$ um

### SEP2

A linear prismatic axis of an industrial assembly robot has a total travel range $L_r = 1000$ mm driven by a servomotor with a $11$-bit digital position encoder ($B = 11$). Mechanical lead-screw backlash and structural compliance introduce random positioning scatter with standard deviation $\sigma_{\text{mech}} = 0.050$ mm.

> [!question]- Part 1. Compute the control resolution $CR_1$ in mm using $2^B - 1$ intervals.
> **Hint**
>
> $CR_1 = L_r / (2^B - 1)$.
>
> **Work**
>
> $2^{ 11 } - 1 = 2,047$; $CR_1 = 1000 / 2,047 = 0.4885\ \text{mm}$.
>
> **Answer:** $CR1 = 0.4885$ mm

> [!question]- Part 2. Compute the spatial accuracy and the repeatability magnitude ($3\sigma_{\text{mech}}$) in mm.
> **Hint**
>
> $\text{Accuracy} = 0.5 CR_1 + 3\sigma_{\text{mech}}$ and $\text{Repeatability} = \pm 3\sigma_{\text{mech}}$.
>
> **Work**
>
> $\text{Accuracy} = 0.5(0.4885) + 3(0.050) = 0.3943\ \text{mm}$; $\text{Repeatability magnitude} = 3(0.050) = 0.1500\ \text{mm}$.
>
> **Answer:** $Accuracy = 0.3943$ mm; $Repeatability (3sigma) = 0.1500$ mm

### SEP3

A CNC turning center machines steel shafts sampled in rational subgroups of size $n = 5$ ($A_2 = 0.577$, $D_3 = 0$, $D_4 = 2.114$). Preliminary Phase I data give a grand average $\bar{\bar{X}} = 40.0030$ mm and an average subgroup range $\bar{R} = 0.0132$ mm.

> [!question]- Part 1. Compute the upper control limit $UCL_R$ of the $R$ chart in mm.
> **Hint**
>
> $UCL_R = D_4 \bar{R}$ (and $LCL_R = D_3 \bar{R} = 0$ for $n = 5$).
>
> **Work**
>
> $UCL_R = (2.114)(0.0132) = 0.0279\ \text{mm}$.
>
> **Answer:** $UCL_R = 0.02790$ mm

> [!question]- Part 2. Compute the upper and lower control limits ($UCL_{\bar{X}}$ and $LCL_{\bar{X}}$) of the $\bar{X}$ chart in mm.
> **Hint**
>
> $UCL_{\bar{X}} = \bar{\bar{X}} + A_2 \bar{R}$ and $LCL_{\bar{X}} = \bar{\bar{X}} - A_2 \bar{R}$.
>
> **Work**
>
> $UCL_{\bar{X}} = 40.0030 + (0.577)(0.0132) = 40.0106\ \text{mm}$; $LCL_{\bar{X}} = 40.0030 - (0.577)(0.0132) = 39.9954\ \text{mm}$.
>
> **Answer:** $UCL_Xbar = 40.0106$ mm; $LCL_Xbar = 39.9954$ mm

### SEP4

An in-control CNC shaft turning process ($n = 5$, $d_2 = 2.326$) has average range $\bar{R} = 0.0132$ mm and baseline mean $\bar{\bar{X}} = 25.0030$ mm against an engineering tolerance of $25.000 \pm 0.040$ mm ($LSL = 24.960$ mm, $USL = 25.040$ mm). Later, insert wear shifts the mean to $\mu_{\text{shift}} = 25.008$ mm while $\hat{\sigma}$ stays unchanged.

> [!question]- Part 1. Estimate the individual part standard deviation $\hat{\sigma}$ in mm.
> **Hint**
>
> $\hat{\sigma} = \bar{R} / d_2$.
>
> **Work**
>
> $\hat{\sigma} = 0.0132 / 2.326 = 0.00567\ \text{mm}$.
>
> **Answer:** $sigma_hat = 0.005675$ mm

> [!question]- Part 2. Compute the potential capability $C_p$ and baseline centered capability $C_{pk,\text{base}}$.
> **Hint**
>
> $C_p = (USL - LSL)/(6\hat{\sigma})$ and $C_{pk} = \min((USL - \mu)/(3\hat{\sigma}), (\mu - LSL)/(3\hat{\sigma}))$.
>
> **Work**
>
> $C_p = (25.040 - 24.960)/(6 \times 0.00567) = 2.349$; $C_{pk,\text{base}} = \min((25.040 - 25.0030)/(3 \times 0.00567), (25.0030 - 24.960)/(3 \times 0.00567)) = 2.173$.
>
> **Answer:** $Cp = 2.349$; $Cpk_base = 2.173$

> [!question]- Part 3. Compute the shifted capability $C_{pk,\text{shift}}$ after tool wear moves the mean to $\mu_{\text{shift}} = 25.008$ mm.
> **Hint**
>
> Use the same $\hat{\sigma}$ with $\mu_{\text{shift}}$ in the $3\hat{\sigma}$ formula.
>
> **Work**
>
> $C_{pk,\text{shift}} = \min((25.040 - 25.008)/(3 \times 0.00567), (25.008 - 24.960)/(3 \times 0.00567)) = 1.880$.
>
> **Answer:** $Cpk_shift = 1.880$

### SEP5

A final-assembly line consumes stamped brackets at a steady demand rate $D = 480$ units/day over an $8$-h shift ($\lambda = 60.0$ units/h), using returnable totes of capacity $C = 25$ units. Before SMED, replenishment lead time is $L_1 = 0.75$ day ($6.0$ h) with safety factor $\alpha_1 = 0.10$. After SMED, lead time drops to $L_2 = 0.30$ day ($2.4$ h) with safety factor $\alpha_2 = 0.10$.

> [!question]- Part 1. Find the required number of Kanban containers before ($N_{\text{kan},1}$) and after ($N_{\text{kan},2}$) SMED (round each up to the next integer).
> **Hint**
>
> $N_{\text{kan}} = \lceil D L (1 + \alpha) / C \rceil$.
>
> **Work**
>
> Before: $\lceil (480)(0.75)(1 + 0.10) / 25 \rceil = \lceil 15.840 \rceil = 16$ containers; After: $\lceil (480)(0.30)(1 + 0.10) / 25 \rceil = \lceil 6.336 \rceil = 7$ containers.
>
> **Answer:** $N_kan,1 = 16.00$ containers; $N_kan,2 = 7.000$ containers

> [!question]- Part 2. Find the maximum authorized Kanban inventory ($WIP_{\max}$) before and after SMED in units.
> **Hint**
>
> $WIP_{\max} = N_{\text{kan}} C$.
>
> **Work**
>
> $WIP_{\max,1} = 16 \times 25 = 400$ units; $WIP_{\max,2} = 7 \times 25 = 175$ units.
>
> **Answer:** $WIP_max,1 = 400.0$ units; $WIP_max,2 = 175.0$ units

> [!question]- Part 3. Find the average steady-state WIP via Little's Law before and after SMED in units.
> **Hint**
>
> $WIP_{\text{avg}} = \lambda L$ (with $\lambda$ in units/h and $L$ in h).
>
> **Work**
>
> $WIP_{\text{avg},1} = (60.0)(6.0) = 360.0$ units; $WIP_{\text{avg},2} = (60.0)(2.4) = 144.0$ units.
>
> **Answer:** $WIP_avg,1 = 360.0$ units; $WIP_avg,2 = 144.0$ units

### SEP6

An inspection station checks $k = 30$ consecutive production lots of size $n = 150$ parts each using go/no-go gages and finds a total of $\sum d_i = 100$ nonconforming parts across all lots.

> [!question]- Part 1. Compute the centerline fraction nonconforming $\bar{p}$ (as a decimal).
> **Hint**
>
> $\bar{p} = \sum d_i / (k n)$.
>
> **Work**
>
> $\bar{p} = 100 / (30 \times 150) = 0.0222$.
>
> **Answer:** $p_bar = 0.02222$

> [!question]- Part 2. Compute the $3\sigma$ control limits $UCL_p$ and $LCL_p$ for the $p$ chart (clamp any negative $LCL_p$ to $0$).
> **Hint**
>
> $UCL_p, LCL_p = \bar{p} \pm 3\sqrt{\bar{p}(1 - \bar{p})/n}$, with $LCL_p = \max(0, \dots)$.
>
> **Work**
>
> $\sigma_p = \sqrt{0.0222(1 - 0.0222)/150} = 0.01204$; $UCL_p = 0.0222 + 3(0.01204) = 0.0583$; $LCL_p = \max(0, 0.0222 - 3(0.01204)) = 0.0000$.
>
> **Answer:** $UCL_p = 0.05833$; $LCL_p = 0.0000$

### SEP7

A powder-coating line inspects $k = 25$ identical appliance panels and records a total of $\sum c_i = 390$ surface blemishes (pinholes, orange peel, and dust specks).

> [!question]- Part 1. Compute the average defect count per panel $\bar{c}$.
> **Hint**
>
> $\bar{c} = \sum c_i / k$.
>
> **Work**
>
> $\bar{c} = 390 / 25 = 15.60$ defects/panel.
>
> **Answer:** $c_bar = 15.60$ defects/unit

> [!question]- Part 2. Compute the $3\sigma$ control limits $UCL_c$ and $LCL_c$ for the $c$ chart (clamp any negative $LCL_c$ to $0$).
> **Hint**
>
> $UCL_c, LCL_c = \bar{c} \pm 3\sqrt{\bar{c}}$, with $LCL_c = \max(0, \dots)$.
>
> **Work**
>
> $UCL_c = 15.60 + 3\sqrt{15.60} = 27.45$; $LCL_c = \max(0, 15.60 - 3\sqrt{15.60}) = 3.75$.
>
> **Answer:** $UCL_c = 27.45$ defects/unit; $LCL_c = 3.751$ defects/unit


## Terms

> [!question]- SET1. Almen strip intensity and coverage
> Almen intensity measures shot-peening kinetic energy via the arc height of a bowed spring-steel strip (Type N, A, or C); coverage is the percentage of target area indented at least once ($100\%$ or $200\%$).

> [!question]- SET2. Throwing power (in electroplating)
> The ability of an electroplating bath to deposit a uniform coating thickness inside deep recesses and blind holes rather than concentrating only on sharp external corners.

> [!question]- SET3. Electroless (autocatalytic) plating
> Chemical reduction of metal ions onto a catalyzed surface using a dissolved reducing agent (such as sodium hypophosphite for $\text{Ni-P}$) with no external DC power supply, giving uniform thickness inside deep bores and on sensitized non-conductors.

> [!question]- SET4. Anodizing of aluminum
> An electrolytic conversion process where the aluminum workpiece is the anode (+) in an acid bath (commonly $\text{H}_2\text{SO}_4$), growing a hard, porous $\text{Al}_2\text{O}_3$ layer that is dyed and hydrothermally sealed.

> [!question]- SET5. HVOF (High-Velocity Oxy-Fuel) thermal spraying
> A thermal-spray variant using a supersonic combustion jet ($> 1{,}000\ \text{m/s}$) to propel particles like $\text{WC-Co}$ into ultra-dense ($< 1\%$ porosity), compressive wear coatings.

> [!question]- SET6. SCARA robot
> Selective Compliance Assembly Robot Arm (`RRP` geometry): two parallel vertical-axis rotary joints providing horizontal compliance plus a stiff vertical $Z$-axis quill for fast vertical peg-in-hole assembly.

> [!question]- SET7. Group Technology (GT) and Production Flow Analysis (PFA)
> GT groups parts with similar design or manufacturing attributes into part families for dedicated U-shaped cells; PFA clusters a binary machine-part incidence matrix into block-diagonal cells and flags exceptional operations.

> [!question]- SET8. Flexible Manufacturing System (FMS) vs. CIM
> An FMS links CNC stations and automated material handling (AGVs/AS/RS) under a supervisory computer for mixed-model mid-volume production; CIM integrates CAD, CAPP, CAM/FMS, and MRP/ERP around a shared digital product database.

> [!question]- SET9. Digital Twin (Industry 4.0)
> A real-time physics-and-data virtual replica of a machine or production line fed by IIoT sensors to predict maintenance needs and simulate bottlenecks, thermal drift, or tool wear.

> [!question]- SET10. Common (chance) causes vs. assignable (special) causes of variation
> Common causes are inherent random fluctuations natural to a stable in-control machine; assignable causes are large identifiable disturbances (worn tool, loose fixture, wrong material lot) that shift the mean or widen scatter.

> [!question]- SET11. Jidoka (autonomation) and Poka-Yoke
> Jidoka is building machines that automatically detect defects and stop the line immediately; Poka-Yoke is low-cost physical mistake-proofing (asymmetric pins, sensors, torque counters) that prevents human errors at the source.

> [!question]- SET12. SMED (Single-Minute Exchange of Die) and 5S
> SMED cuts changeover time under $10\ \text{min}$ by separating internal from external setup, converting internal tasks to external, and streamlining clamping; 5S organizes the workplace via Sort, Set in order, Shine, Standardize, and Sustain.


## Theory check

> [!question]- SEC1. Why does shot peening raise fatigue strength while grit blasting with angular alumina can hurt fatigue life?
> Shot peening uses smooth spherical media to induce deep compressive residual stress ($\sigma_{\text{res}} < 0$) that offsets applied tensile stress; angular grit cuts sharp micro-notches ($K_t$) that initiate fatigue cracks.

> [!question]- SEC2. Why must high-strength steels ($\text{UTS} > 1{,}000\ \text{MPa}$) be baked promptly after acid pickling or electroplating?
> Atomic hydrogen diffuses into the steel lattice during pickling or cathodic plating and causes delayed brittle fracture (hydrogen embrittlement); baking at $190$ to $210\ {}^\circ\text{C}$ for $2$ to $24\ \text{h}$ drives out the dissolved hydrogen.

> [!question]- SEC3. How does workpiece polarity differ between electroplating and aluminum anodizing?
> In electroplating, the workpiece is the cathode (-) so metal cations reduce onto it; in anodizing, the aluminum workpiece is the anode (+) so oxygen converts its surface into porous $\text{Al}_2\text{O}_3$.

> [!question]- SEC4. Why is a high-speed steel (HSS) twist drill coated with $\text{TiN}$ by PVD rather than conventional thermal CVD?
> Thermal CVD runs at $800$ to $1{,}100\ {}^\circ\text{C}$, above the HSS tempering range ($\sim 540$ to $560\ {}^\circ\text{C}$), softening the drill; PVD runs at $200$ to $500\ {}^\circ\text{C}$, preserving hardness and sharp edges.

> [!question]- SEC5. How does hot-dip galvanizing keep protecting steel even when the zinc layer is scratched down to bare metal?
> Because zinc is anodic to iron in the galvanic series, it provides both barrier shielding and sacrificial cathodic protection, corroding preferentially instead of the exposed steel.

> [!question]- SEC6. What is the deciding operational difference between programmable automation and flexible automation?
> Programmable automation (stand-alone CNC/robots) requires physical changeover downtime between batches, whereas flexible automation (FMS) switches part programs and tooling automatically with near-zero lost changeover time.

> [!question]- SEC7. Why is an industrial robot's repeatability always tighter than its spatial accuracy?
> Repeatability ($\pm 3\sigma_{\text{mech}}$) measures random scatter returning to a taught point, whereas accuracy ($\frac{1}{2}CR_1 + 3\sigma_{\text{mech}}$) also includes quantization offset and systematic kinematic calibration errors.

> [!question]- SEC8. Why must you check the $R$ chart before interpreting the $\bar{X}$ chart, and why should you never plot $USL/LSL$ on an $\bar{X}$ chart?
> The $\bar{X}$ limits depend on $\bar{R}$, so an unstable $R$ chart invalidates them; also, $USL/LSL$ govern individual parts (spread $\sigma$) while an $\bar{X}$ chart plots subgroup averages (spread $\sigma/\sqrt{n}$).

> [!question]- SEC9. Why does a Six Sigma process ($C_p = 2.00$) correspond to $3.4\ \text{DPMO}$ rather than $0.002\ \text{ppm}$?
> Motorola's empirical long-term model allows the process mean to drift by $\pm 1.5\sigma$, leaving a $4.5\sigma$ one-sided margin ($C_{pk,\text{long-term}} = 1.50$) whose normal tail probability is $3.4 \times 10^{-6}$.

> [!question]- SEC10. In the Toyota Production System (TIMWOOD), which of the seven wastes is considered the worst and why?
> Overproduction (making parts earlier or in larger batches than downstream demand) is considered the worst because it directly triggers excess inventory, extra transportation, waiting, and hidden defects.
