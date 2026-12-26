---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Numerical methods & series solutions for ODEs"
drill: de-numerical-methods-for-odes
board-subject: MESL
tags:
  - differential-equations
  - numerical-methods
  - euler-method
  - runge-kutta
  - reviewer
---

# Numerical Methods for ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Set up a uniform mesh ($h=(t_N-t_0)/N$) and step through Forward Euler with a concavity check.
> - Compute Heun (Improved Euler) and Modified Euler (Midpoint) steps and resolve naming differences.
> - Derive $y'',y'''$ via the chain rule for Taylor methods, separate LTE from GTE, and apply Richardson error estimation.
> - Compute classical RK4 slopes $K_1$ to $K_4$ and $y_{n+1}$ without premature rounding.
> - Run Adams-Bashforth-Moulton PECE steps after RK4 startup.
> - Convert higher-order ODEs to first-order systems, step with vector RK4, and find stiffness ratio $S$ and $h_{\text{crit}}$.

Full treatment, derivations, and every worked step: [[Numerical Methods for ODEs]].

## 1. Terms

- **Uniform mesh ($h$):** Division of $[t_0,t_N]$ into $N$ equal steps of $h=(t_N-t_0)/N$, grid points $t_n=t_0+nh$. Only $y_0=y(t_0)$ is exact; later $y_n$ approximate $y(t_n)$.
- **Explicit vs. implicit:** Explicit methods compute $y_{n+1}$ directly from known values. Implicit methods place $y_{n+1}$ inside $f(t_{n+1},y_{n+1})$, requiring algebraic or Newton-Raphson solving per step.
- **One-step vs. multistep:** One-step solvers (Euler, Heun, Midpoint, Taylor, RK4) are self-starting. Multistep solvers (Adams-Bashforth-Moulton) reuse past slopes and need a one-step startup.
- **Predictor-corrector (PECE):** Predict $y_{n+1}^*$ explicitly (**P**), evaluate $f_{n+1}^*$ (**E**), correct $y_{n+1}$ implicitly (**C**), and evaluate $f_{n+1}$ (**E**).
- **Local truncation error (LTE):** Single-step error $T_{n+1}=y(t_{n+1})-[y(t_n)+h\phi(t_n,y(t_n);h)]$ starting on the exact curve. Order $p$ gives $\text{LTE}=O(h^{p+1})$.
- **Global truncation error (GTE):** Accumulated error $E_n=y(t_n)-y_n$ over $N=T/h$ steps. Order $p$ gives $\text{GTE}=O(h^p)$.
- **Lipschitz convergence:** Bounded $|\partial f/\partial y|$ ensures $\max|y(t_n)-y_n|=O(h^p)$ as $h\to 0$.
- **Absolute stability and A-stability:** On $y'=\lambda y$ ($\operatorname{Re}(\lambda)<0$), stability needs $|R(h\lambda)|<1$. A-stable methods satisfy $|R(z)|<1$ for all $\operatorname{Re}(z)<0$.
- **Stiff ODE:** System with widely separated decay modes, stiffness ratio $S=|\operatorname{Re}(\lambda_{\max})|/|\operatorname{Re}(\lambda_{\min})|\gg 10$. Fast modes limit explicit step size even after decaying away.

![[numode-01-euler-geometry-concavity.webp|420]]
*Figure 1.1. Euler path underestimating concave-up $y'=t^2+y$ and step-size behavior on $y'=y^2$. Kohler & Johnson Sec. 2.10, p. 92; Sec. 7.1, p. 472.*

## 2. Formulas

For $y'=f(t,y)$, $y(t_0)=y_0$ (same under $t\leftrightarrow x$), with $h=(t_N-t_0)/N$ and $t_n=t_0+nh$:

### One-step methods

- **Forward Euler (order 1, 1 eval/step):** $y_{n+1}=y_n+hf(t_n,y_n)$. Concavity: $y''=f_t+f_yf>0$ underestimates; $y''<0$ overestimates.
- **Heun / Improved Euler (order 2, 2 evals/step):** $$K_1=f(t_n,y_n),\quad K_2=f(t_n+h,y_n+hK_1),\quad y_{n+1}=y_n+\frac{h}{2}(K_1+K_2)$$
- **Modified Euler / Midpoint (order 2, 2 evals/step):** $$K_1=f(t_n,y_n),\quad K_2=f!\left(t_n+\frac{h}{2},y_n+\frac{h}{2}K_1\right),\quad y_{n+1}=y_n+hK_2$$
- **2-stage RK2 family:** $y_{n+1}=y_n+h(A_1K_1+A_2K_2)$, $A_1+A_2=1$, $\alpha A_2=1/2$ (Heun $\alpha=1$; Midpoint $\alpha=1/2$; Ralston $\alpha=2/3$).

![[numode-02-heun-midpoint-comparison.webp|420]]
*Figure 2.1. Geometry and $h=0.05$ accuracy of Euler, Heun, and Modified Euler on $y'=y^2$. Kohler & Johnson Sec. 7.2, pp. 475-476.*

- **Taylor method (order $p$):** $y_{n+1}=y_n+hy'_n+\frac{h^2}{2!}y''n+\dots+\frac{h^p}{p!}y^{(p)}n$, with $y''=f_t+f_yf$ and $y'''=f{tt}+2f{ty}f+f_{yy}f^2+f_yf_t+f_y^2f$.
- **Classical RK3 (order 3, 3 evals):** $K_1=f(t_n,y_n)$, $K_2=f(t_n+\frac{h}{2},y_n+\frac{h}{2}K_1)$, $K_3=f(t_n+h,y_n-hK_1+2hK_2)$, $y_{n+1}=y_n+\frac{h}{6}(K_1+4K_2+K_3)$.
- **Classical RK4 (order 4, 4 evals/step):** $$K_1=f(t_n,y_n),\quad K_2=f!\left(t_n+\frac{h}{2},y_n+\frac{h}{2}K_1\right),\quad K_3=f!\left(t_n+\frac{h}{2},y_n+\frac{h}{2}K_2\right)$$ $$K_4=f(t_n+h,y_n+hK_3),\quad y_{n+1}=y_n+\frac{h}{6}(K_1+2K_2+2K_3+K_4)$$ For $y'=f(t)$: Euler = left Riemann, Heun = trapezoidal, Midpoint = midpoint, RK4 = Simpson's $1/3$ rule.

![[numode-04-rk4-stages-and-accuracy.webp|420]]
*Figure 4.1. RK4 stage slopes $K_1$ to $K_4$ and comparison with Euler on $y'=2ty+1$. Kohler & Johnson Sec. 2.10, pp. 95-96.*

### Error order, Richardson estimate, and PECE

| Method | Evals/step | LTE | GTE | $h\to h/2$ |
| :---- | ----: | ----: | ----: | ----: |
| Euler (Taylor-1) | 1 | $O(h^2)$ | $O(h^1)$ | $\div 2$ |
| Heun / Midpoint | 2 | $O(h^3)$ | $O(h^2)$ | $\div 4$ |
| Taylor-3 / RK3 | 3 | $O(h^4)$ | $O(h^3)$ | $\div 8$ |
| Classical RK4 | 4 | $O(h^5)$ | $O(h^4)$ | $\div 16$ |

- **Richardson estimate:** $y(t^*)-y_{h/2}\approx\dfrac{y_{h/2}-y_h}{2^p-1}$ (divisors: $1$ Euler, $3$ RK2, $15$ RK4).

![[numode-03-truncation-error-order.webp|420]]
*Figure 3.1. Local vs. global truncation error and log-log convergence slopes ($p=1,2,3,4$).*

- **AB2/AM2 (order 2, 2 evals):** $y_{n+1}^*=y_n+\frac{h}{2}(3f_n-f_{n-1})$, $y_{n+1}=y_n+\frac{h}{2}(f_{n+1}^*+f_n)$.
- **AB4/AM4 (order 4, 2 evals, 3 RK4 startup steps):** $$y_{n+1}^*=y_n+\frac{h}{24}(55f_n-59f_{n-1}+37f_{n-2}-9f_{n-3})$$ $$y_{n+1}=y_n+\frac{h}{24}(9f_{n+1}^*+19f_n-5f_{n-1}+f_{n-2})$$ Check: coefficients inside parentheses sum to $24$ (weights sum to $1$).

![[numode-05-abm-multistep-workflow.webp|420]]
*Figure 5.1. AB4-AM4 PECE workflow: three RK4 startup steps populate $(f_0,f_1,f_2,f_3)$ before 2-eval marching.*

### Systems and stability

- **System form:** For $y^{(m)}=g(t,y,y',\dots,y^{(m-1)})$, set $y_1=y,\dots,y_m=y^{(m-1)}$ so $y_1'=y_2,\dots,y_m'=g$. Vector Euler and RK4 apply componentwise from the same stage state.
- **Backward Euler (implicit, order 1, A-stable):** $y_{n+1}=y_n+hf(t_{n+1},y_{n+1})$.

| Method | $R(z)$, $z=h\lambda$ | $h_{\text{crit}}$ ($\lambda_j<0$) |
| :---- | :---- | :---- |
| Forward Euler | $1+z$ | $h<2/\lvert\lambda\rvert_{\max}$ |
| RK2 (Heun/Midpoint) | $1+z+z^2/2$ | $h<2/\lvert\lambda\rvert_{\max}$ |
| Classical RK4 | $1+z+z^2/2+z^3/6+z^4/24$ | $h<2.785/\lvert\lambda\rvert_{\max}$ |
| Backward Euler | $1/(1-z)$ | Unconditional |

![[numode-07-stability-stiffness.webp|420]]
*Figure 6.2. Forward Euler stability cliff on $y''+251y'+250y=500\cos(5t)$ and stability regions $|R(z)|\le 1$. Kohler & Johnson Figs. 7.9-7.10, p. 508.*

## 3. Worked answers

Pure-math IVPs (dimensionless variables).

**1. Euler (WE 1).** $y'=t^2+y$, $y(2)=1$, $h=0.1$.

- $f(2.0,1.0)=5.0000\implies y_1=1.0+0.1(5.0000)=\boxed{1.5000}$
- $f(2.1,1.5000)=5.9100\implies y_2=1.5000+0.1(5.9100)=\boxed{2.0910}$
- $f(2.2,2.0910)=6.9310\implies y_3=2.0910+0.1(6.9310)=\boxed{2.7841}$ (exact $2.9584$; $y''>0$)

**2. Euler vs. Heun vs. Midpoint (WE 2).** $y'=-y+t$, $y(0)=0$, $h=0.1$; find $y(0.3)$.

- Euler: $y_1=0.000000$, $y_2=0.010000$, $y_3=0.01+0.1(0.19)=\boxed{0.029000}$
- Heun: $y_1=0.005000$, $y_2=0.019025$; $K_1=0.180975$, $K_2=0.262878$, $y_3=\boxed{0.041218}$
- Midpoint: $y_1=0.005000$, $y_2=0.019025$; $K_2=f(0.25,0.028074)=0.221926$, $y_3=\boxed{0.041218}$ (exact $0.040818$)

**3. Taylor and Richardson (WE 3).**

- (a) $y'=t^2+y$, $y(0)=1$, $h=0.1$; $y''=t^2+2t+y$, $y'''=t^2+2t+2+y$.
- $y_1^{(2)}=1.105000$, $y_1^{(3)}=1.105500$; $y_2^{(2)}=\boxed{1.223075}$, $y_2^{(3)}=\boxed{1.224180}$ (exact $1.224208$).
- (b) Heun ($p=2$) at $t^*=0.50$: $y_{0.05}=1.995402$, $y_{0.025}=1.998799$.
- $E_{h/2}\approx(1.998799-1.995402)/3=\boxed{0.001132}$ (actual $0.001201$).

**4. Classical RK4 (WE 4).** $y'=t+y$, $y(0)=1$, $h=0.1$.

- Step 1: $K_1=1.00000000$, $K_2=1.10000000$, $K_3=1.10500000$, $K_4=1.21050000$.
- $y_1=1.0+\frac{0.1}{6}(6.62050000)=\boxed{1.11034167}$ (exact $1.11034184$).
- Step 2: $K_1=1.21034167$, $K_2=1.32085875$, $K_3=1.32638460$, $K_4=1.44298013$.
- $y_2=1.11034167+\frac{0.1}{6}(7.94780850)=\boxed{1.24280514}$ (exact $1.24280552$).

**5. AB2-AM2 PECE (WE 5).** $y'=y-t^2+1$, $y(0)=0.5$, $h=0.2$; find $y(0.4)$.

- RK4 startup: $y_1=\boxed{0.829293}$; $f_0=1.500000$, $f_1=1.789293$.
- AB2: $y_2^*=0.829293+0.1[3(1.789293)-1.500000]=1.216081$; $f_2^*=2.056081$.
- AM2: $y_2=0.829293+0.1(2.056081+1.789293)=\boxed{1.213831}$ (exact $1.214088$).

**6. System vector RK4 (WE 6).** $y''+2y'+2y=-2$, $y(0)=0$, $y'(0)=1$, $h=0.1$.

- $\mathbf{y}'=[y_2,-2-2y_2-2y_1]^T$, $\mathbf{y}_0=[0,1]^T$.
- $\mathbf{K}_1=[1.000,-4.000]^T$, $\mathbf{K}_2=[0.800,-3.700]^T$, $\mathbf{K}_3=[0.815,-3.710]^T$, $\mathbf{K}_4=[0.629,-3.421]^T$.
- $y(0.1)=\frac{0.1}{6}(4.859)=\boxed{0.0809833}$, $y'(0.1)=1+\frac{0.1}{6}(-22.241)=\boxed{0.6293167}$.

**7. Stiffness and stability (WE 7).** $y''+251y'+250y=0$.

- $(\lambda+250)(\lambda+1)=0\implies\lambda_1=-250,\lambda_2=-1$; $S=250/1=\boxed{250}$.
- Euler: $h_{\text{crit}}=2/250=\boxed{0.008}$ ($R=-0.9231$ at $1/130$, $-1.0833$ at $1/120$).
- RK4: $h_{\text{crit}}=2.7853/250=\boxed{0.01114}$.
- Backward Euler at $h=0.1$: $R_{\text{BE}}=1/26=\boxed{0.03846}$.

## 4. Traps

1. **LTE vs. GTE:** Euler has $\text{LTE}=O(h^2)$ and $\text{GTE}=O(h)$ (first-order). RK4 has $\text{LTE}=O(h^5)$ and $\text{GTE}=O(h^4)$.
2. **Forward Euler evaluated at $t_{n+1}$:** Always use $(t_n,y_n)$; evaluating at $(t_{n+1},y_{n+1})$ is Backward Euler.
3. **Naming conflict:** Kohler & Johnson define Heun = Improved Euler (trapezoidal) and Modified Euler = Midpoint (half-step). Other texts swap "Modified Euler"; state the formula you use.
4. **RK4 stage slips:** Use $h/2$ in $K_2,K_3$ (full $h$ in $K_4$), feed $K_2$ into $K_3$, and divide by $6$ ($2$ in Heun).
5. **Missing $f_yf$ in Taylor:** $y''=f_t+f_yf$, not $f_t$.
6. **Updating one system component early:** Compute all components of $\mathbf{K}_j$ before moving to $\mathbf{K}_{j+1}$ or updating $\mathbf{y}_n$.
7. **Heavy rounding in RK4:** Carry 5 to 6 decimals during hand steps so round-off does not ruin $O(h^4)$ accuracy.
8. **Tiny $h$ on computers:** Round-off ($\propto 1/h$) eventually overtakes truncation error ($\propto h^p$).
9. **Using $|\lambda_{\min}|$ for stability:** $|\lambda_{\max}|$ always sets $h_{\text{crit}}$ for explicit solvers.
10. **Starting AB4 with Euler:** Low-order startup pollutes the 4th-order run; start with RK4.
11. **Missing finite-time blow-up:** ODEs like $y'=y^2,y(0)=1$ blow up at $t=1$; fixed-step solvers can step past the asymptote.
