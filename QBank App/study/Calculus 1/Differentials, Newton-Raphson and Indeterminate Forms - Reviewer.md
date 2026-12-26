---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-differentials-newton-raphson-and
board-subject: MESL
tags:
  - calculus-1
  - reviewer
  - differentials
  - newton-raphson
  - indeterminate-forms
  - lhopital-rule
---

# Differentials, Newton-Raphson and Indeterminate Forms - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish exact change $\Delta y$ from the linear differential $dy = f'(x),dx$, and tell when $dy$ underestimates or overestimates a curve.
> - Estimate radicals and trigonometric values with linearization $L(x) = f(a) + f'(a)(x - a)$, converting angle increments to radians.
> - Compute absolute, relative, percentage, and worst-case maximum errors for mensuration formulas (sphere, cube, rectangular box).
> - Run step-counted Newton-Raphson iterations using $x_1$ as the first approximation, and recognize zero-slope, cycling, and divergence failures.
> - Evaluate $\frac{0}{0}$ and $\frac{\infty}{\infty}$ limits with L'Hôpital's rule, and stop as soon as direct substitution becomes determinate.
> - Transform $0 \cdot \infty$, $\infty - \infty$, and $0^0$, $1^\infty$, $\infty^0$ into quotients before applying L'Hôpital, and remember to exponentiate back ($e^L$).

Full treatment, derivations, and every worked step: [[Differentials, Newton-Raphson and Indeterminate Forms]].

## 1. Terms

- **Differential ($dx$, $dy$):** For $y = f(x)$, $dx = \Delta x$ is the increment in $x$, and $dy = f'(x),dx$ is the vertical rise along the tangent line over that run.
- **Exact increment ($\Delta y$):** The true vertical change along the curve, $\Delta y = f(x + \Delta x) - f(x)$. It equals $dy$ for all $\Delta x$ only when $f$ is linear.
- **Linearization ($L(x)$):** The tangent line $L(x) = f(a) + f'(a)(x - a)$ used to approximate $f(x)$ near an anchor $a$. Where $f''(a) > 0$ (concave up), $L(x)$ underestimates $f$; where $f''(a) < 0$ (concave down), $L(x)$ overestimates $f$.
- **Absolute, relative, and percentage error:** For $Q = f(x)$, $dQ$ is the absolute error (same units as $Q$), $dQ/Q$ is the dimensionless relative error, and $(dQ/Q) \times 100\%$ is the percentage error.
- **Maximum (worst-case) error bound:** The sum of absolute magnitudes of every partial differential term, $|dQ|_{\max} = \sum |\partial Q / \partial x_i||\Delta x_i|$, preventing unknown error signs from canceling.
- **Newton-Raphson method:** An iterative root-finder for $f(x) = 0$ that projects the tangent line at $(x_n, f(x_n))$ to the $x$-axis to produce $x_{n+1}$. Near a simple root ($f'(r) \neq 0$), correct decimal digits roughly double each step.
- **Indeterminate form:** A limit substitution whose result does not fix the limit value. The seven indeterminate forms are $0/0$, $\infty/\infty$, $0\cdot\infty$, $\infty - \infty$, $0^0$, $\infty^0$, and $1^\infty$.
- **Determinate form:** A limit substitution whose value follows directly without differentiation, such as $0^\infty = 0$, $\infty^\infty = \infty$, $\infty + \infty = \infty$, or $c/0^\pm = \pm\infty$ ($c \neq 0$).
- **L'Hôpital's rule:** For differentiable $f$ and $g$ giving $0/0$ or $\infty/\infty$ (with $g'(x) \neq 0$ near $a$), the limit of $f/g$ equals the limit of $f'/g'$ if the latter exists. For $0/0$, Cauchy's Mean Value Theorem justifies it by setting $f(x)/g(x) = f'(c)/g'(c)$ for some $c$ between $a$ and $x$.

![[c1-5-01.png|420]]
*Exact change $\Delta y$ along the curve versus differential $dy$ along the tangent line, and failure of $df(2)$ over a large step $\Delta x = 1$. Reading pack Figure c1-5-01.*

## 2. Formulas

### Differentials and linearization

$$dx = \Delta x, \qquad dy = f'(x),dx$$ $$L(x) = f(a) + f'(a)(x - a) \approx f(x)$$

Small-angle and standard linearizations near $a = 0$ ($x$ in radians, $1^\circ = \pi/180 \approx 0.017453\text{ rad}$):

- $\sin x \approx x$, $\cos x \approx 1$, $\tan x \approx x$
- $e^x \approx 1 + x$, $\ln(1 + x) \approx x$, $(1 + x)^k \approx 1 + kx$

### Error propagation and mensuration bounds

Single variable $Q = f(x)$: absolute error $dQ = f'(x),dx$, relative error $\dfrac{dQ}{Q}$, percentage error $\dfrac{dQ}{Q} \times 100\%$.

Multi-variable maximum error bound: $$|dQ|_{\max} = \sum_{i=1}^{k} \left|\frac{\partial Q}{\partial x_i}\right| |\Delta x_i|$$

Power-law product $Q = c,x^m y^n z^{-p}$ (take absolute values of every term for worst-case bound): $$\frac{dQ}{Q} = m\frac{dx}{x} + n\frac{dy}{y} - p\frac{dz}{z}$$

Mensuration shortcuts:

- Sphere ($V = \frac{4}{3}\pi r^3 = \frac{1}{6}\pi D^3$): $dV = 4\pi r^2,dr$, $\dfrac{dV}{V} = 3\dfrac{dr}{r} = 3\dfrac{dD}{D}$, $\dfrac{dS}{S} = 2\dfrac{dr}{r}$.
- Cube ($V = x^3$): $dV = 3x^2,dx$, $\dfrac{dV}{V} = 3\dfrac{dx}{x}$.
- Box ($V = xyz$): $|dV|_{\max} = yz|\Delta x| + xz|\Delta y| + xy|\Delta z|$.

![[c1-5-02.png|420]]
*First-order volume slab error and sphere power-law magnification ($3\times$ the relative radius error). Reading pack Figure c1-5-02.*

### Newton-Raphson iteration

Philippine board convention (Capote & Mandawe p. 176) labels the initial guess $x_1$ (two updates reach the third approximation $x_3$): $$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} \qquad \bigl(f'(x_n) \neq 0\bigr)$$

![[c1-5-03.png|420]]
*Newton-Raphson tangent steps on $x^3 - 2x - 5 = 0$, alongside cycling ($0 \leftrightarrow 1$) and horizontal-tangent failure on $x^3 - 2x + 2$. Reading pack Figure c1-5-03.*

### L'Hôpital's rule and indeterminate forms

Valid **only** for $\dfrac{0}{0}$ or $\dfrac{\infty}{\infty}$: $$\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)}$$

Growth hierarchy as $x \to +\infty$ ($p > 0$, $q > 0$, $a > 1$): $$(\ln x)^p \ll x^q \ll a^x$$

Transformation rules for the remaining five indeterminate forms:

| Form | Rewrite | Target |
| :---- | :---- | :---- |
| $0 \cdot \infty$ | $f/(1/g)$ or $g/(1/f)$ | $0/0$ or $\infty/\infty$ |
| $\infty - \infty$ | Common denominator, conjugate, or dominant factor | $0/0$ or $\infty/\infty$ |
| $0^0,\ 1^\infty,\ \infty^0$ | $L = \lim g(x)\ln f(x)$, then return $e^L$ | $0\cdot\infty \to 0/0$ or $\infty/\infty$ |

Fast identity valid **only** for $1^\infty$ ($f \to 1$, $g \to \pm\infty$): $$\lim_{x \to a} [f(x)]^{g(x)} = \exp!\Bigl(\lim_{x \to a} g(x)[f(x) - 1]\Bigr)$$

![[c1-5-04.png|420]]
*Cauchy Mean Value Theorem geometry for the $0/0$ form, equating chord slope $f(x)/g(x)$ to tangent slope $f'(c)/g'(c)$. Reading pack Figure c1-5-04.*

![[c1-5-05.png|420]]
*Decision flow routing direct substitution through determinate exits, L'Hôpital's rule, algebraic rewrites, and logarithmic transforms. Reading pack Figure c1-5-05.*

## 3. Worked answers

**1. Linear approximation of $\cos 59^\circ$**

- Anchor $a = 60^\circ = \pi/3\text{ rad}$, $dx = -1^\circ \times \frac{\pi}{180^\circ} = -\frac{\pi}{180}\text{ rad} \approx -0.017453\text{ rad}$
- $f(x) = \cos x \implies f(\pi/3) = 0.5$, $f'(x) = -\sin x \implies f'(\pi/3) = -\frac{\sqrt{3}}{2} \approx -0.866025$
- $L = 0.5 + \left(-\frac{\sqrt{3}}{2}\right)\left(-\frac{\pi}{180}\right) = 0.5 + 0.015115 = \boxed{0.5151}$

**2. Sphere volume error ($r = 5\text{ in}$, $dr = \pm 0.02\text{ in}$, DAY 11 Lecture #26)**

- $V = \frac{4}{3}\pi r^3 \implies dV = 4\pi r^2,dr = 4\pi(5\text{ in})^2(\pm 0.02\text{ in}) = \boxed{\pm 2\pi\text{ in}^3 \approx \pm 6.283\text{ in}^3}$
- $\dfrac{dV}{V} \times 100\% = 3\left(\dfrac{\pm 0.02\text{ in}}{5\text{ in}}\right) \times 100\% = \boxed{\pm 1.2\%}$

**3. Box maximum volume error ($3\text{ ft} \times 4\text{ ft} \times 5\text{ ft}$, tolerance $\pm \frac{1}{16}\text{ in}$, DAY 11 Lecture #27)**

- $|dx| = |dy| = |dz| = \frac{1}{16}\text{ in} \times \frac{1\text{ ft}}{12\text{ in}} = \frac{1}{192}\text{ ft}$
- $|dV|_{\max} = (yz + xz + xy)|dx| = \bigl((4)(5) + (3)(5) + (3)(4)\bigr)\text{ ft}^2 \left(\frac{1}{192}\text{ ft}\right) = \frac{47}{192}\text{ ft}^3 = \boxed{\pm 0.2448\text{ ft}^3}$

**4. Newton-Raphson third approximation ($f(x) = (x - 2)^2 - 1$, $x_1 = 9.33$, DAY 10 Lecture #28)**

- $f'(x) = 2(x - 2)$
- $f(9.33) = 52.7289$, $f'(9.33) = 14.66 \implies x_2 = 9.33 - \frac{52.7289}{14.66} = 5.733213$
- $f(5.733213) = 12.936879$, $f'(5.733213) = 7.466426 \implies x_3 = 5.733213 - \frac{12.936879}{7.466426} = \boxed{4.0005 \approx 4}$

**5. L'Hôpital $0/0$ ($\lim_{x\to 0}\dfrac{1 - e^{3x}}{4x}$, DAY 10 Lecture #15)**

- Direct substitution gives $0/0$
- $\lim_{x \to 0}\dfrac{-3e^{3x}}{4} = \dfrac{-3(1)}{4} = \boxed{-\dfrac{3}{4}}$

**6. Indeterminate product ($\lim_{x\to\pi/2}(\pi - 2x)\tan x$, DAY 10 Lecture #17)**

- Form is $0 \cdot \infty$; rewrite as $\lim_{x\to\pi/2}\dfrac{\pi - 2x}{\cot x}$ ($0/0$)
- $\lim_{x\to\pi/2}\dfrac{-2}{-\csc^2 x} = \dfrac{-2}{-(1)^2} = \boxed{2}$

**7. Indeterminate difference ($\lim_{x\to\infty}(\sqrt{x^2 + 4x} - x)$)**

- Form is $\infty - \infty$; multiply by conjugate $\dfrac{\sqrt{x^2 + 4x} + x}{\sqrt{x^2 + 4x} + x}$
- $\lim_{x\to\infty}\dfrac{4x}{\sqrt{x^2 + 4x} + x} = \lim_{x\to\infty}\dfrac{4}{\sqrt{1 + 4/x} + 1} = \dfrac{4}{1 + 1} = \boxed{2}$

**8. Indeterminate powers ($\lim_{x\to 0}(1 + \sin 4x)^{\cot x}$ and $\lim_{n\to 0^+}(1 + 1/n)^n$)**

- $(1 + \sin 4x)^{\cot x}$ ($1^\infty$): $L = \lim_{x\to 0}\cot x\sin 4x = \lim_{x\to 0}\cos x\dfrac{4\cos 4x}{\cos x} = 4 \implies \boxed{e^4}$
- $(1 + 1/n)^n$ ($\infty^0$): $L = \lim_{n\to 0^+}\dfrac{\ln(1+1/n)}{1/n} = \lim_{n\to 0^+}\dfrac{1}{1+1/n} = 0 \implies e^0 = \boxed{1}$

## 4. Traps

- **Degrees instead of radians:** Always multiply $\Delta\theta$ by $\pi/180$ in linear approximation and keep calculators in `RAD` mode for trig Newton-Raphson derivatives.
- **Mixed units in box errors:** Convert inch tolerances to feet ($\div 12$) before multiplying by face areas in $\text{ft}^2$.
- **Diameter vs. radius error:** When tolerance is given on diameter ($dD$), divide by $D = 2r$, not by $r$.
- **Relative vs. percentage wording:** A relative error of $0.006$ equals $0.6\%$. Check whether choices list a decimal or a percent.[^1]
- **Large $\Delta x$ in differentials:** Do not use $df$ over a wide step like $\Delta x = 1$ near a vertex; compute exact $f(x_2) - f(x_1)$.
- **Newton-Raphson subscript shift:** Under $x_1$-indexing, "third approximation" means $x_3$ (two formula updates), even when $x_3$ has not yet reached the exact root. Never start at $f'(x_1) = 0$ or a cycle point.
- **Illegal L'Hôpital steps:** Check direct substitution before every differentiation. Stop when the quotient becomes determinate (for example $1/0$ or $\cos 0 = 1$).
- **Quotient Rule confusion:** Differentiate numerator and denominator separately ($f'/g'$), never as $(f/g)'$.
- **Infinite L'Hôpital cycling:** On $\lim_{x\to\infty} x/\sqrt{x^2 + 1}$, divide top and bottom by $x$ instead of differentiating in a loop.
- **Non-indeterminate powers:** $0^\infty = 0$, $\infty^\infty = \infty$, and $4^{1/x}$ as $x \to 0$ (split into $+\infty$ and $0$, so DNE) do not take $\ln y$.
- **Forgetting $e^L$:** In $0^0$, $1^\infty$, and $\infty^0$ limits, exponentiate back after finding $L = \lim g(x)\ln f(x)$; $L = 0$ returns $e^0 = 1$, not $0$.
- **Limit variable in $(1 + 1/n)^n$:** As $n \to \infty$ ($1^\infty$), the limit is $e$; as $n \to 0^+$ ($\infty^0$), the limit is $1$.
- **Two-sided $c/u$ as $u \to 0$:** Capote & Mandawe (p. 177) prints $\lim_{u\to 0} c/u = \infty$, which reflects magnitude only; the left and right limits have opposite signs, so the two-sided limit does not exist.

[^1]: DAY 11 Take-Home #41 asks for the "percentage error" of a $5 \times 3 \times 2\text{ cm}$ box and prints `0.0032` (the relative error $0.003167$), which corresponds to $0.32\%$.
