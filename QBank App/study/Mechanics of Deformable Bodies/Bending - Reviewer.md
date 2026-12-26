---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Beams & bending"
drill: def-bending
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - bending
  - shear-moment-diagram
  - flexure-formula
  - section-modulus
---

# Bending - Reviewer

> [!abstract] What this lesson asks for
> - Find reactions, shear and moment diagrams, zero-shear and inflection points, and governing $|M_{\max}|$ for simple, cantilever, and overhanging beams.
> - Compute flexural stress $\sigma=My/I$ and size circular, rectangular, hollow, I, and T sections via $S=I/c$, including self-weight when stated.
> - Solve section scaling ratios, beams of uniform strength, cast-iron T-beams with unequal tension/compression limits, composite beams, unsymmetric bending, curved beams, and plastic moment $M_p$.

Full treatment, derivations, and worked steps: [[Bending]].

## 1. Terms

- **Beam and supports:** A slender member carrying transverse loads by bending. Statically determinate beams are **simply supported** (pin and roller), **cantilever** (one fixed end, one free), and **overhanging** (simple span extending past a support). Fixed-fixed, propped cantilever, and continuous beams are statically indeterminate.
- **Internal shear ($V$) and bending moment ($M$):** Transverse force and internal couple on a cut section. Positive $V$ pushes the left face up and right face down (clockwise on the element). Positive $M$ bends concave upward (**sagging**: top in compression, bottom in tension); negative $M$ (**hogging**) reverses this.
- **Inflection point:** Point where $M=0$ and changes sign, reversing curvature between sagging and hogging.
- **Neutral axis (NA):** Line of zero longitudinal strain and stress across a section. In a straight, homogeneous, elastic beam under pure bending, the NA passes through the **centroid**.
- **Section modulus ($S$ or $Z$):** $S=I/c$ ($\text{mm}^3$ or $\text{in.}^3$), where $I$ is the centroidal second moment of area and $c$ is the extreme-fibre distance. Bending capacity scales with $S$, not area.
- **Beam of uniform strength:** A beam whose cross-section tapers so extreme-fibre stress equals $\sigma_{\text{allow}}$ at every section.
- **Composite beam and modular ratio ($n$):** Two bonded materials with different moduli $E_1, E_2$. Strain stays linear across depth; stress jumps by $n=E_2/E_1$ at the interface.
- **Unsymmetric bending:** Moment vector not along a principal axis. The NA still passes through the centroid, but tilts away from the load plane and causes sideways deflection.
- **Curved beam (Winkler-Bach):** Initially curved member (hook, punch-press frame, chain link) where shorter inner fibres strain more than outer fibres. Stress is hyperbolic and the NA shifts inward ($R_n < R$).
- **Yield moment ($M_Y$), plastic moment ($M_p$), shape factor ($f$):** $M_Y=\sigma_Y S$ marks first outer-fibre yield; $M_p=\sigma_Y Z$ marks full-section yielding (a **plastic hinge**); $f=M_p/M_Y=Z/S$.

![[3.4-01-beam-types-sign-convention.png|420]]
*Statically determinate beam types and positive sign convention for $V$ and $M$. Hibbeler Ch. 6; Pytel and Singer Ch. 4.*

> [!tip] Quick fact Matched unit pairs for $\sigma=M/S$: $M$ in $\text{N}\cdot\text{mm}$ with $S$ in $\text{mm}^3$ gives $\text{MPa}$ ($\text{kN}\cdot\text{m}\times 10^6$). In US units, $\text{lb}\cdot\text{in.}$ with $\text{in.}^3$ gives $\text{psi}$ ($\text{lb}\cdot\text{ft}\times 12$).

## 2. Formulas

Symbols: $V$ shear, $M$ moment, $w$ load per unit length, $\gamma$ unit weight, $I$ second moment of area about NA, $S$ section modulus, $c$ extreme-fibre distance, $\rho$ curvature radius, $E$ elastic modulus, $n$ modular ratio, $R, R_n, R_i, R_o$ curved-beam radii, $Z$ plastic modulus.

### Shear and moment diagrams

$$\frac{dV}{dx}=-w, \qquad \frac{dM}{dx}=V, \qquad \Delta V=-\int w,dx, \qquad \Delta M=\int V,dx$$

![[3.4-06-standard-load-shapes.png|420]]
*Qualitative shear and moment diagram shapes for standard loads on a simply supported beam. Hibbeler Ch. 6.*

| Beam and load (span $L$) | $M_{\max}$ | Where |
| :---- | :---- | :---- |
| Simple, central load $P$ | $PL/4$ | Midspan |
| Simple, uniform load $w$ | $wL^2/8$ | Midspan |
| Cantilever, end load $P$ | $PL$ | Fixed wall |
| Cantilever, uniform load $w$ | $wL^2/2$ | Fixed wall |
| Fixed-fixed, central load $P$ | $PL/8$ | Walls and midspan |
| Fixed-fixed, uniform load $w$ | $wL^2/12$ | Fixed walls |

Self-weight: $w=\gamma A$. Fixing both ends under a central load cuts $M_{\max}$ from $PL/4$ to $PL/8$, doubling load capacity.

### Flexure formula and section properties

![[3.4-07-bending-strain-stress.png|420]]
*Linear strain and bending stress across a straight beam section. Hibbeler Ch. 6; Khurmi Fig. 5.4, p. 128.*

$$\frac{M}{I}=\frac{\sigma}{y}=\frac{E}{\rho}, \qquad \sigma=-\frac{My}{I}, \qquad \sigma_{\max}=\frac{Mc}{I}=\frac{M}{S}, \qquad S=\frac{I}{c}$$

$$\bar{y}=\frac{\sum A_i y_i}{\sum A_i}, \qquad I=\sum\left(\bar{I}_i+A_i d_i^2\right), \qquad k=\sqrt{\frac{I}{A}}$$

![[3.4-09-section-modulus-shapes.png|420]]
*Common cross-sections with neutral axes, $I$, and $S$. Khurmi Table 5.1, pp. 130-134; Hibbeler Appendix.*

| Section | $I$ about NA | $S=I/c$ |
| :---- | :---- | :---- |
| Rectangle ($b\times h$, $h$ in bending plane) | $bh^3/12$ | $bh^2/6$ |
| Square ($a$, flat sides) | $a^4/12$ | $a^3/6$ |
| Square on diagonal | $a^4/12$ | $a^3/(6\sqrt{2})=0.1179a^3$ |
| Solid circle ($d$) | $\pi d^4/64$ | $\pi d^3/32=0.0982d^3$ |
| Hollow circle ($D, d$) | $\pi(D^4-d^4)/64$ | $\pi(D^4-d^4)/(32D)$ |
| Triangle (base $b$, height $h$) | $bh^3/36$ | $bh^2/24$ (apex), $bh^2/12$ (base) |
| Ellipse (semi-axes $a$ depth, $b$ width) | $\pi a^3 b/4$ | $\pi a^2 b/4$ |
| I-section (depth $H$, flange $b$, web $t$, clear web $h$) | $[bH^3-(b-t)h^3]/12$ | $I/(H/2)$ |

Scaling: doubling $h$ gives $4S$; doubling $b$ gives $2S$; doubling $d$ gives $8S$; rotating a square $45^\circ$ multiplies stress by $\sqrt{2}=1.414$; a square is $18\%$ stronger than an equal-area circle.

### Uniform strength, composite, unsymmetric, curved, and plastic bending

- **Uniform-strength cantilever (end load $P$, $x$ from tip):** constant $b$: $h=\sqrt{6Px/(b\sigma_{\text{allow}})}$ (parabolic, $2/3$ prismatic volume); constant $h$: $b=6Px/(h^2\sigma_{\text{allow}})$ (triangular plan).
- **Composite beam:** widen material 2 by $n=E_2/E_1$ (depth unchanged), find $\bar{y}$ and $I_{\text{tr}}$, then $\sigma_1=-My/I_{\text{tr}}$ and $\sigma_2=-nMy/I_{\text{tr}}$.
- **Unsymmetric bending (principal axes $z,y$, moment angle $\theta$ from $z$):** $M_z=M\cos\theta$, $M_y=M\sin\theta$, $\sigma=-M_z y/I_z+M_y z/I_y$, $\tan\alpha=(I_z/I_y)\tan\theta$.
- **Curved beam (Winkler-Bach, $M$ about centroidal axis $R$):**

![[3.4-15-curved-beam-stress.png|420]]
*Curved-beam radii and hyperbolic stress distribution compared with straight-beam bending. Khurmi Fig. 5.8, p. 137; Hibbeler Ch. 6.*

$$e=R-R_n, \qquad \sigma_{bi}=\frac{My_i}{AeR_i}\ (y_i=R_n-R_i), \qquad \sigma_{bo}=\frac{My_o}{AeR_o}\ (y_o=R_o-R_n)$$

- Rectangle ($h$): $R=R_i+h/2$, $R_n=h/\ln(R_o/R_i)$. Circle ($d$): $R=R_i+d/2$, $R_n=(\sqrt{R_o}+\sqrt{R_i})^2/4$.
- Trapezoid ($b_i$ inside, $b_o$ outside): $R=R_i+\dfrac{h(b_i+2b_o)}{3(b_i+b_o)}$, $R_n=\dfrac{(b_i+b_o)h/2}{\frac{b_i R_o-b_o R_i}{h}\ln\frac{R_o}{R_i}-(b_i-b_o)}$. Direct load $W$ adds $\sigma_d=W/A$.
- **Plastic bending:** $M_Y=\sigma_Y S$, $M_p=\sigma_Y Z$, $f=Z/S$. Rectangle: $Z=bh^2/4$, $f=1.5$, partial yield $M=M_Y[\frac{3}{2}-\frac{1}{2}(y_Y/c)^2]$. Circle: $Z=d^3/6$, $f=1.70$. Thin tube: $f=1.27$. Rolled I-beam: $f\approx 1.1$ to $1.2$.

## 3. Worked answers

### 1. Overhanging beam: max moments and inflection point

Given: Pin at $A$ ($x=0$), roller at $B$ ($x=6\text{ m}$), overhang to $x=9\text{ m}$; $w=10\text{ kN/m}$ on $0$ to $6\text{ m}$; $P=15\text{ kN}$ down at $x=9\text{ m}$.

- $R_B=[10(6)(3)+15(9)]/6=\boxed{52.5\text{ kN}}$; $R_A=60+15-52.5=\boxed{22.5\text{ kN}}$
- $V(x)=22.5-10x=0\implies x=2.25\text{ m}$
- $M_{\max}^+=22.5(2.25)-5(2.25)^2=\boxed{25.31\text{ kN}\cdot\text{m}}$ (at $x=2.25\text{ m}$)
- $M_B=22.5(6)-5(6)^2=\boxed{-45.0\text{ kN}\cdot\text{m}}$ (governs $|M_{\max}|$; check $M(9)=-45+15(3)=0$)
- Inflection ($M=0$): $22.5x-5x^2=0\implies x=\boxed{4.50\text{ m}}$

### 2. Pump-lever rocking shaft diameter (Khurmi Ex. 5.6, p. 135)

Given: Simple span $950\text{ mm}$; $25\text{ kN}$ at $C$ ($150\text{ mm}$ from $A$), $35\text{ kN}$ at $D$ ($200\text{ mm}$ from $B$); $\sigma_{\text{allow}}=100\text{ MPa}$.

- $R_B=[25(150)+35(750)]/950=31.58\text{ kN}$; $R_A=60-31.58=28.42\text{ kN}$
- $M_C=28.42\times 10^3(150)=4.263\times 10^6\text{ N}\cdot\text{mm}$; $M_D=31.58\times 10^3(200)=6.316\times 10^6\text{ N}\cdot\text{mm}$ (governs)
- $d=\left(\dfrac{32(6.316\times 10^6)}{\pi(100)}\right)^{1/3}=\boxed{86.3\text{ mm}}$ (standard: $90\text{ mm}$)

### 3. Timber beam with self-weight

Given: $b=150\text{ mm}$, $h=300\text{ mm}$, simple span $L=5\text{ m}$, midspan $P=12\text{ kN}$, $\gamma=7.5\text{ kN/m}^3$.

- $w=\gamma A=7500(0.15)(0.30)=337.5\text{ N/m}$
- $M_{\max}=\dfrac{12,000(5)}{4}+\dfrac{337.5(5)^2}{8}=15,000+1054.7=16,054.7\text{ N}\cdot\text{m}$
- $S=150(300)^2/6=2.25\times 10^6\text{ mm}^3$
- $\sigma_{\max}=\dfrac{16.0547\times 10^6\text{ N}\cdot\text{mm}}{2.25\times 10^6\text{ mm}^3}=\boxed{7.14\text{ MPa}}$ (without weight: $6.67\text{ MPa}$; weight adds $\boxed{7.0\%}$)

### 4. Cast-iron T-beam: sagging vs. hogging

Given: Top flange $120\times 20\text{ mm}$, stem $20\times 140\text{ mm}$ ($H=160\text{ mm}$); $\sigma_t=40\text{ MPa}$, $\sigma_c=120\text{ MPa}$.

- $\bar{y}=\dfrac{2400(150)+2800(70)}{5200}=106.92\text{ mm}$ (from bottom); $c_{\text{top}}=160-106.92=53.08\text{ mm}$
- $I=\dfrac{120(20)^3}{12}+2400(43.08)^2+\dfrac{20(140)^3}{12}+2800(36.92)^2=12.924\times 10^6\text{ mm}^4$
- Sagging (bottom tension): $M_t=40(12.924\times 10^6)/106.92=4.835\text{ kN}\cdot\text{m}$, $M_c=120(12.924\times 10^6)/53.08=29.22\text{ kN}\cdot\text{m}\implies M^+=\boxed{4.83\text{ kN}\cdot\text{m}}$
- Hogging (top tension): $M_t=40(12.924\times 10^6)/53.08=9.740\text{ kN}\cdot\text{m}$, $M_c=120(12.924\times 10^6)/106.92=14.50\text{ kN}\cdot\text{m}\implies M^-=\boxed{9.74\text{ kN}\cdot\text{m}}$

### 5. Composite timber-steel beam

Given: Timber $100\times 200\text{ mm}$ ($E_w=10\text{ GPa}$, $\sigma_{w,\text{all}}=10\text{ MPa}$), bottom steel plate $80\times 10\text{ mm}$ ($E_s=200\text{ GPa}$, $\sigma_{s,\text{all}}=140\text{ MPa}$); $M=12\text{ kN}\cdot\text{m}$ sagging.

- $n=200/10=20$; transformed steel width $b_{s,\text{tr}}=20(80)=1600\text{ mm}$
- $\bar{y}=\dfrac{16,000(5)+20,000(110)}{36,000}=63.33\text{ mm}$; $c_{w,\text{top}}=210-63.33=146.67\text{ mm}$
- $I_{\text{tr}}=\dfrac{1600(10)^3}{12}+16,000(58.33)^2+\dfrac{100(200)^3}{12}+20,000(46.67)^2=164.8\times 10^6\text{ mm}^4$
- $\sigma_{w,\max}=\dfrac{12\times 10^6(146.67)}{164.8\times 10^6}=\boxed{10.68\text{ MPa}}$ (C); $\sigma_{s,\max}=20\dfrac{12\times 10^6(63.33)}{164.8\times 10^6}=\boxed{92.2\text{ MPa}}$ (T)
- $M_w=10(164.8\times 10^6)/146.67=11.24\text{ kN}\cdot\text{m}$, $M_s=140(164.8\times 10^6)/[20(63.33)]=18.21\text{ kN}\cdot\text{m}\implies M_{\text{allow}}=\boxed{11.24\text{ kN}\cdot\text{m}}$

### 6. Curved punch-press frame (Khurmi Ex. 5.10, pp. 140-142)

Given: Trapezoid $b_i=18\text{ mm}$, $b_o=6\text{ mm}$, $h=40\text{ mm}$, $R_i=25\text{ mm}$ ($R_o=65\text{ mm}$); $W=5000\text{ N}$ tension at $x=100+R$ from centroidal axis.

- $A=\frac{1}{2}(18+6)(40)=480\text{ mm}^2$; $R=25+\dfrac{40(18+12)}{3(24)}=41.67\text{ mm}$
- $R_n=\dfrac{480}{\frac{18(65)-6(25)}{40}\ln\frac{65}{25}-12}=38.82\text{ mm}$; $e=41.67-38.82=2.849\text{ mm}$
- $M=5000(141.67)=708,333\text{ N}\cdot\text{mm}$; $\sigma_d=5000/480=10.42\text{ MPa}$ (T)
- $\sigma_{bi}=\dfrac{708,333(13.82)}{480(2.849)(25)}=286.3\text{ MPa}$ (T); $\sigma_{bo}=\dfrac{708,333(26.18)}{480(2.849)(65)}=208.6\text{ MPa}$ (C)
- $\sigma_{\text{in}}=10.42+286.3=\boxed{296.7\text{ MPa}\text{ (T)}}$; $\sigma_{\text{out}}=10.42-208.6=\boxed{-198.2\text{ MPa}\text{ (C)}}$ [^1]

## 4. Traps

- **Maximum moment occurs where $V=0$:** Do not assume $|M_{\max}|$ sits under a point load; on overhanging beams, the negative moment at the support often governs.
- **Unit mismatch in $\sigma=M/S$:** Convert $\text{kN}\cdot\text{m}\to\text{N}\cdot\text{mm}$ ($\times 10^6$) or $\text{lb}\cdot\text{ft}\to\text{lb}\cdot\text{in.}$ ($\times 12$) before dividing by $S$.
- **Swapped $b$ and $h$ in $S=bh^2/6$:** $h$ is always in the plane of bending. "Bends about an axis parallel to the $25\text{ mm}$ face" gives $b=25\text{ mm}$ and $h=50\text{ mm}$.
- **Strength scales with $S$, not area:** Doubling $h$ quadruples moment capacity; turning a square $45^\circ$ keeps $I$ fixed but raises $c$ by $\sqrt{2}$, cutting capacity by $1/\sqrt{2}$.
- **Yield vs. ultimate basis and self-weight:** Apply the factor of safety to the named strength ($S_y/N$ or $S_u/N$), and add $w=\gamma A$ whenever unit weight is stated.
- **Unsymmetric sections and moment sign:** Compute the centroid first (never mid-depth for T or L sections); check both fibres when $\sigma_t\neq\sigma_c$, since hogging flips the tension side.
- **Composite beam transformation:** Scale only the **width** by $n=E_2/E_1$ (never the depth), and multiply the transformed-section stress in material 2 by $n$.
- **Unsymmetric bending tilt:** $\tan\alpha=(I_z/I_y)\tan\theta$, so the NA tilts farther from the strong axis than the load plane whenever $I_z\neq I_y$.
- **Curved-beam precision and moment arm:** Take $M$ about the **centroidal** axis (not the NA), keep at least four significant figures in $R_n$ since $e=R-R_n$ is small, and note that inside tension holds when $M$ straightens the curve.
- **Scope limits:** Past $M_Y$, $\sigma=My/I$ fails (use $M_p=\sigma_Y Z$). Passing bending does not check transverse shear or deflection.

[^1]: Khurmi pp. 140-142 rounds $e$ to $2.84\text{ mm}$ (exact $2.849\text{ mm}$) and $y_i$ to $13.83\text{ mm}$, printing $297.82\text{ MPa}$ (T) and $-198.78\text{ MPa}$ (C), a $0.4\%$ difference at the inside fibre.
