---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Beams & bending"
drill: def-deflection-of-beams
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - beam-deflection
  - elastic-curve
  - moment-area
  - superposition
  - indeterminate-beams
---

# Deflection of Beams - Reviewer

> [!abstract] What this lesson asks for
> - Sketch the elastic curve from the moment diagram and apply $EI,v''=M$ with consistent signs and units
> - Compute slopes and deflections by double integration, Macaulay brackets, moment-area theorems, and conjugate-beam rules
> - Apply and superpose standard cantilever, simply supported, overhanging, and triangular-load formulas
> - Solve scaling ratios and size a cross-section for a deflection limit (such as $L/360$)
> - Solve propped cantilevers, fixed-fixed beams, and continuous beams (three-moment equation)
> - Compute deflections by Castigliano's theorem (with dummy loads and helical springs) and impact deflection and stress for a falling weight

Full treatment, derivations, and worked steps: [[Deflection of Beams]].

## 1. Terms

- **Elastic curve:** Deflected axis of a beam under transverse load. Deflection $v(x)$ is transverse displacement (positive upward here); slope $\theta(x)=dv/dx$ is the tangent angle in radians.
- **Flexural rigidity ($EI$):** Product of elastic modulus $E$ and neutral-axis moment of inertia $I$, in $\text{kN}\cdot\text{m}^2$ or $\text{N}\cdot\text{mm}^2$. Deflection varies inversely with $EI$.
- **Inflection point (contraflexure):** Point where $M=0$ and changes sign, switching curvature between sagging ($M>0$, concave up) and hogging ($M<0$, concave down).
- **Boundary and continuity conditions:** Support values ($v=0$ at pins/rollers; $v=0$ and $\theta=0$ at fixed ends) plus equal $v$ and $\theta$ across load junctions, used to fix integration constants.
- **Macaulay bracket $\langle x-a\rangle^n$:** Equals $(x-a)^n$ for $x\ge a$ and $0$ for $x<a$, allowing one moment equation for the full span with only two constants $C_1, C_2$.
- **Tangential deviation ($t_{B/A}$):** Vertical distance of $B$ on the elastic curve from the tangent at $A$. It is measured from a tangent, not the original axis, and $t_{B/A}\ne t_{A/B}$.
- **Superposition:** Adding slopes or deflections from separate loads on the same supports, valid only for linear elastic material and small slopes.
- **Conjugate beam:** Fictitious beam of equal length loaded with $M/EI$; its shear equals the real slope and its moment equals the real deflection.
- **Statically indeterminate beam:** Beam with more reactions than equilibrium equations (propped cantilever, fixed-fixed, or continuous beam). Deflection compatibility at redundant supports supplies the extra equations.
- **Castigliano's second theorem:** Displacement at a load, in its direction, equals $\partial U/\partial P_i$ of strain energy $U$. Where no load acts, apply a dummy load $Q$ and set $Q=0$ after differentiating.
- **Impact factor ($n$):** Ratio $\Delta_{\max}/\Delta_{\text{st}}=\sigma_{\max}/\sigma_{\text{st}}$ for a weight $W$ dropped from height $h$ onto a beam.

![[3.8-01-elastic-curve-curvature.png|420]]
*Deflection, slope, and curvature of an element of the elastic curve. Hibbeler Ch. 12; Gere Ch. 9.*

> [!tip] Quick fact Unit pairs: use $\text{kN}$, $\text{m}$, and $EI$ in $\text{kN}\cdot\text{m}^2$ (deflection in $\text{m}$), or $\text{N}$, $\text{mm}$, and $EI$ in $\text{N}\cdot\text{mm}^2$ (deflection in $\text{mm}$). $1\text{ kN}\cdot\text{m}^2 = 10^9\text{ N}\cdot\text{mm}^2$. Slope formulas output radians.

## 2. Formulas

Symbols: $v$ deflection (up positive), $\delta$ deflection magnitude, $\theta$ slope magnitude (rad), $M$ moment (sagging positive), $EI$ flexural rigidity, $L$ span, $a,b$ load distances ($c=\min(a,b)$), $P$ point load, $w$ uniform load, $w_0$ peak triangular load, $M_0$ couple, $R$ reaction, $U$ strain energy, $n$ impact factor.

### Elastic curve, Macaulay brackets, and moment-area

$$\frac{1}{\rho}\approx v'', \qquad EI,v''=M, \qquad EI,v'''=V, \qquad EI,v''''=-w$$

$$\int\langle x-a\rangle^n,dx = \frac{\langle x-a\rangle^{n+1}}{n+1}\quad(n\ge0)$$

$$\theta_{B/A}=\theta_B-\theta_A=\int_A^B\frac{M}{EI},dx, \qquad t_{B/A}=\int_A^B\frac{M}{EI},\bar x_B,dx = A_M,\bar x_B$$

![[3.8-05-moment-area-theorems.png|420]]
*The two moment-area theorems: slope change and tangential deviation. Hibbeler Ch. 12; Pytel and Singer Ch. 6.*

- **$M/EI$ areas and centroids:** rectangle $bh$ at $b/2$; triangle $bh/2$ at $b/3$ from height $h$; parabolic spandrel $bh/3$ at $b/4$ from height $h$; symmetric parabola $2bh/3$ at $b/2$.
- **Conjugate supports:** pin/roller stays pin/roller; fixed becomes free; free becomes fixed; interior support becomes internal hinge (and vice versa).

### Standard slopes and deflections (constant $EI$)

![[3.8-06-standard-cantilever-cases.png|420]]
*Standard cantilever cases C1 to C6: slope and deflection at the free end. Hibbeler Ch. 12; Pytel and Singer Ch. 6.*

![[3.8-07-standard-simply-supported-cases.png|420]]
*Standard simply supported cases S1 to S6: slope and deflection formulas. Hibbeler Ch. 12; Pytel and Singer Ch. 6.*

| Beam and load | Maximum slope | Maximum deflection |
| :---- | :---- | :---- |
| Cantilever, end load $P$ | $PL^2/(2EI)$ | $PL^3/(3EI)$ |
| Cantilever, load $P$ at $a$ from wall | $Pa^2/(2EI)$ | $\delta_{\text{tip}}=Pa^2(3L-a)/(6EI)$; $\delta_a=Pa^3/(3EI)$ |
| Cantilever, uniform load $w$ | $wL^3/(6EI)$ | $wL^4/(8EI)$ |
| Cantilever, triangular ($w_0$ at wall) | $w_0L^3/(24EI)$ | $w_0L^4/(30EI)$ |
| Cantilever, triangular ($w_0$ at tip) | $w_0L^3/(8EI)$ | $11w_0L^4/(120EI)$ |
| Cantilever, end couple $M_0$ | $M_0L/(EI)$ | $M_0L^2/(2EI)$ |
| Simple beam, central load $P$ | $PL^2/(16EI)$ | $PL^3/(48EI)$ |
| Simple beam, uniform load $w$ | $wL^3/(24EI)$ | $5wL^4/(384EI)$ |
| Simple beam, triangular ($0$ to $w_0$) | $w_0L^3/(45EI)$ at $w_0$ | $0.00652,w_0L^4/(EI)$ at $0.519L$ |
| Simple beam, end couple $M_0$ at $B$ | $\theta_B=M_0L/(3EI)$, $\theta_A=M_0L/(6EI)$ | $M_0L^2/(9\sqrt{3},EI)$ at $0.577L$ from $A$ |
| Simple beam, two loads $P$ at thirds | $PL^2/(9EI)$ | $23PL^3/(648EI)$ at midspan |

- **Simple beam, off-centre load $P$ at $a$ from $A$, $b=L-a$, $c=\min(a,b)$:**

$$\theta_A=\frac{Pb(L^2-b^2)}{6LEI}, \qquad \theta_B=\frac{Pa(L^2-a^2)}{6LEI}, \qquad \delta_{\text{load}}=\frac{Pa^2b^2}{3LEI}, \qquad \delta_{\max}=\frac{Pc(L^2-c^2)^{3/2}}{9\sqrt{3},LEI}$$

- **Overhanging beam (span $L$, overhang $a$, tip load $P$):** $\theta_B=PaL/(3EI)$, $\delta_{\text{tip}}=Pa^2(L+a)/(3EI)$, $\delta_{\text{mid (up)}}=PaL^2/(16EI)$.
- **Same total load $W$ ratios:** cantilever uniform/tip $=3/8$; simple uniform/central $=5/8$; fixed-fixed/simple $=1/4$ (central) and $1/5$ (uniform). Scaling: $\delta\propto h^{-3}$ (rectangle), $\delta\propto d^{-4}$ (round bar).

### Statically indeterminate beams

![[3.8-13-fixed-fixed-moment-diagrams.png|420]]
*Fixed-fixed beam: free moment diagram minus constant end moments. Hibbeler Ch. 12; Pytel and Singer Ch. 7.*

- **Propped cantilever (uniform $w$):** $R_{\text{prop}}=3wL/8$, $R_{\text{wall}}=5wL/8$, $M_{\text{wall}}=wL^2/8$ (hogging), $M_{\max}^+=9wL^2/128$ at $3L/8$ from prop, $\theta_{\text{prop}}=wL^3/(48EI)$, $\delta_{\max}\approx wL^4/(185EI)$ ($0.00542,wL^4/EI$) at $0.4215L$ from prop.
- **Fixed-fixed (central $P$):** $M_{\text{end}}=PL/8$, $M_{\text{mid}}=+PL/8$, $\delta_{\max}=PL^3/(192EI)$.
- **Fixed-fixed (uniform $w$):** $M_{\text{end}}=wL^2/12$, $M_{\text{mid}}=+wL^2/24$, $\delta_{\max}=wL^4/(384EI)$.
- **Fixed-fixed (off-centre $P$ at $a,b$):** $M_A=Pab^2/L^2$, $M_B=Pa^2b/L^2$, $M_{\text{load}}=+2Pa^2b^2/L^3$.
- **Two equal continuous spans ($L$ each, uniform $w$):** $R_B=5wL/4$, $R_A=R_C=3wL/8$, $M_B=-wL^2/8$.
- **Three-moment equation (constant $EI$, rigid supports, hogging negative):**

$$M_AL_1 + 2M_B(L_1+L_2) + M_CL_2 = -\frac{6A_1\bar a_1}{L_1} - \frac{6A_2\bar b_2}{L_2}$$

Load terms: $6A\bar a/L = wL^3/4$ (uniform), $3PL^2/8$ (central load $P$).

### Energy, impact, shear deflection, and buckling

$$U_{\text{bending}}=\int\frac{M^2}{2EI},dx, \qquad \Delta_i=\frac{\partial U}{\partial P_i}=\int\frac{M}{EI}\frac{\partial M}{\partial P_i},dx, \qquad \delta_{\text{spring}}=\frac{8PD^3N}{Gd^4}$$

$$\Delta_{\max}=\Delta_{\text{st}}\left(1+\sqrt{1+\frac{2h}{\Delta_{\text{st}}}}\right), \qquad n=\frac{\Delta_{\max}}{\Delta_{\text{st}}}, \qquad \sigma_{\max}=n,\sigma_{\text{st}}$$

- **Shear deflection (rectangular cantilever, end load):** $\delta_s=6PL/(5GA)$; $\delta_s/\delta_b=0.3(E/G)(h/L)^2$.
- **Euler buckling link:** $EI,v''+Pv=0 \Rightarrow P_{\text{cr}}=\pi^2EI/L^2$.

## 3. Worked answers

**1. Simple beam with off-centre load.** Given: $L=6\text{ m}$, $P=24\text{ kN}$ at $a=2\text{ m}$ ($b=4\text{ m}$), $EI=20{,}000\text{ kN}\cdot\text{m}^2$. Find $\theta_A$, $\theta_B$, $v_{\text{load}}$, $v_{\max}$.

- $R_A=24(4)/6=16\text{ kN}$, $R_B=8\text{ kN}$
- $\theta_A=-\dfrac{24(4)(36-16)}{6(6)(20{,}000)}=\boxed{-0.002667\text{ rad}}$, $\theta_B=\dfrac{24(2)(36-4)}{6(6)(20{,}000)}=\boxed{+0.002133\text{ rad}}$
- $v_{\text{load}}=-\dfrac{24(4)(16)}{3(6)(20{,}000)}=-0.004267\text{ m}=\boxed{-4.27\text{ mm}}$
- $c=2\text{ m}$; $x_m=\sqrt{(36-4)/3}=3.266\text{ m}$ from $B$ ($2.734\text{ m}$ from $A$)
- $v_{\max}=-\dfrac{24(2)(32)^{3/2}}{9\sqrt{3}(6)(20{,}000)}=-0.004645\text{ m}=\boxed{-4.65\text{ mm}}$

**2. Overhanging beam with tip load (superposition).** Given: $L=4\text{ m}$, overhang $a=1.5\text{ m}$, tip load $P=10\text{ kN}$, $EI=8{,}000\text{ kN}\cdot\text{m}^2$. Find $\theta_A$, $\theta_B$, $\delta_{\text{mid}}$, $\delta_C$.

- $M_B=Pa=10(1.5)=15\text{ kN}\cdot\text{m}$ (hogging)
- $\theta_A=\dfrac{15(4)}{6(8{,}000)}=\boxed{0.001250\text{ rad}}$, $\theta_B=\dfrac{15(4)}{3(8{,}000)}=\boxed{0.002500\text{ rad}}$
- $\delta_{\text{mid}}=\dfrac{15(16)}{16(8{,}000)}=0.001875\text{ m}=\boxed{1.88\text{ mm upward}}$
- $\delta_C=0.0025(1.5)+\dfrac{10(1.5)^3}{3(8{,}000)}=0.003750+0.001406=0.005156\text{ m}=\boxed{5.16\text{ mm downward}}$

**3. Size a simple beam for a deflection limit.** Given: steel beam, $L=5\text{ m}$, $w=8\text{ kN/m}$ plus central $P=20\text{ kN}$, $\delta_{\text{all}}=L/360$, $E=200\text{ GPa}$. Find minimum $I$.

- $\delta_{\text{all}}=5000/360=13.889\text{ mm}=0.013889\text{ m}$
- $EI,\delta=\dfrac{5(8)(625)}{384}+\dfrac{20(125)}{48}=65.104+52.083=117.188\text{ kN}\cdot\text{m}^3$
- $EI=117.188/0.013889=8{,}437.5\text{ kN}\cdot\text{m}^2$
- $I=\dfrac{8{,}437.5\text{ kN}\cdot\text{m}^2}{200\times10^6\text{ kN/m}^2}=4.219\times10^{-5}\text{ m}^4=\boxed{4{,}219\text{ cm}^4}$ ($4.22\times10^7\text{ mm}^4$)

**4. Propped cantilever under uniform load.** Given: $L=6\text{ m}$, $w=20\text{ kN/m}$, $EI=60{,}000\text{ kN}\cdot\text{m}^2$. Find $R_B$, $R_A$, $M_A$, $v_{\max}$.

- $R_B=\dfrac{3(20)(6)}{8}=\boxed{45.0\text{ kN}}$, $R_A=120-45=\boxed{75.0\text{ kN}}$
- $M_A=\dfrac{20(36)}{8}=\boxed{90.0\text{ kN}\cdot\text{m (hogging)}}$
- $v_{\max}=\dfrac{0.005416(20)(1296)}{60{,}000}=0.002340\text{ m}=\boxed{2.34\text{ mm downward}}$

**5. Two-span continuous beam (three-moment equation).** Given: three simple supports $A,B,C$, $L_1=6\text{ m}$, $L_2=4\text{ m}$, $w=10\text{ kN/m}$. Find $M_B$, $R_A$, $R_B$, $R_C$.

- $M_A=M_C=0$; $2M_B(6+4)=-\dfrac{10(6)^3}{4}-\dfrac{10(4)^3}{4}=-540-160=-700\text{ kN}\cdot\text{m}^2$
- $M_B=-700/20=\boxed{-35.0\text{ kN}\cdot\text{m}}$
- $R_A=30-\dfrac{35}{6}=\boxed{24.17\text{ kN}}$, $R_C=20-\dfrac{35}{4}=\boxed{11.25\text{ kN}}$
- $R_B=100-24.17-11.25=\boxed{64.58\text{ kN}}$

**6. Falling weight (impact) on a simple steel beam.** Given: $W=250\text{ N}$ dropped $h=50\text{ mm}$ onto midpoint, $L=1{,}500\text{ mm}$, $40\times60\text{ mm}$ section, $E=200{,}000\text{ MPa}$. Find $\Delta_{\max}$, $\sigma_{\max}$.

- $I=40(60)^3/12=7.2\times10^5\text{ mm}^4$, $S=40(60)^2/6=2.4\times10^4\text{ mm}^3$
- $\Delta_{\text{st}}=\dfrac{250(1500)^3}{48(200{,}000)(7.2\times10^5)}=0.1221\text{ mm}$, $\sigma_{\text{st}}=\dfrac{250(1500)/4}{24{,}000}=3.906\text{ MPa}$
- $n=1+\sqrt{1+\dfrac{2(50)}{0.1221}}=1+\sqrt{819.9}=29.64$
- $\Delta_{\max}=29.64(0.1221)=\boxed{3.62\text{ mm}}$, $\sigma_{\max}=29.64(3.906)=\boxed{115.8\text{ MPa}}$

## 4. Traps

- **Maximum deflection vs. maximum moment:** Under an off-centre load, $\delta_{\max}$ occurs where $\theta=0$ in the longer segment, never under the load. Using $\delta_{\text{load}}$ underestimates $\delta_{\max}$ (by 8% in Problem 1).
- **Units of $EI$:** Mixing $\text{kN}\cdot\text{m}^2$ with $\text{mm}$ or $\text{N}$ causes a factor of $10^3$ to $10^9$ error. Convert to one matching pair first; sensible deflections stay well below $L/100$.
- **Sign convention split:** With $v$ up and sagging $M$ positive, $EI,v''=M$; texts taking $y$ down write $EI,y''=-M$. Compare signs only within one convention.
- **Cantilever load at $a<L$:** Deflection under the load is $Pa^3/(3EI)$, while free-end deflection is $Pa^2(3L-a)/(6EI)$ because the unloaded outer length stays straight.
- **Slope units:** Formulas output radians; multiply by $180/\pi$ only when degrees are asked.
- **Depth scaling ($h^3$ vs. $h^2$):** Deflection scales with $h^{-3}$ and stress with $h^{-2}$; doubling depth divides deflection by 8 and stress by 4.
- **Superposition limits:** Maxima add only when they occur at the same point on the same supports. Superposition fails for buckling and large deflections.
- **Overhang rotation:** Tip deflection equals $\theta_Ba + Pa^3/(3EI)$; dropping $\theta_Ba$ misses most of the drop (3.75 mm of 5.16 mm in Problem 2), and the main span lifts up.
- **Moment-area deviation:** $t_{B/A}$ is measured from the tangent at $A$, not from the undeflected axis, and $t_{B/A}\ne t_{A/B}$.
- **Continuous beam reactions:** An interior support carries more than its tributary share ($5wL/4$ for two equal spans, not $wL$).
- **Fixed-fixed off-centre moments:** The support nearer the load takes the larger end moment ($Pab^2/L^2 > Pa^2b/L^2$ when $a<b$).
- **Castigliano dummy load:** Set $Q=0$ only after differentiating $M$ with respect to $Q$.
- **Impact height:** $h$ is free fall before contact. Suddenly applied load ($h=0$) gives $n=2$, not $n=1$.
- **Non-uniform $EI$ and deep beams:** Standard tables assume constant $EI$ and slender spans ($L/h\gtrsim10$). Stepped beams need moment-area or Macaulay with local $EI$; deep beams need $\delta_s$.
