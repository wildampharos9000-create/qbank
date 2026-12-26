---
type: drill-set
generated: drill_to_md
drill: mech-robotics-kinematics-dynamics-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Robotics kinematics, dynamics & control"
companion: "[[Robotics kinematics, dynamics & control - Reviewer]]"
tags:
  - drill
---
# Robotics kinematics, dynamics & control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Robotics kinematics, dynamics & control - Reviewer]].

## Formulas from memory

> [!question]- ROBF1. Spatial Gruebler-Kutzbach mobility formula for a mechanism with $N$ links (including base) and $J$ joints of freedom $f_i$
> $$M = 6(N - 1) - \sum_{i=1}^{J}(6 - f_i)$$ For an open serial chain of $n$ 1-DOF joints ($N = n + 1$, $f_i = 1$), this simplifies to $M = n$.

> [!question]- ROBF2. Linear tip control resolution $\Delta s$ for a revolute joint with a motor encoder ($N_{\text{cpr}}$ counts/rev), gear ratio $N_g$, and arm reach $L$
> $$\Delta s = L\,\Delta\theta_{\text{joint}} = L\,\frac{2\pi}{N_{\text{cpr}} N_g}$$ with $L$ in m and $\Delta s$ in m (for a $b$-bit absolute encoder, $N_{\text{cpr}} = 2^b$).

> [!question]- ROBF3. Closed-form inverse of a $4 \times 4$ homogeneous transformation matrix $T = \begin{bmatrix} R & \mathbf{p} \\ \mathbf{0}^T & 1 \end{bmatrix}$
> $$T^{-1} = \begin{bmatrix} R^T & -R^T\mathbf{p} \\ \mathbf{0}^T & 1 \end{bmatrix}$$ Because $R \in SO(3)$ is orthogonal ($R^{-1} = R^T$), no Gaussian elimination is required.

> [!question]- ROBF4. Standard Denavit-Hartenberg (DH) single-link transformation matrix product ${}^{i-1}A_i$ in terms of $(a_i, \alpha_i, d_i, \theta_i)$
> $${}^{i-1}A_i = \text{Rot}_{z,\theta_i}\,\text{Trans}_{z,d_i}\,\text{Trans}_{x,a_i}\,\text{Rot}_{x,\alpha_i}$$ Column 4 is always $[a_i\cos\theta_i,\ a_i\sin\theta_i,\ d_i,\ 1]^T$.

> [!question]- ROBF5. 2R planar manipulator forward kinematics for tip position $(x, y)$ and end-effector angle $\phi$
> $$x = L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2), \qquad y = L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2), \qquad \phi = \theta_1 + \theta_2$$ with $L_1, L_2$ in m and $\theta_2$ measured relative to link 1.

> [!question]- ROBF6. 2R planar inverse kinematics equations for $\cos\theta_2 = D$, $\theta_2$, and $\theta_1$
> $$D = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2 L_1 L_2}, \quad \theta_2 = \text{atan2}\!\left(\pm\sqrt{1 - D^2},\ D\right), \quad \theta_1 = \text{atan2}(y, x) - \text{atan2}(L_2\sin\theta_2,\ L_1 + L_2\cos\theta_2)$$ Requires $|D| \le 1$; $+$ gives elbow-down and $-$ gives elbow-up.

> [!question]- ROBF7. Pieper's spherical-wrist decoupling equations for wrist center $\mathbf{p}_w$ and wrist orientation ${}^3 R_6$
> $$\mathbf{p}_w = \mathbf{p}_e - d_6\mathbf{a}_e, \qquad {}^3 R_6 = ({}^0 R_3)^T\,{}^0 R_6$$ where $\mathbf{a}_e$ is column 3 of ${}^0 R_6$ and $d_6$ is the flange-to-tip distance (m).

> [!question]- ROBF8. 2R planar manipulator Jacobian matrix $J(\mathbf{q})$, its determinant $\det J$, and Yoshikawa manipulability $w(\mathbf{q})$
> $$J(\mathbf{q}) = \begin{bmatrix} -L_1 s_1 - L_2 s_{12} & -L_2 s_{12} \\ L_1 c_1 + L_2 c_{12} & L_2 c_{12} \end{bmatrix}, \qquad \det J = L_1 L_2 \sin\theta_2, \qquad w(\mathbf{q}) = \sqrt{\det(J J^T)} = |\det J|$$

> [!question]- ROBF9. Dual differential kinematics velocity relation and static force-torque relation via the Jacobian $J(\mathbf{q})$
> $$\boldsymbol{\xi} = \begin{bmatrix} \mathbf{v}_e \\ \boldsymbol{\omega}_e \end{bmatrix} = J(\mathbf{q})\dot{\mathbf{q}}, \qquad \boldsymbol{\tau} = J^T(\mathbf{q})\mathbf{F}$$ with $\dot{\mathbf{q}}$ in rad/s (or m/s), $\mathbf{F}$ in N (and $\text{N}\cdot\text{m}$), and $\boldsymbol{\tau}$ in $\text{N}\cdot\text{m}$ (or N).

> [!question]- ROBF10. Canonical Euler-Lagrange manipulator dynamic equation (with external tip wrench $\mathbf{F}_{\text{ext}}$) and geared motor torque $\tau_{m,i}$
> $$M(\mathbf{q})\ddot{\mathbf{q}} + C(\mathbf{q},\dot{\mathbf{q}})\dot{\mathbf{q}} + \mathbf{G}(\mathbf{q}) = \boldsymbol{\tau} - J^T(\mathbf{q})\mathbf{F}_{\text{ext}}, \qquad \tau_{m,i} = J_{m,i} N_{g,i}\ddot{q}_i + \frac{\tau_i}{N_{g,i}\eta_{g,i}}$$

> [!question]- ROBF11. Rest-to-rest cubic polynomial peak velocity/acceleration and trapezoidal LSPB minimum acceleration and blend time $t_b$
> Cubic: $$\dot{q}_{\max} = \frac{3|\Delta q|}{2 t_f}, \qquad \ddot{q}_{\max} = \frac{6|\Delta q|}{t_f^2}$$ LSPB: $$\ddot{q}_{\min} = \frac{4|\Delta q|}{t_f^2}, \qquad t_b = \frac{t_f}{2} - \frac{1}{2}\sqrt{\frac{t_f^2\ddot{q}_b - 4|\Delta q|}{\ddot{q}_b}}, \qquad v_c = \ddot{q}_b t_b$$

> [!question]- ROBF12. Geared joint PD tuning gains $(K_p, K_d)$, steady-state link gravity droop $e_{ss,\text{link}}$, and computed-torque control law
> $$J_{\text{eq}} = J_m + \frac{J_L}{N_g^2}, \quad K_p = J_{\text{eq}}\omega_n^2, \quad K_d = 2\zeta\omega_n J_{\text{eq}} - B_{\text{eq}}, \quad e_{ss,\text{link}} = \frac{\tau_g}{N_g^2 K_p}$$ Computed-torque: $$\boldsymbol{\tau} = \hat{M}(\ddot{\mathbf{q}}_d + K_v\dot{\mathbf{e}} + K_p\mathbf{e}) + \hat{C}\dot{\mathbf{q}} + \hat{\mathbf{G}}$$


## Problems with fresh numbers

### ROBP1

The base revolute joint of an articulated robot arm carries a 18-bit absolute optical encoder on the motor shaft and drives the shoulder through an $N_g = 80:1$ gearhead. The full horizontal reach of the arm is $L = 1.20\text{ m}$, and the gearhead has an output backlash of $0.5\text{ arcmin}$.

> [!question]- Part 1. Calculate the linear tip control resolution $\Delta s_{\text{res}}$ in $\mu\text{m}$ at full reach.
> **Hint**
>
> $N_{\text{cpr}} = 2^b$, $\Delta\theta_{\text{joint}} = 2\pi/(N_{\text{cpr}} N_g)$, and $\Delta s_{\text{res}} = L\,\Delta\theta_{\text{joint}}$.
>
> **Work**
>
> $N_{\text{cpr}} = 2^{18} = 262,144$, $\Delta\theta_{\text{joint}} = 2\pi / (262,144 \times 80)$, $\Delta s_{\text{res}} = (1.20)\,\Delta\theta_{\text{joint}} \times 10^6 = 0.36\,\mu\text{m}$.
>
> **Answer:** $ds_res = 0.3595$ um

> [!question]- Part 2. Calculate the worst-case linear tip positioning error $\Delta s_{\text{bl}}$ in mm caused by the gearbox backlash at full reach.
> **Hint**
>
> Convert arcminutes to radians via $\Delta\theta_{\text{bl}} = (\text{arcmin}/60)(\pi/180)$, then multiply by $L$.
>
> **Work**
>
> $\Delta\theta_{\text{bl}} = (0.5/60)(\pi/180)\text{ rad}$, $\Delta s_{\text{bl}} = (1.20)\,\Delta\theta_{\text{bl}} \times 1000 = 0.175\text{ mm}$.
>
> **Answer:** $ds_bl = 0.1745$ mm

### ROBP2

A robot tool frame $\{B\}$ is rotated by $+120^\circ$ about the base $z_0$-axis, and its origin sits at ${}^0\mathbf{p}_B = [0.25,\ 0.20,\ 0.20]^T\text{ m}$ in base frame $\{0\}$. A tool-mounted vision sensor detects a bolt hole at ${}^B\mathbf{p} = [0.30,\ 0.05,\ 0.05]^T\text{ m}$ in frame $\{B\}$, and a base fixture pin sits at ${}^0\mathbf{q} = [0.65,\ 0.35,\ 0.10]^T\text{ m}$ in frame $\{0\}$.

> [!question]- Part 1. Find the base-frame $x$ and $y$ coordinates (${}^0 p_x, {}^0 p_y$) of the bolt hole in m.
> **Hint**
>
> Use ${}^0\mathbf{p} = R_z(\psi)\,{}^B\mathbf{p} + {}^0\mathbf{p}_B$.
>
> **Work**
>
> ${}^0 p_x = \cos(120^\circ)(0.30) - \sin(120^\circ)(0.05) + 0.25 = 0.057\text{ m}$; ${}^0 p_y = \sin(120^\circ)(0.30) + \cos(120^\circ)(0.05) + 0.20 = 0.435\text{ m}$.
>
> **Answer:** $p_x (base) = 0.05670$ m; $p_y (base) = 0.4348$ m

> [!question]- Part 2. Using the inverse transform ${}^B T_0$, find the tool-frame $x$ and $y$ coordinates (${}^B q_x, {}^B q_y$) of the fixture pin in m.
> **Hint**
>
> Use ${}^B\mathbf{q} = R_z^T(\psi)({}^0\mathbf{q} - {}^0\mathbf{p}_B)$.
>
> **Work**
>
> ${}^B\mathbf{p}_0 = -R^T {}^0\mathbf{p}_B = [-0.0482,\ 0.3165]^T\text{ m}$; ${}^B q_x = -0.5000(0.65) + 0.8660(0.35) + (-0.0482) = -0.070\text{ m}$; ${}^B q_y = -0.8660(0.65) + -0.5000(0.35) + (0.3165) = -0.421\text{ m}$.
>
> **Answer:** $q_x (tool) = -0.07010$ m; $q_y (tool) = -0.4214$ m

### ROBP3

A 3-DOF RRP SCARA robot (Standard DH convention) has base column height $d_1 = 0.45\text{ m}$ along $+z_0$, horizontal link lengths $a_1 = 0.55\text{ m}$ and $a_2 = 0.35\text{ m}$ (with link twist $\alpha_2 = 180^\circ$ so $z_2$ points downward), and a downward-extending prismatic quill $d_3 = 0.15\text{ m}$. The revolute joint angles are $\theta_1 = 75^\circ$ and $\theta_2 = 50^\circ$.

> [!question]- Part 1. Compute the end-effector horizontal coordinates $x$ and $y$ in m.
> **Hint**
>
> Remember $\theta_2$ is relative to link 1, so $x = a_1\cos\theta_1 + a_2\cos(\theta_1 + \theta_2)$ and $y = a_1\sin\theta_1 + a_2\sin(\theta_1 + \theta_2)$.
>
> **Work**
>
> $\theta_1 + \theta_2 = 125^\circ$; $x = (0.55)\cos(75^\circ) + (0.35)\cos(125^\circ) = -0.058\text{ m}$; $y = (0.55)\sin(75^\circ) + (0.35)\sin(125^\circ) = 0.818\text{ m}$.
>
> **Answer:** $x = -0.05840$ m; $y = 0.8180$ m

> [!question]- Part 2. Compute the end-effector vertical height $z$ in m.
> **Hint**
>
> Because $\alpha_2 = 180^\circ$ points $z_2$ downward, extending $d_3 > 0$ lowers the quill: $z = d_1 - d_3$.
>
> **Work**
>
> $z = d_1 - d_3 = 0.45 - 0.15 = 0.300\text{ m}$.
>
> **Answer:** $z = 0.3000$ m

### ROBP4

A 2R planar robot arm has link lengths $L_1 = 0.45\text{ m}$ and $L_2 = 0.30\text{ m}$, and must reach the first-quadrant target $P(x, y) = (0.40,\ 0.35)\text{ m}$.

> [!question]- Part 1. Solve for the elbow-down branch ($\theta_2 > 0$) joint angles $\theta_{2,\text{down}}$ and $\theta_{1,\text{down}}$ in degrees.
> **Hint**
>
> Compute $D = (x^2 + y^2 - L_1^2 - L_2^2)/(2 L_1 L_2)$, then $\theta_{2,\text{down}} = \text{atan2}(+\sqrt{1-D^2}, D)$ and $\theta_1 = \text{atan2}(y,x) - \text{atan2}(L_2\sin\theta_2, L_1 + L_2\cos\theta_2)$.
>
> **Work**
>
> $D = -0.0370$, $\theta_{2,\text{down}} = 92.12^\circ$; $\text{atan2}(y, x) = 41.19^\circ$, $k_1 = 0.4389$, $k_2 = 0.2998$, so $\theta_{1,\text{down}} = 41.19^\circ - 34.34^\circ = 6.85^\circ$.
>
> **Answer:** $theta_2 (down) = 92.12$ deg; $theta_1 (down) = 6.850$ deg

> [!question]- Part 2. Solve for the elbow-up branch ($\theta_2 = -\theta_{2,\text{down}}$) shoulder angle $\theta_{1,\text{up}}$ in degrees.
> **Hint**
>
> For $\theta_2 < 0$, $\sin\theta_2$ flips sign, so $\theta_{1,\text{up}} = \text{atan2}(y,x) + \text{atan2}(L_2|\sin\theta_2|, L_1 + L_2\cos\theta_2)$.
>
> **Work**
>
> $\theta_{1,\text{up}} = 41.19^\circ + 34.34^\circ = 75.52^\circ$.
>
> **Answer:** $theta_1 (up) = 75.52$ deg

### ROBP5

A 2R planar manipulator with $L_1 = 0.45\text{ m}$ and $L_2 = 0.50\text{ m}$ is positioned at $\theta_1 = 20^\circ$ and $\theta_2 = 80^\circ$.

> [!question]- Part 1. Compute the Yoshikawa manipulability $|\det J|$ in $\text{m}^2$.
> **Hint**
>
> For a 2R planar arm, $\det J = L_1 L_2 \sin\theta_2$.
>
> **Work**
>
> $|\det J| = (0.45)(0.50)\sin(80^\circ) = 0.222\text{ m}^2$.
>
> **Answer:** $|det J| = 0.2216$ m^2

> [!question]- Part 2. Find the end-effector linear velocity components $v_x$ and $v_y$ in m/s when $\dot{\theta}_1 = 1.2\text{ rad/s}$ and $\dot{\theta}_2 = -0.8\text{ rad/s}$.
> **Hint**
>
> Evaluate $\mathbf{v}_e = J\dot{\mathbf{q}}$ with $J_{11} = -L_1 s_1 - L_2 s_{12}$, $J_{12} = -L_2 s_{12}$, $J_{21} = L_1 c_1 + L_2 c_{12}$, $J_{22} = L_2 c_{12}$.
>
> **Work**
>
> $J_{11} = -0.6463$, $J_{12} = -0.4924$, $J_{21} = 0.3360$, $J_{22} = -0.0868$; $v_x = (-0.6463)(1.2) + (-0.4924)(-0.8) = -0.382\text{ m/s}$; $v_y = (0.3360)(1.2) + (-0.0868)(-0.8) = 0.473\text{ m/s}$.
>
> **Answer:** $v_x = -0.3817$ m/s; $v_y = 0.4727$ m/s

> [!question]- Part 3. Find the static joint torques $\tau_1$ and $\tau_2$ in $\text{N}\cdot\text{m}$ required for the tip to exert a steady force $\mathbf{F} = [65,\ 20]^T\text{ N}$ (neglecting link weight).
> **Hint**
>
> Use static force-torque duality $\boldsymbol{\tau} = J^T\mathbf{F}$ (transpose, never inverse).
>
> **Work**
>
> $\tau_1 = J_{11} F_x + J_{21} F_y = (-0.6463)(65) + (0.3360)(20) = -35.29\text{ N}\cdot\text{m}$; $\tau_2 = J_{12} F_x + J_{22} F_y = (-0.4924)(65) + (-0.0868)(20) = -33.74\text{ N}\cdot\text{m}$.
>
> **Answer:** $tau_1 = -35.29$ N*m; $tau_2 = -33.74$ N*m

### ROBP6

A robot joint moves from rest at $q_0 = 10^\circ$ to rest at $q_f = 65^\circ$ in duration $t_f = 2.0\text{ s}$.

> [!question]- Part 1. For a rest-to-rest cubic polynomial trajectory, find the peak velocity $\dot{q}_{\max}$ (deg/s) and peak acceleration $\ddot{q}_{\max}$ ($\text{deg/s}^2$).
> **Hint**
>
> With $\Delta q = q_f - q_0$, $\dot{q}_{\max} = 3|\Delta q|/(2 t_f)$ and $\ddot{q}_{\max} = 6|\Delta q|/t_f^2$.
>
> **Work**
>
> $\Delta q = 55^\circ$; $\dot{q}_{\max} = 1.5(55)/(2.0) = 41.2\text{ deg/s}$; $\ddot{q}_{\max} = 6(55)/(2.0)^2 = 82.5\text{ deg/s}^2$.
>
> **Answer:** $qdot_max = 41.25$ deg/s; $qddot_max = 82.50$ deg/s^2

> [!question]- Part 2. For a symmetric trapezoidal (LSPB) profile over the same move, compute the minimum feasible blend acceleration $\ddot{q}_{\min}$ in $\text{deg/s}^2$.
> **Hint**
>
> A symmetric trapezoidal profile exists if and only if $\ddot{q}_b \ge \ddot{q}_{\min} = 4|\Delta q|/t_f^2$.
>
> **Work**
>
> $\ddot{q}_{\min} = 4(55)/(2.0)^2 = 55.0\text{ deg/s}^2$.
>
> **Answer:** $qddot_min = 55.00$ deg/s^2

> [!question]- Part 3. If a blend acceleration of $\ddot{q}_b = 150\text{ deg/s}^2$ is selected, find the blend time $t_b$ (s) and cruise velocity $v_c$ (deg/s).
> **Hint**
>
> $t_b = \frac{t_f}{2} - \frac{1}{2}\sqrt{(t_f^2\ddot{q}_b - 4|\Delta q|)/\ddot{q}_b}$ and $v_c = \ddot{q}_b t_b$.
>
> **Work**
>
> $t_b = 2.0/2 - 0.5\sqrt{((2.0)^2(150) - 4(55))/150} = 0.204\text{ s}$; $v_c = (150)(0.204) = 30.6\text{ deg/s}$.
>
> **Answer:** $t_b = 0.2042$ s; $v_c = 30.63$ deg/s

### ROBP7

A geared robot joint has motor rotor inertia $J_m = 4.0 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, reflected viscous damping $B_{\text{eq}} = 3.0 \times 10^{-3}\text{ N}\cdot\text{m}\cdot\text{s/rad}$, link inertia $J_L = 0.65\text{ kg}\cdot\text{m}^2$, and a lossless gearhead of ratio $N_g = 40:1$.

> [!question]- Part 1. Compute the motor-side PD gains $K_p$ ($\text{N}\cdot\text{m/rad}$) and $K_d$ ($\text{N}\cdot\text{m}\cdot\text{s/rad}$) for a critically damped response ($\zeta = 1.0$) with $\omega_n = 10\text{ rad/s}$.
> **Hint**
>
> First find $J_{\text{eq}} = J_m + J_L/N_g^2$, then $K_p = J_{\text{eq}}\omega_n^2$ and $K_d = 2\zeta\omega_n J_{\text{eq}} - B_{\text{eq}}$.
>
> **Work**
>
> $J_{\text{eq}} = 0.000400 + 0.65/40^2 = 0.000806\text{ kg}\cdot\text{m}^2$; $K_p = (0.000806)(10)^2 = 0.081\text{ N}\cdot\text{m/rad}$; $K_d = 2(1.0)(10)(0.000806) - 0.0030 = 0.0131\text{ N}\cdot\text{m}\cdot\text{s/rad}$.
>
> **Answer:** $K_p = 0.08063$ N*m/rad; $K_d = 0.01313$ N*m*s/rad

> [!question]- Part 2. If the arm holds a horizontal posture with link gravity torque $\tau_g = 6.0\text{ N}\cdot\text{m}$ without gravity compensation, calculate the steady-state link droop $e_{ss,\text{link}}$ in degrees.
> **Hint**
>
> $e_{ss,\text{link}} = \tau_g / (N_g^2 K_p)$ in radians; multiply by $180/\pi$ to get degrees.
>
> **Work**
>
> $e_{ss,\text{link}} = [6.0 / (40^2 \times 0.081)] \times (180/\pi) = 2.66^\circ$.
>
> **Answer:** $e_ss (link) = 2.665$ deg

> [!question]- Part 3. During a finishing pass under Cartesian impedance control with virtual normal stiffness $K_e = 1500\text{ N/m}$, the virtual reference penetrates a rigid surface by $\Delta x = 4.5\text{ mm}$. Find the steady contact force $F_{\text{contact}}$ in N.
> **Hint**
>
> In steady contact ($\dot{x} = \ddot{x} = 0$), $F_{\text{contact}} = K_e\,\Delta x$ (convert $\Delta x$ to meters).
>
> **Work**
>
> $F_{\text{contact}} = (1500\text{ N/m})(4.5 \times 10^{-3}\text{ m}) = 6.75\text{ N}$.
>
> **Answer:** $F_contact = 6.750$ N


## Terms

> [!question]- ROBT1. Open kinematic chain versus closed kinematic chain (in robotics)
> An open kinematic chain connects rigid links end-to-end from a fixed base to a free end effector with an independent actuator per joint (serial robot), whereas a closed kinematic chain forms loops (four-bar linkage, Delta, or Stewart platform).

> [!question]- ROBT2. Reachable workspace versus dexterous workspace
> The reachable workspace is the set of all 3D points the end-effector reference point can touch in at least one orientation; the dexterous workspace is the subset of points it can reach from all possible orientations.

> [!question]- ROBT3. Accuracy versus repeatability versus control resolution
> Control resolution is the smallest incremental move the sensors and drives can command; repeatability is the scatter radius when returning to a previously taught point; accuracy is the error between a newly commanded coordinate and the actual physical point reached.

> [!question]- ROBT4. Special Orthogonal Group $SO(3)$
> The set of all valid $3 \times 3$ 3D rotation matrices satisfying $R^T R = R R^T = I_3$ (so $R^{-1} = R^T$) and $\det(R) = +1$, preserving vector lengths and right-handedness.

> [!question]- ROBT5. Gimbal lock (representation singularity)
> The loss of one orientation degree of freedom in any three-angle parameterization (such as ZYX Roll-Pitch-Yaw at pitch $\beta = \pm 90^\circ$) when two rotation axes align; avoided internally using unit quaternions.

> [!question]- ROBT6. Denavit-Hartenberg (DH) link parameters ($a_i, \alpha_i, d_i, \theta_i$)
> Four minimal geometric parameters per link: link length $a_i$ (distance from $z_{i-1}$ to $z_i$ along $x_i$), link twist $\alpha_i$ (angle from $z_{i-1}$ to $z_i$ about $x_i$), link offset $d_i$ (distance along $z_{i-1}$, variable for P joints), and joint angle $\theta_i$ (angle about $z_{i-1}$, variable for R joints).

> [!question]- ROBT7. Pieper's theorem (spherical-wrist kinematic decoupling)
> Any 6-DOF serial manipulator whose last three consecutive joint axes intersect at a single wrist center point $\mathbf{p}_w$ has a closed-form inverse kinematics solution decoupled into 3-DOF inverse position and 3-DOF inverse orientation.

> [!question]- ROBT8. Kinematic singularity (boundary versus internal)
> A joint configuration where the manipulator Jacobian $J(\mathbf{q})$ loses rank ($\det J = 0$ for square $J$), causing infinite joint speeds for finite Cartesian velocities; boundary singularities occur at full extension/folding ($\theta_2 = 0^\circ, 180^\circ$) and internal singularities occur inside the workspace (such as wrist lock at $\theta_5 = 0^\circ$).

> [!question]- ROBT9. Path versus trajectory (and joint-space versus Cartesian-space)
> A path is a pure geometric locus of points, while a trajectory adds a time law $\mathbf{q}(t)$ with velocity and acceleration. Joint-space trajectories interpolate joint angles (fast, singularity-immune), while Cartesian-space trajectories interpolate straight lines or arcs in $(x, y, z)$.

> [!question]- ROBT10. Hybrid position/force control versus impedance control
> Hybrid control splits Cartesian axes into orthogonal position-controlled and force-controlled subspaces via a selection matrix $S$; impedance control makes the robot tip behave like a programmable mass-spring-damper ($M_e, B_e, K_e$) against the environment.


## Theory check

> [!question]- ROBC1. Why is an industrial robot almost always much more repeatable than accurate?
> Optical encoders and zero-backlash harmonic drives return reliably to the exact same motor counts (tight repeatability, $\pm 0.02$ to $0.10\text{ mm}$), whereas unmodeled link deflection, machining tolerances, and thermal drift shift the actual tip away from ideal CAD coordinates (looser accuracy, $0.2$ to $1.0\text{ mm}$).

> [!question]- ROBC2. When multiplying sequential 3D rotation matrices, when do you post-multiply versus pre-multiply?
> Post-multiply (on the right) when each successive rotation is taken about an axis of the current (moving) frame (intrinsic, e.g., Z-Y-Z Euler angles); pre-multiply (on the left) when each rotation is about an axis of the fixed (base) frame (extrinsic, e.g., X-Y-Z fixed Roll-Pitch-Yaw).

> [!question]- ROBC3. Why is the translation column of $T^{-1} = ({}^0 T_B)^{-1}$ equal to $-R^T\mathbf{p}$ instead of $-\mathbf{p}$?
> Because $\mathbf{p}$ is expressed in frame $\{0\}$: negating $\mathbf{p}$ reverses the vector from $O_B$ to $O_0$, and pre-multiplying by $R^T = {}^B R_0$ rotates that vector into frame $\{B\}$'s coordinate axes.

> [!question]- ROBC4. Why must inverse kinematics use $\text{atan2}(y, x)$ instead of $\arccos(D)$ or $\arctan(y/x)$?
> $\arccos(D)$ only returns $[0, \pi]$ (dropping the elbow-up branch $\theta_2 < 0$) and loses accuracy near $0$ or $\pi$, while $\arctan(y/x)$ fails at $x = 0$ and cannot distinguish opposite quadrants. $\text{atan2}$ handles all four quadrants cleanly.

> [!question]- ROBC5. For a 2R planar manipulator, why is $\det J = L_1 L_2\sin\theta_2$ independent of the base angle $\theta_1$, and what happens physically at $\theta_2 = 0^\circ$?
> Rotating $\theta_1$ rigidly turns the entire arm without changing its relative posture or manipulability. At $\theta_2 = 0^\circ$ (fully stretched), the tip loses radial velocity mobility, commanding radial speed demands infinite joint velocity, and the arm supports radial force like a rigid column with zero torque.

> [!question]- ROBC6. How does a high gear ratio ($N_g = 50$ to $160$) simplify the dynamics and control of an industrial robot joint?
> Reflected link inertia and inertial coupling divide by $N_g^2$ at the motor shaft ($J_{\text{ref}} = M_{ii}/N_g^2$), and nonlinear Coriolis/gravity torques divide by $N_g$, so constant rotor inertia $J_m$ dominates and independent single-axis PD control works well.

> [!question]- ROBC7. Why are industrial robot joints normally tuned for critical damping ($\zeta = 1.0$) rather than $\zeta = 0.5$ to $0.7$, and how does PD + gravity compensation remove steady-state droop?
> An underdamped arm ($\zeta < 1$) overshoots its target and can crash into rigid fixtures or workpieces; $\zeta = 1.0$ gives the fastest settling with zero overshoot. Adding the feedforward gravity vector $\mathbf{G}(\mathbf{q})$ cancels the constant gravity disturbance directly without needing an integrator.

> [!question]- ROBC8. What does computed-torque control achieve compared to independent joint PD control, and why does pure position control fail during rigid contact assembly?
> Computed-torque control uses an internal dynamic model $(\hat{M}, \hat{C}, \hat{\mathbf{G}})$ to cancel nonlinear coupling and reduce every joint to $\ddot{\mathbf{e}} + K_v\dot{\mathbf{e}} + K_p\mathbf{e} = \mathbf{0}$ everywhere in the workspace. Pure position control fails in rigid contact ($K_{\text{env}} \sim 10^6\text{ N/m}$) because sub-millimeter errors create huge jamming forces, requiring hybrid or impedance control.
