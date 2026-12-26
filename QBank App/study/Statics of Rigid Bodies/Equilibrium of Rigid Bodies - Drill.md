---
type: drill-set
generated: drill_to_md
drill: stat-equilibrium-of-rigid-bodies
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Equilibrium of Rigid Bodies"
companion: "[[Equilibrium of Rigid Bodies - Reviewer]]"
tags:
  - drill
---
# Equilibrium of Rigid Bodies - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Equilibrium of Rigid Bodies - Reviewer]].

## Formulas from memory

> [!question]- ERBF1. Necessary and sufficient vector equations of static equilibrium for a rigid body
> $$\sum \mathbf{F} = \mathbf{0}, \qquad \sum \mathbf{M}_O = \mathbf{0}$$ where $\mathbf{F}$ is in $\text{N}$ ($\text{lb}$) and $\mathbf{M}_O$ is in $\text{N}\cdot\text{m}$ ($\text{lb}\cdot\text{ft}$).

> [!question]- ERBF2. Standard scalar equations of equilibrium for a 2D coplanar force system in the $x$-$y$ plane
> $$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_O = 0$$ yielding 3 independent scalar equations.

> [!question]- ERBF3. Two alternative independent sets of 2D equilibrium equations and the geometric condition each requires
> Set 1: $\sum F_x = 0, \sum M_A = 0, \sum M_B = 0$ (line $AB$ not parallel to the $y$-axis). Set 2: $\sum M_A = 0, \sum M_B = 0, \sum M_C = 0$ (points $A, B, C$ not collinear).

> [!question]- ERBF4. Directional balance form of equilibrium used on Philippine board formula sheets (Capote & Mandawe)
> $$F_R = F_L, \quad F_U = F_D, \quad F_1 = F_2, \quad M_A = M_B$$ (right equals left, up equals down, opposing $z$-forces equal, and opposing moments equal).

> [!question]- ERBF5. Resultant magnitude and centroid location of a uniformly distributed load (UDL) of intensity $w$ over length $L$
> $$R = wL \quad \text{acting at } \bar{x} = \frac{L}{2}$$ with $w$ in $\text{N/m}$ and $L$ in $\text{m}$.

> [!question]- ERBF6. Resultant magnitude and centroid location of a triangular distributed load tapering from peak $w_o$ to $0$ over length $L$
> $$R = \frac{1}{2}w_o L \quad \text{acting at } \bar{x} = \frac{L}{3} \text{ from the peak end } \left(\frac{2L}{3} \text{ from the zero end}\right).$$

> [!question]- ERBF7. Horizontal force $P$ applied at the top of a roller (weight $W$, radius $r$) to start pulling it over a step of height $h < r$
> $$P = W \frac{\sqrt{r^2 - (r - h)^2}}{2r - h}$$ obtained from $\sum M_{\text{corner}} = 0$ with $x_W = \sqrt{r^2 - (r-h)^2}$ and $y_P = 2r - h$.

> [!question]- ERBF8. Horizontal force $P$ applied at the center (axle) of a roller (weight $W$, radius $r$) to start pulling it over a step of height $h < r$
> $$P = W \frac{\sqrt{r^2 - (r - h)^2}}{r - h}$$ where the pull lever arm above the step corner is $y_P = r - h$.

> [!question]- ERBF9. Lever moment balance equation relating effort $F_1$, load $F_2$, and perpendicular fulcrum distances $d_1, d_2$
> $$F_1 d_1 = F_2 d_2 \implies \frac{d_1}{d_2} = \frac{F_2}{F_1}$$

> [!question]- ERBF10. Six scalar equations of 3D rigid-body equilibrium
> $$\sum F_x = 0, \quad \sum F_y = 0, \quad \sum F_z = 0, \qquad \sum M_x = 0, \quad \sum M_y = 0, \quad \sum M_z = 0$$

> [!question]- ERBF11. Vector equilibrium equation for moments about an arbitrary skew axis $a$ with unit vector $\mathbf{u}_a$
> $$\sum M_a = \mathbf{u}_a \cdot \sum (\mathbf{r} \times \mathbf{F}) = 0$$ where $\mathbf{r}$ runs from any point on axis $a$ to any point on the line of action of $\mathbf{F}$.

> [!question]- ERBF12. Static determinacy classification comparing reaction unknowns $r$ against independent equations $n_{\text{eq}}$ ($3$ in 2D, $6$ in 3D)
> $r = n_{\text{eq}}$ (with proper non-concurrent, non-parallel geometry): statically determinate; $r > n_{\text{eq}}$: statically indeterminate (degree $r - n_{\text{eq}}$); $r < n_{\text{eq}}$: partially constrained.


## Problems with fresh numbers

### ERBP1

A simply supported beam of span 10 m carries a uniformly distributed load (including its own weight) of 600 N/m across the entire span and a concentrated downward load of 450 N at 2.0 m from the left support $A$.

> [!question]- Part 1. Find the vertical reaction $R_A$ at the left support in N.
> **Hint**
>
> Replace the UDL with $W_{\text{UDL}} = wL$ at $L/2$, then take $\sum M_B = 0$.
>
> **Work**
>
> $W_{\text{UDL}} = (600)(10) = 6,000.0\text{ N}$ at $L/2$. From $\sum M_B = 0$: $R_A = [(6,000.0)(10/2) + (450)(10 - 2.0)] / 10 = 3,360.0\text{ N}$.
>
> **Answer:** $R_A = 3,360.0$ N

> [!question]- Part 2. Find the vertical reaction $R_B$ at the right support in N.
> **Hint**
>
> Use $\sum F_y = 0$: $R_B = W_{\text{UDL}} + P - R_A$.
>
> **Work**
>
> $R_B = 6,000.0 + 450 - 3,360.0 = 3,090.0\text{ N}$.
>
> **Answer:** $R_B = 3,090.0$ N

### ERBP2

A horizontal beam of length 10 m is supported by a rocker at $A$ ($x = 0$) and a smooth pin at $B$ ($x = 10$ m). Neglect beam weight. An inclined force of 650 N acts downward and to the right at $45^\circ$ below the horizontal on a bracket 0.2 m above the beam centerline at $x = 1.5$ m. Vertical downward loads of 300 N at $x = 4.0$ m and 300 N directly at pin $B$ also act on the beam.

> [!question]- Part 1. Find the horizontal pin reaction magnitude $B_x$ (acting left) in N.
> **Hint**
>
> Sum horizontal forces: $\sum F_x = 0 \implies B_x = F\cos\theta$.
>
> **Work**
>
> $B_x = (650)\cos(45^\circ) = 459.62\text{ N}$.
>
> **Answer:** $B_x = 459.62$ N

> [!question]- Part 2. Find the upward rocker reaction $A_y$ in N.
> **Hint**
>
> Take $\sum M_B = 0$ and include the clockwise moment $-F_x h$ from the offset bracket.
>
> **Work**
>
> $A_y = [(300)(10 - 4.0) + (459.62)(10 - 1.5) - (459.62)(0.2)] / 10 = 561.48\text{ N}$.
>
> **Answer:** $A_y = 561.48$ N

> [!question]- Part 3. Find the upward pin reaction $B_y$ in N.
> **Hint**
>
> Use $\sum F_y = 0$: $B_y = F\sin\theta + P_1 + P_2 - A_y$.
>
> **Work**
>
> $B_y = 459.62 + 300 + 300 - 561.48 = 498.14\text{ N}$.
>
> **Answer:** $B_y = 498.14$ N

### ERBP3

A simply supported beam of total span $2L = 7.0$ m (pin at $A$ at $x = 0$, roller at $B$ at $x = 7.0$ m) carries a triangular distributed load tapering linearly from a peak intensity of 660 N/m at $A$ to $0$ at midspan ($x = 3.5$ m), plus a concentrated downward load of 400 N at midspan.

> [!question]- Part 1. Find the vertical reaction $R_A$ at support $A$ in N.
> **Hint**
>
> The triangular resultant is $R_{\text{tri}} = \frac{1}{2}w_o L$ at $L/3$ from $A$ (so $5L/3$ from $B$). Sum moments about $B$.
>
> **Work**
>
> $R_{\text{tri}} = 0.5(660)(3.5) = 1,155.0\text{ N}$ at $5L/3$ from $B$. From $\sum M_B = 0$: $R_A = [(1,155.0)(5(3.5)/3) + (400)(3.5)] / 7.0 = 1,162.50\text{ N}$.
>
> **Answer:** $R_A = 1,162.50$ N

> [!question]- Part 2. Find the vertical reaction $R_B$ at support $B$ in N.
> **Hint**
>
> Use $\sum F_y = 0$: $R_B = R_{\text{tri}} + P - R_A$.
>
> **Work**
>
> $R_B = 1,155.0 + 400 - 1,162.50 = 392.50\text{ N}$.
>
> **Answer:** $R_B = 392.50$ N

### ERBP4

A horizontal box wrench is fixed at bolt $A$, with arm segments $AB = 0.35$ m and $BC = 0.50$ m. At $B$, a force of 26 N pulls downward and left along a $5\text{--}12\text{--}13$ slope ($5$ horizontal, $12$ vertical). At $C$, a force of 45 N pulls downward and right at $30^\circ$ below the horizontal. The wrench does not turn.

> [!question]- Part 1. Find the horizontal and vertical reaction components $A_x$ (positive right) and $A_y$ (positive up) exerted by the bolt on the wrench in N.
> **Hint**
>
> Apply $\sum F_x = 0$ and $\sum F_y = 0$: $A_x = F_1(5/13) - F_2\cos\theta$ and $A_y = F_1(12/13) + F_2\sin\theta$.
>
> **Work**
>
> $A_x = (26)(5/13) - (45)\cos(30^\circ) = -28.97\text{ N}$; $A_y = (26)(12/13) + (45)\sin(30^\circ) = 46.50\text{ N}$.
>
> **Answer:** $A_x = -28.97$ N; $A_y = 46.50$ N

> [!question]- Part 2. Find the counterclockwise reaction couple moment $M_A$ at bolt $A$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> Sum moments about $A$: only the vertical components $F_{1y}$ at distance $a$ and $F_{2y}$ at distance $a + b$ produce moments about $A$.
>
> **Work**
>
> $M_A = (24.00)(0.35) + (22.50)(0.35 + 0.50) = 27.52\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_A = 27.52$ N·m

### ERBP5

A uniform beam of unknown weight rests on a fulcrum 0.8 m from its left end. Suspending a 450 kg load from the left end balances the beam. When the 450 kg load is moved to the right end, a 1200 kg load must be suspended from the left end to restore balance.

> [!question]- Part 1. Find the total length $L$ of the beam in m.
> **Hint**
>
> Write $\sum M_{\text{fulcrum}} = 0$ for both cases and substitute $W_b(L/2 - d) = m_1 d$ into Case 2.
>
> **Work**
>
> Case 1 gives $W_b(L/2 - 0.8) = (450)(0.8)$. Case 2 gives $(1200)(0.8) = (450)(L - 0.8) + (450)(0.8) = (450)L$, so $L = (1200/450)(0.8) = 2.13\text{ m}$.
>
> **Answer:** $L = 2.133$ m

> [!question]- Part 2. Find the mass $W_b$ of the uniform beam in kg.
> **Hint**
>
> Substitute $L$ back into Case 1: $W_b = m_1 d / (L/2 - d)$.
>
> **Work**
>
> $W_b = (450)(0.8) / (2.13/2 - 0.8) = 1,350.0\text{ kg}$.
>
> **Answer:** $W_b = 1,350.0$ kg

### ERBP6

A circular roller with diameter 24 in weighs 64 lb and rests against a rectangular brick 5.0 in high.

> [!question]- Part 1. Find the horizontal pull $P_{\text{top}}$ (in lb) applied at the top of the roller needed to start rolling it over the brick.
> **Hint**
>
> Sum moments about the brick corner: $P_{\text{top}}(2r - h) = W\sqrt{r^2 - (r-h)^2}$ with $r = D/2$.
>
> **Work**
>
> $r = 12.0\text{ in}$, $x_W = \sqrt{12.0^2 - 7.0^2} = 9.75\text{ in}$, $y_{\text{top}} = 2(12.0) - 5.0 = 19.0\text{ in}$, so $P_{\text{top}} = (64)(9.75)/19.0 = 32.83\text{ lb}$.
>
> **Answer:** $P_top = 32.83$ lb

> [!question]- Part 2. Find the horizontal pull $P_{\text{center}}$ (in lb) if the pull is applied at the roller's center (axle) instead of its top.
> **Hint**
>
> At the axle, the pull's vertical moment arm above the brick corner shrinks to $r - h$.
>
> **Work**
>
> $P_{\text{center}} = (64)(9.75)/7.0 = 89.11\text{ lb}$.
>
> **Answer:** $P_center = 89.11$ lb

### ERBP7

Lever $ABC$ (negligible weight) is pin-supported at $A(0, 0)$ and attached at $B(-0.20, 0.25)$ m to a short bent two-force link $BD$, where pin $D$ is 0.20 m left and 0.20 m below $B$. Point $C$ lies 0.40 m directly above $B$ and carries a horizontal pull of 700 N to the right.

> [!question]- Part 1. Find the axial force $F$ in two-force link $BD$ in N.
> **Hint**
>
> Link $BD$ acts along the straight chord from $D$ to $B$ with $\cos\alpha = d_x/\sqrt{d_x^2 + d_y^2}$ and $\sin\alpha = d_y/\sqrt{d_x^2 + d_y^2}$. Take $\sum M_A = 0$ on lever $ABC$.
>
> **Work**
>
> From $\sum M_A = 0$: $(F\cos\alpha)y_B + (F\sin\alpha)x_B = P(y_B + h_C)$, giving $F = (700)(0.25 + 0.40) / [(0.25)(0.7071) + (0.20)(0.7071)] = 1,429.9\text{ N}$.
>
> **Answer:** $F = 1,429.9$ N

> [!question]- Part 2. Find the magnitude of the pin reaction $F_A$ at $A$ in N.
> **Hint**
>
> Find $A_x = F\cos\alpha - P$ and $A_y = F\sin\alpha$, then compute $F_A = \sqrt{A_x^2 + A_y^2}$.
>
> **Work**
>
> $A_x = 311.1\text{ N}$, $A_y = 1,011.1\text{ N}$, so $F_A = \sqrt{(311.1)^2 + (1,011.1)^2} = 1,057.9\text{ N}$.
>
> **Answer:** $F_A = 1,057.9$ N

### ERBP8

A homogeneous 160 kg rectangular plate (2.0 m along $x$, 2.0 m along $y$) lies in the horizontal $x$-$y$ plane with one corner at $O(0,0,0)$. It is supported by a roller at $A(2.0, 0, 0)$ m, a ball-and-socket joint at $B(2.0, 2.0, 0)$ m, and a vertical cord at $C(0, 2.0, 0)$ m. A downward load of 350 N acts at $(2.0/2, 0, 0)$ m and a couple moment of 250 $\text{N}\cdot\text{m}$ acts about the $+y$ axis. Use $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the upward roller reaction $A_z$ in N.
> **Hint**
>
> Sum moments about the shifted axis $x'$ along $y = b$ (passing through $B$ and $C$): $W(b/2) + P(b) - A_z(b) = 0$.
>
> **Work**
>
> $W = (160)(9.81) = 1,569.6\text{ N}$. From $\sum M_{x'} = 0$: $A_z = W/2 + P = 1,569.6/2 + 350 = 1,134.8\text{ N}$.
>
> **Answer:** $A_z = 1,134.8$ N

> [!question]- Part 2. Find the vertical cord tension $T_C$ in N.
> **Hint**
>
> Sum moments about the shifted axis $y'$ along $x = a$ (passing through $A$ and $B$): $-P(a/2) - W(a/2) - M_y + T_C(a) = 0$.
>
> **Work**
>
> $T_C = (W + P)/2 + M_y/a = (1,569.6 + 350)/2 + 250/2.0 = 1,084.80\text{ N}$.
>
> **Answer:** $T_C = 1,084.80$ N

> [!question]- Part 3. Find the vertical ball-and-socket reaction $B_z$ (positive upward) in N.
> **Hint**
>
> Use $\sum F_z = 0$: $B_z = W + P - A_z - T_C$. Expect a negative value (downward).
>
> **Work**
>
> $B_z = 1,569.6 + 350 - 1,134.8 - 1,084.80 = -300.00\text{ N}$.
>
> **Answer:** $B_z = -300.00$ N


## Terms

> [!question]- ERBT1. Free-body diagram (FBD)
> An isolated sketch of a body's outline with all supports and contacting bodies removed and replaced by their reactive forces and couple moments, together with all applied loads, weight, axes, and dimensions.

> [!question]- ERBT2. Rigid-body idealization
> The modeling assumption that structural deformations under load are small enough that force lines of action, angles, and moment arms remain unchanged.

> [!question]- ERBT3. Two-force member
> A weightless rigid body subjected to forces at only two points with no applied couple moments; in equilibrium, the two forces must be equal, opposite, and collinear along the straight line joining the two points.

> [!question]- ERBT4. Three-force member
> A rigid body subjected to exactly three non-zero forces with no external couple moments; in equilibrium, the three lines of action must either be concurrent at one point or all parallel.

> [!question]- ERBT5. Smooth pin (or hinge) support in 2D
> A 2D connection that prevents translation in any in-plane direction but allows free rotation, producing 2 unknown orthogonal force components ($F_x, F_y$) and zero couple moment.

> [!question]- ERBT6. Fixed (cantilever) support
> A rigid connection that prevents all translation and rotation, exerting 3 unknowns ($F_x, F_y, M$) in 2D or 6 unknowns ($F_x, F_y, F_z, M_x, M_y, M_z$) in 3D.

> [!question]- ERBT7. Ball-and-socket joint
> A 3D support that prevents translation in all three coordinate directions while allowing free rotation about all axes, producing 3 unknown force components ($F_x, F_y, F_z$).

> [!question]- ERBT8. Statically determinate body
> A properly constrained rigid body whose number of independent support unknowns equals the number of equilibrium equations ($r = 3$ in 2D, $r = 6$ in 3D), allowing all reactions to be solved uniquely by statics alone.

> [!question]- ERBT9. Statically indeterminate (redundant) body
> A body with more support reaction unknowns than independent equilibrium equations ($r > n_{\text{eq}}$); statics alone cannot solve all reactions without deformation compatibility equations.

> [!question]- ERBT10. Improperly constrained body
> A body that has $r \ge n_{\text{eq}}$ reactions but remains unstable because all reactive forces are concurrent (2D), intersect a common axis (3D), or are all parallel.


## Theory check

> [!question]- ERBC1. Why do internal forces between particles inside a rigid body never appear on a whole-body free-body diagram?
> By Newton's Third Law, internal forces occur in equal, opposite, collinear pairs that cancel identically in both $\sum \mathbf{F}$ and $\sum \mathbf{M}_O$.

> [!question]- ERBC2. If $\sum \mathbf{F} = \mathbf{0}$ and $\sum \mathbf{M}_O = \mathbf{0}$ at one point $O$, does moment equilibrium automatically hold about every other point $A$?
> Yes. Because $\sum \mathbf{M}_A = \mathbf{r} \times \mathbf{F}_R + (\mathbf{M}_R)_O = \mathbf{r} \times \mathbf{0} + \mathbf{0} = \mathbf{0}$, moment equilibrium holds everywhere in space.

> [!question]- ERBC3. For an L-shaped or curved two-force link pinned at $B$ and $D$, what is the direction of the force acting at pin $B$?
> It acts along the straight chord joining pins $B$ and $D$, never along the tangent of the bent or curved arm.

> [!question]- ERBC4. What does a negative value for an unknown reaction mean, and what physical warning does it give for a unilateral roller resting on a ledge?
> A negative sign means the reaction acts opposite to the arrow assumed on the FBD (keep the negative sign in later equations). For a one-way roller on a ledge, it warns that the body lifts off the support.

> [!question]- ERBC5. Why can you not use $\sum M_A = 0, \sum M_B = 0, \sum M_C = 0$ as your three 2D equilibrium equations if $A, B, C$ are collinear?
> Any resultant force acting along the straight line through $A, B,$ and $C$ produces zero moment about all three points, so those three equations cannot detect or eliminate it.

> [!question]- ERBC6. Why does cord tension stay constant on both sides of a frictionless pulley?
> Summing moments about the frictionless axle pin gives $T_1 r - T_2 r = 0$, which forces $T_1 = T_2$ regardless of the wrap angle.

> [!question]- ERBC7. When a horizontal shaft is supported by two properly aligned journal bearings, how many unknown reactions do you draw at each bearing?
> Two perpendicular radial force components only (zero couple moments $M_x, M_z$), because the separated pair of bearings already prevents shaft rotation through force couples.

> [!question]- ERBC8. A 3D rod is supported by two ball-and-socket joints ($r = 6$). Why is it still unstable under an offset transverse load?
> All six reaction components intersect the single axis joining the two joints, leaving an unresisted torque about that axis (improper constraint).

> [!question]- ERBC9. When pulling a heavy roller over a brick step, does pulling horizontally at the center require more or less force than pulling horizontally at the top?
> More force. The weight moment arm $x_W$ about the step corner is unchanged, while the pull's lever arm shrinks from $2r - h$ (at the top) to $r - h$ (at the center).
