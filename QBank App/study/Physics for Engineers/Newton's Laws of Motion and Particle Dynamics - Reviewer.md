---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Newton's laws & particle dynamics"
drill: phys-newton-s-laws-of-motion-and
board-subject: MESL
tags:
  - physics-for-engineers
  - newtons-laws
  - particle-dynamics
  - friction
  - fluid-drag
  - circular-motion
  - dalemberts-principle
  - reviewer
---

# Newton's Laws of Motion and Particle Dynamics - Reviewer

> [!abstract] What this lesson asks for
> - Separate mass from weight across SI, CGS, British Gravitational, and English Engineering ($g_c$) units; solve Atwood machine and elevator problems.
> - Draw FBDs and apply dry friction, angle of friction/repose, coupled incline-pulley systems, and flat belt friction ($\beta$ in radians).
> - Compute terminal speed and $v(t)$ for linear Stokes drag and quadratic aerodynamic drag.
> - Apply centripetal force and D'Alembert's Reversed Effective Force (REF) to rectilinear motion and the conical pendulum.
> - Solve flat, ideally banked, and rough banked highway curves for $v_{\max}$ and $v_{\min}$.

Full treatment, derivations, and every worked step: [[Newton's Laws of Motion and Particle Dynamics]].

## 1. Terms

- **Statics vs. dynamics:** Statics covers rest or uniform straight-line motion; dynamics covers accelerated motion, split into kinematics (geometry) and kinetics (forces).
- **Force:** Push or pull defined by magnitude, direction, and point of application.
- **Inertial frame:** Non-accelerating coordinate frame where Newton's laws hold directly.
- **First Law (Inertia):** Zero net force ($\sum\mathbf{F}=\mathbf{0}$) gives zero acceleration, including constant-velocity sliding.
- **Mass ($m$) vs. weight ($W$):** Mass measures inertia and stays constant everywhere; weight is local gravitational force and changes with $g$.
- **Second Law:** Net force equals $d\mathbf{p}/dt$; for constant mass, $a$ is directly proportional to $F_{\text{net}}$ and inversely proportional to $m$.
- **Third Law:** Action and reaction forces are equal, opposite, and collinear on two different bodies, so they never cancel on one FBD.
- **Free-Body Diagram (FBD):** Isolated sketch of one body showing all external forces acting on it, axes aligned with $\mathbf{a}$, and acceleration direction.
- **Static vs. kinetic friction:** Static $f_s$ matches load up to $\mu_s N$; kinetic $f_k=\mu_k N$ opposes active slip ($\mu_k<\mu_s$). Coefficient $\mu$ depends on material pair and surface finish.
- **Angle of friction ($\phi$) and repose ($\theta_r$):** Tilt of total reaction $R=\sqrt{N^2+f^2}$ from the normal ($\tan\phi=\mu$). Critical ramp angle for impending slip is $\theta_r=\phi_s=\arctan\mu_s$.
- **Terminal velocity ($v_t$):** Steady falling speed where upward drag balances downward weight ($a=0$).
- **Centripetal force vs. centrifugal REF:** Inertial frame sums real inward forces to $mv^2/r$; D'Alembert adds an outward $\text{REF}=-m\mathbf{a}$ to write $\sum\mathbf{F}+\mathbf{REF}=\mathbf{0}$.
- **Conical pendulum:** Bob orbiting horizontally at $r=L\sin\theta$ and depth $h=L\cos\theta$ below the pivot.

## 2. Formulas

Constants: $g=9.81\text{ m/s}^2=32.174\text{ ft/s}^2$, $g_c=32.174\text{ lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$, $G=6.670\times10^{-11}\text{ N}\cdot\text{m}^2/\text{kg}^2$, $1\text{ N}=10^5\text{ dynes}$, $1\text{ slug}\approx32.174\text{ lbm}$ ($1\text{ erg}=1\text{ dyne}\cdot\text{cm}$ is energy).

### Newton's laws, weight, Atwood, and elevators

![[phys1-3-01-fbd-atwood-elevator.png|420]]
*Action-reaction pairs on separate bodies (a), elevator apparent-weight FBD (b), and Atwood machine FBDs (c).*

$$\sum\mathbf{F}=\frac{d\mathbf{p}}{dt}=m\mathbf{a}\ (\text{SI, CGS, BG}),\qquad\sum\mathbf{F}=\frac{m\mathbf{a}}{g_c}\ (\text{Eng.})$$ $$W=mg\ (\text{SI, BG}),\quad W=\frac{mg}{g_c}\ (\text{Eng.}),\quad F=G\frac{m_1m_2}{s^2}$$ $$a=\frac{m_2-m_1}{m_2+m_1}g,\qquad T=\frac{2m_1m_2}{m_1+m_2}g,\qquad N=m(g+a_y)$$

Symbols: $m$ ($\text{kg}$, $\text{slug}$, $\text{lbm}$), $a$ ($\text{m/s}^2$, $\text{ft/s}^2$), $s$ center-to-center distance ($\text{m}$), $m_2>m_1$, $+a_y$ upward, $N$ scale reading ($\text{N}$, $\text{lbf}$).

### Dry friction and flat belt friction

![[phys1-3-02-incline-friction-fbd.png|420]]
*Rough inclined-plane FBD with friction angle $\phi$ (a); coupled incline-pulley and flat belt drum (b).*

$$0\le f_s\le\mu_s N,\quad f_k=\mu_k N,\quad \tan\phi=\mu,\quad \theta_r=\arctan\mu_s,\quad \frac{T_1}{T_2}=e^{\mu\beta}$$

Symbols: $T_1>T_2$ tight/slack tensions ($\text{N}$, $\text{lbf}$), $\beta$ wrap angle in radians ($\theta^\circ\pi/180^\circ$ or $2\pi\cdot\text{turns}$).

### Fluid drag and terminal velocity

![[phys1-3-03-drag-terminal-velocity.png|420]]
*Normalized speed $v/v_t$ vs. $t/\tau$ for vacuum, linear drag, and quadratic drag (a), with descent FBDs (b).*

- **Linear ($F_d=bv$):** $v_t=mg/b$, $\tau=m/b$, $v(t)=v_t(1-e^{-bt/m})$ ($63.2\%$ of $v_t$ at $t=\tau$).
- **Quadratic ($F_d=\frac{1}{2}\rho C_dAv^2$):** $v_t=\sqrt{2mg/(\rho C_dA)}$, $v(t)=v_t\tanh(gt/v_t)$ ($76.2\%$ of $v_t$ at $t=v_t/g$).

Symbols: $b$ ($\text{N}\cdot\text{s/m}$), $\rho$ ($\text{kg/m}^3$), $C_d$ (dimensionless), $A$ frontal area ($\pi D^2/4$ for sphere, $\text{m}^2$).

### Circular dynamics, D'Alembert, and banked curves

![[phys1-3-04-conical-pendulum-dalembert.png|420]]
*Conical pendulum real forces vs. normal REF (a), and rectilinear D'Alembert equilibrium $P-F-ma=0$ (b).*

$$\sum\mathbf{F}+\mathbf{REF}=\mathbf{0},\quad F_n=\frac{mv^2}{r}=mr\omega^2,\quad T=W\sec\theta,\quad t=2\pi\sqrt{\frac{h}{g}},\quad t_{\max}=2\pi\sqrt{\frac{L}{g}}$$

![[phys1-3-05-banked-curve-fbd.png|420]]
*Ideally banked curve (a), and rough banked curve at $v_{\max}$ with D'Alembert force polygon (b).*

$$v_{\max,\text{flat}}=\sqrt{\mu_s gr},\qquad \tan\theta=\frac{v_{\text{ideal}}^2}{gr},\qquad \tan(\theta\pm\phi)=\frac{v^2}{gr}$$

Use $+$ for $v_{\max}$ ($\theta+\phi<90^\circ$), $-$ for $v_{\min}$ ($\theta>\phi$; else $v_{\min}=0$). Symbols: $r$ ($\text{m}$), $v$ ($\text{m/s}$), $\omega$ ($\text{rad/s}$), $\theta$ bank angle, $\phi=\arctan\mu_s$.

## 3. Worked answers

**1. Moon weight and hoisting ($m=150\text{ lbm}$, $g_m=5.47\text{ ft/s}^2$, $a_{\text{up}}=8.0\text{ ft/s}^2$)**

- $W_E=(150)(32.174)/32.174=\boxed{150.0\text{ lbf}}$ (mass stays $150\text{ lbm}$)
- $W_m=(150)(5.47)/32.174=\boxed{25.5\text{ lbf}}$
- $T=150.00+(150)(8.0)/32.174=\boxed{187.3\text{ lbf}}$

**2. Atwood ($4.0\text{ kg}$, $6.0\text{ kg}$) and elevator ($75\text{ kg}$)**

- $a=\dfrac{6.0-4.0}{6.0+4.0}(9.81\text{ m/s}^2)=\boxed{1.96\text{ m/s}^2}$; $T=(4.0)(9.81+1.962)\text{ N}=\boxed{47.1\text{ N}}$
- $N_{\text{up}}=(75)(9.81+1.80)\text{ N}=\boxed{870.8\text{ N}}$; $N_{\text{down}}=(75)(9.81-2.20)\text{ N}=\boxed{570.8\text{ N}}$

**3. Rough incline ($50\text{ kg}$, $30^\circ$, $\mu_k=0.015$, $a=5.0\text{ m/s}^2$; $\mu_s=0.45$)**

- $W=490.50\text{ N}$; $N=490.50\cos30^\circ=424.79\text{ N}$; $W\sin30^\circ=245.25\text{ N}$; $f_k=6.37\text{ N}$
- $P=(50)(5.0)+245.25+6.37\text{ N}=\boxed{501.6\text{ N}}$; $\theta_r=\arctan(0.45)=\boxed{24.2^\circ}$

**4. Coupled incline-pulley ($m_A=12.0\text{ kg}$ at $35^\circ$, $\mu_k=0.20$; $m_B=10.0\text{ kg}$)**

- $W_B=98.10\text{ N}$; $W_A\sin35^\circ=67.52\text{ N}$; $f_A=(0.20)(12.0)(9.81)\cos35^\circ=19.29\text{ N}$
- $67.52+19.29=86.81\text{ N}<98.10\text{ N}$ ($B$ down, $A$ up)
- $a=(98.10-67.52-19.29)/(12.0+10.0)\text{ m/s}^2=\boxed{0.513\text{ m/s}^2}$; $T=98.10-(10.0)(0.5133)\text{ N}=\boxed{93.0\text{ N}}$

**5. Flat belt ($\beta=210^\circ$, $\mu=0.30$, $T_2=400\text{ N}$)**

- $\beta=210^\circ(\pi/180^\circ)=3.6652\text{ rad}$
- $T_1=(400\text{ N})e^{(0.30)(3.6652)}=\boxed{1.20\text{ kN}}$ ($1201.1\text{ N}$)

**6. Linear drag ($m=0.080\text{ kg}$, $b=0.16\text{ N}\cdot\text{s/m}$)**

- $v_t=(0.080)(9.81)/0.16=\boxed{4.91\text{ m/s}}$; $\tau=0.080/0.16=\boxed{0.500\text{ s}}$
- $v(0.80\text{ s})=(4.905)(1-e^{-0.80/0.500})=\boxed{3.92\text{ m/s}}$; $t_{90\%}=-(0.500)\ln(0.10)=\boxed{1.15\text{ s}}$

**7. Quadratic drag ($m=2.0\text{ kg}$, $D=0.12\text{ m}$, $C_d=0.47$, $\rho=1.225\text{ kg/m}^3$)**

- $A=\pi(0.12)^2/4=0.011310\text{ m}^2$; $v_t=\sqrt{\dfrac{2(2.0)(9.81)}{(1.225)(0.47)(0.011310)}}=\boxed{77.6\text{ m/s}}$
- $v(3.0\text{ s})=(77.63)\tanh!\left(\dfrac{9.81(3.0)}{77.63}\right)=\boxed{28.1\text{ m/s}}$

**8. Conical pendulum ($m=0.50\text{ kg}$, $L=1.20\text{ m}$, $\theta=30^\circ$)**

- $r=0.600\text{ m}$; $h=1.0392\text{ m}$; $W=4.905\text{ N}$; $T=4.905/\cos30^\circ=\boxed{5.66\text{ N}}$
- $v=\sqrt{(9.81)(0.600)\tan30^\circ}=\boxed{1.84\text{ m/s}}$; $t=2\pi\sqrt{1.0392/9.81}=\boxed{2.05\text{ s}}$ ($\boxed{29.3\text{ rpm}}$); $t_{\max}=2\pi\sqrt{1.20/9.81}=\boxed{2.20\text{ s}}$

**9. Highway curve ($r=120\text{ m}$, $v=72.0\text{ km/h}=20.00\text{ m/s}$, $\mu_s=0.30$)**

- $v_{\text{flat}}=\sqrt{(0.30)(9.81)(120)}=\boxed{18.79\text{ m/s}}$ ($67.7\text{ km/h}$)
- $\theta=\arctan!\left(\dfrac{20.00^2}{9.81(120)}\right)=\boxed{18.8^\circ}$; $\phi=\arctan(0.30)=16.70^\circ$
- $v_{\max}=\sqrt{9.81(120)\tan(18.77^\circ+16.70^\circ)}=\boxed{28.96\text{ m/s}}$ ($104.3\text{ km/h}$)
- $v_{\min}=\sqrt{9.81(120)\tan(18.77^\circ-16.70^\circ)}=\boxed{6.52\text{ m/s}}$ ($23.5\text{ km/h}$)

## 4. Traps

- **Missing $g_c$:** Divide $\text{lbm}\cdot\text{ft/s}^2$ by $g_c=32.174$ (or $32.2$) to get $\text{lbf}$.
- **Mass vs. weight:** Mass is invariant; only weight varies with local $g$.
- **Normal force on an incline:** $N=W\cos\theta$, not $W$. Add $P_h\sin\theta$ if a horizontal push $P_h$ acts.
- **Static friction ceiling:** $f_s=\mu_s N$ applies only at impending slip.
- **Action-reaction pairs:** They act on different bodies; never cancel them on one FBD.
- **Belt wrap angle:** Convert $\beta$ to radians before computing $e^{\mu\beta}$.
- **Elevator braking sign:** Moving upward while slowing means $a_y<0$, so $N<mg$.
- **Double-counting $mv^2/r$:** Use $\sum F_{\text{inward}}=mv^2/r$ or $\sum F_{\text{inward}}-mv^2/r=0$, never both.
- **Quadratic drag area:** Use projected area $\pi D^2/4$ for a sphere, not surface area $4\pi r^2$.
- **Highway speed units:** Divide $\text{km/h}$ by $3.6$ before computing $v^2/(gr)$.
- **Source misprints:** Capote & Mandawe p. 364 mislabels tangential REF ($ma_t$) as "Centrifugal force" (which is the normal REF $mv^2/r$) and prints $a_t=V/t$ (general form: $dv/dt=r\alpha$).[^1] Lesson 14, slide 135 says acceleration is "directly proportional to the mass"; it is inversely proportional ($a=F_{\text{net}}/m$).[^2]

[^1]: Printed in Capote & Mandawe p. 364 as "The tangential REF: (Centrifugal force)" and $a_t = V/t = r\alpha$.

[^2]: Printed in Lesson 14, slide 135 as "directly proportional to the mass of the body."
