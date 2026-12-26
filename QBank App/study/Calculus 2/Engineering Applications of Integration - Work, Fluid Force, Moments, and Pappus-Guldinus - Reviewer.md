---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Integral calculus"
drill: calc2-engineering-applications-of
board-subject: MESL
tags:
  - calculus-2
  - integral-calculus
  - applications-of-integration
  - reviewer
---

# Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus - Reviewer

> [!abstract] What this lesson asks for
> - Variable-force work: springs, liquid pumping, hoisting cables, and leaking loads.
> - Hydrostatic force and center of pressure on vertical and inclined submerged plates.
> - First moments, centroids of standard shapes and curves, and variable-density center of mass.
> - Volumes and surface areas by Pappus-Guldinus, including shifted axes and reverse Pappus.
> - Area moments of inertia ($I_x, I_y, J_O$), single-strip rules, Parallel-Axis Theorem, and radius of gyration.

Full treatment, derivations and every worked step: [[Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus]].

## 1. Terms

- **Mechanical work ($W$):** Definite integral of a continuous force along the displacement path.
- **Hooke's Law:** Linear spring force $F(x)=kx$, where $x=L-L_0$ is deformation from natural length $L_0$.
- **Specific weight ($\gamma$):** Weight per unit volume, $\gamma=\rho g$. For water, $\gamma_w=9.81\text{ kN/m}^3$ or $62.4\text{ lb/ft}^3$.
- **Centroidal work:** Pumping work equals total liquid weight ($\gamma V_{\text{liq}}$) times centroid lift $\bar{d}$ to the outlet.
- **Pascal's law:** In a static incompressible liquid, gauge pressure increases linearly with vertical depth ($p=\gamma h$).
- **Center of pressure ($s_{\text{cp}}, h_{\text{cp}}$):** Point where the resultant hydrostatic force acts; always lies deeper than the centroid ($s_{\text{cp}}>\bar{s}$).
- **Varignon's theorem:** Moment of the total area at the centroid equals the sum of element moments.
- **Centroid vs. center of mass:** Identical for uniform density; variable density shifts $C_m$ toward the heavier side.
- **Pappus-Guldinus:** First rule gives surface area of a revolved non-crossing curve; Second rule gives volume of a revolved non-crossing area. (Board trivia keys *apple and lemon* as the inspiring shapes; Guldin sometimes prints as "Guldrin.")
- **Second moment of area ($I_x, I_y$):** Weights area by distance squared from the axis; measures bending resistance. $J_O=I_x+I_y$ measures torsional stiffness.
- **Parallel-Axis Theorem:** Shifts moment of inertia from the centroidal axis ($\bar{I}$) to any parallel axis. The centroidal axis gives the minimum $I$.
- **Radius of gyration ($k$):** Single distance where all area $A$ gives the same $I$.

| Plane shape | $A$ | $\bar{x}$ | $\bar{y}$ | Origin |
| :---- | :---- | :---- | :---- | :---- |
| Rectangle ($b\times h$) | $bh$ | $b/2$ | $h/2$ | Corner |
| Right triangle ($b\times h$) | $\frac{1}{2}bh$ | $b/3$ | $h/3$ | Right angle |
| Semicircle ($r$) | $\frac{1}{2}\pi r^2$ | $0$ | $\frac{4r}{3\pi}$ | Diameter center |
| Quarter-circle ($r$, Q1) | $\frac{1}{4}\pi r^2$ | $\frac{4r}{3\pi}$ | $\frac{4r}{3\pi}$ | Circle center |
| Circular arc ($r$, half-angle $\alpha$) | $L=2r\alpha$ | $\frac{r\sin\alpha}{\alpha}$ | $0$ | Center |
| Parabolic segment ($b,h$) | $\frac{2}{3}bh$ | $0$ | $\frac{2}{5}h$ | Chord midpoint |
| Parabolic spandrel ($y=kx^2$) | $\frac{1}{3}bh$ | $\frac{3}{4}b$ | $\frac{3}{10}h$ | Vertex |

## 2. Formulas

**Mechanical work** ($\text{J}=\text{N}\cdot\text{m}$; $1\text{ ft}\cdot\text{lb}=12\text{ in}\cdot\text{lb}$; $1\text{ short ton}=2000\text{ lb}$): $$W=\int_a^b F(x),dx,\qquad W_{\text{spring}}=\int_{x_1}^{x_2}kx,dx=\frac{1}{2}k(x_2^2-x_1^2)$$ $$W_{\text{pump}}=\gamma\int_a^b A(y)(y_{\text{out}}-y),dy=\gamma V_{\text{liq}}\bar{d},\qquad \bar{d}=y_{\text{out}}-\bar{y}$$

- Rim-discharge full tanks: cylinder $\frac{1}{2}\pi\gamma r^2h^2$; inverted cone $\frac{1}{12}\pi\gamma r^2h^2$; hemisphere $\frac{1}{4}\pi\gamma r^4$.
- Cable / leaking load: $W=\int_{x_1}^{x_2}[P+wL(x)],dx$; $W=\int_0^H w(y),dy$.

![[eai-01-work-pumping-cables.webp|420]]
*Pumping cistern, full hemisphere, and cable tension profile. DAY 13 Lecture #26, Take-Home #44.*

**Hydrostatic force and center of pressure** ($F$ in $\text{kN}$ or $\text{lb}$; depths in $\text{m}$ or $\text{ft}$): $$F=\gamma\int_a^b h(y)w(y),dy=\gamma\sin\theta\int_{s_1}^{s_2}s,w(s),ds=\gamma\bar{h}A$$ $$s_{\text{cp}}=\bar{s}+\frac{\bar{I}_x}{\bar{s}A}\qquad (\text{vertical: } h_{\text{cp}}=\bar{h}+\frac{\bar{I}_x}{\bar{h}A})$$

- Rectangle: $\bar{I}_x=bh^3/12$. Top edge at surface: $s_{\text{cp}}=\frac{2}{3}L$.

![[eai-02-hydrostatic-force-cp.webp|420]]
*Pressure prism on vertical plate and inclined trapezoidal gate. DAY 13 Take-Home #5.*

**First moments, centroids, and center of mass**: $$\bar{x}=\frac{M_y}{A}=\frac{1}{A}\int x_c,dA,\qquad \bar{y}=\frac{M_x}{A}=\frac{1}{A}\int y_c,dA$$

- Vertical strip: $M_x=\frac{1}{2}\int_a^b(y_U^2-y_L^2),dx$.
- Wire arc ($ds=\sqrt{1+(y')^2},dx$): $\bar{x}=\frac{1}{L}\int x,ds$, $\bar{y}=\frac{1}{L}\int y,ds$.
- Variable-density rod: $M=\int_a^b\lambda(x),dx$, $x_{\text{cm}}=\frac{1}{M}\int_a^b x\lambda(x),dx$.

![[eai-03-centroids-moments.webp|420]]
*Parabolic segment and Q2 quarter-circle centroids. DAY 13 Take-Home #86, #89.*

**Pappus-Guldinus** (non-crossing coplanar axis; $\theta=2\pi$ for full turn): $$S=\theta\bar{r}L,\qquad V=\theta\bar{r}A,\qquad \bar{r}=\frac{|A\bar{x}+B\bar{y}+C|}{\sqrt{A^2+B^2}}$$

![[eai-04-pappus-guldinus.webp|420]]
*Ellipse about $x=3$ and equilateral triangle about one side. DAY 13 Lecture #11, Take-Home #88.*

**Second moments of area and radius of gyration** ($I,J_O$ in length$^4$; $k$ in length): $$I_x=\int y^2,dA,\qquad I_y=\int x^2,dA,\qquad J_O=I_x+I_y$$ $$I=\bar{I}+Ad^2,\qquad k_x=\sqrt{\frac{I_x}{A}},\qquad k_y=\sqrt{\frac{I_y}{A}},\qquad k_O=\sqrt{\frac{J_O}{A}}$$

- Vertical strip ($dx$): $dI_x=\frac{1}{3}(y_U^3-y_L^3),dx$, $dI_y=x^2(y_U-y_L),dx$.
- Horizontal strip ($dy$): $dI_x=y^2(x_R-x_L),dy$, $dI_y=\frac{1}{3}(x_R^3-x_L^3),dy$.

![[eai-05-moments-of-inertia.webp|420]]
*Strip rules for $x^2=8y$ and half vs. full $y^2=4x$, $x=1$. DAY 13 Take-Home #16, #28, #43, #93.*

## 3. Worked answers

**1(a) Cylinder pumping** ($r=4\text{ ft}$, $H=9\text{ ft}$, $y_{\text{out}}=10\text{ ft}$, $\gamma_w=62.4\text{ lb/ft}^3$): $V_{\text{liq}}=\pi(4)^2(9)=144\pi\text{ ft}^3$, $\bar{d}=10-4.5=5.5\text{ ft}$ $W=(62.4\text{ lb/ft}^3)(144\pi\text{ ft}^3)(5.5\text{ ft})=\boxed{155{,}260.02\text{ ft}\cdot\text{lb}}$

**1(b) Full hemisphere** ($r=10\text{ ft}$, $y_{\text{out}}=10\text{ ft}$): $W=\frac{1}{4}\pi(62.4\text{ lb/ft}^3)(10\text{ ft})^4=490{,}088.45\text{ ft}\cdot\text{lb}$ $W=490{,}088.45/2000=\boxed{245.04\text{ ft}\cdot\text{tons}}$

**1(c) Partial inverted cone** ($H=20\text{ m}$, $R=6\text{ m}$, $h_w=16\text{ m}$, $y_{\text{out}}=30\text{ m}$): $r_w=(6/20)(16)=4.8\text{ m}$, $V_w=\frac{1}{3}\pi(4.8)^2(16)=386.0389\text{ m}^3$ $\bar{d}=30-\frac{3}{4}(16)=18\text{ m}$ $W=(9.81\text{ kN/m}^3)(386.0389\text{ m}^3)(18\text{ m})=\boxed{68{,}166.75\text{ kJ}}$

**2(a) Cable winding** ($60\text{ m}$, $4\text{ kg/m}$, $500\text{ kg}$ end load): First $20\text{ m}$: $W=\int_0^{20}(740-4x),dx=14{,}800-800=\boxed{14{,}000\text{ kg}\cdot\text{m}}$ All $60\text{ m}$: $W=\int_0^{60}(740-4x),dx=44{,}400-7200=\boxed{37{,}200\text{ kg}\cdot\text{m}}$

**2(b) Spring and leaking bucket** ($L_0=12\text{ in}$, $20\text{ lb}$ at $2\text{ in}$; bucket $200\text{ lb}$, $40\text{ ft}$, leak $2\text{ lb/ft}$): $k=10\text{ lb/in}$, $W_{\text{spring}}=\frac{1}{2}(10)(6^2-2^2)=160\text{ in}\cdot\text{lb}=\boxed{13.33\text{ ft}\cdot\text{lb}}$ $W_{\text{bucket}}=\int_0^{40}(200-2y),dy=8000-1600=\boxed{6400\text{ ft}\cdot\text{lb}}$

**3(a) Vertical rectangle** ($4\text{ ft}\times 2\text{ ft}$, top $3\text{ ft}$ below): $A=8\text{ ft}^2$, $\bar{h}=4\text{ ft}$, $\bar{I}_x=4(2)^3/12=8/3\text{ ft}^4$ $F=62.4(4)(8)=\boxed{1996.8\text{ lb}}$, $h_{\text{cp}}=4+\frac{8/3}{32}=\boxed{4.083\text{ ft}}$

**3(b) Vertical square** ($2\text{ m}\times 2\text{ m}$, top $1\text{ m}$ below): $F=9.81(2)(4)=\boxed{78.48\text{ kN}}$, $h_{\text{cp}}=2+\frac{4/3}{8}=\boxed{2.167\text{ m}}$

**3(c) Inclined trapezoid** ($a=3\text{ m}$, $b=5\text{ m}$, $L=4\text{ m}$, $\theta=60^\circ$): $w(s)=3+0.5s$, $\int_0^4 sw,ds=104/3\text{ m}^3$, $\int_0^4 s^2w,ds=96\text{ m}^4$ $F=9.81\sin60^\circ(104/3)=\boxed{294.52\text{ kN}}$, $s_{\text{cp}}=96/(104/3)=\boxed{2.769\text{ m}}$

**4(a) Parabolic segment** ($y=4-x^2$, $y=0$): $\bar{x}=0$, $A=32/3$, $M_x=256/15\implies\bar{y}=8/5\implies\boxed{(0,,1.6)}$

**4(b) Q2 quarter-circle** ($x^2+y^2=36$): $A=9\pi$, $M_x=72\implies\bar{y}=8/\pi\implies\boxed{(-8/\pi,,8/\pi)}$

**4(c) Variable rod** ($\lambda=2+3x\text{ kg/m}$ on $[0,1\text{ m}]$): $M=\boxed{3.5\text{ kg}}$, $x_{\text{cm}}=2/3.5=\boxed{4/7\text{ m}\approx0.571\text{ m}}$

**5(a) Equilateral triangle** ($s=10\text{ cm}$ about one side): $A=25\sqrt{3}\text{ cm}^2$, $\bar{r}=\frac{5\sqrt{3}}{3}\text{ cm}$ $V=2\pi\left(\frac{5\sqrt{3}}{3}\right)(25\sqrt{3})=\boxed{250\pi\text{ cm}^3\approx785.40\text{ cm}^3}$

**5(b) Ellipse** ($x^2/9+y^2/4=1$ about $x=3$): $V=2\pi(3)(6\pi)=\boxed{36\pi^2\approx355.31\text{ cu. units}}$

**5(c) Q2 quarter-circle** ($r=6$ about $y=-10$): $\bar{r}=10+8/\pi$, $V=2\pi(10+8/\pi)(9\pi)=\boxed{180\pi^2+144\pi\approx2228.92\text{ cu. units}}$

**5(d) Reverse Pappus** (semicircular arc $L=\pi r$, sphere $S=4\pi r^2$): $4\pi r^2=2\pi\bar{y}(\pi r)\implies\boxed{\bar{y}=2r/\pi\approx0.637r}$

**6(a) $x^2=8y$, $x=4$, $y=0$ (Q1):** $I_y=\int_0^4 x^4/8,dx=\boxed{25.6}$, $A=8/3$, $k_y=\sqrt{48/5}=\boxed{3.098}$

**6(b) $y^2=4x$, $y=2$, $x=0$ (Q1):** $I_y=\frac{1}{3}\int_0^2(y^2/4)^3,dy=\boxed{2/21\approx0.0952}$

**6(c) $x^2=4y$, $y=1$, $x=0$ (Q1):** $I_x=\int_0^1 y^2(2\sqrt{y}),dy=\boxed{4/7\approx0.5714}$

**6(d) $y^2=4x$, $x=1$:** Half (Q1): $I_x=\frac{1}{3}\int_0^1(2\sqrt{x})^3,dx=\boxed{16/15\approx1.067}$ Full (Q1+Q4): $I_x=\boxed{32/15\approx2.133}$, $A=8/3$, $k_x=\sqrt{4/5}=\boxed{0.894}$

## 4. Traps

- **Spring length vs. stretch:** Subtract $L_0$ first and use $x_2^2-x_1^2$, never $(x_2-x_1)^2$. (Capote & Mandawe p. 216 omits $x$ inside $W=k\int_{x_1}^{x_2}dx$.)
- **Specific weight unit:** Capote & Mandawe p. 213 prints $\gamma_w=9.81\text{ kg/m}^3$; true value is $9.81\text{ kN/m}^3$ ($\rho_w=1000\text{ kg/m}^3$).
- **Partial hemisphere centroid:** Capote & Mandawe p. 216 prints $\bar{y}=\frac{3}{8}\sqrt{2rh-h^2}$, invalid when $h\neq r$. Integrate horizontal slices directly.
- **Discharge elevation:** Pumping $10\text{ m}$ above a $20\text{ m}$ tank gives $y_{\text{out}}=30\text{ m}$, not $20\text{ m}$.
- **Cable interval and units:** First $20\text{ m}$ ($14{,}000\text{ kg}\cdot\text{m}$) takes more work than last $20\text{ m}$ ($10{,}800\text{ kg}\cdot\text{m}$). Keep $\text{kg}\cdot\text{m}$ answers without multiplying by $9.81$.
- **Center of pressure:** Force magnitude uses $\bar{h}$, but the resultant acts deeper at $s_{\text{cp}}=\bar{s}+\bar{I}_x/(\bar{s}A)$.
- **Arc vs. area centroid:** Semicircle arc is $\bar{y}=2r/\pi$; solid semicircle area is $\bar{y}=4r/(3\pi)$.
- **Pappus signs and crossing axes:** Keep centroid signs for distance to shifted lines (Q2 $\bar{y}=+8/\pi$ to $y=-10$ gives $10+8/\pi$). Do not apply Pappus if the axis crosses the interior.
- **Vertical-strip $I_x$ trap:** Capote & Mandawe p. 217 prints $I_x=\int y_c^2,dA$ beside a vertical strip, underestimating by $25\%$. Axis-touching vertical strips require $dI_x=\frac{1}{3}y^3,dx$.
- **Half vs. full parabola:** Omitting the $x$-axis boundary doubles $I_x$ across Q1 and Q4. Check that $k$ is less than the region's maximum coordinate from the axis.
