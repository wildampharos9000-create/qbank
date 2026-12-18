---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Analytic geometry"
subtopic: ["Conic sections", "Circle", "Parabola", "Ellipse", "Hyperbola", "General second-degree equation & rotation"]
board-subject: MESL
status: unread
needs:
  - "[[Analytic Geometry]]"
---

# Conic Sections and General Second-Degree Curves

> [!abstract] Overview
> - **Section 1 (Focus-directrix unification and general second-degree classification):** Eccentricity from cone-cutting angles, polar conic form, discriminant $B^2 - 4AC$, and the $3 \times 3$ determinant test for degenerate loci.
> - **Section 2 (Circles and circular systems):** Shortest and farthest distances from exterior points, tangent segment length, circles determined by points or tangency conditions, radical axes, and orthogonal circles.
> - **Section 3 (Parabolas and structural geometry):** Notation reconciliation ($4a$ vs. $4p$), focal chord harmonic mean, area bounded by the latus rectum, optical reflection, parabolic arches, and suspension bridge cables.
> - **Section 4 (Ellipses and hyperbolas):** Parametric equations, orbital mechanics (apogee and perigee), distance between directrices, conjugate and equilateral hyperbolas, and sign-reversal orientation checks.
> - **Section 5 (Rotation of axes and tangency):** Eliminating the $xy$-term with half-angle identities, finding principal coefficients directly from rotation invariants, and slope-based line-to-conic tangency.
> - **Sections 6 onward:** Seven folded self-checks, the 3-Minute Board-Exam Solving Guide, Formula Sheet (Appendix A), Board Traps (Appendix B), and Source Index (Appendix C).

**Sources.** Mandawe and Capote, *Engineering Mathematics Formulas*, Chapter 5 (Plane Analytic Geometry, pp. 113–142; PDF pp. 68–82); Day 9 Analytic Geometry 2 Lecture Problems (pp. 1–2, Nos. 1–32); Day 9 Analytic Geometry 2 Take-Home Problems (pp. 1–3, Nos. 1–100); Lesson 07 Analytic Geometry slide deck (slides 1–166).

**How to read this pack.** This pack builds directly on the survey in [[Analytic Geometry]] and keeps its exact notation ($(h, k)$ for center or vertex, $a$ for parabola focal distance and ellipse/hyperbola semi-axis, $c$ for focal offset, $M$ for the completed-square right-hand side). Sections 1 through 4 deepen each conic family with board-exam problem structures and engineering applications. Section 5 develops full diagonalization of rotated second-degree equations through rotation invariants. Work through the ten boxed examples in order, test yourself on Section 6, and keep the 3-Minute Solving Guide open when practicing timed sets.

**Assumed background.** Straight-line forms, point-to-line distance, basic conic standard forms, and elementary axis translation from [[Analytic Geometry]]; quadratic discriminants and linear systems from [[Algebra and Equations]]; double-angle and half-angle identities from [[Plane and Spherical Trigonometry]]; see [[General Mathematics Overview]] for the subject map.

---

## 1. Focus-directrix unification and general second-degree classification

Every non-degenerate conic section obeys one geometric law. Instead of treating the circle, parabola, ellipse, and hyperbola as four unrelated curves, define them together by comparing how far a moving point $P$ sits from a fixed point (the **focus** $F$) against how far it sits from a fixed straight line (the **directrix** $D$). That single dimensionless ratio is the **eccentricity** $e$. *(Mandawe & Capote, pp. 113–114)*

![[conics-01-cone-eccentricity-classification.webp|480]]
*Double right circular cone sliced by four cutting planes (left) and the corresponding focus-directrix family $PF / PD = e$ sharing focus $F(0, 0)$ and directrix $x = p$ (right). Data basis: Mandawe & Capote, pp. 113–114.*

### 1.1 Cone-cutting angles and polar conic form

When a plane cuts a double right circular cone of half-vertex angle $\alpha$ (measured from the cone axis to a generator) at an angle $\beta$ measured between the cutting plane and the cone axis, the eccentricity of the resulting intersection curve is:

$$e = \frac{\cos\beta}{\cos\alpha}$$

If the plane is perpendicular to the cone axis ($\beta = 90^\circ$), $\cos\beta = 0$ and $e = 0$ (a **circle**). Tilting the plane so that $\alpha < \beta < 90^\circ$ gives $0 < e < 1$ (an **ellipse**). When the plane becomes parallel to one generator ($\beta = \alpha$), $e = 1$ (a **parabola**). Tilting steeper than a generator ($0 \le \beta < \alpha$) forces the plane to cut both nappes and yields $e > 1$ (a **hyperbola**). *(Mandawe & Capote, pp. 113–114)*

> [!info] Focus-directrix definition and polar conic form
> A **conic section** is the locus of a point $P$ whose distance $PF$ to a fixed focus equals $e$ times its perpendicular distance $PD$ to a fixed directrix ($PF = e \cdot PD$).
>
> Placing the focus at the pole $(0, 0)$ and the directrix at perpendicular distance $p > 0$ from the focus produces one unified polar equation for all non-circular conics:
>
> Formula: $r = \dfrac{ep}{1 \pm e\cos\theta}$ (vertical directrix $x = \pm p$) or $r = \dfrac{ep}{1 \pm e\sin\theta}$ (horizontal directrix $y = \pm p$)
>
> Units: $r$ and $p$ in length; $e$ dimensionless
>
> *(Mandawe & Capote, pp. 114, 143)*

Notice why this polar form is fast on board exams: normalize the denominator so its constant term is $1$, and the coefficient multiplying $\cos\theta$ or $\sin\theta$ immediately gives the eccentricity $e$, while the numerator equals $ep$.

> [!tip] Quick fact
> In the focus-directrix polar equation $r = \dfrac{ep}{1 + e\cos\theta}$, the latus rectum is the chord at $\theta = \pm 90^\circ$, where $\cos\theta = 0$ and $r = ep$. Therefore, the full latus rectum length of any conic is $\text{LR} = 2ep$.

### 1.2 General second-degree equation and degenerate conics

Every conic section in the $xy$-plane satisfies the general second-degree equation introduced in [[Analytic Geometry]]:

$$Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$$

*(Mandawe & Capote, p. 113)*

The **quadratic discriminant** $I_2 = B^2 - 4AC$ identifies the curve type even when the conic is tilted ($B \neq 0$). However, $B^2 - 4AC$ alone cannot tell whether the equation describes a real curve or a **degenerate conic** formed when the cutting plane passes through the apex of the cone (a single point, two intersecting lines, two parallel lines, one repeated line, or no real points at all). To test degeneracy algebraically, form the symmetric $3 \times 3$ matrix of coefficients and evaluate its determinant $\Delta$:

$$\Delta = \begin{vmatrix} A & B/2 & D/2 \\ B/2 & C & E/2 \\ D/2 & E/2 & F \end{vmatrix}$$

When $\Delta \neq 0$, the conic is **non-degenerate** (or imaginary if an elliptic equation leaves a negative right-hand side after completing the square). When $\Delta = 0$, the equation is **degenerate** and factors into lines or reduces to a single point.

| Discriminant ($B^2 - 4AC$) | Non-degenerate locus ($\Delta \neq 0$) | Degenerate locus ($\Delta = 0$) | Example from board sources |
|---|---|---|---|
| $< 0$ with $A = C,\ B = 0$ | Circle ($r^2 > 0$) or empty ($r^2 < 0$) | Point circle ($r^2 = 0$) | $x^2 + y^2 + 4x - 2y + 5 = 0$ *(Day 9 Take-Home, No. 43)* |
| $< 0$ (not a circle) | Ellipse (or empty locus) | Single point | $3x^2 - 2xy + 4y^2 = 0$ |
| $= 0$ | Parabola | Two parallel lines, one coincident line, or empty | $4x^2 - 256 = 0 \implies x = \pm 8$ *(Lesson 07, slide 10)* |
| $> 0$ | Hyperbola | Two intersecting straight lines | $x^2 - y^2 = 0 \implies y = \pm x$ |

*(Mandawe & Capote, pp. 113–114; Lesson 07 Analytic Geometry, slides 2, 8, 10)*

> [!tip] Quick fact
> A quadratic equation with an $xy$-term and one missing squared term (such as $x^2 - 4xy + 3y + 5 = 0$, where $C = 0$) always has $B^2 - 4AC = B^2 > 0$. As long as it does not factor into two lines, it is automatically a **hyperbola**, never a parabola. *(Day 9 Lecture Problems, No. 1)*

> [!example] Worked Example 1. Classifying General Second-Degree Equations and Degenerate Cases
> Classify each equation using $B^2 - 4AC$ and check for degeneracy:
> **(a)** $x^2 - 4xy + 3y + 5 = 0$ *(Day 9 Lecture Problems, No. 1)*
> **(b)** $4x^2 - y^2 + 8x + 4y = 15$ *(Day 9 Lecture Problems, No. 2)*
> **(c)** $4x^2 - 256 = 0$ *(Lesson 07 Analytic Geometry, slide 10)*
> **(d)** Find $k$ so that $x^2 + y^2 + 4x - 2y - k = 0$ represents a point circle. *(Day 9 Take-Home Problems, No. 43)*
>
> **Basis.** Identify $(A, B, C, D, E, F)$, evaluate $B^2 - 4AC$, and check $\Delta$ or complete the square.
>
> **Step 1. Part (a): $x^2 - 4xy + 3y + 5 = 0$.**
> Here $A = 1$, $B = -4$, $C = 0$, $D = 0$, $E = 3$, $F = 5$.
> $$B^2 - 4AC = (-4)^2 - 4(1)(0) = 16 > 0$$
> $$\Delta = \begin{vmatrix} 1 & -2 & 0 \\ -2 & 0 & 3/2 \\ 0 & 3/2 & 5 \end{vmatrix} = 1\left(0 - \frac{9}{4}\right) - (-2)(-10 - 0) = -\frac{9}{4} - 20 = -22.25 \neq 0$$
> Because $B^2 - 4AC > 0$ and $\Delta \neq 0$, the curve is a non-degenerate **hyperbola**.
>
> **Step 2. Part (b): $4x^2 - y^2 + 8x + 4y - 15 = 0$.**
> Here $A = 4$, $B = 0$, $C = -1$, $D = 8$, $E = 4$, $F = -15$.
> $$B^2 - 4AC = 0^2 - 4(4)(-1) = 16 > 0$$
> Completing the square: $4(x + 1)^2 - (y - 2)^2 = 15 + 4 - 4 = 15 \neq 0$. This confirms a non-degenerate **hyperbola**.
>
> **Step 3. Part (c): $4x^2 - 256 = 0$.**
> Here $A = 4$, $B = 0$, $C = 0$, $D = 0$, $E = 0$, $F = -256$, so $B^2 - 4AC = 0$ and $\Delta = 0$.
> Solving directly gives $x^2 = 64 \implies x = \pm 8$, a degenerate parabola consisting of **two parallel vertical lines**.
>
> **Step 4. Part (d): Point circle condition.**
> Complete the square on $x^2 + y^2 + 4x - 2y = k$:
> $$(x + 2)^2 + (y - 1)^2 = k + 4 + 1 = k + 5$$
> A point circle requires $r^2 = 0$, so $k + 5 = 0 \implies k = -5$.
>
> > [!success] Answer
> > **(a)** Hyperbola; **(b)** Hyperbola; **(c)** Degenerate parabola (two parallel lines $x = 8$ and $x = -8$); **(d)** $k = -5$.

> [!example] Worked Example 2. Identifying a Conic from Polar Focus-Directrix Form
> Identify the conic $r = \dfrac{4}{2 + \cos\theta}$, find its eccentricity, directrix distance $p$, and semi-axes $(a, b)$, and convert it to standard rectangular form.
>
> **Basis.** Divide numerator and denominator by $2$ to match $r = \dfrac{ep}{1 + e\cos\theta}$, then substitute $r = \sqrt{x^2 + y^2}$ and $r\cos\theta = x$.
>
> **Step 1. Normalize the polar form.**
> $$r = \frac{4/2}{1 + \frac{1}{2}\cos\theta} = \frac{2}{1 + 0.5\cos\theta}$$
> Reading directly: $e = 0.5 < 1$ (an **ellipse**) and $ep = 2 \implies p = \dfrac{2}{0.5} = 4\text{ units}$ (vertical directrix $x = 4$, focus at origin).
>
> **Step 2. Convert to rectangular coordinates and complete the square.**
> $$2r + r\cos\theta = 4 \implies 2\sqrt{x^2 + y^2} = 4 - x$$
> $$4(x^2 + y^2) = 16 - 8x + x^2 \implies 3x^2 + 8x + 4y^2 = 16$$
> $$3\left(x + \frac{4}{3}\right)^2 + 4y^2 = 16 + \frac{16}{3} = \frac{64}{3}$$
> $$\frac{\left(x + \frac{4}{3}\right)^2}{64/9} + \frac{y^2}{16/3} = 1$$
> Thus $a = \frac{8}{3}\text{ units}$, $b = \frac{4}{\sqrt{3}}\text{ units}$, and $c = \sqrt{\frac{64}{9} - \frac{48}{9}} = \frac{4}{3}\text{ units}$ (checking $e = c/a = 1/2$).
>
> > [!success] Answer
> > Ellipse with $e = \frac{1}{2}$, $p = 4$, $a = \frac{8}{3}$, $b = \frac{4}{\sqrt{3}}$, and standard equation $\dfrac{(x + 4/3)^2}{64/9} + \dfrac{y^2}{16/3} = 1$.

---

## 2. Circles and circular systems

In [[Analytic Geometry]] Section 2.2, we established the center-radius equation $(x - h)^2 + (y - k)^2 = r^2$, the general form $Ax^2 + Ay^2 + Dx + Ey + F = 0$, and the radical-axis method for two tangent circles. Board exams test circles further through external-point distances, tangent-segment lengths, circles fitted to geometric constraints, and circle-to-circle orthogonality. *(Mandawe & Capote, pp. 115–118; Day 9 Lecture Problems, Nos. 3–10)*

![[conics-02-circle-tangent-distance.webp|480]]
*Geometry of an exterior point $P_1(12, 2)$ relative to the circle $(x + 3)^2 + (y - 8)^2 = 49$, illustrating the shortest distance $d_{\min} = d - r$, farthest distance $d_{\max} = d + r$, and tangent segment $L_t = \sqrt{d^2 - r^2}$. Data basis: Day 9 Lecture Problems, No. 4.*

### 2.1 Exterior-point distances and tangent segment length

Let a circle have center $C(h, k)$ and radius $r$, and let $P_1(x_1, y_1)$ be a point outside the circle at distance $d = \sqrt{(x_1 - h)^2 + (y_1 - k)^2} > r$ from the center. Because the straight line through $C$ and $P_1$ cuts the circle perpendicularly at two opposite points $N$ and $M$, those two intersections give the extreme distances from $P_1$ to the circumference:

$$d_{\min} = d - r, \qquad d_{\max} = d + r$$

If $P_1$ lies inside the circle ($d < r$), the shortest distance to the circumference is $r - d$, while the farthest distance remains $r + d$. *(Day 9 Lecture Problems, No. 4; Day 9 Take-Home Problems, No. 12)*

Now draw a tangent line from $P_1$ touching the circle at point $T$. Because the radius $CT$ is perpendicular to the tangent $P_1 T$, triangle $CTP_1$ is a right triangle with hypotenuse $CP_1 = d$ and leg $CT = r$. By the Pythagorean theorem, the length of the tangent segment is $L_t = \sqrt{d^2 - r^2}$. Expanding $d^2 - r^2$ produces a direct substitution formula from the normalized general equation $x^2 + y^2 + Dx + Ey + F = 0$:

> [!info] Length of tangent from an exterior point
> The **length of tangent** $L_t$ from an external point $P_1(x_1, y_1)$ to the circle $x^2 + y^2 + Dx + Ey + F = 0$ (normalized so $A = C = 1$) is the distance from $P_1$ to either point of tangency.
>
> Formula: $L_t = \sqrt{d^2 - r^2} = \sqrt{x_1^2 + y_1^2 + Dx_1 + Ey_1 + F}$
>
> Units: length
>
> *(Mandawe & Capote, pp. 115–117; Day 9 Lecture Problems, No. 5)*

The expression inside the radical, $P_1$'s **power with respect to the circle**, also classifies where $P_1$ sits: positive means outside the circle, zero means on the circle, and negative means inside the circle.

> [!tip] Quick fact
> Before plugging $(x_1, y_1)$ into $L_t = \sqrt{x_1^2 + y_1^2 + Dx_1 + Ey_1 + F}$, always divide the circle equation by $A$ so the coefficients of $x^2$ and $y^2$ are both **1**. Leaving $A \neq 1$ scales the radicand by $A$ and produces a wrong length.

> [!example] Worked Example 3. Extreme Distances and Tangent Length to a Circle
> **(a)** Find the shortest distance, farthest distance, and length of tangent from $P_1(12, 2)$ to the circle $x^2 + y^2 + 6x - 16y + 24 = 0$. *(Day 9 Lecture Problems, No. 4)*
> **(b)** Find the shortest distance and length of tangent from $A(3, 8)$ to the circle $x^2 + y^2 + 4x - 6y = 12$. *(Day 9 Take-Home Problems, No. 12)*
>
> **Basis.** Complete the square to extract $(h, k)$ and $r$, compute center separation $d$, then apply $d \pm r$ and $\sqrt{d^2 - r^2}$.[^tangent-lec5-typo]
>
> **Step 1. Part (a): Center, radius, and separation $d$.**
> $$(x + 3)^2 + (y - 8)^2 = -24 + 9 + 64 = 49 \implies C(-3, 8),\ r = 7\text{ units}$$
> $$d = \sqrt{(12 - (-3))^2 + (2 - 8)^2} = \sqrt{15^2 + (-6)^2} = \sqrt{225 + 36} = \sqrt{261} \approx 16.1555\text{ units}$$
>
> **Step 2. Part (a): Extreme distances and tangent length.**
> $$d_{\min} = 16.1555 - 7 = 9.156\text{ units}$$
> $$d_{\max} = 16.1555 + 7 = 23.156\text{ units}$$
> $$L_t = \sqrt{d^2 - r^2} = \sqrt{261 - 49} = \sqrt{212} \approx 14.560\text{ units}$$
> *(Quick check by direct substitution: $\sqrt{12^2 + 2^2 + 6(12) - 16(2) + 24} = \sqrt{144 + 4 + 72 - 32 + 24} = \sqrt{212}$.)*
>
> **Step 3. Part (b): Center, radius, and shortest distance.**
> $$(x + 2)^2 + (y - 3)^2 = 12 + 4 + 9 = 25 \implies C(-2, 3),\ r = 5\text{ units}$$
> $$d = \sqrt{(3 - (-2))^2 + (8 - 3)^2} = \sqrt{25 + 25} = \sqrt{50} \approx 7.0711\text{ units}$$
> $$d_{\min} = 7.0711 - 5 = 2.071 \approx 2.1\text{ units}$$
> $$L_t = \sqrt{50 - 25} = 5.00\text{ units}$$
>
> > [!success] Answer
> > **(a)** $d_{\min} \approx 9.156$, $d_{\max} \approx 23.156$, $L_t \approx 14.560\text{ units}$; **(b)** $d_{\min} \approx 2.1\text{ units}$, $L_t = 5.00\text{ units}$.

### 2.2 Circles defined by geometric conditions and circle systems

Three independent scalar conditions determine a unique circle because $(x - h)^2 + (y - k)^2 = r^2$ (or $x^2 + y^2 + Dx + Ey + F = 0$) has three unknowns:

- Given three non-collinear points, substitute each $(x_i, y_i)$ into $x^2 + y^2 + Dx + Ey + F = 0$ to obtain a $3 \times 3$ linear system in $(D, E, F)$. When the three points form a right triangle (such as $(0, 0)$, $(0, 4)$, and $(-4, 0)$), skip the linear system: the hypotenuse is a diameter, so the center is the hypotenuse midpoint and the radius is half the hypotenuse. *(Day 9 Lecture Problems, No. 6; Day 9 Take-Home Problems, No. 5)*
- For tangency to a coordinate axis, a circle tangent to the $x$-axis at $(h, 0)$ has $r = |k|$, while a circle tangent to the $y$-axis at $(0, k)$ has $r = |h|$. *(Day 9 Lecture Problems, No. 8; Day 9 Take-Home Problems, Nos. 29, 47)*
- For tangency to a general line $Ax + By + C = 0$, equate the radius $r$ to the perpendicular point-to-line distance $\dfrac{|Ah + Bk + C|}{\sqrt{A^2 + B^2}}$. *(Day 9 Take-Home Problems, Nos. 3, 18, 22)*
- Two circles with radii $r_1, r_2$ and center separation $d$ are **orthogonal** (intersecting at $90^\circ$) if and only if their radii at the intersection point are perpendicular, giving $d^2 = r_1^2 + r_2^2$ (or $D_1 D_2 + E_1 E_2 = 2(F_1 + F_2)$ in normalized general form).
- Subtracting two normalized circle equations $C_1 - C_2 = 0$ yields the **radical axis** $(D_1 - D_2)x + (E_1 - E_2)y + (F_1 - F_2) = 0$, the locus of points with equal tangent lengths to both circles, which is always perpendicular to the line of centers. *(Mandawe & Capote, p. 117)*

> [!tip] Quick fact
> For an equilateral triangle of median (altitude) length $m$, the centroid divides each median in a $2:1$ ratio from vertex to base. Therefore, the circumcircle radius is $R = \frac{2}{3}m$ and the incircle radius is $r = \frac{1}{3}m$. If $m = 3a$ and the center is at the origin, the circumcircle is $x^2 + y^2 = (2a)^2 = 4a^2$. *(Day 9 Lecture Problems, No. 10)*

> [!example] Worked Example 4. Circle Through Three Points and Circle Tangent to a Line
> **(a)** Find the general equation of the circle passing through $(-3, 6)$, $(-5, 2)$, and $(3, -6)$. *(Day 9 Take-Home Problems, No. 5)*
> **(b)** Find the equation of the circle whose center lies on the line $3x - 2y - 22 = 0$ and which is tangent to the $y$-axis at $(0, 1)$. *(Day 9 Take-Home Problems, No. 29)*
>
> **Basis.** Substitute the three points into $x^2 + y^2 + Dx + Ey + F = 0$ for (a); use tangency at $(0, 1)$ to fix $k$ and $r = |h|$ for (b).
>
> **Step 1. Part (a): Form the $3 \times 3$ linear system in $(D, E, F)$.**
> At $(-3, 6)$: $(-3)^2 + 6^2 - 3D + 6E + F = 0 \implies -3D + 6E + F = -45$ (Eq. 1)
> At $(-5, 2)$: $(-5)^2 + 2^2 - 5D + 2E + F = 0 \implies -5D + 2E + F = -29$ (Eq. 2)
> At $(3, -6)$: $3^2 + (-6)^2 + 3D - 6E + F = 0 \implies 3D - 6E + F = -45$ (Eq. 3)
>
> **Step 2. Part (a): Solve by elimination.**
> Add Eq. 1 and Eq. 3: $2F = -90 \implies F = -45$.
> Substitute $F = -45$ into Eq. 1: $-3D + 6E = 0 \implies D = 2E$.
> Substitute $F = -45$ and $D = 2E$ into Eq. 2: $-5(2E) + 2E - 45 = -29 \implies -8E = 16 \implies E = -2$, so $D = -4$.
> The circle equation is $x^2 + y^2 - 4x - 2y - 45 = 0$ (center $(2, 1)$, radius $\sqrt{50}$).
>
> **Step 3. Part (b): Fix the center $(h, k)$ and radius $r$.**
> Tangency to the $y$-axis at $(0, 1)$ requires the radius to lie horizontally along $y = 1$, so $k = 1$ and $r = |h|$.
> Substitute $(h, 1)$ into the center-line equation $3h - 2k - 22 = 0$:
> $$3h - 2(1) - 22 = 0 \implies 3h = 24 \implies h = 8,\quad r = 8$$
> Expand $(x - 8)^2 + (y - 1)^2 = 8^2$:
> $$x^2 - 16x + 64 + y^2 - 2y + 1 = 64 \implies x^2 + y^2 - 16x - 2y + 1 = 0$$
>
> > [!success] Answer
> > **(a)** $x^2 + y^2 - 4x - 2y - 45 = 0$; **(b)** $x^2 + y^2 - 16x - 2y + 1 = 0$.

---

## 3. Parabolas and structural geometry

A parabola is the transition curve at $e = 1$: every point on it sits equally far from the focus $F$ and the directrix. In [[Analytic Geometry]] Section 2.3, we established the four standard forms $(x - h)^2 = 4a(y - k)$ and $(y - k)^2 = 4a(x - h)$ using Mandawe & Capote's focal-distance symbol $a$. Board-exam problem sets also use $p$ in place of $a$ (writing $x^2 = 4py$ or $y^2 = 4px$) and test focal-chord geometry, enclosed areas, optical reflectors, parabolic arches, and suspension cables. *(Mandawe & Capote, pp. 124–129; Day 9 Lecture Problems, Nos. 19–27)*

![[conics-03-parabola-arch-cable.webp|480]]
*Parabolic arch bridge clearance over a 16 m wide, 10 m tall cylindrical tank (left) and focal chord segments $r_1, r_2$ with the optical reflection property of $y^2 = 4ax$ (right). Data basis: Day 9 Lecture Problems, Nos. 24–25.*

### 3.1 Notation reconciliation and parabolic area

Always isolate the **squared variable with coefficient $1$** before reading the latus rectum. When a board question writes $y = 4px^2$, it is NOT in standard form $(x - h)^2 = 4a(y - k)$; dividing by $4p$ gives $x^2 = \frac{1}{4p}y$, so the latus rectum is $\text{LR} = \frac{1}{4p}$, not $4p$. *(Lesson 07 Analytic Geometry, slide 26)*

> [!info] Focal chord harmonic mean property
> A **focal chord** is any line segment through the focus with both endpoints on the parabola; the focus splits it into two segments of lengths $r_1$ and $r_2$.
>
> Because $r_1 = a + x_1$ and $r_2 = a + x_2$ on $y^2 = 4ax$ with $x_1 x_2 = a^2$ for any chord through $(a, 0)$, the reciprocals satisfy $\dfrac{1}{r_1} + \dfrac{1}{r_2} = \dfrac{1}{a}$. Rearranging gives the **harmonic mean** of the two segments:
>
> Formula: $\text{HM} = \dfrac{2r_1 r_2}{r_1 + r_2} = 2a = \dfrac{\text{LR}}{2}$ (the semi-latus rectum)
>
> Units: length
>
> *(Day 9 Lecture Problems, No. 24)*

For any parabolic segment bounded by a chord perpendicular to the axis of symmetry, Archimedes proved that the enclosed area is **two-thirds** of the enclosing rectangle of base $b$ (the chord length) and height $h$ (vertex-to-chord distance):

$$A_{\text{parabolic segment}} = \frac{2}{3}bh$$

When the bounding chord is the **latus rectum** itself, $b = \text{LR} = 4a$ and $h = a$, so the area enclosed between a parabola and its latus rectum is:

$$A_{\text{LR}} = \frac{2}{3}(4a)(a) = \frac{8}{3}a^2$$

*(Day 9 Take-Home Problems, No. 23)*

> [!tip] Quick fact
> For a vertical parabola written as a quadratic function $y = Ax^2 + Bx + C$, the axis of symmetry is $x = -\dfrac{B}{2A}$, the curve opens upward if $A > 0$ and downward if $A < 0$, and the latus rectum length is $\text{LR} = \dfrac{1}{|A|}$. *(Day 9 Take-Home Problems, Nos. 33–34)*

> [!example] Worked Example 5. Parabola from Focus and Directrix, Focal Chord, and Enclosed Area
> **(a)** Find the general equation of the parabola with focus $F(4, 2)$ and directrix $y = -4$. *(Day 9 Lecture Problems, No. 23)*
> **(b)** Find the harmonic mean of the segments of a focal chord of the parabola $y^2 = 16ax$. *(Day 9 Lecture Problems, No. 24)*
> **(c)** Compute the area enclosed by the parabola $y^2 = 8x$ and its latus rectum. *(Day 9 Take-Home Problems, No. 23)*
>
> **Basis.** Place the vertex midway between focus and directrix for (a); read the semi-latus rectum for (b); apply $A = \frac{2}{3}bh = \frac{8}{3}a^2$ for (c).
>
> **Step 1. Part (a): Locate vertex and focal distance.**
> The directrix $y = -4$ is horizontal and lies below the focus $F(4, 2)$, so the parabola opens upward with axis $x = 4$.
> $$h = 4, \qquad k = \frac{2 + (-4)}{2} = -1, \qquad a = 2 - (-1) = 3\text{ units}$$
> Substitute into $(x - h)^2 = 4a(y - k)$:
> $$(x - 4)^2 = 12(y + 1) \implies x^2 - 8x + 16 = 12y + 12 \implies x^2 - 8x - 12y + 4 = 0$$
>
> **Step 2. Part (b): Harmonic mean of focal chord segments.**
> Comparing $y^2 = 16ax$ with standard form $y^2 = 4px$ gives $\text{LR} = 4p = 16a$, so the focal distance is $p = 4a$.
> $$\text{HM} = \frac{\text{LR}}{2} = 2p = 2(4a) = 8a$$
>
> **Step 3. Part (c): Area enclosed by $y^2 = 8x$ and its latus rectum.**
> Here $4a = 8 \implies a = 2\text{ units}$ and $\text{LR} = 8\text{ units}$.
> $$A = \frac{2}{3}(\text{LR})(a) = \frac{2}{3}(8)(2) = \frac{32}{3}\text{ sq. units}$$
> *(Integral check: $2\int_0^2 \sqrt{8x}\,dx = 2\sqrt{8}\left[\frac{2}{3}x^{3/2}\right]_0^2 = \frac{32}{3}\text{ sq. units}$.)*
>
> > [!success] Answer
> > **(a)** $x^2 - 8x - 12y + 4 = 0$; **(b)** $8a$; **(c)** $\dfrac{32}{3}\text{ sq. units}$.

### 3.2 Engineering applications of the parabola

Three engineering setups account for almost all word problems on parabolas in the MESL exam:

1. **Parabolic arch bridges:** Place the origin either at the vertex $(0, 0)$ (equation $x^2 = -4ay$) or at ground midpoint $(0, 0)$ with vertex at $(0, H)$ (equation $x^2 = -4a(y - H)$). Substitute one base abutment $(\pm L/2, 0)$ to solve for $4a = \frac{L^2}{4H}$, then evaluate $y$ at any horizontal offset $x$. *(Day 9 Lecture Problems, No. 25; Day 9 Take-Home Problems, Nos. 30, 76)*
2. **Uniformly loaded suspension bridge cables:** A cable carrying a uniform load per horizontal foot (a bridge deck) hangs in a parabola, unlike a cable carrying only its own weight (which hangs in a catenary; see [[Analytic Geometry]] Appendix B). Place the vertex at the lowest cable point $(0, y_0)$ and solve $(x)^2 = 4a(y - y_0)$ using a tower top $(L/2, H_{\text{tower}})$. That yields the fast scaling ratio:
   $$\frac{y - y_0}{H_{\text{tower}} - y_0} = \left(\frac{x}{L/2}\right)^2$$
   *(Day 9 Lecture Problems, Nos. 26–27; Day 9 Take-Home Problems, Nos. 1, 59)*
3. **Parabolic reflectors (headlights, solar troughs, satellite dishes):** Every ray emitted from the focus reflects off the parabolic surface parallel to the axis of symmetry, and every incoming axial ray converges to the focus. With vertex at $(0, 0)$ and focus at $(a, 0)$, a circular rim of diameter $D$ (radius $y = D/2$) gives reflector depth $x = \dfrac{(D/2)^2}{4a} = \dfrac{D^2}{16a}$. *(Day 9 Take-Home Problems, No. 98)*

> [!example] Worked Example 6. Parabolic Arch Clearance, Suspension Cable, and Headlight Reflector
> **(a)** A truck hauling a cylindrical tank ($16\text{ m}$ diameter, sides vertical, top $10\text{ m}$ above ground) passes under a parabolic arch bridge with a $24\text{ m}$ base span and $20\text{ m}$ maximum height. Find the smallest clearance above the top of the tank. *(Day 9 Lecture Problems, No. 25; Day 9 Take-Home Problems, No. 30)*
> **(b)** A $300\text{ ft}$ suspension bridge has towers $60\text{ ft}$ high and a parabolic cable that sits $20\text{ ft}$ above the roadbed at mid-span. Find the cable height above the roadbed at $50\text{ ft}$ from the center. *(Day 9 Lecture Problems, No. 27)*
> **(c)** An automobile headlight reflector has a parabolic cross-section with the bulb placed at the focus $18\text{ mm}$ from the vertex and an opening diameter of $300\text{ mm}$. Find the depth of the reflector. *(Day 9 Take-Home Problems, No. 98)*
>
> **Basis.** Place the axis of symmetry on the $y$-axis (or $x$-axis for the reflector) and solve for the parabola parameter from the boundary dimensions.
>
> **Step 1. Part (a): Arch height at $x = 8\text{ m}$ and clearance.**
> With ground midpoint at $(0, 0)$ and vertex at $(0, 20)$, the arch equation is $x^2 = -4a(y - 20)$.
> Passing through the right abutment $(12, 0)$:
> $$12^2 = -4a(0 - 20) \implies 4a = \frac{144}{20} = 7.2\text{ m}$$
> At the tank's outer edge $x = 16/2 = 8\text{ m}$:
> $$8^2 = -7.2(y - 20) \implies y = 20 - \frac{64}{7.2} = 20 - \frac{80}{9} = \frac{100}{9} \approx 11.111\text{ m}$$
> $$\text{Clearance} = 11.111\text{ m} - 10\text{ m} = 1.111\text{ m}$$
>
> **Step 2. Part (b): Suspension cable height at $x = 50\text{ ft}$.**
> Here $L/2 = 150\text{ ft}$, $y_0 = 20\text{ ft}$, and $H_{\text{tower}} - y_0 = 60 - 20 = 40\text{ ft}$.
> $$y = 20 + 40\left(\frac{50}{150}\right)^2 = 20 + 40\left(\frac{1}{9}\right) = 20 + 4.444 = 24.44\text{ ft}$$
>
> **Step 3. Part (c): Headlight reflector depth.**
> With $a = 18\text{ mm}$ and rim radius $y = 300/2 = 150\text{ mm}$ in $y^2 = 4ax$:
> $$150^2 = 4(18)x \implies x = \frac{22{,}500}{72} = 312.5\text{ mm}$$
>
> > [!success] Answer
> > **(a)** $1.11\text{ m}$; **(b)** $24.44\text{ ft}$; **(c)** $312.5\text{ mm}$.

---

## 4. Ellipses and hyperbolas

Ellipses ($0 < e < 1$) and hyperbolas ($e > 1$) share a center $(h, k)$, two vertices, two foci, and two directrices. Building on [[Analytic Geometry]] Section 3, this section focuses on parametric forms, orbital mechanics, directrix separation, conjugate hyperbola pairs, and orientation traps when reducing general equations. *(Mandawe & Capote, pp. 118–123, 130–136)*

![[conics-04-central-conics-orbit-asymptotes.webp|480]]
*Elliptical satellite orbit around Earth at one focus showing perigee $r_{\min} = a - c$ and apogee $r_{\max} = a + c$ (left), and the vertical hyperbola $(y + 3)^2/9 - (x - 2)^2/16 = 1$ with its central rectangle, asymptotes, foci, and directrices (right). Data basis: Day 9 Lecture Problems, No. 15; Day 9 Take-Home Problems, Nos. 25, 52, 84.*

### 4.1 Ellipses and orbital mechanics

An ellipse centered at $(h, k)$ with horizontal semi-major axis $a$ and semi-minor axis $b$ has the standard parametric form:

$$x = h + a\cos t, \qquad y = k + b\sin t$$

Eliminating the parameter $t$ via $\cos^2 t + \sin^2 t = 1$ immediately recovers $\dfrac{(x - h)^2}{a^2} + \dfrac{(y - k)^2}{b^2} = 1$. Swapping $\sin t$ and $\cos t$ (for instance $x = 8\sin t,\ y = 6\cos t$) traces the exact same ellipse $\dfrac{x^2}{64} + \dfrac{y^2}{36} = 1$ (or $36x^2 + 64y^2 = 2304$) in the clockwise direction. *(Day 9 Lecture Problems, No. 9)*

Two board-exam relationships for ellipses deserve special attention:

- Because each directrix lies at distance $d = \dfrac{a}{e} = \dfrac{a^2}{c}$ from the center on opposite sides, the total **distance between the two directrices** is $2d = \dfrac{2a}{e} = \dfrac{2a^2}{c}$. *(Day 9 Take-Home Problems, No. 97)*
- In **orbital mechanics**, Kepler's first law places the central body (Earth or Sun) at **one focus** rather than at the center of the ellipse. Letting $r_{\max} = a + c$ be the farthest distance from the focus (apogee or aphelion) and $r_{\min} = a - c$ be the closest distance (perigee or perihelion):

$$a = \frac{r_{\max} + r_{\min}}{2}, \qquad c = \frac{r_{\max} - r_{\min}}{2}, \qquad e = \frac{c}{a} = \frac{r_{\max} - r_{\min}}{r_{\max} + r_{\min}}$$

When a problem states altitudes $h_{\text{apogee}}$ and $h_{\text{perigee}}$ above Earth's surface together with Earth's radius $R_E$, add $R_E$ to both altitudes first so that distances are measured from Earth's center: $r_{\max} = R_E + h_{\text{apogee}}$ and $r_{\min} = R_E + h_{\text{perigee}}$. *(Day 9 Lecture Problems, No. 15; Day 9 Take-Home Problems, Nos. 89, 95)*

> [!tip] Quick fact
> When an ellipse gives eccentricity $e$ and semi-minor axis $b$ instead of $a$, use $b = a\sqrt{1 - e^2}$ to recover $a = \dfrac{b}{\sqrt{1 - e^2}}$ directly. For $e = 0.6$, $\sqrt{1 - 0.6^2} = 0.8$ (a 3-4-5 right triangle), so $a = b/0.8$ and $c = 0.6a$. *(Day 9 Lecture Problems, No. 15)*

> [!example] Worked Example 7. Elliptical Satellite Orbits and Directrix Separation
> **(a)** A satellite orbits Earth in an elliptical path of eccentricity $e = 0.6$ and semi-minor axis $b = 12{,}000\text{ miles}$, with Earth's center at one focus. Find the satellite's maximum distance from Earth's center. *(Day 9 Lecture Problems, No. 15)*
> **(b)** An Earth satellite has an apogee altitude of $2{,}450\text{ miles}$ and a perigee altitude of $410\text{ miles}$ above Earth's surface. Taking Earth's radius as $R_E = 4{,}000\text{ miles}$, find the orbital eccentricity.[^earth-radius-typo] *(Day 9 Take-Home Problems, No. 95)*
> **(c)** An ellipse has eccentricity $e = 1/3$ and distance between foci $2c = 4\text{ units}$. Find the distance between its two directrices. *(Day 9 Take-Home Problems, No. 97)*
>
> **Basis.** Use $b = a\sqrt{1 - e^2}$ for (a), $r = R_E + h$ for (b), and $2d = 2a/e$ for (c).
>
> **Step 1. Part (a): Compute $a$, $c$, and $r_{\max}$.**
> $$a = \frac{b}{\sqrt{1 - e^2}} = \frac{12{,}000\text{ mi}}{\sqrt{1 - 0.6^2}} = \frac{12{,}000\text{ mi}}{0.8} = 15{,}000\text{ mi}$$
> $$c = ea = (0.6)(15{,}000\text{ mi}) = 9{,}000\text{ mi}$$
> $$r_{\max} = a + c = 15{,}000\text{ mi} + 9{,}000\text{ mi} = 24{,}000\text{ mi}$$
>
> **Step 2. Part (b): Convert altitudes to focal radii and compute $e$.**
> $$r_{\max} = 4{,}000\text{ mi} + 2{,}450\text{ mi} = 6{,}450\text{ mi}$$
> $$r_{\min} = 4{,}000\text{ mi} + 410\text{ mi} = 4{,}410\text{ mi}$$
> $$e = \frac{r_{\max} - r_{\min}}{r_{\max} + r_{\min}} = \frac{6{,}450 - 4{,}410}{6{,}450 + 4{,}410} = \frac{2{,}040}{10{,}860} \approx 0.188$$
>
> **Step 3. Part (c): Distance between directrices.**
> From $2c = 4$, $c = 2\text{ units}$, so $a = \dfrac{c}{e} = \dfrac{2}{1/3} = 6\text{ units}$.
> $$2d = \frac{2a}{e} = \frac{2(6\text{ units})}{1/3} = 36\text{ units}$$
>
> > [!success] Answer
> > **(a)** $24{,}000\text{ miles}$; **(b)** $e \approx 0.188$ (for $R_E = 4{,}000\text{ mi}$); **(c)** $36\text{ units}$.

### 4.2 Hyperbolas and conjugate pairs

In a hyperbola, the **transverse axis** ($2a$) connects the two vertices and sits along the variable whose squared term is **positive** after the right-hand side is normalized to $+1$; the **conjugate axis** ($2b$) sits perpendicular to it. Because $c = \sqrt{a^2 + b^2}$, the foci always lie outside the vertices ($c > a$), and the directrices always lie inside the vertices ($d = a/e = a^2/c < a$). *(Mandawe & Capote, pp. 130–136)*

> [!info] Conjugate and equilateral hyperbolas
> Two hyperbolas are **conjugate** when the transverse axis of one is the conjugate axis of the other: $\dfrac{(x - h)^2}{a^2} - \dfrac{(y - k)^2}{b^2} = 1$ and $\dfrac{(y - k)^2}{b^2} - \dfrac{(x - h)^2}{a^2} = 1$. They share the same center, the same central rectangle, and the same asymptotes, and their eccentricities $e_1, e_2$ satisfy:
>
> Formula: $\dfrac{1}{e_1^2} + \dfrac{1}{e_2^2} = 1$
>
> An **equilateral (rectangular) hyperbola** has $a = b$. Its asymptotes are perpendicular (slopes $\pm 1$), and its eccentricity is always $e = \dfrac{\sqrt{a^2 + a^2}}{a} = \sqrt{2} \approx 1.414$.
>
> *(Mandawe & Capote, p. 132; Day 9 Take-Home Problems, No. 69; Lesson 07 Analytic Geometry, slide 107)*

To locate a **directrix distance from the origin** (or from a coordinate axis), first locate the center $(h, k)$, then add or subtract $d = a/e$ along the transverse-axis coordinate:
- Horizontal transverse axis: directrices are vertical lines $x = h \pm d$.
- Vertical transverse axis: directrices are horizontal lines $y = k \pm d$.

> [!example] Worked Example 8. Vertical Hyperbola Parameters, Directrix Distance, and Latus Rectum
> **(a)** For the hyperbola $16y^2 - 9x^2 + 36x + 96y - 36 = 0$, find the center, vertices, foci, asymptotes, and the distance of the lower directrix from the origin. *(Day 9 Take-Home Problems, Nos. 25, 52, 80, 84)*
> **(b)** Determine the length of the latus rectum of the hyperbola $9x^2 - 4y^2 + 90x + 189 = 0$. *(Day 9 Lecture Problems, No. 16)*
>
> **Basis.** Complete the square cleanly to normalize the right-hand side to $+1$, then read $(h, k)$, orientation, $a$, and $b$.[^hyperbola-th26-typo]
>
> **Step 1. Part (a): Complete the square.**
> $$16(y^2 + 6y + 9) - 9(x^2 - 4x + 4) = 36 + 144 - 36 = 144$$
> $$\frac{(y + 3)^2}{9} - \frac{(x - 2)^2}{16} = 1$$
> Center is $C(2, -3)$. Because the positive term is $(y + 3)^2$, the transverse axis is **vertical**, with $a = \sqrt{9} = 3$ and $b = \sqrt{16} = 4$.
>
> **Step 2. Part (a): Vertices, foci, asymptotes, and lower directrix.**
> $$c = \sqrt{a^2 + b^2} = \sqrt{3^2 + 4^2} = 5, \qquad e = \frac{c}{a} = \frac{5}{3}$$
> Vertices: $(2, -3 \pm 3) \implies (2, 0)$ and $(2, -6)$.
> Foci: $(2, -3 \pm 5) \implies (2, 2)$ and $(2, -8)$.
> Asymptotes: $y + 3 = \pm\dfrac{a}{b}(x - 2) = \pm\dfrac{3}{4}(x - 2)$.
> Directrix offset from center: $d = \dfrac{a}{e} = \dfrac{3}{5/3} = \dfrac{9}{5} = 1.8\text{ units}$.
> Lower directrix: $y = k - d = -3 - \dfrac{9}{5} = -\dfrac{24}{5} = -4.8$, which sits at a perpendicular distance of $\dfrac{24}{5}\text{ units}$ from the origin.
>
> **Step 3. Part (b): Latus rectum of $9x^2 - 4y^2 + 90x + 189 = 0$.**
> $$9(x^2 + 10x + 25) - 4y^2 = -189 + 225 = 36$$
> $$\frac{(x + 5)^2}{4} - \frac{y^2}{9} = 1$$
> Here $a = \sqrt{4} = 2$ and $b = \sqrt{9} = 3$ (notice $a < b$), so:
> $$\text{LR} = \frac{2b^2}{a} = \frac{2(9)}{2} = 9\text{ units}$$
>
> > [!success] Answer
> > **(a)** $C(2, -3)$, vertices $(2, 0)$ and $(2, -6)$, foci $(2, 2)$ and $(2, -8)$, asymptotes $y + 3 = \pm\frac{3}{4}(x - 2)$, lower directrix distance $\dfrac{24}{5}\text{ units}$; **(b)** $\text{LR} = 9\text{ units}$.

---

## 5. Rotation of axes and tangency

When the general second-degree equation $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ contains a cross-term ($B \neq 0$), the conic's symmetry axes are tilted relative to the $x$- and $y$-axes. Rotating the coordinate axes counterclockwise by an acute angle $\theta$ aligns the new $(x', y')$ axes with the conic's **principal axes** and eliminates the $x'y'$-term. *(Mandawe & Capote, pp. 141–142)*

![[conics-05-rotated-conic-principal-axes.webp|480]]
*Principal-axis rotation eliminating the cross-term: (a) $5x^2 - 6xy + 5y^2 = 8$ rotated $45^\circ$ CCW into $(x')^2/4 + (y')^2 = 1$; (b) $11x^2 + 24xy + 4y^2 = 20$ rotated $\theta = \arctan(3/4) \approx 36.87^\circ$ CCW into $(x')^2 - (y')^2/4 = 1$.*

### 5.1 Eliminating the $xy$-term and using rotation invariants

Substituting the CCW rotation formulas from [[Analytic Geometry]] Section 4.1,

$$x = x'\cos\theta - y'\sin\theta, \qquad y = x'\sin\theta + y'\cos\theta$$

into $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ yields $A'(x')^2 + B'x'y' + C'(y')^2 + D'x' + E'y' + F' = 0$, where the new cross-term coefficient is:

$$B' = B\cos 2\theta - (A - C)\sin 2\theta$$

Setting $B' = 0$ fixes the acute rotation angle $\theta \in (0^\circ, 90^\circ)$:

$$\cot 2\theta = \frac{A - C}{B} \qquad \left(\text{equivalently } \tan 2\theta = \frac{B}{A - C},\text{ with } \theta = 45^\circ \text{ when } A = C\right)$$

When $\cot 2\theta$ is a rational ratio from a Pythagorean triple (such as $7/24$ or $3/4$), avoid decimal inverse-trig rounding by reading $\cos 2\theta$ directly from a right triangle (keeping the sign of $\cot 2\theta$, since $0^\circ < 2\theta < 180^\circ$) and computing exact values via half-angle identities:

$$\cos\theta = \sqrt{\frac{1 + \cos 2\theta}{2}}, \qquad \sin\theta = \sqrt{\frac{1 - \cos 2\theta}{2}}$$

Even better, two algebraic combinations of the quadratic coefficients remain **strictly invariant** under any rotation of axes:

> [!info] Rotation invariants of a second-degree curve
> Under any rotation of axes by angle $\theta$, the **trace** $I_1$ and the **discriminant** $I_2$ of the quadratic part never change:
>
> $$I_1 = A' + C' = A + C$$
> $$I_2 = (B')^2 - 4A'C' = B^2 - 4AC$$
>
> When $\theta$ is chosen so that $B' = 0$, the rotated coefficients $A'$ and $C'$ satisfy $A' + C' = A + C$ and $A'C' = AC - \dfrac{B^2}{4}$, meaning $A'$ and $C'$ are the two roots of the characteristic quadratic:
>
> $$\lambda^2 - (A + C)\lambda + \left(AC - \frac{B^2}{4}\right) = 0$$
>
> Also $F' = F$ under pure rotation about the origin, and $A' - C' = \dfrac{B}{\sin 2\theta}$ tells you which root is $A'$ (it has the same sign as $B$ because $\sin 2\theta > 0$ for $0^\circ < \theta < 90^\circ$).

> [!tip] Quick fact
> For a centered rotated conic $Ax^2 + Bxy + Cy^2 + F = 0$, you do not need to expand any trigonometric products to find the semi-axes $a$ and $b$: solve $\lambda^2 - (A + C)\lambda + (AC - B^2/4) = 0$ for $(A', C')$, and write $A'(x')^2 + C'(y')^2 = -F$ directly.

> [!example] Worked Example 9. Diagonalizing Rotated Conics Using Rotation Formulas and Invariants
> Eliminate the $xy$-term and write the standard equation in $(x', y')$ coordinates for:
> **(a)** $5x^2 - 6xy + 5y^2 - 8 = 0$
> **(b)** $11x^2 + 24xy + 4y^2 - 20 = 0$
>
> **Basis.** Use $\cot 2\theta = (A - C)/B$ with half-angle identities, and cross-check $A'$ and $C'$ using the invariants $I_1$ and $I_2$.
>
> **Step 1. Part (a): Rotation angle and invariants for $5x^2 - 6xy + 5y^2 = 8$.**
> Here $A = 5$, $B = -6$, $C = 5$. Since $A = C$, $\theta = 45^\circ$ ($\cos\theta = \sin\theta = \frac{1}{\sqrt{2}}$).
> Using invariants: $A' + C' = 5 + 5 = 10$ and $A'C' = (5)(5) - \frac{(-6)^2}{4} = 25 - 9 = 16$.
> Solving $\lambda^2 - 10\lambda + 16 = (\lambda - 2)(\lambda - 8) = 0$ gives $\{A', C'\} = \{2, 8\}$.
> Because $A' - C' = B / \sin 90^\circ = -6 < 0$, we assign $A' = 2$ and $C' = 8$:
> $$2(x')^2 + 8(y')^2 = 8 \implies \frac{(x')^2}{4} + \frac{(y')^2}{1} = 1$$
> *(Direct check: $5\frac{(x'-y')^2}{2} - 6\frac{(x')^2-(y')^2}{2} + 5\frac{(x'+y')^2}{2} = 2(x')^2 + 8(y')^2 = 8$.)*
>
> **Step 2. Part (b): Exact half-angle rotation for $11x^2 + 24xy + 4y^2 = 20$.**
> Here $A = 11$, $B = 24$, $C = 4$.
> $$\cot 2\theta = \frac{11 - 4}{24} = \frac{7}{24}$$
> From a $7\text{-}24\text{-}25$ right triangle, $\cos 2\theta = \frac{7}{25}$ and $\sin 2\theta = \frac{24}{25}$.
> $$\cos\theta = \sqrt{\frac{1 + 7/25}{2}} = \sqrt{\frac{16}{25}} = \frac{4}{5}, \qquad \sin\theta = \sqrt{\frac{1 - 7/25}{2}} = \sqrt{\frac{9}{25}} = \frac{3}{5}$$
> So $\theta = \arctan(3/4) \approx 36.87^\circ$.
>
> **Step 3. Part (b): Principal coefficients via invariants.**
> $$A' + C' = 11 + 4 = 15, \qquad A'C' = (11)(4) - \frac{24^2}{4} = 44 - 144 = -100$$
> $$\lambda^2 - 15\lambda - 100 = (\lambda - 20)(\lambda + 5) = 0 \implies \{A', C'\} = \{20, -5\}$$
> Since $A' - C' = B/\sin 2\theta = 24 / (24/25) = +25 > 0$, we assign $A' = 20$ and $C' = -5$:
> $$20(x')^2 - 5(y')^2 = 20 \implies \frac{(x')^2}{1} - \frac{(y')^2}{4} = 1$$
>
> > [!success] Answer
> > **(a)** $\theta = 45^\circ$, ellipse $\dfrac{(x')^2}{4} + (y')^2 = 1$; **(b)** $\theta = \arctan(3/4) \approx 36.87^\circ$, hyperbola $(x')^2 - \dfrac{(y')^2}{4} = 1$.

### 5.2 Tangency conditions for a line with a given slope

[[Analytic Geometry]] Section 3.3 gives the symmetric substitution rule ($x^2 \to xx_1$, $xy \to \frac{xy_1 + yx_1}{2}$, $x \to \frac{x+x_1}{2}$) when the tangency point $(x_1, y_1)$ on the conic is known. When a problem gives the **slope** $m$ of a tangent line (or asks for a parameter $k$ that makes $y = mx + b_0$ tangent to a conic), substitute the line equation into the conic to form a quadratic in $x$ and set its discriminant to zero ($\Delta_{\text{quad}} = 0$). *(Mandawe & Capote, p. 137; Day 9 Take-Home Problems, No. 62)*

For standard centered conics, applying $\Delta_{\text{quad}} = 0$ once yields closed-form **slope-tangent equations** that save minutes on exam problems:

| Conic (standard origin form) | Tangent line of slope $m$ | Condition of tangency ($y = mx + b_0$) |
|---|---|---|
| Circle $x^2 + y^2 = r^2$ | $y = mx \pm r\sqrt{1 + m^2}$ | $b_0^2 = r^2(1 + m^2)$ |
| Parabola $y^2 = 4ax$ | $y = mx + \dfrac{a}{m}$ ($m \neq 0$) | $b_0 = \dfrac{a}{m}$ |
| Parabola $x^2 = 4ay$ | $y = mx - am^2$ | $b_0 = -am^2$ |
| Ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ | $y = mx \pm \sqrt{a^2 m^2 + b^2}$ | $b_0^2 = a^2 m^2 + b^2$ |
| Hyperbola $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ | $y = mx \pm \sqrt{a^2 m^2 - b^2}$ | $b_0^2 = a^2 m^2 - b^2$ (requires $a^2 m^2 > b^2$) |

*(Mandawe & Capote, pp. 136–138)*

> [!example] Worked Example 10. Slope-Based Tangency to a Parabola and an Ellipse
> **(a)** Find $k$ such that the line $y = 4x + 3$ is tangent to the parabola $y = x^2 + k$, and locate the point of tangency. *(Day 9 Take-Home Problems, No. 62)*
> **(b)** Find the equations of the two lines of slope $m = 1$ that are tangent to the ellipse $\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$.
>
> **Basis.** Equate $y$ and set the quadratic discriminant to zero for (a); apply $b_0 = \pm\sqrt{a^2 m^2 + b^2}$ for (b).
>
> **Step 1. Part (a): Substitute and set $\Delta_{\text{quad}} = 0$.**
> $$x^2 + k = 4x + 3 \implies x^2 - 4x + (k - 3) = 0$$
> $$\Delta_{\text{quad}} = (-4)^2 - 4(1)(k - 3) = 0 \implies 16 - 4k + 12 = 0 \implies 4k = 28 \implies k = 7$$
> At $k = 7$, $(x - 2)^2 = 0 \implies x = 2$, and $y = 4(2) + 3 = 11$, so the point of tangency is $(2, 11)$.
>
> **Step 2. Part (b): Apply the ellipse slope-tangent formula.**
> Here $a^2 = 16$, $b^2 = 9$, and $m = 1$:
> $$b_0 = \pm\sqrt{a^2 m^2 + b^2} = \pm\sqrt{16(1)^2 + 9} = \pm\sqrt{25} = \pm 5$$
>
> > [!success] Answer
> > **(a)** $k = 7$, tangent at $(2, 11)$; **(b)** $y = x + 5$ and $y = x - 5$.

---

## 6. Self-checks

> [!question]- 1. Why is $2x^2 - 8xy + 4x = 12$ a hyperbola even though the $y^2$-term is missing?
> > [!success]- Answer
> > Here $A = 2$, $B = -8$, and $C = 0$, so $B^2 - 4AC = (-8)^2 - 4(2)(0) = 64 > 0$. Whenever $B \neq 0$ and either $A = 0$ or $C = 0$, $B^2 - 4AC = B^2 > 0$, which always classifies the non-degenerate curve as a hyperbola.

> [!question]- 2. A student computes the tangent length from $(4, 8)$ to $2x^2 + 2y^2 - 4y - 62 = 0$ by plugging $(4, 8)$ directly into $\sqrt{2x^2 + 2y^2 - 4y - 62}$. What mistake did they make?
> > [!success]- Answer
> > The tangent-length formula $L_t = \sqrt{x_1^2 + y_1^2 + Dx_1 + Ey_1 + F}$ requires the circle equation to be normalized so $A = C = 1$. Dividing by $2$ first gives $x^2 + y^2 - 2y - 31 = 0$, whose square root at $(4, 8)$ is $\sqrt{16 + 64 - 16 - 31} = \sqrt{33} \approx 5.745$, whereas omitting the division overestimates $L_t$ by a factor of $\sqrt{2}$.

> [!question]- 3. What is the length of the latus rectum of the parabola $y = 4px^2$?
> > [!success]- Answer
> > Rewrite in standard form with the squared term isolated: $x^2 = \frac{1}{4p}y$. Comparing with $x^2 = 4ay$ gives $\text{LR} = |4a| = \dfrac{1}{|4p|}$, not $4p$.

> [!question]- 4. A suspension bridge cable is $120\text{ ft}$ long between towers of height $40\text{ ft}$ and clears the road by $10\text{ ft}$ at mid-span. How high is the cable above the road halfway between the center and either tower?
> > [!success]- Answer
> > Using $\frac{y - y_0}{H - y_0} = (x / (L/2))^2$ with $x / (L/2) = 1/2$, $y = 10 + (40 - 10)(1/2)^2 = 10 + 7.5 = 17.5\text{ ft}$.

> [!question]- 5. A reviewer states that an ellipse with $a = 500\text{ m}$ and $b = 300\text{ m}$ has eccentricity $1.33$. Why is that impossible, and what is the true eccentricity?
> > [!success]- Answer
> > Every ellipse has $0 < e < 1$. Here $c = \sqrt{500^2 - 300^2} = 400\text{ m}$, so $e = c/a = 400/500 = 0.80$. Values greater than $1$ belong to a hyperbola (or result from computing $a/b$ or $c/b$ by mistake).[^ellipse-th74-typo]

> [!question]- 6. Two conjugate hyperbolas have eccentricities $e_1 = 5/3$ and $e_2$. Find $e_2$ without writing either equation.
> > [!success]- Answer
> > Use $e_1^{-2} + e_2^{-2} = 1$: $\frac{9}{25} + \frac{1}{e_2^2} = 1 \implies \frac{1}{e_2^2} = \frac{16}{25} \implies e_2 = \dfrac{5}{4} = 1.25$.

> [!question]- 7. Without expanding any sine or cosine products, find the semi-axes of the rotated ellipse $13x^2 - 10xy + 13y^2 = 72$.
> > [!success]- Answer
> > By rotation invariants, $A' + C' = 26$ and $A'C' = 13(13) - (-10)^2/4 = 169 - 25 = 144$. Solving $\lambda^2 - 26\lambda + 144 = (\lambda - 8)(\lambda - 18) = 0$ gives $8(x')^2 + 18(y')^2 = 72$, or $\frac{(x')^2}{9} + \frac{(y')^2}{4} = 1$, so $a = 3$ and $b = 2$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: General Second-Degree Classification and Degeneracy
- **Spot it:** $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ asking for conic type, point-circle value $k$, or degenerate lines.
- **3-Minute Steps:**
  1. Compute $B^2 - 4AC$ ($< 0$ circle/ellipse, $= 0$ parabola, $> 0$ hyperbola).
  2. If $B = 0$, complete the square to check whether $M > 0$, $M = 0$ (point or intersecting lines), or $M < 0$ (empty or flipped hyperbola).
  3. If $B \neq 0$ and degeneracy is possible, check the $3 \times 3$ determinant $\Delta$.
- **Traps & conventions:** Missing $y^2$ with a nonzero $xy$-term gives $B^2 - 4AC = B^2 > 0$, which classifies the curve as a hyperbola.
- **Sanity check:** For $4x^2 - 256 = 0$, $y$ is absent completely, so the locus is the pair of vertical lines $x = \pm 8$.

### Pattern 2: Exterior-Point Distances and Tangent Length to a Circle
- **Spot it:** Circle equation plus an outside point $P_1(x_1, y_1)$; asks for shortest distance, farthest distance, or length of tangent.
- **3-Minute Steps:**
  1. Divide by $A$ so $x^2 + y^2$ has coefficient $1$; read $C(-D/2, -E/2)$ and $r = \sqrt{h^2 + k^2 - F}$.
  2. Compute $d = \sqrt{(x_1 - h)^2 + (y_1 - k)^2}$.
  3. Read $d_{\min} = d - r$, $d_{\max} = d + r$, or $L_t = \sqrt{d^2 - r^2} = \sqrt{x_1^2 + y_1^2 + Dx_1 + Ey_1 + F}$.
- **Traps & conventions:** Never plug $(x_1, y_1)$ into $L_t$ before dividing out $A \neq 1$.
- **Sanity check:** Always confirm $d_{\min} < L_t < d < d_{\max}$ for any exterior point.

### Pattern 3: Parabolic Arches and Reflectors
- **Spot it:** Bridge span and arch height, tower height and mid-span clearance, or reflector focus and rim diameter.
- **3-Minute Steps:**
  1. Put the axis of symmetry on the $y$-axis (or $x$-axis for a horizontal reflector) with vertex at $(0, y_0)$.
  2. Use the parabolic scaling ratio $\dfrac{y - y_0}{H - y_0} = \left(\dfrac{x}{L/2}\right)^2$ directly for arch or cable heights; use $x = \dfrac{D^2}{16a}$ for reflector depth.
- **Traps & conventions:** Substitute half the span ($L/2$) and half the rim width ($W/2$ or $D/2$) as the horizontal coordinate $x$.
- **Sanity check:** At half the half-span ($x = L/4$), vertical rise or drop from the vertex is always exactly $1/4$ of the total rise or drop.

### Pattern 4: Elliptical Orbits and Shifted Hyperbola Elements
- **Spot it:** Satellite apogee/perigee or eccentricity $e$ with $b$; or general hyperbola asking for vertices, foci, or directrix distance from origin.
- **3-Minute Steps:**
  1. For orbits with Earth's radius $R_E$: set $r_{\max} = R_E + h_{\text{apogee}}$ and $r_{\min} = R_E + h_{\text{perigee}}$, then $e = \frac{r_{\max} - r_{\min}}{r_{\max} + r_{\min}}$.
  2. For hyperbolas: complete the square to $+1$ on the right-hand side, identify the positive term as $a^2$, compute $c = \sqrt{a^2 + b^2}$, $e = c/a$, $d = a/e$, and add/subtract $c$ or $d$ from the center coordinate along the transverse axis.
- **Traps & conventions:** Do not forget to add $R_E$ when altitudes are measured above the surface; never confuse $a$ with the larger denominator on a hyperbola.
- **Sanity check:** Ellipse obeys $d > a > c$ and $0 < e < 1$; hyperbola obeys $c > a > d$ and $e > 1$.

### Pattern 5: Eliminating the $xy$-Term via Invariants
- **Spot it:** $Ax^2 + Bxy + Cy^2 + F = 0$ asking for rotation angle $\theta$, transformed equation, or semi-axes.
- **3-Minute Steps:**
  1. Find $\cot 2\theta = (A - C)/B$ ($\theta = 45^\circ$ if $A = C$); use half-angle formulas for exact $\cos\theta, \sin\theta$.
  2. Solve $\lambda^2 - (A + C)\lambda + (AC - B^2/4) = 0$ for $\{A', C'\}$.
  3. Assign $A' > C'$ if $B > 0$ and $A' < C'$ if $B < 0$ (since $A' - C' = B/\sin 2\theta$ with $\sin 2\theta > 0$).
- **Traps & conventions:** Keep the sign of $\cot 2\theta$ in $\cos 2\theta$ (if $\cot 2\theta < 0$, then $90^\circ < 2\theta < 180^\circ$ and $\cos 2\theta < 0$).
- **Sanity check:** Verify $A' + C' = A + C$ and $-4A'C' = B^2 - 4AC$.

---

## Appendix A. Formula sheet

### Classification and circles

| Quantity | Formula | Symbols and units |
|---|---|---|
| Cone eccentricity | $e = \dfrac{\cos\beta}{\cos\alpha}$ | $\alpha$ cone half-angle; $\beta$ plane-to-axis angle |
| Polar conic (focus at pole) | $r = \dfrac{ep}{1 \pm e\cos\theta}$ or $\dfrac{ep}{1 \pm e\sin\theta}$ | $p$ focus-to-directrix distance; $\text{LR} = 2ep$ |
| Quadratic discriminant | $I_2 = B^2 - 4AC$ | $< 0$ ellipse/circle; $= 0$ parabola; $> 0$ hyperbola |
| Degeneracy determinant | $\Delta = \det\begin{bmatrix} A & B/2 & D/2 \\ B/2 & C & E/2 \\ D/2 & E/2 & F \end{bmatrix}$ | $\Delta = 0$ degenerate; $\Delta \neq 0$ non-degenerate |
| Exterior distances to circle | $d_{\min} = d - r$, $d_{\max} = d + r$ | $d$ center-to-point distance; $r$ radius |
| Tangent segment length | $L_t = \sqrt{d^2 - r^2} = \sqrt{x_1^2 + y_1^2 + Dx_1 + Ey_1 + F}$ | Circle normalized to $A = C = 1$ |
| Orthogonal circles | $d^2 = r_1^2 + r_2^2$ | $d$ center separation; $r_1, r_2$ radii |

### Parabola and central conic extensions

| Quantity | Formula | Symbols and units |
|---|---|---|
| Focal chord harmonic mean | $\text{HM} = \dfrac{2r_1 r_2}{r_1 + r_2} = 2a = \dfrac{\text{LR}}{2}$ | $r_1, r_2$ focal chord segments; $a$ focal distance |
| Parabolic segment area | $A = \dfrac{2}{3}bh$; $A_{\text{LR}} = \dfrac{8}{3}a^2$ | $b$ chord length; $h$ vertex-to-chord height |
| Arch / cable scaling | $\dfrac{y - y_0}{H - y_0} = \left(\dfrac{x}{L/2}\right)^2$ | $L$ full span; $y_0$ vertex height; $H$ end height |
| Reflector depth | $x = \dfrac{D^2}{16a}$ | $D$ rim diameter; $a$ vertex-to-focus distance |
| Orbital eccentricity | $e = \dfrac{r_{\max} - r_{\min}}{r_{\max} + r_{\min}}$, $r = R_E + h$ | $R_E$ planet radius; $h$ surface altitude |
| Directrix separation | $2d = \dfrac{2a}{e} = \dfrac{2a^2}{c}$ | $a$ semi-major/transverse; $c$ focal offset |
| Conjugate hyperbolas | $\dfrac{1}{e_1^2} + \dfrac{1}{e_2^2} = 1$ | $e_1, e_2$ eccentricities of conjugate pair |
| Equilateral hyperbola | $a = b \implies e = \sqrt{2}$ | Perpendicular asymptotes |

### Rotation invariants and slope tangency

| Quantity | Formula | Symbols and units |
|---|---|---|
| Rotation angle ($B' = 0$) | $\cot 2\theta = \dfrac{A - C}{B}$ ($\theta = 45^\circ$ if $A = C$) | $0^\circ < \theta < 90^\circ$ CCW |
| Half-angle rotation | $\cos\theta = \sqrt{\dfrac{1 + \cos 2\theta}{2}}$, $\sin\theta = \sqrt{\dfrac{1 - \cos 2\theta}{2}}$ | Exact rational/radical trig values |
| Rotation invariants | $A' + C' = A + C$, $A'C' = AC - \dfrac{B^2}{4}$, $A' - C' = \dfrac{B}{\sin 2\theta}$ | Quadratic part of $Ax^2 + Bxy + Cy^2$ |
| Slope tangent (circle) | $y = mx \pm r\sqrt{1 + m^2}$ | $m$ slope; $r$ radius |
| Slope tangent (parabola) | $y = mx + \dfrac{a}{m}$ ($y^2 = 4ax$); $y = mx - am^2$ ($x^2 = 4ay$) | $a$ focal distance |
| Slope tangent (ellipse/hyperbola) | $y = mx \pm \sqrt{a^2 m^2 \pm b^2}$ | $+$ for ellipse; $-$ for hyperbola |

---

## Appendix B. Board traps

1. **Treating $x^2 - 4xy + 3y + 5 = 0$ as a parabola because $y^2$ is absent.** With $B = -4$ and $C = 0$, $B^2 - 4AC = 16 > 0$, which makes the curve a hyperbola.
2. **Reading $4p$ as the latus rectum of $y = 4px^2$.** Standard form requires coefficient $1$ on the squared term: $x^2 = \frac{1}{4p}y$, so $\text{LR} = \frac{1}{4p}$.
3. **Computing tangent length $L_t$ without normalizing $A = C = 1$.** Substituting $(x_1, y_1)$ into $Ax^2 + Ay^2 + Dx + Ey + F$ before dividing by $A$ inflates $L_t$ by $\sqrt{A}$.
4. **Using full bridge span $L$ or full tank diameter $D$ as $x$ in parabolic arch problems.** Because the axis of symmetry passes through the midpoint, the outer edge sits at $x = L/2$ or $x = D/2$.
5. **Forgetting to add Earth's radius $R_E$ to apogee and perigee altitudes.** Focal distances $r_{\max}$ and $r_{\min}$ are measured from Earth's center (the focus) rather than from sea level.
6. **Accepting $e \ge 1$ for an ellipse.** Any eccentricity computed for an ellipse must lie strictly in $(0, 1)$; values above $1$ indicate a hyperbola formula ($c = \sqrt{a^2 + b^2}$) was applied by mistake.
7. **Forgetting to check the sign of $M$ before assigning hyperbola orientation.** Completing the square on $Ax^2 - Cy^2 + Dx + Ey + F = 0$ can leave $M < 0$, which flips which squared term becomes positive after dividing by $M$.
8. **Mixing $a$ and $b$ in hyperbola asymptotes.** Horizontal transverse axis uses slope $\pm b/a$; vertical transverse axis uses slope $\pm a/b$.
9. **Assuming the ellipse area shortcut $\pi\sqrt{AC}$ holds when $M \neq AC$.** Always compute $A = \pi ab = \pi M / \sqrt{AC}$ from the completed-square equation (as flagged in Day 9 Lecture No. 13 and [[Analytic Geometry]]).[^ellipse-lec13-typo]
10. **Dropping the negative sign on $\cos 2\theta$ when $\cot 2\theta < 0$.** Since $0^\circ < 2\theta < 180^\circ$, a negative $\cot 2\theta$ places $2\theta$ in Quadrant II where $\cos 2\theta < 0$.
11. **Assigning $A'$ and $C'$ in the wrong order after solving the invariant quadratic.** Use $A' - C' = B / \sin 2\theta$ (which has the same sign as $B$ for $0^\circ < \theta < 90^\circ$) to match each root to the right axis.
12. **Forgetting the degeneracy check on $B^2 - 4AC = 0$.** Equations like $4x^2 - 256 = 0$ satisfy $B^2 - 4AC = 0$ yet represent two parallel lines rather than a parabola.

---

## Appendix C. Source index

### 1. Mandawe & Capote: *Engineering Mathematics Formulas* (Chapter 5)

| Book pages | PDF pages | Source topic | Pack section |
|---|---|---|---|
| 113–114 | 68 | Conics: general equation, cutting-plane angles, eccentricity, discriminant $B^2 - 4AC$ | Section 1.1, Section 1.2 |
| 115–118 | 69–70 | Circle: standard and general forms, center, radius, tangent and radical-axis systems | Section 2.1, Section 2.2 |
| 119–123 | 71–73 | Ellipse: standard forms, focal properties, directrices, area, perimeter | Section 4.1 |
| 124–129 | 73–76 | Parabola: standard forms, vertex, focus, directrix, latus rectum | Section 3.1, Section 3.2 |
| 130–136 | 76–79 | Hyperbola: horizontal/vertical transverse axis, equilateral hyperbola, asymptotes, directrices | Section 4.2 |
| 136–141 | 79–82 | Tangents to conics (point and slope conditions), diameters | Section 5.2 |
| 141–142 | 82 | Translation and rotation of axes; elimination of the $xy$-term | Section 5.1 |

### 2. Day 9 Analytic Geometry 2 Problem Sets & Lesson 07 Slides

| Source | Items / Slides | Topic covered | Pack section |
|---|---|---|---|
| Day 9 Lecture Problems (pp. 1–2) | Nos. 1–2 | General second-degree classification with $xy$-term | Section 1.2 (Worked Example 1) |
| Day 9 Lecture Problems (pp. 1–2) | Nos. 3–10 | Circle center/radius, farthest distance, tangent length, 3-point circle, equilateral circumcircle, parametric ellipse | Section 2.1–2.2 (Worked Example 3), Section 4.1 |
| Day 9 Lecture Problems (pp. 1–2) | Nos. 11–18 | Noncircular ellipse properties, area trap, foci, satellite orbit, hyperbola LR, vertices, asymptotes | Section 4.1–4.2 (Worked Examples 7–8), Appendix B |
| Day 9 Lecture Problems (pp. 1–2) | Nos. 19–27 | Parabola reduction, focus/directrix, focal chord harmonic mean, parabolic arch clearance, suspension bridge cables | Section 3.1–3.2 (Worked Examples 5–6) |
| Day 9 Lecture Problems (pp. 1–2) | Nos. 28–32 | Polar coordinate conversions and polar circles | Covered in [[Analytic Geometry]] Section 4.2 |
| Day 9 Take-Home Problems (pp. 1–3) | Nos. 1, 5, 12, 18, 23, 25, 29–30, 33–34, 43, 52, 59, 62, 69, 74, 80, 84, 95, 97–98 | Point circle, 3-point circle, tangent circles, parabolic area, arch/cable/headlight applications, orbital eccentricity, hyperbola directrix, slope tangency | Sections 1–5 (Worked Examples 1, 3–8, 10), Section 6, Appendix B |
| Lesson 07 Analytic Geometry | Slides 2, 5–6, 8–10, 12, 14, 19, 21, 24–26, 107 | Discriminant, eccentricity, degenerate parallel lines ($4x^2 - 256 = 0$), latus rectum of $y = 4px^2$, equilateral hyperbola | Section 1.2, Section 3.1, Section 4.2 |

### 3. Figures generated for this pack (`Images/`)

| Figure file | Pack section | Subject / basis |
|---|---|---|
| `conics-01-cone-eccentricity-classification.webp` | Section 1 | Cone cutting planes and focus-directrix polar family $r = ep/(1 + e\cos\theta)$ |
| `conics-02-circle-tangent-distance.webp` | Section 2 | Exterior point $P_1(12, 2)$ distances and tangent length to $(x+3)^2 + (y-8)^2 = 49$ (Day 9 Lecture No. 4) |
| `conics-03-parabola-arch-cable.webp` | Section 3 | Parabolic arch bridge clearance (Day 9 Lecture No. 25) and focal chord / optical reflection property |
| `conics-04-central-conics-orbit-asymptotes.webp` | Section 4 | Satellite elliptical orbit (Day 9 Lecture No. 15) and vertical hyperbola (Day 9 Take-Home Nos. 25, 52, 84) |
| `conics-05-rotated-conic-principal-axes.webp` | Section 5 | Rotated ellipse ($45^\circ$) and rotated hyperbola ($36.87^\circ$) with principal axes $(x', y')$ |

---

[^tangent-lec5-typo]: Day 9 Lecture Problems (No. 5) asks for the length of the tangent from $(4, 8)$ to $x^2 + (y - 1)^2 = 32$ and prints options `3.81, 4.14, 5.66, 7.48`. Computing directly gives $L_t = \sqrt{4^2 + (8 - 1)^2 - 32} = \sqrt{16 + 49 - 32} = \sqrt{33} \approx 5.745\text{ units}$; option C (`5.66`) equals $\sqrt{32}$, which is the radius of the circle rather than the tangent length.
[^earth-radius-typo]: Day 9 Take-Home Problems (No. 95) misprints Earth's radius as `400 miles` instead of `4,000 miles`. Using the printed `400 miles` yields $e = (2850 - 810)/(2850 + 810) = 2040/3660 \approx 0.557$ (printed option B), whereas the physical Earth radius of $4{,}000\text{ miles}$ gives $e = 2040/10860 \approx 0.188$.
[^hyperbola-th26-typo]: Day 9 Take-Home Problems (No. 26) prints $16y^2 - 9x^2 - 128x - 90y - 113 = 0$ while asking for the *right* directrix distance (`5.8`, option C). The original board problem (Mandawe & Capote, pp. 135–136, worked in [[Analytic Geometry]] Worked Example 7) is $16x^2 - 9y^2 - 128x - 90y - 113 = 0$, which has a horizontal transverse axis and right directrix $x = 5.8$.
[^ellipse-th74-typo]: Day 9 Take-Home Problems (No. 74) gives an ellipse with $a = 500\text{ m}$ and $b = 300\text{ m}$ but prints options `1.33, 1.13, 1.54, 1.84`, all exceeding $1$. The true eccentricity of that ellipse is $e = \sqrt{500^2 - 300^2}/500 = 0.80$.
[^ellipse-lec13-typo]: Day 9 Lecture Problems (No. 13) prints $9x^2 + 18x + 25y^2 - 100y = 16$ with options `31π, 20π, 15π, 24π`. As verified in [[Analytic Geometry]] Worked Example 5(b), the true area is $\frac{25\pi}{3} \approx 8.33\pi$; option C (`15π`) comes from misapplying the $M = AC$ shortcut $\pi\sqrt{AC}$ (which only holds when the right-hand side is $116$, as in Day 9 Take-Home No. 61).
