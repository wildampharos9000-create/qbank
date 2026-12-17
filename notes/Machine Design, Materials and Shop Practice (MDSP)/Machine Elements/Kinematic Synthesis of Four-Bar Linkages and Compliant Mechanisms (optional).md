---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
subtopic: "Kinematic synthesis of four-bar linkages and compliant mechanisms"
concepts:
  - function generation
  - path generation
  - motion generation
  - precision points
  - Chebyshev spacing
  - structural error
  - quick-return synthesis
  - perpendicular bisector construction
  - Freudenstein equation
  - complex-number dyad synthesis
  - Roberts-Chebyshev cognate theorem
  - compliant mechanisms
  - pseudo-rigid-body model
  - small-length flexural pivot
  - fixed-guided beam
  - rigid-body replacement synthesis
sources:
  - "Norton, R. L., Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines, 6th ed., McGraw-Hill, 2020"
  - "Uicker, J. J., Pennock, G. R., and Shigley, J. E., Theory of Machines and Mechanisms, 5th ed., Oxford University Press, 2016"
  - "Sandor, G. N., and Erdman, A. G., Advanced Mechanism Design: Analysis and Synthesis, Vol. 2, Prentice-Hall, 1984"
  - "Howell, L. L., Compliant Mechanisms, John Wiley & Sons, 2001"
status: unread
board-subject: MD
tags:
  - reading-pack
  - machine-elements
  - kinematic-synthesis
  - compliant-mechanisms
  - optional-topic
needs:
  - "[[Position, Velocity and Acceleration Analysis]]"
---

# Kinematic Synthesis of Four-Bar Linkages and Compliant Mechanisms

> [!abstract]
> **Kinematic analysis** takes a known linkage and solves for its motion; **kinematic synthesis** reverses that arrow by taking a desired motion and solving for the link lengths and pivot locations. This pack builds directly on the link numbering ($a, b, c, d$), loop-closure geometry and transmission-angle rules from [[Position, Velocity and Acceleration Analysis]] (Norton, Ch. 3, p. 112; Howell, Ch. 5, p. 135). Part 1 covers the three synthesis tasks, Chebyshev precision-point spacing, graphical two-position and three-position constructions, Freudenstein's equation, complex-number dyad synthesis, and Roberts-Chebyshev cognates. Part 2 turns those rigid-body four-bars into monolithic **compliant mechanisms** using Howell's Pseudo-Rigid-Body Model (PRBM) so you can size flexural hinges, compute actuation force via virtual work, and verify bending stress against yield.

---

## 1. The three tasks of kinematic synthesis and precision points

In [[Position, Velocity and Acceleration Analysis]], the four link lengths $(d, a, b, c)$ and input angle $\theta_2$ were given at the start. In **dimensional synthesis**, those lengths are the unknowns. Before writing a single loop equation, you must identify which physical behavior the machine needs, because different tasks constrain different numbers of design parameters.

> [!info] Definition: The three tasks of kinematic synthesis
> - **Function generation** correlates the rotation of an output link to the rotation of an input link, $\theta_4 = f(\theta_2)$, as in a mechanical computing cam, valve actuator, or quick-return drive.
> - **Path generation** guides a tracer point $P$ on the coupler along a prescribed curve $P(x, y)$ in the plane, either with **prescribed timing** (the crank angle $\theta_2$ at each point is specified) or without it (only the curve shape matters, as in a film-advance claw or straight-line needle drive).
> - **Motion generation (rigid-body guidance)** guides an entire coupler body through a sequence of positions and orientations $(x_{Pj}, y_{Pj}, \theta_{3j})$, as in a hatchback liftgate or a folding aircraft seat.

![[ks-01-synthesis-tasks-chebyshev.webp|680]]
*Figure 1: (a) Function, path, and motion generation defined on the standard Norton four-bar linkage. (b) Semicircle projection generating $n = 3$ Chebyshev precision points on $[1, 3]$ to bound structural error.*

Why can a four-bar linkage not match an arbitrary nonlinear function $y = f(x)$ at every single point on an interval? A four-bar has only a finite number of independent geometric parameters (three link-length ratios $a/d, b/d, c/d$ plus scale and starting angles). Consequently, the linkage can match the target curve exactly at only a small, finite set of **precision points** (or precision positions). Between those exact points, the actual output deviates from the desired curve by a **structural error**:

$$\varepsilon(\theta_2) = \theta_{4,\text{actual}}(\theta_2) - \theta_{4,\text{desired}}(\theta_2)$$

If you pick precision points uniformly across the interval $[x_0, x_{n+1}]$, the structural error stays small near the middle of the range and balloons near the endpoints. Pafnuty Chebyshev showed that clustering the precision points closer to the ends of the interval equalizes the peak error ripples across the whole range (Uicker, Pennock, and Shigley, Ch. 10, p. 394). You find the $n$ **Chebyshev precision points** on $[x_0, x_{n+1}]$ by projecting evenly spaced angles on a semicircle onto the interval:

$$x_j = \frac{x_{n+1} + x_0}{2} - \frac{x_{n+1} - x_0}{2}\cos\!\left(\frac{(2j - 1)\pi}{2n}\right), \quad j = 1, 2, \dots, n$$

> [!tip] Quick fact
> With fixed ground link orientation and prescribed initial angles, Freudenstein's equation solves exactly for **3 precision points**. If the initial crank and rocker angles $(\theta_{20}, \theta_{40})$ are left free as extra unknowns, a four-bar function generator can match up to **5 precision points** (and up to **9 precision points** for path generation with prescribed timing).

Once the $n$ precision points $(x_j, y_j)$ are chosen, you map the mathematical variables linearly onto physical crank and rocker sweeps $[\theta_{2,\min}, \theta_{2,\max}]$ and $[\theta_{4,\min}, \theta_{4,\max}]$:

$$\theta_{2j} = \theta_{2,\min} + \frac{\theta_{2,\max} - \theta_{2,\min}}{x_{n+1} - x_0}(x_j - x_0), \qquad \theta_{4j} = \theta_{4,\min} + \frac{\theta_{4,\max} - \theta_{4,\min}}{y_{\max} - y_{\min}}(y_j - y_{\min})$$

> [!example] Example 1: Chebyshev precision points for $y = x^2$
> A four-bar function generator must approximate $y = x^2$ over $x \in [1, 3]$. The input crank sweeps $\theta_2 \in [30^\circ, 120^\circ]$ and the output rocker sweeps $\theta_4 \in [60^\circ, 150^\circ]$. Find the three Chebyshev precision points $(x_j, y_j)$ and the corresponding precision angle pairs $(\theta_{2j}, \theta_{4j})$.
>
> **Solution**
> 1. Compute the midpoint $\frac{1}{2}(3 + 1) = 2$ and half-width $\frac{1}{2}(3 - 1) = 1$. For $n = 3$, the angles $\frac{(2j-1)\pi}{6}$ are $30^\circ, 90^\circ, 150^\circ$:
>    $$x_1 = 2 - \cos 30^\circ = 1.1340, \qquad x_2 = 2 - \cos 90^\circ = 2.0000, \qquad x_3 = 2 - \cos 150^\circ = 2.8660$$
> 2. Evaluate $y_j = x_j^2$:
>    $$y_1 = 1.2859, \qquad y_2 = 4.0000, \qquad y_3 = 8.2141$$
> 3. Map $x \in [1, 3]$ to $\theta_2 \in [30^\circ, 120^\circ]$ ($\Delta\theta_2 = 90^\circ$) and $y \in [1, 9]$ to $\theta_4 \in [60^\circ, 150^\circ]$ ($\Delta\theta_4 = 90^\circ$):
>    $$\theta_{2,1} = 30^\circ + 90^\circ\left(\frac{1.1340 - 1}{2}\right) = 36.03^\circ, \qquad \theta_{4,1} = 60^\circ + 90^\circ\left(\frac{1.2859 - 1}{8}\right) = 63.22^\circ$$
>    $$\theta_{2,2} = 75.00^\circ, \quad \theta_{4,2} = 93.75^\circ; \qquad \theta_{2,3} = 113.97^\circ, \quad \theta_{4,3} = 141.16^\circ$$
>
> > [!success] Answer
> > The three precision pairs $(\theta_{2j}, \theta_{4j})$ are $(36.03^\circ, 63.22^\circ)$, $(75.00^\circ, 93.75^\circ)$, and $(113.97^\circ, 141.16^\circ)$.

---

## 2. Graphical two-position and three-position synthesis

Graphical synthesis uses compass-and-straightedge geometry (or CAD construction lines) to place fixed pivots $O_2, O_4$ and moving pivots $A, B$ directly in the plane. Even when you later refine dimensions numerically, graphical construction reveals toggle limits and workspace collisions immediately.

### Two-position quick-return crank-rocker synthesis

When a motor drives crank $O_2 A$ at constant angular speed $\omega_2$, the rocker $O_4 B$ reaches its two extreme **toggle positions** whenever crank $a$ and coupler $b$ become collinear: once extended ($O_2 B_1 = b + a$) and once folded ($O_2 B_2 = b - a$). Because the crank turns through $\alpha$ degrees during the working stroke and $\beta = 360^\circ - \alpha$ degrees during the return stroke, the **time ratio** $Q$ is:

$$Q = \frac{\alpha}{\beta} = \frac{\alpha}{360^\circ - \alpha} \implies \alpha = \frac{360^\circ Q}{1 + Q}, \qquad \delta = |180^\circ - \alpha| = \frac{180^\circ |Q - 1|}{Q + 1}$$

Here $\delta$ is the **construction angle** between the two dead-center lines $O_2 B_1$ and $O_2 B_2$. Any point $O_2$ from which segment $B_1 B_2$ subtends the angle $\delta$ guarantees the desired time ratio $Q$ and rocker swing $\Delta\theta_4$. Once you pick $O_2$ on those intersecting construction lines, the distances $L_1 = O_2 B_1$ and $L_2 = O_2 B_2$ give the crank and coupler lengths directly:

$$b = \frac{L_1 + L_2}{2}, \qquad a = \frac{|L_1 - L_2|}{2}$$

> [!tip] Quick fact
> For a quick-return mechanism, $Q = 1$ gives $\delta = 0^\circ$; then $O_2$ lies directly on the chord line through $B_1$ and $B_2$. Always verify after placing $O_2$ that the Grashof inequality $S + L < P + Q$ holds with crank $a = S$ and that the minimum transmission angle $\mu_{\min}$ stays acceptable.

![[ks-02-graphical-synthesis.webp|700]]
*Figure 2: (a) Graphical two-position crank-rocker synthesis for $\Delta\theta_4 = 45^\circ$ and $Q = 1.25$ ($\delta = 20^\circ$). (b) Three-position rigid-body guidance locating ground pivots $O_2$ and $O_4$ at the perpendicular-bisector intersections of moving-pivot paths $A_1 A_2 A_3$ and $B_1 B_2 B_3$.*

### Three-position rigid-body guidance via perpendicular bisectors

Suppose a coupler body must pass through three prescribed poses $(P_1, \theta_{3,1})$, $(P_2, \theta_{3,2})$, and $(P_3, \theta_{3,3})$. Choose two convenient attachment points $A$ and $B$ on the moving body. Each point moves along a circle centered at its unknown ground pivot: $A_1, A_2, A_3$ lie on a circle centered at $O_2$, and $B_1, B_2, B_3$ lie on a circle centered at $O_4$.

Because three non-collinear points uniquely determine a circle, $O_2$ is simply the **circumcenter** of $\triangle A_1 A_2 A_3$ (the intersection of the perpendicular bisectors of $A_1 A_2$ and $A_2 A_3$), and $O_4$ is the circumcenter of $\triangle B_1 B_2 B_3$. The link lengths then follow immediately as $a = \|A_1 - O_2\|$, $c = \|B_1 - O_4\|$, $b = \|B_1 - A_1\|$, and $d = \|O_4 - O_2\|$.

> [!example] Example 2: Two-position quick-return crank-rocker synthesis
> Synthesize a crank-rocker four-bar for a rocker of length $c = 60\text{ mm}$ pivoted at $O_4 = (100, 0)\text{ mm}$ that swings $\Delta\theta_4 = 45^\circ$ (from $\theta_{4,1} = 60^\circ$ to $\theta_{4,2} = 105^\circ$) with a time ratio $Q = 1.25$. Place the construction line through $B_1$ at $\phi_1 = 175^\circ$ and the line through $B_2$ at $\phi_2 = \phi_1 + \delta$. Find $O_2$, $a$, $b$, and $d$, and check Grashof class and $\mu_{\min}$.
>
> **Solution**
> 1. Compute crank angles and construction angle $\delta$:
>    $$\alpha = \frac{360^\circ (1.25)}{1 + 1.25} = 200^\circ, \qquad \beta = 160^\circ, \qquad \delta = |180^\circ - 200^\circ| = 20^\circ$$
> 2. Locate the two extreme rocker tip positions from $O_4 = (100, 0)\text{ mm}$:
>    $$B_1 = (100 + 60\cos 60^\circ,\; 60\sin 60^\circ) = (130.00,\; 51.96)\text{ mm}$$
>    $$B_2 = (100 + 60\cos 105^\circ,\; 60\sin 105^\circ) = (84.47,\; 57.96)\text{ mm}$$
> 3. Intersect the ray from $B_1$ at $\phi_1 = 175^\circ$ with the ray from $B_2$ at $\phi_2 = 195^\circ$:
>    $$O_2 = (78.81,\; 56.44)\text{ mm}$$
> 4. Measure distances from $O_2$ to $B_1$ and $B_2$, and to $O_4$:
>    $$L_1 = \|B_1 - O_2\| = 51.38\text{ mm}, \qquad L_2 = \|B_2 - O_2\| = 5.86\text{ mm}$$
>    $$b = \frac{51.38 + 5.86}{2} = 28.62\text{ mm}, \qquad a = \frac{51.38 - 5.86}{2} = 22.76\text{ mm}, \qquad d = \|O_4 - O_2\| = 60.29\text{ mm}$$
> 5. Check Grashof condition ($S = a = 22.76$, $L = d = 60.29$, $P = 28.62$, $Q_{\text{link}} = 60.00$):
>    $$S + L = 22.76 + 60.29 = 83.05\text{ mm} < P + Q_{\text{link}} = 28.62 + 60.00 = 88.62\text{ mm}$$
>    This is a valid **Grashof crank-rocker**. Checking the minimum transmission angle at $\theta_2 = 0^\circ$ gives:
>    $$\cos\mu_{\min} = \frac{b^2 + c^2 - (d - a)^2}{2bc} = \frac{28.62^2 + 60^2 - (60.29 - 22.76)^2}{2(28.62)(60)} \implies \mu_{\min} = 28.74^\circ$$
>    Because $28.74^\circ < 40^\circ$, a designer would move $O_2$ farther along the $\phi_1$ direction (or adjust $\phi_1$) to raise $\mu_{\min}$ above $40^\circ$ before cutting metal.
>
> > [!success] Answer
> > $O_2 = (78.81, 56.44)\text{ mm}$, $a = 22.76\text{ mm}$, $b = 28.62\text{ mm}$, $c = 60.00\text{ mm}$, $d = 60.29\text{ mm}$ (Grashof crank-rocker; $\mu_{\min} = 28.74^\circ$ flags a poor transmission angle that warrants shifting $O_2$).

> [!example] Example 3: Three-position rigid-body guidance
> A coupler triangle has local pivot coordinates $A_{\text{loc}} = (-18, -12)\text{ mm}$ and $B_{\text{loc}} = (22, -10)\text{ mm}$ relative to reference point $P$. Guide the coupler through three poses: $P_1 = (20, 50)\text{ mm}$ at $\theta_{3,1} = 15^\circ$, $P_2 = (50, 65)\text{ mm}$ at $\theta_{3,2} = 35^\circ$, and $P_3 = (80, 45)\text{ mm}$ at $\theta_{3,3} = 5^\circ$. Find the ground pivots $O_2$ and $O_4$ and the resulting link lengths.
>
> **Solution**
> 1. Transform $A_{\text{loc}}$ and $B_{\text{loc}}$ into global coordinates via $X_j = P_j + R(\theta_{3,j}) X_{\text{loc}}$:
>    $$A_1 = (5.72, 33.75), \quad A_2 = (42.14, 44.85), \quad A_3 = (63.11, 31.48)\text{ mm}$$
>    $$B_1 = (43.84, 46.03), \quad B_2 = (73.76, 69.43), \quad B_3 = (102.79, 36.96)\text{ mm}$$
> 2. Intersect the perpendicular bisectors of $A_1 A_2$ and $A_2 A_3$ for $O_2$, and of $B_1 B_2$ and $B_2 B_3$ for $O_4$:
>    $$O_2 = (33.44, 8.06)\text{ mm}, \qquad O_4 = (73.01, 39.55)\text{ mm}$$
> 3. Compute link lengths from pose 1:
>    $$a = \|A_1 - O_2\| = 37.79\text{ mm}, \quad b = \|B_1 - A_1\| = 40.05\text{ mm}, \quad c = \|B_1 - O_4\| = 29.89\text{ mm}, \quad d = \|O_4 - O_2\| = 50.57\text{ mm}$$
>
> > [!success] Answer
> > Ground pivots are $O_2 = (33.44, 8.06)\text{ mm}$ and $O_4 = (73.01, 39.55)\text{ mm}$. Those distances give $a = 37.79\text{ mm}$, $b = 40.05\text{ mm}$, $c = 29.89\text{ mm}$, and $d = 50.57\text{ mm}$.

---

## 3. Analytical synthesis: Freudenstein's equation and complex-number dyads

Graphical methods lose accuracy when link ratios grow large or when you need to optimize structural error across an entire motion range. Analytical synthesis turns the loop-closure equations from [[Position, Velocity and Acceleration Analysis]] into linear algebraic systems.

### Freudenstein's equation for three-point function generation

In [[Position, Velocity and Acceleration Analysis]], eliminating the coupler angle $\theta_3$ from the $x$ and $y$ loop-closure equations produced **Freudenstein's equation**:

$$K_1 \cos\theta_4 - K_2 \cos\theta_2 + K_3 = \cos(\theta_2 - \theta_4)$$

where the three dimensionless **Freudenstein parameters** are:

$$K_1 = \frac{d}{a}, \qquad K_2 = \frac{d}{c}, \qquad K_3 = \frac{a^2 - b^2 + c^2 + d^2}{2ac}$$

Notice the reversal of roles: in analysis, $(K_1, K_2, K_3)$ are known and $\theta_4$ is nonlinear; in synthesis, three precision pairs $(\theta_{2j}, \theta_{4j})$ for $j = 1, 2, 3$ are known, and the equation is **linear** in $(K_1, K_2, K_3)$:

$$\begin{bmatrix} \cos\theta_{4,1} & -\cos\theta_{2,1} & 1 \\ \cos\theta_{4,2} & -\cos\theta_{2,2} & 1 \\ \cos\theta_{4,3} & -\cos\theta_{2,3} & 1 \end{bmatrix} \begin{bmatrix} K_1 \\ K_2 \\ K_3 \end{bmatrix} = \begin{bmatrix} \cos(\theta_{2,1} - \theta_{4,1}) \\ \cos(\theta_{2,2} - \theta_{4,2}) \\ \cos(\theta_{2,3} - \theta_{4,3}) \end{bmatrix}$$

Choosing any convenient ground length $d$ immediately yields $a = d/K_1$, $c = d/K_2$, and $b = \sqrt{a^2 + c^2 + d^2 - 2ac K_3}$.

> [!tip] Quick fact
> If $K_1$ or $K_2$ turns out negative, the corresponding link length $a$ or $c$ is negative. Physically, a negative link length simply means that link points $180^\circ$ opposite to the assumed angle $\theta_{2j}$ or $\theta_{4j}$ at assembly. Keep the sign inside $K_3$ when solving for $b$, or shift the angle by $180^\circ$ and use $|a|$ or $|c|$.

![[ks-03-freudenstein-dyad.webp|680]]
*Figure 3: (a) Structural error curve $\varepsilon(\theta_2)$ of the Freudenstein linkage from Example 4 and crosses zero at the three Chebyshev precision points. (b) Complex-number dyad loop closure moving from pose 1 to pose $j$.*

### Complex-number dyad synthesis (Sandor and Erdman)

For motion or path generation, it is cleaner to treat a four-bar as two independent two-link chains (**dyads**), one on the left ($O_2 \to A \to P$) and one on the right ($O_4 \to B \to P$). Represent the initial dyad vectors as complex numbers $\mathbf{W}_1 = W e^{i\phi_W}$ (ground-to-moving pivot) and $\mathbf{Z}_1 = Z e^{i\phi_Z}$ (moving pivot-to-coupler point).

When the coupler moves from pose 1 to pose $j$ by displacement $\boldsymbol{\delta}_j = \Delta x_j + i\Delta y_j$ and rotation $\alpha_j = \theta_{3j} - \theta_{3,1}$, while the input link rotates by $\beta_j = \theta_{2j} - \theta_{2,1}$, vector loop closure around pose 1 and pose $j$ gives **Sandor and Erdman's standard form** (Sandor and Erdman, Ch. 3, p. 104):

$$\mathbf{W}_1 \left(e^{i\beta_j} - 1\right) + \mathbf{Z}_1 \left(e^{i\alpha_j} - 1\right) = \boldsymbol{\delta}_j$$

For **three precision positions** ($j = 2, 3$), you prescribe the coupler motions $(\boldsymbol{\delta}_2, \alpha_2)$ and $(\boldsymbol{\delta}_3, \alpha_3)$ and choose two crank rotation angles $(\beta_2, \beta_3)$. That leaves a $2 \times 2$ linear complex system for the exact link vectors $\mathbf{W}_1$ and $\mathbf{Z}_1$, so you avoid graphical bisectors altogether. Repeating the process with a second pair of follower rotations $(\gamma_2, \gamma_3)$ synthesizes the right-hand dyad $(\mathbf{U}_1, \mathbf{S}_1)$ and completes the four-bar.

> [!example] Example 4: Freudenstein three-point function generation
> Using the three Chebyshev precision pairs from Example 1 ($(36.03^\circ, 63.22^\circ)$, $(75.00^\circ, 93.75^\circ)$, and $(113.97^\circ, 141.16^\circ)$), synthesize a four-bar with ground length $d = 100\text{ mm}$ to approximate $y = x^2$. Find $a, b, c$, and check the transmission angle across $\theta_2 \in [30^\circ, 120^\circ]$.
>
> **Solution**
> 1. Assemble the $3\times 3$ Freudenstein system using the angles in radians:
>    $$\begin{bmatrix} \cos 63.22^\circ & -\cos 36.03^\circ & 1 \\ \cos 93.75^\circ & -\cos 75.00^\circ & 1 \\ \cos 141.16^\circ & -\cos 113.97^\circ & 1 \end{bmatrix} \begin{bmatrix} K_1 \\ K_2 \\ K_3 \end{bmatrix} = \begin{bmatrix} \cos(-27.19^\circ) \\ \cos(-18.75^\circ) \\ \cos(-27.19^\circ) \end{bmatrix}$$
> 2. Solve for $(K_1, K_2, K_3)$:
>    $$K_1 = 1.4196, \qquad K_2 = 1.4366, \qquad K_3 = 1.4116$$
> 3. Recover link lengths for $d = 100\text{ mm}$:
>    $$a = \frac{100}{1.4196} = 70.44\text{ mm}, \qquad c = \frac{100}{1.4366} = 69.61\text{ mm}$$
>    $$b = \sqrt{70.44^2 + 69.61^2 + 100^2 - 2(70.44)(69.61)(1.4116)} = 77.23\text{ mm}$$
> 4. Check Grashof ($S = 69.61$, $L = 100$, $P = 70.44$, $Q = 77.23$): $S + L = 169.61 > P + Q = 147.67$, so this is a **non-Grashof triple-rocker** that operates smoothly over $\theta_2 \in [30^\circ, 120^\circ]$ with $\mu \ge 41.53^\circ$ until approaching its upper toggle near $120^\circ$ (where structural error rises to $6.82^\circ$).
>
> > [!success] Answer
> > $a = 70.44\text{ mm}$, $b = 77.23\text{ mm}$, $c = 69.61\text{ mm}$, $d = 100.00\text{ mm}$ (non-Grashof triple-rocker; $\mu_{\min} = 41.53^\circ$ across the active sweep).

> [!example] Example 5: Complex-number dyad synthesis
> A coupler point must move through three poses with $\boldsymbol{\delta}_2 = 25 + 15i\text{ mm}$, $\alpha_2 = 20^\circ$, and $\boldsymbol{\delta}_3 = 55 + 5i\text{ mm}$, $\alpha_3 = -10^\circ$. Choose input crank rotations $\beta_2 = 30^\circ$ and $\beta_3 = 65^\circ$. Find the left-hand dyad vectors $\mathbf{W}_1$ and $\mathbf{Z}_1$.
>
> **Solution**
> 1. Form the $2 \times 2$ complex coefficient matrix:
>    $$\begin{bmatrix} e^{i 30^\circ} - 1 & e^{i 20^\circ} - 1 \\ e^{i 65^\circ} - 1 & e^{i(-10^\circ)} - 1 \end{bmatrix} \begin{bmatrix} \mathbf{W}_1 \\ \mathbf{Z}_1 \end{bmatrix} = \begin{bmatrix} 25 + 15i \\ 55 + 5i \end{bmatrix}$$
> 2. Solving the $2 \times 2$ complex system gives:
>    $$\mathbf{W}_1 = -17.34 - 50.65i\text{ mm} \quad (|\mathbf{W}_1| = 53.53\text{ mm at } -108.90^\circ)$$
>    $$\mathbf{Z}_1 = 49.20 - 0.94i\text{ mm} \quad (|\mathbf{Z}_1| = 49.21\text{ mm at } -1.09^\circ)$$
>
> > [!success] Answer
> > Crank vector $\mathbf{W}_1 = 53.53\angle -108.90^\circ\text{ mm}$ and coupler vector $\mathbf{Z}_1 = 49.21\angle -1.09^\circ\text{ mm}$.

---

## 4. Coupler curves, cognates, and straight-line mechanisms

Every point $P$ attached to the coupler of a four-bar traces a closed algebraic curve of degree six (a **tricircular sextic**), capable of producing loops, cusps, figure-eights, and nearly flat straight-line segments. Because a single linkage might collide with a machine frame or have an awkward pivot location, it is worth knowing that any four-bar coupler curve is never unique to one mechanism.

> [!info] Theorem: Roberts-Chebyshev cognate theorem
> Every planar four-bar coupler curve is traced identically by **three distinct cognate four-bar linkages** sharing the same coupler point $P$ at every instant of motion.

You construct the left and right cognates directly from the primary linkage $O_2 A B O_4$ with coupler triangle $A B P$ using the **Cayley diagram** (stretched-out parallelograms and similar triangles):

1. Define the complex coupler ratio $k = \frac{P - A}{B - A} = \frac{r_{AP}}{b}e^{i\gamma}$, where $\gamma$ is the angle from $AB$ to $AP$.
2. Locate the third ground pivot $O_6$ so $\triangle O_2 O_4 O_6$ is directly similar to $\triangle A B P$:
   $$O_6 = O_2 + k(O_4 - O_2)$$
3. Complete the **left cognate** on ground $O_2 O_6$ by scaling the primary links by $|k|$ (so $d_L = |k|d$, $a_L = |k|b = r_{AP}$, $b_L = |k|a$, $c_L = |k|c$).
4. Complete the **right cognate** on ground $O_4 O_6$ using $k_R = 1 - k = \frac{P - B}{A - B}$, which scales the primary links by $|k_R|$ ($d_R = |k_R|d$, $c_R = |k_R|b$, $b_R = |k_R|c$, $a_R = |k_R|a$).

![[ks-04-cognates-coupler-curve.webp|650]]
*Figure 4: Primary four-bar ($O_2, O_4$, solid blue) alongside its left cognate ($O_2, O_6$, dashed green) and right cognate ($O_4, O_6$, dotted red) simultaneously tracing the exact same coupler curve through $P$.*

> [!tip] Quick fact
> If the primary linkage is a Grashof crank-rocker, one of its cognates is also a crank-rocker (often with a much better transmission angle or ground placement) and the third is a double-rocker.

Four-bar coupler curves also power classical **straight-line mechanisms** when exact prismatic guides are impractical due to friction or dirt:
- **Watt linkage** (symmetric double-rocker, coupler midpoint traces an approximate straight line at the inflection point of a figure-eight).
- **Chebyshev linkage** (crossed symmetric four-bar with $d:a:b:c = 2:2.5:1:2.5$ that produces a flat bottom segment).
- **Hoecken linkage** (a Grashof crank-rocker cognate of Chebyshev's linkage with $d:a:b:c = 2:1:2.5:2.5$ and coupler extension $2.5$, turning continuous crank rotation into an approximate constant-velocity straight line).
- **Peaucellier-Lipkin inversor** (an 8-link, 1-DOF mechanism that produces an **exact** mathematical straight line via circle inversion).

> [!example] Example 6: Roberts-Chebyshev cognate dimensions
> A primary four-bar has $O_2 = (0, 0)\text{ mm}$, $O_4 = (80, 0)\text{ mm}$, $a = 35\text{ mm}$, $b = 70\text{ mm}$, $c = 55\text{ mm}$, and coupler point $P$ at $r_{AP} = 50\text{ mm}$, $\gamma = 35^\circ$ CCW from $AB$. Find the third ground pivot $O_6$ and the link lengths of the left and right cognates.
>
> **Solution**
> 1. Compute $k = \frac{50}{70} e^{i 35^\circ} = 0.5851 + 0.4097i$ ($|k| = 0.7143$).
> 2. Locate $O_6$:
>    $$O_6 = O_2 + k(O_4 - O_2) = (0.5851 + 0.4097i)(80) = (46.81,\; 32.78)\text{ mm}$$
> 3. Left cognate link lengths (scaled by $|k| = 0.7143$):
>    $$d_L = 0.7143(80) = 57.14\text{ mm}, \quad a_L = 50.00\text{ mm}, \quad b_L = 0.7143(35) = 25.00\text{ mm}, \quad c_L = 0.7143(55) = 39.29\text{ mm}$$
> 4. Compute $k_R = 1 - k = 0.4149 - 0.4097i$, so $|k_R| = 0.5831$. Right cognate link lengths:
>    $$d_R = 0.5831(80) = 46.65\text{ mm}, \quad c_R = 0.5831(70) = 40.82\text{ mm}, \quad b_R = 0.5831(55) = 32.07\text{ mm}, \quad a_R = 0.5831(35) = 20.41\text{ mm}$$
>
> > [!success] Answer
> > $O_6 = (46.81, 32.78)\text{ mm}$; left cognate $(d_L, a_L, b_L, c_L) = (57.14, 50.00, 25.00, 39.29)\text{ mm}$; right cognate $(d_R, c_R, b_R, a_R) = (46.65, 40.82, 32.07, 20.41)\text{ mm}$.

---

## 5. Compliant mechanisms and the pseudo-rigid-body model (PRBM)

Rigid-body linkages rely on pin joints that introduce backlash, joint friction and assembly part count. A **compliant mechanism** gains at least some of its mobility from the elastic deflection of flexible members rather than sliding or rolling bearings. Because it can be injection-molded, stamped, or laser-cut as a single monolithic part, it eliminates joint clearance and stores elastic strain energy that provides a built-in return spring.

The engineering challenge is that large-deflection beams obey nonlinear elliptic integrals rather than simple $PL^3/(3EI)$ small-deflection formulas. Larry L. Howell's **Pseudo-Rigid-Body Model (PRBM)** bridges this gap by replacing each flexible segment with rigid links joined at **characteristic pivots** backed by torsional springs (Howell, Ch. 5, p. 135). Once modeled this way, every rigid-body synthesis and loop-closure equation from Sections 1–4 applies directly.

![[ks-05-prbm-compliant.webp|720]]
*Figure 5: Three core PRBM elements: (a) small-length flexural pivot ($l \ll L$), (b) initially straight cantilever beam with characteristic radius factor $\gamma \approx 0.85$, and (c) fixed-guided S-curve segment with two symmetric characteristic pivots.*

The three workhorse PRBM elements for planar mechanism design are:

1. **Small-length flexural pivot** ($l \ll L$, where a short thin notch of length $l$ connects two thick rigid segments):
   - Characteristic pivot sits at the midpoint of the flexible segment, so the rigid-link length is $L_{\text{eff}} = L + l/2$.
   - Torsional spring constant:
     $$K = \frac{EI}{l}$$

2. **Cantilever beam with end force** (distributed compliance of length $L$, bending stiffness $EI$):
   - Characteristic pivot sits at $(1 - \gamma)L$ from the fixed wall. That leaves a rigid rotating arm of length $\gamma L$, where $\gamma \approx 0.85$ is the **characteristic radius factor** ($0.8517$ for pure vertical tip force).
   - Tip coordinates as a function of pseudo-rigid-body angle $\Theta$:
     $$a = L\left[(1 - \gamma) + \gamma\cos\Theta\right], \qquad b = \gamma L\sin\Theta$$
   - Torsional spring constant using the **stiffness coefficient** $K_\Theta \approx 2.65$:
     $$K = \gamma K_\Theta \frac{EI}{L}$$

3. **Fixed-guided flexible segment** (both ends remain parallel, forcing an S-curve with a midspan inflection point):
   - Modeled by **two** characteristic pivots separated by $\gamma L$ (with rigid end stubs of $\frac{1-\gamma}{2}L$ at each end).
   - Each of the two torsional springs has stiffness:
     $$K = 2\gamma K_\Theta \frac{EI}{L}$$

> [!tip] Quick fact
> For a rectangular flexure of width $b$ and thickness $h$, $I = bh^3/12$ and maximum bending stress is $\sigma_{\max} = \frac{M_{\max}(h/2)}{I}$. Because compliance scales with $1/h^3$ while stress scales with $1/h^2$, making a flexure **thinner** ($h \downarrow$) and **longer** ($L \uparrow$) cuts actuation force sharply while keeping peak stress low. Polymers such as polypropylene (high $S_y / E$ ratio) excel in compliant mechanisms.

> [!example] Example 7: Cantilever beam PRBM deflection and stress check
> A polypropylene cantilever flexure ($E = 1.4\text{ GPa}$, $S_y = 34\text{ MPa}$) has length $L = 60\text{ mm}$, width $b = 10\text{ mm}$, and thickness $h = 1.5\text{ mm}$. It is deflected by a vertical tip force $F$ to a pseudo-rigid-body angle $\Theta = 25^\circ$. Using $\gamma = 0.85$ and $K_\Theta = 2.65$, find the tip position $(a, b)$, the required force $F$, and the safety factor against yielding.
>
> **Solution**
> 1. Compute second moment of area $I$ and PRBM spring stiffness $K$:
>    $$I = \frac{bh^3}{12} = \frac{(0.010)(0.0015)^3}{12} = 2.8125 \times 10^{-12}\text{ m}^4$$
>    $$K = \gamma K_\Theta \frac{EI}{L} = (0.85)(2.65)\frac{(1.4 \times 10^9)(2.8125 \times 10^{-12})}{0.060} = 0.1478\text{ N}\cdot\text{m/rad}$$
> 2. Tip coordinates at $\Theta = 25^\circ = 0.4363\text{ rad}$:
>    $$a = 60\left[0.15 + 0.85\cos 25^\circ\right] = 55.22\text{ mm}, \qquad b = 60(0.85)\sin 25^\circ = 21.55\text{ mm}$$
> 3. Moment equilibrium at the characteristic pivot ($F \cdot \gamma L \cos\Theta = K\Theta$):
>    $$F = \frac{K\Theta}{\gamma L\cos\Theta} = \frac{(0.1478)(0.4363)}{(0.85)(0.060)\cos 25^\circ} = 1.395\text{ N}$$
> 4. Maximum bending moment at the fixed root ($M_{\max} = F a$) and maximum stress:
>    $$M_{\max} = (1.395)(0.05522) = 0.0771\text{ N}\cdot\text{m}$$
>    $$\sigma_{\max} = \frac{M_{\max}(h/2)}{I} = \frac{(0.0771)(0.00075)}{2.8125 \times 10^{-12}} = 20.55\text{ MPa} \implies \text{SF} = \frac{34}{20.55} = 1.65$$
>
> > [!success] Answer
> > Tip position $(a, b) = (55.22, 21.55)\text{ mm}$, required force $F = 1.40\text{ N}$, peak bending stress $\sigma_{\max} = 20.55\text{ MPa}$ ($\text{SF} = 1.65$).

---

## 6. Rigid-body replacement synthesis of compliant four-bars

With the PRBM in hand, **rigid-body replacement synthesis** turns any four-bar design into a compliant mechanism in three steps:

1. **Synthesize the rigid-body four-bar** using Sections 2–4 so the link ratios $(d, a, b, c)$ hit your target path, function, or poses.
2. **Replace joints and links with compliant equivalents**: swap pin joints for small-length flexural pivots ($K = EI/l$), or replace entire crank/rocker arms with fixed-guided or cantilever flexures whose characteristic pivot spacing matches the synthesized rigid link lengths.
3. **Solve force-deflection and check stress via virtual work**: sum the elastic strain energy stored in all $m$ torsional springs, $V = \sum_{i=1}^{m} \frac{1}{2} K_i \Psi_i^2$, where $\Psi_i$ is the relative angular deflection at pivot $i$. By the principle of virtual work, an input force $F_{\text{in}}$ acting through displacement $x_{\text{in}}$ satisfies:

$$F_{\text{in}} = \frac{dV}{dx_{\text{in}}} = \sum_{i=1}^{m} K_i \Psi_i \frac{d\Psi_i}{dx_{\text{in}}}$$

![[ks-06-compliant-fourbar-synthesis.webp|680]]
*Figure 6: (a) Compliant parallel-guiding four-bar stage using two fixed-guided legs and its PRBM equivalent. (b) Nonlinear actuation force $F(\Delta x)$ computed from virtual work across all four characteristic pivots.*

The virtual-work energy view also explains **bistable compliant mechanisms** (such as compliant snap-action switches and over-center clamps). If the rigid-body geometry forces the flexible legs to compress slightly before snapping past an inline toggle position, the potential energy $V(\theta)$ develops two local minima separated by an unstable peak ($dV/d\theta = 0$, $d^2 V/d\theta^2 < 0$). The mechanism then holds two distinct stable states with zero continuous power.

> [!tip] Quick fact
> In a **parallel-guiding compliant four-bar** (two identical vertical fixed-guided legs of length $L$ supporting a rigid shuttle), the shuttle stays parallel to ground without rotation, and each leg undergoes an identical S-curve deflection. That means **four** characteristic pivots deflect equally by $\Psi_i = \Theta$. The total strain energy is $V = 4\left(\frac{1}{2} K \Theta^2\right) = 2 K \Theta^2$.

> [!example] Example 8: Compliant parallel-guiding four-bar stage
> A monolithic polypropylene parallel-guiding stage ($E = 1.4\text{ GPa}$, $S_y = 34\text{ MPa}$) uses two identical fixed-guided legs of length $L = 50\text{ mm}$, width $b = 12\text{ mm}$, and thickness $h = 1.2\text{ mm}$. Find the pseudo-rigid-body angle $\Theta$, the horizontal actuation force $F$ required for a shuttle displacement $\Delta x = 8\text{ mm}$, and the bending safety factor.
>
> **Solution**
> 1. Compute $I$ and the single-pivot fixed-guided spring stiffness $K$:
>    $$I = \frac{(0.012)(0.0012)^3}{12} = 1.728 \times 10^{-12}\text{ m}^4$$
>    $$K = 2\gamma K_\Theta \frac{EI}{L} = 2(0.85)(2.65)\frac{(1.4 \times 10^9)(1.728 \times 10^{-12})}{0.050} = 0.2180\text{ N}\cdot\text{m/rad}$$
> 2. From PRBM kinematics, $\Delta x = \gamma L \sin\Theta$:
>    $$\sin\Theta = \frac{8}{0.85(50)} = 0.1882 \implies \Theta = 10.85^\circ = 0.1894\text{ rad}$$
> 3. Apply virtual work across all four pivots ($\Delta x = \gamma L\sin\Theta \implies \frac{d\Theta}{d(\Delta x)} = \frac{1}{\gamma L\cos\Theta}$):
>    $$F = 4 K \Theta \frac{d\Theta}{d(\Delta x)} = \frac{4(0.2180)(0.1894)}{(0.85)(0.050)\cos 10.85^\circ} = 3.955\text{ N}$$
> 4. Check bending stress. Each leg carries $F_{\text{leg}} = F/2 = 1.978\text{ N}$. Because the inflection point is at mid-height of the leg's axial projection $a_{\text{leg}} = L[(1 - \gamma) + \gamma\cos\Theta] = 49.24\text{ mm}$, the maximum moment at each end is:
>    $$M_{\max} = F_{\text{leg}}\left(\frac{a_{\text{leg}}}{2}\right) = (1.978)\left(\frac{0.04924}{2}\right) = 0.0487\text{ N}\cdot\text{m}$$
>    $$\sigma_{\max} = \frac{(0.0487)(0.0006)}{1.728 \times 10^{-12}} = 16.91\text{ MPa} \implies \text{SF} = \frac{34}{16.91} = 2.01$$
>
> > [!success] Answer
> > $\Theta = 10.85^\circ$, actuation force $F = 3.96\text{ N}$, and peak bending stress $\sigma_{\max} = 16.91\text{ MPa}$ ($\text{SF} = 2.01$).

---

## 7. Self-checks

> [!question]- 1. Why do Chebyshev precision points outperform uniform spacing for function generation?
> > [!success]- Answer
> > Uniformly spaced precision points concentrate structural error near the ends of the interval. Chebyshev spacing clusters precision points closer to the interval endpoints via $x_j = \frac{x_{n+1}+x_0}{2} - \frac{x_{n+1}-x_0}{2}\cos\!\left(\frac{(2j-1)\pi}{2n}\right)$ and equalizes the maximum error ripples across the entire range.

> [!question]- 2. A crank-rocker quick-return linkage must have a time ratio $Q = 1.5$. What is its construction angle $\delta$?
> > [!success]- Answer
> > Using $\delta = \frac{180^\circ |Q - 1|}{Q + 1} = \frac{180^\circ(0.5)}{2.5} = 36^\circ$ (equivalently $\alpha = 216^\circ$, $\beta = 144^\circ$, $\delta = |180^\circ - 216^\circ| = 36^\circ$).

> [!question]- 3. When solving Freudenstein's equation for three precision points, what does a negative value of $K_1$ mean?
> > [!success]- Answer
> > Since $K_1 = d/a$, a negative $K_1$ means crank $a$ is oriented $180^\circ$ opposite to the specified $\theta_{2j}$ angles at assembly. Retain the sign of $a$ when computing $b$ from $K_3$, or shift all $\theta_{2j}$ by $180^\circ$ and take $|a|$.

> [!question]- 4. A primary four-bar has ground $d = 100\text{ mm}$, coupler $b = 80\text{ mm}$, and coupler point $P$ at $r_{AP} = 60\text{ mm}$ from $A$. What is the ground length $d_L$ of its left Roberts-Chebyshev cognate?
> > [!success]- Answer
> > The left cognate scales every link by $|k| = r_{AP}/b = 60/80 = 0.75$. Therefore $d_L = 0.75(100) = 75\text{ mm}$.

> [!question]- 5. In Howell's PRBM for a cantilever beam of length $L$, where is the characteristic pivot located and what is its torsional spring stiffness?
> > [!success]- Answer
> > The pivot sits at $(1 - \gamma)L \approx 0.15L$ from the fixed root (leaving rigid arm $\gamma L \approx 0.85L$), with torsional spring stiffness $K = \gamma K_\Theta \frac{EI}{L}$ where $\gamma \approx 0.85$ and $K_\Theta \approx 2.65$.

> [!question]- 6. If you double the thickness $h$ of a rectangular flexure while keeping length $L$, width $b$, and deflection angle $\Theta$ constant, by what factor do the actuation force $F$ and maximum bending stress $\sigma_{\max}$ change?
> > [!success]- Answer
> > Since $I = bh^3/12$, doubling $h$ increases $I$ by $8\times$, which increases $K$ and therefore the actuation force $F$ by **$8\times$**. Because $\sigma_{\max} = M_{\max}(h/2)/I$ and $M_{\max} \propto F \propto h^3$, while $I \propto h^3$ and $c = h/2 \propto h$, the maximum bending stress increases by **$2\times$** (proportional to $h$).

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Identify the task in 10 seconds**:
   - $\theta_4 = f(\theta_2)$ $\to$ **Function generation** (use Chebyshev spacing + Freudenstein's equation).
   - Quick-return rocker ($\Delta\theta_4, Q$) $\to$ **Two-position toggle synthesis** ($\alpha = 360^\circ Q/(1+Q)$, $\delta = |180^\circ - \alpha|$).
   - Rigid coupler poses $(P_j, \theta_{3j})$ $\to$ **Motion generation** (perpendicular bisectors for 3 positions, or complex-number dyad $\mathbf{W}_1(e^{i\beta_j}-1) + \mathbf{Z}_1(e^{i\alpha_j}-1) = \boldsymbol{\delta}_j$).
   - Elastic beam / flexure $\to$ **Compliant PRBM** (pick cantilever $\gamma K_\Theta EI/L$, fixed-guided $2\gamma K_\Theta EI/L$, or small-length $EI/l$).
2. **Run the two mandatory kinematic sanity checks** on any synthesized four-bar:
   - Grashof inequality: $S + L < P + Q$ (with $S = a$ for a crank-rocker).
   - Transmission angle: $\mu_{\min} \ge 40^\circ$ across the operating sweep.
3. **Run the two mandatory compliant checks**:
   - Force via virtual work ($F = \sum K_i \Psi_i \frac{d\Psi_i}{dx}$).
   - Yielding check ($\sigma_{\max} = M_{\max}c/I \le S_y / N$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Notes |
|---|---|---|
| Chebyshev spacing ($n$ pts) | $x_j = \frac{x_{n+1}+x_0}{2} - \frac{x_{n+1}-x_0}{2}\cos\!\left(\frac{(2j-1)\pi}{2n}\right)$ | $j = 1,\dots,n$ on $[x_0, x_{n+1}]$ |
| Quick-return angles | $\alpha = \frac{360^\circ Q}{1+Q},\quad \delta = \frac{180^\circ \lvert Q-1\rvert}{Q+1}$ | $Q = \alpha/\beta$ |
| Crank & coupler from $L_1, L_2$ | $b = \frac{L_1 + L_2}{2},\quad a = \frac{\lvert L_1 - L_2\rvert}{2}$ | $L_1 = O_2 B_1$, $L_2 = O_2 B_2$ |
| Freudenstein equation | $K_1\cos\theta_4 - K_2\cos\theta_2 + K_3 = \cos(\theta_2-\theta_4)$ | $K_1 = \frac{d}{a},\; K_2 = \frac{d}{c},\; K_3 = \frac{a^2-b^2+c^2+d^2}{2ac}$ |
| Complex dyad loop closure | $\mathbf{W}_1(e^{i\beta_j}-1) + \mathbf{Z}_1(e^{i\alpha_j}-1) = \boldsymbol{\delta}_j$ | $\alpha_j = \theta_{3j}-\theta_{3,1},\; \beta_j = \theta_{2j}-\theta_{2,1}$ |
| Cognate ground pivot | $O_6 = O_2 + k(O_4 - O_2)$ | $k = \frac{r_{AP}}{b}e^{i\gamma}$ |
| Small-length flexural pivot | $K = \frac{EI}{l},\quad L_{\text{eff}} = L + \frac{l}{2}$ | Valid when $l \ll L$ |
| Cantilever PRBM | $K = \gamma K_\Theta \frac{EI}{L}$ | $\gamma \approx 0.85,\; K_\Theta \approx 2.65$ |
| Fixed-guided PRBM (each pivot) | $K = 2\gamma K_\Theta \frac{EI}{L}$ | Two characteristic pivots per leg |
| PRBM tip coordinates | $a = L[(1-\gamma)+\gamma\cos\Theta],\; b = \gamma L\sin\Theta$ | Rectangular $I = bh^3/12$ |
| Virtual work actuation | $F_{\text{in}} = \sum_{i=1}^m K_i \Psi_i \frac{d\Psi_i}{dx_{\text{in}}}$ | $\Psi_i$: spring deflection angle |
| Flexural bending stress | $\sigma_{\max} = \frac{M_{\max}(h/2)}{I} \le \frac{S_y}{N}$ | Static yield check |

---

## Appendix B. Board traps

1. **Convert $\Theta$ to radians before multiplying $K\Theta$**: Because $K$ has units of $\text{N}\cdot\text{m/rad}$, plugging degrees into $K\Theta$ inflates the computed force by $180/\pi \approx 57.3\times$.
2. **Count every characteristic pivot in fixed-guided stages**: One fixed-guided leg contains two characteristic pivots ($K = 2\gamma K_\Theta EI/L$ each), so a two-leg parallel-guiding stage stores energy in four pivots.
3. **Check transmission angle and branch circuits after Grashof**: A Grashof linkage still locks or chatters if $\mu_{\min} < 40^\circ$, or fails to reach all poses continuously if precision points sit on opposite assembly branches.
4. **Avoid linear $PL^3/(3EI)$ above $10^\circ$**: Linear beam theory ignores axial foreshortening ($L - a$) and overpredicts tip height; use the PRBM coordinates $(a, b)$ instead.
5. **Keep negative $K_1$ or $K_2$ signs inside $K_3$**: When Freudenstein returns $K_1 < 0$, substitute the signed $a = d/K_1$ into $K_3 = (a^2 - b^2 + c^2 + d^2)/(2ac)$ before taking the square root for $b$.

---

## Appendix C. Source index

1. **Norton, R. L.** *Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines*, 6th ed., McGraw-Hill, 2020: Chapters 3 (Graphical Linkage Synthesis) and 5 (Analytical Linkage Synthesis, Freudenstein, dyads, cognates).
2. **Uicker, J. J., Pennock, G. R., and Shigley, J. E.** *Theory of Machines and Mechanisms*, 5th ed., Oxford University Press, 2016: Chapters 10–11 (Synthesis of Linkages, Chebyshev spacing, Roberts-Chebyshev theorem).
3. **Sandor, G. N., and Erdman, A. G.** *Advanced Mechanism Design: Analysis and Synthesis*, Vol. 2, Prentice-Hall, 1984: Chapter 3 (Complex-number standard-form dyad synthesis).
4. **Howell, L. L.** *Compliant Mechanisms*, John Wiley & Sons, 2001: Chapters 4–6 (Small-length flexural pivots, Pseudo-Rigid-Body Model for cantilever and fixed-guided beams, rigid-body replacement synthesis, virtual work, and bistability).
