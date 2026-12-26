---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Analytic geometry"
drill: gmath-analytic-geometry
board-subject: MESL
tags:
  - general-mathematics
  - reviewer
---

# Analytic Geometry - Reviewer

> [!abstract] What this lesson asks for
> - Cartesian distance, segment division, shoelace area, slopes, line forms, point-to-line distance, and acute vs. obtuse angle bisectors.
> - Conic classification via eccentricity $e$ and discriminant $B^2-4AC$.
> - Circles, tangent circles, and parabolas (vertex, focus, directrix, latus rectum).
> - Ellipses and hyperbolas: axes, foci, eccentricity, directrices, asymptotes, area, perimeter, tangents, and diameters.
> - Axis translation and rotation, polar curves, curvature, and 3D lines, planes, spheres, and quadrics.

Full treatment, derivations, and every worked step: [[Analytic Geometry]].

## 1. Terms

- **Locus:** Path traced by $P(x,y)$ obeying a stated geometric condition.
- **Collinear points:** Three points with triangle shoelace area equal to zero.
- **Conic section:** Intersection of a plane with a double right circular cone, or locus with constant focus-to-directrix distance ratio $e$.
- **Eccentricity ($e$):** Classifies conics: circle ($e=0$), ellipse ($0<e<1$), parabola ($e=1$), hyperbola ($e>1$).
- **Latus rectum ($\text{LR}$):** Focal chord perpendicular to the conic axis.
- **Radical axis:** Line from subtracting two normalized ($A=1$) circle equations; common tangent when circles are tangent.
- **Equilateral hyperbola:** Hyperbola with $a=b$ and perpendicular asymptotes.
- **Diameter of a conic:** Locus of midpoints of parallel chords of slope $m$.
- **Curvature ($\kappa$) and radius ($\rho$):** Turn rate per unit arc length and its reciprocal, the osculating circle radius.
- **Direction cosines ($l,m,n$):** Cosines of a 3D line's angles with $+x, +y, +z$ axes; $l^2+m^2+n^2=1$.
- **Quadric surface:** Second-degree 3D surface: sphere, ellipsoid, prolate/oblate spheroid, cylinder, cone, hyperboloid of one sheet (one minus) or two sheets (two minuses), elliptic paraboloid (bowl), or hyperbolic paraboloid (saddle).

![[5-01-ellipse-hyperbola-geometry.png|420]]
*Ellipse ($e<1$, left) and hyperbola ($e>1$, right): center $C$, vertices $V$, foci $F$, directrices $x=\pm a/e$, $\text{LR}=2b^2/a$, asymptotes $y=\pm(b/a)x$.*

![[5-02-rotation-of-axes.png|420]]
*CCW rotation by $\theta$ (left) and $xy=1$ rotated $45^\circ$ CCW into $(x')^2-(y')^2=2$ (right).*

![[5-03-polar-special-curves.png|420]]
*Named curves: lemniscate $r^2=a^2\cos 2\theta$, cardioid $r=a(1+\cos\theta)$ with circle $r=2a\cos\theta$, cycloid, and catenary $y=a\cosh(x/a)$.*

## 2. Formulas

### Plane coordinates and lines

Units: consistent length units for coordinates and distances; degrees or radians for angles.

$$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}, \qquad x=\frac{r_2 x_1+r_1 x_2}{r_1+r_2}=x_1+k(x_2-x_1)$$

$$A_n=\frac{1}{2}\Big|\sum_{i=1}^{n}(x_i y_{i+1}-y_i x_{i+1})\Big| \quad (x_{n+1}=x_1,; y_{n+1}=y_1)$$

- Slope $m=\tan\theta=\frac{y_2-y_1}{x_2-x_1}$; parallel $m_1=m_2$; perpendicular $m_1 m_2=-1$; angle $\tan\phi=\frac{m_2-m_1}{1+m_1 m_2}$.
- Point-to-line: $d=\frac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}$; parallel lines: $d=\frac{|C_1-C_2|}{\sqrt{A^2+B^2}}$.
- Angle bisectors: $\frac{A_1x+B_1y+C_1}{\sqrt{A_1^2+B_1^2}}=\pm\frac{A_2x+B_2y+C_2}{\sqrt{A_2^2+B_2^2}}$. If $A_1A_2+B_1B_2>0$, $(-)$ is acute and $(+)$ is obtuse; if $<0$, signs reverse.

### Conic sections

General form $Ax^2+Bxy+Cy^2+Dx+Ey+F=0$. Discriminant $B^2-4AC$: $<0$ ellipse (circle if $A=C,B=0$), $=0$ parabola, $>0$ hyperbola.

- **Circle:** $(x-h)^2+(y-k)^2=r^2$; $h=\frac{-D}{2A}$, $k=\frac{-E}{2A}$, $r^2=\frac{D^2+E^2-4AF}{4A^2}$. Tangency: $d=r_1+r_2$ (external), $|r_1-r_2|$ (internal).
- **Parabola:** $(y-k)^2=4a(x-h)$ (horizontal) or $(x-h)^2=4a(y-k)$ (vertical); $e=1$, $\text{LR}=|4a|$.
- **Ellipse ($a>b$):** $\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1$; $c=\sqrt{a^2-b^2}$, $e=\frac{c}{a}<1$, $d=\frac{a}{e}=\frac{a^2}{c}$, $\text{LR}=\frac{2b^2}{a}$, $A=\pi ab$, $P\approx 2\pi\sqrt{\frac{a^2+b^2}{2}}$. Orbital form: $e=\frac{r_{\max}-r_{\min}}{r_{\max}+r_{\min}}$.
- **Hyperbola ($a$ under positive term):** $\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1$; $c=\sqrt{a^2+b^2}$, $e=\frac{c}{a}>1$, $d=\frac{a}{e}=\frac{a^2}{c}$, $\text{LR}=\frac{2b^2}{a}$, asymptotes $y-k=\pm\frac{b}{a}(x-h)$ (vertical: $\pm\frac{a}{b}$).
- **Tangent at $(x_1,y_1)$ on conic:** $x^2\to xx_1$, $y^2\to yy_1$, $xy\to\frac{xy_1+yx_1}{2}$, $x\to\frac{x+x_1}{2}$, $y\to\frac{y+y_1}{2}$.
- **Origin diameters:** ellipse $y=\frac{-b^2x}{a^2m}$; hyperbola $y=\frac{b^2x}{a^2m}$; parabola $y^2=4ax\implies y=\frac{2a}{m}$, $x^2=4ay\implies x=2am$.

### Transformations, polar curves, and 3D geometry

- **Translation to $(h,k)$:** $x=x'+h$, $y=y'+k$.
- **CCW rotation by $\theta$:** $x=x'\cos\theta-y'\sin\theta$, $y=x'\sin\theta+y'\cos\theta$; eliminate $xy$ with $\tan 2\theta=\frac{B}{A-C}$ ($\theta=45^\circ$ if $A=C$).
- **Polar:** $x=r\cos\theta$, $y=r\sin\theta$, $r^2=x^2+y^2$, $d=\sqrt{r_1^2+r_2^2-2r_1r_2\cos(\theta_2-\theta_1)}$.
- **Curvature:** $\rho=\frac{[1+(y')^2]^{3/2}}{|y''|}$ (length), $\kappa=\frac{1}{\rho}$ ($\text{length}^{-1}$), $x_c=x-\frac{y'[1+(y')^2]}{y''}$, $y_c=y+\frac{1+(y')^2}{y''}$.
- **Named curves:** lemniscate $r^2=a^2\cos 2\theta$; cardioid $r=a(1\pm\cos\theta)$; rose $r=a\cos n\theta$ ($n$ petals if odd, $2n$ if even); polar circle $r=2a\cos\theta$; cycloid $x=a(t-\sin t), y=a(1-\cos t)$; catenary $y=a\cosh(x/a)$.
- **3D:** $d=\sqrt{\Delta x^2+\Delta y^2+\Delta z^2}$; $\cos\theta=l_1l_2+m_1m_2+n_1n_2$; line $\frac{x-x_1}{L}=\frac{y-y_1}{M}=\frac{z-z_1}{N}$; plane $Ax+By+Cz+D=0$; point-to-plane $d=\frac{|Ax_1+By_1+Cz_1+D|}{\sqrt{A^2+B^2+C^2}}$.
- **Cylindrical / spherical (ISO):** $x=r\cos\theta, y=r\sin\theta, z=z$ / $x=r\sin\theta\cos\phi, y=r\sin\theta\sin\phi, z=r\cos\theta$.

## 3. Worked answers

**1. Acute and obtuse bisectors.** $11x+2y-7=0$ and $x+2y+2=0$. $A_1A_2+B_1B_2=11(1)+2(2)=15>0$ $11x+2y-7=\pm 5(x+2y+2)$ $(-)$ acute: $16x+12y+3=0$ ($\tan\phi=0.5<1$); $(+)$ obtuse: $6x-8y-17=0$ ($\tan\phi=2>1$) $$\boxed{\text{Acute: } 16x+12y+3=0;; \text{Obtuse: } 6x-8y-17=0}$$

**2. Tangent circles.** $x^2+y^2=20$ and $(x-6)^2+(y-3)^2=5$. $d=\sqrt{6^2+3^2}=3\sqrt{5}=2\sqrt{5}+\sqrt{5}=r_1+r_2$ (external) $(x^2+y^2-20)-(x^2+y^2-12x-6y+40)=0\implies 12x+6y-60=0$ $$\boxed{y=-2x+10}$$

**3. Parabola reduction.** $y^2-4y-12x-32=0$. $(y-2)^2=12(x+3)\implies h=-3,; k=2,; a=3$[^1] $F=(0,2)$; directrix $x=-6$; $\text{LR}=4(3)=12\text{ units}$ $$\boxed{V(-3,2),; F(0,2),; x=-6,; \text{LR}=12\text{ units}}$$

**4. Ellipse area (non-shortcut).** $9x^2+18x+25y^2-100y=16$. $9(x+1)^2+25(y-2)^2=16+9+100=125$ $a=\sqrt{125/9}=\frac{5\sqrt{5}}{3},; b=\sqrt{5}$ $A=\pi ab=\pi\left(\frac{5\sqrt{5}}{3}\right)\sqrt{5}$ $$\boxed{A=\frac{25\pi}{3}\approx 26.18\text{ sq. units}}$$

**5. Hyperbola directrix.** $16x^2-9y^2-128x-90y-113=0$. $16(x-4)^2-9(y+5)^2=113+256-225=144\implies\frac{(x-4)^2}{9}-\frac{(y+5)^2}{16}=1$ $a=3,; b=4,; c=5,; e=\frac{5}{3},; d=\frac{3}{5/3}=1.80\text{ units}$ $$\boxed{\text{Right directrix: } x=4+1.80=5.80\text{ units}}$$

**6. Translation and rotation.** (a) Translate $2x^2-4xy+3y^2+16x-18y+27=0$ to $(-3,1)$; (b) rotate $x^2-3y^2=4$ by $60^\circ$ CCW. (a) Linear terms vanish; constant is $2(-3)^2-4(-3)(1)+3(1)^2+16(-3)-18(1)+27=-6$[^2] (b) $x=\frac{x'-\sqrt{3}y'}{2},; y=\frac{\sqrt{3}x'+y'}{2}\implies -2(x')^2-2\sqrt{3}x'y'=4$ $$\boxed{\text{(a) } 2(x')^2-4x'y'+3(y')^2-6=0;; \text{(b) } (x')^2+\sqrt{3}x'y'+2=0}$$

**7. Curvature.** $4x-y^2=0$ at $(1,2)$. $y'=\frac{2}{y}=1;; y''=-\frac{2y'}{y^2}=-\frac{1}{2}$ $\rho=\frac{(1+1^2)^{3/2}}{|-1/2|}=4\sqrt{2}\text{ units};; \kappa=\frac{1}{4\sqrt{2}}\text{ units}^{-1}$ $x_c=1-\frac{1(2)}{-0.5}=5;; y_c=2+\frac{2}{-0.5}=-2$ $$\boxed{\rho\approx 5.66\text{ units},; \kappa\approx 0.177\text{ units}^{-1},; C(5,-2)}$$

**8. 3D sphere and plane.** (a) Origin-centered sphere through $(5,7,10)$; (b) distance from $(2,-1,4)$ to $2x-2y+z-5=0$. (a) $r=\sqrt{5^2+7^2+10^2}=\sqrt{174}$ (b) $d=\frac{|2(2)-2(-1)+1(4)-5|}{\sqrt{2^2+(-2)^2+1^2}}=\frac{5}{3}$ $$\boxed{\text{(a) } r\approx 13.19\text{ units};; \text{(b) } d\approx 1.67\text{ units}}$$

## 4. Traps

1. **Reversed ratio weights:** Use $\frac{r_2x_1+r_1x_2}{r_1+r_2}$, not $\frac{r_1x_1+r_2x_2}{r_1+r_2}$.
2. **Ellipse area shortcut:** $A=\pi\sqrt{AC}$ holds only when $M=AC$; always use $A=\pi ab=\pi M/\sqrt{AC}$.
3. **Hyperbola $a$ vs. $b$:** $a^2$ is under the **positive** squared term and need not exceed $b^2$.
4. **Negative RHS $M<0$:** Dividing a hyperbola by $M<0$ flips the signs and swaps the transverse axis.
5. **Clockwise rotation:** Standard formulas assume CCW $\theta$; use $\theta=-\alpha$ for clockwise rotation by $\alpha$.
6. **Negative magnitudes:** Distance to a line/plane and radius of curvature $\rho$ are always non-negative.
7. **Blindly picking $(+)$ for acute bisector:** Check $A_1A_2+B_1B_2$ and verify $\tan\phi<1$.
8. **Exterior point in tangent rule:** $x^2\to xx_1$ gives a tangent only on the curve; outside gives the chord of contact.
9. **Hanging cable curve:** Uniform self-weight cable is a **catenary** ($y=a\cosh(x/a)$), not a parabola.
10. **Polar circle vs. cardioid:** $r=2a\cos\theta$ is a circle; $r=a(1+\cos\theta)$ is a cardioid.
11. **Missing $\pm$ on asymptotes:** Keep both slopes, $y-k=\pm\frac{b}{a}(x-h)$.
12. **Spherical angle labels:** Mandawe and Capote put $\theta$ from $+z$ and $\phi$ in the $xy$-plane; some texts swap them.

[^1]: Mandawe & Capote (p. 127) prints $h=+3$ after dropping the minus sign in $-48$; recomputing gives $-3$, matching p. 129.

[^2]: Mandawe & Capote (p. 142) prints $+12$; substituting $(-3,1)$ gives $-6$.
