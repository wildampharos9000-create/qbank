---
type: reviewer
area: Mathematics
subject: General Mathematics
topic: "Analytic geometry"
drill: gmath-conic-sections-and-general-second
board-subject: MESL
tags:
  - general-mathematics
  - analytic-geometry
  - conic-sections
  - reviewer
---

# Conic Sections and General Second-Degree Curves - Reviewer

> [!abstract] What this lesson asks for
> - Classify $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ with $B^2 - 4AC$ and check degeneracy via $\Delta$.
> - Read $e$, $p$, and $\text{LR}$ from polar conic form $r = ep/(1 \pm e\cos\theta)$.
> - Compute shortest/farthest distances and tangent length from an exterior point to a circle.
> - Solve parabolic focal chords, bounded areas, arches, suspension cables, and reflectors.
> - Solve elliptical orbits, directrix separation, shifted hyperbolas, and conjugate pairs.
> - Eliminate the $xy$-term with rotation invariants and write slope-based tangent lines.

Full treatment, derivations, and worked steps: [[Conic Sections and General Second-Degree Curves]].

## 1. Terms

- **Focus ($F$) and directrix ($D$):** Fixed point and fixed line defining every conic by $PF = e \cdot PD$.
- **Eccentricity ($e$):** Ratio $PF/PD$; $e=0$ circle, $0<e<1$ ellipse, $e=1$ parabola, $e>1$ hyperbola.
- **Degenerate conic:** Apex-plane locus ($\Delta=0$): single point, two intersecting or parallel lines, repeated line, or empty set.
- **Power of a point:** $x_1^2+y_1^2+Dx_1+Ey_1+F$ for a normalized circle ($A=C=1$); positive is outside, zero on, negative inside.
- **Orthogonal circles:** Circles intersecting at $90^\circ$ ($d^2 = r_1^2 + r_2^2$).
- **Radical axis:** Line $C_1-C_2=0$ of equal tangent lengths to two normalized circles; perpendicular to the line of centers.
- **Focal chord:** Chord through a parabola's focus split into segments $r_1, r_2$ with harmonic mean $2a$.
- **Apogee / perigee:** Farthest ($r_{\max}=a+c$) and closest ($r_{\min}=a-c$) orbital distances from Earth at one focus.
- **Transverse / conjugate axes:** Hyperbola axes through the vertices ($2a$, positive term) and perpendicular ($2b$).
- **Conjugate hyperbolas:** Pair with swapped transverse and conjugate axes; shared center and asymptotes.
- **Equilateral hyperbola:** Hyperbola with $a=b$, perpendicular asymptotes (slopes $\pm 1$), and $e=\sqrt{2}$.
- **Rotation invariants:** $I_1 = A+C$ and $I_2 = B^2-4AC$, unchanged by any axis rotation.

![[conics-01-cone-eccentricity-classification.webp|420]]
*Cone-cutting planes and focus-directrix family for $F(0,0)$, $x=p$. Mandawe & Capote, pp. 113–114.*

## 2. Formulas

### Classification and polar form

$$e=\frac{\cos\beta}{\cos\alpha},\qquad r=\frac{ep}{1\pm e\cos\theta};\text{ or };\frac{ep}{1\pm e\sin\theta},\qquad \text{LR}=2ep$$ where $\alpha$ is cone half-angle, $\beta$ is plane-to-axis angle, $p$ is focus-to-directrix distance. $$I_2=B^2-4AC,\qquad \Delta=\begin{vmatrix}A & B/2 & D/2\ B/2 & C & E/2\ D/2 & E/2 & F\end{vmatrix}$$ $I_2<0$: ellipse (circle if $A=C, B=0$); $I_2=0$: parabola; $I_2>0$: hyperbola. $\Delta=0$: degenerate.

### Circles

Normalized $x^2+y^2+Dx+Ey+F=0$: center $C(-D/2,-E/2)$, $r=\sqrt{h^2+k^2-F}$. $$d_{\min}=d-r,\qquad d_{\max}=d+r,\qquad L_t=\sqrt{d^2-r^2}=\sqrt{x_1^2+y_1^2+Dx_1+Ey_1+F}$$ (If $d<r$, $d_{\min}=r-d$.) Orthogonal: $d^2=r_1^2+r_2^2$ or $D_1D_2+E_1E_2=2(F_1+F_2)$. Radical axis: $(D_1-D_2)x+(E_1-E_2)y+(F_1-F_2)=0$.

![[conics-02-circle-tangent-distance.webp|420]]
*Exterior point $P_1(12,2)$ showing $d_{\min}$, $d_{\max}$, and $L_t$. Day 9 Lecture No. 4.*

### Parabolas and structural geometry

Standard forms $(x-h)^2=4a(y-k)$ and $(y-k)^2=4a(x-h)$; $\text{LR}=|4a|$ ($a$ is also written $p$). For $y=Ax^2+Bx+C$: axis $x=-B/(2A)$, $\text{LR}=1/|A|$. $$\text{HM}=\frac{2r_1r_2}{r_1+r_2}=2a=\frac{\text{LR}}{2},\qquad A_{\text{seg}}=\frac{2}{3}bh,\qquad A_{\text{LR}}=\frac{8}{3}a^2$$ $$\frac{y-y_0}{H-y_0}=\left(\frac{x}{L/2}\right)^2,\qquad x_{\text{depth}}=\frac{D^2}{16a}$$ where $L$ is full span, $y_0$ vertex height, $H$ end height, and $D$ reflector rim diameter.

![[conics-03-parabola-arch-cable.webp|420]]
*Parabolic arch clearance (left) and focal chord / reflection geometry (right). Day 9 Lecture Nos. 24–25.*

### Ellipses and hyperbolas

Parametric ellipse: $x=h+a\cos t$, $y=k+b\sin t$. Directrix offset: $d=a/e=a^2/c$ (separation $2d=2a/e$).

- Ellipse ($0<e<1$): $c=\sqrt{a^2-b^2}$, $b=a\sqrt{1-e^2}$, $A=\pi ab=\pi M/\sqrt{AC}$.
- Orbits: $r_{\max}=R_E+h_{\text{apogee}}$, $r_{\min}=R_E+h_{\text{perigee}}$, $e=(r_{\max}-r_{\min})/(r_{\max}+r_{\min})$.
- Hyperbola ($e>1$): $c=\sqrt{a^2+b^2}$, $\text{LR}=2b^2/a$. Horizontal: asymptotes $y-k=\pm(b/a)(x-h)$, directrices $x=h\pm d$. Vertical: asymptotes $y-k=\pm(a/b)(x-h)$, directrices $y=k\pm d$.
- Conjugate pair: $e_1^{-2}+e_2^{-2}=1$. Equilateral: $a=b\implies e=\sqrt{2}$.

![[conics-04-central-conics-orbit-asymptotes.webp|420]]
*Satellite orbit around Earth at one focus (left) and vertical hyperbola (right). Day 9 Lecture No. 15; Take-Home Nos. 25, 52, 84.*

### Rotation invariants and slope tangency

CCW angle $\theta\in(0^\circ,90^\circ)$ eliminates $B'x'y'$: $$\cot 2\theta=\frac{A-C}{B};(\theta=45^\circ\text{ if }A=C),\quad \cos\theta=\sqrt{\frac{1+\cos 2\theta}{2}},\quad \sin\theta=\sqrt{\frac{1-\cos 2\theta}{2}}$$ Solve $\lambda^2-(A+C)\lambda+(AC-B^2/4)=0$ for $A',C'$; assign $A'-C'=B/\sin 2\theta$ (same sign as $B$).

| Centered conic | Tangent line (slope $m$) |
| :---- | :---- |
| $x^2+y^2=r^2$ | $y=mx\pm r\sqrt{1+m^2}$ |
| $y^2=4ax$ / $x^2=4ay$ | $y=mx+a/m$ / $y=mx-am^2$ |
| $x^2/a^2\pm y^2/b^2=1$ | $y=mx\pm\sqrt{a^2m^2\pm b^2}$ |

![[conics-05-rotated-conic-principal-axes.webp|420]]
*Rotated ellipse ($45^\circ$) and hyperbola ($36.87^\circ$) aligned with principal axes $(x',y')$.*

## 3. Worked answers

**1. Classification and point circle.**

- $x^2-4xy+3y+5=0$: $I_2=(-4)^2-4(1)(0)=16>0$, $\Delta=-22.25\neq 0 \implies \boxed{\text{Hyperbola}}$.
- $x^2+y^2+4x-2y-k=0$: $(x+2)^2+(y-1)^2=k+5=0 \implies \boxed{k=-5}$.

**2. Polar conic.** $r=4/(2+\cos\theta)=2/(1+0.5\cos\theta)$.

- $e=0.5$, $ep=2\implies p=4\text{ units}$.
- $3x^2+8x+4y^2=16\implies (x+4/3)^2/(64/9)+y^2/(16/3)=1$.
- $\boxed{\text{Ellipse, }e=0.5,;p=4,;a=8/3,;b=4/\sqrt{3}}$.

**3. Circle exterior point.** $P_1(12,2)$, $x^2+y^2+6x-16y+24=0$.

- $(x+3)^2+(y-8)^2=49\implies C(-3,8),;r=7\text{ units}$.
- $d=\sqrt{15^2+(-6)^2}=\sqrt{261}\approx 16.1555\text{ units}$.
- $d_{\min}=16.1555-7=\boxed{9.155\text{ units}}$, $d_{\max}=16.1555+7=\boxed{23.155\text{ units}}$.
- $L_t=\sqrt{261-49}=\sqrt{212}\approx\boxed{14.560\text{ units}}$.

**4. Parabola geometry.**

- Arch ($L=24\text{ m}$, $H=20\text{ m}$, tank $D=16\text{ m}$, top $10\text{ m}$): $4a=12^2/20=7.2\text{ m}$.
- At $x=8\text{ m}$: $y=20-8^2/7.2=11.111\text{ m}$; clearance $=11.111-10=\boxed{1.11\text{ m}}$.
- Cable ($L=300\text{ ft}$, $H=60\text{ ft}$, $y_0=20\text{ ft}$, $x=50\text{ ft}$): $y=20+40(50/150)^2=\boxed{24.44\text{ ft}}$.
- Reflector ($a=18\text{ mm}$, $D=300\text{ mm}$): $x=300^2/(16\times 18)=\boxed{312.5\text{ mm}}$.
- Area of $y^2=8x$ to LR ($a=2\text{ units}$): $A_{\text{LR}}=\frac{8}{3}(2)^2=\boxed{32/3\text{ sq. units}}$.

**5. Elliptical orbits and directrices.**

- $e=0.6,;b=12{,}000\text{ mi}$: $a=12{,}000/0.8=15{,}000\text{ mi}$, $c=9{,}000\text{ mi}$, $r_{\max}=15{,}000+9{,}000=\boxed{24{,}000\text{ mi}}$.
- $h_{\text{ap}}=2{,}450\text{ mi}$, $h_{\text{per}}=410\text{ mi}$, $R_E=4{,}000\text{ mi}$: $r_{\max}=6{,}450\text{ mi}$, $r_{\min}=4{,}410\text{ mi}$.
- $e=(6{,}450-4{,}410)/(6{,}450+4{,}410)=\boxed{0.188}$.
- $e=1/3,;2c=4\text{ units}$: $c=2$, $a=6$, $2d=2(6)/(1/3)=\boxed{36\text{ units}}$.

**6. Vertical hyperbola and LR.**

- $16y^2-9x^2+36x+96y-36=0\implies (y+3)^2/9-(x-2)^2/16=1$.
- $C(2,-3)$, $a=3$, $b=4$, $c=5$, $e=5/3$, $d=3/(5/3)=1.8\text{ units}$.
- Lower directrix $y=-3-1.8=-4.8$ (distance $\boxed{24/5\text{ units}}$ from origin).
- $9x^2-4y^2+90x+189=0\implies (x+5)^2/4-y^2/9=1\implies \text{LR}=2(9)/2=\boxed{9\text{ units}}$.

**7. Rotation via invariants.** $11x^2+24xy+4y^2-20=0$.

- $\cot 2\theta=(11-4)/24=7/24\implies \cos 2\theta=7/25,;\sin 2\theta=24/25$.
- $\cos\theta=4/5,;\sin\theta=3/5\implies \theta=\boxed{36.87^\circ}$.
- $\lambda^2-15\lambda-100=0\implies \lambda=20,-5$; $B>0\implies A'=20, C'=-5$.
- $20(x')^2-5(y')^2=20\implies \boxed{(x')^2-(y')^2/4=1}$.

**8. Slope tangency.**

- $y=4x+3$ tangent to $y=x^2+k$: $x^2-4x+(k-3)=0$, $\Delta=16-4(k-3)=0\implies\boxed{k=7}$ at $\boxed{(2,11)}$.
- $m=1$ tangent to $x^2/16+y^2/9=1$: $b_0=\pm\sqrt{16(1)+9}=\pm 5\implies\boxed{y=x\pm 5}$.

## 4. Traps

- **Missing $y^2$ with an $xy$-term:** $B^2-4AC=B^2>0$ makes $x^2-4xy+3y+5=0$ a hyperbola, not a parabola.
- **Non-standard parabola:** In $y=4px^2$, isolate $x^2=y/(4p)$ first; $\text{LR}=1/|4p|$, not $4p$.
- **Unnormalized circle:** Divide by $A$ so $A=C=1$ before evaluating $L_t$; otherwise $L_t$ scales by $\sqrt{A}$.
- **Full span vs. half-span:** Use $x=L/2$ or $x=D/2$ in parabolic arch and reflector equations.
- **Surface altitude in orbits:** Always add $R_E$ to apogee/perigee altitudes. (Day 9 Take-Home No. 95 prints `400 miles` instead of `4,000 miles`; use $4{,}000\text{ mi}$.)
- **Ellipse $e\ge 1$:** Always $0<e<1$; larger values mean a hyperbola formula slipped in.
- **Negative $M$ in a hyperbola:** Check the sign of the right-hand side after completing the square before picking the transverse axis.
- **Hyperbola asymptotes:** Horizontal uses $\pm b/a$; vertical uses $\pm a/b$.
- **Ellipse area shortcut:** $\pi\sqrt{AC}$ only holds when $M=AC$; always use $\pi ab=\pi M/\sqrt{AC}$.
- **Sign of $\cos 2\theta$:** If $\cot 2\theta<0$, then $2\theta\in(90^\circ,180^\circ)$, so $\cos 2\theta<0$.
- **Ordering $A',C'$:** Assign $A'>C'$ when $B>0$ and $A'<C'$ when $B<0$.
- **Skipping degeneracy:** $4x^2-256=0$ has $B^2-4AC=0$ but plots as two parallel lines ($x=\pm 8$).
