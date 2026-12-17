---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differential calculus"
subtopic: ["Derivatives & rules"]
board-subject: MESL
status: unread
sources:
  - "Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 7 (pp. 166-170)"
  - "MESL Differential Calculus 1 Lecture Problems (DAY 10)"
  - "MESL Differential Calculus 1 Take-Home Problems (DAY 10)"
  - "MESL Differential Calculus 2 Take-Home Problems (DAY 11)"
  - "Stewart, Calculus: Early Transcendentals (reference for principal branches and domains)"
tags:
  - Differential-calculus
  - Transcendental-functions
  - Trigonometric-derivatives
  - Exponential-and-logarithmic-derivatives
  - Hyperbolic-derivatives
needs:
  - "[[Differentiation Fundamentals and Techniques]]"
  - "[[Plane and Spherical Trigonometry]]"
---

# Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives

> [!abstract] Overview
> Algebraic functions (polynomials, rational expressions, and radicals) cannot describe periodic motion, radioactive decay, thermal cooling, or hanging cables. Those models require **transcendental functions**: trigonometric, inverse trigonometric, exponential, logarithmic, and hyperbolic families. In [[Differentiation Fundamentals and Techniques]], you met the basic derivative table for these functions alongside the chain, product, quotient, and implicit rules. This pack develops the underlying geometry, identities, domain restrictions, and algebraic simplifications that make transcendental differentiation fast and reliable on the ME board exam.
>
> - **Section 1** derives trigonometric derivatives from compound-angle identities in [[Plane and Spherical Trigonometry]] and explains radian scaling and identity simplification.
> - **Section 2** builds inverse trigonometric derivatives from principal branches, right-triangle geometry, and co-function symmetries.
> - **Section 3** defines the natural base $e$ by its unit slope at the origin, connects $\ln x$ to $e^x$ by inverse reflection, and handles variable-exponent forms $u(x)^{v(x)}$.
> - **Section 4** constructs hyperbolic functions as the even and odd parts of $e^x$, derives their derivatives and logarithmic inverses, and applies them to hanging catenary cables.
> - **Section 5** extends these rules to cyclic higher-order derivatives, mixed implicit curves, and damped mechanical vibration.

## 1. Trigonometric derivatives

Differentiating trigonometric functions is an exercise in pairing the chain rule with identities from [[Plane and Spherical Trigonometry]]. Before memorizing the six formulas, look at where the first two come from, because the derivation explains why **every calculus formula requires angles in radians**.

### Limit origins and radian scaling

Start from the limit definition of the derivative of $f(x) = \sin x$ and apply the sum-of-angles identity $\sin(x + h) = \sin x \cos h + \cos x \sin h$:

$$\frac{d}{dx}(\sin x) = \lim_{h \to 0} \frac{\sin(x + h) - \sin x}{h} = \lim_{h \to 0} \left(\sin x \cdot \frac{\cos h - 1}{h} + \cos x \cdot \frac{\sin h}{h}\right)$$

Because $x$ is fixed as $h \to 0$, both $\sin x$ and $\cos x$ pull outside the limit. From the two fundamental trigonometric limits in [[Limits and Continuity]], $\lim_{h \to 0} \frac{\sin h}{h} = 1$ and $\lim_{h \to 0} \frac{\cos h - 1}{h} = 0$, provided $h$ is measured in radians. Substituting those two values gives $(\sin x)' = \cos x$. Repeating the same expansion with $\cos(x + h) = \cos x \cos h - \sin x \sin h$ yields $(\cos x)' = -\sin x$.

Why does radian measure matter? On a unit circle, an arc of length $h$ subtends an angle of $h$ radians, so for small angles the chord $\sin h$ nearly equals the arc $h$, so the ratio $\frac{\sin h}{h}$ approaches $1$. If $x$ is measured in degrees instead, then $x^\circ = \frac{\pi}{180} x\text{ rad}$. Applying the chain rule to $\sin(x^\circ) = \sin\!\left(\frac{\pi}{180} x\right)$ produces an extra constant factor:

$$\frac{d}{dx}\bigl[\sin(x^\circ)\bigr] = \frac{\pi}{180}\cos(x^\circ) \approx 0.01745\cos(x^\circ)$$

Graphically, plotting $\sin(x^\circ)$ against degrees stretches the horizontal axis by a factor of $\frac{180}{\pi} \approx 57.3$, which flattens every tangent slope by the same factor.

![[c1-trans-01-trig-radian-vs-degree.webp|480]]
*Figure 1. Left: in radians, $y = \sin x$ crosses the origin with exact unit slope and reaches a horizontal peak at $x = \pi/2$, where its derivative $\cos x$ vanishes. Right: plotting $\sin(x^\circ)$ against degrees stretches the horizontal axis by $180/\pi \approx 57.3$, so the tangent slope at the origin drops to $\pi/180 \approx 0.01745$.*

### Quotient-rule generation and co-function sign symmetry

The remaining four trigonometric derivatives follow directly from the quotient rule applied to $\tan u = \frac{\sin u}{\cos u}$, $\cot u = \frac{\cos u}{\sin u}$, $\sec u = (\cos u)^{-1}$, and $\csc u = (\sin u)^{-1}$, combined with the Pythagorean identity $\sin^2 u + \cos^2 u = 1$.

> [!info] Trigonometric derivative rules (angle $u$ in radians)
> For any differentiable function $u = u(x)$:
> $$\frac{d}{dx}(\sin u) = \cos u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\cos u) = -\sin u \, \frac{du}{dx}$$
> $$\frac{d}{dx}(\tan u) = \sec^2 u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\cot u) = -\csc^2 u \, \frac{du}{dx}$$
> $$\frac{d}{dx}(\sec u) = \sec u \tan u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\csc u) = -\csc u \cot u \, \frac{du}{dx}$$

Notice the structural pairing. Every **co-function** ($\cos u$, $\cot u$, $\csc u$) carries a **minus sign** in its derivative. That pattern is not accidental: $\cos u = \sin\!\left(\frac{\pi}{2} - u\right)$, $\cot u = \tan\!\left(\frac{\pi}{2} - u\right)$, and $\csc u = \sec\!\left(\frac{\pi}{2} - u\right)$. Differentiating the inner argument $\frac{\pi}{2} - u$ always multiplies the result by $-1$.

> [!tip] Quick fact
> **Calculator mode check:** Whenever a calculus problem asks for a numerical slope, second derivative, or critical value of a trigonometric function at a bare number like $x = 2$ or $x = 5$, that number is in **radians**. Leaving a calculator in `DEG` mode is the single most common source of wrong numerical answers on ME board calculus items.

### Power-chain differentiation and identity simplification

Board-exam problems rarely ask for $\frac{d}{dx}(\sin x)$ directly. Instead, they stack three layers (outer power, middle trig function, inner polynomial) or disguise a simple answer with a trigonometric identity. When you differentiate $\cos^n(g(x))$, read the expression as $\bigl[\cos(g(x))\bigr]^n$ and peel from the outside in: power rule first, trig derivative second, inner derivative last.

> [!example] Worked Example 1: Layered trigonometric chain rule (DAY 10 Take-Home #11, #43, #59, #68)
> Differentiate each function with respect to $x$:
> (a) $y = 2\cos^2(x^2 + 2)$
> (b) $y = \sec(x^2)$
> (c) $y = \cos^3(5x)$
> (d) $y = \cos(1 - 2x)$
>
> **Solution:**
>
> **(a)** Write $y = 2\bigl[\cos(x^2 + 2)\bigr]^2$ and peel three layers:
> $$\frac{dy}{dx} = 2 \cdot 2\cos(x^2 + 2) \cdot \bigl[-\sin(x^2 + 2)\bigr] \cdot (2x)$$
> $$\frac{dy}{dx} = -8x\sin(x^2 + 2)\cos(x^2 + 2)$$
> Using the double-angle identity $2\sin\theta\cos\theta = \sin 2\theta$, this also simplifies to $-4x\sin(2x^2 + 4)$.
>
> **(b)** Apply $\frac{d}{dx}(\sec u) = \sec u \tan u \, u'$ with $u = x^2$ and $u' = 2x$:
> $$\frac{dy}{dx} = \sec(x^2)\tan(x^2) \cdot (2x) = 2x\sec(x^2)\tan(x^2)$$
>
> **(c)** Write $y = [\cos(5x)]^3$ and apply power, cosine, and linear chain steps:[^th59]
> $$\frac{dy}{dx} = 3\cos^2(5x) \cdot \bigl[-\sin(5x)\bigr] \cdot 5 = -15\cos^2(5x)\sin(5x)$$
>
> **(d)** Apply $\frac{d}{dx}(\cos u) = -\sin u \, u'$ with $u = 1 - 2x$ and $u' = -2$:
> $$\frac{dy}{dx} = -\sin(1 - 2x) \cdot (-2) = 2\sin(1 - 2x)$$
> Since $\sin(-\theta) = -\sin\theta$, the equivalent form $-2\sin(2x - 1)$ is equally valid.
>
> > [!success] Answer
> > (a) $\boxed{-8x\sin(x^2 + 2)\cos(x^2 + 2)}$ (or $-4x\sin(2x^2 + 4)$)
> > (b) $\boxed{2x\sec(x^2)\tan(x^2)}$
> > (c) $\boxed{-15\cos^2(5x)\sin(5x)}$
> > (d) $\boxed{2\sin(1 - 2x)}$

Some board problems present a sum of odd or fractional powers of $\sin u$ whose derivative looks messy until you factor out the lowest power and apply $1 - \sin^2 u = \cos^2 u$.

> [!example] Worked Example 2: Pythagorean factoring after differentiation (DAY 10 Take-Home #53 and #52)
> Differentiate and simplify completely:
> (a) $y = \frac{2}{5}\sin^{5/2} x - \frac{2}{9}\sin^{9/2} x$
> (b) $y = \frac{1}{2}\sin 2x - \frac{1}{2}\sin^3 2x + \frac{3}{10}\sin^5 2x - \frac{1}{14}\sin^7 2x$
>
> **Solution:**
>
> **(a)** Differentiate term by term using the power-chain rule:
> $$\frac{dy}{dx} = \frac{2}{5}\left(\frac{5}{2}\sin^{3/2} x \cos x\right) - \frac{2}{9}\left(\frac{9}{2}\sin^{7/2} x \cos x\right)$$
> $$\frac{dy}{dx} = \sin^{3/2} x \cos x - \sin^{7/2} x \cos x$$
> Factor out $\sin^{3/2} x \cos x$:
> $$\frac{dy}{dx} = \sin^{3/2} x \cos x\,(1 - \sin^2 x) = \sin^{3/2} x \cos x \cdot \cos^2 x = \sin^{3/2} x \cos^3 x$$
>
> **(b)** Differentiate each term carefully, remembering the inner factor $\frac{d}{dx}(2x) = 2$:[^th52]
> $$\frac{dy}{dx} = \frac{1}{2}(2\cos 2x) - \frac{1}{2}(3\sin^2 2x \cdot 2\cos 2x) + \frac{3}{10}(5\sin^4 2x \cdot 2\cos 2x) - \frac{1}{14}(7\sin^6 2x \cdot 2\cos 2x)$$
> $$\frac{dy}{dx} = \cos 2x\,(1 - 3\sin^2 2x + 3\sin^4 2x - \sin^6 2x)$$
> Recognize the binomial cube $(1 - w)^3 = 1 - 3w + 3w^2 - w^3$ with $w = \sin^2 2x$:
> $$\frac{dy}{dx} = \cos 2x\,(1 - \sin^2 2x)^3 = \cos 2x \, (\cos^2 2x)^3 = \cos^7 2x$$
>
> > [!success] Answer
> > (a) $\boxed{\sin^{3/2} x \cos^3 x}$
> > (b) $\boxed{\cos^7 2x}$

> [!example] Worked Example 3: Radian evaluation and zero-slope equations (DAY 10 Lecture #21 and Take-Home #23)
> (a) Find the slope of $y = \sec(3x)$ at $x = 2$ (stated in the lecture set as "at point $(2, 5)$").[^lec21]
> (b) Given $y = 2x + \sin 2x$, find the smallest positive value of $x$ for which $y' = 0$.
>
> **Solution:**
>
> **(a)** Differentiate $y = \sec(3x)$:
> $$y'(x) = 3\sec(3x)\tan(3x)$$
> Evaluate at $x = 2\text{ rad}$ (so $3x = 6\text{ rad}$):
> $$\sec(6) = \frac{1}{\cos(6)} \approx \frac{1}{0.96017} \approx 1.04148, \qquad \tan(6) \approx -0.29101$$
> $$y'(2) = 3(1.04148)(-0.29101) \approx -0.9092 \approx -0.91$$
>
> **(b)** Differentiate $y = 2x + \sin 2x$ and set the derivative to zero:
> $$y' = 2 + 2\cos 2x = 0 \implies \cos 2x = -1$$
> The smallest positive angle with cosine equal to $-1$ is $2x = \pi$:
> $$x = \frac{\pi}{2}$$
>
> > [!success] Answer
> > (a) $\boxed{-0.91}$ (exact: $3\sec 6 \tan 6 \approx -0.9092$)
> > (b) $\boxed{x = \frac{\pi}{2}}$

## 2. Inverse trigonometric derivatives

Trigonometric functions oscillate indefinitely, so they fail the horizontal line test on $(-\infty, \infty)$. To define single-valued inverses that can be differentiated cleanly, we restrict each trigonometric function to a **principal branch** where it is strictly monotonic (always increasing or always decreasing).

### Principal branches and why the derivative has an algebraic form

Suppose $y = \arcsin u$, where $-1 \le u \le 1$ and $-\frac{\pi}{2} \le y \le \frac{\pi}{2}$. Rewriting this as $\sin y = u$ and differentiating both sides implicitly with respect to $x$ gives:

$$\cos y \, \frac{dy}{dx} = \frac{du}{dx} \implies \frac{dy}{dx} = \frac{1}{\cos y} \, \frac{du}{dx}$$

To eliminate $y$, draw a reference right triangle for angle $y$ with opposite side $u$ and hypotenuse $1$; the adjacent side is $\sqrt{1 - u^2}$. Because $y \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ lies in Quadrants I and IV, $\cos y \ge 0$, so we take the **positive** square root $\cos y = +\sqrt{1 - u^2}$. That gives $\frac{d}{dx}(\arcsin u) = \frac{u'}{\sqrt{1 - u^2}}$ for $|u| < 1$. At the endpoints $u = \pm 1$, the denominator vanishes, where the graph of $\arcsin u$ has vertical tangent lines.

The same implicit-plus-triangle method derives $\arctan u$ and $\operatorname{arcsec} u$. For $y = \arctan u$ with $y \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, writing $\tan y = u$ gives $\sec^2 y \, y' = u'$. Since $\sec^2 y = 1 + \tan^2 y = 1 + u^2$, we immediately get $\frac{d}{dx}(\arctan u) = \frac{u'}{1 + u^2}$, valid for all real $u$.

![[c1-trans-02-inv-trig-branches.webp|480]]
*Figure 2. Principal branches of $\arcsin x$, $\arctan x$, and $\operatorname{arcsec} x$. Both arms of $\operatorname{arcsec} x$ ($x \le -1$ and $x \ge 1$) rise from left to right, which forces its derivative $\frac{1}{|x|\sqrt{x^2-1}}$ to remain positive on both branches.*

### The $\operatorname{arcsec} u$ absolute-value trap

Look closely at the third panel of Figure 2. Under the standard modern principal branch of $y = \operatorname{arcsec} u$, the range is $\left[0, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \pi\right]$. Differentiating $\sec y = u$ gives $\sec y \tan y \, y' = u'$.
- When $u > 1$, $y \in (0, \pi/2)$, so $\sec y = u > 0$ and $\tan y = +\sqrt{u^2 - 1} > 0$. Their product is $+u\sqrt{u^2 - 1}$.
- When $u < -1$, $y \in (\pi/2, \pi)$, so $\sec y = u < 0$ and $\tan y = -\sqrt{u^2 - 1} < 0$. Their product is $(-u)\cdot\sqrt{u^2-1} = |u|\sqrt{u^2 - 1}$, which is **still positive**.

Writing $|u|\sqrt{u^2 - 1}$ captures both arms in one formula.[^cm_arcsec] Graphically, both branches of $\operatorname{arcsec} x$ climb upward from left to right, so the slope is positive everywhere on the domain.

### Co-function identities explain the minus signs

You do not need to memorize six separate derivations. Three complementary-angle identities hold across the entire domain of each pair:

$$\arcsin u + \arccos u = \frac{\pi}{2}, \qquad \arctan u + \operatorname{arccot} u = \frac{\pi}{2}, \qquad \operatorname{arcsec} u + \operatorname{arccsc} u = \frac{\pi}{2}$$

Differentiating both sides of any identity yields zero on the right, proving immediately that **every inverse co-function derivative is the exact negative of its partner**: $(\arccos u)' = -(\arcsin u)'$, $(\operatorname{arccot} u)' = -(\arctan u)'$, and $(\operatorname{arccsc} u)' = -(\operatorname{arcsec} u)'$.

> [!info] Inverse trigonometric derivatives (modern principal branches)
> | Function | Principal range | Derivative with respect to $x$ | Open domain of $y'$ |
> | :--- | :--- | :--- | :--- |
> | $\arcsin u$ | $[-\pi/2, \pi/2]$ | $\dfrac{u'}{\sqrt{1 - u^2}}$ | $|u| < 1$ |
> | $\arccos u$ | $[0, \pi]$ | $-\dfrac{u'}{\sqrt{1 - u^2}}$ | $|u| < 1$ |
> | $\arctan u$ | $(-\pi/2, \pi/2)$ | $\dfrac{u'}{1 + u^2}$ | all real $u$ |
> | $\operatorname{arccot} u$ | $(0, \pi)$ | $-\dfrac{u'}{1 + u^2}$ | all real $u$ |
> | $\operatorname{arcsec} u$ | $[0, \pi/2) \cup (\pi/2, \pi]$ | $\dfrac{u'}{|u|\sqrt{u^2 - 1}}$ | $|u| > 1$ |
> | $\operatorname{arccsc} u$ | $[-\pi/2, 0) \cup (0, \pi/2]$ | $-\dfrac{u'}{|u|\sqrt{u^2 - 1}}$ | $|u| > 1$ |

> [!tip] Quick fact
> **Notation caution:** $\sin^{-1} x$ means $\arcsin x$ (the inverse function), never $\frac{1}{\sin x} = \csc x$. In contrast, $\sin^2 x$ means $(\sin x)^2$. On board exams, check whether the exponent $-1$ sits on the function name or outside parentheses: $(\sin x)^{-1} = \csc x$, whereas $\sin^{-1} x = \arcsin x$.

> [!example] Worked Example 4: Inverse trigonometric derivatives and branch signs
> Differentiate and evaluate as requested:
> (a) $y = \arcsin\!\left(\frac{x}{a}\right)$ for a constant $a > 0$
> (b) $y = \arctan\!\left(\frac{3 + x}{1 - 3x}\right)$ for $x \neq \frac{1}{3}$
> (c) $y = \operatorname{arcsec}(e^x)$ at $x = \ln 2$
> (d) $y = \operatorname{arcsec}(x)$ at $x = -2$
>
> **Solution:**
>
> **(a)** Set $u = \frac{x}{a}$, so $u' = \frac{1}{a}$. Because $a > 0$, $\sqrt{a^2} = a$:
> $$\frac{dy}{dx} = \frac{1/a}{\sqrt{1 - (x/a)^2}} = \frac{1/a}{\frac{1}{a}\sqrt{a^2 - x^2}} = \frac{1}{\sqrt{a^2 - x^2}}$$
>
> **(b)** Direct quotient differentiation works, or recognize the tangent sum identity $\tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta}$ with $\tan\alpha = 3$ and $\tan\beta = x$. Locally, $y = \arctan 3 + \arctan x + k\pi$ (where $k$ is constant on each side of $x = 1/3$). Let us confirm by direct differentiation with $u = \frac{3 + x}{1 - 3x}$:
> $$u' = \frac{(1 - 3x)(1) - (3 + x)(-3)}{(1 - 3x)^2} = \frac{1 - 3x + 9 + 3x}{(1 - 3x)^2} = \frac{10}{(1 - 3x)^2}$$
> $$1 + u^2 = 1 + \frac{(3 + x)^2}{(1 - 3x)^2} = \frac{(1 - 6x + 9x^2) + (9 + 6x + x^2)}{(1 - 3x)^2} = \frac{10(1 + x^2)}{(1 - 3x)^2}$$
> $$\frac{dy}{dx} = \frac{u'}{1 + u^2} = \frac{10/(1 - 3x)^2}{10(1 + x^2)/(1 - 3x)^2} = \frac{1}{1 + x^2}$$
>
> **(c)** Set $u = e^x$. Since $e^x > 0$ everywhere, $|e^x| = e^x$ and $u' = e^x$ (valid for $e^x > 1$, i.e., $x > 0$):
> $$\frac{dy}{dx} = \frac{e^x}{e^x\sqrt{e^{2x} - 1}} = \frac{1}{\sqrt{e^{2x} - 1}}$$
> At $x = \ln 2$, we have $e^x = 2$ and $e^{2x} = 4$:
> $$y'(\ln 2) = \frac{1}{\sqrt{4 - 1}} = \frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3} \approx 0.5774$$
>
> **(d)** Use the modern principal-branch formula with $|x|$ at $x = -2$:
> $$y'(-2) = \frac{1}{|-2|\sqrt{(-2)^2 - 1}} = \frac{1}{2\sqrt{3}} \approx 0.2887$$
> Omitting the absolute value would give $-\frac{1}{2\sqrt{3}}$, which contradicts the rising left arm of $\operatorname{arcsec} x$ in Figure 2.
>
> > [!success] Answer
> > (a) $\boxed{\frac{1}{\sqrt{a^2 - x^2}}}$
> > (b) $\boxed{\frac{1}{1 + x^2}}$
> > (c) $\boxed{\frac{\sqrt{3}}{3}}$ (approx. $0.5774$)
> > (d) $\boxed{\frac{1}{2\sqrt{3}}}$ (approx. $0.2887$)

## 3. Exponential and logarithmic derivatives

Exponential functions model every process whose rate of change is proportional to its current amount: radioactive decay, capacitor discharge, Newton's law of cooling, and compound interest. Calculus selects one particular base, $e \approx 2.71828$, because it turns that proportionality constant into $1$.

### Natural base $e$ and exponential rates

Differentiate $f(x) = a^x$ (with $a > 0$) from the limit definition:

$$\frac{d}{dx}(a^x) = \lim_{h \to 0} \frac{a^{x+h} - a^x}{h} = a^x \lim_{h \to 0} \frac{a^h - 1}{h}$$

The factor $a^x$ comes out untouched, multiplied by a constant $L(a) = \lim_{h \to 0} \frac{a^h - 1}{h}$, which is simply the **slope of $y = a^x$ at $(0, 1)$**. For $a = 2$, that initial slope is $\ln 2 \approx 0.693 < 1$; for $a = 3$, it is $\ln 3 \approx 1.099 > 1$. The **natural base $e$** is the unique number between $2$ and $3$ for which $L(e) = 1$. Consequently, $e^x$ is its own derivative: $\frac{d}{dx}(e^x) = e^x$. For any other positive base $a$, rewrite $a^u = e^{u \ln a}$ and apply the chain rule to get $\frac{d}{dx}(a^u) = a^u (\ln a) \, u'$.

![[c1-trans-03-exp-log-duality.webp|480]]
*Figure 3. Left: $y = e^x$ is the unique exponential curve whose tangent at $(0, 1)$ has slope $1$; $2^x$ is shallower ($\ln 2 \approx 0.69$) and $3^x$ is steeper ($\ln 3 \approx 1.10$). Right: reflecting $y = e^x$ across $y = x$ produces $y = \ln x$ and inverts every tangent slope, Slope $e$ at $(1, e)$ maps to slope $1/e$ at $(e, 1)$.*

### Logarithmic derivatives from inverse reflection and base change

Because $y = \ln x$ is the reflection of $y = e^x$ across the line $y = x$, swapping $x$ and $y$ turns every tangent slope $m$ into its reciprocal $1/m$. Differentiating $e^y = x$ implicitly confirms this algebraically:

$$e^y \, \frac{dy}{dx} = 1 \implies \frac{dy}{dx} = \frac{1}{e^y} = \frac{1}{x} \qquad (x > 0)$$

For negative inputs, $\ln|x| = \ln(-x)$ has derivative $\frac{-1}{-x} = \frac{1}{x}$ as well, so $\frac{d}{dx}(\ln|u|) = \frac{u'}{u}$ for all $u \neq 0$. For a logarithm with arbitrary base $a > 0, a \neq 1$, apply the change-of-base identity $\log_a u = \frac{\ln u}{\ln a}$:

$$\frac{d}{dx}(\log_a u) = \frac{1}{\ln a} \cdot \frac{u'}{u} = \frac{\log_a e}{u} \, \frac{du}{dx}$$

When $a = 10$ (common logarithm), the constant $\log_{10} e = \frac{1}{\ln 10} \approx 0.434294$ is called the **common-logarithm modulus $M$** in Capote & Mandawe (Ch. 7, Sec. IV, p. 168), so $\frac{d}{dx}(\log_{10} u) = \frac{M}{u} u'$.

> [!info] Exponential and logarithmic derivative rules
> $$\frac{d}{dx}(e^u) = e^u \, \frac{du}{dx}, \qquad \frac{d}{dx}(a^u) = a^u (\ln a) \, \frac{du}{dx} \quad (a > 0)$$
> $$\frac{d}{dx}(\ln u) = \frac{1}{u} \, \frac{du}{dx}, \qquad \frac{d}{dx}(\log_a u) = \frac{1}{u \ln a} \, \frac{du}{dx} = \frac{\log_a e}{u} \, \frac{du}{dx}$$

### Pre-differentiation log-law expansion

Never differentiate a complicated logarithm directly with the quotient and product rules when you can split it first using $\ln(AB) = \ln A + \ln B$, $\ln(A/B) = \ln A - \ln B$, and $\ln(A^p) = p\ln A$. Expanding first turns nested quotients and radicals into a flat sum of $\frac{u'}{u}$ fractions.

> [!example] Worked Example 5: Logarithmic simplification and product-log forms (DAY 10 Take-Home #10, #93)
> Differentiate each function with respect to $x$:
> (a) $y = \frac{x^2}{2} - \frac{1}{2}\ln(x^2 + 1)$
> (b) $y = x^2 \ln(2x)$
> (c) $y = \ln\!\left(\frac{x^2 \sqrt{x + 1}}{(2x - 1)^3}\right)$ for $x > \frac{1}{2}$
>
> **Solution:**
>
> **(a)** Differentiate term by term and combine over a common denominator:
> $$\frac{dy}{dx} = x - \frac{1}{2} \cdot \frac{2x}{x^2 + 1} = x - \frac{x}{x^2 + 1} = \frac{x(x^2 + 1) - x}{x^2 + 1} = \frac{x^3}{x^2 + 1}$$
>
> **(b)** Apply the product rule; note that $\frac{d}{dx}[\ln(2x)] = \frac{2}{2x} = \frac{1}{x}$ (equivalently $\ln(2x) = \ln 2 + \ln x$):
> $$\frac{dy}{dx} = (2x)\ln(2x) + x^2\left(\frac{1}{x}\right) = 2x\ln(2x) + x = x\bigl(1 + 2\ln(2x)\bigr)$$
>
> **(c)** Expand with log laws **before** differentiating:
> $$y = 2\ln x + \frac{1}{2}\ln(x + 1) - 3\ln(2x - 1)$$
> Now differentiate each simple term:
> $$\frac{dy}{dx} = \frac{2}{x} + \frac{1}{2(x + 1)} - \frac{6}{2x - 1}$$
>
> > [!success] Answer
> > (a) $\boxed{\frac{x^3}{x^2 + 1}}$
> > (b) $\boxed{x\bigl(1 + 2\ln(2x)\bigr)}$
> > (c) $\boxed{\frac{2}{x} + \frac{1}{2(x + 1)} - \frac{6}{2x - 1}}$

### Variable base with variable exponent: $y = u(x)^{v(x)}$

Neither the power rule ($v u^{v-1} u'$, which assumes $v$ is constant) nor the exponential rule ($u^v \ln u \, v'$, which assumes $u$ is constant) works alone when **both** the base $u(x)$ and the exponent $v(x)$ depend on $x$. Take $\ln$ of both sides to bring the exponent down:

$$\ln y = v \ln u \implies \frac{y'}{y} = v \cdot \frac{u'}{u} + (\ln u)\, v'$$

Multiplying both sides by $y = u^v$ yields Capote & Mandawe's two-term **general power-exponential rule** (Ch. 7, Sec. VI, p. 168):

$$\frac{d}{dx}\bigl(u^v\bigr) = v u^{v-1} \, \frac{du}{dx} + u^v (\ln u) \, \frac{dv}{dx}$$

Read this formula structurally: it is literally the **power-rule derivative** (treating $v$ as constant) **plus the exponential-rule derivative** (treating $u$ as constant). On exams, taking $\ln$ on both sides is even safer when the equation is implicit, as in $(xy)^x = e$.

> [!tip] Quick fact
> **Variable-exponent rule in one line:** Treat $u^v$ first as a power function ($v u^{v-1} u'$), then as an exponential function ($u^v \ln u \, v'$), and add the two pieces. For implicit equations like $(xy)^x = e$, take $\ln$ on both sides first so the exponent drops out immediately.

> [!example] Worked Example 6: Variable exponents and implicit log algebra (DAY 10 Take-Home #26, Lecture #6, Take-Home #40)
> Find $\frac{dy}{dx}$ for each relation:
> (a) $y = (2x)^x$ (for $x > 0$)
> (b) $(xy)^x = e$
> (c) $\ln(\ln y) + \ln y = \ln x$ (simplify in terms of $x$ and $y$ only)
>
> **Solution:**
>
> **(a)** Take the natural logarithm of both sides: $\ln y = x \ln(2x)$. Differentiate with respect to $x$:
> $$\frac{y'}{y} = (1)\ln(2x) + x \cdot \frac{2}{2x} = \ln(2x) + 1$$
> Multiply by $y = (2x)^x$:
> $$\frac{dy}{dx} = (2x)^x\bigl(1 + \ln(2x)\bigr)$$
> (Check via two-term formula with $u = 2x, v = x$: $x(2x)^{x-1}(2) + (2x)^x \ln(2x)(1) = (2x)^x + (2x)^x\ln(2x)$, identical.)
>
> **(b)** Take $\ln$ of both sides of $(xy)^x = e$:
> $$x\ln(xy) = \ln e = 1$$
> Expand $\ln(xy) = \ln x + \ln y$ and differentiate implicitly with respect to $x$:
> $$1 \cdot \ln(xy) + x\left(\frac{1}{x} + \frac{y'}{y}\right) = 0$$
> $$\ln(xy) + 1 + \frac{x}{y}\,y' = 0 \implies \frac{x}{y}\,y' = -\bigl(1 + \ln(xy)\bigr)$$
> $$\frac{dy}{dx} = -\frac{y\bigl(1 + \ln(xy)\bigr)}{x}$$
>
> **(c)** Combine the left-hand side with the product rule for logarithms **before** differentiating:
> $$\ln(\ln y) + \ln y = \ln(y \ln y) = \ln x \implies y \ln y = x$$
> Differentiate $y \ln y = x$ implicitly with respect to $x$:
> $$y' \ln y + y \cdot \frac{y'}{y} = 1 \implies y'(\ln y + 1) = 1 \implies y' = \frac{1}{1 + \ln y}$$
> To eliminate $\ln y$ in favor of $x$ and $y$, substitute $\ln y = \frac{x}{y}$ from $y \ln y = x$:
> $$\frac{dy}{dx} = \frac{1}{1 + x/y} = \frac{y}{x + y}$$
>
> > [!success] Answer
> > (a) $\boxed{(2x)^x\bigl(1 + \ln(2x)\bigr)}$
> > (b) $\boxed{-\frac{y\bigl(1 + \ln(xy)\bigr)}{x}}$
> > (c) $\boxed{\frac{y}{x + y}}$

## 4. Hyperbolic and inverse hyperbolic derivatives

Any function $f(x)$ splits uniquely into an **even part** $\frac{f(x) + f(-x)}{2}$ and an **odd part** $\frac{f(x) - f(-x)}{2}$. Applying that decomposition to $e^x$ produces the two core hyperbolic functions:

$$\cosh x = \frac{e^x + e^{-x}}{2} \quad (\text{even}), \qquad \sinh x = \frac{e^x - e^{-x}}{2} \quad (\text{odd})$$

Their sum recovers $e^x = \cosh x + \sinh x$, and their squares satisfy the fundamental hyperbolic identity $\cosh^2 x - \sinh^2 x = 1$. Just as $(\cos t, \sin t)$ traces the unit circle $x^2 + y^2 = 1$, the point $(\cosh t, \sinh t)$ traces the right branch of the **unit hyperbola** $x^2 - y^2 = 1$. The remaining four functions follow the same ratios as trigonometry: $\tanh x = \frac{\sinh x}{\cosh x}$, $\coth x = \frac{\cosh x}{\sinh x}$, $\operatorname{sech} x = \frac{1}{\cosh x}$, and $\operatorname{csch} x = \frac{1}{\sinh x}$.

### Hyperbolic derivatives and why $(\cosh u)'$ has no minus sign

Differentiating the exponential definitions directly explains the famous sign difference from circular trigonometry:

$$\frac{d}{dx}(\sinh x) = \frac{e^x - (-e^{-x})}{2} = \frac{e^x + e^{-x}}{2} = \cosh x$$
$$\frac{d}{dx}(\cosh x) = \frac{e^x + (-e^{-x})}{2} = \frac{e^x - e^{-x}}{2} = +\sinh x$$

There is **no minus sign** on $(\cosh x)'$ because differentiating $e^{-x}$ twice flips its sign back to $+1$. By contrast, applying the quotient rule to $\operatorname{sech} u = (\cosh u)^{-1}$ produces $-\operatorname{sech} u \tanh u \, u'$, which **does** carry a minus sign. That flips the sign grouping compared to circular trigonometry: the first three hyperbolic functions ($\sinh, \cosh, \tanh$) have **positive** derivatives, while the three reciprocal functions ($\coth, \operatorname{sech}, \operatorname{csch}$) have **negative** derivatives.

> [!info] Hyperbolic derivative rules
> $$\frac{d}{dx}(\sinh u) = \cosh u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\cosh u) = \sinh u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\tanh u) = \operatorname{sech}^2 u \, \frac{du}{dx}$$
> $$\frac{d}{dx}(\coth u) = -\operatorname{csch}^2 u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\operatorname{sech} u) = -\operatorname{sech} u \tanh u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\operatorname{csch} u) = -\operatorname{csch} u \coth u \, \frac{du}{dx}$$

**Osborn's rule** helps translate identities between circular and hyperbolic functions: replace every circular function by its hyperbolic counterpart and **negate any product (or implied product) of two sines**. For example, $\cos^2 x + \sin^2 x = 1$ becomes $\cosh^2 x - \sinh^2 x = 1$, and $1 + \tan^2 x = \sec^2 x$ becomes $1 - \tanh^2 x = \operatorname{sech}^2 x$.

### Catenary cables: where $\cosh$ and $\sinh$ appear in mechanical engineering

A flexible, uniform cable hanging freely under its own weight $w$ (in N/m) with horizontal tension $H$ at its lowest point does not form a parabola. Balancing vertical weight against cable tension yields the differential equation $y'' = \frac{1}{a}\sqrt{1 + (y')^2}$, where $a = H/w$ is the catenary parameter. Its exact solution is the **catenary** $y = a\cosh(x/a)$. Differentiating once gives the local cable slope $y' = \sinh(x/a)$, and differentiating again gives $y'' = \frac{1}{a}\cosh(x/a) = \frac{1}{a}\sqrt{1 + \sinh^2(x/a)} = \frac{1}{a}\sqrt{1 + (y')^2}$.

![[c1-trans-04-hyperbolic-catenary.webp|480]]
*Figure 4. Left: decomposing $e^x$ into its even part $\cosh x$ (minimum $1$ at $x = 0$) and odd part $\sinh x$ (slope $1$ at $x = 0$). Right: a hanging cable modeled by the catenary $y = 25\cosh(x/25)$, with its vertex at $(0, 25\text{ m})$ and tangent slope $y' = \sinh(0.8) \approx 0.89$ ($\theta = 41.6^\circ$) at $x = 20\text{ m}$.*

### Inverse hyperbolic derivatives and logarithmic equivalents

Because hyperbolic functions are combinations of $e^x$ and $e^{-x}$, their inverses are exact logarithms. Setting $u = \sinh y = \frac{e^y - e^{-y}}{2}$ produces the quadratic $(e^y)^2 - 2u(e^y) - 1 = 0$, whose positive root is $e^y = u + \sqrt{u^2 + 1}$. Taking $\ln$ gives $\sinh^{-1} u = \ln\!\left(u + \sqrt{u^2 + 1}\right)$. Differentiating either implicitly or via this logarithm gives the same algebraic derivative.

> [!info] Inverse hyperbolic derivatives and logarithmic forms (principal branches)
> | Function | Logarithmic equivalent | Derivative with respect to $x$ | Open domain of $y'$ |
> | :--- | :--- | :--- | :--- |
> | $\sinh^{-1} u$ | $\ln\!\left(u + \sqrt{u^2 + 1}\right)$ | $\dfrac{u'}{\sqrt{u^2 + 1}}$ | all real $u$ |
> | $\cosh^{-1} u$ | $\ln\!\left(u + \sqrt{u^2 - 1}\right)$ | $\dfrac{u'}{\sqrt{u^2 - 1}}$ | $u > 1$ |
> | $\tanh^{-1} u$ | $\dfrac{1}{2}\ln\!\left(\dfrac{1 + u}{1 - u}\right)$ | $\dfrac{u'}{1 - u^2}$ | $|u| < 1$ |
> | $\coth^{-1} u$ | $\dfrac{1}{2}\ln\!\left(\dfrac{u + 1}{u - 1}\right)$ | $\dfrac{u'}{1 - u^2}$ | $|u| > 1$ |
> | $\operatorname{sech}^{-1} u$ | $\ln\!\left(\dfrac{1 + \sqrt{1 - u^2}}{u}\right)$ | $-\dfrac{u'}{u\sqrt{1 - u^2}}$ | $0 < u < 1$ |
> | $\operatorname{csch}^{-1} u$ | $\ln\!\left(\dfrac{1}{u} + \dfrac{\sqrt{1 + u^2}}{|u|}\right)$ | $-\dfrac{u'}{|u|\sqrt{1 + u^2}}$ | $u \neq 0$ |

Notice that $\tanh^{-1} u$ and $\coth^{-1} u$ share the exact same derivative formula $\frac{u'}{1 - u^2}$, separated only by their domains ($|u| < 1$ vs. $|u| > 1$). For $\cosh^{-1} u$ and $\operatorname{sech}^{-1} u$, modern textbooks restrict the range to $y \ge 0$ so the derivative has a single definite sign.[^cm_inv_hyp]

> [!tip] Quick fact
> **Sign memory for hyperbolic derivatives:** Unlike circular trig (where every "co-" function gets a minus sign), hyperbolic derivatives split by **basic vs. reciprocal**: $\sinh, \cosh, \tanh$ are all **positive** ($+$), while $\coth, \operatorname{sech}, \operatorname{csch}$ are all **negative** ($-$).

> [!example] Worked Example 7: Catenary cable slope, angle, and curvature check
> A power transmission cable hangs in the catenary $y = 25\cosh\!\left(\frac{x}{25}\right)$, where $x$ and $y$ are in meters. At a horizontal distance $x = 20\text{ m}$ from the lowest point, find:
> (a) the elevation $y$, the local slope $y'$, and the angle $\theta$ of the cable with the horizontal;
> (b) the second derivative $y''$, and verify that it satisfies $y'' = \frac{1}{25}\sqrt{1 + (y')^2}$.
>
> **Solution:**
>
> **(a)** Evaluate $y$ and differentiate with $u = x/25$, $u' = 1/25$:
> $$y(20) = 25\cosh(0.8) = 25(1.337435) \approx 33.44\text{ m}$$
> $$y'(x) = 25\sinh\!\left(\frac{x}{25}\right) \cdot \frac{1}{25} = \sinh\!\left(\frac{x}{25}\right)$$
> $$y'(20) = \sinh(0.8) \approx 0.8881$$
> $$\theta = \arctan(0.8881) \approx 41.61^\circ$$
>
> **(b)** Differentiate $y'(x) = \sinh(x/25)$ once more:
> $$y''(x) = \frac{1}{25}\cosh\!\left(\frac{x}{25}\right) \implies y''(20) = \frac{1.337435}{25} \approx 0.05350\text{ m}^{-1}$$
> Check the right-hand side of the catenary differential equation:
> $$\frac{1}{25}\sqrt{1 + (0.8881)^2} = \frac{1}{25}\sqrt{1.7887} = \frac{1.3374}{25} \approx 0.05350\text{ m}^{-1}$$
> Both sides match exactly.
>
> > [!success] Answer
> > (a) $\boxed{y = 33.44\text{ m},\; y' = 0.8881,\; \theta = 41.61^\circ}$
> > (b) $\boxed{y'' = 0.05350\text{ m}^{-1}}$ (satisfies $y'' = \frac{1}{25}\sqrt{1 + (y')^2}$)

> [!example] Worked Example 8: Hyperbolic and inverse hyperbolic compositions
> Differentiate and simplify on the interval $x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$:
> (a) $y = \ln\bigl(\cosh(3x)\bigr)$
> (b) $y = \sinh^{-1}(\tan x)$
> (c) $y = \tanh^{-1}(\sin x)$
>
> **Solution:**
>
> **(a)** Apply the logarithm and hyperbolic cosine chain rules:
> $$\frac{dy}{dx} = \frac{1}{\cosh(3x)} \cdot \sinh(3x) \cdot 3 = 3\tanh(3x)$$
>
> **(b)** Set $u = \tan x$, $u' = \sec^2 x$. On $(-\pi/2, \pi/2)$, $\sec x > 0$:
> $$\frac{dy}{dx} = \frac{\sec^2 x}{\sqrt{\tan^2 x + 1}} = \frac{\sec^2 x}{\sqrt{\sec^2 x}} = \frac{\sec^2 x}{|\sec x|} = \sec x$$
>
> **(c)** Set $u = \sin x$, $u' = \cos x$. On $(-\pi/2, \pi/2)$, $|\sin x| < 1$ and $\cos x > 0$:
> $$\frac{dy}{dx} = \frac{\cos x}{1 - \sin^2 x} = \frac{\cos x}{\cos^2 x} = \sec x$$
> Both (b) and (c) have the same derivative $\sec x$ on $(-\pi/2, \pi/2)$, and since both equal $0$ at $x = 0$, they are in fact the exact same function on that interval (the Gudermannian inverse).
>
> > [!success] Answer
> > (a) $\boxed{3\tanh(3x)}$
> > (b) $\boxed{\sec x}$
> > (c) $\boxed{\sec x}$

## 5. Higher-order derivatives and engineering rate models

Taking repeated derivatives of transcendental functions exposes clean cyclic and scaling patterns that let you compute $y^{(n)}$ without slogging through $n$ separate steps.

### Cyclic and $n$-th derivative patterns

Differentiating $\sin(ax)$ cycles through $\cos \to -\sin \to -\cos \to \sin$ with period $4$ and multiplies by $a$ at each step, so $\frac{d^4}{dx^4}[\sin(ax)] = a^4 \sin(ax)$ and $\frac{d^n}{dx^n}[\sin(ax)] = a^n \sin\!\left(ax + \frac{n\pi}{2}\right)$ for any $n \ge 1$. Hyperbolic $\sinh(ax)$ and $\cosh(ax)$ have positive derivatives and therefore alternate with period $2$: $\frac{d^2}{dx^2}[\sinh(ax)] = a^2 \sinh(ax)$ and $\frac{d^2}{dx^2}[\cosh(ax)] = a^2 \cosh(ax)$. Exponentials simply scale by a constant factor at each order: $\frac{d^n}{dx^n}(e^{ax}) = a^n e^{ax}$ and $\frac{d^n}{dx^n}(b^x) = (\ln b)^n b^x$. Logarithms drop to a negative integer power on the first step, $\frac{d}{dx}[\ln(ax + b)] = a(ax + b)^{-1}$, and each subsequent step follows the power rule to give $\frac{d^n}{dx^n}[\ln(ax + b)] = \frac{(-1)^{n-1}(n - 1)!\,a^n}{(ax + b)^n}$.

> [!example] Worked Example 9: Higher-order derivatives of transcendental products and cycles (DAY 10 Lecture #14)
> (a) Determine the second derivative of $y = x\cos x$ at $x = 5$.
> (b) Find the 4th derivative of $y = \sin(2x)$.
>
> **Solution:**
>
> **(a)** Apply the product rule twice:
> $$y' = (1)\cos x + x(-\sin x) = \cos x - x\sin x$$
> $$y'' = -\sin x - \bigl[(1)\sin x + x\cos x\bigr] = -2\sin x - x\cos x$$
> Evaluate at $x = 5\text{ rad}$ ($\sin 5 \approx -0.958924$, $\cos 5 \approx 0.283662$):
> $$y''(5) = -2(-0.958924) - 5(0.283662) = 1.917849 - 1.418311 = 0.4995 \approx 0.50$$
>
> **(b)** Apply the 4-cycle rule with $a = 2$:
> $$y^{(4)} = 2^4 \sin(2x) = 16\sin(2x)$$
>
> > [!success] Answer
> > (a) $\boxed{0.50}$ (exact: $-2\sin 5 - 5\cos 5 \approx 0.4995$)
> > (b) $\boxed{16\sin(2x)}$

### Mixed implicit transcendental equations

When $y$ appears inside a transcendental function such as $\sin y$ or $e^y$, differentiate every $y$-term with respect to $x$ by attaching $\frac{dy}{dx}$, then group all $\frac{dy}{dx}$ terms on one side.

> [!example] Worked Example 10: Mixed implicit transcendental curve (DAY 10 Lecture #10 / Take-Home #47)
> Find $\frac{dy}{dx}$ for $x^2 y - e^{2x} = \sin y$.
>
> **Solution:**
> Differentiate both sides term by term with respect to $x$:
> $$\bigl(2xy + x^2 y'\bigr) - 2e^{2x} = (\cos y)\,y'$$
> Move all $y'$ terms to the left and all remaining terms to the right:
> $$x^2 y' - (\cos y)\,y' = 2e^{2x} - 2xy$$
> $$y'(x^2 - \cos y) = 2e^{2x} - 2xy$$
> $$\frac{dy}{dx} = \frac{2e^{2x} - 2xy}{x^2 - \cos y}$$
>
> > [!success] Answer
> > $\boxed{\frac{2e^{2x} - 2xy}{x^2 - \cos y}}$

### Engineering rate model: damped mechanical vibration

In mechanical vibrations, an underdamped spring-mass-damper system oscillates inside an exponentially decaying envelope: $x(t) = A e^{-\alpha t}\cos(\omega t)$. Differentiating with the product rule reveals a physical fact that catches many students off guard: even when $\cos(\omega t)$ starts at its peak at $t = 0$, the **initial velocity $x'(0)$ is not zero**, because the decaying envelope $e^{-\alpha t}$ is already sloping downward at $t = 0$.

![[c1-trans-05-damped-oscillation-derivatives.webp|480]]
*Figure 5. Top: damped displacement $x(t) = 0.08 e^{-0.5t}\cos(4t)$ oscillating inside its decay envelope $\pm 0.08 e^{-0.5t}$. Bottom: its first derivative $v(t) = x'(t)$ starts at $v(0) = -0.040\text{ m/s}$ rather than zero because the exponential decay term contributes $-\alpha A$ at $t = 0$.*

> [!example] Worked Example 11: Velocity and acceleration of a damped oscillator
> The displacement of a damped machine mount is $x(t) = 0.08\,e^{-0.5t}\cos(4t)$ (in meters, with $t$ in seconds).
> (a) Find the velocity $v(t) = x'(t)$ and acceleration $a(t) = x''(t)$.
> (b) Evaluate $x$, $v$, and $a$ at $t = 0$ and $t = \frac{\pi}{4}\text{ s}$.
>
> **Solution:**
>
> **(a)** Differentiate $x(t)$ with the product rule and factor out $e^{-0.5t}$:
> $$v(t) = 0.08\bigl[-0.5\,e^{-0.5t}\cos(4t) + e^{-0.5t}\bigl(-4\sin(4t)\bigr)\bigr]$$
> $$v(t) = e^{-0.5t}\bigl[-0.04\cos(4t) - 0.32\sin(4t)\bigr]$$
> Differentiate $v(t)$ once more with the product rule:
> $$a(t) = -0.5\,e^{-0.5t}\bigl[-0.04\cos(4t) - 0.32\sin(4t)\bigr] + e^{-0.5t}\bigl[0.16\sin(4t) - 1.28\cos(4t)\bigr]$$
> Combine like $\cos(4t)$ and $\sin(4t)$ terms:
> $$a(t) = e^{-0.5t}\bigl[(0.02 - 1.28)\cos(4t) + (0.16 + 0.16)\sin(4t)\bigr]$$
> $$a(t) = e^{-0.5t}\bigl[-1.26\cos(4t) + 0.32\sin(4t)\bigr]$$
>
> **(b)** At $t = 0$: $e^0 = 1$, $\cos 0 = 1$, $\sin 0 = 0$:
> $$x(0) = 0.080\text{ m}, \qquad v(0) = -0.040\text{ m/s}, \qquad a(0) = -1.260\text{ m/s}^2$$
> At $t = \frac{\pi}{4}\text{ s}$: $4t = \pi$ ($\cos\pi = -1$, $\sin\pi = 0$) and $e^{-0.5(\pi/4)} = e^{-\pi/8} \approx 0.67523$:
> $$x\!\left(\frac{\pi}{4}\right) = 0.08(0.67523)(-1) \approx -0.0540\text{ m}$$
> $$v\!\left(\frac{\pi}{4}\right) = (0.67523)\bigl[-0.04(-1)\bigr] \approx +0.0270\text{ m/s}$$
> $$a\!\left(\frac{\pi}{4}\right) = (0.67523)\bigl[-1.26(-1)\bigr] \approx +0.8508\text{ m/s}^2$$
>
> > [!success] Answer
> > (a) $\boxed{v(t) = e^{-0.5t}\bigl[-0.04\cos(4t) - 0.32\sin(4t)\bigr]}$, $\boxed{a(t) = e^{-0.5t}\bigl[-1.26\cos(4t) + 0.32\sin(4t)\bigr]}$
> > (b) At $t = 0$: $\boxed{x = 0.080\text{ m},\; v = -0.040\text{ m/s},\; a = -1.260\text{ m/s}^2}$; at $t = \pi/4\text{ s}$: $\boxed{x = -0.0540\text{ m},\; v = +0.0270\text{ m/s},\; a = +0.8508\text{ m/s}^2}$

> [!tip] Quick fact
> **Factor $e^{kt}$ immediately:** Whenever you take higher-order derivatives of $e^{kt}\cos(\omega t)$ or $e^{kt}\sin(\omega t)$, factor $e^{kt}$ out after each step. Keeping $e^{kt}$ outside brackets cuts the number of product-rule terms in half and prevents sign slips.

## 6. Self-checks

Test your recall and speed before looking at the folded answers.

> [!question]- Self-Check 1: Linear-argument cosine (DAY 10 Take-Home #77)
> Find $\frac{dy}{dx}$ for $y = \cos(2x - 3)$.
> > [!success]- Answer
> > With $u = 2x - 3$ and $u' = 2$, $\frac{dy}{dx} = -\sin(2x - 3)\cdot 2 = \boxed{-2\sin(2x - 3)}$.

> [!question]- Self-Check 2: Disguised trigonometric option (DAY 10 Take-Home #41 / #91)
> If $y = \cos x$, which of the following equals $\frac{dy}{dx}$: (A) $\sin x$, (B) $-\tan x \cos x$, (C) $\frac{1}{\sec x}$, or (D) $\sec x \sin x$?
> > [!success]- Answer
> > $\frac{dy}{dx} = -\sin x$. Rewrite option (B): $-\tan x \cos x = -\frac{\sin x}{\cos x}\cdot\cos x = -\sin x$. Correct choice: $\boxed{\text{B. } -\tan x \cos x}$.

> [!question]- Self-Check 3: Numerical inverse tangent slope
> Evaluate $\frac{dy}{dx}$ for $y = \arctan(2x)$ at $x = \frac{1}{2}$.
> > [!success]- Answer
> > $y'(x) = \frac{2}{1 + (2x)^2} = \frac{2}{1 + 4x^2}$. At $x = \frac{1}{2}$, $y'\!\left(\frac{1}{2}\right) = \frac{2}{1 + 1} = \boxed{1}$.

> [!question]- Self-Check 4: Rational-logarithmic cleanup (DAY 10 Take-Home #9)
> Differentiate and combine into a single fraction: $y = \frac{x^2}{2} + x + \ln(x - 1)$ (for $x > 1$).
> > [!success]- Answer
> > $y' = x + 1 + \frac{1}{x - 1} = \frac{(x + 1)(x - 1) + 1}{x - 1} = \frac{(x^2 - 1) + 1}{x - 1} = \boxed{\frac{x^2}{x - 1}}$.

> [!question]- Self-Check 5: Variable base and variable exponent
> Find $\frac{dy}{dx}$ for $y = x^{\sin x}$ ($x > 0$).
> > [!success]- Answer
> > Take $\ln$: $\ln y = (\sin x)\ln x$. Differentiate: $\frac{y'}{y} = \cos x \ln x + \frac{\sin x}{x}$. Multiply by $y = x^{\sin x}$: $\boxed{x^{\sin x}\left(\frac{\sin x}{x} + \cos x \ln x\right)}$.

> [!question]- Self-Check 6: Hyperbolic chain rule sign check
> Differentiate $y = \cosh(2x^2)$.
> > [!success]- Answer
> > Recall $(\cosh u)' = +\sinh u \, u'$ (positive, no minus sign). With $u = 2x^2$ and $u' = 4x$, $\frac{dy}{dx} = \boxed{4x\sinh(2x^2)}$.

> [!question]- Self-Check 7: Normal line to a trigonometric curve (DAY 11 Take-Home #17)
> Find the equation of the normal line to $y = \sin x$ at the origin $(0, 0)$.
> > [!success]- Answer
> > Tangent slope at $x = 0$ is $m_t = \cos 0 = 1$. Normal slope is $m_n = -\frac{1}{m_t} = -1$. Through $(0, 0)$, the normal line is $y = -x$, or $\boxed{x + y = 0}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Layered trig power $\cos^n(g(x))$ or $\sin^n(g(x))$
- **Spot it:** An exponent sits on the trig function name, with a polynomial or linear expression inside.
- **3-Minute Steps:**
  1. Rewrite mentally as $[\text{trig}(g(x))]^n$.
  2. Peel three factors in order: $n[\text{trig}(g(x))]^{n-1} \times \text{trig}'(g(x)) \times g'(x)$.
  3. Multiply the numerical constants and check whether the exam options apply $2\sin u \cos u = \sin 2u$ or $1 - \sin^2 u = \cos^2 u$.
- **Traps & conventions:** Dropping the minus sign on co-functions ($\cos, \cot, \csc$), or forgetting $g'(x)$.
- **Sanity check:** Plug a test angle like $x = 0.5\text{ rad}$ into your derivative and compare against the numerical central difference $\frac{f(x+h)-f(x-h)}{2h}$ with $h = 10^{-4}$ on your calculator.

### Pattern 2: Disguised trig derivative or Pythagorean polynomial sum
- **Spot it:** None of the multiple-choice options match your raw derivative, or the problem is a sum of powers of $\sin u$ with fractional coefficients.
- **3-Minute Steps:**
  1. Factor out the lowest power of $\sin u$ and $\cos u$.
  2. Replace $1 - \sin^2 u$ with $\cos^2 u$ (or recognize a binomial square/cube like $(1 - \sin^2 u)^3$).
  3. If options look unrelated (e.g., $-\tan x \cos x$), reduce each option to sines and cosines.
- **Traps & conventions:** Expanding instead of factoring wastes two minutes.
- **Sanity check:** Evaluate both your answer and the matching option at $x = 0.7\text{ rad}$ to confirm equality.

### Pattern 3: Inverse trig derivative with algebraic or exponential argument
- **Spot it:** $\arcsin(g(x))$, $\arctan(g(x))$, or $\operatorname{arcsec}(g(x))$.
- **3-Minute Steps:**
  1. Identify the denominator template: $\sqrt{1 - u^2}$ (for $\arcsin/\arccos$), $1 + u^2$ (for $\arctan/\operatorname{arccot}$), or $|u|\sqrt{u^2 - 1}$ (for $\operatorname{arcsec}/\operatorname{arccsc}$).
  2. Compute $u'$ separately, then form $\pm \frac{u'}{\text{template}}$.
  3. Clear nested fractions immediately by multiplying numerator and denominator by the common denominator of $u$.
- **Traps & conventions:** Omitting $|u|$ on $\operatorname{arcsec} u$ when $u < -1$, or forgetting the minus sign on $\arccos$, $\operatorname{arccot}$, $\operatorname{arccsc}$.
- **Sanity check:** $\arcsin$, $\arctan$, and $\operatorname{arcsec}$ are strictly increasing on their branches, so their derivatives with respect to $u$ must always be positive.

### Pattern 4: Messy logarithm or variable exponent $u(x)^{v(x)}$
- **Spot it:** $\ln$ of a product/quotient/radical, or a variable in both base and exponent like $(2x)^x$ or $(xy)^x = e$.
- **3-Minute Steps:**
  1. For $\ln(\cdots)$, expand completely using $\ln(AB) = \ln A + \ln B$, $\ln(A/B) = \ln A - \ln B$, and $\ln(A^p) = p\ln A$ before differentiating.
  2. For $y = u^v$ (or implicit $u^v = c$), take $\ln$ of both sides to get $\ln y = v\ln u$, then differentiate implicitly.
  3. Solve for $y'$ and substitute back $y = u^v$ (or the original equation if simplified in $x, y$).
- **Traps & conventions:** Treating $x^x$ as $x \cdot x^{x-1}$ (power rule only) or $x^x \ln x$ (exponential rule only) misses half the answer.
- **Sanity check:** Check the derivative of $(2x)^x$ at $x = 1$: it must equal $2(1 + \ln 2) \approx 3.386$.

### Pattern 5: Hyperbolic derivatives and catenary parameters
- **Spot it:** $\sinh, \cosh, \tanh$, their inverses, or a hanging cable equation $y = a\cosh(x/a)$.
- **3-Minute Steps:**
  1. Apply the basic/reciprocal sign rule: $+$ for $\sinh, \cosh, \tanh$; $-$ for $\coth, \operatorname{sech}, \operatorname{csch}$.
  2. Use $\cosh^2 u - \sinh^2 u = 1$ or $1 - \tanh^2 u = \operatorname{sech}^2 u$ to simplify radicals.
  3. On calculators without a `HYP` key, evaluate $\cosh u = \frac{e^u + e^{-u}}{2}$ and $\sinh u = \frac{e^u - e^{-u}}{2}$.
- **Traps & conventions:** Putting a minus sign on $(\cosh u)'$ by muscle memory from $(\cos u)' = -\sin u$.
- **Sanity check:** Since $\cosh x$ has its minimum at $x = 0$ and rises for $x > 0$, its derivative $\sinh x$ must be positive for $x > 0$.

### Pattern 6: Numerical slope or second derivative at a given $x$
- **Spot it:** "Find the slope of $\sec(3x)$ at $x = 2$" or "Find $y''$ of $x\cos x$ at $x = 5$".
- **3-Minute Steps:**
  1. Switch your calculator to **RAD** mode before touching any trig key.
  2. Differentiate symbolically first, and simplify any common factors.
  3. Substitute the numeric $x$ last and match the rounded option.
- **Traps & conventions:** Evaluating in `DEG` mode, or trying to force a printed point $(2, 5)$ onto the curve when the derivative only depends on $x$.
- **Sanity check:** Verify the sign of your slope from the quadrant of the radian angle (e.g., $6\text{ rad} \approx 343.8^\circ$ is in Quadrant IV, where $\sec > 0$ and $\tan < 0$, so $3\sec 6 \tan 6$ must be negative).

## Appendix A. Formula sheet

### 1. Trigonometric and inverse trigonometric derivatives

| Function | Derivative | Function | Derivative |
| :--- | :--- | :--- | :--- |
| $\sin u$ | $\cos u \, u'$ | $\arcsin u$ | $\dfrac{u'}{\sqrt{1 - u^2}}$ ($|u| < 1$) |
| $\cos u$ | $-\sin u \, u'$ | $\arccos u$ | $-\dfrac{u'}{\sqrt{1 - u^2}}$ ($|u| < 1$) |
| $\tan u$ | $\sec^2 u \, u'$ | $\arctan u$ | $\dfrac{u'}{1 + u^2}$ |
| $\cot u$ | $-\csc^2 u \, u'$ | $\operatorname{arccot} u$ | $-\dfrac{u'}{1 + u^2}$ |
| $\sec u$ | $\sec u \tan u \, u'$ | $\operatorname{arcsec} u$ | $\dfrac{u'}{|u|\sqrt{u^2 - 1}}$ ($|u| > 1$) |
| $\csc u$ | $-\csc u \cot u \, u'$ | $\operatorname{arccsc} u$ | $-\dfrac{u'}{|u|\sqrt{u^2 - 1}}$ ($|u| > 1$) |

### 2. Exponential and logarithmic derivatives

| Function | Derivative | Notes |
| :--- | :--- | :--- |
| $e^u$ | $e^u \, u'$ | Natural base $e \approx 2.7182818$ |
| $a^u$ | $a^u (\ln a) \, u'$ | $a > 0$ |
| $\ln u$ | $\dfrac{u'}{u}$ | Also valid for $\ln|u|$, $u \neq 0$ |
| $\log_a u$ | $\dfrac{u'}{u \ln a} = \dfrac{\log_a e}{u} \, u'$ | $a > 0, a \neq 1$ |
| $\log_{10} u$ | $\dfrac{M}{u} \, u'$ | $M = \log_{10} e \approx 0.434294$ |
| $u^v$ | $v u^{v-1} u' + u^v (\ln u) \, v'$ | Or take $\ln$ on both sides first |

### 3. Hyperbolic and inverse hyperbolic derivatives

| Function | Derivative | Inverse function | Derivative (principal branch) |
| :--- | :--- | :--- | :--- |
| $\sinh u$ | $\cosh u \, u'$ | $\sinh^{-1} u = \ln(u + \sqrt{u^2 + 1})$ | $\dfrac{u'}{\sqrt{u^2 + 1}}$ |
| $\cosh u$ | $\sinh u \, u'$ | $\cosh^{-1} u = \ln(u + \sqrt{u^2 - 1})$ | $\dfrac{u'}{\sqrt{u^2 - 1}}$ ($u > 1$) |
| $\tanh u$ | $\operatorname{sech}^2 u \, u'$ | $\tanh^{-1} u = \frac{1}{2}\ln\frac{1+u}{1-u}$ | $\dfrac{u'}{1 - u^2}$ ($|u| < 1$) |
| $\coth u$ | $-\operatorname{csch}^2 u \, u'$ | $\coth^{-1} u = \frac{1}{2}\ln\frac{u+1}{u-1}$ | $\dfrac{u'}{1 - u^2}$ ($|u| > 1$) |
| $\operatorname{sech} u$ | $-\operatorname{sech} u \tanh u \, u'$ | $\operatorname{sech}^{-1} u = \ln\frac{1+\sqrt{1-u^2}}{u}$ | $-\dfrac{u'}{u\sqrt{1 - u^2}}$ ($0 < u < 1$) |
| $\operatorname{csch} u$ | $-\operatorname{csch} u \coth u \, u'$ | $\operatorname{csch}^{-1} u = \ln\left(\frac{1}{u}+\frac{\sqrt{1+u^2}}{|u|}\right)$ | $-\dfrac{u'}{|u|\sqrt{1 + u^2}}$ ($u \neq 0$) |

### 4. Standard $n$-th derivative patterns ($n \ge 1$)

| Function | $n$-th derivative $y^{(n)}$ |
| :--- | :--- |
| $e^{ax}$ | $a^n e^{ax}$ |
| $\sin(ax)$ | $a^n \sin\!\left(ax + \frac{n\pi}{2}\right)$ |
| $\cos(ax)$ | $a^n \cos\!\left(ax + \frac{n\pi}{2}\right)$ |
| $\ln(ax + b)$ | $\dfrac{(-1)^{n-1}(n - 1)!\,a^n}{(ax + b)^n}$ |

## Appendix B. Board traps

1. **Evaluating calculus trig formulas in DEG mode:** Bare numbers like $x = 2$ or $x = 5$ in $\sec(3x)$ or $x\cos x$ are always radians. Degree mode scales derivatives by $\pi/180$ and ruins every numerical option.
2. **Putting a minus sign on $(\cosh u)'$:** Unlike $(\cos u)' = -\sin u$, $(\cosh u)' = +\sinh u \, u'$.
3. **Omitting the minus sign on $(\operatorname{sech} u)'$:** Unlike $(\sec u)' = +\sec u \tan u$, $(\operatorname{sech} u)' = -\operatorname{sech} u \tanh u \, u'$.
4. **Confusing $\sin^{-1} x$ with $(\sin x)^{-1}$:** $\sin^{-1} x = \arcsin x$, whereas $(\sin x)^{-1} = \csc x$.
5. **Dropping $|u|$ in $(\operatorname{arcsec} u)'$ and $(\operatorname{arccsc} u)'$:** Without $|u|$, negative inputs ($u < -1$) produce the wrong sign on the modern principal branch.
6. **Applying the power rule to $a^x$:** $\frac{d}{dx}(2^x) = 2^x \ln 2$, never $x \cdot 2^{x-1}$.
7. **Applying only half the rule to $u(x)^{v(x)}$:** Differentiating $(2x)^x$ or $x^{\sin x}$ requires both the base-variation term and the exponent-variation term (or logarithmic differentiation).
8. **Forgetting the $\frac{1}{\ln 10}$ factor on $\log_{10} u$:** Only $\ln u$ has derivative $\frac{u'}{u}$; common $\log_{10} u$ carries the modulus $M = \log_{10} e \approx 0.43429$.
9. **Forgetting the inner constant derivative in $\ln(kx)$:** $\frac{d}{dx}[\ln(2x)] = \frac{2}{2x} = \frac{1}{x}$, not $\frac{1}{2x}$.
10. **Differentiating a messy $\ln$ before expanding:** Using the quotient rule inside $\ln\!\left(\frac{A}{B}\right)$ invites algebra errors; split into $\ln A - \ln B$ first.
11. **Assuming $v(0) = 0$ for $x(t) = A e^{-\alpha t}\cos(\omega t)$:** The exponential envelope decays at $t = 0$, so $v(0) = -\alpha A \neq 0$.
12. **Missing disguised trigonometric identities in multiple-choice options:** An exam may write $-\tan x \cos x$ instead of $-\sin x$, or $\cos^7(2x)$ instead of an expanded polynomial in $\sin(2x)$.

## Appendix C. Source index

### Primary sources used

| Source | Coverage in this pack |
| :--- | :--- |
| Capote & Mandawe, *Engineering Mathematics & Sciences*, Ch. 7, Secs. II to VIII (pp. 166 to 170) | Core formula conventions for trig, inverse trig, log modulus $M$, $a^u$, variable-exponent $u^v$, hyperbolic, and inverse hyperbolic derivatives. |
| MESL Differential Calculus 1 Lecture Problems (DAY 10) | Worked Examples 3a (#21), 6b (#6), 9a (#14), 10 (#10). |
| MESL Differential Calculus 1 Take-Home Problems (DAY 10) | Worked Examples 1 (#11, #43, #59, #68), 2 (#52, #53), 3b (#23), 5 (#10, #93), 6a (#26), 6c (#40); Self-Checks 1 (#77), 2 (#41/#91), 4 (#9). |
| MESL Differential Calculus 2 Take-Home Problems (DAY 11) | Self-Check 7 (#17, normal line to $y = \sin x$). |
| Stewart, *Calculus: Early Transcendentals* (modern reference) | Principal branches, $|u|$ domain signs on $\operatorname{arcsec}/\operatorname{arccsc}/\operatorname{csch}^{-1}$, and single-valued positive branches on $\cosh^{-1}/\operatorname{sech}^{-1}$. |
| Prerequisite packs: [[Differentiation Fundamentals and Techniques]], [[Plane and Spherical Trigonometry]] | Notation alignment, core differentiation rules, compound-angle and Pythagorean identities. |

### Figures generated for this pack

| File | Section | Content |
| :--- | :--- | :--- |
| `c1-trans-01-trig-radian-vs-degree.webp` | Section 1 | Comparison of $\sin x$ and $\cos x$ in radians (slope $1$ at $0$) vs. $\sin(x^\circ)$ in degrees (slope $\pi/180$). |
| `c1-trans-02-inv-trig-branches.webp` | Section 2 | Principal branches of $\arcsin x$, $\arctan x$, and $\operatorname{arcsec} x$ showing rising slopes on both arms of $\operatorname{arcsec} x$. |
| `c1-trans-03-exp-log-duality.webp` | Section 3 | Base comparison $2^x, e^x, 3^x$ at $(0, 1)$ and inverse reflection between $e^x$ and $\ln x$ with reciprocal slopes $e$ and $1/e$. |
| `c1-trans-04-hyperbolic-catenary.webp` | Section 4 | Even-odd split of $e^x$ into $\cosh x$ and $\sinh x$, plus hanging catenary $y = 25\cosh(x/25)$ with tangent at $x = 20\text{ m}$. |
| `c1-trans-05-damped-oscillation-derivatives.webp` | Section 5 | Damped vibration $x(t) = 0.08 e^{-0.5t}\cos(4t)$ and velocity $v(t) = x'(t)$ showing non-zero $v(0) = -0.040\text{ m/s}$. |

[^th59]: In the DAY 10 Take-Home set (#59), option D prints `-1.5 cos^2(5x) sin(5x)`, which contains a spurious decimal point; the exact coefficient is $-15$.
[^th52]: In the DAY 10 Take-Home set (#52), the last term prints $-\frac{1}{14}\sin^3 2x$ instead of $-\frac{1}{14}\sin^7 2x$. The intended exponent is $7$, which simplifies the derivative to the keyed answer $\cos^7 2x$.
[^lec21]: In the DAY 10 Lecture set (#21), the problem states "at point $(2, 5)$" even though $\sec(3 \cdot 2) = \sec(6) \approx 1.0415 \neq 5$. Because $y'(x) = 3\sec(3x)\tan(3x)$ depends only on $x$, evaluating at $x = 2\text{ rad}$ yields $-0.9092$, which matches option D ($-0.91$).
[^cm_arcsec]: Capote & Mandawe (Ch. 7, Sec. III, p. 167) writes $\frac{u'}{u\sqrt{u^2 - 1}}$ and $-\frac{u'}{u\sqrt{u^2 - 1}}$ without absolute-value bars, matching the older branch convention $\operatorname{arcsec} u \in [0, \pi/2) \cup [\pi, 3\pi/2)$ or assuming $u > 1$. This pack follows the modern textbook principal branch $[0, \pi/2) \cup (\pi/2, \pi]$ with $|u|\sqrt{u^2 - 1}$.
[^cm_inv_hyp]: Capote & Mandawe (Ch. 7, Sec. VIII, pp. 169 to 170) writes $\pm\frac{u'}{\sqrt{u^2 - 1}}$ for $\cosh^{-1} u$, $\mp\frac{u'}{u\sqrt{1 - u^2}}$ for $\operatorname{sech}^{-1} u$, and omits $|u|$ on $\operatorname{csch}^{-1} u$. Modern textbooks restrict $\cosh^{-1} u \ge 0$ and $\operatorname{sech}^{-1} u \ge 0$, fixing the signs as $+$ and $-$ respectively, and retain $|u|$ in $(\operatorname{csch}^{-1} u)' = -\frac{u'}{|u|\sqrt{1 + u^2}}$.
