---
type: drill-set
generated: drill_to_md
drill: calc1-differentiation-fundamentals-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differentiation Fundamentals and Techniques"
companion: "[[Differentiation Fundamentals and Techniques - Reviewer]]"
tags:
  - drill
---
# Differentiation Fundamentals and Techniques - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Differentiation Fundamentals and Techniques - Reviewer]].

## Formulas from memory

> [!question]- DF1F1. Limit definition of the derivative $f'(x)$ (increment form) and point form $f'(a)$
> $$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}, \qquad f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$ provided the limit exists as a finite real number.

> [!question]- DF1F2. Average velocity over $[t_1, t_2]$, instantaneous velocity $v(t)$, and acceleration $a(t)$ from position $s(t)$
> $$v_{\text{avg}} = \frac{s(t_2) - s(t_1)}{t_2 - t_1}, \qquad v(t) = \frac{ds}{dt}, \qquad a(t) = \frac{dv}{dt} = \frac{d^2s}{dt^2}$$

> [!question]- DF1F3. Generalized power rule $(u^n)'$, square-root shortcut $(\sqrt{u})'$, and constant-numerator shortcut $(c/v)'$
> $$\frac{d}{dx}(u^n) = n u^{n-1} u', \qquad \frac{d}{dx}(\sqrt{u}) = \frac{u'}{2\sqrt{u}}, \qquad \frac{d}{dx}\left(\frac{c}{v}\right) = -\frac{c v'}{v^2}$$

> [!question]- DF1F4. Two-factor product rule $(uv)'$, three-factor product rule $(uvw)'$, and quotient rule $(u/v)'$
> $$(uv)' = u v' + v u', \qquad (uvw)' = uv w' + uw v' + vw u', \qquad \left(\frac{u}{v}\right)' = \frac{v u' - u v'}{v^2}$$

> [!question]- DF1F5. Chain rule for $y = f(u(x))$ and inverse-function reciprocal rule
> $$\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx} = f'(u(x))\,u'(x), \qquad \frac{dy}{dx} = \frac{1}{dx/dy} \quad (dx/dy \neq 0)$$

> [!question]- DF1F6. General variable-exponent derivative rule for $y = u(x)^{v(x)}$ ($u > 0$)
> $$\frac{d}{dx}\left(u^v\right) = v u^{v-1} u' + u^v (\ln u)\,v'$$ Equivalently, take $\ln y = v\ln u$ and differentiate implicitly.

> [!question]- DF1F7. Derivatives of the six trigonometric functions ($u$ in radians)
> $$(\sin u)' = \cos u\,u', \quad (\cos u)' = -\sin u\,u', \quad (\tan u)' = \sec^2 u\,u'$$ $$(\cot u)' = -\csc^2 u\,u', \quad (\sec u)' = \sec u\tan u\,u', \quad (\csc u)' = -\csc u\cot u\,u'$$

> [!question]- DF1F8. Derivatives of exponential ($e^u, a^u$) and logarithmic ($\ln u, \log_a u, \log_{10} u$) functions
> $$(e^u)' = e^u u', \qquad (a^u)' = a^u (\ln a)\,u'$$ $$(\ln u)' = \frac{u'}{u}, \qquad (\log_a u)' = \frac{u'}{u\ln a} = \frac{\log_a e}{u}u', \qquad (\log_{10} u)' = \frac{M}{u}u'$$ where $M = \log_{10} e = 1/\ln 10 \approx 0.43429$.

> [!question]- DF1F9. Derivatives of the six inverse trigonometric functions on their principal branches
> $$(\arcsin u)' = \frac{u'}{\sqrt{1 - u^2}}, \qquad (\arccos u)' = -\frac{u'}{\sqrt{1 - u^2}} \quad (|u| < 1)$$ $$(\arctan u)' = \frac{u'}{1 + u^2}, \qquad (\operatorname{arccot} u)' = -\frac{u'}{1 + u^2}$$ $$(\operatorname{arcsec} u)' = \frac{u'}{|u|\sqrt{u^2 - 1}}, \qquad (\operatorname{arccsc} u)' = -\frac{u'}{|u|\sqrt{u^2 - 1}} \quad (|u| > 1)$$

> [!question]- DF1F10. Derivatives of the six hyperbolic functions ($\sinh u$ through $\operatorname{csch} u$)
> $$(\sinh u)' = \cosh u\,u', \quad (\cosh u)' = \sinh u\,u', \quad (\tanh u)' = \operatorname{sech}^2 u\,u'$$ $$(\coth u)' = -\operatorname{csch}^2 u\,u', \quad (\operatorname{sech} u)' = -\operatorname{sech} u\tanh u\,u', \quad (\operatorname{csch} u)' = -\operatorname{csch} u\coth u\,u'$$

> [!question]- DF1F11. Parametric first derivative $dy/dx$ and second derivative $d^2y/dx^2$ for $x = g(t)$, $y = f(t)$
> $$\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{f'(t)}{g'(t)}, \qquad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{\dot{x}} = \frac{\dot{x}\ddot{y} - \dot{y}\ddot{x}}{(\dot{x})^3} \quad (\dot{x} \neq 0)$$

> [!question]- DF1F12. Standard $n$-th derivative formulas ($x^n, xe^x, e^{ax}, \sin ax, \ln x$) and Leibniz's formula for $(uv)^{(n)}$
> $(x^n)^{(n)} = n!$, $(xe^x)^{(n)} = (x + n)e^x$, $(e^{ax})^{(n)} = a^n e^{ax}$, $(\sin ax)^{(n)} = a^n \sin(ax + n\pi/2)$, $(\ln x)^{(n)} = (-1)^{n-1}(n-1)!/x^n$, and $$(uv)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} u^{(n-k)} v^{(k)}$$


## Problems with fresh numbers

### DF1P1

The electric charge in coulombs passing through a wire after $t$ seconds is $Q(t) = 3t^3 - 5t^2 + 4t + 2$.

> [!question]- Part 1. Find the average current $I_{\text{avg}}$ during the first 3 seconds (from $t = 0$ to $t = 3$ s).
> **Hint**
>
> $I_{\text{avg}} = \dfrac{Q(t_1) - Q(0)}{t_1 - 0}$
>
> **Work**
>
> $Q(0) = 2\text{ C}$ and $Q(3) = 3(3)^3 - 5(3)^2 + 4(3) + 2 = 50\text{ C}$, so $I_{\text{avg}} = \dfrac{ 50 - 2 }{ 3 } = 16.00\text{ A}$
>
> **Answer:** $I_avg = 16.00$ A

> [!question]- Part 2. Find the instantaneous current $I(3)$ at $t = 3$ s.
> **Hint**
>
> $I(t) = Q'(t) = 3at^2 - 2bt + c$
>
> **Work**
>
> $I(3) = 3(3)(3)^2 - 2(5)(3) + 4 = 55.00\text{ A}$
>
> **Answer:** $I(t1) = 55.00$ A

### DF1P2

Consider the radical product function $y = x\sqrt{ 4 + 3x^3}$.

> [!question]- Part 1. Use the product and chain rules to evaluate $\dfrac{dy}{dx}$ at $x = 2.0$.
> **Hint**
>
> $y' = x\cdot\dfrac{3kx^2}{2\sqrt{c + kx^3}} + \sqrt{c + kx^3} = \dfrac{5kx^3 + 2c}{2\sqrt{c + kx^3}}$
>
> **Work**
>
> $y'(2.0) = \dfrac{5(3)(2.0)^3 + 2(4)}{2\sqrt{ 4 + 3(2.0)^3}} = 12.095$
>
> **Answer:** $y'(x0) = 12.095$

### DF1P3

Consider the rational function $y = \dfrac{x + 8 }{x^2 - 5 }$.

> [!question]- Part 1. Use the quotient rule to evaluate $\dfrac{dy}{dx}$ at $x = 4.5$.
> **Hint**
>
> $y' = \dfrac{(x^2 - b)(1) - (x + a)(2x)}{(x^2 - b)^2} = \dfrac{-x^2 - 2ax - b}{(x^2 - b)^2}$
>
> **Work**
>
> $y'(4.5) = \dfrac{-(4.5)^2 - 2(8)(4.5) - 5 }{((4.5)^2 - 5)^2} = \dfrac{ -97.25 }{(15.25)^2} = -0.4182$
>
> **Answer:** $y'(x0) = -0.4182$

### DF1P4

A closed curve is defined implicitly by $1x^2 + 3y^2 = 36$, passing through the point $(-3, 3)$.

> [!question]- Part 1. Find the first derivative $\dfrac{dy}{dx}$ at $(-3, 3)$.
> **Hint**
>
> Differentiate implicitly: $2Ax + 2By\,y' = 0 \implies y' = -\dfrac{Ax}{By}$
>
> **Work**
>
> $y' = -\dfrac{(1)(-3)}{(3)(3)} = 0.3333$
>
> **Answer:** $dy/dx = 0.3333$

> [!question]- Part 2. Find the second derivative $\dfrac{d^2y}{dx^2}$ at $(-3, 3)$.
> **Hint**
>
> Differentiate $y' = -\dfrac{Ax}{By}$ and substitute $Ax^2 + By^2 = C$: $y'' = -\dfrac{AC}{B^2 y^3}$
>
> **Work**
>
> $y'' = -\dfrac{(1)(36)}{(3)^2(3)^3} = -0.1481$
>
> **Answer:** $d2y/dx2 = -0.1481$

### DF1P5

Consider the variable-exponent function $y = (3x)^x$ for $x > 0$.

> [!question]- Part 1. Use logarithmic differentiation to evaluate $\dfrac{dy}{dx}$ at $x = 2.00$.
> **Hint**
>
> $\ln y = x\ln(kx) \implies y' = (kx)^x\bigl(1 + \ln(kx)\bigr)$
>
> **Work**
>
> $y(2.00) = (3\cdot 2.00)^{ 2.00 } = 36.0000$, so $y'(2.00) = 36.0000\bigl(1 + \ln(3\cdot 2.00)\bigr) = 100.503$
>
> **Answer:** $y'(x0) = 100.503$

### DF1P6

Consider the inverse trigonometric composition $y = \arctan(2\ln x)$ for $x > 0$.

> [!question]- Part 1. Evaluate $\dfrac{dy}{dx}$ at $x = 6/e$.
> **Hint**
>
> $y' = \dfrac{a}{x\bigl[1 + (a\ln x)^2\bigr]}$ with $\ln(c/e) = \ln c - 1$
>
> **Work**
>
> At $x = 6/e = 2.2073$, $\ln x = 0.7918$, so $y' = \dfrac{ 2 }{ 2.2073\bigl[1 + (2\cdot 0.7918)^2\bigr]} = 0.258$
>
> **Answer:** $y'(c/e) = 0.2583$

### DF1P7

A plane curve is defined parametrically by $x = 2 - 1t^2$ and $y = 2t^2 + 6t$.

> [!question]- Part 1. Find $\dfrac{dy}{dx}$ at $t = -1$.
> **Hint**
>
> $\dfrac{dy}{dx} = \dfrac{dy/dt}{dx/dt} = \dfrac{2bt + d}{-2at}$
>
> **Work**
>
> $\dot{x} = -2(1)(-1) = 2$, $\dot{y} = 2(2)(-1) + 6 = 2$, so $\dfrac{dy}{dx} = \dfrac{ 2 }{ 2 } = 1.0000$
>
> **Answer:** $dy/dx = 1.0000$

> [!question]- Part 2. Find the second derivative $\dfrac{d^2y}{dx^2}$ at $t = -1$.
> **Hint**
>
> Differentiate $dy/dx = -\dfrac{b}{a} - \dfrac{d}{2at}$ with respect to $t$, then divide by $\dot{x} = -2at$: $\dfrac{d^2y}{dx^2} = -\dfrac{d}{4a^2 t^3}$
>
> **Work**
>
> $\dfrac{d^2y}{dx^2} = -\dfrac{ 6 }{4(1)^2(-1)^3} = 1.5000$
>
> **Answer:** $d2y/dx2 = 1.5000$

### DF1P8

Consider the function $y = x\cos(2x)$ where $x$ is in radians.

> [!question]- Part 1. Evaluate the second derivative $\dfrac{d^2y}{dx^2}$ at $x = 3.5\text{ rad}$.
> **Hint**
>
> $y' = \cos(kx) - kx\sin(kx)$, so $y'' = -k^2 x\cos(kx) - 2k\sin(kx)$ (use RAD mode)
>
> **Work**
>
> $y''(3.5) = -(2)^2(3.5)\cos(2\cdot 3.5) - 2(2)\sin(2\cdot 3.5) = -13.1826$
>
> **Answer:** $y''(x0) = -13.1826$


## Terms

> [!question]- DF1T1. Derivative (differential coefficient)
> The limit of the difference quotient $[f(x + h) - f(x)]/h$ as $h \to 0$, when finite, giving the instantaneous rate of change of $y$ with respect to $x$ in units of $(\text{units of } y)/(\text{units of } x)$.

> [!question]- DF1T2. Four-step rule
> Evaluating a derivative directly from the limit definition: (1) write $y + \Delta y = f(x + \Delta x)$, (2) subtract $y = f(x)$ to get $\Delta y$, (3) divide by $\Delta x$, and (4) take the limit as $\Delta x \to 0$.

> [!question]- DF1T3. Secant slope vs. tangent slope
> The secant slope $[f(a + h) - f(a)]/h$ connects two distinct points on a curve over $[a, a + h]$; its limit $f'(a)$ as $h \to 0$ is the slope of the tangent line at the single point $(a, f(a))$.

> [!question]- DF1T4. Average rate of change vs. instantaneous rate of change
> Average rate of change is the net change divided by interval length, $[f(b) - f(a)]/(b - a)$; instantaneous rate of change is the derivative $f'(a)$ evaluated at one instant (such as $v = ds/dt$ or $I = dQ/dt$).

> [!question]- DF1T5. Corner (sharp bend)
> A point where a curve is continuous and both one-sided derivatives are finite, but unequal ($f'_-(a) \neq f'_+(a)$), such as $f(x) = |x|$ at $x = 0$, so $f'(a)$ does not exist.

> [!question]- DF1T6. Cusp
> A point where a continuous curve has one-sided slopes approaching opposite infinities ($-\infty$ on one side and $+\infty$ on the other), such as $f(x) = x^{2/3}$ at $x = 0$.

> [!question]- DF1T7. Vertical tangent
> A point where a continuous curve has both one-sided difference quotients tending to $+\infty$ (or both to $-\infty$), such as $f(x) = x^{1/3}$ at $x = 0$; the derivative does not exist even though the line $x = a$ is tangent.

> [!question]- DF1T8. Implicit differentiation
> Differentiating an equation $F(x, y) = 0$ term by term with respect to $x$ while treating $y = y(x)$, so every $y$-derivative picks up a chain-rule factor $y' = dy/dx$.

> [!question]- DF1T9. Logarithmic differentiation
> Taking the natural logarithm of both sides ($\ln y = \dots$) before differentiating implicitly, converting variable exponents $u^v$ and heavy products, quotients, or roots into simpler sums.

> [!question]- DF1T10. Leibniz's formula
> The binomial-style expansion $(uv)^{(n)} = \sum_{k=0}^{n} \binom{n}{k} u^{(n-k)} v^{(k)}$ for computing the $n$-th derivative of a product of two $n$-times differentiable functions.


## Theory check

> [!question]- DF1C1. If $f$ is continuous at $x = a$, must $f'(a)$ exist? What about the converse?
> No: continuity does not guarantee differentiability (for example, $f(x) = |x - a|$ is continuous at $a$ but has a corner there). The converse is always true: differentiable at $a$ implies continuous at $a$.

> [!question]- DF1C2. Why do standard trigonometric derivative formulas require angles in radians, and what changes in degrees?
> They rely on $\lim_{h \to 0}(\sin h)/h = 1$, which holds only when $h$ is in radians. If $x$ is in degrees, every trig derivative picks up an extra factor of $\pi/180$ (for example, $\frac{d}{dx}\cos(x^\circ) = -(\pi/180)\sin(x^\circ)$).

> [!question]- DF1C3. Why is $\frac{d}{dx}(x^x)$ equal to neither $x\cdot x^{x-1}$ nor $x^x \ln x$?
> The power rule assumes a constant exponent and the exponential rule assumes a constant base. Because both base and exponent vary, logarithmic differentiation gives $x^x(1 + \ln x)$, the sum of both contributions.

> [!question]- DF1C4. For a parametric curve $x = g(t), y = f(t)$, why is $\frac{d^2y}{dx^2}$ not equal to $\frac{d^2y/dt^2}{d^2x/dt^2}$?
> Because $d/dx = (1/\dot{x})\,d/dt$, you must differentiate $dy/dx = \dot{y}/\dot{x}$ with respect to $t$ using the quotient rule and divide by $\dot{x}$ again, giving $(\dot{x}\ddot{y} - \dot{y}\ddot{x})/(\dot{x})^3$.

> [!question]- DF1C5. Why do modern calculus textbooks write $|u|\sqrt{u^2 - 1}$ in the derivative of $\operatorname{arcsec} u$ instead of $u\sqrt{u^2 - 1}$?
> On the standard principal branch $[0, \pi/2) \cup (\pi/2, \pi]$, $\operatorname{arcsec} u$ is strictly increasing on both $(1, \infty)$ and $(-\infty, -1)$, so its derivative must stay positive for $u < -1$; omitting $|u|$ flips the sign.

> [!question]- DF1C6. How does the sign pattern of hyperbolic derivatives differ from circular trigonometric derivatives?
> Circular co-functions ($\cos, \cot, \csc$) are negative, whereas for hyperbolic functions the three primary functions ($\sinh, \cosh, \tanh$) have positive derivatives (notably $(\cosh u)' = +\sinh u\,u'$) and the three reciprocals ($\coth, \operatorname{sech}, \operatorname{csch}$) are negative.

> [!question]- DF1C7. Why do $\tanh^{-1} x$ and $\operatorname{coth}^{-1} x$ both differentiate to $\frac{1}{1 - x^2}$?
> Their domains are disjoint: $\tanh^{-1} x$ lives on $|x| < 1$ (where $1 - x^2 > 0$, positive slope) and $\operatorname{coth}^{-1} x$ lives on $|x| > 1$ (where $1 - x^2 < 0$, negative slope), so one formula covers both.

> [!question]- DF1C8. In Leibniz's formula for $y = P(x)g(x)$ where $P(x)$ has degree $m$, which factor should be $v$, and what is $P^{(n)}(x)$ when $n > m$?
> Set $v = P(x)$ and $u = g(x)$ so that $v^{(k)} = 0$ for all $k > m$, leaving only $m + 1$ nonzero terms regardless of $n$. Any derivative of $P(x)$ of order $n > m$ is $0$.
