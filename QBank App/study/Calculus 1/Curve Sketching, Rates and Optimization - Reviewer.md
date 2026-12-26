---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-curve-sketching-rates-and
board-subject: MESL
tags:
  - calculus-1
  - differential-calculus
  - curve-sketching
  - related-rates
  - optimization
  - reviewer
---

# Curve Sketching, Rates and Optimization - Reviewer

> [!abstract] What this lesson asks for
> - Critical numbers, local extrema, and inflection points via the First and Second Derivative Tests.
> - Absolute extrema on a closed interval $[a, b]$ with the Closed Interval Method.
> - Curve tracing from domain, intercepts, symmetry, asymptotes, and derivative sign charts.
> - Related rates for tanks, cones, spheres, shadows, right triangles, and revolving beams.
> - Optimization of fences, boxes, cylinders, inscribed shapes, cost per mile, beams, shortest distance, and wire paths.

Full treatment, derivations, and every worked step: [[Curve Sketching, Rates and Optimization]].

## 1. Terms

- **Critical number ($c$):** A value in the domain of $f$ where $f'(c) = 0$ or $f'(c)$ does not exist. The point $(c, f(c))$ is a critical point; vertical asymptotes are excluded.
- **Local extremum:** A point $(c, f(c))$ that is highest (local max) or lowest (local min) on some open interval around $c$.
- **Absolute extremum:** The largest or smallest value of $f(x)$ over its full domain or closed interval $[a, b]$.
- **Closed Interval Method:** A continuous function on $[a, b]$ attains its global extrema at an interior critical number or an endpoint ($a$ or $b$).
- **Concavity:** Concave up where $f''(x) > 0$ (tangent below curve); concave down where $f''(x) < 0$ (tangent above curve).
- **Point of inflection:** A point where concavity changes sign across $x = c$ (usually $f''(c) = 0$ or DNE).
- **Asymptote:** A line approached by the curve: vertical ($x = a$), horizontal ($y = L$), or slant ($y = mx + b$ when numerator degree exceeds denominator degree by $1$).
- **Related rates:** Coupled rates found by differentiating a geometric or physical equation implicitly with respect to time $t$.
- **Objective and constraint:** The objective is maximized or minimized; the constraint reduces it to one variable.

![[c1-4-01-extrema-first-derivative-test.png|420]]
*First Derivative Test, endpoint global maximum, and cusp local minimum. Reading pack Figure 1.*

## 2. Formulas

### Derivative tests, inflection, and asymptotes

*(Capote & Mandawe pp. 181 to 182)*

- **First Derivative Test:** $f'$ changes $+ \to -$ at $c$: max; $- \to +$: min.
- **Second Derivative Test** ($f'(c) = 0$): $f''(c) < 0$: max; $f''(c) > 0$: min; $f''(c) = 0$: inconclusive.
- **Cubic inflection** ($ax^3 + bx^2 + cx + d$): $x = -b/(3a)$.
- **Asymptotes** ($P(x)/Q(x)$ reduced): vertical at $Q(x) = 0$; horizontal $y = \lim_{x \to \pm\infty} f(x)$; slant by long division if $\deg(P) = \deg(Q) + 1$.

![[c1-4-02-concavity-inflection-second-deriv-test.png|420]]
*Concavity regions of $y = x^3 - 3x^2 + 6$ and failure cases where $f'(0) = f''(0) = 0$. Reading pack Figure 2.*

### Related rates

*(Capote & Mandawe pp. 183 to 184)*

- **Cylinder** ($r$ constant): $V = \pi r^2 h \implies \dfrac{dV}{dt} = \pi r^2\dfrac{dh}{dt}$.
- **Sphere:** $V = \dfrac{4}{3}\pi r^3$, $S = 4\pi r^2 \implies \dfrac{dV}{dt} = 4\pi r^2\dfrac{dr}{dt}$, $\dfrac{dS}{dt} = \dfrac{2}{r}\dfrac{dV}{dt}$.
- **Cone** ($r/h = R/H$): $V = \dfrac{1}{3}\pi\left(\dfrac{R}{H}\right)^2 h^3 \implies \dfrac{dV}{dt} = \pi\left(\dfrac{R}{H}\right)^2 h^2 \dfrac{dh}{dt}$.
- **Shadow** (lamp $H$, person $h$, distance $x$, shadow $s$): $$s = \frac{h}{H - h}x, \qquad \frac{ds}{dt} = \frac{h}{H - h}\frac{dx}{dt}, \qquad v_{\text{tip}} = \frac{dx}{dt} + \frac{ds}{dt}$$
- **Right triangle:** $x^2 + y^2 = s^2 \implies x\dfrac{dx}{dt} + y\dfrac{dy}{dt} = s\dfrac{ds}{dt}$.
- **Revolving beam** (distance $D$, $\theta$ in rad): $x = D\tan\theta \implies \dfrac{dx}{dt} = D\sec^2\theta,\dfrac{d\theta}{dt}$.

![[c1-4-04-related-rates-conical-and-shadow.png|420]]
*Similar-triangle setups for a conical vessel and a lamp-post shadow. Reading pack Figure 4.*

### High-frequency optimization proportions

*(Capote & Mandawe pp. 184 to 194)*

- **3-sided fence** (area $A$): $x = 2y$, $L_{\min} = 2\sqrt{2A}$.
- **Open box from $a \times a$ sheet:** $V(x) = x(a - 2x)^2$, cut $x = a/6$.
- **Square-base box** (fixed $V$): open $x^3 = 2V$; closed $x^3 = V$.
- **Cylinder** (fixed $V$): open $h = r$; closed $h = 2r$ ($r^3 = V/(2\pi)$).
- **Rectangle in semicircle** ($R$): $A_{\max} = R^2$ (width $R\sqrt{2}$, height $R/\sqrt{2}$).
- **Rectangle in ellipse** ($\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$): $A_{\max} = 2ab$.
- **Cylinder in sphere** ($R$): $h = \dfrac{2R}{\sqrt{3}}$, $V_c = \dfrac{1}{\sqrt{3}}V_{\text{sphere}}$.
- **Cylinder in cone** ($r, h$): $h_c = \dfrac{h}{3}$, $r_c = \dfrac{2}{3}r$, $V_c = \dfrac{4}{9}V_{\text{cone}}$.
- **Cone in sphere** ($R$), max volume or lateral area: $y = \dfrac{4}{3}R$.[^1]
- **Beam from log** ($D$): max strength ($bd^2$), $d = \sqrt{2},b$; max stiffness ($bd^3$), $d = \sqrt{3},b$.
- **Minimum wire between posts** ($h_1, h_2$ spaced $a$): $x = \dfrac{a h_1}{h_1 + h_2}$.
- **Shortest rod around $90^\circ$ corner** ($a, b$): $L^{2/3} = a^{2/3} + b^{2/3}$.
- **Maximum viewing angle** ($h_1, h_2$ above eye): $x = \sqrt{h_1 h_2}$.

![[c1-4-06-optimization-geometry-inscribed.png|420]]
*Open-top box, rectangle in an ellipse, and cylinder in a sphere. Reading pack Figure 6.*

![[c1-4-07-optimization-cost-beam-snell.png|420]]
*Cost per mile curve, stiffest beam ($d = \sqrt{3},b$), and minimum wire path. Reading pack Figure 7.*

## 3. Worked answers

**1. Closed-interval extrema** *(DAY 10 Lecture #23)* $f(x) = 5x^3 - 2x^2 + 1$ on $[-2, 2]$.[^2] $f'(x) = 15x^2 - 4x = 0 \implies x = 0,; \frac{4}{15}$. $f(-2) = -47,; f(0) = 1,; f(\frac{4}{15}) = \frac{643}{675} \approx 0.9526,; f(2) = 33$. $$\boxed{\text{Abs min} = -47,\quad \text{Abs max} = 33}$$

**2. Extrema and inflection** *(Capote & Mandawe pp. 181 to 182)* $y = x^3 - 3x^2 + 6$.[^3] $y' = 3x^2 - 6x = 0 \implies x = 0,; 2$; $y'' = 6x - 6$. $x = 0$: $y = 6$, $y'' = -6$ (max). $x = 2$: $y = 2$, $y'' = 6$ (min). $y'' = 0 \implies x = 1$, $y(1) = 4$ (sign flips $- \to +$). $$\boxed{\text{Max } (0, 6),\quad \text{Min } (2, 2),\quad \text{Inflection } (1, 4)}$$

**3. Conical funnel draining** *(DAY 11 Lecture #21)* $R = 4\text{ in}$, $H = 8\text{ in}$, $dV/dt = -1\text{ in}^3/\text{s}$, $h = 8 - 2 = 6\text{ in}$. $r/h = 1/2 \implies V = \frac{\pi}{12}h^3 \implies \frac{dV}{dt} = \frac{\pi}{4}h^2\frac{dh}{dt}$. $-1 = \frac{\pi}{4}(36)\frac{dh}{dt} = 9\pi\frac{dh}{dt}$. $$\boxed{\frac{dh}{dt} = -\frac{1}{9\pi} \approx -0.0354\text{ in/s}}$$

**4. Lamp-post shadow** *(DAY 11 Lecture #16)* $H = 6\text{ m}$, $h = 1.2\text{ m}$, $dx/dt = 0.9\text{ m/s}$. $s = \frac{1.2}{6 - 1.2}x = 0.25x \implies \frac{ds}{dt} = 0.25(0.9) = 0.225\text{ m/s}$. $v_{\text{tip}} = 0.9 + 0.225 = 1.125\text{ m/s}$. $$\boxed{\frac{ds}{dt} = 0.225\text{ m/s},\quad v_{\text{tip}} = 1.125\text{ m/s}}$$

**5. Boat pulled to wharf** *(DAY 11 Take-Home #64)* $y = 4.2\text{ m}$, $s = 7\text{ m}$, $ds/dt = -0.30\text{ m/s}$. $x = \sqrt{7^2 - 4.2^2} = 5.6\text{ m}$. $5.6\frac{dx}{dt} = 7(-0.30)$. $$\boxed{\frac{dx}{dt} = -0.375\text{ m/s}}$$

**6. Rectangle in ellipse** *(DAY 11 Take-Home #13)* $4x^2 + 9y^2 = 36 \implies \frac{x^2}{9} + \frac{y^2}{4} = 1$ ($a = 3, b = 2$). $A_{\max} = 2ab = 2(3)(2)$. $$\boxed{A_{\max} = 12\text{ sq. units}}$$

**7. Locomotive cost per mile** *(DAY 11 Take-Home #19)* Fuel $v^2/25$ PHP/h; fixed $100$ PHP/h. $C_{\text{mi}} = \frac{v}{25} + \frac{100}{v} \implies C'_{\text{mi}} = \frac{1}{25} - \frac{100}{v^2} = 0 \implies v^2 = 2500$. $$\boxed{v = 50\text{ mph}\quad (C_{\min} = \text{PHP } 4/\text{mi})}$$

**8. Shortest distance to parabola** *(DAY 11 Take-Home #29)* Point $(6, 0)$, curve $y^2 = 8x$. $D^2 = (x - 6)^2 + 8x = x^2 - 4x + 36$. $(D^2)' = 2x - 4 = 0 \implies x = 2 \implies D^2 = 32$. $$\boxed{D_{\min} = 4\sqrt{2} \approx 5.657\text{ units}}$$

## 4. Traps

- **Snapshot values before differentiating:** Differentiate symbolically with respect to $t$ first; substitute only true constants beforehand.
- **Cone depth from rim:** Measure $h$ from the vertex ($2\text{ in}$ from top of an $8\text{ in}$ cone means $h = 6\text{ in}$).
- **Shadow rate vs. tip speed:** Lengthening is $ds/dt$; tip speed is $dx/dt + ds/dt$.
- **Revolutions vs. radians:** Multiply `rev/s` by $2\pi$ (divide `rpm` by $60$) before using $\sec^2\theta,(d\theta/dt)$.
- **Inflection and Second Derivative Test:** $f''(c) = 0$ requires a sign change for inflection ($y = x^4$ has a minimum at $0$) and makes the Second Derivative Test inconclusive.
- **Undefined points:** Vertical asymptotes are outside the domain and are not critical numbers.
- **Skipping endpoints or $Q''$:** Global extrema can sit at endpoints, and stationary points can be maxima instead of minima.
- **Shortcut mix-ups:** Open box uses $x^3 = 2V$ (closed $x^3 = V$); strongest beam uses $bd^2$ ($d = \sqrt{2},b$), stiffest uses $bd^3$ ($d = \sqrt{3},b$).
- **Hourly cost vs. cost per mile:** Divide hourly cost by speed $v$ before differentiating.
- **Mixed units:** Convert `km/h` to `m/s` and inches to feet before substituting.

[^1]: Capote & Mandawe p. 194 item #37 prints $y = \frac{5}{4}R$ for maximum cone lateral area in a sphere; exact differentiation gives $y = \frac{4}{3}R$.

[^2]: DAY 10 Lecture #23 prints $(-2, 2)$ while listing $-47$ and $33$ (values at $x = -2, 2$); the problem treats the interval as closed $[-2, 2]$.

[^3]: Capote & Mandawe p. 181 prints $y = x^3 - 3x + 6$ in the stem, then solves $y = x^3 - 3x^2 + 6$.
