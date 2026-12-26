---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Rotation & rigid-body dynamics"
drill: dyn-planar-kinematics-of-rigid-bodies
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - planar-kinematics
  - instantaneous-centers
  - relative-motion
  - coriolis-acceleration
  - reviewer
---

# Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion - Reviewer

> [!abstract] What this lesson asks for
> - Classify planar motion and solve belt- or gear-coupled fixed-axis shafts.
> - Differentiate geometric constraints for sliding ladders and booms (absolute motion).
> - Solve velocities by relative-velocity vectors, rolling without slipping, and dual-radius spools.
> - Locate the Instantaneous Center (IC) and apply the Aronhold-Kennedy theorem.
> - Solve accelerations in translating frames (linkages, rolling wheels) and rotating frames (Coriolis).

Full treatment and derivations: [[Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion]].

## 1. Terms

- **Rigid body:** Constant distance between any two particles ($|\mathbf{r}_{B/A}|=\text{const}$). Every line rotates through the same $\Delta\theta$, so $\boldsymbol{\omega}$ and $\boldsymbol{\alpha}$ belong to the whole body.
- **Planar motion:** All particles move parallel to the $x$-$y$ plane; CCW rotation is $+\mathbf{k}$.
- **Translation ($\omega=0,\alpha=0$):** Every line keeps its orientation. Particles trace parallel lines (rectilinear) or congruent curves (curvilinear), with $\mathbf{v}_B=\mathbf{v}_A$ and $\mathbf{a}_B=\mathbf{a}_A$.
- **Fixed-axis rotation:** Particles outside the axis move on circles centered on that axis.
- **General plane motion:** Simultaneous translation and rotation (rolling wheels, sliding ladders, connecting rods).
- **Absolute motion:** Differentiating one geometric constraint ($x(\theta)$, $y(\theta)$, or law of cosines) with respect to time.
- **Instantaneous Center (IC):** Point with zero velocity at a given instant. Use for velocity only, never acceleration.
- **Aronhold-Kennedy theorem:** For any three bodies ($i,j,k$) in planar motion, their instant centers ($I_{ij},I_{ik},I_{jk}$) are collinear.
- **Centrodes:** Fixed-plane (space centrode) and body-fixed (body centrode) loci traced by the IC.
- **Transport theorem:** Relates a vector's time derivative in a fixed frame to its derivative in a frame rotating at $\boldsymbol{\Omega}$.
- **Coriolis acceleration:** Transverse term $2\boldsymbol{\Omega}\times(\mathbf{v}_{B/A})_{\text{rel}}$, directed $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in the sense of $\boldsymbol{\Omega}$.

![[dyn-pk-01-planar-motion-types.webp|420]]
*Translation types, fixed-axis vectors, and belt-coupled stepped pulley (Example 1). Hibbeler Sec. 16.1, 16.3.*

## 2. Formulas

### Fixed-axis rotation and coupling

Speed conversion ($N$ in rpm): $\omega=2\pi N/60\ \text{rad/s}$.

Constant-$\alpha$ ($\theta$ in rad, $\omega$ in $\text{rad/s}$, $\alpha$ in $\text{rad/s}^2$, $t$ in s): $$\omega_f=\omega_0+\alpha t,\qquad \theta=\omega_0 t+\frac{1}{2}\alpha t^2,\qquad \omega_f^2=\omega_0^2+2\alpha\theta$$

Point kinematics ($r$ in m): $$\mathbf{v}_P=\boldsymbol{\omega}\times\mathbf{r},\qquad \mathbf{a}_P=\boldsymbol{\alpha}\times\mathbf{r}-\omega^2\mathbf{r}$$ Scalar forms: $v=r\omega$, $a_t=r\alpha$, $a_n=r\omega^2=v^2/r$, $a=\sqrt{a_t^2+a_n^2}$.

No-slip belt or gear mesh: $r_A\omega_A=r_B\omega_B$ and $r_A\alpha_A=r_B\alpha_B$. Normal accelerations differ when $r_A\neq r_B$. On a stepped drum, both radii share $\omega$ and $\alpha$.

![[dyn-pk-02-absolute-motion-ladder.webp|420]]
*Sliding ladder constraint with midpoint circle (Example 2) and hydraulic boom triangle. Hibbeler Sec. 16.4; Meriam & Kraige Sec. 5/3.*

### Relative velocity, rolling, and IC

Translating frame ($\mathbf{r}_{B/A}=\mathbf{r}_B-\mathbf{r}_A$ in m): $$\mathbf{v}_B=\mathbf{v}_A+\boldsymbol{\omega}\times\mathbf{r}_{B/A},\qquad (\omega\mathbf{k})\times(r_x\mathbf{i}+r_y\mathbf{j})=-\omega r_y\mathbf{i}+\omega r_x\mathbf{j}$$

IC velocity ($r_{P/\text{IC}}$ in m): $v_P=\omega r_{P/\text{IC}}$; $\omega=v_A/r_{A/\text{IC}}=v_B/r_{B/\text{IC}}$.

IC count for $n$ links (including ground link 1): $N=n(n-1)/2$.

Aronhold-Kennedy speed ratio (same sense if $I_{ij}$ lies outside $I_{1i}I_{1j}$): $$\frac{\omega_j}{\omega_i}=\frac{\overline{I_{1i}I_{ij}}}{\overline{I_{1j}I_{ij}}}$$

![[dyn-pk-03-relative-velocity-decomposition.webp|420]]
*Four-bar velocity decomposition and dual-radius spool rolling without slipping (Example 5). Hibbeler Sec. 16.5.*

Pure rolling on flat ground ($R$ outer, $r$ inner hub, contact point $C$): $$s_G=R\theta,\qquad v_G=R\omega,\qquad a_G=R\alpha,\qquad \mathbf{a}_C=R\omega^2\mathbf{j}$$ Dual-radius spool horizontal pull: $v_P=\omega(R-r)$ (bottom); $v_Q=\omega(R+r)$ (top). Gear between parallel racks (signed $v_A,v_B$): $v_G=(v_A+v_B)/2$ and $\omega=(v_A-v_B)/(2R)$.

![[dyn-pk-04-instantaneous-center-rules.webp|420]]
*Four IC location rules, slider-crank IC (Example 6), and gear between racks (Example 7). Hibbeler Sec. 16.6.*

### Relative acceleration and rotating frames

Translating frame ($A,B$ fixed on the same rigid body): $$\mathbf{a}_B=\mathbf{a}A+\boldsymbol{\alpha}\times\mathbf{r}{B/A}-\omega^2\mathbf{r}_{B/A}$$ Components: $a_{Bx}=a_{Ax}-\alpha r_y-\omega^2 r_x$; $a_{By}=a_{Ay}+\alpha r_x-\omega^2 r_y$.

![[dyn-pk-05-relative-acceleration-rolling.webp|420]]
*Relative acceleration components and rolling wheel with $\mathbf{a}_C=R\omega^2\mathbf{j}$. Hibbeler Sec. 16.7.*

Rotating frame ($\boldsymbol{\Omega},\dot{\boldsymbol{\Omega}}$): $$\mathbf{v}_B=\mathbf{v}A+\boldsymbol{\Omega}\times\mathbf{r}{B/A}+(\mathbf{v}_{B/A})_{\text{rel}}$$ $$\mathbf{a}B=\mathbf{a}A+\dot{\boldsymbol{\Omega}}\times\mathbf{r}{B/A}+\boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}{B/A})+2\boldsymbol{\Omega}\times(\mathbf{v}_{B/A})_{\text{rel}}+(\mathbf{a}_{B/A})_{\text{rel}}$$ Coriolis magnitude: $a_{\text{Cor}}=2\Omega v_{\text{rel}}$. Curved slot (radius $\rho$): $(\mathbf{a}_{B/A})_{\text{rel},n}=v_{\text{rel}}^2/\rho$ toward center of curvature.

![[dyn-pk-06-rotating-frame-coriolis.webp|420]]
*Pin-in-slot rotating frame (Example 10) and collar on curved rotating vane. Hibbeler Sec. 16.8.*

## 3. Worked answers

**Example 1. Belt-coupled stepped pulley** Given: $r_A=0.08\ \text{m}$, $\omega_{A0}=0$, $\alpha_A=12\ \text{rad/s}^2$, $R_B=0.24\ \text{m}$, $r_B=0.12\ \text{m}$, $t=3.0\ \text{s}$. $$\omega_A=(12\ \text{rad/s}^2)(3.0\ \text{s})=36.00\ \text{rad/s}$$ $$v_{\text{belt}}=(0.08)(36.00)=2.880\ \text{m/s},\quad a_{t,\text{belt}}=(0.08)(12)=0.960\ \text{m/s}^2$$ $$\omega_B=\frac{2.880}{0.24}=12.00\ \text{rad/s},\quad \alpha_B=\frac{0.960}{0.24}=4.000\ \text{rad/s}^2$$ $$v_C=(0.12)(12.00)=\boxed{1.44\ \text{m/s}},\quad a_C=(0.12)(4.000)=\boxed{0.480\ \text{m/s}^2}$$ $$s_C=\frac{1}{2}(0.480)(3.0)^2=\boxed{2.16\ \text{m}},\quad a_P=\sqrt{0.960^2+(0.24\cdot12.00^2)^2}=\boxed{34.6\ \text{m/s}^2}$$

**Example 2. Sliding ladder (absolute motion)** Given: $L=5.0\ \text{m}$, $v_A=2.0\ \text{m/s}$ right, $a_A=0$, $\theta=30^\circ$. $$\dot{\theta}=-\frac{2.0\ \text{m/s}}{(5.0\ \text{m})\sin 30^\circ}=-0.8000\ \text{rad/s}=\boxed{0.800\ \text{rad/s CW}}$$ $$v_B=(5.0)\cos 30^\circ(-0.8000)=-3.464\ \text{m/s}=\boxed{3.46\ \text{m/s down}}$$ $$\ddot{\theta}=-\cot 30^\circ(-0.8000)^2=-1.1085\ \text{rad/s}^2=\boxed{1.11\ \text{rad/s}^2\ \text{CW}}$$ $$a_B=(5.0)\cos 30^\circ(-1.1085)-(5.0)\sin 30^\circ(-0.8000)^2=\boxed{-6.40\ \text{m/s}^2}$$ $$v_G=\sqrt{1.000^2+(-1.732)^2}=\boxed{2.00\ \text{m/s}},\quad a_G=\frac{1}{2}|a_B|=\boxed{3.20\ \text{m/s}^2\ \text{down}}$$

**Example 5. Dual-radius spool** Given: $R=0.30\ \text{m}$, $r=0.15\ \text{m}$, pull $1.20\ \text{m/s}$ right. Bottom ($P$): $\omega=\frac{1.20}{0.30-0.15}=\boxed{8.00\ \text{rad/s CW}}$, $v_G=(8.00)(0.30)=\boxed{2.40\ \text{m/s right}}$. Top ($Q$): $\omega=\frac{1.20}{0.30+0.15}=\boxed{2.67\ \text{rad/s CW}}$, $v_G=(2.667)(0.30)=\boxed{0.800\ \text{m/s right}}$.

**Example 6. Slider-crank velocity by IC** Given: $r=0.15\ \text{m}$, $L=0.45\ \text{m}$, $\omega_{OA}=12.0\ \text{rad/s CCW}$, $\theta=60^\circ$. $$x_A=0.0750\ \text{m},\quad y_A=0.1299\ \text{m},\quad \phi=16.78^\circ,\quad x_B=0.5058\ \text{m}$$ $$v_A=(0.15)(12.0)=1.800\ \text{m/s},\quad y_{\text{IC}}=0.5058\tan 60^\circ=0.8761\ \text{m}$$ $$r_{A/\text{IC}}=\sqrt{0.4308^2+0.7462^2}=0.8617\ \text{m},\quad r_{B/\text{IC}}=0.8761\ \text{m}$$ $$\omega_{AB}=\frac{1.800}{0.8617}=\boxed{2.09\ \text{rad/s CW}},\quad v_B=(2.089)(0.8761)=\boxed{1.83\ \text{m/s left}}$$

**Example 7. Gear between two moving racks** Given: $R=0.16\ \text{m}$, $v_A=+3.0\ \text{m/s}$ (top), $v_B=-1.8\ \text{m/s}$ (bottom). $$\frac{3.0}{d}=\frac{1.8}{0.32-d}\implies d=0.2000\ \text{m}$$ $$\omega=\frac{3.0}{0.2000}=\boxed{15.0\ \text{rad/s CW}},\quad v_G=\frac{3.0-1.8}{2}=\boxed{0.600\ \text{m/s right}}$$

**Example 8. Slider-crank relative acceleration** Given: Example 6 state, $\alpha_{OA}=0$, $\omega_{AB}=-2.0889\ \text{rad/s}$, $\mathbf{r}_{B/A}=(0.4308\mathbf{i}-0.1299\mathbf{j})\ \text{m}$. $$\mathbf{a}A=-(12.0)^2(0.0750\mathbf{i}+0.1299\mathbf{j})=(-10.80\mathbf{i}-18.71\mathbf{j})\ \text{m/s}^2$$ $$\mathbf{j}:\ 0=-18.706+0.4308\alpha{AB}+0.5668\implies \alpha_{AB}=\boxed{42.1\ \text{rad/s}^2\ \text{CCW}}$$ $$\mathbf{i}:\ a_B=-10.800+0.1299(42.102)-1.880=\boxed{-7.21\ \text{m/s}^2}$$

**Example 10. Crank pin in slotted rocker arm (Coriolis)** Given: $CB=0.25\ \text{m}$, $\omega_{CB}=6.0\ \text{rad/s CCW}$, $\alpha_{CB}=0$, $r_B=0.50\ \text{m}$, $\mathbf{u}_r=0.8\mathbf{i}+0.6\mathbf{j}$, $\mathbf{u}_\theta=-0.6\mathbf{i}+0.8\mathbf{j}$. $$\mathbf{v}_B=-1.500\mathbf{i}\ \text{m/s},\quad \mathbf{a}B=-9.000\mathbf{j}\ \text{m/s}^2$$ $$v{\text{rel}}=(-1.500)(0.8)=-1.200\ \text{m/s},\quad \Omega=\frac{(-1.500)(-0.6)}{0.50}=\boxed{1.80\ \text{rad/s CCW}}$$ $$a_{\text{Cor}}=2(1.800)(-1.200)=-4.320\ \text{m/s}^2,\quad a_{B,\theta}=(-9.000)(0.8)=-7.200\ \text{m/s}^2$$ $$\dot{\Omega}=\frac{-7.200-(-4.320)}{0.50}=\boxed{-5.76\ \text{rad/s}^2\ (\text{CW})}$$

## 4. Traps

1. **Setting $\mathbf{a}_{\text{IC}}=\mathbf{0}$.** The IC has zero velocity, not zero acceleration; on a rolling wheel, $a_C=R\omega^2$ upward.
2. **Using $\text{rpm}$ directly.** Convert via $\omega=2\pi N/60$ before computing $v$, $a_n$, or $a_{\text{Cor}}$.
3. **Reversing $\mathbf{r}_{B/A}$.** Always point $\mathbf{r}_{B/A}=\mathbf{r}_B-\mathbf{r}_A$ from base $A$ to target $B$.
4. **Assuming curvilinear translation has $\omega\neq 0$.** Particles have $a_n=v^2/\rho$, yet $\omega=0$ and $\alpha=0$ for the body.
5. **Plugging in $\theta$ before differentiating.** Differentiate geometric constraints symbolically first.
6. **Equating normal accelerations across belts or gears.** Only $r_1\omega_1=r_2\omega_2$ and $r_1\alpha_1=r_2\alpha_2$ match at the rim.
7. **Omitting centripetal acceleration of a constant-speed crank pin.** Even if $\alpha_{OA}=0$, $a_A=r\omega_{OA}^2$ toward $O$.
8. **Skipping velocity before acceleration.** The $-\omega^2\mathbf{r}_{B/A}$ term requires $\omega$ first.
9. **Wrong roll direction on a bottom-pulled spool.** Pulling right below the inner hub ($r<R$) rolls right (CW).
10. **Dropping the $2$ in Coriolis acceleration.** Use $2\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$, never $\boldsymbol{\Omega}\times\mathbf{v}_{\text{rel}}$.
11. **Omitting normal relative acceleration in a curved slot.** Add $(\mathbf{a}_{\text{rel}})_n=v_{\text{rel}}^2/\rho$ toward the center of curvature.
12. **Treating $a_G=R\alpha$ as total acceleration on a curved track.** Add $a_{G,n}=v_G^2/(\rho\pm R)$ perpendicular to the track.
