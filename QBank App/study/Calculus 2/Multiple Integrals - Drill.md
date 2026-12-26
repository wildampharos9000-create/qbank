---
type: drill-set
generated: drill_to_md
drill: calc2-multiple-integrals
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Multiple Integrals"
companion: "[[Multiple Integrals - Reviewer]]"
tags:
  - drill
---
# Multiple Integrals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Multiple Integrals - Reviewer]].

## Formulas from memory

> [!question]- MIF1. Fubini's Theorem for a continuous function $f(x, y)$ on a rectangle $R = [a, b] \times [c, d]$
> $$\iint_R f(x, y)\,dA = \int_a^b \int_c^d f(x, y)\,dy\,dx = \int_c^d \int_a^b f(x, y)\,dx\,dy$$

> [!question]- MIF2. Separable product shortcut for a double integral over constant limits $R = [a, b] \times [c, d]$
> $$\int_a^b \int_c^d g(x)h(y)\,dy\,dx = \left(\int_a^b g(x)\,dx\right)\left(\int_c^d h(y)\,dy\right)$$

> [!question]- MIF3. Iterated double integral setups for Type I ($dy\,dx$) and Type II ($dx\,dy$) plane regions
> Type I: $$\int_a^b \int_{g_1(x)}^{g_2(x)} f(x, y)\,dy\,dx$$ and Type II: $$\int_c^d \int_{h_1(y)}^{h_2(y)} f(x, y)\,dx\,dy$$

> [!question]- MIF4. Double integral in polar coordinates and the polar area formula for $r = r(\theta)$ on $[\alpha, \beta]$
> $$\iint_R f(x, y)\,dA = \int_\alpha^\beta \int_{r_1(\theta)}^{r_2(\theta)} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta$$ and $$A = \frac{1}{2}\int_\alpha^\beta \bigl[r(\theta)\bigr]^2\,d\theta$$

> [!question]- MIF5. 2D Change of Variables formula and the Jacobian determinant $\frac{\partial(x, y)}{\partial(u, v)}$ (including its inverse shortcut)
> $$\iint_R f(x, y)\,dx\,dy = \iint_S f\bigl(x(u, v), y(u, v)\bigr)\left|\frac{\partial(x, y)}{\partial(u, v)}\right|du\,dv$$ where $$\frac{\partial(x, y)}{\partial(u, v)} = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u} = \left[\frac{\partial(u, v)}{\partial(x, y)}\right]^{-1}$$

> [!question]- MIF6. Cylindrical coordinate equations and differential volume element $dV$
> $x = r\cos\theta$, $y = r\sin\theta$, $z = z$ ($r^2 = x^2 + y^2$), with $$dV = r\,dz\,dr\,d\theta$$

> [!question]- MIF7. Spherical coordinate equations (math convention $(\rho, \phi, \theta)$) and differential volume element $dV$
> $x = \rho\sin\phi\cos\theta$, $y = \rho\sin\phi\sin\theta$, $z = \rho\cos\phi$ ($x^2 + y^2 + z^2 = \rho^2$, $0 \le \phi \le \pi$, $0 \le \theta < 2\pi$), with $$dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$$

> [!question]- MIF8. Volume of a solid between $z = f_{\text{bot}}(x, y)$ and $z = f_{\text{top}}(x, y)$ over a 2D shadow $D$
> $$V = \iint_D \bigl[f_{\text{top}}(x, y) - f_{\text{bot}}(x, y)\bigr]\,dA = \iiint_E dV$$

> [!question]- MIF9. Mass $M$, first moments $M_y, M_x$, and center of mass $(\bar{x}, \bar{y})$ of a 2D lamina with density $\delta(x, y)$
> $$M = \iint_D \delta\,dA, \quad M_y = \iint_D x\delta\,dA, \quad M_x = \iint_D y\delta\,dA, \quad (\bar{x}, \bar{y}) = \left(\frac{M_y}{M},\; \frac{M_x}{M}\right)$$ (set $\delta = 1$ for geometric centroid).

> [!question]- MIF10. 2D moments of inertia $I_x, I_y, I_0$ and radius of gyration $k_x$ for a lamina with density $\delta(x, y)$
> $$I_x = \iint_D y^2\delta\,dA, \quad I_y = \iint_D x^2\delta\,dA, \quad I_0 = I_x + I_y = \iint_D (x^2 + y^2)\delta\,dA, \quad k_x = \sqrt{\frac{I_x}{M}}$$

> [!question]- MIF11. 3D moments of inertia $I_x, I_y, I_z$ for a solid $E$ with volume density $\delta(x, y, z)$
> $$I_x = \iiint_E (y^2 + z^2)\delta\,dV, \quad I_y = \iiint_E (x^2 + z^2)\delta\,dV, \quad I_z = \iiint_E (x^2 + y^2)\delta\,dV$$

> [!question]- MIF12. Surface area $S$ of a smooth graph $z = f(x, y)$ over a closed bounded region $D$
> $$S = \iint_D \sqrt{1 + \left(\frac{\partial z}{\partial x}\right)^2 + \left(\frac{\partial z}{\partial y}\right)^2}\,dA$$


## Problems with fresh numbers

### MIP1

Evaluate the rectangular iterated double integral $\displaystyle \int_0^{ 3 } \int_0^{ 4 } (6x + 1x^2 y)\,dy\,dx$.

> [!question]- Part 1. Find the exact numerical value of the double integral.
> **Hint**
>
> Integrate with respect to $y$ first while holding $x$ constant, then integrate the resulting polynomial in $x$ from $0$ to $3$.
>
> **Work**
>
> Inner $y$-integral: $\int_0^{ 4 } (6x + 1x^2 y)\,dy = 24.00x + 8.00x^2$. Outer $x$-integral: $\left[\frac{ 24.00 }{2}x^2 + \frac{ 8.00 }{3}x^3\right]_0^{ 3 } = 108.000 + 72.000 = 180.000$.
>
> **Answer:** $I = 180.000$

### MIP2

Consider the iterated integral $\displaystyle \int_0^{ 1.8 } \int_x^{ 1.8 } 4e^{ 1.25y^2}\,dy\,dx$, whose inner antiderivative has no elementary closed form.

> [!question]- Part 1. Reverse the order of integration and evaluate the integral.
> **Hint**
>
> The triangle $0 \le x \le y \le 1.8$ becomes $\int_0^{ 1.8 } \int_0^y 4e^{ 1.25y^2}\,dx\,dy$; then substitute $u = 1.25y^2$.
>
> **Work**
>
> Reversing to $dx\,dy$ gives $\int_0^{ 1.8 } 4y e^{ 1.25y^2}\,dy = \frac{ 4 }{2(1.25)}(e^{ 4.050 } - 1) = 90.2359$.
>
> **Answer:** $I = 90.2359$

### MIP3

Use polar coordinates ($dA = r\,dr\,d\theta$) to evaluate two standard board-format problems: (1) the total area enclosed by the four-leaved rose $r = 15\cos(2\theta)$, and (2) the Cartesian integral $\displaystyle \int_0^{ 4 } \int_0^{\sqrt{ 4^2 - x^2} } \sqrt{x^2 + y^2}\,dy\,dx$.

> [!question]- Part 1. Find the total area enclosed by $r = 15\cos(2\theta)$ in sq. units.
> **Hint**
>
> An even-$n$ rose $r = a\cos 2\theta$ has $4$ petals ($8$ half-petals on $[0, \pi/4]$), giving $A = \frac{1}{2}\pi a^2$.
>
> **Work**
>
> $A = 8\int_0^{\pi/4} \int_0^{ 15\cos 2\theta} r\,dr\,d\theta = \frac{1}{2}\pi(15)^2 = 353.429\text{ sq. units}$.
>
> **Answer:** $A = 353.429$ sq. units

> [!question]- Part 2. Evaluate $\displaystyle \int_0^{ 4 } \int_0^{\sqrt{ 4^2 - x^2} } \sqrt{x^2 + y^2}\,dy\,dx$ by converting to polar coordinates.
> **Hint**
>
> The region is the first-quadrant quarter-disk $0 \le r \le 4$, $0 \le \theta \le \pi/2$, and $\sqrt{x^2 + y^2}\,dA = r^2\,dr\,d\theta$.
>
> **Work**
>
> $I = \int_0^{\pi/2} \int_0^{ 4 } r^2\,dr\,d\theta = \frac{\pi}{2}\cdot\frac{ 4^3}{3} = 33.5103$.
>
> **Answer:** $I = 33.5103$

### MIP4

Let $R$ be the first-quadrant region bounded by the hyperbolas $xy = 2$ and $xy = 6$ and the rays $y = 2x$ and $y = 5x$.

> [!question]- Part 1. Use the change of variables $u = xy$ and $v = y/x$ to evaluate $\displaystyle \iint_R xy\,dA$.
> **Hint**
>
> Compute $\frac{\partial(u, v)}{\partial(x, y)} = 2v$, take the reciprocal $|J| = \frac{1}{2v}$, and integrate $\int_{ 2 }^{ 5 } \int_{ 2 }^{ 6 } \frac{u}{2v}\,du\,dv$.
>
> **Work**
>
> $\iint_R xy\,dA = \frac{1}{2}\left[\frac{u^2}{2}\right]_{ 2 }^{ 6 } \bigl[\ln v\bigr]_{ 2 }^{ 5 } = 8.000\ln(2.500) = 7.3303$.
>
> **Answer:** $I = 7.3303$

### MIP5

Solve two rectangular triple-integral problems: (1) evaluate $\displaystyle \int_{ 0 }^{ 2 } \int_0^{ 4 } \int_0^{ 2 } xyz^2\,dx\,dz\,dy$, and (2) find the volume of the first-octant tetrahedron bounded by $3x + 3y + 1z = 6$ and the three coordinate planes.

> [!question]- Part 1. Evaluate the box triple integral (watch the sign from the $y$-limits).
> **Hint**
>
> Factor the separable product over the constant limits: $\left(\int_{ 0 }^{ 2 } y\,dy\right)\left(\int_0^{ 4 } z^2\,dz\right)\left(\int_0^{ 2 } x\,dx\right)$.
>
> **Work**
>
> $I = \left(\frac{ 2^2 - (0)^2}{2}\right)\left(\frac{ 4^3}{3}\right)\left(\frac{ 2^2}{2}\right) = 85.333$.
>
> **Answer:** $I = 85.333$

> [!question]- Part 2. Find the volume of the first-octant tetrahedron in cu. units.
> **Hint**
>
> Integrate $z$ from $0$ to $(6 - 3x - 3y)/1$ over the $xy$-triangle, which simplifies to $V = \frac{1}{6}(\text{x-int})(\text{y-int})(\text{z-int}) = \frac{d^3}{6abc}$.
>
> **Work**
>
> $V = \frac{ 6^3}{6(3)(3)(1)} = 4.000\text{ cu. units}$.
>
> **Answer:** $V = 4.000$ cu. units

### MIP6

Compute two 3D solid volumes using cylindrical and spherical coordinates: (1) the solid bounded below by the paraboloid $z = 1(x^2 + y^2)$ and above by the plane $z = 6$, and (2) the solid inside the sphere $x^2 + y^2 + z^2 = 8^2$ and above the cone $z = \sqrt{x^2 + y^2}$.

> [!question]- Part 1. Find the volume inside the paraboloid below $z = 6$ in cu. units (cylindrical coordinates).
> **Hint**
>
> Set $r_{\max}^2 = 6/1$ and evaluate $V = \int_0^{2\pi} \int_0^{\sqrt{ 6/1 } } \int_{ 1r^2}^{ 6 } r\,dz\,dr\,d\theta = \frac{\pi h^2}{2k}$.
>
> **Work**
>
> $V_{\text{cyl}} = 2\pi \int_0^{\sqrt{ 6/1 } } r(6 - 1r^2)\,dr = \frac{\pi(6)^2}{2(1)} = 56.549\text{ cu. units}$.
>
> **Answer:** $V_cyl = 56.549$ cu. units

> [!question]- Part 2. Find the volume inside the sphere of radius $8$ and above the cone $z = \sqrt{x^2 + y^2}$ in cu. units (spherical coordinates).
> **Hint**
>
> The cone is $\phi = \pi/4$, so $V = \int_0^{2\pi} \int_0^{\pi/4} \int_0^{ 8 } \rho^2\sin\phi\,d\rho\,d\phi\,d\theta = \frac{\pi a^3}{3}(2 - \sqrt{2})$.
>
> **Work**
>
> $V_{\text{sph}} = (2\pi)\left(1 - \frac{\sqrt{2}}{2}\right)\left(\frac{ 8^3}{3}\right) = 314.078\text{ cu. units}$.
>
> **Answer:** $V_sph = 314.078$ cu. units

### MIP7

Consider the first-quadrant plane region $D$ bounded by the parabola $y = 12.50 - 2x^2$, the $x$-axis, and the $y$-axis (so $0 \le x \le 2.5$).

> [!question]- Part 1. Find the geometric centroid coordinates $(\bar{x}, \bar{y})$ using double integrals ($\delta = 1$).
> **Hint**
>
> Evaluate $A = \int_0^{ 2.5 } (12.50 - 2x^2)\,dx = \frac{2}{3}ah$, $M_y = \iint x\,dA = \frac{1}{4}a^2 h$, and $M_x = \iint y\,dA = \frac{4}{15}ah^2$.
>
> **Work**
>
> $A = \frac{2}{3}(2.5)(12.50) = 20.833$, $\bar{x} = \frac{3}{8}(2.5) = 0.938$, and $\bar{y} = \frac{2}{5}(12.50) = 5.000$.
>
> **Answer:** $x_bar = 0.9375$; $y_bar = 5.000$

> [!question]- Part 2. Find the area moment of inertia $I_x = \iint_D y^2\,dA$ about the $x$-axis.
> **Hint**
>
> Integrate $\int_0^{ 2.5 } \int_0^{ 12.50 - 2x^2} y^2\,dy\,dx = \frac{1}{3}\int_0^{ 2.5 } (12.50 - 2x^2)^3\,dx = \frac{16}{105}ah^3$.
>
> **Work**
>
> $I_x = \frac{16}{105}(2.5)(12.50)^3 = 744.048$.
>
> **Answer:** $I_x = 744.048$

### MIP8

Find the surface area of the portion of the circular paraboloid $z = 2(x^2 + y^2)$ that lies below the horizontal plane $z = 2$.

> [!question]- Part 1. Calculate the surface area $S$ in sq. units.
> **Hint**
>
> Here $f_x = 2kx$, $f_y = 2ky$, so $\sqrt{1 + f_x^2 + f_y^2} = \sqrt{1 + 4k^2 r^2}$. Integrate in polar coordinates over $0 \le r \le \sqrt{ 2/2 }$, $0 \le \theta \le 2\pi$.
>
> **Work**
>
> Let $u = 1 + 4k^2 r^2$ ($u$ runs from $1$ to $1 + 4(2)(2) = 17.00$): $S = \frac{\pi}{6(2)^2}\bigl(17.00^{3/2} - 1\bigr) = 9.044\text{ sq. units}$.
>
> **Answer:** $S = 9.044$ sq. units


## Terms

> [!question]- MIT1. Double integral ($\iint_R f(x, y)\,dA$)
> The limit of the double Riemann sum over a bounded region $R$ as the subrectangle mesh shrinks to zero; it equals the signed volume between $z = f(x, y)$ and the $xy$-plane.

> [!question]- MIT2. Iterated integration
> Evaluating a multiple integral one variable at a time from the inside out while holding all outer variables constant, reversing partial differentiation.

> [!question]- MIT3. Fubini's Theorem
> For a continuous function $f(x, y)$ on a closed rectangle $[a, b] \times [c, d]$, both orders of iterated integration ($dy\,dx$ and $dx\,dy$) produce the exact same value.

> [!question]- MIT4. Type I (vertically simple) region
> A 2D region bounded between a bottom curve $y = g_1(x)$ and a top curve $y = g_2(x)$ over a constant interval $a \le x \le b$, integrated in $dy\,dx$ order.

> [!question]- MIT5. Type II (horizontally simple) region
> A 2D region bounded between a left curve $x = h_1(y)$ and a right curve $x = h_2(y)$ over a constant interval $c \le y \le d$, integrated in $dx\,dy$ order.

> [!question]- MIT6. Reversing the order of integration
> Swapping $dy\,dx$ and $dx\,dy$ by sketching the region $D$ and reslicing it perpendicularly, used when the inner antiderivative has no elementary closed form.

> [!question]- MIT7. Jacobian determinant ($\frac{\partial(x, y)}{\partial(u, v)}$)
> The determinant of first partial derivatives of a coordinate transformation, whose absolute value measures local area (2D) or volume (3D) magnification.

> [!question]- MIT8. Cylindrical coordinates $(r, \theta, z)$
> 3D coordinates extending 2D polar coordinates $(r, \theta)$ straight along the $z$-axis ($dV = r\,dz\,dr\,d\theta$), suited to cylinders, paraboloids, and cones about the $z$-axis.

> [!question]- MIT9. Spherical coordinates $(\rho, \phi, \theta)$ (math convention)
> 3D coordinates locating a point by distance $\rho \ge 0$ from the origin, colatitude $\phi \in [0, \pi]$ downward from the $+z$-axis, and azimuth $\theta \in [0, 2\pi)$ from the $+x$-axis.

> [!question]- MIT10. Lamina and radius of gyration ($k$)
> A lamina is a thin flat plate occupying $D$ with surface mass density $\delta(x, y)$; its radius of gyration $k_x = \sqrt{I_x / M}$ is the equivalent distance from the axis producing the same moment of inertia.


## Theory check

> [!question]- MIC1. Why is it always wrong to reverse $\int_0^1 \int_x^1 f(x, y)\,dy\,dx$ by mechanically swapping the limits to $\int_x^1 \int_0^1 f(x, y)\,dx\,dy$?
> Outer limits of a definite multiple integral must always be constants; leaving $x$ in the outer limits makes the final answer depend on $x$ instead of a number. You must sketch $D$ and reslice it ($0 \le y \le 1$, $0 \le x \le y$).

> [!question]- MIC2. Why does the polar area element $dA = r\,dr\,d\theta$ require the extra factor of $r$?
> A polar subrectangle has radial thickness $dr$ and arc width $r\,d\theta$ (since $d\theta$ is dimensionless radians, not length); multiplying gives area $dA = r\,dr\,d\theta$, which is also the Jacobian $\left|\frac{\partial(x,y)}{\partial(r,\theta)}\right| = r$.

> [!question]- MIC3. Why does integrating $r = 2(\sin\theta + \cos\theta)$ over $[0, 2\pi]$ double the true area, whereas $r = 8\cos 2\theta$ needs a full $2\pi$ span?
> A circle through the pole like $r = 2(\sin\theta + \cos\theta)$ completes one full traversal in a period of $\pi$ (so $[0, 2\pi]$ traces it twice). By contrast, an even-$n$ rose $r = a\cos(2\theta)$ has $2n = 4$ petals traced once over $2\pi$.

> [!question]- MIC4. What is the geometric difference between $r^2 = 16\cos\theta$ and the lemniscate $r^2 = 2a^2\cos 2\theta$ when setting polar area limits?
> For $r^2 = 16\cos\theta$, $\cos\theta \ge 0$ holds only on $[-\pi/2, \pi/2]$, forming a single loop. For $r^2 = 2a^2\cos 2\theta$, $\cos 2\theta \ge 0$ holds on two opposite intervals, forming two symmetric loops.

> [!question]- MIC5. If you compute $\frac{\partial(u, v)}{\partial(x, y)} = -3$ for a substitution $u(x, y), v(x, y)$, what factor multiplies $du\,dv$ inside the transformed integral?
> You must take both the reciprocal and the absolute value: $\left|\frac{\partial(x, y)}{\partial(u, v)}\right| = \left|-\frac{1}{3}\right| = \frac{1}{3}$, because area scaling is always positive.

> [!question]- MIC6. Why is a circular cylinder $x^2 + y^2 \le R^2$, $0 \le z \le H$ much faster to integrate in cylindrical coordinates than in spherical coordinates?
> In cylindrical coordinates all three limits are constants ($0 \le \theta \le 2\pi$, $0 \le r \le R$, $0 \le z \le H$). In spherical coordinates the upper $\rho$-limit switches from $\rho = H\sec\phi$ on the flat top to $\rho = R\csc\phi$ on the side wall, forcing a split at $\phi = \arctan(R/H)$.

> [!question]- MIC7. Why does 3D moment of inertia about the $x$-axis use $(y^2 + z^2)\delta\,dV$ instead of $y^2\delta\,dV$?
> In 3D space, the perpendicular distance from a point $(x, y, z)$ to the $x$-axis is $\sqrt{y^2 + z^2}$, so its square is $y^2 + z^2$. A 2D lamina in the $xy$-plane reduces to $y^2$ only because $z = 0$ everywhere on the plate.

> [!question]- MIC8. How does the math convention $(\rho, \phi, \theta)$ differ from the physics/ISO convention $(r, \theta, \phi)$ in spherical integrals, and how do you avoid mixing them up?
> Math uses $\phi \in [0, \pi]$ from the $+z$-axis and $\theta \in [0, 2\pi)$ in the $xy$-plane, while physics/ISO swaps $\theta$ and $\phi$. Always check which angle spans $[0, \pi]$: that colatitude angle is the one inside $\sin(\cdot)$ in $dV$.
