---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Integral calculus"
drill: calc2-applications-of-integration
board-subject: MESL
tags:
  - calculus-2
  - integral-calculus
  - applications-of-integration
  - reviewer
---

# Applications of Integration - Reviewer

> [!abstract] What this lesson asks for
> - Plane areas using vertical ($dx$) and horizontal ($dy$) strips, plus sign splits for total geometric area.
> - Volumes of revolution (Disk, Washer, Shell, shifted axes) and known cross-sections.
> - Arc length, parabolic arc length, Euler's ellipse bound, and surface area of revolution.
> - Mechanical work: springs, tank pumping, hoisting cables, and leaking loads.
> - Hydrostatic fluid force on submerged plates via strip integration and $F = \gamma \bar{h} A$.
> - Centroids, Pappus-Guldinus (including oblique axes), moments of inertia ($I_x, I_y, J_0$), Parallel-Axis Theorem, and radius of gyration.

Full treatment, derivations, and every worked step: [[Applications of Integration]].

## 1. Terms

- **Vertical ($dx$) vs. horizontal ($dy$) strip:** Differential rectangle for plane area; choose the direction where the strip crosses the same two curves throughout.
- **Signed integral vs. geometric area:** $\int_a^b f(x),dx$ cancels area below the $x$-axis; geometric area splits at every root in $(a, b)$.
- **Disk, Washer, and Shell:** A strip perpendicular to the axis sweeps a Disk (flush) or Washer (gap); a parallel strip sweeps a Cylindrical Shell.
- **Arc length differential ($ds$):** Hypotenuse $\sqrt{dx^2 + dy^2}$ along a smooth curve.
- **Catenary and catenoid:** Hanging uniform cable ($y = a\cosh(x/a)$); revolving it about its symmetry axis creates a catenoid (minimal surface).
- **Hooke's Law:** $F(x) = kx$, where $x = L - L_0$ is deformation from natural length $L_0$.
- **Specific weight ($\gamma$):** Weight per unit volume, $\gamma = \rho g$. Water: $9.81\text{ kN/m}^3$ ($9810\text{ N/m}^3$) or $62.4\text{ lb/ft}^3$.
- **Pascal's law:** Static liquid gauge pressure increases linearly downward from the free surface ($p = \gamma h$).
- **Centroid ($\bar{x}, \bar{y}$):** First moment divided by total area $A$ or volume $V$.
- **Pappus-Guldinus:** Non-crossing curve revolved gives $S = 2\pi \bar{r} L$; non-crossing area gives $V = 2\pi \bar{r} A$.
- **Second moment of area ($I_x, I_y, J_0$):** Weights area by squared distance to the axis; $J_0 = I_x + I_y$.
- **Parallel-Axis Theorem:** Transfers inertia from the centroidal axis ($\bar{I}$) to any parallel axis at distance $d$.
- **Radius of gyration ($k$):** Distance where all area $A$ gives the same $I$.

## 2. Formulas

**Plane areas** (sq. units): $$A = \int_a^b (y_U - y_L),dx = \int_c^d (x_R - x_L),dy$$

![[c2-3-01.png|420]]
*Vertical ($dx$) and horizontal ($dy$) strip orientations. Capote & Mandawe pp. 208-209.*

**Volumes of solids** (cu. units; $R, r \ge 0$ from axis of revolution): $$V_{\text{disk}} = \pi\int_a^b R^2,du, \qquad V_{\text{washer}} = \pi\int_a^b (R^2 - r^2),du$$ $$V_{\text{shell}} = 2\pi\int_a^b r,h,du, \qquad V_{\text{slice}} = \int_a^b A(x),dx$$

- Shifted axis: right of $x = k$ uses $x - k$; left uses $k - x$; above $y = k$ uses $y - k$; below uses $k - y$.
- Cross-section area for chord $s = y_U - y_L$: square $s^2$; equilateral triangle $\frac{\sqrt{3}}{4}s^2$; semicircle $\frac{\pi}{8}s^2$; isosceles right triangle $\frac{1}{4}s^2$ (hypotenuse $s$) or $\frac{1}{2}s^2$ (leg $s$).

![[c2-3-02.png|420]]
*Washer, shifted-axis shell ($x = -2$), and square cross-section slicing. DAY 13 Lecture #3, #4.*

**Arc length and surface area** (units; sq. units): $$s = \int_{x_1}^{x_2}\sqrt{1 + (y')^2},dx = \int_{y_1}^{y_2}\sqrt{1 + (x')^2},dy, \qquad S = 2\pi\int r,ds$$

- Parabolic segment (span $b$, rise $a$): $L = \frac{C}{2} + \frac{b^2}{8a}\ln!\left(\frac{4a+C}{b}\right)$, $C = \sqrt{16a^2+b^2}$.
- Ellipse perimeter bound (Euler): $P \approx 2\pi\sqrt{(a^2+b^2)/2}$ (exact is $4aE(e)$).
- Axis distance $r$: $|y|$ about $x$-axis, $|x|$ about $y$-axis, $|x-k|$ about $x=k$, $|y-k|$ about $y=k$.

![[c2-3-03.png|420]]
*Arc-length differential $ds$ and surface-area band $dS = 2\pi r,ds$. Capote & Mandawe pp. 217-218.*

**Work** ($\text{J}=\text{N}\cdot\text{m}$; $1\text{ ft}\cdot\text{lb}=12\text{ in}\cdot\text{lb}$; $1\text{ short ton}=2000\text{ lb}$): $$W_{\text{spring}} = \frac{1}{2}k(x_2^2 - x_1^2), \qquad W_{\text{pump}} = \gamma\int_a^b A(y)(y_{\text{out}} - y),dy = \gamma V_{\text{liq}}\bar{d}$$

- Full rim-discharge tanks: cylinder $\frac{1}{2}\pi\gamma r^2h^2$; inverted cone $\frac{1}{12}\pi\gamma r^2h^2$; hemisphere $\frac{1}{4}\pi\gamma r^4$.
- Cable: $W = \int_{y_1}^{y_2} [P + wL(y)],dy$. Leaking load: $W = \int_0^H w(y),dy$.

![[c2-3-04.png|420]]
*Spring work area, conical tank pumping, and partial hemisphere. DAY 13 Lecture #24, Take-Home #1.*

**Hydrostatic fluid force** ($\text{kN}$ or $\text{lb}$): $$F = \gamma\int_a^b h(y)w(y),dy = \gamma\bar{h}A$$

- Inclined plate at angle $\theta$: $h(s) = s\sin\theta$. Vertical triangle: base at surface $\bar{h} = H/3$; vertex at surface $\bar{h} = 2H/3$.

![[c2-3-05.png|420]]
*Vertical triangular plate and parabolic trough end plate. DAY 13 Lecture #31, #32.*

**Centroids, Pappus-Guldinus, and moments of inertia:** $$\bar{x}=\frac{1}{A}\int x_c,dA,\quad \bar{y}=\frac{1}{A}\int y_c,dA,\quad \bar{y}_{\text{solid}}=\frac{1}{V}\int y_c,dV$$ $$S=2\pi\bar{r}L,\quad V=2\pi\bar{r}A,\quad d=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}$$ $$I_x=\int y^2,dA,\quad I_y=\int x^2,dA,\quad I=\bar{I}+Ad^2,\quad k=\sqrt{\frac{I}{A}}$$

- Strip rules ($0 \le y \le y(x)$ or $0 \le x \le x(y)$): vertical strip $dI_x = \frac{1}{3}y^3,dx$, $dI_y = x^2y,dx$; horizontal strip $dI_x = y^2x,dy$, $dI_y = \frac{1}{3}x^3,dy$.
- Standard $\bar{I}_x$: rectangle $\frac{bh^3}{12}$ ($I_{\text{base}}=\frac{bh^3}{3}$); triangle $\frac{bh^3}{36}$ ($I_{\text{base}}=\frac{bh^3}{12}$, $I_{\text{vertex}}=\frac{bh^3}{4}$); circle $\frac{\pi r^4}{4}$ ($I_{\text{tan}}=\frac{5\pi r^4}{4}$).

![[c2-3-06.png|420]]
*Centroid, oblique-axis Pappus ($d=6$), and triangle inertia shifts. DAY 13 Lecture #13, #15-17.*

## 3. Worked answers

**1. Plane areas**

- (a) $x = y^2$ and $y = x - 2$: $y^2 = y+2 \implies y = -1,;2$ $A = \int_{-1}^{2}(y+2-y^2),dy = \frac{10}{3} - \left(-\frac{7}{6}\right) = \boxed{\frac{9}{2}=4.5\text{ sq. units}}$
- (b) $y = \sin x$ on $[0, 2\pi]$: $A = \int_0^\pi \sin x,dx + \int_\pi^{2\pi} (-\sin x),dx = 2+2 = \boxed{4\text{ sq. units}}$

**2. Volumes of revolution**

- (a) $y^2 = x$ and $x^2 = y$ about $y$-axis ($y\in[0,1]$): $V = \pi\int_0^1 \left[(\sqrt{y})^2-(y^2)^2\right]dy = \pi\left(\frac{1}{2}-\frac{1}{5}\right) = \boxed{\frac{3\pi}{10}\approx 0.9425\text{ cu. units}}$
- (b) $x^2 = 4y$ and $x = 4 - 2y$ about $x = 3$ ($x\in[-4,2]$): $r(x)=3-x,\quad h(x)=2-\frac{x}{2}-\frac{x^2}{4}$ $V = \frac{\pi}{2}\int_{-4}^{2}(3-x)(8-2x-x^2),dx = \frac{\pi}{2}\left[\frac{64}{3}+\frac{368}{3}\right] = \boxed{72\pi\approx 226.20\text{ cu. units}}$

**3. Known cross-section** ($x^2+y^2\le 4$, equilateral triangles $\perp$ $x$-axis):

- $s(x)=2\sqrt{4-x^2},\quad I_s = 8\int_0^2(4-x^2),dx = \frac{128}{3}$
- $V = \frac{\sqrt{3}}{4}\left(\frac{128}{3}\right) = \boxed{\frac{32\sqrt{3}}{3}\approx 18.48\text{ cu. units}}$

**4. Arc length and surface area**

- (a) Parabolic arch ($b=12\text{ m}$, $a=4\text{ m}$): $C = \sqrt{16(4)^2+12^2} = 20\text{ m}$ $L = \frac{20}{2} + \frac{144}{32}\ln!\left(\frac{36}{12}\right) = 10 + 4.5\ln 3 = \boxed{14.94\text{ m}}$
- (b) Parabolic reflector ($R=6\text{ cm}$, depth $4\text{ cm}$, about $y$-axis): $y=\frac{x^2}{9},\quad y'=\frac{2x}{9},\quad u=1+\frac{4x^2}{81};(1\to 25/9)$ $S = 2\pi\left(\frac{81}{8}\right)\int_1^{25/9} u^{1/2},du = \frac{27\pi}{2}\left(\frac{125}{27}-1\right) = \boxed{49\pi\approx 153.94\text{ cm}^2}$

**5. Mechanical work**

- (a) Spring ($L_0=10\text{ in}$, $k=10\text{ lb/in}$, $13\text{ in}$ to $15\text{ in}$): $W = \frac{1}{2}(10\text{ lb/in})(5^2-3^2)\text{ in}^2 = 80\text{ in}\cdot\text{lb} = \boxed{6.667\text{ ft}\cdot\text{lb}}$
- (b) Inverted cone ($R=2\text{ m}$, $H=5\text{ m}$, $\rho=800\text{ kg/m}^3$, rim $+3\text{ m}$): $\gamma=7848\text{ N/m}^3,\quad V=\frac{20\pi}{3}\text{ m}^3,\quad \bar{d}=\frac{5}{4}+3=4.25\text{ m}$ $W = (7848)\left(\frac{20\pi}{3}\right)(4.25) = \boxed{698{,}565\text{ N}\cdot\text{m}}$
- (c) $60\text{ m}$ cable ($4\text{ kg/m}$), $500\text{ kg}$ load, last $20\text{ m}$: $W = \int_0^{20}[500+4(20-x)],dx = \left[580x-2x^2\right]_0^{20} = \boxed{10{,}800\text{ kg}\cdot\text{m}}$

**6. Hydrostatic force, Pappus-Guldinus, and inertia**

- (a) Parabolic trough ($b=8\text{ ft}$, $h=4\text{ ft}$, $\gamma=45\text{ lb/ft}^3$): $F = (45\text{ lb/ft}^3)\left(\frac{2}{5}\cdot 4\text{ ft}\right)\left(\frac{2}{3}\cdot 8\cdot 4\text{ ft}^2\right) = \boxed{1536\text{ lb}}$
- (b) Circle $x^2+y^2-4x-6y-12=0$ about $3x+4y-48=0$: $C(2,3),\quad r=5,\quad A=25\pi,\quad d=\frac{|6+12-48|}{5}=6$ $V = 2\pi(6)(25\pi) = \boxed{300\pi^2\approx 2960.88\text{ cu. units}}$
- (c) Triangle ($b=10\text{ cm}$, $h=16.2\text{ cm}$, $A=81\text{ cm}^2$): $\bar{I}_x = \frac{10(16.2)^3}{36} = \boxed{1180.98\text{ cm}^4},\quad I_{\text{base}} = \frac{10(16.2)^3}{12} = \boxed{3542.94\text{ cm}^4}$ $I_{\text{vertex}} = \bar{I}_x + A(2h/3)^2 = \boxed{10{,}628.82\text{ cm}^4},\quad k_c = \sqrt{\frac{1180.98}{81}} = \boxed{3.82\text{ cm}}$

## 4. Traps

- **Signed vs. geometric area:** Split at roots ($y=\sin x$ on $[0,2\pi]$ gives $4$, not $0$).
- **Washer algebra:** $\pi(R-r)^2 \neq \pi(R^2-r^2)$; square each radius before subtracting.
- **Shifted-axis radius:** Write `(larger coord) - (smaller coord)` relative to $x=k$ or $y=k$ so $r \ge 0$.
- **Swapped labels (AERC Day 18, p. 3):** Follow $dy$ vs. $dx$, not the swapped printed headings.
- **Missing radical in $ds$:** Surface area uses $2\pi\int r,ds$, not $2\pi\int r,dx$.
- **Ellipse perimeter (Capote & Mandawe p. 218):** $2\pi\sqrt{(a^2+b^2)/2}$ is an upper-bound approximation, not exact.
- **Spring length and typo:** Subtract $L_0$ first and use $\frac{1}{2}k(x_2^2-x_1^2)$. Capote & Mandawe (p. 216) omits $x$ in $k\int dx$.
- **Water $\gamma_w$ typo (Capote & Mandawe p. 213):** Printed as $9.81\text{ kg/m}^3$; true value is $9.81\text{ kN/m}^3$.
- **Spherical-cap centroid typo (Capote & Mandawe p. 216):** $\frac{3}{8}\sqrt{2rh-h^2}$ fails when $h\neq r$; integrate slices directly.
- **"First" vs. "last" cable:** Last $20\text{ m}$ of $60\text{ m}$ moves $L$ from $20\text{ m}$ to $0\text{ m}$, not $60\text{ m}$ to $40\text{ m}$.
- **Hydrostatic depth reference:** Measure $\bar{h}$ downward from the free liquid surface, never from the tank bottom.
- **Vertical-strip $I_x$ error (Capote & Mandawe p. 217):** Prints $\int y_c^2,dA$ beside a vertical strip; use $dI_x = \frac{1}{3}y^3,dx$.
- **Parallel-Axis starting point:** Always shift from $\bar{I}$, never directly from base to vertex.
- **Revolved polygon surface area:** DAY 13 Lecture #7 keys total closed cylinder area ($42\pi\text{ cm}^2$) including both ends.
