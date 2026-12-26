---
type: drill-set
generated: drill_to_md
drill: calc1-partial-differentiation
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 1
semester: 1st Year - 1st Semester
topic: "Partial Differentiation"
companion: "[[Partial Differentiation - Reviewer]]"
tags:
  - drill
---
# Partial Differentiation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Partial Differentiation - Reviewer]].

## Formulas from memory

> [!question]- PD1F1. Limit definitions of the first-order partial derivatives $f_x(x, y)$ and $f_y(x, y)$
> $$f_x(x, y) = \lim_{h \to 0}\frac{f(x + h, y) - f(x, y)}{h}, \qquad f_y(x, y) = \lim_{h \to 0}\frac{f(x, y + h) - f(x, y)}{h}$$ holding $y$ constant for $f_x$ and $x$ constant for $f_y$.

> [!question]- PD1F2. Mixed second partial derivative $f_{xy}$ in Leibniz notation and Clairaut's Theorem
> $$f_{xy} = \frac{\partial}{\partial y}\!\left(\frac{\partial f}{\partial x}\right) = \frac{\partial^2 f}{\partial y\,\partial x}$$ When $f_{xy}$ and $f_{yx}$ are continuous on an open disk containing $(a, b)$, $f_{xy}(a, b) = f_{yx}(a, b)$.

> [!question]- PD1F3. Two-dimensional Laplace's equation for a harmonic function $u(x, y)$
> $$\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = u_{xx} + u_{yy} = 0$$

> [!question]- PD1F4. Total differential $dz$ for $z = f(x, y)$ and $dw$ for $w = f(x, y, z)$
> $$dz = f_x\,dx + f_y\,dy, \qquad dw = \frac{\partial w}{\partial x}\,dx + \frac{\partial w}{\partial y}\,dy + \frac{\partial w}{\partial z}\,dz$$

> [!question]- PD1F5. Multivariable linear approximation (linearization) $L(x, y)$ at anchor point $(a, b)$
> $$L(x, y) = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$$

> [!question]- PD1F6. Worst-case maximum absolute error $|dQ|_{\max}$ and power-law percentage error for $Q = C\prod x_i^{p_i}$
> $$|dQ|_{\max} = \sum_{i=1}^{n} \left|\frac{\partial Q}{\partial x_i}\right| |\Delta x_i|, \qquad \text{Max \% error} = \sum_{i=1}^{n} |p_i|\left|\frac{\Delta x_i}{x_i}\right| \times 100\%$$

> [!question]- PD1F7. Single-parameter multivariable chain rule for $z = f(x(t), y(t))$
> $$\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt}$$

> [!question]- PD1F8. Multi-parameter chain rule for $\partial z/\partial u$ and polar coordinate partials $z_r$ and $z_\theta$ ($x = r\cos\theta$, $y = r\sin\theta$)
> $$\frac{\partial z}{\partial u} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial u} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial u}$$ In polar coordinates: $z_r = z_x\cos\theta + z_y\sin\theta$ and $z_\theta = -r\sin\theta\,z_x + r\cos\theta\,z_y$.

> [!question]- PD1F9. Implicit differentiation shortcuts for $F(x, y) = 0$ and $F(x, y, z) = 0$, plus Euler's cyclic relation
> $$\frac{dy}{dx} = -\frac{F_x}{F_y} \ (F_y \neq 0), \qquad \frac{\partial z}{\partial x} = -\frac{F_x}{F_z}, \qquad \frac{\partial z}{\partial y} = -\frac{F_y}{F_z} \ (F_z \neq 0)$$ Cyclic relation: $\left(\frac{\partial x}{\partial y}\right)_z\left(\frac{\partial y}{\partial z}\right)_x\left(\frac{\partial z}{\partial x}\right)_y = -1$.

> [!question]- PD1F10. Gradient vector $\nabla f$, directional derivative $D_{\mathbf{u}} f$, and maximum/minimum rates of change
> $$\nabla f(x, y) = \langle f_x, f_y \rangle, \qquad D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta$$ where $\mathbf{u} = \mathbf{v}/\|\mathbf{v}\|$ is a unit vector. Max increase is $+\|\nabla f\|$ along $+\nabla f/\|\nabla f\|$; max decrease is $-\|\nabla f\|$ along $-\nabla f/\|\nabla f\|$.

> [!question]- PD1F11. Tangent plane and normal line to an implicit surface $F(x, y, z) = c$ and an explicit surface $z = f(x, y)$ at $P_0(x_0, y_0, z_0)$
> Implicit: $F_x(P_0)(x - x_0) + F_y(P_0)(y - y_0) + F_z(P_0)(z - z_0) = 0$ and $\frac{x - x_0}{F_x(P_0)} = \frac{y - y_0}{F_y(P_0)} = \frac{z - z_0}{F_z(P_0)}$. Explicit: $z - z_0 = f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)$ with normal $\langle f_x, f_y, -1 \rangle$.

> [!question]- PD1F12. Hessian discriminant $D(a, b)$ and classification rules of the Second Partials Test
> $$D(a, b) = f_{xx}(a, b)\,f_{yy}(a, b) - [f_{xy}(a, b)]^2$$ At a stationary point ($f_x = f_y = 0$): $D > 0$ and $f_{xx} > 0$ gives a local minimum; $D > 0$ and $f_{xx} < 0$ gives a local maximum; $D < 0$ gives a saddle point; $D = 0$ is inconclusive.


## Problems with fresh numbers

### PD1P1

Given the polynomial function $P(x, y) = 1xy^2 - 5x + 4$, evaluate its first-order partial derivatives at the point $(x, y) = (4, -3)$.

> [!question]- Part 1. Find $\dfrac{\partial P}{\partial x}$ at $(4, -3)$.
> **Hint**
>
> Hold $y$ constant: $\partial P / \partial x = 1y^2 - 5$.
>
> **Work**
>
> $\frac{\partial P}{\partial x} = 1(-3)^2 - 5 = 4$
>
> **Answer:** $P_x = 4.000$

> [!question]- Part 2. Find $\dfrac{\partial P}{\partial y}$ at $(4, -3)$.
> **Hint**
>
> Hold $x$ constant (so $-5x + 4$ differentiates to $0$): $\partial P / \partial y = 2(1)xy$.
>
> **Work**
>
> $\frac{\partial P}{\partial y} = 2(1)(4)(-3) = -24$
>
> **Answer:** $P_y = -24.00$

### PD1P2

An ellipsoid is defined implicitly by $4x^2 + 4y^2 + 3z^2 = 83$, which passes through the point $(2, 4, 1)$.

> [!question]- Part 1. Find $\dfrac{\partial z}{\partial x}$ at $(2, 4, 1)$.
> **Hint**
>
> Use $\frac{\partial z}{\partial x} = -\frac{F_x}{F_z} = -\frac{2(4)x}{2(3)z}$.
>
> **Work**
>
> $\frac{\partial z}{\partial x} = -\frac{ 4(2)}{ 3(1)} = -2.667$
>
> **Answer:** $dz/dx = -2.667$

> [!question]- Part 2. Find $\dfrac{\partial z}{\partial y}$ at $(2, 4, 1)$.
> **Hint**
>
> Use $\frac{\partial z}{\partial y} = -\frac{F_y}{F_z} = -\frac{2(4)y}{2(3)z}$.
>
> **Work**
>
> $\frac{\partial z}{\partial y} = -\frac{ 4(4)}{ 3(1)} = -5.333$
>
> **Answer:** $dz/dy = -5.333$

### PD1P3

For the surface $z = x^2 - xy + 4y^2$, the point $(x, y)$ moves from $(4, 1)$ to $(3.98, 1.02)$.

> [!question]- Part 1. Compute the total differential $dz$ at $(4, 1)$.
> **Hint**
>
> Find $z_x = 2x - y$ and $z_y = -x + 2(4)y$ at $(4, 1)$, then compute $dz = z_x\,dx + z_y\,dy$.
>
> **Work**
>
> $z_x = 7$, $z_y = 4$; $dz = (7)(-0.02) + (4)(0.02) = -0.0600$
>
> **Answer:** $dz = -0.06000$

> [!question]- Part 2. Compute the exact increment $\Delta z = z(3.98, 1.02) - z(4, 1)$.
> **Hint**
>
> Evaluate $z_0$ at $(4, 1)$ and $z_1$ at $(3.98, 1.02)$, then subtract $z_1 - z_0$.
>
> **Work**
>
> $z_0 = 16.0000$, $z_1 = 15.9424$, so $\Delta z = 15.9424 - 16.0000 = -0.0576$
>
> **Answer:** $Delta z = -0.05760$

### PD1P4

Electrical power dissipated in a resistor is $P = V^2 / R$. The measured voltage is $V = 230 \pm 3.0\text{ V}$ and the resistance is $R = 20 \pm 0.2\ \Omega$.

> [!question]- Part 1. Estimate the maximum possible absolute error $|dP|_{\max}$ in W.
> **Hint**
>
> Use $|dP|_{\max} = |\partial P/\partial V|\,|\Delta V| + |\partial P/\partial R|\,|\Delta R|$ with $\partial P/\partial V = 2V/R$ and $\partial P/\partial R = -V^2/R^2$. Take absolute values so both terms add.
>
> **Work**
>
> $|\partial P/\partial V| = 23.000\text{ W/V}$, $|\partial P/\partial R| = |-132.250|\text{ W}/\Omega$; $|dP|_{\max} = (23.000)(3.0) + |-132.250|(0.2) = 95.45\text{ W}$
>
> **Answer:** $|dP|_max = 95.45$ W

> [!question]- Part 2. Estimate the maximum possible percentage error in $P$ (in %).
> **Hint**
>
> From $\ln P = 2\ln V - \ln R$, sum $|2|(\Delta V/V) + |-1|(\Delta R/R)$ and multiply by $100\%$.
>
> **Work**
>
> $\text{Max \% error} = \left(2\cdot\frac{ 3.0 }{ 230 } + \frac{ 0.2 }{ 20 }\right)\times 100\% = 3.61\%$
>
> **Answer:** $Max % error = 3.609$ %

### PD1P5

A right circular cylinder ($V = \pi r^2 h$) has instantaneous radius $r = 10\text{ in}$ increasing at $dr/dt = 2.0\text{ in/s}$ and height $h = 35\text{ in}$ changing at $dh/dt = -5.0\text{ in/s}$.

> [!question]- Part 1. Use the multivariable chain rule to find the rate of change of volume $dV/dt$ in $\text{in}^3/\text{s}$ (keep the sign).
> **Hint**
>
> $\frac{dV}{dt} = \frac{\partial V}{\partial r}\frac{dr}{dt} + \frac{\partial V}{\partial h}\frac{dh}{dt} = (2\pi rh)\frac{dr}{dt} + (\pi r^2)\frac{dh}{dt}$.
>
> **Work**
>
> $\frac{dV}{dt} = 2\pi(10)(35)(2.0) + \pi(10)^2(-5.0) = 2,827.43\text{ in}^3/\text{s}$
>
> **Answer:** $dV/dt = 2,827.43$ in^3/s

### PD1P6

The temperature on a metal plate is $T(x, y) = 150 - 2x^2 - 1y^2$ (in ${}^\circ\text{C}$, with $x, y$ in m). Consider the point $P(2, 3)$ and the target point $Q(8, 11)$.

> [!question]- Part 1. Find the directional derivative $D_{\mathbf{u}} T$ at $P(2, 3)$ in the direction toward $Q(8, 11)$ in ${}^\circ\text{C/m}$.
> **Hint**
>
> Compute $\nabla T = \langle -2(2)x, -2(1)y \rangle$ at $P$, normalize $\mathbf{v} = \overrightarrow{PQ} = \langle 6, 8 \rangle$ by $\|\mathbf{v}\|$, and take $\nabla T \cdot \mathbf{u}$.
>
> **Work**
>
> $\nabla T = \langle -8, -6 \rangle$, $\|\mathbf{v}\| = 10.000$, so $D_{\mathbf{u}} T = \frac{(-8)(6) + (-6)(8)}{ 10.000 } = -9.600\ {}^\circ\text{C/m}$
>
> **Answer:** $D_u T = -9.600$ degC/m

> [!question]- Part 2. Find the maximum rate of temperature increase (steepest ascent) at $P(2, 3)$ in ${}^\circ\text{C/m}$.
> **Hint**
>
> Steepest ascent equals $+\|\nabla T(P)\| = \sqrt{T_x^2 + T_y^2}$.
>
> **Work**
>
> $\|\nabla T\| = \sqrt{(-8)^2 + (-6)^2} = 10.000\ {}^\circ\text{C/m}$
>
> **Answer:** $|grad T| = 10.000$ degC/m

### PD1P7

An open-top rectangular tank must hold a fixed volume of $V = 160\text{ m}^3$. Use two-variable optimization ($S = xy + 2xz + 2yz$ with $z = V/(xy)$) to minimize the total inner surface area.

> [!question]- Part 1. Find the optimal base side length $x = y$ in m.
> **Hint**
>
> Eliminate $z$ to get $S(x, y) = xy + 2V/y + 2V/x$, then solve $S_x = 0$ and $S_y = 0$ to obtain $x = y = (2V)^{1/3}$.
>
> **Work**
>
> $x = y = (2 \cdot 160)^{1/3} = 6.840\text{ m}$ (with height $z = x/2 = 3.420\text{ m}$)
>
> **Answer:** $x = 6.840$ m

> [!question]- Part 2. Find the minimum inner surface area $S_{\min}$ in $\text{m}^2$.
> **Hint**
>
> Substitute $y = x$ and $z = x/2$ into $S = xy + 2xz + 2yz = 3x^2$.
>
> **Work**
>
> $S_{\min} = 3(6.840)^2 = 140.35\text{ m}^2$
>
> **Answer:** $S_min = 140.35$ m^2


## Terms

> [!question]- PD1T1. Level curve and level surface
> A level curve is the set of points in the $xy$-plane where $f(x, y) = c$ (such as an isotherm or contour). A level surface is the set of points in $\mathbb{R}^3$ where $F(x, y, z) = c$ (such as an ellipsoid or isothermal surface).

> [!question]- PD1T2. First-order partial derivative (and trace slope)
> The rate of change of a multivariable function with respect to one variable while all other independent variables are held constant. Geometrically, $f_x(x_0, y_0)$ is the tangent slope of the surface trace cut by the vertical plane $y = y_0$.

> [!question]- PD1T3. Mixed second partial derivative
> A second partial derivative taken with respect to two different variables: $f_{xy} = (f_x)_y = \partial^2 f / (\partial y\,\partial x)$ differentiates $x$ first, then $y$.

> [!question]- PD1T4. Clairaut's (Schwarz's) Theorem
> If $f_{xy}$ and $f_{yx}$ are continuous on an open disk containing $(a, b)$, then the order of differentiation does not matter: $f_{xy}(a, b) = f_{yx}(a, b)$.

> [!question]- PD1T5. Harmonic function
> A twice-continuously-differentiable function $u(x, y)$ that satisfies 2D Laplace's equation, $u_{xx} + u_{yy} = 0$ (governing steady-state heat conduction and irrotational potential flow).

> [!question]- PD1T6. Differentiable function of two variables
> A surface $z = f(x, y)$ that is locally flat enough at $(a, b)$ that $\Delta z$ matches the tangent-plane increment $f_x\,\Delta x + f_y\,\Delta y$ with error vanishing faster than $\sqrt{(\Delta x)^2 + (\Delta y)^2}$. Continuous first partials on an open disk guarantee differentiability.

> [!question]- PD1T7. Total differential ($dz$)
> The linear rise $dz = f_x\,dx + f_y\,dy$ along the tangent plane over independent increments $dx = \Delta x$ and $dy = \Delta y$, used to approximate $\Delta z$ and bound measurement errors.

> [!question]- PD1T8. Gradient vector ($\nabla f$)
> The vector of first partial derivatives $\langle f_x, f_y \rangle$ (or $\langle F_x, F_y, F_z \rangle$). Whenever nonzero, it points in the direction of steepest ascent and is orthogonal to the level curve or level surface.

> [!question]- PD1T9. Directional derivative ($D_{\mathbf{u}} f$)
> The instantaneous rate of change of $f$ at a point in the direction of a unit vector $\mathbf{u}$ ($\|\mathbf{u}\| = 1$), computed by $D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$.

> [!question]- PD1T10. Critical point and saddle point of $f(x, y)$
> A critical point is an interior point $(a, b)$ where $f_x = f_y = 0$ (or a first partial does not exist). A saddle point is a stationary point where the surface curves upward along one cross-section and downward along another ($D < 0$), so it is neither a local maximum nor a local minimum.


## Theory check

> [!question]- PD1C1. If $\lim_{(x, y) \to (0, 0)} f(x, y)$ gives the same value along $y = 0$ and along $y = x$, does that prove the 2D limit exists?
> No. Testing two paths can only prove a limit does not exist (if they disagree). Infinitely many curved paths remain unchecked, so matching along two lines never proves existence.

> [!question]- PD1C2. If both first partial derivatives $f_x(a, b)$ and $f_y(a, b)$ exist at a point, is $f(x, y)$ guaranteed to be continuous and differentiable there?
> No. Existence of $f_x$ and $f_y$ only checks slopes along the coordinate axes and does not constrain diagonal paths. Differentiability is guaranteed if $f_x$ and $f_y$ exist and are continuous on an open disk containing $(a, b)$.

> [!question]- PD1C3. Why do negative partial derivatives (such as $\partial P/\partial R = -V^2/R^2$ in $P = V^2/R$) still add rather than subtract in the worst-case error formula $|dP|_{\max}$?
> Tolerances $\pm \Delta V$ and $\pm \Delta R$ allow each measurement to err in either direction. Overestimating $V$ ($+\Delta V$) and underestimating $R$ ($-\Delta R$) both push $P$ upward, so taking absolute values of every term captures the true worst-case bound.

> [!question]- PD1C4. For an equation of state $F(P, V, T) = 0$, why does $(\partial P/\partial V)_T (\partial V/\partial T)_P (\partial T/\partial P)_V$ equal $-1$ instead of $+1$?
> Each partial derivative holds a different third variable constant, so the differentials do not cancel like ordinary fractions. Substituting $-F_V/F_P$, $-F_T/F_V$, and $-F_P/F_T$ leaves three minus signs, giving Euler's cyclic identity $-1$.

> [!question]- PD1C5. What happens if you compute a directional derivative as $\nabla f \cdot \mathbf{v}$ without dividing $\mathbf{v}$ by $\|\mathbf{v}\|$?
> The result is multiplied by $\|\mathbf{v}\|$ instead of measuring change per unit distance. A quick sanity check is that $|D_{\mathbf{u}} f|$ can never exceed $\|\nabla f\|$.

> [!question]- PD1C6. Why is the normal vector to an explicit surface $z = f(x, y)$ equal to $\langle f_x, f_y, -1 \rangle$ rather than $\langle f_x, f_y, +1 \rangle$?
> Rewriting the explicit surface as a level surface $F(x, y, z) = f(x, y) - z = 0$ gives $F_z = -1$, so $\nabla F = \langle f_x, f_y, -1 \rangle$.

> [!question]- PD1C7. At a stationary point where $f_{xx}$ and $f_{yy}$ have opposite signs, how can you classify the point immediately without computing $f_{xy}$?
> Because $f_{xx}f_{yy} < 0$ and $-f_{xy}^2 \le 0$, the Hessian discriminant $D = f_{xx}f_{yy} - f_{xy}^2$ is automatically negative, guaranteeing a saddle point.

> [!question]- PD1C8. If the Second Partials Test yields $D(a, b) = 0$ at a stationary point, does that mean $(a, b)$ is neither a maximum nor a minimum?
> No. $D = 0$ means the test is inconclusive, so you must inspect $f(x, y) - f(a, b)$ directly. For example, $f(x, y) = x^4 + y^4$ has $D(0, 0) = 0$ yet $(0, 0)$ is a strict global minimum.
