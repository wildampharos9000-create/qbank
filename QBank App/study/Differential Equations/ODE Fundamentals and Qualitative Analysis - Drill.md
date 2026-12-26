---
type: drill-set
generated: drill_to_md
drill: de-ode-fundamentals-and-qualitative
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "ODE Fundamentals and Qualitative Analysis"
companion: "[[ODE Fundamentals and Qualitative Analysis - Reviewer]]"
tags:
  - drill
---
# ODE Fundamentals and Qualitative Analysis - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[ODE Fundamentals and Qualitative Analysis - Reviewer]].

## Formulas from memory

> [!question]- ODEF1. Standard form of an $n$-th order linear ODE
> $$a_n(x)\frac{d^n y}{dx^n} + a_{n-1}(x)\frac{d^{n-1} y}{dx^{n-1}} + \dots + a_1(x)\frac{dy}{dx} + a_0(x)y = g(x)$$ where $a_0(x), \dots, a_n(x)$ and $g(x)$ depend only on $x$, and $a_n(x) \not\equiv 0$. It is homogeneous if $g(x) \equiv 0$.

> [!question]- ODEF2. Standard form of a first-order linear ODE for the linear existence-uniqueness theorem
> $$y' + p(t)y = g(t), \qquad y(t_0) = y_0$$ A unique solution is guaranteed on the entire open interval $(a, b)$ containing $t_0$ on which both $p(t)$ and $g(t)$ are continuous.

> [!question]- ODEF3. Picard-Lindelof conditions for a unique local solution of $y' = f(t, y)$, $y(t_0) = y_0$
> Both $f(t, y)$ and $\dfrac{\partial f}{\partial y}(t, y)$ must be continuous on an open rectangle $R$ containing $(t_0, y_0)$. Continuity of $f$ alone guarantees existence (Peano) but not uniqueness.

> [!question]- ODEF4. Characteristic-root shortcut ODE for $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$ (distinct real roots $r_1 \neq r_2$)
> $$y'' - (r_1 + r_2)y' + r_1 r_2 y = 0$$ (equivalently $(D - r_1)(D - r_2)y = 0$).

> [!question]- ODEF5. Second-order ODE for the sinusoidal family $y = C_1 \cos(\omega x) + C_2 \sin(\omega x)$
> $$y'' + \omega^2 y = 0$$ with constant angular frequency $\omega > 0$.

> [!question]- ODEF6. Second-order ODE for the damped sinusoidal family $y = e^{\alpha x}(C_1 \cos \beta x + C_2 \sin \beta x)$
> $$y'' - 2\alpha y' + (\alpha^2 + \beta^2)y = 0$$

> [!question]- ODEF7. Isocline equation and nullcline condition for $y' = f(t, y)$
> Isocline for constant slope $c$: $$f(t, y) = c$$ Setting $c = 0$ gives the nullcline $f(t, y) = 0$, where solution curves have horizontal tangents.

> [!question]- ODEF8. Concavity formula $y''$ from a direction field $y' = f(t, y)$ (general and autonomous forms)
> General first-order ODE: $$y'' = \frac{\partial f}{\partial t} + \frac{\partial f}{\partial y} \cdot f(t, y)$$ Autonomous ODE ($y' = f(y)$): $$y'' = f'(y)\,f(y)$$

> [!question]- ODEF9. Derivative test for equilibrium stability of an autonomous ODE $y' = f(y)$
> At an equilibrium $y^*$ where $f(y^*) = 0$: $f'(y^*) < 0$ gives an asymptotically stable sink, $f'(y^*) > 0$ gives an unstable source, and $f'(y^*) = 0$ is inconclusive (check signs of $f(y)$ on both sides).

> [!question]- ODEF10. Simultaneous tangency conditions defining a bifurcation point $(y_c, \mu_c)$ of $y' = f(y, \mu)$
> $$f(y_c, \mu_c) = 0 \qquad \text{and} \qquad \frac{\partial f}{\partial y}(y_c, \mu_c) = 0$$ Geometrically, $z = f(y, \mu_c)$ is tangent to the $y$-axis at $y = y_c$.

> [!question]- ODEF11. Canonical normal forms for the saddle-node, transcritical, and supercritical pitchfork bifurcations
> Saddle-node (fold): $y' = \mu - y^2$. Transcritical: $y' = \mu y - y^2$. Supercritical pitchfork: $y' = \mu y - y^3$ (subcritical: $y' = \mu y + y^3$).

> [!question]- ODEF12. Clairaut equation, its general solution, and how to find its singular envelope solution
> ODE: $y = x y' + \psi(y')$; general solution: $y = C x + \psi(C)$. Eliminate $C$ between $y = C x + \psi(C)$ and $x + \psi'(C) = 0$ to obtain the singular envelope.


## Problems with fresh numbers

### ODEP1

The general solution of the first-order linear ODE $y' + 4y = 8t + 6$ is $y(t) = Ce^{-4t} + 2t + 1$. An initial condition $y(0) = 0$ is imposed.

> [!question]- Part 1. Find the arbitrary constant $C$ for this initial value problem.
> **Hint**
>
> Substitute $t = 0$ and $y(0) = 0$ into $y(t) = Ce^{-4t} + 2t + 1$.
>
> **Work**
>
> $y(0) = Ce^0 + 2(0) + 1 = C + 1 = 0 \implies C = 0 - 1 = -1$
>
> **Answer:** $C = -1.000$

> [!question]- Part 2. Evaluate the particular solution $y(t)$ at $t = 1.5$.
> **Hint**
>
> Plug $C = -1$ and $t = 1.5$ into $y(t) = Ce^{-4t} + 2t + 1$.
>
> **Work**
>
> $y(1.5) = (-1)e^{-(4)(1.5)} + (2)(1.5) + 1 = 3.998$
>
> **Answer:** $y(t_1) = 3.998$

### ODEP2

For $t > 0$, test the power-law trial solution $y(t) = t^r$ in the second-order ODE $t^2 y'' - 9 t y' + 12 y = 0$.

> [!question]- Part 1. Find the two real values of $r$ ($r_1 < r_2$) for which $y(t) = t^r$ solves the ODE.
> **Hint**
>
> Substitute $y' = r t^{r-1}$ and $y'' = r(r - 1)t^{r-2}$, factor out $t^r > 0$, and solve $r^2 - (9 + 1)r + 12 = 0$.
>
> **Work**
>
> $r(r - 1) - 9r + 12 = r^2 - 10r + 12 = 0 \implies r = \dfrac{ 10 \pm \sqrt{ 52 } }{2}$, giving $r_1 = 1.394$ and $r_2 = 8.606$.
>
> **Answer:** $r_1 = 1.394$; $r_2 = 8.606$

### ODEP3

Eliminate the two essential arbitrary constants from the exponential family $y(x) = C_1 e^{ 5x} + C_2 e^{-6x}$ to obtain the lowest-order linear ODE in standard form $y'' + A y' + B y = 0$.

> [!question]- Part 1. Determine the constant coefficients $A$ and $B$ (include signs).
> **Hint**
>
> Use the characteristic-root shortcut $(r - 5)(r + 6) = r^2 + A r + B = 0$.
>
> **Work**
>
> Roots are $r_a = 5$ and $r_b = -6$, so $A = -(r_a + r_b) = 6 - 5 = 1$ and $B = r_a r_b = (5)(-6) = -30$.
>
> **Answer:** $A = 1.000$; $B = -30.00$

### ODEP4

The nonlinear initial value problem $y' = 0.5 y^2$ with $y(4) = 1.5$ has exact solution $y(t) = \dfrac{y_0}{1 - k y_0 (t - t_0)}$.

> [!question]- Part 1. Find the finite-time blow-up asymptote $t_b$ (the upper endpoint of the maximal existence interval $(-\infty, t_b)$).
> **Hint**
>
> Set the denominator $1 - k y_0 (t_b - t_0) = 0$.
>
> **Work**
>
> $t_b = t_0 + \dfrac{1}{k y_0} = 4 + \dfrac{1}{(0.5)(1.5)} = 5.333$
>
> **Answer:** $t_b = 5.333$

> [!question]- Part 2. Evaluate the solution $y(t)$ at $t = 4.30$.
> **Hint**
>
> Substitute $t - t_0 = 0.30$ into $y(t) = \dfrac{y_0}{1 - k y_0 (t - t_0)}$.
>
> **Work**
>
> $y(4.30) = \dfrac{ 1.5 }{1 - (0.5)(1.5)(0.30)} = 1.935$
>
> **Answer:** $y(t_1) = 1.935$

### ODEP5

Consider the first-order ODE $y' = 5y - 7t$ and its family of straight-line isoclines $5y - 7t = c$.

> [!question]- Part 1. Find the slope $m$ and $y$-intercept $b_0$ of the single isocline $y = mt + b_0$ that is itself an exact linear solution of the ODE.
> **Hint**
>
> Write each isocline as $y = \frac{b}{a}t + \frac{c}{a}$ and set its geometric slope equal to $c$.
>
> **Work**
>
> Every isocline has slope $m = \dfrac{ 7 }{ 5 } = 1.400$. Setting $c = m$ gives $b_0 = \dfrac{c}{a} = \dfrac{ 7 }{ 5^2} = 0.280$.
>
> **Answer:** $m = 1.400$; $b_0 = 0.2800$

> [!question]- Part 2. Compute the concavity $y''$ of the integral curve passing through the point $(t, y) = (1, 5)$.
> **Hint**
>
> Use $y'' = \dfrac{\partial f}{\partial t} + \dfrac{\partial f}{\partial y} \cdot f(t, y)$ with $f(t, y) = 5y - 7t$.
>
> **Work**
>
> $f(1, 5) = (5)(5) - (7)(1) = 18$; $y'' = -7 + (5)(18) = 83.00$.
>
> **Answer:** $y'' = 83.00$

### ODEP6

A population $P(t)$ obeys the autonomous logistic model with constant out-migration rate $h$: $\dfrac{dP}{dt} = 0.5\left(1 - \dfrac{P}{ 10 }\right)P - h$. Currently, $h = 0.75$.

> [!question]- Part 1. Find the unstable extinction-threshold equilibrium $P_{\text{source}}$ and the asymptotically stable carrying-capacity equilibrium $P_{\text{sink}}$.
> **Hint**
>
> Solve $-\frac{r}{K}P^2 + rP - h = 0$, giving $P^* = \frac{K}{2}\left(1 \pm \sqrt{1 - \frac{4h}{rK}}\right)$.
>
> **Work**
>
> $1 - \dfrac{4(0.75)}{(0.5)(10)} = 0.4000$; $P_{\text{source}} = \dfrac{ 10 }{2}(1 - \sqrt{ 0.4000 }) = 1.84$ and $P_{\text{sink}} = \dfrac{ 10 }{2}(1 + \sqrt{ 0.4000 }) = 8.16$.
>
> **Answer:** $P_source = 1.838$; $P_sink = 8.162$

> [!question]- Part 2. Find the critical saddle-node bifurcation rate $h_c$ above which no equilibrium exists and the population collapses to extinction.
> **Hint**
>
> Set the quadratic discriminant $1 - \frac{4h_c}{rK} = 0$ (equivalently $f = 0$ and $\partial f / \partial P = 0$).
>
> **Work**
>
> $h_c = \dfrac{rK}{4} = \dfrac{(0.5)(10)}{4} = 1.25$
>
> **Answer:** $h_c = 1.250$


## Terms

> [!question]- ODET1. Ordinary differential equation (ODE) vs. partial differential equation (PDE)
> An ODE contains derivatives with respect to a single independent variable (such as $t$ or $x$). A PDE contains partial derivatives with respect to two or more independent variables.

> [!question]- ODET2. Order and degree of an ODE
> Order is the index of the highest derivative present. Degree is the positive integer exponent of that highest derivative after the equation is cleared of radicals and fractional powers in all derivatives (undefined if any derivative sits inside a transcendental function).

> [!question]- ODET3. General, particular, and singular solutions
> A general solution of an $n$-th order ODE contains $n$ independent arbitrary constants. A particular solution fixes those constants to specific numbers. A singular solution (only in nonlinear ODEs) cannot be obtained from the general solution for any finite constant values and is often an envelope curve.

> [!question]- ODET4. Essential (independent) arbitrary constants
> The minimum number of arbitrary constants remaining after combining algebraically redundant constants (using exponent, log, or addition rules). The lowest-order ODE of a family has order equal to its count of essential constants.

> [!question]- ODET5. Initial value problem (IVP) vs. boundary value problem (BVP)
> An IVP specifies $y$ and its first $n - 1$ derivatives at a single point $t = t_0$ ($n \ge 1$). A BVP ($n \ge 2$) specifies conditions at two or more distinct points, such as both ends of a beam.

> [!question]- ODET6. Direction field (slope field) and nullcline
> A direction field plots short line segments of slope $m = f(t, y)$ at grid points in the $ty$-plane so integral curves stay tangent to them. The nullcline is the special isocline $f(t, y) = 0$ where segments are horizontal.

> [!question]- ODET7. Autonomous differential equation
> A first-order ODE of the form $y' = f(y)$ where the independent variable $t$ does not appear explicitly on the right-hand side. Its slopes are constant along every horizontal line.

> [!question]- ODET8. Equilibrium solution (critical point) and phase line
> An equilibrium solution is a constant solution $y(t) \equiv y^*$ satisfying $f(y^*) = 0$. A phase line is a single vertical $y$-axis marking all equilibria and directional arrows ($\uparrow$ where $f > 0$, $\downarrow$ where $f < 0$).

> [!question]- ODET9. Sink, source, and semi-stable node on a phase line
> A sink (attractor) has arrows pointing toward $y^*$ from both sides. A source (repeller) has arrows pointing away on both sides. A semi-stable node (shunt) has arrows pointing toward $y^*$ on one side and away on the other.

> [!question]- ODET10. Bifurcation and bifurcation diagram
> A bifurcation is a qualitative change in the number or stability of equilibria of $y' = f(y, \mu)$ at a critical parameter value $\mu_c$. A bifurcation diagram plots $y^*$ versus $\mu$, using solid curves for sinks and dashed curves for sources.


## Theory check

> [!question]- ODEC1. Does $\sqrt{x}\,y' + y^{1/2} = 0$ have fractional degree, or degree 1?
> Degree 1 (and order 1). Radicals or fractional powers on $x$ or $y$ do not affect degree, because degree depends only on polynomial structure in the derivatives (here $y'$ already appears to the first power).

> [!question]- ODEC2. What are the two unrelated meanings of the word 'homogeneous' in differential equations?
> 1. Linear homogeneous ODE: a linear equation with zero forcing term $g(x) \equiv 0$. 2. First-order degree-homogeneous ODE: $M(x,y)\,dx + N(x,y)\,dy = 0$ where $M(tx, ty) = t^k M(x,y)$ and $N(tx, ty) = t^k N(x,y)$.

> [!question]- ODEC3. Why does $y = C_1 e^{x + C_2}$ produce a first-order ODE rather than a second-order ODE?
> Because $C_1 e^{x + C_2} = (C_1 e^{C_2}) e^x = K e^x$ contains only one essential arbitrary constant $K$, not two. Differentiating once gives $y' - y = 0$.

> [!question]- ODEC4. How does existence-uniqueness differ between linear first-order IVPs and nonlinear first-order IVPs?
> For linear $y' + p(t)y = g(t)$, continuity of $p$ and $g$ guarantees a unique solution across the entire interval $(a, b)$ containing $t_0$. For nonlinear $y' = f(t, y)$, Picard-Lindelof guarantees a unique solution only on a local subinterval $(c, d)$, because solutions can blow up in finite time (as in $y' = y^2$).

> [!question]- ODEC5. Why does $y' = 3y^{2/3}$ with $y(0) = 0$ have multiple solutions (such as $y = 0$ and $y = t^3$)?
> Although $f(t, y) = 3y^{2/3}$ is continuous everywhere (guaranteeing existence), its partial derivative $\partial f / \partial y = 2 y^{-1/3}$ is undefined at $y = 0$, so the Picard-Lindelof uniqueness hypothesis fails at $(0, 0)$.

> [!question]- ODEC6. Why can a linear BVP like $y'' + 4y = 0$ with $y(0)$ and $y(\pi/2)$ have zero or infinitely many solutions, unlike an IVP?
> Continuity of coefficients guarantees uniqueness for IVPs (conditions at one point), not BVPs (conditions at two points). At resonant boundary spacings like $L = \pi/2$, the boundary equations become either contradictory (zero solutions) or redundant (infinitely many mode shapes, as in Euler column buckling).

> [!question]- ODEC7. When is an isocline $f(t, y) = c$ itself an exact solution curve of $y' = f(t, y)$?
> Only when the isocline's own geometric slope $dy/dt$ equals its prescribed slope constant $c$ at every point along the curve (for example, $y = t + 1$ for $y' = y - t$, where both the geometric slope and $c$ equal $1$).

> [!question]- ODEC8. Why is $f'(y^*) = 0$ inconclusive for classifying an equilibrium of $y' = f(y)$?
> Because the stability depends on whether $f(y)$ changes sign across $y^*$. An odd-multiplicity root like $y' = -y^3$ has $f'(0) = 0$ yet is a sink, while an even-multiplicity root like $y' = (y - 2)^2$ keeps the same sign on both sides and is semi-stable.
