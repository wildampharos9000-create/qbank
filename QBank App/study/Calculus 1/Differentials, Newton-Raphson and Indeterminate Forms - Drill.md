---
type: drill-set
generated: drill_to_md
drill: calc1-differentials-newton-raphson-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differentials, Newton-Raphson and Indeterminate Forms"
companion: "[[Differentials, Newton-Raphson and Indeterminate Forms - Reviewer]]"
tags:
  - drill
---
# Differentials, Newton-Raphson and Indeterminate Forms - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Differentials, Newton-Raphson and Indeterminate Forms - Reviewer]].

## Formulas from memory

> [!question]- DN1F1. Differential of the dependent variable $y = f(x)$
> $$dy = f'(x)\,dx = \left(\frac{dy}{dx}\right)dx$$ where $dx = \Delta x$ is the increment of the independent variable.

> [!question]- DN1F2. Linearization (tangent-line approximation) $L(x)$ of $f$ at anchor $x = a$
> $$L(x) = f(a) + f'(a)(x - a)$$ giving $f(x) \approx L(x)$ for $x$ near $a$.

> [!question]- DN1F3. Standard small-$x$ linearizations near $a = 0$ for $\sin x$, $\tan x$, $e^x$, $\ln(1+x)$, and $(1+x)^k$
> For $|x| \ll 1$ ($x$ in radians): $\sin x \approx x$, $\tan x \approx x$, $e^x \approx 1 + x$, $\ln(1 + x) \approx x$, and $(1 + x)^k \approx 1 + kx$.

> [!question]- DN1F4. Approximate absolute, relative, and percentage error of $Q = f(x)$
> Absolute error: $dQ = f'(x)\,dx$; relative error: $\dfrac{dQ}{Q}$; percentage error: $\dfrac{dQ}{Q} \times 100\%$.

> [!question]- DN1F5. Worst-case (maximum) relative error for a power-law product $Q = c\,x^m y^n z^{-p}$
> $$\left|\frac{dQ}{Q}\right|_{\max} = |m|\left|\frac{dx}{x}\right| + |n|\left|\frac{dy}{y}\right| + |p|\left|\frac{dz}{z}\right|$$

> [!question]- DN1F6. Maximum volume error $|dV|_{\max}$ for a rectangular box $V = xyz$ with independent tolerances $|\Delta x|, |\Delta y|, |\Delta z|$
> $$|dV|_{\max} = yz|\Delta x| + xz|\Delta y| + xy|\Delta z|$$

> [!question]- DN1F7. Mensuration volume and surface-area relative error shortcuts for a sphere
> $$\frac{dV}{V} = 3\frac{dr}{r} = 3\frac{dD}{D}, \qquad \frac{dS}{S} = 2\frac{dr}{r} = 2\frac{dD}{D}$$ with $dV = 4\pi r^2\,dr$.

> [!question]- DN1F8. Newton-Raphson iteration formula for solving $f(x) = 0$
> $$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} \qquad \bigl(f'(x_n) \neq 0\bigr)$$

> [!question]- DN1F9. L'Hopital's rule for $0/0$ or $\infty/\infty$ limits
> $$\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)}$$ valid only when the quotient is $0/0$ or $\infty/\infty$ and the right-hand limit exists (or is $\pm\infty$).

> [!question]- DN1F10. Growth hierarchy as $x \to +\infty$ for $(\ln x)^p$, $x^q$, and $a^x$ ($p, q > 0$, $a > 1$)
> $$(\ln x)^p \ll x^q \ll a^x$$ Logarithms grow slower than any positive power, and any power grows slower than any exponential with base $a > 1$.

> [!question]- DN1F11. Logarithmic transformation for indeterminate powers $0^0$, $1^\infty$, and $\infty^0$
> Set $y = [f(x)]^{g(x)}$, find $L = \lim_{x \to a} g(x)\ln f(x)$, then exponentiate back: $$\lim_{x \to a} [f(x)]^{g(x)} = e^L$$

> [!question]- DN1F12. Fast board formula for a $1^\infty$ indeterminate power ($f(x) \to 1$, $g(x) \to \pm\infty$)
> $$\lim_{x \to a} [f(x)]^{g(x)} = \exp\!\left(\lim_{x \to a} g(x)\,[f(x) - 1]\right)$$


## Problems with fresh numbers

### DN1P1

Use linear approximation $L(x) = f(a) + f'(a)(x - a)$ with anchor $a = 16$ to estimate $\sqrt{ 15.8 }$.

> [!question]- Part 1. Find the differential increment $dy$.
> **Hint**
>
> For $f(x) = \sqrt{x}$, $f'(a) = 1/(2\sqrt{a})$ and $dx = x - a$.
>
> **Work**
>
> $dy = \frac{1}{2\sqrt{ 16 }}(-0.2) = \frac{ -0.2 }{2(4)} = -0.0250$
>
> **Answer:** $dy = -0.02500$

> [!question]- Part 2. Find the linear approximation $L(15.8)$.
> **Hint**
>
> $L(x) = \sqrt{a} + dy$
>
> **Work**
>
> $L(15.8) = 4 + (-0.0250) = 3.9750$
>
> **Answer:** $L(x) = 3.9750$

### DN1P2

The radius of a sphere is measured as $6$ in with a possible error of $\pm 0.05$ in.

> [!question]- Part 1. Find the approximate maximum error in the computed volume in $\text{in}^3$.
> **Hint**
>
> $V = \frac{4}{3}\pi r^3 \implies dV = 4\pi r^2\,dr$
>
> **Work**
>
> $dV = 4\pi(6)^2(0.05) = 22.619\text{ in}^3$
>
> **Answer:** $dV = 22.619$ in^3

> [!question]- Part 2. Find the approximate percentage error in the computed volume.
> **Hint**
>
> $\frac{dV}{V} = 3\frac{dr}{r}$, then multiply by $100\%$.
>
> **Work**
>
> $\text{Percentage error} = 3\left(\frac{ 0.05 }{ 6 }\right)(100\%) = 2.50\%$
>
> **Answer:** $Error = 2.500$ %

### DN1P3

A closed rectangular box has measured dimensions $3$ ft, $4$ ft, and $7$ ft, with a possible error of $\pm 2/16$ in on each edge.

> [!question]- Part 1. Approximate the maximum error in the calculated volume in $\text{ft}^3$.
> **Hint**
>
> Convert the tolerance from inches to feet ($\div 12$), then use $|dV|_{\max} = (WH + LH + LW)|dx|$.
>
> **Work**
>
> $|dx| = \frac{ 2 }{16 \times 12} = 0.01042\text{ ft}$; $|dV|_{\max} = ((4)(7) + (3)(7) + (3)(4))(0.01042) = 0.6354\text{ ft}^3$
>
> **Answer:** $|dV|_max = 0.6354$ ft^3

### DN1P4

A cubical tank is intended to hold $125$ $\text{m}^3$. The error in the computed volume must not exceed $0.13$ $\text{m}^3$.

> [!question]- Part 1. Find the allowable error in measuring the edge of the cube in meters.
> **Hint**
>
> Find nominal edge $x = V^{1/3}$, then solve $|dV| = 3x^2|dx|$ for $|dx|$.
>
> **Work**
>
> $x = (125)^{1/3} = 5\text{ m}$; $|dx| = \frac{ 0.13 }{3(5)^2} = 0.0017\text{ m}$
>
> **Answer:** $|dx| = 0.001733$ m

### DN1P5

Newton's method is used to find a root of $f(x) = (x - 1)^2 - 9$ starting with the first approximation $x_1 = 6.5$.

> [!question]- Part 1. Find the second approximation $x_2$.
> **Hint**
>
> $f'(x) = 2(x - h)$ and $x_2 = x_1 - f(x_1)/f'(x_1)$.
>
> **Work**
>
> $f(6.5) = 21.2500$, $f'(6.5) = 11.0000$, $x_2 = 6.5 - \frac{ 21.2500 }{ 11.0000 } = 4.5682$
>
> **Answer:** $x_2 = 4.5682$

> [!question]- Part 2. Find the third approximation $x_3$.
> **Hint**
>
> $x_3 = x_2 - f(x_2)/f'(x_2)$
>
> **Work**
>
> $f(4.5682) = 3.7319$, $f'(4.5682) = 7.1364$, $x_3 = 4.5682 - \frac{ 3.7319 }{ 7.1364 } = 4.0452$
>
> **Answer:** $x_3 = 4.0452$

### DN1P6

Evaluate the $0/0$ limit using L'Hopital's rule: $$\lim_{x \to 0} \frac{1 - e^{ 7x }}{ 2x }$$

> [!question]- Part 1. Find the value of the limit.
> **Hint**
>
> Differentiate numerator and denominator separately with respect to $x$, then substitute $x = 0$.
>
> **Work**
>
> $\lim_{x \to 0} \frac{-7e^{ 7x }}{ 2 } = -\frac{ 7 }{ 2 } = -3.5000$
>
> **Answer:** $Limit = -3.5000$

### DN1P7

Evaluate the $1^\infty$ indeterminate power limit: $$\lim_{x \to 0} (1 + \sin(9x))^{\cot(3x)}$$

> [!question]- Part 1. Find the logarithmic limit $L = \lim_{x \to 0} \ln y$.
> **Hint**
>
> Use the $1^\infty$ identity $L = \lim_{x \to 0} g(x)[f(x) - 1] = \lim_{x \to 0} \cot(cx)\sin(ax)$.
>
> **Work**
>
> $L = \lim_{x \to 0} \frac{\cos(3x)\sin(9x)}{\sin(3x)} = \frac{ 9 }{ 3 } = 3.000$
>
> **Answer:** $L = 3.000$

> [!question]- Part 2. Find the final value of the limit $e^L$.
> **Hint**
>
> Exponentiate back: $\lim y = e^L$.
>
> **Work**
>
> $\lim_{x \to 0} y = e^{ 3.000 } = 20.086$
>
> **Answer:** $Limit = 20.086$

### DN1P8

Evaluate the $\infty - \infty$ indeterminate difference: $$\lim_{x \to \infty} \left(\sqrt{ 1x^2 + 5x } - 1x\right)$$

> [!question]- Part 1. Find the value of the limit.
> **Hint**
>
> Multiply and divide by the conjugate $\sqrt{c^2 x^2 + ax} + cx$, then divide top and bottom by $x$.
>
> **Work**
>
> $\lim_{x \to \infty} \frac{ 5x }{\sqrt{ 1x^2 + 5x } + 1x} = \frac{ 5 }{ 1 + 1 } = 2.500$
>
> **Answer:** $Limit = 2.500$


## Terms

> [!question]- DN1T1. Differential $dy$
> The linear vertical change along the tangent line at $x$ over an increment $dx = \Delta x$, defined as $dy = f'(x)\,dx$.

> [!question]- DN1T2. Exact increment $\Delta y$
> The actual vertical change along the curve $y = f(x)$ between $x$ and $x + \Delta x$, given by $\Delta y = f(x + \Delta x) - f(x)$.

> [!question]- DN1T3. Linearization $L(x)$ at $a$
> The tangent-line function $L(x) = f(a) + f'(a)(x - a)$ used to approximate $f(x)$ near $x = a$.

> [!question]- DN1T4. Relative (fractional) error
> The dimensionless ratio $dQ/Q$ comparing the approximate absolute error $dQ$ to the nominal value $Q$.

> [!question]- DN1T5. Worst-case (maximum) error bound $|dQ|_{\max}$
> The sum of the absolute values of every partial-differential contribution, $\sum |\partial Q/\partial x_i|\,|\Delta x_i|$, preventing opposite-sign errors from canceling.

> [!question]- DN1T6. Newton-Raphson method
> An iterative root-finding method that replaces $y = f(x)$ at $x_n$ by its tangent line and takes the tangent's $x$-intercept as $x_{n+1} = x_n - f(x_n)/f'(x_n)$.

> [!question]- DN1T7. Quadratic convergence (in Newton-Raphson)
> Near a simple root where $f'(r) \neq 0$, the number of correct decimal digits roughly doubles on each Newton iteration.

> [!question]- DN1T8. Indeterminate form
> A limit expression whose value cannot be determined from the individual limits of its parts alone; the seven types are $0/0$, $\infty/\infty$, $0 \cdot \infty$, $\infty - \infty$, $0^0$, $\infty^0$, and $1^\infty$.

> [!question]- DN1T9. L'Hopital's rule
> A derivative-based limit rule stating that for $0/0$ or $\infty/\infty$ quotients, $\lim f(x)/g(x) = \lim f'(x)/g'(x)$ whenever the derivative limit exists (or is $\pm\infty$).

> [!question]- DN1T10. Cauchy's Generalized Mean Value Theorem (role in L'Hopital)
> Establishes $\frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c)}{g'(c)}$ for some $c$ between $a$ and $x$, justifying the $0/0$ case of L'Hopital's rule without Taylor series.


## Theory check

> [!question]- DN1C1. How does concavity determine whether $dy$ overestimates or underestimates $\Delta y$?
> If $f$ is concave up ($f''(a) > 0$), the tangent line lies below the curve so $dy < \Delta y$ (underestimate). If $f$ is concave down ($f''(a) < 0$), $dy > \Delta y$ (overestimate). For linear functions ($f'' = 0$), $dy = \Delta y$ identically.

> [!question]- DN1C2. Why must $\Delta\theta$ be converted to radians when using linear approximation on $\sin\theta$ or $\cos\theta$?
> Standard derivative formulas ($(\sin x)' = \cos x$, $(\cos x)' = -\sin x$) hold only in radian measure; multiplying $f'(a)$ by $\Delta\theta$ in degrees scales the increment off by a factor of $180/\pi$.

> [!question]- DN1C3. Why does $dV/V = 3\,dD/D$ hold for a sphere regardless of whether you measure radius or diameter?
> Because $r = D/2$, the factor of $1/2$ cancels in the ratio: $dr/r = (dD/2)/(D/2) = dD/D$, and volume scales with the third power of linear size.

> [!question]- DN1C4. What are the four main failure modes of Newton-Raphson iteration?
> (1) Zero derivative $f'(x_n) = 0$ (horizontal tangent never crosses the $x$-axis); (2) poor initial guess jumping to a distant root or outside the domain; (3) periodic oscillation or cycling (e.g. $0 \leftrightarrow 1$ on $x^3 - 2x + 2$); (4) divergence at a vertical tangent or inflection (e.g. $x^{1/3}$ gives $x_{n+1} = -2x_n$).

> [!question]- DN1C5. Under Philippine board indexing, how many Newton-Raphson updates are needed to find the third approximation from a given first approximation $x_1$?
> Two updates: compute $x_2$ from $x_1$, then compute $x_3$ from $x_2$ and stop at $x_3$ (even if $x_3$ has not yet reached the exact root).

> [!question]- DN1C6. Why must you re-check the form before every L'Hopital step, and what happens if you apply it to $\lim_{x \to 0} \frac{\cos x}{6x}$?
> L'Hopital applies only to $0/0$ or $\infty/\infty$. Since $\cos x / (6x)$ has form $1/0$ (determinate DNE), differentiating illegally would give $-\sin x / 6 \to 0$, which is false.

> [!question]- DN1C7. Why does L'Hopital fail on $\lim_{x \to \infty} \frac{x}{\sqrt{x^2 + 1}}$, and how should you evaluate it?
> Differentiating flips the fraction to $\sqrt{x^2 + 1}/x$ and a second step returns $x/\sqrt{x^2 + 1}$ in an endless cycle. Divide top and bottom by $x = \sqrt{x^2}$ (for $x > 0$) to get $1/\sqrt{1 + 1/x^2} \to 1$.

> [!question]- DN1C8. Why are $0^\infty$, $\infty^\infty$, and $\lim_{x \to 0} 4^{1/x}$ NOT indeterminate forms?
> $0^\infty = 0$ and $\infty^\infty = \infty$ are determinate without competing factors. For $4^{1/x}$ as $x \to 0$, the base is constant ($4$) while $4^{1/x} \to +\infty$ from $0^+$ and $0$ from $0^-$, so the two-sided limit does not exist.
