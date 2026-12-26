---
type: drill-set
generated: drill_to_md
drill: stat-dry-friction-and-applications
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Dry Friction and Applications"
companion: "[[Dry Friction and Applications - Reviewer]]"
tags:
  - drill
---
# Dry Friction and Applications - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Dry Friction and Applications - Reviewer]].

## Formulas from memory

> [!question]- DFF1. Limiting static friction force and general equilibrium bound before slip
> $$F_s = \mu_s N \qquad (\text{before slip: } F \le \mu_s N)$$ with $F_s, N$ in $\text{N}$, $\text{lbf}$, or $\text{kgf}$, and $\mu_s$ dimensionless.

> [!question]- DFF2. Kinetic friction force and angles of static and kinetic friction
> $$F_k = \mu_k N, \qquad \phi_s = \tan^{-1}\mu_s, \qquad \phi_k = \tan^{-1}\mu_k$$ where $\phi_s$ also equals the angle of repose on an incline.

> [!question]- DFF3. Tipping versus slipping forces and normal-force offset $x$ for a uniform block of width $b$ pulled horizontally at height $h$
> $$P_{\text{slip}} = \mu_s W, \qquad P_{\text{tip}} = \frac{W(b/2)}{h}, \qquad x = \frac{Ph}{W} \le \frac{b}{2}$$ The smaller of $P_{\text{slip}}$ and $P_{\text{tip}}$ governs impending motion.

> [!question]- DFF4. Force $P$ parallel to an incline of angle $\theta$ required to start a block of weight $W$ moving up the plane
> $$P = W(\sin\theta + \mu_s\cos\theta)$$ with $P$ and $W$ in matching force units ($\text{N}$, $\text{lbf}$, or $\text{kgf}$).

> [!question]- DFF5. Horizontal force $P$ on an incline of angle $\theta$ to push a block up or hold it against sliding down
> $$P = W\tan(\theta \pm \phi_s)$$ Use $+$ for impending motion up ($P = W\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}$) and $-$ for holding against downward slip.

> [!question]- DFF6. Self-locking condition for a thin wedge of angle $\theta$ with equal static friction angle $\phi_s$ on both faces
> $$\theta \le 2\phi_s$$ Equivalently, a wedge is self-locking if the horizontal pull-out force $P$ required to remove it is positive ($P > 0$).

> [!question]- DFF7. Lead angle $\theta$ and raising torque $M$ for a square-threaded screw of mean radius $r$ and lead $l$
> $$\theta = \tan^{-1}\!\left(\frac{l}{2\pi r}\right), \qquad M = rW\tan(\theta + \phi_s)$$ Multiply $M$ by $2$ for a double-ended turnbuckle; use $l = np$ for an $n$-start screw.

> [!question]- DFF8. Self-locking condition and lowering torques ($M'$ and $M''$) for a square-threaded screw
> Self-locking: $$\phi_s \ge \theta \quad \left(\mu_s \ge \frac{l}{2\pi r}\right)$$ Non-self-locking restraining torque ($\theta > \phi_s$): $M' = rW\tan(\theta - \phi_s)$. Self-locking reverse lowering torque ($\phi_s > \theta$): $M'' = rW\tan(\phi_s - \theta)$.

> [!question]- DFF9. Flat belt and V-belt friction equations across wrap angle $\beta$
> Flat belt: $$T_{\text{tight}} = T_{\text{slack}} e^{\mu\beta}$$ V-belt (groove included angle $\alpha$): $$T_{\text{tight}} = T_{\text{slack}} e^{\mu\beta / \sin(\alpha/2)}$$ with $\beta$ strictly in radians ($\beta = 2\pi n$ for $n$ turns).

> [!question]- DFF10. Net torque $\tau$ transmitted by a flat belt drive on a pulley of radius $r$
> $$\tau = (T_{\text{tight}} - T_{\text{slack}})r$$ with $\tau$ in $\text{N}\cdot\text{m}$ or $\text{lb}\cdot\text{ft}$ and $r$ in matching length units.

> [!question]- DFF11. Uniform-pressure friction torque $M$ for an annular collar bearing ($R_1$ to $R_2$) and a solid circular pivot bearing ($R$)
> Collar bearing: $$M = \frac{2}{3}\mu_s P\left(\frac{R_2^3 - R_1^3}{R_2^2 - R_1^2}\right)$$ Solid pivot ($R_1 = 0, R_2 = R$): $$M = \frac{2}{3}\mu_s P R$$ Replace $\mu_s$ with $\mu_k$ for steady rotation.

> [!question]- DFF12. Journal bearing friction circle radius $r_f$, resisting moment $M$, and wheel rolling resistance force $P$
> Journal bearing: $$r_f = r\sin\phi_k, \qquad M = Rr\sin\phi_k \approx Rr\mu_k$$ Rolling resistance: $$P \approx \frac{Wa}{r}$$ where $a$ is the coefficient of rolling resistance (length units) and $r = D/2$.


## Problems with fresh numbers

### DFP1

A uniform crate of mass 25 kg and base width 1.2 m rests on a rough floor ($\mu_s = 0.35$, $g = 9.81\text{ m/s}^2$). A force $P = 50$ N is applied downward to the right at $35^\circ$ below the horizontal at a height $h = 0.20$ m on the left face.

> [!question]- Part 1. Assuming equilibrium holds, find the required floor friction force $F$ and the limiting static friction force $F_{\max}$ in N.
> **Hint**
>
> $F = P\cos\theta$, $N_C = mg + P\sin\theta$, and $F_{\max} = \mu_s N_C$.
>
> **Work**
>
> $W = (25)(9.81) = 245.25\text{ N}$; $F = 50\cos(35^\circ) = 40.96\text{ N}$; $N_C = 245.25 + 50\sin(35^\circ) = 273.93\text{ N}$; $F_{\max} = (0.35)(273.93) = 95.88\text{ N}$.
>
> **Answer:** $F = 40.96$ N; $F_max = 95.88$ N

> [!question]- Part 2. Find the signed normal-force offset $x$ from the base centerline in mm (positive to the right, negative to the left).
> **Hint**
>
> Sum moments about base centerline $O$: $P\sin\theta(b/2) - P\cos\theta(h) + N_C x = 0$.
>
> **Work**
>
> $x = \frac{50\cos(35^\circ)(0.20) - 50\sin(35^\circ)(1.2/2)}{273.93} \times 1000 = -32.91\text{ mm}$.
>
> **Answer:** $x = -32.91$ mm

### DFP2

A 550-N block rests initially at rest on a rough $40^\circ$ incline with $\mu_s = 0.40$ and $\mu_k = 0.30$.

> [!question]- Part 1. Find the horizontal force $P_{\text{up}}$ (in N) required to start the block moving up the incline.
> **Hint**
>
> Use $\mu_s$ (not $\mu_k$) and include $P\sin\theta$ in $N$: $P_{\text{up}} = W\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}$.
>
> **Work**
>
> $P_{\text{up}} = 550\frac{\sin 40^\circ + (0.40)\cos 40^\circ}{\cos 40^\circ - (0.40)\sin 40^\circ} = 1,025.81\text{ N}$.
>
> **Answer:** $P_up = 1,025.81$ N

> [!question]- Part 2. Find the minimum horizontal force $P_{\text{down}}$ (in N) required to prevent the block from sliding down the incline.
> **Hint**
>
> Friction acts up the incline: $P_{\text{down}} = W\tan(\theta - \phi_s) = W\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}$.
>
> **Work**
>
> $P_{\text{down}} = 550\frac{\sin 40^\circ - (0.40)\cos 40^\circ}{\cos 40^\circ + (0.40)\sin 40^\circ} = 180.82\text{ N}$.
>
> **Answer:** $P_down = 180.82$ N

### DFP3

A uniform 6.0-m ladder weighing 150 N makes an angle of $35^\circ$ with a rough vertical wall at $B$ ($\mu_B = 0.20$). Slipping impends when a 900-N worker climbs a distance $d = 3.90$ m along the ladder from the lower end $A$.

> [!question]- Part 1. Find the normal reaction $N_B$ at the wall and the normal reaction $N_A$ at the floor (in N).
> **Hint**
>
> Sum moments about foot $A$: $N_B(L\cos\alpha + \mu_B L\sin\alpha) = W_L(L/2)\sin\alpha + W_m d\sin\alpha$, then $N_A = W_L + W_m - \mu_B N_B$.
>
> **Work**
>
> $N_B = \frac{150(6.0/2)\sin 35^\circ + 900(3.90)\sin 35^\circ}{6.0\cos 35^\circ + (0.20)(6.0)\sin 35^\circ} = 405.37\text{ N}$; $N_A = 150 + 900 - (0.20)(405.37) = 968.93\text{ N}$.
>
> **Answer:** $N_B = 405.37$ N; $N_A = 968.93$ N

> [!question]- Part 2. Find the required coefficient of static friction $\mu_A$ at the floor.
> **Hint**
>
> Horizontal equilibrium gives $F_A = N_B$, so $\mu_A = N_B / N_A$.
>
> **Work**
>
> $\mu_A = \frac{405.37}{968.93} = 0.418$.
>
> **Answer:** $mu_A = 0.4184$

### DFP4

A uniform 800-kg stone slab ($g = 9.81\text{ m/s}^2$) is hinged at its left end $A$ and supported horizontally at its right end $B$ by a $8^\circ$ wedge resting on a level floor at $C$. The coefficient of static friction at both wedge contacts ($B$ and $C$) is $\mu_s = 0.30$.

> [!question]- Part 1. Find the normal force $N_B$ (in N) at the inclined interface between the stone and the wedge at impending pull-out.
> **Hint**
>
> Sum moments on the stone about $A$: $(W/2) = N_B(\cos\theta + \mu_s\sin\theta)$.
>
> **Work**
>
> $W = (800)(9.81) = 7,848.0\text{ N}$; $N_B = \frac{7,848.0/2}{\cos 8^\circ + (0.30)\sin 8^\circ} = 3,802.25\text{ N}$.
>
> **Answer:** $N_B = 3,802.25$ N

> [!question]- Part 2. Find the minimum horizontal pull-out force $P$ (in kN) required to pull the wedge out to the right.
> **Hint**
>
> On the wedge, $\sum F_y = 0 \implies N_C = W/2$, and $\sum F_x = 0 \implies P = \mu_s N_B\cos\theta + \mu_s N_C - N_B\sin\theta$.
>
> **Work**
>
> $N_C = 3,924.00\text{ N}$; $P = (0.30)(3,802.25)\cos 8^\circ + (0.30)(3,924.00) - (3,802.25)\sin 8^\circ = 1,777.60\text{ N} = 1.778\text{ kN}$.
>
> **Answer:** $P = 1.778$ kN

### DFP5

A double-ended turnbuckle has square threads (right-hand and left-hand) with mean radius $r = 12$ mm, lead $l = 4.0$ mm, and $\mu_s = 0.30$. It connects two tension rods each carrying an axial tension $W = 3.5$ kN.

> [!question]- Part 1. Find the thread lead angle $\theta$ (in degrees) and the moment $M$ (in $\text{N}\cdot\text{m}$) required to tighten the turnbuckle.
> **Hint**
>
> $\theta = \tan^{-1}(l/(2\pi r))$, $\phi_s = \tan^{-1}\mu_s$, and double single-screw torque: $M = 2rW\tan(\theta + \phi_s)$.
>
> **Work**
>
> $\theta = \tan^{-1}\left(\frac{4.0}{2\pi(12)}\right) = 3.037^\circ$; $\phi_s = 16.699^\circ$; $M = 2(12\times 10^{-3})(3.5\times 10^3)\tan(3.037^\circ + 16.699^\circ) = 30.136\text{ N}\cdot\text{m}$.
>
> **Answer:** $theta = 3.037$ deg; $M = 30.136$ N*m

> [!question]- Part 2. Find the reverse torque $M''$ (in $\text{N}\cdot\text{m}$) needed to loosen this self-locking turnbuckle.
> **Hint**
>
> For a self-locking double-ended turnbuckle ($\phi_s > \theta$), $M'' = 2rW\tan(\phi_s - \theta)$.
>
> **Work**
>
> $M'' = 2(12\times 10^{-3})(3.5\times 10^3)\tan(16.699^\circ - 3.037^\circ) = 20.419\text{ N}\cdot\text{m}$.
>
> **Answer:** $M'' = 20.419$ N*m

### DFP6

A cord with maximum allowable tension $T_{\max} = 600$ N passes over fixed drum $B$, under a frictionless free pulley $A$, and over fixed drum $C$ to lift a cylinder of mass $m$ ($g = 9.81\text{ m/s}^2$). Each fixed drum has a contact wrap angle of $120^\circ$ and $\mu_s = 0.20$.

> [!question]- Part 1. Find the cord tension $T_1$ (in N) between drum $B$ and free pulley $A$.
> **Hint**
>
> Convert $\beta$ to radians and divide $T_{\max}$ by $e^{\mu_s\beta}$.
>
> **Work**
>
> $\beta = 120^\circ(\pi/180^\circ) = 2.0944\text{ rad}$; $e^{\mu_s\beta} = 1.5203$; $T_1 = 600 / 1.5203 = 394.67\text{ N}$.
>
> **Answer:** $T_1 = 394.67$ N

> [!question]- Part 2. Find the largest cylinder mass $m$ (in kg) that can be lifted.
> **Hint**
>
> Tension stays constant across frictionless pulley $A$ and drops by another factor $e^{\mu_s\beta}$ across drum $C$: $W = T_1 / e^{\mu_s\beta}$, $m = W/g$.
>
> **Work**
>
> $W = 394.67 / 1.5203 = 259.61\text{ N}$; $m = 259.61 / 9.81 = 26.46\text{ kg}$.
>
> **Answer:** $m = 26.46$ kg

### DFP7

An annular collar bearing with inner radius $R_1 = 100$ mm and outer radius $R_2 = 200$ mm uniformly supports an axial thrust load $P = 14$ kN with static friction coefficient $\mu_s = 0.20$.

> [!question]- Part 1. Find the smallest torque $M$ (in $\text{N}\cdot\text{m}$) required to overcome static friction and start rotation.
> **Hint**
>
> $M = \frac{2}{3}\mu_s P \frac{R_2^3 - R_1^3}{R_2^2 - R_1^2}$ with $P$ in N and radii in m.
>
> **Work**
>
> $M = \frac{2}{3}(0.20)(14\times 10^3)\frac{(200/1000)^3 - (100/1000)^3}{(200/1000)^2 - (100/1000)^2} = 435.56\text{ N}\cdot\text{m}$.
>
> **Answer:** $M = 435.56$ N*m

> [!question]- Part 2. By what percentage is this collar torque larger than the torque of a solid circular pivot bearing of the same outer radius $R_2$ under the same load and $\mu_s$?
> **Hint**
>
> Compare $M_{\text{collar}}$ against $M_{\text{pivot}} = \frac{2}{3}\mu_s P R_2$.
>
> **Work**
>
> $M_{\text{pivot}} = \frac{2}{3}(0.20)(14\times 10^3)(200/1000) = 373.33\text{ N}\cdot\text{m}$; increase $= \frac{435.56 - 373.33}{373.33} \times 100\% = 16.67\%$.
>
> **Answer:** $Increase = 16.67$ %

### DFP8

A 100-mm-diameter pulley fits loosely on a 20-mm-diameter horizontal shaft with $\mu_s = 0.30$. A vertical rope over the pulley supports a 60-kg block ($g = 9.81\text{ m/s}^2$) without belt slip on the pulley. Use the exact friction-circle method.

> [!question]- Part 1. Find the exact friction circle radius $r_f$ in mm.
> **Hint**
>
> $r_f = r\sin\phi_s$ where $r = d/2$ and $\phi_s = \tan^{-1}\mu_s$.
>
> **Work**
>
> $r = 10.0\text{ mm}$; $r_f = (10.0)\sin(\tan^{-1}(0.30)) = 2.873\text{ mm}$.
>
> **Answer:** $r_f = 2.873$ mm

> [!question]- Part 2. Find the rope tension $T_{\text{raise}}$ to start raising the block and $T_{\text{lower}}$ to hold it on the verge of lowering (in N).
> **Hint**
>
> Take moments about the contact point tangent to the friction circle: $T_{\text{raise}}(R - r_f) = W(R + r_f)$ and $T_{\text{lower}}(R + r_f) = W(R - r_f)$.
>
> **Work**
>
> $W = 588.6\text{ N}$, $R = 50.0\text{ mm}$; $T_{\text{raise}} = 588.6\frac{50.0 + 2.873}{50.0 - 2.873} = 660.4\text{ N}$; $T_{\text{lower}} = 588.6\frac{50.0 - 2.873}{50.0 + 2.873} = 524.6\text{ N}$.
>
> **Answer:** $T_raise = 660.4$ N; $T_lower = 524.6$ N


## Terms

> [!question]- DFT1. Dry friction (Coulomb friction)
> A tangential contact force between unlubricated solid surfaces that resists actual or impending relative sliding.

> [!question]- DFT2. Impending motion
> The threshold condition just before sliding begins, when static friction reaches its maximum limiting value $F_s = \mu_s N$.

> [!question]- DFT3. Kinetic frictional force ($F_k$)
> The nearly constant tangential resistance $F_k = \mu_k N$ during relative sliding; $\mu_k$ is typically about $25\%$ smaller than $\mu_s$.

> [!question]- DFT4. Angle of static friction ($\phi_s$)
> The angle between the resultant contact reaction $\mathbf{R}_s = \mathbf{N} + \mathbf{F}_s$ and the normal force $\mathbf{N}$ at impending slip ($\phi_s = \tan^{-1}\mu_s$).

> [!question]- DFT5. Angle of repose
> The critical slope angle $\theta$ of an inclined plane at which a resting block is on the verge of slipping down under gravity alone; it equals $\phi_s$.

> [!question]- DFT6. Normal-force shift ($x$)
> The horizontal offset from the base centerline where the resultant normal force $\mathbf{N}$ acts to balance overturning moments ($|x| \le b/2$ prevents tipping).

> [!question]- DFT7. Wedge and self-locking wedge
> A simple inclined-plane machine that amplifies a moderate driving force into large normal forces; it is self-locking when friction holds the load stationary with zero applied driving force ($P = 0$).

> [!question]- DFT8. Lead ($l$) of a power screw
> The axial distance a screw advances in one complete revolution ($l = p$ for a single-start thread, and $l = np$ for an $n$-start thread of pitch $p$).

> [!question]- DFT9. Friction circle ($r_f$)
> A circle of radius $r_f = r\sin\phi_k$ centered on a journal shaft axis to which the bearing reaction $\mathbf{R}$ remains tangent during rotation.

> [!question]- DFT10. Coefficient of rolling resistance ($a$)
> The small forward offset distance of the resultant normal reaction ahead of a rolling wheel's axle caused by surface deformation; it has units of length (not dimensionless).


## Theory check

> [!question]- DFC1. When external loads are given and equilibrium is being tested, why must you NOT immediately set $F = \mu_s N$?
> Motion may not be impending. Solve equilibrium equations for $F$ and $N$ first, then check $F \le \mu_s N$; if $F$ comes out negative, the actual friction simply acts opposite to your assumed arrow.

> [!question]- DFC2. In Coulomb's dry-friction model, how does apparent contact area affect $F_s = \mu_s N$, and how does $\mu_k$ compare to $\mu_s$?
> Limiting static friction $F_s = \mu_s N$ is independent of apparent contact area (provided surfaces are not crushed or gouged), and $\mu_k$ is typically about $25\%$ smaller than $\mu_s$ ($\phi_s \ge \phi_k$).

> [!question]- DFC3. For a uniform block of width $b$ pushed horizontally at height $h$ on a flat floor, what height threshold separates slipping from tipping?
> Setting $P_{\text{tip}} = W(b/2)/h < P_{\text{slip}} = \mu_s W$ gives $h_{\text{crit}} = b/(2\mu_s)$. Above $h_{\text{crit}}$ the block tips first; below $h_{\text{crit}}$ it slips first.

> [!question]- DFC4. When a ladder leans against a rough vertical wall ($\mu_B > 0$), how does wall friction affect the floor normal force $N_A$?
> At impending slip, the ladder top tends to slide downward, so wall friction $F_B = \mu_B N_B$ acts upward and supports part of the weight, reducing $N_A = W_{\text{total}} - \mu_B N_B < W_{\text{total}}$.

> [!question]- DFC5. Does doubling a fixed drum's diameter change the belt tension ratio $T_{\text{tight}}/T_{\text{slack}} = e^{\mu\beta}$? How do Hibbeler and Capote and Mandawe differ in subscripts?
> No: $e^{\mu\beta}$ is independent of drum radius and depends only on $\mu$ and wrap angle $\beta$ in radians. Hibbeler sets $T_2$ tight and $T_1$ slack, whereas Capote and Mandawe set $T_1$ tight and $T_2$ slack, so always anchor the formula physically as $T_{\text{tight}} = T_{\text{slack}} e^{\mu\beta}$.

> [!question]- DFC6. Why does a low-friction ball screw require an external brake to hold a vertical load, whereas a square-threaded jack screw usually does not?
> Self-locking requires $\phi_s \ge \theta$ (or $\mu_s \ge l/(2\pi r)$). A ball screw has very small $\mu_s$ so $\phi_s < \theta$ and it back-drives under load, whereas a square-threaded jack has $\phi_s > \theta$.

> [!question]- DFC7. Why does an annular collar bearing ($R_1 > 0$, outer radius $R_2$) produce a larger friction torque than a solid circular pivot bearing of radius $R_2$ under the same axial load $P$ and $\mu_s$?
> Removing the inner core ($0 \le r < R_1$) redistributes the same total axial load $P$ onto larger moment arms between $R_1$ and $R_2$, increasing the effective friction radius above $\frac{2}{3}R_2$.

> [!question]- DFC8. Why does the coefficient of rolling resistance $a$ carry units of length, and why is rolling resistance far smaller than sliding friction?
> Because $a$ is the horizontal offset of the normal reaction ahead of the axle, balancing $Wa = Pr$ requires $a$ to have length units. Since $a/r$ is typically $0.0005$ to $0.01$ (two orders of magnitude smaller than $\mu_k$), $P \approx Wa/r$ is far smaller than $\mu_k W$.
