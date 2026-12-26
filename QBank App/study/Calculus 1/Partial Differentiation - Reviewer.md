---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Partial differentiation"
drill: calc1-partial-differentiation
board-subject: MESL
tags:
  - calculus-1
  - partial-differentiation
  - reviewer
---

# Partial Differentiation - Reviewer

> [!abstract] What this lesson asks for
> - Direct first- and second-order partial derivatives of polynomial, trigonometric, and multi-letter expressions.
> - Total differentials $dz$ and $dw$, tangent-plane linear approximation, and worst-case absolute or percentage error bounds.
> - Multivariable chain rule ($dz/dt$, $\partial z/\partial u$, $\partial z/\partial v$, polar transforms) and implicit partials ($-F_x/F_y$, $-F_x/F_z$).
> - Gradient vector $\nabla f$, unit-vector directional derivatives, steepest ascent or descent, tangent planes, and normal lines.
> - Critical points of $f(x, y)$ classified with the Second Partials Test (Hessian discriminant $D$).

Full treatment, derivations, and all worked steps: [[Partial Differentiation]].

## 1. Terms

- **Level curve / level surface:** The set of points where $f(x, y) = c$ (a curve in the $xy$-plane, such as an isotherm) or $F(x, y, z) = c$ (a surface in $\mathbb{R}^3$, such as an ellipsoid) for a constant $c$.
- **First-order partial derivative:** The rate of change of a multivariable function with respect to one variable while all other independent variables are held constant. Geometrically, $f_x(x_0, y_0)$ is the tangent slope of the surface trace cut by $y = y_0$.
- **Mixed second partial derivative:** A second derivative taken with respect to two different variables. Subscript notation $f_{xy}$ differentiates $x$ first, then $y$; Leibniz notation $\partial^2 f / (\partial y,\partial x)$ also differentiates $x$ first, then $y$.
- **Clairaut's Theorem:** When $f_{xy}$ and $f_{yx}$ are continuous on an open disk containing $(a, b)$, the order of differentiation does not matter: $f_{xy}(a, b) = f_{yx}(a, b)$.
- **Harmonic function:** A twice-continuously-differentiable function $u(x, y)$ that satisfies 2D Laplace's equation, $u_{xx} + u_{yy} = 0$.
- **Differentiable function:** A surface $z = f(x, y)$ that is locally flat enough at $(a, b)$ that $\Delta z$ matches the tangent-plane increment $f_x,\Delta x + f_y,\Delta y$ with vanishing relative error. Continuous first partials on an open disk guarantee differentiability.
- **Total differential:** The linear rise $dz = f_x,dx + f_y,dy$ along the tangent plane for independent increments $dx = \Delta x$ and $dy = \Delta y$.
- **Gradient vector ($\nabla f$):** The vector of first partial derivatives $\langle f_x, f_y \rangle$ (or $\langle F_x, F_y, F_z \rangle$). It points in the direction of steepest ascent and is orthogonal to the level curve or level surface at any point where $\nabla f \neq \mathbf{0}$.
- **Directional derivative ($D_{\mathbf{u}} f$):** The rate of change of $f$ at a point in the direction of a unit vector $\mathbf{u}$ ($|\mathbf{u}| = 1$).
- **Critical point:** A point $(a, b)$ in the domain of $f(x, y)$ where $f_x = 0$ and $f_y = 0$, or where at least one first partial does not exist.
- **Saddle point:** A stationary point where the surface curves upward along one cross-section and downward along another, so it is neither a local maximum nor a local minimum ($D < 0$).

![[c1-6-01.png|420]]
*Surface $z = 5 - 0.35x^2 - 0.5y^2$ with constant-$y$ trace (slope $f_x$) and constant-$x$ trace (slope $f_y$), plus level curves $x^2 + 2y^2 = c$.*

## 2. Formulas

**First- and second-order partials** *(Capote & Mandawe p. 178)*: $$f_x = \frac{\partial z}{\partial x};(y\text{ constant}), \qquad f_y = \frac{\partial z}{\partial y};(x\text{ constant})$$

- Pure second partials: $f_{xx} = \partial^2 f / \partial x^2$, $f_{yy} = \partial^2 f / \partial y^2$.
- Mixed second partials: $f_{xy} = \dfrac{\partial}{\partial y}!\left(\dfrac{\partial f}{\partial x}\right) = \dfrac{\partial^2 f}{\partial y,\partial x}$, equal to $f_{yx}$ under Clairaut's Theorem.
- 2D Laplace's equation: $u_{xx} + u_{yy} = 0$.

**Total differential, linearization, and error propagation**: $$dz = f_x,dx + f_y,dy, \qquad dw = f_x,dx + f_y,dy + f_z,dz$$ $$L(x, y) = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$$ $$|dQ|_{\max} = \sum_{i=1}^{n} \left|\frac{\partial Q}{\partial x_i}\right| |\Delta x_i|$$

- Power-law percentage error for $Q = C\prod x_i^{p_i}$: $\left|\dfrac{dQ}{Q}\right|_{\max} = \displaystyle\sum_{i=1}^{n} |p_i|\left|\frac{\Delta x_i}{x_i}\right| \times 100\%$.
- Units of $dz$ and $|dQ|_{\max}$ match $Q$; keep $dx_i$ in the same units as $x_i$.

![[c1-6-02.png|420]]
*Total differential $dz = f_x,dx + f_y,dy$ along the tangent plane compared with the exact surface change $\Delta z$.*

**Multivariable chain rule and implicit differentiation**: $$\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt}$$ $$\frac{\partial z}{\partial u} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial u} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial u}, \qquad \frac{\partial z}{\partial v} = \frac{\partial z}{\partial x}\frac{\partial x}{\partial v} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial v}$$

- Polar transform ($x = r\cos\theta$, $y = r\sin\theta$): $z_r = z_x\cos\theta + z_y\sin\theta$, $z_\theta = -r\sin\theta,z_x + r\cos\theta,z_y$.
- Implicit 2D ($F(x, y) = 0$): $\dfrac{dy}{dx} = -\dfrac{F_x}{F_y}$ ($F_y \neq 0$).
- Implicit 3D ($F(x, y, z) = 0$): $\dfrac{\partial z}{\partial x} = -\dfrac{F_x}{F_z}$, $\dfrac{\partial z}{\partial y} = -\dfrac{F_y}{F_z}$ ($F_z \neq 0$).
- Euler's cyclic relation: $\left(\dfrac{\partial x}{\partial y}\right)_z \left(\dfrac{\partial y}{\partial z}\right)_x \left(\dfrac{\partial z}{\partial x}\right)_y = -1$.

![[c1-6-03.png|420]]
*Dependency trees for single-parameter $dz/dt$ and multi-parameter chain rule sums.*

**Gradient, directional derivative, tangent planes, and normal lines**: $$\nabla f(x, y) = \langle f_x, f_y \rangle, \qquad \nabla F(x, y, z) = \langle F_x, F_y, F_z \rangle$$ $$D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = |\nabla f|\cos\theta, \qquad \mathbf{u} = \frac{\mathbf{v}}{|\mathbf{v}|}$$

- Steepest ascent: $+|\nabla f|$ along $+\nabla f / |\nabla f|$. Steepest descent: $-|\nabla f|$ along $-\nabla f / |\nabla f|$. Tangent to level set: $D_{\mathbf{u}} f = 0$.
- Tangent plane to $z = f(x, y)$ at $(x_0, y_0, z_0)$: $z - z_0 = f_x(x_0, y_0)(x - x_0) + f_y(x_0, y_0)(y - y_0)$.
- Tangent plane to $F(x, y, z) = c$ at $P_0$: $F_x(P_0)(x - x_0) + F_y(P_0)(y - y_0) + F_z(P_0)(z - z_0) = 0$.
- Normal line to $F(x, y, z) = c$ at $P_0$: $\dfrac{x - x_0}{F_x(P_0)} = \dfrac{y - y_0}{F_y(P_0)} = \dfrac{z - z_0}{F_z(P_0)}$.

![[c1-6-04.png|420]]
*Gradient $\nabla T$ orthogonal to isotherm $T = 83$ in 2D, and normal vector $\nabla F(1, 2, -1)$ on the ellipsoid $x^2 + 2y^2 + 3z^2 = 12$.*

**Second Partials Test (Hessian discriminant)**: $$D(a, b) = f_{xx}(a, b),f_{yy}(a, b) - \bigl[f_{xy}(a, b)\bigr]^2$$

| Condition at critical point $(a, b)$ | Classification |
| :---- | :---- |
| $D > 0$ and $f_{xx} > 0$ | Local minimum |
| $D > 0$ and $f_{xx} < 0$ | Local maximum |
| $D < 0$ | Saddle point |
| $D = 0$ | Inconclusive (inspect directly) |

![[c1-6-05.png|420]]
*Contours of $f(x, y) = x^3 - 3xy + y^3$ at saddle $(0, 0)$ and local minimum $(1, 1)$, alongside $z = x^2 - y^2$.*

## 3. Worked answers

**1. Direct partial derivatives** *(DAY 10 Lecture #7 to #9, Take-Home #60, #79, #84; Capote & Mandawe pp. 178 to 179)*

- $z = x^2 + y^3$: $\boxed{z_x = 2x,; z_y = 3y^2}$.
- $P = xy^2 - 5x + 6$: $\boxed{P_y = 2xy,; P_x = y^2 - 5}$.
- $f(x, y) = xy^2 - 5y + 6$: $-5y$ has no $x$, so $\boxed{f_x = y^2}$.
- $u = xy + yz + zx$: $yz$ differentiates to $0$, so $\boxed{u_x = y + z}$.
- $P = 2R^2 S^3 T^{1/2} + R^{1/3} S \sin(2T)$: $\boxed{P_T = \dfrac{R^2 S^3}{\sqrt{T}} + 2R^{1/3} S \cos(2T)}$.

**2. Harmonic check (Laplace's equation)** Given $u(x, y) = e^x \cos y + x^3 - 3xy^2$: $u_x = e^x \cos y + 3x^2 - 3y^2 \implies u_{xx} = e^x \cos y + 6x$ $u_y = -e^x \sin y - 6xy \implies u_{yy} = -e^x \cos y - 6x$ $u_{xx} + u_{yy} = (e^x \cos y + 6x) + (-e^x \cos y - 6x) = \boxed{0\text{ (harmonic)}}$

**3. Total differential and linear approximation** (a) $z = x^2 - xy + 3y^2$ from $(3, -1)$ to $(3.02, -1.01)$: $dx = 0.02$, $dy = -0.01$, $z_0 = 15$ $z_x(3, -1) = 2(3) - (-1) = 7$, $z_y(3, -1) = -3 + 6(-1) = -9$ $dz = 7(0.02) + (-9)(-0.01) = \boxed{0.23}$ (exact $\Delta z = 15.2309 - 15 = 0.2309$)

(b) Estimate $\sqrt{(3.02)^2 + (3.97)^2}$ near $(3, 4)$: $f(3, 4) = 5$, $\Delta x = 0.02$, $\Delta y = -0.03$ $f_x(3, 4) = 3/5 = 0.6$, $f_y(3, 4) = 4/5 = 0.8$ $L(3.02, 3.97) = 5 + 0.6(0.02) + 0.8(-0.03) = \boxed{4.988}$

**4. Multivariable error propagation** (a) Cone $V = \frac{1}{3}\pi r^2 h$ with $r = 10 \pm 0.05\text{ cm}$, $h = 24 \pm 0.1\text{ cm}$: $V_r = \frac{2}{3}\pi(10\text{ cm})(24\text{ cm}) = 160\pi\text{ cm}^2$, $V_h = \frac{1}{3}\pi(10\text{ cm})^2 = \frac{100\pi}{3}\text{ cm}^2$ $|dV|_{\max} = (160\pi\text{ cm}^2)(0.05\text{ cm}) + (\frac{100\pi}{3}\text{ cm}^2)(0.1\text{ cm}) = \boxed{\dfrac{34\pi}{3} \approx 35.60\text{ cm}^3}$ $|dV/V|_{\max} = 2(0.05\text{ cm}/10\text{ cm}) + 1(0.1\text{ cm}/24\text{ cm}) = \boxed{1.42\%}$

(b) Resistor $P = V^2 / R$ with $V = 120 \pm 1.5\text{ V}$, $R = 24 \pm 0.3\ \Omega$: $P_0 = (120\text{ V})^2 / 24\ \Omega = 600\text{ W}$ $P_V = 2(120\text{ V}) / 24\ \Omega = 10\text{ W/V}$, $P_R = -(120\text{ V})^2 / (24\ \Omega)^2 = -25\text{ W}/\Omega$ $|dP|_{\max} = |10\text{ W/V}|(1.5\text{ V}) + |-25\text{ W}/\Omega|(0.3\ \Omega) = \boxed{22.5\text{ W}}$ $|dP/P|_{\max} = 2(1.5\text{ V}/120\text{ V}) + 1(0.3\ \Omega/24\ \Omega) = \boxed{3.75\%}$

**5. Multivariable chain rule** (a) $z = x^2 y + 3xy^4$, $x = \sin(2t)$, $y = \cos t$ at $t = 0$: $x(0) = 0$, $y(0) = 1$, $dx/dt = 2\cos 0 = 2$, $dy/dt = -\sin 0 = 0$ $z_x(0, 1) = 2(0)(1) + 3(1)^4 = 3$, $z_y(0, 1) = 0$ $dz/dt|_{t=0} = (3)(2) + (0)(0) = \boxed{6}$

(b) Cylinder $V = \pi r^2 h$ at $r = 20\text{ in}$, $h = 50\text{ in}$, $dr/dt = 1\text{ in/s}$, $dh/dt = -4\text{ in/s}$: $dV/dt = 2\pi(20\text{ in})(50\text{ in})(1\text{ in/s}) + \pi(20\text{ in})^2(-4\text{ in/s}) = \boxed{400\pi \approx 1256.64\text{ in}^3/\text{s}}$

**6. Implicit differentiation** $x^3 + y^3 + z^3 - 6xyz = 7$ at $(1, 1, -1)$: $F(x, y, z) = x^3 + y^3 + z^3 - 6xyz - 7 = 0$ $F_x = 3x^2 - 6yz = 9$, $F_y = 3y^2 - 6xz = 9$, $F_z = 3z^2 - 6xy = -3$ $\partial z / \partial x = -9/(-3) = \boxed{3}$, $\partial z / \partial y = -9/(-3) = \boxed{3}$

**7. Gradient and directional derivative** $T(x, y) = 100 - x^2 - 2y^2$ ($^\circ\text{C}$, $x, y$ in $\text{m}$) at $P(3, 2)$ toward $Q(8, 14)$: $\nabla T(3, 2) = \langle -2(3), -4(2) \rangle = \boxed{\langle -6, -8 \rangle\ {}^\circ\text{C/m}}$ $\mathbf{v} = \langle 5, 12 \rangle$, $|\mathbf{v}| = 13$, $\mathbf{u} = \langle 5/13, 12/13 \rangle$ $D_{\mathbf{u}} T = (-6)(5/13) + (-8)(12/13) = \boxed{-126/13 \approx -9.692\ {}^\circ\text{C/m}}$ Steepest ascent: $\boxed{+10\ {}^\circ\text{C/m}\text{ along }\langle -3/5, -4/5 \rangle}$

**8. Tangent plane and normal line** Ellipsoid $F(x, y, z) = x^2 + 2y^2 + 3z^2 - 12 = 0$ at $P_0(1, 2, -1)$: $\nabla F(1, 2, -1) = \langle 2(1), 4(2), 6(-1) \rangle = \langle 2, 8, -6 \rangle$ Tangent plane: $2(x - 1) + 8(y - 2) - 6(z + 1) = 0 \implies \boxed{x + 4y - 3z = 12}$ Normal line: $\boxed{\dfrac{x - 1}{1} = \dfrac{y - 2}{4} = \dfrac{z + 1}{-3}}$

**9. Two-variable extrema** (a) $f(x, y) = x^3 - 3xy + y^3$: $f_x = 3x^2 - 3y = 0 \implies y = x^2$; $f_y = 3y^2 - 3x = 0 \implies x(x^3 - 1) = 0$ Critical points: $(0, 0)$ and $(1, 1)$; $D = 36xy - 9$, $f_{xx} = 6x$ At $(0, 0)$: $D = -9 < 0 \implies \boxed{\text{saddle point } (f = 0)}$ At $(1, 1)$: $D = 27 > 0, f_{xx} = 6 > 0 \implies \boxed{\text{local min } (f = -1)}$

(b) Open-top tank, $V = xyz = 32\text{ m}^3$, minimize $S = xy + 64/y + 64/x$: $S_x = y - 64/x^2 = 0$, $S_y = x - 64/y^2 = 0 \implies x = y = 4\text{ m}$, $z = 2\text{ m}$ $S_{xx} = 2 > 0$, $S_{yy} = 2$, $S_{xy} = 1$, $D = (2)(2) - 1^2 = 3 > 0$ $\boxed{4\text{ m} \times 4\text{ m} \times 2\text{ m},; S_{\min} = 48\text{ m}^2}$

## 4. Traps

1. **Dropping or keeping standalone terms.** For $xy^2 - 5y + 6$, $\partial/\partial x = y^2$ because $-5y$ has no $x$. For $xy^2 - 5x + 6$, $\partial/\partial x = y^2 - 5$.
2. **Source symbol mismatch.** Capote & Mandawe (pp. 178 to 179) state $z = x^2 + y^3$ and print $\partial f/\partial x = 2x$ next to $\partial z/\partial y = 3y^2$.[^1] Keep one symbol ($z$ or $f$).
3. **Mixed-partial order.** $f_{xy}$ and $\partial^2 f / (\partial y,\partial x)$ both differentiate $x$ first, then $y$.
4. **Concluding a 2D limit exists from two paths.** Matching values along $y = 0$ and $y = x$ prove nothing; differing values prove the limit does not exist.
5. **Letting negative partials subtract in error bounds.** Always take absolute values in $|dQ|_{\max} = \sum |Q_{x_i}||\Delta x_i|$ so tolerances add in the worst case.
6. **Chain rule notation and evaluation.** Use $\partial$ for multivariable dependencies and evaluate $(x_0, y_0)$ at $t_0$ or $(u_0, v_0)$ before substituting.
7. **Missing the minus sign or zero form in $-F_x/F_z$.** Move every term to one side ($F = 0$) before taking partials.
8. **Euler's cyclic product is $-1$, not $+1$.** $(\partial P/\partial V)_T (\partial V/\partial T)_P (\partial T/\partial P)_V = -1$.
9. **Forgetting to normalize $\mathbf{v}$ in $D_{\mathbf{u}} f$.** Divide by $|\mathbf{v}|$ first; any $|D_{\mathbf{u}} f|$ greater than $|\nabla f|$ means $\mathbf{v}$ was not normalized.
10. **Wrong $z$-component for the normal to $z = f(x, y)$.** Rewrite as $f(x, y) - z = 0$ so the normal vector is $\langle f_x, f_y, -1 \rangle$, not $\langle f_x, f_y, +1 \rangle$.
11. **Dividing by $x$ or $y$ when solving $f_x = f_y = 0$.** Factor instead so critical points like $(0, 0)$ are not lost.
12. **Forgetting $-f_{xy}^2$ or misreading $D = 0$.** $D = 0$ is inconclusive (for $x^4 + y^4$, $(0, 0)$ is a minimum with $D = 0$).

[^1]: Capote & Mandawe (pp. 178 to 179, Section XVII) mix $f$ and $z$ in the same example for $z = x^2 + y^3$.
