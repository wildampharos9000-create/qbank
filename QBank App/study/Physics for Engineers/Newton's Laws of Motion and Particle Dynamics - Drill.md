---
type: drill-set
generated: drill_to_md
drill: phys-newton-s-laws-of-motion-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Newton's Laws of Motion and Particle Dynamics"
companion: "[[Newton's Laws of Motion and Particle Dynamics - Reviewer]]"
tags:
  - drill
---
# Newton's Laws of Motion and Particle Dynamics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Newton's Laws of Motion and Particle Dynamics - Reviewer]].

## Formulas from memory

> [!question]- NLF1. Newton's Second Law in SI and in English Engineering units (with $g_c$)
> SI: $$\sum \mathbf{F} = \frac{d\mathbf{p}}{dt} = m\mathbf{a}$$ English Engineering: $$\sum \mathbf{F} = \frac{m\mathbf{a}}{g_c}$$ where $g_c = 32.174\text{ lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$.

> [!question]- NLF2. Weight formula in SI and in English Engineering units
> SI: $$W = mg$$ ($g \approx 9.81\text{ m/s}^2$). English Engineering: $$W = \frac{mg}{g_c}$$ with $m$ in $\text{lbm}$, $g$ in $\text{ft/s}^2$, and $W$ in $\text{lbf}$.

> [!question]- NLF3. Atwood machine acceleration $a$ and cord tension $T$ (with $m_2 > m_1$)
> $$a = \frac{m_2 - m_1}{m_2 + m_1} g, \qquad T = \frac{2 m_1 m_2}{m_1 + m_2} g = m_1(g + a)$$ with $m_1, m_2$ in $\text{kg}$ and $T$ in $\text{N}$.

> [!question]- NLF4. Apparent weight (scale reading $N$) inside an elevator with vertical acceleration $a_y$ (positive upward)
> $$N = m(g + a_y)$$ where $a_y > 0$ for upward acceleration and $a_y < 0$ for downward acceleration (or upward braking).

> [!question]- NLF5. Static friction bound, kinetic friction, angle of friction $\phi$, and angle of repose $\theta_r$
> $$0 \le f_s \le \mu_s N, \qquad f_k = \mu_k N, \qquad \tan\phi = \mu, \qquad \theta_r = \phi_s = \arctan(\mu_s)$$

> [!question]- NLF6. Flat belt (capstan) friction equation relating tight-side tension $T_1$ and slack-side tension $T_2$
> $$\frac{T_1}{T_2} = e^{\mu\beta} \quad \Longleftrightarrow \quad \ln\left(\frac{T_1}{T_2}\right) = \mu\beta$$ where contact wrap angle $\beta$ must be in **radians**.

> [!question]- NLF7. Linear fluid drag force, terminal speed $v_t$, time constant $\tau$, and velocity profile $v(t)$ from rest
> $$F_d = bv, \qquad v_t = \frac{mg}{b}, \qquad \tau = \frac{m}{b}, \qquad v(t) = v_t\left(1 - e^{-bt/m}\right)$$

> [!question]- NLF8. Quadratic aerodynamic drag force, terminal speed $v_t$, and velocity profile $v(t)$ from rest
> $$F_d = \frac{1}{2}\rho C_d A v^2, \qquad v_t = \sqrt{\frac{2mg}{\rho C_d A}}, \qquad v(t) = v_t\tanh\left(\frac{gt}{v_t}\right)$$ where $A$ is the projected frontal area ($\pi D^2/4$ for a sphere).

> [!question]- NLF9. D'Alembert dynamic equilibrium equation and normal centripetal force / REF magnitude
> $$\sum \mathbf{F} - m\mathbf{a} = \mathbf{0} \quad (\text{REF} = -m\mathbf{a}), \qquad F_n = m a_n = \frac{mv^2}{r} = m r \omega^2$$

> [!question]- NLF10. Conical pendulum cord tension $T$, angle relation $\tan\theta$, and revolution period $t$
> $$T = W\sec\theta, \qquad \tan\theta = \frac{v^2}{gr}, \qquad t = 2\pi\sqrt{\frac{h}{g}} = 2\pi\sqrt{\frac{L\cos\theta}{g}}$$ with $r = L\sin\theta$ and small-angle limit $t_{\max} = 2\pi\sqrt{L/g}$.

> [!question]- NLF11. Maximum safe speed on a flat (unbanked) circular curve and ideal banking angle $\theta$ (zero friction)
> Flat curve: $$v_{\max,\text{flat}} = \sqrt{\mu_s g r}$$ Ideally banked curve: $$\tan\theta = \frac{v^2}{gr} \implies v_{\text{ideal}} = \sqrt{gr\tan\theta}$$

> [!question]- NLF12. Rough banked highway curve equations for maximum speed $v_{\max}$ and minimum speed $v_{\min}$
> $$\tan(\theta + \phi) = \frac{v_{\max}^2}{gr}, \qquad \tan(\theta - \phi) = \frac{v_{\min}^2}{gr} \text{ (when } \theta > \phi\text{)}$$ where $\phi = \arctan(\mu_s)$.


## Problems with fresh numbers

### NLP1

A machine component has a mass of 230 lbm. Use $g_c = 32.174\text{ lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$, Earth gravity $g = 32.174\text{ ft/s}^2$, and lunar gravity $g_{\text{moon}} = 5.55\text{ ft/s}^2$.

> [!question]- Part 1. Find the weight of the component on the Moon in lbf.
> **Hint**
>
> $W_{\text{moon}} = m g_{\text{moon}} / g_c$
>
> **Work**
>
> $W_{\text{moon}} = (230)(5.55) / 32.174 = 39.67\text{ lbf}$
>
> **Answer:** $W_moon = 39.67$ lbf

> [!question]- Part 2. Find the cable tension $T$ required to accelerate the component vertically upward on Earth at 3.0 ft/s$^2$.
> **Hint**
>
> $T = W_{\text{earth}} + m a / g_c$
>
> **Work**
>
> $T = 230.00 + (230)(3.0)/32.174 = 251.45\text{ lbf}$
>
> **Answer:** $T = 251.45$ lbf

### NLP2

Two blocks of mass $m_1 = 4.0\text{ kg}$ and $m_2 = 7.0\text{ kg}$ hang from a light, inextensible cord over a smooth, massless pulley (Atwood machine). Use $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the acceleration magnitude $a$ of the blocks in $\text{m/s}^2$.
> **Hint**
>
> $a = \frac{m_2 - m_1}{m_2 + m_1} g$
>
> **Work**
>
> $a = \frac{7.0 - 4.0}{7.0 + 4.0}(9.81) = 2.675\text{ m/s}^2$
>
> **Answer:** $a = 2.675$ m/s^2

> [!question]- Part 2. Find the cord tension $T$ in N.
> **Hint**
>
> $T = m_1(g + a) = \frac{2 m_1 m_2 g}{m_1 + m_2}$
>
> **Work**
>
> $T = (4.0)(9.81 + 2.675) = 49.94\text{ N}$
>
> **Answer:** $T = 49.94$ N

### NLP3

Block $A$ ($m_A = 10.0\text{ kg}$) rests on a $40^\circ$ rough incline ($\mu_k = 0.30$) and connects by a light cord over a frictionless pulley to a hanging block $B$ ($m_B = 18.0\text{ kg}$). Block $B$ moves downward and pulls Block $A$ up the incline ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the acceleration $a$ of the system in $\text{m/s}^2$.
> **Hint**
>
> $a = (W_B - W_A\sin\theta - \mu_k W_A\cos\theta)/(m_A + m_B)$
>
> **Work**
>
> $W_B = 176.58\text{ N}$, $W_A\sin40^\circ = 63.06\text{ N}$, $f_A = 22.54\text{ N}$, so $a = (176.58 - 63.06 - 22.54)/(10.0 + 18.0) = 3.249\text{ m/s}^2$
>
> **Answer:** $a = 3.249$ m/s^2

> [!question]- Part 2. Find the cord tension $T$ in N.
> **Hint**
>
> $T = W_B - m_B a$
>
> **Work**
>
> $T = 176.58 - (18.0)(3.249) = 118.09\text{ N}$
>
> **Answer:** $T = 118.09$ N

### NLP4

A flat belt wraps around a stationary cylindrical drum over a contact arc of $270^\circ$ with static friction coefficient $\mu = 0.30$. The slack-side tension is $T_2 = 400\text{ N}$.

> [!question]- Part 1. Find the maximum tight-side tension $T_1$ just before slipping occurs, in N.
> **Hint**
>
> Convert $\beta$ to radians first: $\beta = \theta^\circ (\pi/180^\circ)$, then $T_1 = T_2 e^{\mu\beta}$.
>
> **Work**
>
> $\beta = 270^\circ(\pi/180^\circ) = 4.7124\text{ rad}$; $T_1 = 400\exp(0.30\times 4.7124) = 1,644.5\text{ N}$
>
> **Answer:** $T1 = 1,644.5$ N

### NLP5

A small sensor sphere of mass $m = 0.240\text{ kg}$ is released from rest in a viscous oil where linear drag obeys $F_d = bv$ with $b = 0.26\text{ N}\cdot\text{s/m}$ ($g = 9.81\text{ m/s}^2$; neglect buoyancy).

> [!question]- Part 1. Find the terminal speed $v_t$ in $\text{m/s}$.
> **Hint**
>
> $v_t = mg/b$
>
> **Work**
>
> $v_t = (0.240)(9.81)/0.26 = 9.055\text{ m/s}$
>
> **Answer:** $v_t = 9.055$ m/s

> [!question]- Part 2. Find the downward speed at $t = 1.30\text{ s}$, in $\text{m/s}$.
> **Hint**
>
> $v(t) = v_t(1 - e^{-t/\tau})$ with $\tau = m/b$
>
> **Work**
>
> $\tau = 0.240/0.26 = 0.923\text{ s}$; $v(1.30) = 9.055(1 - e^{-1.30/0.923}) = 6.841\text{ m/s}$
>
> **Answer:** $v(t) = 6.841$ m/s

> [!question]- Part 3. Find the time $t_{90\%}$ required to reach $90\%$ of $v_t$, in s.
> **Hint**
>
> $e^{-t/\tau} = 0.10 \implies t_{90\%} = -\tau\ln(0.10)$
>
> **Work**
>
> $t_{90\%} = -(0.923)\ln(0.10) = 2.125\text{ s}$
>
> **Answer:** $t_90 = 2.125$ s

### NLP6

A solid sphere of mass $m = 3.5\text{ kg}$ and diameter $D = 0.14\text{ m}$ ($C_d = 0.47$) is dropped from rest in air ($\rho = 1.225\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) under quadratic drag.

> [!question]- Part 1. Find its terminal velocity $v_t$ in $\text{m/s}$.
> **Hint**
>
> $A = \pi D^2/4$ and $v_t = \sqrt{2mg/(\rho C_d A)}$
>
> **Work**
>
> $A = \pi(0.14)^2/4 = 0.01539\text{ m}^2$; $v_t = \sqrt{2(3.5)(9.81)/(1.225\times 0.47\times 0.01539)} = 88.02\text{ m/s}$
>
> **Answer:** $v_t = 88.02$ m/s

> [!question]- Part 2. Find its downward speed $1.5\text{ s}$ after release, in $\text{m/s}$.
> **Hint**
>
> $v(t) = v_t\tanh(gt/v_t)$
>
> **Work**
>
> $gt/v_t = (9.81)(1.5)/88.02 = 0.1672$; $v(1.5) = 88.02\tanh(0.1672) = 14.58\text{ m/s}$
>
> **Answer:** $v(t) = 14.58$ m/s

### NLP7

A $0.50\text{ kg}$ bob swings as a conical pendulum on a $1.40\text{ m}$ cord inclined at $\theta = 35^\circ$ to the vertical ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the cord tension $T$ in N.
> **Hint**
>
> $T = W\sec\theta = mg/\cos\theta$
>
> **Work**
>
> $W = (0.50)(9.81) = 4.905\text{ N}$; $T = 4.905/\cos35^\circ = 5.988\text{ N}$
>
> **Answer:** $T = 5.988$ N

> [!question]- Part 2. Find the tangential speed $v$ of the bob in $\text{m/s}$.
> **Hint**
>
> $r = L\sin\theta$ and $v = \sqrt{gr\tan\theta}$
>
> **Work**
>
> $r = 1.40\sin35^\circ = 0.803\text{ m}$; $v = \sqrt{(9.81)(0.803)\tan35^\circ} = 2.349\text{ m/s}$
>
> **Answer:** $v = 2.349$ m/s

> [!question]- Part 3. Find the period of revolution $t$ in s.
> **Hint**
>
> $t = 2\pi\sqrt{h/g}$ with $h = L\cos\theta$
>
> **Work**
>
> $h = 1.40\cos35^\circ = 1.1468\text{ m}$; $t = 2\pi\sqrt{1.1468/9.81} = 2.148\text{ s}$
>
> **Answer:** $t = 2.148$ s

### NLP8

A highway curve has radius $r = 160\text{ m}$ and design speed $72\text{ km/h}$ ($g = 9.81\text{ m/s}^2$). Tire-road static friction is $\mu_s = 0.25$.

> [!question]- Part 1. If the curve were flat, find the maximum safe speed $v_{\text{flat}}$ in $\text{m/s}$.
> **Hint**
>
> $v_{\text{flat}} = \sqrt{\mu_s g r}$
>
> **Work**
>
> $v_{\text{flat}} = \sqrt{(0.25)(9.81)(160)} = 19.81\text{ m/s}$
>
> **Answer:** $v_flat = 19.81$ m/s

> [!question]- Part 2. Find the ideal banking angle $\theta$ (in degrees) for the design speed with zero lateral friction.
> **Hint**
>
> Convert $v$ to $\text{m/s}$ ($\div 3.6$), then $\theta = \arctan(v^2/(gr))$.
>
> **Work**
>
> $v_{\text{design}} = 72/3.6 = 20.00\text{ m/s}$; $\theta = \arctan(20.00^2/(9.81\times 160)) = 14.30^\circ$
>
> **Answer:** $theta = 14.30$ deg

> [!question]- Part 3. With that banking angle $\theta$ and $\mu_s = 0.25$, find the maximum safe speed $v_{\max}$ in $\text{m/s}$ before skidding outward.
> **Hint**
>
> $\phi = \arctan(\mu_s)$ and $v_{\max} = \sqrt{gr\tan(\theta + \phi)}$
>
> **Work**
>
> $\phi = \arctan(0.25) = 14.04^\circ$; $v_{\max} = \sqrt{(9.81)(160)\tan(14.30^\circ + 14.04^\circ)} = 29.09\text{ m/s}$
>
> **Answer:** $v_max = 29.09$ m/s


## Terms

> [!question]- NLT1. Inertial reference frame
> A non-accelerating coordinate frame (at rest or moving at constant velocity in a straight line) in which Newton's laws of motion hold directly without fictitious forces.

> [!question]- NLT2. Kinetics (vs. kinematics)
> The branch of dynamics that relates a body's acceleration directly to the applied forces and its mass, whereas kinematics describes only the geometry of motion.

> [!question]- NLT3. Inertia
> The natural tendency of matter to resist any change in its state of rest or uniform straight-line velocity, quantified by mass $m$.

> [!question]- NLT4. Mass vs. weight
> Mass ($m$) is the scalar quantity of matter and measure of translational inertia (invariant with location); weight ($W = mg$ or $mg/g_c$) is the local gravitational force on that mass.

> [!question]- NLT5. Free-Body Diagram (FBD)
> An isolated sketch of a single chosen body separated from all supports and contacts, showing every external force acting on that body along with coordinate axes and acceleration.

> [!question]- NLT6. Angle of friction ($\phi$) and angle of repose ($\theta_r$)
> The angle of friction $\phi$ is the angle between the total surface reaction $R = \sqrt{N^2 + f^2}$ and the normal line ($\tan\phi = \mu$). The angle of repose $\theta_r$ is the critical incline tilt at which sliding just begins ($\theta_r = \phi_s = \arctan\mu_s$).

> [!question]- NLT7. Terminal velocity ($v_t$)
> The steady vertical speed reached by a falling body when upward fluid drag (plus buoyancy, if significant) balances downward weight, reducing net force and acceleration to zero.

> [!question]- NLT8. Centripetal force
> The real net radially inward force ($\sum F_n = mv^2/r$) supplied by tension, gravity, normal force, or friction that produces inward normal acceleration along a curved path.

> [!question]- NLT9. D'Alembert's Principle and Reversed Effective Force (REF)
> A method that converts a dynamics problem into static equilibrium ($\sum \mathbf{F} - m\mathbf{a} = \mathbf{0}$) by adding the fictitious Reversed Effective Force ($\text{REF} = -m\mathbf{a}$) opposite the acceleration vector.

> [!question]- NLT10. Conical pendulum
> A bob on a cord of length $L$ sweeping out a horizontal circle of radius $r = L\sin\theta$ at constant speed while maintaining a steady angle $\theta$ from the vertical and height $h = L\cos\theta$.


## Theory check

> [!question]- NLC1. A crate sits at rest on a floor. Are its weight $\mathbf{W}$ and the floor's upward normal force $\mathbf{N}$ a Newton's Third Law action-reaction pair?
> No. Both $\mathbf{W}$ and $\mathbf{N}$ act on the same body (the crate). Action-reaction pairs always act on two different bodies and belong to the same physical interaction (Earth pulling crate vs. crate pulling Earth; floor pushing crate vs. crate pushing floor).

> [!question]- NLC2. An elevator moving upward slows down as it approaches the top floor. Does a bathroom scale under a passenger read more or less than $mg$?
> Less than $mg$. Moving upward while slowing down means acceleration points downward ($a_y < 0$), so $N = m(g + a_y) < mg$.

> [!question]- NLC3. Does equilibrium ($\sum \mathbf{F} = \mathbf{0}$) require a body to be at rest?
> No. Equilibrium means zero acceleration ($\mathbf{a} = \mathbf{0}$), which includes both static rest ($\mathbf{v} = \mathbf{0}$) and steady straight-line motion at constant velocity (dynamic equilibrium).

> [!question]- NLC4. If you double the mass of a block resting on a rough ramp, how do the normal force, maximum static friction, and angle of repose change?
> Both normal force ($N = mg\cos\theta$) and maximum static friction ($\mu_s mg\cos\theta$) double, while the angle of repose ($\theta_r = \arctan\mu_s$) stays unchanged because mass cancels out.

> [!question]- NLC5. Two solid steel spheres (diameters $5\text{ cm}$ and $10\text{ cm}$, identical $C_d$) fall in air under quadratic drag. Which reaches a higher terminal speed, and by what factor?
> The $10\text{ cm}$ sphere reaches a higher terminal speed by a factor of $\sqrt{2} \approx 1.414$, because $m \propto D^3$ and $A \propto D^2$, giving $v_t = \sqrt{2mg/(\rho C_d A)} \propto \sqrt{D}$.

> [!question]- NLC6. How does the inertial-frame view of circular motion differ from D'Alembert's Principle, and what is the common double-counting trap?
> In an inertial frame, real inward forces equal $mv^2/r$ (no outward force exists); in D'Alembert's convention, an outward normal REF ($mv^2/r$, called centrifugal force) is added to write $\sum F_{\text{inward}} - mv^2/r = 0$. Never place $mv^2/r$ on both sides of the same equation.

> [!question]- NLC7. On an icy road ($\mu_s \approx 0$), what happens to a car entering a banked curve of angle $\theta$ at the exact design speed $v = \sqrt{gr\tan\theta}$?
> It rounds the curve without skidding, because the horizontal component of the normal force ($N\sin\theta$) supplies $100\%$ of the required centripetal force $mv^2/r$ and zero lateral friction is needed.

> [!question]- NLC8. What happens to the revolution period of a conical pendulum as its angular speed decreases toward zero ($\theta \to 0$)?
> Because $t = 2\pi\sqrt{L\cos\theta/g}$ and $\cos\theta \to 1$ as $\theta \to 0$, the vertical height $h$ approaches $L$ and the period rises to its small-angle maximum bound $t_{\max} = 2\pi\sqrt{L/g}$.
