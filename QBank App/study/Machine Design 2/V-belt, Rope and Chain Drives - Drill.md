---
type: drill-set
generated: drill_to_md
drill: md2-vbelt-rope-chain
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 20-21 & Llovido Sec. I-K V-belt, Rope and Chain Drives"
companion: "[[V-belt, Rope and Chain Drives]]"
tags:
  - drill
---
# V-belt, Rope and Chain Drives - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[V-belt, Rope and Chain Drives]].

## Formulas from memory

> [!question]- VRF1. V-belt or rope tension ratio
> $T_1/T_2 = e^{\mu\theta\operatorname{cosec}\beta}$, β = half groove angle

> [!question]- VRF2. V-belt pitch length additions A to E
> +36, 43, 56, 79, 92 mm

> [!question]- VRF3. Rope bending stress (Reuleaux)
> $\sigma_b = E_r d_w/D$

> [!question]- VRF4. Acceleration load on a rope
> $W_a = (W + w)a/g$

> [!question]- VRF5. Starting load, no slack
> $W_{st} = 2(W + w)$

> [!question]- VRF6. Chain pitch circle diameter
> $D = p\operatorname{cosec}(180°/T)$

> [!question]- VRF7. Number of chain links
> $K = \frac{T_1 + T_2}{2} + \frac{2x}{p} + \left(\frac{T_2 - T_1}{2\pi}\right)^2\frac{p}{x}$

> [!question]- VRF8. Chain service factor
> $K_S = K_1K_2K_3$ (load, lubrication, rating)

> [!question]- VRF9. Exact V-belt centre distance from stock pitch length $L$ (Llovido / Faires)
> $C = \dfrac{B + \sqrt{B^2 - 32(D_2 - D_1)^2}}{16}$, where $B = 4L - 6.28(D_2 + D_1)$

> [!question]- VRF10. Wire rope static factor of safety (Faires / Llovido vs. Khurmi)
> Faires: $N = (F_u - F_b)/F_t$ with $E = 30 \times 10^6\text{ psi}$; Khurmi: $\text{FS} = W_u/(W + w + W_b)$ with $E_r = 84\text{ GPa}$

> [!question]- VRF11. Maximum roller chain pitch for small-sprocket speed $n$ r.p.m. (Faires / Llovido)
> $p \le (900/n)^{2/3}$ ($p$ in inches)


## Problems with fresh numbers

### VR1

A 90 kW compressor at 250 r.p.m. is V-belt driven from a 960 r.p.m. motor. Compressor pulley 1 m; centres 1.75 m; belt speed 1600 m/min. Each belt: 375 mm², 1000 kg/m³, 2.5 MPa. Groove angle 35°; $\mu$ = 0.25.

> [!question]- Part 1. Find the angle of lap on the motor pulley.
> **Hint**
>
> $d_1 = d_2N_2/N_1$; $\theta = \pi - 2\alpha$
>
> **Work**
>
> $d_1 = 0.260$ m; $\theta = 2.716$ rad
>
> **Answer:** $θ = 2.716$ rad

> [!question]- Part 2. Find the power per belt and the number of belts (before rounding up).
> **Hint**
>
> $T_1 = \sigma A - mv^2$; ratio $e^{\mu\theta\operatorname{cosec}\beta}$
>
> **Work**
>
> $T_C = 267$; $T_1 = 670.8$; ratio $9.56$; per belt $16.02$ kW; $n = 5.62$
>
> **Answer:** $P_belt = 16.02$ kW; $n = 5.619$

### VR2

3 V-belts run on equal 0.3 m pulleys at 1500 r.p.m.; groove angle 30°; each belt 600 mm², density 1200 kg/m³, safe stress 6 MPa; $\mu$ = 0.15.

> [!question]- Part 1. Find the power transmitted.
> **Hint**
>
> equal pulleys: $\theta = \pi$
>
> **Work**
>
> $T_C = 400$; $T_1 = 3,200$; ratio $6.18$; $P = 189.6$ kW
>
> **Answer:** $P = 189.6$ kW

> [!question]- Part 2. Find the shaft speed for maximum power.
> **Hint**
>
> $mv^2 = T/3$
>
> **Work**
>
> $N = 2,599$ r.p.m.
>
> **Answer:** $N = 2,599$ rpm

### VR3

A rope pulley with 12 ropes runs at 1500 m/min and transmits 115 kW. Lap 180°, groove 45°, $\mu$ = 0.25, rope 0.5 kg/m; on the point of slipping.

> [!question]- Part 1. Find $T_1$ and $T_2$ (driving tensions).
> **Hint**
>
> $T_1 - T_2 = P/(nv)$; ratio $e^{\mu\pi\operatorname{cosec}22.5°}$
>
> **Work**
>
> $T_1 - T_2 = 383$; ratio $7.79$; $T_1 = 440$, $T_2 = 56$ N
>
> **Answer:** $T_1 = 439.8$ N; $T_2 = 56.49$ N

> [!question]- Part 2. Find the total tight-side tension.
> **Hint**
>
> add $mv^2$
>
> **Work**
>
> $T_{t1} = 752$ N
>
> **Answer:** $T_t1 = 752.3$ N

### VR4

A 40 mm 6 × 19 rope (breaking load 595d² N, weight 0.0363d² N/m, $d_w$ = 0.063d, A = 0.38d²) lifts 60 kN from 250 m over a sheave 100d in diameter; $E_r$ = 84 GPa. Speed 400 m/min is reached in 10 s.

> [!question]- Part 1. Find the rope weight and the equivalent bending load.
> **Hint**
>
> $W_b = E_r d_w A/D$
>
> **Work**
>
> $w = 14,520$ N; $W_b = 32,175$ N
>
> **Answer:** $w = 14,520$ N; $W_b = 32,175$ N

> [!question]- Part 2. Find the factor of safety in normal working and during acceleration.
> **Hint**
>
> $a = v/60t$; $W_a = (W + w)a/g$
>
> **Work**
>
> FS working $8.92$; accelerating $8.52$
>
> **Answer:** $FS_w = 8.923$; $FS_a = 8.518$

> [!question]- Part 3. Find the factor of safety at starting with no slack.
> **Hint**
>
> $W_{st} = 2(W + w)$
>
> **Work**
>
> FS starting $5.25$
>
> **Answer:** $FS_s = 5.253$

### VR5

A roller chain of pitch 19.05 mm joins a 21-tooth pinion at 1000 r.p.m. to a 72-tooth wheel; 15 kW; centre distance 40 pitches less 4 mm.

> [!question]- Part 1. Find both pitch circle diameters.
> **Hint**
>
> $D = p\operatorname{cosec}(180/T)$
>
> **Work**
>
> $D_1 = 127.8$, $D_2 = 436.7$ mm
>
> **Answer:** $D_1 = 127.8$ mm; $D_2 = 436.7$ mm

> [!question]- Part 2. Find the chain speed and the chain load.
> **Hint**
>
> $v = \pi D_1N/60$; $W = P/v$
>
> **Work**
>
> $v = 6.69$ m/s; $W = 2,241$ N
>
> **Answer:** $v = 6.692$ m/s; $W = 2,241$ N

> [!question]- Part 3. Find the number of links before rounding.
> **Hint**
>
> formula, then round up to even
>
> **Work**
>
> $x = 758.0$; $K = 127.74$
>
> **Answer:** $K = 127.74$


## Terms

> [!question]- VRT1. Lang's lay
> Wires twisted the same way as the strands; wear resistant and flexible, but spins.

> [!question]- VRT2. Regular (cross) lay
> Wires twisted opposite to the strands; the most popular.

> [!question]- VRT3. V-flat drive
> V-belts on a grooved small pulley and a flat-faced large pulley.

> [!question]- VRT4. Angle of articulation
> Angle θ/2 a link swings through as it engages the sprocket.

> [!question]- VRT5. Silent chain
> Inverted tooth chain that corrects for stretch and runs quietly.

> [!question]- VRT6. Chordal action
> Speed fluctuation from the chain riding a polygon, not a circle.

> [!question]- VRT7. Preformed wire rope
> Strands are mechanically shaped into their final helix before assembly so unloaded wires carry low residual stress and do not fly apart when cut.


## Theory check

> [!question]- VRQ1. Usual V-belt groove angles?
> 32° to 38°.

> [!question]- VRQ2. What does A-914-50 mean?
> Type A, inside length 914 mm, standard pitch length (950 mm).

> [!question]- VRQ3. Which wire rope is the standard hoisting rope?
> 6 × 19.

> [!question]- VRQ4. Which rope rests on the groove bottom, wire or fibre?
> Wire rope.

> [!question]- VRQ5. Speed variation for 11, 17 and 24 sprocket teeth?
> About 4%, 1.6% and 1%.

> [!question]- VRQ6. Minimum pinion teeth for moderate and high speeds?
> 17 and 21.

> [!question]- VRQ7. Loss of strength from splicing a wire rope?
> 25 to 30%.

> [!question]- VRQ8. How do you read pitch from an ANSI roller chain number (e.g. No. 60, No. 80)?
> Drop the last digit and divide by 8 to get pitch in inches (No. 60 = 3/4 in, No. 80 = 1 in).

> [!question]- VRQ9. Speed limits for ANSI roller chain lubrication Types I, II, III and IV?
> Type I manual up to 300 fpm; Type II drip up to 1300 fpm; Type III bath/disc up to 2300 fpm; Type IV oil stream above 2300 fpm.
