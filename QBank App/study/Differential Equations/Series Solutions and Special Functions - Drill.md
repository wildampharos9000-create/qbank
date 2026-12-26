---
type: drill-set
generated: drill_to_md
drill: de-series-solutions-and-special
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Series Solutions and Special Functions"
companion: "[[Series Solutions and Special Functions - Reviewer]]"
tags:
  - drill
---
# Series Solutions and Special Functions - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Series Solutions and Special Functions - Reviewer]].

## Formulas from memory

> [!question]- SF1F1. Standard monic ODE and guaranteed radius of convergence $R$ near an ordinary point $x_0$
> $$y'' + p(x)y' + q(x)y = 0, \qquad R \ge \min(R_p, R_q)$$ where $p = a_1/a_2$, $q = a_0/a_2$, and $R_p, R_q$ are the complex-plane distances from $x_0$ to the nearest singularities of $p$ and $q$.

> [!question]- SF1F2. Regular singular point conditions and limits $p_0, q_0$ at $x_0$
> Both $(x - x_0)p(x)$ and $(x - x_0)^2 q(x)$ must be analytic at $x_0$, with $$p_0 = \lim_{x \to x_0}(x - x_0)p(x), \qquad q_0 = \lim_{x \to x_0}(x - x_0)^2 q(x)$$

> [!question]- SF1F3. Frobenius trial solution ($x > 0$) and indicial equation $F(r) = 0$
> $$y(x) = \sum_{n=0}^{\infty} a_n x^{r+n} \quad (a_0 \ne 0), \qquad F(r) = r(r - 1) + p_0 r + q_0 = r^2 + (p_0 - 1)r + q_0 = 0$$ with roots ordered $\text{Re}(r_1) \ge \text{Re}(r_2)$.

> [!question]- SF1F4. Gamma function definition, recursion, $\Gamma(1/2)$, and Euler's reflection formula
> $$\Gamma(z) = \int_0^{\infty} t^{z-1}e^{-t}\,dt \ (z > 0), \quad \Gamma(z+1) = z\Gamma(z), \quad \Gamma(1/2) = \sqrt{\pi}, \quad \Gamma(z)\Gamma(1-z) = \frac{\pi}{\sin(\pi z)}$$

> [!question]- SF1F5. Parametric Bessel differential equation of order $\nu$ and its general solution
> $$x^2 y'' + x y' + (\alpha^2 x^2 - \nu^2)y = 0 \implies y(x) = c_1 J_\nu(\alpha x) + c_2 Y_\nu(\alpha x)$$ (or $c_1 J_\nu(\alpha x) + c_2 J_{-\nu}(\alpha x)$ when $\nu \notin \mathbb{Z}$).

> [!question]- SF1F6. Frobenius series for $J_\nu(x)$ and the negative integer-order identity $J_{-n}(x)$
> $$J_\nu(x) = \sum_{k=0}^{\infty} \frac{(-1)^k}{k!\,\Gamma(k + \nu + 1)}\left(\frac{x}{2}\right)^{2k + \nu}, \qquad J_{-n}(x) = (-1)^n J_n(x) \ (n \in \mathbb{Z})$$

> [!question]- SF1F7. Elementary closed forms for half-integer Bessel functions $J_{1/2}(x)$ and $J_{-1/2}(x)$
> $$J_{1/2}(x) = \sqrt{\frac{2}{\pi x}}\,\sin x, \qquad J_{-1/2}(x) = \sqrt{\frac{2}{\pi x}}\,\cos x$$

> [!question]- SF1F8. Bessel derivative identities, $J_0'(x)$, and algebraic recurrence relations
> $$\frac{d}{dx}[x^\nu J_\nu] = x^\nu J_{\nu-1}, \quad \frac{d}{dx}[x^{-\nu} J_\nu] = -x^{-\nu} J_{\nu+1}, \quad J_0'(x) = -J_1(x)$$ $$J_{\nu-1} + J_{\nu+1} = \frac{2\nu}{x}J_\nu, \quad J_{\nu-1} - J_{\nu+1} = 2J_\nu'$$

> [!question]- SF1F9. Parametric modified Bessel ODE, general solution, and derivatives $I_0'(x), K_0'(x)$
> $$x^2 y'' + x y' - (\alpha^2 x^2 + \nu^2)y = 0 \implies y(x) = c_1 I_\nu(\alpha x) + c_2 K_\nu(\alpha x)$$ with $I_0'(x) = +I_1(x)$ and $K_0'(x) = -K_1(x)$.

> [!question]- SF1F10. Legendre's ODE, Rodrigues' formula, and Bonnet's three-term recurrence for $P_n(x)$
> $$(1-x^2)y'' - 2xy' + n(n+1)y = 0, \qquad P_n(x) = \frac{1}{2^n n!}\frac{d^n}{dx^n}[(x^2-1)^n]$$ $$(n+1)P_{n+1}(x) = (2n+1)x P_n(x) - n P_{n-1}(x) \quad (P_0 = 1, P_1 = x)$$

> [!question]- SF1F11. Legendre orthogonality integral on $[-1, 1]$ and Fourier-Legendre coefficient $c_n$
> $$\int_{-1}^{1} P_m(x) P_n(x)\,dx = \frac{2}{2n+1}\delta_{mn}, \qquad c_n = \frac{2n+1}{2}\int_{-1}^{1} f(x) P_n(x)\,dx$$

> [!question]- SF1F12. Sturm-Liouville self-adjoint form, integrating factor $\mu(x)$, and weight function $w(x)$
> $$\frac{d}{dx}[p(x)y'] + [q(x) + \lambda w(x)]y = 0$$ For $a_2 y'' + a_1 y' + (a_0 + \lambda b)y = 0$: $$p(x) = \exp\left(\int \frac{a_1}{a_2}\,dx\right), \quad \mu(x) = \frac{p(x)}{a_2(x)}, \quad w(x) = \mu(x)b(x)$$


## Problems with fresh numbers

### SF1P1

Consider the monic second-order ODE $y'' + \dfrac{x}{x^2 + 1 }y' + \dfrac{1}{(x - 4)^2 + 16 }y = 0$, expanded in a power series about the ordinary point $x_0 = 2.5$.

> [!question]- Part 1. Find the radii of convergence $R_p$ and $R_q$ of $p(x)$ and $q(x)$ about $x_0$.
> **Hint**
>
> Poles of $p$ are at $\pm 1i$ and poles of $q$ are at $4 \pm 4i$. Compute complex-plane distances from $x_0$.
>
> **Work**
>
> $R_p = |2.5 - (\pm 1i)| = \sqrt{ 2.5^2 + 1^2} = 2.693$, and $R_q = |2.5 - (4 \pm 4i)| = \sqrt{(2.5 - 4)^2 + 4^2} = 4.272$.
>
> **Answer:** $R_p = 2.693$; $R_q = 4.272$

> [!question]- Part 2. Find the guaranteed lower bound $R$ on the radius of convergence of the series solution.
> **Hint**
>
> By Theorem 8.1, $R = \min(R_p, R_q)$.
>
> **Work**
>
> $R = \min(2.693, 4.272) = 2.693$.
>
> **Answer:** $R = 2.693$

### SF1P2

Consider the scaled Airy initial value problem $y'' - 1xy = 0$ with $y(0) = 4$ and $y'(0) = 4$. Its Maclaurin recurrence is $a_2 = 0$ and $a_{k+2} = \dfrac{ 1 a_{k-1}}{(k+2)(k+1)}$ for $k \ge 1$.

> [!question]- Part 1. Compute the power series coefficients $a_3$ and $a_4$.
> **Hint**
>
> Set $k = 1$ for $a_3$ (using $a_0 = y(0)$) and $k = 2$ for $a_4$ (using $a_1 = y'(0)$).
>
> **Work**
>
> $a_3 = \dfrac{ 1(4)}{3 \cdot 2} = 0.6667$ and $a_4 = \dfrac{ 1(4)}{4 \cdot 3} = 0.3333$.
>
> **Answer:** $a_3 = 0.6667$; $a_4 = 0.3333$

> [!question]- Part 2. Using the first four nonzero terms of each basis series ($y_1$ through $x^9$ and $y_2$ through $x^{10}$), approximate $y(0.3)$.
> **Hint**
>
> $y(x) = a_0 y_1(x) + a_1 y_2(x)$ where $a_6 = c^2 a_0/180$, $a_9 = c^3 a_0/12960$, $a_7 = c^2 a_1/504$, $a_{10} = c^3 a_1/45360$.
>
> **Work**
>
> $y_1(0.3) \approx 1.004504$, $y_2(0.3) \approx 0.300675$, so $y(0.3) = (4)(1.004504) + (4)(0.300675) = 5.22072$.
>
> **Answer:** $y(x) = 5.22072$

### SF1P3

Apply the method of Frobenius at the regular singular point $x = 0$ to $2x^2 y'' - 1x y' + (1 + 5x^2)y = 0$ for $x > 0$.

> [!question]- Part 1. Find the two indicial roots $r_1$ and $r_2$ ordered with $r_1 > r_2$.
> **Hint**
>
> Solve $F(r) = 2r(r - 1) - 1r + 1 = 0$.
>
> **Work**
>
> $F(r) = 2r^2 - (2 + 1)r + 1 = 2(r - 1)(r - 0.5) = 0$, giving $r_1 = 1.0$ and $r_2 = 0.5$ (Case 1, since $r_1 - r_2 \notin \mathbb{Z}$).
>
> **Answer:** $r_1 = 1.000$; $r_2 = 0.5000$

> [!question]- Part 2. For the larger root $r_1$ with $a_0 = 1$, find the coefficient $a_2$ of $x^{r_1 + 2}$.
> **Hint**
>
> From $F(r + n)a_n + 5a_{n-2} = 0$, set $r = r_1$ and $n = 2$.
>
> **Work**
>
> $F(r_1 + 2) = 2(2)(1 + 2 - 0.5) = 10.00$, so $a_2 = -\dfrac{ 5 }{ 10.00 } = -0.5000$.
>
> **Answer:** $a_2 = -0.5000$

### SF1P4

Evaluate Bessel functions of the first kind at $x = 1.7$ (in radians).

> [!question]- Part 1. Approximate $J_0(1.7)$ using the first four nonzero terms of its Frobenius series.
> **Hint**
>
> $J_0(x) \approx 1 - \dfrac{x^2}{4} + \dfrac{x^4}{64} - \dfrac{x^6}{2304}$.
>
> **Work**
>
> $J_0(1.7) \approx 1 - \dfrac{ 1.7^2}{4} + \dfrac{ 1.7^4}{64} - \dfrac{ 1.7^6}{2304} = 0.39753$.
>
> **Answer:** $J_0(x) = 0.39753$

> [!question]- Part 2. Compute the exact value of $J_{1/2}(1.7)$ using its elementary closed form.
> **Hint**
>
> $J_{1/2}(x) = \sqrt{\dfrac{2}{\pi x}}\sin x$ with $x$ in radians.
>
> **Work**
>
> $J_{1/2}(1.7) = \sqrt{\dfrac{2}{\pi(1.7)}} \sin(1.7) = 0.60685$.
>
> **Answer:** $J_{1/2}(x) = 0.60685$

### SF1P5

A uniform-thickness annular fin extends from base radius $r_1 = 0.040\text{ m}$ to insulated tip radius $r_2 = 0.120\text{ m}$ with fin parameter $m = 12.5\text{ m}^{-1}$ (so $m r_1 = 0.5$ and $m r_2 = 1.5$). Its excess temperature satisfies $r^2\theta'' + r\theta' - m^2 r^2\theta = 0$ with $\theta(r_1) = 75\text{ K}$ and $\theta'(r_2) = 0$. Given $I_0(0.5) = 1.063483$, $K_0(0.5) = 0.924419$, $I_0(1.5) = 1.646723$, $K_0(1.5) = 0.213806$, $I_1(1.5) = 0.981666$, and $K_1(1.5) = 0.277388$:

> [!question]- Part 1. Determine the integration constants $C_1$ and $C_2$ in $\theta(r) = C_1 I_0(mr) + C_2 K_0(mr)$ (in K).
> **Hint**
>
> Use $\theta'(r_2) = m[C_1 I_1(1.5) - C_2 K_1(1.5)] = 0$ to get $C_1/C_2$, then apply $\theta(r_1) = 75$.
>
> **Work**
>
> $C_1/C_2 = K_1(1.5)/I_1(1.5) = 0.282569$. Then $C_2[(0.282569)(1.063483) + 0.924419] = 75 \implies C_2 = 61.23\text{ K}$ and $C_1 = 17.30\text{ K}$.
>
> **Answer:** $C_1 = 17.30$ K; $C_2 = 61.23$ K

> [!question]- Part 2. Find the insulated fin tip excess temperature $\theta(r_2)$ in K.
> **Hint**
>
> $\theta(r_2) = C_1 I_0(1.5) + C_2 K_0(1.5)$.
>
> **Work**
>
> $\theta(r_2) = (17.30)(1.646723) + (61.23)(0.213806) = 41.58\text{ K}$.
>
> **Answer:** $\theta(r_2) = 41.58$ K

### SF1P6

Use the Legendre polynomials $P_2(x) = \frac{1}{2}(3x^2 - 1)$ and $P_3(x) = \frac{1}{2}(5x^3 - 3x)$, Bonnet's recurrence $(n+1)P_{n+1}(x) = (2n+1)x P_n(x) - n P_{n-1}(x)$, and orthogonality on $[-1, 1]$.

> [!question]- Part 1. Evaluate $P_3(-0.35)$ and $P_4(-0.35)$.
> **Hint**
>
> Compute $P_2(-0.35)$ and $P_3(-0.35)$, then use $4 P_4(x) = 7x P_3(x) - 3 P_2(x)$.
>
> **Work**
>
> $P_2(-0.35) = -0.3163$, $P_3(-0.35) = 0.4178$, and $P_4(-0.35) = \dfrac{7(-0.35)(0.4178) - 3(-0.3163)}{4} = -0.0187$.
>
> **Answer:** $P_3(x) = 0.4178$; $P_4(x) = -0.01872$

> [!question]- Part 2. Without integrating term by term, evaluate $\int_{-1}^{1} [2 P_2(x) + 2 P_3(x)]^2\,dx$.
> **Hint**
>
> The cross-term vanishes by orthogonality, and $\int_{-1}^{1} [P_n(x)]^2\,dx = \dfrac{2}{2n+1}$.
>
> **Work**
>
> $\int_{-1}^{1} [2 P_2 + 2 P_3]^2\,dx = 2^2\left(\frac{2}{5}\right) + 2^2\left(\frac{2}{7}\right) = 2.7429$.
>
> **Answer:** $I = 2.7429$

### SF1P7

Consider the regular Sturm-Liouville boundary value problem $y'' + \lambda y = 0$ on $0 \le x \le 3.25$ with boundary conditions $y(0) = 0$ and $y'(3.25) = 0$.

> [!question]- Part 1. Find the eigenvalue $\lambda_4$ for mode $n = 4$.
> **Hint**
>
> $y_n(x) = \sin(\mu_n x)$ where $\cos(\mu_n L) = 0 \implies \mu_n = \dfrac{(2n-1)\pi}{2L}$ and $\lambda_n = \mu_n^2$.
>
> **Work**
>
> $\mu_4 = \dfrac{(2(4) - 1)\pi}{2(3.25)} = 3.3833$, so $\lambda_4 = \mu_4^2 = 11.4464$.
>
> **Answer:** $\lambda_n = 11.4464$

> [!question]- Part 2. Find the squared norm $\|y_4\|^2 = \int_0^{ 3.25 } [\sin(\mu_4 x)]^2\,dx$ (with weight $w(x) = 1$).
> **Hint**
>
> Use $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$ and note that $\sin(2\mu_n L) = \sin((2n-1)\pi) = 0$.
>
> **Work**
>
> $\|y_4\|^2 = \dfrac{1}{2}\left[x - \dfrac{\sin(2\mu_4 x)}{2\mu_4 }\right]_0^{ 3.25 } = \dfrac{ 3.25 }{2} = 1.625$.
>
> **Answer:** $\|y_n\|^2 = 1.625$


## Terms

> [!question]- SF1T1. Analytic function at $x_0$
> A function equal to the sum of its Taylor series $\sum_{n=0}^{\infty} \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n$ on some open interval $|x - x_0| < R$ with $R > 0$. Polynomials are analytic everywhere; reduced rational functions fail only at real or complex denominator zeros.

> [!question]- SF1T2. Ordinary point vs. singular point
> In monic form $y'' + p(x)y' + q(x)y = 0$, $x_0$ is an ordinary point if both $p(x)$ and $q(x)$ are analytic at $x_0$; it is a singular point if at least one fails to be analytic at $x_0$.

> [!question]- SF1T3. Regular singular point vs. irregular singular point
> A singular point $x_0$ is regular if both $(x - x_0)p(x)$ and $(x - x_0)^2 q(x)$ are analytic at $x_0$ (a pole no worse than first order in $p$ and second order in $q$); otherwise $x_0$ is irregular singular.

> [!question]- SF1T4. Identity principle (uniqueness of power series)
> If $\sum_{n=0}^{\infty} c_n (x - x_0)^n = 0$ for all $x$ on an open interval $|x - x_0| < R$, then every coefficient vanishes individually ($c_n = 0$ for all $n \ge 0$), yielding the recurrence relation.

> [!question]- SF1T5. Indicial equation and indicial roots
> The quadratic equation $F(r) = r(r - 1) + p_0 r + q_0 = 0$ obtained from the lowest power $x^r$ in a Frobenius substitution. Its roots $r_1, r_2$ (exponents at the singularity) determine the structure of $y_1$ and $y_2$.

> [!question]- SF1T6. Gamma function $\Gamma(z)$
> The generalized factorial $\Gamma(z) = \int_0^{\infty} t^{z-1}e^{-t}\,dt$ ($z > 0$) satisfying $\Gamma(n+1) = n!$, extended to negative non-integers via $\Gamma(z) = \Gamma(z+1)/z$, with simple poles at $z = 0, -1, -2, \dots$.

> [!question]- SF1T7. Bessel functions $J_\nu(x)$ and $Y_\nu(x)$
> Linearly independent solutions of Bessel's equation $x^2 y'' + x y' + (x^2 - \nu^2)y = 0$ for any real order $\nu$. $J_\nu$ (first kind) is finite at $x = 0$ for $\nu \ge 0$ and oscillates with $x^{-1/2}$ decay; $Y_\nu$ (second kind, Weber/Neumann) diverges as $x \to 0^+$.

> [!question]- SF1T8. Modified Bessel functions $I_\nu(x)$ and $K_\nu(x)$
> Non-oscillatory solutions of $x^2 y'' + x y' - (x^2 + \nu^2)y = 0$. $I_\nu$ (first kind) is finite at $x = 0$ ($\nu \ge 0$) and grows exponentially; $K_\nu$ (second kind) diverges at $x \to 0^+$ and decays exponentially to zero as $x \to \infty$.

> [!question]- SF1T9. Classical orthogonal polynomials ($P_n, T_n, H_n, L_n$)
> Terminating polynomial solutions of singular Sturm-Liouville ODEs: Legendre $P_n$ on $[-1, 1]$ ($w = 1$), Chebyshev $T_n$ on $[-1, 1]$ ($w = (1-x^2)^{-1/2}$), Hermite $H_n$ on $(-\infty, \infty)$ ($w = e^{-x^2}$), and Laguerre $L_n$ on $[0, \infty)$ ($w = e^{-x}$).

> [!question]- SF1T10. Regular vs. singular Sturm-Liouville problem
> A regular problem has a finite interval $[a, b]$, $p(x) > 0$ and $w(x) > 0$ on all of $[a, b]$, and separated homogeneous BCs at both ends. A singular problem has an infinite interval or $p(x) = 0$ at an endpoint, where boundedness replaces the BC.


## Theory check

> [!question]- SF1C1. Why does $(x^2 + 4)y'' + xy' + y = 0$ have a finite guaranteed convergence radius about $x_0 = 0$ even though $x^2 + 4$ never vanishes on the real line?
> Complex singularities restrict real power series. The denominator $x^2 + 4$ has complex conjugate roots at $x = \pm 2i$, which lie at distance $2$ from $x_0 = 0$ in the complex plane, limiting the guaranteed radius to $R = 2$.

> [!question]- SF1C2. Why can a Legendre polynomial $P_n(x)$ converge for all real $x$ ($R = \infty$) even though Legendre's equation has singular points at $x = \pm 1$?
> Theorem 8.1 gives only a guaranteed lower bound ($R \ge 1$). When $\alpha = n$ is a non-negative integer, the recurrence terminates into a finite-degree polynomial that is analytic everywhere (while the second solution $Q_n(x)$ still diverges at $x = \pm 1$).

> [!question]- SF1C3. When does Theorem 8.2 guarantee one purely even series solution and one purely odd series solution about $x = 0$?
> When $p(x)$ and $q(x)$ are analytic at $x = 0$ with $p(x)$ an odd function ($p(-x) = -p(x)$) and $q(x)$ an even function ($q(-x) = q(x)$), as in Legendre's equation (unlike Airy's equation where $q(x) = -x$ is odd).

> [!question]- SF1C4. Why is checking finite limits $\lim_{x\to 0} x p(x)$ and $\lim_{x\to 0} x^2 q(x)$ not enough to classify $x = 0$ as a regular singular point when $q(x)$ contains $x^{5/3}$?
> The finite-limit test is sufficient only for quotients of analytic functions (like rational functions). Even though $x^2 \cdot x^{5/3} = x^{11/3} \to 0$, $x^{11/3}$ is still not analytic at $x = 0$ (its fourth derivative blows up), making $x = 0$ an irregular singular point.

> [!question]- SF1C5. How do the three Frobenius indicial-root cases determine whether $y_2(x)$ contains a $\ln x$ term?
> Case 1 ($r_1 - r_2 \notin \mathbb{Z}$): never has $\ln x$. Case 2 ($r_1 = r_2$): always has $y_1 \ln x$. Case 3 ($r_1 - r_2 = N \in \mathbb{Z}^+$): maybe ($C y_1 \ln x$), where $C = 0$ if $r = r_2$ gives $0 \cdot b_N = 0$ (as in Bessel $\nu = 1/2$) and $C \ne 0$ if $0 \cdot b_N \ne 0$ (as in integer Bessel $\nu = M \ge 1$).

> [!question]- SF1C6. Why does a solid cylindrical rod discard $Y_0$ or $K_0$, whereas a hollow annular fin between $r_1 > 0$ and $r_2 > r_1$ keeps both $I_0$ and $K_0$?
> Both $Y_0(z)$ and $K_0(z)$ diverge logarithmically as $z \to 0^+$. A solid rod includes $r = 0$, so physical boundedness forces $c_2 = 0$; an annular fin excludes $r = 0$, so both functions stay finite and are needed to satisfy the two radial boundary conditions.

> [!question]- SF1C7. What physical requirement in spherical problems forces the parameter $\alpha$ in Legendre's equation to be a non-negative integer $n$?
> For non-integer $\alpha$, both infinite series solutions diverge at the north and south poles $x = \cos\phi = \pm 1$. Requiring a finite physical solution at the poles forces the recurrence to terminate into a polynomial, which occurs only when $\alpha = n \in \{0, 1, 2, \dots\}$.

> [!question]- SF1C8. What are the key spectral properties guaranteed by the Fundamental Sturm-Liouville Theorem, and what weight $w(r)$ applies to radial Bessel modes on $[0, R]$?
> Eigenvalues $\lambda_1 < \lambda_2 < \dots$ are real, simple, and tend to $+\infty$; the $n$-th eigenfunction has $n - 1$ interior zeros; eigenfunctions for distinct eigenvalues satisfy $\int_a^b y_m y_n w(x)\,dx = 0$. Radial Bessel modes $J_\nu(\alpha_{\nu,n}r/R)$ are orthogonal with weight $w(r) = r$.
