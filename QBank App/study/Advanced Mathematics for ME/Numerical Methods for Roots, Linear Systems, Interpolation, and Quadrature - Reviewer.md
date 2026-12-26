---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Fourier analysis, PDEs & numerical methods"
drill: amath-numerical-methods-for-roots-linear
board-subject: MESL
tags:
  - advanced-mathematics-for-me
  - numerical-methods
  - reviewer
  - mesl
---

# Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish truncation error, round-off error, catastrophic cancellation, and matrix conditioning.
> - Find minimum Bisection iterations for a target tolerance and perform Newton-Raphson, Secant, or multivariable Newton steps.
> - Test strict diagonal dominance, run Gauss-Seidel/SOR sweeps, and estimate dominant eigenvalues with the Power Method and Rayleigh quotient.
> - Interpolate tabulated data using Lagrange or Newton divided differences, compare splines with high-degree polynomials, and fit linear least-squares lines.
> - Compute finite-difference derivatives with Richardson extrapolation and evaluate integrals via Trapezoidal, Simpson's 1/3, Simpson's 3/8, Romberg, and Gauss-Legendre rules.

Full treatment, derivations, and every worked step: [[Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature]].

## 1. Terms

- **Truncation error:** Error introduced when an infinite series or exact derivative/integral is replaced by a finite approximation.
- **Round-off error:** Error caused by storing real numbers in finite binary precision (IEEE 754 double precision has $\varepsilon_{\text{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$, about 15 to 17 decimal digits).
- **Catastrophic cancellation:** Severe loss of significant digits when subtracting two nearly equal floating-point numbers.
- **Condition number $\kappa(A)$:** Sensitivity measure of the problem $A\mathbf{x} = \mathbf{b}$. If $\kappa(A) \approx 10^k$, up to $k$ digits of accuracy can be lost regardless of solver quality.
- **Bracketing vs. open root-finders:** Bracketing methods (Bisection, False Position) keep a sign change on $[a, b]$ and always converge slowly; open methods (Fixed-Point, Newton-Raphson, Secant) converge faster without a guaranteed bracket and can diverge from poor starts.
- **Strict diagonal dominance:** Condition where $|a_{ii}| > \sum_{j \ne i}|a_{ij}|$ in every row; sufficient to guarantee convergence of Jacobi and Gauss-Seidel.
- **Spectral radius $\rho(T)$:** Largest eigenvalue magnitude of the iteration matrix $T$; $\rho(T) < 1$ is both necessary and sufficient for iterative convergence.
- **Power Method and Rayleigh quotient:** Power iteration drives a vector toward the dominant eigenvector; for symmetric matrices, the Rayleigh quotient doubles eigenvalue accuracy.
- **Interpolation vs. regression:** Interpolation (Lagrange, Newton divided differences, natural cubic splines) passes exactly through every data point; least-squares regression fits a trend through noisy data without forcing every point to lie on the curve.
- **Runge's phenomenon:** Large endpoint oscillations produced by high-degree polynomials on equally spaced nodes; avoided using Chebyshev nodes or piecewise cubic splines.
- **Richardson extrapolation:** Linear combination of two approximations at step sizes $h$ and $h/2$ that cancels the leading error term.

![[num-methods-01-error-tradeoff.webp|420]]
*Total error versus step size $h$ for forward $O(h)$ and central $O(h^2)$ finite differences, showing truncation error on the right and round-off error on the left.*

## 2. Formulas

### Error analysis and conditioning

$$\varepsilon_a = \left|\frac{x_{k+1} - x_k}{x_{k+1}}\right| \times 100\%, \qquad \varepsilon_s = 0.5 \times 10^{2-n}\%$$ $$|A|_\infty = \max_i \sum_j |a_{ij}|, \qquad \kappa(A) = |A|,|A^{-1}| \ge 1$$ Here $\varepsilon_a$ is approximate relative error, $\varepsilon_s$ is the Scarborough stopping criterion for $n$ significant figures, and $|A|_\infty$ is the maximum absolute row sum.

### Root-finding

- **Bisection minimum iterations** (linear, $p = 1$, bracket $[a, b]$, tolerance $\varepsilon$): $$n \ge \left\lceil \frac{\ln\big((b-a)/\varepsilon\big)}{\ln 2} \right\rceil$$
- **Newton-Raphson (1D)** (quadratic, $p = 2$, simple root): $x_{k+1} = x_k - \dfrac{f(x_k)}{f'(x_k)}$. For multiplicity $m$: $x_{k+1} = x_k - m\dfrac{f(x_k)}{f'(x_k)}$.
- **Secant** (superlinear, $p \approx 1.618$): $x_{k+1} = x_k - \dfrac{f(x_k)(x_k - x_{k-1})}{f(x_k) - f(x_{k-1})}$.
- **Newton-Raphson (nonlinear system):** $J(\mathbf{x}_k),\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k)$, where $J_{ij} = \partial F_i / \partial x_j$.

![[num-methods-02-root-methods.webp|420]]
*Colebrook-White root geometry comparing Bisection brackets with a Newton tangent step, plus convergence rates on a log-error plot.*

### Linear systems and eigenvalues

- **Direct solver costs:** LU factorization $\frac{2}{3}n^3$, Cholesky (symmetric positive definite) $\frac{1}{3}n^3$, Thomas tridiagonal algorithm $O(n)$. Partial pivoting keeps multiplier magnitudes $|m_{ik}| \le 1$.
- **SOR update:** $x_i^{(k)} = (1 - \omega)x_i^{(k-1)} + \omega x_{i,\text{GS}}^{(k)}$ ($0 < \omega < 2$; $\omega = 1$ gives Gauss-Seidel).
- **Rayleigh quotient** ($A$ symmetric, $\mathbf{v}$ nonzero): $$R(\mathbf{v}) = \frac{\mathbf{v}^T A \mathbf{v}}{\mathbf{v}^T \mathbf{v}}$$

![[num-methods-03-linear-solvers.webp|420]]
*Error decay for Jacobi, Gauss-Seidel, and SOR ($\omega = 1.10$), alongside Power Method scaling versus the Rayleigh quotient.*

### Interpolation, regression, and finite differences

- **Lagrange polynomial:** $P_n(x) = \sum_{i=0}^{n} y_i L_i(x)$, where $L_i(x) = \prod_{j \ne i}\dfrac{x - x_j}{x_i - x_j}$ and $\sum L_i(x) = 1$.
- **Linear least squares** ($n$ pairs $(x_i, y_i)$): $$a_1 = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - (\sum x_i)^2}, \qquad a_0 = \bar{y} - a_1\bar{x}, \qquad R^2 = 1 - \frac{S_r}{S_t}$$
- **Central finite differences** ($O(h^2)$, uniform step $h$): $$f'_0 \approx \frac{f_1 - f_{-1}}{2h}, \qquad f''_0 \approx \frac{f_1 - 2f_0 + f_{-1}}{h^2}$$
- **Richardson extrapolation** ($O(h^2) \to O(h^4)$): $D_{\text{Rich}} = \dfrac{4D(h/2) - D(h)}{3}$.

![[num-methods-04-interpolation-spline.webp|420]]
*Degree-10 equispaced polynomial exhibiting Runge's phenomenon versus a natural cubic spline, plus a linear least-squares fit with residuals.*

![[num-methods-05-finite-diff-richardson.webp|420]]
*Log-log error decay for forward $O(h)$, central $O(h^2)$, and Richardson $O(h^4)$ velocity estimates before reaching the round-off floor.*

### Numerical quadrature ($h = (b - a)/n$)

- **Composite Trapezoidal** ($O(h^2)$, any $n \ge 1$): $I \approx \dfrac{h}{2}\left(y_0 + 2\sum_{i=1}^{n-1}y_i + y_n\right)$.
- **Composite Simpson's 1/3** ($O(h^4)$, even $n$, exact for degree $\le 3$): $I \approx \dfrac{h}{3}\left(y_0 + 4\sum_{\text{odd}}y_i + 2\sum_{\text{even}}y_i + y_n\right)$.
- **Composite Simpson's 3/8** ($O(h^4)$, $n$ a multiple of 3): weights `1, 3, 3, 2, ..., 1` with factor $3h/8$.
- **Romberg recursion** ($O(h^{2j})$): $R_{k,j} = \dfrac{4^{j-1}R_{k,j-1} - R_{k-1,j-1}}{4^{j-1} - 1}$.
- **Gauss-Legendre on $[a, b]$** (exact for degree $\le 2n - 1$): $$I \approx \frac{b-a}{2}\sum_{i=1}^{n} w_i f!\left(\frac{b-a}{2}t_i + \frac{a+b}{2}\right)$$ Board constants: 2-point uses $t = \pm 1/\sqrt{3}$, $w = 1$; 3-point uses $t = -\sqrt{3/5}, 0, \sqrt{3/5}$ with $w = 5/9, 8/9, 5/9$.

![[num-methods-06-quadrature-comparison.webp|420]]
*Isothermal expansion work comparing Trapezoidal chords with 2-point Gauss-Legendre nodes, and error versus function evaluations.*

## 3. Worked answers

### 1. Colebrook-White root-finding (Bisection count and Newton-Raphson)

Given: $\varepsilon/D = 0.0015$, $\text{Re} = 1.0 \times 10^5$, $x = 1/\sqrt{f}$, $g(x) = x + 2\log_{10}(A + Bx) = 0$ with $A = 4.05405 \times 10^{-4}$, $B = 2.51 \times 10^{-5}$, bracket $[6.0, 7.0]$, tolerance $\varepsilon = 10^{-4}$.

- $g(6.0) = -0.509842$, $g(7.0) = +0.528510$ (sign change confirmed).
- Bisection steps: $n = \lceil \log_2((7.0 - 6.0)/10^{-4}) \rceil = \lceil 13.288 \rceil = \boxed{14\text{ iterations}}$.
- Newton step 1 ($x_0 = 6.0$): $g'(6.0) = 1.039211$, $x_1 = 6.0 - (-0.509842)/1.039211 = 6.490605$.
- Newton step 2 ($x_1 = 6.490605$): $g(x_1) = -2.09934 \times 10^{-4}$, $g'(x_1) = 1.038361$, $x_2 = 6.49080700$.
- $\varepsilon_a = |6.49080700 - 6.490605|/6.49080700 \times 100\% = 0.00311\%$.
- Friction factor: $f = 1/x_2^2 = \boxed{0.023736}$ (dimensionless).

### 2. Gauss-Seidel and Power Method

Given: $4x_1 - x_2 = 15$, $-x_1 + 4x_2 - x_3 = 10$, $-x_2 + 4x_3 = 10$, $\mathbf{x}^{(0)} = [0, 0, 0]^T$.

- Dominance: $|4| > 1$, $|4| > 1 + 1 = 2$, $|4| > 1$ (strictly diagonally dominant).
- $k = 1$: $x_1 = 3.7500$, $x_2 = (10 + 3.75 + 0)/4 = 3.4375$, $x_3 = (10 + 3.4375)/4 = 3.3594$.
- $k = 2$: $x_1 = (15 + 3.4375)/4 = 4.6094$, $x_2 = (10 + 4.6094 + 3.3594)/4 = 4.4922$, $x_3 = (10 + 4.4922)/4 = 3.6230$.
- Result: $\boxed{\mathbf{x}^{(2)} = [4.6094,; 4.4922,; 3.6230]^T}$ (max error $0.3013$).

Given: $K = \begin{bmatrix}5 & 2 \ 2 & 2\end{bmatrix}$, $\mathbf{v}_0 = [1, 1]^T$.

- $k = 1$: $\mathbf{w}_1 = [7, 4]^T \implies \lambda^{(1)} = 7.0000$, $\mathbf{v}_1 = [1.0000, 0.5714]^T$.
- $k = 2$: $\mathbf{w}_2 = [6.1429, 3.1429]^T \implies \lambda^{(2)} = 6.1429$, $\mathbf{v}_2 = [1.0000, 0.5116]^T$.
- $k = 3$: $\mathbf{w}_3 = [6.0233, 3.0233]^T \implies \lambda^{(3)} = 6.0233$, $\mathbf{v}_3 = [1.0000, 0.5019]^T$.
- Rayleigh quotient at $k = 2$: $R(\mathbf{v}_2) = 7.570038 / 1.261763 = \boxed{5.9996}$ (exact $\lambda_1 = 6$).

### 3. Quadratic Lagrange and Newton interpolation (water viscosity)

Given: $(20^\circ\text{C}, 1.002)$, $(40^\circ\text{C}, 0.653)$, $(60^\circ\text{C}, 0.467)$, $(80^\circ\text{C}, 0.355)\text{ mPa}\cdot\text{s}$. Find $\mu(50^\circ\text{C})$.

- $L_0(50) = \frac{(10)(-10)}{(-20)(-40)} = -0.125$, $L_1(50) = \frac{(30)(-10)}{(20)(-20)} = 0.750$, $L_2(50) = \frac{(30)(10)}{(40)(20)} = 0.375$ (sum $= 1.000$).
- $P_2(50) = (-0.125)(1.002) + (0.750)(0.653) + (0.375)(0.467) = \boxed{0.5396\text{ mPa}\cdot\text{s}}$.
- Third divided difference: $f[20,40,60,80] = -1.8542 \times 10^{-6}\text{ mPa}\cdot\text{s}/^\circ\text{C}^3$.
- Cubic correction: $\Delta P_3 = (-1.8542 \times 10^{-6})(30)(10)(-10) = +0.00556\text{ mPa}\cdot\text{s}$.
- Cubic estimate: $P_3(50) = 0.53963 + 0.00556 = \boxed{0.5452\text{ mPa}\cdot\text{s}}$.

### 4. Isothermal expansion work (Romberg and Gauss-Legendre)

Given: $W = \int_{1.0}^{3.0} \frac{200}{V},dV$ (kPa$\cdot$m$^3$ = kJ); exact $200\ln 3 = 219.7225\text{ kJ}$.

- Trapezoidal ($n = 1, 2, 4$): $R_{1,1} = 266.6667\text{ kJ}$, $R_{2,1} = 233.3333\text{ kJ}$, $R_{3,1} = 223.3333\text{ kJ}$ ($1.64\%$ error).
- Simpson's 1/3 level: $R_{2,2} = \frac{4(233.3333) - 266.6667}{3} = 222.2222\text{ kJ}$, $R_{3,2} = \frac{4(223.3333) - 233.3333}{3} = \boxed{220.0000\text{ kJ}}$ ($0.126\%$ error).
- Romberg: $R_{3,3} = \frac{16(220.0000) - 222.2222}{15} = \boxed{219.8519\text{ kJ}}$ ($0.059\%$ error).
- 2-point Gauss-Legendre ($V(t) = t + 2$, Jacobian $= 1$): $V_1 = 1.422650\text{ m}^3$, $V_2 = 2.577350\text{ m}^3$; $W_{\text{GL2}} = 140.5827 + 77.5991 = \boxed{218.1818\text{ kJ}}$ ($0.70\%$ error).
- 3-point Gauss-Legendre: $W_{\text{GL3}} = \frac{5}{9}(163.2116) + \frac{8}{9}(100.0000) + \frac{5}{9}(72.0825) = \boxed{219.6078\text{ kJ}}$ ($0.052\%$ error).

## 4. Traps

1. **Points versus segments $n$:** A table with 5 data points has $n = 4$ segments. Simpson's 1/3 requires an even number of segments (an odd number of points).
2. **Calculator in `DEG` mode:** Trigonometric root-finding and finite differences require radians. Leaving a calculator in degrees ruins $\frac{d}{dx}\sin x = \cos x$.
3. **Missing the Gauss-Legendre Jacobian:** Mapping $[a, b]$ to $[-1, 1]$ requires shifting the argument to $x(t) = \frac{b-a}{2}t + \frac{a+b}{2}$ and multiplying the weighted sum by $\frac{b-a}{2}$.
4. **Assuming small $\varepsilon_a$ guarantees small $\varepsilon_t$:** Slowly converging iterations (standard Newton on multiple roots, Gauss-Seidel with $\rho \approx 0.99$) produce tiny consecutive changes while remaining far from the true root or solution.
5. **Declaring Gauss-Seidel divergent without reordering rows:** Swap rows first to check whether the system becomes strictly diagonally dominant.
6. **Simpson's 1/3 on unequal spacing:** Constant $h$ is required. Use the unequal-spacing trapezoidal rule or a spline when step widths vary.
7. **High-degree polynomial extrapolation:** Lagrange and Newton polynomials oscillate rapidly outside $[x_0, x_n]$; never extrapolate far past the endpoints.
8. **Swapping Simpson's 1/3 weights:** Endpoints ($y_0, y_n$) take weight $1$, interior odd indices ($y_1, y_3, \dots$) take weight $4$, and interior even indices ($y_2, y_4, \dots$) take weight $2$.
