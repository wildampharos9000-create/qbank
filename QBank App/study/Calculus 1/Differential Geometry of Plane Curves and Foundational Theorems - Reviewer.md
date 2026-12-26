---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-differential-geometry-of-plane
board-subject: MESL
tags:
  - calculus-1
  - differential-calculus
  - differential-geometry
  - curvature
  - mean-value-theorem
  - reviewer
---

# Differential Geometry of Plane Curves and Foundational Theorems - Reviewer

> [!abstract] What this lesson asks for
> - Tangent and normal line equations for explicit, implicit, prescribed-slope, and external-point problems.
> - Tangency conditions between two curves ($f_1 = f_2$ and $f_1' = f_2'$).
> - Lengths of the subtangent $S_T$, subnormal $S_N$, tangent segment $L_T$, and normal segment $L_N$.
> - Acute angle of intersection with an axis or between two curves, plus orthogonality ($m_1 m_2 = -1$).
> - Curvature $\kappa$, radius of curvature $R$ (Cartesian, parametric, polar), center of curvature $(a, b)$, and osculating circle.
> - Evolutes, involutes, and envelopes of one-parameter curve families.
> - Extreme Value Theorem, Fermat's Theorem, Rolle's Theorem, Lagrange's MVT, and Cauchy's MVT.

Full treatment, derivations, and all worked steps: [[Differential Geometry of Plane Curves and Foundational Theorems]].

## 1. Terms

- **Tangent line:** The straight line through $P_1(x_1, y_1)$ on a smooth curve with slope $m_t = dy/dx$ evaluated at $P_1$.
- **Normal line:** The straight line through $P_1(x_1, y_1)$ perpendicular to the tangent line, with slope $m_n = -1/m_t$ ($m_t \neq 0$).
- **Subtangent ($S_T$):** The projection of the tangent segment $TP$ onto the $x$-axis, where $T$ is the $x$-intercept of the tangent line.
- **Subnormal ($S_N$):** The projection of the normal segment $PN$ onto the $x$-axis, where $N$ is the $x$-intercept of the normal line.
- **Angle of intersection ($\phi$):** The acute angle ($0^\circ \le \phi \le 90^\circ$) between the tangent lines of two curves at a common intersection point.
- **Orthogonal curves:** Two curves that intersect at $90^\circ$ ($m_1 m_2 = -1$, or one horizontal and one vertical tangent).
- **Curvature ($\kappa$):** The magnitude $|d\phi/ds|$ of the rate of change of the tangent inclination angle $\phi$ with respect to arc length $s$ (in $\text{m}^{-1}$ or $\text{rad/m}$).
- **Radius of curvature ($R$):** The reciprocal $1/\kappa$ for $\kappa \neq 0$ (units of length). For a straight line, $\kappa = 0$ and $R = \infty$.
- **Center of curvature $C(a, b)$ and osculating circle:** The point located distance $R$ from $P$ along the inward normal toward the concave side, and the circle centered at $C$ with radius $R$.
- **Evolute and involute:** The evolute is the locus of centers of curvature $(a, b)$ of a curve $C$, equal to the envelope of all normals to $C$. If $E$ is the evolute of $C$, then $C$ is an involute of $E$ (traced by the end of a taut string unwinding from $E$).
- **Envelope:** A curve tangent to every member of a one-parameter family $F(x, y, c) = 0$. In optics, the envelope of reflected or refracted rays is a caustic.
- **Foundational theorems:** EVT guarantees global extrema for continuous $f$ on closed $[a, b]$. Fermat gives $f'(c) = 0$ at an interior differentiable local extremum. Rolle requires continuous $[a, b]$, differentiable $(a, b)$, and $f(a) = f(b)$ to guarantee $f'(c) = 0$. Lagrange's MVT drops $f(a) = f(b)$ to match the secant slope. Cauchy's MVT compares two functions $f$ and $g$ with $g'(x) \neq 0$ on $(a, b)$.

![[c1-3-01-tangent-normal-subtangent-subnormal.png|420]]
*Geometry of the tangent segment $TP$, normal segment $PN$, subtangent $TM$, and subnormal $MN$ at $P(x_1, y_1)$. Reading pack Figure 1.*

## 2. Formulas

### Tangents, normals, subtangent, and subnormal

*(Capote & Mandawe pp. 173 to 174)*

$$y - y_1 = m_t(x - x_1), \qquad y - y_1 = -\frac{1}{m_t}(x - x_1) \quad (m_t \neq 0)$$

- Horizontal tangent ($m_t = 0$): tangent $y = y_1$, normal $x = x_1$. Vertical tangent ($dx/dy = 0$): tangent $x = x_1$, normal $y = y_1$.
- External point $P_0(x_0, y_0)$: set unknown contact point $Q(a, f(a))$ and solve $\dfrac{f(a) - y_0}{a - x_0} = f'(a)$ for $a$.
- Tangency of two curves at $x_0$: $f_1(x_0) = f_2(x_0)$ and $f_1'(x_0) = f_2'(x_0)$.

$$S_T = \left|\frac{y_1}{m_t}\right|, \qquad S_N = |m_t y_1|, \qquad S_T \cdot S_N = y_1^2$$ $$L_T = \sqrt{S_T^2 + y_1^2} = \left|\frac{y_1}{m_t}\right|\sqrt{1 + m_t^2}, \qquad L_N = \sqrt{S_N^2 + y_1^2} = |y_1|\sqrt{1 + m_t^2}$$

- Polar forms ($r = f(\theta)$): polar subtangent $= \dfrac{r^2}{dr/d\theta}$; polar subnormal $= \dfrac{dr}{d\theta}$.
- Parabola $y^2 = 4px$: constant subnormal $S_N = 2p$ (half the latus rectum).

### Angle of intersection

$$\tan\phi = \left|\frac{m_1 - m_2}{1 + m_1 m_2}\right| \quad (0^\circ \le \phi \le 90^\circ)$$

- Angle with the $x$-axis at an $x$-intercept: $\tan\theta = |f'(x_{\text{int}})|$.
- Tangent curves: $m_1 = m_2$. Orthogonal curves: $m_1 m_2 = -1$.

![[c1-3-02-angle-of-intersection.png|420]]
*Acute angle of intersection $\phi \approx 36.87^\circ$ between $y = x^2$ and $y^2 = x$ at $(1, 1)$, and orthogonal intersection at $(2, 1)$. Reading pack Figure 2.*

### Curvature, radius of curvature, and circle of curvature

*(Capote & Mandawe pp. 174 to 176)*

| Form | Curvature $\kappa$ | Radius of curvature $R = 1/\kappa$ |
| :---- | :---- | :---- |
| Cartesian $y = f(x)$ | $\dfrac{\lvert y'' \rvert}{\left[1 + (y')^2\right]^{3/2}}$ | $\dfrac{\left[1 + (y')^2\right]^{3/2}}{\lvert y'' \rvert}$ |
| Parametric $x(t), y(t)$ | $\dfrac{\lvert \dot{x}\ddot{y} - \dot{y}\ddot{x} \rvert}{\left[(\dot{x})^2 + (\dot{y})^2\right]^{3/2}}$ | $\dfrac{\left[(\dot{x})^2 + (\dot{y})^2\right]^{3/2}}{\lvert \dot{x}\ddot{y} - \dot{y}\ddot{x} \rvert}$ |
| Polar $r = f(\theta)$ | $\dfrac{\left\lvert r^2 + 2(r')^2 - r r'' \right\rvert}{\left[r^2 + (r')^2\right]^{3/2}}$ | $\dfrac{\left[r^2 + (r')^2\right]^{3/2}}{\left\lvert r^2 + 2(r')^2 - r r'' \right\rvert}$ |

- For vertical tangents in Cartesian form, swap $x$ and $y$ using $x = g(y)$.
- Vertex shortcuts: parabola $y^2 = 4px$ has $R = 2p$; ellipse $x^2/a^2 + y^2/b^2 = 1$ has $R = b^2/a$ at $(\pm a, 0)$ and $R = a^2/b$ at $(0, \pm b)$.

$$a = x - \frac{y'\left[1 + (y')^2\right]}{y''}, \qquad b = y + \frac{1 + (y')^2}{y''}, \qquad (X - a)^2 + (Y - b)^2 = R^2$$

![[c1-3-03-curvature-osculating-circle.png|420]]
*Osculating circle of $4x - y^2 = 0$ at $P(1, 2)$, centered at $C(5, -2)$ with $R = 4\sqrt{2}$, versus the vertex circle ($R_0 = 2$). Reading pack Figure 3.*

### Evolutes, involutes, and envelopes

- Evolute: locus of $(a, b)$ obtained by eliminating $x$ or $t$; arc length change equals $|R_2 - R_1|$.
- Classic pairs: parabola $y^2 = 4px \to 27p,b^2 = 4(a - 2p)^3$; ellipse $x^2/A^2 + y^2/B^2 = 1 \to (Aa)^{2/3} + (Bb)^{2/3} = (A^2 - B^2)^{2/3}$; circle $\to$ its center point.
- Envelope of $F(x, y, c) = 0$: eliminate $c$ between $F(x, y, c) = 0$ and $\dfrac{\partial F}{\partial c}(x, y, c) = 0$.

![[c1-3-04-evolute-involute-envelope.png|420]]
*Astroid formed as the evolute of an ellipse and as the envelope of a sliding rod of length $L$. Reading pack Figure 4.*

### Foundational theorems

*(On continuous $[a, b]$ and differentiable $(a, b)$)*

- **Rolle:** if $f(a) = f(b)$, then $\exists c \in (a, b)$ with $f'(c) = 0$.
- **Lagrange MVT:** $\exists c \in (a, b)$ with $f'(c) = \dfrac{f(b) - f(a)}{b - a}$.
- **Cauchy MVT:** if $g'(x) \neq 0$ on $(a, b)$, then $\exists c \in (a, b)$ with $\dfrac{f'(c)}{g'(c)} = \dfrac{f(b) - f(a)}{g(b) - g(a)}$.

![[c1-3-05-rolle-and-mvt.png|420]]
*Rolle's Theorem horizontal tangent when $f(a) = f(b)$, and Lagrange MVT tangent parallel to the secant line. Reading pack Figure 5.*

## 3. Worked answers

**1. Tangent and normal to $y^2 = 5x - 1$ at $(1, -2)$** *(DAY 11 Lec #3)*

- Check: $(-2)^2 = 4 = 5(1) - 1$, point lies on curve.
- $2y,y' = 5 \implies m_t = \dfrac{5}{2(-2)} = -\dfrac{5}{4}$, $m_n = \dfrac{4}{5}$.
- Tangent: $y + 2 = -\dfrac{5}{4}(x - 1) \implies \boxed{5x + 4y + 3 = 0}$.
- Normal: $y + 2 = \dfrac{4}{5}(x - 1) \implies \boxed{4x - 5y - 14 = 0}$.

**2. Normal to $y = x^5 - x^4 + 1$ at $x = 2$** *(DAY 11 TH #68)*[^1]

- $y_1 = 2^5 - 2^4 + 1 = 17$.
- $y' = 5x^4 - 4x^3 \implies m_t = 5(16) - 4(8) = 48 \implies m_n = -\dfrac{1}{48}$.
- Normal: $\boxed{y - 17 = -\dfrac{1}{48}(x - 2)}$.

**3. Tangency constant $C$ for $y_1 = 4x + 3$ and $y_2 = x^2 + C$** *(DAY 11 Lec #1)*

- $y_1' = y_2' \implies 4 = 2x \implies x = 2$.
- $y_1(2) = 11 \implies 11 = 2^2 + C \implies \boxed{C = 7}$.

**4. Tangents from external point $P_0(3, 1)$ to $xy = 4$**

- Check: $3(1) = 3 \neq 4$, external point; let contact point be $(a, 4/a)$.
- $\dfrac{4/a - 1}{a - 3} = -\dfrac{4}{a^2} \implies a^2 - 8a + 12 = 0 \implies a = 2,; 6$.
- At $(2, 2)$, $m_t = -1$: $\boxed{x + y - 4 = 0}$.
- At $(6, 2/3)$, $m_t = -1/9$: $\boxed{x + 9y - 12 = 0}$.

**5. Segment lengths for $y = x^2/4$ at $(4, 4)$**

- $y' = x/2 \implies m_t = 2$.
- $S_T = |4/2| = \boxed{2\text{ units}}$, $S_N = |2(4)| = \boxed{8\text{ units}}$ (check: $2 \cdot 8 = 16 = 4^2$).
- $L_T = \sqrt{2^2 + 4^2} = \boxed{2\sqrt{5} \approx 4.472\text{ units}}$, $L_N = \sqrt{8^2 + 4^2} = \boxed{4\sqrt{5} \approx 8.944\text{ units}}$.

**6. Angle between $y = x^2$ and $y^2 = x$ at $(1, 1)$**

- $m_1 = 2(1) = 2$, $m_2 = 1/(2 \cdot 1) = 1/2$.
- $\tan\phi = \left|\dfrac{2 - 1/2}{1 + 2(1/2)}\right| = \dfrac{3}{4} \implies \phi = \arctan(3/4) = \boxed{36.87^\circ}$.

**7. Radius of curvature of $3x^2 + y^2 = 12$ at $(1, 3)$** *(DAY 11 TH #90)*

- $6x + 2y,y' = 0 \implies y' = -3(1)/3 = -1$.
- $3 + (y')^2 + y,y'' = 0 \implies 3 + 1 + 3y'' = 0 \implies y'' = -4/3$.
- $R = \dfrac{[1 + (-1)^2]^{3/2}}{|-4/3|} = \dfrac{2\sqrt{2}}{4/3} = \boxed{\dfrac{3\sqrt{2}}{2} \approx 2.121\text{ units}}$.

**8. Center and circle of curvature for $4x - y^2 = 0$ at $(1, 2)$**

- $y' = 2/y = 1$, $y'' = -(y')^2/y = -1/2$.
- $\kappa = \dfrac{|-1/2|}{2^{3/2}} = \boxed{\dfrac{\sqrt{2}}{8}\text{ units}^{-1}}$, $R = \boxed{4\sqrt{2}\text{ units}}$.
- $a = 1 - \dfrac{1(2)}{-1/2} = 5$, $b = 2 + \dfrac{2}{-1/2} = -2 \implies \text{center }\boxed{(5, -2)}$.
- Circle: $\boxed{(X - 5)^2 + (Y + 2)^2 = 32}$.

**9. Parametric and polar curvature**

- Cycloid $x = 2(t - \sin t)$, $y = 2(1 - \cos t)$ at $t = \pi/2$: $\dot{x} = 2$, $\ddot{x} = 2$, $\dot{y} = 2$, $\ddot{y} = 0$.
- $R = \dfrac{(2^2 + 2^2)^{3/2}}{|2(0) - 2(2)|} = \dfrac{8^{3/2}}{4} = \boxed{4\sqrt{2} \approx 5.657\text{ units}}$.
- Cardioid $r = 4(1 + \cos\theta)$ at $\theta = 0$: $r = 8$, $r' = 0$, $r'' = -4$.
- $\kappa = \dfrac{|64 + 0 - 8(-4)|}{64^{3/2}} = \dfrac{96}{512} = \boxed{\dfrac{3}{16}\text{ units}^{-1}}$, $R = \boxed{\dfrac{16}{3} \approx 5.333\text{ units}}$.

**10. Rolle, Lagrange MVT, and Cauchy MVT**

- Rolle on $f(x) = x^3 - 3x^2 + 2x$ over $[0, 2]$: $f(0) = f(2) = 0$; $3c^2 - 6c + 2 = 0 \implies \boxed{c = 1 \pm \dfrac{\sqrt{3}}{3}}$ ($\approx 0.423,; 1.577 \in (0, 2)$).
- Lagrange MVT on $f(x) = \sqrt{x}$ over $[1, 9]$: $\dfrac{1}{2\sqrt{c}} = \dfrac{3 - 1}{9 - 1} = \dfrac{1}{4} \implies \sqrt{c} = 2 \implies \boxed{c = 4 \in (1, 9)}$.
- Cauchy MVT on $f(x) = x^2$, $g(x) = x^3$ over $[1, 2]$: $\dfrac{2c}{3c^2} = \dfrac{4 - 1}{8 - 1} = \dfrac{3}{7} \implies \boxed{c = \dfrac{14}{9} \approx 1.556 \in (1, 2)}$.

## 4. Traps

- **External point treated as tangency:** Always plug $(x_1, y_1)$ into the curve equation first. If it fails, introduce an unknown contact point $(a, f(a))$ and solve $\frac{f(a) - y_0}{a - x_0} = f'(a)$.
- **Signed vs. length subtangent and subnormal:** Capote & Mandawe (p. 174) prints $S_T = y_1/m_1$ and $S_N = m_1 y_1$ without absolute value bars. Lengths are always positive magnitudes.
- **Swapping $S_T$ and $S_N$:** Subtangent divides by slope ($|y_1/m_t|$); subnormal multiplies by slope ($|m_t y_1|$). Check with $S_T \cdot S_N = y_1^2$.
- **Radian mode on angle of intersection:** $\arctan(3/4)$ in radians is $0.6435$, not $36.87^\circ$. Switch to degrees when choices are in degrees.
- **Missing absolute value bars in polar and parametric curvature:** Capote & Mandawe (pp. 175 to 176) omits $| \cdot |$ in the polar and parametric numerators. Unsigned $\kappa \ge 0$ and $R > 0$ require absolute value bars on all three numerators.
- **Exponent $1/2$ instead of $3/2$:** The curvature denominator (and $R$ numerator) always uses $[1 + (y')^2]^{3/2}$, never $1/2$.
- **Taking $|y''|$ inside center of curvature $(a, b)$:** Keep the true sign of $y''$ in $a$ and $b$ so the center lands on the concave side of the curve.
- **Implicit second derivative errors:** After differentiating once, substitute numerical $(x_1, y_1, y_1')$ right after taking the second derivative to avoid algebraic slips.
- **Inflection point curvature:** Where $y'' = 0$, $\kappa = 0$ and $R = \infty$ (not $R = 0$). No finite circle of curvature exists there.
- **Rolle and MVT across corners or asymptotes:** $|x|$ and $1/x$ on $[-1, 1]$ violate differentiability or continuity inside $(-1, 1)$, so the conclusions need not hold.
- **Keeping $c$ outside $(a, b)$:** Only roots strictly inside the open interval $(a, b)$ satisfy Rolle, Lagrange MVT, and Cauchy MVT.

[^1]: DAY 11 Take-Home #68 prints choices with $y - 7 = \dots$ instead of $y - 17 = \dots$; at $x = 2$, $y = 32 - 16 + 1 = 17$ and $y'(2) = 48$, giving $y - 17 = -\frac{1}{48}(x - 2)$.
