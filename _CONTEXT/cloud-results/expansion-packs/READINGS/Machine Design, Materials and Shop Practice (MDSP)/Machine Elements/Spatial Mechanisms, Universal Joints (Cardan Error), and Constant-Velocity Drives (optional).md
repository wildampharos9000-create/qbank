---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
subtopic:
  - "Intermittent & special mechanisms"
  - "Kinematic fundamentals"
  - "Linkages"
board-subject: MD
semester: 3rd Year - 2nd Semester
status: unread
needs:
  - "[[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms]]"
---

# Spatial Mechanisms, Universal Joints (Cardan Error), and Constant-Velocity Drives (optional)

> [!abstract] Overview
> Planar linkages keep every particle moving in parallel planes, which leaves each rigid body with three degrees of freedom. Lifting a mechanism into three dimensions restores all six spatial degrees of freedom and introduces skewed joint axes and overconstrained linkages such as the spherical four-bar and Bennett 4R chains. A single Hooke's (Cardan) universal joint is a spatial four-revolute linkage that transmits torque between intersecting shafts at an angle $\beta$, but its driven shaft speeds up and slows down twice per revolution. That speed fluctuation creates Cardan phase error, torque oscillation, and bearing rocking moments. Pairing two Cardan joints in proper phase or constraining driving balls to the angle-bisecting homokinetic plane eliminates this fluctuation in constant-velocity (CV) drives. This pack develops spatial mobility, Denavit-Hartenberg transformations, three-dimensional Cardan kinematics and dynamics, non-coplanar driveline phasing, homokinetic CV joint geometry, and driveline critical-speed selection.

**Sources.** Spatial mobility, overconstrained linkages, and Denavit-Hartenberg transformations follow Norton (*Design of Machinery*, 5th ed., Ch. 2 and Ch. 11), Uicker, Pennock, and Shigley (*Theory of Machines and Mechanisms*, 4th ed., Ch. 1 and Ch. 10), Craig (*Introduction to Robotics: Mechanics and Control*, 4th ed., Ch. 3), and Hunt (*Kinematic Geometry of Mechanisms*, Ch. 1 and Ch. 12). Universal joint kinematics, double-Cardan phasing, and driveline dynamics follow Duditza (*Kardangelenkgetriebe und ihre Anwendungen*), Seherr-Thoss, Schmelz, and Aucktor (*Universal Joints and Driveshafts: Analysis, Design, Applications*, 2nd ed., Ch. 2 to 4), and SAE J901 (*Universal Joints and Driveshafts Nomenclature and Terminology*). Constant-velocity joint geometry and homokinetic plane proofs follow Duditza, Schmelz, and Hunt. Notation for shaft angle $\beta$, link count $N$, and joint counts $J_i$ extends [[Mechanisms, Linkages and Mobility]], and automotive driveline torque analysis builds on [[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms]].

**How to read this pack.** Sections 1 and 2 establish three-dimensional mobility and homogeneous coordinate transformations. Sections 3 and 4 derive single and double Hooke's joint kinematics, Cardan error, and bearing rocking couples directly from three-dimensional unit vectors. Section 5 proves the homokinetic plane theorem and compares fixed and plunging constant-velocity architectures. Section 6 connects joint excitation to tubular driveshaft critical speed and joint selection, followed by Section 7 self-checks and the Board-Exam Solving Guide.

**Assumed background.** Planar Grübler-Kutzbach mobility, lower versus higher pairs, and introductory Hooke's joint formulas from [[Mechanisms, Linkages and Mobility]] (Sections 2, 4, and 11), plus bevel differential speed and torque relations from [[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms]] (Section 4).

**Notation.**
- $N$: total number of links in a mechanism (stationary frame included).
- $J_i$: number of kinematic pairs having $i$ degrees of freedom ($i = 1, 2, 3, 4, 5$).
- $M$: mobility (degrees of freedom) of the mechanism; $M_{\text{eff}}$ is active mobility after subtracting idle freedoms.
- $a_i, \alpha_i, d_i, \theta_i$: Denavit-Hartenberg link length, link twist, link offset, and joint angle.
- $\beta$: shaft intersection angle of a universal or CV joint ($\beta = 0$ when shafts are collinear).
- $\theta_1, \theta_2$: input and output shaft rotation angles; $\theta_1 = 0$ when the driving yoke pin lies in the plane of the two shafts.
- $\Delta\theta = \theta_2 - \theta_1$: Cardan angular phase error.
- $\omega_1, \omega_2, \alpha_2$: input angular velocity, output angular velocity, and output angular acceleration.
- $T_1, T_2, M_{b1}, M_{b2}$: shaft torques and secondary bearing rocking moments ($\text{N}\cdot\text{m}$).
- $R$: ball-center pitch radius of a Rzeppa CV joint; $s_{\text{pp}}$ is peak-to-peak ball axial travel.
- $n_{\text{cr}}$: first lateral bending critical speed of a driveshaft (rpm).

> [!tip] Quick fact
> In three-dimensional space, an unconstrained rigid body has $6$ degrees of freedom ($3$ translations along $x, y, z$ and $3$ rotations about $x, y, z$). Every spatial kinematic pair removes $c_i = 6 - f_i$ constraints, where $f_i$ is the joint's permitted relative degrees of freedom.

## 1. Spatial mechanisms: 3D mobility, lower pairs, and overconstrained linkages

A planar four-bar linkage sits on flat plates with parallel hinge pins, so every link moves parallel to a single sheet of paper. When an automotive suspension wishbone pivots about skewed chassis bushings while steering a wheel hub, or when six telescoping hydraulic cylinders tilt a flight-simulator cabin in pitch, roll, and yaw, the links sweep through three-dimensional space and cannot be analyzed in a single plane. Spatial mechanisms use spherical ball sockets, cylindrical sleeves, and skewed revolute hinges to guide motion across all six degrees of freedom.

Planar mobility counts $3(N - 1)$ freedoms because planar constraints automatically lock out-of-plane translation and two out-of-plane rotations for every body. In three dimensions, each moving link brings $6$ degrees of freedom relative to the ground link. Any joint allowing $f_i$ relative motions ($1 \le f_i \le 5$) imposes $c_i = 6 - f_i$ independent constraint equations.

| Joint type (symbol) | Relative motions permitted | Joint DOF $f_i$ | Constraints $c_i = 6 - f_i$ | Physical example |
| :--- | :--- | :---: | :---: | :--- |
| Revolute (R) | 1 rotation | 1 | 5 | Hinge pin, clevis |
| Prismatic (P) | 1 translation | 1 | 5 | Dovetail slide, square spline |
| Helical / Screw (H) | 1 coupled rotation + translation | 1 | 5 | Lead screw and nut |
| Cylindrical (C) | 1 rotation + 1 independent translation | 2 | 4 | Unkeyed shaft in sleeve bearing |
| Universal / Hooke (T) | 2 intersecting rotations | 2 | 4 | Cardan cross-spider |
| Spherical / Ball (S) | 3 rotations | 3 | 3 | Tie-rod ball joint |
| Planar (E) | 2 translations + 1 normal rotation | 3 | 3 | Flat plate sliding on table |
| Cylinder-on-plane | 2 translations + 2 rotations | 4 | 2 | Roller resting on flat surface |
| Sphere-on-plane | 2 translations + 3 rotations | 5 | 1 | Ball bearing on flat race |

*(Uicker, Pennock, and Shigley, Ch. 1, pp. 14–19; Norton, Ch. 2, pp. 42–46)*

> [!info] Grübler-Kutzbach spatial mobility equation
> For a spatial mechanism with $N$ total links (frame included) and $J_i$ joints of $i$ degrees of freedom:
> $$M = 6(N - 1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$$
>
> *(Kutzbach, 1929; Norton, Ch. 2, p. 44; Uicker, Ch. 1, p. 16)*

Like its planar counterpart in [[Mechanisms, Linkages and Mobility]], the spatial Kutzbach equation assumes that every joint constraint is linearly independent. Two geometric realities violate that assumption:

1. **Idle (passive) degrees of freedom.** A coupler link joined at both ends by spherical joints (an **S-S link**, common in automotive tie rods and pushrods) can spin freely about the line connecting its two ball centers without changing the positions of the input or output links. The Kutzbach formula counts this local spin, so $M = 2$ for an R-S-S-R spatial four-bar even though only $1$ active input drives the output crank ($M_{\text{eff}} = 1$).
2. **Overconstrained (paradoxical) spatial linkages.** When joint axes intersect at a common point, remain parallel, or obey special metric proportions, several constraint equations become redundant. Because Kutzbach subtracts all $5J_1$ constraints as if they were independent, it underpredicts mobility and yields $M \le 0$ for linkages that move smoothly with $M = 1$.

Three classical overconstrained spatial four-bar (4R) linkages appear throughout machine design:
- In a **planar 4R linkage**, all four revolute axes are parallel. Every link moves in a common 3-DOF plane, so Kutzbach gives $M = 6(4-1) - 5(4) = -2$, whereas actual mobility is $M = 1$.
- In a **spherical 4R linkage**, all four revolute axes intersect at one common center $O$. Every point on every link moves on concentric spheres around $O$ (a 3-DOF rotation group $SO(3)$), so only $3$ constraints per link are independent and actual mobility is $M = 1$. A **Hooke's universal joint** is a spherical 4R linkage whose three moving link twist angles are $\alpha_1 = \alpha_2 = \alpha_3 = 90^\circ$ and whose frame twist angle is $\alpha_4 = 180^\circ - \beta$.
- In a **Bennett 4R linkage**, four skew revolute axes neither intersect nor run parallel. Their link lengths $a_i$ and twist angles $\alpha_i$ satisfy equal opposite lengths ($a_1 = a_3$, $a_2 = a_4$), equal opposite twists ($\alpha_1 = \alpha_3$, $\alpha_2 = \alpha_4$), and the **Bennett ratio condition**:
$$\frac{\sin\alpha_1}{a_1} = \pm\frac{\sin\alpha_2}{a_2}$$

![[spatial-mobility-and-overconstrained.webp|680]]
*Figure 1. Left: R-S-S-R spatial four-bar linkage showing the passive coupler spin freedom about the line joining spherical joints $S_1$ and $S_2$. Right: intersecting revolute axes of a spherical 4R / Hooke's joint converging at center $O$ ($M_{\text{Kutzbach}} = -2$, actual $M = 1$).*

> [!tip] Quick fact
> When the Grübler-Kutzbach spatial equation gives $M \le 0$ for a linkage whose joint axes all intersect at one point (spherical linkage) or all stay parallel (planar linkage), recompute mobility using the reduced subspace dimension $\lambda = 3$: $M = 3(N - 1) - 2J_1 - J_2$.

> [!example] Worked Example 1. Spatial mobility, idle freedom, and Bennett's condition
> Evaluate the mobility of three spatial mechanisms:
> (a) An R-S-S-R spatial four-bar mechanism ($N = 4$, two revolute joints, two spherical joints).
> (b) A 6-UPS Stewart-Gough parallel platform consisting of a base, a moving platform, and six telescoping legs, where each leg has one universal joint (U, $f=2$) at the base, one prismatic actuator (P, $f=1$) along the leg, and one spherical joint (S, $f=3$) at the platform.
> (c) A Bennett 4R skew spatial linkage with $a_1 = a_3 = 120\text{ mm}$, $a_2 = a_4 = 80\text{ mm}$, and $\alpha_1 = \alpha_3 = 30^\circ$. Find the required twist angle $\alpha_2 = \alpha_4$.
>
> **Basis.** Apply $M = 6(N - 1) - \sum (6 - f_i)J_i$ and the Bennett ratio law.
>
> **(a) R-S-S-R spatial four-bar:**
> $N = 4$, $J_1 = 2$ (revolutes), $J_3 = 2$ (sphericals).
> $$M = 6(4 - 1) - 5(2) - 3(2) = 18 - 10 - 6 = 2$$
> One degree of freedom is the idle spin of the S-S coupler about its ball-to-ball axis, so only $M_{\text{eff}} = 1$ active input-output DOF remains.
>
> **(b) 6-UPS Stewart-Gough platform:**
> Count links: $1$ base + $1$ platform + $6 \times 2 = 12$ leg cylinders $= 14$ links total ($N = 14$).
> Count joints: $J_1 = 6$ (P), $J_2 = 6$ (U), $J_3 = 6$ (S).
> $$M = 6(14 - 1) - 5(6) - 4(6) - 3(6) = 78 - 30 - 24 - 18 = 6$$
> All $6$ platform freedoms (3 translations, 3 rotations) are independently controlled by the $6$ prismatic actuators.
>
> **(c) Bennett 4R linkage:**
> Grübler-Kutzbach gives $M = 6(4 - 1) - 5(4) = -2$, yet mobility is $M = 1$ when:
> $$\frac{\sin\alpha_2}{a_2} = \frac{\sin\alpha_1}{a_1} \implies \sin\alpha_2 = \frac{80\text{ mm}}{120\text{ mm}}\sin 30^\circ = \frac{2}{3}(0.5000) = 0.3333$$
> $$\alpha_2 = \arcsin(0.3333) = 19.47^\circ \quad (\text{or } 160.53^\circ)$$
>
> > [!success] Answer
> > (a) $M = 2$ ($M_{\text{eff}} = 1$ after removing idle coupler spin); (b) $M = 6$ ($N = 14$); (c) $\alpha_2 = \alpha_4 = 19.47^\circ$ (or $160.53^\circ$).

## 2. Homogeneous transformations and Denavit-Hartenberg (D-H) kinematics

In a planar linkage, adding two link vectors requires only $x = L\cos\theta$ and $y = L\sin\theta$. Once revolute or prismatic axes twist out of parallel planes, tracking a point or shaft orientation requires keeping track of both three-dimensional rotation and translation across skewed coordinate frames.

A $4 \times 4$ **homogeneous transformation matrix** ${}^A T_B$ packs a $3 \times 3$ rotation matrix ${}^A R_B$ (whose columns are the unit axes of frame $B$ expressed in frame $A$) and a $3 \times 1$ origin position vector ${}^A\mathbf{p}_B$ into one linear operator:
$${}^A T_B = \begin{bmatrix} {}^A R_B & {}^A\mathbf{p}_B \\ \mathbf{0}^T & 1 \end{bmatrix}$$
Chaining frames from link $0$ to link $n$ requires only matrix multiplication: ${}^0 T_n = {}^0 T_1 \, {}^1 T_2 \cdots {}^{n-1} T_n$. For a closed spatial loop (such as a Hooke's joint or R-S-S-R linkage), multiplying around the entire loop returns the identity matrix:
$${}^0 T_1 \, {}^1 T_2 \, {}^2 T_3 \, {}^3 T_0 = I_4$$

> [!info] Standard Denavit-Hartenberg (D-H) convention
> Frame $\{i\}$ is attached rigidly to link $i$, with axis $z_i$ aligned along joint $i+1$ (or joint $i$ in proximal D-H; this pack uses the standard distal convention of Denavit and Hartenberg / Uicker / Craig Ch. 3 where $z_{i-1}$ is the axis of joint $i$). The $x_i$ axis lies along the common perpendicular from $z_{i-1}$ to $z_i$. Four parameters define ${}^{i-1}T_i$:
> 1. $\theta_i$: **joint angle** from $x_{i-1}$ to $x_i$ measured about $z_{i-1}$ (variable for an R joint).
> 2. $d_i$: **link offset** from $x_{i-1}$ to $x_i$ measured along $z_{i-1}$ (variable for a P joint).
> 3. $a_i$: **link length** (common normal distance) from $z_{i-1}$ to $z_i$ measured along $x_i$.
> 4. $\alpha_i$: **link twist** from $z_{i-1}$ to $z_i$ measured about $x_i$.
>
> Multiplying the four elementary screw motions gives the standard D-H matrix:
> $${}^{i-1}T_i = R_z(\theta_i)\,T_z(d_i)\,T_x(a_i)\,R_x(\alpha_i) = \begin{bmatrix} \cos\theta_i & -\sin\theta_i\cos\alpha_i & \sin\theta_i\sin\alpha_i & a_i\cos\theta_i \\ \sin\theta_i & \cos\theta_i\cos\alpha_i & -\cos\theta_i\sin\alpha_i & a_i\sin\theta_i \\ 0 & \sin\alpha_i & \cos\alpha_i & d_i \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
>
> *(Uicker, Pennock, and Shigley, Ch. 10; Craig, Ch. 3)*

![[dh-frame-and-closure.webp|680]]
*Figure 2. Left: standard Denavit-Hartenberg parameters ($\theta_i, d_i, a_i, \alpha_i$) relating joint axes $z_{i-1}$ and $z_i$ via common normal $x_i$. Right: x-z projection of the 2-DOF spatial R-R wrist arm in Worked Example 2.*

> [!tip] Quick fact
> Any $3 \times 3$ rotation matrix $R$ is orthogonal ($R^{-1} = R^T$) and has $\det(R) = +1$. Inverting a homogeneous transformation matrix does not require Gaussian elimination: ${}^B T_A = \begin{bmatrix} {}^A R_B^T & -{}^A R_B^T \, {}^A\mathbf{p}_B \\ \mathbf{0}^T & 1 \end{bmatrix}$.

> [!example] Worked Example 2. D-H forward kinematics of a 2-DOF spatial arm
> A 2-DOF spatial R-R manipulator has D-H parameters:
> - Link 1: $a_1 = 0\text{ mm}$, $\alpha_1 = 90^\circ$, $d_1 = 200\text{ mm}$, $\theta_1 = 30^\circ$.
> - Link 2: $a_2 = 300\text{ mm}$, $\alpha_2 = 0^\circ$, $d_2 = 0\text{ mm}$, $\theta_2 = 45^\circ$.
>
> Compute ${}^0 T_1$, ${}^1 T_2$, and the global coordinates $(x, y, z)$ of the end-effector tip in frame $\{0\}$.
>
> **Basis.** Evaluate the standard D-H matrix for each link using $\cos 30^\circ = 0.86603$, $\sin 30^\circ = 0.50000$, $\cos 45^\circ = \sin 45^\circ = 0.70711$.
>
> **Step 1. Compute ${}^0 T_1$ ($\alpha_1 = 90^\circ \implies \cos\alpha_1 = 0,\ \sin\alpha_1 = 1$):**
> $${}^0 T_1 = \begin{bmatrix} 0.8660 & 0 & 0.5000 & 0 \\ 0.5000 & 0 & -0.8660 & 0 \\ 0 & 1 & 0 & 200 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
>
> **Step 2. Compute ${}^1 T_2$ ($\alpha_2 = 0^\circ \implies \cos\alpha_2 = 1,\ \sin\alpha_2 = 0$):**
> $${}^1 T_2 = \begin{bmatrix} 0.7071 & -0.7071 & 0 & 300(0.7071) \\ 0.7071 & 0.7071 & 0 & 300(0.7071) \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0.7071 & -0.7071 & 0 & 212.13 \\ 0.7071 & 0.7071 & 0 & 212.13 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
>
> **Step 3. Multiply ${}^0 T_2 = {}^0 T_1 \, {}^1 T_2$:**
> $$x = 0.8660(212.13) + 0(212.13) + 0.5000(0) + 0 = 183.71\text{ mm}$$
> $$y = 0.5000(212.13) + 0(212.13) - 0.8660(0) + 0 = 106.07\text{ mm}$$
> $$z = 0(212.13) + 1(212.13) + 0(0) + 200 = 412.13\text{ mm}$$
>
> > [!success] Answer
> > End-effector position in frame $\{0\}$: $(x, y, z) = (183.71,\ 106.07,\ 412.13)\text{ mm}$.

## 3. Single Hooke's (Cardan) joint: 3D derivation of Cardan error, velocity fluctuation, and torque oscillation

A Hooke's (Cardan) universal joint connects two intersecting shafts whose axes meet at an angle $\beta$ inside a gearbox, agricultural PTO shaft, or rear-wheel-drive truck propeller shaft. Each shaft terminates in a forged steel U-shaped yoke (fork), and a rigid four-arm cross-spider rides in needle roller bearings inside both yokes. If the cross-spider bearings seize from lost grease or excessive torque, or if $\beta$ exceeds roughly $15^\circ\text{ to }20^\circ$ at high speed, the joint binds, overheats, or excites severe $2\times$-frequency driveline vibration.

Because a Hooke's joint is a spherical 4R mechanism, its kinematics follow directly from the orthogonality of the two spider arms. Place the input shaft axis along $\mathbf{k}_1 = (0, 0, 1)^T$ and the output shaft axis in the $x\text{--}z$ plane tilted by angle $\beta$:
$$\mathbf{k}_2 = (\sin\beta,\ 0,\ \cos\beta)^T$$
Consistent with [[Mechanisms, Linkages and Mobility]], define $\theta_1 = 0$ when the **driving yoke pin $\mathbf{u}_1$ lies in the plane of the two shafts** ($x\text{--}z$ plane):
$$\mathbf{u}_1(\theta_1) = (\cos\theta_1,\ \sin\theta_1,\ 0)^T$$
Because the two spider arms are fixed at $90^\circ$, at $\theta_1 = 0$ the driven yoke pin $\mathbf{u}_2$ must point perpendicular to the shaft plane (along the $y$-axis, $\mathbf{u}_2(0) = (0, 1, 0)^T$). Rotating $\mathbf{u}_2$ by $\theta_2$ about $\mathbf{k}_2$ gives:
$$\mathbf{u}_2(\theta_2) = (-\sin\theta_2\cos\beta,\ \cos\theta_2,\ \sin\theta_2\sin\beta)^T$$
Enforcing perpendicularity of the rigid cross ($\mathbf{u}_1 \cdot \mathbf{u}_2 = 0$) yields the fundamental displacement law:
$$-\cos\theta_1\sin\theta_2\cos\beta + \sin\theta_1\cos\theta_2 = 0 \implies \tan\theta_1 = \cos\beta\,\tan\theta_2$$

Differentiating with respect to time ($d\theta_1/dt = \omega_1$, $d\theta_2/dt = \omega_2$) and eliminating $\theta_2$ using $\sec^2\theta_2 = 1 + \tan^2\theta_2 = 1 + \tan^2\theta_1/\cos^2\beta$ produces the velocity ratio, output acceleration, and Cardan phase error.

> [!info] Exact kinematics and dynamics of a single Hooke's (Cardan) joint
> With $\theta_1 = 0$ when the driving yoke pin lies in the shaft plane:
> - **Displacement:** $\tan\theta_1 = \cos\beta\,\tan\theta_2$
> - **Velocity ratio:**
> $$\frac{\omega_2}{\omega_1} = \frac{\cos\beta}{1 - \cos^2\theta_1\sin^2\beta}$$
> - **Extrema and fluctuation coefficient $q$:**
> $$\left(\frac{\omega_2}{\omega_1}\right)_{\max} = \frac{1}{\cos\beta}\ (\theta_1 = 0^\circ, 180^\circ), \qquad \left(\frac{\omega_2}{\omega_1}\right)_{\min} = \cos\beta\ (\theta_1 = 90^\circ, 270^\circ)$$
> $$q = \frac{\omega_{2,\max} - \omega_{2,\min}}{\omega_1} = \sin\beta\tan\beta$$
> - **Output angular acceleration (for constant $\omega_1$):**
> $$\alpha_2 = -\omega_1^2 \frac{\cos\beta\sin^2\beta\sin 2\theta_1}{\left(1 - \cos^2\theta_1\sin^2\beta\right)^2}$$
> - **Cardan angular phase error ($\Delta\theta = \theta_2 - \theta_1$):**
> $$\tan\Delta\theta_{\max} = \frac{1 - \cos\beta}{2\sqrt{\cos\beta}} \quad \text{occurring at } \tan\theta_1 = \pm\sqrt{\cos\beta}$$
> For moderate angles ($\beta \lesssim 30^\circ$), the Fourier expansion shows the dominant second-harmonic ripple:
> $$\Delta\theta \approx \tan^2\!\left(\frac{\beta}{2}\right)\sin 2\theta_1 + \frac{1}{2}\tan^4\!\left(\frac{\beta}{2}\right)\sin 4\theta_1$$
>
> *(Seherr-Thoss, Schmelz, and Aucktor, Ch. 2; Duditza, Ch. 1; Khurmi & Gupta)*

### Torque oscillation and secondary bearing bending couples

Neglecting spider bearing friction, power conservation requires $T_1 \omega_1 = T_2 \omega_2$, so the driven shaft torque oscillates twice per revolution in inverse proportion to speed:
$$T_2(\theta_1) = T_1 \frac{\omega_1}{\omega_2} = T_1 \frac{1 - \cos^2\theta_1\sin^2\beta}{\cos\beta}$$
In addition to torsional pulsation, bending two non-collinear torque vectors $\mathbf{T}_1$ and $\mathbf{T}_2$ across the cross-spider creates **secondary bending moments** (rocking couples) supported by the shaft bearings. Because a yoke bearing cannot transmit torque about its own spider pin $\mathbf{u}_i$, moment equilibrium on the spider ($\mathbf{M}_1 + \mathbf{M}_2 = \mathbf{0}$) forces a bending moment $M_{b1}$ perpendicular to shaft 1 and $M_{b2}$ perpendicular to shaft 2:
$$M_{b1,\max} = T_1 \tan\beta \quad (\text{at } \theta_1 = 90^\circ, 270^\circ), \qquad M_{b2,\max} = T_1 \sin\beta \quad (\text{at } \theta_1 = 0^\circ, 180^\circ)$$
These reversing bending moments oscillate at shaft frequency in the rotating yoke frame and appear as $2\times$ lateral bearing loads in the stationary housing frame. Ignoring them causes bearing fatigue and shaft whirl.

![[cardan-error-and-dynamics.webp|680]]
*Figure 3. Single Hooke's joint response for $\beta = 10^\circ, 22^\circ, 30^\circ$: (a) velocity ratio $\omega_2/\omega_1$, (b) Cardan phase error $\Delta\theta = \theta_2 - \theta_1$, and (c) dimensionless output acceleration $\alpha_2/\omega_1^2$ and bearing bending moments $|M_{b1}|/T_1, |M_{b2}|/T_1$ at $\beta = 22^\circ$.*

> [!tip] Quick fact
> Cardan speed fluctuation grows roughly as $\beta^2$ for small angles ($\sin\beta\tan\beta \approx \beta^2$ in radians). Doubling the joint angle from $10^\circ$ to $20^\circ$ increases speed fluctuation fourfold, from $3.07\%$ to $12.44\%$.

> [!example] Worked Example 3. Cardan error, acceleration, torque, and bearing moments
> A single Hooke's joint connects two shafts intersecting at $\beta = 22^\circ$. The input shaft rotates at a steady $n_1 = 1500\text{ rpm}$ and transmits $P = 45\text{ kW}$. Find:
> (a) the maximum and minimum driven speeds and speed fluctuation $q$;
> (b) the maximum angular acceleration $\alpha_{2,\max}$ of the driven shaft;
> (c) the maximum Cardan phase error $\Delta\theta_{\max}$ and the input angle $\theta_1$ where it occurs;
> (d) the mean input torque $T_1$, the driven torque range ($T_{2,\min}, T_{2,\max}$), and the peak secondary bearing bending moments $M_{b1,\max}$ and $M_{b2,\max}$.
>
> **Basis.** $\beta = 22^\circ \implies \cos 22^\circ = 0.92718,\ \sin 22^\circ = 0.37461,\ \tan 22^\circ = 0.40403$.
> $\omega_1 = \dfrac{2\pi(1500)}{60} = 157.08\text{ rad/s}$.
>
> **(a) Driven speed range and fluctuation:**
> $$n_{2,\max} = \frac{1500}{0.92718} = 1617.8\text{ rpm}, \qquad n_{2,\min} = 1500(0.92718) = 1390.8\text{ rpm}$$
> $$q = \sin 22^\circ\tan 22^\circ = (0.37461)(0.40403) = 0.1514 \quad (15.14\%)$$
>
> **(b) Peak output angular acceleration:**
> Differentiating $\alpha_2/\omega_1^2$ numerically or setting $d\alpha_2/d\theta_1 = 0$ locates the peak at $\theta_1 = 40.71^\circ$, where $|\alpha_2/\omega_1^2|_{\max} = 0.1522$:
> $$\alpha_{2,\max} = 0.1522(157.08)^2 = 3755.7\text{ rad/s}^2$$
>
> **(c) Peak Cardan phase error:**
> $$\tan\Delta\theta_{\max} = \frac{1 - 0.92718}{2\sqrt{0.92718}} = \frac{0.07282}{1.9258} = 0.03781 \implies \Delta\theta_{\max} = 2.165^\circ$$
> $$\theta_1 = \arctan\!\left(\sqrt{0.92718}\right) = \arctan(0.96290) = 43.92^\circ$$
>
> **(d) Torque range and peak bearing bending moments:**
> $$T_1 = \frac{P}{\omega_1} = \frac{45{,}000}{157.08} = 286.48\text{ N}\cdot\text{m}$$
> $$T_{2,\min} = T_1\cos\beta = 286.48(0.92718) = 265.62\text{ N}\cdot\text{m}$$
> $$T_{2,\max} = \frac{T_1}{\cos\beta} = \frac{286.48}{0.92718} = 308.98\text{ N}\cdot\text{m}$$
> $$M_{b1,\max} = T_1\tan\beta = 286.48(0.40403) = 115.74\text{ N}\cdot\text{m}$$
> $$M_{b2,\max} = T_1\sin\beta = 286.48(0.37461) = 107.32\text{ N}\cdot\text{m}$$
>
> > [!success] Answer
> > (a) $n_{2,\max} = 1617.8\text{ rpm}$, $n_{2,\min} = 1390.8\text{ rpm}$, $q = 15.14\%$; (b) $\alpha_{2,\max} = 3756\text{ rad/s}^2$; (c) $\Delta\theta_{\max} = 2.165^\circ$ at $\theta_1 = 43.92^\circ$; (d) $T_1 = 286.5\text{ N}\cdot\text{m}$, $T_2 \in [265.6,\ 309.0]\text{ N}\cdot\text{m}$, $M_{b1,\max} = 115.7\text{ N}\cdot\text{m}$, $M_{b2,\max} = 107.3\text{ N}\cdot\text{m}$.

## 4. Double Cardan (Hooke's) joints, phasing rules, and non-coplanar drivelines

A single Hooke's joint driving a heavy flywheel or vehicle axle at $\beta = 20^\circ$ would try to accelerate and decelerate that inertia twice per revolution, which would snap the shaft or destroy the spider bearings. Placing a second Hooke's joint in series behind an intermediate shaft cancels the speed error of the first joint, provided the geometry and yoke alignment obey exact phasing rules.

In a **coplanar double Cardan driveline** (where input, intermediate, and output shafts all lie in one plane, forming either a **Z-arrangement** with parallel end shafts or a **W-arrangement** with intersecting end shafts), exact cancellation ($\omega_3 \equiv \omega_1$ at every instant) requires two conditions:
1. **Equal joint angles:** $\beta_1 = \beta_2$.
2. **Coplanar intermediate yokes:** the two yokes welded to opposite ends of the intermediate shaft lie in the same plane. Because the driven yoke of Joint 1 sits $90^\circ$ out of phase with its input yoke at $\theta_1 = 0$, making the intermediate yokes coplanar ensures Joint 2 runs in opposite phase to Joint 1:
$$\tan\theta_{\text{mid}} = \frac{\tan\theta_1}{\cos\beta_1}, \qquad \tan\theta_3 = \cos\beta_2\,\tan\theta_{\text{mid}} = \frac{\cos\beta_2}{\cos\beta_1}\tan\theta_1$$
When $\beta_1 = \beta_2$, the ratio $\cos\beta_2/\cos\beta_1 = 1$, so $\theta_3 = \theta_1$ identically. Note that the intermediate shaft itself still fluctuates in speed by $1/\cos\beta_1$ to $\cos\beta_1$, so its rotational inertia should be kept low.

### Misaligned, out-of-phase, and spatial (non-coplanar) drivelines

Real truck drivelines and agricultural PTO shafts rarely stay perfectly coplanar or maintain $\beta_1 = \beta_2$ as suspensions compress. Two cases govern non-ideal double-Cardan setups:
- **Unequal angles ($\beta_1 \neq \beta_2$) or $90^\circ$ misphasing in one plane:** If the intermediate yokes are coplanar, errors subtract ($\beta_{\text{eq}} \approx \sqrt{|\beta_1^2 - \beta_2^2|}$). If a technician accidentally installs the slip-spline $90^\circ$ out of phase, Joint 2 multiplies Joint 1's error instead of canceling it ($\tan\theta_3 = \tan\theta_1/(\cos\beta_1\cos\beta_2)$), giving a larger equivalent angle $\beta_{\text{eq}} \approx \sqrt{\beta_1^2 + \beta_2^2}$.
- For **spatial (non-coplanar) drivelines**, when the plane of shafts 1 and 2 is rotated by a dihedral (roll) angle $\phi$ relative to the plane of shafts 2 and 3, exact cancellation still holds if $\beta_1 = \beta_2$ **and** the two yokes on the intermediate shaft are clocked relative to each other by the exact dihedral angle $\phi$. In general, for small angles, the residual equivalent angle is:
$$\beta_{\text{eq}} = \sqrt{\beta_1^2 + \beta_2^2 - 2\beta_1\beta_2\cos(2\psi - 2\phi)}$$
where $\psi$ is the physical clocking angle between the intermediate yokes (SAE J901 / Duditza phasing law).

A **close-coupled double Cardan joint** shrinks the intermediate shaft to a short double yoke housing an internal **ball-and-socket centering device**. That internal centering ball forces the intermediate yoke plane to bisect the total shaft angle at all times ($\beta_1 = \beta_2 = \beta/2$), turning two Cardan joints into a compact constant-velocity unit capable of $\beta \approx 30^\circ$.

![[double-cardan-phasing-and-skew.webp|680]]
*Figure 4. Left: coplanar Z-arrangement double Cardan drive showing equal angles ($\beta_1 = \beta_2$) and coplanar intermediate yokes. Right: residual output velocity ratio $\omega_3/\omega_1$ in Worked Example 4 ($\beta_1 = 12^\circ$, $\beta_2 = 8^\circ$) comparing in-phase cancellation ($2.46\%$ fluctuation) against $90^\circ$ misphasing ($6.38\%$ fluctuation).*

> [!tip] Quick fact
> An assembled slip-spline propeller shaft that vibrates harshly at $2\times$ shaft speed after reassembly often has its slip yoke clocked $90^\circ$ out of phase. That assembly error turns $\sqrt{|\beta_1^2 - \beta_2^2|}$ into $\sqrt{\beta_1^2 + \beta_2^2}$.

> [!example] Worked Example 4. Residual speed fluctuation in a misaligned 2-joint driveline
> A coplanar two-joint driveline operates at $\beta_1 = 12^\circ$ and $\beta_2 = 8^\circ$ with $n_1 = 1800\text{ rpm}$. Compare the equivalent single-joint angle $\beta_{\text{eq}}$ and the exact output speed fluctuation $(\omega_{3,\max} - \omega_{3,\min})/\omega_1$ when the intermediate yokes are:
> (a) properly phased (coplanar);
> (b) misphased by $90^\circ$.
>
> **Basis.** Use the exact cascade $\tan\theta_3 = r\tan\theta_1$, where $r_{\text{in}} = \cos\beta_2/\cos\beta_1$ (in-phase) and $r_{\text{out}} = 1/(\cos\beta_1\cos\beta_2)$ ($90^\circ$ out-of-phase). Differentiating gives $\omega_3/\omega_1 = r / (\cos^2\theta_1 + r^2\sin^2\theta_1)$, whose extrema are $r$ and $1/r$.
> $\cos 12^\circ = 0.97815$, $\cos 8^\circ = 0.99027$.
>
> **(a) Properly phased (coplanar intermediate yokes):**
> $$\beta_{\text{eq}} \approx \sqrt{12^2 - 8^2} = \sqrt{80} = 8.94^\circ$$
> $$r_{\text{in}} = \frac{0.99027}{0.97815} = 1.01239, \qquad \frac{1}{r_{\text{in}}} = 0.98776$$
> $$\text{Fluctuation} = 1.01239 - 0.98776 = 0.02463 \quad (2.46\%)$$
>
> **(b) Misphased by $90^\circ$:**
> $$\beta_{\text{eq}} \approx \sqrt{12^2 + 8^2} = \sqrt{208} = 14.42^\circ$$
> $$r_{\text{out}} = \frac{1}{(0.97815)(0.99027)} = 1.03239, \qquad \frac{1}{r_{\text{out}}} = 0.96863$$
> $$\text{Fluctuation} = 1.03239 - 0.96863 = 0.06376 \quad (6.38\%)$$
>
> > [!success] Answer
> > (a) In-phase: $\beta_{\text{eq}} \approx 8.94^\circ$, exact speed fluctuation $= 2.46\%$ ($1778\text{ to }1822\text{ rpm}$).
> > (b) $90^\circ$ misphased: $\beta_{\text{eq}} \approx 14.42^\circ$, exact speed fluctuation $= 6.38\%$ ($1744\text{ to }1858\text{ rpm}$).

## 5. Constant-velocity (CV) drives: the homokinetic plane theorem and joint architectures

Front-wheel-drive passenger cars steer their driven front wheels through $\pm 40^\circ\text{ to }48^\circ$ while the suspension moves vertically, changing both the joint angle and the distance between the transaxle and the wheel hub. A single Hooke's joint at $45^\circ$ would produce a $+41\% / -29\%$ speed swing per half-turn, making smooth steering impossible, while a double Cardan joint is too long to package inside a wheel hub. Constant-velocity (CV) drives transmit $\omega_2 = \omega_1$ identically in a single compact housing.

### The Homokinetic (Bisecting) Plane Theorem

Why do all true single-stage CV joints achieve $\omega_2 = \omega_1$? Consider any ball, roller, or sliding block transmitting force between Shaft 1 and Shaft 2 at a distance $R$ from the joint intersection center $O$. Let $r_1$ and $r_2$ be the perpendicular distances (moment arms) from the contact point $P$ to Shaft 1 and Shaft 2. Because the contact point moves with both shafts instantaneously along the circumferential tangent, velocity continuity at $P$ requires:
$$v_P = \omega_1 r_1 = \omega_2 r_2 \implies \frac{\omega_2}{\omega_1} = \frac{r_1}{r_2}$$
Equality $\omega_2 = \omega_1$ holds for every contact point and every rotation angle if and only if $r_1 = r_2$ everywhere on the contact path. The locus of all points equidistant from two intersecting lines (Shaft 1 and Shaft 2) is the **plane normal to the angle bisector**, tilted at $\beta/2$ to each shaft axis, known as the **homokinetic (bisecting) plane**.

> [!info] Homokinetic (bisecting) plane theorem
> A shaft coupling between two intersecting shafts at angle $\beta$ transmits exact constant velocity ($\omega_2 \equiv \omega_1$, zero Cardan error) if and only if the plane containing the torque-transmitting contact centers always bisects the angle between the two shaft axes (tilted at $\beta/2$ from each shaft).
>
> *(Hunt, Ch. 12, pp. 342–348; Seherr-Thoss, Schmelz, and Aucktor, Ch. 3, pp. 58–63)*

### Major CV joint architectures

1. **Rzeppa (fixed 6-ball) joint:** An inner race with six meridian grooves sits inside a spherical outer bell with six matching grooves, separated by six hardened steel balls held in a spherical windowed cage. The circular-arc groove centers of the inner race and outer bell are **offset axially in opposite directions** ($\pm e$) from the joint center $O$. As the shafts articulate by $\beta$, those opposing curved tracks pinch the balls like a scissors mechanism, forcing the cage to tilt by $\beta/2$ and keeping all six ball centers in the homokinetic plane. Fixed Rzeppa joints handle $\beta_{\max} \approx 45^\circ\text{ to }50^\circ$ with zero axial plunge, making them standard at the **outboard (wheel) end** of front-wheel-drive axles.
2. **Birfield (undercut-free) Rzeppa joint:** Replaces pure circular-arc tracks with elliptical cross-sections and straight run-out sections to reduce Hertzian contact stress and allow up to $\sim 50^\circ$ articulation without groove-edge chipping.
3. **Tripot (Tripod / Tri-pot) plunging CV joint:** Three radial trunnion pins spaced $120^\circ$ apart carry spherical rollers that slide inside three axial cylindrical channels milled into a "tulip" housing. The joint accommodates up to $\sim 50\text{ mm}$ of axial **plunge** (suspension travel) and $\beta \approx 20^\circ\text{ to }26^\circ$. Those traits make it standard at the **inboard (transaxle) end**. Unlike a Rzeppa joint, the tripod spider center orbits slightly during rotation at high angles, creating a small third-order ($3\times$) axial/lateral shudder if pushed past $\sim 22^\circ$.
4. **Weiss (4-ball) and Tracta joints:** Weiss joints use intersecting straight-cut grooves in two yokes to trap four balls in the bisecting plane (historically common on solid front axles). Tracta joints use two interlocking cylindrical-groove blocks (male spigot and female slotted swivel) inside forked yokes; they handle high torque in compact heavy-duty axles up to $\sim 45^\circ$ without balls, though sliding block friction limits sustained high-speed use.

![[cv-homokinetic-plane-and-rzeppa.webp|680]]
*Figure 5. Left: homokinetic (bisecting) plane tilted at $\beta/2$, giving equal moment arms $r_1 = r_2 = R\cos(\beta/2)$ so $\omega_1 = \omega_2$. Right: Rzeppa 6-ball CV joint showing opposite axial groove offsets ($\pm e$) that steer the ball cage into the bisecting plane.*

> [!tip] Quick fact
> A typical front-wheel-drive half-shaft pairs a **plunging Tripot** joint at the transaxle end (high axial plunge, $\beta \le 25^\circ$) with a **fixed Rzeppa** joint at the wheel hub (zero plunge, $\beta$ up to $47^\circ$ for steering).

> [!example] Worked Example 5. Rzeppa CV joint kinematics and ball contact load
> A 6-ball Rzeppa CV joint with ball-center pitch radius $R = 35\text{ mm}$ operates at a steering articulation angle of $\beta = 40^\circ$ while transmitting $T = 650\text{ N}\cdot\text{m}$ at $900\text{ rpm}$. Assuming equal load sharing across all six balls and a groove contact angle of $\alpha_c = 45^\circ$, find:
> (a) the tilt angle of the ball cage relative to each shaft;
> (b) the peak-to-peak axial travel $s_{\text{pp}}$ of each ball along its meridian groove relative to either shaft;
> (c) the tangential force $F_t$ and normal contact force $F_n$ on each ball.
>
> **Basis.** Cage lies in the homokinetic plane at $\beta/2$; ball axial position relative to a shaft is $z = \pm R\sin(\beta/2)$.
>
> **(a) Cage tilt angle:**
> $$\theta_{\text{cage}} = \frac{\beta}{2} = \frac{40^\circ}{2} = 20.0^\circ$$
>
> **(b) Peak-to-peak axial travel along the groove:**
> $$s_{\text{pp}} = 2R\sin\!\left(\frac{\beta}{2}\right) = 2(35\text{ mm})\sin 20^\circ = 70(0.34202) = 23.94\text{ mm}$$
>
> **(c) Tangential and normal force per ball:**
> With $R = 0.035\text{ m}$ and $6$ balls sharing torque $T$:
> $$F_t = \frac{T}{6R} = \frac{650\text{ N}\cdot\text{m}}{6(0.035\text{ m})} = 3095.2\text{ N}$$
> $$F_n = \frac{F_t}{\cos\alpha_c} = \frac{3095.2\text{ N}}{\cos 45^\circ} = 4377.3\text{ N}$$
>
> > [!success] Answer
> > (a) Cage tilt $= 20.0^\circ$; (b) peak-to-peak ball travel $s_{\text{pp}} = 23.94\text{ mm}$; (c) $F_t = 3095\text{ N}$ and $F_n = 4377\text{ N}$ per ball.

## 6. Driveline dynamics, critical speed, and joint selection

Connecting a universal or CV joint to a long tubular driveshaft couples joint kinematics to structural dynamics. A single Cardan joint excites torsional vibration at **twice shaft frequency** ($f_{\text{Cardan}} = 2n_1/60\text{ Hz}$) and applies $2\times$ lateral bearing loads, whereas shaft mass unbalance excites bending whirl at $1\times$ shaft frequency ($n_1/60\text{ Hz}$).

For a uniform hollow tubular driveshaft of outer diameter $D_o$, inner diameter $D_i$, length $L$ between universal-joint centers, Young's modulus $E$, and density $\rho$, treating the joints as simply supported pins gives the first lateral bending **critical speed**:
$$n_{\text{cr}} = \frac{30\pi}{L^2}\sqrt{\frac{E I}{\rho A}}, \qquad I = \frac{\pi}{64}\left(D_o^4 - D_i^4\right), \qquad A = \frac{\pi}{4}\left(D_o^2 - D_i^2\right)$$
To avoid resonant whirling, driveshaft standards (SAE J901 / industrial practice) cap continuous operating speed at $n_{\text{op}} \le 0.70\,n_{\text{cr}}$ (or split long spans with a center carrier bearing).

| Joint architecture | Speed uniformity | Max continuous angle $\beta$ | Axial plunge | Typical application |
| :--- | :--- | :---: | :---: | :--- |
| Single Cardan (Hooke) | $2\omega$ Cardan error ($\pm q$) | $10^\circ\text{--}15^\circ$ (high speed) | None (requires slip spline) | Low-angle industrial shafts, steering columns |
| Double Cardan (phased) | Constant velocity (if $\beta_1 = \beta_2$) | $20^\circ\text{--}30^\circ$ (centered) | None (external spline) | 4WD transfer-case shafts, heavy truck drivelines |
| Fixed Rzeppa / Birfield | Constant velocity ($\omega_2 = \omega_1$) | $45^\circ\text{--}50^\circ$ | None | FWD outboard wheel hubs |
| Plunging Tripot | Constant velocity (minor $3\times$ shudder) | $20^\circ\text{--}26^\circ$ | $40\text{--}60\text{ mm}$ | FWD inboard transaxle shafts |
| Tracta | Constant velocity | $40^\circ\text{--}45^\circ$ | None | Heavy off-road / military steered axles |

![[driveline-selection-and-resonance.webp|680]]
*Figure 6. Left: continuous articulation limits and plunging capabilities across joint architectures. Right: $1\times$ unbalance and $2\times$ Cardan excitation frequencies versus operating and critical speeds for Worked Example 6.*

> [!tip] Quick fact
> If a long driveshaft runs too close to its bending critical speed $n_{\text{cr}}$, switching from solid steel to a **larger-diameter thin-walled tube** (or aluminum/carbon-fiber tube) raises $I/A = (D_o^2 + D_i^2)/16$ and increases $n_{\text{cr}}$ without adding excessive rotating mass.

> [!example] Worked Example 6. Tubular driveshaft critical speed and Cardan excitation
> A hollow steel driveshaft ($E = 207\text{ GPa}$, $\rho = 7850\text{ kg/m}^3$) has $D_o = 76\text{ mm}$, $D_i = 70\text{ mm}$, and length $L = 1.45\text{ m}$ between universal-joint centers. It operates up to $n_{\max} = 3600\text{ rpm}$ behind a single Cardan joint at $\beta = 10^\circ$.
> (a) Compute the first bending critical speed $n_{\text{cr}}$ and check whether $n_{\max}$ stays below the $0.70\,n_{\text{cr}}$ limit.
> (b) Compute the $2\times$ Cardan torsional excitation frequency at $3600\text{ rpm}$.
>
> **Basis.** Simply supported Euler-Bernoulli tubular beam formula with $D_o = 0.076\text{ m}$, $D_i = 0.070\text{ m}$.
>
> **(a) Section properties and bending critical speed:**
> $$I = \frac{\pi}{64}\left(0.076^4 - 0.070^4\right) = 4.5907 \times 10^{-7}\text{ m}^4$$
> $$A = \frac{\pi}{4}\left(0.076^2 - 0.070^2\right) = 6.8801 \times 10^{-4}\text{ m}^2$$
> $$n_{\text{cr}} = \frac{30\pi}{(1.45\text{ m})^2}\sqrt{\frac{(207 \times 10^9)(4.5907 \times 10^{-7})}{(7850)(6.8801 \times 10^{-4})}} = 44.826\sqrt{17{,}597.7} = 5946\text{ rpm}$$
> $$0.70\,n_{\text{cr}} = 0.70(5946) = 4162\text{ rpm} > 3600\text{ rpm} \quad (\text{safe})$$
>
> **(b) Cardan $2\times$ excitation frequency:**
> $$f_{\text{Cardan}} = \frac{2 n_{\max}}{60} = \frac{2(3600)}{60} = 120.0\text{ Hz}$$
>
> > [!success] Answer
> > (a) $n_{\text{cr}} = 5946\text{ rpm}$, $0.70\,n_{\text{cr}} = 4162\text{ rpm} > 3600\text{ rpm}$ (passes bending limit); (b) $f_{\text{Cardan}} = 120.0\text{ Hz}$ (avoided if replaced by a phased double Cardan or CV joint).

## 7. Self-checks

> [!question]- Check 1. Why does the Grübler-Kutzbach spatial equation give $M = -2$ for a Hooke's universal joint even though the joint clearly rotates with $M = 1$?
> > [!success]- Answer
> > A Hooke's joint has $N = 4$ links and $J_1 = 4$ revolute pairs, so $M = 6(4-1) - 5(4) = -2$. However, all four revolute axes intersect at one common center $O$, making it a spherical 4R linkage whose motion is confined to the 3-DOF rotation group $SO(3)$. Because only $3$ constraints per link are independent in spherical space, actual mobility is $M = 3(4-1) - 2(4) = 1$.

> [!question]- Check 2. An R-S-S-R spatial four-bar linkage computes to $M = 2$ by Kutzbach's equation. How many independent motor inputs are needed to drive the output link?
> > [!success]- Answer
> > Only $1$ input ($M_{\text{eff}} = 1$). The second degree of freedom is the idle spin of the S-S coupler link about the axis joining its two spherical ball centers, which does not affect the input-output crank angles.

> [!question]- Check 3. At what input shaft angle $\theta_1$ does a single Hooke's joint reach its maximum driven speed $\omega_2 = \omega_1/\cos\beta$, and where does the peak Cardan phase error $\Delta\theta_{\max}$ occur?
> > [!success]- Answer
> > Maximum driven speed occurs at $\theta_1 = 0^\circ$ and $180^\circ$ (when the driving yoke pin lies in the plane of the two shafts). Peak Cardan phase error occurs near mid-quadrant where $\omega_2 = \omega_1$, specifically at $\tan\theta_1 = \pm\sqrt{\cos\beta}$ (just under $45^\circ$).

> [!question]- Check 4. Two Hooke's joints connect parallel input and output shafts in a Z-arrangement with $\beta_1 = \beta_2 = 18^\circ$. What happens if the intermediate shaft slip-spline is assembled $90^\circ$ out of phase?
> > [!success]- Answer
> > Instead of canceling, the speed fluctuations add. The output speed ratio ranges from $\cos^2 18^\circ = 0.9045$ to $1/\cos^2 18^\circ = 1.1056$. That yields a $20.1\%$ speed fluctuation (equivalent to a single joint at $\beta_{\text{eq}} \approx \sqrt{18^2 + 18^2} = 25.5^\circ$).

> [!question]- Check 5. Why must a Rzeppa CV joint have axially offset ($\pm e$) meridian groove centers?
> > [!success]- Answer
> > Offsetting the inner and outer groove centers in opposite axial directions creates converging curved tracks that pinch the balls as the joint articulates. That geometric pinch forces the ball cage to tilt by exactly $\beta/2$, holding all six ball centers in the homokinetic (bisecting) plane so $r_1 = r_2$ and $\omega_2 = \omega_1$.

> [!question]- Check 6. Why does a front-wheel-drive axle use a Tripot joint at the transaxle end and a Rzeppa joint at the wheel end rather than two Rzeppa joints?
> > [!success]- Answer
> > Suspension travel changes the distance between the transaxle and the wheel hub, requiring up to $40\text{ to }60\text{ mm}$ of axial plunge that a fixed Rzeppa joint cannot provide. Meanwhile, steering requires $\pm 45^\circ$ of articulation at the wheel hub, which exceeds a Tripot's $\sim 25^\circ$ limit. Pairing an inboard plunging Tripot with an outboard fixed Rzeppa satisfies both requirements.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Spatial mobility and idle-freedom check
- **Spot it.** Given link count $N$ and counts of R, P, H ($f=1$), C or U ($f=2$), and S ($f=3$) joints; asked for spatial DOF $M$.
- **3-Minute Steps.**
  1. Write $M = 6(N - 1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$.
  2. Check for S-S couplers (each S-S link adds $1$ idle spin DOF, so $M_{\text{eff}} = M - n_{\text{SS}}$).
  3. If $M \le 0$ and all revolute axes intersect at one point (spherical) or run parallel (planar), recompute with $M = 3(N-1) - 2J_1 - J_2$.
- **Traps and conventions.** Count both halves of a telescoping actuator (cylinder + piston rod) as separate links in $N$.
- **Sanity check.** A 6-UPS Stewart-Gough platform must give $M = 6$, and a single closed spatial R-S-S-R loop must give $M = 2$ ($M_{\text{eff}} = 1$).

### Pattern 2. Single Hooke's joint speed, torque, and Cardan error
- **Spot it.** Given shaft angle $\beta$, input speed $n_1$ (or $\omega_1$), and optionally power $P$; asked for $n_{2,\max}$, $n_{2,\min}$, speed fluctuation $q$, $\Delta\theta_{\max}$, or peak torque/bending moment.
- **3-Minute Steps.**
  1. Compute $\cos\beta$ and $\sin\beta$; find $n_{2,\max} = n_1/\cos\beta$, $n_{2,\min} = n_1\cos\beta$, and $q = \sin\beta\tan\beta$.
  2. For Cardan error, compute $\Delta\theta_{\max} = \arctan\left(\dfrac{1-\cos\beta}{2\sqrt{\cos\beta}}\right)$.
  3. For torques, find $T_1 = P/\omega_1$, then $T_{2,\max} = T_1/\cos\beta$, $M_{b1,\max} = T_1\tan\beta$, and $M_{b2,\max} = T_1\sin\beta$.
- **Traps and conventions.** $\beta$ is the deflection angle from collinearity, not $180^\circ - \beta$. Keep $\omega_1$ in rad/s when computing $T_1$ or $\alpha_2$.
- **Sanity check.** Driven speed must bracket $n_1$ symmetrically in ratio ($n_{2,\max}/n_1 = n_1/n_{2,\min} = 1/\cos\beta$).

### Pattern 3. Double Cardan phasing and residual angle
- **Spot it.** Given two joint angles $\beta_1, \beta_2$ in series, asked whether CV motion holds or what residual speed fluctuation occurs.
- **3-Minute Steps.**
  1. Check exact cancellation: $\beta_1 = \beta_2$ AND intermediate yokes coplanar (or offset by dihedral plane twist $\phi$).
  2. If $\beta_1 \neq \beta_2$ (in-phase), compute $r = \cos\beta_2/\cos\beta_1$; if $90^\circ$ misphased, compute $r = 1/(\cos\beta_1\cos\beta_2)$.
  3. Output speed ratio spans $1/r$ to $r$, so the fluctuation is $|r - 1/r|$.
- **Traps and conventions.** A $90^\circ$ misphased intermediate shaft adds the two errors instead of canceling them.
- **Sanity check.** When $\beta_1 = \beta_2$ and in-phase, $r = 1.000$ and fluctuation is $0\%$.

### Pattern 4. Rzeppa CV travel and driveshaft critical speed
- **Spot it.** Given Rzeppa pitch radius $R$ and angle $\beta$, or tubular shaft $D_o, D_i, L$; asked for ball travel, ball load, or $n_{\text{cr}}$.
- **3-Minute Steps.**
  1. Rzeppa: cage tilt $= \beta/2$, ball travel $s_{\text{pp}} = 2R\sin(\beta/2)$, and $F_t = T/(6R)$.
  2. Tubular shaft: compute $I = \frac{\pi}{64}(D_o^4 - D_i^4)$ and $A = \frac{\pi}{4}(D_o^2 - D_i^2)$, then $n_{\text{cr}} = \frac{30\pi}{L^2}\sqrt{\frac{EI}{\rho A}}$.
  3. Enforce $n_{\text{op}} \le 0.70\,n_{\text{cr}}$ and check $f_{\text{Cardan}} = 2n_{\text{op}}/60$.
- **Traps and conventions.** Convert $R$, $D_o$, and $D_i$ to meters before computing $F_t$ (in N) or $n_{\text{cr}}$ (in rpm).
- **Sanity check.** For steel tubular automotive shafts ($L \approx 1.3\text{ to }1.6\text{ m}$, $D_o \approx 75\text{ mm}$), $n_{\text{cr}}$ typically lands between $4500$ and $7000\text{ rpm}$.

## Appendix A. Formula sheet

| Quantity | Formula | Conditions / Notes |
| :--- | :--- | :--- |
| Spatial Kutzbach mobility | $M = 6(N - 1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$ | $N$ includes frame; $J_i$ has $i$ DOF |
| Bennett 4R ratio law | $\dfrac{\sin\alpha_1}{a_1} = \pm\dfrac{\sin\alpha_2}{a_2}$ | $a_1=a_3$, $a_2=a_4$, $\alpha_1=\alpha_3$, $\alpha_2=\alpha_4$ |
| Standard D-H matrix | ${}^{i-1}T_i = R_z(\theta_i)\,T_z(d_i)\,T_x(a_i)\,R_x(\alpha_i)$ | Distal D-H frame convention |
| Hooke's displacement | $\tan\theta_1 = \cos\beta\,\tan\theta_2$ | $\theta_1 = 0$: input yoke in shaft plane |
| Hooke's velocity ratio | $\dfrac{\omega_2}{\omega_1} = \dfrac{\cos\beta}{1 - \cos^2\theta_1\sin^2\beta}$ | Bounds: $\cos\beta \le \omega_2/\omega_1 \le 1/\cos\beta$ |
| Hooke's speed fluctuation | $q = \dfrac{\omega_{2,\max} - \omega_{2,\min}}{\omega_1} = \sin\beta\tan\beta$ | Occurs twice per shaft revolution |
| Peak Cardan phase error | $\tan\Delta\theta_{\max} = \dfrac{1 - \cos\beta}{2\sqrt{\cos\beta}}$ | At $\tan\theta_1 = \pm\sqrt{\cos\beta}$ |
| Hooke's output acceleration | $\alpha_2 = -\omega_1^2 \dfrac{\cos\beta\sin^2\beta\sin 2\theta_1}{\left(1 - \cos^2\theta_1\sin^2\beta\right)^2}$ | Constant input speed $\omega_1$ |
| Peak bearing rocking moments | $M_{b1,\max} = T_1\tan\beta$, $M_{b2,\max} = T_1\sin\beta$ | Secondary couples on shaft bearings |
| Double Cardan speed ratio | $\tan\theta_3 = r\tan\theta_1$ | $r = \frac{\cos\beta_2}{\cos\beta_1}$ (in-phase); $r = \frac{1}{\cos\beta_1\cos\beta_2}$ ($90^\circ$ out) |
| Small-angle equivalent $\beta$ | $\beta_{\text{eq}} \approx \sqrt{\beta_1^2 + \beta_2^2 - 2\beta_1\beta_2\cos(2\psi - 2\phi)}$ | $\psi$ = yoke clock angle, $\phi$ = plane dihedral |
| Rzeppa cage tilt & ball travel | $\theta_{\text{cage}} = \dfrac{\beta}{2}$, $s_{\text{pp}} = 2R\sin\!\left(\dfrac{\beta}{2}\right)$ | Homokinetic bisecting plane |
| Rzeppa ball forces | $F_t = \dfrac{T}{6R}$, $F_n = \dfrac{F_t}{\cos\alpha_c}$ | 6 balls, equal load sharing |
| Tubular shaft critical speed | $n_{\text{cr}} = \dfrac{30\pi}{L^2}\sqrt{\dfrac{E I}{\rho A}}$ | Simply supported; limit $n_{\text{op}} \le 0.70\,n_{\text{cr}}$ |
| Cardan excitation frequency | $f_{\text{Cardan}} = \dfrac{2 n_1}{60}\text{ Hz}$ | $2\times$ shaft rotational frequency |

## Appendix B. Board traps

1. **Applying the planar $3(N-1)$ mobility formula to a 3D mechanism.** Whenever joint axes are skewed or non-coplanar, use the spatial $6(N-1)$ Kutzbach equation, then check for idle freedoms or overconstrained symmetry.
2. **Counting an S-S coupler's spin as an active degree of freedom.** An S-S link adds $1$ passive spin DOF about its ball-to-ball axis; subtract $1$ per S-S link to get active mobility $M_{\text{eff}}$.
3. **Treating $M \le 0$ from Kutzbach as a rigid structure without checking axis intersection.** Spherical 4R linkages (including Hooke's joint) give $M = -2$ in 6-DOF Kutzbach but move with $M = 1$ in 3-DOF spherical space.
4. **Measuring $\theta_1 = 0$ perpendicular to the shaft plane while keeping the shaft-plane formula.** If $\theta_1 = 0$ is taken when the driving yoke is **perpendicular** to the shaft plane, $\cos^2\theta_1$ swaps to $\sin^2\theta_1$ in the denominator of $\omega_2/\omega_1$, which shifts $\omega_{2,\max}$ from $\theta_1 = 0^\circ$ to $\theta_1 = 90^\circ$.
5. **Using $180^\circ - \beta$ instead of the deflection angle $\beta$.** When shafts are collinear, $\beta = 0^\circ$ (not $180^\circ$).
6. **Assuming a single Hooke's joint averages to $\omega_2 = \omega_1$ means zero dynamic load.** Even though average speed is $\omega_1$, the driven shaft accelerates and decelerates twice per revolution, generating $2\times$ torsional shock and secondary bearing bending moments $T_1\tan\beta$.
7. **Thinking any two Hooke's joints in series make a CV drive.** Cancellation requires both equal angles ($\beta_1 = \beta_2$) and coplanar intermediate yokes (or offset by the dihedral plane angle $\phi$).
8. **Assuming the intermediate shaft in a double Cardan drive turns at constant speed.** Only the final output shaft turns at constant speed; the intermediate shaft still fluctuates by $1/\cos\beta_1$ to $\cos\beta_1$.
9. **Forgetting that a fixed Rzeppa joint cannot plunge axially.** Using two fixed Rzeppa joints on an independent suspension axle locks the suspension travel and pulls the joint apart.
10. **Using $1\times$ shaft frequency instead of $2\times$ for Cardan torsional resonance.** Unbalance excites bending at $1\times$ ($n_1/60$), while Cardan error excites torsion and lateral bearing moments at $2\times$ ($2n_1/60$).

## Appendix C. Source index

### Reference mapping

| Topic area | Primary textbook / standard references |
| :--- | :--- |
| Spatial mobility, Kutzbach, and overconstrained linkages | Norton, *Design of Machinery*, 5th ed., Ch. 2; Uicker, Pennock & Shigley, *Theory of Machines and Mechanisms*, 4th ed., Ch. 1; Hunt, *Kinematic Geometry of Mechanisms*, Ch. 1, Ch. 12 |
| Homogeneous transformations and D-H convention | Uicker, Pennock & Shigley, 4th ed., Ch. 10; Craig, *Introduction to Robotics*, 4th ed., Ch. 3 |
| Single and double Hooke's joint kinematics and dynamics | [[Mechanisms, Linkages and Mobility]] (Section 11); Seherr-Thoss, Schmelz & Aucktor, *Universal Joints and Driveshafts*, 2nd ed., Ch. 2–3; Duditza, *Kardangelenkgetriebe*; SAE J901 |
| Constant-velocity joints and homokinetic plane theorem | Hunt, Ch. 12; Seherr-Thoss, Schmelz & Aucktor, Ch. 3–4; Duditza |
| Driveshaft critical speed and joint selection | SAE J901; Norton, *Design of Machinery*, Ch. 11; [[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms]] (Section 4) |

### Figure inventory

| Figure | Filename | Section | Content |
| :--- | :--- | :---: | :--- |
| Figure 1 | `spatial-mobility-and-overconstrained.webp` | 1 | R-S-S-R idle coupler spin and spherical 4R / Hooke's joint intersecting-axes paradox |
| Figure 2 | `dh-frame-and-closure.webp` | 2 | Standard Denavit-Hartenberg parameters and 2-DOF R-R spatial arm (Worked Example 2) |
| Figure 3 | `cardan-error-and-dynamics.webp` | 3 | Single Hooke's joint velocity ratio, Cardan phase error, output acceleration, and bearing moments |
| Figure 4 | `double-cardan-phasing-and-skew.webp` | 4 | Z-arrangement double Cardan phasing and residual $\omega_3/\omega_1$ comparison (Worked Example 4) |
| Figure 5 | `cv-homokinetic-plane-and-rzeppa.webp` | 5 | Homokinetic bisecting plane theorem and Rzeppa offset-center groove mechanism |
| Figure 6 | `driveline-selection-and-resonance.webp` | 6 | Continuous articulation limits by joint type and tubular driveshaft critical-speed resonance map |
