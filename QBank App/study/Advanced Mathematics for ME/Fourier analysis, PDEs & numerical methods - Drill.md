---
type: drill-set
generated: drill_to_md
drill: amath-fourier-analysis-pdes-and-numerical
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Fourier analysis, PDEs & numerical methods"
companion: "[[Fourier analysis, PDEs & numerical methods - Reviewer]]"
tags:
  - drill
---
# Fourier analysis, PDEs & numerical methods - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fourier analysis, PDEs & numerical methods - Reviewer]].

## Formulas from memory

> [!question]- FPN1F1. Real Fourier series and Euler-Fourier coefficient formulas on $[-L, L]$ (period $2L$)
> $$f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty}\left[a_n\cos\left(\frac{n\pi x}{L}\right) + b_n\sin\left(\frac{n\pi x}{L}\right)\right]$$ with $a_n = \frac{1}{L}\int_{-L}^L f(x)\cos\left(\frac{n\pi x}{L}\right)dx$ (including $n=0$) and $b_n = \frac{1}{L}\int_{-L}^L f(x)\sin\left(\frac{n\pi x}{L}\right)dx$.

> [!question]- FPN1F2. Complex Fourier series, coefficient $c_n$, and relation to real coefficients $a_n, b_n$
> $$f(x) \sim \sum_{n=-\infty}^{\infty} c_n e^{in\pi x/L}, \qquad c_n = \frac{1}{2L}\int_{-L}^{L} f(x)e^{-in\pi x/L}\,dx$$ with $c_0 = a_0/2$ and $c_n = \frac{1}{2}(a_n - ib_n)$ for $n \ge 1$.

> [!question]- FPN1F3. Parseval's identity for a periodic function on $[-L, L]$
> $$\frac{1}{2L}\int_{-L}^{L} |f(x)|^2\,dx = \sum_{n=-\infty}^{\infty} |c_n|^2 = \left(\frac{a_0}{2}\right)^2 + \frac{1}{2}\sum_{n=1}^{\infty}(a_n^2 + b_n^2)$$ which equates average time-domain power to total harmonic power.

> [!question]- FPN1F4. Continuous Fourier Transform pair (non-unitary angular frequency $\omega$ convention)
> $$\hat{f}(\omega) = \int_{-\infty}^{\infty} f(t)e^{-i\omega t}\,dt, \qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} \hat{f}(\omega)e^{i\omega t}\,d\omega$$

> [!question]- FPN1F5. $N$-point Discrete Fourier Transform (DFT) and frequency resolution $\Delta f$
> $$X[k] = \sum_{n=0}^{N-1} x[n]e^{-i2\pi kn/N}, \qquad x[n] = \frac{1}{N}\sum_{k=0}^{N-1} X[k]e^{i2\pi kn/N}$$ with frequency resolution $\Delta f = f_s / N = 1/T_{\text{record}}$ (Hz) and FFT cost $O(N\log_2 N)$.

> [!question]- FPN1F6. Unilateral Z-transform definition and Final Value Theorem for a discrete-time signal $y[n]$
> $$X(z) = \sum_{n=0}^{\infty} x[n]z^{-n}, \qquad \lim_{n\to\infty} y[n] = \lim_{z\to 1}\frac{z - 1}{z}Y(z)$$ valid when all poles of $(1 - z^{-1})Y(z)$ lie strictly inside the unit circle $|z| < 1$.

> [!question]- FPN1F7. Discriminant classification rule for $Au_{xx} + Bu_{xy} + Cu_{yy} + \dots = 0$
> $$\Delta = B^2 - 4AC$$ $\Delta < 0$ is elliptic (Laplace), $\Delta = 0$ is parabolic (heat), and $\Delta > 0$ is hyperbolic (wave).

> [!question]- FPN1F8. 1D heat equation separation-of-variables solution on $[0, L]$ with zero Dirichlet ends
> $$u(x, t) = \sum_{n=1}^{\infty} a_n e^{-(n\pi/L)^2\kappa t}\sin\left(\frac{n\pi x}{L}\right)$$ where $\kappa = k/(\rho c_p)$ in $\text{m}^2/\text{s}$ and $a_n = \frac{2}{L}\int_0^L f(x)\sin(n\pi x/L)\,dx$.

> [!question]- FPN1F9. 1D wave equation fixed-end solution, natural frequencies, and D'Alembert's formula
> $$u(x,t) = \sum_{n=1}^{\infty}\left[a_n\cos\left(\frac{n\pi ct}{L}\right) + b_n\sin\left(\frac{n\pi ct}{L}\right)\right]\sin\left(\frac{n\pi x}{L}\right)$$ with $\omega_n = n\pi c/L$ and $T_1 = 2L/c$; on an infinite string, $u(x,t) = \frac{1}{2}[f(x-ct)+f(x+ct)] + \frac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$.

> [!question]- FPN1F10. Interior Laplace solution on a circular disk of radius $R$ with boundary data $u(R, \theta)$
> $$u(r, \theta) = \frac{a_0}{2} + \sum_{n=1}^{\infty}\left(\frac{r}{R}\right)^n(a_n\cos n\theta + b_n\sin n\theta)$$ with center value $u(0, \theta) = a_0/2$ (average of boundary values).

> [!question]- FPN1F11. Bisection step bound, Newton-Raphson update, and Secant Method update
> Bisection: $n \ge \lceil\log_2((b-a)/\varepsilon)\rceil$. Newton-Raphson: $x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$. Secant: $x_{k+1} = x_k - \frac{f(x_k)(x_k - x_{k-1})}{f(x_k) - f(x_{k-1})}$.

> [!question]- FPN1F12. Composite Trapezoidal, Composite Simpson's 1/3, Richardson/Romberg, and 1D FTCS / CFL stability bounds
> Trapezoidal: $I_T = \frac{h}{2}[y_0 + 2\sum_{i=1}^{n-1} y_i + y_n]$. Simpson's 1/3 (even $n$): $I_{S1/3} = \frac{h}{3}[y_0 + 4\sum_{\text{odd}} y_i + 2\sum_{\text{even}} y_i + y_n]$. Romberg: $R = \frac{4I(h/2) - I(h)}{3}$. Explicit 1D heat FTCS requires $r = \kappa\Delta t/(\Delta x)^2 \le 1/2$; 1D wave CFL requires $C = c\Delta t/\Delta x \le 1$.


## Problems with fresh numbers

### FPN1P1

A periodic function with period $2L$ ($L = 3$) is defined on $[-3, 3)$ by $f(x) = 2$ for $-3 < x < 0$ and $f(x) = 3(x/3)$ for $0 \le x < 3$.

> [!question]- Part 1. Find the constant (DC average) term $a_0/2$ of its real Fourier series.
> **Hint**
>
> $a_0/2 = \frac{1}{2L}\int_{-L}^{L} f(x)\,dx = \frac{1}{2L}\left[AL + \frac{BL}{2}\right]$
>
> **Work**
>
> $a_0/2 = \frac{1}{2(3)}\left[(2)(3) + \frac{(3)(3)}{2}\right] = \frac{ 2 }{2} + \frac{ 3 }{4} = 1.7500$
>
> **Answer:** $a_0/2 = 1.7500$

> [!question]- Part 2. By Dirichlet's theorem, what value does the Fourier series converge to at the jump $x = 0$?
> **Hint**
>
> $f_{\text{FS}}(0) = \frac{1}{2}[f(0^-) + f(0^+)]$
>
> **Work**
>
> $f(0^-) = 2$ and $f(0^+) = 0$, so $f_{\text{FS}}(0) = \frac{1}{2}(2 + 0) = 1.0000$
>
> **Answer:** $f_FS(0) = 1.0000$

> [!question]- Part 3. Find the first cosine coefficient $a_1$ (include the sign).
> **Hint**
>
> $a_1 = \frac{1}{L}\left[\int_{-L}^0 A\cos(\pi x/L)\,dx + \int_0^L \frac{B}{L}x\cos(\pi x/L)\,dx\right] = \frac{-2B}{\pi^2}$
>
> **Work**
>
> The integral over $[-3, 0]$ is $0$; integration by parts on $[0, 3]$ gives $a_1 = \frac{B(\cos\pi - 1)}{\pi^2} = \frac{-2(3)}{\pi^2} = -0.6079$
>
> **Answer:** $a_1 = -0.6079$

### FPN1P2

A damped spring-mass system ($m = 4.0\text{ kg}$, $c = 10\text{ N}\cdot\text{s/m}$, $k = 80\text{ N/m}$) is driven by an odd square-wave force of period $T = 3.0\text{ s}$ with $F(t) = +8\text{ N}$ on $(0, T/2)$ and $-8\text{ N}$ on $(-T/2, 0)$.

> [!question]- Part 1. Find the fundamental Fourier sine coefficient $b_1$ in N.
> **Hint**
>
> For an odd square wave of amplitude $F_0$, $b_1 = 4F_0/\pi$
>
> **Work**
>
> $b_1 = \frac{4(8)}{\pi} = 10.186\text{ N}$
>
> **Answer:** $b_1 = 10.186$ N

> [!question]- Part 2. Find the steady-state displacement amplitude $X_1$ of the fundamental harmonic in mm.
> **Hint**
>
> $\omega_0 = 2\pi/T$ and $X_1 = b_1 / \sqrt{(k - m\omega_0^2)^2 + (c\omega_0)^2}$
>
> **Work**
>
> $\omega_0 = 2\pi/3.0 = 2.0944\text{ rad/s}$; $X_1 = \frac{ 10.186 }{\sqrt{(80 - 4.0(2.0944)^2)^2 + (10(2.0944))^2}} = \frac{ 10.186 }{ 65.872 }\text{ m} = 154.63\text{ mm}$
>
> **Answer:** $X_1 = 154.63$ mm

### FPN1P3

A causal digital filter obeys $y[n] - 1.20y[n-1] + 0.35y[n-2] = u[n]$ with zero initial conditions $y[-1] = y[-2] = 0$, where $u[n]$ is the unit step. Its transfer function factors as $H(z) = \frac{z^2}{(z - 0.7)(z - 0.5)}$.

> [!question]- Part 1. Using the Final Value Theorem, find the steady-state step response $y[\infty]$.
> **Hint**
>
> Both poles satisfy $|z_p| < 1$, so $y[\infty] = H(1) = \frac{1}{(1 - p_1)(1 - p_2)}$
>
> **Work**
>
> $y[\infty] = \frac{1}{(1 - 0.7)(1 - 0.5)} = 6.667$
>
> **Answer:** $y[inf] = 6.667$

> [!question]- Part 2. Find the output sample $y[2]$ by direct recursion from $y[0] = 1$.
> **Hint**
>
> $y[1] = 1 + c_1 y[0]$ and $y[2] = 1 + c_1 y[1] - c_2 y[0]$
>
> **Work**
>
> $y[1] = 1 + 1.20(1) = 2.200$; $y[2] = 1 + 1.20(2.200) - 0.35(1) = 3.290$
>
> **Answer:** $y[2] = 3.290$

### FPN1P4

A vibrating string of length $L = 2\text{ m}$ obeys $u_{tt} = 16u_{xx}$ with fixed ends $u(0, t) = u(2, t) = 0$, initial displacement $u(x, 0) = 0.6\sin(\pi x/2)$, and initial velocity $u_t(x, 0) = 2.0\sin(2\pi x/2)$.

> [!question]- Part 1. Find the fundamental period $T_1$ of the string in seconds.
> **Hint**
>
> Wave speed is $c = \sqrt{c^2}$, and $T_1 = 2L/c$
>
> **Work**
>
> $c = \sqrt{ 16 } = 4\text{ m/s}$, so $T_1 = \frac{2(2)}{ 4 } = 1.000\text{ s}$
>
> **Answer:** $T_1 = 1.000$ s

> [!question]- Part 2. Find the second-mode velocity coefficient $b_2$ in the eigenfunction expansion (include the sign).
> **Hint**
>
> $\omega_2 b_2 = V_0$ where $\omega_2 = 2\pi c/L$
>
> **Work**
>
> $b_2 = \frac{V_0 L}{2\pi c} = \frac{(2.0)(2)}{2\pi(4)} = 0.1592$
>
> **Answer:** $b_2 = 0.1592$

> [!question]- Part 3. Evaluate the midpoint displacement $u(L/2, 1.5)$ (include the sign).
> **Hint**
>
> At $x = L/2$, $\sin(\pi/2) = 1$ and $\sin(\pi) = 0$, so only mode $n = 1$ contributes
>
> **Work**
>
> $u(L/2, 1.5) = 0.6\cos\left(\frac{\pi(4)(1.5)}{ 2 }\right)(1) + b_2\sin\left(\frac{2\pi(4)(1.5)}{ 2 }\right)(0) = -0.6000$
>
> **Answer:** $u(L/2, t) = -0.6000$

### FPN1P5

A circular metal disk of radius $R = 5$ obeys Laplace's equation $\nabla^2 u = 0$ with boundary temperature $u(5, \theta) = 2\sin^2\theta + 2\sin(4\theta)$.

> [!question]- Part 1. Find the steady-state temperature at the center of the disk $u(0, \theta)$.
> **Hint**
>
> Use $\sin^2\theta = \frac{1}{2} - \frac{1}{2}\cos(2\theta)$; the center value equals $a_0/2$
>
> **Work**
>
> $u(5, \theta) = \frac{ 2 }{2} - \frac{ 2 }{2}\cos(2\theta) + 2\sin(4\theta)$, so $u(0, \theta) = \frac{ 2 }{2} = 1.0000$
>
> **Answer:** $u(0) = 1.0000$

> [!question]- Part 2. Evaluate the interior temperature at $(r = 1.25, \theta = \pi/8)$.
> **Hint**
>
> Multiply each $n$-th harmonic by $(r/R)^n$; at $\theta = \pi/8$, $\cos(2\theta) = \sqrt{2}/2$ and $\sin(4\theta) = 1$
>
> **Work**
>
> $u(1.25, \pi/8) = 1.0000 - 1.0000(0.25)^2\cos(\pi/4) + 2(0.25)^4(1) = 0.9636$
>
> **Answer:** $u(r, pi/8) = 0.9636$

### FPN1P6

Consider the nonlinear equation $f(x) = x^3 - 5x - 3 = 0$ bracketed on an interval of width $b - a = 1$.

> [!question]- Part 1. Find the minimum number of Bisection iterations $n$ required to guarantee absolute error $\le 10^{-3 }$.
> **Hint**
>
> $n = \lceil \log_2((b - a)/\varepsilon) \rceil = \lceil \ln((b-a)/\varepsilon)/\ln(2) \rceil$
>
> **Work**
>
> $\log_2(1 / 10^{-3 }) = 9.966$, which rounds up to $n = 10$ iterations
>
> **Answer:** $n = 10.00$ iterations

> [!question]- Part 2. Starting from $x_0 = 3.0$, perform 2 iterations of Newton-Raphson to find $x_2$.
> **Hint**
>
> $f'(x) = 3x^2 - 5$ and $x_{k+1} = x_k - f(x_k)/f'(x_k)$
>
> **Work**
>
> $x_1 = 3.0 - \frac{ 9.0000 }{ 22.0000 } = 2.59091$; $x_2 = 2.59091 - \frac{ 1.43773 }{ 15.1384 } = 2.49594$
>
> **Answer:** $x_2 = 2.4959$

### FPN1P7

Approximate the definite integral $I = \int_0^{ 1.6 } \frac{ 2 }{1 + x^2}\,dx$ using composite Newton-Cotes rules.

> [!question]- Part 1. Compute the Composite Trapezoidal estimate $T_4$ using $n = 4$ equal panels.
> **Hint**
>
> $h = b/4$ and $T_4 = \frac{h}{2}[y_0 + 2(y_1 + y_2 + y_3) + y_4]$
>
> **Work**
>
> With $h = 0.400$, $T_4 = \frac{ 0.400 }{2}[2.0000 + 2(1.7241 + 1.2195 + 0.8197) + 0.5618] = 2.0177$
>
> **Answer:** $T_4 = 2.0177$

> [!question]- Part 2. Compute the Composite Simpson's 1/3 estimate $I_{S1/3}$ with $n = 4$ panels (equivalent to first-level Romberg extrapolation from $T_2$ and $T_4$).
> **Hint**
>
> $I_{S1/3} = \frac{h}{3}[y_0 + 4(y_1 + y_3) + 2y_2 + y_4] = \frac{4T_4 - T_2}{3}$
>
> **Work**
>
> $T_2 = 2.0003$, so $I_{S1/3} = \frac{4(2.0177) - 2.0003 }{3} = 2.0235$
>
> **Answer:** $I_S1/3 = 2.0235$

### FPN1P8

A 1D metal bar with thermal diffusivity $\kappa = 0.0012\text{ m}^2/\text{s}$ is discretized with node spacing $\Delta x = 50\text{ mm}$ and explicit time step $\Delta t = 0.625\text{ s}$. At $t = 0$, the midpoint node is at $u_2^0 = 110^\circ\text{C}$ and both adjacent nodes are at $u_1^0 = u_3^0 = 40^\circ\text{C}$.

> [!question]- Part 1. Find the maximum stable explicit FTCS time step $\Delta t_{\max}$ in seconds.
> **Hint**
>
> Convert $\Delta x$ to meters first; stability requires $r = \kappa\Delta t/(\Delta x)^2 \le 0.5$
>
> **Work**
>
> $\Delta x = 0.050\text{ m}$, so $\Delta t_{\max} = \frac{(0.050)^2}{2(0.0012)} = 1.042\text{ s}$
>
> **Answer:** $dt_max = 1.042$ s

> [!question]- Part 2. Compute the midpoint temperature $u_2^1$ after one explicit FTCS step in $^\circ\text{C}$.
> **Hint**
>
> $r = \kappa\Delta t/(\Delta x)^2$ and $u_2^1 = r u_1^0 + (1 - 2r)u_2^0 + r u_3^0$
>
> **Work**
>
> $r = 0.300 \le 0.5$; $u_2^1 = 0.300(40) + (1 - 2(0.300))(110) + 0.300(40) = 68.00^\circ\text{C}$
>
> **Answer:** $u_2^1 = 68.00$ deg C


## Terms

> [!question]- FPN1T1. Dirichlet convergence theorem (at a jump discontinuity)
> For a piecewise smooth periodic function, its Fourier series converges to $f(x)$ at every point of continuity and to the midpoint $\frac{1}{2}[f(x^-) + f(x^+)]$ at every jump discontinuity.

> [!question]- FPN1T2. Gibbs phenomenon
> The persistent approximately $9\%$ overshoot (about $8.95\%$ of the jump height) near a jump discontinuity in partial sums of a Fourier series that never disappears as more harmonics are added, though it narrows toward the jump.

> [!question]- FPN1T3. Nyquist-Shannon sampling theorem and aliasing
> To reconstruct a band-limited signal with maximum frequency $f_{\max}$ without distortion, the sampling rate must satisfy $f_s > 2f_{\max}$; sampling slower causes high frequencies to fold back as false low frequencies (aliasing).

> [!question]- FPN1T4. Region of Convergence (ROC) in the Z-transform
> The set of complex values $z$ for which the unilateral power series $\sum x[n]z^{-n}$ converges; for a causal system it is the exterior of a circle $|z| > R$, and BIBO stability requires the ROC to contain the unit circle $|z| = 1$.

> [!question]- FPN1T5. Dirichlet, Neumann, and Robin boundary conditions
> Dirichlet prescribes the field value $u$ on the boundary; Neumann prescribes the normal derivative $\partial u/\partial n$ (such as insulated heat flux); Robin prescribes a linear combination $a u + b\,\partial u/\partial n$ (such as convective heat transfer).

> [!question]- FPN1T6. Method of characteristics
> A technique for first-order (and hyperbolic) PDEs that finds curves along which the PDE reduces to an ordinary differential equation, allowing initial data to be propagated along characteristic paths.

> [!question]- FPN1T7. Conditioning vs. numerical stability
> Conditioning is a property of the mathematical problem itself (sensitivity of the exact solution to input perturbations), whereas stability is a property of the numerical algorithm (whether round-off errors stay bounded or blow up).

> [!question]- FPN1T8. Strict diagonal dominance (for Gauss-Seidel iteration)
> A matrix property where $|a_{ii}| > \sum_{j \ne i} |a_{ij}|$ in every row, which guarantees that Jacobi and Gauss-Seidel iterations converge from any initial guess.

> [!question]- FPN1T9. Richardson extrapolation (and Romberg integration)
> A technique that combines two approximations computed at step sizes $h$ and $h/2$ to cancel the leading truncation error term, upgrading $O(h^2)$ rules such as Trapezoidal or central differences to $O(h^4)$.

> [!question]- FPN1T10. CFL (Courant-Friedrichs-Lewy) condition
> The necessary stability criterion $C = c\Delta t/\Delta x \le 1$ for explicit 1D hyperbolic wave solvers, requiring the numerical domain of dependence to contain the physical wave propagation cone.


## Theory check

> [!question]- FPN1C1. Why can a $10\text{ Hz}$ square-wave force trigger strong resonance in a lightly damped machine with a $30\text{ Hz}$ natural frequency?
> A square wave contains all odd harmonics ($f_n = n f_0$ for $n = 1, 3, 5, \dots$). Its third harmonic sits at $3 \times 10 = 30\text{ Hz}$ with amplitude $4F_0/(3\pi)$, directly exciting the machine's natural mode.

> [!question]- FPN1C2. How does the smoothness of a periodic function control the decay rate of its Fourier coefficients?
> Functions with jump discontinuities decay slowly as $O(1/n)$, continuous functions with corners (like a triangle wave) decay as $O(1/n^2)$, and $C^1$ functions with jumps in $f''$ decay as $O(1/n^3)$.

> [!question]- FPN1C3. How does discrete-time BIBO stability in the $z$-plane differ from continuous-time stability in the $s$-plane?
> Continuous Laplace poles must lie in the open left half-plane $\operatorname{Re}(s) < 0$, whereas discrete Z-transform poles must lie strictly inside the unit circle $|z_p| < 1$ (mapped via $z = e^{s\Delta t}$).

> [!question]- FPN1C4. Why does a 1D heat problem with insulated (Neumann) ends include an $n = 0$ eigenvalue while zero Dirichlet ends do not?
> For zero Dirichlet ends, $\sin(0) = 0$ gives only the trivial solution, so $n = 0$ is excluded. For insulated ends, $\cos(0) = 1$ is a valid nontrivial mode representing the conserved spatial average temperature as $t \to \infty$.

> [!question]- FPN1C5. Why does the one-term approximation become accurate quickly in 1D transient heat conduction?
> Each mode decays as $e^{-(n\pi/L)^2\kappa t}$, so the decay rate scales with $n^2$. The $n = 3$ harmonic decays $9$ times faster than the fundamental $n = 1$ mode, leaving the fundamental term dominant after a short time.

> [!question]- FPN1C6. Why does Newton-Raphson drop from quadratic ($p = 2$) to linear ($p = 1$) convergence at a double root like $f(x) = (x - 3)^2$?
> At a repeated root, both $f(r) = 0$ and $f'(r) = 0$. The Newton update reduces to $x_{k+1} = (x_k + 3)/2$, which only halves the error per iteration instead of squaring it.

> [!question]- FPN1C7. Why must you avoid mixing Trapezoidal panels with Simpson's 1/3 when an integral has an odd number of panels?
> Trapezoidal is only $O(h^2)$ while Simpson's 1/3 is $O(h^4)$, so adding even one Trapezoidal panel degrades the global accuracy to $O(h^2)$. Use Simpson's 3/8 ($O(h^4)$) on 3 panels and Simpson's 1/3 on the remaining even panels.

> [!question]- FPN1C8. If you halve the grid spacing $\Delta x$ in an explicit 1D FTCS heat solver running at $\Delta t_{\max}$, how must $\Delta t$ change, and why is Crank-Nicolson preferred on fine grids?
> Because $\Delta t_{\max} = (\Delta x)^2/(2\kappa)$, halving $\Delta x$ forces $\Delta t$ to be divided by $4$ (four times as many steps and eight times the work). Crank-Nicolson is unconditionally stable and $O(\Delta t^2, \Delta x^2)$, removing that step-size penalty.
