---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Vectors & kinematics"
drill: phys-vectors-and-kinematics
board-subject: MESL
tags:
  - physics-for-engineers
  - vectors
  - kinematics
  - projectile-motion
  - relative-velocity
  - reviewer
---

# Vectors and Kinematics - Reviewer

> [!abstract] What this lesson asks for
> - Resolve 2D and 3D vectors into components, unit vectors, direction cosines, dot products, projections, cross products, and scalar triple products.
> - Solve 1D calculus kinematics ($x(t)$, $v(t)$, $a(t)$), graphical slope and area problems, direction reversals, braking checks, multi-stage profiles, and free fall.
> - Differentiate 3D position vectors and solve projectile problems on level ground, from cliffs, and on inclined planes ($\beta$).
> - Compute curvilinear tangential ($a_t$), normal ($a_n$), and angular ($\theta, \omega, \alpha$) kinematics.
> - Solve 1D closing-speed, 2D river-crossing, and aircraft wind-triangle problems.

Full treatment, derivations, and every worked step: [[Vectors and Kinematics]].

## 1. Terms

- **Mechanics branches:** Statics treats bodies at rest or in equilibrium; dynamics treats motion under forces, split into kinematics (geometry of motion) and kinetics (forces causing motion).
- **Scalar vs. vector:** A scalar has magnitude only (speed, distance, mass, time, energy, temperature) and adds algebraically. A vector has magnitude, direction, and sense (displacement, velocity, acceleration, force, weight, momentum, torque) and obeys vector addition.
- **Unit vector ($\hat{\mathbf{u}}_A$) and direction cosines:** $\hat{\mathbf{u}}_A=\mathbf{A}/|\mathbf{A}|$ is dimensionless with length $1$. Its components $(\cos\alpha,\cos\beta,\cos\gamma)$ give the cosines from $+x$, $+y$, and $+z$.
- **Dot, cross, and scalar triple products:** $\mathbf{A}\cdot\mathbf{B}$ is a scalar ($0$ if perpendicular, $<0$ if obtuse). $\mathbf{A}\times\mathbf{B}$ is perpendicular to both factors by the right-hand rule, with magnitude equal to the parallelogram area ($0$ if parallel). $|(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}|$ is the parallelepiped volume ($0$ if coplanar).
- **Displacement ($\Delta x$) vs. distance ($d$):** Displacement is signed net position change ($\int v,dt$); distance is positive path length ($\int |v|,dt$). They match only without reversal.
- **Instantaneous velocity and acceleration:** $v=dx/dt$ and $a=dv/dt=v,dv/dx$. Slopes differentiate ($x\to v\to a$); signed areas integrate ($a\to v\to x$).
- **Free fall and terminal speed:** Without drag, all bodies accelerate downward at constant $g$, even at the apex ($v_y=0$). In air, drag grows with speed until it balances weight at constant terminal speed.
- **Projectile motion:** Ideal 2D motion under gravity alone ($a_x=0$, $a_y=-g$) along a downward parabola. Horizontal velocity stays constant; range depends on $V_0$, $\theta$, and $g$, never on mass.
- **Tangential ($a_t$) and normal ($a_n$) acceleration:** $a_t$ lies along the path and changes speed; $a_n$ points inward toward the center of curvature and changes direction. Uniform circular motion has $a_t=0$ and $a_n\neq 0$.
- **Relative velocity ($\mathbf{v}_{A/B}$):** Velocity of $A$ measured from translating frame $B$, with $\mathbf{v}_A=\mathbf{v}B+\mathbf{v}{A/B}$ and $\mathbf{v}_{B/A}=-\mathbf{v}_{A/B}$.

## 2. Formulas

Constants: $g=9.81\text{ m/s}^2=981\text{ cm/s}^2=32.2\text{ ft/s}^2$, $1\text{ rev}=2\pi\text{ rad}$, $1\text{ m/s}=3.6\text{ km/h}$.

### Vector algebra

![[phys1-2-01-vector-components-3d-addition.png|420]]
*2D component addition (a) and 3D decomposition along $\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}}$ (b). Adapted from Capote & Mandawe pp. 338, 340.*

$$\mathbf{A}=A_x\hat{\mathbf{i}}+A_y\hat{\mathbf{j}}+A_z\hat{\mathbf{k}},\quad A=\sqrt{A_x^2+A_y^2+A_z^2},\quad \hat{\mathbf{u}}_A=\frac{\mathbf{A}}{A},\quad \cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$$

$$|\mathbf{A}\pm\mathbf{B}|=\sqrt{A^2+B^2\pm 2AB\cos\theta},\quad R_x=\sum A_{ix},\quad R_y=\sum A_{iy},\quad \theta_R=\operatorname{atan2}(R_y,R_x)$$

$$\mathbf{A}\cdot\mathbf{B}=AB\cos\theta=A_xB_x+A_yB_y+A_zB_z,\quad \operatorname{comp}_{\mathbf{B}}\mathbf{A}=\frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|},\quad \operatorname{proj}_{\mathbf{B}}\mathbf{A}=\left(\frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}$$

$$\mathbf{A}\times\mathbf{B}=(A_yB_z-A_zB_y)\hat{\mathbf{i}}-(A_xB_z-A_zB_x)\hat{\mathbf{j}}+(A_xB_y-A_yB_x)\hat{\mathbf{k}},\quad |\mathbf{A}\times\mathbf{B}|=AB\sin\theta$$

Symbols: $\theta\in[0,\pi]$ is the tail-to-tail angle; $\mathbf{A}-\mathbf{B}=\mathbf{A}+(-\mathbf{B})=-(\mathbf{B}-\mathbf{A})$[^1]; $\mathbf{B}\times\mathbf{A}=-(\mathbf{A}\times\mathbf{B})$.

### 1D rectilinear and calculus kinematics

![[phys1-2-02-rectilinear-calculus-graphs.png|420]]
*Calculus relations across $x(t)$, $v(t)$, $a(t)$ with reversal at $v=0$ (a) and three-stage trapezoidal profile (b).*

$$v=\frac{dx}{dt},\quad a=\frac{dv}{dt}=\frac{d^2x}{dt^2}=v\frac{dv}{dx},\quad \Delta v=\int_{t_1}^{t_2}a,dt,\quad \Delta x=\int_{t_1}^{t_2}v,dt,\quad d=\int_{t_1}^{t_2}|v|,dt$$

Constant $a$: $v=v_0+at$, $\Delta x=v_0t+\frac{1}{2}at^2=\frac{1}{2}(v_0+v)t$, $v^2=v_0^2+2a,\Delta x$. Free fall ($+y$ up): $a_y=-g$. Units: $x$ ($\text{m}$, $\text{ft}$), $v$ ($\text{m/s}$, $\text{ft/s}$), $a$ ($\text{m/s}^2$, $\text{ft/s}^2$).

### 2D/3D motion and projectiles

![[phys1-2-03-projectile-level-and-incline.png|420]]
*Level and elevated cliff trajectories (a) and upslope incline geometry separating $\theta_{\text{slope}}$ from horizontal angle $\alpha$ (b).*

$$\mathbf{r}(t)=x\hat{\mathbf{i}}+y\hat{\mathbf{j}}+z\hat{\mathbf{k}},\quad \mathbf{v}=\frac{d\mathbf{r}}{dt},\quad \mathbf{a}=\frac{d\mathbf{v}}{dt},\quad y=x\tan\theta-\frac{gx^2}{2V_0^2\cos^2\theta}$$

Level ground ($y=0$): $x=(V_0\cos\theta)t$, $y=(V_0\sin\theta)t-\frac{1}{2}gt^2$, $t_{\text{peak}}=\dfrac{V_0\sin\theta}{g}$, $y_{\max}=\dfrac{(V_0\sin\theta)^2}{2g}$[^2], $T=\dfrac{2V_0\sin\theta}{g}$, $R=\dfrac{V_0^2\sin 2\theta}{g}$, $R_{\max}=\dfrac{V_0^2}{g}$ at $\theta=45^\circ$[^3].

Inclined plane $\beta>0$ ($\alpha$ from horizontal; $-$ upslope, $+$ downslope):

$$R_{\text{up/down}}=\frac{2V_0^2\sin(\alpha\mp\beta)\cos\alpha}{g\cos^2\beta},\quad \alpha_{\text{opt}}=45^\circ\pm\frac{\beta}{2},\quad R_{\max}=\frac{V_0^2}{g(1\pm\sin\beta)}$$

With slope-referenced angle $\theta_{\text{slope}}$ ($\alpha=\theta_{\text{slope}}\pm\beta$): $R_{\text{up/down}}=\dfrac{2V_0^2\sin\theta_{\text{slope}}\cos(\theta_{\text{slope}}\pm\beta)}{g\cos^2\beta}$[^4].

### Curvilinear, circular, and relative motion

![[phys1-2-04-curvilinear-normal-tangential.png|420]]
*Normal-tangential basis on a curve of radius $r$ (or $\rho$) showing $\mathbf{v}$, $\mathbf{a}_t$, $\mathbf{a}_n$, and total $\mathbf{a}$.*

$$a_t=\frac{dv}{dt}=r\alpha,\quad a_n=\frac{v^2}{\rho}=r\omega^2,\quad a=\sqrt{a_t^2+a_n^2},\quad \psi=\tan^{-1}\left(\frac{a_n}{|a_t|}\right)$$

Angular links ($\theta$ in $\text{rad}$, $N$ in $\text{rpm}$): $s=r\theta$, $v=r\omega$, $\omega=\dfrac{2\pi N}{60}$, $\rho=\dfrac{[1+(dy/dx)^2]^{3/2}}{|d^2y/dx^2|}$. Constant $\alpha$: $\omega_f=\omega_0+\alpha t$, $\theta=\omega_0t+\frac{1}{2}\alpha t^2=\frac{1}{2}(\omega_0+\omega_f)t$, $\omega_f^2=\omega_0^2+2\alpha\theta$.

![[phys1-2-05-relative-velocity-wind-river.png|420]]
*Relative velocity triangles: (a) river crossing for minimum time vs. zero drift, and (b) aircraft wind triangle.*

$$\mathbf{v}_A=\mathbf{v}_B+\mathbf{v}_{A/B},\qquad \mathbf{v}_A=\mathbf{v}_{A/W}+\mathbf{v}_W$$

River (width $W$): minimum time $t_{\min}=W/v_{B/W}$ (drift $v_Wt_{\min}$); zero drift $\sin\phi=v_W/v_{B/W}$ ($v_{B/W}>v_W$), ground speed $\sqrt{v_{B/W}^2-v_W^2}$.

## 3. Worked answers

**1. 2D vector addition and subtraction.** $\mathbf{A}=40.0\text{ m}$ at $35^\circ$ above $+x$; $\mathbf{B}=55.0\text{ m}$ at $50^\circ$ above $-x$; $\mathbf{C}=30.0\text{ m}$ at $25^\circ$ east of $-y$. Find $\mathbf{R}=\mathbf{A}+\mathbf{B}+\mathbf{C}$ and $\mathbf{D}=\mathbf{A}-\mathbf{B}$.

- $A_x=+32.766\text{ m}$, $A_y=+22.943\text{ m}$; $B_x=-35.353\text{ m}$, $B_y=+42.132\text{ m}$; $C_x=+12.679\text{ m}$, $C_y=-27.189\text{ m}$
- $R_x=+10.091\text{ m}$, $R_y=+37.886\text{ m}\implies R=\sqrt{10.091^2+37.886^2}=\boxed{39.21\text{ m}}$, $\theta_R=\boxed{75.09^\circ}$
- $D_x=+68.119\text{ m}$, $D_y=-19.189\text{ m}\implies D=\sqrt{68.119^2+(-19.189)^2}=\boxed{70.77\text{ m}}$, $\theta_D=\boxed{-15.73^\circ}$

**2. 3D vector algebra.** $\mathbf{A}=2\hat{\mathbf{i}}+4\hat{\mathbf{j}}+8\hat{\mathbf{k}}\text{ m}$, $\mathbf{B}=-2\hat{\mathbf{i}}+\hat{\mathbf{j}}-4\hat{\mathbf{k}}\text{ m}$, $\mathbf{C}=3\hat{\mathbf{i}}-\hat{\mathbf{j}}+2\hat{\mathbf{k}}\text{ m}$. Find $\hat{\mathbf{u}}_A$, $\theta$, $\operatorname{comp}_{\mathbf{B}}\mathbf{A}$, $\mathbf{A}\times\mathbf{B}$, and $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}$.

- $|\mathbf{A}|=\sqrt{84}\text{ m}$, $|\mathbf{B}|=\sqrt{21}\text{ m}\implies \hat{\mathbf{u}}_A=\mathbf{A}/\sqrt{84}=\boxed{0.218\hat{\mathbf{i}}+0.436\hat{\mathbf{j}}+0.873\hat{\mathbf{k}}}$
- $\mathbf{A}\cdot\mathbf{B}=-4+4-32=-32\text{ m}^2\implies \theta=\cos^{-1}(-32/42)=\boxed{139.6^\circ}$, $\operatorname{comp}_{\mathbf{B}}\mathbf{A}=-32/\sqrt{21}=\boxed{-6.98\text{ m}}$
- $\mathbf{A}\times\mathbf{B}=(-16-8)\hat{\mathbf{i}}-(-8+16)\hat{\mathbf{j}}+(2+8)\hat{\mathbf{k}}=\boxed{(-24\hat{\mathbf{i}}-8\hat{\mathbf{j}}+10\hat{\mathbf{k}})\text{ m}^2}$
- $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}=(-24)(3)+(-8)(-1)+(10)(2)=\boxed{-44\text{ m}^3}$

**3. 1D calculus motion.** (a) $x(t)=3.4t^3-5.4t\text{ m}$; find $a(5.0\text{ s})$, $t_{\text{rev}}$, $\Delta x$, and distance $d$ on $[0,2.0\text{ s}]$. (b) $v(t)=12t^4+7/t\text{ cm/s}$; find $\Delta s$ on $[0.2,0.3]\text{ s}$.

- $v(t)=10.2t^2-5.4\text{ m/s}$, $a(t)=20.4t\text{ m/s}^2\implies a(5.0)=\boxed{102.0\text{ m/s}^2}$
- $10.2t_{\text{rev}}^2=5.4\implies t_{\text{rev}}=\boxed{0.728\text{ s}}$, $x(0.7276)=-2.619\text{ m}$, $x(2.0)=+16.400\text{ m}$
- $\Delta x=\boxed{+16.40\text{ m}}$, $d=|-2.619|+|16.400-(-2.619)|=\boxed{21.64\text{ m}}$
- $\Delta s=[2.4t^5+7\ln t]_{0.2}^{0.3}=(-8.4220)-(-11.2653)=\boxed{2.84\text{ cm}}$

**4. Braking stop and trapezoidal train.** (a) Bike at $v_0=4.0\text{ m/s}$ brakes at $-2.0\text{ m/s}^2$; find distance in $3.0\text{ s}$. (b) Train covers $1000\text{ m}$ in $60.0\text{ s}$ with symmetric $a=\pm 3.40\text{ m/s}^2$ for $t_1$ each; find $t_1$ and $v_{\max}$ ($\text{km/h}$).

- $t_{\text{stop}}=4.0/2.0=2.00\text{ s}<3.0\text{ s}\implies d=4.0^2/[2(2.0)]=\boxed{4.00\text{ m}}$
- $(60.0-t_1)(3.40t_1)=1000\implies t_1^2-60.0t_1+294.118=0\implies t_1=\boxed{5.39\text{ s}}$ ($<30\text{ s}$)
- $v_{\max}=(3.40\text{ m/s}^2)(5.3853\text{ s})=18.310\text{ m/s}\times 3.6=\boxed{65.9\text{ km/h}}$

**5. Free fall and interception ($g=9.81\text{ m/s}^2$).** (a) Stone dropped from balloon ascending at $7.50\text{ m/s}$ hits ground in $6.00\text{ s}$; find $h$. (b) Ball 1 launches up at $80.0\text{ m/s}$; Ball 2 follows $5.00\text{ s}$ later to meet Ball 1 descending at $y=150\text{ m}$; find $v_{02}$.

- $-h=(7.50)(6.00)-4.905(6.00)^2=-131.58\text{ m}\implies h=\boxed{131.6\text{ m}}$
- $4.905t_1^2-80.0t_1+150=0\implies t_{1,\text{down}}=14.148\text{ s}$, $t_2=9.148\text{ s}$
- $v_{02}=[150+4.905(9.148)^2]/9.148=\boxed{61.3\text{ m/s}}$

**6. 3D derivative and cliff projectile ($g=9.81\text{ m/s}^2$).** (a) $\mathbf{r}(t)=(2\sin t)\hat{\mathbf{i}}+(4\cos t)\hat{\mathbf{j}}+3t^2\hat{\mathbf{k}}\text{ m}$; find $|\mathbf{v}(\pi)|$ and $|\mathbf{a}(\pi)|$. (b) Shot from a $45.0\text{ m}$ cliff at $V_0=60.0\text{ m/s}$, $\theta=35^\circ$; find $H_{\text{plain}}$, $T$, and $R$.

- $\mathbf{v}(\pi)=-2\hat{\mathbf{i}}+6\pi\hat{\mathbf{k}}\text{ m/s}\implies |\mathbf{v}(\pi)|=\boxed{18.96\text{ m/s}}$; $\mathbf{a}(\pi)=4\hat{\mathbf{j}}+6\hat{\mathbf{k}}\text{ m/s}^2\implies |\mathbf{a}(\pi)|=\boxed{7.21\text{ m/s}^2}$
- $V_{0x}=49.149\text{ m/s}$, $V_{0y}=34.415\text{ m/s}\implies H_{\text{plain}}=45.0+34.415^2/19.62=\boxed{105.4\text{ m}}$
- $4.905T^2-34.415T-45.0=0\implies T=\boxed{8.14\text{ s}}$, $R=(49.149)(8.1429)=\boxed{400.2\text{ m}}$

**7. Inclined-plane projectile ($g=9.81\text{ m/s}^2$).** $V_0=80.0\text{ m/s}$, $\beta=18^\circ$. Find (a) $R_{\text{up}}$ and $T_{\text{up}}$ at $\alpha=50^\circ$ above horizontal; (b) $R_{\text{down}}$ at (i) $\theta_{\text{slope}}=32^\circ$ above slope and (ii) $\alpha=32^\circ$ above horizontal.

- $R_{\text{up}}=2(80.0)^2\sin 32^\circ\cos 50^\circ/(9.81\cos^2 18^\circ)=\boxed{491.4\text{ m}}$, $T_{\text{up}}=491.37\cos 18^\circ/(80.0\cos 50^\circ)=\boxed{9.09\text{ s}}$
- Downslope (i), $\alpha=14^\circ$: $R_{\text{down,(i)}}=2(80.0)^2\sin 32^\circ\cos 14^\circ/(9.81\cos^2 18^\circ)=\boxed{741.7\text{ m}}$
- Downslope (ii), $\alpha=32^\circ$: $R_{\text{down,(ii)}}=2(80.0)^2\sin 50^\circ\cos 32^\circ/(9.81\cos^2 18^\circ)=\boxed{937.1\text{ m}}$

**8. Angular and circular acceleration.** (a) Flywheel from rest to $500\text{ rad/s}$ in $15.0\text{ s}$; find $\alpha$, $\theta$, and revolutions. (b) Bike on $r=100\text{ m}$ curve starts at $12.0\text{ m/s}$ with $a_t=0.80\text{ m/s}^2$; find $a$ and $\psi$ at $t=4.00\text{ s}$.

- $\alpha=500/15.0=\boxed{33.3\text{ rad/s}^2}$, $\theta=\frac{1}{2}(500)(15.0)=\boxed{3750\text{ rad}}$, $N_{\text{rev}}=3750/(2\pi)=\boxed{596.8\text{ rev}}$
- $v_4=15.20\text{ m/s}$, $a_{n,4}=15.20^2/100=2.310\text{ m/s}^2\implies a_4=\sqrt{0.80^2+2.310^2}=\boxed{2.45\text{ m/s}^2}$, $\psi_4=\boxed{70.90^\circ\text{ inward}}$

**9. Moving target and wind triangle.** (a) Mortar fires at $200\text{ ft/s}$, $53^\circ$ toward a tank approaching at $10.0\text{ ft/s}$ ($g=32.2\text{ ft/s}^2$); find $d_0$. (b) Plane at $300\text{ mph}$ airspeed in a $50.0\text{ mph}$ wind blowing toward East tracks $\text{N},30^\circ,\text{E}$; find heading and $v_g$.

- $T=2(200)\sin 53^\circ/32.2=9.921\text{ s}\implies d_0=(200\cos 53^\circ+10.0)(9.921)=\boxed{1293\text{ ft}}$
- $(0.500v_g-50.0)^2+(0.86603v_g)^2=300^2\implies v_g^2-50.0v_g-87500=0\implies v_g=\boxed{321.9\text{ mph}}$
- $v_{A/W,x}=110.93\text{ mph}$, $v_{A/W,y}=278.74\text{ mph}\implies \theta=\tan^{-1}(110.93/278.74)=\boxed{\text{N},21.7^\circ,\text{E}}$

## 4. Traps

- **Vector subtraction and cross-product signs:** $\mathbf{A}-\mathbf{B}\neq\mathbf{B}-\mathbf{A}$, and the $\hat{\mathbf{j}}$ cofactor in $\mathbf{A}\times\mathbf{B}$ carries a minus sign.
- **Quadrant error in $\tan^{-1}(R_y/R_x)$:** Calculators return $(-90^\circ,+90^\circ)$; add $180^\circ$ whenever $R_x<0$[^5].
- **Compass bearing vs. math angle:** Standard angles measure CCW from $+x$ East ($v_x=v\cos\theta$), while compass bearings ($\text{N},\theta,\text{E}$) measure CW from $+y$ North ($v_x=v\sin\theta$, $v_y=v\cos\theta$).
- **Wind "from" vs. "toward":** Aviation wind gives the direction it blows from; flip $180^\circ$ to the toward direction before adding $\mathbf{v}_A=\mathbf{v}_{A/W}+\mathbf{v}_W$.
- **Degree mode in calculus kinematics:** Evaluating $\sin t$ or $\cos t$ in $\mathbf{r}(t)$ requires Radian mode; $\sin(\pi)$ in Degree mode gives $\sin(3.1416^\circ)$ instead of $0$.
- **Braking past $t_{\text{stop}}$:** Check $t_{\text{stop}}=v_0/|a|$ first; substituting $t>t_{\text{stop}}$ makes brakes drive the body backward.
- **Distance vs. displacement on reversals:** Solve $v(t)=0$ inside $[t_1,t_2]$ and split the integral before summing path lengths.
- **Acceleration at the apex:** At peak height ($v_y=0$), acceleration remains $g$ downward, never zero.
- **Half-flight time and elevated targets:** Using $t_{\text{peak}}$ instead of $2t_{\text{peak}}$ yields $R/2$[^6]. Never apply $R=V_0^2\sin 2\theta/g$ when launch and landing heights differ; use $y=x\tan\theta-gx^2/(2V_0^2\cos^2\theta)$ with signed $y=-h$.
- **Incline angle reference ($\alpha$ vs. $\theta_{\text{slope}}$):** Verify whether the launch angle is measured from the horizontal or the slope before substituting.
- **Tangential acceleration typo and rpm units:** $a_t=dv/dt=r\alpha$, not $V/t$[^7]. Convert rpm to $\text{rad/s}$ ($\omega=2\pi N/60$) and revolutions to radians ($\times 2\pi$).

[^1]: Capote & Mandawe p. 338 misprints `A - B = A - B` and `z B_z` for $B_z\hat{\mathbf{k}}$; p. 340 prints `ΣFx` for `ΣFy`.

[^2]: Capote & Mandawe p. 358 Eq. 7 misprints the RHS as `V_o cos θ - 1/2 g t^2` instead of $(V_0\sin\theta)t-\frac{1}{2}gt^2$.

[^3]: Lesson 13, slide 9 prints "angle and velocity" in choice D; maximum level range depends only on $\theta=45^\circ$ ($\tan\theta=1$).

[^4]: Capote & Mandawe p. 360 writes $R=2V_0^2\sin\theta\cos(\theta\pm\beta)/(g\cos^2\beta)$, requiring $\theta$ from the incline, with $y=-R\sin\beta$ downslope.

[^5]: Capote & Mandawe p. 341 omits the $R_x<0$ quadrant check; p. 342 prints $\tan\theta=\Sigma F_x/\Sigma F_y$ (from vertical).

[^6]: Capote & Mandawe p. 359 reuses $t$ for $t_{\text{peak}}$ and $T$, prints `(±) y` on the LHS, and writes `θ = 0°` for apex $\theta_{\text{path}}=0^\circ$.

[^7]: Capote & Mandawe p. 364 misprints $a_t=V/t$ (valid only if $V_0=0$) and calls $a_t$ "centrifugal acceleration."
