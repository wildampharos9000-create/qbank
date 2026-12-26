---
type: drill-set
generated: drill_to_md
drill: de-first-order-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "First-Order ODEs"
companion: "[[First-Order ODEs - Reviewer]]"
tags:
  - drill
---
# First-Order ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[First-Order ODEs - Reviewer]].

## Formulas from memory

> [!question]- FO1F1. Conversion between differential form $M(x, y)\,dx + N(x, y)\,dy = 0$ and normal (derivative) form $dy/dx = f(x, y)$
> $$M(x, y)\,dx + N(x, y)\,dy = 0 \iff \frac{dy}{dx} = -\frac{M(x, y)}{N(x, y)}$$ Move all terms to one side with a $+$ sign before reading $N(x, y)$.

> [!question]- FO1F2. Separable first-order ODE general solution and definite-integral IVP shortcut
> For $\dfrac{dy}{dx} = g(x)h(y)$: $$\int \frac{dy}{h(y)} = \int g(x)\,dx + C, \qquad \int_{y_0}^{y_1} \frac{dy}{h(y)} = \int_{x_0}^{x_1} g(x)\,dx$$ Always check lost constant roots where $h(y) = 0$.

> [!question]- FO1F3. Degree-$n$ homogeneity test and the two reducing substitutions for $M(x, y)\,dx + N(x, y)\,dy = 0$
> Homogeneous of degree $n$ if $M(tx, ty) = t^n M(x, y)$ and $N(tx, ty) = t^n N(x, y)$. Substitute $y = vx$, $dy = v\,dx + x\,dv$ (when $N$ is simpler) or $x = uy$, $dx = u\,dy + y\,du$ (when $M$ is simpler), then divide out $x^n$ or $y^n$.

> [!question]- FO1F4. Linear-combination substitution for $y' = F(ax + by + c)$
> Set $v = ax + by + c$, so $$\frac{dv}{dx} = a + b\frac{dy}{dx} = a + bF(v) \implies \int \frac{dv}{a + bF(v)} = x + C$$

> [!question]- FO1F5. Determinant $\Delta$ and reduction cases for a linear-coefficient ODE $(a_1 x + b_1 y + c_1)\,dx + (a_2 x + b_2 y + c_2)\,dy = 0$
> Compute $\Delta = a_1 b_2 - a_2 b_1$. If $\Delta \neq 0$ (intersecting lines), shift $x = X + h$, $y = Y + k$ to the intersection $(h, k)$ to get a degree-1 homogeneous ODE. If $\Delta = 0$ (parallel lines), set $v = a_1 x + b_1 y$ to separate directly.

> [!question]- FO1F6. Exactness test (Theorem 2.4) and systematic potential function $H(x, y) = C$
> $M(x, y)\,dx + N(x, y)\,dy = 0$ is exact on an open rectangle $R$ iff $$\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$$ Then $H(x, y) = \int M\,dx + g(y) = C$ where $g'(y)$ is found from $H_y = N$.

> [!question]- FO1F7. Six standard exact differential groupings for mixed $x, y$ terms
> $$y\,dx + x\,dy = d(xy), \quad \frac{x\,dy - y\,dx}{x^2} = d\!\left(\frac{y}{x}\right), \quad \frac{y\,dx - x\,dy}{y^2} = d\!\left(\frac{x}{y}\right)$$ $$\frac{x\,dy - y\,dx}{xy} = d\!\left(\ln\left|\frac{y}{x}\right|\right), \quad \frac{x\,dy - y\,dx}{x^2 + y^2} = d\!\left(\arctan\frac{y}{x}\right), \quad \frac{x\,dx + y\,dy}{x^2 + y^2} = d\!\left(\frac{1}{2}\ln(x^2 + y^2)\right)$$

> [!question]- FO1F8. Single-variable integrating factors $\mu(x)$ and $\mu(y)$ for a non-exact ODE $M\,dx + N\,dy = 0$
> If $p(x) = \dfrac{M_y - N_x}{N}$ depends only on $x$, use $$\mu(x) = e^{\int p(x)\,dx}$$ If $q(y) = \dfrac{N_x - M_y}{M}$ depends only on $y$, use $$\mu(y) = e^{\int q(y)\,dy}$$

> [!question]- FO1F9. Normalized first-order linear ODE in $y$, its integrating factor $\mu(x)$, and its general solution
> For $y' + P(x)y = Q(x)$: $$\mu(x) = e^{\int P(x)\,dx}, \qquad y(x) = \frac{1}{\mu(x)}\left(\int \mu(x)Q(x)\,dx + C\right) = y_p(x) + \frac{C}{\mu(x)}$$

> [!question]- FO1F10. Standard form, integrating factor, and solution for a first-order ODE linear in $x$ as a function of $y$
> For $\dfrac{dx}{dy} + P(y)x = Q(y)$: $$\mu(y) = e^{\int P(y)\,dy}, \qquad x(y) = \frac{1}{\mu(y)}\left(\int \mu(y)Q(y)\,dy + C\right)$$

> [!question]- FO1F11. Bernoulli equation standard form, linearizing substitution, and transformed linear ODE
> For $y' + P(x)y = Q(x)y^n$ ($n \neq 0, 1$), set $v = y^{1-n}$ to obtain $$v' + (1 - n)P(x)v = (1 - n)Q(x)$$ Check $y \equiv 0$ separately when $n > 0$.

> [!question]- FO1F12. Riccati reduction (with known $y_1$) and Clairaut equation general and singular solutions
> Riccati $y' = P + Qy + Ry^2$: set $y = y_1 + 1/v$ to get $v' + (Q + 2Ry_1)v = -R$. Clairaut $y = xp + f(p)$ ($p = y'$): general solution $y = Cx + f(C)$; singular envelope by eliminating $p$ from $x + f'(p) = 0$.


## Problems with fresh numbers

### FO1P1

Solve the separable initial value problem $y' = 1.0ty^2$ with $y(0) = 2.00$.

> [!question]- Part 1. Find the positive finite blow-up time $t_{\text{blow}}$ defining the largest open interval of existence $(-t_{\text{blow}}, t_{\text{blow}})$.
> **Hint**
>
> Separate as $y^{-2}\,dy = a t\,dt$, integrate to $-1/y = (a/2)t^2 - 1/y_0$, and set the denominator of $y(t)$ to zero.
>
> **Work**
>
> $-\frac{1}{y} = \frac{ 1.0 }{2}t^2 - \frac{1}{ 2.00 } \implies t_{\text{blow}} = \sqrt{\frac{2}{(1.0)(2.00)}} = 1.000$
>
> **Answer:** $t_blow = 1.000$

> [!question]- Part 2. Evaluate $y(0.60)$.
> **Hint**
>
> Substitute $t = 0.60$ into $y(t) = \dfrac{2y_0}{2 - a y_0 t^2}$.
>
> **Work**
>
> $y(0.60) = \frac{2(2.00)}{2 - (1.0)(2.00)(0.60)^2} = 3.125$
>
> **Answer:** $y(t1) = 3.125$

### FO1P2

Solve the separable initial value problem $x(y - 4)\,dx + (x + 3)\,dy = 0$ given $y(1) = 5$.

> [!question]- Part 1. Find the integration constant $C$ in $x - 3\ln(x + 3) + \ln(y - 4) = C$.
> **Hint**
>
> Rewrite $\dfrac{x}{x+a} = 1 - \dfrac{a}{x+a}$, integrate, and plug in $(1, 5)$.
>
> **Work**
>
> $C = 1 - 3\ln(1 + 3) + \ln(5 - 4) = -3.1589$
>
> **Answer:** $C = -3.1589$

> [!question]- Part 2. Evaluate $y(5)$.
> **Hint**
>
> Use $y(x_1) = y_s + (y_0 - y_s)\left(\dfrac{x_1 + a}{x_0 + a}\right)^a e^{x_0 - x_1}$.
>
> **Work**
>
> $y(5) = 4 + (5 - 4)\left(\frac{ 5 + 3 }{ 1 + 3 }\right)^{ 3 } e^{ 1 - 5 } = 4.1465$
>
> **Answer:** $y(x1) = 4.1465$

### FO1P3

A homogeneous degree-2 ODE is given by $(x^2 + 3y^2)\,dx - 2xy\,dy = 0$ with $y(3.0) = 1.5$ ($x > 0, y > 0$).

> [!question]- Part 1. After substituting $y = vx$ to get $x^2 + 1y^2 = Cx^3$, find the constant $C$.
> **Hint**
>
> Substitute $y = vx$, divide by $x^2$ to get $(1 + 1v^2)\,dx - 2vx\,dv = 0$, integrate to $x^2 + 1y^2 = Cx^3$, and plug in $(3.0, 1.5)$.
>
> **Work**
>
> $C = \frac{ 3.0^2 + 1(1.5)^2}{ 3.0^3} = 0.4167$
>
> **Answer:** $C = 0.4167$

> [!question]- Part 2. Find the positive value of $y(5.5)$.
> **Hint**
>
> Solve $x_1^2 + 1y^2 = C x_1^3$ for $y > 0$.
>
> **Work**
>
> $y(5.5) = \sqrt{\frac{(0.4167)(5.5)^3 - (5.5)^2}{ 1 }} = 6.251$
>
> **Answer:** $y(x1) = 6.251$

### FO1P4

Consider the linear-coefficient ODE $(1x + (-2)y + (8))\,dx + (3x + (-2)y + (4))\,dy = 0$. To reduce it to homogeneous form, shift coordinates via $x = X + h$, $y = Y + k$.

> [!question]- Part 1. Compute the coefficient determinant $\Delta = a_1 b_2 - a_2 b_1$.
> **Hint**
>
> $\Delta = a_1 b_2 - a_2 b_1$ confirms the two lines intersect when $\Delta \neq 0$.
>
> **Work**
>
> $\Delta = (1)(-2) - (3)(-2) = 4$
>
> **Answer:** $Delta = 4.000$

> [!question]- Part 2. Find the shift coordinates $h$ and $k$ that eliminate the constant terms.
> **Hint**
>
> Solve $a_1 h + b_1 k + c_1 = 0$ and $a_2 h + b_2 k + c_2 = 0$.
>
> **Work**
>
> $h = \frac{(-2)(4) - (-2)(8)}{ 4 } = 2.00, \quad k = \frac{(8)(3) - (4)(1)}{ 4 } = 5.00$
>
> **Answer:** $h = 2.000$; $k = 5.000$

### FO1P5

Verify that $(8x - 3y)\,dx - (3x + 8y)\,dy = 0$ is exact, and impose the initial condition $y(3) = 2$.

> [!question]- Part 1. Find the constant $C$ in the potential equation $H(x, y) = 4x^2 - 3xy - 4y^2 = C$.
> **Hint**
>
> Since $M_y = -3 = N_x$, integrate $M$ in $x$ and add only the $y$-only term from $\int N\,dy$, then substitute $(3, 2)$.
>
> **Work**
>
> $C = 4(3)^2 - 3(3)(2) - 4(2)^2 = 2$
>
> **Answer:** $C = 2.000$

> [!question]- Part 2. Find the positive value of $y(5)$.
> **Hint**
>
> Solve $4y^2 + 3(5)y + (C - 4(5)^2) = 0$ using the quadratic formula.
>
> **Work**
>
> $y(5) = \frac{-(3)(5) + \sqrt{(3\cdot5)^2 - 4(4)(2 - 4\cdot5^2)}}{2(4)} = 3.418$
>
> **Answer:** $y(x1) = 3.418$

### FO1P6

The non-exact ODE $(3xy + 2y^2)\,dx + (x^2 + 2xy)\,dy = 0$ ($x > 0$) admits an integrating factor $\mu(x)$ depending only on $x$, and satisfies $y(1.4) = 2.0$.

> [!question]- Part 1. Evaluate the integrating factor $\mu(1.4)$ (taking the leading coefficient of $\mu(x)$ to be $1$).
> **Hint**
>
> Compute $p(x) = \dfrac{M_y - N_x}{N} = \dfrac{ 1 }{x}$, then $\mu(x) = e^{\int p(x)\,dx} = x^{ 1 }$.
>
> **Work**
>
> $p(x) = \frac{M_y - N_x}{N} = \frac{ 1 }{x} \implies \mu(x) = x^{ 1 }, \quad \mu(1.4) = (1.4)^{ 1 } = 1.400$
>
> **Answer:** $mu(x0) = 1.400$

> [!question]- Part 2. After multiplying by $\mu(x)$ and integrating to $H(x, y) = x^{ 3 }y + \frac{ 2 }{2}x^{ 2 }y^2 = C$, find $C$.
> **Hint**
>
> Substitute $x = 1.4$ and $y = 2.0$ into $H(x, y) = x^{ 3 }y + (2/2)x^{ 2 }y^2$.
>
> **Work**
>
> $C = (1.4)^{ 3 }(2.0) + \frac{ 2 }{2}(1.4)^{ 2 }(2.0)^2 = 13.328$
>
> **Answer:** $C = 13.328$

### FO1P7

Solve the first-order linear initial value problem $y' + 2.0ty = 3.0t$ with $y(0) = 3.0$.

> [!question]- Part 1. Find the arbitrary constant $C$ in the general solution $y(t) = y_p + C e^{-1.0t^2}$.
> **Hint**
>
> Use $\mu(t) = e^{ 1.0t^2}$ to get $y(t) = 1.5 + C e^{-1.0t^2}$, then impose $y(0) = 3.0$.
>
> **Work**
>
> $\mu(t) = e^{\int 2.0t\,dt} = e^{ 1.0t^2} \implies y(t) = 1.5 + C e^{-1.0t^2}; \quad C = 3.0 - 1.5 = 1.50$
>
> **Answer:** $C = 1.500$

> [!question]- Part 2. Evaluate $y(1.4)$.
> **Hint**
>
> Substitute $t = 1.4$ into $y(t) = 1.5 + C e^{-1.0t^2}$.
>
> **Work**
>
> $y(1.4) = 1.5 + (1.50)e^{-(1.0)(1.4)^2} = 1.7113$
>
> **Answer:** $y(t1) = 1.7113$

### FO1P8

Solve the Bernoulli initial value problem $y' + \dfrac{1}{x}y = 1.5x^2 y^3$ ($x > 0$) with $y(1.00) = 0.75$.

> [!question]- Part 1. Using $v = y^{-2}$ to get $y^{-2} = Cx^2 - 3.0x^3$, find the constant $C$.
> **Hint**
>
> Linearize with $v = y^{-2}$ to $v' - (2/x)v = -3.0x^2$, solve with $\mu(x) = x^{-2}$, and impose $y(1.00) = 0.75$.
>
> **Work**
>
> $C = \frac{1}{(1.00)^2(0.75)^2} + 2(1.5)(1.00) = 4.778$
>
> **Answer:** $C = 4.778$

> [!question]- Part 2. Find the positive vertical asymptote location $x_{\text{asym}}$ where $y(x) \to \infty$.
> **Hint**
>
> Set $C x^2 - 3.0x^3 = 0$ for $x > 0$.
>
> **Work**
>
> $x_{\text{asym}} = \frac{C}{ 3.0 } = \frac{ 4.778 }{ 3.0 } = 1.593$
>
> **Answer:** $x_asym = 1.593$

> [!question]- Part 3. Evaluate the positive branch $y(1.41)$.
> **Hint**
>
> Use $y(x) = \dfrac{1}{\sqrt{Cx^2 - 3.0x^3}}$.
>
> **Work**
>
> $y(1.41) = \frac{1}{\sqrt{(4.778)(1.41)^2 - (3.0)(1.41)^3}} = 0.958$
>
> **Answer:** $y(x1) = 0.9582$


## Terms

> [!question]- FO1T1. Normal (derivative) form vs. differential form
> Normal form writes $y' = f(x, y)$ (native to separable, linear, Bernoulli, and Riccati methods). Differential form writes $M(x, y)\,dx + N(x, y)\,dy = 0$ (native to exact, homogeneous, and integrating-factor methods).

> [!question]- FO1T2. Separable first-order ODE
> An ODE whose right-hand side factors into $g(x)h(y)$ (or $m(x)\,dx + n(y)\,dy = 0$) so all $x$-terms multiply $dx$ and all $y$-terms multiply $dy$.

> [!question]- FO1T3. Lost constant (equilibrium) solution
> A constant root $y \equiv y^*$ of $h(y) = 0$ (or $y \equiv 0$ in a Bernoulli equation with $n > 0$) that is excluded when dividing through during separation or linearization and may not appear for any finite $C$.

> [!question]- FO1T4. Solution-dependent interval of existence
> In nonlinear ODEs, the largest open interval around $t_0$ where the solution exists can terminate at a finite blow-up time set by the initial value $y_0$, even when $f(t, y)$ is smooth everywhere.

> [!question]- FO1T5. Homogeneous function of degree $n$ and homogeneous first-order ODE
> $F(x, y)$ is homogeneous of degree $n$ if $F(tx, ty) = t^n F(x, y)$. The ODE $M\,dx + N\,dy = 0$ is homogeneous when $M$ and $N$ share the same degree $n$, so the slope $y'$ is constant along every ray $y = vx$.

> [!question]- FO1T6. Exact differential equation and potential function $H(x, y)$
> $M\,dx + N\,dy = 0$ is exact when it equals the total differential $dH = H_x\,dx + H_y\,dy$ of a scalar potential $H(x, y)$; solution curves are the level contours $H(x, y) = C$ orthogonal to $\nabla H = (M, N)$.

> [!question]- FO1T7. Integrating factor ($\mu$)
> A nonzero multiplier that either converts a non-exact ODE into an exact one ($(\mu M)_y = (\mu N)_x$) or turns the left side of a normalized linear ODE into the exact product derivative $(\mu y)'$.

> [!question]- FO1T8. Superposition structure of a first-order linear ODE ($y = y_p + y_h$)
> Every general solution of $y' + P(x)y = Q(x)$ splits into one particular solution $y_p = (1/\mu)\int \mu Q\,dx$ plus the general homogeneous solution $y_h = C/\mu$.

> [!question]- FO1T9. Bernoulli equation vs. Riccati equation
> Bernoulli is $y' + P(x)y = Q(x)y^n$ ($n \neq 0, 1$), linearized directly by $v = y^{1-n}$. Riccati is quadratic in $y$, $y' = P(x) + Q(x)y + R(x)y^2$ ($R \not\equiv 0$), and reduces to linear via $y = y_1 + 1/v$ when one particular solution $y_1(x)$ is known.

> [!question]- FO1T10. Clairaut equation, singular envelope, and Lagrange (d'Alembert) equation
> Clairaut ($y = xp + f(p)$, $p = y'$) has a straight-line general family $y = Cx + f(C)$ and a singular envelope curve tangent to every line in the family. Lagrange ($y = x\,g(p) + f(p)$, $g(p) \not\equiv p$) differentiates into a linear ODE for $x(p)$.


## Theory check

> [!question]- FO1C1. In what order should you test first-order ODE classes before integrating, and why?
> Test in order of lowest algebraic cost: (1) separable, (2) linear in $y$ or linear in $x$, (3) exact, (4) homogeneous of degree $n$, then (5) special nonlinear or integrating-factor forms, because many ODEs belong to more than one class.

> [!question]- FO1C2. How do the two meanings of 'homogeneous' differ in first-order ODEs?
> A homogeneous linear ODE has zero forcing ($g(x) \equiv 0$ in $y' + P(x)y = 0$). A homogeneous first-order ODE in the scaling sense has $M$ and $N$ of the same degree $n$ ($F(tx, ty) = t^n F(x, y)$), even when nonlinear.

> [!question]- FO1C3. Why can $y' = 2ty^2$, $y(0) = 1$ blow up at $t = \pm 1$ even though $f(t, y) = 2ty^2$ is smooth everywhere?
> Only linear ODEs inherit their interval of existence directly from where the coefficients are continuous. Nonlinear ODEs can diverge in finite time at a location set by the initial condition $y_0$.

> [!question]- FO1C4. When solving a degree-$n$ homogeneous ODE $M\,dx + N\,dy = 0$, how do you choose between $y = vx$ and $x = uy$?
> Expand the differential on the simpler coefficient: use $y = vx$ ($dy = v\,dx + x\,dv$) when $N$ has fewer terms, and $x = uy$ ($dx = u\,dy + y\,du$) when $M$ is simpler or when $x/y$ appears inside a transcendental function.

> [!question]- FO1C5. What theorem links exactness ($M_y = N_x$) to $dH = 0$, and what sign trap breaks the test in $M\,dx - N\,dy = 0$?
> Clairaut's Theorem on equality of mixed partials ($H_{xy} = H_{yx}$) requires $M_y = N_x$ on an open rectangle. If the ODE has a minus sign before $dy$, you must absorb that minus sign into $N(x, y)$ before differentiating.

> [!question]- FO1C6. How do you keep the numerator signs straight between the $\mu(x)$ and $\mu(y)$ integrating-factor tests?
> The leading partial derivative always opposes the denominator: $(M_y - N_x)/N$ tests for $\mu(x)$, while $(N_x - M_y)/M$ tests for $\mu(y)$. Swapping the numerator flips the exponent sign and destroys exactness.

> [!question]- FO1C7. What two algebraic errors most often ruin a first-order linear ODE solution using $\mu(x) = e^{\int P(x)\,dx}$?
> Forgetting to divide by the leading coefficient of $y'$ before reading $P(x)$ (non-monic trap), and forgetting to divide the arbitrary constant $C$ by $\mu(x)$ at the end ($y = y_p + C/\mu$, never $y_p + C$).

> [!question]- FO1C8. Why does differentiating Clairaut's equation produce two distinct solution branches, and why should MCQ calculator checks avoid $(0, 0)$ and $(1, 1)$?
> Differentiating $y = xp + f(p)$ gives $[x + f'(p)](dp/dx) = 0$: $dp/dx = 0$ yields the straight-line family $y = Cx + f(C)$, while $x + f'(p) = 0$ yields the singular envelope. Avoid $(0, 0)$ and $(1, 1)$ in MCQ checks because distinct powers collide there; test at $(2, 3)$ instead.
