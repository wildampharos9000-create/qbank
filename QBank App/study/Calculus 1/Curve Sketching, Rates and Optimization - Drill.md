---
type: drill-set
generated: drill_to_md
drill: calc1-curve-sketching-rates-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Curve Sketching, Rates and Optimization"
companion: "[[Curve Sketching, Rates and Optimization - Reviewer]]"
tags:
  - drill
---
# Curve Sketching, Rates and Optimization - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Curve Sketching, Rates and Optimization - Reviewer]].

## Formulas from memory

> [!question]- CS1F1. Condition for a critical number $c$ of $f$ and the First Derivative Test sign changes for local extrema
> A number $c$ in the domain of $f$ is a critical number if $$f'(c) = 0 \quad \text{or} \quad f'(c) \text{ does not exist.}$$ First Derivative Test across $c$: $f'$ changes $+ \to -$ gives a local maximum; $- \to +$ gives a local minimum; no sign change gives neither.

> [!question]- CS1F2. Second Derivative Test at a stationary point $f'(c) = 0$ and its inconclusive case
> When $f'(c) = 0$: $$f''(c) < 0 \implies \text{local max}, \qquad f''(c) > 0 \implies \text{local min}, \qquad f''(c) = 0 \implies \text{inconclusive.}$$ Fall back to the First Derivative Test when $f''(c) = 0$.

> [!question]- CS1F3. Inflection point $x$-coordinate for a general cubic polynomial $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$)
> $$x = -\frac{b}{3a}$$ obtained from $y'' = 6ax + 2b = 0$. When both extrema exist, this is also the exact midpoint $(x_{\max} + x_{\min})/2$.

> [!question]- CS1F4. Asymptote rules for a reduced rational function $f(x) = P(x)/Q(x)$ (vertical, horizontal, and slant)
> Vertical asymptotes at $Q(x) = 0$; horizontal asymptote $$y = \lim_{x \to \pm\infty} f(x)$$ when finite; slant asymptote $y = mx + b$ by polynomial long division when $\deg(P) = \deg(Q) + 1$.

> [!question]- CS1F5. Related-rates equations for a cylindrical tank (constant radius $r$) and a sphere ($dV/dt$ and $dS/dt$ in terms of $dV/dt$)
> Cylinder: $$V = \pi r^2 h \implies \frac{dV}{dt} = \pi r^2 \frac{dh}{dt}$$ Sphere: $$\frac{dV}{dt} = 4\pi r^2 \frac{dr}{dt}, \qquad \frac{dS}{dt} = 8\pi r \frac{dr}{dt} = \frac{2}{r}\frac{dV}{dt}$$

> [!question]- CS1F6. Volume and time-rate formula for water in a conical tank of top radius $R$ and total height $H$ at water depth $h$
> Using similar triangles $r/h = R/H$: $$V = \frac{1}{3}\pi\left(\frac{R}{H}\right)^2 h^3 \implies \frac{dV}{dt} = \pi\left(\frac{R}{H}\right)^2 h^2 \frac{dh}{dt}$$

> [!question]- CS1F7. Lamp-post shadow length $s$, shadow lengthening rate $ds/dt$, and shadow-tip speed $v_{\text{tip}}$ (lamp height $H$, person height $h$, distance $x$)
> $$s = \frac{h}{H - h}x, \qquad \frac{ds}{dt} = \frac{h}{H - h}\frac{dx}{dt}, \qquad v_{\text{tip}} = \frac{dx}{dt} + \frac{ds}{dt}$$

> [!question]- CS1F8. Right-triangle related-rates relation ($x^2 + y^2 = s^2$) and revolving lighthouse beam speed along a straight shore at distance $D$
> Right triangle: $$x\frac{dx}{dt} + y\frac{dy}{dt} = s\frac{ds}{dt}$$ Revolving beam ($x = D\tan\theta$, $\theta$ in rad): $$\frac{dx}{dt} = D\sec^2\theta\,\frac{d\theta}{dt}$$

> [!question]- CS1F9. Optimal proportions for a 3-sided rectangular fence along a wall (fixed area $A$) and an open box folded from an $a \times a$ square sheet
> Three-sided fence: $$x = 2y, \qquad L_{\min} = 2\sqrt{2A}$$ Open box from $a \times a$ sheet ($V(x) = x(a - 2x)^2$): optimal corner cut $$x = \frac{a}{6}$$

> [!question]- CS1F10. Minimum-surface-area proportions for fixed volume $V$: open vs. closed square-base box and open vs. closed cylinder
> Square-base box: open top $x^3 = 2V$ ($x = 2y$); closed $x^3 = V$ (cube). Cylinder: open top $h = r$; closed $h = 2r$ with $$r^3 = \frac{V}{2\pi}$$

> [!question]- CS1F11. Maximum-area rectangle inscribed in a semicircle ($R$) or ellipse ($a, b$), and maximum-volume cylinder inscribed in a sphere ($R$) or cone ($r, h$)
> Semicircle: $A_{\max} = R^2$ (width $R\sqrt{2}$, height $R/\sqrt{2}$). Ellipse: $A_{\max} = 2ab$. Cylinder in sphere: $$h = \frac{2R}{\sqrt{3}}, \quad V_c = \frac{1}{\sqrt{3}}V_{\text{sphere}}$$ Cylinder in cone: $$h_c = \frac{h}{3}, \quad r_c = \frac{2}{3}r, \quad V_c = \frac{4}{9}V_{\text{cone}}$$

> [!question]- CS1F12. Optimal depth-to-breadth ratios for strongest ($bd^2$) vs. stiffest ($bd^3$) beam from a circular log, and minimum-wire stake distance $x$ between posts $h_1, h_2$ spaced $a$ apart
> Beams from log ($b^2 + d^2 = D^2$): strongest gives $d = \sqrt{2}\,b$; stiffest gives $d = \sqrt{3}\,b$. Minimum wire between posts: $$x = \frac{a h_1}{h_1 + h_2}$$


## Problems with fresh numbers

### CS1P1

Consider the cubic curve $y = 1x^3 - 18.0x^2 + 8$.

> [!question]- Part 1. Find the coordinates $(x_{\min}, y_{\min})$ of the local minimum.
> **Hint**
>
> Solve $y' = 3ax^2 - 2bx = 0$ and pick the root where $y'' > 0$.
>
> **Work**
>
> $y' = 1(3x^2 - 6(6.0)x) = 3(1)x(x - 12.0) = 0$. At $x = 12.0$, $y'' > 0$, giving $y_{\min} = 1(12.0)^3 - 18.0(12.0)^2 + 8 = -856.00$.
>
> **Answer:** $x_min = 12.00$; $y_min = -856.00$

> [!question]- Part 2. Find the coordinates $(x_{\text{ip}}, y_{\text{ip}})$ of the point of inflection.
> **Hint**
>
> Set $y'' = 6ax - 2b = 0$, or use $x_{\text{ip}} = -(-b)/(3a)$.
>
> **Work**
>
> $y'' = 6(1)x - 2(18.0) = 0 \implies x_{\text{ip}} = 6.00$. Substituting into $y$ gives $y_{\text{ip}} = -424.00$.
>
> **Answer:** $x_ip = 6.000$; $y_ip = -424.00$

### CS1P2

Find the absolute extrema of $f(x) = 3x^3 - 5x^2 + 9$ on the closed interval $[-5, 5]$.

> [!question]- Part 1. Find the nonzero interior critical number $x_2$ inside $(-5, 5)$.
> **Hint**
>
> Differentiate $f'(x) = 3ax^2 - 2bx = x(3ax - 2b) = 0$.
>
> **Work**
>
> $f'(x) = 3(3)x^2 - 2(5)x = 0 \implies x_2 = \frac{2(5)}{3(3)} = 1.111$.
>
> **Answer:** $x_2 = 1.111$

> [!question]- Part 2. Find the absolute minimum value and absolute maximum value of $f(x)$ on $[-5, 5]$.
> **Hint**
>
> Evaluate $f(x)$ at $x = -L, 0, x_2, L$ and compare.
>
> **Work**
>
> $f(-5) = -491.00$, $f(0) = 9.00$, $f(1.111) = 6.942$, $f(5) = 259.00$. Thus $f_{\min} = -491.00$ and $f_{\max} = 259.00$.
>
> **Answer:** $f_min = -491.00$; $f_max = 259.00$

### CS1P3

A spherical balloon is inflated with air at a constant rate of $2.5\text{ ft}^3/\text{s}$. Consider the instant when its volume reaches $V = 130\text{ ft}^3$.

> [!question]- Part 1. Find the instantaneous radius $r$ of the balloon in ft.
> **Hint**
>
> Solve $V = \frac{4}{3}\pi r^3$ for $r$.
>
> **Work**
>
> $r = \left(\frac{3(130)}{4\pi}\right)^{1/3} = 3.143\text{ ft}$.
>
> **Answer:** $r = 3.143$ ft

> [!question]- Part 2. Find the rate of change of the surface area $dS/dt$ in $\text{ft}^2/\text{s}$.
> **Hint**
>
> Use $\frac{dS}{dt} = \frac{2}{r}\frac{dV}{dt}$.
>
> **Work**
>
> $\frac{dS}{dt} = \frac{2}{3.143}(2.5) = 1.591\text{ ft}^2/\text{s}$.
>
> **Answer:** $dS/dt = 1.591$ ft^2/s

### CS1P4

Water drains out of an inverted conical funnel of top radius $R = 4.5\text{ in}$ and total height $H = 10\text{ in}$ at a constant rate of $2.0\text{ in}^3/\text{s}$. Consider the instant when the water surface is $2.5\text{ in}$ below the top rim.

> [!question]- Part 1. Find the water depth $h$ measured upward from the bottom vertex in inches.
> **Hint**
>
> Subtract the empty distance from the total funnel height: $h = H - d_{\text{top}}$.
>
> **Work**
>
> $h = 10 - 2.5 = 7.5\text{ in}$.
>
> **Answer:** $h = 7.500$ in

> [!question]- Part 2. Find the rate of change of the water level $dh/dt$ (include the negative sign for dropping) in $\text{in/s}$.
> **Hint**
>
> From $r/h = R/H$, differentiate $V = \frac{1}{3}\pi(R/H)^2 h^3$ with $dV/dt = -Q_{\text{out}}$.
>
> **Work**
>
> $\frac{dh}{dt} = \frac{-2.0}{\pi(4.5/10)^2(7.5)^2} = -0.0559\text{ in/s}$.
>
> **Answer:** $dh/dt = -0.05589$ in/s

### CS1P5

A helicopter rises vertically at $8.0\text{ m/s}$. When it is $110\text{ m}$ above the ground, a jeep passes directly beneath it at a constant $65\text{ km/h}$ along a straight level road.

> [!question]- Part 1. Find the straight-line distance $s$ between the helicopter and the jeep $3\text{ s}$ later, in meters.
> **Hint**
>
> Convert the jeep speed to $\text{m/s}$, compute $x = v_x t$ and $h = h_0 + v_h t$, then use $s = \sqrt{x^2 + h^2}$.
>
> **Work**
>
> $v_x = 65/3.6 = 18.056\text{ m/s}$, $x = 54.167\text{ m}$, $h = 110 + (8.0)(3) = 134.00\text{ m}$, so $s = \sqrt{54.167^2 + 134.00^2} = 144.53\text{ m}$.
>
> **Answer:** $s = 144.53$ m

> [!question]- Part 2. Find the rate $ds/dt$ at which the distance between them is changing at $t = 3\text{ s}$, in $\text{m/s}$.
> **Hint**
>
> Differentiate $s^2 = x^2 + h^2$ to get $ds/dt = (x v_x + h v_h)/s$.
>
> **Work**
>
> $\frac{ds}{dt} = \frac{(54.167)(18.056) + (134.00)(8.0)}{144.53} = 14.18\text{ m/s}$.
>
> **Answer:** $ds/dt = 14.18$ m/s

### CS1P6

A lighthouse located $D = 375\text{ ft}$ offshore from a straight shoreline revolves at $0.40\text{ rev/s}$.

> [!question]- Part 1. Convert the rotational rate to angular speed $d\theta/dt$ in $\text{rad/s}$.
> **Hint**
>
> Multiply revolutions per second by $2\pi$.
>
> **Work**
>
> $\frac{d\theta}{dt} = 2\pi(0.40) = 2.513\text{ rad/s}$.
>
> **Answer:** $dtheta/dt = 2.513$ rad/s

> [!question]- Part 2. Find how fast the light beam moves along the shore ($dx/dt$) at a point $x = 100\text{ ft}$ from the nearest shore point, in $\text{ft/s}$.
> **Hint**
>
> Differentiate $x = D\tan\theta$ to get $dx/dt = D\sec^2\theta\,(d\theta/dt)$ with $\sec^2\theta = 1 + (x/D)^2$.
>
> **Work**
>
> $\sec^2\theta = 1 + (100/375)^2 = 1.0711$, so $\frac{dx}{dt} = (375)(1.0711)(2.513) = 1,009.50\text{ ft/s}$.
>
> **Answer:** $dx/dt = 1,009.50$ ft/s

### CS1P7

A storage tank of total volume $V = 3000\text{ ft}^3$ consists of a right circular cylindrical body of length $L$ and two hemispherical ends of radius $r$. Fabricating the hemispherical ends costs $2.5$ times as much per square foot as the cylindrical wall.

> [!question]- Part 1. Find the radius $r$ that minimizes total fabrication cost, in ft.
> **Hint**
>
> Eliminate $L = \frac{V}{\pi r^2} - \frac{4}{3}r$ into $C(r) \propto 2\pi r L + k_{\text{end}}(4\pi r^2)$ and set $C'(r) = 0$.
>
> **Work**
>
> $r^3 = \frac{3V}{4\pi(3k_{\text{end}} - 2)} = \frac{3(3000)}{4\pi(3(2.5) - 2)}$, giving $r = 5.069\text{ ft}$.
>
> **Answer:** $r = 5.069$ ft

> [!question]- Part 2. Find the optimal cylindrical body length $L$ in ft.
> **Hint**
>
> Substitute the optimal $r$ back into $L = \frac{V}{\pi r^2} - \frac{4}{3}r$ (or use $L = 4(k_{\text{end}} - 1)r$).
>
> **Work**
>
> $L = \frac{3000}{\pi(5.069)^2} - \frac{4}{3}(5.069) = 30.41\text{ ft}$.
>
> **Answer:** $L = 30.41$ ft

### CS1P8

The hourly fuel cost for a locomotive is proportional to the square of its speed $v$ and equals PHP $50/\text{h}$ at $v = 20\text{ mph}$. Other fixed operating costs are PHP $300/\text{h}$ regardless of speed.

> [!question]- Part 1. Find the speed $v$ that minimizes operating cost per mile, in mph.
> **Hint**
>
> Find $k = C_{f0}/v_0^2$, divide hourly cost $kv^2 + F$ by $v$ to get $C_{\text{mi}}(v) = kv + F/v$, and set $C_{\text{mi}}'(v) = 0$.
>
> **Work**
>
> $k = 50/20^2 = 0.1250$. Setting $C_{\text{mi}}'(v) = k - F/v^2 = 0$ gives $v = \sqrt{300/0.1250} = 48.99\text{ mph}$.
>
> **Answer:** $v = 48.99$ mph

> [!question]- Part 2. Find the minimum operating cost per mile in PHP/mi.
> **Hint**
>
> Substitute $v_{\text{opt}}$ back into $C_{\text{mi}}(v) = kv + F/v$.
>
> **Work**
>
> $C_{\min} = (0.1250)(48.99) + \frac{300}{48.99} = 12.25\text{ PHP/mi}$.
>
> **Answer:** $C_min = 12.25$ PHP/mi


## Terms

> [!question]- CS1T1. Critical number and critical point
> A critical number is a value $c$ in the domain of $f$ where $f'(c) = 0$ or $f'(c)$ does not exist; $(c, f(c))$ is the critical point. Points outside the domain (such as vertical asymptotes) are excluded.

> [!question]- CS1T2. Local (relative) extremum vs. absolute (global) extremum
> A local extremum is the highest or lowest value of $f(x)$ on some open interval around $c$; an absolute extremum is the largest or smallest value of $f(x)$ over the entire domain or closed interval.

> [!question]- CS1T3. Closed Interval Method
> For a continuous function $f$ on $[a, b]$, evaluate $f$ at every interior critical number in $(a, b)$ and at both endpoints $a$ and $b$; the largest result is the absolute maximum and the smallest is the absolute minimum.

> [!question]- CS1T4. Monotonicity (strictly increasing and strictly decreasing)
> A function is strictly increasing on an open interval $I$ where $f'(x) > 0$, and strictly decreasing on $I$ where $f'(x) < 0$.

> [!question]- CS1T5. Concave upward vs. concave downward
> A curve is concave upward where $f''(x) > 0$ (the graph lies above its tangent lines) and concave downward where $f''(x) < 0$ (the graph lies below its tangent lines).

> [!question]- CS1T6. Point of inflection
> A point $(c, f(c))$ on a continuous curve where concavity changes sign (from concave up to concave down, or vice versa), occurring only where $f''(c) = 0$ or $f''(c)$ does not exist and $f''$ reverses sign.

> [!question]- CS1T7. Vertical, horizontal, and slant (oblique) asymptotes
> Lines approached by a curve: vertical $x = a$ where $f(x) \to \pm\infty$, horizontal $y = L$ where $f(x) \to L$ as $x \to \pm\infty$, and slant $y = mx + b$ for rational functions when numerator degree exceeds denominator degree by $1$.

> [!question]- CS1T8. Related rates (time-rates)
> Coupled instantaneous rates of change ($dx/dt, dy/dt, \dots$) obtained by differentiating a geometric or physical constraint equation implicitly with respect to time $t$ via the chain rule.

> [!question]- CS1T9. Objective function and constraint equation
> In optimization, the objective function $Q$ is the quantity to maximize or minimize, while the constraint equation links the variables so $Q$ can be reduced to a single independent variable.

> [!question]- CS1T10. Elimination by comparison (implicit optimization)
> An optimization method that differentiates both the objective ($dQ/dx = 0$) and the constraint implicitly with respect to $x$, equates the resulting expressions for $dy/dx$, and avoids introducing square roots.


## Theory check

> [!question]- CS1C1. Why is $x = 0$ NOT a critical number of $y = x + 1/x$, even though $y' = 1 - 1/x^2$ is undefined at $x = 0$?
> A critical number must lie in the domain of $f$. Because $y = x + 1/x$ has a vertical asymptote at $x = 0$ and $f(0)$ is undefined, $0$ is not a critical number (though it still divides the sign chart).

> [!question]- CS1C2. If $f'(c) = 0$ and $f''(c) = 0$, can you conclude that $(c, f(c))$ is a point of inflection?
> No. $f''(c) = 0$ makes the Second Derivative Test inconclusive and does not guarantee a concavity reversal. For example, $f(x) = x^4$ has $f'(0) = f''(0) = 0$, yet $(0, 0)$ is a local minimum because $f''(x) = 12x^2 > 0$ on both sides.

> [!question]- CS1C3. Can a graph cross a vertical asymptote? Can it cross a horizontal or slant asymptote?
> A graph can never cross a vertical asymptote because $x = a$ is outside its domain. It can cross a horizontal or slant asymptote at finite $x$ (for example, $y = \sin(x)/x$ crosses $y = 0$ infinitely often).

> [!question]- CS1C4. Why is substituting a snapshot length (such as $x = 6\text{ m}$ for a sliding ladder) before differentiating wrong in related rates?
> Substituting a time-varying quantity before taking $d/dt$ freezes it as a constant and forces its derivative to zero. Only true geometric constants (like ladder length $L$) may be substituted early.

> [!question]- CS1C5. In the lamp-post shadow problem, how does shadow lengthening rate differ from shadow-tip speed, and do they depend on the walker's current distance $x$?
> Shadow lengthening rate is $ds/dt = \frac{h}{H - h}\frac{dx}{dt}$, while shadow-tip speed relative to the lamp post is $dx/dt + ds/dt$. For constant walking speed $dx/dt$, neither rate depends on the current distance $x$.

> [!question]- CS1C6. When water drains from an $8\text{ in}$ deep inverted conical funnel and the surface is $2\text{ in}$ from the top rim, what value of $h$ enters $dV/dt = \pi(R/H)^2 h^2 (dh/dt)$?
> Use $h = 8 - 2 = 6\text{ in}$, because $h$ in the cone volume formula $V = \frac{1}{3}\pi r^2 h$ is measured upward from the bottom vertex, not downward from the top rim.

> [!question]- CS1C7. In the circular-lake problem (row at $3\text{ mph}$, jog at $6\text{ mph}$), why does setting $T'(\theta) = 0$ fail to give the shortest travel time?
> Solving $T'(\theta) = 0$ yields $\theta = 30^\circ$, where $T''(30^\circ) < 0$, which is a local maximum of travel time rather than a minimum. Checking the endpoints $\theta \in [0, 90^\circ]$ shows $\theta = 90^\circ$ (jogging the whole shore) gives the minimum time.

> [!question]- CS1C8. How does maximizing beam flexural strength differ from maximizing beam stiffness when cutting a rectangular beam from a circular log of diameter $D$?
> Strength is proportional to $bd^2$ (giving $d = \sqrt{2}\,b$), whereas stiffness is proportional to $bd^3$ (giving $d = \sqrt{3}\,b$). Weighting depth to the third power favors a taller, narrower cross-section.
