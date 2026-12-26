---
type: drill-set
generated: drill_to_md
drill: calc2-parametric-and-polar-calculus
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Parametric and Polar Calculus"
companion: "[[Parametric and Polar Calculus - Reviewer]]"
tags:
  - drill
---
# Parametric and Polar Calculus - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Parametric and Polar Calculus - Reviewer]].

## Formulas from memory

> [!question]- PPCF1. First derivative (tangent slope) $dy/dx$ of a parametric curve $x = f(t)$, $y = g(t)$
> $$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{\dot{y}}{\dot{x}}$$ valid whenever $\dot{x} \neq 0$ (dimensionless in geometric $xy$-coordinates).

> [!question]- PPCF2. Second derivative (concavity) $d^2y/dx^2$ of a parametric curve $x = f(t)$, $y = g(t)$
> $$\frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{dx/dt} = \frac{\dot{x}\ddot{y} - \dot{y}\ddot{x}}{(\dot{x})^3}$$ valid whenever $\dot{x} \neq 0$; never divide $\ddot{y}$ by $\ddot{x}$ directly.

> [!question]- PPCF3. Area under a parametric curve $x = f(t)$, $y = g(t)$ over $t \in [\alpha, \beta]$ (vertical-strip and horizontal-strip forms)
> Vertical strip (to $x$-axis): $$A = \int_{\alpha}^{\beta} y(t)\dot{x}(t)\,dt$$ Horizontal strip (to $y$-axis): $$A = \int_{\alpha}^{\beta} x(t)\dot{y}(t)\,dt$$ (take absolute value if traced right-to-left or top-to-bottom).

> [!question]- PPCF4. Arc-length differential $ds$ and total arc length $L$ of a parametric curve on $[\alpha, \beta]$
> $$ds = \sqrt{\dot{x}^2 + \dot{y}^2}\,dt, \qquad L = \int_{\alpha}^{\beta} \sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2}\,dt$$ for a single traversal in linear units.

> [!question]- PPCF5. Surface area of revolution of a parametric arc about the $x$-axis ($S_x$) and about the $y$-axis ($S_y$)
> $$S_x = \int_{\alpha}^{\beta} 2\pi y(t)\sqrt{\dot{x}^2 + \dot{y}^2}\,dt \quad (y \ge 0)$$ $$S_y = \int_{\alpha}^{\beta} 2\pi x(t)\sqrt{\dot{x}^2 + \dot{y}^2}\,dt \quad (x \ge 0)$$ in square units.

> [!question]- PPCF6. Slope of the tangent line $dy/dx$ to a polar curve $r = f(\theta)$ (with $r' = dr/d\theta$)
> $$\frac{dy}{dx} = \frac{dy/d\theta}{dx/d\theta} = \frac{r'\sin\theta + r\cos\theta}{r'\cos\theta - r\sin\theta}$$ derived from $x = r\cos\theta$, $y = r\sin\theta$ with $dx/d\theta \neq 0$.

> [!question]- PPCF7. Angle $\psi$ between the radius vector and the polar tangent line, and its relation to tangent inclination $\phi$
> $$\tan\psi = \frac{r}{dr/d\theta} = \frac{r}{r'}, \qquad \phi = \theta + \psi \pmod{\pi}$$ where $\tan\phi = dy/dx$.

> [!question]- PPCF8. Area enclosed by a single polar curve $r = f(\theta)$ over a single non-overlapping interval $[\alpha, \beta]$
> $$A = \frac{1}{2}\int_{\alpha}^{\beta} r^2\,d\theta = \frac{1}{2}\int_{\alpha}^{\beta} [f(\theta)]^2\,d\theta$$ in square units.

> [!question]- PPCF9. Area bounded between an outer polar curve $r_{\text{outer}}(\theta)$ and an inner polar curve $r_{\text{inner}}(\theta)$ on $[\alpha, \beta]$
> $$A = \frac{1}{2}\int_{\alpha}^{\beta} \left(\left[r_{\text{outer}}(\theta)\right]^2 - \left[r_{\text{inner}}(\theta)\right]^2\right)\,d\theta$$ valid when $0 \le r_{\text{inner}}(\theta) \le r_{\text{outer}}(\theta)$ on $[\alpha, \beta]$.

> [!question]- PPCF10. Polar arc-length differential $ds$ and total arc length $L$ of $r = f(\theta)$ on $[\alpha, \beta]$
> $$ds = \sqrt{r^2 + (r')^2}\,d\theta, \qquad L = \int_{\alpha}^{\beta} \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta$$ in linear units for a single trace.

> [!question]- PPCF11. Surface area of revolution of a polar arc $r = f(\theta)$ about the polar axis ($\theta = 0$) and about $\theta = \pi/2$
> About $\theta = 0$ ($r\sin\theta \ge 0$): $$S_{\theta=0} = \int_{\alpha}^{\beta} 2\pi(r\sin\theta)\sqrt{r^2 + (r')^2}\,d\theta$$ About $\theta = \pi/2$ ($r\cos\theta \ge 0$): $$S_{\theta=\pi/2} = \int_{\alpha}^{\beta} 2\pi(r\cos\theta)\sqrt{r^2 + (r')^2}\,d\theta$$

> [!question]- PPCF12. Closed-form board areas and perimeters for cardioid, odd/even roses, lemniscate, one cycloid arch, and astroid
> Cardioid $r=a(1\pm\cos\theta)$: $A=\frac{3}{2}\pi a^2$, $L=8a$. Rose $r=a\cos n\theta$: $A=\frac{1}{4}\pi a^2$ ($n$ odd), $A=\frac{1}{2}\pi a^2$ ($n$ even). Lemniscate $r^2=a^2\cos 2\theta$: $A=a^2$. Cycloid (1 arch): $A=3\pi a^2$, $L=8a$. Astroid: $A=\frac{3}{8}\pi a^2$, $L=6a$.


## Problems with fresh numbers

### PPCP1

A plane curve is given parametrically by $x = 1t^2 + 1$ and $y = 2t^3 - 6t$. Evaluate its derivatives at $t = -3$.

> [!question]- Part 1. Find the tangent slope $\dfrac{dy}{dx}$ at $t = -3$.
> **Hint**
>
> $\dot{x} = 2at$, $\dot{y} = 3bt^2 - d$, and $dy/dx = \dot{y}/\dot{x}$.
>
> **Work**
>
> $\dot{x} = 2(1)(-3) = -6$, $\dot{y} = 3(2)(-3)^2 - 6 = 48$, so $dy/dx = (48)/(-6) = -8.0000$
>
> **Answer:** $dy/dx = -8.0000$

> [!question]- Part 2. Find the second derivative $\dfrac{d^2y}{dx^2}$ at $t = -3$.
> **Hint**
>
> $\dfrac{d^2y}{dx^2} = \dfrac{\dot{x}\ddot{y} - \dot{y}\ddot{x}}{(\dot{x})^3}$ (do not divide $\ddot{y}$ by $\ddot{x}$).
>
> **Work**
>
> $\ddot{x} = 2$, $\ddot{y} = -36$, so $d^2y/dx^2 = [(-6)(-36) - (48)(2)] / (-6)^3 = -0.5556$
>
> **Answer:** $d2y/dx2 = -0.5556$

### PPCP2

A parametric path is defined by $x = 1t^3$ and $y = 8t^2$ for parameter values $t \in [0, 3]$.

> [!question]- Part 1. Evaluate the parametric integral $\displaystyle\int_0^{3} xy\,dx$ (with $t$-limits $0$ to $3$).
> **Hint**
>
> Substitute $dx = 3at^2\,dt$, giving $3a^2 b\int_0^T t^7\,dt = \frac{3}{8}a^2 b T^8$.
>
> **Work**
>
> $\int_0^{3} (1t^3)(8t^2)(3(1)t^2\,dt) = \frac{3}{8}(1)^2(8)(3)^8 = 19,683.00$
>
> **Answer:** $I_x = 19,683.00$

> [!question]- Part 2. Evaluate the parametric integral $\displaystyle\int_0^{3} xy\,dy$ (with $t$-limits $0$ to $3$).
> **Hint**
>
> Substitute $dy = 2bt\,dt$, giving $2ab^2\int_0^T t^6\,dt = \frac{2}{7}ab^2 T^7$.
>
> **Work**
>
> $\int_0^{3} (1t^3)(8t^2)(2(8)t\,dt) = \frac{2}{7}(1)(8)^2(3)^7 = 39,990.86$
>
> **Answer:** $I_y = 39,990.86$

### PPCP3

Consider one full arch of the cycloid $x = 11.5(t - \sin t)$, $y = 11.5(1 - \cos t)$ for $0 \le t \le 2\pi$ (rolling radius $a = 11.5$ units).

> [!question]- Part 1. Find the area bounded by one arch and the $x$-axis (in square units).
> **Hint**
>
> $A = \int_0^{2\pi} y\dot{x}\,dt = a^2\int_0^{2\pi}(1 - \cos t)^2\,dt = 3\pi a^2$.
>
> **Work**
>
> $A = 3\pi(11.5)^2 = 1,246.43\text{ sq. units}$
>
> **Answer:** $A = 1,246.43$ sq. units

> [!question]- Part 2. Find the arc length of one arch (in linear units).
> **Hint**
>
> $ds = 2a\sin(t/2)\,dt$ on $[0, 2\pi]$, which integrates to $L = 8a$.
>
> **Work**
>
> $L = 8(11.5) = 92.00\text{ units}$
>
> **Answer:** $L = 92.00$ units

> [!question]- Part 3. Find the surface area generated when this arch is revolved about the $x$-axis (in square units).
> **Hint**
>
> $S_x = \int_0^{2\pi} 2\pi y\,ds = 8\pi a^2\int_0^{2\pi}\sin^3(t/2)\,dt = \frac{64}{3}\pi a^2$.
>
> **Work**
>
> $S_x = \frac{64}{3}\pi(11.5)^2 = 8,863.48\text{ sq. units}$
>
> **Answer:** $S_x = 8,863.48$ sq. units

### PPCP4

A parametric curve is given by $x = 2(2t + 3)^{3/2}$ and $y = 3.0(3 + t)^2$ from $t = -1$ to $t = 2$.

> [!question]- Part 1. Find the arc length $L$ of the curve over $[-1, 2]$.
> **Hint**
>
> Compute $\dot{x} = 3k\sqrt{2t+3}$ and $\dot{y} = 3k(t+3)$, complete the square to $ds = 3k\sqrt{(t+4)^2 - 4}\,dt$, and let $u = t + 4$.
>
> **Work**
>
> With $u_1 = 3$ and $u_2 = 6$, $L = \frac{3(2)}{2}\left[u\sqrt{u^2 - 4} - 4\ln(u + \sqrt{u^2 - 4})\right]_{3}^{6} = 72.09\text{ units}$
>
> **Answer:** $L = 72.09$ units

### PPCP5

Consider the polar curve $r = 4 + 1\cos\theta$ evaluated at $\theta = 135^\circ$.

> [!question]- Part 1. Find the tangent slope $\dfrac{dy}{dx}$ at $\theta = 135^\circ$.
> **Hint**
>
> Use $r' = -b\sin\theta$ and $\dfrac{dy}{dx} = \dfrac{r'\sin\theta + r\cos\theta}{r'\cos\theta - r\sin\theta}$.
>
> **Work**
>
> $r = 3.293$, $r' = -0.707$, $dy/d\theta = -2.828$, $dx/d\theta = -1.828$, so $dy/dx = 1.547$
>
> **Answer:** $dy/dx = 1.547$

> [!question]- Part 2. Find the acute angle (in degrees) between the radius vector and the tangent line at $\theta = 135^\circ$.
> **Hint**
>
> Compute $\tan\psi = r/r'$, then take $\arctan(|\tan\psi|)$ in degrees.
>
> **Work**
>
> $\tan\psi = (3.293)/(-0.707) = -4.657$, so acute angle $= \arctan(|-4.657|) = 77.88^\circ$
>
> **Answer:** $psi_acute = 77.88$ deg

### PPCP6

Find the exact total area enclosed by three standard board-exam polar curves (paying close attention to single-trace periods).

> [!question]- Part 1. Total area enclosed by the 4-petal rose $r = 5\cos 2\theta$ (in sq. units).
> **Hint**
>
> For an even-$n$ rose $r = a\cos n\theta$, the full curve is traced once on $[0, 2\pi]$ with total area $\frac{1}{2}\pi a^2$.
>
> **Work**
>
> $A = \frac{1}{2}\pi(5)^2 = 39.27\text{ sq. units}$
>
> **Answer:** $A_rose = 39.27$ sq. units

> [!question]- Part 2. Total area enclosed by the off-center circle $r = 2.0(\sin\theta + \cos\theta)$ (in sq. units).
> **Hint**
>
> This circle is traced once in a period of length $\pi$ (not $2\pi$), with diameter $c\sqrt{2}$ and area $\frac{1}{2}\pi c^2$.
>
> **Work**
>
> $A = \frac{1}{2}\int_{-\pi/4}^{3\pi/4} (2.0)^2(1 + \sin 2\theta)\,d\theta = \frac{1}{2}\pi(2.0)^2 = 6.28\text{ sq. units}$
>
> **Answer:** $A_circle = 6.283$ sq. units

> [!question]- Part 3. Total area enclosed by both loops of the lemniscate $r^2 = 8\cos 2\theta$ (in sq. units).
> **Hint**
>
> Two symmetric loops on $\cos 2\theta \ge 0$ give $A = 4\cdot\frac{1}{2}\int_0^{\pi/4} k\cos 2\theta\,d\theta = k$.
>
> **Work**
>
> $A = 2(8)\left[\frac{\sin 2\theta}{2}\right]_0^{\pi/4} = 8.00\text{ sq. units}$
>
> **Answer:** $A_lemn = 8.000$ sq. units

### PPCP7

Compute the areas bounded by two classic pairs of intersecting polar curves.

> [!question]- Part 1. Find the area inside the circle $r = 6.0\cos\theta$ and outside the cardioid $r = 2.0(1 + \cos\theta)$ (in sq. units).
> **Hint**
>
> Intersections occur at $\cos\theta = 1/2$ ($\theta = \pm\pi/3$). Integrate $2\cdot\frac{1}{2}\int_0^{\pi/3}[(3a\cos\theta)^2 - a^2(1+\cos\theta)^2]\,d\theta = \pi a^2$.
>
> **Work**
>
> $A = a^2\int_0^{\pi/3}(3 + 4\cos 2\theta - 2\cos\theta)\,d\theta = \pi(2.0)^2 = 12.566\text{ sq. units}$
>
> **Answer:** $A_diff = 12.566$ sq. units

> [!question]- Part 2. Find the area common to the two circles $r = 8.5\sin\theta$ and $r = 8.5\cos\theta$ (in sq. units).
> **Hint**
>
> Split at $\theta = \pi/4$ and double the lower half: $A = 2\cdot\frac{1}{2}\int_0^{\pi/4}(d\sin\theta)^2\,d\theta = d^2(\frac{\pi}{8} - \frac{1}{4})$.
>
> **Work**
>
> $A = (8.5)^2\left(\frac{\pi}{8} - \frac{1}{4}\right) = 10.3100\text{ sq. units}$
>
> **Answer:** $A_common = 10.3100$ sq. units

### PPCP8

Evaluate the polar arc lengths and surface area of revolution for a cardioid and a logarithmic spiral.

> [!question]- Part 1. Find the exact total perimeter of the cardioid $r = 4.0(1 - \sin\theta)$ (in linear units).
> **Hint**
>
> Every cardioid $r = a(1 \pm \sin\theta)$ or $a(1 \pm \cos\theta)$ has exact perimeter $L = 8a$ (with no $\pi$).
>
> **Work**
>
> $L = 8(4.0) = 32.00\text{ units}$
>
> **Answer:** $L_card = 32.00$ units

> [!question]- Part 2. Find the arc length of the logarithmic spiral $r = 3e^{1.0\theta}$ from $\theta = 0$ to $\theta = \pi/2$ (in linear units).
> **Hint**
>
> Since $r' = kr$, $ds = r\sqrt{1+k^2}\,d\theta$, giving $L = \dfrac{c\sqrt{1+k^2}}{k}(e^{k\pi/2} - 1)$.
>
> **Work**
>
> $L = \frac{3\sqrt{1 + (1.0)^2}}{1.0}\left(e^{(1.0)\pi/2} - 1\right) = 16.166\text{ units}$
>
> **Answer:** $L_spiral = 16.166$ units

> [!question]- Part 3. Find the surface area generated by revolving the cardioid $r = 4.0(1 + \cos\theta)$ about the polar axis $\theta = 0$ (in sq. units).
> **Hint**
>
> Integrate $2\pi(r\sin\theta)\,ds$ over the upper half $0 \le \theta \le \pi$ only, yielding $S = \frac{32}{5}\pi a^2$.
>
> **Work**
>
> $S = \frac{32}{5}\pi(4.0)^2 = 321.70\text{ sq. units}$
>
> **Answer:** $S_card = 321.70$ sq. units


## Terms

> [!question]- PPCT1. Parametric curve and orientation
> A plane curve given by $x = f(t)$ and $y = g(t)$ on $[\alpha, \beta]$; orientation is the direction the moving point travels as the parameter $t$ increases.

> [!question]- PPCT2. Newton's dot notation ($\dot{x}, \dot{y}, \ddot{x}, \ddot{y}$)
> Shorthand for parameter derivatives: $\dot{x} = dx/dt$, $\dot{y} = dy/dt$, $\ddot{x} = d^2x/dt^2$, and $\ddot{y} = d^2y/dt^2$.

> [!question]- PPCT3. Horizontal tangent vs. vertical tangent on a parametric curve
> A horizontal tangent occurs where $\dot{y} = 0$ and $\dot{x} \neq 0$ ($dy/dx = 0$); a vertical tangent occurs where $\dot{x} = 0$ and $\dot{y} \neq 0$ ($dx/dy = 0$).

> [!question]- PPCT4. Singular point (cusp) on a parametric curve
> A parameter value $t_0$ where both $\dot{x}(t_0) = 0$ and $\dot{y}(t_0) = 0$, making $dy/dx$ take the $0/0$ indeterminate form that must be resolved via $\lim_{t \to t_0} \dot{y}/\dot{x}$.

> [!question]- PPCT5. Cycloid
> The curve $x = a(t - \sin t)$, $y = a(1 - \cos t)$ traced by a point on the rim of a circle of radius $a$ rolling along the $x$-axis without slipping; one arch ($[0, 2\pi]$) has area $3\pi a^2$ and length $8a$.

> [!question]- PPCT6. Astroid
> The four-cusped hypocycloid $x = a\cos^3 t$, $y = a\sin^3 t$ ($0 \le t \le 2\pi$) with total perimeter $6a$ and enclosed area $\frac{3}{8}\pi a^2$.

> [!question]- PPCT7. Radius-tangent angle ($\psi$)
> The counterclockwise angle from the extended polar radius ray to the tangent line at $(r, \theta)$, given by $\tan\psi = r/r'$ and related to the tangent inclination by $\phi = \theta + \psi$.

> [!question]- PPCT8. Tangent at the pole
> A ray $\theta = \theta_0$ where $r(\theta_0) = 0$ and $r'(\theta_0) \neq 0$, which is tangent to the polar curve at the origin with slope $\tan\theta_0$.

> [!question]- PPCT9. Minimum tracing period
> The shortest angular interval that traces a closed polar curve exactly once without overlap ($\pi$ for circles through the pole and odd-$n$ roses; $2\pi$ for cardioids, limacons, and even-$n$ roses).

> [!question]- PPCT10. Lemniscate of Bernoulli
> The figure-eight two-loop polar curve $r^2 = a^2\cos 2\theta$ or $r^2 = a^2\sin 2\theta$, defined only where the right side is nonnegative, with total enclosed area $a^2$ (no $\pi$).


## Theory check

> [!question]- PPCC1. Why is $d^2y/dx^2$ NOT equal to $\ddot{y}/\ddot{x}$ for a parametric curve?
> Because $d^2y/dx^2 = \frac{d}{dx}(dy/dx)$ requires differentiating the quotient $\dot{y}/\dot{x}$ with respect to $t$ and multiplying by the chain-rule factor $dt/dx = 1/\dot{x}$, producing $(\dot{x}\ddot{y} - \dot{y}\ddot{x})/(\dot{x})^3$.

> [!question]- PPCC2. At $\theta = \pi$ on the cardioid $r = 2(1 + \cos\theta)$, both $dx/d\theta = 0$ and $dy/d\theta = 0$. Does the curve have no tangent, a vertical tangent, or a horizontal tangent there?
> It has a horizontal cusp tangent ($y = 0$). When both derivatives vanish, $dy/dx$ is $0/0$ and L'Hopital's rule gives $\lim_{\theta \to \pi} dy/dx = 0$.

> [!question]- PPCC3. Why does $\int_0^{\pi} y(t)\dot{x}(t)\,dt$ return a negative number for the upper half of the ellipse $x = a\cos t$, $y = b\sin t$?
> As $t$ runs from $0$ to $\pi$, $x$ moves right-to-left from $+a$ to $-a$ so $\dot{x} = -a\sin t < 0$. Swap the limits to $[\pi, 0]$ or take the absolute value to get positive area.

> [!question]- PPCC4. Why is $dr/d\theta$ not the slope of a polar tangent line, and what happens geometrically when $r'(\theta) = 0$ with $r(\theta) \neq 0$?
> $r' = dr/d\theta$ measures how fast radius changes with angle, not $dy/dx$. When $r' = 0$ and $r \neq 0$ (such as a petal tip or a circle $r = a$), $\tan\psi = r/r' \to \infty$, so $\psi = 90^\circ$ and the tangent is perpendicular to the radius vector.

> [!question]- PPCC5. What error occurs if you integrate $\frac{1}{2}\int_0^{2\pi} r^2\,d\theta$ for $r = 2(\sin\theta + \cos\theta)$ or the 3-petal rose $r = 6\sin 3\theta$?
> Both curves complete one full trace in an interval of length $\pi$, so integrating over $[0, 2\pi]$ traces every point twice and doubles the true area ($4\pi$ instead of $2\pi$, and $18\pi$ instead of $9\pi$).

> [!question]- PPCC6. Why is solving $r_1(\theta) = r_2(\theta)$ alone not enough to find all intersection points between two polar curves?
> Both curves can pass through the pole $r = 0$ at different angles (for example, $r = 2\sin\theta$ hits the pole at $\theta = 0$ while $r = 2\cos\theta$ hits it at $\theta = \pi/2$). Always check $r_1 = 0$ and $r_2 = 0$ separately.

> [!question]- PPCC7. What happens if you drop the absolute-value bars in $ds = 3a|\sin t\cos t|\,dt$ for the astroid on $[0, 2\pi]$, and why does cardioid perimeter have no $\pi$?
> Dropping absolute-value bars gives $0$ because $\sin t\cos t$ alternates signs across quadrants; you must split at zeros or use symmetry ($L = 6a$). For a cardioid, $ds = 2a|\cos(\theta/2)|\,d\theta$ integrates to $\sin(\theta/2)$ evaluated at $0$ and $\pi/2$, yielding an exact integer multiple $8a$ with no $\pi$.

> [!question]- PPCC8. Why must you integrate over only one half of a symmetric closed polar curve (such as $0 \le \theta \le \pi$ for $r = a(1 + \cos\theta)$ about $\theta = 0$) when finding surface area of revolution?
> Revolving the upper half already sweeps out the entire closed 3D surface once. Integrating over $[0, 2\pi]$ either double-counts the surface or cancels to zero when signed $y = r\sin\theta$ turns negative in the lower half-plane.
