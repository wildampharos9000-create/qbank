---
type: drill-set
generated: drill_to_md
drill: dyn-rotation-and-rigid-body-dynamics
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Rotation & rigid-body dynamics"
companion: "[[Rotation & rigid-body dynamics - Reviewer]]"
tags:
  - drill
---
# Rotation & rigid-body dynamics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Rotation & rigid-body dynamics - Reviewer]].

## Formulas from memory

> [!question]- RBDF1. Constant angular acceleration equations and rpm-to-rad/s conversion
> $$\omega_f = \omega_0 + \alpha t, \qquad \theta = \omega_0 t + \frac{1}{2}\alpha t^2, \qquad \omega_f^2 = \omega_0^2 + 2\alpha\theta, \qquad \omega = \frac{2\pi N}{60}$$ with $\theta$ in rad, $\omega$ in rad/s, $\alpha$ in $\text{rad/s}^2$, and $N$ in rpm.

> [!question]- RBDF2. Linear velocity and normal-tangential acceleration of a point at radius $r$ in fixed-axis rotation
> $$v = r\omega, \qquad a_t = r\alpha, \qquad a_n = r\omega^2 = \frac{v^2}{r}, \qquad a = \sqrt{a_t^2 + a_n^2}$$ with $r$ in m, $v$ in m/s, and $a$ in $\text{m/s}^2$.

> [!question]- RBDF3. Planar relative velocity equation and Instantaneous Center (IC) speed relation
> $$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}, \qquad v_P = \omega\,r_{P/\text{IC}}$$ where $r_{P/\text{IC}}$ is the distance from the IC to point $P$ (valid for velocity only).

> [!question]- RBDF4. Rotating-frame acceleration equation and Coriolis acceleration term
> $$\mathbf{a}_B = \mathbf{a}_A + \dot{\boldsymbol{\Omega}}\times\mathbf{r}_{B/A} + \boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}_{B/A}) + 2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}} + \mathbf{a}_{\text{rel}}$$ where the Coriolis acceleration is $\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$ (in $\text{m/s}^2$).

> [!question]- RBDF5. Planar Newton-Euler equations of motion and fixed-axis moment equation about pin $O$
> $$\sum F_x = m a_{Gx}, \qquad \sum F_y = m a_{Gy}, \qquad \sum M_G = I_G\alpha$$ About a fixed pin $O$: $$\sum M_O = I_O\alpha, \qquad I_O = I_G + m r_G^2$$ with $I$ in $\text{kg}\cdot\text{m}^2$.

> [!question]- RBDF6. Slipping vs. tipping acceleration thresholds and normal-force shift for a uniform rectangular block (width $b$, height $h$)
> $$a_{\text{slip}} = \mu_s g, \qquad a_{\text{tip}} = g\left(\frac{b}{h}\right), \qquad x_N = \frac{a_G}{g}\left(\frac{h}{2}\right)$$ The smaller of $a_{\text{slip}}$ and $a_{\text{tip}}$ governs which mode occurs first.

> [!question]- RBDF7. Center of percussion distance $q$ measured from fixed pivot $O$
> $$q = \frac{I_O}{m r_G} = \frac{k_O^2}{r_G} = r_G + \frac{k_G^2}{r_G}$$ For a uniform slender rod of length $L$ pivoted at one end, $q = \frac{2}{3}L$.

> [!question]- RBDF8. Pure rolling acceleration $a_G$ and minimum static friction coefficient $\mu_{s,\min}$ on an incline of angle $\theta$
> $$a_G = \frac{g\sin\theta}{1 + k_G^2/r^2}, \qquad \mu_{s,\min} = \frac{\tan\theta}{1 + r^2/k_G^2}$$ Valid only when $\mu_s \ge \mu_{s,\min}$; otherwise the body slips.

> [!question]- RBDF9. Total planar kinetic energy of a rigid body in general plane motion (and its fixed-axis and pure-rolling forms)
> $$T = \frac{1}{2}m v_G^2 + \frac{1}{2}I_G\omega^2$$ Simplifies to $T = \frac{1}{2}I_O\omega^2$ for fixed-axis rotation about $O$ and $T = \frac{1}{2}I_{\text{IC}}\omega^2$ for pure rolling without slipping.

> [!question]- RBDF10. Rotational shaft power and flywheel energy fluctuation with coefficient of fluctuation $C_s$
> $$P = T\omega = 2\pi N T\ (1\ \text{hp} = 0.746\ \text{kW})$$ $$\Delta E = \frac{1}{2}I(\omega_{\max}^2 - \omega_{\min}^2) = I\omega_{\text{avg}}^2 C_s, \qquad C_s = \frac{\omega_{\max} - \omega_{\min}}{\omega_{\text{avg}}}$$

> [!question]- RBDF11. Planar angular impulse-momentum about fixed pin $O$ and eccentric impact restitution at contact point $C$
> $$I_O\omega_1 + \sum\int_{t_1}^{t_2} M_O\,dt = I_O\omega_2, \qquad e = \frac{(v_{C,B})_2 - (v_{C,A})_2}{(v_{C,A})_1 - (v_{C,B})_1}$$ with $v_{C,\text{rod}} = d\omega$ at impact distance $d$ from pin $O$.

> [!question]- RBDF12. 3D compound angular acceleration and steady orthogonal gyroscopic moment
> $$\boldsymbol{\alpha} = (\dot{\boldsymbol{\omega}})_{xyz} + \boldsymbol{\Omega}\times\boldsymbol{\omega}, \qquad \mathbf{M}_G = \boldsymbol{\Omega}_p \times \mathbf{H}_s, \qquad M_G = I_s\omega_s\Omega_p$$ where $\mathbf{M}_G$ is the moment exerted on the rotor (the reaction on the bearings/hull is $-\mathbf{M}_G$).


## Problems with fresh numbers

### RBDP1

A punching-press flywheel rotates at 22.00 rad/s and slows uniformly to 19.50 rad/s during a punching operation lasting 1.50 s. The flywheel rim radius is $r = 0.75\ \text{m}$.

> [!question]- Part 1. Compute the angular acceleration $\alpha$ in $\text{rad/s}^2$ (include sign, with initial rotation positive).
> **Hint**
>
> $\alpha = (\omega_f - \omega_0) / t$
>
> **Work**
>
> $\alpha = (19.50 - 22.00) / 1.50 = -1.67\ \text{rad/s}^2$
>
> **Answer:** $alpha = -1.667$ rad/s^2

> [!question]- Part 2. Find the number of revolutions turned during the punch.
> **Hint**
>
> $\theta = \frac{\omega_0 + \omega_f}{2}t$ and $\text{rev} = \theta / (2\pi)$
>
> **Work**
>
> $\theta = \frac{ 22.00 + 19.50 }{2}(1.50) = 31.125\ \text{rad}$, $\text{rev} = 31.125 / (2\pi) = 4.95\ \text{rev}$
>
> **Answer:** $Revolutions = 4.954$ rev

> [!question]- Part 3. Find the magnitude of the total acceleration of a rim point at the end of the punch in $\text{m/s}^2$.
> **Hint**
>
> $a_t = r|\alpha|$, $a_n = r\omega_f^2$, and $a = \sqrt{a_t^2 + a_n^2}$
>
> **Work**
>
> $a_t = (0.75)(|-1.67|) = 1.250\ \text{m/s}^2$, $a_n = (0.75)(19.50)^2 = 285.19\ \text{m/s}^2$, $a = \sqrt{a_t^2 + a_n^2} = 285.19\ \text{m/s}^2$
>
> **Answer:** $a = 285.19$ m/s^2

### RBDP2

A straight slotted arm rotates counterclockwise in a horizontal plane about fixed pin $O$ with $\Omega = 2.5\ \text{rad/s}$ and $\dot{\Omega} = 1.0\ \text{rad/s}^2$. At $r = 0.60\ \text{m}$, a collar $C$ slides outward along the arm at $v_{\text{rel}} = 2.2\ \text{m/s}$ with relative radial acceleration $a_{\text{rel}} = -0.4\ \text{m/s}^2$.

> [!question]- Part 1. Find the radial acceleration component $a_r$ (outward positive) and transverse component $a_\theta$ (CCW positive) in $\text{m/s}^2$.
> **Hint**
>
> $a_r = a_{\text{rel}} - r\Omega^2$ and $a_\theta = r\dot{\Omega} + 2\Omega v_{\text{rel}}$
>
> **Work**
>
> $a_r = -0.4 - (0.60)(2.5)^2 = -4.15\ \text{m/s}^2$; $a_\theta = (0.60)(1.0) + 2(2.5)(2.2) = 11.60\ \text{m/s}^2$
>
> **Answer:** $a_r = -4.150$ m/s^2; $a_theta = 11.60$ m/s^2

> [!question]- Part 2. Determine the magnitude of the absolute acceleration $a_C$ of the collar in $\text{m/s}^2$.
> **Hint**
>
> $a_C = \sqrt{a_r^2 + a_\theta^2}$
>
> **Work**
>
> $a_C = \sqrt{(-4.15)^2 + (11.60)^2} = 12.32\ \text{m/s}^2$
>
> **Answer:** $a_C = 12.32$ m/s^2

### RBDP3

A hoist drum of mass $m_d = 30\ \text{kg}$, outer radius $R = 0.20\ \text{m}$, and radius of gyration $k_O = 0.140\ \text{m}$ rotates about its fixed horizontal axle $O$ against a constant bearing friction torque $M_f = 14\ \text{N}\cdot\text{m}$. A light inextensible cable wrapped around the drum supports a hanging block of mass $m_b = 30\ \text{kg}$ ($g = 9.81\ \text{m/s}^2$). The system is released from rest.

> [!question]- Part 1. Find the drum angular acceleration $\alpha$ in $\text{rad/s}^2$ and block downward acceleration $a$ in $\text{m/s}^2$.
> **Hint**
>
> $I_O = m_d k_O^2$, $\alpha = (m_b g R - M_f) / (I_O + m_b R^2)$, and $a = R\alpha$
>
> **Work**
>
> $I_O = (30)(0.140)^2 = 0.588\ \text{kg}\cdot\text{m}^2$, $\alpha = [(30)(9.81)(0.20) - 14] / [0.588 + (30)(0.20)^2] = 25.09\ \text{rad/s}^2$, $a = (0.20)(25.09) = 5.02\ \text{m/s}^2$
>
> **Answer:** $alpha = 25.09$ rad/s^2; $a = 5.018$ m/s^2

> [!question]- Part 2. Find the cable tension $T$ and vertical bearing reaction $O_y$ in N.
> **Hint**
>
> $T = m_b(g - a)$ and $O_y = m_d g + T$
>
> **Work**
>
> $T = (30)(9.81 - 5.02) = 143.8\ \text{N}$, $O_y = (30)(9.81) + 143.8 = 438.1\ \text{N}$
>
> **Answer:** $T = 143.8$ N; $O_y = 438.1$ N

### RBDP4

A stepped spool of mass $m = 40\ \text{kg}$, centroidal radius of gyration $k_G = 0.248\ \text{m}$, outer radius $R = 0.45\ \text{m}$, and inner hub radius $r = 0.15\ \text{m}$ rests on a rough horizontal floor ($\mu_s = 0.35$, $g = 9.81\ \text{m/s}^2$). A horizontal cord wrapped around the bottom of the inner hub is pulled to the right with force $P = 110\ \text{N}$. The spool rolls without slipping.

> [!question]- Part 1. Compute the angular acceleration $\alpha$ (CW) in $\text{rad/s}^2$ and mass-center acceleration $a_G$ (right) in $\text{m/s}^2$.
> **Hint**
>
> $I_C = m k_G^2 + m R^2$, $\alpha = P(R - r)/I_C$, and $a_G = R\alpha$
>
> **Work**
>
> $I_G = (40)(0.248)^2 = 2.460\ \text{kg}\cdot\text{m}^2$, $I_C = 2.460 + (40)(0.45)^2 = 10.560\ \text{kg}\cdot\text{m}^2$, $\alpha = (110)(0.45 - 0.15) / 10.560 = 3.12\ \text{rad/s}^2$, $a_G = (0.45)(3.12) = 1.41\ \text{m/s}^2$
>
> **Answer:** $alpha = 3.125$ rad/s^2; $a_G = 1.406$ m/s^2

> [!question]- Part 2. Find the required static friction force $f$ (acting left) in N.
> **Hint**
>
> $\sum F_x = m a_G \implies f = P - m a_G$
>
> **Work**
>
> $f = 110 - (40)(1.41) = 53.8\ \text{N}$ (less than $f_{\max} = 137.3\ \text{N}$, confirming pure rolling)
>
> **Answer:** $f = 53.75$ N

### RBDP5

(a) A drive shaft transmits a steady torque of $T = 160\ \text{N}\cdot\text{m}$ at $1650\ \text{rpm}$ ($1\ \text{hp} = 0.746\ \text{kW}$). (b) Separately, a punching-press flywheel with $I = 280\ \text{kg}\cdot\text{m}^2$ slows from $300\ \text{rpm}$ to $260\ \text{rpm}$ during a single punching stroke.

> [!question]- Part 1. For part (a), find the transmitted shaft power in kW and in hp.
> **Hint**
>
> $\omega = 2\pi N / 60$, $P = T\omega / 1000$ kW, and $P_{\text{hp}} = P_{\text{kW}} / 0.746$
>
> **Work**
>
> $\omega = 2\pi(1650)/60 = 172.79\ \text{rad/s}$, $P = (160)(172.79)/1000 = 27.65\ \text{kW}$, $P_{\text{hp}} = 27.65 / 0.746 = 37.06\ \text{hp}$
>
> **Answer:** $P (kW) = 27.65$ kW; $P (hp) = 37.06$ hp

> [!question]- Part 2. For part (b), compute the kinetic energy released $\Delta E$ in kJ and the coefficient of fluctuation of speed $C_s$.
> **Hint**
>
> $\Delta E = \frac{1}{2}I(\omega_1^2 - \omega_2^2)$ and $C_s = (N_1 - N_2) / N_{\text{avg}}$
>
> **Work**
>
> $\omega_1 = 31.42\ \text{rad/s}$, $\omega_2 = 27.23\ \text{rad/s}$, $\Delta E = 0.5(280)(31.42^2 - 27.23^2)/1000 = 34.39\ \text{kJ}$, $C_s = (300 - 260) / [0.5(300 + 260)] = 0.1429$
>
> **Answer:** $Delta E = 34.39$ kJ; $C_s = 0.1429$

### RBDP6

A uniform solid disk $A$ ($m_A = 24\ \text{kg}$) rolls without slipping on a horizontal floor. A light inextensible cord attached to its axle runs horizontally over a uniform solid-disk pulley $B$ ($m_B = 12\ \text{kg}$) to a hanging block $C$ ($m_C = 22\ \text{kg}$). Starting from rest, block $C$ drops $h = 2.00\ \text{m}$ ($g = 9.81\ \text{m/s}^2$, frictionless bearings).

> [!question]- Part 1. Find the speed $v$ of block $C$ after dropping $2.00\ \text{m}$ in m/s.
> **Hint**
>
> Total kinetic energy is $T_2 = \frac{1}{2}(1.5 m_A + 0.5 m_B + m_C)v^2 = m_C g h$
>
> **Work**
>
> $m_{\text{eff}} = 1.5(24) + 0.5(12) + 22 = 64.0\ \text{kg}$, $U = (22)(9.81)(2.00) = 431.64\ \text{J}$, $v = \sqrt{2(431.64)/64.0} = 3.67\ \text{m/s}$
>
> **Answer:** $v = 3.673$ m/s

> [!question]- Part 2. Compute the total kinetic energy $T_A$ (translational plus rotational) of the rolling disk $A$ at that instant in J.
> **Hint**
>
> For a rolling solid disk, $T_A = \frac{1}{2}m_A v^2 + \frac{1}{2}(\frac{1}{2}m_A R_A^2)(v/R_A)^2 = \frac{3}{4}m_A v^2$
>
> **Work**
>
> $T_A = 0.75(24)(3.67)^2 = 242.8\ \text{J}$
>
> **Answer:** $T_A = 242.8$ J

### RBDP7

A flywheel disk $A$ ($I_A = 0.75\ \text{kg}\cdot\text{m}^2$) spinning at $1400\ \text{rpm}$ is lowered onto a coaxial stationary disk $B$ ($I_B = 0.65\ \text{kg}\cdot\text{m}^2$) on a frictionless vertical shaft. While slipping, the clutch faces transmit a constant friction torque $M_f = 26\ \text{N}\cdot\text{m}$.

> [!question]- Part 1. Determine the common final angular speed $\omega_f$ in rad/s.
> **Hint**
>
> Conserve angular momentum: $I_A\omega_{A1} = (I_A + I_B)\omega_f$
>
> **Work**
>
> $\omega_{A1} = 2\pi(1400)/60 = 146.61\ \text{rad/s}$, $\omega_f = (0.75)(146.61) / (0.75 + 0.65) = 78.54\ \text{rad/s}$
>
> **Answer:** $omega_f = 78.54$ rad/s

> [!question]- Part 2. Find the slipping duration $t$ until lockup in s.
> **Hint**
>
> Apply angular impulse to disk $B$: $M_f t = I_B\omega_f$
>
> **Work**
>
> $t = (0.65)(78.54) / 26 = 1.96\ \text{s}$
>
> **Answer:** $t = 1.963$ s

> [!question]- Part 3. Compute the kinetic energy lost to friction heat $\Delta T_{\text{loss}}$ in kJ.
> **Hint**
>
> $\Delta T_{\text{loss}} = \frac{1}{2}I_A\omega_{A1}^2 - \frac{1}{2}(I_A + I_B)\omega_f^2$
>
> **Work**
>
> $T_1 = 8,060.2\ \text{J}$, $T_2 = 4,318.0\ \text{J}$, $\Delta T_{\text{loss}} = (8,060.2 - 4,318.0)/1000 = 3.74\ \text{kJ}$
>
> **Answer:** $Delta T_loss = 3.742$ kJ

### RBDP8

A marine steam turbine rotor of mass $m = 2000\ \text{kg}$ and axial radius of gyration $k_s = 0.30\ \text{m}$ spins at $2400\ \text{rpm}$ with its angular momentum vector $\mathbf{H}_s$ directed forward toward the bow ($+x$). The ship executes a steady level turn to port ($\boldsymbol{\Omega}_p$ vertically upward along $+z$) at $v = 12\ \text{m/s}$ on a turn radius $R = 600\ \text{m}$. Aft bearing $A$ and forward bearing $B$ are spaced $d = 2.00\ \text{m}$ apart symmetrically about $G$ ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Determine the magnitude of the gyroscopic moment $M_G$ on the rotor in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> $I_s = m k_s^2$, $\omega_s = 2\pi N_s / 60$, $\Omega_p = v/R$, and $M_G = I_s\omega_s\Omega_p$
>
> **Work**
>
> $I_s = (2000)(0.30)^2 = 180.0\ \text{kg}\cdot\text{m}^2$, $\omega_s = 251.33\ \text{rad/s}$, $\Omega_p = 12/600 = 0.0200\ \text{rad/s}$, $M_G = (180.0)(251.33)(0.0200)/1000 = 0.90\ \text{kN}\cdot\text{m}$
>
> **Answer:** $M_G = 0.9048$ kN*m

> [!question]- Part 2. Find the total upward vertical bearing reactions $A_z$ (aft) and $B_z$ (forward) on the rotor in kN.
> **Hint**
>
> $F_g = M_G / d$; for $\mathbf{M}_G = +M_G\mathbf{j}$ pitching bow down, $A_z = W/2 + F_g$ and $B_z = W/2 - F_g$
>
> **Work**
>
> $F_g = (0.90\times 10^3)/2.00 = 452.4\ \text{N}$, $W/2 = 9,810.0\ \text{N}$, $A_z = 10.26\ \text{kN}$, $B_z = 9.36\ \text{kN}$
>
> **Answer:** $A_z = 10.26$ kN; $B_z = 9.358$ kN


## Terms

> [!question]- RBDT1. Rigid body (planar motion)
> An assembly of particles whose mutual distances stay constant under all loads, with every particle moving in a path parallel to a single fixed reference plane.

> [!question]- RBDT2. Curvilinear translation
> Planar translation where all particles trace congruent curved paths while every line fixed in the body stays parallel to its original orientation ($\omega = 0$, $\alpha = 0$).

> [!question]- RBDT3. Instantaneous Center of Zero Velocity (IC)
> The unique point on a body (or its rigid extension) with zero instantaneous linear velocity ($\mathbf{v}_{\text{IC}} = \mathbf{0}$), about which the entire body's velocity field acts like pure rotation ($v_P = \omega r_{P/\text{IC}}$).

> [!question]- RBDT4. Coriolis acceleration
> The transverse acceleration term $2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$ arising when a body moves with relative velocity $\mathbf{v}_{\text{rel}}$ inside a reference frame rotating at angular velocity $\boldsymbol{\Omega}$.

> [!question]- RBDT5. Kinetic Diagram (KD)
> A diagram paired with the Free-Body Diagram showing the effective inertial force vector $m\mathbf{a}_G$ at the mass center $G$ and the effective couple $I_G\alpha$, enabling moment summation about any point $P$ via $\sum M_P = \sum (M_k)_P$.

> [!question]- RBDT6. Center of percussion
> The point along line $OG$ at distance $q = I_O / (m r_G)$ from fixed pivot $O$ where a transverse applied force or impact produces zero tangential shear reaction ($O_t = 0$) at the pivot.

> [!question]- RBDT7. Rolling without slipping (pure rolling)
> Rolling motion where static friction holds the contact point $C$ momentarily stationary relative to the surface, enforcing $a_G = R\alpha$ with unknown static friction $|f| \le \mu_s N$.

> [!question]- RBDT8. Coefficient of fluctuation of speed ($C_s$)
> The dimensionless ratio $C_s = (\omega_{\max} - \omega_{\min}) / \omega_{\text{avg}}$ measuring a flywheel's allowable fractional speed swing about its mean speed during a machine cycle.

> [!question]- RBDT9. Eccentric impact
> A collision in which the line of impact does not pass through the mass centers of both colliding bodies, governed by conservation of angular momentum about a fixed pivot (if pinned) and contact-point restitution $e$.

> [!question]- RBDT10. Static balance vs. dynamic balance
> Static balance requires only that the mass center $G$ lie on the spin axis ($x_G = y_G = 0$). Dynamic balance requires both $G$ on the spin axis and zero products of inertia ($I_{xz} = I_{yz} = 0$) so rotating bearing couples vanish.


## Theory check

> [!question]- RBDC1. On a wheel rolling without slipping at constant $\omega$, the bottom contact point $C$ is the IC ($\mathbf{v}_C = \mathbf{0}$). Is its acceleration $\mathbf{a}_C$ also zero?
> No. The IC applies to velocity only. From $\mathbf{a}_C = \mathbf{a}_G + \boldsymbol{\alpha}\times\mathbf{r}_{C/G} - \omega^2\mathbf{r}_{C/G}$, the contact point has an upward centripetal acceleration $a_C = R\omega^2$ directed toward the wheel center $G$.

> [!question]- RBDC2. In a pure-rolling race down an incline from rest, how do a solid sphere, solid cylinder, hollow spherical shell, and thin hoop rank, and do mass or radius matter?
> Mass and radius cancel completely; only the shape factor $c = k_G^2/r^2$ decides the winner (smallest $c$ wins): solid sphere ($c = 2/5$) beats solid cylinder ($1/2$), which beats hollow spherical shell ($2/3$), which beats thin hoop ($1$).

> [!question]- RBDC3. Why must you never assume $f = \mu_s N$ on a rolling wheel at the start, and what is the three-step rolling protocol?
> In pure rolling, static friction $f$ is an unknown reaction usually smaller than $\mu_s N$. Step 1: assume $a_G = R\alpha$ and solve for $f$ and $N$. Step 2: check $|f| \le \mu_s N$. Step 3: if violated, drop $a_G = R\alpha$, set $f = \mu_k N$, and re-solve.

> [!question]- RBDC4. Does static friction do work on a wheel rolling without slipping on a stationary surface?
> No, static rolling friction does zero work ($U_f = 0$) because the material point in contact with the ground has zero instantaneous velocity ($\mathbf{v}_C = \mathbf{0}$). Mechanical energy is conserved unless slipping or external braking occurs.

> [!question]- RBDC5. When two coaxial disks lock together via an internal friction clutch on a frictionless shaft, what is conserved and what happens to kinetic energy?
> Total angular momentum is strictly conserved ($I_A\omega_{A1} + I_B\omega_{B1} = (I_A + I_B)\omega_f$) because clutch friction is internal. Kinetic energy is not conserved; the lost energy dissipates as heat across the slipping clutch faces.

> [!question]- RBDC6. When a projectile strikes a hanging rod pivoted at top pin $O$, why is linear momentum not conserved while angular momentum about $O$ is conserved?
> During impact, the fixed pin exerts an unknown external impulsive reaction $\int O_x\,dt$ that changes linear momentum. Because that impulse passes directly through $O$, its moment arm about $O$ is zero, so angular momentum $H_O$ stays conserved.

> [!question]- RBDC7. If a disk spins at constant speed $\omega_s$ about a horizontal arm that rotates at constant rate $\Omega$ about a vertical axis, is its angular acceleration $\boldsymbol{\alpha}$ zero?
> No. Even though both magnitudes are constant, the spin axis changes direction in space, producing $\boldsymbol{\alpha} = \boldsymbol{\Omega} \times \boldsymbol{\omega}_s \ne \mathbf{0}$ (magnitude $\Omega\omega_s$ when perpendicular).

> [!question]- RBDC8. How does the gyroscopic reaction couple exerted by a precessing rotor on its bearings or hull relate to $\mathbf{M}_G = \boldsymbol{\Omega}_p \times \mathbf{H}_s$?
> $\mathbf{M}_G = \boldsymbol{\Omega}_p \times \mathbf{H}_s$ is the moment the bearings must exert on the rotor to maintain precession. By Newton's Third Law, the gyroscopic reaction couple exerted by the rotor on the bearings or hull is $-\mathbf{M}_G$, opposite in direction.
