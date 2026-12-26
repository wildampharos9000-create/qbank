---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-position-velocity-and-acceleration
board-subject: MD
tags:
  - machine-elements
  - kinematics-of-machinery
  - four-bar
  - slider-crank
  - reviewer
---

# Position, Velocity and Acceleration Analysis - Reviewer

> [!abstract] What this lesson asks for
> - Solve four-bar positions, transmission angles, toggle positions, and mechanical advantage.
> - Count and locate instantaneous centers using $N = n(n-1)/2$ and the Aronhold-Kennedy theorem, then find angular velocity ratios.
> - Compute the speed of a point on a rolling wheel from its instantaneous center.
> - Find slider-crank piston displacement, velocity, and acceleration (exact and $n = L/r$ forms), plus dead-center limits and rod rates.
> - Compute Coriolis acceleration on a rotating slotted link and quick-return time ratios.

Full treatment, derivations, and all worked steps: [[Position, Velocity and Acceleration Analysis]].

## 1. Terms

- **Kinematic analysis:** Finds positions, velocities, and accelerations of links and points from geometry and input motion alone, ignoring forces.
- **Assembly circuits:** The two distinct closures (open and crossed) of a four-bar linkage for one input angle $\theta_2$; a crank-rocker stays on one circuit without passing through a toggle.
- **Transmission angle ($\mu$):** The acute (or right) angle between the coupler and the output link at pin $B$. Keep $\mu \ge 40^\circ$ in loaded mechanisms so most of the coupler force turns the rocker instead of loading the bearing.
- **Toggle position:** A dead-center position where two links are collinear. A force in one link has zero moment arm about the pivot of the other, so the driven link momentarily stops and theoretical mechanical advantage goes to infinity.
- **Mechanical advantage ($\text{MA}$):** Ratio of output torque to input torque ($T_4/T_2 = \omega_2/\omega_4$) when friction is neglected.
- **Slider-crank:** A four-bar whose output link slides along a straight guide; in-line if the line of stroke passes through crank center $O_2$, offset by distance $e$ otherwise.
- **Outer and inner dead centers:** Slider stroke extremes where crank and connecting rod are collinear, at $x = L + r$ ($\theta = 0$) and $x = L - r$ ($\theta = 180^\circ$) for an in-line slider-crank.
- **Velocity image:** Triangle $abp$ on the velocity polygon, similar to coupler triangle $ABP$ and turned $90^\circ$ in the sense of $\omega_3$.
- **Instantaneous center (IC, virtual center, centro):** The point common to two bodies that shares the same absolute velocity at the instant considered. If one body is fixed, the other rotates about that point with zero velocity at that instant.
- **Aronhold-Kennedy theorem:** The three instantaneous centers shared by any three rigid bodies ($I_{12}$, $I_{23}$, $I_{13}$) lie on one straight line.
- **Coriolis acceleration ($a_c$):** The extra acceleration component of a point sliding with relative velocity $v_{\text{rel}}$ along a link turning at angular velocity $\omega$. It occurs in crank-and-slotted-lever, Whitworth, and oscillating-cylinder drives, not in ordinary slider-cranks or Scotch yokes.
- **Time ratio ($Q$):** Ratio of slow (cutting) stroke time to fast (return) stroke time at constant crank speed, so $Q \ge 1$.

## 2. Formulas

Link 1 is ground ($d$), link 2 is input crank ($a$ or $r$), link 3 is coupler or connecting rod ($b$ or $L$), and link 4 is output rocker ($c$). Angles $\theta_i$ are counterclockwise from $+x$, $\omega = 2\pi N/60$ in rad/s ($N$ in rpm), and $n = L/r$.

![[8.2-01-fourbar-vector-loop.png|420]]
*Four-bar vector loop with link names and angles at $\theta_2 = 60^\circ$. Source: Norton, position analysis.*

**Four-bar position and transmission**

$$a,e^{j\theta_2} + b,e^{j\theta_3} - c,e^{j\theta_4} - d = 0$$

$$K_1 \cos\theta_4 - K_2 \cos\theta_2 + K_3 = \cos(\theta_2 - \theta_4)$$

where $K_1 = d/a$, $K_2 = d/c$, and $K_3 = (a^2 - b^2 + c^2 + d^2)/(2ac)$. With $A = \cos\theta_2 - K_1 - K_2\cos\theta_2 + K_3$, $B = -2\sin\theta_2$, and $C = K_1 - (K_2 + 1)\cos\theta_2 + K_3$:

$$\theta_4 = 2\arctan\frac{-B \pm \sqrt{B^2 - 4AC}}{2A}, \qquad \theta_3 = \operatorname{atan2}(c\sin\theta_4 - a\sin\theta_2,; d + c\cos\theta_4 - a\cos\theta_2)$$

Minus gives the open circuit, plus gives the crossed circuit.

$$\cos\angle ABO_4 = \frac{b^2 + c^2 - d^2 - a^2 + 2ad\cos\theta_2}{2bc}, \qquad \text{MA} = \frac{T_4}{T_2} = \frac{\omega_2}{\omega_4} = \frac{c\sin\mu}{a\sin\gamma}$$

where $\mu$ is the acute angle at pin $B$ and $\gamma$ is the angle between crank and coupler. Toggle positions occur when $|O_2B| = a + b$ (extended) and $|O_2B| = b - a$ (folded).

![[8.2-03-transmission-angle.png|420]]
*Transmission angle $\mu$ over one crank turn; extremes occur at $\theta_2 = 0$ and $180^\circ$.*

**Relative velocity, acceleration, and four-bar rates**

$$\mathbf{v}_B = \mathbf{v}A + \mathbf{v}{B/A}, \qquad v_{B/A} = \omega,\overline{AB}$$

$$\mathbf{a}_B = \mathbf{a}A + \mathbf{a}{B/A}^n + \mathbf{a}_{B/A}^t, \qquad a_{B/A}^n = \omega^2,\overline{AB}, \qquad a_{B/A}^t = \alpha,\overline{AB}$$

$$\omega_3 = \frac{a\omega_2\sin(\theta_4 - \theta_2)}{b\sin(\theta_3 - \theta_4)}, \qquad \omega_4 = \frac{a\omega_2\sin(\theta_2 - \theta_3)}{c\sin(\theta_4 - \theta_3)}$$

For angular accelerations, $\alpha_3 = (CD - AF)/(AE - BD)$ and $\alpha_4 = (CE - BF)/(AE - BD)$, where $A = c\sin\theta_4$, $B = b\sin\theta_3$, $D = c\cos\theta_4$, $E = b\cos\theta_3$, $C = a\alpha_2\sin\theta_2 + a\omega_2^2\cos\theta_2 + b\omega_3^2\cos\theta_3 - c\omega_4^2\cos\theta_4$, and $F = a\alpha_2\cos\theta_2 - a\omega_2^2\sin\theta_2 - b\omega_3^2\sin\theta_3 + c\omega_4^2\sin\theta_4$.

**Instantaneous centers and rolling contact**

$$N = \frac{n(n - 1)}{2}, \qquad \frac{\omega_j}{\omega_i} = \frac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$$

The ratio is positive (same sense) when $I_{ij}$ lies outside segment $I_{1i}I_{1j}$ and negative (opposite sense) when $I_{ij}$ lies between them.

![[8.2-07-instant-centers-fourbar.png|420]]
*Six instantaneous centers of a four-bar linkage located by the Aronhold-Kennedy theorem. Source: Khurmi and Gupta, instantaneous centre method.*

For a wheel of radius $R$ rolling without slipping at center speed $v_O$:

$$\omega = \frac{v_O}{R}, \qquad v_P = \omega,\overline{IP}$$

The top of the rim moves at $2v_O$, the contact point $I$ is at rest, and a rim point at axle height moves at $\sqrt{2},v_O$. For external rolling cylinders (opposite direction), center distance is $C = (D_1 + D_2)/2$; for internal contact (same direction), $C = (D_2 - D_1)/2$. Speed ratio is $N_1/N_2 = D_2/D_1$.

![[8.2-14-rolling-wheel-instant-center.png|420]]
*Rolling wheel velocity from the instantaneous center $I$ at the ground contact. Source: Norton, velocity analysis.*

**Slider-crank (origin of $\theta$ at outer dead center, $x$ from $O_2$)**

![[8.2-05-slider-crank-geometry.png|420]]
*In-line slider-crank geometry with $r = 60$ mm, $L = 240$ mm ($n = 4$), and $\theta = 40^\circ$. Source: Norton, position analysis.*

$$x = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}, \qquad s = 2r \text{ (in-line)}$$

Offset slider-crank with offset $e$: $s = \sqrt{(L + r)^2 - e^2} - \sqrt{(L - r)^2 - e^2}$, $\alpha = \arcsin\frac{e}{L - r} - \arcsin\frac{e}{L + r}$, and $Q = (180^\circ + \alpha)/(180^\circ - \alpha)$.

$$v = -r\omega\left[\sin\theta + \frac{\sin 2\theta}{2\sqrt{n^2 - \sin^2\theta}}\right] \approx -r\omega\left[\sin\theta + \frac{\sin 2\theta}{2n}\right]$$

$$a = -r\omega^2\left[\cos\theta + \frac{n^2\cos 2\theta + \sin^4\theta}{(n^2 - \sin^2\theta)^{3/2}}\right] \approx -r\omega^2\left[\cos\theta + \frac{\cos 2\theta}{n}\right]$$

Dead-center accelerations (exact): $a_{\text{ODC}} = -r\omega^2(1 + 1/n)$ at $\theta = 0$ and $a_{\text{IDC}} = +r\omega^2(1 - 1/n)$ at $\theta = 180^\circ$. Rod angular speed: $|\omega_3| = (r\omega\cos\theta)/(L\cos\phi)$ with $\sin\phi = \sin\theta/n$.

**Coriolis acceleration and quick-return mechanisms**

$$a_c = 2,\omega,v_{\text{rel}}, \qquad \ddot{\mathbf{R}} = \left[(\ddot{\rho} - \rho\omega_4^2) + j(\rho\alpha_4 + 2\dot{\rho}\omega_4)\right]e^{j\theta_4}$$

Direction of $a_c$ is $v_{\text{rel}}$ turned $90^\circ$ in the sense of $\omega$.

![[8.2-10-slotted-link-coriolis.png|420]]
*Velocity and acceleration components of crank pin $A$ inside a rotating slotted link. Source: Norton, acceleration analysis.*

- Crank-and-slotted-lever ($d > a$): $\psi = 2\arcsin(a/d)$, $Q = (180^\circ + \psi)/(180^\circ - \psi)$.
- Whitworth ($a > d$): $\alpha = 2\arccos(d/a)$, $Q = (360^\circ - \alpha)/\alpha$.

## 3. Worked answers

**1. Four-bar position and transmission angle.** $d = 100$ mm, $a = 40$ mm, $b = 90$ mm, $c = 70$ mm, $\theta_2 = 60^\circ$ (open circuit).

- $K_1 = 100/40 = 2.5000$, $K_2 = 100/70 = 1.4286$, $K_3 = (40^2 - 90^2 + 70^2 + 100^2)/(2 \cdot 40 \cdot 70) = 1.5000$
- $A = 0.5 - 2.5 - 1.4286(0.5) + 1.5 = -1.2143$, $B = -1.7321$, $C = 2.5 - 2.4286(0.5) + 1.5 = 2.7857$
- $t = (1.7321 - \sqrt{16.5306})/(2(-1.2143)) = 0.9609$
- $\theta_4 = 2\arctan(0.9609) = \boxed{87.72^\circ}$
- $\theta_3 = \operatorname{atan2}(70\sin 87.72^\circ - 40\sin 60^\circ,; 100 + 70\cos 87.72^\circ - 40\cos 60^\circ) = \boxed{23.10^\circ}$
- At $\theta_2 = 0$: $\cos\angle ABO_4 = (8100 + 4900 - 10000 - 1600 + 8000)/12600 = 0.7460 \implies \mu_{\min} = \boxed{41.75^\circ}$
- At $\theta_2 = 180^\circ$: $\cos\angle ABO_4 = -0.5238 \implies \angle ABO_4 = 121.59^\circ \implies \mu = 180^\circ - 121.59^\circ = \boxed{58.41^\circ}$

**2. Instantaneous center ratio and rolling wheel.** (a) Four-bar above with $\omega_2 = 10$ rad/s CCW and $I_{24} = (-61.23, 0)$ mm. (b) Separate four-bar with $I_{24}$ between pins ($80$ mm from $O_2$, $120$ mm from $O_4$), $\omega_2 = 15$ rad/s. (c) Wheel $D = 0.50$ m rolling at $v_O = 15$ m/s; point $P$ is $120$ mm from $O$ at $30^\circ$ above forward horizontal.

- (a) $\omega_4 = 10(61.23/161.23) = \boxed{3.80\text{ rad/s CCW}}$ ($I_{24}$ outside $O_2O_4$)
- (b) $\omega_4 = -15(80/120) = \boxed{-10.00\text{ rad/s}}$ (opposite sense, $I_{24}$ between pins)
- (c) $\omega = 15/0.25 = 60.0\text{ rad/s}$
- $P$ from contact point $I$: $(0.120\cos 30^\circ,; 0.25 + 0.120\sin 30^\circ) = (0.1039,; 0.3100)\text{ m}$
- $\overline{IP} = \sqrt{0.1039^2 + 0.3100^2} = 0.3270\text{ m}$
- $v_P = 60.0(0.3270) = \boxed{19.62\text{ m/s}}$

**3. Slider-crank piston kinematics.** $r = 60$ mm, $L = 240$ mm, $N = 600$ rpm, $\theta = 40^\circ$ from outer dead center.

- $n = 240/60 = 4.0$, $\omega = 2\pi(600)/60 = 62.83\text{ rad/s}$
- $x = 60\cos 40^\circ + \sqrt{240^2 - (60\sin 40^\circ)^2} = \boxed{282.84\text{ mm}}$ (approx. $282.86\text{ mm}$)
- $v_{\text{exact}} = -60(62.83)\left[\sin 40^\circ + \dfrac{\sin 80^\circ}{2\sqrt{16 - \sin^2 40^\circ}}\right] = \boxed{-2893\text{ mm/s}}$ (approx. $-2887\text{ mm/s}$)
- $a_{\text{exact}} = -60(62.83)^2\left[\cos 40^\circ + \dfrac{16\cos 80^\circ + \sin^4 40^\circ}{(16 - \sin^2 40^\circ)^{3/2}}\right] = \boxed{-192.8\text{ m/s}^2}$ (approx. $-191.7\text{ m/s}^2$)
- $a_{\text{ODC}} = -0.060(62.83)^2(1 + 1/4) = \boxed{-296.1\text{ m/s}^2}$; $a_{\text{IDC}} = +0.060(62.83)^2(1 - 1/4) = \boxed{+177.7\text{ m/s}^2}$
- $\sin\phi = \sin 40^\circ / 4 = 0.1607 \implies \phi = 9.25^\circ$; $|\omega_3| = \dfrac{60\cos 40^\circ}{240\cos 9.25^\circ}(62.83) = \boxed{12.19\text{ rad/s}}$

**4. Coriolis acceleration and quick-return.** (a) Slotted lever with $a = 60$ mm, $d = 150$ mm, $\omega_2 = 12$ rad/s CCW constant, $\theta_2 = 50^\circ$. (b) Time ratio $Q$ for $a = 60$ mm, $d = 150$ mm, and $a/d$ for a $3:2$ shaper.

- (a) $\rho = \sqrt{(60\cos 50^\circ - 150)^2 + (60\sin 50^\circ)^2} = 120.54\text{ mm}$, $\theta_4 = 157.59^\circ$
- $v_A = 60(12) = 720\text{ mm/s}$ at $140^\circ$; angle to slot $= -17.59^\circ$
- $\dot{\rho} = 720\cos(-17.59^\circ) = 686.35\text{ mm/s}$; $\omega_4 = 720\sin(-17.59^\circ)/120.54 = -1.805\text{ rad/s}$ (CW)
- $a_c = 2(686.35)(-1.805) = \boxed{-2477\text{ mm/s}^2}$ ($90^\circ$ CW from outward slot)
- $\ddot{\rho} = 8640\cos 72.41^\circ + 120.54(1.805)^2 = \boxed{3003\text{ mm/s}^2}$
- $\alpha_4 = (8640\sin 72.41^\circ + 2477.2)/120.54 = \boxed{88.88\text{ rad/s}^2\text{ CCW}}$
- (b) $\psi = 2\arcsin(60/150) = 47.16^\circ \implies Q = (180 + 47.16)/(180 - 47.16) = \boxed{1.710}$
- Shaper $3:2$: $\psi = 36.0^\circ \implies a/d = \sin 18.0^\circ = \boxed{0.309}$

## 4. Traps

1. **Frame count in $N = n(n-1)/2$.** Always include the fixed link: a four-bar and a slider-crank each have $6$ instantaneous centers, a six-bar has $15$, and an eight-bar has $28$.
2. **Instant center definition.** It is *not* "a point in one body about which another body does not rotate." It is the point common to both bodies with equal absolute velocity.
3. **Sliding-pair center.** The center of a slider relative to its straight guide lies at infinity, perpendicular to the line of sliding.
4. **Sign of velocity ratio.** $I_{ij}$ outside segment $I_{1i}I_{1j}$ means same rotation sense (positive); between them means opposite sense (negative).
5. **Acute transmission angle.** Report $\mu$ as acute: $\angle ABO_4 = 121.59^\circ$ gives $\mu = 58.41^\circ$. Note that some texts quote the deviation $|90^\circ - \mu|$ instead.
6. **Coriolis check.** Do not add $a_c$ to an ordinary slider-crank or Scotch yoke; it exists only when a point slides along a link that is itself rotating.
7. **Constant crank speed.** When $\alpha_2 = 0$, the crank pin has radial (normal) acceleration $a\omega_2^2$ toward $O_2$ only.
8. **Piston velocity sign and dead centers.** Measuring $\theta$ from outer dead center and $x$ from $O_2$ makes $v < 0$ for $0 < \theta < 180^\circ$. Some texts measure from the opposite end and get a positive sign with the same magnitude. The $n = L/r$ approximation is exact at dead centers (acceleration) and at $\theta = 90^\circ$ (velocity), but degrades for short rods ($n < 3$).
9. **Rolling wheel distance.** Always measure $\overline{IP}$ from the ground contact point, never from the axle.
10. **Unit conversions.** $\omega = 2\pi N/60$; km/h to m/s divides by $3.6$; $\text{mm/s}^2$ to $\text{m/s}^2$ divides by $1000$.
11. **Rolling cylinders.** "Same direction" means internal contact and uses the *difference* of radii, $C = (D_2 - D_1)/2$.
12. **Time ratio convention.** $Q$ is slow time over fast time ($Q > 1$). A shaper ratio of $3:2$ gives $\psi = 36^\circ$ and $a/d = 0.309$.
