---
type: drill-set
generated: drill_to_md
drill: def-stress-and-strain-transformation
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Stress and Strain Transformation"
companion: "[[Stress and Strain Transformation - Reviewer]]"
tags:
  - drill
---
# Stress and Strain Transformation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Stress and Strain Transformation - Reviewer]].

## Formulas from memory

> [!question]- SSTF1. Plane-stress transformation equations for $\sigma_{x'}$, $\tau_{x'y'}$, and $\sigma_{y'}$ on a plane rotated counterclockwise by $\theta$
> $$\sigma_{x'} = \frac{\sigma_x+\sigma_y}{2} + \frac{\sigma_x-\sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta$$ $$\tau_{x'y'} = -\frac{\sigma_x-\sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta$$ and $\sigma_{y'} = \sigma_x + \sigma_y - \sigma_{x'}$.

> [!question]- SSTF2. Normal stress $\sigma_\theta$ and shear stress $\tau_\theta$ on an inclined plane of an axial bar (normal at angle $\theta$ to the bar axis)
> $$\sigma_\theta = \sigma\cos^2\theta, \qquad \tau_\theta = \frac{\sigma}{2}\sin 2\theta$$ where $\sigma = P/A$ and $\tau_{\max} = \sigma/2$ at $\theta = 45^\circ$.

> [!question]- SSTF3. In-plane principal stresses $\sigma_1, \sigma_2$ and Mohr's circle centre $C$ and radius $R$
> $$\sigma_{1,2} = C \pm R = \frac{\sigma_x+\sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2 + \tau_{xy}^2}$$ with $C = \frac{\sigma_x+\sigma_y}{2}$ and $R = \sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2 + \tau_{xy}^2}$.

> [!question]- SSTF4. Principal plane orientation ($\tan 2\theta_p$) and maximum in-plane shear stress ($\tau_{\max}$)
> $$\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x-\sigma_y}, \qquad \tau_{\max} = R = \frac{\sigma_1-\sigma_2}{2}$$ occurring on planes at $\theta_s = \theta_p \pm 45^\circ$ with normal stress $\sigma_{\text{avg}} = (\sigma_x+\sigma_y)/2$.

> [!question]- SSTF5. Absolute maximum shear stress $\tau_{\text{abs}}$ for a 3D or plane-stress state
> $$\tau_{\text{abs}} = \frac{\sigma_{\max}-\sigma_{\min}}{2}$$ using all three signed principal stresses (including $\sigma_3 = 0$ for plane stress).

> [!question]- SSTF6. Plane-strain transformation for $\varepsilon_{x'}$ and $\gamma_{x'y'}/2$, plus principal strains $\varepsilon_{1,2}$ and $\gamma_{\max}$
> $$\varepsilon_{x'} = \frac{\varepsilon_x+\varepsilon_y}{2} + \frac{\varepsilon_x-\varepsilon_y}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta$$ $$\varepsilon_{1,2} = \frac{\varepsilon_x+\varepsilon_y}{2} \pm \sqrt{\left(\frac{\varepsilon_x-\varepsilon_y}{2}\right)^2 + \left(\frac{\gamma_{xy}}{2}\right)^2}$$ and $\gamma_{\max} = 2R = \varepsilon_1 - \varepsilon_2$.

> [!question]- SSTF7. Generalized Hooke's law in plane stress (strains from stresses, out-of-plane strain $\varepsilon_z$, and inverse stresses from strains)
> $$\varepsilon_x = \frac{\sigma_x-\nu\sigma_y}{E}, \quad \varepsilon_z = -\frac{\nu}{E}(\sigma_x+\sigma_y), \quad \gamma_{xy} = \frac{\tau_{xy}}{G}$$ Inverse: $$\sigma_x = \frac{E}{1-\nu^2}(\varepsilon_x+\nu\varepsilon_y), \quad \sigma_y = \frac{E}{1-\nu^2}(\varepsilon_y+\nu\varepsilon_x), \quad G = \frac{E}{2(1+\nu)}$$.

> [!question]- SSTF8. Rectangular ($45^\circ$) strain rosette reduction formulas for $\varepsilon_x$, $\varepsilon_y$, and $\gamma_{xy}$ from gages $a(0^\circ), b(45^\circ), c(90^\circ)$
> $$\varepsilon_x = \varepsilon_a, \qquad \varepsilon_y = \varepsilon_c, \qquad \gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$$.

> [!question]- SSTF9. Delta ($60^\circ$) strain rosette reduction formulas for $\varepsilon_x$, $\varepsilon_y$, and $\gamma_{xy}$ from gages $a(0^\circ), b(60^\circ), c(120^\circ)$
> $$\varepsilon_x = \varepsilon_a, \qquad \varepsilon_y = \frac{2(\varepsilon_b+\varepsilon_c)-\varepsilon_a}{3}, \qquad \gamma_{xy} = \frac{2(\varepsilon_b-\varepsilon_c)}{\sqrt{3}}$$.

> [!question]- SSTF10. Maximum normal stress (Rankine) and maximum shear stress (Tresca / Guest) failure criteria
> Rankine: $\sigma_1 = S_u/N$ (brittle) or $S_y/N$. Tresca (ductile): $\sigma_{\max}-\sigma_{\min} = S_y/N$ (equivalently $\tau_{\text{abs}} = S_y/(2N)$, with $\sigma_3 = 0$ included).

> [!question]- SSTF11. Maximum distortion energy (von Mises) criterion in principal stresses and in $(\sigma_x, \sigma_y, \tau_{xy})$
> $$\sigma_{\text{vm}} = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2} = \frac{S_y}{N}$$ For shaft bending and torsion ($\sigma_y=0$): $\sqrt{\sigma^2 + 3\tau^2} = S_y/N$.

> [!question]- SSTF12. Equivalent twisting moment $T_e$, equivalent bending moment $M_e$, and von Mises equivalent moment $M_{\text{vm}}$ for a shaft under $M$ and $T$
> $$T_e = \sqrt{M^2+T^2} \quad \left(\tau_{\max} = \frac{16T_e}{\pi d^3}\right), \qquad M_e = \frac{1}{2}(M+T_e) \quad \left(\sigma_1 = \frac{32M_e}{\pi d^3}\right)$$ and $M_{\text{vm}} = \sqrt{M^2 + \frac{3}{4}T^2}$ with $\sigma_{\text{vm}} = \frac{32M_{\text{vm}}}{\pi d^3}$.


## Problems with fresh numbers

### SSTP1

A plane-stress element carries $\sigma_x = 110$ MPa, $\sigma_y = 60$ MPa, and $\tau_{xy} = 50$ MPa. Examine a plane whose normal $x'$ is rotated $\theta = 35^\circ$ counterclockwise from the $x$ axis.

> [!question]- Part 1. Find the transformed normal stress $\sigma_{x'}$ in MPa.
> **Hint**
>
> $\sigma_{x'} = \frac{\sigma_x+\sigma_y}{2} + \frac{\sigma_x-\sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta$
>
> **Work**
>
> $C = (110 + 60)/2 = 85.00$ MPa, $D = (110 - 60)/2 = 25.00$ MPa, $2\theta = 2(35^\circ)$. $\sigma_{x'} = 85.00 + (25.00)\cos(2\cdot35^\circ) + (50)\sin(2\cdot35^\circ) = 140.54$ MPa.
>
> **Answer:** $\sigma_{x'} = 140.54$ MPa

> [!question]- Part 2. Find the transformed shear stress $\tau_{x'y'}$ and perpendicular normal stress $\sigma_{y'}$ in MPa.
> **Hint**
>
> $\tau_{x'y'} = -D\sin 2\theta + \tau_{xy}\cos 2\theta$ and $\sigma_{y'} = \sigma_x + \sigma_y - \sigma_{x'}$
>
> **Work**
>
> $\tau_{x'y'} = -(25.00)\sin(2\cdot35^\circ) + (50)\cos(2\cdot35^\circ) = -6.39$ MPa; $\sigma_{y'} = 110 + (60) - (140.54) = 29.46$ MPa.
>
> **Answer:** $\tau_{x'y'} = -6.391$ MPa; $\sigma_{y'} = 29.46$ MPa

### SSTP2

A point on the free surface of a machine part is in plane stress with $\sigma_x = 100$ MPa, $\sigma_y = 50$ MPa, and $\tau_{xy} = 10$ MPa.

> [!question]- Part 1. Find the in-plane principal stresses $\sigma_1$ and $\sigma_2$ in MPa.
> **Hint**
>
> $C = (\sigma_x+\sigma_y)/2$, $R = \sqrt{((\sigma_x-\sigma_y)/2)^2 + \tau_{xy}^2}$, $\sigma_{1,2} = C \pm R$
>
> **Work**
>
> $C = 75.00$ MPa, $D = 25.00$ MPa, $R = \sqrt{(25.00)^2 + (10)^2} = 26.93$ MPa. $\sigma_1 = 75.00 + 26.93 = 101.93$ MPa, $\sigma_2 = 75.00 - 26.93 = 48.07$ MPa.
>
> **Answer:** $\sigma_1 = 101.93$ MPa; $\sigma_2 = 48.07$ MPa

> [!question]- Part 2. Find the maximum in-plane shear stress $\tau_{\max}$ and the absolute maximum shear stress $\tau_{\text{abs}}$ in MPa.
> **Hint**
>
> $\tau_{\max} = R$ and $\tau_{\text{abs}} = (\sigma_{\max}-\sigma_{\min})/2$ including $\sigma_3 = 0$
>
> **Work**
>
> $\tau_{\max} = R = 26.93$ MPa. Ranking $(\sigma_1, \sigma_2, 0)$ gives $\sigma_{\max} = 101.93$ MPa and $\sigma_{\min} = 0.00$ MPa, so $\tau_{\text{abs}} = (101.93 - (0.00))/2 = 50.96$ MPa.
>
> **Answer:** $\tau_{\max} = 26.93$ MPa; $\tau_{\text{abs}} = 50.96$ MPa

### SSTP3

A steel bar of cross-sectional area $A = 400\text{ mm}^2$ carries an axial tensile load $P = 95$ kN. Consider an inclined plane whose normal makes an angle $\theta = 50^\circ$ with the bar axis.

> [!question]- Part 1. Find the normal stress $\sigma_\theta$ and shear stress $\tau_\theta$ on the inclined plane in MPa.
> **Hint**
>
> $\sigma = P/A$, $\sigma_\theta = \sigma\cos^2\theta$, $\tau_\theta = (\sigma/2)\sin 2\theta$
>
> **Work**
>
> $\sigma = (95\times 10^3)/400 = 237.50$ MPa. $\sigma_\theta = (237.50)\cos^2(50^\circ) = 98.13$ MPa, $\tau_\theta = (237.50/2)\sin(2\cdot50^\circ) = 116.95$ MPa.
>
> **Answer:** $\sigma_\theta = 98.13$ MPa; $\tau_\theta = 116.95$ MPa

> [!question]- Part 2. Find the maximum shear stress $\tau_{\max}$ in the bar in MPa.
> **Hint**
>
> $\tau_{\max} = \sigma/2$ on planes at $45^\circ$
>
> **Work**
>
> $\tau_{\max} = 237.50/2 = 118.75$ MPa.
>
> **Answer:** $\tau_{\max} = 118.75$ MPa

### SSTP4

An overhung crank carries a tangential load $W = 23$ kN on the crank pin. The solid crankshaft has diameter $d = 100$ mm; the load acts at distance $x = 130$ mm from the bearing centre and at crank radius $y = 110$ mm from the shaft axis.

> [!question]- Part 1. Find the bending stress $\sigma_b$ and torsional shear stress $\tau$ at the outer surface of the shaft at the bearing centre in MPa.
> **Hint**
>
> $M = Wx$, $T = Wy$, $\sigma_b = 32M/(\pi d^3)$, $\tau = 16T/(\pi d^3)$
>
> **Work**
>
> $M = 23\times 10^3(130) = 2,990,000\text{ N}\cdot\text{mm}$, $T = 23\times 10^3(110) = 2,530,000\text{ N}\cdot\text{mm}$. $\sigma_b = 32(2,990,000)/(\pi\cdot 100^3) = 30.46$ MPa, $\tau = 16(2,530,000)/(\pi\cdot 100^3) = 12.89$ MPa.
>
> **Answer:** $\sigma_b = 30.46$ MPa; $\tau = 12.89$ MPa

> [!question]- Part 2. Find the maximum principal stress $\sigma_{\max}$ and maximum shear stress $\tau_{\max}$ at the bearing centre in MPa.
> **Hint**
>
> $\sigma_{\max} = \frac{\sigma_b}{2} + \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2}$, $\tau_{\max} = \frac{1}{2}\sqrt{\sigma_b^2 + 4\tau^2}$
>
> **Work**
>
> $\tau_{\max} = \frac{1}{2}\sqrt{(30.46)^2 + 4(12.89)^2} = 19.95$ MPa; $\sigma_{\max} = (30.46)/2 + 19.95 = 35.18$ MPa.
>
> **Answer:** $\sigma_{\max} = 35.18$ MPa; $\tau_{\max} = 19.95$ MPa

### SSTP5

A $45^\circ$ rectangular strain rosette mounted on a free surface ($E = 70$ GPa, $\nu = 0.30$) reads $\varepsilon_a = 400\ \mu$, $\varepsilon_b = 300\ \mu$, and $\varepsilon_c = -50\ \mu$ (where $1\ \mu = 10^{-6}$).

> [!question]- Part 1. Find the engineering shear strain $\gamma_{xy}$ in microstrain ($\mu$).
> **Hint**
>
> $\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$
>
> **Work**
>
> $\gamma_{xy} = 2(300) - (400) - (-50) = 250.0\ \mu$.
>
> **Answer:** $\gamma_{xy} = 250.0$ microstrain

> [!question]- Part 2. Find the principal strains $\varepsilon_1$ and $\varepsilon_2$ in microstrain ($\mu$).
> **Hint**
>
> $\varepsilon_{1,2} = \frac{\varepsilon_x+\varepsilon_y}{2} \pm \sqrt{\left(\frac{\varepsilon_x-\varepsilon_y}{2}\right)^2 + \left(\frac{\gamma_{xy}}{2}\right)^2}$
>
> **Work**
>
> $C = (400 + -50)/2 = 175.0\ \mu$, $R = \sqrt{((400 - (-50))/2)^2 + (250.0/2)^2} = 257.4\ \mu$. $\varepsilon_1 = 432.4\ \mu$, $\varepsilon_2 = -82.4\ \mu$.
>
> **Answer:** $\varepsilon_1 = 432.4$ microstrain; $\varepsilon_2 = -82.39$ microstrain

> [!question]- Part 3. Find the maximum principal stress $\sigma_1$ in MPa using plane-stress Hooke's law.
> **Hint**
>
> $\sigma_1 = \frac{E}{1-\nu^2}(\varepsilon_1 + \nu\varepsilon_2)$ with $E$ in MPa and strains in $10^{-6}$
>
> **Work**
>
> $\sigma_1 = \frac{ 70\times 10^3 }{1-0.3^2}(432.4 + 0.3(-82.4))\times 10^{-6} = 31.4$ MPa.
>
> **Answer:** $\sigma_1 = 31.36$ MPa

### SSTP6

A ductile steel component ($S_y = 240$ MPa) is in plane stress with in-plane principal stresses $\sigma_1 = 110$ MPa and $\sigma_2 = -70$ MPa (with $\sigma_3 = 0$).

> [!question]- Part 1. Find the factor of safety against yielding by the maximum shear stress theory (Tresca).
> **Hint**
>
> $N_{\text{Tresca}} = S_y/(\sigma_{\max}-\sigma_{\min})$ with $\sigma_3 = 0$ included
>
> **Work**
>
> Ranking $(110, -70, 0)$ gives $\sigma_{\max} = 110.0$ MPa and $\sigma_{\min} = -70.0$ MPa. $N_{\text{Tresca}} = 240/(110.0 - (-70.0)) = 1.33$.
>
> **Answer:** $N_{\text{Tresca}} = 1.333$

> [!question]- Part 2. Find the von Mises equivalent stress $\sigma_{\text{vm}}$ (in MPa) and the von Mises factor of safety $N_{\text{vm}}$.
> **Hint**
>
> $\sigma_{\text{vm}} = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}$ and $N_{\text{vm}} = S_y/\sigma_{\text{vm}}$
>
> **Work**
>
> $\sigma_{\text{vm}} = \sqrt{(110)^2 - (110)(-70) + (-70)^2} = 157.2$ MPa; $N_{\text{vm}} = 240/157.2 = 1.53$.
>
> **Answer:** $\sigma_{\text{vm}} = 157.2$ MPa; $N_{\text{vm}} = 1.527$

### SSTP7

A solid ductile steel shaft ($S_y = 280$ MPa, factor of safety $N = 3$) carries a bending moment $M = 2200\text{ N}\cdot\text{m}$ and a torque $T = 1200\text{ N}\cdot\text{m}$.

> [!question]- Part 1. Find the equivalent twisting moment $T_e$ and equivalent bending moment $M_e$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_e = \sqrt{M^2 + T^2}$ and $M_e = \frac{1}{2}(M + T_e)$
>
> **Work**
>
> $T_e = \sqrt{ 2200^2 + 1200^2 } = 2,506.0\text{ N}\cdot\text{m}$; $M_e = \frac{1}{2}(2200 + 2,506.0) = 2,353.0\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_e = 2,506.0$ N·m; $M_e = 2,353.0$ N·m

> [!question]- Part 2. Find the required shaft diameter $d$ in mm using the maximum shear stress theory (Tresca).
> **Hint**
>
> $\tau_{\text{all}} = S_y/(2N)$ and $d = \left(\frac{16\,T_e}{\pi\,\tau_{\text{all}}}\right)^{1/3}$ with $T_e$ in $\text{N}\cdot\text{mm}$
>
> **Work**
>
> $\tau_{\text{all}} = 280/(2\cdot3) = 46.67$ MPa. $d = \left(\frac{16(2,506.0\times 10^3)}{\pi(46.67)}\right)^{1/3} = 64.9$ mm.
>
> **Answer:** $d = 64.91$ mm


## Terms

> [!question]- SSTT1. Plane stress
> A stress state where all components with a $z$ subscript vanish ($\sigma_z = \tau_{xz} = \tau_{yz} = 0$), fully described by $(\sigma_x, \sigma_y, \tau_{xy})$ as on any unloaded free surface.

> [!question]- SSTT2. Principal planes and principal stresses
> The two perpendicular planes through a point where shear stress is zero; the normal stresses acting on them ($\sigma_1$ and $\sigma_2$) are the algebraic maximum and minimum normal stresses at that point.

> [!question]- SSTT3. Complementary shear stress
> The requirement from moment equilibrium on a differential element that shear stresses on perpendicular faces are equal in magnitude ($\tau_{xy} = \tau_{yx}$) and meet head-to-head or tail-to-tail at corners.

> [!question]- SSTT4. Mohr's circle for stress
> A graphical circle on $(\sigma, \tau)$ axes with centre $C = (\sigma_x+\sigma_y)/2$ and radius $R = \tau_{\max,\text{in-plane}}$ where a physical plane rotation $\theta$ maps to a diameter rotation $2\theta$ in the same sense.

> [!question]- SSTT5. Absolute maximum shear stress ($\tau_{\text{abs}}$)
> The largest shear stress across all 3D planes through a point, equal to the radius of the largest of the three principal Mohr's circles: $(\sigma_{\max}-\sigma_{\min})/2$ with $\sigma_3 = 0$ included in plane stress.

> [!question]- SSTT6. Plane strain
> A deformation state where all strain components in the $z$ direction are zero ($\varepsilon_z = \gamma_{xz} = \gamma_{yz} = 0$), occurring in long constrained bodies such as dams or thick restrained cylinders.

> [!question]- SSTT7. Engineering shear strain ($\gamma_{xy}$) vs. tensor shear strain ($\gamma_{xy}/2$)
> Engineering shear strain $\gamma_{xy}$ is the total change in right angle (in radians); half of it ($\gamma_{xy}/2$) is the tensor shear strain plotted on the vertical axis of Mohr's circle for strain.

> [!question]- SSTT8. Strain rosette
> An arrangement of three normal-strain gages at known angles at one point (typically $0^\circ/45^\circ/90^\circ$ rectangular or $0^\circ/60^\circ/120^\circ$ delta) used to determine $\varepsilon_x$, $\varepsilon_y$, and $\gamma_{xy}$.

> [!question]- SSTT9. Yield locus
> The boundary curve in the $(\sigma_1, \sigma_2)$ principal-stress plane separating safe elastic states (inside) from yielding states (on or outside): a square for Rankine, a hexagon for Tresca, and an ellipse for von Mises.

> [!question]- SSTT10. Equivalent twisting moment ($T_e$) and equivalent bending moment ($M_e$)
> Single effective moments for a shaft under combined $M$ and $T$: $T_e = \sqrt{M^2+T^2}$ produces the same maximum shear stress (Tresca, ductile shafts), while $M_e = \frac{1}{2}(M+T_e)$ produces the same maximum principal stress (Rankine, brittle shafts).


## Theory check

> [!question]- SSTC1. In plane stress ($\sigma_z = 0$), is the out-of-plane normal strain $\varepsilon_z$ also zero?
> No. Due to Poisson's effect, $\varepsilon_z = -\frac{\nu}{E}(\sigma_x+\sigma_y) = -\frac{\nu}{1-\nu}(\varepsilon_x+\varepsilon_y)$, which is non-zero whenever $\sigma_x + \sigma_y \ne 0$. Plane stress and plane strain are distinct states.

> [!question]- SSTC2. A thin-walled cylinder has outer-surface hoop stress 100 MPa and longitudinal stress 50 MPa. Why is the absolute maximum shear stress 50 MPa rather than 25 MPa?
> On the free outer surface, the third principal stress is $\sigma_3 = 0$. Because $\sigma_1$ and $\sigma_2$ have the same sign, the largest Mohr's circle spans from $0$ to $100$ MPa, giving $\tau_{\text{abs}} = (100-0)/2 = 50$ MPa, twice the in-plane value of 25 MPa.

> [!question]- SSTC3. What does Mohr's circle look like for (a) pure shear $\tau$ and (b) equal biaxial stress ($\sigma_x = \sigma_y = \sigma, \tau_{xy} = 0$)?
> (a) Pure shear is a circle centred at the origin with radius $\tau$, giving principal stresses $+\tau$ and $-\tau$ at $45^\circ$. (b) Equal biaxial stress shrinks Mohr's circle to a single point at $(\sigma, 0)$, so every plane has normal stress $\sigma$ and zero in-plane shear.

> [!question]- SSTC4. Why does $\sigma_x = E\varepsilon_x$ fail on a biaxially stressed free surface, and how much error does it cause in equal biaxial tension with $\nu = 0.3$?
> Transverse stress $\sigma_y$ induces lateral strain $-\nu\sigma_y/E$, so plane-stress Hooke's law requires $\sigma_x = \frac{E}{1-\nu^2}(\varepsilon_x+\nu\varepsilon_y)$. For equal biaxial stress, $\sigma = E\varepsilon/(1-\nu) = 1.43\,E\varepsilon$ at $\nu = 0.3$, so $E\varepsilon$ underestimates stress by 30%.

> [!question]- SSTC5. A $45^\circ$ rectangular rosette reads $\varepsilon_a = \varepsilon_b = \varepsilon_c = 300\ \mu$. What is the state of strain?
> $\gamma_{xy} = 2(300) - 300 - 300 = 0$ and $\varepsilon_x = \varepsilon_y = 300\ \mu$: an equal biaxial strain state whose Mohr's circle is a point, with normal strain $300\ \mu$ in every direction and zero in-plane shear strain.

> [!question]- SSTC6. Why is Rankine unsafe for ductile metals under opposite-sign principal stresses, and how do Tresca and von Mises compare in pure shear?
> Rankine ignores shear and allows much larger opposite-sign states than ductile metals can sustain before yielding. In pure shear, Tresca predicts yielding at $0.500\,S_y$ while von Mises predicts $0.577\,S_y$, so Tresca is conservative (up to 13.4% lower allowable shear stress) while von Mises matches ductile test data best.

> [!question]- SSTC7. What is the angle between the principal planes and the planes of maximum in-plane shear, and what normal stress acts on the maximum-shear planes?
> They are always $45^\circ$ apart on the element ($90^\circ$ apart on Mohr's circle). On the planes of maximum in-plane shear, the normal stress is not zero in general; it equals the average normal stress $\sigma_{\text{avg}} = (\sigma_x+\sigma_y)/2$.

> [!question]- SSTC8. For a shaft under bending $M$ and torque $T$, why is $M_e \le T_e$ always, and why are $M_e$ and $T_e$ not interchangeable?
> Because $M \le \sqrt{M^2+T^2} = T_e$, the average $M_e = \frac{1}{2}(M+T_e)$ never exceeds $T_e$ (equality holds only when $T=0$). They belong to different failure theories and stress formulas: $T_e$ pairs with 16 and allowable shear stress, whereas $M_e$ pairs with 32 and allowable tensile stress.
