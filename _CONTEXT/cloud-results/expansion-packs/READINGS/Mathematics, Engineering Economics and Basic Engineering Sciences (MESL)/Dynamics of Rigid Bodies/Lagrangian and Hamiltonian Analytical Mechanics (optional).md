---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Lagrangian and Hamiltonian Analytical Mechanics (optional)"
subtopic:
  - Constraints and Generalized Coordinates
  - Lagrange's Equations and Variational Principles
  - Non-Conservative Forces and Lagrange Multipliers
  - Conservation Laws, Symmetry, and Small Oscillations
  - Hamiltonian Mechanics and Phase Space
concepts:
  - holonomic, nonholonomic, scleronomic, and rheonomic constraints
  - degrees of freedom and generalized coordinates
  - virtual displacements, virtual work, and D'Alembert's principle
  - Hamilton's principle of stationary action and the Euler-Lagrange equations
  - generalized non-conservative forces and the Rayleigh dissipation function
  - Lagrange multipliers for recovering constraint forces
  - canonical (generalized) momentum, cyclic coordinates, and Noether symmetry
  - Jacobi energy function vs. total mechanical energy in rheonomic systems
  - Lagrangian linearization for small oscillations and normal modes
  - Legendre transformation and Hamilton's canonical equations of motion
  - phase space portraits, separatrices, Poisson brackets, and Liouville's theorem
sources:
  - "Goldstein, Poole, and Safko, Classical Mechanics (3rd ed., Addison-Wesley, 2002), Ch. 1, 2, 6, 8, and 9"
  - "Taylor, Classical Mechanics (University Science Books, 2005), Ch. 6, 7, 11, and 13"
  - "Greenwood, Advanced Dynamics (Cambridge University Press, 2003), Ch. 2 and 4"
  - "Hibbeler, Engineering Mechanics: Dynamics (14th ed.), Ch. 16-19 (Newton-Euler cross-reference)"
  - "Meriam and Kraige, Engineering Mechanics: Dynamics (8th ed.), Ch. 5-7 (Newton-Euler cross-reference)"
status: unread
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - analytical-mechanics
  - lagrangian-mechanics
  - hamiltonian-mechanics
  - generalized-coordinates
  - calculus-of-variations
  - phase-space
  - optional-topic
  - reading-pack
needs:
  - "[[Rotation & rigid-body dynamics]]"
  - "[[Partial Differentiation]]"
---

# Lagrangian and Hamiltonian Analytical Mechanics (optional)

> [!abstract] Overview
> - **Section 1** defines mechanical constraints (holonomic vs. nonholonomic, scleronomic vs. rheonomic), counts degrees of freedom, introduces generalized coordinates, and establishes virtual work (Worked Example 1).
> - **Section 2** develops Lagrange's equations from D'Alembert's principle and Hamilton's stationary-action principle, then solves rolling rigid bodies and coupled multi-body mechanisms from $L = T - V$ (Worked Examples 2 and 3).
> - **Section 3** adds viscous damping through the Rayleigh dissipation function $\mathcal{F}$, external forcing via $Q_j^{(\text{nc})}$, and constraint-force recovery through Lagrange multipliers $\lambda_l$ (Worked Examples 4 and 5).
> - **Section 4** connects cyclic coordinates to conserved generalized momenta, distinguishes the Jacobi energy function $h$ from $T + V$ in rotating frames, and linearizes $T$ and $V$ into mass and stiffness matrices (Worked Examples 6 and 7).
> - **Section 5** builds the Hamiltonian $H(q, p, t)$ through a Legendre transform, derives Hamilton's $2n$ first-order equations, and reduces cyclic systems to 1-DOF radial motion (Worked Examples 8 and 9).
> - **Section 6** examines phase-space portraits (centers, saddles, separatrices), Poisson brackets for constants of motion, and Liouville's theorem on phase-area conservation (Worked Example 10).
> - **Section 7 and Guides** supply seven folded self-checks, a 3-Minute Solving Guide, a grouped formula sheet (Appendix A), analytical-mechanics traps (Appendix B), and a textbook reference and figure index (Appendix C).

**Sources.** Herbert Goldstein, Charles Poole, and John Safko, *Classical Mechanics* (3rd ed., Addison-Wesley, 2002), cited as *(Goldstein Sec. n.m)*; John R. Taylor, *Classical Mechanics* (University Science Books, 2005), cited as *(Taylor Sec. n.m)*; Donald T. Greenwood, *Advanced Dynamics* (Cambridge University Press, 2003), cited as *(Greenwood Ch. n)*; R. C. Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.), cited as *(Hibbeler Sec. n.m)*; and J. L. Meriam and L. G. Kraige, *Engineering Mechanics: Dynamics* (8th ed.), cited as *(Meriam & Kraige Sec. n/m)*. This optional enrichment pack sits outside the core Philippine ME board curriculum and connects undergraduate rigid-body dynamics to robotics, multi-body simulation, and vibration analysis.

**How to read this pack.** Free-body diagrams work well for one or two rigid bodies, where $\sum\mathbf{F} = m\mathbf{a}_G$ and $\sum M_G = I_G\alpha$ yield a small set of equations. Once a machine has several pinned links, sliding collars, or rolling drums, internal reaction forces multiply fast and must be eliminated by algebra. Analytical mechanics bypasses those unknown reactions by working with scalar kinetic and potential energies ($T$ and $V$) differentiated with respect to independent coordinates. Sections 1 through 3 build the complete Lagrangian workflow for conservative, damped, and constrained mechanisms. Section 4 links coordinate symmetry to conservation laws and vibration matrices. Sections 5 and 6 shift to Hamiltonian phase space, which powers state-space control and numerical integration.

**Assumed background.** Rigid-body kinetic energy ($T = \frac{1}{2}mv_G^2 + \frac{1}{2}I_G\omega^2$), pure rolling constraints, centroidal moments of inertia, and D'Alembert's reversed effective force from [[Rotation & rigid-body dynamics]] and [[Kinetics, work-energy & momentum]]; partial derivatives, total differentials, and multivariable chain rules from [[Partial Differentiation]]. Coupled vibration eigenvalue problems continue directly in [[Vibrations]].

---

## 1. Constraints and generalized coordinates

### 1.1 Why scalar energy methods replace vector force balances on multi-body machines

In [[Rotation & rigid-body dynamics]], a single rolling cylinder or pivoted bar requires three scalar Newton-Euler equations. Add a second pinned link, a moving cart, or a spring-loaded pulley, and every joint introduces two or three unknown reaction components that act in equal-and-opposite pairs between adjacent parts. Under the Newton-Euler method, you cut every joint open, write $3B$ planar (or $6B$ spatial) force and moment balances, and then cancel the internal reactions you never needed *(Goldstein Sec. 1.3, p. 12; Taylor Sec. 7.2, p. 245)*.

Analytical mechanics removes that overhead in two steps. First, you pick the smallest set of independent coordinates that automatically respect the geometry of the joints and tracks. Second, you apply virtual work so that smooth, workless constraint forces vanish before the differential equations are even written.

### 1.2 Types of mechanical constraints

A **constraint** is a geometric or kinematic restriction imposed on the positions or velocities of the bodies in a mechanism *(Goldstein Sec. 1.3, p. 12; Greenwood Ch. 2)*.

> [!info] Holonomic and nonholonomic constraints
> A **holonomic constraint** can be expressed as an algebraic equation linking the system coordinates and possibly time:
>
> $$f(\mathbf{r}_1, \mathbf{r}_2, \dots, \mathbf{r}_N, t) = 0$$
>
> A **nonholonomic constraint** cannot be integrated into a pure coordinate equation. Common examples are one-sided inequalities (a block staying on a sphere until it lifts off, $r \ge R$) and non-integrable velocity restrictions (a coin or sphere rolling without slipping across a 2D floor).
>
> *(Goldstein Sec. 1.3, p. 12; Greenwood Ch. 2)*

Constraints are further grouped by whether time $t$ appears explicitly:

- **Scleronomic (stationary):** $f(\mathbf{r}_1, \dots, \mathbf{r}_N) = 0$. Examples include a fixed-length pendulum arm ($x^2 + y^2 - l^2 = 0$), a four-bar linkage, and a cylinder rolling along a fixed ramp ($s - R\phi = 0$).
- **Rheonomic (moving):** $f(\mathbf{r}_1, \dots, \mathbf{r}_N, t) = 0$. Examples include a collar sliding along a bar spun at a prescribed angular rate $\Omega$ ($\phi - \Omega t = 0$), or a suspension base driven by a known road profile $y_0(t)$.

> [!tip] Quick fact
> Rolling without slipping along a straight 1D line ($s - R\phi = 0$) is **holonomic** because $\dot{s} = R\dot{\phi}$ integrates directly to $s - R\phi = \text{const}$. Rolling on a 2D plane without slipping is **nonholonomic** because the final orientation of the sphere depends on the path it traced. *(Goldstein Sec. 1.3, p. 12; Taylor Sec. 7.2, p. 245)*

### 1.3 Degrees of freedom and generalized coordinates

When $N$ particles move in 3D under $k$ independent holonomic constraints, the remaining independent coordinates number $n = 3N - k$. This integer $n$ is the system's **degrees of freedom (DOF)** *(Goldstein Sec. 1.3, p. 12)*. For rigid bodies, each free planar body carries $3$ DOF ($x_G, y_G, \theta$) and each free 3D body carries $6$ DOF:

$$n = 3N - k \quad (\text{3D particles}), \qquad n = 3B - k \quad (\text{planar rigid bodies}), \qquad n = 6B - k \quad (\text{3D rigid bodies})$$

> [!info] Generalized coordinates ($q_1, q_2, \dots, q_n$)
> **Generalized coordinates** are any $n$ independent scalar variables $q_1, q_2, \dots, q_n$ that fix the position of every body in a holonomic system at instant $t$. They can be lengths, angles, arc distances, or spring stretches.
>
> Coordinate map to Cartesian positions:
> $$\mathbf{r}_i = \mathbf{r}_i(q_1, q_2, \dots, q_n, t), \qquad i = 1, 2, \dots, N$$
>
> *(Goldstein Sec. 1.3, p. 12; Taylor Sec. 7.3, p. 247)*

The $n$-dimensional space of all possible tuples $(q_1, \dots, q_n)$ is the **configuration space**. Every instantaneous pose of a complex linkage corresponds to one point in this space.

### 1.4 Virtual displacements and workless constraints

Using the total differential from [[Partial Differentiation]], the actual displacement of particle $i$ during a small time interval $dt$ is:

$$d\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial \mathbf{r}_i}{\partial q_j}\,dq_j + \frac{\partial \mathbf{r}_i}{\partial t}\,dt$$

A **virtual displacement** $\delta\mathbf{r}_i$ is a hypothetical infinitesimal shift that obeys all constraints **with time frozen** ($\delta t = 0$) *(Goldstein Sec. 1.4, p. 16)*:

$$\delta\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial \mathbf{r}_i}{\partial q_j}\,\delta q_j$$

Freezing time ($\delta t = 0$) is essential for moving guides. On a rotating wire, the normal force pushes the bead sideways during actual motion and performs real mechanical work. When time is frozen at instant $t$, the wire is momentarily stationary, so $\delta\mathbf{r}_i$ lies strictly tangent to the wire and perpendicular to the normal reaction $\mathbf{F}_i^{(c)}$. For all ideal constraints, the net **virtual work of constraint forces vanishes**:

$$\delta W_c = \sum_{i=1}^{N} \mathbf{F}_i^{(c)} \cdot \delta\mathbf{r}_i = 0$$

![[dyn-opt-01-constraints-generalized-coords.webp|480]]
*Figure 1. (a) Ideal constraint force perpendicular to a frozen constraint surface yields zero virtual work; (b) reducing a planar double pendulum from 4 Cartesian coordinates and 2 rod constraints to 2 generalized angles $(\theta_1, \theta_2)$. Based on Goldstein Sec. 1.3-1.4.*

> [!tip] Quick fact
> Ideal (workless) constraint forces include frictionless guide normals, smooth pin reactions, inextensible massless cords, and static friction at pure no-slip rolling contact. Sliding friction and viscous dashpots do **nonzero** virtual work and must enter explicitly as non-conservative generalized forces. *(Goldstein Sec. 1.4, p. 16; Greenwood Ch. 2)*

> [!example] Worked Example 1. Degrees of freedom, kinetic energy, and natural frequency of a spring-loaded Atwood pulley
> A uniform solid-disk pulley of mass $M = 4.0\ \text{kg}$ and radius $R = 0.20\ \text{m}$ turns on frictionless bearings. An inextensible massless cord wraps over the pulley without slipping and connects block $m_1 = 3.0\ \text{kg}$ on the left to block $m_2 = 5.0\ \text{kg}$ on the right. A vertical spring of stiffness $k = 200\ \text{N/m}$ links the bottom of $m_1$ to the floor. (a) Classify the constraints and count the degrees of freedom $n$. (b) Using $y$ (downward travel of $m_2$ from the unstretched-spring position) as the generalized coordinate, write $T(y, \dot{y})$ and $V(y)$. (c) Compute the static equilibrium stretch $y_{\text{eq}}$ and natural frequency $\omega_n$. *(Based on Taylor Sec. 7.5 and Greenwood Ch. 2)*
>
> **Basis.** Planar motion; uniform disk inertia $I_p = \frac{1}{2}MR^2$ from [[Rotation & rigid-body dynamics]]; $g = 9.81\ \text{m/s}^2$; datum $V_g = 0$ at $y = 0$.
>
> **Step 1. Count raw coordinates and holonomic constraints.**
> Three kinematic coordinates ($y_1$ for $m_1$, $y_2$ for $m_2$, and pulley angle $\phi$) are tied by two holonomic, scleronomic constraints (constant cord length and no-slip contact):
> $$y_1 + y_2 = \text{const}, \qquad y_2 = R\phi$$
> Degrees of freedom:
> $$n = 3 - 2 = 1$$
>
> **Step 2. Build kinetic energy $T$ in terms of $\dot{y}$.**
> When $m_2$ descends by $y$, $m_1$ rises by $y$ and the pulley turns by $\phi = y/R$:
> $$I_p = \frac{1}{2}(4.0\ \text{kg})(0.20\ \text{m})^2 = 0.0800\ \text{kg}\cdot\text{m}^2$$
> $$T = \frac{1}{2}m_1\dot{y}^2 + \frac{1}{2}m_2\dot{y}^2 + \frac{1}{2}I_p\left(\frac{\dot{y}}{R}\right)^2 = \frac{1}{2}\left(m_1 + m_2 + \frac{1}{2}M\right)\dot{y}^2 = \frac{1}{2}m_{\text{eff}}\dot{y}^2$$
> $$m_{\text{eff}} = 3.0\ \text{kg} + 5.0\ \text{kg} + \frac{1}{2}(4.0\ \text{kg}) = 10.00\ \text{kg}$$
>
> **Step 3. Build potential energy $V(y)$ and locate equilibrium.**
> Block $m_1$ rises by $y$, $m_2$ drops by $y$, and the spring stretches by $y$:
> $$V(y) = m_1 g y - m_2 g y + \frac{1}{2}k y^2 = -(m_2 - m_1)gy + \frac{1}{2}ky^2$$
> Equilibrium satisfies $\frac{dV}{dy} = 0$:
> $$ky_{\text{eq}} = (m_2 - m_1)g \implies y_{\text{eq}} = \frac{(5.0\ \text{kg} - 3.0\ \text{kg})(9.81\ \text{m/s}^2)}{200\ \text{N/m}} = 0.0981\ \text{m} = 98.1\ \text{mm}$$
>
> **Step 4. Find natural frequency $\omega_n$ and $f_n$.**
> With effective inertia $m_{\text{eff}} = 10.00\ \text{kg}$ and stiffness $k = 200\ \text{N/m}$:
> $$\omega_n = \sqrt{\frac{k}{m_{\text{eff}}}} = \sqrt{\frac{200\ \text{N/m}}{10.00\ \text{kg}}} = 4.472\ \text{rad/s}$$
> $$f_n = \frac{\omega_n}{2\pi} = \frac{4.472\ \text{rad/s}}{2\pi} = 0.712\ \text{Hz}$$
>
> > [!success] Answer
> > (a) Two holonomic, scleronomic constraints; $n = 1$ DOF. (b) $T = \frac{1}{2}(10.00\ \text{kg})\dot{y}^2$, $V = -(19.62\ \text{N})y + \frac{1}{2}(200\ \text{N/m})y^2$. (c) $y_{\text{eq}} = 98.1\ \text{mm}$, $\omega_n = 4.47\ \text{rad/s}$ ($f_n = 0.712\ \text{Hz}$).

---

## 2. Variational principles and the Euler-Lagrange equations

### 2.1 Deriving Lagrange's equations from D'Alembert's principle

Recall from [[Kinetics, work-energy & momentum]] that D'Alembert's form of Newton's second law balances applied force, constraint force, and reversed effective force: $\mathbf{F}_i^{(a)} + \mathbf{F}_i^{(c)} - \dot{\mathbf{p}}_i = \mathbf{0}$. Projecting onto a virtual displacement $\delta\mathbf{r}_i$ and summing across all particles removes $\sum \mathbf{F}_i^{(c)}\cdot\delta\mathbf{r}_i = 0$ and produces **D'Alembert's principle** *(Goldstein Sec. 1.4, p. 16)*:

$$\sum_{i=1}^{N} \left(\mathbf{F}_i^{(a)} - m_i\ddot{\mathbf{r}}_i\right) \cdot \delta\mathbf{r}_i = 0$$

Substituting $\delta\mathbf{r}_i = \sum_{j=1}^n \frac{\partial \mathbf{r}_i}{\partial q_j}\delta q_j$ separates the sum into an applied-work term and an inertial term. The coefficient of $\delta q_j$ in the applied-work sum is the **generalized force** $Q_j$:

$$Q_j = \sum_{i=1}^{N} \mathbf{F}_i^{(a)} \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}$$

Because $Q_j\delta q_j$ has dimensions of energy ($\text{J}$), the units of $Q_j$ match the coordinate $q_j$: newtons when $q_j$ is a linear displacement ($\text{m}$), and newton-meters when $q_j$ is an angle ($\text{rad}$).

To rewrite the inertial sum in terms of total kinetic energy $T = \frac{1}{2}\sum m_i \dot{\mathbf{r}}_i \cdot \dot{\mathbf{r}}_i$, apply two partial-derivative identities from [[Partial Differentiation]]:

1. **Velocity-position identity:** From $\dot{\mathbf{r}}_i = \sum_k \frac{\partial \mathbf{r}_i}{\partial q_k}\dot{q}_k + \frac{\partial \mathbf{r}_i}{\partial t}$, differentiating with respect to $\dot{q}_j$ yields $\frac{\partial \dot{\mathbf{r}}_i}{\partial \dot{q}_j} = \frac{\partial \mathbf{r}_i}{\partial q_j}$.
2. **Derivative swap:** $\frac{d}{dt}\left(\frac{\partial \mathbf{r}_i}{\partial q_j}\right) = \frac{\partial \dot{\mathbf{r}}_i}{\partial q_j}$.

Using the product rule on $\frac{d}{dt}\left(m_i \dot{\mathbf{r}}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}\right)$ converts the inertial sum into $\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}_j}\right) - \frac{\partial T}{\partial q_j}$. Because the holonomic variations $\delta q_j$ are independent, each bracket vanishes on its own *(Goldstein Sec. 1.4, p. 16)*:

$$\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}_j}\right) - \frac{\partial T}{\partial q_j} = Q_j, \qquad j = 1, 2, \dots, n$$

If every applied force is conservative, it comes from a position-dependent potential energy $V(q_1, \dots, q_n)$ with $Q_j = -\frac{\partial V}{\partial q_j}$ and $\frac{\partial V}{\partial \dot{q}_j} = 0$. Combining $T$ and $V$ into the **Lagrangian** $L = T - V$ gives the standard conservative equations of motion:

> [!info] Lagrangian ($L$) and Euler-Lagrange equations
> The **Lagrangian** of a conservative holonomic system is its kinetic energy minus its potential energy:
>
> $$L(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n, t) = T - V$$
>
> The $n$ equations of motion are:
>
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = 0, \qquad j = 1, 2, \dots, n$$
>
> Units: $L$ is in joules ($\text{J}$).
>
> *(Goldstein Sec. 1.4, p. 16; Taylor Sec. 7.1, p. 238)*

> [!tip] Quick fact
> Always verify the minus sign in $L = T - V$. Using $T + V$ flips the sign of every gravity and spring force and turns a restoring oscillator into an unstable exponential divergence. *(Taylor Sec. 7.1, p. 238)*

### 2.2 Hamilton's principle of stationary action

The exact same equations arise from a global integral statement called **Hamilton's principle** *(Goldstein Sec. 2.1, p. 34; Taylor Sec. 6.2, p. 218)*. Define the **action** $S$ for any smooth path $q(t)$ joining fixed endpoint configurations $q(t_1) = q_1$ and $q(t_2) = q_2$:

$$S[q] = \int_{t_1}^{t_2} L\bigl(q(t), \dot{q}(t), t\bigr)\,dt$$

Hamilton's principle states that the real motion of a conservative holonomic system makes $S$ **stationary** ($\delta S = 0$) among all neighboring paths $q(t) + \varepsilon \eta(t)$ that share the same endpoints ($\eta(t_1) = \eta(t_2) = 0$). Differentiating with respect to $\varepsilon$ at $\varepsilon = 0$ and integrating the $\dot{\eta}$ term by parts gives:

$$\delta S = \left[\frac{\partial L}{\partial \dot{q}}\eta\right]_{t_1}^{t_2} + \int_{t_1}^{t_2} \left[\frac{\partial L}{\partial q} - \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}}\right)\right]\eta(t)\,dt = 0$$

The endpoint bracket is zero because $\eta(t_1) = \eta(t_2) = 0$. Since $\eta(t)$ is arbitrary between $t_1$ and $t_2$, the integrand vanishes everywhere and gives the Euler-Lagrange equation *(Goldstein Sec. 2.3, p. 44; Taylor Sec. 6.2, p. 218)*.

![[dyn-opt-02-hamiltons-principle-action.webp|480]]
*Figure 2. (a) Varied trajectories $q(t) + \varepsilon\eta(t)$ pinned at $(t_1, q_1)$ and $(t_2, q_2)$ under Hamilton's principle; (b) 2-DOF cart-pendulum schematic for Worked Example 3. Based on Taylor Sec. 6.2 and 7.5.*

> [!note] Coordinate invariance
> Because $S = \int_{t_1}^{t_2} L\,dt$ is a coordinate-independent scalar, the Euler-Lagrange equation keeps the exact same form in Cartesian, polar, spherical, or linkage-angle coordinates. Centripetal ($-r\dot{\theta}^2$) and Coriolis ($2\dot{r}\dot{\theta}$) terms appear automatically when you differentiate $T$. *(Goldstein Sec. 2.5, p. 51)*

> [!example] Worked Example 2. Solid cylinder rolling down an inclined plane
> A uniform solid cylinder ($m = 12.0\ \text{kg}$, $R = 0.25\ \text{m}$) rolls without slipping from rest down a ramp inclined at $\theta = 30^\circ$. Use Lagrange's equation to find its center-of-mass acceleration $a_G$ and angular acceleration $\alpha$, and verify agreement with [[Rotation & rigid-body dynamics]]. *(Based on Taylor Sec. 7.5, p. 254; compare Hibbeler Sec. 17.5)*
>
> **Basis.** Solid cylinder $I_G = \frac{1}{2}mR^2$; no-slip constraint $s = R\phi \implies \dot{\phi} = \dot{s}/R$; $g = 9.81\ \text{m/s}^2$; datum $V = 0$ at $s = 0$.
>
> **Step 1. Form $T$, $V$, and $L$ using down-ramp coordinate $s$.**
> $$T = \frac{1}{2}m\dot{s}^2 + \frac{1}{2}\left(\frac{1}{2}mR^2\right)\left(\frac{\dot{s}}{R}\right)^2 = \frac{3}{4}m\dot{s}^2$$
> $$V = -mgs\sin\theta$$
> $$L = T - V = \frac{3}{4}m\dot{s}^2 + mgs\sin\theta$$
>
> **Step 2. Differentiate $L$ in the Euler-Lagrange equation.**
> $$\frac{\partial L}{\partial \dot{s}} = \frac{3}{2}m\dot{s} \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{s}}\right) = \frac{3}{2}m\ddot{s}$$
> $$\frac{\partial L}{\partial s} = mg\sin\theta$$
> $$\frac{3}{2}m\ddot{s} - mg\sin\theta = 0 \implies a_G = \ddot{s} = \frac{2}{3}g\sin\theta$$
>
> **Step 3. Evaluate numerically.**
> $$a_G = \frac{2}{3}(9.81\ \text{m/s}^2)\sin 30^\circ = 3.27\ \text{m/s}^2$$
> $$\alpha = \frac{a_G}{R} = \frac{3.27\ \text{m/s}^2}{0.25\ \text{m}} = 13.08\ \text{rad/s}^2$$
>
> Both $N$ and static friction $F_f$ dropped out automatically. The result matches the rolling-race formula $a_G = \frac{g\sin\theta}{1 + I_G/(mR^2)}$ from [[Rotation & rigid-body dynamics]].
>
> > [!success] Answer
> > $a_G = \frac{2}{3}g\sin\theta = 3.27\ \text{m/s}^2$ down the ramp; $\alpha = 13.08\ \text{rad/s}^2$.

> [!example] Worked Example 3. Coupled 2-DOF cart-pendulum equations of motion
> A cart of mass $M = 6.0\ \text{kg}$ glides on a frictionless horizontal track (Figure 2b). A pendulum bob of mass $m = 2.0\ \text{kg}$ hangs from a frictionless pin on the cart by a massless rod of length $l = 0.80\ \text{m}$. (a) Derive the coupled Euler-Lagrange equations in $q_1 = x$ and $q_2 = \theta$. (b) Compute the initial accelerations $\ddot{x}$ and $\ddot{\theta}$ when released from rest at $\theta = 30^\circ$. (c) Determine the small-angle natural frequency $\omega_n$. *(Based on Greenwood Ch. 2 and Taylor Sec. 7.5)*
>
> **Basis.** Smooth track and pin; point mass bob $m$; $g = 9.81\ \text{m/s}^2$; datum $V = 0$ at the pin.
>
> **Step 1. Express bob coordinates and speed squared.**
> $$x_b = x + l\sin\theta \implies \dot{x}_b = \dot{x} + l\dot{\theta}\cos\theta$$
> $$y_b = -l\cos\theta \implies \dot{y}_b = l\dot{\theta}\sin\theta$$
> $$v_b^2 = \dot{x}_b^2 + \dot{y}_b^2 = \dot{x}^2 + 2l\dot{x}\dot{\theta}\cos\theta + l^2\dot{\theta}^2$$
>
> **Step 2. Assemble $T$, $V$, and $L$.**
> $$T = \frac{1}{2}(M + m)\dot{x}^2 + ml\dot{x}\dot{\theta}\cos\theta + \frac{1}{2}ml^2\dot{\theta}^2$$
> $$V = -mgl\cos\theta$$
> $$L = \frac{1}{2}(M + m)\dot{x}^2 + ml\dot{x}\dot{\theta}\cos\theta + \frac{1}{2}ml^2\dot{\theta}^2 + mgl\cos\theta$$
>
> **Step 3. Write the $x$-equation.**
> $$\frac{\partial L}{\partial \dot{x}} = (M + m)\dot{x} + ml\dot{\theta}\cos\theta, \qquad \frac{\partial L}{\partial x} = 0$$
> $$(M + m)\ddot{x} + ml\ddot{\theta}\cos\theta - ml\dot{\theta}^2\sin\theta = 0$$
>
> **Step 4. Write the $\theta$-equation.**
> $$\frac{\partial L}{\partial \dot{\theta}} = ml\dot{x}\cos\theta + ml^2\dot{\theta}$$
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right) = ml\ddot{x}\cos\theta - ml\dot{x}\dot{\theta}\sin\theta + ml^2\ddot{\theta}$$
> $$\frac{\partial L}{\partial \theta} = -ml\dot{x}\dot{\theta}\sin\theta - mgl\sin\theta$$
> Subtracting $\frac{\partial L}{\partial \theta}$ cancels $-ml\dot{x}\dot{\theta}\sin\theta$:
> $$ml\ddot{x}\cos\theta + ml^2\ddot{\theta} + mgl\sin\theta = 0 \implies \ddot{x}\cos\theta + l\ddot{\theta} + g\sin\theta = 0$$
>
> **Step 5. Solve for initial accelerations at rest ($\dot{x} = \dot{\theta} = 0$, $\theta = 30^\circ$).**
> From Step 3:
> $$(6.0\ \text{kg} + 2.0\ \text{kg})\ddot{x} + (2.0\ \text{kg})(0.80\ \text{m})(\cos 30^\circ)\ddot{\theta} = 0 \implies \ddot{x} = -0.17321\ddot{\theta}$$
> Substitute into Step 4 ($\cos 30^\circ = 0.86603$, $\sin 30^\circ = 0.500$):
> $$(-0.17321\ddot{\theta})(0.86603) + (0.80\ \text{m})\ddot{\theta} + (9.81\ \text{m/s}^2)(0.500) = 0$$
> $$(0.6500\ \text{m})\ddot{\theta} = -4.905\ \text{m/s}^2 \implies \ddot{\theta} = -7.546\ \text{rad/s}^2$$
> $$\ddot{x} = -0.17321(-7.546\ \text{rad/s}^2) = +1.307\ \text{m/s}^2$$
>
> **Step 6. Linearize for small angles ($\sin\theta \approx \theta$, $\cos\theta \approx 1$, $\dot{\theta}^2 \approx 0$).**
> Step 3 gives $\ddot{x} = -\frac{ml}{M + m}\ddot{\theta}$. Inserting this into Step 4 yields:
> $$\frac{Ml}{M + m}\ddot{\theta} + g\theta = 0 \implies \omega_n = \sqrt{\frac{(M + m)g}{Ml}}$$
> $$\omega_n = \sqrt{\frac{(8.0\ \text{kg})(9.81\ \text{m/s}^2)}{(6.0\ \text{kg})(0.80\ \text{m})}} = 4.044\ \text{rad/s}$$
>
> > [!success] Answer
> > (a) $(M+m)\ddot{x} + ml\ddot{\theta}\cos\theta - ml\dot{\theta}^2\sin\theta = 0$ and $\ddot{x}\cos\theta + l\ddot{\theta} + g\sin\theta = 0$. (b) $\ddot{x} = +1.31\ \text{m/s}^2$, $\ddot{\theta} = -7.55\ \text{rad/s}^2$. (c) $\omega_n = 4.04\ \text{rad/s}$.


---

## 3. Dissipation and Lagrange multipliers

### 3.1 Generalized non-conservative forces and the Rayleigh dissipation function

Real machines experience viscous damping, dry friction, actuator torques, and external harmonic excitation. Separating the applied generalized force $Q_j$ into conservative ($-\partial V / \partial q_j$) and non-conservative ($Q_j^{(\text{nc})}$) parts yields the **non-conservative Euler-Lagrange equation** *(Goldstein Sec. 1.5, p. 22; Greenwood Ch. 2)*:

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = Q_j^{(\text{nc})}, \qquad Q_j^{(\text{nc})} = \sum_{i=1}^{N} \mathbf{F}_i^{(\text{nc})} \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}$$

The fastest practical way to find $Q_j^{(\text{nc})}$ is to write the virtual work done by all non-conservative loads as $\delta W^{(\text{nc})} = \sum_{j=1}^n Q_j^{(\text{nc})}\delta q_j$ and read off the coefficient of each $\delta q_j$.

For linear viscous dampers ($F_d = -c v_{\text{rel}}$ or torsional dashpots $M_d = -c_t \omega_{\text{rel}}$), a scalar **Rayleigh dissipation function** folds damping directly into Lagrange's equation:

> [!info] Rayleigh dissipation function ($\mathcal{F}$)
> For $m$ linear viscous dampers with coefficients $c_k$ and relative end speeds $v_{\text{rel},k}$, the **Rayleigh dissipation function** equals half the instantaneous rate of energy dissipation:
>
> $$\mathcal{F}(\dot{q}_1, \dots, \dot{q}_n) = \frac{1}{2}\sum_{k=1}^{m} c_k v_{\text{rel},k}^2$$
>
> Generalized damping force: $Q_j^{(\text{damp})} = -\frac{\partial \mathcal{F}}{\partial \dot{q}_j}$
>
> Modified Euler-Lagrange equation with external non-conservative forcing $Q_j^{(\text{ext})}$:
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} + \frac{\partial \mathcal{F}}{\partial \dot{q}_j} = Q_j^{(\text{ext})}$$
>
> Units: $\mathcal{F}$ is in watts ($\text{W} = \text{J/s}$); total power lost to heat is $P_{\text{diss}} = 2\mathcal{F}$.
>
> *(Goldstein Sec. 1.5, p. 22; Greenwood Ch. 2)*

### 3.2 Recovering constraint forces with Lagrange multipliers

Dropping constraint reactions speeds up motion equations, yet mechanical design often requires the normal load $N$, pin reaction, or static friction force $F_f$ to size bearings or check the no-slip limit $F_f \le \mu_s N$. **Lagrange multipliers** recover those constraint forces without reverting to full vector free-body diagrams *(Goldstein Sec. 2.4, p. 45; Taylor Sec. 7.10, p. 275)*.

Keep $n + m$ coordinates (retaining $m$ constrained variables) linked by $m$ differential (Pfaffian) constraints:

$$\sum_{j=1}^{n+m} a_{lj}(q, t)\,dq_j + a_{lt}(q, t)\,dt = 0, \qquad l = 1, 2, \dots, m$$

For a holonomic constraint $f_l(q_1, \dots, q_{n+m}, t) = 0$, the coefficients are the partial derivatives $a_{lj} = \frac{\partial f_l}{\partial q_j}$. Adding the zero virtual-work constraint terms $\sum_{l=1}^m \lambda_l \sum_j a_{lj}\delta q_j = 0$ produces $n + m$ modified equations:

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = Q_j^{(\text{nc})} + \sum_{l=1}^{m} \lambda_l a_{lj}, \qquad j = 1, 2, \dots, n+m$$

Combined with the $m$ constraint equations, you obtain $n + 2m$ equations for the $n + m$ coordinates and $m$ multipliers $\lambda_l$. The sum $Q_j^{(c)} = \sum_{l=1}^m \lambda_l a_{lj}$ equals the exact **generalized constraint force** along $q_j$ *(Goldstein Sec. 2.4, p. 45; Taylor Sec. 7.10, p. 275)*. This same procedure handles both holonomic constraints and linear nonholonomic (Pfaffian) constraints.

![[dyn-opt-03-lagrange-multipliers-dissipation.webp|480]]
*Figure 3. (a) Rolling cylinder keeping $(s, \phi)$ to recover static friction via $\lambda = -F_f$ (Example 4); (b) 2-DOF damped, driven mount showing Rayleigh dissipation $\mathcal{F}$ (Example 5). Based on Taylor Sec. 7.10 and Greenwood Ch. 2.*

> [!tip] Quick fact
> Never substitute a constraint equation into $L$ before differentiating when you want the constraint force. Keep the constrained coordinate in $L$, append $\lambda_l \frac{\partial f_l}{\partial q_j}$ to the right-hand side of each Euler-Lagrange equation, and apply $\ddot{f}_l = 0$ only after the equations of motion are written. *(Taylor Sec. 7.10, p. 275)*

> [!example] Worked Example 4. Static friction on a rolling cylinder via a Lagrange multiplier
> For the uniform solid cylinder of Worked Example 2 ($m = 12.0\ \text{kg}$, $R = 0.25\ \text{m}$, $\theta = 30^\circ$), keep both $s$ (center motion down the ramp) and $\phi$ (clockwise rotation) subject to $f(s, \phi) = s - R\phi = 0$. (a) Solve for $\lambda$ and identify the physical force it represents. (b) Find the minimum static friction coefficient $\mu_{s,\min}$ needed to prevent slipping. *(Based on Taylor Sec. 7.10)*
>
> **Basis.** $I_G = \frac{1}{2}mR^2$; $g = 9.81\ \text{m/s}^2$; $+s$ down the ramp, $+\phi$ clockwise.
>
> **Step 1. Write the unconstrained Lagrangian $L(s, \phi, \dot{s}, \dot{\phi})$.**
> $$T = \frac{1}{2}m\dot{s}^2 + \frac{1}{2}\left(\frac{1}{2}mR^2\right)\dot{\phi}^2 = \frac{1}{2}m\dot{s}^2 + \frac{1}{4}mR^2\dot{\phi}^2$$
> $$V = -mgs\sin\theta$$
> $$L = \frac{1}{2}m\dot{s}^2 + \frac{1}{4}mR^2\dot{\phi}^2 + mgs\sin\theta$$
>
> **Step 2. Compute constraint partials from $f(s, \phi) = s - R\phi = 0$.**
> $$a_s = \frac{\partial f}{\partial s} = 1, \qquad a_\phi = \frac{\partial f}{\partial \phi} = -R$$
>
> **Step 3. Write the two modified Euler-Lagrange equations.**
> For $s$:
> $$m\ddot{s} - mg\sin\theta = \lambda(1) = \lambda$$
> For $\phi$:
> $$\frac{1}{2}mR^2\ddot{\phi} = \lambda(-R) \implies \frac{1}{2}mR\ddot{\phi} = -\lambda$$
>
> **Step 4. Apply $\ddot{\phi} = \ddot{s}/R$ and solve for $\ddot{s}$ and $\lambda$.**
> $$\lambda = -\frac{1}{2}m\ddot{s}$$
> $$m\ddot{s} - mg\sin\theta = -\frac{1}{2}m\ddot{s} \implies \ddot{s} = \frac{2}{3}g\sin\theta$$
> $$\lambda = -\frac{1}{2}m\left(\frac{2}{3}g\sin\theta\right) = -\frac{1}{3}mg\sin\theta$$
> $$\lambda = -\frac{1}{3}(12.0\ \text{kg})(9.81\ \text{m/s}^2)\sin 30^\circ = -19.62\ \text{N}$$
>
> **Step 5. Interpret $\lambda$ and compute $\mu_{s,\min}$.**
> The generalized constraint force along $+s$ is $Q_s^{(c)} = \lambda(1) = -19.62\ \text{N}$, which is the static friction force $F_f = 19.62\ \text{N}$ pointing **up the ramp**. The generalized torque along $+\phi$ is $Q_\phi^{(c)} = \lambda(-R) = (-19.62\ \text{N})(-0.25\ \text{m}) = +4.905\ \text{N}\cdot\text{m}$ clockwise ($F_f R$).
> Normal reaction perpendicular to the ramp:
> $$N = mg\cos\theta = (12.0\ \text{kg})(9.81\ \text{m/s}^2)\cos 30^\circ = 101.95\ \text{N}$$
> $$\mu_{s,\min} = \frac{|F_f|}{N} = \frac{19.62\ \text{N}}{101.95\ \text{N}} = \frac{1}{3}\tan 30^\circ = 0.1925$$
>
> > [!success] Answer
> > (a) $\lambda = -19.62\ \text{N}$ (static friction $F_f = 19.62\ \text{N}$ up the ramp). (b) $\mu_{s,\min} = 0.192$.

> [!example] Worked Example 5. Damped, driven 2-DOF machine mount with Rayleigh dissipation
> A quarter-car suspension (Figure 3b) has chassis mass $m_1 = 250\ \text{kg}$ supported over axle mass $m_2 = 40\ \text{kg}$ by parallel spring $k_1 = 16\,000\ \text{N/m}$ and viscous damper $c_1 = 1\,200\ \text{N}\cdot\text{s/m}$. Tire spring $k_2 = 160\,000\ \text{N/m}$ connects $m_2$ to the ground, and an upward external force $F(t)$ acts on $m_2$. Coordinates $x_1$ and $x_2$ are measured upward from static equilibrium. (a) Derive both equations of motion. (b) When $\dot{x}_1 = +0.25\ \text{m/s}$ and $\dot{x}_2 = -0.15\ \text{m/s}$, compute $\mathcal{F}$, instantaneous heat dissipation $P_{\text{diss}}$, and generalized damping forces $Q_1^{(\text{damp})}$ and $Q_2^{(\text{damp})}$. *(Based on Goldstein Sec. 1.5 and Greenwood Ch. 2)*
>
> **Basis.** Equilibrium coordinates cancel static gravity preloads; linear elastic springs and viscous damper.
>
> **Step 1. Form $T$, $V$, $L$, and $\mathcal{F}$.**
> $$T = \frac{1}{2}m_1\dot{x}_1^2 + \frac{1}{2}m_2\dot{x}_2^2$$
> $$V = \frac{1}{2}k_1(x_1 - x_2)^2 + \frac{1}{2}k_2 x_2^2$$
> $$L = \frac{1}{2}m_1\dot{x}_1^2 + \frac{1}{2}m_2\dot{x}_2^2 - \frac{1}{2}k_1(x_1 - x_2)^2 - \frac{1}{2}k_2 x_2^2$$
> $$\mathcal{F} = \frac{1}{2}c_1(\dot{x}_1 - \dot{x}_2)^2$$
>
> **Step 2. Compute external generalized forces from $\delta W^{(\text{ext})} = F(t)\,\delta x_2$.**
> $$Q_1^{(\text{ext})} = 0, \qquad Q_2^{(\text{ext})} = F(t)$$
>
> **Step 3. Apply the damped Euler-Lagrange equation to $x_1$ and $x_2$.**
> For $x_1$:
> $$m_1\ddot{x}_1 + c_1(\dot{x}_1 - \dot{x}_2) + k_1(x_1 - x_2) = 0$$
> For $x_2$:
> $$m_2\ddot{x}_2 - c_1(\dot{x}_1 - \dot{x}_2) - k_1(x_1 - x_2) + k_2 x_2 = F(t)$$
>
> **Step 4. Evaluate $\mathcal{F}$, $P_{\text{diss}}$, and damping forces at $\dot{x}_1 = 0.25\ \text{m/s}$, $\dot{x}_2 = -0.15\ \text{m/s}$.**
> Relative speed across the damper: $\dot{x}_1 - \dot{x}_2 = 0.25\ \text{m/s} - (-0.15\ \text{m/s}) = 0.40\ \text{m/s}$.
> $$\mathcal{F} = \frac{1}{2}(1\,200\ \text{N}\cdot\text{s/m})(0.40\ \text{m/s})^2 = 96.0\ \text{W}$$
> $$P_{\text{diss}} = 2\mathcal{F} = 2(96.0\ \text{W}) = 192\ \text{W}$$
> $$Q_1^{(\text{damp})} = -\frac{\partial \mathcal{F}}{\partial \dot{x}_1} = -(1\,200\ \text{N}\cdot\text{s/m})(0.40\ \text{m/s}) = -480\ \text{N}$$
> $$Q_2^{(\text{damp})} = -\frac{\partial \mathcal{F}}{\partial \dot{x}_2} = +(1\,200\ \text{N}\cdot\text{s/m})(0.40\ \text{m/s}) = +480\ \text{N}$$
>
> > [!success] Answer
> > (a) $m_1\ddot{x}_1 + c_1(\dot{x}_1 - \dot{x}_2) + k_1(x_1 - x_2) = 0$ and $m_2\ddot{x}_2 - c_1(\dot{x}_1 - \dot{x}_2) - k_1(x_1 - x_2) + k_2 x_2 = F(t)$. (b) $\mathcal{F} = 96.0\ \text{W}$, $P_{\text{diss}} = 192\ \text{W}$, $Q_1^{(\text{damp})} = -480\ \text{N}$, $Q_2^{(\text{damp})} = +480\ \text{N}$.

---

## 4. Conservation laws and small oscillations

### 4.1 Canonical momentum and cyclic (ignorable) coordinates

Inspecting the structure of the Euler-Lagrange equation reveals conservation laws before you solve a single differential equation.

> [!info] Generalized (canonical) momentum ($p_j$) and cyclic coordinates
> The **generalized (canonical) momentum** conjugate to coordinate $q_j$ is defined as:
>
> $$p_j = \frac{\partial L}{\partial \dot{q}_j}$$
>
> A coordinate $q_j$ is **cyclic** (or **ignorable**) if it does not appear explicitly in $L$ ($\frac{\partial L}{\partial q_j} = 0$). From $\frac{d}{dt}(p_j) = \frac{\partial L}{\partial q_j} = 0$, the conjugate momentum of every cyclic coordinate is a **constant of motion**:
>
> $$\frac{\partial L}{\partial q_j} = 0 \implies p_j = \frac{\partial L}{\partial \dot{q}_j} = \text{const}$$
>
> *(Goldstein Sec. 2.6, p. 54; Taylor Sec. 7.6, p. 266)*

For example, in Worked Example 3 (cart-pendulum), $x$ never appears in $L$, so $x$ is cyclic and total horizontal linear momentum $p_x = (M + m)\dot{x} + ml\dot{\theta}\cos\theta$ is strictly conserved. In polar coordinates $(r, \phi)$ under a central force $V(r)$, $\phi$ is absent from $L = \frac{1}{2}m(\dot{r}^2 + r^2\dot{\phi}^2) - V(r)$, so angular momentum $p_\phi = mr^2\dot{\phi}$ is conserved. This is the mechanical manifestation of **Noether's theorem**: every continuous symmetry of $L$ (spatial translation, rotation, or time shift) produces a corresponding conserved quantity *(Goldstein Sec. 2.6, p. 54)*.

### 4.2 The Jacobi energy function $h$ vs. total mechanical energy $E = T + V$

What conservation law corresponds to **time-translation symmetry** ($\frac{\partial L}{\partial t} = 0$)? Taking the total time derivative of $L(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n, t)$ using the multivariable chain rule from [[Partial Differentiation]] and substituting $\frac{\partial L}{\partial q_j} = \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right)$ yields:

$$\frac{d}{dt}\left(\sum_{j=1}^{n} \dot{q}_j \frac{\partial L}{\partial \dot{q}_j} - L\right) = -\frac{\partial L}{\partial t}$$

The bracketed quantity is the **Jacobi energy function** $h$ *(Goldstein Sec. 2.7, p. 60; Taylor Sec. 7.8, p. 268)*:

$$h(q, \dot{q}, t) = \sum_{j=1}^{n} \dot{q}_j \frac{\partial L}{\partial \dot{q}_j} - L$$

Two distinct questions must always be separated:

1. **Is $h$ conserved?** Yes, if and only if $\frac{\partial L}{\partial t} = 0$ (no explicit time dependence in $L$) and no non-conservative forces act.
2. **Does $h$ equal total mechanical energy $E = T + V$?** Only when $T$ is a pure homogeneous quadratic form in $\dot{q}_j$ ($T = T_2$, which holds whenever all constraints are **scleronomic**, $\frac{\partial \mathbf{r}_i}{\partial t} = \mathbf{0}$) and $V$ is velocity-independent.

In general, kinetic energy splits by degree in generalized velocities as $T = T_2 + T_1 + T_0$, where $T_2$ is quadratic in $\dot{q}$, $T_1$ is linear in $\dot{q}$, and $T_0$ depends only on $q$ and $t$ (such as centrifugal kinetic energy in a rotating frame). By Euler's theorem on homogeneous functions, $\sum \dot{q}_j \frac{\partial T}{\partial \dot{q}_j} = 2T_2 + T_1$, so:

$$h = T_2 - T_0 + V \neq T_2 + T_1 + T_0 + V = E$$

> [!tip] Quick fact
> On a machine with a **moving constraint** driven at constant speed (such as a bead on a uniformly spinning hoop), $\frac{\partial L}{\partial t} = 0$ so the Jacobi integral $h = T_2 - T_0 + V$ **is conserved**, even though total mechanical energy $E = T + V$ is **not conserved** because the drive motor does work on the bead. *(Goldstein Sec. 2.7, p. 60; Taylor Sec. 7.8, p. 268)*

### 4.3 Linearizing $T$ and $V$ for coupled small oscillations

For an $n$-DOF conservative scleronomic system oscillating near a stable equilibrium $\mathbf{q}_0 = \mathbf{0}$, expanding $T$ and $V$ to second order around equilibrium turns $L = T - V$ into two constant symmetric $n \times n$ matrices *(Goldstein Ch. 6; Taylor Sec. 11.4)*:

$$T \approx \frac{1}{2}\dot{\mathbf{q}}^T \mathbf{M} \dot{\mathbf{q}}, \qquad V \approx \frac{1}{2}\mathbf{q}^T \mathbf{K} \mathbf{q}$$

where the **mass matrix** elements $M_{ij}$ are evaluated at equilibrium and the **stiffness matrix** elements are the Hessian partial derivatives $K_{ij} = \left.\frac{\partial^2 V}{\partial q_i \partial q_j}\right|_{\mathbf{q}_0}$ from [[Partial Differentiation]]. Applying Lagrange's equations yields the linear matrix vibration system directly, with zero free-body diagrams:

$$\mathbf{M}\ddot{\mathbf{q}} + \mathbf{K}\mathbf{q} = \mathbf{0}$$

Seeking synchronous harmonic normal modes $\mathbf{q}(t) = \mathbf{A}\cos(\omega t - \varphi)$ gives the generalized eigenvalue problem $(\mathbf{K} - \omega^2\mathbf{M})\mathbf{A} = \mathbf{0}$, whose natural frequencies satisfy $\det(\mathbf{K} - \omega^2\mathbf{M}) = 0$. This bridges analytical mechanics straight into [[Vibrations]].

![[dyn-opt-04-cyclic-symmetry-small-oscillations.webp|480]]
*Figure 4. (a) Effective potential $V_{\text{eff}}(\theta)$ for a bead on a uniformly spinning vertical hoop showing equilibrium bifurcation above $\Omega_c = \sqrt{g/R}$ (Example 6); (b) in-phase and out-of-phase normal modes of a planar double pendulum (Example 7). Based on Taylor Sec. 7.8 and 11.4.*

> [!example] Worked Example 6. Bead on a uniformly rotating vertical hoop: Jacobi integral vs. total energy
> A smooth circular hoop of radius $R = 0.40\ \text{m}$ rotates about its vertical diameter at a constant driven angular speed $\Omega = 8.0\ \text{rad/s}$. A bead of mass $m = 0.50\ \text{kg}$ slides without friction along the hoop, located by polar angle $\theta$ measured from the bottom. (a) Form $L(\theta, \dot{\theta})$ and find the critical speed $\Omega_c$ above which $\theta = 0$ becomes unstable. (b) Find the non-zero stable equilibrium angle $\theta_0$ and the small-oscillation frequency about $\theta_0$. (c) At $\theta = 60^\circ$ with $\dot{\theta} = 2.0\ \text{rad/s}$, compute total mechanical energy $E = T + V$ and the conserved Jacobi integral $h$. *(Based on Taylor Sec. 7.8 and Goldstein Sec. 2.7)*
>
> **Basis.** Rheonomic constraint $\phi = \Omega t$; bead speed squared $v^2 = R^2\dot{\theta}^2 + (R\sin\theta)^2\Omega^2$; $g = 9.81\ \text{m/s}^2$; datum $V = 0$ at hoop center.
>
> **Step 1. Write $T$, $V$, and $L$.**
> $$T = \underbrace{\frac{1}{2}mR^2\dot{\theta}^2}_{T_2} + \underbrace{\frac{1}{2}mR^2\Omega^2\sin^2\theta}_{T_0}$$
> $$V = -mgR\cos\theta$$
> $$L = T - V = \frac{1}{2}mR^2\dot{\theta}^2 + \frac{1}{2}mR^2\Omega^2\sin^2\theta + mgR\cos\theta$$
> Notice $L$ has no explicit $t$ ($\frac{\partial L}{\partial t} = 0$), so $h$ is conserved.
>
> **Step 2. Write the effective potential $V_{\text{eff}}(\theta) = V - T_0$ and find equilibria.**
> $$V_{\text{eff}}(\theta) = -mgR\cos\theta - \frac{1}{2}mR^2\Omega^2\sin^2\theta$$
> $$\frac{dV_{\text{eff}}}{d\theta} = mgR\sin\theta - mR^2\Omega^2\sin\theta\cos\theta = mR\sin\theta\left(g - R\Omega^2\cos\theta\right) = 0$$
> Equilibria sit at $\theta = 0$ (and $\pi$) or at $\cos\theta_0 = \frac{g}{R\Omega^2}$. A real non-zero solution $\theta_0$ exists when $\frac{g}{R\Omega^2} < 1$, giving the critical speed:
> $$\Omega_c = \sqrt{\frac{g}{R}} = \sqrt{\frac{9.81\ \text{m/s}^2}{0.40\ \text{m}}} = 4.952\ \text{rad/s}$$
>
> **Step 3. Compute $\theta_0$ and small-oscillation frequency at $\Omega = 8.0\ \text{rad/s}$.**
> $$\cos\theta_0 = \frac{9.81\ \text{m/s}^2}{(0.40\ \text{m})(8.0\ \text{rad/s})^2} = \frac{9.81}{25.60} = 0.38320 \implies \theta_0 = 67.47^\circ\ (1.1775\ \text{rad})$$
> Second derivative at $\theta_0$ (using $g = R\Omega^2\cos\theta_0$):
> $$\left.\frac{d^2 V_{\text{eff}}}{d\theta^2}\right|_{\theta_0} = mR^2\Omega^2\sin^2\theta_0 > 0 \quad (\text{stable minimum})$$
> Dividing by rotational inertia $mR^2$ gives the small-oscillation frequency:
> $$\omega_{\text{osc}} = \sqrt{\frac{mR^2\Omega^2\sin^2\theta_0}{mR^2}} = \Omega\sin\theta_0 = (8.0\ \text{rad/s})\sin 67.47^\circ = 7.389\ \text{rad/s}$$
>
> **Step 4. Compare $E = T + V$ and $h = T_2 - T_0 + V$ at $\theta = 60^\circ$, $\dot{\theta} = 2.0\ \text{rad/s}$.**
> $$T_2 = \frac{1}{2}(0.50\ \text{kg})(0.40\ \text{m})^2(2.0\ \text{rad/s})^2 = 0.1600\ \text{J}$$
> $$T_0 = \frac{1}{2}(0.50\ \text{kg})(0.40\ \text{m})^2(8.0\ \text{rad/s})^2\sin^2 60^\circ = 1.9200\ \text{J}$$
> $$V = -(0.50\ \text{kg})(9.81\ \text{m/s}^2)(0.40\ \text{m})\cos 60^\circ = -0.9810\ \text{J}$$
> $$E = T_2 + T_0 + V = 0.1600 + 1.9200 - 0.9810 = +1.099\ \text{J} \quad (\text{not conserved})$$
> $$h = T_2 - T_0 + V = 0.1600 - 1.9200 - 0.9810 = -2.741\ \text{J} \quad (\text{conserved})$$
>
> > [!success] Answer
> > (a) $\Omega_c = 4.95\ \text{rad/s}$. (b) $\theta_0 = 67.5^\circ$, $\omega_{\text{osc}} = 7.39\ \text{rad/s}$. (c) $E = +1.10\ \text{J}$ (varies as motor supplies torque), while $h = -2.74\ \text{J}$ (strictly conserved).

> [!example] Worked Example 7. Small-oscillation natural frequencies of a planar double pendulum
> A planar double pendulum (Figure 1b) has equal point bob masses $m_1 = m_2 = m = 1.0\ \text{kg}$ and equal massless rod lengths $l_1 = l_2 = l = 0.981\ \text{m}$. Using quadratic forms for $T$ and $V$ in small angles $(\theta_1, \theta_2)$, find the mass matrix $\mathbf{M}$, stiffness matrix $\mathbf{K}$, both natural frequencies $\omega_1$ and $\omega_2$, and the mode-shape amplitude ratios $A_2 / A_1$. *(Based on Taylor Sec. 11.4 and Goldstein Ch. 6)*
>
> **Basis.** Small angles ($\sin\theta_i \approx \theta_i$, $\cos\theta_i \approx 1 - \frac{1}{2}\theta_i^2$, $\cos(\theta_1 - \theta_2) \approx 1$); $g = 9.81\ \text{m/s}^2$ so $g/l = 10.00\ \text{s}^{-2}$.
>
> **Step 1. Write small-angle $T$ and $V$ and read off $\mathbf{M}$ and $\mathbf{K}$.**
> Bob speeds squared to quadratic order: $v_1^2 = l^2\dot{\theta}_1^2$ and $v_2^2 \approx l^2(\dot{\theta}_1^2 + 2\dot{\theta}_1\dot{\theta}_2 + \dot{\theta}_2^2)$:
> $$T \approx \frac{1}{2}ml^2\left(2\dot{\theta}_1^2 + 2\dot{\theta}_1\dot{\theta}_2 + \dot{\theta}_2^2\right) \implies \mathbf{M} = ml^2\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$$
> Potential energy relative to the hanging equilibrium ($V(0,0) = 0$):
> $$V = mgl(1 - \cos\theta_1) + mgl\bigl[(1 - \cos\theta_1) + (1 - \cos\theta_2)\bigr] \approx \frac{1}{2}mgl\left(2\theta_1^2 + \theta_2^2\right) \implies \mathbf{K} = mgl\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$$
>
> **Step 2. Solve $\det(\mathbf{K} - \omega^2\mathbf{M}) = 0$.**
> Let $u = \frac{\omega^2 l}{g}$. Dividing each entry by $mgl$ gives:
> $$\det\begin{bmatrix} 2 - 2u & -u \\ -u & 1 - u \end{bmatrix} = (2 - 2u)(1 - u) - u^2 = u^2 - 4u + 2 = 0$$
> $$u = \frac{4 \pm \sqrt{16 - 8}}{2} = 2 \pm \sqrt{2}$$
> $$u_1 = 2 - \sqrt{2} = 0.5858, \qquad u_2 = 2 + \sqrt{2} = 3.4142$$
>
> **Step 3. Compute natural frequencies and mode ratios.**
> Using $g/l = (9.81\ \text{m/s}^2)/(0.981\ \text{m}) = 10.00\ \text{s}^{-2}$:
> $$\omega_1 = \sqrt{u_1(g/l)} = \sqrt{0.5858(10.00\ \text{s}^{-2})} = 2.420\ \text{rad/s} \quad (f_1 = 0.385\ \text{Hz})$$
> $$\omega_2 = \sqrt{u_2(g/l)} = \sqrt{3.4142(10.00\ \text{s}^{-2})} = 5.843\ \text{rad/s} \quad (f_2 = 0.930\ \text{Hz})$$
> From the first row of $(\mathbf{K} - \omega^2\mathbf{M})\mathbf{A} = \mathbf{0}$, $(2 - 2u)A_1 - u A_2 = 0 \implies \frac{A_2}{A_1} = \frac{2 - 2u}{u}$:
> $$\text{Mode 1:}\quad \frac{A_2}{A_1} = \frac{2 - 2(2 - \sqrt{2})}{2 - \sqrt{2}} = +\sqrt{2} = +1.414 \quad (\text{in-phase})$$
> $$\text{Mode 2:}\quad \frac{A_2}{A_1} = \frac{2 - 2(2 + \sqrt{2})}{2 + \sqrt{2}} = -\sqrt{2} = -1.414 \quad (\text{out-of-phase})$$
>
> > [!success] Answer
> > $\omega_1 = 2.42\ \text{rad/s}$ ($f_1 = 0.385\ \text{Hz}$, in-phase $A_2/A_1 = +\sqrt{2}$); $\omega_2 = 5.84\ \text{rad/s}$ ($f_2 = 0.930\ \text{Hz}$, out-of-phase $A_2/A_1 = -\sqrt{2}$).


---

## 5. Hamiltonian mechanics: Legendre transformation and Hamilton's canonical equations

### 5.1 Why shift from velocities to canonical momenta

Lagrange's equations produce $n$ coupled **second-order** ordinary differential equations in configuration space $(q_1, \dots, q_n)$. For numerical simulation, optimal control, and geometric stability analysis, engineers prefer a symmetric system of $2n$ **first-order** equations ($\dot{\mathbf{z}} = \mathbf{f}(\mathbf{z}, t)$). **Hamiltonian mechanics** achieves this by trading the velocities $\dot{q}_j$ for the canonical momenta $p_j = \frac{\partial L}{\partial \dot{q}_j}$ as independent state variables *(Goldstein Sec. 8.1, p. 334; Taylor Sec. 13.1, p. 522)*.

### 5.2 The Legendre transformation and Hamilton's equations

To switch independent variables from $(q, \dot{q}, t)$ to $(q, p, t)$ without losing information, apply the **Legendre transformation** to $L$ *(Goldstein Sec. 8.1, p. 334; Taylor Sec. 13.2)*:

> [!info] The Hamiltonian ($H$) and Hamilton's canonical equations
> The **Hamiltonian** $H(q_1, \dots, q_n, p_1, \dots, p_n, t)$ is defined by the Legendre transform of $L$:
>
> $$H(q, p, t) = \sum_{j=1}^{n} p_j \dot{q}_j - L(q, \dot{q}, t), \qquad \text{with every } \dot{q}_j \text{ eliminated in favor of } (q, p, t)$$
>
> Its $2n$ first-order equations of motion are **Hamilton's canonical equations**:
>
> $$\dot{q}_j = \frac{\partial H}{\partial p_j}, \qquad \dot{p}_j = -\frac{\partial H}{\partial q_j}, \qquad j = 1, 2, \dots, n$$
>
> Time-rate identity: $\frac{dH}{dt} = \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$.
>
> Units: $H$ is in joules ($\text{J}$).
>
> *(Goldstein Sec. 8.1; Taylor Sec. 13.2-13.3)*

The derivation uses total differentials from [[Partial Differentiation]]. Differentiating $H = \sum p_j\dot{q}_j - L$ gives:

$$dH = \sum_{j=1}^{n} \left(\dot{q}_j\,dp_j + p_j\,d\dot{q}_j - \frac{\partial L}{\partial q_j}\,dq_j - \frac{\partial L}{\partial \dot{q}_j}\,d\dot{q}_j\right) - \frac{\partial L}{\partial t}\,dt$$

Because $p_j = \frac{\partial L}{\partial \dot{q}_j}$, the $d\dot{q}_j$ terms cancel identically. Using Lagrange's equation $\frac{\partial L}{\partial q_j} = \dot{p}_j$ simplifies the differential to:

$$dH = \sum_{j=1}^{n} \left(\dot{q}_j\,dp_j - \dot{p}_j\,dq_j\right) - \frac{\partial L}{\partial t}\,dt$$

Matching coefficients against the total differential $dH = \sum \left(\frac{\partial H}{\partial q_j}\,dq_j + \frac{\partial H}{\partial p_j}\,dp_j\right) + \frac{\partial H}{\partial t}\,dt$ directly produces $\dot{q}_j = \frac{\partial H}{\partial p_j}$, $\dot{p}_j = -\frac{\partial H}{\partial q_j}$, and $\frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$ *(Goldstein Sec. 8.1, p. 334)*.

Notice that $H$ has the same numerical value as the Jacobi energy function $h$ from Section 4.2, except $H$ must be written strictly as a function of $(q, p, t)$ with **zero** $\dot{q}_j$ left inside. When constraints are scleronomic ($T = T_2$) and $V = V(q)$, $H$ equals total mechanical energy $T + V$ rewritten in terms of $p_j$.

> [!tip] Quick fact
> Two rules prevent 90% of Hamiltonian mistakes: (1) eliminate every $\dot{q}_j$ using $\dot{q}_j = \dot{q}_j(q, p)$ **before** computing $\frac{\partial H}{\partial q_j}$ and $\frac{\partial H}{\partial p_j}$; (2) keep the minus sign on $\dot{p}_j = -\frac{\partial H}{\partial q_j}$, while $\dot{q}_j = +\frac{\partial H}{\partial p_j}$ carries a plus sign. *(Taylor Sec. 13.2)*

### 5.3 Cyclic coordinates in Hamiltonian mechanics

If $q_k$ is absent from $H$ ($\frac{\partial H}{\partial q_k} = 0$), then $\dot{p}_k = -\frac{\partial H}{\partial q_k} = 0$, so $p_k = \alpha_k = \text{const}$ immediately. Better still, because $p_k$ is a known constant, you can substitute $p_k = \alpha_k$ directly into $H$, dropping $q_k$ and $p_k$ from the problem and reducing the system from $n$ DOF to $n - 1$ DOF *(Goldstein Sec. 8.2, p. 343; Taylor Sec. 13.3)*. (When you want to keep Lagrangian form for the non-cyclic coordinates while eliminating cyclic ones, **Routh's procedure** applies the Legendre transform only to the cyclic coordinates to form the Routhian $R = \sum_{\text{cyclic}} p_k\dot{q}_k - L$.)

![[dyn-opt-05-legendre-hamilton-structure.webp|480]]
*Figure 5. (a) Legendre transform mapping $n$ second-order Euler-Lagrange equations to $2n$ first-order Hamilton equations; (b) reduced 1-DOF radial effective potential $V_{\text{eff}}(r)$ for the central-force Hookean particle in Worked Example 9. Based on Goldstein Sec. 8.1 and Taylor Sec. 13.3.*

> [!example] Worked Example 8. Hamiltonian formulation of a massive-pulley Atwood machine
> Revisit the massive-pulley Atwood machine from Worked Example 1 without the spring ($m_1 = 3.0\ \text{kg}$, $m_2 = 5.0\ \text{kg}$, uniform solid-disk pulley $M = 4.0\ \text{kg}$, $R = 0.20\ \text{m}$). (a) Using downward displacement $y$ of $m_2$ as the coordinate, find $L(y, \dot{y})$, canonical momentum $p_y$, and Hamiltonian $H(y, p_y)$. (b) Write and solve Hamilton's equations starting from rest at $y(0) = 0$. (c) Evaluate $p_y$, velocity $v$, displacement $y$, and $H$ at $t = 1.5\ \text{s}$. *(Based on Taylor Sec. 13.2)*
>
> **Basis.** Scleronomic constraints; $m_{\text{eff}} = m_1 + m_2 + \frac{1}{2}M = 10.00\ \text{kg}$ from Example 1; $g = 9.81\ \text{m/s}^2$; datum $V = 0$ at $y = 0$.
>
> **Step 1. Form $L$, compute $p_y$, and invert for $\dot{y}(p_y)$.**
> $$T = \frac{1}{2}m_{\text{eff}}\dot{y}^2, \qquad V = -(m_2 - m_1)gy$$
> $$L = \frac{1}{2}m_{\text{eff}}\dot{y}^2 + (m_2 - m_1)gy$$
> $$p_y = \frac{\partial L}{\partial \dot{y}} = m_{\text{eff}}\dot{y} \implies \dot{y} = \frac{p_y}{m_{\text{eff}}}$$
>
> **Step 2. Construct $H(y, p_y) = p_y\dot{y} - L$.**
> $$H(y, p_y) = p_y\left(\frac{p_y}{m_{\text{eff}}}\right) - \left[\frac{1}{2}m_{\text{eff}}\left(\frac{p_y}{m_{\text{eff}}}\right)^2 + (m_2 - m_1)gy\right] = \frac{p_y^2}{2m_{\text{eff}}} - (m_2 - m_1)gy$$
> Because constraints are scleronomic and $V$ is velocity-independent, $H = T + V$.
>
> **Step 3. Apply Hamilton's canonical equations.**
> $$\dot{y} = \frac{\partial H}{\partial p_y} = \frac{p_y}{m_{\text{eff}}}$$
> $$\dot{p}_y = -\frac{\partial H}{\partial y} = +(m_2 - m_1)g$$
> Combining the two gives constant acceleration:
> $$\ddot{y} = \frac{\dot{p}_y}{m_{\text{eff}}} = \frac{(m_2 - m_1)g}{m_{\text{eff}}} = \frac{(5.0\ \text{kg} - 3.0\ \text{kg})(9.81\ \text{m/s}^2)}{10.00\ \text{kg}} = 1.962\ \text{m/s}^2$$
>
> **Step 4. Evaluate state at $t = 1.5\ \text{s}$ from rest ($y(0) = 0$, $p_y(0) = 0$).**
> $$p_y(1.5\ \text{s}) = (m_2 - m_1)gt = (2.0\ \text{kg})(9.81\ \text{m/s}^2)(1.5\ \text{s}) = 29.43\ \text{kg}\cdot\text{m/s}$$
> $$v(1.5\ \text{s}) = \frac{p_y}{m_{\text{eff}}} = \frac{29.43\ \text{kg}\cdot\text{m/s}}{10.00\ \text{kg}} = 2.943\ \text{m/s}$$
> $$y(1.5\ \text{s}) = \frac{1}{2}at^2 = \frac{1}{2}(1.962\ \text{m/s}^2)(1.5\ \text{s})^2 = 2.207\ \text{m}$$
> $$H = \frac{(29.43\ \text{kg}\cdot\text{m/s})^2}{2(10.00\ \text{kg})} - (19.62\ \text{N})(2.2073\ \text{m}) = 43.31\ \text{J} - 43.31\ \text{J} = 0.00\ \text{J}$$
> Since $\frac{\partial H}{\partial t} = 0$, $H$ stays equal to its initial value $0\ \text{J}$.
>
> > [!success] Answer
> > (a) $H = \frac{p_y^2}{2m_{\text{eff}}} - (m_2 - m_1)gy$. (b) $\dot{y} = p_y / m_{\text{eff}}$ and $\dot{p}_y = (m_2 - m_1)g$, so $a = 1.96\ \text{m/s}^2$. (c) At $t = 1.5\ \text{s}$: $p_y = 29.4\ \text{kg}\cdot\text{m/s}$, $v = 2.94\ \text{m/s}$, $y = 2.21\ \text{m}$, $H = 0\ \text{J}$ (conserved).

> [!example] Worked Example 9. Central-force particle in polar coordinates: cyclic Hamiltonian reduction
> A puck of mass $m = 0.50\ \text{kg}$ slides on a frictionless horizontal table while tethered to the origin by a linear elastic cord of stiffness $k = 50\ \text{N/m}$ and zero unstretched length ($V = \frac{1}{2}kr^2$). At $t = 0$, the puck is released at $r = 0.40\ \text{m}$ with $\dot{r} = 0$ and $\dot{\phi} = 6.0\ \text{rad/s}$. (a) Derive $H(r, \phi, p_r, p_\phi)$ and all four Hamilton equations. (b) Use the cyclic coordinate $\phi$ to reduce the radial motion to a 1-DOF effective potential $V_{\text{eff}}(r)$, then compute the circular-orbit equilibrium radius $r_{\text{eq}}$ and initial radial acceleration $\ddot{r}(0)$. *(Based on Taylor Sec. 13.3 and Goldstein Sec. 8.2)*
>
> **Basis.** Planar polar coordinates $(r, \phi)$; horizontal table so gravity drops out; $V(r) = \frac{1}{2}kr^2$.
>
> **Step 1. Form $L$ and canonical momenta $p_r, p_\phi$.**
> $$L = \frac{1}{2}m(\dot{r}^2 + r^2\dot{\phi}^2) - \frac{1}{2}kr^2$$
> $$p_r = \frac{\partial L}{\partial \dot{r}} = m\dot{r} \implies \dot{r} = \frac{p_r}{m}$$
> $$p_\phi = \frac{\partial L}{\partial \dot{\phi}} = mr^2\dot{\phi} \implies \dot{\phi} = \frac{p_\phi}{mr^2}$$
>
> **Step 2. Build $H(r, p_r, p_\phi)$ and write Hamilton's equations.**
> $$H = \frac{p_r^2}{2m} + \frac{p_\phi^2}{2mr^2} + \frac{1}{2}kr^2$$
> $$\dot{r} = \frac{\partial H}{\partial p_r} = \frac{p_r}{m}, \qquad \dot{\phi} = \frac{\partial H}{\partial p_\phi} = \frac{p_\phi}{mr^2}$$
> $$\dot{p}_r = -\frac{\partial H}{\partial r} = \frac{p_\phi^2}{mr^3} - kr, \qquad \dot{p}_\phi = -\frac{\partial H}{\partial \phi} = 0$$
>
> **Step 3. Evaluate conserved $p_\phi$, total energy $H$, and equilibrium radius $r_{\text{eq}}$.**
> $$p_\phi = (0.50\ \text{kg})(0.40\ \text{m})^2(6.0\ \text{rad/s}) = 0.480\ \text{kg}\cdot\text{m}^2/\text{s} = \text{const}$$
> $$H = 0 + \frac{(0.480\ \text{kg}\cdot\text{m}^2/\text{s})^2}{2(0.50\ \text{kg})(0.40\ \text{m})^2} + \frac{1}{2}(50\ \text{N/m})(0.40\ \text{m})^2 = 1.44\ \text{J} + 4.00\ \text{J} = 5.44\ \text{J}$$
> Defining $V_{\text{eff}}(r) = \frac{p_\phi^2}{2mr^2} + \frac{1}{2}kr^2$ (Figure 5b), radial equilibrium satisfies $\frac{dV_{\text{eff}}}{dr} = 0$:
> $$\frac{p_\phi^2}{mr_{\text{eq}}^3} = kr_{\text{eq}} \implies r_{\text{eq}} = \left(\frac{p_\phi^2}{mk}\right)^{1/4} = \left[\frac{(0.480\ \text{kg}\cdot\text{m}^2/\text{s})^2}{(0.50\ \text{kg})(50\ \text{N/m})}\right]^{1/4} = 0.3098\ \text{m}$$
>
> **Step 4. Compute initial radial acceleration at $r = 0.40\ \text{m}$.**
> $$\dot{p}_r(0) = \frac{(0.480\ \text{kg}\cdot\text{m}^2/\text{s})^2}{(0.50\ \text{kg})(0.40\ \text{m})^3} - (50\ \text{N/m})(0.40\ \text{m}) = 7.20\ \text{N} - 20.00\ \text{N} = -12.80\ \text{N}$$
> $$\ddot{r}(0) = \frac{\dot{p}_r(0)}{m} = \frac{-12.80\ \text{N}}{0.50\ \text{kg}} = -25.6\ \text{m/s}^2 \quad (\text{inward toward } r_{\text{eq}})$$
>
> > [!success] Answer
> > (a) $H = \frac{p_r^2}{2m} + \frac{p_\phi^2}{2mr^2} + \frac{1}{2}kr^2$; $p_\phi = 0.480\ \text{kg}\cdot\text{m}^2/\text{s}$ is constant. (b) $r_{\text{eq}} = 0.310\ \text{m}$, $H = 5.44\ \text{J}$, $\ddot{r}(0) = -25.6\ \text{m/s}^2$.

---

## 6. Phase space and Poisson brackets

### 6.1 Phase-space geometry and separatrices

The $2n$-dimensional space with coordinates $\mathbf{z} = (q_1, \dots, q_n, p_1, \dots, p_n)$ is **phase space** *(Goldstein Sec. 8.1; Taylor Sec. 13.4)*. Unlike configuration space, where two trajectories can cross each other at the same position with different velocities, **two distinct trajectories of an autonomous Hamiltonian system do not intersect in phase space**, because every point $(q, p)$ uniquely determines the future evolution $(\dot{q}, \dot{p})$ via Hamilton's first-order equations.

For a 1-DOF conservative autonomous system ($H(q, p) = E = \text{const}$), phase-space trajectories are simply the **level curves** of $H(q, p)$ in the $(q, p)$ plane (connecting directly to level curves in [[Partial Differentiation]]):

- **Simple harmonic oscillator ($H = \frac{p^2}{2m} + \frac{1}{2}kq^2$):** Concentric ellipses centered on the stable equilibrium $(0, 0)$ (a **center**).
- **Nonlinear pendulum ($H = \frac{p_\theta^2}{2I_O} + mgl(1 - \cos\theta)$):** Three distinct regimes (Figure 6a):
  1. **Libration ($H < 2mgl$):** Closed loops circling the stable hanging center $(\theta, p_\theta) = (0, 0)$.
  2. **Rotation ($H > 2mgl$):** Open wavy curves extending across all $\theta$ (continuous spinning over the top).
  3. **Separatrix ($H = H_{\text{sep}} = 2mgl$):** The critical boundary connecting the unstable upright equilibria (**saddle points**) at $(\pm\pi, 0)$.

### 6.2 Poisson brackets and constants of motion

For any two smooth functions $f(q, p, t)$ and $g(q, p, t)$ on phase space, the **Poisson bracket** measures how $f$ evolves along the Hamiltonian flow generated by $g$ *(Goldstein Sec. 9.5, p. 388)*:

> [!info] Poisson bracket ($\{f, g\}$)
> The **Poisson bracket** of two phase-space functions $f(q, p, t)$ and $g(q, p, t)$ is:
>
> $$\{f, g\} = \sum_{j=1}^{n} \left(\frac{\partial f}{\partial q_j}\frac{\partial g}{\partial p_j} - \frac{\partial f}{\partial p_j}\frac{\partial g}{\partial q_j}\right)$$
>
> Fundamental canonical brackets: $\{q_i, q_j\} = 0$, $\{p_i, p_j\} = 0$, $\{q_i, p_j\} = \delta_{ij}$.
>
> Total time evolution of any observable $f(q, p, t)$:
> $$\frac{df}{dt} = \{f, H\} + \frac{\partial f}{\partial t}$$
>
> *(Goldstein Sec. 9.5-9.6)*

Using the multivariable chain rule and Hamilton's equations, any function $f(q, p)$ without explicit time dependence is a **constant of motion** if and only if its Poisson bracket with the Hamiltonian vanishes: $\{f, H\} = 0$. Hamilton's equations themselves condense into $\dot{q}_j = \{q_j, H\}$ and $\dot{p}_j = \{p_j, H\}$.

### 6.3 Liouville's theorem on phase-space volume

Imagine releasing a small cloud of initial conditions occupying a volume $\mathcal{V}_0$ in $2n$-dimensional phase space (representing sensor uncertainty or manufacturing tolerances in a dynamic system). How does that volume change over time? Treat the phase-space velocity vector $\dot{\mathbf{z}} = (\dot{q}_1, \dots, \dot{q}_n, \dot{p}_1, \dots, \dot{p}_n)$ like a fluid velocity field and compute its divergence using Clairaut's equality of mixed partials from [[Partial Differentiation]] *(Goldstein Sec. 9.9, p. 419; Taylor Sec. 13.4)*:

$$\nabla_{\mathbf{z}} \cdot \dot{\mathbf{z}} = \sum_{j=1}^{n} \left(\frac{\partial \dot{q}_j}{\partial q_j} + \frac{\partial \dot{p}_j}{\partial p_j}\right) = \sum_{j=1}^{n} \left(\frac{\partial^2 H}{\partial q_j \partial p_j} - \frac{\partial^2 H}{\partial p_j \partial q_j}\right) = 0$$

Zero divergence means **Hamiltonian phase-space flow is incompressible**. This is **Liouville's theorem**: although a phase-space cloud shears and stretches into complex filaments as time advances, its total $2n$-dimensional phase volume $\mathcal{V}(t)$ remains strictly constant ($\mathcal{V}(t) = \mathcal{V}_0$). By contrast, adding linear viscous damping ($F_d = -c\dot{q}$) yields $\nabla_{\mathbf{z}} \cdot \dot{\mathbf{z}} = -c/m < 0$, causing phase-space area to shrink exponentially as $\mathcal{V}(t) = \mathcal{V}_0 e^{-(c/m)t}$ toward an equilibrium attractor (Figure 6b).

![[dyn-opt-06-phase-space-pendulum-liouville.webp|480]]
*Figure 6. (a) Nonlinear pendulum phase portrait showing closed libration orbits, the separatrix $H_{\text{sep}} = 23.54\ \text{J}$, upright saddles at $\pm\pi$, and open rotation curves (Example 10); (b) Liouville's theorem comparing area-preserving Hamiltonian shear against exponential contraction under viscous damping. Based on Taylor Sec. 13.4 and Goldstein Sec. 9.9.*

> [!tip] Quick fact
> Liouville's theorem is why standard Runge-Kutta integrators drift in energy over millions of orbital or vibration cycles (they slightly expand or contract phase area), whereas **symplectic integrators** preserve phase-space area and keep energy errors bounded indefinitely. *(Goldstein Sec. 9.9, p. 419)*

> [!example] Worked Example 10. Nonlinear pendulum separatrix threshold and Poisson-bracket conservation
> (a) A point-mass pendulum ($m = 2.0\ \text{kg}$, massless rigid rod $l = 0.60\ \text{m}$, $I_O = ml^2$) is launched from its bottom equilibrium ($\theta = 0$). Compute the separatrix energy $H_{\text{sep}}$ and critical launch speed $\omega_{\text{sep}}$. Then classify the motion and find either the maximum swing angle $\theta_{\max}$ (if librating) or the angular speed at the top $\theta = \pi$ (if rotating) for two launches: Case A ($\omega_0 = 6.0\ \text{rad/s}$) and Case B ($\omega_0 = 9.0\ \text{rad/s}$). (b) For a 2D particle in a central potential $V(r)$ where $r = \sqrt{x^2 + y^2}$, verify via Poisson brackets that $L_z = x p_y - y p_x$ is conserved. *(Based on Taylor Sec. 13.4 and Goldstein Sec. 9.5)*
>
> **Basis.** $I_O = ml^2 = (2.0\ \text{kg})(0.60\ \text{m})^2 = 0.720\ \text{kg}\cdot\text{m}^2$; $V(\theta) = mgl(1 - \cos\theta)$; $g = 9.81\ \text{m/s}^2$.
>
> **Step 1. Compute separatrix energy and critical launch speed at $\theta = 0$.**
> $$H_{\text{sep}} = V(\pi) = 2mgl = 2(2.0\ \text{kg})(9.81\ \text{m/s}^2)(0.60\ \text{m}) = 23.544\ \text{J}$$
> $$p_{\text{sep}}(0) = \sqrt{2I_O H_{\text{sep}}} = \sqrt{2(0.720\ \text{kg}\cdot\text{m}^2)(23.544\ \text{J})} = 5.823\ \text{kg}\cdot\text{m}^2/\text{s}$$
> $$\omega_{\text{sep}}(0) = \frac{p_{\text{sep}}(0)}{I_O} = \frac{5.823}{0.720} = 8.087\ \text{rad/s}$$
>
> **Step 2. Classify Case A ($\omega_0 = 6.0\ \text{rad/s}$) and Case B ($\omega_0 = 9.0\ \text{rad/s}$).**
> Case A:
> $$H_A = \frac{1}{2}I_O\omega_0^2 = \frac{1}{2}(0.720\ \text{kg}\cdot\text{m}^2)(6.0\ \text{rad/s})^2 = 12.96\ \text{J} < H_{\text{sep}} \quad (\text{libration})$$
> At maximum swing ($\dot{\theta} = 0$), $mgl(1 - \cos\theta_{\max}) = H_A$:
> $$\cos\theta_{\max} = 1 - \frac{H_A}{mgl} = 1 - \frac{12.96\ \text{J}}{11.772\ \text{J}} = -0.1009 \implies \theta_{\max} = 95.79^\circ$$
> Case B:
> $$H_B = \frac{1}{2}(0.720\ \text{kg}\cdot\text{m}^2)(9.0\ \text{rad/s})^2 = 29.16\ \text{J} > H_{\text{sep}} \quad (\text{rotation})$$
> At the top ($\theta = \pi$, $V = H_{\text{sep}}$):
> $$\omega_{\text{top}} = \sqrt{\frac{2(H_B - H_{\text{sep}})}{I_O}} = \sqrt{\frac{2(29.16\ \text{J} - 23.544\ \text{J})}{0.720\ \text{kg}\cdot\text{m}^2}} = 3.950\ \text{rad/s}$$
>
> **Step 3. Verify $\{L_z, H\} = 0$ for $H = \frac{p_x^2 + p_y^2}{2m} + V(r)$.**
> Using $\frac{\partial V}{\partial x} = V'(r)\frac{x}{r}$ and $\frac{\partial V}{\partial y} = V'(r)\frac{y}{r}$:
> $$\{L_z, H\} = \left(\frac{\partial L_z}{\partial x}\frac{\partial H}{\partial p_x} - \frac{\partial L_z}{\partial p_x}\frac{\partial H}{\partial x}\right) + \left(\frac{\partial L_z}{\partial y}\frac{\partial H}{\partial p_y} - \frac{\partial L_z}{\partial p_y}\frac{\partial H}{\partial y}\right)$$
> $$\{L_z, H\} = \left(p_y \frac{p_x}{m} - (-y)V'(r)\frac{x}{r}\right) + \left((-p_x)\frac{p_y}{m} - x V'(r)\frac{y}{r}\right) = \frac{p_x p_y - p_x p_y}{m} + \frac{xy - xy}{r}V'(r) = 0$$
> Because $\frac{\partial L_z}{\partial t} = 0$ and $\{L_z, H\} = 0$, we obtain $\frac{dL_z}{dt} = 0$, so angular momentum is conserved.
>
> > [!success] Answer
> > (a) $H_{\text{sep}} = 23.54\ \text{J}$, $\omega_{\text{sep}} = 8.09\ \text{rad/s}$; Case A librates to $\theta_{\max} = 95.8^\circ$; Case B rotates with $\omega_{\text{top}} = 3.95\ \text{rad/s}$. (b) $\{L_z, H\} = 0 \implies L_z = \text{const}$.


---

## 7. Self-checks

> [!question]- 1. Why does rolling without slipping along a fixed inclined plane give a holonomic constraint, whereas a sphere rolling without slipping on a flat 2D table gives a nonholonomic constraint?
> > [!success]- Answer
> > On a 1D ramp, $\dot{s} = R\dot{\phi}$ integrates directly to the algebraic coordinate relation $s - R\phi = \text{const}$ and lowers the configuration space dimension by 1. On a 2D table, the no-slip velocity relations ($\dot{x} = R\omega_y$, $\dot{y} = -R\omega_x$) cannot be integrated into algebraic relations among $(x, y)$ and the three orientation angles because rolling around a closed loop on the table changes the sphere's final orientation.

> [!question]- 2. A student writes $L = T + V$ instead of $L = T - V$ for a simple mass-spring oscillator ($T = \frac{1}{2}m\dot{x}^2$, $V = \frac{1}{2}kx^2$). What differential equation does the Euler-Lagrange equation produce, and how does that warn you immediately?
> > [!success]- Answer
> > With $L = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$, $\frac{d}{dt}(m\dot{x}) - kx = 0 \implies m\ddot{x} - kx = 0$, whose solutions are runaway exponentials $e^{\pm\sqrt{k/m}\,t}$ instead of sines and cosines. A minus sign on the restoring stiffness term in a stable conservative system is an instant red flag that $L$ was formed with the wrong sign.

> [!question]- 3. When using a Lagrange multiplier $\lambda$ to find the normal force on a bead sliding off a smooth dome of radius $R$, why must you keep the radial coordinate $r$ free inside $L$ instead of setting $r = R$ at the start?
> > [!success]- Answer
> > Setting $r = R$ inside $L$ before differentiating removes $r$ from the Euler-Lagrange equations completely, so you never generate an $r$-equation containing $\lambda \frac{\partial f}{\partial r}$. Keep $r$ free in $L(r, \theta, \dot{r}, \dot{\theta})$, write both Euler-Lagrange equations with $f(r) = r - R = 0$ ($\frac{\partial f}{\partial r} = 1$, $\frac{\partial f}{\partial \theta} = 0$), and substitute $r = R$, $\dot{r} = \ddot{r} = 0$ only afterward to solve for $N = \lambda$.

> [!question]- 4. For a bead on a hoop spinning at constant angular speed $\Omega$ (Worked Example 6), why is the Jacobi integral $h$ conserved while total mechanical energy $E = T + V$ is not?
> > [!success]- Answer
> > Because $\Omega$ is constant, time $t$ does not appear explicitly in $L(\theta, \dot{\theta})$, so $\frac{dh}{dt} = -\frac{\partial L}{\partial t} = 0$ guarantees $h = T_2 - T_0 + V$ is strictly conserved. However, the constraint $\phi = \Omega t$ is rheonomic (time-dependent), so the motor maintaining constant $\Omega$ must supply torque and do real work whenever the bead changes its radial distance $R\sin\theta$ from the spin axis; that motor work changes $E = T + V$.

> [!question]- 5. In Worked Example 3 (cart-pendulum), $x$ is cyclic so $p_x = (M+m)\dot{x} + ml\dot{\theta}\cos\theta$ is constant. Why is $p_x$ not simply $M\dot{x}$?
> > [!success]- Answer
> > Generalized momentum $p_x = \frac{\partial L}{\partial \dot{x}}$ differentiates the **total** kinetic energy of every body whose position depends on $x$. Because the pendulum bob's horizontal coordinate is $x_b = x + l\sin\theta$, the bob carries horizontal velocity $\dot{x} + l\dot{\theta}\cos\theta$, so $p_x$ equals the total horizontal linear momentum of the entire cart-plus-bob system.

> [!question]- 6. A student converts $L(q, \dot{q}) = \frac{1}{2}m\dot{q}^2 - V(q)$ into $H = p\dot{q} - L$ and leaves $\dot{q}$ inside $H$ before computing $\frac{\partial H}{\partial q}$ and $\frac{\partial H}{\partial p}$. What goes wrong?
> > [!success]- Answer
> > Hamilton's equations assume $q$ and $p$ are the independent variables. If $\dot{q}$ is not eliminated via $\dot{q} = p/m$ (or $\dot{q} = \dot{q}(q, p)$ when inertia depends on $q$, such as $p_\phi = mr^2\dot{\phi}$), then $\frac{\partial H}{\partial q}$ misses the $q$-dependence hidden inside $\dot{q}(q, p)$ and fails to produce the centrifugal term $\frac{p_\phi^2}{mr^3}$.

> [!question]- 7. Why can two distinct phase-space trajectories of an autonomous Hamiltonian system never cross, and what happens to a phase-space area patch if viscous damping is turned on?
> > [!success]- Answer
> > In phase space, Hamilton's equations are first-order ODEs that assign one unique velocity vector $(\dot{q}, \dot{p})$ to every point $(q, p)$; crossing trajectories would require two different future states from one identical initial state and contradict ODE uniqueness. Under conservative Hamiltonian flow, $\nabla\cdot\dot{\mathbf{z}} = 0$ preserves phase area (Liouville's theorem), whereas viscous damping makes $\nabla\cdot\dot{\mathbf{z}} = -c/m < 0$ so phase area shrinks exponentially toward equilibrium.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Although Lagrangian and Hamiltonian mechanics are optional enrichment topics outside the core PRC ME board syllabus, these five rapid patterns apply directly to graduate dynamics exams, university finals, and coupled vibration derivations in [[Vibrations]].

### Pattern 1: Building the Lagrangian for a multi-body mechanism
- **Spot it:** Two or more connected rigid bodies (pulley-blocks, rolling wheel on moving wedge, cart-pendulum, double pendulum) asking for equations of motion or accelerations.
- **3-Minute Steps:**
  1. Count $n = (\text{raw coordinates}) - (\text{holonomic constraints})$ and pick $n$ clean generalized coordinates $q_j$.
  2. Write each body's mass-center position $(x_G, y_G)$ and angle $\theta$ in terms of $q_j$; differentiate to get $\dot{x}_G, \dot{y}_G, \dot{\theta}$.
  3. Sum $T = \sum \left(\frac{1}{2}m v_G^2 + \frac{1}{2}I_G\omega^2\right)$ and $V = \sum mgy_G + \sum \frac{1}{2}k s^2$, then form $L = T - V$.
- **Traps & conventions:** Never forget the rotational term $\frac{1}{2}I_G\omega^2$ for massive pulleys and rolling cylinders, and never drop the cross term $2l\dot{x}\dot{\theta}\cos\theta$ when expanding $v_b^2 = \dot{x}_b^2 + \dot{y}_b^2$.
- **Sanity check:** Every term in $T$, $V$, and $L$ must have units of joules ($\text{kg}\cdot\text{m}^2/\text{s}^2$).

### Pattern 2: Running Euler-Lagrange cleanly without missing chain-rule terms
- **Spot it:** Asked to derive the ODE(s) from an assembled $L(q, \dot{q}, t)$ (with or without viscous damping $\mathcal{F}$ and external forcing $Q_j^{(\text{ext})}$).
- **3-Minute Steps:**
  1. Compute $p_j = \frac{\partial L}{\partial \dot{q}_j}$ holding all other $q_k, \dot{q}_k$ fixed.
  2. Differentiate $p_j$ totally with respect to $t$ (apply product and chain rules to every $q_k(t)$ and $\dot{q}_k(t)$ inside $p_j$).
  3. Compute $\frac{\partial L}{\partial q_j}$ and assemble $\frac{d}{dt}(p_j) - \frac{\partial L}{\partial q_j} + \frac{\partial \mathcal{F}}{\partial \dot{q}_j} = Q_j^{(\text{ext})}$.
- **Traps & conventions:** Do not drop $\dot{q}_j\dot{q}_k$ terms generated by $\frac{d}{dt}(\cos\theta) = -\dot{\theta}\sin\theta$; check whether cross-velocity terms cancel against $-\frac{\partial L}{\partial q_j}$ (as in Example 3).
- **Sanity check:** In a 1-DOF linear system, the coefficient of $\ddot{q}$ must be strictly positive (inertia) and the restoring term $+kq$ must carry the same sign as $m\ddot{q}$.

### Pattern 3: Recovering a constraint reaction with Lagrange multipliers
- **Spot it:** Problem asks for static friction $F_f$, normal force $N$, liftoff angle, or cord tension using Lagrangian mechanics.
- **3-Minute Steps:**
  1. Keep the constrained coordinate free in $L$ and write the constraint as $f(q) = 0$ (or Pfaffian $\sum a_j\,dq_j = 0$).
  2. Compute $a_j = \frac{\partial f}{\partial q_j}$ and set $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = \lambda a_j$.
  3. Differentiate $f(q) = 0$ twice to relate $\ddot{q}_j$, substitute into the EOMs, and solve simultaneously for $\ddot{q}_j$ and $\lambda$.
- **Traps & conventions:** Substituting $f(q) = 0$ into $L$ before differentiating destroys the multiplier equation. Interpret $Q_j^{(c)} = \lambda a_j$ (not $\lambda$ alone when $a_j \neq 1$).
- **Sanity check:** Check the sign of $Q_j^{(c)}$ physically (e.g., static friction on a cylinder rolling downhill must point uphill, opposite $+s$).

### Pattern 4: Extracting $\mathbf{M}$ and $\mathbf{K}$ matrices for coupled small oscillations
- **Spot it:** 2-DOF or 3-DOF conservative mechanism asking for natural frequencies $\omega_1, \omega_2$ and mode shapes.
- **3-Minute Steps:**
  1. Expand $T$ to quadratic order in $\dot{q}_j$ using equilibrium geometry ($\cos\theta \approx 1$), and read symmetric $M_{ij}$ (off-diagonal $M_{12}$ is **half** the coefficient of $\dot{q}_1\dot{q}_2$).
  2. Expand $V$ to quadratic order in $q_j$ around equilibrium ($\cos\theta \approx 1 - \frac{1}{2}\theta^2$) and read symmetric $K_{ij}$ (off-diagonal $K_{12}$ is **half** the coefficient of $q_1 q_2$).
  3. Solve $\det(\mathbf{K} - \omega^2\mathbf{M}) = 0$ for $\omega^2$, then substitute each $\omega^2$ back into $(\mathbf{K} - \omega^2\mathbf{M})\mathbf{A} = \mathbf{0}$ for $A_2 / A_1$.
- **Traps & conventions:** Forgetting the factor of $\frac{1}{2}$ on off-diagonal terms ($2M_{12}\dot{q}_1\dot{q}_2$ inside $\frac{1}{2}\dot{\mathbf{q}}^T\mathbf{M}\dot{\mathbf{q}}$) doubles the coupling entry.
- **Sanity check:** Both $\omega_1^2$ and $\omega_2^2$ must be real and positive for a stable equilibrium, with $\omega_1 < \omega_2$.

### Pattern 5: Converting the Lagrangian to the Hamiltonian
- **Spot it:** Asked for canonical momenta $p_j$, Hamiltonian $H(q, p)$, Hamilton's equations, or whether energy / $H$ is conserved.
- **3-Minute Steps:**
  1. Compute $p_j = \frac{\partial L}{\partial \dot{q}_j}$ for every $j$ and invert algebraically to express every $\dot{q}_j$ in terms of $(q, p, t)$.
  2. Form $H(q, p, t) = \sum p_j\dot{q}_j - L$ and substitute all $\dot{q}_j(q, p, t)$ so zero dots remain.
  3. Write $\dot{q}_j = +\frac{\partial H}{\partial p_j}$ and $\dot{p}_j = -\frac{\partial H}{\partial q_j}$. Check conservation: $\frac{\partial H}{\partial t} = 0 \implies H = \text{const}$; scleronomic + velocity-independent $V \implies H = T + V$.
- **Traps & conventions:** Never leave $\dot{q}_j$ inside $H$; never drop the minus sign on $\dot{p}_j = -\frac{\partial H}{\partial q_j}$; do not assume $H = T + V$ when a constraint moves in time.
- **Sanity check:** Eliminating $p_j$ between $\dot{q}_j = \frac{\partial H}{\partial p_j}$ and $\dot{p}_j = -\frac{\partial H}{\partial q_j}$ must reproduce the exact Euler-Lagrange second-order ODE.

---

## Appendix A. Formula sheet

### Constraints and Lagrangian mechanics

| Quantity / Law | Equation | Symbols and SI Units |
|---|---|---|
| Degrees of freedom | $n = 3N - k$ (3D particles); $n = 3B - k$ (planar rigid bodies) | $N, B$: body count; $k$: independent holonomic constraints |
| Virtual displacement | $\delta\mathbf{r}_i = \sum_{j=1}^n \frac{\partial \mathbf{r}_i}{\partial q_j}\delta q_j$ ($\delta t = 0$) | $q_j$: generalized coordinates ($\text{m}$ or $\text{rad}$) |
| D'Alembert's principle | $\sum_{i=1}^N (\mathbf{F}_i^{(a)} - \dot{\mathbf{p}}_i)\cdot\delta\mathbf{r}_i = 0$ | $\mathbf{F}_i^{(a)}$: applied force ($\text{N}$); $\mathbf{p}_i$: momentum ($\text{kg}\cdot\text{m/s}$) |
| Generalized force | $Q_j = \sum_{i=1}^N \mathbf{F}_i^{(a)} \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}$ | $Q_j$: $\text{N}$ (for $q_j$ in $\text{m}$) or $\text{N}\cdot\text{m}$ (for $q_j$ in $\text{rad}$) |
| Lagrangian | $L(q, \dot{q}, t) = T - V$ | $T$: kinetic energy ($\text{J}$); $V$: potential energy ($\text{J}$) |
| Action functional | $S[q] = \int_{t_1}^{t_2} L(q, \dot{q}, t)\,dt$, $\delta S = 0$ | $S$: action ($\text{J}\cdot\text{s}$) |
| Euler-Lagrange (conservative) | $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = 0$ | $j = 1, \dots, n$ |
| Rayleigh dissipation function | $\mathcal{F} = \frac{1}{2}\sum c_k v_{\text{rel},k}^2$, $Q_j^{(\text{damp})} = -\frac{\partial \mathcal{F}}{\partial \dot{q}_j}$ | $c_k$: viscous damping ($\text{N}\cdot\text{s/m}$); $\mathcal{F}$: $\text{W}$; $P_{\text{diss}} = 2\mathcal{F}$ |
| Euler-Lagrange (damped & constrained) | $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} + \frac{\partial \mathcal{F}}{\partial \dot{q}_j} = Q_j^{(\text{ext})} + \sum_{l=1}^m \lambda_l a_{lj}$ | $a_{lj} = \frac{\partial f_l}{\partial q_j}$; $Q_j^{(c)} = \sum_l \lambda_l a_{lj}$ |

### Conservation laws and Hamiltonian mechanics

| Quantity / Law | Equation | Symbols and SI Units |
|---|---|---|
| Canonical momentum | $p_j = \frac{\partial L}{\partial \dot{q}_j}$ | $\text{kg}\cdot\text{m/s}$ (linear $q_j$) or $\text{kg}\cdot\text{m}^2/\text{s}$ (angular $q_j$) |
| Cyclic coordinate law | $\frac{\partial L}{\partial q_j} = 0 \implies p_j = \text{const}$ | Symmetries of $L$ yield conserved momenta |
| Jacobi energy function | $h = \sum_{j=1}^n \dot{q}_j\frac{\partial L}{\partial \dot{q}_j} - L = T_2 - T_0 + V$ | $\frac{dh}{dt} = -\frac{\partial L}{\partial t}$; $h = T + V$ only if scleronomic |
| Small-oscillation matrices | $T \approx \frac{1}{2}\dot{\mathbf{q}}^T\mathbf{M}\dot{\mathbf{q}}$, $V \approx \frac{1}{2}\mathbf{q}^T\mathbf{K}\mathbf{q}$, $\det(\mathbf{K} - \omega^2\mathbf{M}) = 0$ | $\mathbf{M}$: mass matrix; $\mathbf{K}$: stiffness matrix; $\omega$: $\text{rad/s}$ |
| Hamiltonian (Legendre transform) | $H(q, p, t) = \sum_{j=1}^n p_j\dot{q}_j - L(q, \dot{q}, t)$ | Expressed strictly in $(q, p, t)$; units: $\text{J}$ |
| Hamilton's canonical equations | $\dot{q}_j = \frac{\partial H}{\partial p_j}$, $\dot{p}_j = -\frac{\partial H}{\partial q_j}$, $\frac{dH}{dt} = \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$ | $2n$ coupled first-order ODEs |
| Poisson bracket | $\{f, g\} = \sum_{j=1}^n \left(\frac{\partial f}{\partial q_j}\frac{\partial g}{\partial p_j} - \frac{\partial f}{\partial p_j}\frac{\partial g}{\partial q_j}\right)$ | $\frac{df}{dt} = \{f, H\} + \frac{\partial f}{\partial t}$; $\{f, H\} = 0 \implies f = \text{const}$ |
| Liouville's theorem | $\nabla_{\mathbf{z}}\cdot\dot{\mathbf{z}} = \sum_{j=1}^n \left(\frac{\partial \dot{q}_j}{\partial q_j} + \frac{\partial \dot{p}_j}{\partial p_j}\right) = 0$ | Conservative phase-space volume $\mathcal{V}(t) = \mathcal{V}_0$ |

---

## Appendix B. Board traps

1. **Writing $L = T + V$ instead of $L = T - V$:** Adding potential energy instead of subtracting reverses the sign of all conservative restoring forces.
2. **Omitting rotational kinetic energy for massive pulleys or rolling bodies:** A massive pulley of mass $M$ adds $I_p/R^2 = \frac{1}{2}M$ (solid disk) to the effective translating inertia $m_{\text{eff}}$; ignoring it underestimates inertia and overpredicts acceleration and $\omega_n$.
3. **Dropping cross-velocity terms in coupled mechanisms:** For a pendulum hanging from a moving cart, $\mathbf{v}_b = (\dot{x} + l\dot{\theta}\cos\theta)\hat{\mathbf{i}} + (l\dot{\theta}\sin\theta)\hat{\mathbf{j}}$ produces $2ml\dot{x}\dot{\theta}\cos\theta$ in $T$. Computing $v_b^2$ as $\dot{x}^2 + l^2\dot{\theta}^2$ omits the inertial coupling entirely.
4. **Treating $d/dt$ as only differentiating $\dot{q}_j$:** When computing $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right)$, any $q_k$ inside $p_j$ (such as $\cos\theta$ or $r^2$) must also be differentiated via the chain rule ($\frac{d}{dt}(mr^2\dot{\phi}) = mr^2\ddot{\phi} + 2mr\dot{r}\dot{\phi}$).
5. **Substituting a constraint into $L$ before using Lagrange multipliers:** Eliminating a coordinate early kills its Euler-Lagrange equation and prevents recovery of the constraint reaction $\lambda a_j$.
6. **Assuming $\lambda$ itself equals the constraint force in newtons:** The generalized constraint force is $Q_j^{(c)} = \lambda \frac{\partial f}{\partial q_j}$. Only when $\frac{\partial f}{\partial q_j} = 1$ (and $q_j$ is a length) does $\lambda$ equal the force directly.
7. **Forgetting the factor of $\frac{1}{2}$ in Rayleigh's dissipation function:** $\mathcal{F} = \frac{1}{2}c v_{\text{rel}}^2$, not $c v_{\text{rel}}^2$. Omitting $\frac{1}{2}$ doubles every damping force and misstates $P_{\text{diss}} = 2\mathcal{F}$.
8. **Equating $H$ (or $h$) with total energy $E = T + V$ in rheonomic systems:** On a rotating hoop or oscillating pivot, $T$ contains $T_0$ or $T_1$ terms, so $h = T_2 - T_0 + V \neq T + V$. Always check whether $\frac{\partial \mathbf{r}_i}{\partial t} = \mathbf{0}$ before asserting $H = E$.
9. **Assuming canonical momentum $p_j$ always equals $m\dot{q}_j$:** In polar coordinates $p_\phi = mr^2\dot{\phi}$ (angular momentum); in a cart-pendulum $p_x = (M+m)\dot{x} + ml\dot{\theta}\cos\theta$; in an electromagnetic field $p_x = m\dot{x} + qA_x$. Always compute $p_j = \frac{\partial L}{\partial \dot{q}_j}$.
10. **Leaving $\dot{q}_j$ inside the Hamiltonian $H(q, p)$:** Every generalized velocity must be replaced using $\dot{q}_j(q, p, t)$ before evaluating $\frac{\partial H}{\partial q_j}$ and $\frac{\partial H}{\partial p_j}$.
11. **Reversing the signs in Hamilton's equations:** $\dot{q}_j = +\frac{\partial H}{\partial p_j}$ is positive, while $\dot{p}_j = -\frac{\partial H}{\partial q_j}$ carries the minus sign (matching $F = -\frac{\partial V}{\partial x}$).
12. **Doubling off-diagonal entries of $\mathbf{M}$ and $\mathbf{K}$:** Because $\frac{1}{2}\dot{\mathbf{q}}^T\mathbf{M}\dot{\mathbf{q}}$ expands to $\frac{1}{2}M_{11}\dot{q}_1^2 + M_{12}\dot{q}_1\dot{q}_2 + \frac{1}{2}M_{22}\dot{q}_2^2$, the cross term $M_{12}$ equals the coefficient of $\dot{q}_1\dot{q}_2$ directly (or half of $2M_{12}$).

---

## Appendix C. Source index

### Authoritative textbook references

| Reference | Chapters / Sections | Mapped Pack Sections |
|---|---|---|
| Goldstein, Poole, & Safko, *Classical Mechanics* (3rd ed., 2002) | Sec. 1.3-1.6 (Constraints, D'Alembert, Dissipation, Applications) | Sections 1, 2, 3 |
| Goldstein, Poole, & Safko, *Classical Mechanics* (3rd ed., 2002) | Sec. 2.1-2.7 (Hamilton's Principle, Multipliers, Symmetries, Jacobi $h$) | Sections 2, 3, 4 |
| Goldstein, Poole, & Safko, *Classical Mechanics* (3rd ed., 2002) | Ch. 6 (Small Oscillations), Sec. 8.1-8.2 (Hamilton's Eqs), Sec. 9.5 & 9.9 (Poisson Brackets, Liouville) | Sections 4, 5, 6 |
| Taylor, *Classical Mechanics* (2005) | Ch. 6 (Calculus of Variations), Sec. 7.1-7.10 (Lagrange's Eqs, Multipliers, Energy), Sec. 11.4 (Double Pendulum) | Sections 1, 2, 3, 4 |
| Taylor, *Classical Mechanics* (2005) | Sec. 13.1-13.4 (Hamiltonian Mechanics, Phase Space, Liouville's Theorem) | Sections 5, 6 |
| Greenwood, *Advanced Dynamics* (2003) | Ch. 2 & 4 (Analytical Dynamics, Generalized Forces, Rayleigh $\mathcal{F}$, Multi-Body Rigid Mechanisms) | Sections 1, 2, 3, 4 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed.) & Meriam & Kraige (8th ed.) | Planar Rigid-Body Kinetics and Energy (cross-reference with [[Rotation & rigid-body dynamics]]) | Sections 1, 2, 3 |

### Figure specifications

| Figure | File | Section | Content and Data Basis |
|---|---|---|---|
| Fig. 1 | `dyn-opt-01-constraints-generalized-coords.webp` | Section 1 | (a) Virtual displacement tangent to frozen constraint surface with normal $\mathbf{F}_c \perp \delta\mathbf{r}$; (b) 2-DOF double pendulum reducing 4 Cartesian coordinates to $(\theta_1, \theta_2)$. |
| Fig. 2 | `dyn-opt-02-hamiltons-principle-action.webp` | Section 2 | (a) Hamilton's principle comparing true path $q(t)$ against varied paths $q(t) \pm \varepsilon\eta(t)$ with fixed endpoints; (b) 2-DOF cart-pendulum schematic for Worked Example 3. |
| Fig. 3 | `dyn-opt-03-lagrange-multipliers-dissipation.webp` | Section 3 | (a) Rolling cylinder on $30^\circ$ incline with constraint $f(s, \phi) = s - R\phi = 0$ and recovered friction $F_f = -\lambda$ (Example 4); (b) 2-DOF damped, driven mount illustrating Rayleigh $\mathcal{F}$ (Example 5). |
| Fig. 4 | `dyn-opt-04-cyclic-symmetry-small-oscillations.webp` | Section 4 | (a) Computed effective potential $V_{\text{eff}}(\theta)$ for rotating hoop showing pitchfork bifurcation at $\Omega_c = 4.95\ \text{rad/s}$ and minima at $\pm 67.5^\circ$ (Example 6); (b) double pendulum in-phase and out-of-phase normal modes (Example 7). |
| Fig. 5 | `dyn-opt-05-legendre-hamilton-structure.webp` | Section 5 | (a) Legendre transform flowchart from $(q, \dot{q})$ Lagrangian ODEs to $(q, p)$ Hamiltonian ODEs; (b) computed reduced 1-DOF $V_{\text{eff}}(r)$ showing $r_{\text{eq}} = 0.310\ \text{m}$ and $H = 5.44\ \text{J}$ (Example 9). |
| Fig. 6 | `dyn-opt-06-phase-space-pendulum-liouville.webp` | Section 6 | (a) Computed nonlinear pendulum phase portrait $(\theta, p_\theta)$ showing libration, separatrix $H_{\text{sep}} = 23.54\ \text{J}$, saddles at $\pm\pi$, and rotation (Example 10); (b) Liouville's theorem comparing conservative phase-area shear against damped exponential contraction. |
