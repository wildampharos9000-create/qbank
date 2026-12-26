---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-force-vectors-and-particle
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - force-vectors
  - particle-equilibrium
  - mesl
  - reviewer
---

# Force Vectors and Particle Equilibrium - Reviewer

> [!abstract] What this lesson asks for
> - Convert between SI, FPS, English Engineering (`lbm` and $g_c$), and Philippine board `kgf` units; resolve weight on an inclined plane.
> - Find 2D concurrent force resultants via parallelogram law, triangle rule, slope triangles, or rectangular components.
> - Express 3D forces using direction cosines or head-minus-tail position vectors; compute dot products, angles, projections, and scalar triple products.
> - Draw particle FBDs with springs ($F=ks$), frictionless pulleys, and smooth surfaces; solve 2D and 3D particle equilibrium.

Full treatment, derivations and every worked step: [[Force Vectors and Particle Equilibrium]].

## 1. Terms

- **Statics**: Rigid-body mechanics for bodies at rest or moving at constant velocity (zero acceleration).
- **Particle**: A body whose mass is kept while size and shape are neglected because all forces pass through one point.
- **Rigid body**: Particles that remain at fixed distances from each other under load.
- **Concentrated force**: A load idealized at a single point when the contact area is small compared with the body.
- **Concurrent, coplanar, collinear**: Lines of action meet at one point (concurrent), lie in one plane (coplanar), or share one line (collinear).
- **Scalar and vector**: Scalars have magnitude only (mass, time, speed); vectors need magnitude, line of action, and sense (force, position, moment).
- **Direction cosines**: Cosines of angles $\alpha,\beta,\gamma\in[0^\circ,180^\circ]$ from $+x,+y,+z$ to the vector tail; they equal the components of $\mathbf{u}_A$.
- **Position vector ($\mathbf{r}_{AB}$)**: Vector from tail $A$ to head $B$ found by head-minus-tail coordinate subtraction.
- **Free-body diagram (FBD)**: Isolated sketch of a particle showing every active force (weight, loads) and reactive force (tension, spring force, normal).
- **Idealized elements**: Springs exert $F=ks$ from deformation $s$; continuous cables over frictionless pulleys carry constant tension only; smooth surfaces exert a perpendicular normal force with zero friction.

## 2. Formulas

### Units, Weight, and Newton's Laws

$$\mathbf{F}=m\mathbf{a},\qquad W=mg\ (\text{SI, FPS}),\qquad W=\frac{mg}{g_c}\ (\text{English Eng.})$$

- Constants: $g=9.81\ \text{m/s}^2=32.2\ \text{ft/s}^2$, $g_c=32.174\ \text{lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$.
- Conversions: $1\ \text{lb}=4.448\ \text{N}$, $1\ \text{slug}=14.59\ \text{kg}=32.174\ \text{lbm}$, $1\ \text{ft}=0.3048\ \text{m}$, $1\ \text{kgf}=9.81\ \text{N}$, $1\ \text{kip}=1000\ \text{lb}$.
- Prefixes: $\text{mm}^2=10^{-6}\ \text{m}^2$, $(1\ \text{ft}/0.3048\ \text{m})^3=35.315\ \text{ft}^3/\text{m}^3$.
- Smooth ramp at angle $\theta$ from horizontal: $F_{\text{down}}=W\sin\theta$.

![[stat-1-01.png|420]]
*Weight resolution on an inclined plane and SI vs. FPS unit conventions. Source pack Fig. 1 (Hibbeler pp. 8-9; Day 19 Lec #10).*

### 2D Force Resultants

$$R=\sqrt{A^2+B^2-2AB\cos c},\qquad \frac{A}{\sin a}=\frac{B}{\sin b}=\frac{C}{\sin c}$$

$$F_{Rx}=\sum F_x,\quad F_{Ry}=\sum F_y,\quad F_R=\sqrt{F_{Rx}^2+F_{Ry}^2},\quad \theta_{\text{ref}}=\tan^{-1}\left|\frac{F_{Ry}}{F_{Rx}}\right|$$

- Slope triangle ($a$ horizontal, $b$ vertical, $c=\sqrt{a^2+b^2}$): $F_x=\pm F(a/c)$, $F_y=\pm F(b/c)$.
- Head-to-tail triangle uses $-2AB\cos c$ ($c$ opposite $R$). Tail-to-tail angle $\theta_{\text{tail}}=180^\circ-c$ uses $+2AB\cos\theta_{\text{tail}}$.
- Units: forces in $\text{N},\text{kN},\text{lbf},\text{kgf}$; angles in degrees.

![[stat-1-02.png|420]]
*Parallelogram law for two forces and five concurrent forces at point A. Source pack Fig. 2 (Hibbeler Ex. 2.1; Day 19 Lec #7).*

### 3D Cartesian Vectors, Position Vectors, and Dot Product

$$\mathbf{A}=A_x\mathbf{i}+A_y\mathbf{j}+A_z\mathbf{k},\qquad A=\sqrt{A_x^2+A_y^2+A_z^2}$$

$$\mathbf{u}_A=\frac{\mathbf{A}}{A}=\cos\alpha,\mathbf{i}+\cos\beta,\mathbf{j}+\cos\gamma,\mathbf{k},\qquad \cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$$

$$\mathbf{r}_{AB}=(x_B-x_A)\mathbf{i}+(y_B-y_A)\mathbf{j}+(z_B-z_A)\mathbf{k},\qquad \mathbf{F}=F\frac{\mathbf{r}_{AB}}{r_{AB}}$$

$$\mathbf{A}\cdot\mathbf{B}=A_xB_x+A_yB_y+A_zB_z=AB\cos\theta$$

$$A_a=\mathbf{A}\cdot\mathbf{u}_a,\qquad \mathbf{A}_a=A_a\mathbf{u}_a,\qquad A_\perp=\sqrt{A^2-A_a^2}$$

- Orthogonal test: $\mathbf{A}\cdot\mathbf{B}=0$ (nonzero vectors) means $\theta=90^\circ$.
- Scalar triple product: $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}=\det[\mathbf{A};\mathbf{B};\mathbf{C}]$.
- Units: $\mathbf{r}_{AB}$ in $\text{m}$ or $\text{ft}$; $\mathbf{u}_A,\mathbf{i},\mathbf{j},\mathbf{k}$ dimensionless.

![[stat-1-03.png|420]]
*3D Cartesian components with direction angles and orthogonal projection onto line a-a. Source pack Fig. 3 (Hibbeler Figs. 2-26, 2-41).*

### Particle Equilibrium and Springs

$$F=ks,\quad s=l-l_0,\qquad \sum F_x=0,\quad \sum F_y=0\ (\text{2D}),\quad \sum F_z=0\ (\text{3D})$$

$$\frac{F_1}{\sin\alpha}=\frac{F_2}{\sin\beta}=\frac{F_3}{\sin\gamma}\quad (\text{Lami's Theorem, 3 concurrent coplanar forces})$$

- Units: $k$ in $\text{N/m}$ or $\text{lb/ft}$; $l,l_0,s$ in $\text{m}$ or $\text{ft}$. Max unknowns: 2 in 2D, 3 in 3D.

![[stat-1-04.png|420]]
*2D particle FBDs: spring-cord ring, boom cable, and smooth spheres in a channel. Source pack Fig. 4 (Hibbeler Ex. 3.4; Day 19 Lec #8, #11).*

![[stat-1-05.png|420]]
*3D cable assembly supporting a 100 kg crate and isolated node A FBD. Source pack Fig. 5 (Hibbeler Ex. 3.8).*

## 3. Worked answers

### 1. Unit Conversion & Ramp Weight (Hibbeler Ex. 1.2; Day 19 Lec #10)

Given: $\rho=52\ \text{slug/ft}^3$; $W=500\ \text{kN}$ on a $25^\circ$ ramp. $$\rho=\left(52\ \frac{\text{slug}}{\text{ft}^3}\right)\left(\frac{14.59\ \text{kg}}{1\ \text{slug}}\right)\left(\frac{1\ \text{ft}}{0.3048\ \text{m}}\right)^3=26,792.5\ \text{kg/m}^3=\boxed{26.8\ \text{Mg/m}^3}$$ $$F_{\text{down}}=(500\ \text{kN})\sin 25^\circ=\boxed{211.3\ \text{kN}}$$

### 2. Parallelogram Law Resultant (Hibbeler Ex. 2.1)

Given: $F_1=100\ \text{N}$ at $15^\circ$ above $+x$; $F_2=150\ \text{N}$ at $10^\circ$ right of $+y$. $$\psi=180^\circ-(90^\circ-15^\circ-10^\circ)=115^\circ$$ $$F_R=\sqrt{(100\ \text{N})^2+(150\ \text{N})^2-2(100\ \text{N})(150\ \text{N})\cos 115^\circ}=\boxed{212.6\ \text{N}}$$ $$\theta=\sin^{-1}!\left(\frac{150\ \text{N}}{212.55\ \text{N}}\sin 115^\circ\right)=39.76^\circ,\quad \phi=39.76^\circ+15^\circ=\boxed{54.8^\circ}$$

### 3. Multi-Force 2D Resultant (Day 19 Lec #7; TH #18)

Given: (a) $30\angle0^\circ, 45\angle30^\circ, 60\angle60^\circ, 75\angle90^\circ, 90\angle120^\circ$ ($\text{N}$); (b) $200\angle20^\circ, 400\angle144^\circ$ ($\text{N}$). $$F_{Rx}=30+45\cos30^\circ+60\cos60^\circ+0+90\cos120^\circ=53.97\ \text{N}$$ $$F_{Ry}=0+45\sin30^\circ+60\sin60^\circ+75+90\sin120^\circ=227.40\ \text{N}$$ $$F_R=\sqrt{53.97^2+227.40^2}=\boxed{233.7\ \text{N}},\quad \theta=\tan^{-1}!\left(\frac{227.40}{53.97}\right)=\boxed{76.6^\circ}$$ $$(\text{b})\ F_{Rx}=-135.67\ \text{N},\ F_{Ry}=303.52\ \text{N},\ F_R=\boxed{332.5\ \text{N}},\ \theta=180^\circ-\tan^{-1}!\left(\frac{303.52}{135.67}\right)=\boxed{114.1^\circ}$$

### 4. 3D Cables, Projection & Triple Product (Hibbeler Ex. 2.12, 2.15a; Day 19 Lec #4)

Given: (a) $F_{AB}=100\ \text{N}$ to $B(4,0,0)\ \text{m}$, $F_{AC}=120\ \text{N}$ to $C(4,2,0)\ \text{m}$ from $A(0,0,4)\ \text{m}$; (b) $\mathbf{F}=300\mathbf{j}\ \text{N}$ onto $B(2,6,3)\ \text{m}$; (c) $\mathbf{A}=(3,2,0),\mathbf{B}=(2,3,1),\mathbf{C}=(5,0,2)$. $$\mathbf{F}_{AB}=100\left(\frac{4\mathbf{i}-4\mathbf{k}}{\sqrt{32}}\right)={70.71\mathbf{i}-70.71\mathbf{k}}\ \text{N},\quad \mathbf{F}_{AC}=120\left(\frac{4\mathbf{i}+2\mathbf{j}-4\mathbf{k}}{6}\right)={80\mathbf{i}+40\mathbf{j}-80\mathbf{k}}\ \text{N}$$ $$\mathbf{F}_R=\boxed{{150.7\mathbf{i}+40.0\mathbf{j}-150.7\mathbf{k}}\ \text{N}},\quad |\mathbf{F}R|=\boxed{216.9\ \text{N}}$$ $$(\text{b})\ F{AB}=(300\ \text{N})\left(\frac{6}{7}\right)=\boxed{257.1\ \text{N}},\quad F_\perp=\sqrt{300^2-257.14^2}=\boxed{154.5\ \text{N}}$$ $$(\text{c})\ \mathbf{A}\times\mathbf{B}=2\mathbf{i}-3\mathbf{j}+5\mathbf{k},\quad (\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}=(2)(5)+(-3)(0)+(5)(2)=\boxed{20}$$

### 5. 2D Equilibrium: Spring, Rope & Spheres (Hibbeler Ex. 3.4; Day 19 Lec #9, #11)

Given: (a) $8\ \text{kg}$ lamp, cord $AC$ at $30^\circ$ above $-x$, horizontal spring $AB$ ($k=300\ \text{N/m}$, $l_0=0.4\ \text{m}$, span $2\ \text{m}$); (b) $100\ \text{lbf}$ on $30\ \text{ft}$ span with $4\ \text{ft}$ sag; (c) two $100\ \text{kN}$ smooth spheres, vertical/$60^\circ$ walls, center line $30^\circ$ above horizontal. $$(\text{a})\ W=8(9.81)=78.48\ \text{N},\quad T_{AC}=\frac{78.48}{\sin30^\circ}=156.96\ \text{N},\quad T_{AB}=156.96\cos30^\circ=135.93\ \text{N}$$ $$s_{AB}=\frac{135.93}{300}=0.4531\ \text{m},\quad l_{AB}=0.4+0.4531=0.8531\ \text{m},\quad l_{AC}=\frac{2-0.8531}{\cos30^\circ}=\boxed{1.32\ \text{m}}$$ $$(\text{b})\ L_{\text{half}}=\sqrt{15^2+4^2}=15.524\ \text{ft},\quad T=\frac{(100\ \text{lbf})(15.524\ \text{ft})}{2(4\ \text{ft})}=\boxed{194.1\ \text{lbf}}$$ $$(\text{c})\ N_{\text{wall}}=R_A,\quad 2R_A\sin30^\circ=100\ \text{kN}\implies R_A=\boxed{100\ \text{kN}}$$

### 6. 3D Particle Equilibrium (Hibbeler Ex. 3.8)

Given: $100\ \text{kg}$ crate at $A(0,0,0)$; $AB$ along $+x$; $AC$ at $\alpha=120^\circ,\beta=135^\circ,\gamma=60^\circ$; $AD$ to $D(-1,2,2)\ \text{m}$. $$W=100(9.81)=981.0\ \text{N},\quad r_{AD}=\sqrt{(-1)^2+2^2+2^2}=3.000\ \text{m}$$ $$\sum F_y=0:\ -0.7071F_C+\frac{2}{3}F_D=0\implies F_D=1.0607F_C$$ $$\sum F_z=0:\ 0.5000F_C+\frac{2}{3}(1.0607F_C)-981.0=0\implies F_C=\boxed{812.7\ \text{N}}$$ $$F_D=1.0607(812.69)=\boxed{862.0\ \text{N}},\quad F_B=0.5000(812.69)+\frac{1}{3}(861.98)=\boxed{693.7\ \text{N}}$$

## 4. Traps

- **Mass (`kg`) vs. force (`kgf`)**: Philippine board reviewers often write forces in `kg`. If options are in `kg`, do not multiply by $9.81$; if in `N` or `kN`, multiply mass by $9.81\ \text{m/s}^2$.
- **`slug` vs. `lbm`**: FPS uses `slug` ($W=32.2m$); English Engineering uses `lbm` ($W=mg/g_c$), with $1\ \text{slug}=32.174\ \text{lbm}$.
- **Angle from vertical or North**: "$15^\circ$ with vertical" or "$35^\circ$ East of North" puts sine on $x$ and cosine on $y$.
- **Quadrant error on `atan`**: $\tan^{-1}(F_{Ry}/F_{Rx})$ returns only $(-90^\circ,+90^\circ)$. Sketch $(F_{Rx},F_{Ry})$ before reporting QII or QIII angles.
- **Law of Cosines sign**: Use $-2AB\cos\psi$ with interior angle $\psi$, or $+2AB\cos\theta_{\text{tail}}$ with the tail-to-tail angle.
- **Projection vs. parallelogram component**: $\mathbf{F}\cdot\mathbf{u}_a$ gives the perpendicular shadow onto line $a$, equal to the parallelogram component only when axes are orthogonal.
- **Spring stretch vs. total length**: $F=ks$ uses only $s=l-l_0$, never total length $l$.
- **Transverse/azimuth vs. direction cosines**: Elevation and horizontal projection angles are not $(\alpha,\beta,\gamma)$; resolve twice in right triangles.
- **Position vector sign flip**: Always compute head minus tail ($\mathbf{r}_{AB}=\mathbf{r}_B-\mathbf{r}_A$).
- **Smooth wall normal angle**: A $60^\circ$ wall from horizontal gives a normal at $90^\circ-60^\circ=30^\circ$ from horizontal.
- **Text vs. figure mismatch**: Day 19 Lec #8 prints `100 kN` in text but `1000 kN` in the figure; options match `1000 kN`.[^1]
- **Printed rounding note**: Day 19 Lec #3 exact angle is $62.19^\circ\approx62.2^\circ$; printed key shows `62.1 deg` from rounded roots.

[^1]: Always compare the printed diagram against the stem when options differ by a factor of 10.
