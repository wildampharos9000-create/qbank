---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Gyroscopic Motion and 3D Euler Equations of Rigid Bodies (optional)"
subtopic:
  - 3D Rigid-Body Kinetics
  - Euler Equations of Motion
  - Gyroscopic Motion and Torque-Free Precession
concepts:
  - 3D mass inertia tensor and parallel-axis theorem in three dimensions
  - principal moments of inertia, principal axes, and rotational kinetic energy
  - Euler equations of motion in body-fixed and rotating reference frames
  - dynamic unbalance and two-plane rotor balancing
  - 3-1-3 (Z-x-z) Euler angles and nodal-frame gyroscope kinematics
  - steady precession of a heavy top (slow vs. fast roots and sleeping-top stability)
  - torque-free precession of axisymmetric bodies (oblate direct vs. prolate retrograde cones)
  - Intermediate Axis Theorem (Dzhanibekov effect) and Poinsot polhode stability
  - engineering gyroscopic bearing loads in ships, aircraft, and grinding mills
sources:
  - "Hibbeler, Engineering Mechanics: Dynamics (14th ed., SI Units), Ch. 21 Three-Dimensional Kinetics of a Rigid Body (Sec. 21.1-21.6)"
  - "Meriam & Kraige, Engineering Mechanics: Dynamics (8th ed., SI Version), Ch. 7 Introduction to Three-Dimensional Dynamics of Rigid Bodies (Sec. 7/7-7/11)"
  - "Beer, Johnston, Cornwell & Self, Vector Mechanics for Engineers: Dynamics (12th ed., SI), Ch. 18 Kinetics of Rigid Bodies in Three Dimensions (Sec. 18.2-18.11)"
  - "Greenwood, Principles of Dynamics (2nd ed.), Ch. 8 Dynamics of Rigid Bodies (Sec. 8-1 to 8-6)"
  - "Goldstein, Poole & Safko, Classical Mechanics (3rd ed.), Ch. 4-5 Rigid Body Kinematics and Equations of Motion"
status: unread
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - 3d-kinetics
  - euler-equations
  - gyroscopic-motion
  - torque-free-precession
  - optional-topic
  - reading-pack
needs:
  - "[[Rotation & rigid-body dynamics]]"
---

# Gyroscopic Motion and 3D Euler Equations of Rigid Bodies (optional)

> [!abstract] Overview
> - **Section 1** extends the 3D mass inertia tensor from [[Rotation & rigid-body dynamics]] to general composite bodies, covering the 3D Parallel-Axis Theorem, eigenvalue diagonalization for principal moments of inertia, angular-momentum misalignment, and 3D rotational kinetic energy (Worked Examples 1 and 2).
> - **Section 2** derives Euler's equations of motion in both body-fixed principal frames and non-body-fixed rotating frames, then applies them to accelerating skewed rotors and two-plane dynamic balancing of rotating machinery (Worked Examples 3 and 4).
> - **Section 3** builds 3-1-3 ($Z$-$x$-$z$) Euler angles and the intermediate nodal frame to decompose general gyroscopic motion into precession, nutation, and spin rates, formulating the coupled equations of motion for an axisymmetric rotor (Worked Example 5).
> - **Section 4** solves steady precession of a heavy spinning top in full quadratic form, contrasting slow and fast precession roots against the high-spin approximation and deriving the minimum spin speed for sleeping-top stability (Worked Example 6).
> - **Section 5** analyzes torque-free 3D motion: oblate direct vs. prolate retrograde space and body cones for axisymmetric satellites, plus the Intermediate Axis Theorem (Dzhanibekov effect) and energy dissipation toward maximum-inertia spin for asymmetric bodies (Worked Examples 7 and 8).
> - **Section 6** applies gyroscopic couples to marine turbines in harmonic pitching waves, edge-runner grinding mills, vehicle steering, and spacecraft control moment gyroscopes (Worked Examples 9 and 10).
> - **Section 7 and Guides** provide seven folded self-checks, a 3-minute Board-Exam Solving Guide, a grouped formula sheet (Appendix A), board traps (Appendix B), and an authoritative source index with figure specifications (Appendix C).

**Sources.** R. C. Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., SI Units, Ch. 21), cited as *(Hibbeler Sec. 21.n)*; J. L. Meriam and L. G. Kraige, *Engineering Mechanics: Dynamics* (8th ed., SI Version, Ch. 7), cited as *(Meriam & Kraige Sec. 7/n)*; F. P. Beer, E. R. Johnston, P. J. Cornwell, and B. P. Self, *Vector Mechanics for Engineers: Dynamics* (12th ed., Ch. 18), cited as *(Beer & Johnston Sec. 18.n)*; D. T. Greenwood, *Principles of Dynamics* (2nd ed., Ch. 8), cited as *(Greenwood Sec. 8-n)*; and H. Goldstein, C. P. Poole, and J. L. Safko, *Classical Mechanics* (3rd ed., Ch. 4 and 5), cited as *(Goldstein Sec. n.m)*.

**How to read this pack.** This is an optional advanced continuation of Section 6 of [[Rotation & rigid-body dynamics]]. Sections 1 and 2 establish the matrix and vector machinery needed for any 3D rotating machine part and unbalanced shaft. Sections 3 and 4 introduce Euler angles and solve the heavy spinning top beyond the high-spin approximation. Section 5 explains why spinning spacecraft wobble or flip in orbit, and Section 6 translates gyroscopic couples into bearing forces on ships and industrial mills. Work through Examples 1 to 10 with a calculator, test your sign conventions in Section 7, and use the Board-Exam Solving Guide to map 3D problem types to the fastest formula.

**Assumed background.** Planar and introductory 3D rigid-body kinematics ($\boldsymbol{\alpha} = (\dot{\boldsymbol{\omega}})_{xyz} + \boldsymbol{\Omega}\times\boldsymbol{\omega}$), basic inertia products, and steady orthogonal gyroscopic moment ($M_G = I_s\omega_s\Omega_p$) from [[Rotation & rigid-body dynamics]]; mass moments of inertia and the planar Parallel-Axis Theorem from [[Centroids, Center of Gravity, and Moments of Inertia]]; and vector cross products and impulse-momentum fundamentals from [[Kinetics, work-energy & momentum]].

## 1. The 3D inertia tensor and principal axes

### 1.1 Physical origin of angular-momentum misalignment

In planar rotation about a fixed shaft, every particle moves in a plane perpendicular to the spin axis, so the angular momentum vector $\mathbf{H}_G$ always points directly along the angular velocity vector $\boldsymbol{\omega}$. Once mass is distributed asymmetrically along the shaft, that alignment breaks. A pair of eccentric masses welded on opposite sides of a shaft at different axial stations can put the mass center $G$ right on the shaft axis (static balance), yet their centrifugal forces form a rotating couple that tries to tilt the shaft out of its bearings. In vector terms, **angular momentum $\mathbf{H}_G$ no longer points parallel to $\boldsymbol{\omega}$**, and keeping the shaft spinning at constant speed forces $\mathbf{H}_G$ to sweep out a cone in space.

To capture both the rotational inertia about each axis and this cross-axis coupling, three-dimensional kinetics replaces the single scalar $I_G$ with the **3D inertia tensor** $[I_O]$ (or $[I_G]$ about the mass center). Adopting the engineering sign convention already introduced in Section 6.2 of [[Rotation & rigid-body dynamics]][^inertia-sign], the diagonal **moments of inertia** and off-diagonal **products of inertia** are defined by *(Hibbeler Sec. 21.1, p. 591; Meriam & Kraige Sec. 7/7)*:

$$I_{xx} = \int (y^2 + z^2)\,dm, \qquad I_{yy} = \int (x^2 + z^2)\,dm, \qquad I_{zz} = \int (x^2 + y^2)\,dm$$

$$I_{xy} = I_{yx} = \int xy\,dm, \qquad I_{xz} = I_{zx} = \int xz\,dm, \qquad I_{yz} = I_{zy} = \int yz\,dm$$

> [!info] Inertia tensor
> The **inertia tensor** $[I_O]$ is the symmetric $3 \times 3$ matrix that maps a rigid body's angular velocity vector $\boldsymbol{\omega}$ to its angular momentum vector $\mathbf{H}_O$ about a fixed point $O$ (or mass center $G$).
>
> Each diagonal term measures resistance to spin about its own coordinate axis, while each off-diagonal product of inertia measures cross-axis mass asymmetry that tilts $\mathbf{H}_O$ away from $\boldsymbol{\omega}$.
>
> Formula: $\mathbf{H}_O = [I_O]\boldsymbol{\omega}$, with off-diagonal entries $-I_{xy}$, $-I_{xz}$, and $-I_{yz}$
>
> Units: $\text{kg}\cdot\text{m}^2$
>
> *(Hibbeler Sec. 21.1–21.2; Beer & Johnston Sec. 18.2)*

Writing $\mathbf{H}_O = [I_O]\boldsymbol{\omega}$ explicitly in matrix form gives *(Hibbeler Sec. 21.2, p. 601; Beer & Johnston Sec. 18.2)*:

$$\begin{bmatrix} H_{Ox} \\ H_{Oy} \\ H_{Oz} \end{bmatrix} = \begin{bmatrix} I_{xx} & -I_{xy} & -I_{xz} \\ -I_{xy} & I_{yy} & -I_{yz} \\ -I_{xz} & -I_{yz} & I_{zz} \end{bmatrix} \begin{bmatrix} \omega_x \\ \omega_y \\ \omega_z \end{bmatrix}$$

> [!tip] Quick fact
> If a coordinate plane (such as the $x$-$y$ plane) is a **plane of geometric and mass symmetry**, then for every mass element at $+z$ there is a matching element at $-z$, so both products containing $z$ vanish immediately: $I_{xz} = I_{yz} = 0$. *(Hibbeler Sec. 21.1)*

### 1.2 Three-dimensional Parallel-Axis Theorem and kinetic energy

Engineering rotors and linkages are assembled from simple shapes (rods, disks, plates, blocks) whose centroidal inertias are tabulated in [[Centroids, Center of Gravity, and Moments of Inertia]]. When a component's mass center $G$ sits at coordinates $(d_x, d_y, d_z)$ relative to a parallel reference frame at $O$, both moments and products of inertia transfer via the **3D Parallel-Axis Theorem** *(Hibbeler Sec. 21.1, p. 591; Meriam & Kraige Sec. 7/7)*:

$$I_{xx} = \bar{I}_{xx} + m(d_y^2 + d_z^2), \qquad I_{yy} = \bar{I}_{yy} + m(d_x^2 + d_z^2), \qquad I_{zz} = \bar{I}_{zz} + m(d_x^2 + d_y^2)$$

$$I_{xy} = \bar{I}_{xy} + m d_x d_y, \qquad I_{xz} = \bar{I}_{xz} + m d_x d_z, \qquad I_{yz} = \bar{I}_{yz} + m d_y d_z$$

Notice the signs carefully. Because $d_y^2 + d_z^2$ is always non-negative, a moment of inertia about any parallel axis is always larger than about $G$. By contrast, products of inertia depend on the signed coordinates $d_x, d_y, d_z$ and can be positive, negative, or zero depending on which octant contains $G$.

The **3D kinetic energy** of a rigid body splits cleanly into translation of the mass center $G$ plus rotation about $G$ (or pure rotation about a fixed pivot $O$ when $\mathbf{v}_O = \mathbf{0}$) *(Hibbeler Sec. 21.3; Meriam & Kraige Sec. 7/8)*:

$$T = \frac{1}{2}m v_G^2 + \frac{1}{2}\boldsymbol{\omega}^T [I_G] \boldsymbol{\omega} = \frac{1}{2}m v_G^2 + \frac{1}{2}\boldsymbol{\omega}\cdot\mathbf{H}_G$$

Expanding the quadratic form in general non-principal axes gives:

$$T_{\text{rot}} = \frac{1}{2}\left(I_{xx}\omega_x^2 + I_{yy}\omega_y^2 + I_{zz}\omega_z^2 - 2 I_{xy}\omega_x\omega_y - 2 I_{xz}\omega_x\omega_z - 2 I_{yz}\omega_y\omega_z\right)$$

> [!tip] Quick fact
> When a rigid body rotates about a single coordinate axis (say $\boldsymbol{\omega} = \omega_z \mathbf{k}$), its kinetic energy is simply $T = \frac{1}{2}I_{zz}\omega_z^2$ even when products of inertia are nonzero, because $\omega_x = \omega_y = 0$ eliminates the cross terms. However, $\mathbf{H}_O$ still has transverse components $-I_{xz}\omega_z\mathbf{i} - I_{yz}\omega_z\mathbf{j}$. *(Beer & Johnston Sec. 18.4)*

### 1.3 Principal axes of inertia and eigenvalue diagonalization

Because $[I_G]$ is a real symmetric $3 \times 3$ matrix, the spectral theorem guarantees that at every point $O$ (and in particular at $G$) there exist **three mutually perpendicular principal axes** $(1, 2, 3)$ in which all three products of inertia vanish *(Meriam & Kraige Sec. 7/7; Goldstein Sec. 5.4)*. Along these principal axes, angular momentum and kinetic energy take their simplest decoupled forms:

$$\mathbf{H}_G = I_1\omega_1\mathbf{e}_1 + I_2\omega_2\mathbf{e}_2 + I_3\omega_3\mathbf{e}_3, \qquad T_{\text{rot}} = \frac{1}{2}\left(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\right)$$

To find the **principal moments of inertia** $I_1, I_2, I_3$ and their unit direction vectors $\mathbf{e}_k$, solve the eigenvalue problem $[I]\mathbf{e} = I\mathbf{e}$:

$$\det\!\left([I] - I[E]\right) = 0$$

where $[E]$ is the $3 \times 3$ identity matrix. For any physically realizable rigid body, the principal moments satisfy the **triangle inequalities** ($I_1 + I_2 \ge I_3$ and cyclic permutations, with equality holding only for a flat laminar plate).

When one axis (say $z$) is already a principal axis ($I_{xz} = I_{yz} = 0$), the problem reduces to a 2D Mohr's-circle rotation in the $x$-$y$ plane. Rotating the $x$-$y$ axes counterclockwise by angle $\theta_p$ aligns them with the in-plane principal axes *(Beer & Johnston Sec. 18.2; Greenwood Sec. 8-2)*:

$$\tan(2\theta_p) = \frac{-2 I_{xy}}{I_{xx} - I_{yy}}, \qquad I_{1,2} = \frac{I_{xx} + I_{yy}}{2} \pm \sqrt{\left(\frac{I_{xx} - I_{yy}}{2}\right)^2 + I_{xy}^2}$$

![[gyro-01-inertia-tensor-principal-axes.webp|480]]
*Left: 3D bent-rod assembly OABC rotating about the $z$-axis showing misalignment between $\boldsymbol{\omega}$ and $\mathbf{H}_O$ (Example 1). Right: Inertia ellipse ($r = 1/\sqrt{I}$) rotated by $\theta_p = 26.6^\circ$ to its principal axes (Example 2). Basis: Hibbeler Sec. 21.1–21.3; Beer & Johnston Sec. 18.2.*

> [!example] Worked Example 1. 3D inertia tensor, angular momentum, and kinetic energy of a bent rod (Hibbeler Sec. 21.1–21.3)
> A rigid bent rod $OABC$ is pivoted at the origin $O$ and consists of three uniform slender segments welded at right angles: $OA$ ($m_1 = 2.0\ \text{kg}$, $L_1 = 0.60\ \text{m}$) lies along $+x$ from $(0,0,0)$ to $(0.60,0,0)\ \text{m}$; $AB$ ($m_2 = 2.0\ \text{kg}$, $L_2 = 0.60\ \text{m}$) runs parallel to $+y$ from $(0.60,0,0)$ to $(0.60,0.60,0)\ \text{m}$; and $BC$ ($m_3 = 1.5\ \text{kg}$, $L_3 = 0.40\ \text{m}$) runs parallel to $+z$ from $(0.60,0.60,0)$ to $(0.60,0.60,0.40)\ \text{m}$. The assembly rotates about the fixed $z$-axis at $\boldsymbol{\omega} = 10\mathbf{k}\ \text{rad/s}$. Determine (a) the inertia tensor $[I_O]$, (b) the angular momentum $\mathbf{H}_O$ and its angle with $\boldsymbol{\omega}$, and (c) the kinetic energy $T$.
>
> **Basis:** Slender-rod approximation (zero inertia about a segment's own axis; centroidal transverse inertia $\frac{1}{12}mL^2$); Hibbeler negative off-diagonal inertia convention.
>
> **Step 1. Segment 1 ($OA$, centroid at $d_1 = (0.30, 0, 0)\ \text{m}$):**
> $$I_{1,xx} = 0, \qquad I_{1,yy} = I_{1,zz} = \frac{1}{3}(2.0\ \text{kg})(0.60\ \text{m})^2 = 0.2400\ \text{kg}\cdot\text{m}^2$$
> $$I_{1,xy} = I_{1,xz} = I_{1,yz} = 0$$
>
> **Step 2. Segment 2 ($AB$, centroid at $d_2 = (0.60, 0.30, 0)\ \text{m}$):**
> $$I_{2,xx} = \frac{1}{12}(2.0\ \text{kg})(0.60\ \text{m})^2 + (2.0\ \text{kg})(0.30\ \text{m})^2 = 0.0600 + 0.1800 = 0.2400\ \text{kg}\cdot\text{m}^2$$
> $$I_{2,yy} = 0 + (2.0\ \text{kg})(0.60\ \text{m})^2 = 0.7200\ \text{kg}\cdot\text{m}^2$$
> $$I_{2,zz} = \frac{1}{12}(2.0\ \text{kg})(0.60\ \text{m})^2 + (2.0\ \text{kg})\left[(0.60\ \text{m})^2 + (0.30\ \text{m})^2\right] = 0.0600 + 0.9000 = 0.9600\ \text{kg}\cdot\text{m}^2$$
> $$I_{2,xy} = (2.0\ \text{kg})(0.60\ \text{m})(0.30\ \text{m}) = 0.3600\ \text{kg}\cdot\text{m}^2, \qquad I_{2,xz} = I_{2,yz} = 0$$
>
> **Step 3. Segment 3 ($BC$, centroid at $d_3 = (0.60, 0.60, 0.20)\ \text{m}$):**
> $$I_{3,xx} = I_{3,yy} = \frac{1}{12}(1.5\ \text{kg})(0.40\ \text{m})^2 + (1.5\ \text{kg})\left[(0.60\ \text{m})^2 + (0.20\ \text{m})^2\right] = 0.0200 + 0.6000 = 0.6200\ \text{kg}\cdot\text{m}^2$$
> $$I_{3,zz} = 0 + (1.5\ \text{kg})\left[(0.60\ \text{m})^2 + (0.60\ \text{m})^2\right] = 1.0800\ \text{kg}\cdot\text{m}^2$$
> $$I_{3,xy} = (1.5\ \text{kg})(0.60\ \text{m})(0.60\ \text{m}) = 0.5400\ \text{kg}\cdot\text{m}^2$$
> $$I_{3,xz} = I_{3,yz} = (1.5\ \text{kg})(0.60\ \text{m})(0.20\ \text{m}) = 0.1800\ \text{kg}\cdot\text{m}^2$$
>
> **Step 4. Part (a) Summed inertia tensor $[I_O]$:**
> $$I_{xx} = 0 + 0.2400 + 0.6200 = 0.8600\ \text{kg}\cdot\text{m}^2, \qquad I_{yy} = 0.2400 + 0.7200 + 0.6200 = 1.5800\ \text{kg}\cdot\text{m}^2$$
> $$I_{zz} = 0.2400 + 0.9600 + 1.0800 = 2.2800\ \text{kg}\cdot\text{m}^2, \qquad I_{xy} = 0.9000\ \text{kg}\cdot\text{m}^2, \qquad I_{xz} = I_{yz} = 0.1800\ \text{kg}\cdot\text{m}^2$$
> $$[I_O] = \begin{bmatrix} 0.86 & -0.90 & -0.18 \\ -0.90 & 1.58 & -0.18 \\ -0.18 & -0.18 & 2.28 \end{bmatrix}\ \text{kg}\cdot\text{m}^2$$
>
> **Step 5. Part (b) Angular momentum $\mathbf{H}_O$ and misalignment angle $\gamma$:**
> $$\mathbf{H}_O = [I_O]\begin{bmatrix} 0 \\ 0 \\ 10\ \text{rad/s} \end{bmatrix} = (-1.80\mathbf{i} - 1.80\mathbf{j} + 22.80\mathbf{k})\ \text{kg}\cdot\text{m}^2\text{/s}$$
> $$|\mathbf{H}_O| = \sqrt{(-1.80)^2 + (-1.80)^2 + (22.80)^2} = 22.94\ \text{kg}\cdot\text{m}^2\text{/s}$$
> $$\cos\gamma = \frac{\boldsymbol{\omega}\cdot\mathbf{H}_O}{|\boldsymbol{\omega}|\,|\mathbf{H}_O|} = \frac{(10)(22.80)}{(10)(22.942)} = 0.99382 \implies \gamma = 6.37^\circ$$
>
> **Step 6. Part (c) Kinetic energy $T$:**
> $$T = \frac{1}{2}\boldsymbol{\omega}\cdot\mathbf{H}_O = \frac{1}{2}(10\ \text{rad/s})(22.80\ \text{kg}\cdot\text{m}^2\text{/s}) = 114.0\ \text{J}$$
>
> > [!success] Answer
> > (a) $I_{xx} = 0.86$, $I_{yy} = 1.58$, $I_{zz} = 2.28$, $I_{xy} = 0.90$, $I_{xz} = I_{yz} = 0.18\ \text{kg}\cdot\text{m}^2$; (b) $\mathbf{H}_O = (-1.80\mathbf{i} - 1.80\mathbf{j} + 22.80\mathbf{k})\ \text{kg}\cdot\text{m}^2\text{/s}$ tilted $6.37^\circ$ from $\boldsymbol{\omega}$; (c) $T = 114.0\ \text{J}$.

> [!example] Worked Example 2. Principal moments and principal axes of an asymmetric bracket (Beer & Johnston Sec. 18.2)
> A machined bracket has centroidal inertia tensor components $I_{xx} = 0.50\ \text{kg}\cdot\text{m}^2$, $I_{yy} = 0.80\ \text{kg}\cdot\text{m}^2$, $I_{zz} = 1.10\ \text{kg}\cdot\text{m}^2$, $I_{xy} = 0.20\ \text{kg}\cdot\text{m}^2$, and $I_{xz} = I_{yz} = 0$. Determine its three principal moments of inertia $I_1, I_2, I_3$ and the counterclockwise rotation angle $\theta_p$ of the minimum principal axis from the $+x$ axis.
>
> **Basis:** Because $I_{xz} = I_{yz} = 0$, the $z$-axis is already a principal axis ($I_3 = I_{zz}$). This reduces the rest to a $2 \times 2$ eigenvalue problem in the $x$-$y$ plane.
>
> **Step 1. In-plane principal moments via the characteristic equation:**
> $$\det\begin{bmatrix} 0.50 - I & -0.20 \\ -0.20 & 0.80 - I \end{bmatrix} = (0.50 - I)(0.80 - I) - (-0.20)^2 = I^2 - 1.30 I + 0.36 = 0$$
> $$I_{1,2} = \frac{1.30 \pm \sqrt{1.30^2 - 4(0.36)}}{2} = \frac{1.30 \pm \sqrt{0.25}}{2} = 0.65 \pm 0.25$$
> $$I_1 = 0.40\ \text{kg}\cdot\text{m}^2, \qquad I_2 = 0.90\ \text{kg}\cdot\text{m}^2, \qquad I_3 = 1.10\ \text{kg}\cdot\text{m}^2$$
>
> **Step 2. Principal axis orientation $\theta_p$ for $I_1 = 0.40\ \text{kg}\cdot\text{m}^2$:**
> $$\tan(2\theta_p) = \frac{-2 I_{xy}}{I_{xx} - I_{yy}} = \frac{-2(0.20\ \text{kg}\cdot\text{m}^2)}{0.50\ \text{kg}\cdot\text{m}^2 - 0.80\ \text{kg}\cdot\text{m}^2} = \frac{-0.40}{-0.30} = +1.3333$$
> $$2\theta_p = 53.13^\circ \implies \theta_p = 26.57^\circ$$
>
> **Step 3. Verify which eigenvalue belongs to $\theta_p = 26.57^\circ$:**
> Substituting $I_1 = 0.40$ into $(0.50 - I_1)e_x - 0.20 e_y = 0$ gives $0.10 e_x = 0.20 e_y$, so $e_y / e_x = 0.500 = \tan(26.57^\circ)$. Thus Axis 1 ($I_1 = 0.40\ \text{kg}\cdot\text{m}^2$) lies $26.57^\circ$ counterclockwise from $+x$, and Axis 2 ($I_2 = 0.90\ \text{kg}\cdot\text{m}^2$) lies $116.57^\circ$ from $+x$. Triangle-inequality check: $I_1 + I_2 = 1.30 \ge I_3 = 1.10$.
>
> > [!success] Answer
> > Principal moments $I_1 = 0.40\ \text{kg}\cdot\text{m}^2$ at $\theta_p = 26.6^\circ$ CCW from $+x$, $I_2 = 0.90\ \text{kg}\cdot\text{m}^2$ at $116.6^\circ$, and $I_3 = 1.10\ \text{kg}\cdot\text{m}^2$ along $z$.

---

## 2. General Euler equations of motion and rotating-frame formulations

### 2.1 Deriving Euler's equations in body-fixed and rotating frames

Newton's rotational law $\sum \mathbf{M}_G = \dot{\mathbf{H}}_G$ looks deceptively compact in an inertial $X$-$Y$-$Z$ frame, yet it is almost never solved directly in inertial coordinates. As a rigid body tumbles in 3D, its inertia matrix $[I_G(t)]$ expressed in space-fixed axes changes at every instant. Locking the $x$-$y$-$z$ axes to the rotating body (so $\boldsymbol{\Omega} = \boldsymbol{\omega}$) freezes every entry of $[I_G]$ to a constant, at the price of adding the transport-theorem cross product $\boldsymbol{\Omega} \times \mathbf{H}_G$ *(Hibbeler Sec. 21.4; Meriam & Kraige Sec. 7/9)*:

$$\sum \mathbf{M}_G = \dot{\mathbf{H}}_G = (\dot{\mathbf{H}}_G)_{xyz} + \boldsymbol{\Omega} \times \mathbf{H}_G$$

Three distinct specializations cover every engineering problem:

1. **Body-fixed principal axes ($\boldsymbol{\Omega} = \boldsymbol{\omega}$, $I_{xy} = I_{xz} = I_{yz} = 0$):** Substituting $\mathbf{H}_G = I_x\omega_x\mathbf{i} + I_y\omega_y\mathbf{j} + I_z\omega_z\mathbf{k}$ yields the classical **Euler Equations of Motion** *(Hibbeler Sec. 21.4; Beer & Johnston Sec. 18.6)*:

$$\sum M_x = I_x \dot{\omega}_x - (I_y - I_z)\omega_y\omega_z$$

$$\sum M_y = I_y \dot{\omega}_y - (I_z - I_x)\omega_z\omega_x$$

$$\sum M_z = I_z \dot{\omega}_z - (I_x - I_y)\omega_x\omega_y$$

2. **Body-fixed non-principal axes ($\boldsymbol{\Omega} = \boldsymbol{\omega}$, nonzero products of inertia):** Often a rotor is bolted to a shaft whose axis ($z$) is *not* a principal axis. When the shaft rotates solely about $z$ with $\boldsymbol{\omega} = \omega_z\mathbf{k}$ and $\dot{\boldsymbol{\omega}} = \alpha_z\mathbf{k}$, then $\mathbf{H}_G = -I_{xz}\omega_z\mathbf{i} - I_{yz}\omega_z\mathbf{j} + I_{zz}\omega_z\mathbf{k}$, and $\sum \mathbf{M}_G = (\dot{\mathbf{H}}_G)_{xyz} + \boldsymbol{\omega} \times \mathbf{H}_G$ gives *(Hibbeler Sec. 21.4; Beer & Johnston Sec. 18.8)*:

$$\sum M_x = -I_{xz}\alpha_z + I_{yz}\omega_z^2$$

$$\sum M_y = -I_{yz}\alpha_z - I_{xz}\omega_z^2$$

$$\sum M_z = I_{zz}\alpha_z$$

3. **Modified Euler equations for an axisymmetric body in a rotating frame ($\boldsymbol{\Omega} \ne \boldsymbol{\omega}$):** If a rotor is symmetric about its spin axis $z$ ($I_x = I_y = I_t$ and $I_z = I_s$), its inertia matrix stays constant even when the $x$-$y$-$z$ frame does *not* spin with the rotor, as long as the $z$-axis tracks the rotor's symmetry axis (for instance, a gyroscope gimbal frame). With $\mathbf{H}_G = I_t\omega_x\mathbf{i} + I_t\omega_y\mathbf{j} + I_s\omega_z\mathbf{k}$ and frame rate $\boldsymbol{\Omega} = (\Omega_x, \Omega_y, \Omega_z)$ *(Hibbeler Sec. 21.4; Meriam & Kraige Sec. 7/9)*:

$$\sum M_x = I_t \dot{\omega}_x - I_t \Omega_z \omega_y + I_s \Omega_y \omega_z$$

$$\sum M_y = I_t \dot{\omega}_y - I_s \Omega_x \omega_z + I_t \Omega_z \omega_x$$

$$\sum M_z = I_s \dot{\omega}_z - I_t (\Omega_y \omega_x - \Omega_x \omega_y)$$

> [!tip] Quick fact
> For an axisymmetric rotor in a gimbal frame where $\Omega_x = \omega_x$ and $\Omega_y = \omega_y$ (frame tilts with the spin axis, while the rotor spins freely at $\omega_s = \omega_z - \Omega_z$), the $z$-equation simplifies immediately to $\sum M_z = I_s\dot{\omega}_z$. If the spin bearing is frictionless ($\sum M_z = 0$), total axial spin $\omega_z$ stays strictly constant. *(Hibbeler Sec. 21.4)*

### 2.2 Dynamic unbalance and two-plane rotor balancing

In Section 6.2 of [[Rotation & rigid-body dynamics]], a skewed rod welded at its midpoint produced a rotating dynamic couple $|M_y| = |I_{xz}|\omega^2$ despite having $G$ on the shaft axis. In real turbines, compressors, and crankshafts, unbalance arises from multiple eccentric masses $m_i$ at radial offsets $\mathbf{r}_i$ and axial stations $z_i$ along the rotor.

To eliminate **both** the net rotating radial force and the net rotating couple at the bearings at every operating speed $\omega$, two conditions must hold simultaneously *(Beer & Johnston Sec. 18.8; Meriam & Kraige Sec. 7/9)*:

1. **Static balance (zero net radial centrifugal force, $G$ on the $z$-axis):**
$$\sum m_i \mathbf{r}_i = \mathbf{0}$$

2. **Couple balance (zero products of inertia $I_{xz} = I_{yz} = 0$):**
$$\sum m_i z_i \mathbf{r}_i = \mathbf{0}$$

Because a single correction plane can adjust only one vector $\mathbf{U}_A = m_A \mathbf{r}_A$, **any rigid rotor of finite axial length requires at least two correction planes** (Plane $A$ at $z = 0$ and Plane $B$ at $z = z_B$) to achieve full dynamic balance. Taking moments about Plane $A$ eliminates $\mathbf{U}_A$ and solves directly for $\mathbf{U}_B = m_B \mathbf{r}_B$; substituting $\mathbf{U}_B$ back into the force sum solves for $\mathbf{U}_A$. Because $\omega^2$ factors out of both equations, a rigid rotor balanced dynamically at one speed stays balanced at all speeds below its first flexural critical speed.

![[gyro-02-euler-equations-rotor-balancing.webp|480]]
*Left: Skewed thin disk ($\beta = 15^\circ$) accelerating on a vertical shaft with rotating dynamic bearing reactions $A_x$ and $B_x$ (Example 3). Right: Unbalance vector diagram ($\mathbf{U} = m\mathbf{r}$ in $\text{g}\cdot\text{m}$) for two-plane dynamic balancing in Planes A and B (Example 4). Basis: Hibbeler Sec. 21.4; Beer & Johnston Sec. 18.8.*

> [!example] Worked Example 3. Dynamic bearing reactions and drive torque on an accelerating skewed disk (Hibbeler Sec. 21.4)
> A uniform thin circular disk ($m = 12\ \text{kg}$, radius $r = 0.25\ \text{m}$) is mounted at its center $G$ onto a vertical shaft ($z$-axis) with its axis of symmetry $\mathbf{n}$ tilted $\beta = 15^\circ$ from $+z$ toward $+x$ in the $x$-$z$ plane. Bearings $A$ ($z = -0.30\ \text{m}$) and $B$ ($z = +0.30\ \text{m}$) support the shaft with spacing $d = 0.60\ \text{m}$. At the instant shown, the shaft rotates at $\omega_z = 20\ \text{rad/s}$ and accelerates at $\alpha_z = 8.0\ \text{rad/s}^2$. Neglecting gravity, determine (a) the required shaft drive torque $M_z$ and (b) the horizontal dynamic reaction components $B_x$, $B_y$, and resultant $|R_B|$ at upper bearing $B$.
>
> **Basis:** Rotating shaft frame $(x, y, z)$ with disk symmetry normal $\mathbf{n} = \sin\beta\,\mathbf{i} + \cos\beta\,\mathbf{k}$; $y$-axis lies in the disk plane so $I_{xy} = I_{yz} = 0$; thin disk principal inertias $I_s = \frac{1}{2}mr^2$ and $I_t = \frac{1}{4}mr^2$.
>
> **Step 1. Disk principal inertias and transformed shaft-frame inertia components:**
> $$I_s = \frac{1}{2}(12\ \text{kg})(0.25\ \text{m})^2 = 0.3750\ \text{kg}\cdot\text{m}^2, \qquad I_t = \frac{1}{4}(12\ \text{kg})(0.25\ \text{m})^2 = 0.1875\ \text{kg}\cdot\text{m}^2$$
> $$I_{zz} = I_s\cos^2 15^\circ + I_t\sin^2 15^\circ = (0.3750)(0.93301) + (0.1875)(0.06699) = 0.36244\ \text{kg}\cdot\text{m}^2$$
> A point on the disk lies at $x = u\cos\beta$ and $z = -u\sin\beta$, giving $I_{xz} = \int xz\,dm = -I_t\sin\beta\cos\beta$:
> $$I_{xz} = -(0.1875\ \text{kg}\cdot\text{m}^2)\sin 15^\circ\cos 15^\circ = -(0.1875)(0.25000) = -0.04688\ \text{kg}\cdot\text{m}^2$$
>
> **Step 2. Part (a) Required drive torque $M_z$ and dynamic couples $M_x, M_y$:**
> $$M_z = I_{zz}\alpha_z = (0.36244\ \text{kg}\cdot\text{m}^2)(8.0\ \text{rad/s}^2) = 2.900\ \text{N}\cdot\text{m}$$
> $$M_x = -I_{xz}\alpha_z = -(-0.04688\ \text{kg}\cdot\text{m}^2)(8.0\ \text{rad/s}^2) = +0.3750\ \text{N}\cdot\text{m}$$
> $$M_y = -I_{xz}\omega_z^2 = -(-0.04688\ \text{kg}\cdot\text{m}^2)(20\ \text{rad/s})^2 = +18.75\ \text{N}\cdot\text{m}$$
>
> **Step 3. Part (b) Bearing $B$ horizontal dynamic reactions:**
> Because $G$ lies on the shaft axis ($\mathbf{a}_G = \mathbf{0}$), $\mathbf{R}_A = -\mathbf{R}_B$. Summing moments about $G$ gives $M_x = -d\,B_y$ and $M_y = +d\,B_x$:
> $$B_x = \frac{M_y}{d} = \frac{+18.75\ \text{N}\cdot\text{m}}{0.60\ \text{m}} = +31.25\ \text{N}$$
> $$B_y = -\frac{M_x}{d} = -\frac{+0.3750\ \text{N}\cdot\text{m}}{0.60\ \text{m}} = -0.625\ \text{N}$$
> $$|R_B| = \sqrt{(31.25\ \text{N})^2 + (-0.625\ \text{N})^2} = 31.26\ \text{N}$$
> Note that the $\omega_z^2$ centrifugal couple ($18.75\ \text{N}\cdot\text{m}$) dominates the $\alpha_z$ angular-acceleration couple ($0.375\ \text{N}\cdot\text{m}$) by a factor of $50$.
>
> > [!success] Answer
> > (a) $M_z = 2.90\ \text{N}\cdot\text{m}$; (b) $B_x = +31.3\ \text{N}$, $B_y = -0.625\ \text{N}$, resultant $|R_B| = 31.3\ \text{N}$ (with $\mathbf{R}_A = -\mathbf{R}_B$).

> [!example] Worked Example 4. Two-plane dynamic balancing of an industrial rotor (Beer & Johnston Sec. 18.8)
> A high-speed rotor carries two known unbalance masses: $m_1 = 0.20\ \text{kg}$ at radius $r_1 = 0.15\ \text{m}$, phase angle $\theta_1 = 0^\circ$, and axial position $z_1 = 0.20\ \text{m}$; and $m_2 = 0.30\ \text{kg}$ at $r_2 = 0.12\ \text{m}$, $\theta_2 = 90^\circ$, and $z_2 = 0.50\ \text{m}$. Correction masses $m_A$ and $m_B$ will be bolted at radius $r_c = 0.20\ \text{m}$ in Plane $A$ ($z_A = 0$) and Plane $B$ ($z_B = 0.80\ \text{m}$). Find the required mass and angular location of $m_A$ and $m_B$ for complete dynamic balance.
>
> **Basis:** Rigid rotor; unbalance vector $\mathbf{U}_i = m_i\mathbf{r}_i$ in $\text{kg}\cdot\text{m}$ resolved into shaft-fixed $x$ ($0^\circ$) and $y$ ($90^\circ$) axes.
>
> **Step 1. Known unbalance vectors $\mathbf{U}_1$ and $\mathbf{U}_2$:**
> $$\mathbf{U}_1 = (0.20\ \text{kg})(0.15\ \text{m})(\cos 0^\circ\,\mathbf{i} + \sin 0^\circ\,\mathbf{j}) = (0.0300\,\mathbf{i})\ \text{kg}\cdot\text{m}$$
> $$\mathbf{U}_2 = (0.30\ \text{kg})(0.12\ \text{m})(\cos 90^\circ\,\mathbf{i} + \sin 90^\circ\,\mathbf{j}) = (0.0360\,\mathbf{j})\ \text{kg}\cdot\text{m}$$
>
> **Step 2. Couple balance about Plane $A$ ($z_A = 0$) to solve for $\mathbf{U}_B$:**
> $$\mathbf{U}_B z_B + \mathbf{U}_1 z_1 + \mathbf{U}_2 z_2 = \mathbf{0}$$
> $$\mathbf{U}_B = -\frac{(0.0300\,\mathbf{i}\ \text{kg}\cdot\text{m})(0.20\ \text{m}) + (0.0360\,\mathbf{j}\ \text{kg}\cdot\text{m})(0.50\ \text{m})}{0.80\ \text{m}} = (-0.00750\,\mathbf{i} - 0.02250\,\mathbf{j})\ \text{kg}\cdot\text{m}$$
> $$|\mathbf{U}_B| = \sqrt{(-0.00750)^2 + (-0.02250)^2} = 0.02372\ \text{kg}\cdot\text{m}$$
> $$m_B = \frac{|\mathbf{U}_B|}{r_c} = \frac{0.02372\ \text{kg}\cdot\text{m}}{0.20\ \text{m}} = 0.1186\ \text{kg}, \qquad \theta_B = \text{atan2}(-0.02250, -0.00750) = 251.6^\circ$$
>
> **Step 3. Force (static) balance to solve for $\mathbf{U}_A$:**
> $$\mathbf{U}_A = -(\mathbf{U}_1 + \mathbf{U}_2 + \mathbf{U}_B) = -\left[(0.0300 - 0.00750)\mathbf{i} + (0.0360 - 0.02250)\mathbf{j}\right] = (-0.02250\,\mathbf{i} - 0.01350\,\mathbf{j})\ \text{kg}\cdot\text{m}$$
> $$|\mathbf{U}_A| = \sqrt{(-0.02250)^2 + (-0.01350)^2} = 0.02624\ \text{kg}\cdot\text{m}$$
> $$m_A = \frac{|\mathbf{U}_A|}{r_c} = \frac{0.02624\ \text{kg}\cdot\text{m}}{0.20\ \text{m}} = 0.1312\ \text{kg}, \qquad \theta_A = \text{atan2}(-0.01350, -0.02250) = 211.0^\circ$$
>
> > [!success] Answer
> > Plane $A$: $m_A = 0.131\ \text{kg}$ at $\theta_A = 211.0^\circ$; Plane $B$: $m_B = 0.119\ \text{kg}$ at $\theta_B = 251.6^\circ$ (both at $r_c = 0.20\ \text{m}$).

---

## 3. Euler angles (Z-x-z) and 3D gyroscope kinematics

### 3.1 Physical picture of a gimbaled gyroscope and the 3-1-3 sequence

A mechanical gyroscope consists of a symmetric rotor mounted inside two concentric gimbal rings that allow its spin axis $z$ to point in any 3D direction while its center $O$ stays fixed. Describing its orientation requires three independent angles, because a rigid body with one fixed point has three rotational degrees of freedom. The classical **3-1-3 ($Z$-$x$-$z$) Euler angles** $(\psi, \theta, \phi)$ map directly onto the three physical gimbal motions *(Hibbeler Sec. 21.5; Beer & Johnston Sec. 18.9; Goldstein Sec. 4.4)*[^euler-angle-seq]. The three angles are:

1. **Precession ($\psi$):** Rotate the outer gimbal by angle $\psi$ about the space-fixed vertical $Z$-axis. This rotates the horizontal $X$-axis to the **line of nodes** $x$.
2. **Nutation ($\theta$):** Tilt the inner gimbal by angle $\theta$ about the line of nodes $x$. This tilts the vertical $Z$-axis away from vertical to the rotor's **spin axis** $z$, while lifting the intermediate horizontal axis to $y$.
3. **Spin ($\phi$):** Spin the rotor itself by angle $\phi$ about its symmetry axis $z$.

> [!info] Line of nodes and nodal frame
> The **line of nodes** ($x$-axis) is the instantaneous intersection line between the space-fixed horizontal $X$-$Y$ plane and the rotor's equatorial plane perpendicular to $z$. The **nodal frame** $(x, y, z)$ rotates with precession $\dot{\psi}$ and nutation $\dot{\theta}$, but does *not* spin with $\dot{\phi}$.
>
> Because an axisymmetric rotor looks identical at every spin angle $\phi$, its inertia tensor remains diagonal and constant in the nodal frame: $[I_O] = \text{diag}(I_t, I_t, I_s)$.
>
> *(Beer & Johnston Sec. 18.9; Greenwood Sec. 8-4)*

### 3.2 Nodal-frame angular velocities and general gyroscope equations

Resolving the three Euler-rate vectors $\dot{\boldsymbol{\psi}}$ (along $Z$), $\dot{\boldsymbol{\theta}}$ (along $x$), and $\dot{\boldsymbol{\phi}}$ (along $z$) onto the right-handed nodal unit vectors $(\mathbf{i}, \mathbf{j}, \mathbf{k})$ gives the exact kinematics of any axisymmetric gyroscope *(Hibbeler Sec. 21.5; Beer & Johnston Sec. 18.9)*:

- **Nodal-frame angular velocity $\boldsymbol{\Omega}$** (precession + nutation only):
$$\boldsymbol{\Omega} = \dot{\theta}\,\mathbf{i} + (\dot{\psi}\sin\theta)\,\mathbf{j} + (\dot{\psi}\cos\theta)\,\mathbf{k}$$

- **Total body angular velocity $\boldsymbol{\omega}$** (precession + nutation + spin):
$$\boldsymbol{\omega} = \dot{\theta}\,\mathbf{i} + (\dot{\psi}\sin\theta)\,\mathbf{j} + (\dot{\psi}\cos\theta + \dot{\phi})\,\mathbf{k}$$

- **Angular momentum $\mathbf{H}_O$ about fixed pivot $O$** (with transverse inertia $I_t = I_{Ox} = I_{Oy}$ and axial spin inertia $I_s = I_{Oz}$):
$$\mathbf{H}_O = I_t\dot{\theta}\,\mathbf{i} + I_t(\dot{\psi}\sin\theta)\,\mathbf{j} + I_s(\dot{\psi}\cos\theta + \dot{\phi})\,\mathbf{k}$$

Substituting $\boldsymbol{\Omega}$ and $\mathbf{H}_O$ into the modified Euler equations of Section 2.1 ($\sum \mathbf{M}_O = (\dot{\mathbf{H}}_O)_{xyz} + \boldsymbol{\Omega} \times \mathbf{H}_O$) yields the **general equations of motion of a gyroscope** in nodal coordinates *(Hibbeler Sec. 21.5; Beer & Johnston Sec. 18.9)*:

$$\sum M_x = I_t(\ddot{\theta} - \dot{\psi}^2\sin\theta\cos\theta) + I_s\dot{\psi}\sin\theta\,(\dot{\psi}\cos\theta + \dot{\phi})$$

$$\sum M_y = I_t(\ddot{\psi}\sin\theta + 2\dot{\psi}\dot{\theta}\cos\theta) - I_s\dot{\theta}\,(\dot{\psi}\cos\theta + \dot{\phi})$$

$$\sum M_z = I_s\frac{d}{dt}(\dot{\psi}\cos\theta + \dot{\phi}) = I_s\dot{\omega}_z$$

> [!tip] Quick fact
> Watch the distinction between **relative spin rate** $\omega_s = \dot{\phi}$ (measured relative to the inner gimbal) and **total axial spin component** $\omega_z = \dot{\phi} + \dot{\psi}\cos\theta$. When $\theta \ne 90^\circ$, precession contributes a component $\dot{\psi}\cos\theta$ along the spin axis $z$. *(Hibbeler Sec. 21.5; Meriam & Kraige Sec. 7/11)*

![[gyro-03-euler-angles-gimbal-frame.webp|480]]
*3-1-3 ($Z$-$x$-$z$) Euler angles showing precession $\psi$ about fixed $Z$, nutation $\theta$ about the line of nodes $x$, spin $\phi$ about symmetry axis $z$, and the intermediate nodal axis $y$. Basis: Hibbeler Sec. 21.5; Beer & Johnston Sec. 18.9.*

> [!example] Worked Example 5. Complete nodal-frame moments for a nutating gyroscope (Hibbeler Sec. 21.5)
> An axisymmetric gyroscope rotor ($I_s = 0.080\ \text{kg}\cdot\text{m}^2$, $I_t = 0.050\ \text{kg}\cdot\text{m}^2$ about its fixed center $O$) is driven by gimbal motors so that at the instant $\theta = 30^\circ$, its Euler rates are held constant at $\dot{\psi} = 4.0\ \text{rad/s}$, $\dot{\theta} = 2.0\ \text{rad/s}$, and $\dot{\phi} = 40.0\ \text{rad/s}$ ($\ddot{\psi} = \ddot{\theta} = \ddot{\phi} = 0$). Compute (a) $\boldsymbol{\Omega}$, $\boldsymbol{\omega}$, and $\mathbf{H}_O$ in nodal coordinates, and (b) the external moment vector $\mathbf{M}_O = (M_x, M_y, M_z)$ required from the gimbals at this instant.
>
> **Basis:** 3-1-3 nodal frame $(x, y, z)$ with $x$ along the line of nodes and $z$ along the spin axis; $\sin 30^\circ = 0.5000$, $\cos 30^\circ = 0.86603$.
>
> **Step 1. Part (a) Frame velocity $\boldsymbol{\Omega}$, body velocity $\boldsymbol{\omega}$, and angular momentum $\mathbf{H}_O$:**
> $$\boldsymbol{\Omega} = 2.0\,\mathbf{i} + (4.0\sin 30^\circ)\,\mathbf{j} + (4.0\cos 30^\circ)\,\mathbf{k} = (2.00\,\mathbf{i} + 2.00\,\mathbf{j} + 3.464\,\mathbf{k})\ \text{rad/s}$$
> $$\omega_z = \dot{\psi}\cos 30^\circ + \dot{\phi} = 3.464 + 40.0 = 43.464\ \text{rad/s}$$
> $$\boldsymbol{\omega} = (2.00\,\mathbf{i} + 2.00\,\mathbf{j} + 43.464\,\mathbf{k})\ \text{rad/s}$$
> $$\mathbf{H}_O = (0.050)(2.00)\mathbf{i} + (0.050)(2.00)\mathbf{j} + (0.080)(43.464)\mathbf{k} = (0.100\,\mathbf{i} + 0.100\,\mathbf{j} + 3.477\,\mathbf{k})\ \text{kg}\cdot\text{m}^2\text{/s}$$
>
> **Step 2. Part (b) External moments from the general gyroscope equations:**
> $$M_x = I_t(0 - \dot{\psi}^2\sin 30^\circ\cos 30^\circ) + I_s\dot{\psi}\sin 30^\circ\,\omega_z$$
> $$M_x = (0.050)(-16.0)(0.5000)(0.86603) + (0.080)(4.0)(0.5000)(43.464) = -0.3464 + 6.954 = +6.608\ \text{N}\cdot\text{m}$$
> $$M_y = I_t(0 + 2\dot{\psi}\dot{\theta}\cos 30^\circ) - I_s\dot{\theta}\omega_z$$
> $$M_y = (0.050)(2)(4.0)(2.0)(0.86603) - (0.080)(2.0)(43.464) = +0.6928 - 6.954 = -6.261\ \text{N}\cdot\text{m}$$
> Even though $\ddot{\psi} = \ddot{\phi} = 0$, the component $\dot{\psi}\cos\theta$ changes as $\theta$ increases at rate $\dot{\theta}$, so $M_z$ is nonzero:
> $$M_z = I_s(-\dot{\psi}\dot{\theta}\sin 30^\circ) = (0.080)(-4.0)(2.0)(0.5000) = -0.320\ \text{N}\cdot\text{m}$$
>
> > [!success] Answer
> > (a) $\boldsymbol{\omega} = (2.00\,\mathbf{i} + 2.00\,\mathbf{j} + 43.46\,\mathbf{k})\ \text{rad/s}$, $\mathbf{H}_O = (0.100\,\mathbf{i} + 0.100\,\mathbf{j} + 3.477\,\mathbf{k})\ \text{kg}\cdot\text{m}^2\text{/s}$; (b) $\mathbf{M}_O = (6.61\,\mathbf{i} - 6.26\,\mathbf{j} - 0.320\,\mathbf{k})\ \text{N}\cdot\text{m}$.

---

## 4. Steady precession and heavy-top stability

### 4.1 Exact steady precession of a heavy spinning top

A heavy spinning top rests on a fixed point $O$ with its mass center $G$ at distance $l$ along its spin axis $z$. Gravity pulls downward at $G$ with force $mg$, creating an external torque about $O$ purely along the horizontal line of nodes $x$:

$$M_x = m g l \sin\theta, \qquad M_y = 0, \qquad M_z = 0$$

When the top executes **steady precession**, its inclination angle $\theta$ stays constant ($\dot{\theta} = \ddot{\theta} = 0$), its precession rate stays constant ($\dot{\psi} = \Omega_p = \text{const}$), and its spin rate stays constant ($\dot{\phi} = \omega_s = \text{const}$). Substituting these conditions into the general gyroscope equations of Section 3.2 satisfies $M_y = 0$ and $M_z = 0$ identically. Only one exact algebraic condition remains from $M_x$ *(Hibbeler Sec. 21.5; Meriam & Kraige Sec. 7/11, p. 544; Beer & Johnston Sec. 18.10)*:

$$m g l \sin\theta = \Omega_p \sin\theta \left( I_s \omega_z - I_t \Omega_p \cos\theta \right)$$

where $I_t = I_{Ox} = I_{Oy} = \bar{I}_t + m l^2$ is the transverse inertia about the **pivot $O$** (not about $G$), and $\omega_z = \omega_s + \Omega_p\cos\theta$. Expanding $\omega_z$ gives the equivalent form in terms of relative spin $\omega_s$ already previewed in Section 6.3 of [[Rotation & rigid-body dynamics]]:

$$m g l = \Omega_p \left[ I_s\omega_s + (I_s - I_t)\Omega_p\cos\theta \right]$$

For any tilted top ($\sin\theta \ne 0$), dividing by $\sin\theta$ produces a **quadratic equation in $\Omega_p$** *(Beer & Johnston Sec. 18.10; Goldstein Sec. 5.7)*:

$$(I_t \cos\theta)\,\Omega_p^2 - (I_s \omega_z)\,\Omega_p + m g l = 0$$

Solving via the quadratic formula yields two distinct steady precession rates whenever the discriminant is non-negative:

$$\Omega_{p,\pm} = \frac{I_s \omega_z \pm \sqrt{I_s^2 \omega_z^2 - 4 I_t m g l \cos\theta}}{2 I_t \cos\theta}$$

- **Slow precession ($\Omega_{p,-}$):** The minus root is the familiar gentle circling seen in ordinary spinning tops. In the **high-spin limit** ($I_s^2 \omega_z^2 \gg 4 I_t m g l \cos\theta$), a binomial expansion reduces $\Omega_{p,-}$ to the textbook approximation $\Omega_p \approx \frac{m g l}{I_s \omega_z}$.
- **Fast precession ($\Omega_{p,+}$):** The plus root approaches $\Omega_{p,+} \approx \frac{I_s \omega_z}{I_t \cos\theta}$, where gravity becomes negligible and the top essentially executes torque-free precession (Section 5) driven by its own inertia.

> [!tip] Quick fact
> In the heavy-top steady precession formula, $I_t$ MUST be taken about the **fixed pivot $O$** ($I_t = \bar{I}_t + m l^2$), never about the mass center $G$. Using $\bar{I}_t$ instead of $I_O$ underestimates the critical spin speed and mispredicts both roots. *(Meriam & Kraige Sec. 7/11)*

### 4.2 Minimum spin speed and nutation paths

Real solutions for $\Omega_p$ exist only when the discriminant under the square root is non-negative. Setting $I_s^2 \omega_z^2 - 4 I_t m g l \cos\theta \ge 0$ gives the **minimum axial spin speed** required to sustain steady precession at tilt angle $\theta$ *(Goldstein Sec. 5.7; Greenwood Sec. 8-5)*:

$$\omega_{z,\min} = \frac{2\sqrt{I_t m g l \cos\theta}}{I_s}$$

Setting $\theta = 0$ ($\cos\theta = 1$) gives the famous stability criterion for a **sleeping top** spinning vertically upright:

$$\omega_{z,\text{sleep}} > \frac{2\sqrt{I_t m g l}}{I_s}$$

Below this threshold, an upright top is unstable and immediately falls into wide wobbling; above it, small lateral disturbances decay into tight nutation around the vertical axis.

When a spinning top is released with initial conditions that do *not* match either exact root $\Omega_{p,\pm}$, its tilt angle $\theta(t)$ oscillates periodically between two turning angles $\theta_1 \le \theta \le \theta_2$ while precessing. This up-and-down nodding is **nutation**, and depending on the initial precession push $\dot{\psi}_0$, the tip of the spin axis traces one of three patterns on the unit sphere *(Goldstein Sec. 5.7; Greenwood Sec. 8-5)*:

1. **Wavy (unidirectional) nutation:** $\dot{\psi}(t) > 0$ throughout the cycle; the axis nods smoothly between $\theta_1$ and $\theta_2$.
2. **Cusped nutation:** Occurs when a spinning top is released from rest ($\dot{\psi}_0 = 0$) at $\theta = \theta_1$. The top initially falls slightly under gravity, builds forward precession, and rises back to touch $\theta_1$ at sharp cusps where $\dot{\psi} = 0$.
3. **Looped nutation:** Occurs if the top is initially pushed *backward* against its natural precession direction ($\dot{\psi}_0 < 0$). The axis tip then traces small loops near the upper boundary $\theta_1$.

![[gyro-04-heavy-top-precession-nutation.webp|480]]
*Left: Exact slow and fast steady-precession roots $\Omega_{p,\pm}$ vs. total axial spin $\omega_z$ for a heavy top at $\theta = 30^\circ$, compared with the high-spin approximation and minimum spin threshold $\omega_{z,\min} = 87.4\ \text{rad/s}$ (Example 6). Right: Wavy, cusped, and looped nutation paths of the spin axis tip between turning bounds $\theta_1$ and $\theta_2$. Basis: Goldstein Sec. 5.7; Greenwood Sec. 8-5.*

> [!example] Worked Example 6. Slow vs. fast precession and sleeping-top threshold (Goldstein Sec. 5.7; Meriam & Kraige Sec. 7/11)
> A heavy symmetric top has mass $m = 0.60\ \text{kg}$, distance $l = 0.050\ \text{m}$ from pivot $O$ to mass center $G$, axial spin inertia $I_s = 4.0 \times 10^{-4}\ \text{kg}\cdot\text{m}^2$, and transverse inertia about pivot $O$ of $I_t = 1.2 \times 10^{-3}\ \text{kg}\cdot\text{m}^2$. The top spins with total axial angular velocity $\omega_z = 120\ \text{rad/s}$ at constant tilt angle $\theta = 30^\circ$. Determine (a) the exact slow and fast steady precession rates $\Omega_{p,-}$ and $\Omega_{p,+}$, (b) the percentage error of the high-spin approximation $\Omega_p \approx mgl/(I_s\omega_z)$, and (c) the minimum spin speeds for steady precession at $30^\circ$ and for a vertical sleeping top ($\theta = 0^\circ$).
>
> **Basis:** Frictionless fixed pivot $O$; $g = 9.81\ \text{m/s}^2$; $\cos 30^\circ = 0.86603$.
>
> **Step 1. Quadratic coefficients for $(I_t\cos\theta)\Omega_p^2 - (I_s\omega_z)\Omega_p + mgl = 0$:**
> $$A = I_t\cos 30^\circ = (1.2 \times 10^{-3}\ \text{kg}\cdot\text{m}^2)(0.86603) = 1.0392 \times 10^{-3}\ \text{kg}\cdot\text{m}^2$$
> $$B = -I_s\omega_z = -(4.0 \times 10^{-4}\ \text{kg}\cdot\text{m}^2)(120\ \text{rad/s}) = -0.04800\ \text{kg}\cdot\text{m}^2\text{/s}$$
> $$C = m g l = (0.60\ \text{kg})(9.81\ \text{m/s}^2)(0.050\ \text{m}) = 0.29430\ \text{N}\cdot\text{m}$$
> $$\Delta = B^2 - 4AC = (-0.04800)^2 - 4(1.0392 \times 10^{-3})(0.29430) = 2.3040 \times 10^{-3} - 1.2234 \times 10^{-3} = 1.0806 \times 10^{-3}$$
>
> **Step 2. Part (a) Exact slow and fast precession roots:**
> $$\Omega_{p,-} = \frac{0.04800 - \sqrt{1.0806 \times 10^{-3}}}{2(1.0392 \times 10^{-3})} = \frac{0.04800 - 0.032873}{2.0785 \times 10^{-3}} = 7.28\ \text{rad/s}$$
> $$\Omega_{p,+} = \frac{0.04800 + 0.032873}{2.0785 \times 10^{-3}} = 38.91\ \text{rad/s}$$
>
> **Step 3. Part (b) High-spin approximation and percentage error:**
> $$\Omega_{p,\text{approx}} = \frac{m g l}{I_s \omega_z} = \frac{0.29430\ \text{N}\cdot\text{m}}{(4.0 \times 10^{-4}\ \text{kg}\cdot\text{m}^2)(120\ \text{rad/s})} = 6.13\ \text{rad/s}$$
> $$\text{Error} = \frac{6.131 - 7.278}{7.278} \times 100\% = -15.8\%$$
> Because $\omega_z = 120\ \text{rad/s}$ is only $37\%$ above the minimum threshold, dropping the $I_t\Omega_p^2\cos\theta$ term underestimates slow precession by nearly $16\%$.
>
> **Step 4. Part (c) Minimum spin thresholds:**
> $$\omega_{z,\min}(30^\circ) = \frac{2\sqrt{(1.2 \times 10^{-3})(0.29430)(0.86603)}}{4.0 \times 10^{-4}} = 87.4\ \text{rad/s}\quad (835\ \text{rpm})$$
> $$\omega_{z,\text{sleep}}(0^\circ) = \frac{2\sqrt{(1.2 \times 10^{-3})(0.29430)}}{4.0 \times 10^{-4}} = 94.0\ \text{rad/s}\quad (897\ \text{rpm})$$
>
> > [!success] Answer
> > (a) $\Omega_{p,-} = 7.28\ \text{rad/s}$ (slow) and $\Omega_{p,+} = 38.9\ \text{rad/s}$ (fast); (b) high-spin approximation gives $6.13\ \text{rad/s}$ ($-15.8\%$ error); (c) $\omega_{z,\min}(30^\circ) = 87.4\ \text{rad/s}$ ($835\ \text{rpm}$) and $\omega_{z,\text{sleep}} = 94.0\ \text{rad/s}$ ($897\ \text{rpm}$).

---

## 5. Torque-free motion and the Intermediate Axis Theorem

### 5.1 Axisymmetric torque-free precession: oblate vs. prolate bodies

A spin-stabilized spacecraft in orbit, a thrown American football, or a tossed coin in midair experiences zero external moment about its mass center ($\sum \mathbf{M}_G = \mathbf{0}$). Consequently, **its angular momentum vector $\mathbf{H}_G$ is strictly constant in both magnitude and inertial direction**, and its rotational kinetic energy $T$ stays constant as well *(Hibbeler Sec. 21.6; Beer & Johnston Sec. 18.11)*. Yet unless the body spins strictly along a principal axis, its symmetry axis $z$ still wobbles around the fixed line of $\mathbf{H}_G$.

Setting $\sum \mathbf{M}_G = \mathbf{0}$ in the body-fixed principal Euler equations for an axisymmetric body ($I_x = I_y = I_t$, $I_z = I_s$) gives:

$$I_s \dot{\omega}_z = 0 \implies \omega_z = \text{const}$$

$$I_t \dot{\omega}_x + (I_s - I_t)\omega_z \omega_y = 0, \qquad I_t \dot{\omega}_y - (I_s - I_t)\omega_z \omega_x = 0$$

These two coupled linear ODEs describe circular harmonic oscillation of the transverse angular velocity $\boldsymbol{\omega}_t = \omega_x\mathbf{i} + \omega_y\mathbf{j}$ around the body's $z$-axis at constant **body-frame precession frequency** $\omega_p$ *(Goldstein Sec. 5.6; Greenwood Sec. 8-4)*:

$$\omega_p = \frac{I_s - I_t}{I_t}\,\omega_z$$

Aligning the space-fixed $Z$-axis along the constant vector $\mathbf{H}_G$ lets us read off the inertial motion directly from Section 3.2 with $M_x = M_y = M_z = 0$ and constant nutation angle $\theta$ (angle between $z$ and $\mathbf{H}_G$) *(Hibbeler Sec. 21.6; Beer & Johnston Sec. 18.11)*:

- **Relation between nutation angle $\theta$ (between $z$ and $\mathbf{H}_G$) and angle $\beta$ (between $z$ and $\boldsymbol{\omega}$):**
$$\tan\theta = \frac{H_t}{H_z} = \frac{I_t\omega_t}{I_s\omega_z} = \frac{I_t}{I_s}\tan\beta$$

- **Inertial precession rate $\dot{\psi}$ of the symmetry axis $z$ around fixed $\mathbf{H}_G$:**
$$\dot{\psi} = \frac{H_G}{I_t} = \frac{I_s \omega_z}{I_t \cos\theta}$$

- **Body spin rate $\dot{\phi}$ relative to the nodal plane:**
$$\dot{\phi} = \omega_z - \dot{\psi}\cos\theta = -\left(\frac{I_s - I_t}{I_t}\right)\omega_z = -\omega_p$$

The geometric relationship between the **space cone** (swept by $\boldsymbol{\omega}$ around fixed $\mathbf{H}_G$) and the **body cone** (swept by $\boldsymbol{\omega}$ around body axis $z$) depends on the ratio $I_s / I_t$:

| Body geometry | Inertia ratio | Angle ordering | Cone rolling behavior | Precession type |
|---|---|---|---|---|
| **Oblate** (disk, coin, flat satellite) | $I_s > I_t$ | $\theta < \beta$ | Body cone rolls on the **outside** of the space cone | **Direct precession** ($\dot{\psi}$ and $\omega_z$ same sign; $\dot{\phi}$ opposite) |
| **Prolate** (football, rocket, slender cylinder) | $I_s < I_t$ | $\theta > \beta$ | Body cone rolls on the **inside** of the space cone | **Retrograde precession** ($\dot{\psi}$ and $\dot{\phi}$ same sign) |

> [!tip] Quick fact
> For a thin circular disk ($I_s = 2 I_t$) tossed with small wobble ($\cos\theta \approx 1$), $\dot{\psi} \approx 2\omega_z$: the disk wobbles **twice as fast** as it spins. For a slender rod or football ($I_s \ll I_t$), the inertial wobble rate $\dot{\psi}$ is much slower than the spin rate $\omega_z$. *(Hibbeler Sec. 21.6; Beer & Johnston Sec. 18.11)*

### 5.2 Asymmetric torque-free bodies and the Intermediate Axis Theorem

When all three principal moments are distinct ($I_1 < I_2 < I_3$), such as on a rectangular book, tennis racket, or box-shaped spacecraft bus, a striking instability appears. Consider spinning the body nominally about one principal axis at rate $\omega_0$ with tiny perturbations $\epsilon_a, \epsilon_b$ along the other two axes. Dropping second-order products $\epsilon_a\epsilon_b$ in the torque-free principal Euler equations gives:

- **Spin about minimum axis $I_1$ ($\omega_1 \approx \omega_0$):**
$$\ddot{\epsilon}_2 + \left[\frac{(I_3 - I_1)(I_2 - I_1)}{I_2 I_3}\omega_0^2\right]\epsilon_2 = 0 \implies \text{positive bracket } \implies \textbf{stable oscillation}$$

- **Spin about maximum axis $I_3$ ($\omega_3 \approx \omega_0$):**
$$\ddot{\epsilon}_1 + \left[\frac{(I_3 - I_1)(I_3 - I_2)}{I_1 I_2}\omega_0^2\right]\epsilon_1 = 0 \implies \text{positive bracket } \implies \textbf{stable oscillation}$$

- **Spin about intermediate axis $I_2$ ($\omega_2 \approx \omega_0$):**
$$\ddot{\epsilon}_1 - \left[\frac{(I_2 - I_1)(I_3 - I_2)}{I_1 I_3}\omega_0^2\right]\epsilon_1 = 0 \implies \text{negative bracket } \implies \textbf{exponential growth}$$

> [!info] Intermediate Axis Theorem (Tennis Racket / Dzhanibekov Effect)
> For any rigid body with three unequal principal moments of inertia ($I_1 < I_2 < I_3$), torque-free rotation is **neutrally stable** about the minimum-inertia axis ($I_1$) and the maximum-inertia axis ($I_3$), but **exponentially unstable** about the intermediate axis ($I_2$).
>
> Any infinitesimal disturbance grows as $e^{\lambda t}$ with growth rate $\lambda = \omega_0\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1 I_3}}$. As a result, the body flips periodically by $180^\circ$ in midair or orbit.
>
> *(Goldstein Sec. 5.6; Greenwood Sec. 8-4)*

In **Poinsot's geometric interpretation**, a torque-free trajectory in body-frame angular-momentum space must lie simultaneously on the constant-momentum sphere ($H_1^2 + H_2^2 + H_3^2 = H^2$) and the constant-energy ellipsoid ($\frac{H_1^2}{I_1} + \frac{H_2^2}{I_2} + \frac{H_3^2}{I_3} = 2T$). Their intersection curves (**polhodes**) form closed ellipses around the $I_1$ and $I_3$ poles, but cross at a saddle point along the $I_2$ axis.

In real spacecraft, internal flexing, antenna damping, or fuel slosh gradually dissipates kinetic energy $T$ while external torque remains zero (so $H$ stays constant). Because $T = \frac{H^2}{2 I_{\text{eff}}}$ is minimized when $I_{\text{eff}} = I_3$, **semi-rigid satellites are asymptotically stable only about their maximum-inertia axis $I_3$**[^explorer-1].

![[gyro-05-torque-free-cones-stability.webp|480]]
*Left: Torque-free space cone (green) and body cone (blue) tangent along $\boldsymbol{\omega}$ (red) for oblate direct precession ($I_s > I_t$, $\theta < \beta$) vs. prolate retrograde precession ($I_s < I_t$, $\theta > \beta$). Right: Exact Poinsot polhode curves on the normalized angular-momentum sphere for $I_1 = 20$, $I_2 = 50$, $I_3 = 65\ \text{kg}\cdot\text{m}^2$ showing closed stable loops around $I_1, I_3$ and the unstable separatrix saddle at $I_2$ (Example 8). Basis: Hibbeler Sec. 21.6; Goldstein Sec. 5.6.*

> [!example] Worked Example 7. Torque-free precession of an oblate communications satellite (Hibbeler Sec. 21.6; Beer & Johnston Sec. 18.11)
> An oblate spin-stabilized communications satellite has principal moments of inertia $I_s = 120\ \text{kg}\cdot\text{m}^2$ about its symmetry axis $z$ and $I_t = 80\ \text{kg}\cdot\text{m}^2$ about any transverse axis through $G$. Immediately after booster separation in torque-free orbit, its body-frame angular velocity components are $\omega_z = 6.0\ \text{rad/s}$ and transverse wobble $\omega_t = 1.5\ \text{rad/s}$. Determine (a) the angular momentum magnitude $H_G$, (b) the angles $\beta$ (between $z$ and $\boldsymbol{\omega}$) and $\theta$ (nutation angle between $z$ and $\mathbf{H}_G$), and (c) the inertial precession rate $\dot{\psi}$ and body-frame wobble frequency $\omega_p$.
>
> **Basis:** Torque-free motion ($\sum \mathbf{M}_G = \mathbf{0}$); oblate axisymmetric body ($I_s > I_t \implies$ direct precession).
>
> **Step 1. Part (a) Angular momentum components and magnitude $H_G$:**
> $$H_z = I_s\omega_z = (120\ \text{kg}\cdot\text{m}^2)(6.0\ \text{rad/s}) = 720.0\ \text{kg}\cdot\text{m}^2\text{/s}$$
> $$H_t = I_t\omega_t = (80\ \text{kg}\cdot\text{m}^2)(1.5\ \text{rad/s}) = 120.0\ \text{kg}\cdot\text{m}^2\text{/s}$$
> $$H_G = \sqrt{(720.0)^2 + (120.0)^2} = 729.9\ \text{kg}\cdot\text{m}^2\text{/s}$$
>
> **Step 2. Part (b) Angles $\beta$ and $\theta$:**
> $$\beta = \arctan\!\left(\frac{\omega_t}{\omega_z}\right) = \arctan\!\left(\frac{1.5\ \text{rad/s}}{6.0\ \text{rad/s}}\right) = 14.04^\circ$$
> $$\theta = \arctan\!\left(\frac{H_t}{H_z}\right) = \arctan\!\left(\frac{120.0}{720.0}\right) = 9.46^\circ$$
> Sanity check: $\theta = 9.46^\circ < \beta = 14.04^\circ$, which confirms an oblate body ($I_s > I_t$).
>
> **Step 3. Part (c) Inertial precession rate $\dot{\psi}$ and body-frame wobble frequency $\omega_p$:**
> $$\dot{\psi} = \frac{H_G}{I_t} = \frac{729.93\ \text{kg}\cdot\text{m}^2\text{/s}}{80\ \text{kg}\cdot\text{m}^2} = 9.12\ \text{rad/s}$$
> $$\omega_p = \frac{I_s - I_t}{I_t}\,\omega_z = \left(\frac{120 - 80}{80}\right)(6.0\ \text{rad/s}) = 3.00\ \text{rad/s}$$
> Verification: $\dot{\phi} + \dot{\psi}\cos\theta = -3.00 + (9.124)\cos 9.46^\circ = -3.00 + 9.00 = 6.00\ \text{rad/s} = \omega_z$.
>
> > [!success] Answer
> > (a) $H_G = 730\ \text{kg}\cdot\text{m}^2\text{/s}$; (b) $\beta = 14.0^\circ$, $\theta = 9.46^\circ$ (direct precession); (c) $\dot{\psi} = 9.12\ \text{rad/s}$, $\omega_p = 3.00\ \text{rad/s}$.

> [!example] Worked Example 8. Intermediate-axis instability and energy dissipation of a spacecraft bus (Goldstein Sec. 5.6; Greenwood Sec. 8-4)
> A rectangular spacecraft bus has principal moments of inertia $I_1 = 20\ \text{kg}\cdot\text{m}^2$, $I_2 = 50\ \text{kg}\cdot\text{m}^2$, and $I_3 = 65\ \text{kg}\cdot\text{m}^2$. It is spun in torque-free orbit nominally about its intermediate axis $2$ at $\omega_0 = 4.0\ \text{rad/s}$. Compute (a) the initial exponential growth rate $\lambda$ and doubling time $t_2$ of a small perturbation, and (b) the minimum rotational kinetic energy $T_{\min}$ it can reach through internal fuel slosh at constant angular momentum, plus the energy dissipated $\Delta T$.
>
> **Basis:** Torque-free motion ($H = \text{const}$); linearized Euler stability about $I_2$ ($I_1 < I_2 < I_3$).
>
> **Step 1. Part (a) Instability growth rate $\lambda$ and perturbation doubling time $t_2$:**
> $$\lambda = \omega_0\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1 I_3}} = (4.0\ \text{rad/s})\sqrt{\frac{(50 - 20)(65 - 50)}{(20)(65)}} = (4.0)\sqrt{\frac{450}{1{,}300}} = 2.353\ \text{s}^{-1}$$
> $$t_2 = \frac{\ln 2}{\lambda} = \frac{0.69315}{2.3534\ \text{s}^{-1}} = 0.295\ \text{s}$$
> Any tiny wobble doubles in less than one-third of a second and quickly develops into a full tumble.
>
> **Step 2. Part (b) Constant angular momentum $H$ and minimum-energy flat spin about $I_3$:**
> $$H = I_2 \omega_0 = (50\ \text{kg}\cdot\text{m}^2)(4.0\ \text{rad/s}) = 200.0\ \text{N}\cdot\text{m}\cdot\text{s}$$
> $$T_{\text{init}} = \frac{H^2}{2 I_2} = \frac{(200.0\ \text{N}\cdot\text{m}\cdot\text{s})^2}{2(50\ \text{kg}\cdot\text{m}^2)} = 400.0\ \text{J}$$
> $$T_{\min} = \frac{H^2}{2 I_3} = \frac{(200.0\ \text{N}\cdot\text{m}\cdot\text{s})^2}{2(65\ \text{kg}\cdot\text{m}^2)} = 307.7\ \text{J}$$
> $$\Delta T = T_{\text{init}} - T_{\min} = 400.0\ \text{J} - 307.7\ \text{J} = 92.3\ \text{J}$$
>
> > [!success] Answer
> > (a) $\lambda = 2.35\ \text{s}^{-1}$, with a doubling time of $t_2 = 0.295\ \text{s}$; (b) $T_{\min} = 307.7\ \text{J}$ (flat spin about $I_3$) after $\Delta T = 92.3\ \text{J}$ dissipates internally.

---

## 6. Engineering applications of gyroscopic couples in rotating machinery

### 6.1 Applied moment vs. reactive gyroscopic couple in real machines

Every high-speed rotor mounted on a moving vehicle or swinging arm generates a gyroscopic couple whenever its spin axis changes direction in space. Section 6.3 of [[Rotation & rigid-body dynamics]] introduced the steady orthogonal turning case for a marine turbine. To handle arbitrary 3D orientations without sign errors, always separate the two sides of Newton's Third Law *(Meriam & Kraige Sec. 7/11; Beer & Johnston Sec. 18.10)*:

1. **Active (applied) gyroscopic moment on the rotor** (supplied by the bearings to force precession $\boldsymbol{\Omega}_p$):
$$\mathbf{M}_{\text{on rotor}} = \boldsymbol{\Omega}_p \times \mathbf{H}_s = I_s \omega_s (\boldsymbol{\Omega}_p \times \hat{\mathbf{u}}_s)$$

2. **Reactive gyroscopic couple exerted by the rotor on the bearings/frame/hull:**
$$\mathbf{M}_{\text{on frame}} = -\mathbf{M}_{\text{on rotor}} = \mathbf{H}_s \times \boldsymbol{\Omega}_p$$

Four major mechanical engineering systems depend directly on this vector relation:

| Machine / system | Spin vector $\mathbf{H}_s$ | Precession $\boldsymbol{\Omega}_p$ | Reactive effect on structure / vehicle |
|---|---|---|---|
| **Marine turbine in pitching waves** | Longitudinal (fore/aft) | Transverse harmonic pitching $\theta(t) = \theta_0\sin(\omega_w t)$ | Alternating **yawing** couple on hull and horizontal loads on bearings |
| **Aircraft propeller or jet rotor** | Longitudinal (nose/tail) | Pitching up/down or yawing left/right | Yawing left/right during pitch, or pitching nose up/down during turns |
| **Edge-runner grinding mill** | Radial (inward along axle) | Vertical shaft rotation $\Omega_p$ | Downward couple **increases** normal crushing force $N$ on the grinding pan |
| **Control Moment Gyroscope (CMG)** | Gimbaled high-speed flywheel | Small motorized gimbal tilt $\Omega_g$ | Huge amplified torque $M = I_s\omega_s\Omega_g$ steers satellites and ISS attitude |

> [!tip] Quick fact
> When a ship pitches harmonically with amplitude $\theta_0$ (in **radians**) and wave period $T_w$, the pitch angle is $\theta(t) = \theta_0\sin(2\pi t / T_w)$. Its peak precession angular velocity occurs as the ship passes through level trim ($\theta = 0$): $\Omega_{p,\max} = \theta_0 \omega_w = \frac{2\pi\theta_0}{T_w}$. *(Meriam & Kraige Sec. 7/11)*

### 6.2 Harmonic pitching on ships and gyroscopic crushing force in mills

In **harmonic pitching**, $\Omega_p(t)$ peaks when the bow passes through horizontal, so the peak gyroscopic couple $M_{G,\max} = I_s\omega_s\Omega_{p,\max}$ acts purely in the **horizontal yaw plane** (creating equal and opposite port/starboard horizontal forces $F_g = M_{G,\max}/d$ on the fore and aft bearings). Notice that pitching waves create *horizontal* bearing loads on a longitudinal turbine, whereas steering turns (as in [[Rotation & rigid-body dynamics]] Example 15) create *vertical* bearing loads.

In an **edge-runner grinding mill** (used to crush ore, clay, or foundry sand), a heavy stone cylinder of mass $m$ and radius $R$ rolls without slipping on a horizontal pan at radial distance $L$ from a vertical drive shaft rotating at $\Omega_p$. Pure rolling locks the roller's spin speed to the shaft precession rate:

$$v_G = L\Omega_p = R\omega_s \implies \omega_s = \frac{L}{R}\,\Omega_p$$

Because the roller spins such that its bottom contact point is instantaneously at rest, $\boldsymbol{\omega}_s$ points **radially inward** ($-\mathbf{e}_r$) while $\boldsymbol{\Omega}_p$ points **vertically upward** ($+\mathbf{k}$). Taking the exact rate of change of angular momentum about the shaft origin $O$ gives $\dot{\mathbf{H}}_O = \boldsymbol{\Omega}_p \times \mathbf{H}_s = (\Omega_p\mathbf{k}) \times (-I_s\omega_s\mathbf{e}_r) = -I_s\omega_s\Omega_p\mathbf{e}_t$. Balancing moments about $O$ yields:

$$L(N - m g) = I_s \omega_s \Omega_p \implies N = m g + \frac{I_s \omega_s \Omega_p}{L}$$

The gyroscopic couple presses the roller harder into the bed, boosting crushing pressure well above static weight $mg$ without adding dead mass.

![[gyro-06-engineering-gyroscopic-apps.webp|480]]
*Left: Top view of a marine steam turbine rotor during harmonic wave pitching ($\Omega_{p,\max}$ as the bow rises) that produces horizontal bearing reactions $F_g = 5.74\ \text{kN}$ (Example 9). Right: Side FBD of an edge-runner grinding mill where inward spin $\boldsymbol{\omega}_s$ and vertical precession $\boldsymbol{\Omega}_p$ boost the bed normal force by $30.2\%$ above static weight (Example 10). Basis: Meriam & Kraige Sec. 7/11; Beer & Johnston Sec. 18.10.*

> [!example] Worked Example 9. Peak gyroscopic bearing loads on a pitching ship turbine (Meriam & Kraige Sec. 7/11)
> A marine steam turbine rotor has mass $m = 2{,}500\ \text{kg}$, axial radius of gyration $k_s = 0.40\ \text{m}$, and spins at $N = 3{,}000\ \text{rpm}$ with its angular momentum vector $\mathbf{H}_s$ pointing forward toward the bow ($+x$). The ship pitches harmonically in heavy seas with angular amplitude $\theta_0 = 6.0^\circ$ and period $T_w = 8.0\ \text{s}$. The rotor is supported by aft bearing $A$ and forward bearing $B$ spaced $d = 1.80\ \text{m}$ apart. Determine (a) the maximum gyroscopic moment $M_{G,\max}$ on the rotor, (b) the peak horizontal dynamic bearing force $F_{g,\max}$, and (c) the direction of the yawing couple exerted by the rotor on the ship hull as the bow rises through level trim.
>
> **Basis:** Right-handed ship frame $+x$ forward (bow), $+y$ port (left), $+z$ upward; harmonic pitch $\theta(t) = \theta_0\sin(\omega_w t)$.
>
> **Step 1. Rotor inertia, spin angular velocity, and peak pitching angular velocity:**
> $$I_s = m k_s^2 = (2{,}500\ \text{kg})(0.40\ \text{m})^2 = 400.0\ \text{kg}\cdot\text{m}^2$$
> $$\omega_s = \frac{2\pi(3{,}000\ \text{rev/min})}{60\ \text{s/min}} = 314.16\ \text{rad/s}$$
> $$\theta_0 = 6.0^\circ \times \frac{\pi\ \text{rad}}{180^\circ} = 0.10472\ \text{rad}, \qquad \omega_w = \frac{2\pi}{T_w} = \frac{2\pi}{8.0\ \text{s}} = 0.78540\ \text{rad/s}$$
> $$\Omega_{p,\max} = \theta_0 \omega_w = (0.10472\ \text{rad})(0.78540\ \text{rad/s}) = 0.08225\ \text{rad/s}$$
>
> **Step 2. Part (a) Maximum gyroscopic moment $M_{G,\max}$:**
> $$M_{G,\max} = I_s \omega_s \Omega_{p,\max} = (400.0\ \text{kg}\cdot\text{m}^2)(314.16\ \text{rad/s})(0.08225\ \text{rad/s}) = 10{,}335\ \text{N}\cdot\text{m} = 10.34\ \text{kN}\cdot\text{m}$$
>
> **Step 3. Part (b) Peak horizontal bearing reaction force $F_{g,\max}$:**
> $$F_{g,\max} = \frac{M_{G,\max}}{d} = \frac{10{,}335\ \text{N}\cdot\text{m}}{1.80\ \text{m}} = 5{,}742\ \text{N} = 5.74\ \text{kN}$$
>
> **Step 4. Part (c) Direction of reactive couple on the ship hull:**
> As the bow rises, curling right-hand fingers from $+x$ (bow) toward $+z$ (up) points the thumb along $-y$ (starboard), so $\boldsymbol{\Omega}_{p,\max} = -\Omega_{p,\max}\mathbf{j}$. The active moment on the rotor is:
> $$\mathbf{M}_{\text{on rotor}} = (-\Omega_{p,\max}\mathbf{j}) \times (+H_s\mathbf{i}) = +M_{G,\max}\mathbf{k}\quad (\text{CCW from above, bow to port})$$
> Thus bearing $B$ (forward) pushes $+5.74\ \text{kN}$ to port ($+y$) and bearing $A$ (aft) pushes $-5.74\ \text{kN}$ to starboard ($-y$) on the rotor. By Newton's Third Law, the **reactive couple on the ship hull** is $-M_{G,\max}\mathbf{k}$ (clockwise from above), which tends to yaw the bow **to starboard** as the bow rises.
>
> > [!success] Answer
> > (a) $M_{G,\max} = 10.34\ \text{kN}\cdot\text{m}$; (b) $F_{g,\max} = 5.74\ \text{kN}$ horizontally at each bearing; (c) reactive couple yaws the bow **to starboard** (CW from above) as the bow rises.

> [!example] Worked Example 10. Gyroscopic crushing force on an edge-runner grinding mill (Meriam & Kraige Sec. 7/11)
> A heavy solid cylindrical grinding stone ($m = 400\ \text{kg}$, radius $R = 0.60\ \text{m}$) is attached to a horizontal arm of length $L = 0.90\ \text{m}$ projecting from a vertical drive shaft. The vertical shaft rotates steadily at $N_p = 30\ \text{rpm}$ while the stone rolls without slipping on the horizontal grinding pan. Determine (a) the stone's spin speed $\omega_s$, (b) the gyroscopic increase $\Delta N_{\text{gyro}}$ in the normal crushing force on the pan, and (c) the total normal force $N$ and percentage increase above static weight.
>
> **Basis:** Solid cylinder spin inertia $I_s = \frac{1}{2}mR^2$; pure rolling ($v_G = L\Omega_p = R\omega_s$); $g = 9.81\ \text{m/s}^2$.
>
> **Step 1. Part (a) Shaft precession rate $\Omega_p$, stone spin rate $\omega_s$, and axial inertia $I_s$:**
> $$\Omega_p = \frac{2\pi(30\ \text{rev/min})}{60\ \text{s/min}} = 3.1416\ \text{rad/s}$$
> $$\omega_s = \frac{L}{R}\,\Omega_p = \left(\frac{0.90\ \text{m}}{0.60\ \text{m}}\right)(3.1416\ \text{rad/s}) = 4.7124\ \text{rad/s}$$
> $$I_s = \frac{1}{2}m R^2 = \frac{1}{2}(400\ \text{kg})(0.60\ \text{m})^2 = 72.00\ \text{kg}\cdot\text{m}^2$$
>
> **Step 2. Part (b) Gyroscopic increase $\Delta N_{\text{gyro}}$ in normal crushing force:**
> $$\Delta N_{\text{gyro}} = \frac{I_s \omega_s \Omega_p}{L} = \frac{(72.00\ \text{kg}\cdot\text{m}^2)(4.7124\ \text{rad/s})(3.1416\ \text{rad/s})}{0.90\ \text{m}} = 1{,}184.4\ \text{N} = 1.184\ \text{kN}$$
>
> **Step 3. Part (c) Total normal force $N$ and percentage gain over static weight:**
> $$W = m g = (400\ \text{kg})(9.81\ \text{m/s}^2) = 3{,}924.0\ \text{N} = 3.924\ \text{kN}$$
> $$N = W + \Delta N_{\text{gyro}} = 3{,}924.0\ \text{N} + 1{,}184.4\ \text{N} = 5{,}108.4\ \text{N} = 5.11\ \text{kN}$$
> $$\text{Increase} = \frac{1{,}184.4\ \text{N}}{3{,}924.0\ \text{N}} \times 100\% = 30.2\%$$
>
> > [!success] Answer
> > (a) $\omega_s = 4.71\ \text{rad/s}$; (b) $\Delta N_{\text{gyro}} = 1.18\ \text{kN}$; (c) total bed force $N = 5.11\ \text{kN}$ ($30.2\%$ above static weight).

---

## 7. Self-checks

> [!question]- 1. A thin uniform circular disk ($I_s = 2 I_t$) is tossed into the air so that its angular velocity vector $\boldsymbol{\omega}$ is inclined at $\beta = 20^\circ$ to its symmetry axis $z$. What is the nutation angle $\theta$ between $z$ and $\mathbf{H}_G$, and is the torque-free precession direct or retrograde?
> > [!success]- Answer
> > From $\tan\theta = (I_t / I_s)\tan\beta = 0.5\tan 20^\circ = 0.18199$, we get $\theta = 10.3^\circ$. Because $I_s > I_t$ (oblate body) and $\theta < \beta$, the body cone rolls outside the space cone and the precession is **direct**.

> [!question]- 2. Can a single balance weight bolted onto one cross-sectional plane dynamically balance a long rigid turbine rotor whose mass center already lies on the shaft axis ($x_G = y_G = 0$) but whose product of inertia $I_{xz} \ne 0$?
> > [!success]- Answer
> > No. Adding a single eccentric weight breaks static balance ($x_G \ne 0$). Eliminating $I_{xz}$ and $I_{yz}$ while keeping $G$ on the shaft axis requires at least **two** axially separated correction planes.

> [!question]- 3. Why does the modified Euler equation for an axisymmetric gyroscope ($\boldsymbol{\Omega} \ne \boldsymbol{\omega}$) stay valid even though the nodal $x$-$y$-$z$ axes do not spin with the rotor?
> > [!success]- Answer
> > Because the rotor is axisymmetric about $z$ ($I_x = I_y = I_t$), every pair of orthogonal axes in its equatorial plane is a principal pair with identical inertia $I_t$. The inertia matrix $[I_O]$ therefore stays diagonal and constant in time as long as the $z$-axis tracks the symmetry axis.

> [!question]- 4. If a heavy spinning top is built from a denser metal so its mass $m$ doubles while its exact geometry stays identical, how does its minimum sleeping-top spin speed $\omega_{z,\text{sleep}} = \frac{2\sqrt{I_t m g l}}{I_s}$ change?
> > [!success]- Answer
> > It stays **unchanged**. Both $I_s$ and $I_t$ scale linearly with mass $m$, so the numerator scales as $\sqrt{m \cdot m} = m$ and cancels the factor of $m$ in $I_s$.

> [!question]- 5. A spacecraft with principal moments $I_1 < I_2 < I_3$ is spun up about its minimum-inertia axis $I_1$ (a pencil-shaped rocket) and contains partially filled liquid propellant tanks. Is its spin about $I_1$ long-term stable?
> > [!success]- Answer
> > No. Although $I_1$ is neutrally stable for a strictly rigid body, fuel slosh dissipates kinetic energy $T = H^2/(2 I_{\text{eff}})$ at constant $H$, steadily increasing $I_{\text{eff}}$ until the spacecraft transitions into a flat spin about its **maximum-inertia axis $I_3$**.

> [!question]- 6. A heavy top has $m = 0.50\ \text{kg}$, $l = 0.040\ \text{m}$, and $I_s = 5.0 \times 10^{-4}\ \text{kg}\cdot\text{m}^2$. Estimate its slow steady precession rate in the high-spin limit when $\omega_s = 100\ \text{rad/s}$.
> > [!success]- Answer
> > $\Omega_p \approx \frac{m g l}{I_s \omega_s} = \frac{(0.50)(9.81)(0.040)}{(5.0 \times 10^{-4})(100)} = 3.92\ \text{rad/s}$.

> [!question]- 7. On a ship whose longitudinal turbine rotor spins clockwise when viewed from the stern ($\mathbf{H}_s$ forward along $+x$), the ship steers to starboard (right turn, $\boldsymbol{\Omega}_p$ downward along $-z$). Which way does the reactive gyroscopic couple tend to pitch the bow?
> > [!success]- Answer
> > Active moment on rotor: $\mathbf{M}_{\text{on rotor}} = (-\Omega_p\mathbf{k}) \times (+H_s\mathbf{i}) = -M_G\mathbf{j}$ (starboard thumb). The **reactive couple on the hull** is $+M_G\mathbf{j}$ (port thumb), which tends to pitch the bow **downward**.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Match the physical setup to the governing 3D relation before expanding components:

| Problem setup | Fastest governing tool | Key relation |
|---|---|---|
| Skewed rotor or bent shaft spinning about fixed $z$-axis | Non-principal Euler equations | $M_x = -I_{xz}\alpha_z + I_{yz}\omega_z^2$, $M_y = -I_{yz}\alpha_z - I_{xz}\omega_z^2$ |
| Rotor with multiple eccentric masses needing balance | Two-plane balance equations | $\sum m_i z_i \mathbf{r}_i = \mathbf{0}$ (Plane $B$), $\sum m_i \mathbf{r}_i = \mathbf{0}$ (Plane $A$) |
| Heavy spinning top (exact roots or sleeping top) | Steady-precession quadratic | $(I_t\cos\theta)\Omega_p^2 - I_s\omega_z\Omega_p + mgl = 0$; $\omega_{z,\text{sleep}} = \frac{2\sqrt{I_t mgl}}{I_s}$ |
| Spinning satellite or tossed body in free space | Torque-free precession / stability | $\tan\theta = \frac{I_t}{I_s}\tan\beta$, $\dot{\psi} = \frac{H_G}{I_t}$; $I_2$ unstable |
| Ship turbine, aircraft prop, or grinding mill | Orthogonal gyroscopic couple | $\mathbf{M}_{\text{on rotor}} = \boldsymbol{\Omega}_p \times \mathbf{H}_s$; $\mathbf{M}_{\text{on frame}} = -\mathbf{M}_{\text{on rotor}}$ |

### Pattern 1: Fixed-axis skewed rotor and dynamic bearing loads
- **Spot it:** A tilted disk, bent rod, or asymmetric rotor spinning at $\omega_z$ (and possibly $\alpha_z$) between two bearings spaced $d$ apart.
- **3-Minute Steps:**
  1. Compute $I_{xz}$ and $I_{yz}$ using the 3D Parallel-Axis Theorem ($I_{xz} = \bar{I}_{xz} + m d_x d_z$) or direct integration.
  2. Compute $M_x = -I_{xz}\alpha_z + I_{yz}\omega_z^2$, $M_y = -I_{yz}\alpha_z - I_{xz}\omega_z^2$, and $M_z = I_{zz}\alpha_z$.
  3. Divide $M_x$ and $M_y$ by bearing spacing $d$ to get the rotating dynamic bearing reactions $B_x = M_y / d$ and $B_y = -M_x / d$.
- **Traps & conventions:** Keep Hibbeler's negative off-diagonal sign in $[I]$; remember that $\omega_z^2$ centrifugal couples grow fourfold whenever shaft speed doubles.
- **Sanity check:** For a statically balanced rotor ($\mathbf{a}_G = \mathbf{0}$), dynamic bearing reactions must be equal and opposite ($\mathbf{R}_A = -\mathbf{R}_B$).

### Pattern 2: Two-plane dynamic rotor balancing
- **Spot it:** Two or more eccentric masses at different axial stations $z_i$ and angles $\theta_i$ where the problem asks for correction masses in Planes $A$ and $B$.
- **3-Minute Steps:**
  1. Convert each mass to an unbalance vector $\mathbf{U}_i = m_i r_i (\cos\theta_i\,\mathbf{i} + \sin\theta_i\,\mathbf{j})$.
  2. Sum moments about Plane $A$ ($z_A = 0$): $\mathbf{U}_B = -(\sum \mathbf{U}_i z_i) / z_B$, then find $m_B = |\mathbf{U}_B|/r_c$ and $\theta_B = \text{atan2}(U_{By}, U_{Bx})$.
  3. Sum forces to find $\mathbf{U}_A = -(\sum \mathbf{U}_i + \mathbf{U}_B)$, then find $m_A$ and $\theta_A$.
- **Traps & conventions:** Never cancel $\theta_i$ using scalar magnitudes; always resolve $\mathbf{U}_i$ into $(x, y)$ components before summing.
- **Sanity check:** Recompute $\sum U_x = 0$ and $\sum U_y = 0$ across all masses (original plus corrections).

### Pattern 3: Heavy spinning top and sleeping-top threshold
- **Spot it:** A spinning top at tilt angle $\theta$ with given $m, l, I_s, I_t$ (about pivot $O$) asking for slow/fast precession or minimum spin.
- **3-Minute Steps:**
  1. Confirm $I_t$ is about pivot $O$ ($I_t = \bar{I}_t + m l^2$).
  2. Check discriminant $\Delta = (I_s\omega_z)^2 - 4 I_t m g l \cos\theta$. If $\Delta < 0$, steady precession is impossible.
  3. Compute exact roots $\Omega_{p,\pm} = \frac{I_s\omega_z \pm \sqrt{\Delta}}{2 I_t\cos\theta}$ (or use $\Omega_p \approx \frac{mgl}{I_s\omega_z}$ only when $I_s^2\omega_z^2 \gg 4 I_t mgl\cos\theta$).
- **Traps & conventions:** Using centroidal $\bar{I}_t$ instead of pivot inertia $I_t$ produces wrong roots; verify whether the problem specifies relative spin $\omega_s$ or total axial spin $\omega_z = \omega_s + \Omega_p\cos\theta$.
- **Sanity check:** $\Omega_{p,-}$ must always be slightly larger than the high-spin approximation $mgl/(I_s\omega_z)$ when $\cos\theta > 0$.

### Pattern 4: Torque-free precession and spacecraft stability
- **Spot it:** A satellite, projectile, or tossed rigid body with $\sum \mathbf{M}_G = \mathbf{0}$ and given principal inertias.
- **3-Minute Steps:**
  1. For axisymmetric bodies ($I_s \ne I_t$): compute $H_z = I_s\omega_z$, $H_t = I_t\omega_t$, and $H_G = \sqrt{H_z^2 + H_t^2}$.
  2. Find angles $\beta = \arctan(\omega_t/\omega_z)$ and $\theta = \arctan(H_t/H_z)$, then inertial precession $\dot{\psi} = H_G / I_t$ and body wobble $\omega_p = \frac{I_s - I_t}{I_t}\omega_z$.
  3. For asymmetric bodies ($I_1 < I_2 < I_3$): flag $I_2$ as unstable with $\lambda = \omega_0\sqrt{\frac{(I_2-I_1)(I_3-I_2)}{I_1 I_3}}$, and $I_3$ as the minimum-energy spin axis under internal damping.
- **Traps & conventions:** Do not confuse nutation angle $\theta$ (between $z$ and $\mathbf{H}_G$) with $\beta$ (between $z$ and $\boldsymbol{\omega}$).
- **Sanity check:** Oblate ($I_s > I_t$) always has $\theta < \beta$ (direct); prolate ($I_s < I_t$) always has $\theta > \beta$ (retrograde).

### Pattern 5: Gyroscopic loads in ships and grinding mills
- **Spot it:** A high-speed rotor ($N$ in $\text{rpm}$, $k_s$ or $I_s$) undergoing steady turning ($\Omega_p = v/R$) or harmonic pitching ($\theta_0, T_w$).
- **3-Minute Steps:**
  1. Convert spin speed to $\text{rad/s}$ ($\omega_s = 2\pi N / 60$) and compute $I_s = m k_s^2$.
  2. For harmonic pitching, convert $\theta_0$ to **radians** first and compute $\Omega_{p,\max} = \theta_0(2\pi / T_w)$.
  3. Compute $M_G = I_s\omega_s\Omega_p$ and bearing load $F_g = M_G / d$; apply the right-hand rule to $\mathbf{M}_{\text{on rotor}} = \boldsymbol{\Omega}_p \times \mathbf{H}_s$, then negate for the reactive couple on the hull/frame.
- **Traps & conventions:** Plugging $\theta_0$ in degrees into $\Omega_{p,\max} = \theta_0\omega_w$ inflates the answer by $57.3\times$; reversing active vs. reactive couple flips the direction of bow pitch or yaw.
- **Sanity check:** Bearing dynamic force $F_g$ is perpendicular to both the spin axis and the precession axis.

---

## Appendix A. Formula sheet

### 3D inertia tensor and principal axes

| Relation | Formula | Symbols & SI units |
|---|---|---|
| 3D moments & products of inertia | $I_{xx} = \int (y^2+z^2)\,dm$, $I_{xy} = \int xy\,dm$ (cyclic) | $\text{kg}\cdot\text{m}^2$ |
| 3D Parallel-Axis Theorem | $I_{xx} = \bar{I}_{xx} + m(d_y^2+d_z^2)$, $I_{xy} = \bar{I}_{xy} + m d_x d_y$ | $(d_x, d_y, d_z)$ ($\text{m}$) from $O$ to $G$ |
| Angular momentum matrix | $\mathbf{H}_O = [I_O]\boldsymbol{\omega}$ (off-diagonals $-I_{xy}, -I_{xz}, -I_{yz}$) | $\mathbf{H}_O$ ($\text{kg}\cdot\text{m}^2\text{/s}$) |
| 3D kinetic energy | $T = \frac{1}{2}m v_G^2 + \frac{1}{2}\boldsymbol{\omega}\cdot\mathbf{H}_G$ | $T$ ($\text{J}$); principal axes: $\frac{1}{2}\sum I_k\omega_k^2$ |
| 2D principal-axis rotation ($I_{xz}=I_{yz}=0$) | $\tan(2\theta_p) = \frac{-2 I_{xy}}{I_{xx} - I_{yy}}$, $I_{1,2} = \frac{I_{xx}+I_{yy}}{2} \pm \sqrt{\left(\frac{I_{xx}-I_{yy}}{2}\right)^2 + I_{xy}^2}$ | $\theta_p$ CCW from $+x$ |

### Euler equations of motion and rotor balancing

| Relation | Formula | Symbols & SI units |
|---|---|---|
| Transport theorem for $\mathbf{H}_G$ | $\sum \mathbf{M}_G = (\dot{\mathbf{H}}_G)_{xyz} + \boldsymbol{\Omega} \times \mathbf{H}_G$ | $\mathbf{M}_G$ ($\text{N}\cdot\text{m}$), $\boldsymbol{\Omega}$ ($\text{rad/s}$) |
| Principal body-fixed Euler equations | $\sum M_x = I_x\dot{\omega}_x - (I_y - I_z)\omega_y\omega_z$ (cyclic) | Principal body axes $(x, y, z)$ |
| Fixed $z$-axis skewed rotor | $M_x = -I_{xz}\alpha_z + I_{yz}\omega_z^2$, $M_y = -I_{yz}\alpha_z - I_{xz}\omega_z^2$, $M_z = I_{zz}\alpha_z$ | $\boldsymbol{\omega} = \omega_z\mathbf{k}$, $\dot{\boldsymbol{\omega}} = \alpha_z\mathbf{k}$ |
| Two-plane dynamic balancing | $\sum m_i \mathbf{r}_i = \mathbf{0}$ and $\sum m_i z_i \mathbf{r}_i = \mathbf{0}$ | $\mathbf{U}_i = m_i\mathbf{r}_i$ ($\text{kg}\cdot\text{m}$) |

### Euler angles, heavy top, and gyroscopic loads

| Relation | Formula | Symbols & SI units |
|---|---|---|
| 3-1-3 nodal angular velocities | $\boldsymbol{\Omega} = (\dot{\theta}, \dot{\psi}\sin\theta, \dot{\psi}\cos\theta)$, $\boldsymbol{\omega} = (\dot{\theta}, \dot{\psi}\sin\theta, \dot{\psi}\cos\theta + \dot{\phi})$ | $(\psi, \theta, \phi)$ ($\text{rad}$) |
| Heavy-top steady precession | $(I_t\cos\theta)\Omega_p^2 - (I_s\omega_z)\Omega_p + mgl = 0$ | $I_t$ about pivot $O$; high-spin $\Omega_p \approx \frac{mgl}{I_s\omega_z}$ |
| Minimum spin / sleeping top | $\omega_{z,\min} = \frac{2\sqrt{I_t m g l \cos\theta}}{I_s}$; sleeping: $\theta = 0$ | $\omega_z$ ($\text{rad/s}$) |
| Torque-free axisymmetric cones | $\tan\theta = \frac{I_t}{I_s}\tan\beta$, $\dot{\psi} = \frac{H_G}{I_t}$, $\omega_p = \frac{I_s - I_t}{I_t}\omega_z$ | Oblate $I_s > I_t$ (direct); prolate $I_s < I_t$ (retrograde) |
| Intermediate-axis growth rate | $\lambda = \omega_0\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1 I_3}}$ | $I_1 < I_2 < I_3$; $t_2 = (\ln 2)/\lambda$ |
| Orthogonal gyroscopic couple | $\mathbf{M}_{\text{on rotor}} = \boldsymbol{\Omega}_p \times \mathbf{H}_s$, $M_G = I_s\omega_s\Omega_p$ | Reactive couple on frame is $-\mathbf{M}_{\text{on rotor}}$ |
| Harmonic pitching peak rate | $\Omega_{p,\max} = \theta_0 \omega_w = \frac{2\pi\theta_0}{T_w}$ | $\theta_0$ in **radians**, $T_w$ ($\text{s}$) |
| Edge-runner mill normal force | $N = m g + \frac{I_s\omega_s\Omega_p}{L}$ with $\omega_s = \frac{L}{R}\Omega_p$ | $L$ arm length, $R$ roller radius ($\text{m}$) |

---

## Appendix B. Board traps

1. **Assuming $\mathbf{H}_G$ is parallel to $\boldsymbol{\omega}$ in 3D:** This holds only when $\boldsymbol{\omega}$ lies strictly along a principal axis of inertia. Any nonzero product of inertia tilts $\mathbf{H}_G$ away from $\boldsymbol{\omega}$ and creates rotating bearing couples.
2. **Mixing up inertia-tensor sign conventions:** Engineering dynamics texts (Hibbeler, Meriam & Kraige, Beer & Johnston) define $I_{xy} = +\int xy\,dm$ and place minus signs on the off-diagonal entries of $[I]$. Dropping those minus signs reverses the bearing reactions.
3. **Dropping signs on $d_x, d_y, d_z$ in the 3D Parallel-Axis Theorem:** Moments of inertia use squared offsets ($d_y^2 + d_z^2$), but products of inertia ($I_{xy} = \bar{I}_{xy} + m d_x d_y$) depend strictly on the algebraic signs of the coordinates.
4. **Assuming static balance implies dynamic balance:** Putting $G$ on the shaft axis eliminates net radial force ($\sum m_i\mathbf{r}_i = \mathbf{0}$), but leaves rotating bearing couples whenever $I_{xz} \ne 0$ or $I_{yz} \ne 0$.
5. **Confusing relative spin $\dot{\phi}$ with total axial spin $\omega_z$:** In 3-1-3 Euler angles, $\omega_z = \dot{\phi} + \dot{\psi}\cos\theta$. The two are equal only when $\theta = 90^\circ$ (orthogonal precession).
6. **Using centroidal $\bar{I}_t$ instead of pivot inertia $I_t = \bar{I}_t + m l^2$ for a heavy top:** Because the top pivots about fixed point $O$, its transverse moment of inertia must be evaluated about $O$.
7. **Applying the high-spin approximation $\Omega_p \approx mgl/(I_s\omega_z)$ near the stability threshold:** When $\omega_z$ is close to $\omega_{z,\min}$, the $I_t\Omega_p^2\cos\theta$ term is non-negligible and the approximation can underpredict slow precession by $15\%$ or more.
8. **Mixing up nutation angle $\theta$ and angular-velocity angle $\beta$ in torque-free motion:** $\theta$ is the angle between $z$ and fixed $\mathbf{H}_G$; $\beta$ is the angle between $z$ and instantaneous $\boldsymbol{\omega}$. They are linked by $\tan\theta = (I_t/I_s)\tan\beta$.
9. **Assuming minimum-inertia spin ($I_1$) is stable for a real spacecraft:** Rigid-body Euler equations show neutral stability around $I_1$, but internal damping dissipates $T$ at constant $H$ and drives any semi-rigid body toward its **maximum-inertia axis $I_3$**.
10. **Plugging wave pitch amplitude $\theta_0$ in degrees into $\Omega_{p,\max} = \theta_0(2\pi/T_w)$:** Always convert $\theta_0$ to radians ($\times \pi/180$) before multiplying by $\omega_w$.
11. **Reversing active vs. reactive gyroscopic couple:** $\boldsymbol{\Omega}_p \times \mathbf{H}_s$ is the moment the bearings apply **to the rotor**; the reaction couple exerted **by the rotor on the hull/frame** is $-\boldsymbol{\Omega}_p \times \mathbf{H}_s$.
12. **Forgetting to convert rotor speed from $\text{rpm}$ to $\text{rad/s}$:** Always apply $\omega_s = 2\pi N / 60$ before computing $H_s = I_s\omega_s$ or $M_G = I_s\omega_s\Omega_p$.

---

## Appendix C. Source index

### Authoritative engineering references

| Reference | Chapters / sections | Where it landed |
|---|---|---|
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., SI) | Sec. 21.1–21.3 (Inertia tensor, $\mathbf{H}$, 3D kinetic energy) | Section 1 (Example 1) |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., SI) | Sec. 21.4 (Euler equations of motion, rotating frames) | Section 2 (Example 3) |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., SI) | Sec. 21.5–21.6 (Gyroscopic motion, Euler angles, torque-free motion) | Sections 3, 4, 5 (Examples 5, 7) |
| Meriam & Kraige, *Engineering Mechanics: Dynamics* (8th ed., SI) | Sec. 7/7–7/9 (3D angular momentum, KE, equations of motion) | Sections 1, 2 |
| Meriam & Kraige, *Engineering Mechanics: Dynamics* (8th ed., SI) | Sec. 7/11 (Steady precession, ship pitching, grinding mill) | Sections 4, 6 (Examples 6, 9, 10) |
| Beer, Johnston, Cornwell & Self, *Vector Mechanics: Dynamics* (12th ed.) | Sec. 18.2, 18.4, 18.6, 18.8 (Principal axes, Euler eqs., rotor balancing) | Sections 1, 2 (Examples 2, 4) |
| Beer, Johnston, Cornwell & Self, *Vector Mechanics: Dynamics* (12th ed.) | Sec. 18.9–18.11 (Eulerian angles, steady precession, torque-free motion) | Sections 3, 4, 5 (Example 7) |
| Greenwood, *Principles of Dynamics* (2nd ed.) | Sec. 8-2, 8-4, 8-5 (Principal axes, torque-free stability, heavy top) | Sections 1, 4, 5 (Example 8) |
| Goldstein, Poole & Safko, *Classical Mechanics* (3rd ed.) | Sec. 4.4, 5.4, 5.6–5.7 (3-1-3 Euler angles, Poinsot polhodes, heavy top) | Sections 3, 4, 5 (Examples 6, 8) |

### Figure Specifications (`Images/`)

| File | Section | Basis |
|---|---|---|
| `gyro-01-inertia-tensor-principal-axes.webp` | Section 1 | Bent-rod 3D assembly showing $\boldsymbol{\omega}$ vs. $\mathbf{H}_O$ misalignment (Example 1) and principal-axis inertia ellipse rotation (Example 2) |
| `gyro-02-euler-equations-rotor-balancing.webp` | Section 2 | Skewed thin disk dynamic bearing reactions on an accelerating shaft (Example 3) and two-plane balancing vector diagram (Example 4) |
| `gyro-03-euler-angles-gimbal-frame.webp` | Section 3 | 3-1-3 ($Z$-$x$-$z$) Euler angles $(\psi, \theta, \phi)$, space-fixed $XYZ$, line of nodes $x$, and body spin axis $z$ |
| `gyro-04-heavy-top-precession-nutation.webp` | Section 4 | Heavy top slow/fast precession roots $\Omega_{p,\pm}$ vs. $\omega_z$ with threshold $\omega_{z,\min}$ (Example 6) and wavy/cusped/looped nutation paths |
| `gyro-05-torque-free-cones-stability.webp` | Section 5 | Oblate direct vs. prolate retrograde space/body cones and Poinsot polhode trajectories on the angular-momentum sphere (Example 8) |
| `gyro-06-engineering-gyroscopic-apps.webp` | Section 6 | Ship steam turbine in harmonic pitching waves (Example 9) and edge-runner grinding mill FBD showing gyroscopic bed-force boost (Example 10) |

[^inertia-sign]: Hibbeler, Meriam & Kraige, and Beer & Johnston all define $I_{xy} = +\int xy\,dm$ and place minus signs on the off-diagonal terms of $[I]$. Some physics texts (including Goldstein) absorb the minus sign into $I_{xy} = -\int xy\,dm$ so that $[I]$ has positive signs everywhere. Both conventions yield identical physical vectors $\mathbf{H}$ and $\mathbf{M}$ as long as one convention is used consistently. *(Hibbeler Sec. 21.1; Goldstein Sec. 5.3)*

[^euler-angle-seq]: Aerospace flight dynamics often uses Tait-Bryan (3-2-1 yaw-pitch-roll) angles instead of classical 3-1-3 ($Z$-$x$-$z$) Euler angles because 3-2-1 avoids gimbal lock at level flight ($\theta = 0$). Classical 3-1-3 angles remain standard for spinning tops and axisymmetric gyroscopes because $\theta = 0$ aligns cleanly with the symmetry axis. *(Greenwood Sec. 8-4; Goldstein Sec. 4.4)*

[^explorer-1]: The first U.S. satellite, *Explorer 1* (launched 1958), was a slender prolate cylinder spun about its minimum-inertia axis $I_1$. Flexible wire whip antennas dissipated vibrational energy at constant angular momentum, causing the satellite to transition into an unintended flat end-over-end tumble about its maximum-inertia axis $I_3$ within hours of orbit insertion. *(Greenwood Sec. 8-4)*
