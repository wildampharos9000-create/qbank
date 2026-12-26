---
type: drill-set
generated: drill_to_md
drill: calc1-transcendental-functions
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives"
companion: "[[Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives - Reviewer]]"
tags:
  - drill
---
# Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives - Reviewer]].

## Formulas from memory

> [!question]- TF1F1. Derivatives of $\sin u$ and $\cos u$ (angle $u$ in radians)
> $$\frac{d}{dx}(\sin u) = \cos u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\cos u) = -\sin u \, \frac{du}{dx}$$

> [!question]- TF1F2. Derivatives of $\tan u$ and $\cot u$
> $$\frac{d}{dx}(\tan u) = \sec^2 u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\cot u) = -\csc^2 u \, \frac{du}{dx}$$

> [!question]- TF1F3. Derivatives of $\sec u$ and $\csc u$
> $$\frac{d}{dx}(\sec u) = \sec u \tan u \, \frac{du}{dx}, \qquad \frac{d}{dx}(\csc u) = -\csc u \cot u \, \frac{du}{dx}$$

> [!question]- TF1F4. Derivative of $\sin(x^\circ)$ when $x$ is measured in degrees
> $$\frac{d}{dx}\bigl[\sin(x^\circ)\bigr] = \frac{\pi}{180}\cos(x^\circ) \approx 0.01745\cos(x^\circ)$$

> [!question]- TF1F5. Derivatives of $\arcsin u$, $\arctan u$, and $\operatorname{arcsec} u$ (modern principal branches)
> $$\frac{d}{dx}(\arcsin u) = \frac{u'}{\sqrt{1 - u^2}} \;(|u| < 1), \quad \frac{d}{dx}(\arctan u) = \frac{u'}{1 + u^2}, \quad \frac{d}{dx}(\operatorname{arcsec} u) = \frac{u'}{|u|\sqrt{u^2 - 1}} \;(|u| > 1)$$

> [!question]- TF1F6. Derivatives of $e^u$ and general exponential $a^u$ ($a > 0$)
> $$\frac{d}{dx}(e^u) = e^u \, \frac{du}{dx}, \qquad \frac{d}{dx}(a^u) = a^u (\ln a) \, \frac{du}{dx}$$

> [!question]- TF1F7. Derivatives of $\ln u$, $\log_a u$, and common logarithm $\log_{10} u$
> $$\frac{d}{dx}(\ln u) = \frac{u'}{u}, \qquad \frac{d}{dx}(\log_a u) = \frac{u'}{u \ln a} = \frac{\log_a e}{u} \, u'$$ For $\log_{10} u$, $\frac{d}{dx}(\log_{10} u) = \frac{M}{u} u'$ where $M = \log_{10} e \approx 0.434294$.

> [!question]- TF1F8. General power-exponential derivative rule for $y = u(x)^{v(x)}$
> $$\frac{d}{dx}\bigl(u^v\bigr) = v u^{v-1} \, \frac{du}{dx} + u^v (\ln u) \, \frac{dv}{dx}$$ (Power-rule part plus exponential-rule part; equivalently differentiate $\ln y = v \ln u$ implicitly.)

> [!question]- TF1F9. Exponential definitions of $\cosh x$ and $\sinh x$ and their fundamental identity
> $$\cosh x = \frac{e^x + e^{-x}}{2}, \qquad \sinh x = \frac{e^x - e^{-x}}{2}, \qquad \cosh^2 x - \sinh^2 x = 1$$

> [!question]- TF1F10. Derivatives of all six hyperbolic functions ($\sinh u, \cosh u, \tanh u, \coth u, \operatorname{sech} u, \operatorname{csch} u$)
> $$(\sinh u)' = \cosh u \, u', \quad (\cosh u)' = \sinh u \, u', \quad (\tanh u)' = \operatorname{sech}^2 u \, u'$$ $$(\coth u)' = -\operatorname{csch}^2 u \, u', \quad (\operatorname{sech} u)' = -\operatorname{sech} u \tanh u \, u', \quad (\operatorname{csch} u)' = -\operatorname{csch} u \coth u \, u'$$

> [!question]- TF1F11. Derivatives of $\sinh^{-1} u$, $\cosh^{-1} u$, and $\tanh^{-1} u$ (principal branches)
> $$(\sinh^{-1} u)' = \frac{u'}{\sqrt{u^2 + 1}}, \quad (\cosh^{-1} u)' = \frac{u'}{\sqrt{u^2 - 1}} \;(u > 1), \quad (\tanh^{-1} u)' = \frac{u'}{1 - u^2} \;(|u| < 1)$$

> [!question]- TF1F12. Standard $n$-th derivative formulas ($n \ge 1$) for $e^{ax}$, $\sin(ax)$, and $\ln(ax + b)$
> $$\frac{d^n}{dx^n}(e^{ax}) = a^n e^{ax}, \quad \frac{d^n}{dx^n}[\sin(ax)] = a^n \sin\!\left(ax + \frac{n\pi}{2}\right), \quad \frac{d^n}{dx^n}[\ln(ax + b)] = \frac{(-1)^{n-1}(n - 1)!\,a^n}{(ax + b)^n}$$


## Problems with fresh numbers

### TF1P1

Consider the curve $y = \sec(2x)$ with $x$ in radians.

> [!question]- Part 1. Find the slope $y'(2.50)$ at $x = 2.50$ rad.
> **Hint**
>
> $y'(x) = k\sec(kx)\tan(kx)$, evaluated in RAD mode.
>
> **Work**
>
> $u = (2)(2.50) = 5.00\text{ rad}$; $y'(2.50) = 2\sec(5.00)\tan(5.00) = 2(3.5253)(-3.3805) = -23.83$
>
> **Answer:** $y' = -23.83$

### TF1P2

Use the modern principal branch of $\operatorname{arcsec} u$, where $(\operatorname{arcsec} u)' = \frac{u'}{|u|\sqrt{u^2 - 1}}$.

> [!question]- Part 1. Evaluate $\frac{dy}{dx}$ for $y = \operatorname{arcsec}(e^x)$ at $x = \ln(2.25)$.
> **Hint**
>
> With $u = e^x > 0$, $u' = e^x$ cancels $|u| = e^x$, leaving $\frac{1}{\sqrt{e^{2x} - 1}}$.
>
> **Work**
>
> At $x = \ln(2.25)$, $e^x = 2.25$, so $y' = \frac{1}{\sqrt{(2.25)^2 - 1}} = 0.4961$.
>
> **Answer:** $y'(ln b) = 0.4961$

> [!question]- Part 2. Evaluate $\frac{dy}{dx}$ for $y = \operatorname{arcsec}(x)$ at $x = -5.75$.
> **Hint**
>
> Keep $|x|$ positive in the denominator because both arms of $\operatorname{arcsec} x$ rise from left to right.
>
> **Work**
>
> $y'(-5.75) = \frac{1}{|-5.75|\sqrt{(-5.75)^2 - 1}} = \frac{1}{(5.75)\sqrt{(5.75)^2 - 1}} = 0.0307$.
>
> **Answer:** $y'(-c) = 0.03071$

### TF1P3

Evaluate two inverse trigonometric slopes on their principal branches.

> [!question]- Part 1. Find $\frac{dy}{dx}$ for $y = \arctan(2x)$ at $x = 1.75$.
> **Hint**
>
> $\frac{d}{dx}[\arctan(kx)] = \frac{k}{1 + (kx)^2}$.
>
> **Work**
>
> $y'(1.75) = \frac{ 2 }{1 + (2 \cdot 1.75)^2} = 0.1509$.
>
> **Answer:** $y' (arctan) = 0.1509$

> [!question]- Part 2. Find $\frac{dy}{dx}$ for $y = \arcsin\!\left(\frac{x}{ 9 }\right)$ at $x = 5$.
> **Hint**
>
> For $a > 0$, $\frac{d}{dx}[\arcsin(x/a)] = \frac{1}{\sqrt{a^2 - x^2}}$.
>
> **Work**
>
> $y'(5) = \frac{1}{\sqrt{9^2 - 5^2}} = 0.1336$.
>
> **Answer:** $y' (arcsin) = 0.1336$

### TF1P4

A variable-exponent function is given by $y = (1.5x)^x$ for $x > 0$.

> [!question]- Part 1. Evaluate $\frac{dy}{dx}$ at $x = 0.75$.
> **Hint**
>
> Take $\ln y = x\ln(kx)$, differentiate implicitly to get $y' = (kx)^x[1 + \ln(kx)]$.
>
> **Work**
>
> At $x = 0.75$, $kx = 1.125$, $y = (1.125)^{ 0.75 } = 1.0924$, and $y' = (1.0924)[1 + \ln(1.125)] = 1.221$.
>
> **Answer:** $dy/dx = 1.221$

### TF1P5

A power transmission cable hangs in the catenary $y = 35\cosh\!\left(\frac{x}{ 35 }\right)$ (with $x$ and $y$ in meters). Consider the point at horizontal distance $x = 30$ m from the lowest point.

> [!question]- Part 1. Find the elevation $y$ (in m) and the local slope $y'$ at $x = 30$ m.
> **Hint**
>
> $y = a\cosh(x/a)$ and $y' = \sinh(x/a)$ (note $(\cosh u)' = +\sinh u \, u'$).
>
> **Work**
>
> $u = 30/35 = 0.8571$; $y = 35\cosh(0.8571) = 48.66\text{ m}$; $y' = \sinh(0.8571) = 0.9660$.
>
> **Answer:** $y = 48.66$ m; $y' = 0.9660$

> [!question]- Part 2. Find the angle $\theta$ of the cable with the horizontal in degrees.
> **Hint**
>
> $\theta = \arctan(y')$.
>
> **Work**
>
> $\theta = \arctan(0.9660) = 44.01^\circ$.
>
> **Answer:** $theta = 44.01$ deg

> [!question]- Part 3. Find the second derivative $y''$ in $\text{m}^{-1}$.
> **Hint**
>
> $y''(x) = \frac{1}{a}\cosh(x/a) = \frac{1}{a}\sqrt{1 + (y')^2}$.
>
> **Work**
>
> $y''(30) = \frac{\cosh(0.8571)}{ 35 } = 0.03973\text{ m}^{-1}$.
>
> **Answer:** $y'' = 0.03973$ m^-1

### TF1P6

Let $y = x\cos(3x)$ with $x$ in radians.

> [!question]- Part 1. Determine the second derivative $y''(5.0)$ at $x = 5.0$ rad.
> **Hint**
>
> Apply the product rule twice: $y' = \cos(kx) - kx\sin(kx)$ and $y'' = -2k\sin(kx) - k^2 x\cos(kx)$.
>
> **Work**
>
> $u = (3)(5.0) = 15.00\text{ rad}$; $y''(5.0) = -2(3)\sin(15.00) - (3^2)(5.0)\cos(15.00) = 30.28$.
>
> **Answer:** $y'' = 30.28$

### TF1P7

The displacement of a damped machine mount is $x(t) = 0.04\,e^{-0.5t}\cos(2t)$ in meters, with $t$ in seconds.

> [!question]- Part 1. Find the initial velocity $v(0)$ (in m/s) and initial acceleration $a(0)$ (in $\text{m/s}^2$) at $t = 0$.
> **Hint**
>
> Factor $e^{-\alpha t}$ out: $v(0) = -\alpha A$ and $a(0) = A(\alpha^2 - \omega^2)$.
>
> **Work**
>
> $v(0) = -(0.5)(0.04) = -0.020\text{ m/s}$; $a(0) = (0.04)(0.5^2 - 2^2) = -0.150\text{ m/s}^2$.
>
> **Answer:** $v(0) = -0.02000$ m/s; $a(0) = -0.1500$ m/s^2

> [!question]- Part 2. At $t_1 = \frac{\pi}{ 2 }\text{ s}$ (where $\omega t_1 = \pi$), find $v(t_1)$ (in m/s) and $a(t_1)$ (in $\text{m/s}^2$).
> **Hint**
>
> At $\omega t_1 = \pi$, $\cos\pi = -1$ and $\sin\pi = 0$, so $v(t_1) = \alpha A e^{-\alpha t_1}$ and $a(t_1) = -A(\alpha^2 - \omega^2)e^{-\alpha t_1}$.
>
> **Work**
>
> $e^{-\alpha t_1} = 0.45594$; $v(t_1) = (0.5)(0.04)(0.45594) = 0.0091\text{ m/s}$; $a(t_1) = -(-0.150)(0.45594) = 0.0684\text{ m/s}^2$.
>
> **Answer:** $v(t1) = 0.009119$ m/s; $a(t1) = 0.06839$ m/s^2


## Terms

> [!question]- TF1T1. Transcendental function
> A non-algebraic function (such as trigonometric, inverse trigonometric, exponential, logarithmic, or hyperbolic) that cannot be expressed by a finite combination of polynomial, rational, and radical operations.

> [!question]- TF1T2. Radian scaling factor
> The constant $\frac{\pi}{180} \approx 0.01745$ introduced by the chain rule when differentiating a trigonometric function of an angle in degrees, because $x^\circ = \frac{\pi}{180}x$ rad.

> [!question]- TF1T3. Co-function sign symmetry (circular trig)
> The structural rule that every circular co-function ($\cos u$, $\cot u$, $\csc u$) carries a minus sign in its derivative because each equals its partner evaluated at $\frac{\pi}{2} - u$.

> [!question]- TF1T4. Principal branch (inverse trig functions)
> The restricted, strictly monotonic range chosen for a trigonometric function so its inverse is single-valued and differentiable (for example, $[-\pi/2, \pi/2]$ for $\arcsin x$ and $[0, \pi/2) \cup (\pi/2, \pi]$ for $\operatorname{arcsec} x$).

> [!question]- TF1T5. Natural base $e$
> The unique base $e \approx 2.7182818$ for which the tangent slope of $y = e^x$ at $(0, 1)$ is exactly $1$, making $e^x$ equal to its own derivative.

> [!question]- TF1T6. Common-logarithm modulus $M$
> The base-conversion constant $M = \log_{10} e = \frac{1}{\ln 10} \approx 0.434294$ appearing in $\frac{d}{dx}(\log_{10} u) = \frac{M}{u} u'$.

> [!question]- TF1T7. Logarithmic differentiation
> Taking the natural logarithm of both sides of an equation (such as $y = u(x)^{v(x)}$ or an implicit power relation) before differentiating implicitly to bring exponents down and split products or quotients.

> [!question]- TF1T8. Even-odd decomposition of $e^x$
> Splitting $e^x$ into its even part $\cosh x = \frac{e^x + e^{-x}}{2}$ and odd part $\sinh x = \frac{e^x - e^{-x}}{2}$ so that $e^x = \cosh x + \sinh x$ and $(\cosh t, \sinh t)$ traces the unit hyperbola $x^2 - y^2 = 1$.

> [!question]- TF1T9. Osborn's rule
> The rule for converting circular trigonometric identities into hyperbolic identities: replace every circular function by its hyperbolic counterpart and negate any product (or implied product) of two sines.

> [!question]- TF1T10. Catenary curve and catenary parameter $a$
> The shape $y = a\cosh(x/a)$ of a uniform flexible cable hanging freely under its own weight $w$, where $a = H/w$ is the ratio of horizontal tension $H$ at the lowest point to weight per unit length $w$.


## Theory check

> [!question]- TF1C1. Why must angles be in radians for $(\sin x)' = \cos x$ to hold, and what happens to the tangent slope if $x$ is measured in degrees?
> The fundamental limit $\lim_{h \to 0} \frac{\sin h}{h} = 1$ holds only when arc length equals angle in radians. Measuring $x$ in degrees stretches the horizontal axis by $180/\pi \approx 57.3$ and flattens every tangent slope by the factor $\pi/180 \approx 0.01745$.

> [!question]- TF1C2. Why is every inverse co-function derivative ($\arccos u$, $\operatorname{arccot} u$, $\operatorname{arccsc} u$) the exact negative of its partner derivative?
> Each pair satisfies a constant complementary-angle identity ($\arcsin u + \arccos u = \pi/2$, $\arctan u + \operatorname{arccot} u = \pi/2$, $\operatorname{arcsec} u + \operatorname{arccsc} u = \pi/2$). Differentiating both sides gives zero on the right, forcing the two derivatives to be negatives of each other.

> [!question]- TF1C3. Why does $(\operatorname{arcsec} u)' = \frac{u'}{|u|\sqrt{u^2 - 1}}$ require absolute-value bars $|u|$ on the modern principal branch?
> On $[0, \pi/2) \cup (\pi/2, \pi]$, both arms of $\operatorname{arcsec} u$ ($u < -1$ and $u > 1$) rise from left to right. When $u < -1$, both $\sec y = u$ and $\tan y = -\sqrt{u^2 - 1}$ are negative, so their product is $+|u|\sqrt{u^2 - 1} > 0$; omitting $|u|$ gives the wrong sign for negative inputs.

> [!question]- TF1C4. What is the difference between $\sin^{-1} x$ and $(\sin x)^{-1}$?
> $\sin^{-1} x$ denotes the inverse function $\arcsin x$ (derivative $\frac{1}{\sqrt{1 - x^2}}$), whereas $(\sin x)^{-1}$ denotes the reciprocal $\frac{1}{\sin x} = \csc x$ (derivative $-\csc x \cot x$).

> [!question]- TF1C5. Why can you not differentiate $y = u(x)^{v(x)}$ using only the power rule or only the exponential rule?
> The power rule assumes a constant exponent and the exponential rule assumes a constant base. When both vary with $x$, both effects contribute, so you must add them ($v u^{v-1} u' + u^v \ln u \, v'$) or use logarithmic differentiation.

> [!question]- TF1C6. Why is $(\cosh u)' = +\sinh u \, u'$ positive while $(\operatorname{sech} u)' = -\operatorname{sech} u \tanh u \, u'$ is negative?
> Differentiating $\cosh x = \frac{e^x + e^{-x}}{2}$ gives $\frac{e^x - e^{-x}}{2} = +\sinh x$ directly. Applying the quotient rule to $\operatorname{sech} u = (\cosh u)^{-1}$ introduces a minus sign from the $-1$ exponent, splitting hyperbolic derivatives into positive basic functions ($\sinh, \cosh, \tanh$) and negative reciprocals ($\coth, \operatorname{sech}, \operatorname{csch}$).

> [!question]- TF1C7. How do the higher-order derivative cycles of $\sin(ax)$ and $\sinh(ax)$ differ?
> Circular $\sin(ax)$ cycles through $\cos \to -\sin \to -\cos \to \sin$ with period 4 ($y^{(4)} = a^4 \sin(ax)$), whereas hyperbolic $\sinh(ax)$ has no sign flip on $(\cosh u)'$ and alternates with period 2 ($y'' = a^2 \sinh(ax)$).

> [!question]- TF1C8. For a damped machine mount $x(t) = A e^{-\alpha t}\cos(\omega t)$, why is the initial velocity $v(0)$ not zero even though $\cos(0) = 1$?
> By the product rule, $v(t) = A e^{-\alpha t}[-\alpha\cos(\omega t) - \omega\sin(\omega t)]$. At $t = 0$, the sine term vanishes, but the decaying exponential envelope is already sloping downward, leaving $v(0) = -\alpha A \neq 0$.
