---
type: drill-set
generated: drill_to_md
drill: calc2-applications-of-integration
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Applications of Integration"
companion: "[[Applications of Integration - Reviewer]]"
tags:
  - drill
---
# Applications of Integration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Applications of Integration - Reviewer]].

## Formulas from memory

> [!question]- AOI1F1. Plane area between two curves using vertical ($dx$) and horizontal ($dy$) differential strips
> Vertical strip: $$A = \int_a^b (y_U - y_L)\,dx$$ Horizontal strip: $$A = \int_c^d (x_R - x_L)\,dy$$ where $y_U \ge y_L$ and $x_R \ge x_L$ across the interval (sq. units).

> [!question]- AOI1F2. Disk and Washer (Circular Ring) volume formulas for a strip perpendicular to the axis of revolution
> Disk: $$V = \pi \int_a^b [R(u)]^2\,du$$ Washer: $$V = \pi \int_a^b \left([R(u)]^2 - [r(u)]^2\right) du$$ where $R(u)$ and $r(u)$ are the outer and inner perpendicular distances from the axis of revolution (cu. units).

> [!question]- AOI1F3. Cylindrical Shell volume formula for a strip parallel to the axis of revolution
> $$V = 2\pi \int_a^b r(u)\,h(u)\,du$$ where $r(u) \ge 0$ is the perpendicular distance from the strip to the axis of revolution and $h(u)$ is the strip length (cu. units).

> [!question]- AOI1F4. Volume of a solid with known cross-sections $A(x)$, plus $A(s)$ for a square, equilateral triangle, and semicircle of chord $s$
> $$V = \int_a^b A(x)\,dx$$ with $A_{\text{sq}} = s^2$, $A_{\text{eq. tri}} = \dfrac{\sqrt{3}}{4}s^2$, and $A_{\text{semi}} = \dfrac{\pi}{8}s^2$ (for diameter $s$).

> [!question]- AOI1F5. Arc length of a smooth plane curve in Cartesian coordinates ($dx$ and $dy$ forms)
> $$s = \int_{x_1}^{x_2} \sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx = \int_{y_1}^{y_2} \sqrt{1 + \left(\frac{dx}{dy}\right)^2}\,dy$$

> [!question]- AOI1F6. Exact closed-form arc length of a symmetric parabolic segment with span $b$ and central rise $a$
> $$L = \frac{C}{2} + \frac{b^2}{8a}\ln\left(\frac{4a + C}{b}\right), \qquad C = \sqrt{16a^2 + b^2}$$

> [!question]- AOI1F7. Surface area of revolution of a smooth plane arc about an axis
> $$S = 2\pi \int r\,ds$$ where $r \ge 0$ is the perpendicular distance from the curve to the axis ($|y - k|$ about $y = k$, or $|x - k|$ about $x = k$) and $ds = \sqrt{1 + (y')^2}\,dx$ or $\sqrt{1 + (x')^2}\,dy$.

> [!question]- AOI1F8. Work done stretching a Hooke's Law spring from deformation $x_1$ to $x_2$
> $$W = \int_{x_1}^{x_2} kx\,dx = \frac{1}{2}k\left(x_2^2 - x_1^2\right)$$ where $k$ is the spring modulus ($\text{N/m}$ or $\text{lb/in}$) and $x = L - L_0$ is measured from the unstressed natural length $L_0$.

> [!question]- AOI1F9. Work done pumping liquid out of a tank (slice integral, centroid shortcut, and full rim-discharge cylinder/cone/hemisphere shortcuts)
> $$W = \gamma \int_a^b A(y)(y_{\text{out}} - y)\,dy = \gamma V_{\text{liq}} \bar{d}$$ Full rim-discharge shortcuts: cylinder $\frac{1}{2}\pi\gamma r^2 h^2$, inverted cone $\frac{1}{12}\pi\gamma r^2 h^2$, hemisphere $\frac{1}{4}\pi\gamma r^4$.

> [!question]- AOI1F10. Hydrostatic fluid force on a submerged vertical plane plate (horizontal strip integral and centroid shortcut)
> $$F = \gamma \int_a^b h(y)\,w(y)\,dy = \gamma\,\bar{h}\,A$$ where $\gamma$ is liquid specific weight ($9.81\text{ kN/m}^3$ or $62.4\text{ lb/ft}^3$ for water), $A$ is plate area, and $\bar{h}$ is the vertical depth of the centroid below the free surface.

> [!question]- AOI1F11. First and Second Theorems of Pappus-Guldinus and the perpendicular distance to an oblique line $Ax + By + C = 0$
> First (surface area): $$S = 2\pi\bar{r}L$$ Second (volume): $$V = 2\pi\bar{r}A$$ Distance from centroid $(x_0, y_0)$ to $Ax + By + C = 0$: $$\bar{r} = d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$$

> [!question]- AOI1F12. Vertical-strip moments of inertia ($I_x, I_y$ on $0 \le y \le y(x)$), Parallel-Axis Theorem, and radius of gyration
> Vertical strip touching $x$-axis: $$I_x = \frac{1}{3}\int y^3\,dx, \qquad I_y = \int x^2 y\,dx$$ Parallel-Axis Theorem: $$I = \bar{I} + A d^2$$ Radius of gyration: $$k = \sqrt{\frac{I}{A}}$$


## Problems with fresh numbers

### AOI1P1

Find the plane area bounded by the parabola $x = y^2$ and the line $x = 4.0y + 5.00$ using horizontal ($dy$) strips.

> [!question]- Part 1. Compute the bounded area $A$ in sq. units.
> **Hint**
>
> Solve $y^2 = by + c$ for the intersection ordinates $y_1$ and $y_2$, then integrate $A = \int_{y_1}^{y_2} (by + c - y^2)\,dy = \frac{(y_2 - y_1)^3}{6}$.
>
> **Work**
>
> Intersections: $y^2 - 4.0y - 5.00 = 0$ gives $y_1 = -1.0$ and $y_2 = 5.0$. With $x_R = 4.0y + 5.00$ and $x_L = y^2$: $A = \int_{-1.0}^{5.0} (4.0y + 5.00 - y^2)\,dy = \frac{(5.0 - (-1.0))^3}{6} = 36.00\text{ sq. units}$.
>
> **Answer:** $A = 36.00$ sq. units

### AOI1P2

The region bounded by $y = 3x^2 + 2$ and the $x$-axis from $x = 0$ to $x = 2.0$ is rotated about the vertical line $x = -2$.

> [!question]- Part 1. Find the volume $V$ generated in cu. units using the Cylindrical Shell method.
> **Hint**
>
> The region lies to the right of $x = -k$, so shell radius is $r(x) = x - (-k) = x + k$ and $V = 2\pi \int_0^b (x + k)(ax^2 + c)\,dx$.
>
> **Work**
>
> $V = 2\pi \int_0^{2.0} (x + 2)(3x^2 + 2)\,dx = 2\pi\left[\frac{3x^4}{4} + \frac{3(2)x^3}{3} + \frac{2x^2}{2} + 2(2)x\right]_0^{2.0} = 251.33\text{ cu. units}$.
>
> **Answer:** $V = 251.33$ cu. units

### AOI1P3

A parabolic automobile headlight reflector is $18\text{ cm}$ in diameter across its open rim and $9.0\text{ cm}$ deep.

> [!question]- Part 1. Find the curved surface area $S$ of the reflector in $\text{cm}^2$.
> **Hint**
>
> Place the vertex at $(0,0)$ with $y = \frac{h}{R^2}x^2$ ($R = D/2$), then revolve about the $y$-axis: $S = 2\pi \int_0^R x\sqrt{1 + (y')^2}\,dx = \frac{\pi R^4}{6h^2}\left[\left(1 + \frac{4h^2}{R^2}\right)^{3/2} - 1\right]$.
>
> **Work**
>
> Rim radius $R = 18/2 = 9.0\text{ cm}$. With $y = \frac{9.0}{9.0^2}x^2$ and $u = 1 + \frac{4(9.0)^2}{9.0^4}x^2$, the upper limit is $u(R) = 5.0000$. Thus $S = \frac{\pi (9.0)^4}{6(9.0)^2}(5.0000^{3/2} - 1) = 431.76\text{ cm}^2$.
>
> **Answer:** $S = 431.76$ cm^2

### AOI1P4

A spring has a natural length of $15\text{ cm}$. A force of $15\text{ N}$ holds it stretched at a total length of $19\text{ cm}$.

> [!question]- Part 1. Find the spring modulus $k$ in $\text{N/m}$.
> **Hint**
>
> Subtract the natural length first: $x_{\text{hold}} = (L_h - L_0)/100$ in meters, then $k = F_h / x_{\text{hold}}$.
>
> **Work**
>
> $x_{\text{hold}} = (19 - 15)/100 = 4\times 10^{-2}\text{ m}$, so $k = 15 / (4/100) = 375.0\text{ N/m}$.
>
> **Answer:** $k = 375.0$ N/m

> [!question]- Part 2. Find the work $W$ in $\text{N}\cdot\text{m}$ required to stretch the spring from a total length of $19\text{ cm}$ to $23\text{ cm}$.
> **Hint**
>
> Convert stretches $x_1 = L_1 - L_0$ and $x_2 = L_2 - L_0$ to meters, then compute $W = \frac{1}{2}k(x_2^2 - x_1^2)$.
>
> **Work**
>
> $x_1 = 4\text{ cm}$, $x_2 = 8\text{ cm}$. $W = \frac{1}{2}(375.0)\left[(8/100)^2 - (4/100)^2\right] = 0.900\text{ N}\cdot\text{m}$.
>
> **Answer:** $W = 0.9000$ N*m

### AOI1P5

An inverted conical tank $4\text{ m}$ high with a top radius of $2.5\text{ m}$ is completely filled with a liquid of density $\rho = 850\text{ kg/m}^3$. All the liquid is pumped to a discharge point $4\text{ m}$ above the top rim ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the total pumping work $W$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> Convert density to specific weight $\gamma = \rho g / 1000\text{ kN/m}^3$. For a full inverted cone, $V = \frac{1}{3}\pi R^2 H$ and the centroid sits $H/4$ below the rim, so $\bar{d} = H/4 + h_{\text{above}}$ and $W = \gamma V \bar{d}$.
>
> **Work**
>
> $\gamma = (850)(9.81)/1000 = 8.3385\text{ kN/m}^3$, $V = \frac{1}{3}\pi(2.5)^2(4) = 26.180\text{ m}^3$, $\bar{d} = 4/4 + 4 = 5.00\text{ m}$. $W = (8.3385)(26.180)(5.00) = 1,091.51\text{ kN}\cdot\text{m}$.
>
> **Answer:** $W = 1,091.51$ kN*m

### AOI1P6

The vertical end plate of a trough is a parabolic segment $7\text{ ft}$ wide across its flat top and $5.5\text{ ft}$ deep. The trough is completely full of a liquid with specific weight $\gamma = 62.4\text{ lb/ft}^3$.

> [!question]- Part 1. Find the total hydrostatic fluid force $F$ on one end plate in $\text{lb}$.
> **Hint**
>
> Use $F = \gamma \bar{h} A$ with parabolic segment area $A = \frac{2}{3}bH$ and centroid depth $\bar{h} = \frac{2}{5}H$ below the top surface (equivalently $F = \frac{4}{15}\gamma b H^2$).
>
> **Work**
>
> $A = \frac{2}{3}(7)(5.5) = 25.667\text{ ft}^2$ and $\bar{h} = \frac{2}{5}(5.5) = 2.20\text{ ft}$. Thus $F = (62.4)(2.20)(25.667) = 3,523.5\text{ lb}$.
>
> **Answer:** $F = 3,523.5$ lb

### AOI1P7

A circle with center $(2, 2)$ and radius $r = 4$ is revolved completely about the oblique line $3x + 4y - 45 = 0$.

> [!question]- Part 1. Find the perpendicular distance $d$ from the circle's center to the axis of revolution.
> **Hint**
>
> Use the point-to-line distance formula $d = \frac{|3h + 4k - C|}{\sqrt{3^2 + 4^2}}$.
>
> **Work**
>
> $d = \frac{|3(2) + 4(2) - 45|}{\sqrt{3^2 + 4^2}} = \frac{|3(2) + 4(2) - 45|}{5} = 6.20\text{ units}$.
>
> **Answer:** $d = 6.200$ units

> [!question]- Part 2. Using the Second Theorem of Pappus-Guldinus, find the torus volume $V$ generated in cu. units.
> **Hint**
>
> $V = 2\pi d A$ where $A = \pi r^2$.
>
> **Work**
>
> $A = \pi(4)^2 = 50.27$ sq. units, so $V = 2\pi(6.20)(50.27) = 1,958.13\text{ cu. units}$.
>
> **Answer:** $V = 1,958.13$ cu. units

### AOI1P8

A triangle has base $b = 12\text{ cm}$ and altitude $h = 9.6\text{ cm}$.

> [!question]- Part 1. Find its centroidal moment of inertia $\bar{I}_x$ about the axis parallel to the base (in $\text{cm}^4$).
> **Hint**
>
> For a triangle of base $b$ and height $h$, $\bar{I}_x = \frac{bh^3}{36}$.
>
> **Work**
>
> $\bar{I}_x = \frac{(12)(9.6)^3}{36} = 294.91\text{ cm}^4$.
>
> **Answer:** $I_c = 294.91$ cm^4

> [!question]- Part 2. Find its moment of inertia $I_{\text{vertex}}$ about a line through its vertex parallel to the base (in $\text{cm}^4$).
> **Hint**
>
> Shift from the centroidal axis by $d = \frac{2}{3}h$: $I_{\text{vertex}} = \bar{I}_x + A(2h/3)^2 = \frac{bh^3}{4}$.
>
> **Work**
>
> $I_{\text{vertex}} = \frac{bh^3}{36} + \frac{bh}{2}\left(\frac{2h}{3}\right)^2 = \frac{(12)(9.6)^3}{4} = 2,654.21\text{ cm}^4$.
>
> **Answer:** $I_vertex = 2,654.21$ cm^4

> [!question]- Part 3. Find its centroidal radius of gyration $k_c$ in $\text{cm}$.
> **Hint**
>
> $k_c = \sqrt{\bar{I}_x / A}$ where $A = \frac{1}{2}bh$.
>
> **Work**
>
> $A = \frac{1}{2}(12)(9.6) = 57.60\text{ cm}^2$, so $k_c = \sqrt{294.91/57.60} = 2.263\text{ cm}$.
>
> **Answer:** $k_c = 2.263$ cm


## Terms

> [!question]- AOI1T1. Signed definite integral vs. geometric plane area
> The definite integral $\int_a^b f(x)\,dx$ nets positive area above the $x$-axis against negative area below it; geometric plane area integrates $|f(x)|$ piece by piece so every region contributes positively.

> [!question]- AOI1T2. Washer (circular ring) method
> A volume-of-revolution method using strips perpendicular to the rotation axis when a gap separates the region from the axis, sweeping annular slices of volume $dV = \pi(R^2 - r^2)\,du$.

> [!question]- AOI1T3. Cylindrical shell method
> A volume-of-revolution method using strips parallel to the rotation axis, sweeping thin hollow cylinders of circumference $2\pi r$, height $h$, and thickness $du$ ($dV = 2\pi r h\,du$).

> [!question]- AOI1T4. Catenary
> The hyperbolic cosine curve $y = a\cosh(x/a)$ formed by a uniform flexible cable or chain hanging freely under its own weight between two supports.

> [!question]- AOI1T5. Catenoid
> The surface of revolution generated by rotating a catenary about its symmetry axis; it is the only non-planar minimal surface of revolution.

> [!question]- AOI1T6. Spring modulus (stiffness $k$) in Hooke's Law
> The constant of proportionality $k = F/x$ ($\text{N/m}$, $\text{N/mm}$, or $\text{lb/in}$) relating elastic restoring force $F$ to deformation $x = L - L_0$ measured from natural length $L_0$.

> [!question]- AOI1T7. Specific weight ($\gamma$) vs. mass density ($\rho$)
> Mass density $\rho$ is mass per unit volume ($1000\text{ kg/m}^3$ for water), whereas specific weight $\gamma = \rho g$ is weight force per unit volume ($9.81\text{ kN/m}^3 = 9810\text{ N/m}^3$ or $62.4\text{ lb/ft}^3$ for water).

> [!question]- AOI1T8. Centroid of a plane area
> The geometric balance point $(\bar{x}, \bar{y})$ of a homogeneous plane region, obtained by dividing the first moments of area ($M_y, M_x$) by total area $A$.

> [!question]- AOI1T9. Second moment of area (area moment of inertia)
> The integral $I_x = \int y^2\,dA$ or $I_y = \int x^2\,dA$ (units $\text{cm}^4$ or $\text{m}^4$) measuring how a cross-section's area is distributed relative to an axis; it governs beam bending stiffness and column buckling.

> [!question]- AOI1T10. Radius of gyration ($k$)
> The distance $k = \sqrt{I/A}$ from a reference axis at which the entire plane area could be concentrated without changing its second moment of area $I$ about that axis.


## Theory check

> [!question]- AOI1C1. Why is $\int_0^{2\pi} \sin x\,dx = 0$ wrong when a problem asks for the total area bounded by $y = \sin x$ and the $x$-axis on $[0, 2\pi]$?
> The unsplit integral computes net signed area, so the $+2$ arch on $[0, \pi]$ cancels the $-2$ arch on $[\pi, 2\pi]$. Geometric area requires splitting at $x = \pi$ and integrating $|\sin x|$, giving $2 + 2 = 4$ sq. units.

> [!question]- AOI1C2. Why does $\pi \int_0^1 (x - x^2)^2\,dx$ give the wrong volume when revolving the region between $y = x$ and $y = x^2$ about the $x$-axis?
> Because $(R - r)^2 \neq R^2 - r^2$. A washer slice has area $\pi(R^2 - r^2) = \pi(x^2 - x^4)$ (giving $2\pi/15$), whereas $\pi(x - x^2)^2$ revolves the height as a solid disk and underestimates by a factor of $4$ ($\pi/30$).

> [!question]- AOI1C3. How do you write the positive shell or disk radius when revolving a region about a shifted axis $x = k$ or $y = k$?
> Always subtract `(larger coordinate) - (smaller coordinate)`: use $x - k$ if the strip lies right of $x = k$, $k - x$ if left of $x = k$, $y - k$ if above $y = k$, and $k - y$ if below $y = k$.

> [!question]- AOI1C4. Why is $P = 2\pi\sqrt{(a^2 + b^2)/2}$ not exact for an ellipse perimeter, and when should you switch $dx \leftrightarrow dy$ in an arc length integral?
> That radical is Euler's upper-bound approximation (the true perimeter is the complete elliptic integral $4a\int_0^{\pi/2}\sqrt{1 - e^2\sin^2\theta}\,d\theta$). Switch $dx \leftrightarrow dy$ whenever $dy/dx$ blows up at a vertical tangent so the integrand stays bounded.

> [!question]- AOI1C5. Why is $2\pi \int r\,dx$ wrong for surface area of revolution, and what surface area is keyed when a closed rectangle revolves about one of its sides?
> Surface area requires the sloped frustum band $2\pi r\,ds$ with $ds = \sqrt{1 + (y')^2}\,dx$; omitting the radical collapses the band to a flat ring. For a closed rectangle revolved about one side, board keys use the total cylinder surface area (lateral plus both circular end caps).

> [!question]- AOI1C6. Why is stretching a $10\text{ in}$ spring from $13\text{ in}$ to $15\text{ in}$ equal to $\frac{1}{2}k(5^2 - 3^2)$ rather than $\frac{1}{2}k(5 - 3)^2$, and how do 'first $20\text{ m}$' and 'last $20\text{ m}$' differ in cable winding?
> At $13\text{ in}$ the spring already carries $3k$ tension, so the work is the trapezoidal area from $x_1 = 3$ to $x_2 = 5$, not from zero force. Winding the first $20\text{ m}$ of a $60\text{ m}$ cable lifts $60\text{ m} \to 40\text{ m}$ (avg. $50\text{ m}$), whereas the last $20\text{ m}$ lifts $20\text{ m} \to 0\text{ m}$ (avg. $10\text{ m}$).

> [!question]- AOI1C7. Why can a vertical strip $dA = y\,dx$ use $dI_y = x^2 y\,dx$ directly for $I_y$, while $I_x$ requires $dI_x = \frac{1}{3}y^3\,dx$ instead of $y_c^2\,dA$?
> All points on a thin vertical strip share the same $x$ (its own centroidal $I_y$ is negligible $O(dx^3)$), but along $y$ the strip spans $0$ to $y$, so its own centroidal inertia $\frac{1}{12}y^3\,dx$ adds to $A(y/2)^2 = \frac{1}{4}y^3\,dx$ to yield $\frac{1}{3}y^3\,dx$.

> [!question]- AOI1C8. Why is $I_{\text{vertex}} = I_{\text{base}} + A h^2$ wrong for a triangle of base $b$ and height $h$?
> The Parallel-Axis Theorem $I = \bar{I} + A d^2$ must always start from the centroidal axis $\bar{I}$, never from a non-centroidal axis like the base. Starting from $\bar{I} = bh^3/36$ with $d = 2h/3$ gives $I_{\text{vertex}} = bh^3/4$, not $\frac{7}{12}bh^3$.
