---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Fourier analysis, PDEs & numerical methods"
subtopic:
  - "Numerical root-finding, interpolation & finite differences"
concepts:
  - truncation error, round-off error, IEEE 754 machine epsilon, and catastrophic cancellation
  - matrix condition number, problem conditioning, and numerical algorithm stability
  - bracketing root-finders (Bisection, False Position) and open root-finders (Fixed-Point, Newton-Raphson, Secant, Brent)
  - quadratic convergence proof, multiple-root degradation, and multivariable Newton-Raphson with Jacobian
  - direct linear solvers (Gaussian elimination with partial pivoting, LU, Cholesky, Thomas tridiagonal algorithm)
  - iterative linear solvers (Jacobi, Gauss-Seidel, SOR), strict diagonal dominance, and spectral radius
  - Power Method, Inverse Power Method, and Rayleigh quotient for dominant and fundamental eigenvalues
  - Lagrange interpolation, Newton divided differences, Runge phenomenon, Chebyshev nodes, and natural cubic splines
  - linear, polynomial, and linearized least-squares regression with coefficient of determination
  - forward, backward, central, and three-point finite differences with Richardson extrapolation
  - composite Trapezoidal, Simpson 1/3, Simpson 3/8, Romberg integration, and Gauss-Legendre quadrature
sources:
  - "Chapra & Canale, Numerical Methods for Engineers (7th ed., 2015), Parts 1-6 (error analysis, roots, linear algebraic equations, curve fitting, differentiation, and integration)"
  - "Kreyszig, Advanced Engineering Mathematics (10th ed., 2011), Ch. 19-20 (numeric analysis and numeric linear algebra)"
  - "Existing vault packs: Fourier analysis, PDEs & numerical methods; Differentials, Newton-Raphson and Indeterminate Forms; Techniques of Integration; Advanced math- matrices, vectors & complex numbers"
status: unread
board-subject: MESL
tags:
  - advanced-mathematics
  - numerical-methods
  - root-finding
  - linear-systems
  - interpolation
  - quadrature
  - mesl
needs:
  - "[[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]]"
  - "[[Differentials, Newton-Raphson and Indeterminate Forms]]"
  - "[[Techniques of Integration]]"
---

# Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature

> [!abstract] Overview
> Closed-form algebra stops working on most equations that govern real mechanical systems: the Colebrook-White pipe friction equation cannot be isolated for $f$, a finite-element stiffness mesh couples thousands of nodal displacements, steam-table properties arrive as discrete rows, and indicator diagrams give pressure at measured volumes rather than analytic formulas. Numerical methods replace exact calculus with finite arithmetic whose accuracy can be predicted and controlled. This pack develops the four core pillars of engineering computation: **error analysis and root-finding** for nonlinear equations and systems, **direct and iterative linear solvers** (including eigenvalues via the Power Method), **interpolation, splines, and least-squares regression** for discrete data, and **finite-difference differentiation, Richardson extrapolation, and numerical quadrature** (Trapezoidal, Simpson, Romberg, and Gauss-Legendre).

**Sources.** Core derivations, error bounds, and algorithms follow Chapra and Canale (*Numerical Methods for Engineers*, 7th ed.) and Kreyszig (*Advanced Engineering Mathematics*, 10th ed.), aligned with the Philippine ME board exam conventions used in [[Differentials, Newton-Raphson and Indeterminate Forms]], [[Techniques of Integration]], and [[Fourier analysis, PDEs & numerical methods]]. Every worked example is computed and verified to full double precision.

**How to read this pack.** Read Section 1 first because truncation error, round-off error, and conditioning govern every method that follows. Sections 2 through 6 are modular: study Section 2 for nonlinear roots, Section 3 for linear systems and eigenvalues, Section 4 for tabular data and curve fitting, and Sections 5 and 6 together for numerical calculus (derivatives and integrals). For numerical integration of initial-value ODEs (Euler, Heun, RK4), continue to [[Numerical Methods for ODEs]]. For finite-difference stencils applied to heat, wave, and Laplace PDEs, see [[Fourier analysis, PDEs & numerical methods]].

**Assumed background.** You should be comfortable with matrix multiplication, determinants, and eigenvalues from [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]] (or [[Advanced math- matrices, vectors & complex numbers]]), single-variable derivatives and introductory tangent iteration from [[Differentials, Newton-Raphson and Indeterminate Forms]], and definite integrals from [[Techniques of Integration]].

---

## 1. Error analysis, floating-point arithmetic, and conditioning

Before running any numerical algorithm, an engineer must know why computed answers differ from exact mathematical solutions and how to tell whether an error comes from the formula, the computer's finite digits, or an inherently fragile physical problem.

### 1.1 Truncation error, round-off error, and catastrophic cancellation

Replacing an exact mathematical operation with a finite sequence of additions, subtractions, multiplications, and divisions creates two distinct error mechanisms:

1. **Truncation error** arises from cutting off an infinite process after finitely many steps, such as dropping higher-order terms of a Taylor series or replacing an integral with finitely many trapezoids of width $h$. Shrinking the step size $h$ reduces truncation error at a predictable algebraic rate $O(h^p)$.
2. **Round-off error** arises because digital computers and calculators store real numbers in finite binary floating-point format. Standard **IEEE 754 double precision** uses 64 bits (1 sign bit, 11 exponent bits, and 52 stored significand bits, which yields 53 effective binary digits). The smallest positive number $\varepsilon_{\text{mach}}$ such that $1 + \varepsilon_{\text{mach}} > 1$ in floating-point arithmetic is **machine epsilon**:

$$\varepsilon_{\text{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$$

Double precision therefore carries roughly 15 to 17 significant decimal digits. Single precision (32-bit float) has $\varepsilon_{\text{mach}} = 2^{-23} \approx 1.19 \times 10^{-7}$, or about 7 decimal digits.

Round-off error rarely hurts multiplication or division, where relative errors add linearly. It becomes destructive during **catastrophic cancellation**, which occurs when two nearly equal numbers are subtracted. Their leading matching digits cancel and leave behind the noisy trailing rounding digits as the entire result. In finite-difference formulas like $[f(x+h) - f(x)]/h$, pushing $h$ too small makes $f(x+h)$ and $f(x)$ nearly equal; the numerator loses significant digits while dividing by tiny $h$ magnifies that noise by $1/h$. As a result, total error follows a U-shaped curve with an optimal step size $h_{\text{opt}}$ where truncation and round-off balance.

![[num-methods-01-error-tradeoff.webp|480]]
*Total absolute error versus step size $h$ for forward $O(h)$ and central $O(h^2)$ finite differences of $\sin(1.0)$ in IEEE 754 double precision, showing the truncation slope on the right, the round-off wall on the left, and the optimal step sizes $h_{\text{opt}}$.*

> [!tip] Quick fact
> **Optimal step sizes for finite differences:** For a forward difference with truncation error $O(h)$ and round-off error $O(\varepsilon_{\text{mach}}/h)$, total error is minimized near $h_{\text{opt}} \approx \sqrt{\varepsilon_{\text{mach}}} \approx 1.5 \times 10^{-8}$ in double precision. For a central difference with truncation error $O(h^2)$, the minimum shifts to $h_{\text{opt}} \approx \varepsilon_{\text{mach}}^{1/3} \approx 6 \times 10^{-6}$, which yields roughly three extra digits of accuracy.

### 1.2 Absolute, relative, and iterative stopping errors

> [!info] Error measures and stopping criterion
> Let $x_{\text{true}}$ be the exact value and $x_{\text{approx}}$ be its numerical approximation.
>
> **True absolute error:** $$E_t = |x_{\text{true}} - x_{\text{approx}}|$$
>
> **True percent relative error:** $$\varepsilon_t = \left|\frac{x_{\text{true}} - x_{\text{approx}}}{x_{\text{true}}}\right| \times 100\%$$
>
> **Approximate percent relative error (iterative step $k \to k+1$):** $$\varepsilon_a = \left|\frac{x_{k+1} - x_k}{x_{k+1}}\right| \times 100\%$$
>
> **Scarborough significant-digit stopping threshold:** To guarantee a result is accurate to at least $n$ significant figures, iterate until $\varepsilon_a < \varepsilon_s$, where
>
> $$\varepsilon_s = \left(0.5 \times 10^{2 - n}\right)\%$$

For $n = 3$ significant figures, $\varepsilon_s = 0.05\%$; for $n = 4$ significant figures, $\varepsilon_s = 0.005\%$. Notice that $\varepsilon_a$ measures how fast the iterates are changing, not the true distance to the root. For very slowly converging iterations, $\varepsilon_a$ can drop below $\varepsilon_s$ while the true error $\varepsilon_t$ is still larger than $\varepsilon_s$.

### 1.3 Problem conditioning versus algorithm stability

A frequent conceptual mistake is blaming an algorithm when the underlying mathematical problem is hypersensitive to input noise. **Conditioning** is an intrinsic property of the problem itself; **stability** is a property of the numerical method used to solve it.

For a scalar function $f(x)$, the relative sensitivity to a small input perturbation $\Delta x$ is the **condition number** $\kappa(f) = |x f'(x) / f(x)|$. For a linear system $A\mathbf{x} = \mathbf{b}$, perturbing the right-hand side by $\Delta\mathbf{b}$ produces a solution perturbation $\Delta\mathbf{x}$ bounded by the **matrix condition number**:

$$\frac{\|\Delta\mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(A)\,\frac{\|\Delta\mathbf{b}\|}{\|\mathbf{b}\|}, \qquad \kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$$

Any induced matrix norm can be used; in hand calculations, the **infinity norm** (maximum absolute row sum) is fastest:

$$\|A\|_\infty = \max_{1 \le i \le n} \sum_{j=1}^{n} |a_{ij}|$$

If $\kappa(A) \approx 10^k$, then perturbations in $\mathbf{b}$ or $A$ can be amplified by a factor of $10^k$, costing up to $k$ significant digits of accuracy regardless of how carefully the solver runs. A matrix with $\kappa(A)$ close to $1$ (such as an orthogonal rotation matrix) is **well-conditioned**; a matrix with very large $\kappa(A)$ (such as a high-order Hilbert matrix or a nearly collinear truss stiffness matrix) is **ill-conditioned**.

> [!example] Worked Example 1. Catastrophic cancellation and matrix conditioning *(Chapra & Canale, Ch. 3 and Ch. 10)*
> (a) Compute the smaller root of $x^2 - 10\,000x + 1 = 0$ using 6-significant-figure rounded arithmetic with the standard quadratic formula, then eliminate catastrophic cancellation by rationalizing the numerator.
> (b) For the linear system
> $$A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 2 \\ 2.001 \end{bmatrix}$$
> find $\kappa_\infty(A)$ and compare the exact solution against the perturbed right-hand side $\mathbf{b} + \Delta\mathbf{b} = [2,\; 2.002]^T$.
>
> **Basis.** Part (a) tests floating-point subtraction of nearly equal numbers. Part (b) applies the infinity-norm condition number $\kappa_\infty(A) = \|A\|_\infty \|A^{-1}\|_\infty$.
>
> **Part (a): Quadratic formula.**
> Exact discriminant:
> $$\sqrt{b^2 - 4ac} = \sqrt{10^8 - 4} = 9999.999799999998$$
> Rounded to 6 significant figures, $\sqrt{b^2 - 4ac} \approx 10\,000.0$.
> Standard formula for the smaller root $x_2$:
> $$x_2 = \frac{-b - \sqrt{b^2 - 4ac}}{2a} = \frac{10\,000.0 - 10\,000.0}{2} = 0$$
> Every significant digit is destroyed ($100\%$ relative error).
>
> Rationalize the numerator by multiplying top and bottom by $(-b + \sqrt{b^2 - 4ac})$:
> $$x_2 = \frac{2c}{-b + \sqrt{b^2 - 4ac}} = \frac{2(1)}{10\,000.0 + 10\,000.0} = 1.00000 \times 10^{-4}$$
> The exact root is $1.00000001 \times 10^{-4}$, so the reformulated expression retains all 6 significant figures without adding machine precision.
>
> **Part (b): Matrix condition number and perturbation.**
> For $A$, $\det(A) = (1)(1.001) - (1)(1) = 0.001$, so:
> $$A^{-1} = \frac{1}{0.001}\begin{bmatrix} 1.001 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1001 & -1000 \\ -1000 & 1000 \end{bmatrix}$$
> Compute the infinity norms (maximum absolute row sums):
> $$\|A\|_\infty = \max(|1| + |1|,\; |1| + |1.001|) = 2.001$$
> $$\|A^{-1}\|_\infty = \max(|1001| + |-1000|,\; |-1000| + |1000|) = 2001$$
> $$\kappa_\infty(A) = (2.001)(2001) = 4004.001$$
> Because $\kappa_\infty(A) \approx 4 \times 10^3$, up to 3 to 4 digits can be lost to input perturbations.
>
> Exact solution for $\mathbf{b} = [2,\; 2.001]^T$: subtracting row 1 from row 2 gives $0.001x_2 = 0.001$, so $\mathbf{x} = [1,\; 1]^T$.
> Perturbed solution for $\mathbf{b} + \Delta\mathbf{b} = [2,\; 2.002]^T$: subtracting row 1 from row 2 gives $0.001x_2 = 0.002$, so $\mathbf{x} + \Delta\mathbf{x} = [0,\; 2]^T$.
> Relative input change:
> $$\frac{\|\Delta\mathbf{b}\|_\infty}{\|\mathbf{b}\|_\infty} = \frac{0.001}{2.001} = 4.998 \times 10^{-4} \approx 0.050\%$$
> Relative output change:
> $$\frac{\|\Delta\mathbf{x}\|_\infty}{\|\mathbf{x}\|_\infty} = \frac{1}{1} = 1.00 = 100\%$$
> A $0.05\%$ measurement error in $\mathbf{b}$ triggered a $100\%$ error in $\mathbf{x}$, well within the upper bound $\kappa_\infty(A)\,\|\Delta\mathbf{b}\|_\infty / \|\mathbf{b}\|_\infty = 2.001$.
>
> > [!success] Answer
> > (a) Standard 6-digit formula gives $x_2 = 0$ ($100\%$ error); rationalized form gives $x_2 = 1.00000 \times 10^{-4}$.
> > (b) $\kappa_\infty(A) = 4004.0$; a $0.05\%$ perturbation in $\mathbf{b}$ shifts $\mathbf{x}$ from $[1, 1]^T$ to $[0, 2]^T$ ($100\%$ relative error).

---

## 2. Root-finding for single nonlinear equations and nonlinear systems

Solving $f(x) = 0$ numerically splits into two families with complementary strengths. **Bracketing methods** trap a sign change $f(a)f(b) < 0$ inside a shrinking interval and are guaranteed to converge for any continuous function, though slowly. **Open methods** extrapolate from local slope or fixed-point behavior to converge much faster, at the risk of diverging from a bad initial guess. Single-variable Newton-Raphson tangent geometry and introductory step-counted board drills are developed in [[Differentials, Newton-Raphson and Indeterminate Forms]]; this section completes the full root-finding toolkit, proves quadratic convergence, handles multiple roots, and extends Newton's method to coupled nonlinear systems.

### 2.1 Bracketing methods: Bisection and False Position

If $f$ is continuous on $[a, b]$ and $f(a)f(b) < 0$, the Intermediate Value Theorem guarantees at least one root $r \in (a, b)$.

**Bisection method.** Evaluate the midpoint $c = (a + b)/2$. Replace $b$ with $c$ if $f(a)f(c) < 0$; otherwise replace $a$ with $c$. After $n$ iterations, the interval width is $(b - a)/2^n$, and the worst-case absolute error from the midpoint is $(b - a)/2^n$ (or $(b-a)/2^{n+1}$ if counted after the $n$-th midpoint). To guarantee the bracket width is at most $\varepsilon$, the minimum integer number of iterations is exact and independent of $f$:

$$n \ge \left\lceil \log_2 \left(\frac{b - a}{\varepsilon}\right) \right\rceil = \left\lceil \frac{\ln[(b - a)/\varepsilon]}{\ln 2} \right\rceil$$

Bisection reduces error by a constant factor of $1/2$ per step (linear convergence, order $p = 1$). It gains roughly 1 decimal digit every 3.32 iterations.

**False Position (Regula Falsi).** Instead of splitting the interval blindly at the midpoint, draw a straight chord between $(a, f(a))$ and $(b, f(b))$ and take its $x$-intercept:

$$c = b - \frac{f(b)(b - a)}{f(b) - f(a)} = \frac{a f(b) - b f(a)}{f(b) - f(a)}$$

Retain the subinterval that preserves the sign change. When $f$ is nearly linear, False Position beats Bisection easily. However, when $f$ is strongly curved (convex or concave across $[a, b]$), one endpoint stays fixed while the other creeps slowly toward the root; this behavior is called **one-sided stagnation**. Production solvers fix this with the **Illinois modification**: whenever an endpoint repeats twice in a row, halve its stored function value before computing the next chord intercept.

### 2.2 Open methods: Fixed-Point, Newton-Raphson, Secant, and Brent

**Fixed-Point Iteration.** Rearrange $f(x) = 0$ into $x = g(x)$ and iterate $x_{k+1} = g(x_k)$. By the Mean Value Theorem, the error obeys:

$$e_{k+1} = x_{k+1} - r = g(x_k) - g(r) = g'(\xi_k)\,(x_k - r) = g'(\xi_k)\,e_k$$

The iteration converges locally to $r$ if and only if $|g'(r)| < 1$, and diverges if $|g'(r)| > 1$. Smaller $|g'(r)|$ means faster linear convergence.

**Newton-Raphson and quadratic convergence.** Choose $g(x) = x - f(x)/f'(x)$, so:

$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$

Why does Newton-Raphson roughly double the number of accurate digits on every step? Differentiating $g(x)$ gives $g'(x) = \frac{f(x)f''(x)}{[f'(x)]^2}$. At a **simple root** where $f(r) = 0$ and $f'(r) \neq 0$, we have $g'(r) = 0$. Expanding $g(x_k)$ in a Taylor series around $r$ therefore kills the linear error term:

$$e_{k+1} = x_{k+1} - r \approx \frac{1}{2}g''(r)\,e_k^2 = \frac{f''(r)}{2f'(r)}\,e_k^2$$

Because $|e_{k+1}| \propto |e_k|^2$, convergence is **quadratic** ($p = 2$): if $|e_k| \approx 10^{-2}$, then $|e_{k+1}| \approx 10^{-4}$ and $|e_{k+2}| \approx 10^{-8}$.

**Multiple-root degradation and Modified Newton.** If $r$ is a root of multiplicity $m \ge 2$ (such as $f(x) = (x - 2)^2$, where both $f(r) = 0$ and $f'(r) = 0$), L'Hopital's rule shows $g'(r) = (m - 1)/m \neq 0$. Convergence degrades from quadratic to slow linear with ratio $(m - 1)/m$ (for a double root, error halves each step, no better than Bisection). Two remedies restore quadratic convergence:
- If $m$ is known, multiply the Newton step by $m$: $x_{k+1} = x_k - m\frac{f(x_k)}{f'(x_k)}$.
- If $m$ is unknown, apply standard Newton to the auxiliary function $u(x) = f(x)/f'(x)$, which has only simple roots at every root of $f$:

$$x_{k+1} = x_k - \frac{f(x_k)\,f'(x_k)}{[f'(x_k)]^2 - f(x_k)\,f''(x_k)}$$

**Secant Method.** When $f'(x)$ is expensive or unavailable analytically, approximate $f'(x_k)$ by the backward finite difference using the previous iterate:

$$x_{k+1} = x_k - \frac{f(x_k)(x_k - x_{k-1})}{f(x_k) - f(x_{k-1})}$$

Unlike False Position, Secant always drops the oldest point $x_{k-1}$ without checking signs, so it can diverge from a bad guess. When it converges to a simple root, its convergence order is the golden ratio $p = \phi = (1 + \sqrt{5})/2 \approx 1.618$ (**superlinear**). Each iteration requires only one new function evaluation.

**Brent's Method.** Standard scientific libraries (such as `scipy.optimize.brentq`) combine Bisection, Secant, and inverse quadratic interpolation in one hybrid algorithm. It tries fast superlinear interpolation when the step stays safely inside the bracket and falls back to Bisection whenever an open step threatens to stall or jump outside.

| Method | Update rule | Order $p$ | Evaluations / step | Failure risk |
|---|---|---|---|---|
| **Bisection** | $c = (a+b)/2$ | $1$ (linear) | $1$ | None once bracketed |
| **False Position** | $c = b - \frac{f(b)(b-a)}{f(b)-f(a)}$ | $1$ (linear) | $1$ | One-sided stagnation |
| **Fixed-Point** | $x_{k+1} = g(x_k)$ | $1$ (linear) | $1$ | Diverges if $\|g'(r)\| \ge 1$ |
| **Secant** | $x_{k+1} = x_k - \frac{f(x_k)(x_k-x_{k-1})}{f(x_k)-f(x_{k-1})}$ | $1.618$ (superlinear) | $1$ | No bracket; can diverge |
| **Newton-Raphson** | $x_{k+1} = x_k - f(x_k)/f'(x_k)$ | $2$ (simple root) | $2$ ($f$ and $f'$) | $f'(x_k) \approx 0$, multiple roots, oscillation |

![[num-methods-02-root-methods.webp|480]]
*Left: Colebrook-White root geometry showing the Bisection bracket $[6, 7]$ and the first Newton tangent step from $x_0 = 6.0$ landing within $2 \times 10^{-4}$ of the root. Right: log-scale error decay comparing linear Bisection, linear standard Newton on a double root, superlinear Secant, and quadratic Newton on a simple root.*

> [!example] Worked Example 2. Solving the Colebrook-White friction factor equation *(Fluid mechanics application, Chapra & Canale Ch. 5-6)*
> Turbulent flow in a commercial steel pipe has relative roughness $\varepsilon/D = 0.0015$ and Reynolds number $\text{Re} = 1.0 \times 10^5$. The Darcy friction factor $f$ satisfies the implicit Colebrook-White equation:
> $$\frac{1}{\sqrt{f}} = -2\log_{10}\!\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{\text{Re}\sqrt{f}}\right)$$
> Let $x = 1/\sqrt{f}$ so $g(x) = x + 2\log_{10}(A + Bx) = 0$ with $A = 0.0015/3.7 = 4.05405 \times 10^{-4}$ and $B = 2.51/10^5 = 2.51 \times 10^{-5}$.
> (a) Verify a sign change on $[6.0, 7.0]$, find the exact number of Bisection steps needed for bracket width $\le 10^{-4}$, and run 3 Bisection steps.
> (b) Run 2 iterations of Newton-Raphson from $x_0 = 6.0$ and compute $f = 1/x^2$.
> (c) Run 2 iterations of the Secant method from $x_0 = 6.0$, $x_1 = 7.0$.
>
> **Basis.** Substitution $x = 1/\sqrt{f}$ converts the implicit equation into a nearly linear smooth function $g(x)$ whose derivative is $g'(x) = 1 + \frac{2}{\ln 10}\frac{B}{A + Bx}$.
>
> **Part (a): Bisection.**
> Endpoint values:
> $$g(6.0) = 6.0 + 2\log_{10}(4.05405 \times 10^{-4} + 2.51 \times 10^{-5} \times 6.0) = -0.509842 < 0$$
> $$g(7.0) = 7.0 + 2\log_{10}(4.05405 \times 10^{-4} + 2.51 \times 10^{-5} \times 7.0) = +0.528510 > 0$$
> Minimum iterations for $\varepsilon = 10^{-4}$:
> $$n \ge \left\lceil \log_2\!\left(\frac{7.0 - 6.0}{10^{-4}}\right) \right\rceil = \lceil 13.288 \rceil = 14\text{ iterations}$$
> First 3 Bisection steps:
> - Step 1: $c_1 = 6.500000$, $g(6.5) = +0.009546 > 0$, new bracket $[6.0,\; 6.5]$.
> - Step 2: $c_2 = 6.250000$, $g(6.25) = -0.250094 < 0$, new bracket $[6.25,\; 6.5]$.
> - Step 3: $c_3 = 6.375000$, $g(6.375) = -0.120261 < 0$, new bracket $[6.375,\; 6.5]$.
>
> **Part (b): Newton-Raphson from $x_0 = 6.0$.**
> Iteration 1 ($x_0 = 6.0$):
> $$g(6.0) = -0.509842, \qquad g'(6.0) = 1 + \frac{2}{\ln 10}\frac{2.51 \times 10^{-5}}{5.56005 \times 10^{-4}} = 1.039211$$
> $$x_1 = 6.0 - \frac{-0.509842}{1.039211} = 6.490605$$
> Iteration 2 ($x_1 = 6.490605$):
> $$g(6.490605) = -2.09934 \times 10^{-4}, \qquad g'(6.490605) = 1.038361$$
> $$x_2 = 6.490605 - \frac{-2.09934 \times 10^{-4}}{1.038361} = 6.49080700$$
> Approximate relative error: $\varepsilon_a = |6.490807 - 6.490605| / 6.490807 \times 100\% = 0.00311\%$.
> Friction factor:
> $$f = \frac{1}{x_2^2} = \frac{1}{(6.490807)^2} = 0.023736$$
>
> **Part (c): Secant from $x_0 = 6.0$, $x_1 = 7.0$.**
> Step 1:
> $$x_2 = 7.0 - \frac{(0.528510)(7.0 - 6.0)}{0.528510 - (-0.509842)} = 6.491011, \qquad g(6.491011) = +2.11644 \times 10^{-4}$$
> Step 2:
> $$x_3 = 6.491011 - \frac{(2.11644 \times 10^{-4})(6.491011 - 7.0)}{2.11644 \times 10^{-4} - 0.528510} = 6.49080691$$
> True error drops to $8.3 \times 10^{-8}$ in just 2 steps without ever differentiating $g(x)$.
>
> > [!success] Answer
> > (a) $14$ Bisection steps needed for $10^{-4}$; after 3 steps, $c_3 = 6.375$ on $[6.375, 6.5]$.
> > (b) Newton-Raphson reaches $x_2 = 6.490807$ ($f = 0.023736$, true error $3.3 \times 10^{-11}$) in 2 steps.
> > (c) Secant reaches $x_3 = 6.490807$ (true error $8.3 \times 10^{-8}$) in 2 steps.

### 2.3 Multivariable Newton-Raphson for nonlinear systems

Many mechanical analyses couple two or more nonlinear equations simultaneously, such as finding the operating point of a pump-pipe network or solving kinematic loop-closure equations. Write the system in vector form $\mathbf{F}(\mathbf{x}) = \mathbf{0}$, where $\mathbf{x} = [x_1, \dots, x_n]^T$ and $\mathbf{F} = [F_1, \dots, F_n]^T$.

> [!info] Multivariable Newton-Raphson iteration
> Linearizing $\mathbf{F}(\mathbf{x}_k + \Delta\mathbf{x}_k) \approx \mathbf{F}(\mathbf{x}_k) + J(\mathbf{x}_k)\,\Delta\mathbf{x}_k = \mathbf{0}$ yields a linear system at each step:
>
> $$J(\mathbf{x}_k)\,\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k), \qquad \mathbf{x}_{k+1} = \mathbf{x}_k + \Delta\mathbf{x}_k$$
>
> where the **Jacobian matrix** has entries $J_{ij} = \partial F_i / \partial x_j$. Solve the linear system for $\Delta\mathbf{x}_k$ directly rather than computing $J^{-1}$ explicitly.

> [!example] Worked Example 3. Multivariable Newton-Raphson for a 2x2 nonlinear system *(Chapra & Canale, Sec. 6.5)*
> Find the first-quadrant intersection of the circle $x^2 + y^2 = 10$ and the parabola $y = x^2 - 2$ by running 2 iterations of multivariable Newton-Raphson from $\mathbf{x}_0 = [2.0,\; 2.0]^T$.
>
> **Basis.** Define $F_1(x, y) = x^2 + y^2 - 10 = 0$ and $F_2(x, y) = x^2 - y - 2 = 0$. The Jacobian matrix is:
> $$J(x, y) = \begin{bmatrix} \frac{\partial F_1}{\partial x} & \frac{\partial F_1}{\partial y} \\ \frac{\partial F_2}{\partial x} & \frac{\partial F_2}{\partial y} \end{bmatrix} = \begin{bmatrix} 2x & 2y \\ 2x & -1 \end{bmatrix}$$
>
> **Iteration 1 at $\mathbf{x}_0 = [2.0,\; 2.0]^T$.**
> Residual vector and Jacobian:
> $$\mathbf{F}(2, 2) = \begin{bmatrix} 4 + 4 - 10 \\ 4 - 2 - 2 \end{bmatrix} = \begin{bmatrix} -2 \\ 0 \end{bmatrix}, \qquad J(2, 2) = \begin{bmatrix} 4 & 4 \\ 4 & -1 \end{bmatrix}$$
> Solve $J\,\Delta\mathbf{x}_0 = -\mathbf{F}$:
> $$\begin{bmatrix} 4 & 4 \\ 4 & -1 \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$$
> Subtracting row 2 from row 1 gives $5\Delta y = 2 \implies \Delta y = 0.4$, and from row 2, $4\Delta x = \Delta y = 0.4 \implies \Delta x = 0.1$.
> Update:
> $$\mathbf{x}_1 = \begin{bmatrix} 2.0 \\ 2.0 \end{bmatrix} + \begin{bmatrix} 0.1 \\ 0.4 \end{bmatrix} = \begin{bmatrix} 2.1 \\ 2.4 \end{bmatrix}$$
>
> **Iteration 2 at $\mathbf{x}_1 = [2.1,\; 2.4]^T$.**
> Residual vector and Jacobian:
> $$\mathbf{F}(2.1, 2.4) = \begin{bmatrix} 4.41 + 5.76 - 10 \\ 4.41 - 2.4 - 2 \end{bmatrix} = \begin{bmatrix} 0.17 \\ 0.01 \end{bmatrix}, \qquad J(2.1, 2.4) = \begin{bmatrix} 4.2 & 4.8 \\ 4.2 & -1.0 \end{bmatrix}$$
> Solve $J\,\Delta\mathbf{x}_1 = -\mathbf{F}$: subtracting row 2 from row 1 gives $5.8\Delta y = -0.16 \implies \Delta y = -0.027586$, and $4.2\Delta x = -0.01 + \Delta y = -0.037586 \implies \Delta x = -0.008949$.
> Update:
> $$\mathbf{x}_2 = \begin{bmatrix} 2.1 - 0.008949 \\ 2.4 - 0.027586 \end{bmatrix} = \begin{bmatrix} 2.091051 \\ 2.372414 \end{bmatrix}$$
> (The exact intersection is $x = 2.091000$, $y = 2.372281$, so 2 steps already give 4-digit accuracy.)
>
> > [!success] Answer
> > After 1 iteration: $(x_1, y_1) = (2.1000, 2.4000)$. After 2 iterations: $(x_2, y_2) = (2.0911, 2.3724)$.

---

## 3. Direct and iterative solvers for linear systems and eigenvalues

Linear systems $A\mathbf{x} = \mathbf{b}$ sit inside almost every numerical workflow, from structural trusses and thermal nodal balances to the Jacobian solve inside multivariable Newton-Raphson. Small dense systems ($n \lesssim 1000$) use **direct factorizations** that finish in a fixed operation count; large sparse meshes ($n \sim 10^4$ to $10^7$) use **iterative solvers** that avoid filling in zeros.

### 3.1 Direct solvers: Partial pivoting, LU, Cholesky, and Thomas

**Gaussian elimination with partial pivoting.** Naive Gaussian elimination fails if a pivot $a_{kk} = 0$ and loses severe accuracy if $|a_{kk}|$ is tiny compared to entries below it, because dividing by a tiny pivot creates huge multipliers that swamp smaller entries in floating-point addition. **Partial pivoting** inspects column $k$ at and below the diagonal ($i \ge k$) and swaps row $k$ with the row holding the largest $|a_{ik}|$ before eliminating. This keeps every multiplier bounded by $|m_{ik}| \le 1$ and makes elimination numerically stable in practice.

**LU decomposition ($PA = LU$).** When a structure or thermal network must be solved for many different load vectors $\mathbf{b}_1, \mathbf{b}_2, \dots$ with the same coefficient matrix $A$, repeating Gaussian elimination wastes $O(n^3/3)$ floating-point operations (flops) each time. Instead, factor $A$ once (with row-swap permutation matrix $P$) into a unit lower-triangular matrix $L$ (storing the elimination multipliers $m_{ik}$ below the diagonal) and an upper-triangular matrix $U$ (the eliminated matrix):

$$PA = LU \implies \begin{cases} L\mathbf{y} = P\mathbf{b} & \text{(forward substitution, } O(n^2)\text{)} \\ U\mathbf{x} = \mathbf{y} & \text{(back substitution, } O(n^2)\text{)} \end{cases}$$

**Cholesky factorization ($A = LL^T$).** Structural stiffness matrices and steady conduction matrices are frequently **symmetric positive definite (SPD)** ($A = A^T$ and $\mathbf{x}^T A \mathbf{x} > 0$ for all $\mathbf{x} \neq \mathbf{0}$). Cholesky factors $A = LL^T$ directly in $O(n^3/6)$ flops, half the work of LU, with no pivoting required because all diagonal square roots stay strictly positive.

**Thomas algorithm for tridiagonal systems.** One-dimensional finite-difference heat bars, beams, and cubic splines produce **tridiagonal** matrices where only the main diagonal ($d_i$), subdiagonal ($l_i$), and superdiagonal ($u_i$) are nonzero. Eliminating only the single subdiagonal entry per row reduces the cost from $O(n^3)$ to **$O(n)$**:

$$\text{Forward sweep } (i = 2, \dots, n): \quad m_i = \frac{l_i}{d_{i-1}}, \quad d_i \leftarrow d_i - m_i u_{i-1}, \quad b_i \leftarrow b_i - m_i b_{i-1}$$

$$\text{Back sweep}: \quad x_n = \frac{b_n}{d_n}, \qquad x_i = \frac{b_i - u_i x_{i+1}}{d_i} \quad (i = n-1, \dots, 1)$$

> [!tip] Quick fact
> **Direct solver flop counts:** For an $n \times n$ system, Gaussian elimination or LU costs $\approx \frac{2}{3}n^3$ flops (counted as multiplications plus additions, or $\frac{1}{3}n^3$ multiply-adds), Cholesky costs $\approx \frac{1}{3}n^3$ flops, each triangular substitution costs $O(n^2)$, and the Thomas tridiagonal solver costs only $8n$ flops.

> [!example] Worked Example 4. LU and Thomas solution of a 3-node 1D heat-conduction bar *(Thermal network application)*
> Three interior nodes along a 1D heated rod satisfy the steady-state finite-difference balance $A\mathbf{T} = \mathbf{b}$:
> $$\begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \begin{bmatrix} T_1 \\ T_2 \\ T_3 \end{bmatrix} = \begin{bmatrix} 120 \\ 20 \\ 220 \end{bmatrix}$$
> where temperatures are in $^\circ\text{C}$.
> (a) Factor $A = LU$ (Doolittle form, unit diagonal in $L$) and solve for $\mathbf{T}$.
> (b) Without refactoring $A$, solve for a new boundary condition vector $\mathbf{b}_{\text{new}} = [100,\; 40,\; 200]^T$.
>
> **Basis.** $A$ is symmetric, strictly tridiagonal, and positive definite, so no pivoting is needed and Doolittle LU coincides with the Thomas forward sweep.
>
> **Part (a): Factorization $A = LU$.**
> Eliminate $a_{21} = -1$ using pivot $u_{11} = 2$: multiplier $m_{21} = -1/2 = -0.5$.
> Row 2 becomes $[0,\; 2 - (-0.5)(-1),\; -1 - (-0.5)(0)] = [0,\; 1.5,\; -1]$.
> Eliminate $a_{32} = -1$ using pivot $u_{22} = 1.5$: multiplier $m_{32} = -1/1.5 = -2/3$.
> Row 3 becomes $[0,\; 0,\; 2 - (-2/3)(-1)] = [0,\; 0,\; 4/3]$.
> Thus:
> $$L = \begin{bmatrix} 1 & 0 & 0 \\ -1/2 & 1 & 0 \\ 0 & -2/3 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & 0 & 4/3 \end{bmatrix}$$
>
> Forward substitution $L\mathbf{y} = \mathbf{b}$:
> $$y_1 = 120$$
> $$y_2 = 20 - (-1/2)(120) = 80$$
> $$y_3 = 220 - (-2/3)(80) = 273.333$$
>
> Back substitution $U\mathbf{T} = \mathbf{y}$:
> $$T_3 = \frac{273.333}{4/3} = 205^\circ\text{C}$$
> $$T_2 = \frac{80 + T_3}{3/2} = \frac{285}{1.5} = 190^\circ\text{C}$$
> $$T_1 = \frac{120 + T_2}{2} = \frac{310}{2} = 155^\circ\text{C}$$
>
> **Part (b): Reusing $L$ and $U$ for $\mathbf{b}_{\text{new}} = [100,\; 40,\; 200]^T$.**
> Forward substitution $L\mathbf{y}_{\text{new}} = \mathbf{b}_{\text{new}}$:
> $$y_1 = 100, \qquad y_2 = 40 + 0.5(100) = 90, \qquad y_3 = 200 + \frac{2}{3}(90) = 260$$
> Back substitution $U\mathbf{T}_{\text{new}} = \mathbf{y}_{\text{new}}$:
> $$T_3 = \frac{260}{4/3} = 195^\circ\text{C}, \qquad T_2 = \frac{90 + 195}{1.5} = 190^\circ\text{C}, \qquad T_1 = \frac{100 + 190}{2} = 145^\circ\text{C}$$
>
> > [!success] Answer
> > (a) $\mathbf{T} = [155,\; 190,\; 205]^T\,^\circ\text{C}$.
> > (b) Reusing $L$ and $U$ yields $\mathbf{T}_{\text{new}} = [145,\; 190,\; 195]^T\,^\circ\text{C}$.

### 3.2 Iterative linear solvers: Jacobi, Gauss-Seidel, and SOR

Split $A = D + L + U$, where $D$ is the diagonal, $L$ is the strictly lower triangle, and $U$ is the strictly upper triangle. Solving row $i$ for $x_i$ defines three stationary iterative methods:

1. The **Jacobi method** computes every component of $\mathbf{x}^{(k+1)}$ using only old values from $\mathbf{x}^{(k)}$:
$$x_i^{(k+1)} = \frac{1}{a_{ii}}\left(b_i - \sum_{j \neq i} a_{ij} x_j^{(k)}\right)$$
2. The **Gauss-Seidel method** substitutes each newly updated value $x_j^{(k+1)}$ immediately as soon as it is computed ($j < i$):
$$x_i^{(k+1)} = \frac{1}{a_{ii}}\left(b_i - \sum_{j < i} a_{ij} x_j^{(k+1)} - \sum_{j > i} a_{ij} x_j^{(k)}\right)$$
3. **Successive Over-Relaxation (SOR)** takes a weighted blend of the old iterate and the Gauss-Seidel update with relaxation parameter $\omega$:
$$x_i^{(k+1)} = (1 - \omega)\,x_i^{(k)} + \omega\,x_{i,\text{GS}}^{(k+1)}$$
For $1 < \omega < 2$ (over-relaxation), SOR extrapolates past the Gauss-Seidel update to accelerate convergence on smooth elliptic problems such as 2D steady heat conduction (Holman, 10th ed., Sec. 3-5, pp. 77-102); for $0 < \omega < 1$ (under-relaxation), it damps oscillations in nonlinearly coupled systems. Choosing $\omega \ge 2$ or $\omega \le 0$ diverges.

**Convergence criteria.** Any stationary iteration $\mathbf{x}^{(k+1)} = T\mathbf{x}^{(k)} + \mathbf{c}$ converges for every starting guess $\mathbf{x}^{(0)}$ **if and only if** the **spectral radius** of its iteration matrix is strictly less than $1$:

$$\rho(T) = \max_i |\lambda_i(T)| < 1$$

Because computing $\rho(T)$ is expensive, engineers check a fast **sufficient condition** first: if $A$ is **strictly diagonally dominant**,

$$|a_{ii}| > \sum_{j \neq i} |a_{ij}| \quad \text{for every row } i = 1, \dots, n$$

then both Jacobi and Gauss-Seidel are guaranteed to converge from any initial guess. If a system is not diagonally dominant as written, reorder the rows to place the largest coefficients on the main diagonal before iterating.

### 3.3 Numerical eigenvalues: Power Method and Inverse Power Method

Finding eigenvalues from $\det(A - \lambda I) = 0$ is impractical for matrices larger than $4 \times 4$ because polynomial root-finding of high-degree characteristic equations is notoriously ill-conditioned. Instead, iterative matrix-vector multiplication isolates eigenvalues directly.

> [!info] Power Method and Rayleigh Quotient
> Start with a nonzero vector $\mathbf{v}_0$ and repeat for $k = 1, 2, \dots$:
>
> $$\mathbf{w}_k = A\mathbf{v}_{k-1}, \qquad \lambda^{(k)} = \text{entry of } \mathbf{w}_k \text{ with largest magnitude}, \qquad \mathbf{v}_k = \frac{\mathbf{w}_k}{\lambda^{(k)}}$$
>
> If $A$ has a unique **dominant eigenvalue** $|\lambda_1| > |\lambda_2| \ge \dots \ge |\lambda_n|$, then $\mathbf{v}_k$ converges to the dominant eigenvector and $\lambda^{(k)} \to \lambda_1$ at linear rate $|\lambda_2 / \lambda_1|^k$.
>
> For symmetric matrices ($A = A^T$), the **Rayleigh quotient** squares the convergence rate of the eigenvalue estimate:
>
> $$R(\mathbf{v}_k) = \frac{\mathbf{v}_k^T A \mathbf{v}_k}{\mathbf{v}_k^T \mathbf{v}_k}$$

**Inverse Power Method with shift.** In mechanical vibration ($K\mathbf{u} = \omega^2 M\mathbf{u}$), the engineer usually wants the **smallest** eigenvalue (fundamental natural frequency $\omega_1^2$), not the largest. Applying the Power Method to $(A - \mu I)^{-1}$ converges to the eigenvalue $\lambda$ closest to the shift $\mu$ (setting $\mu = 0$ finds the smallest-magnitude eigenvalue). Instead of forming $(A - \mu I)^{-1}$, factor $(A - \mu I) = LU$ once and solve $(A - \mu I)\mathbf{w}_k = \mathbf{v}_{k-1}$ at each step.

![[num-methods-03-linear-solvers.webp|480]]
*Left: infinity-norm error versus iteration for Jacobi, Gauss-Seidel, and SOR ($\omega = 1.10$) on Worked Example 5. Right: Power Method max-component scaling $\lambda^{(k)}$ versus Rayleigh quotient $R(\mathbf{v}_k)$ converging to $\lambda_1 = 6$.*

> [!example] Worked Example 5. Jacobi, Gauss-Seidel, SOR, and Power Method *(Chapra & Canale, Ch. 11 and Ch. 27)*
> (a) Consider the linear system
> $$4x_1 - x_2 = 15, \qquad -x_1 + 4x_2 - x_3 = 10, \qquad -x_2 + 4x_3 = 10$$
> Verify strict diagonal dominance, then run 2 iterations of Jacobi, Gauss-Seidel, and SOR ($\omega = 1.10$) starting from $\mathbf{x}^{(0)} = [0, 0, 0]^T$.
> (b) Estimate the dominant eigenvalue and eigenvector of the symmetric stiffness matrix $K = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ using 3 iterations of the Power Method from $\mathbf{v}_0 = [1, 1]^T$, and compute the Rayleigh quotient at $k = 2$.
>
> **Basis.** Check $|a_{ii}| > \sum_{j\neq i}|a_{ij}|$ row by row. For the Power Method, multiply $\mathbf{w}_k = K\mathbf{v}_{k-1}$ and normalize by the largest component.
>
> **Part (a): Iterative linear solvers.**
> Diagonal dominance check: Row 1 has $|4| > |-1| = 1$; Row 2 has $|4| > |-1| + |-1| = 2$; Row 3 has $|4| > |-1| = 1$. Strict diagonal dominance holds, so convergence is guaranteed (exact solution $\mathbf{x}^* = [4.9107,\; 4.6429,\; 3.6607]^T$).
>
> Update equations: $x_1 = (15 + x_2)/4$, $x_2 = (10 + x_1 + x_3)/4$, $x_3 = (10 + x_2)/4$.
> - **Jacobi:**
>   - $k = 1$: $x_1 = 15/4 = 3.7500$, $x_2 = 10/4 = 2.5000$, $x_3 = 10/4 = 2.5000$.
>   - $k = 2$: $x_1 = (15 + 2.5)/4 = 4.3750$, $x_2 = (10 + 3.75 + 2.5)/4 = 4.0625$, $x_3 = (10 + 2.5)/4 = 3.1250$ ($\|e_2\|_\infty = 0.5804$).
> - **Gauss-Seidel:**
>   - $k = 1$: $x_1 = 3.7500$, $x_2 = (10 + 3.75 + 0)/4 = 3.4375$, $x_3 = (10 + 3.4375)/4 = 3.3594$.
>   - $k = 2$: $x_1 = (15 + 3.4375)/4 = 4.6094$, $x_2 = (10 + 4.6094 + 3.3594)/4 = 4.4922$, $x_3 = (10 + 4.4922)/4 = 3.6230$ ($\|e_2\|_\infty = 0.3013$).
> - **SOR ($\omega = 1.10$):**
>   - $k = 1$: $x_1 = 1.1(3.75) = 4.1250$; $x_{2,\text{GS}} = (10 + 4.125)/4 = 3.5313 \implies x_2 = 1.1(3.5313) = 3.8844$; $x_{3,\text{GS}} = (10 + 3.8844)/4 = 3.4711 \implies x_3 = 1.1(3.4711) = 3.8182$.
>   - $k = 2$: $x_1 = -0.1(4.1250) + 1.1[(15 + 3.8844)/4] = 4.7807$; $x_2 = -0.1(3.8844) + 1.1[(10 + 4.7807 + 3.8182)/4] = 4.7263$; $x_3 = -0.1(3.8182) + 1.1[(10 + 4.7263)/4] = 3.6679$ ($\|e_2\|_\infty = 0.1300$).
>
> **Part (b): Power Method on $K$.**
> - $k = 1$: $\mathbf{w}_1 = \begin{bmatrix}5 & 2 \\ 2 & 2\end{bmatrix}\begin{bmatrix}1 \\ 1\end{bmatrix} = \begin{bmatrix}7 \\ 4\end{bmatrix} \implies \lambda^{(1)} = 7.0000$, $\mathbf{v}_1 = \begin{bmatrix}1.0000 \\ 0.5714\end{bmatrix}$.
> - $k = 2$: $\mathbf{w}_2 = K\mathbf{v}_1 = \begin{bmatrix}6.1429 \\ 3.1429\end{bmatrix} \implies \lambda^{(2)} = 6.1429$, $\mathbf{v}_2 = \begin{bmatrix}1.0000 \\ 0.5116\end{bmatrix}$.
> - $k = 3$: $\mathbf{w}_3 = K\mathbf{v}_2 = \begin{bmatrix}6.0233 \\ 3.0233\end{bmatrix} \implies \lambda^{(3)} = 6.0233$, $\mathbf{v}_3 = \begin{bmatrix}1.0000 \\ 0.5019\end{bmatrix}$.
>
> Rayleigh quotient at $k = 2$ using $\mathbf{v}_2 = [1,\; 0.511628]^T$ and $K\mathbf{v}_2 = [6.023256,\; 3.023256]^T$:
> $$R(\mathbf{v}_2) = \frac{(1)(6.023256) + (0.511628)(3.023256)}{1^2 + 0.511628^2} = \frac{7.570038}{1.261763} = 5.9996$$
> Exact dominant pair is $\lambda_1 = 6$, $\mathbf{v}_1 = [1,\; 0.5]^T$; the Rayleigh quotient hit 4-digit accuracy after only 2 iterations.
>
> > [!success] Answer
> > (a) Strictly diagonally dominant. At $k = 2$: Jacobi $[4.3750, 4.0625, 3.1250]^T$, Gauss-Seidel $[4.6094, 4.4922, 3.6230]^T$, SOR($1.10$) $[4.7807, 4.7263, 3.6679]^T$.
> > (b) Power Method at $k = 3$: $\lambda^{(3)} = 6.0233$, $\mathbf{v}_3 = [1.0000, 0.5019]^T$; Rayleigh quotient at $k = 2$ gives $R(\mathbf{v}_2) = 5.9996$ (exact $\lambda_1 = 6$).

---

## 4. Polynomial interpolation, splines, and least-squares regression

Engineering data come in two distinct flavors, and choosing the right curve-fitting tool depends on whether the data are **accurate** or **noisy**:
- For high-precision tabulated values (such as steam tables, psychrometric charts, or fluid viscosity tables), pass an **interpolating curve** directly through every point.
- For noisy laboratory measurements (such as thermocouple voltages or pump head tests), forcing a curve through every scatter point fits the noise; use **least-squares regression** to extract the smooth underlying trend.

### 4.1 Lagrange and Newton divided-difference interpolation

Through any $n + 1$ distinct data points $(x_0, y_0), \dots, (x_n, y_n)$, there exists a **unique** polynomial $P_n(x)$ of degree at most $n$. Lagrange and Newton formulas produce the exact same polynomial in two different algebraic forms.

> [!info] Lagrange and Newton interpolating polynomials
> **Lagrange form:**
> $$P_n(x) = \sum_{i=0}^{n} y_i L_i(x), \qquad L_i(x) = \prod_{\substack{j=0 \\ j \neq i}}^{n} \frac{x - x_j}{x_i - x_j}$$
> Each basis polynomial satisfies $L_i(x_i) = 1$ and $L_i(x_j) = 0$ for $j \neq i$.
>
> **Newton divided-difference form:**
> $$P_n(x) = f[x_0] + f[x_0, x_1](x - x_0) + f[x_0, x_1, x_2](x - x_0)(x - x_1) + \dots + f[x_0, \dots, x_n]\prod_{j=0}^{n-1}(x - x_j)$$
> where $f[x_i] = y_i$ and higher divided differences are built recursively:
> $$f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$$
>
> **Polynomial interpolation error:** If $f$ has $n + 1$ continuous derivatives, then for some $\xi$ in the interval containing $x$ and all nodes:
> $$R_n(x) = f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n}(x - x_i)$$

Lagrange form is clean for a one-off evaluation at a single $x$ with 2 or 3 points. Newton divided-difference form is superior whenever you may add another data point later: appending $(x_{n+1}, y_{n+1})$ adds only one trailing term without recomputing earlier coefficients, and the magnitude of that trailing term gives a built-in error estimate for $P_n(x)$.

### 4.2 Runge's phenomenon, Chebyshev nodes, and cubic splines

Increasing the degree $n$ of a single polynomial on equally spaced nodes does **not** always improve accuracy. On smooth bell-shaped functions like Runge's function $f(x) = 1/(1 + 25x^2)$ on $[-1, 1]$, high-degree equispaced polynomials develop violent oscillations near the endpoints (**Runge's phenomenon**) because $\prod(x - x_i)$ grows large near the edges of the interval.

Two cures eliminate Runge's phenomenon:
1. **Chebyshev nodes:** When you are free to choose where to sample $f(x)$ on $[-1, 1]$, cluster nodes near the endpoints at $x_k = \cos\!\left(\frac{2k + 1}{2n + 2}\pi\right)$ for $k = 0, \dots, n$. Chebyshev nodes minimize $\max_{[-1,1]} |\prod(x - x_i)|$.
2. **Piecewise cubic splines:** When data locations are fixed, connect adjacent points with separate low-degree cubic polynomials $S_i(x)$ on each subinterval $[x_i, x_{i+1}]$ and enforce continuity of value ($C^0$), first derivative ($C^1$), and second derivative ($C^2$) at every interior knot. Physically, a cubic spline reproduces the minimum-bending-energy shape of a flexible draftsman's strip (Euler-Bernoulli beam). Setting $S''(x_0) = S''(x_n) = 0$ yields a **natural cubic spline** (zero bending moment at the ends); prescribing $S'(x_0)$ and $S'(x_n)$ yields a **clamped cubic spline**. Finding the interior second derivatives $M_i = S''(x_i)$ reduces to a single tridiagonal linear system solved in $O(n)$ via the Thomas algorithm.

![[num-methods-04-interpolation-spline.webp|480]]
*Left: Runge's phenomenon for a degree-10 equispaced polynomial versus a smooth $C^2$ natural cubic spline on $1/(1+25x^2)$. Right: linear least-squares fit $\hat{y} = 0.14 + 1.96x$ with vertical residuals for Worked Example 7.*

> [!example] Worked Example 6. Interpolating water dynamic viscosity via Lagrange and Newton divided differences *(Fluid properties table)*
> The dynamic viscosity $\mu$ of liquid water (in $\text{mPa}\cdot\text{s}$) is tabulated at four temperatures:
>
> | $T$ ($^\circ\text{C}$) | $20$ | $40$ | $60$ | $80$ |
> |---|---|---|---|---|
> | $\mu$ ($\text{mPa}\cdot\text{s}$) | $1.002$ | $0.653$ | $0.467$ | $0.355$ |
>
> (a) Estimate $\mu(50^\circ\text{C})$ with a quadratic Lagrange polynomial using $T = 20, 40, 60^\circ\text{C}$.
> (b) Build the full Newton divided-difference table, verify that $P_2(50)$ matches Lagrange, and add the cubic term using $T = 80^\circ\text{C}$ to find $P_3(50)$.
>
> **Basis.** Both forms evaluate the same unique quadratic on $\{20, 40, 60\}$; the cubic divided-difference term estimates the truncation error of $P_2(50)$.
>
> **Part (a): Quadratic Lagrange at $T = 50^\circ\text{C}$.**
> Basis weights:
> $$L_0(50) = \frac{(50 - 40)(50 - 60)}{(20 - 40)(20 - 60)} = \frac{(10)(-10)}{(-20)(-40)} = -0.125$$
> $$L_1(50) = \frac{(50 - 20)(50 - 60)}{(40 - 20)(40 - 60)} = \frac{(30)(-10)}{(20)(-20)} = 0.750$$
> $$L_2(50) = \frac{(50 - 20)(50 - 40)}{(60 - 20)(60 - 40)} = \frac{(30)(10)}{(40)(20)} = 0.375$$
> Check weight sum: $-0.125 + 0.750 + 0.375 = 1.000$.
> $$P_2(50) = (-0.125)(1.002) + (0.750)(0.653) + (0.375)(0.467) = 0.5396\text{ mPa}\cdot\text{s}$$
>
> **Part (b): Newton divided-difference table.**
> First differences:
> $$f[20, 40] = \frac{0.653 - 1.002}{40 - 20} = -0.017450$$
> $$f[40, 60] = \frac{0.467 - 0.653}{60 - 40} = -0.009300$$
> $$f[60, 80] = \frac{0.355 - 0.467}{80 - 60} = -0.005600$$
> Second differences:
> $$f[20, 40, 60] = \frac{-0.009300 - (-0.017450)}{60 - 20} = 2.0375 \times 10^{-4}$$
> $$f[40, 60, 80] = \frac{-0.005600 - (-0.009300)}{80 - 40} = 9.2500 \times 10^{-5}$$
> Third difference:
> $$f[20, 40, 60, 80] = \frac{9.2500 \times 10^{-5} - 2.0375 \times 10^{-4}}{80 - 20} = -1.8542 \times 10^{-6}$$
>
> Evaluate at $T = 50^\circ\text{C}$:
> $$P_2(50) = 1.002 + (-0.017450)(30) + (2.0375 \times 10^{-4})(30)(10) = 0.5396\text{ mPa}\cdot\text{s}$$
> Cubic correction:
> $$\Delta P_3 = (-1.8542 \times 10^{-6})(30)(10)(-10) = +0.00556\text{ mPa}\cdot\text{s}$$
> $$P_3(50) = 0.53963 + 0.00556 = 0.5452\text{ mPa}\cdot\text{s}$$
> (Standard steam-table viscosity of water at $50^\circ\text{C}$ is $0.547\text{ mPa}\cdot\text{s}$.)
>
> > [!success] Answer
> > $P_2(50) = 0.5396\text{ mPa}\cdot\text{s}$ (identical via Lagrange and Newton); $P_3(50) = 0.5452\text{ mPa}\cdot\text{s}$.

### 4.3 Least-squares regression and model linearization

Given $n$ noisy measurements $(x_i, y_i)$, **ordinary least squares (OLS)** minimizes the sum of squared vertical residuals $S_r = \sum_{i=1}^n (y_i - \hat{y}_i)^2$.

For a straight-line model $\hat{y} = a_0 + a_1 x$, setting $\partial S_r / \partial a_0 = 0$ and $\partial S_r / \partial a_1 = 0$ produces the **normal equations**:

$$a_1 = \frac{n\sum x_i y_i - (\sum x_i)(\sum y_i)}{n\sum x_i^2 - (\sum x_i)^2}, \qquad a_0 = \bar{y} - a_1\bar{x}$$

For any linear-in-parameters model $\hat{y} = c_0 \phi_0(x) + \dots + c_m \phi_m(x)$ (including degree-$m$ polynomials), assemble the $n \times (m+1)$ design matrix $A$ with entries $A_{ij} = \phi_j(x_i)$ and solve the general normal equations:

$$(A^T A)\,\mathbf{c} = A^T \mathbf{y}$$

Goodness of fit is quantified by the **coefficient of determination**:

$$R^2 = \frac{S_t - S_r}{S_t} = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2} \in [0, 1]$$

Nonlinear engineering laws can often be transformed into linear form before fitting:
- **Exponential** ($y = \alpha e^{\beta x}$): take natural logs to get $\ln y = \ln \alpha + \beta x$ (fit $\ln y$ vs. $x$).
- **Power law** ($y = \alpha x^\beta$, such as Nusselt-Reynolds heat-transfer correlations): take logs to get $\ln y = \ln \alpha + \beta \ln x$ (fit $\ln y$ vs. $\ln x$).
- **Saturation-growth** ($y = \frac{\alpha x}{\beta + x}$): invert to get $\frac{1}{y} = \frac{1}{\alpha} + \frac{\beta}{\alpha}\frac{1}{x}$ (fit $1/y$ vs. $1/x$).

> [!tip] Quick fact
> **Lagrange weights sum to 1:** At any evaluation point $x$, the Lagrange basis polynomials satisfy $\sum_{i=0}^n L_i(x) = 1$ identically (because interpolating the constant function $f(x) = 1$ must reproduce $1$ everywhere). Use this as an instant arithmetic check on board exams before multiplying by $y_i$.

> [!example] Worked Example 7. Linear least-squares fit and $R^2$ *(Chapra & Canale, Sec. 17.1)*
> A calibration test records sensor output $y$ against applied load $x$:
>
> | $x$ | $1$ | $2$ | $3$ | $4$ | $5$ |
> |---|---|---|---|---|---|
> | $y$ | $2.1$ | $3.9$ | $6.2$ | $8.1$ | $9.8$ |
>
> Find the least-squares straight line $\hat{y} = a_0 + a_1 x$, predict $\hat{y}(6)$, and compute $R^2$.
>
> **Basis.** Evaluate the five sums for $n = 5$ and substitute into the linear normal equations.
>
> Compute sums:
> $$\sum x_i = 15, \qquad \sum y_i = 30.1, \qquad \sum x_i^2 = 1 + 4 + 9 + 16 + 25 = 55$$
> $$\sum x_i y_i = (1)(2.1) + (2)(3.9) + (3)(6.2) + (4)(8.1) + (5)(9.8) = 109.9$$
>
> Slope and intercept:
> $$a_1 = \frac{5(109.9) - (15)(30.1)}{5(55) - 15^2} = \frac{549.5 - 451.5}{275 - 225} = \frac{98.0}{50} = 1.96$$
> $$a_0 = \frac{30.1}{5} - (1.96)\left(\frac{15}{5}\right) = 6.02 - 5.88 = 0.14$$
> Fitted model: $\hat{y} = 0.14 + 1.96x$. Prediction at $x = 6$: $\hat{y}(6) = 0.14 + 1.96(6) = 11.90$.
>
> Residuals $y_i - \hat{y}_i$ at $x = 1, 2, 3, 4, 5$: $0.00,\; -0.16,\; +0.18,\; +0.12,\; -0.14$.
> $$S_r = 0.00^2 + (-0.16)^2 + 0.18^2 + 0.12^2 + (-0.14)^2 = 0.0920$$
> Total sum of squares around $\bar{y} = 6.02$:
> $$S_t = (-3.92)^2 + (-2.12)^2 + (0.18)^2 + (2.08)^2 + (3.78)^2 = 38.5080$$
> $$R^2 = 1 - \frac{0.0920}{38.5080} = 0.9976$$
>
> > [!success] Answer
> > $\hat{y} = 0.14 + 1.96x$, $\hat{y}(6) = 11.90$, and $R^2 = 0.9976$.

---

## 5. Numerical differentiation and Richardson extrapolation

When displacement, temperature, or pressure is known only at discrete sensor timestamps or grid points, derivatives must be estimated from finite differences. Because dividing noisy differences by small $h$ amplifies measurement noise, choosing a higher-order stencil lets you achieve high accuracy at a comfortable, moderate step size $h$.

### 5.1 Finite-difference stencils from Taylor series

Expanding $f(x_0 + h)$ and $f(x_0 - h)$ around $x_0$:

$$f(x_0 + h) = f(x_0) + h f'(x_0) + \frac{h^2}{2} f''(x_0) + \frac{h^3}{6} f'''(x_0) + \frac{h^4}{24} f^{(4)}(x_0) + \dots$$

$$f(x_0 - h) = f(x_0) - h f'(x_0) + \frac{h^2}{2} f''(x_0) - \frac{h^3}{6} f'''(x_0) + \frac{h^4}{24} f^{(4)}(x_0) - \dots$$

Isolating $f'(x_0)$ from the first expansion alone leaves an $O(h)$ truncation error (forward difference). Subtracting the second expansion from the first cancels the $h^2 f''(x_0)/2$ term automatically and gives the **central difference** with $O(h^2)$ error. Adding the two expansions cancels $f'(x_0)$ and $f'''(x_0)$ and gives the **central second derivative** with $O(h^2)$ error. At domain boundaries where points exist only on one side, combining $f(x_0)$, $f(x_0 + h)$, and $f(x_0 + 2h)$ eliminates the $h^2$ error term to restore $O(h^2)$ accuracy.

| Derivative | Stencil name | Formula | Leading truncation error |
|---|---|---|---|
| $f'(x_0)$ | 2-point forward | $\dfrac{f(x_0 + h) - f(x_0)}{h}$ | $-\dfrac{h}{2}f''(\xi) = O(h)$ |
| $f'(x_0)$ | 2-point backward | $\dfrac{f(x_0) - f(x_0 - h)}{h}$ | $+\dfrac{h}{2}f''(\xi) = O(h)$ |
| $f'(x_0)$ | 2-point central | $\dfrac{f(x_0 + h) - f(x_0 - h)}{2h}$ | $-\dfrac{h^2}{6}f'''(\xi) = O(h^2)$ |
| $f'(x_0)$ | 3-point forward (boundary) | $\dfrac{-3f(x_0) + 4f(x_0 + h) - f(x_0 + 2h)}{2h}$ | $+\dfrac{h^2}{3}f'''(\xi) = O(h^2)$ |
| $f'(x_0)$ | 3-point backward (boundary) | $\dfrac{3f(x_0) - 4f(x_0 - h) + f(x_0 - 2h)}{2h}$ | $+\dfrac{h^2}{3}f'''(\xi) = O(h^2)$ |
| $f''(x_0)$ | 3-point central | $\dfrac{f(x_0 + h) - 2f(x_0) + f(x_0 - h)}{h^2}$ | $-\dfrac{h^2}{12}f^{(4)}(\xi) = O(h^2)$ |

For unevenly spaced nodes $x_0, x_1, x_2$, differentiate the 3-point Lagrange polynomial $P_2(x)$ directly to obtain $f'(x) \approx P_2'(x)$. For 2D and transient PDE finite-difference stencils (5-point Laplace, FTCS, and Crank-Nicolson), see [[Fourier analysis, PDEs & numerical methods]].

### 5.2 Richardson extrapolation

Because the central-difference error expansion contains only even powers of $h$,

$$D(h) = f'(x_0) + c_2 h^2 + c_4 h^4 + O(h^6)$$

evaluating $D$ at both step size $h$ and halved step size $h/2$ gives two equations in the unknown constant $c_2$:

$$D(h/2) = f'(x_0) + \frac{c_2}{4}h^2 + \frac{c_4}{16}h^4 + O(h^6)$$

Multiplying the second equation by $4$, subtracting the first, and dividing by $3$ eliminates $c_2 h^2$ completely and boosts accuracy from $O(h^2)$ to **$O(h^4)$**:

$$D_{\text{Rich}} = \frac{4 D(h/2) - D(h)}{3} = f'(x_0) + O(h^4)$$

More generally, combining any two estimates $D(h)$ and $D(h/2)$ whose leading error is $O(h^p)$ cancels that term via:

$$D_{\text{Rich}} = \frac{2^p D(h/2) - D(h)}{2^p - 1}$$

![[num-methods-05-finite-diff-richardson.webp|480]]
*Log-log absolute error versus step size $h$ for cam follower velocity $s'(1.0)$, showing exact slopes 1, 2, and 4 for forward, central, and Richardson estimates until hitting the double-precision round-off floor.*

> [!example] Worked Example 8. Cam follower velocity and acceleration via finite differences and Richardson extrapolation *(Kinematics application)*
> A high-speed cam follower has displacement $s(t) = 10\sin(0.5t)$ (mm, with $t$ in seconds), sampled every $0.1\text{ s}$:
>
> | $t$ (s) | $0.8$ | $0.9$ | $1.0$ | $1.1$ | $1.2$ |
> |---|---|---|---|---|---|
> | $s(t)$ (mm) | $3.894183$ | $4.349655$ | $4.794255$ | $5.226872$ | $5.646425$ |
>
> (a) Estimate the velocity $v(1.0) = s'(1.0)$ using forward difference ($h = 0.2$), central difference ($h = 0.2$ and $h = 0.1$), and Richardson extrapolation. Compare against the exact value $5\cos(0.5) = 4.387913\text{ mm/s}$.
> (b) Estimate the boundary velocity $v(0.8)$ using the 3-point forward difference ($h = 0.1$).
> (c) Estimate the acceleration $a(1.0) = s''(1.0)$ using the central second difference ($h = 0.1$).
>
> **Basis.** Apply the stencils from Section 5.1 and combine $D_{\text{cen}}(0.2)$ and $D_{\text{cen}}(0.1)$ with the $O(h^2)$ Richardson formula $(4D(h/2) - D(h))/3$.
>
> **Part (a): Velocity at $t = 1.0\text{ s}$.**
> Forward difference ($h = 0.2\text{ s}$):
> $$D_{\text{fwd}}(0.2) = \frac{5.646425 - 4.794255}{0.2} = 4.26085\text{ mm/s} \quad (|E_t| = 0.1271\text{ mm/s})$$
> Central difference ($h = 0.2\text{ s}$):
> $$D_{\text{cen}}(0.2) = \frac{5.646425 - 3.894183}{2(0.2)} = 4.380605\text{ mm/s} \quad (|E_t| = 7.31 \times 10^{-3}\text{ mm/s})$$
> Central difference ($h = 0.1\text{ s}$):
> $$D_{\text{cen}}(0.1) = \frac{5.226872 - 4.349655}{2(0.1)} = 4.386085\text{ mm/s} \quad (|E_t| = 1.83 \times 10^{-3}\text{ mm/s})$$
> Halving $h$ cut the central error by a factor of $4$, which matches the $O(h^2)$ error law.
>
> Richardson extrapolation:
> $$D_{\text{Rich}} = \frac{4(4.386085) - 4.380605}{3} = 4.387912\text{ mm/s} \quad (|E_t| = 9.1 \times 10^{-7}\text{ mm/s})$$
>
> **Part (b): Boundary velocity at $t = 0.8\text{ s}$ ($h = 0.1\text{ s}$).**
> $$v(0.8) \approx \frac{-3(3.894183) + 4(4.349655) - 4.794255}{2(0.1)} = \frac{0.921816}{0.2} = 4.6091\text{ mm/s}$$
> (Exact $5\cos(0.4) = 4.6053\text{ mm/s}$, error $3.8 \times 10^{-3}\text{ mm/s}$.)
>
> **Part (c): Acceleration at $t = 1.0\text{ s}$ ($h = 0.1\text{ s}$).**
> $$a(1.0) \approx \frac{5.226872 - 2(4.794255) + 4.349655}{(0.1)^2} = \frac{-0.011983}{0.01} = -1.1983\text{ mm/s}^2$$
> (Exact $-2.5\sin(0.5) = -1.1986\text{ mm/s}^2$, error $2.5 \times 10^{-4}\text{ mm/s}^2$.)
>
> > [!success] Answer
> > (a) Forward $4.2609$, Central($0.2$) $4.3806$, Central($0.1$) $4.3861$, Richardson $4.387912\text{ mm/s}$ (error $9.1 \times 10^{-7}\text{ mm/s}$).
> > (b) Boundary $v(0.8) = 4.6091\text{ mm/s}$. (c) Acceleration $a(1.0) = -1.1983\text{ mm/s}^2$.

---

## 6. Numerical quadrature: Newton-Cotes, Romberg, and Gauss-Legendre

Numerical integration (quadrature) approximates $I = \int_a^b f(x)\,dx$ as a weighted sum $\sum w_i f(x_i)$. Basic composite Trapezoidal and Simpson error bounds are introduced in [[Techniques of Integration]]; here we unify the Newton-Cotes family for both uniform and irregular grids, build **Romberg integration** via recursive Richardson extrapolation, and derive **Gauss-Legendre quadrature**, which doubles the polynomial exactness by freeing the sample nodes.

### 6.1 Composite Newton-Cotes rules and unequal spacing

Divide $[a, b]$ into $n$ uniform panels of width $h = (b - a)/n$ with nodes $x_i = a + ih$ and $y_i = f(x_i)$:

- **Composite Trapezoidal rule** (any integer $n \ge 1$, weights $1, 2, 2, \dots, 2, 1$):
$$I_T = \frac{h}{2}\left(y_0 + 2\sum_{i=1}^{n-1} y_i + y_n\right), \qquad E_T = -\frac{(b-a)h^2}{12}f''(\xi) = O(h^2)$$
- **Composite Simpson's 1/3 rule** ($n$ **even**, weights $1, 4, 2, 4, \dots, 4, 1$):
$$I_{S1/3} = \frac{h}{3}\left(y_0 + 4\sum_{\text{odd } i} y_i + 2\sum_{\text{even } i \neq 0, n} y_i + y_n\right), \qquad E_{S1/3} = -\frac{(b-a)h^4}{180}f^{(4)}(\xi) = O(h^4)$$
- **Composite Simpson's 3/8 rule** ($n$ a **multiple of 3**, weights $1, 3, 3, 2, 3, 3, \dots, 1$):
$$I_{S3/8} = \frac{3h}{8}\left(y_0 + 3y_1 + 3y_2 + 2y_3 + \dots + y_n\right), \qquad E_{S3/8} = -\frac{(b-a)h^4}{80}f^{(4)}(\xi) = O(h^4)$$

Notice two practical facts. First, Simpson's 1/3 integrates cubic polynomials **exactly** even though it fits a parabola on each pair of panels (its error depends on $f^{(4)}$). Second, when a uniform table has an **odd** number of segments $n \ge 5$ (such as $n = 5$), apply Simpson's 1/3 to the first $n - 3$ panels and Simpson's 3/8 to the last 3 panels so the entire integral stays $O(h^4)$ accurate. When laboratory data have **unequal spacing** ($h_i = x_{i+1} - x_i$), apply the single-panel trapezoid to each segment:

$$I_{\text{unequal}} = \sum_{i=0}^{n-1} \frac{h_i}{2}\left(y_i + y_{i+1}\right)$$

### 6.2 Romberg integration

The Euler-Maclaurin expansion proves that the Composite Trapezoidal error contains only even powers of $h$: $I_T(h) = I + c_2 h^2 + c_4 h^4 + c_6 h^6 + \dots$. **Romberg integration** computes a first column of Trapezoidal estimates $R_{k,1}$ with $n = 1, 2, 4, 8, \dots$ panels (halving $h$ each row, reusing all previous function evaluations) and applies Richardson extrapolation recursively across columns:

$$R_{k,j} = \frac{4^{j-1} R_{k,j-1} - R_{k-1,j-1}}{4^{j-1} - 1} \qquad (j = 2, 3, \dots, k)$$

Each column eliminates the next even power of $h$: column 1 ($R_{k,1}$) is Trapezoidal $O(h^2)$; column 2 ($R_{k,2} = \frac{4R_{k,1} - R_{k-1,1}}{3}$) is algebraically identical to Composite Simpson's 1/3 $O(h^4)$; column 3 ($R_{k,3} = \frac{16R_{k,2} - R_{k-1,2}}{15}$) is Boole's rule $O(h^6)$.

> [!example] Worked Example 9. Isothermal expansion work via Trapezoidal, Simpson's 1/3, and Romberg integration *(Thermodynamics application)*
> An ideal gas expands isothermally from $V_1 = 1.0\text{ m}^3$ to $V_2 = 3.0\text{ m}^3$ along $p(V) = 200/V$ (kPa). The boundary work is $W = \int_1^3 \frac{200}{V}\,dV = 200\ln 3 = 219.7225\text{ kJ}$.
> Compute the Romberg table through $n = 4$ panels ($R_{3,3}$) and compare the errors of Trapezoidal ($n = 4$), Simpson's 1/3 ($n = 4$), and Romberg $R_{3,3}$.
>
> **Basis.** Evaluate $p(V) = 200/V$ at $V = 1.0, 1.5, 2.0, 2.5, 3.0\text{ m}^3$: $200.000,\; 133.333,\; 100.000,\; 80.000,\; 66.667\text{ kPa}$.
>
> **Column 1: Trapezoidal estimates ($O(h^2)$).**
> - $n = 1$ ($h = 2.0$): $R_{1,1} = \frac{2.0}{2}(200 + 66.6667) = 266.6667\text{ kJ}$.
> - $n = 2$ ($h = 1.0$): $R_{2,1} = \frac{1.0}{2}(200 + 2(100) + 66.6667) = 233.3333\text{ kJ}$.
> - $n = 4$ ($h = 0.5$): $R_{3,1} = \frac{0.5}{2}(200 + 2(133.3333 + 100 + 80) + 66.6667) = 223.3333\text{ kJ}$ (error $3.6109\text{ kJ}$).
>
> **Column 2: Simpson's 1/3 level ($O(h^4)$).**
> $$R_{2,2} = \frac{4(233.3333) - 266.6667}{3} = 222.2222\text{ kJ}$$
> $$R_{3,2} = \frac{4(223.3333) - 233.3333}{3} = 220.0000\text{ kJ} \quad (\text{error } 0.2775\text{ kJ})$$
>
> **Column 3: Romberg $O(h^6)$ level.**
> $$R_{3,3} = \frac{16(220.0000) - 222.2222}{15} = 219.8519\text{ kJ} \quad (\text{error } 0.1294\text{ kJ})$$
>
> Using the exact same 5 function evaluations, Romberg $R_{3,3}$ cuts the Trapezoidal error by a factor of $28$ and beats an 8-panel (9-evaluation) Trapezoidal sum ($220.6421\text{ kJ}$).
>
> > [!success] Answer
> > Trapezoidal ($n = 4$): $223.3333\text{ kJ}$ ($1.64\%$ error). Simpson's 1/3 ($n = 4$): $220.0000\text{ kJ}$ ($0.126\%$ error). Romberg $R_{3,3}$: $219.8519\text{ kJ}$ ($0.059\%$ error).

### 6.3 Gauss-Legendre quadrature

Newton-Cotes formulas fix the sample nodes at equally spaced points (including endpoints) and tune only the $n$ weights, achieving polynomial exactness up to degree $n - 1$ (or $n$ for odd $n$ by symmetry). **Gauss-Legendre quadrature** treats both the $n$ nodes $t_i$ and the $n$ weights $w_i$ as free unknowns ($2n$ degrees of freedom) and integrates **every polynomial up to degree $2n - 1$ exactly**. The optimal nodes $t_i \in (-1, 1)$ are the roots of the $n$-th Legendre polynomial $P_n(t)$.

> [!info] Gauss-Legendre quadrature with interval mapping
> To integrate over an arbitrary finite interval $[a, b]$, map $x \in [a, b]$ linearly onto $t \in [-1, 1]$:
>
> $$x(t) = \frac{b - a}{2}\,t + \frac{a + b}{2}, \qquad dx = \frac{b - a}{2}\,dt$$
>
> $$\int_a^b f(x)\,dx \approx \frac{b - a}{2}\sum_{i=1}^{n} w_i\,f\!\left(\frac{b - a}{2}\,t_i + \frac{a + b}{2}\right)$$
>
> | Points $n$ | Exact up to degree | Nodes $t_i$ | Weights $w_i$ |
> |---|---|---|---|
> | $2$ | $3$ (cubic) | $\pm \dfrac{1}{\sqrt{3}} \approx \pm 0.57735027$ | $1,\; 1$ |
> | $3$ | $5$ (quintic) | $0,\; \pm\sqrt{\dfrac{3}{5}} \approx \pm 0.77459667$ | $\dfrac{8}{9},\; \dfrac{5}{9},\; \dfrac{5}{9}$ |

Because Gauss-Legendre nodes lie strictly inside $(a, b)$, it also handles integrands with weak endpoint singularities (like $1/\sqrt{x}$ at $x = 0$) where closed Newton-Cotes rules divide by zero. Its only drawback is that you must be able to evaluate $f(x)$ at irrational interior points; for fixed equally spaced laboratory tables, use Newton-Cotes instead.

![[num-methods-06-quadrature-comparison.webp|480]]
*Left: isothermal work $p(V) = 200/V$ comparing 2-panel Trapezoidal chords against 2-point Gauss-Legendre sample nodes. Right: absolute error versus number of function evaluations for Trapezoidal, Simpson's 1/3, Romberg, and Gauss-Legendre.*

> [!tip] Quick fact
> **Gauss-Legendre weight sum:** For any $n$-point Gauss-Legendre rule on $[-1, 1]$, the weights sum to the interval length: $\sum_{i=1}^n w_i = 2$. Check $1 + 1 = 2$ (2-point) and $\frac{5}{9} + \frac{8}{9} + \frac{5}{9} = \frac{18}{9} = 2$ (3-point).

> [!example] Worked Example 10. 2-point and 3-point Gauss-Legendre quadrature *(Comparison with WE 9)*
> Re-evaluate the isothermal expansion work $W = \int_1^3 \frac{200}{V}\,dV$ (exact $219.7225\text{ kJ}$) using (a) 2-point and (b) 3-point Gauss-Legendre quadrature.
>
> **Basis.** Map $[1, 3]$ to $[-1, 1]$: $\frac{b - a}{2} = \frac{3 - 1}{2} = 1$, $\frac{a + b}{2} = \frac{1 + 3}{2} = 2$, so $V(t) = t + 2$ and $dV = 1\,dt$.
>
> **Part (a): 2-point Gauss-Legendre.**
> Sample nodes: $V_1 = 2 - 1/\sqrt{3} = 1.422650\text{ m}^3$, $V_2 = 2 + 1/\sqrt{3} = 2.577350\text{ m}^3$.
> Integrand values:
> $$p(V_1) = \frac{200}{1.422650} = 140.5827\text{ kPa}, \qquad p(V_2) = \frac{200}{2.577350} = 77.5991\text{ kPa}$$
> Weighted sum ($w_1 = w_2 = 1$, Jacobian $= 1$):
> $$W_{\text{GL2}} = (1)\big[(1)(140.5827) + (1)(77.5991)\big] = 218.1818\text{ kJ} \quad (\text{error } 1.5406\text{ kJ},\; 0.70\%)$$
>
> **Part (b): 3-point Gauss-Legendre.**
> Sample nodes: $V_1 = 2 - \sqrt{3/5} = 1.225403\text{ m}^3$, $V_2 = 2.0\text{ m}^3$, $V_3 = 2 + \sqrt{3/5} = 2.774597\text{ m}^3$.
> Integrand values:
> $$p(V_1) = 163.2116\text{ kPa}, \qquad p(V_2) = 100.0000\text{ kPa}, \qquad p(V_3) = 72.0825\text{ kPa}$$
> Weighted sum:
> $$W_{\text{GL3}} = (1)\left[\frac{5}{9}(163.2116) + \frac{8}{9}(100.0000) + \frac{5}{9}(72.0825)\right] = 219.6078\text{ kJ}$$
> Absolute error is $0.1146\text{ kJ}$ ($0.052\%$) using only **3** function evaluations. That beats both 5-evaluation Romberg ($0.1294\text{ kJ}$) and 9-evaluation Trapezoidal ($0.9197\text{ kJ}$).
>
> > [!success] Answer
> > (a) 2-point Gauss-Legendre: $218.1818\text{ kJ}$ ($0.70\%$ error).
> > (b) 3-point Gauss-Legendre: $219.6078\text{ kJ}$ ($0.052\%$ error).

---

## Self-Check Questions

> [!question]- 1. Minimum Bisection iterations (Section 2.1)
> What is the minimum number of Bisection iterations needed to reduce an initial bracket $[1, 5]$ to a width of at most $0.005$?
>
> > [!success]- Answer
> > $n \ge \lceil \log_2((5 - 1)/0.005) \rceil = \lceil \log_2(800) \rceil = \lceil 9.644 \rceil = \mathbf{10}$ iterations.

> [!question]- 2. Fixed-point convergence test (Section 2.2)
> Does the fixed-point iteration $x_{k+1} = \cos(x_k)$ converge locally near its root $r \approx 0.7391$?
>
> > [!success]- Answer
> > Yes. Here $g(x) = \cos x$, so $|g'(r)| = |-\sin(0.7391)| = 0.6736 < 1$. This satisfies the local contraction condition.

> [!question]- 3. Matrix condition number in the infinity norm (Section 1.3)
> Compute $\kappa_\infty(A)$ for the diagonal matrix $A = \text{diag}(100,\; 0.5)$.
>
> > [!success]- Answer
> > $A^{-1} = \text{diag}(0.01,\; 2)$, so $\|A\|_\infty = 100$ and $\|A^{-1}\|_\infty = 2$. Therefore $\kappa_\infty(A) = (100)(2) = \mathbf{200}$.

> [!question]- 4. Partial pivoting necessity (Section 3.1)
> Why should row 1 and row 2 be swapped before eliminating $\begin{bmatrix} 0.0001 & 1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ in 3-digit arithmetic?
>
> > [!success]- Answer
> > Without pivoting, the multiplier is $1 / 0.0001 = 10^4$, which wipes out the smaller $1$ and $2$ entries in row 2 during 3-digit rounding and gives $x_1 = 0$ instead of the true $x_1 \approx 1.0001$, $x_2 \approx 0.9999$. Swapping rows gives a multiplier of $0.0001$ and preserves full accuracy.

> [!question]- 5. Lagrange interpolation check (Section 4.1)
> Given $(10, 42)$ and $(30, 126)$, use Lagrange weights to estimate $y(15)$.
>
> > [!success]- Answer
> > $L_0(15) = \frac{15 - 30}{10 - 30} = 0.75$, $L_1(15) = \frac{15 - 10}{30 - 10} = 0.25$ (sum $= 1$). Thus $y(15) = 0.75(42) + 0.25(126) = \mathbf{63}$.

> [!question]- 6. Richardson extrapolation (Section 5.2)
> A central-difference $O(h^2)$ estimate gives $D(h) = 1.96$ and $D(h/2) = 1.99$. Compute the $O(h^4)$ Richardson-extrapolated value.
>
> > [!success]- Answer
> > $D_{\text{Rich}} = \frac{4(1.99) - 1.96}{3} = \frac{6.00}{3} = \mathbf{2.00}$.

> [!question]- 7. Composite Simpson's 1/3 exactness (Section 6.1)
> Apply Composite Simpson's 1/3 with $n = 4$ on $[0, 4]$ to $y = [1, 4, 9, 16, 25]$ (from $f(x) = (x+1)^2$). How does it compare to the exact integral?
>
> > [!success]- Answer
> > With $h = 1$: $I_{S1/3} = \frac{1}{3}[1 + 4(4) + 2(9) + 4(16) + 25] = \frac{124}{3} = \mathbf{41.3333}$, which is **exact** because $f(x)$ is quadratic (degree $\le 3$).

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Recognize the method family from the prompt wording.**
   - *"Minimum iterations to guarantee tolerance $\varepsilon$"* $\implies$ **Bisection formula** $n = \lceil \ln((b-a)/\varepsilon)/\ln 2 \rceil$ (takes 15 seconds on a scientific calculator).
   - *"After 2 iterations starting from $x_0$"* with an explicit $f(x)$ $\implies$ **Newton-Raphson** $x_{k+1} = x_k - f(x_k)/f'(x_k)$. Store the current $x_k$ in calculator `ANS` and type `ANS - f(ANS)/f'(ANS)` so each press of `=` executes a full iteration with zero transcription error.
   - *"Will Gauss-Seidel / Jacobi converge?"* $\implies$ check **strict diagonal dominance** first; if not dominant, see if swapping rows makes it dominant.
2. **Choose the right interpolation or fitting tool.**
   - Exact table lookup with 2 or 3 points $\implies$ **Lagrange** (verify $\sum L_i = 1$).
   - Asked for a divided-difference table or asked to upgrade quadratic to cubic $\implies$ **Newton divided differences**.
   - Asked for "best-fit line", "regression", or $R^2$ $\implies$ **Calculator `STAT` linear regression mode (`A + BX`)** directly outputs $a_0$, $a_1$, and $r$ (square $r$ to get $R^2$).
3. **Verify quadrature segment parity before summing.**
   - Even $n$ (3, 5, 7, ... data points) $\implies$ **Simpson's 1/3** with pattern `1, 4, 2, 4, ..., 4, 1` and factor $h/3$.
   - Multiple of 3 ($n = 3, 6, \dots$) $\implies$ **Simpson's 3/8** with pattern `1, 3, 3, 2, ..., 1` and factor $3h/8$.
   - Arbitrary $[a, b]$ with 2-point or 3-point **Gauss-Legendre** $\implies$ never forget the outer Jacobian factor $(b - a)/2$ when mapping from $[-1, 1]$.
4. **Always run a 5-second sanity check.**
   - Every root iterate $x_k$ should make $|f(x_k)|$ shrink sharply; every Lagrange sum should have $\sum L_i = 1$; every quadrature estimate must lie between $(b-a)\min f$ and $(b-a)\max f$.

---

## Appendix A. Formula sheet

### Error analysis and conditioning
| Quantity | Formula | Notes |
|---|---|---|
| Machine epsilon (IEEE 754 double) | $\varepsilon_{\text{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$ | 15-17 decimal digits |
| Approximate relative error | $\varepsilon_a = \left\|\frac{x_{k+1} - x_k}{x_{k+1}}\right\| \times 100\%$ | Stop when $\varepsilon_a < 0.5 \times 10^{2-n}\%$ |
| Matrix infinity norm | $\|A\|_\infty = \max_i \sum_j \|a_{ij}\|$ | Max absolute row sum |
| Condition number | $\kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$ | $\kappa \approx 10^k \implies$ up to $k$ digits lost |

### Root-finding and linear systems
| Method | Formula | Convergence / Cost |
|---|---|---|
| Bisection bound | $n \ge \lceil \log_2((b-a)/\varepsilon) \rceil$ | Linear ($p = 1$), guaranteed |
| Newton-Raphson (1D) | $x_{k+1} = x_k - f(x_k)/f'(x_k)$ | Quadratic ($p = 2$) for simple roots |
| Modified Newton (multiplicity $m$) | $x_{k+1} = x_k - m\,f(x_k)/f'(x_k)$ | Restores $p = 2$ at multiple roots |
| Secant | $x_{k+1} = x_k - \frac{f(x_k)(x_k - x_{k-1})}{f(x_k) - f(x_{k-1})}$ | Superlinear ($p \approx 1.618$) |
| Newton-Raphson (system) | $J(\mathbf{x}_k)\,\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k)$ | $J_{ij} = \partial F_i / \partial x_j$ |
| Direct solvers | LU: $\frac{2}{3}n^3$; Cholesky: $\frac{1}{3}n^3$; Thomas: $O(n)$ | Partial pivoting keeps $\|m_{ik}\| \le 1$ |
| Iterative convergence | $\rho(T) < 1$ (necessary & sufficient) | Strict diagonal dominance is sufficient |
| Rayleigh quotient | $R(\mathbf{v}) = \frac{\mathbf{v}^T A \mathbf{v}}{\mathbf{v}^T \mathbf{v}}$ | Doubles eigenvalue accuracy for symmetric $A$ |

### Interpolation, regression, differentiation, and quadrature
| Method | Formula | Error / Exactness |
|---|---|---|
| Lagrange polynomial | $P_n(x) = \sum y_i \prod_{j\neq i}\frac{x - x_j}{x_i - x_j}$ | $\sum L_i(x) = 1$ |
| Linear normal equations | $a_1 = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - (\sum x_i)^2}$, $a_0 = \bar{y} - a_1\bar{x}$ | $R^2 = 1 - S_r / S_t$ |
| Central first & second derivatives | $f'_0 \approx \frac{f_1 - f_{-1}}{2h}$, $f''_0 \approx \frac{f_1 - 2f_0 + f_{-1}}{h^2}$ | $O(h^2)$ |
| Richardson extrapolation ($O(h^2)$) | $D_{\text{Rich}} = \frac{4 D(h/2) - D(h)}{3}$ | Boosts $O(h^2) \to O(h^4)$ |
| Composite Trapezoidal | $\frac{h}{2}(y_0 + 2\sum_{1}^{n-1} y_i + y_n)$ | $O(h^2)$, any $n$ |
| Composite Simpson's 1/3 | $\frac{h}{3}(y_0 + 4\sum_{\text{odd}} y_i + 2\sum_{\text{even}} y_i + y_n)$ | $O(h^4)$, even $n$, exact for degree $\le 3$ |
| Romberg recursion | $R_{k,j} = \frac{4^{j-1}R_{k,j-1} - R_{k-1,j-1}}{4^{j-1} - 1}$ | $O(h^{2j})$ |
| Gauss-Legendre on $[a, b]$ | $\frac{b-a}{2}\sum_{i=1}^n w_i f\!\left(\frac{b-a}{2}t_i + \frac{a+b}{2}\right)$ | Exact for polynomial degree $\le 2n - 1$ |

---

## Appendix B. Board traps

1. **Confusing number of data points with number of segments $n$.** A table with $5$ points has $n = 4$ segments, not $5$. Simpson's 1/3 requires an **even number of segments** (an **odd** number of points).
2. **Forgetting radians in trigonometric root-finding and differentiation.** Calculators left in `DEG` mode destroy every Newton-Raphson derivative $\frac{d}{dx}\sin x = \cos x$ and every finite-difference check on $\sin(0.5t)$.
3. **Dropping the Jacobian factor $(b - a)/2$ in Gauss-Legendre quadrature.** Mapping $[a, b]$ to $[-1, 1]$ requires both shifting the argument $x(t)$ and multiplying the final weighted sum by $(b - a)/2$.
4. **Assuming $\varepsilon_a < \varepsilon_s$ guarantees $\varepsilon_t < \varepsilon_s$.** For slowly converging iterations (like standard Newton on a multiple root or Gauss-Seidel with $\rho \approx 0.99$), consecutive iterates change very little even while the answer is still far from the true solution.
5. **Running Gauss-Seidel on an unordered system.** A matrix that fails diagonal dominance as written often becomes strictly diagonally dominant after swapping two rows; always check row order before declaring divergence.
6. **Using Simpson's 1/3 on unequally spaced data.** Simpson's 1/3 assumes constant panel width $h$. For irregular spacing, use the unequal-spacing trapezoidal rule or fit a cubic spline first.
7. **Extrapolating a high-degree interpolating polynomial outside the data range.** Even well-behaved polynomials diverge rapidly outside $[x_0, x_n]$; never use Lagrange or Newton interpolation to predict far past the endpoints.
8. **Confusing the $1$s and $2$s in Simpson's 1/3 weights.** Interior odd indices ($y_1, y_3, \dots$) get weight $4$; interior even indices ($y_2, y_4, \dots$) get weight $2$; endpoints ($y_0, y_n$) get weight $1$.

---

## Appendix C. Source index

### Primary collegiate references and vault coherence
| Source | Coverage | Pack section |
|---|---|---|
| Chapra & Canale, *Numerical Methods for Engineers* (7th ed., 2015), Ch. 3-4 (pp. 54-112) | Floating-point arithmetic, machine epsilon, truncation vs. round-off error, conditioning | Section 1 (Worked Example 1) |
| Chapra & Canale, Ch. 5-6 (pp. 123-173); Kreyszig (10th ed.), Sec. 19.2 (pp. 792-802) | Bisection, False Position, Fixed-Point, Newton-Raphson, Secant, Brent, multivariable Newton | Section 2 (Worked Examples 2 and 3) |
| Chapra & Canale, Ch. 9-11, 27 (pp. 247-318); Holman, Sec. 3-5 (pp. 77-102); Kreyszig, Ch. 20 | Partial pivoting, LU, Cholesky, Thomas, Jacobi, Gauss-Seidel, SOR, Power Method, Rayleigh quotient | Section 3 (Worked Examples 4 and 5) |
| Chapra & Canale, Ch. 17-18 (pp. 463-536); Kreyszig, Sec. 19.3-19.4 (pp. 803-825) | Lagrange, Newton divided differences, Runge phenomenon, Chebyshev nodes, cubic splines, least squares | Section 4 (Worked Examples 6 and 7) |
| Chapra & Canale, Ch. 21-23 (pp. 605-680); Kreyszig, Sec. 19.5 (pp. 826-838) | Finite differences, Richardson extrapolation, Newton-Cotes, Romberg, Gauss-Legendre quadrature | Sections 5 and 6 (Worked Examples 8, 9, and 10) |
| Vault prerequisites: [[Differentials, Newton-Raphson and Indeterminate Forms]], [[Techniques of Integration]], [[Fourier analysis, PDEs & numerical methods]], [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]] | Notation continuity, introductory Newton-Raphson and composite quadrature, PDE stencils, matrix algebra | Cross-linked throughout |

### Figure inventory (`Images/`)
| Figure file | Pack section | Basis / description |
|---|---|---|
| `num-methods-01-error-tradeoff.webp` | Section 1.1 | Truncation vs. round-off error U-curve for forward $O(h)$ and central $O(h^2)$ differences in IEEE 754 double precision |
| `num-methods-02-root-methods.webp` | Section 2.2 | Colebrook-White root geometry (Bisection vs. Newton tangent) and log-scale convergence order comparison |
| `num-methods-03-linear-solvers.webp` | Section 3.3 | Iterative solver error decay (Jacobi, Gauss-Seidel, SOR) and Power Method vs. Rayleigh quotient convergence |
| `num-methods-04-interpolation-spline.webp` | Section 4.2 | Runge's phenomenon on $1/(1+25x^2)$ vs. natural cubic spline, plus linear least-squares fit and residuals |
| `num-methods-05-finite-diff-richardson.webp` | Section 5.2 | Log-log error decay of forward $O(h)$, central $O(h^2)$, and Richardson $O(h^4)$ cam velocity estimates |
| `num-methods-06-quadrature-comparison.webp` | Section 6.3 | Isothermal work $p(V)=200/V$ Trapezoidal vs. 2-point Gauss nodes and quadrature error vs. function evaluations |
