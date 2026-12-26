---
type: drill-set
generated: drill_to_md
drill: calc2-foundations-of-integration
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Foundations of Integration"
companion: "[[Foundations of Integration - Reviewer]]"
tags:
  - drill
---
# Foundations of Integration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Foundations of Integration - Reviewer]].

## Formulas from memory

> [!question]- FI1F1. Power rule ($n \neq -1$) and logarithm rule ($n = -1$) for indefinite integration
> $$\int u^n\,du = \frac{u^{n+1}}{n+1} + C \quad (n \neq -1), \qquad \int \frac{du}{u} = \ln|u| + C \quad (u \neq 0)$$

> [!question]- FI1F2. Exponential integral formulas for $\int e^u\,du$ and $\int a^u\,du$ ($a > 0, a \neq 1$), plus linear argument $u = kx$
> $$\int e^u\,du = e^u + C, \qquad \int a^u\,du = \frac{a^u}{\ln a} + C$$ For $u = kx$ ($k \neq 0$), divide by $k$: $\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$ and $\int a^{kx}\,dx = \frac{a^{kx}}{k\ln a} + C$.

> [!question]- FI1F3. Six basic trigonometric antiderivatives: $\sin u$, $\cos u$, $\tan u$, $\cot u$, $\sec u$, and $\csc u$
> $\int \sin u\,du = -\cos u + C$; $\int \cos u\,du = \sin u + C$; $\int \tan u\,du = -\ln|\cos u| + C = \ln|\sec u| + C$; $\int \cot u\,du = \ln|\sin u| + C$; $\int \sec u\,du = \ln|\sec u + \tan u| + C$; $\int \csc u\,du = \ln|\csc u - \cot u| + C$.

> [!question]- FI1F4. Squared trigonometric integrals for $\sec^2 u$, $\csc^2 u$, $\tan^2 u$, $\cot^2 u$, $\sin^2 u$, and $\cos^2 u$
> $\int \sec^2 u\,du = \tan u + C$; $\int \csc^2 u\,du = -\cot u + C$; $\int \tan^2 u\,du = \tan u - u + C$; $\int \cot^2 u\,du = -\cot u - u + C$; $\int \sin^2 u\,du = \frac{u}{2} - \frac{\sin 2u}{4} + C$; $\int \cos^2 u\,du = \frac{u}{2} + \frac{\sin 2u}{4} + C$.

> [!question]- FI1F5. Three inverse trigonometric integral formulas for $a > 0$: $\frac{du}{\sqrt{a^2 - u^2}}$, $\frac{du}{a^2 + u^2}$, and $\frac{du}{u\sqrt{u^2 - a^2}}$
> $$\int \frac{du}{\sqrt{a^2 - u^2}} = \arcsin\frac{u}{a} + C \;(|u| < a), \qquad \int \frac{du}{a^2 + u^2} = \frac{1}{a}\arctan\frac{u}{a} + C$$ $$\int \frac{du}{u\sqrt{u^2 - a^2}} = \frac{1}{a}\operatorname{arcsec}\frac{|u|}{a} + C \;(|u| > a)$$

> [!question]- FI1F6. Basic hyperbolic integrals for $\sinh u$, $\cosh u$, $\tanh u$, $\coth u$, $\operatorname{sech}^2 u$, and $\operatorname{csch}^2 u$
> $\int \sinh u\,du = \cosh u + C$; $\int \cosh u\,du = \sinh u + C$; $\int \tanh u\,du = \ln(\cosh u) + C$; $\int \coth u\,du = \ln|\sinh u| + C$; $\int \operatorname{sech}^2 u\,du = \tanh u + C$; $\int \operatorname{csch}^2 u\,du = -\coth u + C$.

> [!question]- FI1F7. Inverse hyperbolic and logarithmic quadratic denominator integrals ($a > 0$) for $\frac{du}{\sqrt{u^2 + a^2}}$, $\frac{du}{a^2 - u^2}$, and $\frac{du}{u^2 - a^2}$
> $$\int \frac{du}{\sqrt{u^2 + a^2}} = \ln\left(u + \sqrt{u^2 + a^2}\right) + C$$ $$\int \frac{du}{a^2 - u^2} = \frac{1}{2a}\ln\left|\frac{a+u}{a-u}\right| + C, \qquad \int \frac{du}{u^2 - a^2} = \frac{1}{2a}\ln\left|\frac{u-a}{u+a}\right| + C$$

> [!question]- FI1F8. Four closed-form sigma power sums from $i = 1$ to $n$: $\sum c$, $\sum i$, $\sum i^2$, and $\sum i^3$
> $$\sum_{i=1}^{n} c = cn, \quad \sum_{i=1}^{n} i = \frac{n(n+1)}{2}, \quad \sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}, \quad \sum_{i=1}^{n} i^3 = \left[\frac{n(n+1)}{2}\right]^2$$

> [!question]- FI1F9. Uniform Riemann sum step size $\Delta x$, grid points $x_i$, and sample points for $L_n$, $R_n$, and $M_n$ on $[a, b]$
> $\Delta x = \frac{b - a}{n}$ and $x_i = a + i\Delta x$. Left sum $L_n$ samples $x_i^* = x_{i-1}$, Right sum $R_n$ samples $x_i^* = x_i$, and Midpoint sum $M_n$ samples $x_i^* = \frac{1}{2}(x_{i-1} + x_i)$.

> [!question]- FI1F10. Fundamental Theorem of Calculus Part 1 (variable limits $u(x)$ to $v(x)$) and Part 2 (Evaluation / Net Change)
> Part 1 (Leibniz form): $$\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt = f(v(x))\,v'(x) - f(u(x))\,u'(x)$$ Part 2 / Net Change: $$\int_a^b F'(x)\,dx = F(b) - F(a)$$

> [!question]- FI1F11. Average value $f_{\text{avg}}$ (MVT for Integrals) and root-mean-square value $f_{\text{rms}}$ of $f(x)$ on $[a, b]$
> $$f_{\text{avg}} = f(c) = \frac{1}{b - a}\int_a^b f(x)\,dx, \qquad f_{\text{rms}} = \sqrt{\frac{1}{b - a}\int_a^b [f(x)]^2\,dx}$$ Both share the same units as $f(x)$.

> [!question]- FI1F12. Definite $u$-substitution limit-change rule and even/odd symmetry rules on $[-a, a]$
> Definite $u$-substitution: $$\int_a^b f(g(x))\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du$$ Symmetry on $[-a, a]$ (for continuous $f$): $\int_{-a}^a f(x)\,dx = 2\int_0^a f(x)\,dx$ if $f$ is even, and $0$ if $f$ is odd.


## Problems with fresh numbers

### FI1P1

A curve satisfies $y(x) = \int \left(e^{ 2x} - 6x\right)dx$ and passes through the point $(0.5, 7)$.

> [!question]- Part 1. Find the constant of integration $C$.
> **Hint**
>
> Integrate term by term to get $y(x) = \frac{1}{k}e^{kx} - bx^2 + C$, then plug in $x = x_0$ and $y = y_0$.
>
> **Work**
>
> $y(x) = \frac{1}{ 2 }e^{ 2x} - 3x^2 + C$. Substituting $x = 0.5, y = 7$: $C = 7 + 3(0.5)^2 - \frac{1}{ 2 }e^{ 2(0.5)} = 6.3909$
>
> **Answer:** $C = 6.3909$

### FI1P2

Consider $f(x) = 1x^2 + 2$ on the interval $[0, 6]$ partitioned into $n = 4$ equal subintervals.

> [!question]- Part 1. Compute the Left Riemann sum $L_4$ and Right Riemann sum $R_4$.
> **Hint**
>
> Use $\Delta x = b/4$; $L_4$ samples at $0, \Delta x, 2\Delta x, 3\Delta x$ and $R_4$ samples at $\Delta x, 2\Delta x, 3\Delta x, 4\Delta x$.
>
> **Work**
>
> $\Delta x = 6/4 = 1.50$. $L_4 = 1.50(14(1)(1.50)^2 + 4(2)) = 59.250$; $R_4 = 1.50(30(1)(1.50)^2 + 4(2)) = 113.250$
>
> **Answer:** $L_4 = 59.250$; $R_4 = 113.250$

> [!question]- Part 2. Compute the Midpoint Riemann sum $M_4$ and the exact definite integral $\int_0^{ 6 } (1x^2 + 2)\,dx$.
> **Hint**
>
> $M_4$ samples at $0.5\Delta x, 1.5\Delta x, 2.5\Delta x, 3.5\Delta x$; exact integral is $[\frac{c}{3}x^3 + dx]_0^b$.
>
> **Work**
>
> $M_4 = 1.50(21(1)(1.50)^2 + 4(2)) = 82.875$; exact $I = \frac{ 1(6)^3}{3} + 2(6) = 84.000$
>
> **Answer:** $M_4 = 82.875$; $I = 84.000$

### FI1P3

Evaluate two definite integrals involving sign conventions and reversed limits: (1) $I_1 = \int_{\pi/8 }^{\pi/4 } 1\sin(8x)\,dx$, and (2) $I_2 = \int_{-5 }^{-16 } \frac{dx}{x + 3 }$ (from $-5$ to $-16$).

> [!question]- Part 1. Find the signed value of $I_1$.
> **Hint**
>
> $\int \sin(kx)\,dx = -\frac{1}{k}\cos(kx)$; evaluate in radians.
>
> **Work**
>
> $I_1 = \left[-\frac{ 1 }{ 8 }\cos(8x)\right]_{\pi/8 }^{\pi/4 } = -\frac{ 1 }{ 8 }(\cos 2\pi - \cos\pi) = -\frac{ 1 }{ 4 } = -0.2500$
>
> **Answer:** $I_1 = -0.2500$

> [!question]- Part 2. Find the value of $I_2$ keeping the stated reversed limits.
> **Hint**
>
> Use $\ln|x + c|$ because $x + c < 0$ across $[-b, -a]$.
>
> **Work**
>
> $I_2 = \left[\ln|x + 3|\right]_{-5 }^{-16 } = \ln|-16 + 3| - \ln|-5 + 3| = \ln\left(\frac{ 13 }{ 2 }\right) = 1.8718$
>
> **Answer:** $I_2 = 1.8718$

### FI1P4

Apply the Net Change Theorem to two rates: (1) a body moves with velocity $v(t) = 1.5\sin(\pi t)\text{ m/s}$ between $t_1 = 0.30\text{ s}$ and $t_2 = 0.50\text{ s}$; (2) a plant has marginal cost $C'(x) = 200 + 6x - \frac{x^2}{ 6 }\text{ pesos/unit}$ and fixed cost $C(0) = 250\text{ pesos}$.

> [!question]- Part 1. Find the distance $s$ covered in meters between $t_1$ and $t_2$.
> **Hint**
>
> On $[t_1, t_2] \subset [0, 1]$, $v(t) \ge 0$, so $s = \int_{t_1}^{t_2} A\sin(\pi t)\,dt = \frac{A}{\pi}[\cos(\pi t_1) - \cos(\pi t_2)]$.
>
> **Work**
>
> $s = \frac{ 1.5 }{\pi}\bigl[\cos(\pi\cdot 0.30) - \cos(\pi\cdot 0.50)\bigr] = 0.2806\text{ m}$
>
> **Answer:** $s = 0.2806$ m

> [!question]- Part 2. Find the total cost $C(15)$ in pesos for producing $15$ units.
> **Hint**
>
> $C(N) = C(0) + \int_0^N C'(x)\,dx = F_0 + c_0 N + \frac{c_1}{2}N^2 - \frac{N^3}{3k}$.
>
> **Work**
>
> $C(15) = 250 + 200(15) + \frac{ 6 }{2}(15)^2 - \frac{(15)^3}{3(6)} = 3,737.50\text{ pesos}$
>
> **Answer:** $C(N) = 3,737.50$ pesos

### FI1P5

(1) An AC voltage is $v(t) = 280\sin(\omega t)\text{ V}$ over one half-cycle $[0, \pi/\omega]$. (2) Consider $f(x) = 1x^2$ on $[1, 4]$.

> [!question]- Part 1. Find the half-cycle average voltage $v_{\text{avg}}$ and RMS voltage $v_{\text{rms}}$ in volts.
> **Hint**
>
> $v_{\text{avg}} = \frac{2V_m}{\pi}$ and $v_{\text{rms}} = \frac{V_m}{\sqrt{2}}$.
>
> **Work**
>
> $v_{\text{avg}} = \frac{2(280)}{\pi} = 178.25\text{ V}$; $v_{\text{rms}} = \frac{ 280 }{\sqrt{2}} = 197.99\text{ V}$
>
> **Answer:** $v_avg = 178.25$ V; $v_rms = 197.99$ V

> [!question]- Part 2. Find the average value $f_{\text{avg}}$ of $f(x) = 1x^2$ on $[1, 4]$ and the MVT point $c \in (1, 4)$.
> **Hint**
>
> $f_{\text{avg}} = \frac{1}{b-a}\int_a^b kx^2\,dx = \frac{k(a^2+ab+b^2)}{3}$, then solve $kc^2 = f_{\text{avg}}$.
>
> **Work**
>
> $f_{\text{avg}} = \frac{ 1(4^3 - 1^3)}{3(4 - 1)} = 7.000$; $c = \sqrt{ 7.000/1 } = 2.646$
>
> **Answer:** $f_avg = 7.000$; $c = 2.646$

### FI1P6

Evaluate two definite integrals by $u$-substitution with limit changes: (1) $I_1 = \int_0^{ 2 } x^2\sqrt{ 4 + x^3}\,dx$, and (2) $I_2 = \int_0^{ 1 } \frac{x}{x^2 + 1 }\,dx$.

> [!question]- Part 1. Find the value of $I_1$.
> **Hint**
>
> Let $u = c + x^3$ ($du = 3x^2\,dx$); limits become $u = c$ to $u = c + b^3$.
>
> **Work**
>
> $I_1 = \frac{1}{3}\int_{ 4 }^{ 12 } u^{1/2}\,du = \frac{2}{9}\left(12^{3/2} - 4^{3/2}\right) = 7.4598$
>
> **Answer:** $I_1 = 7.4598$

> [!question]- Part 2. Find the value of $I_2$.
> **Hint**
>
> Let $u = x^2 + p$ ($du = 2x\,dx$); limits become $u = p$ to $u = d^2 + p$.
>
> **Work**
>
> $I_2 = \frac{1}{2}\int_{ 1 }^{ 2 } \frac{du}{u} = \frac{1}{2}\ln\left(\frac{ 2 }{ 1 }\right) = 0.3466$
>
> **Answer:** $I_2 = 0.3466$

### FI1P7

Evaluate three definite integrals by $u$-substitution and algebraic rewriting: (1) $I_1 = \int_0^{\pi/2} 5\sin^{ 3 }x\cos x\,dx$, (2) $I_2 = \int_0^{ 1.6 } \frac{e^x - 1}{e^x + 1}\,dx$, and (3) $I_3 = \int_0^{ 3 } \frac{dx}{ 5x + 2 }$.

> [!question]- Part 1. Find $I_1$.
> **Hint**
>
> Let $u = \sin x$ ($du = \cos x\,dx$), with limits $u = 0$ to $u = 1$.
>
> **Work**
>
> $I_1 = 5\int_0^1 u^{ 3 }\,du = \frac{ 5 }{ 3 + 1} = 1.2500$
>
> **Answer:** $I_1 = 1.2500$

> [!question]- Part 2. Find $I_2$.
> **Hint**
>
> Rewrite $\frac{e^x - 1}{e^x + 1} = \frac{2e^x}{e^x + 1} - 1$, then integrate to $[2\ln(e^x + 1) - x]_0^b$.
>
> **Work**
>
> $I_2 = 2\ln\left(\frac{e^{ 1.6 } + 1}{2}\right) - 1.6 = 0.5815$
>
> **Answer:** $I_2 = 0.5815$

> [!question]- Part 3. Find $I_3$.
> **Hint**
>
> Let $u = mx + q$ ($du = m\,dx$); limits become $u = q$ to $u = md + q$.
>
> **Work**
>
> $I_3 = \frac{1}{ 5 }\ln\left(\frac{ 17 }{ 2 }\right) = 0.4280$
>
> **Answer:** $I_3 = 0.4280$

### FI1P8

(1) Evaluate $I = \int_{-3 }^{ 3 } \left(3x^3\cos x + 3x^2 - 8\right)dx$ using symmetry. (2) Let $g(x) = \int_x^{x^2} \sqrt{t^3 + 4 }\,dt$.

> [!question]- Part 1. Find the value of the symmetric integral $I$.
> **Hint**
>
> $px^3\cos x$ is odd on $[-a, a]$ so its integral is $0$; double the even part $cx^2 - d$ over $[0, a]$.
>
> **Work**
>
> $I = 0 + 2\int_0^{ 3 } (3x^2 - 8)\,dx = 2\left(\frac{ 3(3)^3}{3} - 8(3)\right) = 6.000$
>
> **Answer:** $I = 6.000$

> [!question]- Part 2. Using FTC Part 1, compute $g'(1.0)$.
> **Hint**
>
> $g'(x) = f(x^2)(2x) - f(x)(1) = 2x\sqrt{x^6 + k} - \sqrt{x^3 + k}$.
>
> **Work**
>
> $g'(1.0) = 2(1.0)\sqrt{(1.0)^6 + 4 } - \sqrt{(1.0)^3 + 4 } = 2.2361$
>
> **Answer:** $g'(x_0) = 2.2361$


## Terms

> [!question]- FI1T1. Antiderivative (primitive function)
> A function $F$ whose derivative satisfies $F'(x) = f(x)$ for every $x$ in an interval $I$.

> [!question]- FI1T2. Indefinite integral and constant of integration $C$
> The family $\int f(x)\,dx = F(x) + C$ of all antiderivatives of $f$ on an interval; changing $C$ shifts the curve vertically without altering its slope at any $x$.

> [!question]- FI1T3. Initial-value problem (IVP) in integration
> An integration problem that supplies a known condition $y(x_0) = y_0$ to fix the constant of integration $C$ uniquely and select one curve from the family.

> [!question]- FI1T4. Partition and mesh (norm) $\|P\|$
> A partition divides $[a, b]$ at points $a = x_0 < x_1 < \cdots < x_n = b$ with widths $\Delta x_i = x_i - x_{i-1}$; the mesh $\|P\| = \max_i \Delta x_i$ is the largest subinterval width.

> [!question]- FI1T5. Riemann sum ($L_n$, $R_n$, $M_n$)
> The finite approximation $\sum_{i=1}^n f(x_i^*)\,\Delta x_i$ using one sample point $x_i^*$ per subinterval; $L_n$, $R_n$, and $M_n$ sample at left endpoints, right endpoints, and midpoints.

> [!question]- FI1T6. Lower and upper Darboux sums ($L(P, f)$ and $U(P, f)$)
> For a bounded function $f$, $L(P, f) = \sum m_i\Delta x_i$ uses each subinterval infimum and $U(P, f) = \sum M_i\Delta x_i$ uses each supremum, bracketing every Riemann sum: $L(P, f) \le S(P, f) \le U(P, f)$.

> [!question]- FI1T7. Definite integral (Riemann integral) and dummy variable
> The limit $\int_a^b f(x)\,dx = \lim_{\|P\|\to 0}\sum_{i=1}^n f(x_i^*)\,\Delta x_i$ from lower limit $a$ to upper limit $b$; the integration variable $x$ is a dummy variable because renaming it to $t$ gives the same number.

> [!question]- FI1T8. Signed area vs. total geometric area
> Signed area $\int_a^b f(x)\,dx$ counts regions below the $x$-axis as negative, whereas total geometric area $\int_a^b |f(x)|\,dx$ sums the positive magnitudes of all regions.

> [!question]- FI1T9. Average (mean) value $f_{\text{avg}}$ and root-mean-square (RMS) value $f_{\text{rms}}$
> $f_{\text{avg}}$ is the constant height giving the same signed area as $f$ on $[a, b]$, while $f_{\text{rms}}$ is the square root of the mean of $[f(x)]^2$ on $[a, b]$; both carry the same units as $f(x)$.

> [!question]- FI1T10. Even function and odd function
> An even function satisfies $f(-x) = f(x)$ (symmetric about the $y$-axis), while an odd function satisfies $f(-x) = -f(x)$ (symmetric about the origin).


## Theory check

> [!question]- FI1C1. Why must $\int \frac{du}{u} = \ln|u| + C$ keep absolute-value bars, and when may they be omitted?
> For $u < 0$, $\ln u$ is undefined as a real number, whereas $\frac{d}{du}\ln(-u) = \frac{1}{u}$ holds on $(-\infty, 0)$. The bars may be omitted only when the argument is strictly positive everywhere on the domain (such as $u^2 + a^2$, $e^x + 1$, or $\cosh u$).

> [!question]- FI1C2. Can you integrate a product or quotient by integrating each factor separately, and how do you handle a single-term denominator?
> No: there is no general product or quotient rule for integrals. Divide each numerator term by a single-term denominator first to rewrite the integrand as a sum of powers $x^n$ (never split a multi-term denominator).

> [!question]- FI1C3. For a continuous, strictly increasing, concave-up function on $[a, b]$, how do $L_n$, $M_n$, $\int_a^b f(x)\,dx$, and $R_n$ rank in size?
> $$L_n < M_n < \int_a^b f(x)\,dx < R_n$$ Increasing makes left endpoints minima and right endpoints maxima; concave up puts each midpoint tangent line below the curve so $M_n$ underestimates the exact integral.

> [!question]- FI1C4. What makes a function Riemann integrable on $[a, b]$, and why is $\int_{-1}^1 x^{-2}\,dx = [-1/x]_{-1}^1 = -2$ wrong?
> Every continuous function, or bounded function with finitely many jump discontinuities on $[a, b]$, is Riemann integrable. FTC Part 2 fails on $\int_{-1}^1 x^{-2}\,dx$ because $x^{-2}$ has an infinite discontinuity at $x = 0 \in [-1, 1]$ (the positive integrand diverges to $+\infty$).

> [!question]- FI1C5. Why is $\int \tan^2 x\,dx \neq \frac{1}{3}\tan^3 x + C$, and what identity resolves it?
> Using the power rule on $u = \tan x$ requires the differential $du = \sec^2 x\,dx$, which is missing. Rewrite $\tan^2 x = \sec^2 x - 1$ first to get $\tan x - x + C$.

> [!question]- FI1C6. In FTC Part 1, why does $\frac{d}{dx}\int_x^{x^2} f(t)\,dt$ equal $2x f(x^2) - f(x)$ instead of $f(x^2) - f(x)$?
> The Chain Rule multiplies $f(v(x))$ by $v'(x) = 2x$ for the upper limit and subtracts $f(u(x))u'(x) = f(x)(1)$ for the variable lower limit.

> [!question]- FI1C7. In the Net Change Theorem for kinematics, what is the difference between $\int_{t_1}^{t_2} v(t)\,dt$ and $\int_{t_1}^{t_2} |v(t)|\,dt$?
> $\int_{t_1}^{t_2} v(t)\,dt = s(t_2) - s(t_1)$ gives net displacement (signed change in position), whereas $\int_{t_1}^{t_2} |v(t)|\,dt$ gives total distance traveled by splitting at velocity zeros.

> [!question]- FI1C8. What check is required before declaring $\int_{-a}^a f(x)\,dx = 0$ for an odd integrand, and why change limits directly in definite $u$-substitution?
> Verify that $f$ is continuous on $[-a, a]$ (an odd function with interior asymptotes like $x^5\sec^2 x$ on $[-3, 3]$ cannot use the shortcut). Changing limits to $g(a)$ and $g(b)$ prevents mixing $x$-limits with $u$ and avoids inverting non-one-to-one substitutions.
