---
type: drill-set
generated: drill_to_md
drill: md2-rolling-bearings
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 27 Rolling Contact Bearings (with Faires / PRC board conventions)"
companion: "[[Rolling Contact Bearings]]"
tags:
  - drill
---
# Rolling Contact Bearings - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Rolling Contact Bearings]].

## Formulas from memory

> [!question]- RB1. Rating life equation
> $L = (C/W)^k \times 10^6$ rev; $k = 3$ ball, $10/3$ roller

> [!question]- RB2. Life in revolutions from hours
> $L = 60\,N\,L_H$

> [!question]- RB3. Dynamic equivalent load
> $W = XVW_R + YW_A$; $V = 1$ inner ring rotating, 1.2 outer ring rotating

> [!question]- RB4. Static equivalent load
> $W_{0R} = \max(X_0W_R + Y_0W_A,\ W_R)$

> [!question]- RB5. Equivalent load for variable loading
> $W = [\sum n_iW_i^k/\sum n_i]^{1/k}$, weights in revolutions

> [!question]- RB6. Life at reliability R
> $L/L_{90} = [\ln(1/R)/\ln(1/0.9)]^{1/b}$; $b = 1.17$ (Khurmi), 1.125 (board)

> [!question]- RB7. System reliability of p bearings
> $R_S = R^p$

> [!question]- RB8. Required catalogue rating
> $C = K_S\,W\,(L/10^6)^{1/k}$

> [!question]- RB9. Bore from bearing number
> last two digits $\times 5$ from 04; 00, 01, 02, 03 = 10, 12, 15, 17 mm

> [!question]- RB10. Translate Faires / PRC board bearing symbols $B_{10}$, $F_r$, $F_s$, $F_e$, $C_r$, $C_t$, and $Q$ into Khurmi's symbols.
> $B_{10} = L_{10}$ (rating life in millions of rev), $F_r = C$ (basic dynamic rating), $F_s = C_0$ (basic static rating), $F_e = W$ (equivalent dynamic load), $C_r = V$ (rotation factor), $C_t = Y$ (thrust factor), and $Q = e$ (thrust threshold).


## Problems with fresh numbers

### RB-P1

A single row angular contact ball bearing with $C$ = 53 kN carries $W_R$ = 2500 N and $W_A$ = 1200 N (so $X = 1$, $Y = 0$, $V = 1$). The service factor is 1.5.

> [!question]- Part 1. Find the rating life in million revolutions.
> **Hint**
>
> $W = XVW_R$, then times $K_S$; $L = (C/W)^3$
>
> **Work**
>
> design load = 3,750 N; $L = 2,823$ million rev
>
> **Answer:** $L = 2,823$ million rev

### RB-P2

Select a deep groove ball bearing for $W_R$ = 4000 N and $W_A$ = 5000 N at 1600 r.p.m. for 5 years at 10 h/day, 300 days/year, steady load, inner ring rotating. Use $X = 0.56$ and $Y$ = 1.6.

> [!question]- Part 1. Find the life in million revolutions.
> **Hint**
>
> $L = 60NL_H$
>
> **Work**
>
> $L_H = 15,000$ h; $L = 1,440$ million rev
>
> **Answer:** $L = 1,440$ million rev

> [!question]- Part 2. Find the required dynamic rating.
> **Hint**
>
> $C = W L^{1/3}$
>
> **Work**
>
> $W = 10,240$ N; $C = 115.63$ kN
>
> **Answer:** $C = 115.63$ kN

### RB-P3

A self-aligning ball bearing carries $W_R$ = 6000 N and $W_A$ = 1800 N for 160 million revolutions, steady load. Take $X = 0.65$, $Y = 3.5$, $V = 1$.

> [!question]- Part 1. Find the equivalent load.
> **Hint**
>
> $W = XVW_R + YW_A$
>
> **Work**
>
> $W = 10,200$ N
>
> **Answer:** $W = 10,200$ N

> [!question]- Part 2. Find the required $C$.
> **Hint**
>
> $C = W L^{1/3}$
>
> **Work**
>
> $C = 55.4$ kN
>
> **Answer:** $C = 55.37$ kN

### RB-P4

A ball bearing with $C$ = 18000 N runs 3000 N at 720 r.p.m. for 30% of the time, 6000 N at 1200 r.p.m. for 40% and 5000 N at 800 r.p.m. for 30%.

> [!question]- Part 1. Find the average speed.
> **Hint**
>
> time-weighted mean
>
> **Work**
>
> $N_m = 936$ r.p.m.
>
> **Answer:** $N_m = 936.0$ rpm

> [!question]- Part 2. Find the equivalent radial load.
> **Hint**
>
> cubic mean weighted by revolutions
>
> **Work**
>
> $W = 5,302$ N
>
> **Answer:** $W = 5,302$ N

> [!question]- Part 3. Find the life in million revolutions.
> **Hint**
>
> $L = (C/W)^3$
>
> **Work**
>
> $L = 39.13$ million rev
>
> **Answer:** $L = 39.13$ million rev

### RB-P5

A bearing sees 3 kN for 10% of the time, 2 kN for 20%, 1 kN for 30% and no load otherwise, at constant speed. Required life 30 million revolutions at reliability 0.98. Use $b$ = 1.17.

> [!question]- Part 1. Find the 90% life.
> **Hint**
>
> $L_{90} = L/\text{ratio}$
>
> **Work**
>
> ratio $= 0.244$; $L_{90} = 123.1$ million rev
>
> **Answer:** $L_90 = 123.1$ million rev

> [!question]- Part 2. Find the catalogue dynamic rating.
> **Hint**
>
> $C = W L_{90}^{1/3}$
>
> **Work**
>
> $W = 1.663$ kN; $C = 8.27$ kN
>
> **Answer:** $C = 8.273$ kN

### RB-P6

A ball bearing carries 5000 N at 720 r.p.m. for 12000 h at reliability 0.9 (Weibull $b$ = 1.17). There are 4 such bearings in a system.

> [!question]- Part 1. Find the catalogue rating at 90% reliability.
> **Hint**
>
> $L_{90} = L/\text{ratio}$
>
> **Work**
>
> $L = 518.4$; ratio $= 1.0000$; $C = 40.2$ kN
>
> **Answer:** $C = 40.17$ kN

> [!question]- Part 2. Find the system reliability in percent.
> **Hint**
>
> $R^p$
>
> **Work**
>
> $R_S = 65.61$%
>
> **Answer:** $R_S = 65.61$ %

### RB-P7

A ball bearing under 1200 lb has a life of 17.2 days. Find its life when the load is raised to 1500 lb.

> [!question]- Part 1. Find the new life in days.
> **Hint**
>
> $L_2 = L_1(W_1/W_2)^3$
>
> **Work**
>
> $L_2 = 8.8$ days
>
> **Answer:** $L_2 = 8.806$ days

### RB-P8

A deep groove ball bearing has $C$ = 12400 lb and carries an equivalent radial load of 1500 lb at 500 r.p.m.

> [!question]- Part 1. Find the rated (90%) life in hours.
> **Hint**
>
> $L = (C/W)^3$ million rev, then $/(60N)$
>
> **Work**
>
> $L = 564.9$ million rev; $L_H = 18,831$ h
>
> **Answer:** $L_H = 18,831$ h

> [!question]- Part 2. Find the median (50%) life in hours.
> **Hint**
>
> 5 times the rating life
>
> **Work**
>
> $L_{50} = 94,154$ h
>
> **Answer:** $L_50 = 94,154$ h


## Terms

> [!question]- RBT1. Rating life
> Life that 90% of a group of identical bearings complete or exceed before fatigue; also called minimum life.

> [!question]- RBT2. Basic dynamic load rating
> Constant radial (or axial) load a group of bearings endures for 1 million revolutions with 10% failures.

> [!question]- RBT3. Basic static load rating
> Static load giving a permanent deformation of 0.0001 of the ball or roller diameter at the most stressed contact.

> [!question]- RBT4. Service factor
> Multiplier on the equivalent load for shock: 1.0 steady, 1.5 light, 2.0 moderate, 2.5 heavy, 3.0 extreme.

> [!question]- RBT5. Median life
> Life 50% of a group complete or exceed; about 5 times the rating life.

> [!question]- RBT6. Antifriction bearing
> Rolling contact bearing, so called for its low starting friction.

> [!question]- RBT7. Cubic mean load
> Equivalent constant load for ball bearings under variable loading, weighted by revolutions.


## Theory check

> [!question]- RBQ1. What does bearing number 405 mean?
> Heavy series, bore 25 mm.

> [!question]- RBQ2. Medium series capacity over light series?
> 30 to 40 percent.

> [!question]- RBQ3. Why do thrust ball bearings stay below 2000 r.p.m.?
> Centrifugal force throws the balls out of the races.

> [!question]- RBQ4. Which roller bearing has no cage and suits piston pins?
> The needle roller bearing.

> [!question]- RBQ5. Which roller bearing has the lowest friction?
> The cylindrical roller bearing.

> [!question]- RBQ6. When is V = 1.2?
> Outer ring rotating, for all types except self-aligning.

> [!question]- RBQ7. Safe temperature limits of a lubricated rolling bearing?
> Below 90 °C, never above 150 °C.

> [!question]- RBQ8. Effect on ball bearing life of halving the load?
> Eight times the life.

> [!question]- RBQ9. On a two-bearing shaft, which ring gets an interference fit and why is only one bearing clamped axially in the housing?
> The **rotating ring** (normally the inner race) gets an interference fit to prevent ring creep and fretting. Only **one bearing is fixed (locating)** to take thrust in both directions, while the **second floats axially** so shaft thermal expansion does not bind the bearings.
