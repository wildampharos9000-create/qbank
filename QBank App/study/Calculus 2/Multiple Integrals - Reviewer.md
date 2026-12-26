---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Multiple integrals & parametric/polar calculus"
drill: calc2-multiple-integrals
board-subject: MESL
tags:
  - calculus-2
  - multiple-integrals
  - reviewer
---

# Multiple Integrals - Reviewer

> [!abstract] What this lesson asks for
> - Evaluating iterated double and triple integrals over constant limits, including factoring separable products.
> - Setting up Type I ($dy,dx$) and Type II ($dx,dy$) regions and reversing integration order for non-elementary inner integrals.
> - Converting Cartesian integrals and plane areas to polar coordinates with $dA=r,dr,d\theta$ and correct angular periods.
> - Transforming skewed or curved 2D domains with the Jacobian determinant and its reciprocal shortcut.
> - Computing 3D volumes in cylindrical and spherical coordinates under the math convention $(\rho,\phi,\theta)$.
> - Finding volume under $z=f(x,y)$, variable-density mass, center of mass, 2D and 3D moments of inertia, and surface area.

Full treatment, derivations, and every worked step: [[Multiple Integrals]].

## 1. Terms

- **Double integral ($\iint_R f,dA$):** Limit of the double Riemann sum over region $R$; equals signed volume under $z=f(x,y)$ when $f\ge 0$.
- **Iterated integration:** Evaluating one variable at a time from inside out while holding outer variables constant.
- **Fubini's Theorem:** For continuous $f$ on $[a,b]\times[c,d]$, reversing $dy,dx$ and $dx,dy$ gives the same value.
- **Type I region:** Bounded between bottom curve $y=g_1(x)$ and top curve $y=g_2(x)$ over $a\le x\le b$; integrate $dy,dx$.
- **Type II region:** Bounded between left curve $x=h_1(y)$ and right curve $x=h_2(y)$ over $c\le y\le d$; integrate $dx,dy$.
- **Order reversal:** Swapping $dy,dx$ and $dx,dy$ by sketching the region and reslicing perpendicularly.
- **Jacobian determinant:** Determinant of first partial derivatives measuring local area or volume scaling; always inside absolute value bars.
- **Cylindrical coordinates $(r,\theta,z)$:** Polar coordinates extended along $z$; suited to cylinders, paraboloids, and cones about the $z$-axis.
- **Spherical coordinates $(\rho,\phi,\theta)$:** Radius $\rho\ge 0$ from origin, colatitude $\phi\in[0,\pi]$ from $+z$, azimuth $\theta\in[0,2\pi)$ from $+x$. (Physics/ISO swaps $\theta,\phi$.)
- **Lamina:** Thin plate occupying $D$ with surface density $\delta(x,y)$; set $\delta=1$ for geometric centroid and area inertia.
- **Moment of inertia ($I_x,I_y,I_z$):** Second moment weighting mass or area by squared perpendicular distance to the axis.
- **Radius of gyration ($k$):** Equivalent distance from an axis producing the same moment of inertia.

| Coordinate system | Transformation | Differential element |
| :---- | :---- | :---- |
| Rectangular (2D) | $(x,y)$ | $dA=dy,dx$ or $dx,dy$ |
| Polar (2D) | $x=r\cos\theta,; y=r\sin\theta$ | $dA=r,dr,d\theta$ |
| Rectangular (3D) | $(x,y,z)$ | $dV=dz,dy,dx$ (6 orders) |
| Cylindrical (3D) | $x=r\cos\theta,; y=r\sin\theta,; z=z$ | $dV=r,dz,dr,d\theta$ |
| Spherical (3D, math) | $x=\rho\sin\phi\cos\theta,; y=\rho\sin\phi\sin\theta,; z=\rho\cos\phi$ | $dV=\rho^2\sin\phi,d\rho,d\phi,d\theta$ |

## 2. Formulas

**Rectangles, separable products, and general regions** ($A$ in $\text{sq. units}$, $V$ in $\text{cu. units}$): $$\int_a^b\int_c^d g(x)h(y),dy,dx=\left(\int_a^b g(x),dx\right)\left(\int_c^d h(y),dy\right)$$ $$\text{Type I: }\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y),dy,dx,\qquad \text{Type II: }\int_c^d\int_{h_1(y)}^{h_2(y)}f(x,y),dx,dy$$

![[c2-6-01.png|420]]
*Vertical Type I versus horizontal Type II slicing, and triangle $0\le x\le y\le 1$ for order reversal.*

**Polar double integrals and area** ($x^2+y^2=r^2$, $\tan\theta=y/x$): $$\iint_R f(x,y),dA=\int_\alpha^\beta\int_{r_1(\theta)}^{r_2(\theta)}f(r\cos\theta,r\sin\theta),r,dr,d\theta,\qquad A=\frac{1}{2}\int_\alpha^\beta r^2,d\theta$$

- Rose $r=a\cos n\theta$ or $a\sin n\theta$: $n$ petals for odd $n$ (period $\pi$), $2n$ petals for even $n$ (period $2\pi$). Circle through the pole $r=a\sin\theta+b\cos\theta$: period $\pi$.

![[c2-6-02.png|420]]
*Polar area element $dA=r,dr,d\theta$, rose $r=8\cos 2\theta$, and circle $r=2(\sin\theta+\cos\theta)$.*

**2D change of variables and Jacobian** (area scaling is non-negative): $$\iint_R f(x,y),dx,dy=\iint_S f\bigl(x(u,v),y(u,v)\bigr)\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du,dv$$ $$\frac{\partial(x,y)}{\partial(u,v)}=\frac{\partial x}{\partial u}\frac{\partial y}{\partial v}-\frac{\partial x}{\partial v}\frac{\partial y}{\partial u}=\left[\frac{\partial(u,v)}{\partial(x,y)}\right]^{-1}$$

![[c2-6-03.png|420]]
*Rectangle $S$ in the $uv$-plane mapped to curved region $R$ under $u=xy$ and $v=y/x$.*

**Triple integrals and volume** (innermost differential matches innermost limits; $x^2+y^2+z^2=\rho^2$): $$\text{Cylindrical: }\int_\alpha^\beta\int_{r_1(\theta)}^{r_2(\theta)}\int_{u_1(r,\theta)}^{u_2(r,\theta)}f,r,dz,dr,d\theta,\qquad \text{Spherical: }\int_\alpha^\beta\int_{\phi_1}^{\phi_2}\int_{\rho_1}^{\rho_2}f,\rho^2\sin\phi,d\rho,d\phi,d\theta$$

- Cone $z=\sqrt{x^2+y^2}$ is $\phi=\pi/4$; $xy$-plane is $\phi=\pi/2$; sphere centered at origin is $\rho=a$.

![[c2-6-04.png|420]]
*Cylindrical volume element $dV=r,dz,dr,d\theta$ and spherical coordinates $(\rho,\phi,\theta)$.*

**Volume, mass, centroid, inertia, and surface area** ($\delta$ = density; set $\delta=1$ for geometry): $$V=\iint_D\bigl(f_{\text{top}}-f_{\text{bot}}\bigr),dA,\qquad M=\iint_D\delta,dA,\qquad \bar{x}=\frac{1}{M}\iint_D x\delta,dA,\qquad \bar{y}=\frac{1}{M}\iint_D y\delta,dA$$ $$\text{2D inertia: }I_x=\iint_D y^2\delta,dA,\qquad I_y=\iint_D x^2\delta,dA,\qquad I_0=I_x+I_y,\qquad k_x=\sqrt{I_x/M}$$ $$\text{3D inertia: }I_x=\iiint_E(y^2+z^2)\delta,dV,\qquad I_y=\iiint_E(x^2+z^2)\delta,dV,\qquad I_z=\iiint_E(x^2+y^2)\delta,dV$$ $$\text{Surface area of }z=f(x,y):\quad S=\iint_D\sqrt{1+f_x^2+f_y^2},dA$$

![[c2-6-05.png|420]]
*Solid volume under $z=4-x^2/9-y^2/16$ and tangent-plane patch $dS=\sqrt{1+f_x^2+f_y^2},dx,dy$.*

> [!tip] Quick fact Outer limits must always be constants. For constant-limit $f>0$, verify $f_{\min}\cdot\text{Area}\le I\le f_{\max}\cdot\text{Area}$.

## 3. Worked answers

**1. Rectangular double integrals** *(Capote & Mandawe p. 220; DAY 12 Lecture #8, #9, Sample 1)*

- (a) $\int_0^1\int_0^4 x^2,dy,dx=\int_0^1 4x^2,dx=\left[\frac{4}{3}x^3\right]_0^1=\boxed{\frac{4}{3}}$.
- (b) $\int_0^1\int_0^4 x^3,dy,dx=\int_0^1 4x^3,dx=\left[x^4\right]_0^1=\boxed{1}$.
- (c) $\int_0^1\int_0^\pi x\sin y,dy,dx=\left(\int_0^1 x,dx\right)\left(\int_0^\pi\sin y,dy\right)=\frac{1}{2}(2)=\boxed{1}$.
- (d) $\int_0^3\int_0^2(3x+x^2y),dy,dx=\int_0^3(6x+2x^2),dx=27+18=\boxed{45}$.

**2. Order reversal:** $\int_0^1\int_x^1 e^{y^2},dy,dx$

- $0\le x\le y\le 1$: $\int_0^1\int_0^y e^{y^2},dx,dy=\int_0^1 ye^{y^2},dy=\left[\frac{1}{2}e^{y^2}\right]_0^1=\boxed{\frac{e-1}{2}\approx 0.8591}$.

**3. Polar areas** *(DAY 12 Lecture Sample 2–3, #17)*

- (a) $r=8\cos 2\theta$ (8 half-petals on $[0,\pi/4]$): $A=8\int_0^{\pi/4}\int_0^{8\cos 2\theta}r,dr,d\theta=256\int_0^{\pi/4}\frac{1+\cos 4\theta}{2},d\theta=\boxed{32\pi\text{ sq. units}}$.
- (b) $r=2(\sin\theta+\cos\theta)$ (period $\pi$ on $[-\pi/4,3\pi/4]$): $A=2\int_{-\pi/4}^{3\pi/4}(1+\sin 2\theta),d\theta=\boxed{2\pi\text{ sq. units}}$.
- (c) $r^2=16\cos\theta$ ($\cos\theta\ge 0$ on $[-\pi/2,\pi/2]$): $A=2\int_0^{\pi/2}8\cos\theta,d\theta=16[\sin\theta]_0^{\pi/2}=\boxed{16\text{ sq. units}}$.

**4. Cartesian to polar:** $\iint_D e^{-(x^2+y^2)},dA$ on Q1 disk $x^2+y^2\le 4$

- $\int_0^{\pi/2}d\theta\int_0^2 re^{-r^2},dr=\frac{\pi}{2}\left[-\frac{1}{2}e^{-r^2}\right]_0^2=\boxed{\frac{\pi}{4}(1-e^{-4})\approx 0.7710}$.

**5. Jacobian substitutions**

- (a) $\iint_R(x+y),dA$, $u=x-y\in[0,2]$, $v=x+2y\in[0,3]$: $x+y=\frac{u+2v}{3}$, $|J|=\frac{1}{3}$.
- $\frac{1}{9}\int_0^3\int_0^2(u+2v),du,dv=\frac{1}{9}\int_0^3(2+4v),dv=\frac{24}{9}=\boxed{\frac{8}{3}}$.
- (b) $\iint_R xy,dA$ in Q1, $u=xy\in[1,4]$, $v=y/x\in[1,4]$: $|J|=\left|\frac{\partial(u,v)}{\partial(x,y)}\right|^{-1}=\frac{1}{2v}$.
- $\frac{1}{2}\left(\int_1^4 u,du\right)\left(\int_1^4\frac{1}{v},dv\right)=\frac{1}{2}\left(\frac{15}{2}\right)\ln 4=\boxed{\frac{15}{4}\ln 4\approx 5.1986}$.

**6. Rectangular triple integrals** *(Capote & Mandawe p. 220; DAY 12 Lecture Sample 2)*

- (a) $\int_0^1\int_0^2\int_0^3 xyz,dz,dy,dx=\left(\frac{1}{2}\right)(2)\left(\frac{9}{2}\right)=\boxed{\frac{9}{2}}$.[^1]
- (b) $\int_{-1}^2\int_0^3\int_0^1 xyz^2,dx,dz,dy=\left(\frac{3}{2}\right)(9)\left(\frac{1}{2}\right)=\boxed{\frac{27}{4}}$.
- (c) First-octant tetrahedron $2x+3y+z=6$: $V=\frac{1}{6}(3)(2)(6)=\boxed{6\text{ cu. units}}$.

**7. Cylindrical and spherical volumes**

- (a) Below $z=4$, above $z=x^2+y^2$ ($r\le 2$): $V=2\pi\int_0^2 r(4-r^2),dr=2\pi(8-4)=\boxed{8\pi\approx 25.1327\text{ cu. units}}$.
- (b) Inside $\rho=4$, above cone $\phi=\pi/4$: $V=2\pi\left(1-\frac{\sqrt{2}}{2}\right)\left(\frac{64}{3}\right)=\boxed{\frac{64\pi}{3}(2-\sqrt{2})\approx 39.2598\text{ cu. units}}$.

**8. Volume, centroid, and moments of inertia** *(DAY 12 Lecture #19; DAY 13 Lecture #19–#20)*

- (a) Under $z=4-\frac{x^2}{9}-\frac{y^2}{16}$ on $[0,3]\times[0,2]$: $\int_0^3\left(\frac{47}{6}-\frac{2}{9}x^2\right)dx=\frac{47}{2}-2=\boxed{21.5\text{ cu. units}}$.
- (b) Centroid of $y=4-x^2$ in Q1: $A=\frac{16}{3}$, $M_y=4$, $M_x=\frac{128}{15}\implies\boxed{\left(\frac{3}{4},\frac{8}{5}\right)}$.
- (c) $I_x$ of $y=x^2/4$, $x=-4$, $y=0$: $\int_{-4}^0\frac{1}{3}(x^2/4)^3,dx=\frac{4^7}{1344}=\boxed{\frac{256}{21}\approx 12.1905}$.
- (d) $I_y$ of $y^2=8x$, $x=2$ in Q1: $\frac{1}{3}\int_0^4\left(8-\frac{y^6}{512}\right)dy=\frac{1}{3}\left(32-\frac{32}{7}\right)=\boxed{\frac{64}{7}\approx 9.1429}$.
- (e) Semicircle $r\le a$, $0\le\theta\le\pi$, $\delta=kr$: $M=\frac{1}{3}k\pi a^3$, $M_x=\frac{1}{2}ka^4$, $\bar{x}=0$, $\bar{y}=\boxed{\frac{3a}{2\pi}}$.

**9. Surface area of $z=f(x,y)$**

- (a) Plane $2x+2y+z=6$ in Q1: $f_x=f_y=-2$, $S=3\cdot\frac{1}{2}(3)(3)=\boxed{13.5\text{ sq. units}}$.
- (b) Paraboloid $z=x^2+y^2$ below $z=4$ ($r\le 2$): $S=2\pi\int_0^2 r\sqrt{1+4r^2},dr=\frac{\pi}{6}(17\sqrt{17}-1)\approx\boxed{36.1769\text{ sq. units}}$.

## 4. Traps

- **Swapping limits without reslicing:** Reversing $\int_0^1\int_x^1 f,dy,dx$ to $\int_x^1\int_0^1 f,dx,dy$ leaves a variable outside. Sketch first.
- **Dropping $r$ in polar $dA$:** Replacing $dx,dy$ with $dr,d\theta$ misses the factor $r$.
- **Integrating period-$\pi$ polar curves over $[0,2\pi]$:** $r=2(\sin\theta+\cos\theta)$ and odd-petal roses close in $\pi$; using $[0,2\pi]$ doubles area.
- **One-loop vs. two-loop $r^2$ curves:** $r^2=16\cos\theta$ holds on $[-\pi/2,\pi/2]$ (one loop, $A=16$), unlike $r^2=2a^2\cos 2\theta$.
- **Treating $\frac{1}{2}\int_0^{\pi/2}r^2,d\theta$ as universal:** Capote & Mandawe (p. 209) state that for one Q1 sector; general areas use $[\alpha,\beta]$.
- **Inverting the Jacobian wrong or dropping $|\cdot|$:** Use $\left|\frac{\partial(x,y)}{\partial(u,v)}\right|=\left|\frac{\partial(u,v)}{\partial(x,y)}\right|^{-1}$, always positive.
- **Mispairing triple-integral differentials and limits:** Match inside-out ($dx,dz,dy$ pairs innermost limits with $x$, middle with $z$, outer with $y$).
- **Dropping $\sin\phi$ in spherical $dV$:** Always write $\rho^2\sin\phi,d\rho,d\phi,d\theta$.
- **Mixing math and physics spherical angles:** Calculus uses $\phi\in[0,\pi]$ from $+z$; physics/ISO uses $\theta$.
- **Swapping $x$ and $y$ in $M_x,M_y$ and $I_x,I_y$:** Distance to the $x$-axis is $y$ ($M_x=\iint y\delta,dA$, $I_x=\iint y^2\delta,dA$).
- **Using 2D $y^2$ inertia for a 3D solid:** 3D solids need $I_x=\iiint(y^2+z^2)\delta,dV$.[^2]
- **Dropping the $1$ in surface area:** Without $1$ in $\sqrt{1+f_x^2+f_y^2}$, a flat plate yields zero area.

[^1]: Capote & Mandawe (p. 220) misprint the middle upper limit as $1$ on line 2 before reverting to $2$ on line 3; $\frac{9}{2}$ is correct.

[^2]: Capote & Mandawe (p. 217) write $I_x=\int_0^a y_c^2,dV$ by analogy with plane strips; a 3D solid requires $(y^2+z^2),dV$.
