---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Rotation & rigid-body dynamics"
drill: dyn-rotation-and-rigid-body-dynamics
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - reviewer
---

# Rotation & rigid-body dynamics - Reviewer

> [!abstract] What this lesson asks for
> - Planar kinematics: constant-$\alpha$ rotation, relative velocity, Instantaneous Center (IC), and Coriolis acceleration.
> - Planar Newton-Euler equations: slipping vs. tipping, fixed-axis pin reactions, center of percussion, and rolling with friction check.
> - Rigid-body work-energy, rotational kinetic energy, shaft power, and flywheel fluctuation.
> - Angular impulse-momentum, clutch engagement, and eccentric impact with contact-point restitution.
> - 3D compound angular acceleration, principal-axis Euler equations, and steady gyroscopic precession.

Full treatment and derivations: [[Rotation & rigid-body dynamics]].

## 1. Terms

- **Rigid body:** A body whose particles stay at fixed mutual distances under load. Off-center forces both translate and rotate it.
- **Planar motion:** All particles move parallel to one fixed plane: translation ($\omega=0,\alpha=0$), fixed-axis rotation, or general plane motion.
- **Instantaneous Center (IC):** Point with zero velocity at a given instant. Use for velocity only, never acceleration.
- **Coriolis acceleration:** Transverse term $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$ for a point sliding along a rotating frame.
- **Center of percussion:** Strike distance $q=I_O/(mr_G)=k_O^2/r_G$ from fixed pin $O$ giving zero horizontal pin reaction ($q=2L/3$ for a uniform rod).
- **Rolling without slipping:** Pure rolling where contact point $C$ has zero velocity ($v_G=R\omega$, $a_G=R\alpha$) and static friction satisfies $|f|\le\mu_s N$.
- **Coefficient of fluctuation ($C_s$):** Ratio $(\omega_{\max}-\omega_{\min})/\omega_{\text{avg}}$ quantifying flywheel speed regulation.
- **Eccentric impact:** Collision whose line of impact misses at least one mass center; apply restitution $e$ at contact point $C$, not $G$.
- **Gyroscopic precession:** Steady rotation $\boldsymbol{\Omega}_p$ of a spin axis under perpendicular torque $\mathbf{M}_G=\boldsymbol{\Omega}_p\times\mathbf{H}_s$.

![[dyn-3-01-planar-kinematics-ic-coriolis.webp|420]]
*Slider-crank IC velocity construction (left) and rotating-arm Coriolis components (right). Basis: Hibbeler Sec. 16.5-16.8.*

## 2. Formulas

### Planar kinematics

Speed conversion ($N$ in rpm): $\omega=2\pi N/60\ \text{rad/s}$.

Constant-$\alpha$ ($\theta$ in rad, $\omega$ in rad/s, $\alpha$ in $\text{rad/s}^2$): $$\omega_f=\omega_0+\alpha t,\qquad \theta=\omega_0 t+\frac{1}{2}\alpha t^2,\qquad \omega_f^2=\omega_0^2+2\alpha\theta,\qquad \theta=\frac{\omega_0+\omega_f}{2}t$$

Point kinematics ($r$ in m): $v=r\omega$, $a_t=r\alpha$, $a_n=r\omega^2=v^2/r$. Relative velocity and IC: $\mathbf{v}_B=\mathbf{v}A+\boldsymbol{\omega}\times\mathbf{r}{B/A}$, $v_P=\omega r_{P/\text{IC}}$.

Relative and rotating-frame acceleration ($\text{m/s}^2$): $$\mathbf{a}_B=\mathbf{a}A+\boldsymbol{\alpha}\times\mathbf{r}{B/A}-\omega^2\mathbf{r}_{B/A}$$ $$\mathbf{a}_B=\mathbf{a}A+\dot{\boldsymbol{\Omega}}\times\mathbf{r}{B/A}+\boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}_{B/A})+2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}+\mathbf{a}_{\text{rel}}$$

![[dyn-3-02-translation-fixed-axis-fbd.webp|420]]
*Accelerating crate normal shift $x_N$ (left) and pivoted rod pin reactions with $q=2L/3$ (right). Basis: Hibbeler Sec. 17.3-17.4.*

### Equations of motion and rolling

Newton-Euler ($m$ in kg, $I_G=mk_G^2$ in $\text{kg}\cdot\text{m}^2$): $$\sum F_x=ma_{Gx},\qquad \sum F_y=ma_{Gy},\qquad \sum M_G=I_G\alpha$$

Fixed pin $O$: $\sum M_O=I_O\alpha$, $I_O=I_G+mr_G^2$. Uniform block (base $b$, height $h$): $a_{\text{slip}}=\mu_s g$, $a_{\text{tip}}=g(b/h)$.

Pure rolling on incline (requires $\mu_s\ge\mu_{s,\min}$): $$a_G=\frac{g\sin\theta}{1+k_G^2/r^2},\qquad \mu_{s,\min}=\frac{\tan\theta}{1+r^2/k_G^2},\qquad \sum M_C=(I_G+mR^2)\alpha$$

Shape ratios $k_G^2/r^2$: sphere $2/5$, solid cylinder $1/2$, thin hoop $1$.

![[dyn-3-03-rolling-spool-incline-fbd.webp|420]]
*Stepped spool pulled at inner hub (left) and $30^\circ$ incline cylinder vs. hoop comparison (right). Basis: Hibbeler Sec. 17.5.*

### Energy, momentum, and 3D dynamics

Kinetic energy (J): $T=\frac{1}{2}mv_G^2+\frac{1}{2}I_G\omega^2$; fixed axis $\frac{1}{2}I_O\omega^2$; pure rolling $\frac{1}{2}I_{\text{IC}}\omega^2$.

Shaft power (W, $T$ in $\text{N}\cdot\text{m}$, $1\ \text{hp}=0.746\ \text{kW}$): $P=T\omega=2\pi NT$. Couple work: $U=\int M,d\theta$.

Flywheel fluctuation: $\Delta E=\frac{1}{2}I(\omega_{\max}^2-\omega_{\min}^2)=I\omega_{\text{avg}}^2 C_s$, with $C_s=(\omega_{\max}-\omega_{\min})/\omega_{\text{avg}}$.

![[dyn-3-04-rigid-body-energy-flywheel.webp|420]]
*Pivoted rod with spring (left) and coupled rolling-system energy partition (right). Basis: Hibbeler Sec. 18.4-18.5.*

Angular impulse-momentum: $I_O\omega_1+\sum\int M_O,dt=I_O\omega_2$. Contact-point restitution: $e=[(v_{C,B})_2-(v_{C,A})_2]/[(v_{C,A})_1-(v_{C,B})_1]$.

![[dyn-3-05-angular-impulse-eccentric-impact.webp|420]]
*Coaxial clutch engagement (left) and eccentric impact on a pivoted slender rod (right). Basis: Hibbeler Sec. 19.3-19.4.*

3D angular acceleration, principal-axis Euler (cyclic), and steady orthogonal gyroscopic moment (on rotor; hull reaction $-\mathbf{M}_G$): $$\boldsymbol{\alpha}=(\dot{\boldsymbol{\omega}})_{xyz}+\boldsymbol{\Omega}\times\boldsymbol{\omega},\qquad \sum M_x=I_x\dot{\omega}_x-(I_y-I_z)\omega_y\omega_z,\qquad M_G=I_s\omega_s\Omega_p$$

![[dyn-3-06-3d-kinematics-gyroscope.webp|420]]
*Spinning disk on rotating vertical shaft (left) and marine turbine gyroscopic bearing loads (right). Basis: Hibbeler Sec. 20.2-20.3, 21.5.*

## 3. Worked answers

**Example 1 (Flywheel deceleration).** Given: $\omega_0=12.57\ \text{rad/s}$, $\omega_f=10.68\ \text{rad/s}$, $t=0.75\ \text{s}$, $r=0.45\ \text{m}$.

- $\alpha=(10.68-12.57)/0.75=\boxed{-2.52\ \text{rad/s}^2}$
- $\theta=\frac{1}{2}(12.57+10.68)(0.75)=8.719\ \text{rad}=\boxed{1.39\ \text{rev}}$
- $a_t=(0.45)(2.52)=1.134\ \text{m/s}^2$; $a_n=(0.45)(10.68)^2=51.33\ \text{m/s}^2$
- $a=\sqrt{1.134^2+51.33^2}=\boxed{51.34\ \text{m/s}^2}$

**Example 5 (Pivoted slender rod).** Given: $m=6\ \text{kg}$, $L=1.2\ \text{m}$, $r_G=0.60\ \text{m}$, $g=9.81\ \text{m/s}^2$.

- $I_O=\frac{1}{3}(6)(1.2)^2=2.880\ \text{kg}\cdot\text{m}^2$
- $\alpha=mgr_G/I_O=(6)(9.81)(0.60)/2.880=\boxed{12.26\ \text{rad/s}^2\ \text{CW}}$
- $O_t=mg-mr_G\alpha=58.86-(6)(0.60)(12.2625)=\boxed{14.72\ \text{N}\ \text{up}}$ ($O_n=0$)
- Bottom: $\omega=\sqrt{2mgr_G/I_O}=\boxed{4.95\ \text{rad/s}}$; $O_n=mg+mr_G\omega^2=\boxed{147.2\ \text{N}\ \text{up}}$ ($2.5,mg$)
- $q=I_O/(mr_G)=2.880/(6\times0.60)=\boxed{0.800\ \text{m}}$ ($2L/3$)

**Example 8 (Cylinder vs. hoop on $30^\circ$ incline).** Given: $\theta=30^\circ$; (b) oiled $\mu_s=0.15,\mu_k=0.12$, $m=10\ \text{kg},R=0.20\ \text{m}$.

- Cylinder: $a_G=(9.81\sin 30^\circ)/1.5=\boxed{3.27\ \text{m/s}^2}$; $\mu_{s,\min}=\tan 30^\circ/3=\boxed{0.193}$
- Hoop: $a_G=(9.81\sin 30^\circ)/2=\boxed{2.45\ \text{m/s}^2}$; $\mu_{s,\min}=\tan 30^\circ/2=\boxed{0.289}$
- Oiled cylinder (slips, $\mu_s<0.193$): $N=(10)(9.81)\cos 30^\circ=84.96\ \text{N}$; $f=0.12(84.957)=10.195\ \text{N}$
- $a_G=g(\sin 30^\circ-0.12\cos 30^\circ)=\boxed{3.89\ \text{m/s}^2}$; $\alpha=fR/I_G=(10.195\times0.20)/0.200=\boxed{10.19\ \text{rad/s}^2}$

**Example 9 (Shaft power and flywheel energy).** Given: (a) $T=188\ \text{N}\cdot\text{m}$, $N=1{,}350\ \text{rpm}$; (b) $I=200\ \text{kg}\cdot\text{m}^2$, $300\to270\ \text{rpm}$.

- $\omega=2\pi(1{,}350)/60=141.37\ \text{rad/s}$; $P=T\omega=\boxed{26.58\ \text{kW}}=\boxed{35.63\ \text{hp}}$
- $\omega_1=31.416$, $\omega_2=28.274$, $\omega_{\text{avg}}=29.845\ \text{rad/s}$
- $\Delta E=\frac{1}{2}(200)(31.416^2-28.274^2)=\boxed{18.75\ \text{kJ}}$; $C_s=(31.416-28.274)/29.845=\boxed{0.1053}$

**Example 13 (Eccentric impact on pivoted rod).** Given: $m_r=4\ \text{kg}$, $L=1.0\ \text{m}$, $m_s=0.5\ \text{kg}$, $v_{s1}=12\ \text{m/s}$, $d=0.80\ \text{m}$, $e=0.6$.

- $I_O=\frac{1}{3}(4)(1.0)^2=1.3333\ \text{kg}\cdot\text{m}^2$
- $\omega_2=\frac{m_s v_{s1}d(1+e)}{I_O+m_s d^2}=\frac{(0.5)(12)(0.80)(1.6)}{1.3333+(0.5)(0.80)^2}=\boxed{4.65\ \text{rad/s}\ \text{CCW}}$ ($e=0$: $\boxed{2.90\ \text{rad/s}}$)
- $v_{s2}=d\omega_2-ev_{s1}=(0.80)(4.6452)-(0.6)(12)=\boxed{-3.48\ \text{m/s}}$ (left)
- $1-\cos\theta_{\max}=\frac{0.5(1.3333)(4.6452)^2}{(4)(9.81)(0.50)}=0.7332\implies\theta_{\max}=\boxed{74.5^\circ}$

**Example 15 (Marine turbine gyroscope).** Given: $m=1{,}800\ \text{kg}$, $k_s=0.35\ \text{m}$, $N_s=3{,}600\ \text{rpm}$, $v=12\ \text{m/s}$, $R=400\ \text{m}$, $d=1.60\ \text{m}$.

- $I_s=(1{,}800)(0.35)^2=220.5\ \text{kg}\cdot\text{m}^2$; $\omega_s=376.99\ \text{rad/s}$; $\Omega_p=12/400=0.0300\ \text{rad/s}$
- $M_G=I_s\omega_s\Omega_p=\boxed{2.49\ \text{kN}\cdot\text{m}}$ ($+y$ on rotor); $F_g=2{,}493.8/1.60=1{,}558.6\ \text{N}$
- $A_z=8{,}829.0+1{,}558.6=\boxed{10.39\ \text{kN}\ \text{up}}$ (aft); $B_z=8{,}829.0-1{,}558.6=\boxed{7.27\ \text{kN}\ \text{up}}$ (forward)

## 4. Traps

1. **Raw rpm in radian equations:** Always convert via $\omega=2\pi N/60$.
2. **IC used for acceleration:** $\mathbf{v}_{\text{IC}}=\mathbf{0}$, but $\mathbf{a}_{\text{IC}}\ne\mathbf{0}$ ($a_C=R\omega^2$ upward for a rolling wheel).
3. **Missing factor of 2 in Coriolis:** Use $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$, not $\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$.
4. **Assuming $f=\mu_s N$ on a rolling wheel:** Solve with $a_G=R\alpha$ first, then check $|f|\le\mu_s N$. Drop $a_G=R\alpha$ once slipping starts.
5. **Using $I_G$ about a fixed pin $O$:** Use $I_O=I_G+mr_G^2$ in $\sum M_O=I_O\alpha$ and $T=\frac{1}{2}I_O\omega^2$.
6. **Dropping rotational KE when rolling:** Include both $\frac{1}{2}mv_G^2$ and $\frac{1}{2}I_G\omega^2$ (omitting it overestimates a cylinder's speed by about $22\%$).
7. **Subtracting static rolling-friction work:** Static friction at the rolling contact does zero work ($U_f=0$).
8. **Conserving linear momentum across a fixed pin:** Conserve $H_O$ about pin $O$ instead of linear momentum.
9. **Applying restitution $e$ at $G$:** Apply $e$ to normal velocities at contact point $C$ ($v_C=d\omega$).
10. **Setting $\boldsymbol{\alpha}=\mathbf{0}$ for constant 3D spin/precession:** If the spin axis rotates, $\boldsymbol{\alpha}=\boldsymbol{\Omega}\times\boldsymbol{\omega}_s\ne\mathbf{0}$.
11. **Reversing the gyroscopic sign:** $\mathbf{M}_G=\boldsymbol{\Omega}_p\times\mathbf{H}_s$ acts on the rotor; the hull feels $-\mathbf{M}_G$.
