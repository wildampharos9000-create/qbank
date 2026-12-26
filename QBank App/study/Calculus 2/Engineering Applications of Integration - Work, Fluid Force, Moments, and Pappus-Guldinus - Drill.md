---
type: drill-set
generated: drill_to_md
drill: calc2-engineering-applications-of
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus"
companion: "[[Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus - Reviewer]]"
tags:
  - drill
---
# Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus - Reviewer]].

## Formulas from memory

> [!question]- EAI1F1. Work done by a variable force $F(x)$ on $[a, b]$ and by a Hooke's Law spring stretched from deformation $x_1$ to $x_2$
> $$W = \int_a^b F(x)\,dx, \qquad W_{\text{spring}} = \int_{x_1}^{x_2} kx\,dx = \frac{1}{2}k(x_2^2 - x_1^2)$$ where $x = L - L_0$ is measured from natural length $L_0$.

> [!question]- EAI1F2. Work to pump a liquid of specific weight $\gamma$ from elevation $a$ to $b$ up to outlet $y_{\text{out}}$ (slice integral and centroidal shortcut)
> $$W = \gamma\int_a^b A(y)(y_{\text{out}} - y)\,dy = \gamma V_{\text{liq}}\bar{d}, \qquad \bar{d} = y_{\text{out}} - \bar{y}$$ with $\gamma_w = 9.81\text{ kN/m}^3$ or $62.4\text{ lb/ft}^3$.

> [!question]- EAI1F3. Closed-form rim-discharge pumping work for a full cylinder ($r, h$), full inverted cone ($r, h$), and full hemisphere ($r$)
> Cylinder: $W = \frac{1}{2}\pi\gamma r^2 h^2$; inverted cone: $W = \frac{1}{12}\pi\gamma r^2 h^2$; full hemisphere: $W = \frac{1}{4}\pi\gamma r^4$.

> [!question]- EAI1F4. Work to hoist a heavy cable (linear weight $w$, remaining hanging length $L(x)$, end load $P$) and a leaking load $w(y)$ over height $H$
> $$W_{\text{cable}} = \int_{x_1}^{x_2}[P + wL(x)]\,dx, \qquad W_{\text{leak}} = \int_0^H w(y)\,dy$$

> [!question]- EAI1F5. Hydrostatic force on a submerged plane surface (centroid shortcut and inclined-plate strip integral at angle $\theta$)
> $$F = \gamma\bar{h}A = \gamma\sin\theta\int_{s_1}^{s_2} s\,w(s)\,ds$$ where $\bar{h}$ is the vertical centroid depth below the free surface.

> [!question]- EAI1F6. Center of pressure on an inclined submerged plane gate ($s_{\text{cp}}$) and on a vertical gate ($h_{\text{cp}}$)
> $$s_{\text{cp}} = \bar{s} + \frac{\bar{I}_x}{\bar{s}A}, \qquad h_{\text{cp}} = \bar{h} + \frac{\bar{I}_x}{\bar{h}A}$$ where $\bar{I}_x$ is the centroidal moment of inertia ($bh^3/12$ for a rectangle).

> [!question]- EAI1F7. First moments ($M_y, M_x$) and centroid coordinates ($\bar{x}, \bar{y}$) of a plane lamina using vertical strips from $y_L$ to $y_U$
> $$M_y = \int_a^b x(y_U - y_L)\,dx, \quad M_x = \frac{1}{2}\int_a^b (y_U^2 - y_L^2)\,dx, \quad \bar{x} = \frac{M_y}{A}, \quad \bar{y} = \frac{M_x}{A}$$

> [!question]- EAI1F8. Centroid distance from the flat diameter for a semicircular plate (area), a quarter-circle plate, and a semicircular wire arc of radius $r$
> Semicircle area: $\bar{y} = \frac{4r}{3\pi}$; quarter-circle area (Q1): $\bar{x} = \bar{y} = \frac{4r}{3\pi}$; semicircular wire arc: $\bar{y} = \frac{2r}{\pi}$.

> [!question]- EAI1F9. Total mass $M$ and center of mass $x_{\text{cm}}$ of a one-dimensional rod on $[a, b]$ with variable linear mass density $\lambda(x)$
> $$M = \int_a^b \lambda(x)\,dx, \qquad x_{\text{cm}} = \frac{1}{M}\int_a^b x\,\lambda(x)\,dx$$

> [!question]- EAI1F10. First and Second Propositions of Pappus-Guldinus (full turn) and perpendicular distance $\bar{r}$ to an oblique line $Ax + By + C = 0$
> $$S = 2\pi\bar{r}L, \qquad V = 2\pi\bar{r}A, \qquad \bar{r} = \frac{|A\bar{x} + B\bar{y} + C|}{\sqrt{A^2 + B^2}}$$

> [!question]- EAI1F11. Single-strip differential rules for $I_x$ and $I_y$ using a vertical strip ($dx$, from $y_L$ to $y_U$) and a horizontal strip ($dy$, from $x_L$ to $x_R$)
> Vertical strip: $dI_x = \frac{1}{3}(y_U^3 - y_L^3)\,dx$ and $dI_y = x^2(y_U - y_L)\,dx$. Horizontal strip: $dI_x = y^2(x_R - x_L)\,dy$ and $dI_y = \frac{1}{3}(x_R^3 - x_L^3)\,dy$.

> [!question]- EAI1F12. Parallel-Axis Theorem (Steiner's Theorem), polar moment of inertia $J_O$, and radius of gyration $k$
> $$I = \bar{I} + Ad^2, \qquad J_O = I_x + I_y, \qquad k = \sqrt{\frac{I}{A}}$$


## Problems with fresh numbers

### EAI1P1

An inverted right circular conical cistern is 18 m deep and 10 m in diameter at the top. Water fills the cistern to a depth of 16.20 m ($\gamma_w = 9.81\text{ kN/m}^3$) and is pumped to a discharge point 10 m above the top rim.

> [!question]- Part 1. Find the volume of water $V$ in the cistern in $\text{m}^3$.
> **Hint**
>
> By similar triangles, $r_w = (R/H)h_w$ and $V = \frac{1}{3}\pi r_w^2 h_w$.
>
> **Work**
>
> $R = 10/2 = 5.0\text{ m}$, $r_w = (5.0/18)(16.20) = 4.500\text{ m}$, $V = \frac{1}{3}\pi(4.500)^2(16.20) = 343.53\text{ m}^3$.
>
> **Answer:** $V = 343.53$ m^3

> [!question]- Part 2. Find the work $W$ required to pump out all the water in $\text{kJ}$.
> **Hint**
>
> Use $W = \gamma_w V \bar{d}$ with $\bar{y} = \frac{3}{4}h_w$ from the vertex and $y_{\text{out}} = H + 10$.
>
> **Work**
>
> $\bar{y} = 0.75(16.20) = 12.15\text{ m}$, $\bar{d} = 28 - 12.15 = 15.85\text{ m}$, $W = 9.81(343.53)(15.85) = 53,415.46\text{ kJ}$.
>
> **Answer:** $W = 53,415.46$ kJ

### EAI1P2

A vertical hoisting cable of length 70 m weighs 5.0 kg/m and carries a 750 kg end load. Keep answers in gravitational units ($\text{kg}\cdot\text{m}$).

> [!question]- Part 1. Find the work done in winding up the first 10 m of cable.
> **Hint**
>
> Integrate $W = \int_0^d [P + w(L - x)]\,dx$.
>
> **Work**
>
> $W = \int_0^{10} [750 + 5.0(70 - x)]\,dx = 750(10) + 5.0(70\cdot10 - 0.5(10)^2) = 10,750.0\text{ kg}\cdot\text{m}$.
>
> **Answer:** $W_first = 10,750.0$ kg*m

> [!question]- Part 2. Find the total work done in winding up the entire 70 m cable and end load.
> **Hint**
>
> Use $W = PL + (wL)(L/2)$.
>
> **Work**
>
> $W_{\text{all}} = (750)(70) + 0.5(5.0)(70)^2 = 64,750.0\text{ kg}\cdot\text{m}$.
>
> **Answer:** $W_all = 64,750.0$ kg*m

### EAI1P3

A helical spring of natural length 16 in requires a 12 lb force to stretch 3.0 in beyond its natural length.

> [!question]- Part 1. Find the work in $\text{ft}\cdot\text{lb}$ required to stretch the spring from a total length of 17 in to 19 in.
> **Hint**
>
> Find $k = F_0/\Delta x_0$, subtract $L_0$ to get $x_1$ and $x_2$, compute $W = \frac{1}{2}k(x_2^2 - x_1^2)$ in $\text{in}\cdot\text{lb}$, then divide by 12.
>
> **Work**
>
> $k = 12/3.0 = 4.00\text{ lb/in}$; $x_1 = 17 - 16 = 1\text{ in}$, $x_2 = 19 - 16 = 3\text{ in}$; $W = \frac{1}{2}(4.00)(3^2 - 1^2) = 16.00\text{ in}\cdot\text{lb} = 1.33\text{ ft}\cdot\text{lb}$.
>
> **Answer:** $W = 1.333$ ft*lb

### EAI1P4

A rectangular plate of horizontal width 3.5 m and vertical height 3.5 m is submerged vertically in water ($\gamma_w = 9.81\text{ kN/m}^3$) with its top horizontal edge 1.0 m below the free surface.

> [!question]- Part 1. Find the total hydrostatic force $F$ on one side of the plate in $\text{kN}$.
> **Hint**
>
> Use $F = \gamma_w \bar{h} A$ with $\bar{h} = d_{\text{top}} + h/2$.
>
> **Work**
>
> $A = (3.5)(3.5) = 12.25\text{ m}^2$, $\bar{h} = 1.0 + 3.5/2 = 2.75\text{ m}$, $F = 9.81(2.75)(12.25) = 330.47\text{ kN}$.
>
> **Answer:** $F = 330.47$ kN

> [!question]- Part 2. Find the vertical depth of the center of pressure $h_{\text{cp}}$ below the water surface in $\text{m}$.
> **Hint**
>
> Use $h_{\text{cp}} = \bar{h} + \bar{I}_x/(\bar{h}A)$ with $\bar{I}_x = bh^3/12$.
>
> **Work**
>
> $\bar{I}_x = (3.5)(3.5)^3/12 = 12.505\text{ m}^4$, $h_{\text{cp}} = 2.75 + 12.505/[(2.75)(12.25)] = 3.121\text{ m}$.
>
> **Answer:** $h_cp = 3.121$ m

### EAI1P5

A thin rod of length 1.5 m lies along $0 \le x \le 1.5\text{ m}$ with variable linear mass density $\lambda(x) = 2.0 + 5.0x\text{ kg/m}$.

> [!question]- Part 1. Find the total mass $M$ of the rod in $\text{kg}$.
> **Hint**
>
> Integrate $M = \int_0^L (a + bx)\,dx$.
>
> **Work**
>
> $M = 2.0(1.5) + 0.5(5.0)(1.5)^2 = 8.62\text{ kg}$.
>
> **Answer:** $M = 8.625$ kg

> [!question]- Part 2. Find the center of mass coordinate $x_{\text{cm}}$ in $\text{m}$.
> **Hint**
>
> Divide $\int_0^L x(a + bx)\,dx$ by $M$.
>
> **Work**
>
> $\int_0^{1.5} x(2.0 + 5.0x)\,dx = 7.875\text{ kg}\cdot\text{m}$, $x_{\text{cm}} = 7.875/8.62 = 0.913\text{ m}$.
>
> **Answer:** $x_cm = 0.9130$ m

### EAI1P6

The second-quadrant quarter-circle region of $x^2 + y^2 = 36$ (radius $r = 6$) is revolved completely about the horizontal line $y + 6 = 0$.

> [!question]- Part 1. Find the signed centroid abscissa $\bar{x}$ of this second-quadrant quarter-circle.
> **Hint**
>
> In Quadrant 2, $\bar{x} = -\frac{4r}{3\pi}$ and $\bar{y} = +\frac{4r}{3\pi}$.
>
> **Work**
>
> $\bar{x} = -\frac{4(6)}{3\pi} = -2.546$.
>
> **Answer:** $x_bar = -2.546$ units

> [!question]- Part 2. Find the volume $V$ generated by revolving the region about $y = -6$ using Pappus's Second Proposition.
> **Hint**
>
> Distance from centroid to $y = -6$ is $\bar{r} = \bar{y} - (-6) = 6 + \frac{4r}{3\pi}$, and $V = 2\pi\bar{r}A$.
>
> **Work**
>
> $A = \frac{1}{4}\pi(6)^2 = 28.274$, $\bar{r} = 6 + 2.546 = 8.546$, $V = 2\pi(8.546)(28.274) = 1,518.31\text{ cu. units}$.
>
> **Answer:** $V = 1,518.31$ cu. units

### EAI1P7

Consider the first-quadrant area bounded by the parabola $x^2 = 8y$, the vertical line $x = 7.5$, and the $x$-axis.

> [!question]- Part 1. Find the area moment of inertia $I_y$ about the $y$-axis.
> **Hint**
>
> Use vertical strips parallel to the $y$-axis: $I_y = \int_0^B x^2(x^2/C)\,dx = B^5/(5C)$.
>
> **Work**
>
> $I_y = \frac{1}{8}\int_0^{7.5} x^4\,dx = \frac{7.5^5}{5(8)} = 593.26$.
>
> **Answer:** $I_y = 593.26$ units^4

> [!question]- Part 2. Find the radius of gyration $k_y$ with respect to the $y$-axis.
> **Hint**
>
> Compute $A = B^3/(3C)$ and $k_y = \sqrt{I_y/A}$.
>
> **Work**
>
> $A = \frac{7.5^3}{3(8)} = 17.578$, $k_y = \sqrt{593.26/17.578} = 5.809$.
>
> **Answer:** $k_y = 5.809$ units


## Terms

> [!question]- EAI1T1. Mechanical work ($W$) by a variable force
> The definite integral of a continuous one-dimensional force along its displacement path, $W = \int_a^b F(x)\,dx$, measured in $\text{J}$ ($\text{N}\cdot\text{m}$) or $\text{ft}\cdot\text{lb}$.

> [!question]- EAI1T2. Hooke's Law
> The linear restoring force relation $F(x) = kx$ for an elastic spring, where $k$ is stiffness and $x = L - L_0$ is deformation from natural unstretched length $L_0$.

> [!question]- EAI1T3. Specific weight ($\gamma$)
> Weight per unit volume, $\gamma = \rho g$. Standard water values are $9.81\text{ kN/m}^3$ ($9810\text{ N/m}^3$) in SI and $62.4\text{ lb/ft}^3$ in US customary units.

> [!question]- EAI1T4. Centroidal work principle (for pumping liquids)
> The exact work to pump any stationary liquid body to a discharge elevation equals its total weight ($\gamma V_{\text{liq}}$) multiplied by the vertical lift $\bar{d} = y_{\text{out}} - \bar{y}$ of its centroid.

> [!question]- EAI1T5. Pascal's law (hydrostatic pressure distribution)
> In a static incompressible liquid, gauge pressure acts equally in all directions and increases linearly with vertical depth below the free surface: $p = \gamma h$.

> [!question]- EAI1T6. Center of pressure ($s_{\text{cp}}$ or $h_{\text{cp}}$)
> The point on a submerged plane surface through which the resultant hydrostatic force acts; it always lies deeper than the geometric centroid.

> [!question]- EAI1T7. Varignon's theorem (for centroids)
> The moment of the total area (or weight) concentrated at the centroid equals the sum of the moments of all its differential elements about the same axis.

> [!question]- EAI1T8. Centroid vs. center of mass
> They coincide when density is uniform; when density varies with position, the center of mass shifts toward the heavier region.

> [!question]- EAI1T9. Theorems of Pappus-Guldinus
> First Proposition gives the surface area of a revolved non-crossing curve ($S = 2\pi\bar{r}L$); Second Proposition gives the volume of a revolved non-crossing plane area ($V = 2\pi\bar{r}A$).

> [!question]- EAI1T10. Second moment of area ($I_x, I_y$) and radius of gyration ($k$)
> Second moment of area weights each area element by distance squared from an axis (measuring bending stiffness); radius of gyration $k = \sqrt{I/A}$ is the single distance where concentrating the entire area gives the same $I$.


## Theory check

> [!question]- EAI1C1. Why does $W = \gamma V_{\text{liq}}\bar{d}$ work directly for a partially filled inverted cone, whereas a partially filled hemisphere needs slice integration?
> Water in a partially filled inverted cone forms a smaller geometrically similar cone with exact centroid $\bar{y} = \frac{3}{4}h_w$ from the vertex. A partially filled hemisphere forms a spherical cap whose centroid is not $\frac{3}{8}h$ (and textbook radical approximations fail for $h < r$), so integrating $\pi\gamma\int_0^h (2ry - y^2)(y_{\text{out}} - y)\,dy$ is required.

> [!question]- EAI1C2. Why does the center of pressure always lie deeper than the centroid, and what happens to the offset $h_{\text{cp}} - \bar{h}$ as a gate is submerged deeper?
> Because pressure increases with depth, the lower half of the gate carries more force, making $\bar{I}_x/(\bar{h}A) > 0$. As $\bar{h}$ grows large, $\bar{I}_x/(\bar{h}A) \to 0$ and the center of pressure approaches the centroid.

> [!question]- EAI1C3. For a uniform hanging cable with no end load, how many times more work does winding the first half take compared to winding the last half?
> Three times as much. For length $L$, the first half averages $\frac{3}{4}L$ hanging while the last half averages $\frac{1}{4}L$ hanging, giving a 3:1 work ratio.

> [!question]- EAI1C4. Why is the centroid of a semicircular wire arc ($\bar{y} = 2r/\pi$) higher from the diameter than that of a solid semicircular plate ($\bar{y} = 4r/(3\pi)$)?
> All of the wire arc's length sits on the outer rim at radius $r$, pulling the balance point higher, whereas a solid semicircular plate packs area near the flat diameter $y = 0$.

> [!question]- EAI1C5. Can Pappus-Guldinus be applied when the axis of revolution cuts through the interior of a region? What if it only touches the boundary?
> No if it cuts through the interior, because opposite sides sweep overlapping space twice. Touching along a boundary edge or tangent line is allowed because all points stay on one side of the axis.

> [!question]- EAI1C6. Why is $dI_x = y_c^2\,dA$ wrong for a vertical strip resting on the $x$-axis, and what is the correct differential?
> Using $y_c^2\,dA = \frac{1}{4}y^3\,dx$ drops the strip's own centroidal inertia $\frac{1}{12}y^3\,dx$, underestimating $I_x$ by $25\%$. By the Parallel-Axis Theorem, the correct differential is $dI_x = \frac{1}{3}y^3\,dx$.

> [!question]- EAI1C7. How does omitting the $x$-axis as a boundary change $I_x$ for the region bounded by $y^2 = 4x$ and $x = 1$?
> It doubles $I_x$ (from $16/15$ to $32/15$), because omitting the $x$-axis includes both the first- and fourth-quadrant halves, and $(-y)^2 = y^2$ contributes positively and equally.

> [!question]- EAI1C8. Why must a computed radius of gyration $k_y = 4.35$ be wrong for any plane region confined to $0 \le x \le 4$?
> Radius of gyration $k_y = \sqrt{\frac{1}{A}\int x^2\,dA}$ is the root-mean-square distance from the $y$-axis, so it must lie strictly inside $[0, 4]$.
