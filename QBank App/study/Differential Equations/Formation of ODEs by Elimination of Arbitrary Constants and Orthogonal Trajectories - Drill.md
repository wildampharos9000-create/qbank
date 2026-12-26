---
type: drill-set
generated: drill_to_md
drill: de-formation-of-odes-by-elimination-of
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories"
companion: "[[Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories - Reviewer]]"
tags:
  - drill
---
# Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories - Reviewer]].

## Formulas from memory

> [!question]- FE1F1. Number of equations needed to eliminate $n$ essential arbitrary constants and the resulting ODE order
> Differentiate $n$ times to form $n + 1$ equations (the original relation plus $n$ derivatives), yielding an $n$-th order ODE free of arbitrary constants.

> [!question]- FE1F2. Eliminant determinant for a linear $n$-parameter family $y = C_1 f_1(x) + \dots + C_n f_n(x)$
> $$\det\bigl[y^{(k)},\, f_1^{(k)}(x),\, \dots,\, f_n^{(k)}(x)\bigr]_{k=0}^{n} = 0$$ Setting this $(n+1) \times (n+1)$ determinant to zero yields the $n$-th order linear ODE directly.

> [!question]- FE1F3. Characteristic-operator ODE for $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$ (distinct real roots)
> $$(D - r_1)(D - r_2)y = 0 \implies y'' - (r_1 + r_2)y' + r_1 r_2 y = 0$$

> [!question]- FE1F4. Characteristic-operator ODE for $y = (C_1 + C_2 x)e^{rx}$ (repeated root $r$)
> $$(D - r)^2 y = 0 \implies y'' - 2r y' + r^2 y = 0$$

> [!question]- FE1F5. Characteristic-operator ODE for $y = e^{\alpha x}(C_1 \cos\beta x + C_2 \sin\beta x)$
> $$y'' - 2\alpha y' + (\alpha^2 + \beta^2)y = 0$$ For pure harmonics ($\alpha = 0$, $\beta = \omega$), this reduces to $y'' + \omega^2 y = 0$.

> [!question]- FE1F6. Cartesian orthogonality condition and differential-form swap rule
> $$m_1 m_2 = -1 \implies y' \to -\frac{1}{y'}$$ In differential form, $M(x, y)\,dx + N(x, y)\,dy = 0$ becomes $N(x, y)\,dx - M(x, y)\,dy = 0$ (swap $M$ and $N$, negate one sign).

> [!question]- FE1F7. Orthogonal trajectory family of the power curves $y = C x^n$ (fixed $n \neq 0$)
> $$x^2 + n y^2 = K$$ For $n = 1$ (radial lines), this gives concentric circles $x^2 + y^2 = K$; for $n = -1$ ($xy = C$), rectangular hyperbolas $x^2 - y^2 = K$.

> [!question]- FE1F8. Orthogonal trajectory family of the central conics $a x^2 + b y^2 = C$ (fixed nonzero $a, b$)
> $$y^a = K x^b$$ Notice that $a$ goes on $y$ and $b$ goes on $x$ (from $\frac{dy}{by} = \frac{dx}{ax}$).

> [!question]- FE1F9. Polar radius-tangent angle $\psi$ formula
> $$\tan\psi = r\frac{d\theta}{dr}$$ where $\psi$ is measured counterclockwise from the outward radius vector to the tangent line.

> [!question]- FE1F10. Polar orthogonal trajectory replacement rule and separable shortcut for $r = C\,g(\theta)$
> $$\frac{dr}{d\theta} \longrightarrow -r^2\frac{d\theta}{dr}$$ For $r = C\,g(\theta)$, this separates immediately to $\frac{dr}{r} = -\frac{g(\theta)}{g'(\theta)}\,d\theta$.

> [!question]- FE1F11. Cartesian isogonal trajectory ODE for a constant counterclockwise angle $\alpha$
> $$\frac{dy}{dx} = \frac{f(x, y) + \tan\alpha}{1 - f(x, y)\tan\alpha}$$ where $y' = f(x, y)$ is the given family's ODE. Negate $\tan\alpha$ for clockwise rotation by $\alpha$.

> [!question]- FE1F12. Polar isogonal trajectory ODE and result for radial rays $\theta = C$ at constant angle $\alpha$
> $$r\frac{d\theta}{dr} = \frac{\tan\psi_1 + \tan\alpha}{1 - \tan\psi_1\tan\alpha}$$ For radial rays ($\psi_1 = 0$), $r\frac{d\theta}{dr} = \tan\alpha$ integrates to the logarithmic spiral $r = K e^{\theta\cot\alpha}$.


## Problems with fresh numbers

### FE1P1

A two-parameter family of curves is given by $y = e^{ 2x }\bigl(C_1 \cos(1x) + C_2 \sin(1x)\bigr)$. Eliminating $C_1$ and $C_2$ yields the constant-coefficient linear ODE $y'' + p y' + q y = 0$.

> [!question]- Part 1. Find the coefficient $p$ of $y'$.
> **Hint**
>
> Use $y'' - 2\alpha y' + (\alpha^2 + \beta^2)y = 0$, so $p = -2\alpha$.
>
> **Work**
>
> $p = -2\alpha = -2(2) = -4$
>
> **Answer:** $p = -4.000$

> [!question]- Part 2. Find the coefficient $q$ of $y$.
> **Hint**
>
> Use $q = \alpha^2 + \beta^2$.
>
> **Work**
>
> $q = (2)^2 + (1)^2 = 5$
>
> **Answer:** $q = 5.000$

### FE1P2

Consider the one-parameter power family $y = m x^{ 4 }$, where $m$ is an arbitrary constant. A particular member of this family passes through the point $(4.5, 8)$.

> [!question]- Part 1. Using the eliminated ODE $x y' - n y = 0$, find the tangent slope $y'$ at $(4.5, 8)$.
> **Hint**
>
> Isolate $m = y / x^n$ and differentiate to get $y' = n y / x$.
>
> **Work**
>
> $y' = \frac{n y_0}{x_0} = \frac{(4)(8)}{ 4.5 } = 7.111$
>
> **Answer:** $y' = 7.111$

> [!question]- Part 2. Find the value of the parameter $m$ for this member curve.
> **Hint**
>
> $m = y_0 / x_0^n$
>
> **Work**
>
> $m = \frac{ 8 }{ (4.5)^{ 4 } } = 0.0195$
>
> **Answer:** $m = 0.01951$

### FE1P3

Consider the one-parameter family of all circles of fixed radius $r_0 = 19$ whose centers lie on the $x$-axis, $(x - h)^2 + y^2 = r_0^2$, whose eliminated ODE is $y^2\bigl(1 + (y')^2\bigr) = r_0^2$. A point on one of these circles lies at height $y = 8.0$.

> [!question]- Part 1. Find the magnitude of the tangent slope $|y'|$ at $y = 8.0$.
> **Hint**
>
> Solve $y^2(1 + (y')^2) = r_0^2$ for $|y'| = \sqrt{(r_0/y)^2 - 1}$.
>
> **Work**
>
> $|y'| = \sqrt{\left(\frac{ 19 }{ 8.0 }\right)^2 - 1} = 2.154$
>
> **Answer:** $|y'| = 2.154$

> [!question]- Part 2. Find the horizontal distance $|x - h|$ from the circle's center to that point.
> **Hint**
>
> From $2(x - h) + 2y y' = 0$, $|x - h| = y|y'| = \sqrt{r_0^2 - y^2}$.
>
> **Work**
>
> $|x - h| = \sqrt{ 19^2 - (8.0)^2 } = 17.234$
>
> **Answer:** $|x - h| = 17.234$

### FE1P4

Find the orthogonal trajectory of the power-curve family $y = C x^{ 3 }$ that passes through the point $(8, 7)$.

> [!question]- Part 1. Find the slope $y'_{\text{orth}}$ of the orthogonal trajectory at $(8, 7)$.
> **Hint**
>
> The family has $y' = n y / x$, so the orthogonal ODE is $y'_{\text{orth}} = -x / (n y)$.
>
> **Work**
>
> $y'_{\text{orth}} = -\frac{ 8 }{(3)(7)} = -0.3810$
>
> **Answer:** $y'_orth = -0.3810$

> [!question]- Part 2. In the orthogonal ellipse equation $x^2 + 3 y^2 = K$, find the constant $K$.
> **Hint**
>
> Substitute $(x_0, y_0)$ into $x^2 + n y^2 = K$.
>
> **Work**
>
> $K = (8)^2 + (3)(7)^2 = 211$
>
> **Answer:** $K = 211.0$

### FE1P5

Consider the shifted parabola family $y^2 = 2x + C$. An orthogonal trajectory of this family passes through $(0, 8)$.

> [!question]- Part 1. Find the ordinate $y$ of this orthogonal trajectory at $x = 1.0$.
> **Hint**
>
> Differentiate to get $y' = a/(2y)$, so $y'_{\text{orth}} = -2y/a$ and $y = y_0 e^{-2x/a}$.
>
> **Work**
>
> $y(1.0) = 8 e^{-2(1.0)/2} = 2.943$
>
> **Answer:** $y = 2.943$

> [!question]- Part 2. Find the slope $y'_{\text{orth}}$ of the orthogonal trajectory at $x = 1.0$.
> **Hint**
>
> Use $y'_{\text{orth}} = -\frac{2}{a} y$.
>
> **Work**
>
> $y'_{\text{orth}} = -\frac{2}{ 2 }(2.943) = -2.943$
>
> **Answer:** $y'_orth = -2.943$

### FE1P6

The orthogonal trajectories of the cardioid family $r = C(1 - \cos\theta)$ are the reflected cardioids $r = K(1 + \cos\theta)$. One orthogonal trajectory passes through $r = 9$ at $\theta = 120^\circ$.

> [!question]- Part 1. Find the constant $K$ of this orthogonal trajectory.
> **Hint**
>
> Substitute $r_0$ and $\theta_0$ into $r = K(1 + \cos\theta)$.
>
> **Work**
>
> $K = \frac{ 9 }{1 + \cos(120^\circ)} = 18.000$
>
> **Answer:** $K = 18.000$

> [!question]- Part 2. Find the radius $r$ of the same orthogonal trajectory at $\theta = 30^\circ$.
> **Hint**
>
> $r = K(1 + \cos\theta_1)$
>
> **Work**
>
> $r = (18.000)\bigl(1 + \cos(30^\circ)\bigr) = 33.588$
>
> **Answer:** $r = 33.588$

### FE1P7

An isogonal trajectory intersects a given curve at a constant counterclockwise angle $\alpha = 45^\circ$.

> [!question]- Part 1. At a point where the given curve has Cartesian slope $m_1 = -1$, find the slope $m_2$ of the isogonal trajectory.
> **Hint**
>
> Use $m_2 = \frac{m_1 + \tan\alpha}{1 - m_1\tan\alpha}$.
>
> **Work**
>
> $m_2 = \frac{ -1 + \tan(45^\circ)}{1 - (-1)\tan(45^\circ)} = -0.000$
>
> **Answer:** $m_2 = -0.00000000$

> [!question]- Part 2. A logarithmic spiral $r = K e^{\theta\cot\alpha}$ cuts all radial rays at $\alpha = 45^\circ$ and starts at $r = 3.0$ when $\theta = 0$. Find its radius $r$ at $\theta = 30^\circ$.
> **Hint**
>
> Convert $\theta$ to radians ($\theta_{\text{rad}} = \theta_{\text{deg}}\pi/180$) and use $\cot\alpha = 1/\tan\alpha$.
>
> **Work**
>
> $r = 3.0\,\exp\!\left(\frac{(30\pi/180)}{\tan(45^\circ)}\right) = 5.064$
>
> **Answer:** $r = 5.064$


## Terms

> [!question]- FE1T1. Essential arbitrary constants
> A set of arbitrary constants in a family of curves that cannot be reduced to fewer independent constants by algebraic, exponential, logarithmic, or trigonometric simplification.

> [!question]- FE1T2. Redundant arbitrary constants
> Two or more written constants that always appear in the same algebraic combination (such as $C_1 e^{C_2}$ or $\ln C_1 + C_2$) and therefore collapse into a single essential constant.

> [!question]- FE1T3. Wronskian determinant $W(f_1, \dots, f_n)$
> The determinant of basis functions and their derivatives up to order $n - 1$; if $W \not\equiv 0$, the functions are linearly independent and all $n$ constants in $y = \sum C_i f_i(x)$ are essential.

> [!question]- FE1T4. Eliminant (of arbitrary constants)
> The $(n + 1) \times (n + 1)$ determinant formed from the coefficients of $n$ linear constants and the $y, y', \dots, y^{(n)}$ terms across $n + 1$ equations; setting it to zero yields the $n$-th order ODE.

> [!question]- FE1T5. Orthogonal trajectories
> A one-parameter family of curves $G(x, y, K) = 0$ that intersects every member of a given family $F(x, y, C) = 0$ at $90^\circ$ at every intersection point.

> [!question]- FE1T6. Self-orthogonal family
> A family of curves whose orthogonal trajectories belong to the same family, because its ODE is invariant under $y' \to -1/y'$ (such as confocal parabolas $y^2 = 4C(x + C)$).

> [!question]- FE1T7. Isotherms and adiabats (heat-flow lines)
> A physical orthogonal trajectory pair in steady-state heat conduction: isotherms are lines of constant temperature, and adiabats follow the heat flux $\mathbf{q}'' = -k\nabla T$ perpendicular to them.

> [!question]- FE1T8. Streamlines and velocity equipotential lines
> A physical orthogonal trajectory pair in irrotational 2D fluid flow: streamlines ($\psi = \text{const}$) cross velocity equipotential lines ($\phi = \text{const}$) at $90^\circ$ everywhere.

> [!question]- FE1T9. Radius-tangent angle $\psi$
> The angle measured counterclockwise from the outward polar radius vector $OP$ to the tangent line at $P(r, \theta)$, given by $\tan\psi = r\,d\theta/dr$.

> [!question]- FE1T10. Isogonal (oblique) trajectories
> A family of curves that cuts every member of a given family at the same constant angle $\alpha$ (orthogonal trajectories are the special case $\alpha = 90^\circ$).


## Theory check

> [!question]- FE1C1. Why does $y = C_1 e^{x + C_2}$ have order 1, while $y = C_1 \sin(x + C_2)$ has order 2?
> $C_1 e^{x + C_2} = (C_1 e^{C_2})e^x = K e^x$ collapses into 1 essential constant. Expanding $C_1 \sin(x + C_2) = (C_1 \cos C_2)\sin x + (C_1 \sin C_2)\cos x = A\sin x + B\cos x$ gives 2 independent constants on linearly independent basis functions.

> [!question]- FE1C2. Why is the isolate-then-differentiate method preferred for a 1-parameter family?
> Rewriting the equation as $g(x, y) = C$ puts the constant alone on one side so differentiating once gives $\frac{d}{dx}[g(x, y)] = 0$, eliminating $C$ in one step with no back-substitution.

> [!question]- FE1C3. Why do parabolas with directrix parallel to the $x$-axis give a 3rd-order ODE ($y''' = 0$), whereas unrestricted parabolas give a 4th-order ODE?
> A directrix parallel to the $x$-axis fixes the axis vertically, giving $y = Ax^2 + Bx + C$ with 3 free parameters ($A, B, C$). Allowing arbitrary rotation adds a 4th independent parameter.

> [!question]- FE1C4. Compare the ODE order of circles of fixed radius $r_0$ centered on the $x$-axis versus circles of arbitrary radius centered on the $y$-axis.
> Fixed radius $r_0$ on the $x$-axis, $(x - h)^2 + y^2 = r_0^2$, has only 1 free parameter ($h$), so order 1. Arbitrary radius on the $y$-axis, $x^2 + (y - k)^2 = r^2$, has 2 free parameters ($k, r$), so order 2.

> [!question]- FE1C5. Why must you eliminate $C$ BEFORE replacing $y'$ with $-1/y'$ when finding orthogonal trajectories?
> Leaving $C$ inside the slope expression forces the new curves to be perpendicular to only one specific member curve (fixed $C$) rather than to every curve passing through $(x, y)$ across the entire family.

> [!question]- FE1C6. How do you test algebraically whether a 1-parameter family of curves is self-orthogonal?
> Form the family's ODE and replace $y'$ with $-1/y'$. If the transformed ODE simplifies back to the exact original ODE (as with $y(y')^2 + 2x y' - y = 0$ for confocal parabolas), the family is self-orthogonal.

> [!question]- FE1C7. Why does the polar orthogonal replacement include an $r^2$ factor ($dr/d\theta \to -r^2\,d\theta/dr$) instead of $-d\theta/dr$?
> In polar coordinates, the transverse arc length is $r\,d\theta$ (not $d\theta$), so $\tan\psi = r\,d\theta/dr$. Enforcing $\tan\psi_1 \tan\psi_2 = -1$ gives $(r\,d\theta/dr)_1 (r\,d\theta/dr)_2 = -1$, which introduces $r^2$.

> [!question]- FE1C8. What happens to the Cartesian isogonal ODE $y' = (f + k)/(1 - k f)$ as $\alpha \to 90^\circ$ ($|k| = |\tan\alpha| \to \infty$)?
> Dividing numerator and denominator by $k$ gives $(f/k + 1)/(1/k - f) \to -1/f(x, y)$, continuously recovering the Cartesian orthogonal trajectory formula.
