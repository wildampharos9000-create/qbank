---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Robotics kinematics, dynamics & control"
drill: mech-robotics-kinematics-dynamics-and
board-subject: MD
tags:
  - mechatronics-engineering
  - robotics-kinematics-dynamics-control
  - reviewer
---

# Robotics kinematics, dynamics & control - Reviewer

> [!abstract] What this lesson asks for
> - Compute spatial mobility, encoder tip resolution and backlash error; compare industrial topologies, workspaces, repeatability and accuracy.
> - Build and invert $3\times 3$ rotation matrices and $4\times 4$ homogeneous transforms with correct multiplication order.
> - Assemble Standard DH tables and solve planar/SCARA forward kinematics and 2R/3R inverse kinematics (both branches, plus Pieper wrist decoupling).
> - Form the Jacobian, identify singularities and manipulability, map velocities, and compute static joint torques ($\boldsymbol{\tau}=J^T\mathbf{F}$).
> - Plan cubic and trapezoidal (LSPB) trajectories, compute 2R Euler-Lagrange torques, tune critically damped PD gains, and find gravity droop and impedance contact force.

Full treatment, derivations and every worked step: [[Robotics kinematics, dynamics & control]].

## 1. Terms

- **Open kinematic chain:** Rigid links ($0$ base to $n$ flange) joined end-to-end by $n$ independently actuated joints.
- **Revolute (R) / prismatic (P) joints:** 1-DOF lower pairs allowing pure rotation ($\theta_i$) or linear translation ($d_i$).
- **Degrees of freedom (DOF):** Independent scalar variables fixing every link pose; arbitrary 3D pose needs 6 DOF (3 position, 3 orientation). Arms with $>6$ DOF are kinematically redundant.
- **Reachable vs. dexterous workspace:** Reachable workspace is all points touched in at least one orientation; dexterous workspace is the subset reachable from all orientations.
- **Repeatability vs. accuracy:** Repeatability is scatter radius returning to a taught point ($\pm 0.02\text{ to }0.10\text{ mm}$); accuracy is error to a newly commanded coordinate ($0.2\text{ to }1.0\text{ mm}$). Robots are more repeatable than accurate.
- **Control resolution:** Smallest incremental tip move commanded by encoder and drive.
- **Gimbal lock:** Representation singularity of three-angle sets (ZYX RPY at pitch $\beta=\pm 90^\circ$) where two axes align; controllers use unit quaternions to avoid it.
- **Pieper spherical wrist:** Three intersecting revolute axes ($z_3,z_4,z_5$) at wrist center $\mathbf{p}_w$, decoupling 6-DOF IK into 3-DOF position and 3-DOF orientation.
- **Kinematic singularity:** Posture where $\det J=0$, removing a motion direction and driving $\dot{\mathbf{q}}=J^{-1}\mathbf{v}_e\to\infty$ (2R boundary at $\theta_2=0^\circ,180^\circ$; wrist lock at $\theta_5=0^\circ$).
- **Path vs. trajectory:** Path is a geometric curve; trajectory adds a time law $\mathbf{q}(t)$ for position, velocity and acceleration.
- **Hybrid vs. impedance control:** Hybrid control splits orthogonal task axes into position and force subspaces via selection matrix $S$; impedance control sets virtual stiffness $K_e$ and damping $B_e$ during contact.

| Topology | First 3 joints | Workspace | Mechanical trait |
| :---- | :---- | :---- | :---- |
| **Cartesian** | PPP | Box | Highest stiffness, $J=I$ |
| **Cylindrical** | RPP | Hollow cylinder | Simple radial/vertical reach |
| **Spherical** | RRP | Spherical shell | Long reach, varying boom inertia |
| **SCARA** | RRP (RRPR) | Annulus | Vertically stiff, horizontally compliant |
| **Articulated (6R)** | RRR (+ 3R wrist) | Near-sphere | Best workspace/footprint, low stiffness |
| **Parallel (Delta)** | Closed chains | Dome | Base motors, high acceleration, small volume |

![[rob-01-configurations-and-workspace.webp|420]]
*SCARA skeleton and annular workspace (a), stiffness vs. dexterity across topologies (b), and repeatability vs. accuracy (c). Based on Craig Ch. 1 and Niku Ch. 1.*

## 2. Formulas

### Mobility, resolution and spatial transforms

$$M=6(N-1)-\sum_{i=1}^{J}(6-f_i),\qquad M_{\text{serial }n\text{ 1-DOF}}=n,\qquad \Delta\theta_{\text{joint}}=\frac{2\pi}{N_{\text{cpr}}N_g},\qquad \Delta s=L\Delta\theta_{\text{joint}}$$ $N$ links including base, $J$ joints, $f_i$ joint DOF, $N_{\text{cpr}}$ counts/rev ($2^b$ for $b$-bit), $N_g$ gear ratio, $L$ reach (m).

$$R^{-1}=R^T,\qquad \det(R)=+1,\qquad {}^A\mathbf{p}={}^A R_B,{}^B\mathbf{p}+{}^A\mathbf{p}_B,\qquad {}^B T_A=({}^A T_B)^{-1}=\begin{bmatrix}{}^A R_B^T & -{}^A R_B^T,{}^A\mathbf{p}_B\\mathbf{0}^T & 1\end{bmatrix}$$ $R_x(\phi)$ puts $-\sin\phi$ at $(2,3)$; $R_y(\theta)$ puts $+\sin\theta$ at $(1,3)$ and $-\sin\theta$ at $(3,1)$; $R_z(\psi)$ puts $-\sin\psi$ at $(1,2)$. Post-multiply for current (moving) axes; pre-multiply for fixed (base) axes.

### Standard DH and inverse kinematics

Standard DH (Spong, Siciliano, Niku): $a_i$ length along $x_i$, $\alpha_i$ twist about $x_i$, $d_i$ offset along $z_{i-1}$, $\theta_i$ angle about $z_{i-1}$. $${}^{i-1}A_i=\text{Rot}_{z,\theta_i}\text{Trans}_{z,d_i}\text{Trans}_{x,a_i}\text{Rot}_{x,\alpha_i}=\begin{bmatrix}c\theta_i&-s\theta_i c\alpha_i&s\theta_i s\alpha_i&a_i c\theta_i\s\theta_i&c\theta_i c\alpha_i&-c\theta_i s\alpha_i&a_i s\theta_i\0&s\alpha_i&c\alpha_i&d_i\0&0&0&1\end{bmatrix}$$

![[rob-03-dh-parameters-and-fk.webp|420]]
*Standard DH link geometry $(a_i,\alpha_i,d_i,\theta_i)$ (a) and top view of the 3-DOF RRP SCARA in Worked Example 3 (b). Based on Spong et al. Ch. 3.*

2R planar FK and IK ($|L_1-L_2|\le\sqrt{x^2+y^2}\le L_1+L_2$, $\theta_2$ relative to link 1): $$x=L_1 c_1+L_2 c_{12},\qquad y=L_1 s_1+L_2 s_{12},\qquad D=\cos\theta_2=\frac{x^2+y^2-L_1^2-L_2^2}{2L_1 L_2}$$ $$\theta_2=\text{atan2}!\left(\pm\sqrt{1-D^2},D\right),\qquad \theta_1=\text{atan2}(y,x)-\text{atan2}(L_2\sin\theta_2,L_1+L_2\cos\theta_2)$$ Sign $+$ gives elbow-down ($\theta_2>0$); $-$ gives elbow-up ($\theta_2<0$). For 3R planar $(x,y,\phi)$, find $x_w=x-L_3\cos\phi$, $y_w=y-L_3\sin\phi$, solve 2R, then $\theta_3=\phi-\theta_1-\theta_2$. Pieper 6-DOF wrist: $\mathbf{p}_w=\mathbf{p}_e-d_6\mathbf{a}_e$, ${}^3 R_6=({}^0 R_3)^T,{}^0 R_6$.

![[rob-04-inverse-kinematics-branches.webp|420]]
*Elbow-down and elbow-up 2R inverse-kinematics branches inside the annular workspace (Worked Example 4). Based on Spong et al. Ch. 3.*

### Jacobian, singularities and static forces

$$\begin{bmatrix}\mathbf{v}_e\\boldsymbol{\omega}e\end{bmatrix}=J(\mathbf{q})\dot{\mathbf{q}},\qquad J{\text{R},i}=\begin{bmatrix}\mathbf{z}_{i-1}\times(\mathbf{p}_e-\mathbf{p}_{i-1})\\mathbf{z}_{i-1}\end{bmatrix},\qquad J_{\text{P},i}=\begin{bmatrix}\mathbf{z}_{i-1}\\mathbf{0}\end{bmatrix}$$ $$J_{2\text{R}}=\begin{bmatrix}-L_1 s_1-L_2 s_{12}&-L_2 s_{12}\L_1 c_1+L_2 c_{12}&L_2 c_{12}\end{bmatrix},\qquad \det J_{2\text{R}}=L_1 L_2\sin\theta_2,\qquad w(\mathbf{q})=\sqrt{\det(JJ^T)},\qquad \boldsymbol{\tau}=J^T(\mathbf{q})\mathbf{F}$$ $\dot{\mathbf{q}}$ in rad/s (m/s), $\mathbf{v}_e$ in m/s, $\mathbf{F}$ in N ($\text{N}\cdot\text{m}$), $\boldsymbol{\tau}$ in $\text{N}\cdot\text{m}$ (N). Power check: $\boldsymbol{\tau}^T\dot{\mathbf{q}}=\mathbf{F}^T\mathbf{v}_e$.

![[rob-05-jacobian-and-singularity.webp|420]]
*2R manipulability ellipses at $\theta_2=90^\circ$ (a) vs. near-singular $\theta_2=15^\circ$ (b) with static tip force mapping. Based on Siciliano et al. Ch. 3.*

### Dynamics, trajectories and control

$$M(\mathbf{q})\ddot{\mathbf{q}}+C(\mathbf{q},\dot{\mathbf{q}})\dot{\mathbf{q}}+\mathbf{G}(\mathbf{q})=\boldsymbol{\tau}-J^T\mathbf{F}_{\text{ext}},\qquad \tau_{m,i}=J_{m,i}N_{g,i}\ddot{q}_i+\frac{\tau_i}{N_{g,i}\eta_{g,i}}$$ $M(\mathbf{q})$ is symmetric positive definite ($\text{kg}\cdot\text{m}^2$). Vertical 2R lumped masses $m_1,m_2$: $M_{11}=(m_1+m_2)L_1^2+m_2 L_2^2+2m_2 L_1 L_2 c_2$, $M_{12}=m_2 L_2^2+m_2 L_1 L_2 c_2$, $M_{22}=m_2 L_2^2$; $C_1=-m_2 L_1 L_2 s_2(2\dot{\theta}_1\dot{\theta}_2+\dot{\theta}_2^2)$, $C_2=m_2 L_1 L_2 s_2\dot{\theta}1^2$; $G_1=(m_1+m_2)gL_1 c_1+m_2 gL_2 c{12}$, $G_2=m_2 gL_2 c_{12}$.

Rest-to-rest cubic ($\Delta q=q_f-q_0$, duration $t_f$) and trapezoidal LSPB: $$q(t)=q_0+\frac{3\Delta q}{t_f^2}t^2-\frac{2\Delta q}{t_f^3}t^3,\qquad \dot{q}_{\max}=\frac{3|\Delta q|}{2t_f},\qquad \ddot{q}_{\max}=\frac{6|\Delta q|}{t_f^2}$$ $$\ddot{q}_b\ge\ddot{q}_{\min}=\frac{4|\Delta q|}{t_f^2},\qquad t_b=\frac{t_f}{2}-\frac{1}{2}\sqrt{\frac{t_f^2\ddot{q}_b-4|\Delta q|}{\ddot{q}_b}},\qquad v_c=\ddot{q}_b t_b$$

Geared joint PD tuning ($\zeta=1.0$), gravity droop, computed-torque and steady impedance: $$J_{\text{eq}}=J_m+\frac{J_L}{N_g^2},\qquad K_p=J_{\text{eq}}\omega_n^2,\qquad K_d=2\zeta\omega_n J_{\text{eq}}-B_{\text{eq}},\qquad e_{ss,\text{link}}=\frac{\tau_g}{N_g^2 K_p}$$ $$\boldsymbol{\tau}=\hat{M}(\ddot{\mathbf{q}}_d+K_v\dot{\mathbf{e}}+K_p\mathbf{e})+\hat{C}\dot{\mathbf{q}}+\hat{\mathbf{G}}\implies\ddot{\mathbf{e}}+K_v\dot{\mathbf{e}}+K_p\mathbf{e}=\mathbf{0},\qquad \mathbf{F}_{\text{contact}}=K_e(\mathbf{x}_d-\mathbf{x})$$

![[rob-07-control-architectures.webp|420]]
*Computed-torque block diagram (a) and joint step response comparing $\zeta=1.0$ with gravity compensation, $\zeta=0.5$ overshoot and PD-only droop (b). Based on Craig Ch. 9 and Spong et al. Ch. 8.*

## 3. Worked answers

### 1. Mobility, resolution and backlash

Given: 6R ($N=7,J=6$), RRPR SCARA ($N=5,J=4$); 16-bit encoder, $N_g=80$, $L=1.20\text{ m}$, backlash $1.5\text{ arcmin}$. $$M_{6\text{R}}=6(7-1)-6(5)=\boxed{6\text{ DOF}},\qquad M_{\text{SCARA}}=6(5-1)-4(5)=\boxed{4\text{ DOF}}$$ $$\Delta\theta_{\text{joint}}=\frac{2\pi\text{ rad}}{2^{16}(80)}=1.1984\times 10^{-6}\text{ rad}\implies\Delta s_{\text{res}}=(1.20\text{ m})(1.1984\times 10^{-6}\text{ rad})=\boxed{1.44\ \mu\text{m}}$$ $$\Delta\theta_{\text{bl}}=1.5\left(\frac{1}{60}\right)\left(\frac{\pi}{180}\right)=4.3633\times 10^{-4}\text{ rad}\implies\Delta s_{\text{bl}}=(1.20\text{ m})(4.3633\times 10^{-4}\text{ rad})=\boxed{0.524\text{ mm}}$$

### 2. Forward and inverse 3D homogeneous transformation

Given: ${B}$ rotated $+60^\circ$ about $z_0$, ${}^0\mathbf{p}_B=[0.40,0.25,0.30]^T\text{ m}$, ${}^B\mathbf{p}=[0.20,-0.10,0.05]^T\text{ m}$, ${}^0\mathbf{q}=[0.60,0.50,0.10]^T\text{ m}$. $${}^0 p_x=0.5000(0.20)-0.8660(-0.10)+0.40=0.5866\text{ m},\quad {}^0 p_y=0.8660(0.20)+0.5000(-0.10)+0.25=0.3732\text{ m},\quad {}^0 p_z=0.350\text{ m}$$ $${}^0\mathbf{p}=\boxed{[0.587,0.373,0.350]^T\text{ m}}$$ $${}^B\mathbf{p}_0=-{}^0 R_B^T,{}^0\mathbf{p}_B=\boxed{[-0.417,0.221,-0.300]^T\text{ m}}$$ $${}^B\mathbf{q}={}^0 R_B^T,{}^0\mathbf{q}+{}^B\mathbf{p}_0=\boxed{[0.317,-0.048,-0.200]^T\text{ m}}$$

### 3. Standard DH forward kinematics (3-DOF RRP SCARA)

Given: $a_1=0.45\text{ m}$, $a_2=0.35\text{ m}$, $d_1=0.40\text{ m}$, $\alpha_2=180^\circ$, $\theta_1=30^\circ$, $\theta_2=45^\circ$, $d_3=0.12\text{ m}$. $$x=(0.45\text{ m})\cos 30^\circ+(0.35\text{ m})\cos 75^\circ=0.3897+0.0906=0.4803\text{ m}$$ $$y=(0.45\text{ m})\sin 30^\circ+(0.35\text{ m})\sin 75^\circ=0.2250+0.3381=0.5631\text{ m}$$ $$z=0.40\text{ m}-0.12\text{ m}=0.2800\text{ m},\qquad \mathbf{a}=[0,0,-1]^T\implies\mathbf{p}_e=\boxed{(0.480,0.563,0.280)\text{ m}}$$

### 4. 2R planar inverse kinematics (both branches)

Given: $L_1=0.50\text{ m}$, $L_2=0.40\text{ m}$, target $P(0.55,0.35)\text{ m}$. $$r=\sqrt{0.55^2+0.35^2}=0.6519\text{ m}\in[0.10,0.90]\text{ m}\ (\text{reachable})$$ $$D=\frac{0.4250-0.2500-0.1600}{2(0.50)(0.40)}=0.03750,\qquad \sin\theta_2=\pm\sqrt{1-0.03750^2}=\pm 0.99930$$ $$\theta_{2,\text{down}}=\text{atan2}(+0.99930,0.03750)=+87.85^\circ,\qquad \theta_{2,\text{up}}=-87.85^\circ$$ $$\theta_{1,\text{down}}=32.471^\circ-\text{atan2}(0.3997,0.5150)=-5.35^\circ,\qquad \theta_{1,\text{up}}=32.471^\circ-(-37.817^\circ)=+70.29^\circ$$ $$\text{Elbow-down: }\boxed{(-5.35^\circ,+87.85^\circ)},\qquad \text{Elbow-up: }\boxed{(+70.29^\circ,-87.85^\circ)}$$

### 5. 2R Jacobian, velocity mapping and static torques

Given: $L_1=0.50\text{ m}$, $L_2=0.40\text{ m}$, $\theta_1=30^\circ$, $\theta_2=60^\circ$, $\dot{\mathbf{q}}=[1.5,-0.8]^T\text{ rad/s}$, $\mathbf{v}_{\text{des}}=[0.30,0]^T\text{ m/s}$, $\mathbf{F}=[50,-20]^T\text{ N}$. $$J=\begin{bmatrix}-0.6500&-0.4000\0.43301&0\end{bmatrix}\text{ m},\qquad |\det J|=(0.50)(0.40)\sin 60^\circ=\boxed{0.173\text{ m}^2}$$ $$\mathbf{v}_e=J\dot{\mathbf{q}}=\boxed{[-0.655,+0.650]^T\text{ m/s}}\ (|\mathbf{v}e|=0.922\text{ m/s}),\qquad \dot{\mathbf{q}}{\text{inv}}=J^{-1}\mathbf{v}_{\text{des}}=\boxed{[0,-0.750]^T\text{ rad/s}}$$ $$\boldsymbol{\tau}=J^T\mathbf{F}=\begin{bmatrix}(-0.6500)(50)+(0.43301)(-20)\ (-0.4000)(50)+(0)(-20)\end{bmatrix}=\boxed{[-41.2,-20.0]^T\text{ N}\cdot\text{m}}$$

### 6. Trajectory planning and 2R Euler-Lagrange torques

Given (Part A): $q_0=15^\circ\to q_f=75^\circ$ ($\Delta q=60^\circ$), $t_f=2.0\text{ s}$, LSPB $\ddot{q}_b=80^\circ/\text{s}^2$. $$a_2=\frac{3(60^\circ)}{2.0^2}=45.0^\circ/\text{s}^2,\quad a_3=-\frac{2(60^\circ)}{2.0^3}=-15.0^\circ/\text{s}^3\implies\boxed{q(t)=15+45t^2-15t^3\text{ (deg)}}$$ $$\dot{q}_{\max}=\frac{3(60^\circ)}{2(2.0\text{ s})}=\boxed{45.0^\circ/\text{s}},\qquad \ddot{q}_{\max}=\frac{6(60^\circ)}{(2.0\text{ s})^2}=\boxed{90.0^\circ/\text{s}^2}$$ $$\ddot{q}_{\min}=\frac{4(60^\circ)}{(2.0\text{ s})^2}=\boxed{60.0^\circ/\text{s}^2},\quad t_b=1.0-0.5\sqrt{\frac{4(80)-240}{80}}=\boxed{0.500\text{ s}},\quad v_c=(80)(0.500)=\boxed{40.0^\circ/\text{s}}$$

Given (Part B): $L_1=0.50\text{ m}$, $L_2=0.40\text{ m}$, $m_1=4.0\text{ kg}$, $m_2=2.5\text{ kg}$, $\theta_1=30^\circ$, $\theta_2=60^\circ$, $\dot{\theta}_1=1.0\text{ rad/s}$, $\dot{\theta}2=0.5\text{ rad/s}$, $\ddot{\theta}1=2.0\text{ rad/s}^2$, $\ddot{\theta}2=-1.0\text{ rad/s}^2$, $N_g=50$, $\eta_g=0.85$, $J_m=2.0\times 10^{-4}\text{ kg}\cdot\text{m}^2$. $$M{11}=2.525\text{ kg}\cdot\text{m}^2,\quad M{12}=0.650\text{ kg}\cdot\text{m}^2,\quad M{22}=0.400\text{ kg}\cdot\text{m}^2$$ $$C_1=-0.5413\text{ N}\cdot\text{m},\quad C_2=+0.4330\text{ N}\cdot\text{m},\quad G_1=27.611\text{ N}\cdot\text{m},\quad G_2=0\text{ N}\cdot\text{m}$$ $$\tau_1=(2.525)(2.0)+(0.650)(-1.0)-0.5413+27.611=\boxed{31.5\text{ N}\cdot\text{m}}$$ $$\tau_2=(0.650)(2.0)+(0.400)(-1.0)+0.4330=\boxed{1.33\text{ N}\cdot\text{m}}$$ $$\tau_{m1}=(2.0\times 10^{-4})(50)(2.0)+\frac{31.47\text{ N}\cdot\text{m}}{(50)(0.85)}=\boxed{0.761\text{ N}\cdot\text{m}}$$

### 7. Critically damped PD tuning, gravity droop and impedance force

Given: $J_m=3.0\times 10^{-4}\text{ kg}\cdot\text{m}^2$, $B_{\text{eq}}=0.0020\text{ N}\cdot\text{m}\cdot\text{s/rad}$, $J_L=0.45\text{ kg}\cdot\text{m}^2$, $N_g=30$, $\zeta=1.0$, $\omega_n=15\text{ rad/s}$, $\tau_g=12.0\text{ N}\cdot\text{m}$, $K_e=2000\text{ N/m}$, $\Delta x=4.0\text{ mm}$. $$J_{\text{eq}}=3.0\times 10^{-4}+\frac{0.45}{30^2}=\boxed{8.00\times 10^{-4}\text{ kg}\cdot\text{m}^2}$$ $$K_p=(8.00\times 10^{-4})(15)^2=\boxed{0.180\text{ N}\cdot\text{m/rad}},\qquad K_d=2(1.0)(15)(8.00\times 10^{-4})-0.0020=\boxed{0.0220\text{ N}\cdot\text{m}\cdot\text{s/rad}}$$ $$e_{ss,\text{link}}=\frac{12.0\text{ N}\cdot\text{m}}{(30)^2(0.180\text{ N}\cdot\text{m/rad})}=0.07407\text{ rad}=\boxed{4.24^\circ}\ (\boxed{0^\circ}\text{ with gravity compensation})$$ $$F_{\text{contact}}=(2000\text{ N/m})(0.0040\text{ m})=\boxed{8.00\text{ N}}$$

## 4. Traps

1. **Repeatability vs. accuracy:** Repeatability ($\pm 0.02\text{ to }0.10\text{ mm}$) is always tighter than accuracy ($0.2\text{ to }1.0\text{ mm}$).
2. **Angles in arc length and velocity:** Convert degrees or arcminutes to radians before computing $\Delta s=L\Delta\theta$ or $v=L\dot{\theta}$; degrees inflate answers by $57.3\times$.
3. **Sign pattern in $R_y(\theta)$:** $R_y(\theta)$ puts $+\sin\theta$ in row 1, col 3 and $-\sin\theta$ in row 3, col 1 (opposite to $R_x$ and $R_z$).
4. **Rotation multiplication order:** Fixed-frame (extrinsic) rotations pre-multiply; current-frame (intrinsic) rotations post-multiply.
5. **Inverting $T$ with $-\mathbf{p}$:** The translation column of $T^{-1}$ is $-R^T\mathbf{p}$, never $-\mathbf{p}$.
6. **Mixing Standard and Modified DH:** Standard DH (Spong/Niku) and Modified DH (Craig) use different frame origins and transform orders; never plug a Craig table into a Standard DH matrix.
7. **Relative vs. global $\theta_2$:** In DH notation, $\theta_2$ is relative to link 1's extension, so link 2's absolute angle is $\theta_1+\theta_2$.
8. **Using $\arccos(D)$ in IK:** $\arccos$ returns $[0,\pi]$ and drops the elbow-up branch ($\theta_2<0$); use $\text{atan2}(\pm\sqrt{1-D^2},D)$.
9. **Using $J^{-1}\mathbf{F}$ for static torques:** Velocities map with $J$ and $J^{-1}$; static forces map with the transpose $\boldsymbol{\tau}=J^T\mathbf{F}$.
10. **Assuming $\det J$ depends on $\theta_1$:** For a 2R arm, $\det J=L_1 L_2\sin\theta_2$ depends only on elbow angle $\theta_2$.
11. **Infeasible LSPB acceleration:** Choosing $\ddot{q}_b<4|\Delta q|/t_f^2$ makes the blend radical negative, so the move cannot finish in $t_f$.
12. **Underdamped joint tuning near fixtures:** Setting $\zeta<1$ causes overshoot ($16.3\%$ at $\zeta=0.5$) and fixture collision; tune robot joints to $\zeta=1.0$.
