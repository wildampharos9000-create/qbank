---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Advanced math: matrices, vectors & complex numbers"
drill: amath-vector-calculus-gradient-divergence
board-subject: MESL
tags:
  - advanced-mathematics-for-me
  - vector-calculus
  - reviewer
---

# Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals - Reviewer

> [!abstract] What this lesson asks for
> - Space-curve speed, arc length, Frenet-Serret triad ($\mathbf{T},\mathbf{N},\mathbf{B}$), curvature $\kappa$, torsion $\tau$, and 3D acceleration ($a_T,a_N$).
> - Gradient $\nabla f$, directional derivative $D_{\hat{\mathbf{u}}}f$, surface normal, divergence $\nabla\cdot\mathbf{F}$, curl $\nabla\times\mathbf{F}$, and Laplacian $\nabla^2 f$ in Cartesian, cylindrical, and spherical coordinates.
> - Classifying solenoidal ($\nabla\cdot\mathbf{F}=0$) and irrotational/conservative ($\nabla\times\mathbf{F}=\mathbf{0}$) fields, testing path independence, and finding scalar potentials $\phi$.
> - Line integrals, surface area, vector flux integrals $\iint_S \mathbf{F}\cdot d\mathbf{S}$, and applying Green's, Stokes', and Gauss's Divergence Theorems.

Full treatment, derivations, and every worked step: [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]].

## 1. Terms

- **Space curve:** A 3D path $\mathbf{r}(t)=\langle x(t),y(t),z(t)\rangle$, smooth where $\mathbf{r}'(t)$ is continuous and nonzero.
- **Frenet-Serret frame ($\mathbf{T},\mathbf{N},\mathbf{B}$):** Moving right-handed orthonormal triad of unit tangent $\mathbf{T}$, principal normal $\mathbf{N}$ (toward center of curvature), and binormal $\mathbf{B}=\mathbf{T}\times\mathbf{N}$.
- **Curvature ($\kappa$) and torsion ($\tau$):** Curvature $\kappa=|d\mathbf{T}/ds|$ ($\text{m}^{-1}$) measures bending (radius of curvature $\rho_c=1/\kappa$); torsion $\tau$ ($\text{m}^{-1}$) measures twisting out of the osculating plane ($\tau=0$ for planar curves).
- **Del operator ($\nabla$):** Vector differential operator $\nabla=\partial_x\mathbf{i}+\partial_y\mathbf{j}+\partial_z\mathbf{k}$ differentiating everything to its right.
- **Gradient ($\nabla f$):** Vector field pointing toward steepest increase of scalar $f$, perpendicular to every level surface $f(x,y,z)=c$.
- **Divergence ($\nabla\cdot\mathbf{F}$):** Scalar field giving net outward flux per unit volume; positive is a source, negative is a sink, zero is **solenoidal** (incompressible flow $\nabla\cdot\mathbf{V}=0$).
- **Curl ($\nabla\times\mathbf{F}$):** Vector field giving local circulation per unit area about the right-hand spin axis; zero is **irrotational**, and fluid vorticity is $\nabla\times\mathbf{V}=2\boldsymbol{\Omega}$.
- **Laplacian ($\nabla^2 f$):** Divergence of the gradient, $\nabla\cdot(\nabla f)$; functions with $\nabla^2 f=0$ are **harmonic** (steady conduction without heat generation).
- **Conservative field and potential ($\phi$):** A field $\mathbf{F}=\nabla\phi$ whose line integral depends only on endpoints and vanishes around closed loops in a **simply connected** domain (no holes or singularities enclosed).
- **Work, circulation, and flux:** Vector line integral $\int_C\mathbf{F}\cdot d\mathbf{r}$ gives work (open path) or circulation $\oint_C\mathbf{F}\cdot d\mathbf{r}$ (closed loop); surface integral $\Phi=\iint_S\mathbf{F}\cdot d\mathbf{S}$ gives net flux crossing $S$ along $\hat{\mathbf{n}}$.

![[vc-01-helix-tnb-frame.webp|420]]
*Frenet-Serret frame $\mathbf{T},\mathbf{N},\mathbf{B}$ at $P(0,3,2\pi)$ on the circular helix $\mathbf{r}(t)=\langle 3\cos t,3\sin t,4t\rangle$. Reading pack, Sec. 1.2.*

![[vc-02-grad-div-curl-fields.webp|420]]
*2D del operators: gradient normal to $f=x^2+2y^2$ contours, radial source ($\nabla\cdot\mathbf{F}=2$), and solid-body vortex ($\nabla\times\mathbf{F}=2\mathbf{k}$). Reading pack, Sec. 2.4.*

## 2. Formulas

### Space curves and 3D kinematics

$$v=|\mathbf{r}'(t)|,\quad s=\int_a^b|\mathbf{r}'(t)|,dt,\quad \mathbf{T}=\frac{\mathbf{r}'}{|\mathbf{r}'|},\quad \mathbf{N}=\frac{\mathbf{T}'}{|\mathbf{T}'|},\quad \mathbf{B}=\mathbf{T}\times\mathbf{N}$$

$$\kappa=\frac{|\mathbf{T}'|}{|\mathbf{r}'|}=\frac{|\mathbf{r}'\times\mathbf{r}''|}{|\mathbf{r}'|^3},\quad \rho_c=\frac{1}{\kappa},\quad \tau=\frac{(\mathbf{r}'\times\mathbf{r}'')\cdot\mathbf{r}'''}{|\mathbf{r}'\times\mathbf{r}''|^2}$$

$$a_T=\frac{dv}{dt}=\frac{\mathbf{v}\cdot\mathbf{a}}{|\mathbf{v}|},\quad a_N=\kappa v^2=\frac{v^2}{\rho_c}=\frac{|\mathbf{v}\times\mathbf{a}|}{|\mathbf{v}|}=\sqrt{|\mathbf{a}|^2-a_T^2},\quad a_B=0$$

Units: $s,\rho_c$ ($\text{m}$), $v$ ($\text{m/s}$), $\kappa,\tau$ ($\text{m}^{-1}$), $a_T,a_N$ ($\text{m/s}^2$).

### Del operators and identities (Cartesian)

$$\nabla f=\langle f_x,f_y,f_z\rangle,\quad D_{\hat{\mathbf{u}}}f=\nabla f\cdot\hat{\mathbf{u}};(|\hat{\mathbf{u}}|=1),\quad \hat{\mathbf{n}}=\pm\frac{\nabla f}{|\nabla f|}$$

$$\nabla\cdot\mathbf{F}=P_x+Q_y+R_z,\quad \nabla\times\mathbf{F}=\langle R_y-Q_z,;P_z-R_x,;Q_x-P_y\rangle,\quad \nabla^2 f=f_{xx}+f_{yy}+f_{zz}$$

Identities (smooth fields): $\nabla\times(\nabla f)=\mathbf{0}$, $\nabla\cdot(\nabla\times\mathbf{F})=0$, $\nabla\times(\nabla\times\mathbf{F})=\nabla(\nabla\cdot\mathbf{F})-\nabla^2\mathbf{F}$, Fourier's Law $\mathbf{q}''=-k\nabla T$.

### Curvilinear operators (Math convention: $\phi$ polar from $+z$, $\theta$ azimuth)

| Operator | Cylindrical $(r,\theta,z)$ | Spherical $(\rho,\phi,\theta)$ |
| :---- | :---- | :---- |
| $\nabla f$ | $f_r\hat{\mathbf{e}}_r+\frac{1}{r}f_\theta\hat{\mathbf{e}}_\theta+f_z\hat{\mathbf{e}}_z$ | $f_\rho\hat{\mathbf{e}}_\rho+\frac{1}{\rho}f_\phi\hat{\mathbf{e}}_\phi+\frac{1}{\rho\sin\phi}f_\theta\hat{\mathbf{e}}_\theta$ |
| $\nabla\cdot\mathbf{F}$ | $\frac{1}{r}\partial_r(rF_r)+\frac{1}{r}\partial_\theta F_\theta+\partial_z F_z$ | $\frac{1}{\rho^2}\partial_\rho(\rho^2 F_\rho)+\frac{1}{\rho\sin\phi}\partial_\phi(\sin\phi,F_\phi)+\frac{1}{\rho\sin\phi}\partial_\theta F_\theta$ |
| $\nabla^2 f$ | $\frac{1}{r}\partial_r(rf_r)+\frac{1}{r^2}f_{\theta\theta}+f_{zz}$ | $\frac{1}{\rho^2}\partial_\rho(\rho^2 f_\rho)+\frac{1}{\rho^2\sin\phi}\partial_\phi(\sin\phi,f_\phi)+\frac{1}{\rho^2\sin^2\phi}f_{\theta\theta}$ |

### Line integrals, surface integrals, and the three integral theorems

$$\int_C f,ds=\int_a^b f(\mathbf{r}(t))|\mathbf{r}'(t)|,dt,\quad \int_C\mathbf{F}\cdot d\mathbf{r}=\int_a^b\mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t),dt,\quad \int_C\nabla\phi\cdot d\mathbf{r}=\phi(\mathbf{r}(b))-\phi(\mathbf{r}(a))$$

$$\iint_S f,dS=\iint_D f|\mathbf{r}_u\times\mathbf{r}_v|,du,dv,\quad \iint_S\mathbf{F}\cdot d\mathbf{S}=\iint_D\mathbf{F}\cdot(\mathbf{r}_u\times\mathbf{r}_v),du,dv$$

Explicit graph $z=g(x,y)$ (upward $\hat{\mathbf{n}}$; negate for downward): $dS=\sqrt{1+g_x^2+g_y^2},dA$, $\iint_S\mathbf{F}\cdot d\mathbf{S}=\iint_D(-Pg_x-Qg_y+R),dA$.

$$\text{Green (2D CCW): }\oint_C(P,dx+Q,dy)=\iint_D(Q_x-P_y),dA,\qquad A(D)=\frac{1}{2}\oint_C(x,dy-y,dx)$$

$$\text{Stokes (3D open }S\text{, RH rule): }\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}$$

$$\text{Gauss (3D closed }\partial E\text{, outward): }\oiint_{\partial E}\mathbf{F}\cdot d\mathbf{S}=\iiint_E(\nabla\cdot\mathbf{F}),dV$$

> [!tip] Quick fact
> 

> - Constant $Q_x-P_y=k$ on a 2D CCW loop gives $k\cdot A(D)$; constant $\nabla\cdot\mathbf{F}=c$ on a closed 3D shell gives $c\cdot V(E)$.
> - By Stokes' Theorem, any curved open dome can be replaced by the flat disk closing its boundary rim when computing $\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}$.

![[vc-04-surface-flux-normal.webp|420]]
*Paraboloid cap $z=4-x^2-y^2$ over disk $D:x^2+y^2\le 4$ with outward normal $\hat{\mathbf{n}}$ and radial field $\mathbf{F}=\langle x,y,z\rangle$. Reading pack, Sec. 4.3.*

![[vc-05-integral-theorems-unified.webp|420]]
*Green's Theorem (2D region and CCW loop), Stokes' Theorem (3D open cap and rim), and Gauss's Divergence Theorem (3D solid and closed shell). Reading pack, Sec. 5.1.*

## 3. Worked answers

**1. Circular helix (arc length, TNB, $\kappa$, $\tau$, acceleration)** Given: $\mathbf{r}(t)=\langle 3\cos t,3\sin t,4t\rangle\text{ m}$, $t\in[0,2\pi]\text{ s}$, TNB at $t=\pi/2$. $\mathbf{v}=\mathbf{r}'=\langle -3\sin t,3\cos t,4\rangle\text{ m/s}$ $v=\sqrt{9+16}=\boxed{5\text{ m/s}}$ $s=\int_0^{2\pi}5,dt=\boxed{10\pi\approx 31.42\text{ m}}$ $\mathbf{T}=\langle -\frac{3}{5}\sin t,\frac{3}{5}\cos t,\frac{4}{5}\rangle\implies \mathbf{T}(\pi/2)=\boxed{\langle -3/5,0,4/5\rangle}$ $|\mathbf{T}'|=\frac{3}{5}$, $\mathbf{N}=\langle -\cos t,-\sin t,0\rangle\implies \mathbf{N}(\pi/2)=\boxed{\langle 0,-1,0\rangle}$ $\mathbf{B}(\pi/2)=\mathbf{T}(\pi/2)\times\mathbf{N}(\pi/2)=\boxed{\langle 4/5,0,3/5\rangle}$ $\kappa=|\mathbf{T}'|/v=(3/5)/5=\boxed{0.12\text{ m}^{-1}}$ $\rho_c=1/\kappa=\boxed{25/3\approx 8.333\text{ m}}$ $\mathbf{r}'\times\mathbf{r}''=\langle 12\sin t,-12\cos t,9\rangle$, $|\mathbf{r}'\times\mathbf{r}''|^2=225$ $\tau=(36\sin^2 t+36\cos^2 t)/225=36/225=\boxed{0.16\text{ m}^{-1}}$ $a_T=dv/dt=\boxed{0\text{ m/s}^2}$ $a_N=\kappa v^2=(0.12\text{ m}^{-1})(5\text{ m/s})^2=\boxed{3\text{ m/s}^2}$

**2. Gradient, directional derivative, Laplacian, divergence, curl, and radial pipe** Given: $f=x^2yz+3yz^2$, $\mathbf{v}=\langle 2,-1,2\rangle$, $\mathbf{F}=\langle xy^2,2x^2yz,-3yz^2\rangle$ at $P(1,2,-1)$; $T(r)=100-40\ln(r/0.02)$. $\nabla f=\langle 2xyz,x^2z+3z^2,x^2y+6yz\rangle$ $\nabla f(P)=\boxed{\langle -4,2,-10\rangle}$ $|\nabla f(P)|=\sqrt{16+4+100}=\boxed{2\sqrt{30}\approx 10.95}$ $\hat{\mathbf{u}}=\mathbf{v}/3=\frac{1}{3}\langle 2,-1,2\rangle$ $D_{\hat{\mathbf{u}}}f(P)=(-8-2-20)/3=\boxed{-10}$ $\nabla^2 f=2yz+6y\implies \nabla^2 f(P)=-4+12=\boxed{8}$ $\nabla\cdot\mathbf{F}=y^2+2x^2z-6yz\implies \nabla\cdot\mathbf{F}(P)=4-2+12=\boxed{14}$ $\nabla\times\mathbf{F}=\langle -3z^2-2x^2y,0,4xyz-2xy\rangle\implies \nabla\times\mathbf{F}(P)=\boxed{\langle -7,0,-12\rangle}$ $\nabla^2 T=\frac{1}{r}\frac{d}{dr}(r\cdot(-40/r))=\frac{1}{r}\frac{d}{dr}(-40)=\boxed{0}$

**3. 3D conservative field, potential $\phi$, and work** Given: $\mathbf{F}=\langle 2xy+z^3,x^2+2yz,3xz^2+y^2\rangle$ on $\mathbb{R}^3$, from $A(1,0,2)$ to $B(2,1,3)$. $\nabla\times\mathbf{F}=\langle 2y-2y,3z^2-3z^2,2x-2x\rangle=\mathbf{0}$ (conservative) $\phi=\int(2xy+z^3),dx=x^2y+xz^3+g(y,z)$ $\phi_y=x^2+g_y=x^2+2yz\implies g(y,z)=y^2z+h(z)$ $\phi_z=3xz^2+y^2+h'(z)=3xz^2+y^2\implies h(z)=C$ $\phi=\boxed{x^2y+xz^3+y^2z+C}$ $W=\phi(2,1,3)-\phi(1,0,2)=(4+54+3)-(0+8+0)=\boxed{53}$

**4. Path dependence in a non-conservative 2D field** Given: $\mathbf{F}=\langle y^2,2xy+x\rangle$ from $(0,0)$ to $(1,1)$ along $C_1:y=x$ and $C_2:y=x^2$. $Q_x-P_y=(2y+1)-2y=1\neq 0$ (non-conservative) $W_{C_1}=\int_0^1(3t^2+t),dt=[t^3+t^2/2]_0^1=\boxed{3/2=1.500}$ $W_{C_2}=\int_0^1(5t^4+2t^2),dt=[t^5+\frac{2}{3}t^3]_0^1=\boxed{5/3\approx 1.667}$

![[vc-03-line-integral-paths.webp|420]]
*Paths $C_1$ ($y=x$, $W=3/2$) and $C_2$ ($y=x^2$, $W=5/3$) in $\mathbf{F}=\langle y^2,2xy+x\rangle$; $W_{C_2}-W_{C_1}=1/6$ equals the enclosed area. Reading pack, Sec. 3.3.*

**5. Outward flux across an open paraboloid cap** Given: $\mathbf{F}=\langle x,y,z\rangle$ across $z=4-x^2-y^2$ ($z\ge 0$), upward normal. $d\mathbf{S}=\langle 2x,2y,1\rangle,dA$ over $D:x^2+y^2\le 4$ $\mathbf{F}\cdot d\mathbf{S}=(4+x^2+y^2),dA$ $\Phi=\int_0^{2\pi}d\theta\int_0^2(4+r^2)r,dr=2\pi[2r^2+r^4/4]_0^2=2\pi(12)=\boxed{24\pi\approx 75.40}$

**6. Green's Theorem on a semicircle** Given: $\oint_C(y^2,dx+3xy,dy)$ on CCW boundary of $D:x^2+y^2\le 4$, $y\ge 0$. $Q_x-P_y=3y-2y=y$ $\oint_C\mathbf{F}\cdot d\mathbf{r}=\int_0^\pi\int_0^2(r\sin\theta)r,dr,d\theta=[-\cos\theta]_0^\pi[r^3/3]_0^2=2(8/3)=\boxed{16/3\approx 5.333}$

**7. Stokes' Theorem on a tilted ellipse** Given: $\mathbf{F}=\langle -y^2,x,z^2\rangle$, $C$ intersects $y+z=2$ and $x^2+y^2=1$, CCW from above. $\nabla\times\mathbf{F}=\langle 0,0,1+2y\rangle$ Flat cap $z=2-y\implies d\mathbf{S}=\langle 0,1,1\rangle,dA$ over $x^2+y^2\le 1$ $\oint_C\mathbf{F}\cdot d\mathbf{r}=\int_0^{2\pi}\int_0^1(1+2r\sin\theta)r,dr,d\theta=2\pi[r^2/2]_0^1=\boxed{\pi\approx 3.142}$

**8. Gauss's Divergence Theorem on a sphere and a closed cylinder** Given: (a) $\mathbf{F}=\langle x^3,y^3,z^3\rangle$ across sphere $R=2$; (b) $\mathbf{F}=\langle 2x,3y,z^2\rangle$ across closed cylinder $R=3$, $0\le z\le 4$. (a) $\nabla\cdot\mathbf{F}=3\rho^2$ $\Phi_a=(2\pi)(2)\int_0^2 3\rho^4,d\rho=4\pi(96/5)=\boxed{384\pi/5\approx 241.27}$ (b) $\nabla\cdot\mathbf{F}=5+2z$ $\Phi_b=(2\pi)[r^2/2]_0^3[5z+z^2]_0^4=9\pi(36)=\boxed{324\pi\approx 1017.88}$

## 4. Traps

- **Unnormalized direction vector:** Using $\mathbf{v}$ instead of $\hat{\mathbf{u}}=\mathbf{v}/|\mathbf{v}|$ in $D_{\hat{\mathbf{u}}}f$ scales the answer by $|\mathbf{v}|$. Verify $|D_{\hat{\mathbf{u}}}f|\le|\nabla f(P)|$.
- **Plugging in $P$ before differentiating:** Differentiate symbolically first; substituting coordinates beforehand turns expressions into constants and yields zero.
- **Mixing scalar and vector outputs:** Gradient and curl return vectors; divergence, directional derivative, and Laplacian return scalars. $\nabla\times(\nabla\cdot\mathbf{F})$ is invalid.
- **Sign error on $\mathbf{j}$-component of curl:** Determinant expansion gives $-(R_x-P_z)\mathbf{j}=(P_z-R_x)\mathbf{j}$.
- **Ignoring holes in conservative tests:** $\nabla\times\mathbf{F}=\mathbf{0}$ does not guarantee path independence if $\mathbf{F}$ has a singularity inside the loop (e.g., $1/(x^2+y^2)$ at the origin).
- **Clockwise orientation in Green's Theorem:** Green's Theorem assumes counterclockwise traversal; negate the double integral for clockwise loops.
- **Applying Gauss's Theorem to an open surface:** Open caps have no enclosed boundary; integrate directly, or close with a downward cap ($-\mathbf{k}$) and subtract the cap's flux.
- **Keeping the square root in flux:** Scalar $dS=\sqrt{1+g_x^2+g_y^2},dA$ keeps the root; vector $d\mathbf{S}=\langle -g_x,-g_y,1\rangle,dA$ cancels it.
- **Wrong normal sign on $z=g(x,y)$:** $\langle -g_x,-g_y,1\rangle$ points upward ($+z$); negate to $\langle g_x,g_y,-1\rangle$ for downward or inward flux.
- **Math vs. ISO spherical angle swap:** Engineering math uses $(\rho,\phi,\theta)$ with polar angle $\phi$ from $+z$; ISO 80000-2 swaps to $(r,\theta,\phi)$. Check which angle sits inside $\sin(\cdot)$.
- **Dropped Jacobian factors:** Cylindrical integrals carry $r$ ($dA=r,dr,d\theta$, $dV=r,dz,dr,d\theta$); spherical volume carries $\rho^2\sin\phi$.
- **Vorticity vs. angular velocity:** Vorticity is $\nabla\times\mathbf{V}=2\boldsymbol{\Omega}$, twice the fluid particle's angular velocity.
