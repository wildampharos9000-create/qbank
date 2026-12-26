---
type: drill-set
generated: drill_to_md
drill: de-systems-of-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Systems of ODEs"
companion: "[[Systems of ODEs - Reviewer]]"
tags:
  - drill
---
# Systems of ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Systems of ODEs - Reviewer]].

## Formulas from memory

> [!question]- SODEF1. Normal matrix form of a first-order linear ODE system and matrix product rule
> $$\mathbf{y}'(t) = P(t)\mathbf{y}(t) + \mathbf{g}(t), \qquad \frac{d}{dt}[A(t)B(t)] = A'(t)B(t) + A(t)B'(t)$$ Keep matrix multiplication order fixed because $AB \ne BA$ in general.

> [!question]- SODEF2. Abel's identity for the matrix Wronskian $W(t) = \det\Phi(t)$
> $$W(t) = W(t_0)\exp\!\left(\int_{t_0}^{t} \text{tr}\,P(s)\,ds\right)$$ where $\text{tr}\,P(s) = \sum_{i=1}^{n} p_{ii}(s)$. For constant $A$, $W(t) = W(0)e^{\text{tr}(A)\,t}$.

> [!question]- SODEF3. Eliminated scalar ODE for $x(t)$ in a $2 \times 2$ $D$-operator system $L_1(D)x + L_2(D)y = g_1$, $L_3(D)x + L_4(D)y = g_2$
> $$[L_1(D)L_4(D) - L_2(D)L_3(D)]x = L_4(D)g_1(t) - L_2(D)g_2(t)$$ The number of independent arbitrary constants equals $\deg(L_1 L_4 - L_2 L_3)$.

> [!question]- SODEF4. Laplace transform solution of the constant-coefficient IVP $\mathbf{y}' = A\mathbf{y} + \mathbf{g}(t)$, $\mathbf{y}(0) = \mathbf{y}_0$
> $$\mathbf{Y}(s) = (sI - A)^{-1}[\mathbf{y}_0 + \mathbf{G}(s)]$$ with system transfer (resolvent) matrix $(sI - A)^{-1} = \mathcal{L}\{e^{At}\}$.

> [!question]- SODEF5. Trace-determinant characteristic equation and eigenvalues of a $2 \times 2$ matrix $A$
> $$\lambda^2 - \tau\lambda + \Delta = 0, \qquad \lambda_{1,2} = \frac{\tau \pm \sqrt{\tau^2 - 4\Delta}}{2}$$ where $\tau = \text{tr}(A) = a_{11} + a_{22}$ and $\Delta = \det(A) = a_{11}a_{22} - a_{12}a_{21}$.

> [!question]- SODEF6. Two real basis solutions $\mathbf{u}(t), \mathbf{v}(t)$ from a complex eigenpair $(\alpha + i\beta, \mathbf{a} + i\mathbf{b})$
> $$\mathbf{u}(t) = e^{\alpha t}(\mathbf{a}\cos\beta t - \mathbf{b}\sin\beta t), \qquad \mathbf{v}(t) = e^{\alpha t}(\mathbf{a}\sin\beta t + \mathbf{b}\cos\beta t)$$

> [!question]- SODEF7. Second independent solution and generalized eigenvector chain for a $2 \times 2$ defective repeated eigenvalue $\lambda = \alpha$
> $$\mathbf{y}_1(t) = e^{\alpha t}\mathbf{v}_1, \qquad \mathbf{y}_2(t) = e^{\alpha t}(t\mathbf{v}_1 + \mathbf{v}_2)$$ where $(A - \alpha I)\mathbf{v}_1 = \mathbf{0}$ and $(A - \alpha I)\mathbf{v}_2 = \mathbf{v}_1$.

> [!question]- SODEF8. Matrix exponential $e^{At}$ via power series, fundamental matrix $\Phi(t)$, diagonalization, and $2 \times 2$ nilpotent splitting
> $$e^{At} = \sum_{m=0}^{\infty} \frac{t^m}{m!}A^m = \Phi(t)\Phi^{-1}(0) = T e^{Dt} T^{-1}$$ For a $2 \times 2$ defective matrix with $N = A - \alpha I$ ($N^2 = 0$), $e^{At} = e^{\alpha t}(I + tN)$.

> [!question]- SODEF9. Variation of parameters IVP formula for $\mathbf{y}' = P(t)\mathbf{y} + \mathbf{g}(t)$, $\mathbf{y}(t_0) = \mathbf{y}_0$
> $$\mathbf{y}(t) = \Phi(t)\Phi^{-1}(t_0)\mathbf{y}_0 + \Phi(t)\int_{t_0}^{t} \Phi^{-1}(s)\mathbf{g}(s)\,ds$$ For constant $A$, $\mathbf{y}(t) = e^{A(t - t_0)}\mathbf{y}_0 + \int_{t_0}^{t} e^{A(t - s)}\mathbf{g}(s)\,ds$.

> [!question]- SODEF10. Jacobian matrix $J(x, y)$ and 2D linear asymptotic stability criterion
> $$J(x, y) = \begin{bmatrix} f_x & f_y \\ g_x & g_y \end{bmatrix}$$ A $2 \times 2$ linear equilibrium is asymptotically stable if and only if $\tau = \text{tr}(A) < 0$ and $\Delta = \det(A) > 0$.

> [!question]- SODEF11. Hamiltonian system equations, divergence test, and Lyapunov orbital derivative $\dot{V}$
> Hamiltonian: $x' = H_y$, $y' = -H_x$, exact iff $f_x + g_y = 0$. Lyapunov orbital derivative: $$\dot{V}(\mathbf{y}) = \nabla V(\mathbf{y}) \cdot \mathbf{f}(\mathbf{y}) = \sum_{i=1}^{n} \frac{\partial V}{\partial y_i} f_i$$

> [!question]- SODEF12. Normal-mode eigenvalue equation for an undamped 2-DOF spring-mass system $M\mathbf{x}'' + K\mathbf{x} = \mathbf{0}$
> $$\det(K - \omega^2 M) = 0, \qquad (K - \omega_j^2 M)\mathbf{v}_j = \mathbf{0}$$ with $M = \text{diag}(m_1, m_2)$ and $K = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 + k_3 \end{bmatrix}$.


## Problems with fresh numbers

### SODEP1

Two interconnected mixing tanks operate in a loop. Tank 1 (capacity 800 gal) starts with 140 gal of fresh water ($Q_1(0) = 0$ lb). Brine enters Tank 1 from outside at 16 gal/min with concentration 1.1 lb/gal, an interconnecting pipe pumps 10 gal/min from Tank 2 into Tank 1, a return pipe pumps 4 gal/min from Tank 1 to Tank 2, and an external drain removes 6 gal/min from Tank 1. Tank 2 holds a constant 200 gal and starts with $Q_2(0) = 40$ lb of salt.

> [!question]- Part 1. Find the valid operating time $t_{\max}$ before Tank 1 overflows, in min.
> **Hint**
>
> $V_1(t) = V_{1,0} + (r_{\text{in},1} + r_{21} - r_{12} - r_{\text{out},1})t = C_1$
>
> **Work**
>
> Net inflow to Tank 1 is $r_{\text{net}} = 16 + 10 - 4 - 6 = 16$ gal/min. Setting $140 + 16t_{\max} = 800$ gives $t_{\max} = (800 - 140)/16 = 41.25\text{ min}$.
>
> **Answer:** $t_max = 41.25$ min

> [!question]- Part 2. Find the initial salt accumulation rate $Q_1'(0)$ in Tank 1, in lb/min.
> **Hint**
>
> At $t = 0$, $Q_1(0) = 0$, so $Q_1'(0) = r_{\text{in},1} c_{\text{in},1} + r_{21}(Q_2(0)/V_{2,0})$.
>
> **Work**
>
> $Q_1'(0) = (16)(1.1) + (10)(40/200) = 19.60\text{ lb/min}$.
>
> **Answer:** $Q1'(0) = 19.60$ lb/min

### SODEP2

A $2 \times 2$ homogeneous linear system $\mathbf{y}' = A\mathbf{y}$ has constant coefficient matrix $A = \begin{bmatrix} -1 & -4 \\ 4 & 0 \end{bmatrix}$ and Wronskian $W(0) = 2$ at $t = 0$.

> [!question]- Part 1. Find the trace $\tau = \text{tr}(A)$ in Abel's identity.
> **Hint**
>
> $\tau = a_{11} + a_{22}$
>
> **Work**
>
> $\tau = -1 + (0) = -1$
>
> **Answer:** $tau = -1.000$

> [!question]- Part 2. Evaluate the Wronskian $W(0.8)$ without solving the ODE system.
> **Hint**
>
> $W(t) = W(0)e^{\tau t}$
>
> **Work**
>
> $W(0.8) = 2e^{(-1)(0.8)} = 0.899$
>
> **Answer:** $W(t) = 0.8987$

### SODEP3

Consider the homogeneous initial value problem $\mathbf{y}' = \begin{bmatrix} -7 & -12 \\ 6 & 11 \end{bmatrix}\mathbf{y}$ with initial condition $y_1(0) = 1$ and $y_2(0) = 1$.

> [!question]- Part 1. Find the larger eigenvalue $\lambda_1$ and smaller eigenvalue $\lambda_2$.
> **Hint**
>
> Solve $\lambda^2 - \tau\lambda + \Delta = 0$ with $\tau = a_{11} + a_{22}$ and $\Delta = a_{11}a_{22} - a_{12}a_{21}$.
>
> **Work**
>
> The characteristic roots are $\lambda_1 = 5$ and $\lambda_2 = -1$ (eigenvectors $[-1, 1]^T$ and $[-2, 1]^T$).
>
> **Answer:** $lambda_1 = 5.000$; $lambda_2 = -1.000$

> [!question]- Part 2. Solve the IVP and evaluate $y_1(0.4)$ and $y_2(0.4)$.
> **Hint**
>
> Form $\mathbf{y}(t) = c_1 e^{\lambda_1 t}\mathbf{x}_1 + c_2 e^{\lambda_2 t}\mathbf{x}_2$, solve for $c_1, c_2$ at $t = 0$, then plug in $t = 0.4$.
>
> **Work**
>
> From $\mathbf{y}(0) = [1, 1]^T$, $c_1 = 3.000$ and $c_2 = -2.000$. At $t = 0.4$, $y_1(0.4) = -19.486$ and $y_2(0.4) = 20.827$.
>
> **Answer:** $y_1(t) = -19.486$; $y_2(t) = 20.827$

### SODEP4

A $2 \times 2$ autonomous linear system $\mathbf{y}' = A\mathbf{y}$ has coefficient matrix $A = \begin{bmatrix} 3 & 8 \\ -2 & 3 \end{bmatrix}$.

> [!question]- Part 1. Compute the trace $\tau$ and determinant $\Delta$ to classify the equilibrium at $(0, 0)$.
> **Hint**
>
> $\tau = a_{11} + a_{22}$ and $\Delta = a_{11}a_{22} - a_{12}a_{21}$.
>
> **Work**
>
> $\tau = 3 + (3) = 6$ and $\Delta = (3)(3) - (8)(-2) = 25$. Because $\Delta > 0$ and $\tau^2 - 4\Delta = -64 < 0$, the origin is a spiral.
>
> **Answer:** $tau = 6.000$; $Delta = 25.00$

> [!question]- Part 2. Find the real part $\alpha$ and positive angular frequency $\beta$ of the eigenvalues $\lambda = \alpha \pm i\beta$.
> **Hint**
>
> $\alpha = \tau / 2$ and $\beta = \sqrt{4\Delta - \tau^2} / 2$.
>
> **Work**
>
> $\alpha = 6/2 = 3.000$ and $\beta = \sqrt{4(25) - (6)^2}/2 = 4.000$.
>
> **Answer:** $alpha = 3.000$; $beta = 4.000$

### SODEP5

Solve the defective repeated-eigenvalue initial value problem $\mathbf{y}' = \begin{bmatrix} 4 & -1 \\ 1 & 6 \end{bmatrix}\mathbf{y}$ with $\mathbf{y}(1) = \begin{bmatrix} 3 \\ 3 \end{bmatrix}$.

> [!question]- Part 1. Find the repeated eigenvalue $\alpha$.
> **Hint**
>
> For a repeated root, $\tau^2 = 4\Delta$ and $\alpha = \tau / 2$.
>
> **Work**
>
> $\tau = 4 + 6 = 5 \times 2$, so $\alpha = 5$.
>
> **Answer:** $alpha = 5.000$

> [!question]- Part 2. Evaluate $y_1(1.5)$ and $y_2(1.5)$ using generalized eigenvectors or nilpotent splitting $e^{A(t-t_0)} = e^{\alpha(t-t_0)}(I + (t-t_0)N)$.
> **Hint**
>
> Set $N = A - \alpha I$ and $\Delta t = t - t_0 = 0.5$; compute $\mathbf{y}(t) = e^{\alpha \Delta t}(I + \Delta t\,N)\mathbf{y}(t_0)$.
>
> **Work**
>
> With $\Delta t = 0.5$ and $N = \begin{bmatrix} -1 & -1 \\ 1 & 1 \end{bmatrix}$, $y_1(1.5) = 0.000$ and $y_2(1.5) = 73.095$.
>
> **Answer:** $y_1(t) = 0.000$; $y_2(t) = 73.095$

### SODEP6

An undamped nonlinear pendulum obeys $x' = y$, $y' = -\omega_n^2 \sin x$ with parameter $\omega_n^2 = g/\ell = 4.5\text{ s}^{-2}$. Its conserved Hamiltonian is $H(x, y) = \frac{1}{2}y^2 - \omega_n^2 \cos x$. The pendulum is launched from the bottom equilibrium $x(0) = 0$ with initial angular speed $y(0) = \omega_0 = 4.0\text{ rad/s}$.

> [!question]- Part 1. Compute the initial Hamiltonian energy $H(0, \omega_0)$ in $\text{rad}^2/\text{s}^2$.
> **Hint**
>
> $H(0, \omega_0) = \frac{1}{2}\omega_0^2 - \omega_n^2\cos(0)$
>
> **Work**
>
> $H(0, 4.0) = 0.5(4.0)^2 - 4.5(1) = 3.500\text{ rad}^2/\text{s}^2$
>
> **Answer:** $H(0, w_0) = 3.500$ rad^2/s^2

> [!question]- Part 2. Find the minimum initial angular speed $\omega_{\text{crit}}$ at $x = 0$ required to swing over the upright saddle $(\pi, 0)$, in rad/s.
> **Hint**
>
> Set $H(0, \omega_{\text{crit}}) = H(\pi, 0) = \omega_n^2$ and solve for $\omega_{\text{crit}}$.
>
> **Work**
>
> $\frac{1}{2}\omega_{\text{crit}}^2 - 4.5 = 4.5 \Rightarrow \omega_{\text{crit}} = 2\sqrt{4.5} = 4.243\text{ rad/s}$
>
> **Answer:** $omega_crit = 4.243$ rad/s

### SODEP7

Two equal blocks of mass $m_1 = m_2 = 1$ kg slide on a frictionless horizontal surface. Block 1 is tied to the left wall by spring $k_1 = 4$ N/m, Block 2 is tied to the right wall by spring $k_3 = 12$ N/m, and a coupling spring $k_2 = 8$ N/m links the two blocks.

> [!question]- Part 1. Find the lower natural circular frequency $\omega_1$ in rad/s.
> **Hint**
>
> Solve $\det(K - \mu M) = 0$ where $K = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 + k_3 \end{bmatrix}$, then take $\omega_1 = \sqrt{\mu_1}$.
>
> **Work**
>
> Trace of $M^{-1}K$ is $\tau_K = 32.000\text{ s}^{-2}$ and $\Delta_K = 176.000\text{ s}^{-4}$, giving $\mu_1 = 7.056\text{ s}^{-2}$ and $\omega_1 = \sqrt{7.056} = 2.656\text{ rad/s}$.
>
> **Answer:** $omega_1 = 2.656$ rad/s

> [!question]- Part 2. Find the higher natural circular frequency $\omega_2$ in rad/s.
> **Hint**
>
> $\omega_2 = \sqrt{\mu_2}$ from the larger root of $\det(K - \mu M) = 0$.
>
> **Work**
>
> $\mu_2 = 24.944\text{ s}^{-2}$, so $\omega_2 = \sqrt{24.944} = 4.994\text{ rad/s}$.
>
> **Answer:** $omega_2 = 4.994$ rad/s

### SODEP8

A harvested predator population $P_1(t)$ and resource-limited prey population $P_2(t)$ obey $P_1' = (-3.0 - P_1 + P_2)P_1$ and $P_2' = (3.0 - P_1 - \alpha_2 P_2)P_2$ in the first quadrant ($P_1 \ge 0, P_2 \ge 0$), with prey limitation parameter $\alpha_2 = 0.10$.

> [!question]- Part 1. Find the critical prey-limitation threshold $\alpha_{2,\text{crit}}$ below which positive coexistence ($P_{1e} > 0, P_{2e} > 0$) exists.
> **Hint**
>
> Set $-a - P_{1e} + P_{2e} = 0$ and $c - P_{1e} - \alpha_2 P_{2e} = 0$, then require $P_{1e} > 0$.
>
> **Work**
>
> $P_{1e} = (3.0 - 3.0\alpha_2)/(1 + \alpha_2) > 0 \Rightarrow \alpha_2 < 3.0/3.0 = 1.000$.
>
> **Answer:** $alpha_2,crit = 1.000$

> [!question]- Part 2. Compute the positive coexistence equilibrium $(P_{1e}, P_{2e})$ at $\alpha_2 = 0.10$.
> **Hint**
>
> $P_{1e} = (c - a\alpha_2)/(1 + \alpha_2)$ and $P_{2e} = (a + c)/(1 + \alpha_2)$.
>
> **Work**
>
> $P_{1e} = (3.0 - 3.0(0.10))/(1 + 0.10) = 2.455$ and $P_{2e} = (3.0 + 3.0)/(1 + 0.10) = 5.455$.
>
> **Answer:** $P_1e = 2.455$; $P_2e = 5.455$


## Terms

> [!question]- SODET1. Companion matrix
> The $n \times n$ coefficient matrix formed by converting an $n$-th order scalar ODE into a first-order system via $y_1 = y, y_2 = y', \dots, y_n = y^{(n-1)}$; it has ones on the superdiagonal and $[-a_0, -a_1, \dots, -a_{n-1}]$ across the bottom row.

> [!question]- SODET2. Fundamental matrix $\Phi(t)$
> An $n \times n$ matrix whose columns are $n$ linearly independent solutions of $\mathbf{y}' = P(t)\mathbf{y}$ on $(a, b)$, satisfying $\Phi'(t) = P(t)\Phi(t)$ and $W(t) = \det\Phi(t) \ne 0$.

> [!question]- SODET3. Eigenpair $(\lambda, \mathbf{x})$
> A root $\lambda$ of $\det(A - \lambda I) = 0$ paired with a nonzero vector $\mathbf{x}$ solving $(A - \lambda I)\mathbf{x} = \mathbf{0}$; physically, $\mathbf{x}$ defines an invariant ray in state space along which solutions scale as $e^{\lambda t}$.

> [!question]- SODET4. Defective eigenvalue and generalized eigenvector
> A repeated eigenvalue whose geometric multiplicity $k = n - \text{rank}(A - \alpha I)$ is strictly smaller than its algebraic multiplicity $m$; missing solutions require generalized eigenvectors solving $(A - \alpha I)\mathbf{v}_2 = \mathbf{v}_1$.

> [!question]- SODET5. System transfer (resolvent) matrix $(sI - A)^{-1}$
> The Laplace transform $\mathcal{L}\{e^{At}\} = (sI - A)^{-1}$ that maps initial states and transformed inputs into $\mathbf{Y}(s)$; its poles in the $s$-plane are the eigenvalues of $A$.

> [!question]- SODET6. Autonomous system and nullclines
> A system $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ with no explicit time $t$. For $x' = f(x, y), y' = g(x, y)$, the $x$-nullcline ($f = 0$, vertical flow) and $y$-nullcline ($g = 0$, horizontal flow) intersect at equilibrium points.

> [!question]- SODET7. Lyapunov (neutral) stability vs. asymptotic stability
> Lyapunov stable means trajectories starting sufficiently close to $\mathbf{y}_e$ stay within any chosen tolerance for all $t \ge 0$ (as in a center). Asymptotically stable adds convergence: $\lim_{t \to \infty} \mathbf{y}(t) = \mathbf{y}_e$.

> [!question]- SODET8. Hyperbolic equilibrium
> An equilibrium point whose Jacobian eigenvalues all have nonzero real parts ($\text{Re}(\lambda_i) \ne 0$), guaranteeing that local nonlinear flow matches the linearized system by the Hartman-Grobman theorem.

> [!question]- SODET9. Hamiltonian system and separatrix
> A conservative planar system ($f_x + g_y = 0$) whose trajectories lie on level curves $H(x, y) = C$. A separatrix is a trajectory linking saddles that separates closed oscillations from unbounded motion.

> [!question]- SODET10. Limit cycle and normal mode
> A limit cycle is an isolated closed periodic orbit of a nonlinear autonomous system (trapped by the Poincare-Bendixson theorem). A normal mode is a synchronous harmonic oscillation of a multi-DOF undamped system at one natural frequency $\omega_j$ with fixed amplitude ratio $\mathbf{v}_j$.


## Theory check

> [!question]- SODEC1. Why does $D$-operator elimination often produce redundant arbitrary constants, and how do you avoid them cleanly?
> Solving both eliminated scalar ODEs independently introduces $2n$ constants, whereas only $\deg(L_1 L_4 - L_2 L_3)$ constants are independent. Substitute back into an original ODE (or solve algebraically for $y$ from $x$ and $x'$) to eliminate excess constants.

> [!question]- SODEC2. True or False: Every $2 \times 2$ matrix with a repeated eigenvalue $\lambda = \alpha$ requires a $t e^{\alpha t}$ term in its general solution.
> False. Only defective matrices ($k = 1 < m = 2$) require $t e^{\alpha t}$. A scalar matrix $A = \alpha I$ or any real symmetric matrix has a complete set of eigenvectors ($k = m$) and no $t$-multiplier.

> [!question]- SODEC3. When does the matrix exponential product rule $e^{At}e^{Bt} = e^{(A + B)t}$ hold?
> It holds if and only if $A$ and $B$ commute ($AB = BA$). In general, $e^{At}e^{Bt} \ne e^{(A + B)t}$ for non-commuting matrices.

> [!question]- SODEC4. In resonant undetermined coefficients for $\mathbf{y}' = A\mathbf{y} + \mathbf{g}_0 e^{\lambda t}$ where $\lambda$ is an eigenvalue of $A$, why is $\mathbf{y}_p = t\mathbf{a}e^{\lambda t}$ alone insufficient?
> Substituting $\mathbf{y}_p = (t\mathbf{a} + \mathbf{b})e^{\lambda t}$ yields $(A - \lambda I)\mathbf{b} = \mathbf{a} - \mathbf{g}_0$; omitting the $\mathbf{b}e^{\lambda t}$ vector generally leaves an inconsistent system.

> [!question]- SODEC5. How do you determine whether a 2D linear spiral or center rotates clockwise or counterclockwise without solving the ODE?
> Evaluate the vertical velocity $y_2' = a_{21}$ at the test point $(1, 0)$: $a_{21} > 0$ gives upward crossing (counterclockwise), while $a_{21} < 0$ gives downward crossing (clockwise).

> [!question]- SODEC6. If the Jacobian at a nonlinear equilibrium has $\tau = 0$ and $\Delta > 0$, does the nonlinear system necessarily have a center there?
> No. Purely imaginary eigenvalues ($\text{Re}(\lambda) = 0$) are non-hyperbolic, so higher-order nonlinear terms can turn the linear center into a stable spiral, an unstable spiral, or a true center. Use a conserved Hamiltonian $H$ or a Lyapunov function $V$ to settle it.

> [!question]- SODEC7. Why can a Hamiltonian system never have an asymptotically stable equilibrium or a limit cycle?
> Because $dH/dt = 0$ along every trajectory, all orbits stay locked on constant energy level curves $H(x, y) = C$ and cannot spiral inward toward an equilibrium or an isolated limit cycle.

> [!question]- SODEC8. What conditions in Lyapunov's direct method prove asymptotic stability of $\mathbf{y}_e = \mathbf{0}$, and what conditions in Poincare-Bendixson guarantee a planar limit cycle?
> Lyapunov: a positive definite $V(\mathbf{y})$ ($V(\mathbf{0}) = 0, V > 0$) with strictly negative definite orbital derivative $\dot{V} = \nabla V \cdot \mathbf{f} < 0$. Poincare-Bendixson: a closed, bounded, positively invariant trapping region in $\mathbb{R}^2$ containing no equilibrium points.
