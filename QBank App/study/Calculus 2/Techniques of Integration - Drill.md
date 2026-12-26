---
type: drill-set
generated: drill_to_md
drill: calc2-techniques-of-integration
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Techniques of Integration"
companion: "[[Techniques of Integration - Reviewer]]"
tags:
  - drill
---
# Techniques of Integration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Techniques of Integration - Reviewer]].

## Formulas from memory

> [!question]- TI1F1. Integration by parts formula for indefinite integrals and for definite integrals on $[a, b]$
> $$\int u\,dv = uv - \int v\,du$$ and $$\int_a^b u\,dv = \Big[uv\Big]_a^b - \int_a^b v\,du$$

> [!question]- TI1F2. Closed-form cyclic integrals $\int e^{ax}\sin(bx)\,dx$ and $\int e^{ax}\cos(bx)\,dx$
> $$\int e^{ax}\sin(bx)\,dx = \frac{e^{ax}(a\sin bx - b\cos bx)}{a^2 + b^2} + C$$ and $$\int e^{ax}\cos(bx)\,dx = \frac{e^{ax}(a\cos bx + b\sin bx)}{a^2 + b^2} + C$$

> [!question]- TI1F3. Reduction formulas for $\int \sin^n x\,dx$ and $\int \cos^n x\,dx$ ($n \ge 2$)
> $$\int \sin^n x\,dx = -\frac{1}{n}\sin^{n-1}x\cos x + \frac{n-1}{n}\int \sin^{n-2}x\,dx$$ and $$\int \cos^n x\,dx = \frac{1}{n}\cos^{n-1}x\sin x + \frac{n-1}{n}\int \cos^{n-2}x\,dx$$

> [!question]- TI1F4. Fundamental trigonometric antiderivatives for $\tan u$, $\cot u$, $\sec u$, and $\csc u$ (with absolute-value bars)
> $\int \tan u\,du = \ln\lvert\sec u\rvert + C$, $\int \cot u\,du = \ln\lvert\sin u\rvert + C$, $\int \sec u\,du = \ln\lvert\sec u + \tan u\rvert + C$, and $\int \csc u\,du = \ln\lvert\csc u - \cot u\rvert + C$.

> [!question]- TI1F5. Wallis's formula for $\int_0^{\pi/2} \sin^m u \cos^n u\,du$ and the rule for $\alpha$
> $$\int_0^{\pi/2} \sin^m u \cos^n u\,du = \frac{[(m-1)(m-3)\cdots][(n-1)(n-3)\cdots]}{(m+n)(m+n-2)\cdots}\cdot \alpha$$ where $\alpha = \frac{\pi}{2}$ if both $m$ and $n$ are even (including $0$), and $\alpha = 1$ otherwise.

> [!question]- TI1F6. The three standard trigonometric substitutions for $\sqrt{a^2 - u^2}$, $\sqrt{a^2 + u^2}$, and $\sqrt{u^2 - a^2}$
> $\sqrt{a^2 - u^2} \to u = a\sin\theta$ (radical $= a\cos\theta$); $\sqrt{a^2 + u^2} \to u = a\tan\theta$ (radical $= a\sec\theta$); $\sqrt{u^2 - a^2} \to u = a\sec\theta$ (radical $= a\tan\theta$).

> [!question]- TI1F7. Direct inverse-trigonometric integrals for $\frac{du}{\sqrt{a^2 - u^2}}$, $\frac{du}{a^2 + u^2}$, and $\frac{du}{u\sqrt{u^2 - a^2}}$
> $\int \frac{du}{\sqrt{a^2 - u^2}} = \arcsin\frac{u}{a} + C$, $\int \frac{du}{a^2 + u^2} = \frac{1}{a}\arctan\frac{u}{a} + C$, and $\int \frac{du}{u\sqrt{u^2 - a^2}} = \frac{1}{a}\operatorname{arcsec}\frac{\lvert u\rvert}{a} + C$.

> [!question]- TI1F8. Weierstrass substitution $t = \tan(x/2)$ expressions for $\sin x$, $\cos x$, and $dx$
> $$\sin x = \frac{2t}{1 + t^2}, \qquad \cos x = \frac{1 - t^2}{1 + t^2}, \qquad dx = \frac{2\,dt}{1 + t^2}$$ for $-\pi < x < \pi$.

> [!question]- TI1F9. Improper $p$-integral convergence thresholds and values on $[1, \infty)$ and $(0, 1]$
> $\int_1^{\infty} \frac{dx}{x^p} = \frac{1}{p - 1}$ converges iff $p > 1$; $\int_0^1 \frac{dx}{x^p} = \frac{1}{1 - p}$ converges iff $p < 1$. Both diverge at $p = 1$.

> [!question]- TI1F10. Leibniz integral rule for differentiating $\int_{a(x)}^{b(x)} f(x, t)\,dt$
> $$\frac{d}{dx}\int_{a(x)}^{b(x)} f(x, t)\,dt = f(x, b(x))b'(x) - f(x, a(x))a'(x) + \int_{a(x)}^{b(x)} \frac{\partial f}{\partial x}(x, t)\,dt$$

> [!question]- TI1F11. Gamma function definition, recursion, half-integer anchor $\Gamma(1/2)$, and Beta-Gamma identity
> $\Gamma(n) = \int_0^{\infty} x^{n-1}e^{-x}\,dx$ ($n > 0$), $\Gamma(n+1) = n\Gamma(n)$ ($= n!$ for non-negative integers), $\Gamma(1/2) = \sqrt{\pi}$, and $B(m, n) = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$.

> [!question]- TI1F12. Composite Trapezoidal ($T_n$) and Simpson's $1/3$ ($S_n$) formulas with their theoretical error bounds
> $T_n = \frac{h}{2}(y_0 + 2y_1 + \cdots + 2y_{n-1} + y_n)$ with $\lvert E_T\rvert \le \frac{K_2(b-a)^3}{12n^2}$; $S_n = \frac{h}{3}(y_0 + 4y_1 + 2y_2 + \cdots + 4y_{n-1} + y_n)$ ($n$ even) with $\lvert E_S\rvert \le \frac{K_4(b-a)^5}{180n^4}$, where $h = \frac{b-a}{n}$.


## Problems with fresh numbers

### TI1P1

Evaluate the definite integral $I = \int_1^{ 8 } 3\,x\ln x\,dx$ using integration by parts.

> [!question]- Part 1. Find the numerical value of $I$.
> **Hint**
>
> Choose $u = \ln x$ and $dv = 3x\,dx$ by LIATE, giving $I = 3\left[\frac{x^2}{2}\ln x - \frac{x^2}{4}\right]_1^{ 8 }$.
>
> **Work**
>
> $I = 3\left(\frac{ 8^2}{2}\ln(8) - \frac{ 8^2 - 1}{4}\right) = 152.3764$
>
> **Answer:** $I = 152.376$

### TI1P2

Use Wallis's formula with limit scaling to evaluate two definite trigonometric integrals: $I_1 = \int_0^{\pi/6} 8\cos^6(3x)\sin^2(3x)\,dx$ and $I_2 = \int_0^{\pi/2} 4\sin^5(1\theta)\cos^5(1\theta)\,d\theta$.

> [!question]- Part 1. Find $I_1$ (both exponents even).
> **Hint**
>
> Substitute $u = 3x$ to pull out $1/3$, then apply Wallis with $m = 2, n = 6$ and $\alpha = \pi/2$: $\frac{1\cdot(5\cdot 3\cdot 1)}{8\cdot 6\cdot 4\cdot 2}\cdot\frac{\pi}{2} = \frac{5\pi}{256}$.
>
> **Work**
>
> $I_1 = \frac{ 8 }{ 3 }\cdot\frac{5\pi}{256} = 0.16362$
>
> **Answer:** $I_1 = 0.1636$

> [!question]- Part 2. Find $I_2$ (odd exponents).
> **Hint**
>
> Substitute $u = 1\theta$ to pull out $1/1$, then apply Wallis with $m = 5, n = 5$ and $\alpha = 1$: $\frac{(4\cdot 2)(4\cdot 2)}{10\cdot 8\cdot 6\cdot 4\cdot 2} = \frac{1}{60}$.
>
> **Work**
>
> $I_2 = \frac{ 4 }{ 1 }\cdot\frac{1}{60} = 0.0667$
>
> **Answer:** $I_2 = 0.06667$

### TI1P3

Evaluate two definite integrals using inverse-trigonometric and trigonometric substitution forms: $I_1 = \int_0^{ 1 } \frac{ 6 }{ 50 + 2x^2}\,dx$ and $I_2 = \int_0^{ 2 } \frac{dx}{(25 - x^2)^{3/2}}$.

> [!question]- Part 1. Find $I_1$ (in radians for $\arctan$).
> **Hint**
>
> Factor out $2$ from the denominator to get $\frac{ 6 }{ 2 }\int_0^{ 1 }\frac{dx}{ 5^2 + x^2} = \frac{ 6 }{ 2\cdot5}\arctan\left(\frac{x}{ 5 }\right)\Big|_0^{ 1 }$.
>
> **Work**
>
> $I_1 = \frac{ 6 }{(2)(5)}\arctan\left(\frac{ 1 }{ 5 }\right) = 0.1184$
>
> **Answer:** $I_1 = 0.1184$

> [!question]- Part 2. Find $I_2$ using $x = 5\sin\theta$.
> **Hint**
>
> With $x = 5\sin\theta$, $\int \frac{dx}{(5^2 - x^2)^{3/2}} = \frac{1}{ 5^2}\tan\theta = \frac{x}{ 5^2\sqrt{ 5^2 - x^2}}$.
>
> **Work**
>
> $I_2 = \frac{ 2 }{ 25\sqrt{ 25 - 2^2}} = 0.0175$
>
> **Answer:** $I_2 = 0.01746$

### TI1P4

Decompose $\frac{x}{(x + 3)(x + 7)} = \frac{A}{x + 3} + \frac{B}{x + 7}$ by Heaviside cover-up and evaluate $I = \int_{ 1 }^{ 7 } \frac{x}{(x + 3)(x + 7)}\,dx$.

> [!question]- Part 1. Find the partial-fraction constants $A$ and $B$.
> **Hint**
>
> Cover $(x + 3)$ and evaluate at $x = -3$ for $A$; cover $(x + 7)$ and evaluate at $x = -7$ for $B$.
>
> **Work**
>
> $A = \frac{-3}{ 7 - 3} = -0.750$, $B = \frac{-7}{ 3 - 7} = 1.750$
>
> **Answer:** $A = -0.7500$; $B = 1.750$

> [!question]- Part 2. Find the definite integral $I$.
> **Hint**
>
> $I = A\ln\left(\frac{ 7 + 3}{ 1 + 3}\right) + B\ln\left(\frac{ 7 + 7}{ 1 + 7}\right)$
>
> **Work**
>
> $I = (-0.750)\ln\left(\frac{ 7 + 3}{ 1 + 3}\right) + (1.750)\ln\left(\frac{ 7 + 7}{ 1 + 7}\right) = 0.2921$
>
> **Answer:** $I = 0.2921$

### TI1P5

Evaluate two convergent improper integrals: Type 1 $I_1 = \int_{ 4 }^{\infty} \frac{ 5 }{x^{ 1.5 }}\,dx$ and Type 2 $I_2 = \int_0^{ 6 } \frac{ 2 }{\sqrt{ 6 - x}}\,dx$.

> [!question]- Part 1. Find $I_1$ (infinite upper limit).
> **Hint**
>
> Since $p = 1.5 > 1$, $\int_{ 4 }^{\infty} 5x^{-1.5}\,dx = \lim_{t\to\infty}\left[-\frac{ 5 }{(1.5 - 1)x^{ 1.5 - 1}}\right]_{ 4 }^t = \frac{ 5 }{(1.5 - 1)4^{ 1.5 - 1}}$.
>
> **Work**
>
> $I_1 = \frac{ 5 }{(1.5 - 1)(4)^{ 1.5 - 1}} = 5.0000$
>
> **Answer:** $I_1 = 5.0000$

> [!question]- Part 2. Find $I_2$ (endpoint discontinuity at $x = 6^-$).
> **Hint**
>
> $\int_0^{ 6 } 2(6 - x)^{-1/2}\,dx = \lim_{t\to 6^-}\Big[-2(2)\sqrt{ 6 - x}\Big]_0^t = 2(2)\sqrt{ 6 }$.
>
> **Work**
>
> $I_2 = 2(2)\sqrt{ 6 } = 9.7980$
>
> **Answer:** $I_2 = 9.798$

### TI1P6

Use special-function identities for two problems: (1) evaluate $I = \int_0^{\infty} 3\,x^4 e^{-5x}\,dx$ via the Gamma function; (2) for the ellipse $\frac{x^2}{ 144 } + \frac{y^2}{ 49 } = 1$, find its eccentricity $k$ and perimeter $P$ using Ramanujan's approximation $P \approx \pi\big[3(a + b) - \sqrt{(3a + b)(a + 3b)}\big]$.

> [!question]- Part 1. Find the Gamma integral $I$.
> **Hint**
>
> Substitute $u = 5x$ to get $\frac{ 3\,\Gamma(5)}{ 5^5} = \frac{24(3)}{ 5^5}$.
>
> **Work**
>
> $I = \frac{ 3(4!)}{ 5^5} = \frac{24(3)}{ 5^5} = 0.0230$
>
> **Answer:** $I = 0.02304$

> [!question]- Part 2. Find the ellipse eccentricity $k$ and approximate perimeter $P$.
> **Hint**
>
> $a = 12, b = 7$, $k = \sqrt{1 - b^2/a^2}$, and $P \approx \pi[3(a+b) - \sqrt{(3a+b)(a+3b)}]$.
>
> **Work**
>
> $k = \sqrt{1 - \frac{ 49 }{ 144 }} = 0.8122$, $P \approx 60.728$
>
> **Answer:** $k = 0.8122$; $P = 60.728$

### TI1P7

Approximate $I = \int_0^{ 8 } \frac{dx}{x + 3}$ using $n = 4$ subintervals ($h = 2.000$).

> [!question]- Part 1. Compute the Trapezoidal approximation $T_4$ and Simpson's $1/3$ approximation $S_4$.
> **Hint**
>
> Evaluate $y_i = \frac{1}{x_i + 3}$ at $x_0 = 0, x_1 = h, x_2 = 2h, x_3 = 3h, x_4 = 8$, then apply $T_4 = \frac{h}{2}(y_0 + 2y_1 + 2y_2 + 2y_3 + y_4)$ and $S_4 = \frac{h}{3}(y_0 + 4y_1 + 2y_2 + 4y_3 + y_4)$.
>
> **Work**
>
> $T_4 = \frac{ 2.000 }{2}(0.3333 + 2(0.2000 + 0.1429 + 0.1111) + 0.0909) = 1.3322$; $S_4 = \frac{ 2.000 }{3}(0.3333 + 4(0.2000 + 0.1111) + 2(0.1429) + 0.0909) = 1.3029$
>
> **Answer:** $T_4 = 1.3322$; $S_4 = 1.3029$

> [!question]- Part 2. Compute the theoretical Trapezoidal error bound $\lvert E_T \rvert$ on $[0, 8]$.
> **Hint**
>
> $f''(x) = \frac{2}{(x + 3)^3}$ is maximized at $x = 0$, so $K_2 = \frac{2}{ 3^3}$ and $\lvert E_T \rvert \le \frac{K_2(8 - 0)^3}{12(4)^2}$.
>
> **Work**
>
> $K_2 = 0.0741$, $\lvert E_T \rvert \le \frac{(0.0741)(8^3)}{192} = 0.1975$
>
> **Answer:** $|E_T| = 0.1975$


## Terms

> [!question]- TI1T1. LIATE heuristic
> Priority order for selecting $u$ in integration by parts: Logarithmic, Inverse trig/hyperbolic, Algebraic, Trigonometric, Exponential (reading left to right, provided the remaining $dv$ can be integrated in one step).

> [!question]- TI1T2. Tabular integration
> A two-column shortcut for repeated integration by parts on $P(x)g(x)$: differentiate the polynomial $P(x)$ down to $0$ in column $D$, integrate $g(x)$ down in column $I$, and sum diagonal products with alternating $+, -, +, -$ signs.

> [!question]- TI1T3. Cyclic integration by parts
> Applying integration by parts twice when neither factor terminates (such as $e^{ax}\sin bx$ or $\sec^3 x$) until the original integral $I$ reappears on the right-hand side, then solving algebraically for $I$.

> [!question]- TI1T4. Reduction formula (recursion formula)
> An identity that expresses an integral $I_n$ depending on an integer parameter $n$ in terms of an algebraic or trigonometric term plus a lower-order integral $I_{n-1}$ or $I_{n-2}$ of the same family.

> [!question]- TI1T5. Weierstrass substitution
> The half-angle tangent substitution $t = \tan(x/2)$ on $(-\pi, \pi)$ that converts any rational function of $\sin x$ and $\cos x$ into an ordinary rational function of $t$.

> [!question]- TI1T6. Proper vs. improper rational function
> A rational function $P(x)/Q(x)$ is proper when $\deg P < \deg Q$ and improper when $\deg P \ge \deg Q$; improper rational functions require polynomial long division before partial-fraction decomposition.

> [!question]- TI1T7. Heaviside cover-up shortcut
> A fast method to find the coefficient $A_i$ over a distinct linear factor $(x - r_i)$ by covering $(x - r_i)$ in the denominator and evaluating the rest of the rational function at $x = r_i$.

> [!question]- TI1T8. Type 1 vs. Type 2 improper integral
> Type 1 has at least one infinite integration limit ($\infty$ or $-\infty$); Type 2 has an infinite discontinuity (vertical asymptote) at an endpoint or interior point of a finite interval $[a, b]$.

> [!question]- TI1T9. Cauchy Principal Value (PV)
> The symmetric limit $\lim_{R\to\infty}\int_{-R}^{R} f(x)\,dx$ (or symmetric limit around a pole); it can exist as a finite number even when the underlying improper integral diverges.

> [!question]- TI1T10. Non-elementary integral ("non-integrability function")
> An integral whose antiderivative cannot be written as a finite combination of polynomials, logs, exponentials, and trig functions, such as $\int e^{-x^2}\,dx$, $\int \frac{\sin x}{x}\,dx$, $\int \sin(x^2)\,dx$, or elliptic integrals.


## Theory check

> [!question]- TI1C1. Why does LIATE place $\ln x$ and $\arctan x$ ahead of $x^2$, even though differentiating $x^2$ eventually reaches zero?
> You cannot set $dv = \ln x\,dx$ or $dv = \arctan x\,dx$ without already knowing their antiderivatives (which themselves require IBP). Setting them as $u$ converts them into rational derivatives ($1/x$ or $1/(1+x^2)$) that combine cleanly with $v = x^3/3$.

> [!question]- TI1C2. When evaluating $\int_0^{\pi/2} \cos^6 x\,dx$ with Wallis's formula, should you use $\alpha = \pi/2$ or $\alpha = 1$, and why?
> Use $\alpha = \pi/2$. Here $m = 0$ (from $\sin^0 x$) and $n = 6$, and $0$ is an even integer, so both $m$ and $n$ are even, giving $\frac{5\cdot 3\cdot 1}{6\cdot 4\cdot 2}\cdot\frac{\pi}{2} = \frac{5\pi}{32}$.

> [!question]- TI1C3. Why does $\int \frac{dx}{\sqrt{x^2 - 9}}$ require splitting $x > 3$ and $x < -3$ under $x = 3\sec\theta$, whereas $\int \frac{dx}{\sqrt{x^2 + 9}}$ does not?
> For $x = 3\tan\theta$, $\sec\theta > 0$ on all of $(-\pi/2, \pi/2)$, so $\sqrt{x^2+9} = 3\sec\theta$ everywhere. For $x = 3\sec\theta$, $\sqrt{x^2-9} = 3\lvert\tan\theta\rvert$, which stays non-negative only on $[0, \pi/2)$ ($x \ge 3$) and $[\pi, 3\pi/2)$ ($x \le -3$).

> [!question]- TI1C4. How many undetermined constants appear in the partial-fraction template for denominator $x(x^2 + 4)(x - 2)^3$, and which ones come directly from Heaviside cover-up?
> Six constants: $\frac{A}{x} + \frac{Bx+C}{x^2+4} + \frac{D_1}{x-2} + \frac{D_2}{(x-2)^2} + \frac{D_3}{(x-2)^3}$. Only two ($A$ at $x = 0$ and the highest repeated-power constant $D_3$ at $x = 2$) come directly from cover-up.

> [!question]- TI1C5. A student writes $\int_{-2}^2 \frac{dx}{x^3} = 0$ because $1/x^3$ is an odd function on a symmetric interval. Does the improper integral converge to $0$?
> No. The integrand has an infinite discontinuity at $x = 0 \in [-2, 2]$, and $\int_0^2 x^{-3}\,dx = +\infty$, so the improper integral diverges. Zero is only the Cauchy Principal Value.

> [!question]- TI1C6. What error occurs if you start partial-fraction decomposition on an improper rational integrand ($\deg P \ge \deg Q$) without polynomial long division first?
> You lose the polynomial quotient (constant and positive-power $x$ terms), leaving an inconsistent system of equations for the partial-fraction constants.

> [!question]- TI1C7. How does doubling the number of subintervals $n$ affect the error bound of the Trapezoidal rule ($T_n$) compared to Simpson's $1/3$ rule ($S_n$)?
> In $T_n$, $\lvert E_T\rvert \propto n^{-2}$, so doubling $n$ cuts the error bound by a factor of $4$. In $S_n$, $\lvert E_S\rvert \propto n^{-4}$, so doubling $n$ cuts the error bound by a factor of $16$.

> [!question]- TI1C8. Why must you check the interval before replacing $\sqrt{1 - \cos x}$ with $\sqrt{2}\sin(x/2)$?
> Because $\sqrt{1 - \cos x} = \sqrt{2\sin^2(x/2)} = \sqrt{2}\lvert\sin(x/2)\rvert$: it equals $+\sqrt{2}\sin(x/2)$ on $[0, 2\pi]$, but flips sign to $-\sqrt{2}\sin(x/2)$ on $[-2\pi, 0]$.
