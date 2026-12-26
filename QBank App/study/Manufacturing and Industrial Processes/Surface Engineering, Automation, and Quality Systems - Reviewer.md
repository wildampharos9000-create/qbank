---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-surface-engineering-automation-and
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - reviewer
  - surface-engineering
  - automation
  - quality-systems
---

# Surface Engineering, Automation, and Quality Systems - Reviewer

> [!abstract] What this lesson asks for
> - Match surface treatments (peening, cleaning, plating, anodizing, galvanizing, PVD/CVD, thermal spray, powder coating) to mechanisms and limits.
> - Solve Faraday electroplating mass, current density, and thickness problems.
> - Classify automation types, robot geometries, AGVs, AS/RS, GT, FMS, CIM, and Industry 4.0, and compute robot resolution, accuracy, and repeatability.
> - Compute $\bar{X}$, $R$, $p$, and $c$ control limits, $C_p$, $C_{pk}$, DPMO, and Kanban/Little's Law WIP.
> - Identify TPS seven wastes, 5S, SMED, Poka-Yoke, and Six Sigma DMAIC.

Full treatment, derivations, and every worked step: [[Surface Engineering, Automation, and Quality Systems]].

## 1. Terms

- **Shot peening:** Spherical shot dimples the top $0.1\text{--}0.5\ \text{mm}$, inducing compressive residual stress ($50\text{--}60\%$ of yield strength) to boost fatigue life on springs, gears, and shafts. Measured by Almen strip arc height (Types N, A, C) and coverage ($100\%$, $200\%$).

![[d4b-8-shot-peening-stress.png|420]]
*Shot peening mechanism and stress superposition. Kalpakjian & Schmid, Ch. 34.*

- **Abrasive blasting and mass finishing:** Grit blasting fires angular media ($\text{Al}_2\text{O}_3$, $\text{SiC}$) to strip scale and roughen for adhesion. Barrel tumbling and vibratory finishing deburr and burnish small batches with loose media.
- **Chemical cleaning:** Hot alkaline baths ($60\text{--}95\ {}^\circ\text{C}$) remove oils; vapor degreasing dissolves waxes; ultrasonic cleaning ($20\text{--}40\ \text{kHz}$) clears blind holes; acid pickling ($\text{HCl}$, $\text{H}_2\text{SO}_4$) strips steel scale.
- **Electroplating vs. electroless plating:** Electroplating makes the workpiece the **cathode (-)** to reduce $\text{M}^{n+} + n e^- \to \text{M(s)}$ (Zn, Ni, hard chrome $65\text{--}70\ \text{HRC}$, Cu, Sn). Throwing power is low for Cr ($\eta_c \approx 12\text{--}20\%$) and high for Ni ($94\text{--}98\%$) and acid Cu ($98\text{--}100\%$). Electroless plating uses chemical reduction ($\text{NaH}_2\text{PO}_2$ for $\text{Ni-P}$) without current, plating blind bores and sensitized plastics uniformly.

![[d4b-8-electroplating-anodizing.png|420]]
*Electroplating, anodizing, PVD, and CVD comparison. Groover, Ch. 28; Kalpakjian & Schmid, Ch. 34.*

- **Anodizing and conversion coatings:** Anodizing wires aluminum as the **anode (+)** in $\text{H}_2\text{SO}_4$ to grow porous $\text{Al}_2\text{O}_3$ (Type II $5\text{--}25\ \mu\text{m}$ dyed/sealed; Type III hardcoat $25\text{--}100\ \mu\text{m}$, $60\text{--}65\ \text{HRC}$). Conversion coatings: phosphating (Zn/Fe paint base; Mn oil retention on gears), chromating ($\text{Cr}^{3+}$ replacing $\text{Cr}^{6+}$), and black oxide ($\text{Fe}_3\text{O}_4$, $<2\ \mu\text{m}$).
- **Hot-dip galvanizing:** Immerses steel in molten Zn ($\sim 450\ {}^\circ\text{C}$, $50\text{--}150\ \mu\text{m}$) for barrier and sacrificial cathodic protection.
- **PVD vs. CVD:** PVD (evaporation, sputtering, arc) runs in vacuum at $200\text{--}500\ {}^\circ\text{C}$, line-of-sight, $1\text{--}5\ \mu\text{m}$ ($\text{TiN}$, $\text{TiAlN}$), safe for HSS. CVD reacts precursor gases at $800\text{--}1{,}100\ {}^\circ\text{C}$, conformal in bores, $5\text{--}15\ \mu\text{m}$ ($\text{TiC}/\text{Al}_2\text{O}_3/\text{TiN}$), mainly for carbides.
- **Thermal spraying and powder coating:** Thermal spray keeps bulk parts $<200\ {}^\circ\text{C}$: flame ($50\text{--}150\ \text{m/s}$, $10\text{--}15\%$ porosity), arc wire (Zn/Al), plasma ($>10{,}000\ \text{K}$, ceramic TBCs), HVOF ($>1{,}000\ \text{m/s}$, $<1\%$ porosity $\text{WC-Co}$). Powder coating electrostatically sprays dry resin ($40\text{--}100\ \text{kV}$) and bakes at $160\text{--}210\ {}^\circ\text{C}$ ($50\text{--}125\ \mu\text{m}$, zero VOC, $95\text{--}98\%$ recovery).
- **Automation classes:** Fixed ($>10{,}000\text{--}10^6/\text{yr}$, low variety, transfer lines); programmable ($100\text{--}10{,}000/\text{yr}$, high variety, CNC/robots, changeover downtime); flexible ($1{,}000\text{--}20{,}000/\text{yr}$, soft variety, FMS/GT cells, near-zero changeover).

![[d4b-8-automation-robots.png|420]]
*Automation selection bands and robot accuracy vs. repeatability. Groover, Ch. 36 and 38.*

- **Industrial robots (6 DOF):** Three arm joints position the wrist and three wrist joints (roll, pitch, yaw) orient the tool: Cartesian (PPP), Cylindrical (RPP), Polar (RRP), Articulated (RRR, welding/painting), and SCARA (RRP, horizontal compliance, vertical stiffness for peg-in-hole assembly).
- **AGVs, AS/RS, GT, FMS, CIM, Industry 4.0:** AGVs are driverless carts (wire, laser, SLAM). AS/RS uses narrow-aisle S/R machines (dual-command cuts travel $30\text{--}40\%$). Group Technology (Opitz/MICLASS, Production Flow Analysis) groups part families in U-shaped cells; out-of-block entries are exceptional operations. FMS links CNCs, CMMs, ATC/APC, and AGVs/AS/RS under one supervisory computer. CIM integrates CAD, CAPP, CAM/FMS, and ERP; Industry 4.0 adds CPS, IIoT predictive maintenance, and Digital Twins.

![[d4b-8-gt-fms-cim.png|420]]
*GT clustered matrix and FMS/CIM/Industry 4.0 hierarchy. Groover, Ch. 38 and 39.*

- **SPC and control charts:** Common causes are natural random scatter (in control); assignable causes shift mean or spread. Variables charts: $\bar{X}$ and $R$ ($n \le 10$, else $s$). Attributes charts: $p$ (fraction defective, binomial) and $c$ (defects per constant unit, Poisson; $u$ if unit size varies). Western Electric rules flag 7 or 8 points on one side of $CL$, 6 monotonic points, or 2 of 3 beyond $2\sigma$ on one side.

![[d4b-8-spc-xbar-r-charts.png|420]]
*In-control $\bar{X}$ and $R$ charts ($n=5$, $k=10$). Montgomery, Ch. 6.*

- **Capability and Six Sigma:** $C_p$ compares tolerance width to $6\sigma$; $C_{pk}$ measures distance from $\mu$ to the nearest limit ($C_{pk} \le C_p$). Benchmarks: $C_{pk} = 1.00$ ($3\sigma$, $2{,}700\ \text{ppm}$), $1.33$ ($4\sigma$, industrial minimum), $C_p = 2.00$ ($6\sigma$ short-term; with $\pm 1.5\sigma$ drift, $4.5\sigma$ margin, $C_{pk} = 1.50$, $3.4\ \text{DPMO}$).

![[d4b-8-capability-cp-cpk.png|420]]
*Effect of centering and spread on $C_p$, $C_{pk}$, and scrap tails. Montgomery, Ch. 8.*

- **Lean (TPS) and Six Sigma:** TPS pillars are JIT and Jidoka (stop on defect). Seven wastes (TIMWOOD): Transportation, Inventory, Motion, Waiting, Overproduction (worst), Over-processing, Defects. Tools: Kanban pull cards, Kaizen, 5S (Sort, Set in order, Shine, Standardize, Sustain), SMED (convert internal to external setup, $<10\ \text{min}$), Poka-Yoke (mistake-proofing). Six Sigma loop: Define, Measure, Analyze, Improve, Control (DMAIC).

## 2. Formulas

**Electroplating (Faraday's Laws)**

$$m = \frac{\eta_c I t M}{n F} = \eta_c Z I t \qquad J = \frac{I}{A} \qquad \delta = \frac{m}{\rho A} = \frac{\eta_c J t M}{\rho n F}$$

$m$ ($\text{g}$), $\eta_c$ efficiency, $I$ ($\text{A}$), $t$ ($\text{s}$), $M$ ($\text{g/mol}$), $n$ valence, $F = 96{,}485\ \text{C/mol}$, $\rho$ ($\text{g/cm}^3$), $A$ ($\text{cm}^2$, $1\ \text{dm}^2 = 100\ \text{cm}^2$), $\delta$ ($\text{cm}$, $\times 10^4$ for $\mu\text{m}$).

**Industrial Robotics**

$$CR_1 = \frac{L_r}{2^B - 1} \approx \frac{L_r}{2^B} \qquad \text{Accuracy} = \frac{1}{2} CR_1 + 3\sigma_{\text{mech}} \qquad \text{Repeatability} = \pm 3\sigma_{\text{mech}}$$

$L_r$ axis range ($\text{mm}$), $B$ encoder bits, $CR_1$ control resolution ($\text{mm}$), $\sigma_{\text{mech}}$ scatter ($\text{mm}$).

**SPC and Capability**

$$UCL_R = D_4 \bar{R} \quad LCL_R = D_3 \bar{R} \quad UCL_{\bar{X}}, LCL_{\bar{X}} = \bar{\bar{X}} \pm A_2 \bar{R} \quad \hat{\sigma} = \frac{\bar{R}}{d_2}$$

$$UCL_p, LCL_p = \bar{p} \pm 3\sqrt{\frac{\bar{p}(1-\bar{p})}{n}} \qquad UCL_c, LCL_c = \bar{c} \pm 3\sqrt{\bar{c}}$$

$$C_p = \frac{USL - LSL}{6\sigma} \qquad C_{pk} = \min!\left(\frac{USL - \mu}{3\sigma},\ \frac{\mu - LSL}{3\sigma}\right)$$

Clamp negative $LCL$ to $0$; $u$-chart uses $\bar{u} \pm 3\sqrt{\bar{u}/n_i}$. Constants: $n=4$ ($A_2=0.729, d_2=2.059, D_3=0, D_4=2.282$); $n=5$ ($0.577, 2.326, 0, 2.114$); $n=6$ ($0.483, 2.534, 0, 2.004$); $n=7$ ($0.419, 2.704, 0.076, 1.924$); $n=10$ ($0.308, 3.078, 0.223, 1.777$).

**Lean Operations**

$$N_{\text{kan}} = \left\lceil \frac{D L (1 + \alpha)}{C} \right\rceil \qquad WIP_{\max} = N_{\text{kan}} C \qquad WIP_{\text{avg}} = \lambda L$$

$D$ demand rate, $L$ lead time (matching units), $\alpha$ safety factor, $C$ tote size, $\lambda$ throughput.

## 3. Worked answers

**1. Nickel electroplating.** Pin $D=25\ \text{mm}$, $L=80\ \text{mm}$ (ends masked), Ni ($M=58.69\ \text{g/mol}$, $n=2$, $\rho=8.90\ \text{g/cm}^3$), $I=12.0\ \text{A}$, $t=35\ \text{min}$, $\eta_c=0.94$.

- $A = \pi(2.5\ \text{cm})(8.0\ \text{cm}) = 62.832\ \text{cm}^2 = 0.62832\ \text{dm}^2$
- $J = 12.0\ \text{A}/0.62832\ \text{dm}^2 = 19.10\ \text{A/dm}^2$, $t = (35\ \text{min})(60\ \text{s/min}) = 2{,}100\ \text{s}$
- $m = \frac{(0.94)(12.0\ \text{A})(2{,}100\ \text{s})(58.69\ \text{g/mol})}{(2)(96{,}485\ \text{C/mol})} = 7.2045\ \text{g}$
- $\delta = \frac{7.2045\ \text{g}}{(8.90\ \text{g/cm}^3)(62.832\ \text{cm}^2)} \times 10^4\ \mu\text{m/cm} = 128.8\ \mu\text{m}$
- $\boxed{A=62.83\ \text{cm}^2,\ J=19.10\ \text{A/dm}^2,\ m=7.20\ \text{g},\ \delta=128.8\ \mu\text{m}}$

**2. Robot positioning.** $L_r=1{,}200\ \text{mm}$, $B=12\ \text{bits}$, $\sigma_{\text{mech}}=0.045\ \text{mm}$.

- $N_{\text{pts}} = 2^{12} = 4{,}096$ ($4{,}095\ \text{intervals}$), $CR_1 = 1{,}200\ \text{mm}/4{,}095 = 0.2930\ \text{mm}$
- $\text{Accuracy} = 0.5(0.2930\ \text{mm}) + 3(0.045\ \text{mm}) = 0.2815\ \text{mm}$
- $\text{Repeatability} = \pm 3(0.045\ \text{mm}) = \pm 0.1350\ \text{mm}$
- $\boxed{CR_1=0.293\ \text{mm},\ \text{Accuracy}=0.282\ \text{mm},\ \text{Repeatability}=\pm 0.135\ \text{mm}}$

**3. $\bar{X}$ and $R$ charts.** $k=10$, $n=5$, $\sum\bar{X}_i=250.0220\ \text{mm}$, $\sum R_i=0.1580\ \text{mm}$, $A_2=0.577$, $D_3=0$, $D_4=2.114$.

- $\bar{\bar{X}} = 250.0220/10 = 25.0022\ \text{mm}$, $\bar{R} = 0.1580/10 = 0.0158\ \text{mm}$
- $UCL_R = (2.114)(0.0158\ \text{mm}) = 0.0334\ \text{mm}$, $LCL_R = 0\ \text{mm}$ (all $R_i \le 0.0190\ \text{mm}$, in control)
- $UCL_{\bar{X}} = 25.0022 + (0.577)(0.0158) = 25.0113\ \text{mm}$, $LCL_{\bar{X}} = 25.0022 - 0.00912 = 24.9931\ \text{mm}$
- $\boxed{R\text{: }[0, 0.0334]\ \text{mm};\ \bar{X}\text{: }[24.9931, 25.0113]\ \text{mm}\ (CL=25.0022\ \text{mm})}$

**4. Capability and mean shift.** $\bar{\bar{X}}=25.0022\ \text{mm}$, $\bar{R}=0.0158\ \text{mm}$, $d_2=2.326$, $LSL=24.970\ \text{mm}$, $USL=25.030\ \text{mm}$, $\mu_{\text{shift}}=25.012\ \text{mm}$.

- $\hat{\sigma} = 0.0158\ \text{mm}/2.326 = 0.006793\ \text{mm}$, $C_p = (25.030-24.970)/[6(0.006793)] = 1.472$
- $C_{pk,\text{base}} = \min!\left(\frac{25.030-25.0022}{3(0.006793)},\ \frac{25.0022-24.970}{3(0.006793)}\right) = \min(1.364, 1.580) = 1.364$
- Shifted: $C_p = 1.472$; $C_{pk,\text{shift}} = \min(0.883, 2.061) = 0.883$
- $z_u = (25.030-25.012)/0.006793 = +2.650 \implies P(Z>2.650) = 0.004026 = 4{,}026\ \text{DPMO}$ ($z_l=-6.183$, negligible)
- $\boxed{\hat{\sigma}=0.00679\ \text{mm},\ C_p=1.47,\ C_{pk,\text{base}}=1.36;\ \text{shifted: } C_{pk}=0.88,\ 4{,}026\ \text{DPMO}}$

**5. Kanban and Little's Law.** $D=240\ \text{units/day}$ ($8\ \text{h}$, $\lambda=30\ \text{units/h}$), $C=20\ \text{units}$; before SMED $L_1=0.50\ \text{day}$ ($4.0\ \text{h}$), $\alpha_1=0.15$; after $L_2=0.20\ \text{day}$ ($1.6\ \text{h}$), $\alpha_2=0.10$.

- Before: $N_{\text{kan},1} = \lceil(240)(0.50)(1.15)/20\rceil = \lceil 6.900\rceil = 7\ \text{cards}$, $WIP_{\max,1}=140$, $WIP_{\text{avg},1}=(30)(4.0)=120.0\ \text{units}$
- After: $N_{\text{kan},2} = \lceil(240)(0.20)(1.10)/20\rceil = \lceil 2.640\rceil = 3\ \text{cards}$, $WIP_{\max,2}=60$, $WIP_{\text{avg},2}=(30)(1.6)=48.0\ \text{units}$ ($60\%$ drop)
- $\boxed{\text{Before: }7\ \text{cards}, WIP_{\max}=140, WIP_{\text{avg}}=120.0;\ \text{After: }3\ \text{cards}, WIP_{\max}=60, WIP_{\text{avg}}=48.0\ \text{units}}$

## 4. Traps

- **Polarity:** Workpiece is **cathode (-)** in electroplating, **anode (+)** in aluminum anodizing.
- **Shot peening vs. grit blasting:** Spherical shot builds compressive fatigue life; angular grit strips scale and can cut micro-notches.
- **PVD vs. CVD temperature:** Thermal CVD ($800\text{--}1{,}100\ {}^\circ\text{C}$) softens tempered HSS ($\sim 540\text{--}560\ {}^\circ\text{C}$); use PVD ($200\text{--}500\ {}^\circ\text{C}$) for HSS and CVD for carbides.
- **Hydrogen embrittlement:** High-strength steels ($\text{UTS}>1{,}000\ \text{MPa}$) need baking at $190\text{--}210\ {}^\circ\text{C}$ ($2\text{--}24\ \text{h}$) after pickling or plating.
- **Faraday slips and throwing power:** Convert $t$ to **seconds** and include $n$ ($\text{Ni}^{2+}=2$, $\text{Cr}^{6+}=6$, $\text{Ag}^+=1$) and $\eta_c$. Use electroless plating for uniform blind-bore thickness.
- **Programmable vs. flexible automation:** Programmable stops for batch changeover; flexible (FMS) runs mixed styles with near-zero downtime.
- **Accuracy vs. repeatability:** Repeatability ($\pm 3\sigma_{\text{mech}}$) is always tighter than accuracy ($\frac{1}{2}CR_1 + 3\sigma_{\text{mech}}$).
- **$R$ before $\bar{X}$ and no $USL/LSL$ on $\bar{X}$:** Check $R$ control first; never plot individual-part $USL/LSL$ on a subgroup-mean $\bar{X}$ chart.
- **$p$-chart vs. $c$-chart:** $p$ uses $\sqrt{\bar{p}(1-\bar{p})/n}$; $c$ uses $\sqrt{\bar{c}}$. Clamp negative $LCL$ to $0$.
- **$C_p$ vs. $C_{pk}$ and $3.4\ \text{DPMO}$:** $C_p$ divides by $6\sigma$; $C_{pk}$ divides by $3\sigma$ to the nearest limit. Six Sigma $3.4\ \text{DPMO}$ assumes a $\pm 1.5\sigma$ shift ($4.5\sigma$ tail).
- **Kanban rounding and units:** Always round $N_{\text{kan}}$ **up** and match the time units of $D$ and $L$.
