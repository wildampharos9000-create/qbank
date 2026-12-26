---
type: drill-set
generated: drill_to_md
drill: md1-power-screws
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Lesson 06 Power Screws"
companion: "[[Power Screws]]"
tags:
  - drill
---
# Power Screws - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Power Screws]].

## Formulas from memory

> [!question]- POF1. Mean diameter, square thread
> $d_m = d - p/2$

> [!question]- POF2. Lead
> $L = n\,p$

> [!question]- POF3. Lead angle
> $\tan\alpha = L/(\pi d_m)$

> [!question]- POF4. Friction angle
> $\tan\phi = \mu$

> [!question]- POF5. Effective friction
> $\mu' = \mu\sec\beta$

> [!question]- POF6. Effort to raise
> $P = W\,\dfrac{\tan\alpha + \mu'}{1 - \mu'\tan\alpha} = W\tan(\alpha + \phi')$

> [!question]- POF7. Effort to lower
> $P = W\,\dfrac{\mu' - \tan\alpha}{1 + \mu'\tan\alpha} = W\tan(\phi' - \alpha)$

> [!question]- POF8. Thread torque
> $T = P\,d_m/2$

> [!question]- POF9. Collar torque
> $T_c = \mu_c W R_c$, $R_c = (D_o + D_i)/4$

> [!question]- POF10. Total torque
> $T_{total} = T_{thread} + T_{collar}$

> [!question]- POF11. Self-locking
> $\mu' \ge \tan\alpha$

> [!question]- POF12. Nut speed
> $V_L = L\,N/60$

> [!question]- POF13. Screw speed
> $N = V_L/L$

> [!question]- POF14. Power
> $P_{in} = T_{total}\,(2\pi N/60)$; $P_{out} = W V_L$

> [!question]- POF15. Efficiency
> $\eta = \dfrac{WL}{2\pi T_{total}} = \dfrac{T_0}{T_{total}}$, $T_0 = \dfrac{W d_m}{2}\tan\alpha$

> [!question]- POF16. Efficiency, square thread, no collar
> $\eta = \tan\alpha/\tan(\alpha + \phi)$

> [!question]- POF17. Square
> 0° ; 1.000

> [!question]- POF18. Acme
> 14.5° ; 1.033

> [!question]- POF19. Metric trapezoidal
> 15° ; 1.035

> [!question]- POF20. V
> 30° ; 1.155

> [!question]- POF21. Collar torque (uniform pressure)
> $T_c = \dfrac{2}{3}\mu_c W \dfrac{R_o^3 - R_i^3}{R_o^2 - R_i^2}$

> [!question]- POF22. Maximum square-thread efficiency (no collar)
> $\eta_{\max} = \dfrac{1 - \sin\phi}{1 + \sin\phi}$ at $\alpha = 45^\circ - \phi/2$

> [!question]- POF23. Core direct stress, torsional shear, and combined max shear
> $\sigma_c = \dfrac{4W}{\pi d_c^2}$, $\tau = \dfrac{16T}{\pi d_c^3}$, $\tau_{\max} = \dfrac{1}{2}\sqrt{\sigma_c^2 + 4\tau^2}$ ($d_c = d_o - p$)

> [!question]- POF24. Thread bearing pressure and nut height
> $p_b = \dfrac{W}{\pi d_m t n}$ ($t = p/2$); $h_{\text{nut}} = n\,p$; thread shear $\tau_s = \dfrac{W}{\pi n d_c t}$

> [!question]- POF25. Differential and compound screw net advance per turn
> Differential (same hand): $L_{\text{net}} = p_1 - p_2$; compound (opposite hands): $L_{\text{net}} = p_1 + p_2$


## Problems with fresh numbers

### PS1

A screw jack has single-start square threads of 60 mm mean diameter and 8 mm pitch and raises 10 kN. The thrust collar has a mean radius of 30 mm. $\mu = 0.15$ for the threads and 0.15 for the collar.

> [!question]- Part 1. Find $\tan\alpha$ and the tangential effort at the threads.
> **Hint**
>
> $\tan\alpha = p/(\pi d_m)$; $P = W(\tan\alpha + \mu)/(1 - \mu\tan\alpha)$
>
> **Work**
>
> $\tan\alpha = 0.0424$
>
> $P = 1,936.7$ N
>
> **Answer:** $\tan\alpha = 0.04244$; $P = 1,936.7$ N

> [!question]- Part 2. Find the thread torque, the collar torque and the total.
> **Hint**
>
> $T = P d_m/2$; $T_c = \mu_c W R_c$
>
> **Work**
>
> $T_{thread} = 58.10$ N·m; $T_{collar} = 45.00$ N·m; total $103.10$ N·m
>
> **Answer:** $T_{thread} = 58.10$ N·m; $T_{collar} = 45.00$ N·m; $T_{total} = 103.10$ N·m

> [!question]- Part 3. Find the overall efficiency.
> **Hint**
>
> $\eta = WL/(2\pi T_{total})$
>
> **Work**
>
> $\eta = 12.35$ %
>
> **Answer:** $\eta = 12.35$ %

### PS2

A motor-driven screw moves a nut against 75 kN at 300 mm/min. Single square thread, 6 mm pitch, 36 mm major diameter, $\mu = 0.12$.

> [!question]- Part 1. Find the mean diameter and the torque.
> **Hint**
>
> $d_m = d_o - p/2$; $T = P d_m/2$
>
> **Work**
>
> $d_m = 33$ mm; $\tan\alpha = 0.0579$; $P = 13,434$ N
>
> $T = 221.66$ N·m
>
> **Answer:** $d_m = 33.00$ mm; $T = 221.66$ N·m

> [!question]- Part 2. Find the screw speed and the motor power.
> **Hint**
>
> $N = v/\text{lead}$; power $= T\omega$
>
> **Work**
>
> $N = 300/6 = 50.0$ rpm
>
> Power $= 221.66 \times 2\pi(50.0)/60 = 1,161$ W
>
> **Answer:** $N = 50.00$ rpm; $P = 1,161$ W

### PS3

A square-threaded screw of 40 mm mean diameter and 8 mm lead holds a load of 8 kN. $\mu = 0.18$.

> [!question]- Part 1. Find the torque to lower the load (threads only).
> **Hint**
>
> $T = (Wd_m/2)(\mu - \tan\alpha)/(1 + \mu\tan\alpha)$
>
> **Work**
>
> $\tan\alpha = 0.0637$, less than $\mu$, so the screw is self-locking
>
> $T_{lower} = 18.40$ N·m
>
> **Answer:** $T_{lower} = 18.40$ N·m

> [!question]- Part 2. Find the torque to raise it and the thread efficiency.
> **Hint**
>
> $\eta = \tan\alpha/\tan(\alpha + \phi)$
>
> **Work**
>
> $T_{raise} = 39.44$ N·m; $\eta = 25.8$ %
>
> **Answer:** $T_{raise} = 39.44$ N·m; $\eta = 25.83$ %

### PS4

An Acme screw (29° thread) has a mean diameter of 36 mm and a lead of 5 mm, with $\mu = 0.15$. It raises 20 kN; there is no collar.

> [!question]- Part 1. Find the effective coefficient of friction.
> **Hint**
>
> $\mu' = \mu\sec\beta$, $\beta = 14.5°$
>
> **Work**
>
> $\mu' = 0.15/\cos 14.5° = 0.1549$
>
> **Answer:** $\mu' = 0.1549$

> [!question]- Part 2. Find the torque to raise the load and the efficiency.
> **Hint**
>
> Square-thread formula with $\mu'$
>
> **Work**
>
> $\tan\alpha = 0.0442$
>
> $T = 72.2$ N·m; $\eta = 22.0$ %
>
> **Answer:** $T = 72.19$ N·m; $\eta = 22.05$ %

### PS5

A nut carries 600 N on a flat face of 60 mm inside and 90 mm outside diameter, $\mu_c = 0.15$. The screw has 10 mm pitch and turns so that the nut advances at 3 m/min.

> [!question]- Part 1. Find the mean collar radius and the collar torque.
> **Hint**
>
> $R_c = (D_i + D_o)/4$; $T_c = \mu_c W R_c$
>
> **Work**
>
> $R_c = 37.5$ mm; $T_c = 3.375$ N·m
>
> **Answer:** $R_c = 37.50$ mm; $T_c = 3.375$ N·m

> [!question]- Part 2. Find the speed of rotation.
> **Hint**
>
> $N = V_L/p$
>
> **Work**
>
> $N = 3 \times 1000/10 = 300$ rpm
>
> **Answer:** $N = 300.0$ rpm

### PS6

A lathe lead screw has single-start Acme threads ($29^\circ$) of 50 mm outside diameter and 10 mm pitch, exerting an axial force of 2500 N at 40 rpm. The thrust collar has 120 mm outside diameter and 50 mm inside diameter (uniform wear). Use $\mu = 0.14$ for the threads and $\mu_c = 0.14$ for the collar.

> [!question]- Part 1. Find the effective friction coefficient $\mu'$ and total torque $T_{\text{total}}$.
> **Hint**
>
> $d_m = d_o - p/2$; $\mu' = \mu/\cos 14.5^\circ$; $T_{\text{total}} = T_{\text{thread}} + \mu_c W R_c$
>
> **Work**
>
> $d_m = 45.0$ mm; $\tan\alpha = 0.07074$; $\mu' = 0.14461$
>
> $T_{\text{thread}} = 12.238$ N·m; $T_{\text{collar}} = 14.875$ N·m; $T_{\text{total}} = 27.113$ N·m
>
> **Answer:** $\mu' = 0.1446$; $T_{\text{total}} = 27.11$ N·m

> [!question]- Part 2. Find the input power and overall efficiency.
> **Hint**
>
> $P_{\text{in}} = T_{\text{total}}(2\pi N/60)$; $\eta = T_0 / T_{\text{total}}$
>
> **Work**
>
> $P_{\text{in}} = 113.6$ W; $\eta = 14.68$ %
>
> **Answer:** $P_{\text{in}} = 113.6$ W; $\eta = 14.68$ %

### PS7

A double-start square-threaded power screw of 30 mm nominal diameter and 5 mm pitch carries an axial compressive load of 15 kN. The thrust collar has 50 mm outer and 20 mm inner diameter (uniform wear). Use $\mu = 0.2$, $\mu_c = 0.15$, and allowable thread bearing pressure $p_b = 5.8$ MPa.

> [!question]- Part 1. Find the total torque to raise the load.
> **Hint**
>
> $L = 2p$; $T_{\text{total}} = (W d_m/2)\dfrac{\tan\alpha + \mu}{1 - \mu\tan\alpha} + \mu_c W R_c$
>
> **Work**
>
> $d_m = 27.5$ mm; $\tan\alpha = 0.11575$; $T_{\text{thread}} = 66.67$ N·m; $T_{\text{collar}} = 39.38$ N·m; $T_{\text{total}} = 106.04$ N·m
>
> **Answer:** $T_{\text{total}} = 106.04$ N·m

> [!question]- Part 2. Find the maximum shear stress in the screw core at minor diameter $d_c$ (under full torque $T_{\text{total}}$).
> **Hint**
>
> $d_c = d_o - p$; $\sigma_c = 4W/(\pi d_c^2)$; $\tau = 16T_{\text{total}}/(\pi d_c^3)$; $\tau_{\max} = \tfrac{1}{2}\sqrt{\sigma_c^2 + 4\tau^2}$
>
> **Work**
>
> $d_c = 25.0$ mm; $\sigma_c = 30.56$ MPa; $\tau = 34.56$ MPa; $\tau_{\max} = 37.79$ MPa
>
> **Answer:** $\tau_{\max} = 37.79$ MPa

> [!question]- Part 3. Find the minimum number of engaged nut threads (unrounded) required by bearing pressure.
> **Hint**
>
> $n = W / (\pi d_m t p_b)$ with $t = p/2$
>
> **Work**
>
> $n = 15 \times 10^3 / [\pi(27.5)(5/2)(5.8)] = 11.97$
>
> **Answer:** $n = 11.97$ threads


## Terms

> [!question]- POT1. Define or state: Power screw.
> A **power screw**, also called a **translation screw**, converts **rotary motion into translatory (linear) motion** and transmits power in doing so.

> [!question]- POT2. Define or state: Effective coefficient of friction.
> $\mu' = \mu\sec\beta = \dfrac{\mu}{\cos\beta}$, and the effective friction angle is $\phi' = \arctan\mu'$.
>
>

> [!question]- POT3. Define or state: Self-locking screw.
> A screw is **self-locking** when the load cannot turn it backward by itself: an effort must be applied to lower the load.
>
> Condition: $\phi' \ge \alpha$, that is $\mu\sec\beta \ge \tan\alpha$. The lowering torque is then positive.

> [!question]- POT4. Define or state: Overhauling screw.
> A screw is **overhauling** when the load drives it backward unless it is held.
>
> Condition: $\phi' < \alpha$, that is $\mu\sec\beta < \tan\alpha$. The lowering torque is negative: a torque must be applied to hold the load back.

> [!question]- POT5. Differential screw
> A power screw with two same-hand threads of different pitches ($p_1 > p_2$), giving a fine net advance $p_1 - p_2$ per turn using strong coarse threads.

> [!question]- POT6. Compound screw
> A power screw with two opposite-hand threads (right-hand and left-hand), giving fast relative travel $p_1 + p_2$ per turn while staying self-locking.


## Theory check

> [!question]- POC1. For the screw of Worked Example 1, find the torque at the threads needed to lower the load, ignoring the collar.
> $T_{lower} = \dfrac{W d_m}{2}\cdot\dfrac{\mu - \tan\alpha}{1 + \mu\tan\alpha} = (10\,000)(0.025)\dfrac{0.15 - 0.0796}{1 + (0.15)(0.0796)} = 17.4\ \text{N·m}$. It is positive, so the screw is self-locking and must be turned to bring the load down.

> [!question]- POC2. A square-threaded screw has a mean diameter of 40 mm and a lead of 16 mm, with $\mu = 0.10$. Is it self-locking?
> $\tan\alpha = 16/(\pi \times 40) = 0.127$, which is greater than $\mu = 0.10$. The lead angle exceeds the friction angle, so the screw overhauls: the load will run it back.

> [!question]- POC3. An Acme screw (29°) has a mean diameter of 30 mm, a lead of 6 mm and $\mu = 0.12$. Find the torque to raise 20 kN, with no collar, and the efficiency.
> $\tan\alpha = 6/(\pi \times 30) = 0.0637$. $\mu' = 0.12 \times 1.033 = 0.1239$. $T = (20\,000)(0.015)\dfrac{0.0637 + 0.1239}{1 - (0.1239)(0.0637)} = 56.7\ \text{N·m}$. $\eta = \dfrac{\tan\alpha}{\tan(\alpha + \phi')} = 0.0637 \times \dfrac{1 - 0.00789}{0.1876} = 33.7\ \%$.

> [!question]- POC4. Why does collar friction add to the torque both when raising and when lowering?
> Friction at the collar opposes relative rotation in whichever direction it occurs. It does not depend on which way the load moves along the axis.

> [!question]- POC5. A screw has a pitch of 5 mm and three starts and turns at 120 rpm. Find the speed of the nut.
> Lead $= 3 \times 5 = 15\ \text{mm}$. $V_L = (15)(120)/60 = 30\ \text{mm/s}$ (1.8 m/min).

> [!question]- POC6. Why can a self-locking screw never be more than 50 % efficient?
> Self-locking requires $\phi \ge \alpha$. At $\alpha = \phi$, $\eta = \tan\phi/\tan 2\phi = \tfrac{1}{2}(1 - \tan^2\phi) < 0.5$, and efficiency falls further as $\alpha$ becomes smaller than $\phi$.

> [!question]- POC7. Rank square, Acme and V threads by the torque needed to raise the same load with the same $\mu$, $d_m$ and lead.
> Square least, Acme slightly more ($1.033\mu$), V most ($1.155\mu$). The effective friction rises with the flank angle.

> [!question]- POC8. In Worked Example 2 the thread is changed to a double start with the same pitch, and the nut speed is kept at 300 mm/min. What happens to the screw speed?
> The lead becomes 12 mm, so $N = 300/12 = 25\ \text{rpm}$, half as fast. The lead angle doubles, so the torque rises and the efficiency improves.

> [!question]- POC9. Why is the screw spindle made of steel while the nut is made of bronze or cast iron?
> Dissimilar metals reduce friction and prevent galling under continuous sliding, and the softer, cheaper nut wears preferentially so it can be replaced instead of the screw.

> [!question]- POC10. Which failure check normally governs the height of a power-screw nut: thread bearing pressure or thread root shear?
> Thread bearing pressure (wear) governs the required number of engaged threads $n$ and nut height $h = n p$; thread shear stress is checked afterwards and is typically much lower.
