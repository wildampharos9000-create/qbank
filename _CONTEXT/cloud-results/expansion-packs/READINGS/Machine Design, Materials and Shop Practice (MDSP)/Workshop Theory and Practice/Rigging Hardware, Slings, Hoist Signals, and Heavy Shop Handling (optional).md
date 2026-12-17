---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Rigging Hardware, Slings, Hoist Signals, and Heavy Shop Handling (optional)"
subtopic:
  - Rigging Mechanics, Weight Estimation & Center of Gravity
  - Slings, Hitches, D/d Ratio & Inspection (ASME B30.9)
  - Rigging Hardware & Terminations (ASME B30.26 & B30.10)
  - Below-the-Hook Devices & Shop Hoists (ASME B30.20, B30.16 & B30.2)
  - Crane & Hoist Hand Signals & Lift Communication
  - Heavy Shop Handling, Machine Moving & Philippine OSHS Rules
concepts:
  - gross hook load, material densities and center of gravity alignment
  - sling angle mechanics, load angle factor and horizontal crushing force
  - asymmetric multi-leg load sharing and 4-leg rigid-load indeterminacy
  - alloy chain, wire rope, synthetic web and polyester roundslings
  - vertical, choker and basket hitches with choke-angle derating
  - wire rope D/d bending ratio efficiency and edge protection
  - shackles, eyebolts, swivel hoist rings, hooks, turnbuckles and wire rope clips
  - spreader beams in axial compression versus lifting beams in bending
  - manual chain hoist velocity ratio, mechanical advantage and efficiency
  - ASME B30.2 standard overhead crane hand signals and emergency stop protocol
  - taglines, test lifts, 3-point machinery skates and hardwood box cribbing
  - DOLE OSHS Rule 1150 and Rule 1415 material handling safety
sources:
  - "ASME B30.9-2021, Slings (Safety Standard for Cableways, Cranes, Derricks, Hoists, Hooks, Jacks, and Slings)"
  - "ASME B30.26-2015, Rigging Hardware (Shackles, Adjustable Hardware, Compression Hardware, Links, Rings, Swivels)"
  - "ASME B30.10-2024, Hooks (Inspection, Removal Criteria, and Operating Practices)"
  - "ASME B30.2-2022, Overhead and Gantry Cranes (Top Running Bridge, Single or Multiple Girder)"
  - "ASME B30.16-2022, Overhead Underhung and Stationary Hoists"
  - "ASME B30.20-2021 & ASME BTH-1-2023, Below-the-Hook Lifting Devices"
  - "OSHA 29 CFR 1910.184 (Slings) and 29 CFR 1910.179 (Overhead and Gantry Cranes)"
  - "Jerry A. Klinke, Rigging Handbook, 5th ed. (ACRA Enterprises)"
  - "The Crosby Group, Crosby General Catalog & Technical Engineering Reference"
  - "DOLE Occupational Safety and Health Standards (OSHS), Rule 1150 (Materials Handling and Storage) & Rule 1415 (Construction Hoisting)"
status: unread
board-subject: MD
tags:
  - workshop-theory-and-practice
  - rigging
  - slings
  - hoist-signals
  - heavy-shop-handling
  - optional
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Hand tools & bench work]]"
  - "[[Force Vectors and Particle Equilibrium]]"
---

# Rigging Hardware, Slings, Hoist Signals, and Heavy Shop Handling (optional)

> [!abstract] Overview
> - **Section 1** builds rigging statics directly from [[Force Vectors and Particle Equilibrium]]: gross hook load estimation, center of gravity alignment, asymmetric multi-leg load sharing, sling angle amplification ($\text{LAF} = 1/\sin\theta$), and horizontal crushing forces (Worked Example 1).
> - **Section 2** compares the four industrial sling families under ASME B30.9 (alloy chain, wire rope, synthetic webbing, polyester roundslings), evaluates vertical, choker, and basket hitches, quantifies $D/d$ bending efficiency loss, and lists mandatory removal criteria (Worked Example 2).
> - **Section 3** examines forged rigging hardware under ASME B30.26 and B30.10: anchor versus chain shackles, plain versus shouldered eyebolts, swivel hoist rings, crane hooks, turnbuckles, and forged wire rope clips (Worked Example 3).
> - **Section 4** contrasts below-the-hook spreader beams (axial compression) against lifting beams (bending) under ASME B30.20 and analyzes shop chain hoists, lever hoists, and overhead bridge cranes (Worked Example 4).
> - **Section 5** covers standardized ASME B30.2 overhead crane hand signals, the one-signalperson rule, the universal Emergency Stop exception, and blind-lift radio discipline.
> - **Section 6** applies heavy shop handling practice to ground-level machine moving: taglines, test lifts, hydraulic jacking with interlocked hardwood box cribbing, 3-point machinery skates, and Philippine DOLE OSHS provisions (Worked Example 5).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** ASME B30.9-2021 (*Slings*), cited as *(ASME B30.9-2021, Ch. 9-2, pp. 13–16)*; ASME B30.26-2015 (*Rigging Hardware*), cited as *(ASME B30.26, Ch. 26-2, pp. 9–15)*; ASME B30.10-2024 (*Hooks*), cited as *(ASME B30.10, Ch. 10-1)*; ASME B30.2-2022 (*Overhead and Gantry Cranes*), cited as *(ASME B30.2, Sec. 2-3.3)*; ASME B30.16-2022 (*Overhead Underhung and Stationary Hoists*), cited as *(ASME B30.16)*; ASME B30.20-2021 and BTH-1-2023 (*Below-the-Hook Lifting Devices*), cited as *(ASME B30.20, Ch. 20-1)*; OSHA 29 CFR 1910.184 and 1910.179, cited as *(OSHA 1910.184 / 1910.179)*; Jerry A. Klinke, *Rigging Handbook* (5th ed.), cited as *(Klinke)*; The Crosby Group, *General Catalog & Technical Reference*, cited as *(Crosby)*; and Philippine DOLE *Occupational Safety and Health Standards*, cited as *(DOLE OSHS)*.

**How to read this pack.** Sections 1, 2.2 to 2.3, 3.1 to 3.2, 4.1 to 4.2, and 6.2 to 6.3 are calculation-driven and translate statics into working rigging checks. Sections 2.1, 2.4, 3.3 to 3.4, 5, and 6.1 build hardware recognition, inspection thresholds, and lift-crew communication habits.

**Assumed background.** Workshop PPE, machine guarding, LOTO, and 5S housekeeping from [[Hand tools & bench work]]. Free-body diagrams, 2D force resolution, particle equilibrium ($\sum F_x = 0$, $\sum F_y = 0$), frictionless cable tension, and Philippine board `kgf` force conventions from [[Force Vectors and Particle Equilibrium]].

## 1. Rigging mechanics, load weight estimation, and center of gravity

When a machinist needs to hoist a 2-tonne cast-iron lathe bed, a pump casing, or a steel die block onto a milling table, hand lifting is impossible and a single rigging error can drop the load or snap a sling across the shop bay. Rigging is the applied statics of connecting a suspended load to a lifting machine using slings and forged steel hardware so every component stays well below its Working Load Limit (WLL). Most heavy-shop lifting failures come from three avoidable errors: guessing the load weight too low, placing the hook off the center of gravity (CG), or rigging slings at a shallow angle that multiplies leg tension beyond the sling's rating. *(Klinke, Ch. 1; ASME B30.9, Ch. 9-2)*

> [!tip] Quick fact
> **Working Load Limit (WLL)** is the maximum mass or force a sling or hardware component is rated to support in general service. It equals the Minimum Breaking Strength (MBS) divided by the **Design Factor (DF)**: $\text{WLL} = \text{MBS} / \text{DF}$. Never use the breaking strength for lift planning. *(ASME B30.9, Sec. 9-0; ASME B30.26, Sec. 26-0)*

> [!info] Gross hook load
> **Gross hook load** ($W_{\text{gross}}$) is the total weight suspended from the crane or hoist hook, equal to the net weight of the workpiece plus the weight of all rigging gear below the hook (slings, shackles, hooks, spreader beams, and chain hoists).
>
> Crane capacity charts always govern gross hook load, whereas sling leg tension below a spreader beam depends only on the load and hardware hanging beneath those specific legs.
>
> Formula: $W_{\text{gross}} = W_{\text{load}} + W_{\text{BTH}} + W_{\text{slings}} + W_{\text{hardware}}$
>
> Units: $\text{kgf}$, $\text{kN}$, $\text{lb}$, or metric tonnes ($\text{t}$)
>
> *(ASME B30.2, Sec. 2-3; Klinke, Ch. 1)*

### 1.1 Load weight estimation and material densities

Before selecting a sling or hoist, the rigger must establish the load weight from a reliable source: shipping manifests, engineering drawings, equipment nameplates, or a calibrated load cell. When no weight is stamped on a raw casting, steel plate, or solid bar stock in the machine shop, calculate its volume from basic mensuration and multiply by standard material density ($m = \rho V$). *(Klinke)*

| Material | Density $\rho$ ($\text{kg/m}^3$) | Weight density ($\text{lb/ft}^3$) | Steel plate / shop thumb rule |
|---|---|---|---|
| Carbon / alloy steel | $7{,}850$ | $490$ | $7.85\text{ kg/m}^2$ per $\text{mm}$ thickness ($40.8\text{ lb/ft}^2$ per in.) |
| Cast iron (gray) | $7{,}200$ | $450$ | $\approx 92\%$ of steel weight for identical volume |
| Aluminum alloys | $2{,}700$ | $169$ | $\approx 34\%$ of steel weight |
| Brass / bronze | $8{,}500$ | $530$ | Heavier than steel by $\approx 8\%$ |
| Copper | $8{,}940$ | $558$ | Heavier than steel by $\approx 14\%$ |
| Concrete (normal) | $2{,}400$ | $150$ | Common for test weights and machinery foundations |
| Water (fresh) | $1{,}000$ | $62.4$ | Check whether tanks or heat exchangers contain trapped fluid |

*(Klinke; Machinery's Handbook)*

> [!tip] Quick fact
> Always verify whether an industrial vessel, gearbox, or hydraulic press is drained or full of oil or water before lifting. A $1\text{ m}^3$ tank holds $1{,}000\text{ kg}$ of water, which can double the lift weight and shift the CG dynamically as the liquid sloshes. *(Klinke)*

### 1.2 Center of gravity (CG) and multi-leg load sharing

A suspended object always rotates until its **center of gravity (CG)** hangs directly beneath the crane hook along a vertical plumb line. If the hook is positioned horizontally off-center from the CG when the hoist takes up slack, the load will tilt, drag along the floor, and swing violently the moment it breaks free from friction. Placing lifting attachment points **above** the CG makes the suspended load naturally stable (like a pendulum); attaching slings **below** the CG creates a top-heavy inverted pendulum that wants to flip upside down unless restrained. *(Klinke)*

For a **two-leg bridle** lifting an asymmetric load whose CG lies at horizontal distances $d_1$ from attachment point 1 and $d_2$ from attachment point 2 (total horizontal span $d_1 + d_2$), the shorter horizontal distance carries the larger vertical share of the weight. Taking moments about each attachment point gives the vertical force components $V_1$ and $V_2$:

$$V_1 = W \left(\frac{d_2}{d_1 + d_2}\right), \qquad V_2 = W \left(\frac{d_1}{d_1 + d_2}\right)$$

When the hook sits directly over the CG at vertical height $H$ above the plane of the two lugs, the two sling lengths are $L_1 = \sqrt{d_1^2 + H^2}$ and $L_2 = \sqrt{d_2^2 + H^2}$. Because the force in each flexible sling acts strictly along its axis (the cable rule from [[Force Vectors and Particle Equilibrium]]), the exact leg tensions are:

$$T_1 = \frac{W \cdot d_2 \cdot L_1}{H (d_1 + d_2)}, \qquad T_2 = \frac{W \cdot d_1 \cdot L_2}{H (d_1 + d_2)}$$

Notice a vital check: the horizontal components $F_{h1} = T_1 (d_1 / L_1)$ and $F_{h2} = T_2 (d_2 / L_2)$ both reduce to $\frac{W d_1 d_2}{H(d_1 + d_2)}$, so horizontal force balance ($\sum F_x = 0$) is automatically satisfied when the hook sits vertically over the CG. *(Klinke, Ch. 1; ASME B30.9, Ch. 9-2)*

> [!warning] Rigid 4-leg bridle indeterminacy
> When lifting a **rigid** load with a 4-leg sling bridle, minor length differences of even a few millimeters between sling legs mean that only two diagonally opposite legs may carry the entire load while the other two legs go slightly slack (the same reason a four-legged table wobbles on an uneven floor). Unless an equalizing device (such as a hydraulic load leveler or balanced sheave block) is used, ASME B30.9 and standard rigging practice **never rate a rigid 4-leg lift on all 4 legs**: rate the capacity on **3 legs** at best, and conservatively on **2 legs** for rigid machined frames without length adjusters. *(ASME B30.9, Ch. 9-2; Klinke, Ch. 2)*

### 1.3 Sling angle mechanics and horizontal crushing force

From [[Force Vectors and Particle Equilibrium]], a symmetric two-leg bridle holding weight $W$ at horizontal sling angle $\theta$ (measured between the sling leg and the horizontal top surface of the load) satisfies vertical equilibrium at the hook ring:

$$\sum F_y = 0 \implies 2 T \sin\theta - W = 0 \implies T = \frac{W}{2 \sin\theta} = \frac{W}{2} \cdot \frac{L}{H}$$

For $n$ equal, symmetrically loaded legs (with $n \le 3$ for rigid loads unless equalized), the general leg tension is:

$$T = \frac{W}{n \sin\theta} = \frac{W}{n} \cdot \text{LAF}, \qquad \text{LAF} = \frac{1}{\sin\theta} = \frac{L}{H}$$

where $\text{LAF}$ is the **Load Angle Factor** (also called the tension multiplier), $L$ is the sling leg length, and $H$ is the vertical headroom from the lug plane to the hook bearing point.

![[rigging-01-sling-angle-mechanics.webp|480]]
*(a) Free-body diagram of a 2-leg bridle showing leg tension $T$ and horizontal crushing component $F_h$; (b) Load Angle Factor $1/\sin\theta$ showing rapid tension escalation below $30^\circ$.*

As the sling angle $\theta$ flattens toward horizontal, $\sin\theta$ approaches zero and leg tension climbs hyperbolically. Simultaneously, each leg pulls inward on the attachment lugs with a **horizontal crushing (compressive) force**:

$$F_h = T \cos\theta = \frac{W}{n \tan\theta} = \frac{W}{n} \cdot \frac{d}{H}$$

| Horizontal sling angle $\theta$ | Load Angle Factor $\text{LAF} = 1/\sin\theta$ | Effective rating per leg ($\sin\theta$) | Horizontal force ratio $F_h / (W/2)$ | Shop practice status |
|---|---|---|---|---|
| $90^\circ$ (vertical) | $1.000$ | $100.0\%$ | $0.000$ | Ideal (requires spreader or lifting beam for 2 points) |
| $60^\circ$ | $1.155$ | $86.6\%$ | $0.577$ | Preferred standard shop bridle angle |
| $45^\circ$ | $1.414$ | $70.7\%$ | $1.000$ | Acceptable; horizontal crushing equals vertical leg share |
| $30^\circ$ | $2.000$ | $50.0\%$ | $1.732$ | **Minimum permitted** under ASME B30.9 without approval |
| $15^\circ$ | $3.864$ | $25.9\%$ | $3.732$ | **Prohibited**; severe overload and buckling risk |

*(ASME B30.9, Ch. 9-2; Klinke, Ch. 2)*

> [!tip] Quick fact
> At $\theta = 30^\circ$ horizontal, $\sin 30^\circ = 0.5$, so **each leg of a 2-leg sling carries the full weight $W$ of the load** ($T = W$). ASME B30.9 prohibits rigging slings at horizontal angles below $30^\circ$ unless specifically approved by the sling manufacturer or a qualified person. *(ASME B30.9-2021, Ch. 9-2, pp. 13–16)*

> [!example] Worked Example 1. Asymmetric 2-leg lift of a shop gearbox
> A cast-iron industrial gearbox with net mass $m = 2{,}400\text{ kg}$ is lifted by a 2-leg bridle attached to two level lugs spaced $1.80\text{ m}$ apart. The gearbox center of gravity lies $d_1 = 0.60\text{ m}$ from lug A and $d_2 = 1.20\text{ m}$ from lug B. The crane hook is positioned directly above the CG at a vertical height $H = 1.20\text{ m}$ above the lugs. Determine (a) the required sling lengths $L_1$ and $L_2$ and horizontal angles $\theta_1$ and $\theta_2$, (b) the tension in each leg in $\text{kgf}$ and $\text{kN}$, and (c) the horizontal crushing force acting across the gearbox housing.
>
> **Basis:** Static lift ($g = 9.81\text{ m/s}^2$); hook centered directly above CG; sling self-weight neglected for leg tension.
>
> **Step 1. Sling leg lengths and horizontal angles**
> $$L_1 = \sqrt{d_1^2 + H^2} = \sqrt{(0.60\text{ m})^2 + (1.20\text{ m})^2} = \sqrt{1.80\text{ m}^2} = 1.3416\text{ m}$$
> $$\theta_1 = \arctan\left(\frac{H}{d_1}\right) = \arctan\left(\frac{1.20\text{ m}}{0.60\text{ m}}\right) = 63.43^\circ$$
> $$L_2 = \sqrt{d_2^2 + H^2} = \sqrt{(1.20\text{ m})^2 + (1.20\text{ m})^2} = \sqrt{2.88\text{ m}^2} = 1.6971\text{ m}$$
> $$\theta_2 = \arctan\left(\frac{H}{d_2}\right) = \arctan\left(\frac{1.20\text{ m}}{1.20\text{ m}}\right) = 45.00^\circ$$
> Both angles exceed the $30^\circ$ ASME B30.9 minimum.
>
> **Step 2. Leg tensions $T_1$ and $T_2$**
> Total span $d_1 + d_2 = 0.60\text{ m} + 1.20\text{ m} = 1.80\text{ m}$, and weight $W = 2{,}400\text{ kgf} = (2{,}400\text{ kg})(9.81\text{ m/s}^2) = 23.54\text{ kN}$.
> $$T_1 = \frac{W \cdot d_2 \cdot L_1}{H(d_1 + d_2)} = \frac{(2{,}400\text{ kgf})(1.20\text{ m})(1.3416\text{ m})}{(1.20\text{ m})(1.80\text{ m})} = 1{,}788.9\text{ kgf} = 17.55\text{ kN}$$
> $$T_2 = \frac{W \cdot d_1 \cdot L_2}{H(d_1 + d_2)} = \frac{(2{,}400\text{ kgf})(0.60\text{ m})(1.6971\text{ m})}{(1.20\text{ m})(1.80\text{ m})} = 1{,}131.4\text{ kgf} = 11.10\text{ kN}$$
>
> **Step 3. Horizontal crushing force $F_h$ and equilibrium check**
> $$F_h = T_1 \cos\theta_1 = T_1 \left(\frac{d_1}{L_1}\right) = (1{,}788.9\text{ kgf})\left(\frac{0.60\text{ m}}{1.3416\text{ m}}\right) = 800.0\text{ kgf} = 7.85\text{ kN}$$
> Check vertical balance: $T_1(H/L_1) + T_2(H/L_2) = 1{,}600.0 + 800.0 = 2{,}400.0\text{ kgf} = W$.
>
> > [!success] Answer
> > (a) $L_1 = 1.34\text{ m}$ at $\theta_1 = 63.4^\circ$; $L_2 = 1.70\text{ m}$ at $\theta_2 = 45.0^\circ$.
> > (b) $T_1 = 1{,}789\text{ kgf}$ ($17.55\text{ kN}$); $T_2 = 1{,}131\text{ kgf}$ ($11.10\text{ kN}$).
> > (c) Horizontal crushing force $F_h = 800\text{ kgf}$ ($7.85\text{ kN}$).

## 2. Slings, hitches, $D/d$ ratio, and inspection criteria (ASME B30.9)

A lifting sling is the flexible tension assembly that links the rigid crane hook to the load. Because shop floors handle everything from red-hot foundry castings and rough-cut flame-beveled steel plate to mirror-finished ground turbine shafts, no single sling material fits every job. Picking the wrong sling family causes immediate failure: a polyester web sling will melt on a hot weldment or slice cleanly on an unpadded machined corner, while a bare alloy chain will gouge a precision bearing journal. *(ASME B30.9, Ch. 9-2; Klinke, Ch. 2)*

### 2.1 Four industrial sling families compared

| Sling type | Construction & grades | Design Factor (ASME B30.9) | Max operating temp (full rating) | Key strengths | Primary limitations |
|---|---|---|---|---|---|
| **Alloy steel chain** | Welded alloy links; **Grade 80, 100, or 120** (Grade 30/43/70 prohibited for overhead lifting) | **4:1** | $204\ ^\circ\text{C}$ ($400\ ^\circ\text{F}$); usable to $538\ ^\circ\text{C}$ ($1{,}000\ ^\circ\text{F}$) with derating | Best heat, abrasion, and cut resistance; repairable by manufacturer | Heavy to handle; mars finished surfaces; no shock stretch |
| **Wire rope** | Steel strands laid around a core: **$6\times 19$** (abrasion resistant) or **$6\times 36$** (flexible); **IWRC** (independent wire rope core) vs. **FC** (fiber core) | **5:1** | IWRC: $204\ ^\circ\text{C}$ ($400\ ^\circ\text{F}$); FC: $82\ ^\circ\text{C}$ ($180\ ^\circ\text{F}$) | High strength-to-weight, low stretch ($<1\%$), good general shop durability | Kinks permanently; birdcages on shock release; crushed by small $D/d$ |
| **Synthetic webbing** | Flat woven **nylon** (up to $10\%$ stretch) or **polyester** ($\approx 3\%$ stretch); stitched eyes | **5:1** | $90\ ^\circ\text{C}$ ($194\ ^\circ\text{F}$) ASME[^synth-temp] | Lightweight, wide bearing area protects painted and machined surfaces | Cut instantly by sharp edges; damaged by UV, heat, and chemicals |
| **Polyester roundsling** | Continuous loop of load-bearing polyester core yarns inside a color-coded protective jacket | **5:1** | $90\ ^\circ\text{C}$ ($194\ ^\circ\text{F}$) ASME[^synth-temp] | High capacity at tiny weight; conforms tightly to irregular shapes | Same cut and heat vulnerability as webbing; cover damage exposes core |

*(ASME B30.9-2021, pp. 5–38; OSHA 1910.184; Klinke)*

> [!tip] Quick fact
> Chemical compatibility split for synthetic slings: **nylon** resists alkalis (caustics) but is destroyed by **acids** and bleaches; **polyester** resists most weak **acids** and bleaches but is degraded by **strong alkalis**. Never swap nylon and polyester slings around plating tanks or chemical baths without checking the tag. *(ASME B30.9, Ch. 9-2; Klinke, Ch. 2)*

### 2.2 Basic hitch configurations and choke-angle derating

How a sling wraps around a load changes both its load-holding grip and its effective rated capacity. Three primary hitches govern shop rigging:

1. **Vertical (straight) hitch (100% of vertical WLL):** A single sling leg connects directly from the crane hook to a lifting lug or shackle on the load. It gives no control over load rotation, so a single vertical sling must never be used alone on an unbalanced or loose bundle.
2. **Choker hitch (75% for wire rope; 80% for chain and synthetics):** One eye passes through the other eye (or around a shackle) to form a slip-noose that cinches tighter as the load rises. Because the rope or webbing bends sharply through the choke point, ASME B30.9 derates single-part wire rope slings to **75%** of vertical WLL (70% for cable-laid) and alloy chain or synthetic slings to **80%** of vertical WLL, provided the **angle of choke is $120^\circ$ or greater**.
3. **Basket hitch (up to 200% of vertical WLL):** The sling cradles the underside of the load with both eyes on the hook. When both legs are strictly vertical ($90^\circ$) and the bend radius meets the minimum $D/d$ ratio, the sling carries twice its vertical rating. If the two legs incline inward at horizontal angle $\theta < 90^\circ$, multiply the vertical basket capacity by $\sin\theta$. *(ASME B30.9-2021, Ch. 9-2, pp. 13–16)*

![[rigging-02-hitches-and-dd-ratio.webp|480]]
*(a) Vertical, choker, and basket hitch ratings; (b) Wire rope sling efficiency loss as bend-to-rope ratio $D/d$ drops below 25:1.*

When a choker hitch wraps around a small-diameter shaft or bundle so the choke eye pulls tighter and the **angle of choke drops below $120^\circ$**, the sharp bend at the choke point further reduces capacity. Multiply the standard choker rating by the ASME B30.9 choke-angle reduction factor:

| Angle of choke (degrees) | Wire rope reduction factor (ASME B30.9 Table 9-2.10.1-1) | Synthetic web & roundsling reduction factor (WSTDA / ASME B30.9) |
|---|---|---|
| $120^\circ$ to $180^\circ$ | $1.00$ (full choker rating; $>135^\circ$ unstable) | $1.00$ (full choker rating) |
| $90^\circ$ to $119^\circ$ | $0.87$ | $0.82$ ($105^\circ\text{–}119^\circ$) / $0.71$ ($90^\circ\text{–}104^\circ$) |
| $60^\circ$ to $89^\circ$ | $0.74$ | $0.58$ |
| $30^\circ$ to $59^\circ$ | $0.62$ | $0.45$ (consult manufacturer) |
| $0^\circ$ to $29^\circ$ | $0.49$ | Do not use |

*(ASME B30.9-2021, Ch. 9-2, pp. 13–16)*

### 2.3 $D/d$ bending ratio and edge protection

> [!info] $D/d$ Ratio
> **The $D/d$ ratio** is the diameter of the curvature ($D$) around which a sling is bent (such as a shaft, hook saddle, pin, or load corner) divided by the nominal diameter ($d$) of the wire rope or component rope.
>
> Bending a wire rope over a small radius forces the outer strands into excessive tension while crushing the inner strands against the core, permanently reducing breaking strength.
>
> Formula: $D/d = \frac{\text{Bend diameter } D}{\text{Rope diameter } d}$
>
> *(ASME B30.9; Wire Rope Users Manual)*

For wire rope slings in a basket hitch, full rated capacity requires **$D/d \ge 25$** for mechanically spliced (swaged) slings and **$D/d \ge 15$** for hand-tucked spliced slings *(ASME B30.9-2021, Ch. 9-2, pp. 13–16)*. Bending a $25\text{ mm}$ wire rope directly around a $25\text{ mm}$ pin ($D/d = 1$) cuts its strength in half (**50% efficiency**) and permanently kinks the rope. For alloy chain slings, ASME B30.9 requires reducing rated capacity whenever $D/d < 6$. For synthetic web and roundslings, **any** unprotected $90^\circ$ steel edge acts like a knife under tension: ASME B30.9 mandates **edge protection** (engineered corner pads, cut-resistant sleeves, or heavy split-hose softeners) at every corner or rough surface. *(ASME B30.9, Ch. 9-2; Klinke, Ch. 2)*

### 2.4 Pre-use inspection and removal-from-service criteria

Every sling must undergo a visual **each-day / before-use inspection** by the rigger and a documented **periodic inspection** (at least annually for normal service, monthly to quarterly for severe service) by a designated person. A sling showing **any single condition below** must be immediately tagged out and removed from service *(ASME B30.9, Sec. 9-2.9; OSHA 1910.184)*:

- **All sling types:** Missing or unreadable identification tag (manufacturer, rated capacity for each hitch, size/grade); evidence of heat damage, weld spatter, or arc strikes; corrosion pitting; cracked, twisted, or deformed end fittings.
- **Wire rope slings:** **10 randomly distributed broken wires in one rope lay**, OR **5 broken wires in one strand in one rope lay**; wear or scraping of **1/3 the original diameter** of outside individual wires; **kinking, crushing, birdcaging** (sudden opening of strands), or core protrusion.
- **Alloy steel chain slings:** Wear reducing any link cross-section below ASME B30.9 Table 9-1.9.5-1 (typically **$\ge 10\%$ diameter loss**); **stretched (elongated)**, bent, twisted, or gouged links; any weld crack or unauthorized repair link (never use a bolt or hardware-store quick link to mend a lifting chain).
- **Synthetic web & roundslings:** Any **hole, tear, cut, snag, or embedded metal chips**; visible **red core warning yarns** (in web slings) or any puncture/tear in a roundsling cover exposing the white load-bearing core yarns; melting, charring, acid/caustic burns, or knots tied in any part of the sling (tying a knot cuts synthetic strength by up to 50% and is strictly prohibited). *(ASME B30.9, Sec. 9-2.9; OSHA 1910.184)*

> [!example] Worked Example 2. Wire-rope sling selection with choker and $D/d$ checks
> A solid carbon-steel shaft of diameter $D = 300\text{ mm}$ and length $L = 3.00\text{ m}$ ($\rho = 7{,}850\text{ kg/m}^3$) is to be lifted horizontally using two $13\text{ mm}$ ($1/2\text{ in.}$) $6\times 19$ IWRC mechanically spliced wire rope slings in **choker hitches**, rigged symmetrically as a 2-leg bridle at a horizontal sling angle $\theta = 60^\circ$. Each sling has a vertical WLL of $2{,}200\text{ kgf}$, and the measured angle of choke around the shaft is $105^\circ$. Verify (a) the shaft mass and tension per leg, (b) the $D/d$ bending ratio, and (c) whether the selected sling meets ASME B30.9 derated choker capacity.
>
> **Basis:** Static lift ($g = 9.81\text{ m/s}^2$); symmetric CG; ASME B30.9 choker base factor $0.75$ and Table 9-2.10.1-1 choke-angle factor.
>
> **Step 1. Shaft volume, mass, and leg tension**
> $$V = \frac{\pi D^2}{4} L = \frac{\pi (0.300\text{ m})^2}{4}(3.00\text{ m}) = 0.21206\text{ m}^3$$
> $$m = \rho V = (7{,}850\text{ kg/m}^3)(0.21206\text{ m}^3) = 1{,}664.7\text{ kg} \quad (W = 16.33\text{ kN})$$
> $$T_{\text{leg}} = \frac{W}{2\sin\theta} = \frac{1{,}664.7\text{ kgf}}{2\sin 60^\circ} = \frac{1{,}664.7\text{ kgf}}{1.7321} = 961.1\text{ kgf} \quad (9.43\text{ kN})$$
>
> **Step 2. $D/d$ ratio check**
> $$D/d = \frac{300\text{ mm}}{13\text{ mm}} = 23.1$$
> Since $23.1$ is right below the $25:1$ full-rating threshold for mechanically spliced wire rope ($\approx 98\%$ bending efficiency), bending loss around the shaft body is negligible compared to the choker derating.
>
> **Step 3. Derated choker capacity**
> Base choker capacity ($\ge 120^\circ$):
> $$\text{WLL}_{\text{choke,base}} = 0.75 \times 2{,}200\text{ kgf} = 1{,}650.0\text{ kgf}$$
> For choke angle $105^\circ$ (in the $90^\circ\text{–}119^\circ$ bracket), ASME B30.9 reduction factor $= 0.87$:
> $$\text{WLL}_{\text{choke,eff}} = 1{,}650.0\text{ kgf} \times 0.87 = 1{,}435.5\text{ kgf}$$
> Utilization: $961.1 / 1{,}435.5 = 67.0\% \le 100\%$.
>
> > [!success] Answer
> > (a) Shaft mass $= 1{,}665\text{ kg}$ ($16.33\text{ kN}$); leg tension $= 961\text{ kgf}$ ($9.43\text{ kN}$).
> > (b) $D/d = 23.1$ (minimal bending loss).
> > (c) **Pass**: derated choker WLL is $1{,}436\text{ kgf}$ ($67.0\%$ utilization).

## 3. Rigging hardware: shackles, eyebolts, hoist rings, hooks, turnbuckles, and wire rope clips (ASME B30.26 & B30.10)

Forged steel rigging hardware forms the mechanical joints between slings, crane hooks, and machine lifting lugs. Every piece of overhead lifting hardware is drop-forged carbon or alloy steel, heat-treated for ductility so it bends visibly before fracturing, and permanently forged with the **manufacturer's trademark, size, and Working Load Limit (WLL)**. Hardware is designed primarily for **in-line axial tension**. Pulling a shackle or eyebolt off-axis introduces severe bending moments that slash its safe capacity to a fraction of the stamped WLL. *(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*

### 3.1 Shackles: types, pins, and side-loading derating

A **shackle** is a U-shaped forged steel clevis closed by a removable pin. Two body shapes exist in shop cribs:
- **Anchor (Bow) shackle:** Wide, O-shaped rounded bow that gives generous room for multiple sling eyes and permits off-axis side loading **in the plane of the bow** (with mandatory derating).
- **Chain (D) shackle:** Narrow, parallel-sided D-shaped body built strictly for **in-line pulls** (connecting a single chain or sling eye). **Never side-load a D-shackle** or crowd two sling legs into it, because angular pull spreads the narrow ears and bends the pin. *(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*

Three pin mechanisms match different lift durations:
1. **Screw pin:** Threads directly into one ear; fast for temporary pick-and-place shop lifts. Must be tightened finger-tight plus a snug seating (never use a cheater bar); if the load can rotate, mouse the pin with wire or switch to a bolt-type shackle.
2. **Bolt-type (safety) shackle:** Threaded bolt secured with a hex nut and **cotter pin**. Mandatory for semi-permanent installations, overhead lifts where rigging may shift or rotate, and any lift where a screw pin could back out.
3. **Round pin:** Held only by a cotter pin with no threads; strictly for in-line tie-downs and **never side-loaded**. *(ASME B30.26, Ch. 26-2, pp. 9–15)*

| Angle of load off in-line centerline (in plane of bow) | Usable WLL (Screw-pin & bolt-type **Anchor/Bow** shackles) | Chain (D) & Round-pin shackles |
|---|---|---|
| $0^\circ$ to $5^\circ$ (in-line) | $100\%$ of stamped WLL | $100\%$ of stamped WLL |
| $6^\circ$ to $45^\circ$ | **$70\%$** ($30\%$ reduction) | **Prohibited** |
| $46^\circ$ to $90^\circ$ | **$50\%$** ($50\%$ reduction) | **Prohibited** |
| Greater than $90^\circ$ | **Prohibited** ($0\%$) | **Prohibited** |

*(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*

> [!tip] Quick fact
> **Choker-hitch shackle orientation:** When using a screw-pin shackle to form a choker hitch, always put the **pin through the sling eye** and let the **running (live) sling line slide against the smooth bow**, never against the pin. If the running line rides on the pin, friction as the choke tightens can rotate the pin and unscrew it mid-lift. Also never replace a lost shackle pin with an ordinary hex bolt, and remove any shackle with $\ge 10\%$ wear or bent ears. *(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*

### 3.2 Eyebolts versus swivel hoist rings

Machine housings, electric motors, and gearboxes commonly feature tapped holes on top for threaded lifting points. Choosing the wrong threaded fitting is one of the most frequent shop rigging accidents:

- **Plain (unshouldered) machinery eyebolt:** No collar between the eye and threaded shank. Rated **strictly for $0^\circ$ vertical pulls**. Any angular pull bends the unbraced shank right at the first thread root and snaps it cleanly.
- **Shoulder-pattern machinery eyebolt:** Features a forged bearing collar (shoulder) that must seat **100% flush** against the machined load surface. Pull must stay strictly **in the plane of the eye** (never perpendicular to the eye). If the eye does not line up with the sling plane when tightened, place thin steel **shims (washers)** under the shoulder so it aligns while seated tight; **never back off (unscrew) an eyebolt** to line up the eye. Minimum thread engagement is **$1.5D$** in steel and **$2.5D$** in aluminum or cast iron *(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*. Even when properly seated, angular pulls severely cut capacity (per ASME B30.26 / DOE-STD-1090): capacity drops to roughly **55%–65% at $15^\circ$**, **30%–35% at $30^\circ$**, and just **25% at $45^\circ$** off vertical; pulls beyond $45^\circ$ are prohibited.
- **Swivel hoist ring (articulated lifting point):** Uses a heavy forged bail mounted on a bushing that **swivels $360^\circ$** and **pivots $180^\circ$** so the bail aligns with the sling pull at any angle. A properly torqued swivel hoist ring retains **100% of its rated WLL at all angles from $0^\circ$ to $90^\circ$** and cannot unscrew itself when a suspended load rotates. *(ASME B30.26, Ch. 26-2, pp. 9–15)*

![[rigging-03-hardware-loading.webp|480]]
*(a) Anchor shackle side-loading zones per ASME B30.26; (b) Plain eyebolt, shouldered eyebolt, and swivel hoist ring angular behavior; (c) Correct forged wire rope clip orientation ("never saddle a dead horse").*

### 3.3 Crane and hoist hooks (ASME B30.10)

A crane hook is a curved cantilever beam designed so the load rests centered in the **saddle (bowl)** directly below the shank centerline. **Tip-loading** (hanging a sling on the point/tip of the hook) drastically increases the bending moment arm and can open or fracture a hook at less than half its rated load. A spring-loaded **safety latch** bridges the throat opening to retain loose slings during slack conditions, though the latch itself is never load-bearing. *(ASME B30.10, Ch. 10-1)*

Under modern **ASME B30.10-2024**, remove a hook from service immediately if inspection reveals:
- **Throat opening increase $> 5\%$** of original dimension, **not to exceed $6\text{ mm}$ ($1/4\text{ in.}$)**.[^osha-hook-split]
- **Any visibly apparent bend or twist** from the plane of the unbent hook (zero-degree tolerance under ASME B30.10).[^osha-hook-split]
- **Wear exceeding $10\%$** of the original cross-section dimension at the saddle or load pin.
- Any crack, nick, gouge, heat/weld damage, inoperative latch, or missing identification. *(ASME B30.10, Ch. 10-1)*

### 3.4 Turnbuckles and wire rope clips

A **turnbuckle** adjusts sling length or tension on asymmetric lifts using a hollow body with one **right-hand** and one **left-hand** threaded end fitting. End fittings come in **eye**, **jaw** (clevis with pin), and **hook** styles; **hook-end turnbuckles are prohibited for overhead lifting** because slackening lets the hook unseat. Always lock turnbuckle threads with jam nuts or seizing wire if vibration is present. *(ASME B30.26, Ch. 26-2, pp. 9–15)*

When forming an eye termination in wire rope in the field using **forged U-bolt wire rope clips** (never malleable cast-iron clips, which are prohibited for overhead lifting), follow ASME B30.26 and Crosby G-450 assembly rules:
1. **Orientation ("Never saddle a dead horse"):** Place the forged **saddle** on the **live (load-bearing) end** of the wire rope and the **U-bolt** over the **dead (short turnback) end**. Reversing clips crushes the live strands under the thin U-bolt and cuts termination efficiency by $40\%$ or more.
2. **Thimble and clip count:** Always insert a heavy-duty **thimble** inside the eye to preserve $D/d$ geometry. Install the manufacturer's required number of clips (typically 2 clips for $6\text{ mm}$ rope, 3 clips for $10\text{–}16\text{ mm}$ rope, 4 clips for $19\text{ mm}$ rope) spaced at roughly **$6d$** (six rope diameters) apart; place the first clip one base width from the dead end.
3. **Torque and retighten:** Tighten nuts evenly with a torque wrench, apply the **first working load** to seat the rope strands, and **retighten to full specified torque** (rope diameter shrinks slightly under initial tension). Properly installed forged clips achieve **$80\%$ efficiency** for rope sizes up to $22\text{ mm}$ ($7/8\text{ in.}$) and **$90\%$ efficiency** for $25\text{ mm}$ ($1\text{ in.}$) and larger. *(ASME B30.26, Ch. 26-1, pp. 4–7; Crosby)*

> [!example] Worked Example 3. Shackle, eyebolt, and swivel hoist ring check at $45^\circ$
> A $1{,}800\text{ kg}$ electric motor is lifted by a symmetric 2-leg sling rigged at $45^\circ$ from horizontal (meaning each leg also pulls at $45^\circ$ off vertical). Check whether the following hardware options at each of the two lifting points satisfy ASME B30.26: (a) a $2.0\text{ t}$ ($2{,}000\text{ kgf}$) screw-pin anchor shackle pulled in the plane of the bow, (b) a $3.2\text{ t}$ ($3{,}200\text{ kgf}$) shouldered machinery eyebolt seated flush with the eye aligned in the sling plane, and (c) a $2.0\text{ t}$ ($2{,}000\text{ kgf}$) swivel hoist ring.
>
> **Basis:** Static lift ($g = 9.81\text{ m/s}^2$); ASME B30.26 side-loading factor $0.70$ for anchor shackles at $45^\circ$; DOE-STD-1090 / ASME B30.26 conservative factor $0.25$ for shouldered eyebolts at $45^\circ$.
>
> **Step 1. Tension per sling leg**
> $$T = \frac{W}{2\sin\theta} = \frac{1{,}800\text{ kgf}}{2\sin 45^\circ} = \frac{1{,}800\text{ kgf}}{1.4142} = 1{,}272.8\text{ kgf} \quad (12.49\text{ kN})$$
>
> **Step 2. Check $2.0\text{ t}$ anchor shackle at $45^\circ$**
> $$\text{WLL}_{\text{shackle},45^\circ} = 0.70 \times 2{,}000\text{ kgf} = 1{,}400.0\text{ kgf}$$
> Since $1{,}400.0\text{ kgf} \ge 1{,}272.8\text{ kgf}$ ($90.9\%$ utilization), the anchor shackle **passes**.
>
> **Step 3. Check $3.2\text{ t}$ shouldered eyebolt at $45^\circ$**
> $$\text{WLL}_{\text{eyebolt},45^\circ} = 0.25 \times 3{,}200\text{ kgf} = 800.0\text{ kgf}$$
> Since $800.0\text{ kgf} < 1{,}272.8\text{ kgf}$, the $3.2\text{ t}$ shouldered eyebolt **fails** (would require a vertical WLL of at least $1{,}272.8 / 0.25 = 5{,}091\text{ kgf}$).
>
> **Step 4. Check $2.0\text{ t}$ swivel hoist ring at $45^\circ$**
> Swivel hoist rings retain $100\%$ WLL at any angle:
> $$\text{WLL}_{\text{swivel},45^\circ} = 1.00 \times 2{,}000\text{ kgf} = 2{,}000.0\text{ kgf} \ge 1{,}272.8\text{ kgf} \quad (63.6\%\text{ utilization})$$
>
> > [!success] Answer
> > Leg tension $= 1{,}273\text{ kgf}$ ($12.49\text{ kN}$).
> > (a) $2.0\text{ t}$ anchor shackle: **Pass** (derated WLL $= 1{,}400\text{ kgf}$).
> > (b) $3.2\text{ t}$ shouldered eyebolt: **Fail** (derated WLL $= 800\text{ kgf}$; needs $\ge 5.1\text{ t}$ vertical rating).
> > (c) $2.0\text{ t}$ swivel hoist ring: **Pass** (full WLL $= 2{,}000\text{ kgf}$).

## 4. Below-the-hook devices and shop hoisting equipment (ASME B30.20, B30.16, B30.2)

When lifting a long lathe bed, a thin-walled heat exchanger shell, or a fragile sheet-metal enclosure, rigging two angled slings directly to the load's ends squeezes the workpiece inward with horizontal crushing force $F_h = W/(2\tan\theta)$. Below-the-hook structural beams eliminate that crushing load by keeping the lower slings completely vertical, while overhead cranes, chain falls, and lever hoists provide the vertical lifting force. *(ASME B30.20, Ch. 20-1; ASME B30.16, Ch. 16-2)*

### 4.1 Spreader beams versus lifting beams (ASME B30.20 & BTH-1)

Although shop crews often mix up the names, a **spreader beam** and a **lifting beam** carry loads through completely different structural mechanisms:

| Feature | Spreader beam (spreader bar) | Lifting beam (strongback) |
|---|---|---|
| **Hook connection** | Suspended by two angled upper slings from the crane hook to the beam ends | Single central lifting lug or bail attached directly to the crane hook |
| **Lower sling angle** | Vertical ($90^\circ$); zero horizontal crushing on load | Vertical ($90^\circ$); zero horizontal crushing on load |
| **Primary internal stress** | **Axial compression** ($C = \frac{W_{\text{tot}}}{2\tan\theta}$); fails by column **buckling** | **Bending moment** ($M_{\max} = \frac{WL}{4}$ for center pick); fails by flange yielding or lug cracking |
| **Headroom required** | **High** (upper slings need vertical clearance) | **Low** (fits under low shop ceilings and crane bridges) |
| **Self-weight** | **Lighter** (a pipe or hollow structural tube resists compression efficiently) | **Heavier** (requires a deep I-beam or box section to resist bending) |

*(ASME B30.20, Ch. 20-1; ASME BTH-1, Ch. 3)*

![[rigging-04-spreader-vs-lifting-beam.webp|480]]
*Structural comparison between (a) a spreader beam carrying axial compression from angled upper slings and (b) a lifting beam carrying bending moment from a single center pick.*

For a spreader beam of mass $m_{\text{bar}}$ lifting a load of mass $m_{\text{load}}$ with upper slings at horizontal angle $\theta$, the **gross load** carried by the upper slings is $W_{\text{tot}} = (m_{\text{load}} + m_{\text{bar}})g$. Each upper sling carries $T_{\text{top}} = \frac{W_{\text{tot}}}{2\sin\theta}$, and the bar resists an axial compressive force $C_{\text{bar}} = \frac{W_{\text{tot}}}{2\tan\theta}$. Under ASME B30.20, every below-the-hook device must carry a permanent nameplate showing its **rated load**, **self-weight** (if over $45\text{ kg}$ / $100\text{ lb}$), manufacturer, and serial number. *(ASME B30.20, Ch. 20-1)*

### 4.2 Manual chain hoists, lever hoists, and overhead shop cranes

Machine shops use four main hoisting machines, each governed by specific ASME B30 standards:
- **Manual spur-geared chain hoist (chain fall, ASME B30.16):** An operator pulls an endless hand chain driving a pocket wheel and spur-gear reduction train that turns a load-chain sheave. A **Weston-style mechanical load brake** automatically locks the load whenever the operator lets go of the hand chain.
- **Ratchet lever hoist (come-along, ASME B30.21):** Hand-operated lever with pawl-and-ratchet drive used for short vertical lifts, horizontal pulling, and load alignment in tight quarters. Never slip a cheater pipe over the lever handle, as the handle is engineered to bend as an overload warning.
- **Electric wire-rope or chain hoist (ASME B30.16):** Motor-driven hoist mounted on a monorail trolley or jib crane. Equipped with an **upper limit switch** to prevent **two-blocking** (crashing the lower hook block into the upper hoist drum/frame and snapping the wire rope). **Never use the upper limit switch as a routine operating stop**; it is strictly an emergency backup.
- **Overhead bridge and gantry cranes (ASME B30.2):** Provide 3-axis shop coverage via **bridge travel** (along the bay runway rails), **trolley travel** (across the bridge girder), and **hoist** (vertical). Never **side-pull** a load across the floor with an overhead hoist; hoisting drums, wire rope guides, and bridge girders are engineered strictly for vertical pulls. *(ASME B30.2, Ch. 2-3; ASME B30.16, Ch. 16-2)*

For any manual hoist or block-and-tackle system, **Velocity Ratio ($\text{VR}$)** is the distance moved by the input hand effort divided by the vertical distance lifted by the load (for a simple multi-sheave block-and-tackle, $\text{VR}$ equals $n$, the number of supporting rope parts running to the moving lower block). Accounting for gear and bearing friction through mechanical efficiency $\eta$, the actual **Mechanical Advantage ($\text{MA}$)** and required hand pull $F_{\text{hand}}$ are:

$$\text{MA} = \eta \cdot \text{VR} = \frac{W}{F_{\text{hand}}} \implies F_{\text{hand}} = \frac{W}{\eta \cdot \text{VR}}$$

> [!example] Worked Example 4. Spreader beam forces and manual chain-hoist pull effort
> (a) A $4{,}000\text{ kg}$ lathe bed is lifted vertically using a $200\text{ kg}$ spreader beam suspended from an overhead crane hook by two upper slings angled at $\theta = 60^\circ$ from horizontal. Find the lower sling leg tension, gross hook load, upper sling leg tension, and axial compressive force in the spreader bar.
> (b) In an adjacent maintenance bay, a technician raises a $1{,}500\text{ kg}$ centrifugal pump using a manual spur-geared chain hoist with velocity ratio $\text{VR} = 40$ and mechanical efficiency $\eta = 75\%$. Calculate the required hand-chain pull force in $\text{N}$ and $\text{kgf}$.
>
> **Basis:** Static lifts ($g = 9.81\text{ m/s}^2$); symmetric load CG; vertical lower slings.
>
> **Step 1. Lower sling tension and gross hook load (Part a)**
> Lower slings carry only the lathe bed ($m_{\text{bed}} = 4{,}000\text{ kg}$) vertically:
> $$T_{\text{lower}} = \frac{4{,}000\text{ kgf}}{2} = 2{,}000.0\text{ kgf} = 19.62\text{ kN}$$
> Gross load carried by the crane hook and upper slings includes the spreader beam:
> $$W_{\text{tot}} = 4{,}000\text{ kgf} + 200\text{ kgf} = 4{,}200.0\text{ kgf} = 41.20\text{ kN}$$
>
> **Step 2. Upper sling tension and spreader bar compression (Part a)**
> $$T_{\text{upper}} = \frac{W_{\text{tot}}}{2\sin 60^\circ} = \frac{4{,}200.0\text{ kgf}}{2(0.86603)} = 2{,}424.9\text{ kgf} = 23.79\text{ kN}$$
> $$C_{\text{bar}} = \frac{W_{\text{tot}}}{2\tan 60^\circ} = \frac{4{,}200.0\text{ kgf}}{2(1.73205)} = 1{,}212.4\text{ kgf} = 11.89\text{ kN}$$
>
> **Step 3. Chain hoist mechanical advantage and hand pull (Part b)**
> $$\text{MA} = \eta \cdot \text{VR} = 0.75 \times 40 = 30.0$$
> $$W_{\text{pump}} = (1{,}500\text{ kg})(9.81\text{ m/s}^2) = 14{,}715\text{ N}$$
> $$F_{\text{hand}} = \frac{W_{\text{pump}}}{\text{MA}} = \frac{14{,}715\text{ N}}{30.0} = 490.5\text{ N} = 50.0\text{ kgf}$$
>
> > [!success] Answer
> > (a) $T_{\text{lower}} = 2{,}000\text{ kgf}$ ($19.62\text{ kN}$); $W_{\text{gross}} = 4{,}200\text{ kgf}$ ($41.20\text{ kN}$); $T_{\text{upper}} = 2{,}425\text{ kgf}$ ($23.79\text{ kN}$); $C_{\text{bar}} = 1{,}212\text{ kgf}$ ($11.89\text{ kN}$).
> > (b) Required hand pull $F_{\text{hand}} = 490.5\text{ N}$ ($50.0\text{ kgf}$).

## 5. Standard crane and hoist hand signals and lift communication (ASME B30.2 & B30.5)

An active machine shop or fabrication bay generates continuous noise from grinders, air compressors, chip conveyors, and presses. Shouted verbal commands get lost or misheard, and improvised hand waving causes operators to jog a 5-tonne load in the wrong direction. ASME B30.2 (overhead and gantry cranes) and ASME B30.5 (mobile cranes) establish a single universal visual language so any qualified rigger and crane operator can coordinate silently and unambiguously. *(ASME B30.2, Sec. 2-3.3)*

### 5.1 One-signalperson rule and the Emergency Stop exception

> [!tip] Quick fact
> **One-signalperson rule:** Only **one designated signalperson** directs the crane operator during a lift. That person wears high-visibility apparel and maintains continuous line of sight. **One universal exception applies:** an **Emergency Stop** signal may be given by **anyone** on the shop floor, and the crane operator must obey it immediately. *(ASME B30.2, Sec. 2-3.3)*

Never assign the signalperson to hold a tagline, steady the load, or unhook shackles while directing the crane. Multi-tasking splits visual attention and causes accidental gestures that the operator may misread as motion commands. *(ASME B30.2, Sec. 2-3.3)*

### 5.2 Essential ASME B30.2 overhead crane hand signals

![[rigging-05-hand-signals-chart.webp|480]]
*Standard ASME B30.2 overhead and gantry crane hand signals (plus universal Dog Everything pause signal from ASME B30.5).*

| Signal | Physical hand and arm gesture | Crane operator action |
|---|---|---|
| **Hoist** | Forearm vertical, forefinger pointing up; move hand in small horizontal circles | Raise hook/load smoothly |
| **Lower** | Arm extended downward, forefinger pointing down; move hand in small horizontal circles | Lower hook/load smoothly |
| **Bridge travel** | Arm extended forward, hand open and slightly raised; make pushing motion in direction of travel | Move overhead bridge along bay runway |
| **Trolley travel** | Palm up, fingers closed, thumb pointing in direction of motion; jerk hand horizontally | Move trolley across the bridge girder |
| **Multiple trolleys** | Hold up 1 finger for block marked "1" or 2 fingers for block marked "2", then give regular motion signal | Select main or auxiliary trolley before moving |
| **Move slowly** | Give any motion signal with one hand while holding the other hand motionless directly in front of it | Creep/inch the hook or bridge at minimum speed |
| **Stop** | One arm extended horizontally, palm down; move arm back and forth horizontally | Cease current crane motion smoothly |
| **Emergency stop** | **Both** arms extended horizontally, palms down; sweep both arms rapidly back and forth | Arrest all crane functions immediately |
| **Magnet is disconnected** | Operator spreads both hands apart, palms up | Confirms lifting magnet is de-energized before approach |
| **Dog everything** *(B30.5)* | Clasp both hands firmly together in front of body/waist | Pause lift and engage mechanical holding brakes |

*(ASME B30.2, Sec. 2-3.3; ASME B30.5, Sec. 5-3.3)*

### 5.3 Blind lifts and radio protocol

When a load must be lowered into a machine pit, through a floor hatch, or behind a tall press where the operator loses direct sight of the hook, switch to a **dedicated two-way radio channel** (never cell phones). Use continuous countdown phrasing (*"Lowering... 1 meter... 0.5 meter... stop"*). If radio transmission drops out or breaks up for even a single second, the operator must **stop all crane motion immediately** until clear communication is restored. *(ASME B30.2, Sec. 2-3.3)*

## 6. Heavy shop handling, machine moving, and lift safety practice

Many machine shop bays lack overhead bridge cranes over every corner, or ceiling clearance is too low to hoist a tall CNC machining center. Moving heavy equipment safely across a shop floor then relies on controlled floor-handling gear: taglines, hydraulic jacks, hardwood cribbing, and steel machinery skates. These operations build directly on the shop PPE, LOTO, and 5S housekeeping rules introduced in [[Hand tools & bench work]]. *(Klinke; DOLE OSHS)*

### 6.1 Test lifts, taglines, and exclusion zones

Every overhead shop lift follows three non-negotiable floor-safety steps:
1. **Test lift (150 mm / 6 in. hover check):** Hoist the load just $100\text{–}150\text{ mm}$ ($4\text{–}6\text{ in.}$) clear of the floor or cribbing and stop. Verify that the hoist brake holds without slipping, the load hangs level (confirming CG alignment), all sling legs carry balanced tension, and corner pads remain seated. If the load tilts, lower it immediately and re-rig.
2. **Taglines (non-conductive rope):** Attach one or two dry synthetic or fiber **taglines** to control load spin and swing from a safe distance outside the fall shadow. Never wrap a tagline around your wrist, waist, or hand, and never place hands directly on a suspended load or between a load and a fixed machine frame (pinch point).
3. **Exclusion zone:** Clear all non-essential personnel from the travel path, sound the crane warning bell/horn, and enforce the absolute rule: **never walk, stand, or reach beneath a suspended load**. *(ASME B30.2, Sec. 2-3; Klinke, Ch. 1)*

### 6.2 Hydraulic jacking and hardwood box cribbing

A **hydraulic toe jack** (with a low lifting claw that slips under a $25\text{ mm}$ machine gap) or bottle jack lifts heavy machinery incrementally off the floor. Because hydraulic seals and check valves can fail suddenly without warning, follow the **"crib as you go" rule**: never leave a load resting solely on hydraulic jacks, and never put hands or feet underneath a jacked machine. Slide hardwood timber cribbing underneath the machine base in $25\text{–}50\text{ mm}$ increments as the jack rises. *(Klinke)*

Construct **interlocked box cribbing** from sound, straight, knot-free **hardwood** (such as oak or apitong, allowable perpendicular-to-grain bearing stress $\sigma_{\text{allow}} \approx 3.0\text{–}3.5\text{ MPa}$); avoid soft pine or cracked scrap lumber, and never use hollow concrete masonry blocks, which shatter explosively under point loads. Lay two parallel timbers per tier rotated $90^\circ$ on each alternating layer so the load transfers through **four square overlap pads** ($A_{\text{crib}} = 4 b^2$, where $b$ is timber width). Keep the total crib height $H$ at or below **three times the effective base width ($H \le 3B$)** to prevent sideways toppling. *(Klinke)*

### 6.3 Machinery skates (Hilman rollers) and 3-point stability

**Machinery skates** (compact low-profile steel roller dollies) allow a crew to roll a 5-tonne lathe or press smoothly across a concrete shop floor. Always rig skates in a **3-point configuration**: one **steerable front skate** (with a swivel top plate and steering tongue) paired with two **fixed rear skates** connected by a tie bar. Three points define a unique plane, guaranteeing that every skate stays firmly loaded even across minor floor undulations, whereas a 4-skate setup can rock diagonally and overload two skates. Keep the machine's **CG strictly inside the triangular support footprint** formed by the three skates, sweep the concrete path completely free of metal chips and pebbles (a single M10 nut can lock a steel roller and tip a skate), and verify the concrete slab's point-load capacity before rolling. *(Klinke)*

![[rigging-06-machine-moving-cribbing.webp|480]]
*(a) Plan view of a 3-point machinery skate layout keeping the load CG inside the support triangle; (b) Interlocked hardwood box cribbing maintaining $H \le 3B$ stability.*

### 6.4 Philippine regulatory context (DOLE OSHS & PSME Code)

In Philippine industrial plants and machine shops, rigging and material handling fall under the Department of Labor and Employment **Occupational Safety and Health Standards (OSHS)** and the **PSME Code**:
- **DOLE OSHS Rule 1150 (Materials Handling and Storage):** Mandates clear, marked aisles with safe mechanical-handling clearances, stable interlocked stacking and blocking against sliding or collapse, clean hazard-free floors, and guarding of open pits and floor openings *(DOLE OSHS, Rule 1150, p. 60)*.
- **DOLE OSHS Rule 1415 (Hoisting Equipment / Cranes & Slings):** Requires every crane, hoist, chain, and wire rope sling to be clearly marked with its safe working load, inspected periodically by a competent person, operated only by authorized trained operators, and fitted with functional safety latches and limit switches; riding on loads or hooks is strictly prohibited *(DOLE OSHS, Rule 1415)*.
- **LOTO and PPE integration:** Before detaching or rigging any powered industrial machine, isolate and lock out all electrical, hydraulic, and pneumatic energy sources per [[Hand tools & bench work]] Section 1.1, and wear ANSI Z87.1 eye protection, hard hats (mandatory under overhead crane bays), steel-toe leather boots, and cut-resistant leather rigging gloves.

> [!example] Worked Example 5. 3-point machinery skate loads and cribbing bearing stress
> A $3{,}600\text{ kg}$ vertical milling machine is rolled across a shop floor on a 3-point machinery skate set: one steerable front skate at $x = 0$ and two symmetric fixed rear skates at $x = 1.50\text{ m}$. The machine's center of gravity lies at $x_{\text{CG}} = 0.90\text{ m}$ behind the front skate (centered laterally). (a) Find the load carried by the front skate and by each rear skate. (b) When the rear end is temporarily landed on a single 2-timber-per-layer hardwood box crib built from $100\text{ mm} \times 100\text{ mm}$ oak timbers ($\sigma_{\text{allow}} = 3.5\text{ MPa}$), compute the timber bearing stress and factor of safety against crushing.
>
> **Basis:** Rigid machine base ($g = 9.81\text{ m/s}^2$); level floor; 4 square overlap bearing pads per box crib ($A = 4b^2$).
>
> **Step 1. Skate reactions by moment equilibrium**
> Taking moments about the front skate ($x = 0$):
> $$R_{\text{rear,total}} = W \left(\frac{x_{\text{CG}}}{L_{\text{wb}}}\right) = (3{,}600\text{ kgf})\left(\frac{0.90\text{ m}}{1.50\text{ m}}\right) = 2{,}160.0\text{ kgf} = 21.19\text{ kN}$$
> Because the CG is laterally centered between the two rear skates:
> $$R_{\text{each rear}} = \frac{2{,}160.0\text{ kgf}}{2} = 1{,}080.0\text{ kgf} = 10.59\text{ kN}$$
> Front skate reaction by vertical equilibrium:
> $$R_{\text{front}} = 3{,}600.0\text{ kgf} - 2{,}160.0\text{ kgf} = 1{,}440.0\text{ kgf} = 14.13\text{ kN}$$
>
> **Step 2. Hardwood box crib bearing area and stress**
> Four $100\text{ mm} \times 100\text{ mm}$ overlap squares:
> $$A_{\text{crib}} = 4 b^2 = 4(0.100\text{ m})^2 = 0.0400\text{ m}^2$$
> $$\sigma_b = \frac{R_{\text{rear,total}}}{A_{\text{crib}}} = \frac{21.19\text{ kN}}{0.0400\text{ m}^2} = 529.7\text{ kPa} = 0.530\text{ MPa}$$
>
> **Step 3. Factor of safety against perpendicular grain crushing**
> $$\text{FS} = \frac{\sigma_{\text{allow}}}{\sigma_b} = \frac{3.5\text{ MPa}}{0.530\text{ MPa}} = 6.61$$
>
> > [!success] Answer
> > (a) Front skate $= 1{,}440\text{ kgf}$ ($14.13\text{ kN}$); each rear skate $= 1{,}080\text{ kgf}$ ($10.59\text{ kN}$).
> > (b) Cribbing bearing stress $= 0.530\text{ MPa}$ ($\text{FS} = 6.61$ against $3.5\text{ MPa}$ allowable).

## 7. Self-checks

> [!question]- 1. A $1{,}000\text{ kg}$ casting is lifted with a symmetric 2-leg sling. How does the tension per leg change when the rigger shortens the headroom so the horizontal sling angle drops from $60^\circ$ to $30^\circ$?
> > [!success]- Answer
> > At $60^\circ$, $T = 1{,}000 / (2 \sin 60^\circ) = 577.4\text{ kgf}$ per leg. At $30^\circ$, $T = 1{,}000 / (2 \sin 30^\circ) = 1{,}000.0\text{ kgf}$ per leg (each leg now carries the entire load weight, a $73.2\%$ jump in tension, and the horizontal crushing force triples from $288.7\text{ kgf}$ to $866.0\text{ kgf}$).

> [!question]- 2. Why must a screw-pin shackle in a choker hitch be rigged with the pin through the sling eye and the live running line sliding over the bow?
> > [!success]- Answer
> > If the live running line rides against the screw pin, sliding friction as the choke cinches tight under load can rotate the pin and unscrew it mid-lift and drop the load. Placing the running line over the smooth forged bow keeps torsional friction off the threaded pin.

> [!question]- 3. A rigid $6{,}000\text{ kg}$ steel machine base is lifted with a 4-leg wire-rope bridle at $60^\circ$ horizontal with no equalizing device. Why is sizing each leg for $6{,}000 / (4 \sin 60^\circ) = 1{,}732\text{ kgf}$ unsafe?
> > [!success]- Answer
> > A 4-leg lift on a rigid load is statically indeterminate: millimeter differences in sling length or lug height can shift the entire load onto just two diagonally opposite legs (requiring $6{,}000 / (2 \sin 60^\circ) = 3{,}464\text{ kgf}$ per leg) or at best three legs ($2{,}309\text{ kgf}$). Under ASME B30.9, rigid 4-leg lifts without equalizers are never rated on 4 legs.

> [!question]- 4. A shop technician finds a crane hook with a $7\%$ increase in throat opening and a slight visible twist of $4^\circ$. Does it pass inspection?
> > [!success]- Answer
> > **No.** Under ASME B30.10-2024, the hook fails on **both** counts: throat opening exceeds the $5\%$ (max $6\text{ mm}$) limit, and ASME B30.10 allows **zero visible bend or twist** from the plane of the unbent hook. Even though older OSHA 1910.179 text mentions $15\%$ throat opening and $10^\circ$ twist, modern shop practice enforces the stricter ASME B30.10 threshold and removes the hook immediately.

> [!question]- 5. When should a shop rigger choose a lifting beam over a spreader beam?
> > [!success]- Answer
> > Choose a **lifting beam** when overhead **headroom is severely restricted** (for example, lifting a long shaft directly beneath a low crane bridge), because a lifting beam connects directly to the hook at its center and needs no tall angled upper slings. Accept its higher self-weight (required to resist bending moment $M = WL/4$) and deduct it from the crane's gross capacity.

> [!question]- 6. During an overhead lift, a helper holding a tagline spots a sling catching on a lathe handwheel and waves both arms horizontally back and forth with palms down. The designated signalperson has not reacted yet. What must the crane operator do?
> > [!success]- Answer
> > **Stop all crane functions immediately.** Both arms extended horizontally, palms down, sweeping back and forth is the ASME B30.2 **Emergency Stop** signal, which is the one exception to the one-signalperson rule: the operator must obey it from **anyone** on the floor.

> [!question]- 7. Why are forged wire rope clips assembled with the saddles on the live end and U-bolts on the dead end, and why must they be retightened after the first lift?
> > [!success]- Answer
> > Putting the narrow U-bolt on the live end crushes and kinks the load-bearing strands and sharply reduces termination strength ("never saddle a dead horse"). Retightening after applying the first working load is mandatory because wire rope strands bed down and shrink slightly in diameter under initial tension and can loosen the clip nuts.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Symmetric & Asymmetric Multi-Leg Sling Tension
- **Spot it:** Given load mass/weight $W$, sling length $L$ and height $H$ (or horizontal angle $\theta$), or asymmetric CG distances $d_1, d_2$; asks for leg tension $T$, minimum WLL, or horizontal crushing force $F_h$.
- **3-Minute Steps:**
  1. Confirm angle definition: if given angle $\phi$ **from vertical**, convert to horizontal angle $\theta = 90^\circ - \phi$ (or use $\cos\phi$ instead of $\sin\theta$).
  2. Symmetric $n$-leg ($n \le 3$ rigid): $T = \frac{W}{n\sin\theta} = \frac{W}{n}\cdot\frac{L}{H}$; $F_h = T\cos\theta = \frac{W}{n\tan\theta}$.
  3. Asymmetric 2-leg: $T_1 = \frac{W d_2 L_1}{H(d_1+d_2)}$ and $T_2 = \frac{W d_1 L_2}{H(d_1+d_2)}$ (note $d_2$ multiplies $T_1$: the leg closer to the CG carries the larger load).
- **Traps & conventions:** Never divide a rigid 4-leg load by 4 without an equalizer; check whether rigging self-weight must be added for gross hook load.
- **Sanity check:** $T$ must always exceed $W/n$ for any angled leg; at $60^\circ$ expect $1.155\times$, at $45^\circ$ expect $1.414\times$, at $30^\circ$ expect $2.000\times$.

### Pattern 2: Sling Hitch, Choke-Angle, and Hardware Angular Derating
- **Spot it:** Given vertical WLL of a sling, shackle, or eyebolt used in a choker/basket hitch or pulled at an angle ($15^\circ\text{–}90^\circ$); asks for usable capacity or pass/fail check.
- **3-Minute Steps:**
  1. Compute actual leg tension $T$ first (Pattern 1).
  2. Apply hitch multiplier to sling vertical WLL: Vertical $= 1.00$, Wire-rope choker $= 0.75$ (chain/synthetic $= 0.80$), Vertical basket $= 2.00$ (angled basket $= 2.00\sin\theta$).
  3. If choke angle $< 120^\circ$, multiply again by ASME B30.9 choke factor ($0.87$ for $90^\circ\text{–}119^\circ$, $0.74$ for $60^\circ\text{–}89^\circ$).
  4. For hardware at angle: Anchor shackle $= 70\%$ ($6^\circ\text{–}45^\circ$) or $50\%$ ($46^\circ\text{–}90^\circ$); Shouldered eyebolt $= 25\%$ at $45^\circ$; Plain eyebolt / D-shackle $= 0\%$ (prohibited at angle); Swivel hoist ring $= 100\%$.
- **Traps & conventions:** Do not apply the angle factor twice to a sling (either multiply leg tension by $1/\sin\theta$ OR multiply sling capacity by $\sin\theta$, never both).
- **Sanity check:** Derated capacity must be strictly less than nominal WLL (except vertical basket).

### Pattern 3: Spreader Beam Compression & Lifting Beam Bending
- **Spot it:** Load suspended beneath a horizontal bar/beam with either two angled top slings (spreader) or one center hook (lifting beam).
- **3-Minute Steps:**
  1. Add beam self-weight to load weight for upper rigging: $W_{\text{tot}} = W_{\text{load}} + W_{\text{beam}}$.
  2. Spreader beam: $T_{\text{top}} = \frac{W_{\text{tot}}}{2\sin\theta}$ and bar compression $C = \frac{W_{\text{tot}}}{2\tan\theta}$.
  3. Lifting beam (symmetric load $W_{\text{load}}$ at span $L$): maximum bending moment at center lug $M_{\max} = \frac{W_{\text{load}} L}{4}$.
- **Traps & conventions:** Lower vertical slings carry only $W_{\text{load}}$, not $W_{\text{beam}}$; upper slings and crane hook carry $W_{\text{load}} + W_{\text{beam}}$.
- **Sanity check:** At $\theta = 45^\circ$, spreader bar compression equals exactly $W_{\text{tot}}/2$.

### Pattern 4: Chain Hoist Mechanical Advantage & 3-Point Skate Reactions
- **Spot it:** Manual chain hoist or pulley block with velocity ratio $\text{VR}$ (or $n$ rope parts) and efficiency $\eta$; or machine base on 3 skates / hardwood cribbing.
- **3-Minute Steps:**
  1. Hoist: $\text{MA} = \eta \cdot \text{VR}$, then $F_{\text{hand}} = W / \text{MA}$.
  2. 3-point skates: Take moments about front skate to find total rear load $R_{\text{rear}} = W(x_{\text{CG}}/L_{\text{wb}})$, split equally if symmetric, then $R_{\text{front}} = W - R_{\text{rear}}$.
  3. Box cribbing: $A = 4 b^2$, bearing stress $\sigma_b = R / A$, check $\sigma_b \le \sigma_{\text{allow}}$ and $H \le 3B$.
- **Traps & conventions:** Efficiency $\eta$ always **increases** required input pull (divide by $\eta$, never multiply $W$ by $\eta$).
- **Sanity check:** Required hand pull on a geared shop chain hoist is typically $20\text{–}60\text{ kgf}$ ($200\text{–}600\text{ N}$).

## Appendix A. Formula sheet

| Category | Equation | Symbols & units |
|---|---|---|
| **Working Load Limit** | $\text{WLL} = \dfrac{\text{MBS}}{\text{DF}}$ | $\text{MBS}$: min breaking strength; $\text{DF}$: $4$ (chain), $5$ (wire rope, synthetics, hardware) |
| **Gross Hook Load** | $W_{\text{gross}} = W_{\text{load}} + W_{\text{BTH}} + W_{\text{slings}} + W_{\text{hardware}}$ | Force in $\text{kgf}$, $\text{kN}$, or $\text{lb}$ |
| **Symmetric Sling Tension** | $T = \dfrac{W}{n \sin\theta} = \dfrac{W}{n} \cdot \dfrac{L}{H}$ | $\theta$: horizontal sling angle; $L$: leg length; $H$: vertical headroom; $n$: active legs |
| **Load Angle Factor** | $\text{LAF} = \dfrac{1}{\sin\theta} = \dfrac{L}{H}$ | Dimensionless multiplier ($\ge 1.000$) |
| **Horizontal Crushing Force** | $F_h = T \cos\theta = \dfrac{W}{n \tan\theta} = \dfrac{W}{n} \cdot \dfrac{d}{H}$ | $d$: horizontal offset from hook plumb line to lug |
| **Asymmetric 2-Leg Tension** | $T_1 = \dfrac{W d_2 L_1}{H(d_1+d_2)}, \quad T_2 = \dfrac{W d_1 L_2}{H(d_1+d_2)}$ | $d_1, d_2$: horizontal distances from CG to lugs 1 and 2 |
| **Spreader Bar Forces** | $T_{\text{top}} = \dfrac{W_{\text{tot}}}{2\sin\theta}, \quad C_{\text{bar}} = \dfrac{W_{\text{tot}}}{2\tan\theta}$ | $W_{\text{tot}} = W_{\text{load}} + W_{\text{bar}}$ |
| **Lifting Beam Bending** | $M_{\max} = \dfrac{W_{\text{load}} L}{4}$ | Symmetric 2-point pick of span $L$ from center lug |
| **Wire Rope $D/d$ Ratio** | $D/d = \dfrac{\text{Bend diameter } D}{\text{Rope diameter } d}$ | Full rating: $\ge 25$ (mech. splice), $\ge 15$ (hand-tucked) |
| **Hoist Pull Effort** | $\text{MA} = \eta \cdot \text{VR}, \quad F_{\text{hand}} = \dfrac{W}{\eta \cdot \text{VR}}$ | $\eta$: mechanical efficiency ($0 < \eta \le 1$); $\text{VR}$: velocity ratio |
| **Box Crib Bearing Stress** | $\sigma_b = \dfrac{R}{4 b^2}, \quad H \le 3 B$ | $b$: timber width ($\text{m}$); $H$: stack height; $B$: effective base width |

## Appendix B. Board traps

1. **Horizontal vs. vertical sling angle confusion:** ASME B30.9 defines sling angle $\theta$ from the **horizontal** ($30^\circ$ minimum). If a problem gives the angle from the **vertical** ($\phi$), using $\sin\phi$ instead of $\cos\phi$ inverts the tension calculation.
2. **Double-applying the sling angle factor:** Either increase the required leg tension by $\text{LAF} = 1/\sin\theta$ and compare against vertical WLL, OR derate the sling capacity by $\sin\theta$ and compare against $W/n$. Doing both squares the penalty.
3. **Dividing a rigid 4-leg load by 4:** Without an active equalizer, rigid 4-leg bridles are statically indeterminate and must be rated on 3 legs maximum (2 legs conservatively), never 4.
4. **ASME B30.10 vs. OSHA 1910.179 hook limits:** Older OSHA 1910.179 cites $15\%$ throat opening and $10^\circ$ twist, whereas modern ASME B30.10-2024 mandates removal at **$>5\%$ throat opening (max $6\text{ mm}$)** and **any visible twist or bend**. Always state the ASME B30.10 standard first and note the OSHA split.
5. **Side-loading a plain eyebolt or D-shackle:** Only **shouldered** eyebolts (derated to $25\%$ at $45^\circ$, seated flush, pulled in the eye plane) and **anchor/bow** shackles (derated to $70\%$ at $45^\circ$, $50\%$ at $90^\circ$) allow angled loads. Plain eyebolts and D-shackles are strictly $0^\circ$ in-line.
6. **Unscrewing a shouldered eyebolt to align the eye:** Backing off an eyebolt breaks shoulder contact and turns it into a plain eyebolt in bending. Always use thin steel shims/washers under the shoulder instead.
7. **Saddling the dead end of a wire rope:** Placing wire rope clip saddles on the short dead end instead of the live load-bearing end crushes the live rope and causes premature pull-through failure.
8. **Ignoring spreader-beam self-weight:** The crane hook and upper slings must support $W_{\text{load}} + W_{\text{beam}}$ rather than $W_{\text{load}}$ alone.
9. **Using Grade 30/43/70 transport chain for overhead lifting:** Only **alloy steel chain (Grade 80, 100, or 120)** is permitted for overhead slings under ASME B30.9.
10. **Using the crane upper limit switch as a routine stop:** Limit switches are emergency two-block backups; relying on them causes switch failure and dropped hook blocks.
11. **Confusing nylon and polyester chemical resistance:** Acids destroy nylon; strong alkalis destroy polyester.
12. **Leaving a jacked machine unsupported on hydraulic jacks:** Hydraulic seals bleed or burst without warning; always crib continuously with interlocked hardwood timbers ($H \le 3B$).

## Appendix C. Source index and figure specifications

### Source index

| Reference standard / handbook | Scope mapped to this pack | Sections |
|---|---|---|
| **ASME B30.9-2021** (*Slings*) | Design factors (4:1 chain, 5:1 wire/synthetic), sling angle minimum ($30^\circ$), choker derating Table 9-2.10.1-1, $D/d$ ratios, removal criteria | Sec. 1, 2 |
| **ASME B30.26-2015** (*Rigging Hardware*) | Shackle types & side-loading derating, eyebolts, swivel hoist rings, turnbuckles, wire rope clips, hardware wear limits ($10\%$) | Sec. 3 |
| **ASME B30.10-2024** (*Hooks*) | Saddle vs. tip loading, safety latches, hook removal thresholds ($>5\%$ / $6\text{ mm}$ throat, $0^\circ$ visible twist, $>10\%$ wear) | Sec. 3.3 |
| **ASME B30.20-2021 & BTH-1-2023** (*Below-the-Hook*) | Spreader beam compression vs. lifting beam bending, nameplate marking, self-weight accounting | Sec. 4.1 |
| **ASME B30.2-2022 & B30.16-2022** (*Cranes & Hoists*) | Overhead bridge/gantry cranes, underhung hoists, limit switches, standard hand signals, one-signalperson & Emergency Stop rules | Sec. 4.2, 5 |
| **OSHA 29 CFR 1910.184 & 1910.179** | Federal sling temperature ($180\ ^\circ\text{F}$ synthetic) and legacy crane hook inspection thresholds | Sec. 2.1, 3.3 |
| **Jerry A. Klinke**, *Rigging Handbook* (5th ed.) & **Crosby Catalog** | Material densities, CG alignment, asymmetric 2-leg formulas, forged clip efficiency ($80\%\text{–}90\%$), test lifts, skates, box cribbing | Sec. 1, 3, 6 |
| **DOLE OSHS** (Philippines), Rules 1150 & 1415 | Philippine statutory material handling, aisle clearance, blocking, and hoisting inspection/marking rules | Sec. 6.4 |

### Figure specifications (`Images/`)

| Figure file | Section | Content description |
|---|---|---|
| `rigging-01-sling-angle-mechanics.webp` | Sec. 1.3 | Two-panel schematic: (a) 2-leg bridle FBD with $\theta, L, H, T, F_h$; (b) $\text{LAF} = 1/\sin\theta$ curve from $15^\circ$ to $90^\circ$ highlighting the $<30^\circ$ prohibited zone. |
| `rigging-02-hitches-and-dd-ratio.webp` | Sec. 2.2 | Two-panel diagram: (a) Vertical (100%), Choker (75%–80%, choke $\ge 120^\circ$), and Basket (up to 200%) hitches; (b) Wire rope $D/d$ bending efficiency curve ($D/d = 1$ to $30$). |
| `rigging-03-hardware-loading.webp` | Sec. 3.2 | Three-panel diagram: (a) Anchor shackle side-loading zones (100%/70%/50%); (b) Plain vs. shouldered eyebolt vs. swivel hoist ring; (c) Wire rope clip assembly (saddles on live end, U-bolts on dead end). |
| `rigging-04-spreader-vs-lifting-beam.webp` | Sec. 4.1 | Side-by-side comparison of spreader beam (axial compression $C = W/(2\tan\theta)$, high headroom) vs. lifting beam (center pick bending $M_{\max} = WL/4$, low headroom). |
| `rigging-05-hand-signals-chart.webp` | Sec. 5.2 | 8-panel reference grid of essential ASME B30.2 / B30.5 crane hand signals (Hoist, Lower, Bridge Travel, Trolley Travel, Move Slowly, Stop, Emergency Stop, Dog Everything). |
| `rigging-06-machine-moving-cribbing.webp` | Sec. 6.3 | Two-panel diagram: (a) Plan view of 3-point machinery skate layout keeping CG inside support triangle; (b) Interlocked hardwood box cribbing showing $H \le 3B$ and 4 overlap pads. |

[^synth-temp]: ASME B30.9-2021 sets the maximum operating temperature for nylon and polyester synthetic web slings and polyester roundslings at $90\ ^\circ\text{C}$ ($194\ ^\circ\text{F}$), whereas OSHA 29 CFR 1910.184(i)(7) retains the more conservative statutory ceiling of $82\ ^\circ\text{C}$ ($180\ ^\circ\text{F}$) for nylon and polyester webbing. Follow the stricter $82\ ^\circ\text{C}$ limit where OSHA applies or whenever the sling tag specifies a lower ceiling. *(ASME B30.9, Sec. 9-2.9; OSHA 1910.184)*

[^osha-hook-split]: Legacy OSHA 29 CFR 1910.179(j)(2)(iii) lists crane hook removal at $>15\%$ throat opening or $>10^\circ$ twist from the plane of the unbent hook. Modern ASME B30.10-2024 tightens both limits to **$>5\%$ throat opening (max $6\text{ mm}$ / $1/4\text{ in.}$)** and **any visibly apparent bend or twist** ($0^\circ$ tolerance). Engineering practice and modern inspections enforce ASME B30.10. *(ASME B30.10; OSHA 1910.179)*
