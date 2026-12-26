---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Kinematics of particles"
drill: dyn-kinematics-of-particles
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - kinematics-of-particles
  - rectilinear-motion
  - projectile-motion
  - curvilinear-motion
  - reviewer
---

# Kinematics of particles - Reviewer

> [!abstract] What this lesson asks for
> - Rectilinear calculus ($s,v,a$), direction reversals, and displacement vs. total distance.
> - Constant-acceleration braking, vertical free fall, ascending-carrier drops, and splash-sound delay.
> - Erratic-motion graphs ($s$-$t$, $v$-$t$, $a$-$t$, $a$-$s$) by slope and area rules.
> - Projectile motion on level ground, horizontal release, elevated targets, and inclined planes.
> - Normal-tangential ($n$-$t$) acceleration, radius of curvature, and circular angular kinematics.
> - Polar and cylindrical ($r$-$\theta$-$z$) coordinates with centripetal and Coriolis terms.
> - Pulley cord-length constraints and relative motion in translating frames.

Full treatment, derivations, and all 20 worked examples: [[Kinematics of particles]].

## 1. Terms

- **Kinematics:** Geometry of motion (position, velocity, acceleration) without the forces causing it.
- **Particle:** Body modeled as a point when its size and rotation do not affect the tracked motion.
- **Displacement ($\Delta s=s_2-s_1$):** Signed vector change between initial and final position ($\text{m}$ or $\text{ft}$).
- **Total distance ($s_T$):** Positive scalar path length summed between velocity reversals ($v=0$).
- **Free fall:** Vertical motion under constant downward gravity ($g=9.81\ \text{m/s}^2$ or $32.2\ \text{ft/s}^2$), neglecting drag.
- **Erratic motion:** Piecewise motion solved via slopes and areas of $s$-$t$, $v$-$t$, $a$-$t$, and $a$-$s$ graphs.
- **Radius of curvature ($\rho$):** Radius of the circle fitting a curve at a point ($\rho\to\infty$ on a straight line).
- **Coriolis acceleration ($2\dot{r}\dot{\theta}$):** Transverse term from radial motion along a rotating line.
- **Translating reference frame:** Non-rotating moving axis system attached to a reference particle $A$.

| Graph pair | Slope rule | Area rule |
| :---- | :---- | :---- |
| $s$-$t$ and $v$-$t$ | Slope = $v$ | Area = $\Delta s$ |
| $v$-$t$ and $a$-$t$ | Slope = $a$ | Area = $\Delta v$ |
| $a$-$s$ and $v$-$s$ | $a=v(dv/ds)$ | Area = $\frac{1}{2}(v_2^2-v_1^2)$ |

![[dyn-1-01-rectilinear-kinematics-calculus.webp|420]]
*Position $s(t)$ and velocity $v(t)$ curves for Example 2 showing reversal at $t=2\ \text{s}$, plus the rectilinear calculus chain.*

## 2. Formulas

### Rectilinear kinematics and free fall

$$v=\frac{ds}{dt},\qquad a=\frac{dv}{dt}=\frac{d^2s}{dt^2},\qquad a,ds=v,dv$$

Integration forms: $dv=a(t),dt$; $ds=v(t),dt$; $v,dv=a(s),ds$; $dt=dv/a(v)$.

Constant acceleration ($a_c$ signed along $+s$; $v$ in $\text{m/s}$ or $\text{ft/s}$):

$$v_f=v_0+a_ct,\qquad s-s_0=v_0t+\frac{1}{2}a_ct^2,\qquad v_f^2=v_0^2+2a_c(s-s_0),\qquad s-s_0=\frac{v_0+v_f}{2}t$$

Speed conversions: $\text{km/h}\div 3.6=\text{m/s}$; $\text{mph}\times 1.4667=\text{ft/s}$.

Free fall ($+y$ upward from release, $a_y=-g$):

$$v_y=v_{0y}-gt,\qquad y=v_{0y}t-\frac{1}{2}gt^2,\qquad v_y^2=v_{0y}^2-2gy$$

Splash-sound delay ($T=t_1+t_2$, sound speed $c$): $\frac{g}{2c}t_1^2+t_1-T=0$, then $h=\frac{1}{2}gt_1^2$.

![[dyn-1-02-free-fall-and-erratic-graphs.webp|420]]
*Upward-positive setup for an ascending-balloon drop (Example 5) and linked $a$-$t$, $v$-$t$, and $s$-$t$ graphs (Example 7).*

### Rectangular components and projectile motion

$$v=\sqrt{\dot{x}^2+\dot{y}^2+\dot{z}^2},\qquad a=\sqrt{\ddot{x}^2+\ddot{y}^2+\ddot{z}^2}$$

Trajectory ($a_x=0$, $a_y=-g$): $y=x\tan\theta-\frac{gx^2}{2v_0^2\cos^2\theta}$.

Level ground only ($y_{\text{land}}=y_{\text{launch}}$):

$$T=\frac{2v_0\sin\theta}{g},\qquad H=\frac{v_0^2\sin^2\theta}{2g},\qquad R=\frac{v_0^2\sin 2\theta}{g}$$

Maximum level range at $\theta=45^\circ$ ($R_{\max}=v_0^2/g$); complementary angles share $R$; $H/R=\frac{1}{4}\tan\theta$.

Inclined plane of angle $\beta$ ($+\beta$ upslope, $-\beta$ downslope):

$$t_{\text{hit}}=\frac{2v_0\sin(\theta-\beta)}{g\cos\beta},\qquad R_{\text{inc}}=\frac{2v_0^2\cos\theta\sin(\theta-\beta)}{g\cos^2\beta}$$

![[dyn-1-03-projectile-motion-geometry.webp|420]]
*Level-ground trajectories at $30^\circ$, $45^\circ$, and $60^\circ$ ($v_0=50\ \text{m/s}$) and inclined-plane launch at $\beta=15^\circ$ (Example 12).*

### Normal-tangential, circular, polar, and relative motion

$$a_t=\dot{v},\qquad a_n=\frac{v^2}{\rho},\qquad a=\sqrt{a_t^2+a_n^2},\qquad \rho=\frac{[1+(dy/dx)^2]^{3/2}}{|d^2y/dx^2|}$$

Projectile apex curvature: $\rho_{\text{apex}}=(v_0\cos\theta)^2/g$.

Circular coupling ($\theta,\omega,\alpha$ in radians; $N$ in $\text{rev/s}$; $\omega=2\pi N_{\text{rpm}}/60$):

$$v=r\omega=\pi DN,\qquad a_t=r\alpha,\qquad a_n=\frac{v^2}{r}=r\omega^2$$

Constant $\alpha$: $\omega_f=\omega_0+\alpha t$, $\theta=\omega_0t+\frac{1}{2}\alpha t^2$, $\omega_f^2=\omega_0^2+2\alpha\theta$.

![[dyn-1-04-nt-coordinates-curvature.webp|420]]
*Normal-tangential ($n$-$t$) frame on $y=0.05x^2$ at $P(10,5)$ with osculating circle $\rho=28.3\ \text{m}$ (Example 15).*

Cylindrical coordinates ($\theta$ in radians; $\mathbf{u}_r$ outward):

$$v_r=\dot{r},\quad v_\theta=r\dot{\theta},\quad v_z=\dot{z},\qquad a_r=\ddot{r}-r\dot{\theta}^2,\quad a_\theta=r\ddot{\theta}+2\dot{r}\dot{\theta},\quad a_z=\ddot{z}$$

![[dyn-1-05-polar-cylindrical-coords.webp|420]]
*Polar coordinate frame on a rotating slotted arm and 3D cylindrical triad on a helix (Example 17).*

Pulley constraint (fixed datum): $\sum c_is_i=L \implies \sum c_iv_i=0 \implies \sum c_ia_i=0$.

Relative motion (translating frame on $A$): $\mathbf{v}_B=\mathbf{v}_A+\mathbf{v}_{B/A}$, $\mathbf{a}_B=\mathbf{a}_A+\mathbf{a}_{B/A}$.

![[dyn-1-06-pulley-and-relative-motion.webp|420]]
*Compound two-cord pulley system (Example 18) and upstream-aimed river-crossing velocity triangle (Example 19).*

## 3. Worked answers

**Ex. 2 (Calculus, reversal, distance).** $s=20t+4t^2-3t^3\ \text{m}$ on $[0,3]\ \text{s}$. $v=20+8t-9t^2$, $a=8-18t\implies v_0=20\ \text{m/s},\ a_0=8\ \text{m/s}^2$. $a=0\implies t=0.4444\ \text{s}\implies v_{\max}=\boxed{21.8\ \text{m/s}}$. $v=0\implies t_{\text{rev}}=2.00\ \text{s}$; $s(0)=0,\ s(2)=32.0\ \text{m},\ s(3)=15.0\ \text{m}$. $\Delta s=\boxed{15.0\ \text{m}}$; $s_T=|32.0|+|15.0-32.0|=\boxed{49.0\ \text{m}}$.

**Ex. 4 (Braking).** $v_0=90\ \text{km/h}$, $v_f=0$, $\Delta s=60\ \text{m}$. $v_0=90/3.6=25.00\ \text{m/s}$. $0=(25.00)^2+2a_c(60)\implies a_c=\boxed{-5.21\ \text{m/s}^2}$. $0=25.00-5.2083t\implies t=\boxed{4.80\ \text{s}}$.

**Ex. 5 (Ascending balloon).** $v_{0y}=+7.5\ \text{m/s}$, $t=6\ \text{s}$, $g=9.81\ \text{m/s}^2$. $-h=7.5(6)-\frac{1}{2}(9.81)(6)^2=-131.58\ \text{m}\implies h=\boxed{131.6\ \text{m}}$. $v_y=7.5-9.81(6)=-51.36\ \text{m/s}\implies v_f=\boxed{51.4\ \text{m/s}\ \text{down}}$.

**Ex. 6 (Splash-sound delay).** $T=3\ \text{s}$, $c=342\ \text{m/s}$, $g=9.81\ \text{m/s}^2$. $0.014342t_1^2+t_1-3=0\implies t_1=2.8810\ \text{s}$ ($t_2=0.1190\ \text{s}$). $h=\frac{1}{2}(9.81)(2.8810)^2=\boxed{40.7\ \text{m}}$.

**Ex. 10 (Horizontal release).** $v_0=350\ \text{km/h}$, $h=420\ \text{m}$. $v_{0x}=350/3.6=97.222\ \text{m/s}$; $t=\sqrt{2(420)/9.81}=9.2535\ \text{s}$. $x=(97.222)(9.2535)=899.64\ \text{m}=\boxed{900\ \text{m}}$. $v_{fy}=-9.81(9.2535)=-90.777\ \text{m/s}\implies v_f=\boxed{133.0\ \text{m/s}}$ at $\boxed{43.0^\circ\ \text{below horiz.}}$.

**Ex. 15 (Curvature).** $y=0.05x^2\ \text{m}$ at $x=10\ \text{m}$, $v=15\ \text{m/s}$, $a_t=2.0\ \text{m/s}^2$. $dy/dx=1.0$, $d^2y/dx^2=0.10\implies \rho=(1+1.0^2)^{3/2}/0.10=\boxed{28.3\ \text{m}}$. $a_n=15^2/28.284=7.955\ \text{m/s}^2\implies a=\sqrt{2.0^2+7.955^2}=\boxed{8.20\ \text{m/s}^2}$.

**Ex. 16 (Polar coordinates).** $r=0.5t^2\ \text{m}$, $\theta=0.4t^2\ \text{rad}$, $t=2\ \text{s}$. $r=2.0\ \text{m},\ \dot{r}=2.0\ \text{m/s},\ \ddot{r}=1.0\ \text{m/s}^2,\ \dot{\theta}=1.6\ \text{rad/s},\ \ddot{\theta}=0.8\ \text{rad/s}^2$. $v=\sqrt{2.0^2+(2.0\times 1.6)^2}=\boxed{3.77\ \text{m/s}}$. $a_r=1.0-2.0(1.6)^2=-4.12\ \text{m/s}^2$, $a_\theta=2.0(0.8)+2(2.0)(1.6)=8.00\ \text{m/s}^2$. $a=\sqrt{(-4.12)^2+8.00^2}=\boxed{9.00\ \text{m/s}^2}$.

**Ex. 18 (Two-cord pulley).** $v_A=6.0\ \text{m/s}$ down, $a_A=2.0\ \text{m/s}^2$ down. $s_A+2s_P=L_1$ and $2s_B-s_P=L_2\implies s_A+4s_B=L_1+2L_2$. $v_B=-v_A/4=\boxed{1.50\ \text{m/s}\ \text{up}}$; $a_B=-a_A/4=\boxed{0.50\ \text{m/s}^2\ \text{up}}$.

## 4. Traps

1. **Displacement vs. total distance.** Integrating $v(t)$ directly yields $\Delta s$, not $s_T$, whenever $v(t)$ reverses sign.
2. **Constant-$a$ formulas on variable $a$.** When $a$ depends on $t$, $s$, or $v$, integrate; $v_f=v_0+at$ is invalid.
3. **Skipping $\text{km/h}\to\text{m/s}$ ($\div 3.6$).** Leaving $v$ in $\text{km/h}$ inflates $v^2=2as$ by $3.6^2=12.96\times$.
4. **Setting $v_0=0$ on a moving carrier drop.** An object dropped from a rising balloon inherits its upward velocity.
5. **Using $R=v_0^2\sin 2\theta/g$ off level ground.** Valid only when $y_{\text{land}}=y_{\text{launch}}$.
6. **Setting $a=0$ at the apex.** Only $v_y=0$; $a_y=-g$ downward throughout flight.
7. **Degrees in circular or polar formulas.** $v=r\omega$, $a_n=r\omega^2$, and $a_\theta=r\ddot{\theta}+2\dot{r}\dot{\theta}$ require radians.
8. **Omitting $a_n$ or $a_t$.** Total acceleration on a curve is $\sqrt{a_t^2+a_n^2}$, never one component alone.[^1]
9. **Missing the Coriolis term $2\dot{r}\dot{\theta}$.** Radial sliding on a rotating line contributes $2\dot{r}\dot{\theta}$ even if $\ddot{\theta}=0$.
10. **Confusing $\mathbf{u}_r$ and $\mathbf{u}_n$ signs.** $\mathbf{u}_r$ points outward ($a_r=-r\dot{\theta}^2$); $\mathbf{u}_n$ points inward ($a_n=+v^2/\rho$).
11. **Ignoring sound-return time.** Using $h=\frac{1}{2}g(3)^2=44.1\ \text{m}$ skips sound travel upward ($h=40.7\ \text{m}$).
12. **Flipping relative velocity.** $\mathbf{v}_{B/A}=\mathbf{v}_B-\mathbf{v}_A$; reversing it flips the vector by $180^\circ$.

[^1]: AERC Day 23, p. 3 writes $a=v^2/r$ under varying-speed circular motion; that is only the normal component $a_n$.
