---
type: drill-set
generated: drill_to_md
drill: gmath-plane-and-solid-geometry-mensuration
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Plane and Solid Geometry (Mensuration)"
companion: "[[Plane and Solid Geometry (Mensuration) - Reviewer]]"
tags:
  - drill
---
# Plane and Solid Geometry (Mensuration) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Plane and Solid Geometry (Mensuration) - Reviewer]].

## Formulas from memory

> [!question]- GM1F1. Heron's formula for triangle area $A_T$, plus the incircle ($r$), circumcircle ($R$), and excircle ($r_a$) radii
> $$A_T = \sqrt{s(s-a)(s-b)(s-c)}, \qquad r = \frac{A_T}{s}, \qquad R = \frac{abc}{4A_T}, \qquad r_a = \frac{A_T}{s-a}$$ with semiperimeter $s = \frac{a+b+c}{2}$.

> [!question]- GM1F2. Lengths of the median $m_a$, interior angle bisector $l_a$, and altitude $h_a$ drawn to side $a$ of a triangle
> $$m_a = \frac{1}{2}\sqrt{2b^2 + 2c^2 - a^2}, \qquad l_a = \frac{2}{b+c}\sqrt{bcs(s-a)}, \qquad h_a = \frac{2A_T}{a}$$ Always ordered $h_a \le l_a \le m_a$.

> [!question]- GM1F3. Bretschneider's formula (general quadrilateral), Brahmagupta's formula (cyclic), and bicentric quadrilateral area
> $$A_q = \sqrt{(s-a)(s-b)(s-c)(s-d) - abcd\cos^2\theta}, \qquad \theta = \frac{A+C}{2}$$ Cyclic ($A+C=180^\circ$): $A = \sqrt{(s-a)(s-b)(s-c)(s-d)}$. Bicentric (cyclic and $a+c=b+d$): $A = rs = \sqrt{abcd}$.

> [!question]- GM1F4. Ptolemy's theorem and Parameshvara's circumradius formula for a cyclic quadrilateral with consecutive sides $a, b, c, d$
> $$d_1 d_2 = ac + bd, \qquad R = \frac{\sqrt{(ab+cd)(ac+bd)(ad+bc)}}{4A}$$

> [!question]- GM1F5. Regular $n$-gon interior angle sum $S_i$, exterior angle sum $S_e$, one exterior angle $\beta$, and total diagonals $N$
> $$S_i = (n-2)180^\circ, \qquad S_e = 360^\circ, \qquad \beta = \frac{360^\circ}{n}, \qquad N = \frac{n(n-3)}{2}$$

> [!question]- GM1F6. Area of a regular $n$-gon in terms of side length $b$, circumradius $R$ (inscribed), and apothem $r$ (circumscribed)
> $$A = \frac{1}{4}nb^2\cot\left(\frac{180^\circ}{n}\right) = \frac{1}{2}nR^2\sin\left(\frac{360^\circ}{n}\right) = nr^2\tan\left(\frac{180^\circ}{n}\right)$$

> [!question]- GM1F7. Circular arc length $s_{\text{arc}}$, sector area $A_{\text{sec}}$, and segment area $A_{\text{seg}}$ (central angle $\theta$ in radians)
> $$s_{\text{arc}} = r\theta, \qquad A_{\text{sec}} = \frac{1}{2}r^2\theta = \frac{1}{2}rs_{\text{arc}}, \qquad A_{\text{seg}} = \frac{1}{2}r^2(\theta - \sin\theta)$$ Valid for any $\theta \in [0, 2\pi]$ in radians.

> [!question]- GM1F8. Ellipse area, common engineering approximation for ellipse perimeter, and parabolic segment area
> $$A_{\text{ell}} = \pi ab, \qquad P_{\text{ell}} \approx 2\pi\sqrt{\frac{a^2+b^2}{2}}, \qquad A_{\text{par}} = \frac{2}{3}ab$$ where $a, b$ are semi-axes for the ellipse, or sagitta and chord base for the parabolic segment.

> [!question]- GM1F9. Volume and lateral area of a general prism, plus volume of a truncated triangular or right rectangular prism
> $$V = A_b h = A_\perp L, \qquad A_L = P_k L$$ Truncated triangular prism: $V = \frac{A_\perp}{3}(h_1 + h_2 + h_3)$. Truncated right rectangular prism: $V = \frac{A_b}{4}(h_1 + h_2 + h_3 + h_4)$.

> [!question]- GM1F10. Volume and lateral surface area of a frustum of a regular pyramid or right circular cone
> $$V = \frac{h}{3}\left(A_1 + A_2 + \sqrt{A_1 A_2}\right)$$ Lateral area: $A_L = \frac{P_1+P_2}{2}L$ (pyramid frustum) or $A_L = \pi(r_1+r_2)L$ with $L = \sqrt{h^2 + (r_2 - r_1)^2}$ (cone frustum).

> [!question]- GM1F11. Prismatoidal volume formula and the area and volume scaling laws for similar solids
> $$V = \frac{h}{6}(A_1 + A_2 + 4A_m), \qquad \frac{A_2}{A_1} = \left(\frac{L_2}{L_1}\right)^2, \qquad \frac{V_2}{V_1} = \left(\frac{L_2}{L_1}\right)^3$$ where $A_m$ is the mid-section area at $h/2$.

> [!question]- GM1F12. Curved area of a spherical zone and volumes of a one-base spherical segment, two-base spherical segment, and spherical sector
> $$A_{\text{zone}} = 2\pi r h, \qquad V_{\text{1-base}} = \frac{\pi h^2}{3}(3r - h), \qquad V_{\text{2-base}} = \frac{\pi h}{6}\left[3(a^2+b^2)+h^2\right], \qquad V_{\text{sector}} = \frac{2}{3}\pi r^2 h$$

> [!question]- GM1F13. Spherical lune area, spherical wedge volume, and spherical polygon area and pyramid volume (angles in degrees)
> $$A_{\text{lune}} = \frac{\pi r^2 \theta}{90}, \qquad V_{\text{wedge}} = \frac{\pi r^3 \theta}{270}, \qquad A_{\text{poly}} = \frac{\pi r^2 E}{180}, \qquad V_{\text{pyr}} = \frac{\pi r^3 E}{540}$$ with dihedral angle $\theta$ and spherical excess $E = \sum \text{angles} - 180^\circ(n-2)$ in degrees.

> [!question]- GM1F14. Theorems of Pappus-Guldinus and the resulting surface area and volume of a torus
> $$A_s = 2\pi \bar{r} L, \qquad V = 2\pi \bar{r} A$$ For a torus (centroid radius $R$, tube radius $r$, inner radius $a$, outer radius $b$): $A_s = 4\pi^2 R r = \pi^2(b^2 - a^2)$ and $V = 2\pi^2 R r^2 = \frac{\pi^2}{4}(a+b)(b-a)^2$.


## Problems with fresh numbers

### GM1P1

A triangle has sides $a = 11\text{ cm}$, $b = 15\text{ cm}$, and $c = 22\text{ cm}$.

> [!question]- Part 1. Find the area $A_T$ of the triangle in $\text{cm}^2$.
> **Hint**
>
> $s = (a+b+c)/2$ and $A_T = \sqrt{s(s-a)(s-b)(s-c)}$
>
> **Work**
>
> $s = (11 + 15 + 22)/2 = 24.00\text{ cm}$, so $A_T = \sqrt{(24.00)(24.00-11)(24.00-15)(24.00-22)} = 74.94\text{ cm}^2$.
>
> **Answer:** $A_T = 74.94$ cm^2

> [!question]- Part 2. Find the inscribed circle radius $r$ and circumscribed circle radius $R$ in cm.
> **Hint**
>
> $r = A_T / s$ and $R = abc / (4 A_T)$
>
> **Work**
>
> $r = 74.94 / 24.00 = 3.122\text{ cm}$; $R = (11)(15)(22) / (4 \cdot 74.94) = 12.110\text{ cm}$.
>
> **Answer:** $r = 3.122$ cm; $R = 12.110$ cm

> [!question]- Part 3. Find the length of the median $m_b$ drawn to side $b$ in cm.
> **Hint**
>
> $m_b = \frac{1}{2}\sqrt{2a^2 + 2c^2 - b^2}$
>
> **Work**
>
> $m_b = \frac{1}{2}\sqrt{2(11)^2 + 2(22)^2 - (15)^2} = 15.69\text{ cm}$.
>
> **Answer:** $m_b = 15.69$ cm

### GM1P2

A quadrilateral with consecutive sides $a = 11\text{ in}$, $b = 9\text{ in}$, $c = 9\text{ in}$, and $d = 11\text{ in}$ is inscribed in a circle, and a second circle is inscribed inside it tangent to all four sides.

> [!question]- Part 1. Find the area $A$ of the bicentric quadrilateral in $\text{in}^2$.
> **Hint**
>
> Check $a + c = b + d$, then $A = \sqrt{abcd}$
>
> **Work**
>
> Since $a + c = 20$ and $b + d = 20$, the figure is bicentric: $A = \sqrt{(11)(9)(9)(11)} = 99.00\text{ in}^2$.
>
> **Answer:** $A = 99.00$ in^2

> [!question]- Part 2. Find the diameter $d_{\text{in}}$ of the inscribed circle in in.
> **Hint**
>
> $r = A / s$ and $d_{\text{in}} = 2r$
>
> **Work**
>
> $r = 99.00 / 20 = 4.950\text{ in}$, so $d_{\text{in}} = 2(4.950) = 9.90\text{ in}$.
>
> **Answer:** $d_in = 9.900$ in

> [!question]- Part 3. Find the radius $R$ of the circumscribing circle in in.
> **Hint**
>
> $R = \frac{\sqrt{(ab+cd)(ac+bd)(ad+bc)}}{4A}$
>
> **Work**
>
> $R = \frac{\sqrt{(11\cdot9+9\cdot11)(11\cdot9+9\cdot11)(11\cdot11+9\cdot9)}}{4(99.00)} = 7.11\text{ in}$.
>
> **Answer:** $R = 7.106$ in

### GM1P3

A regular 15-sided polygon is inscribed in a circle of radius $R = 15\text{ cm}$.

> [!question]- Part 1. Find each interior angle $\theta$ (in degrees) and the total number of diagonals $N$.
> **Hint**
>
> $\theta = (n-2)180^\circ / n$ and $N = n(n-3)/2$
>
> **Work**
>
> $\theta = (15 - 2)(180^\circ)/15 = 156.0^\circ$; $N = 15(15 - 3)/2 = 90$.
>
> **Answer:** $theta = 156.0$ deg; $N = 90.00$ diagonals

> [!question]- Part 2. Find the perimeter $P$ of the polygon in cm.
> **Hint**
>
> $P = 2nR\sin(180^\circ / n)$
>
> **Work**
>
> $P = 2(15)(15)\sin(180^\circ/15) = 93.56\text{ cm}$.
>
> **Answer:** $P = 93.56$ cm

> [!question]- Part 3. Find the area $A$ of the polygon in $\text{cm}^2$.
> **Hint**
>
> $A = \frac{1}{2}nR^2\sin(360^\circ / n)$
>
> **Work**
>
> $A = \frac{1}{2}(15)(15)^2\sin(360^\circ/15) = 686.37\text{ cm}^2$.
>
> **Answer:** $A = 686.37$ cm^2

### GM1P4

A horizontal cylindrical pipe has an inside diameter of $D = 52\text{ cm}$ ($r = 26.0\text{ cm}$).

> [!question]- Part 1. Find the wetted cross-sectional area $A_1$ (in $\text{cm}^2$) when the water depth is $h_1 = 19\text{ cm}$.
> **Hint**
>
> $\theta_1 = 2\arccos((r - h_1)/r)$ in radians, then $A_1 = \frac{1}{2}r^2(\theta_1 - \sin\theta_1)$
>
> **Work**
>
> $\theta_1 = 2\arccos((26.0 - 19)/26.0) = 2.5964\text{ rad}$, so $A_1 = \frac{1}{2}(26.0)^2(2.5964 - \sin 2.5964) = 702.30\text{ cm}^2$.
>
> **Answer:** $A_1 = 702.30$ cm^2

> [!question]- Part 2. Find the wetted cross-sectional area $A_2$ (in $\text{cm}^2$) when the water depth is $h_2 = 34\text{ cm}$.
> **Hint**
>
> Find the dry minor segment with $h_{\text{dry}} = 2r - h_2$, then $A_2 = \pi r^2 - A_{\text{dry}}$
>
> **Work**
>
> $h_{\text{dry}} = 52 - 34 = 18.0\text{ cm}$, $\theta_{\text{dry}} = 2.5161\text{ rad}$, $A_{\text{dry}} = 652.52\text{ cm}^2$, so $A_2 = \pi(26.0)^2 - 652.52 = 1,471.20\text{ cm}^2$.
>
> **Answer:** $A_2 = 1,471.20$ cm^2

### GM1P5

A goat is tethered by a rope of length $L = 17\text{ m}$ to one corner of an equilateral triangular platform whose sides are each $s = 14\text{ m}$ long on an open lawn.

> [!question]- Part 1. Find the primary sweep area $A_1$ around the tethered $60^\circ$ corner in $\text{m}^2$.
> **Hint**
>
> Exterior sweep angle is $360^\circ - 60^\circ = 300^\circ = 5\pi/3\text{ rad}$
>
> **Work**
>
> $A_1 = \frac{1}{2}(17)^2(5\pi/3) = 756.60\text{ m}^2$.
>
> **Answer:** $A_1 = 756.60$ m^2

> [!question]- Part 2. Find the total maximum grazing area $A_{\text{total}}$ including both wrap-around sectors in $\text{m}^2$.
> **Hint**
>
> Excess rope $r_{\text{ex}} = L - s$ sweeps $120^\circ = 2\pi/3\text{ rad}$ at each adjacent corner
>
> **Work**
>
> $r_{\text{ex}} = 17 - 14 = 3\text{ m}$; $A_{\text{wrap}} = 2 \cdot \frac{1}{2}(3)^2(2\pi/3) = 18.85\text{ m}^2$; $A_{\text{total}} = 756.60 + 18.85 = 775.45\text{ m}^2$.
>
> **Answer:** $A_total = 775.45$ m^2

### GM1P6

A thin metal sheet in the shape of a circular sector of diameter $D_s = 66\text{ cm}$ ($R_s = 33.0\text{ cm}$) and central angle $\theta = 168^\circ$ is rolled to form a right circular cone.

> [!question]- Part 1. Find the base radius $r$ and vertical altitude $h$ of the cone in cm.
> **Hint**
>
> $L = R_s$, $r = R_s(\theta^\circ / 360^\circ)$, and $h = \sqrt{L^2 - r^2}$
>
> **Work**
>
> $r = (33.0)(168/360) = 15.40\text{ cm}$; $h = \sqrt{(33.0)^2 - (15.40)^2} = 29.19\text{ cm}$.
>
> **Answer:** $r = 15.40$ cm; $h = 29.19$ cm

> [!question]- Part 2. Find the lateral surface area $A_L$ of the cone in $\text{cm}^2$.
> **Hint**
>
> $A_L = \pi r L$
>
> **Work**
>
> $A_L = \pi(15.40)(33.0) = 1,596.56\text{ cm}^2$.
>
> **Answer:** $A_L = 1,596.56$ cm^2

> [!question]- Part 3. Find the volume $V$ of the cone in $\text{cm}^3$.
> **Hint**
>
> $V = \frac{1}{3}\pi r^2 h$
>
> **Work**
>
> $V = \frac{1}{3}\pi(15.40)^2(29.19) = 7,248.52\text{ cm}^3$.
>
> **Answer:** $V = 7,248.52$ cm^3

### GM1P7

A frustum of a regular square pyramid has an upper base edge $b_1 = 11\text{ cm}$, a lower base edge $b_2 = 15\text{ cm}$, and a perpendicular altitude $h = 8\text{ cm}$.

> [!question]- Part 1. Find the volume $V$ of the frustum in $\text{cm}^3$.
> **Hint**
>
> $V = \frac{h}{3}(A_1 + A_2 + \sqrt{A_1 A_2})$ with $A_1 = b_1^2$ and $A_2 = b_2^2$
>
> **Work**
>
> $A_1 = 121\text{ cm}^2$, $A_2 = 225\text{ cm}^2$, so $V = \frac{ 8 }{3}(121 + 225 + \sqrt{ 121 \cdot 225 }) = 1,362.67\text{ cm}^3$.
>
> **Answer:** $V = 1,362.67$ cm^3

> [!question]- Part 2. Find the slant height $L$ (in cm) and lateral surface area $A_L$ (in $\text{cm}^2$).
> **Hint**
>
> $L = \sqrt{h^2 + ((b_2 - b_1)/2)^2}$ and $A_L = \frac{P_1 + P_2}{2} L$
>
> **Work**
>
> $L = \sqrt{ 8^2 + ((15 - 11)/2)^2} = 8.246\text{ cm}$; $A_L = \frac{4(11) + 4(15)}{2}(8.246) = 428.80\text{ cm}^2$.
>
> **Answer:** $L = 8.246$ cm; $A_L = 428.80$ cm^2

### GM1P8

A torus has a mean diameter of $D_m = 40\text{ cm}$ and a circular cross-section (tube) diameter of $d_t = 10\text{ cm}$.

> [!question]- Part 1. Find the surface area $A_s$ of the torus in $\text{cm}^2$.
> **Hint**
>
> Halve both diameters to get $R$ and $r$, then $A_s = 4\pi^2 R r$
>
> **Work**
>
> $R = 20.0\text{ cm}$, $r = 5.0\text{ cm}$, so $A_s = 4\pi^2(20.0)(5.0) = 3,947.84\text{ cm}^2$.
>
> **Answer:** $A_s = 3,947.84$ cm^2

> [!question]- Part 2. Find the volume $V$ of the torus in $\text{cm}^3$.
> **Hint**
>
> $V = 2\pi^2 R r^2$
>
> **Work**
>
> $V = 2\pi^2(20.0)(5.0)^2 = 9,869.60\text{ cm}^3$.
>
> **Answer:** $V = 9,869.60$ cm^3


## Terms

> [!question]- GM1T1. Triangle centers: centroid ($G$), orthocenter ($H$), incenter ($I$), and circumcenter ($O$)
> Centroid $G$ is the intersection of the medians (dividing each $2:1$ from the vertex); orthocenter $H$ is the intersection of the altitudes; incenter $I$ is the intersection of the interior angle bisectors (incircle center); circumcenter $O$ is the intersection of the perpendicular bisectors (circumcircle center).

> [!question]- GM1T2. Cyclic, tangential, and bicentric quadrilaterals
> A cyclic quadrilateral has all four vertices on one circle ($A+C = 180^\circ$). A tangential quadrilateral has one circle tangent to all four sides ($a+c = b+d = s$). A bicentric quadrilateral is both cyclic and tangential.

> [!question]- GM1T3. Apothem ($r$) of a regular polygon
> The perpendicular distance from the center of a regular polygon to any of its sides; it equals the radius of the polygon's inscribed circle.

> [!question]- GM1T4. Standard names for regular polygons with 7, 9, 10, 11, 12, 15, and 20 sides
> Heptagon (7), nonagon or enneagon (9), decagon (10), undecagon (11), dodecagon (12), pentadecagon (15), and icosagon (20).

> [!question]- GM1T5. Circular sector vs. circular segment (and sagitta $h$)
> A circular sector is bounded by two radii and an intercepted arc; a circular segment is bounded by a chord and its subtended arc, whose perpendicular height from the chord midpoint to the arc is the sagitta $h$.

> [!question]- GM1T6. Power-of-a-point segment relations for intersecting chords, two secants, and a tangent with a secant
> Intersecting chords inside: $ab = cd$. Two secants from outside point $P$: $(PC)(PB) = (PD)(PA)$. Tangent $PA$ and secant $PBC$ from outside point $P$: $(PA)^2 = (PC)(PB)$.

> [!question]- GM1T7. Convex polyhedron, Euler's formula, and the five Platonic solids
> A convex polyhedron is a 3D solid with flat polygonal faces satisfying $V - E + F = 2$. The five regular (Platonic) solids are the tetrahedron ($F=4$), hexahedron/cube ($6$), octahedron ($8$), dodecahedron ($12$), and icosahedron ($20$).

> [!question]- GM1T8. Truncated prism and cylindroid
> A truncated prism is a prism cut by an inclined plane non-parallel to its base (volume equals right cross-section $A_\perp$ times average edge length). A cylindroid is a cylinder with an elliptical cross-section.

> [!question]- GM1T9. Prismatoid and frustum
> A prismatoid is a solid whose vertices lie in two parallel planes separated by $h$, with end areas $A_1, A_2$ and mid-section $A_m$ at $h/2$. A frustum is the portion of a pyramid or cone between its base and a parallel cutting plane.

> [!question]- GM1T10. Spherical zone, spherical segment, spherical sector, lune, and wedge
> A spherical zone is the curved surface band between parallel planes; a spherical segment is the solid slice with its circular base(s); a spherical sector adds the inner cone to the sphere center; a lune is the surface between two great semicircles; a wedge is the solid enclosed by a lune.


## Theory check

> [!question]- GM1C1. Why can you not apply $A = \sqrt{abcd}$ to any four given quadrilateral side lengths?
> Four side lengths alone do not fix a quadrilateral's shape or area. The formula $A = \sqrt{abcd}$ holds only when the quadrilateral is both cyclic ($A+C = 180^\circ$) and tangential ($a+c = b+d$).

> [!question]- GM1C2. What is the fixed size ordering among altitude $h_a$, angle bisector $l_a$, and median $m_a$ to the same side, and how do $R$ and $r$ compare?
> For any triangle, $h_a \le l_a \le m_a$ (equality holds when $b = c$), and the circumradius is always at least twice the inradius: $R \ge 2r$.

> [!question]- GM1C3. What is the safest way to compute the wetted area of a horizontal pipe when the water depth exceeds the radius ($h > r$)?
> Compute the complementary dry minor segment at the top using $h_{\text{dry}} = 2r - h$ and subtract it from the full circle area ($A_{\text{wet}} = \pi r^2 - A_{\text{dry}}$), avoiding sign errors in the chord-height formula.

> [!question]- GM1C4. When a circular sector of radius $R_s$ is rolled into a right circular cone, why is $R_s$ the slant height $L$ instead of vertical height $h$, and why is $L \le r$ impossible?
> Rolling bends the sector's straight boundary radii along the cone's slanted generators, so $L = R_s$. Because $L^2 = r^2 + h^2$ in a right triangle, $L$ is the hypotenuse and must strictly exceed both $r$ and $h$.

> [!question]- GM1C5. In the prismatoidal formula $V = \frac{h}{6}(A_1 + A_2 + 4A_m)$, why is $A_m$ NOT the arithmetic average $\frac{A_1 + A_2}{2}$?
> Linear dimensions vary linearly with height, so cross-sectional area varies quadratically. You must average the linear dimensions (such as side length or radius) at $h/2$ first, then compute the area $A_m$.

> [!question]- GM1C6. If a right circular cone's radius increases by $20\%$ and its vertical height decreases by $10\%$, by what percentage does its volume change?
> Since $V \propto r^2 h$, the volume ratio is $(1.20)^2(0.90) = 1.44 \times 0.90 = 1.296$, which is a $29.6\%$ increase.

> [!question]- GM1C7. For an oblique prism, why does multiplying the base area $A_b$ by the slant edge length $L$ overstate the volume?
> The slant edge $L$ is longer than the perpendicular altitude $h = L\sin\alpha$. True volume is $V = A_b h = A_\perp L$, using either perpendicular altitude with base area or right cross-section with slant edge.

> [!question]- GM1C8. As the number of sides $n$ of a regular polygon grows, how do its inscribed and circumscribed areas approach $\pi r^2$, and which trig function belongs to each?
> The inscribed area $\frac{1}{2}nR^2\sin(360^\circ/n)$ approaches $\pi R^2$ from below (uses $\sin$), while the circumscribed area $nr^2\tan(180^\circ/n)$ approaches $\pi r^2$ from above (uses $\tan$).
