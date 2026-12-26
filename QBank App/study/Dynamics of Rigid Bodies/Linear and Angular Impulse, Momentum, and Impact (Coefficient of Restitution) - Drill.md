---
type: drill-set
generated: drill_to_md
drill: dyn-linear-and-angular-impulse-momentum
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Dynamics of Rigid Bodies
semester: 3rd Year - 1st Semester
topic: "Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution)"
companion: "[[Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) - Reviewer]]"
tags:
  - drill
---
# Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) - Reviewer]].

## Formulas from memory

> [!question]- IMPF1. Linear momentum, linear impulse, and the Principle of Linear Impulse and Momentum (including English $g_c$ form)
> $$\mathbf{L} = m\mathbf{v} = \frac{W}{g}\mathbf{v}, \qquad \mathbf{I} = \int_{t_1}^{t_2} \mathbf{F}\,dt = \mathbf{F}_{\text{avg}}\,\Delta t, \qquad m\mathbf{v}_1 + \sum \int_{t_1}^{t_2} \mathbf{F}\,dt = m\mathbf{v}_2$$ with units $\text{N}\cdot\text{s}$ ($\text{kg}\cdot\text{m/s}$) in SI and $\text{lb}_f\cdot\text{s}$ in English (divide $\text{lb}_m$ or $\text{lb}_f$ by $g_c = 32.2\ \text{ft/s}^2$).

> [!question]- IMPF2. Conservation of linear momentum for a system of particles and center-of-mass invariance from rest
> $$\sum m_i \mathbf{v}_{i1} = \sum m_i \mathbf{v}_{i2} \quad (\text{when } \sum \int \mathbf{F}_{\text{ext}}\,dt = \mathbf{0}), \qquad m_1 \Delta x_1 + m_2 \Delta x_2 = 0$$ Weights $W_i$ may replace $m_i$ directly in both equations because $g$ cancels.

> [!question]- IMPF3. Common velocity $v_c$, phase impulses, and coefficient of restitution $e$ in direct central impact
> $$v_c = \frac{m_A v_{A1} + m_B v_{B1}}{m_A + m_B}, \qquad e = \frac{\int R\,dt}{\int P\,dt} = \frac{v_{B2} - v_{A2}}{v_{A1} - v_{B1}}$$ where $\int P\,dt = m_A(v_{A1} - v_c)$ is the deformation impulse, $\int R\,dt = m_A(v_c - v_{A2})$ is the restitution impulse, and $0 \le e \le 1$.

> [!question]- IMPF4. Closed-form kinetic energy dissipated $\Delta T_{\text{loss}}$ in a 1D direct central impact
> $$\Delta T_{\text{loss}} = T_1 - T_2 = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}(1 - e^2)(v_{A1} - v_{B1})^2$$ Zero when $e = 1$ (elastic) and maximum when $e = 0$ (perfectly plastic).

> [!question]- IMPF5. Two-stage ballistic pendulum equations (post-impact speed $v_f$, vertical rise $h$, and maximum swing angle $\theta_{\max}$)
> $$v_f = \frac{m_b v_b}{m_b + M} = \frac{W_b v_b}{W_b + W_{\text{blk}} }, \qquad h = \frac{v_f^2}{2g}, \qquad \cos\theta_{\max} = 1 - \frac{h}{L}$$ Fractional KE lost during impact is $\frac{M}{m_b + M}$.

> [!question]- IMPF6. Drop-and-rebound on a fixed floor: $e$, $n$-th bounce height $h_n$, total distance $S_{\text{total}}$, and total time $t_{\text{total}}$
> $$e = \sqrt{\frac{h_1}{h_0}}, \qquad h_n = e^{2n}h_0, \qquad S_{\text{total}} = h_0\frac{1 + e^2}{1 - e^2}, \qquad t_{\text{total}} = \sqrt{\frac{2h_0}{g}}\,\frac{1 + e}{1 - e}$$

> [!question]- IMPF7. Smooth 2D oblique impact tangential rules and smooth-floor rebound angle formulas (floor vs. normal conventions)
> $$(v_{A2})_t = (v_{A1})_t, \qquad (v_{B2})_t = (v_{B1})_t$$ Smooth floor rebound: $e = \tan\theta\cot\beta = \frac{\tan\theta}{\tan\beta}$ (angles $\beta, \theta$ from the floor) or $e = \frac{\tan\alpha_1}{\tan\alpha_2}$ (angles $\alpha_1, \alpha_2$ from the normal).

> [!question]- IMPF8. Steady fluid-jet force on a vane, comparing single moving vane vs. Pelton bucket series
> $$\mathbf{F}_{\text{on vane}} = \dot{m}(\mathbf{v}_{\text{in}} - \mathbf{v}_{\text{out}}), \qquad F_x = \dot{m}_{\text{eff}}(v_j - u)(1 - \cos\theta_{\text{def}})$$ Single moving vane uses $\dot{m}_{\text{rel}} = \rho A(v_j - u)$ (max power at $u = v_j/3$); Pelton bucket series uses full $\dot{m} = \rho A v_j$ (max power at $u = v_j/2$).

> [!question]- IMPF9. Conveyor-belt mass accretion force/power and vertical Tsiolkovsky rocket equation with gravity loss
> Conveyor: $F = \dot{m}_{\text{in}} v$, $P = \dot{m}_{\text{in}} v^2$ (half to KE, half to slip heat). Rocket: $$T = \dot{m}_e v_e, \qquad v_{\text{burnout}} = v_0 + v_e\ln\!\left(\frac{m_0}{m_f}\right) - g t_b$$ where $t_b = (m_0 - m_f)/\dot{m}_e$.

> [!question]- IMPF10. Particle angular momentum $\mathbf{H}_O$, Principle of Angular Impulse and Momentum, and central-force conservation
> $$\mathbf{H}_O = \mathbf{r} \times m\mathbf{v} \quad (\text{2D: } H_O = d\,mv = mrv\sin\phi), \qquad (\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O\,dt = (\mathbf{H}_O)_2$$ Under central force ($\sum \mathbf{M}_O = \mathbf{0}$): $r_1 v_1 \sin\phi_1 = r_2 v_2 \sin\phi_2$.

> [!question]- IMPF11. Planar rigid-body angular momentum about $G$, fixed pivot $O$, arbitrary point $P$, and rolling contact point $C$
> $$H_G = I_G\omega, \qquad H_O = I_O\omega, \qquad H_P = I_G\omega + m v_G d, \qquad H_C = I_C\omega = (I_G + mR^2)\omega$$ For pure rolling without slipping, $I_C\omega_1 + \sum \int M_C\,dt = I_C\omega_2$ bypasses static friction $F_f$.

> [!question]- IMPF12. Eccentric impact on a stationary pivoted rigid body ($\omega_2$, $v_{s2}$), center of percussion $q$, and pin impulse ratio
> $$\omega_2 = \frac{m_s v_{s1} d(1 + e)}{I_O + m_s d^2}, \qquad v_{s2} = d\omega_2 - e v_{s1}, \qquad q = \frac{I_O}{m\bar{r}} = \bar{r} + \frac{k_G^2}{\bar{r}}, \qquad \frac{\int O_x\,dt}{\int F\,dt} = \frac{d}{q} - 1$$ For a uniform end-pivoted slender rod of length $L$, $q = \frac{2}{3}L$.


## Problems with fresh numbers

### IMPP1

A 1000 kg vehicle moving at 22.0 m/s applies a braking force that ramps linearly from 0 to 6.0 kN in 0.30 s, stays constant at 6.0 kN for 0.60 s, and drops linearly back to 0 in 0.30 s.

> [!question]- Part 1. Find the total braking impulse in $\text{kN}\cdot\text{s}$.
> **Hint**
>
> Compute the trapezoidal area under $F(t)$: $I = \frac{1}{2}F_{\max} t_1 + F_{\max} t_2 + \frac{1}{2}F_{\max} t_1 = F_{\max}(t_1 + t_2)$.
>
> **Work**
>
> $I = (6.0\text{ kN})(0.30 + 0.60)\text{ s} = 5.40\text{ kN}\cdot\text{s}$
>
> **Answer:** $I = 5.400$ kN*s

> [!question]- Part 2. Find the vehicle's final speed $v_2$ (m/s) and equivalent average braking force $F_{\text{avg}}$ (kN) over the 1.20 s interval.
> **Hint**
>
> $m v_1 - I = m v_2$ and $F_{\text{avg}} = I / \Delta t$.
>
> **Work**
>
> $v_2 = 22.0 - \frac{(5.40)(1000)}{ 1000 } = 16.60\text{ m/s}$, $F_{\text{avg}} = \frac{ 5.40 }{ 1.20 } = 4.50\text{ kN}$
>
> **Answer:** $v2 = 16.60$ m/s; $Favg = 4.500$ kN

### IMPP2

Sphere $A$ ($m_A = 2.5$ kg) moves rightward at $v_{A1} = +5.0$ m/s and collides head-on with sphere $B$ ($m_B = 5.0$ kg) moving leftward at $v_{B1} = -3.0$ m/s. The coefficient of restitution is $e = 0.75$. Take rightward as positive.

> [!question]- Part 1. Find the common velocity $v_c$ at maximum deformation and the post-impact velocities $v_{A2}$ and $v_{B2}$ in m/s.
> **Hint**
>
> $v_c = (m_A v_{A1} + m_B v_{B1})/(m_A + m_B)$, then solve $m_A v_{A2} + m_B v_{B2} = (m_A + m_B)v_c$ with $v_{B2} - v_{A2} = e(v_{A1} - v_{B1})$.
>
> **Work**
>
> $v_c = \frac{(2.5)(5.0) + (5.0)(-3.0)}{ 2.5 + 5.0 } = -0.33\text{ m/s}$; $v_{A2} = -4.33\text{ m/s}$, $v_{B2} = 1.67\text{ m/s}$
>
> **Answer:** $vc = -0.3333$ m/s; $vA2 = -4.333$ m/s; $vB2 = 1.667$ m/s

> [!question]- Part 2. Find the deformation impulse $\int P\,dt$ on sphere $A$ ($\text{N}\cdot\text{s}$) and the kinetic energy lost $\Delta T_{\text{loss}}$ (J).
> **Hint**
>
> $\int P\,dt = m_A(v_{A1} - v_c)$ and $\Delta T_{\text{loss}} = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}(1 - e^2)(v_{A1} - v_{B1})^2$.
>
> **Work**
>
> $\int P\,dt = (2.5)(5.0 - -0.33) = 13.33\text{ N}\cdot\text{s}$; $\Delta T_{\text{loss}} = 23.33\text{ J}$
>
> **Answer:** $Idef = 13.33$ N*s; $dT = 23.33$ J

### IMPP3

A 5.0 N bullet fired horizontally at 380 m/s embeds into a 700 N wooden block hanging at rest from a 1.60 m rope ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Find the common post-impact velocity $v_f$ (m/s) and the maximum vertical rise $h$ (m) of the block.
> **Hint**
>
> Stage 1 (momentum): $v_f = W_b v_b / (W_b + W_{\text{blk}})$. Stage 2 (energy): $h = v_f^2 / (2g)$.
>
> **Work**
>
> $v_f = \frac{(5.0)(380)}{ 5.0 + 700 } = 2.695\text{ m/s}$, $h = \frac{(2.695)^2}{2(9.81)} = 0.3702\text{ m}$
>
> **Answer:** $vf = 2.695$ m/s; $h = 0.3702$ m

> [!question]- Part 2. Find the maximum swing angle $\theta_{\max}$ (deg) and the percentage of initial kinetic energy lost during impact.
> **Hint**
>
> $\cos\theta_{\max} = 1 - h/L$ and fractional KE lost $= W_{\text{blk}}/(W_b + W_{\text{blk}})$.
>
> **Work**
>
> $\theta_{\max} = \cos^{-1}\left(1 - \frac{ 0.3702 }{ 1.60 }\right) = 39.8^\circ$; $\%\text{loss} = \frac{ 700 }{ 5.0 + 700 }\times 100 = 99.29\%$
>
> **Answer:** $theta_max = 39.77$ deg; $KE_loss = 99.29$ %

### IMPP4

A steel ball is dropped from rest at height $h_0 = 1.50$ m onto a heavy horizontal steel plate with coefficient of restitution $e = 0.70$ ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Find the rebound heights $h_1$ after the 1st bounce and $h_3$ after the 3rd bounce in meters.
> **Hint**
>
> $h_n = e^{2n} h_0$.
>
> **Work**
>
> $h_1 = (0.70)^2(1.50) = 0.735\text{ m}$, $h_3 = (0.70)^6(1.50) = 0.176\text{ m}$
>
> **Answer:** $h1 = 0.7350$ m; $h3 = 0.1765$ m

> [!question]- Part 2. Find the total vertical distance $S_{\text{total}}$ (m) traveled and total elapsed time $t_{\text{total}}$ (s) before coming to rest.
> **Hint**
>
> $S_{\text{total}} = h_0\frac{1+e^2}{1-e^2}$ and $t_{\text{total}} = \sqrt{\frac{2h_0}{g}}\frac{1+e}{1-e}$.
>
> **Work**
>
> $S_{\text{total}} = 1.50\frac{1 + (0.70)^2}{1 - (0.70)^2} = 4.38\text{ m}$, $t_{\text{total}} = \sqrt{\frac{2(1.50)}{9.81}}\frac{1 + 0.70 }{1 - 0.70 } = 3.13\text{ s}$
>
> **Answer:** $S_total = 4.382$ m; $t_total = 3.134$ s

### IMPP5

A smooth ball is thrown toward a smooth horizontal floor at $v_1 = 15.0$ m/s making an angle $\beta = 45^\circ$ with the horizontal floor. The coefficient of restitution is $e = 0.70$.

> [!question]- Part 1. Find the rebound angle $\theta$ measured from the horizontal floor in degrees.
> **Hint**
>
> For floor-referenced angles, $\tan\theta = e\tan\beta$.
>
> **Work**
>
> $\theta = \tan^{-1}(0.70\tan 45^\circ) = 34.99^\circ$
>
> **Answer:** $theta = 34.99$ deg

> [!question]- Part 2. Find the rebound speed $v_2$ in m/s.
> **Hint**
>
> $(v_2)_t = v_1\cos\beta$, $(v_2)_n = e v_1\sin\beta$, and $v_2 = \sqrt{(v_2)_t^2 + (v_2)_n^2}$.
>
> **Work**
>
> $(v_2)_t = 10.61\text{ m/s}$, $(v_2)_n = 7.42\text{ m/s}$, $v_2 = \sqrt{(10.61)^2 + (7.42)^2} = 12.95\text{ m/s}$
>
> **Answer:** $v2 = 12.95$ m/s

### IMPP6

A horizontal water jet ($\rho = 1{,}000\ \text{kg/m}^3$) of diameter $d = 30$ mm and speed $v_j = 22.0$ m/s strikes a smooth curved vane that deflects the stream through $160^\circ$ from the $+x$ direction ($+x$ rightward, $+y$ upward).

> [!question]- Part 1. For a stationary vane, find the horizontal force $F_x$ and vertical force $F_y$ (in N) exerted by the jet on the vane.
> **Hint**
>
> $\dot{m} = \rho A v_j$, $F_x = \dot{m} v_j(1 - \cos\theta_{\text{def}})$, and $F_y = -\dot{m} v_j\sin\theta_{\text{def}}$.
>
> **Work**
>
> $\dot{m} = 15.55\text{ kg/s}$; $F_x = (15.55)(22.0)(1 - \cos 160^\circ) = 663.6\text{ N}$, $F_y = -(15.55)(22.0)\sin 160^\circ = -117.0\text{ N}$
>
> **Answer:** $Fx = 663.6$ N; $Fy = -117.0$ N

> [!question]- Part 2. If the jet drives a series of Pelton buckets moving at $u = 8.0$ m/s in the $+x$ direction, find the horizontal thrust $F_{x,\text{series}}$ (N) and mechanical power $P$ (kW).
> **Hint**
>
> A bucket series intercepts full $\dot{m} = \rho A v_j$: $F_x = \dot{m}(v_j - u)(1 - \cos\theta_{\text{def}})$ and $P = F_x u$.
>
> **Work**
>
> $v_{\text{rel}} = 14.0\text{ m/s}$; $F_{x,\text{series}} = (15.55)(14.0)(1 - \cos 160^\circ) = 422.3\text{ N}$; $P = 422.3(8.0)/1000 = 3.38\text{ kW}$
>
> **Answer:** $Fx_series = 422.3$ N; $P = 3.378$ kW

### IMPP7

A vertical sounding rocket launches from rest with initial mass $m_0 = 6000$ kg and dry structure mass $m_f = 1400$ kg. Its engine burns propellant at $\dot{m}_e = 45$ kg/s with relative exhaust speed $v_e = 2800$ m/s. Neglect drag ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Find the rocket thrust $T$ (kN) and initial upward acceleration $a_0$ ($\text{m/s}^2$) at liftoff.
> **Hint**
>
> $T = \dot{m}_e v_e$ and $a_0 = (T - m_0 g)/m_0$.
>
> **Work**
>
> $T = (45)(2800)/1000 = 126.0\text{ kN}$; $a_0 = \frac{(126.0)(1000) - (6000)(9.81)}{ 6000 } = 11.19\text{ m/s}^2$
>
> **Answer:** $T = 126.0$ kN; $a0 = 11.19$ m/s^2

> [!question]- Part 2. Find the burn duration $t_b$ (s) and the burnout velocity $v_{\text{burnout}}$ (m/s).
> **Hint**
>
> $t_b = (m_0 - m_f)/\dot{m}_e$ and $v_{\text{burnout}} = v_e\ln(m_0/m_f) - g t_b$.
>
> **Work**
>
> $t_b = \frac{ 6000 - 1400 }{ 45 } = 102.2\text{ s}$; $v_{\text{burnout}} = 2800\ln\left(\frac{ 6000 }{ 1400 }\right) - 9.81(102.2) = 3,072.0\text{ m/s}$
>
> **Answer:** $tb = 102.2$ s; $v_burnout = 3,072.0$ m/s

### IMPP8

A uniform slender bar ($m_b = 5.0$ kg, $L = 0.90$ m) hangs vertically at rest from a smooth top pin $O$. A $0.80$ kg steel ball moving horizontally rightward at $v_{s1} = 22.0$ m/s strikes the bar at $d = 0.765$ m below $O$ with $e = 0.60$ ($+x$ rightward, CCW about $O$ positive).

> [!question]- Part 1. Find the bar's post-impact angular velocity $\omega_2$ (rad/s) and the ball's post-impact velocity $v_{s2}$ (m/s).
> **Hint**
>
> $I_O = \frac{1}{3}m_b L^2$, $\omega_2 = \frac{m_s v_{s1} d(1+e)}{I_O + m_s d^2}$, and $v_{s2} = d\omega_2 - e v_{s1}$.
>
> **Work**
>
> $I_O = 1.350\text{ kg}\cdot\text{m}^2$; $\omega_2 = \frac{(0.80)(22.0)(0.765)(1+0.60)}{ 1.350 + (0.80)(0.765)^2} = 11.848\text{ rad/s}$; $v_{s2} = (0.765)(11.848) - (0.60)(22.0) = -4.136\text{ m/s}$
>
> **Answer:** $w2 = 11.85$ rad/s; $vs2 = -4.136$ m/s

> [!question]- Part 2. Find the horizontal pin impulse $\int O_x\,dt$ ($\text{N}\cdot\text{s}$) on the bar and the center of percussion distance $q$ (m) from pin $O$.
> **Hint**
>
> $\int F\,dt = m_s(v_{s1} - v_{s2})$, $\int O_x\,dt = m_b \bar{r} \omega_2 - \int F\,dt$, and $q = I_O/(m_b \bar{r}) = \frac{2}{3}L$.
>
> **Work**
>
> $\int F\,dt = 20.909\text{ N}\cdot\text{s}$; $\int O_x\,dt = (5.0)(0.450)(11.848) - 20.909 = 5.75\text{ N}\cdot\text{s}$; $q = \frac{2}{3}(0.90) = 0.600\text{ m}$
>
> **Answer:** $Ox_imp = 5.750$ N*s; $q = 0.6000$ m


## Terms

> [!question]- IMPT1. Linear momentum ($\mathbf{L}$ or $\mathbf{P}$) and linear impulse ($\mathbf{I}$)
> Linear momentum is mass times velocity ($\mathbf{L} = m\mathbf{v}$). Linear impulse is the time integral of a force ($\mathbf{I} = \int_{t_1}^{t_2} \mathbf{F}\,dt$), equal to the signed area under the $F(t)$ curve.

> [!question]- IMPT2. Impulsive force vs. non-impulsive force
> An impulsive force is a very large force acting over a brief instant ($\Delta t \approx 10^{-3}$ s) that produces a finite impulse (contact or blast force). A non-impulsive force is a moderate force (weight, light spring, drag) whose impulse $F\Delta t$ vanishes as $\Delta t \to 0$.

> [!question]- IMPT3. Line of impact ($n$-axis) and plane of contact ($t$-axis)
> The line of impact ($n$-axis) is the common normal passing through the contact point perpendicular to the contacting surfaces; all impulsive contact forces act along $n$. The plane of contact ($t$-axis) is tangent to both surfaces and carries zero impulsive force when contact is smooth.

> [!question]- IMPT4. Direct central impact vs. oblique central impact
> Impact is central when both mass centers lie on the line of impact. It is direct when both initial velocities also lie along that line, and oblique when one or both initial velocities meet the line of impact at an angle.

> [!question]- IMPT5. Deformation phase and restitution phase of an impact
> During the deformation (compression) phase ($t_1$ to $t_c$), contact force $P(t)$ compresses both bodies until they share a common velocity $v_c$. During the restitution (recovery) phase ($t_c$ to $t_2$), restoring force $R(t)$ pushes them apart until separation.

> [!question]- IMPT6. Coefficient of restitution ($e$) and its three physical regimes
> The ratio of restitution impulse to deformation impulse ($0 \le e \le 1$): perfectly elastic ($e = 1$, KE conserved), inelastic ($0 < e < 1$, partial KE loss), and perfectly plastic ($e = 0$, bodies stick together at $v_c$ with maximum KE loss).

> [!question]- IMPT7. Ballistic pendulum
> A hanging block that catches a high-speed projectile in two distinct stages: a perfectly plastic impact ($e = 0$) governed strictly by horizontal momentum conservation, followed by an upward swing governed strictly by mechanical energy conservation.

> [!question]- IMPT8. Single moving vane vs. Pelton bucket series in steady fluid-jet impact
> A single moving vane retreats from the nozzle and intercepts only the reduced flow $\dot{m}_{\text{rel}} = \rho A(v_j - u)$, whereas a Pelton wheel's consecutive buckets intercept the full nozzle flow $\dot{m} = \rho A v_j$.

> [!question]- IMPT9. Angular momentum ($\mathbf{H}_O$) and central-force motion
> Angular momentum is the moment of linear momentum about a reference point $O$ ($\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}$). In central-force motion, every external force passes through $O$ ($\sum \mathbf{M}_O = \mathbf{0}$), so $\mathbf{H}_O$ is conserved.

> [!question]- IMPT10. Eccentric impact and center of percussion ($q$)
> Eccentric impact occurs when the line of impact misses the mass center of one or both colliding rigid bodies. The center of percussion ($q = I_O/(m\bar{r})$) is the unique strike distance from pivot $O$ that produces zero horizontal impulsive pin reaction ($\int O_x\,dt = 0$).


## Theory check

> [!question]- IMPC1. When must you divide weight by $g_c = 32.2\ \text{ft/s}^2$ in English impulse-momentum problems, and when can weights replace masses directly?
> Always divide by $g_c = 32.2\ \text{ft/s}^2$ when computing actual momentum in $\text{lb}_f\cdot\text{s}$ or impact force in $\text{lb}_f$. Weights may replace masses directly only in pure conservation or CM-invariance ratios ($\sum W_i v_{i1} = \sum W_i v_{i2}$ or $\sum W_i \Delta x_i = 0$) where $g$ cancels from every term.

> [!question]- IMPC2. In a ballistic pendulum, why can you NOT equate the bullet's initial kinetic energy directly to the block's final potential energy?
> Because embedding is a perfectly plastic collision ($e = 0$) that dissipates a fraction $\frac{M}{m_b + M}$ (often 95% to 99%) of the bullet's kinetic energy as heat and deformation. Mechanical energy is conserved only after impact during the upward swing.

> [!question]- IMPC3. For a perfectly elastic ($e = 1$) 1D impact against a stationary target ($v_{B1} = 0$), how does the striker behave when $m_A = m_B$, $m_A < m_B$, and $m_A > m_B$?
> For $m_A = m_B$, the striker stops dead and transfers all velocity to $B$. For $m_A < m_B$, the lighter striker rebounds backward ($v_{A2} < 0$). For $m_A > m_B$, the heavier striker keeps moving forward ($v_{A2} > 0$).

> [!question]- IMPC4. In an oblique bounce off a smooth horizontal floor with $e < 1$, how do the floor-referenced angle $\theta$ and normal-referenced angle $\alpha_2$ compare with incoming angles $\beta$ and $\alpha_1$?
> The tangential component stays unchanged while the normal component shrinks by $e$, flattening the bounce closer to the floor. Therefore the floor angle shrinks ($\theta < \beta$) while the normal angle grows ($\alpha_2 > \alpha_1$).

> [!question]- IMPC5. Why does a Pelton bucket series produce more power than a single moving vane at the same speed $u$, and what is the optimal $u/v_j$ ratio for each?
> Consecutive Pelton buckets intercept the full nozzle flow $\dot{m} = \rho A v_j$, whereas a single moving vane intercepts only $\dot{m}_{\text{rel}} = \rho A(v_j - u)$. Power peaks at $u = v_j/2$ for a Pelton bucket series and at $u = v_j/3$ for a single moving vane.

> [!question]- IMPC6. When material drops vertically onto a horizontal conveyor belt moving at constant speed $v$, why is the drive power double the rate of kinetic energy gained by the material?
> Required drive power is $P = Fv = \dot{m}_{\text{in}} v^2$, while the material gains kinetic energy at $\dot{T} = \frac{1}{2}\dot{m}_{\text{in}} v^2$. Exactly 50% of the drive power dissipates as impact slip friction as the material accelerates up to belt speed.

> [!question]- IMPC7. When blocks are pulled inward on a freely spinning turntable, or when a spinning clutch locks onto a stationary disk, what happens to angular momentum and rotational kinetic energy?
> External torque is zero, so angular momentum is conserved ($I_1\omega_1 = I_2\omega_2$) in both cases. Rotational kinetic energy is not conserved: pulling blocks inward increases KE (positive internal work), while clutch lockup decreases KE (friction heat).

> [!question]- IMPC8. During eccentric impact on a pivoted bar, why is linear momentum not conserved, and how does the pin impulse direction depend on strike distance $d$ relative to $q$?
> Linear momentum is not conserved because the fixed pivot exerts an external impulsive reaction $\int O_x\,dt$ (conserve $H_O$ instead and apply $e$ at contact point $C$). Striking above $q$ ($d < q$) makes the pin push opposite the blow; striking below $q$ ($d > q$) makes it push in the same direction; striking at $d = q$ gives zero pin impulse.
