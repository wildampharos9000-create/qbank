---
type: drill
subject: Machine Design 2
lesson: "Khurmi Ch. 15 Levers"
pack: "[[Levers]]"
tags:
  - machine-design-2
  - drill
  - levers
---

# Levers - Drill

Practice drill paired with [[Levers]] (`md2-levers.drill.json`). Try every item from memory before opening the answer.

## Formulas from memory

> [!question]- LVF1. Mechanical advantage of a lever
> > [!success]- Answer
> > $W/P = l_2/l_1$

> [!question]- LVF2. Fulcrum reaction, forces at right angles
> > [!success]- Answer
> > $R_F = \sqrt{W^2 + P^2}$

> [!question]- LVF3. Fulcrum reaction, arms at angle $\theta$
> > [!success]- Answer
> > $R_F = \sqrt{W^2 + P^2 - 2WP\cos\theta}$

> [!question]- LVF4. Section modulus of a rectangular arm
> > [!success]- Answer
> > $Z = th^2/6$

> [!question]- LVF5. Pin sized by bearing
> > [!success]- Answer
> > $R = d\,l\,p_b$, $l = 1.25d$

> [!question]- LVF6. Hand lever shaft at the bearing
> > [!success]- Answer
> > $\frac{\pi}{16}d_1^3\tau = P\sqrt{l^2 + L^2}$

> [!question]- LVF7. Safety valve steam load
> > [!success]- Answer
> > $W = \frac{\pi}{4}D^2 p$

> [!question]- LVF8. Cranked lever design moments
> > [!success]- Answer
> > Handle $\frac{2}{3}Pl$; arm $1.25PL$

> [!question]- LVF9. Torsional moment of a rectangular cranked-lever arm
> > [!success]- Answer
> > $T = \frac{2}{9}Bt^2\tau$

> [!question]- LVF10. Standard exhaust rocker arm I-section modulus
> > [!success]- Answer
> > $Z = 12.33\,t^3$ (width $2.5t$, depth $6t$)

## Problems with fresh numbers

> [!question]- LV1. Bell crank lever
> A right-angled bell crank lever carries $4.5\text{ kN}$ on its $500\text{ mm}$ arm; the effort acts at right angles on the $150\text{ mm}$ arm. Bearing pressure on the fulcrum pin is $10\text{ MPa}$, pin length $1.25d$.
> 1. Find the effort $P$.
> 2. Find the fulcrum reaction $R_F$ and exact pin diameter $d$.
>
> > [!success]- Answer
> > 1. $P = 4.5 \times 10^3 \times 500 / 150 = 15\,000\text{ N}$
> > 2. $R_F = \sqrt{4500^2 + 15\,000^2} = 15\,660\text{ N}$; $d = \sqrt{15\,660 / (1.25 \times 10)} = 35.4\text{ mm}$

> [!question]- LV2. Lever safety valve
> A lever safety valve $70\text{ mm}$ in diameter blows off at $1\text{ MPa}$. The valve link is $80\text{ mm}$ and the weight is $880\text{ mm}$ from the fulcrum.
> 1. Find the dead weight $P$ needed at the end.
> 2. Find the fulcrum reaction $R_F$.
>
> > [!success]- Answer
> > 1. $W = \frac{\pi}{4}(70)^2(1) = 3848\text{ N}$; $P = 3848.5 \times 80 / 880 = 349.9\text{ N}$
> > 2. $R_F = W - P = 3499\text{ N}$

> [!question]- LV3. Foot / hand lever shaft and arm
> A lever $1000\text{ mm}$ long (shaft centre to effort) takes $800\text{ N}$. $\tau = 70\text{ MPa}$, $\sigma_t = 73\text{ MPa}$. The arm is rectangular with width $3$ times thickness.
> 1. Find the shaft diameter $d$ from torsion.
> 2. Find the arm thickness $t$ at $60\text{ mm}$ from the shaft centre.
>
> > [!success]- Answer
> > 1. $d = \left(\frac{16 \times 800 \times 1000}{\pi \times 70}\right)^{1/3} = 38.8\text{ mm}$
> > 2. $t = \left(\frac{6 \times 800 \times (1000 - 60)}{3^2 \times 73}\right)^{1/3} = 19.0\text{ mm}$

> [!question]- LV4. Cranked lever handle and journal
> A cranked lever has handle length $300\text{ mm}$, arm length $400\text{ mm}$, and bearing overhang $100\text{ mm}$ from the arm centreline. Effort $400\text{ N}$ acts at $2/3$ of the handle length. $\sigma_b = 50\text{ MPa}$, $\tau = 40\text{ MPa}$.
> 1. Find the handle diameter $d$ from bending.
> 2. Find the journal diameter $D$ at the bearing.
>
> > [!success]- Answer
> > 1. $M = \frac{2}{3}(400)(300) = 80\,000\text{ N}\cdot\text{mm}$; $d = \left(\frac{32 \times 80\,000}{\pi \times 50}\right)^{1/3} = 25.4\text{ mm}$
> > 2. $T_e = 400\sqrt{(200 + 100)^2 + 400^2} = 200\,000\text{ N}\cdot\text{mm}$; $D = \left(\frac{16 \times 200\,000}{\pi \times 40}\right)^{1/3} = 29.4\text{ mm}$

> [!question]- LV5. Exhaust valve rocker arm
> An exhaust valve rocker arm has equal arms of $250\text{ mm}$ inclined at $160^\circ$, carrying $5000\text{ N}$ at each end. Bearing pressure $7\text{ MPa}$ ($l = 1.25d$), allowable bending stress $70\text{ MPa}$, boss outer diameter $2d$.
> 1. Find the fulcrum reaction $R_F$ and exact fulcrum pin diameter $d$.
> 2. Find the web thickness $t$ of a standard I-section arm ($Z = 12.33t^3$) at the boss edge.
>
> > [!success]- Answer
> > 1. $R_F = 5000\sqrt{2 - 2\cos 160^\circ} = 9848\text{ N}$; $d = \sqrt{9848 / (1.25 \times 7)} = 33.5\text{ mm}$
> > 2. $M = 5000(250 - 33.55) = 1\,082\,258\text{ N}\cdot\text{mm}$; $t = \left(\frac{1\,082\,258}{12.33 \times 70}\right)^{1/3} = 10.8\text{ mm}$

## Terms

> [!question]- LVT1. Leverage
> > [!success]- Answer
> > Ratio of effort arm to load arm.

> [!question]- LVT2. First type lever
> > [!success]- Answer
> > Fulcrum between load and effort; e.g. rocker arm, bell crank in signalling.

> [!question]- LVT3. Second type lever
> > [!success]- Answer
> > Load between fulcrum and effort; e.g. lever safety valve.

> [!question]- LVT4. Third type lever
> > [!success]- Answer
> > Effort between fulcrum and load; M.A. below 1; e.g. tongs.

> [!question]- LVT5. Bell crank lever
> > [!success]- Answer
> > Lever with two arms at right angles.

> [!question]- LVT6. Rocker arm
> > [!success]- Answer
> > First-type angled lever that transfers cam lift to open an overhead engine valve.

> [!question]- LVT7. Gunmetal or phosphor-bronze bush
> > [!success]- Answer
> > Replaceable 2 to 3 mm sleeve pressed into a lever eye to absorb pin wear.

## Theory check

> [!question]- LVQ1. Usual manufacturing method for levers?
> > [!success]- Answer
> > Forging.

> [!question]- LVQ2. Full force on a hand lever and a foot lever?
> > [!success]- Answer
> > About 400 N and 800 N.

> [!question]- LVQ3. Why use the same pin at load point and fulcrum?
> > [!success]- Answer
> > Loads are similar, and fewer spare sizes are needed.

> [!question]- LVQ4. Why is an I-section preferred for an exhaust valve rocker arm?
> > [!success]- Answer
> > It gives high bending section modulus with low mass and low oscillating inertia.

> [!question]- LVQ5. In a lever safety valve, which pin carries the largest load?
> > [!success]- Answer
> > The valve-link pin A (carries full steam load $W$, which exceeds fulcrum reaction $W - P$).

> [!question]- LVQ6. Why is a lever arm tapered from the boss toward the load end?
> > [!success]- Answer
> > Bending moment drops linearly to zero at the load pin, so tapering saves weight and material.
