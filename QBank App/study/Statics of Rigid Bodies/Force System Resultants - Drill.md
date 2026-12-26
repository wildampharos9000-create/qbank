---
type: drill-set
generated: drill_to_md
drill: stat-force-system-resultants
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Force System Resultants"
companion: "[[Force System Resultants - Reviewer]]"
tags:
  - drill
---
# Force System Resultants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Force System Resultants - Reviewer]].

## Formulas from memory

> [!question]- FSR1F1. Scalar moment of a force about a point $O$ (using moment arm $d$ and using $r, \theta$)
> $$M_O = F\,d = F(r\sin\theta)$$ with $M_O$ in $\text{N}\cdot\text{m}$ or $\text{lb}_f\cdot\text{ft}$, $F$ in $\text{N}$ or $\text{lb}_f$, and perpendicular distance $d$ in $\text{m}$ or $\text{ft}$ (CCW positive).

> [!question]- FSR1F2. Varignon's Theorem (Principle of Moments) in 2D scalar form (CCW positive)
> $$M_O = F_y x - F_x y$$ where $(x, y)$ is the point of application relative to $O$ and $F_x, F_y$ are the rectangular force components.

> [!question]- FSR1F3. 3D moment vector about point $O$ expanded in Cartesian components
> $$\mathbf{M}_O = \mathbf{r} \times \mathbf{F} = (r_y F_z - r_z F_y)\mathbf{i} - (r_x F_z - r_z F_x)\mathbf{j} + (r_x F_y - r_y F_x)\mathbf{k}$$ with $\mathbf{r}$ directed from $O$ to any point on the line of action of $\mathbf{F}$.

> [!question]- FSR1F4. Scalar and Cartesian vector moment of a force about a specified axis $a$
> $$M_a = \mathbf{u}_a \cdot (\mathbf{r} \times \mathbf{F}), \qquad \mathbf{M}_a = M_a\,\mathbf{u}_a$$ where $\mathbf{u}_a$ is the dimensionless unit vector along axis $a$ and $\mathbf{r}$ runs from any point on axis $a$ to any point on $\mathbf{F}$.

> [!question]- FSR1F5. Scalar and vector formulas for the moment of a couple
> $$M = F\,d \quad (\text{scalar}), \qquad \mathbf{M} = \mathbf{r} \times \mathbf{F} \quad (\text{vector})$$ where $d$ is the perpendicular spacing between the equal, opposite forces and $\mathbf{r}$ points from $-\mathbf{F}$ to $+\mathbf{F}$.

> [!question]- FSR1F6. Equivalent force-couple system at a reference point $O$
> $$\mathbf{F}_R = \sum \mathbf{F}, \qquad (\mathbf{M}_R)_O = \sum (\mathbf{r} \times \mathbf{F}) + \sum \mathbf{M}$$ where $\sum \mathbf{M}$ includes all free couple moments.

> [!question]- FSR1F7. Magnitude and 2D direction angle of a coplanar resultant force
> $$R = \sqrt{\left(\sum F_x\right)^2 + \left(\sum F_y\right)^2}, \qquad \tan\theta = \frac{\sum F_y}{\sum F_x}$$ adjusting $\theta$ to the proper quadrant from the signs of $\sum F_x$ and $\sum F_y$.

> [!question]- FSR1F8. Perpendicular offset $d$ and horizontal beam $x$-intercept for a single coplanar resultant
> $$d = \frac{|(M_R)_O|}{F_R} \quad (\text{perpendicular distance from } O), \qquad x = \frac{(M_R)_O}{(F_R)_y} \quad (\text{intercept along } x\text{-axis})$$

> [!question]- FSR1F9. Wrench reduction formulas for a general 3D force-couple system
> $$M_\parallel = (\mathbf{M}_R)_O \cdot \mathbf{u}_{F_R}, \qquad \mathbf{M}_\perp = (\mathbf{M}_R)_O - M_\parallel \mathbf{u}_{F_R}, \qquad d = \frac{\|\mathbf{M}_\perp\|}{F_R}$$ where $M_\parallel$ is the collinear wrench couple and $d$ is the perpendicular shift of the line of action.

> [!question]- FSR1F10. Line-load intensity from surface pressure, and general integral formulas for a distributed load resultant and centroid
> $$w(x) = p(x)\,b, \qquad F_R = \int_0^L w(x)\,dx, \qquad \bar{x} = \frac{\int_0^L x\,w(x)\,dx}{F_R}$$ with $w(x)$ in $\text{N/m}$ or $\text{lb}_f/\text{ft}$.

> [!question]- FSR1F11. Resultant $F_R$ and centroid $\bar{x}$ of a triangular distributed load ($w = 0$ at $x = 0$, $w_0$ at $x = L$)
> $$F_R = \frac{1}{2} w_0 L, \qquad \bar{x} = \frac{2}{3} L \quad \left(\frac{1}{3} L \text{ from the tall end}\right)$$

> [!question]- FSR1F12. Resultant $F_R$ and centroid $\bar{x}$ of a trapezoidal load ($w_1$ at $x=0$, $w_2$ at $x=L$) and a parabolic spandrel ($w = w_{\max}(x/L)^2$)
> Trapezoid: $$F_R = \frac{w_1 + w_2}{2} L, \qquad \bar{x} = \frac{L}{3}\left(\frac{w_1 + 2w_2}{w_1 + w_2}\right)$$ Parabolic spandrel: $$F_R = \frac{1}{3} w_{\max} L, \qquad \bar{x} = \frac{3}{4} L$$


## Problems with fresh numbers

### FSR1P1

A force of 250 N acts downward and to the right at 20$^\circ$ from the vertical at the tip of an angle bracket located 0.65 m to the right of pin $O$ and 0.20 m below $O$ (coordinates $(0.65, -0.20)$ m). Take $+x$ right, $+y$ up, and CCW moments positive.

> [!question]- Part 1. Find the rectangular force components $F_x$ and $F_y$ (include sign).
> **Hint**
>
> $F_x = +F\sin\theta$ and $F_y = -F\cos\theta$.
>
> **Work**
>
> $F_x = 250\sin(20^\circ) = 85.51\text{ N}$, $F_y = -250\cos(20^\circ) = -234.92\text{ N}$.
>
> **Answer:** $F_x = 85.51$ N; $F_y = -234.9$ N

> [!question]- Part 2. Using Varignon's Theorem, find the signed moment $M_O$ about pin $O$ (CCW positive).
> **Hint**
>
> $M_O = F_y x - F_x y_{\text{coord}}$ with $y_{\text{coord}} = -y$.
>
> **Work**
>
> $M_O = (-234.92)(0.65) - (85.51)(-0.20) = -135.60\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_O = -135.6$ N*m

### FSR1P2

A bent pipe assembly is hinged along axis $AB$ from $A(0, 0, 0)$ to $B(0.6\text{ m}, 0.6\text{ m}, 0)$. A vertical downward force $\mathbf{F} = \{-350\mathbf{k}\}\text{ N}$ acts along a vertical line passing through $D(0.7\text{ m}, 0, 0)$.

> [!question]- Part 1. Determine the scalar moment $M_{AB}$ of the force about axis $AB$ (directed from $A$ toward $B$).
> **Hint**
>
> Normalize $\mathbf{u}_B = \mathbf{r}_B / r_B$, then evaluate $M_{AB} = \mathbf{u}_B \cdot (\mathbf{r}_D \times \mathbf{F}) = u_{By} d_x F$.
>
> **Work**
>
> $r_B = \sqrt{ 0.6^2 + 0.6^2} = 0.8485\text{ m}$, $u_{By} = 0.6/0.8485 = 0.7071$, so $M_{AB} = (0.7071)(0.7)(350) = 173.24\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_{AB} = 173.24$ N*m

> [!question]- Part 2. Find the $x$ and $y$ components of the Cartesian moment vector $\mathbf{M}_{AB} = M_{AB}\mathbf{u}_B$.
> **Hint**
>
> Multiply the scalar $M_{AB}$ by $u_{Bx}$ and $u_{By}$.
>
> **Work**
>
> $M_{AB,x} = (173.24)(0.7071) = 122.50\text{ N}\cdot\text{m}$, $M_{AB,y} = (173.24)(0.7071) = 122.50\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_{AB,x} = 122.50$ N*m; $M_{AB,y} = 122.50$ N*m

### FSR1P3

A circular disk of radius $r = 10\text{ cm}$ carries a force $F = 460\text{ N}$ through its center $O$ at an unknown angle $\theta$ above the horizontal axis, plus a counterclockwise couple formed by two opposite horizontal forces of $F_c = 30\text{ N}$ at the top and bottom edges $(0, \pm 10\text{ cm})$. The entire loading is replaced by a single $460\text{ N}$ force acting at the right edge $B(10\text{ cm}, 0)$ parallel to the original central force.

> [!question]- Part 1. Find the magnitude of the couple moment $M_c$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> The two couple forces are separated by the disk diameter $d = 2r$ (convert cm to m).
>
> **Work**
>
> $M_c = (30\text{ N})(2 \times 10 / 100\text{ m}) = 6.000\text{ N}\cdot\text{m}$.
>
> **Answer:** $M_c = 6.000$ N*m

> [!question]- Part 2. Determine the angle $\theta$ in degrees.
> **Hint**
>
> Equate moments about $O$: $(F\sin\theta)\,r = F_c (2r)$, so $\sin\theta = 2F_c / F$.
>
> **Work**
>
> $\sin\theta = 2(30)/460 = 0.1304 \implies \theta = \arcsin(0.1304) = 7.49^\circ$.
>
> **Answer:** $\theta = 7.495$ deg

### FSR1P4

An angle bracket pinned at $A(0, 0)$ carries three forces and a counterclockwise free couple $M_c = 60\text{ N}\cdot\text{m}$: $F_1 = 200\text{ N}$ pointing left at $(0, 19\text{ cm})$; $F_2 = 200\text{ N}$ acting downward-left along a 3-4-5 slope (3 left, 4 down) at $(21\text{ cm}, 0)$; and $F_3 = 195\text{ N}$ pointing upward at $(35\text{ cm}, 6\text{ cm})$.

> [!question]- Part 1. Find the resultant force magnitude $F_R$ and its direction angle $\theta$ measured CCW from $+x$.
> **Hint**
>
> Sum $R_x = -F_1 - \frac{3}{5}F_2$ and $R_y = -\frac{4}{5}F_2 + F_3$. Since $R_x < 0$ and $R_y > 0$, $\theta$ is in Quadrant II.
>
> **Work**
>
> $R_x = -320.0\text{ N}$, $R_y = 35.0\text{ N}$, $F_R = \sqrt{(-320.0)^2 + (35.0)^2} = 321.91\text{ N}$, $\theta = 180^\circ - \tan^{-1}(35.0/|-320.0|) = 173.76^\circ$.
>
> **Answer:** $F_R = 321.9$ N; $\theta = 173.8$ deg

> [!question]- Part 2. Determine the equivalent resultant moment $(M_R)_A$ about pin $A$ in $\text{N}\cdot\text{m}$ (CCW positive).
> **Hint**
>
> Convert all cm moment arms to meters before adding $M_c$: $(M_R)_A = F_1(y_1/100) - (\frac{4}{5}F_2)(x_2/100) + F_3(x_3/100) + M_c$.
>
> **Work**
>
> $(M_R)_A = (200)(19/100) - (0.8 \times 200)(21/100) + (195)(35/100) + 60 = 132.65\text{ N}\cdot\text{m}$.
>
> **Answer:** $(M_R)_A = 132.7$ N*m

### FSR1P5

A horizontal beam anchored at $O(0, 0)$ carries a downward force $F_1 = 2.5\text{ kN}$ at $x = 2.50\text{ m}$, a clockwise free couple $M_c = 16\text{ kN}\cdot\text{m}$, and an upward-right force $F_2 = 8.5\text{ kN}$ at a 3-4-5 slope (3 right, 4 up) applied 0.9 m above the beam centerline at $x = 5.0\text{ m}$.

> [!question]- Part 1. Find the magnitude of the equivalent single resultant force $F_R$ in kN.
> **Hint**
>
> $(F_R)_x = \frac{3}{5}F_2$ and $(F_R)_y = -F_1 + \frac{4}{5}F_2$.
>
> **Work**
>
> $(F_R)_x = 5.10\text{ kN}$, $(F_R)_y = 4.30\text{ kN}$, $F_R = \sqrt{ 5.10^2 + 4.30^2} = 6.671\text{ kN}$.
>
> **Answer:** $F_R = 6.671$ kN

> [!question]- Part 2. Find the distance $d$ to the right of $O$ where the resultant line of action crosses the beam centerline.
> **Hint**
>
> Only $(F_R)_y$ produces a moment about $O$ when acting on the $x$-axis: $d = (M_R)_O / (F_R)_y$.
>
> **Work**
>
> $(M_R)_O = -(2.5)(2.50) - 16 - (5.10)(0.9) + (0.8 \times 8.5)(5.0) = 7.16\text{ kN}\cdot\text{m}$; $d = 7.16 / 4.30 = 1.67\text{ m}$.
>
> **Answer:** $d = 1.665$ m

### FSR1P6

A horizontal slab in the $x$-$y$ plane carries four vertical forces: $600\text{ N}$ downward at $(0, 0)$, $500\text{ N}$ downward at $(12\text{ m}, 0)$, $100\text{ N}$ upward at $(5\text{ m}, 3\text{ m})$, and $300\text{ N}$ downward at $(0, 8\text{ m})$.

> [!question]- Part 1. Find the magnitude of the downward resultant force $F_R$ in N.
> **Hint**
>
> Sum downward forces positively and subtract the upward force: $F_R = F_1 + F_2 - F_3 + F_4$.
>
> **Work**
>
> $F_R = 600 + 500 - 100 + 300 = 1,300.0\text{ N}$ downward.
>
> **Answer:** $F_R = 1,300$ N

> [!question]- Part 2. Locate the $(x, y)$ point of application of the single resultant force on the slab.
> **Hint**
>
> Equate moments about the $y$-axis for $x = (F_2 x_2 - F_3 x_3)/F_R$, and about the $x$-axis for $y = (F_4 y_4 - F_3 y_3)/F_R$.
>
> **Work**
>
> $x = [(500)(12) - (100)(5)] / 1,300 = 4.23\text{ m}$; $y = [(300)(8) - (100)(3)] / 1,300 = 1.62\text{ m}$.
>
> **Answer:** $x = 4.231$ m; $y = 1.615$ m

### FSR1P7

A cantilever beam of length $L = 14\text{ ft}$ carries a downward trapezoidal distributed load varying linearly from $w_1 = 100\text{ lb/ft}$ at the fixed wall $A$ ($x = 0$) to $w_2 = 70\text{ lb/ft}$ at the free tip $B$ ($x = 14\text{ ft}$).

> [!question]- Part 1. Determine the magnitude of the equivalent resultant force $F_R$ in lb.
> **Hint**
>
> The resultant equals the area of the trapezoid: $F_R = \frac{1}{2}(w_1 + w_2)L$.
>
> **Work**
>
> $F_R = \frac{1}{2}(100 + 70)(14) = 1,190.0\text{ lb}$.
>
> **Answer:** $F_R = 1,190.0$ lb

> [!question]- Part 2. Find the centroid distance $\bar{x}$ of the resultant force measured from wall $A$.
> **Hint**
>
> Split into rectangle ($F_2 = w_2 L$ at $L/2$) and triangle ($F_1 = \frac{1}{2}(w_1 - w_2)L$ at $L/3$), or use $\bar{x} = \frac{L}{3}\frac{w_1 + 2w_2}{w_1 + w_2}$.
>
> **Work**
>
> $\bar{x} = \frac{ 14 }{3}\left(\frac{ 100 + 2(70) }{ 100 + 70 }\right) = 6.59\text{ ft}$.
>
> **Answer:** $\bar{x} = 6.588$ ft


## Terms

> [!question]- FSR1T1. Moment of a force
> The tendency of a force to rotate a rigid body about a point or axis that does not lie on the force's line of action.

> [!question]- FSR1T2. Moment arm ($d$)
> The shortest (perpendicular) distance from the moment center $O$ to the extended line of action of a force.

> [!question]- FSR1T3. Principle of Transmissibility
> A force acting on a rigid body is a sliding vector: it may be applied at any point along its infinite line of action without changing its external effect or its moment about any point.

> [!question]- FSR1T4. Principle of Moments (Varignon's Theorem)
> The moment of a force about a point equals the sum of the moments of the force's rectangular components about that same point.

> [!question]- FSR1T5. Scalar triple product (in statics)
> The $3\times 3$ determinant $\mathbf{u}_a \cdot (\mathbf{r} \times \mathbf{F})$ that projects a point moment $\mathbf{M}_O$ orthogonally onto a specified axis $a$ defined by unit vector $\mathbf{u}_a$.

> [!question]- FSR1T6. Couple
> Two parallel forces that have the same magnitude, opposite directions, and non-collinear lines of action, producing pure rotation with zero net resultant force.

> [!question]- FSR1T7. Free vector
> A vector (such as a couple moment $\mathbf{M}$) whose external effect on a rigid body does not depend on its point of application, so it may be moved anywhere on the body unchanged.

> [!question]- FSR1T8. Equivalent force-couple system
> A single resultant force $\mathbf{F}_R$ applied at a chosen point $O$ together with a single resultant couple moment $(\mathbf{M}_R)_O$ that produce the exact same external translation, rotation, and support reactions as the original loading.

> [!question]- FSR1T9. Wrench (or screw)
> The simplest equivalent reduction of a general 3D force-couple system: a single resultant force $\mathbf{F}_R$ and a collinear couple moment $\mathbf{M}_\parallel$ acting along the same line of action.

> [!question]- FSR1T10. Line-load intensity $w(x)$
> Force per unit length along a beam (in $\text{N/m}$ or $\text{lb}_f/\text{ft}$), obtained from a surface pressure $p(x)$ over constant beam width $b$ by $w(x) = p(x)\,b$.


## Theory check

> [!question]- FSR1C1. In $\mathbf{M}_O = \mathbf{r} \times \mathbf{F}$, why can $\mathbf{r}$ point from $O$ to any point along the infinite line of action of $\mathbf{F}$ without changing $\mathbf{M}_O$?
> Any two points $A$ and $B$ on the line of action differ by a vector $c\mathbf{F}$ parallel to $\mathbf{F}$. Since $\mathbf{F} \times \mathbf{F} = \mathbf{0}$, $(\mathbf{r}_A + c\mathbf{F}) \times \mathbf{F} = \mathbf{r}_A \times \mathbf{F}$ (Principle of Transmissibility).

> [!question]- FSR1C2. What happens if you put the unnormalized vector $\mathbf{r}_{AB}$ instead of the unit vector $\mathbf{u}_{AB}$ in Row 1 of the scalar triple product for $M_{AB}$?
> The determinant scales linearly with Row 1, so the computed moment is inflated by a factor of the axis length $L_{AB}$ (and has wrong units of $\text{N}\cdot\text{m}^2$ instead of $\text{N}\cdot\text{m}$).

> [!question]- FSR1C3. Under what two geometric conditions does a force produce zero moment about a specified axis $a$?
> When the force is parallel to axis $a$ (Row 1 and Row 3 are parallel) or when its line of action intersects axis $a$ ($\mathbf{r}$ and $\mathbf{F}$ are collinear).

> [!question]- FSR1C4. If $\sum \mathbf{F} = \mathbf{0}$ for a set of coplanar forces but $(\mathbf{M}_R)_O = +50\text{ N}\cdot\text{m}$, can you replace the system by a single resultant force?
> No. Because $F_R = 0$, $d = M_O / F_R$ is undefined; the system is a pure couple with moment $+50\text{ N}\cdot\text{m}$ about every point in the plane, and no single force can replace a couple.

> [!question]- FSR1C5. When moving an equivalent force-couple system from point $O$ to a new point $P$, which quantities stay invariant and which change?
> The resultant force $\mathbf{F}_R = \sum \mathbf{F}$ and all free couple vectors stay invariant, while the resultant moment changes to $(\mathbf{M}_R)_P = (\mathbf{M}_R)_O + \mathbf{r}_{PO} \times \mathbf{F}_R$.

> [!question]- FSR1C6. When does a 3D force-couple system $(\mathbf{F}_R, (\mathbf{M}_R)_O)$ reduce to a single resultant force instead of a wrench?
> If and only if $\mathbf{F}_R$ and $(\mathbf{M}_R)_O$ are mutually perpendicular ($\mathbf{F}_R \cdot (\mathbf{M}_R)_O = 0$, so $M_\parallel = 0$), which always holds for concurrent, coplanar, and parallel force systems.

> [!question]- FSR1C7. When finding where a coplanar resultant crosses a horizontal beam along the $x$-axis, why do you divide $(M_R)_O$ by $(F_R)_y$ instead of total $F_R$?
> Because at the $x$-axis intercept $(d, 0)$, the horizontal component $(F_R)_x$ passes directly through $O$ and creates zero moment; only $(F_R)_y$ creates a moment $(F_R)_y d = (M_R)_O$.

> [!question]- FSR1C8. For the same peak intensity $w_0$ and span $L$, compare a triangular load $w = w_0(x/L)$ and a parabolic spandrel $w = w_0(x/L)^2$: which has the larger resultant force, and whose resultant acts closer to $x = L$?
> The triangular load has the larger resultant ($\frac{1}{2}w_0 L$ vs. $\frac{1}{3}w_0 L$), whereas the parabolic spandrel's resultant acts closer to $x = L$ ($\bar{x} = \frac{3}{4}L$ vs. $\frac{2}{3}L$).
