---
type: drill-set
generated: drill_to_md
drill: amath-numerical-methods-for-roots-linear
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature"
companion: "[[Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature - Reviewer]]"
tags:
  - drill
---
# Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature - Reviewer]].

## Formulas from memory

> [!question]- NM1F1. Approximate percent relative error $\varepsilon_a$ and Scarborough stopping criterion $\varepsilon_s$ for $n$ significant figures
> $$\varepsilon_a = \left|\frac{x_{k+1} - x_k}{x_{k+1}}\right| \times 100\%, \qquad \varepsilon_s = (0.5 \times 10^{2 - n})\%$$ Stop when $\varepsilon_a < \varepsilon_s$ (for $n = 3$, $\varepsilon_s = 0.05\%$; for $n = 4$, $\varepsilon_s = 0.005\%$).

> [!question]- NM1F2. Matrix infinity norm $\|A\|_\infty$ and matrix condition number $\kappa(A)$ with relative perturbation bound
> $$\|A\|_\infty = \max_{1 \le i \le n} \sum_{j=1}^{n} |a_{ij}|, \qquad \kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$$ Relative solution error obeys $\frac{\|\Delta\mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(A)\frac{\|\Delta\mathbf{b}\|}{\|\mathbf{b}\|}$.

> [!question]- NM1F3. Minimum number of Bisection iterations $n$ to guarantee bracket width at most $\varepsilon$ starting from $[a, b]$
> $$n \ge \left\lceil \log_2\!\left(\frac{b - a}{\varepsilon}\right) \right\rceil = \left\lceil \frac{\ln[(b - a)/\varepsilon]}{\ln 2} \right\rceil$$

> [!question]- NM1F4. False Position (Regula Falsi) and Secant method update formulas
> False Position: $$c = b - \frac{f(b)(b - a)}{f(b) - f(a)}$$ (keeps the sign-changing subinterval). Secant: $$x_{k+1} = x_k - \frac{f(x_k)(x_k - x_{k-1})}{f(x_k) - f(x_{k-1})}$$ (drops $x_{k-1}$ without checking signs; superlinear order $p \approx 1.618$).

> [!question]- NM1F5. 1D Newton-Raphson update rule and modified Newton-Raphson for a root of known multiplicity $m$ (or unknown $m$)
> Standard Newton: $$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$ Known multiplicity $m$: $$x_{k+1} = x_k - m\frac{f(x_k)}{f'(x_k)}$$ Unknown multiplicity: $$x_{k+1} = x_k - \frac{f(x_k)f'(x_k)}{[f'(x_k)]^2 - f(x_k)f''(x_k)}$$

> [!question]- NM1F6. Multivariable Newton-Raphson system update using the Jacobian matrix $J(\mathbf{x}_k)$
> $$J(\mathbf{x}_k)\,\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k), \qquad \mathbf{x}_{k+1} = \mathbf{x}_k + \Delta\mathbf{x}_k$$ where $J_{ij} = \partial F_i / \partial x_j$. Solve the linear system for $\Delta\mathbf{x}_k$ directly instead of computing $J^{-1}$.

> [!question]- NM1F7. Gauss-Seidel and Successive Over-Relaxation (SOR) component update formulas for $A\mathbf{x} = \mathbf{b}$
> Gauss-Seidel: $$x_{i,\text{GS}}^{(k+1)} = \frac{1}{a_{ii}}\left(b_i - \sum_{j < i} a_{ij}x_j^{(k+1)} - \sum_{j > i} a_{ij}x_j^{(k)}\right)$$ SOR: $$x_i^{(k+1)} = (1 - \omega)x_i^{(k)} + \omega x_{i,\text{GS}}^{(k+1)}$$

> [!question]- NM1F8. Rayleigh quotient $R(\mathbf{v}_k)$ for a symmetric matrix $A$ in the Power Method
> $$R(\mathbf{v}_k) = \frac{\mathbf{v}_k^T A \mathbf{v}_k}{\mathbf{v}_k^T \mathbf{v}_k}$$ For symmetric matrices ($A = A^T$), the Rayleigh quotient squares the convergence rate of the eigenvalue estimate.

> [!question]- NM1F9. Lagrange interpolating polynomial $P_n(x)$, its basis polynomials $L_i(x)$, and the polynomial interpolation error $R_n(x)$
> $$P_n(x) = \sum_{i=0}^{n} y_i L_i(x), \qquad L_i(x) = \prod_{\substack{j=0 \\ j \neq i}}^{n} \frac{x - x_j}{x_i - x_j}$$ with $\sum L_i(x) = 1$, and error $$R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n}(x - x_i)$$

> [!question]- NM1F10. Linear least-squares normal equations for $\hat{y} = a_0 + a_1 x$ and coefficient of determination $R^2$
> $$a_1 = \frac{n\sum x_i y_i - (\sum x_i)(\sum y_i)}{n\sum x_i^2 - (\sum x_i)^2}, \qquad a_0 = \bar{y} - a_1\bar{x}, \qquad R^2 = 1 - \frac{S_r}{S_t} = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$$

> [!question]- NM1F11. Central $O(h^2)$ first and second finite-difference formulas and $O(h^2) \to O(h^4)$ Richardson extrapolation
> $$f'(x_0) \approx \frac{f(x_0+h) - f(x_0-h)}{2h}, \qquad f''(x_0) \approx \frac{f(x_0+h) - 2f(x_0) + f(x_0-h)}{h^2}$$ Richardson extrapolation: $$D_{\text{Rich}} = \frac{4D(h/2) - D(h)}{3} = f'(x_0) + O(h^4)$$

> [!question]- NM1F12. Composite Trapezoidal, Composite Simpson's 1/3, Romberg recursion $R_{k,j}$, and Gauss-Legendre mapping on $[a, b]$
> $$I_T = \frac{h}{2}\left(y_0 + 2\sum_{i=1}^{n-1} y_i + y_n\right), \qquad I_{S1/3} = \frac{h}{3}\left(y_0 + 4\sum_{\text{odd}} y_i + 2\sum_{\text{even}} y_i + y_n\right)$$ Romberg: $$R_{k,j} = \frac{4^{j-1}R_{k,j-1} - R_{k-1,j-1}}{4^{j-1} - 1}$$ Gauss-Legendre: $$\int_a^b f(x)\,dx \approx \frac{b-a}{2}\sum_{i=1}^{n} w_i f\!\left(\frac{b-a}{2}t_i + \frac{a+b}{2}\right)$$


## Problems with fresh numbers

### NM1P1

Consider the nearly singular linear system $A\mathbf{x} = \mathbf{b}$ with $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.007 \end{bmatrix}$ and $\mathbf{b} = [4,\; 4.014]^T$, whose exact solution is $\mathbf{x} = [2,\; 2]^T$. Suppose the second entry of $\mathbf{b}$ is perturbed to $4.016$ (so $\Delta b_2 = 0.002$).

> [!question]- Part 1. Compute the infinity-norm condition number $\kappa_\infty(A) = \|A\|_\infty \|A^{-1}\|_\infty$.
> **Hint**
>
> $\det(A) = d$, $\|A\|_\infty = 2 + d$, and $\|A^{-1}\|_\infty = (2 + d)/d$.
>
> **Work**
>
> $\|A\|_\infty = 1 + 1.007 = 2.007$, $\|A^{-1}\|_\infty = 2.007/0.007 = 286.71$, so $\kappa_\infty(A) = (2.007)(286.71) = 575.4$.
>
> **Answer:** $kappa_inf = 575.4$

> [!question]- Part 2. Find the perturbed component $x_1'$ and the relative solution error $\|\Delta\mathbf{x}\|_\infty / \|\mathbf{x}\|_\infty$ in percent.
> **Hint**
>
> Subtract row 1 from row 2: $0.007 x_2' = 0.007(2) + 0.002$, then $x_1' = 4 - x_2'$.
>
> **Work**
>
> $\Delta x_2 = 0.002/0.007 = 0.2857$, giving $x_2' = 2.2857$ and $x_1' = 2 - 0.2857 = 1.7143$. Relative error $= (0.2857/2) \times 100\% = 14.29\%$.
>
> **Answer:** $x1' = 1.714$; $rel_err = 14.29$ %

### NM1P2

Turbulent pipe flow has relative roughness $\varepsilon/D = 0.0040$ and Reynolds number $\text{Re} = 150,000$. Using $x = 1/\sqrt{f}$, the Colebrook-White equation is $g(x) = x + 2\log_{10}(A + Bx) = 0$ with $A = (\varepsilon/D)/3.7$ and $B = 2.51/\text{Re}$.

> [!question]- Part 1. Find the minimum integer number of Bisection iterations needed to reduce an initial bracket of width $3.0$ to at most $\varepsilon = 0.00200$.
> **Hint**
>
> $n = \lceil \ln((b-a)/\varepsilon)/\ln 2 \rceil$.
>
> **Work**
>
> $n = \lceil \ln(3.0/0.00200)/\ln 2 \rceil = \lceil 10.551 \rceil = 11$.
>
> **Answer:** $n = 11.00$ iterations

> [!question]- Part 2. Perform 1 Newton-Raphson iteration from $x_0 = 6.0$ to find $x_1$ and the resulting Darcy friction factor $f_1 = 1/x_1^2$.
> **Hint**
>
> $g'(x) = 1 + \frac{2}{\ln 10}\frac{B}{A + Bx}$ and $x_1 = x_0 - g(x_0)/g'(x_0)$.
>
> **Work**
>
> $g(6.0) = 0.14485$, $g'(6.0) = 1.01230$, so $x_1 = 6.0 - (0.14485)/(1.01230) = 5.85691$ and $f_1 = 1/(5.85691)^2 = 0.02915$.
>
> **Answer:** $x1 = 5.8569$; $f1 = 0.02915$

### NM1P3

Find the first-quadrant intersection of the circle $x^2 + y^2 = 18$ and the parabola $y = x^2 - 1$ using multivariable Newton-Raphson with $F_1(x,y) = x^2 + y^2 - 18 = 0$ and $F_2(x,y) = x^2 - y - 1 = 0$, starting from $(x_0, y_0) = (2.5,\; 2.5)$.

> [!question]- Part 1. Compute the updated coordinates $x_1$ and $y_1$ after 1 iteration of multivariable Newton-Raphson.
> **Hint**
>
> Form $J = \begin{bmatrix} 2x_0 & 2y_0 \\ 2x_0 & -1 \end{bmatrix}$ and solve $J\,\Delta\mathbf{x}_0 = -\mathbf{F}(x_0, y_0)$.
>
> **Work**
>
> $F_1 = -5.500$, $F_2 = 2.750$. Subtracting row 2 from row 1 gives $(2(2.5) + 1)\Delta y = F_2 - F_1 \implies \Delta y = 1.3750$. Row 2 gives $\Delta x = (\Delta y - F_2)/(2(2.5)) = -0.2750$. Thus $x_1 = 2.2250$ and $y_1 = 3.8750$.
>
> **Answer:** $x1 = 2.2250$; $y1 = 3.8750$

### NM1P4

Three interior nodes along a 1D heated rod satisfy the steady-state tridiagonal balance $A\mathbf{T} = \mathbf{b}$ with $A = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ and $\mathbf{b} = [80,\; 20,\; 230]^T$ ($^\circ\text{C}$). Its Doolittle LU factors are $L = \begin{bmatrix} 1 & 0 & 0 \\ -1/2 & 1 & 0 \\ 0 & -2/3 & 1 \end{bmatrix}$ and $U = \begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & 0 & 4/3 \end{bmatrix}$.

> [!question]- Part 1. Solve $L\mathbf{y} = \mathbf{b}$ by forward substitution to find $y_3$.
> **Hint**
>
> $y_1 = b_1$, $y_2 = b_2 + 0.5y_1$, and $y_3 = b_3 + (2/3)y_2$.
>
> **Work**
>
> $y_1 = 80.0$, $y_2 = 20 + 0.5(80.0) = 60.00$, $y_3 = 230 + \frac{2}{3}(60.00) = 270.000$.
>
> **Answer:** $y3 = 270.00$ deg C

> [!question]- Part 2. Solve $U\mathbf{T} = \mathbf{y}$ by back substitution to find $T_1$, $T_2$, and $T_3$ in $^\circ\text{C}$.
> **Hint**
>
> $T_3 = y_3 / (4/3)$, $T_2 = (y_2 + T_3) / (3/2)$, and $T_1 = (y_1 + T_2) / 2$.
>
> **Work**
>
> $T_3 = 0.75(270.000) = 202.50\,^\circ\text{C}$, $T_2 = (60.00 + 202.50)/1.5 = 175.00\,^\circ\text{C}$, $T_1 = (80 + 175.00)/2 = 127.50\,^\circ\text{C}$.
>
> **Answer:** $T1 = 127.50$ deg C; $T2 = 175.00$ deg C; $T3 = 202.50$ deg C

### NM1P5

Consider the strictly diagonally dominant linear system $6x_1 - x_2 = 17$, $-x_1 + 6x_2 - x_3 = 16$, and $-x_2 + 6x_3 = 6$, starting from $\mathbf{x}^{(0)} = [0,\; 0,\; 0]^T$.

> [!question]- Part 1. Run 2 iterations of Gauss-Seidel to find $x_2^{(2)}$ and $x_3^{(2)}$.
> **Hint**
>
> Substitute each new value immediately: $x_1 = (17 + x_2)/6$, $x_2 = (16 + x_1 + x_3)/6$, $x_3 = (6 + x_2)/6$.
>
> **Work**
>
> At $k=1$: $x_1^{(1)} = 2.8333$, $x_2^{(1)} = 3.1389$, $x_3^{(1)} = 1.5231$. At $k=2$: $x_1^{(2)} = 3.3565$, $x_2^{(2)} = (16 + 3.3565 + 1.5231)/6 = 3.4799$, $x_3^{(2)} = (6 + 3.4799)/6 = 1.5800$.
>
> **Answer:** $x2^(2) = 3.4799$; $x3^(2) = 1.5800$

> [!question]- Part 2. Run 1 iteration of SOR with relaxation factor $\omega = 1.10$ from $\mathbf{x}^{(0)} = [0,\; 0,\; 0]^T$ to find $x_2^{(1)}$ and $x_3^{(1)}$.
> **Hint**
>
> From zero initial values, $x_i^{(1)} = \omega\,x_{i,\text{GS}}^{(1)}$, using the already relaxed values for earlier components.
>
> **Work**
>
> $x_1^{(1)} = 1.10(17/6) = 3.1167$, $x_2^{(1)} = 1.10[(16 + 3.1167)/6] = 3.5047$, $x_3^{(1)} = 1.10[(6 + 3.5047)/6] = 1.7425$.
>
> **Answer:** $x2_SOR^(1) = 3.5047$; $x3_SOR^(1) = 1.7425$

### NM1P6

Liquid dynamic viscosity $\mu$ (in $\text{mPa}\cdot\text{s}$) is tabulated at three temperatures: $(20\,^\circ\text{C},\; 1.280)$, $(30\,^\circ\text{C},\; 0.830)$, and $(40\,^\circ\text{C},\; 0.440)$. Estimate $\mu(24.5\,^\circ\text{C})$ using a quadratic Lagrange interpolating polynomial.

> [!question]- Part 1. Compute the Lagrange basis weights $L_0(24.5)$ and $L_1(24.5)$.
> **Hint**
>
> $L_0(T) = \frac{(T - T_1)(T - T_2)}{(T_0 - T_1)(T_0 - T_2)}$ and $L_1(T) = \frac{(T - T_0)(T - T_2)}{(T_1 - T_0)(T_1 - T_2)}$.
>
> **Work**
>
> $L_0(24.5) = 0.4263$, $L_1(24.5) = 0.6975$, and $L_2(24.5) = -0.1237$ (check: $L_0 + L_1 + L_2 = 1$).
>
> **Answer:** $L0 = 0.4263$; $L1 = 0.6975$

> [!question]- Part 2. Evaluate the quadratic Lagrange estimate $P_2(24.5)$ in $\text{mPa}\cdot\text{s}$.
> **Hint**
>
> $P_2(T) = L_0 y_0 + L_1 y_1 + L_2 y_2$.
>
> **Work**
>
> $P_2(24.5) = (0.4263)(1.280) + (0.6975)(0.830) + (-0.1237)(0.440) = 1.0701\text{ mPa}\cdot\text{s}$.
>
> **Answer:** $mu = 1.0701$ mPa*s

### NM1P7

A cam follower displacement $s(t) = 17\sin(1.0t)$ (mm, with $t$ in s and angle in radians) is sampled around $t_0 = 1.2\text{ s}$ with step $h = 0.2\text{ s}$: $s(0.8) = 12.195054$, $s(1.0) = 14.305007$, $s(1.2) = 15.844664$, $s(1.4) = 16.752645$, and $s(1.6) = 16.992751\text{ mm}$.

> [!question]- Part 1. Compute the central-difference velocity $D_{\text{cen}}(0.2)$ and the $O(h^4)$ Richardson-extrapolated velocity $D_{\text{Rich}}$ at $t_0 = 1.2\text{ s}$ (combining step $0.4\text{ s}$ and $0.2\text{ s}$).
> **Hint**
>
> $D_{\text{cen}}(h) = [s(t_0+h) - s(t_0-h)]/(2h)$ and $D_{\text{Rich}} = [4D_{\text{cen}}(h) - D_{\text{cen}}(2h)]/3$.
>
> **Work**
>
> $D_{\text{cen}}(0.4) = (16.992751 - 12.195054)/(2 \times 0.4) = 5.99712\text{ mm/s}$, $D_{\text{cen}}(0.2) = (16.752645 - 14.305007)/(2 \times 0.2) = 6.11910\text{ mm/s}$, and $D_{\text{Rich}} = [4(6.11910) - 5.99712]/3 = 6.15975\text{ mm/s}$.
>
> **Answer:** $D_cen(h) = 6.1191$ mm/s; $D_Rich = 6.1598$ mm/s

> [!question]- Part 2. Estimate the acceleration $a(1.2) = s''(1.2)$ in $\text{mm/s}^2$ using the central second difference with $h = 0.2\text{ s}$.
> **Hint**
>
> $s''(t_0) \approx [s(t_0+h) - 2s(t_0) + s(t_0-h)]/h^2$.
>
> **Work**
>
> $a(1.2) = [16.752645 - 2(15.844664) + 14.305007]/(0.2)^2 = -15.7919\text{ mm/s}^2$.
>
> **Answer:** $a = -15.792$ mm/s^2

### NM1P8

An ideal gas expands isothermally from $V_1 = 1.2\text{ m}^3$ to $V_2 = 3.6\text{ m}^3$ along $p(V) = 260/V$ (kPa), so the boundary work is $W = \int_{1.2}^{3.6} \frac{260}{V}\,dV$ (kJ).

> [!question]- Part 1. Compute the Composite Simpson's 1/3 estimate ($R_{3,2}$, $n = 4$ panels) and the Romberg $O(h^6)$ estimate $R_{3,3}$ in kJ.
> **Hint**
>
> Build Trapezoidal values $R_{1,1}$ ($n=1$), $R_{2,1}$ ($n=2$), and $R_{3,1}$ ($n=4$), then apply $R_{k,2} = (4R_{k,1} - R_{k-1,1})/3$ and $R_{3,3} = (16R_{3,2} - R_{2,2})/15$.
>
> **Work**
>
> $R_{1,1} = 346.667$, $R_{2,1} = 303.333$, $R_{3,1} = 290.333\text{ kJ}$. Column 2: $R_{2,2} = 288.889$, $R_{3,2} = 286.000\text{ kJ}$. Column 3: $R_{3,3} = [16(286.000) - 288.889]/15 = 285.807\text{ kJ}$.
>
> **Answer:** $R3,2 (Simpson 1/3) = 286.00$ kJ; $R3,3 (Romberg) = 285.81$ kJ

> [!question]- Part 2. Evaluate the same integral using 2-point Gauss-Legendre quadrature ($t_i = \pm 1/\sqrt{3}$, $w_i = 1$) in kJ.
> **Hint**
>
> Map $V(t) = \frac{V_2 - V_1}{2}t + \frac{V_1 + V_2}{2}$ and multiply the sum by $\frac{V_2 - V_1}{2}$.
>
> **Work**
>
> Midpoint $= 2.40$, half-width $= 1.20$. Sample nodes $V_1^* = 1.7072$, $V_2^* = 3.0928\text{ m}^3$. $W_{\text{GL2}} = (1.20)[260/1.7072 + 260/3.0928] = 283.636\text{ kJ}$.
>
> **Answer:** $W_GL2 = 283.64$ kJ


## Terms

> [!question]- NM1T1. Machine epsilon ($\varepsilon_{\text{mach}}$)
> The smallest positive floating-point number such that $1 + \varepsilon_{\text{mach}} > 1$. In IEEE 754 double precision (64-bit), $\varepsilon_{\text{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$ (15 to 17 decimal digits); in single precision (32-bit), $2^{-23} \approx 1.19 \times 10^{-7}$.

> [!question]- NM1T2. Catastrophic cancellation
> Severe loss of significant digits when two nearly equal floating-point numbers are subtracted, leaving behind noisy trailing rounding digits as the entire result (for example, $-b - \sqrt{b^2 - 4ac}$ when $b^2 \gg 4ac$, cured by rationalizing the numerator).

> [!question]- NM1T3. Problem conditioning vs. algorithm stability
> Conditioning is an intrinsic property of the mathematical problem (how sensitive the exact output is to small input perturbations, measured by $\kappa$). Stability is a property of the numerical method (whether the algorithm amplifies round-off errors unnecessarily).

> [!question]- NM1T4. One-sided stagnation and the Illinois modification
> In False Position on strongly curved functions, one bracket endpoint stays fixed while the other creeps slowly toward the root. The Illinois modification halves the stored function value of any endpoint that repeats twice in a row to restore fast convergence.

> [!question]- NM1T5. Partial pivoting
> Before eliminating column $k$ in Gaussian elimination, swapping row $k$ with the row at or below the diagonal holding the largest $|a_{ik}|$. This avoids zero or tiny pivots and keeps every elimination multiplier bounded by $|m_{ik}| \le 1$.

> [!question]- NM1T6. Strict diagonal dominance
> A matrix property where $|a_{ii}| > \sum_{j \neq i} |a_{ij}|$ holds for every row $i$. It is a fast sufficient condition guaranteeing that both Jacobi and Gauss-Seidel converge from any starting guess.

> [!question]- NM1T7. Spectral radius $\rho(T)$
> The largest eigenvalue magnitude $\rho(T) = \max_i |\lambda_i(T)|$ of an iteration matrix $T$. A stationary linear solver $\mathbf{x}^{(k+1)} = T\mathbf{x}^{(k)} + \mathbf{c}$ converges for every initial guess if and only if $\rho(T) < 1$.

> [!question]- NM1T8. Runge's phenomenon
> Violent boundary oscillations that grow instead of shrinking when a high-degree single interpolating polynomial is fitted to equally spaced nodes (such as $1/(1 + 25x^2)$ on $[-1, 1]$). Cured by Chebyshev nodes or piecewise cubic splines.

> [!question]- NM1T9. Natural cubic spline vs. clamped cubic spline
> Both join adjacent data points with piecewise cubics that are $C^0$, $C^1$, and $C^2$ continuous at every interior knot (minimum bending energy). A natural spline sets $S''(x_0) = S''(x_n) = 0$ (zero end bending moment), whereas a clamped spline prescribes the end slopes $S'(x_0)$ and $S'(x_n)$.

> [!question]- NM1T10. Gauss-Legendre quadrature
> An open quadrature rule that chooses both the $n$ interior nodes $t_i \in (-1, 1)$ (roots of the $n$-th Legendre polynomial $P_n$) and the $n$ weights $w_i$ ($\sum w_i = 2$) to integrate every polynomial up to degree $2n - 1$ exactly.


## Theory check

> [!question]- NM1C1. Why does finite-difference total error follow a U-shaped curve as $h \to 0$, and what are the optimal step sizes for forward and central differences in double precision?
> Shrinking $h$ cuts truncation error ($O(h)$ or $O(h^2)$) but triggers catastrophic cancellation in $f(x+h) - f(x)$ and magnifies round-off by $1/h$. Total error minimizes near $h_{\text{opt}} \approx \sqrt{\varepsilon_{\text{mach}}} \approx 1.5 \times 10^{-8}$ (forward) and $h_{\text{opt}} \approx \varepsilon_{\text{mach}}^{1/3} \approx 6 \times 10^{-6}$ (central).

> [!question]- NM1C2. Why does satisfying $\varepsilon_a < \varepsilon_s$ NOT guarantee that the true error $\varepsilon_t$ is below $\varepsilon_s$?
> Because $\varepsilon_a$ only measures the step change between consecutive iterates, not the true distance to the root. Slowly converging iterations (such as standard Newton on a multiple root or Gauss-Seidel with $\rho \approx 0.99$) take tiny steps even when still far from the true answer.

> [!question]- NM1C3. Why does Newton-Raphson converge quadratically ($p = 2$) at a simple root, and what happens at a root of multiplicity $m \ge 2$?
> For $g(x) = x - f(x)/f'(x)$, $g'(x) = f(x)f''(x)/[f'(x)]^2$ vanishes at a simple root ($f(r) = 0, f'(r) \neq 0$), killing the linear error term so $e_{k+1} \approx \frac{f''(r)}{2f'(r)}e_k^2$. At multiplicity $m \ge 2$, $g'(r) = (m-1)/m \neq 0$, degrading convergence to slow linear unless Modified Newton is used.

> [!question]- NM1C4. When should you use LU decomposition, Cholesky factorization, or the Thomas algorithm, and how do their flop counts compare?
> Use LU ($\approx \frac{2}{3}n^3$ flops) when solving the same matrix $A$ for multiple right-hand sides $\mathbf{b}$ (each reuse costs only $O(n^2)$). Use Cholesky ($\approx \frac{1}{3}n^3$ flops, no pivoting) for symmetric positive definite matrices. Use the Thomas algorithm ($O(n)$, about $8n$ flops) for tridiagonal systems.

> [!question]- NM1C5. How do Jacobi, Gauss-Seidel, and SOR differ, and what ranges of $\omega$ give over-relaxation, under-relaxation, or divergence?
> Jacobi uses only previous-iteration values $\mathbf{x}^{(k)}$; Gauss-Seidel plugs in newly updated components immediately; SOR blends old and Gauss-Seidel values via $\omega$. Over-relaxation ($1 < \omega < 2$) accelerates smooth elliptic systems, under-relaxation ($0 < \omega < 1$) damps oscillations, and $\omega \le 0$ or $\omega \ge 2$ diverges.

> [!question]- NM1C6. In vibration analysis ($K\mathbf{u} = \omega^2 M\mathbf{u}$), how do you find the smallest eigenvalue (fundamental natural frequency) without explicitly inverting the matrix?
> Use the Inverse Power Method (with shift $\mu = 0$ for the smallest-magnitude eigenvalue, or shift $\mu$ for the eigenvalue closest to $\mu$): factor $(A - \mu I) = LU$ once and solve $(A - \mu I)\mathbf{w}_k = \mathbf{v}_{k-1}$ by triangular substitution at each step.

> [!question]- NM1C7. When should you choose interpolation over least-squares regression, and how do you linearize exponential, power-law, and saturation-growth models?
> Interpolate high-precision tabulated data (such as steam or viscosity tables); use least-squares regression for noisy lab measurements. Linearize $y = \alpha e^{\beta x}$ as $\ln y$ vs. $x$, $y = \alpha x^\beta$ as $\ln y$ vs. $\ln x$, and $y = \frac{\alpha x}{\beta + x}$ as $1/y$ vs. $1/x$.

> [!question]- NM1C8. Why does Composite Simpson's 1/3 require even $n$ (odd number of points), what do you do if uniform $n \ge 5$ is odd, and how does Romberg integration relate to Simpson's 1/3?
> Simpson's 1/3 fits a quadratic across every pair of panels, so $n$ must be even (and it integrates cubics exactly). If $n \ge 5$ is odd, apply Simpson's 1/3 to the first $n - 3$ panels and Simpson's 3/8 to the last 3 panels to keep $O(h^4)$ accuracy. In Romberg integration, column 2 ($R_{k,2} = (4R_{k,1} - R_{k-1,1})/3$) is algebraically identical to Composite Simpson's 1/3.
