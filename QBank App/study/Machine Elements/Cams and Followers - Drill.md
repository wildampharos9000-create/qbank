---
type: drill-set
generated: drill_to_md
drill: melem-cams-and-followers
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Cams and Followers"
companion: "[[Cams and Followers - Reviewer]]"
tags:
  - drill
---
# Cams and Followers - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Cams and Followers - Reviewer]].

## Formulas from memory

> [!question]- CFF1. Segment duration $T$ of a cam motion segment from angle $\beta$ and constant cam speed $N$ (rpm) or $\omega$ (rad/s)
> $$T = \frac{\beta}{\omega} = \frac{\beta^\circ}{6N}$$ with $\omega = \frac{2\pi N}{60}$ rad/s, $\beta$ in radians, and $\beta^\circ$ in degrees.

> [!question]- CFF2. Follower velocity, acceleration, and jerk from angular derivatives at constant cam angular velocity $\omega$
> $$v = \omega \frac{ds}{d\theta}, \qquad a = \omega^2 \frac{d^2s}{d\theta^2}, \qquad j = \omega^3 \frac{d^3s}{d\theta^3}$$

> [!question]- CFF3. Peak velocity, acceleration, and jerk in terms of dimensionless coefficients $C_v$, $C_a$, $C_j$
> $$v_{\max} = C_v \frac{h\omega}{\beta} = C_v \frac{h}{T}, \qquad a_{\max} = C_a \frac{h\omega^2}{\beta^2} = C_a \frac{h}{T^2}, \qquad j_{\max} = C_j \frac{h\omega^3}{\beta^3} = C_j \frac{h}{T^3}$$

> [!question]- CFF4. Peak velocity and acceleration coefficients ($C_v$, $C_a$) for parabolic, SHM, and cycloidal motion
> Parabolic: $C_v = 2$, $C_a = 4$. SHM: $C_v = \frac{\pi}{2} \approx 1.571$, $C_a = \frac{\pi^2}{2} \approx 4.935$. Cycloidal: $C_v = 2$, $C_a = 2\pi \approx 6.283$ (and $C_j = 4\pi^2 \approx 39.48$).

> [!question]- CFF5. Simple harmonic motion (SHM) rise displacement, velocity, and acceleration in terms of $x = \theta/\beta$
> $$s = \frac{h}{2}(1 - \cos \pi x), \qquad v = \frac{\pi h\omega}{2\beta} \sin \pi x, \qquad a = \frac{\pi^2 h\omega^2}{2\beta^2} \cos \pi x$$

> [!question]- CFF6. Cycloidal rise displacement, velocity, acceleration, and jerk in terms of $x = \theta/\beta$
> $$s = h\left(x - \frac{\sin 2\pi x}{2\pi}\right), \quad v = \frac{h\omega}{\beta}(1 - \cos 2\pi x), \quad a = \frac{2\pi h\omega^2}{\beta^2}\sin 2\pi x, \quad j = \frac{4\pi^2 h\omega^3}{\beta^3}\cos 2\pi x$$

> [!question]- CFF7. 3-4-5 polynomial rise displacement equation $s(x)$ for a dwell-rise-dwell segment
> $$s = h(10x^3 - 15x^4 + 6x^5)$$ with $C_v = 1.875$, $C_a = 10/\sqrt{3} \approx 5.774$, and $C_j = 60$.

> [!question]- CFF8. Pressure angle $\phi$ for a translating roller follower (offset $\varepsilon$ and radial $\varepsilon = 0$)
> $$\tan\phi = \frac{ds/d\theta - \varepsilon}{s + \sqrt{R_p^2 - \varepsilon^2}}$$ For a radial follower ($\varepsilon = 0$): $$\tan\phi = \frac{ds/d\theta}{R_p + s} = \frac{v/\omega}{R_p + s}$$

> [!question]- CFF9. Relationship between prime-circle radius $R_p$, base-circle radius $R_b$, and roller radius $R_r$, plus minimum prime circle for a radial follower
> $$R_p = R_b + R_r$$ and $$R_{p,\min} = \max_{x \in [0,1]} \left[\frac{ds/d\theta}{\tan\phi_{\max}} - s\right]$$ For uniform velocity, $R_{p,\min} = \frac{h}{\beta \tan\phi_{\max}}$.

> [!question]- CFF10. Flat-faced translating follower: profile radius of curvature $\rho$ and minimum face half-width
> $$\rho = R_b + s + \frac{d^2s}{d\theta^2} > 0$$ (convexity requires $R_b > -(s + s'')_{\min}$), and minimum face half-width is $(ds/d\theta)_{\max} = C_v h / \beta$ plus allowance.

> [!question]- CFF11. Pitch-curve radius of curvature $\rho_p$ (polar form), cam profile radius $\rho_c$, and undercutting condition for a roller follower
> $$\rho_p = \frac{(r^2 + r'^2)^{3/2}}{r^2 + 2r'^2 - r r''}$$ with $r = R_p + s$, $\rho_c = \rho_p - R_r$ on convex regions; undercutting occurs if $\rho_{p,\min} < R_r$.

> [!question]- CFF12. Roller-cam wear contact width $b$, involute cam rise relation, and spring-closed follower contact force $N$
> $$b = \frac{NP}{K_c}\left(\frac{1}{r_1} + \frac{1}{r_2}\right), \qquad s = R_b\theta, \qquad N(\theta) = m a(\theta) + k[\delta_0 + s(\theta)] \ge 0$$


## Problems with fresh numbers

### CFP1

A dwell-rise-dwell-return disk cam turns at 270 rpm. The follower rises 35 mm over 75 degrees of cam rotation using cycloidal motion.

> [!question]- Part 1. Find the peak velocity $v_{\max}$ (m/s) and peak acceleration $a_{\max}$ ($\text{m/s}^2$) during the rise.
> **Hint**
>
> Use $\omega = 2\pi N/60$, $\beta$ in radians, $v_{\max} = 2h\omega/\beta$, and $a_{\max} = 2\pi h\omega^2/\beta^2$.
>
> **Work**
>
> $\omega = 2\pi(270)/60 = 28.274\text{ rad/s}$, $\beta = 75^\circ = 1.3090\text{ rad}$. $v_{\max} = 2(0.035)(28.274)/1.3090 = 1.512\text{ m/s}$, $a_{\max} = 2\pi(0.035)(28.274)^2/(1.3090)^2 = 102.60\text{ m/s}^2$.
>
> **Answer:** $v_max = 1.512$ m/s; $a_max = 102.60$ m/s^2

> [!question]- Part 2. Find the displacement $s$ (mm) and velocity $v$ (m/s) at $\theta = 22.5^\circ$ on the rise.
> **Hint**
>
> With $x = \theta/\beta$, use $s = h(x - \sin(2\pi x)/(2\pi))$ and $v = (h\omega/\beta)(1 - \cos(2\pi x))$.
>
> **Work**
>
> $x = 22.5/75 = 0.3000$. $s = 35(0.3000 - \sin(2\pi\cdot0.3000)/(2\pi)) = 5.20\text{ mm}$, $v = (0.035\cdot28.274/1.3090)(1 - \cos(2\pi\cdot0.3000)) = 0.990\text{ m/s}$.
>
> **Answer:** $s = 5.202$ mm; $v = 0.9896$ m/s

### CFP2

A radial cam turning at 200 rpm raises a follower 3.50 in. during 120 degrees of cam rotation.

> [!question]- Part 1. Find the rise time $T$ in seconds.
> **Hint**
>
> $T = \beta/\omega = \beta^\circ/(6N)$.
>
> **Work**
>
> $T = 120/(6 \times 200) = 0.1000\text{ s}$.
>
> **Answer:** $T = 0.1000$ s

> [!question]- Part 2. Find the peak acceleration $a_{\max}$ in $\text{in/s}^2$ for parabolic motion and for simple harmonic motion (SHM).
> **Hint**
>
> Use $a_{\max} = C_a h/T^2$ with $C_a = 4$ (parabolic) and $C_a = \pi^2/2$ (SHM).
>
> **Work**
>
> Parabolic: $a_{\max} = 4(3.50)/(0.1000)^2 = 1,400.0\text{ in/s}^2$. SHM: $a_{\max} = (\pi^2/2)(3.50)/(0.1000)^2 = 1,727.2\text{ in/s}^2$.
>
> **Answer:** $a_max (parabolic) = 1,400.0$ in/s^2; $a_max (SHM) = 1,727.2$ in/s^2

### CFP3

A cam follower must rise 60 mm in 90 degrees of cam rotation without exceeding a peak acceleration of 45 $\text{m/s}^2$.

> [!question]- Part 1. Find the maximum allowable cam speed $N_{\text{cyc}}$ in rpm for cycloidal motion.
> **Hint**
>
> Solve $a_{\max} = C_a h \omega^2 / \beta^2$ for $\omega$ with $C_a = 2\pi$, then convert to rpm.
>
> **Work**
>
> $\beta = 1.5708\text{ rad}$, $h = 0.060\text{ m}$. $\omega = 1.5708\sqrt{ 45/(2\pi \times 0.060) } = 17.16\text{ rad/s}$, so $N_{\text{cyc}} = 60\omega/(2\pi) = 163.9\text{ rpm}$.
>
> **Answer:** $N_cyc = 163.9$ rpm

> [!question]- Part 2. Find the maximum allowable cam speed $N_{\text{SHM}}$ in rpm if simple harmonic motion is used instead.
> **Hint**
>
> Use $C_a = \pi^2/2$ in $\omega = \beta\sqrt{a_{\max}/(C_a h)}$.
>
> **Work**
>
> $\omega_{\text{SHM}} = 1.5708\sqrt{ 45/((\pi^2/2) \times 0.060) } = 19.36\text{ rad/s}$, so $N_{\text{SHM}} = 184.9\text{ rpm}$.
>
> **Answer:** $N_SHM = 184.9$ rpm

### CFP4

An involute cam has a base-circle diameter of 3.0 in. and drives a flat-faced follower tangent to the base circle.

> [!question]- Part 1. Through how many degrees must the cam turn to raise the follower 1.25 in.?
> **Hint**
>
> Use $R_b = D_b/2$ and $s = R_b \theta$ (with $\theta$ in radians), then convert to degrees.
>
> **Work**
>
> $R_b = 3.0/2 = 1.50\text{ in.}$, $\theta = 1.25/1.50 = 0.8333\text{ rad} = 47.75^\circ$.
>
> **Answer:** $theta = 47.75$ deg

### CFP5

A roller follower rises 40 mm in 75 degrees with cycloidal motion on a cam with prime-circle radius $R_p = 45$ mm.

> [!question]- Part 1. At the midpoint of the rise ($x = 0.5$, where $s = h/2$ and $ds/d\theta = 2h/\beta$), find the pressure angle $\phi_{\text{rad}}$ in degrees for a radial follower ($\varepsilon = 0$).
> **Hint**
>
> $\tan\phi = (ds/d\theta)/(R_p + s)$.
>
> **Work**
>
> $\beta = 1.3090\text{ rad}$, $s = 20.0\text{ mm}$, $ds/d\theta = 2(40)/1.3090 = 61.12\text{ mm/rad}$. $\phi_{\text{rad}} = \arctan(61.12/(45 + 20.0)) = 43.24^\circ$.
>
> **Answer:** $phi (radial) = 43.24$ deg

> [!question]- Part 2. Find the pressure angle $\phi_{\text{off}}$ in degrees at $x = 0.5$ if the follower is given a favourable offset of $\varepsilon = +6$ mm.
> **Hint**
>
> $\tan\phi = (ds/d\theta - \varepsilon)/(s + \sqrt{R_p^2 - \varepsilon^2})$.
>
> **Work**
>
> $\tan\phi_{\text{off}} = (61.12 - 6)/(20.0 + \sqrt{ 45^2 - 6^2 })$, giving $\phi_{\text{off}} = 40.47^\circ$.
>
> **Answer:** $phi (offset) = 40.47$ deg

### CFP6

A flat-faced translating follower rises 30 mm with cycloidal motion over 120 degrees on a cam with base-circle radius $R_b = 85$ mm.

> [!question]- Part 1. Find the minimum face half-width $(ds/d\theta)_{\max}$ in mm (excluding allowance).
> **Hint**
>
> For cycloidal motion, $C_v = 2$, so $(ds/d\theta)_{\max} = 2h/\beta$.
>
> **Work**
>
> $\beta = 2.0944\text{ rad}$. $(ds/d\theta)_{\max} = 2(30)/2.0944 = 28.65\text{ mm}$.
>
> **Answer:** $half-width = 28.65$ mm

> [!question]- Part 2. At the peak deceleration point $x = 3/4$ (where $\sin 2\pi x = -1$), find $s'' = d^2s/d\theta^2$ ($\text{mm/rad}^2$, signed) and the cam profile radius of curvature $\rho$ (mm).
> **Hint**
>
> For cycloidal rise at $x=3/4$, $s = h(0.75 + 1/(2\pi))$, $s'' = -2\pi h/\beta^2$, and $\rho = R_b + s + s''$.
>
> **Work**
>
> $s = 27.27\text{ mm}$, $s'' = -2\pi(30)/(2.0944)^2 = -42.97\text{ mm/rad}^2$, so $\rho = 85 + 27.27 + (-42.97) = 69.30\text{ mm}$.
>
> **Answer:** $s'' = -42.97$ mm/rad^2; $rho = 69.30$ mm

### CFP7

The normal contact force between a 0.625-in.-diameter hardened-steel roller and a cast-iron cam is $P = 70$ lb where the cam profile radius of curvature is 1.25 in. Take load-stress factor $K_c = 750$ psi and factor of safety $N = 1.25$.

> [!question]- Part 1. Find the curvature sum $(1/r_1 + 1/r_2)$ in $\text{in}^{-1}$ and the minimum contact width $b$ in inches.
> **Hint**
>
> Use roller radius $r_1 = d_r/2$ (not diameter) and $b = (NP/K_c)(1/r_1 + 1/r_2)$.
>
> **Work**
>
> $r_1 = 0.625/2 = 0.3125\text{ in.}$, $1/r_1 + 1/r_2 = 4.0000\text{ in}^{-1}$. $b = (1.25)(70)(4.0000)/750 = 0.467\text{ in.}$
>
> **Answer:** $1/r1 + 1/r2 = 4.000$ in^-1; $b = 0.4667$ in

### CFP8

A cycloidal rise of 15 mm over 90 degrees drives a follower of effective mass 0.6 kg held by a spring of rate $k = 4.5$ N/mm with preload compression $\delta_0 = 7$ mm. The cam turns at 220 rpm (neglect gravity and friction).

> [!question]- Part 1. At the peak deceleration point ($x = 3/4$), find the signed inertia force $m a$ (N) and the cam-follower contact force $N_c$ (N).
> **Hint**
>
> At $x = 3/4$ on a cycloidal rise, $a = -2\pi h\omega^2/\beta^2$, $s = h(0.75 + 1/(2\pi))$, and $N_c = ma + k(\delta_0 + s)$.
>
> **Work**
>
> $\omega = 23.038\text{ rad/s}$, $\beta = 1.5708\text{ rad}$. $ma = -12.16\text{ N}$, $s = 13.64\text{ mm}$, $F_s = 4.5(7 + 13.64) = 92.87\text{ N}$, so $N_c = -12.16 + 92.87 = 80.70\text{ N}$.
>
> **Answer:** $m*a = -12.16$ N; $N_c = 80.70$ N

> [!question]- Part 2. Find the spring force $F_{\text{top}}$ (N) at the top of the stroke.
> **Hint**
>
> $F_{\text{top}} = k(\delta_0 + h)$.
>
> **Work**
>
> $F_{\text{top}} = 4.5(7 + 15) = 99.0\text{ N}$.
>
> **Answer:** $F_top = 99.00$ N


## Terms

> [!question]- CFT1. Higher pair (in a cam-follower mechanism)
> A kinematic pair with point or line contact (such as a cam and roller or knife-edge follower), unlike lower pairs (revolute, prismatic) which have surface contact.

> [!question]- CFT2. Radial (disk) cam vs. cylindrical (barrel) cam
> A radial (disk) cam moves the follower in a plane perpendicular to the cam axis; a cylindrical cam moves the follower in a plane parallel to the cam axis.

> [!question]- CFT3. Force closure vs. form closure (positive drive)
> Force closure uses an external force (spring or gravity) to keep follower contact; form closure uses a groove or conjugate cam pair to constrain the follower in both directions without a spring.

> [!question]- CFT4. Trace point and pitch curve
> The trace point is the follower reference point (knife edge, roller center, or spherical-face center). The pitch curve is the path of the trace point relative to the cam.

> [!question]- CFT5. Base circle ($R_b$) vs. prime circle ($R_p$)
> The base circle is the smallest circle tangent to the cam profile; the prime circle is the smallest circle tangent to the pitch curve ($R_p = R_b + R_r$ for a roller follower, and $R_p = R_b$ for knife-edge or flat-faced followers).

> [!question]- CFT6. Pressure angle ($\phi$)
> The angle between the follower's line of motion (stroke line) and the normal to the pitch curve at the trace point. It controls side thrust and guide friction.

> [!question]- CFT7. Pitch point (Philippine board / Khurmi and Gupta vocabulary)
> The point on the pitch curve where the pressure angle is maximum.

> [!question]- CFT8. Cam angle and angle of action
> Cam angle is the angle of cam rotation for a definite follower displacement; the angle of action is the total cam rotation from the start of rise to the end of return (ascent + top dwell + descent).

> [!question]- CFT9. Undercutting
> Removal of required cam profile material when the roller radius exceeds the minimum convex pitch-curve radius ($\rho_{p,\min} < R_r$), producing a cusp or self-intersecting profile.

> [!question]- CFT10. Follower jump
> Separation of a spring-closed follower from the cam surface when the negative inertia force during deceleration exceeds the spring force ($N < 0$), followed by a hard impact.


## Theory check

> [!question]- CFC1. State the fundamental law of cam design and why SHM breaks it at a dwell.
> Displacement, velocity, and acceleration must be continuous across the entire cycle (so jerk stays finite everywhere). SHM has nonzero acceleration $\pm\pi^2 h\omega^2/(2\beta^2)$ at the segment ends, so meeting a dwell ($a=0$) creates an acceleration jump and infinite jerk.

> [!question]- CFC2. When is simple harmonic motion (SHM) acceptable without breaking the fundamental law?
> In a rise-return (RR) cam with no dwell between rise and return (double-harmonic cam), because the acceleration at the join matches on both sides; SHM is also used at low or moderate speeds where inertia loads are small.

> [!question]- CFC3. Why is parabolic motion not ideal for high-speed cams even though it has the lowest peak acceleration coefficient ($C_a = 4$)?
> Its acceleration jumps abruptly at the start, midpoint, and end of the rise, producing three infinite-jerk points that excite vibration, noise, and wear.

> [!question]- CFC4. Among motion programs that obey the fundamental law, which has the lowest peak acceleration, which has the lowest peak jerk, and which has zero jerk at the dwell joints?
> Modified trapezoid has the lowest peak acceleration ($C_a = 4.888$); cycloidal has the lowest peak jerk ($C_j = 39.48$); the 4-5-6-7 polynomial has zero jerk at both ends (at the cost of the highest $C_a = 7.513$).

> [!question]- CFC5. What is the standard maximum pressure angle for a translating follower, and on which stroke does the limit apply?
> 30 degrees on the driven stroke (rise). On the return stroke, a spring or gravity drives the follower, so larger pressure angles are tolerated.

> [!question]- CFC6. How does a favourable follower offset $\varepsilon$ affect pressure angle on the rise and return?
> A favourable offset subtracts $\varepsilon$ from $ds/d\theta$ in the numerator of $\tan\phi$, lowering the pressure angle on the rise while raising it on the return (which a spring-driven return tolerates).

> [!question]- CFC7. Why does a flat-faced translating follower permit a smaller cam than a roller follower, and what geometric constraint limits it instead?
> Its face is perpendicular to the stroke line, so the pressure angle is zero everywhere. Cam size is governed instead by convexity ($\rho = R_b + s + s'' > 0$, since a flat face cannot follow a concave profile) and adequate face width.

> [!question]- CFC8. What design changes stop follower jump without using a stiffer spring, and what happens to inertia force if cam speed doubles?
> Lower the inertia force by reducing effective follower mass $m$, choosing a lower-$C_a$ program (such as modified trapezoid), lengthening the rise angle $\beta$, or switching to positive drive (form closure). Doubling cam speed quadruples the inertia force (it scales as $\omega^2$).
