---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Differential equations"
subtopic:
  - "Laplace transforms & systems"
  - "Higher-order linear equations"
concepts:
  - 1D flows on the line, potential functions, and structural stability
  - local 1D bifurcations (saddle-node, transcritical, supercritical and subcritical pitchfork, hysteresis)
  - global phase-plane geometry, invariant manifolds, separatrices, and homoclinic or heteroclinic orbits
  - Bendixson-Dulac criterion and Poincare index theory for ruling out closed orbits
  - self-excited limit cycles, Van der Pol oscillator, Lienard theorem, and relaxation oscillations
  - 2D Hopf bifurcations (supercritical vs subcritical) and global bifurcations of cycles
  - Duffing nonlinear oscillator, hardening and softening springs, backbone curve, and jump resonance
  - discrete-time maps, fixed-point multiplier stability, logistic map period-doubling cascade, and Feigenbaum constants
  - 3D continuous-time chaos, Lorenz system, volume contraction, strange attractors, and Lyapunov exponents
  - fractal dimension, predictability horizon, Poincare sections, and Takens delay-coordinate embedding
sources:
  - "Steven H. Strogatz, Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering (3rd ed., CRC Press, 2024), Ch. 1-12"
  - "Hassan K. Khalil, Nonlinear Systems (3rd ed., Prentice Hall, 2002), Ch. 2, 4"
  - "Ali H. Nayfeh & Dean T. Mook, Nonlinear Oscillations (Wiley-VCH, 1995), Ch. 1, 4"
  - "Lawrence Perko, Differential Equations and Dynamical Systems (3rd ed., Springer, 2001), Ch. 2-4"
status: unread
board-subject: MESL
tags:
  - differential-equations
  - nonlinear-dynamics
  - phase-portraits
  - bifurcations
  - limit-cycles
  - chaos
  - lorenz-system
  - optional
  - reading-pack
needs:
  - "[[Systems of ODEs]]"
---

# Nonlinear Dynamics, Phase Portraits, Bifurcations, and Chaos (optional)

> [!abstract] Overview
> - **Section 1 (1D flows, potentials, and local bifurcations):** geometric analysis of autonomous scalar ODEs $\dot{x} = f(x)$, overdamped potential wells, and the four canonical local bifurcations (saddle-node, transcritical, supercritical pitchfork, and subcritical pitchfork with hysteresis; Worked Example 1).
> - **Section 2 (Global phase-plane geometry and index theory):** extending local Jacobian linearization from [[Systems of ODEs]] to invariant manifolds, homoclinic and heteroclinic separatrices, basins of attraction, the Bendixson-Dulac criterion, and Poincare index theory for ruling out periodic orbits (Worked Example 2).
> - **Section 3 (Limit cycles, relaxation oscillations, and 2D bifurcations):** self-excited oscillations in the Van der Pol oscillator, Lienard's uniqueness theorem, slow-fast relaxation period scaling, and supercritical versus subcritical Hopf bifurcations (Worked Example 3).
> - **Section 4 (Nonlinear mechanical oscillations and jump resonance):** the hardening and softening Duffing oscillator, amplitude-dependent backbone curves via harmonic balance, multi-valued frequency response, and upward/downward sweep hysteresis jumps (Worked Example 4).
> - **Section 5 (Discrete-time maps and period-doubling to chaos):** fixed-point multiplier stability, cobweb iteration, the logistic map period-doubling cascade, universal Feigenbaum scaling, period-3 windows, and 1D Lyapunov exponents (Worked Example 5).
> - **Section 6 (Continuous-time chaos and the Lorenz system):** why autonomous chaos requires at least three state dimensions, dissipativity and phase-space volume contraction, the Lorenz bifurcation sequence, strange attractors, Lyapunov spectra, Kaplan-Yorke fractal dimension, and the logarithmic predictability horizon (Worked Example 6).
> - **Section 7 (Engineering diagnostics for nonlinear vibrations):** stroboscopic Poincare sections, broadband FFT spectra, Takens delay-coordinate embedding from scalar sensor records, and mechanical failure modes involving aeroelastic flutter, rotor oil-whip, and gear backlash (Worked Example 7).
> - **Practice and reference tools:** 7 folded self-checks (Section 8), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index). Linear system theory, trace-determinant classification, Jacobian linearization, and introductory Lyapunov/Poincare-Bendixson tools live in [[Systems of ODEs]].

**Sources.** This optional enrichment pack synthesizes four authoritative engineering and applied mathematics references: Steven H. Strogatz, *Nonlinear Dynamics and Chaos* (3rd ed., CRC Press, 2024, Chapters 1 to 12), cited as *(Strogatz Ch. 3, pp. 45-78)*; Hassan K. Khalil, *Nonlinear Systems* (3rd ed., Prentice Hall, 2002, Chapters 2 and 4), cited as *(Khalil Ch. 2, pp. 50-75)*; Ali H. Nayfeh and Dean T. Mook, *Nonlinear Oscillations* (Wiley-VCH, 1995, Chapters 1 and 4), cited as *(Nayfeh & Mook Ch. 4, pp. 161-205)*; and Lawrence Perko, *Differential Equations and Dynamical Systems* (3rd ed., Springer, 2001, Chapters 2 to 4), cited as *(Perko Ch. 3, pp. 180-230)*.

**How to read this pack.** Sections 1 through 4 expand the phase-plane methods of [[Systems of ODEs]] into parameter-dependent bifurcations, global manifolds, self-excited limit cycles, and nonlinear forced mechanical vibrations. Sections 5 through 7 introduce discrete maps, deterministic chaos in 3D flows, and experimental vibration diagnostics. Readers focused on mechanical vibrations should pay close attention to Sections 3, 4, and 7.

**Assumed background.** This pack builds directly on [[Systems of ODEs]] (autonomous systems, trace-determinant classification, Jacobian linearization, Hartman-Grobman theorem, conservative Hamiltonian systems, basic Lyapunov functions, and the Poincare-Bendixson trapping region). Familiarity with linear forced vibration resonance from [[Applications of Higher-Order ODEs]] and [[Vibrations]] helps connect Section 4 to physical structures.

## 1. 1D flows, potentials, and local bifurcations on the line

In [[Systems of ODEs]], autonomous systems were analyzed with fixed physical parameters. In real mechanical hardware, however, parameters change continuously during operation: axial compressive load on a column increases, shaft rotational speed ramps up, or fluid Reynolds number crosses a transition threshold. A **bifurcation** occurs when a smooth, small change in a physical parameter causes a sudden qualitative change in the number or stability of equilibrium states *(Strogatz Ch. 3, pp. 45-78)*.

### 1.1 Geometric flow on the line and potential functions

Consider a smooth 1D autonomous ODE $\dot{x} = f(x)$, where the overdot denotes $dx/dt$. Because the state $x(t)$ is confined to the real line $\mathbb{R}$, the sign of $f(x)$ determines the flow completely: trajectories move right where $f(x) > 0$, move left where $f(x) < 0$, and stay fixed at equilibria $x^*$ where $f(x^*) = 0$.

Linearizing around an equilibrium $x^*$ gives $\dot{\eta} = f'(x^*)\eta$ for a small perturbation $\eta = x - x^*$. Thus $x^*$ is **linearly stable** if $f'(x^*) < 0$ and **unstable** if $f'(x^*) > 0$. When $f'(x^*) = 0$, the equilibrium is **non-hyperbolic** (linearization fails), and higher-order terms decide its stability.

Every 1D flow can also be written in **gradient (potential) form** by defining the potential function $V(x)$ such that:

$$\dot{x} = f(x) = -\frac{dV}{dx}, \qquad V(x) = -\int f(x)\,dx$$

Differentiating $V(x(t))$ along any trajectory gives:

$$\frac{dV}{dt} = \frac{dV}{dx}\dot{x} = -\left(\frac{dV}{dx}\right)^2 \le 0$$

Physically, the system behaves like an overdamped particle sliding down the potential landscape $V(x)$ immersed in thick oil: it always moves downhill, settles into local minima of $V(x)$, and cannot overshoot or climb back up *(Strogatz Ch. 2, pp. 15-32)*.

> [!tip] Quick fact
> **Impossibility of 1D oscillations:** No continuous 1D autonomous ODE $\dot{x} = f(x)$ can produce periodic oscillations. Because $dV/dt \le 0$ everywhere, every trajectory either approaches an equilibrium point monotonically or diverges to $\pm\infty$.

### 1.2 The four canonical 1D local bifurcations

Let $r$ be a real control parameter in $\dot{x} = f(x, r)$. A local bifurcation can happen only at a non-hyperbolic equilibrium where both $f(x^*, r_c) = 0$ and $\partial f/\partial x(x^*, r_c) = 0$. Near that critical point, Taylor expansion reduces nearly every 1D engineering bifurcation to one of four **normal forms** *(Strogatz Ch. 3; Perko Ch. 4)*:

| Bifurcation Type | Normal Form | Critical Value $r_c$ | Qualitative Change as $r$ Increases Past $r_c$ | Engineering Prototype |
|---|---|---|---|---|
| **Saddle-node (fold)** | $\dot{x} = r + x^2$ | $r_c = 0$ | Stable and unstable equilibria collide and annihilate (or are created in reverse) | Thermal runaway, snap-through arch |
| **Transcritical** | $\dot{x} = rx - x^2$ | $r_c = 0$ | Two equilibria cross and **exchange stability** without disappearing | Laser threshold, logistic harvesting |
| **Supercritical pitchfork** | $\dot{x} = rx - x^3$ | $r_c = 0$ | Symmetric origin loses stability and splits smoothly into two stable symmetric branches $x^* = \pm\sqrt{r}$ | Ideal Euler column buckling, ferromagnetism |
| **Subcritical pitchfork** | $\dot{x} = rx + x^3 - x^5$ | $r_c = 0$ (plus fold at $r_s = -1/4$) | Origin loses stability and state **jumps discontinuously** to distant stable branches with **hysteresis** | Imperfect shell buckling, combustion blowout |

> [!info] Structural stability and hysteresis
> A dynamical system is **structurally stable** if small smooth perturbations to its governing vector field do not change the topological structure of its phase portrait. At a bifurcation value $r = r_c$, the system is **structurally unstable**.
>
> **Hysteresis** occurs when the equilibrium state depends on the history of how the parameter $r$ was varied: increasing $r$ causes a jump up at $r = 0$, whereas decreasing $r$ does not return the system to $x = 0$ until $r$ drops past the lower saddle-node turning point $r_s < 0$.
>
> *(Strogatz Ch. 3, pp. 45-78)*

In a saddle-node bifurcation $\dot{x} = r + x^2$ just after the equilibria vanish ($0 < r \ll 1$), trajectories still slow down sharply as they pass through the narrow "ghost" bottleneck near $x = 0$. The passage time scales as an inverse square root:

$$T_{\text{bottleneck}} = \int_{-\infty}^{\infty} \frac{dx}{r + x^2} = \frac{\pi}{\sqrt{r}}$$

This **critical slowing down** is an early warning signal in power grids and structural tests approaching a fold instability *(Strogatz Ch. 4, pp. 95-105)*.

![[nld-01-1d-bifurcations.webp|560]]
*Bifurcation diagrams ($x^*$ versus control parameter $r$) for the four canonical 1D normal forms. Solid blue curves denote stable equilibria, dashed red curves denote unstable equilibria, and panel (d) marks the upward and downward jump arrows of the hysteresis loop.*

> [!example] Worked Example 1. Subcritical Pitchfork Bifurcation and Hysteresis Loop
> *(Synthesized from Strogatz Ch. 3, Sec. 3.4)*
>
> A dimensionless snap-through mechanical strut obeys the 1D gradient flow:
>
> $$\dot{x} = r x + x^3 - x^5$$
>
> **(a)** Find all equilibrium branches and locate the saddle-node turning points $r_s$. **(b)** At $r = -0.16$ (inside the bistable window), find every equilibrium value and classify its stability using $f'(x^*)$. **(c)** Determine the amplitude of the discontinuous jump when $r$ increases slowly past $r = 0$, and when $r$ subsequently decreases past $r_s$.
>
> **Basis:** Polynomial equilibria from $f(x, r) = 0$; local stability from $f'(x, r) = r + 3x^2 - 5x^4$.
>
> **Part (a) Step 1: Solve $f(x, r) = x(r + x^2 - x^4) = 0$.**
> The trivial branch is $x^* = 0$ for all $r$. Nonzero branches satisfy the quadratic in $u = x^2$:
>
> $$u^2 - u - r = 0 \quad \Rightarrow \quad x^2 = \frac{1 \pm \sqrt{1 + 4r}}{2}$$
>
> **Part (a) Step 2: Locate the saddle-node turning point $r_s$.**
> Real nonzero roots first appear when the discriminant vanishes:
>
> $$1 + 4r_s = 0 \quad \Rightarrow \quad r_s = -\frac{1}{4} = -0.25, \qquad x_{\text{sn}} = \pm\sqrt{\frac{1}{2}} \approx \pm 0.7071$$
>
> **Part (b) Step 1: Evaluate the five equilibria at $r = -0.16$.**
> Here $\sqrt{1 + 4(-0.16)} = \sqrt{0.36} = 0.60$, giving:
>
> $$x_{\text{inner}}^2 = \frac{1 - 0.60}{2} = 0.20 \Rightarrow x_{\text{inner}} = \pm 0.4472$$
>
> $$x_{\text{outer}}^2 = \frac{1 + 0.60}{2} = 0.80 \Rightarrow x_{\text{outer}} = \pm 0.8944$$
>
> **Part (b) Step 2: Evaluate $f'(x^*) = -0.16 + 3(x^*)^2 - 5(x^*)^4$.**
> - At $x^* = 0$: $f'(0) = -0.16 < 0$ (**stable**).
> - At $x^* = \pm 0.4472$ ($u = 0.20$): $f' = -0.16 + 3(0.20) - 5(0.04) = +0.24 > 0$ (**unstable**).
> - At $x^* = \pm 0.8944$ ($u = 0.80$): $f' = -0.16 + 3(0.80) - 5(0.64) = -0.96 < 0$ (**stable**).
>
> **Part (c) Step 1: Compute the forward and return jumps.**
> As $r$ increases past $r = 0$, the origin loses stability ($f'(0) = r > 0$) and the state jumps to the outer stable branch at $r = 0$: $x^2 = (1 + 1)/2 = 1 \Rightarrow |x| = 1.000$. Reversing $r$ keeps the state on the outer branch until $r_s = -0.25$, where it drops from $|x_{\text{sn}}| = 0.7071$ back to $x = 0$.
>
> > [!success] Answer
> > **(a)** Equilibria: $x^* = 0$ and $x^* = \pm\sqrt{(1 \pm \sqrt{1 + 4r})/2}$; saddle-node fold at $r_s = -0.25$, $x_{\text{sn}} = \pm 0.7071$.
> >
> > **(b)** At $r = -0.16$: $x^* = 0$ (stable), $x^* = \pm 0.4472$ (unstable), and $x^* = \pm 0.8944$ (stable).
> >
> > **(c)** Forward jump at $r = 0$ has amplitude $\Delta x = 1.000$; downward return jump at $r_s = -0.25$ drops by $\Delta x = 0.7071$ back to zero.

## 2. Global phase-plane geometry: manifolds, separatrices, and index theory

In [[Systems of ODEs]] Section 6, Jacobian linearization classified isolated hyperbolic equilibria locally inside a small neighborhood. Understanding the full phase plane requires knowing how trajectories connect those equilibria globally, which initial conditions fall into which attractor, and how to prove that no hidden periodic orbits exist anywhere in a domain *(Strogatz Ch. 6; Perko Ch. 2-3)*.

### 2.1 Invariant manifolds, homoclinic orbits, and basins of attraction

For a saddle equilibrium $\mathbf{x}_e$ of a 2D nonlinear system $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$, the linearized eigenvectors $\mathbf{v}_s$ (for $\lambda_s < 0$) and $\mathbf{v}_u$ (for $\lambda_u > 0$) extend globally into smooth nonlinear curves:

> [!info] Stable manifold, unstable manifold, and connecting orbits
> - The **stable manifold** $W^s(\mathbf{x}_e)$ is the set of all initial states whose forward trajectories converge to $\mathbf{x}_e$ as $t \to +\infty$. Near $\mathbf{x}_e$, $W^s$ is tangent to the stable eigenvector $\mathbf{v}_s$.
> - The **unstable manifold** $W^u(\mathbf{x}_e)$ is the set of all initial states whose backward trajectories converge to $\mathbf{x}_e$ as $t \to -\infty$. Near $\mathbf{x}_e$, $W^u$ is tangent to the unstable eigenvector $\mathbf{v}_u$.
> - A **homoclinic orbit** is a trajectory lying in both $W^u(\mathbf{x}_e)$ and $W^s(\mathbf{x}_e)$ of the **same** saddle (a loop leaving and returning to one saddle, such as the figure-eight separatrix of an undamped double-well potential).
> - A **heteroclinic orbit** connects two **distinct** equilibria (such as the upper and lower separatrices connecting $(-\pi, 0)$ to $(+\pi, 0)$ in the undamped pendulum of [[Systems of ODEs]]).
>
> *(Perko Ch. 2; Strogatz Ch. 6)*

When damping is added to a multi-well mechanical system (such as a buckled beam that can rest bent left or right), the centers become stable spirals, and the **stable manifold $W^s$ of the central saddle forms the exact boundary separating the basins of attraction** of the two competing sinks. Crossing $W^s$ by an arbitrarily small distance flips the final resting state from one well to the other.

![[nld-02-global-phase-plane-manifolds.webp|560]]
*Global phase portraits of the double-well Duffing oscillator $\ddot{x} + \delta\dot{x} - x + x^3 = 0$. (a) Undamped ($\delta = 0$): Hamiltonian level curves with a red figure-eight homoclinic separatrix ($H = 0$) enclosing centers at $(\pm 1, 0)$. (b) Damped ($\delta = 0.25$): the red stable manifold $W^s(0, 0)$ of the central saddle partitions the plane into two spiraling basins of attraction (blue for $(-1, 0)$ and gold for $(+1, 0)$).*

### 2.2 Ruling out closed orbits: Bendixson-Dulac and Poincare index theory

The Poincare-Bendixson theorem in [[Systems of ODEs]] proves the *existence* of a limit cycle when a trapping region contains no equilibria. Equally important in engineering stability analysis is proving that **no closed periodic orbits can exist** (confirming that every bounded trajectory must settle to an equilibrium). Four exact tools rule out closed orbits in $\mathbb{R}^2$ *(Strogatz Ch. 7; Khalil Ch. 2)*:

1. **Gradient systems:** If $\dot{\mathbf{x}} = -\nabla V(\mathbf{x})$, then $\dot{V} = -\|\nabla V\|^2 < 0$ off equilibria, so $V$ decreases strictly along every non-constant trajectory and cannot return to its starting value.
2. **Strict Lyapunov functions:** Any smooth $V(\mathbf{x})$ with $\dot{V}(\mathbf{x}) < 0$ everywhere except equilibria rules out closed orbits by the same argument.
3. **Bendixson-Dulac criterion:**

> [!info] Bendixson-Dulac Criterion
> Let $\dot{x} = f(x, y)$, $\dot{y} = g(x, y)$ be a smooth vector field on a **simply connected** region $D \subseteq \mathbb{R}^2$ (a region with no holes). If there exists a smooth scalar weighting function $B(x, y)$ (called a **Dulac function**) such that the weighted divergence
>
> $$\nabla \cdot (B\mathbf{f}) = \frac{\partial (Bf)}{\partial x} + \frac{\partial (Bg)}{\partial y}$$
>
> has **one strict sign** (strictly positive or strictly negative) everywhere in $D$ (or vanishes only on isolated curves of zero area), then **no closed orbit lies entirely inside $D$**.
>
> *(Strogatz Ch. 7; Perko Ch. 3)*

Setting $B(x, y) = 1$ recovers **Bendixson's criterion** ($\partial f/\partial x + \partial g/\partial y \ne 0$). The proof follows directly from Green's theorem: if a closed orbit $C$ enclosed a region $R \subset D$, then $\iint_R \nabla\cdot(B\mathbf{f})\,dA = \oint_C B(\mathbf{f}\cdot\mathbf{n})\,ds = 0$ because $\mathbf{f}$ is tangent to $C$ ($\mathbf{f}\cdot\mathbf{n} = 0$). That contradicts a strictly signed integrand.

4. **Poincare index theory:** Walk once counterclockwise around a closed curve $C$ (avoiding equilibria) and count the net number of counterclockwise full turns made by the vector field $\mathbf{f}(x, y)$. This integer is the **Poincare index** $I_C$. Standard topological rules govern $I_C$ *(Strogatz Ch. 6, pp. 146-182)*:
   - Sink, source, spiral, or center: $I = +1$.
   - Saddle point: $I = -1$.
   - Any closed trajectory (limit cycle or center orbit): $I_C = +1$.
   - Additivity: $I_C$ equals the **sum of the indices of all equilibria enclosed inside $C$**.

> [!tip] Quick fact
> **Necessary condition for any 2D closed orbit:** Because every closed trajectory has Poincare index $I_C = +1$, **every closed orbit in the plane must enclose at least one equilibrium point**, and the indices of all enclosed equilibria must sum to $+1$. A closed orbit cannot enclose only a single saddle ($I = -1$), nor can it enclose zero equilibria ($I = 0$).

> [!example] Worked Example 2. Ruling Out Limit Cycles via Bendixson-Dulac and Index Theory
> *(Synthesized from Strogatz Ch. 7, Example 7.2.2)*
>
> Consider the planar competing-species system on the positive open quadrant $D = \{(x, y) : x > 0, y > 0\}$:
>
> $$\dot{x} = x(3 - x - 2y), \qquad \dot{y} = y(2 - x - y)$$
>
> **(a)** Use Bendixson-Dulac with $B(x, y) = \frac{1}{xy}$ to prove that no closed periodic orbit exists in $D$. **(b)** Confirm the same conclusion independently using Poincare index theory on the interior equilibrium.
>
> **Basis:** $D$ is simply connected (no holes), and $B(x, y) = 1/(xy)$ is smooth throughout $D$.
>
> **Part (a) Step 1: Multiply each component by $B(x, y) = 1/(xy)$.**
>
> $$B f = \frac{3 - x - 2y}{y}, \qquad B g = \frac{2 - x - y}{x}$$
>
> **Part (a) Step 2: Compute the weighted divergence $\nabla \cdot (B\mathbf{f})$.**
>
> $$\frac{\partial (Bf)}{\partial x} + \frac{\partial (Bg)}{\partial y} = -\frac{1}{y} + \left(-\frac{1}{x}\right) = -\left(\frac{1}{x} + \frac{1}{y}\right)$$
>
> Because $x > 0$ and $y > 0$ throughout $D$, we have $\nabla \cdot (B\mathbf{f}) < 0$ strictly everywhere in $D$.
>
> **Part (b) Step 1: Locate the unique interior equilibrium in $D$.**
> Solving $3 - x - 2y = 0$ and $2 - x - y = 0$ gives $y = 1$ and $x = 1$, so $(1, 1)$ is the sole equilibrium in $D$.
>
> **Part (b) Step 2: Classify $(1, 1)$ via the Jacobian.**
>
> $$J(x, y) = \begin{bmatrix} 3 - 2x - 2y & -2x \\ -y & 2 - x - 2y \end{bmatrix} \quad \Rightarrow \quad J(1, 1) = \begin{bmatrix} -1 & -2 \\ -1 & -1 \end{bmatrix}$$
>
> Here $\Delta = \det J(1, 1) = (-1)(-1) - (-2)(-1) = 1 - 2 = -1 < 0$ (eigenvalues $\lambda = -1 \pm \sqrt{2} \approx +0.4142, -2.4142$). Therefore $(1, 1)$ is a **saddle point** with Poincare index $I = -1$.
>
> **Part (b) Step 3: Apply the index sum rule.**
> Any closed orbit in $D$ would enclose either zero equilibria ($\sum I = 0$) or only the saddle $(1, 1)$ ($\sum I = -1$). Neither equals $+1$, so no closed orbit can exist in $D$.
>
> > [!success] Answer
> > **(a)** With $B = 1/(xy)$, $\nabla \cdot (B\mathbf{f}) = -(1/x + 1/y) < 0$ everywhere on the simply connected quadrant $D$, so Bendixson-Dulac rules out closed orbits.
> >
> > **(b)** The sole interior equilibrium $(1, 1)$ is a saddle ($I = -1$); because no subset of equilibria in $D$ has indices summing to $+1$, Poincare index theory independently rules out any closed orbit.

## 3. Limit cycles, relaxation oscillations, and 2D bifurcations (Hopf and global)

Linear damped oscillators always die down to rest unless driven by an external periodic force. Many physical systems, however, sustain periodic vibrations under a completely steady energy supply: a wind-blown suspension bridge, a bowed violin string, a self-excited electronic circuit, or a steam turbine rotor encountering fluid-film instability. These self-excited oscillations correspond to **isolated closed trajectories called limit cycles** *(Strogatz Ch. 7, pp. 198-235)*.

### 3.1 The Van der Pol oscillator and Lienard's theorem

The benchmark model of a self-excited mechanical or electrical oscillator is the **Van der Pol equation**:

$$\ddot{x} - \mu(1 - x^2)\dot{x} + x = 0, \qquad \mu > 0$$

The nonlinear damping coefficient is $-\mu(1 - x^2)$:
- For **small amplitudes** ($|x| < 1$), the damping term is **negative**, pumping energy into the system and pushing trajectories away from the unstable origin.
- For **large amplitudes** ($|x| > 1$), the damping term is **positive**. It dissipates energy and pulls trajectories back inward.

Between these two regimes, the system locks onto a unique, globally attracting **stable limit cycle** whose amplitude and frequency depend solely on the system parameters, independent of initial conditions.

> [!info] Lienard's Theorem (Existence and Uniqueness of a Limit Cycle)
> Consider the generalized nonlinear oscillator $\ddot{x} + f(x)\dot{x} + g(x) = 0$ with $F(x) = \int_0^x f(u)\,du$. Suppose:
> 1. $f(x)$ is even and $g(x)$ is odd, with $g(x) > 0$ for all $x > 0$ (restoring force always pulls toward the origin).
> 2. $F(x)$ has exactly one positive zero at $x = a$, is negative on $(0, a)$ (energy input near origin), and is positive and monotonically increasing for $x > a$ with $F(x) \to +\infty$ as $x \to +\infty$ (energy dissipation at large amplitude).
>
> Then the system possesses a **unique, stable limit cycle** surrounding the origin.
>
> *(Strogatz Ch. 7; Perko Ch. 3)*

For the Van der Pol equation, $f(x) = -\mu(1 - x^2)$ is even, $g(x) = x$ is odd, and $F(x) = \mu(\frac{1}{3}x^3 - x)$ has a single positive zero at $a = \sqrt{3}$ and grows monotonically to $+\infty$ for $x > \sqrt{3}$. Thus Lienard's theorem holds for every $\mu > 0$.

Two limiting regimes govern its waveform:
- **Weakly nonlinear regime ($0 < \mu \ll 1$):** The cycle is nearly a circle of radius $a \approx 2$ in the $(x, \dot{x})$ plane with near-sinusoidal period $T \approx 2\pi$.
- **Strongly nonlinear / relaxation regime ($\mu \gg 1$):** Introducing the **Lienard variable** $w = \frac{1}{\mu}\dot{x} + \frac{1}{3}x^3 - x$ separates the motion into two timescales: slow creep along the cubic nullcline $w = \frac{1}{3}x^3 - x$ alternating with fast horizontal jumps at the knees $x = \pm 1$ to $x = \mp 2$. Integrating the slow branches yields the leading-order **relaxation period** *(Strogatz Ch. 7, pp. 198-235)*:

$$T \approx (3 - 2\ln 2)\mu \approx 1.6137\,\mu \qquad (\mu \gg 1)$$

> [!tip] Quick fact
> In a linear harmonic oscillator, amplitude is set by the initial condition. In a **limit-cycle oscillator** (like Van der Pol), amplitude is fixed internally by the balance between small-amplitude negative damping and large-amplitude positive damping; for Van der Pol, peak displacement stays near $|x|_{\max} \approx 2$ for both small and large $\mu$, while the period shifts from $2\pi$ (quasi-harmonic) to $\approx 1.614\,\mu$ (relaxation).

### 3.2 Hopf bifurcations and global bifurcations of cycles

How is a limit cycle born as a physical parameter $\mu$ varies? In 2D systems, the primary local mechanism is the **Hopf (Poincare-Andronov-Hopf) bifurcation**: a complex conjugate pair of Jacobian eigenvalues $\lambda_{1,2}(\mu) = \alpha(\mu) \pm i\omega(\mu)$ crosses the imaginary axis cleanly ($\alpha(\mu_c) = 0$, $\omega(\mu_c) = \omega_0 \ne 0$, and transversality condition $\alpha'(\mu_c) \ne 0$) *(Strogatz Ch. 8; Khalil Ch. 2)*:

- **Supercritical Hopf bifurcation (soft, safe onset):** As $\mu$ crosses $\mu_c$, a stable spiral turns into an unstable spiral surrounded by a small **stable limit cycle** whose radius grows continuously as $r \propto \sqrt{\mu - \mu_c}$ and whose frequency near onset is $\omega_0 = \sqrt{\det J(\mu_c)}$. Example: laminar vortex shedding behind a circular cylinder past $Re_c \approx 47$.
- **Subcritical Hopf bifurcation (hard, dangerous onset):** An **unstable limit cycle** shrinks around a stable spiral and merges into it at $\mu = \mu_c$. Beyond $\mu_c$, trajectories jump violently to a distant large-amplitude attractor (often a large stable limit cycle or structural failure), and reducing $\mu$ below $\mu_c$ does not stop the oscillation until a lower saddle-node bifurcation of cycles is crossed. Examples: **aeroelastic wing flutter** and **axial compressor surge**.

Beyond local Hopf bifurcations, limit cycles can also appear or disappear via **global bifurcations** that cannot be detected by local Jacobian eigenvalues alone:
1. **Saddle-node bifurcation of cycles:** A stable and an unstable limit cycle coalesce and annihilate each other (forming the lower fold of a subcritical Hopf hysteresis loop).
2. **Infinite-period (SNIPER) bifurcation:** A saddle-node pair appears directly *on* a limit cycle, blocking the loop and causing the oscillation period to diverge as $T \propto (\mu - \mu_c)^{-1/2}$.
3. **Homoclinic bifurcation:** A growing limit cycle expands until it touches a saddle point, turning into a homoclinic orbit of infinite period ($T \propto \ln|\mu - \mu_c|^{-1}$) and disappearing beyond $\mu_c$.

![[nld-03-vanderpol-and-hopf.webp|560]]
*(a) Computed Van der Pol limit cycles comparing quasi-harmonic oscillation ($\mu = 0.2$, blue) against strongly nonlinear relaxation oscillation ($\mu = 4.0$, red) around the unstable origin. (b) Supercritical Hopf bifurcation diagram showing the continuous paraboloid of stable limit cycles ($r = \sqrt{\mu}$) branching off at $\mu_c = 0$.*

> [!example] Worked Example 3. Hopf Bifurcation Analysis and Relaxation Period Verification
> *(Part (a): Standard Brusselator chemical/thermal oscillator in Strogatz Ch. 8; Part (b): Strogatz Ch. 7, Sec. 7.5)*
>
> **(a)** The dimensionless Brusselator model of an autocatalytic reactor is:
>
> $$\dot{x} = a - (b + 1)x + x^2 y, \qquad \dot{y} = bx - x^2 y \qquad (a > 0,\ b > 0)$$
>
> Locate the unique equilibrium, find the critical parameter $b_c(a)$ for a Hopf bifurcation, verify the transversality condition, and compute the onset oscillation frequency $\omega_0$ when $a = 2$.
>
> **(b)** Estimate the oscillation period of the Van der Pol oscillator at $\mu = 10$ using the leading-order relaxation formula and compare it with the exact numerical period $T_{\text{num}} = 19.08$.
>
> **Basis:** Hopf onset occurs where $\text{tr}(J) = 0$ with $\det(J) > 0$ and $\frac{d}{db}\text{Re}(\lambda) \ne 0$.
>
> **Part (a) Step 1: Find the equilibrium $(x_e, y_e)$.**
> Adding the two equations gives $\dot{x} + \dot{y} = a - x = 0 \Rightarrow x_e = a$. Substituting into $\dot{y} = 0$ gives $ba - a^2 y_e = 0 \Rightarrow y_e = b/a$.
>
> **Part (a) Step 2: Evaluate the Jacobian at $(a, b/a)$.**
>
> $$J(x, y) = \begin{bmatrix} -(b + 1) + 2xy & x^2 \\ b - 2xy & -x^2 \end{bmatrix} \quad \Rightarrow \quad J\!\left(a, \frac{b}{a}\right) = \begin{bmatrix} b - 1 & a^2 \\ -b & -a^2 \end{bmatrix}$$
>
> **Part (a) Step 3: Compute trace $\tau$ and determinant $\Delta$.**
>
> $$\tau = (b - 1) - a^2 = b - (1 + a^2)$$
>
> $$\Delta = -(b - 1)a^2 - (a^2)(-b) = -b a^2 + a^2 + b a^2 = a^2 > 0$$
>
> Because $\Delta = a^2 > 0$ for all $b$, a Hopf bifurcation occurs when $\tau = 0$:
>
> $$b_c = 1 + a^2$$
>
> **Part (a) Step 4: Check transversality and evaluate for $a = 2$.**
> Near $b_c$, $\text{Re}(\lambda) = \alpha(b) = \tau/2 = \frac{1}{2}[b - (1 + a^2)]$, so:
>
> $$\left.\frac{d\alpha}{db}\right|_{b_c} = \frac{1}{2} > 0 \ne 0$$
>
> For $a = 2$: $b_c = 1 + 2^2 = 5$, and the onset angular frequency is $\omega_0 = \sqrt{\Delta} = a = 2.0\text{ rad/s}$ (period $T_0 = 2\pi / 2 = \pi \approx 3.142\text{ s}$).
>
> **Part (b) Step 1: Compute the leading-order relaxation period at $\mu = 10$.**
>
> $$T \approx (3 - 2\ln 2)\mu = (3 - 1.3863)(10) = 16.14$$
>
> Compared with $T_{\text{num}} = 19.08$, the leading-order formula underpredicts by $15.4\%$ because the $O(\mu^{-1/3})$ corner-jump correction ($+7.014\,\mu^{-1/3} \approx +3.26$ at $\mu = 10$) is still significant at moderate $\mu = 10$; the relative error shrinks monotonically as $\mu \to \infty$.
>
> > [!success] Answer
> > **(a)** Equilibrium $(a, b/a)$; Hopf bifurcation at $b_c = 1 + a^2$ ($b_c = 5$ for $a = 2$), transversality $d\alpha/db = +0.5 > 0$, onset frequency $\omega_0 = 2.0\text{ rad/s}$.
> >
> > **(b)** Leading-order relaxation estimate $T \approx 16.14$ (within $15.4\%$ of $T_{\text{num}} = 19.08$ at $\mu = 10$ before adding the $O(\mu^{-1/3})$ jump correction).

## 4. Nonlinear mechanical oscillations: Duffing oscillator and jump resonance

In [[Applications of Higher-Order ODEs]] and [[Vibrations]], a linear spring obeys Hooke's law $F_s = kx$, which produces two clean properties: natural frequency $\omega_0 = \sqrt{k/m}$ is independent of oscillation amplitude (isochronous motion), and the forced frequency-response curve has a single symmetric peak centered at $\Omega = \omega_0$. Real elastic mounts, clamped beams under large deflection, and wire-rope isolators have cubic restoring forces $F_s = kx + k_3 x^3$. Even a modest cubic term bends the resonance peak and creates sudden amplitude jumps during machine start-up and coast-down *(Nayfeh & Mook Ch. 4, pp. 161-205)*.

### 4.1 Hardening versus softening springs and the backbone curve

Dividing the equation of motion $m\ddot{x} + c\dot{x} + kx + k_3 x^3 = F\cos(\Omega t)$ by mass $m$ yields the standard **Duffing oscillator**:

$$\ddot{x} + 2\zeta\omega_0 \dot{x} + \omega_0^2 x + \beta x^3 = F_0 \cos(\Omega t)$$

where $\omega_0 = \sqrt{k/m}$, $\zeta = c/(2m\omega_0)$, $\beta = k_3/m$, and $F_0 = F/m$:
- **Hardening spring ($\beta > 0$):** Stiffness increases with deflection (clamped-clamped beams with mid-plane stretching, elastomeric mounts). Natural frequency **increases** with amplitude.
- **Softening spring ($\beta < 0$):** Stiffness decreases with deflection (simple pendulum $\sin\theta \approx \theta - \frac{1}{6}\theta^3$, buckling struts). Natural frequency **decreases** with amplitude.

To see how amplitude shifts the free undamped natural frequency ($\zeta = 0, F_0 = 0$), substitute a first-harmonic trial $x(t) = A\cos(\omega t)$ into $\ddot{x} + \omega_0^2 x + \beta x^3 = 0$ and apply the identity $\cos^3(\omega t) = \frac{3}{4}\cos(\omega t) + \frac{1}{4}\cos(3\omega t)$. Balancing the fundamental $\cos(\omega t)$ coefficient (the **method of harmonic balance**) yields the **backbone curve** *(Nayfeh & Mook Ch. 4, pp. 161-205)*:

$$\omega^2 = \omega_0^2 + \frac{3}{4}\beta A^2 \qquad \Longrightarrow \qquad \omega(A) = \sqrt{\omega_0^2 + \frac{3}{4}\beta A^2} \approx \omega_0 + \frac{3\beta}{8\omega_0}A^2$$

> [!tip] Quick fact
> The cubic term $\beta x^3$ acts like an effective linear stiffness shift of $+\frac{3}{4}\beta A^2$ at the fundamental harmonic. The factor $\frac{3}{4}$ comes directly from the trigonometric identity $\cos^3\phi = \frac{3}{4}\cos\phi + \frac{1}{4}\cos 3\phi$.

### 4.2 Forced frequency-response curve and the jump phenomenon

Applying harmonic balance with $x(t) = A\cos(\Omega t - \phi)$ to the forced, damped Duffing equation balances the $\cos(\Omega t - \phi)$ and $\sin(\Omega t - \phi)$ terms:

$$\left(\omega_0^2 - \Omega^2 + \frac{3}{4}\beta A^2\right)A = F_0 \cos\phi, \qquad (2\zeta\omega_0\Omega)A = F_0 \sin\phi$$

Squaring and adding eliminates the phase $\phi$ and gives the **Duffing frequency-response equation** *(Nayfeh & Mook Ch. 4, pp. 161-205)*:

$$\left[\left(\omega_0^2 - \Omega^2 + \frac{3}{4}\beta A^2\right)^2 + (2\zeta\omega_0\Omega)^2\right] A^2 = F_0^2$$

Because this equation is **cubic in $A^2$**, the resonance peak bends toward higher frequencies for a hardening spring ($\beta > 0$) and toward lower frequencies for a softening spring ($\beta < 0$). When the forcing $F_0$ exceeds a critical threshold, the curve overhangs itself, creating a frequency window with **three real steady-state amplitudes**:
- The **upper branch** and **lower branch** are stable and physically observable.
- The **middle branch** (where $dA/d\Omega$ slopes backward between the two vertical tangents) is **unstable** and is a basin boundary.

During a slow **upward frequency sweep** (machine run-up) on a hardening oscillator, amplitude climbs along the upper branch past $\omega_0$ until it hits the peak tangent and **jumps abruptly downward** to the lower branch. During a **downward frequency sweep** (coast-down), amplitude follows the lower branch past the peak frequency until it hits the lower vertical tangent and **jumps abruptly upward** to the high-amplitude branch.

![[nld-04-duffing-jump-resonance.webp|560]]
*Computed harmonic-balance frequency response of the hardening Duffing oscillator ($\omega_0 = 10\text{ rad/s}$, $\zeta = 0.05$, $\beta = 40\text{ rad}^2/(\text{s}^2\cdot\text{m}^2)$, $F_0 = 15\text{ m/s}^2$) compared against the linear response ($\beta = 0$) and backbone curve. Solid blue curves are stable, the dashed red middle segment is unstable, and the three black dots mark the coexisting roots at $\Omega = 11.8\text{ rad/s}$.*

> [!example] Worked Example 4. Hardening Duffing Backbone Shift, Peak Amplitude, and Overhang Zone
> *(Board-format mechanical vibration example based on Nayfeh & Mook Ch. 4)*
>
> A nonlinear spring-mounted machine base obeys the hardening Duffing equation:
>
> $$\ddot{x} + 2\zeta\omega_0 \dot{x} + \omega_0^2 x + \beta x^3 = F_0 \cos(\Omega t)$$
>
> with $\omega_0 = 10\text{ rad/s}$, $\zeta = 0.05$, $\beta = 40\text{ rad}^2/(\text{s}^2\cdot\text{m}^2)$, and $F_0 = 15\text{ m/s}^2$.
>
> **(a)** Find the undamped backbone frequency at amplitude $A = 0.50\text{ m}$. **(b)** Find the maximum steady-state amplitude $A_{\text{peak}}$ and its frequency $\Omega_{\text{peak}}$ where the response curve crosses the backbone curve, and compare with the linear peak ($\beta = 0$). **(c)** Verify that at $\Omega = 11.80\text{ rad/s}$, three real steady-state amplitudes coexist.
>
> **Basis:** First-order harmonic balance equation $\left[(\omega_0^2 - \Omega^2 + \frac{3}{4}\beta A^2)^2 + (2\zeta\omega_0\Omega)^2\right]A^2 = F_0^2$.
>
> **Part (a) Step 1: Evaluate the backbone frequency at $A = 0.50\text{ m}$.**
>
> $$\omega(0.50) = \sqrt{10^2 + \frac{3}{4}(40)(0.50)^2} = \sqrt{100 + 7.5} = \sqrt{107.5} = 10.37\text{ rad/s}$$
>
> *(First-order linear expansion $\omega_0 + \frac{3\beta}{8\omega_0}A^2 = 10 + \frac{120}{80}(0.25) = 10.375\text{ rad/s}$ agrees to $0.07\%$.)*
>
> **Part (b) Step 1: Set the backbone condition $\omega_0^2 - \Omega^2 + \frac{3}{4}\beta A^2 = 0$.**
> Along the backbone curve, $\Omega_{\text{peak}}^2 = \omega_0^2 + \frac{3}{4}\beta A_{\text{peak}}^2$, and the response equation simplifies to $(2\zeta\omega_0\Omega_{\text{peak}})A_{\text{peak}} = F_0$. Squaring and letting $u = A_{\text{peak}}^2$:
>
> $$(2\zeta\omega_0)^2\left(\omega_0^2 + \frac{3}{4}\beta u\right)u = F_0^2$$
>
> Here $2\zeta\omega_0 = 2(0.05)(10) = 1.0\text{ rad/s}$, $\frac{3}{4}\beta = 30$, and $F_0^2 = 225$:
>
> $$30 u^2 + 100 u - 225 = 0 \quad \Rightarrow \quad u = \frac{-100 + \sqrt{100^2 - 4(30)(-225)}}{60} = \frac{-100 + \sqrt{37{,}000}}{60} = 1.5392\text{ m}^2$$
>
> **Part (b) Step 2: Recover $A_{\text{peak}}$ and $\Omega_{\text{peak}}$, and compare with linear peak.**
>
> $$A_{\text{peak}} = \sqrt{1.5392} = 1.241\text{ m}, \qquad \Omega_{\text{peak}} = \sqrt{100 + 30(1.5392)} = 12.09\text{ rad/s}$$
>
> For the linear system ($\beta = 0$), $A_{\text{lin}} = F_0/(2\zeta\omega_0^2) = 15/10 = 1.500\text{ m}$ at $\Omega = 10.00\text{ rad/s}$. Hardening bends the peak $+2.09\text{ rad/s}$ higher and lowers its height because damping force $2\zeta\omega_0\Omega A$ grows with $\Omega$.
>
> **Part (c) Step 1: Form the cubic in $u = A^2$ at $\Omega = 11.80\text{ rad/s}$.**
> Here $\omega_0^2 - \Omega^2 = 100 - 139.24 = -39.24$ and $(2\zeta\omega_0\Omega)^2 = (11.80)^2 = 139.24$:
>
> $$[(30u - 39.24)^2 + 139.24]u - 225 = 0 \quad \Rightarrow \quad 900u^3 - 2354.4u^2 + 1679.02u - 225 = 0$$
>
> Solving this cubic yields three positive real roots: $u_1 = 0.1734$, $u_2 = 0.9988$, $u_3 = 1.4438\text{ m}^2$. Taking square roots gives:
>
> $$A_1 = 0.416\text{ m (lower stable)}, \qquad A_2 = 0.999\text{ m (middle unstable)}, \qquad A_3 = 1.202\text{ m (upper stable)}$$
>
> > [!success] Answer
> > **(a)** Backbone frequency at $A = 0.50\text{ m}$ is $\omega = 10.37\text{ rad/s}$.
> >
> > **(b)** Nonlinear peak is $A_{\text{peak}} = 1.241\text{ m}$ at $\Omega_{\text{peak}} = 12.09\text{ rad/s}$ (versus linear $1.500\text{ m}$ at $10.00\text{ rad/s}$).
> >
> > **(c)** At $\Omega = 11.80\text{ rad/s}$, three steady-state amplitudes coexist: $0.416\text{ m}$ (stable), $0.999\text{ m}$ (unstable), and $1.202\text{ m}$ (stable).

## 5. Discrete-time maps, the logistic map, and the period-doubling route to chaos

Continuous-time differential equations are not the only way dynamical systems evolve. Sampling a periodically forced oscillator once per driving cycle (a Poincare return map), updating a digital controller at each clock tick, or tracking annual biological populations produces a **discrete-time map** $x_{n+1} = f(x_n)$. Unlike 1D continuous ODEs, which cannot oscillate or behave chaotically, a **1D discrete map can generate full deterministic chaos** because the state can jump across fixed points in a single step *(Strogatz Ch. 10, pp. 355-395)*.

### 5.1 Fixed points, multiplier stability, and flip bifurcations

A state $x^*$ is a **fixed point** of $x_{n+1} = f(x_n)$ if $f(x^*) = x^*$ (graphically, where the curve $y = f(x)$ intersects the diagonal $y = x$). Writing $x_n = x^* + \eta_n$ and expanding $f(x^* + \eta_n) \approx x^* + f'(x^*)\eta_n$ yields the linearized recursion:

$$\eta_{n+1} = \Lambda \eta_n, \qquad \Lambda = f'(x^*)$$

The derivative $\Lambda = f'(x^*)$ is the **stability multiplier** (the discrete analogue of $e^{\lambda \Delta t}$):
- $|\Lambda| < 1$: $x^*$ is **linearly stable** (monotone approach if $0 < \Lambda < 1$; alternating damped oscillation if $-1 < \Lambda < 0$; **superstable** if $\Lambda = 0$).
- $|\Lambda| > 1$: $x^*$ is **unstable**.
- $\Lambda = +1$: tangent bifurcation (saddle-node, transcritical, or pitchfork).
- $\Lambda = -1$: **period-doubling (flip) bifurcation**, where $x^*$ loses stability and spawns a **2-cycle** $\{p, q\}$ satisfying $f(p) = q$ and $f(q) = p$ (equivalently, fixed points of the second iterate $f^2(x) = f(f(x)) = x$).

> [!tip] Quick fact
> **Continuous vs. discrete stability threshold:** For a continuous 1D ODE $\dot{x} = f(x)$, stability requires $f'(x^*) < 0$ (left half-line). For a discrete 1D map $x_{n+1} = f(x_n)$, stability requires $|f'(x^*)| < 1$ (inside the unit interval $(-1, +1)$). Crossing $-1$ triggers period doubling rather than divergence.

### 5.2 The logistic map, Feigenbaum universality, and 1D Lyapunov exponents

The canonical discrete model of nonlinear saturation is the **logistic map**:

$$x_{n+1} = r x_n (1 - x_n), \qquad x_n \in [0, 1],\quad 0 \le r \le 4$$

As the growth parameter $r$ increases from $0$ to $4$, the long-term attractor passes through a structured cascade *(Strogatz Ch. 10, pp. 355-395)*:
- **$0 < r < 1$:** $x^* = 0$ is globally stable (extinction).
- **$1 < r < 3$:** $x^* = 1 - 1/r$ is stable, with multiplier $f'(x^*) = 2 - r \in (-1, 1)$.
- **$r_1 = 3$:** $f'(x^*) = -1$; first **period-doubling bifurcation** creates a stable 2-cycle.
- **$r_2 = 1 + \sqrt{6} \approx 3.4495$:** The 2-cycle loses stability and splits into a stable 4-cycle.
- **$r_n \to r_\infty \approx 3.5699456\dots$:** An infinite geometric cascade of period doublings ($2 \to 4 \to 8 \to 16 \to \dots$) accumulates at $r_\infty$. That threshold is the **onset of chaos**.
- **$r_\infty < r \le 4$:** Chaotic bands interleaved with narrow **periodic windows** (most prominently the **period-3 window** opening via a tangent bifurcation at $r = 1 + \sqrt{8} \approx 3.8284$). By the **Li-Yorke theorem** ("Period Three Implies Chaos") and **Sharkovskii's theorem**, any continuous 1D map having a period-3 orbit must also possess periodic orbits of every integer period $1, 2, 3, 4, \dots$ and an uncountable chaotic set.

Mitchell Feigenbaum proved that the geometric convergence ratio of successive period-doubling thresholds is **universal** across every smooth unimodal 1D map with a quadratic maximum (not just the logistic map, and also observed experimentally in Rayleigh-Benard convection cells, acoustic cavitation, and nonlinear RLC diode circuits):

$$\delta = \lim_{n \to \infty} \frac{r_n - r_{n-1}}{r_{n+1} - r_n} \approx 4.6692016\dots, \qquad \alpha \approx 2.5029078\dots$$

where $\delta$ governs parameter spacing and $\alpha$ governs the spatial rescaling of the attractor forks *(Strogatz Ch. 10, pp. 355-395)*.

To quantify chaos directly from a trajectory $\{x_n\}$, track the average exponential growth rate of an infinitesimal initial separation $\delta_0$ after $N$ steps: $|\delta_N| \approx |\delta_0| e^{N\lambda}$, where $|\delta_N / \delta_0| = \prod_{n=0}^{N-1} |f'(x_n)|$. Taking logarithms defines the **1D Lyapunov exponent**:

$$\lambda = \lim_{N \to \infty} \frac{1}{N} \sum_{n=0}^{N-1} \ln \left|f'(x_n)\right|$$

A negative Lyapunov exponent ($\lambda < 0$) corresponds to a stable fixed point or periodic cycle, $\lambda = 0$ marks a bifurcation point, and **$\lambda > 0$ on a bounded orbit is the quantitative signature of deterministic chaos**.

![[nld-05-logistic-bifurcation-lyapunov.webp|560]]
*Top: computed bifurcation diagram of the logistic map $x_{n+1} = rx_n(1 - x_n)$ on $r \in [2.5, 4.0]$ with vertical markers at $r_1 = 3$, $r_2 = 1 + \sqrt{6} \approx 3.45$, $r_\infty \approx 3.57$, and the period-3 window at $r = 1 + \sqrt{8} \approx 3.83$. Bottom: corresponding Lyapunov exponent $\lambda(r)$ computed over $N = 400$ iterates, crossing above zero (red shading) inside chaotic bands and dipping sharply below zero inside periodic windows.*

> [!example] Worked Example 5. Exact 2-Cycle Stability and Lyapunov Exponent of the Logistic Map
> *(Strogatz Ch. 10, Sec. 10.2 and Sec. 10.5)*
>
> For the logistic map $f(x) = rx(1 - x)$:
>
> **(a)** Given that the 2-cycle points for $r > 3$ are $p, q = \frac{r + 1 \pm \sqrt{(r - 3)(r + 1)}}{2r}$, evaluate the 2-cycle at $r = 3.2$ and verify its stability using the chain-rule multiplier $\Lambda_2 = (f^2)'(p) = f'(p)f'(q)$. **(b)** Find the exact parameter $r_2$ where the 2-cycle loses stability to a 4-cycle. **(c)** Evaluate the exact Lyapunov exponent at $r = 4$ using the trigonometric conjugacy $x_n = \sin^2(\pi\theta_n)$.
>
> **Basis:** A $k$-cycle is linearly stable when the product of derivatives along the cycle satisfies $|\prod_{j=1}^{k} f'(x_j)| < 1$.
>
> **Part (a) Step 1: Compute $p$ and $q$ at $r = 3.2$.**
> Here $(r - 3)(r + 1) = (0.2)(4.2) = 0.84$, so $\sqrt{0.84} = 0.916515$:
>
> $$p = \frac{4.2 + 0.916515}{6.4} = 0.7995, \qquad q = \frac{4.2 - 0.916515}{6.4} = 0.5130$$
>
> Check: $f(p) = 3.2(0.7995)(0.2005) = 0.5130 = q$, and $f(q) = 3.2(0.5130)(0.4870) = 0.7995 = p$.
>
> **Part (a) Step 2: Derive the closed-form 2-cycle multiplier $\Lambda_2 = f'(p)f'(q)$.**
> Since $f'(x) = r(1 - 2x)$, expanding $f'(p)f'(q) = r^2[1 - 2(p + q) + 4pq]$ with $p + q = \frac{r + 1}{r}$ and $pq = \frac{r + 1}{r^2}$ gives:
>
> $$\Lambda_2 = r^2\left[1 - \frac{2(r + 1)}{r} + \frac{4(r + 1)}{r^2}\right] = r^2 - 2r(r + 1) + 4(r + 1) = 4 + 2r - r^2$$
>
> At $r = 3.2$: $\Lambda_2 = 4 + 2(3.2) - (3.2)^2 = 4 + 6.4 - 10.24 = +0.160$. Because $|0.160| < 1$, the 2-cycle is **linearly stable**.
>
> **Part (b) Step 1: Solve $\Lambda_2 = -1$ for the flip bifurcation $r_2$.**
>
> $$4 + 2r_2 - r_2^2 = -1 \quad \Rightarrow \quad r_2^2 - 2r_2 - 5 = 0 \quad \Rightarrow \quad r_2 = \frac{2 + \sqrt{4 + 20}}{2} = 1 + \sqrt{6} \approx 3.4495$$
>
> **Part (c) Step 1: Apply $x_n = \sin^2(\pi\theta_n)$ at $r = 4$.**
> Substituting into $x_{n+1} = 4x_n(1 - x_n)$ gives:
>
> $$\sin^2(\pi\theta_{n+1}) = 4\sin^2(\pi\theta_n)\cos^2(\pi\theta_n) = \sin^2(2\pi\theta_n)$$
>
> Thus $\theta_{n+1} = 2\theta_n \pmod{1}$ (the Bernoulli shift map), which doubles every small perturbation at every step ($\delta\theta_{n+1} = 2\delta\theta_n$). Therefore the Lyapunov exponent is exact:
>
> $$\lambda = \ln 2 \approx 0.6931$$
>
> > [!success] Answer
> > **(a)** At $r = 3.2$: $p = 0.7995$, $q = 0.5130$, and $\Lambda_2 = +0.160$ ($|\Lambda_2| < 1$, stable).
> >
> > **(b)** The 2-cycle bifurcates to a 4-cycle at $r_2 = 1 + \sqrt{6} \approx 3.4495$.
> >
> > **(c)** At $r = 4$, the exact Lyapunov exponent is $\lambda = \ln 2 \approx 0.6931 > 0$.

## 6. Continuous-time chaos, the Lorenz system, strange attractors, and Lyapunov exponents

Why did chaos never appear in any autonomous 2D phase portrait in [[Systems of ODEs]] or Sections 2 and 3? By uniqueness of ODE solutions, trajectories cannot cross. In a 2D plane, any closed trajectory cuts the plane into an inside and an outside (Jordan curve theorem), and the Poincare-Bendixson theorem guarantees that every bounded trajectory in $\mathbb{R}^2$ must eventually converge to either an equilibrium point or a closed periodic limit cycle. In **three or more dimensions** ($\mathbb{R}^n, n \ge 3$), trajectories can pass over and under one another without crossing, allowing a dissipative flow to stretch trajectories apart locally while folding them back into a bounded region forever *(Strogatz Ch. 9, pp. 309-340)*.

> [!tip] Quick fact
> **Minimum dimension for chaos:**
> - Autonomous continuous-time ODE $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$: requires **$n \ge 3$ state variables** (such as the 3D Lorenz system).
> - Periodically forced 2D oscillator $\ddot{x} + \delta\dot{x} + g(x) = F_0\cos(\Omega t)$: can be chaotic because writing $\theta = \Omega t$ converts it into a **3D autonomous system** in $(x, \dot{x}, \theta)$.
> - Non-invertible discrete map $x_{n+1} = f(x_n)$: requires only **$n \ge 1$** (such as the logistic map).

### 6.1 The Lorenz equations: dissipativity and bifurcation sequence

In 1963, Edward Lorenz reduced the partial differential equations of Rayleigh-Benard thermal convection (a fluid layer heated from below and cooled from above) to three coupled first-order nonlinear ODEs *(Strogatz Ch. 9, pp. 309-340)*:

$$\dot{x} = \sigma(y - x), \qquad \dot{y} = x(\rho - z) - y, \qquad \dot{z} = xy - \beta z$$

Here $x$ is proportional to convective roll velocity, $y$ is the horizontal temperature difference between ascending and descending currents, and $z$ measures the vertical temperature profile distortion. The three dimensionless positive parameters are the Prandtl number $\sigma$ (canonical value $\sigma = 10$), a geometric roll aspect factor $\beta$ ($\beta = 8/3$), and the normalized Rayleigh number $\rho$ (proportional to the applied temperature gradient).

Two global properties shape every Lorenz trajectory:
1. **Symmetry:** The equations are invariant under $(x, y, z) \mapsto (-x, -y, z)$. The two halves correspond to clockwise and counterclockwise convective rolls.
2. **Constant volume contraction (dissipativity):** Computing the 3D divergence of the vector field $\mathbf{f} = (\dot{x}, \dot{y}, \dot{z})$ gives:

$$\nabla \cdot \mathbf{f} = \frac{\partial \dot{x}}{\partial x} + \frac{\partial \dot{y}}{\partial y} + \frac{\partial \dot{z}}{\partial z} = -\sigma - 1 - \beta < 0$$

By Liouville's formula, any blob of initial conditions of volume $V(0)$ shrinks exponentially as:

$$V(t) = V(0)\,e^{-(\sigma + 1 + \beta)t}$$

For the canonical parameters $\sigma = 10, \beta = 8/3$, the contraction rate is $-(\sigma + 1 + \beta) = -\frac{41}{3} \approx -13.67$. Because $V(t) \to 0$ as $t \to \infty$, every attractor in the Lorenz system has **zero 3D volume** (a point, curve, surface, or fractal set of dimension strictly less than 3).

As the heating parameter $\rho$ increases (with $\sigma = 10, \beta = 8/3$):
- **$0 < \rho < 1$:** The origin $(0, 0, 0)$ (pure thermal conduction, no fluid motion) is globally asymptotically stable.
- **$\rho = 1$:** A **supercritical pitchfork bifurcation** destabilizes the origin and creates two symmetric steady convection equilibria:
  $$C^\pm = \left(\pm\sqrt{\beta(\rho - 1)},\ \pm\sqrt{\beta(\rho - 1)},\ \rho - 1\right)$$
- **$\rho_H = \sigma\dfrac{\sigma + \beta + 3}{\sigma - \beta - 1} = \dfrac{470}{19} \approx 24.74$:** A **subcritical Hopf bifurcation** destabilizes both $C^+$ and $C^-$ (valid whenever $\sigma > \beta + 1$).
- **$\rho = 28$:** All three equilibria ($O, C^+, C^-$) are unstable, yet all trajectories remain trapped inside a bounded ellipsoid and wander aperiodically between the two lobes on the **Lorenz strange attractor**.

### 6.2 Strange attractors, Lyapunov spectra, fractal dimension, and predictability horizon

> [!info] Deterministic chaos and strange attractor
> **Chaos** is aperiodic long-term behavior in a deterministic system that exhibits **sensitive dependence on initial conditions**: two trajectories starting an infinitesimal distance $\|\delta\mathbf{x}_0\|$ apart diverge exponentially on average, $\|\delta\mathbf{x}(t)\| \approx \|\delta\mathbf{x}_0\|e^{\lambda_{\max} t}$, with largest Lyapunov exponent $\lambda_{\max} > 0$.
>
> A **strange attractor** is an attracting invariant set on which trajectories exhibit sensitive dependence on initial conditions and which typically possesses non-integer **fractal dimension**.
>
> *(Strogatz Ch. 9 and Ch. 11)*

An $n$-dimensional continuous system has $n$ **Lyapunov exponents** $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$, measuring exponential stretching or contraction along principal axes of an evolving infinitesimal sphere:
- The sum of all exponents equals the average divergence: $\sum_{i=1}^{n} \lambda_i = \langle \nabla \cdot \mathbf{f} \rangle$.
- Any bounded, non-equilibrium trajectory has at least one **zero exponent** ($\lambda_j = 0$) along the direction tangent to the flow itself.
- For the standard chaotic Lorenz attractor ($\sigma = 10, \beta = 8/3, \rho = 28$), the three exponents are $(\lambda_1, \lambda_2, \lambda_3) \approx (+0.9056,\ 0,\ -14.5723)$. Their sum is $-13.6667 = -41/3$.

Two practical metrics follow directly from the Lyapunov spectrum:
1. **Predictability horizon $t_{\text{horizon}}$:** If initial state uncertainty is $\|\delta\mathbf{x}_0\|$ and the maximum acceptable forecast error is $a$, setting $\|\delta\mathbf{x}_0\|e^{\lambda_1 t} = a$ yields *(Strogatz Ch. 9, pp. 309-340)*:

$$t_{\text{horizon}} = \frac{1}{\lambda_1}\ln\!\left(\frac{a}{\|\delta\mathbf{x}_0\|}\right) = t_L \ln\!\left(\frac{a}{\|\delta\mathbf{x}_0\|}\right)$$

where $t_L = 1/\lambda_1$ is the **Lyapunov time**. Because the dependence on $\|\delta\mathbf{x}_0\|$ is **logarithmic**, reducing sensor measurement error by a factor of $1000$ adds only a fixed constant $\frac{\ln 1000}{\lambda_1}$ to the forecast window.

2. **Fractal dimension:** Covering an attractor with boxes of side length $\varepsilon$ and counting the minimum number of occupied boxes $N(\varepsilon)$ defines the **box-counting (capacity) dimension**:

$$d_B = \lim_{\varepsilon \to 0} \frac{\ln N(\varepsilon)}{\ln(1/\varepsilon)}$$

For a smooth curve $d_B = 1$; for a smooth surface $d_B = 2$; for the middle-third Cantor set $d_B = \ln 2 / \ln 3 \approx 0.6309$. From the Lyapunov spectrum of a 3D strange attractor ($\lambda_1 > 0, \lambda_2 = 0, \lambda_3 < 0$), the **Kaplan-Yorke (Lyapunov) dimension** estimates the attractor's fractal dimension directly *(Strogatz Ch. 11)*:

$$D_{KY} = j + \frac{\sum_{i=1}^{j} \lambda_i}{|\lambda_{j+1}|}$$

where $j$ is the largest integer such that $\sum_{i=1}^{j} \lambda_i \ge 0$. For the 3D Lorenz attractor ($j = 2$), $D_{KY} = 2 + \lambda_1 / |\lambda_3| \approx 2.062$ (slightly thicker than a 2D sheet, yet zero 3D volume).

![[nld-06-lorenz-attractor-divergence.webp|560]]
*(a) Computed $(x, z)$ projection of the Lorenz strange attractor ($\sigma = 10, \beta = 8/3, \rho = 28$) orbiting the two unstable convective equilibria $C^\pm = (\pm 6\sqrt{2}, \pm 6\sqrt{2}, 27)$. (b) Time traces of two trajectories starting on the attractor separated by $\delta_0 = 10^{-6}$ in $x$: they remain visually indistinguishable until the predictability horizon near $t \approx 14.3$, then diverge completely.*

> [!example] Worked Example 6. Lorenz System Thresholds, Fractal Dimension, and Predictability Horizon
> *(Synthesized from Strogatz Ch. 9, Sec. 9.2 to 9.3, and Ch. 11)*
>
> For the Lorenz system with canonical parameters $\sigma = 10$, $\beta = 8/3$, and $\rho = 28$ (Lyapunov spectrum $\lambda_1 = +0.9056$, $\lambda_2 = 0$, $\lambda_3 = -14.5723$):
>
> **(a)** Compute the exponential volume contraction rate and verify that $\lambda_1 + \lambda_2 + \lambda_3$ matches $\nabla \cdot \mathbf{f}$. **(b)** Compute the coordinates of $C^\pm$ at $\rho = 28$ and confirm the Hopf bifurcation threshold $\rho_H$. **(c)** Compute the Kaplan-Yorke dimension $D_{KY}$. **(d)** Compute the predictability horizon for tolerance $a = 1.0$ when initial sensor error is $\|\delta\mathbf{x}_0\| = 10^{-3}$, and find how much extra forecast time is gained by upgrading the sensor to $\|\delta\mathbf{x}_0\| = 10^{-6}$.
>
> **Basis:** Standard Lorenz parameter relations; dimensionless time $t$ and state variables $(x, y, z)$.
>
> **Part (a) Step 1: Evaluate the divergence and sum of Lyapunov exponents.**
>
> $$\nabla \cdot \mathbf{f} = -(\sigma + 1 + \beta) = -\left(10 + 1 + \frac{8}{3}\right) = -\frac{41}{3} = -13.6667$$
>
> $$\lambda_1 + \lambda_2 + \lambda_3 = 0.9056 + 0 - 14.5723 = -13.6667$$
>
> **Part (b) Step 1: Compute $C^\pm$ at $\rho = 28$ and $\rho_H$.**
>
> $$x_e = y_e = \pm\sqrt{\frac{8}{3}(28 - 1)} = \pm\sqrt{\frac{8}{3}(27)} = \pm\sqrt{72} = \pm 6\sqrt{2} \approx \pm 8.485, \qquad z_e = 28 - 1 = 27$$
>
> $$\rho_H = \sigma\frac{\sigma + \beta + 3}{\sigma - \beta - 1} = 10\cdot\frac{10 + \frac{8}{3} + 3}{10 - \frac{8}{3} - 1} = 10\cdot\frac{47/3}{19/3} = \frac{470}{19} \approx 24.74$$
>
> Because $\rho = 28 > \rho_H = 24.74$, both $C^+$ and $C^-$ are unstable.
>
> **Part (c) Step 1: Compute Kaplan-Yorke dimension $D_{KY}$.**
> Here $\lambda_1 + \lambda_2 = +0.9056 \ge 0$ while $\lambda_1 + \lambda_2 + \lambda_3 < 0$, so $j = 2$:
>
> $$D_{KY} = 2 + \frac{\lambda_1 + \lambda_2}{|\lambda_3|} = 2 + \frac{0.9056}{14.5723} = 2.062$$
>
> **Part (d) Step 1: Evaluate predictability horizons for $10^{-3}$ and $10^{-6}$.**
> The Lyapunov time is $t_L = 1/\lambda_1 = 1/0.9056 = 1.104$.
>
> $$t_{\text{horizon},1} = \frac{1}{0.9056}\ln\!\left(\frac{1.0}{10^{-3}}\right) = \frac{6.9078}{0.9056} = 7.63$$
>
> $$t_{\text{horizon},2} = \frac{1}{0.9056}\ln\!\left(\frac{1.0}{10^{-6}}\right) = \frac{13.8155}{0.9056} = 15.26$$
>
> Improving sensor precision by $1000\times$ adds $\Delta t = 15.26 - 7.63 = 7.63$ time units (exactly doubling the horizon from $10^{-3}$ to $10^{-6}$, rather than multiplying it by $1000$).
>
> > [!success] Answer
> > **(a)** $\nabla \cdot \mathbf{f} = -41/3 = -13.667$, which equals $\sum \lambda_i = -13.667$.
> >
> > **(b)** $C^\pm = (\pm 8.485, \pm 8.485, 27)$; Hopf threshold $\rho_H = 470/19 \approx 24.74$.
> >
> > **(c)** Kaplan-Yorke fractal dimension $D_{KY} = 2.062$.
> >
> > **(d)** $t_{\text{horizon}} = 7.63$ at $\delta_0 = 10^{-3}$ and $15.26$ at $\delta_0 = 10^{-6}$ (net gain $\Delta t = 7.63$).

## 7. Practical engineering diagnostics: Poincare sections, delay embedding, and mechanical chaos

When an accelerometer on a gearbox, centrifugal pump, or turbomachine records an erratic signal, a mechanical engineer must decide whether the vibration is random background noise, multi-frequency beating, or deterministic nonlinear chaos. Three diagnostic tools separate these regimes in practice *(Nayfeh & Mook Ch. 4; Strogatz Ch. 8-9)*:

### 7.1 Poincare sections and FFT power spectra

A **Poincare section** reduces an $n$-dimensional continuous flow to an $(n - 1)$-dimensional discrete return map by slicing the phase space with a transverse hyperplane $\Sigma$ (or, for a periodically driven system with forcing period $T = 2\pi/\Omega$, sampling $(x(t), \dot{x}(t))$ stroboscopically at $t_n = nT + t_0$). Comparing the Poincare section alongside the Fast Fourier Transform (FFT) power spectrum distinguishes every steady-state dynamical regime:

| Dynamical Regime | Phase Portrait in $\mathbb{R}^3$ | Stroboscopic Poincare Section | FFT Power Spectrum | Largest Lyapunov Exponent $\lambda_1$ |
|---|---|---|---|---|
| **Equilibrium (static rest)** | Single point | Single fixed point | Zero (DC only) | $\lambda_1 < 0$ |
| **Period-1 oscillation** | Single closed loop | **1 isolated dot** | Discrete spikes at $\Omega$ and harmonics $2\Omega, 3\Omega$ | $\lambda_1 = 0$ (forced: $< 0$) |
| **Period-$k$ subharmonic** | $k$-loop closed orbit | **$k$ isolated dots** | Discrete spikes including subharmonics $\Omega/k$ | $\lambda_1 = 0$ (forced: $< 0$) |
| **Quasiperiodic motion** | Wound on a 2-torus (incommensurate $\Omega_1/\Omega_2$) | **Smooth closed curve (loop)** | Discrete spikes at $m\Omega_1 + n\Omega_2$ | $\lambda_1 = 0$ |
| **Deterministic chaos** | Strange attractor | **Layered fractal cloud of points** | **Broadband continuous floor** (plus peaks) | **$\lambda_1 > 0$** |

### 7.2 Delay-coordinate embedding (Takens' theorem) and mechanical failure modes

In field testing, engineers rarely measure every state variable simultaneously; often only a single scalar sensor record $s(t)$ (one accelerometer or pressure transducer) is available. **Takens' embedding theorem** proves that the topological structure, Lyapunov exponents, and fractal dimension of an unknown attractor of dimension $d$ can be reconstructed faithfully from a single scalar time series by building **time-delay vectors**:

$$\mathbf{v}(t) = \begin{bmatrix} s(t),\ s(t - \tau),\ s(t - 2\tau),\ \dots,\ s(t - (m - 1)\tau) \end{bmatrix}^T \in \mathbb{R}^m$$

provided the embedding dimension $m$ satisfies the strict inequality:

$$m > 2d$$

and the delay lag $\tau$ is chosen to avoid redundant correlation (typically the first zero of the autocorrelation function or first minimum of average mutual information).

> [!tip] Quick fact
> **Where nonlinear bifurcations and chaos strike in mechanical engineering:**
> - **Subcritical Hopf bifurcation:** Rotor-bearing **oil-whip** instability in fluid-film journal bearings, **aeroelastic wing/blade flutter**, and **axial compressor surge**.
> - **Duffing jump resonance:** Wire-rope isolators, clamped aerospace panels, and MEMS resonators under harmonic excitation.
> - **Period-doubling and chaos:** **Gear-tooth backlash** impact oscillations, **stick-slip tool chatter** in CNC turning/milling, and **two-phase boiling flow instabilities** in steam generators.

![[nld-07-poincare-and-diagnostics.webp|560]]
*Forced double-well Duffing oscillator $\ddot{x} + 0.30\dot{x} - x + x^3 = F_0\cos(1.2t)$. (a) Continuous chaotic phase trajectory at $F_0 = 0.50$ jumping unpredictably between left and right wells. (b) Stroboscopic Poincare section at $t = nT$ ($T = 2\pi/1.2$) contrasting Period-1 ($F_0 = 0.20$, 1 red triangle), Period-2 ($F_0 = 0.28$, 2 orange squares), and Chaos ($F_0 = 0.50$, blue fractal cloud).*

> [!example] Worked Example 7. Vibration Diagnostics and Takens Embedding Dimension
> *(Applied engineering diagnostic problem based on Nayfeh & Mook Ch. 4 and Strogatz Ch. 11)*
>
> A single-axis accelerometer mounted on a lightly loaded geared shaft driven at forcing frequency $f_d = 30\text{ Hz}$ records vibration across three operating loads:
> - **Load A:** Stroboscopic Poincare plot at $T = 1/30\text{ s}$ lands on 1 fixed point; FFT has sharp spikes at $30\text{ Hz}$ and $90\text{ Hz}$.
> - **Load B:** Stroboscopic plot alternates between 2 distinct points; FFT gains a sharp peak at $15\text{ Hz}$.
> - **Load C:** Stroboscopic plot forms a folded fractal cloud; FFT develops a broadband floor; estimated attractor dimension is $d = 2.062$ and $\lambda_1 = +1.8\text{ s}^{-1}$.
>
> **(a)** Identify the dynamical regime at Loads A, B, and C and explain why $90\text{ Hz}$ appears at Load A. **(b)** Determine the minimum integer embedding dimension $m$ required by Takens' theorem to reconstruct the Load C attractor from the scalar accelerometer signal.
>
> **Basis:** Stroboscopic Poincare signatures and Takens' criterion $m > 2d$.
>
> **Part (a) Step 1: Classify each load from its Poincare and FFT signatures.**
> - **Load A:** 1 stroboscopic dot indicates a **Period-1** orbit synchronized to $30\text{ Hz}$. The $90\text{ Hz}$ ($3f_d$) harmonic arises from a cubic symmetric stiffness nonlinearity ($\cos^3(2\pi f_d t)$ generates $3f_d$).
> - **Load B:** 2 stroboscopic dots and the half-frequency spike at $15\text{ Hz} = f_d / 2$ indicate a **Period-2 subharmonic** orbit created by a period-doubling bifurcation.
> - **Load C:** Folded fractal Poincare cloud, broadband FFT floor, and $\lambda_1 = +1.8\text{ s}^{-1} > 0$ confirm **deterministic chaos** (typical of gear-tooth backlash impacts).
>
> **Part (b) Step 1: Apply Takens' embedding inequality $m > 2d$.**
>
> $$2d = 2(2.062) = 4.124$$
>
> The smallest integer strictly greater than $4.124$ is $m = 5$.
>
> > [!success] Answer
> > **(a)** Load A: Period-1 nonlinear oscillation ($3f_d = 90\text{ Hz}$ from cubic stiffness); Load B: Period-2 subharmonic ($f_d/2 = 15\text{ Hz}$); Load C: Deterministic chaos ($\lambda_1 > 0$).
> >
> > **(b)** Minimum Takens embedding dimension is $m = 5$.

## 8. Self-checks

> [!question]- 1. Can the 1D autonomous equation $\dot{x} = \sin x + \cos(2x)$ produce sustained periodic oscillations $x(t)$?
> > [!success]- Answer
> > No. Every smooth 1D autonomous ODE $\dot{x} = f(x)$ is a gradient flow $\dot{x} = -dV/dx$ with $dV/dt \le 0$. Trajectories move monotonically between adjacent zeros of $f(x)$ and cannot reverse direction to oscillate.

> [!question]- 2. For the saddle-node flow $\dot{x} = r + x^2$ with $r = 0.01$ (just past the fold), what is the exact passage time $T = \int_{-\infty}^{\infty} \frac{dx}{r + x^2}$ through the ghost bottleneck?
> > [!success]- Answer
> > $T = \pi / \sqrt{r} = \pi / \sqrt{0.01} = \pi / 0.1 = 10\pi \approx 31.42$.

> [!question]- 3. A planar autonomous system has exactly two equilibria in the entire plane: one saddle and one unstable node. Could this system contain a limit cycle enclosing both equilibria?
> > [!success]- Answer
> > No. The Poincare index of a saddle is $-1$ and the index of an unstable node is $+1$, so a closed orbit enclosing both would have index $I_C = -1 + 1 = 0 \ne +1$. A limit cycle could enclose the unstable node alone ($I = +1$), never both together.

> [!question]- 4. Why is a subcritical Hopf bifurcation much more hazardous in turbomachinery or aircraft wings than a supercritical Hopf bifurcation?
> > [!success]- Answer
> > In a supercritical Hopf bifurcation, vibration amplitude grows softly from zero as $\sqrt{\mu - \mu_c}$ and disappears immediately if $\mu$ is reduced below $\mu_c$. In a subcritical Hopf bifurcation, an unstable limit cycle surrounds the stable equilibrium; crossing $\mu_c$ (or receiving a finite disturbance larger than the unstable cycle while still below $\mu_c$) triggers a sudden jump to a large-amplitude vibration with hysteresis that persists even after $\mu$ is lowered back below $\mu_c$.

> [!question]- 5. A softening Duffing oscillator ($\beta < 0$) is driven by a harmonic force $F_0\cos(\Omega t)$. Toward which side (higher or lower $\Omega$) does its resonance peak bend?
> > [!success]- Answer
> > Toward **lower frequencies** ($\Omega < \omega_0$). Because the backbone curve is $\omega(A) = \sqrt{\omega_0^2 + \frac{3}{4}\beta A^2}$ and $\beta < 0$, natural frequency decreases as amplitude increases.

> [!question]- 6. For the discrete map $x_{n+1} = 1 - 2x_n^2$, check the stability of the fixed point $x^* = 1/2$.
> > [!success]- Answer
> > First verify fixed point: $f(1/2) = 1 - 2(1/4) = 1/2$. Next compute the stability multiplier: $f'(x) = -4x \Rightarrow f'(1/2) = -2$. Because $|-2| = 2 > 1$, $x^* = 1/2$ is **unstable**.

> [!question]- 7. A chaotic system has largest Lyapunov exponent $\lambda_1 = 0.5\text{ s}^{-1}$. If you improve initial measurement accuracy by a factor of $e^5 \approx 148.4$, by how many seconds does the predictability horizon increase?
> > [!success]- Answer
> > $\Delta t_{\text{horizon}} = \frac{1}{\lambda_1}\ln(e^5) = \frac{5}{0.5} = 10\text{ s}$. Improving precision by nearly $150\times$ adds only $10\text{ s}$.

## Board-Exam Solving Guide (Under 3 Minutes)

Although nonlinear bifurcations and chaos sit outside the core PRC MESL syllabus, these five rapid patterns condense the calculations that appear in advanced engineering mathematics, vibrations, and controls assessments.

### Pattern 1: Classifying 1D Bifurcations and Finding Hysteresis Folds
- **Spot it:** $\dot{x} = f(x, r)$ with one control parameter $r$; asks for bifurcation points, equilibrium stability, or jump thresholds.
- **3-Minute Steps:**
  1. Solve $f(x, r) = 0$ for all equilibrium branches $x^*(r)$.
  2. Solve the simultaneous non-hyperbolic system $f(x, r) = 0$ and $\partial f/\partial x(x, r) = 0$ to pinpoint every bifurcation $(x_c, r_c)$.
  3. Match the local behavior to the four normal forms: pair creation/annihilation = saddle-node; crossing branches swapping stability = transcritical; symmetric $\pm\sqrt{r}$ branches = pitchfork (stabilizing $-x^3$ is supercritical; destabilizing $+x^3 - x^5$ is subcritical with fold at $r_s$).
- **Traps & conventions:** Never rely on $f'(x^*) = 0$ alone to classify stability at $r_c$; evaluate $f'(x^*, r)$ on both sides of $r_c$.
- **Sanity check:** On a 1D bifurcation diagram, adjacent branches stacked vertically at the same $r$ must alternate between stable and unstable.

### Pattern 2: Ruling Out Planar Limit Cycles (Bendixson-Dulac and Index Theory)
- **Spot it:** 2D autonomous system $\dot{x} = f(x, y), \dot{y} = g(x, y)$; asks to prove no periodic orbits exist.
- **3-Minute Steps:**
  1. Check $\nabla \cdot \mathbf{f} = \partial f/\partial x + \partial g/\partial y$ first (Bendixson, $B = 1$).
  2. If $\nabla \cdot \mathbf{f}$ changes sign, try a Dulac weight $B(x, y) = x^a y^b$ (commonly $1/(xy)$ for population/Lotka-Volterra models) on a simply connected domain $D$ and check if $\nabla \cdot (B\mathbf{f})$ has one strict sign.
  3. Alternatively, compute the Jacobian determinant $\Delta$ at every equilibrium in $D$: if all equilibria are saddles ($\Delta < 0$, index $-1$) or no equilibria exist, no closed orbit can enclose indices summing to $+1$.
- **Traps & conventions:** Bendixson-Dulac fails if $D$ has a hole (an annulus is **not** simply connected, which is why Van der Pol can have a limit cycle around an unstable origin).
- **Sanity check:** Every closed orbit in $\mathbb{R}^2$ must enclose at least one equilibrium with $\sum I = +1$.

### Pattern 3: Detecting a 2D Hopf Bifurcation
- **Spot it:** Parameterized 2D system $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x}, \mu)$; asks for onset of oscillations $\mu_c$ and frequency $\omega_0$.
- **3-Minute Steps:**
  1. Find the equilibrium $\mathbf{x}_e(\mu)$ and compute the $2 \times 2$ Jacobian $J(\mathbf{x}_e, \mu)$.
  2. Set trace $\tau(\mu_c) = 0$ and verify determinant $\Delta(\mu_c) > 0$.
  3. Verify transversality $\frac{d\tau}{d\mu}|_{\mu_c} \ne 0$; read the onset angular frequency directly as $\omega_0 = \sqrt{\Delta(\mu_c)}$.
- **Traps & conventions:** If $\Delta(\mu_c) \le 0$, the eigenvalues are real (saddle-node/pitchfork), not purely imaginary (Hopf).
- **Sanity check:** On one side of $\mu_c$ the equilibrium must be a stable spiral ($\tau < 0, \Delta > 0$); on the other side it must be an unstable spiral ($\tau > 0, \Delta > 0$).

### Pattern 4: Duffing Backbone Shift and Peak Amplitude
- **Spot it:** $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x + \beta x^3 = F_0\cos(\Omega t)$; asks for amplitude-dependent frequency or peak response.
- **3-Minute Steps:**
  1. Use $\omega(A) = \sqrt{\omega_0^2 + \frac{3}{4}\beta A^2}$ for the backbone curve (remember the $\frac{3}{4}$ factor from $\cos^3$).
  2. For peak amplitude along the backbone, substitute $\Omega^2 = \omega_0^2 + \frac{3}{4}\beta A^2$ into $(2\zeta\omega_0\Omega)A = F_0$ and solve the resulting quadratic in $u = A^2$.
  3. For coexisting amplitudes at a fixed $\Omega$, solve the cubic in $u = A^2$ from $[(\omega_0^2 - \Omega^2 + \frac{3}{4}\beta u)^2 + (2\zeta\omega_0\Omega)^2]u = F_0^2$.
- **Traps & conventions:** Hardening ($\beta > 0$) bends the peak right; softening ($\beta < 0$) bends it left. The middle root of three real amplitudes is always unstable.
- **Sanity check:** Setting $\beta = 0$ must recover the linear resonant peak $A_{\text{lin}} = F_0/(2\zeta\omega_0^2)$ at $\Omega = \omega_0$.

### Pattern 5: Discrete Map Stability and Chaotic Predictability Horizon
- **Spot it:** Iteration $x_{n+1} = f(x_n)$ or chaotic system with given $\lambda_1$ and initial error $\delta_0$.
- **3-Minute Steps:**
  1. For discrete fixed points, solve $f(x^*) = x^*$ and check $|f'(x^*)| < 1$ (stable) versus $|f'(x^*)| > 1$ (unstable); period-doubling occurs at $f'(x^*) = -1$.
  2. For a $k$-cycle, multiply derivatives around the entire cycle: $\Lambda_k = f'(x_1)f'(x_2)\cdots f'(x_k)$.
  3. For predictability horizon, plug directly into $t_{\text{horizon}} = \frac{1}{\lambda_1}\ln(a / \delta_0)$ using natural logarithm $\ln$.
- **Traps & conventions:** Do not confuse $\log_{10}$ with $\ln$ in $t_{\text{horizon}}$, and do not apply the continuous stability rule $f'(x^*) < 0$ to a discrete map.
- **Sanity check:** Reducing $\delta_0$ by $10\times$ always adds $\frac{\ln 10}{\lambda_1} \approx \frac{2.303}{\lambda_1}$ to the horizon.

## Appendix A. Formula sheet

| Category | Formula | Symbols and Units |
|---|---|---|
| **1D potential flow** | $\dot{x} = f(x) = -\dfrac{dV}{dx}$, $\quad \dfrac{dV}{dt} = -\left(\dfrac{dV}{dx}\right)^2 \le 0$ | $x$: state; $V(x)$: potential function |
| **1D bifurcation conditions** | $f(x^*, r_c) = 0$ and $\dfrac{\partial f}{\partial x}(x^*, r_c) = 0$ | $r_c$: critical control parameter |
| **Saddle-node bottleneck time** | $T_{\text{bottleneck}} = \dfrac{\pi}{\sqrt{r}}$ (for $\dot{x} = r + x^2, r > 0$) | $r$: distance past fold |
| **Bendixson-Dulac criterion** | $\nabla \cdot (B\mathbf{f}) = \dfrac{\partial(Bf)}{\partial x} + \dfrac{\partial(Bg)}{\partial y}$ single-signed on simply connected $D$ | $B(x, y)$: smooth Dulac function |
| **Poincare index rule** | $I_{\text{sink/source/center}} = +1$, $I_{\text{saddle}} = -1$, $I_{\text{closed orbit}} = +1 = \sum I_{\text{enclosed}}$ | $I$: integer winding number |
| **Van der Pol relaxation period** | $T \approx (3 - 2\ln 2)\mu \approx 1.6137\,\mu$ ($\mu \gg 1$); $T \approx 2\pi$ ($\mu \ll 1$) | $\mu$: nonlinear damping parameter |
| **2D Hopf bifurcation** | $\tau(\mu_c) = 0$, $\Delta(\mu_c) > 0$, $\left.\dfrac{d\tau}{d\mu}\right|_{\mu_c} \ne 0$, $\omega_0 = \sqrt{\Delta(\mu_c)}$ | $\tau = \text{tr}(J)$, $\Delta = \det(J)$, $\omega_0$: onset rad/s |
| **Duffing backbone curve** | $\omega(A) = \sqrt{\omega_0^2 + \dfrac{3}{4}\beta A^2} \approx \omega_0 + \dfrac{3\beta}{8\omega_0}A^2$ | $\omega_0$: linear rad/s; $\beta$: cubic stiffness/mass; $A$: amplitude (m) |
| **Duffing frequency response** | $\left[\left(\omega_0^2 - \Omega^2 + \dfrac{3}{4}\beta A^2\right)^2 + (2\zeta\omega_0\Omega)^2\right]A^2 = F_0^2$ | $\Omega$: drive rad/s; $\zeta$: damping ratio; $F_0$: $F/m$ (m/s$^2$) |
| **1D map stability & flip** | $|\Lambda| = |f'(x^*)| < 1$ (stable); $\Lambda = -1$ (period-doubling) | $\Lambda$: stability multiplier |
| **Feigenbaum constants** | $\delta = \lim_{n\to\infty}\dfrac{r_n - r_{n-1}}{r_{n+1} - r_n} \approx 4.6692$, $\quad \alpha \approx 2.5029$ | $r_n$: $n$-th period-doubling threshold |
| **1D map Lyapunov exponent** | $\lambda = \lim_{N\to\infty}\dfrac{1}{N}\sum_{n=0}^{N-1}\ln|f'(x_n)|$ | $\lambda > 0$: chaos; $\lambda < 0$: periodic |
| **Lorenz volume contraction** | $\nabla \cdot \mathbf{f} = -(\sigma + 1 + \beta)$, $\quad V(t) = V(0)e^{-(\sigma + 1 + \beta)t}$ | $\sigma, \beta$: Lorenz parameters |
| **Lorenz Hopf threshold** | $\rho_H = \sigma\dfrac{\sigma + \beta + 3}{\sigma - \beta - 1}$ ($\sigma > \beta + 1$; $\rho_H = 470/19 \approx 24.74$) | $\rho$: normalized Rayleigh number |
| **Predictability horizon** | $t_{\text{horizon}} = \dfrac{1}{\lambda_1}\ln\!\left(\dfrac{a}{\|\delta\mathbf{x}_0\|}\right)$, $\quad t_L = \dfrac{1}{\lambda_1}$ | $\lambda_1$: largest Lyapunov exp.; $a$: tolerance; $\|\delta\mathbf{x}_0\|$: initial error |
| **Box-counting & Kaplan-Yorke** | $d_B = \lim_{\varepsilon\to 0}\dfrac{\ln N(\varepsilon)}{\ln(1/\varepsilon)}$, $\quad D_{KY} = j + \dfrac{\sum_{i=1}^j \lambda_i}{|\lambda_{j+1}|}$ | $d_B, D_{KY}$: fractal dimension |
| **Takens embedding criterion** | $m > 2d$ (smallest integer $m$) | $m$: delay-vector dimension; $d$: attractor dimension |

## Appendix B. Board traps

1. **Applying the continuous stability test $f'(x^*) < 0$ to a discrete map:** In $x_{n+1} = f(x_n)$, $f'(x^*) = -2$ is negative yet **unstable** because $|-2| > 1$. Always test $|f'(x^*)| < 1$.
2. **Expecting chaos in an autonomous 2D ODE:** By Poincare-Bendixson, autonomous planar flows cannot be chaotic. Chaos requires at least 3D for autonomous ODEs (or a periodically forced 2D ODE, which is 3D in extended phase space $(x, \dot{x}, \Omega t)$).
3. **Applying Bendixson-Dulac to a domain with a hole:** An annular region $r_1 \le r \le r_2$ is multiply connected, not simply connected. A single-signed divergence on an annulus does not rule out a limit cycle encircling the hole.
4. **Assuming a limit cycle can enclose a single saddle:** Every closed orbit in $\mathbb{R}^2$ has Poincare index $+1$, while a saddle has index $-1$. A closed orbit enclosing only a saddle is topologically impossible.
5. **Forgetting the $\frac{3}{4}$ factor in Duffing harmonic balance:** Substituting $x = A\cos(\omega t)$ into $\beta x^3$ yields $\frac{3}{4}\beta A^3\cos(\omega t) + \frac{1}{4}\beta A^3\cos(3\omega t)$, not $\beta A^3\cos(\omega t)$. Dropping $\frac{3}{4}$ overstates the frequency shift by $33\%$.
6. **Treating the middle Duffing branch as physically observable:** Inside the multi-valued overhang zone, only the upper and lower branches are stable; the middle branch is an unstable separatrix between their basins.
7. **Confusing supercritical and subcritical bifurcations:** Supercritical bifurcations produce continuous, reversible growth with no hysteresis; subcritical bifurcations produce discontinuous jumps and hysteresis loops.
8. **Assuming $\tau = 0$ guarantees a Hopf bifurcation:** You must also check $\Delta = \det(J) > 0$ (otherwise eigenvalues are real, not purely imaginary) and the transversality condition $d\tau/d\mu \ne 0$.
9. **Assuming chaos means random or noisy equations:** Chaotic systems like the Lorenz equations and logistic map are completely deterministic with zero random inputs; unpredictability comes strictly from exponential amplification ($\lambda_1 > 0$) of finite initial uncertainty.
10. **Assuming $10\times$ better sensors give $10\times$ longer chaotic forecasts:** Predictability horizon grows only logarithmically ($t_{\text{horizon}} = \frac{1}{\lambda_1}\ln(a/\delta_0)$), so $10\times$ better precision adds a fixed increment $\frac{\ln 10}{\lambda_1}$, never a multiplicative factor.
11. **Mistaking a quasiperiodic Poincare loop for chaos:** A smooth closed ring on a stroboscopic Poincare map indicates two incommensurate frequencies (quasiperiodic motion on a 2-torus, $\lambda_1 = 0$), whereas chaos produces a layered fractal cloud ($\lambda_1 > 0$).
12. **Using $m = 2d$ instead of strict $m > 2d$ in Takens embedding:** Takens' theorem requires the strict inequality $m > 2d$, so an attractor of dimension $d = 2$ requires $m = 5$, not $m = 4$.

## Appendix C. Source index

### Authoritative references

| Reference | Chapters / Sections Used | Pack Sections Covered |
|---|---|---|
| Steven H. Strogatz, *Nonlinear Dynamics and Chaos* (3rd ed., CRC Press, 2024) | Ch. 2 (1D flows & potentials), Ch. 3 (1D bifurcations), Ch. 4 (ghost bottlenecks), Ch. 6 (phase plane & index theory), Ch. 7 (limit cycles, Bendixson-Dulac, Van der Pol, Lienard), Ch. 8 (Hopf & global bifurcations), Ch. 9 (Lorenz system & chaos), Ch. 10 (1D maps, logistic map, Feigenbaum), Ch. 11 (fractals & dimensions) | Sections 1, 2, 3, 5, 6, 7; Worked Examples 1, 2, 3, 5, 6 |
| Ali H. Nayfeh & Dean T. Mook, *Nonlinear Oscillations* (Wiley-VCH, 1995) | Ch. 1 (conservative & self-excited oscillators), Ch. 4 (forced Duffing oscillator, harmonic balance, backbone curve, jump phenomenon) | Sections 4, 7; Worked Examples 4, 7 |
| Hassan K. Khalil, *Nonlinear Systems* (3rd ed., Prentice Hall, 2002) | Ch. 2 (second-order systems, limit cycles, Bendixson), Ch. 4 (Lyapunov stability & invariant sets) | Sections 2, 3 |
| Lawrence Perko, *Differential Equations and Dynamical Systems* (3rd ed., Springer, 2001) | Ch. 2 (stable/unstable manifolds), Ch. 3 (limit cycles, Dulac, index theory), Ch. 4 (bifurcation normal forms) | Sections 1, 2, 3 |

### Figure provenance

| Figure File | Section | Description and Data Basis |
|---|---|---|
| `nld-01-1d-bifurcations.webp` | Section 1 | Exact analytical bifurcation diagrams for the four canonical 1D normal forms ($\dot{x} = r + x^2$, $\dot{x} = rx - x^2$, $\dot{x} = rx - x^3$, $\dot{x} = rx + x^3 - x^5$) with stability coding and hysteresis jump arrows. |
| `nld-02-global-phase-plane-manifolds.webp` | Section 2 | Computed double-well Duffing phase portraits ($\ddot{x} + \delta\dot{x} - x + x^3 = 0$): Hamiltonian level contours at $\delta = 0$ and RK45 basins of attraction plus backward-integrated saddle stable manifold $W^s(0, 0)$ at $\delta = 0.25$. |
| `nld-03-vanderpol-and-hopf.webp` | Section 3 | RK45 Van der Pol limit cycles ($\mu = 0.2$ and $\mu = 4.0$) paired with the supercritical Hopf bifurcation paraboloid ($r = \sqrt{\mu}$). |
| `nld-04-duffing-jump-resonance.webp` | Section 4 | Exact harmonic-balance frequency-response curve for $\omega_0 = 10, \zeta = 0.05, \beta = 40, F_0 = 15$ overlaid with linear response, backbone curve, unstable branch, jump arrows, and the three coexisting roots at $\Omega = 11.8\text{ rad/s}$. |
| `nld-05-logistic-bifurcation-lyapunov.webp` | Section 5 | High-resolution logistic map bifurcation diagram ($r \in [2.5, 4.0]$) aligned with its numerical Lyapunov exponent $\lambda(r)$ ($N = 400$ iterates per $r$). |
| `nld-06-lorenz-attractor-divergence.webp` | Section 6 | RK45 integration of the Lorenz strange attractor ($\sigma = 10, \beta = 8/3, \rho = 28$) in the $(x, z)$ plane and sensitive-dependence comparison of two orbits separated by $\delta_0 = 10^{-6}$ showing divergence near $t \approx 14.3$. |
| `nld-07-poincare-and-diagnostics.webp` | Section 7 | RK45 chaotic orbit ($F_0 = 0.50$) and stroboscopic Poincare sections ($t = nT, T = 2\pi/1.2$) of the forced double-well Duffing oscillator ($\delta = 0.30, \Omega = 1.2$) contrasting Period-1 ($F_0 = 0.20$), Period-2 ($F_0 = 0.28$), and Chaos ($F_0 = 0.50$). |
