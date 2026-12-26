---
type: drill-set
generated: drill_to_md
drill: calc1-differential-geometry-of-plane
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Differential Geometry of Plane Curves and Foundational Theorems"
companion: "[[Differential Geometry of Plane Curves and Foundational Theorems - Reviewer]]"
tags:
  - drill
---
# Differential Geometry of Plane Curves and Foundational Theorems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Differential Geometry of Plane Curves and Foundational Theorems - Reviewer]].

## Formulas from memory

> [!question]- DG1F1. Equations of the tangent line and normal line to a curve at $P_1(x_1, y_1)$ with slope $m_t \neq 0$
> Tangent: $$y - y_1 = m_t(x - x_1)$$ Normal: $$y - y_1 = -\frac{1}{m_t}(x - x_1)$$ If $m_t = 0$, the tangent is $y = y_1$ and the normal is $x = x_1$.

> [!question]- DG1F2. Conditions for two curves $f_1(x)$ and $f_2(x)$ to be tangent at $x_0$, and the condition for a tangent from an external point $P_0(x_0, y_0)$
> Two curves tangent at $x_0$: $$f_1(x_0) = f_2(x_0) \quad \text{and} \quad f_1'(x_0) = f_2'(x_0)$$ External-point tangent to $y = f(x)$ at contact point $(a, f(a))$: $$\frac{f(a) - y_0}{a - x_0} = f'(a)$$

> [!question]- DG1F3. Lengths of the subtangent $S_T$ and subnormal $S_N$, and the altitude identity connecting them
> $$S_T = \left|\frac{y_1}{m_t}\right|, \qquad S_N = |m_t y_1|, \qquad S_T \cdot S_N = y_1^2$$

> [!question]- DG1F4. Lengths of the tangent segment $L_T$ and normal segment $L_N$ at $P_1(x_1, y_1)$
> $$L_T = \sqrt{S_T^2 + y_1^2} = \left|\frac{y_1}{m_t}\right|\sqrt{1 + m_t^2}, \qquad L_N = \sqrt{S_N^2 + y_1^2} = |y_1|\sqrt{1 + m_t^2}$$

> [!question]- DG1F5. Polar subtangent and polar subnormal for a polar curve $r = f(\theta)$
> Polar subtangent: $$\frac{r^2}{dr/d\theta}$$ Polar subnormal: $$\frac{dr}{d\theta}$$

> [!question]- DG1F6. Acute angle of intersection $\phi$ between two curves with slopes $m_1$ and $m_2$, plus the orthogonality condition
> $$\tan\phi = \left|\frac{m_1 - m_2}{1 + m_1 m_2}\right| \quad (0^\circ \le \phi \le 90^\circ)$$ Orthogonal curves: $m_1 m_2 = -1$ (or one horizontal and one vertical tangent).

> [!question]- DG1F7. Intrinsic definition of curvature $\kappa$, Cartesian formula for $y = f(x)$, and radius of curvature $R$
> $$\kappa = \left|\frac{d\phi}{ds}\right| = \frac{|y''|}{\left[1 + (y')^2\right]^{3/2}}, \qquad R = \frac{1}{\kappa} = \frac{\left[1 + (y')^2\right]^{3/2}}{|y''|}$$

> [!question]- DG1F8. Curvature $\kappa$ and radius of curvature $R$ for a parametric curve $x(t), y(t)$
> $$\kappa = \frac{|\dot{x}\ddot{y} - \dot{y}\ddot{x}|}{\left[(\dot{x})^2 + (\dot{y})^2\right]^{3/2}}, \qquad R = \frac{\left[(\dot{x})^2 + (\dot{y})^2\right]^{3/2}}{|\dot{x}\ddot{y} - \dot{y}\ddot{x}|}$$

> [!question]- DG1F9. Curvature $\kappa$ and radius of curvature $R$ for a polar curve $r = f(\theta)$
> $$\kappa = \frac{\left|r^2 + 2(r')^2 - r r''\right|}{\left[r^2 + (r')^2\right]^{3/2}}, \qquad R = \frac{\left[r^2 + (r')^2\right]^{3/2}}{\left|r^2 + 2(r')^2 - r r''\right|}$$

> [!question]- DG1F10. Coordinates $(a, b)$ of the center of curvature and equation of the circle of curvature
> $$a = x - \frac{y'\left[1 + (y')^2\right]}{y''}, \qquad b = y + \frac{1 + (y')^2}{y''}$$ Circle of curvature: $(X - a)^2 + (Y - b)^2 = R^2$.

> [!question]- DG1F11. Algebraic equations for the envelope of a one-parameter family $F(x, y, c) = 0$ and the arc length property of an evolute
> Envelope: eliminate $c$ from $$F(x, y, c) = 0 \quad \text{and} \quad \frac{\partial F}{\partial c}(x, y, c) = 0$$ Evolute arc length along monotonic $R$: $\Delta s_E = |R_2 - R_1|$.

> [!question]- DG1F12. Conclusion equations of Rolle's Theorem, Lagrange's MVT, and Cauchy's Generalized MVT on $[a, b]$
> Rolle ($f(a)=f(b)$): $f'(c) = 0$. Lagrange MVT: $$f'(c) = \frac{f(b) - f(a)}{b - a}$$ Cauchy MVT ($g' \neq 0$): $$\frac{f'(c)}{g'(c)} = \frac{f(b) - f(a)}{g(b) - g(a)}$$ for some $c \in (a, b)$.


## Problems with fresh numbers

### DG1P1

Consider the implicit parabola $y^2 = 5x - 4$ at the point $P_1(4, -4)$ on the curve.

> [!question]- Part 1. Find the slope of the tangent line $m_t$ and the slope of the normal line $m_n$ at $P_1$.
> **Hint**
>
> Differentiate implicitly: $2y\,y' = A \implies m_t = A/(2y_1)$ and $m_n = -1/m_t$.
>
> **Work**
>
> $m_t = \dfrac{5}{2(-4)} = -0.625$, and $m_n = -\dfrac{1}{-0.625} = 1.600$.
>
> **Answer:** $m_t = -0.6250$; $m_n = 1.600$

> [!question]- Part 2. Find the $y$-intercept $b_t$ of the tangent line and the $y$-intercept $b_n$ of the normal line.
> **Hint**
>
> From $y - y_1 = m(x - x_1)$, the $y$-intercept is $b = y_1 - m x_1$.
>
> **Work**
>
> $b_t = -4 - (-0.625)(4) = -1.500$; $b_n = -4 - (1.600)(4) = -10.400$.
>
> **Answer:** $b_t = -1.500$; $b_n = -10.400$

### DG1P2

The line $y_1 = 10x + 12$ is tangent to the parabola $y_2 = 2x^2 + C$.

> [!question]- Part 1. Find the $x$-coordinate $x_c$ of the point of tangency.
> **Hint**
>
> Equate derivatives: $y_1' = y_2' \implies m = 2kx_c$.
>
> **Work**
>
> $2(2)x_c = 10 \implies x_c = \dfrac{10}{2(2)} = 2.500$.
>
> **Answer:** $x_c = 2.500$

> [!question]- Part 2. Find the constant $C$.
> **Hint**
>
> Evaluate $y_1(x_c)$ and solve $y_1(x_c) = k x_c^2 + C$.
>
> **Work**
>
> $y_c = 10(2.500) + 12 = 37.000$, so $C = 37.000 - 2(2.500)^2 = 24.500$.
>
> **Answer:** $C = 24.500$

### DG1P3

For the parabola $y = \dfrac{x^2}{3}$ at the point $P(6.5, 14.083)$:

> [!question]- Part 1. Find the length of the subtangent $S_T$ and the length of the subnormal $S_N$.
> **Hint**
>
> $m_1 = 2x_1/k$, $S_T = |y_1/m_1|$, and $S_N = |m_1 y_1|$.
>
> **Work**
>
> $m_1 = \dfrac{2(6.5)}{3} = 4.333$. $S_T = \dfrac{14.083}{4.333} = 3.250$, $S_N = (4.333)(14.083) = 61.028$.
>
> **Answer:** $S_T = 3.250$; $S_N = 61.028$

> [!question]- Part 2. Find the length of the tangent segment $L_T$ and the normal segment $L_N$.
> **Hint**
>
> $L_T = \sqrt{S_T^2 + y_1^2}$ and $L_N = \sqrt{S_N^2 + y_1^2}$.
>
> **Work**
>
> $L_T = \sqrt{3.250^2 + 14.083^2} = 14.453$; $L_N = \sqrt{61.028^2 + 14.083^2} = 62.632$.
>
> **Answer:** $L_T = 14.453$; $L_N = 62.632$

### DG1P4

The curves $C_1: y = 3x^2$ and $C_2: y^2 = 8x$ intersect in the first quadrant at $P(x_0, y_0)$ (away from the origin).

> [!question]- Part 1. Find the tangent slopes $m_1$ (for $C_1$) and $m_2$ (for $C_2$) at the first-quadrant intersection.
> **Hint**
>
> Solve $a^2 x_0^4 = b x_0$ for $x_0 = (b/a^2)^{1/3}$, then $m_1 = 2a x_0$ and $m_2 = b/(2y_0)$.
>
> **Work**
>
> $x_0 = (8/3^2)^{1/3} = 0.961$, $y_0 = 2.773$. Thus $m_1 = 5.769$ and $m_2 = 1.442$.
>
> **Answer:** $m_1 = 5.769$; $m_2 = 1.442$

> [!question]- Part 2. Find the acute angle of intersection $\phi$ in degrees.
> **Hint**
>
> $\phi = \arctan\left|\dfrac{m_1 - m_2}{1 + m_1 m_2}\right|$ in degrees.
>
> **Work**
>
> $\tan\phi = \left|\dfrac{5.769 - 1.442}{1 + (5.769)(1.442)}\right| = 0.4642 \implies \phi = 24.90^\circ$.
>
> **Answer:** $\phi = 24.90$ deg

### DG1P5

Consider the parabola $y^2 = 20x$ at the first-quadrant point $P(31.25, 25.00)$.

> [!question]- Part 1. Find the radius of curvature $R$ at $P$.
> **Hint**
>
> $y' = 2p/y_1$, $y'' = -(y')^2/y_1$, and $R = [1 + (y')^2]^{3/2}/|y''|$.
>
> **Work**
>
> $y' = 0.400$, $y'' = -0.0064$, so $R = \dfrac{(1 + 0.400^2)^{3/2}}{|-0.0064|} = 195.212$.
>
> **Answer:** $R = 195.212$

> [!question]- Part 2. Find the coordinates $(a, b)$ of the center of curvature at $P$.
> **Hint**
>
> Keep the sign of $y''$: $a = x_1 - y'[1 + (y')^2]/y''$ and $b = y_1 + [1 + (y')^2]/y''$.
>
> **Work**
>
> $a = 31.25 - \dfrac{0.400(1 + 0.400^2)}{-0.0064} = 103.750$; $b = 25.00 + \dfrac{1 + 0.400^2}{-0.0064} = -156.250$.
>
> **Answer:** $a = 103.750$; $b = -156.250$

### DG1P6

Consider the polar cardioid $r = 4(1 + \cos\theta)$ evaluated at $\theta = 90^\circ$.

> [!question]- Part 1. Find the curvature $\kappa$ and radius of curvature $R$ at $\theta = 90^\circ$.
> **Hint**
>
> Use $r' = -A\sin\theta$, $r'' = -A\cos\theta$, and $\kappa = |r^2 + 2(r')^2 - r r''|/[r^2 + (r')^2]^{3/2}$.
>
> **Work**
>
> $r = 4.000$, $r' = -4.000$, $r'' = -0.000$. $\kappa = 48.000/181.019 = 0.2652$, so $R = 1/\kappa = 3.771$.
>
> **Answer:** $\kappa = 0.2652$; $R = 3.771$

### DG1P7

Apply Lagrange's Mean Value Theorem to $f(x) = 1\sqrt{x}$ on the closed interval $[3, 23]$.

> [!question]- Part 1. Find the secant slope $m_{\text{sec}} = \dfrac{f(b) - f(a)}{b - a}$.
> **Hint**
>
> Evaluate $f(b) = k\sqrt{b}$ and $f(a) = k\sqrt{a}$ and divide their difference by $b - a$.
>
> **Work**
>
> $m_{\text{sec}} = \dfrac{1(\sqrt{23} - \sqrt{3})}{23 - 3} = 0.1532$.
>
> **Answer:** $m_{\text{sec}} = 0.1532$

> [!question]- Part 2. Find the value $c \in (3, 23)$ guaranteed by the Mean Value Theorem.
> **Hint**
>
> Set $f'(c) = \dfrac{k}{2\sqrt{c}} = m_{\text{sec}}$ and solve for $c$.
>
> **Work**
>
> $\dfrac{1}{2\sqrt{c}} = 0.1532 \implies c = \left(\dfrac{\sqrt{3} + \sqrt{23}}{2}\right)^2 = 10.653$.
>
> **Answer:** $c = 10.653$

### DG1P8

Apply Cauchy's Generalized Mean Value Theorem to $f(x) = x^2$ and $g(x) = x^3$ on the interval $[5, 6]$.

> [!question]- Part 1. Find the secant ratio $\dfrac{f(b) - f(a)}{g(b) - g(a)}$ and the shared point $c \in (5, 6)$.
> **Hint**
>
> Set $\dfrac{f'(c)}{g'(c)} = \dfrac{2c}{3c^2} = \dfrac{2}{3c} = \dfrac{b^2 - a^2}{b^3 - a^3}$.
>
> **Work**
>
> Ratio $= \dfrac{6^2 - 5^2}{6^3 - 5^3} = 0.1209$. Solving $\dfrac{2}{3c} = 0.1209$ gives $c = 5.515$.
>
> **Answer:** $\text{ratio} = 0.1209$; $c = 5.515$


## Terms

> [!question]- DG1T1. Tangent line vs. normal line at a point $P_1(x_1, y_1)$ on a smooth curve
> The tangent line passes through $P_1$ with slope $m_t = dy/dx$; the normal line passes through $P_1$ perpendicular to the tangent line, with slope $m_n = -1/m_t$.

> [!question]- DG1T2. Subtangent ($S_T$)
> The projection onto the $x$-axis of the tangent segment $TP$ between the $x$-intercept $T$ of the tangent line and the point of tangency $P(x_1, y_1)$.

> [!question]- DG1T3. Subnormal ($S_N$)
> The projection onto the $x$-axis of the normal segment $PN$ between $P(x_1, y_1)$ and the $x$-intercept $N$ of the normal line.

> [!question]- DG1T4. Angle of intersection ($\phi$) between two plane curves
> The acute angle ($0^\circ \le \phi \le 90^\circ$) between their tangent lines at a common point of intersection.

> [!question]- DG1T5. Orthogonal curves
> Two curves that intersect at $90^\circ$, satisfying $m_1 m_2 = -1$ (or one having a horizontal tangent and the other a vertical tangent at the intersection).

> [!question]- DG1T6. Curvature ($\kappa$)
> The magnitude $|d\phi/ds|$ of the rate at which the tangent inclination angle $\phi$ turns per unit arc length $s$ (units: $\text{m}^{-1}$ or $\text{rad/m}$).

> [!question]- DG1T7. Radius of curvature ($R$)
> The reciprocal $1/\kappa$ of nonzero curvature (units of length). For a straight line, $\kappa = 0$ and $R = \infty$; for a circle of radius $r$, $R = r$.

> [!question]- DG1T8. Center of curvature $C(a, b)$ and osculating circle
> The point located distance $R$ from $P$ along the inward normal toward the concave side, and the circle centered at $C$ with radius $R$ that matches $y, y', y''$ at $P$.

> [!question]- DG1T9. Evolute and involute
> The evolute is the locus of all centers of curvature of a curve $C$ (and the envelope of its normals). If $E$ is the evolute of $C$, then $C$ is an involute of $E$, traced by the end of a taut string unwinding from $E$.

> [!question]- DG1T10. Envelope of a one-parameter family of curves (and caustic)
> A curve tangent to every member of the family $F(x, y, c) = 0$. In optics, the envelope of reflected or refracted light rays is called a caustic.


## Theory check

> [!question]- DG1C1. Why must you plug the given point $(x_1, y_1)$ into the curve equation before differentiating in a tangent-line problem?
> To check whether $(x_1, y_1)$ actually lies on the curve. If it does not, it is an external point, so $f'(x_1)$ is wrong and you must solve $(f(a) - y_1)/(a - x_1) = f'(a)$ for the contact point $(a, f(a))$.

> [!question]- DG1C2. Two curves meet at a point where $C_1$ has slope $m_1 = 0$ and $C_2$ has a vertical tangent. What is their angle of intersection?
> $90^\circ$ (they are orthogonal). A horizontal line and a vertical line are perpendicular directly by geometry; do not plug $m_2 = \infty$ into the tangent formula.

> [!question]- DG1C3. What happens to curvature $\kappa$, radius of curvature $R$, and the osculating circle at an inflection point where $y'' = 0$?
> $\kappa = 0$ and $R \to \infty$. The curve is instantaneously flat and the center-of-curvature formulas divide by $y'' = 0$, so no finite osculating circle exists there.

> [!question]- DG1C4. Why do the center-of-curvature formulas $(a, b)$ omit absolute value bars on $y''$, unlike the formula for $R$?
> Keeping the sign of $y''$ automatically directs the center of curvature along the inward normal toward the concave side (above the curve when $y'' > 0$, below when $y'' < 0$).

> [!question]- DG1C5. Name the classic evolutes of a parabola, an ellipse, a cycloid, and a circle.
> Parabola: semicubical parabola; ellipse: four-cusped astroid; cycloid: a congruent shifted cycloid; circle: a single point (its center).

> [!question]- DG1C6. What are the two hypotheses of the Extreme Value Theorem (EVT), and what happens if either fails?
> $f$ must be continuous on a closed, bounded interval $[a, b]$. On an open interval $(a, b)$ or with a discontinuity, the function can approach bounds without ever attaining a global maximum or minimum.

> [!question]- DG1C7. Does Fermat's Theorem guarantee that $f'(c) = 0$ implies a local extremum, or that every local extremum has $f'(c) = 0$?
> Neither. $f'(c) = 0$ can occur at an inflection point ($f(x) = x^3$ at $x = 0$), and local extrema can occur where $f'(c)$ does not exist ($|x|$ at $x = 0$) or at interval endpoints.

> [!question]- DG1C8. Why does $f(x) = |x - 2|$ on $[0, 4]$ fail Rolle's Theorem despite $f(0) = f(4) = 2$, and why is Cauchy's MVT stronger than applying Lagrange's MVT twice?
> $|x - 2|$ is not differentiable at the corner $x = 2 \in (0, 4)$, so $f'(c) = 0$ never occurs. Cauchy's MVT guarantees a single shared point $c \in (a, b)$ for $f'(c)/g'(c)$, whereas applying Lagrange's MVT separately yields two different points $c_1 \neq c_2$.
