---
type: drill-set
generated: drill_to_md
drill: dyn-kinematics-of-particles
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Kinematics of particles"
companion: "[[Kinematics of particles - Reviewer]]"
tags:
  - drill
---
# Kinematics of particles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Kinematics of particles - Reviewer]].

## Formulas from memory

> [!question]- KP1F1. Three differential equations linking rectilinear position $s$, velocity $v$, acceleration $a$, and time $t$
> $$v = \frac{ds}{dt}, \qquad a = \frac{dv}{dt} = \frac{d^2 s}{dt^2}, \qquad a\,ds = v\,dv$$ with $s$ in $\text{m}$ ($\text{ft}$), $v$ in $\text{m/s}$ ($\text{ft/s}$), and $a$ in $\text{m/s}^2$ ($\text{ft/s}^2$).

> [!question]- KP1F2. Four kinematic equations for rectilinear motion with constant acceleration $a_c$
> $$v_f = v_0 + a_c t, \qquad s - s_0 = v_0 t + \frac{1}{2}a_c t^2, \qquad v_f^2 = v_0^2 + 2a_c(s - s_0), \qquad s - s_0 = \frac{v_0 + v_f}{2}\,t$$ Valid only when $a_c$ is constant.

> [!question]- KP1F3. Vertical free-fall equations with $+y$ upward from the release point ($y_0 = 0$)
> $$v_y = v_{0y} - g t, \qquad y = v_{0y} t - \frac{1}{2}g t^2, \qquad v_y^2 = v_{0y}^2 - 2g y$$ with $g = 9.81\text{ m/s}^2$ (SI) or $32.2\text{ ft/s}^2$ (FPS).

> [!question]- KP1F4. Parabolic trajectory equation $y(x)$ for a projectile launched from $(0,0)$ at speed $v_0$ and angle $\theta$
> $$y = x\tan\theta - \frac{g x^2}{2 v_0^2 \cos^2\theta}$$ Valid for any target coordinate $(x, y)$, level or elevated.

> [!question]- KP1F5. Level-ground projectile time of flight $T$, maximum height $H$, and horizontal range $R$
> $$T = \frac{2 v_0 \sin\theta}{g}, \qquad H = \frac{v_0^2 \sin^2\theta}{2g}, \qquad R = \frac{v_0^2 \sin 2\theta}{g}$$ Requires $y_{\text{land}} = y_{\text{launch}}$; $R_{\max} = v_0^2/g$ at $\theta = 45^\circ$.

> [!question]- KP1F6. Slant range $R_{\text{inc}}$ and time of flight $t_{\text{hit}}$ for a projectile launched at $\theta$ onto an upslope incline of angle $\beta$
> $$R_{\text{inc}} = \frac{2 v_0^2 \cos\theta \sin(\theta - \beta)}{g \cos^2\beta}, \qquad t_{\text{hit}} = \frac{2 v_0 \sin(\theta - \beta)}{g \cos\beta}$$ Replace $\beta$ by $-\beta$ for a downward slope; optimal launch angle is $\theta_{\text{opt}} = 45^\circ + \beta/2$.

> [!question]- KP1F7. Normal-tangential ($n$-$t$) acceleration components and total acceleration magnitude
> $$a_t = \dot{v} = \frac{dv}{dt}, \qquad a_n = \frac{v^2}{\rho}, \qquad a = \sqrt{a_t^2 + a_n^2}$$ where $\mathbf{u}_t$ is tangent to the path and $\mathbf{u}_n$ points inward toward the center of curvature.

> [!question]- KP1F8. Radius of curvature $\rho$ for a plane curve $y = f(x)$
> $$\rho = \frac{\left[1 + \left(\frac{dy}{dx}\right)^2\right]^{3/2}}{\left|\frac{d^2 y}{dx^2}\right|}$$ in $\text{m}$ ($\text{ft}$).

> [!question]- KP1F9. Circular motion linear-angular coupling ($v, a_t, a_n$) and constant angular acceleration equations
> $$v = r\omega = \pi D N, \qquad a_t = r\alpha, \qquad a_n = \frac{v^2}{r} = r\omega^2$$ $$\omega_f = \omega_0 + \alpha t, \qquad \theta = \omega_0 t + \frac{1}{2}\alpha t^2, \qquad \omega_f^2 = \omega_0^2 + 2\alpha\theta$$ with $\theta$ in $\text{rad}$, $\omega$ in $\text{rad/s}$, and $\alpha$ in $\text{rad/s}^2$.

> [!question]- KP1F10. Velocity components and magnitude in polar and cylindrical $(r, \theta, z)$ coordinates
> $$v_r = \dot{r}, \qquad v_\theta = r\dot{\theta}, \qquad v_z = \dot{z}, \qquad v = \sqrt{\dot{r}^2 + (r\dot{\theta})^2 + \dot{z}^2}$$ with $\theta$ strictly in radians.

> [!question]- KP1F11. Acceleration components and magnitude in polar and cylindrical $(r, \theta, z)$ coordinates
> $$a_r = \ddot{r} - r\dot{\theta}^2, \qquad a_\theta = r\ddot{\theta} + 2\dot{r}\dot{\theta}, \qquad a_z = \ddot{z}, \qquad a = \sqrt{a_r^2 + a_\theta^2 + a_z^2}$$ where $-r\dot{\theta}^2$ is centripetal and $2\dot{r}\dot{\theta}$ is Coriolis acceleration.

> [!question]- KP1F12. Pulley cord-length constraint chain and translating-frame relative velocity and acceleration equations
> Pulley constraint from a fixed datum: $$\sum c_i s_i = L_{\text{const}} \implies \sum c_i v_i = 0 \implies \sum c_i a_i = 0$$ Relative motion (translating frame on $A$): $$\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}, \qquad \mathbf{a}_B = \mathbf{a}_A + \mathbf{a}_{B/A}$$


## Problems with fresh numbers

### KP1P1

A truck traveling at 114 km/h skids uniformly to a stop over a distance of 60 m after the brakes are applied.

> [!question]- Part 1. Find the constant acceleration $a$ in $\text{m/s}^2$ (signed, taking initial motion as positive).
> **Hint**
>
> Convert km/h to m/s by dividing by $3.6$, then use $v_f^2 = v_0^2 + 2a\Delta s$ with $v_f = 0$.
>
> **Work**
>
> $v_0 = 114/3.6 = 31.67\text{ m/s}$; $a = -v_0^2/(2s) = -(31.67)^2/(2\times 60) = -8.36\text{ m/s}^2$
>
> **Answer:** $a = -8.356$ m/s^2

> [!question]- Part 2. Find the stopping time $t$ in seconds.
> **Hint**
>
> Use $v_f = v_0 + a t$ with $v_f = 0$.
>
> **Work**
>
> $t = -v_0/a = -(31.67)/(-8.356) = 3.79\text{ s}$
>
> **Answer:** $t = 3.789$ s

### KP1P2

A stone is dropped from a balloon while the balloon is ascending steadily at 8.5 m/s. The stone hits the ground 9.5 s after release (use $g = 9.81\text{ m/s}^2$ and $+y$ upward).

> [!question]- Part 1. Find the height $h$ of the balloon above the ground at the instant of release in meters.
> **Hint**
>
> With $+y$ upward at release, $v_{0y} = +v_0$ and $y = -h = v_{0y}t - \frac{1}{2}gt^2$.
>
> **Work**
>
> $h = \frac{1}{2}(9.81)(9.5)^2 - (8.5)(9.5) = 361.93\text{ m}$
>
> **Answer:** $h = 361.93$ m

> [!question]- Part 2. Find the signed vertical velocity $v_y$ of the stone at impact in $\text{m/s}$ ($+y$ upward).
> **Hint**
>
> Use $v_y = v_{0y} - g t$.
>
> **Work**
>
> $v_y = 8.5 - (9.81)(9.5) = -84.70\text{ m/s}$
>
> **Answer:** $v_y = -84.70$ m/s

### KP1P3

A stone is dropped from rest from the deck of a bridge in still air. The sound of the splash reaches the deck 3.75 s later. Take the speed of sound as $c = 345\text{ m/s}$ and $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the free-fall time $t_1$ of the stone in seconds.
> **Hint**
>
> Combine $t_1 + t_2 = T$ with $t_2 = h/c = gt_1^2/(2c)$ to solve $\frac{g}{2c}t_1^2 + t_1 - T = 0$.
>
> **Work**
>
> $A = 9.81/(2\times 345) = 0.014217$; $t_1 = (-1 + \sqrt{1 + 4(0.014217)(3.75)})/(2\times 0.014217) = 3.569\text{ s}$
>
> **Answer:** $t_1 = 3.569$ s

> [!question]- Part 2. Find the height $h$ of the bridge deck above the water in meters.
> **Hint**
>
> Use $h = \frac{1}{2}g t_1^2$.
>
> **Work**
>
> $h = 0.5(9.81)(3.569)^2 = 62.48\text{ m}$
>
> **Answer:** $h = 62.48$ m

### KP1P4

An aircraft flying horizontally at 430 km/h at an altitude of 420 m releases a supply package. Neglect air resistance and use $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the horizontal distance $x$ from the release point to impact in meters.
> **Hint**
>
> Compute $t = \sqrt{2h/g}$ from vertical fall, then $x = v_{0x} t$ with $v_{0x}$ in m/s.
>
> **Work**
>
> $v_{0x} = 430/3.6 = 119.44\text{ m/s}$; $t = \sqrt{2(420)/9.81} = 9.253\text{ s}$; $x = (119.44)(9.253) = 1,105.3\text{ m}$
>
> **Answer:** $x = 1,105.3$ m

> [!question]- Part 2. Find the impact speed $v_f$ of the package in $\text{m/s}$.
> **Hint**
>
> Combine $v_x = v_{0x}$ and $v_{fy} = -g t$ via $v_f = \sqrt{v_{0x}^2 + v_{fy}^2}$.
>
> **Work**
>
> $v_{fy} = -9.81(9.253) = -90.78\text{ m/s}$; $v_f = \sqrt{(119.44)^2 + (-90.78)^2} = 150.0\text{ m/s}$
>
> **Answer:** $v_f = 150.0$ m/s

### KP1P5

A projectile is fired at $v_0 = 30\text{ m/s}$ at an elevation angle $\theta = 60^\circ$ above the horizontal from the foot of a hillside inclined upward at $\beta = 15^\circ$ above the horizontal ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the time of flight $t_{\text{hit}}$ until the projectile strikes the hillside in seconds.
> **Hint**
>
> Use $t_{\text{hit}} = \frac{2 v_0 \sin(\theta - \beta)}{g \cos\beta}$.
>
> **Work**
>
> $t_{\text{hit}} = \frac{2(30)\sin(60^\circ - 15^\circ)}{9.81\cos(15^\circ)} = 4.48\text{ s}$
>
> **Answer:** $t_hit = 4.477$ s

> [!question]- Part 2. Find the slant range $R_{\text{inc}}$ measured along the hillside in meters.
> **Hint**
>
> Use $R_{\text{inc}} = \frac{2 v_0^2 \cos\theta \sin(\theta - \beta)}{g \cos^2\beta}$.
>
> **Work**
>
> $R_{\text{inc}} = \frac{2(30)^2\cos(60^\circ)\sin(60^\circ - 15^\circ)}{9.81\cos^2(15^\circ)} = 69.5\text{ m}$
>
> **Answer:** $R_inc = 69.53$ m

### KP1P6

A particle moves along the parabolic path $y = 0.05x^2$ (with $x$ and $y$ in meters). As it passes $x = 8\text{ m}$, its speed is $v = 24\text{ m/s}$ and its speed is increasing at $a_t = 2.5\text{ m/s}^2$.

> [!question]- Part 1. Find the radius of curvature $\rho$ of the path at $x = 8\text{ m}$ in meters.
> **Hint**
>
> Compute $dy/dx = 2kx$ and $d^2y/dx^2 = 2k$, then $\rho = [1 + (dy/dx)^2]^{3/2}/|d^2y/dx^2|$.
>
> **Work**
>
> $dy/dx = 0.80$, $d^2y/dx^2 = 0.10$; $\rho = (1 + 0.80^2)^{3/2}/0.10 = 21.00\text{ m}$
>
> **Answer:** $rho = 21.00$ m

> [!question]- Part 2. Find the magnitude of the total acceleration $a$ in $\text{m/s}^2$.
> **Hint**
>
> Find $a_n = v^2/\rho$, then $a = \sqrt{a_t^2 + a_n^2}$.
>
> **Work**
>
> $a_n = 24^2/21.00 = 27.43\text{ m/s}^2$; $a = \sqrt{(2.5)^2 + (27.43)^2} = 27.54\text{ m/s}^2$
>
> **Answer:** $a = 27.54$ m/s^2

### KP1P7

A collar slides outward along a rotating slotted arm such that $r = 0.8t^2\text{ m}$ and $\theta = 0.40t^2\text{ rad}$, where $t$ is in seconds. Evaluate its motion at $t = 2.5\text{ s}$.

> [!question]- Part 1. Find the radial acceleration component $a_r$ in $\text{m/s}^2$ (signed, outward positive).
> **Hint**
>
> Use $a_r = \ddot{r} - r\dot{\theta}^2$ with $\dot{\theta}$ in rad/s.
>
> **Work**
>
> $r = 5.00\text{ m}$, $\ddot{r} = 1.60\text{ m/s}^2$, $\dot{\theta} = 2.00\text{ rad/s}$; $a_r = 1.60 - (5.00)(2.00)^2 = -18.40\text{ m/s}^2$
>
> **Answer:** $a_r = -18.40$ m/s^2

> [!question]- Part 2. Find the transverse acceleration component $a_\theta$ in $\text{m/s}^2$.
> **Hint**
>
> Include both angular acceleration and Coriolis terms: $a_\theta = r\ddot{\theta} + 2\dot{r}\dot{\theta}$.
>
> **Work**
>
> $\dot{r} = 4.00\text{ m/s}$, $\ddot{\theta} = 0.80\text{ rad/s}^2$; $a_\theta = (5.00)(0.80) + 2(4.00)(2.00) = 20.00\text{ m/s}^2$
>
> **Answer:** $a_theta = 20.00$ m/s^2

> [!question]- Part 3. Find the magnitude of the total acceleration $a$ in $\text{m/s}^2$.
> **Hint**
>
> Use $a = \sqrt{a_r^2 + a_\theta^2}$.
>
> **Work**
>
> $a = \sqrt{(-18.40)^2 + (20.00)^2} = 27.18\text{ m/s}^2$
>
> **Answer:** $a = 27.18$ m/s^2

### KP1P8

A river 500 m wide flows downstream at $v_W = 7.0\text{ km/h}$. A boat with a still-water speed of $v_{B/W} = 18.0\text{ km/h}$ aims upstream so that its resultant path goes straight across to the point directly opposite its launch point.

> [!question]- Part 1. Find the upstream heading angle $\theta$ measured from the straight-across line in degrees.
> **Hint**
>
> Cancel the current by setting $v_{B/W}\sin\theta = v_W$.
>
> **Work**
>
> $\theta = \arcsin(7.0/18.0) = 22.9^\circ$
>
> **Answer:** $theta = 22.89$ deg

> [!question]- Part 2. Find the crossing time $t$ in seconds.
> **Hint**
>
> Find resultant speed $v_B = \sqrt{v_{B/W}^2 - v_W^2}$, convert km/h to m/s ($\div 3.6$), then $t = W/v_B$.
>
> **Work**
>
> $v_B = \sqrt{18.0^2 - 7.0^2}/3.6 = 4.606\text{ m/s}$; $t = 500/4.606 = 108.5\text{ s}$
>
> **Answer:** $t = 108.5$ s


## Terms

> [!question]- KP1T1. Kinematics vs. kinetics
> **Kinematics** studies the geometry of motion (position, velocity, acceleration) without asking what forces cause it; **kinetics** relates forces to the resulting motion.

> [!question]- KP1T2. Particle (in engineering mechanics)
> A body idealized as a single moving point with mass but negligible size and rotational orientation for the motion being tracked.

> [!question]- KP1T3. Displacement ($\Delta s$) vs. total distance traveled ($s_T$)
> **Displacement** ($\Delta s = s_2 - s_1$) is the signed vector change from initial to final position; **total distance** ($s_T$) is the positive scalar sum of all monotonic path lengths across any direction reversals.

> [!question]- KP1T4. Average velocity vs. average speed
> **Average velocity** is $v_{\text{avg}} = \Delta s / \Delta t$, while **average speed** is $(v_{\text{sp}})_{\text{avg}} = s_T / \Delta t$; they match only when the particle does not reverse direction.

> [!question]- KP1T5. Terminal velocity (terminal speed)
> The constant vertical speed reached by a falling body in air when upward aerodynamic drag grows equal to its downward weight.

> [!question]- KP1T6. Erratic rectilinear motion
> Straight-line motion whose acceleration changes in stages (piecewise constant, linear, or empirical), analyzed across linked $a$-$t$, $v$-$t$, $s$-$t$, $v$-$s$, and $a$-$s$ graphs by slope and area rules.

> [!question]- KP1T7. Tangential acceleration ($a_t$) vs. normal acceleration ($a_n$)
> **Tangential acceleration** ($a_t = \dot{v}$) changes the speed (magnitude of $\mathbf{v}$) along the path; **normal (centripetal) acceleration** ($a_n = v^2/\rho$) bends the direction of $\mathbf{v}$ toward the center of curvature.

> [!question]- KP1T8. Radius of curvature ($\rho$)
> The radius of the osculating circle that best approximates a curved path at a given point; on a straight line $\rho \to \infty$, and on a circle $\rho = r$.

> [!question]- KP1T9. Coriolis acceleration ($2\dot{r}\dot{\theta}$)
> The transverse acceleration term in polar coordinates arising half from the rotating direction of radial velocity $\dot{r}\mathbf{u}_r$ and half from the changing magnitude of transverse speed $r\dot{\theta}$ as $r$ varies.

> [!question]- KP1T10. Absolute dependent motion vs. translating-frame relative motion
> **Dependent motion** couples particles through inextensible cord-length constraints ($\sum c_i s_i = L$); **relative motion** tracks one particle from a non-rotating frame attached to another ($\mathbf{v}_{B/A} = \mathbf{v}_B - \mathbf{v}_A$).


## Theory check

> [!question]- KP1C1. How do the signs of velocity $v$ and acceleration $a$ tell whether a particle in rectilinear motion is speeding up or slowing down?
> It **speeds up** when $v$ and $a$ have the **same sign**, and **slows down (decelerates)** when $v$ and $a$ have **opposite signs**.

> [!question]- KP1C2. What are the velocity and acceleration at the highest point (apex) of a vertical throw or projectile?
> Vertical velocity is zero ($v_y = 0$, while horizontal $v_x = v_0\cos\theta$ remains constant), but acceleration is still **$a_y = -g$ downward**, never zero.

> [!question]- KP1C3. Why is $v_{0y}$ not zero when a stone is dropped from an ascending balloon or elevator?
> Dropping means zero velocity relative to the carrier, so at release the stone inherits the carrier's upward velocity ($v_{0y} = +v_{\text{carrier}}$).

> [!question]- KP1C4. On level ground without air drag, how do complementary launch angles (such as $30^\circ$ and $60^\circ$) compare in range and maximum height?
> Complementary angles ($\theta_1 + \theta_2 = 90^\circ$) produce the **same horizontal range** $R$ because $\sin(180^\circ - 2\theta) = \sin 2\theta$, while the steeper angle reaches a greater maximum height and stays in the air longer.

> [!question]- KP1C5. When is the range formula $R = v_0^2 \sin 2\theta / g$ invalid, and what should you use instead?
> It is invalid whenever the target is above or below the launch elevation ($y \ne 0$). Instead, solve $y = (v_0\sin\theta)t - \frac{1}{2}g t^2$ for $t$ (or use the trajectory equation) and compute $x = (v_0\cos\theta)t$.

> [!question]- KP1C6. If a particle moves along a curve at constant speed, is its acceleration zero? What is the radius of curvature at the apex of a projectile?
> No: $a_t = 0$, but $a = a_n = v^2/\rho$ points inward toward the center of curvature. At a projectile's apex, $v = v_0\cos\theta$ and $a_n = g$, so $\rho_{\text{apex}} = (v_0\cos\theta)^2 / g$.

> [!question]- KP1C7. How do the directions of $\mathbf{u}_r$ and $\mathbf{u}_n$ differ on a circular path, and what angular unit is required in circular and polar formulas?
> $\mathbf{u}_r$ points **outward** from the pole ($a_r = -r\dot{\theta}^2$), whereas $\mathbf{u}_n$ points **inward** ($a_n = +v^2/r$), so $a_r = -a_n$. All linear-angular and polar formulas strictly require **radians**.

> [!question]- KP1C8. How does air resistance change the maximum height, range, impact speed, and shape of a projectile trajectory?
> Air drag reduces maximum height, horizontal range, and impact speed, making the trajectory asymmetric with a steeper descent than ascent.
