---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Plane & solid geometry (mensuration)"
drill: gmath-plane-and-solid-geometry-mensuration
board-subject: MESL
tags:
  - general-mathematics
  - plane-and-solid-geometry
  - mensuration
  - reviewer
---

# Plane and Solid Geometry (Mensuration) - Reviewer

> [!abstract] What this lesson asks for
> - Triangle areas, incircle/circumcircle/excircle radii, medians, angle bisectors, altitudes, and centers.
> - General, cyclic, tangential, and bicentric quadrilaterals (Bretschneider, Brahmagupta, Ptolemy, Parameshvara).
> - Regular polygon angle sums, diagonals, and inscribed vs. circumscribed area and perimeter.
> - Circle angle theorems, power of a point, sectors, horizontal-pipe segments, and grazing-rope sweeps.
> - Prisms, truncated prisms, cylinders, pyramids, sector-rolled cones, frustums, prismatoids, and similar solids.
> - Spherical sections, torus, and Pappus-Guldinus theorems.

Full treatment and derivations: [[Plane and Solid Geometry (Mensuration)]].

## 1. Terms

- **Triangle centers:** **Centroid** $G$ (medians, $2:1$ from vertex), **orthocenter** $H$ (altitudes), **incenter** $I$ (angle bisectors; incircle center), **circumcenter** $O$ (perpendicular bisectors; circumcircle center).
- **Semiperimeter ($s$):** Half the perimeter of a triangle or quadrilateral.
- **Cyclic / tangential / bicentric quadrilateral:** **Cyclic** means all four vertices lie on one circle ($A+C=180^\circ$). **Tangential** means one circle fits tangent to all four sides ($a+c=b+d=s$). **Bicentric** means both.
- **Regular polygon:** Equal sides and equal interior angles. Names: heptagon (7), nonagon (9), decagon (10), undecagon (11), dodecagon (12), pentadecagon (15), icosagon (20).
- **Apothem ($r$):** Perpendicular distance from a regular polygon's center to a side (incircle radius).
- **Sector vs. segment:** A **sector** is bounded by two radii and an arc; a **segment** is bounded by a chord and its arc (sagitta $h$).
- **Polyhedron / Platonic solids:** Convex solid with flat faces satisfying $V-E+F=2$. Five regular solids: tetrahedron ($F=4$), cube ($6$), octahedron ($8$), dodecahedron ($12$), icosahedron ($20$).
- **Truncated prism:** Prism cut by an inclined plane; volume equals right cross-section $A_\perp$ times mean edge length.
- **Prismatoid:** Solid with vertices in two parallel planes separated by $h$, bases $A_1, A_2$, and mid-section $A_m$ at $h/2$.
- **Frustum:** Portion of a pyramid or cone between its base and a parallel plane.
- **Spherical zone / segment / sector:** **Zone** is a curved surface band; **segment** is the solid slice with circular base(s); **sector** adds the inner cone to the center.
- **Lune / wedge:** **Lune** is the surface between two great semicircles at dihedral angle $\theta$; **wedge** is the enclosed solid.
- **Torus:** Ring formed by revolving a circle of radius $r$ at centroid radius $R>r$ about a coplanar axis.

![[4-01-triangle-circles.png|420]]
*Triangle $ABC$ with altitude $h_b$, incircle radius $r=A_T/s$, and circumcircle radius $R=abc/(4A_T)$. Capote & Mandawe, pp. 69-72.*

## 2. Formulas

### Triangles, quadrilaterals, and polygons

Units: consistent length [$\text{L}$], area [$\text{L}^2$]; degrees unless radians are noted.

- **Triangle inequality & exterior angle:** $|a-b|<c<a+b$; $\theta=\alpha+\beta$.
- **Cevians (side $a$):** $m_a=\frac{1}{2}\sqrt{2b^2+2c^2-a^2}$, $l_a=\frac{2}{b+c}\sqrt{bcs(s-a)}$, $h_a=\frac{2A_T}{a}$, $L_a=\frac{a}{2}$. Ordering: $h_a\le l_a\le m_a$. Angle bisector $l_b$ to $b$: $x/c=(b-x)/a$, $l_b^2=ac-x(b-x)$.
- **Triangle area:** $A_T=\frac{1}{2}bh=\frac{1}{2}ab\sin\theta=\frac{b^2\sin\alpha\sin\gamma}{2\sin\beta}=\sqrt{s(s-a)(s-b)(s-c)}$, $s=\frac{a+b+c}{2}$.
- **Triangle circles:** $r=\frac{A_T}{s}$, $R=\frac{abc}{4A_T}$, $d=2R=\frac{ab}{h_c}$, $r_a=\frac{A_T}{s-a}$.
- **Basic quads:** Parallelogram $bh=ab\sin\theta$; rhombus $\frac{1}{2}d_1d_2$; trapezoid $\frac{a+b}{2}h$, $P=a+b+h(\csc\alpha+\csc\theta)$.
- **General / cyclic / bicentric quad:**

$$A_q=\sqrt{(s-a)(s-b)(s-c)(s-d)-abcd\cos^2\theta},\qquad \theta=\frac{A+C}{2}$$

Cyclic ($\cos\theta=0$): $A=\sqrt{(s-a)(s-b)(s-c)(s-d)}$, $d_1d_2=ac+bd$, $R=\frac{\sqrt{(ab+cd)(ac+bd)(ad+bc)}}{4A}$. Bicentric ($a+c=b+d$): $A=rs=\sqrt{abcd}$.

- **Regular $n$-gon:** $S_i=(n-2)180^\circ$, $S_e=360^\circ$, $\beta=\frac{360^\circ}{n}$, $N=\frac{n(n-3)}{2}$.
  - Side $b$: $P=nb$, $A=\frac{1}{4}nb^2\cot!\left(\frac{180^\circ}{n}\right)$.
  - Inscribed ($R$): $P=2nR\sin!\left(\frac{180^\circ}{n}\right)$, $A=\frac{1}{2}nR^2\sin!\left(\frac{360^\circ}{n}\right)$.
  - Circumscribed ($r$): $P=2nr\tan!\left(\frac{180^\circ}{n}\right)$, $A=nr^2\tan!\left(\frac{180^\circ}{n}\right)$.

### Circles and special plane curves

- **Angles:** Central $\theta=\widehat{AB}$; inscribed $\beta=\frac{1}{2}\widehat{AB}$; interior chords $\frac{1}{2}(\widehat{AC}+\widehat{BD})$; exterior secants/tangents $\frac{1}{2}(\widehat{AB}-\widehat{CD})$.
- **Power of a point:** Chords $ab=cd$; two secants $(PC)(PB)=(PD)(PA)$; tangent-secant $(PA)^2=(PC)(PB)$.
- **Sector & segment ($\theta$ in radians):**

$$s_{\text{arc}}=r\theta,\qquad A_{\text{sec}}=\frac{1}{2}r^2\theta,\qquad A_{\text{seg}}=\frac{1}{2}r^2(\theta-\sin\theta)=\frac{1}{2}\left[rs_{\text{arc}}-L(r-h)\right]$$

Pipe depth $h>r$: use dry minor segment $h_{\text{dry}}=2r-h$, then $A_{\text{wet}}=\pi r^2-A_{\text{dry}}$.

- **Ellipse & parabolic segment:** $A_{\text{ell}}=\pi ab$, $P_{\text{ell}}\approx 2\pi\sqrt{\frac{a^2+b^2}{2}}$; $A_{\text{par}}=\frac{2}{3}ab$.
- **Special curves:** Lemniscate (1 loop $a^2$, both $2a^2$); cardioid ($\frac{3}{2}\pi a^2$, $P=8a$); cycloid ($3\pi a^2$, $P=8a$); astroid ($\frac{3}{8}\pi a^2$, $P=6a$); folium ($\frac{3}{2}a^2$); rose 1 petal ($\frac{\pi a^2}{4n}$; $n$ petals odd, $2n$ even).

![[4-02-sector-vs-segment.png|420]]
*Circular sector (left) and minor circular segment with depth $h$, chord $L$, and offset $r-h$ (right). Capote & Mandawe, pp. 83-84.*

### Solid figures

Units: area [$\text{L}^2$], volume [$\text{L}^3$].

- **Box / cube:** $V=abc$, $A_s=2(ab+bc+ac)$, $d=\sqrt{a^2+b^2+c^2}$ (cube: $a^3$, $6a^2$, $\sqrt{3},a$).
- **Prisms & cylinders:** $V=A_bh=A_\perp L$, $A_L=P_kL$ (cylinder: $\pi r^2h$, $2\pi rh$).
- **Truncated prisms:** Triangular $\frac{A_\perp}{3}(h_1+h_2+h_3)$; rectangular $\frac{A_b}{4}(h_1+h_2+h_3+h_4)$.
- **Pyramids & cones:** $V=\frac{1}{3}A_bh$; $A_L=\frac{1}{2}PL$ (pyramid) or $\pi rL$ (cone, $L=\sqrt{r^2+h^2}$). Rolled sector: $L=R_s$, $r=R_s\frac{\theta^\circ}{360^\circ}$.
- **Frustum & prismatoid:**

$$V_{\text{frustum}}=\frac{h}{3}\left(A_1+A_2+\sqrt{A_1A_2}\right),\qquad V_{\text{prismatoid}}=\frac{h}{6}\left(A_1+A_2+4A_m\right)$$

Lateral area: $\frac{P_1+P_2}{2}L$ (pyramid), $\pi(r_1+r_2)L$ (cone, $L=\sqrt{h^2+(r_2-r_1)^2}$).

- **Similar solids:** $\frac{A_2}{A_1}=\left(\frac{h_2}{h_1}\right)^2$, $\frac{V_2}{V_1}=\left(\frac{h_2}{h_1}\right)^3$.
- **Spheres & sections:** $V=\frac{4}{3}\pi r^3$, $A_s=4\pi r^2$; zone $A_L=2\pi rh$; 2-base zone $A_t=\pi(2rh+a^2+b^2)$; 1-base segment $\frac{\pi h^2}{3}(3r-h)$; 2-base segment $\frac{\pi h}{6}[3(a^2+b^2)+h^2]$; sector $\frac{2}{3}\pi r^2h$; lune $\frac{\pi r^2\theta^\circ}{90}$; wedge $\frac{\pi r^3\theta^\circ}{270}$; polygon $A_s=\frac{\pi r^2E^\circ}{180}=E_{\text{rad}}r^2$, $V=\frac{\pi r^3E^\circ}{540}$.
- **Torus & Pappus-Guldinus:** $A_s=2\pi\bar{r}L$, $V=2\pi\bar{r}A$. Torus ($R=\frac{a+b}{2}$, $r=\frac{b-a}{2}$):

$$A_s=4\pi^2Rr=\pi^2(b^2-a^2),\qquad V=2\pi^2Rr^2=\frac{\pi^2}{4}(a+b)(b-a)^2$$

- **Quadrics:** Ellipsoid $\frac{4}{3}\pi abc$; paraboloid $\frac{1}{2}\pi r^2h$; paraboloid frustum $\frac{\pi h}{2}(R^2+r^2)$; hyperboloid bowl $\frac{\pi h}{6}(R^2+4r^2)$.

![[4-03-frustum-prismatoid-torus.png|420]]
*Prismatoid/frustum with bases $A_1, A_2$ and mid-section $A_m$ (left); torus with radii $R, r, a, b$ (right). Capote & Mandawe, pp. 93-95, 99.*

## 3. Worked answers

**1. Triangle ($a=13, b=14, c=15\text{ cm}$):**

- $s=(13+14+15)/2=21\text{ cm}$
- $A_T=\sqrt{21(8)(7)(6)\text{ cm}^4}=\boxed{84\text{ cm}^2}$
- $r=84/21=\boxed{4.00\text{ cm}}$; $R=(13)(14)(15)/(4\cdot 84)=\boxed{8.125\text{ cm}}$
- $h_b=2(84)/14=\boxed{12.00\text{ cm}}$; $m_b=\frac{1}{2}\sqrt{2(13^2+15^2)-14^2}=\boxed{12.17\text{ cm}}$; $l_b=\frac{2}{28}\sqrt{13\cdot 15\cdot 21\cdot 7}=\boxed{12.09\text{ cm}}$

**2. Bicentric quad ($a=8, b=10, c=14, d=12\text{ in}$):**

- Check $a+c=b+d=22\text{ in}$; $s=22\text{ in}$
- $A=\sqrt{8\cdot 10\cdot 14\cdot 12\text{ in}^4}=\boxed{115.93\text{ in}^2}$
- $r=115.931/22=5.270\text{ in}\implies d_{\text{in}}=\boxed{10.54\text{ in}}$
- $R=\sqrt{248\cdot 232\cdot 236}/(4\cdot 115.931)=\boxed{7.95\text{ in}}$
- $d_1=\sqrt{232\cdot 236/248}=\boxed{14.86\text{ in}}$; $d_2=232/14.8585=\boxed{15.61\text{ in}}$

**3. Regular dodecagon ($n=12$, inscribed in $R=15\text{ cm}$):**

- $\theta=(12-2)180^\circ/12=\boxed{150^\circ}$; $N=12(9)/2=\boxed{54}$
- $P=2(12)(15\text{ cm})\sin 15^\circ=\boxed{93.17\text{ cm}}$
- $A=\frac{1}{2}(12)(15\text{ cm})^2\sin 30^\circ=\boxed{675\text{ cm}^2}$

**4. Horizontal pipe ($D=30\text{ cm}$, $r=15\text{ cm}$):**

- $h_1=10\text{ cm}$: $\theta_1=2\arccos(5/15)=2.4619\text{ rad}$
- $A_1=\frac{1}{2}(15\text{ cm})^2(2.4619-\sin 2.4619)=\boxed{206.26\text{ cm}^2}$
- $h_2=22\text{ cm}$: $h_{\text{dry}}=8\text{ cm}$, $\theta_{\text{dry}}=2\arccos(7/15)=2.1706\text{ rad}$
- $A_{\text{dry}}=\frac{1}{2}(15\text{ cm})^2(2.1706-\sin 2.1706)=151.32\text{ cm}^2$
- $A_2=\pi(15\text{ cm})^2-151.32\text{ cm}^2=\boxed{555.54\text{ cm}^2}$

**5. Grazing goat ($L=12\text{ m}$, equilateral triangle side $8\text{ m}$):**

- $A_1=\frac{1}{2}(12\text{ m})^2\left(\frac{5\pi}{3}\right)=120\pi\text{ m}^2=376.99\text{ m}^2$
- $A_{\text{wrap}}=2\cdot\frac{1}{2}(4\text{ m})^2\left(\frac{2\pi}{3}\right)=\frac{32\pi}{3}\text{ m}^2=33.51\text{ m}^2$
- $A_{\text{total}}=\frac{392\pi}{3}\text{ m}^2=\boxed{410.50\text{ m}^2}$

**6. Sector-rolled cone ($R_s=30\text{ cm}$, $216^\circ$):**

- $s_{\text{arc}}=30\left(\frac{216\pi}{180}\right)=36\pi\text{ cm}=2\pi r\implies r=\boxed{18.00\text{ cm}}$
- $h=\sqrt{30^2-18^2}\text{ cm}=\boxed{24.00\text{ cm}}$
- $A_L=\pi(18)(30)\text{ cm}^2=\boxed{1696.46\text{ cm}^2}$; $V=\frac{1}{3}\pi(18)^2(24)\text{ cm}^3=\boxed{8143.01\text{ cm}^3}$

**7. Square-pyramid frustum ($b_1=6, b_2=12, h=8\text{ cm}$):**

- $A_1=36\text{ cm}^2$, $A_2=144\text{ cm}^2$, $b_m=9\text{ cm}\implies A_m=81\text{ cm}^2$
- $V=\frac{8}{3}(36+144+\sqrt{36\cdot 144})=\boxed{672\text{ cm}^3}$ (prismatoid: $\frac{8}{6}(36+144+324)=672\text{ cm}^3$)
- $L=\sqrt{8^2+3^2}=8.544\text{ cm}$; $A_L=\frac{24+48}{2}(8.544)\text{ cm}^2=\boxed{307.58\text{ cm}^2}$

**8. Similar solids:**

- Spheres ($V_1:V_2=64:343$, $r_1+r_2=22\text{ cm}$): $r_1/r_2=4/7$, $11k=22\implies\boxed{r_1=8\text{ cm},\ r_2=14\text{ cm}}$
- Vertex-down cone ($H=12\text{ m}$, $V_w=V/3$): $h_w=12(1/3)^{1/3}\text{ m}=\boxed{8.320\text{ m}}$

**9. Torus ($D=20\text{ cm}\Rightarrow R=10\text{ cm}$; $d=6\text{ cm}\Rightarrow r=3\text{ cm}$):**

- $A_s=4\pi^2(10)(3)\text{ cm}^2=\boxed{1184.35\text{ cm}^2}$
- $V=2\pi^2(10)(3)^2\text{ cm}^3=\boxed{1776.53\text{ cm}^3}$

## 4. Traps

- **Radian mode:** Standalone $\theta$ in $\frac{1}{2}r^2\theta$ and $\frac{1}{2}r^2(\theta-\sin\theta)$ must be in radians.
- **Major-segment sign:** Never use $+L(r-h)$ when $h>r$ because $r-h<0$.[^1] Use $-L(r-h)$ or $\pi r^2-A_{\text{dry}}$.
- **Bicentric area:** Apply $\sqrt{abcd}$ only when cyclic and tangential ($a+c=b+d$).
- **Mid-section $A_m$:** Compute from averaged linear dimensions, not $(A_1+A_2)/2$.
- **Textbook typos:** Capote & Mandawe (p. 94) prints $\sqrt{A_1A_1}$ in frustum volume; use $\sqrt{A_1A_2}$.[^2] On p. 96 it prints $\frac{\pi}{4}(8\pi rh+a^2+b^2)$ for a 2-base zone with radii $a, b$; use $\pi(2rh+a^2+b^2)$.[^3]
- **Inscribed vs. circumscribed $n$-gon:** Inscribed uses $\sin$; circumscribed uses $\tan$.
- **Sector-rolled cone:** Sector radius $R_s$ becomes slant height $L$, never vertical height $h$.
- **Cone lateral vs. total area:** If treating the given area as total yields $L\le r$, it must be lateral area.
- **Torus diameters:** Halve mean and tube diameters before using $4\pi^2Rr$ and $2\pi^2Rr^2$.
- **Oblique prism:** Use $A_\perp L$ or $A_bh$, never $A_bL$.
- **Ellipse perimeter:** $2\pi\sqrt{(a^2+b^2)/2}$ is approximate (exact only for a circle).

[^1]: Capote & Mandawe (p. 84) prints $\pm L(r-h)$ with "$+$ if $h>r$"; literal $+$ subtracts the triangle when $r-h<0$.

[^2]: Capote & Mandawe (p. 94, item 10) misprints $\sqrt{A_1A_1}$ and spells "Frustrum."

[^3]: Capote & Mandawe (p. 96, item 14b) carries an extra $\pi$ on $8rh$ and applies $\frac{\pi}{4}$ to radii $a, b$.
