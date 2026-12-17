---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Rotation & rigid-body dynamics"
subtopic:
  - Rotation & rigid-body dynamics
  - Velocity Analysis
  - Acceleration Analysis
concepts:
  - types of planar rigid-body motion (translation, fixed-axis rotation, general plane motion)
  - fixed-axis rotation vector kinematics and belt/gear-coupled shafts
  - absolute motion analysis by differentiating geometric constraints
  - relative-velocity analysis using translating reference frames
  - rolling without slipping and dual-radius spool kinematics
  - instantaneous center of zero velocity (IC) and the four location rules
  - Aronhold-Kennedy theorem of three centers and multi-link speed ratios
  - relative-acceleration analysis using translating reference frames
  - acceleration of the instantaneous center of zero velocity
  - rotating reference frames, transport theorem, and Coriolis acceleration
sources:
  - "Hibbeler, Engineering Mechanics: Dynamics (14th ed.), Ch. 16 Planar Kinematics of a Rigid Body (Sec. 16.1-16.8)"
  - "Meriam & Kraige, Engineering Mechanics: Dynamics (8th ed.), Ch. 5 Plane Kinematics of Rigid Bodies (Sec. 5/1-5/7)"
  - "Beer, Johnston, Mazurek, Cornwell & Self, Vector Mechanics for Engineers: Dynamics (12th ed.), Ch. 15 Kinematics of Rigid Bodies (Sec. 15.1-15.11)"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 13 Physics - Mechanics (pp. 360-361)"
  - "AERC Engineering Sciences (Physics & Mechanics) Day 15 (AERC Day 23), pp. 3, 5"
status: unread
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - planar-kinematics
  - instantaneous-centers
  - relative-motion
  - coriolis-acceleration
needs:
  - "[[Kinematics of particles]]"
  - "[[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation]]"
---

# Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion

> [!abstract] Overview
> - **Section 1** classifies planar rigid-body motion from the rigidity constraint and extends fixed-axis rotation to vector cross products and belt-coupled shafts.
> - **Section 2** solves single-degree-of-freedom mechanisms directly by differentiating geometric position constraints (sliding ladders and hydraulic booms).
> - **Section 3** decomposes general plane motion into translation plus pure rotation using translating reference frames ($\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$) and applies it to rolling without slipping and dual-radius spools.
> - **Section 4** develops the Instantaneous Center of Zero Velocity (IC), its four geometric location rules, and the Aronhold-Kennedy theorem for multi-link mechanisms.
> - **Section 5** derives relative acceleration in translating frames ($\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} - \omega^2 \mathbf{r}_{B/A}$) and proves why the IC has nonzero acceleration.
> - **Section 6** handles sliding contact on rotating links via rotating reference frames and Coriolis acceleration ($2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$) on straight and curved slots.
> - **Section 7, the Board-Exam Solving Guide, and Appendices A to C** provide self-checks, 3-minute calculator workflows, a complete formula sheet, board traps, and the source index.

**Sources.** Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 (Sec. 16.1 to 16.8); Meriam & Kraige, *Engineering Mechanics: Dynamics* (8th ed.), Ch. 5 (Sec. 5/1 to 5/7); Beer, Johnston, Mazurek, Cornwell & Self, *Vector Mechanics for Engineers: Dynamics* (12th ed.), Ch. 15 (Sec. 15.1 to 15.11); Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 13 (pp. 360 to 361); AERC Engineering Sciences Day 15 (AERC Day 23), pp. 3 and 5.

**How to read this pack.** Sections 1 and 2 build geometric and vector fluency on single-body and single-constraint systems. Sections 3 and 4 cover velocity analysis of general plane motion by two complementary tools: relative-velocity vectors and the Instantaneous Center. Sections 5 and 6 move to acceleration analysis, first on rigid links (translating frames) and then on pins or collars sliding along rotating links (rotating frames and Coriolis acceleration). Work through Examples 1 to 11 with a calculator before attempting the Section 7 self-checks.

**Assumed background.** This pack builds directly on particle rectilinear, $n$-$t$, polar, and translating-frame relative kinematics in [[Kinematics of particles]] and on physics-level angular kinematics and rolling in [[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation]]. For rigid-body forces, moments of inertia, work-energy, and 3D dynamics, continue to [[Rotation & rigid-body dynamics]]. For graphical velocity and acceleration polygons on four-bar linkages and slider-crank $n = L/r$ approximations in Machine Elements, see [[Position, Velocity and Acceleration Analysis]].

## 1. Planar motion of a rigid body and fixed-axis rotation

### 1.1 The rigidity constraint and types of planar motion

A **rigid body** is an idealized body in which the distance between any two particles $A$ and $B$ stays strictly constant regardless of the applied forces *(Hibbeler Sec. 16.1; Meriam & Kraige Sec. 5/1)*. That single geometric constraint ($|\mathbf{r}_{B/A}| = \text{const}$) controls all of rigid-body kinematics. Because particle $B$ cannot move closer to or farther from particle $A$, any motion of $B$ relative to $A$ must be purely circular about $A$. Furthermore, because the angle between any two lines scribed on the body is fixed, **every line in the body rotates through the same angular displacement $\Delta\theta$ in the same time interval**. Angular velocity $\boldsymbol{\omega}$ and angular acceleration $\boldsymbol{\alpha}$ are therefore properties of the entire body, not of any individual point on it *(Beer et al. Sec. 15.3; Hibbeler Sec. 16.1)*.

In **planar motion**, every particle of the body moves in a plane parallel to a fixed reference plane (taken here as the $x$-$y$ plane, with the $z$-axis pointing out of the page so counterclockwise rotation is $+\mathbf{k}$). Every planar motion falls into one of three categories *(Hibbeler Sec. 16.1; Meriam & Kraige Sec. 5/1)*:

1. **Translation ($\omega = 0$, $\alpha = 0$):** Every line segment fixed in the body remains parallel to its original orientation throughout the motion.
   - **Rectilinear translation:** all particles move along parallel straight lines (a piston inside a cylinder).
   - **Curvilinear translation:** all particles trace congruent curved paths while the body itself does not rotate (a Ferris wheel gondola or a parallelogram linkage coupler).
   - For either case, every point shares identical velocity and acceleration: $\mathbf{v}_B = \mathbf{v}_A$ and $\mathbf{a}_B = \mathbf{a}_A$.
2. **Rotation about a fixed axis:** Every particle outside the fixed axis moves in a circular path centered on that axis (flywheels, gears on fixed shafts, motor rotors).
3. **General plane motion:** Simultaneous translation and rotation (a rolling wheel, a sliding ladder, or the connecting rod of a slider-crank mechanism).

> [!tip] Quick fact
> - A body in **curvilinear translation** still has $\omega = 0$ and $\alpha = 0$, even though its particles move along curved paths and experience centripetal acceleration $a_n = v^2/\rho$ *(Hibbeler Sec. 16.1)*.
> - Angular velocity $\boldsymbol{\omega}$ and angular acceleration $\boldsymbol{\alpha}$ are **free vectors** in planar kinematics: they belong to the whole rigid body and do not depend on which reference point is chosen *(Meriam & Kraige Sec. 5/1)*.

### 1.2 Vector fixed-axis rotation and coupled shafts

From [[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation]], a body rotating about a fixed axis through $O$ obeys $\omega = d\theta/dt$, $\alpha = d\omega/dt$, and $\alpha\,d\theta = \omega\,d\omega$ *(Capote & Mandawe pp. 360 to 361; AERC Day 23, p. 3)*. For a point $P$ at position vector $\mathbf{r}$ from any point on the fixed axis, the scalar relations $v = r\omega$, $a_t = r\alpha$, and $a_n = r\omega^2$ generalize directly into vector cross products *(Hibbeler Sec. 16.3; Beer et al. Sec. 15.3)*:

$$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}, \qquad \mathbf{a}_P = \boldsymbol{\alpha} \times \mathbf{r} + \boldsymbol{\omega} \times (\boldsymbol{\omega} \times \mathbf{r})$$

In planar motion where $\boldsymbol{\omega} = \omega\mathbf{k}$ and $\boldsymbol{\alpha} = \alpha\mathbf{k}$ are strictly perpendicular to the in-plane vector $\mathbf{r} = x\mathbf{i} + y\mathbf{j}$, the triple vector product simplifies to $\boldsymbol{\omega} \times (\boldsymbol{\omega} \times \mathbf{r}) = -\omega^2\mathbf{r}$ *(Hibbeler Sec. 16.3)*:

$$\mathbf{a}_P = \boldsymbol{\alpha} \times \mathbf{r} - \omega^2\mathbf{r}$$

The first term $\boldsymbol{\alpha} \times \mathbf{r}$ is the tangential acceleration $\mathbf{a}_t$ (perpendicular to $\mathbf{r}$, magnitude $r|\alpha|$), and $-\omega^2\mathbf{r}$ is the normal (centripetal) acceleration $\mathbf{a}_n$ (directed radially inward toward $O$, magnitude $r\omega^2$).

> [!info] Belt, cord, and gear shaft-coupling condition
> When an inextensible belt or cord runs without slipping over two pulleys $A$ and $B$ (or when two gears mesh at their pitch circles), the **tangential speed** and **tangential acceleration** of the contact rims are equal *(Hibbeler Sec. 16.3; Meriam & Kraige Sec. 5/2)*:
>
> $$v_{\text{belt}} = r_A \omega_A = r_B \omega_B, \qquad a_{t,\text{belt}} = r_A \alpha_A = r_B \alpha_B$$
>
> Note that the **normal** accelerations $r_A\omega_A^2$ and $r_B\omega_B^2$ are **not** equal when $r_A \neq r_B$; only the tangential components match along the belt or pitch tangent.
>
> Units: $r$ in $\text{m}$ ($\text{ft}$), $\omega$ in $\text{rad/s}$ ($\omega = 2\pi N/60$), $\alpha$ in $\text{rad/s}^2$.

![[dyn-pk-01-planar-motion-types.webp|480]]
*(a) Rectilinear and curvilinear translation. (b) Fixed-axis rotation velocity and acceleration vectors. (c) Belt-coupled motor pulley and stepped hoist drum (Example 1). Basis: Hibbeler Sec. 16.1 and 16.3.*

> [!tip] Quick fact
> Always convert rotational speed $N$ in $\text{rpm}$ to $\text{rad/s}$ via $\omega = \frac{2\pi N}{60}$ before substituting into $v = r\omega$ or $a_n = r\omega^2$ *(Capote & Mandawe p. 361; AERC Day 23, p. 3)*.

> [!example] Worked Example 1. Belt-coupled stepped pulley and hoisted load (Hibbeler Sec. 16.3)
> A motor pulley $A$ of radius $r_A = 0.08\ \text{m}$ starts from rest and rotates with a constant angular acceleration $\alpha_A = 12\ \text{rad/s}^2$. A non-slipping belt connects pulley $A$ to the outer rim ($R_B = 0.24\ \text{m}$) of a stepped pulley $B$. An inextensible cord wound around the inner hub of $B$ ($r_B = 0.12\ \text{m}$) hoists load $C$ vertically upward. At $t = 3.0\ \text{s}$, find (a) the velocity, acceleration, and upward displacement of load $C$, and (b) the magnitude of the total acceleration of a point $P$ on the outer rim of pulley $B$.
>
> **Basis:** Fixed-axis rotation with constant angular acceleration; no belt or cord slip.
>
> **Step 1. Motor pulley $A$ angular velocity and belt kinematics at $t = 3.0\ \text{s}$:**
> $$\omega_A = \omega_{A0} + \alpha_A t = 0 + (12\ \text{rad/s}^2)(3.0\ \text{s}) = 36.00\ \text{rad/s}$$
> $$v_{\text{belt}} = r_A \omega_A = (0.08\ \text{m})(36.00\ \text{rad/s}) = 2.880\ \text{m/s}$$
> $$a_{t,\text{belt}} = r_A \alpha_A = (0.08\ \text{m})(12\ \text{rad/s}^2) = 0.960\ \text{m/s}^2$$
>
> **Step 2. Stepped pulley $B$ angular kinematics (same belt tangential speed and tangential acceleration at outer rim $R_B$):**
> $$\omega_B = \frac{v_{\text{belt}}}{R_B} = \frac{2.880\ \text{m/s}}{0.24\ \text{m}} = 12.00\ \text{rad/s}$$
> $$\alpha_B = \frac{a_{t,\text{belt}}}{R_B} = \frac{0.960\ \text{m/s}^2}{0.24\ \text{m}} = 4.000\ \text{rad/s}^2$$
>
> **Step 3. Hoisted load $C$ kinematics (driven by inner hub $r_B = 0.12\ \text{m}$):**
> $$v_C = r_B \omega_B = (0.12\ \text{m})(12.00\ \text{rad/s}) = 1.440\ \text{m/s}$$
> $$a_C = r_B \alpha_B = (0.12\ \text{m})(4.000\ \text{rad/s}^2) = 0.480\ \text{m/s}^2$$
> $$s_C = \frac{1}{2}a_C t^2 = \frac{1}{2}(0.480\ \text{m/s}^2)(3.0\ \text{s})^2 = 2.160\ \text{m}$$
>
> **Step 4. Total acceleration of point $P$ on the outer rim of $B$:**
> $$a_{P,t} = R_B \alpha_B = (0.24\ \text{m})(4.000\ \text{rad/s}^2) = 0.960\ \text{m/s}^2$$
> $$a_{P,n} = R_B \omega_B^2 = (0.24\ \text{m})(12.00\ \text{rad/s})^2 = 34.56\ \text{m/s}^2$$
> $$a_P = \sqrt{a_{P,t}^2 + a_{P,n}^2} = \sqrt{(0.960\ \text{m/s}^2)^2 + (34.56\ \text{m/s}^2)^2} = 34.57\ \text{m/s}^2$$
>
> > [!success] Answer
> > (a) $v_C = 1.44\ \text{m/s}$ upward, $a_C = 0.480\ \text{m/s}^2$ upward, $s_C = 2.16\ \text{m}$; (b) $a_P = 34.6\ \text{m/s}^2$.

## 2. Absolute motion analysis (geometric constraint differentiation)

### 2.1 Differentiating geometric position equations

Before introducing vector relative-motion equations, check whether the mechanism has a single degree of freedom and a simple algebraic or trigonometric relation linking a linear coordinate $s$ to an angular coordinate $\theta$ *(Hibbeler Sec. 16.4; Meriam & Kraige Sec. 5/3)*. When such a relation exists, **absolute motion analysis** is the fastest path because differentiating the position equation once yields velocity and differentiating twice yields acceleration in scalar form with no cross products.

> [!info] Absolute motion analysis procedure
> 1. Locate a fixed coordinate origin and define a position coordinate $s$ for the translating point and an angular coordinate $\theta$ for the rotating body.
> 2. Relate $s$ and $\theta$ using geometry (right-triangle trigonometry, Pythagorean theorem, law of cosines, or rolling arc length $s_G = R\theta$).
> 3. Differentiate once with respect to time using the chain rule ($\dot{s} = v$, $\dot{\theta} = \omega$).
> 4. Differentiate a second time using the product and chain rules ($\ddot{s} = a$, $\ddot{\theta} = \alpha$).
>
> *(Hibbeler Sec. 16.4; Meriam & Kraige Sec. 5/3)*

A frequent application is a wheel of radius $R$ rolling without slipping along a straight flat path: the center $G$ advances by $s_G = R\theta$, so differentiating gives $v_G = R\omega$ and $a_G = R\alpha$ directly *(Hibbeler Sec. 16.4)*.

> [!tip] Quick fact
> In absolute motion analysis, **never substitute the numerical angle $\theta$ before differentiating**. Differentiate symbolically first, then plug in $\theta$, $\dot{\theta}$, and $\ddot{\theta}$ at the instant of interest *(Hibbeler Sec. 16.4)*.

![[dyn-pk-02-absolute-motion-ladder.webp|480]]
*(a) Sliding ladder $AB$ against wall and floor, showing the circular path of midpoint $G$ (Example 2). (b) Hydraulic cylinder raising a hinged boom modeled by the law of cosines (Example 3). Basis: Hibbeler Sec. 16.4 and Meriam & Kraige Sec. 5/3.*

> [!example] Worked Example 2. Sliding ladder velocity, acceleration, and midpoint motion (Hibbeler Sec. 16.4)
> A rigid ladder $AB$ of length $L = 5.0\ \text{m}$ leans against a smooth vertical wall at $B$ and rests on a horizontal floor at $A$. End $A$ is pulled to the right along the floor at a constant speed $v_A = 2.0\ \text{m/s}$ ($a_A = 0$). At the instant $\theta = 30^\circ$ above the horizontal floor, determine (a) the angular velocity $\omega$ and angular acceleration $\alpha$ of the ladder, (b) the velocity $v_B$ and acceleration $a_B$ of top end $B$, and (c) the velocity and acceleration magnitudes of the ladder's midpoint $G$.
>
> **Basis:** Origin $O$ at the wall-floor corner; $+x$ right, $+y$ up; $\theta$ measured CCW from the floor at $A$ (so $\dot{\theta} < 0$ represents clockwise rotation as the ladder slides down).
>
> **Step 1. Geometric position equations:**
> $$x_A = L\cos\theta, \qquad y_B = L\sin\theta$$
>
> **Step 2. First time derivative (angular velocity $\omega = \dot{\theta}$ and $v_B$):**
> $$\dot{x}_A = v_A = -L\sin\theta\,\dot{\theta}$$
> $$\dot{\theta} = -\frac{v_A}{L\sin\theta} = -\frac{2.0\ \text{m/s}}{(5.0\ \text{m})\sin 30^\circ} = -\frac{2.0}{2.500} = -0.8000\ \text{rad/s}\quad (0.800\ \text{rad/s CW})$$
> $$v_B = \dot{y}_B = L\cos\theta\,\dot{\theta} = (5.0\ \text{m})\cos 30^\circ(-0.8000\ \text{rad/s}) = -3.464\ \text{m/s}\quad (3.46\ \text{m/s down})$$
>
> **Step 3. Second time derivative (angular acceleration $\alpha = \ddot{\theta}$ and $a_B$):**
> $$a_A = \ddot{x}_A = -L\sin\theta\,\ddot{\theta} - L\cos\theta\,\dot{\theta}^2 = 0$$
> $$\ddot{\theta} = -\frac{\cos\theta}{\sin\theta}\,\dot{\theta}^2 = -\cot 30^\circ\,(-0.8000\ \text{rad/s})^2 = -(1.7321)(0.6400) = -1.1085\ \text{rad/s}^2\quad (1.11\ \text{rad/s}^2\ \text{CW})$$
> $$a_B = \ddot{y}_B = L\cos\theta\,\ddot{\theta} - L\sin\theta\,\dot{\theta}^2$$
> $$a_B = (5.0\ \text{m})(0.8660)(-1.1085\ \text{rad/s}^2) - (5.0\ \text{m})(0.5000)(-0.8000\ \text{rad/s})^2 = -4.800 - 1.600 = -6.400\ \text{m/s}^2$$
>
> **Step 4. Midpoint $G$ coordinates, velocity, and acceleration:**
> Because $x_G = \frac{1}{2}x_A$ and $y_G = \frac{1}{2}y_B$:
> $$v_{Gx} = \frac{1}{2}v_A = 1.000\ \text{m/s}, \qquad v_{Gy} = \frac{1}{2}v_B = -1.732\ \text{m/s}$$
> $$v_G = \sqrt{(1.000\ \text{m/s})^2 + (-1.732\ \text{m/s})^2} = 2.000\ \text{m/s}$$
> $$a_{Gx} = \frac{1}{2}a_A = 0, \qquad a_{Gy} = \frac{1}{2}a_B = -3.200\ \text{m/s}^2 \implies a_G = 3.200\ \text{m/s}^2\ (\text{downward})$$
>
> *Sanity check:* Since $x_G^2 + y_G^2 = (L/2)^2$, midpoint $G$ traces a circle of radius $L/2 = 2.5\ \text{m}$ around corner $O$. That gives $v_G = (L/2)|\omega| = (2.5)(0.800) = 2.000\ \text{m/s}$ and $a_G = \sqrt{[(L/2)\alpha]^2 + [(L/2)\omega^2]^2} = \sqrt{(2.771)^2 + (1.600)^2} = 3.200\ \text{m/s}^2$, matching exactly.
>
> > [!success] Answer
> > (a) $\omega = 0.800\ \text{rad/s}$ CW, $\alpha = 1.11\ \text{rad/s}^2$ CW; (b) $v_B = 3.46\ \text{m/s}$ downward, $a_B = 6.40\ \text{m/s}^2$ downward; (c) $v_G = 2.00\ \text{m/s}$, $a_G = 3.20\ \text{m/s}^2$ downward.

> [!example] Worked Example 3. Hydraulic actuator raising a hinged boom (Meriam & Kraige Sec. 5/3)
> A hinged boom $OA$ is pivoted at $O$ on a horizontal deck, and a hydraulic cylinder connects fixed deck pin $C$ (at distance $b = 1.5\ \text{m}$ horizontally from $O$) to boom pin $A$ (at distance $a = 2.0\ \text{m}$ along the boom from $O$). At the instant $\theta = 60^\circ$ above the deck, the cylinder extends at $\dot{s} = 0.40\ \text{m/s}$ and accelerates at $\ddot{s} = 0.15\ \text{m/s}^2$. Find the angular velocity $\dot{\theta}$ and angular acceleration $\ddot{\theta}$ of the boom.
>
> **Basis:** Triangle $OAC$ with fixed sides $a = 2.0\ \text{m}$, $b = 1.5\ \text{m}$, and variable cylinder length $s(t)$ opposite angle $\theta(t)$.
>
> **Step 1. Cylinder length $s$ at $\theta = 60^\circ$ from the law of cosines:**
> $$s^2 = a^2 + b^2 - 2ab\cos\theta$$
> $$s = \sqrt{(2.0\ \text{m})^2 + (1.5\ \text{m})^2 - 2(2.0\ \text{m})(1.5\ \text{m})\cos 60^\circ} = \sqrt{4.00 + 2.25 - 3.00} = 1.8028\ \text{m}$$
>
> **Step 2. First time derivative for $\dot{\theta}$:**
> $$2s\dot{s} = 2ab\sin\theta\,\dot{\theta} \implies \dot{\theta} = \frac{s\dot{s}}{ab\sin\theta}$$
> $$\dot{\theta} = \frac{(1.8028\ \text{m})(0.40\ \text{m/s})}{(2.0\ \text{m})(1.5\ \text{m})\sin 60^\circ} = \frac{0.7211}{2.5981} = 0.2776\ \text{rad/s}\ (\text{CCW})$$
>
> **Step 3. Second time derivative for $\ddot{\theta}$:**
> Differentiating $s\dot{s} = ab\sin\theta\,\dot{\theta}$ with respect to time gives:
> $$\dot{s}^2 + s\ddot{s} = ab\cos\theta\,\dot{\theta}^2 + ab\sin\theta\,\ddot{\theta}$$
> $$\ddot{\theta} = \frac{\dot{s}^2 + s\ddot{s} - ab\cos\theta\,\dot{\theta}^2}{ab\sin\theta}$$
> $$\ddot{\theta} = \frac{(0.40\ \text{m/s})^2 + (1.8028\ \text{m})(0.15\ \text{m/s}^2) - (2.0\ \text{m})(1.5\ \text{m})(0.5000)(0.2776\ \text{rad/s})^2}{(2.0\ \text{m})(1.5\ \text{m})(0.8660)}$$
> $$\ddot{\theta} = \frac{0.1600 + 0.2704 - 0.1156}{2.5981} = \frac{0.3148}{2.5981} = 0.1212\ \text{rad/s}^2\ (\text{CCW})$$
>
> > [!success] Answer
> > $\omega = 0.278\ \text{rad/s}$ CCW and $\alpha = 0.121\ \text{rad/s}^2$ CCW.

## 3. Relative-velocity analysis using translating reference frames

### 3.1 Superposition of translation and pure rotation

For multi-link mechanisms such as a four-bar linkage or an eccentric slider-crank, writing a single closed-form position equation is cumbersome. Instead, we reuse the **translating reference frame** $x'$-$y'$ introduced for particles in [[Kinematics of particles]] (Section 6.2) with its origin attached to base point $A$ on the rigid body *(Hibbeler Sec. 16.5; Meriam & Kraige Sec. 5/4)*.

For any second point $B$ on the **same rigid body**, the position equation is $\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}$, where $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ points **from $A$ to $B$**. Because the $x'$-$y'$ frame translates without rotating, differentiating gives $\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}$. Now ask what an observer riding on the translating frame at $A$ sees: since the distance $|\mathbf{r}_{B/A}|$ is fixed by rigidity, $B$ can only move in a circle of radius $r_{B/A}$ around $A$ at the body's angular velocity $\boldsymbol{\omega}$. Therefore $\mathbf{v}_{B/A} = \boldsymbol{\omega} \times \mathbf{r}_{B/A}$ *(Hibbeler Sec. 16.5; Beer et al. Sec. 15.6)*.

> [!info] Relative-velocity equation for two points on one rigid body
> General plane motion at any instant equals a **translation** with base point $A$ plus a **pure rotation** about $A$ at angular velocity $\boldsymbol{\omega}$:
>
> $$\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A} = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$$
>
> In scalar terms, $\mathbf{v}_{B/A}$ has magnitude $v_{B/A} = \omega r_{B/A}$ and points strictly **perpendicular** to line $AB$ in the rotational sense of $\boldsymbol{\omega}$.
>
> Units: $\mathbf{v}$ in $\text{m/s}$ ($\text{ft/s}$), $\boldsymbol{\omega}$ in $\text{rad/s}$, $\mathbf{r}_{B/A}$ in $\text{m}$ ($\text{ft}$).
>
> *(Hibbeler Sec. 16.5; Meriam & Kraige Sec. 5/4)*

In 2D planar problems, the vector equation $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$ yields **two scalar equations** (the $\mathbf{i}$ and $\mathbf{j}$ components), which can solve for at most **two scalar unknowns** per rigid link (for example, $\omega_{AB}$ and $v_B$, or $\omega_3$ and $\omega_4$ on connected links) *(Hibbeler Sec. 16.5)*. Using $\boldsymbol{\omega} = \omega\mathbf{k}$ and $\mathbf{r}_{B/A} = r_x\mathbf{i} + r_y\mathbf{j}$, the cross product always expands cleanly as:

$$\boldsymbol{\omega} \times \mathbf{r}_{B/A} = (\omega\mathbf{k}) \times (r_x\mathbf{i} + r_y\mathbf{j}) = -\omega r_y\mathbf{i} + \omega r_x\mathbf{j}$$

> [!tip] Quick fact
> - **Sign convention:** Always define $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ (**tail at base point $A$, tip at target point $B$**). Reversing the arrow flips the sign of $\boldsymbol{\omega}$ *(Hibbeler Sec. 16.5)*.
> - **Right-hand cross-product check:** $\mathbf{k} \times \mathbf{i} = +\mathbf{j}$ and $\mathbf{k} \times \mathbf{j} = -\mathbf{i}$. A positive $\omega$ is counterclockwise (CCW); a negative $\omega$ is clockwise (CW).

### 3.2 Rolling without slipping and dual-radius spools

When a circular wheel, gear, or spool of outer radius $R$ rolls without slipping on a fixed flat surface, the material point $C$ in contact with the ground has **zero instantaneous velocity** ($\mathbf{v}_C = \mathbf{0}$) *(Hibbeler Sec. 16.5; Meriam & Kraige Sec. 5/4)*. Applying the relative-velocity equation from $C$ to any point $P$ on the rolling body gives:

$$\mathbf{v}_P = \mathbf{0} + \boldsymbol{\omega} \times \mathbf{r}_{P/C}$$

For a wheel rolling to the right ($\boldsymbol{\omega} = -\omega\mathbf{k}$):
- At the center $G$ ($\mathbf{r}_{G/C} = R\mathbf{j}$): $v_G = \omega R$ to the right.
- At the top rim point $T$ ($\mathbf{r}_{T/C} = 2R\mathbf{j}$): $v_T = 2\omega R = 2v_G$ to the right.
- At a rim point at angle $\phi$ measured around the rim from bottom contact $C$: the chord distance is $r_{P/C} = 2R\sin(\phi/2)$, so $v_P = 2v_G\sin(\phi/2)$ *(Meriam & Kraige Sec. 5/4)*.

For a **dual-radius spool** (outer radius $R$, inner hub radius $r$) rolling without slipping on a flat floor while a horizontal cord is pulled off the inner hub, the no-slip condition at $C$ fixes the velocity of **every** point on the vertical diameter to vary linearly with height above the floor: $v(y) = \omega y$ *(Hibbeler Sec. 16.5)*. Pulling the cord horizontally to the right from the **bottom** of the inner hub (height $y_P = R - r > 0$) still causes the spool to roll **to the right** (clockwise), with $\omega = v_P/(R - r)$ and $v_G = v_P \frac{R}{R - r} > v_P$. The spool center therefore moves faster than the cord.

![[dyn-pk-03-relative-velocity-decomposition.webp|480]]
*(a) Four-bar linkage velocity vectors solved by Cartesian relative-velocity equations (Example 4). (b) Dual-radius spool rolling without slipping under horizontal bottom pull vs. top pull (Example 5). Basis: Hibbeler Sec. 16.5.*

> [!example] Worked Example 4. Four-bar linkage velocity by Cartesian relative vectors (Hibbeler Sec. 16.5)
> In a planar four-bar linkage, fixed pivots are located at $O_2 = (0, 0)$ and $O_4 = (0.70, 0.20)\ \text{m}$. At the instant shown, pin $A$ is at $(0, 0.30)\ \text{m}$ and pin $B$ is at $(0.40, 0.60)\ \text{m}$, giving link lengths $L_2 = 0.30\ \text{m}$, $L_3 = 0.50\ \text{m}$, and $L_4 = 0.50\ \text{m}$. Crank $O_2 A$ rotates clockwise at $\omega_2 = 10.0\ \text{rad/s}$. Determine the angular velocities $\omega_3$ (coupler $AB$) and $\omega_4$ (rocker $O_4 B$) and the velocity $\mathbf{v}_B$ of pin $B$.
>
> **Basis:** Standard Cartesian frame ($+x$ right, $+y$ up, $+\mathbf{k}$ CCW). All links are rigid.
>
> **Step 1. Velocity of pin $A$ from fixed-axis rotation of crank $O_2 A$:**
> $$\mathbf{r}_{A/O_2} = 0.30\mathbf{j}\ \text{m}, \qquad \boldsymbol{\omega}_2 = -10.0\mathbf{k}\ \text{rad/s}$$
> $$\mathbf{v}_A = \boldsymbol{\omega}_2 \times \mathbf{r}_{A/O_2} = (-10.0\mathbf{k}\ \text{rad/s}) \times (0.30\mathbf{j}\ \text{m}) = 3.00\mathbf{i}\ \text{m/s}$$
>
> **Step 2. Position vectors for coupler $AB$ and rocker $O_4 B$:**
> $$\mathbf{r}_{B/A} = (0.40 - 0)\mathbf{i} + (0.60 - 0.30)\mathbf{j} = (0.40\mathbf{i} + 0.30\mathbf{j})\ \text{m}$$
> $$\mathbf{r}_{B/O_4} = (0.40 - 0.70)\mathbf{i} + (0.60 - 0.20)\mathbf{j} = (-0.30\mathbf{i} + 0.40\mathbf{j})\ \text{m}$$
>
> **Step 3. Express $\mathbf{v}_B$ from both links and equate $\mathbf{i}$ and $\mathbf{j}$ components:**
> From rocker $O_4 B$ (fixed-axis rotation about $O_4$):
> $$\mathbf{v}_B = \boldsymbol{\omega}_4 \times \mathbf{r}_{B/O_4} = (\omega_4\mathbf{k}) \times (-0.30\mathbf{i} + 0.40\mathbf{j}) = -0.40\omega_4\mathbf{i} - 0.30\omega_4\mathbf{j}$$
> From coupler $AB$ (relative to $A$):
> $$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}_3 \times \mathbf{r}_{B/A} = 3.00\mathbf{i} + (\omega_3\mathbf{k}) \times (0.40\mathbf{i} + 0.30\mathbf{j}) = (3.00 - 0.30\omega_3)\mathbf{i} + 0.40\omega_3\mathbf{j}$$
> Equating $\mathbf{i}$ and $\mathbf{j}$ components:
> $$\mathbf{i}: \quad 3.00 - 0.30\omega_3 = -0.40\omega_4$$
> $$\mathbf{j}: \quad 0.40\omega_3 = -0.30\omega_4 \implies \omega_3 = -0.75\omega_4$$
>
> **Step 4. Solve for $\omega_4$, $\omega_3$, and $\mathbf{v}_B$:**
> Substituting $\omega_3 = -0.75\omega_4$ into the $\mathbf{i}$-equation:
> $$3.00 - 0.30(-0.75\omega_4) = -0.40\omega_4 \implies 3.00 + 0.225\omega_4 = -0.40\omega_4$$
> $$0.625\omega_4 = -3.00 \implies \omega_4 = -4.800\ \text{rad/s}\quad (4.80\ \text{rad/s CW})$$
> $$\omega_3 = -0.75(-4.800\ \text{rad/s}) = +3.600\ \text{rad/s}\quad (3.60\ \text{rad/s CCW})$$
> $$\mathbf{v}_B = -0.40(-4.800)\mathbf{i} - 0.30(-4.800)\mathbf{j} = (1.920\mathbf{i} + 1.440\mathbf{j})\ \text{m/s}$$
> $$v_B = \sqrt{(1.920\ \text{m/s})^2 + (1.440\ \text{m/s})^2} = 2.400\ \text{m/s}$$
>
> > [!success] Answer
> > $\omega_3 = 3.60\ \text{rad/s}$ CCW, $\omega_4 = 4.80\ \text{rad/s}$ CW, and $\mathbf{v}_B = 1.92\mathbf{i} + 1.44\mathbf{j}\ \text{m/s}$ ($v_B = 2.40\ \text{m/s}$).

> [!example] Worked Example 5. Dual-radius spool rolling without slipping (Hibbeler Sec. 16.5)
> A heavy cable spool of outer radius $R = 0.30\ \text{m}$ and inner hub radius $r = 0.15\ \text{m}$ rolls without slipping on a horizontal floor. Determine the angular velocity $\omega$ and center velocity $v_G$ of the spool when a horizontal cord wound on the inner hub is pulled to the right at $1.20\ \text{m/s}$ from (a) the bottom of the inner hub (point $P$) and (b) the top of the inner hub (point $Q$).
>
> **Basis:** Pure rolling without slipping on stationary floor, so bottom contact point $C$ has $\mathbf{v}_C = \mathbf{0}$. Positive $x$ is to the right; clockwise rotation ($\boldsymbol{\omega} = -\omega\mathbf{k}$) corresponds to rolling right.
>
> **Step 1. Case (a): cord pulled right from bottom of inner hub ($P$):**
> Point $P$ lies at height $y_P = R - r = 0.30\ \text{m} - 0.15\ \text{m} = 0.15\ \text{m}$ above contact point $C$:
> $$v_P = \omega (R - r) \implies \omega = \frac{v_P}{R - r} = \frac{1.20\ \text{m/s}}{0.15\ \text{m}} = 8.000\ \text{rad/s}\ (\text{CW})$$
> $$v_G = \omega R = (8.000\ \text{rad/s})(0.30\ \text{m}) = 2.400\ \text{m/s}\ (\text{right})$$
>
> **Step 2. Case (b): cord pulled right from top of inner hub ($Q$):**
> Point $Q$ lies at height $y_Q = R + r = 0.30\ \text{m} + 0.15\ \text{m} = 0.45\ \text{m}$ above contact point $C$:
> $$v_Q = \omega (R + r) \implies \omega = \frac{v_Q}{R + r} = \frac{1.20\ \text{m/s}}{0.45\ \text{m}} = 2.667\ \text{rad/s}\ (\text{CW})$$
> $$v_G = \omega R = (2.667\ \text{rad/s})(0.30\ \text{m}) = 0.800\ \text{m/s}\ (\text{right})$$
>
> > [!success] Answer
> > (a) Bottom pull: $\omega = 8.00\ \text{rad/s}$ CW and $v_G = 2.40\ \text{m/s}$ right (spool winds up the cord and moves faster than the pull). (b) Top pull: $\omega = 2.67\ \text{rad/s}$ CW and $v_G = 0.800\ \text{m/s}$ right (cord unwinds).

## 4. Instantaneous center of zero velocity (IC)

### 4.1 Physical meaning and the four geometric location rules

In Section 3, we decomposed $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$ about any convenient point $A$. Suppose instead we search the plane of motion for a special point **IC** (either on the body itself or on an imaginary rigid extension of the body) whose instantaneous velocity happens to be **zero** ($\mathbf{v}_{\text{IC}} = \mathbf{0}$). As long as $\omega \neq 0$, such a point always exists and is unique at that instant *(Hibbeler Sec. 16.6; Meriam & Kraige Sec. 5/5)*.

Why does this simplify velocity analysis? Setting $\mathbf{v}_A = \mathbf{v}_{\text{IC}} = \mathbf{0}$ reduces the relative-velocity equation to **pure rotation about the IC**:

$$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}_{P/\text{IC}}, \qquad v_P = \omega\,r_{P/\text{IC}}$$

Every particle $P$ on the body has a velocity magnitude strictly proportional to its distance from the IC and a direction strictly perpendicular to the radial line from the IC to $P$ *(Hibbeler Sec. 16.6; Beer et al. Sec. 15.7)*.

> [!info] Instantaneous Center of Zero Velocity (IC)
> The **Instantaneous Center of Zero Velocity (IC)** is the unique point in the plane of motion (on the body or its rigid extension) that has zero instantaneous linear velocity at the given instant.
>
> Velocity field about the IC:
> $$\omega = \frac{v_A}{r_{A/\text{IC}}} = \frac{v_B}{r_{B/\text{IC}}} = \frac{v_P}{r_{P/\text{IC}}}$$
>
> Units: $v$ in $\text{m/s}$, $r$ in $\text{m}$, $\omega$ in $\text{rad/s}$.
>
> *(Hibbeler Sec. 16.6; Meriam & Kraige Sec. 5/5)*

Four geometric rules locate the IC in every board-exam problem *(Hibbeler Sec. 16.6; Meriam & Kraige Sec. 5/5)*:

1. **Two non-parallel known velocity directions ($\mathbf{v}_A$ and $\mathbf{v}_B$):** Draw a line perpendicular to $\mathbf{v}_A$ through $A$ and a line perpendicular to $\mathbf{v}_B$ through $B$. Their intersection is the IC.
2. **Two parallel velocities ($\mathbf{v}_A \parallel \mathbf{v}_B$) perpendicular to line $AB$:** Draw a straight line connecting the tips of the velocity vectors $\mathbf{v}_A$ and $\mathbf{v}_B$. Its intersection with line $AB$ (or the extension of $AB$) is the IC. By similar triangles:
   - If $\mathbf{v}_A$ and $\mathbf{v}_B$ point in **opposite** directions, the IC lies **between** $A$ and $B$.
   - If $\mathbf{v}_A$ and $\mathbf{v}_B$ point in the **same** direction with $v_A \neq v_B$, the IC lies **outside** segment $AB$, on the side of the smaller velocity.
   - If $\mathbf{v}_A = \mathbf{v}_B$ (same magnitude and direction), the tip line is parallel to $AB$: the IC lies at infinity and $\omega = 0$ (instantaneous translation).
3. **Pure rolling without slipping on a fixed surface:** The contact point $C$ has zero velocity relative to the ground, so $C$ is the IC directly.
4. **Known velocity $\mathbf{v}_A$ and known angular velocity $\boldsymbol{\omega}$:** Draw a line through $A$ perpendicular to $\mathbf{v}_A$ and measure distance $r_{A/\text{IC}} = v_A / |\omega|$ to the side that makes $\boldsymbol{\omega} \times \mathbf{r}_{A/\text{IC}}$ match the direction of $\mathbf{v}_A$.

> [!warning] The IC applies to velocity only, not acceleration
> Because the IC continuously changes its physical location from one instant to the next, the material particle currently passing through the IC has $\mathbf{v}_{\text{IC}} = \mathbf{0}$ but generally has a **nonzero acceleration** ($\mathbf{a}_{\text{IC}} \neq \mathbf{0}$). Never set $\mathbf{a}_{\text{IC}} = \mathbf{0}$ in a relative-acceleration equation *(Hibbeler Sec. 16.6 to 16.7; Meriam & Kraige Sec. 5/5)*.

### 4.2 Centrodes and the Aronhold-Kennedy theorem

As the rigid body moves, the locus of successive IC positions in the fixed plane is called the **space centrode**, while the locus of those same points traced on the moving body is the **body centrode**. At every instant, the body centrode rolls without slipping on the space centrode *(Beer et al. Sec. 15.7; Meriam & Kraige Sec. 5/5)*. For a wheel rolling on flat ground, the space centrode is the flat ground line and the body centrode is the wheel's outer circumference.

When analyzing a **multi-link mechanism** with $n$ links (including ground link 1), each pair of links $i$ and $j$ shares a relative instantaneous center $I_{ij}$ where both links have the same absolute velocity. The total number of instantaneous centers is *(Meriam & Kraige Sec. 5/5; see also [[Position, Velocity and Acceleration Analysis]])*:

$$N = \frac{n(n - 1)}{2}$$

A four-bar or slider-crank mechanism ($n = 4$) has $N = 6$ centers; a six-bar ($n = 6$) has $15$. To find centers that are not obvious pin joints or sliding joints, apply the **Aronhold-Kennedy theorem of three centers**: for any three rigid bodies $i, j, k$ in planar motion, their three instantaneous centers $I_{ij}$, $I_{jk}$, and $I_{ik}$ are **collinear** *(Beer et al. Sec. 15.7)*. Once $I_{ij}$ is located between two moving links $i$ and $j$ whose ground centers are $I_{1i}$ and $I_{1j}$, equating the velocity of $I_{ij}$ on both links gives the angular-velocity ratio immediately:

$$\frac{\omega_j}{\omega_i} = \frac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$$

Links $i$ and $j$ rotate in the **same sense** if $I_{ij}$ lies outside segment $I_{1i}I_{1j}$, and in **opposite senses** if $I_{ij}$ lies between them.

![[dyn-pk-04-instantaneous-center-rules.webp|480]]
*The four geometric rules for locating the Instantaneous Center of Zero Velocity: (a) intersecting perpendiculars on a slider-crank (Example 6), (b) parallel opposite velocities on a gear between moving racks (Example 7), (c) pure rolling contact, and (d) known $\mathbf{v}_A$ and $\boldsymbol{\omega}$. Basis: Hibbeler Sec. 16.6.*

> [!tip] Quick fact
> - For a **four-bar linkage** ($n=4$, $N=6$): the coupler IC $I_{13}$ is the intersection of the two side-link lines $O_2 A$ and $O_4 B$.
> - For a **slider-crank** ($n=4$, $N=6$): the connecting-rod IC is the intersection of the extended crank line $OA$ and the line through piston $B$ perpendicular to the cylinder axis *(Hibbeler Sec. 16.6)*.

> [!example] Worked Example 6. Slider-crank velocity and midpoint speed by Instantaneous Center (Hibbeler Sec. 16.6)
> In a slider-crank mechanism, crank $OA$ of length $r = 0.15\ \text{m}$ rotates counterclockwise at constant $\omega_{OA} = 12.0\ \text{rad/s}$. Connecting rod $AB$ has length $L = 0.45\ \text{m}$, and piston $B$ slides horizontally along the $x$-axis. At the instant $\theta = 60^\circ$ above the positive $x$-axis, use the Instantaneous Center method to find (a) the angular velocity $\omega_{AB}$ of the connecting rod, (b) the piston velocity $v_B$, and (c) the speed $v_G$ of the connecting-rod midpoint $G$.
>
> **Basis:** Origin at crank pivot $O$; $+x$ along cylinder axis to the right, $+y$ upward.
>
> **Step 1. Link coordinates and pin $A$ speed:**
> $$x_A = r\cos 60^\circ = (0.15\ \text{m})(0.5000) = 0.0750\ \text{m}$$
> $$y_A = r\sin 60^\circ = (0.15\ \text{m})(0.8660) = 0.1299\ \text{m}$$
> $$\sin\phi = \frac{y_A}{L} = \frac{0.1299\ \text{m}}{0.45\ \text{m}} = 0.2887 \implies \phi = 16.78^\circ$$
> $$x_B = x_A + L\cos\phi = 0.0750\ \text{m} + (0.45\ \text{m})\cos 16.78^\circ = 0.5058\ \text{m}$$
> $$v_A = r\omega_{OA} = (0.15\ \text{m})(12.0\ \text{rad/s}) = 1.800\ \text{m/s}$$
>
> **Step 2. Locate the IC of connecting rod $AB$ (Rule 1):**
> The perpendicular to $\mathbf{v}_A$ extends along crank line $OA$ ($y = x\tan 60^\circ$). The perpendicular to horizontal $\mathbf{v}_B$ is the vertical line $x = x_B = 0.5058\ \text{m}$. Their intersection gives the IC:
> $$x_{\text{IC}} = 0.5058\ \text{m}, \qquad y_{\text{IC}} = x_B\tan 60^\circ = (0.5058\ \text{m})(1.7321) = 0.8761\ \text{m}$$
> $$r_{A/\text{IC}} = \sqrt{(x_{\text{IC}} - x_A)^2 + (y_{\text{IC}} - y_A)^2} = \sqrt{(0.4308\ \text{m})^2 + (0.7462\ \text{m})^2} = 0.8617\ \text{m}$$
> $$r_{B/\text{IC}} = y_{\text{IC}} = 0.8761\ \text{m}$$
>
> **Step 3. Compute $\omega_{AB}$ and $v_B$:**
> Because $\mathbf{v}_A$ points up-and-left while the IC lies up-and-right of $A$, rod $AB$ rotates **clockwise** about the IC:
> $$\omega_{AB} = \frac{v_A}{r_{A/\text{IC}}} = \frac{1.800\ \text{m/s}}{0.8617\ \text{m}} = 2.089\ \text{rad/s}\ (\text{CW})$$
> $$v_B = \omega_{AB}\,r_{B/\text{IC}} = (2.089\ \text{rad/s})(0.8761\ \text{m}) = 1.830\ \text{m/s}\ (\text{left})$$
>
> **Step 4. Midpoint $G$ speed directly from its distance to the IC:**
> $$x_G = \frac{x_A + x_B}{2} = \frac{0.0750 + 0.5058}{2} = 0.2904\ \text{m}, \qquad y_G = \frac{y_A}{2} = 0.0650\ \text{m}$$
> $$r_{G/\text{IC}} = \sqrt{(0.5058 - 0.2904)^2 + (0.8761 - 0.0650)^2} = \sqrt{(0.2154)^2 + (0.8111)^2} = 0.8393\ \text{m}$$
> $$v_G = \omega_{AB}\,r_{G/\text{IC}} = (2.089\ \text{rad/s})(0.8393\ \text{m}) = 1.753\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $\omega_{AB} = 2.09\ \text{rad/s}$ CW; (b) $v_B = 1.83\ \text{m/s}$ to the left; (c) $v_G = 1.75\ \text{m/s}$.

> [!example] Worked Example 7. Gear meshing between two moving racks (Hibbeler Sec. 16.6)
> A spur gear of pitch radius $R = 0.16\ \text{m}$ meshes without slipping with two parallel horizontal racks. The top rack moves to the right at $v_A = 3.0\ \text{m/s}$, and the bottom rack moves to the left at $v_B = 1.8\ \text{m/s}$. Using the Instantaneous Center method, find the angular velocity $\omega$ of the gear and the velocity $v_G$ of its center $G$.
>
> **Basis:** Parallel opposite velocities at top contact $A$ and bottom contact $B$ separated by diameter $2R = 0.32\ \text{m}$ (IC Rule 2).
>
> **Step 1. Locate the IC between $A$ and $B$ by similar triangles:**
> Let $d$ be the vertical distance from top point $A$ down to the IC; then the distance from bottom point $B$ up to the IC is $2R - d = 0.32\ \text{m} - d$.
> $$\frac{v_A}{d} = \frac{|v_B|}{2R - d} \implies \frac{3.0\ \text{m/s}}{d} = \frac{1.8\ \text{m/s}}{0.32\ \text{m} - d}$$
> $$3.0(0.32 - d) = 1.8d \implies 0.96 = 4.8d \implies d = 0.2000\ \text{m}$$
>
> **Step 2. Angular velocity $\omega$ and center velocity $v_G$:**
> Since top point $A$ moves right and bottom point $B$ moves left, the gear rotates **clockwise**:
> $$\omega = \frac{v_A}{d} = \frac{3.0\ \text{m/s}}{0.2000\ \text{m}} = 15.00\ \text{rad/s}\ (\text{CW})$$
> Center $G$ lies at distance $R = 0.16\ \text{m}$ below $A$, so $G$ is $d - R = 0.2000 - 0.1600 = 0.0400\ \text{m}$ **above** the IC. With CW rotation, a point above the IC moves to the right:
> $$v_G = \omega (d - R) = (15.00\ \text{rad/s})(0.0400\ \text{m}) = 0.600\ \text{m/s}\ (\text{right})$$
>
> *Sanity check:* For any disk with opposite boundary velocities $v_A$ and $v_B$ along parallel tangents, the center velocity is always the algebraic average: $v_G = \frac{v_A + v_B}{2} = \frac{3.0 + (-1.8)}{2} = +0.600\ \text{m/s}$, and $\omega = \frac{v_A - v_B}{2R} = \frac{3.0 - (-1.8)}{0.32} = 15.00\ \text{rad/s}$.
>
> > [!success] Answer
> > $\omega = 15.0\ \text{rad/s}$ CW and $v_G = 0.600\ \text{m/s}$ to the right.

## 5. Relative-acceleration analysis using translating reference frames

### 5.1 Deriving the relative-acceleration equation

Velocity analysis finds $\boldsymbol{\omega}$ for every link. To find angular accelerations $\boldsymbol{\alpha}$ and linear accelerations $\mathbf{a}_B$, differentiate the translating-frame relative-velocity equation $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$ with respect to time using the product rule *(Hibbeler Sec. 16.7; Meriam & Kraige Sec. 5/6)*:

$$\mathbf{a}_B = \mathbf{a}_A + \frac{d\boldsymbol{\omega}}{dt} \times \mathbf{r}_{B/A} + \boldsymbol{\omega} \times \frac{d\mathbf{r}_{B/A}}{dt}$$

Since $d\boldsymbol{\omega}/dt = \boldsymbol{\alpha}$ and $d\mathbf{r}_{B/A}/dt = \mathbf{v}_{B/A} = \boldsymbol{\omega} \times \mathbf{r}_{B/A}$, substituting gives the **relative-acceleration equation** for two points $A$ and $B$ on the same rigid body:

$$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} + \boldsymbol{\omega} \times (\boldsymbol{\omega} \times \mathbf{r}_{B/A})$$

In planar motion ($\boldsymbol{\omega} = \omega\mathbf{k}$, $\boldsymbol{\alpha} = \alpha\mathbf{k}$, and $\mathbf{r}_{B/A}$ in the $x$-$y$ plane), $\boldsymbol{\omega} \times (\boldsymbol{\omega} \times \mathbf{r}_{B/A}) = -\omega^2 \mathbf{r}_{B/A}$. That gives the working planar form *(Hibbeler Sec. 16.7; Beer et al. Sec. 15.8)*:

$$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} - \omega^2 \mathbf{r}_{B/A}$$

> [!info] Tangential and normal relative acceleration
> On a single rigid link in planar motion, the relative acceleration $\mathbf{a}_{B/A}$ splits into two mutually perpendicular components:
>
> - **Tangential component:** $(\mathbf{a}_{B/A})_t = \boldsymbol{\alpha} \times \mathbf{r}_{B/A}$, magnitude $\alpha r_{B/A}$, perpendicular to line $AB$ in the sense of $\boldsymbol{\alpha}$.
> - **Normal (centripetal) component:** $(\mathbf{a}_{B/A})_n = -\omega^2 \mathbf{r}_{B/A}$, magnitude $\omega^2 r_{B/A}$, **always directed from $B$ back toward base point $A$** regardless of whether $\boldsymbol{\omega}$ is CW or CCW.
>
> *(Hibbeler Sec. 16.7; Meriam & Kraige Sec. 5/6)*

Because $\omega^2$ enters the normal term, **you must complete the velocity analysis (to obtain $\omega$ of every link) before starting the acceleration analysis**. Notice also that if base point $A$ or target point $B$ moves along a **curved** path (for example, a pin on a rotating crank or rocker), its absolute acceleration $\mathbf{a}_B$ has both a tangential component $a_{B,t}$ and a normal component $a_{B,n} = v_B^2/\rho_B$ toward its path's center of curvature *(Hibbeler Sec. 16.7)*.

> [!tip] Quick fact
> In Cartesian components with $\mathbf{r}_{B/A} = r_x\mathbf{i} + r_y\mathbf{j}$, the planar relative-acceleration equation expands directly to:
> $a_{Bx} = a_{Ax} - \alpha r_y - \omega^2 r_x$ and $a_{By} = a_{Ay} + \alpha r_x - \omega^2 r_y$.
> Writing this out avoids sign mistakes in $\boldsymbol{\alpha} \times \mathbf{r}_{B/A}$ *(Hibbeler Sec. 16.7)*.

### 5.2 Acceleration of the contact point in rolling without slipping

Consider a wheel of radius $R$ rolling without slipping to the right on a flat surface, with center acceleration $\mathbf{a}_G = a_G\mathbf{i} = R\alpha\mathbf{i}$, angular velocity $\boldsymbol{\omega} = -\omega\mathbf{k}$, and angular acceleration $\boldsymbol{\alpha} = -\alpha\mathbf{k}$. Applying the relative-acceleration equation from center $G$ to the bottom contact point $C$ ($\mathbf{r}_{C/G} = -R\mathbf{j}$) gives *(Hibbeler Sec. 16.7; Meriam & Kraige Sec. 5/6)*:

$$\mathbf{a}_C = \mathbf{a}_G + (-\alpha\mathbf{k}) \times (-R\mathbf{j}) - \omega^2(-R\mathbf{j}) = (R\alpha - R\alpha)\mathbf{i} + R\omega^2\mathbf{j} = R\omega^2\mathbf{j}$$

The horizontal acceleration of the contact point is zero (no slip along the surface), **but its vertical acceleration is $R\omega^2$ straight upward toward center $G$**. Physically, the rim point $C$ approaches the ground vertically, comes to an instantaneous stop at the cusp of its cycloid path, and immediately accelerates straight back up off the ground. This proves mathematically why the IC has zero velocity yet nonzero acceleration.

When a wheel of radius $R$ rolls without slipping along a **curved** stationary track of radius of curvature $\rho$, the center $G$ travels along a circular path of radius $\rho_G = \rho - R$ (inside a concave track) or $\rho_G = \rho + R$ (outside a convex track). Therefore, $G$ has **both** a tangential acceleration $a_{G,t} = R\alpha$ parallel to the track and a normal acceleration $a_{G,n} = v_G^2 / \rho_G$ perpendicular to the track toward the track's center of curvature *(Meriam & Kraige Sec. 5/6; Hibbeler Sec. 16.7)*.

![[dyn-pk-05-relative-acceleration-rolling.webp|480]]
*(a) Rigid-link relative acceleration components $(\mathbf{a}_{B/A})_t$ and $(\mathbf{a}_{B/A})_n$. (b) Acceleration vectors at points $C$, $G$, $T$, and $D$ on a rolling wheel, showing $\mathbf{a}_C = R\omega^2\mathbf{j} \neq \mathbf{0}$ (Example 9). Basis: Hibbeler Sec. 16.7.*

> [!example] Worked Example 8. Slider-crank angular and piston acceleration (Hibbeler Sec. 16.7)
> Continue the slider-crank mechanism of Worked Example 6: crank $OA$ ($r = 0.15\ \text{m}$) rotates CCW at constant $\omega_{OA} = 12.0\ \text{rad/s}$ ($\alpha_{OA} = 0$), connecting rod $AB$ has length $L = 0.45\ \text{m}$, and $\theta = 60^\circ$. Using $\omega_{AB} = -2.0889\ \text{rad/s}$ (CW) and $\mathbf{r}_{B/A} = (0.4308\mathbf{i} - 0.1299\mathbf{j})\ \text{m}$ from Example 6, determine the angular acceleration $\alpha_{AB}$ of the connecting rod and the acceleration $a_B$ of piston $B$.
>
> **Basis:** Standard Cartesian frame ($+x$ right, $+y$ up, $+\mathbf{k}$ CCW). Piston $B$ is constrained to horizontal rectilinear motion ($\mathbf{a}_B = a_B\mathbf{i}$).
>
> **Step 1. Acceleration of crank pin $A$ ($\alpha_{OA} = 0$, purely centripetal toward $O$):**
> $$\mathbf{r}_A = (0.0750\mathbf{i} + 0.1299\mathbf{j})\ \text{m}$$
> $$\mathbf{a}_A = -\omega_{OA}^2 \mathbf{r}_A = -(12.0\ \text{rad/s})^2 (0.0750\mathbf{i} + 0.1299\mathbf{j})\ \text{m} = (-10.80\mathbf{i} - 18.71\mathbf{j})\ \text{m/s}^2$$
>
> **Step 2. Set up the relative-acceleration equation for connecting rod $AB$:**
> $$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha}_{AB} \times \mathbf{r}_{B/A} - \omega_{AB}^2 \mathbf{r}_{B/A}$$
> $$a_B\mathbf{i} = (-10.80\mathbf{i} - 18.71\mathbf{j}) + (\alpha_{AB}\mathbf{k}) \times (0.4308\mathbf{i} - 0.1299\mathbf{j}) - (-2.0889)^2(0.4308\mathbf{i} - 0.1299\mathbf{j})$$
> Note that $\omega_{AB}^2 = 4.3635\ \text{rad}^2/\text{s}^2$, so $-\omega_{AB}^2\mathbf{r}_{B/A} = (-1.880\mathbf{i} + 0.5668\mathbf{j})\ \text{m/s}^2$, and $(\alpha_{AB}\mathbf{k}) \times (0.4308\mathbf{i} - 0.1299\mathbf{j}) = 0.1299\alpha_{AB}\mathbf{i} + 0.4308\alpha_{AB}\mathbf{j}$.
>
> **Step 3. Solve the $\mathbf{j}$-component for $\alpha_{AB}$, then the $\mathbf{i}$-component for $a_B$:**
> $$\mathbf{j}: \quad 0 = -18.706 + 0.4308\alpha_{AB} + 0.5668$$
> $$0.4308\alpha_{AB} = 18.139 \implies \alpha_{AB} = +42.10\ \text{rad/s}^2\ (\text{CCW})$$
> $$\mathbf{i}: \quad a_B = -10.800 + 0.1299(42.102) - 1.880 = -10.800 + 5.469 - 1.880 = -7.211\ \text{m/s}^2$$
>
> > [!success] Answer
> > $\alpha_{AB} = 42.1\ \text{rad/s}^2$ CCW and $a_B = 7.21\ \text{m/s}^2$ to the left.

> [!example] Worked Example 9. Accelerations on a rolling wheel (Hibbeler Sec. 16.7)
> A wheel of radius $R = 0.40\ \text{m}$ rolls to the right without slipping along a flat horizontal road. At the instant shown, its center $G$ has velocity $v_G = 4.0\ \text{m/s}$ to the right and acceleration $a_G = 2.4\ \text{m/s}^2$ to the right. Determine the acceleration vectors and magnitudes of (a) the bottom contact point $C$, (b) the top rim point $T$, and (c) the leading horizontal rim point $D$ (at the right end of the horizontal diameter).
>
> **Basis:** Pure rolling on flat ground: $\boldsymbol{\omega} = -(v_G/R)\mathbf{k}$ and $\boldsymbol{\alpha} = -(a_G/R)\mathbf{k}$.
>
> **Step 1. Angular velocity and angular acceleration of the wheel:**
> $$\omega = \frac{v_G}{R} = \frac{4.0\ \text{m/s}}{0.40\ \text{m}} = 10.00\ \text{rad/s}\ (\text{CW}, \boldsymbol{\omega} = -10.0\mathbf{k}\ \text{rad/s})$$
> $$\alpha = \frac{a_G}{R} = \frac{2.4\ \text{m/s}^2}{0.40\ \text{m}} = 6.000\ \text{rad/s}^2\ (\text{CW}, \boldsymbol{\alpha} = -6.00\mathbf{k}\ \text{rad/s}^2)$$
>
> **Step 2. Part (a): bottom contact point $C$ ($\mathbf{r}_{C/G} = -0.40\mathbf{j}\ \text{m}$):**
> $$\mathbf{a}_C = 2.4\mathbf{i} + (-6.00\mathbf{k}) \times (-0.40\mathbf{j}) - (10.0)^2(-0.40\mathbf{j})$$
> $$\mathbf{a}_C = (2.4 - 2.4)\mathbf{i} + 40.0\mathbf{j} = 40.0\mathbf{j}\ \text{m/s}^2$$
>
> **Step 3. Part (b): top rim point $T$ ($\mathbf{r}_{T/G} = +0.40\mathbf{j}\ \text{m}$):**
> $$\mathbf{a}_T = 2.4\mathbf{i} + (-6.00\mathbf{k}) \times (0.40\mathbf{j}) - (10.0)^2(0.40\mathbf{j})$$
> $$\mathbf{a}_T = (2.4 + 2.4)\mathbf{i} - 40.0\mathbf{j} = (4.80\mathbf{i} - 40.0\mathbf{j})\ \text{m/s}^2$$
> $$a_T = \sqrt{(4.80\ \text{m/s}^2)^2 + (-40.0\ \text{m/s}^2)^2} = 40.29\ \text{m/s}^2$$
>
> **Step 4. Part (c): leading horizontal rim point $D$ ($\mathbf{r}_{D/G} = +0.40\mathbf{i}\ \text{m}$):**
> $$\mathbf{a}_D = 2.4\mathbf{i} + (-6.00\mathbf{k}) \times (0.40\mathbf{i}) - (10.0)^2(0.40\mathbf{i})$$
> $$\mathbf{a}_D = (2.4 - 40.0)\mathbf{i} - 2.4\mathbf{j} = (-37.60\mathbf{i} - 2.40\mathbf{j})\ \text{m/s}^2$$
> $$a_D = \sqrt{(-37.60\ \text{m/s}^2)^2 + (-2.40\ \text{m/s}^2)^2} = 37.68\ \text{m/s}^2$$
>
> > [!success] Answer
> > (a) $\mathbf{a}_C = 40.0\mathbf{j}\ \text{m/s}^2$ (straight upward); (b) $\mathbf{a}_T = 4.80\mathbf{i} - 40.0\mathbf{j}\ \text{m/s}^2$ ($40.3\ \text{m/s}^2$); (c) $\mathbf{a}_D = -37.6\mathbf{i} - 2.40\mathbf{j}\ \text{m/s}^2$ ($37.7\ \text{m/s}^2$).

## 6. Relative motion using rotating reference frames and Coriolis acceleration

### 6.1 Rotating reference frames and the transport theorem

Sections 3 and 5 assumed that points $A$ and $B$ were **fixed on the same rigid body**, so $|\mathbf{r}_{B/A}|$ stayed constant. In mechanisms with sliding contact (a collar on a rotating rod, a crank pin in a slotted rocker, or fluid moving along a rotating pump impeller), point $B$ slides **along** a rotating body $A$. Now the relative position vector $\mathbf{r}_{B/A}$ changes both its length and its direction relative to the rotating body *(Hibbeler Sec. 16.8; Meriam & Kraige Sec. 5/7)*.

To analyze this cleanly, attach a **rotating coordinate frame** ($x$-$y$ with unit vectors $\mathbf{i}, \mathbf{j}$) directly to the rotating link, spinning at angular velocity $\boldsymbol{\Omega}$ and angular acceleration $\dot{\boldsymbol{\Omega}}$ (capital $\boldsymbol{\Omega}$ denotes the frame's rotation rate, distinguishing it from any other body's $\boldsymbol{\omega}$). Because the unit vectors $\mathbf{i}$ and $\mathbf{j}$ rotate with the frame, their time derivatives measured by a fixed observer are *(Hibbeler Sec. 16.8; Beer et al. Sec. 15.10)*:

$$\frac{d\mathbf{i}}{dt} = \boldsymbol{\Omega} \times \mathbf{i}, \qquad \frac{d\mathbf{j}}{dt} = \boldsymbol{\Omega} \times \mathbf{j}$$

For any vector $\mathbf{Q} = Q_x\mathbf{i} + Q_y\mathbf{j}$ expressed in the rotating frame, applying the product rule gives the **transport theorem**:

$$\left(\frac{d\mathbf{Q}}{dt}\right)_{\text{fixed}} = \left(\frac{d\mathbf{Q}}{dt}\right)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{Q}$$

Applying the transport theorem once to $\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}$ gives the **rotating-frame velocity equation**, and applying it a second time gives the **five-term rotating-frame acceleration equation** *(Hibbeler Sec. 16.8; Meriam & Kraige Sec. 5/7)*:

$$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\Omega} \times \mathbf{r}_{B/A} + (\mathbf{v}_{B/A})_{\text{rel}}$$

$$\mathbf{a}_B = \mathbf{a}_A + \dot{\boldsymbol{\Omega}} \times \mathbf{r}_{B/A} + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}_{B/A}) + 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}} + (\mathbf{a}_{B/A})_{\text{rel}}$$

> [!info] Coriolis acceleration ($2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$)
> **Coriolis acceleration** is the cross-coupling acceleration term $\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}}$ that appears whenever a particle moves with relative velocity $(\mathbf{v}_{B/A})_{\text{rel}}$ inside a reference frame rotating at angular velocity $\boldsymbol{\Omega}$.
>
> Physically, the factor of $2$ comes from two equal effects: (1) as the frame rotates, it turns the direction of the relative velocity vector $\mathbf{v}_{\text{rel}}$ at rate $\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$; (2) as the particle moves to a new radius inside the rotating frame, the frame's own tangential speed $\Omega r$ changes at an equal rate $\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$.
>
> Direction rule: in planar motion, $\mathbf{a}_{\text{Cor}}$ has magnitude $2\Omega v_{\text{rel}}$ and points along the vector obtained by rotating $\mathbf{v}_{\text{rel}}$ by **$90^\circ$ in the sense of $\boldsymbol{\Omega}$**.
>
> Units: $\text{m/s}^2$ ($\text{ft/s}^2$).
>
> *(Hibbeler Sec. 16.8; Meriam & Kraige Sec. 5/7; Beer et al. Sec. 15.11)*

### 6.2 Coincident points and curved slots

Notice the first three terms of the acceleration equation: $\mathbf{a}_A + \dot{\boldsymbol{\Omega}} \times \mathbf{r}_{B/A} + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}_{B/A})$. That sum is simply the acceleration $\mathbf{a}_{B'}$ of the **coincident point** $B'$ fixed on the rotating link directly underneath the sliding pin $B$ at that instant *(Meriam & Kraige Sec. 5/7)*:

$$\mathbf{v}_B = \mathbf{v}_{B'} + \mathbf{v}_{\text{rel}}, \qquad \mathbf{a}_B = \mathbf{a}_{B'} + 2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}} + \mathbf{a}_{\text{rel}}$$

This coincident-point view also connects directly back to polar coordinates in [[Kinematics of particles]] (Section 5): when a collar slides along a straight rod pivoted at fixed $O$ ($\mathbf{a}_O = \mathbf{0}$), setting $\mathbf{u}_r$ along the rod gives $\mathbf{a}_B = (\ddot{r} - r\Omega^2)\mathbf{u}_r + (r\dot{\Omega} + 2\Omega\dot{r})\mathbf{u}_\theta$. The $2\dot{r}\dot{\theta}$ term from particle polar kinematics is the Coriolis acceleration.

When the slot or vane carved into the rotating body is **curved** with radius of curvature $\rho$ (like a curved centrifugal pump blade), the relative acceleration $(\mathbf{a}_{B/A})_{\text{rel}}$ measured by an observer riding on the rotating disk has **two** components *(Hibbeler Sec. 16.8; Meriam & Kraige Sec. 5/7)*:

$$(\mathbf{a}_{B/A})_{\text{rel}} = (\mathbf{a}_{B/A})_{\text{rel}, t} + (\mathbf{a}_{B/A})_{\text{rel}, n}, \qquad \left|(\mathbf{a}_{B/A})_{\text{rel}, n}\right| = \frac{v_{\text{rel}}^2}{\rho}$$

The relative normal component $v_{\text{rel}}^2 / \rho$ points toward the **center of curvature of the slot** at the collar's location. Forgetting this term on a curved slot is a classic board-exam error.

> [!tip] Quick fact
> - **Straight slot:** $(\mathbf{a}_{B/A})_{\text{rel}}$ lies purely along the slot axis ($\rho = \infty$, so $v_{\text{rel}}^2/\rho = 0$).
> - **Curved slot:** $(\mathbf{a}_{B/A})_{\text{rel}}$ has **both** a tangential component $\dot{v}_{\text{rel}}$ along the slot tangent and a normal component $v_{\text{rel}}^2/\rho$ toward the slot's center of curvature *(Hibbeler Sec. 16.8)*.

![[dyn-pk-06-rotating-frame-coriolis.webp|480]]
*(a) Crank $CB$ driving pin $B$ inside a straight slotted rocker $OA$ (Example 10). (b) Collar $P$ sliding along a circular-arc vane on a rotating disk, showing both Coriolis acceleration and relative normal acceleration (Example 11). Basis: Hibbeler Sec. 16.8 and Meriam & Kraige Sec. 5/7.*

> [!example] Worked Example 10. Crank pin sliding inside a slotted rocker arm (Hibbeler Sec. 16.8)
> A driving crank $CB$ of length $0.25\ \text{m}$ rotates about fixed pin $C$ at constant $\omega_{CB} = 6.0\ \text{rad/s}$ CCW ($\alpha_{CB} = 0$). Pin $B$ at the tip of the crank slides inside a straight slotted bar $OA$ pivoted at fixed pin $O$. At the instant shown, $O = (0, 0)$, $C = (0.40, 0.05)\ \text{m}$, and $B = (0.40, 0.30)\ \text{m}$ (so crank $CB$ is vertical and $OB = r_B = 0.50\ \text{m}$ at $36.87^\circ$ above horizontal). Determine the angular velocity $\Omega$ and angular acceleration $\dot{\Omega}$ of the slotted bar $OA$.
>
> **Basis:** Attach a rotating frame $(\mathbf{u}_r, \mathbf{u}_\theta)$ to slotted bar $OA$ with origin at fixed pivot $O$ ($\mathbf{v}_O = \mathbf{0}$, $\mathbf{a}_O = \mathbf{0}$). Unit vectors at this instant: $\mathbf{u}_r = 0.8\mathbf{i} + 0.6\mathbf{j}$ (along $OB$) and $\mathbf{u}_\theta = -0.6\mathbf{i} + 0.8\mathbf{j}$ (perpendicular CCW).
>
> **Step 1. Absolute velocity and acceleration of pin $B$ from crank $CB$:**
> Since $\mathbf{r}_{B/C} = 0.25\mathbf{j}\ \text{m}$ and $\alpha_{CB} = 0$:
> $$\mathbf{v}_B = (6.0\mathbf{k}\ \text{rad/s}) \times (0.25\mathbf{j}\ \text{m}) = -1.500\mathbf{i}\ \text{m/s}$$
> $$\mathbf{a}_B = -(6.0\ \text{rad/s})^2(0.25\mathbf{j}\ \text{m}) = -9.000\mathbf{j}\ \text{m/s}^2$$
>
> **Step 2. Project $\mathbf{v}_B$ onto $(\mathbf{u}_r, \mathbf{u}_\theta)$ to find $v_{\text{rel}}$ and $\Omega$:**
> $$\mathbf{v}_B = \boldsymbol{\Omega} \times \mathbf{r}_B + \mathbf{v}_{\text{rel}} = (\Omega r_B)\mathbf{u}_\theta + v_{\text{rel}}\mathbf{u}_r$$
> Taking dot products of $\mathbf{v}_B = -1.500\mathbf{i}$ with $\mathbf{u}_r$ and $\mathbf{u}_\theta$:
> $$v_{\text{rel}} = \mathbf{v}_B \cdot \mathbf{u}_r = (-1.500)(0.8) = -1.200\ \text{m/s}\quad (\text{sliding inward toward } O)$$
> $$\Omega r_B = \mathbf{v}_B \cdot \mathbf{u}_\theta = (-1.500)(-0.6) = +0.900\ \text{m/s}$$
> $$\Omega = \frac{0.900\ \text{m/s}}{0.50\ \text{m}} = +1.800\ \text{rad/s}\ (\text{CCW})$$
>
> **Step 3. Project $\mathbf{a}_B$ onto $(\mathbf{u}_r, \mathbf{u}_\theta)$ and solve for $\dot{\Omega}$ and $a_{\text{rel}}$:**
> $$\mathbf{a}_B = (a_{\text{rel}} - \Omega^2 r_B)\mathbf{u}_r + (\dot{\Omega} r_B + 2\Omega v_{\text{rel}})\mathbf{u}_\theta$$
> Projecting $\mathbf{a}_B = -9.000\mathbf{j}$:
> $$a_{B,r} = \mathbf{a}_B \cdot \mathbf{u}_r = (-9.000)(0.6) = -5.400\ \text{m/s}^2$$
> $$a_{B,\theta} = \mathbf{a}_B \cdot \mathbf{u}_\theta = (-9.000)(0.8) = -7.200\ \text{m/s}^2$$
> Computing the Coriolis term first:
> $$a_{\text{Cor}} = 2\Omega v_{\text{rel}} = 2(1.800\ \text{rad/s})(-1.200\ \text{m/s}) = -4.320\ \text{m/s}^2\ (\text{along } -\mathbf{u}_\theta)$$
> Equating $\mathbf{u}_\theta$ components gives $\dot{\Omega}$:
> $$\dot{\Omega}(0.50\ \text{m}) + (-4.320\ \text{m/s}^2) = -7.200\ \text{m/s}^2$$
> $$\dot{\Omega} = \frac{-7.200 + 4.320}{0.50} = \frac{-2.880}{0.50} = -5.760\ \text{rad/s}^2\ (\text{CW})$$
> (For completeness, the radial equation gives $a_{\text{rel}} = -5.400 + (1.800)^2(0.50) = -3.780\ \text{m/s}^2$.)
>
> > [!success] Answer
> > $\Omega = 1.80\ \text{rad/s}$ CCW and $\dot{\Omega} = 5.76\ \text{rad/s}^2$ CW.

> [!example] Worked Example 11. Collar sliding along a curved rotating vane (Hibbeler Sec. 16.8)
> A circular disk rotates CCW about its fixed center $O$ with $\Omega = 3.0\ \text{rad/s}$ and $\dot{\Omega} = 2.0\ \text{rad/s}^2$. A circular-arc slot of radius of curvature $\rho = 0.50\ \text{m}$ is cut into the disk. At the instant shown, a collar $P$ is located at $\mathbf{r}_P = 0.40\mathbf{i}\ \text{m}$ from $O$, the slot tangent at $P$ points vertically upward ($+\mathbf{j}$), and the slot's center of curvature lies to the left ($-\mathbf{i}$) of $P$. Relative to the disk, the collar moves upward along the slot at $v_{\text{rel}} = 2.0\ \text{m/s}$ and accelerates tangentially along the slot at $(a_{\text{rel}})_t = 1.5\ \text{m/s}^2$. Determine the absolute velocity $\mathbf{v}_P$ and absolute acceleration $\mathbf{a}_P$ of the collar.
>
> **Basis:** Rotating Cartesian frame $(\mathbf{i}, \mathbf{j}, \mathbf{k})$ attached to the disk with origin at fixed $O$ ($\mathbf{v}_O = \mathbf{0}$, $\mathbf{a}_O = \mathbf{0}$).
>
> **Step 1. Absolute velocity $\mathbf{v}_P$:**
> $$\mathbf{v}_P = \boldsymbol{\Omega} \times \mathbf{r}_P + \mathbf{v}_{\text{rel}} = (3.0\mathbf{k}\ \text{rad/s}) \times (0.40\mathbf{i}\ \text{m}) + 2.0\mathbf{j}\ \text{m/s}$$
> $$\mathbf{v}_P = 1.20\mathbf{j} + 2.00\mathbf{j} = 3.20\mathbf{j}\ \text{m/s}$$
>
> **Step 2. Compute each of the five acceleration terms:**
> $$\dot{\boldsymbol{\Omega}} \times \mathbf{r}_P = (2.0\mathbf{k}\ \text{rad/s}^2) \times (0.40\mathbf{i}\ \text{m}) = 0.800\mathbf{j}\ \text{m/s}^2$$
> $$\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}_P) = -(3.0\ \text{rad/s})^2(0.40\mathbf{i}\ \text{m}) = -3.600\mathbf{i}\ \text{m/s}^2$$
> $$\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}} = 2(3.0\mathbf{k}\ \text{rad/s}) \times (2.0\mathbf{j}\ \text{m/s}) = -12.00\mathbf{i}\ \text{m/s}^2$$
> $$(\mathbf{a}_{\text{rel}})_t = +1.500\mathbf{j}\ \text{m/s}^2$$
> $$(\mathbf{a}_{\text{rel}})_n = -\frac{v_{\text{rel}}^2}{\rho}\mathbf{i} = -\frac{(2.0\ \text{m/s})^2}{0.50\ \text{m}}\mathbf{i} = -8.000\mathbf{i}\ \text{m/s}^2$$
>
> **Step 3. Sum all components and compute magnitude:**
> $$\mathbf{a}_P = (-3.600 - 12.00 - 8.000)\mathbf{i} + (0.800 + 1.500)\mathbf{j} = (-23.60\mathbf{i} + 2.30\mathbf{j})\ \text{m/s}^2$$
> $$a_P = \sqrt{(-23.60\ \text{m/s}^2)^2 + (2.30\ \text{m/s}^2)^2} = 23.71\ \text{m/s}^2$$
>
> > [!success] Answer
> > $\mathbf{v}_P = 3.20\mathbf{j}\ \text{m/s}$ and $\mathbf{a}_P = -23.6\mathbf{i} + 2.30\mathbf{j}\ \text{m/s}^2$ ($a_P = 23.7\ \text{m/s}^2$).

## 7. Self-checks

> [!question]- 1. A Ferris wheel rotates at constant angular speed $\omega$, and a passenger gondola hangs vertically on a smooth pivot pin so its floor always stays level. What type of planar motion does the gondola undergo, and what is its angular velocity?
> > [!success]- Answer
> > The gondola undergoes **curvilinear translation** with $\omega_{\text{gondola}} = 0$ and $\alpha_{\text{gondola}} = 0$. Every point on the gondola traces a circle of radius $R$ congruent to the pivot pin's path and has centripetal acceleration $R\omega^2$ toward the wheel center, even though the gondola itself does not rotate.

> [!question]- 2. Two meshing gears have pitch radii $r_A = 0.10\ \text{m}$ and $r_B = 0.25\ \text{m}$. At their pitch point of contact, are their tangential accelerations equal? Are their normal accelerations equal?
> > [!success]- Answer
> > Their **tangential** accelerations are equal ($a_t = r_A\alpha_A = r_B\alpha_B$). Their **normal** accelerations are **not** equal: since $v = r_A\omega_A = r_B\omega_B$, $a_{n,A} = v^2/r_A$ is $2.5$ times larger than $a_{n,B} = v^2/r_B$.

> [!question]- 3. A wheel of radius $R$ rolls without slipping on flat ground at constant center speed $v_G = 10\ \text{m/s}$. What are the speeds of the bottom contact point, the top point, and a point on the rim at the same height as the center?
> > [!success]- Answer
> > Bottom contact point $C$: $0\ \text{m/s}$ (it is the IC). Top point $T$: $2v_G = 20\ \text{m/s}$ horizontal. Point at center height (chord distance $\sqrt{2}R$ from $C$): $\sqrt{2}v_G = 14.14\ \text{m/s}$ directed $45^\circ$ from horizontal.

> [!question]- 4. A dual-radius spool ($R = 0.40\ \text{m}$, $r = 0.20\ \text{m}$) rests on a rough floor. If you pull a horizontal cord off the **bottom** of the inner hub to the right, which way does the spool roll (assuming no slip)?
> > [!success]- Answer
> > It rolls **to the right** (clockwise) and winds the cord onto the hub. Because the pull point sits at height $R - r = 0.20\ \text{m}$ **above** the zero-velocity ground contact point $C$, moving that point right forces clockwise rotation about $C$.

> [!question]- 5. At the instant a rigid link has $\mathbf{v}_A = \mathbf{v}_B = 4.0\mathbf{i}\ \text{m/s}$ (equal and parallel velocities), where is its Instantaneous Center and what is its angular velocity $\omega$?
> > [!success]- Answer
> > The IC lies at **infinity**, and $\omega = 0$. The link is in instantaneous translation at that moment.

> [!question]- 6. A student solves a rolling-wheel acceleration problem by writing $\mathbf{a}_G = \mathbf{a}_C + \boldsymbol{\alpha} \times \mathbf{r}_{G/C} - \omega^2\mathbf{r}_{G/C}$ and setting $\mathbf{a}_C = \mathbf{0}$ because $C$ is the IC. What error did the student make?
> > [!success]- Answer
> > The IC has zero velocity ($\mathbf{v}_C = \mathbf{0}$), **not** zero acceleration. For rolling without slipping on flat ground, $\mathbf{a}_C = R\omega^2\mathbf{j}$ upward toward $G$, which cancels the $-\omega^2\mathbf{r}_{G/C} = -R\omega^2\mathbf{j}$ term and leaves $\mathbf{a}_G = R\alpha\mathbf{i}$. Setting $\mathbf{a}_C = \mathbf{0}$ falsely predicts a downward acceleration of $G$.

> [!question]- 7. A collar slides radially **inward** along a straight rod rotating **clockwise**. Which direction does the Coriolis acceleration $2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$ point?
> > [!success]- Answer
> > Rotate the inward $\mathbf{v}_{\text{rel}}$ vector by $90^\circ$ in the **clockwise** sense (the sense of $\boldsymbol{\Omega}$). For example, if the rod points right ($+\mathbf{i}$), $\mathbf{v}_{\text{rel}}$ points left ($-\mathbf{i}$), and rotating $-\mathbf{i}$ by $90^\circ$ CW points **upward** ($+\mathbf{j}$): $(-\Omega\mathbf{k}) \times (-v_{\text{rel}}\mathbf{i}) = +\Omega v_{\text{rel}}\mathbf{j}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Belt-coupled or gear-coupled fixed-axis shafts

- **Spot it:** Motor pulley, stepped drum, belt, cable, or meshing gears; asks for $\omega$, $\alpha$, load speed $v$, or rim total acceleration $a$.
- **3-Minute Steps:**
  1. Convert any $\text{rpm}$ to $\text{rad/s}$: $\omega = 2\pi N / 60$.
  2. Apply constant-$\alpha$ equations on the input shaft ($\omega_f = \omega_0 + \alpha t$, $\omega_f^2 = \omega_0^2 + 2\alpha\theta$).
  3. Match rim tangential quantities across each belt or gear mesh: $r_1\omega_1 = r_2\omega_2$ and $r_1\alpha_1 = r_2\alpha_2$.
  4. On a stepped drum, both radii share the **same** $\omega$ and $\alpha$; compute $v_C = r_{\text{inner}}\omega$ and $a = \sqrt{(r\alpha)^2 + (r\omega^2)^2}$.
- **Traps & conventions:** Never equate normal accelerations $r_1\omega_1^2 \neq r_2\omega_2^2$ across a belt or gear mesh. Never leave $\omega$ in $\text{rpm}$.
- **Sanity check:** A larger driven pulley must turn slower ($\omega_2 < \omega_1$) by the exact radius ratio $r_1/r_2$.

### Pattern 2: Sliding ladder or hydraulic boom (absolute motion)

- **Spot it:** Single rod sliding against perpendicular walls, or single cylinder pivoting a boom; asks for $\omega = \dot{\theta}$ and $\alpha = \ddot{\theta}$ at a given angle $\theta$.
- **3-Minute Steps:**
  1. Write the exact geometric link: $x = L\cos\theta$, $y = L\sin\theta$, or $s^2 = a^2 + b^2 - 2ab\cos\theta$.
  2. Differentiate once symbolically with respect to $t$; substitute $\theta$ and known speed to get $\dot{\theta}$.
  3. Differentiate a second time symbolically (keep the $\dot{\theta}^2$ term!); substitute $\theta$, $\dot{\theta}$, and known acceleration to get $\ddot{\theta}$.
- **Traps & conventions:** Never plug in $\theta$ before differentiating. Keep the sign of $\dot{\theta}$ when computing $\ddot{\theta}$ and $v_B$.
- **Sanity check:** For a sliding ladder, midpoint $G$ moves on a circle of radius $L/2$, so $v_G$ must equal $(L/2)|\omega|$.

### Pattern 3: Instantaneous center for rolling and linkages

- **Spot it:** Asks only for **velocities** ($\omega$ of a rod or gear, $v_B$ of a piston, $v_G$ of a spool or midpoint) at one instant.
- **3-Minute Steps:**
  1. Locate the IC using the 4 rules (ground contact for rolling; intersecting perpendiculars for slider-crank/four-bar; tip-line similar triangles for parallel rack velocities).
  2. Compute distances $r_{A/\text{IC}}$ and $r_{B/\text{IC}}$ from basic trigonometry or coordinates.
  3. Find $\omega = v_A / r_{A/\text{IC}}$ (direction from right-hand rule about IC), then $v_B = \omega r_{B/\text{IC}}$ and $v_G = \omega r_{G/\text{IC}}$.
- **Traps & conventions:** For two parallel racks with signed velocities $v_A$ and $v_B$, use the instant shortcut $v_G = (v_A + v_B)/2$ and $\omega = (v_A - v_B)/(2R)$ to double-check your IC triangle.
- **Sanity check:** Every point on the link must have speed scaling linearly with its distance from the IC; if $r_{B/\text{IC}} > r_{A/\text{IC}}$, then $v_B > v_A$.

### Pattern 4: Relative acceleration of a linkage or rolling wheel

- **Spot it:** Asks for $\alpha_{AB}$, piston acceleration $a_B$, or rim point acceleration $\mathbf{a}_P$ on a rolling wheel or mechanism.
- **3-Minute Steps:**
  1. Run velocity analysis first (IC or vectors) to get $\omega$ of every moving link.
  2. Compute $\mathbf{a}_A$ of the known pin (include **both** $r\alpha$ and $r\omega^2$ if $A$ moves on a circle).
  3. Write $\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} - \omega^2\mathbf{r}_{B/A}$ in $\mathbf{i}$ and $\mathbf{j}$ components.
  4. Solve the two scalar equations for the two unknowns (usually $\alpha_{AB}$ and $a_B$).
- **Traps & conventions:** Never set $\mathbf{a}_{\text{IC}} = \mathbf{0}$. Always use $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ (from $A$ to $B$).
- **Sanity check:** On a rolling wheel on flat ground, the bottom contact point must always come out to $\mathbf{a}_C = R\omega^2\mathbf{j}$ straight upward.

### Pattern 5: Pin-in-slot or collar on a rotating arm/vane (Coriolis)

- **Spot it:** A collar slides along a rotating bar, a crank pin rides in a slotted rocker, or a bead moves along a curved rotating channel.
- **3-Minute Steps:**
  1. Attach rotating unit vectors $(\mathbf{u}_r, \mathbf{u}_\theta)$ to the slotted link, with $\mathbf{u}_r$ along the slot.
  2. Solve the velocity equation $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\Omega}\times\mathbf{r}_{B/A} + \mathbf{v}_{\text{rel}}$ first to obtain $\Omega$ and $v_{\text{rel}}$.
  3. Compute the Coriolis vector $\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$ (magnitude $2\Omega v_{\text{rel}}$, rotated $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in the sense of $\boldsymbol{\Omega}$).
  4. If the slot is curved with radius $\rho$, include $(\mathbf{a}_{\text{rel}})_n = v_{\text{rel}}^2/\rho$ toward the slot's center of curvature.
  5. Sum all five terms of $\mathbf{a}_B$ and equate orthogonal components to solve for $\dot{\Omega}$ and $a_{\text{rel}}$.
- **Traps & conventions:** Dropping the factor of $2$ in $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$ or reversing its sign is the single most common error on Coriolis problems.
- **Sanity check:** For a straight rotating rod pivoted at fixed $O$, the two components must reduce exactly to polar coordinates: $a_r = \ddot{r} - r\Omega^2$ and $a_\theta = r\dot{\Omega} + 2\Omega\dot{r}$.

## Appendix A. Formula sheet

### Fixed-axis rotation and shaft coupling

| Quantity / Relation | Formula | Symbols & Units |
|---|---|---|
| Angular velocity & acceleration | $\omega = \dfrac{d\theta}{dt} = \dfrac{2\pi N}{60}$, $\quad \alpha = \dfrac{d\omega}{dt}$, $\quad \alpha\,d\theta = \omega\,d\omega$ | $\theta$ ($\text{rad}$), $\omega$ ($\text{rad/s}$), $N$ ($\text{rpm}$), $\alpha$ ($\text{rad/s}^2$) |
| Constant-$\alpha$ kinematics | $\omega_f = \omega_0 + \alpha t$, $\quad \theta = \omega_0 t + \dfrac{1}{2}\alpha t^2$, $\quad \omega_f^2 = \omega_0^2 + 2\alpha\theta$ | $t$ ($\text{s}$) |
| Point velocity & acceleration (scalar) | $v = r\omega$, $\quad a_t = r\alpha$, $\quad a_n = r\omega^2 = \dfrac{v^2}{r}$, $\quad a = \sqrt{a_t^2 + a_n^2}$ | $r$ ($\text{m}$), $v$ ($\text{m/s}$), $a$ ($\text{m/s}^2$) |
| Point velocity & acceleration (vector) | $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$, $\quad \mathbf{a} = \boldsymbol{\alpha} \times \mathbf{r} - \omega^2\mathbf{r}$ | $\boldsymbol{\omega} = \omega\mathbf{k}$, $\boldsymbol{\alpha} = \alpha\mathbf{k}$ |
| Belt / gear tangential coupling | $r_A \omega_A = r_B \omega_B$, $\quad r_A \alpha_A = r_B \alpha_B$ | No-slip condition at pitch/rim |

### General plane motion and instantaneous centers

| Quantity / Relation | Formula | Symbols & Units |
|---|---|---|
| Relative velocity (translating frame) | $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$ | $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ ($\text{m}$) |
| Planar cross-product expansion | $(\omega\mathbf{k}) \times (r_x\mathbf{i} + r_y\mathbf{j}) = -\omega r_y\mathbf{i} + \omega r_x\mathbf{j}$ | CCW $+\mathbf{k}$ positive |
| Instantaneous center (IC) velocity | $v_P = \omega\,r_{P/\text{IC}}$, $\quad \omega = \dfrac{v_A}{r_{A/\text{IC}}} = \dfrac{v_B}{r_{B/\text{IC}}}$ | $r_{P/\text{IC}}$ ($\text{m}$) |
| Count of instant centers ($n$ links) | $N = \dfrac{n(n - 1)}{2}$ | $n$ includes ground link 1 |
| Aronhold-Kennedy speed ratio | $\dfrac{\omega_j}{\omega_i} = \dfrac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$ | Same sense if $I_{ij}$ outside $I_{1i}I_{1j}$ |
| Rolling without slipping (flat ground) | $s_G = R\theta$, $\quad v_G = R\omega$, $\quad a_G = R\alpha$, $\quad \mathbf{a}_C = R\omega^2\mathbf{j}$ | $R$ ($\text{m}$), $C$ = contact point |
| Dual-radius spool (flat ground) | $v_P = \omega(R - r)$ (bottom pull), $\quad v_Q = \omega(R + r)$ (top pull) | $R$ outer, $r$ inner hub ($\text{m}$) |
| Gear between two moving racks | $v_G = \dfrac{v_A + v_B}{2}$, $\quad \omega = \dfrac{v_A - v_B}{2R}$ | $v_A, v_B$ signed parallel speeds |

### Relative acceleration and rotating reference frames

| Quantity / Relation | Formula | Symbols & Units |
|---|---|---|
| Relative acceleration (translating frame) | $\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha} \times \mathbf{r}_{B/A} - \omega^2\mathbf{r}_{B/A}$ | Same rigid body ($A$ and $B$ fixed) |
| Planar scalar components | $a_{Bx} = a_{Ax} - \alpha r_y - \omega^2 r_x$, $\quad a_{By} = a_{Ay} + \alpha r_x - \omega^2 r_y$ | $\mathbf{r}_{B/A} = r_x\mathbf{i} + r_y\mathbf{j}$ |
| Transport theorem | $\left(\dfrac{d\mathbf{Q}}{dt}\right)_{\text{fixed}} = \left(\dfrac{d\mathbf{Q}}{dt}\right)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{Q}$ | Frame angular velocity $\boldsymbol{\Omega}$ |
| Velocity in rotating frame | $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\Omega} \times \mathbf{r}_{B/A} + (\mathbf{v}_{B/A})_{\text{rel}}$ | $\mathbf{v}_{\text{rel}}$ measured in rotating frame |
| Acceleration in rotating frame | $\mathbf{a}_B = \mathbf{a}_A + \dot{\boldsymbol{\Omega}} \times \mathbf{r}_{B/A} + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}_{B/A}) + 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}} + (\mathbf{a}_{B/A})_{\text{rel}}$ | 5 terms total |
| Coriolis acceleration | $\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\Omega} \times (\mathbf{v}_{B/A})_{\text{rel}}$, $\quad |\mathbf{a}_{\text{Cor}}| = 2\Omega v_{\text{rel}}$ | $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in sense of $\boldsymbol{\Omega}$ |
| Curved-slot relative normal acceleration | $(\mathbf{a}_{B/A})_{\text{rel}, n} = \dfrac{v_{\text{rel}}^2}{\rho}$ | Toward slot's center of curvature ($\rho$) |

## Appendix B. Board traps

1. **Setting $\mathbf{a}_{\text{IC}} = \mathbf{0}$:** The IC has zero velocity, not zero acceleration. On a rolling wheel of radius $R$, the contact point accelerates upward at $a_C = R\omega^2$.
2. **Feeding $\text{rpm}$ directly into radian equations:** Always convert $N$ ($\text{rpm}$) via $\omega = 2\pi N/60$ before computing $v = r\omega$, $a_n = r\omega^2$, or $a_{\text{Cor}} = 2\Omega v_{\text{rel}}$.
3. **Reversing $\mathbf{r}_{B/A}$:** In $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}$, the position vector must point **from base $A$ to target $B$** ($\mathbf{r}_B - \mathbf{r}_A$). Flipping it reverses the sign of $\omega$ and $\alpha$.
4. **Assuming curvilinear translation has $\omega \neq 0$:** A Ferris wheel gondola or parallelogram coupler bar traces curved paths, so its particles have $a_n = v^2/\rho$, yet the body itself has $\omega = 0$ and $\alpha = 0$.
5. **Substituting the angle before differentiating in absolute motion:** In sliding-ladder or hydraulic-boom problems, differentiate $x(\theta)$ or $s(\theta)$ symbolically first; substituting $\theta = 30^\circ$ early kills the derivative.
6. **Equating normal accelerations across a belt or gear mesh:** Only tangential speeds ($r_1\omega_1 = r_2\omega_2$) and tangential accelerations ($r_1\alpha_1 = r_2\alpha_2$) match across belts or meshing gears; normal accelerations differ by the radius ratio.
7. **Forgetting centripetal acceleration of a known pin on a crank or rocker:** Even when a crank rotates at constant angular velocity ($\alpha_{OA} = 0$), pin $A$ still has nonzero acceleration $a_A = r\omega_{OA}^2$ directed toward pivot $O$.
8. **Skipping velocity analysis before acceleration analysis:** Because $-\omega^2\mathbf{r}_{B/A}$ depends on $\omega$, you cannot find $\alpha$ of a link until its $\omega$ is known.
9. **Wrong roll direction on a bottom-pulled spool:** Pulling a horizontal cord to the right from the bottom of an inner hub ($r < R$) rolls the spool **to the right** (CW), not left, because the pull point is above the ground contact IC.
10. **Dropping the factor of $2$ in Coriolis acceleration:** Writing $\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$ instead of $2\boldsymbol{\Omega} \times \mathbf{v}_{\text{rel}}$ cuts the Coriolis term in half.
11. **Forgetting relative normal acceleration in a curved slot:** When a collar slides along a curved vane of radius $\rho$ on a rotating disk, $(\mathbf{a}_{\text{rel}})_n = v_{\text{rel}}^2/\rho$ toward the slot's center of curvature must be included alongside $(\mathbf{a}_{\text{rel}})_t$ and $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$.
12. **Assuming $a_G = R\alpha$ is the total center acceleration on a curved track:** On a curved surface of radius $\rho$, center $G$ also has a normal acceleration $a_{G,n} = v_G^2 / (\rho \pm R)$ perpendicular to the surface.

## Appendix C. Source index

### Source mapping

| Source | Sections / Pages Used | Mapped Sections in This Pack |
|---|---|---|
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.1 to 16.3 (Planar motion & fixed-axis rotation) | Sec. 1, Example 1 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.4 (Absolute motion analysis) | Sec. 2, Example 2 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.5 (Relative-velocity analysis) | Sec. 3, Examples 4 and 5 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.6 (Instantaneous center of zero velocity) | Sec. 4, Examples 6 and 7 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.7 (Relative-acceleration analysis) | Sec. 5, Examples 8 and 9 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), Ch. 16 | Sec. 16.8 (Rotating axes & Coriolis acceleration) | Sec. 6, Examples 10 and 11 |
| Meriam & Kraige, *Engineering Mechanics: Dynamics* (8th ed.), Ch. 5 | Sec. 5/1 to 5/7 (Plane kinematics, IC, centrodes, rotating axes) | Sec. 1 to 6, Example 3 |
| Beer, Johnston, Mazurek, Cornwell & Self, *Vector Mechanics: Dynamics* (12th ed.), Ch. 15 | Sec. 15.1 to 15.11 (Rigid-body kinematics, centrodes, Coriolis) | Sec. 1, 3, 4, 5, 6 |
| Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 13 | pp. 360 to 361 (Angular kinematics & linear-angular coupling) | Sec. 1.2, Appendix A |
| AERC Engineering Sciences Day 15 (AERC Day 23) | pp. 3, 5 (Rotational kinematics formulas & flywheel problems) | Sec. 1.2 |

### Figure manifest

| File (`Images/`) | Embedded In | Content & Basis |
|---|---|---|
| `dyn-pk-01-planar-motion-types.webp` | Section 1.2 | Rectilinear/curvilinear translation, fixed-axis rotation vectors, belt-coupled stepped pulley (Example 1; Hibbeler Sec. 16.1, 16.3) |
| `dyn-pk-02-absolute-motion-ladder.webp` | Section 2.1 | Sliding ladder $AB$ with midpoint circular path (Example 2) and hydraulic actuator boom triangle (Example 3; Hibbeler Sec. 16.4, Meriam & Kraige Sec. 5/3) |
| `dyn-pk-03-relative-velocity-decomposition.webp` | Section 3.2 | Four-bar linkage velocity vectors (Example 4) and dual-radius spool rolling without slipping (Example 5; Hibbeler Sec. 16.5) |
| `dyn-pk-04-instantaneous-center-rules.webp` | Section 4.2 | Four geometric IC rules including slider-crank IC (Example 6) and gear between two moving racks (Example 7; Hibbeler Sec. 16.6) |
| `dyn-pk-05-relative-acceleration-rolling.webp` | Section 5.2 | Rigid-link relative acceleration components and rolling wheel accelerations showing $\mathbf{a}_C = R\omega^2\mathbf{j} \neq \mathbf{0}$ (Example 9; Hibbeler Sec. 16.7) |
| `dyn-pk-06-rotating-frame-coriolis.webp` | Section 6.2 | Pin-in-slot rotating frame (Example 10) and collar on curved rotating vane with Coriolis and normal relative acceleration (Example 11; Hibbeler Sec. 16.8) |
