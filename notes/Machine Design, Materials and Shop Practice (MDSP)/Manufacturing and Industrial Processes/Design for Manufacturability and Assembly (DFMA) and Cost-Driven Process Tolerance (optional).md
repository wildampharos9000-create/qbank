---
type: reading-pack
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
subtopic:
  - "Design for manufacturability and assembly"
  - "Cost-driven tolerance allocation"
concepts:
  - Boothroyd-Dewhurst alpha and beta rotational symmetry and handling penalties
  - DFA redesign vs. tooling capital break-even economics
  - Process-specific DFM geometry rules (injection molding cooling, sheet-metal bending, CNC tool deflection)
  - Empirical cost-tolerance functions (reciprocal power and exponential models)
  - Optimal tolerance allocation via Lagrange multipliers (worst-case and RSS)
  - Modified RSS with process capability and mean shift
  - Taguchi quadratic quality loss function and economic tolerance design
  - ASME Y14.5 virtual condition, bonus tolerance, and floating vs. fixed fastener formulas
sources:
  - "Boothroyd, Dewhurst, and Knight, Product Design for Manufacture and Assembly, 3rd ed., Ch. 1 to 4, 8, 9"
  - "Groover, Fundamentals of Modern Manufacturing, Ch. 39, 40"
  - "Kalpakjian and Schmid, Manufacturing Engineering and Technology, Ch. 35, 36, 40"
  - "Chase and Greenwood, Design Issues in Mechanical Tolerance Analysis, ASME Manufacturing Review, Vol. 1, No. 1 (1988)"
  - "Taguchi, Elsayed, and Hsiang, Quality Engineering in Production Systems, Ch. 2, 3"
  - "ASME Y14.5-2018, Dimensioning and Tolerancing (Virtual Condition and Fastener Formulas)"
status: unread
board-subject: MD
tags:
  - manufacturing
  - dfma
  - tolerance-allocation
  - taguchi-loss
  - gdt
  - optional-reading
needs:
  - "[[Production Systems and Process Selection]]"
  - "[[Tolerances and Manufacturing Allowances]]"
---

# Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional)

> [!abstract] Overview
> - **Section 1 (Quantitative DFA Mechanics and Tooling Economics):** extends the minimum part count ($N_{\min}$) and design efficiency ($E_{\text{ma}}$) models from [[Production Systems and Process Selection]] into Boothroyd-Dewhurst rotational symmetry ($\alpha, \beta$), insertion penalties, and the capital break-even between assembly labor savings and multi-cavity tooling cost.
> - **Section 2 (Process-Specific DFM Geometry and Cycle-Time Physics):** connects injection-molding cooling time ($t_c \propto h^2$), rib-to-wall ratios, sheet-metal bend-radius and hole-clearance limits, and CNC end-mill cantilever deflection ($\delta \propto L^3/D^4$) directly to unit manufacturing cost.
> - **Section 3 (Cost-Driven Tolerance Allocation):** formulates tolerance synthesis as a constrained optimization problem using empirical cost-tolerance curves and Lagrange multipliers under worst-case, RSS, and mean-shifted ($C_{pk}$) limits.
> - **Section 4 (Taguchi Quadratic Quality Loss):** replaces the binary goal-post model with Taguchi's continuous loss function $L(y) = k(y - m)^2$ to decide when tighter tolerances or re-centering pay back financially.
> - **Section 5 (GD&T Virtual Condition and Fastener Assembly Formulas):** applies ASME Y14.5 Maximum Material Condition (MMC) bonus tolerances and virtual-condition boundaries to size floating and fixed fastener clearances.
> - **Worked examples:** five complete quantitative problems covering DFA tooling payback, molding cooling-time reduction and CNC tool deflection, Lagrange tolerance allocation, Taguchi expected loss, and floating/fixed fastener sizing, all verified in Python.

**Sources.** This optional deep-dive synthesizes Geoffrey Boothroyd, Peter Dewhurst, and Winston A. Knight, *Product Design for Manufacture and Assembly* (3rd ed., Ch. 1 to 4, 8, 9); Mikell P. Groover, *Fundamentals of Modern Manufacturing* (Ch. 39, 40); Serope Kalpakjian and Steven R. Schmid, *Manufacturing Engineering and Technology* (Ch. 35, 36, 40); K. W. Chase and W. H. Greenwood, *Design Issues in Mechanical Tolerance Analysis* (ASME *Manufacturing Review*, 1988); Genichi Taguchi, E. A. Elsayed, and T. C. Hsiang, *Quality Engineering in Production Systems* (Ch. 2, 3); and *ASME Y14.5-2018* (Virtual Condition and Fastener Formulas).

**How to read this pack.** Sections 1 and 2 connect physical hardware geometry to assembly time and cycle cost. Sections 3, 4, and 5 carry the quantitative synthesis tools (Lagrange tolerance allocation, Taguchi loss, and ASME Y14.5 fastener formulas) condensed into the 3-Minute Solving Guide.

**Assumed background.** Basic DFMA ($N_{\min}$, $E_{\text{ma}}$, poka-yoke, 3-2-1 datums), break-even equations, and process capability indices ($C_p, C_{pk}$) come from [[Production Systems and Process Selection]]. Limits, fits, ISO 286 IT grades, linear stack-up, and basic GD&T feature control frames come from [[Tolerances and Manufacturing Allowances]].

> [!info] Notation used in this pack
> | Symbol | Meaning | Typical Units |
> |---|---|---|
> | $\alpha,\ \beta$ | End-to-end and insertion-axis rotational symmetry angles | $\text{deg}$ ($^\circ$) |
> | $t_m,\ E_{\text{ma}}$ | Total manual assembly time, DFA design efficiency | $\text{s}$, $\%$ |
> | $C_{\text{tool}},\ Q_{\text{BE}}$ | Tooling capital investment, break-even production quantity | $\text{USD}$, $\text{units}$ |
> | $t_c,\ h$ | Polymer/casting cooling time, maximum wall thickness | $\text{s}$, $\text{mm}$ |
> | $R_{\min},\ t$ | Minimum internal sheet-metal bend radius, sheet thickness | $\text{mm}$ |
> | $\delta,\ L,\ D$ | Milling cutter tip deflection, overhang length, cutter diameter | $\text{mm}$ |
> | $t_i,\ T_{\text{asm}}$ | Component bilateral half-tolerance, total assembly tolerance | $\text{mm}$ |
> | $C_i(t_i),\ a_i,\ b_i,\ k_i$ | Cost-tolerance function and empirical curve constants | $\text{USD/part}$ |
> | $L(y),\ k,\ m,\ \Delta_0$ | Taguchi quality loss, loss coefficient, target, functional tolerance | $\text{USD/unit}$, $\text{mm}$ |
> | $H_{\text{MMC}},\ F_{\text{MMC}},\ VC$ | Hole MMC, fastener MMC, virtual condition boundary | $\text{mm}$ |

---

## 1. Quantitative DFA Mechanics and Tooling Economics

On a manual assembly bench, an operator reaches into a parts bin, picks up a component, rotates it in two planes until it matches the mating fixture, and inserts or fastens it. Every awkward geometric feature adds measurable seconds to that cycle. While [[Production Systems and Process Selection]] introduced the three-question test for theoretical minimum part count ($N_{\min}$) and the $3\ \text{s}$ baseline for DFA Design Efficiency ($E_{\text{ma}}$), real DFMA engineering estimates actual handling and insertion times directly from part geometry and weighs those labor savings against the capital cost of consolidated tooling *(Boothroyd, Dewhurst, and Knight, Ch. 3)*.

### 1.1 Boothroyd-Dewhurst $\alpha$ and $\beta$ Symmetry and Handling Penalties

Before an operator can insert a part, they must orient it so its features align with the mating subassembly. Boothroyd and Dewhurst classify rotational symmetry using two angles about orthogonal axes *(Boothroyd et al., Ch. 3)*:

> [!info] Rotational Symmetry Angles ($\alpha$ and $\beta$)
> - **$\alpha$ (end-to-end symmetry):** the smallest angle through which a part must be rotated about an axis **perpendicular** to the insertion axis before it repeats its orientation. A cylinder with identical ends has $\alpha = 180^\circ$; a headed bolt has $\alpha = 360^\circ$.
> - **$\beta$ (axial symmetry):** the smallest angle through which a part must be rotated **about** its own insertion axis before it repeats its orientation. A plain round pin has $\beta = 0^\circ$; a square bar has $\beta = 90^\circ$; a plate with one off-center tab has $\beta = 360^\circ$.

As total orientation angle $(\alpha + \beta)$ increases, average manual handling time rises from roughly $1.1\text{ s}$ for a fully symmetric sphere or pin ($\alpha + \beta = 0^\circ$) to $2.0\text{ to }2.5\text{ s}$ for an asymmetric bracket ($\alpha + \beta = 720^\circ$). Additional physical penalties accumulate when parts **nest or tangle** in bulk bins (open-ended helical springs, split lock washers, circlips), **flex or deform** during grasping (loose rubber O-rings, ribbon cables), or fall outside comfortable manual dimensions (thickness $< 0.25\ \text{mm}$ or mass $> 4.5\ \text{kg}$ requiring two-hand or hoist handling) *(Boothroyd et al., Ch. 3)*.

![[dfma-01-symmetry-alpha-beta.webp|560]]
*Figure 1. Rotational symmetry and poka-yoke geometry: (a) symmetric pin ($\alpha=0^\circ, \beta=0^\circ$) requires zero orientation; (b) near-symmetric plate with a small hole offset forces slow visual inspection; (c) deliberate keying tab makes reversed assembly physically impossible.*

> [!tip] Quick fact
> Total symmetry angle is $(\alpha + \beta)$, bounded between $0^\circ$ and $720^\circ$. Parts that are nearly symmetric (such as a rectangular plate with a $1.5\ \text{mm}$ hole offset) carry the highest manual inspection penalty because operators must squint to verify orientation before insertion. *(Boothroyd et al., Ch. 3)*

### 1.2 Insertion penalties and fastening hierarchy

Once oriented, the part must be located and secured. Insertion time rises sharply whenever the design lacks **self-locating lead-in chamfers** (adding $1.5\text{ to }3.0\text{ s}$ of alignment fumbling), requires **holding down** the part while driving a separate fastener (adding $3.0\text{ to }5.0\text{ s}$), or restricts tool access and operator vision.

| Fastening / Joining Method | Typical Manual Time ($\text{s}$) | Key DFA Advantage or Penalty |
|---|---|---|
| Integral snap-fit (molded cantilever) | $2.0\text{ to }3.5$ | Eliminates separate fastener; self-locating |
| Press / interference fit (arbor or fixture) | $2.5\text{ to }4.0$ | Fast cycle; requires controlled IT6/IT7 bore |
| Power-driven self-tapping screw | $6.0\text{ to }9.0$ | High driver speed; thread stripping risk in plastic |
| Machine screw + flat washer + nut | $10.0\text{ to }15.0$ | Two-hand access, separate loose washer handling |

*(Values summarized from Boothroyd, Dewhurst, and Knight, Ch. 3.)*

### 1.3 Part Consolidation vs. Tooling Capital Break-Even

Consolidating six stamped brackets and screws into a single die-cast aluminum housing or injection-molded polymer chassis slashes $t_m$ and drives $E_{\text{ma}}$ upward. That consolidation is not free: a complex multi-cavity mold with side-action cores can cost three to ten times as much as simple blanking and bending dies. A DFMA redesign is economically justified only when total production volume $Q$ exceeds the **tooling break-even quantity ($Q_{\text{BE}}$)** *(Boothroyd et al., Ch. 1, 8)*:

$$Q_{\text{BE}} = \frac{C_{\text{tool,new}} - C_{\text{tool,orig}}}{\left(C_{\text{part,orig}} + C_{\text{assy,orig}}\right) - \left(C_{\text{part,new}} + C_{\text{assy,new}}\right)}$$

where $C_{\text{assy}} = (t_m / 3{,}600) \times R_{\text{labor}}$ converts assembly time in seconds to direct labor cost per unit at labor rate $R_{\text{labor}}$ ($\text{USD/h}$).

> [!example] Worked Example 1. DFA Efficiency Audit and Tooling Break-Even Volume
> An industrial controller enclosure currently uses 14 separate parts: a sheet-metal base (1), PCB assembly (1), 4 plastic standoffs (4), 4 M3 standoff screws (4), a top cover (1), and 3 cover screws (3). Total manual assembly time is $t_m = 94\ \text{s}$, total purchased and fabricated part cost is $\text{USD } 4.85/\text{unit}$, and simple sheet-metal tooling costs $C_{\text{tool,orig}} = \text{USD } 12{,}000$.
>
> A DFMA redesign molds integral snap-fit PCB bosses and cover latches directly into an ABS housing, reducing the assembly to 4 parts (base, PCB, molded cover, and 1 security screw), all of which pass the three $N_{\min}$ criteria ($N_{\min} = 4$). The new assembly time is $t_m' = 22\ \text{s}$, part cost drops to $\text{USD } 3.40/\text{unit}$, and the injection mold costs $C_{\text{tool,new}} = \text{USD } 42{,}000$. At an assembly labor rate of $\text{USD } 30.00/\text{h}$ and annual demand $Q = 25{,}000\ \text{units/yr}$, determine: (a) original and redesigned DFA efficiency ($E_{\text{ma}}, E_{\text{ma}}'$); (b) total unit cost before and after redesign; and (c) tooling break-even quantity $Q_{\text{BE}}$ and Year 1 net savings.
>
> **Basis.** Boothroyd-Dewhurst $3\ \text{s}$ ideal part baseline; straight-line tooling payback without discounting.
>
> **Step 1. Compute DFA Design Efficiency**
> $$E_{\text{ma}} = \frac{3\ \text{s} \times N_{\min}}{t_m} \times 100\% = \frac{3 \times 4}{94} \times 100\% = 12.77\%$$
> $$E_{\text{ma}}' = \frac{3\ \text{s} \times N_{\min}}{t_m'} \times 100\% = \frac{3 \times 4}{22} \times 100\% = 54.55\%$$
>
> **Step 2. Compute Assembly Labor Cost and Total Unit Cost**
> $$C_{\text{assy,orig}} = \left(\frac{94\ \text{s}}{3{,}600\ \text{s/h}}\right)(\text{USD } 30.00/\text{h}) = \text{USD } 0.7833/\text{unit}$$
> $$C_{\text{unit,orig}} = 4.85 + 0.7833 = \text{USD } 5.6333/\text{unit}$$
> $$C_{\text{assy,new}} = \left(\frac{22\ \text{s}}{3{,}600\ \text{s/h}}\right)(\text{USD } 30.00/\text{h}) = \text{USD } 0.1833/\text{unit}$$
> $$C_{\text{unit,new}} = 3.40 + 0.1833 = \text{USD } 3.5833/\text{unit}$$
> $$\Delta C_{\text{unit}} = 5.6333 - 3.5833 = \text{USD } 2.0500/\text{unit}$$
>
> **Step 3. Compute Tooling Break-Even and Year 1 Net Savings**
> $$\Delta C_{\text{tool}} = 42{,}000 - 12{,}000 = \text{USD } 30{,}000$$
> $$Q_{\text{BE}} = \frac{30{,}000}{2.0500} = 14{,}634.1 \approx 14{,}635\ \text{units}$$
> $$\text{Net Savings}_{\text{Yr 1}} = (25{,}000)(\text{USD } 2.0500) - \text{USD } 30{,}000 = \text{USD } 21{,}250.00$$
>
> > [!success] Answer
> > (a) DFA efficiency increases from **$12.77\%$** to **$54.55\%$**; (b) unit cost drops from **$\text{USD } 5.633/\text{unit}$** to **$\text{USD } 3.583/\text{unit}$** (saving $\text{USD } 2.050/\text{unit}$); (c) tooling breaks even at **$14{,}635\ \text{units}$**, yielding **$\text{USD } 21{,}250$** net savings in Year 1.

---

## 2. Process-Specific DFM Geometry and Cycle-Time Physics

Once DFA eliminates unnecessary parts, **Design for Manufacture (DFM)** shapes each surviving component so its geometry matches the physics of the chosen forming, molding, or cutting process *(Boothroyd et al., Ch. 4, 8, 9; Kalpakjian and Schmid, Ch. 40)*.

### 2.1 Injection molding and die casting: thermal diffusion and sink prevention

When molten polymer or liquid aluminum enters a water-cooled steel mold, heat must conduct from the core of the thickest wall section to the mold surface before the ejector pins can push the part out without warping. By 1D transient heat conduction, cooling time $t_c$ scales with the **square of maximum wall thickness ($h^2$)** *(Boothroyd et al., Ch. 8)*:

$$t_c \propto \frac{h^2}{\pi^2 \alpha_{\text{th}}} \ln\left(\frac{4}{\pi} \frac{T_{\text{melt}} - T_{\text{mold}}}{T_{\text{eject}} - T_{\text{mold}}}\right)$$

where $\alpha_{\text{th}}$ is thermal diffusivity and $T_{\text{melt}}, T_{\text{mold}}, T_{\text{eject}}$ are melt, mold, and ejection temperatures. Doubling a wall or boss thickness from $3\ \text{mm}$ to $6\ \text{mm}$ quadruples cooling time, turning an inexpensive $19\ \text{s}$ molding cycle into a $40\ \text{s}$ cycle. Furthermore, localized thick junctions shrink volumetrically more than adjacent thin walls as they solidify, pulling the outer surface inward to leave visible **sink marks** or internal shrinkage voids.

To maintain stiffness without thick sections, designers **core out heavy bosses** to keep wall thickness uniform and add **structural ribs** whose base thickness is **$0.5\,t_{\text{wall}}\text{ to }0.6\,t_{\text{wall}}$** with **$1^\circ\text{ to }3^\circ$ draft angles** on all vertical faces perpendicular to the parting plane so parts release cleanly without galling *(Boothroyd et al., Ch. 8)*. Undercuts that block straight mold opening require sliding side-action cores; each slide adds $\text{USD } 5{,}000\text{ to }25{,}000$ to die cost.

![[dfma-02-dfm-geometry-rules.webp|560]]
*Figure 2. Process-specific DFM geometry rules: (a) coring thick molding bosses into $0.5t\text{ to }0.6t$ ribs prevents sink marks and cuts cooling time as $h^2$; (b) sheet-metal bend radii and hole clearances prevent cracking and oval distortion; (c) CNC pocket corner radii larger than tool radius reduce cantilever deflection.*

### 2.2 Sheet-metal stamping and press-brake bending

During a $90^\circ$ V-die bend, material on the outer radius stretches in tension while material on the inner radius compresses, separated by an unstretched **neutral axis** located at fraction $K \approx 0.33\text{ to }0.50$ of sheet thickness $t$ from the inner face *(Kalpakjian and Schmid, Ch. 16)*. If the specified inside bend radius $R$ is smaller than the material's **minimum bend radius ($R_{\min}$)**, outer-fiber tensile strain exceeds fracture ductility and the bend cracks along its outer crease.

| Sheet-Metal DFM Feature | Standard Design Rule | Physical Failure Prevented |
|---|---|---|
| Inside bend radius ($R_{\min}$) | $\ge 1.0\,t$ (mild steel), $\ge 1.5\text{ to }2.0\,t$ (Al / stainless) | Outer-fiber tensile cracking |
| Hole edge to bend tangent line | $\ge 2.0\,t$ (plus $R$) | Hole oval distortion during bending |
| Hole edge to sheet edge | $\ge 1.5\,t$ | Edge bulging or shear tear-out |
| Minimum flange length | $\ge 3.0\,t$ (to $4.0\,t$ over V-die) | Slipping off press-brake die shoulders |
| Minimum punched hole diameter | $\ge 1.0\,t$ | Punch buckling and shear fracture |

*(Rules summarized from Kalpakjian and Schmid, Ch. 16, 40; Boothroyd et al., Ch. 9.)*

> [!tip] Quick fact
> Always orient sheet-metal bends **perpendicular** to the rolling grain direction when tight radii are unavoidable; bending parallel to rolling direction lowers ductility and promotes cracking along grain boundaries.

### 2.3 CNC Milling and Turning: Tool Deflection and Setup Minimization

An end mill projecting length $L$ from its collet behaves as a cylindrical cantilever beam of diameter $D$ under radial cutting force $F$ *(Groover, Ch. 22; Boothroyd et al., Ch. 6)*:

$$\delta = \frac{F L^3}{3 E I} = \frac{64 F L^3}{3 \pi E D^4}$$

Because tip deflection scales with **$L^3 / D^4$**, reducing pocket depth-to-cutter-diameter ratio ($L/D$) or stepping up cutter diameter $D$ cuts deflection and chatter by the fourth power of diameter. Designing a square internal pocket corner ($R = 0$) is impossible with a rotating end mill; specifying an exact tool-radius corner ($R_{\text{corner}} = R_{\text{tool}}$) forces the cutter to bury $180^\circ$ in the corner and spikes radial engagement and chatter. Specifying **$R_{\text{corner}} \ge 1.1\,R_{\text{tool}}\text{ to }1.25\,R_{\text{tool}}$** lets the tool sweep smoothly around the corner at full feed rate. Every additional machine setup (flipping the part to machine a sixth face) adds clamping time and datum re-zeroing error, so high-DFM machined parts group features onto at most two or three orthogonal access directions.

> [!example] Worked Example 2. Molding Cooling-Time Reduction and CNC Cutter Deflection
> **(a)** An ABS housing currently has a solid $6.0\ \text{mm}$ thick mounting boss that controls mold cooling time at $t_{c,1} = 28.0\ \text{s}$, plus $12.0\ \text{s}$ of fixed injection, mold-open, and ejection time ($40.0\ \text{s}$ total cycle). Coring the boss and adding $0.5\,t$ ribs reduces the governing wall thickness from $h_1 = 6.0\ \text{mm}$ to $h_2 = 3.0\ \text{mm}$ without changing melt or mold temperatures. At a molding machine rate of $\text{USD } 60.00/\text{h}$, find the new cycle time, percentage cycle reduction, and molding cost saved per part.
> **(b)** A $30\ \text{mm}$ deep CNC pocket in 6061-T6 aluminum requires internal corner radii. Compare the radial deflection of a $\varnothing 6\ \text{mm}$ end mill ($R_{\text{corner}} = 3.2\ \text{mm}$) against a $\varnothing 10\ \text{mm}$ end mill ($R_{\text{corner}} = 5.5\ \text{mm}$) at identical $30\ \text{mm}$ stick-out $L$, cutting force $F$, and tool modulus $E$.
>
> **Basis.** 1D thermal diffusion scaling $t_c \propto h^2$ for constant thermal diffusivity and temperature ratio; Euler-Bernoulli cantilever beam model $\delta \propto L^3/D^4$.
>
> **Step 1. Scale Cooling Time and Cycle Cost (Part a)**
> $$t_{c,2} = t_{c,1} \left(\frac{h_2}{h_1}\right)^2 = (28.0\ \text{s})\left(\frac{3.0\ \text{mm}}{6.0\ \text{mm}}\right)^2 = 7.00\ \text{s}$$
> $$\text{Cycle}_2 = 7.00 + 12.0 = 19.0\ \text{s}$$
> $$\text{Cycle Reduction} = \frac{40.0 - 19.0}{40.0} \times 100\% = 52.50\%$$
> $$C_{\text{mold},1} = \left(\frac{40.0}{3{,}600}\right)(60.00) = \text{USD } 0.6667/\text{part}, \quad C_{\text{mold},2} = \left(\frac{19.0}{3{,}600}\right)(60.00) = \text{USD } 0.3167/\text{part}$$
> $$\text{Molding Savings} = 0.6667 - 0.3167 = \text{USD } 0.3500/\text{part}$$
>
> **Step 2. Compute Tool Deflection Ratio (Part b)**
> $$\frac{\delta_1}{\delta_2} = \left(\frac{D_2}{D_1}\right)^4 = \left(\frac{10\ \text{mm}}{6\ \text{mm}}\right)^4 = (1.6667)^4 = 7.72$$
>
> > [!success] Answer
> > (a) Cored $3.0\ \text{mm}$ walls drop cooling time to **$7.00\ \text{s}$** and total cycle time to **$19.0\ \text{s}$** (**$52.50\%$ reduction**), saving **$\text{USD } 0.350/\text{part}$** in press time; (b) opening the pocket corner radius to accept a $\varnothing 10\ \text{mm}$ cutter instead of $\varnothing 6\ \text{mm}$ reduces tool deflection by **$7.72\times$**.

---

## 3. Cost-Driven Tolerance Synthesis (Allocation)

In [[Tolerances and Manufacturing Allowances]], you practiced **tolerance analysis**: given each component's tolerance $t_i$, you summed them to verify whether the assembly clears its functional limit $T_{\text{asm}}$. In early product design, the engineer faces the inverse problem, called **tolerance allocation (synthesis)**: given a required assembly tolerance $T_{\text{asm}}$, how should you distribute $t_1, t_2, \dots, t_n$ across the $n$ features to minimize total manufacturing cost? *(Chase and Greenwood, 1988, pp. 50–58)*

### 3.1 Empirical cost-tolerance models

Because narrowing a tolerance requires slower feeds, extra finishing passes, tighter fixturing, and higher inspection scrap, operation cost rises steeply as $t_i \to 0$. Two continuous empirical functions fit shop-floor cost-tolerance curves well *(Chase and Greenwood, 1988, pp. 50–58)*:

1. **Reciprocal power model:**
   $$C_i(t_i) = a_i + \frac{b_i}{t_i^{k_i}}$$
   where $a_i$ is the baseline fixed setup/material cost per part ($\text{USD}$), $b_i > 0$ scales the cost sensitivity of tightening feature $i$ ($\text{USD}\cdot\text{mm}^{k_i}$), and $k_i > 0$ is the process exponent (commonly $k_i = 1$ or $2$).
2. **Exponential model:**
   $$C_i(t_i) = A_i + B_i e^{-\alpha_i t_i}$$
   where $B_i$ and $\alpha_i$ capture rapid cost escalation near the machine's capability floor.

> [!info] Tolerance Analysis vs. Tolerance Synthesis
> - **Tolerance Analysis:** component tolerances $t_i$ are known inputs; compute assembly stack-up $T_{\text{wc}}$ or $T_{\text{RSS}}$ and compare against functional limit $T_{\text{asm}}$.
> - **Tolerance Synthesis (Allocation):** functional assembly limit $T_{\text{asm}}$ is the known constraint; solve for the least-cost set of component tolerances $\{t_1^*, t_2^*, \dots, t_n^*\}$ using cost-tolerance curves.

### 3.2 Closed-form Lagrange multiplier allocation

To minimize total manufacturing cost $C_{\text{total}} = \sum_{i=1}^{n} C_i(t_i)$ subject to an assembly stack-up constraint, we form the Lagrangian $\mathcal{L}$ with multiplier $\lambda$ and set $\partial \mathcal{L} / \partial t_i = 0$.

**Case A: Worst-Case Stack-Up Constraint ($\sum_{i=1}^{n} t_i = T_{\text{asm}}$)**

For the reciprocal power model $C_i(t_i) = a_i + b_i / t_i^{k}$ (with shared exponent $k$):

$$\frac{\partial \mathcal{L}}{\partial t_i} = -\frac{k b_i}{t_i^{k+1}} + \lambda = 0 \implies t_i \propto b_i^{1/(k+1)}$$

Enforcing $\sum t_j = T_{\text{asm}}$ gives the exact closed-form optimal tolerance for feature $i$:

$$t_{i,\text{WC}}^* = T_{\text{asm}} \frac{b_i^{1/(k+1)}}{\sum_{j=1}^{n} b_j^{1/(k+1)}}$$

When $k = 1$, $t_{i,\text{WC}}^* = T_{\text{asm}} \frac{\sqrt{b_i}}{\sum \sqrt{b_j}}$.

**Case B: RSS Statistical Stack-Up Constraint ($\sum_{i=1}^{n} t_i^2 = T_{\text{asm}}^2$)**

Under independent centered normal processes ($t_i = 3\sigma_i$), $\mathcal{L} = \sum (a_i + b_i/t_i^k) + \lambda (\sum t_i^2 - T_{\text{asm}}^2)$:

$$\frac{\partial \mathcal{L}}{\partial t_i} = -\frac{k b_i}{t_i^{k+1}} + 2\lambda t_i = 0 \implies t_i^{k+2} = \frac{k b_i}{2\lambda} \implies t_i \propto b_i^{1/(k+2)}$$

Enforcing $\sum t_j^2 = T_{\text{asm}}^2$ gives:

$$t_{i,\text{RSS}}^* = T_{\text{asm}} \frac{b_i^{1/(k+2)}}{\sqrt{\sum_{j=1}^{n} b_j^{2/(k+2)}}}$$

When $k = 1$, $t_i \propto b_i^{1/3}$. In both models, **the optimization assigns tighter tolerances to features with small $b_i$ (cheap to hold accurately, such as CNC turning) and grants wider tolerances to features with large $b_i$ (expensive to hold, such as internal grinding)**.

![[dfma-03-cost-tolerance-lagrange.webp|540]]
*Figure 3. Cost-tolerance curves for turning, milling, and grinding ($C_i = a_i + b_i/t_i$). Lagrange optimization shifts tolerance away from the steep grinding curve ($t_3^* = 0.15\ \text{mm}$) onto the flatter turning curve ($t_1^* = 0.06\ \text{mm}$).*

> [!tip] Quick fact
> Equal tolerance allocation ($t_i = T_{\text{asm}} / n$) is almost never cost-optimal. Whenever one operation's cost curve is steeper than another's, Lagrange allocation lowers total part cost at the exact same assembly stack-up limit. *(Chase and Greenwood, 1988, pp. 50–58)*

### 3.3 Modified RSS and Process Capability Coupling ($C_{pk}$)

Pure RSS assumes every shop process is perfectly centered ($\mu = m$, so $C_{pk} = C_p$). Real production setups experience tool wear and fixture drift, which shifts the process mean off-center so $C_{pk} < C_p$. Chase and Greenwood recommend scaling statistical stack-up by a **mean-shift correction factor $C_f \approx 1.5$** (typically $1.4\text{ to }1.8$) to avoid unexpected assembly rejections *(Chase and Greenwood, 1988, pp. 50–58)*:

$$T_{\text{MRSS}} = C_f \sqrt{\sum_{i=1}^{n} t_i^2}$$

Every allocated tolerance $t_i^*$ must also sit within the assigned machine's natural capability ($t_i^* \ge 3\sigma_i \cdot C_{p,\text{target}}$, typically $C_{pk} \ge 1.33$); if $t_i^*$ falls below what the machine can hold, either switch to a higher-capability process or tighten an adjacent cheaper feature instead.

> [!example] Worked Example 3. Lagrange Multiplier Optimal Tolerance Allocation
> A three-component shaft-and-sleeve stack-up requires a total bilateral assembly tolerance $T_{\text{asm}} = \pm 0.30\ \text{mm}$. The three features are produced on three different machines whose unit cost-tolerance curves follow $C_i(t_i) = a_i + b_i / t_i$ ($k = 1$):
> - Feature 1 (CNC Turning): $a_1 = \text{USD } 2.00$, $b_1 = 0.04\ \text{USD}\cdot\text{mm}$
> - Feature 2 (CNC Milling): $a_2 = \text{USD } 3.50$, $b_2 = 0.09\ \text{USD}\cdot\text{mm}$
> - Feature 3 (Surface Grinding): $a_3 = \text{USD } 5.00$, $b_3 = 0.25\ \text{USD}\cdot\text{mm}$
>
> Compute: (a) the baseline total cost using **equal worst-case allocation** ($t_1 = t_2 = t_3$); (b) the **optimal worst-case allocation** ($t_{i,\text{WC}}^*$) and cost savings; and (c) the **optimal RSS statistical allocation** ($t_{i,\text{RSS}}^*$) and total cost.
>
> **Basis.** Reciprocal cost model ($k=1$); independent tolerances; RSS assumes $t_i = 3\sigma_i$ centered normal distributions.
>
> **Step 1. Evaluate Equal Worst-Case Allocation**
> $$t_{\text{eq}} = \frac{0.30}{3} = 0.10\ \text{mm each}$$
> $$C_{\text{eq,WC}} = \left(2.00 + \frac{0.04}{0.10}\right) + \left(3.50 + \frac{0.09}{0.10}\right) + \left(5.00 + \frac{0.25}{0.10}\right) = 2.40 + 4.40 + 7.50 = \text{USD } 14.300/\text{unit}$$
>
> **Step 2. Compute Optimal Worst-Case Allocation ($t_i \propto \sqrt{b_i}$)**
> $$\sqrt{b_1} = 0.20, \quad \sqrt{b_2} = 0.30, \quad \sqrt{b_3} = 0.50 \implies \sum_{j=1}^{3} \sqrt{b_j} = 1.00$$
> $$t_{1,\text{WC}}^* = 0.30\left(\frac{0.20}{1.00}\right) = 0.060\ \text{mm}, \quad t_{2,\text{WC}}^* = 0.30\left(\frac{0.30}{1.00}\right) = 0.090\ \text{mm}, \quad t_{3,\text{WC}}^* = 0.30\left(\frac{0.50}{1.00}\right) = 0.150\ \text{mm}$$
> $$C_{\text{opt,WC}} = \left(2.00 + \frac{0.04}{0.060}\right) + \left(3.50 + \frac{0.09}{0.090}\right) + \left(5.00 + \frac{0.25}{0.150}\right) = 2.6667 + 4.5000 + 6.6667 = \text{USD } 13.833/\text{unit}$$
> $$\text{Savings (Opt WC vs. Equal WC)} = 14.300 - 13.833 = \text{USD } 0.467/\text{unit}\ (3.26\%)$$
>
> **Step 3. Compute Optimal RSS Statistical Allocation ($t_i \propto b_i^{1/3}$)**
> $$b_1^{1/3} = 0.3420, \quad b_2^{1/3} = 0.4481, \quad b_3^{1/3} = 0.6300$$
> $$\sqrt{\sum_{j=1}^{3} b_j^{2/3}} = \sqrt{0.3420^2 + 0.4481^2 + 0.6300^2} = \sqrt{0.71467} = 0.8454$$
> $$t_{1,\text{RSS}}^* = 0.30\left(\frac{0.3420}{0.8454}\right) = 0.1214\ \text{mm}, \quad t_{2,\text{RSS}}^* = 0.30\left(\frac{0.4481}{0.8454}\right) = 0.1590\ \text{mm}, \quad t_{3,\text{RSS}}^* = 0.30\left(\frac{0.6300}{0.8454}\right) = 0.2236\ \text{mm}$$
> $$C_{\text{opt,RSS}} = \left(2.00 + \frac{0.04}{0.1214}\right) + \left(3.50 + \frac{0.09}{0.1590}\right) + \left(5.00 + \frac{0.25}{0.2236}\right) = 2.3295 + 4.0660 + 6.1180 = \text{USD } 12.514/\text{unit}$$
>
> > [!success] Answer
> > (a) Equal WC cost = **$\text{USD } 14.300/\text{unit}$**; (b) Optimal WC tolerances are **$t_1^* = 0.060\ \text{mm}$, $t_2^* = 0.090\ \text{mm}$, $t_3^* = 0.150\ \text{mm}$** at **$\text{USD } 13.833/\text{unit}$** (saving $\text{USD } 0.467/\text{unit}$); (c) Optimal RSS tolerances widen to **$0.1214\ \text{mm}$, $0.1590\ \text{mm}$, $0.2236\ \text{mm}$**, cutting total cost to **$\text{USD } 12.514/\text{unit}$**.

---

## 4. Taguchi quadratic quality loss and tolerance design

Traditional inspection treats tolerances like goal posts: a shaft measuring $25.049\ \text{mm}$ (inside $25.000 \pm 0.050\ \text{mm}$) passes with zero penalty, while a shaft at $25.051\ \text{mm}$ is scrapped at full cost $A_0$. Physically, a bearing journal sitting $0.049\ \text{mm}$ off-target wears faster, vibrates more, and fails earlier in service than one sitting at $25.000\ \text{mm}$. Genichi Taguchi modeled this continuous degradation with a **quadratic quality loss function** *(Taguchi, Elsayed, and Hsiang, Ch. 2)*:

$$L(y) = k (y - m)^2$$

where $y$ is the measured characteristic, $m$ is the nominal target value, and the loss coefficient $k$ is calibrated from the rework, scrap, or warranty cost $A_0$ incurred when deviation reaches the functional limit $\Delta_0$:

$$k = \frac{A_0}{\Delta_0^2}$$

For a production lot with population mean $\mu$ and variance $\sigma^2$, taking the expectation $E[L(y)]$ separates quality loss into two independent terms: **process variance ($\sigma^2$)** and **off-center mean bias ($(\mu - m)^2$)** *(Taguchi et al., Ch. 2)*:

$$E[L] = k \left[\sigma^2 + (\mu - m)^2\right]$$

For one-sided characteristics:
- **Smaller-is-better** (e.g., gear backlash, surface roughness $R_a$): $L(y) = k y^2$, $E[L] = k(\sigma^2 + \mu^2)$.
- **Larger-is-better** (e.g., weld pull strength): $L(y) = k / y^2$.

![[dfma-04-taguchi-loss-vs-goalpost.webp|540]]
*Figure 4. Taguchi quadratic loss compared with the binary goal-post model. A process centered at $\mu = 25.020\ \text{mm}$ passes inside $\pm 0.050\ \text{mm}$ limits yet still generates $\text{USD } 12.80/\text{unit}$ of mean-shift quality loss.*

> [!tip] Quick fact
> In Taguchi tolerance design, **re-centering an off-target mean ($\mu \to m$)** is always attempted first because adjusting a CNC tool offset costs virtually nothing, whereas reducing process variance ($\sigma^2$) requires upgrading machines or adding grinding operations. *(Taguchi et al., Ch. 3)*

> [!example] Worked Example 4. Taguchi Expected Loss and Economic Tolerance Upgrade
> A precision pump shaft journal has a target diameter $m = 25.000\ \text{mm}$ and functional tolerance $\Delta_0 = \pm 0.050\ \text{mm}$. A field failure or scrap event at the $\pm 0.050\ \text{mm}$ limit costs $A_0 = \text{USD } 80.00$. Currently, a CNC lathe turns the journal to mean $\mu_1 = 25.020\ \text{mm}$ with standard deviation $\sigma_1 = 0.015\ \text{mm}$.
>
> Compute: (a) the loss coefficient $k$ and current expected quality loss $E[L_1]$ per shaft; (b) the expected loss $E[L_2]$ after re-centering the lathe offset to $\mu_2 = 25.000\ \text{mm}$ at zero extra unit cost; and (c) whether upgrading to cylindrical grinding ($\sigma_3 = 0.005\ \text{mm}$, centered at $25.000\ \text{mm}$) at an added machining cost of $\text{USD } 2.50/\text{unit}$ is economically justified.
>
> **Basis.** Nominal-is-best Taguchi quadratic quality loss model; Taguchi et al., Ch. 2, 3.
>
> **Step 1. Compute Loss Coefficient $k$ and Current Expected Loss**
> $$k = \frac{A_0}{\Delta_0^2} = \frac{80.00}{(0.050\ \text{mm})^2} = 32{,}000\ \text{USD/mm}^2$$
> $$E[L_1] = 32{,}000 \left[(0.015)^2 + (25.020 - 25.000)^2\right] = 32{,}000 \left[0.000225 + 0.000400\right] = \text{USD } 20.00/\text{unit}$$
>
> **Step 2. Evaluate Re-Centering the Lathe ($\mu_2 = 25.000\ \text{mm}$)**
> $$E[L_2] = 32{,}000 \left[(0.015)^2 + 0^2\right] = 32{,}000(0.000225) = \text{USD } 7.20/\text{unit}$$
> $$\text{Savings from Re-Centering} = 20.00 - 7.20 = \text{USD } 12.80/\text{unit}$$
>
> **Step 3. Evaluate Grinding Upgrade ($\sigma_3 = 0.005\ \text{mm}$)**
> $$E[L_3] = 32{,}000 \left[(0.005)^2 + 0^2\right] = 32{,}000(0.000025) = \text{USD } 0.80/\text{unit}$$
> $$\text{Quality Loss Reduction} = 7.20 - 0.80 = \text{USD } 6.40/\text{unit} > \text{USD } 2.50/\text{unit}\ (\text{added grinding cost})$$
> $$\text{Net Economic Gain} = 6.40 - 2.50 = \text{USD } 3.90/\text{unit}$$
>
> > [!success] Answer
> > (a) $k = \mathbf{32{,}000\ \text{USD/mm}^2}$, $E[L_1] = \mathbf{\text{USD } 20.00/\text{unit}}$; (b) re-centering cuts loss to **$\text{USD } 7.20/\text{unit}$** (saving $\text{USD } 12.80/\text{unit}$ for free); (c) cylindrical grinding drops loss to **$\text{USD } 0.80/\text{unit}$**, yielding a **net economic gain of $\text{USD } 3.90/\text{unit}$** after paying the $\text{USD } 2.50$ grinding cost.

---

## 5. GD&T Virtual Condition and Fastener Assembly Formulas

In [[Tolerances and Manufacturing Allowances]], Maximum Material Condition (MMC) defined the worst-case size of a single part (smallest hole or largest shaft). When a feature also carries a geometric position tolerance modified with the $\textcircled{M}$ (MMC) symbol under *ASME Y14.5-2018*, size variation and position variation combine into a fixed worst-case mating boundary called **Virtual Condition ($VC$)**.

> [!info] Virtual Condition ($VC$) and Bonus Tolerance
> - **Virtual Condition ($VC$):** the extreme worst-case collective boundary generated by a feature's MMC size and its geometric tolerance at MMC:
>   $$VC_{\text{external (pin/bolt)}} = \text{MMC}_{\text{pin}} + t_{\text{geo,MMC}}$$
>   $$VC_{\text{internal (hole)}} = \text{MMC}_{\text{hole}} - t_{\text{geo,MMC}}$$
> - **Bonus Tolerance:** whenever an actual produced feature departs from MMC toward Least Material Condition (LMC), that unused size clearance is added directly to the allowed geometric position tolerance:
>   $$T_{\text{total}} = t_{\text{geo,MMC}} + |\text{Actual Size} - \text{MMC}|$$

For bolted flanges and housing covers, *ASME Y14.5-2018* translates zero-interference assembly ($VC_{\text{hole}} \ge F_{\text{MMC}}$) into two standard fastener sizing equations:

1. **Floating Fastener Formula** (both mating plates have clearance holes, and a loose bolt + nut passes through both):
   $$T_{\text{pos}} = H_{\text{MMC}} - F_{\text{MMC}}$$
   where $T_{\text{pos}}$ is the identical MMC position tolerance assigned to the clearance holes on **each** plate.
2. **Fixed Fastener Formula** (one plate has a clearance hole $T_1$, and the mating plate has a tapped hole or pressed-in stud $T_2$):
   $$T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}$$
   Because the total radial clearance $(H_{\text{MMC}} - F_{\text{MMC}})$ must accommodate the positional errors of both plates simultaneously, designers commonly allocate a smaller tolerance $T_2$ to the tapped/threaded hole and the larger remainder $T_1$ to the clearance hole (or use projected tolerance zones to prevent fastener tilt interference).

![[dfma-05-virtual-condition-fasteners.webp|540]]
*Figure 5. ASME Y14.5 fastener assembly conditions: (a) floating fastener assigns full clearance $H_{\text{MMC}} - F_{\text{MMC}}$ to each plate's clearance holes; (b) fixed fastener splits total clearance between clearance hole $T_1$ and tapped hole $T_2$.*

> [!tip] Quick fact
> Applying the $\textcircled{M}$ (MMC) modifier to clearance-hole position tolerances lowers scrap rates at zero functional risk: any slightly oversize hole earns **bonus position tolerance** and still clears the largest bolt. *(ASME Y14.5-2018)*

> [!example] Worked Example 5. Floating vs. Fixed Fastener Position Tolerance and Bonus Tolerance
> Two steel mounting flanges are joined with M10 bolts whose maximum major diameter is $F_{\text{MMC}} = 10.00\ \text{mm}$. The clearance holes are specified as $\varnothing 10.60^{+0.20}_{-0.00}\ \text{mm}$ ($H_{\text{MMC}} = 10.60\ \text{mm}$, $H_{\text{LMC}} = 10.80\ \text{mm}$).
>
> Determine: (a) under a **floating fastener** arrangement (both flanges have clearance holes), the maximum MMC position tolerance $T_{\text{pos}}$ allowed on each flange, the hole Virtual Condition $VC_{\text{hole}}$, and the total position tolerance if a hole is drilled at LMC ($10.80\ \text{mm}$); and (b) under a **fixed fastener** arrangement where the lower flange is tapped with a position tolerance $T_2 = 0.25\ \text{mm}$ at MMC, the maximum MMC position tolerance $T_1$ allowed on the upper clearance flange.
>
> **Basis.** ASME Y14.5-2018 zero-interference line-fit at virtual condition; flat-plate contact without bolt tilt.
>
> **Step 1. Solve Floating Fastener Case (Part a)**
> $$T_{\text{pos}} = H_{\text{MMC}} - F_{\text{MMC}} = 10.60 - 10.00 = 0.60\ \text{mm}\ (\text{at }\textcircled{M})$$
> $$VC_{\text{hole}} = H_{\text{MMC}} - T_{\text{pos}} = 10.60 - 0.60 = 10.00\ \text{mm} \ge F_{\text{MMC}}$$
> $$\text{Bonus at LMC} = H_{\text{LMC}} - H_{\text{MMC}} = 10.80 - 10.60 = 0.20\ \text{mm}$$
> $$T_{\text{total,LMC}} = 0.60 + 0.20 = 0.80\ \text{mm}$$
>
> **Step 2. Solve Fixed Fastener Case (Part b)**
> $$T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}} \implies T_1 = (10.60 - 10.00) - 0.25 = 0.35\ \text{mm}\ (\text{at }\textcircled{M})$$
>
> > [!success] Answer
> > (a) Floating fastener allows **$T_{\text{pos}} = 0.60\ \text{mm}$ at MMC** ($VC_{\text{hole}} = 10.00\ \text{mm}$), growing with $0.20\ \text{mm}$ bonus tolerance to **$0.80\ \text{mm}$ at LMC**; (b) Fixed fastener reduces the upper clearance-hole position tolerance to **$T_1 = 0.35\ \text{mm}$ at MMC**.

---

## 6. Self-checks

> [!question]- 1. Why does a plate with a $1.5\ \text{mm}$ hole offset often take longer to assemble manually than a plate with a large protruding keying tab?
> > [!success]- Answer
> > Both parts have $\alpha = 360^\circ, \beta = 360^\circ$, but the near-symmetric hole offset forces the operator to pause and visually inspect the plate before inserting it, whereas an exaggerated keying tab provides instant tactile/visual orientation and poka-yoke blocking against reversed installation.

> [!question]- 2. In injection molding, why does thickening a boss from $2.5\ \text{mm}$ to $5.0\ \text{mm}$ hurt both cycle time and cosmetic quality?
> > [!success]- Answer
> > Cooling time scales with wall thickness squared ($t_c \propto h^2$), so doubling thickness quadruples cooling time; simultaneously, differential volumetric shrinkage in the thick core pulls the outer skin inward to form a sink mark.

> [!question]- 3. When allocating tolerances via Lagrange multipliers on $C_i(t_i) = a_i + b_i/t_i$, why does the steeper-cost grinding operation receive a wider tolerance than turning?
> > [!success]- Answer
> > Optimality sets marginal cost $\partial C_i / \partial t_i = -b_i/t_i^2$ equal across all features. Because grinding has a larger cost sensitivity $b_i$, its tolerance $t_i \propto \sqrt{b_i}$ must be larger to match the marginal cost of turning.

> [!question]- 4. A shaft lot has zero rejects inside $\pm 0.050\ \text{mm}$ limits, yet Taguchi loss analysis still reports high quality loss. What are the two possible causes?
> > [!success]- Answer
> > Expected loss $E[L] = k[\sigma^2 + (\mu - m)^2]$ rises whenever the process mean $\mu$ is shifted off target $m$ (even inside spec) or when process variance $\sigma^2$ spreads parts near the specification limits.

> [!question]- 5. Why does the fixed fastener formula divide $(H_{\text{MMC}} - F_{\text{MMC}})$ between $T_1$ and $T_2$, while the floating fastener formula gives each plate the full $(H_{\text{MMC}} - F_{\text{MMC}})$?
> > [!success]- Answer
> > In a floating fastener, the bolt can shift radially inside both clearance holes independently, so each hole's virtual condition only needs to clear $F_{\text{MMC}}$. In a fixed fastener, the bolt is locked to the tapped plate's axis, so the clearance hole must absorb both its own positional error and the tapped hole's error.

> [!question]- 6. If an actual clearance hole measures $10.75\ \text{mm}$ on a drawing specifying $\varnothing 10.60^{+0.20}_{-0.00}$ with position $\varnothing 0.60\ \textcircled{M}$, what is the total allowed position tolerance?
> > [!success]- Answer
> > Bonus tolerance $= 10.75 - 10.60 = 0.15\ \text{mm}$; total allowed position tolerance $= 0.60 + 0.15 = \mathbf{0.75\ \text{mm}}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: DFA Efficiency & Tooling Break-Even
- **Spot it:** Given $N_{\min}$, original vs. new assembly time ($t_m, t_m'$), labor rate, part costs, and mold/die capital difference.
- **3-Minute Steps:** (1) $E_{\text{ma}} = (3 N_{\min} / t_m) \times 100\%$; (2) $C_{\text{assy}} = (t_m/3{,}600)R_{\text{labor}}$; (3) $\Delta C_{\text{unit}} = (C_{\text{part}} + C_{\text{assy}})_{\text{orig}} - (C_{\text{part}} + C_{\text{assy}})_{\text{new}}$; (4) $Q_{\text{BE}} = \Delta C_{\text{tool}} / \Delta C_{\text{unit}}$.
- **Traps & conventions:** Round $Q_{\text{BE}}$ **up** to the next whole unit; do not forget to convert $t_m$ from seconds to hours ($\div 3{,}600$).
- **Sanity check:** $E_{\text{ma}}$ must stay $\le 100\%$ (unless average part time drops below $3\ \text{s}$).

### Pattern 2: Molding Cooling Scaling & CNC Tool Deflection
- **Spot it:** Thickness change $h_1 \to h_2$ in molding/casting, or cutter diameter/overhang change in milling.
- **3-Minute Steps:** (1) Cooling: $t_{c,2} = t_{c,1}(h_2/h_1)^2$, then add fixed non-cooling cycle time; (2) Deflection: $\delta_1/\delta_2 = (L_1/L_2)^3 (D_2/D_1)^4$.
- **Traps & conventions:** Only the **cooling** portion of the cycle scales as $h^2$; mold open/close and injection time stay constant.
- **Sanity check:** Halving wall thickness cuts cooling time to $1/4$; doubling cutter diameter cuts deflection to $1/16$.

### Pattern 3: Lagrange Cost-Optimal Tolerance Allocation
- **Spot it:** Given $T_{\text{asm}}$ and $C_i(t_i) = a_i + b_i/t_i^k$.
- **3-Minute Steps:** (1) Worst-case: weight by $b_i^{1/(k+1)}$ so $\sum t_i = T_{\text{asm}}$; (2) RSS: weight by $b_i^{1/(k+2)}$ so $\sqrt{\sum t_i^2} = T_{\text{asm}}$; (3) Plug $t_i^*$ back into $C_i(t_i)$ and sum.
- **Traps & conventions:** Never sum $t_i$ directly under RSS; enforce $\sum t_i^2 = T_{\text{asm}}^2$.
- **Sanity check:** The operation with the largest $b_i$ must end up with the largest $t_i^*$.

### Pattern 4: Taguchi Quality Loss & Process Upgrade
- **Spot it:** Target $m$, functional limit $\Delta_0$, failure cost $A_0$, process mean $\mu$ and $\sigma$.
- **3-Minute Steps:** (1) $k = A_0 / \Delta_0^2$; (2) $E[L] = k[\sigma^2 + (\mu - m)^2]$; (3) Compare $\Delta E[L]$ against added unit manufacturing cost $\Delta C_{\text{mfg}}$.
- **Traps & conventions:** Do not drop the $(\mu - m)^2$ term when $\mu \neq m$; check units of $\Delta_0$ and $\sigma$ match (both in $\text{mm}$).
- **Sanity check:** When $\mu - m = \Delta_0$ and $\sigma = 0$, $L = A_0$.

### Pattern 5: ASME Y14.5 Fasteners & Bonus Tolerance
- **Spot it:** Bolt $F_{\text{MMC}}$, hole limits, $\textcircled{M}$ modifier, floating vs. fixed plate.
- **3-Minute Steps:** (1) Floating: $T_{\text{pos}} = H_{\text{MMC}} - F_{\text{MMC}}$; (2) Fixed: $T_1 = H_{\text{MMC}} - F_{\text{MMC}} - T_2$; (3) Hole $VC = H_{\text{MMC}} - T_{\text{pos}}$; (4) Bonus $= |\text{Actual} - \text{MMC}|$.
- **Traps & conventions:** For a hole, MMC is the **smallest** diameter and $VC$ subtracts tolerance ($H_{\text{MMC}} - T$); for a pin/shaft, MMC is the **largest** diameter and $VC$ adds tolerance ($F_{\text{MMC}} + T$).
- **Sanity check:** Guaranteed assembly requires $VC_{\text{hole}} \ge VC_{\text{pin}}$ (or $\ge F_{\text{MMC}}$).

---

## Appendix A. Formula sheet

| Quantity | Equation | Units / Notes |
|---|---|---|
| DFA Design Efficiency | $E_{\text{ma}} = \dfrac{3\ \text{s} \times N_{\min}}{t_m} \times 100\%$ | $\%$ |
| Tooling Break-Even Quantity | $Q_{\text{BE}} = \dfrac{\Delta C_{\text{tool}}}{\Delta C_{\text{part}} + \Delta C_{\text{assy}}}$ | $\text{units}$ |
| Molding Cooling Scaling | $\dfrac{t_{c,2}}{t_{c,1}} = \left(\dfrac{h_2}{h_1}\right)^2$ | $\text{s}$, $h$ in $\text{mm}$ |
| End-Mill Cantilever Deflection | $\delta = \dfrac{64 F L^3}{3 \pi E D^4}$ | $\text{mm}$ |
| Reciprocal Cost-Tolerance | $C_i(t_i) = a_i + \dfrac{b_i}{t_i^{k}}$ | $\text{USD/part}$ |
| Optimal WC Allocation | $t_{i,\text{WC}}^* = T_{\text{asm}} \dfrac{b_i^{1/(k+1)}}{\sum_j b_j^{1/(k+1)}}$ | $\text{mm}$ |
| Optimal RSS Allocation | $t_{i,\text{RSS}}^* = T_{\text{asm}} \dfrac{b_i^{1/(k+2)}}{\sqrt{\sum_j b_j^{2/(k+2)}}}$ | $\text{mm}$ |
| Modified RSS Stack-Up | $T_{\text{MRSS}} = C_f \sqrt{\sum t_i^2}$ | $C_f \approx 1.5$ |
| Taguchi Loss Coefficient | $k = \dfrac{A_0}{\Delta_0^2}$ | $\text{USD/mm}^2$ |
| Taguchi Expected Loss | $E[L] = k\left[\sigma^2 + (\mu - m)^2\right]$ | $\text{USD/unit}$ |
| Virtual Condition (Hole / Pin) | $VC_{\text{hole}} = H_{\text{MMC}} - T_{\text{MMC}},\quad VC_{\text{pin}} = F_{\text{MMC}} + T_{\text{MMC}}$ | $\text{mm}$ |
| Floating / Fixed Fastener | $T_{\text{float}} = H_{\text{MMC}} - F_{\text{MMC}};\quad T_1 + T_2 = H_{\text{MMC}} - F_{\text{MMC}}$ | $\text{mm}$ |

---

## Appendix B. Board traps

1. **Near-symmetric parts vs. poka-yoke:** A slight asymmetry is slower to orient manually than either full symmetry ($\alpha = \beta = 0^\circ$) or an exaggerated keying tab.
2. **Scaling the entire molding cycle by $h^2$:** Only the cooling phase scales as $h^2$; injection fill, mold opening, and part ejection remain roughly constant.
3. **Thick ribs causing sink marks:** Rib thickness should stay at $0.5\,t_{\text{wall}}\text{ to }0.6\,t_{\text{wall}}$; ribs equal to or thicker than the base wall create sink marks on the show face.
4. **Equal tolerance allocation:** Splitting $T_{\text{asm}}$ equally ($T_{\text{asm}}/n$) wastes money whenever processes have different cost sensitivities $b_i$.
5. **Linear sum under RSS:** Statistical RSS requires $\sum t_i^2 = T_{\text{asm}}^2$, never $\sum t_i = T_{\text{asm}}$.
6. **Zero-center assumption in RSS:** Real uncentered production ($C_{pk} < C_p$) requires either centering or the Modified RSS factor $C_f \approx 1.5$.
7. **Goal-post fallacy in Taguchi design:** Staying inside USL/LSL does not mean zero quality loss; an off-center mean $\mu \neq m$ drives quadratic field cost.
8. **Paying to reduce $\sigma$ before centering $\mu$:** Always check whether tool re-centering ($\mu \to m$) eliminates most of the Taguchi loss at zero capital cost before buying tighter grinding.
9. **Sign reversal on Virtual Condition:** Hole $VC$ subtracts geometric tolerance from MMC ($H_{\text{MMC}} - T$); pin/bolt $VC$ adds geometric tolerance to MMC ($F_{\text{MMC}} + T$).
10. **Bonus tolerance direction:** Bonus tolerance exists only when the $\textcircled{M}$ (or $\textcircled{L}$) modifier is present; an RFS (Regardless of Feature Size) callout grants zero bonus tolerance.

---

## Appendix C. Source index

### Reference mapping

| Source | Chapters / Sections | Pack Sections |
|---|---|---|
| Boothroyd, Dewhurst, and Knight, *Product Design for Manufacture and Assembly* (3rd ed.) | Ch. 1–4 (DFA, $\alpha/\beta$, $N_{\min}$, tooling payback); Ch. 6, 8, 9 (CNC, molding, sheet metal) | Sections 1, 2 |
| Groover, *Fundamentals of Modern Manufacturing* | Ch. 22 (machining), Ch. 39–40 (manufacturing engineering & DFMA) | Sections 1, 2 |
| Kalpakjian and Schmid, *Manufacturing Engineering and Technology* | Ch. 16 (sheet metal), Ch. 35–36 (metrology/quality), Ch. 40 (DFMA) | Sections 1, 2, 3 |
| Chase and Greenwood, *ASME Manufacturing Review*, Vol. 1, No. 1 (1988) | Cost-tolerance models, Lagrange allocation, Modified RSS ($C_f$) | Section 3 |
| Taguchi, Elsayed, and Hsiang, *Quality Engineering in Production Systems* | Ch. 2–3 (Quadratic Quality Loss, Tolerance Design) | Section 4 |
| *ASME Y14.5-2018*, *Dimensioning and Tolerancing* | Virtual Condition, MMC bonus tolerance, floating and fixed fastener formulas | Section 5 |

### Figure inventory

| Figure File | Section | Description & Basis |
|---|---|---|
| `dfma-01-symmetry-alpha-beta.webp` | Section 1.1 | Rotational symmetry ($\alpha, \beta$) and poka-yoke keying tab comparison (after Boothroyd et al., Ch. 3) |
| `dfma-02-dfm-geometry-rules.webp` | Section 2.1 | Injection-molding rib ratio, sheet-metal bend/hole rules, and CNC pocket corner radius (after Boothroyd et al., Ch. 6, 8, 9) |
| `dfma-03-cost-tolerance-lagrange.webp` | Section 3.2 | Reciprocal cost-tolerance curves showing Lagrange optimal allocation for Worked Example 3 |
| `dfma-04-taguchi-loss-vs-goalpost.webp` | Section 4 | Taguchi quadratic loss curve vs. binary goal-post step model for Worked Example 4 |
| `dfma-05-virtual-condition-fasteners.webp` | Section 5 | Floating vs. fixed fastener clearance geometry and virtual condition boundaries (after ASME Y14.5-2018) |
