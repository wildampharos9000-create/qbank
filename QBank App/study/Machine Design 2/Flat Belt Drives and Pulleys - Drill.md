---
type: drill-set
generated: drill_to_md
drill: md2-flat-belts
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 18-19 Flat Belt Drives and Pulleys"
companion: "[[Flat Belt Drives and Pulleys]]"
tags:
  - drill
---
# Flat Belt Drives and Pulleys - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Flat Belt Drives and Pulleys]].

## Formulas from memory

> [!question]- FBF1. Velocity ratio with thickness and slip
> $N_2/N_1 = \frac{d_1 + t}{d_2 + t}(1 - s/100)$

> [!question]- FBF2. Open belt length
> $L = \frac{\pi}{2}(d_1 + d_2) + 2x + \frac{(d_1 - d_2)^2}{4x}$

> [!question]- FBF3. Crossed belt length
> $L = \frac{\pi}{2}(d_1 + d_2) + 2x + \frac{(d_1 + d_2)^2}{4x}$

> [!question]- FBF4. Ratio of driving tensions
> $T_1/T_2 = e^{\mu\theta}$, θ in rad

> [!question]- FBF5. Arc of contact, open and crossed
> open $180 - 2\alpha$, $\sin\alpha = (r_1 - r_2)/x$; crossed $180 + 2\alpha$, $\sin\alpha = (r_1 + r_2)/x$

> [!question]- FBF6. Centrifugal tension and maximum tension
> $T_C = mv^2$; $T = \sigma bt = T_1 + T_C$

> [!question]- FBF7. Condition for maximum power
> $T = 3T_C$, $v = \sqrt{T/3m}$

> [!question]- FBF8. Initial tension
> $T_0 = (T_1 + T_2 + 2T_C)/2$

> [!question]- FBF9. Pulley arm bending moment and section
> $M = 2T/n$; $Z = \frac{\pi}{32}b_1a_1^2$

> [!question]- FBF10. C.G. Barth friction formula for leather on cast iron
> $\mu = 0.54 - \frac{42.6}{152.6 + v}$, with $v$ in m/min


## Problems with fresh numbers

### FB1

An engine at 150 r.p.m. drives a line shaft: engine pulley 750 mm, line-shaft pulley 450 mm. A 900 mm pulley on the line shaft drives a 200 mm dynamo pulley.

> [!question]- Part 1. Find the dynamo speed with no slip.
> **Hint**
>
> product of drivers over product of driven
>
> **Work**
>
> $N_4 = 150 \times \frac{ 750 }{ 450 } \times \frac{ 900 }{ 200 } = 1,125.0$
>
> **Answer:** $N_4 = 1,125.0$ rpm

> [!question]- Part 2. Find the dynamo speed with 2% slip at each drive.
> **Hint**
>
> multiply by $(1 - s/100)$ twice
>
> **Work**
>
> $N_4 = 1,080.4$ r.p.m.
>
> **Answer:** $N_4 = 1,080.4$ rpm

### FB2

Pulleys 500 mm and 250 mm on shafts 3 m apart are joined by a crossed belt. The larger pulley turns at 250 r.p.m.; maximum belt tension 1200 N; $\mu$ = 0.3.

> [!question]- Part 1. Find the belt length.
> **Hint**
>
> $L = \pi(r_1 + r_2) + 2x + (r_1 + r_2)^2/x$
>
> **Work**
>
> $L = 7.225$ m
>
> **Answer:** $L = 7.225$ m

> [!question]- Part 2. Find the angle of contact.
> **Hint**
>
> $\sin\alpha = (r_1 + r_2)/x$, $\theta = \pi + 2\alpha$
>
> **Work**
>
> $\theta = 3.392$ rad
>
> **Answer:** $θ = 3.392$ rad

> [!question]- Part 3. Find the power transmitted.
> **Hint**
>
> $T_2 = T_1/e^{\mu\theta}$; $P = (T_1 - T_2)v$
>
> **Work**
>
> $T_2 = 434$ N; $v = 6.545$ m/s; $P = 5.015$ kW
>
> **Answer:** $P = 5.015$ kW

### FB3

A leather belt 9 mm × 200 mm drives a 0.9 m pulley at 300 r.p.m. The arc of contact is 150°, the tight-side stress 2.5 MPa, density 1000 kg/m³, $\mu$ = 0.35.

> [!question]- Part 1. Find the centrifugal tension.
> **Hint**
>
> $m = bt\rho$; $T_C = mv^2$
>
> **Work**
>
> $v = 14.14$ m/s; $m = 1.800$ kg/m; $T_C = 360$ N
>
> **Answer:** $T_C = 359.7$ N

> [!question]- Part 2. Find the power capacity.
> **Hint**
>
> $T_1 = \sigma bt - T_C$; $T_2 = T_1/e^{\mu\theta}$
>
> **Work**
>
> $T_1 = 4,140$; $T_2 = 1,656$ N; $P = 35.12$ kW
>
> **Answer:** $P = 35.12$ kW

### FB4

A flat belt transmits 20 kW from a 1.2 m pulley at 360 r.p.m.; arc of contact 165°; $\mu$ = 0.3; thickness 9.5 mm; density 1100 kg/m³; allowable stress 2.5 MPa. Include centrifugal tension.

> [!question]- Part 1. Find the tight-side tension $T_1$.
> **Hint**
>
> $T_1 - T_2 = P/v$ with $T_1/T_2 = e^{\mu\theta}$
>
> **Work**
>
> $v = 22.62$; $T_1 - T_2 = 884$; $T_1 = 1,528$ N
>
> **Answer:** $T_1 = 1,528$ N

> [!question]- Part 2. Find the belt width.
> **Hint**
>
> $T_1 + \rho t v^2 b = \sigma t b$
>
> **Work**
>
> $b = 83.1$ mm
>
> **Answer:** $b = 83.05$ mm

### FB5

A belt 100 mm × 10 mm runs at 16.67 m/s. The net driving tension is 1.8 times the slack-side tension. Safe stress 1.6 MPa; density 1000 kg/m³.

> [!question]- Part 1. Find the power at this speed.
> **Hint**
>
> $T_1 = \sigma bt - mv^2$; $T_1 - T_2 = kT_2$
>
> **Work**
>
> $T_1 = 1,322$; $T_2 = 472$; $P = 14.17$ kW
>
> **Answer:** $P = 14.17$ kW

> [!question]- Part 2. Find the speed for maximum power and that maximum power.
> **Hint**
>
> $v = \sqrt{T/3m}$, $T_1 = 2T/3$
>
> **Work**
>
> $v = 23.09$ m/s; $P_{max} = 15.84$ kW
>
> **Answer:** $v = 23.09$ m/s; $P_max = 15.84$ kW

### FB6

An open belt joins pulleys 1.2 m and 1 m on centres 4.8 m apart. Initial tension 3000 N; belt mass 1.2 kg/m; $\mu$ = 0.25; the smaller pulley turns at 400 r.p.m. Include centrifugal tension.

> [!question]- Part 1. Find $T_1 + T_2$.
> **Hint**
>
> $T_1 + T_2 = 2T_0 - 2T_C$
>
> **Work**
>
> $v = 20.94$; $T_C = 526.4$; sum $= 4,947$ N
>
> **Answer:** $T_1+T_2 = 4,947$ N

> [!question]- Part 2. Find the power transmitted.
> **Hint**
>
> $\theta = \pi - 2\alpha$ on the small pulley
>
> **Work**
>
> $\theta = 3.100$; $T_1 = 3,387$; $T_2 = 1,560$; $P = 38.25$ kW
>
> **Answer:** $P = 38.25$ kW

### FB7

A cast iron pulley transmits 20 kW at 250 r.p.m. through 4 straight elliptical arms with the major axis twice the minor axis. Allowable bending stress 15 MPa.

> [!question]- Part 1. Find the bending moment on one arm at the hub.
> **Hint**
>
> half the arms carry the torque: $M = 2T/n$
>
> **Work**
>
> $T = 763,944$ N·mm; $M = 381,972$ N·mm
>
> **Answer:** $M = 381,972$ N·mm

> [!question]- Part 2. Find the minor and major axes.
> **Hint**
>
> $Z = \frac{\pi}{8}b_1^3$
>
> **Work**
>
> $b_1 = 40.2$; $a_1 = 80.4$ mm
>
> **Answer:** $b_1 = 40.18$ mm; $a_1 = 80.35$ mm

### FB8

A cast iron pulley of 0.75 m diameter rotates at 180 r.p.m. and transmits 6 kW by a leather belt with allowable tension 14.5 N per mm width. Take $T_1 = 2T_2$ (neglect $T_C$) and allowable shaft shear stress $\tau = 56$ MPa.

> [!question]- Part 1. Find the required belt width $b$.
> **Hint**
>
> $v = \pi DN/60$; $T_1 - T_2 = P/v$; $T_1 = 2(T_1 - T_2)$
>
> **Work**
>
> $v = 7.07$ m/s; $T_1 = 1,697.7$ N; $b = 117.1$ mm
>
> **Answer:** $b = 117.1$ mm

> [!question]- Part 2. Find the minimum shaft diameter $d$ in pure torsion.
> **Hint**
>
> $T = 60P/(2\pi N)$; $d = (16T/(\pi\tau))^{1/3}$
>
> **Work**
>
> $T = 318,310$ N·mm; $d = 30.7$ mm
>
> **Answer:** $d = 30.71$ mm


## Terms

> [!question]- FBT1. Slip
> Loss of grip so the driver moves without fully carrying the belt; lowers the velocity ratio.

> [!question]- FBT2. Creep
> Relative motion from the belt stretching on the tight side and contracting on the slack side.

> [!question]- FBT3. Crowning
> Slight convexity of the pulley rim that keeps the belt central; about 9 mm per 300 mm face.

> [!question]- FBT4. Initial tension
> Tension given to the belt at rest so it grips the pulleys.

> [!question]- FBT5. Fast and loose pulley
> Fast pulley keyed to the shaft, loose pulley free on it; the belt is shifted to stop the machine.

> [!question]- FBT6. Centrifugal tension
> Extra tension $mv^2$ on both sides from the belt running round the pulley.


## Theory check

> [!question]- FBQ1. Which side of a horizontal open belt should be the tight side?
> The lower side, so the slack side sags on top and raises the arc of contact.

> [!question]- FBQ2. Light, medium and heavy drive speeds?
> Up to 10 m/s; 10 to 22 m/s; above 22 m/s.

> [!question]- FBQ3. Which side of a leather belt goes on the pulley?
> The hair side.

> [!question]- FBQ4. When the two pulleys differ in μθ, which pulley governs?
> The pulley with the smaller μθ.

> [!question]- FBQ5. Effect of centrifugal tension on power?
> None; it only uses up part of the allowable tension.

> [!question]- FBQ6. Minimum centre distance and speed for a crossed belt?
> 20 times belt width; under 15 m/s.

> [!question]- FBQ7. Steel pulleys compared with cast iron?
> 40 to 60% lighter, for high speeds.

> [!question]- FBQ8. Practical speed ceiling for flat leather belts in Philippine board practice, and why crossed belts fit every step of a cone pulley?
> Not recommended beyond 4,000 to 4,500 fpm (20 to 23 m/s). Crossed belt length depends only on $(r_1 + r_2)$ and $x$, so keeping $r_1 + r_2$ constant lets the same belt fit every step.
