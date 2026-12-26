---
type: drill-set
generated: drill_to_md
drill: md2-wire-ropes-chains
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives"
companion: "[[Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives]]"
tags:
  - drill
---
# Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives]].

## Formulas from memory

> [!question]- WRCF1. Wire rope bending stress and equivalent bending load (Khurmi SI)
> $\sigma_b = E_r d_w / D$, $W_b = \sigma_b A$ with $E_r = 84\text{ GPa}$

> [!question]- WRCF2. Wire rope static factor of safety (Faires / Llovido US convention)
> $N = (F_u - F_b) / F_t$, where $F_b = (E D_w / D_s) A_m$ and $E = 30 \times 10^6\text{ psi}$

> [!question]- WRCF3. Hoisting rope acceleration load and no-slack starting load
> $W_a = (W + w)a/g$ and $W_{st} = 2(W + w)$

> [!question]- WRCF4. Wire rope elastic stretch and absorbed strain energy
> $\delta = F L / (A_m E_r)$ and $U = \frac{1}{2} F \delta$ ($E_r = 12 \times 10^6\text{ psi}$ for $6\times 19$)

> [!question]- WRCF5. Drum or sheave bearing pressure and Faires fatigue factor of safety
> $p = 2 F_t / (D_r D_s)$ and $N_f = D_r D_s (p/\sigma_u)\sigma_u / (2 F_t)$

> [!question]- WRCF6. Grooved hoisting drum length and fleet angle
> $L_d = (\lceil L_{\text{rope}}/(\pi D) \rceil + n_{\text{dead}}) p_g$; $\tan\alpha = (L_d/2)/L_{\text{lead}}$ ($\alpha \le 2^\circ$ grooved, $\le 1.5^\circ$ plain)

> [!question]- WRCF7. Traction-sheave tension ratio and accelerating counterweight tension
> $F_1 / F_2 = e^{f\theta}$ ($\theta$ in rad); $F_2 = W_{\text{cw}}(1 - a/g)$ during upward car acceleration

> [!question]- WRCF8. Exact sprocket pitch circle diameter and maximum allowable chain pitch
> $D = p / \sin(180^\circ / T)$ and $p \le (900/n)^{2/3}$ ($p$ in in, $n$ in rpm)

> [!question]- WRCF9. Roller chain chordal speed fluctuation
> $v_{\min} = v_{\max}\cos(180^\circ/T)$, fractional variation $= 1 - \cos(180^\circ/T)$

> [!question]- WRCF10. Number of roller chain links (pitches) and fixed-center sag
> $K = 2C_p + (T_1+T_2)/2 + [(T_2-T_1)/(2\pi)]^2/C_p$ (round up even); $h = 0.433\sqrt{S^2 - C^2}$

> [!question]- WRCF11. ANSI link-plate fatigue and roller-bushing impact horsepower ratings
> $H_1 = 0.004 N_1^{1.08} n_1^{0.9} p^{3 - 0.07p}$ and $H_2 = K_r(100 N_1 / n_1)^{1.5} p^{0.8}$ ($K_r = 29$ for No. 40-240)

> [!question]- WRCF12. Roller chain pin-bushing bearing pressure
> $p_b = F_{\text{strand}} / [C_p(E + 2J)]$


## Problems with fresh numbers

### WRCP1

An $8 \times 19$ plow-steel wire rope ($d = 32$ mm, $d_w = 0.05d$, $\sigma_u = 1880$ MPa, $E_r = 84$ GPa, unit weight $0.0367d^2$ N/m) winds on a $2200$ mm drum to lift $W = 60$ kN from a depth of $900$ m at acceleration $a = 1.2$ m/s$^2$.

> [!question]- Part 1. Find the bending load $W_b$ (kN).
> **Hint**
>
> $W_b = (E_r d_w / D) A$, with $A = 152 (\pi/4) d_w^2$
>
> **Work**
>
> $d_w = 1.60$ mm, $A = 305.6$ mm$^2$, $\sigma_b = 61.09$ MPa, $W_b = 18,670$ N $= 18,670/1000$ kN
>
> **Answer:** $W_b = 18.67$ kN

> [!question]- Part 2. Find the Khurmi factor of safety during normal working and during no-slack starting.
> **Hint**
>
> $\text{FS}_{\text{work}} = W_u / (W + w + W_b)$; $\text{FS}_{\text{start}} = W_u / [2(W + w) + W_b]$
>
> **Work**
>
> $W_u = 574,555$ N, $w = 33,823$ N, $W_{\text{work}} = 112,493$ N, $W_{\text{start}} = 206,316$ N
>
> **Answer:** $FS_work = 5.107$; $FS_start = 2.785$

### WRCP2

A single $6 \times 19$ IPS wire rope ($D_r = 2$ in, $F_u = 42 D_r^2$ tons, $w = 1.6 D_r^2$ lb/ft, $D_w = 0.067 D_r$, $A_m = 0.4 D_r^2$) lifts a $20$-kip cage from a $400$-ft shaft on a $96$-in drum, accelerating from rest to $1200$ fpm in $8$ s.

> [!question]- Part 1. Compute the Faires static factor of safety $N = (F_u - F_b)/F_t$.
> **Hint**
>
> Use $E = 30\,000$ ksi for $F_b$ and convert $F_u$ from short tons to kips ($\times 2$).
>
> **Work**
>
> $a = 2.500$ ft/s$^2$, $F_t = 24.31$ kips, $F_u = 336.00$ kips, $F_b = 67.00$ kips, $N = 11.06$
>
> **Answer:** $N = 11.06$

> [!question]- Part 2. Compute the rope bearing pressure $p$ on the drum (psi).
> **Hint**
>
> $p = 2 F_t / (D_r D_s)$
>
> **Work**
>
> $p = 2(24.31 \times 1000)/(2 \times 96) = 253.2$ psi
>
> **Answer:** $p = 253.2$ psi

### WRCP3

A traction elevator drive wraps $540^\circ$ around a driving sheave ($f = 0.12$) with a $3600$-lb counterweight and upward car acceleration $a = 4$ ft/s$^2$.

> [!question]- Part 1. Find the counterweight tension $F_2$ and maximum tight-side tension $F_1$ without slip (lb).
> **Hint**
>
> $F_2 = W_{\text{cw}}(1 - a/g)$ and $F_1 = F_2 e^{f\theta}$ with $\theta$ in radians.
>
> **Work**
>
> $F_2 = 3,152.8$ lb, $\theta = 9.425$ rad, $F_1 = 9,769.5$ lb
>
> **Answer:** $F_2 = 3,152.8$ lb; $F_1 = 9,769.5$ lb

> [!question]- Part 2. Neglecting bending, find the minimum $6 \times 19$ MPS rope diameter $D_r$ ($F_u = 64\,000 D_r^2$ lb) for $N = 6$.
> **Hint**
>
> $D_r = \sqrt{6 F_1 / 64\,000}$
>
> **Work**
>
> $D_r = \sqrt{6(9,769.5)/64000} = 0.957$ in
>
> **Answer:** $D_r = 0.9570$ in

### WRCP4

A crane hoists a load through $30$ m using $2$-part reeving and a $16$ mm wire rope wound in a single layer on a helically grooved drum ($D = 30d$, groove pitch $p_g = d + 2$ mm, $3$ dead turns).

> [!question]- Part 1. Find the required grooved drum length $L_d$ (mm).
> **Hint**
>
> $L_{\text{rope}} = n_p H_{\text{lift}}$, $n_{\text{total}} = \lceil L_{\text{rope}}/(\pi D) \rceil + n_{\text{dead}}$, $L_d = n_{\text{total}} p_g$.
>
> **Work**
>
> $D = 480$ mm, $L_{\text{rope}} = 60$ m, $n_{\text{active}} = 39.79$, $n_{\text{total}} = 43$, $L_d = 774$ mm
>
> **Answer:** $L_d = 774.0$ mm

> [!question]- Part 2. Find the minimum lead distance $L_{\text{lead}}$ (m) to keep the fleet angle within $2^\circ$.
> **Hint**
>
> $L_{\text{lead}} = (L_d/2)/\tan 2^\circ$
>
> **Work**
>
> $L_{\text{lead}} = (774/2)/\tan 2^\circ = 11.08$ m
>
> **Answer:** $L_lead = 11.08$ m

### WRCP5

A roller chain of pitch $p = 0.75$ in runs on a driving sprocket with $N_1 = 21$ teeth turning at $n_1 = 900$ rpm (velocity ratio $2:1$).

> [!question]- Part 1. Compute the exact small-sprocket pitch circle diameter $D_1$ (in) and maximum chain speed $v_{\max}$ (fpm).
> **Hint**
>
> $D_1 = p/\sin(180^\circ/N_1)$ and $v_{\max} = \pi D_1 n_1 / 12$.
>
> **Work**
>
> $D_1 = 5.032$ in, $v_{\max} = 1,185.7$ fpm
>
> **Answer:** $D_1 = 5.032$ in; $v_max = 1,185.7$ fpm

> [!question]- Part 2. Compute the percent chordal speed fluctuation.
> **Hint**
>
> $(1 - \cos(180^\circ/N_1)) \times 100\%$
>
> **Work**
>
> $\Delta v / v_{\max} = (1 - \cos(180^\circ/21)) \times 100\% = 1.12\%$
>
> **Answer:** $Fluctuation = 1.117$ %

### WRCP6

An ANSI roller chain ($p = 0.75$ in, $K_r = 29$) on a $19$-tooth driving sprocket at $800$ rpm transmits $20$ hp with service factor $1.5$.

> [!question]- Part 1. Compute the link-plate fatigue rating $H_1$ and roller-bushing impact rating $H_2$ (hp/strand).
> **Hint**
>
> $H_1 = 0.004 N_1^{1.08} n_1^{0.9} p^{3 - 0.07p}$ and $H_2 = 29(100 N_1 / n_1)^{1.5} p^{0.8}$.
>
> **Work**
>
> $H_1 = 16.89$ hp/strand, $H_2 = 84.32$ hp/strand, governing $H_{\text{rated}} = 16.89$ hp/strand
>
> **Answer:** $H_1 = 16.89$ hp; $H_2 = 84.32$ hp

> [!question]- Part 2. Find the required ratio $H_{\text{design}} / H_{\text{rated}}$ (Faires straight strand count).
> **Hint**
>
> $H_{\text{design}} = \text{SF} \times H_{\text{nom}}$; divide by $\min(H_1, H_2)$.
>
> **Work**
>
> $H_{\text{design}} = 30.0$ hp, ratio $= 30.0 / 16.89 = 1.78$
>
> **Answer:** $Strands = 1.776$


## Terms

> [!question]- WRCT1. Regular (cross) lay
> Wire rope lay in which wires in each strand twist opposite to the strand helix around the core, balancing torque to resist untwisting.

> [!question]- WRCT2. Lang (parallel) lay
> Wire rope lay in which wires and strands twist in the same direction, improving wear resistance but requiring guide ways to prevent spinning.

> [!question]- WRCT3. Preformed wire rope
> Rope whose strands are mechanically shaped into their final helix before closing so residual internal stress is low and cut ends do not unlay.

> [!question]- WRCT4. IWRC (independent wire rope core)
> Small steel wire rope used as the central core to resist radiant heat and multilayer drum crushing, adding ~7.5% strength and ~10% weight.

> [!question]- WRCT5. Fleet angle
> Side lead angle between the rope line from the fixed lead sheave to the drum flange and the plane perpendicular to the drum axis (limit 1.5 deg plain, 2 deg grooved).

> [!question]- WRCT6. Dead turns on a hoisting drum
> Two to three permanent rope wraps kept on the drum at full pay-out so capstan friction relieves tension on the drum anchor clamp.

> [!question]- WRCT7. Multi-part reeving
> Looping a hoisting rope through pulley sheaves to divide static load by $n_p$ supporting parts while multiplying wound rope length by $n_p$.

> [!question]- WRCT8. Chordal (polygonal) action
> Cyclic linear speed pulsation of a roller chain as each rigid link rides between radius $D/2$ and $(D/2)\cos(180^\circ/T)$ once per sprocket tooth.

> [!question]- WRCT9. Silent (inverted-tooth) chain
> Power chain with angled link flanks that ride farther out on sprocket teeth as pitch stretches, self-compensating for wear at speeds up to 40 m/s.

> [!question]- WRCT10. ANSI roller chain numbering
> Drop the last digit (0 standard, 1 lightweight, 5 rollerless) and divide the remaining digits by 8 to obtain chain pitch in inches.


## Theory check

> [!question]- WRCQ1. Where does a wire rope contact a sheave groove, and why?
> It rests on the rounded groove bottom ($r_g \approx 0.53d$) rather than wedging on the flanks, because sidewall pinching crushes steel wires and accelerates fatigue.

> [!question]- WRCQ2. How does cold-drawn wire diameter affect tensile strength?
> Smaller wire diameter gives higher ultimate tensile strength because cold drawing refines and aligns the steel grain structure.

> [!question]- WRCQ3. Compare Khurmi and Faires/Llovido conventions for wire-rope static FS.
> Khurmi uses $E_r = 84$ GPa and puts $W_b$ in the denominator ($W_u/(W+w+W_b)$); Faires uses $E = 30\times 10^6$ psi and subtracts $F_b$ in the numerator ($(F_u - F_b)/F_t$).

> [!question]- WRCQ4. What is the strength penalty of splicing a wire rope vs. using a zinc spelter socket?
> Splicing reduces rope strength by 25 to 30%, whereas a zinc-filled spelter socket develops 100% of nominal breaking strength.

> [!question]- WRCQ5. Why does a wire rope absorb much more shock energy than a solid steel rod of equal outer diameter?
> Higher cold-drawn wire strength and a lower axial rope modulus ($E_r \approx 12\times 10^6$ vs. $30\times 10^6$ psi) allow much larger elastic stretch $\delta$ and strain energy $U = \frac{1}{2}F\delta$.

> [!question]- WRCQ6. Why should roller chain link count be even and driving sprocket teeth be odd?
> Even links eliminate weak cranked offset links, and odd pinion teeth distribute contact evenly across every roller to equalize wear.

> [!question]- WRCQ7. What are the three failure regimes of an ANSI roller chain as speed rises?
> Link-plate fatigue at low-to-moderate speed, roller-bushing impact at moderate-to-high speed, and pin-bushing galling at extreme speed.

> [!question]- WRCQ8. State the chain speed ceilings for Lubrication Types I, II, III, and IV.
> Type I manual $\le 300$ fpm, Type II drip $\le 1300$ fpm, Type III oil bath/disc $\le 2300$ fpm, Type IV oil stream $> 2300$ fpm.
