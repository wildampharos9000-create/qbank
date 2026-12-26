---
type: drill-set
generated: drill_to_md
drill: md2-clutches
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 24 Clutches; Llovido Sec. Q"
companion: "[[Clutches]]"
tags:
  - drill
---
# Clutches - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Clutches]].

## Formulas from memory

> [!question]- CLF1. Uniform pressure: p and mean radius
> $p = W/\pi(r_1^2 - r_2^2)$; $R = \frac{2}{3}\frac{r_1^3 - r_2^3}{r_1^2 - r_2^2}$

> [!question]- CLF2. Uniform wear: relation, force and mean radius
> $p\,r = C$; $W = 2\pi C(r_1 - r_2)$; $R = (r_1 + r_2)/2$

> [!question]- CLF3. Pressure extremes at uniform wear
> $p_{max} = C/r_2$ (inner); $p_{min} = C/r_1$ (outer)

> [!question]- CLF4. Clutch torque
> $T = n\mu W R$

> [!question]- CLF5. Pairs of surfaces, single plate and multiple disc
> single plate $n = 2$; multiple disc $n = n_1 + n_2 - 1$

> [!question]- CLF6. Cone clutch torque, uniform wear
> $T = \mu W R\operatorname{cosec}\alpha = \mu W_n R = 2\pi\mu p_n R^2 b$

> [!question]- CLF7. Cone clutch engaging force
> $W_e = W_n(\sin\alpha + 0.25\mu\cos\alpha)$

> [!question]- CLF8. Free disengagement of a cone clutch
> $\tan\alpha > \mu$; otherwise $W_d = W_n(\mu\cos\alpha - \sin\alpha)$

> [!question]- CLF9. Heat per engagement
> $Q = T\theta$, $\theta$ = slip angle $\theta_0 - \theta_e$

> [!question]- CLF10. Centrifugal clutch shoe forces
> $P_c = m\omega^2 r$; $P_s = m\omega_1^2 r = \frac{9}{16}m\omega^2 r$; $T = n\mu(P_c - P_s)R$; $lbp = P_c - P_s$

> [!question]- CLF11. IP power-torque relation and Llovido diameter-form friction radii
> $\text{hp} = TN/63,000$ ($T$ in in\cdot lb); uniform pressure $r_f = \frac{1}{3}\frac{D^3 - d^3}{D^2 - d^2}$; uniform wear $r_f = (D + d)/4$

> [!question]- CLF12. Multiple disc clutch total axial wear travel for n pairs
> $\Delta x = 2n\,\delta_{\text{surface}}$ (each pair has two wearing faces); $\Delta W = k_{\text{total}}\,\Delta x$


## Problems with fresh numbers

### CL1

A plate clutch has an axial force of 4000 N, inside radius 50 mm and outside radius 120 mm. Assume uniform wear.

> [!question]- Part 1. Find the maximum pressure.
> **Hint**
>
> $W = 2\pi C(r_1 - r_2)$; $p_{max} = C/r_2$
>
> **Work**
>
> $C = 9.09$ N/mm; $p_{max} = 0.1819$ N/mm²
>
> **Answer:** $p_max = 0.1819$ N/mm²

> [!question]- Part 2. Find the minimum pressure.
> **Hint**
>
> $p_{min} = C/r_1$
>
> **Work**
>
> $p_{min} = 0.0758$ N/mm²
>
> **Answer:** $p_min = 0.07579$ N/mm²

> [!question]- Part 3. Find the average pressure.
> **Hint**
>
> $W/\pi(r_1^2 - r_2^2)$
>
> **Work**
>
> $p_{av} = 0.107$ N/mm²
>
> **Answer:** $p_av = 0.1070$ N/mm²

### CL2

A plate clutch with one driving plate effective on both sides transmits 90 kW at 1500 r.p.m. Outer diameter 300 mm; $\mu$ = 0.35. Assume uniform pressure 0.17 N/mm² for the design.

> [!question]- Part 1. Find the inner radius.
> **Hint**
>
> $T = 2\mu W\cdot\frac{2}{3}\frac{r_1^3 - r_2^3}{r_1^2 - r_2^2}$ with $W = p\pi(r_1^2 - r_2^2)$
>
> **Work**
>
> $T = 572,958$ N·mm; $r_2 = 102.5$ mm
>
> **Answer:** $r_2 = 102.5$ mm

> [!question]- Part 2. With the same thrust at uniform wear, find the torque.
> **Hint**
>
> $T = 2\mu W(r_1 + r_2)/2$
>
> **Work**
>
> $W = 6,408$ N; $T = 566.3$ N·m
>
> **Answer:** $T = 566.3$ N·m

> [!question]- Part 3. Find the maximum pressure at uniform wear.
> **Hint**
>
> $W = 2\pi p_{max}r_2(r_1 - r_2)$
>
> **Work**
>
> $p_{max} = 0.209$ N/mm²
>
> **Answer:** $p_max = 0.2094$ N/mm²

### CL3

A single plate clutch, both sides effective, transmits 30 kW at 2400 r.p.m.; $\mu$ = 0.3; $d_1/d_2$ = 1.25; $p_{max}$ = 0.1 N/mm². Uniform wear.

> [!question]- Part 1. Find the outer diameter.
> **Hint**
>
> $W = 2\pi p_{max}r_2(r_1 - r_2)$, $R = (r_1 + r_2)/2$; solve $T = 2\mu W R$ for $r_2$
>
> **Work**
>
> $r_2 = 104.0$; $r_1 = 130.0$ mm; $d_1 = 2r_1$
>
> **Answer:** $d_1 = 260.1$ mm

> [!question]- Part 2. Find the spring thrust.
> **Hint**
>
> $W = 2\pi p_{max}r_2(r_1 - r_2)$
>
> **Work**
>
> $W = 1,700$ N
>
> **Answer:** $W = 1,700$ N

### CL4

A multiple disc clutch, steel on bronze in oil, transmits 6 kW at 750 r.p.m.; $r_2$ = 40 mm, $r_1$ = 70 mm; $\mu$ = 0.1; allowable average pressure 0.35 N/mm². Uniform wear. Round the pair count up to an even number.

> [!question]- Part 1. Find the number of pairs of contact surfaces.
> **Hint**
>
> $n = T/(\mu W R)$, then round up to even
>
> **Work**
>
> $n$ calculated = 3.83; use 4 pairs
>
> **Answer:** $n = 4.000$

> [!question]- Part 2. Find the actual axial force.
> **Hint**
>
> $W' = T/(n\mu R)$
>
> **Work**
>
> $W' = 3,472$ N
>
> **Answer:** $W' = 3,472$ N

> [!question]- Part 3. Find the actual maximum pressure.
> **Hint**
>
> $p_{max} = W'/[2\pi r_2(r_1 - r_2)]$
>
> **Work**
>
> $p_{max} = 0.461$ N/mm²
>
> **Answer:** $p_max = 0.4606$ N/mm²

### CL5

A cone clutch has effective diameter 100 mm, semi-angle 12°, $\mu$ = 0.3, axial force 250 N. It joins a motor at 1200 r.p.m. to a stationary flywheel of mass 18 kg and radius of gyration 0.2 m.

> [!question]- Part 1. Find the slipping torque.
> **Hint**
>
> $T = \mu W R\operatorname{cosec}\alpha$
>
> **Work**
>
> $T = 18.037$ N·m
>
> **Answer:** $T = 18.037$ N·m

> [!question]- Part 2. Find the time to reach full speed.
> **Hint**
>
> $I = mk^2$; $\alpha = T/I$; $t = \omega/\alpha$
>
> **Work**
>
> $I = 0.7200$; $t = 5.02$ s
>
> **Answer:** $t = 5.016$ s

> [!question]- Part 3. Find the energy lost in slipping.
> **Hint**
>
> $T\times\frac{\omega}{2}t$
>
> **Work**
>
> $E = 5,685$ N·m
>
> **Answer:** $E = 5,685$ J

### CL6

A cone clutch built into a flywheel transmits 55 kW at 750 r.p.m.; face angle 12.5°; mean diameter 500 mm; $\mu$ = 0.25; normal pressure not above 0.1 N/mm².

> [!question]- Part 1. Find the face width.
> **Hint**
>
> $T = 2\pi\mu p_n R^2 b$
>
> **Work**
>
> $T = 700,282$ N·mm; $b = 71.3$ mm
>
> **Answer:** $b = 71.33$ mm

> [!question]- Part 2. Find the axial spring force to engage.
> **Hint**
>
> $W_e = W_n(\sin\alpha + 0.25\mu\cos\alpha)$
>
> **Work**
>
> $W_n = 11,205$ N; $W_e = 3,109$ N
>
> **Answer:** $W_e = 3,109$ N

### CL7

A centrifugal clutch transmits 18 kW at 750 r.p.m. with 4 shoes; engagement begins at 3/4 of the running speed; rim radius 150 mm; shoe centre of gravity at 100 mm; $\mu$ = 0.25; shoe pressure 0.1 N/mm²; arc of contact 60°.

> [!question]- Part 1. Find the mass of each shoe.
> **Hint**
>
> $T = n\mu(P_c - P_s)R$, $P_c = m\omega^2 r$, $P_s = m\omega_1^2 r$
>
> **Work**
>
> $P_c = 616.9\,m$; $P_s = 347.0\,m$; $m = 5.66$ kg
>
> **Answer:** $m = 5.662$ kg

> [!question]- Part 2. Find the width of each shoe.
> **Hint**
>
> $l = \pi R/3$; $lbp = P_c - P_s$
>
> **Work**
>
> $l = 157.1$ mm; $b = 97.3$ mm
>
> **Answer:** $b = 97.27$ mm


## Terms

> [!question]- CLT1. Jaw clutch
> Positive clutch of two interlocking halves; square jaws drive either way, spiral jaws one way.

> [!question]- CLT2. Axial friction clutch
> Clutch pressed together along the shaft: disc and cone clutches.

> [!question]- CLT3. Radial friction clutch
> Clutch pressed outward by centrifugal force: the centrifugal clutch.

> [!question]- CLT4. Uniform wear
> Condition after wearing in, $p\,V$ constant, so $p\,r = C$; used for design.

> [!question]- CLT5. Slip period
> Time during engagement while the two sides turn at different speeds; heat is made then.

> [!question]- CLT6. Pressure plate
> Spring-loaded plate that presses the clutch plate against the flywheel.

> [!question]- CLT7. Ferrodo
> Common friction lining on both sides of a clutch plate.

> [!question]- CLT8. Semi-cone angle
> Angle $\alpha$ of the cone face with the clutch axis.

> [!question]- CLT9. Release bearing clearance
> Standard 2 to 3 mm gap between the thrust bearing and release fingers when the clutch is engaged, preventing continuous bearing load and slip.


## Theory check

> [!question]- CLQ1. Which pressure theory gives the higher torque?
> Uniform pressure; uniform wear is the safer design basis.

> [!question]- CLQ2. Where is the pressure greatest at uniform wear?
> At the inner radius, $p_{max} = C/r_2$.

> [!question]- CLQ3. Pairs of surfaces in a multiple disc clutch with $n_1$ and $n_2$ discs?
> $n_1 + n_2 - 1$.

> [!question]- CLQ4. Which jaw clutch can be engaged while running?
> The spiral jaw clutch (one direction only).

> [!question]- CLQ5. Why is the cone engaging force larger than the running force?
> Sliding adds $\mu W_n\cos\alpha$, taken as 25% effective.

> [!question]- CLQ6. Condition for free release of a cone clutch?
> $\tan\alpha > \mu$.

> [!question]- CLQ7. What presses the shoe of a centrifugal clutch on the rim?
> The difference of centrifugal force and spring force.

> [!question]- CLQ8. Lining properties wanted?
> High and uniform friction, unaffected by oil and moisture, heat resistant, high conductivity, wear resistant.

> [!question]- CLQ9. How does submerging a friction clutch in oil change friction coefficient and allowable pressure?
> Oil lowers $\mu$ to roughly one-third to one-half of dry values, but rapid heat removal allows two to three times higher contact pressure.

> [!question]- CLQ10. When a constant-speed motor accelerates a stationary flywheel of inertia I to speed ω, how much heat is lost in slipping?
> $Q = \frac{1}{2}I\omega^2$, equal to the final kinetic energy stored in the flywheel regardless of clutch torque $T$ or $\mu$.
