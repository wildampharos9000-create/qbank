---
type: drill-set
generated: drill_to_md
drill: md1-cotter-knuckle
area: Machine Design, Materials and Shop Practice
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Khurmi Ch. 12 Cotter and Knuckle Joints"
companion: "[[Cotter and Knuckle Joints]]"
board-subject: MD
tags:
  - drill
---
# Cotter and Knuckle Joints - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Cotter and Knuckle Joints]].

## Formulas from memory

> [!question]- CKF1. Spigot in tension across the slot
> $P = (\tfrac{\pi}{4}d_2^2 - d_2 t)\sigma_t$

> [!question]- CKF2. Cotter in shear
> $P = 2bt\tau$ (double shear)

> [!question]- CKF3. Crushing of rod or cotter
> $P = d_2 t\sigma_c$

> [!question]- CKF4. Socket in tension across the slot
> $P = [\tfrac{\pi}{4}(d_1^2 - d_2^2) - (d_1 - d_2)t]\sigma_t$

> [!question]- CKF5. Socket collar: crushing and shear
> $P = (d_4 - d_2)t\sigma_c$; $P = 2(d_4 - d_2)c\tau$

> [!question]- CKF6. Spigot collar: crushing and shear
> $P = \tfrac{\pi}{4}(d_3^2 - d_2^2)\sigma_c$; $P = \pi d_2 t_1 \tau$

> [!question]- CKF7. Knuckle pin in shear
> $P = 2\cdot\tfrac{\pi}{4}d_1^2\tau$

> [!question]- CKF8. Knuckle eye and fork in tension
> eye $P = (d_2 - d_1)t\sigma_t$; fork $P = (d_2 - d_1)2t_1\sigma_t$

> [!question]- CKF9. Knuckle pin bending moment
> $M = \tfrac{P}{2}(\tfrac{t_1}{3} + \tfrac{t}{4})$

> [!question]- CKF10. Knuckle joint proportions
> $d_1 = d$, $d_2 = 2d$, $d_3 = 1.5d$, $t = 1.25d$, $t_1 = 0.75d$, $t_2 = 0.5d$

> [!question]- CKF11. Turnbuckle design load and rod
> $P_d = 1.3P$; $P_d = \tfrac{\pi}{4}d_c^2\sigma_t$

> [!question]- CKF12. Gib and cotter strap end: tension, slot thickness, and double shear
> $P = 2B_1 t_1\sigma_t$; $t_3(B_1 - t) = t_1 B_1$; $P = 2Bt\tau$ (1 gib: $b_1 = 0.55B$, $b = 0.45B$)

> [!question]- CKF13. Cotter bending stress in a socket and spigot joint
> $\sigma_b = \dfrac{P(d_4 + 0.5d_2)}{2tb^2}$

## Problems with fresh numbers

### CK1

A socket and spigot cotter joint carries 30 kN. $\sigma_t$ = 50 MPa, $\tau$ = 40 MPa, $\sigma_c$ = 90 MPa. Take the cotter thickness as $d_2/4$ and do not round.

> [!question]- Part 1. Find the rod diameter.
> **Hint**
>
> $P = \tfrac{\pi}{4}d^2\sigma_t$
>
> **Work**
>
> $d = \sqrt{4(30 \times 10^3)/(\pi \times 50)} = 27.6$ mm
>
> **Answer:** $d = 27.64$ mm

> [!question]- Part 2. Find the spigot diameter from tension and from crushing; keep the larger.
> **Hint**
>
> tension $P = (\pi/4 - 1/4)d_2^2\sigma_t$; crushing $P = d_2^2\sigma_c/4$
>
> **Work**
>
> tension $33.5$ mm; crushing $36.5$ mm; $d_2 = 36.5$ mm
>
> **Answer:** $d_2 = 36.51$ mm

> [!question]- Part 3. Find the cotter width.
> **Hint**
>
> $P = 2bt\tau$, $t = d_2/4$
>
> **Work**
>
> $t = 9.13$ mm; $b = 30 \times 10^3/(2 \times 9.13 \times 40) = 41.1$ mm
>
> **Answer:** $b = 41.08$ mm

### CK2

A knuckle joint transmits 80 kN; permissible tensile stress 70 MPa.

> [!question]- Part 1. Find the rod diameter (unrounded).
> **Hint**
>
> $P = \tfrac{\pi}{4}d^2\sigma_t$
>
> **Work**
>
> $d = 38.1$ mm
>
> **Answer:** $d = 38.15$ mm

### CK3

A knuckle joint for 100 kN has a 36 mm rod and standard proportions ($d_1 = d$, $d_2 = 2d$, $t = 1.25d$, $t_1 = 0.75d$).

> [!question]- Part 1. Find the shear stress in the pin.
> **Hint**
>
> double shear
>
> **Work**
>
> $\tau = 100 \times 10^3/[2(\pi/4)(36)^2] = 49.1$ MPa
>
> **Answer:** $\tau = 49.12$ MPa

> [!question]- Part 2. Find the tensile stress in the single eye and in the fork.
> **Hint**
>
> eye $(d_2 - d_1)t$; fork $(d_2 - d_1)2t_1$
>
> **Work**
>
> eye $61.7$ MPa; fork $51.4$ MPa
>
> **Answer:** $\sigma_{\text{eye}} = 61.73$ MPa; $\sigma_{\text{fork}} = 51.44$ MPa

### CK4

A turnbuckle carries 50 kN. $\sigma_t$ = 80 MPa, $\tau$ = 40 MPa. An M39 rod (core diameter 34.093 mm) is chosen.

> [!question]- Part 1. Find the required core diameter.
> **Hint**
>
> $P_d = 1.3P = \tfrac{\pi}{4}d_c^2\sigma_t$
>
> **Work**
>
> $P_d = 65.0$ kN; $d_c = 32.2$ mm
>
> **Answer:** $d_c = 32.16$ mm

> [!question]- Part 2. Find the coupler nut length from thread shear.
> **Hint**
>
> $P_d = \pi d_c l\tau$
>
> **Work**
>
> $l = 65.0 \times 10^3/(\pi \times 34.093 \times 40) = 15.2$ mm (use at least $d$)
>
> **Answer:** $l = 15.17$ mm

### CK5

A sleeve and cotter joint carries 40 kN with $\sigma_t$ = 60 MPa. The enlarged rod end is 52 mm and the cotter is $d_2/4$ thick.

> [!question]- Part 1. Find the outside diameter of the sleeve (unrounded).
> **Hint**
>
> $P = [\tfrac{\pi}{4}(d_1^2 - d_2^2) - (d_1 - d_2)t]\sigma_t$
>
> **Work**
>
> $t = 13.0$ mm; solve the quadratic: $d_1 = 60.8$ mm
>
> **Answer:** $d_1 = 60.82$ mm

### CK6

The strap end of a connecting rod (single gib and cotter) carries 50 kN. The adjacent circular rod diameter is 80 mm ($B_1 = d$, $t = B_1/4$). Permissible stresses are $\sigma_t$ = 25 MPa in the strap and $\tau$ = 20 MPa in the gib and cotter. Do not round intermediate values.

> [!question]- Part 1. Find the strap thickness $t_1$ at the thinnest section and $t_3$ at the cotter slot.
> **Hint**
>
> $P = 2B_1 t_1\sigma_t$; $t_3(B_1 - t) = t_1 B_1$
>
> **Work**
>
> $t = 20.00$ mm; $t_1 = 50 \times 10^3/(2 \times 80 \times 25) = 12.5$ mm; $t_3 = 12.50 \times 80/(80 - 20.00) = 16.7$ mm
>
> **Answer:** $t_1 = 12.50$ mm; $t_3 = 16.67$ mm

> [!question]- Part 2. Find the combined width $B$ of gib and cotter, plus the gib width $b_1$ and cotter width $b$.
> **Hint**
>
> $P = 2Bt\tau$; $b_1 = 0.55B$, $b = 0.45B$
>
> **Work**
>
> $B = 50 \times 10^3/(2 \times 20.00 \times 20) = 62.5$ mm; $b_1 = 34.4$ mm; $b = 28.1$ mm
>
> **Answer:** $B = 62.50$ mm; $b_1 = 34.38$ mm; $b = 28.13$ mm

## Terms

> [!question]- CKT1. Cotter
> Flat wedge-shaped piece of rectangular section, tapered in width, driven through slots to join two coaxial rods.

> [!question]- CKT2. Usual taper of a cotter
> 1 in 48 to 1 in 24; up to 1 in 8 with a locking device.

> [!question]- CKT3. Draw of a cotter
> The clearance taken up when the cotter is driven, 2 to 3 mm.

> [!question]- CKT4. Spigot
> The end of a rod that enters the socket of the other rod.

> [!question]- CKT5. Gib
> Mild steel piece of the same thickness and taper as the cotter that holds the strap sides together.

> [!question]- CKT6. Knuckle joint
> Eye-and-fork joint with a pin, for two rods in tension that need small angular movement.

> [!question]- CKT7. Turnbuckle
> Coupler with right- and left-hand threads that adjusts the length and tension of two tie rods.

## Theory check

> [!question]- CKQ1. What carries the compressive load in a socket and spigot joint?
> The collar on the spigot, bearing on the socket end.

> [!question]- CKQ2. Why is the knuckle pin made as large as the rod?
> It is loose in the fork and bends as well as shears; $d_1 = d$ leaves a margin for bending.

> [!question]- CKQ3. Why is the fork made thicker than half the eye?
> To stop the forks spreading, which would bend the pin more.

> [!question]- CKQ4. Why does a strap-end joint need a gib?
> A cotter alone springs the strap sides apart by friction; the gib holds them and gives a larger bearing surface.

> [!question]- CKQ5. Why is a turnbuckle designed for 1.3P?
> Tightening adds torsional shear; the combined principal stress is about 1.21 times the direct stress, rounded up for friction.

> [!question]- CKQ6. Which way do the tapered edges of the two cotters face in a sleeve and cotter joint?
> Toward each other (toward the center of the sleeve), so driving both wedges draws the two rods together across the center clearance.

> [!question]- CKQ7. Why does a turnbuckle use one right-hand and one left-hand thread?
> So turning the central coupler draws both rods inward (or out) simultaneously to adjust tension without twisting the rods.
