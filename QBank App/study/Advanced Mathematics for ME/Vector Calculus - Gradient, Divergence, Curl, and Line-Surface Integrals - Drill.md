---
type: drill-set
generated: drill_to_md
drill: amath-vector-calculus-gradient-divergence
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals"
companion: "[[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals - Reviewer]]"
tags:
  - drill
---
# Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals - Reviewer]].

## Formulas from memory

> [!question]- VC1F1. Arc length $s$ of a smooth 3D space curve $\mathbf{r}(t) = \langle x(t), y(t), z(t) \rangle$ on $a \le t \le b$
> $$s = \int_a^b |\mathbf{r}'(t)|\,dt = \int_a^b \sqrt{[x'(t)]^2 + [y'(t)]^2 + [z'(t)]^2}\,dt$$

> [!question]- VC1F2. Frenet-Serret moving triad ($\mathbf{T}, \mathbf{N}, \mathbf{B}$), curvature $\kappa$, and torsion $\tau$
> $$\mathbf{T} = \frac{\mathbf{r}'}{|\mathbf{r}'|}, \quad \mathbf{N} = \frac{\mathbf{T}'}{|\mathbf{T}'|}, \quad \mathbf{B} = \mathbf{T} \times \mathbf{N}$$ $$\kappa = \frac{|\mathbf{T}'|}{|\mathbf{r}'|} = \frac{|\mathbf{r}' \times \mathbf{r}''|}{|\mathbf{r}'|^3}, \quad \rho_c = \frac{1}{\kappa}, \quad \tau = \frac{(\mathbf{r}' \times \mathbf{r}'') \cdot \mathbf{r}'''}{|\mathbf{r}' \times \mathbf{r}''|^2}$$

> [!question]- VC1F3. Tangential ($a_T$), normal ($a_N$), and binormal ($a_B$) acceleration components in 3D
> $$a_T = \frac{dv}{dt} = \frac{\mathbf{v} \cdot \mathbf{a}}{|\mathbf{v}|}, \quad a_N = \kappa v^2 = \frac{v^2}{\rho_c} = \frac{|\mathbf{v} \times \mathbf{a}|}{|\mathbf{v}|} = \sqrt{|\mathbf{a}|^2 - a_T^2}, \quad a_B = 0$$

> [!question]- VC1F4. Gradient $\nabla f$, directional derivative $D_{\hat{\mathbf{u}}} f$, and unit normal to a level surface $f(x, y, z) = c$
> $$\nabla f = \frac{\partial f}{\partial x}\mathbf{i} + \frac{\partial f}{\partial y}\mathbf{j} + \frac{\partial f}{\partial z}\mathbf{k}, \quad D_{\hat{\mathbf{u}}} f = \nabla f \cdot \hat{\mathbf{u}} \; (|\hat{\mathbf{u}}| = 1), \quad \hat{\mathbf{n}} = \pm \frac{\nabla f}{|\nabla f|}$$

> [!question]- VC1F5. Divergence $\nabla \cdot \mathbf{F}$ and curl $\nabla \times \mathbf{F}$ of $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$ in Cartesian coordinates
> $$\nabla \cdot \mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$ $$\nabla \times \mathbf{F} = \left(\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}\right)\mathbf{i} + \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right)\mathbf{j} + \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)\mathbf{k}$$

> [!question]- VC1F6. Laplacian $\nabla^2 f$ in Cartesian coordinates, plus the two universal second-order zero identities
> $$\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}$$ $$\nabla \times (\nabla f) = \mathbf{0}, \qquad \nabla \cdot (\nabla \times \mathbf{F}) = 0$$

> [!question]- VC1F7. Laplacian $\nabla^2 f$ in cylindrical coordinates $(r, \theta, z)$
> $$\nabla^2 f = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial f}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 f}{\partial \theta^2} + \frac{\partial^2 f}{\partial z^2}$$

> [!question]- VC1F8. Scalar line integral $\int_C f\,ds$, vector line integral $\int_C \mathbf{F} \cdot d\mathbf{r}$, and Fundamental Theorem for Line Integrals
> $$\int_C f\,ds = \int_a^b f(\mathbf{r}(t))|\mathbf{r}'(t)|\,dt, \quad \int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt$$ For conservative $\mathbf{F} = \nabla \phi$: $$\int_C \nabla \phi \cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))$$

> [!question]- VC1F9. Scalar surface area element $dS$ and upward vector flux integral $\iint_S \mathbf{F} \cdot d\mathbf{S}$ for an explicit graph $z = g(x, y)$
> $$dS = \sqrt{1 + g_x^2 + g_y^2}\,dA, \qquad d\mathbf{S} = \langle -g_x, -g_y, 1 \rangle\,dA$$ $$\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D (-P g_x - Q g_y + R)\,dA$$ (negate for downward orientation).

> [!question]- VC1F10. Green's Theorem (circulation-curl form) and Green's Area Formula for a 2D CCW closed loop $C = \partial D$
> $$\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA, \qquad A(D) = \frac{1}{2}\oint_C (x\,dy - y\,dx)$$

> [!question]- VC1F11. Stokes' Theorem relating circulation around a 3D boundary loop $C$ to curl flux across an open surface $S$
> $$\oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}$$ with $C = \partial S$ oriented by the right-hand rule relative to $\hat{\mathbf{n}}$.

> [!question]- VC1F12. Gauss's Divergence Theorem relating outward flux across a closed surface $\partial E$ to a triple integral over solid $E$
> $$\oiint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E (\nabla \cdot \mathbf{F})\,dV$$ where $\partial E$ is a closed surface with outward unit normal $\hat{\mathbf{n}}$.


## Problems with fresh numbers

### VC1P1

A point on a helical conveyor screw traces the space curve $\mathbf{r}(t) = 6.5\cos t\,\mathbf{i} + 6.5\sin t\,\mathbf{j} + 3t\,\mathbf{k}$ (lengths in $\text{m}$, $t$ in $\text{s}$).

> [!question]- Part 1. Find the constant speed $v$ (in $\text{m/s}$) and the arc length $s$ (in $\text{m}$) for one full turn $0 \le t \le 2\pi$.
> **Hint**
>
> $v = |\mathbf{r}'(t)| = \sqrt{R^2 + c^2}$ and $s = \int_0^{2\pi} v\,dt = 2\pi v$.
>
> **Work**
>
> $v = \sqrt{6.5^2 + 3^2} = 7.159\text{ m/s}$, $s = 2\pi(7.159) = 44.98\text{ m}$.
>
> **Answer:** $v = 7.159$ m/s; $s = 44.98$ m

> [!question]- Part 2. Find the curvature $\kappa$ and torsion $\tau$ (both in $\text{m}^{-1}$).
> **Hint**
>
> For a circular helix, $\kappa = R/(R^2 + c^2)$ and $\tau = c/(R^2 + c^2)$.
>
> **Work**
>
> $\kappa = 6.5/(6.5^2 + 3^2) = 0.1268\text{ m}^{-1}$, $\tau = 3/(6.5^2 + 3^2) = 0.0585\text{ m}^{-1}$.
>
> **Answer:** $kappa = 0.1268$ m^-1; $tau = 0.05854$ m^-1

> [!question]- Part 3. Find the radius of curvature $\rho_c$ (in $\text{m}$) and normal acceleration $a_N$ (in $\text{m/s}^2$).
> **Hint**
>
> $\rho_c = 1/\kappa$ and $a_N = \kappa v^2$.
>
> **Work**
>
> $\rho_c = 1/0.1268 = 7.885\text{ m}$, $a_N = (0.1268)(7.159)^2 = 6.50\text{ m/s}^2$.
>
> **Answer:** $rho_c = 7.885$ m; $a_N = 6.500$ m/s^2

### VC1P2

For the scalar temperature field $f(x, y, z) = 1x^2 y z + 5y z^2$, evaluate the following at point $P(1, 1, 2)$ and direction vector $\mathbf{v} = \langle 1, 2, 2 \rangle$.

> [!question]- Part 1. Find the maximum rate of change $|\nabla f(P)|$ and the directional derivative $D_{\hat{\mathbf{u}}} f(P)$ along $\mathbf{v}$.
> **Hint**
>
> $\nabla f = \langle 2axyz, ax^2 z + bz^2, ax^2 y + 2byz \rangle$, and $D_{\hat{\mathbf{u}}} f = \nabla f \cdot (\mathbf{v}/|\mathbf{v}|)$.
>
> **Work**
>
> $\nabla f(P) = \langle 4, 22, 21 \rangle$, $|\nabla f| = 30.676$, $|\mathbf{v}| = 3.000$, $D_{\hat{\mathbf{u}}} f = 30.000$.
>
> **Answer:** $|grad f| = 30.676$; $D_u f = 30.000$

> [!question]- Part 2. Find the Laplacian $\nabla^2 f(P)$.
> **Hint**
>
> $\nabla^2 f = f_{xx} + f_{yy} + f_{zz} = 2ayz + 0 + 2by$.
>
> **Work**
>
> $\nabla^2 f(P) = 2(1)(1)(2) + 2(5)(1) = 14.00$.
>
> **Answer:** $Laplacian = 14.00$

### VC1P3

Consider the 3D vector field $\mathbf{F}(x, y, z) = 3xy^2\,\mathbf{i} + 2x^2 yz\,\mathbf{j} - 6yz^2\,\mathbf{k}$ evaluated at $P(2, 3, -2)$.

> [!question]- Part 1. Find the divergence $\nabla \cdot \mathbf{F}$ at $P$.
> **Hint**
>
> $\nabla \cdot \mathbf{F} = P_x + Q_y + R_z = ay^2 + bx^2 z - 2cyz$.
>
> **Work**
>
> $\nabla \cdot \mathbf{F}(P) = 3(3)^2 + 2(2)^2(-2) - 2(6)(3)(-2) = 83.00$.
>
> **Answer:** $div F = 83.00$

> [!question]- Part 2. Find the $x$-component and $z$-component of the curl $\nabla \times \mathbf{F}$ at $P$.
> **Hint**
>
> $(\nabla \times \mathbf{F})_x = R_y - Q_z = -cz^2 - bx^2 y$, and $(\nabla \times \mathbf{F})_z = Q_x - P_y = 2bxyz - 2axy$.
>
> **Work**
>
> $(\nabla \times \mathbf{F})_x = -6(-2)^2 - 2(2)^2(3) = -48.00$; $(\nabla \times \mathbf{F})_z = 2(2)(2)(3)(-2) - 2(3)(2)(3) = -84.00$.
>
> **Answer:** $(curl F)_x = -48.00$; $(curl F)_z = -84.00$

### VC1P4

The conservative vector field $\mathbf{F}(x, y, z) = (8xy + 2z^3)\mathbf{i} + (4x^2 + 4yz)\mathbf{j} + (6xz^2 + 2y^2)\mathbf{k}$ acts on a particle moving from $A(0, 0, 1)$ to $B(2, 3, 2)$.

> [!question]- Part 1. Using the scalar potential $\phi(x, y, z)$ with $\phi(0, 0, 0) = 0$, find $\phi(B)$ and the work $W = \int_C \mathbf{F} \cdot d\mathbf{r}$ from $A$ to $B$.
> **Hint**
>
> Integrate $P, Q, R$ to get $\phi(x, y, z) = ax^2 y + bxz^3 + cy^2 z$, then evaluate $W = \phi(B) - \phi(A)$.
>
> **Work**
>
> $\phi(A) = 0.00$, $\phi(B) = 116.00$, so $W = 116.00 - 0.00 = 116.00$.
>
> **Answer:** $phi(B) = 116.00$; $W = 116.00$

### VC1P5

Compute the upward (outward) flux $\Phi = \iint_S \mathbf{F} \cdot d\mathbf{S}$ of the vector field $\mathbf{F}(x, y, z) = 1x\,\mathbf{i} + 1y\,\mathbf{j} + 3z\,\mathbf{k}$ across the open paraboloid cap $S: z = 4 - x^2 - y^2$ lying above $z = 0$.

> [!question]- Part 1. Find the outward flux $\Phi$ across $S$.
> **Hint**
>
> Use $d\mathbf{S} = \langle 2x, 2y, 1 \rangle\,dA$, substitute $z = R^2 - r^2$, and integrate in polar coordinates over $0 \le r \le R$: $\Phi = \frac{\pi}{2}(2k + m)R^4$.
>
> **Work**
>
> $\Phi = \int_0^{2\pi} d\theta \int_0^{2} [3(4)r + (2(1) - 3)r^3]\,dr = \frac{\pi}{2}(2(1) + 3)(2)^4 = 125.66$.
>
> **Answer:** $Phi = 125.66$

### VC1P6

Use Green's Theorem to evaluate $\oint_C (2y^2\,dx + 5xy\,dy)$, where $C$ is the counterclockwise boundary of the upper semicircular region $D = \{(x, y) \mid x^2 + y^2 \le 16,\; y \ge 0\}$.

> [!question]- Part 1. Find the value of the closed line integral.
> **Hint**
>
> $Q_x - P_y = (b - 2a)y$; integrate $(b - 2a)(r\sin\theta)\,r\,dr\,d\theta$ over $0 \le r \le R$, $0 \le \theta \le \pi$.
>
> **Work**
>
> $Q_x - P_y = 1y$, so $\oint_C = (1)\left(\int_0^{\pi} \sin\theta\,d\theta\right)\left(\int_0^{4} r^2\,dr\right) = (1)(2)(4^3/3) = 42.667$.
>
> **Answer:** $Circulation = 42.667$

### VC1P7

Use Stokes' Theorem to evaluate the circulation $\oint_C \mathbf{F} \cdot d\mathbf{r}$ for $\mathbf{F}(x, y, z) = -1y^2\,\mathbf{i} + 4x\,\mathbf{j} + 3z^2\,\mathbf{k}$, where $C$ is the intersection of the plane $y + z = 3$ and the cylinder $x^2 + y^2 = 25$, oriented counterclockwise when viewed from above.

> [!question]- Part 1. Find the circulation $\oint_C \mathbf{F} \cdot d\mathbf{r}$.
> **Hint**
>
> $\nabla \times \mathbf{F} = \langle 0, 0, b + 2ay \rangle$ and on $z = h - y$, $d\mathbf{S} = \langle 0, 1, 1 \rangle\,dA$. By symmetry, $\iint_D 2ay\,dA = 0$.
>
> **Work**
>
> $\oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_{x^2+y^2 \le 25} (4 + 2(1)y)\,dA = 4\pi(5)^2 = 314.159$.
>
> **Answer:** $Circulation = 314.159$

### VC1P8

Use Gauss's Divergence Theorem to find the total outward flux across two closed surfaces: (a) $\mathbf{F}_1 = 3x^3\,\mathbf{i} + 3y^3\,\mathbf{j} + 3z^3\,\mathbf{k}$ across the closed sphere $x^2 + y^2 + z^2 = 16$ ($R_s = 4$); and (b) $\mathbf{F}_2 = 4x\,\mathbf{i} + 5y\,\mathbf{j} + 3z^2\,\mathbf{k}$ across the closed right circular cylinder $x^2 + y^2 \le 25$ ($R_c = 5$), $0 \le z \le 3$.

> [!question]- Part 1. Find the outward flux $\Phi_1$ across the closed sphere.
> **Hint**
>
> $\nabla \cdot \mathbf{F}_1 = 3k\rho^2$; integrate $3k\rho^2(\rho^2\sin\phi\,d\rho\,d\phi\,d\theta)$ to get $12\pi k R_s^5 / 5$.
>
> **Work**
>
> $\Phi_1 = 4\pi \int_0^{4} 3(3)\rho^4\,d\rho = \frac{12\pi(3)(4)^5}{5} = 23,162.33$.
>
> **Answer:** $Phi_1 = 23,162.33$

> [!question]- Part 2. Find the outward flux $\Phi_2$ across the closed cylinder.
> **Hint**
>
> $\nabla \cdot \mathbf{F}_2 = a + b + 2cz$; integrate over the cylinder to get $\pi R_c^2[(a + b)H + cH^2]$.
>
> **Work**
>
> $\Phi_2 = \pi(5)^2\left[(4 + 5)(3) + 3(3)^2\right] = 4,241.15$.
>
> **Answer:** $Phi_2 = 4,241.15$


## Terms

> [!question]- VC1T1. Frenet-Serret frame ($\mathbf{T}, \mathbf{N}, \mathbf{B}$)
> A moving right-handed orthonormal triad attached to a smooth 3D space curve: unit tangent $\mathbf{T}$ along motion, principal unit normal $\mathbf{N}$ toward the center of curvature, and binormal $\mathbf{B} = \mathbf{T} \times \mathbf{N}$.

> [!question]- VC1T2. Osculating plane, curvature ($\kappa$), and torsion ($\tau$)
> The osculating plane is spanned by $\mathbf{T}$ and $\mathbf{N}$. Curvature $\kappa = |d\mathbf{T}/ds|$ ($\text{m}^{-1}$) measures bending in that plane, and torsion $\tau$ ($\text{m}^{-1}$) measures twisting out of that plane ($\tau = 0$ for planar curves).

> [!question]- VC1T3. Del operator ($\nabla$)
> The symbolic vector differential operator $\nabla = \partial_x\mathbf{i} + \partial_y\mathbf{j} + \partial_z\mathbf{k}$ that differentiates everything to its right to form gradient, divergence, curl, and Laplacian.

> [!question]- VC1T4. Gradient ($\nabla f$)
> A vector field derived from a scalar field $f$ that points in the direction of steepest ascent, has magnitude equal to the maximum rate of change, and is perpendicular to every level surface $f(x, y, z) = c$.

> [!question]- VC1T5. Divergence ($\nabla \cdot \mathbf{F}$) and solenoidal field
> Divergence is a scalar field measuring net outward flux per unit volume at a point (positive for a source, negative for a sink). A field with $\nabla \cdot \mathbf{F} = 0$ everywhere is called solenoidal (incompressible flow).

> [!question]- VC1T6. Curl ($\nabla \times \mathbf{F}$), irrotational field, and fluid vorticity
> Curl is a vector field measuring local circulation per unit area about the right-hand spin axis. A field with $\nabla \times \mathbf{F} = \mathbf{0}$ is irrotational; in fluids, vorticity is $\boldsymbol{\omega} = \nabla \times \mathbf{V} = 2\boldsymbol{\Omega}$.

> [!question]- VC1T7. Laplacian ($\nabla^2 f$) and harmonic function
> The divergence of the gradient, $\nabla^2 f = \nabla \cdot (\nabla f)$, comparing $f$ at a point to its local spherical average. Functions satisfying Laplace's equation $\nabla^2 f = 0$ are harmonic (steady conduction without heat generation).

> [!question]- VC1T8. Conservative vector field and scalar potential ($\phi$)
> A vector field expressible as $\mathbf{F} = \nabla \phi$, where $\phi$ is its scalar potential. Its line integral depends only on the endpoints and vanishes around every closed loop in a simply connected domain.

> [!question]- VC1T9. Simply connected domain
> A connected region with no holes, missing points, or missing axes that a closed loop can encircle, so any closed loop in the domain can be continuously shrunk to a point without leaving the domain.

> [!question]- VC1T10. Circulation ($\Gamma$) and vector flux ($\Phi$)
> Circulation $\oint_C \mathbf{F} \cdot d\mathbf{r}$ is the vector line integral of a field around a closed loop. Flux $\Phi = \iint_S \mathbf{F} \cdot d\mathbf{S}$ is the net flow of a vector field crossing an oriented surface $S$ along $\hat{\mathbf{n}}$.


## Theory check

> [!question]- VC1C1. A particle moves along a smooth 3D space curve at constant speed $v = 10\text{ m/s}$, yet its acceleration vector is nonzero. Which components ($a_T, a_N, a_B$) are zero and which is nonzero?
> $a_T = dv/dt = 0$ because speed is constant, and $a_B = 0$ identically for every smooth 3D curve. Only $a_N = \kappa v^2$ is nonzero, measuring how sharply the path bends.

> [!question]- VC1C2. Why is $\nabla \times (\nabla \cdot \mathbf{F})$ invalid while $\nabla(\nabla \cdot \mathbf{F})$ is valid?
> $\nabla \cdot \mathbf{F}$ is a scalar field. Curl acts only on vector fields, making $\nabla \times (\nabla \cdot \mathbf{F})$ invalid, whereas gradient acts on scalar fields and returns a vector field.

> [!question]- VC1C3. Why does $\mathbf{F} = \langle -y/(x^2 + y^2),\; x/(x^2 + y^2) \rangle$ have nonzero circulation $2\pi$ around the unit circle even though $Q_x = P_y$ everywhere away from $(0, 0)$?
> The field is undefined at the origin, so the punctured plane $\mathbb{R}^2 \setminus \{(0,0)\}$ is not simply connected. The curl test only guarantees global conservativeness on a simply connected domain.

> [!question]- VC1C4. How does reversing the orientation of a curve $C$ affect $\int_C f\,ds$ compared to $\int_C \mathbf{F} \cdot d\mathbf{r}$?
> Reversing $C$ leaves the scalar line integral $\int_C f\,ds$ unchanged (since $ds > 0$), but flips the sign of the vector line integral $\int_C \mathbf{F} \cdot d\mathbf{r}$.

> [!question]- VC1C5. Can Gauss's Divergence Theorem be applied directly to an open paraboloid cap $z = 4 - x^2 - y^2$ ($z \ge 0$) without modification?
> No. Gauss's Divergence Theorem requires a closed surface enclosing a solid. You must close the cap with the bottom disk $S_{\text{base}}$ (downward normal $-\mathbf{k}$), evaluate the triple integral over the solid, and subtract the flux through $S_{\text{base}}$.

> [!question]- VC1C6. What is the fastest way to evaluate $\iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}$ over an upper hemisphere $x^2 + y^2 + z^2 = R^2$, $z \ge 0$ (upward normal)?
> Use surface independence from Stokes' Theorem: replace the curved hemisphere with the flat disk $D: x^2 + y^2 \le R^2$ in the plane $z = 0$ with upward normal $\hat{\mathbf{n}} = \mathbf{k}$, and integrate $(\nabla \times \mathbf{F})_z|_{z=0}$ over $D$.

> [!question]- VC1C7. In steady incompressible fluid flow inside a leak-free pipe, what are $\nabla \cdot \mathbf{V}$ and the net flux $\oiint_{\partial E} \mathbf{V} \cdot d\mathbf{S}$ across any closed control surface inside the pipe?
> Both are identically zero: incompressibility forces $\nabla \cdot \mathbf{V} = 0$, and Gauss's Divergence Theorem then forces $\oiint_{\partial E} \mathbf{V} \cdot d\mathbf{S} = \iiint_E 0\,dV = 0$ (inflow equals outflow).

> [!question]- VC1C8. How does engineering math spherical notation $(\rho, \phi, \theta)$ differ from ISO/physics spherical notation $(r, \theta, \phi)$?
> In math notation, $\phi$ is the polar angle from $+z$ (carrying $\sin\phi$) and $\theta$ is the azimuth in the $xy$-plane. In ISO/physics notation, the angles swap: $\theta$ is the polar angle (carrying $\sin\theta$) and $\phi$ is the azimuth.
