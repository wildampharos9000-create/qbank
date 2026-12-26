---
type: drill-set
generated: drill_to_md
drill: stat-principle-of-virtual-work-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Principle of Virtual Work and Stability"
companion: "[[Principle of Virtual Work and Stability - Reviewer]]"
tags:
  - drill
---
# Principle of Virtual Work and Stability - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Principle of Virtual Work and Stability - Reviewer]].

## Formulas from memory

> [!question]- PVWF1. Differential work $dU$ of a force $\mathbf{F}$ moving through $d\mathbf{r}$ at angle $\theta$
> $$dU = \mathbf{F}\cdot d\mathbf{r} = F\cos\theta\,dr$$ with units of $\text{J}$ ($\text{N}\cdot\text{m}$) in SI or $\text{ft}\cdot\text{lb}$ in FPS.

> [!question]- PVWF2. Differential work $dU$ of a couple moment $M$ rotating through $d\theta$
> $$dU = M\,d\theta$$ where $M$ is in $\text{N}\cdot\text{m}$ (or $\text{lb}\cdot\text{ft}$) and $d\theta$ must be in radians.

> [!question]- PVWF3. Principle of Virtual Work for a 1-DOF system of connected rigid bodies
> $$\delta U = \sum F_i\,\delta s_i + \sum M_j\,\delta\theta_j = 0$$ summing only active external forces and couple moments along compatible virtual displacements.

> [!question]- PVWF4. Linear elastic spring force $F_s$ in terms of stiffness $k$, current length $l$, and unstretched length $l_0$
> $$F_s = k s = k|l - l_0|$$ with $k$ in $\text{N/m}$ (or $\text{lb/ft}$) and deformation $s$ in $\text{m}$ (or $\text{ft}$).

> [!question]- PVWF5. Screw tension $F_{\text{screw}}$ for a symmetric scissors jack with $n_x$ horizontal half-spans and $n_y$ vertical tiers supporting load $P$ at link angle $\theta$
> $$F_{\text{screw}} = \frac{n_y}{n_x} P\cot\theta$$ obtained from $x = n_x L\cos\theta$ and $y = n_y L\sin\theta$.

> [!question]- PVWF6. Work $U_{1\text{-}2}$ of a body's weight $W$ and of a linear spring ($k$) between positions 1 and 2
> Weight ($+y$ upward): $$U_{1\text{-}2} = -W(y_2 - y_1) = -Wh$$ Linear spring: $$U_{1\text{-}2} = -\left(\frac{1}{2}ks_2^2 - \frac{1}{2}ks_1^2\right)$$

> [!question]- PVWF7. Gravitational potential energy $V_g$ and elastic potential energy $V_e$
> $$V_g = Wy = mgy \quad (+y \text{ upward from datum}), \qquad V_e = \frac{1}{2}ks^2 \ge 0$$

> [!question]- PVWF8. Total potential function $V(q)$ and conservative work-potential relation $U_{1\text{-}2}$
> $$V(q) = V_g(q) + V_e(q), \qquad U_{1\text{-}2} = V(q_1) - V(q_2)$$

> [!question]- PVWF9. Potential-energy criterion for static equilibrium of a frictionless 1-DOF conservative system
> $$\frac{dV}{dq} = 0$$ because $\delta U = -\delta V = -(dV/dq)\,\delta q = 0$ for $\delta q \neq 0$.

> [!question]- PVWF10. Second-derivative stability criteria at an equilibrium point $q_{\text{eq}}$
> Stable (local minimum): $$\frac{d^2V}{dq^2} > 0$$ Unstable (local maximum): $$\frac{d^2V}{dq^2} < 0$$ If $d^2V/dq^2 = 0$, test higher derivatives $d^nV/dq^n$.

> [!question]- PVWF11. Higher-order derivative test when $d^2V/dq^2 = 0$ at $q_{\text{eq}}$
> Find the lowest-order nonzero derivative $V^{(n)}(q_{\text{eq}})$: even $n$ and $V^{(n)} > 0$ is stable; odd $n$, or even $n$ with $V^{(n)} < 0$, is unstable; all derivatives zero ($V = \text{const}$) is neutral.

> [!question]- PVWF12. Rolling stability condition for a flat-bottomed body (center-of-gravity height $h_{\text{CG}}$ above contact) resting on a fixed rough cylinder or sphere of radius $R$
> $$\left.\frac{d^2V}{d\theta^2}\right|_{\theta = 0} = mg(R - h_{\text{CG}}) > 0 \implies h_{\text{CG}} < R$$ For a uniform rectangular block of height $h$ ($h_{\text{CG}} = h/2$), stability requires $h < 2R$.


## Problems with fresh numbers

### PVWP1

A two-member linkage consists of two identical uniform links $DC$ and $CB$, each of length $L = 1.4\text{ m}$ and mass $m = 14\text{ kg}$. Pin $D$ is fixed, pin $C$ joins the two links, and roller $B$ slides on a smooth horizontal guide at the same elevation as $D$ while a rightward horizontal force $F = 25\text{ N}$ pulls on pin $B$. Let $\theta$ be the angle of link $DC$ measured clockwise downward from horizontal $DB$ (take $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the weight $W$ of each link in $\text{N}$.
> **Hint**
>
> $W = mg$
>
> **Work**
>
> $W = (14)(9.81) = 137.34\text{ N}$
>
> **Answer:** $W = 137.34$ N

> [!question]- Part 2. Using virtual work, find the equilibrium angle $\theta$ in degrees.
> **Hint**
>
> $x_B = 2L\cos\theta$, $y_w = \frac{1}{2}L\sin\theta$; $\delta U = 2W\,\delta y_w + F\,\delta x_B = 0$ gives $\tan\theta = W/(2F)$.
>
> **Work**
>
> $\delta U = 2W\left(\frac{1}{2}L\cos\theta\,\delta\theta\right) + F(-2L\sin\theta\,\delta\theta) = 0 \implies \tan\theta = \frac{137.34}{2(25)} = 2.7468 \implies \theta = 70.00^\circ$
>
> **Answer:** $theta = 70.00$ deg

### PVWP2

In a frictionless scissors linkage with fixed pin $A$ and vertical-shaft collar $G$, each link half-segment has length $a = 0.30\text{ m}$ so that horizontal coordinates from the vertical shaft are $x_B = a\sin\theta$ and $x_D = 3a\sin\theta$. A horizontal spring of stiffness $k = 4.5\text{ kN/m}$ pulls leftward on pin $B$ and is unstretched at $\theta_0 = 25^\circ$. Link weights are negligible.

> [!question]- Part 1. Find the spring force $F_s$ in $\text{N}$ when $\theta = 60^\circ$.
> **Hint**
>
> $s = a(\sin\theta - \sin\theta_0)$ and $F_s = ks$ with $k$ in $\text{N/m}$.
>
> **Work**
>
> $s = 0.30(\sin 60^\circ - \sin 25^\circ) = 0.13302\text{ m}$; $F_s = (4.5 \times 10^3)(0.13302) = 598.60\text{ N}$
>
> **Answer:** $F_s = 598.60$ N

> [!question]- Part 2. Find the rightward horizontal force $P$ at pin $D$ in $\text{N}$ required for equilibrium at $\theta = 60^\circ$.
> **Hint**
>
> $\delta U = -F_s\,\delta x_B + P\,\delta x_D = 0$ with $\delta x_D = 3\,\delta x_B$.
>
> **Work**
>
> $-F_s(a\cos\theta\,\delta\theta) + P(3a\cos\theta\,\delta\theta) = 0 \implies P = \frac{F_s}{3} = \frac{598.60}{3} = 199.53\text{ N}$
>
> **Answer:** $P = 199.53$ N

### PVWP3

A box of mass $m = 8\text{ kg}$ rests on a horizontal tray supported by two parallel equal links $AB$ and $CD$ of length $L = 0.35\text{ m}$, each pinned to the ground and inclined at $\theta = 25^\circ$ counterclockwise from the horizontal. Neglect link and tray weights (take $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the counterclockwise couple moment $M$ in $\text{N}\cdot\text{m}$ applied to link $AB$ needed to hold the tray in equilibrium.
> **Hint**
>
> The tray translates without rotating, so $y_E = L\sin\theta + b$ and $\delta U = M\,\delta\theta - W\,\delta y_E = 0$.
>
> **Work**
>
> $W = (8)(9.81) = 78.48\text{ N}$; $M = WL\cos\theta = (78.48)(0.35)\cos 25^\circ = 24.89\text{ N}\cdot\text{m}$
>
> **Answer:** $M = 24.89$ N*m

### PVWP4

A punch press slider-crank mechanism has a flywheel crank $OB$ of radius $r = 240\text{ mm}$, a connecting rod $AB$ of length $L = 600\text{ mm}$, and a frictionless horizontally guided ram $R$ at pin $A$ along $+x$ to the right of fixed center $O$. A clockwise torque $M = 120\text{ N}\cdot\text{m}$ acts on the flywheel at crank angle $\theta = 50^\circ$ (measured counterclockwise from $+x$). Neglect member weights.

> [!question]- Part 1. Compute the ram displacement derivative $dx_A/d\theta$ in $\text{m/rad}$ (include the sign for $+\delta\theta$ counterclockwise).
> **Hint**
>
> $x_A = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$; differentiate with respect to $\theta$ in meters.
>
> **Work**
>
> $\sqrt{L^2 - r^2\sin^2\theta} = 0.57114\text{ m}$; $\frac{dx_A}{d\theta} = -(0.240)\sin 50^\circ - \frac{(0.240)^2\sin 50^\circ\cos 50^\circ}{0.57114} = -0.23351\text{ m/rad}$
>
> **Answer:** $dx_A/dtheta = -0.23351$ m/rad

> [!question]- Part 2. Using virtual work, find the leftward horizontal compressive force $F$ in $\text{N}$ on ram $R$ for equilibrium.
> **Hint**
>
> $\delta U = -M\,\delta\theta - F\,\delta x_A = 0 \implies F = M / |dx_A/d\theta|$.
>
> **Work**
>
> $-(120)\,\delta\theta - F(-0.23351)\,\delta\theta = 0 \implies F = \frac{120}{|-0.23351|} = 513.90\text{ N}$
>
> **Answer:** $F = 513.90$ N

### PVWP5

A symmetric scissors jack has $n_y = 1$ stacked vertical X-tier(s) of identical links of length $L$ inclined at $\theta = 55^\circ$ to the horizontal. A single horizontal screw spans the base distance $x_B = L\cos\theta$ while the top platform at height $y_C = n_y L\sin\theta$ carries a vertical downward load $P = 9.5\text{ kN}$. Neglect link weights and friction.

> [!question]- Part 1. Find the axial tensile force $F_{\text{screw}}$ in the horizontal screw in $\text{kN}$.
> **Hint**
>
> $\delta U = -F_{\text{screw}}(-L\sin\theta\,\delta\theta) - P(n_y L\cos\theta\,\delta\theta) = 0 \implies F_{\text{screw}} = n_y P\cot\theta$.
>
> **Work**
>
> $F_{\text{screw}} = (1)(9.5)\cot 55^\circ = 6.65\text{ kN}$
>
> **Answer:** $F_screw = 6.652$ kN

> [!question]- Part 2. Find the mechanical advantage $P / F_{\text{screw}}$ at this angle.
> **Hint**
>
> $\text{MA} = P / F_{\text{screw}} = \tan\theta / n_y$.
>
> **Work**
>
> $\text{MA} = \frac{9.5}{6.65} = 1.428$
>
> **Answer:** $MA = 1.428$

### PVWP6

A uniform slender link $AB$ of length $l = 1.1\text{ m}$ and mass $m = 8\text{ kg}$ has smooth rollers at $A$ (vertical wall) and $B$ (horizontal floor) and is inclined at angle $\theta$ to the vertical wall. A vertical spring of stiffness $k = 180\text{ N/m}$ attached to $A$ is unstretched when $\theta = 0^\circ$ (link vertical along the wall). Take the datum along the floor and $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the non-zero equilibrium angle $\theta_2$ in degrees on $(0^\circ, 90^\circ)$.
> **Hint**
>
> $V(\theta) = \frac{1}{2}kl^2(1 - \cos\theta)^2 + W(l/2)\cos\theta$; setting $dV/d\theta = 0$ gives $\cos\theta_2 = 1 - W/(2kl)$.
>
> **Work**
>
> $W = (8)(9.81) = 78.48\text{ N}$; $\cos\theta_2 = 1 - \frac{78.48}{2(180)(1.1)} = 0.80182 \implies \theta_2 = 36.70^\circ$
>
> **Answer:** $theta_2 = 36.70$ deg

> [!question]- Part 2. Evaluate $d^2V/d\theta^2$ in $\text{J/rad}^2$ at $\theta_1 = 0^\circ$ (unstable) and at $\theta_2$ (stable).
> **Hint**
>
> $d^2V/d\theta^2 = kl^2(\cos\theta - \cos 2\theta) - (Wl/2)\cos\theta$.
>
> **Work**
>
> At $\theta_1 = 0^\circ$: $V''(0) = -\frac{(78.48)(1.1)}{2} = -43.16\text{ J/rad}^2 < 0$. At $\theta_2 = 36.70^\circ$: $V''(\theta_2) = 77.77\text{ J/rad}^2 > 0$.
>
> **Answer:** $V''(0) = -43.16$ J/rad^2; $V''(theta_2) = 77.77$ J/rad^2

### PVWP7

The potential energy of a conservative 1-DOF system is $V(x) = (20x^3 - 25x^2 - 40x - 20)\text{ ft}\cdot\text{lb}$, where $x$ is in feet.

> [!question]- Part 1. Find the positive equilibrium position $x_1$ and the negative equilibrium position $x_2$ in $\text{ft}$.
> **Hint**
>
> Solve $dV/dx = 3ax^2 - 2bx - c = 0$ with the quadratic formula.
>
> **Work**
>
> $dV/dx = 3(20)x^2 - 2(25)x - 40 = 0 \implies x_1 = 1.333\text{ ft}$, $x_2 = -0.500\text{ ft}$
>
> **Answer:** $x_1 = 1.333$ ft; $x_2 = -0.5000$ ft

> [!question]- Part 2. Evaluate $d^2V/dx^2$ in $\text{lb/ft}$ at $x_1$ (stable) and $x_2$ (unstable).
> **Hint**
>
> $d^2V/dx^2 = 6ax - 2b$.
>
> **Work**
>
> $V''(x_1) = 6(20)(1.333) - 2(25) = 110.00\text{ lb/ft} > 0$; $V''(x_2) = 6(20)(-0.500) - 2(25) = -110.00\text{ lb/ft} < 0$
>
> **Answer:** $V''(x_1) = 110.00$ lb/ft; $V''(x_2) = -110.00$ lb/ft

### PVWP8

A uniform rectangular block of mass $m = 12\text{ kg}$ and height $h = 1.00\text{ m}$ rests symmetrically on top of a fixed rough circular half-cylinder of radius $R = 0.26\text{ m}$ (pure rolling without slipping for small tilt $\theta$, $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the maximum block height $h_{\max}$ in $\text{m}$ for stable upright equilibrium.
> **Hint**
>
> For a uniform block, $h_{\text{CG}} = h/2 < R \implies h_{\max} = 2R$.
>
> **Work**
>
> $h_{\max} = 2R = 2(0.26) = 0.52\text{ m}$
>
> **Answer:** $h_max = 0.5200$ m

> [!question]- Part 2. Evaluate $d^2V/d\theta^2|_{\theta = 0}$ in $\text{J/rad}^2$ for the given block height $h = 1.00\text{ m}$ (positive means stable, negative means unstable).
> **Hint**
>
> $V''(0) = mg(R - h/2)$.
>
> **Work**
>
> $V''(0) = (12)(9.81)(0.26 - 1.00/2) = -28.25\text{ J/rad}^2$
>
> **Answer:** $V''(0) = -28.25$ J/rad^2


## Terms

> [!question]- PVWT1. Work ($dU$)
> A scalar equal to the force component along a differential displacement ($F\cos\theta\,dr$) or a couple moment times a differential rotation ($M\,d\theta$). Positive when force/moment and displacement share the same sense; negative when they oppose.

> [!question]- PVWT2. Virtual displacement ($\delta\mathbf{r}$, $\delta\theta$)
> An imaginary, infinitesimal, geometrically admissible displacement or rotation assumed while a body remains in static equilibrium, taking zero elapsed time.

> [!question]- PVWT3. Principle of Virtual Work
> A particle, rigid body, or connected system is in static equilibrium when the algebraic sum of virtual work from all external active and reactive forces and couples equals zero ($\delta U = 0$) for any compatible virtual displacement.

> [!question]- PVWT4. Active forces vs. non-working forces
> Active forces (weights, external loads, springs) displace along their lines of action and appear in $\delta U = 0$. Non-working forces (fixed pin reactions, smooth roller/collar normals, frictionless internal pin pairs) do zero net virtual work and drop out.

> [!question]- PVWT5. Degree of freedom (DOF) and generalized coordinate ($q$)
> DOF is the minimum number of independent generalized coordinates ($q_1, q_2, \dots$) needed to specify the position of every member in a mechanism uniquely. A 1-DOF mechanism needs only one coordinate $q$.

> [!question]- PVWT6. Conservative force
> A force whose work between two positions depends only on the initial and final positions, independent of path. Weight and linear elastic springs are conservative; dry friction is non-conservative.

> [!question]- PVWT7. Potential function ($V$)
> The scalar sum of gravitational potential energy ($V_g$) and elastic potential energy ($V_e$) relative to fixed datums: $V(q) = V_g(q) + V_e(q)$.

> [!question]- PVWT8. Stable equilibrium
> An equilibrium state at a local minimum of $V(q)$ ($V'' > 0$); a small disturbance raises $V$, and restoring forces tend to return the system toward $q_{\text{eq}}$.

> [!question]- PVWT9. Unstable equilibrium
> An equilibrium state at a local maximum (or inflection) of $V(q)$ ($V'' < 0$); a small disturbance lowers $V$, and the system accelerates away from $q_{\text{eq}}$.

> [!question]- PVWT10. Neutral equilibrium
> An equilibrium state where $V(q)$ remains constant across a finite neighborhood of $q_{\text{eq}}$ (all derivatives vanish), so the system stays in equilibrium wherever placed.


## Theory check

> [!question]- PVWC1. Why do fixed pin reactions, smooth roller normal forces, and internal frictionless pin forces drop out of $\delta U = 0$?
> Fixed pins have $\delta\mathbf{r} = \mathbf{0}$, smooth normals act perpendicular to the allowed displacement ($\cos 90^\circ = 0$), and internal pin forces occur in equal, opposite, collinear pairs undergoing identical joint displacement so their virtual works cancel.

> [!question]- PVWC2. Why must angular displacements $d\theta$ and $\delta\theta$ always be inserted in radians rather than degrees?
> Because arc length $ds = r\,d\theta$ and trig derivatives $d(\sin\theta)/d\theta = \cos\theta$ hold only in radians; using degrees inflates $M\,\delta\theta$ or $s = r\theta$ by a factor of $180/\pi \approx 57.3$.

> [!question]- PVWC3. Why must every position coordinate $s_i$ be measured from a fixed origin rather than a moving pin?
> Virtual work uses the absolute displacement of each force's point of application; measuring from a moving pin omits the pin's own virtual displacement and yields the wrong equation.

> [!question]- PVWC4. Is elastic potential energy $V_e = \frac{1}{2}ks^2$ positive or negative when a linear spring is compressed ($s < 0$)?
> Always positive ($V_e \ge 0$): squaring $s$ makes $V_e$ positive for both tension and compression because the restoring force does positive work as the spring returns to $s = 0$.

> [!question]- PVWC5. How does moving the horizontal gravitational datum $10\text{ m}$ downward affect $q_{\text{eq}}$ and $d^2V/dq^2$?
> Neither changes: lowering the datum by $h_0$ adds a constant $+Wh_0$ to $V(q)$, which vanishes when taking $dV/dq$ and $d^2V/dq^2$.

> [!question]- PVWC6. If $dV/dq = 0$ and $d^2V/dq^2 = 0$ at $x = 0$ for $V(x) = 3x^4$, is the equilibrium neutral?
> No: $V'''(0) = 0$ and $V^{(4)}(0) = 72 > 0$. Because the first nonzero derivative has even order ($n = 4$) and is positive, $x = 0$ is a strict minimum and therefore stable.

> [!question]- PVWC7. Can you fold dry sliding friction into a potential function $V(q)$ when analyzing a slider-crank mechanism?
> No: dry friction is non-conservative because its work depends on path length and dissipates energy as heat; you must use $\delta U = 0$ directly with friction included as $-\mu_s N|\delta s|$.

> [!question]- PVWC8. When a single spring connects two moving pins $D$ and $E$, should you count $\frac{1}{2}ks^2$ once or twice in $V_e$?
> Once: the spring exerts equal and opposite forces $F_s$ on $D$ and $E$ whose combined virtual work equals $-F_s\,\delta(x_E - x_D) = -\delta\left(\frac{1}{2}ks^2\right)$, corresponding to a single $V_e = \frac{1}{2}k(l - l_0)^2$ term.
