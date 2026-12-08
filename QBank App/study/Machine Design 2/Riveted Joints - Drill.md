---
type: drill-set
generated: drill_to_md
drill: md2-riveted-joints
area: Machine Design, Materials and Shop Practice
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 9, Llovido Sec. S, AERC Day 35 Riveted Joints"
companion: "[[Riveted Joints]]"
board-subject: MD
tags:
  - drill
---
# Riveted Joints - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Riveted Joints]].

## Formulas from memory

> [!question]- RJF1. Tearing resistance per pitch
> $P_t = (p - d)t\sigma_t$

> [!question]- RJF2. Shearing resistance per pitch
> $P_s = n\frac{\pi}{4}d^2\tau$ single; $\times 2$ double (theory), $\times 1.875$ (I.B.R.)

> [!question]- RJF3. Crushing resistance per pitch
> $P_c = n d t\sigma_c$

> [!question]- RJF4. Efficiency of a riveted joint
> $\eta = \min(P_t, P_s, P_c)/(p t \sigma_t)$

> [!question]- RJF5. Unwin's formula
> $d = 6\sqrt{t}$ (mm), for $t > 8$ mm

> [!question]- RJF6. I.B.R. maximum pitch
> $p_{max} = Ct + 41.28$ mm

> [!question]- RJF7. Back pitch, zig-zag and chain
> $0.33p + 0.67d$; $2d$

> [!question]- RJF8. Boiler shell thickness
> $t = PD/(2\sigma_t\eta_l) + 1$ mm

> [!question]- RJF9. Strap thickness, double equal straps
> $t_1 = 0.625t$

> [!question]- RJF10. Rivets in a circumferential joint
> $n = (D/d)^2 P/\tau$

> [!question]- RJF11. Eccentric joint: secondary shear
> $Pe = (F_1/l_1)\Sigma l^2$, $F_i = F_1 l_i/l_1$

> [!question]- RJF12. Resultant rivet load
> $R = \sqrt{P_s^2 + F^2 + 2P_sF\cos\theta}$

> [!question]- RJF13. Finite-width plate capacities (width L, n rivets in one row, driven hole diameter D)
> $F_u = S_t t L$, $F_t = S_t t (L - nD)$, $F_s = S_s n\frac{\pi}{4}D^2$, $F_b = S_b n t D$


## Problems with fresh numbers

### RJ1

A lap joint with 1 rivet(s) per pitch joins 8 mm plates with 20 mm rivets at 50 mm pitch. $\sigma_t$ = 100, $\tau$ = 80, $\sigma_c$ = 160 MPa. Use the rivet diameter as given.

> [!question]- Part 1. Find the tearing, shearing and crushing resistances per pitch.
> **Hint**
>
> Single shear in a lap joint.
>
> **Work**
>
> $P_t = 24,000$, $P_s = 25,133$, $P_c = 25,600$ N
>
> **Answer:** $P_t = 24,000$ N; $P_s = 25,133$ N; $P_c = 25,600$ N

> [!question]- Part 2. Find the efficiency.
> **Hint**
>
> least over $p t\sigma_t$
>
> **Work**
>
> $\eta = 60.0$%
>
> **Answer:** $\eta = 60.00$ %

### RJ2

A double riveted double cover butt joint: 20 mm plates, 25 mm rivets at 90 mm pitch; $\sigma_t$ = 120, $\tau$ = 90, $\sigma_c$ = 180 MPa; double shear twice single.

> [!question]- Part 1. Find the efficiency of the joint.
> **Hint**
>
> $n = 2$, double shear factor 2, crushing $2dt\sigma_c$
>
> **Work**
>
> $P_t = 156,000$, $P_s = 176,715$, $P_c = 180,000$ N; $\eta = 72.2$%
>
> **Answer:** $\eta = 72.22$ %

### RJ3

A double riveted zig-zag lap joint for 16 mm plates uses 25 mm holes. $\sigma_t$ = 80, $\tau$ = 65 MPa.

> [!question]- Part 1. Find the pitch that balances tearing and shearing.
> **Hint**
>
> $(p - d)t\sigma_t = 2\frac{\pi}{4}d^2\tau$
>
> **Work**
>
> $P_s = 63,814$ N; $p = 74.9$ mm
>
> **Answer:** $p = 74.85$ mm

> [!question]- Part 2. Find the I.B.R. maximum pitch ($C$ = 2.62).
> **Hint**
>
> $p_{max} = Ct + 41.28$
>
> **Work**
>
> $p_{max} = 2.62 \times 16 + 41.28 = 83.20$ mm
>
> **Answer:** $p_{max} = 83.20$ mm

### RJ4

A boiler 1600 mm in diameter works at 1.5 MPa. $\sigma_t$ = 90 MPa and the longitudinal joint efficiency is 0.8. Do not round.

> [!question]- Part 1. Find the shell thickness with the I.B.R. corrosion allowance.
> **Hint**
>
> $t = PD/(2\sigma_t\eta) + 1$
>
> **Work**
>
> $t = 17.67$ mm
>
> **Answer:** $t = 17.67$ mm

> [!question]- Part 2. Find the rivet hole diameter by Unwin's formula.
> **Hint**
>
> $d = 6\sqrt{t}$
>
> **Work**
>
> $d = 6\sqrt{ 17.67 } = 25.22$ mm
>
> **Answer:** $d = 25.22$ mm

### RJ5

The circumferential lap joint of a boiler 1600 mm in diameter at 2 MPa uses 34.5 mm rivet holes; $\tau$ = 70 MPa.

> [!question]- Part 1. Find the number of rivets needed (unrounded).
> **Hint**
>
> $n\frac{\pi}{4}d^2\tau = \frac{\pi}{4}D^2P$
>
> **Work**
>
> $n = (1600/34.5)^2(2/70) = 61.5$
>
> **Answer:** $n = 61.45$

### RJ6

A bracket is held by 9 equal rivets in a 3 × 3 grid, columns 100 mm apart and rows 120 mm apart. A vertical load of 30 kN acts 500 mm from the centre rivet. $\tau$ = 40 MPa.

> [!question]- Part 1. Find the secondary shear load on a corner rivet.
> **Hint**
>
> $Pe = (F_1/l_1)\Sigma l^2$
>
> **Work**
>
> $l_1 = 156.2$; $\Sigma l^2 = 146,400$; $F_1 = 16,005$ N
>
> **Answer:** $F_1 = 16,005$ N

> [!question]- Part 2. Find the largest resultant load and the rivet hole diameter.
> **Hint**
>
> $\cos\theta = a/l_1$ on the corner rivets on the load side
>
> **Work**
>
> $P_s = 3,333$; $R = 18,318$ N; $d = 24.1$ mm
>
> **Answer:** $R = 18,318$ N; $d = 24.15$ mm

### RJ7

A 304.8 mm wide section of a single riveted lap joint uses 9.52 mm plates and 7 rivets of 15.87 mm diameter. Rivet holes are 1.58 mm larger than the rivets. Design stresses are $S_t$ = 750, $S_s$ = 589, and $S_b$ = 1500 kg/cm^2.

> [!question]- Part 1. Find the unpunched plate capacity $F_u$ and the tearing, shearing, and bearing capacities ($F_t$, $F_s$, $F_b$) in kg.
> **Hint**
>
> Convert lengths to cm and use driven hole diameter $D = d_r + c$ for all three failure modes.
>
> **Work**
>
> $D = 17.45$ mm (1.745 cm); $F_u = 21,762.7$, $F_t = 13,041.2$, $F_s = 9,860.4$, $F_b = 17,443.0$ kg
>
> **Answer:** $F_u = 21,762.7$ kg; $F_t = 13,041.2$ kg; $F_s = 9,860.4$ kg; $F_b = 17,443.0$ kg

> [!question]- Part 2. Find the efficiency of the riveted joint.
> **Hint**
>
> Divide $\min(F_t, F_s, F_b)$ by $F_u$.
>
> **Work**
>
> $\eta = 45.3$%
>
> **Answer:** $\eta = 45.31$ %


## Terms

> [!question]- RJT1. Pitch
> Centre-to-centre distance of adjacent rivets along the seam.

> [!question]- RJT2. Back pitch
> Perpendicular distance between centre lines of successive rows.

> [!question]- RJT3. Diagonal pitch
> Distance between rivets in adjacent rows of a zig-zag joint.

> [!question]- RJT4. Margin
> Centre of rivet hole to the nearest plate edge; 1.5d.

> [!question]- RJT5. Caulking
> Burring down a bevelled plate edge with a blunt tool to make the joint fluid tight.

> [!question]- RJT6. Fullering
> Sealing with a tool as thick as the plate; cleaner than caulking, has largely replaced it.

> [!question]- RJT7. Lozenge joint
> Structural butt joint with diamond riveting, rivets increasing toward the inner rows, for near-uniform strength.

> [!question]- RJT8. Zig-zag riveting
> Each rivet lies midway between two rivets of the adjacent row.


## Theory check

> [!question]- RJQ1. Why are lap joints used only for small loads?
> The two pulls are offset by a plate thickness and form a couple that bends the joint.

> [!question]- RJQ2. Which seam of a boiler is butt jointed, and why?
> The longitudinal seam; it carries the hoop stress, twice the longitudinal stress.

> [!question]- RJQ3. Upper limit of the efficiency, whatever the rivets?
> $(p - d)/p$, the net to gross width of the plate.

> [!question]- RJQ4. Why is the hole usually drilled in pressure vessels?
> Punching injures the metal around the hole.

> [!question]- RJQ5. Fourth failure path when the outer row has half the rivets?
> Tearing at the second row plus shearing of the outer-row rivet.

> [!question]- RJQ6. Why does the driven hole diameter (rivet diameter + 1/16 in or 1.5 mm) enter rivet shear and bearing calculations?
> Hot driving upsets the rivet shank radially until it fills the hole completely, so the effective rivet diameter equals the hole diameter.
