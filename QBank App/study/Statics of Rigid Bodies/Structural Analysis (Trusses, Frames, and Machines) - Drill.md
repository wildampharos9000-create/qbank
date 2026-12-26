---
type: drill-set
generated: drill_to_md
drill: stat-structural-analysis-trusses-frames
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Structural Analysis (Trusses, Frames, and Machines)"
companion: "[[Structural Analysis (Trusses, Frames, and Machines) - Reviewer]]"
tags:
  - drill
---
# Structural Analysis (Trusses, Frames, and Machines) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Structural Analysis (Trusses, Frames, and Machines) - Reviewer]].

## Formulas from memory

> [!question]- SAF1. Static determinacy conditions for a planar (2D) truss and a space (3D) truss in terms of members $m$, support reactions $r$, and joints $j$
> Planar (2D): $$m + r = 2j$$ Space (3D): $$m + r = 3j$$ If $m + r < 2j$ (or $3j$), the truss is unstable; if $m + r > 2j$ (or $3j$), it is statically indeterminate.

> [!question]- SAF2. Member-to-joint relation for a minimal rigid simple truss in 2D ($r = 3$) and in 3D ($r = 6$)
> 2D simple truss (built from a base triangle by adding 2 bars and 1 joint): $$m = 2j - 3$$ 3D simple space truss (built from a base tetrahedron by adding 3 bars and 1 joint): $$m = 3j - 6$$

> [!question]- SAF3. Equilibrium equations for the 2D Method of Joints and maximum number of unknown forces at a starting joint
> $$\sum F_x = 0, \qquad \sum F_y = 0$$ Each pin is a coplanar concurrent force system, so start at a joint with at least one known force and at most $2$ unknown forces.

> [!question]- SAF4. Tilted-axis shortcut when two unknown bars at a 2D joint are both inclined
> Orient a local $x'$ axis along one unknown bar and write $$\sum F_{y'} = 0$$ perpendicular to it to isolate the second unknown in one equation without simultaneous algebra.

> [!question]- SAF5. Equilibrium equations for the 2D Method of Sections and the cut-member rule
> $$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_O = 0$$ Cut at most $3$ unknown members (unless $3$ of $4$ cut members intersect at a single moment center $O$, which still isolates the fourth member).

> [!question]- SAF6. Zero-Force Rule 1 (two-member joint in a 2D truss)
> If only $2$ non-collinear members meet at a joint and no external force or support reaction acts at that joint, both members carry zero axial force ($F_1 = F_2 = 0$).

> [!question]- SAF7. Zero-Force Rule 2 (three-member joint with a collinear pair in a 2D truss)
> If $3$ members meet at a joint with $2$ collinear and no external force or support reaction has a component along the third bar, then $F_3 = 0$ and the two collinear bars carry equal axial force ($F_1 = F_2$).

> [!question]- SAF8. Position unit-vector formula for a 3D space truss member force $\mathbf{F}_{AB}$ from joint $A$ to joint $B$
> $$\mathbf{F}_{AB} = F_{AB}\,\frac{\mathbf{r}_{AB}}{r_{AB}} = F_{AB}\left(\frac{x_B - x_A}{r_{AB}}\,\mathbf{i} + \frac{y_B - y_A}{r_{AB}}\,\mathbf{j} + \frac{z_B - z_A}{r_{AB}}\,\mathbf{k}\right)$$ where $r_{AB} = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$.

> [!question]- SAF9. Equilibrium equations for 3D space trusses by Method of Joints and Method of Sections
> 3D Method of Joints (ball-and-socket pin, $\le 3$ unknowns): $$\sum F_x = 0, \quad \sum F_y = 0, \quad \sum F_z = 0$$ 3D Method of Sections (cut segment, $6$ scalar equations): $$\sum \mathbf{F} = \mathbf{0}, \qquad \sum \mathbf{M} = \mathbf{0}$$

> [!question]- SAF10. 3D Zero-Force inspection rule for a space truss joint
> If all members meeting at an unloaded, unsupported 3D joint lie in a single plane except one out-of-plane member, summing forces perpendicular to that plane forces the out-of-plane member to carry zero force ($F_{\text{out}} = 0$).

> [!question]- SAF11. Ideal frictionless pulley hoist relation, ideal mechanical advantage (IMA), and SI weight-from-mass conversion
> $$P = \frac{W}{n_{\text{segments}}}, \qquad \text{IMA} = \frac{W}{P} = n_{\text{segments}}, \qquad W = m g$$ with $g = 9.81\text{ m/s}^2$, $m$ in $\text{kg}$, and $W, P$ in $\text{N}$.


## Problems with fresh numbers

### SAP1

A right-triangle planar truss $ABC$ has vertical member $AB$, horizontal bottom member $AC$, a pin at $A$, and a rocker at $C$. Inclined chord $BC$ makes an angle $\theta = 60^\circ$ with the vertical member $AB$. A horizontal load $P = 1150\text{ N}$ pushes to the right at top joint $B$.

> [!question]- Part 1. Using Method of Joints at $B$, find the compressive force $F_{BC}$ in $\text{N}$.
> **Hint**
>
> $\sum F_x = 0$ at joint $B$: $P - F_{BC}\sin\theta = 0$.
>
> **Work**
>
> $F_{BC} = \frac{P}{\sin\theta} = \frac{1150}{\sin 60^\circ} = 1,327.9\text{ N (C)}$
>
> **Answer:** $F_BC (C) = 1,327.9$ N

> [!question]- Part 2. Find the tensile forces $F_{BA}$ (from joint $B$) and $F_{CA}$ (from joint $C$) in $\text{N}$.
> **Hint**
>
> At joint $B$, $\sum F_y = 0 \implies F_{BA} = F_{BC}\cos\theta$. At joint $C$, $\sum F_x = 0 \implies F_{CA} = F_{BC}\sin\theta = P$.
>
> **Work**
>
> $F_{BA} = (1,327.9)\cos 60^\circ = 664.0\text{ N (T)}$; $F_{CA} = (1,327.9)\sin 60^\circ = 1,150.0\text{ N (T)}$
>
> **Answer:** $F_BA (T) = 664.0$ N; $F_CA (T) = 1,150.0$ N

### SAP2

A four-joint planar truss has a roller at $A(0,0)$, top joint $B(3,4)\text{ m}$ carrying a downward load $P_B = 550\text{ N}$, a pin at $C(6,4)\text{ m}$, and joint $D(6,0)$ carrying a rightward horizontal load $P_D = 900\text{ N}$. Diagonals $AB$ and $BD$ both follow a $3$-$4$-$5$ slope triangle.

> [!question]- Part 1. Find the upward roller reaction $A_y$ and the compressive force $F_{AB}$ in $\text{N}$.
> **Hint**
>
> Sum moments about pin $C(6,4)$ on the whole truss to get $A_y$, then use $\sum F_y = 0$ at joint $A$ with the $3$-$4$-$5$ slope.
>
> **Work**
>
> $A_y = \frac{3(550) + 4(900)}{6} = 875.0\text{ N}$; $F_{AB} = \frac{5}{4}A_y = \frac{5}{4}(875.0) = 1,093.8\text{ N (C)}$
>
> **Answer:** $A_y = 875.0$ N; $F_AB (C) = 1,093.8$ N

> [!question]- Part 2. Find the tensile force $F_{AD}$ and the signed axial force $F_{DB}$ (positive for tension, negative for compression) in $\text{N}$.
> **Hint**
>
> At joint $A$, $F_{AD} = \frac{3}{5}F_{AB}$. At joint $D$, assuming $F_{DB}$ pulls up-left in tension: $\sum F_x = 0 \implies -F_{AD} - \frac{3}{5}F_{DB} + P_D = 0$.
>
> **Work**
>
> $F_{AD} = \frac{3}{5}(1,093.8) = 656.2\text{ N (T)}$; $F_{DB} = \frac{5}{3}(900 - 656.2) = 406.2\text{ N}$
>
> **Answer:** $F_AD (T) = 656.2$ N; $F_DB (signed, +T/-C) = 406.2$ N

### SAP3

A three-panel parallel-chord truss has a pin at $A(0,0)$, bottom joints $B(6,0)$ and $C(12, 0)$ (carrying downward load $P_C = 1000\text{ N}$), a roller at $D(18, 0)$, and top joints $G(6,4)$ and $E(12, 4)$ (carrying rightward load $P_E = 250\text{ N}$), with all coordinates in meters. A vertical section cuts members $GE$, diagonal $GC$, and $BC$.

> [!question]- Part 1. Using the left segment and Method of Sections, find $F_{BC}$ (tension) and $F_{GE}$ (compression) in $\text{N}$.
> **Hint**
>
> Find $D_y$ from global $\sum M_A = 0$, $A_y = P_C - D_y$, and $A_x = P_E$ (left). Then take $\sum M_G = 0$ for $F_{BC}$ and $\sum M_C = 0$ for $F_{GE}$.
>
> **Work**
>
> $D_y = 722.2\text{ N}$, $A_y = 277.8\text{ N}$; $F_{BC} = \frac{(277.8)(6) + (250)(4)}{4} = 666.7\text{ N (T)}$; $F_{GE} = \frac{(277.8)(2\cdot 6)}{4} = 833.3\text{ N (C)}$
>
> **Answer:** $F_BC (T) = 666.7$ N; $F_GE (C) = 833.3$ N

> [!question]- Part 2. Find the tensile force in diagonal $GC$ in $\text{N}$.
> **Hint**
>
> Because $GE$ and $BC$ are horizontal, $\sum F_y = 0$ on the left segment gives $A_y - F_{GC}(h / \sqrt{a^2 + h^2}) = 0$.
>
> **Work**
>
> $L_{GC} = \sqrt{6^2 + 4^2} = 7.211\text{ m}$; $F_{GC} = (277.8)\frac{7.211}{4} = 500.8\text{ N (T)}$
>
> **Answer:** $F_GC (T) = 500.8$ N

### SAP4

A four-bay roof truss has horizontal bottom chord $A$-$B$-$C$-$D$-$E$ with four equal bays of length $a = 3\text{ m}$ (pin at $A$, roller at $E$) and top joints $H(3, 3.0)$, $G(2a, 4.5)$, and $F(3a, 3.0)$ in meters. Downward loads $P_C = 11.0\text{ kN}$ and $P_D = 2.5\text{ kN}$ act at $C$ and $D$. Cut through non-parallel chords $GF$, $CD$, and $45^\circ$ diagonal $CF$.

> [!question]- Part 1. Find the upward right support reaction $E_y$ in $\text{kN}$.
> **Hint**
>
> Take global $\sum M_A = 0$: $-P_C(2a) - P_D(3a) + E_y(4a) = 0$.
>
> **Work**
>
> $E_y = \frac{(11.0)(2) + (2.5)(3)}{4} = 7.375\text{ kN}$
>
> **Answer:** $E_y = 7.375$ kN

> [!question]- Part 2. Extending chords $GF$ and $CD$ to their external intersection $O$ (distance $a$ right of $E$) and sliding $F_{CF}$ to joint $C$, find the signed axial force $F_{CF}$ in $\text{kN}$ (positive for compression, negative for tension).
> **Hint**
>
> With $O$ at $a$ right of $E$ ($2a$ right of $D$, $3a$ right of $C$), $\sum M_O = 0$ on the right segment gives $-F_{CF}\sin 45^\circ(3a) + P_D(2a) - E_y(a) = 0$.
>
> **Work**
>
> $F_{CF} = \frac{2(2.5) - 7.375}{3\sin 45^\circ} = -1.120\text{ kN}$
>
> **Answer:** $F_CF (signed, +C/-T) = -1.120$ kN

### SAP5

A symmetric pitched roof truss has rafters $A$-$F$-$E$ and $E$-$D$-$C$ inclined at $\theta = 30^\circ$ to the horizontal bottom chord $A$-$B$-$C$ ($AB = BC = 4\text{ m}$). Downward vertical loads act at $A$ ($P_A = 750\text{ N}$), mid-rafter $F$ at $x = 2\text{ m}$ ($P_F = 1750\text{ N}$), apex $E$ ($P_E = 1750\text{ N}$), and mid-rafter $D$ at $x = 6\text{ m}$ ($P_D = 750\text{ N}$). Global equilibrium gives left support reaction $A_y = 3,125.0\text{ N}$.

> [!question]- Part 1. Take a 4-member section cut across $ED$, $EB$, $FB$, and $AB$ and sum moments about $B$ on the left half to find the compressive rafter force $F_{ED}$ in $\text{N}$.
> **Hint**
>
> Members $EB$, $FB$, and $AB$ all pass through $B$. Slide $F_{ED}$ to $C$ ($4\text{ m}$ right of $B$) so only $F_{ED}\sin\theta$ creates a moment about $B$.
>
> **Work**
>
> $F_{ED} = \frac{A_y - P_A - 0.5 P_F}{\sin\theta} = \frac{3,125.0 - 750 - 0.5(1750)}{\sin 30^\circ} = 3,000.0\text{ N (C)}$
>
> **Answer:** $F_ED (C) = 3,000.0$ N

> [!question]- Part 2. Isolate apex joint $E$ to find the tensile force in vertical hanger $EB$ in $\text{N}$.
> **Hint**
>
> By horizontal symmetry at $E$, $F_{EF} = F_{ED}$, so $\sum F_y = 0 \implies F_{EB} = 2 F_{ED}\sin\theta - P_E$.
>
> **Work**
>
> $F_{EB} = 2(3,000.0)\sin 30^\circ - 1750 = 1,250.0\text{ N (T)}$
>
> **Answer:** $F_EB (T) = 1,250.0$ N

### SAP6

A 3D space truss has joints at $C(0,0,0)$, $D(0,3,0)$, $E(3,3,0)$, $A(0,0,2)$, and $B(0,3,2)$ in meters. Joint $A$ carries a horizontal load $\mathbf{P}_A = -3.5\,\mathbf{j}\text{ kN}$ and joint $B$ carries a downward vertical load $\mathbf{P}_B = -8.0\,\mathbf{k}\text{ kN}$. Members at $A$ are $AB$, $AC$, and $AE$; members at $B$ are $AB$, $BE$, $CB$, and $BD$.

> [!question]- Part 1. Analyze joint $A$ then joint $B$ to find $F_{AB}$ (tension) and $F_{CB}$ (compression) in $\text{kN}$.
> **Hint**
>
> At joint $A$, $\sum F_x = 0 \implies F_{AE} = 0$, so $F_{AB} = P_A$. At joint $B$, $\sum F_x = 0 \implies F_{BE} = 0$, and $\sum F_y = 0 \implies F_{CB}(L / \sqrt{L^2 + H^2}) = F_{AB}$.
>
> **Work**
>
> $F_{AB} = 3.50\text{ kN (T)}$; $r_{CB} = \sqrt{3^2 + 2^2} = 3.606\text{ m}$; $F_{CB} = (3.5)\frac{3.606}{3} = 4.21\text{ kN (C)}$
>
> **Answer:** $F_AB (T) = 3.500$ kN; $F_CB (C) = 4.206$ kN

> [!question]- Part 2. From $\sum F_z = 0$ at joint $B$, find the signed axial force $F_{BD}$ in $\text{kN}$ (positive for tension, negative for compression).
> **Hint**
>
> At joint $B$, $-P_B - F_{BD} + F_{CB}(H / r_{CB}) = 0 \implies F_{BD} = P_A(H/L) - P_B$.
>
> **Work**
>
> $F_{BD} = (3.5)\frac{2}{3} - 8.0 = -5.67\text{ kN}$
>
> **Answer:** $F_BD (signed, +T/-C) = -5.667$ kN

### SAP7

Frame $ABC$ consists of an unloaded pin-ended strut $AB$ inclined at $\theta = 50^\circ$ above the horizontal, supporting the left end $B$ of a horizontal beam $BC$ of length $L = 4\text{ m}$ pinned to a wall at $C$. Beam $BC$ carries a downward vertical load $P = 2200\text{ N}$ at distance $d = 2.5\text{ m}$ from wall pin $C$.

> [!question]- Part 1. Recognizing $AB$ as a two-force member, find the compressive strut force $F_{AB}$ in $\text{N}$.
> **Hint**
>
> Sum moments about wall pin $C$ on beam $BC$: $P d - (F_{AB}\sin\theta) L = 0$.
>
> **Work**
>
> $F_{AB} = \frac{(2200)(2.5)}{(4)\sin 50^\circ} = 1,794.9\text{ N}$
>
> **Answer:** $F_AB (C) = 1,794.9$ N

> [!question]- Part 2. Find the horizontal reaction $C_x$ (leftward) and vertical reaction $C_y$ (upward) exerted by pin $C$ on beam $BC$, in $\text{N}$.
> **Hint**
>
> On beam $BC$: $\sum F_x = 0 \implies C_x = F_{AB}\cos\theta$; $\sum F_y = 0 \implies C_y = P - F_{AB}\sin\theta$.
>
> **Work**
>
> $C_x = (1,794.9)\cos 50^\circ = 1,153.8\text{ N}$; $C_y = 2200 - (1,794.9)\sin 50^\circ = 825.0\text{ N}$
>
> **Answer:** $C_x = 1,153.8$ N; $C_y = 825.0$ N

### SAP8

Compound beam $ABC$ is fixed to a wall at $A$, connected by an internal hinge at $B$ ($AB = 3\text{ m}$), and supported on a roller at $C$ ($BC = 2\text{ m}$). Segment $AB$ carries a load $P = 18\text{ kN}$ at $d = 2.0\text{ m}$ from $A$ directed down and left along a $3$-horizontal to $4$-vertical ($3$-$4$-$5$) slope. Segment $BC$ carries a downward uniform distributed load $w = 5\text{ kN/m}$ over its full length.

> [!question]- Part 1. Dismember at internal hinge $B$ and solve segment $BC$ first to find the upward roller reaction $C_y$ in $\text{kN}$.
> **Hint**
>
> UDL resultant on $BC$ is $w L_2$ acting at $L_2/2$ from $B$. Sum moments about $B$ on $BC$.
>
> **Work**
>
> $C_y = \frac{w L_2}{2} = \frac{(5)(2)}{2} = 5.00\text{ kN}$ (and $B_y = 5.00\text{ kN}$ upward on $BC$, downward on $AB$)
>
> **Answer:** $C_y = 5.000$ kN

> [!question]- Part 2. Transfer $B_y$ downward onto segment $AB$ and find the wall support reactions $A_x$ (right), $A_y$ (up), and $M_A$ (CCW) at $A$.
> **Hint**
>
> On $AB$: $A_x = \frac{3}{5}P$, $A_y = \frac{4}{5}P + B_y$, and $M_A = (\frac{4}{5}P)d + B_y L_1$.
>
> **Work**
>
> $A_x = \frac{3}{5}(18) = 10.80\text{ kN}$; $A_y = \frac{4}{5}(18) + 5.00 = 19.40\text{ kN}$; $M_A = \frac{4}{5}(18)(2.0) + (5.00)(3) = 43.80\text{ kN}\cdot\text{m}$
>
> **Answer:** $A_x = 10.80$ kN; $A_y = 19.40$ kN; $M_A (CCW) = 43.80$ kN*m


## Terms

> [!question]- SAT1. Truss and planar truss
> A truss is a rigid framework of slender straight members joined at their ends. A planar truss lies in a single plane and carries coplanar loads transferred via purlins (roofs) or stringers and floor beams (bridges).

> [!question]- SAT2. Two-force member
> A straight or curved member loaded only at two pin-connected end points with no intermediate forces or couples; its internal force acts strictly along the line joining those two pins.

> [!question]- SAT3. Tension ($T$) vs. compression ($C$) on a joint free-body diagram
> Tension ($T$) elongates a bar and pulls away from the joint pin; compression ($C$) shortens a bar and pushes toward the joint pin.

> [!question]- SAT4. Simple truss (2D and 3D)
> A rigid truss built from a base triangle (2D) by adding 2 bars and 1 joint at a time ($m = 2j - 3$), or from a base tetrahedron (3D) by adding 3 bars and 1 joint at a time ($m = 3j - 6$).

> [!question]- SAT5. Compound truss
> Two or more rigid simple trusses connected either by three non-parallel, non-concurrent links or by a common pin plus one non-concurrent link.

> [!question]- SAT6. Zero-force member
> A truss bar carrying zero axial force under the given loading case, retained in the structure to brace compression chords against buckling and to carry secondary, erection, or reversed wind loads.

> [!question]- SAT7. Method of Joints
> A truss-analysis procedure that isolates one pin at a time as a concurrent force system ($\sum F_x = 0, \sum F_y = 0$), starting at a joint with at most 2 unknowns and transferring solved forces to adjacent pins.

> [!question]- SAT8. Method of Sections
> A truss-analysis procedure that passes an imaginary cut completely through a truss (crossing at most 3 unknown bars) and applies planar rigid-body equilibrium ($\sum F_x = 0, \sum F_y = 0, \sum M_O = 0$) to an isolated segment.

> [!question]- SAT9. Space truss and ball-and-socket joint
> A 3D pin-jointed framework of spatial two-force members whose joints are modeled as smooth ball-and-socket connections that transmit force components in $x, y, z$ without resisting moments.

> [!question]- SAT10. Multi-force member, frame, and machine
> A multi-force member carries three or more forces (or forces plus a couple), so its pin reactions do not act along the bar axis. A frame is a stationary structure with at least one multi-force member; a machine has moving parts that transmit and alter forces.


## Theory check

> [!question]- SAC1. Why do compression members in real steel and timber trusses need thicker cross-sections than tension members carrying the same force magnitude?
> Compressive bars are governed by buckling (column instability), whereas tension members stretch stably up to material yield or fracture.

> [!question]- SAC2. Why is a long-span bridge or roof truss supported on a pin at one end and a roller or rocker at the opposite end?
> The roller or rocker permits horizontal thermal expansion and elastic deformation without inducing extra horizontal support reactions.

> [!question]- SAC3. What two design idealizations turn every truss bar into a two-force member, and how is member self-weight handled if it is not neglected?
> 1) All external loads act only at the joints (if self-weight is included, half the weight of each bar is placed vertically at each end pin). 2) Joints act as smooth frictionless pins, valid whenever all meeting member centerlines are concurrent.

> [!question]- SAC4. Why is satisfying $m + r = 2j$ necessary for static determinacy of a planar truss, yet not sufficient to guarantee stability?
> A truss with $m + r = 2j$ is still unstable if its external support reactions are all parallel or concurrent, or if an internal rectangular panel lacks a diagonal brace.

> [!question]- SAC5. How can a Method of Sections cut cross four unknown members and still isolate one member force in a single equation?
> If three of the four cut members intersect at a single point, summing moments about that intersection eliminates all three and solves the fourth member directly.

> [!question]- SAC6. In Method of Sections, may you sum moments about a joint on the discarded half of the truss (or outside the truss), and what rule must you obey?
> Yes, as long as you include only the external forces and cut member forces acting on the kept segment.

> [!question]- SAC7. What happens to a pin-ended frame member if even a single intermediate load, member weight, or couple is applied between its two end pins?
> It ceases to be a two-force member and becomes a multi-force member; its pin reactions no longer act along the line joining the two pins and must be drawn as rectangular components ($B_x, B_y$).

> [!question]- SAC8. Why can a pulley hoist lifting a crate at constant speed be analyzed with static equilibrium, and which rope segments enter $\sum F_y = 0$ for the load block?
> Constant speed means zero acceleration ($\mathbf{a} = \mathbf{0}$), so $\sum \mathbf{F} = \mathbf{0}$ holds. Only the vertical rope segments attached directly to the movable load block lift it; a free pulling end coming off a fixed upper sheave does not.
