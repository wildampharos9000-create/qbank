---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Belts, chains & wire ropes"
subtopic:
  - Wire ropes
  - Hoisting drums and sheaves
  - Roller chain drives
concepts:
  - wire rope construction, cores, lays and preforming
  - wire rope grades and end-fastener efficiencies
  - direct tensile, bending, acceleration and starting loads in hoisting ropes
  - elastic stretch and strain energy absorption in wire ropes
  - Drucker-Tachau bearing pressure and wire rope fatigue life
  - hoisting drum grooving, fleet angle and multi-part reeving
  - traction-sheave elevator friction and counterweight dynamics
  - bush roller chain anatomy, ANSI numbering and silent chains
  - exact chord pitch diameter, link count, center distance and catenary sag
  - chordal action kinematics and minimum sprocket teeth
  - ANSI roller chain link-plate fatigue and roller-bushing impact ratings
  - multi-strand capacity, pin-bushing bearing pressure and lubrication classes
sources:
  - "Khurmi and Gupta, A Textbook of Machine Design, Ch. 20 (Sec. 20.12-20.23, pp. 744-756) and Ch. 21 (pp. 759-774)"
  - "Agerico U. Llovido, Machine Design Reviewer (Lecture), Sec. J (pp. 44-49) and Sec. K (pp. 50-53)"
  - "Virgil M. Faires, Solution to Problems on Design of Machine Elements (4th ed.), Ch. 17 (Probs. 861-872, pp. 788-808)"
status: unread
board-subject: MD
tags:
  - machine-design-2
  - reading-pack
  - wire-ropes
  - hoisting-drums
  - sheaves
  - roller-chains
semester: 4th Year - 2nd Semester
needs:
  - "[[Flat Belt Drives and Pulleys]]"
  - "[[Variable Stresses and Fatigue]]"
---
# Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives

> [!abstract] Overview
> - **Section 1** covers wire rope anatomy ($6 \times 7$, $6 \times 19$, $6 \times 37$, $8 \times 19$), fibre vs. steel cores, regular vs. Lang lay, preforming, steel grades, and end-fastener efficiencies.
> - **Section 2** builds the full stress and fatigue analysis for hoisting ropes: direct load, bending over sheaves, acceleration and starting impact, Khurmi vs. Faires safety-factor conventions, elastic stretch, and bearing-pressure fatigue life (Worked Examples 1 to 3).
> - **Section 3** covers hoisting drums, sheave groove geometry, fleet angle, multi-part reeving, and traction-sheave elevator drives with counterweight dynamics (Worked Examples 4 and 5).
> - **Section 4** introduces bush roller chain anatomy, silent chains, ANSI pitch numbering, exact chord pitch diameters, and maximum allowable pitch for sprocket speed.
> - **Section 5** derives chordal action speed fluctuation, link-count parity, exact center distance, and parabolic slack-strand sag (Worked Example 6).
> - **Section 6** presents the ANSI/ASME roller chain power-rating envelope (link-plate fatigue vs. roller-bushing impact), multi-strand sizing, pin-bushing bearing pressure, and Lubrication Types I to IV (Worked Example 7).
> - **Section 7**, the **Board-Exam Solving Guide**, and **Appendices A to C** provide folded self-checks, 3-minute exam procedures, a consolidated formula sheet, a board-trap register, and a source and figure index.

**Sources.** Khurmi and Gupta, *A Textbook of Machine Design*, Ch. 20 (Sec. 20.12 to 20.23, pp. 744-756) and Ch. 21 (pp. 759-774); Agerico U. Llovido, *Machine Design Reviewer (Lecture)*, Sec. J (pp. 44-49) and Sec. K (pp. 50-53); Virgil M. Faires, *Solution to Problems on Design of Machine Elements* (4th ed.), Ch. 17 (Probs. 861-872, pp. 788-808).

**How to read this pack.** Sections 1 and 4 are descriptive and geometric foundations; Sections 2, 3, 5, and 6 carry the quantitative design methods and worked examples. This pack expands the wire-rope and chain portions of [[V-belt, Rope and Chain Drives]] to full hoisting-drum, fatigue-life, traction-drive, and ANSI rating depth. V-belts and fibre ropes stay in [[V-belt, Rope and Chain Drives]].

**Assumed background.** Belt wrap friction ($F_1/F_2 = e^{f\theta}$), centrifugal tension, and open-drive length geometry from [[Flat Belt Drives and Pulleys]]; cyclic bending stress, S-N endurance, and fatigue failure from [[Variable Stresses and Fatigue]].

## 1. Wire rope construction, lays, grades and fasteners

A hoisting wire rope is a helical bundle of cold-drawn steel wires twisted into strands and laid around a central core. Unlike a V-belt or fibre rope that wedges into a V-groove to build friction, a wire rope rests on the rounded bottom of a sheave or drum groove because pinching steel strands between tapered walls crushes the outer wires and accelerates fatigue. In service, wire ropes give visible warning before failure: outer wires break one at a time from repeated bending over sheaves and abrasion on drums, so inspectors can retire a rope before sudden rupture *(Khurmi Ch. 20, p. 744)*.

> [!info] Wire rope construction and cores
> A wire rope is designated as $(\text{number of strands}) \times (\text{wires per strand})$. Individual wires are cold drawn from steel; cold drawing refines the grain structure, so smaller-diameter wires achieve higher ultimate tensile strength (1200 to 2400 MPa in Khurmi; up to 340 ksi in Faires/Llovido).
>
> Standard cores are **fibre cores** (hemp, jute, or sisal, which cushion the strands and store lubricant) or **independent wire rope cores (IWRC)** and asbestos cores, used where radiant heat (furnace and hot-ladle cranes) would char hemp or where multilayer drum winding would crush a soft core. An IWRC increases rope breaking strength by about **7.5%** (multiplier 1.075) and rope unit weight by about **10%** *(Khurmi Ch. 20, p. 744; Llovido MD Reviewer, pp. 50, 52)*.

![[wr-ch-01-wire-rope-anatomy.webp|480]]
*Fig. 1. Standard wire rope cross-sections ($6 \times 7$, $6 \times 19$, $6 \times 37$, and $8 \times 19$) and comparison of regular (cross) lay against Lang (parallel) lay (Khurmi Ch. 20, Figs. 20.7-20.8, p. 745).*

> [!info] Lay and preforming
> 1. **Regular (cross) lay:** wires in each strand are twisted opposite to the direction the strands twist around the core. Opposing helices balance internal torque, so the rope resists untwisting and kinking. Regular lay is the standard general-purpose choice.
> 2. **Lang (parallel) lay:** wires and strands twist in the same direction. Each outer wire presents a longer contact arc to the sheave groove, which improves abrasion resistance and bending flexibility. Because internal torques add rather than cancel, a Lang-lay rope spins under a free hanging load and is restricted to guided hoists, elevators in guide ways, and haulage lines.
> 3. **Composite (reverse) lay:** wires in adjacent strands twist in opposite directions.
> 4. **Preformed vs. non-preformed:** preformed strands are mechanically shaped into their final helix before closing, leaving low residual stress when straight and preventing the cut ends from unlaying. Non-preformed strands are forced into place and retain high internal stress.
>
> *(Khurmi Ch. 20, p. 745; Llovido MD Reviewer, p. 50)*

**Table 1.1. Standard wire rope constructions and geometric properties** *(Khurmi Ch. 20, pp. 745-748; Llovido MD Reviewer, pp. 50, 52)*

| Construction | Wire dia. $d_w$ (Khurmi / Faires) | Metal area $A$ or $A_m$ | Unit weight $w$ (Khurmi SI / Faires US) | Min. / pref. sheave $D$ | Primary service |
|---|---|---|---|---|---|
| $6 \times 7$ (coarse) | $0.106\,d$ / $0.111\,D_r$ | $0.38\,d^2$ / $0.38\,D_r^2$ | $0.0347\,d^2\text{ N/m}$ / $1.52\,D_r^2\text{ lb/ft}$ | $42d$ / $72d$ | Mine haulage, rigging, tramways, guard rails |
| $6 \times 19$ (standard) | $0.063\,d$ / $0.067\,D_r$ | $0.38\,d^2$ / $0.40\,D_r^2$ | $0.0363\,d^2\text{ N/m}$ / $1.60\,D_r^2\text{ lb/ft}$ | $30d$ / $45d$ (hoists $60d/100d$) | Mine hoists, cranes, dredges, draglines, elevators |
| $6 \times 37$ (extra flex.) | $0.045\,d$ / $0.048\,D_r$ | $0.38\,d^2$ / $0.40\,D_r^2$ | n/a / $1.55\,D_r^2\text{ lb/ft}$ | $18d$ / $27d$ | Ladle cranes, winches, compact sheaves |
| $8 \times 19$ (extra flex.) | $0.050\,d$ / n/a | $0.35\,d^2$ / n/a | n/a | $21d$ / $31d$ | High-speed elevators, extra-flexible hoisting |

*Note:* In Khurmi's SI relations, $d$ is the nominal rope diameter in mm; in Faires/Llovido's US relations, $D_r$ is the nominal rope diameter in inches. For IWRC on $6 \times 19$ and $6 \times 37$ ropes, Faires uses $w = 1.76\,D_r^2$ and $1.71\,D_r^2\text{ lb/ft}$ respectively *(Llovido MD Reviewer, p. 52)*.

**Table 1.2. Wire rope steel grades and breaking-strength estimates ($6 \times 19$ fibre core)** *(Llovido MD Reviewer, pp. 50, 52; Khurmi Ch. 20, p. 746)*

| Steel grade | Wire $\sigma_u$ (ksi) | Typical $\sigma_u$ for fatigue (ksi) | Faires $F_u$ ($6 \times 19$, short tons) | Notes |
|---|---|---|---|---|
| Wrought iron | $< 100$ | n/a | n/a | Low carbon ($\approx 0.1\%$), low strength |
| Traction steel | $180\text{--}190$ | $185$ | $0.87 \times F_{u,\text{MPS}} \approx 27.8\,D_r^2$ | Elevator traction sheaves |
| Mild plow steel (MPS) | $180\text{--}210$ | $195$ | $32\,D_r^2$ | General light hoisting |
| Plow steel (PS) | $210\text{--}280$ | $225$ | $36\,D_r^2$ | Standard mine and crane hoists |
| Improved plow steel (IPS) | $240\text{--}280$ | $260$ | $42\,D_r^2$ | Heavy-duty hoisting (most common) |
| Very-high-strength (VHS) | $280\text{--}340$ | $300$ | $48\,D_r^2$ | About 15% stronger than IPS |

*Khurmi SI equivalent:* for $1800\text{ MPa}$ wire grade, $W_u = 600\,d^2\text{ N}$ ($6 \times 7$) and $W_u = 595\,d^2\text{ N}$ ($6 \times 19$), with $d$ in mm *(Khurmi Ch. 20, p. 746)*.

**Table 1.3. End-fastener efficiencies for wire ropes** *(Khurmi Ch. 20, Table 20.13, p. 749)*

| Fastener type | Efficiency (%) |
|---|---|
| Wire rope socket filled with zinc (spelter socket) | 100 |
| Thimble with four or five wire tucks (hand-spliced eye) | 90 |
| Special offset thimble with clips | 90 |
| Regular thimble with clips | 85 |
| Three-bolt wire clamps | 75 |

> [!tip] Quick fact
> Splicing a wire rope reduces its breaking strength by **25 to 30%**, so splices are avoided on hoisting lines. A **zinc-filled spelter socket** develops **100%** of the rope's nominal breaking strength *(Khurmi Ch. 20, p. 749)*.

## 2. Static, bending, dynamic and fatigue stresses in hoisting ropes

When a mine hoist lifts a loaded cage from the bottom of a deep shaft, the rope segment passing over the overhead head sheave experiences four loads at the same instant: the payload $W$, the dead weight $w$ of the hanging cable below it, the sharp bending curvature around the sheave diameter $D$, and the inertial force of accelerating the combined mass upward (or the shock of a no-slack start). Because every hoist cycle bends the outer wires over the sheave and presses them against the groove, wire ropes usually fail by **bending-plus-contact fatigue** long before static rupture, connecting directly to the cyclic stress mechanics in [[Variable Stresses and Fatigue]] *(Khurmi Ch. 20, pp. 749-752; Faires Ch. 17, pp. 798-803)*.

> [!info] Hoisting rope loads, stresses and elastic stretch
> Let $W$ (or $W_h$) be the lifted payload, $w$ (or $wL$) the total weight of the hanging rope, $A$ (or $A_m$) the net metallic area, $d_w$ (or $D_w$) the individual wire diameter, and $D$ (or $D_s$) the sheave or drum diameter.
>
> 1. **Direct axial stress:** $\sigma_d = \dfrac{W + w}{A}$
> 2. **Bending stress and equivalent bending load (Reuleaux):** curving a wire of diameter $d_w$ to radius $D/2$ produces
>
> $$\sigma_b = \frac{E_{\text{eff}}\,d_w}{D} \qquad W_b = \sigma_b A = \frac{E_{\text{eff}}\,d_w\,A}{D}$$
>
> 3. **Acceleration load:** accelerating from rest to speed $v$ in time $t$ gives $a = v/t$ (or $a = v/(60t)$ when $v$ is in m/min or fpm) and
>
> $$W_a = \frac{W + w}{g}\,a \qquad F_t = (W + w)\left(1 + \frac{a}{g}\right)$$
>
> 4. **Starting load (no slack):** sudden application of the full static weight doubles the static tension:
>
> $$W_{st} = 2(W + w)$$
>
> 5. **Effective load cases (Khurmi):**
>    - Normal working: $W_{\text{work}} = W + w + W_b$
>    - Accelerating: $W_{\text{acc}} = W + w + W_b + W_a$
>    - Starting (no slack): $W_{\text{start}} = W_{st} + W_b = 2(W + w) + W_b$
> 6. **Elastic stretch and strain energy:** because helical strands tighten under tension, the axial modulus of the whole rope is $E_r \approx 12 \times 10^6\text{ psi}$ ($84\text{ GPa}$) for $6 \times 19$ and $6 \times 37$ ropes ($13 \times 10^6\text{ psi}$ for $6 \times 7$). Under axial load $F$ over length $L$:
>
> $$\delta = \frac{F L}{A_m E_r} \qquad U = \frac{1}{2} F \delta$$
>
> *(Khurmi Ch. 20, pp. 749-752; Llovido MD Reviewer, p. 51; Faires Ch. 17, Prob. 866)*

> [!warning] Convention split: Khurmi (SI) vs. Faires / Llovido (US) on bending modulus and static FS
> Two conventions appear in Philippine ME board problems:
> - **Khurmi (SI):** uses the rope modulus $E_r = 84\text{ GPa}$ ($84\,000\text{ N/mm}^2$) inside $\sigma_b = E_r d_w / D$, and puts $W_b$ in the **denominator**: $\text{FS} = \dfrac{W_u}{W + w + W_b}$ (and similarly for accelerating and starting cases).
> - **Faires / Llovido (US):** uses the solid-steel wire modulus $E = 30 \times 10^6\text{ psi}$ ($30\,000\text{ ksi}$) inside $\sigma_b = E D_w / D_s$ (while keeping $E_r = 12 \times 10^6\text{ psi}$ for axial stretch $\delta$), and subtracts $F_b$ in the **numerator**:
>
> $$N = \frac{F_u - F_b}{F_t}$$
>
> Follow the convention that matches the unit system and modulus stated in the problem *(Khurmi Ch. 20, pp. 750-752; Llovido MD Reviewer, p. 51)*.

> [!info] Bearing pressure and wire rope fatigue life (Drucker-Tachau / Faires)
> Bending stress alone does not capture the Hertzian contact crushing where outer wires press against the sheave groove. Faires and Llovido track fatigue life using the **projected bearing pressure** $p$ of the rope on the sheave or drum:
>
> $$p = \frac{2 F_t}{D_r D_s}$$
>
> Dividing by the wire ultimate tensile strength $\sigma_u$ forms the dimensionless fatigue parameter $p/\sigma_u$, which correlates directly with the number of bends to failure (Faires Fig. 17.30): for $6 \times 19$ rope, $p/\sigma_u \approx \mathbf{0.0015}$ corresponds to roughly $7 \times 10^5$ bends (near indefinite life), $p/\sigma_u \approx \mathbf{0.00226}$ to $3 \times 10^5$ bends, and $p/\sigma_u \approx \mathbf{0.0028}$ to $2 \times 10^5$ bends.
>
> The **fatigue factor of safety** is:
>
> $$N_f = \frac{D_r D_s (p/\sigma_u)\,\sigma_u}{2 F_t}$$
>
> Independently of fatigue life, actual bearing pressure $p = 2F_t/(D_r D_s)$ must stay below the groove-material limit to prevent rapid groove scoring: roughly **500 psi** ($3.45\text{ MPa}$) on cast-iron sheaves/drums for $6 \times 19$ rope, **900 psi** ($6.2\text{ MPa}$) on cast steel, and **2500 psi** ($17.2\text{ MPa}$) on manganese steel *(Llovido MD Reviewer, pp. 51-52; Faires Ch. 17, Probs. 866, 868, 871)*.

![[wr-ch-02-hoist-loads-fatigue.webp|520]]
*Fig. 2. (a) Comparison of normal working, accelerating, and no-slack starting loads for the 38 mm $8 \times 19$ mine hoist in Worked Example 1; (b) Reuleaux bending stress $\sigma_b = E_r d_w / D$ against sheave ratio $D/d$ for $6 \times 7$, $6 \times 19$, and $6 \times 37$ ropes ($E_r = 84\text{ GPa}$).*

> [!tip] Quick fact
> Recommended static factors of safety: guys **3.5**, miscellaneous hoists **5**, cranes/derricks/haulage **6**, small hoists **7**, hot-ladle cranes and slings **8**. For deep mine hoists (Khurmi), minimum FS drops with depth: $\le 150\text{ m}$ **8**, 300-600 m **7**, 600-900 m **6**, $> 900\text{ m}$ **5** *(Khurmi Ch. 20, p. 747; Llovido MD Reviewer, p. 51)*.

> [!example] Worked Example 1. Mine hoist factor of safety under working, accelerating and starting loads (Khurmi Example 20.11)
> An extra-flexible $8 \times 19$ plow-steel wire rope of 38 mm diameter is wound on a 2 m diameter hoist drum to lift a 50 kN load from a depth of 900 m. Maximum speed is 3 m/s and acceleration is $1.5\text{ m/s}^2$ when starting with no slack. Take $d_w = 0.05d$, wire breaking strength $1880\text{ N/mm}^2$, rope modulus $E_r = 84 \times 10^3\text{ N/mm}^2$, and rope unit weight $53\text{ N/m}$. Find the factor of safety during normal working, accelerating, and starting. *(Khurmi Ch. 20, pp. 754-755)*
>
> **Basis.** Khurmi SI convention: $\text{FS} = W_u / W_{\text{eff}}$; $g = 9.81\text{ m/s}^2$; total wires $n = 8 \times 19 = 152$.
>
> **1. Wire diameter, metallic area and breaking load**
>
> $$d_w = 0.05(38\text{ mm}) = 1.90\text{ mm}$$
>
> $$A = \frac{\pi}{4}(1.90\text{ mm})^2(152) = 431.0\text{ mm}^2$$
>
> $$W_u = (1880\text{ N/mm}^2)(430.96\text{ mm}^2) = 810\,212\text{ N}$$
>
> **2. Rope weight, bending load, acceleration load and starting load**
>
> $$w = (53\text{ N/m})(900\text{ m}) = 47\,700\text{ N}$$
>
> $$\sigma_b = \frac{E_r d_w}{D} = \frac{(84\,000\text{ N/mm}^2)(1.90\text{ mm})}{2000\text{ mm}} = 79.80\text{ MPa}$$
>
> $$W_b = \sigma_b A = (79.80\text{ N/mm}^2)(430.96\text{ mm}^2) = 34\,391\text{ N}$$
>
> $$W_a = \frac{W + w}{g}\,a = \frac{50\,000 + 47\,700\text{ N}}{9.81\text{ m/s}^2}(1.5\text{ m/s}^2) = 14\,939\text{ N}$$
>
> $$W_{st} = 2(W + w) = 2(50\,000 + 47\,700\text{ N}) = 195\,400\text{ N}$$
>
> **3. Effective loads and factors of safety**
>
> $$W_{\text{work}} = 50\,000 + 47\,700 + 34\,391 = 132\,091\text{ N} \implies \text{FS}_{\text{work}} = \frac{810\,212\text{ N}}{132\,091\text{ N}} = 6.13$$
>
> $$W_{\text{acc}} = 132\,091 + 14\,939 = 147\,030\text{ N} \implies \text{FS}_{\text{acc}} = \frac{810\,212\text{ N}}{147\,030\text{ N}} = 5.51$$
>
> $$W_{\text{start}} = 195\,400 + 34\,391 = 229\,791\text{ N} \implies \text{FS}_{\text{start}} = \frac{810\,212\text{ N}}{229\,791\text{ N}} = 3.53$$
>
> > [!success] Answer
> > Factors of safety: **6.13** (normal working), **5.51** (accelerating), and **3.53** (starting with no slack).[^khurmi-2011]

> [!example] Worked Example 2. Direct sizing of a crane wire rope for a fixed $D/d$ ratio (Khurmi Example 20.12)
> A workshop crane lifts a 25 kN load using a hook assembly weighing 15 kN at an acceleration of $1\text{ m/s}^2$. The drum diameter is $D = 30d$, factor of safety is 6, $E_r = 80\text{ kN/mm}^2$, $\sigma_u = 1800\text{ MPa}$, and $A = 0.38\,d^2$. Determine the required nominal diameter of a $6 \times 19$ wire rope. *(Khurmi Ch. 20, pp. 755-756)*
>
> **Basis.** $6 \times 19$ rope has $d_w = 0.063d$; rope self-weight over a short workshop lift is negligible relative to the 15 kN hook block; Khurmi SI convention.
>
> **1. Direct and acceleration loads**
>
> $$W_d = W + w_{\text{hook}} = 25\,000 + 15\,000 = 40\,000\text{ N}$$
>
> $$W_a = \frac{W_d}{g}\,a = \frac{40\,000\text{ N}}{9.81\text{ m/s}^2}(1.0\text{ m/s}^2) = 4077\text{ N}$$
>
> **2. Bending load and allowable load as functions of $d^2$**
>
> Because $D = 30d$, the factor $d$ cancels in $\sigma_b$, so $W_b$ scales directly with $d^2$:
>
> $$W_b = \frac{E_r d_w}{D}\,A = \frac{(80\,000\text{ N/mm}^2)(0.063\,d)}{30\,d}(0.38\,d^2) = 63.84\,d^2\text{ N}$$
>
> $$W_{\text{allow}} = A\,\frac{\sigma_u}{\text{FS}} = (0.38\,d^2)\left(\frac{1800\text{ N/mm}^2}{6}\right) = 114.0\,d^2\text{ N}$$
>
> **3. Solve for $d$**
>
> $$40\,000 + 4077 + 63.84\,d^2 = 114.0\,d^2$$
>
> $$d^2 = \frac{44\,077}{114.0 - 63.84} = \frac{44\,077}{50.16} = 878.7\text{ mm}^2 \implies d = 29.64\text{ mm}$$
>
> > [!success] Answer
> > Calculated diameter is **29.64 mm**; select the next standard $6 \times 19$ wire rope diameter of **32 mm**.

> [!example] Worked Example 3. Static FS, fatigue life and elastic energy absorption (Faires Problem 866)
> A coal-mine hoist lifts a 20-kip cage and load from a 400-ft shaft, accelerating from rest to 1600 fpm in 6 s. A single $6 \times 19$ IPS rope of $D_r = 1\frac{3}{4}\text{ in}$ winds onto an 8-ft drum. (a) Compute the static factor of safety with and without bending load. (b) For $N_f = 1.35$ in fatigue, find the bearing pressure $p$ and $p/\sigma_u$ to estimate life. (c) Find the elastic stretch and absorbed strain energy when a 14-kip load is gradually placed on the cage at the bottom of the shaft (neglecting rope weight), and compare the rope's energy capacity at $0.2 F_u$ against a solid $1\frac{3}{4}$-in as-rolled 1045 steel rod ($\sigma_u = 96\text{ ksi}$). *(Faires Ch. 17, Prob. 866, pp. 798-801)*
>
> **Basis.** Faires US convention (Table 1.1 and Table 1.2): $6 \times 19$ IPS has $w = 1.60\,D_r^2\text{ lb/ft}$, $F_u = 42\,D_r^2\text{ short tons}$, $D_w = 0.067\,D_r$, $A_m = 0.40\,D_r^2$, $E = 30\,000\text{ ksi}$ (wire bending), $E_r = 12\,000\text{ ksi}$ (axial stretch), $\sigma_u \approx 260\text{ ksi}$.
>
> **1. Acceleration and total axial rope tension $F_t$**
>
> $$a = \frac{1600\text{ fpm}}{(60\text{ s/min})(6\text{ s})} = 4.444\text{ ft/s}^2$$
>
> $$w L = 1.60(1.75\text{ in})^2\text{ lb/ft} \times 400\text{ ft} = 1960\text{ lb} = 1.960\text{ kips}$$
>
> $$F_t = (20.0 + 1.960\text{ kips})\left(1 + \frac{4.444\text{ ft/s}^2}{32.2\text{ ft/s}^2}\right) = 24.99\text{ kips}$$
>
> **2. Breaking load, bending load and static FS (Part a)**
>
> $$F_u = 42(1.75)^2\text{ tons} = 128.63\text{ tons} = 257.25\text{ kips}$$
>
> $$D_w = 0.067(1.75\text{ in}) = 0.11725\text{ in} \qquad A_m = 0.40(1.75\text{ in})^2 = 1.225\text{ in}^2$$
>
> $$\sigma_b = \frac{E D_w}{D_s} = \frac{(30\,000\text{ ksi})(0.11725\text{ in})}{96\text{ in}} = 36.64\text{ ksi}$$
>
> $$F_b = \sigma_b A_m = (36.64\text{ ksi})(1.225\text{ in}^2) = 44.89\text{ kips}$$
>
> $$N_{\text{with bending}} = \frac{F_u - F_b}{F_t} = \frac{257.25 - 44.89\text{ kips}}{24.99\text{ kips}} = 8.50$$
>
> $$N_{\text{without bending}} = \frac{F_u}{F_t} = \frac{257.25\text{ kips}}{24.99\text{ kips}} = 10.29$$
>
> **3. Bearing pressure and fatigue life (Part b)**
>
> $$p = \frac{2 F_t}{D_r D_s} = \frac{2(24\,991\text{ lb})}{(1.75\text{ in})(96\text{ in})} = 297.5\text{ psi}$$
>
> $$\frac{p}{\sigma_u}\Big|_{N_f = 1.35} = \frac{2 N_f F_t}{D_r D_s \sigma_u} = \frac{2(1.35)(24.99\text{ kips})}{(1.75\text{ in})(96\text{ in})(260\text{ ksi})} = 0.001545$$
>
> From Faires Fig. 17.30 for $6 \times 19$ IPS, $p/\sigma_u \approx 0.00155$ gives an expected life of about **$7 \times 10^5$ bends**, and $p = 297.5\text{ psi}$ is well below the 500 psi cast-iron drum limit.
>
> **4. Elastic stretch and strain energy comparison (Part c)**
>
> At $F = 14\text{ kips}$ and $L = 400 \times 12 = 4800\text{ in}$:
>
> $$\delta = \frac{F L}{A_m E_r} = \frac{(14\text{ kips})(4800\text{ in})}{(1.225\text{ in}^2)(12\,000\text{ ksi})} = 4.57\text{ in} \qquad U = \frac{1}{2}(14\text{ kips})(4.57\text{ in}) = 32.0\text{ in}\cdot\text{kips}$$
>
> At $0.2 F_u = 51.45\text{ kips}$, the rope stretches $16.80\text{ in}$ and stores **$432\text{ in}\cdot\text{kips}$**. A solid $1\frac{3}{4}$-in 1045 rod ($A = 2.405\text{ in}^2$, $F_u = 230.9\text{ kips}$, $0.2 F_u = 46.18\text{ kips}$, $E = 30\,000\text{ ksi}$) stretches only $3.07\text{ in}$ and stores **$70.9\text{ in}\cdot\text{kips}$**. The wire rope absorbs more than **six times** the shock energy of an equal-diameter solid steel rod because its lower effective modulus $E_r$ and higher wire strength allow far greater elastic stretch.
>
> > [!success] Answer
> > (a) Static FS is **8.50** with bending and **10.29** without bending; (b) bearing pressure is **297.5 psi**, $p/\sigma_u = 0.001545$ (**$\approx 7 \times 10^5$ bends**); (c) gradual 14-kip stretch is **4.57 in** (**32.0 in·kips**), and at $0.2 F_u$ the rope absorbs **432 in·kips** vs. **70.9 in·kips** for the solid steel rod.

## 3. Hoisting drums, sheaves, fleet angle, reeving and traction drives

A wire rope's fatigue life depends as much on the drums and sheaves it rides on as on the rope itself. If a sheave groove is too narrow, it pinches the rope and stops the strands from rotating slightly as they bend; if the groove is too wide, the rope flattens under radial load and bends across a shorter effective radius. When winding onto a hoisting drum, the incoming rope must also enter the groove nearly perpendicular to the drum axis; if the side lead angle (fleet angle) grows too large, the rope scrubs against the groove flange or climbs onto the adjacent coil *(Khurmi Ch. 20, pp. 748-749)*.

> [!info] Grooved drums, fleet angle and multi-part reeving
> 1. **Groove profile:** standard sheave and drum grooves have a rounded bottom radius $r_g \approx 0.525\,d$ to $0.55\,d$ (slightly larger than the rope radius $0.5\,d$) so the rope seats cleanly without pinching. Helical drum grooves use a **groove pitch** $p_g > d$ (typically $p_g = d + 1.5\text{ to }3\text{ mm}$, or $\approx 1.1\,d$ to $1.15\,d$) so adjacent coils do not rub *(Khurmi Ch. 20, pp. 748-749)*.
> 2. **Drum turns and length:** for a single-layer grooved drum of pitch diameter $D$ winding rope length $L_{\text{rope}}$, the active turns are $n_{\text{active}} = L_{\text{rope}} / (\pi D)$. Always add **2 to 3 dead turns** that remain permanently wrapped on the drum at maximum pay-out so friction reduces the tension at the drum anchor clamp:
>
> $$n_{\text{total}} = \left\lceil \frac{L_{\text{rope}}}{\pi D} \right\rceil + n_{\text{dead}} \qquad L_d = n_{\text{total}}\,p_g$$
>
> 3. **Fleet angle $\alpha$:** the angle between the rope line from the fixed lead sheave to the drum flange and a plane perpendicular to the drum axis (centered on the drum):
>
> $$\tan\alpha = \frac{L_d / 2}{L_{\text{lead}}}$$
>
> Keep $\alpha \le \mathbf{1.5^\circ}$ on plain (smooth) drums and $\alpha \le \mathbf{2.0^\circ}$ on helically grooved drums.
> 4. **Multi-part reeving:** looping a rope through a pulley block with $n_p$ supporting parts divides the static payload by $n_p$, reducing line tension and allowing a smaller rope and drum, at the cost of winding $n_p$ times more rope length at $n_p$ times the hook speed. Accounting for sheave friction (efficiency $\eta_s \approx 0.96\text{ to }0.98$ per sheave):
>
> $$F_{\text{line}} = \frac{W}{n_p\,\eta_{\text{reev}}} \qquad L_{\text{rope}} = n_p\,H_{\text{lift}}$$
>
> *(Khurmi Ch. 20, pp. 748-749; standard crane design practice)*

![[wr-ch-03-drum-groove-fleet.webp|520]]
*Fig. 3. (a) Helically grooved hoisting drum showing rounded groove bottoms ($r_g \approx 0.53d$) and groove pitch $p_g > d$; (b) plan view of fleet angle $\alpha$ between lead sheave and drum flanges (Khurmi Ch. 20, Fig. 20.9, p. 748).*

> [!info] Traction-sheave elevator drives
> High-rise elevators avoid giant winding drums by passing multiple ropes over a grooved **traction drive sheave** with a counterweight on the opposite side. Friction alone transfers torque, following the Euler-Eytelwein belt relation from [[Flat Belt Drives and Pulleys]] with centrifugal force negligible at elevator speeds:
>
> $$\frac{F_1}{F_2} = e^{f\theta}$$
>
> When the car accelerates upward at $a$, the counterweight accelerates downward at $a$, so the slack-side counterweight tension drops to $F_2 = W_{\text{cw}}(1 - a/g)$ while the car-side tension rises to $F_1 = W_{\text{car}}(1 + a/g)$. Double-wrap traction sheaves achieve $\theta = 360^\circ$ to $540^\circ$ ($2\pi$ to $3\pi\text{ rad}$).
>
> **Table 3.1. Wire-rope traction friction coefficients $f$** *(Llovido MD Reviewer, p. 53)*
>
> | Sheave lining | Greasy rope | Wet rope | Dry rope |
> |---|---|---|---|
> | Iron or steel | 0.07 | 0.085 | 0.12 |
> | Wood-lined | 0.14 | 0.17 | 0.235 |
> | Rubber- or leather-lined | 0.205 | 0.40 | 0.495 |

> [!tip] Quick fact
> Cast-iron sheaves and drums suit light-to-medium service (bearing pressure limit $\approx 500\text{ psi}$ for $6 \times 19$ rope); heavy crane service uses cast-steel sheaves ($\approx 900\text{ psi}$ limit) mounted on fixed axles with antifriction bearings or bronze bushings *(Khurmi Ch. 20, p. 749; Faires Ch. 17, p. 803)*.

> [!example] Worked Example 4. Traction-sheave elevator drive and indefinite-life sheave sizing (Faires Problem 871)
> A wire rope wraps $540^\circ$ around a driving traction sheave. A 3220-lb counterweight hangs on one side and the upward acceleration is $4\text{ ft/s}^2$. (a) If $f = 0.10$, what maximum rope tension $F_1$ can be hoisted without slipping? (b) Repeat for a dry rope on a rubber-lined sheave. (c) Neglecting bending stress, size a $6 \times 19$ MPS rope for $N = 6$ under the load in (a). (d) Find the sheave diameter for indefinite fatigue life ($p/\sigma_u = 0.0015$) with $N_f = 1.1$. *(Faires Ch. 17, Prob. 871, pp. 807-808)*
>
> **Basis.** $\theta = 540^\circ = 3\pi\text{ rad}$; $g = 32.2\text{ ft/s}^2$; $6 \times 19$ MPS has $F_u = 32\,D_r^2\text{ tons} = 64\,000\,D_r^2\text{ lb}$ and $\sigma_u \approx 195\text{ ksi}$; dry rubber-lined $f = 0.495$ (Table 3.1).
>
> **1. Counterweight tension $F_2$ during upward hoisting acceleration**
>
> Because the counterweight accelerates downward at $4\text{ ft/s}^2$:
>
> $$F_2 = W_{\text{cw}}\left(1 - \frac{a}{g}\right) = (3220\text{ lb})\left(1 - \frac{4\text{ ft/s}^2}{32.2\text{ ft/s}^2}\right) = 2820\text{ lb}$$
>
> **2. Maximum tight-side tension $F_1$ without slip (Parts a and b)**
>
> For $f = 0.10$:
>
> $$F_1 = F_2 e^{f\theta} = (2820\text{ lb})\,e^{(0.10)(3\pi)} = (2820\text{ lb})(2.5663) = 7237\text{ lb}$$
>
> *(The corresponding static car weight at $a = 4\text{ ft/s}^2$ is $W_{\text{car}} = 7237 / (1 + 4/32.2) = 6437\text{ lb}$.)*
>
> For dry rubber-lined sheave ($f = 0.495$):
>
> $$F_1 = (2820\text{ lb})\,e^{(0.495)(3\pi)} = (2820\text{ lb})(106.194) = 299\,466\text{ lb}$$
>
> **3. $6 \times 19$ MPS rope size for $N = 6$ (Part c)**
>
> $$F_u = N F_t \implies 64\,000\,D_r^2 = 6(7237\text{ lb}) = 43\,422\text{ lb}$$
>
> $$D_r = \sqrt{\frac{43\,422}{64\,000}} = 0.824\text{ in} \implies \text{use } D_r = \frac{7}{8}\text{ in} = 0.875\text{ in}$$
>
> **4. Sheave diameter for indefinite fatigue life (Part d)**
>
> $$D_s = \frac{2 N_f F_t}{D_r (p/\sigma_u)\,\sigma_u} = \frac{2(1.1)(7237\text{ lb})}{(0.875\text{ in})(0.0015)(195\,000\text{ psi})} = 62.2\text{ in}$$
>
> Increasing the rope diameter $D_r$ or upgrading from MPS to IPS ($\sigma_u = 260\text{ ksi}$) reduces the required sheave diameter directly.
>
> > [!success] Answer
> > (a) **$7237\text{ lb}$** ($6437\text{ lb}$ static car weight); (b) **$299\,466\text{ lb}$**;[^faires-871] (c) **$7/8$-in ($0.875\text{ in}$) $6 \times 19$ MPS rope**; (d) **$62.2\text{ in}$** sheave diameter.

> [!example] Worked Example 5. Hoisting drum length, fleet angle and bearing pressure (Board-format synthesis)
> An overhead crane lifts a 40 kN payload through a height of 30 m using a 2-part reeving block (one moving sheave, $\eta_s = 0.97$) and a single-layer helically grooved drum with a 16 mm $6 \times 19$ wire rope. Take drum diameter $D = 30d$, 3 dead turns, and groove pitch $p_g = d + 2\text{ mm}$. Find (a) line tension $F_{\text{line}}$, (b) grooved drum length $L_d$, (c) minimum lead distance $L_{\text{lead}}$ for a $2^\circ$ fleet angle, and (d) drum bearing pressure $p$, stating whether cast iron is suitable.
>
> **Basis.** 2-part reeving doubles wound rope length ($L_{\text{rope}} = 2 H_{\text{lift}}$); $D = 30(16) = 480\text{ mm}$; cast-iron bearing limit $\approx 500\text{ psi}$ ($3.45\text{ MPa}$), cast-steel limit $\approx 900\text{ psi}$ ($6.2\text{ MPa}$).
>
> **1. Line tension and active drum turns**
>
> $$F_{\text{line}} = \frac{W}{n_p\,\eta_s} = \frac{40\,000\text{ N}}{(2)(0.97)} = 20\,619\text{ N}$$
>
> $$L_{\text{rope}} = 2(30\text{ m}) = 60\text{ m} \qquad n_{\text{active}} = \frac{60\text{ m}}{\pi(0.480\text{ m})} = 39.79 \implies 40\text{ active turns}$$
>
> **2. Total turns, drum length and minimum lead distance**
>
> $$n_{\text{total}} = 40 + 3 = 43\text{ turns} \qquad p_g = 16 + 2 = 18\text{ mm}$$
>
> $$L_d = (43)(18\text{ mm}) = 774\text{ mm}$$
>
> $$L_{\text{lead,min}} = \frac{L_d / 2}{\tan 2^\circ} = \frac{387\text{ mm}}{0.03492} = 11\,082\text{ mm} = 11.08\text{ m}$$
>
> **3. Drum bearing pressure check**
>
> $$p = \frac{2 F_{\text{line}}}{d\,D} = \frac{2(20\,619\text{ N})}{(16\text{ mm})(480\text{ mm})} = 5.37\text{ MPa} = 779\text{ psi}$$
>
> Because $779\text{ psi}$ exceeds the $500\text{ psi}$ cast-iron limit, cast iron will score rapidly; specify a **cast-steel grooved drum** (limit $\approx 900\text{ psi}$) or increase the drum diameter to $45d = 720\text{ mm}$.
>
> > [!success] Answer
> > (a) **$20.62\text{ kN}$**; (b) **$774\text{ mm}$** (43 turns); (c) **$11.08\text{ m}$** minimum lead distance; (d) **$5.37\text{ MPa}$ (779 psi)**, requiring a **cast-steel drum**.

## 4. Roller chain anatomy, ANSI standards and sprocket kinematics

A roller chain drive transmits torque between parallel shafts by engaging hinged steel links into toothed wheels called **sprockets**. Unlike the friction belt drives in [[Flat Belt Drives and Pulleys]], a chain drive is a positive mechanical engagement: it cannot slip, maintains an exact velocity ratio, achieves mechanical efficiencies up to **98%**, and requires no heavy initial tension, which cuts radial bearing loads on the shafts. Because every link is a rigid straight bar, however, a chain wrapped around a sprocket forms a **regular polygon** rather than a circle *(Khurmi Ch. 21, pp. 759-761; Llovido MD Reviewer, pp. 44-46)*.

> [!info] Bush roller chains and silent chains
> 1. **Bush roller chain:** the standard industrial power-transmission chain. Each joint contains a hardened alloy-steel **pin** press-fitted into the **outer (pin-link) plates**, a hardened **bushing** press-fitted into the **inner (roller-link) plates**, and a free-turning **roller** around the bushing that rolls onto sprocket teeth instead of sliding. Built in **simplex (1-strand)**, **duplex (2-strand)**, **triplex (3-strand)**, and higher multiple strands separated by transverse pitch $p_t$. Enclosed lubricated roller chains run up to about **20 m/s** (4000 fpm).
> 2. **Silent (inverted-tooth) chain:** flat toothed link plates mesh with sprocket teeth like a flexible rack. As pin wear lengthens the chain pitch, the angled link flanks ride slightly higher on the sprocket teeth to a larger pitch radius, **self-compensating for stretch** and running at low noise up to **40 m/s**.
>
> *(Khurmi Ch. 21, pp. 764-766; Llovido MD Reviewer, pp. 44-45)*

![[wr-ch-04-roller-chain-anatomy.webp|520]]
*Fig. 4. (a) Bush roller chain joint showing pin, bushing, free-turning roller, and inner/outer link plates; (b) sprocket pitch-circle chord geometry for $T$ teeth (Khurmi Ch. 21, Figs. 21.2 and 21.7, pp. 761, 764).*

> [!info] ANSI roller chain numbering and exact pitch circle diameter
> For ANSI standard roller chains, **drop the last digit** and **divide the remaining number by 8** to obtain the pitch $p$ in inches. The last digit indicates construction: **0** = standard roller chain, **1** = lightweight chain, **5** = rollerless bushing chain. For example, ANSI No. 60 has $p = 6/8 = 3/4\text{ in}$ ($19.05\text{ mm}$), and ANSI No. 120 has $p = 12/8 = 1.5\text{ in}$ ($38.1\text{ mm}$).
>
> Because each rigid link of length $p$ forms a **chord** of the pitch circle subtending angle $\theta = 360^\circ / T$:
>
> $$p = D\sin\left(\frac{180^\circ}{T}\right) \qquad D = p\operatorname{cosec}\left(\frac{180^\circ}{T}\right) = \frac{p}{\sin(180^\circ / T)}$$
>
> $$D_o = D + 0.8\,d_1 \qquad \text{V.R.} = \frac{N_1}{N_2} = \frac{T_2}{T_1} \qquad v = \frac{\pi D N}{60} \approx \frac{T\,p\,N}{60}$$
>
> where $d_1$ is the roller diameter, $D_o$ is the sprocket outside diameter, and $v$ is in m/s (with $D, p$ in m; in US units, $v_m = \pi D n / 12 \approx p N_t n / 12\text{ fpm}$ with $D, p$ in inches).
>
> To limit dynamic impact at high sprocket speeds, Faires and Llovido specify a **maximum allowable pitch** ($p$ in inches, $n$ = small-sprocket rpm):
>
> $$p \le \left(\frac{900}{n}\right)^{2/3}$$
>
> *(Khurmi Ch. 21, pp. 761-762; Llovido MD Reviewer, pp. 46-48)*

**Table 4.1. Standard ANSI roller chain dimensions and pin bearing geometry** *(Llovido MD Reviewer, p. 46; Faires Ch. 17, Table 17.8, pp. 790-792)*

| ANSI No. | Pitch $p$ (in / mm) | Roller dia. $d_1$ (in) | Inside width $E$ (in) | Pin dia. $C_p$ (in) | Link plate thickness $J$ (in) | Projected pin bearing area $A_b = C_p(E + 2J)$ ($\text{in}^2$) |
|---|---|---|---|---|---|---|
| 35 | $3/8$ / 9.53 | 0.200 (bushing) | $3/16$ | 0.141 | 0.050 | 0.0405 |
| 40 | $1/2$ / 12.70 | $5/16$ | $5/16$ | 0.156 | 0.060 | 0.0675 |
| 50 | $5/8$ / 15.88 | 0.400 | $3/8$ | 0.200 | 0.080 | 0.1070 |
| 60 | $3/4$ / 19.05 | $15/32$ | $1/2$ | 0.234 | 0.094 | 0.1610 |
| 80 | $1$ / 25.40 | $5/8$ | $5/8$ | 0.312 | 0.125 | 0.2730 |
| 100 | $1\frac{1}{4}$ / 31.75 | $3/4$ | $3/4$ | 0.375 | 0.156 | 0.3983 |
| 120 | $1\frac{1}{2}$ / 38.10 | $7/8$ | $1$ | 0.437 | 0.187 | 0.6004 |

> [!tip] Quick fact
> For quick strength checks in SI units (Khurmi), single-strand roller chain breaking load is approximately **$W_B \approx 106\,p^2\text{ N}$** ($p$ in mm), and silent chain breaking load is **$106\,p\text{ N}$ per mm of width** *(Khurmi Ch. 21, p. 767)*.

## 5. Chordal action, link count, center distance and catenary sag

Because a roller chain wraps a sprocket as a polygon rather than a circle, the incoming straight strand does not stay tangent to a fixed radius. As the sprocket rotates through one tooth pitch $\theta = 360^\circ / T$, the driving pin rises to radius $R = D/2$ at the top of the circle and drops to $R\cos(\theta/2)$ when the link lies flat across the top chord. This rhythmic vertical rise-and-fall pulses the linear chain velocity once per tooth, creating **chordal (polygonal) action** that excites vibration, noise, and dynamic tension spikes if the sprocket has too few teeth *(Khurmi Ch. 21, pp. 769-770)*.

> [!info] Chordal speed variation and minimum sprocket teeth
> At constant angular speed $N$ (rpm) of a sprocket with $T$ teeth and pitch diameter $D$, the linear chain speed oscillates between:
>
> $$v_{\max} = \frac{\pi D N}{60} \qquad v_{\min} = v_{\max}\cos\left(\frac{180^\circ}{T}\right)$$
>
> The fractional speed fluctuation is:
>
> $$\frac{v_{\max} - v_{\min}}{v_{\max}} = 1 - \cos\left(\frac{180^\circ}{T}\right)$$
>
> Increasing $T$ reduces this fluctuation rapidly: **4.05% at 11 teeth**, **1.70% at 17 teeth**, **1.12% at 21 teeth**, and **0.79% at 25 teeth**.
>
> Recommended minimum teeth on the driving sprocket (Llovido): **12** (very low speed), **17** (low speed), **21** (moderate speed), **25** (high speed), and **23** (speed-increasing drives). Khurmi Table 21.5 recommends **31, 27, 25, 23, 21, and 17** teeth for velocity ratios 1 through 6. Pair an **odd tooth count** on the small sprocket with an **even number of chain links** so every tooth contacts every roller equally and wear distributes evenly *(Khurmi Ch. 21, pp. 769-770; Llovido MD Reviewer, p. 48)*.

![[wr-ch-05-chordal-action-curve.webp|520]]
*Fig. 5. (a) Chordal rise and drop $\Delta r = R[1 - \cos(180^\circ/T)]$ of the incoming chain strand; (b) exact percent chordal speed fluctuation against sprocket tooth count $T$ (Khurmi Ch. 21, Fig. 21.11, p. 769).*

> [!info] Chain length (link count), exact center distance and slack-strand sag
> Ideal center distance is **30 to 50 pitches** (or roughly $C \approx D_2 + D_1/2$), keeping the wrap angle on the small sprocket at least **$120^\circ$** (automatically satisfied when $\text{V.R.} < 3$).
>
> Measuring center distance $C_p = x / p$ in pitches, the number of links (pitches) $K$ (or $L$ in Faires) is:
>
> $$K = 2 C_p + \frac{T_1 + T_2}{2} + \left(\frac{T_2 - T_1}{2\pi}\right)^2\frac{1}{C_p} \qquad \left(\text{Faires/Llovido: } L \approx 2 C_p + \frac{N_1 + N_2}{2} + \frac{(N_2 - N_1)^2}{40\,C_p}\right)$$
>
> Always round $K$ **up to an even integer** so alternating inner and outer links close without a weaker cranked offset link. Chain length is $L_{\text{len}} = K p$.
>
> **Adjustable centers:** compute the exact center distance for the chosen even $K$, then subtract **2 to 5 mm** for light initial slack:
>
> $$x = \frac{p}{4}\left[K - \frac{T_1 + T_2}{2} + \sqrt{\left(K - \frac{T_1 + T_2}{2}\right)^2 - 8\left(\frac{T_2 - T_1}{2\pi}\right)^2}\right]$$
>
> **Fixed centers (parabolic sag):** if center distance $C$ is fixed, the extra rounded length $(K - K_{\text{calc}})p$ sits in the slack strand of actual span $S = C + \dfrac{(K - K_{\text{calc}})p}{2}$, which yields a mid-span sag $h$ *(Faires Ch. 17, Prob. 861, p. 790)*:
>
> $$h = 0.433\sqrt{S^2 - C^2}$$
>
> *(Khurmi Ch. 21, pp. 762-763; Llovido MD Reviewer, p. 48; Faires Ch. 17, p. 790)*

> [!tip] Quick fact
> Never leave a chain link count $K$ as an odd integer unless unavoidable: a cranked **offset link** carries bending stress in its stepped side plates and cuts chain fatigue strength. Keep slack-strand sag near **2% of center distance** on horizontal drives; drives with heavy slack and impulsive loads need an idler sprocket on the slack strand *(Llovido MD Reviewer, p. 48; Faires Ch. 17, p. 788)*.

> [!example] Worked Example 6. Chordal speed fluctuation, link count and fixed-center sag (Board-format kinematics)
> An ANSI No. 60 roller chain ($p = 0.75\text{ in}$) connects a driving sprocket turning at $900\text{ rpm}$ to a driven sprocket at a 2:1 reduction with a fixed center distance of $C = 24.0\text{ in}$. (a) Compare the percent chordal speed variation for a 13-tooth vs. a 21-tooth driving sprocket. (b) Using $N_1 = 21$ and $N_2 = 42$, compute exact pitch diameters, $v_{\max}$ and $v_{\min}$, required even link count $K$, exact adjustable center distance $x$, and fixed-center mid-span sag $h$.
>
> **Basis.** ANSI No. 60 has $p = 6/8 = 0.75\text{ in}$; $C_p = 24.0 / 0.75 = 32\text{ pitches}$.
>
> **1. Chordal speed variation comparison (Part a)**
>
> $$\text{At } T = 13: \quad 1 - \cos\left(\frac{180^\circ}{13}\right) = 1 - \cos 13.85^\circ = 0.0291 = 2.91\%$$
>
> $$\text{At } T = 21: \quad 1 - \cos\left(\frac{180^\circ}{21}\right) = 1 - \cos 8.571^\circ = 0.0112 = 1.12\%$$
>
> Moving from 13 to 21 teeth cuts speed pulsation by more than half.
>
> **2. Pitch diameters and chordal velocities for 21T / 42T (Part b)**
>
> $$D_1 = \frac{0.75\text{ in}}{\sin(180^\circ / 21)} = 5.032\text{ in} \qquad D_2 = \frac{0.75\text{ in}}{\sin(180^\circ / 42)} = 10.036\text{ in}$$
>
> $$v_{\max} = \frac{\pi(5.032\text{ in})(900\text{ rpm})}{12\text{ in/ft}} = 1185.7\text{ fpm} \qquad v_{\min} = (1185.7\text{ fpm})\cos(8.571^\circ) = 1172.4\text{ fpm}$$
>
> **3. Link count, exact center distance and fixed-center sag**
>
> $$K_{\text{calc}} = 2(32) + \frac{21 + 42}{2} + \left(\frac{42 - 21}{2\pi}\right)^2\frac{1}{32} = 64.00 + 31.50 + 0.349 = 95.849 \implies K = 96\text{ links}$$
>
> $$L_{\text{len}} = (96)(0.75\text{ in}) = 72.0\text{ in}$$
>
> With $K - (N_1 + N_2)/2 = 96 - 31.5 = 64.5$:
>
> $$x = \frac{0.75\text{ in}}{4}\left[64.5 + \sqrt{64.5^2 - 8\left(\frac{21}{2\pi}\right)^2}\right] = 24.057\text{ in}$$
>
> If centers stay fixed at $C = 24.00\text{ in}$, the slack span is $S = 24.00 + (96 - 95.849)(0.75)/2 = 24.057\text{ in}$:
>
> $$h = 0.433\sqrt{(24.057\text{ in})^2 - (24.000\text{ in})^2} = 0.714\text{ in}$$
>
> *(Sag is $0.714 / 24 = 3.0\%$ of center distance, close to the 2% target.)*
>
> > [!success] Answer
> > (a) Chordal speed fluctuation drops from **2.91%** (13T) to **1.12%** (21T); (b) $D_1 = \mathbf{5.032\text{ in}}$, $D_2 = \mathbf{10.036\text{ in}}$, $v_{\max} = \mathbf{1185.7\text{ fpm}}$, $v_{\min} = \mathbf{1172.4\text{ fpm}}$, **$K = 96$ links** ($72.0\text{ in}$), exact $x = \mathbf{24.057\text{ in}}$, fixed-center sag $h = \mathbf{0.714\text{ in}}$.

## 6. Roller chain power ratings, failure regimes, lubrication and drive design

A properly lubricated roller chain almost never snaps from static tension. Instead, its rated power envelope for a 15,000-hour design life is bounded by **three distinct physical failure regimes** that shift as sprocket speed rises *(Faires Ch. 17, pp. 789-794; Llovido MD Reviewer, pp. 47-49)*:
1. **Low-to-moderate speed (link-plate fatigue):** each link plate cycles from tight-side tension to near-zero slack tension every pass around the drive, and fails in cyclic tensile fatigue (as in [[Variable Stresses and Fatigue]]). Because power scales with speed, this limit rises nearly linearly with rpm.
2. **Moderate-to-high speed (roller-bushing impact fatigue):** as speed rises, each roller strikes the sprocket tooth pocket with kinetic energy proportional to $n_1^2$, which cracks the rollers and bushings. This limit falls steeply with rpm ($n_1^{-1.5}$).
3. **Very high speed (pin-bushing galling):** centrifugal throw-off and frictional heat break down the hydrodynamic oil film between the pin and bushing, causing metal-to-metal welding (galling) unless pressurized oil-stream lubrication is supplied.

> [!info] ANSI / ASME roller chain power-rating equations (Faires)
> For a single-strand ANSI roller chain of pitch $p$ (in) on a small sprocket with $N_1$ teeth turning at $n_1$ rpm:
>
> **Link-plate fatigue rating (hp per strand):**
>
> $$H_1 = 0.004\,N_1^{1.08}\,n_1^{0.9}\,p^{3 - 0.07p}$$
>
> **Roller-bushing impact rating (hp per strand):**
>
> $$H_2 = K_r \left(\frac{100\,N_1}{n_1}\right)^{1.5} p^{0.8}$$
>
> where $K_r = \mathbf{29}$ for standard roller chains (ANSI No. 40 to 240), $K_r = \mathbf{17}$ for ANSI No. 25 and 35, and $K_r = \mathbf{3.4}$ for lightweight ANSI No. 41. The governing single-strand rating is $H_{\text{rated}} = \min(H_1, H_2)$.
>
> **Pin-bushing bearing pressure:**
>
> $$F = \frac{33\,000\,H_{\text{design}}}{v_m} \qquad p_b = \frac{F / N_{\text{strands}}}{C_p(E + 2J)}$$
>
> where $v_m$ is in fpm and $C_p(E + 2J)$ is the projected pin bearing area from Table 4.1 *(Faires Ch. 17, Probs. 861-864, pp. 789-794)*.

![[wr-ch-06-chain-rating-envelope.webp|520]]
*Fig. 6. Single-strand ANSI No. 60 ($N_1 = 21$) power-rating envelope showing Link-Plate Fatigue ($H_1$), Roller-Bushing Impact ($H_2$), peak transition speed (1589 rpm), and Lubrication Types I to IV speed bands.*

> [!info] Total chain tension, service factors and lubrication classes
> **Total driving-side load (Khurmi SI):** sums tangential pull, centrifugal force, and catenary sag tension:
>
> $$W = F_T + F_C + F_S = \frac{P}{v} + m v^2 + k\,m\,g\,x$$
>
> with $k = 2$ to $6$ for drives inclined below $40^\circ$ to horizontal ($k = 1$ to $1.5$ above $40^\circ$). Khurmi's service factor is $K_S = K_1 K_2 K_3$ (load $K_1$: 1.0 steady, 1.25 mild shock, 1.5 heavy shock; lubrication $K_2$: 0.8 continuous, 1.0 drop, 1.5 periodic; daily hours $K_3$: 1.0 for 8 h, 1.25 for 16 h, 1.5 for 24 h).
>
> **Table 6.1. Roller chain lubrication types and oil viscosities** *(Llovido MD Reviewer, pp. 47, 49)*
>
> | Lubrication type | Method | Max chain speed $v_{\max}$ | Ambient temp. & SAE grade |
> |---|---|---|---|
> | Type I (Manual) | Brush or spout oil can (at least once per 8 h) | $\le 300\text{ fpm}$ ($1.5\text{ m/s}$) | $20\text{--}40^\circ\text{F}$: SAE 20 |
> | Type II (Drip) | Drip lubricator directed between link plate edges | $\le 1300\text{ fpm}$ ($6.6\text{ m/s}$) | $40\text{--}100^\circ\text{F}$: SAE 30 |
> | Type III (Bath / Disc) | Lower strand dips to pitch line in oil sump, or slinger disc | $\le 2300\text{ fpm}$ ($11.7\text{ m/s}$) | $100\text{--}120^\circ\text{F}$: SAE 40 |
> | Type IV (Oil stream) | Circulating oil pump with continuous jet | $> 2300\text{ fpm}$ ($> 11.7\text{ m/s}$) | $120\text{--}140^\circ\text{F}$: SAE 50 |

> [!warning] Convention split: multi-strand capacity factor
> In modern ANSI/ASME standards, load sharing across parallel strands is imperfect, so multi-strand capacity equals $K_{\text{strand}} \times H_{\text{rated}}$ with **$K_{\text{strand}} = 1.0$ (1 strand), $1.7$ (2 strands), $2.5$ (3 strands), $3.3$ (4 strands), and $4.6$ (6 strands)**. Older Faires solutions (such as Problem 861 below) often divide $H_{\text{design}} / H_{\text{rated}}$ straight without a derating factor. Check whether the problem gives a multiple-strand factor table; when none is stated on a Philippine board exam problem drawn from Faires, show the straight division and note the ANSI factor if borderline *(Llovido MD Reviewer, p. 49; Faires Ch. 17, Prob. 861)*.

> [!tip] Quick fact
> The governing single-strand power rating is always the **smaller** of link-plate fatigue $H_1$ and roller-bushing impact $H_2$. For ANSI No. 60 on a 21-tooth pinion, link-plate fatigue governs up to **1589 rpm**, and roller-bushing impact takes over above that speed.

> [!example] Worked Example 7. ANSI roller chain selection, failure regimes, lubrication and pin bearing pressure (Faires Problem 861)
> A roller chain on a paving machine transmits 30 hp from a 4-cylinder diesel engine at 1000 rpm to a countershaft at 500 rpm with a fixed center distance of 24 in. Intermittent overloads reach 100%. (a) Select the ANSI chain number and number of strands using $N_1 = 21$ teeth. (b) Verify maximum allowable pitch, chain speed, and required lubrication type. (c) Compute the pin-bushing bearing pressure at design load. *(Faires Ch. 17, Prob. 861, pp. 788-791)*
>
> **Basis.** 100% overload gives design power $H_{\text{design}} = 2(30) = 60\text{ hp}$; $N_1 = 21$, $N_2 = 42$; $K_r = 29$; try ANSI No. 60 ($p = 0.75\text{ in}$, $C_p = 0.234\text{ in}$, $E = 0.500\text{ in}$, $J = 0.094\text{ in}$ from Table 4.1).
>
> **1. Maximum pitch and single-strand power ratings (Parts a and b)**
>
> $$p_{\max} = \left(\frac{900}{1000}\right)^{2/3} = 0.932\text{ in} \quad (\text{ANSI No. 60 has } p = 0.75\text{ in} < 0.932\text{ in, OK})$$
>
> Link-plate fatigue rating ($H_1$):
>
> $$H_1 = 0.004(21)^{1.08}(1000)^{0.9}(0.75)^{3 - 0.07(0.75)} = 0.004(26.809)(501.19)(0.4280) = 23.00\text{ hp/strand}$$
>
> Roller-bushing impact rating ($H_2$):
>
> $$H_2 = 29\left(\frac{100 \times 21}{1000}\right)^{1.5}(0.75)^{0.8} = 29(3.0432)(0.7944) = 70.11\text{ hp/strand}$$
>
> Link-plate fatigue governs: $H_{\text{rated}} = \min(23.00,\,70.11) = 23.00\text{ hp/strand}$.
>
> **2. Number of strands**
>
> By straight division (Faires):
>
> $$N_{\text{strands}} = \frac{60\text{ hp}}{23.00\text{ hp/strand}} = 2.61 \implies \text{3 strands (triplex ANSI No. 60)}$$
>
> *(Note: applying the ANSI multi-strand factor $K_{\text{strand}} = 2.5$ gives $2.5 \times 23.00 = 57.5\text{ hp} < 60\text{ hp}$, which would step up to 4 strands at $3.3 \times 23.00 = 75.9\text{ hp}$ under modern ANSI catalog rules.)*
>
> **3. Pitch diameter, chain speed and lubrication class**
>
> $$D_1 = \frac{0.75\text{ in}}{\sin(180^\circ / 21)} = 5.032\text{ in} \qquad v_m = \frac{\pi(5.032\text{ in})(1000\text{ rpm})}{12\text{ in/ft}} = 1317\text{ fpm}$$
>
> Because $1317\text{ fpm}$ slightly exceeds the 1300 fpm ceiling for Type II drip lubrication, specify **Type III (oil bath or slinger disc)** lubrication (Table 6.1).
>
> **4. Pin-bushing bearing pressure at design load (Part c)**
>
> $$F_{\text{total}} = \frac{33\,000(60\text{ hp})}{1317.4\text{ fpm}} = 1503\text{ lb} \qquad F_{\text{strand}} = \frac{1503\text{ lb}}{3} = 501.0\text{ lb/strand}$$
>
> $$A_b = C_p(E + 2J) = 0.234[0.500 + 2(0.094)] = 0.1610\text{ in}^2$$
>
> $$p_b = \frac{501.0\text{ lb}}{0.1610\text{ in}^2} = 3112\text{ psi}$$
>
> > [!success] Answer
> > **Triplex (3-strand) ANSI No. 60** roller chain ($p = 3/4\text{ in}$, 96 links, sag $0.714\text{ in}$ as in Ex. 6; 4-strand under strict ANSI multi-strand derating), **Type III oil bath/disc** lubrication ($v_m = 1317\text{ fpm}$), and pin bearing pressure **$3112\text{ psi}$**.[^faires-861]

## 7. Self-checks

> [!question]- 1. Why does a $6 \times 37$ wire rope tolerate a smaller sheave diameter ($18d$ minimum) than a $6 \times 7$ rope ($42d$ minimum) of the same outer diameter?
> > [!success]- Answer
> > Bending stress scales directly with individual wire diameter ($\sigma_b = E_{\text{eff}} d_w / D$). A $6 \times 37$ rope uses much finer wires ($d_w \approx 0.045d$) than a $6 \times 7$ rope ($d_w \approx 0.106d$), which cuts bending stress by more than half on the same sheave.

> [!question]- 2. Why does a wire rope absorb several times more shock energy than a solid steel rod of equal outer diameter and length?
> > [!success]- Answer
> > Cold-drawn wires carry much higher allowable stress than structural bar steel, and the helical strand geometry lowers the rope's axial modulus $E_r$ to roughly 40% of solid steel ($12 \times 10^6$ vs. $30 \times 10^6\text{ psi}$), producing far greater elastic stretch $\delta = FL/(A_m E_r)$ and strain energy $U = \frac{1}{2} F \delta$.

> [!question]- 3. When checking a mine hoist rope under working, accelerating, and no-slack starting conditions, which case yields the lowest factor of safety and why?
> > [!success]- Answer
> > Starting with no slack yields the lowest factor of safety because sudden load application doubles the entire static weight ($W_{st} = 2(W + w)$), adding an extra $(W + w)$ that is far larger than normal acceleration load $W_a = (W + w)a/g$.

> [!question]- 4. Why must a hoisting drum keep its fleet angle within $1.5^\circ$ (plain) or $2^\circ$ (grooved), and why are 2 to 3 dead turns left permanently on the drum?
> > [!success]- Answer
> > Excessive fleet angle causes the rope to scrub against groove flanks, wear unevenly, or jump onto adjacent coils. Leaving 2 to 3 dead turns lets capstan friction ($e^{f\theta}$) carry nearly all the line tension so the drum anchor clamp only holds a small residual pull.

> [!question]- 5. In a traction elevator accelerating upward, why does the counterweight tension drop below its static weight?
> > [!success]- Answer
> > As the car accelerates upward at $a$, the counterweight accelerates downward at $a$. By Newton's second law, $W_{\text{cw}} - F_2 = (W_{\text{cw}}/g)a$, so $F_2 = W_{\text{cw}}(1 - a/g)$, which lowers the slack-side tension available to prevent slip on the drive sheave.

> [!question]- 6. What is the pitch of an ANSI No. 100 roller chain, and why does using an odd number of pinion teeth with an even link count extend drive life?
> > [!success]- Answer
> > Drop the trailing 0 and divide by 8: $10/8 = 1.25\text{ in}$ ($31.75\text{ mm}$). Even links avoid a weak cranked offset link, while an odd tooth count prevents the same sprocket tooth from striking the same roller on every revolution, so wear distributes evenly.

> [!question]- 7. How do link-plate fatigue ($H_1$) and roller-bushing impact ($H_2$) behave differently as small-sprocket speed $n_1$ increases?
> > [!success]- Answer
> > Link-plate fatigue rating $H_1 \propto n_1^{0.9}$ rises with speed, while roller-bushing impact rating $H_2 \propto n_1^{-1.5}$ falls steeply with speed. The governing rating peaks where $H_1 = H_2$ and drops sharply above that speed.

> [!question]- 8. A roller chain runs at 1500 fpm. Which ANSI lubrication class is required, and what happens if Type I manual oiling is used instead?
> > [!success]- Answer
> > At 1500 fpm (between 1300 and 2300 fpm), **Type III (oil bath or slinger disc)** lubrication is required. Manual oiling (Type I, $\le 300\text{ fpm}$) starves the pin-bushing joints, which leads to rapid pitch elongation, overheating, and galling.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Hoisting wire rope static, accelerating and starting FS

- **Spot it:** "mine hoist", "depth", "$6 \times 19$" or "$8 \times 19$", "sheave/drum diameter", "acceleration", "starting with no slack".
- **3-Minute Steps:** 1) Compute hanging rope weight $w = w_{\text{unit}} L$. 2) Compute bending load $W_b = E_r d_w A / D$ (Khurmi SI, $E_r = 84\text{ GPa}$) or $F_b = E D_w A_m / D_s$ (Faires US, $E = 30 \times 10^6\text{ psi}$). 3) Compute $W_a = (W + w)a/g$ (converting $v$ to m/s or ft/s before dividing by $t$) and $W_{st} = 2(W + w)$. 4) Evaluate $\text{FS} = W_u / W_{\text{eff}}$ (Khurmi) or $N = (F_u - F_b)/F_t$ (Faires).
- **Traps & conventions:** Never confuse Khurmi's denominator bending load with Faires's numerator $(F_u - F_b)/F_t$; remember to include full hanging rope weight $w$ in both direct and acceleration loads.
- **Sanity check:** $\text{FS}_{\text{start}} < \text{FS}_{\text{acc}} < \text{FS}_{\text{work}}$, and bending stress $\sigma_b$ should be a small fraction (typically 5 to 20%) of $\sigma_u$.

### Pattern 2: Wire rope fatigue life, elastic stretch and drum bearing pressure

- **Spot it:** "expected life in bends", "fatigue factor of safety $N_f$", "$p/\sigma_u$", "cast-iron drum pressure", or "elastic stretch / energy absorbed".
- **3-Minute Steps:** 1) Find total tension $F_t = (W_h + wL)(1 + a/g)$. 2) Compute bearing pressure $p = 2F_t / (D_r D_s)$ and compare against 500 psi (cast iron) or 900 psi (cast steel). 3) Solve $N_f = D_r D_s (p/\sigma_u)\sigma_u / (2F_t)$ for $D_s$, $D_r$, or $p/\sigma_u$. 4) For stretch, use rope modulus $E_r = 12 \times 10^6\text{ psi}$ (NOT $30 \times 10^6$) in $\delta = FL/(A_m E_r)$ and $U = \frac{1}{2} F \delta$.
- **Traps & conventions:** Use $E = 30 \times 10^6\text{ psi}$ for Faires bending stress, but $E_r = 12 \times 10^6\text{ psi}$ for axial stretch; convert $L$ from feet to inches and $F_u$ from short tons to kips ($\times 2$).
- **Sanity check:** $p/\sigma_u$ lies near $0.0015$ to $0.0030$ for $10^5$ to $10^6$ bends.

### Pattern 3: Hoisting drum sizing, fleet angle and traction-sheave drives

- **Spot it:** "grooved drum length", "dead turns", "fleet angle", "2-part reeving", or "traction elevator / counterweight / wrap angle $540^\circ$".
- **3-Minute Steps:** 1) For drums: $L_{\text{rope}} = n_p H_{\text{lift}}$, $n_{\text{total}} = \lceil L_{\text{rope}}/(\pi D) \rceil + (2\text{ to }3)$, $L_d = n_{\text{total}} p_g$, and $\tan\alpha = (L_d/2)/L_{\text{lead}} \le \tan 2^\circ$. 2) For traction drives: $F_2 = W_{\text{cw}}(1 - a/g)$ (when hoisting upward), convert $\theta$ to radians, and compute $F_1 = F_2 e^{f\theta}$.
- **Traps & conventions:** Halve $L_d$ in the fleet-angle formula when the lead sheave is centered on the drum; convert multi-turn wrap angles ($360^\circ = 2\pi$, $540^\circ = 3\pi$) to radians before taking $e^{f\theta}$.
- **Sanity check:** For a grooved drum ($\alpha \le 2^\circ$), $L_{\text{lead}} \ge 14.3\,L_d$.

### Pattern 4: Roller chain kinematics, chordal action, link count and sag

- **Spot it:** "ANSI No. 60/80", "pitch circle diameter", "chordal speed variation", "number of links", or "slack / sag".
- **3-Minute Steps:** 1) Pitch $p = (\text{ANSI digits except last})/8$ in inches. 2) Exact pitch diameter $D = p/\sin(180^\circ/T)$ and speed $v_m = \pi D n / 12$. 3) Chordal variation $= 1 - \cos(180^\circ/T)$. 4) Compute $K$ from $C_p = C/p$, round **up to an even integer**, and compute $x$ (adjustable) or $h = 0.433\sqrt{S^2 - C^2}$ (fixed).
- **Traps & conventions:** Never use $D = Tp/\pi$ when exact pitch diameter is requested; never leave $K$ odd.
- **Sanity check:** $\pi D$ is always slightly larger than $Tp$; fixed-center sag $h$ is normally 1 to 4% of $C$.

### Pattern 5: Roller chain power rating, multi-strand selection and lubrication

- **Spot it:** "link-plate fatigue", "roller-bushing impact", "number of strands", "type of lubrication", or "pin bearing pressure".
- **3-Minute Steps:** 1) Compute $H_{\text{design}} = \text{SF} \times H_{\text{nom}}$ and check $p \le (900/n_1)^{2/3}$. 2) Compute both $H_1 = 0.004 N_1^{1.08} n_1^{0.9} p^{3 - 0.07p}$ and $H_2 = K_r (100 N_1 / n_1)^{1.5} p^{0.8}$; take $H_{\text{rated}} = \min(H_1, H_2)$. 3) Find strand count from $H_{\text{design}} / H_{\text{rated}}$ (or ANSI $K_{\text{strand}}$). 4) Check $v_m$ against 300 / 1300 / 2300 fpm for Lubrication Types I-IV, and $p_b = F_{\text{strand}}/[C_p(E + 2J)]$.
- **Traps & conventions:** Always evaluate both $H_1$ and $H_2$ so you do not miss roller-impact failure at high rpm; check whether $F_{\text{strand}}$ uses design hp or nominal hp per the problem statement.
- **Sanity check:** Pin bearing pressure $p_b$ typically falls between 1500 and 5000 psi on industrial drives.

## Appendix A. Formula sheet

### Wire ropes, drums and sheaves

| Quantity | Formula | Symbols and units |
|---|---|---|
| Direct and acceleration load | $F_t = (W + w)\left(1 + \dfrac{a}{g}\right)$; $W_a = \dfrac{W+w}{g}a$ | $W$ payload, $w$ hanging rope weight |
| Starting load (no slack) | $W_{st} = 2(W + w)$ | Effective starting load $= W_{st} + W_b$ |
| Bending stress (Khurmi SI) | $\sigma_b = \dfrac{E_r d_w}{D}$; $W_b = \sigma_b A$; $\text{FS} = \dfrac{W_u}{W_{\text{eff}}}$ | $E_r = 84\text{ GPa}$; $d_w, D$ in mm |
| Bending stress (Faires US) | $\sigma_b = \dfrac{E D_w}{D_s}$; $F_b = \sigma_b A_m$; $N = \dfrac{F_u - F_b}{F_t}$ | $E = 30 \times 10^6\text{ psi}$; $D_w, D_s$ in in |
| Elastic stretch and strain energy | $\delta = \dfrac{F L}{A_m E_r}$; $U = \dfrac{1}{2} F \delta$ | $E_r = 12 \times 10^6\text{ psi}$ ($6\times 19$, $6\times 37$) |
| Drum/sheave bearing pressure | $p = \dfrac{2 F_t}{D_r D_s}$ | Cast iron $\le 500\text{ psi}$; cast steel $\le 900\text{ psi}$ |
| Fatigue factor of safety (Faires) | $N_f = \dfrac{D_r D_s (p/\sigma_u)\,\sigma_u}{2 F_t}$ | $p/\sigma_u$ from Faires Fig. 17.30 |
| Grooved drum length and fleet angle | $n_{\text{tot}} = \lceil L_{\text{rope}}/(\pi D) \rceil + n_{\text{dead}}$; $L_d = n_{\text{tot}} p_g$; $\tan\alpha = \dfrac{L_d/2}{L_{\text{lead}}}$ | $\alpha \le 1.5^\circ$ plain, $\le 2.0^\circ$ grooved |
| Multi-part reeving tension | $F_{\text{line}} = \dfrac{W}{n_p\,\eta_{\text{reev}}}$; $L_{\text{rope}} = n_p H_{\text{lift}}$ | $n_p$ supporting parts; $\eta_s \approx 0.96\text{--}0.98$ |
| Traction drive friction ratio | $\dfrac{F_1}{F_2} = e^{f\theta}$; $F_2 = W_{\text{cw}}\left(1 - \dfrac{a}{g}\right)$ | $\theta$ in rad; $f$ from Table 3.1 |

### Roller chain drives

| Quantity | Formula | Symbols and units |
|---|---|---|
| Pitch circle and outside diameter | $D = \dfrac{p}{\sin(180^\circ / T)}$; $D_o = D + 0.8\,d_1$ | $p$ pitch; $T$ teeth; $d_1$ roller dia. |
| Velocity ratio and chain speed | $\text{V.R.} = \dfrac{N_1}{N_2} = \dfrac{T_2}{T_1}$; $v = \dfrac{\pi D N}{60}$ ($v_m = \dfrac{\pi D n}{12}\text{ fpm}$) | $N$ in rpm |
| Maximum allowable pitch (Faires) | $p \le \left(\dfrac{900}{n}\right)^{2/3}$ | $p$ in in; $n$ small-sprocket rpm |
| Chordal speed fluctuation | $v_{\min} = v_{\max}\cos\left(\dfrac{180^\circ}{T}\right)$; $\dfrac{\Delta v}{v_{\max}} = 1 - \cos\left(\dfrac{180^\circ}{T}\right)$ | $T$ driving sprocket teeth |
| Link count (even integer) | $K = 2 C_p + \dfrac{T_1 + T_2}{2} + \left(\dfrac{T_2 - T_1}{2\pi}\right)^2\dfrac{1}{C_p}$ | $C_p = x/p$; Faires uses $40 C_p$ |
| Exact center distance from $K$ | $x = \dfrac{p}{4}\left[K - \dfrac{T_1+T_2}{2} + \sqrt{\left(K - \dfrac{T_1+T_2}{2}\right)^2 - 8\left(\dfrac{T_2-T_1}{2\pi}\right)^2}\right]$ | Subtract 2-5 mm for initial slack |
| Fixed-center slack-strand sag | $h = 0.433\sqrt{S^2 - C^2}$ | $S = C + (K - K_{\text{calc}})p/2$ |
| Link-plate fatigue rating (ANSI) | $H_1 = 0.004\,N_1^{1.08}\,n_1^{0.9}\,p^{3 - 0.07p}$ | hp per strand; $p$ in in |
| Roller-bushing impact rating (ANSI) | $H_2 = K_r \left(\dfrac{100\,N_1}{n_1}\right)^{1.5} p^{0.8}$ | $K_r = 29$ (No. 40-240), $17$ (No. 25-35) |
| Pin-bushing bearing pressure | $p_b = \dfrac{F_{\text{strand}}}{C_p(E + 2J)}$ | $C_p$ pin dia., $E$ width, $J$ plate thick. |
| Total driving load (Khurmi SI) | $W = \dfrac{P}{v} + m v^2 + k m g x$; $W_B \approx 106\,p^2\text{ N}$ | $p$ in mm for $W_B$ |

## Appendix B. Board traps

1. **Groove contact (wire rope vs. V-belt):** V-belts wedge on groove sidewalls with bottom clearance; wire ropes rest on the rounded groove bottom ($r_g \approx 0.525d\text{--}0.55d$).
2. **Cold-drawn wire strength:** smaller wire diameter produces higher ultimate tensile strength, not lower, because cold drawing aligns and refines the steel grain.
3. **Regular vs. Lang lay:** regular lay resists untwisting and is general purpose; Lang lay resists abrasion better but spins unless guided.
4. **Splicing vs. spelter sockets:** splicing cuts wire rope strength by 25 to 30%; a zinc-filled socket is 100% efficient.
5. **Khurmi vs. Faires bending modulus and FS:** Khurmi uses $E_r = 84\text{ GPa}$ and $\text{FS} = W_u / (W + w + W_b)$; Faires uses $E = 30 \times 10^6\text{ psi}$ for bending, $E_r = 12 \times 10^6\text{ psi}$ for axial stretch, and $N = (F_u - F_b)/F_t$.
6. **Short tons vs. kips in Faires:** Table 1.2 gives $F_u$ in **short tons** (2000 lb = 2 kips per ton); multiply by 2 to get kips.
7. **Fleet angle limits:** $\alpha \le 1.5^\circ$ for plain drums and $\le 2.0^\circ$ for helically grooved drums, measured from the drum centerline to the flange ($L_d/2$, not $L_d$).
8. **Counterweight sign in traction drives:** accelerating the car upward accelerates the counterweight downward, so $F_2 = W_{\text{cw}}(1 - a/g)$ decreases rather than increases.
9. **Wrap angle in radians:** a $540^\circ$ double-wrap traction sheave is $3\pi\text{ rad}$, not 540, inside $e^{f\theta}$.
10. **ANSI chain pitch rule:** drop the last digit of the chain number and divide by 8 to get pitch in inches (No. 60 = 3/4 in, No. 80 = 1 in, No. 120 = 1.5 in).
11. **Exact chord vs. arc pitch diameter:** chain pitch is a chord, so $D = p/\sin(180^\circ/T)$ is always slightly larger than $Tp/\pi$.
12. **Link parity and pinion teeth:** round link count $K$ up to an **even** integer (avoiding a cranked offset link) and choose an **odd** tooth count on the small sprocket for even wear.
13. **Both roller-chain failure curves:** always check both link-plate fatigue $H_1$ and roller-bushing impact $H_2$; high speeds invert which curve governs.
14. **Lubrication speed ceilings:** Type I manual $\le 300\text{ fpm}$, Type II drip $\le 1300\text{ fpm}$, Type III bath/disc $\le 2300\text{ fpm}$, Type IV oil stream $> 2300\text{ fpm}$.

## Appendix C. Source index

### 1. Khurmi and Gupta, *A Textbook of Machine Design* (Chapters 20 and 21)

| Printed page | Book content | Pack section |
|---|---|---|
| 744-748 | Sec. 20.12-20.19 Wire rope construction, lays, designations, properties, FS | 1, 2 |
| 748-749 | Sec. 20.20-20.21 Wire rope sheaves, grooved drums, end fasteners (Table 20.13) | 1, 3 |
| 749-754 | Sec. 20.22-20.23 Hoisting rope stresses, design procedure; Ex. 20.10 (in companion pack) | 2 |
| 754-756 | Examples 20.11 and 20.12 (worked in full here) | 2 |
| 759-763 | Sec. 21.1-21.6 Chain basics, pitch chord, velocity ratio, length, center distance | 4, 5 |
| 764-772 | Sec. 21.10-21.18 Roller and silent chains, service factors, chordal action, design procedure | 4, 5, 6 |
| 772-774 | Example 21.1 (worked in [[V-belt, Rope and Chain Drives]]) | not repeated |

### 2. Agerico U. Llovido, *Machine Design Reviewer (Lecture)*

| PDF page | Reviewer content | Pack section |
|---|---|---|
| 44-46 | Sec. J.1-J.4 Roller/silent chains, pitch, pitch circle, ANSI chain numbering | 4 |
| 47-49 | Sec. J.5-J.14 Lubrication Types I-IV, viscosity, links, $N_{\min}$, max pitch, strands | 4, 5, 6 |
| 50-53 | Sec. K.1-K.11 Lays, preforming, grades, Faires bending/static/fatigue FS, Table AT 28, traction drives | 1, 2, 3 |

### 3. Virgil M. Faires, *Solution to Problems on Design of Machine Elements* (4th ed., Ch. 17)

| Printed page | Book content | Pack section |
|---|---|---|
| 788-791 | Prob. 861 Paving machine roller chain ($H_1, H_2$, sag $h$, bearing pressure $p_b$) | 5, 6 |
| 791-795 | Probs. 862-864 Additional roller chain drives (Table 17.8 dimensions) | 4, 6 |
| 798-801 | Prob. 866 Coal-mine hoist static FS, fatigue life, stretch and strain energy | 2 |
| 801-806 | Probs. 868-870 Mine hoist fatigue and cast-iron drum bearing pressure limits | 2, 3 |
| 807-808 | Prob. 871 Traction-sheave drive ($540^\circ$ wrap, lining friction, indefinite-life sheave) | 3 |

### 4. Figures embedded (`.webp` in `Images/`)

| File | Section | Basis / source |
|---|---|---|
| `wr-ch-01-wire-rope-anatomy.webp` | 1 | Cross-sections ($6\times 7, 6\times 19, 6\times 37, 8\times 19$) and regular vs. Lang lay (Khurmi Figs. 20.7-20.8) |
| `wr-ch-02-hoist-loads-fatigue.webp` | 2 | Computed load cases (Worked Ex. 1) and $\sigma_b$ vs. $D/d$ curves ($E_r = 84\text{ GPa}$) |
| `wr-ch-03-drum-groove-fleet.webp` | 3 | Helical drum groove profile (Khurmi Fig. 20.9) and fleet angle plan view |
| `wr-ch-04-roller-chain-anatomy.webp` | 4 | Bush roller chain joint cutaway and sprocket pitch-circle chord geometry (Khurmi Figs. 21.2, 21.7) |
| `wr-ch-05-chordal-action-curve.webp` | 5 | Chordal rise/drop geometry and exact speed fluctuation vs. $T$ (Khurmi Fig. 21.11) |
| `wr-ch-06-chain-rating-envelope.webp` | 6 | Computed ANSI No. 60 ($N_1=21$) log-log $H_1$/$H_2$ envelope and Lubrication Types I-IV |

[^khurmi-2011]: Khurmi rounds the metallic area $A = 430.96\text{ mm}^2$ to $431\text{ mm}^2$, giving $W_u = 810\,280\text{ N}$ vs. $810\,212\text{ N}$ unrounded; all three factors of safety match to two decimal places (6.13, 5.51, and 3.53). *(Khurmi Ch. 20, p. 755)*

[^faires-871]: Faires prints $F_1 = 249\,466\text{ lb}$ for part (b), which is a misprint for $2820\,e^{(0.495)(3\pi)} = 2820(106.194) = 299\,466\text{ lb}$. *(Faires Ch. 17, Prob. 871, p. 808)*

[^faires-861]: Faires rounds the 21-tooth ANSI No. 60 pitch diameter $D_1 = 5.032\text{ in}$ down to $5.0\text{ in}$, giving $v_m = 1309\text{ fpm}$ and $p_b = 3131\text{ psi}$ instead of $1317\text{ fpm}$ and $3112\text{ psi}$; both velocities sit just above the 1300 fpm Type II drip limit. *(Faires Ch. 17, Prob. 861, pp. 790-791)*
