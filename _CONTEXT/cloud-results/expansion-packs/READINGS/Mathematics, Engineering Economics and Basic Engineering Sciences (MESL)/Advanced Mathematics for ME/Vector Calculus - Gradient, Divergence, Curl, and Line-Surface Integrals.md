---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Advanced math: matrices, vectors & complex numbers"
subtopic:
  - "Vectors"
  - "Hyperbolic & special functions"
concepts:
  - vector-valued functions, space curves, arc length, and the Frenet-Serret TNB frame
  - curvature, torsion, and tangential-normal acceleration decomposition
  - scalar and vector fields, del operator, gradient, divergence, curl, and Laplacian
  - vector differential identities, irrotational (conservative) and solenoidal (incompressible) fields
  - curvilinear coordinates (cylindrical and spherical) differential operators
  - scalar and vector line integrals, work, circulation, path independence, and scalar potentials
  - parametric surfaces, surface area, scalar surface integrals, and vector flux integrals
  - Green's Theorem (circulation-curl and flux-divergence forms in the plane)
  - Stokes' Theorem and Gauss's Divergence Theorem with ME fluid and heat-transfer applications
board-subject: MESL
status: unread
sources:
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 10 (pp. 244-290)"
  - "AERC Review Handout, Day 02 (Complex Numbers & Vectors), pp. 2-3"
  - "Erwin Kreyszig, Advanced Engineering Mathematics, 10th ed., Ch. 9-10 (Vector Differential and Integral Calculus)"
  - "James Stewart, Calculus: Early Transcendentals, 8th ed., Ch. 13 and Ch. 16 (Vector Functions and Vector Calculus)"
  - "Vault prerequisites: [[Partial Differentiation]], [[Multiple Integrals]], [[Vectors and Kinematics]], [[Advanced math- matrices, vectors & complex numbers]]"
tags:
  - Advanced-mathematics-for-ME
  - Vector-calculus
  - Gradient-divergence-curl
  - Line-integrals
  - Surface-integrals
  - Greens-theorem
  - Stokes-theorem
  - Divergence-theorem
needs:
  - "[[Partial Differentiation]]"
  - "[[Multiple Integrals]]"
  - "[[Vectors and Kinematics]]"
---

# Vector Calculus: Gradient, Divergence, Curl, and Line-Surface Integrals

> [!abstract] Overview
> - **Section 1** builds 3D space curves from vector-valued functions: arc length, the orthonormal Frenet-Serret frame ($\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$), curvature $\kappa$, torsion $\tau$, and the 3D tangential-normal acceleration split.
> - **Section 2** develops the four differential operators built from $\nabla$ (gradient, divergence, curl, and Laplacian), proves the two universal zero identities, and translates all four operators into cylindrical $(r, \theta, z)$ and spherical $(\rho, \phi, \theta)$ coordinates for heat conduction and fluid flow.
> - **Section 3** covers scalar and vector line integrals (wire mass, mechanical work, and circulation), the curl test for conservative fields, recovering scalar potentials $\phi$, and contrasting path independence against path-dependent work.
> - **Section 4** develops parametric surfaces $\mathbf{r}(u, v)$, surface area elements $dS$, scalar surface integrals, and oriented vector flux integrals $\iint_S \mathbf{F} \cdot d\mathbf{S}$.
> - **Section 5** unifies Green's Theorem, Stokes' Theorem, and Gauss's Divergence Theorem as higher-dimensional versions of the Fundamental Theorem of Calculus, with full worked examples and direct mechanical engineering conservation laws.
> - **Section 6, the Board-Exam Solving Guide, and Appendices A-C** supply six folded self-checks, five under-3-minute calculator workflows, a grouped formula sheet, twelve board traps, and the source and figure index.

**Sources.** Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 10 (pp. 244-290; cited as *Capote & Mandawe*); AERC Review Handout, Day 02, pp. 2-3 (cited as *AERC Day 02*); Erwin Kreyszig, *Advanced Engineering Mathematics*, 10th ed., Ch. 9-10 (cited as *Kreyszig 10e*); James Stewart, *Calculus: Early Transcendentals*, 8th ed., Ch. 13 and Ch. 16 (cited as *Stewart 8e*).

**How to read this pack.** Sections 1 and 2 establish the differential machinery for curves and fields. Sections 3 and 4 build line and surface integration on top of those derivatives. Section 5 ties everything together through the three integral theorems. Every worked example is solved step by step with exact fractions and decimal checks.

**Assumed background.** Basic 3D vector algebra (dot, cross, and triple products) and 2D curvilinear kinematics live in [[Vectors and Kinematics]] and Section 3 of [[Advanced math- matrices, vectors & complex numbers]]. Partial derivatives, the multivariable chain rule, and 2D/3D directional derivatives live in [[Partial Differentiation]]. Double and triple integrals in rectangular, polar, cylindrical $(r, \theta, z)$, and spherical $(\rho, \phi, \theta)$ coordinates live in [[Multiple Integrals]].

## 1. Vector-valued functions, space curves, and the Frenet-Serret frame

> [!tip] Quick fact
> - For a space curve $\mathbf{r}(t) = x(t)\mathbf{i} + y(t)\mathbf{j} + z(t)\mathbf{k}$, speed is $v = |\mathbf{r}'(t)|$ and arc length on $[a, b]$ is $s = \int_a^b |\mathbf{r}'(t)|\,dt$.
> - The three Frenet-Serret unit vectors $\mathbf{T}$, $\mathbf{N}$, and $\mathbf{B} = \mathbf{T} \times \mathbf{N}$ form a moving right-handed orthonormal triad at every smooth point with nonzero curvature.
> - General 3D curvature is $\kappa = |\mathbf{r}'(t) \times \mathbf{r}''(t)| / |\mathbf{r}'(t)|^3$, and its reciprocal $\rho_c = 1/\kappa$ is the **radius of curvature**.
> - Any 3D acceleration vector splits purely into the osculating plane: $\mathbf{a} = a_T\mathbf{T} + a_N\mathbf{N}$ with zero binormal component ($a_B = 0$).

### 1.1 Space curves, limits, derivatives, and arc length

In [[Vectors and Kinematics]], a particle moving in a plane had position $\mathbf{r}(t) = x(t)\mathbf{i} + y(t)\mathbf{j}$. Adding a third coordinate $z(t)\mathbf{k}$ produces a **vector-valued function** $\mathbf{r}(t) = \langle x(t), y(t), z(t) \rangle$ whose tip traces a 3D **space curve** $C$ as the scalar parameter $t$ varies *(Stewart 8e, Sec. 13.1; Kreyszig 10e, Sec. 9.5)*.

Limits, derivatives, and definite integrals of $\mathbf{r}(t)$ act component by component:

$$\mathbf{r}'(t) = \frac{d\mathbf{r}}{dt} = x'(t)\mathbf{i} + y'(t)\mathbf{j} + z'(t)\mathbf{k}, \qquad \int_a^b \mathbf{r}(t)\,dt = \left\langle \int_a^b x(t)\,dt,\; \int_a^b y(t)\,dt,\; \int_a^b z(t)\,dt \right\rangle$$

When $t$ is time, $\mathbf{v}(t) = \mathbf{r}'(t)$ is the velocity vector tangent to $C$, $v(t) = |\mathbf{r}'(t)|$ is the scalar speed, and $\mathbf{a}(t) = \mathbf{r}''(t)$ is the acceleration vector. Over an infinitesimal interval $dt$, the curve advances by $d\mathbf{r} = \mathbf{r}'(t)\,dt$, whose length is the **arc-length differential** $ds = |d\mathbf{r}| = |\mathbf{r}'(t)|\,dt$. Summing these infinitesimal chords from $t = a$ to $t = b$ gives the total **arc length**:

$$s = \int_a^b |\mathbf{r}'(t)|\,dt = \int_a^b \sqrt{[x'(t)]^2 + [y'(t)]^2 + [z'(t)]^2}\,dt$$

A curve is **smooth** on an interval if $\mathbf{r}'(t)$ is continuous and $\mathbf{r}'(t) \neq \mathbf{0}$ everywhere on that interval, which guarantees a well-defined tangent direction with no sharp corners or cusps.

### 1.2 The Frenet-Serret frame ($\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$), curvature ($\kappa$), and torsion ($\tau$)

Imagine riding along a helical coil spring or a 3D cam track. Instead of referencing fixed room axes $\mathbf{i}, \mathbf{j}, \mathbf{k}$, mechanics tracks the curve using a local right-handed frame that moves and rotates with the particle: one unit vector pointing straight ahead along the path, one pointing inward toward the center of the turn, and one perpendicular to both.

> [!info] Frenet-Serret TNB frame, curvature, and torsion
> For a smooth space curve $\mathbf{r}(t)$ with $|\mathbf{r}'(t)| > 0$ and $\mathbf{T}'(t) \neq \mathbf{0}$:
>
> - **Unit tangent vector:** $\mathbf{T}(t) = \dfrac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|}$
> - **Principal unit normal vector:** $\mathbf{N}(t) = \dfrac{\mathbf{T}'(t)}{|\mathbf{T}'(t)|}$ (always orthogonal to $\mathbf{T}$ because $\mathbf{T}\cdot\mathbf{T} = 1 \implies 2\mathbf{T}\cdot\mathbf{T}' = 0$)
> - **Binormal unit vector:** $\mathbf{B}(t) = \mathbf{T}(t) \times \mathbf{N}(t)$
> - **Curvature ($\kappa$):** rate at which the unit tangent turns per unit arc length, $\kappa = \left|\dfrac{d\mathbf{T}}{ds}\right| = \dfrac{|\mathbf{T}'(t)|}{|\mathbf{r}'(t)|} = \dfrac{|\mathbf{r}'(t) \times \mathbf{r}''(t)|}{|\mathbf{r}'(t)|^3}$ (units: $\text{m}^{-1}$)
> - **Torsion ($\tau$):** rate at which the osculating plane twists out of itself per unit arc length, $\tau = \dfrac{[\mathbf{r}'(t) \times \mathbf{r}''(t)] \cdot \mathbf{r}'''(t)}{|\mathbf{r}'(t) \times \mathbf{r}''(t)|^2}$ (units: $\text{m}^{-1}$)
>
> *(Stewart 8e, Sec. 13.3; Kreyszig 10e, Sec. 9.5)*

The identity $\mathbf{T} \cdot \mathbf{T} = 1$ explains why $\mathbf{N}$ must be perpendicular to $\mathbf{T}$: any vector of constant length can only change direction, never length, so its derivative is strictly orthogonal to itself. Curvature $\kappa \ge 0$ measures bending inside the **osculating plane** (the plane spanned by $\mathbf{T}$ and $\mathbf{N}$). Torsion $\tau$ can be positive, negative, or zero; a curve lies completely inside a single flat plane if and only if $\tau = 0$ everywhere.

Differentiating the triad with respect to arc length $s$ yields the **Frenet-Serret formulas**:

$$\frac{d\mathbf{T}}{ds} = \kappa\mathbf{N}, \qquad \frac{d\mathbf{N}}{ds} = -\kappa\mathbf{T} + \tau\mathbf{B}, \qquad \frac{d\mathbf{B}}{ds} = -\tau\mathbf{N}$$

Notice the skew-symmetric structure: $\mathbf{T}$ turns toward $\mathbf{N}$ at rate $\kappa$, while $\mathbf{B}$ turns toward $-\mathbf{N}$ at rate $\tau$.

![[vc-01-helix-tnb-frame.webp|480]]
*Frenet-Serret moving frame $\mathbf{T}$, $\mathbf{N}$, and $\mathbf{B}$ evaluated at $P(0, 3, 2\pi)$ on the circular helix $\mathbf{r}(t) = \langle 3\cos t, 3\sin t, 4t \rangle$ (Worked Example 1).*

### 1.3 Tangential and normal acceleration in 3D

Writing velocity as $\mathbf{v} = v\mathbf{T}$ and applying the product rule gives a direct 3D generalization of the curvilinear acceleration equations from [[Vectors and Kinematics]]:

$$\mathbf{a} = \frac{d\mathbf{v}}{dt} = \frac{dv}{dt}\mathbf{T} + v\frac{d\mathbf{T}}{dt} = \frac{dv}{dt}\mathbf{T} + v\left(\frac{d\mathbf{T}}{ds}\frac{ds}{dt}\right) = \frac{dv}{dt}\mathbf{T} + \kappa v^2\mathbf{N}$$

Because $\rho_c = 1/\kappa$ is the radius of curvature, the two scalar components of acceleration are:

$$a_T = \frac{dv}{dt} = \frac{\mathbf{v} \cdot \mathbf{a}}{|\mathbf{v}|}, \qquad a_N = \kappa v^2 = \frac{v^2}{\rho_c} = \frac{|\mathbf{v} \times \mathbf{a}|}{|\mathbf{v}|} = \sqrt{|\mathbf{a}|^2 - a_T^2}$$

The tangential component $a_T$ changes speed along the path, while the normal component $a_N \ge 0$ bends the velocity vector toward the center of curvature. The binormal component is identically zero for every smooth 3D trajectory, because acceleration depends only on $\mathbf{T}$ and $\mathbf{T}'$.

> [!example] Worked Example 1. Circular helix: arc length, TNB frame, curvature, torsion, and acceleration (Stewart 8e, Sec. 13.3 style)
> A point on a helical conveyor screw traces the space curve $\mathbf{r}(t) = 3\cos t\,\mathbf{i} + 3\sin t\,\mathbf{j} + 4t\,\mathbf{k}$ (lengths in $\text{m}$, $t$ in $\text{s}$). Find: **(a)** the speed and the arc length for one full turn $0 \le t \le 2\pi$; **(b)** the unit vectors $\mathbf{T}(t)$, $\mathbf{N}(t)$, and $\mathbf{B}(t)$, and their values at $t = \pi/2$; **(c)** the curvature $\kappa$, radius of curvature $\rho_c$, and torsion $\tau$; and **(d)** the tangential and normal acceleration components $a_T$ and $a_N$.
>
> **Basis:** Standard right-handed Cartesian basis; $\mathbf{r}(t) = \langle 3\cos t,\; 3\sin t,\; 4t \rangle$.
>
> **Part (a): Velocity, speed, and arc length**
> $$\mathbf{v}(t) = \mathbf{r}'(t) = \langle -3\sin t,\; 3\cos t,\; 4 \rangle\text{ m/s}$$
> $$v(t) = |\mathbf{r}'(t)| = \sqrt{(-3\sin t)^2 + (3\cos t)^2 + 4^2} = \sqrt{9(\sin^2 t + \cos^2 t) + 16} = \sqrt{25} = 5\text{ m/s}$$
> $$s = \int_0^{2\pi} 5\,dt = 10\pi \approx 31.42\text{ m}$$
>
> **Part (b): Frenet-Serret frame $\mathbf{T}$, $\mathbf{N}$, and $\mathbf{B}$**
> $$\mathbf{T}(t) = \frac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|} = \left\langle -\frac{3}{5}\sin t,\; \frac{3}{5}\cos t,\; \frac{4}{5} \right\rangle$$
> $$\mathbf{T}'(t) = \left\langle -\frac{3}{5}\cos t,\; -\frac{3}{5}\sin t,\; 0 \right\rangle, \qquad |\mathbf{T}'(t)| = \frac{3}{5}$$
> $$\mathbf{N}(t) = \frac{\mathbf{T}'(t)}{|\mathbf{T}'(t)|} = \langle -\cos t,\; -\sin t,\; 0 \rangle$$
> $$\mathbf{B}(t) = \mathbf{T}(t) \times \mathbf{N}(t) = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -\frac{3}{5}\sin t & \frac{3}{5}\cos t & \frac{4}{5} \\ -\cos t & -\sin t & 0 \end{vmatrix} = \left\langle \frac{4}{5}\sin t,\; -\frac{4}{5}\cos t,\; \frac{3}{5} \right\rangle$$
> Evaluating at $t = \pi/2$ ($\cos(\pi/2) = 0$, $\sin(\pi/2) = 1$, $P = (0, 3, 2\pi)$):
> $$\mathbf{T}(\pi/2) = \left\langle -\frac{3}{5},\; 0,\; \frac{4}{5} \right\rangle, \qquad \mathbf{N}(\pi/2) = \langle 0,\; -1,\; 0 \rangle, \qquad \mathbf{B}(\pi/2) = \left\langle \frac{4}{5},\; 0,\; \frac{3}{5} \right\rangle$$
>
> **Part (c): Curvature, radius of curvature, and torsion**
> $$\kappa = \frac{|\mathbf{T}'(t)|}{|\mathbf{r}'(t)|} = \frac{3/5}{5} = \frac{3}{25} = 0.12\text{ m}^{-1}$$
> $$\rho_c = \frac{1}{\kappa} = \frac{25}{3} \approx 8.333\text{ m}$$
> Compute $\mathbf{a} = \mathbf{r}''(t) = \langle -3\cos t, -3\sin t, 0 \rangle$ and $\mathbf{r}'''(t) = \langle 3\sin t, -3\cos t, 0 \rangle$:
> $$\mathbf{r}' \times \mathbf{r}'' = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -3\sin t & 3\cos t & 4 \\ -3\cos t & -3\sin t & 0 \end{vmatrix} = \langle 12\sin t,\; -12\cos t,\; 9 \rangle$$
> $$|\mathbf{r}' \times \mathbf{r}''|^2 = 144(\sin^2 t + \cos^2 t) + 81 = 225$$
> $$\tau = \frac{(\mathbf{r}' \times \mathbf{r}'') \cdot \mathbf{r}'''}{|\mathbf{r}' \times \mathbf{r}''|^2} = \frac{36\sin^2 t + 36\cos^2 t + 0}{225} = \frac{36}{225} = \frac{4}{25} = 0.16\text{ m}^{-1}$$
>
> **Part (d): Tangential and normal acceleration**
> Because speed $v(t) = 5\text{ m/s}$ is constant, $a_T = dv/dt = 0\text{ m/s}^2$.
> $$a_N = \kappa v^2 = \left(\frac{3}{25}\text{ m}^{-1}\right)(5\text{ m/s})^2 = 3\text{ m/s}^2$$
>
> > [!success] Answer
> > **(a)** $v = 5\text{ m/s}$, $s = 10\pi \approx 31.42\text{ m}$; **(b)** at $t = \pi/2$, $\mathbf{T} = \langle -3/5, 0, 4/5 \rangle$, $\mathbf{N} = \langle 0, -1, 0 \rangle$, $\mathbf{B} = \langle 4/5, 0, 3/5 \rangle$; **(c)** $\kappa = 3/25 = 0.12\text{ m}^{-1}$, $\rho_c = 25/3 \approx 8.333\text{ m}$, $\tau = 4/25 = 0.16\text{ m}^{-1}$; **(d)** $a_T = 0\text{ m/s}^2$, $a_N = 3\text{ m/s}^2$.

Notice how the radius of curvature $\rho_c = 25/3 \approx 8.333\text{ m}$ is larger than the cylinder radius $R = 3\text{ m}$ because the vertical pitch $4t$ stretches the helix flatter than a horizontal circle.

## 2. Differential vector calculus: gradient, divergence, curl, and Laplacian

> [!tip] Quick fact
> - **Gradient** ($\nabla f$) acts on a **scalar** field and returns a **vector** field pointing toward steepest increase.
> - **Divergence** ($\nabla \cdot \mathbf{F}$) acts on a **vector** field and returns a **scalar** field measuring net outward flux per unit volume ($\nabla \cdot \mathbf{F} = 0$: incompressible / solenoidal).
> - **Curl** ($\nabla \times \mathbf{F}$) acts on a **vector** field and returns a **vector** field measuring local rotation ($\nabla \times \mathbf{F} = \mathbf{0}$: irrotational; fluid vorticity is $\boldsymbol{\omega} = \nabla \times \mathbf{V} = 2\boldsymbol{\Omega}$).
> - **Two universal zero identities:** $\nabla \times (\nabla f) = \mathbf{0}$ (curl of any smooth gradient is zero) and $\nabla \cdot (\nabla \times \mathbf{F}) = 0$ (divergence of any smooth curl is zero).

### 2.1 Scalar fields, vector fields, and the del operator ($\nabla$)

A **scalar field** assigns a single number to every point $(x, y, z)$ in a region of space, such as temperature $T(x, y, z)$ in a furnace wall or pressure $p(x, y, z)$ in a nozzle. A **vector field** assigns a vector $\mathbf{F}(x, y, z) = P(x, y, z)\mathbf{i} + Q(x, y, z)\mathbf{j} + R(x, y, z)\mathbf{k}$ to every point, such as fluid velocity $\mathbf{V}(x, y, z)$ or heat flux $\mathbf{q}''(x, y, z)$ *(Kreyszig 10e, Sec. 9.6)*.

All four spatial differential operators in engineering physics are built from one symbolic vector differential operator, **del** ($\nabla$):

$$\nabla = \frac{\partial}{\partial x}\mathbf{i} + \frac{\partial}{\partial y}\mathbf{j} + \frac{\partial}{\partial z}\mathbf{k}$$

Treat $\nabla$ as a vector of partial derivative operators that always differentiates everything to its right. Because $\nabla$ is an operator rather than an ordinary numerical vector, order matters: $\mathbf{F} \cdot \nabla = P\frac{\partial}{\partial x} + Q\frac{\partial}{\partial y} + R\frac{\partial}{\partial z}$ is a directional derivative operator (the convective derivative in fluid mechanics), whereas $\nabla \cdot \mathbf{F}$ is the scalar divergence.

### 2.2 Gradient ($\nabla f$), directional derivative, and normal vectors

In [[Partial Differentiation]] Section 4, we derived the gradient vector directly from the multivariable chain rule:

$$\nabla f(x, y, z) = \frac{\partial f}{\partial x}\mathbf{i} + \frac{\partial f}{\partial y}\mathbf{j} + \frac{\partial f}{\partial z}\mathbf{k}$$

Three properties of $\nabla f$ recur constantly in mechanical engineering:

1. **Directional derivative:** The rate of change of $f$ in the direction of a **unit** vector $\hat{\mathbf{u}}$ ($|\hat{\mathbf{u}}| = 1$) is $D_{\hat{\mathbf{u}}} f = \nabla f \cdot \hat{\mathbf{u}} = |\nabla f|\cos\theta$.
2. **Steepest ascent and Fourier's Law:** $D_{\hat{\mathbf{u}}} f$ reaches its maximum value $+|\nabla f|$ along $\nabla f$ and its minimum $-|\nabla f|$ along $-\nabla f$. Heat flows down the temperature gradient, which is why Fourier's Law of Conduction reads $\mathbf{q}'' = -k\,\nabla T$.
3. **Normal to level surfaces:** Along any smooth curve $\mathbf{r}(t)$ lying on a level surface $f(x, y, z) = c$, the chain rule gives $\nabla f \cdot \mathbf{r}'(t) = df/dt = 0$. Therefore $\nabla f$ is strictly **perpendicular to every level surface** $f = c$, giving the unit normal $\hat{\mathbf{n}} = \pm\nabla f / |\nabla f|$ *(Capote & Mandawe, Ch. 10; Kreyszig 10e, Sec. 9.7)*.

### 2.3 Divergence ($\nabla \cdot \mathbf{F}$): physical flux density and solenoidal fields

Place a tiny imaginary control box of volume $\Delta V = \Delta x\,\Delta y\,\Delta z$ inside a moving fluid with velocity field $\mathbf{V} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$. Across the right face ($x + \Delta x$), volumetric flow exits at $P(x+\Delta x, y, z)\,\Delta y\,\Delta z$; across the left face ($x$), flow enters at $P(x, y, z)\,\Delta y\,\Delta z$. Subtracting inflow from outflow and dividing by $\Delta V$ gives $\frac{P(x+\Delta x) - P(x)}{\Delta x} \to \frac{\partial P}{\partial x}$ as the box shrinks to a point. Repeating for the $y$- and $z$-face pairs and summing yields the **divergence**.

> [!info] Divergence of a vector field
> The **divergence** of $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$ is the scalar field measuring the **net outward flux per unit volume** at a point:
>
> $$\operatorname{div}\mathbf{F} = \nabla \cdot \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$
>
> - $\nabla \cdot \mathbf{F} > 0$: local **source** (fluid expands or mass enters the field).
> - $\nabla \cdot \mathbf{F} < 0$: local **sink** (fluid compresses or leaves the field).
> - $\nabla \cdot \mathbf{F} = 0$: **solenoidal** (divergence-free) field. For steady incompressible fluid flow, conservation of mass reduces directly to $\nabla \cdot \mathbf{V} = 0$.
>
> *(Kreyszig 10e, Sec. 9.8; Stewart 8e, Sec. 16.5)*

### 2.4 Curl ($\nabla \times \mathbf{F}$): local rotation and irrotational fields

Now drop a tiny paddlewheel into the same fluid flow and orient its axle along the $z$-axis. If the fluid pushes harder to the right along the bottom of the wheel than along the top ($\partial P/\partial y < 0$), or pushes harder upward on the right side than on the left ($\partial Q/\partial x > 0$), the wheel spins counterclockwise. The net torque per unit area around the $z$-axis is proportional to $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$. Repeating around the $x$- and $y$-axes builds the three components of the **curl**.

> [!info] Curl of a vector field
> The **curl** of $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$ is the vector field measuring local circulation per unit area (axis along the right-hand rule spin axis):
>
> $$\operatorname{curl}\mathbf{F} = \nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\ P & Q & R \end{vmatrix} = \left(\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}\right)\mathbf{i} + \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right)\mathbf{j} + \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)\mathbf{k}$$
>
> - $\nabla \times \mathbf{F} = \mathbf{0}$ defines an **irrotational** field.
> - In fluid mechanics, a rigid body rotating at angular velocity $\boldsymbol{\Omega} = \omega\mathbf{k}$ has velocity $\mathbf{V} = \boldsymbol{\Omega} \times \mathbf{r} = -\omega y\mathbf{i} + \omega x\mathbf{j}$, whose curl is $\nabla \times \mathbf{V} = 2\omega\mathbf{k} = 2\boldsymbol{\Omega}$. Thus **vorticity equals twice the local angular velocity** of a fluid element.
>
> *(Kreyszig 10e, Sec. 9.9; Stewart 8e, Sec. 16.5)*

![[vc-02-grad-div-curl-fields.webp|480]]
*Geometric contrast of the three primary del operators in 2D: (a) gradient $\nabla f$ normal to elliptical contours of $f = x^2 + 2y^2$; (b) radial source field $\mathbf{F} = x\mathbf{i} + y\mathbf{j}$ with positive divergence $\nabla\cdot\mathbf{F} = 2$; (c) solid-body vortex $\mathbf{F} = -y\mathbf{i} + x\mathbf{j}$ with constant curl $\nabla\times\mathbf{F} = 2\mathbf{k}$.*

### 2.5 The Laplacian ($\nabla^2 f$) and universal vector identities

Taking the divergence of a gradient produces the **Laplacian** operator $\nabla^2 f = \nabla \cdot (\nabla f)$:

$$\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}$$

Physically, $\nabla^2 f$ compares the value of $f$ at a point to the average of $f$ on a tiny sphere around that point: $\nabla^2 T > 0$ means the point is cooler than its surroundings (so heat flows in and $T$ rises), while $\nabla^2 T = 0$ (**Laplace's equation**) describes steady-state conduction with no internal heat generation. Functions satisfying $\nabla^2 f = 0$ are called **harmonic functions**.

Assuming continuous second partial derivatives (so mixed partials commute by Clairaut's Theorem from [[Partial Differentiation]]), two second-order identities hold identically for every smooth scalar field $f$ and vector field $\mathbf{F}$:

1. **Curl of a gradient is identically zero:** $\nabla \times (\nabla f) = \mathbf{0}$.
   *Proof of $z$-component:* $\frac{\partial}{\partial x}\left(\frac{\partial f}{\partial y}\right) - \frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right) = f_{yx} - f_{xy} = 0$; the $x$- and $y$-components vanish by the same symmetry.
2. **Divergence of a curl is identically zero:** $\nabla \cdot (\nabla \times \mathbf{F}) = 0$.
   *Proof:* $\frac{\partial}{\partial x}(R_y - Q_z) + \frac{\partial}{\partial y}(P_z - R_x) + \frac{\partial}{\partial z}(Q_x - P_y) = (R_{yx} - R_{xy}) + (P_{zy} - P_{yz}) + (Q_{xz} - Q_{zx}) = 0$.

These two identities immediately explain why a conservative field ($\mathbf{F} = \nabla\phi$) must be irrotational ($\nabla \times \mathbf{F} = \mathbf{0}$) and why a magnetic field ($\mathbf{B} = \nabla \times \mathbf{A}$) must be solenoidal ($\nabla \cdot \mathbf{B} = 0$). Three additional product identities are useful in derivations:

- $\nabla(fg) = f\nabla g + g\nabla f$
- $\nabla \cdot (f\mathbf{F}) = (\nabla f) \cdot \mathbf{F} + f(\nabla \cdot \mathbf{F})$
- $\nabla \times (f\mathbf{F}) = (\nabla f) \times \mathbf{F} + f(\nabla \times \mathbf{F})$
- $\nabla \times (\nabla \times \mathbf{F}) = \nabla(\nabla \cdot \mathbf{F}) - \nabla^2\mathbf{F}$ (vector Laplacian identity)

### 2.6 Differential operators in cylindrical and spherical coordinates

Pipes, shafts, pressure vessels, and spherical tanks rarely fit Cartesian boxes. Using the exact coordinate conventions established in [[Multiple Integrals]] Section 4, where cylindrical coordinates are $(r, \theta, z)$ with orthonormal basis $(\hat{\mathbf{e}}_r, \hat{\mathbf{e}}_\theta, \hat{\mathbf{e}}_z)$ and spherical coordinates are $(\rho, \phi, \theta)$ with polar angle $\phi \in [0, \pi]$ from the $+z$-axis, azimuthal angle $\theta \in [0, 2\pi)$ from the $+x$-axis, and basis $(\hat{\mathbf{e}}_\rho, \hat{\mathbf{e}}_\phi, \hat{\mathbf{e}}_\theta)$, the differential operators carry geometric scale factors ($h_r = 1, h_\theta = r, h_z = 1$ in cylindrical; $h_\rho = 1, h_\phi = \rho, h_\theta = \rho\sin\phi$ in spherical) *(Kreyszig 10e, Sec. 9.7-9.9)*:

| Operator | Cylindrical $(r, \theta, z)$ | Spherical $(\rho, \phi, \theta)$ (Math convention: $\phi$ polar, $\theta$ azimuth) |
|---|---|---|
| **Gradient** $\nabla f$ | $\dfrac{\partial f}{\partial r}\hat{\mathbf{e}}_r + \dfrac{1}{r}\dfrac{\partial f}{\partial \theta}\hat{\mathbf{e}}_\theta + \dfrac{\partial f}{\partial z}\hat{\mathbf{e}}_z$ | $\dfrac{\partial f}{\partial \rho}\hat{\mathbf{e}}_\rho + \dfrac{1}{\rho}\dfrac{\partial f}{\partial \phi}\hat{\mathbf{e}}_\phi + \dfrac{1}{\rho\sin\phi}\dfrac{\partial f}{\partial \theta}\hat{\mathbf{e}}_\theta$ |
| **Divergence** $\nabla \cdot \mathbf{F}$ | $\dfrac{1}{r}\dfrac{\partial(r F_r)}{\partial r} + \dfrac{1}{r}\dfrac{\partial F_\theta}{\partial \theta} + \dfrac{\partial F_z}{\partial z}$ | $\dfrac{1}{\rho^2}\dfrac{\partial(\rho^2 F_\rho)}{\partial \rho} + \dfrac{1}{\rho\sin\phi}\dfrac{\partial(\sin\phi\,F_\phi)}{\partial \phi} + \dfrac{1}{\rho\sin\phi}\dfrac{\partial F_\theta}{\partial \theta}$ |
| **Laplacian** $\nabla^2 f$ | $\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial f}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 f}{\partial \theta^2} + \dfrac{\partial^2 f}{\partial z^2}$ | $\dfrac{1}{\rho^2}\dfrac{\partial}{\partial \rho}\left(\rho^2\dfrac{\partial f}{\partial \rho}\right) + \dfrac{1}{\rho^2\sin\phi}\dfrac{\partial}{\partial \phi}\left(\sin\phi\dfrac{\partial f}{\partial \phi}\right) + \dfrac{1}{\rho^2\sin^2\phi}\dfrac{\partial^2 f}{\partial \theta^2}$ |

For cylindrical curl, $\nabla \times \mathbf{F} = \frac{1}{r}\begin{vmatrix} \hat{\mathbf{e}}_r & r\hat{\mathbf{e}}_\theta & \hat{\mathbf{e}}_z \\ \partial_r & \partial_\theta & \partial_z \\ F_r & r F_\theta & F_z \end{vmatrix}$. For spherical curl, $\nabla \times \mathbf{F} = \frac{1}{\rho^2\sin\phi}\begin{vmatrix} \hat{\mathbf{e}}_\rho & \rho\hat{\mathbf{e}}_\phi & \rho\sin\phi\,\hat{\mathbf{e}}_\theta \\ \partial_\rho & \partial_\phi & \partial_\theta \\ F_\rho & \rho F_\phi & \rho\sin\phi\,F_\theta \end{vmatrix}$.

> [!note] Convention flag: Math vs. ISO/Physics spherical notation
> Following [[Multiple Integrals]], this pack uses **engineering mathematics notation** $(\rho, \phi, \theta)$ where $\rho$ is radius, $\phi$ is polar angle from $+z$, and $\theta$ is azimuth in the $xy$-plane. Heat transfer and fluid mechanics textbooks (ISO 80000-2) swap the angles to $(r, \theta, \phi)$, where $\theta$ is polar angle and $\phi$ is azimuth. Always check which angle carries the $\sin(\cdot)$ factor before substituting into spherical formulas.

> [!example] Worked Example 2. Gradient, directional derivative, divergence, curl, Laplacian, and radial pipe conduction
> **(a)** For the scalar temperature field $f(x, y, z) = x^2 y z + 3y z^2$, compute $\nabla f$, the directional derivative $D_{\hat{\mathbf{u}}} f$ in the direction of $\mathbf{v} = 2\mathbf{i} - \mathbf{j} + 2\mathbf{k}$, and $\nabla^2 f$ at $P(1, 2, -1)$.
> **(b)** For the vector field $\mathbf{F}(x, y, z) = x y^2\mathbf{i} + 2x^2 y z\mathbf{j} - 3y z^2\mathbf{k}$, compute $\nabla \cdot \mathbf{F}$ and $\nabla \times \mathbf{F}$ at $P(1, 2, -1)$, and verify $\nabla \cdot (\nabla \times \mathbf{F}) = 0$.
> **(c)** Verify that the steady radial pipe-wall temperature profile $T(r) = 100 - 40\ln(r / 0.02)$ satisfies Laplace's equation $\nabla^2 T = 0$ in cylindrical coordinates.
>
> **Basis:** Cartesian del operator for Parts (a)-(b); axisymmetric cylindrical Laplacian ($\partial/\partial\theta = \partial/\partial z = 0$) for Part (c).
>
> **Part (a): Gradient, directional derivative, and Laplacian**
> $$\nabla f = \langle 2xyz,\; x^2 z + 3z^2,\; x^2 y + 6yz \rangle$$
> At $P(1, 2, -1)$:
> $$\nabla f(1, 2, -1) = \langle 2(1)(2)(-1),\; (1)^2(-1) + 3(-1)^2,\; (1)^2(2) + 6(2)(-1) \rangle = \langle -4,\; 2,\; -10 \rangle$$
> $$|\nabla f(1, 2, -1)| = \sqrt{(-4)^2 + 2^2 + (-10)^2} = \sqrt{16 + 4 + 100} = \sqrt{120} = 2\sqrt{30} \approx 10.95$$
> Normalize $\mathbf{v} = \langle 2, -1, 2 \rangle$: $|\mathbf{v}| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{9} = 3$, so $\hat{\mathbf{u}} = \frac{1}{3}\langle 2, -1, 2 \rangle$.
> $$D_{\hat{\mathbf{u}}} f(1, 2, -1) = \nabla f \cdot \hat{\mathbf{u}} = \frac{(-4)(2) + (2)(-1) + (-10)(2)}{3} = \frac{-8 - 2 - 20}{3} = \frac{-30}{3} = -10$$
> Second partials: $f_{xx} = 2yz$, $f_{yy} = 0$, $f_{zz} = 6y$.
> $$\nabla^2 f = 2yz + 6y \implies \nabla^2 f(1, 2, -1) = 2(2)(-1) + 6(2) = -4 + 12 = 8$$
>
> **Part (b): Divergence, curl, and zero-divergence check**
> $$\nabla \cdot \mathbf{F} = \frac{\partial}{\partial x}(xy^2) + \frac{\partial}{\partial y}(2x^2 yz) + \frac{\partial}{\partial z}(-3yz^2) = y^2 + 2x^2 z - 6yz$$
> At $P(1, 2, -1)$: $\nabla \cdot \mathbf{F}(1, 2, -1) = 2^2 + 2(1)^2(-1) - 6(2)(-1) = 4 - 2 + 12 = 14$.
> $$\nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ xy^2 & 2x^2 yz & -3yz^2 \end{vmatrix} = (-3z^2 - 2x^2 y)\mathbf{i} + (0 - 0)\mathbf{j} + (4xyz - 2xy)\mathbf{k}$$
> At $P(1, 2, -1)$:
> $$\nabla \times \mathbf{F}(1, 2, -1) = \langle -3(-1)^2 - 2(1)^2(2),\; 0,\; 4(1)(2)(-1) - 2(1)(2) \rangle = \langle -7,\; 0,\; -12 \rangle$$
> Verification: $\nabla \cdot (\nabla \times \mathbf{F}) = \frac{\partial}{\partial x}(-3z^2 - 2x^2 y) + 0 + \frac{\partial}{\partial z}(4xyz - 2xy) = -4xy + 4xy = 0$.
>
> **Part (c): Axisymmetric cylindrical Laplacian**
> $$\frac{dT}{dr} = -\frac{40}{r} \implies r\frac{dT}{dr} = -40$$
> $$\nabla^2 T = \frac{1}{r}\frac{d}{dr}\left(r\frac{dT}{dr}\right) = \frac{1}{r}\frac{d}{dr}(-40) = 0$$
>
> > [!success] Answer
> > **(a)** $\nabla f(P) = \langle -4, 2, -10 \rangle$ (max rate $2\sqrt{30} \approx 10.95$), $D_{\hat{\mathbf{u}}} f(P) = -10$, $\nabla^2 f(P) = 8$; **(b)** $\nabla \cdot \mathbf{F}(P) = 14$, $\nabla \times \mathbf{F}(P) = \langle -7, 0, -12 \rangle$, $\nabla\cdot(\nabla\times\mathbf{F}) = 0$; **(c)** $\nabla^2 T = 0$ identically; this verifies steady radial pipe conduction.

## 3. Line integrals, path independence, and potential functions

> [!tip] Quick fact
> - **Scalar line integral:** $\int_C f\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt$ does **not** depend on curve orientation (reversing $C$ leaves it unchanged).
> - **Vector line integral (work / circulation):** $\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot \mathbf{r}'(t)\,dt$ **flips sign** when the orientation of $C$ is reversed.
> - **Conservative test on a simply connected domain:** $\mathbf{F} = \langle P, Q, R \rangle$ is conservative ($\mathbf{F} = \nabla\phi$) if and only if $\nabla \times \mathbf{F} = \mathbf{0}$ (in 2D: $\partial Q/\partial x = \partial P/\partial y$).
> - **Fundamental Theorem for Line Integrals:** If $\mathbf{F} = \nabla\phi$, then $\int_C \mathbf{F}\cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))$ regardless of path, and $\oint_C \mathbf{F}\cdot d\mathbf{r} = 0$ around every closed loop.

### 3.1 Scalar line integrals ($\int_C f\,ds$)

Consider a curved wire of linear mass density $\rho(x, y, z)$ ($\text{kg/m}$) shaped along a space curve $C$. Slicing the wire into tiny arcs of length $ds = |\mathbf{r}'(t)|\,dt$, each piece has mass $\rho\,ds$. Summing over the curve gives the **scalar line integral**:

$$\int_C f(x, y, z)\,ds = \int_a^b f(x(t), y(t), z(t))\,\sqrt{[x'(t)]^2 + [y'(t)]^2 + [z'(t)]^2}\,dt$$

In 2D, $\int_C f(x, y)\,ds$ represents the area of a vertical curtain of height $f(x, y)$ standing above the curve $C$. Because $ds = |\mathbf{r}'(t)|\,dt > 0$ is a positive length, reversing the direction of $C$ leaves the integral unchanged *(Stewart 8e, Sec. 16.2)*.

### 3.2 Vector line integrals ($\int_C \mathbf{F} \cdot d\mathbf{r}$): work and circulation

Now move a particle through a force field $\mathbf{F}(x, y, z)$ along a directed path $C$. Over an infinitesimal displacement $d\mathbf{r} = \mathbf{r}'(t)\,dt = dx\,\mathbf{i} + dy\,\mathbf{j} + dz\,\mathbf{k}$, only the force component parallel to the path does work: $dW = \mathbf{F} \cdot d\mathbf{r} = (\mathbf{F} \cdot \mathbf{T})\,ds$. Integrating along $C$ gives the **vector line integral**:

> [!info] Vector line integral (work and circulation)
> For a continuous vector field $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$ along an oriented smooth curve $C$ parameterized by $\mathbf{r}(t)$, $a \le t \le b$:
>
> $$\int_C \mathbf{F} \cdot d\mathbf{r} = \int_C (P\,dx + Q\,dy + R\,dz) = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt$$
>
> When $C$ is a **closed loop**, the integral is written $\oint_C \mathbf{F} \cdot d\mathbf{r}$ and is called the **circulation** of $\mathbf{F}$ around $C$ (in aerodynamics, circulation $\Gamma = \oint_C \mathbf{V}\cdot d\mathbf{r}$ directly determines airfoil lift via the Kutta-Joukowski theorem $L' = \rho V_\infty \Gamma$).
>
> *(Kreyszig 10e, Sec. 10.1; Stewart 8e, Sec. 16.2)*

### 3.3 Conservative fields, the Fundamental Theorem, and finding $\phi$

If $\mathbf{F}$ happens to be the gradient of a scalar potential function $\phi$ ($\mathbf{F} = \nabla\phi$), then by the multivariable chain rule:

$$\int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \nabla\phi(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt = \int_a^b \frac{d}{dt}\bigl[\phi(\mathbf{r}(t))\bigr]\,dt = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))$$

This is the **Fundamental Theorem for Line Integrals** *(Stewart 8e, Sec. 16.3; Kreyszig 10e, Sec. 10.2)*. Any smooth curve between $A = \mathbf{r}(a)$ and $B = \mathbf{r}(b)$ reduces to evaluating $\phi$ at its two endpoints. In mechanics, gravity and ideal springs are conservative fields (with potential energy $U = -\phi$, so $W = -\Delta U$); sliding friction is non-conservative because its work depends on the total path length.

To **test** whether $\mathbf{F} = \langle P, Q, R \rangle$ is conservative on a **simply connected** domain (a domain with no holes or missing lines/axes that a loop can enclose):

- Check $\nabla \times \mathbf{F} = \mathbf{0}$ (that is, $R_y = Q_z$, $P_z = R_x$, and $Q_x = P_y$).
- If all three equalities hold everywhere on a simply connected domain, $\mathbf{F}$ is guaranteed conservative.
- **Recovering $\phi(x, y, z)$ by partial integration:** Integrate $\phi_x = P$ with respect to $x$ to get $\phi = \int P\,dx + g(y, z)$. Differentiate with respect to $y$ and match $\phi_y = Q$ to find $g_y$, integrate to get $g(y, z) = \dots + h(z)$, then match $\phi_z = R$ to determine $h(z)$ up to an arbitrary additive constant $C$.

> [!warning] The simply connected domain trap
> The 2D vortex field $\mathbf{F} = \left\langle \frac{-y}{x^2+y^2},\; \frac{x}{x^2+y^2} \right\rangle$ satisfies $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y} = \frac{y^2 - x^2}{(x^2+y^2)^2}$ everywhere except the origin $(0, 0)$. Because the punctured plane $\mathbb{R}^2 \setminus \{(0,0)\}$ is **not simply connected**, the field is **not** globally conservative: around the unit circle $x^2 + y^2 = 1$, $\oint_C \mathbf{F}\cdot d\mathbf{r} = 2\pi \neq 0$.

> [!example] Worked Example 3. Testing a 3D conservative field, finding its potential $\phi$, and computing work (Kreyszig 10e, Sec. 10.2 style)
> Show that $\mathbf{F}(x, y, z) = (2xy + z^3)\mathbf{i} + (x^2 + 2yz)\mathbf{j} + (3xz^2 + y^2)\mathbf{k}$ is conservative on $\mathbb{R}^3$, find a scalar potential $\phi(x, y, z)$, and compute the work $W = \int_C \mathbf{F}\cdot d\mathbf{r}$ along any smooth curve from $A(1, 0, 2)$ to $B(2, 1, 3)$.
>
> **Basis:** Domain is all of $\mathbb{R}^3$ (simply connected); apply curl test and partial integration.
>
> **Step 1: Verify $\nabla \times \mathbf{F} = \mathbf{0}$**
> $$R_y - Q_z = \frac{\partial}{\partial y}(3xz^2 + y^2) - \frac{\partial}{\partial z}(x^2 + 2yz) = 2y - 2y = 0$$
> $$P_z - R_x = \frac{\partial}{\partial z}(2xy + z^3) - \frac{\partial}{\partial x}(3xz^2 + y^2) = 3z^2 - 3z^2 = 0$$
> $$Q_x - P_y = \frac{\partial}{\partial x}(x^2 + 2yz) - \frac{\partial}{\partial y}(2xy + z^3) = 2x - 2x = 0$$
> Since $\nabla \times \mathbf{F} = \mathbf{0}$ on simply connected $\mathbb{R}^3$, $\mathbf{F}$ is conservative.
>
> **Step 2: Recover the scalar potential $\phi(x, y, z)$**
> Integrate $\phi_x = 2xy + z^3$ with respect to $x$:
> $$\phi(x, y, z) = x^2 y + x z^3 + g(y, z)$$
> Differentiate with respect to $y$ and match $Q = x^2 + 2yz$:
> $$\phi_y = x^2 + g_y(y, z) = x^2 + 2yz \implies g_y(y, z) = 2yz \implies g(y, z) = y^2 z + h(z)$$
> Thus $\phi(x, y, z) = x^2 y + x z^3 + y^2 z + h(z)$. Differentiate with respect to $z$ and match $R = 3xz^2 + y^2$:
> $$\phi_z = 3xz^2 + y^2 + h'(z) = 3xz^2 + y^2 \implies h'(z) = 0 \implies h(z) = C$$
> Choosing $C = 0$ gives $\phi(x, y, z) = x^2 y + x z^3 + y^2 z$.
>
> **Step 3: Evaluate work from endpoints alone**
> $$\phi(2, 1, 3) = (2)^2(1) + (2)(3)^3 + (1)^2(3) = 4 + 54 + 3 = 61$$
> $$\phi(1, 0, 2) = (1)^2(0) + (1)(2)^3 + (0)^2(2) = 0 + 8 + 0 = 8$$
> $$W = \phi(2, 1, 3) - \phi(1, 0, 2) = 61 - 8 = 53$$
>
> > [!success] Answer
> > $\mathbf{F}$ is conservative with potential $\phi(x, y, z) = x^2 y + x z^3 + y^2 z + C$, and the work from $(1, 0, 2)$ to $(2, 1, 3)$ is $W = 53$.

> [!example] Worked Example 4. Path dependence in a non-conservative 2D field
> Given $\mathbf{F}(x, y) = y^2\mathbf{i} + (2xy + x)\mathbf{j}$, test whether $\mathbf{F}$ is conservative and compute $\int_C \mathbf{F}\cdot d\mathbf{r}$ from $A(0, 0)$ to $B(1, 1)$ along **(a)** the straight line $C_1$: $y = x$, and **(b)** the parabola $C_2$: $y = x^2$.
>
> **Basis:** 2D curl check $\partial Q/\partial x - \partial P/\partial y$ and direct parameterization $x = t$, $0 \le t \le 1$.
>
> **Step 1: Test for conservativeness**
> $$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = (2y + 1) - 2y = 1 \neq 0$$
> Because the curl is nonzero, $\mathbf{F}$ is **not conservative**, so the work depends on the path.
>
> **Part (a): Line integral along $C_1$ ($x = t$, $y = t$, $dx = dt$, $dy = dt$, $0 \le t \le 1$)**
> $$W_{C_1} = \int_0^1 \left[t^2(1) + (2t^2 + t)(1)\right]dt = \int_0^1 (3t^2 + t)\,dt = \left[t^3 + \frac{t^2}{2}\right]_0^1 = 1 + \frac{1}{2} = \frac{3}{2} = 1.500$$
>
> **Part (b): Line integral along $C_2$ ($x = t$, $y = t^2$, $dx = dt$, $dy = 2t\,dt$, $0 \le t \le 1$)**
> $$W_{C_2} = \int_0^1 \left[(t^2)^2(1) + (2t^3 + t)(2t)\right]dt = \int_0^1 (t^4 + 4t^4 + 2t^2)\,dt = \int_0^1 (5t^4 + 2t^2)\,dt$$
> $$W_{C_2} = \left[t^5 + \frac{2}{3}t^3\right]_0^1 = 1 + \frac{2}{3} = \frac{5}{3} \approx 1.667$$
>
> > [!success] Answer
> > $\mathbf{F}$ is non-conservative ($\partial Q/\partial x - \partial P/\partial y = 1$). Work along $C_1$ is $W_{C_1} = 3/2 = 1.500$, and work along $C_2$ is $W_{C_2} = 5/3 \approx 1.667$. Their difference $W_{C_2} - W_{C_1} = 1/6$ equals the area enclosed between $y = x$ and $y = x^2$ times the unit curl (see Green's Theorem in Section 5).

![[vc-03-line-integral-paths.webp|480]]
*Two paths $C_1$ ($y = x$) and $C_2$ ($y = x^2$) from $(0, 0)$ to $(1, 1)$ in the non-conservative field $\mathbf{F} = \langle y^2, 2xy + x \rangle$ (Worked Example 4), showing that $W_{C_2} - W_{C_1} = 1/6$ matches the enclosed area integral of the curl.*

## 4. Parametric surfaces, surface area, and flux integrals

> [!tip] Quick fact
> - For a parametric surface $\mathbf{r}(u, v)$, the **fundamental normal vector** is $\mathbf{r}_u \times \mathbf{r}_v$, and the scalar surface area element is $dS = |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$.
> - For an explicit surface $z = g(x, y)$ over a 2D footprint $D$: $dS = \sqrt{1 + g_x^2 + g_y^2}\,dA$ (matching [[Multiple Integrals]]), and the **upward-oriented** vector area element is $d\mathbf{S} = \langle -g_x,\; -g_y,\; 1 \rangle\,dA$ (no square root survives in flux!).
> - **Flux** $\Phi = \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_S (\mathbf{F} \cdot \hat{\mathbf{n}})\,dS$ measures the net volumetric flow rate (if $\mathbf{F} = \mathbf{V}$) or net heat rate (if $\mathbf{F} = \mathbf{q}''$) crossing surface $S$ in the direction of $\hat{\mathbf{n}}$.

### 4.1 Parametric surfaces $\mathbf{r}(u, v)$ and the surface area element $dS$

A curve needed one parameter $t$; a 2D surface sitting in 3D space needs two parameters $u$ and $v$:

$$\mathbf{r}(u, v) = x(u, v)\mathbf{i} + y(u, v)\mathbf{j} + z(u, v)\mathbf{k}, \qquad (u, v) \in D$$

Holding $v$ fixed and varying $u$ traces a grid curve with tangent vector $\mathbf{r}_u = \partial\mathbf{r}/\partial u$. Holding $u$ fixed and varying $v$ traces a crossing grid curve with tangent vector $\mathbf{r}_v = \partial\mathbf{r}/\partial v$. A small rectangle $\Delta u \times \Delta v$ in the parameter domain maps to a tiny tilted parallelogram on the surface with sides $\mathbf{r}_u\,\Delta u$ and $\mathbf{r}_v\,\Delta v$. By the cross-product area rule from [[Vectors and Kinematics]], that patch has area $|\mathbf{r}_u \times \mathbf{r}_v|\,\Delta u\,\Delta v$ and normal direction $\mathbf{r}_u \times \mathbf{r}_v$ *(Stewart 8e, Sec. 16.6; Kreyszig 10e, Sec. 10.5)*:

$$dS = |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv, \qquad \text{Surface Area} = \iint_D |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$$

Three standard parameterizations cover almost every board-exam surface:

| Surface | Parameterization $\mathbf{r}(u, v)$ | Normal $\mathbf{r}_u \times \mathbf{r}_v$ (outward/upward) | Scalar element $dS$ |
|---|---|---|---|
| **Explicit graph** $z = g(x, y)$ | $\langle x,\; y,\; g(x, y) \rangle$ | $\langle -g_x,\; -g_y,\; 1 \rangle$ (upward) | $\sqrt{1 + g_x^2 + g_y^2}\,dx\,dy$ |
| **Circular cylinder** $x^2 + y^2 = R^2$ | $\langle R\cos\theta,\; R\sin\theta,\; z \rangle$ | $\langle R\cos\theta,\; R\sin\theta,\; 0 \rangle$ (outward) | $R\,d\theta\,dz$ |
| **Sphere** $x^2 + y^2 + z^2 = R^2$ | $\langle R\sin\phi\cos\theta,\; R\sin\phi\sin\theta,\; R\cos\phi \rangle$ | $R^2\sin\phi\,\hat{\mathbf{e}}_\rho$ (outward) | $R^2\sin\phi\,d\phi\,d\theta$ |

### 4.2 Scalar surface integrals ($\iint_S f\,dS$)

If a thin metal shell shaped like $S$ has areal mass density $\sigma(x, y, z)$ ($\text{kg/m}^2$), its total mass is the **scalar surface integral**:

$$\iint_S f(x, y, z)\,dS = \iint_D f(\mathbf{r}(u, v))\,|\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$$

For an explicit graph $z = g(x, y)$ over $D$, this reduces immediately to the surface-area formula from [[Multiple Integrals]] Section 5.4: $\iint_D f(x, y, g(x, y))\sqrt{1 + g_x^2 + g_y^2}\,dA$. Like scalar line integrals, scalar surface integrals do not depend on which side of the surface is chosen as positive.

### 4.3 Oriented surfaces and vector flux integrals ($\iint_S \mathbf{F} \cdot d\mathbf{S}$)

To count fluid flow or heat crossing a surface, you must specify which side counts as **outward** or **upward** by choosing a continuous unit normal field $\hat{\mathbf{n}}$ (orienting the surface). On a patch of area $dS$, only the component $\mathbf{F} \cdot \hat{\mathbf{n}}$ pierces the surface; the tangential part slides harmlessly along it.

> [!info] Flux integral of a vector field across an oriented surface
> The **flux** of $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$ across an oriented surface $S$ with unit normal $\hat{\mathbf{n}}$ is:
>
> $$\Phi = \iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_S (\mathbf{F} \cdot \hat{\mathbf{n}})\,dS = \iint_D \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$$
>
> Notice the key cancellation: because $\hat{\mathbf{n}} = \dfrac{\mathbf{r}_u \times \mathbf{r}_v}{|\mathbf{r}_u \times \mathbf{r}_v|}$ and $dS = |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$, the square-root magnitude $|\mathbf{r}_u \times \mathbf{r}_v|$ cancels cleanly in $d\mathbf{S} = \hat{\mathbf{n}}\,dS = (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$.
>
> **Explicit graph shortcut** ($z = g(x, y)$ over $D$):
> $$\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \bigl(-P\,g_x - Q\,g_y + R\bigr)\,dA \qquad (\text{upward } \hat{\mathbf{n}};\text{ negate for downward})$$
>
> *(Stewart 8e, Sec. 16.7; Kreyszig 10e, Sec. 10.6)*

Always check the sign of $\mathbf{r}_u \times \mathbf{r}_v$ at one test point on $S$: if it points inward when the problem asks for outward flux, multiply the vector by $-1$ (or swap the cross product to $\mathbf{r}_v \times \mathbf{r}_u$).

> [!example] Worked Example 5. Outward flux across a paraboloid cap (Stewart 8e, Sec. 16.7 style)
> Compute the upward (outward) flux $\iint_S \mathbf{F} \cdot d\mathbf{S}$ of the vector field $\mathbf{F}(x, y, z) = x\mathbf{i} + y\mathbf{j} + z\mathbf{k}$ across the paraboloid cap $S$: $z = 4 - x^2 - y^2$ lying above the plane $z = 0$.
>
> **Basis:** Explicit surface $z = g(x, y) = 4 - x^2 - y^2$ over the circular disk $D: x^2 + y^2 \le 4$; upward orientation.
>
> **Step 1: Compute the upward vector area element $d\mathbf{S}$**
> $$g_x = -2x, \qquad g_y = -2y$$
> $$d\mathbf{S} = \langle -g_x,\; -g_y,\; 1 \rangle\,dA = \langle 2x,\; 2y,\; 1 \rangle\,dA$$
> Check orientation at $(0, 0, 4)$: $d\mathbf{S} = \langle 0, 0, 1 \rangle\,dA$, which points straight upward ($+z$, outward from the cap).
>
> **Step 2: Form the dot product $\mathbf{F} \cdot d\mathbf{S}$ on $S$**
> Substitute $z = 4 - x^2 - y^2$ into $\mathbf{F} = \langle x, y, z \rangle$:
> $$\mathbf{F} \cdot d\mathbf{S} = \left[x(2x) + y(2y) + (4 - x^2 - y^2)(1)\right]dA = (4 + x^2 + y^2)\,dA$$
>
> **Step 3: Integrate over the disk $D$ ($r \le 2$) in polar coordinates**
> Using $x^2 + y^2 = r^2$ and $dA = r\,dr\,d\theta$ from [[Multiple Integrals]]:
> $$\Phi = \int_0^{2\pi} \int_0^2 (4 + r^2)\,r\,dr\,d\theta = \int_0^{2\pi} d\theta \int_0^2 (4r + r^3)\,dr$$
> $$\Phi = (2\pi)\left[2r^2 + \frac{r^4}{4}\right]_0^2 = (2\pi)\left(8 + \frac{16}{4}\right) = (2\pi)(12) = 24\pi \approx 75.40$$
>
> > [!success] Answer
> > The outward flux across the paraboloid cap is $\Phi = 24\pi \approx 75.40$.

![[vc-04-surface-flux-normal.webp|480]]
*Paraboloid cap $S: z = 4 - x^2 - y^2$ above the projection disk $D: x^2 + y^2 \le 4$ (Worked Example 5), showing the outward unit normal $\hat{\mathbf{n}}$ and the radial field $\mathbf{F} = \langle x, y, z \rangle$ piercing the surface.*

## 5. The three integral theorems: Green, Stokes, and Gauss

> [!tip] Quick fact
> - **Green's Theorem** (2D plane, closed loop $C$ enclosing $D$): $\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$, with $C$ traversed **counterclockwise** (interior $D$ on your left).
> - **Green's Area Formula:** $A(D) = \oint_C x\,dy = -\oint_C y\,dx = \frac{1}{2}\oint_C (x\,dy - y\,dx)$.
> - **Stokes' Theorem** (3D open cap $S$ with boundary loop $C$): $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S}$, where $\hat{\mathbf{n}}$ and $C$ obey the **right-hand rule**.
> - **Gauss's Divergence Theorem** (3D solid $E$ with **closed** boundary $\partial E$): $\oiint_{\partial E} \mathbf{F}\cdot d\mathbf{S} = \iiint_E (\nabla\cdot\mathbf{F})\,dV$, with $\hat{\mathbf{n}}$ pointing **outward**.

### 5.1 One unifying principle

In single-variable calculus, the Fundamental Theorem $\int_a^b f'(x)\,dx = f(b) - f(a)$ says that integrating a derivative over an interior region equals evaluating the original function on the boundary. Vector calculus has three higher-dimensional versions of that exact same cancellation law: internal contributions from neighboring cells cancel pairwise along shared edges or faces, so only the outer boundary survives *(Stewart 8e, Sec. 16.9; Kreyszig 10e, Ch. 10)*:

| Theorem | Interior Integral (Derivative) | Boundary Integral (Field) | Geometry Requirement |
|---|---|---|---|
| **Fundamental Theorem for Line Integrals** | $\int_C \nabla\phi \cdot d\mathbf{r}$ | $\phi(B) - \phi(A)$ | Curve $C$ from $A$ to $B$ |
| **Green's Theorem** | $\iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$ | $\oint_C (P\,dx + Q\,dy)$ | Flat 2D region $D$, closed CCW loop $C = \partial D$ |
| **Stokes' Theorem** | $\iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}$ | $\oint_C \mathbf{F} \cdot d\mathbf{r}$ | 3D **open** surface $S$, closed boundary loop $C = \partial S$ |
| **Gauss's Divergence Theorem** | $\iiint_E (\nabla \cdot \mathbf{F})\,dV$ | $\oiint_{\partial E} \mathbf{F} \cdot d\mathbf{S}$ | 3D solid $E$, **closed** outward surface $\partial E$ |

![[vc-05-integral-theorems-unified.webp|480]]
*Geometric comparison of the three vector integral theorems: Green's Theorem relates 2D interior curl to boundary circulation (left); Stokes' Theorem lifts that balance to a 3D open cap and its boundary loop (center); Gauss's Divergence Theorem equates 3D interior divergence to outward flux across a closed shell (right).*

### 5.2 Green's Theorem in the plane

Partition a flat region $D$ into a fine grid of small rectangles. Around each small cell, the counterclockwise circulation equals $(\partial Q/\partial x - \partial P/\partial y)\,\Delta A$. Along every shared interior edge, adjacent cells run in opposite directions and cancel identically; only the outer perimeter $C$ survives.

> [!info] Green's Theorem (circulation-curl and flux-divergence forms)
> Let $C$ be a positively oriented (counterclockwise), piecewise-smooth, simple closed curve enclosing a 2D region $D$, and let $P(x, y)$ and $Q(x, y)$ have continuous first partial derivatives on an open region containing $D$.
>
> **Tangential (circulation-curl) form:**
> $$\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$$
>
> **Normal (2D flux-divergence) form** ($\hat{\mathbf{n}}$ outward unit normal to $C$):
> $$\oint_C \mathbf{F}\cdot\hat{\mathbf{n}}\,ds = \oint_C (P\,dy - Q\,dx) = \iint_D \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y}\right)dA$$
>
> *(Stewart 8e, Sec. 16.4; Kreyszig 10e, Sec. 10.4)*

Setting $\partial Q/\partial x - \partial P/\partial y = 1$ gives the **Green's Theorem area formulas** (used by mechanical planimeters to measure irregular areas by tracing the boundary alone):

$$A(D) = \oint_C x\,dy = -\oint_C y\,dx = \frac{1}{2}\oint_C (x\,dy - y\,dx)$$

### 5.3 Stokes' Theorem in 3D

Tilt and bend the flat region $D$ of Green's Theorem into a curved 3D cap $S$ bounded by a closed space curve $C$. The local spin around the surface normal $\hat{\mathbf{n}}$ is $(\nabla \times \mathbf{F}) \cdot \hat{\mathbf{n}}$, and internal edges still cancel pairwise across $S$ so only the rim $C$ survives.

> [!info] Stokes' Theorem
> Let $S$ be an oriented piecewise-smooth **open** surface bounded by a simple, closed, piecewise-smooth curve $C$ with **positive orientation** (when you walk along $C$ with your head pointing in the direction of $\hat{\mathbf{n}}$, the surface $S$ lies on your left; equivalently, curling the fingers of your right hand along $C$ makes your thumb point along $\hat{\mathbf{n}}$). Then:
>
> $$\oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}$$
>
> *(Stewart 8e, Sec. 16.8; Kreyszig 10e, Sec. 10.9)*

Stokes' Theorem delivers two major shortcuts on exams:
1. **Hard curve $\to$ easy surface:** If $C$ is a 3D polygon or tilted intersection curve, evaluating $\iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}$ on a flat planar cap avoids parameterizing multiple curve segments.
2. **Surface independence:** Any two oriented surfaces $S_1$ and $S_2$ that share the **same** oriented boundary loop $C$ have the exact same curl flux $\iint_{S_1} (\nabla \times \mathbf{F})\cdot d\mathbf{S} = \iint_{S_2} (\nabla \times \mathbf{F})\cdot d\mathbf{S}$. You can always replace a complicated dome (such as a hemisphere or paraboloid) with the flat disk closing its rim!

### 5.4 Gauss's Divergence Theorem in 3D

Subdivide a 3D solid control volume $E$ into tiny bricks. The net outward flux from each brick is $(\nabla \cdot \mathbf{F})\,\Delta V$. Across every shared interior face, the outward normal of one brick is the inward normal of its neighbor, so interior face fluxes cancel pairwise and only the net flux across the closed outer shell $\partial E$ remains.

> [!info] Gauss's Divergence Theorem
> Let $E$ be a simple solid region in $\mathbb{R}^3$ whose **closed** boundary surface $\partial E$ is oriented with **outward** unit normal $\hat{\mathbf{n}}$. If $\mathbf{F}$ has continuous first partial derivatives on an open region containing $E$, then:
>
> $$\oiint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV$$
>
> *(Stewart 8e, Sec. 16.9; Kreyszig 10e, Sec. 10.7)*

This theorem is the mathematical bridge between integral control-volume laws and differential PDEs in mechanical engineering:
- **Continuity equation (Fluid Mechanics):** Applying Gauss's theorem to mass conservation $\frac{d}{dt}\iiint_E \rho\,dV + \oiint_{\partial E} \rho\mathbf{V}\cdot d\mathbf{S} = 0$ yields $\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{V}) = 0$.
- **Heat diffusion equation (Heat Transfer):** Applying Gauss's theorem to an energy balance with Fourier's Law $\mathbf{q}'' = -k\nabla T$ converts surface heat loss $\oiint \mathbf{q}''\cdot d\mathbf{S}$ into $\iiint (-k\nabla^2 T)\,dV$, yielding $\rho c_p \frac{\partial T}{\partial t} = k\nabla^2 T + \dot{q}_{\text{gen}}$.

> [!example] Worked Example 6. Green's Theorem on a semicircular region (Stewart 8e, Sec. 16.4 style)
> Evaluate $\oint_C (y^2\,dx + 3xy\,dy)$, where $C$ is the positively oriented (counterclockwise) boundary of the upper semicircular region $D = \{(x, y) \mid x^2 + y^2 \le 4,\; y \ge 0\}$.
>
> **Basis:** $C$ is a simple closed CCW loop; $P = y^2$ and $Q = 3xy$ are smooth on $D$.
>
> **Step 1: Compute the 2D curl integrand**
> $$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{\partial}{\partial x}(3xy) - \frac{\partial}{\partial y}(y^2) = 3y - 2y = y$$
>
> **Step 2: Apply Green's Theorem in polar coordinates**
> On the upper half-disk $D$, $0 \le r \le 2$, $0 \le \theta \le \pi$, $y = r\sin\theta$, and $dA = r\,dr\,d\theta$:
> $$\oint_C (y^2\,dx + 3xy\,dy) = \iint_D y\,dA = \int_0^\pi \int_0^2 (r\sin\theta)\,r\,dr\,d\theta$$
> $$= \left(\int_0^\pi \sin\theta\,d\theta\right)\left(\int_0^2 r^2\,dr\right) = \bigl[-\cos\theta\bigr]_0^\pi \left[\frac{r^3}{3}\right]_0^2 = (2)\left(\frac{8}{3}\right) = \frac{16}{3} \approx 5.333$$
>
> **Sanity check (direct line integral):** On the bottom diameter $y = 0$, both $P$ and $Q$ vanish, so that segment contributes $0$. On the upper arc $x = 2\cos t$, $y = 2\sin t$ ($0 \le t \le \pi$), $\int_0^\pi [4\sin^2 t(-2\sin t) + 12\sin t\cos t(2\cos t)]\,dt = 16/3$. Exact match.
>
> > [!success] Answer
> > $\oint_C (y^2\,dx + 3xy\,dy) = \dfrac{16}{3} \approx 5.333$.

> [!example] Worked Example 7. Stokes' Theorem on a tilted elliptical intersection curve (Stewart 8e, Sec. 16.8 style)
> Evaluate the circulation $\oint_C \mathbf{F} \cdot d\mathbf{r}$ for $\mathbf{F}(x, y, z) = -y^2\mathbf{i} + x\mathbf{j} + z^2\mathbf{k}$, where $C$ is the curve of intersection of the plane $y + z = 2$ and the cylinder $x^2 + y^2 = 1$, oriented counterclockwise when viewed from above.
>
> **Basis:** Choose the flat elliptical disk $S: z = 2 - y$ over $D: x^2 + y^2 \le 1$ with upward normal $\hat{\mathbf{n}}$ (matches CCW view from $+z$).
>
> **Step 1: Compute $\nabla \times \mathbf{F}$**
> $$\nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ -y^2 & x & z^2 \end{vmatrix} = (0 - 0)\mathbf{i} + (0 - 0)\mathbf{j} + (1 - (-2y))\mathbf{k} = \langle 0,\; 0,\; 1 + 2y \rangle$$
>
> **Step 2: Form the upward vector area element $d\mathbf{S}$ on $z = g(x, y) = 2 - y$**
> $$g_x = 0, \qquad g_y = -1 \implies d\mathbf{S} = \langle -g_x,\; -g_y,\; 1 \rangle\,dA = \langle 0,\; 1,\; 1 \rangle\,dA$$
>
> **Step 3: Apply Stokes' Theorem and integrate over $D: x^2 + y^2 \le 1$**
> $$(\nabla \times \mathbf{F}) \cdot d\mathbf{S} = \langle 0,\; 0,\; 1 + 2y \rangle \cdot \langle 0,\; 1,\; 1 \rangle\,dA = (1 + 2y)\,dA$$
> $$\oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_D (1 + 2y)\,dA = \int_0^{2\pi} \int_0^1 (1 + 2r\sin\theta)\,r\,dr\,d\theta$$
> Because $\int_0^{2\pi} \sin\theta\,d\theta = 0$, the $2r^2\sin\theta$ term vanishes by symmetry:
> $$\oint_C \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} \left[\frac{r^2}{2}\right]_0^1 d\theta = (2\pi)\left(\frac{1}{2}\right) = \pi \approx 3.142$$
>
> > [!success] Answer
> > $\oint_C \mathbf{F} \cdot d\mathbf{r} = \pi \approx 3.142$.

> [!example] Worked Example 8. Gauss's Divergence Theorem on a sphere and a closed cylinder (Kreyszig 10e, Sec. 10.7 style)
> Compute the total outward flux $\oiint_{\partial E} \mathbf{F} \cdot d\mathbf{S}$ for:
> **(a)** $\mathbf{F} = x^3\mathbf{i} + y^3\mathbf{j} + z^3\mathbf{k}$ across the closed sphere $x^2 + y^2 + z^2 = 4$ ($R = 2$); and
> **(b)** $\mathbf{F} = 2x\mathbf{i} + 3y\mathbf{j} + z^2\mathbf{k}$ across the closed right circular cylinder $x^2 + y^2 \le 9$ ($R = 3$), $0 \le z \le 4$ (including lateral wall, top lid, and bottom base).
>
> **Basis:** Both surfaces are closed and oriented outward; all components of $\mathbf{F}$ are smooth polynomials on $\mathbb{R}^3$.
>
> **Part (a): Sphere $R = 2$ in spherical coordinates $(\rho, \phi, \theta)$**
> $$\nabla \cdot \mathbf{F} = 3x^2 + 3y^2 + 3z^2 = 3\rho^2$$
> Using $dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ from [[Multiple Integrals]]:
> $$\Phi = \iiint_E 3\rho^2\,dV = \int_0^{2\pi} d\theta \int_0^\pi \sin\phi\,d\phi \int_0^2 3\rho^4\,d\rho$$
> $$\Phi = (2\pi)(2)\left[\frac{3\rho^5}{5}\right]_0^2 = (4\pi)\left(\frac{96}{5}\right) = \frac{384\pi}{5} \approx 241.27$$
>
> **Part (b): Closed cylinder $R = 3$, $0 \le z \le 4$ in cylindrical coordinates $(r, \theta, z)$**
> Direct flux integration would require three separate surface integrals (top disk, bottom disk, and curved wall). Gauss's Divergence Theorem reduces all three faces to a single triple integral:
> $$\nabla \cdot \mathbf{F} = \frac{\partial}{\partial x}(2x) + \frac{\partial}{\partial y}(3y) + \frac{\partial}{\partial z}(z^2) = 2 + 3 + 2z = 5 + 2z$$
> $$\Phi = \int_0^{2\pi} d\theta \int_0^3 r\,dr \int_0^4 (5 + 2z)\,dz$$
> $$\Phi = (2\pi)\left[\frac{r^2}{2}\right]_0^3 \left[5z + z^2\right]_0^4 = (2\pi)\left(\frac{9}{2}\right)(20 + 16) = (9\pi)(36) = 324\pi \approx 1017.88$$
>
> > [!success] Answer
> > **(a)** $\Phi = \dfrac{384\pi}{5} \approx 241.27$; **(b)** $\Phi = 324\pi \approx 1017.88$.

## 6. Self-checks

> [!question]- 1. A particle moves along a 3D curve with constant speed $v = 10\text{ m/s}$, yet its acceleration vector is nonzero. Which component ($a_T$, $a_N$, or $a_B$) is nonzero, and what physical quantity does it measure?
> > [!success]- Answer
> > Only $a_N = \kappa v^2 = v^2/\rho_c$ is nonzero. Constant speed forces $a_T = dv/dt = 0$, and $a_B$ is identically zero for every smooth 3D curve. Nonzero $a_N$ measures how sharply the path bends (its curvature $\kappa$).

> [!question]- 2. Is the expression $\nabla \times (\nabla \cdot \mathbf{F})$ mathematically valid? What about $\nabla(\nabla \cdot \mathbf{F})$?
> > [!success]- Answer
> > $\nabla \times (\nabla \cdot \mathbf{F})$ is **invalid** because $\nabla \cdot \mathbf{F}$ is a scalar field and curl acts only on vector fields. $\nabla(\nabla \cdot \mathbf{F})$ is **valid**: it takes the gradient of a scalar field and produces a vector field.

> [!question]- 3. A steady incompressible fluid flows through a pipe with no leaks. Without computing any components, what is the value of $\nabla \cdot \mathbf{V}$ inside the fluid, and what is the net volumetric flux $\oiint_{\partial E} \mathbf{V}\cdot d\mathbf{S}$ across any closed control surface inside the pipe?
> > [!success]- Answer
> > Both are identically **zero**. Incompressibility requires $\nabla \cdot \mathbf{V} = 0$ everywhere, and Gauss's Divergence Theorem then forces $\oiint_{\partial E} \mathbf{V}\cdot d\mathbf{S} = \iiint_E 0\,dV = 0$ (inflow equals outflow).

> [!question]- 4. A vector field $\mathbf{F}$ satisfies $\nabla \times \mathbf{F} = \mathbf{0}$ everywhere in $\mathbb{R}^3$. What is the circulation $\oint_C \mathbf{F}\cdot d\mathbf{r}$ around a knotted 3D closed loop $C$?
> > [!success]- Answer
> > Zero. Because $\mathbb{R}^3$ is simply connected, $\nabla \times \mathbf{F} = \mathbf{0}$ guarantees $\mathbf{F} = \nabla\phi$, so the Fundamental Theorem for Line Integrals gives $\phi(\mathbf{r}(a)) - \phi(\mathbf{r}(a)) = 0$ around any closed loop.

> [!question]- 5. Can you apply Gauss's Divergence Theorem directly to the open paraboloid cap $z = 4 - x^2 - y^2$ ($z \ge 0$) from Worked Example 5 without adding a bottom disk?
> > [!success]- Answer
> > **No.** Gauss's Divergence Theorem applies only to a **closed** surface enclosing a solid volume. To use Gauss's theorem on an open cap, you must close it with the bottom disk $S_{\text{base}}$ at $z = 0$ (oriented downward, $\hat{\mathbf{n}} = -\mathbf{k}$), compute the triple integral over the enclosed solid, and **subtract** the flux through $S_{\text{base}}$. (In Worked Example 5, $\mathbf{F} = \langle x, y, z \rangle$ has $z = 0$ on $S_{\text{base}}$, so the base flux happens to be $0$, and $\iiint_E 3\,dV = 3 \times 8\pi = 24\pi$!)

> [!question]- 6. A problem asks for $\iint_S (\nabla \times \mathbf{F})\cdot d\mathbf{S}$ over the upper hemisphere $x^2 + y^2 + z^2 = 9$, $z \ge 0$, with upward normal. What is the fastest shortcut to evaluate it?
> > [!success]- Answer
> > By **Stokes' Theorem** (surface independence), replace the curved hemisphere with the flat disk $D: x^2 + y^2 \le 9$ in the plane $z = 0$ with upward normal $\hat{\mathbf{n}} = \mathbf{k}$. Then $\iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S} = \iint_D (\nabla\times\mathbf{F})_z\big|_{z=0}\,dA$. This avoids spherical coordinates completely.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Directional derivative, max rate of change, and surface normal
- **Spot it:** Given $f(x, y, z)$, a point $P$, and either a direction vector $\mathbf{v}$, "from $P$ toward $Q$," or "normal vector / tangent plane to $f(x,y,z) = c$."
- **3-Minute Steps:**
  1. Compute $\nabla f = \langle f_x, f_y, f_z \rangle$ and plug in $P$ immediately.
  2. For max rate of change, return $|\nabla f(P)|$; for steepest direction, return $\nabla f(P)$.
  3. For directional derivative, form $\mathbf{v}$ (or $\overrightarrow{PQ} = Q - P$), **divide by $|\mathbf{v}|$** to get $\hat{\mathbf{u}}$, then compute $\nabla f(P) \cdot \hat{\mathbf{u}}$.
- **Traps & conventions:** Forgetting to normalize $\mathbf{v}$ is the single most common error; also watch for "steepest descent" (negate $\nabla f$).
- **Sanity check:** Always verify $|D_{\hat{\mathbf{u}}} f| \le |\nabla f(P)|$.

### Pattern 2: Divergence, curl, and irrotational / solenoidal classification
- **Spot it:** Given $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$, asked for $\nabla\cdot\mathbf{F}$, $\nabla\times\mathbf{F}$, or an unknown constant $a$ making $\mathbf{F}$ solenoidal or irrotational.
- **3-Minute Steps:**
  1. **Solenoidal / incompressible:** set $P_x + Q_y + R_z = 0$ and solve for the unknown constant.
  2. **Irrotational / conservative:** set the three curl components $R_y - Q_z = 0$, $P_z - R_x = 0$, and $Q_x - P_y = 0$.
  3. **Numerical curl at a point:** differentiate symbolically first, then substitute $(x, y, z)$.
- **Traps & conventions:** Never plug in the point coordinates *before* taking partial derivatives (differentiating constants always gives zero!). Keep the minus sign on the $\mathbf{j}$-component of the $3 \times 3$ determinant.
- **Sanity check:** Divergence must be a **scalar** (no $\mathbf{i}, \mathbf{j}, \mathbf{k}$); curl must be a **vector**.

### Pattern 3: Line integral of a vector field ($\int_C \mathbf{F} \cdot d\mathbf{r}$)
- **Spot it:** Asked for work $\int_C \mathbf{F}\cdot d\mathbf{r}$ or $\int_C (P\,dx + Q\,dy + R\,dz)$ along a specified curve between two points.
- **3-Minute Steps:**
  1. **Always run the curl test first** (takes 15 seconds): check $Q_x = P_y$ (2D) or $\nabla\times\mathbf{F} = \mathbf{0}$ (3D).
  2. If conservative on a simply connected domain, integrate $P$ wrt $x$, match $Q$ and $R$ to get $\phi$, and compute $\phi(B) - \phi(A)$. Ignore the curve entirely.
  3. If non-conservative and $C$ is **open**, parameterize $\mathbf{r}(t)$ ($a \le t \le b$), compute $\mathbf{r}'(t)$, and integrate $\mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt$.
  4. If non-conservative and $C$ is **closed**, jump to Pattern 4 (Green's or Stokes' Theorem).
- **Traps & conventions:** Check for singularities (division by $x^2 + y^2$ at the origin) before declaring a field globally conservative.
- **Sanity check:** For a conservative field, check $\nabla\phi = \mathbf{F}$ by differentiating your potential before plugging in endpoints.

### Pattern 4: Closed-loop circulation via Green's Theorem or Stokes' Theorem
- **Spot it:** Closed line integral $\oint_C \mathbf{F}\cdot d\mathbf{r}$ around a 2D boundary (triangle, circle, rectangle) or 3D intersection curve, or flux of $\nabla\times\mathbf{F}$ across a curved dome.
- **3-Minute Steps:**
  1. **2D closed loop:** compute $Q_x - P_y$; if it simplifies to a constant $k$, the answer is simply $k \cdot \text{Area}(D)$ (negate if $C$ is clockwise).
  2. **3D closed loop or dome curl flux:** compute $\nabla\times\mathbf{F}$, pick the **flattest** surface $S$ sharing boundary $C$ (usually a plane $z = g(x, y)$), form $d\mathbf{S} = \langle -g_x, -g_y, 1 \rangle\,dA$, and integrate $(\nabla\times\mathbf{F})\cdot d\mathbf{S}$ over the 2D projection $D$.
- **Traps & conventions:** Check orientation (clockwise vs. counterclockwise). Reversing $C$ flips the sign of the answer.
- **Sanity check:** If $\mathbf{F}$ is conservative, $\nabla\times\mathbf{F} = \mathbf{0}$ and the closed-loop integral must be $0$.

### Pattern 5: Flux across a closed or open surface ($\iint_S \mathbf{F} \cdot d\mathbf{S}$)
- **Spot it:** Asked for outward flux across a sphere, box, cylinder, cone, or paraboloid cap.
- **3-Minute Steps:**
  1. Check whether $S$ is **closed**. If closed, use **Gauss's Divergence Theorem**: compute $\nabla\cdot\mathbf{F}$ and evaluate $\iiint_E (\nabla\cdot\mathbf{F})\,dV$ (if $\nabla\cdot\mathbf{F} = c$ is constant, the answer is immediately $c \cdot \text{Volume}(E)$!).
  2. If $S$ is **open** ($z = g(x, y)$), either use the direct shortcut $\iint_D (-P g_x - Q g_y + R)\,dA$ OR cap $S$ with a flat disk $S_{\text{cap}}$, apply Gauss's theorem to the closed solid, and subtract $\iint_{S_{\text{cap}}} \mathbf{F}\cdot d\mathbf{S}$.
- **Traps & conventions:** Verify outward vs. inward orientation; when capping an open surface, remember the cap's outward normal usually points **downward** ($-\mathbf{k}$).
- **Sanity check:** For radial outward fields like $\mathbf{F} = \langle x, y, z \rangle$, outward flux across any surface enclosing the origin must be strictly positive.

## Appendix A. Formula sheet

### Space curves and Frenet-Serret frame

| Quantity | Formula | Units / Notes |
|---|---|---|
| Velocity & speed | $\mathbf{v}(t) = \mathbf{r}'(t)$, $v(t) = |\mathbf{r}'(t)|$ | $\text{m/s}$ |
| Arc length | $s = \int_a^b |\mathbf{r}'(t)|\,dt$ | $\text{m}$ |
| Unit tangent, normal, binormal | $\mathbf{T} = \frac{\mathbf{r}'}{|\mathbf{r}'|}$, $\mathbf{N} = \frac{\mathbf{T}'}{|\mathbf{T}'|}$, $\mathbf{B} = \mathbf{T}\times\mathbf{N}$ | Dimensionless unit triad |
| Curvature & radius of curvature | $\kappa = \frac{|\mathbf{T}'(t)|}{|\mathbf{r}'(t)|} = \frac{|\mathbf{r}' \times \mathbf{r}''|}{|\mathbf{r}'|^3}$, $\rho_c = \frac{1}{\kappa}$ | $\kappa$ in $\text{m}^{-1}$, $\rho_c$ in $\text{m}$ |
| Torsion | $\tau = \frac{(\mathbf{r}' \times \mathbf{r}'')\cdot\mathbf{r}'''}{|\mathbf{r}' \times \mathbf{r}''|^2}$ | $\text{m}^{-1}$ ($\tau = 0$ for planar curves) |
| Tangential & normal acceleration | $a_T = \frac{dv}{dt} = \frac{\mathbf{v}\cdot\mathbf{a}}{|\mathbf{v}|}$, $a_N = \kappa v^2 = \frac{|\mathbf{v}\times\mathbf{a}|}{|\mathbf{v}|}$ | $\text{m/s}^2$ ($a_B = 0$) |

### Del operators and identities (Cartesian)

| Operator / Identity | Formula | Output Type |
|---|---|---|
| Gradient | $\nabla f = f_x\mathbf{i} + f_y\mathbf{j} + f_z\mathbf{k}$ | Vector |
| Directional derivative | $D_{\hat{\mathbf{u}}} f = \nabla f \cdot \hat{\mathbf{u}}$ ($|\hat{\mathbf{u}}| = 1$) | Scalar |
| Divergence | $\nabla \cdot \mathbf{F} = P_x + Q_y + R_z$ | Scalar |
| Curl | $\nabla \times \mathbf{F} = (R_y - Q_z)\mathbf{i} + (P_z - R_x)\mathbf{j} + (Q_x - P_y)\mathbf{k}$ | Vector |
| Laplacian | $\nabla^2 f = f_{xx} + f_{yy} + f_{zz}$ | Scalar |
| Universal zero identities | $\nabla \times (\nabla f) = \mathbf{0}$, $\nabla \cdot (\nabla \times \mathbf{F}) = 0$ | Vector / Scalar |
| Vector Laplacian identity | $\nabla \times (\nabla \times \mathbf{F}) = \nabla(\nabla \cdot \mathbf{F}) - \nabla^2\mathbf{F}$ | Vector |

### Line integrals, surface integrals, and integral theorems

| Relation | Formula | Condition |
|---|---|---|
| Scalar line integral | $\int_C f\,ds = \int_a^b f(\mathbf{r}(t))|\mathbf{r}'(t)|\,dt$ | Orientation-independent |
| Vector line integral | $\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt$ | Flips sign if $C$ reversed |
| Fundamental Theorem (Line) | $\int_C \nabla\phi \cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))$ | Conservative $\mathbf{F} = \nabla\phi$ |
| Scalar surface integral | $\iint_S f\,dS = \iint_D f(\mathbf{r}(u,v))|\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$ | Orientation-independent |
| Vector flux integral | $\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_D \mathbf{F}\cdot(\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$ | Explicit $z=g(x,y)$: $\iint_D (-Pg_x - Qg_y + R)\,dA$ |
| Green's Theorem (circulation) | $\oint_C (P\,dx + Q\,dy) = \iint_D (Q_x - P_y)\,dA$ | 2D closed CCW loop $C = \partial D$ |
| Green's Area Formula | $A(D) = \frac{1}{2}\oint_C (x\,dy - y\,dx)$ | 2D closed CCW loop $C = \partial D$ |
| Stokes' Theorem | $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F})\cdot d\mathbf{S}$ | 3D open cap $S$, right-hand rule $C = \partial S$ |
| Gauss's Divergence Theorem | $\oiint_{\partial E} \mathbf{F}\cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV$ | 3D closed outward surface $\partial E$ |

## Appendix B. Board traps

1. **Unnormalized direction vector in $D_{\hat{\mathbf{u}}} f$.** Using $\mathbf{v}$ instead of $\hat{\mathbf{u}} = \mathbf{v}/|\mathbf{v}|$ multiplies the answer by $|\mathbf{v}|$.
2. **Substituting coordinates before differentiating.** Always take partial derivatives symbolically to form $\nabla f$, $\nabla\cdot\mathbf{F}$, or $\nabla\times\mathbf{F}$ before plugging in point $P$.
3. **Mixing up scalar and vector outputs.** Gradient and curl return **vectors**; divergence, directional derivative, and Laplacian return **scalars**.
4. **Dropping the minus sign on the $\mathbf{j}$-component of curl.** The $3 \times 3$ determinant gives $-\left(\frac{\partial R}{\partial x} - \frac{\partial P}{\partial z}\right)\mathbf{j} = \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right)\mathbf{j}$.
5. **Declaring $\nabla \times \mathbf{F} = \mathbf{0}$ conservative across a hole.** If $\mathbf{F}$ has a singularity inside the loop (such as $1/(x^2 + y^2)$ at the origin), the domain is not simply connected and $\oint_C \mathbf{F}\cdot d\mathbf{r}$ need not be zero.
6. **Clockwise orientation in Green's Theorem.** Green's Theorem assumes counterclockwise ($+$) traversal; a clockwise loop requires negating the double integral.
7. **Applying Gauss's Divergence Theorem to an open surface.** An open dome or paraboloid cap has no closed boundary; you must either integrate flux directly or cap it and subtract the cap's flux.
8. **Forgetting the square root cancels in flux integrals.** For $z = g(x, y)$, scalar $dS = \sqrt{1 + g_x^2 + g_y^2}\,dA$ keeps the square root, whereas vector $d\mathbf{S} = \langle -g_x, -g_y, 1 \rangle\,dA$ has **no** square root.
9. **Wrong normal direction on $z = g(x, y)$.** $\langle -g_x, -g_y, 1 \rangle$ always points **upward** ($+z$ component); if the problem asks for downward or inward flux, negate it to $\langle g_x, g_y, -1 \rangle$.
10. **Math vs. ISO/Physics spherical angle swap.** This pack and [[Multiple Integrals]] use $(\rho, \phi, \theta)$ with polar angle $\phi$ from $+z$; physics/ISO texts use $(r, \theta, \phi)$ with polar angle $\theta$ from $+z$. Always verify which angle sits inside $\sin(\cdot)$.
11. **Forgetting the Jacobian factor in curvilinear integrals.** Polar/cylindrical area and volume carry $r$ ($dA = r\,dr\,d\theta$, $dV = r\,dz\,dr\,d\theta$), and spherical volume carries $\rho^2\sin\phi$.
12. **Confusing fluid vorticity with angular velocity.** Vorticity is $\nabla \times \mathbf{V} = 2\boldsymbol{\Omega}$, which is **twice** the local angular velocity of a fluid particle.

## Appendix C. Source index

### Source Mapping

| Source | Pages / Sections | Where used in this pack |
|---|---|---|
| Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 10 | pp. 244-290 | Vector algebra bridge, del operator notation, board-exam problem style (Sec. 1-3, Solving Guide) |
| AERC Review Handout, Day 02 | pp. 2-3 | 3D vector algebra conventions and right-handed basis (Assumed background, Sec. 1-2) |
| Erwin Kreyszig, *Advanced Engineering Mathematics*, 10th ed. | Ch. 9 (Sec. 9.5-9.9), Ch. 10 (Sec. 10.1-10.9) | Space curves, Frenet-Serret frame, grad/div/curl/Laplacian, curvilinear coordinates, line/surface integrals, Green, Stokes, Gauss (Sec. 1-5, Worked Examples 3, 8) |
| James Stewart, *Calculus: Early Transcendentals*, 8th ed. | Ch. 13 (Sec. 13.1-13.4), Ch. 16 (Sec. 16.1-16.9) | Curvature/torsion, conservative field tests, parametric surfaces, flux integrals, integral theorems (Sec. 1-5, Worked Examples 1, 5, 6, 7) |
| Vault prerequisites | [[Partial Differentiation]], [[Multiple Integrals]], [[Vectors and Kinematics]], [[Advanced math- matrices, vectors & complex numbers]] | Shared notation for $\nabla f$, polar/cylindrical/spherical coordinates, 3D vector products, and curvilinear acceleration |

### Figure Specifications (`Images/`)

| File | Section | Description & Data Basis |
|---|---|---|
| `vc-01-helix-tnb-frame.webp` | Sec. 1.2 | 3D circular helix $\mathbf{r}(t) = \langle 3\cos t, 3\sin t, 4t \rangle$ with orthonormal triad $\mathbf{T}, \mathbf{N}, \mathbf{B}$ plotted at $P(0, 3, 2\pi)$ (Worked Example 1). |
| `vc-02-grad-div-curl-fields.webp` | Sec. 2.4 | 3-panel 2D field comparison: gradient normal to contours of $f = x^2 + 2y^2$, radial source $\mathbf{F} = \langle x, y \rangle$ ($\nabla\cdot\mathbf{F} = 2$), and vortex $\mathbf{F} = \langle -y, x \rangle$ ($\nabla\times\mathbf{F} = 2\mathbf{k}$). |
| `vc-03-line-integral-paths.webp` | Sec. 3.3 | Non-conservative field $\mathbf{F} = \langle y^2, 2xy + x \rangle$ with paths $C_1$ ($y=x$, $W=3/2$) and $C_2$ ($y=x^2$, $W=5/3$) and shaded enclosed area $A = 1/6$ (Worked Example 4). |
| `vc-04-surface-flux-normal.webp` | Sec. 4.3 | 3D paraboloid cap $S: z = 4 - x^2 - y^2$ ($z \ge 0$) over projection disk $D: x^2 + y^2 \le 4$, showing outward normal $\hat{\mathbf{n}}$ and field vector $\mathbf{F} = \langle x, y, z \rangle$ (Worked Example 5). |
| `vc-05-integral-theorems-unified.webp` | Sec. 5.1 | 3-panel schematic comparing Green's Theorem (2D region $D$ and CCW loop $C$), Stokes' Theorem (3D open cap $S$ and loop $C$), and Gauss's Divergence Theorem (3D solid $E$ and closed outward shell $\partial E$). |
