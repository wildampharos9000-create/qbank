---
type: drill-set
generated: drill_to_md
drill: de-numerical-methods-for-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Numerical Methods for ODEs"
companion: "[[Numerical Methods for ODEs - Reviewer]]"
tags:
  - drill
---
# Numerical Methods for ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Numerical Methods for ODEs - Reviewer]].

## Formulas from memory

> [!question]- NM1F1. Uniform mesh step size $h$ and grid points $t_n$ on $[t_0, t_0 + T]$ with $N$ equal subintervals
> $$h = \frac{T}{N} = \frac{t_N - t_0}{N}, \qquad t_n = t_0 + nh \quad (n = 0, 1, \dots, N)$$ Only $(t_0, y_0)$ is exact; every later $y_n$ approximates $y(t_n)$.

> [!question]- NM1F2. Forward Euler recursion for $y' = f(t, y)$ and its concavity bias rule
> $$y_{n+1} = y_n + h\,f(t_n, y_n), \qquad t_{n+1} = t_n + h$$ Order $1$ (LTE $O(h^2)$, GTE $O(h)$, 1 eval/step). If $y'' = f_t + f_y f > 0$ (concave up), Euler underestimates; if $y'' < 0$ (concave down), it overestimates.

> [!question]- NM1F3. Heun's method (Improved Euler) predictor, slopes $K_1, K_2$, and trapezoidal corrector
> $$K_1 = f(t_n, y_n), \qquad y_{n+1}^* = y_n + hK_1, \qquad K_2 = f(t_n + h, y_{n+1}^*)$$ $$y_{n+1} = y_n + \frac{h}{2}(K_1 + K_2)$$ Order $2$ (LTE $O(h^3)$, GTE $O(h^2)$, 2 evals/step).

> [!question]- NM1F4. Modified Euler's method (Explicit midpoint method) slopes and update formula
> $$K_1 = f(t_n, y_n), \qquad K_2 = f\!\left(t_n + \frac{h}{2},\; y_n + \frac{h}{2}K_1\right), \qquad y_{n+1} = y_n + hK_2$$ Order $2$ (LTE $O(h^3)$, GTE $O(h^2)$, 2 evals/step).

> [!question]- NM1F5. General 2-stage RK2 family update and parameter relations for $A_1, A_2, \alpha$
> $$y_{n+1} = y_n + h(A_1 K_1 + A_2 K_2), \qquad K_2 = f(t_n + \alpha h,\; y_n + \alpha h K_1)$$ $$A_1 + A_2 = 1, \qquad \alpha A_2 = \frac{1}{2}$$ Heun uses $\alpha = 1$; Midpoint uses $\alpha = 1/2$; Ralston uses $\alpha = 2/3$ ($A_1 = 1/4, A_2 = 3/4$).

> [!question]- NM1F6. Chain-rule formulas for $y''$ and $y'''$ from $y' = f(t, y)$
> $$y'' = f_t + f_y f$$ $$y''' = f_{tt} + 2f_{ty}f + f_{yy}f^2 + f_y f_t + f_y^2 f$$ Subscripts denote partial derivatives evaluated at $(t, y)$.

> [!question]- NM1F7. Taylor series method of order $p$ for $y' = f(t, y)$
> $$y_{n+1} = y_n + h y'_n + \frac{h^2}{2!}y''_n + \frac{h^3}{3!}y'''_n + \dots + \frac{h^p}{p!}y^{(p)}_n$$ Order $p = 1$ recovers Forward Euler; order $p$ gives LTE $O(h^{p+1})$ and GTE $O(h^p)$.

> [!question]- NM1F8. Classical 3-stage, 3rd-order Runge-Kutta (RK3) stages and update
> $$K_1 = f(t_n, y_n), \quad K_2 = f\!\left(t_n + \frac{h}{2},\, y_n + \frac{h}{2}K_1\right), \quad K_3 = f(t_n + h,\, y_n - hK_1 + 2hK_2)$$ $$y_{n+1} = y_n + \frac{h}{6}(K_1 + 4K_2 + K_3)$$ Order $3$ (LTE $O(h^4)$, GTE $O(h^3)$, 3 evals/step).

> [!question]- NM1F9. Classical 4-stage, 4th-order Runge-Kutta (RK4) stages $K_1$ to $K_4$ and update
> $$K_1 = f(t_n, y_n), \qquad K_2 = f\!\left(t_n + \frac{h}{2},\; y_n + \frac{h}{2}K_1\right)$$ $$K_3 = f\!\left(t_n + \frac{h}{2},\; y_n + \frac{h}{2}K_2\right), \qquad K_4 = f(t_n + h,\; y_n + hK_3)$$ $$y_{n+1} = y_n + \frac{h}{6}(K_1 + 2K_2 + 2K_3 + K_4)$$ Order $4$ (LTE $O(h^5)$, GTE $O(h^4)$, 4 evals/step).

> [!question]- NM1F10. Adams-Bashforth-Moulton 2nd-order (AB2/AM2) and 4th-order (AB4/AM4) formulas
> AB2/AM2: $$y_{n+1}^* = y_n + \frac{h}{2}(3f_n - f_{n-1}), \qquad y_{n+1} = y_n + \frac{h}{2}(f_{n+1}^* + f_n)$$ AB4/AM4: $$y_{n+1}^* = y_n + \frac{h}{24}(55f_n - 59f_{n-1} + 37f_{n-2} - 9f_{n-3})$$ $$y_{n+1} = y_n + \frac{h}{24}(9f_{n+1}^* + 19f_n - 5f_{n-1} + f_{n-2})$$ Weights inside every Adams formula always sum to $1$ after factoring out $h$.

> [!question]- NM1F11. Richardson error estimator for step-halving ($h$ vs. $h/2$) on a $p$-th order solver
> $$y(t^*) - y_{h/2} \approx \frac{y_{h/2} - y_h}{2^p - 1}$$ Denominator $2^p - 1$ equals $1$ for Euler ($p = 1$), $3$ for Heun/Midpoint ($p = 2$), and $15$ for RK4 ($p = 4$).

> [!question]- NM1F12. Explicit stability bounds $h_{\text{crit}}$, Backward Euler update and $R(z)$, and stiffness ratio $S$
> For real $\lambda_j < 0$: Forward Euler and RK2 require $h < 2/|\lambda_{\max}|$; RK4 requires $h < 2.7853/|\lambda_{\max}|$. Backward Euler is $y_{n+1} = y_n + h f(t_{n+1}, y_{n+1})$ with $R(z) = 1/(1 - z)$ (A-stable for all $\operatorname{Re}(z) < 0$). Stiffness ratio: $$S = \frac{|\operatorname{Re}(\lambda_{\max})|}{|\operatorname{Re}(\lambda_{\min})|}$$


## Problems with fresh numbers

### NM1P1

Apply three steps of Forward Euler's method with step size $h = 0.1$ to the initial value problem $y' = 0.5t^2 + 1.0y$, $y(2.5) = 2.0$.

> [!question]- Part 1. Find $y_1 \approx y(2.6)$ and $y_2 \approx y(2.7)$.
> **Hint**
>
> Use $y_{n+1} = y_n + h\,f(t_n, y_n)$, always evaluating $f$ at the previous grid point.
>
> **Work**
>
> $f_0 = 0.5(2.5)^2 + 1.0(2.0) = 5.1250 \implies y_1 = 2.0 + 0.1(5.1250) = 2.5125$; $f_1 = 0.5(2.6)^2 + 1.0(2.5125) = 5.8925 \implies y_2 = 2.5125 + 0.1(5.8925) = 3.1018$.
>
> **Answer:** $y_1 = 2.5125$; $y_2 = 3.1018$

> [!question]- Part 2. Find $y_3 \approx y(2.8)$.
> **Hint**
>
> Evaluate $f_2 = f(t_2, y_2)$ and advance one more step of length $h$.
>
> **Work**
>
> $f_2 = 0.5(2.7)^2 + 1.0(3.1018) = 6.7468 \implies y_3 = 3.1018 + 0.1(6.7468) = 3.7764$.
>
> **Answer:** $y_3 = 3.7764$

### NM1P2

Consider the nonlinear IVP $y' = 1.0x + 2.0y^2$, $y(0.0) = 1.50$, with step size $h = 0.2$.

> [!question]- Part 1. Compute one step $y_1 \approx y(0.2)$ using Heun's method (Improved Euler).
> **Hint**
>
> Find $K_1 = f(x_0, y_0)$, predictor $y_1^* = y_0 + hK_1$, $K_2 = f(x_0 + h, y_1^*)$, then $y_1 = y_0 + \frac{h}{2}(K_1 + K_2)$.
>
> **Work**
>
> $K_1 = 4.5000$, $y_1^* = 1.50 + 0.2(4.5000) = 2.4000$, $K_2 = 1.0(0.2) + 2.0(2.4000)^2 = 11.7200$, so $y_1 = 1.50 + \frac{ 0.2 }{2}(4.5000 + 11.7200) = 3.1220$.
>
> **Answer:** $y_1 (Heun) = 3.1220$

> [!question]- Part 2. Compute one step $y_1 \approx y(0.2)$ using Modified Euler's method (Explicit Midpoint).
> **Hint**
>
> Take a half-step to $(x_0 + h/2,\; y_0 + \frac{h}{2}K_1)$, evaluate $K_2$ there, and set $y_1 = y_0 + hK_2$.
>
> **Work**
>
> $x_{\text{mid}} = 0.10$, $y_{\text{mid}} = 1.50 + 0.5(0.2)(4.5000) = 1.9500$, $K_2 = 1.0(0.10) + 2.0(1.9500)^2 = 7.7050$, so $y_1 = 1.50 + 0.2(7.7050) = 3.0410$.
>
> **Answer:** $y_1 (Midpoint) = 3.0410$

### NM1P3

For the IVP $y' = 1t^2 + 2y$, $y(0.0) = 0.5$, take one step of size $h = 0.1$ using Taylor series methods.

> [!question]- Part 1. Find $y''(0.0)$ and the 2nd-order Taylor approximation $y_1^{(2)} \approx y(0.1)$.
> **Hint**
>
> Differentiate $y' = at^2 + by$ using the chain rule: $y'' = 2at + by'$, then substitute into $y_1^{(2)} = y_0 + hy'_0 + \frac{h^2}{2}y''_0$.
>
> **Work**
>
> $y'_0 = 1(0.0)^2 + 2(0.5) = 1.0000$, $y''_0 = 2(1)(0.0) + 2(1.0000) = 2.0000$, so $y_1^{(2)} = 0.5 + 0.1(1.0000) + \frac{ 0.1^2}{2}(2.0000) = 0.61000$.
>
> **Answer:** $y''_0 = 2.0000$; $y_1 (Order 2) = 0.61000$

> [!question]- Part 2. Find the 3rd-order Taylor approximation $y_1^{(3)} \approx y(0.1)$.
> **Hint**
>
> Differentiate again: $y''' = 2a + by''$, then add $\frac{h^3}{6}y'''_0$ to $y_1^{(2)}$.
>
> **Work**
>
> $y'''_0 = 2(1) + 2(2.0000) = 6.0000$, so $y_1^{(3)} = 0.61000 + \frac{ 0.1^3}{6}(6.0000) = 0.61100$.
>
> **Answer:** $y_1 (Order 3) = 0.61100$

### NM1P4

A $p = 4$-order numerical ODE solver is tested at $t^*$ using step halving. At step size $h$, it returns $y_h = 3.900000$; at step size $h/2$, it returns $y_{h/2} = 3.909000$. In a separate test with the same order-$p$ solver, the global error at step size $h$ is $E_h = 0.0076$.

> [!question]- Part 1. Use Richardson error estimation to approximate the signed error $E_{h/2} = y(t^*) - y_{h/2}$.
> **Hint**
>
> $E_{h/2} \approx \frac{y_{h/2} - y_h}{2^p - 1}$.
>
> **Work**
>
> $E_{h/2} \approx \frac{ 3.909000 - 3.900000 }{2^{ 4 } - 1} = \frac{ 0.009000 }{ 15 } = 0.000600$.
>
> **Answer:** $E_{h/2} = 0.0006000$

> [!question]- Part 2. Estimate the global error if the step size is reduced from $h$ to $h/2$.
> **Hint**
>
> Global truncation error scales as $O(h^p)$, so dividing $h$ by $k$ divides the error by $k^p$.
>
> **Work**
>
> $E_{h/2 } \approx \frac{E_h}{ 2^{ 4 }} = \frac{ 0.0076 }{ 2^{ 4 }} = 0.000475$.
>
> **Answer:** $E_{h/k} = 0.0004750$

### NM1P5

Execute one step of classical 4th-order Runge-Kutta (RK4) with $h = 0.2$ on the IVP $y' = 1t + (-2)y$, $y(0.5) = 2.0$.

> [!question]- Part 1. Find the two midpoint stage slopes $K_2$ and $K_3$.
> **Hint**
>
> Compute $K_1 = f(t_0, y_0)$, then $K_2 = f(t_0 + \frac{h}{2}, y_0 + \frac{h}{2}K_1)$ and $K_3 = f(t_0 + \frac{h}{2}, y_0 + \frac{h}{2}K_2)$.
>
> **Work**
>
> $K_1 = -3.50000$, $K_2 = 1(0.60) + (-2)[2.0 + 0.5(0.2)(-3.50000)] = -2.70000$, $K_3 = 1(0.60) + (-2)[2.0 + 0.5(0.2)(-2.70000)] = -2.86000$.
>
> **Answer:** $K_2 = -2.7000$; $K_3 = -2.8600$

> [!question]- Part 2. Find $y_1 \approx y(0.7)$.
> **Hint**
>
> Compute $K_4 = f(t_0 + h, y_0 + hK_3)$ and combine $y_1 = y_0 + \frac{h}{6}(K_1 + 2K_2 + 2K_3 + K_4)$.
>
> **Work**
>
> $K_4 = -2.15600$, so $y_1 = 2.0 + \frac{ 0.2 }{6}[-3.50000 + 2(-2.70000) + 2(-2.86000) + -2.15600] = 1.44080$.
>
> **Answer:** $y_1 = 1.44080$

### NM1P6

For the IVP $y' = y - 1.0t^2 + 1.0$, $y(0) = 0.50$ with step size $h = 0.1$, an RK4 startup step gives $y_1 = 0.657414$ at $t_1 = 0.1$. Run one PECE step of the 2nd-order Adams-Bashforth-Moulton (AB2-AM2) pair to approximate $y(0.2)$.

> [!question]- Part 1. Find the AB2 predicted value $y_2^*$.
> **Hint**
>
> Compute $f_0 = f(0, y_0)$ and $f_1 = f(t_1, y_1)$, then $y_2^* = y_1 + \frac{h}{2}(3f_1 - f_0)$.
>
> **Work**
>
> $f_0 = 1.500000$, $f_1 = 1.647414$, so $y_2^* = 0.657414 + \frac{ 0.1 }{2}[3(1.647414) - 1.500000] = 0.82953$.
>
> **Answer:** $y_2^* = 0.82953$

> [!question]- Part 2. Evaluate $f_2^* = f(t_2, y_2^*)$ and find the AM2 corrected value $y_2$.
> **Hint**
>
> Use the trapezoidal corrector $y_2 = y_1 + \frac{h}{2}(f_2^* + f_1)$.
>
> **Work**
>
> $f_2^* = 0.829526 - 1.0(0.2)^2 + 1.0 = 1.789526$, so $y_2 = 0.657414 + \frac{ 0.1 }{2}(1.789526 + 1.647414) = 0.82926$.
>
> **Answer:** $y_2 = 0.82926$

### NM1P7

Rewrite the 2nd-order IVP $y'' + 2y' + 2y = -4$ with $y(0) = 0.5$ and $y'(0) = 2.0$ as a first-order system ($y_1 = y$, $y_2 = y'$), and take one step of vector RK4 with $h = 0.2$.

> [!question]- Part 1. Find the vector RK4 estimate of $y(0.2)$.
> **Hint**
>
> Compute both components of each stage $\mathbf{K}_j = [y_2,\; c - ay_2 - by_1]^T$ before advancing to $\mathbf{K}_{j+1}$.
>
> **Work**
>
> $\mathbf{K}_1 = [2.0000, -9.0000]^T$, $\mathbf{K}_2 = [1.1000, -7.6000]^T$, $\mathbf{K}_3 = [1.2400, -7.7000]^T$, $\mathbf{K}_4 = [0.4600, -6.4160]^T$. Thus $y(0.2) \approx 0.5 + \frac{ 0.2 }{6}[2.0000 + 2(1.1000) + 2(1.2400) + 0.4600] = 0.73800$.
>
> **Answer:** $y(h) = 0.73800$

> [!question]- Part 2. Find the vector RK4 estimate of $y'(0.2)$.
> **Hint**
>
> Combine the second components of $\mathbf{K}_1$ through $\mathbf{K}_4$ with weights $\frac{h}{6}(1, 2, 2, 1)$.
>
> **Work**
>
> $y'(0.2) \approx 2.0 + \frac{ 0.2 }{6}[-9.0000 + 2(-7.6000) + 2(-7.7000) + -6.4160] = 0.46613$.
>
> **Answer:** $y'(h) = 0.46613$

### NM1P8

A heavily damped mechanical system obeys $y'' + 262y' + 520y = 0$, whose characteristic roots are $\lambda_1 = -260$ and $\lambda_2 = -2$.

> [!question]- Part 1. Find the stiffness ratio $S$ and the critical step size $h_{\text{crit}}$ for Forward Euler.
> **Hint**
>
> $S = |\lambda_{\max}|/|\lambda_{\min}|$, and Forward Euler requires $h < 2/|\lambda_{\max}|$.
>
> **Work**
>
> $S = \frac{ 260 }{ 2 } = 130.0$; $h_{\text{crit, Euler}} = \frac{2}{ 260 } = 0.00769$.
>
> **Answer:** $S = 130.0$; $h_crit (Euler) = 0.007692$

> [!question]- Part 2. Find the critical step size $h_{\text{crit}}$ for classical RK4 and the Backward Euler amplification factor $R_{\text{BE}}(h\lambda_1)$ at $h = 0.50$.
> **Hint**
>
> RK4 requires $h < 2.7853/|\lambda_{\max}|$; Backward Euler has $R(z) = 1/(1 - h\lambda_1)$.
>
> **Work**
>
> $h_{\text{crit, RK4}} = \frac{2.7853}{ 260 } = 0.01071$; $R_{\text{BE}} = \frac{1}{1 - (0.50)(-260)} = 0.00763 < 1$.
>
> **Answer:** $h_crit (RK4) = 0.01071$; $R_BE = 0.007634$


## Terms

> [!question]- NM1T1. Uniform mesh (uniform partition) and step size $h$
> Division of $[t_0, t_0 + T]$ into $N$ equal subintervals of length $h = T/N = (t_N - t_0)/N$, with grid points $t_n = t_0 + nh$.

> [!question]- NM1T2. Exact solution value $y(t_n)$ vs. numerical value $y_n$
> $y(t_n)$ is the true analytical solution evaluated at $t_n$, while $y_n$ is the computed numerical approximation. They are guaranteed equal only at the initial condition $y_0 = y(t_0)$.

> [!question]- NM1T3. Increment function $\phi(t_n, y_n; h)$
> The effective average slope across $[t_n, t_{n+1}]$ in a general explicit one-step method $y_{n+1} = y_n + h\,\phi(t_n, y_n; h)$.

> [!question]- NM1T4. Local truncation error (LTE)
> The single-step error $T_{n+1} = y(t_{n+1}) - [y(t_n) + h\,\phi(t_n, y(t_n); h)]$ made when starting exactly on the true curve at $(t_n, y(t_n))$. A $p$-th order method has $\text{LTE} = O(h^{p+1})$.

> [!question]- NM1T5. Global truncation error (GTE)
> The total accumulated error $E_n = y(t_n) - y_n$ at $t_n$ after marching $n$ steps from $(t_0, y_0)$. A $p$-th order method has $\text{GTE} = O(h^p)$.

> [!question]- NM1T6. Explicit vs. implicit numerical method
> An explicit method computes $y_{n+1}$ directly from already-known values; an implicit method places $y_{n+1}$ inside $f(t_{n+1}, y_{n+1})$, requiring algebraic or Newton-Raphson solving at every step.

> [!question]- NM1T7. One-step vs. linear multistep method
> One-step methods (Euler, Heun, Midpoint, Taylor, RK4) need only $(t_n, y_n)$ and are self-starting. Multistep methods (Adams-Bashforth-Moulton) reuse past slopes $f_{n-1}, f_{n-2}, \dots$ and require a one-step startup.

> [!question]- NM1T8. PECE (Predict-Evaluate-Correct-Evaluate) cycle
> A multistep marching loop that predicts $y_{n+1}^*$ explicitly (P), evaluates $f_{n+1}^*$ (E), corrects $y_{n+1}$ implicitly (C), and evaluates $f_{n+1}$ for storage (E), costing 2 function evaluations per step.

> [!question]- NM1T9. Absolute stability and A-stability
> On the Dahlquist test equation $y' = \lambda y$ ($\operatorname{Re}(\lambda) < 0$), a method is absolutely stable at $z = h\lambda$ if its stability function satisfies $|R(z)| < 1$. It is A-stable if $|R(z)| < 1$ across the entire left half-plane $\operatorname{Re}(z) < 0$.

> [!question]- NM1T10. Stiff ODE and stiffness ratio $S$
> An ODE system with widely separated decay timescales, measured by $S = |\operatorname{Re}(\lambda_{\max})|/|\operatorname{Re}(\lambda_{\min})| \gg 10$, where fast-decaying modes restrict explicit step size long after vanishing.


## Theory check

> [!question]- NM1C1. How does concavity ($y''$) tell you whether Forward Euler underestimates or overestimates the exact solution?
> Because Forward Euler follows the tangent line at each step, a concave-up curve ($y'' > 0$) curves above its tangents so Euler underestimates $y(t)$, while a concave-down curve ($y'' < 0$) curves below its tangents so Euler overestimates $y(t)$.

> [!question]- NM1C2. Why do Heun's method and Modified Euler's method give identical values on any linear ODE $y' = at + by + c$, yet differ on nonlinear ODEs?
> On a linear ODE, all 2nd-order Runge-Kutta methods simplify to the exact same quadratic polynomial update in $h$. On nonlinear ODEs (like $y' = y^2$), their $O(h^3)$ local error terms have different coefficients.

> [!question]- NM1C3. When $y' = f(t)$ depends only on $t$, what quadrature rules do Euler, Heun, Modified Euler, and RK4 reduce to?
> Euler becomes the left Riemann sum, Heun becomes the trapezoidal rule, Modified Euler becomes the midpoint rule, and classical RK4 becomes Simpson's $1/3$ rule.

> [!question]- NM1C4. Why does shrinking $h$ indefinitely not drive total numerical error to zero on a computer or calculator?
> Total error combines truncation error ($\propto h^p$, which shrinks as $h \to 0$) and accumulated round-off error ($\propto \epsilon_{\text{mach}}/h$, which grows with step count $N = T/h$). Below an optimal $h$, round-off dominates and total error rises.

> [!question]- NM1C5. Why does a $p$-th order one-step method lose one power of $h$ between local truncation error and global truncation error?
> Marching across a fixed interval $[t_0, t_0 + T]$ requires $N = T/h$ steps, each injecting a local error of size $O(h^{p+1})$. Accumulating $O(1/h)$ such errors under Lipschitz continuity yields a global error of $O(h^p)$.

> [!question]- NM1C6. Why can AB4-AM4 not start from $(t_0, y_0)$ alone, and why should you start it with RK4 instead of Euler?
> AB4 needs four consecutive slopes $(f_0, f_1, f_2, f_3)$, so three startup steps are required first. Starting with 1st-order Euler would inject $O(h)$ error into $y_1, y_2, y_3$ that pollutes the entire 4th-order run, so matching-order RK4 is used.

> [!question]- NM1C7. In vector RK4 for a coupled system, why must all components of $\mathbf{K}_j$ be computed before starting $\mathbf{K}_{j+1}$?
> Each stage evaluates $\mathbf{f}$ at the same intermediate time and state vector $\mathbf{y}_n + \alpha h\mathbf{K}_{j-1}$. Advancing $y_1$ early mixes two different time levels and breaks the coupled Taylor matching of the system.

> [!question]- NM1C8. Why do stiff ODEs cripple explicit solvers like RK4, and what is the trade-off of switching to Backward Euler?
> An explicit solver's stability ceiling $h < C/|\lambda_{\max}|$ is locked to the fastest decay mode even after that transient dies out. Backward Euler is A-stable (stable for any $h > 0$ when $\operatorname{Re}(\lambda) < 0$), at the cost of solving an algebraic or Newton-Raphson equation for $y_{n+1}$ at each step.
