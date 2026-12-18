---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Particle Kinetics - Work, Energy, Power, and Conservation"
subtopic:
  - Work of a force in curvilinear motion
  - Principle of work and energy for particles and systems
  - Power and mechanical efficiency
  - Conservative forces and potential energy functions
  - Coupled energy conservation and n-t kinetics
concepts:
  - curvilinear line integral of work
  - pre-stretched elastic spring work
  - system work-energy and pulley cord-constraint velocity ratios
  - internal cord-tension work cancellation
  - average vs instantaneous power and cascaded efficiency
  - gradient of potential energy and curl test for conservative fields
  - multi-stage energy balance with non-conservative friction
  - vertical circular loop minimum height and spherical dome separation
  - curved guide rod collar with attached spring
sources:
  - "DAY 20 - MECHANICS 2 (DYNAMICS, IMPULSE AND MOMENTUM) | LECTURE PROBLEMS (Q32)"
  - "DAY 20 - MECHANICS 2 (DYNAMICS, IMPULSE AND MOMENTUM) | TAKE HOME PROBLEMS (Q5, Q17, Q18, Q55, Q56, Q77, Q93, Q94)"
  - "AERC Day 24.pdf (Section I Work, Power & Energy, Work #1 and Work #3)"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences (Ch. 13, pp. 368-373)"
  - "Hibbeler, Engineering Mechanics: Dynamics (Ch. 14, Sec. 14.1-14.6)"
  - "Meriam & Kraige, Engineering Mechanics: Dynamics (Sec. 3/6-3/7)"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - mesl
  - dynamics-of-rigid-bodies
  - particle-kinetics
  - work-energy
  - power-efficiency
  - conservation-of-energy
needs:
  - "[[Kinematics of particles]]"
  - "[[Work, Energy, Power, and Linear Momentum]]"
---

# Particle Kinetics - Work, Energy, Power, and Conservation

> [!abstract] What this reading pack covers
> This pack develops the engineering dynamics formulation of work, kinetic energy, power, efficiency, and mechanical energy conservation for particles and connected particle systems moving along curved and constrained paths. It builds on the kinematic coordinates and pulley constraints in [[Kinematics of particles]] and extends the introductory one-dimensional treatment in [[Work, Energy, Power, and Linear Momentum]] to 3D line integrals, pre-stretched springs, multi-body pulley systems, cascaded drivetrain efficiency, conservative force fields, and coupled energy plus normal-tangential ($n$-$t$) kinetics. It prepares the energy framework used alongside impulse-momentum in [[Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution)]].

> [!note] Engineering dynamics vs. physics notation
> [[Work, Energy, Power, and Linear Momentum]] writes $W$ for work and $K$ for kinetic energy. Engineering dynamics texts (Hibbeler, Meriam & Kraige) reserve $W$ for **weight** ($W = mg$), so they write **$U_{1\to 2}$** for work and **$T$** for kinetic energy. This pack uses $U_{1\to 2}$, $T$, and $V$ throughout so weight $W$ never collides with work. This matches the convention in [[Kinetics, work-energy & momentum]].

---

## 1. Work of a force in curvilinear and 3D motion

Newton's second law ($\sum \mathbf{F} = m\mathbf{a}$) links forces to instantaneous acceleration. When a problem asks for the speed of a particle after it moves from one position to another along a ramp, a chute, or a curved guide rod, finding acceleration as a function of time adds extra steps that are unnecessary. Instead, we track how much each force pushes or resists the particle along its actual path.

A force $\mathbf{F}$ does work only when its point of application moves with a component along the line of action of $\mathbf{F}$. Along an infinitesimal path displacement $d\mathbf{r}$, the differential work $dU$ is the dot product of $\mathbf{F}$ and $d\mathbf{r}$ *(Hibbeler Sec. 14.1; Meriam & Kraige Sec. 3/6)*:

$$dU = \mathbf{F}\cdot d\mathbf{r} = F\,ds\cos\theta$$

Here $ds = |d\mathbf{r}|$ is the differential arc length along the path and $\theta$ is the angle between $\mathbf{F}$ and the tangent displacement $d\mathbf{r}$. Only the tangential component $F\cos\theta$ changes the speed of the particle. The perpendicular component $F\sin\theta$ bends the trajectory without adding or removing kinetic energy, so it does **zero work**.

> [!info] Work of a Force Along a Path ($U_{1\to 2}$)
> The **work** done by a force $\mathbf{F}$ as a particle moves along a path from position $\mathbf{r}_1$ to position $\mathbf{r}_2$ is the scalar line integral of $\mathbf{F}\cdot d\mathbf{r}$:
>
> $$U_{1\to 2} = \int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}\cdot d\mathbf{r} = \int_{x_1}^{x_2} F_x\,dx + \int_{y_1}^{y_2} F_y\,dy + \int_{z_1}^{z_2} F_z\,dz = \int_{s_1}^{s_2} F\cos\theta\,ds$$
>
> Units: $1\ \text{J} = 1\ \text{N}\cdot\text{m}$ (SI); $\text{ft}\cdot\text{lb}_f$ (English); conversion $1\ \text{ft}\cdot\text{lb}_f = 1.3558\ \text{J}$.
>
> *(Hibbeler Sec. 14.1; Capote & Mandawe p. 368; DAY 20 Takehome Q17)*

> [!tip] Quick fact
> One joule ($1\ \text{J}$) is the work done by a $1\ \text{N}$ force acting through a displacement of $1\ \text{m}$ in the direction of the force *(DAY 20 Takehome Q17)*. Although work and torque share the dimensions of force times length ($\text{N}\cdot\text{m}$), work is a **scalar** (dot product) written in joules, whereas moment is a **vector** (cross product) written in $\text{N}\cdot\text{m}$.

### 1.1 Standard closed-form work expressions

Integrating $\mathbf{F}\cdot d\mathbf{r}$ once for the four mechanical forces that appear in nearly every dynamics problem produces four closed forms you can apply directly without re-integrating:

| Force type | Closed-form work $U_{1\to 2}$ | Sign rule and physical meaning |
|---|---|---|
| Constant force $\mathbf{F}_c$ along straight or curved displacement $\Delta \mathbf{r}$ | $U_c = \mathbf{F}_c\cdot(\mathbf{r}_2 - \mathbf{r}_1) = F_c \Delta s \cos\theta$ | Positive when the projection assists the net displacement |
| Weight $\mathbf{W} = -mg\,\mathbf{j}$ over vertical change $\Delta y = y_2 - y_1$ | $U_W = -W(y_2 - y_1) = -mg\Delta y$ | Path-independent; positive moving down, negative moving up |
| Linear elastic spring ($F_s = ks$) from deformation $s_1$ to $s_2$ | $U_s = -\dfrac{1}{2}k(s_2^2 - s_1^2)$ | Negative when moving away from the unstretched length ($|s_2| > |s_1|$); positive when relaxing toward it |
| Kinetic dry friction ($F_f = \mu_k N$) along path length $s$ | $U_f = -\displaystyle\int_0^s \mu_k N\,ds$ ($= -\mu_k N s$ if $N$ is constant) | Always negative; depends on total path length $s$, never just endpoints |

Two points about springs and zero-work forces deserve close attention:

1. **Pre-stretched and pre-compressed springs:** In $U_s = -\frac{1}{2}k(s_2^2 - s_1^2)$, both $s_1$ and $s_2$ are measured from the **unstretched** (free) length $l_0$ of the spring ($s = l - l_0$), never from the starting position of the block. Because $F_s = ks$ increases linearly from $ks_1$ to $ks_2$, the area under the force-stretch graph is a **trapezoid**, not a triangle of base $(s_2 - s_1)$. Using $\frac{1}{2}k(s_2 - s_1)^2$ drops the rectangular base $ks_1(s_2 - s_1)$ and underestimates the work.
2. **Forces that do zero work:** Any force whose point of application has zero displacement (a fixed hinge or pin reaction) or whose line of action stays perpendicular to the velocity at every instant (normal force $N$ on a fixed smooth track, or centripetal tension in a fixed-radius circular orbit) contributes $U = 0$.

![[pkwe-01-curvilinear-work-and-spring.webp|480]]
*Left: curvilinear path showing $\mathbf{F}\cdot d\mathbf{r}$ where only $F\cos\theta$ does work and $F\sin\theta$ bends the path with zero work. Right: force-stretch diagram for a pre-stretched spring ($k = 400\ \text{N/m}$), contrasting the true trapezoid area $\frac{1}{2}k(s_2^2 - s_1^2) = 36\ \text{J}$ against the common trap $\frac{1}{2}k(s_2 - s_1)^2 = 18\ \text{J}$.*

> [!example] Worked Example 1. Work of an inclined constant force with English-to-SI conversion
> A constant force of $200\ \text{lb}_f$ acts on a block at an angle of $28^\circ$ with respect to the horizontal. The block is pushed $2\ \text{ft}$ horizontally. Compute the work done by this force in joules *(DAY 20 Takehome Q56; AERC Day 24 Work #1)*.
>
> **Basis:** Straight horizontal displacement $\Delta s = 2\ \text{ft}$; constant force $F = 200\ \text{lb}_f$ at $\theta = 28^\circ$; conversion $1\ \text{ft}\cdot\text{lb}_f = 1.35582\ \text{J}$.
>
> **Step 1. Compute work in $\text{ft}\cdot\text{lb}_f$.**
>
> $$U = F\,\Delta s\cos\theta = (200\ \text{lb}_f)(2\ \text{ft})\cos 28^\circ = 353.18\ \text{ft}\cdot\text{lb}_f$$
>
> **Step 2. Convert to joules.**
>
> $$U = (353.18\ \text{ft}\cdot\text{lb}_f)\left(1.35582\ \frac{\text{J}}{\text{ft}\cdot\text{lb}_f}\right) = 478.85\ \text{J}$$
>
> Note that the board problem options are rounded to two significant figures ($480\ \text{J}$). Checking the unit system immediately catches the trap of leaving the answer at $353\ \text{ft}\cdot\text{lb}_f$.
>
> > [!success] Answer
> > Work done $U = \mathbf{478.8\ \text{J}}$ (nearest board choice: $\mathbf{480\ \text{J}}$).

> [!example] Worked Example 2. Variable 2D force along a parabola plus a pre-stretched spring
> A collar moves along the smooth horizontal parabolic path $y = 0.25x^2$ (coordinates in meters) from $x_1 = 0\ \text{m}$ to $x_2 = 4\ \text{m}$ under the action of a variable force $\mathbf{F} = (12x\,\mathbf{i} + 6y\,\mathbf{j})\ \text{N}$. At the same time, an attached linear spring ($k = 400\ \text{N/m}$) stretches from an initial stretch of $s_1 = 0.15\ \text{m}$ to a final stretch of $s_2 = 0.45\ \text{m}$ (Figure 1, right). Find the total work done on the collar by $\mathbf{F}$ and the spring *(Hibbeler Sec. 14.1 style)*.
>
> **Basis:** $U_{1\to 2} = \int F_x\,dx + \int F_y\,dy$ for $\mathbf{F}$; $U_s = -\frac{1}{2}k(s_2^2 - s_1^2)$ for the spring.
>
> **Step 1. Find the endpoint $y$-coordinates along $y = 0.25x^2$.**
>
> $$y_1 = 0.25(0)^2 = 0\ \text{m}, \qquad y_2 = 0.25(4\ \text{m})^2 = 4\ \text{m}$$
>
> **Step 2. Integrate the variable force $\mathbf{F}$.**
>
> Because $F_x$ depends only on $x$ and $F_y$ depends only on $y$, the two integrals evaluate directly:
>
> $$U_F = \int_{0}^{4} 12x\,dx + \int_{0}^{4} 6y\,dy = \left[6x^2\right]_{0}^{4} + \left[3y^2\right]_{0}^{4}$$
>
> $$U_F = 6(16\ \text{m}^2) + 3(16\ \text{m}^2) = 96.00\ \text{J} + 48.00\ \text{J} = 144.00\ \text{J}$$
>
> **Step 3. Compute the work of the pre-stretched spring.**
>
> $$U_s = -\frac{1}{2}k(s_2^2 - s_1^2) = -\frac{1}{2}(400\ \text{N/m})\left[(0.45\ \text{m})^2 - (0.15\ \text{m})^2\right]$$
>
> $$U_s = -(200\ \text{N/m})(0.2025\ \text{m}^2 - 0.0225\ \text{m}^2) = -(200)(0.1800)\ \text{J} = -36.00\ \text{J}$$
>
> **Step 4. Sum the work contributions.**
>
> $$\sum U_{1\to 2} = U_F + U_s = 144.00\ \text{J} - 36.00\ \text{J} = 108.00\ \text{J}$$
>
> > [!success] Answer
> > Total work done on the collar $\sum U_{1\to 2} = \mathbf{108.0\ \text{J}}$.

---

## 2. Principle of work and energy for a particle and systems of particles

To see how total work translates into a change in speed along any curved path, start from the tangential equation of motion in $n$-$t$ coordinates from [[Kinematics of particles]]:

$$\sum F_t = m a_t = m v \frac{dv}{ds}$$

Multiplying both sides by $ds$ and integrating from State 1 ($s_1, v_1$) to State 2 ($s_2, v_2$) eliminates both acceleration and time:

$$\int_{s_1}^{s_2} \sum F_t\,ds = \int_{v_1}^{v_2} m v\,dv = \frac{1}{2}mv_2^2 - \frac{1}{2}mv_1^2$$

The left side is the net work $\sum U_{1\to 2}$ done by all forces acting on the particle. The quantity $T = \frac{1}{2}mv^2$ is the **translational kinetic energy**, a nonnegative scalar that depends only on speed, never on the direction of motion *(Hibbeler Sec. 14.2; Meriam & Kraige Sec. 3/6)*.

> [!info] Principle of Work and Energy
> For a single particle moving from State 1 to State 2, the initial kinetic energy plus the algebraic sum of the work done by all forces equals the final kinetic energy:
>
> $$T_1 + \sum U_{1\to 2} = T_2, \qquad T = \frac{1}{2}mv^2 = \frac{Wv^2}{2g}$$
>
> For a **system of $n$ connected particles** (such as blocks linked by inextensible cords and frictionless pulleys), summing the equation over all particles gives:
>
> $$\sum T_1 + \sum U_{1\to 2} = \sum T_2$$
>
> *(Hibbeler Sec. 14.2 to 14.3; Capote & Mandawe pp. 368 to 369)*

> [!tip] Quick fact
> Differentiating kinetic energy $T = \frac{1}{2}mv^2$ with respect to velocity yields linear momentum: $\dfrac{dT}{dv} = mv = p$ *(DAY 20 Takehome Q5)*. Differentiating $T$ with respect to time yields instantaneous net power: $\dfrac{dT}{dt} = mv\dfrac{dv}{dt} = F_t v = P$ *(DAY 20 Takehome Q18)*.

### 2.1 Why internal cord tensions cancel in pulley systems

In a system of blocks connected by an inextensible cord over massless, frictionless pulleys, the cord tension $T_{\text{cord}}$ is an **internal force** when you draw the system boundary around all moving blocks together. Suppose a movable pulley gives Block A twice the displacement of Block B ($s_A + 2s_B = L$, so $\Delta s_A = -2\Delta s_B$ and $v_A = 2v_B$). The cord pulls Block A forward with tension $T_{\text{cord}}$ over distance $\Delta s_A$, doing work $+T_{\text{cord}}\Delta s_A$. On Block B, two vertical strands pull upward with total force $2T_{\text{cord}}$ while Block B moves downward by $\Delta s_B$, doing work $-2T_{\text{cord}}\Delta s_B$. Adding them gives:

$$U_{\text{cord}} = +T_{\text{cord}}\Delta s_A - 2T_{\text{cord}}\Delta s_B = T_{\text{cord}}(2\Delta s_B) - 2T_{\text{cord}}\Delta s_B = 0$$

Because the internal cord work cancels, you never need to solve for cord tension when only speeds or displacements are requested. You only need the kinematic displacement and velocity ratios from the cord-length constraint in [[Kinematics of particles]].

![[pkwe-02-pulley-system-work-energy.webp|480]]
*Two-block pulley system from Worked Example 4. The kinematic cord constraint $s_A + 2s_B = L$ links displacements ($\Delta s_A = 2\Delta s_B$) and speeds ($v_A = 2v_B$). As a result, the work of the internal cord tension $T$ cancels across the system.*

> [!example] Worked Example 3. Average resisting force of a wood block on a nail
> A lead hammer weighs $45\ \text{N}$. In one swing of the hammer, a nail is driven $1.5\ \text{cm}$ into a wood block. The velocity of the hammer head at impact is $4.5\ \text{m/s}$. Determine the average resistance of the wood block *(DAY 20 Lecture Q32)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; $d = 1.5\ \text{cm} = 0.015\ \text{m}$; final velocity $v_2 = 0$.
>
> **Step 1. Compute mass and initial kinetic energy of the hammer.**
>
> $$m = \frac{W}{g} = \frac{45\ \text{N}}{9.81\ \text{m/s}^2} = 4.587\ \text{kg}$$
>
> $$T_1 = \frac{1}{2}mv_1^2 = \frac{1}{2}(4.587\ \text{kg})(4.5\ \text{m/s})^2 = 46.445\ \text{J}$$
>
> **Step 2. Apply work-energy for a horizontal strike (neglecting gravity over $d$).**
>
> $$T_1 - R_{\text{avg}} d = T_2 = 0$$
>
> $$R_{\text{avg}} = \frac{T_1}{d} = \frac{46.445\ \text{J}}{0.015\ \text{m}} = 3{,}096.3\ \text{N} \approx 3{,}100\ \text{N}$$
>
> **Step 3. Check the vertical-strike correction (including hammer weight $W$).**
>
> If the nail is driven vertically downward, the hammer weight does positive work $+W d = (45\ \text{N})(0.015\ \text{m}) = 0.675\ \text{J}$ during penetration:
>
> $$R_{\text{avg,vert}} = \frac{T_1}{d} + W = 3{,}096.3\ \text{N} + 45\ \text{N} = 3{,}141.3\ \text{N}$$
>
> In standard ME board problems of this form, the choice **$3{,}100\ \text{N}$** (horizontal strike or $W \ll R_{\text{avg}}$) is the keyed answer because $W$ is less than $1.5\%$ of $R_{\text{avg}}$.
>
> > [!success] Answer
> > Average wood resistance $R_{\text{avg}} = \mathbf{3{,}096\ \text{N}}$ (nearest board choice: $\mathbf{3{,}100\ \text{N}}$; or $3{,}141\ \text{N}$ if vertical drop work $Wd$ is included).

> [!example] Worked Example 4. Coupled two-block pulley system with friction
> Block A ($m_A = 40\ \text{kg}$) rests on a rough $30^\circ$ incline ($\mu_k = 0.20$) and is connected by an inextensible cord over a fixed pulley and a 2-to-1 movable pulley to hanging Block B ($m_B = 80\ \text{kg}$), as shown in Figure 2. The system is released from rest. Determine the speed of Block B and Block A after Block B has descended $\Delta s_B = 1.5\ \text{m}$ *(Hibbeler Sec. 14.3 style)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; massless frictionless pulleys; cord length constraint $s_A + 2s_B = L$.
>
> **Step 1. Relate displacements and speeds from the cord constraint.**
>
> As Block B descends by $\Delta s_B = 1.5\ \text{m}$, two vertical cord segments lengthen by $1.5\ \text{m}$ each, pulling Block A up the incline by:
>
> $$\Delta s_A = 2\Delta s_B = 2(1.5\ \text{m}) = 3.0\ \text{m}, \qquad v_A = 2v_B$$
>
> **Step 2. Compute normal force and kinetic friction on Block A.**
>
> $$N_A = m_A g \cos 30^\circ = (40\ \text{kg})(9.81\ \text{m/s}^2)(0.86603) = 339.83\ \text{N}$$
>
> $$F_{f,A} = \mu_k N_A = (0.20)(339.83\ \text{N}) = 67.97\ \text{N}$$
>
> **Step 3. Compute the work of all external forces on the system (internal tension cancels).**
>
> $$U_{W,B} = +m_B g \Delta s_B = +(80\ \text{kg})(9.81\ \text{m/s}^2)(1.5\ \text{m}) = +1{,}177.20\ \text{J}$$
>
> $$U_{W,A} = -m_A g (\Delta s_A \sin 30^\circ) = -(40\ \text{kg})(9.81\ \text{m/s}^2)(3.0\ \text{m})(0.50) = -588.60\ \text{J}$$
>
> $$U_{f,A} = -F_{f,A}\Delta s_A = -(67.97\ \text{N})(3.0\ \text{m}) = -203.90\ \text{J}$$
>
> $$\sum U_{1\to 2} = 1{,}177.20 - 588.60 - 203.90 = 384.70\ \text{J}$$
>
> **Step 4. Apply the system work-energy equation to find $v_B$ and $v_A$.**
>
> $$\sum T_1 + \sum U_{1\to 2} = \sum T_2$$
>
> $$0 + 384.70\ \text{J} = \frac{1}{2}m_A v_A^2 + \frac{1}{2}m_B v_B^2 = \frac{1}{2}m_A(2v_B)^2 + \frac{1}{2}m_B v_B^2 = \frac{1}{2}(4m_A + m_B)v_B^2$$
>
> $$384.70\ \text{J} = \frac{1}{2}\left[4(40\ \text{kg}) + 80\ \text{kg}\right]v_B^2 = \frac{1}{2}(240\ \text{kg})v_B^2 = (120\ \text{kg})v_B^2$$
>
> $$v_B = \sqrt{\frac{384.70\ \text{J}}{120\ \text{kg}}} = 1.791\ \text{m/s}, \qquad v_A = 2v_B = 3.581\ \text{m/s}$$
>
> > [!success] Answer
> > Speed of Block B: $v_B = \mathbf{1.79\ \text{m/s}}$ downward; speed of Block A: $v_A = \mathbf{3.58\ \text{m/s}}$ up the incline.

---

## 3. Power and mechanical efficiency

Work tells you how much energy was transferred; **power** tells you how fast that transfer occurred. Two hoist motors can lift the same crate $25\ \text{m}$ and do the exact same work, yet the motor that completes the lift in half the time must deliver twice the power.

> [!info] Power ($P$) and Mechanical Efficiency ($\eta$)
> **Instantaneous power** is the time rate of doing work:
>
> $$P = \frac{dU}{dt} = \mathbf{F}\cdot\frac{d\mathbf{r}}{dt} = \mathbf{F}\cdot\mathbf{v} = F v \cos\theta$$
>
> **Average power** over a finite time interval $\Delta t$ is $P_{\text{avg}} = \dfrac{U_{1\to 2}}{\Delta t} = \dfrac{\Delta T}{\Delta t}$ (when only kinetic energy changes).
>
> **Mechanical efficiency** is the ratio of useful power (or work) output to power (or energy) input:
>
> $$\eta = \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{U_{\text{out}}}{U_{\text{in}}} \le 1$$
>
> Units: $1\ \text{W} = 1\ \text{J/s} = 1\ \text{N}\cdot\text{m/s}$; $1\ \text{mechanical hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s} = 745.7\ \text{W}$; $1\ \text{metric hp} = 735.5\ \text{W}$.
>
> *(Hibbeler Sec. 14.4; AERC Day 24 p. 1; Capote & Mandawe p. 369)*

### 3.1 Tractive effort and cascaded efficiency

Three engineering distinctions separate real machine sizing from textbook exercises:

1. **Constant speed vs. accelerating load:** When a hoist or vehicle climbs an incline at constant speed, the cable tension or tractive force only balances weight parallel to the grade plus friction and drag ($F = mg\sin\theta + F_f + F_{\text{drag}}$). If the load is also accelerating at $a_t$ at that instant, Newton's second law adds an inertia term: $F = mg\sin\theta + F_f + F_{\text{drag}} + m a_t$, and instantaneous output power is $P_{\text{out}} = F v$.
2. **Series (cascaded) efficiency:** When power flows through multiple stages in series (an electric motor of efficiency $\eta_m$ driving a gear reducer of efficiency $\eta_g$ driving a hoist drum of efficiency $\eta_d$), the losses compound multiplicatively:
   $$\eta_{\text{overall}} = \eta_m \eta_g \eta_d, \qquad P_{\text{in}} = \frac{P_{\text{out}}}{\eta_{\text{overall}}}$$
   Never average efficiencies or add losses linearly before dividing.
3. **Direction of efficiency division:** Because real machines always lose energy to friction and heat, $P_{\text{in}}$ is always **larger** than $P_{\text{out}}$. Divide by $\eta$ to find required motor input ($P_{\text{in}} = P_{\text{out}}/\eta$); multiply by $\eta$ to find delivered shaft or hoist output ($P_{\text{out}} = \eta P_{\text{in}}$).

![[pkwe-03-hoist-power-efficiency-chain.webp|480]]
*Left: free-body diagram of the inclined mine hoist skip in Worked Example 6. Right: cascaded power flow from electrical input ($31.36\ \text{kW}$) through the motor ($\eta_m = 0.85$) and gearbox ($\eta_g = 0.88$) to useful hoist output ($23.46\ \text{kW}$).*

> [!example] Worked Example 5. Average power of a rocket decelerating in a vacuum
> A rocket is moving through a vacuum. It changes its velocity from $9{,}020\ \text{ft/s}$ to $5{,}100\ \text{ft/s}$ in $48\ \text{s}$. How much average power in horsepower is required to accomplish this if the rocket's mass is $13{,}000\ \text{slugs}$ *(DAY 20 Takehome Q55)*?
>
> **Basis:** Vacuum (no drag or gravity work); $1\ \text{hp} = 550\ \text{ft}\cdot\text{lb}_f/\text{s}$; $1\ \text{slug}\cdot\text{ft}^2/\text{s}^2 = 1\ \text{ft}\cdot\text{lb}_f$.
>
> **Step 1. Compute the magnitude of the kinetic energy change.**
>
> $$|\Delta T| = \frac{1}{2}m\left(v_1^2 - v_2^2\right) = \frac{1}{2}(13{,}000\ \text{slugs})\left[(9{,}020\ \text{ft/s})^2 - (5{,}100\ \text{ft/s})^2\right]$$
>
> $$|\Delta T| = (6{,}500)\left(8.13604 \times 10^7 - 2.60100 \times 10^7\right)\ \text{ft}\cdot\text{lb}_f = 3.59778 \times 10^{11}\ \text{ft}\cdot\text{lb}_f$$
>
> **Step 2. Divide by time and convert to horsepower.**
>
> $$P_{\text{avg}} = \frac{|\Delta T|}{\Delta t} = \frac{3.59778 \times 10^{11}\ \text{ft}\cdot\text{lb}_f}{48\ \text{s}} = 7.49537 \times 10^9\ \text{ft}\cdot\text{lb}_f/\text{s}$$
>
> $$P_{\text{avg}} = \frac{7.49537 \times 10^9\ \text{ft}\cdot\text{lb}_f/\text{s}}{550\ \text{ft}\cdot\text{lb}_f/(\text{s}\cdot\text{hp})} = 13.628 \times 10^6\ \text{hp}$$
>
> > [!success] Answer
> > Average power required $P_{\text{avg}} = \mathbf{13.6 \times 10^6\ \text{hp}}$.

> [!example] Worked Example 6. Mine hoist power, acceleration demand, and cascaded efficiency
> A mine hoist pulls a $1{,}800\ \text{kg}$ loaded skip up a $25^\circ$ incline with kinetic friction coefficient $\mu_k = 0.12$ (Figure 3). The drive chain consists of an electric motor ($\eta_m = 0.85$) coupled to a gear reducer ($\eta_g = 0.88$). Determine the required electrical input power (in kW and mechanical hp) when the skip moves at $v = 2.5\ \text{m/s}$ under two conditions: (a) constant speed and (b) accelerating up the incline at $a = 0.80\ \text{m/s}^2$ *(Hibbeler Sec. 14.4 style)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; $1\ \text{hp} = 745.7\ \text{W}$; $\eta_{\text{overall}} = \eta_m \eta_g$.
>
> **Step 1. Compute overall efficiency, incline weight component, and friction force.**
>
> $$\eta_{\text{overall}} = (0.85)(0.88) = 0.7480 \quad (74.8\%)$$
>
> $$W_\parallel = mg\sin 25^\circ = (1{,}800\ \text{kg})(9.81\ \text{m/s}^2)(0.42262) = 7{,}462.6\ \text{N}$$
>
> $$N = mg\cos 25^\circ = (1{,}800\ \text{kg})(9.81\ \text{m/s}^2)(0.90631) = 16{,}003.6\ \text{N}$$
>
> $$F_f = \mu_k N = (0.12)(16{,}003.6\ \text{N}) = 1{,}920.4\ \text{N}$$
>
> **Step 2. Solve Part (a): constant speed ($a = 0$).**
>
> $$F_{\text{cable},a} = W_\parallel + F_f = 7{,}462.6\ \text{N} + 1{,}920.4\ \text{N} = 9{,}383.0\ \text{N}$$
>
> $$P_{\text{out},a} = F_{\text{cable},a} v = (9{,}383.0\ \text{N})(2.5\ \text{m/s}) = 23{,}457.5\ \text{W} = 23.46\ \text{kW}$$
>
> $$P_{\text{in},a} = \frac{P_{\text{out},a}}{\eta_{\text{overall}}} = \frac{23.458\ \text{kW}}{0.7480} = 31.36\ \text{kW} = \frac{31{,}360\ \text{W}}{745.7\ \text{W/hp}} = 42.05\ \text{hp}$$
>
> **Step 3. Solve Part (b): accelerating at $a = 0.80\ \text{m/s}^2$ when $v = 2.5\ \text{m/s}$.**
>
> $$F_{\text{cable},b} = F_{\text{cable},a} + m a = 9{,}383.0\ \text{N} + (1{,}800\ \text{kg})(0.80\ \text{m/s}^2) = 10{,}823.0\ \text{N}$$
>
> $$P_{\text{out},b} = F_{\text{cable},b} v = (10{,}823.0\ \text{N})(2.5\ \text{m/s}) = 27.06\ \text{kW}$$
>
> $$P_{\text{in},b} = \frac{P_{\text{out},b}}{\eta_{\text{overall}}} = \frac{27.058\ \text{kW}}{0.7480} = 36.17\ \text{kW}$$
>
> > [!success] Answer
> > (a) Constant speed: $P_{\text{in}} = \mathbf{31.4\ \text{kW}}$ ($\mathbf{42.1\ \text{hp}}$); (b) Accelerating at $0.80\ \text{m/s}^2$: $P_{\text{in}} = \mathbf{36.2\ \text{kW}}$.

---

## 4. Conservative forces and energy conservation

Gravity and ideal elastic springs store work rather than dissipating it. If a crate slides down a curved ramp and is pushed back up to its starting height along a different smooth curve, the net work done by gravity around the closed loop is zero. Dry friction behaves in the opposite way: it opposes motion on both legs of the round trip and turns mechanical energy into heat along the entire path length.

Separating conservative forces into a scalar **potential energy function** $V(x,y,z)$ turns line integrals into endpoint subtraction *(Hibbeler Sec. 14.5; Meriam & Kraige Sec. 3/7)*.

> [!info] Conservative Force Field and Potential Energy ($V$)
> A force $\mathbf{F}(x,y,z)$ is **conservative** if its work depends only on the starting and ending positions (equivalently, $\oint \mathbf{F}\cdot d\mathbf{r} = 0$). Any conservative force is the negative gradient of a scalar potential function $V(x,y,z)$:
>
> $$\mathbf{F} = -\nabla V = -\left(\frac{\partial V}{\partial x}\mathbf{i} + \frac{\partial V}{\partial y}\mathbf{j} + \frac{\partial V}{\partial z}\mathbf{k}\right), \qquad U_{1\to 2}^{\text{cons}} = V_1 - V_2$$
>
> **Curl test (for a 2D/3D force field):** $\nabla \times \mathbf{F} = \mathbf{0}$, which in 2D reduces to $\dfrac{\partial F_x}{\partial y} = \dfrac{\partial F_y}{\partial x}$.
>
> **Standard mechanical potential energies:**
>
> $$V_g = mgy = Wy \quad (\text{above a chosen horizontal datum}), \qquad V_e = +\frac{1}{2}ks^2 \quad (\text{always nonnegative})$$
>
> *(Hibbeler Sec. 14.5; Meriam & Kraige Sec. 3/7)*

> [!tip] Quick fact
> Elastic potential energy $V_e = +\frac{1}{2}ks^2$ is **always positive or zero**, whether the spring is stretched ($s > 0$) or compressed ($s < 0$). Gravitational potential energy $V_g = mgy$ can be positive, zero, or negative depending on where you place the horizontal datum ($y = 0$). Shifting the datum adds the same constant to both $V_1$ and $V_2$, so it never changes the physical answer as long as you keep the same datum for both states.

### 4.1 Conservation of mechanical energy and multi-stage non-conservative paths

Splitting total work into conservative work ($V_1 - V_2$) and non-conservative work ($U_{1\to 2}^{\text{nc}}$, such as kinetic friction, drag, or external motor pulls) transforms $T_1 + \sum U_{1\to 2} = T_2$ into the general energy balance:

$$T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$$

When $U_{1\to 2}^{\text{nc}} = 0$, mechanical energy is conserved ($T_1 + V_1 = T_2 + V_2$). When friction acts over one or more segments of a multi-stage path, keep $U_{1\to 2}^{\text{nc}}$ on the left side with a **negative sign** for each pass across a rough zone. Never double-count gravity or spring work inside $U_{1\to 2}^{\text{nc}}$ once $V_g$ and $V_e$ are already included in $V_1$ and $V_2$.

![[pkwe-04-conservative-potential-energy-stages.webp|480]]
*Top: multi-stage track from Worked Example 8 (smooth chute, rough horizontal floor, and bumper spring). Bottom: stacked energy budget across all four states showing how cumulative friction loss reduces mechanical energy by $98.1\ \text{J}$ on each pass across the rough zone.*

> [!example] Worked Example 7. Testing a 2D force field for conservativeness and finding speed via $V(x,y)$
> A $2.0\ \text{kg}$ particle moves in the horizontal $xy$-plane under the force field $\mathbf{F} = (6xy - 2x)\mathbf{i} + (3x^2 + 4y)\mathbf{j}\ \text{N}$. At point $A(1,0)\ \text{m}$, its speed is $v_1 = 4.0\ \text{m/s}$. (a) Verify that $\mathbf{F}$ is conservative, (b) construct its potential energy function $V(x,y)$ with $V(0,0) = 0$, and (c) find its speed at point $B(3,2)\ \text{m}$ *(Hibbeler Sec. 14.5 style)*.
>
> **Basis:** 2D curl test $\partial F_x/\partial y = \partial F_y/\partial x$; $F_x = -\partial V/\partial x$, $F_y = -\partial V/\partial y$; $T_1 + V_1 = T_2 + V_2$.
>
> **Step 1. Apply the 2D curl test.**
>
> $$\frac{\partial F_x}{\partial y} = \frac{\partial}{\partial y}(6xy - 2x) = 6x, \qquad \frac{\partial F_y}{\partial x} = \frac{\partial}{\partial x}(3x^2 + 4y) = 6x$$
>
> Because the mixed partials are equal everywhere, $\mathbf{F}$ is conservative.
>
> **Step 2. Integrate to construct $V(x,y)$.**
>
> $$V(x,y) = -\int F_x\,dx = -\int (6xy - 2x)\,dx = -3x^2y + x^2 + g(y)$$
>
> Differentiate with respect to $y$ and match $-F_y$:
>
> $$\frac{\partial V}{\partial y} = -3x^2 + g'(y) = -(3x^2 + 4y) \implies g'(y) = -4y \implies g(y) = -2y^2 + C$$
>
> Setting $V(0,0) = 0$ gives $C = 0$, so:
>
> $$V(x,y) = -3x^2y + x^2 - 2y^2\ \text{J}$$
>
> **Step 3. Evaluate $V_1$, $V_2$, and solve for $v_2$.**
>
> $$V_1 = V(1,0) = -3(1)^2(0) + (1)^2 - 2(0)^2 = +1.00\ \text{J}$$
>
> $$V_2 = V(3,2) = -3(3)^2(2) + (3)^2 - 2(2)^2 = -54 + 9 - 8 = -53.00\ \text{J}$$
>
> $$T_1 = \frac{1}{2}(2.0\ \text{kg})(4.0\ \text{m/s})^2 = 16.00\ \text{J}$$
>
> $$T_2 = T_1 + (V_1 - V_2) = 16.00\ \text{J} + \left[1.00 - (-53.00)\right]\ \text{J} = 70.00\ \text{J}$$
>
> $$v_2 = \sqrt{\frac{2(70.00\ \text{J})}{2.0\ \text{kg}}} = 8.367\ \text{m/s}$$
>
> > [!success] Answer
> > (a) Conservative ($\partial F_x/\partial y = \partial F_y/\partial x = 6x$); (b) $V(x,y) = \mathbf{-3x^2y + x^2 - 2y^2}\ \text{J}$; (c) $v_2 = \mathbf{8.37\ \text{m/s}}$.

> [!example] Worked Example 8. Multi-stage chute, rough flat, and bumper spring arrest
> A $10\ \text{kg}$ crate starts from rest at the top of a smooth chute of vertical height $h = 3.0\ \text{m}$, slides across a $4.0\ \text{m}$ rough horizontal floor ($\mu_k = 0.25$), and strikes a horizontal bumper spring ($k = 1{,}200\ \text{N/m}$) mounted on a smooth pad (Figure 4). Determine (a) the maximum compression $\delta_{\max}$ of the spring and (b) the height $h_{\text{rebound}}$ the crate reaches back up the smooth chute after rebounding off the spring *(Hibbeler Sec. 14.6 style)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; horizontal datum $y = 0$ along the flat floor; $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$.
>
> **Step 1. Compute initial gravitational potential energy and friction loss per pass.**
>
> $$V_{g1} = mgh = (10\ \text{kg})(9.81\ \text{m/s}^2)(3.0\ \text{m}) = 294.30\ \text{J}$$
>
> $$U_{f,\text{pass}} = -\mu_k mg d = -(0.25)(10\ \text{kg})(9.81\ \text{m/s}^2)(4.0\ \text{m}) = -98.10\ \text{J}$$
>
> **Step 2. Solve Part (a): State 1 (top) to State 3 (maximum spring compression, $v_3 = 0$).**
>
> $$T_1 + V_{g1} + U_{f,\text{pass}} = T_3 + V_{e3}$$
>
> $$0 + 294.30\ \text{J} - 98.10\ \text{J} = 0 + \frac{1}{2}(1{,}200\ \text{N/m})\delta_{\max}^2$$
>
> $$196.20\ \text{J} = (600\ \text{N/m})\delta_{\max}^2 \implies \delta_{\max} = \sqrt{\frac{196.20}{600}} = 0.5718\ \text{m}$$
>
> **Step 3. Solve Part (b): State 3 (spring compressed) to State 4 (rebound apex on chute, $v_4 = 0$).**
>
> On the return trip, the crate crosses the rough floor a second time and loses another $98.10\ \text{J}$:
>
> $$V_{e3} + U_{f,\text{pass}} = V_{g4} \implies 196.20\ \text{J} - 98.10\ \text{J} = (10\ \text{kg})(9.81\ \text{m/s}^2)h_{\text{rebound}}$$
>
> $$h_{\text{rebound}} = \frac{98.10\ \text{J}}{98.10\ \text{N}} = 1.000\ \text{m}$$
>
> > [!success] Answer
> > (a) Maximum spring compression $\delta_{\max} = \mathbf{0.572\ \text{m}}$ ($57.2\ \text{cm}$); (b) rebound height on the chute $h_{\text{rebound}} = \mathbf{1.00\ \text{m}}$.

---

## 5. Coupled energy conservation and normal-tangential kinetics

Energy conservation is scalar, so it never outputs perpendicular constraint forces such as track normal reactions $N$ or guide-rod reactions. Conversely, $\sum F_n = mv^2/\rho$ from [[Kinematics of particles]] gives the normal force directly once $v^2$ is known, yet integrating the changing tangential acceleration along a curved track is slow. Pairing the two methods solves curved-track kinetics in two steps:

1. Use $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$ to solve directly for $v_2^2$ at the target point. Do not take the square root yet if you only need $v_2^2$ for centripetal acceleration.
2. Draw the free-body diagram at State 2, orient the positive $n$-axis toward the **center of curvature**, and substitute $v_2^2$ into $\sum F_n = m v_2^2/\rho$ to find the normal force $N$ or impose the loss-of-contact condition $N = 0$.

### 5.1 Two recurring contact-loss benchmarks

On a **one-sided track or vertical loop**, a car on the inside of a vertical loop of radius $R$ stays on the track at the crest only while $N_{\text{top}} \ge 0$. At the crest, both $N_{\text{top}}$ and $mg$ point downward toward the center, so $N_{\text{top}} + mg = mv_{\text{top}}^2/R$. Setting $N_{\text{top}} = 0$ yields the minimum crest speed $v_{\text{top,min}} = \sqrt{gR}$. Combining this with energy conservation from a smooth release height $h$ above the bottom gives $mgh = mg(2R) + \frac{1}{2}m(gR)$, so **$h_{\min} = \frac{5}{2}R = 2.5R$**.

On a **two-sided guide rod or slot**, a collar threaded onto a circular rod can receive a normal force either inward ($N > 0$) or outward ($N < 0$), so it cannot lose contact. Here $N$ simply flips sign if the spring or gravity pulls inward harder than $mv^2/R$ requires.

![[pkwe-05-vertical-loop-dome-separation.webp|480]]
*Left: package sliding on a smooth hemispherical dome (Worked Example 9a) that separates when $N = 0$ at $\theta = \arccos(2/3) = 48.2^\circ$. Right: collar on a smooth vertical circular guide rod with an attached spring (Worked Example 10), showing initial length $l_1 = R\sqrt{2}$ at State A and vertical forces at State B.*

> [!example] Worked Example 9. Spherical dome separation angle and vertical loop release height
> **(a)** A small package starts from rest at the apex of a smooth hemispherical dome of radius $R = 2.4\ \text{m}$ (Figure 5, left). Find the angle $\theta$ from the vertical at which it leaves the dome and its speed at separation. **(b)** A roller-coaster car starts from rest on a smooth ramp and enters a vertical circular loop of radius $R = 1.5\ \text{m}$. Determine the minimum release height $h_{\min}$ above the bottom of the loop so the car does not lose contact at the crest, along with its speeds at the bottom and top *(Hibbeler Sec. 14.6; Meriam & Kraige Sec. 3/7 style)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; smooth surfaces ($U_{1\to 2}^{\text{nc}} = 0$); separation occurs when $N = 0$.
>
> **Step 1. Solve Part (a): energy conservation on the dome from $\theta = 0$ to $\theta$.**
>
> Measuring vertical drop $\Delta y = R(1 - \cos\theta)$ below the apex:
>
> $$0 + mgR = \frac{1}{2}mv^2 + mgR\cos\theta \implies v^2 = 2gR(1 - \cos\theta)$$
>
> **Step 2. Apply $\sum F_n = mv^2/R$ (inward toward dome center $O$ positive) and set $N = 0$.**
>
> $$mg\cos\theta - N = \frac{mv^2}{R}$$
>
> Setting $N = 0$ and substituting $v^2 = 2gR(1 - \cos\theta)$:
>
> $$mg\cos\theta = \frac{m}{R}\left[2gR(1 - \cos\theta)\right] \implies \cos\theta = 2 - 2\cos\theta \implies 3\cos\theta = 2$$
>
> $$\theta = \arccos\left(\frac{2}{3}\right) = 48.19^\circ$$
>
> $$v_{\text{sep}} = \sqrt{gR\cos\theta} = \sqrt{(9.81\ \text{m/s}^2)(2.4\ \text{m})\left(\frac{2}{3}\right)} = 3.962\ \text{m/s}$$
>
> **Step 3. Solve Part (b): vertical loop minimum release height ($R = 1.5\ \text{m}$).**
>
> At the top of the loop ($N_{\text{top}} = 0$): $v_{\text{top}}^2 = gR$. Applying energy conservation from release height $h_{\min}$ to the crest ($y = 2R$):
>
> $$mgh_{\min} = mg(2R) + \frac{1}{2}m(gR) = \frac{5}{2}mgR \implies h_{\min} = 2.5R = 2.5(1.5\ \text{m}) = 3.75\ \text{m}$$
>
> $$v_{\text{top}} = \sqrt{(9.81\ \text{m/s}^2)(1.5\ \text{m})} = 3.836\ \text{m/s}$$
>
> $$v_{\text{bot}} = \sqrt{2gh_{\min}} = \sqrt{5gR} = \sqrt{5(9.81\ \text{m/s}^2)(1.5\ \text{m})} = 8.578\ \text{m/s}$$
>
> > [!success] Answer
> > (a) Separation angle $\theta = \mathbf{48.2^\circ}$ (independent of $m$ and $R$), $v_{\text{sep}} = \mathbf{3.96\ \text{m/s}}$; (b) $h_{\min} = \mathbf{3.75\ \text{m}}$, $v_{\text{top}} = \mathbf{3.84\ \text{m/s}}$, $v_{\text{bot}} = \mathbf{8.58\ \text{m/s}}$.

> [!example] Worked Example 10. Collar on a smooth vertical circular guide rod with an attached spring
> A $4.0\ \text{kg}$ collar slides without friction along a vertical circular guide rod of radius $R = 0.60\ \text{m}$ (Figure 5, right). A linear spring ($k = 60\ \text{N/m}$, unstretched length $l_0 = 0.45\ \text{m}$) connects the collar to a fixed pin $P$ at the top of the circle. The collar is released from rest at State A (horizontal level of center $O$). Determine (a) its speed $v_B$ as it passes the bottom point B and (b) the normal force $N_B$ exerted by the guide rod on the collar at B *(Hibbeler Sec. 14.6 style)*.
>
> **Basis:** $g = 9.81\ \text{m/s}^2$; smooth rod ($U^{\text{nc}} = 0$); horizontal datum $y = 0$ at State B ($y_A = R = 0.60\ \text{m}$, $y_B = 0$).
>
> **Step 1. Compute spring lengths and stretches at States A and B.**
>
> $$l_1 = \sqrt{R^2 + R^2} = R\sqrt{2} = (0.60\ \text{m})\sqrt{2} = 0.8485\ \text{m}$$
>
> $$s_1 = l_1 - l_0 = 0.8485\ \text{m} - 0.45\ \text{m} = 0.3985\ \text{m}$$
>
> $$l_2 = 2R = 1.2000\ \text{m}, \qquad s_2 = l_2 - l_0 = 1.2000\ \text{m} - 0.45\ \text{m} = 0.7500\ \text{m}$$
>
> **Step 2. Apply conservation of mechanical energy from State A to State B.**
>
> $$V_{gA} = mgR = (4.0\ \text{kg})(9.81\ \text{m/s}^2)(0.60\ \text{m}) = 23.544\ \text{J}$$
>
> $$V_{eA} = \frac{1}{2}ks_1^2 = \frac{1}{2}(60\ \text{N/m})(0.3985\ \text{m})^2 = 4.765\ \text{J}$$
>
> $$V_{eB} = \frac{1}{2}ks_2^2 = \frac{1}{2}(60\ \text{N/m})(0.7500\ \text{m})^2 = 16.875\ \text{J}$$
>
> $$T_A + V_{gA} + V_{eA} = T_B + V_{gB} + V_{eB}$$
>
> $$0 + 23.544\ \text{J} + 4.765\ \text{J} = T_B + 0 + 16.875\ \text{J} \implies T_B = 11.434\ \text{J}$$
>
> $$v_B = \sqrt{\frac{2(11.434\ \text{J})}{4.0\ \text{kg}}} = 2.391\ \text{m/s}$$
>
> **Step 3. Apply $\sum F_n = mv_B^2/R$ at State B (upward toward center $O$ positive).**
>
> At State B, the stretched spring pulls straight upward with $F_{s,B} = ks_2 = (60\ \text{N/m})(0.7500\ \text{m}) = 45.00\ \text{N}$, and weight pulls downward with $mg = (4.0\ \text{kg})(9.81\ \text{m/s}^2) = 39.24\ \text{N}$. Assuming $N_B$ acts upward:
>
> $$N_B + F_{s,B} - mg = \frac{mv_B^2}{R} = \frac{(4.0\ \text{kg})(2.391\ \text{m/s})^2}{0.60\ \text{m}} = 38.11\ \text{N}$$
>
> $$N_B = 38.11\ \text{N} + 39.24\ \text{N} - 45.00\ \text{N} = +32.35\ \text{N}$$
>
> Because $N_B > 0$, the guide rod pushes upward (inward toward $O$) on the collar.
>
> > [!success] Answer
> > (a) Speed at bottom $v_B = \mathbf{2.39\ \text{m/s}}$; (b) normal force $N_B = \mathbf{32.4\ \text{N}}$ upward.

---

## 6. Self-checks

Work each item on paper before opening the answer.

> [!question]- Self-Check 1. Kinetic friction from horizontal work-energy (DAY 20 Takehome Q94)
> A $20\ \text{kg}$ block resting on a horizontal floor is acted on by a constant horizontal force of $100\ \text{N}$ and reaches a speed of $12\ \text{m/s}$ in a distance of $40\ \text{m}$. Determine the coefficient of kinetic friction $\mu_k$ between the block and the floor.
>
> > [!success]- Answer
> > From $T_1 + (F - F_f)s = T_2$:
> > $$0 + (100\ \text{N} - F_f)(40\ \text{m}) = \frac{1}{2}(20\ \text{kg})(12\ \text{m/s})^2 = 1{,}440\ \text{J}$$
> > $$100 - F_f = \frac{1{,}440}{40} = 36\ \text{N} \implies F_f = 64.0\ \text{N}$$
> > $$\mu_k = \frac{F_f}{mg} = \frac{64.0\ \text{N}}{(20\ \text{kg})(9.81\ \text{m/s}^2)} = \mathbf{0.326}$$

> [!question]- Self-Check 2. Pre-compressed spring work
> A linear spring of stiffness $k = 500\ \text{N/m}$ is already compressed by $0.10\ \text{m}$. How much work does the spring do on a block as the block compresses it further to $0.30\ \text{m}$?
>
> > [!success]- Answer
> > $$U_s = -\frac{1}{2}k(s_2^2 - s_1^2) = -\frac{1}{2}(500\ \text{N/m})\left[(0.30\ \text{m})^2 - (0.10\ \text{m})^2\right] = -(250)(0.08) = \mathbf{-20.0\ \text{J}}$$
> > (Using $-\frac{1}{2}k(s_2 - s_1)^2$ gives the wrong answer $-10.0\ \text{J}$.)

> [!question]- Self-Check 3. Smooth incline speed independence of angle (DAY 20 Takehome Q93)
> A block of ice is released from rest at the top of a frictionless $30^\circ$ incline that is $10\ \text{m}$ vertically above the ground. What is its speed at the foot of the incline? Does the $30^\circ$ angle change the answer?
>
> > [!success]- Answer
> > By energy conservation, $mgh = \frac{1}{2}mv^2$, so:
> > $$v = \sqrt{2gh} = \sqrt{2(9.81\ \text{m/s}^2)(10\ \text{m})} = \mathbf{14.0\ \text{m/s}}$$
> > The $30^\circ$ slope angle does not affect the final speed because the incline is frictionless; it only changes the time of descent.

> [!question]- Self-Check 4. Winch motor sizing with efficiency (AERC Day 24 Work #3)
> A winch lifts a $1{,}600\ \text{kg}$ load vertically through $25\ \text{m}$ in $30\ \text{s}$ at constant speed. If the overall winch efficiency is $60\%$, compute the required input power in kW and mechanical hp.
>
> > [!success]- Answer
> > $$P_{\text{out}} = \frac{mgh}{t} = \frac{(1{,}600\ \text{kg})(9.81\ \text{m/s}^2)(25\ \text{m})}{30\ \text{s}} = 13.08\ \text{kW}$$
> > $$P_{\text{in}} = \frac{P_{\text{out}}}{\eta} = \frac{13.08\ \text{kW}}{0.60} = \mathbf{21.8\ \text{kW}} = \mathbf{29.2\ \text{hp}}$$

> [!question]- Self-Check 5. Normal force at the bottom of a vertical loop
> A small car is released from rest from the minimum height $h_{\min} = 2.5R$ on a smooth track and enters a vertical circular loop of radius $R$. Express the track normal force $N_{\text{bot}}$ at the bottom of the loop as a multiple of its weight $mg$.
>
> > [!success]- Answer
> > At the bottom of the loop, $v_{\text{bot}}^2 = 2g(2.5R) = 5gR$. Applying $\sum F_n = mv^2/R$ upward:
> > $$N_{\text{bot}} - mg = \frac{m(5gR)}{R} = 5mg \implies N_{\text{bot}} = \mathbf{6mg}$$
> > The passenger experiences a $6g$ apparent load at the bottom even when barely clearing the top at $0g$.

> [!question]- Self-Check 6. Reconstructing a 3D potential energy function
> Check whether $\mathbf{F} = (2xy + z^2)\mathbf{i} + x^2\mathbf{j} + 2xz\,\mathbf{k}$ is conservative and write its potential energy function $V(x,y,z)$ with $V(0,0,0) = 0$.
>
> > [!success]- Answer
> > Check the three curl components: $\partial F_z/\partial y - \partial F_y/\partial z = 0 - 0 = 0$; $\partial F_x/\partial z - \partial F_z/\partial x = 2z - 2z = 0$; $\partial F_y/\partial x - \partial F_x/\partial y = 2x - 2x = 0$. Because $\nabla \times \mathbf{F} = \mathbf{0}$, $\mathbf{F}$ is conservative. Integrating $-\mathbf{F}$ yields:
> > $$V(x,y,z) = \mathbf{-x^2y - xz^2}$$

---

## Board-exam solving guide (under 3 minutes)

### Pattern 1. Speed after a given displacement with friction or variable force
- **Spot it:** The prompt gives initial speed, a distance or elevation change, and asks for final speed, stopping distance, or $\mu_k$ (with no time asked).
- **3-minute steps:**
  1. List all forces doing work (ignore fixed pins and perpendicular normal reactions).
  2. Write $T_1 + \sum U_{1\to 2} = T_2$ directly; put negative signs on friction ($-\mu_k N s$) and uphill weight ($-mg\Delta y$).
  3. Solve for the single unknown ($v_2$, $s$, or $\mu_k$).
- **Traps & conventions:** On an incline, $N = mg\cos\theta$ (not $mg$), and if an external pull acts at an angle $\phi$ to the surface, adjust $N = mg\cos\theta \mp P\sin\phi$ before computing $F_f = \mu_k N$.
- **Sanity check:** If net work is negative, $v_2$ must be less than $v_1$; if $\sum U_{1\to 2} < -T_1$, the body stops before reaching State 2.

### Pattern 2. Connected blocks with pulleys and cord constraints
- **Spot it:** Two or more blocks linked by a single cord over fixed and movable pulleys; prompt asks for velocity after one block moves a given distance.
- **3-minute steps:**
  1. Write the cord-length equation (for example $s_A + 2s_B = L$) to get the displacement ratio ($\Delta s_A / \Delta s_B$) and speed ratio ($v_A / v_B$).
  2. Write one system equation $\sum T_1 + \sum U_{1\to 2} = \sum T_2$ omitting internal cord tension.
  3. Express every velocity in terms of one reference speed and solve.
- **Traps & conventions:** Do not forget the square of the speed ratio inside kinetic energy: if $v_A = 2v_B$, then $\frac{1}{2}m_A v_A^2 = \frac{1}{2}(4m_A)v_B^2$, not $2m_A$.
- **Sanity check:** Verify that the driving weight's positive work exceeds the opposing weight plus friction work; if total work is negative, the assumed direction of motion is reversed or the system stays at rest.

### Pattern 3. Hoist power and cascaded efficiency
- **Spot it:** Prompt asks for motor rating (kW or hp), hoisting time, or maximum speed given efficiency $\eta$.
- **3-minute steps:**
  1. Find the resisting force $F$ along the path (include $+ma$ if the load is accelerating at that instant).
  2. Compute useful output power $P_{\text{out}} = Fv$ (instantaneous) or $P_{\text{out}} = U/\Delta t$ (average).
  3. Multiply component efficiencies ($\eta_{\text{overall}} = \eta_1\eta_2\cdots$) and divide $P_{\text{in}} = P_{\text{out}}/\eta_{\text{overall}}$.
- **Traps & conventions:** Watch mechanical hp ($745.7\ \text{W} = 550\ \text{ft}\cdot\text{lb}_f/\text{s}$) vs. metric hp ($735.5\ \text{W}$), and always verify $P_{\text{in}} > P_{\text{out}}$.
- **Sanity check:** Lifting $1{,}000\ \text{kg}$ vertically at $1\ \text{m/s}$ needs roughly $10\ \text{kW}$ output ($\approx 13\ \text{hp}$); scale mentally from that anchor.

### Pattern 4. Multi-stage chute and bumper spring
- **Spot it:** A block drops from a height, crosses a rough section, and compresses a spring (or rebounds).
- **3-minute steps:**
  1. Set $y = 0$ along the horizontal flat so $V_{g1} = mgh$ and $V_{g2} = 0$.
  2. Write $T_1 + V_1 + U^{\text{nc}} = T_2 + V_2$ directly between the start and maximum compression ($T_2 = 0$).
  3. For a rebound question, subtract another $|U_f|$ pass across the rough floor from the stored spring energy $V_e$.
- **Traps & conventions:** If the spring sits **on** a rough surface, friction also acts during compression over distance $\delta$, producing a quadratic equation $\frac{1}{2}k\delta^2 + \mu_k N \delta - E_{\text{avail}} = 0$.
- **Sanity check:** Stored spring energy $\frac{1}{2}k\delta^2$ must be strictly less than initial $mgh$ whenever friction acts.

### Pattern 5. Curved track reactions and loss of contact
- **Spot it:** Smooth curved track, hemisphere, pendulum, or circular guide rod asking for normal reaction $N$, minimum release height, or separation angle.
- **3-minute steps:**
  1. Apply $T_1 + V_1 = T_2 + V_2$ to get $v_2^2$ (keep it squared).
  2. Draw the FBD at State 2 with $+n$ pointing toward the center of curvature.
  3. Write $\sum F_n = mv_2^2/\rho$; solve for $N$, or set $N = 0$ for loss of contact.
- **Traps & conventions:** At the top of a loop, both $N$ and $mg$ point **downward** (inward); at the bottom, $N$ points upward and $mg$ points downward. For a dome, $N$ points **outward**, opposite to $+n$.
- **Sanity check:** Memorize the two universal benchmarks: smooth dome separation from rest at apex is always $\theta = \arccos(2/3) = 48.2^\circ$, and smooth vertical loop minimum height is always $h_{\min} = 2.5R$.

---

## Appendix A. Formula sheet

| Quantity | Engineering dynamics formula | SI / English units |
|---|---|---|
| Differential & path work | $dU = \mathbf{F}\cdot d\mathbf{r} = F\cos\theta\,ds$, $U_{1\to 2} = \int \mathbf{F}\cdot d\mathbf{r}$ | $\text{J} = \text{N}\cdot\text{m}$; $\text{ft}\cdot\text{lb}_f$ |
| Constant force work | $U_c = F_c \Delta s \cos\theta$ | $1\ \text{ft}\cdot\text{lb}_f = 1.3558\ \text{J}$ |
| Weight work | $U_W = -W(y_2 - y_1) = -mg\Delta y$ | $\text{J}$; $\text{ft}\cdot\text{lb}_f$ |
| Linear spring work | $U_s = -\dfrac{1}{2}k(s_2^2 - s_1^2)$ ($s = l - l_0$) | $k$ in $\text{N/m}$ or $\text{lb}_f/\text{ft}$ |
| Kinetic friction work | $U_f = -\mu_k N s$ (constant $N$) | Always $\le 0$ |
| Translational kinetic energy | $T = \dfrac{1}{2}mv^2 = \dfrac{Wv^2}{2g}$ | $\text{J}$; $\text{ft}\cdot\text{lb}_f$ |
| Principle of work and energy | $T_1 + \sum U_{1\to 2} = T_2$ (system: $\sum T_1 + \sum U_{1\to 2} = \sum T_2$) | Scalar |
| Kinetic energy derivatives | $\dfrac{dT}{dv} = mv$ (momentum); $\dfrac{dT}{dt} = P$ (net power) | $\text{N}\cdot\text{s}$; $\text{W}$ |
| Instantaneous & average power | $P = \mathbf{F}\cdot\mathbf{v} = Fv\cos\theta$; $P_{\text{avg}} = \dfrac{U_{1\to 2}}{\Delta t}$ | $1\ \text{hp} = 745.7\ \text{W} = 550\ \text{ft}\cdot\text{lb}_f/\text{s}$ |
| Mechanical & cascaded efficiency | $\eta = \dfrac{P_{\text{out}}}{P_{\text{in}}}$; $\eta_{\text{overall}} = \eta_1\eta_2\cdots\eta_n$ | Dimensionless ($0 < \eta \le 1$) |
| Conservative force & potential | $\mathbf{F} = -\nabla V$; $U_{1\to 2}^{\text{cons}} = V_1 - V_2$; $\nabla \times \mathbf{F} = \mathbf{0}$ | $\text{N}$; $\text{J}$ |
| Mechanical potential energies | $V_g = mgy$; $V_e = +\dfrac{1}{2}ks^2$ | $\text{J}$; $\text{ft}\cdot\text{lb}_f$ |
| General energy balance | $T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2$ | Scalar |
| Coupled curved-track kinetics | $v_2^2$ from energy $\to \sum F_n = \dfrac{mv_2^2}{\rho}$ | $h_{\min,\text{loop}} = 2.5R$; $\theta_{\text{dome}} = 48.2^\circ$ |

---

## Appendix B. Board traps

1. **Pre-stretched spring trap:** Writing $U_s = -\frac{1}{2}k(s_2 - s_1)^2$ instead of $-\frac{1}{2}k(s_2^2 - s_1^2)$ omits the rectangular base $ks_1(s_2 - s_1)$. Always measure $s_1$ and $s_2$ from the unstretched length $l_0$.
2. **Double-counting conservative work:** Putting $-mg\Delta y$ or $U_s$ inside $U_{1\to 2}^{\text{nc}}$ when $V_g$ and $V_e$ are already in $V_1$ and $V_2$ counts gravity or the spring twice.
3. **Negative elastic potential energy:** Writing $V_e = -\frac{1}{2}ks^2$ when a spring is compressed. Elastic potential energy is always $+\frac{1}{2}ks^2 \ge 0$ regardless of whether $s$ is stretch or compression.
4. **Unit-system mixing on work:** Computing $F s \cos\theta$ in $\text{ft}\cdot\text{lb}_f$ and selecting a board choice in joules without multiplying by $1.3558\ \text{J}/(\text{ft}\cdot\text{lb}_f)$ *(DAY 20 Takehome Q56)*.
5. **Forgetting mass conversion in English units:** Plugging weight in $\text{lb}_f$ directly as mass $m$ into $T = \frac{1}{2}mv^2$ instead of using $m = W/g$ ($g = 32.2\ \text{ft/s}^2$) in slugs.
6. **Squaring error in pulley kinetic energy:** Writing $\frac{1}{2}(2m_A)v_B^2$ instead of $\frac{1}{2}m_A(2v_B)^2 = \frac{1}{2}(4m_A)v_B^2$ when $v_A = 2v_B$.
7. **Inverting efficiency:** Multiplying $P_{\text{out}}$ by $\eta$ to find required motor input $P_{\text{in}}$. Input power is always larger than output power ($P_{\text{in}} = P_{\text{out}}/\eta$).
8. **Averaging series efficiencies:** Computing $(\eta_1 + \eta_2)/2$ instead of multiplying $\eta_{\text{overall}} = \eta_1\eta_2$ for cascaded drives.
9. **Omitting $ma$ in accelerating hoist power:** Using $F = mg\sin\theta + F_f$ when the problem specifies an upward acceleration $a$ at the given instant.
10. **Setting $v_{\text{top}} = 0$ on a vertical loop:** Solving $mgh = mg(2R)$ gives $h = 2R$, at which point the car falls off the track before reaching the crest. Maintaining contact requires $N_{\text{top}} \ge 0 \implies v_{\text{top}} \ge \sqrt{gR} \implies h_{\min} = 2.5R$.
11. **Using $N = mg$ on an incline or with an angled pull:** Normal force on a slope is $mg\cos\theta$, and an upward angled pull reduces $N$ (and friction), whereas a downward angled push increases $N$.
12. **Forgetting friction during spring compression on a rough floor:** When the spring lies on a rough surface, friction does additional negative work $-\mu_k N \delta$ while the spring compresses.

---

## Appendix C. Source index

### DAY 20 - Mechanics 2 (Dynamics, Impulse and Momentum) (`DAY_20_LECTURE.pdf`, `DAY_20_TAKEHOME.pdf`)

| Source item | Topic in source | Where it landed |
|---|---|---|
| Lecture Q32 | $45\ \text{N}$ lead hammer at $4.5\ \text{m/s}$ driving nail $1.5\ \text{cm}$ into wood | Worked Example 3 (Section 2) |
| Takehome Q5, Q18 | First derivative of KE with respect to velocity (momentum) and time (power) | Quick fact (Section 2), Appendix A |
| Takehome Q17 | Definition of one joule ($1\ \text{N}$ over $1\ \text{m}$) | Quick fact (Section 1) |
| Takehome Q55 | $13{,}000\text{-slug}$ rocket decelerating from $9{,}020$ to $5{,}100\ \text{ft/s}$ in $48\ \text{s}$ | Worked Example 5 (Section 3) |
| Takehome Q56 | $200\ \text{lb}_f$ force at $28^\circ$ over $2\ \text{ft}$ horizontally (converted to J) | Worked Example 1 (Section 1) |
| Takehome Q93 | Ice block released on smooth $30^\circ$ incline $10\ \text{m}$ high | Self-Check 3 (Section 6) |
| Takehome Q94 | $20\ \text{kg}$ block pushed by $100\ \text{N}$ reaching $12\ \text{m/s}$ in $40\ \text{m}$ | Self-Check 1 (Section 6) |

### AERC Engineering Sciences Day 16 (`AERC Day 24.pdf`, pp. 1, 3 to 4)

| Page | Content in source | Where it landed |
|---|---|---|
| 1 | Work, Power & Energy formulas, mechanical/metric hp conversions, efficiency | Sections 1.1, 3, Appendix A |
| 3 (Work #1) | $200\ \text{lb}_f$ force at $28^\circ$ over $2\ \text{ft}$ | Worked Example 1 (Section 1) |
| 4 (Work #3) | Winch lifting $1{,}600\ \text{kg}$ through $25\ \text{m}$ in $30\ \text{s}$ at $60\%$ efficiency | Self-Check 4 (Section 6) |

### Textbooks and cross-pack references

| Reference | Scope used | Where it landed |
|---|---|---|
| Capote & Mandawe, *Complete Engineering Mathematics & Sciences* (Ch. 13, pp. 368 to 373) | Work-energy principle, power, and mechanical efficiency | Sections 1 to 3 |
| Hibbeler, *Engineering Mechanics: Dynamics* (Ch. 14, Sec. 14.1 to 14.6) | Curvilinear work, pre-stretched springs, pulley systems, power, conservative fields, guide-rod collar | Sections 1 to 5 (Worked Examples 2, 4, 6, 7, 8, 10) |
| Meriam & Kraige, *Engineering Mechanics: Dynamics* (Sec. 3/6 to 3/7) | Work-energy derivation, conservative fields, dome separation and vertical loop | Sections 1, 4, 5 (Worked Example 9) |
| [[Kinematics of particles]] | $n$-$t$ coordinates ($a_t = v\,dv/ds$, $a_n = v^2/\rho$) and pulley cord-length constraints | Sections 2, 5 |
| [[Work, Energy, Power, and Linear Momentum]] | Physics $W, K$ notation bridge and foundational energy concepts | Opening note, Sections 1, 4 |
