---
type: drill-set
generated: drill_to_md
drill: melem-position-velocity-and-acceleration
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Position, Velocity and Acceleration Analysis"
companion: "[[Position, Velocity and Acceleration Analysis - Reviewer]]"
tags:
  - drill
---
# Position, Velocity and Acceleration Analysis - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Position, Velocity and Acceleration Analysis - Reviewer]].

## Formulas from memory

> [!question]- PVAF1. Four-bar vector-loop equation in complex form, plus velocity and acceleration of a constant-length rotating vector $\mathbf{R} = r\,e^{j\theta}$
> $$a\,e^{j\theta_2} + b\,e^{j\theta_3} - c\,e^{j\theta_4} - d = 0$$ Velocity: $\dot{\mathbf{R}} = j\omega\,r\,e^{j\theta}$ (magnitude $r\omega$, perpendicular to $\mathbf{R}$). Acceleration: $\ddot{\mathbf{R}} = (j\alpha - \omega^2)\,r\,e^{j\theta}$ (tangential $r\alpha$ perpendicular to $\mathbf{R}$, normal $r\omega^2$ toward the center).

> [!question]- PVAF2. Freudenstein equation for a four-bar linkage and its three dimensionless constants $K_1, K_2, K_3$
> $$K_1\cos\theta_4 - K_2\cos\theta_2 + K_3 = \cos(\theta_2 - \theta_4)$$ where $K_1 = \frac{d}{a}$, $K_2 = \frac{d}{c}$, and $K_3 = \frac{a^2 - b^2 + c^2 + d^2}{2ac}$.

> [!question]- PVAF3. Four-bar transmission angle formula ($\cos\angle ABO_4$) and the standard minimum design guideline for $\mu$
> $$\cos\angle ABO_4 = \frac{b^2 + c^2 - d^2 - a^2 + 2ad\cos\theta_2}{2bc}$$ Take the acute (or right) angle $\mu = \min(\angle ABO_4,\,180^\circ - \angle ABO_4)$, and keep $\mu \ge 40^\circ$ in loaded mechanisms.

> [!question]- PVAF4. Mechanical advantage ($\text{MA}$) of a frictionless four-bar linkage in terms of torques, angular velocities, and angles $\mu$ and $\gamma$
> $$\text{MA} = \frac{T_4}{T_2} = \frac{\omega_2}{\omega_4} = \frac{c\sin\mu}{a\sin\gamma}$$ where $\mu$ is the transmission angle between coupler and rocker and $\gamma$ is the angle between crank and coupler.

> [!question]- PVAF5. In-line and offset slider-crank position $x$, stroke $s$, and offset time ratio $Q$
> In-line: $x = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$ and $s = 2r$. Offset $e$: $x = r\cos\theta + \sqrt{L^2 - (r\sin\theta - e)^2}$, $s = \sqrt{(L+r)^2 - e^2} - \sqrt{(L-r)^2 - e^2}$, $\alpha = \arcsin\frac{e}{L-r} - \arcsin\frac{e}{L+r}$, and $Q = \frac{180^\circ + \alpha}{180^\circ - \alpha}$.

> [!question]- PVAF6. Relative-velocity and relative-acceleration equations between two points $A$ and $B$ on the same rigid link
> $$\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}, \qquad \mathbf{a}_B = \mathbf{a}_A + \mathbf{a}^n_{B/A} + \mathbf{a}^t_{B/A}$$ with $v_{B/A} = \omega\,\overline{AB}$ perpendicular to $AB$, $a^n_{B/A} = \omega^2\,\overline{AB}$ directed from $B$ toward $A$, and $a^t_{B/A} = \alpha\,\overline{AB}$ perpendicular to $AB$.

> [!question]- PVAF7. Number of instantaneous centers $N$ in an $n$-link mechanism and the angular velocity ratio $\omega_j/\omega_i$ from centers
> $$N = \frac{n(n-1)}{2}, \qquad \frac{\omega_j}{\omega_i} = \frac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$$ where $n$ includes the fixed frame; the ratio is positive (same sense) if $I_{ij}$ lies outside segment $I_{1i}I_{1j}$ and negative (opposite sense) if between.

> [!question]- PVAF8. Rolling-wheel angular velocity $\omega$ and speed $v_P$ of any point $P$ from the ground contact instant center $I$
> $$\omega = \frac{v_O}{R}, \qquad v_P = \omega\,\overline{IP}$$ perpendicular to $IP$. Special points on the rim: $0$ at contact $I$, $\sqrt{2}\,v_O$ at axle height, and $2v_O$ at the top.

> [!question]- PVAF9. Closed-form four-bar angular velocities $\omega_3$ and $\omega_4$ obtained by differentiating the vector-loop equation
> $$\omega_3 = \frac{a\omega_2\sin(\theta_4 - \theta_2)}{b\sin(\theta_3 - \theta_4)}, \qquad \omega_4 = \frac{a\omega_2\sin(\theta_2 - \theta_3)}{c\sin(\theta_4 - \theta_3)}$$

> [!question]- PVAF10. Coriolis acceleration $a_c$ and the full second derivative $\ddot{\mathbf{R}}$ for a pin sliding at radius $\rho$ along a link turning at $\omega_4, \alpha_4$
> $$a_c = 2\omega v_{\text{rel}}, \qquad \ddot{\mathbf{R}} = \left[(\ddot{\rho} - \rho\omega_4^2) + j(\rho\alpha_4 + 2\dot{\rho}\omega_4)\right]e^{j\theta_4}$$ The Coriolis vector is $v_{\text{rel}}$ turned $90^\circ$ in the sense of $\omega$.

> [!question]- PVAF11. Quick-return time ratio $Q$ for a crank-and-slotted-lever ($d > a$) and a Whitworth mechanism ($a > d$)
> Crank-and-slotted-lever: $\psi = 2\arcsin(a/d)$ and $Q = \frac{180^\circ + \psi}{180^\circ - \psi}$. Whitworth: $\alpha = 2\arccos(d/a)$ and $Q = \frac{360^\circ - \alpha}{\alpha}$.

> [!question]- PVAF12. In-line slider-crank piston velocity $v$, acceleration $a$ ($n = L/r$ form), exact dead-center accelerations, and rod angular velocity $|\omega_3|$
> $$v \approx -r\omega\left(\sin\theta + \frac{\sin 2\theta}{2n}\right), \qquad a \approx -r\omega^2\left(\cos\theta + \frac{\cos 2\theta}{n}\right)$$ Exact dead centers: $a_{\text{ODC}} = -r\omega^2(1 + 1/n)$ at $\theta = 0^\circ$, $a_{\text{IDC}} = +r\omega^2(1 - 1/n)$ at $180^\circ$. Rod rate: $|\omega_3| = \frac{r\cos\theta}{L\cos\phi}\omega$.


## Problems with fresh numbers

### PVAP1

A Grashof crank-rocker four-bar linkage has crank $a = 50$ mm, coupler $b = 120$ mm, rocker $c = 85$ mm, and ground link $d = 130$ mm.

> [!question]- Part 1. Find the transmission angle $\mu$ (acute angle at pin $B$, in degrees) at $\theta_2 = 0^\circ$ and at $\theta_2 = 180^\circ$.
> **Hint**
>
> $\cos\angle ABO_4 = \frac{b^2 + c^2 - d^2 - a^2 + 2ad\cos\theta_2}{2bc}$; take $\mu = \min(\angle ABO_4, 180^\circ - \angle ABO_4)$.
>
> **Work**
>
> At $\theta_2 = 0^\circ$: $\cos\angle ABO_4 = 0.7463$, $\angle ABO_4 = 41.73^\circ \Rightarrow \mu(0^\circ) = 41.73^\circ$. At $\theta_2 = 180^\circ$: $\cos\angle ABO_4 = -0.5282$, $\angle ABO_4 = 121.88^\circ \Rightarrow \mu(180^\circ) = 58.12^\circ$.
>
> **Answer:** $mu(0) = 41.73$ deg; $mu(180) = 58.12$ deg

> [!question]- Part 2. Using the extended ($|O_2B| = a + b$) and folded ($|O_2B| = b - a$) toggle positions, find the rocker swing angle $\psi$ (in degrees) and the time ratio $Q \ge 1$ at constant crank speed.
> **Hint**
>
> Apply the law of cosines in triangle $O_2O_4B$ for $|O_2B| = a + b$ and $b - a$ to get $\theta_2$ and $\theta_4$ at each toggle, then $\psi = \theta_{4,\text{fold}} - \theta_{4,\text{ext}}$.
>
> **Work**
>
> Extended ($|O_2B| = 170$ mm): $\theta_2 = 29.22^\circ$, $\theta_4 = 77.52^\circ$. Folded ($|O_2B| = 70$ mm): $\theta_2 = 216.79^\circ$, $\theta_4 = 150.45^\circ$. Swing $\psi = 150.45^\circ - 77.52^\circ = 72.93^\circ$; forward crank angle $= 187.57^\circ$, return $= 172.43^\circ$, so $Q = 1.088$.
>
> **Answer:** $psi = 72.93$ deg; $Q = 1.088$

### PVAP2

A four-bar crank-rocker ($a = 35$ mm, $b = 100$ mm, $c = 75$ mm, $d = 105$ mm) operates in the open circuit at $\theta_2 = 85^\circ$. The crank turns counterclockwise at $\omega_2 = 12$ rad/s with input torque $T_2 = 20$ N·m (neglect friction).

> [!question]- Part 1. Using the Freudenstein equation, find the open-circuit rocker angle $\theta_4$ and coupler angle $\theta_3$ (in degrees).
> **Hint**
>
> Compute $K_1 = d/a$, $K_2 = d/c$, $K_3 = (a^2 - b^2 + c^2 + d^2)/(2ac)$, then $A, B, C$ and the open-circuit root $\theta_4 = 2\arctan((-B - \sqrt{B^2 - 4AC})/(2A))$.
>
> **Work**
>
> $K_1 = 3.0000$, $K_2 = 1.4000$, $K_3 = 1.5000$; $A = -1.5349$, $B = -1.9924$, $C = 4.2908$. Open root $t = 1.1445 \Rightarrow \theta_4 = 97.71^\circ$, and $\theta_3 = \arctan(39.46/91.89) = 23.24^\circ$.
>
> **Answer:** $theta_4 = 97.71$ deg; $theta_3 = 23.24$ deg

> [!question]- Part 2. Find the coupler angular velocity $\omega_3$ and rocker angular velocity $\omega_4$ in rad/s (counterclockwise positive).
> **Hint**
>
> $\omega_3 = \frac{a\omega_2\sin(\theta_4 - \theta_2)}{b\sin(\theta_3 - \theta_4)}$ and $\omega_4 = \frac{a\omega_2\sin(\theta_2 - \theta_3)}{c\sin(\theta_4 - \theta_3)}$.
>
> **Work**
>
> $\omega_3 = \frac{(35)(12)\sin(97.71^\circ - 85^\circ)}{(100)\sin(23.24^\circ - 97.71^\circ)} = -0.959\text{ rad/s}$; $\omega_4 = \frac{(35)(12)\sin(85^\circ - 23.24^\circ)}{(75)\sin(97.71^\circ - 23.24^\circ)} = 5.120\text{ rad/s}$.
>
> **Answer:** $omega_3 = -0.9591$ rad/s; $omega_4 = 5.120$ rad/s

> [!question]- Part 3. Find the mechanical advantage $\text{MA}$ and the frictionless output torque $T_4$ in N·m.
> **Hint**
>
> $\text{MA} = \omega_2/\omega_4 = c\sin\mu/(a\sin\gamma)$ and $T_4 = \text{MA}\cdot T_2$.
>
> **Work**
>
> $\text{MA} = 12/5.120 = 2.344$, so $T_4 = (2.344)(20) = 46.87\text{ N}\cdot\text{m}$.
>
> **Answer:** $MA = 2.344$; $T_4 = 46.87$ N·m

### PVAP3

An offset slider-crank mechanism has crank length $r = 55$ mm, connecting rod length $L = 210$ mm, and line-of-stroke offset $e = 25$ mm.

> [!question]- Part 1. Find the total slider stroke $s$ in mm.
> **Hint**
>
> $s = \sqrt{(L+r)^2 - e^2} - \sqrt{(L-r)^2 - e^2}$.
>
> **Work**
>
> $x_{\max} = \sqrt{(210+55)^2 - 25^2} = 263.82\text{ mm}$, $x_{\min} = \sqrt{(210-55)^2 - 25^2} = 152.97\text{ mm}$, so $s = 263.82 - 152.97 = 110.85\text{ mm}$.
>
> **Answer:** $s = 110.85$ mm

> [!question]- Part 2. Find the crank angle difference $\alpha$ (in degrees) between the two dead-center lines and the time ratio $Q$ at constant crank speed.
> **Hint**
>
> $\alpha = \arcsin\frac{e}{L-r} - \arcsin\frac{e}{L+r}$ and $Q = \frac{180^\circ + \alpha}{180^\circ - \alpha}$.
>
> **Work**
>
> $\alpha = \arcsin(25/(210-55)) - \arcsin(25/(210+55)) = 3.87^\circ$; $Q = (180 + 3.87)/(180 - 3.87) = 1.044$.
>
> **Answer:** $alpha = 3.868$ deg; $Q = 1.044$

### PVAP4

Consider instantaneous centers in planar linkages: (a) a mechanism has $n = 15$ links including the fixed frame; (b) a four-bar linkage has ground distance $\overline{O_2O_4} = 240$ mm and crank speed $\omega_2 = +12$ rad/s (CCW).

> [!question]- Part 1. How many instantaneous centers $N$ does the 15-link mechanism have?
> **Hint**
>
> $N = n(n - 1)/2$ with $n$ including the fixed frame.
>
> **Work**
>
> $N = 15(15 - 1)/2 = 105$.
>
> **Answer:** $N = 105.0$

> [!question]- Part 2. Find the signed rocker angular velocity $\omega_4$ (rad/s, CCW positive) when $I_{24}$ lies between $O_2$ and $O_4$ at $90$ mm from $O_2$, and when $I_{24}$ lies outside $O_2O_4$ at $60$ mm beyond $O_2$.
> **Hint**
>
> $|\omega_4/\omega_2| = \overline{I_{12}I_{24}}/\overline{I_{14}I_{24}}$; negative (opposite sense) if $I_{24}$ lies between $O_2$ and $O_4$, positive (same sense) if outside.
>
> **Work**
>
> Between: $\omega_4 = -(12)\frac{90}{240 - 90} = -7.20\text{ rad/s}$. Outside beyond $O_2$: $\omega_4 = +(12)\frac{60}{240 + 60} = 2.40\text{ rad/s}$.
>
> **Answer:** $omega_4 (between) = -7.200$ rad/s; $omega_4 (outside) = 2.400$ rad/s

### PVAP5

A wheel of diameter $D = 0.70$ m rolls without slipping along a flat road with center speed $v_O = 26$ m/s. A point $P$ on the wheel lies $r_P = 100$ mm from the axle along a line at $\beta = 50^\circ$ above the horizontal on the forward side.

> [!question]- Part 1. Find the wheel angular speed $\omega$ (rad/s) and the linear speed of the topmost point of the rim $v_{\text{top}}$ (m/s).
> **Hint**
>
> $\omega = v_O/R$ with $R = D/2$, and $v_{\text{top}} = 2v_O$.
>
> **Work**
>
> $R = 0.70/2 = 0.350\text{ m}$, $\omega = 26/0.350 = 74.29\text{ rad/s}$, $v_{\text{top}} = 2(26) = 52.0\text{ m/s}$.
>
> **Answer:** $omega = 74.29$ rad/s; $v_top = 52.00$ m/s

> [!question]- Part 2. Using the ground contact point $I$ as the instantaneous center, find the distance $\overline{IP}$ (in m) and the speed $v_P$ (in m/s).
> **Hint**
>
> Relative to contact point $I$: $x_P = r_P\cos\beta$, $y_P = R + r_P\sin\beta$, $\overline{IP} = \sqrt{x_P^2 + y_P^2}$, and $v_P = \omega\,\overline{IP}$.
>
> **Work**
>
> $x_P = 0.0643\text{ m}$, $y_P = 0.4266\text{ m}$, $\overline{IP} = \sqrt{0.0643^2 + 0.4266^2} = 0.4314\text{ m}$, so $v_P = (74.29)(0.4314) = 32.05\text{ m/s}$.
>
> **Answer:** $IP = 0.4314$ m; $v_P = 32.05$ m/s

### PVAP6

In a crank-and-slotted-lever mechanism, crank $O_2A$ of length $a = 50$ mm turns counterclockwise at constant $\omega_2 = 18$ rad/s. Pin $A$ slides in the slot of link 4, which pivots at $O_4 = (150,\,0)$ mm. Analyze the instant when $\theta_2 = 40^\circ$.

> [!question]- Part 1. Find the pin-to-pivot distance $\rho = \overline{O_4A}$ (mm), the sliding speed $\dot{\rho}$ (mm/s, outward positive), and the signed angular velocity $\omega_4$ of the slotted lever (rad/s, CCW positive).
> **Hint**
>
> Find $A = (a\cos\theta_2, a\sin\theta_2)$ and $\theta_4$ from $O_4$ to $A$; project $v_A = a\omega_2$ (at $\theta_2 + 90^\circ$) along and perpendicular to the slot.
>
> **Work**
>
> $A = (38.30,\,32.14)$ mm, $\rho = 116.23\text{ mm}$, $\theta_4 = 163.95^\circ$. With $v_A = 900.0\text{ mm/s}$ at angle $-33.95^\circ$ to the slot: $\dot{\rho} = 746.59\text{ mm/s}$ and $\omega_4 = -4.324\text{ rad/s}$.
>
> **Answer:** $rho = 116.23$ mm; $rho_dot = 746.59$ mm/s; $omega_4 = -4.324$ rad/s

> [!question]- Part 2. Find the signed Coriolis component $a_c = 2\dot{\rho}\omega_4$ (mm/s$^2$), the sliding acceleration $\ddot{\rho}$ (mm/s$^2$), and the lever angular acceleration $\alpha_4$ (rad/s$^2$, CCW positive).
> **Hint**
>
> Resolve $a_A = a\omega_2^2$ (at $\theta_2 + 180^\circ$) along and across the slot: $a_{\parallel} = \ddot{\rho} - \rho\omega_4^2$ and $a_{\perp} = \rho\alpha_4 + 2\dot{\rho}\omega_4$.
>
> **Work**
>
> $a_A = 16,200.0\text{ mm/s}^2$, $a_{\parallel} = 9,046.6$, $a_{\perp} = 13,438.7\text{ mm/s}^2$. $a_c = 2(746.59)(-4.324) = -6,456.7\text{ mm/s}^2$, $\ddot{\rho} = 11,219.9\text{ mm/s}^2$, and $\alpha_4 = (13,438.7 - (-6,456.7))/116.23 = 171.17\text{ rad/s}^2$.
>
> **Answer:** $a_c = -6,456.7$ mm/s^2; $rho_ddot = 11,219.9$ mm/s^2; $alpha_4 = 171.17$ rad/s^2

### PVAP7

Two quick-return shaper drives run at constant crank speed: (a) a crank-and-slotted-lever with crank $a_1 = 75$ mm and fixed center distance $d_1 = 180$ mm; (b) a Whitworth mechanism with crank $a_2 = 130$ mm and fixed center distance $d_2 = 35$ mm.

> [!question]- Part 1. For the crank-and-slotted-lever ($d_1 > a_1$), find the lever swing angle $\psi$ (degrees) and time ratio $Q_1$.
> **Hint**
>
> $\psi = 2\arcsin(a_1/d_1)$ and $Q_1 = (180^\circ + \psi)/(180^\circ - \psi)$.
>
> **Work**
>
> $\psi = 2\arcsin(75/180) = 49.25^\circ$, $Q_1 = (180 + 49.25)/(180 - 49.25) = 1.753$.
>
> **Answer:** $psi = 49.25$ deg; $Q_1 = 1.753$

> [!question]- Part 2. For the Whitworth mechanism ($a_2 > d_2$), find the fast-stroke crank angle $\alpha$ (degrees) and time ratio $Q_2$.
> **Hint**
>
> $\alpha = 2\arccos(d_2/a_2)$ and $Q_2 = (360^\circ - \alpha)/\alpha$.
>
> **Work**
>
> $\alpha = 2\arccos(35/130) = 148.76^\circ$, $Q_2 = (360 - 148.76)/148.76 = 1.420$.
>
> **Answer:** $alpha = 148.76$ deg; $Q_2 = 1.420$

### PVAP8

An in-line slider-crank engine has crank radius $r = 45$ mm, connecting-rod ratio $n = L/r = 4.0$ ($L = 180.0$ mm), and crank speed $N = 500$ rpm. Measure $\theta$ from outer dead center and $x$ from crank center $O_2$, and evaluate at $\theta = 50^\circ$.

> [!question]- Part 1. Find the exact piston position $x$ (mm) and exact signed piston velocity $v$ (m/s).
> **Hint**
>
> $x = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$ and $v = -r\omega[\sin\theta + \sin 2\theta/(2\sqrt{n^2 - \sin^2\theta})]$ with $\omega = 2\pi N/60$.
>
> **Work**
>
> $\omega = 2\pi(500)/60 = 52.36\text{ rad/s}$; $x = 205.59\text{ mm}$; $v = -2.100\text{ m/s}$.
>
> **Answer:** $x = 205.59$ mm; $v = -2.100$ m/s

> [!question]- Part 2. Find the exact signed piston acceleration $a$ (m/s$^2$) at $\theta = 50^\circ$, the maximum acceleration magnitude at outer dead center $|a_{\text{ODC}}|$ (m/s$^2$), and the connecting-rod angular speed $|\omega_3|$ (rad/s).
> **Hint**
>
> $a = -r\omega^2[\cos\theta + (n^2\cos 2\theta + \sin^4\theta)/(n^2 - \sin^2\theta)^{3/2}]$, $|a_{\text{ODC}}| = r\omega^2(1 + 1/n)$, and $|\omega_3| = \frac{r\cos\theta}{L\cos\phi}\omega$.
>
> **Work**
>
> $a = -74.3\text{ m/s}^2$; $|a_{\text{ODC}}| = 154.2\text{ m/s}^2$; $\cos\phi = 0.9815$, so $|\omega_3| = 8.57\text{ rad/s}$.
>
> **Answer:** $a = -74.34$ m/s^2; $|a_ODC| = 154.2$ m/s^2; $|omega_3| = 8.573$ rad/s


## Terms

> [!question]- PVAT1. Kinematic analysis
> Finding the positions, velocities, and accelerations of the links and points of a mechanism from its geometry and input motion alone, without regard to forces.

> [!question]- PVAT2. Assembly circuits (open and crossed)
> The two distinct ways a four-bar linkage can close for a given crank angle $\theta_2$. A crank-rocker remains on one circuit without disassembly unless it passes through a toggle position.

> [!question]- PVAT3. Transmission angle ($\mu$)
> The acute (or right) angle between the coupler and the output link at pin $B$. Keeping $\mu \ge 40^\circ$ ensures most of the coupler force turns the rocker instead of loading the bearing.

> [!question]- PVAT4. Toggle position (dead-center or change-point position)
> A configuration where two links are collinear, so a force in one link has zero moment arm about the pivot of the other, the driven link momentarily stops, and theoretical mechanical advantage tends to infinity.

> [!question]- PVAT5. Mechanical advantage ($\text{MA}$) of a linkage
> The ratio of output torque to input torque ($T_4/T_2$), equal to the inverse angular velocity ratio ($\omega_2/\omega_4$) when friction is neglected.

> [!question]- PVAT6. In-line vs. offset slider-crank
> In an in-line slider-crank the slider's line of stroke passes through crank center $O_2$ (stroke $= 2r$, time ratio $Q = 1$); in an offset slider-crank the line of stroke is shifted by distance $e$ from $O_2$ (stroke $> 2r$, $Q > 1$).

> [!question]- PVAT7. Outer dead center (ODC) and inner dead center (IDC)
> The two stroke extremes of a slider-crank where crank and connecting rod are collinear: $x = L + r$ ($\theta = 0^\circ$) at ODC and $x = L - r$ ($\theta = 180^\circ$) at IDC for an in-line mechanism.

> [!question]- PVAT8. Velocity image
> The triangle $abp$ on a velocity polygon corresponding to three points $A, B, P$ on the same rigid link; it is geometrically similar to link triangle $ABP$ and rotated $90^\circ$ in the sense of the link's angular velocity.

> [!question]- PVAT9. Instantaneous center of velocity (IC, virtual center, centro)
> The point common to two rigid bodies that shares the same absolute velocity at the instant considered. When one body is fixed, the other momentarily rotates about that point with zero velocity.

> [!question]- PVAT10. Aronhold-Kennedy theorem (three-centers-in-line theorem)
> The three instantaneous centers shared by any three rigid bodies ($I_{12}$, $I_{23}$, $I_{13}$) always lie on one straight line.

> [!question]- PVAT11. Coriolis acceleration ($a_c$)
> The extra acceleration component ($2\omega v_{\text{rel}}$) of a point sliding with relative velocity $v_{\text{rel}}$ along a link that is simultaneously rotating at angular velocity $\omega$, directed $90^\circ$ from $v_{\text{rel}}$ in the sense of $\omega$.

> [!question]- PVAT12. Quick-return time ratio ($Q$)
> The ratio of slow (working or cutting) stroke time to fast (return) stroke time at constant crank speed, always defined so that $Q \ge 1$.


## Theory check

> [!question]- PVAC1. Why does the four-bar position problem yield two solutions (or none) for a given $\theta_2$, and what does a negative discriminant mean?
> Closing pin $B$ intersects two arcs (radius $b$ about $A$ and radius $c$ about $O_4$), giving the open and crossed assembly circuits. A negative discriminant in the quadratic means the arcs do not intersect and the linkage cannot be assembled at that $\theta_2$.

> [!question]- PVAC2. Why does the mechanical advantage of a four-bar tend to infinity at a toggle position, and what happens if the output link drives there?
> In $\text{MA} = c\sin\mu/(a\sin\gamma)$, crank and coupler become collinear so $\gamma \to 0$ and $\text{MA} \to \infty$. A force from the output side has zero moment arm about the crank pivot and cannot turn the crank, so a flywheel or second cylinder must carry it through.

> [!question]- PVAC3. Why is the statement 'a point in one body about which another body does not rotate' false for an instantaneous center (Francis No. 52)?
> At the instant considered, the second body does rotate about the instant center (with zero velocity when the first body is fixed). The true definition is a point common to both bodies that has the same absolute velocity.

> [!question]- PVAC4. Where is the instantaneous center located by inspection for (a) a pin joint, (b) a sliding joint, and (c) pure rolling contact?
> (a) At the pin center (a permanent IC); (b) at infinity along a line perpendicular to the direction of sliding; (c) at the point of rolling contact between the two bodies.

> [!question]- PVAC5. How do you determine whether two links turn in the same sense or opposite senses from the location of their instant center $I_{ij}$?
> They turn in the same sense ($\omega_j/\omega_i > 0$) when $I_{ij}$ lies outside the segment joining the two ground-link centers $I_{1i}$ and $I_{1j}$, and in opposite senses ($\omega_j/\omega_i < 0$) when $I_{ij}$ lies between them.

> [!question]- PVAC6. Why is there no Coriolis acceleration in an ordinary slider-crank or Scotch yoke, and what two physical effects cause it in a slotted lever?
> In a slider-crank or Scotch yoke, the slider moves on a fixed guide ($\omega = 0$) and nothing slides along a rotating link. In a rotating slotted link, Coriolis acceleration arises equally from the rotation of the relative velocity vector and the change in transverse speed as the radius changes.

> [!question]- PVAC7. Why is the piston acceleration larger at outer dead center than at inner dead center, and where does the maximum piston speed occur?
> At ODC ($\theta = 0^\circ$) primary and secondary terms add to $r\omega^2(1 + 1/n)$, whereas at IDC ($\theta = 180^\circ$) they subtract to $r\omega^2(1 - 1/n)$, larger by $(n+1)/(n-1)$. Maximum piston speed is slightly above $r\omega$ and occurs before $\theta = 90^\circ$ (near $77^\circ$ for $n = 4$).

> [!question]- PVAC8. For what crank angles is the $n = L/r$ slider-crank approximation exact, and when does it lose accuracy?
> It is exact for piston acceleration at both dead centers ($\theta = 0^\circ$ and $180^\circ$) and for piston velocity at $\theta = 90^\circ$ (where $v = -r\omega$). Because it drops terms of order $1/n^3$, it loses accuracy for short connecting rods ($n < 3$).
