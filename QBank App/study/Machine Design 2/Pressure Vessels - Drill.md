---
type: drill-set
generated: drill_to_md
drill: md2-pressure-vessels
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Pressure Vessels and Pipes (Khurmi Ch. 7-8; Llovido Sec. A)"
companion: "[[Pressure Vessels]]"
tags:
  - drill
---
# Pressure Vessels - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pressure Vessels]].

## Formulas from memory

> [!question]- PVF1. Hoop stress, thin cylinder
> $\sigma_{t1} = \dfrac{pd}{2t\eta_l}$

> [!question]- PVF2. Longitudinal stress, thin cylinder
> $\sigma_{t2} = \dfrac{pd}{4t\eta_c}$

> [!question]- PVF3. Thin sphere stress
> $\sigma = \dfrac{pd}{4t\eta}$

> [!question]- PVF4. Change in diameter of a thin cylinder
> $\delta d = \dfrac{pd^2}{2tE}(1 - \mu/2)$

> [!question]- PVF5. Change in volume of a thin sphere
> $\delta V = \dfrac{\pi p d^4}{8tE}(1 - \mu)$

> [!question]- PVF6. Lame stresses at radius x
> $\sigma_{t,r} = \dfrac{p r_i^2}{r_o^2 - r_i^2}\left(1 \pm \dfrac{r_o^2}{x^2}\right)$

> [!question]- PVF7. Lame thickness (brittle)
> $t = r_i\left[\sqrt{\dfrac{\sigma_t + p}{\sigma_t - p}} - 1\right]$

> [!question]- PVF8. Maximum shear thickness (ductile)
> $t = r_i\left[\sqrt{\dfrac{\tau}{\tau - p}} - 1\right]$, $\tau = \sigma_t/2$

> [!question]- PVF9. Birnie and Clavarino
> Birnie (open): $t = r_i[\sqrt{(\sigma + (1-\mu)p)/(\sigma - (1+\mu)p)} - 1]$; Clavarino (closed): $(1 - 2\mu)$ in the numerator

> [!question]- PVF10. Barlow
> $t = p r_o/\sigma_t$

> [!question]- PVF11. Shrink-fit contact pressure
> $p = \dfrac{E\delta_r}{r_2}\cdot\dfrac{(r_3^2 - r_2^2)(r_2^2 - r_1^2)}{2r_2^2(r_3^2 - r_1^2)}$

> [!question]- PVF12. Pipe diameter and wall
> $D = 1.13\sqrt{Q/v}$; $t = \dfrac{pD}{2\sigma_t} + C$

> [!question]- PVF13. Circular flat plate and dished head
> $t_1 = k_1 d\sqrt{p/\sigma_t}$; $t_1 = 4.16 pR/\sigma_u$ (4.8 with manhole)

> [!question]- PVF14. Distortion energy (von Mises) thick-cylinder wall thickness
> $t = r_i\left[\sqrt{\dfrac{\sigma_t}{\sigma_t - \sqrt{3}\,p}} - 1\right]$

> [!question]- PVF15. ASME Section VIII Div. 1 thin-wall cylinder and sphere thickness
> Cylinder: $t = \dfrac{p r_i}{SE - 0.6p} + C$; Sphere: $t = \dfrac{p r_i}{2SE - 0.2p} + C$


## Problems with fresh numbers

### PV1

A thin cylindrical vessel of 800 mm diameter holds 2 MPa. The allowable hoop stress is 50 MPa and the longitudinal joint efficiency is 1.

> [!question]- Part 1. Find the wall thickness.
> **Hint**
>
> $t = pd/(2\sigma\eta)$
>
> **Work**
>
> $t = 2(800)/(2 \times 50 \times 1) = 16.00$ mm
>
> **Answer:** $t = 16.00$ mm

> [!question]- Part 2. Find the longitudinal stress in the solid plate for that thickness.
> **Hint**
>
> $\sigma_{t2} = pd/4t$
>
> **Work**
>
> $\sigma_{t2} = 2(800)/(4 \times 16.00) = 25.00$ MPa
>
> **Answer:** $\sigma_{t2} = 25.00$ MPa

### PV2

A spherical vessel 2000 mm in diameter holds 1 MPa. The stress must not exceed 100 MPa; joint efficiency 0.9.

> [!question]- Part 1. Find the shell thickness.
> **Hint**
>
> Sphere: $t = pd/(4\sigma\eta)$
>
> **Work**
>
> $t = 1(2000)/(4 \times 100 \times 0.9) = 5.6$ mm
>
> **Answer:** $t = 5.556$ mm

### PV3

A thick cylinder has inner radius 120 mm, wall 40 mm and internal pressure 5 MPa. Consider the radius $x$ = 140 mm.

> [!question]- Part 1. Find the tangential stress at $x$.
> **Hint**
>
> $\sigma_t = \frac{p r_i^2}{r_o^2 - r_i^2}(1 + r_o^2/x^2)$
>
> **Work**
>
> $r_o = 160$; factor $= 6.429$; $\sigma_t = 14.83$ MPa
>
> **Answer:** $\sigma_t = 14.83$ MPa

> [!question]- Part 2. Find the radial stress at $x$.
> **Hint**
>
> $\sigma_r = \frac{p r_i^2}{r_o^2 - r_i^2}(1 - r_o^2/x^2)$
>
> **Work**
>
> $\sigma_r = -1.97$ MPa
>
> **Answer:** $\sigma_r = -1.968$ MPa

### PV4

A hydraulic press of 1200 kN capacity has a 250 mm piston. The cylinder is brittle; permissible stress 90 MPa.

> [!question]- Part 1. Find the fluid pressure.
> **Hint**
>
> $p = F/(\frac{\pi}{4}D^2)$
>
> **Work**
>
> $p = 1200 \times 10^3/(\frac{\pi}{4}250^2) = 24.45$ MPa
>
> **Answer:** $p = 24.45$ MPa

> [!question]- Part 2. Find the wall thickness by Lame's equation.
> **Hint**
>
> $t = r_i[\sqrt{(\sigma + p)/(\sigma - p)} - 1]$
>
> **Work**
>
> $t = 250/2 \times [\sqrt{(90 + 24.45)/(90 - 24.45)} - 1] = 40.2$ mm
>
> **Answer:** $t = 40.16$ mm

### PV5

An open-ended steel ram cylinder is 260 mm in bore and carries 18 MPa. Allowable tensile stress 90 MPa; $\mu$ = 0.3.

> [!question]- Part 1. Find the wall thickness by Birnie's equation.
> **Hint**
>
> $t = r_i[\sqrt{(\sigma + (1-\mu)p)/(\sigma - (1+\mu)p)} - 1]$
>
> **Work**
>
> $t = 260/2 \times [\sqrt{(90 + 0.7 \times 18)/(90 - 1.3 \times 18)} - 1] = 31.4$ mm
>
> **Answer:** $t = 31.35$ mm

### PV6

A steel tube of outer radius 130 mm is shrunk on a tube of inner radius 50 mm; junction radius 80 mm. Before shrinking the difference of **diameters** at the junction was 0.1 mm. $E$ = 200 GPa.

> [!question]- Part 1. Find the contact pressure.
> **Hint**
>
> Use the difference of radii, $\delta_r = \delta_d/2$.
>
> **Work**
>
> $\delta_r = 0.050$ mm; $p = 27.77$ MPa
>
> **Answer:** $p = 27.77$ MPa

> [!question]- Part 2. Find the hoop stress at the outer surface of the inner tube and at the inner surface of the outer tube.
> **Hint**
>
> $-p(r_2^2 + r_1^2)/(r_2^2 - r_1^2)$ and $p(r_3^2 + r_2^2)/(r_3^2 - r_2^2)$
>
> **Work**
>
> inner tube $-63.4$ MPa; outer tube $61.6$ MPa
>
> **Answer:** $\sigma_{inner} = -63.37$ MPa; $\sigma_{outer} = 61.63$ MPa

### PV7

A seamless steel pipe carries 1800 m³/h of steam at 1.4 MPa with velocity 30 m/s. Allowable stress 40 MPa; Weisbach constant for steel $C$ = 3 mm. Do not round $D$.

> [!question]- Part 1. Find the inside diameter.
> **Hint**
>
> $D = 1.13\sqrt{Q/v}$ in consistent units
>
> **Work**
>
> $Q = 1800/60$ m³/min, $v = 30 \times 60$ m/min; $D = 145.9$ mm
>
> **Answer:** $D = 145.9$ mm

> [!question]- Part 2. Find the wall thickness.
> **Hint**
>
> $t = pD/(2\sigma) + C$
>
> **Work**
>
> $t = 1.4 \times 145.9/(2 \times 40) + 3 = 5.55$ mm
>
> **Answer:** $t = 5.553$ mm

### PV8

A closed-end ductile steel thick cylinder has inner radius 100 mm and holds 25 MPa. Allowable tensile stress is 140 MPa and $\mu$ = 0.3.

> [!question]- Part 1. Find the wall thickness by Clavarino's equation.
> **Hint**
>
> $t = r_i[\sqrt{(\sigma_t + (1 - 2\mu)p)/(\sigma_t - (1 + \mu)p)} - 1]$
>
> **Work**
>
> $t = 100[\sqrt{(140 + 0.4 \times 25)/(140 - 1.3 \times 25)} - 1] = 18.12$ mm
>
> **Answer:** $t_{\text{Clav}} = 18.12$ mm

> [!question]- Part 2. Find the wall thickness by distortion-energy (von Mises) theory.
> **Hint**
>
> $t = r_i[\sqrt{\sigma_t/(\sigma_t - \sqrt{3}\,p)} - 1]$
>
> **Work**
>
> $t = 100[\sqrt{140/(140 - \sqrt{3} \times 25)} - 1] = 20.32$ mm
>
> **Answer:** $t_{\text{vM}} = 20.32$ mm


## Terms

> [!question]- PVT1. Thin shell (Khurmi)
> Wall thickness less than 1/10 of the diameter; other sources use 1/20 or 0.07.

> [!question]- PVT2. Hoop stress
> Tensile stress on the longitudinal section, along the circumference; $pd/2t$.

> [!question]- PVT3. Longitudinal stress
> Tensile stress on the transverse section, along the axis; only with closed ends; $pd/4t$.

> [!question]- PVT4. Compound cylinder
> Two tubes, the outer shrunk on the inner, so the bore starts in compression and the working stress is more even.

> [!question]- PVT5. Nipple joint
> Short externally threaded piece screwed into both pipe ends; it reduces the flow area.

> [!question]- PVT6. Union joint
> Pipe joint opened by unscrewing a coupler nut, without turning the pipes.

> [!question]- PVT7. Spigot and socket joint
> Plain pipe end in the enlarged end of the next, packed with rope and lead; for underground cast iron mains.


## Theory check

> [!question]- PVQ1. Why does a thin cylinder fail along its length?
> Its hoop stress is twice its longitudinal stress.

> [!question]- PVQ2. Where is the radial stress of a thick cylinder zero, and where is it $-p$?
> Zero at the outer surface; $-p$ at the bore.

> [!question]- PVQ3. What happens to the maximum-shear thickness formula when $p \ge \tau$?
> The root becomes imaginary: no wall thickness can hold the pressure; use a compound cylinder or stronger material.

> [!question]- PVQ4. Which equation for an open-ended ductile cylinder? A closed one?
> Birnie for open ends; Clavarino for closed ends (both maximum strain).

> [!question]- PVQ5. Why are hemispherical ends half as thick as the shell?
> A sphere's stress is $pd/4t$, half the cylinder's hoop stress for the same data.

> [!question]- PVQ6. Allowable stress for brittle and for ductile thick cylinders (Khurmi)?
> Brittle $0.125\sigma_u$; ductile $0.8\sigma_y$.

> [!question]- PVQ7. Rank Tresca (max shear), von Mises (distortion energy), and Clavarino by required wall thickness for a closed ductile cylinder.
> Tresca gives the thickest (most conservative) wall, distortion energy sits in the middle, and Clavarino gives the thinnest wall.
