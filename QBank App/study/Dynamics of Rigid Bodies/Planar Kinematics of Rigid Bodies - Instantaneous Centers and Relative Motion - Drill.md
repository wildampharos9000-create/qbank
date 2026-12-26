---
type: drill-set
generated: drill_to_md
drill: dyn-planar-kinematics-of-rigid-bodies
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion"
companion: "[[Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion - Reviewer]]"
tags:
  - drill
---
# Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion - Reviewer]].

## Formulas from memory

> [!question]- PKF1. Angular speed conversion from rpm and the three constant angular acceleration equations
> $$\omega = \frac{2\pi N}{60}, \qquad \omega_f = \omega_0 + \alpha t, \qquad \theta = \omega_0 t + \frac{1}{2}\alpha t^2, \qquad \omega_f^2 = \omega_0^2 + 2\alpha\theta$$ with $N$ in rpm, $\theta$ in rad, $\omega$ in rad/s, $\alpha$ in $\text{rad/s}^2$, and $t$ in s.

> [!question]- PKF2. Vector and scalar velocity and acceleration of a point at radius $r$ in planar fixed-axis rotation
> $$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}, \qquad \mathbf{a}_P = \boldsymbol{\alpha} \times \mathbf{r} - \omega^2\mathbf{r}$$ Scalar magnitudes: $v = r\omega$, $a_t = r|\alpha|$, $a_n = r\omega^2 = v^2/r$, and $a = \sqrt{a_t^2 + a_n^2}$.

> [!question]- PKF3. No-slip tangential coupling equations for belt-driven pulleys or meshing gears
> $$v_{\text{belt}} = r_A\omega_A = r_B\omega_B, \qquad a_{t,\text{belt}} = r_A\alpha_A = r_B\alpha_B$$ with $r$ in m, $\omega$ in rad/s, and $\alpha$ in $\text{rad/s}^2$. Normal accelerations do not match when $r_A \neq r_B$.

> [!question]- PKF4. Planar relative-velocity equation in a translating frame and its 2D cross-product expansion
> $$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}, \qquad (\omega\mathbf{k}) \times (r_x\mathbf{i} + r_y\mathbf{j}) = -\omega r_y\mathbf{i} + \omega r_x\mathbf{j}$$ where $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ points from base $A$ to target $B$.

> [!question]- PKF5. Instantaneous Center (IC) velocity relation and angular velocity formula
> $$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}_{P/\text{IC}}, \qquad v_P = \omega\,r_{P/\text{IC}}, \qquad \omega = \frac{v_A}{r_{A/\text{IC}}} = \frac{v_B}{r_{B/\text{IC}}}$$ Valid for velocity only, never for acceleration.

> [!question]- PKF6. Total count of instantaneous centers for an $n$-link mechanism and the Aronhold-Kennedy angular velocity ratio
> $$N = \frac{n(n - 1)}{2}, \qquad \frac{\omega_j}{\omega_i} = \frac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$$ where $n$ includes ground link 1. Links $i$ and $j$ rotate in the same sense if $I_{ij}$ lies outside segment $I_{1i}I_{1j}$, and opposite if between them.

> [!question]- PKF7. Pure rolling without slipping on flat ground: center kinematics and bottom contact-point acceleration
> $$s_G = R\theta, \qquad v_G = R\omega, \qquad a_G = R\alpha, \qquad \mathbf{a}_C = R\omega^2\mathbf{j}$$ where $R$ is the outer radius and $C$ is the ground contact point (accelerating straight upward toward $G$).

> [!question]- PKF8. Dual-radius spool (outer radius $R$, inner hub $r$) horizontal cord pull speeds for bottom pull and top pull
> Bottom pull ($P$): $$v_P = \omega(R - r)$$ Top pull ($Q$): $$v_Q = \omega(R + r)$$ In both cases, pure rolling gives $v_G = \omega R$ in the pull direction.

> [!question]- PKF9. Center velocity and angular velocity shortcuts for a gear of radius $R$ between two parallel moving racks
> $$v_G = \frac{v_A + v_B}{2}, \qquad \omega = \frac{v_A - v_B}{2R}$$ where $v_A$ (top) and $v_B$ (bottom) are signed parallel rack velocities and positive $\omega$ is clockwise when $v_A > v_B$.

> [!question]- PKF10. Planar relative-acceleration equation in a translating frame and its Cartesian component expansion
> $$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} - \omega^2\mathbf{r}_{B/A}$$ Components for $\mathbf{r}_{B/A} = r_x\mathbf{i} + r_y\mathbf{j}$: $a_{Bx} = a_{Ax} - \alpha r_y - \omega^2 r_x$ and $a_{By} = a_{Ay} + \alpha r_x - \omega^2 r_y$.

> [!question]- PKF11. Transport theorem and the rotating-frame velocity and five-term acceleration equations
> $$\left(\frac{d\mathbf{Q}}{dt}\right)_{\text{fixed}} = \left(\frac{d\mathbf{Q}}{dt}\right)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{Q}$$ $$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\Omega} \times \mathbf{r}_{B/A} + (\mathbf{v}_{B/A})_{\text{rel}}$$ $$\mathbf{a}_B = \mathbf{a}_A + \dot{\boldsymbol{\Omega}} \times \mathbf{r}_{B/A} + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}_{B/A}) + 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}} + (\mathbf{a}_{B/A})_{\text{rel}}$$

> [!question]- PKF12. Coriolis acceleration formula and curved-slot relative normal acceleration
> $$\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}}, \qquad |\mathbf{a}_{\text{Cor}}| = 2\Omega v_{\text{rel}}, \qquad |(\mathbf{a}_{B/A})_{\text{rel}, n}| = \frac{v_{\text{rel}}^2}{\rho}$$ where $\mathbf{a}_{\text{Cor}}$ is rotated $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in the sense of $\boldsymbol{\Omega}$, and $(\mathbf{a}_{B/A})_{\text{rel}, n}$ points toward the slot's center of curvature.


## Problems with fresh numbers

### PKP1

A motor pulley $A$ of radius $r_A = 0.12$ m starts from rest with constant angular acceleration $\alpha_A = 14$ $\text{rad/s}^2$. A non-slipping belt connects $A$ to the outer rim ($R_B = 0.32$ m) of stepped pulley $B$. A cord wound on the inner hub of $B$ ($r_B = 0.10$ m) hoists load $C$ vertically upward. Evaluate at $t = 2.0$ s.

> [!question]- Part 1. Find the upward velocity $v_C$ (m/s) and upward displacement $s_C$ (m) of load $C$.
> **Hint**
>
> Match belt tangential speed and acceleration ($r_A\omega_A = R_B\omega_B$, $r_A\alpha_A = R_B\alpha_B$), then use $v_C = r_B\omega_B$ and $s_C = \frac{1}{2}(r_B\alpha_B)t^2$.
>
> **Work**
>
> $\omega_A = (14)(2.0) = 28.00\text{ rad/s}$, $\omega_B = (0.12/0.32)(28.00) = 10.50\text{ rad/s}$, $\alpha_B = (0.12/0.32)(14) = 5.250\text{ rad/s}^2$. Thus $v_C = (0.10)(10.50) = 1.050\text{ m/s}$, $a_C = (0.10)(5.250) = 0.525\text{ m/s}^2$, and $s_C = 0.5(0.525)(2.0)^2 = 1.050\text{ m}$.
>
> **Answer:** $v_C = 1.050$ m/s; $s_C = 1.050$ m

> [!question]- Part 2. Find the magnitude of total acceleration $a_P$ ($\text{m/s}^2$) of a point $P$ on the outer rim of pulley $B$.
> **Hint**
>
> $a_{P,t} = R_B\alpha_B$, $a_{P,n} = R_B\omega_B^2$, and $a_P = \sqrt{a_{P,t}^2 + a_{P,n}^2}$.
>
> **Work**
>
> $a_{P,t} = (0.32)(5.250) = 1.680\text{ m/s}^2$, $a_{P,n} = (0.32)(10.50)^2 = 35.28\text{ m/s}^2$, so $a_P = \sqrt{1.680^2 + 35.28^2} = 35.32\text{ m/s}^2$.
>
> **Answer:** $a_P = 35.32$ m/s^2

### PKP2

A rigid ladder $AB$ of length $L = 4.0$ m leans against a smooth vertical wall at $B$ and rests on a horizontal floor at $A$. End $A$ is pulled to the right along the floor at constant speed $v_A = 1.25$ m/s ($a_A = 0$). Take $\theta$ CCW from the floor at $A$ (so CCW rotation is positive). Evaluate at $\theta = 55^\circ$.

> [!question]- Part 1. Find the signed angular velocity $\omega = \dot{\theta}$ (rad/s) and signed angular acceleration $\alpha = \ddot{\theta}$ ($\text{rad/s}^2$) of the ladder.
> **Hint**
>
> Differentiate $x_A = L\cos\theta$ twice: $v_A = -L\sin\theta\,\dot{\theta}$ and $0 = -L\sin\theta\,\ddot{\theta} - L\cos\theta\,\dot{\theta}^2$.
>
> **Work**
>
> $\omega = -\frac{1.25}{(4.0)\sin 55^\circ} = -0.381\text{ rad/s}$; $\alpha = -\frac{\cos 55^\circ}{\sin 55^\circ}(-0.381)^2 = -0.102\text{ rad/s}^2$.
>
> **Answer:** $omega = -0.3815$ rad/s; $alpha = -0.1019$ rad/s^2

> [!question]- Part 2. Find the speed $v_G$ (m/s) of the ladder's midpoint $G$.
> **Hint**
>
> Midpoint $G$ traces a circle of radius $L/2$ about the wall-floor corner, so $v_G = (L/2)|\omega|$.
>
> **Work**
>
> $v_G = 0.5(4.0)|-0.381| = 0.763\text{ m/s}$ (also equals $\sqrt{(v_A/2)^2 + (v_B/2)^2}$ with $v_B = -0.875\text{ m/s}$).
>
> **Answer:** $v_G = 0.7630$ m/s

### PKP3

A hinged boom $OA$ is pivoted at $O$ on a horizontal deck. A hydraulic cylinder connects fixed deck pin $C$ (distance $b = 2.1$ m horizontally from $O$) to boom pin $A$ (distance $a = 2.4$ m along the boom from $O$). At $\theta = 55^\circ$ above the deck, the cylinder extends at $\dot{s} = 0.40$ m/s and accelerates at $\ddot{s} = 0.05$ $\text{m/s}^2$.

> [!question]- Part 1. Find the CCW angular velocity $\dot{\theta}$ (rad/s) and signed angular acceleration $\ddot{\theta}$ ($\text{rad/s}^2$, CCW positive) of the boom.
> **Hint**
>
> Use $s^2 = a^2 + b^2 - 2ab\cos\theta$, then differentiate twice: $s\dot{s} = ab\sin\theta\,\dot{\theta}$ and $\dot{s}^2 + s\ddot{s} = ab\cos\theta\,\dot{\theta}^2 + ab\sin\theta\,\ddot{\theta}$.
>
> **Work**
>
> $s = \sqrt{2.4^2 + 2.1^2 - 2(2.4)(2.1)\cos 55^\circ} = 2.0948\text{ m}$. Then $\dot{\theta} = \frac{(2.0948)(0.40)}{(2.4)(2.1)\sin 55^\circ} = 0.203\text{ rad/s}$, and $\ddot{\theta} = \frac{0.40^2 + (2.0948)(0.05) - (2.4)(2.1)\cos 55^\circ (0.203)^2}{(2.4)(2.1)\sin 55^\circ} = 0.035\text{ rad/s}^2$.
>
> **Answer:** $omega = 0.2030$ rad/s; $alpha = 0.03528$ rad/s^2

### PKP4

A cable spool of outer radius $R = 0.55$ m and inner hub radius $r = 0.20$ m rolls without slipping on a horizontal floor while a horizontal cord on the inner hub is pulled to the right at $v = 2.40$ m/s.

> [!question]- Part 1. When pulled from the bottom of the inner hub (point $P$), find the CW angular speed $\omega_1$ (rad/s) and center speed $v_{G1}$ (m/s).
> **Hint**
>
> Height of $P$ above ground IC is $R - r$, so $\omega_1 = v / (R - r)$ and $v_{G1} = \omega_1 R$.
>
> **Work**
>
> $\omega_1 = \frac{2.40}{0.55 - 0.20} = 6.86\text{ rad/s}$ CW, and $v_{G1} = (6.86)(0.55) = 3.77\text{ m/s}$ right.
>
> **Answer:** $omega_1 = 6.857$ rad/s; $v_{G1} = 3.771$ m/s

> [!question]- Part 2. When pulled from the top of the inner hub (point $Q$), find the CW angular speed $\omega_2$ (rad/s) and center speed $v_{G2}$ (m/s).
> **Hint**
>
> Height of $Q$ above ground IC is $R + r$, so $\omega_2 = v / (R + r)$ and $v_{G2} = \omega_2 R$.
>
> **Work**
>
> $\omega_2 = \frac{2.40}{0.55 + 0.20} = 3.20\text{ rad/s}$ CW, and $v_{G2} = (3.20)(0.55) = 1.760\text{ m/s}$ right.
>
> **Answer:** $omega_2 = 3.200$ rad/s; $v_{G2} = 1.760$ m/s

### PKP5

A spur gear of pitch radius $R = 0.18$ m meshes without slipping between two parallel horizontal racks. The top rack moves to the right at $v_A = 3.6$ m/s, and the bottom rack moves to the left at $v_B = 2.4$ m/s.

> [!question]- Part 1. Using the Instantaneous Center method, find the CW angular speed $\omega$ (rad/s) of the gear and the signed center velocity $v_G$ (m/s, positive to the right).
> **Hint**
>
> Locate the IC at distance $d$ below top point $A$ via $v_A/d = v_B/(2R - d)$, or use $\omega = (v_A - (-v_B))/(2R)$ and $v_G = (v_A + (-v_B))/2$.
>
> **Work**
>
> $d = \frac{2(0.18)(3.6)}{3.6 + 2.4} = 0.2160\text{ m}$, $\omega = \frac{3.6 + 2.4}{2(0.18)} = 16.67\text{ rad/s}$ CW, and $v_G = \frac{3.6 - 2.4}{2} = 0.600\text{ m/s}$.
>
> **Answer:** $omega = 16.67$ rad/s; $v_G = 0.6000$ m/s

### PKP6

In a horizontal slider-crank mechanism, crank $OA$ ($r = 0.15$ m) rotates CCW at constant $\omega_{OA} = 18$ rad/s ($\alpha_{OA} = 0$). Connecting rod $AB$ has length $L = 0.70$ m, and piston $B$ slides along the $+x$-axis. Evaluate at crank angle $\theta = 35^\circ$ above $+x$.

> [!question]- Part 1. Using the Instantaneous Center of rod $AB$, find the CW angular speed $\omega_{AB}$ (rad/s) and the leftward piston speed $v_B$ (m/s).
> **Hint**
>
> Find $y_A = r\sin\theta$, $x_B = r\cos\theta + \sqrt{L^2 - y_A^2}$, and $y_{\text{IC}} = x_B\tan\theta$; then $\omega_{AB} = v_A / r_{A/\text{IC}}$ and $v_B = \omega_{AB} y_{\text{IC}}$.
>
> **Work**
>
> $x_A = 0.1229\text{ m}$, $y_A = 0.0860\text{ m}$, $x_B = 0.8176\text{ m}$, $y_{\text{IC}} = 0.5725\text{ m}$, $r_{A/\text{IC}} = 0.8481\text{ m}$, $v_A = 2.700\text{ m/s}$. Thus $\omega_{AB} = 2.700/0.8481 = 3.184\text{ rad/s}$ CW and $v_B = (3.184)(0.5725) = 1.823\text{ m/s}$ left.
>
> **Answer:** $omega_{AB} = 3.184$ rad/s; $v_B = 1.823$ m/s

> [!question]- Part 2. Find the signed angular acceleration $\alpha_{AB}$ ($\text{rad/s}^2$, CCW positive) and signed horizontal piston acceleration $a_B$ ($\text{m/s}^2$, positive to the right).
> **Hint**
>
> With $\mathbf{a}_A = -\omega_{OA}^2\mathbf{r}_A$ and $\mathbf{r}_{B/A} = (x_B - x_A)\mathbf{i} - y_A\mathbf{j}$, solve $0 = a_{Ay} + \alpha_{AB}r_{Bx} - \omega_{AB}^2 r_{By}$ for $\alpha_{AB}$, then $a_B = a_{Ax} - \alpha_{AB}r_{By} - \omega_{AB}^2 r_{Bx}$.
>
> **Work**
>
> $a_{Ax} = -39.81\text{ m/s}^2$, $a_{Ay} = -27.88\text{ m/s}^2$, $\mathbf{r}_{B/A} = 0.6947\mathbf{i} + (-0.0860)\mathbf{j}\text{ m}$. Solving the $\mathbf{j}$-component gives $\alpha_{AB} = 38.87\text{ rad/s}^2$, and the $\mathbf{i}$-component gives $a_B = -43.51\text{ m/s}^2$.
>
> **Answer:** $alpha_{AB} = 38.87$ rad/s^2; $a_B = -43.51$ m/s^2

### PKP7

A wheel of radius $R = 0.55$ m rolls to the right without slipping on a flat horizontal road. At this instant, center $G$ has velocity $v_G = 6.0$ m/s to the right and acceleration $a_G = 5.0$ $\text{m/s}^2$ to the right.

> [!question]- Part 1. Find the upward acceleration magnitude $a_C$ ($\text{m/s}^2$) of the bottom contact point $C$.
> **Hint**
>
> Pure rolling on flat ground gives $\omega = v_G/R$ and $\mathbf{a}_C = R\omega^2\mathbf{j}$.
>
> **Work**
>
> $\omega = 6.0/0.55 = 10.91\text{ rad/s}$, so $a_C = (0.55)(10.91)^2 = 65.45\text{ m/s}^2$ straight upward.
>
> **Answer:** $a_C = 65.45$ m/s^2

> [!question]- Part 2. Find the acceleration magnitudes of top rim point $T$ ($a_T$) and leading horizontal rim point $D$ ($a_D$) in $\text{m/s}^2$.
> **Hint**
>
> Apply $\mathbf{a}_P = a_G\mathbf{i} + (-\alpha\mathbf{k})\times\mathbf{r}_{P/G} - \omega^2\mathbf{r}_{P/G}$ with $\mathbf{r}_{T/G} = R\mathbf{j}$ and $\mathbf{r}_{D/G} = R\mathbf{i}$.
>
> **Work**
>
> $\mathbf{a}_T = (2a_G)\mathbf{i} - (R\omega^2)\mathbf{j} \implies a_T = \sqrt{(2\cdot5.0)^2 + 65.45^2} = 66.21\text{ m/s}^2$; $\mathbf{a}_D = (a_G - R\omega^2)\mathbf{i} - a_G\mathbf{j} \implies a_D = \sqrt{(5.0 - 65.45)^2 + 5.0^2} = 60.66\text{ m/s}^2$.
>
> **Answer:** $a_T = 66.21$ m/s^2; $a_D = 60.66$ m/s^2

### PKP8

A circular disk rotates CCW about fixed center $O$ with $\Omega = 5.0$ rad/s and $\dot{\Omega} = 3.5$ $\text{rad/s}^2$. A circular-arc slot of radius of curvature $\rho = 0.45$ m is cut into the disk. At this instant, collar $P$ is at $\mathbf{r}_P = 0.60\mathbf{i}$ m, the slot tangent points along $+\mathbf{j}$, and the slot's center of curvature lies to the left ($-\mathbf{i}$). Relative to the disk, the collar moves along $+\mathbf{j}$ at $v_{\text{rel}} = 1.5$ m/s with tangential acceleration $(a_{\text{rel}})_t = 0.5$ $\text{m/s}^2$.

> [!question]- Part 1. Find the absolute speed $v_P$ (m/s) of collar $P$.
> **Hint**
>
> $\mathbf{v}_P = \boldsymbol{\Omega}\times\mathbf{r}_P + \mathbf{v}_{\text{rel}}$, where both terms point along $+\mathbf{j}$.
>
> **Work**
>
> $v_P = (5.0)(0.60) + 1.5 = 4.50\text{ m/s}$ along $+\mathbf{j}$.
>
> **Answer:** $v_P = 4.500$ m/s

> [!question]- Part 2. Find the signed $x$-component $a_{Px}$ ($\text{m/s}^2$) and total acceleration magnitude $a_P$ ($\text{m/s}^2$) of collar $P$.
> **Hint**
>
> Sum all five terms: along $\mathbf{i}$, combine $-\Omega^2 r_P$, Coriolis $2(\Omega\mathbf{k})\times(v_{\text{rel}}\mathbf{j}) = -2\Omega v_{\text{rel}}\mathbf{i}$, and curved-slot normal $-v_{\text{rel}}^2/\rho$; along $\mathbf{j}$, combine $\dot{\Omega}r_P + (a_{\text{rel}})_t$.
>
> **Work**
>
> $a_{Px} = (-15.00) + (-15.00) + (-5.00) = -35.00\text{ m/s}^2$, $a_{Py} = (3.5)(0.60) + 0.5 = 2.60\text{ m/s}^2$, so $a_P = \sqrt{(-35.00)^2 + (2.60)^2} = 35.10\text{ m/s}^2$.
>
> **Answer:** $a_{Px} = -35.00$ m/s^2; $a_P = 35.10$ m/s^2


## Terms

> [!question]- PKT1. Rigid body (kinematic definition)
> An idealized body in which the distance between any two particles stays strictly constant ($|\mathbf{r}_{B/A}| = \text{const}$), so every scribed line rotates through the same $\Delta\theta$ and $\boldsymbol{\omega}, \boldsymbol{\alpha}$ belong to the entire body.

> [!question]- PKT2. Rectilinear vs. curvilinear translation
> Both have $\omega = 0$ and $\alpha = 0$ with every body-fixed line staying parallel to its original orientation; particles follow parallel straight lines in rectilinear translation and congruent curved paths in curvilinear translation.

> [!question]- PKT3. General plane motion
> Planar rigid-body motion combining simultaneous translation and rotation, such as a rolling wheel, a sliding ladder, or the connecting rod of a slider-crank mechanism.

> [!question]- PKT4. Absolute motion analysis
> A scalar kinematics method for single-degree-of-freedom mechanisms that writes a direct geometric position relation between a linear coordinate $s$ and an angle $\theta$, then differentiates symbolically once for velocity and twice for acceleration.

> [!question]- PKT5. Instantaneous Center of Zero Velocity (IC)
> The unique point in the plane of motion (on the body or its rigid extension) that has zero instantaneous linear velocity ($\mathbf{v}_{\text{IC}} = \mathbf{0}$) at a given instant whenever $\omega \neq 0$.

> [!question]- PKT6. Space centrode and body centrode
> The space centrode is the locus of successive IC positions traced in the fixed reference plane, and the body centrode is the locus traced on the moving body; at every instant, the body centrode rolls without slipping on the space centrode.

> [!question]- PKT7. Aronhold-Kennedy theorem of three centers
> For any three rigid bodies $i, j, k$ in planar motion, their three relative instantaneous centers $I_{ij}$, $I_{jk}$, and $I_{ik}$ are collinear.

> [!question]- PKT8. Transport theorem
> The vector differentiation rule relating a vector's time rate of change in a fixed frame to its rate of change in a frame rotating at $\boldsymbol{\Omega}$: $(d\mathbf{Q}/dt)_{\text{fixed}} = (d\mathbf{Q}/dt)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{Q}$.

> [!question]- PKT9. Coriolis acceleration
> The cross-coupling acceleration $2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}}$ arising whenever a particle moves with relative velocity $\mathbf{v}_{\text{rel}}$ inside a reference frame rotating at $\boldsymbol{\Omega}$, combining frame rotation of $\mathbf{v}_{\text{rel}}$ and changing frame speed with radius.

> [!question]- PKT10. Coincident point ($B'$) in rotating-frame analysis
> The material point fixed on the rotating link that lies directly underneath the sliding pin or collar $B$ at the instant considered, so $\mathbf{v}_B = \mathbf{v}_{B'} + \mathbf{v}_{\text{rel}}$ and $\mathbf{a}_B = \mathbf{a}_{B'} + 2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}} + \mathbf{a}_{\text{rel}}$.


## Theory check

> [!question]- PKC1. A Ferris wheel rotates at constant $\omega$ while a pivoted gondola stays upright. What are the gondola's $\omega$, $\alpha$, and particle acceleration?
> The gondola is in curvilinear translation, so $\omega_{\text{gondola}} = 0$ and $\alpha_{\text{gondola}} = 0$. Every point on the gondola still traces a circle of radius $R$ and has centripetal acceleration $R\omega^2$ toward the wheel center.

> [!question]- PKC2. At the contact pitch point of two meshing gears (or rims of two belt-coupled pulleys) with $r_A \neq r_B$, do tangential and normal accelerations match?
> Only tangential accelerations match ($r_A\alpha_A = r_B\alpha_B$). Normal accelerations differ because $a_n = v^2/r$: the smaller pulley or gear has the larger normal acceleration by the ratio $r_B/r_A$.

> [!question]- PKC3. A wheel of radius $R$ rolls without slipping on flat ground at center speed $v_G$. What are the speeds of the bottom contact point $C$, top point $T$, and horizontal-diameter rim point $D$?
> Bottom contact $C$ is the IC so $v_C = 0$; top point $T$ is $2R$ above $C$ so $v_T = 2v_G$; point $D$ is at chord distance $\sqrt{2}R$ from $C$ so $v_D = \sqrt{2}\,v_G$ at $45^\circ$ from horizontal.

> [!question]- PKC4. A dual-radius spool ($R > r$) rests on a rough floor. If you pull a horizontal cord to the right from the bottom of the inner hub, which way does it roll and how does $v_G$ compare to $v_P$?
> It rolls to the right (CW) and winds the cord onto the hub. Because the pull point is at height $R - r > 0$ above the ground contact IC, moving it right drives CW rotation with $v_G = v_P \frac{R}{R - r} > v_P$.

> [!question]- PKC5. At an instant when two points on a rigid link have equal, parallel velocities ($\mathbf{v}_A = \mathbf{v}_B$), where is the IC and what is $\omega$?
> The line connecting the velocity tips is parallel to line $AB$, so the IC lies at infinity and $\omega = 0$ (instantaneous translation).

> [!question]- PKC6. Why is it wrong to set $\mathbf{a}_{\text{IC}} = \mathbf{0}$ in a relative-acceleration equation for a rolling wheel?
> The IC continuously shifts to new material points, so the particle currently at the IC has zero velocity but nonzero acceleration. On flat ground, the contact point accelerates straight upward at $\mathbf{a}_C = R\omega^2\mathbf{j}$ toward center $G$.

> [!question]- PKC7. A collar slides radially inward along a straight rod rotating clockwise. Which way does the Coriolis acceleration point?
> Rotate $\mathbf{v}_{\text{rel}}$ by $90^\circ$ in the clockwise sense (the sense of $\boldsymbol{\Omega}$). For a rod pointing along $+\mathbf{i}$, inward $\mathbf{v}_{\text{rel}}$ is $-\mathbf{i}$, so $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$ points along $+\mathbf{j}$.

> [!question]- PKC8. What extra normal acceleration term must be included (a) for a collar in a curved rotating slot of radius $\rho$, and (b) for a wheel of radius $R$ rolling on a curved track of radius $\rho$?
> (a) Include relative normal acceleration $(\mathbf{a}_{\text{rel}})_n = v_{\text{rel}}^2/\rho$ toward the slot's center of curvature. (b) Center $G$ moves on a circular path of radius $\rho_G = \rho \mp R$, adding normal acceleration $a_{G,n} = v_G^2/\rho_G$ perpendicular to the track.
