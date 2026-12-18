---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Numerical methods & series solutions for ODEs"
subtopic:
  - "Euler, RK4 & power series / Frobenius methods"
concepts:
  - nondimensionalization and characteristic scaling in mechanics
  - Landau order symbols (big-O, little-o, asymptotic equivalence)
  - gauge sequences and Poincare asymptotic series
  - optimal truncation of divergent asymptotic expansions
  - regular versus singular perturbation of algebraic equations
  - method of dominant balance and distinguished limits
  - secular terms and nonuniform validity in weakly nonlinear oscillators
  - Lindstedt-Poincare strained-coordinate method
  - Duffing oscillator and large-amplitude simple pendulum frequency shift
  - method of multiple scales (two-timing) and solvability conditions
  - van der Pol self-excited limit cycle and slow amplitude envelope
  - singular perturbation of boundary value problems and boundary layers
  - Prandtl matching condition and uniformly valid composite expansions
  - WKB (Liouville-Green) approximation, eikonal and transport equations
  - turning points, Airy connection bridge, and WKB Sturm-Liouville eigenvalues
  - Laplace's method for asymptotic integrals and Stirling's approximation
sources:
  - "Bender & Orszag, Advanced Mathematical Methods for Scientists and Engineers I: Asymptotic Methods and Perturbation Theory (Springer, 1999; 1978 McGraw-Hill reprint), Ch. 3, 6, 7, 9, 10, 11"
  - "Nayfeh, Introduction to Perturbation Techniques (Wiley, 1981), Ch. 1, 2, 4, 7, 8, 12"
  - "Hinch, Perturbation Methods (Cambridge University Press, 1991), Ch. 1, 2, 5, 7"
  - "Holmes, Introduction to Perturbation Methods (2nd ed., Springer, 2013), Ch. 1, 2, 3, 4"
  - "Strogatz, Nonlinear Dynamics and Chaos (2nd ed., Westview/CRC Press, 2015), Sec. 7.6"
status: unread
board-subject: MESL
tags:
  - differential-equations
  - perturbation-methods
  - asymptotic-analysis
  - boundary-layers
  - multiple-scales
  - wkb-method
  - nonlinear-oscillators
  - optional-topic
  - reading-pack
needs:
  - "[[Series Solutions and Special Functions]]"
---

# Perturbation Methods and Asymptotic Approximations in Mechanics (optional)

> [!abstract] Overview
> - **Section 1 (Nondimensionalization, order symbols, and asymptotic series):** scaling mechanical ODEs to expose the true dimensionless small parameter $\varepsilon$, Landau order notation ($O$, $o$, $\sim$), Poincaré asymptotic series versus convergent power series from [[Series Solutions and Special Functions]], and optimal truncation of divergent series (Worked Examples 1 and 2).
> - **Section 2 (Regular and singular perturbation of algebraic equations):** regular power-series expansions of polynomial roots, why multiplying the highest power by $\varepsilon$ creates escaping singular roots, and using the method of dominant balance to recover every root (Worked Examples 3 and 4).
> - **Section 3 (Regular perturbation for ODEs, secular terms, and Lindstedt-Poincaré):** why naive expansions fail on nonlinear oscillators through secular growth ($t \sin t$), how the Lindstedt-Poincaré strained-coordinate method removes secular terms by shifting frequency, and applications to the Duffing oscillator and large-amplitude simple pendulum (Worked Examples 5 and 6).
> - **Section 4 (The method of multiple scales):** why frequency shifts alone cannot describe damping or self-excited limit cycles, introducing fast time $T_0 = t$ and slow time $T_1 = \varepsilon t$, deriving amplitude-phase evolution equations from solvability conditions, and solving the weakly damped oscillator and van der Pol limit cycle (Worked Examples 7 and 8).
> - **Section 5 (Singular perturbations of ODEs and matched asymptotic expansions):** boundary-layer physics in high-Reynolds-number flow and convection-diffusion, determining boundary-layer location from the sign of the first-derivative coefficient, inner rescaling, Prandtl matching, and uniformly valid composite expansions (Worked Example 9).
> - **Section 6 (WKB theory and asymptotic integrals in mechanics):** rapid oscillations in slowly varying mechanical media via the Liouville-Green (WKB) expansion, turning points as a bridge back to Airy and Bessel functions from [[Series Solutions and Special Functions]], WKB eigenvalue estimates for Sturm-Liouville problems, and Laplace's method yielding Stirling's approximation for $\Gamma(z+1)$ (Worked Example 10).
> - **Practice and reference tools:** 7 folded self-checks (Section 7), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index). Convergent Frobenius expansions, Airy/Bessel equations, and Sturm-Liouville theory live in [[Series Solutions and Special Functions]]; constant-coefficient resonance lives in [[Higher-Order Linear ODEs]]; Taylor series and convergence tests live in [[Sequences and Infinite Series]].

**Sources.** Carl M. Bender and Steven A. Orszag, *Advanced Mathematical Methods for Scientists and Engineers I: Asymptotic Methods and Perturbation Theory* (Springer, 1999), cited as *(Bender & Orszag Ch. 9, Sec. 9.1)*; Ali H. Nayfeh, *Introduction to Perturbation Techniques* (Wiley, 1981), cited as *(Nayfeh Sec. 7.3, p. 164)*; E. J. Hinch, *Perturbation Methods* (Cambridge University Press, 1991), cited as *(Hinch Ch. 1, Sec. 1.2)*; Mark H. Holmes, *Introduction to Perturbation Methods* (2nd ed., Springer, 2013), cited as *(Holmes Ch. 2, Sec. 2.2)*; and Steven H. Strogatz, *Nonlinear Dynamics and Chaos* (2nd ed., Westview/CRC Press, 2015), cited as *(Strogatz Sec. 7.6)*. Throughout this pack, $x$ denotes a spatial coordinate, $t$ denotes time in mechanical oscillators, and $\varepsilon$ ($0 < \varepsilon \ll 1$) denotes the small dimensionless perturbation parameter.

**How to read this pack.** This is an optional expanded-learning pack that bridges classical ODE series methods to advanced analytical mechanics, vibrations, and fluid mechanics. Sections 1 and 2 build the language of scaling, asymptotic order, and dominant balance. Sections 3 and 4 treat weakly nonlinear and weakly damped mechanical oscillators. Sections 5 and 6 treat spatial boundary layers, variable-stiffness waves (WKB), and asymptotic integrals. Read Section 1 carefully before jumping to any later method because nondimensionalization determines whether a perturbation is small at all.

**Assumed background.** Convergent power series, Taylor expansions, and ratio tests ([[Sequences and Infinite Series]]); linear second-order constant-coefficient ODEs, resonance, and undamped/damped vibrations ([[Higher-Order Linear ODEs]], [[Applications of Higher-Order ODEs]]); ordinary versus singular points, Airy's equation, Bessel's equation, the Gamma function $\Gamma(z)$, and Sturm-Liouville eigenvalue problems ([[Series Solutions and Special Functions]]).

## 1. Nondimensionalization, order symbols, and asymptotic series

### 1.1 Why scaling comes first in mechanics

In [[Series Solutions and Special Functions]], linear variable-coefficient ODEs were solved by expanding the unknown function in powers of $(x - x_0)$. Real mechanical systems break that framework in two common ways. First, restoring forces and drag forces are often nonlinear: a stiffening leaf spring follows $F = k_1 u + k_3 u^3$, and a large-angle pendulum obeys $\ddot{\theta} + (g/L)\sin\theta = 0$. Second, even linear equations in fluid mechanics and heat transfer contain a very small parameter multiplying the highest-order derivative, such as inverse Reynolds number $1/\text{Re}$ multiplying the viscous stress term in the Navier-Stokes equations.

Perturbation theory exploits a **small dimensionless parameter** $\varepsilon \ll 1$ to build an analytical approximation around a simpler unperturbed problem ($\varepsilon = 0$) whose exact solution is already known. A dimensional quantity like $1\text{ cm}$ or $0.05\text{ N}$ is never small or large on its own: $1\text{ cm}$ is tiny compared with an orbital radius and huge compared with a bearing oil-film thickness *(Nayfeh Sec. 1.1, p. 1)*. Before expanding any equation, you must scale every dependent and independent variable by its physical characteristic scale so that every variable is $O(1)$ and all smallness collects into explicit dimensionless groups.

> [!info] Nondimensionalization (characteristic scaling)
> **Nondimensionalization** replaces every dimensional variable $Y, T$ by scaled dimensionless variables $y = Y / Y_c$ and $\tau = T / T_c$, where $Y_c$ and $T_c$ are chosen from the physical parameters and initial/boundary data so that $y$, $\tau$, and their leading derivatives are of order unity.
>
> Proper scaling reveals the true dimensionless perturbation parameters (such as $\varepsilon = v_0^2/(g R_E)$ in high-altitude ballistics or $\varepsilon = k_3 A^2 / k_1$ in a nonlinear spring) and shows immediately which terms can be treated as small corrections.
>
> *(Nayfeh Sec. 1.1, p. 1; Holmes Ch. 1, Sec. 1.2)*

> [!tip] Quick fact
> Never expand a dimensional equation directly. Always nondimensionalize first so that $\varepsilon$ is a pure dimensionless ratio of competing physical effects (for example, nonlinear restoring force divided by linear restoring force, or viscous force divided by inertial force).

> [!example] Worked Example 1. Nondimensionalizing a vertical projectile under inverse-square gravity
> A sounding rocket is launched vertically upward from Earth's surface ($R_E = 6.371 \times 10^6\text{ m}$, $g = 9.81\text{ m/s}^2$) with initial speed $v_0 = 2000\text{ m/s}$ and negligible air drag. Its altitude $Y(T)$ satisfies
> $$ \frac{d^2 Y}{dT^2} = -\frac{g R_E^2}{(R_E + Y)^2}, \qquad Y(0) = 0, \quad \frac{dY}{dT}(0) = v_0 $$
> (a) Nondimensionalize the ODE to identify the small parameter $\varepsilon$.
> (b) Compute a two-term regular perturbation approximation for the maximum altitude $Y_{\max}$ and compare it with the exact energy-conservation result. *(Adapted from Hinch Ch. 1, Sec. 1.1; Nayfeh Sec. 1.1, p. 1)*
>
> **Basis.** Constant surface gravity $g = 9.81\text{ m/s}^2$, spherical Earth radius $R_E = 6.371 \times 10^6\text{ m}$, no atmospheric drag.
>
> **Step 1: Choose characteristic scales from the constant-gravity ($\varepsilon = 0$) limit.**
> Under uniform gravity, peak altitude scales with $Y_c = v_0^2 / g$ and ascent time scales with $T_c = v_0 / g$. Set $Y = (v_0^2 / g)\,y$ and $T = (v_0 / g)\,\tau$:
> $$ Y_c = \frac{v_0^2}{g} = \frac{(2000\text{ m/s})^2}{9.81\text{ m/s}^2} = 407{,}747.20\text{ m} = 407.75\text{ km} $$
> $$ T_c = \frac{v_0}{g} = \frac{2000\text{ m/s}}{9.81\text{ m/s}^2} = 203.87\text{ s} $$
>
> **Step 2: Substitute into the ODE and initial conditions.**
> $$ \frac{Y_c}{T_c^2}\frac{d^2 y}{d\tau^2} = -\frac{g}{\left(1 + \frac{Y_c}{R_E} y\right)^2} $$
> Since $Y_c / T_c^2 = g$, the factor $g$ cancels cleanly and exposes the dimensionless parameter $\varepsilon$:
> $$ \frac{d^2 y}{d\tau^2} = -\frac{1}{(1 + \varepsilon y)^2}, \qquad y(0) = 0, \quad y'(0) = 1 $$
> $$ \varepsilon = \frac{Y_c}{R_E} = \frac{v_0^2}{g R_E} = \frac{(2000\text{ m/s})^2}{(9.81\text{ m/s}^2)(6.371 \times 10^6\text{ m})} = 0.064001 $$
>
> **Step 3: Expand the right-hand side and the solution in powers of $\varepsilon$.**
> Using the binomial series $(1 + \varepsilon y)^{-2} = 1 - 2\varepsilon y + 3\varepsilon^2 y^2 + \dots$ and setting $y(\tau) = y_0(\tau) + \varepsilon y_1(\tau) + O(\varepsilon^2)$:
> $$ y_0'' + \varepsilon y_1'' + \dots = -1 + 2\varepsilon y_0 + O(\varepsilon^2) $$
>
> **Step 4: Solve order by order.**
> At $O(1)$: $y_0'' = -1$ with $y_0(0) = 0$, $y_0'(0) = 1$, giving
> $$ y_0(\tau) = \tau - \frac{1}{2}\tau^2 $$
> At $O(\varepsilon)$: $y_1'' = 2 y_0 = 2\tau - \tau^2$ with $y_1(0) = 0$, $y_1'(0) = 0$. Integrating twice yields
> $$ y_1'(\tau) = \tau^2 - \frac{1}{3}\tau^3, \qquad y_1(\tau) = \frac{1}{3}\tau^3 - \frac{1}{12}\tau^4 $$
>
> **Step 5: Find the perturbed peak time $\tau_{\max}$ and peak height $y_{\max}$.**
> Expand $\tau_{\max} = \tau_0 + \varepsilon \tau_1 + O(\varepsilon^2)$, where $\tau_0 = 1$ solves $y_0'(\tau_0) = 1 - \tau_0 = 0$. Setting $y'(\tau_{\max}) = 0$:
> $$ (1 - \tau_0 - \varepsilon \tau_1) + \varepsilon\left(\tau_0^2 - \frac{1}{3}\tau_0^3\right) + O(\varepsilon^2) = 0 \implies -\tau_1 + \left(1 - \frac{1}{3}\right) = 0 \implies \tau_1 = \frac{2}{3} $$
> Now evaluate $y(\tau_{\max})$ using Taylor expansion around $\tau_0 = 1$ (noting $y_0'(1) = 0$):
> $$ y_{\max} = y_0(1) + \varepsilon\left[y_0'(1)\tau_1 + y_1(1)\right] + O(\varepsilon^2) = \frac{1}{2} + \varepsilon\left(\frac{1}{3} - \frac{1}{12}\right) + O(\varepsilon^2) = \frac{1}{2} + \frac{1}{4}\varepsilon + O(\varepsilon^2) $$
>
> **Step 6: Convert to kilometers and compare with the exact energy-conservation value.**
> From energy conservation, $y_{\max,\text{exact}} = 1/(2 - \varepsilon) = \frac{1}{2} + \frac{1}{4}\varepsilon + \frac{1}{8}\varepsilon^2 + \dots$:
> $$ Y_{\max,\text{0-term}} = 0.500000 \times 407.7472\text{ km} = 203.87\text{ km} \quad (\text{error } 3.20\%) $$
> $$ Y_{\max,\text{2-term}} = (0.5 + 0.25 \times 0.064001) \times 407.7472\text{ km} = 210.40\text{ km} \quad (\text{error } 0.10\%) $$
> $$ Y_{\max,\text{exact}} = \frac{1}{2 - 0.064001} \times 407.7472\text{ km} = 210.61\text{ km} $$
>
> > [!success] Answer
> > The small dimensionless parameter is $\varepsilon = v_0^2 / (g R_E) = 0.06400$. The two-term regular perturbation gives $Y_{\max} \approx 210.40\text{ km}$ (within $0.10\%$ of the exact value $210.61\text{ km}$, which cuts the constant-gravity error of $3.20\%$ by a factor of $31$).

### 1.2 Landau order symbols and gauge sequences

To compare the size of neglected terms rigorously as $\varepsilon \to 0$ (or as $x \to \infty$), applied mathematics uses three **Landau order symbols** *(Bender & Orszag Sec. 3.4, p. 76; Nayfeh Sec. 1.4, p. 17)*:

> [!info] Order symbols ($O$, $o$, and $\sim$)
> Let $f(\varepsilon)$ and $g(\varepsilon)$ be functions defined on a punctured neighborhood of $\varepsilon = 0$:
> 1. **Big-O:** $f(\varepsilon) = O(g(\varepsilon))$ as $\varepsilon \to 0$ if there exist positive constants $C$ and $\varepsilon_0$ such that $|f(\varepsilon)| \le C |g(\varepsilon)|$ for all $0 < |\varepsilon| < \varepsilon_0$. Intuitively, $f$ is at most of the same order as $g$.
> 2. **Little-o:** $f(\varepsilon) = o(g(\varepsilon))$ as $\varepsilon \to 0$ if $\lim_{\varepsilon \to 0} \frac{f(\varepsilon)}{g(\varepsilon)} = 0$. Intuitively, $f$ is strictly smaller than $g$ in the limit.
> 3. **Asymptotic equivalence:** $f(\varepsilon) \sim g(\varepsilon)$ as $\varepsilon \to 0$ if $\lim_{\varepsilon \to 0} \frac{f(\varepsilon)}{g(\varepsilon)} = 1$.
>
> *(Nayfeh Sec. 1.4, p. 17; Holmes Ch. 1, Sec. 1.3)*

For example, $\sin\varepsilon = O(\varepsilon)$, $\sin\varepsilon - \varepsilon = O(\varepsilon^3) = o(\varepsilon^2)$, and $\sin\varepsilon \sim \varepsilon$ as $\varepsilon \to 0$. A **gauge sequence** $\{\delta_n(\varepsilon)\}_{n=0}^\infty$ is an ordered sequence of comparison functions satisfying $\delta_{n+1}(\varepsilon) = o(\delta_n(\varepsilon))$ as $\varepsilon \to 0$. The most common gauge sequence is the integer power sequence $\{1, \varepsilon, \varepsilon^2, \varepsilon^3, \dots\}$, but singular perturbations frequently require fractional powers ($\{1, \varepsilon^{1/2}, \varepsilon, \dots\}$) or logarithms ($\{1, \varepsilon \ln(1/\varepsilon), \varepsilon, \dots\}$).

> [!tip] Quick fact
> Every term in an asymptotic expansion is strictly smaller than the preceding term in the limit $\varepsilon \to 0$: $\delta_{n+1}(\varepsilon) = o(\delta_n(\varepsilon))$. Notice that $f = O(\varepsilon^2)$ implies $f = O(\varepsilon)$, whereas $f \sim \varepsilon^2$ fixes both the scaling and the leading coefficient ($1$).

### 1.3 Convergent versus asymptotic series and optimal truncation

In [[Sequences and Infinite Series]], an infinite series $\sum_{n=0}^\infty a_n \varepsilon^n$ is judged by **convergence**: for a fixed $\varepsilon$, does the partial sum $S_N(\varepsilon) = \sum_{n=0}^N a_n \varepsilon^n$ approach $f(\varepsilon)$ as $N \to \infty$? An **asymptotic series** asks the opposite limit: for a **fixed truncation order** $N$, does the remainder vanish faster than the last retained term as $\varepsilon \to 0$?

> [!info] Poincaré asymptotic expansion
> A formal series $\sum_{n=0}^\infty a_n \delta_n(\varepsilon)$ is an **asymptotic expansion** of $f(\varepsilon)$ as $\varepsilon \to 0$, written $f(\varepsilon) \sim \sum_{n=0}^\infty a_n \delta_n(\varepsilon)$, if for every fixed integer $N \ge 0$,
> $$ f(\varepsilon) - \sum_{n=0}^N a_n \delta_n(\varepsilon) = o(\delta_N(\varepsilon)) \quad \text{as } \varepsilon \to 0 $$
> Equivalently, the remainder is at most of the order of the first omitted term: $R_N(\varepsilon) = O(\delta_{N+1}(\varepsilon))$.
>
> *(Bender & Orszag Ch. 3, Sec. 3.5; Hinch Ch. 1, Sec. 1.5)*

This distinction explains one of the most useful surprises in applied mathematics: **an asymptotic series can diverge for every nonzero $\varepsilon$ and still yield 6 to 10 digits of accuracy from its first few terms.** Consider the Stieltjes integral (which arises in transient heat conduction and Laplace transforms)

$$I(\varepsilon) = \int_0^\infty \frac{e^{-t}}{1 + \varepsilon t}\,dt, \qquad \varepsilon > 0$$

Expanding $(1 + \varepsilon t)^{-1} = \sum_{n=0}^N (-1)^n \varepsilon^n t^n + \frac{(-1)^{N+1} \varepsilon^{N+1} t^{N+1}}{1 + \varepsilon t}$ and integrating term by term using $\int_0^\infty t^n e^{-t}\,dt = \Gamma(n+1) = n!$ (from [[Series Solutions and Special Functions]]) gives

$$I(\varepsilon) \sim \sum_{n=0}^\infty (-1)^n n!\,\varepsilon^n = 1 - \varepsilon + 2\varepsilon^2 - 6\varepsilon^3 + 24\varepsilon^4 - \dots$$

By the Ratio Test from [[Sequences and Infinite Series]], $\left|\frac{a_{n+1}}{a_n}\right| = (n+1)\varepsilon \to \infty$ as $n \to \infty$ for every $\varepsilon > 0$, so the radius of convergence is **zero**. Yet because $1 + \varepsilon t \ge 1$ for $t \ge 0$, the exact remainder is strictly bounded by the magnitude of the first omitted term:

$$|R_N(\varepsilon)| = \left|\int_0^\infty \frac{(-\varepsilon t)^{N+1} e^{-t}}{1 + \varepsilon t}\,dt\right| \le (N+1)!\,\varepsilon^{N+1}$$

For a fixed small $\varepsilon$, the terms shrink rapidly until $(n+1)\varepsilon \approx 1$, then grow without bound. Stopping right before the smallest term is called **optimal truncation** (or the rule of the least term), occurring near $N^* \approx \lfloor 1/\varepsilon \rfloor - 1$ *(Bender & Orszag Ch. 3, Sec. 3.5)*.

![[pm-01-asymptotic-vs-convergent.webp|560]]
*Error of the divergent asymptotic series $I(\varepsilon) \sim \sum_{n=0}^N (-1)^n n! \varepsilon^n$ versus truncation order $N$ at $\varepsilon = 0.1$ (left, showing optimal truncation at $N^* = 9$) and fixed-$N$ error scaling as $\varepsilon \to 0^+$ (right).*

> [!tip] Quick fact
> **Convergent vs. asymptotic:** A convergent series fixes $\varepsilon$ and lets $N \to \infty$; an asymptotic series fixes $N$ and lets $\varepsilon \to 0$. For a divergent asymptotic series, adding terms past the smallest term degrades the approximation.

> [!example] Worked Example 2. Optimal truncation of the Stieltjes integral asymptotic series
> Consider $I(\varepsilon) = \int_0^\infty \frac{e^{-t}}{1 + \varepsilon t}\,dt$ at $\varepsilon = 0.1$.
> (a) Determine the optimal truncation index $N^*$ where the terms stop shrinking.
> (b) Evaluate the partial sums $S_0, S_1, S_2, S_3$ and the optimally truncated sum $S_{N^*}$, and compare them with the exact numerical value $I(0.1) = 0.91563334$. *(Bender & Orszag Ch. 3, Sec. 3.5)*
>
> **Basis.** Asymptotic series $S_N(\varepsilon) = \sum_{n=0}^N (-1)^n n!\,\varepsilon^n$ with $\varepsilon = 0.1$.
>
> **Step 1: Find the smallest term using the consecutive-term ratio.**
> Let $T_n = (-1)^n n!\,\varepsilon^n$. Then
> $$ \left|\frac{T_{n+1}}{T_n}\right| = (n + 1)\varepsilon = 0.1(n + 1) $$
> Terms decrease while $0.1(n + 1) < 1$, i.e., $n < 9$. At $n = 9$, $|T_{10}| = |T_9| = 9!(0.1)^9 = 3.6288 \times 10^{-4}$, and for $n \ge 10$ the terms grow. Thus the optimal truncation is $N^* = 9$.
>
> **Step 2: Compute the low-order partial sums.**
> $$ S_0 = 1.000000 \quad (|\text{error}| = 8.44 \times 10^{-2}) $$
> $$ S_1 = 1 - 0.1 = 0.900000 \quad (|\text{error}| = 1.56 \times 10^{-2}) $$
> $$ S_2 = 0.9 + 2(0.01) = 0.920000 \quad (|\text{error}| = 4.37 \times 10^{-3}) $$
> $$ S_3 = 0.92 - 6(0.001) = 0.914000 \quad (|\text{error}| = 1.63 \times 10^{-3}) $$
>
> **Step 3: Compute the optimally truncated sum $S_9$ and verify divergence beyond $N^*$.**
> Summing terms $n = 0$ through $n = 9$:
> $$ S_9 = 0.91545632 \quad (|\text{error}| = 1.77 \times 10^{-4}) $$
> Adding further terms increases the error: $S_{10} = 0.91581920$ ($|\text{error}| = 1.86 \times 10^{-4}$), and $S_{14} = 0.91614811$ ($|\text{error}| = 5.15 \times 10^{-4}$). Notice that even the 3-term expansion $S_2 = 0.9200$ is already within $0.48\%$ of the exact integral.
>
> > [!success] Answer
> > Optimal truncation occurs at $N^* = 9$, where $S_9 = 0.915456$ with absolute error $1.77 \times 10^{-4}$ against $I(0.1) = 0.915633$. Keeping terms past $N = 9$ causes the error to grow because the series diverges.

## 2. Regular and singular perturbation of algebraic equations

Before applying perturbation methods to differential equations, algebraic equations isolate the central structural divide of the entire subject: **regular** versus **singular** perturbations *(Hinch Ch. 1, Sec. 1.2; Bender & Orszag Ch. 7, Sec. 7.2)*.

### 2.1 Regular perturbation of algebraic roots

Consider a polynomial equation $P(x; \varepsilon) = 0$ where setting $\varepsilon = 0$ leaves the degree of the polynomial unchanged. Because the number of roots stays the same and the unperturbed roots are simple ($P_x(x_0; 0) \ne 0$), each root varies smoothly with $\varepsilon$ and has a straightforward power series:

$$x(\varepsilon) = x_0 + \varepsilon x_1 + \varepsilon^2 x_2 + O(\varepsilon^3)$$

Substituting into $P(x; \varepsilon) = 0$ and equating coefficients of each power of $\varepsilon$ to zero turns a nonlinear root-finding problem into one unperturbed equation for $x_0$ followed by **linear** algebraic equations for $x_1, x_2, \dots$ *(Nayfeh Sec. 2.1, p. 28)*.

> [!info] Regular vs. singular perturbation problem
> A problem is a **regular perturbation problem** if its unperturbed limit ($\varepsilon = 0$) has the same qualitative structure (same polynomial degree, same ODE order, same number of solutions and boundary conditions) as the perturbed problem ($\varepsilon > 0$), so a straightforward series $x = x_0 + \varepsilon x_1 + \dots$ captures all solutions smoothly as $\varepsilon \to 0$.
>
> A problem is a **singular perturbation problem** if setting $\varepsilon = 0$ drops the polynomial degree, lowers the order of a differential equation, or changes the solution structure qualitatively so that one or more solutions escape to infinity or vary on a thin $O(\varepsilon^\alpha)$ layer.
>
> *(Bender & Orszag Ch. 7, Sec. 7.2; Hinch Ch. 1, Sec. 1.2)*

> [!example] Worked Example 3. Regular perturbation of a cubic equation
> Find the three-term perturbation expansion (through $O(\varepsilon^2)$) for the root of $x^3 - x + \varepsilon = 0$ that lies near $x_0 = 1$ when $\varepsilon \ll 1$, and test it at $\varepsilon = 0.05$. *(Hinch Ch. 1, Sec. 1.2)*
>
> **Basis.** Regular power-series expansion $x(\varepsilon) = x_0 + \varepsilon x_1 + \varepsilon^2 x_2 + O(\varepsilon^3)$.
>
> **Step 1: Solve the unperturbed problem ($\varepsilon = 0$).**
> $$ x_0^3 - x_0 = x_0(x_0 - 1)(x_0 + 1) = 0 \implies x_0 \in \{-1, 0, 1\} $$
> All three roots are present at $\varepsilon = 0$, so the perturbation is regular. Select the branch $x_0 = 1$.
>
> **Step 2: Expand $x^3$ and collect powers of $\varepsilon$.**
> Substituting $x = 1 + \varepsilon x_1 + \varepsilon^2 x_2 + O(\varepsilon^3)$:
> $$ x^3 = 1 + 3\varepsilon x_1 + \varepsilon^2(3x_2 + 3x_1^2) + O(\varepsilon^3) $$
> Inserting into $x^3 - x + \varepsilon = 0$:
> $$ (1 - 1) + \varepsilon(3x_1 - x_1 + 1) + \varepsilon^2(3x_2 + 3x_1^2 - x_2) + O(\varepsilon^3) = 0 $$
>
> **Step 3: Solve sequentially at $O(\varepsilon)$ and $O(\varepsilon^2)$.**
> At $O(\varepsilon)$:
> $$ 2x_1 + 1 = 0 \implies x_1 = -\frac{1}{2} $$
> At $O(\varepsilon^2)$:
> $$ 2x_2 + 3x_1^2 = 0 \implies 2x_2 + 3\left(-\frac{1}{2}\right)^2 = 0 \implies x_2 = -\frac{3}{8} $$
> Thus
> $$ x(\varepsilon) = 1 - \frac{1}{2}\varepsilon - \frac{3}{8}\varepsilon^2 + O(\varepsilon^3) $$
>
> **Step 4: Evaluate at $\varepsilon = 0.05$ and compare with the exact numerical root.**
> $$ x(0.05) \approx 1 - 0.5(0.05) - 0.375(0.05)^2 = 1 - 0.025 - 0.0009375 = 0.9740625 $$
> The exact root is $x_{\text{exact}} = 0.97399435$, so the $O(\varepsilon^2)$ expansion has absolute error $6.81 \times 10^{-5}$.
>
> > [!success] Answer
> > Near $x_0 = 1$, $x(\varepsilon) = 1 - \frac{1}{2}\varepsilon - \frac{3}{8}\varepsilon^2 + O(\varepsilon^3)$. At $\varepsilon = 0.05$, this gives $0.97406$ versus the exact root $0.97399$ (error $6.8 \times 10^{-5}$).

### 2.2 Singular algebraic perturbations and dominant balance

Now multiply the highest power by $\varepsilon$:

$$\varepsilon x^2 + x - 1 = 0$$

For every $\varepsilon > 0$, this quadratic has **two** roots. When you set $\varepsilon = 0$, the equation degenerates to $x - 1 = 0$, which has only **one** root ($x_0 = 1$). Where did the second root go? As $\varepsilon \to 0$, the quadratic term $\varepsilon x^2$ can remain large enough to balance $x$ or $-1$ only if $x$ itself grows large like a negative power of $\varepsilon$.

To capture escaping roots systematically, use the **method of dominant balance**: introduce a rescaled variable $x = \varepsilon^{-\alpha} X$ with $X = O(1)$ and test which pair of terms can balance each other while all remaining terms are strictly smaller *(Bender & Orszag Ch. 7, Sec. 7.2; Hinch Ch. 1, Sec. 1.3)*.

> [!info] Method of dominant balance (distinguished limits)
> In a singular equation with three or more terms, substitute $x = \varepsilon^{-\alpha} X$ ($X = O(1)$) and equate the exponents of $\varepsilon$ for every possible pair of terms. A candidate value of $\alpha$ is a **consistent dominant balance** if and only if the two balanced terms are strictly larger than (or equal to) every remaining term in the equation as $\varepsilon \to 0$.
>
> *(Bender & Orszag Ch. 7, Sec. 7.2; Holmes Ch. 1, Sec. 1.4)*

For $\varepsilon x^2 + x - 1 = 0$, substituting $x = \varepsilon^{-\alpha} X$ gives three terms of orders $\varepsilon^{1 - 2\alpha}$, $\varepsilon^{-\alpha}$, and $\varepsilon^0$:

1. **Balance term 2 and term 3** ($\varepsilon^{-\alpha} \sim 1 \implies \alpha = 0$): the three orders are $\varepsilon^1, 1, 1$. Since $\varepsilon^1 \ll 1$, this balance is consistent and recovers the **regular root** near $x_0 = 1$.
2. **Balance term 1 and term 2** ($\varepsilon^{1 - 2\alpha} \sim \varepsilon^{-\alpha} \implies \alpha = 1$): the three orders are $\varepsilon^{-1}, \varepsilon^{-1}, 1$. Since $1 \ll \varepsilon^{-1}$, this balance is consistent! Setting $x = X / \varepsilon$ gives $X^2 + X - \varepsilon = 0$, which is now a **regular** perturbation problem for $X$ with unperturbed root $X_0 = -1$ (the nonzero root; $X_0 = 0$ simply returns to the regular branch).
3. **Balance term 1 and term 3** ($\varepsilon^{1 - 2\alpha} \sim 1 \implies \alpha = 1/2$): the three orders are $1, \varepsilon^{-1/2}, 1$. Here the neglected middle term $\varepsilon^{-1/2}$ is **larger** than the balanced terms ($1$), so this balance is inconsistent and discarded.

![[pm-02-algebraic-dominant-balance.webp|560]]
*Exact roots of $\varepsilon x^2 + x - 1 = 0$ versus asymptotic approximations: the regular root $x_1(\varepsilon) \approx 1 - \varepsilon + 2\varepsilon^2$ (left) and the singular root $x_2(\varepsilon) \approx -\varepsilon^{-1} - 1 + \varepsilon$ recovered by dominant balance (right).*

> [!tip] Quick fact
> Dominant balance never guesses. Always check that every neglected term is strictly smaller than the two balanced terms as $\varepsilon \to 0$; any balance where a dropped term is larger is inconsistent and must be rejected.

> [!example] Worked Example 4. Singular perturbation of $\varepsilon x^2 + x - 1 = 0$
> Use perturbation methods and dominant balance to find both roots of $\varepsilon x^2 + x - 1 = 0$ through $O(\varepsilon^2)$, and verify both expansions at $\varepsilon = 0.04$ against the quadratic formula. *(Bender & Orszag Ch. 7, Sec. 7.2)*
>
> **Basis.** Regular expansion for the $O(1)$ root and rescaling $x = X/\varepsilon$ for the singular root.
>
> **Step 1: Regular root ($x = x_0 + \varepsilon x_1 + \varepsilon^2 x_2 + O(\varepsilon^3)$).**
> Substituting into $\varepsilon x^2 + x - 1 = 0$:
> $$ (x_0 - 1) + \varepsilon(x_0^2 + x_1) + \varepsilon^2(2 x_0 x_1 + x_2) + O(\varepsilon^3) = 0 $$
> Solving order by order:
> - $O(1)$: $x_0 = 1$
> - $O(\varepsilon)$: $1^2 + x_1 = 0 \implies x_1 = -1$
> - $O(\varepsilon^2)$: $2(1)(-1) + x_2 = 0 \implies x_2 = 2$
> $$ x_{\text{reg}}(\varepsilon) = 1 - \varepsilon + 2\varepsilon^2 + O(\varepsilon^3) $$
>
> **Step 2: Singular root via dominant balance ($x = X / \varepsilon$).**
> Multiplying $\varepsilon(X/\varepsilon)^2 + (X/\varepsilon) - 1 = 0$ by $\varepsilon$ gives the regular problem $X^2 + X - \varepsilon = 0$. Expanding $X = X_0 + \varepsilon X_1 + \varepsilon^2 X_2 + \varepsilon^3 X_3 + O(\varepsilon^4)$:
> - $O(1)$: $X_0^2 + X_0 = 0 \implies X_0 = -1$ (nonzero branch)
> - $O(\varepsilon)$: $(2 X_0 + 1) X_1 - 1 = 0 \implies (-1) X_1 = 1 \implies X_1 = -1$
> - $O(\varepsilon^2)$: $(2 X_0 + 1) X_2 + X_1^2 = 0 \implies (-1) X_2 + 1 = 0 \implies X_2 = 1$
> - $O(\varepsilon^3)$: $(2 X_0 + 1) X_3 + 2 X_1 X_2 = 0 \implies (-1) X_3 - 2 = 0 \implies X_3 = -2$
> Dividing by $\varepsilon$ returns $x = X/\varepsilon$:
> $$ x_{\text{sing}}(\varepsilon) = -\frac{1}{\varepsilon} - 1 + \varepsilon - 2\varepsilon^2 + O(\varepsilon^3) $$
>
> **Step 3: Check numerically at $\varepsilon = 0.04$.**
> Quadratic formula: $x = \frac{-1 \pm \sqrt{1 + 4(0.04)}}{0.08} = \frac{-1 \pm \sqrt{1.16}}{0.08}$, so $x_{\text{reg,exact}} = 0.962912$ and $x_{\text{sing,exact}} = -25.962912$.
> Perturbation approximations at $\varepsilon = 0.04$:
> $$ x_{\text{reg}}(0.04) \approx 1 - 0.04 + 2(0.04)^2 = 0.963200 \quad (|\text{error}| = 2.88 \times 10^{-4}) $$
> $$ x_{\text{sing}}(0.04) \approx -\frac{1}{0.04} - 1 + 0.04 - 2(0.04)^2 = -25.963200 \quad (|\text{error}| = 2.88 \times 10^{-4}) $$
> Notice also Vieta's check: $x_{\text{reg}} + x_{\text{sing}} = -1/\varepsilon = -25$ holds identically at every order!
>
> > [!success] Answer
> > The two roots are $x_{\text{reg}} = 1 - \varepsilon + 2\varepsilon^2 + O(\varepsilon^3)$ and $x_{\text{sing}} = -\varepsilon^{-1} - 1 + \varepsilon - 2\varepsilon^2 + O(\varepsilon^3)$. At $\varepsilon = 0.04$, they give $0.96320$ and $-25.96320$, both within $2.9 \times 10^{-4}$ of the exact roots ($0.96291$ and $-25.96291$).

## 3. Regular perturbation for ODEs, secular terms, and Lindstedt-Poincaré

### 3.1 Straightforward expansion and the origin of secular terms

Consider a mass attached to a weakly nonlinear cubic spring (the unforced **Duffing oscillator**), nondimensionalized by its linear natural frequency $\omega_0 = \sqrt{k_1 / m}$:

$$\ddot{u} + u + \varepsilon u^3 = 0, \qquad u(0) = A, \quad \dot{u}(0) = 0$$

Physically, a hardening spring ($\varepsilon > 0$) has a strictly positive potential energy $V(u) = \frac{1}{2}u^2 + \frac{1}{4}\varepsilon u^4$ and zero damping, so total mechanical energy $E = \frac{1}{2}\dot{u}^2 + V(u)$ is conserved forever. The true motion $u(t)$ is therefore **strictly periodic and bounded** with $|u(t)| \le A$ for all time $t \ge 0$.

Now try a naive regular expansion $u(t) = u_0(t) + \varepsilon u_1(t) + O(\varepsilon^2)$. Collecting powers of $\varepsilon$:
- At $O(1)$: $\ddot{u}_0 + u_0 = 0$ with $u_0(0) = A$, $\dot{u}_0(0) = 0$, so $u_0(t) = A \cos t$.
- At $O(\varepsilon)$: $\ddot{u}_1 + u_1 = -u_0^3 = -A^3 \cos^3 t$, with $u_1(0) = 0$, $\dot{u}_1(0) = 0$.

Applying the triple-angle identity $\cos^3 t = \frac{3}{4}\cos t + \frac{1}{4}\cos 3t$ exposes the problem immediately:

$$\ddot{u}_1 + u_1 = -\frac{3}{4} A^3 \cos t - \frac{1}{4} A^3 \cos 3t$$

From [[Higher-Order Linear ODEs]], the forcing term $-\frac{3}{4} A^3 \cos t$ drives the harmonic oscillator $\ddot{u}_1 + u_1$ **at its exact natural frequency $\omega = 1$** (resonance!). Solving gives

$$u_1(t) = -\frac{3}{8} A^3 t \sin t + \frac{1}{32} A^3 (\cos 3t - \cos t)$$

The term $-\frac{3}{8} A^3 t \sin t$ grows linearly without bound as $t \to \infty$. Such an unbounded term in a periodic-oscillator expansion is called a **secular term** (from Latin *saeculum*, century, because astronomers first encountered it when expanding planetary orbits over long times). As soon as $t = O(1/\varepsilon)$, the "correction" $\varepsilon u_1(t)$ becomes as large as the leading term $u_0(t)$, violating the asymptotic ordering $\varepsilon u_1 \ll u_0$ even though the exact motion stays bounded by $A$!

Why did this artificial blowup happen? Because the true frequency is slightly shifted, $\omega = 1 + \varepsilon \omega_1 + \dots$, and a naive Taylor expansion in $\varepsilon$ forces the shifted cosine to expand around the unshifted frequency:

$$\cos\big((1 + \varepsilon \omega_1)t\big) = \cos t - \varepsilon \omega_1 t \sin t - \frac{1}{2}\varepsilon^2 \omega_1^2 t^2 \cos t + \dots$$

The secular term $-\varepsilon \omega_1 t \sin t$ is the mathematical signal that **the oscillation frequency depends on $\varepsilon$** *(Strogatz Sec. 7.6; Nayfeh Ch. 7, Sec. 7.1)*.

> [!info] Secular term and nonuniform expansion
> A **secular term** is a term of the form $t^k \cos t$ or $t^k \sin t$ ($k \ge 1$) generated when a perturbation ODE is forced at the natural frequency of its homogeneous operator. An expansion containing secular terms is **nonuniformly valid**: it remains accurate only for short times $t \ll O(1/\varepsilon)$ and breaks down over long time intervals.
>
> *(Nayfeh Ch. 7, Sec. 7.1; Bender & Orszag Ch. 11, Sec. 11.1)*

### 3.2 The Lindstedt-Poincaré (strained-coordinate) method

To keep the approximation uniformly valid for all time on a conservative periodic oscillator, Henri Poincaré and Anders Lindstedt introduced a **strained time variable** $\tau = \omega t$ whose unknown frequency $\omega(\varepsilon)$ is expanded alongside $u(\tau)$ *(Nayfeh Sec. 7.3, p. 164; Holmes Ch. 3, Sec. 3.2)*:

$$\tau = \omega t, \qquad \omega(\varepsilon) = \omega_0 + \varepsilon \omega_1 + \varepsilon^2 \omega_2 + \dots, \qquad u(\tau) = u_0(\tau) + \varepsilon u_1(\tau) + \varepsilon^2 u_2(\tau) + \dots$$

By the chain rule, $\frac{d^2 u}{dt^2} = \omega^2 \frac{d^2 u}{d\tau^2}$. Substituting both expansions into the ODE produces an extra term $-2\omega_0 \omega_1 u_0''$ on the right-hand side of the $O(\varepsilon)$ equation. You then choose the free constant $\omega_1$ so that the coefficient of the resonant forcing ($\cos\tau$ or $\sin\tau$) vanishes identically. Repeating at $O(\varepsilon^2)$ determines $\omega_2$, and so on.

![[pm-03-duffing-secular-vs-lp.webp|560]]
*Duffing oscillator ($\ddot{u} + u + \varepsilon u^3 = 0$, $\varepsilon = 0.15$, $u(0) = 1$, $\dot{u}(0) = 0$): the naive regular expansion blows up via its secular term $-\frac{3}{8}\varepsilon t \sin t$, whereas the Lindstedt-Poincaré approximation stays in phase and bounded alongside the exact numerical solution.*

> [!tip] Quick fact
> **Hardening vs. softening springs:** In the Duffing oscillator $\ddot{u} + u + \varepsilon u^3 = 0$, a hardening spring ($\varepsilon > 0$) increases its frequency with amplitude ($\omega \approx 1 + \frac{3}{8}\varepsilon A^2$), while a softening spring ($\varepsilon < 0$, including the simple pendulum where $\sin\theta \approx \theta - \frac{1}{6}\theta^3$) decreases its frequency with amplitude.

> [!example] Worked Example 5. Duffing oscillator frequency shift via Lindstedt-Poincaré
> Apply the Lindstedt-Poincaré method to $\ddot{u} + u + \varepsilon u^3 = 0$ with $u(0) = A$ and $\dot{u}(0) = 0$ to find the first-order frequency $\omega(\varepsilon)$ and solution $u(t)$. Verify the predicted period $T = 2\pi / \omega$ against the exact energy-integral period at $\varepsilon = 0.1$ and $A = 1$. *(Nayfeh Sec. 7.3, p. 164; Strogatz Sec. 7.6)*
>
> **Basis.** Strained time $\tau = \omega t$ with $\omega = 1 + \varepsilon \omega_1 + O(\varepsilon^2)$ and $u(\tau) = u_0(\tau) + \varepsilon u_1(\tau) + O(\varepsilon^2)$.
>
> **Step 1: Transform the ODE to $\tau = \omega t$.**
> Since $\frac{d^2 u}{dt^2} = \omega^2 u''(\tau)$ (primes denote $d/d\tau$), the ODE becomes
> $$ \omega^2 u'' + u + \varepsilon u^3 = 0, \qquad u(0) = A, \quad u'(0) = 0 $$
>
> **Step 2: Substitute the expansions and separate powers of $\varepsilon$.**
> Expanding $\omega^2 = 1 + 2\varepsilon \omega_1 + O(\varepsilon^2)$:
> $$ (1 + 2\varepsilon \omega_1 + \dots)(u_0'' + \varepsilon u_1'' + \dots) + (u_0 + \varepsilon u_1 + \dots) + \varepsilon u_0^3 + O(\varepsilon^2) = 0 $$
> - $O(1)$: $u_0'' + u_0 = 0$, $u_0(0) = A$, $u_0'(0) = 0 \implies u_0(\tau) = A\cos\tau$.
> - $O(\varepsilon)$: $u_1'' + u_1 = -2\omega_1 u_0'' - u_0^3$, $u_1(0) = 0$, $u_1'(0) = 0$.
>
> **Step 3: Eliminate the secular term at $O(\varepsilon)$.**
> Substitute $u_0'' = -A\cos\tau$ and $u_0^3 = A^3\left(\frac{3}{4}\cos\tau + \frac{1}{4}\cos 3\tau\right)$:
> $$ u_1'' + u_1 = \left(2\omega_1 A - \frac{3}{4} A^3\right)\cos\tau - \frac{1}{4} A^3 \cos 3\tau $$
> To kill the resonant $\cos\tau$ forcing, set its coefficient to zero:
> $$ 2\omega_1 A - \frac{3}{4} A^3 = 0 \implies \omega_1 = \frac{3}{8} A^2 $$
>
> **Step 4: Solve for $u_1(\tau)$ and assemble the uniform approximation.**
> With the resonant term removed, $u_1'' + u_1 = -\frac{1}{4} A^3 \cos 3\tau$. Using undetermined coefficients ($u_{1p} = C\cos 3\tau \implies -8C = -\frac{1}{4}A^3 \implies C = \frac{1}{32}A^3$) and matching $u_1(0) = 0$, $u_1'(0) = 0$:
> $$ u_1(\tau) = \frac{1}{32} A^3 (\cos 3\tau - \cos\tau) $$
> $$ u(t) = A\cos(\omega t) + \frac{\varepsilon A^3}{32}\big(\cos(3\omega t) - \cos(\omega t)\big) + O(\varepsilon^2), \qquad \omega = 1 + \frac{3}{8}\varepsilon A^2 + O(\varepsilon^2) $$
>
> **Step 5: Verify numerically at $\varepsilon = 0.1$, $A = 1$.**
> $$ \omega_{\text{LP}} = 1 + \frac{3}{8}(0.1)(1)^2 = 1.037500, \qquad T_{\text{LP}} = \frac{2\pi}{1.037500} = 6.05608 $$
> Exact numerical quadrature of the energy integral gives $T_{\text{exact}} = 6.06066$ ($\omega_{\text{exact}} = 1.03672$). The one-term frequency correction matches the exact period to $0.076\%$ (carrying one more order gives $\omega = 1 + \frac{3}{8}\varepsilon A^2 - \frac{21}{256}\varepsilon^2 A^4 = 1.03668$, which cuts the period error to $0.0036\%$).
>
> > [!success] Answer
> > The uniform first-order frequency is $\omega = 1 + \frac{3}{8}\varepsilon A^2 + O(\varepsilon^2)$ with $u(t) = A\cos(\omega t) + \frac{\varepsilon A^3}{32}(\cos 3\omega t - \cos\omega t) + O(\varepsilon^2)$. At $\varepsilon = 0.1$ and $A = 1$, $T_{\text{LP}} = 6.0561$ versus $T_{\text{exact}} = 6.0607$ ($0.076\%$ error).

### 3.3 Application: finite-amplitude simple pendulum

A simple pendulum of length $L$ released from rest at angle $\theta_0$ obeys $\ddot{\theta} + \omega_0^2 \sin\theta = 0$, where $\omega_0 = \sqrt{g/L}$. Expanding $\sin\theta = \theta - \frac{1}{6}\theta^3 + \frac{1}{120}\theta^5 - \dots$ reduces the finite-amplitude pendulum directly to a softening Duffing oscillator with $\varepsilon = -1/6$ and amplitude $A = \theta_0$ (in radians). Substituting directly into Worked Example 5 gives the classic **Bernoulli-Lindstedt period correction**:

$$\frac{\omega}{\omega_0} = 1 + \frac{3}{8}\left(-\frac{1}{6}\right)\theta_0^2 + O(\theta_0^4) = 1 - \frac{1}{16}\theta_0^2 + O(\theta_0^4), \qquad \frac{T}{T_0} = 1 + \frac{1}{16}\theta_0^2 + \frac{11}{3072}\theta_0^4 + O(\theta_0^6)$$

> [!example] Worked Example 6. Finite-amplitude period of a simple pendulum
> A simple pendulum of length $L = 1.00\text{ m}$ ($g = 9.81\text{ m/s}^2$) is released from rest at $\theta_0 = 30^\circ$. Compute the small-angle period $T_0$, the first-order Lindstedt-Poincaré period $T_1$, and compare against the exact elliptic-integral period $T_{\text{exact}} = T_0 \frac{2}{\pi} K\big(\sin^2(\theta_0/2)\big)$. *(Nayfeh Sec. 7.3, p. 164)*
>
> **Basis.** $L = 1.00\text{ m}$, $g = 9.81\text{ m/s}^2$, $\theta_0 = 30^\circ = \pi/6\text{ rad} = 0.523599\text{ rad}$.
>
> **Step 1: Compute the small-angle linear period $T_0$.**
> $$ T_0 = 2\pi\sqrt{\frac{L}{g}} = 2\pi\sqrt{\frac{1.00\text{ m}}{9.81\text{ m/s}^2}} = 2.00607\text{ s} $$
>
> **Step 2: Apply the first-order Lindstedt-Poincaré correction.**
> $$ \frac{T_1}{T_0} = 1 + \frac{1}{16}\theta_0^2 = 1 + \frac{1}{16}\left(\frac{\pi}{6}\right)^2 = 1 + 0.017135 = 1.017135 $$
> $$ T_1 = 2.00607\text{ s} \times 1.017135 = 2.04044\text{ s} $$
>
> **Step 3: Compare with the exact elliptic-integral period.**
> With $k = \sin(15^\circ) = 0.258819$, the exact period is $T_{\text{exact}} = 2.04099\text{ s}$ ($T_{\text{exact}}/T_0 = 1.017409$). The linear small-angle formula underpredicts the period by $1.71\%$, whereas the single perturbation term $\frac{1}{16}\theta_0^2$ reduces the error to $0.027\%$.
>
> > [!success] Answer
> > $T_0 = 2.0061\text{ s}$, $T_1 = 2.0404\text{ s}$, and $T_{\text{exact}} = 2.0410\text{ s}$. Adding the single perturbation correction $\frac{1}{16}\theta_0^2$ cuts the period error at $30^\circ$ from $1.71\%$ down to $0.027\%$.

## 4. The method of multiple scales (two-timing)

### 4.1 Why Lindstedt-Poincaré cannot handle damping or limit cycles

The Lindstedt-Poincaré method fixes one thing: a constant frequency shift $\omega(\varepsilon)$ on a periodic orbit of fixed amplitude. Now consider two mechanical oscillators whose **amplitude changes slowly over many cycles**:
1. A lightly damped mass-spring system: $\ddot{u} + 2\varepsilon \dot{u} + u = 0$, where amplitude decays as $e^{-\varepsilon t}$.
2. A self-excited mechanical or aeroelastic oscillator modeled by the **van der Pol equation**: $\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$, where damping is negative for $|u| < 1$ (feeding energy into small oscillations, like flow-induced flutter or stick-slip friction) and positive for $|u| > 1$ (dissipating energy from large swings), so every trajectory approaches a single self-sustained **limit cycle**.

In both systems, two distinct clocks operate at once: a **fast oscillation clock** $T_0 = t$ (period $\sim 2\pi$) and a **slow amplitude-modulation clock** $T_1 = \varepsilon t$ (characteristic decay or growth time $\sim 1/\varepsilon$). Stretching time by a single constant $\omega(\varepsilon)$ cannot represent a decaying or growing envelope. The **method of multiple scales** (or **two-timing**) treats $T_0$ and $T_1$ as independent variables during the perturbation expansion *(Bender & Orszag Ch. 11, Sec. 11.1; Nayfeh Sec. 7.4, p. 166; Strogatz Sec. 7.6)*.

### 4.2 Fast-slow chain rule and solvability conditions

Define the fast time $T_0 = t$ and slow time $T_1 = \varepsilon t$, and write $u(t; \varepsilon) = u_0(T_0, T_1) + \varepsilon u_1(T_0, T_1) + O(\varepsilon^2)$. By the multivariable chain rule:

$$\frac{d}{dt} = \frac{\partial}{\partial T_0} + \varepsilon \frac{\partial}{\partial T_1} = D_0 + \varepsilon D_1$$

$$\frac{d^2}{dt^2} = D_0^2 + 2\varepsilon D_0 D_1 + \varepsilon^2 D_1^2$$

where $D_k = \partial / \partial T_k$. At $O(1)$, the harmonic oscillator $(D_0^2 + 1)u_0 = 0$ has general solution

$$u_0(T_0, T_1) = A(T_1)\cos\!\big(T_0 + \phi(T_1)\big) \quad \text{or equivalently} \quad u_0(T_0, T_1) = a(T_1)e^{i T_0} + \bar{a}(T_1)e^{-i T_0}$$

Because $T_1$ is held constant during $T_0$-integration, the amplitude $A(T_1)$ and phase $\phi(T_1)$ are free functions of the slow time $T_1$. Substituting $u_0$ into the $O(\varepsilon)$ equation produces resonant terms proportional to $\cos(T_0 + \phi)$ and $\sin(T_0 + \phi)$ (or $e^{\pm i T_0}$). Setting the coefficients of **both** resonant harmonics to zero yields two first-order ODEs (**solvability conditions**) for $dA/dT_1$ and $d\phi/dT_1$.

> [!info] Solvability condition (secular-term elimination)
> In the method of multiple scales, the **solvability condition** at $O(\varepsilon)$ requires the forcing term of $(D_0^2 + 1)u_1 = F_1(T_0, T_1)$ to be orthogonal to the homogeneous solutions $\cos T_0$ and $\sin T_0$ over one fast period $2\pi$:
> $$ \int_0^{2\pi} F_1(T_0, T_1)\cos T_0\,dT_0 = 0, \qquad \int_0^{2\pi} F_1(T_0, T_1)\sin T_0\,dT_0 = 0 $$
> Equivalently, the coefficients of $\cos(T_0 + \phi)$ and $\sin(T_0 + \phi)$ in $F_1$ must vanish identically. This converts secular-term removal into closed slow-time ODEs for amplitude $A(T_1)$ and phase $\phi(T_1)$.
>
> *(Bender & Orszag Ch. 11, Sec. 11.1; Holmes Ch. 3, Sec. 3.3)*

> [!tip] Quick fact
> **Lindstedt-Poincaré vs. Multiple Scales:** Use Lindstedt-Poincaré when you only need the period or frequency shift of a conservative periodic oscillator. Use Multiple Scales whenever amplitude evolves slowly (damping, growth, transients, or limit cycles); it automatically recovers the Lindstedt-Poincaré frequency shift through $\phi(T_1)$ as a special case.

> [!example] Worked Example 7. Weakly damped linear oscillator via multiple scales
> Use the method of multiple scales ($T_0 = t$, $T_1 = \varepsilon t$) to solve $\ddot{u} + 2\varepsilon \dot{u} + u = 0$ with $u(0) = 1$ and $\dot{u}(0) = 0$ through $O(\varepsilon)$, and compare with the exact closed-form solution at $\varepsilon = 0.05$ for $t = 10$ and $t = 20$. *(Strogatz Sec. 7.6; Bender & Orszag Ch. 11, Sec. 11.1)*
>
> **Basis.** Two-scale expansion $u = u_0(T_0, T_1) + \varepsilon u_1(T_0, T_1) + O(\varepsilon^2)$ with $\frac{d}{dt} = D_0 + \varepsilon D_1$.
>
> **Step 1: Expand the ODE and collect powers of $\varepsilon$.**
> $$ (D_0^2 + 2\varepsilon D_0 D_1 + \varepsilon^2 D_1^2)(u_0 + \varepsilon u_1) + 2\varepsilon(D_0 + \varepsilon D_1)(u_0 + \varepsilon u_1) + (u_0 + \varepsilon u_1) = 0 $$
> - $O(1)$: $(D_0^2 + 1)u_0 = 0$, with $u_0(0,0) = 1$ and $D_0 u_0(0,0) = 0$.
> - $O(\varepsilon)$: $(D_0^2 + 1)u_1 = -2 D_0 D_1 u_0 - 2 D_0 u_0$, with $u_1(0,0) = 0$ and $D_0 u_1(0,0) + D_1 u_0(0,0) = 0$.
>
> **Step 2: Write the $O(1)$ solution and enforce the $O(\varepsilon)$ solvability condition.**
> Take $u_0(T_0, T_1) = A(T_1)\cos T_0 + B(T_1)\sin T_0$ with $A(0) = 1$, $B(0) = 0$. Then:
> $$ D_0 u_0 = -A\sin T_0 + B\cos T_0, \qquad D_0 D_1 u_0 = -A'\sin T_0 + B'\cos T_0 $$
> Substituting into the $O(\varepsilon)$ right-hand side:
> $$ (D_0^2 + 1)u_1 = 2(A' + A)\sin T_0 - 2(B' + B)\cos T_0 $$
> Setting both secular coefficients to zero gives:
> $$ A' + A = 0, \; A(0) = 1 \implies A(T_1) = e^{-T_1} $$
> $$ B' + B = 0, \; B(0) = 0 \implies B(T_1) = 0 $$
> Thus the leading-order uniform solution is $u_0(t) = e^{-\varepsilon t}\cos t$.
>
> **Step 3: Solve at $O(\varepsilon)$ for the initial-velocity correction.**
> With the right-hand side zero, $(D_0^2 + 1)u_1 = 0$, so $u_1(T_0, T_1) = C(T_1)\cos T_0 + D(T_1)\sin T_0$. At $t = 0$:
> $$ u_1(0,0) = 0 \implies C(0) = 0 $$
> $$ D_0 u_1(0,0) + D_1 u_0(0,0) = 0 \implies D(0) + A'(0) = 0 \implies D(0) = 1 $$
> Carrying the $O(\varepsilon^2)$ solvability condition yields $D(T_1) = e^{-T_1}$ (and a slow frequency drift $-\frac{1}{2}\varepsilon^2 t$ matching $\sqrt{1 - \varepsilon^2} \approx 1 - \frac{1}{2}\varepsilon^2$). Hence through $O(\varepsilon)$:
> $$ u(t) \approx e^{-\varepsilon t}(\cos t + \varepsilon \sin t) $$
>
> **Step 4: Compare numerically against the exact solution at $\varepsilon = 0.05$.**
> Exact solution: $u_{\text{exact}}(t) = e^{-\varepsilon t}\left(\cos(\omega_d t) + \frac{\varepsilon}{\omega_d}\sin(\omega_d t)\right)$ with $\omega_d = \sqrt{1 - 0.05^2} = 0.998749$.
> - At $t = 10$: $u_{\text{exact}} = -0.52921$, $u_0 = -0.50892$ (error $0.0203$), $u_0 + \varepsilon u_1 = -0.52542$ (error $0.0038$).
> - At $t = 20$: $u_{\text{exact}} = +0.17510$, $u_0 = +0.15013$ (error $0.0250$), $u_0 + \varepsilon u_1 = +0.16692$ (error $0.0082$).
>
> > [!success] Answer
> > Multiple scales yields $u(t) = e^{-\varepsilon t}(\cos t + \varepsilon \sin t) + O(\varepsilon^2)$, capturing the exact exponential envelope $e^{-\varepsilon t}$ uniformly for $t = O(1/\varepsilon)$ (at $\varepsilon = 0.05$, error is $0.0038$ at $t = 10$ and $0.0082$ at $t = 20$).

### 4.3 Self-excited oscillations: the van der Pol limit cycle

The van der Pol equation $\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$ is the canonical model of self-excited vibration in mechanical and electrical systems. Applying $u_0 = A(T_1)\cos(T_0 + \phi(T_1))$ with $\psi = T_0 + \phi(T_1)$ gives:

$$u_0^2 D_0 u_0 = -A^3 \cos^2\psi \sin\psi = -\frac{A^3}{4}(\sin\psi + \sin 3\psi)$$

Eliminating the $\cos\psi$ and $\sin\psi$ terms at $O(\varepsilon)$ yields two decoupled slow-time equations *(Nayfeh Sec. 7.4, p. 166; Strogatz Sec. 7.6)*:

$$\frac{dA}{dT_1} = \frac{1}{2}A\left(1 - \frac{A^2}{4}\right), \qquad \frac{d\phi}{dT_1} = 0$$

The amplitude equation is a separable Bernoulli ODE (from [[First-Order ODEs]]). Its fixed points are $A = 0$ (unstable) and $A = 2$ (globally attracting for every $A_0 > 0$). Solving by separation of variables gives the exact slow-time envelope:

$$A(T_1) = \frac{2}{\sqrt{1 + \left(\frac{4}{A_0^2} - 1\right)e^{-T_1}}}, \qquad T_1 = \varepsilon t$$

![[pm-04-multiple-scales-vdp.webp|560]]
*Van der Pol oscillator ($\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$, $\varepsilon = 0.1$): exact numerical oscillations starting from $u(0) = 0.5$ (left) and $u(0) = 3.0$ (right) stay tightly bounded by the analytical multiple-scales envelope $\pm A(\varepsilon t)$ as both converge to the limit cycle $A = 2$.*

> [!example] Worked Example 8. Van der Pol limit-cycle amplitude evolution
> For the van der Pol oscillator $\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$ with $\varepsilon = 0.1$, $u(0) = 0.5$, and $\dot{u}(0) = 0$:
> (a) Derive the slow-time amplitude equation $\frac{dA}{dT_1} = \frac{1}{2}A(1 - A^2/4)$ and solve it for $A(T_1)$.
> (b) Compute the predicted oscillation peak amplitude at the 3rd, 4th, and 6th oscillation crests ($t = 18.85$, $25.12$, and $37.64$) and compare with numerical integration. *(Strogatz Sec. 7.6)*
>
> **Basis.** $T_0 = t$, $T_1 = \varepsilon t$, $\varepsilon = 0.1$, $A_0 = 0.5$, $\phi(0) = 0$.
>
> **Step 1: Write the $O(1)$ and $O(\varepsilon)$ equations.**
> At $O(1)$: $u_0 = A(T_1)\cos\psi$, where $\psi = T_0 + \phi(T_1)$.
> At $O(\varepsilon)$:
> $$ (D_0^2 + 1)u_1 = -2 D_0 D_1 u_0 - (u_0^2 - 1)D_0 u_0 $$
> Computing each term:
> $$ -2 D_0 D_1 u_0 = 2 A'\sin\psi + 2 A \phi'\cos\psi $$
> $$ -(u_0^2 - 1)D_0 u_0 = \left(A^2\cos^2\psi - 1\right)A\sin\psi = A\left(\frac{A^2}{4} - 1\right)\sin\psi + \frac{A^3}{4}\sin 3\psi $$
>
> **Step 2: Apply the solvability conditions.**
> Collecting the $\cos\psi$ and $\sin\psi$ coefficients and setting each to zero:
> $$ 2 A \phi' = 0 \implies \phi(T_1) = \phi(0) = 0 $$
> $$ 2 A' + A\left(\frac{A^2}{4} - 1\right) = 0 \implies \frac{dA}{dT_1} = \frac{1}{2}A\left(1 - \frac{A^2}{4}\right) $$
>
> **Step 3: Solve the separable ODE for $A(T_1)$ with $A(0) = A_0 = 0.5$.**
> Let $v = A^{-2}$, so $dv/dT_1 = -2 A^{-3} A' = -v + 1/4$. Integrating with $v(0) = 1/0.5^2 = 4$:
> $$ v(T_1) = \frac{1}{4} + \left(4 - \frac{1}{4}\right)e^{-T_1} = \frac{1}{4}\left(1 + 15 e^{-T_1}\right) \implies A(T_1) = \frac{2}{\sqrt{1 + 15 e^{-T_1}}} $$
>
> **Step 4: Evaluate at the oscillation crests and compare with numerical integration.**
> - At $t = 18.85$ ($T_1 = 1.885$): $A(1.885) = 2 / \sqrt{1 + 15 e^{-1.885}} = 1.1047$ (numerical peak: $1.1040$, error $0.06\%$).
> - At $t = 25.12$ ($T_1 = 2.512$): $A(2.512) = 2 / \sqrt{1 + 15 e^{-2.512}} = 1.3434$ (numerical peak: $1.3425$, error $0.07\%$).
> - At $t = 37.64$ ($T_1 = 3.764$): $A(3.764) = 2 / \sqrt{1 + 15 e^{-3.764}} = 1.7227$ (numerical peak: $1.7225$, error $0.01\%$).
>
> > [!success] Answer
> > The slow amplitude obeys $A(\varepsilon t) = 2/\sqrt{1 + 15 e^{-\varepsilon t}}$, and approaches the limit cycle $A = 2$. At $t = 18.85, 25.12, 37.64$, the formula predicts $1.1047, 1.3434, 1.7227$, which agrees with numerical integration to within $0.07\%$.

## 5. Singular perturbations of ODEs and matched asymptotic expansions

### 5.1 Boundary layers in fluid mechanics and convection-diffusion

Consider steady one-dimensional convection-diffusion of heat or momentum in a fluid moving at speed $U$ over a domain $0 \le x \le L$, where thermal or viscous diffusivity $\nu$ is very small compared with $U L$. Nondimensionalizing by $L$ and $U$ puts the inverse Péclet or inverse Reynolds number $\varepsilon = \nu / (U L) \ll 1$ directly in front of the highest derivative:

$$\varepsilon y'' + a(x) y' + b(x) y = 0, \qquad y(0) = \alpha, \quad y(1) = \beta$$

Setting $\varepsilon = 0$ drops the second-order ODE to a **first-order** ODE $a(x) y_{\text{out}}' + b(x) y_{\text{out}} = 0$. A first-order ODE has only **one** integration constant, so it cannot satisfy both boundary conditions $y(0) = \alpha$ and $y(1) = \beta$ at once!

Physically, this is **Ludwig Prandtl's 1904 boundary-layer discovery** in fluid mechanics. Away from a solid wall (the **outer region**), viscosity is negligible ($\varepsilon y'' \approx 0$) and the fluid behaves as inviscid potential flow. Right next to the wall, however, the no-slip condition forces the velocity to drop sharply from the outer free-stream value to zero over a razor-thin **boundary layer** of thickness $\delta = O(\varepsilon^\gamma)$ (for our linear ODE, $\delta = O(\varepsilon)$; for laminar flat-plate Navier-Stokes flow, $\delta / L = O(\text{Re}^{-1/2})$). Inside that thin layer, $y''$ becomes huge ($O(\varepsilon^{-2})$), bringing the viscous term $\varepsilon y''$ back into dominant balance with $a(x)y'$ *(Bender & Orszag Sec. 9.1, p. 419; Holmes Ch. 2, Sec. 2.1)*.

> [!info] Outer solution, inner solution, and boundary layer
> For a singularly perturbed BVP $\varepsilon y'' + a(x)y' + b(x)y = 0$ on $[0, 1]$:
> - The **outer solution** $y_{\text{out}}(x)$ solves the reduced ($\varepsilon = 0$) equation away from the layer and satisfies the boundary condition at the **non-layer** endpoint.
> - The **boundary layer** is a thin region of thickness $O(\varepsilon)$ (or $O(\varepsilon^\alpha)$) where $y(x)$ changes rapidly to satisfy the remaining boundary condition.
> - The **inner solution** $y_{\text{in}}(X)$ is obtained by magnifying the layer with the stretched coordinate $X = (x - x_{\text{BL}})/\varepsilon^\alpha$ and solving the leading-order inner ODE.
>
> *(Bender & Orszag Ch. 9, Sec. 9.2; Hinch Ch. 5, Sec. 5.1)*

### 5.2 Locating the boundary layer, Prandtl matching, and composite expansions

How do you know whether the boundary layer sits at the left endpoint $x = 0$ or the right endpoint $x = 1$? Check the sign of $a(x)$ on $[0, 1]$ (assuming $a(x) \ne 0$):
- If $a(x) > 0$ on $[0, 1]$, stretch near $x = 0$ with $X = x/\varepsilon$. The inner ODE $Y''(X) + a(0) Y'(X) = 0$ has exponential term $e^{-a(0)X}$, which **decays** as $X \to +\infty$ and can match smoothly onto the outer solution! If you tried placing the layer at $x = 1$ with $\tilde{X} = (1 - x)/\varepsilon$, you would get $e^{+a(1)\tilde{X}}$, which blows up exponentially and cannot match.
- Therefore: **$a(x) > 0 \implies$ boundary layer at $x = 0$** (outer solution satisfies $y_{\text{out}}(1) = \beta$). Conversely, **$a(x) < 0 \implies$ boundary layer at $x = 1$** (outer solution satisfies $y_{\text{out}}(0) = \alpha$).

> [!tip] Quick fact
> **Sign rule for boundary-layer location** in $\varepsilon y'' + a(x)y' + b(x)y = 0$ on $[0, 1]$ (with $\varepsilon > 0$):
> - $a(x) > 0 \implies$ boundary layer at the **left** ($x = 0$); outer solution uses $y(1) = \beta$.
> - $a(x) < 0 \implies$ boundary layer at the **right** ($x = 1$); outer solution uses $y(0) = \alpha$.
> - If $a(x)$ changes sign at an interior point $x_0 \in (0, 1)$, an **internal transition layer** (or shock/turning layer) can form around $x_0$.

Once you have $y_{\text{out}}(x)$ (satisfying the outer BC) and $y_{\text{in}}(X)$ (satisfying the layer BC with one remaining free constant $C$), fix $C$ using the **Prandtl matching condition** in the overlap region ($\varepsilon \ll x \ll 1$, where $x \to 0^+$ while $X = x/\varepsilon \to +\infty$):

$$\lim_{X \to \infty} y_{\text{in}}(X) = \lim_{x \to 0^+} y_{\text{out}}(x) = y_{\text{match}}$$

Finally, add the outer and inner solutions and subtract their common overlap limit $y_{\text{match}}$ (so it is not double-counted) to obtain a single **uniformly valid composite expansion** over the entire interval $[0, 1]$:

$$y_{\text{comp}}(x) = y_{\text{out}}(x) + y_{\text{in}}(x/\varepsilon) - y_{\text{match}}$$

Check both limits: as $x \to 0$, $y_{\text{out}}(x) \to y_{\text{match}}$, leaving $y_{\text{comp}}(x) \approx y_{\text{in}}(x/\varepsilon)$; for $x = O(1)$, $y_{\text{in}}(x/\varepsilon) \to y_{\text{match}}$, so $y_{\text{comp}}(x) \approx y_{\text{out}}(x)$ *(Bender & Orszag Ch. 9, Sec. 9.3; Holmes Ch. 2, Sec. 2.2)*.

![[pm-05-boundary-layer-matching.webp|560]]
*Matched asymptotic expansion for $\varepsilon y'' + 2y' + y = 0$ with $y(0) = 0, y(1) = 1$ at $\varepsilon = 0.04$: global comparison on $[0, 1]$ (left) and zoomed view of the $O(\varepsilon)$ boundary layer near $x = 0$ (right), where the composite solution tracks the exact solution to within $0.007$ across the full interval.*

> [!example] Worked Example 9. Matched asymptotic expansion for a convection-diffusion BVP
> Construct the leading-order uniformly valid composite expansion for the singularly perturbed BVP
> $$ \varepsilon y'' + 2 y' + y = 0, \qquad y(0) = 0, \quad y(1) = 1 \qquad (0 < \varepsilon \ll 1) $$
> Evaluate $y_{\text{comp}}(x)$ at $x = 0.02, 0.10, 0.50$ for $\varepsilon = 0.04$ and compare against the exact analytical solution. *(Bender & Orszag Sec. 9.1, p. 419; Holmes Ch. 2, Sec. 2.2)*
>
> **Basis.** $a(x) = 2 > 0$ on $[0, 1]$, so the boundary layer lies at $x = 0$ with thickness $O(\varepsilon)$.
>
> **Step 1: Solve the outer problem ($\varepsilon = 0$) using the right BC $y(1) = 1$.**
> $$ 2 y_{\text{out}}' + y_{\text{out}} = 0 \implies y_{\text{out}}(x) = C_1 e^{-x/2} $$
> Applying $y_{\text{out}}(1) = 1$ gives $C_1 = e^{1/2}$, so
> $$ y_{\text{out}}(x) = e^{(1 - x)/2} $$
> Note that $y_{\text{out}}(0) = e^{1/2} \approx 1.64872 \ne 0$, which confirms the boundary layer at $x = 0$.
>
> **Step 2: Rescale the inner region ($X = x/\varepsilon$) and solve using the left BC $y(0) = 0$.**
> With $d/dx = \varepsilon^{-1} d/dX$ and $d^2/dx^2 = \varepsilon^{-2} d^2/dX^2$:
> $$ \varepsilon\left(\frac{1}{\varepsilon^2} Y''\right) + 2\left(\frac{1}{\varepsilon} Y'\right) + Y = 0 \implies Y'' + 2 Y' + \varepsilon Y = 0 $$
> At leading order ($\varepsilon \to 0$): $Y_0'' + 2 Y_0' = 0$ with $Y_0(0) = 0$. Integrating gives
> $$ Y_0(X) = C_2\left(1 - e^{-2X}\right) $$
>
> **Step 3: Match inner and outer solutions.**
> $$ y_{\text{match}} = \lim_{X \to \infty} Y_0(X) = C_2 = \lim_{x \to 0^+} y_{\text{out}}(x) = e^{1/2} $$
> Hence $y_{\text{in}}(x/\varepsilon) = e^{1/2}\left(1 - e^{-2x/\varepsilon}\right)$.
>
> **Step 4: Form the uniformly valid composite expansion.**
> $$ y_{\text{comp}}(x) = y_{\text{out}}(x) + y_{\text{in}}(x/\varepsilon) - y_{\text{match}} = e^{(1 - x)/2} + e^{1/2}\left(1 - e^{-2x/\varepsilon}\right) - e^{1/2} = e^{(1 - x)/2} - e^{1/2 - 2x/\varepsilon} $$
>
> **Step 5: Verify numerically at $\varepsilon = 0.04$ against the exact solution.**
> The characteristic equation $0.04 r^2 + 2 r + 1 = 0$ has exact roots $r_1 = -0.505103$ and $r_2 = -49.494897$, so $y_{\text{exact}}(x) = (e^{r_1 x} - e^{r_2 x}) / (e^{r_1} - e^{r_2})$.
> - At $x = 0.02$ (inside layer): $y_{\text{comp}} = 1.02579$ vs. $y_{\text{exact}} = 1.02468$ (error $0.11\%$).
> - At $x = 0.10$ (edge of layer): $y_{\text{comp}} = 1.55720$ vs. $y_{\text{exact}} = 1.56379$ (error $0.42\%$).
> - At $x = 0.50$ (outer region): $y_{\text{comp}} = 1.28403$ vs. $y_{\text{exact}} = 1.28731$ (error $0.25\%$).
> Across all of $[0, 1]$, the maximum absolute error is $0.00671 = O(\varepsilon)$.
>
> > [!success] Answer
> > The uniformly valid composite expansion is $y_{\text{comp}}(x) = e^{(1 - x)/2} - e^{1/2 - 2x/\varepsilon}$. At $\varepsilon = 0.04$, it agrees with the exact solution to within $0.42\%$ at $x = 0.02, 0.10, 0.50$ (maximum error $0.0067$ on $[0, 1]$).

## 6. WKB (Liouville-Green) theory and asymptotic integrals in mechanics

### 6.1 Rapid oscillations in slowly varying media: the WKB method

In mechanical vibrations and acoustics, waves often travel through a **slowly varying medium**: a stretched cable with nonuniform mass density $\rho(x)$, a tapered rod in high-frequency axial vibration, or a beam on a spatially varying elastic foundation. Nondimensionalizing such high-frequency problems yields the canonical **WKB equation** (named after Wentzel, Kramers, and Brillouin, and earlier developed by Liouville and Green):

$$\varepsilon^2 y''(x) + Q(x) y(x) = 0, \qquad 0 < \varepsilon \ll 1$$

Because $\varepsilon^2$ multiplies $y''$, this is a singular perturbation problem. Unlike the boundary-layer equation in Section 5, there is no $y'$ term, so the solution oscillates rapidly across the **entire** domain (when $Q(x) > 0$) or grows/decays rapidly everywhere (when $Q(x) < 0$), with local wavenumber $k(x) = \sqrt{Q(x)} / \varepsilon$ changing slowly with $x$.

To capture a rapid phase and slowly varying amplitude, substitute the **WKB exponential ansatz** *(Bender & Orszag Ch. 10, Sec. 10.1; Holmes Ch. 4, Sec. 4.1)*:

$$y(x) = \exp\!\left[\frac{1}{\varepsilon}\left(S_0(x) + \varepsilon S_1(x) + \varepsilon^2 S_2(x) + \dots\right)\right]$$

Differentiating twice gives $y'' = \left[\frac{1}{\varepsilon^2}(S_0' + \varepsilon S_1' + \dots)^2 + \frac{1}{\varepsilon}(S_0'' + \varepsilon S_1'' + \dots)\right]y$. Substituting into $\varepsilon^2 y'' + Q(x)y = 0$ and separating powers of $\varepsilon$:
- **$O(1)$ (Eikonal equation):** $(S_0')^2 + Q(x) = 0 \implies S_0(x) = \pm i \int^x \sqrt{Q(s)}\,ds$ (for $Q > 0$).
- **$O(\varepsilon)$ (Transport equation):** $2 S_0' S_1' + S_0'' = 0 \implies S_1' = -\frac{S_0''}{2 S_0'} = -\frac{1}{4}\frac{Q'(x)}{Q(x)} \implies S_1(x) = -\frac{1}{4}\ln Q(x)$.

Combining $S_0$ and $S_1$ yields the **physical-optics WKB approximation** (valid wherever $Q(x) \ne 0$):

$$y_{\text{WKB}}(x) = \frac{1}{[Q(x)]^{1/4}}\left[c_1 \cos\!\left(\frac{1}{\varepsilon}\int_{x_0}^x \sqrt{Q(s)}\,ds\right) + c_2 \sin\!\left(\frac{1}{\varepsilon}\int_{x_0}^x \sqrt{Q(s)}\,ds\right)\right] \quad (Q(x) > 0)$$

For $Q(x) < 0$ (evanescent/exponential region), replace $Q(x)$ by $|Q(x)|$ and $\cos, \sin$ by $\exp\left(\pm \frac{1}{\varepsilon}\int \sqrt{|Q(s)|}\,ds\right)$.

Physically, the amplitude factor $Q(x)^{-1/4}$ expresses **conservation of wave energy flux**: as a wave enters a stiffer or denser region where local wavenumber $\sqrt{Q(x)}$ increases, the wave shortens in wavelength and drops in amplitude as $Q(x)^{-1/4}$ so average energy transport remains constant *(Bender & Orszag Ch. 10, Sec. 10.1)*.

![[pm-06-wkb-vs-exact.webp|560]]
*Physical-optics WKB approximation for $\varepsilon^2 y'' + (1+x)^2 y = 0$ ($\varepsilon = 0.08$, $y(0) = 0, y'(0) = 1/\varepsilon$): the analytical WKB curve overlays the exact numerical solution across all oscillations while the amplitude envelope decays cleanly as $Q(x)^{-1/4} = (1+x)^{-1/2}$.*

> [!info] WKB (Liouville-Green) approximation
> For $\varepsilon^2 y'' + Q(x)y = 0$ with $Q(x) > 0$ smooth and nonvanishing, the leading-order **WKB approximation** is
> $$ y(x) \sim Q(x)^{-1/4}\left[c_1 \cos\!\left(\frac{1}{\varepsilon}\int_{x_0}^x \sqrt{Q(s)}\,ds\right) + c_2 \sin\!\left(\frac{1}{\varepsilon}\int_{x_0}^x \sqrt{Q(s)}\,ds\right)\right] $$
> It stays uniformly accurate whenever the wavelength changes slowly over one cycle: $\varepsilon |Q'| \ll Q^{3/2}$.
>
> *(Bender & Orszag Ch. 10, Sec. 10.1; Hinch Ch. 7, Sec. 7.4)*

### 6.2 Turning points, Airy connection, and large-$x$ Bessel asymptotics

Look at the amplitude factor $Q(x)^{-1/4}$: wherever $Q(x_0) = 0$, the WKB formula blows up! A point $x_0$ where $Q(x_0) = 0$ is a **turning point**, where the solution transitions from oscillatory ($Q > 0$) to exponential ($Q < 0$). Linearizing $Q(x) \approx Q'(x_0)(x - x_0)$ in a thin $O(\varepsilon^{2/3})$ neighborhood of a simple turning point transforms $\varepsilon^2 y'' + Q(x)y = 0$ directly into **Airy's equation** $Y'' - \xi Y = 0$ from [[Series Solutions and Special Functions]]! Matching the inner Airy functions $\text{Ai}(\xi)$ and $\text{Bi}(\xi)$ to the outer WKB solutions across $x_0$ produces the WKB connection formulas (introducing a characteristic $\pi/4$ phase shift).

WKB theory also explains the large-$x$ behavior of **Bessel functions** from [[Series Solutions and Special Functions]], where $x = \infty$ is an **irregular singular point** that Frobenius series cannot reach. Converting Bessel's equation $x^2 y'' + x y' + (x^2 - \nu^2)y = 0$ to normal form via $y(x) = x^{-1/2} u(x)$ gives

$$u'' + \left(1 - \frac{\nu^2 - 1/4}{x^2}\right) u = 0$$

For large $x$, $Q(x) \to 1$, so $u(x) \sim C\cos(x + \delta)$, recovering the classic large-$x$ asymptotic envelope $J_\nu(x) \sim \sqrt{\frac{2}{\pi x}}\cos\!\left(x - \frac{\nu\pi}{2} - \frac{\pi}{4}\right)$ without needing hundreds of power-series terms.

> [!tip] Quick fact
> **WKB eigenvalue rule (Sturm-Liouville bridge):** For a Sturm-Liouville eigenvalue problem $y'' + \lambda q(x) y = 0$ on $[a, b]$ with $y(a) = y(b) = 0$ and $q(x) > 0$ (no turning points), setting $\varepsilon = \lambda^{-1/2}$ forces the total WKB phase across $[a, b]$ to equal $n\pi$:
> $$ \sqrt{\lambda_n}\int_a^b \sqrt{q(x)}\,dx \approx n\pi \implies \lambda_n \approx \left(\frac{n\pi}{\int_a^b \sqrt{q(x)}\,dx}\right)^2, \qquad n = 1, 2, 3, \dots $$
> Accuracy improves rapidly with mode number $n$, and even $n = 1$ is typically within $1\%$ to $4\%$.

> [!example] Worked Example 10. WKB eigenvalues of a nonuniform vibrating string
> A taut string of length $L = 1$ has nonuniform linear mass density proportional to $q(x) = (1 + x)^2$ on $[0, 1]$ and fixed ends $y(0) = y(1) = 0$. Its natural-frequency eigenvalue problem (from [[Series Solutions and Special Functions]]) is
> $$ y'' + \lambda (1 + x)^2 y = 0, \qquad y(0) = 0, \quad y(1) = 0 $$
> Use the WKB approximation to estimate the first three eigenvalues $\lambda_1, \lambda_2, \lambda_3$ and compare them with exact numerical shooting values. *(Bender & Orszag Ch. 10, Sec. 10.2)*
>
> **Basis.** $Q(x) = (1 + x)^2 > 0$ on $[0, 1]$ (no turning points), $\varepsilon = \lambda^{-1/2}$.
>
> **Step 1: Write the WKB solution satisfying $y(0) = 0$.**
> Here $\sqrt{Q(x)} = 1 + x$ and $Q(x)^{-1/4} = (1 + x)^{-1/2}$. The phase integral from $0$ to $x$ is
> $$ \Phi(x) = \int_0^x (1 + s)\,ds = x + \frac{1}{2}x^2 $$
> To satisfy $y(0) = 0$, keep only the sine branch:
> $$ y_{\text{WKB}}(x) = \frac{C}{\sqrt{1 + x}}\sin\!\left[\sqrt{\lambda}\left(x + \frac{1}{2}x^2\right)\right] $$
>
> **Step 2: Apply the right boundary condition $y(1) = 0$.**
> At $x = 1$, $\Phi(1) = 1 + \frac{1}{2} = \frac{3}{2}$. For a nontrivial solution ($C \ne 0$):
> $$ \sin\!\left(\frac{3}{2}\sqrt{\lambda_n}\right) = 0 \implies \frac{3}{2}\sqrt{\lambda_n} = n\pi \implies \lambda_n \approx \frac{4}{9} n^2 \pi^2 \qquad (n = 1, 2, 3, \dots) $$
>
> **Step 3: Evaluate for $n = 1, 2, 3$ and compare with exact numerical eigenvalues.**
> - $n = 1$: $\lambda_{1,\text{WKB}} = \frac{4}{9}\pi^2 = 4.3865$ vs. $\lambda_{1,\text{exact}} = 4.2451$ (relative error $3.33\%$).
> - $n = 2$: $\lambda_{2,\text{WKB}} = \frac{16}{9}\pi^2 = 17.5460$ vs. $\lambda_{2,\text{exact}} = 17.3775$ (relative error $0.97\%$).
> - $n = 3$: $\lambda_{3,\text{WKB}} = 4\pi^2 = 39.4784$ vs. $\lambda_{3,\text{exact}} = 39.3010$ (relative error $0.45\%$).
> By $n = 5$, $\lambda_{5,\text{WKB}} = 109.6623$ vs. $\lambda_{5,\text{exact}} = 109.4789$ ($0.17\%$ error).
>
> > [!success] Answer
> > The WKB eigenvalue formula is $\lambda_n \approx \frac{4}{9}n^2\pi^2$, which yields $\lambda_1 \approx 4.3865$ ($3.33\%$ error), $\lambda_2 \approx 17.5460$ ($0.97\%$ error), and $\lambda_3 \approx 39.4784$ ($0.45\%$ error), with relative error shrinking as $O(n^{-2})$.

### 6.3 Laplace's method for integrals and Stirling's approximation

Many integrals in statistical mechanics, heat conduction, and special functions take the form $I(\lambda) = \int_a^b f(t)e^{\lambda \phi(t)}\,dt$ with a large positive parameter $\lambda \gg 1$. When $\phi(t)$ attains a strict interior maximum at $t = c \in (a, b)$ with $\phi'(c) = 0$ and $\phi''(c) < 0$, the exponential factor $e^{\lambda \phi(t)}$ forms a razor-sharp Gaussian spike around $t = c$ as $\lambda \to \infty$. Expanding $\phi(t) \approx \phi(c) + \frac{1}{2}\phi''(c)(t - c)^2$ and $f(t) \approx f(c)$, then extending the Gaussian integral to $(-\infty, \infty)$, yields **Laplace's formula** *(Bender & Orszag Ch. 6, Sec. 6.4; Nayfeh Sec. 3.3, p. 65)*:

$$\int_a^b f(t)e^{\lambda \phi(t)}\,dt \sim f(c)\,e^{\lambda \phi(c)}\sqrt{\frac{2\pi}{-\lambda \phi''(c)}} \qquad (\lambda \to \infty)$$

Applying Laplace's method to the **Gamma function** $\Gamma(z + 1) = \int_0^\infty u^z e^{-u}\,du$ (introduced in [[Series Solutions and Special Functions]]) with the substitution $u = z t$ gives

$$\Gamma(z + 1) = z^{z+1}\int_0^\infty e^{z(\ln t - t)}\,dt$$

Here $\phi(t) = \ln t - t$ has its unique maximum at $t = c = 1$, where $\phi(1) = -1$ and $\phi''(1) = -1/1^2 = -1$. Substituting directly into Laplace's formula with $\lambda = z$ and $f(1) = 1$ produces **Stirling's approximation**:

$$\Gamma(z + 1) = z! \sim \sqrt{2\pi z}\left(\frac{z}{e}\right)^z\left(1 + \frac{1}{12 z} + \frac{1}{288 z^2} + \dots\right) \qquad (z \to \infty)$$

Even at $z = 5$, the leading term $\sqrt{10\pi}(5/e)^5 = 118.02$ is within $1.65\%$ of $5! = 120$, and including $(1 + \frac{1}{12z})$ gives $119.99$ ($0.012\%$ error).

> [!tip] Quick fact
> **Laplace's method** applies to exponentially peaked real integrals ($\lambda \to \infty$); if the maximum of $\phi(t)$ occurs at an endpoint $a$ with $\phi'(a) < 0$, integrate by parts instead to get $I(\lambda) \sim \frac{f(a) e^{\lambda \phi(a)}}{-\lambda \phi'(a)}$.

## 7. Self-checks

> [!question]- 1. Why can a divergent asymptotic series (with radius of convergence zero) be more useful in engineering than a convergent Taylor series?
> > [!success]- Answer
> > Convergence fixes $\varepsilon$ and lets $N \to \infty$, which may require dozens of terms when $\varepsilon$ is moderate or near a singularity. An asymptotic series fixes a small $N$ and guarantees the remainder vanishes as $O(\varepsilon^{N+1})$ as $\varepsilon \to 0$. Truncating at or before the smallest term (optimal truncation, e.g., $N^* \approx 1/\varepsilon - 1$ for $\sum (-1)^n n!\varepsilon^n$) often achieves 4 to 8 digits of accuracy in just a few terms.

> [!question]- 2. Classify $\varepsilon x^3 - x + 1 = 0$ as a regular or singular perturbation problem, and find the leading-order scaling of the escaping roots as $\varepsilon \to 0^+$.
> > [!success]- Answer
> > Singular: setting $\varepsilon = 0$ drops the degree from 3 to 1 (losing two roots). Setting $x = \varepsilon^{-\alpha} X$ gives orders $\varepsilon^{1 - 3\alpha}$, $\varepsilon^{-\alpha}$, and $1$. Balancing the first two terms gives $1 - 3\alpha = -\alpha \implies \alpha = 1/2$, with orders $\varepsilon^{-1/2}, \varepsilon^{-1/2}, 1$ (consistent since $1 \ll \varepsilon^{-1/2}$). The rescaled equation $X^3 - X + \varepsilon^{1/2} = 0$ yields $X_0 = \pm 1$, so the two escaping roots scale as $x \sim \pm \varepsilon^{-1/2}$.

> [!question]- 3. In the Duffing oscillator $\ddot{u} + u + \varepsilon u^3 = 0$, why does a naive regular expansion produce a term proportional to $t \sin t$ even though total mechanical energy is conserved?
> > [!success]- Answer
> > The nonlinearity shifts the true oscillation frequency to $\omega = 1 + \frac{3}{8}\varepsilon A^2 + O(\varepsilon^2)$. Expanding $\cos(\omega t)$ in powers of $\varepsilon$ around the unshifted frequency $\omega_0 = 1$ produces $-\frac{3}{8}\varepsilon A^2 t \sin t$, which grows linearly with $t$ and breaks asymptotic ordering once $t = O(1/\varepsilon)$. Lindstedt-Poincaré eliminates this artificial secular term by straining time to $\tau = \omega(\varepsilon)t$.

> [!question]- 4. A simple pendulum is released from rest at $\theta_0 = 45^\circ$ ($\pi/4\text{ rad}$). By what approximate percentage does its true period exceed the small-angle linear period $T_0 = 2\pi\sqrt{L/g}$?
> > [!success]- Answer
> > Using the first-order Lindstedt-Poincaré formula $T/T_0 \approx 1 + \frac{1}{16}\theta_0^2$, we get $\frac{1}{16}(\pi/4)^2 = \frac{\pi^2}{256} \approx 0.03855$, or about $3.86\%$ longer than $T_0$ (the exact elliptic-integral increase at $45^\circ$ is $3.997\%$).

> [!question]- 5. Why does the Lindstedt-Poincaré method fail on the van der Pol oscillator $\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$ for an arbitrary initial amplitude $A_0 \ne 2$, whereas the method of multiple scales succeeds?
> > [!success]- Answer
> > Lindstedt-Poincaré assumes a periodic solution of constant amplitude and only introduces a constant frequency shift $\omega(\varepsilon)$. For $A_0 \ne 2$, the van der Pol oscillator has a slowly evolving amplitude $A(\varepsilon t)$ that grows or decays toward $A = 2$. Multiple scales separates the fast clock $T_0 = t$ from the slow clock $T_1 = \varepsilon t$, and yields the amplitude ODE $dA/dT_1 = \frac{1}{2}A(1 - A^2/4)$.

> [!question]- 6. Where is the boundary layer located for $\varepsilon y'' - 3 y' + 2 y = 0$ on $0 \le x \le 1$ with $y(0) = 1$, $y(1) = 4$, and what is the outer solution?
> > [!success]- Answer
> > Here $a(x) = -3 < 0$, so the boundary layer lies at the **right** endpoint $x = 1$. The outer equation $-3 y_{\text{out}}' + 2 y_{\text{out}} = 0$ uses the left boundary condition $y_{\text{out}}(0) = 1$, so $y_{\text{out}}(x) = e^{2x/3}$.

> [!question]- 7. Use Stirling's two-term approximation $\sqrt{2\pi n}(n/e)^n(1 + \frac{1}{12n})$ to estimate $10!$ and state the role of Laplace's method in deriving it.
> > [!success]- Answer
> > At $n = 10$, $\sqrt{20\pi}(10/e)^{10} = 3{,}598{,}695.62$, and multiplying by $(1 + 1/120) = 1.008333$ gives $3{,}628{,}684.75$ versus exact $10! = 3{,}628{,}800$ (error $0.0032\%$). Stirling's formula comes directly from applying Laplace's method to $\Gamma(n+1) = n^{n+1}\int_0^\infty e^{n(\ln t - t)}\,dt$ around the interior maximum $t = 1$ of $\phi(t) = \ln t - t$.

## Board-Exam Solving Guide (Under 3 Minutes)

Although perturbation methods are an optional advanced topic beyond the core Philippine ME board syllabus, these five rapid patterns appear in graduate mechanics exams, olympiad-style math problems, and advanced vibrations/fluid-mechanics coursework.

### Pattern 1: Classifying regular vs. singular problems and dominant balance
- **Spot it:** Algebraic equation or ODE containing a small parameter $\varepsilon \ll 1$; asks for root scalings or where a boundary layer forms.
- **3-Minute Steps:**
  1. Set $\varepsilon = 0$ directly. Count how many roots or boundary conditions are lost.
  2. If none are lost, use a regular expansion $y = y_0 + \varepsilon y_1 + \dots$.
  3. If roots are lost in an algebraic equation, set $x = \varepsilon^{-\alpha} X$, list the $\varepsilon$-exponent of every term, equate pairs, and keep only balances where all remaining terms have strictly smaller magnitude as $\varepsilon \to 0$.
- **Traps & conventions:** Do not forget the negative-root or complex-conjugate branches of the rescaled $O(1)$ equation (e.g., $X^3 - X = 0$ gives both $+1$ and $-1$).
- **Sanity check:** Verify that the total number of regular plus singular roots equals the original polynomial degree, and check Vieta's sum/product of roots.

### Pattern 2: Weakly nonlinear conservative oscillator frequency shift (Lindstedt-Poincaré)
- **Spot it:** $\ddot{u} + \omega_0^2 u + \varepsilon f(u) = 0$ with $u(0) = A$, $\dot{u}(0) = 0$; asks for perturbed frequency $\omega$ or period $T$.
- **3-Minute Steps:**
  1. Set $\tau = \omega t$, $\omega = \omega_0 + \varepsilon \omega_1 + \dots$, $u = u_0 + \varepsilon u_1 + \dots$, so $\ddot{u} = \omega^2 u''$.
  2. Write $u_0(\tau) = A\cos\tau$ at $O(1)$.
  3. Expand $f(A\cos\tau)$ into harmonics ($\cos^3\tau = \frac{3}{4}\cos\tau + \frac{1}{4}\cos 3\tau$).
  4. Set the total coefficient of $\cos\tau$ in the $O(\varepsilon)$ right-hand side to zero and solve for $\omega_1$.
- **Traps & conventions:** Never leave $\theta_0$ in degrees when evaluating the pendulum correction $T/T_0 \approx 1 + \frac{1}{16}\theta_0^2$; always convert $\theta_0$ to radians.
- **Sanity check:** Hardening springs ($\varepsilon u^3$ with $\varepsilon > 0$) must raise $\omega$ ($\omega_1 > 0$); softening springs ($\sin\theta \approx \theta - \theta^3/6$) must lower $\omega$ ($\omega_1 < 0$).

### Pattern 3: Slow amplitude envelope via multiple scales
- **Spot it:** Weakly damped or self-excited oscillator $\ddot{u} + u + \varepsilon g(u, \dot{u}) = 0$; asks for amplitude decay/growth or limit-cycle amplitude.
- **3-Minute Steps:**
  1. Introduce $T_0 = t$, $T_1 = \varepsilon t$, with $d/dt = D_0 + \varepsilon D_1$ and $d^2/dt^2 = D_0^2 + 2\varepsilon D_0 D_1 + O(\varepsilon^2)$.
  2. Set $u_0 = A(T_1)\cos(T_0 + \phi(T_1))$.
  3. Expand $g(u_0, D_0 u_0)$ in harmonics of $\psi = T_0 + \phi$.
  4. Equate the $\sin\psi$ coefficient to zero for $dA/dT_1$ and the $\cos\psi$ coefficient to zero for $d\phi/dT_1$.
- **Traps & conventions:** Do not drop the factor of $2$ in $2 D_0 D_1 u_0$.
- **Sanity check:** For pure linear damping $2\varepsilon \dot{u}$, your $dA/dT_1$ equation must reduce to $A' = -A \implies A = A_0 e^{-\varepsilon t}$.

### Pattern 4: Boundary-layer matched asymptotic expansion
- **Spot it:** $\varepsilon y'' + a(x)y' + b(x)y = 0$ on $[0, 1]$ with $\varepsilon \ll 1$ and boundary values at $x = 0$ and $x = 1$.
- **3-Minute Steps:**
  1. Check the sign of $a(x)$: $a > 0 \implies$ layer at $x = 0$; $a < 0 \implies$ layer at $x = 1$.
  2. Solve $a(x)y_{\text{out}}' + b(x)y_{\text{out}} = 0$ using the boundary condition at the **opposite** end.
  3. Rescale $X = x/\varepsilon$ (if at $0$) or $X = (1-x)/\varepsilon$ (if at $1$), solve $Y_0'' \pm a_{\text{BL}} Y_0' = 0$ using the layer BC.
  4. Match $\lim_{X\to\infty} Y_0(X) = y_{\text{out}}(x_{\text{BL}}) = y_{\text{match}}$, then form $y_{\text{comp}} = y_{\text{out}} + y_{\text{in}} - y_{\text{match}}$.
- **Traps & conventions:** Never forget to subtract $y_{\text{match}}$ in the composite formula, or the solution will be off by $y_{\text{match}}$ everywhere.
- **Sanity check:** Plug $x = 0$ and $x = 1$ directly into $y_{\text{comp}}(x)$; both boundary conditions must hold (to within exponentially small $O(e^{-c/\varepsilon})$ terms).

### Pattern 5: WKB eigenvalues and Laplace integrals
- **Spot it:** High-frequency ODE $\varepsilon^2 y'' + Q(x)y = 0$, Sturm-Liouville eigenvalue problem $y'' + \lambda q(x)y = 0$, or integral $\int f(t)e^{\lambda \phi(t)}\,dt$ for $\lambda \gg 1$.
- **3-Minute Steps:**
  1. For WKB eigenvalues with $q(x) > 0$ and $y(a) = y(b) = 0$: compute $J = \int_a^b \sqrt{q(x)}\,dx$, then set $\lambda_n \approx (n\pi / J)^2$.
  2. For Laplace's method: solve $\phi'(c) = 0$, check $\phi''(c) < 0$, and plug directly into $f(c) e^{\lambda \phi(c)} \sqrt{2\pi / (-\lambda \phi''(c))}$.
- **Traps & conventions:** WKB amplitude is $Q(x)^{-1/4}$, not $Q(x)^{-1/2}$. In Laplace's method, keep the minus sign inside $\sqrt{2\pi / (-\lambda \phi''(c))}$.
- **Sanity check:** For constant $q(x) = q_0$ on $[0, L]$, the WKB formula gives $\lambda_n = n^2 \pi^2 / (q_0 L^2)$, which is exact.

## Appendix A. Formula sheet

### Scaling, order symbols, and asymptotic series

| Relation | Formula | Notes |
|---|---|---|
| Big-O | $f(\varepsilon) = O(g(\varepsilon))$ | $|f(\varepsilon)| \le C |g(\varepsilon)|$ as $\varepsilon \to 0$ |
| Little-o | $f(\varepsilon) = o(g(\varepsilon))$ | $\lim_{\varepsilon \to 0} f(\varepsilon)/g(\varepsilon) = 0$ |
| Asymptotic equivalence | $f(\varepsilon) \sim g(\varepsilon)$ | $\lim_{\varepsilon \to 0} f(\varepsilon)/g(\varepsilon) = 1$ |
| Poincaré asymptotic series | $f(\varepsilon) - \sum_{n=0}^N a_n \delta_n(\varepsilon) = o(\delta_N(\varepsilon))$ | Fixed $N$, $\varepsilon \to 0$; may diverge as $N \to \infty$ |
| Stieltjes integral expansion | $\int_0^\infty \frac{e^{-t}}{1+\varepsilon t}\,dt \sim \sum_{n=0}^\infty (-1)^n n!\,\varepsilon^n$ | Optimal truncation at $N^* \approx \lfloor 1/\varepsilon \rfloor - 1$ |

### Weakly nonlinear oscillators and multiple scales

| System / Method | Governing ODE / Formula | Key Result |
|---|---|---|
| Duffing oscillator (Lindstedt-Poincaré) | $\ddot{u} + u + \varepsilon u^3 = 0$, $u(0)=A$, $\dot{u}(0)=0$ | $\omega = 1 + \frac{3}{8}\varepsilon A^2 - \frac{21}{256}\varepsilon^2 A^4 + O(\varepsilon^3)$ |
| Finite-amplitude pendulum | $\ddot{\theta} + (g/L)\sin\theta = 0$, $\theta(0) = \theta_0$ (rad) | $T/T_0 = 1 + \frac{1}{16}\theta_0^2 + \frac{11}{3072}\theta_0^4 + O(\theta_0^6)$ |
| Two-scale derivatives | $T_0 = t$, $T_1 = \varepsilon t$ | $\frac{d}{dt} = D_0 + \varepsilon D_1$, $\frac{d^2}{dt^2} = D_0^2 + 2\varepsilon D_0 D_1 + \varepsilon^2 D_1^2$ |
| Van der Pol oscillator | $\ddot{u} + \varepsilon(u^2 - 1)\dot{u} + u = 0$ | $A(\varepsilon t) = \frac{2}{\sqrt{1 + (4/A_0^2 - 1)e^{-\varepsilon t}}} \to 2$ |
| Useful harmonic identity | Triple-angle formulas | $\cos^3\psi = \frac{3}{4}\cos\psi + \frac{1}{4}\cos 3\psi$, $\cos^2\psi \sin\psi = \frac{1}{4}(\sin\psi + \sin 3\psi)$ |

### Boundary layers, WKB theory, and asymptotic integrals

| Method | Formula | Validity / Notes |
|---|---|---|
| Boundary-layer location | $\varepsilon y'' + a(x)y' + b(x)y = 0$ on $[0, 1]$ | $a > 0 \implies$ layer at $x = 0$; $a < 0 \implies$ layer at $x = 1$ |
| Prandtl matching | $\lim_{X\to\infty} y_{\text{in}}(X) = \lim_{x\to x_{\text{BL}}} y_{\text{out}}(x) = y_{\text{match}}$ | Overlap region $\varepsilon \ll |x - x_{\text{BL}}| \ll 1$ |
| Composite expansion | $y_{\text{comp}}(x) = y_{\text{out}}(x) + y_{\text{in}}(X) - y_{\text{match}}$ | Uniformly valid on $[0, 1]$ to $O(\varepsilon)$ |
| WKB (oscillatory, $Q > 0$) | $y(x) \sim Q(x)^{-1/4}\exp\!\left(\pm \frac{i}{\varepsilon}\int \sqrt{Q(s)}\,ds\right)$ | Valid away from turning points ($Q(x_0) = 0$) |
| WKB eigenvalue rule | $\lambda_n \approx \left(\frac{n\pi}{\int_a^b \sqrt{q(x)}\,dx}\right)^2$ | For $y'' + \lambda q(x)y = 0$, $y(a) = y(b) = 0$, $q > 0$ |
| Laplace's method (interior max) | $\int_a^b f(t)e^{\lambda \phi(t)}\,dt \sim f(c)e^{\lambda \phi(c)}\sqrt{\frac{2\pi}{-\lambda \phi''(c)}}$ | $\phi'(c) = 0$, $\phi''(c) < 0$, $\lambda \to \infty$ |
| Stirling's approximation | $\Gamma(z+1) \sim \sqrt{2\pi z}(z/e)^z\left(1 + \frac{1}{12z} + \dots\right)$ | Large $z$ asymptotics of Gamma function |

## Appendix B. Board traps

1. **Expanding a dimensional ODE without scaling first.** Calling $k_3 = 0.01\text{ N/m}^3$ "small" is meaningless unless the dimensionless ratio $\varepsilon = k_3 A^2 / k_1$ is small. Always nondimensionalize first.
2. **Adding more terms to a divergent asymptotic series.** Once term magnitudes start growing (past optimal truncation $N^*$), additional terms degrade accuracy.
3. **Accepting an inconsistent dominant balance.** Equating two terms in $\varepsilon x^2 + x - 1 = 0$ is valid only if every dropped term is strictly smaller than the balanced pair as $\varepsilon \to 0$.
4. **Trusting a naive regular expansion on oscillators at long times.** A secular term $\varepsilon t \sin t$ makes the expansion invalid once $t = O(1/\varepsilon)$, even when $\varepsilon = 0.01$.
5. **Plugging degrees into the pendulum period correction.** In $T/T_0 \approx 1 + \frac{1}{16}\theta_0^2$, $\theta_0$ must be in radians ($\theta_0 = 30^\circ = \pi/6 \approx 0.5236\text{ rad}$).
6. **Using Lindstedt-Poincaré on damped or self-excited systems.** Lindstedt-Poincaré cannot capture slow amplitude decay or growth; switch to multiple scales.
7. **Forgetting the factor of $2$ in multiple scales.** In $\frac{d^2}{dt^2} = D_0^2 + 2\varepsilon D_0 D_1 + \varepsilon^2 D_1^2$, if you drop the factor $2$, the predicted decay time or growth rate is off by a factor of $2$.
8. **Placing the boundary layer at the wrong endpoint.** In $\varepsilon y'' + a(x)y' + b(x)y = 0$ on $[0, 1]$, $a(x) > 0$ forces the layer to $x = 0$ and $a(x) < 0$ forces it to $x = 1$. Putting it at the wrong end yields an exponentially growing inner solution that cannot match.
9. **Forgetting to subtract $y_{\text{match}}$ in the composite expansion.** Writing $y_{\text{out}} + y_{\text{in}}$ without subtracting $y_{\text{match}}$ double-counts the overlap limit everywhere.
10. **Using $Q(x)^{-1/2}$ instead of $Q(x)^{-1/4}$ in WKB.** The transport equation $2 S_0' S_1' + S_0'' = 0$ integrates to $S_1 = -\frac{1}{2}\ln S_0' = -\frac{1}{4}\ln Q(x)$, which yields $Q(x)^{-1/4}$.
11. **Applying basic WKB across a turning point $Q(x_0) = 0$.** Where $Q(x)$ vanishes, $Q^{-1/4}$ blows up and an inner Airy-function layer of width $O(\varepsilon^{2/3})$ is required to connect the oscillatory and exponential sides.
12. **Applying the interior-maximum Laplace formula to an endpoint maximum.** When $\phi(t)$ peaks at $t = a$ with $\phi'(a) < 0$, the integral scales as $O(\lambda^{-1})$, not $O(\lambda^{-1/2})$, and is evaluated by integration by parts.

## Appendix C. Source index

### Authoritative references (optional advanced topic)

| Reference | Chapters / Sections used | Pack sections |
|---|---|---|
| Bender & Orszag, *Advanced Mathematical Methods for Scientists and Engineers I* (Springer, 1999) | Ch. 3 (Sec. 3.4–3.5), Ch. 6 (Sec. 6.4), Ch. 7 (Sec. 7.2), Ch. 9 (Sec. 9.1–9.3), Ch. 10 (Sec. 10.1–10.2), Ch. 11 (Sec. 11.1) | Sections 1, 2, 4, 5, 6 |
| Nayfeh, *Introduction to Perturbation Techniques* (Wiley, 1981) | Ch. 1 (Sec. 1.1, 1.4), Ch. 2 (Sec. 2.1), Ch. 3 (Sec. 3.3), Ch. 7 (Sec. 7.1, 7.3–7.4) | Sections 1, 2, 3, 4, 6 |
| Hinch, *Perturbation Methods* (Cambridge University Press, 1991) | Ch. 1 (Sec. 1.1–1.5), Ch. 5 (Sec. 5.1), Ch. 7 (Sec. 7.4) | Sections 1, 2, 5, 6 |
| Holmes, *Introduction to Perturbation Methods* (2nd ed., Springer, 2013) | Ch. 1 (Sec. 1.2–1.4), Ch. 2 (Sec. 2.1–2.2), Ch. 3 (Sec. 3.2–3.3), Ch. 4 (Sec. 4.1) | Sections 1, 2, 3, 4, 5, 6 |
| Strogatz, *Nonlinear Dynamics and Chaos* (2nd ed., Westview/CRC Press, 2015) | Sec. 7.6 (Two-Timing and Weakly Nonlinear Oscillators) | Sections 3, 4 |

### Figure inventory

| Figure file | Pack section | Description / basis |
|---|---|---|
| `pm-01-asymptotic-vs-convergent.webp` | Section 1.3 | Optimal truncation of $I(\varepsilon) = \int_0^\infty \frac{e^{-t}}{1+\varepsilon t}\,dt$ at $\varepsilon = 0.1$ ($N^* = 9$) and fixed-$N$ error scaling vs. $\varepsilon$ |
| `pm-02-algebraic-dominant-balance.webp` | Section 2.2 | Exact vs. asymptotic regular and singular roots of $\varepsilon x^2 + x - 1 = 0$ recovered via dominant balance |
| `pm-03-duffing-secular-vs-lp.webp` | Section 3.2 | Duffing oscillator ($\varepsilon = 0.15, A = 1$) comparing exact solution, naive secular blowup, and Lindstedt-Poincaré |
| `pm-04-multiple-scales-vdp.webp` | Section 4.3 | Van der Pol oscillator ($\varepsilon = 0.1$) from $u(0) = 0.5$ and $u(0) = 3.0$ inside the multiple-scales envelope $\pm A(\varepsilon t) \to \pm 2$ |
| `pm-05-boundary-layer-matching.webp` | Section 5.2 | Matched asymptotic expansion (outer, inner, composite vs. exact) for $\varepsilon y'' + 2y' + y = 0$ at $\varepsilon = 0.04$, with boundary-layer zoom |
| `pm-06-wkb-vs-exact.webp` | Section 6.1 | Exact numerical solution vs. physical-optics WKB approximation and $\pm(1+x)^{-1/2}$ envelope for $\varepsilon^2 y'' + (1+x)^2 y = 0$ ($\varepsilon = 0.08$) |
