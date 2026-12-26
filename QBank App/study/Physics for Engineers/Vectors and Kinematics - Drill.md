---
type: drill-set
generated: drill_to_md
drill: phys-vectors-and-kinematics
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Vectors and Kinematics"
companion: "[[Vectors and Kinematics - Reviewer]]"
tags:
  - drill
---
# Vectors and Kinematics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Vectors and Kinematics - Reviewer]].

## Formulas from memory

> [!question]- VKF1. 3D rectangular vector magnitude $A$, unit vector $\hat{\mathbf{u}}_A$, and direction cosine identity
> $$A = \sqrt{A_x^2 + A_y^2 + A_z^2}, \qquad \hat{\mathbf{u}}_A = \frac{\mathbf{A}}{|\mathbf{A}|} = \cos\alpha\,\hat{\mathbf{i}} + \cos\beta\,\hat{\mathbf{j}} + \cos\gamma\,\hat{\mathbf{k}}, \qquad \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$$ with $\cos\alpha = A_x/A$, $\cos\beta = A_y/A$, $\cos\gamma = A_z/A$.

> [!question]- VKF2. Law of cosines for the sum $|\mathbf{A} + \mathbf{B}|$ and difference $|\mathbf{A} - \mathbf{B}|$ of two vectors at tail-to-tail angle $\theta$, plus 2D component resultant
> $$|\mathbf{A} \pm \mathbf{B}| = \sqrt{A^2 + B^2 \pm 2AB\cos\theta}, \qquad R_x = \sum A_{ix}, \quad R_y = \sum A_{iy}, \quad R = \sqrt{R_x^2 + R_y^2}, \quad \theta_R = \operatorname{atan2}(R_y, R_x)$$

> [!question]- VKF3. Dot product $\mathbf{A}\cdot\mathbf{B}$, angle $\theta$ between vectors, and scalar and vector projections of $\mathbf{A}$ onto $\mathbf{B}$
> $$\mathbf{A}\cdot\mathbf{B} = AB\cos\theta = A_x B_x + A_y B_y + A_z B_z, \qquad \operatorname{comp}_{\mathbf{B}}\mathbf{A} = \frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|}, \qquad \operatorname{proj}_{\mathbf{B}}\mathbf{A} = \left(\frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}$$

> [!question]- VKF4. Cross product $\mathbf{A} \times \mathbf{B}$ component form, magnitude $|\mathbf{A} \times \mathbf{B}|$, and scalar triple product
> $$\mathbf{A}\times\mathbf{B} = (A_y B_z - A_z B_y)\hat{\mathbf{i}} - (A_x B_z - A_z B_x)\hat{\mathbf{j}} + (A_x B_y - A_y B_x)\hat{\mathbf{k}}, \qquad |\mathbf{A}\times\mathbf{B}| = AB\sin\theta$$ Scalar triple product: $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}$ (magnitude equals the parallelepiped volume).

> [!question]- VKF5. Calculus definitions of 1D velocity $v$, acceleration $a$ (time and position forms), displacement $\Delta x$, total distance $d$, and velocity change $\Delta v$
> $$v = \frac{dx}{dt}, \qquad a = \frac{dv}{dt} = \frac{d^2 x}{dt^2} = v\frac{dv}{dx}, \qquad \Delta x = \int_{t_1}^{t_2} v\,dt, \qquad d = \int_{t_1}^{t_2} |v|\,dt, \qquad \Delta v = \int_{t_1}^{t_2} a\,dt$$

> [!question]- VKF6. Four 1D constant-acceleration kinematic equations and standard gravitational acceleration $g$ in SI, CGS, and English units
> $$v = v_0 + at, \qquad \Delta x = v_0 t + \frac{1}{2}at^2, \qquad v^2 = v_0^2 + 2a\,\Delta x, \qquad \Delta x = \frac{v_0 + v}{2}\,t$$ with $g = 9.81\text{ m/s}^2 = 981\text{ cm/s}^2 = 32.2\text{ ft/s}^2$ downward.

> [!question]- VKF7. 3D vector kinematics ($\mathbf{r}, \mathbf{v}, \mathbf{a}$) and 2D projectile parametric equations from launch at $(0, 0)$
> $$\mathbf{v} = \frac{d\mathbf{r}}{dt}, \quad \mathbf{a} = \frac{d\mathbf{v}}{dt}; \qquad x = (V_0\cos\theta)t, \quad y = (V_0\sin\theta)t - \frac{1}{2}gt^2, \quad V_x = V_0\cos\theta, \quad V_y = V_0\sin\theta - gt$$

> [!question]- VKF8. General parabolic projectile trajectory equation $y(x)$ (time eliminated)
> $$y = x\tan\theta - \frac{g x^2}{2 V_0^2 \cos^2\theta}$$ where $y$ is signed vertical displacement relative to launch ($y > 0$ above, $y < 0$ below).

> [!question]- VKF9. Level-ground projectile time to peak $t_{\text{peak}}$, maximum height $y_{\max}$, total flight time $T$, horizontal range $R$, and maximum range $R_{\max}$
> $$t_{\text{peak}} = \frac{V_0\sin\theta}{g}, \quad y_{\max} = \frac{(V_0\sin\theta)^2}{2g}, \quad T = \frac{2V_0\sin\theta}{g}, \quad R = \frac{V_0^2\sin 2\theta}{g}, \quad R_{\max} = \frac{V_0^2}{g}\text{ at }\theta = 45^\circ$$

> [!question]- VKF10. Projectile slant range $R_{\text{up}}$ and $R_{\text{down}}$ on an inclined plane of angle $\beta$ (with launch angle $\alpha$ measured from the horizontal) and optimal launch angle
> $$R_{\text{up/down}} = \frac{2 V_0^2 \sin(\alpha \mp \beta)\cos\alpha}{g\cos^2\beta} \quad (-\text{ upslope},\ +\text{ downslope})$$ Maximum slant range occurs at $\alpha_{\text{opt}} = 45^\circ \pm \beta/2$, giving $R_{\max} = V_0^2 / [g(1 \pm \sin\beta)]$.

> [!question]- VKF11. Curvilinear normal-tangential acceleration components ($a_t, a_n$), total acceleration $a$, and instantaneous radius of curvature $\rho$ for $y = f(x)$
> $$a_t = \frac{dv}{dt} = r\alpha, \qquad a_n = \frac{v^2}{\rho} = r\omega^2, \qquad a = \sqrt{a_t^2 + a_n^2}, \qquad \rho = \frac{[1 + (dy/dx)^2]^{3/2}}{|d^2 y/dx^2|}$$

> [!question]- VKF12. Angular-linear links ($s, v, a_t, \omega$ from rpm $N$), constant-$\alpha$ equations, and relative velocity equation
> $$s = r\theta, \quad v = r\omega, \quad a_t = r\alpha, \quad \omega = \frac{2\pi N}{60}, \quad \omega_f = \omega_0 + \alpha t, \quad \theta = \omega_0 t + \frac{1}{2}\alpha t^2, \quad \omega_f^2 = \omega_0^2 + 2\alpha\theta$$ Relative velocity: $\mathbf{v}_A = \mathbf{v}_B + \mathbf{v}_{A/B}$ (so $\mathbf{v}_{A/B} = \mathbf{v}_A - \mathbf{v}_B = -\mathbf{v}_{B/A}$).


## Problems with fresh numbers

### VKP1

Three coplanar displacement vectors lie in the $xy$-plane: $\mathbf{A}$ has magnitude 50.0 m at $25^\circ$ above the $+x$-axis (Quadrant I), $\mathbf{B}$ has magnitude 55.0 m at $50^\circ$ above the $-x$-axis (Quadrant II), and $\mathbf{C}$ has magnitude 40.0 m at $35^\circ$ east of the $-y$-axis (Quadrant IV).

> [!question]- Part 1. Find the magnitude $R$ (m) and counterclockwise angle $\theta_R$ (deg from $+x$) of the resultant $\mathbf{R} = \mathbf{A} + \mathbf{B} + \mathbf{C}$.
> **Hint**
>
> Sum signed components $R_x = A\cos\alpha - B\cos\beta + C\sin\phi$ and $R_y = A\sin\alpha + B\sin\beta - C\cos\phi$, then $R = \sqrt{R_x^2 + R_y^2}$.
>
> **Work**
>
> $R_x = 45.315 + (-35.353) + 22.943 = 32.905\text{ m}$, $R_y = 21.131 + 42.132 + (-32.766) = 30.497\text{ m}$; $R = \sqrt{R_x^2 + R_y^2} = 44.86\text{ m}$, $\theta_R = \tan^{-1}(30.497/32.905) = 42.83^\circ$.
>
> **Answer:** $R = 44.86$ m; $theta_R = 42.83$ deg

> [!question]- Part 2. Find the magnitude $D$ (m) and signed angle $\theta_D$ (deg from $+x$, in Quadrant IV) of the difference $\mathbf{D} = \mathbf{A} - \mathbf{B}$.
> **Hint**
>
> Subtract components: $D_x = A_x - B_x$ and $D_y = A_y - B_y$, then $\theta_D = \tan^{-1}(D_y/D_x)$.
>
> **Work**
>
> $D_x = 45.315 - (-35.353) = 80.669\text{ m}$, $D_y = 21.131 - 42.132 = -21.002\text{ m}$; $D = \sqrt{D_x^2 + D_y^2} = 83.36\text{ m}$, $\theta_D = \tan^{-1}(-21.002/80.669) = -14.59^\circ$.
>
> **Answer:** $D = 83.36$ m; $theta_D = -14.59$ deg

### VKP2

Three 3D vectors (in meters) are given by $\mathbf{A} = 5\hat{\mathbf{i}} + 2\hat{\mathbf{j}} + 6\hat{\mathbf{k}}$, $\mathbf{B} = -1\hat{\mathbf{i}} + 1\hat{\mathbf{j}} - 5\hat{\mathbf{k}}$, and $\mathbf{C} = 4\hat{\mathbf{i}} - 3\hat{\mathbf{j}} + 1\hat{\mathbf{k}}$.

> [!question]- Part 1. Find the magnitude $|\mathbf{A}|$ (m) and the angle $\theta$ (deg) between $\mathbf{A}$ and $\mathbf{B}$.
> **Hint**
>
> Compute $|\mathbf{A}|$, $|\mathbf{B}|$, and $\mathbf{A}\cdot\mathbf{B}$; then $\theta = \cos^{-1}[(\mathbf{A}\cdot\mathbf{B})/(|\mathbf{A}||\mathbf{B}|)]$.
>
> **Work**
>
> $|\mathbf{A}| = 8.062\text{ m}$, $|\mathbf{B}| = 5.196\text{ m}$, $\mathbf{A}\cdot\mathbf{B} = -33.0\text{ m}^2$, so $\theta = \cos^{-1}(-0.7877) = 141.97^\circ$.
>
> **Answer:** $|A| = 8.062$ m; $theta = 141.97$ deg

> [!question]- Part 2. Find the signed scalar projection $\operatorname{comp}_{\mathbf{B}}\mathbf{A}$ (m) of $\mathbf{A}$ onto $\mathbf{B}$.
> **Hint**
>
> $\operatorname{comp}_{\mathbf{B}}\mathbf{A} = (\mathbf{A}\cdot\mathbf{B})/|\mathbf{B}|$.
>
> **Work**
>
> $\operatorname{comp}_{\mathbf{B}}\mathbf{A} = (-33.0)/(5.196) = -6.351\text{ m}$.
>
> **Answer:** $comp_B(A) = -6.351$ m

> [!question]- Part 3. Find the scalar triple product $(\mathbf{A} \times \mathbf{B})\cdot\mathbf{C}$ ($\text{m}^3$).
> **Hint**
>
> Expand $\mathbf{A}\times\mathbf{B}$ (remembering the minus sign on the $\hat{\mathbf{j}}$ cofactor), then dot with $\mathbf{C}$.
>
> **Work**
>
> $\mathbf{A}\times\mathbf{B} = (-16)\hat{\mathbf{i}} + (19)\hat{\mathbf{j}} + (7)\hat{\mathbf{k}}$, so $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C} = (-16)(4) + (19)(-3) + (7)(1) = -114.0\text{ m}^3$.
>
> **Answer:** $(A x B).C = -114.0$ m^3

### VKP3

(a) A particle moves along the $x$-axis according to $x(t) = 4.4t^3 - 8.4t$ (with $x$ in m and $t$ in s). (b) A second particle has velocity $v(t) = 12t^4 + 5/t\text{ cm/s}$.

> [!question]- Part 1. For particle (a), find the acceleration $a$ ($\text{m/s}^2$) at $t = 7.0\text{ s}$ and the direction-reversal time $t_{\text{rev}}$ (s).
> **Hint**
>
> Differentiate twice: $v = 3c_1 t^2 - c_2$ and $a = 6c_1 t$; set $v(t_{\text{rev}}) = 0$.
>
> **Work**
>
> $a(7.0) = 6(4.4)(7.0) = 184.80\text{ m/s}^2$; $t_{\text{rev}} = \sqrt{8.4 / [3(4.4)]} = 0.798\text{ s}$.
>
> **Answer:** $a(t) = 184.80$ m/s^2; $t_rev = 0.7977$ s

> [!question]- Part 2. For particle (a) from $t = 0$ to $t = 2.0\text{ s}$, find the net displacement $\Delta x$ (m) and total distance traveled $d$ (m).
> **Hint**
>
> Evaluate $x(0)$, $x(t_{\text{rev}})$, and $x(t_{\text{end}})$; split total distance at $t_{\text{rev}}$.
>
> **Work**
>
> $x(t_{\text{rev}}) = -4.467\text{ m}$, $x(2.0) = 18.400\text{ m}$, so $\Delta x = 18.40\text{ m}$ and $d = |-4.467| + |18.400 - (-4.467)| = 27.33\text{ m}$.
>
> **Answer:** $Delta_x = 18.40$ m; $d = 27.33$ m

> [!question]- Part 3. For particle (b), find the displacement $\Delta s$ (cm) between $t = 0.15\text{ s}$ and $t = 0.30\text{ s}$.
> **Hint**
>
> Integrate $\Delta s = [(k_1/5)t^5 + k_2\ln t]_{t_1}^{t_2}$.
>
> **Work**
>
> $\Delta s = \frac{12}{5}(0.30^5 - 0.15^5) + 5\ln(0.30/0.15) = 3.47\text{ cm}$.
>
> **Answer:** $Delta_s = 3.471$ cm

### VKP4

(a) A bicycle moving at 4.0 m/s brakes with constant deceleration 3.0 $\text{m/s}^2$ until it comes to rest. (b) A commuter train covers 1.40 km between stops in 90 s using symmetric acceleration and deceleration of 2.6 $\text{m/s}^2$ around a constant-speed cruise. (c) A stone is released from a balloon ascending at 6.5 m/s and hits the ground 7.5 s later ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. For the bicycle in (a), find the stopping time $t_{\text{stop}}$ (s) and the actual distance traveled $d$ (m) during the first 3.5 s.
> **Hint**
>
> Check $t_{\text{stop}} = v_0/a_b$; since $t_q > t_{\text{stop}}$, the bicycle stops early and covers $d = v_0^2/(2a_b)$.
>
> **Work**
>
> $t_{\text{stop}} = 4.0/3.0 = 1.33\text{ s} < 3.5\text{ s}$, so $d = (4.0)^2 / [2(3.0)] = 2.67\text{ m}$.
>
> **Answer:** $t_stop = 1.333$ s; $d = 2.667$ m

> [!question]- Part 2. For the train in (b), find the acceleration time $t_1$ (s) and maximum cruise speed $v_{\max}$ (km/h).
> **Hint**
>
> Trapezoid area gives $a_t t_1 (T - t_1) = L$; take the smaller root $t_1 < T/2$ and multiply $a_t t_1$ by $3.6$.
>
> **Work**
>
> $t_1 = [90 - \sqrt{90^2 - 4(1,400/2.6)}]/2 = 6.44\text{ s}$, $v_{\max} = (2.6)(6.444)(3.6) = 60.32\text{ km/h}$.
>
> **Answer:** $t_1 = 6.444$ s; $v_max = 60.32$ km/h

> [!question]- Part 3. For the balloon in (c), find its release altitude $h$ (m) above the ground.
> **Hint**
>
> With $+y$ upward, $0 - h = v_b t_f - \frac{1}{2}g t_f^2$, so $h = \frac{1}{2}g t_f^2 - v_b t_f$.
>
> **Work**
>
> $h = 0.5(9.81)(7.5)^2 - (6.5)(7.5) = 227.2\text{ m}$.
>
> **Answer:** $h = 227.2$ m

### VKP5

(a) Ball 1 is launched straight up at 65 m/s; Ball 2 is launched 5.5 s later from the same point to meet Ball 1 at $y = 160\text{ m}$ while Ball 1 is descending. (b) From the edge of a 55 m vertical cliff, a projectile is launched at $V_0 = 55\text{ m/s}$ and $\theta = 30^\circ$ above the horizontal ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. For the two-ball interception in (a), find Ball 1's descent time $t_{1,\text{down}}$ (s) and Ball 2's required launch speed $v_{02}$ (m/s).
> **Hint**
>
> Take the larger root of $\frac{1}{2}g t_1^2 - v_{01}t_1 + y_m = 0$, set $t_2 = t_{1,\text{down}} - \Delta t$, and solve $y_m = v_{02}t_2 - \frac{1}{2}gt_2^2$.
>
> **Work**
>
> $t_{1,\text{down}} = (65 + \sqrt{1,085.8})/9.81 = 9.98\text{ s}$, $t_2 = 4.48\text{ s}$, $v_{02} = [160 + 4.905(4.485)^2]/4.485 = 57.67\text{ m/s}$.
>
> **Answer:** $t_1,down = 9.985$ s; $v_02 = 57.67$ m/s

> [!question]- Part 2. For the cliff projectile in (b), find the maximum height $H_{\text{plain}}$ (m) above the plain below.
> **Hint**
>
> $H_{\text{plain}} = h_c + V_{0y}^2/(2g)$ with $V_{0y} = V_0\sin\theta$.
>
> **Work**
>
> $V_{0y} = 27.50\text{ m/s}$, $H_{\text{plain}} = 55 + (27.50)^2/(19.62) = 93.5\text{ m}$.
>
> **Answer:** $H_plain = 93.54$ m

> [!question]- Part 3. For the cliff projectile in (b), find total time of flight $T$ (s) and horizontal distance $R$ (m) from the cliff base.
> **Hint**
>
> Solve $4.905 T^2 - V_{0y} T - h_c = 0$ for the positive root $T$, then $R = V_{0x} T$.
>
> **Work**
>
> $T = [27.50 + \sqrt{(27.50)^2 + 19.62(55)}]/9.81 = 7.17\text{ s}$, $R = (47.63)(7.170) = 341.5\text{ m}$.
>
> **Answer:** $T = 7.170$ s; $R = 341.5$ m

### VKP6

(a) A particle moves along $\mathbf{r}(t) = (1\sin t)\hat{\mathbf{i}} + (2\cos t)\hat{\mathbf{j}} + 2t^2\hat{\mathbf{k}}\text{ m}$ (with $t$ in s and trig arguments in radians). (b) A projectile is fired at $V_0 = 80\text{ m/s}$ and horizontal angle $\alpha = 50^\circ$ up a hillside inclined at $\beta = 10^\circ$ ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. For the 3D space curve in (a), find the magnitudes $|\mathbf{v}(\pi)|$ (m/s) and $|\mathbf{a}(\pi)|$ ($\text{m/s}^2$) at $t = \pi\text{ s}$.
> **Hint**
>
> Differentiate in radian mode: $\mathbf{v}(\pi) = -A_1\hat{\mathbf{i}} + 2A_3\pi\hat{\mathbf{k}}$ and $\mathbf{a}(\pi) = A_2\hat{\mathbf{j}} + 2A_3\hat{\mathbf{k}}$.
>
> **Work**
>
> $|\mathbf{v}(\pi)| = \sqrt{(-1)^2 + (2\cdot2\pi)^2} = 12.61\text{ m/s}$; $|\mathbf{a}(\pi)| = \sqrt{2^2 + (2\cdot2)^2} = 4.47\text{ m/s}^2$.
>
> **Answer:** $|v(pi)| = 12.61$ m/s; $|a(pi)| = 4.472$ m/s^2

> [!question]- Part 2. For the upslope shot in (b), find the slant range $R_{\text{up}}$ (m) along the hill and the time of flight $T_{\text{up}}$ (s).
> **Hint**
>
> $R_{\text{up}} = 2V_0^2\sin(\alpha - \beta)\cos\alpha / (g\cos^2\beta)$ and $T_{\text{up}} = R_{\text{up}}\cos\beta / (V_0\cos\alpha)$.
>
> **Work**
>
> $R_{\text{up}} = 2(80)^2\sin(50-10)\cos(50)/[9.81\cos^2(10)] = 555.9\text{ m}$, $T_{\text{up}} = 10.65\text{ s}$.
>
> **Answer:** $R_up = 555.9$ m; $T_up = 10.65$ s

> [!question]- Part 3. If the same projectile is fired down the $10^\circ$ slope at $44^\circ$, find the downslope slant range when $44^\circ$ is measured (i) above the downward slope ($R_{\text{down,s}}$) and (ii) above the horizontal ($R_{\text{down,h}}$), both in m.
> **Hint**
>
> Above slope: $\alpha = \gamma - \beta$, giving $\sin\gamma\cos(\gamma - \beta)$; above horizontal: $\sin(\gamma + \beta)\cos\gamma$.
>
> **Work**
>
> $R_{\text{down,s}} = 2(80)^2\sin(44)\cos(44-10)/[9.81\cos^2(10)] = 774.8\text{ m}$; $R_{\text{down,h}} = 2(80)^2\sin(44+10)\cos(44)/[9.81\cos^2(10)] = 782.9\text{ m}$.
>
> **Answer:** $R_down,s = 774.8$ m; $R_down,h = 782.9$ m

### VKP7

(a) A flywheel starts from rest and accelerates uniformly to $\omega_f = 600\text{ rad/s}$ in 9 s. (b) A motorcycle enters a circular curve of radius $r = 100\text{ m}$ at $v_0 = 8\text{ m/s}$ while accelerating uniformly along the path at $a_t = 1.20\text{ m/s}^2$.

> [!question]- Part 1. For the flywheel in (a), find its angular acceleration $\alpha$ ($\text{rad/s}^2$), angular displacement $\theta$ (rad), and revolutions completed $N_{\text{rev}}$.
> **Hint**
>
> $\alpha = \omega_f / t$, $\theta = \frac{1}{2}\omega_f t$, and $N_{\text{rev}} = \theta/(2\pi)$.
>
> **Work**
>
> $\alpha = 600/9 = 66.67\text{ rad/s}^2$, $\theta = 0.5(600)(9) = 2,700.0\text{ rad}$, $N_{\text{rev}} = 2,700.0/(2\pi) = 429.7\text{ rev}$.
>
> **Answer:** $alpha = 66.67$ rad/s^2; $theta = 2,700.0$ rad; $N_rev = 429.7$ rev

> [!question]- Part 2. For the motorcycle in (b) at entry, find normal acceleration $a_{n,0}$ ($\text{m/s}^2$), total acceleration $a_0$ ($\text{m/s}^2$), and inward angle $\psi_0$ (deg from tangent).
> **Hint**
>
> $a_{n,0} = v_0^2/r$, $a_0 = \sqrt{a_t^2 + a_{n,0}^2}$, and $\psi_0 = \tan^{-1}(a_{n,0}/a_t)$.
>
> **Work**
>
> $a_{n,0} = 8^2/100 = 0.640\text{ m/s}^2$, $a_0 = \sqrt{1.20^2 + 0.640^2} = 1.360\text{ m/s}^2$, $\psi_0 = \tan^{-1}(0.640/1.20) = 28.07^\circ$.
>
> **Answer:** $a_n0 = 0.6400$ m/s^2; $a_0 = 1.360$ m/s^2; $psi_0 = 28.07$ deg

> [!question]- Part 3. For the motorcycle in (b) at $t = 4.0\text{ s}$ later, find $a_{n,t}$ ($\text{m/s}^2$), total acceleration $a_t'$ ($\text{m/s}^2$), and inward angle $\psi_t$ (deg).
> **Hint**
>
> Update speed $v = v_0 + a_t t$ first, then recompute $a_n = v^2/r$, $a$, and $\psi$.
>
> **Work**
>
> $v = 8 + (1.20)(4.0) = 12.80\text{ m/s}$, $a_{n,t} = 1.638\text{ m/s}^2$, $a = 2.031\text{ m/s}^2$, $\psi_t = 53.78^\circ$.
>
> **Answer:** $a_nt = 1.638$ m/s^2; $a_tot = 2.031$ m/s^2; $psi_t = 53.78$ deg

### VKP8

(a) A trench mortar fires a shell at $57^\circ$ above horizontal with muzzle speed $V_0 = 180\text{ ft/s}$ toward a tank advancing directly toward the mortar on level ground at $v_{\text{tank}} = 12\text{ ft/s}$ ($g = 32.2\text{ ft/s}^2$). (b) An aircraft maintains an airspeed of 320 mph while a steady wind blows toward the East at 35 mph, and the pilot wants a ground track of $\text{N}\,40^\circ\,\text{E}$.

> [!question]- Part 1. For the mortar in (a), find the shell flight time $T$ (s) and the required initial horizontal distance $d_0$ (ft) to the tank when firing.
> **Hint**
>
> $T = 2V_0\sin\theta / g$, and $d_0 = (V_0\cos\theta + v_{\text{tank}})T$.
>
> **Work**
>
> $T = 2(180)\sin(57^\circ)/32.2 = 9.38\text{ s}$, $d_0 = (180\cos57^\circ + 12)(9.376) = 1,031.7\text{ ft}$.
>
> **Answer:** $T = 9.376$ s; $d_0 = 1,031.7$ ft

> [!question]- Part 2. For the aircraft in (b), find the resulting ground speed $v_g$ (mph) and the compass heading angle $\theta_{\text{hdg}}$ (deg east of north).
> **Hint**
>
> Write $\mathbf{v}_{A/W} = (v_g\sin\phi - v_w)\hat{\mathbf{i}} + (v_g\cos\phi)\hat{\mathbf{j}}$, set $|\mathbf{v}_{A/W}| = v_{\text{air}}$ to solve for $v_g$, then $\theta_{\text{hdg}} = \tan^{-1}(v_{A/W,x}/v_{A/W,y})$.
>
> **Work**
>
> $v_g^2 - (45.00)v_g - 101,175 = 0 \implies v_g = 341.37\text{ mph}$; $v_{A/W,x} = 184.43\text{ mph}$, $v_{A/W,y} = 261.51\text{ mph}$, $\theta_{\text{hdg}} = \tan^{-1}(184.43/261.51) = 35.19^\circ\text{ E of N}$.
>
> **Answer:** $v_g = 341.37$ mph; $theta_hdg = 35.19$ deg


## Terms

> [!question]- VKT1. Statics vs. dynamics, and kinematics vs. kinetics
> Statics analyzes bodies at rest or in equilibrium; dynamics analyzes bodies in motion under forces. Dynamics splits into kinematics (geometry of motion without reference to forces) and kinetics (motion related to the forces causing it).

> [!question]- VKT2. Scalar quantity vs. vector quantity
> A scalar has magnitude only and adds algebraically (speed, distance, mass, time, energy, temperature). A vector has magnitude, direction, and sense along a line of action and obeys vector addition (displacement, velocity, acceleration, force, weight, momentum, torque).

> [!question]- VKT3. Unit vector ($\hat{\mathbf{u}}_A$) and direction cosines ($\cos\alpha, \cos\beta, \cos\gamma$)
> A unit vector $\hat{\mathbf{u}}_A = \mathbf{A}/|\mathbf{A}|$ is a dimensionless vector of length $1$ pointing along $\mathbf{A}$. Its rectangular components $(\cos\alpha, \cos\beta, \cos\gamma)$ are the cosines of the angles from $+x$, $+y$, and $+z$.

> [!question]- VKT4. Geometric meaning of the dot product, cross product, and scalar triple product
> $\mathbf{A}\cdot\mathbf{B}$ is a scalar ($0$ if perpendicular, negative if obtuse). $\mathbf{A}\times\mathbf{B}$ is a vector perpendicular to both factors by the right-hand rule with magnitude equal to the parallelogram area ($0$ if parallel). $|(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}|$ is the parallelepiped volume ($0$ if coplanar).

> [!question]- VKT5. Displacement ($\Delta x$) vs. distance traveled ($d$)
> Displacement $\Delta x = x_2 - x_1 = \int v\,dt$ is the signed net change in position; distance $d = \int |v|\,dt$ is the positive total path length covered. They agree in magnitude only when motion never reverses.

> [!question]- VKT6. Graphical slope and area rules connecting $x(t)$, $v(t)$, and $a(t)$
> Slopes differentiate ($x \to v \to a$): the slope of $x(t)$ is $v(t)$ and the slope of $v(t)$ is $a(t)$. Signed areas integrate ($a \to v \to x$): the area under $a(t)$ is $\Delta v$ and the signed area under $v(t)$ is $\Delta x$.

> [!question]- VKT7. Free fall vs. terminal speed
> In ideal free fall (no air drag), all bodies accelerate downward at constant $g$ regardless of mass. In air, upward drag increases with speed until it balances weight $W$, giving zero acceleration and constant downward terminal speed.

> [!question]- VKT8. Ideal projectile motion
> Two-dimensional motion under uniform downward gravity alone ($a_x = 0$, $a_y = -g$, drag neglected), producing a downward-opening parabola with constant horizontal velocity $V_x = V_0\cos\theta$.

> [!question]- VKT9. Tangential acceleration ($a_t$) vs. normal (centripetal) acceleration ($a_n$)
> Tangential acceleration $a_t = dv/dt$ acts along the path tangent $\hat{\mathbf{e}}_t$ and changes speed; normal acceleration $a_n = v^2/\rho$ points inward along $\hat{\mathbf{e}}_n$ toward the center of curvature and changes direction.

> [!question]- VKT10. Relative velocity ($\mathbf{v}_{A/B}$) and meteorological wind direction convention
> $\mathbf{v}_{A/B} = \mathbf{v}_A - \mathbf{v}_B$ is the velocity of $A$ measured from translating frame $B$. Meteorology states wind by the direction it blows from, whereas vector addition requires the direction it blows toward ($180^\circ$ opposite).


## Theory check

> [!question]- VKC1. Why does $|\mathbf{A} + \mathbf{B}|$ use $+2AB\cos\theta$ while $|\mathbf{A} - \mathbf{B}|$ uses $-2AB\cos\theta$ when $\theta$ is the tail-to-tail angle?
> In head-to-tail addition of $\mathbf{A}$ and $\mathbf{B}$, the interior triangle angle opposite the resultant is $180^\circ - \theta$, and $-\cos(180^\circ - \theta) = +\cos\theta$. For $\mathbf{A} - \mathbf{B}$, the triangle directly encloses angle $\theta$, keeping $-2AB\cos\theta$.

> [!question]- VKC2. What two angle errors occur when computing a 2D resultant direction or converting a compass bearing?
> First, $\tan^{-1}(R_y/R_x)$ returns values only in $(-90^\circ, +90^\circ)$, so you must add $180^\circ$ whenever $R_x < 0$ (Quadrants II and III). Second, compass bearings measure clockwise from $+y$ (North), so $v_x = v\sin\phi$ and $v_y = v\cos\phi$, opposite to standard math angles from $+x$.

> [!question]- VKC3. Why does plugging $t = 3.0\text{ s}$ directly into $v_0 t + \frac{1}{2}at^2$ give the wrong braking distance when $t_{\text{stop}} = 2.0\text{ s}$?
> The constant-acceleration formula assumes the braking acceleration continues past $v = 0$ and reverses the body backward for the extra $1.0\text{ s}$. Because friction brakes hold the body at rest once $v = 0$, you must cap time at $t_{\text{stop}} = v_0/|a|$ and use $d = v_0^2/(2|a|)$.

> [!question]- VKC4. At the highest point of a projectile trajectory, what are the velocity and acceleration?
> Vertical velocity is zero ($V_y = 0$), but total speed is nonzero ($V = V_x = V_0\cos\theta$) unless launched straight up, and acceleration remains $g$ downward (never zero).

> [!question]- VKC5. How do mass, complementary launch angles ($\theta$ and $90^\circ - \theta$), and air drag affect level-ground projectile motion?
> Ideal range depends only on $V_0$, $\theta$, and $g$, never on mass. Complementary angles produce the same level range because $\sin[2(90^\circ - \theta)] = \sin 2\theta$, though the steeper angle reaches greater height and flight time. Real air drag lowers speed, maximum height, and range.

> [!question]- VKC6. Why does $R = V_0^2\sin 2\theta / g$ fail for cliff shots, and what angle convention must be checked on inclined-plane projectile problems?
> $R = V_0^2\sin 2\theta / g$ requires $y = 0$ (equal launch and landing elevations); cliff shots land at $y = -h$ and require the full quadratic in $t$ or trajectory equation. On inclines, check whether the given angle is horizontal ($\alpha$) or slope-referenced ($\theta_{\text{slope}}$), since $\alpha = \theta_{\text{slope}} + \beta$ upslope and $\alpha = \theta_{\text{slope}} - \beta$ downslope.

> [!question]- VKC7. Is the acceleration of a body in uniform circular motion zero? Why is $a_t = V/t$ generally wrong?
> No: constant speed sets $a_t = dv/dt = 0$, but the turning velocity vector produces nonzero inward normal acceleration $a_n = v^2/r$. Also, $a_t = dv/dt = (V_f - V_0)/t$ for constant $a_t$; $V/t$ holds only when starting from rest ($V_0 = 0$).

> [!question]- VKC8. In a 2D river crossing, how does the minimum-time heading differ from the zero-drift heading, and when is zero drift impossible?
> Minimum time aims straight across ($\theta = 0^\circ$), giving $t_{\min} = W/v_{B/W}$ with downstream drift $v_W t_{\min}$. Zero drift aims upstream at $\sin\phi = v_W/v_{B/W}$ and is impossible whenever the current meets or exceeds boat speed ($v_W \ge v_{B/W}$).
