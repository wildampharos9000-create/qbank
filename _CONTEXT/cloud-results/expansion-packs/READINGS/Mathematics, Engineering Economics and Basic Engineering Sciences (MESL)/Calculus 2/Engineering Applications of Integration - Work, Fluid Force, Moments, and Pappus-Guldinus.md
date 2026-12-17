---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Integral calculus"
subtopic: ["Applications of integration"]
board-subject: MESL
status: unread
sources:
  - "DAY 13 Integral Calculus 2, Lecture Problems (problems 11-32)"
  - "DAY 13 Integral Calculus 2, Take-Home Problems (problems 1-100)"
  - "Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 8 Integral Formulas (book pp. 211-220)"
  - "LESSON-09 Calculus Review Slides (pp. 155-157, 166)"
  - "Applications of Integration (Calculus 2 prerequisite pack)"
  - "Centroids, Center of Gravity, and Moments of Inertia (Statics bridge pack)"
tags:
  - Integral-calculus
  - Applications-of-integration
  - Engineering-work
  - Hydrostatic-force
  - Moments-and-centroids
  - Pappus-Guldinus
  - Moments-of-inertia
needs:
  - "[[Applications of Integration]]"
---

# Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus

> [!abstract] Overview
> - **Section 1 (Mechanical work by variable forces):** force-displacement integration for springs, hoisting cables, leaking loads, and pumping liquids out of cylindrical, conical, and hemispherical vessels, contrasting slice integration with the centroidal work shortcut *(Worked Examples 1-2)*.
> - **Section 2 (Hydrostatic fluid force and center of pressure):** Pascal's law on vertical and inclined submerged gates, strip integration versus $F = \gamma \bar{h} A$, and the moment derivation of center of pressure $y_{\text{cp}} = \bar{y} + \bar{I}_x/(\bar{y}A)$ *(Worked Example 3)*.
> - **Section 3 (First moments, centroids, and center of mass):** Varignon's theorem, symmetry shortcuts, differential-element centroids of curves and plane laminas, variable-density center of mass, and a standard geometric reference table *(Worked Example 4)*.
> - **Section 4 (Theorems of Pappus-Guldinus):** First and Second Propositions derived from centroids, volumes and surface areas about shifted and oblique axes, and reverse Pappus for deriving centroids from known solids *(Worked Example 5)*.
> - **Section 5 (Second moments of area, Parallel-Axis Theorem, and radius of gyration):** physical meaning of $I_x$, $I_y$, and $J_O$, single-strip integration rules without the vertical-strip trap, Steiner's transfer theorem, and half-versus-full parabolic symmetry *(Worked Example 6)*.
> - **Review tools:** 7 folded self-checks (Section 6), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index). Plane areas, disk-washer-shell volumes, and arc length belong to [[Applications of Integration]].

**Sources.** DAY 13 *Integral Calculus 2* Lecture Problems (problems 11-32) and Take-Home Problems (problems 1-100); Capote and Mandawe, *Engineering Mathematics & Sciences*, Chapter 8 (book pp. 211-220, cited as Capote & Mandawe p. NN); and LESSON-09 *Calculus* review slides (pp. 155-157, 166). Standard engineering mechanics derivations supply the center of pressure, inclined trapezoidal gate, variable-density rod, and reverse-Pappus extensions.

**How to read this pack.** This pack builds directly on the survey in [[Applications of Integration]] and bridges Calculus 2 into [[Centroids, Center of Gravity, and Moments of Inertia]] and [[Fluid Mechanics (Physics Level)]]. Every section starts from the physical differential element ($dW$, $dF$, $dM$, or $dI$), connects it to a geometric shortcut when one exists, and solves fresh board-format problems from the DAY 13 problem sets.

**Assumed background.** Definite integration, $u$-substitution, and integration by parts from [[Foundations of Integration]] and [[Techniques of Integration]]; strip setup for plane areas and solids of revolution from [[Applications of Integration]]; conic equations and point-to-line distance from [[Analytic Geometry]]; and basic mechanical energy and hydrostatics from [[Work, Energy, Power, and Linear Momentum]] and [[Fluid Mechanics (Physics Level)]].

---

## 1. Mechanical work by variable forces: springs, cables, and pumping systems

### 1.1 Variable-force integration and elastic springs

When a constant force $F$ pushes a block straight across a distance $d$, work is simply $W = Fd$. In real mechanical systems, force rarely stays constant during motion: a helical spring pulls back harder the farther you stretch it, a hanging winch cable grows lighter as coils wind onto the drum, and water pumped out of a sump must be lifted farther from the bottom than from the top.

Partitioning the displacement interval $[a, b]$ into thin increments $\Delta x_i$ makes the force nearly constant across each increment, so $\Delta W_i \approx F(x_i)\,\Delta x_i$. Summing all increments and letting $\Delta x_i \to 0$ turns that physical balance into the definite integral *(Capote & Mandawe p. 211)*.

> [!info] Mechanical work by a variable force
> **Mechanical work** $W$ done by a continuous one-dimensional force $F(x)$ acting along the line of motion from $x = a$ to $x = b$ is the integral of force with respect to displacement.
>
> Formula: $W = \int_a^b F(x)\,dx$
>
> For a linear elastic spring obeying **Hooke's Law**, $F(x) = kx$, where $k$ is the spring stiffness (modulus) and $x = L - L_0$ is the **deformation measured from natural unstretched length $L_0$**:
> $$W = \int_{x_1}^{x_2} kx\,dx = \frac{1}{2}k\left(x_2^2 - x_1^2\right)$$
>
> Units: $\text{N}\cdot\text{m}$ ($\text{J}$) in SI; $\text{ft}\cdot\text{lb}$ or $\text{in}\cdot\text{lb}$ in US customary ($1\text{ ft}\cdot\text{lb} = 12\text{ in}\cdot\text{lb}$).
>
> *(Capote & Mandawe p. 216)*[^mandawe-spring-x]

> [!tip] Quick fact
> - **Measure $x$ from natural length $L_0$, never from zero:** if a spring of natural length $12\text{ in}$ is stretched from $14\text{ in}$ to $18\text{ in}$, the limits are $x_1 = 2\text{ in}$ and $x_2 = 6\text{ in}$, so $W = \frac{1}{2}k(6^2 - 2^2)$, not $\frac{1}{2}k(4)^2$.
> - **Trapezoidal interpretation:** because $F(x) = kx$ is linear, spring work equals the average force times the incremental stretch, $W = \frac{F_1 + F_2}{2}(x_2 - x_1)$.

### 1.2 Pumping liquids from vessels: slice integration versus centroidal work

Consider a vertical tank holding a stationary incompressible liquid of **specific weight** $\gamma = \rho g$ between elevations $y = a$ and $y = b$, with a discharge pipe at elevation $y_{\text{out}} \ge b$. Slicing the liquid into horizontal slabs of cross-sectional area $A(y)$ and thickness $dy$ gives each slab a differential weight $dW_{\text{wt}} = \gamma A(y)\,dy$. Lifting that single slab vertically to the outlet requires a lift distance $y_{\text{out}} - y$, so its work increment is $dW = \gamma A(y)(y_{\text{out}} - y)\,dy$ *(Capote & Mandawe pp. 211-215)*.

Integrating over the filled depth produces a striking simplification:

$$W = \gamma \int_a^b A(y)(y_{\text{out}} - y)\,dy = \gamma\,y_{\text{out}}\int_a^b A(y)\,dy - \gamma \int_a^b y\,A(y)\,dy = \gamma V_{\text{liq}}(y_{\text{out}} - \bar{y}) = \gamma V_{\text{liq}}\bar{d}$$

This proves that **the exact work to pump any liquid body equals its total weight ($\gamma V_{\text{liq}}$) multiplied by the vertical distance ($\bar{d} = y_{\text{out}} - \bar{y}$) from its center of gravity to the discharge point**.

> [!info] Work done pumping liquid from a vessel
> - **Horizontal slice integral:** valid for any tank cross-section $A(y)$ filled from $y = a$ to $y = b$ and discharged at $y_{\text{out}} \ge b$:
> $$W = \gamma \int_a^b A(y)\,(y_{\text{out}} - y)\,dy$$
> - **Centroidal work shortcut:** exact whenever total liquid volume $V_{\text{liq}}$ and centroid elevation $\bar{y}$ are known:
> $$W = \gamma V_{\text{liq}}\bar{d}, \qquad \bar{d} = y_{\text{out}} - \bar{y}$$
> - **Standard specific weights:** water $\gamma_w = 9.81\text{ kN/m}^3 = 9810\text{ N/m}^3$ ($\rho_w = 1000\text{ kg/m}^3$), or $\gamma_w = 62.4\text{ lb/ft}^3$ ($1\text{ short ton} = 2000\text{ lb}$).
>
> *(Capote & Mandawe pp. 212-215)*[^mandawe-gamma-unit]

> [!tip] Quick fact
> - **Closed forms for full tanks discharged at the top rim ($y_{\text{out}} = H$ or $r$):**
>   - Right circular cylinder (radius $r$, height $h$): $\bar{d} = h/2 \implies W = \frac{1}{2}\pi\gamma r^2 h^2$.
>   - Inverted right circular cone (top radius $r$, height $h$): $\bar{d} = h/4 \implies W = \frac{1}{12}\pi\gamma r^2 h^2$.
>   - Full hemisphere (radius $r$): $\bar{d} = \frac{3}{8}r \implies W = \frac{1}{4}\pi\gamma r^4$.
> - **Partial inverted cone shortcut:** water filling an inverted cone to depth $h$ forms a smaller similar cone of top radius $r_w = (R/H)h$ whose centroid lies $\frac{3}{4}h$ above the bottom vertex ($\frac{1}{4}h$ below the water surface). You can apply $W = \gamma V_{\text{liq}}\bar{d}$ immediately without writing a polynomial integral.
> - **Partial hemisphere trap:** for a partially filled hemispherical tank ($h < r$), Capote & Mandawe (p. 216) prints $\bar{y} = \frac{3}{8}\sqrt{2rh - h^2}$, which is wrong whenever $h \neq r$. Always integrate $\pi\gamma\int_0^h (2ry - y^2)(y_{\text{out}} - y)\,dy$ directly.[^mandawe-cap-err]

![[eai-01-work-pumping-cables.webp|600]]
*Work setups: (a) partially filled inverted conical cistern discharged 10 m above its rim (DAY 13 Take-Home #44); (b) full hemispherical tank with slice $x^2 = 20y - y^2$ and centroid lift $\bar{d} = \frac{3}{8}r$ (DAY 13 Lecture #26); (c) cable tension versus wound length showing why the first 20 m require more work than the last 20 m.*

> [!example] Worked Example 1. Pumping liquids from cylindrical, hemispherical, and partially filled conical tanks
> **(a)** How much work is required to pump all the water from a right circular cylindrical tank that is $8\text{ ft}$ in diameter and $9\text{ ft}$ tall, if it is emptied at a point $1\text{ ft}$ above the top of the tank *(DAY 13 Take-Home #19)*?
> **(b)** A hemispherical tank of radius $10\text{ ft}$ is full of water. Find the work done in pumping the water to the top of the tank in $\text{ft}\cdot\text{tons}$ *(DAY 13 Lecture #26; Take-Home #32, #76)*.
> **(c)** A cistern in the form of an inverted right circular cone is $20\text{ m}$ deep and $12\text{ m}$ in diameter at the top. If the water is $16\text{ m}$ deep in the cistern, find the work done in $\text{kJ}$ in pumping out the water to a discharge point $10\text{ m}$ above the top of the cistern *(DAY 13 Take-Home #44)*.
>
> **Basis.** Place $y = 0$ at the tank bottom, use $\gamma_w = 62.4\text{ lb/ft}^3$ ($1\text{ ton} = 2000\text{ lb}$) in (a)-(b) and $\gamma_w = 9.81\text{ kN/m}^3$ in (c), integrate horizontal slices, and verify each result with $W = \gamma V_{\text{liq}}\bar{d}$.
>
> **(a) Cylindrical tank ($D = 8\text{ ft} \implies r = 4\text{ ft}$, $H = 9\text{ ft}$, $y_{\text{out}} = 10\text{ ft}$):**
> Slice area is constant $A(y) = \pi(4\text{ ft})^2 = 16\pi\text{ ft}^2$, and lift distance is $10 - y$:
> $$W = (62.4\text{ lb/ft}^3)(16\pi\text{ ft}^2)\int_{0}^{9} (10 - y)\,dy$$
> $$W = 998.4\pi\left[10y - \frac{y^2}{2}\right]_{0}^{9} = 998.4\pi\left(90 - 40.5\right) = 998.4\pi(49.5) = 49{,}420.8\pi\text{ ft}\cdot\text{lb}$$
> $$W \approx 155{,}260.02\text{ ft}\cdot\text{lb}$$
> *(Centroid check: $V = 144\pi\text{ ft}^3$, $\bar{d} = 10 - 4.5 = 5.5\text{ ft}$, $W = 62.4(144\pi)(5.5) = 155{,}260.02\text{ ft}\cdot\text{lb}$.)*[^th19-pi]
>
> **(b) Full hemispherical tank ($r = 10\text{ ft}$, discharged at rim $y_{\text{out}} = 10\text{ ft}$):**
> Circle centered at $(0, 10)$ satisfies $x^2 + (10 - y)^2 = 10^2 \implies x^2 = 20y - y^2$:
> $$W = (62.4\text{ lb/ft}^3)\pi \int_{0}^{10} (20y - y^2)(10 - y)\,dy = 62.4\pi \int_{0}^{10} (200y - 30y^2 + y^3)\,dy$$
> $$W = 62.4\pi\left[100y^2 - 10y^3 + \frac{y^4}{4}\right]_{0}^{10} = 62.4\pi(10{,}000 - 10{,}000 + 2500) = 156{,}000\pi \approx 490{,}088.45\text{ ft}\cdot\text{lb}$$
> Convert to $\text{ft}\cdot\text{tons}$:
> $$W = \frac{490{,}088.45\text{ ft}\cdot\text{lb}}{2000\text{ lb/ton}} = 245.04\text{ ft}\cdot\text{tons} \approx 245\text{ ft}\cdot\text{tons}$$
> *(Shortcut check: $W = \frac{1}{4}\pi\gamma r^4 / 2000 = \frac{1}{4}\pi(62.4)(10^4)/2000 = 245.04\text{ ft}\cdot\text{tons}$.)*
>
> **(c) Partially filled inverted conical cistern ($H = 20\text{ m}$, $R = 6\text{ m}$, $h_w = 16\text{ m}$, $y_{\text{out}} = 30\text{ m}$):**
> By similar triangles from the bottom vertex ($y = 0$), slice radius is $x = \frac{6}{20}y = 0.3y$. Lift distance to $10\text{ m}$ above the rim is $30 - y$:
> $$W = (9.81\text{ kN/m}^3)\pi \int_{0}^{16} (0.3y)^2 (30 - y)\,dy = 9.81\pi(0.09)\int_{0}^{16} (30y^2 - y^3)\,dy$$
> $$W = 0.8829\pi\left[10y^3 - \frac{y^4}{4}\right]_{0}^{16} = 0.8829\pi\left(40{,}960 - 16{,}384\right) = 0.8829\pi(24{,}576) \approx 68{,}166.75\text{ kN}\cdot\text{m}$$
> *(Centroid check: water cone has $r_w = 0.3(16) = 4.8\text{ m}$, $V = \frac{1}{3}\pi(4.8)^2(16) = 386.0389\text{ m}^3$, centroid at $\bar{y} = \frac{3}{4}(16) = 12\text{ m}$, lift $\bar{d} = 30 - 12 = 18\text{ m}$, and $W = 9.81(386.0389)(18) = 68{,}166.75\text{ kJ}$.)*
>
> > [!success] Answer
> > (a) $\boxed{155{,}260.02\text{ ft}\cdot\text{lb}}$  
> > (b) $\boxed{245.04\text{ ft}\cdot\text{tons}\;(\approx 245\text{ ft}\cdot\text{tons})}$  
> > (c) $\boxed{68{,}166.75\text{ kJ}}$

### 1.3 Hoisting cables, chains, and variable-mass loads

When a drum winds up a heavy cable of linear weight density $w$ carrying an end load $P$, the instantaneous cable tension equals the end load plus the weight of whatever cable length $L(x)$ is still hanging below the drum after $x$ meters have been wound. Because $L(x)$ shrinks linearly with $x$, the force-displacement graph is a trapezoid.

> [!info] Work done hoisting a cable or leaking load
> - **Cable of linear weight $w$ with remaining hanging length $L(x)$ and end load $P$:**
> $$W = \int_{x_1}^{x_2} [P + w\,L(x)]\,dx$$
> - **Leaking container with instantaneous weight $w(y)$ at elevation $y$:**
> $$W = \int_{0}^{H} w(y)\,dy$$
>
> *(Extending DAY 13 Lecture #21-23)*

> [!tip] Quick fact
> - **Compare "first $d$" versus "last $d$" carefully:** for a $60\text{ m}$ cable, winding the **first $20\text{ m}$** pulls the hanging length from $60\text{ m}$ down to $40\text{ m}$ (average $50\text{ m}$ hanging), whereas winding the **last $20\text{ m}$** (worked in [[Applications of Integration]]) pulls the hanging length from $20\text{ m}$ down to $0\text{ m}$ (average $10\text{ m}$ hanging).
> - **Gravitational units ($\text{kg}\cdot\text{m}$):** when Philippine board problems state cable weight in $\text{kg/m}$ and key options in $\text{kg}\cdot\text{m}$ ($\text{kgf}\cdot\text{m}$), keep the numbers in $\text{kgf}$ without multiplying by $g = 9.81\text{ m/s}^2$.

> [!example] Worked Example 2. Cable winding contrast, pre-stretched springs, and leaking loads
> **(a)** Using the $60\text{ m}$ cable weighing $4\text{ kg/m}$ with a $500\text{ kg}$ end load *(extending DAY 13 Lecture #21 / Take-Home #14)*, find the work done in winding up (i) the **first $20\text{ m}$** and (ii) the **entire $60\text{ m}$**, and compare both to the $10{,}800\text{ kg}\cdot\text{m}$ required for the last $20\text{ m}$.
> **(b)** *(Board-format extension)* A spring of natural length $12\text{ in}$ requires a $20\text{ lb}$ force to stretch $2\text{ in}$. Find the work in $\text{ft}\cdot\text{lb}$ to stretch it from $14\text{ in}$ to $18\text{ in}$. Also find the work to lift a $200\text{ lb}$ bucket vertically $40\text{ ft}$ if water leaks out at a steady rate of $2\text{ lb/ft}$ of lift.
>
> **Basis.** Track remaining hanging length $L(x) = 60 - x$ in (a), measure spring deformation from $L_0 = 12\text{ in}$ in (b), and integrate linear weight $w(y) = 200 - 2y$ over $[0, 40]$.
>
> **(a-i) Winding the first $20\text{ m}$ ($x \in [0, 20]$):**
> After winding $x$ meters, the hanging length is $60 - x$:
> $$W_{\text{first }20} = \int_{0}^{20} [500 + 4(60 - x)]\,dx = \int_{0}^{20} (740 - 4x)\,dx$$
> $$W_{\text{first }20} = \left[740x - 2x^2\right]_{0}^{20} = 14{,}800 - 800 = 14{,}000\text{ kg}\cdot\text{m}$$
> *(Notice this exceeds the last $20\text{ m}$ result of $10{,}800\text{ kg}\cdot\text{m}$ by $3200\text{ kg}\cdot\text{m}$ because an extra $40\text{ m}$ of cable (weighing $160\text{ kg}$) is lifted through $20\text{ m}$.)*
>
> **(a-ii) Winding the entire $60\text{ m}$ ($x \in [0, 60]$):**
> $$W_{\text{all}} = \int_{0}^{60} (740 - 4x)\,dx = \left[740x - 2x^2\right]_{0}^{60} = 44{,}400 - 7200 = 37{,}200\text{ kg}\cdot\text{m}$$
> *(Centroid check: end load $500 \times 60 = 30{,}000$, cable weight $240\text{ kg}$ lifted $\bar{d} = 30\text{ m}$ gives $7200$; sum $= 37{,}200\text{ kg}\cdot\text{m}$.)*
>
> **(b) Spring stretch and leaking bucket:**
> Spring stiffness: $k = \dfrac{20\text{ lb}}{2\text{ in}} = 10\text{ lb/in}$. Deformations: $x_1 = 14 - 12 = 2\text{ in}$, $x_2 = 18 - 12 = 6\text{ in}$:
> $$W_{\text{spring}} = \frac{1}{2}(10\text{ lb/in})\left[(6\text{ in})^2 - (2\text{ in})^2\right] = 5(36 - 4) = 160\text{ in}\cdot\text{lb} = \frac{160}{12}\text{ ft}\cdot\text{lb} = 13.333\text{ ft}\cdot\text{lb}$$
> Leaking bucket ($w(y) = 200 - 2y$ for $y \in [0, 40]\text{ ft}$):
> $$W_{\text{bucket}} = \int_{0}^{40} (200 - 2y)\,dy = \left[200y - y^2\right]_{0}^{40} = 8000 - 1600 = 6400\text{ ft}\cdot\text{lb}$$
>
> > [!success] Answer
> > (a) First $20\text{ m}$: $\boxed{14{,}000\text{ kg}\cdot\text{m}}$; Entire $60\text{ m}$: $\boxed{37{,}200\text{ kg}\cdot\text{m}}$  
> > (b) Spring: $\boxed{13.33\text{ ft}\cdot\text{lb}}$; Leaking bucket: $\boxed{6400\text{ ft}\cdot\text{lb}}$

---

## 2. Hydrostatic fluid force and center of pressure on submerged surfaces

### 2.1 Pascal's law, strip integration, and the centroid shortcut

In a stationary incompressible liquid of specific weight $\gamma$, gauge pressure acts equally in all directions and increases linearly with vertical depth $h$ below the free surface: $p = \gamma h$ (**Pascal's law**). On a vertical or inclined plane gate, every point along a horizontal strip sits at the same depth $h$, so pressure is uniform across the strip. Multiplying that uniform pressure by the strip area $dA = w(s)\,ds$ gives the differential hydrostatic force $dF = \gamma h(s)\,w(s)\,ds$.

Because $\int h\,dA = \bar{h}A$ by the definition of the area centroid, integrating $dF$ over any flat submerged plate yields $F = \gamma \bar{h} A$, regardless of the plate's shape or tilt angle.

> [!info] Hydrostatic force on a submerged plane surface
> - **Differential strip integral (vertical plate, vertical coordinate $y$):**
> $$F = \gamma \int_a^b h(y)\,w(y)\,dy$$
> - **Differential strip integral (inclined plate at angle $\theta$ from horizontal, slant coordinate $s$ from the waterline):**
> $$F = \gamma \sin\theta \int_{s_1}^{s_2} s\,w(s)\,ds$$
> - **Centroid shortcut (exact for every flat submerged plate, vertical or inclined):**
> $$F = \gamma\,\bar{h}\,A$$
> where $A$ is the submerged face area and $\bar{h}$ is the **vertical depth of the plate's centroid** below the free liquid surface.
>
> *(Building on [[Applications of Integration]] Sec. 5 and [[Centroids, Center of Gravity, and Moments of Inertia]] Sec. 3)*

### 2.2 Center of pressure: why the resultant acts below the centroid

Although $F = \gamma \bar{h} A$ gives the exact magnitude of the hydrostatic force, that resultant force does **not** act through the plate's geometric centroid $C$. Pressure grows linearly with depth, so the lower half of the gate carries more force than the upper half. That imbalance shifts the line of action of the resultant force downward to a point called the **center of pressure** ($s_{\text{cp}}$ along the slant plane, or $h_{\text{cp}}$ vertically).

Taking moments of all horizontal force strips about the line where the gate's plane intersects the free water surface ($s = 0$) equates the moment of the resultant to the integral of strip moments:

$$s_{\text{cp}}\,F = \int s\,dF = \int s\,(\gamma s\sin\theta\,dA) = \gamma\sin\theta \int s^2\,dA = \gamma\sin\theta\,I_O$$

Substituting $F = \gamma(\bar{s}\sin\theta)A$ and applying the Parallel-Axis Theorem $I_O = \bar{I}_x + A\bar{s}^2$ cancels $\gamma\sin\theta$ and yields the exact location of the center of pressure:

$$s_{\text{cp}} = \frac{I_O}{\bar{s}A} = \bar{s} + \frac{\bar{I}_x}{\bar{s}A}$$

> [!info] Center of pressure ($s_{\text{cp}}$ or $h_{\text{cp}}$)
> **Center of pressure** is the point on a submerged plane surface through which the resultant hydrostatic force acts.
>
> Formula (measured along the plane from the free-surface intersection line $s = 0$):
> $$s_{\text{cp}} = \bar{s} + \frac{\bar{I}_x}{\bar{s}A}$$
> For a **vertical** plate ($\theta = 90^\circ$), $s = h$, so $h_{\text{cp}} = \bar{h} + \dfrac{\bar{I}_x}{\bar{h}A}$.
>
> Units: $\text{m}$ or $\text{ft}$.

> [!tip] Quick fact
> - **Direction of offset:** because $\bar{I}_x > 0$, $\bar{s} > 0$, and $A > 0$, the center of pressure **always lies deeper than the centroid** ($s_{\text{cp}} > \bar{s}$).
> - **Deep submergence limit:** as a gate is lowered deeper ($\bar{s} \to \infty$), the offset $\frac{\bar{I}_x}{\bar{s}A} \to 0$, so the pressure distribution becomes nearly uniform and $s_{\text{cp}} \to \bar{s}$.
> - **Top edge at the free surface (rectangular gate of slant height $L$):** $\bar{s} = L/2$ and $\bar{I}_x = bL^3/12$, which gives $s_{\text{cp}} = \frac{L}{2} + \frac{bL^3/12}{(L/2)(bL)} = \frac{2}{3}L$ (matching the centroid of a triangular pressure diagram).

![[eai-02-hydrostatic-force-cp.webp|600]]
*Hydrostatic loading on plane gates: (a) vertical rectangular plate submerged 3 ft below the surface (DAY 13 Take-Home #5) with trapezoidal pressure prism shifting $h_{\text{cp}} = 4.083\text{ ft}$ below $\bar{h} = 4.00\text{ ft}$; (b) inclined trapezoidal gate at $\theta = 60^\circ$ showing slant coordinate $s$ and vertical depth $h = s\sin\theta$.*

> [!example] Worked Example 3. Submerged vertical plates, inclined trapezoidal gates, and center of pressure
> **(a)** A rectangular plate is $4\text{ ft}$ long and $2\text{ ft}$ wide. It is submerged vertically in water with the upper $4\text{ ft}$ edge parallel to and $3\text{ ft}$ below the surface. Find the magnitude of the resultant force against one side of the plate *(DAY 13 Take-Home #5)* and the depth of its center of pressure $h_{\text{cp}}$.
> **(b)** A $2\text{ m}$ square plane surface is immersed vertically in water with two edges horizontal. If the top edge is $1\text{ m}$ below the water surface, find the total force exerted on the plate *(DAY 13 Take-Home #33)* and its center of pressure $h_{\text{cp}}$.
> **(c)** *(Bridge to Fluid Mechanics)* A trapezoidal dam gate is $3\text{ m}$ wide at its top edge, $5\text{ m}$ wide at its bottom edge, and has a slant length of $4\text{ m}$. It is inclined at $\theta = 60^\circ$ to the horizontal with its $3\text{ m}$ top edge flush with the water surface. Find the hydrostatic force $F$ by strip integration, verify with $F = \gamma\bar{h}A$, and compute the slant center of pressure $s_{\text{cp}}$.
>
> **Basis.** Use $\gamma_w = 62.4\text{ lb/ft}^3$ in (a) and $\gamma_w = 9.81\text{ kN/m}^3$ in (b)-(c). Apply $F = \gamma\bar{h}A$ and $h_{\text{cp}} = \bar{h} + \bar{I}_x/(\bar{h}A)$ for standard rectangles, and integrate $s \in [0, 4]$ directly in (c).
>
> **(a) Vertical rectangular plate ($b = 4\text{ ft}$, $h = 2\text{ ft}$, top edge at $3\text{ ft}$ depth):**
> Area and centroid depth:
> $$A = (4\text{ ft})(2\text{ ft}) = 8\text{ ft}^2, \qquad \bar{h} = 3\text{ ft} + \frac{2\text{ ft}}{2} = 4\text{ ft}$$
> Total hydrostatic force:
> $$F = \gamma_w \bar{h} A = (62.4\text{ lb/ft}^3)(4\text{ ft})(8\text{ ft}^2) = 1996.8\text{ lb} \approx 1997\text{ lb}$$
> Centroidal moment of inertia and center of pressure:
> $$\bar{I}_x = \frac{bh^3}{12} = \frac{(4\text{ ft})(2\text{ ft})^3}{12} = \frac{8}{3}\text{ ft}^4$$
> $$h_{\text{cp}} = \bar{h} + \frac{\bar{I}_x}{\bar{h}A} = 4\text{ ft} + \frac{8/3\text{ ft}^4}{(4\text{ ft})(8\text{ ft}^2)} = 4 + \frac{1}{12} = 4.083\text{ ft}$$
>
> **(b) Vertical $2\text{ m} \times 2\text{ m}$ square plate (top edge at $1\text{ m}$ depth):**
> Area and centroid depth:
> $$A = (2\text{ m})(2\text{ m}) = 4\text{ m}^2, \qquad \bar{h} = 1\text{ m} + \frac{2\text{ m}}{2} = 2\text{ m}$$
> Total hydrostatic force:
> $$F = (9.81\text{ kN/m}^3)(2\text{ m})(4\text{ m}^2) = 78.48\text{ kN}$$
> Center of pressure:
> $$\bar{I}_x = \frac{(2\text{ m})(2\text{ m})^3}{12} = \frac{4}{3}\text{ m}^4 \implies h_{\text{cp}} = 2 + \frac{4/3}{(2)(4)} = 2 + \frac{1}{6} = 2.167\text{ m}$$
>
> **(c) Inclined trapezoidal gate ($a = 3\text{ m}$ at $s = 0$, $b = 5\text{ m}$ at $s = 4\text{ m}$, $\theta = 60^\circ$):**
> Linear width along slant coordinate $s \in [0, 4]$ is $w(s) = 3 + \frac{5 - 3}{4}s = 3 + 0.5s$, and vertical depth is $h(s) = s\sin 60^\circ$:
> $$F = (9.81\text{ kN/m}^3)(\sin 60^\circ)\int_{0}^{4} s(3 + 0.5s)\,ds = 9.81\left(\frac{\sqrt{3}}{2}\right)\left[\frac{3s^2}{2} + \frac{s^3}{6}\right]_{0}^{4}$$
> $$F = 8.4957\left(24 + \frac{64}{6}\right) = 8.4957\left(\frac{104}{3}\right) = 294.52\text{ kN}$$
> *(Centroid check: $A = \frac{3 + 5}{2}(4) = 16\text{ m}^2$, trapezoid centroid from top base is $\bar{s} = \frac{4}{3}\cdot\frac{3 + 2(5)}{3 + 5} = \frac{13}{6} = 2.1667\text{ m}$, $\bar{h} = 2.1667\sin 60^\circ = 1.8764\text{ m}$, and $F = 9.81(1.8764)(16) = 294.52\text{ kN}$.)*
> Slant center of pressure by direct ratio $s_{\text{cp}} = \dfrac{\int_0^4 s^2 w(s)\,ds}{\int_0^4 s w(s)\,ds}$:
> $$\int_{0}^{4} s^2(3 + 0.5s)\,ds = \left[s^3 + \frac{s^4}{8}\right]_{0}^{4} = 64 + 32 = 96\text{ m}^4$$
> $$s_{\text{cp}} = \frac{96\text{ m}^4}{104/3\text{ m}^3} = \frac{288}{104} = \frac{36}{13} \approx 2.769\text{ m}$$
>
> > [!success] Answer
> > (a) $F = \boxed{1996.8\text{ lb}\;(\approx 1997\text{ lb})}$, $\;h_{\text{cp}} = \boxed{4.083\text{ ft}}$  
> > (b) $F = \boxed{78.48\text{ kN}}$, $\;h_{\text{cp}} = \boxed{2.167\text{ m}}$  
> > (c) $F = \boxed{294.52\text{ kN}}$, $\;s_{\text{cp}} = \boxed{2.769\text{ m}}$

---

## 3. First moments, centroids, and center of mass

### 3.1 Physical meaning of first moments and Varignon's theorem

If you cut a uniform thin metal plate (a **lamina**) in the shape of a plane region $R$ and try to balance it horizontally on a single needle tip, the unique balance point is its **centroid** $(\bar{x}, \bar{y})$. At that balance point, the total clockwise tipping moment equals the total counterclockwise tipping moment about any axis through $(\bar{x}, \bar{y})$.

Mathematically, **Varignon's theorem** states that the moment of the total area (or weight) concentrated at the centroid equals the sum of the moments of all its differential elements *(DAY 13 Take-Home #46; LESSON-09 p. 166)*. When density $\rho(x, y)$ is uniform, $\rho$ cancels from numerator and denominator so the **center of mass** ($C_m$) and **center of gravity** ($G$) coincide with the geometric **centroid** ($C$). When density varies with position, the mass weights the balance toward the heavier side, and you must integrate $dm = \rho\,dV$ (or $\lambda(x)\,dx$ for a rod).

> [!info] First moments, centroids, and center of mass
> - **Plane lamina of uniform density** (total area $A = \int dA$, strip centroid $(x_c, y_c)$):
> $$M_y = \int x_c\,dA, \qquad M_x = \int y_c\,dA, \qquad \bar{x} = \frac{M_y}{A}, \qquad \bar{y} = \frac{M_x}{A}$$
> - **Vertical strip** ($dA = (y_U - y_L)\,dx$): $x_c = x$ and $y_c = \frac{1}{2}(y_U + y_L)$, which gives:
> $$M_y = \int_a^b x(y_U - y_L)\,dx, \qquad M_x = \frac{1}{2}\int_a^b \left(y_U^2 - y_L^2\right)dx$$
> - **Plane curve (wire) of uniform linear density** ($ds = \sqrt{1 + (y')^2}\,dx$, total length $L = \int ds$):
> $$\bar{x} = \frac{1}{L}\int x\,ds, \qquad \bar{y} = \frac{1}{L}\int y\,ds$$
> - **Variable-density one-dimensional rod** (linear mass density $\lambda(x)$ on $[a, b]$):
> $$M = \int_a^b \lambda(x)\,dx, \qquad x_{\text{cm}} = \frac{1}{M}\int_a^b x\,\lambda(x)\,dx$$
>
> *(Capote & Mandawe p. 216; [[Centroids, Center of Gravity, and Moments of Inertia]] Sec. 1)*

> [!tip] Quick fact
> - **Notice the swapped subscripts ($M_y$ gives $\bar{x}$, $M_x$ gives $\bar{y}$):** $M_y = \int x\,dA$ is the moment **about the $y$-axis**, whose lever arm is the horizontal distance $x$. Similarly, $M_x = \int y\,dA$ is the moment **about the $x$-axis**, whose lever arm is $y$.
> - **Always exploit symmetry first:** if a uniform region is symmetric about the line $x = c$, then $\bar{x} = c$ immediately without integrating.

### 3.2 Standard geometric centroid reference table

Memorizing these seven standard shapes eliminates multi-step integration on board problems involving hydrostatic force, pumping, and Pappus-Guldinus *(Capote & Mandawe pp. 216-219; [[Centroids, Center of Gravity, and Moments of Inertia]] Sec. 2)*:

| Plane shape (dimensions) | Area $A$ | $\bar{x}$ | $\bar{y}$ | Reference origin |
|---|---|---|---|---|
| Rectangle (base $b$, height $h$) | $bh$ | $b/2$ | $h/2$ | Bottom-left corner |
| Right triangle (base $b$, height $h$) | $\frac{1}{2}bh$ | $b/3$ | $h/3$ | Right-angle corner |
| Semicircle (radius $r$) | $\frac{1}{2}\pi r^2$ | $0$ | $\frac{4r}{3\pi}$ | Center of flat diameter |
| Quarter-circle (radius $r$, Q1) | $\frac{1}{4}\pi r^2$ | $\frac{4r}{3\pi}$ | $\frac{4r}{3\pi}$ | Circle center |
| Circular arc (radius $r$, half-angle $\alpha$) | $L = 2r\alpha$ | $\frac{r\sin\alpha}{\alpha}$ | $0$ | Center, bisector along $+x$ |
| Parabolic segment (width $b$, height $h$) | $\frac{2}{3}bh$ | $0$ | $\frac{2}{5}h$ from chord ($\frac{3}{5}h$ from vertex) | Midpoint of flat chord |
| Parabolic spandrel ($y = kx^2$, base $b$, height $h$) | $\frac{1}{3}bh$ | $\frac{3}{4}b$ | $\frac{3}{10}h$ | Vertex at $(0, 0)$ |

![[eai-03-centroids-moments.webp|600]]
*Centroid derivations: (a) parabolic segment $y = 4 - x^2$ above the $x$-axis with vertical strip midpoint $(x, y/2)$ and centroid $(0, 1.6)$ (DAY 13 Take-Home #86); (b) second-quadrant quarter-circle $x^2 + y^2 = 36$ with centroid $(-8/\pi, 8/\pi)$ at distance $\bar{r} = 10 + 8/\pi$ from $y + 10 = 0$ (DAY 13 Take-Home #89).*

> [!example] Worked Example 4. Centroids of plane regions and a variable-density rod
> **(a)** Find the coordinates of the centroid of the plane area bounded by the parabola $y = 4 - x^2$ and the $x$-axis *(DAY 13 Take-Home #86)*.
> **(b)** Derive the centroid $(\bar{x}, \bar{y})$ of the second-quadrant area of the circle $x^2 + y^2 = 36$ by integration *(setup for DAY 13 Take-Home #89)*.
> **(c)** *(Bridge to Engineering Mechanics)* A $1\text{ m}$ thin rod lies along $0 \le x \le 1\text{ m}$ with variable linear mass density $\lambda(x) = 2 + 3x\text{ kg/m}$. Find its total mass $M$ and center of mass $x_{\text{cm}}$.
>
> **Basis.** Use vertical strips $dA = y\,dx$ with midpoint $y_c = y/2$ in (a)-(b), exploit $y$-axis symmetry in (a), and integrate $dm = \lambda(x)\,dx$ in (c).
>
> **(a) Parabolic segment $y = 4 - x^2$ above $y = 0$ ($x \in [-2, 2]$):**
> By symmetry about the $y$-axis, $\bar{x} = 0$. Compute area $A$ and first moment $M_x$ over $[0, 2]$ and double both:
> $$A = 2\int_{0}^{2} (4 - x^2)\,dx = 2\left[4x - \frac{x^3}{3}\right]_{0}^{2} = 2\left(8 - \frac{8}{3}\right) = \frac{32}{3}\text{ sq. units}$$
> $$M_x = 2\cdot\frac{1}{2}\int_{0}^{2} (4 - x^2)^2\,dx = \int_{0}^{2} (16 - 8x^2 + x^4)\,dx$$
> $$M_x = \left[16x - \frac{8x^3}{3} + \frac{x^5}{5}\right]_{0}^{2} = 32 - \frac{64}{3} + \frac{32}{5} = \frac{480 - 320 + 96}{15} = \frac{256}{15}$$
> $$\bar{y} = \frac{M_x}{A} = \frac{256/15}{32/3} = \frac{256}{15}\cdot\frac{3}{32} = \frac{8}{5} = 1.6$$
> *(Table check: parabolic segment of height $h = 4$ has $\bar{y} = \frac{2}{5}(4) = 1.6$ above its flat chord.)*
>
> **(b) Second-quadrant quarter-circle $x^2 + y^2 = 36$ ($r = 6$, $x \in [-6, 0]$, $y = \sqrt{36 - x^2}$):**
> Area is one quarter of the circle: $A = \frac{1}{4}\pi(6)^2 = 9\pi$.
> First moment about the $x$-axis using vertical strips ($y_c = y/2$):
> $$M_x = \frac{1}{2}\int_{-6}^{0} y^2\,dx = \frac{1}{2}\int_{-6}^{0} (36 - x^2)\,dx = \frac{1}{2}\left[36x - \frac{x^3}{3}\right]_{-6}^{0} = \frac{1}{2}\left[0 - (-216 + 72)\right] = 72$$
> $$\bar{y} = \frac{M_x}{A} = \frac{72}{9\pi} = \frac{8}{\pi} \approx 2.5465$$
> By symmetry across the line $y = -x$ in the second quadrant, $\bar{x} = -\bar{y} = -\dfrac{8}{\pi} \approx -2.5465$.
> *(Formula check: $\frac{4r}{3\pi} = \frac{4(6)}{3\pi} = \frac{8}{\pi}$.)*
>
> **(c) Variable-density rod ($\lambda(x) = 2 + 3x\text{ kg/m}$ on $[0, 1\text{ m}]$):**
> $$M = \int_{0}^{1} (2 + 3x)\,dx = \left[2x + \frac{3x^2}{2}\right]_{0}^{1} = 2 + 1.5 = 3.5\text{ kg}$$
> $$\int_{0}^{1} x(2 + 3x)\,dx = \left[x^2 + x^3\right]_{0}^{1} = 1 + 1 = 2\text{ kg}\cdot\text{m}$$
> $$x_{\text{cm}} = \frac{2\text{ kg}\cdot\text{m}}{3.5\text{ kg}} = \frac{4}{7}\text{ m} \approx 0.5714\text{ m}$$
> *(Because density increases toward $x = 1$, $x_{\text{cm}} = 0.571\text{ m}$ sits to the right of the geometric midpoint $0.50\text{ m}$.)*
>
> > [!success] Answer
> > (a) $\boxed{(0,\; 1.6)}$  
> > (b) $\boxed{\left(-\dfrac{8}{\pi},\; \dfrac{8}{\pi}\right) \approx (-2.546,\; 2.546)}$  
> > (c) $M = \boxed{3.5\text{ kg}}$, $\;x_{\text{cm}} = \boxed{\dfrac{4}{7}\text{ m} \approx 0.571\text{ m}}$

---

## 4. Theorems of Pappus-Guldinus

### 4.1 First and Second Propositions derived from centroids

In [[Applications of Integration]], surface areas and volumes of revolution required evaluating $S = 2\pi \int r\,ds$ and $V = 2\pi \int r\,dA$ (cylindrical shells). Look closely at those two integrals: by definition of the centroid, $\int r\,ds = \bar{r}L$ for a curve of length $L$, and $\int r\,dA = \bar{r}A$ for a plane region of area $A$, where $\bar{r}$ is the perpendicular distance from the centroid to the axis of revolution. Substituting those identities directly yields the two **Theorems of Pappus-Guldinus** *(Capote & Mandawe p. 219; DAY 13 Take-Home #48, #50, #99; LESSON-09 pp. 155-157)*:

> [!info] First and Second Theorems of Pappus-Guldinus
> Let a plane curve of length $L$ or a plane region of area $A$ be revolved through a full turn ($2\pi$ radians, or angle $\theta$ in radians for a partial revolution) about a coplanar axis that **does not cross** the curve or region (touching along a boundary edge is allowed):
> - **First Proposition of Pappus (Guldin's First Rule, Surface Area):**
> $$S = \theta\,\bar{r}\,L \xrightarrow{\text{full turn}} S = 2\pi\,\bar{r}\,L$$
> - **Second Proposition of Pappus (Guldin's Second Rule, Volume):**
> $$V = \theta\,\bar{r}\,A \xrightarrow{\text{full turn}} V = 2\pi\,\bar{r}\,A$$
> - **Perpendicular distance from centroid $(\bar{x}, \bar{y})$ to an oblique axis $Ax + By + C = 0$:**
> $$\bar{r} = \frac{|A\bar{x} + B\bar{y} + C|}{\sqrt{A^2 + B^2}}$$
>
> *(Capote & Mandawe p. 219; DAY 13 Take-Home #48, #50, #99; LESSON-09 pp. 155-156)*

> [!tip] Quick fact
> - **Historical trivia tested on Philippine ME boards:** DAY 13 Take-Home #95 and LESSON-09 p. 157 ask which fruits inspired Pappus's propositions, keying **apple and lemon** (a board-review trivia convention, not a physics result). Also note that Guldin's name is sometimes misspelled "Guldrin" in reviewer handouts *(DAY 13 Take-Home #99)*.
> - **Non-crossing rule:** the axis may touch the boundary of the region (such as revolving a triangle about one of its sides, or an ellipse about a tangent line), because every point still lies on one side of the axis. If the axis cuts *through* the interior of the region, overlapping sides sweep the same space twice and Pappus's theorem fails unless you split the region along the axis.
> - **Reverse Pappus:** whenever you already know the volume or surface area of a revolved solid (sphere, cone, torus), divide by $2\pi A$ or $2\pi L$ to recover the centroid $\bar{r}$ in one line without integrating.

![[eai-04-pappus-guldinus.webp|600]]
*Pappus-Guldinus volumes: (a) ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$ revolved about its tangent line $x = 3$ with $\bar{r} = 3$ and $A = 6\pi$ (DAY 13 Take-Home #88); (b) equilateral triangle of side $10\text{ cm}$ revolved about one side with centroid altitude $\bar{r} = h/3$ (DAY 13 Lecture #11 / Take-Home #61).*

> [!example] Worked Example 5. Volumes by Pappus-Guldinus and reverse Pappus for centroids
> **(a)** Determine the volume generated by rotating an equilateral triangle of side $10\text{ cm}$ about one of its sides *(DAY 13 Lecture #11; Take-Home #61)*.
> **(b)** The area enclosed by the ellipse $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$ is revolved about the line $x = 3$. What is the volume generated *(DAY 13 Take-Home #88)*?
> **(c)** The area in the second quadrant of the circle $x^2 + y^2 = 36$ is revolved about the line $y + 10 = 0$. What is the volume generated *(DAY 13 Take-Home #89)*?
> **(d)** *(Reverse Pappus)* Use the known surface area of a sphere ($S = 4\pi r^2$) and Pappus's First Proposition to find the centroid distance $\bar{y}$ of a semicircular wire arc of radius $r$ from its diameter.
>
> **Basis.** Confirm the axis does not cross the interior of any region, evaluate $A$ and $\bar{r}$ from standard geometry or Worked Example 4(b), and apply $V = 2\pi\bar{r}A$ (or $S = 2\pi\bar{r}L$).
>
> **(a) Equilateral triangle ($s = 10\text{ cm}$) about one side:**
> Altitude $h = s\frac{\sqrt{3}}{2} = 5\sqrt{3}\text{ cm}$. Area and centroid distance from the base side:
> $$A = \frac{1}{2}sh = \frac{1}{2}(10\text{ cm})(5\sqrt{3}\text{ cm}) = 25\sqrt{3}\text{ cm}^2$$
> $$\bar{r} = \frac{h}{3} = \frac{5\sqrt{3}}{3}\text{ cm}$$
> Apply Pappus's Second Proposition:
> $$V = 2\pi\bar{r}A = 2\pi\left(\frac{5\sqrt{3}}{3}\text{ cm}\right)\left(25\sqrt{3}\text{ cm}^2\right) = 2\pi\left(\frac{125 \cdot 3}{3}\right) = 250\pi\text{ cm}^3 \approx 785.40\text{ cm}^3$$
> *(Cone check: two identical cones base-to-base, each with radius $R = h = 5\sqrt{3}\text{ cm}$ and height $H = 5\text{ cm}$, give $V = 2\cdot\frac{1}{3}\pi(75)(5) = 250\pi\text{ cm}^3$.)*
>
> **(b) Ellipse $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$ revolved about $x = 3$:**
> Semi-axes are $a = 3$ and $b = 2$, centered at $(0, 0)$. The line $x = 3$ is tangent to the right vertex, so it does not cross the ellipse:
> $$A = \pi a b = \pi(3)(2) = 6\pi\text{ sq. units}, \qquad \bar{r} = |3 - 0| = 3\text{ units}$$
> $$V = 2\pi\bar{r}A = 2\pi(3)(6\pi) = 36\pi^2 \approx 355.31\text{ cu. units}$$
>
> **(c) Second-quadrant circle $x^2 + y^2 = 36$ revolved about $y + 10 = 0$ ($y = -10$):**
> From Worked Example 4(b), the quarter-circle has area $A = 9\pi$ and centroid ordinate $\bar{y} = \dfrac{8}{\pi}$.
> Perpendicular distance from centroid to the horizontal line $y = -10$:
> $$\bar{r} = \bar{y} - (-10) = 10 + \frac{8}{\pi} \approx 12.5465\text{ units}$$
> $$V = 2\pi\bar{r}A = 2\pi\left(10 + \frac{8}{\pi}\right)(9\pi) = 180\pi^2 + 144\pi \approx 1776.53 + 452.39 = 2228.92\text{ cu. units}$$
> *(Note on board key rounding: using $\bar{y} \approx 2.546$ rounds $2\pi(12.546)(9\pi)$ to $2228.83$, which matches Option B in DAY 13 Take-Home #89.)*[^th89-round]
>
> **(d) Reverse Pappus for a semicircular wire arc of radius $r$:**
> Revolving a semicircular arc of length $L = \pi r$ about its diameter generates a full sphere of surface area $S = 4\pi r^2$:
> $$S = 2\pi\bar{y}L \implies 4\pi r^2 = 2\pi\bar{y}(\pi r) \implies \bar{y} = \frac{4\pi r^2}{2\pi^2 r} = \frac{2r}{\pi} \approx 0.6366r$$
> *(Contrast with the solid semicircular **area**, whose centroid sits lower at $\bar{y} = \frac{4r}{3\pi} \approx 0.4244r$ because area fills the interior near the diameter.)*
>
> > [!success] Answer
> > (a) $\boxed{250\pi\text{ cm}^3 \approx 785.40\text{ cm}^3}$  
> > (b) $\boxed{36\pi^2 \approx 355.31\text{ cu. units}}$  
> > (c) $\boxed{180\pi^2 + 144\pi \approx 2228.92\text{ cu. units}}$  
> > (d) $\boxed{\bar{y} = \dfrac{2r}{\pi}}$

---

## 5. Second moments of area (moments of inertia), Parallel-Axis Theorem, and radius of gyration

### 5.1 Physical meaning of $I_x$, $I_y$, and $J_O$

In beam bending, fibers farther from the neutral axis stretch more and also act with a longer lever arm against bending; combining those two proportionalities weights every area element by the **square** of its distance from the axis ($y^2\,dA$). That weighted integral is the **second moment of area** (also called the **area moment of inertia**). Moving the same cross-sectional area farther from the neutral axis (as an I-beam does with its top and bottom flanges) multiplies bending stiffness without adding weight. For circular shafts in torsion, resistance depends on radial distance squared $r^2 = x^2 + y^2$, which defines the **polar moment of inertia** $J_O = I_x + I_y$.

> [!info] Area moments of inertia, Parallel-Axis Theorem, and radius of gyration
> - **General definitions:**
> $$I_x = \int y^2\,dA, \qquad I_y = \int x^2\,dA, \qquad J_O = I_x + I_y = \int (x^2 + y^2)\,dA$$
> - **Parallel-Axis Theorem (Steiner's Theorem):** for any axis parallel to a **centroidal** axis at perpendicular distance $d$:
> $$I = \bar{I} + A d^2$$
> - **Radius of gyration ($k$):** the single distance at which the entire area $A$ could be concentrated to produce the same moment of inertia $I$:
> $$k_x = \sqrt{\frac{I_x}{A}}, \qquad k_y = \sqrt{\frac{I_y}{A}}, \qquad k_O = \sqrt{\frac{J_O}{A}}$$
>
> Units: $I$ and $J_O$ in $\text{mm}^4$, $\text{cm}^4$, $\text{m}^4$, or $\text{in}^4$; $k$ in $\text{mm}$, $\text{cm}$, $\text{m}$, or $\text{in}$.
>
> *(Capote & Mandawe p. 217; [[Centroids, Center of Gravity, and Moments of Inertia]] Sec. 4)*

### 5.2 Single-strip integration rules without the vertical-strip trap

When integrating $I_x$ or $I_y$ with a single differential strip, one rule prevents the most common Calculus 2 board error: **a strip whose long dimension is parallel to the inertia axis has every point at the same distance from that axis, so $dI = (\text{distance})^2\,dA$ works directly; a strip perpendicular to the inertia axis spans a finite range of distances and requires its own rectangular inertia formula.**

Specifically, for a thin vertical rectangle of width $dx$ extending from $y = y_L$ to $y = y_U$ (with $y_U \ge y_L \ge 0$), subtracting the base-axis inertia of the lower rectangle from the upper rectangle gives:

$$dI_x = \frac{1}{3}\left(y_U^3 - y_L^3\right)dx$$

When the strip rests directly on the $x$-axis ($y_L = 0$), this reduces to $dI_x = \frac{1}{3}y^3\,dx$. By exact symmetry, a horizontal strip of thickness $dy$ from $x_L$ to $x_R$ gives $dI_y = \frac{1}{3}(x_R^3 - x_L^3)\,dy$, which reduces to $dI_y = \frac{1}{3}x^3\,dy$ when it touches the $y$-axis.

> [!tip] Quick fact
> - **Strip-selection matrix for single integrals:**
>   - Finding **$I_x$**: **horizontal strip** ($dy$, parallel to $x$-axis) $\implies dI_x = y^2(x_R - x_L)\,dy$; **vertical strip** ($dx$, perpendicular to $x$-axis) $\implies dI_x = \frac{1}{3}(y_U^3 - y_L^3)\,dx$.
>   - Finding **$I_y$**: **vertical strip** ($dx$, parallel to $y$-axis) $\implies dI_y = x^2(y_U - y_L)\,dx$; **horizontal strip** ($dy$, perpendicular to $y$-axis) $\implies dI_y = \frac{1}{3}(x_R^3 - x_L^3)\,dy$.
> - **Source error to avoid:** Capote & Mandawe (p. 217) prints $I_x = \int y_c^2\,dA$ next to a vertical strip. That drops the strip's own centroidal inertia $\frac{1}{12}y^3\,dx$ and underestimates $I_x$ by $25\%$ (giving $\frac{1}{4}y^3\,dx$ instead of $\frac{1}{3}y^3\,dx$).[^mandawe-ix-err]
> - **Minimum-inertia property:** because $A d^2 \ge 0$ in $I = \bar{I} + Ad^2$, the centroidal axis always has the **smallest** moment of inertia among all parallel axes.

![[eai-05-moments-of-inertia.webp|600]]
*Area moments of inertia by integration: (a) vertical strip parallel to the $y$-axis gives $dI_y = x^2 y\,dx$ directly for $x^2 = 8y$ (DAY 13 Take-Home #16, #28); (b) $y^2 = 4x$ and $x = 1$ showing why the full symmetric parabola (Take-Home #93) doubles the first-quadrant $I_x$ (Take-Home #43).*

> [!example] Worked Example 6. Area moments of inertia by vertical and horizontal strip integration
> **(a)** Find the moment of inertia $I_y$ and radius of gyration $k_y$ of the first-quadrant area bounded by the curve $x^2 = 8y$, the line $x = 4$, and the $x$-axis *(DAY 13 Take-Home #16, #28)*.
> **(b)** Find the moment of inertia $I_y$ of the first-quadrant area bounded by $y^2 = 4x$, the line $y = 2$, and the $y$-axis *(DAY 13 Take-Home #30)*.
> **(c)** Find the moment of inertia $I_x$ of the first-quadrant area bounded by $x^2 = 4y$, the line $y = 1$, and the $y$-axis *(DAY 13 Take-Home #36)*.
> **(d)** Compare the moment of inertia $I_x$ of the first-quadrant area bounded by $y^2 = 4x$, the $x$-axis, and $x = 1$ *(DAY 13 Take-Home #43)* with the full area bounded by $y^2 = 4x$ and $x = 1$ *(DAY 13 Take-Home #93)*, and compute $k_x$ for the full region.
>
> **Basis.** Choose the strip orientation that keeps the integrand a clean power of the integration variable, apply $dI = (\text{arm})^2\,dA$ for parallel strips and $\frac{1}{3}(\text{length})^3\,du$ for perpendicular axis-touching strips.
>
> **(a) $I_y$ of $x^2 = 8y$, $x = 4$, $y = 0$ (first quadrant, $x \in [0, 4]$):**
> Use vertical strips (parallel to the $y$-axis) with $y = x^2/8$ and $dI_y = x^2 y\,dx$:
> $$I_y = \int_{0}^{4} x^2\left(\frac{x^2}{8}\right)dx = \frac{1}{8}\int_{0}^{4} x^4\,dx = \frac{1}{8}\left[\frac{x^5}{5}\right]_{0}^{4} = \frac{1024}{40} = \frac{128}{5} = 25.6$$
> Area and radius of gyration $k_y$:
> $$A = \int_{0}^{4} \frac{x^2}{8}\,dx = \left[\frac{x^3}{24}\right]_{0}^{4} = \frac{64}{24} = \frac{8}{3}$$
> $$k_y = \sqrt{\frac{I_y}{A}} = \sqrt{\frac{128/5}{8/3}} = \sqrt{\frac{48}{5}} = \sqrt{9.6} \approx 3.098$$
>
> **(b) $I_y$ of $y^2 = 4x$, $y = 2$, $x = 0$ (first quadrant, $y \in [0, 2]$):**
> Horizontal strips touch the $y$-axis ($0 \le x \le y^2/4$), so $dI_y = \frac{1}{3}x^3\,dy$:
> $$I_y = \frac{1}{3}\int_{0}^{2} \left(\frac{y^2}{4}\right)^3 dy = \frac{1}{192}\int_{0}^{2} y^6\,dy = \frac{1}{192}\left[\frac{y^7}{7}\right]_{0}^{2} = \frac{128}{1344} = \frac{2}{21} \approx 0.0952$$
>
> **(c) $I_x$ of $x^2 = 4y$, $y = 1$, $x = 0$ (first quadrant, $y \in [0, 1]$):**
> Horizontal strips (parallel to the $x$-axis) run from $x = 0$ to $x = 2\sqrt{y}$, so $dI_x = y^2 x\,dy$:
> $$I_x = \int_{0}^{1} y^2\left(2\sqrt{y}\right)dy = 2\int_{0}^{1} y^{5/2}\,dy = 2\left[\frac{2}{7}y^{7/2}\right]_{0}^{1} = \frac{4}{7} \approx 0.5714$$
>
> **(d) Half versus full parabolic region $y^2 = 4x$ and $x = 1$ ($x \in [0, 1]$):**
> For the first-quadrant half *(Take-Home #43)*, vertical strips touch the $x$-axis with $y = 2\sqrt{x}$ and $dI_x = \frac{1}{3}y^3\,dx$:
> $$I_{x,\text{half}} = \frac{1}{3}\int_{0}^{1} \left(2\sqrt{x}\right)^3 dx = \frac{8}{3}\int_{0}^{1} x^{3/2}\,dx = \frac{8}{3}\left[\frac{2}{5}x^{5/2}\right]_{0}^{1} = \frac{16}{15} \approx 1.067$$
> For the full symmetric parabola bounded by $y^2 = 4x$ and $x = 1$ *(Take-Home #93)*, the fourth-quadrant mirror has identical $y^2\,dA$ (since $(-y)^2 = y^2$):
> $$I_{x,\text{full}} = 2\,I_{x,\text{half}} = \frac{32}{15} \approx 2.133$$
> Full area is $A_{\text{full}} = 2\int_0^1 2\sqrt{x}\,dx = \frac{8}{3}$, so the radius of gyration is:
> $$k_x = \sqrt{\frac{32/15}{8/3}} = \sqrt{\frac{4}{5}} = \sqrt{0.8} \approx 0.8944$$
>
> > [!success] Answer
> > (a) $I_y = \boxed{\dfrac{128}{5} = 25.6}$, $\;k_y = \boxed{3.098}$  
> > (b) $I_y = \boxed{\dfrac{2}{21} \approx 0.0952}$  
> > (c) $I_x = \boxed{\dfrac{4}{7} \approx 0.5714}$  
> > (d) Half (Q1): $\boxed{\dfrac{16}{15} \approx 1.067}$; Full: $\boxed{\dfrac{32}{15} \approx 2.133}$, $\;k_x = \boxed{0.894}$

---

## 6. Self-checks

> [!question]- 1. An inverted conical tank is filled to $80\%$ of its total height with water. Why can you still use $W = \gamma V_{\text{liq}}\bar{d}$ without writing a slice integral, whereas a partially filled hemispherical tank requires slice integration?
> > [!success]- Answer
> > Water filling an inverted cone to depth $h$ forms a geometrically similar smaller cone whose volume ($V = \frac{1}{3}\pi r_w^2 h$) and centroid ($\bar{y} = \frac{3}{4}h$ from the vertex) follow the exact same cone formulas. A partially filled hemisphere forms a spherical cap whose centroid does not equal $\frac{3}{8}h$ (and Capote & Mandawe's radical formula fails for $h < r$), so integrating $\pi\gamma\int_0^h (2ry - y^2)(y_{\text{out}} - y)\,dy$ is faster and safer.

> [!question]- 2. Two identical vertical rectangular gates sit in the same reservoir: Gate A has its top edge at the water surface, and Gate B sits $20\text{ m}$ deeper. Which gate has a smaller gap between its centroid and its center of pressure ($h_{\text{cp}} - \bar{h}$)?
> > [!success]- Answer
> > **Gate B** has a much smaller gap. Since $h_{\text{cp}} - \bar{h} = \bar{I}_x/(\bar{h}A)$ and $\bar{I}_x$ and $A$ are identical for both gates, increasing $\bar{h}$ shrinks the offset inversely with depth. At deep submergence, pressure variation across the gate height is small compared with the mean pressure, so the resultant approaches the centroid.

> [!question]- 3. A uniform $10\text{ m}$ cable hangs vertically from a crane. Does winding the first $5\text{ m}$ take twice as much work as winding the last $5\text{ m}$, or three times as much?
> > [!success]- Answer
> > **Three times as much** (with no end load). During the first $5\text{ m}$, the average hanging length is $\frac{10 + 5}{2} = 7.5\text{ m}$, so $W_1 = w(7.5)(5) = 37.5w$. During the last $5\text{ m}$, the average hanging length is $\frac{5 + 0}{2} = 2.5\text{ m}$, so $W_2 = w(2.5)(5) = 12.5w$. The ratio is $37.5/12.5 = 3$.

> [!question]- 4. Why does a semicircular wire arc of radius $r$ have its centroid at $\bar{y} = \frac{2r}{\pi} \approx 0.637r$, whereas a solid semicircular plate of the same radius has its centroid at $\bar{y} = \frac{4r}{3\pi} \approx 0.424r$?
> > [!success]- Answer
> > All the mass of the wire arc sits on the outer rim at radius $r$, so the balance point sits higher. The solid semicircular plate packs more area close to the flat diameter ($y = 0$), which shifts the centroid down toward the base.

> [!question]- 5. A circle of radius $5$ centered at $(2, 3)$ is revolved about the line $x = 4$. Can you apply Pappus's Second Proposition $V = 2\pi \bar{r} A$ with $\bar{r} = |4 - 2| = 2$?
> > [!success]- Answer
> > **No.** Because the distance from the center to the axis ($\bar{r} = 2$) is smaller than the circle's radius ($r = 5$), the line $x = 4$ cuts directly through the interior of the circle. Revolving it would sweep overlapping regions twice and violate the non-crossing condition of Pappus-Guldinus.

> [!question]- 6. Why did Take-Home #43 ($y^2 = 4x$, $x$-axis, $x = 1$) give $I_x = 16/15 \approx 1.067$ while Take-Home #93 ($y^2 = 4x$ and $x = 1$) gave $I_x = 32/15 \approx 2.133$?
> > [!success]- Answer
> > Take-Home #43 explicitly includes the **$x$-axis** as a boundary, which restricts the region to the first quadrant ($y \ge 0$). Take-Home #93 omits the $x$-axis, so the parabola $y = \pm 2\sqrt{x}$ and $x = 1$ enclose a full symmetric region across both quadrants 1 and 4. Because $y^2$ is even, both halves contribute positively and identically and double $I_x$.

> [!question]- 7. A student computes the radius of gyration $k_y$ of a region confined to $0 \le x \le 4$ and obtains $k_y = 4.35$. Without re-integrating, how do you know the answer is wrong?
> > [!success]- Answer
> > The radius of gyration $k_y = \sqrt{\frac{1}{A}\int x^2\,dA}$ is the root-mean-square distance of all area elements from the $y$-axis. Because every point in the region satisfies $0 \le x \le 4$, the RMS distance must lie strictly inside $[0, 4]$; $4.35 > 4$ is physically impossible.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Pumping liquids out of tanks (full or partial)
- **Spot it:** "cylindrical / conical / hemispherical tank", "water is $h$ m deep", "pumped to a point $c$ above the top".
- **3-Minute Steps:**
  1. Check if the liquid body is a cylinder, full/partial inverted cone, or full hemisphere. If yes, compute $V_{\text{liq}}$ and centroid lift $\bar{d} = y_{\text{out}} - \bar{y}$, then multiply $W = \gamma V_{\text{liq}}\bar{d}$.
  2. For a partial hemisphere or non-standard shape, set $y = 0$ at the bottom and integrate $W = \gamma\pi\int_0^{h_w} x(y)^2(y_{\text{out}} - y)\,dy$.
  3. Match the requested output unit: $\text{kJ} = \text{kN}\cdot\text{m}$ ($\gamma_w = 9.81\text{ kN/m}^3$), $\text{ft}\cdot\text{lb}$ ($\gamma_w = 62.4\text{ lb/ft}^3$), or $\text{ft}\cdot\text{tons}$ ($\div 2000$).
- **Traps & conventions:** forgetting to add the discharge height above the rim to $\bar{d}$; using $\rho = 1000\text{ kg/m}^3$ without multiplying by $g = 9.81\text{ m/s}^2$; using Capote & Mandawe's wrong spherical-cap $\bar{y}$ formula for partial hemispheres.
- **Sanity check:** $W$ must lie strictly between $(\gamma V_{\text{liq}})(\text{min lift})$ and $(\gamma V_{\text{liq}})(\text{max lift})$.

### Pattern 2: Variable-force work (springs, cables, and leaking loads)
- **Spot it:** "natural length $L_0$", "winding up the first/last $d$ m of cable", "weight loss proportional to".
- **3-Minute Steps:**
  1. **Springs:** subtract $L_0$ first ($x = L - L_0$), find $k = F/x$, and evaluate $W = \frac{1}{2}k(x_2^2 - x_1^2)$.
  2. **Cables:** write the remaining hanging length $L(x)$ over the wound interval and integrate $\int [P + wL(x)]\,dx$ (or multiply average tension by wound distance).
  3. **Leaking loads:** fit the loss constant $k$ from total loss at $y = H$, then integrate $\int_0^H w(y)\,dy$.
- **Traps & conventions:** mixing $\text{in}$ and $\text{ft}$ in spring work ($\div 12$); confusing "first $20\text{ m}$" with "last $20\text{ m}$"; multiplying $\text{kg}\cdot\text{m}$ board problems by $9.81$.
- **Sanity check:** for linear tension $F(x)$, check $W = \frac{F_{\text{start}} + F_{\text{end}}}{2}\cdot\Delta x$.

### Pattern 3: Hydrostatic fluid force and center of pressure
- **Spot it:** "submerged vertically", "inclined at $\theta$", "rectangular/square/triangular/parabolic gate", "center of pressure".
- **3-Minute Steps:**
  1. Find the submerged area $A$ and vertical centroid depth $\bar{h}$ measured **downward from the free surface**.
  2. Compute $F = \gamma \bar{h} A$ directly (use horizontal strip integration $\gamma\int h(y)w(y)\,dy$ only when the shape's centroid is not in the standard table).
  3. If asked for center of pressure, compute $s_{\text{cp}} = \bar{s} + \frac{\bar{I}_x}{\bar{s}A}$ (using vertical depth $h$ when $\theta = 90^\circ$).
- **Traps & conventions:** measuring $\bar{h}$ from the tank bottom instead of the liquid surface; placing the center of pressure above or at the centroid.
- **Sanity check:** verify $F = \gamma A h_{\text{eff}}$ with $h_{\min} < \bar{h} < h_{\text{cp}} < h_{\max}$.

### Pattern 4: Centroids and Theorems of Pappus-Guldinus
- **Spot it:** "centroid of the area", "revolved about the line $Ax + By + C = 0$", "revolved about $x = k$ or $y = k$".
- **3-Minute Steps:**
  1. Use the standard table for triangles, circles, quarter-circles, ellipses, and parabolic segments; integrate $M_x, M_y$ only for non-standard curves.
  2. Check that the axis does not cut through the interior of the region, then compute $\bar{r} = \frac{|A\bar{x} + B\bar{y} + C|}{\sqrt{A^2 + B^2}}$.
  3. Multiply $V = 2\pi\bar{r}A$ (Second Proposition) or $S = 2\pi\bar{r}L$ (First Proposition).
- **Traps & conventions:** forgetting the sign of $\bar{x}$ or $\bar{y}$ in quadrants 2, 3, or 4 when computing distance to a shifted line (such as $y = -10$); confusing semicircle area centroid ($\frac{4r}{3\pi}$) with arc centroid ($\frac{2r}{\pi}$).
- **Sanity check:** compare $V = 2\pi\bar{r}A$ against a simple bounding cylinder or torus.

### Pattern 5: Area moments of inertia and radius of gyration
- **Spot it:** "moment of inertia about the $x$-axis / $y$-axis", "bounded by parabola and line", "radius of gyration".
- **3-Minute Steps:**
  1. Check whether the problem says "first quadrant" or includes the coordinate axis (half region) versus omitting it (full symmetric region).
  2. Choose the strip orientation that keeps the integral polynomial: parallel strip uses $(\text{arm})^2\,dA$; perpendicular axis-touching strip uses $\frac{1}{3}(\text{length})^3\,du$.
  3. For shifted parallel axes on standard shapes, always transfer from $\bar{I}$ via $I = \bar{I} + Ad^2$, then $k = \sqrt{I/A}$.
- **Traps & conventions:** applying $dI_x = y_c^2\,dA$ to a vertical strip (must be $\frac{1}{3}y^3\,dx$); missing the factor of $2$ on a full symmetric parabola; transferring from a base axis instead of the centroidal axis.
- **Sanity check:** $k$ must be strictly smaller than the maximum coordinate of the region from the inertia axis.

---

## Appendix A. Formula sheet

**Mechanical work** *(Capote & Mandawe pp. 211-216)*:
- Variable force: $W = \int_a^b F(x)\,dx$ ($\text{J}$ or $\text{ft}\cdot\text{lb}$).
- Hooke's Law spring ($x = L - L_0$): $F = kx$, $W = \frac{1}{2}k(x_2^2 - x_1^2)$.
- Pumping liquid: $W = \gamma\int_a^b A(y)(y_{\text{out}} - y)\,dy = \gamma V_{\text{liq}}\bar{d}$, where $\gamma_w = 9.81\text{ kN/m}^3 = 62.4\text{ lb/ft}^3$, $1\text{ ton} = 2000\text{ lb}$.
- Full-tank rim-discharge shortcuts: Cylinder $\frac{1}{2}\pi\gamma r^2 h^2$; Inverted cone $\frac{1}{12}\pi\gamma r^2 h^2$; Hemisphere $\frac{1}{4}\pi\gamma r^4$.
- Hoisting cable / leaking load: $W = \int_{x_1}^{x_2}[P + wL(x)]\,dx$; $W = \int_0^H w(y)\,dy$.

**Hydrostatic fluid force and center of pressure**:
- Strip integral (vertical): $F = \gamma\int_a^b h(y)w(y)\,dy$; (inclined at $\theta$): $F = \gamma\sin\theta\int_{s_1}^{s_2} s\,w(s)\,ds$.
- Centroid shortcut: $F = \gamma\bar{h}A$ ($\text{kN}$ or $\text{lb}$).
- Center of pressure: $s_{\text{cp}} = \bar{s} + \dfrac{\bar{I}_x}{\bar{s}A}$ (vertical: $h_{\text{cp}} = \bar{h} + \dfrac{\bar{I}_x}{\bar{h}A}$).

**Centroids and Pappus-Guldinus** *(Capote & Mandawe pp. 216, 219)*:
- Plane lamina: $\bar{x} = \dfrac{1}{A}\int x_c\,dA$, $\;\bar{y} = \dfrac{1}{A}\int y_c\,dA$; vertical strip $M_x = \frac{1}{2}\int(y_U^2 - y_L^2)\,dx$.
- Wire arc: $\bar{x} = \frac{1}{L}\int x\,ds$, $\;\bar{y} = \frac{1}{L}\int y\,ds$; Variable rod: $x_{\text{cm}} = \frac{\int x\lambda(x)\,dx}{\int \lambda(x)\,dx}$.
- Pappus First (surface area): $S = 2\pi\bar{r}L$; Pappus Second (volume): $V = 2\pi\bar{r}A$; oblique line $\bar{r} = \dfrac{|A\bar{x} + B\bar{y} + C|}{\sqrt{A^2 + B^2}}$.

**Second moments of area** *(Capote & Mandawe p. 217)*:
- Definitions: $I_x = \int y^2\,dA$, $\;I_y = \int x^2\,dA$, $\;J_O = I_x + I_y$.
- Single-strip rules: vertical strip $dI_x = \frac{1}{3}(y_U^3 - y_L^3)\,dx$, $dI_y = x^2(y_U - y_L)\,dx$; horizontal strip $dI_x = y^2(x_R - x_L)\,dy$, $dI_y = \frac{1}{3}(x_R^3 - x_L^3)\,dy$.
- Parallel-Axis Theorem: $I = \bar{I} + Ad^2$; Radius of gyration: $k = \sqrt{I/A}$.

---

## Appendix B. Board traps

1. **Plugging total spring lengths into Hooke's Law.** Subtract natural length $L_0$ before squaring, and use $x_2^2 - x_1^2$, never $(x_2 - x_1)^2$.
2. **Missing $x$ in Capote & Mandawe's spring integral.** Book p. 216 omits $x$ inside $W = k\int_{x_1}^{x_2} dx$; the true integrand is $kx\,dx$.[^mandawe-spring-x]
3. **Wrong specific weight unit for water.** Capote & Mandawe (p. 213) prints $\gamma_w = 9.81\text{ kg/m}^3$; true specific weight is $9.81\text{ kN/m}^3$ ($9810\text{ N/m}^3$), while density is $1000\text{ kg/m}^3$.[^mandawe-gamma-unit]
4. **Using Capote & Mandawe's spherical-cap centroid formula for partial hemispheres.** Book p. 216 prints $\bar{y} = \frac{3}{8}\sqrt{2rh - h^2}$, which fails whenever $h \neq r$; integrate horizontal slices directly.[^mandawe-cap-err]
5. **Forgetting to add the above-rim discharge height.** When water is pumped $10\text{ m}$ above the top of a $20\text{ m}$ cistern, $y_{\text{out}} = 30\text{ m}$, not $20\text{ m}$.
6. **Confusing "first $20\text{ m}$" with "last $20\text{ m}$" in cable hoisting.** The first $20\text{ m}$ lifts a heavier hanging cable ($14{,}000\text{ kg}\cdot\text{m}$) than the last $20\text{ m}$ ($10{,}800\text{ kg}\cdot\text{m}$).
7. **Multiplying gravitational-unit cable answers by $9.81$.** When options are in $\text{kg}\cdot\text{m}$ ($\text{kgf}\cdot\text{m}$), leave forces in $\text{kgf}$.
8. **Assuming hydrostatic force acts at the centroid.** Magnitude uses $\bar{h}$ ($F = \gamma\bar{h}A$), but the line of action lies deeper at $s_{\text{cp}} = \bar{s} + \bar{I}_x/(\bar{s}A)$.
9. **Forgetting quadrant signs in Pappus centroid distance.** For a second-quadrant quarter-circle ($\bar{y} = +8/\pi$) revolved about $y = -10$, the distance is $10 + 8/\pi$, not $10 - 8/\pi$.
10. **Applying Pappus-Guldinus to an axis that crosses the region.** If the line cuts through the interior, volumes double-count and the theorem does not apply.
11. **Using $dI_x = y_c^2\,dA$ on a vertical strip.** Capote & Mandawe (p. 217) prints this next to a vertical strip; vertical strips touching the $x$-axis require $dI_x = \frac{1}{3}y^3\,dx$.[^mandawe-ix-err]
12. **Missing the factor of 2 between half-parabola and full-parabola $I_x$.** Read whether the $x$-axis is listed as a boundary (Take-Home #43 gives $16/15$; Take-Home #93 omits the $x$-axis and gives $32/15$).

---

## Appendix C. Source index

| Source | Items / Pages | Pack section | Notes |
|---|---|---|---|
| DAY 13 *Integral Calculus 2* Lecture Problems | #11, #21-26 | Sec. 1, Sec. 4 | #11 worked in Ex. 5(a); #26 worked in Ex. 1(b); #21 extended in Ex. 2(a); #12-20, #22-25, #27-32 live in [[Applications of Integration]] |
| DAY 13 *Integral Calculus 2* Take-Home Problems | #5, #14, #16, #19, #28, #30, #32, #33, #36, #43, #44, #46, #48, #50, #61, #76, #86, #88, #89, #93, #95, #99 | Sec. 1-5 | All 22 problems mapped directly into worked examples, theory blocks, or quick facts |
| Capote & Mandawe, *Engineering Mathematics & Sciences* | Ch. 8, book pp. 211-220 | Sec. 1, Sec. 3-5, App. A-B | Source formulas for work, centroids, moments of inertia, Pappus; 4 printed errors footnoted |
| LESSON-09 *Calculus* Review Slides | pp. 155-157, 166 | Sec. 3.1, Sec. 4.1 | Varignon's theorem, Pappus First & Second Propositions, board trivia |
| [[Applications of Integration]] | Sec. 4-6 | Cross-referenced throughout | Prerequisite pack; notation and unit conventions kept identical |
| [[Centroids, Center of Gravity, and Moments of Inertia]] | Sec. 1-4 | Sec. 2-3, Sec. 5 | Statics bridge pack; standard centroid table and hydrostatic pressure notation aligned |

### Figure manifest

| File | Section | Basis |
|---|---|---|
| `eai-01-work-pumping-cables.webp` | Sec. 1.2 | Drawn from DAY 13 Take-Home #44, Lecture #26, and Lecture #21 cable tension profile |
| `eai-02-hydrostatic-force-cp.webp` | Sec. 2.2 | Drawn from DAY 13 Take-Home #5 pressure prism and inclined trapezoidal gate derivation |
| `eai-03-centroids-moments.webp` | Sec. 3.2 | Drawn from DAY 13 Take-Home #86 ($y = 4 - x^2$) and Take-Home #89 (Q2 quarter-circle) |
| `eai-04-pappus-guldinus.webp` | Sec. 4.1 | Drawn from DAY 13 Take-Home #88 (ellipse about $x = 3$) and Lecture #11 (equilateral triangle) |
| `eai-05-moments-of-inertia.webp` | Sec. 5.2 | Drawn from DAY 13 Take-Home #16/#28 ($x^2 = 8y$) and Take-Home #43 vs. #93 ($y^2 = 4x$) |

---

[^mandawe-spring-x]: Capote & Mandawe (p. 216) prints the spring work integral as $W = k\int_{x_1}^{x_2} dx$ and omits the variable $x$ from Hooke's Law $F = kx$. The correct integral is $W = k\int_{x_1}^{x_2} x\,dx = \frac{1}{2}k(x_2^2 - x_1^2)$.
[^mandawe-gamma-unit]: Capote & Mandawe (p. 213) prints the specific weight of water as $\gamma_w = 9.81\text{ kg/m}^3$. Mass density is $\rho_w = 1000\text{ kg/m}^3$, and specific weight is $\gamma_w = \rho_w g = 9810\text{ N/m}^3 = 9.81\text{ kN/m}^3$.
[^mandawe-cap-err]: Capote & Mandawe (p. 216) prints $\bar{y} = \frac{3}{8}\sqrt{2rh - h^2}$ for the centroid of a partially filled hemispherical tank. That expression matches the exact centroid only when $h = r$; for any $h < r$, integrate horizontal slices directly.
[^th19-pi]: DAY 13 Take-Home #19 prints Option A as $155{,}260.65\text{ ft}\cdot\text{lb}$ due to intermediate rounding of $\pi$ and volume. Using full precision gives $62.4(144\pi)(5.5) = 155{,}260.02\text{ ft}\cdot\text{lb}$.
[^th89-round]: DAY 13 Take-Home #89 prints Option B as $2228.83$ using a rounded centroid $\bar{y} \approx 2.546$ in $2\pi(12.546)(9\pi)$. Full precision gives $180\pi^2 + 144\pi = 2228.92$.
[^mandawe-ix-err]: Capote & Mandawe (p. 217) prints $I_x = \int y_c^2\,dA$ alongside a vertical strip diagram. For a vertical strip of height $y$ resting on the $x$-axis, the Parallel-Axis Theorem adds $\bar{I}_x = \frac{1}{12}y^3\,dx$ to $A(y/2)^2 = \frac{1}{4}y^3\,dx$ to produce $dI_x = \frac{1}{3}y^3\,dx$.
