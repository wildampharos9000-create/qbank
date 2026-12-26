---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-systems-of-odes
board-subject: MESL
tags:
  - differential-equations
  - systems-of-odes
  - reviewer
---

# Systems of ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Write coupled first-order linear ODEs in matrix form $\mathbf{y}'=P(t)\mathbf{y}+\mathbf{g}(t)$, convert an $n$-th order scalar ODE to a companion system, and apply the Wronskian and Abel's identity.
> - Solve $2\times 2$ constant-coefficient systems by $D$-operator elimination without redundant constants, and solve forced IVPs with Laplace transforms.
> - Solve $\mathbf{y}'=A\mathbf{y}$ using eigenvalues and eigenvectors for distinct real, complex conjugate, and repeated defective cases.
> - Build fundamental matrices $\Phi(t)$ and $e^{At}$ (diagonalization or nilpotent splitting), and apply variation of parameters.
> - Classify 2D linear equilibria and stability from $(\tau,\Delta)$ and read rotation direction from $a_{21}$.
> - Find equilibria of nonlinear autonomous systems, linearize with the Jacobian, flag borderline centers, and settle stability with $H(x,y)$ or a Lyapunov function $V(\mathbf{y})$.
> - Compute natural frequencies and mode shapes for 2-DOF undamped spring-mass systems.

Full treatment and all 12 worked examples: [[Systems of ODEs]].

## 1. Terms

- **First-order linear system:** $n$ coupled equations written as $\mathbf{y}'(t)=P(t)\mathbf{y}(t)+\mathbf{g}(t)$; homogeneous if $\mathbf{g}=\mathbf{0}$.
- **Companion matrix:** Coefficient matrix from setting $y_1=y,y_2=y',\dots,y_n=y^{(n-1)}$; ones on the superdiagonal and $-a_0,\dots,-a_{n-1}$ on the bottom row.
- **Wronskian and fundamental matrix:** $\Phi(t)=[\mathbf{y}_1,\dots,\mathbf{y}_n]$ is a fundamental matrix when $W(t)=\det\Phi(t)\ne 0$ on $(a,b)$.
- **Eigenpair $(\lambda,\mathbf{x})$:** Root $\lambda$ of $\det(A-\lambda I)=0$ and nonzero $\mathbf{x}$ solving $(A-\lambda I)\mathbf{x}=\mathbf{0}$. Solutions along $\mathbf{x}$ scale as $e^{\lambda t}$.
- **Defective eigenvalue:** Repeated eigenvalue with geometric multiplicity $k=n-\operatorname{rank}(A-\lambda I)$ smaller than algebraic multiplicity $m$; needs generalized eigenvectors from $(A-\alpha I)\mathbf{v}_2=\mathbf{v}_1$.
- **Transfer matrix (resolvent):** $(sI-A)^{-1}=\mathcal{L}{e^{At}}$; its poles equal the eigenvalues of $A$.
- **Autonomous system and nullclines:** $\mathbf{y}'=\mathbf{f}(\mathbf{y})$ with no explicit $t$. Equilibria occur where $f=0$ and $g=0$ intersect; trajectories never cross.
- **Lyapunov vs. asymptotic stability:** Lyapunov stable (neutral) stays near the equilibrium for $t\ge 0$ (as in a center). Asymptotically stable also converges to it as $t\to\infty$.
- **Hyperbolic equilibrium:** Every Jacobian eigenvalue has $\operatorname{Re}(\lambda_i)\ne 0$, so linearization matches local nonlinear flow (Hartman-Grobman theorem). Non-hyperbolic cases ($\operatorname{Re}(\lambda)=0$) are inconclusive under linearization.
- **Hamiltonian system and separatrix:** Conservative system with $f_x+g_y=0$ whose trajectories follow $H(x,y)=C$. A separatrix links saddles and divides closed orbits from unbounded motion.
- **Limit cycle:** Isolated periodic orbit of a nonlinear system inside an equilibrium-free trapping region (Poincare-Bendixson theorem).
- **Normal mode:** Synchronous oscillation of a 2-DOF undamped system at one natural frequency $\omega_j$ with amplitude ratio $\mathbf{v}_j$.

![[sys-06-linear-phase-portraits.webp|420]]
*Six primary 2D linear equilibrium types with dashed eigenvector rays. Source: Systems of ODEs, Sec. 5.2.*

## 2. Formulas

- **Matrix product rule:** $(AB)'=A'B+AB'$ (do not commute).
- **Abel's identity:** $W(t)=W(t_0)\exp!\left(\int_{t_0}^{t}\operatorname{tr}P(s),ds\right)$.
- **$2\times 2$ $D$-elimination ($D=d/dt$):** $[L_1(D)L_4(D)-L_2(D)L_3(D)]x=L_4g_1-L_2g_2$; independent constants equal $\deg(L_1L_4-L_2L_3)$.
- **Laplace IVP ($t\ge 0$):** $\mathbf{Y}(s)=(sI-A)^{-1}[\mathbf{y}_0+\mathbf{G}(s)]$.

![[sys-02-elimination-vs-eigen-workflow.webp|420]]
*Workflow comparison of $D$-elimination, eigenvalues, and Laplace transforms. Source: Systems of ODEs, Sec. 2.*

- **$2\times 2$ characteristic eq.:** $\lambda^2-\tau\lambda+\Delta=0$, where $\tau=\operatorname{tr}(A)=a_{11}+a_{22}$ and $\Delta=\det(A)=a_{11}a_{22}-a_{12}a_{21}$.
- **Distinct/complete eigenpairs:** $\mathbf{y}(t)=\sum_{i=1}^{n}c_i e^{\lambda_i t}\mathbf{x}_i$.
- **Complex pair ($\lambda=\alpha\pm i\beta$, $\mathbf{x}=\mathbf{a}+i\mathbf{b}$):** $$\mathbf{u}=e^{\alpha t}(\mathbf{a}\cos\beta t-\mathbf{b}\sin\beta t),\qquad \mathbf{v}=e^{\alpha t}(\mathbf{a}\sin\beta t+\mathbf{b}\cos\beta t)$$
- **Defective repeated ($2\times 2$):** $\mathbf{y}_1=e^{\alpha t}\mathbf{v}_1$, $\mathbf{y}_2=e^{\alpha t}(t\mathbf{v}_1+\mathbf{v}_2)$ with $(A-\alpha I)\mathbf{v}_1=\mathbf{0}$, $(A-\alpha I)\mathbf{v}_2=\mathbf{v}_1$.
- **Matrix exponential:** $e^{At}=\Phi(t)\Phi^{-1}(0)$; diagonalizable: $Te^{Dt}T^{-1}$; $2\times 2$ nilpotent ($N=A-\alpha I$, $N^2=0$): $e^{\alpha t}(I+tN)$.
- **Variation of parameters:** $\mathbf{y}(t)=\Phi(t)\Phi^{-1}(t_0)\mathbf{y}_0+\Phi(t)\int_{t_0}^{t}\Phi^{-1}(s)\mathbf{g}(s),ds$.

![[sys-03-eigenvalue-solution-modes.webp|420]]
*Time-domain response modes: distinct real, damped spiral, and defective repeated. Source: Systems of ODEs, Sec. 3.4.*

| $(\tau,\Delta)$ condition | Equilibrium | Stability |
| :---- | :---- | :---- |
| $\Delta<0$ | Saddle | Unstable |
| $\Delta>0,\tau<0,\tau^2-4\Delta>0$ | Stable node | Asympt. stable |
| $\Delta>0,\tau>0,\tau^2-4\Delta>0$ | Unstable node | Unstable |
| $\Delta>0,\tau<0,\tau^2-4\Delta<0$ | Stable spiral | Asympt. stable |
| $\Delta>0,\tau>0,\tau^2-4\Delta<0$ | Unstable spiral | Unstable |
| $\Delta>0,\tau=0$ | Center | Neutral (Lyapunov) |
| $\Delta=\tau^2/4>0$ | Star ($k=2$) / improper ($k=1$) | Asymp. stable if $\tau<0$ |
| $\Delta=0$ | Line of equilibria | Degenerate |

- **2D asymptotic stability shortcut:** $\tau<0$ and $\Delta>0$.
- **Rotation direction:** $a_{21}>0$ CCW; $a_{21}<0$ CW.
- **Jacobian / Hamiltonian / Lyapunov:** $J=\begin{bmatrix}f_x&f_y\g_x&g_y\end{bmatrix}$; Hamiltonian: $f_x+g_y=0$, $x'=H_y,y'=-H_x$; Lyapunov: $\dot{V}=\nabla V\cdot\mathbf{f}$ ($V>0,\dot{V}<0\Rightarrow$ asympt. stable).
- **2-DOF normal modes:** $\det(K-\omega^2 M)=0$, $(K-\omega_j^2 M)\mathbf{v}_j=\mathbf{0}$, $K=\begin{bmatrix}k_1+k_2&-k_2\-k_2&k_2+k_3\end{bmatrix}$ ($\omega_j$ in rad/s).

![[sys-05-trace-determinant-plane.webp|420]]
*Complete $(\tau,\Delta)$ stability plane with $\Delta=\tau^2/4$. Source: Systems of ODEs, Sec. 5.2.*

## 3. Worked answers

**A. $D$-operator elimination.** Given $x'=2x+3y$, $y'=2x+y$, $x(0)=1$, $y(0)=4$.

1. $(D-2)x-3y=0$, $-2x+(D-1)y=0$.
2. $[(D-2)(D-1)-6]x=(D-4)(D+1)x=0 \Rightarrow x=c_1e^{4t}+c_2e^{-t}$.
3. $y=\frac{1}{3}(x'-2x)=\frac{2}{3}c_1e^{4t}-c_2e^{-t}$.
4. At $t=0$: $c_1+c_2=1$, $\frac{2}{3}c_1-c_2=4 \Rightarrow c_1=3,c_2=-2$.
5. $\boxed{x=3e^{4t}-2e^{-t},;y=2e^{4t}+2e^{-t}}$.

**B. Distinct real eigenvalues.** Given $A=\begin{bmatrix}1&-3\1&5\end{bmatrix}$, $\mathbf{y}(0)=[1,1]^T$.

1. $\tau=6,\Delta=8 \Rightarrow (\lambda-4)(\lambda-2)=0 \Rightarrow \lambda_1=4,\lambda_2=2$.
2. $\mathbf{x}_1=[-1,1]^T$, $\mathbf{x}_2=[-3,1]^T$.
3. At $t=0$: $-c_1-3c_2=1$, $c_1+c_2=1 \Rightarrow c_1=2,c_2=-1$.
4. $\boxed{\mathbf{y}(t)=[-2e^{4t}+3e^{2t},;2e^{4t}-e^{2t}]^T}$.

**C. Defective repeated eigenvalue.** Given $A=\begin{bmatrix}2&-1\1&4\end{bmatrix}$, $\mathbf{y}(1)=[1,3]^T$.

1. $\tau=6,\Delta=9 \Rightarrow \lambda=3$ ($m=2$).
2. $(A-3I)\mathbf{v}_1=\mathbf{0}\Rightarrow\mathbf{v}_1=[-1,1]^T$ ($k=1$, defective).
3. $(A-3I)\mathbf{v}_2=\mathbf{v}_1\Rightarrow u_1+u_2=1$; pick $\mathbf{v}_2=[1,0]^T$.
4. $\mathbf{y}=c_1e^{3t}[-1,1]^T+c_2e^{3t}[1-t,t]^T$.
5. At $t=1$: $c_1=-e^{-3}$, $c_2=4e^{-3}$.
6. $\boxed{\mathbf{y}(t)=[(-4t+5)e^{3(t-1)},;(4t-1)e^{3(t-1)}]^T}$.

**D. Matrix exponential.** Given $A=\begin{bmatrix}1&2\2&1\end{bmatrix}$.

1. $\lambda_1=3,\mathbf{x}_1=[1,1]^T$; $\lambda_2=-1,\mathbf{x}_2=[1,-1]^T$.
2. $T=\begin{bmatrix}1&1\1&-1\end{bmatrix}$, $T^{-1}=\frac{1}{2}T$.
3. $\boxed{e^{At}=Te^{Dt}T^{-1}=\frac{1}{2}\begin{bmatrix}e^{3t}+e^{-t}&e^{3t}-e^{-t}\e^{3t}-e^{-t}&e^{3t}+e^{-t}\end{bmatrix}}$.

**E. Stability and Lyapunov check.**

1. $A=\begin{bmatrix}-3&4\-2&1\end{bmatrix}$: $\tau=-2<0,\Delta=5>0,\tau^2-4\Delta=-16<0,a_{21}=-2<0$. $\boxed{\text{Asymptotically stable spiral, clockwise}}$.
2. $x'=-y-x^3,y'=x-y^3$ at $(0,0)$: $J(0,0)=\begin{bmatrix}0&-1\1&0\end{bmatrix}\Rightarrow\lambda=\pm i$ (inconclusive). $V=\frac{1}{2}(x^2+y^2)>0\Rightarrow\dot{V}=-(x^4+y^4)<0$. $\boxed{\text{Globally asymptotically stable}}$.

**F. 2-DOF normal modes.** Given $m_1=m_2=1\text{ kg}$, $k_1=k_3=2\text{ N/m}$, $k_2=3\text{ N/m}$.

1. $M=\operatorname{diag}(1,1)\text{ kg}$, $K=\begin{bmatrix}5&-3\-3&5\end{bmatrix}\text{ N/m}$.
2. $\det(K-\mu M)=(5-\mu)^2-9=(\mu-2)(\mu-8)=0\Rightarrow\mu_1=2,\mu_2=8\text{ s}^{-2}$.
3. $\boxed{\omega_1=\sqrt{2}\approx1.414\text{ rad/s},;\mathbf{v}_1=[1,1]^T;\quad\omega_2=2\sqrt{2}\approx2.828\text{ rad/s},;\mathbf{v}_2=[1,-1]^T}$.

![[sys-08-coupled-engineering-systems.webp|420]]
*2-DOF spring-mass normal modes (F) and predator-prey trajectories. Source: Systems of ODEs, Sec. 7.3.*

## 4. Traps

- **Redundant constants in elimination:** Solving both scalar ODEs separately yields $2n$ constants instead of $n$; substitute back into one original equation to eliminate extras.
- **Incomplete defective solution:** $\mathbf{y}_2=te^{\alpha t}\mathbf{v}_1$ alone fails $\mathbf{y}'=A\mathbf{y}$; include $\mathbf{v}_2e^{\alpha t}$ from $(A-\alpha I)\mathbf{v}_2=\mathbf{v}_1$.
- **Assuming repeated means defective:** Scalar ($A=\alpha I$) and real symmetric matrices always have $n$ independent eigenvectors.
- **Matrix exponential product rule:** $e^{At}e^{Bt}=e^{(A+B)t}$ holds only when $AB=BA$.
- **Resonant undetermined coefficients:** Matching an eigenvalue $\lambda$ requires $(t\mathbf{a}+\mathbf{b})e^{\lambda t}$, not $t\mathbf{a}e^{\lambda t}$ alone.
- **Sign flip in $sI-A$:** Off-diagonals of $sI-A$ are negated ($-a_{ij}$).
- **Center stability label:** A center ($\tau=0,\Delta>0$) is Lyapunov stable (neutral), not asymptotically stable.
- **Linearizing a center:** Purely imaginary Jacobian eigenvalues cannot settle nonlinear stability; use $V$ or $H$.
- **Missing boundary equilibria:** Factoring $x'=x(\dots)=0$ produces extinction equilibria on the axes ($x=0$ or $y=0$).
- **Stiffness matrix signs:** Diagonals of $K$ are positive sums ($k_1+k_2$); off-diagonals are negative ($-k_2$).
- **Nonzero $t_0$:** Use $\Phi(t)\Phi^{-1}(t_0)\mathbf{y}_0=e^{A(t-t_0)}\mathbf{y}_0$, not $e^{At}\mathbf{y}_0$.
- **Rotation direction entry:** Check $a_{21}$ (bottom-left), not $a_{12}$.
