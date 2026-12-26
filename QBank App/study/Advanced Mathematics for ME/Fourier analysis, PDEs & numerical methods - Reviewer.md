---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Fourier analysis, PDEs & numerical methods"
drill: amath-fourier-analysis-pdes-and-numerical
board-subject: MESL
tags:
  - advanced-mathematics-for-me
  - fourier-analysis
  - pdes
  - numerical-methods
  - reviewer
---

# Fourier analysis, PDEs & numerical methods - Reviewer

> [!abstract] What this lesson asks for
> - Compute Fourier coefficients ($a_0, a_n, b_n, c_n$), apply even/odd symmetry, and evaluate Dirichlet midpoint convergence at jumps.
> - Apply Continuous Fourier Transform properties, compute a 4-point DFT, and test discrete BIBO stability and steady state via the Z-transform.
> - Classify second-order linear PDEs and read off modes or values for 1D heat, 1D wave, and 2D Laplace problems.
> - Find Bisection step counts, run Newton-Raphson or Secant steps, and evaluate Trapezoidal, Simpson's 1/3, Romberg, or 2-point Gauss-Legendre integrals.
> - Set up 5-point Laplace stencils, check explicit 1D heat ($r \le 1/2$) and wave (CFL $C \le 1$) stability, and advance one FTCS step.

Full treatment, derivations and every worked step: [[Fourier analysis, PDEs & numerical methods]].

## 1. Terms

- **Orthogonal functions:** Functions $f, g$ on $[-L, L]$ with $\int_{-L}^{L} f(x)g(x),dx = 0$; sine and cosine harmonics form an orthogonal basis.
- **Dirichlet conditions:** Sufficient conditions for Fourier convergence (finite jumps, finite extrema, absolute integrability). At a jump $x_0$, the series converges to $\frac{1}{2}[f(x_0^-) + f(x_0^+)]$.
- **Gibbs phenomenon:** A ~9% overshoot near a jump discontinuity in partial sums; adding harmonics narrows the spike without lowering its peak.
- **Even and odd symmetry:** Even ($f(-x)=f(x)$) gives pure cosine series ($b_n=0$); odd ($f(-x)=-f(x)$) gives pure sine series ($a_n=0$).
- **Parseval's identity:** Equates mean-square signal power in time or space to the sum of squared harmonic magnitudes.
- **Nyquist rate and aliasing:** Distortion-free sampling requires $f_s > 2 f_{\max}$; lower rates fold high frequencies into false lower frequencies.
- **ROC and BIBO stability:** A causal discrete system $H(z)$ has Region of Convergence $|z| > \max|z_p|$ and is BIBO stable iff every pole satisfies $|z_p| < 1$.
- **Boundary conditions:** Dirichlet fixes $u$; Neumann fixes $\partial u/\partial n$ (insulated); Robin mixes both ($k u_n + h u = g$, convective).
- **Truncation vs. round-off error:** Truncation error arises from finite series or step size $h$; round-off error arises from finite floating-point precision.
- **CFL condition:** Stability bound for explicit hyperbolic solvers ($C = c\Delta t/\Delta x \le 1$ in 1D), keeping the numerical domain wider than the physical wave speed.

![[advmath-fouriernum-01-gibbs-convergence.webp|420]]
*Square-wave partial sums showing midpoint convergence at $x=0$ and ~9% Gibbs overshoot (left), with two-sided spectrum $|c_n|$ (right).*

## 2. Formulas

### Fourier series, transforms, and Z-transform

For period $T = 2L$: $$f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty}\left[a_n\cos!\left(\frac{n\pi x}{L}\right) + b_n\sin!\left(\frac{n\pi x}{L}\right)\right]$$ $$a_n = \frac{1}{L}\int_{-L}^{L} f(x)\cos!\left(\frac{n\pi x}{L}\right)dx, \qquad b_n = \frac{1}{L}\int_{-L}^{L} f(x)\sin!\left(\frac{n\pi x}{L}\right)dx$$ Complex form: $c_n = \frac{1}{2L}\int_{-L}^{L} f(x)e^{-in\pi x/L},dx = \frac{1}{2}(a_n - ib_n)$. Parseval: $\frac{1}{2L}\int_{-L}^{L} |f(x)|^2,dx = \sum_{n=-\infty}^{\infty} |c_n|^2 = (a_0/2)^2 + \frac{1}{2}\sum_{n=1}^{\infty}(a_n^2+b_n^2)$.

Continuous Fourier Transform (angular convention, $\omega$ in rad/s): $$\hat{f}(\omega) = \int_{-\infty}^{\infty} f(t)e^{-i\omega t},dt, \qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} \hat{f}(\omega)e^{i\omega t},d\omega$$ Shift: $f(t-t_0) \leftrightarrow e^{-i\omega t_0}\hat{f}(\omega)$; scaling: $f(at) \leftrightarrow \frac{1}{|a|}\hat{f}(\omega/a)$.

$N$-point DFT (FFT cost $O(N\log_2 N)$): $X[k] = \sum_{n=0}^{N-1} x[n]W_N^{kn}$, $W_N = e^{-i2\pi/N}$; for $N=4$, $W_4^{0,1,2,3} = 1,-i,-1,i$.

Unilateral Z-transform and Final Value Theorem (poles of $(z-1)X(z)/z$ inside $|z|<1$): $$X(z) = \sum_{n=0}^{\infty} x[n]z^{-n}, \qquad \lim_{n\to\infty} x[n] = \lim_{z\to 1} \frac{z-1}{z}X(z)$$

![[advmath-fouriernum-02-fourier-z-domain.webp|420]]
*Continuous Fourier Transform scaling for $e^{-a|t|}$ (left) and Z-plane pole-zero plot with ROC $|z|>0.5$ enclosing $|z|=1$ (right).*

### Partial differential equations

For $Au_{xx}+Bu_{xy}+Cu_{yy}+\dots=0$, $\Delta = B^2-4AC$: elliptic ($\Delta<0$), parabolic ($\Delta=0$), hyperbolic ($\Delta>0$).

- **1D heat ($u_t=\kappa u_{xx}$, zero ends, $\kappa=k/(\rho c_p)$ in $\text{m}^2/\text{s}$):** $u(x,t)=\sum_{n=1}^{\infty} a_n e^{-(n\pi/L)^2\kappa t}\sin(n\pi x/L)$.
- **1D heat (insulated ends, $u_x=0$):** $u(x,t)=a_0+\sum_{n=1}^{\infty} a_n e^{-(n\pi/L)^2\kappa t}\cos(n\pi x/L)$, $a_0=\frac{1}{L}\int_0^L f(x),dx$.
- **1D wave ($u_{tt}=c^2 u_{xx}$, fixed ends, $c=\sqrt{T_0/\rho}$ in m/s):** $$u(x,t)=\sum_{n=1}^{\infty}\left[a_n\cos!\left(\frac{n\pi ct}{L}\right)+b_n\sin!\left(\frac{n\pi ct}{L}\right)\right]\sin!\left(\frac{n\pi x}{L}\right), \quad \omega_n=\frac{n\pi c}{L}, \quad T_1=\frac{2L}{c}$$
- **D'Alembert (infinite string):** $u(x,t)=\frac{1}{2}[f(x-ct)+f(x+ct)]+\frac{1}{2c}\int_{x-ct}^{x+ct} g(s),ds$.
- **2D Laplace on disk ($r\le R$):** $u(r,\theta)=\frac{a_0}{2}+\sum_{n=1}^{\infty}(r/R)^n(a_n\cos n\theta+b_n\sin n\theta)$; center $u(0,\theta)=a_0/2$.

![[advmath-fouriernum-04-heat-wave-laplace.webp|420]]
*Canonical PDE solutions: 1D parabolic heat decay (left), 1D hyperbolic vibrating string (center), and 2D elliptic Laplace contours on $r\le 2$ (right).*

### Numerical methods and finite differences

| Method | Formula | Order / Condition |
| :---- | :---- | :---- |
| Bisection bound | $n \ge \lceil\log_2((b-a)/\varepsilon)\rceil$ | Linear ($1$) |
| Newton-Raphson | $x_{k+1}=x_k-f(x_k)/f'(x_k)$ | Quadratic ($2$) |
| Secant | $x_{k+1}=x_k-f(x_k)(x_k-x_{k-1})/[f(x_k)-f(x_{k-1})]$ | Order $1.618$ |
| Central diff. | $f'(x)\approx[f(x+h)-f(x-h)]/(2h)$ | $O(h^2)$ |
| Romberg | $R=[4I(h/2)-I(h)]/3$ | $O(h^2)\to O(h^4)$ |
| Trapezoidal | $I_T=\frac{h}{2}[y_0+2\sum_{i=1}^{n-1} y_i+y_n]$ | $O(h^2)$, any $n\ge 1$ |
| Simpson's 1/3 | $I_{S1/3}=\frac{h}{3}[y_0+4\sum_{\text{odd}} y_i+2\sum_{\text{even}} y_i+y_n]$ | $O(h^4)$, even $n$ |
| 2-pt Gauss-Leg. | $I\approx\frac{b-a}{2}[f(\frac{b+a}{2}-\frac{b-a}{2\sqrt{3}})+f(\frac{b+a}{2}+\frac{b-a}{2\sqrt{3}})]$ | Exact to deg. $3$ |

Finite-difference PDE stencils (spacing $\Delta x$, step $\Delta t$):

- **5-point Laplace ($\Delta x=\Delta y$):** $T_{i,j}=\frac{1}{4}(T_{i+1,j}+T_{i-1,j}+T_{i,j+1}+T_{i,j-1})$.
- **Explicit FTCS (1D heat):** $u_i^{n+1}=r u_{i-1}^n+(1-2r)u_i^n+r u_{i+1}^n$, $r=\kappa\Delta t/(\Delta x)^2 \le 1/2$.
- **Crank-Nicolson (1D heat):** unconditionally stable, $O(\Delta t^2,\Delta x^2)$, tridiagonal system each step.
- **Explicit 1D wave:** $C=c\Delta t/\Delta x \le 1$, so $\Delta t_{\max}=\Delta x/c$.

![[advmath-fouriernum-07-fdm-stencils-stability.webp|420]]
*5-point Laplace and explicit FTCS stencils (left), and 1D midpoint temperature showing smooth decay at $r=0.25$ versus instability at $r=0.65$ (right).*

## 3. Worked answers

### 1. Fourier coefficients and Dirichlet convergence

Given: period-2 function $f(x)=1$ on $(-1,0)$, $f(x)=x$ on $[0,1)$. Find $a_0/2$, $a_1$, $b_1$, and values at $x=0,1$. $$L=T/2=1$$ $$a_0=\int_{-1}^{0}1,dx+\int_{0}^{1}x,dx=1.5 \implies \frac{a_0}{2}=\boxed{0.75}$$ $$a_1=\int_{-1}^{0}\cos(\pi x),dx+\int_{0}^{1}x\cos(\pi x),dx=\frac{\cos\pi-1}{\pi^2}=-\frac{2}{\pi^2}\approx\boxed{-0.20264}$$ $$b_1=\int_{-1}^{0}\sin(\pi x),dx+\int_{0}^{1}x\sin(\pi x),dx=-\frac{1}{\pi}\approx\boxed{-0.31831}$$ $$\text{At }x=0:;\frac{1}{2}(1+0)=\boxed{0.5}, \qquad \text{At }x=1:;f(1^-)=1,;f(1^+)=f(-1^+)=1 \implies \boxed{1.0}$$

### 2. Z-transform poles, stability, and steady state

Given: $y[n]-0.7y[n-1]+0.1y[n-2]=u[n]$ (unit step), zero initial conditions. Find $H(z)$, stability, and $y[\infty]$. $$H(z)=\frac{1}{1-0.7z^{-1}+0.1z^{-2}}=\frac{z^2}{z^2-0.7z+0.1}=\boxed{\frac{z^2}{(z-0.5)(z-0.2)}}$$ $$\text{Poles: }z_1=0.5,;z_2=0.2 \implies |z_1|<1,;|z_2|<1 \implies \boxed{\text{BIBO stable}}$$ $$y[\infty]=\lim_{z\to 1}\frac{z-1}{z}H(z)\frac{z}{z-1}=\frac{1^2}{(1-0.5)(1-0.2)}=\boxed{2.5}$$

### 3. PDE classification and 1D vibrating string

Given: (a) $u_{xx}+2u_{xy}+5u_{yy}-3u_x=0$; (b) $u_{tt}=9u_{xx}$ on $0<x<4\text{ m}$, fixed ends, $u(x,0)=0.5\sin(\pi x/4)\text{ m}$, $u_t(x,0)=-\sin(\pi x/2)\text{ m/s}$. Find type, $T_1$, and $u(2\text{ m},1\text{ s})$. $$\Delta=2^2-4(1)(5)=-16<0 \implies \boxed{\text{Elliptic}}$$ $$c=\sqrt{9}=3\text{ m/s}, \qquad T_1=\frac{2(4\text{ m})}{3\text{ m/s}}=\boxed{2.667\text{ s}}$$ $$a_1=0.5\text{ m}, \qquad \frac{2\pi(3\text{ m/s})}{4\text{ m}}b_2=-1\text{ m/s} \implies b_2=-\frac{2}{3\pi}\text{ m}$$ $$u(2\text{ m},1\text{ s})=0.5\cos!\left(\frac{3\pi}{4}\right)\sin!\left(\frac{\pi}{2}\right)-\frac{2}{3\pi}\sin!\left(\frac{3\pi}{2}\right)\sin(\pi)=\boxed{-0.3536\text{ m}}$$

### 4. Bisection step count and Newton-Raphson

Given: $f(x)=x^3-2x-5=0$ on $[2,3]$, $f'(x)=3x^2-2$. Find Bisection steps for $|e|\le 10^{-4}$ and 2 Newton-Raphson steps from $x_0=2.0$. $$n\ge\left\lceil\log_2!\left(\frac{3-2}{10^{-4}}\right)\right\rceil=\lceil 13.288\rceil=\boxed{14\text{ iterations}}$$ $$x_1=2.0-\frac{-1.0}{10.0}=\boxed{2.100000}$$ $$x_2=2.1-\frac{0.0610}{11.2300}=\boxed{2.094568}$$

### 5. Simpson's 1/3 quadrature and explicit FTCS heat step

Given: (a) $\int_0^2 \frac{dx}{1+x^2}$ ($n=4$); (b) 1D bar with $\kappa=0.001\text{ m}^2/\text{s}$, $\Delta x=0.1\text{ m}$, $\Delta t=2.5\text{ s}$, initial nodes $[0,50,100,50,0];^\circ\text{C}$. Find $I_{S1/3}$, $r$, and $u_2^1$. $$h=\frac{2-0}{4}=0.5, \qquad y=[1.0,;0.8,;0.5,;0.307692,;0.2]$$ $$I_{S1/3}=\frac{0.5}{3}[1.0+4(0.8+0.307692)+2(0.5)+0.2]=\boxed{1.105128}$$ $$r=\frac{(0.001\text{ m}^2/\text{s})(2.5\text{ s})}{(0.1\text{ m})^2}=\boxed{0.25}\le 0.5\text{ (stable, }\Delta t_{\max}=5.0\text{ s)}$$ $$u_2^1=0.25(50;^\circ\text{C})+0.50(100;^\circ\text{C})+0.25(50;^\circ\text{C})=\boxed{75.00;^\circ\text{C}}$$

## 4. Traps

- **Factor of $1/2$ on $a_0$:** Full Fourier series use $a_0/2$, not $a_0$. Some texts absorb $1/2$ into $a_0$ for half-range cosine series[^1]; check the series header first.
- **Fourier transform $2\pi$ placement:** Angular ($\omega$), unitary ($1/\sqrt{2\pi}$), and cyclic ($f$) transforms scale $\hat{f}(\omega)$ differently; match the stated convention.
- **$z$-plane vs. $s$-plane stability:** Discrete poles require $|z_p|<1$ (inside the unit circle), not $\operatorname{Re}(z_p)<0$. A pole at $z=-0.8$ is stable; $z=-1.2$ is unstable.
- **Forgetting $C=0$ in parabolic PDEs:** In $u_t=\kappa u_{xx}$, there is no $u_{tt}$ term, so $C=0$ and $\Delta=0$ (parabolic).
- **Using $c^2$ instead of $c$ in wave equations:** In $u_{tt}=9u_{xx}$, wave speed is $c=\sqrt{9}=3$, not $9$. Use $c$ in $\omega_n=n\pi c/L$ and $T_1=2L/c$.
- **Dropping $n=0$ for insulated ends:** Zero Dirichlet ends omit $n=0$ ($\sin 0=0$), whereas insulated Neumann ends keep $n=0$ ($\cos 0=1$) for conserved mean temperature.
- **DEG mode in Newton-Raphson:** Derivatives of $\sin x$ and $\cos x$ hold only in radians; DEG mode breaks every tangent step.
- **Points vs. panels in Simpson's 1/3:** Five points give $n=4$ panels (even, valid for Simpson's 1/3); four points give $n=3$ panels (odd, use Simpson's 3/8).
- **Missing Jacobian in Gauss-Legendre:** On $[a,b]$, map $x(t)=\frac{b+a}{2}+\frac{b-a}{2}t$ and multiply the sum by $(b-a)/2$.
- **Units and dimension in FTCS stability:** Convert $\Delta x$ to meters before computing $r=\kappa\Delta t/(\Delta x)^2$. The explicit limit tightens from $r\le 1/2$ in 1D to $r\le 1/4$ in 2D and $r\le 1/6$ in 3D.

[^1]: Kohler and Johnson write the half-range cosine series with $a_0=\frac{1}{L}\int_0^L f(x),dx$ (Sec. 9.4, p. 595), whereas the full Fourier series uses $a_0/2$ with $a_0=\frac{1}{L}\int_{-L}^L f(x),dx$ (Sec. 9.5, p. 602). Both give the same mean value.
