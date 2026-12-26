---
type: drill-set
generated: drill_to_md
drill: calc1-limits-and-continuity
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Limits and Continuity"
companion: "[[Limits and Continuity - Reviewer]]"
tags:
  - drill
---
# Limits and Continuity - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Limits and Continuity - Reviewer]].

## Formulas from memory

> [!question]- LC1F1. Two-sided limit existence theorem in terms of one-sided limits
> $$\lim_{x \to a} f(x) = L \iff \lim_{x \to a^-} f(x) = L \text{ and } \lim_{x \to a^+} f(x) = L$$ Both one-sided limits must exist and equal the same finite real number $L$.

> [!question]- LC1F2. Formal $\varepsilon$-$\delta$ definition of $\lim_{x \to a} f(x) = L$
> For every $\varepsilon > 0$ there exists $\delta > 0$ such that $$0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon.$$

> [!question]- LC1F3. Basic algebraic limit laws when $\lim_{x \to a} f = L$ and $\lim_{x \to a} g = M$ exist
> $$\lim(f \pm g) = L \pm M, \quad \lim(cf) = cL, \quad \lim(fg) = LM, \quad \lim\frac{f}{g} = \frac{L}{M}\;(M \neq 0)$$ Also $\lim f^n = L^n$ and $\lim \sqrt[n]{f} = \sqrt[n]{L}$ ($L > 0$ for even $n$).

> [!question]- LC1F4. Squeeze (sandwich) theorem for limits
> If $g(x) \le f(x) \le h(x)$ for all $x$ near $a$ (except possibly at $a$) and $$\lim_{x \to a} g(x) = \lim_{x \to a} h(x) = L,$$ then $\lim_{x \to a} f(x) = L$.

> [!question]- LC1F5. Special trigonometric limits at $x = 0$ for $\sin x / x$, $\tan x / x$, and $\sin(kx)/(kx)$ ($x$ in radians)
> $$\lim_{x \to 0}\frac{\sin x}{x} = 1, \qquad \lim_{x \to 0}\frac{\tan x}{x} = 1, \qquad \lim_{x \to 0}\frac{\sin(kx)}{kx} = 1$$

> [!question]- LC1F6. Special cosine limits at $x = 0$: $(1 - \cos x)/x$ and $(1 - \cos x)/x^2$
> $$\lim_{x \to 0}\frac{1 - \cos x}{x} = 0, \qquad \lim_{x \to 0}\frac{1 - \cos x}{x^2} = \frac{1}{2}$$

> [!question]- LC1F7. Limit definitions of $e$ and the scaled form $\lim_{x \to \infty}(1 + k/x)^x$
> $$\lim_{x \to \infty}\left(1 + \frac{1}{x}\right)^x = \lim_{x \to 0}(1 + x)^{1/x} = e \approx 2.71828, \qquad \lim_{x \to \infty}\left(1 + \frac{k}{x}\right)^x = e^k$$

> [!question]- LC1F8. Special exponential and logarithmic limits at $x = 0$: $(e^x - 1)/x$, $\ln(1 + x)/x$, and $(a^x - 1)/x$
> $$\lim_{x \to 0}\frac{e^x - 1}{x} = 1, \qquad \lim_{x \to 0}\frac{\ln(1 + x)}{x} = 1, \qquad \lim_{x \to 0}\frac{a^x - 1}{x} = \ln a$$

> [!question]- LC1F9. Degree rule for $\lim_{x \to \pm\infty} \frac{a_m x^m + \cdots}{b_n x^n + \cdots}$ ($a_m, b_n \neq 0$)
> If $m < n$: limit is $0$ (HA $y = 0$). If $m = n$: limit is $a_m/b_n$ (HA $y = a_m/b_n$). If $m = n + 1$: limit is $\pm\infty$ with a slant asymptote by long division. If $m > n + 1$: limit is $\pm\infty$ with no linear asymptote.

> [!question]- LC1F10. Three conditions for a function $f$ to be continuous at $x = a$
> 1. $f(a)$ is defined; 2. $\lim_{x \to a} f(x)$ exists; 3. $\lim_{x \to a} f(x) = f(a)$.

> [!question]- LC1F11. Intermediate Value Theorem (IVT) and its root-existence corollary
> If $f$ is continuous on $[a, b]$ and $N$ lies strictly between $f(a)$ and $f(b)$, there is at least one $c \in (a, b)$ with $f(c) = N$. In particular, if $f(a)$ and $f(b)$ have opposite signs, $f$ has at least one root in $(a, b)$.

> [!question]- LC1F12. Interval width after $k$ halvings of $[a, b]$ in the bisection method
> $$\text{Width after } k \text{ steps} = \frac{b - a}{2^k}$$


## Problems with fresh numbers

### LC1P1

Evaluate the rational limit $$\lim_{x \to 6 } \frac{x^2 - 36 }{x^2 + 6x - 72 }.$$

> [!question]- Part 1. Find the exact numerical value of the limit.
> **Hint**
>
> Direct substitution gives $0/0$. Factor both polynomials and cancel $(x - 6)$.
>
> **Work**
>
> $\frac{(x - 6)(x + 6)}{(x - 6)(x + 12)} = \frac{x + 6 }{x + 12 } \to \frac{ 6 + 6 }{ 6 + 12 } = 0.6667$
>
> **Answer:** $L = 0.6667$

### LC1P2

Evaluate the radical limit $$\lim_{x \to 0} \frac{\sqrt{ 5x + 9 } - 3 }{ 4x}.$$

> [!question]- Part 1. Find the numerical value of the limit.
> **Hint**
>
> Multiply top and bottom by the conjugate $\sqrt{ 5x + 9 } + 3$, cancel $x$, then substitute $x = 0$.
>
> **Work**
>
> $\frac{(5x + 9) - 9 }{ 4x(\sqrt{ 5x + 9 } + 3)} = \frac{ 5 }{ 4(\sqrt{ 5x + 9 } + 3)} \to \frac{ 5 }{2(4)(3)} = 0.2083$
>
> **Answer:** $L = 0.2083$

### LC1P3

Evaluate two exponential limits: (a) $\displaystyle\lim_{x \to 0} \frac{1 - e^{ 2x}}{ 8x}$ and (b) $\displaystyle\lim_{x \to \infty} \left(1 + \frac{ 2.00 }{x}\right)^x$.

> [!question]- Part 1. Find the limit in (a) (watch the sign).
> **Hint**
>
> Rewrite $1 - e^{ 2x} = -(e^{ 2x} - 1)$ and use $\lim_{u \to 0}(e^u - 1)/u = 1$.
>
> **Work**
>
> $\frac{1 - e^{ 2x}}{ 8x} = -\frac{ 2 }{ 8 }\cdot\frac{e^{ 2x} - 1}{ 2x} \to -\frac{ 2 }{ 8 } = -0.2500$
>
> **Answer:** $L_a = -0.2500$

> [!question]- Part 2. Find the numerical limit in (b).
> **Hint**
>
> Use $\lim_{x \to \infty}(1 + c/x)^x = e^c$.
>
> **Work**
>
> $\lim_{x \to \infty}\left(1 + \frac{ 2.00 }{x}\right)^x = e^{ 2.00 } = 7.389$
>
> **Answer:** $L_b = 7.389$

### LC1P4

Evaluate two trigonometric limits with $x$ in radians: (a) $\displaystyle\lim_{x \to 0} 7x \csc(6x)$ and (b) $\displaystyle\lim_{x \to 0} \frac{1 - \cos(3x)}{ 2x^2}$.

> [!question]- Part 1. Find the limit in (a).
> **Hint**
>
> Write $\csc(6x) = 1/\sin(6x)$ and match the argument $6x$.
>
> **Work**
>
> $7x \csc(6x) = \frac{ 7 }{ 6 }\cdot\frac{ 6x}{\sin(6x)} \to \frac{ 7 }{ 6 } = 1.1667$
>
> **Answer:** $L_a = 1.1667$

> [!question]- Part 2. Find the limit in (b).
> **Hint**
>
> Let $u = 3x$ so $x^2 = u^2/3^2$, and use $\lim_{u \to 0}(1 - \cos u)/u^2 = 1/2$.
>
> **Work**
>
> $\frac{1 - \cos(3x)}{ 2x^2} = \frac{ 3^2}{ 2 }\cdot\frac{1 - \cos(3x)}{(3x)^2} \to \frac{ 3^2}{2(2)} = 2.2500$
>
> **Answer:** $L_b = 2.2500$

### LC1P5

Consider the rational function $$y = \frac{ -6x + 2 }{ 6x - 10 }.$$

> [!question]- Part 1. Find the value $y = L$ of the horizontal asymptote.
> **Hint**
>
> Equal degrees: divide numerator and denominator by $x$ and take the ratio of leading coefficients.
>
> **Work**
>
> $\lim_{x \to \pm\infty} \frac{ -6x + 2 }{ 6x - 10 } = \frac{ -6 }{ 6 } = -1.0000$
>
> **Answer:** $y_HA = -1.0000$

> [!question]- Part 2. Find the location $x = x_v$ of the vertical asymptote.
> **Hint**
>
> Set the denominator $6x - 10 = 0$ and verify that the numerator is nonzero there.
>
> **Work**
>
> $6x - 10 = 0 \implies x_v = \frac{ 10 }{ 6 } = 1.6667$ (numerator is nonzero at $x_v$, so it is a vertical asymptote, not a hole).
>
> **Answer:** $x_VA = 1.6667$

### LC1P6

Perform polynomial long division on $$f(x) = \frac{ 6x^2 - 12x + 4 }{x - 5 }$$ to write $f(x) = 6x + k + \dfrac{R}{x - 5 }$ and find its slant asymptote $y = 6x + k$.

> [!question]- Part 1. Find the y-intercept $k$ of the slant asymptote $y = 6x + k$.
> **Hint**
>
> Use synthetic or polynomial division by $(x - 5)$: the constant term of the quotient is $k = (6)(5) - 12$.
>
> **Work**
>
> $k = (6)(5) - 12 = 18$
>
> **Answer:** $k = 18.00$

> [!question]- Part 2. Find the remainder $R$ in $f(x) = 6x + k + \dfrac{R}{x - 5 }$.
> **Hint**
>
> By the Remainder Theorem, $R$ equals the numerator evaluated at $x = 5$.
>
> **Work**
>
> $R = 6(5)^2 - 12(5) + 4 = 94$ (since $R \neq 0$, $x = 5$ is a vertical asymptote).
>
> **Answer:** $R = 94.00$

### LC1P7

Evaluate the $\infty - \infty$ radical limit $$\lim_{x \to \infty} \left(\sqrt{ 16x^2 + 13x + 9 } - 4x\right).$$

> [!question]- Part 1. Find the numerical value of the limit.
> **Hint**
>
> Multiply and divide by the conjugate $\sqrt{ 16x^2 + 13x + 9 } + 4x$, then divide top and bottom by $x$ ($x > 0$).
>
> **Work**
>
> $\frac{ 13x + 9 }{\sqrt{ 16x^2 + 13x + 9 } + 4x} = \frac{ 13 + 9/x}{\sqrt{ 16 + 13/x + 9/x^2} + 4 } \to \frac{ 13 }{2(4)} = 1.6250$
>
> **Answer:** $L = 1.6250$

### LC1P8

Consider the piecewise function $$f(x) = \begin{cases} \dfrac{x^2 - 9 }{x - 3 }, & x < 3 \\ kx - 14, & x \ge 3 \end{cases}$$

> [!question]- Part 1. Find the left-hand limit $\lim_{x \to 3^-} f(x)$.
> **Hint**
>
> Factor $x^2 - 9 = (x - 3)(x + 3)$, cancel $(x - 3)$, and substitute $x = 3$.
>
> **Work**
>
> $\lim_{x \to 3^-} (x + 3) = 2(3) = 6$
>
> **Answer:** $L_left = 6.000$

> [!question]- Part 2. Find the constant $k$ that makes $f(x)$ continuous at $x = 3$.
> **Hint**
>
> Set the right-hand limit and value $f(3) = 3k - 14$ equal to the left-hand limit.
>
> **Work**
>
> $3k - 14 = 6 \implies k = \frac{ 6 + 14 }{ 3 } = 6.6667$
>
> **Answer:** $k = 6.6667$


## Terms

> [!question]- LC1T1. Limit of a function ($\lim_{x \to a} f(x) = L$)
> The single real number $L$ that $f(x)$ approaches as $x$ gets arbitrarily close to $a$ with $x \neq a$; the value $f(a)$ plays no part.

> [!question]- LC1T2. Left-hand limit ($\lim_{x \to a^-} f(x)$) and right-hand limit ($\lim_{x \to a^+} f(x)$)
> The limit approaching $a$ using only $x < a$ (left-hand) or only $x > a$ (right-hand). Both must exist and agree for the two-sided limit to exist.

> [!question]- LC1T3. Indeterminate form (and the seven standard forms)
> A substitution outcome that does not determine the limit until the expression is rewritten: $0/0$, $\infty/\infty$, $0 \cdot \infty$, $\infty - \infty$, $0^0$, $\infty^0$, and $1^\infty$.

> [!question]- LC1T4. Conjugate (in limit evaluation)
> The paired expression formed by flipping the sign between two terms (such as $\sqrt{A} + B$ for $\sqrt{A} - B$) so $(A - B)(A + B) = A^2 - B^2$ clears square roots in $0/0$ or $\infty - \infty$ forms.

> [!question]- LC1T5. Vertical asymptote (versus a hole)
> A vertical line $x = a$ where at least one one-sided limit is $+\infty$ or $-\infty$. For a rational function in lowest terms, uncancelled denominator zeros give vertical asymptotes, whereas a cancelled factor leaves a removable hole.

> [!question]- LC1T6. Horizontal asymptote and slant (oblique) asymptote
> A horizontal asymptote $y = L$ occurs when $\lim_{x \to \pm\infty} f(x) = L$. A slant asymptote $y = mx + b$ occurs for a rational function whose numerator degree is exactly $1$ greater than its denominator degree, found by polynomial long division.

> [!question]- LC1T7. Continuity on a closed interval $[a, b]$
> A function is continuous on $[a, b]$ if it is continuous at every interior point in $(a, b)$, right-continuous at $a$ ($\lim_{x \to a^+} f = f(a)$), and left-continuous at $b$ ($\lim_{x \to b^-} f = f(b)$).

> [!question]- LC1T8. Removable discontinuity
> A discontinuity at $x = a$ where the finite two-sided limit $\lim_{x \to a} f(x)$ exists, but $f(a)$ is either undefined or unequal to the limit; it can be repaired by redefining $f(a)$.

> [!question]- LC1T9. Jump discontinuity
> A discontinuity at $x = a$ where both one-sided limits exist as finite numbers, but $\lim_{x \to a^-} f(x) \neq \lim_{x \to a^+} f(x)$ (for example, $|x|/x$ at $x = 0$).

> [!question]- LC1T10. Infinite discontinuity and oscillating discontinuity
> An infinite discontinuity occurs when one or both one-sided limits are $\pm\infty$ (such as $1/x$ at $0$). An oscillating discontinuity occurs when values keep swinging and never settle on either side (such as $\sin(1/x)$ at $0$).


## Theory check

> [!question]- LC1C1. If $\lim_{x \to 4^-} f(x) = 5$ and $\lim_{x \to 4^+} f(x) = 5$ while $f(4) = 7$, what is $\lim_{x \to 4} f(x)$, and is $f$ continuous at $4$?
> The limit is $5$ because both one-sided limits equal $5$ and $f(4)$ does not affect the limit. However, $f$ is not continuous at $4$ because $\lim_{x \to 4} f(x) \neq f(4)$ (removable discontinuity).

> [!question]- LC1C2. Does getting $0/0$ by direct substitution mean the limit does not exist?
> No. $0/0$ is an indeterminate form, not a proof of nonexistence; it means you must simplify (factor, rationalize, or apply special limits) to cancel the zero factor before substituting again.

> [!question]- LC1C3. Why does $\lim_{x \to 0} |x|/x$ not exist while $\lim_{x \to 0} x^2/|x|$ does?
> $|x|/x$ equals $+1$ for $x > 0$ and $-1$ for $x < 0$, so the one-sided limits disagree. In contrast, $x^2/|x| = |x|$ for $x \neq 0$, which approaches $0$ from both sides.

> [!question]- LC1C4. Why does $\lim_{x \to 0} 4^{1/x}$ not exist?
> As $x \to 0^+$, $1/x \to +\infty$ so $4^{1/x} \to +\infty$; as $x \to 0^-$, $1/x \to -\infty$ so $4^{1/x} \to 0$. Because the two sides disagree, the two-sided limit does not exist.

> [!question]- LC1C5. Why can you not apply the product law to $\lim_{x \to 0} x\sin(1/x)$, and how do you evaluate it?
> The product law requires both factor limits to exist, and $\lim_{x \to 0} \sin(1/x)$ does not exist due to oscillation. Use the squeeze theorem with $-|x| \le x\sin(1/x) \le |x|$ to force the limit to $0$.

> [!question]- LC1C6. Contrast $\lim_{x \to \infty} \cos(1/x)$ with $\lim_{x \to 0} \cos(1/x)$.
> As $x \to \infty$, $1/x \to 0$, and since cosine is continuous at $0$, $\lim_{x \to \infty} \cos(1/x) = \cos 0 = 1$. As $x \to 0$, $1/x \to \pm\infty$, so $\cos(1/x)$ oscillates endlessly between $-1$ and $1$ and has no limit.

> [!question]- LC1C7. Why must you write $\sqrt{x^2} = |x|$ rather than $x$ when evaluating a radical limit as $x \to -\infty$?
> For $x < 0$, $\sqrt{x^2}$ is positive, so $\sqrt{x^2} = |x| = -x$. Dropping the minus sign when factoring $x$ out of a square root flips the sign of the limit at $-\infty$.

> [!question]- LC1C8. What does the Intermediate Value Theorem guarantee about roots, and what does it NOT guarantee?
> Given continuity on the closed interval $[a, b]$ and opposite signs of $f(a)$ and $f(b)$, the IVT guarantees that at least one root exists in $(a, b)$. It does not tell you how many roots exist or their exact location.
