---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics"
subtopic:
  - "2-DOF/MDOF, vibration absorbers & isolation"
  - "Machinery fault diagnostics (FFT, unbalance, bearings)"
concepts:
  - matrix equations of motion via Newton-Euler, influence coefficients, and Lagrange's equations with Rayleigh dissipation
  - static coupling, dynamic coupling, principal coordinates, and nodal point locations in 2-DOF systems
  - generalized eigenvalue problem, semidefinite rigid-body modes, mass and stiffness orthogonality, and modal matrix normalization
  - modal decoupling of free and forced MDOF vibration, driving-point vs. transfer FRFs, and antiresonances
  - Rayleigh proportional damping calibration and general viscous damping in state space
  - approximate and numerical MDOF methods (Stodola-Vianello matrix iteration and Holzer torsional tabulation)
  - undamped Frahm dynamic vibration absorber, anti-resonance force cancellation, split-peak hazard, and safe speed bandwidth
  - damped dynamic vibration absorber via Den Hartog fixed-points theory, optimal tuning, optimal damping, and centrifugal pendulum absorbers
  - vibration transducer selection (eddy-current proximity probe, velocity pickup, piezoelectric accelerometer) and FFT signal processing
  - ISO 20816-3:2022 broadband RMS velocity severity zones for industrial rotating machinery
  - spectral and phase fault diagnostics (unbalance, misalignment, looseness, oil whirl/whip, shaft rub, electrical faults, GMF sidebands, and rolling-element bearing BPFO/BPFI/BSF/FTF)
sources:
  - "Rao, Singiresu S., Vibration of Continuous Systems (2nd ed., John Wiley & Sons, 2019), Sec. 2.2 (pp. 43-60)"
  - "Rao, Singiresu S., Mechanical Vibrations (6th ed., Pearson, 2017), Ch. 5-7, 9-10 (cited by section)"
  - "Thomson, W. T. & Dahleh, M. D., Theory of Vibration with Applications (5th ed., Prentice Hall, 1998), Ch. 5-7 (cited by section)"
  - "Den Hartog, J. P., Mechanical Vibrations (4th ed., Dover, 1985), Ch. 3 Dynamic Vibration Absorbers (cited by section)"
  - "Inman, D. J., Engineering Vibration (4th ed., Pearson, 2014), Ch. 4-5 (cited by section)"
  - "Yelve, N. P. & Naskar, S. (eds.), Vibration Engineering: Modeling, Simulation, Experimentation, and Applications (CRC Press, 2024), Ch. 1 (pp. 1-11)"
  - "ISO 20816-3:2022, Mechanical vibration - Measurement and evaluation of machine vibration - Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min"
status: unread
board-subject: MD
tags:
  - vibration-engineering
  - mdof
  - modal-analysis
  - tuned-vibration-absorber
  - den-hartog
  - machinery-diagnostics
  - fft-spectrum
  - bearing-faults
  - iso-20816
  - reading-pack
needs:
  - "[[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]]"
  - "[[Advanced math- matrices, vectors & complex numbers]]"
---

# Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics

> [!abstract] Overview
> - **Section 1 (MDOF equations of motion and coordinate coupling):** Newton-Euler matrix formulation, Lagrange's equations with Rayleigh's dissipation function, static vs. dynamic coupling in $[K]$ and $[M]$, and nodal points of coupled 2-DOF motion (Worked Example 1).
> - **Section 2 (Generalized eigenvalue problem and modal decoupling):** characteristic equation $\det([K] - \omega^2[M]) = 0$, rigid-body semidefinite modes, mass and stiffness orthogonality, $M$-orthonormal modal matrix $[P]$, and uncoupled free-vibration modal synthesis (Worked Example 2).
> - **Section 3 (Forced MDOF response, damping models, and numerical methods):** modal forced superposition, driving-point antiresonances vs. transfer FRFs, Rayleigh proportional damping $[C] = \alpha[M] + \beta[K]$, general viscous state-space form, Stodola-Vianello matrix iteration, and Holzer's torsional tabulation (Worked Example 3).
> - **Section 4 (Undamped Frahm dynamic vibration absorber):** inertial force cancellation at $\omega_a = \omega$, absorber stroke and spring force sizing, split-peak natural frequencies as a function of mass ratio $\mu$, and the usable suppression speed band (Worked Example 4).
> - **Section 5 (Den Hartog optimal damped absorber and variable-speed absorbers):** fixed-points $P$ and $Q$ invariant to damping, optimal tuning $f_{\text{opt}} = 1/(1+\mu)$ and optimal damping $\zeta_{\text{opt}}$, centrifugal pendulum order-tuned absorbers, and passive vs. active control (Worked Example 5).
> - **Section 6 (Transducers, FFT signal processing, and ISO 20816-3):** proximity probes, velocity pickups, and piezoelectric accelerometers; Nyquist sampling, frequency resolution $\Delta f = 1/T$, leakage and windowing; broadband RMS velocity and ISO 20816-3:2022 Zones A through D (Worked Example 6).
> - **Section 7 (Rotating machinery fault diagnostics):** spectral and phase signatures for unbalance, misalignment, looseness, oil whirl/whip, shaft rub, and electrical faults; gearbox GMF and sidebands; rolling-element bearing FTF, BPFO, BPFI, and BSF across the four failure stages (Worked Example 7).
> - **Section 8 and Guides:** seven folded self-checks, a 3-minute Board-Exam Solving Guide, grouped formula sheet (Appendix A), board traps (Appendix B), and source index with figure inventory (Appendix C).

**Sources.** Singiresu S. Rao, *Vibration of Continuous Systems* (2nd ed., John Wiley & Sons, 2019), Section 2.2 (pp. 43 to 60), cited as *(Rao 2019, Sec. 2.2.n, p. k)*; Singiresu S. Rao, *Mechanical Vibrations* (6th ed., Pearson, 2017), Chapters 5 to 7 and 9 to 10, cited as *(Rao MV, Sec. n.m)*; William T. Thomson and Marie Dillon Dahleh, *Theory of Vibration with Applications* (5th ed., Prentice Hall, 1998), Chapters 5 to 7, cited as *(Thomson & Dahleh, Sec. n.m)*; J. P. Den Hartog, *Mechanical Vibrations* (4th ed., Dover, 1985), Chapter 3, cited as *(Den Hartog, Sec. 3.n)*; Daniel J. Inman, *Engineering Vibration* (4th ed., Pearson, 2014), Chapters 4 and 5, cited as *(Inman, Sec. n.m)*; Nitesh P. Yelve and Susmita Naskar (eds.), *Vibration Engineering* (CRC Press, 2024), Chapter 1 (pp. 1 to 11), cited as *(Yelve & Naskar 2024, Ch. 1, p. k)*; and ISO 20816-3:2022 for industrial machinery vibration severity evaluation.

**How to read this pack.** Sections 1 through 3 extend single-degree-of-freedom dynamics into multi-degree-of-freedom matrix mechanics, eigenvalues, modal decoupling, and torsional/numerical methods. Sections 4 and 5 apply 2-DOF dynamics directly to vibration suppression through undamped Frahm absorbers, Den Hartog damped absorbers, and centrifugal pendulum absorbers. Sections 6 and 7 translate vibration theory into plant-floor condition monitoring, FFT spectral analysis, ISO 20816-3 grading, and component-level fault isolation.

**Assumed background.** Forced SDOF harmonic response, magnification factor $M(r)$, complex frequency response functions $H(\omega)$, transmissibility $T_r$, rotating unbalance, and Rayleigh/Dunkerley bounds from [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]]; matrix operations, determinants, symmetric matrix eigenvalues, eigenvectors, and orthogonal diagonalization from [[Advanced math- matrices, vectors & complex numbers]].

## 1. Equations of motion for MDOF systems: Lagrange's equations and coordinate coupling

A pump-motor skid bolted to four elastomer mounts does not only bob up and down like a textbook SDOF mass. When the front mounts are softer than the rear mounts, or when the center of gravity sits off-center, a vertical bump makes the skid simultaneously bounce and pitch. Likewise, a marine diesel crankshaft carrying three flywheels can twist in several distinct shapes at different frequencies. Any system that requires $n$ independent coordinates $x_1(t), x_2(t), \dots, x_n(t)$ to specify its configuration at every instant is an **$n$-degree-of-freedom (MDOF) system**, and it possesses $n$ natural frequencies and $n$ natural mode shapes. *(Rao 2019, Sec. 2.2, pp. 43 to 45; Rao MV, Sec. 5.1)*

### 1.1 Matrix equations of motion via Newton-Euler and influence coefficients

Writing Newton's second law for each mass (or Euler's moment equation for each rigid-body rotation) produces a coupled set of $n$ linear second-order ODEs that reduces cleanly into one matrix equation *(Rao 2019, Sec. 2.2, Eq. 2.75, p. 43)*:

$$[M]\ddot{\mathbf{x}}(t) + [C]\dot{\mathbf{x}}(t) + [K]\mathbf{x}(t) = \mathbf{F}(t)$$

where $\mathbf{x}(t) = \{x_1, x_2, \dots, x_n\}^T$ is the displacement vector, $\mathbf{F}(t)$ is the external force vector, $[M]$ is the $n \times n$ **mass (inertia) matrix**, $[C]$ is the **viscous damping matrix**, and $[K]$ is the **stiffness matrix**. For linear conservative structures obeying Maxwell's reciprocity theorem, both $[M]$ and $[K]$ are **real and symmetric** ($m_{ij} = m_{ji}$ and $k_{ij} = k_{ji}$).

Each stiffness influence coefficient $k_{ij}$ has a direct physical test: **hold every coordinate at zero except $x_j = 1$, and $k_{ij}$ is the static force required at coordinate $i$ to hold that deformed shape**. Conversely, the **flexibility matrix** $[A] = [K]^{-1}$ holds the flexibility influence coefficients $a_{ij}$ (already used for multi-rotor shafts in [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]]): apply a unit static force $F_j = 1$ at coordinate $j$ with all other forces zero, and $a_{ij}$ is the resulting static deflection at coordinate $i$. Because static beam deflections are often easier to write than multi-constraint stiffnesses, engineers assemble $[A]$ first and invert it (or work directly with $[A][M]$ in matrix iteration). *(Rao 2019, Sec. 2.2, pp. 43 to 45; Rao MV, Sec. 6.3 to 6.4)*

> [!info] Stiffness vs. flexibility influence coefficients
> The **stiffness influence coefficient** $k_{ij}$ is the force required at station $i$ to produce a unit displacement at station $j$ ($x_j = 1$) while all other stations remain locked ($x_{k \neq j} = 0$). The **flexibility influence coefficient** $a_{ij}$ is the displacement at station $i$ caused by a unit force applied at station $j$ ($F_j = 1$) with all other forces zero.
>
> Both matrices are symmetric ($k_{ij} = k_{ji}$, $a_{ij} = a_{ji}$) and inverse to each other: $[K][A] = [I]$ whenever $[K]$ is nonsingular (no rigid-body motion).
>
> Units: $k_{ij}$ in $\text{N/m}$ (or $\text{N}\cdot\text{m/rad}$); $a_{ij}$ in $\text{m/N}$ (or $\text{rad/(N}\cdot\text{m)}$).
>
> *(Rao MV, Sec. 6.3 to 6.4; Thomson & Dahleh, Sec. 6.1 to 6.2)*

### 1.2 Lagrange's equations and the Rayleigh dissipation function

Drawing free-body diagrams for linked bars, gear trains, or bouncing-and-pitching skids quickly invites sign errors in internal reaction forces. **Lagrange's equations** bypass all workless constraint forces by operating purely on scalar energies expressed in any set of $n$ independent **generalized coordinates** $q_1, q_2, \dots, q_n$ *(Rao MV, Sec. 6.6; Thomson & Dahleh, Sec. 6.6)*:

$$\frac{d}{dt}\!\left(\frac{\partial T}{\partial \dot{q}_i}\right) - \frac{\partial T}{\partial q_i} + \frac{\partial \mathcal{D}}{\partial \dot{q}_i} + \frac{\partial V}{\partial q_i} = Q_i, \qquad i = 1, 2, \dots, n$$

where $T$ is total kinetic energy, $V$ is total elastic and gravitational potential energy, $\mathcal{D}$ is the **Rayleigh dissipation function** for viscous dampers, and $Q_i$ is the generalized non-conservative external force computed from virtual work $\delta W_{\text{nc}} = \sum_{i=1}^n Q_i\,\delta q_i$. Near a stable equilibrium, the three scalar energy functions take exact quadratic forms:

$$T = \frac{1}{2}\dot{\mathbf{q}}^T [M] \dot{\mathbf{q}}, \qquad V = \frac{1}{2}\mathbf{q}^T [K] \mathbf{q}, \qquad \mathcal{D} = \frac{1}{2}\dot{\mathbf{q}}^T [C] \dot{\mathbf{q}}$$

For a viscous damper $c$ spanning two coordinates $x_1$ and $x_2$, its contribution to $\mathcal{D}$ is $\frac{1}{2}c(\dot{x}_2 - \dot{x}_1)^2$. Differentiating $T$, $V$, and $\mathcal{D}$ automatically populates the symmetric $[M]$, $[K]$, and $[C]$ matrices without ever solving for pin reactions.

> [!tip] Quick fact
> In quadratic form $V = \frac{1}{2}\sum k_{ii}q_i^2 + \sum_{i < j} k_{ij} q_i q_j$, each diagonal entry $k_{ii}$ is **twice** the coefficient of $q_i^2$, while each off-diagonal entry $k_{ij}$ ($i \neq j$) equals the coefficient of the cross-term $q_i q_j$ directly (without multiplying by 2, because $k_{ij}q_i q_j + k_{ji}q_j q_i = 2k_{ij}q_i q_j$).

### 1.3 Static coupling, dynamic coupling, and principal coordinates

Coupling is **not an intrinsic property of the physical machine**; it is a property of the coordinate system you choose to describe that machine *(Rao MV, Sec. 5.5; Thomson & Dahleh, Sec. 5.3)*:

| Coupling type | Matrix signature | Physical meaning | Example |
|---|---|---|---|
| **Static (elastic) coupling** | Off-diagonal terms in $[K]$ ($k_{ij} \neq 0$); $[M]$ is diagonal | Applying a static force along $q_1$ causes deflection in $q_2$ | Machine skid described at its CG ($x, \theta$) when $k_1 \ell_1 \neq k_2 \ell_2$ |
| **Dynamic (inertial) coupling** | Off-diagonal terms in $[M]$ ($m_{ij} \neq 0$); $[K]$ is diagonal | Accelerating along $q_1$ induces inertial reaction along $q_2$ | Machine skid described at its elastic center (where $k_{x\theta} = 0$) away from the CG |
| **Both static and dynamic** | Off-diagonal terms in both $[M]$ and $[K]$ | General arbitrary reference point | Skid measured at one end mount instead of CG or elastic center |
| **Principal (modal) coordinates** | Both $[M]$ and $[K]$ are strictly diagonal | Coordinates are completely independent SDOF oscillators | Modal coordinates $q_i(t)$ obtained from the eigenvector transformation (Section 2) |

For a rigid skid of mass $m$ and centroidal mass moment of inertia $J_G$ supported by front spring $k_1$ at distance $\ell_1$ left of CG and rear spring $k_2$ at distance $\ell_2$ right of CG, measuring vertical bounce $x$ at the CG and pitch $\theta$ (positive counterclockwise, lifting the rear end) makes the kinetic energy purely diagonal: $T = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}J_G\dot{\theta}^2$. The spring deflections are $x_1 = x - \ell_1\theta$ and $x_2 = x + \ell_2\theta$, giving potential energy:

$$V = \frac{1}{2}k_1(x - \ell_1\theta)^2 + \frac{1}{2}k_2(x + \ell_2\theta)^2 = \frac{1}{2}(k_1 + k_2)x^2 + (k_2\ell_2 - k_1\ell_1)x\theta + \frac{1}{2}(k_1\ell_1^2 + k_2\ell_2^2)\theta^2$$

Notice that bounce and pitch uncouple completely at the CG if and only if $k_1\ell_1 = k_2\ell_2$. When $k_1\ell_1 \neq k_2\ell_2$, each normal mode is a rigid-body rotation about a stationary **nodal point** located at signed position $s_{\text{node}} = -x/\theta$ from the CG (where vertical deflection $y(s) = x + s\theta = 0$).

![[mdof-01-2dof-coupling-modes.webp|480]]
*2-DOF machine skid on asymmetric isolators: (a) physical coordinates $x(t)$ and $\theta(t)$ at CG; (b) coupled bounce-dominant and pitch-dominant mode shapes with their nodal points. Computed from Worked Example 1.*

> [!example] Worked Example 1. 2-DOF machine skid bounce-and-pitch via Lagrange's equations
> A rigid compressor skid has mass $m = 1200\ \text{kg}$ and centroidal pitch inertia $J_G = 450\ \text{kg}\cdot\text{m}^2$. It rests on a front isolator bank of stiffness $k_1 = 180\ \text{kN/m}$ at $\ell_1 = 0.80\ \text{m}$ ahead of the CG and a rear isolator bank of stiffness $k_2 = 240\ \text{kN/m}$ at $\ell_2 = 1.00\ \text{m}$ behind the CG. Using Lagrange's equations with CG coordinates $(x, \theta)$, find: (a) the mass and stiffness matrices, (b) the two natural frequencies in $\text{rad/s}$ and $\text{Hz}$, and (c) the mode shapes and nodal point locations along the skid.
>
> **Basis.** Small pitch angles ($\sin\theta \approx \theta$), linear massless springs, undamped free vibration, positive $x$ upward and positive $\theta$ lifting the rear ($\ell_2$) end.
>
> **Step 1. Assemble $[M]$ and $[K]$ from kinetic and potential energy.**
> $$T = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}J_G\dot{\theta}^2 \implies [M] = \begin{bmatrix} 1200\ \text{kg} & 0 \\ 0 & 450\ \text{kg}\cdot\text{m}^2 \end{bmatrix}$$
> $$k_{xx} = k_1 + k_2 = 180 + 240 = 420.0\ \text{kN/m}$$
> $$k_{x\theta} = k_2\ell_2 - k_1\ell_1 = (240\ \text{kN/m})(1.00\ \text{m}) - (180\ \text{kN/m})(0.80\ \text{m}) = 240 - 144 = 96.0\ \text{kN}$$
> $$k_{\theta\theta} = k_1\ell_1^2 + k_2\ell_2^2 = (180\ \text{kN/m})(0.80\ \text{m})^2 + (240\ \text{kN/m})(1.00\ \text{m})^2 = 115.2 + 240.0 = 355.2\ \text{kN}\cdot\text{m/rad}$$
> Because $k_{x\theta} = 96.0\ \text{kN} \neq 0$ while $[M]$ is diagonal, the system is **statically coupled** in CG coordinates.
>
> **Step 2. Solve the characteristic equation $\det([K] - \omega^2[M]) = 0$.**
> $$\det\begin{bmatrix} 420{,}000 - 1200\omega^2 & 96{,}000 \\ 96{,}000 & 355{,}200 - 450\omega^2 \end{bmatrix} = 0$$
> Dividing row 1 by $1200$ and row 2 by $450$ simplifies the quadratic in $\lambda = \omega^2$:
> $$(350 - \lambda)(789.333 - \lambda) - \frac{96{,}000^2}{(1200)(450)} = 0$$
> $$\lambda^2 - 1139.333\lambda + 276{,}266.7 - 17{,}066.7 = 0 \implies \lambda^2 - 1139.333\lambda + 259{,}200 = 0$$
> $$\lambda_{1,2} = \frac{1139.333 \pm \sqrt{1139.333^2 - 4(259{,}200)}}{2} = \frac{1139.333 \pm 511.156}{2}$$
> $$\omega_1^2 = 314.089\ \text{rad}^2/\text{s}^2 \implies \omega_1 = 17.723\ \text{rad/s}, \quad f_1 = \frac{17.723}{2\pi} = 2.821\ \text{Hz}$$
> $$\omega_2^2 = 825.245\ \text{rad}^2/\text{s}^2 \implies \omega_2 = 28.727\ \text{rad/s}, \quad f_2 = \frac{28.727}{2\pi} = 4.572\ \text{Hz}$$
>
> **Step 3. Find the mode shapes and nodal locations.**
> From row 1, $(420{,}000 - 1200\omega_i^2)X_i + 96{,}000\,\Theta_i = 0 \implies \dfrac{\Theta_i}{X_i} = -\dfrac{420{,}000 - 1200\omega_i^2}{96{,}000}$:
> - **Mode 1 ($\omega_1^2 = 314.089$):** $\dfrac{\Theta_1}{X_1} = -\dfrac{420{,}000 - 376{,}906}{96{,}000} = -0.4489\ \text{rad/m}$. The node sits at $s_{\text{node},1} = -X_1/\Theta_1 = +2.228\ \text{m}$ behind the CG (outside the skid, so the entire skid moves mostly up and down: bounce-dominant).
> - **Mode 2 ($\omega_2^2 = 825.245$):** $\dfrac{\Theta_2}{X_2} = -\dfrac{420{,}000 - 990{,}294}{96{,}000} = +5.9406\ \text{rad/m}$. The node sits at $s_{\text{node},2} = -X_2/\Theta_2 = -0.168\ \text{m}$ ahead of the CG (inside the skid near the CG: pitch-dominant).
>
> > [!success] Answer
> > (a) $[M] = \text{diag}(1200\ \text{kg},\ 450\ \text{kg}\cdot\text{m}^2)$, $[K] = \begin{bmatrix} 420.0 & 96.0 \\ 96.0 & 355.2 \end{bmatrix}\ \text{kN}$ (SI units $\text{N/m}$, $\text{N}$, $\text{N}\cdot\text{m/rad}$).
> > (b) $\omega_1 = 17.72\ \text{rad/s}$ ($f_1 = 2.82\ \text{Hz}$) and $\omega_2 = 28.73\ \text{rad/s}$ ($f_2 = 4.57\ \text{Hz}$).
> > (c) Mode 1: $\mathbf{u}^{(1)} = \{1,\ -0.449\ \text{rad/m}\}^T$, node at $s_1 = +2.23\ \text{m}$ (bounce-dominant); Mode 2: $\mathbf{u}^{(2)} = \{1,\ +5.941\ \text{rad/m}\}^T$, node at $s_2 = -0.168\ \text{m}$ (pitch-dominant).

---

## 2. Generalized eigenvalue problem, mode orthogonality, and modal decoupling

In physical coordinates $\mathbf{x}(t)$, every mass pulls on its neighbors through off-diagonal entries in $[K]$ or $[M]$, so the $n$ differential equations must be solved simultaneously. The core insight of modal analysis (building directly on the Spectral Theorem from [[Advanced math- matrices, vectors & complex numbers]]) is that **every undamped MDOF vibration is simply a linear superposition of $n$ independent SDOF oscillators** vibrating at the system's natural frequencies. Finding those independent oscillators is a generalized eigenvalue problem. *(Rao 2019, Sec. 2.2.1 to 2.2.3, pp. 45 to 52)*

### 2.1 Generalized eigenvalue problem and semidefinite (rigid-body) systems

Assuming synchronous harmonic free vibration $\mathbf{x}(t) = \mathbf{X}\cos(\omega t - \phi)$ in $[M]\ddot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{0}$ yields the **generalized eigenvalue problem** *(Rao 2019, Sec. 2.2.1, Eq. 2.79, p. 45)*:

$$([K] - \omega^2[M])\mathbf{X} = \mathbf{0}$$

For a nontrivial mode shape $\mathbf{X} \neq \mathbf{0}$, the determinant must vanish:

$$\det([K] - \omega^2[M]) = 0$$

Expanding this determinant produces an $n$-th degree polynomial in $\lambda = \omega^2$ called the **characteristic (frequency) equation**. Because $[M]$ is symmetric positive definite (kinetic energy $T > 0$ for any nonzero motion) and $[K]$ is symmetric positive semidefinite (potential energy $V \ge 0$), all $n$ eigenvalues $\lambda_i = \omega_i^2$ are guaranteed to be **real and nonnegative**, and all mode-shape vectors $\mathbf{X}^{(i)}$ are real.

> [!info] Semidefinite (unrestrained) system
> A **semidefinite system** is an MDOF system that is not anchored to ground, such as a free-free torsional rotor shaft, an aircraft in flight, or two coupled railway cars.
>
> Because the entire system can translate or rotate as a rigid body without stretching any spring ($V = 0$ for nonzero displacement), $[K]$ is singular ($\det[K] = 0$), yielding at least one zero eigenvalue $\omega_1 = 0$ with a **rigid-body mode** (e.g., $\mathbf{X}^{(1)} = \{1, 1, \dots, 1\}^T$). The remaining $n - 1$ modes are elastic deformation modes with $\omega_i > 0$.
>
> *(Rao MV, Sec. 5.7 and 6.11; Thomson & Dahleh, Sec. 5.5)*

> [!tip] Quick fact
> An unrestrained 3-rotor torsional shaft has 3 DOFs, so its characteristic equation yields $\omega_1 = 0$ (rigid-body spin of all three rotors together) plus **two** elastic torsional natural frequencies ($\omega_2 > 0$ and $\omega_3 > 0$). Factoring out $\omega^2 = 0$ immediately reduces the cubic frequency equation to a quadratic.

### 2.2 Mass and stiffness orthogonality, and modal matrix normalization

For any two distinct modes $i \neq j$ ($\omega_i \neq \omega_j$), pre-multiplying $[K]\mathbf{X}^{(i)} = \omega_i^2[M]\mathbf{X}^{(i)}$ by $(\mathbf{X}^{(j)})^T$ and subtracting the transpose of the mode-$j$ equation proves that **normal modes are orthogonal with respect to both $[M]$ and $[K]$** *(Rao 2019, Sec. 2.2.2, Eqs. 2.82 to 2.86, pp. 46 to 47)*:

$$(\mathbf{X}^{(j)})^T [M] \mathbf{X}^{(i)} = 0 \qquad \text{and} \qquad (\mathbf{X}^{(j)})^T [K] \mathbf{X}^{(i)} = 0 \qquad (i \neq j)$$

Note that mode shapes are **not** ordinarily geometrically perpendicular ($\mathbf{X}^{(j)T}\mathbf{X}^{(i)} \neq 0$ unless $[M]$ is a scalar multiple of $[I]$); they are weighted-orthogonal through the mass and stiffness matrices.

Because an eigenvector $\mathbf{X}^{(i)}$ is defined only up to an arbitrary scalar multiplier, engineers normalize each mode vector so that its **generalized (modal) mass** equals unity:

$$\mathbf{P}^{(i)} = \frac{\mathbf{X}^{(i)}}{\sqrt{(\mathbf{X}^{(i)})^T [M] \mathbf{X}^{(i)}}}$$

Stacking the $n$ mass-normalized mode vectors as columns forms the **$M$-orthonormal modal matrix** $[P] = \begin{bmatrix} \mathbf{P}^{(1)} & \mathbf{P}^{(2)} & \cdots & \mathbf{P}^{(n)} \end{bmatrix}$. By orthogonality, $[P]$ simultaneously diagonalizes both $[M]$ and $[K]$ *(Rao 2019, Sec. 2.2.3, Eqs. 2.89 to 2.91, p. 47)*:

$$[P]^T [M] [P] = [I] \qquad \text{and} \qquad [P]^T [K] [P] = [\Lambda] = \text{diag}(\omega_1^2, \omega_2^2, \dots, \omega_n^2)$$

### 2.3 Free vibration via modal analysis

By the **expansion theorem**, any physical displacement vector $\mathbf{x}(t)$ can be written as a linear combination of the $n$ normal modes using the modal coordinate vector $\mathbf{q}(t)$ *(Rao 2019, Sec. 2.2.3, Eqs. 2.88 to 2.97, pp. 47 to 49)*:

$$\mathbf{x}(t) = [P]\mathbf{q}(t) = \sum_{i=1}^n \mathbf{P}^{(i)} q_i(t)$$

Substituting $\mathbf{x} = [P]\mathbf{q}$ into $[M]\ddot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{0}$ and pre-multiplying by $[P]^T$ decouples the system into $n$ independent SDOF equations:

$$\ddot{q}_i(t) + \omega_i^2 q_i(t) = 0, \qquad i = 1, 2, \dots, n$$

Each modal oscillator has the closed-form SDOF free-vibration solution:

$$q_i(t) = q_i(0)\cos(\omega_i t) + \frac{\dot{q}_i(0)}{\omega_i}\sin(\omega_i t)$$

To convert the physical initial conditions $\mathbf{x}(0)$ and $\dot{\mathbf{x}}(0)$ into modal initial conditions without inverting $[P]$, pre-multiply $\mathbf{x}(0) = [P]\mathbf{q}(0)$ by $[P]^T[M]$ and use $[P]^T[M][P] = [I]$:

$$\mathbf{q}(0) = [P]^T [M] \mathbf{x}(0), \qquad \dot{\mathbf{q}}(0) = [P]^T [M] \dot{\mathbf{x}}(0)$$

This clean matrix product avoids ever computing $[P]^{-1}$ explicitly.

![[mdof-02-modal-decoupling-response.webp|480]]
*Modal decoupling of the 2-DOF system in Rao 2019 Example 2.2: (a) independent SDOF modal coordinates $q_1(t)$ and $q_2(t)$; (b) reconstructed physical displacements $x_1(t)$ and $x_2(t)$ showing multi-frequency superposition.*

> [!example] Worked Example 2. Free vibration of a 2-DOF system by modal analysis (Rao 2019, Example 2.2, pp. 49 to 52)
> Find the free-vibration response $\mathbf{x}(t)$ of the two-mass, three-spring system (masses $m_1 = 2\ \text{kg}$ and $m_2 = 5\ \text{kg}$ connected in series between fixed walls by $k_1 = 10\ \text{N/m}$, $k_2 = 20\ \text{N/m}$, and $k_3 = 5\ \text{N/m}$) for initial conditions $x_1(0) = 0.1\ \text{m}$, $x_2(0) = 0$, $\dot{x}_1(0) = 0$, and $\dot{x}_2(0) = 5\ \text{m/s}$.
>
> **Basis.** Undamped linear springs, horizontal frictionless motion, $M$-orthonormal modal matrix $[P]$. *(Rao 2019, Sec. 2.2.3, Example 2.2, pp. 49 to 52)*
>
> **Step 1. Write $[M]$, $[K]$, and solve the eigenvalue problem.**
> $$[M] = \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}\ \text{kg}, \qquad [K] = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 + k_3 \end{bmatrix} = \begin{bmatrix} 30 & -20 \\ -20 & 25 \end{bmatrix}\ \text{N/m}$$
> $$\det([K] - \omega^2[M]) = (30 - 2\omega^2)(25 - 5\omega^2) - (-20)^2 = 10\omega^4 - 200\omega^2 + 350 = 0$$
> Dividing by $10$ gives $\omega^4 - 20\omega^2 + 35 = 0$:
> $$\omega_{1,2}^2 = \frac{20 \pm \sqrt{400 - 140}}{2} = 10 \pm \sqrt{65}$$
> $$\omega_1^2 = 1.9377\ \text{rad}^2/\text{s}^2 \implies \omega_1 = 1.3920\ \text{rad/s}$$
> $$\omega_2^2 = 18.0623\ \text{rad}^2/\text{s}^2 \implies \omega_2 = 4.2500\ \text{rad/s}$$
>
> **Step 2. Compute mode shapes and $M$-orthonormalize into $[P]$.**
> From row 1, $(30 - 2\omega_i^2)X_1^{(i)} - 20 X_2^{(i)} = 0 \implies r_i = \dfrac{X_2^{(i)}}{X_1^{(i)}} = \dfrac{30 - 2\omega_i^2}{20}$:
> - **Mode 1:** $r_1 = \dfrac{30 - 2(1.9377)}{20} = +1.3062$ (masses move in phase). Setting $\mathbf{X}^{(1)} = \{1,\ 1.3062\}^T$:
>   $$M_1 = (\mathbf{X}^{(1)})^T [M] \mathbf{X}^{(1)} = 2(1)^2 + 5(1.3062)^2 = 10.5311\ \text{kg} \implies \sqrt{M_1} = 3.2452\ \text{kg}^{1/2}$$
>   $$\mathbf{P}^{(1)} = \frac{1}{3.2452}\begin{Bmatrix} 1 \\ 1.3062 \end{Bmatrix} = \begin{Bmatrix} 0.3082 \\ 0.4025 \end{Bmatrix}\ \text{kg}^{-1/2}$$
> - **Mode 2:** $r_2 = \dfrac{30 - 2(18.0623)}{20} = -0.3062$ (masses move out of phase). Setting $\mathbf{X}^{(2)} = \{1,\ -0.3062\}^T$:
>   $$M_2 = (\mathbf{X}^{(2)})^T [M] \mathbf{X}^{(2)} = 2(1)^2 + 5(-0.3062)^2 = 2.4689\ \text{kg} \implies \sqrt{M_2} = 1.5713\ \text{kg}^{1/2}$$
>   $$\mathbf{P}^{(2)} = \frac{1}{1.5713}\begin{Bmatrix} 1 \\ -0.3062 \end{Bmatrix} = \begin{Bmatrix} 0.6364 \\ -0.1949 \end{Bmatrix}\ \text{kg}^{-1/2}$$
> $$[P] = \begin{bmatrix} 0.3082 & 0.6364 \\ 0.4025 & -0.1949 \end{bmatrix}\ \text{kg}^{-1/2}$$
>
> **Step 3. Transform initial conditions to modal coordinates.**
> $$\mathbf{q}(0) = [P]^T [M] \mathbf{x}(0) = \begin{bmatrix} 0.3082 & 0.4025 \\ 0.6364 & -0.1949 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}\begin{Bmatrix} 0.1 \\ 0 \end{Bmatrix} = \begin{Bmatrix} 0.06163 \\ 0.12729 \end{Bmatrix}\ \text{kg}^{1/2}\cdot\text{m}$$
> $$\dot{\mathbf{q}}(0) = [P]^T [M] \dot{\mathbf{x}}(0) = \begin{bmatrix} 0.3082 & 0.4025 \\ 0.6364 & -0.1949 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}\begin{Bmatrix} 0 \\ 5 \end{Bmatrix} = \begin{Bmatrix} 10.0629 \\ -4.8723 \end{Bmatrix}\ \text{kg}^{1/2}\cdot\text{m/s}$$
>
> **Step 4. Solve uncoupled modal ODEs and transform back via $\mathbf{x}(t) = [P]\mathbf{q}(t)$.**
> $$q_1(t) = 0.06163\cos(1.3920t) + \frac{10.0629}{1.3920}\sin(1.3920t) = 0.06163\cos(1.3920t) + 7.2289\sin(1.3920t)$$
> $$q_2(t) = 0.12729\cos(4.2500t) - \frac{4.8723}{4.2500}\sin(4.2500t) = 0.12729\cos(4.2500t) - 1.1464\sin(4.2500t)$$
> Multiplying by $[P]$ recovers $x_1(t) = 0.3082 q_1(t) + 0.6364 q_2(t)$ and $x_2(t) = 0.4025 q_1(t) - 0.1949 q_2(t)$. Checking $t = 0$: $x_1(0) = 0.0190 + 0.0810 = 0.1000\ \text{m}$ and $x_2(0) = 0.0248 - 0.0248 = 0\ \text{m}$.
>
> > [!success] Answer
> > $x_1(t) = 0.0190\cos(1.392t) + 2.228\sin(1.392t) + 0.0810\cos(4.250t) - 0.730\sin(4.250t)\ \text{m}$
> > $x_2(t) = 0.0248\cos(1.392t) + 2.910\sin(1.392t) - 0.0248\cos(4.250t) + 0.223\sin(4.250t)\ \text{m}$

---

## 3. Forced MDOF response, proportional damping, and approximate numerical methods

Real machines experience continuous harmonic forces (rotor unbalance, gear mesh pulses, piston inertia) and always dissipate energy. Extending modal analysis to forced, damped MDOF systems reveals two practical tools: how **Rayleigh proportional damping** preserves clean modal uncoupling, and how **driving-point antiresonances** appear in measured frequency response functions. When $n \ge 3$, hand-expanding characteristic polynomials becomes error-prone, so mechanical engineers rely on **Stodola-Vianello matrix iteration** and **Holzer's torsional tabulation**. *(Rao 2019, Sec. 2.2.4 to 2.2.6, pp. 52 to 60; Rao MV, Sec. 6.13 to 6.15 and 7.4 to 7.6)*

### 3.1 Modal superposition for forced response and MDOF FRFs

Substituting $\mathbf{x}(t) = [P]\mathbf{q}(t)$ into the forced damped equation $[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{F}(t)$ and pre-multiplying by $[P]^T$ gives:

$$\ddot{\mathbf{q}}(t) + [P]^T[C][P]\dot{\mathbf{q}}(t) + [\Lambda]\mathbf{q}(t) = \mathbf{Q}(t) = [P]^T\mathbf{F}(t)$$

where $Q_i(t) = (\mathbf{P}^{(i)})^T\mathbf{F}(t)$ is the **modal generalized force** acting on mode $i$. Notice a powerful physical consequence: **if an external force is applied at a nodal point of mode $k$ (where $P_{jk} = 0$), then $Q_k(t) = 0$ and mode $k$ cannot be excited**, regardless of how close the forcing frequency sits to $\omega_k$.

When the modal damping matrix $[P]^T[C][P]$ is diagonal with entries $2\zeta_i\omega_i$, each mode obeys a standard forced SDOF equation:

$$\ddot{q}_i(t) + 2\zeta_i\omega_i\dot{q}_i(t) + \omega_i^2 q_i(t) = Q_i(t)$$

For harmonic excitation $\mathbf{F}(t) = \mathbf{F}_0 e^{j\omega t}$, summing the $n$ modal steady-state responses yields the **$n \times n$ receptance (FRF) matrix** $[H(\omega)]$ whose entry $H_{rs}(\omega) = \bar{X}_r / F_{0s}$ is the displacement at station $r$ per unit harmonic force at station $s$ *(Inman, Sec. 4.6; Rao MV, Sec. 6.14)*:

$$H_{rs}(\omega) = \sum_{i=1}^n \frac{P_{ri}\, P_{si}}{(\omega_i^2 - \omega^2) + j(2\zeta_i\omega_i\omega)}$$

Look closely at the numerator signs in $H_{rs}(\omega)$:
- **Driving-point FRF ($r = s$, force and sensor at the same station):** Every numerator $P_{ri}^2 \ge 0$ has the **same positive sign**. Between every pair of consecutive resonant poles $\omega_i$ and $\omega_{i+1}$, the real part of the sum crosses zero at a sharp valley called an **antiresonance**. In a driving-point FRF, resonances and antiresonances strictly alternate.
- **Transfer (cross-point) FRF ($r \neq s$, sensor remote from the force):** Numerators $P_{ri} P_{si}$ alternate in sign whenever a nodal point lies between stations $r$ and $s$, so consecutive modes add instead of cancelling and the antiresonance between them disappears.

### 3.2 Rayleigh proportional damping vs. general viscous damping

In general, an arbitrary damping matrix $[C]$ (such as a single heavy dashpot mounted at only one end of a multi-mass machine) is **not** diagonalized by the undamped modal matrix $[P]$: $[P]^T[C][P]$ retains off-diagonal coupling terms. To keep the modes strictly uncoupled while matching measured damping levels, structural and rotordynamics codes widely use **Rayleigh (proportional) damping** *(Rao 2019, Sec. 2.2.5, pp. 53 to 54; Inman, Sec. 4.5)*:

$$[C] = \alpha [M] + \beta [K]$$

Pre-multiplying by $[P]^T$ and post-multiplying by $[P]$ automatically diagonalizes $[C]$ with $2\zeta_i\omega_i = \alpha + \beta\omega_i^2$, giving the **Rayleigh modal damping ratio** as a function of natural frequency:

$$\zeta_i = \frac{\alpha}{2\omega_i} + \frac{\beta\omega_i}{2}$$

Two constants ($\alpha$ and $\beta$) allow you to pin the exact damping ratios $\zeta_1$ and $\zeta_2$ at two chosen modes $\omega_1$ and $\omega_2$. Once $\alpha$ and $\beta$ are fixed, damping at every other mode is locked onto the curve $\zeta(\omega)$: mass-proportional damping ($\alpha/(2\omega)$) dominates at low frequencies, while stiffness-proportional damping ($\beta\omega/2$) grows linearly with frequency and heavily damps high-frequency modes.

> [!info] General viscous damping (state-space / Duncan formulation)
> When discrete dampers violate proportional damping ($[C][M]^{-1}[K] \neq [K][M]^{-1}[C]$), real undamped mode shapes cannot decouple the system. Instead, the $n$ second-order equations are rewritten as $2n$ first-order equations in the state vector $\mathbf{y}(t) = \{\dot{\mathbf{x}}(t),\ \mathbf{x}(t)\}^T$:
> $$[A]\dot{\mathbf{y}} + [B]\mathbf{y} = \mathbf{Q}_y(t), \qquad [A] = \begin{bmatrix} [0] & [M] \\ [M] & [C] \end{bmatrix}, \quad [B] = \begin{bmatrix} -[M] & [0] \\ [0] & [K] \end{bmatrix}$$
> Solving the $2n \times 2n$ eigenvalue problem produces **complex conjugate eigenvalues** $\lambda_i = -\zeta_i\omega_i \pm j\omega_{di}$ and **complex mode shapes** (in which different stations reach their peaks at slightly different phase angles rather than moving strictly in-phase or $180^\circ$ out-of-phase).
>
> *(Rao 2019, Sec. 2.2.6, Eqs. 2.138 to 2.163, pp. 54 to 60)*

> [!tip] Quick fact
> In Rayleigh damping $[C] = \alpha[M] + \beta[K]$, the minimum damping ratio $\zeta_{\min} = \sqrt{\alpha\beta}$ occurs at $\omega = \sqrt{\alpha/\beta}$. Setting $\alpha$ and $\beta$ from $\omega_1$ and $\omega_2$ slightly under-damps modes between $\omega_1$ and $\omega_2$ and over-damps modes above $\omega_2$.

### 3.3 Approximate and numerical MDOF methods: matrix iteration and Holzer's method

In [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]], Rayleigh's quotient (upper bound on $\omega_1$) and Dunkerley's formula (lower bound on $\omega_1$) were derived for multi-rotor shafts. Two additional classical methods compute exact MDOF natural frequencies and mode shapes without expanding high-order determinants *(Rao MV, Sec. 7.4 to 7.6; Thomson & Dahleh, Sec. 7.3 to 7.4)*:

1. **Stodola-Vianello matrix iteration (power method):** Rewriting $[K]\mathbf{X} = \omega^2[M]\mathbf{X}$ using the flexibility matrix $[A] = [K]^{-1}$ gives the **dynamical matrix** $[D] = [A][M]$:
   $$[D]\mathbf{X} = \frac{1}{\omega^2}\mathbf{X}$$
   Starting from any trial vector $\mathbf{X}_0$ (say $\{1, 1, \dots, 1\}^T$), repeated multiplication $\mathbf{X}_{k+1} = [D]\mathbf{X}_k$ (normalizing the largest entry to $1$ after each step) converges directly to the **lowest (fundamental) mode** $\mathbf{X}^{(1)}$ because its eigenvalue $1/\omega_1^2$ is the largest! The normalization factor at convergence equals $1/\omega_1^2$. (Iterating with $[D]^{-1} = [M]^{-1}[K]$ converges to the highest mode $\omega_n$ instead; intermediate modes are extracted by orthogonality **matrix sweeping** to deflate lower modes.)
2. **Holzer's torsional tabulation method:** Built specifically for multi-disk engine, compressor, and marine propulsion shafts (either free-free or fixed-free), Holzer's method avoids matrices entirely. Guess a trial frequency $\omega$, set the first disk's twist amplitude to $\theta_1 = 1\ \text{rad}$, and march down the shaft disk by disk:
   - Inertia torque on disk $i$: $\Delta T_i = J_i \omega^2 \theta_i$
   - Cumulative shaft torque after disk $i$: $T_i = \sum_{r=1}^i J_r \omega^2 \theta_r = T_{i-1} + J_i \omega^2 \theta_i$
   - Twist of the next disk: $\theta_{i+1} = \theta_i - \dfrac{T_i}{k_{ti}}$
   For a **free-free shaft**, the final residual torque $T_n(\omega) = \sum_{r=1}^n J_r \omega^2 \theta_r$ must equal **zero** (no external torque at the free end). Plot $T_n$ versus trial $\omega$: every zero crossing is an exact torsional natural frequency, and the corresponding column of $\theta_i$ values is the exact torsional mode shape.

![[mdof-03-rayleigh-damping-and-frf.webp|480]]
*(a) Rayleigh proportional damping curve pinned at $\omega_1 = 20\ \text{rad/s}$ and $\omega_2 = 60\ \text{rad/s}$ (Worked Example 3); (b) driving-point receptance $|H_{11}(\omega)|$ showing its antiresonance valley vs. transfer receptance $|H_{12}(\omega)|$ for a lightly damped 2-DOF system.*

> [!example] Worked Example 3. Rayleigh damping calibration and Holzer torsional verification
> **(a)** A 3-DOF compressor frame has natural frequencies $\omega_1 = 20\ \text{rad/s}$, $\omega_2 = 60\ \text{rad/s}$, and $\omega_3 = 110\ \text{rad/s}$. Determine Rayleigh proportional damping constants $\alpha$ and $\beta$ that assign $\zeta_1 = 3.0\%$ at $\omega_1$ and $\zeta_2 = 5.0\%$ at $\omega_2$, then find the resulting damping ratio $\zeta_3$ at the third mode.
> **(b)** A free-free 3-rotor diesel-generator shaft has disk inertias $J_1 = 2.0\ \text{kg}\cdot\text{m}^2$, $J_2 = 4.0\ \text{kg}\cdot\text{m}^2$, and $J_3 = 2.0\ \text{kg}\cdot\text{m}^2$, connected by two shaft segments of torsional stiffness $k_{t1} = k_{t2} = 8000\ \text{N}\cdot\text{m/rad}$. Use Holzer's tabulation at trial frequencies $\omega = 60.0\ \text{rad/s}$ and $\omega = 63.246\ \text{rad/s}$ to verify the first elastic torsional natural frequency and its mode shape.
>
> **Basis.** Rayleigh proportional damping $[C] = \alpha[M] + \beta[K]$; undamped free-free torsional shaft with zero external torque at both ends ($T_3 = 0$).
>
> **Step 1. Solve the $2 \times 2$ Rayleigh damping system for $\alpha$ and $\beta$.**
> $$\frac{\alpha}{2(20)} + \frac{\beta(20)}{2} = 0.03 \implies 0.025\alpha + 10\beta = 0.03$$
> $$\frac{\alpha}{2(60)} + \frac{\beta(60)}{2} = 0.05 \implies \frac{\alpha}{120} + 30\beta = 0.05$$
> Multiply the second equation by $3$: $0.025\alpha + 90\beta = 0.15$. Subtracting the first equation:
> $$80\beta = 0.12 \implies \beta = 0.001500\ \text{s}$$
> Substituting back into the first equation:
> $$0.025\alpha = 0.03 - 10(0.001500) = 0.015 \implies \alpha = 0.6000\ \text{s}^{-1}$$
>
> **Step 2. Evaluate the resulting damping ratio at $\omega_3 = 110\ \text{rad/s}$.**
> $$\zeta_3 = \frac{\alpha}{2\omega_3} + \frac{\beta\omega_3}{2} = \frac{0.6000}{2(110)} + \frac{(0.001500)(110)}{2} = 0.00273 + 0.08250 = 0.08523 \approx 8.52\%$$
>
> **Step 3. Execute Holzer's table for the 3-rotor shaft.**
> - **Trial 1 ($\omega = 60.0\ \text{rad/s}$, $\omega^2 = 3600\ \text{rad}^2/\text{s}^2$):**
>
> | Disk $i$ | $J_i$ ($\text{kg}\cdot\text{m}^2$) | $J_i\omega^2$ ($\text{N}\cdot\text{m}$) | $\theta_i$ ($\text{rad}$) | $\Delta T_i = J_i\omega^2\theta_i$ ($\text{N}\cdot\text{m}$) | $T_i = \sum \Delta T$ ($\text{N}\cdot\text{m}$) | $k_{ti}$ ($\text{N}\cdot\text{m/rad}$) | $T_i/k_{ti}$ ($\text{rad}$) |
> |---|---|---|---|---|---|---|---|
> | 1 | $2.0$ | $7200$ | $+1.0000$ | $+7200$ | $+7200$ | $8000$ | $+0.9000$ |
> | 2 | $4.0$ | $14{,}400$ | $+0.1000$ | $+1440$ | $+8640$ | $8000$ | $+1.0800$ |
> | 3 | $2.0$ | $7200$ | $-0.9800$ | $-7056$ | **$+1584$** | - | - |
>
> Because residual torque $T_3 = +1584\ \text{N}\cdot\text{m} > 0$, the trial frequency is slightly below the first elastic natural frequency.
> - **Trial 2 ($\omega = 63.246\ \text{rad/s}$, $\omega^2 = 4000\ \text{rad}^2/\text{s}^2$):**
>
> | Disk $i$ | $J_i$ ($\text{kg}\cdot\text{m}^2$) | $J_i\omega^2$ ($\text{N}\cdot\text{m}$) | $\theta_i$ ($\text{rad}$) | $\Delta T_i$ ($\text{N}\cdot\text{m}$) | $T_i$ ($\text{N}\cdot\text{m}$) | $k_{ti}$ ($\text{N}\cdot\text{m/rad}$) | $T_i/k_{ti}$ ($\text{rad}$) |
> |---|---|---|---|---|---|---|---|
> | 1 | $2.0$ | $8000$ | $+1.0000$ | $+8000$ | $+8000$ | $8000$ | $+1.0000$ |
> | 2 | $4.0$ | $16{,}000$ | $0.0000$ | $0$ | $+8000$ | $8000$ | $+1.0000$ |
> | 3 | $2.0$ | $8000$ | $-1.0000$ | $-8000$ | **$0.00$** | - | - |
>
> The residual torque vanishes identically ($T_3 = 0$). That confirms $\omega_2 = \sqrt{4000} = 63.25\ \text{rad/s}$ ($10.07\ \text{Hz}$) with mode shape $\{+1,\ 0,\ -1\}^T$ (the center flywheel sits at a torsional node while the two outer disks twist oppositely).
>
> > [!success] Answer
> > (a) $\alpha = 0.600\ \text{s}^{-1}$, $\beta = 0.00150\ \text{s}$, and $\zeta_3 = 8.52\%$ at $\omega_3 = 110\ \text{rad/s}$.
> > (b) First elastic torsional natural frequency $\omega_2 = 63.25\ \text{rad/s}$ ($10.07\ \text{Hz}$) with mode shape $\boldsymbol{\theta}^{(2)} = \{+1,\ 0,\ -1\}^T$.

---

## 4. Undamped tuned vibration absorbers (Frahm absorber)

Suppose a constant-speed industrial pump or reciprocating compressor runs at $1500\ \text{rpm}$ ($25\ \text{Hz}$) and happens to hit a structural resonance of its mounting skid. Stiffening the steel frame or pouring a massive concrete block may be impossible inside a cramped plant room. Instead, you can bolt a small secondary mass $m_a$ onto the machine through a calibrated spring $k_a$, forming a **dynamic vibration absorber (DVA)**, also called a **Frahm absorber** or **tuned mass damper (TMD)**. By turning the SDOF machine into a 2-DOF system, the absorber creates an exact antiresonance right at the operating speed, holding the primary machine completely still while the small absorber mass oscillates on its behalf. *(Den Hartog, Sec. 3.2; Rao MV, Sec. 9.11; Inman, Sec. 5.3)*

### 4.1 Physical mechanism: inertial counter-force and anti-resonance cancellation

Attach an undamped absorber ($m_a, k_a$) to an undamped primary machine ($m_1, k_1$) driven by harmonic force $F_0\cos(\omega t)$. Writing Newton's second law for both masses and substituting steady-state harmonic motion $x_1(t) = X_1\cos(\omega t)$ and $x_a(t) = X_a\cos(\omega t)$ gives the algebraic 2-DOF system *(Den Hartog, Sec. 3.2; Rao MV, Sec. 9.11)*:

$$\begin{bmatrix} k_1 + k_a - m_1\omega^2 & -k_a \\ -k_a & k_a - m_a\omega^2 \end{bmatrix} \begin{Bmatrix} X_1 \\ X_a \end{Bmatrix} = \begin{Bmatrix} F_0 \\ 0 \end{Bmatrix}$$

Solving by Cramer's rule gives the exact steady-state amplitudes of the primary mass and absorber mass:

$$X_1 = \frac{(k_a - m_a\omega^2)\,F_0}{(k_1 + k_a - m_1\omega^2)(k_a - m_a\omega^2) - k_a^2}, \qquad X_a = \frac{k_a\,F_0}{(k_1 + k_a - m_1\omega^2)(k_a - m_a\omega^2) - k_a^2}$$

Look at the numerator of $X_1$: it equals zero whenever $k_a - m_a\omega^2 = 0$, meaning the absorber's uncoupled natural frequency $\omega_a = \sqrt{k_a/m_a}$ matches the excitation frequency $\omega$. At exact tuning ($\omega = \omega_a$):
- The primary mass comes to a complete stop: **$X_1 = 0$**.
- Substituting $k_a - m_a\omega^2 = 0$ into $X_a$ gives the exact steady-state absorber amplitude:
  $$X_a = -\frac{F_0}{k_a} = -\frac{F_0}{m_a\omega^2}$$
- The minus sign shows that the absorber vibrates $180^\circ$ out of phase with $F_0\cos(\omega t)$. Its spring exerts a force $k_a X_a = -F_0$ back onto the primary machine, cancelling the external driving force identically at every instant so the net force on $m_1$ is zero.

> [!info] Undamped Frahm dynamic vibration absorber
> A **Frahm dynamic vibration absorber** is an auxiliary mass-spring unit ($m_a, k_a$) bolted to a harmonically excited machine and tuned so that $\omega_a = \sqrt{k_a/m_a} = \omega_{\text{op}}$.
>
> At the tuned operating frequency, the absorber spring applies an equal and opposite counter-force $-F_0\cos(\omega t)$ to the primary machine, reducing primary motion $X_1$ to zero while transferring the oscillation energy into the absorber mass.
>
> *(Den Hartog, Sec. 3.2; Rao MV, Sec. 9.11)*

### 4.2 Tuning condition, absorber stroke, and spring sizing

Because $X_a = -F_0 / k_a$, **sizing a Frahm absorber is a direct trade-off between absorber mass and allowable physical stroke**. If you pick a tiny absorber mass $m_a$, then $k_a = m_a\omega^2$ is also tiny, and $|X_a| = F_0/k_a$ becomes large enough for the absorber spring to bottom out or fail in fatigue. Setting a maximum allowable stroke $|X_a|_{\max}$ immediately fixes the minimum absorber stiffness and mass:

$$k_{a,\min} = \frac{F_0}{|X_a|_{\max}}, \qquad m_{a,\min} = \frac{k_{a,\min}}{\omega^2} = \frac{F_0}{\omega^2 |X_a|_{\max}}$$

In industrial practice, engineers typically choose the **mass ratio** $\mu = m_a / m_1$ between $0.05$ and $0.25$ ($5\%$ to $25\%$ of the primary machine's effective mass). Larger $\mu$ reduces absorber stroke and widens the safe operating speed band.

### 4.3 Split-peak hazard and usable suppression bandwidth

Adding a second degree of freedom does not destroy resonance; it **splits the single original resonance $\omega_1$ into two new resonant peaks**: one below $\omega_1$ ($\Omega_1 < \omega_1$) and one above $\omega_1$ ($\Omega_2 > \omega_1$). Setting the denominator of $X_1$ to zero for a resonant-tuned absorber ($\omega_a = \omega_1$, so $k_a/k_1 = \mu$) produces the dimensionless split-peak quadratic in $r^2 = (\omega/\omega_1)^2$ *(Den Hartog, Sec. 3.2; Rao MV, Sec. 9.11)*:

$$r^4 - (2 + \mu)r^2 + 1 = 0 \implies \left(\frac{\Omega_{1,2}}{\omega_1}\right)^2 = \left(1 + \frac{\mu}{2}\right) \mp \sqrt{\mu + \frac{\mu^2}{4}}$$

Notice that the product of the two squared ratios is always unity: $(\Omega_1/\omega_1)(\Omega_2/\omega_1) = 1$.

| Mass ratio $\mu = m_a/m_1$ | Lower split peak $\Omega_1/\omega_1$ | Upper split peak $\Omega_2/\omega_1$ | Safe band where $|X_1/\delta_{\text{st}}| \le 1$ |
|---|---|---|---|
| $0.05$ | $0.894$ ($-10.6\%$) | $1.118$ ($+11.8\%$) | $0.978 \le r \le 1.025$ |
| $0.10$ | $0.854$ ($-14.6\%$) | $1.171$ ($+17.1\%$) | $0.957 \le r \le 1.049$ |
| $0.20$ | $0.802$ ($-19.8\%$) | $1.247$ ($+24.7\%$) | $0.919 \le r \le 1.095$ |
| $0.25$ | $0.781$ ($-21.9\%$) | $1.281$ ($+28.1\%$) | $0.903 \le r \le 1.118$ |

> [!tip] Quick fact
> An undamped Frahm absorber works **only for constant-speed machines** (such as synchronous 1500 rpm or 1800 rpm pumps, compressors, and power-line-locked equipment). If operating speed drifts by more than about $\pm 5\%$ to $\pm 10\%$ (or during slow variable-speed operation), the machine walks straight into one of the two new undamped split resonant peaks $\Omega_1$ or $\Omega_2$.

![[mdof-04-frahm-absorber-split-peaks.webp|480]]
*(a) Primary system with attached undamped Frahm absorber; (b) primary mass FRF $|X_1/\delta_{\text{st}}|$ showing the exact zero at $r = 1$ and how increasing mass ratio $\mu$ pushes the two split resonant peaks further apart. Computed from Worked Example 4.*

> [!example] Worked Example 4. Sizing an undamped Frahm absorber for a reciprocating compressor
> A reciprocating compressor of effective mass $m_1 = 400\ \text{kg}$ runs at a constant speed of $N = 1500\ \text{rpm}$ ($f_{\text{op}} = 25.0\ \text{Hz}$), which coincides with its vertical support natural frequency ($f_1 = 25.0\ \text{Hz}$). The harmonic shaking force has amplitude $F_0 = 1200\ \text{N}$. Design an undamped Frahm vibration absorber with mass ratio $\mu = 0.10$. Find: (a) the absorber mass $m_a$ and spring stiffness $k_a$, (b) the steady-state absorber displacement amplitude $|X_a|$ and required peak-to-peak clearance, (c) the two new split resonant speeds in $\text{rpm}$, and (d) the speed range over which $|X_1/\delta_{\text{st}}| \le 1$.
>
> **Basis.** Undamped primary system and undamped absorber tuned to $\omega_a = \omega_1 = \omega_{\text{op}}$; linear springs.
>
> **Step 1. Compute operating angular frequency, primary stiffness, and static deflection.**
> $$\omega_{\text{op}} = 2\pi f_{\text{op}} = 2\pi(25.0\ \text{Hz}) = 157.080\ \text{rad/s}$$
> $$k_1 = m_1 \omega_{\text{op}}^2 = (400\ \text{kg})(157.080\ \text{rad/s})^2 = 9.8696 \times 10^6\ \text{N/m} = 9.870\ \text{MN/m}$$
> $$\delta_{\text{st}} = \frac{F_0}{k_1} = \frac{1200\ \text{N}}{9.8696 \times 10^6\ \text{N/m}} = 0.1216\ \text{mm}$$
>
> **Step 2. Size the absorber mass $m_a$ and stiffness $k_a$.**
> $$m_a = \mu m_1 = (0.10)(400\ \text{kg}) = 40.0\ \text{kg}$$
> $$k_a = m_a \omega_{\text{op}}^2 = (40.0\ \text{kg})(157.080\ \text{rad/s})^2 = 986.96 \times 10^3\ \text{N/m} = 987.0\ \text{kN/m}$$
>
> **Step 3. Find steady-state absorber amplitude and peak-to-peak stroke at $1500\ \text{rpm}$.**
> At $\omega = \omega_a$, $X_1 = 0$ and the absorber spring balances $F_0$ directly:
> $$|X_a| = \frac{F_0}{k_a} = \frac{1200\ \text{N}}{986{,}960\ \text{N/m}} = 1.216 \times 10^{-3}\ \text{m} = 1.216\ \text{mm}$$
> $$\text{Peak-to-peak travel} = 2|X_a| = 2.432\ \text{mm}$$
> (Notice $|X_a| = \delta_{\text{st}}/\mu = 0.1216 / 0.10 = 1.216\ \text{mm}$, a fast ratio check.)
>
> **Step 4. Locate the two split resonant speeds and the $|X_1/\delta_{\text{st}}| \le 1$ band.**
> $$r_{1,2}^2 = \left(1 + \frac{0.10}{2}\right) \mp \sqrt{0.10 + \frac{0.10^2}{4}} = 1.050 \mp 0.32016$$
> $$r_1 = \sqrt{0.72984} = 0.8543 \implies N_1 = 0.8543(1500\ \text{rpm}) = 1281.5\ \text{rpm}\ (21.36\ \text{Hz})$$
> $$r_2 = \sqrt{1.37016} = 1.1705 \implies N_2 = 1.1705(1500\ \text{rpm}) = 1755.8\ \text{rpm}\ (29.26\ \text{Hz})$$
> Setting $|X_1/\delta_{\text{st}}| = \dfrac{|1 - r^2|}{|(1 - r^2)^2 - \mu r^2|} = 1$ around $r = 1$ gives lower bound $r_{\text{low}} = \sqrt{\frac{(3+\mu) - \sqrt{(3+\mu)^2 - 8}}{2}} = 0.9569$ ($1435\ \text{rpm}$) and upper bound $r_{\text{high}} = \sqrt{1 + \mu} = 1.0488$ ($1573\ \text{rpm}$).
>
> > [!success] Answer
> > (a) $m_a = 40.0\ \text{kg}$ and $k_a = 987.0\ \text{kN/m}$.
> > (b) $|X_a| = 1.22\ \text{mm}$ ($2.43\ \text{mm}$ peak-to-peak minimum clearance).
> > (c) Split resonant speeds: $N_1 = 1282\ \text{rpm}$ ($21.36\ \text{Hz}$) and $N_2 = 1756\ \text{rpm}$ ($29.26\ \text{Hz}$).
> > (d) Usable suppression band ($|X_1/\delta_{\text{st}}| \le 1$): $1435\ \text{rpm}$ to $1573\ \text{rpm}$ ($-4.3\%$ to $+4.9\%$ around $1500\ \text{rpm}$).

---

## 5. Damped dynamic vibration absorbers (Den Hartog optimization)

The undamped Frahm absorber excels at one fixed speed, but variable-speed pumps, marine propulsion shafts, and wind-excited towers must sweep across a wide frequency band. Adding a viscous damper $c_a$ in parallel with the absorber spring $k_a$ turns the absorber into a **damped dynamic vibration absorber** (or **Lanchester / Den Hartog tuned mass damper**). Damping removes the infinite split peaks $\Omega_1$ and $\Omega_2$ at the cost of lifting the exact zero at $\omega = \omega_a$. Because too little damping leaves tall twin peaks and too much damping locks the absorber mass rigidly to the primary mass (restoring a single resonant peak at $\omega_1 / \sqrt{1+\mu}$), there is a unique optimal combination of tuning ratio and damping ratio that minimizes the worst-case response across all frequencies. *(Den Hartog, Sec. 3.3, pp. 93 to 106; Rao MV, Sec. 9.11; Inman, Sec. 5.3)*

### 5.1 Den Hartog's fixed-points theorem

Define three dimensionless parameters for an undamped primary system ($m_1, k_1$) fitted with a damped absorber ($m_a, k_a, c_a$):

$$\mu = \frac{m_a}{m_1}, \qquad f = \frac{\omega_a}{\omega_1} = \frac{\sqrt{k_a/m_a}}{\sqrt{k_1/m_1}}, \qquad g = \frac{\omega}{\omega_1}, \qquad \zeta = \frac{c_a}{2 m_a \omega_1}$$

Solving the complex 2-DOF steady-state equations gives the primary mass amplification factor $|X_1 / \delta_{\text{st}}|$ as a function of frequency ratio $g$ *(Den Hartog, Sec. 3.3)*:

$$\left|\frac{X_1}{\delta_{\text{st}}}\right| = \sqrt{\frac{(2\zeta g)^2 + (g^2 - f^2)^2}{(2\zeta g)^2\big(g^2 - 1 + \mu g^2\big)^2 + \big[\mu f^2 g^2 - (g^2 - 1)(g^2 - f^2)\big]^2}}$$

Plot this curve for several values of $\zeta$ at fixed $\mu$ and $f$, and a geometric property appears: **every response curve, from $\zeta = 0$ all the way to $\zeta = \infty$, passes through the exact same two invariant points $P$ and $Q$**. Why? Because the fraction $\sqrt{(A\zeta^2 + B)/(C\zeta^2 + D)}$ becomes independent of $\zeta$ whenever $A/C = B/D$. Solving that condition locates the two fixed-point frequencies $g_P$ and $g_Q$, and their heights depend solely on $\mu$ and the tuning ratio $f$.

Den Hartog's minimax strategy follows directly in two steps:
1. **Level the two fixed points ($|X_1/\delta_{\text{st}}|_P = |X_1/\delta_{\text{st}}|_Q$):** Setting the heights of $P$ and $Q$ equal yields the **optimal tuning ratio**:
   $$f_{\text{opt}} = \frac{\omega_{a,\text{opt}}}{\omega_1} = \frac{1}{1 + \mu}$$
   Notice that the damped absorber is deliberately **detuned slightly below $\omega_1$** (for $\mu = 0.10$, $f_{\text{opt}} = 0.9091$). With $f = f_{\text{opt}}$, both fixed points sit at the exact same height:
   $$\left|\frac{X_1}{\delta_{\text{st}}}\right|_{P,Q} = \sqrt{1 + \frac{2}{\mu}}$$
2. **Flatten the curve at $P$ and $Q$:** Because no value of $\zeta$ can lower the curve below $P$ or $Q$, the lowest possible global peak occurs when the curve passes horizontally (zero slope) through $P$ and $Q$. Averaging the optimal damping ratios for zero slope at $P$ and at $Q$ yields Den Hartog's classic **optimal damping ratio** *(Den Hartog, Sec. 3.3; Rao MV, Sec. 9.11)*:
   $$\zeta_{\text{opt}} = \frac{c_{a,\text{opt}}}{2 m_a \omega_1} = \sqrt{\frac{3\mu}{8(1 + \mu)^3}}$$

> [!warning] Damping-ratio reference convention split
> Check which natural frequency sits in the denominator of $\zeta$ before plugging into a textbook formula. Both conventions produce the **exact same physical damper $c_{a,\text{opt}}$**:
> - **Den Hartog / Rao MV convention** ($\zeta = \dfrac{c_a}{2 m_a \omega_1}$, referenced to primary frequency $\omega_1$):
>   $$\zeta_{\text{opt}} = \sqrt{\frac{3\mu}{8(1 + \mu)^3}}, \qquad c_{a,\text{opt}} = 2 \zeta_{\text{opt}} m_a \omega_1$$
> - **Absorber-referenced convention** ($\zeta_a = \dfrac{c_a}{2 m_a \omega_a}$, referenced to absorber frequency $\omega_a = \omega_1/(1+\mu)$):
>   $$\zeta_{a,\text{opt}} = \sqrt{\frac{3\mu}{8(1 + \mu)}}, \qquad c_{a,\text{opt}} = 2 \zeta_{a,\text{opt}} m_a \omega_{a,\text{opt}}$$
> Because $\omega_{a,\text{opt}} = \omega_1 / (1+\mu)$, the factor $(1+\mu)$ cancels identically when computing $c_{a,\text{opt}}$ in $\text{N}\cdot\text{s/m}$.

| Mass ratio $\mu$ | Optimal tuning $f_{\text{opt}} = \frac{1}{1+\mu}$ | Den Hartog $\zeta_{\text{opt}}$ (ref. $\omega_1$) | Absorber $\zeta_{a,\text{opt}}$ (ref. $\omega_a$) | Peak amplification $\sqrt{1 + 2/\mu}$ |
|---|---|---|---|---|
| $0.05$ | $0.9524$ | $0.1272$ | $0.1336$ | $6.403$ |
| $0.10$ | $0.9091$ | $0.1679$ | $0.1847$ | $4.583$ |
| $0.15$ | $0.8696$ | $0.1924$ | $0.2212$ | $3.786$ |
| $0.20$ | $0.8333$ | $0.2083$ | $0.2500$ | $3.317$ |
| $0.25$ | $0.8000$ | $0.2191$ | $0.2739$ | $3.000$ |

> [!tip] Quick fact
> For an optimally tuned Den Hartog absorber, the maximum possible primary amplification at any frequency is approximately $\sqrt{1 + 2/\mu}$. Doubling the absorber mass ratio from $\mu = 0.05$ to $\mu = 0.10$ cuts the worst-case resonant peak from $6.40\,\delta_{\text{st}}$ down to $4.58\,\delta_{\text{st}}$.

### 5.2 Centrifugal pendulum absorbers and vibration control strategies

Fixed-spring absorbers (Frahm or Den Hartog) are tuned to a single fixed frequency $\omega_a$ in $\text{rad/s}$. Internal combustion engines, aircraft propellers, and variable-speed reciprocating compressors face a different problem: their dominant firing torque occurs at a fixed **engine order** $n$ (a constant multiple of shaft speed, $\omega_{\text{exc}} = n\,\Omega$, such as $n = 2$ for a 4-cylinder 4-stroke engine). A fixed-spring absorber would only work at one rpm.

The solution is a **centrifugal pendulum vibration absorber (CPVA)**: a small pendulum of length $L$ hinged at radius $R$ on a rotating crankweb or flywheel. Instead of gravity, centrifugal acceleration $R\Omega^2$ provides the restoring field. For small swings, the pendulum's natural frequency scales **strictly linearly with shaft speed $\Omega$** *(Den Hartog, Sec. 5.5; Rao MV, Sec. 9.11)*:

$$\omega_p = \Omega \sqrt{\frac{R}{L}}$$

Choosing the geometric ratio $R / L = n^2$ locks $\omega_p = n\,\Omega$ at **every** engine speed from idle to redline, canceling the $n$-th torsional firing order across the entire operating range without adding any spring stiffness.

Stepping back, mechanical engineers select among four vibration-control architectures depending on bandwidth, power budget, and reliability:

| Control strategy | Hardware elements | Operating bandwidth | External power & failure mode | Typical ME applications |
|---|---|---|---|---|
| **Passive isolation / Frahm DVA** | Springs, elastomers, tuned secondary mass | Fixed speed or $r > \sqrt{2}$ isolation band | Zero external power; fail-safe | Constant-speed pumps, chillers, AC compressors |
| **Passive damped TMD (Den Hartog)** | Tuned mass, spring, viscous or eddy-current damper | Broadband sweep around $\omega_1$ | Zero external power; fail-safe | Tall chimneys, footbridges, variable-speed skids |
| **Semi-active control** | Magnetorheological (MR) dampers, variable-orifice valves | Adaptive over changing loads and speeds | Low power (watts) to adjust damping; reverts to passive damper on power loss | Heavy vehicle cabs, seismic base isolation, high-speed rail |
| **Active control** | Sensors, DSP controller, hydraulic or voice-coil actuators | Arbitrary broadband or multi-harmonic cancellation | High power; requires stability margin (can destabilize if phase lags) | Lithography tables, active magnetic bearings, aerospace panels |

![[mdof-05-den-hartog-fixed-points.webp|480]]
*Den Hartog fixed-points family for $\mu = 0.10$ and $f_{\text{opt}} = 0.9091$ (Worked Example 5). Every damping curve from $\zeta = 0$ to $\zeta = \infty$ passes through the invariant points $P$ and $Q$ at height $\sqrt{1 + 2/\mu} = 4.583$, while $\zeta_{\text{opt}} = 0.1679$ flattens the response across both points.*

> [!example] Worked Example 5. Optimal Den Hartog damped absorber for a variable-speed skid
> The $m_1 = 400\ \text{kg}$ compressor skid from Worked Example 4 ($f_1 = 25.0\ \text{Hz}$, $\omega_1 = 157.080\ \text{rad/s}$, $k_1 = 9.870\ \text{MN/m}$, $F_0 = 1200\ \text{N}$, $\delta_{\text{st}} = 0.1216\ \text{mm}$) is converted to a variable-frequency drive (VFD) operating from $900\ \text{rpm}$ to $1800\ \text{rpm}$. Using the same absorber mass ratio $\mu = 0.10$ ($m_a = 40.0\ \text{kg}$), design an optimally tuned damped absorber. Determine: (a) optimal absorber natural frequency $f_{a,\text{opt}}$ and spring stiffness $k_{a,\text{opt}}$, (b) optimal damping ratio $\zeta_{\text{opt}}$ and viscous damping coefficient $c_{a,\text{opt}}$, (c) the worst-case primary mass displacement $X_{1,\max}$ across the entire speed range, and (d) the maximum relative stroke $|X_a - X_1|_{\max}$ that the absorber spring and damper must accommodate.
>
> **Basis.** Undamped primary system fitted with a parallel spring-damper absorber; Den Hartog minimax criterion for harmonic constant-amplitude force $F_0$.
>
> **Step 1. Compute optimal tuning ratio, absorber natural frequency, and spring stiffness.**
> $$f_{\text{opt}} = \frac{1}{1 + \mu} = \frac{1}{1 + 0.10} = 0.9091$$
> $$\omega_{a,\text{opt}} = f_{\text{opt}}\,\omega_1 = (0.9091)(157.080\ \text{rad/s}) = 142.800\ \text{rad/s} \implies f_{a,\text{opt}} = \frac{142.800}{2\pi} = 22.73\ \text{Hz}$$
> $$k_{a,\text{opt}} = m_a \omega_{a,\text{opt}}^2 = (40.0\ \text{kg})(142.800\ \text{rad/s})^2 = 815{,}670\ \text{N/m} = 815.7\ \text{kN/m}$$
> (Notice $k_{a,\text{opt}}$ is $17.4\%$ softer than the $987.0\ \text{kN/m}$ undamped Frahm spring in Worked Example 4.)
>
> **Step 2. Compute optimal damping ratio and physical damper coefficient $c_{a,\text{opt}}$.**
> Using Den Hartog's primary-referenced convention $\zeta = c_a / (2 m_a \omega_1)$:
> $$\zeta_{\text{opt}} = \sqrt{\frac{3\mu}{8(1+\mu)^3}} = \sqrt{\frac{3(0.10)}{8(1.10)^3}} = \sqrt{\frac{0.30}{10.648}} = 0.1679$$
> $$c_{a,\text{opt}} = 2 \zeta_{\text{opt}} m_a \omega_1 = 2(0.1679)(40.0\ \text{kg})(157.080\ \text{rad/s}) = 2109.3\ \text{N}\cdot\text{s/m}$$
> *Convention check:* Using the absorber-referenced formula $\zeta_{a,\text{opt}} = \sqrt{3\mu/[8(1+\mu)]} = 0.1847$ gives $c_{a,\text{opt}} = 2(0.1847)(40.0)(142.800) = 2109.3\ \text{N}\cdot\text{s/m}$ (identical).
>
> **Step 3. Find the maximum primary displacement at the fixed points.**
> $$\left|\frac{X_1}{\delta_{\text{st}}}\right|_{P,Q} = \sqrt{1 + \frac{2}{\mu}} = \sqrt{1 + \frac{2}{0.10}} = \sqrt{21} = 4.5826$$
> $$X_{1,\max} = 4.5826\,\delta_{\text{st}} = (4.5826)(0.1216\ \text{mm}) = 0.557\ \text{mm}$$
> (Direct numerical sweep of the full FRF confirms the two fixed points sit at $g_P = 0.8430$ and $g_Q = 1.0524$, with a peak amplification of $4.590$, within $0.2\%$ of $\sqrt{21}$.)
>
> **Step 4. Estimate the maximum relative stroke $|X_a - X_1|_{\max}$ across the sweep.**
> Evaluating the complex relative-motion FRF $|(X_a - X_1)/\delta_{\text{st}}|$ across $g \in [0.5, 1.5]$ gives a peak ratio of $11.36$ near $g \approx 0.94$:
> $$|X_a - X_1|_{\max} = (11.36)(0.1216\ \text{mm}) = 1.38\ \text{mm} \quad (2.76\ \text{mm peak-to-peak})$$
>
> > [!success] Answer
> > (a) $f_{a,\text{opt}} = 22.73\ \text{Hz}$ ($\omega_{a,\text{opt}} = 142.8\ \text{rad/s}$) and $k_{a,\text{opt}} = 815.7\ \text{kN/m}$.
> > (b) $\zeta_{\text{opt}} = 0.168$ (referenced to $\omega_1$; $\zeta_{a,\text{opt}} = 0.185$ referenced to $\omega_a$) and $c_{a,\text{opt}} = 2109\ \text{N}\cdot\text{s/m}$.
> > (c) Maximum primary amplitude across all speeds: $X_{1,\max} = 0.557\ \text{mm}$.
> > (d) Maximum absorber relative stroke: $|X_a - X_1|_{\max} = 1.38\ \text{mm}$ ($2.76\ \text{mm}$ peak-to-peak).

---

## 6. Vibration transducers, FFT signal processing, and ISO 20816-3

Analytical models predict where resonances should lie, but plant reliability depends on measuring what an operating machine is actually doing. Picking the wrong sensor, aliasing a fast signal, or misreading a peak-versus-RMS severity chart leads to missed bearing failures or unnecessary shutdowns. This section connects sensor physics, digital Fast Fourier Transform (FFT) setup, and the current ISO 20816-3:2022 machinery vibration severity standard. *(Rao MV, Sec. 10.2 to 10.6; ISO 20816-3:2022)*

### 6.1 Transducer physics: proximity probes, velocity pickups, and accelerometers

A seismic vibration transducer is simply an SDOF mass-spring-damper bolted to the vibrating machine housing (Recall base excitation from [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]]). Its relative motion $z(t) = x(t) - y(t)$ depends on the ratio $r = \omega / \omega_n$ between the measured frequency $\omega$ and the sensor's own internal natural frequency $\omega_n$:
- **Accelerometer ($\omega \ll \omega_n$, typically $\omega \le 0.2\,\omega_n$):** The internal seismic mass moves nearly rigidly with the housing, so the piezoelectric crystal experiences a compressive force $F = m\ddot{y}$ directly proportional to **housing acceleration**. High internal $\omega_n$ ($20\ \text{kHz}$ to $50\ \text{kHz}$) gives accelerometers the widest high-frequency reach, making them the standard sensor for gear mesh and rolling-element bearing diagnostics. Mounting stiffness sets the usable upper frequency: stud-mounting reaches $10\ \text{kHz}+$, epoxy adhesive reaches $\sim 5\ \text{kHz}$, a flat magnet reaches $\sim 2\ \text{kHz}$, and a handheld stinger probe rolls off below $1\ \text{kHz}$.
- **Seismic velocity transducer ($\omega \gg \omega_n$, typically $\omega_n \approx 8\ \text{Hz}$ to $15\ \text{Hz}$):** Above its low internal resonance, the suspended coil stays stationary in space while the magnet moves with the machine housing and induces a voltage proportional to **velocity** $\dot{y}$. Modern industrial velocity sensors often use an internal accelerometer plus an analog integrator (piezovelocity sensor) to eliminate fragile moving coils.
- **Eddy-current proximity probe (non-contact displacement):** Mounted through the bearing housing facing the rotating shaft, a radio-frequency coil induces eddy currents in the shaft surface. Output voltage is directly proportional to the **shaft-to-housing radial gap** (displacement in $\mu\text{m}$ peak-to-peak) and operates down to $0\ \text{Hz}$ (DC). Proximity probes are mandatory on fluid-film journal-bearing turbomachinery (steam turbines, centrifugal compressors) where a heavy casing hides shaft orbit motion.

| Sensor type | Primary measurand | Typical usable band | Mounting & physical niche |
|---|---|---|---|
| **Eddy-current proximity probe** | Relative shaft displacement ($\mu\text{m}$ pk-pk) | $0\ \text{Hz}$ (DC) to $10\ \text{kHz}$ | Non-contact through bearing shell; journal-bearing orbits, oil whirl, shaft centerline |
| **Velocity pickup / piezovelocity** | Absolute casing velocity ($\text{mm/s}$ rms) | $10\ \text{Hz}$ to $1\ \text{kHz}$ | Stud or magnet on bearing cap; ISO 20816 overall severity ($10\text{ to }1000\ \text{Hz}$) |
| **Piezoelectric accelerometer (IEPE)** | Absolute casing acceleration ($\text{m/s}^2$ or $g$) | $1\ \text{Hz}$ to $15\ \text{kHz}+$ (stud-mounted) | General-purpose predictive maintenance, gearboxes, bearing fault frequencies |

For any pure sinusoidal component at frequency $f$ ($\omega = 2\pi f$), displacement, velocity, and acceleration amplitudes are linked by single factors of $\omega$:

$$v_{\text{pk}} = \omega\,x_{\text{pk}} = \frac{\omega}{2}\,x_{\text{pp}}, \qquad a_{\text{pk}} = \omega\,v_{\text{pk}} = \omega^2 x_{\text{pk}}, \qquad v_{\text{rms}} = \frac{v_{\text{pk}}}{\sqrt{2}}$$

Because acceleration scales with $\omega^2$ while displacement scales with $1/\omega^2$, **displacement highlights low-frequency shaft faults ($< 10\ \text{Hz}$), velocity gives equal weight across the mid-frequency severity band ($10\ \text{Hz}$ to $1000\ \text{Hz}$), and acceleration highlights high-frequency gear and bearing impacts ($> 1000\ \text{Hz}$)**.

### 6.2 FFT setup: Nyquist, anti-aliasing, resolution, and windowing

An FFT analyzer digitizes a continuous time waveform over a finite capture duration $T$ using $N$ samples taken at sampling rate $f_s$, and transforms it into $N_{\text{lines}}$ discrete spectral lines up to maximum display frequency $F_{\max}$. Five core equations govern every field measurement *(Rao MV, Sec. 10.6)*:

1. **Nyquist sampling theorem and practical $2.56$ factor:** To avoid **aliasing** (where high-frequency energy above $f_s/2$ folds back and masquerades as a fake low-frequency peak), the sampling rate must exceed $2 F_{\max}$. Because real analog anti-aliasing low-pass filters need a finite roll-off skirt above $F_{\max}$, industrial analyzers standardize on:
   $$f_s = 2.56\,F_{\max} \qquad \left(\text{giving } N_{\text{lines}} = \frac{N}{2.56}\right)$$
   For example, $N = 4096$ samples produces $4096 / 2.56 = 1600$ usable spectral lines.
2. **Frequency resolution $\Delta f$ and capture time $T$:** The spacing between adjacent frequency bins is strictly the reciprocal of the capture window length $T$:
   $$\Delta f = \frac{F_{\max}}{N_{\text{lines}}} = \frac{1}{T}$$
   To separate two closely spaced peaks (such as $2\times$ line frequency $120\ \text{Hz}$ and $2\times$ shaft speed $118\ \text{Hz}$ on a 2-pole induction motor, or pole-pass sidebands separated by $2\ \text{Hz}$), you need $\Delta f$ at most one-third of their spacing. Doubling the number of lines doubles $T$ (slower data collection) for the same $F_{\max}$.
3. **Spectral leakage and windowing:** The FFT mathematically assumes the captured block of length $T$ repeats periodically forever. Any sine wave that does not complete an exact integer number of cycles inside $T$ creates a step discontinuity at the block edges that smears energy into neighboring bins (**spectral leakage**). Multiplying the time block by a **Hanning (Hann) window** smoothly tapers both ends to zero, suppressing leakage for continuous rotating machinery signals (at a small trade-off of slightly wider peaks). For short hammer impacts during modal testing, use a **Force/Exponential window**; for precise amplitude calibration of a single tone, use a **Flat-top window**.
4. **Broadband RMS velocity from discrete FFT lines (Parseval's theorem):** When a spectrum contains uncorrelated harmonic lines with individual RMS amplitudes $v_{\text{rms},k} = v_{\text{pk},k}/\sqrt{2}$, the overall broadband RMS velocity across the band is their root-sum-of-squares (RSS):
   $$v_{\text{rms,total}} = \sqrt{\sum_k v_{\text{rms},k}^2} = \sqrt{\frac{1}{2}\sum_k v_{\text{pk},k}^2}$$

### 6.3 ISO 20816-3:2022 vibration severity zones

**ISO 20816-3:2022** (which superseded the older ISO 10816-3 standard) evaluates overall broadband casing vibration severity ($v_{\text{rms}}$ in $\text{mm/s}$, measured over $10\ \text{Hz}$ to $1000\ \text{Hz}$ for machines running above $600\ \text{rpm}$, or $2\ \text{Hz}$ to $1000\ \text{Hz}$ for slower machines from $120\ \text{rpm}$ to $600\ \text{rpm}$) for industrial machines with power above $15\ \text{kW}$ and speeds from $120\ \text{rpm}$ to $30{,}000\ \text{rpm}$ *(ISO 20816-3:2022)*.

Machines are classified by **power/size group** and **support flexibility**:
- **Group 1 (Large machines):** Rated power $> 300\ \text{kW}$ up to $50\ \text{MW}$, or electrical machines with shaft height $H \ge 315\ \text{mm}$.
- **Group 2 (Medium machines):** Rated power $15\ \text{kW}$ to $300\ \text{kW}$, or electrical machines with shaft height $160\ \text{mm} \le H < 315\ \text{mm}$.
- **Rigid vs. Flexible support:** A support is **rigid** if the lowest natural frequency of the combined machine-and-support system in the measurement direction exceeds the main excitation frequency ($1\times$ shaft speed) by at least $25\%$; otherwise it is **flexible** (e.g., spring-isolated skids or tall steel mezzanines).

| Machine group & support | Zone A (Newly commissioned) | Zone B (Unrestricted long-term) | Zone C (Restricted; plan repair) | Zone D (Damage imminent; trip) |
|---|---|---|---|---|
| **Group 2, Rigid** ($15\text{ to }300\ \text{kW}$) | $\le 1.4\ \text{mm/s}$ | $1.4\text{ to }2.8\ \text{mm/s}$ | $2.8\text{ to }4.5\ \text{mm/s}$ | $> 4.5\ \text{mm/s}$ |
| **Group 2, Flexible** | $\le 2.3\ \text{mm/s}$ | $2.3\text{ to }4.5\ \text{mm/s}$ | $4.5\text{ to }7.1\ \text{mm/s}$ | $> 7.1\ \text{mm/s}$ |
| **Group 1, Rigid** ($> 300\ \text{kW}$) | $\le 2.3\ \text{mm/s}$ | $2.3\text{ to }4.5\ \text{mm/s}$ | $4.5\text{ to }7.1\ \text{mm/s}$ | $> 7.1\ \text{mm/s}$ |
| **Group 1, Flexible** | $\le 3.5\ \text{mm/s}$ | $3.5\text{ to }7.1\ \text{mm/s}$ | $7.1\text{ to }11.0\ \text{mm/s}$ | $> 11.0\ \text{mm/s}$ |

> [!tip] Quick fact
> ISO 20816-3 zone limits are strictly in **broadband RMS velocity ($\text{mm/s}$)**, never zero-to-peak or single-line amplitude. A common field mistake is comparing a peak velocity reading directly against the ISO table, which inflates the apparent severity by $\sqrt{2} = 1.414$ ($+41\%$) and triggers false Zone C alarms.

![[mdof-06-transducers-fft-iso20816.webp|480]]
*(a) Usable frequency bands of proximity probes, velocity pickups, and IEPE accelerometers; (b) ISO 20816-3:2022 Group 2 Rigid severity zones with the Worked Example 6 pump's overall RMS velocity ($3.27\ \text{mm/s}$, Zone C) plotted against the zone boundaries.*

> [!example] Worked Example 6. FFT acquisition setup and ISO 20816-3 severity audit
> A $250\ \text{kW}$ horizontal centrifugal pump (5 impeller vanes) runs at $1780\ \text{rpm}$ on a massive concrete foundation (lowest foundation resonance $> 60\ \text{Hz}$). An analyst configures an FFT analyzer with $F_{\max} = 1000\ \text{Hz}$ and $N_{\text{lines}} = 1600$ lines. The measured bearing-housing velocity spectrum shows three dominant zero-to-peak lines: $1\times$ running speed ($29.67\ \text{Hz}$) at $3.80\ \text{mm/s pk}$, $2\times$ running speed ($59.33\ \text{Hz}$) at $1.60\ \text{mm/s pk}$, and $5\times$ vane pass ($148.33\ \text{Hz}$) at $2.10\ \text{mm/s pk}$ (all other bins negligible). Determine: (a) the analyzer's frequency resolution $\Delta f$, capture duration $T$, sampling rate $f_s$, and sample count $N$, (b) the overall broadband RMS velocity $v_{\text{rms}}$ and its ISO 20816-3:2022 zone classification, and (c) the $1\times$ peak-to-peak displacement amplitude in $\mu\text{m}$.
>
> **Basis.** Industrial $2.56$ anti-aliasing factor; Parseval RSS summation for uncorrelated harmonic peaks; ISO 20816-3:2022 classification for $250\ \text{kW}$ machine on a rigid foundation.
>
> **Step 1. Compute FFT acquisition parameters.**
> $$\Delta f = \frac{F_{\max}}{N_{\text{lines}}} = \frac{1000\ \text{Hz}}{1600} = 0.625\ \text{Hz/line}$$
> $$T = \frac{1}{\Delta f} = \frac{1}{0.625\ \text{Hz}} = 1.60\ \text{s}$$
> $$f_s = 2.56\,F_{\max} = 2.56(1000\ \text{Hz}) = 2560\ \text{Hz}$$
> $$N = f_s T = (2560\ \text{Hz})(1.60\ \text{s}) = 4096\ \text{samples}$$
>
> **Step 2. Convert each zero-to-peak spectral line to RMS and compute overall broadband $v_{\text{rms}}$.**
> $$v_{\text{rms},1\times} = \frac{3.80}{\sqrt{2}} = 2.687\ \text{mm/s}, \qquad v_{\text{rms},2\times} = \frac{1.60}{\sqrt{2}} = 1.131\ \text{mm/s}, \qquad v_{\text{rms},5\times} = \frac{2.10}{\sqrt{2}} = 1.485\ \text{mm/s}$$
> $$v_{\text{rms,total}} = \sqrt{2.687^2 + 1.131^2 + 1.485^2} = \sqrt{7.220 + 1.280 + 2.205} = \sqrt{10.705} = 3.272\ \text{mm/s}$$
>
> **Step 3. Classify the machine under ISO 20816-3:2022.**
> Rated power is $250\ \text{kW}$ (within $15\text{ to }300\ \text{kW}$ $\implies$ **Group 2**), and the foundation natural frequency ($> 60\ \text{Hz}$) exceeds $1.25 \times 29.67 = 37.1\ \text{Hz}$ ($\implies$ **Rigid** support). For Group 2 Rigid, Zone B ends at $2.8\ \text{mm/s}$ and Zone C spans $2.8\text{ to }4.5\ \text{mm/s}$. Because $v_{\text{rms}} = 3.27\ \text{mm/s}$ falls inside $2.8\text{ to }4.5\ \text{mm/s}$, the pump is in **Zone C** (restricted operation; schedule corrective balancing/alignment).
>
> **Step 4. Convert the $1\times$ velocity peak to peak-to-peak displacement.**
> $$\omega_{1\times} = 2\pi(29.667\ \text{Hz}) = 186.40\ \text{rad/s}$$
> $$x_{\text{pk}} = \frac{v_{\text{pk},1\times}}{\omega_{1\times}} = \frac{3.80\ \text{mm/s}}{186.40\ \text{rad/s}} = 0.02039\ \text{mm} = 20.39\ \mu\text{m}$$
> $$x_{\text{pp}} = 2 x_{\text{pk}} = 40.77\ \mu\text{m}\ \text{pk-pk}$$
>
> > [!success] Answer
> > (a) $\Delta f = 0.625\ \text{Hz}$, $T = 1.60\ \text{s}$, $f_s = 2560\ \text{Hz}$, $N = 4096$ samples.
> > (b) $v_{\text{rms}} = 3.27\ \text{mm/s}$ $\implies$ **ISO 20816-3 Group 2 Rigid, Zone C** (plan corrective maintenance).
> > (c) $1\times$ displacement amplitude: $x_{\text{pp}} = 40.8\ \mu\text{m}\ \text{pk-pk}$ ($x_{\text{pk}} = 20.4\ \mu\text{m}$).

---

## 7. Rotating machinery fault diagnostics

Once an ISO 20816-3 audit flags rising vibration, the FFT spectrum tells you **what** is failing and **where**. Every mechanical defect modulates force at a signature kinematic frequency tied to shaft speed $f_r = N/60$, blade/tooth count, or bearing geometry. Separating faults reliably requires checking **three clues together**: frequency location, measurement direction (radial vs. axial), and phase or sideband pattern. *(Rao MV, Sec. 10.8; Mobley, Vibration Fundamentals; Yelve & Naskar 2024, Ch. 1)*

### 7.1 Low-frequency shaft, alignment, looseness, oil whirl, and electrical faults

Low-frequency diagnostics focus on multiples and sub-harmonics of the shaft running frequency $f_r$ ($1\times$):

| Fault mechanism | Dominant FFT signature | Direction & phase clue | Key diagnostic discriminator |
|---|---|---|---|
| **Mass unbalance** | Pure **$1\times$** peak (often $> 80\%$ of total energy); amplitude scales with $N^2$ | **Radial** (horizontal and vertical); $90^\circ$ phase shift between H and V on same bearing | No significant $2\times$ or $3\times$; steady phase |
| **Angular misalignment** | High **$1\times$ and $2\times$** (sometimes $3\times$) | Strong **axial** vibration; **$180^\circ$ axial phase shift** across the coupling | Axial $1\times$ exceeds $50\%$ of radial $1\times$ |
| **Parallel (offset) misalignment** | Strong **$2\times$** (often larger than $1\times$), plus $1\times$ and $3\times$ | **Radial**; **$180^\circ$ radial phase shift** across the coupling | $2\times$ dominant radially without high axial |
| **Bent shaft** | High **$1\times$** (bend near center) or **$2\times$** (bend near coupling) | High **axial** vibration; **$180^\circ$ axial phase shift** across the two ends of the *same* machine | Opposite axial phase between inboard and outboard bearings of one casing |
| **Mechanical looseness** | **Type A/B (structural/baseplate):** $1\times, 2\times, 3\times$; **Type C (bearing clearance):** rich harmonic comb ($1\times$ to $10\times$) + **$0.5\times, 1.5\times, 2.5\times$** sub-harmonics | Highly directional (vertical on loose foot); erratic, unstable phase | Raised noise floor and half-order ($0.5\times$) harmonics |
| **Oil whirl / oil whip** | Sub-synchronous peak at **$0.42\times$ to $0.48\times$** (fluid-film journal bearings only) | Radial; forward-precessing shaft orbit | **Oil whirl** tracks $0.45\times N$ as speed rises; **oil whip** locks onto $\omega_{cr,1}$ once $N > 2 N_{cr,1}$ and grows violently |
| **AC induction motor electrical faults** | **$2 f_L$** ($120\ \text{Hz}$ on $60\ \text{Hz}$ grid; $100\ \text{Hz}$ on $50\ \text{Hz}$ grid) with **$1\times$ and $2\times$** plus **pole-pass sidebands** $\pm f_{pp}$ | Radial; **vanishes instantaneously** the moment electrical power is tripped (coast-down test) | Pole-pass frequency $f_{pp} = p\,s\,f_L = 2 f_{\text{slip}} \times (\text{pole pairs})$, where $s = (N_s - N)/N_s$ |

> [!tip] Quick fact
> To distinguish **electrical stator eccentricity** ($2 f_L = 120\ \text{Hz}$) from **mechanical misalignment** ($2\times \approx 119\ \text{Hz}$ on a 2-pole $3570\ \text{rpm}$ motor), perform a **power-off coast-down**: an electrical $2 f_L$ peak drops to zero instantaneously the instant the breaker opens, while a mechanical $2\times$ peak decays gradually as the rotor slows down.

### 7.2 Gearbox diagnostics: GMF, sidebands, and hunting tooth frequency

A healthy meshing gear pair with $Z_1$ teeth on the input pinion (speed $f_{\text{in}}$) and $Z_2$ teeth on the output gear (speed $f_{\text{out}} = f_{\text{in}} Z_1 / Z_2$) always produces a **gear mesh frequency (GMF)** and its harmonics ($2\,\text{GMF}, 3\,\text{GMF}$):

$$\text{GMF} = Z_1 f_{\text{in}} = Z_2 f_{\text{out}}$$

A healthy GMF amplitude varies smoothly with transmitted torque load, so **GMF amplitude alone does not prove a damaged tooth**. Instead, look for **amplitude- and frequency-modulation sidebands** bracketing the GMF (and its harmonics):
- **Sidebands spaced at $\text{GMF} \pm k\,f_{\text{in}}$** pinpoint a cracked, chipped, or eccentric **input pinion** (the fault hits the mesh once per pinion revolution).
- **Sidebands spaced at $\text{GMF} \pm k\,f_{\text{out}}$** pinpoint a damaged or eccentric **output gear** (the fault hits the mesh once per gear revolution).
- **Hunting tooth frequency ($f_{\text{HT}}$):** If a damaged tooth on the pinion and a damaged tooth on the gear collide periodically, the beat repeats at:
  $$f_{\text{HT}} = \frac{\text{GMF} \cdot \gcd(Z_1, Z_2)}{Z_1 Z_2}$$
  When $Z_1$ and $Z_2$ are coprime ($\gcd = 1$, standard good gear design so every tooth mates equally with every other tooth), $f_{\text{HT}} = \text{GMF} / (Z_1 Z_2)$, a very low sub-synchronous repetition rate audible as a rhythmic thump.

### 7.3 Rolling-element bearing defect frequencies and four-stage failure progression

When a microscopic spall forms on a bearing raceway or rolling element, each impact generates a train of impulses at one of four **non-synchronous kinematic defect frequencies** (note that they are almost never exact integers of $f_r$, which immediately separates them from shaft harmonics). For a bearing with stationary outer race, rotating inner race at frequency $f_r$, $n_b$ rolling elements of diameter $d_b$, pitch diameter $D_p$, and contact angle $\phi$ *(Rao MV, Sec. 10.8)*:

$$\text{FTF} = \frac{f_r}{2}\left(1 - \frac{d_b}{D_p}\cos\phi\right) \qquad \text{(Fundamental Train / Cage Frequency)}$$

$$\text{BPFO} = \frac{n_b f_r}{2}\left(1 - \frac{d_b}{D_p}\cos\phi\right) = n_b\,\text{FTF} \qquad \text{(Ball Pass Frequency Outer)}$$

$$\text{BPFI} = \frac{n_b f_r}{2}\left(1 + \frac{d_b}{D_p}\cos\phi\right) \qquad \text{(Ball Pass Frequency Inner)}$$

$$\text{BSF} = \frac{D_p f_r}{2 d_b}\left[1 - \left(\frac{d_b}{D_p}\cos\phi\right)^2\right] \qquad \text{(Ball Spin Frequency)}$$

Two structural identities serve as instant algebraic sanity checks on every bearing calculation:
1. **Exact sum rule:** $\text{BPFO} + \text{BPFI} = n_b f_r$ (the $\frac{d_b}{D_p}\cos\phi$ terms cancel identically).
2. **Sideband diagnostic clue:** Because the outer race is stationary inside the load zone, a **BPFO** defect shows clean harmonics ($1\times, 2\times, 3\times\,\text{BPFO}$) with **no $1\times$ sidebands**. Because the inner race rotates *through* the load zone once per shaft revolution, a **BPFI** defect is amplitude-modulated at $f_r$ and shows **$1\times$ sidebands at $\text{BPFI} \pm f_r$**. Similarly, a rolling-element defect spins in and out of contact as the cage orbits, which creates **$2\times\text{BSF}$** impacts with **$\pm \text{FTF}$ sidebands**.

When bearing geometry ($d_b, D_p, \phi$) is unavailable in the field, engineers use the classic **empirical approximations** for standard $n_b \in [6, 12]$ bearings: $\text{BPFO} \approx 0.4\,n_b f_r$ and $\text{BPFI} \approx 0.6\,n_b f_r$.

Rolling-element bearings fail in **four recognizable stages** that dictate maintenance lead time:
- **Stage 1 (Sub-surface micro-cracking, months of life left):** Normal velocity FFT ($10\text{ to }1000\ \text{Hz}$) looks completely flat. Defects appear only in ultrasonic/high-frequency shock bands ($20\ \text{kHz}$ to $60\ \text{kHz}$) via **high-frequency demodulation (enveloping)** or Shock Pulse Monitoring (SPM).
- **Stage 2 (Micro-spalling rings bearing natural frequencies):** Impacts ring the bearing's structural natural frequencies ($500\ \text{Hz}$ to $2000\ \text{Hz}$). Enveloping (band-pass filtering around the high-frequency carrier, rectifying, and taking an FFT of the envelope) exposes crisp BPFO/BPFI peaks before they emerge in the standard velocity spectrum.
- **Stage 3 (Visible spalling, weeks of life left):** Fundamental BPFO/BPFI/BSF peaks and their harmonics plus $1\times$ sidebands appear clearly in the standard velocity FFT. **Schedule bearing replacement at the next planned outage.**
- **Stage 4 (Severe flaking and cage wear, hours to days left):** Discrete bearing peaks actually *drop* in amplitude as the worn raceway turns into broadband random noise ("haystack" raised noise floor) accompanied by elevated $1\times$ looseness harmonics and rapid temperature rise. **Shut down immediately to prevent shaft seizure.**

![[mdof-07-machinery-fault-spectra.webp|480]]
*Diagnostic FFT spectral fingerprints across four common plant faults: (a) pure $1\times$ radial unbalance vs. $2\times$ misalignment; (b) mechanical looseness with $0.5\times$ sub-harmonics and a long harmonic comb; (c) gearbox mesh frequency (GMF) flanked by pinion ($f_{\text{in}}$) vs. gear ($f_{\text{out}}$) sidebands; (d) Stage 3 inner-race bearing defect (BPFI) with characteristic $\pm 1\times$ load-zone sidebands (Worked Example 7).*

> [!example] Worked Example 7. Multi-component FFT fault audit of a motor-gearbox-pump train
> A 4-pole, $60\ \text{Hz}$ AC induction motor drives a single-stage spur gearbox ($Z_1 = 23$ teeth on the input pinion, $Z_2 = 67$ teeth on the output gear) at measured input speed $N_{\text{in}} = 1770\ \text{rpm}$. The input pinion is supported by a 6310 deep-groove ball bearing ($n_b = 8$ balls, $d_b = 19.05\ \text{mm}$, $D_p = 80.0\ \text{mm}$, contact angle $\phi = 0^\circ$).
> **(a)** Compute the motor slip $s$, pole-pass frequency $f_{pp}$, output shaft frequency $f_{\text{out}}$, gear mesh frequency $\text{GMF}$, and hunting tooth frequency $f_{\text{HT}}$.
> **(b)** Compute all four 6310 bearing defect frequencies ($\text{FTF}$, $\text{BPFO}$, $\text{BPFI}$, $\text{BSF}$) and verify the $\text{BPFO} + \text{BPFI}$ identity.
> **(c)** A routine velocity FFT on the input-pinion bearing housing reveals two abnormal peak clusters: Cluster A shows peaks at $116.6\ \text{Hz}$, $146.1\ \text{Hz}$, and $175.6\ \text{Hz}$ (with harmonics near $292.2\ \text{Hz}$); Cluster B shows a strong peak at $678.5\ \text{Hz}$ flanked by sidebands at $668.4\ \text{Hz}$ and $688.6\ \text{Hz}$. Identify the exact faulty component for each cluster.
>
> **Basis.** Stationary outer race, rotating inner race; 4-pole ($p = 4$) $60\ \text{Hz}$ synchronous speed $N_s = 120 f_L / p = 1800\ \text{rpm}$.
>
> **Step 1. Compute motor electrical, shaft, and gearbox frequencies.**
> $$f_{\text{in}} = \frac{1770\ \text{rpm}}{60} = 29.500\ \text{Hz}, \qquad s = \frac{1800 - 1770}{1800} = 0.01667\ (1.67\%)$$
> $$f_{pp} = p\,s\,f_L = (4)(0.01667)(60\ \text{Hz}) = 4.00\ \text{Hz}, \qquad 2f_L = 120.0\ \text{Hz}$$
> $$f_{\text{out}} = f_{\text{in}}\frac{Z_1}{Z_2} = (29.500\ \text{Hz})\frac{23}{67} = 10.127\ \text{Hz}\ (607.6\ \text{rpm})$$
> $$\text{GMF} = Z_1 f_{\text{in}} = (23)(29.500\ \text{Hz}) = 678.50\ \text{Hz}$$
> Because $23$ and $67$ are prime ($\gcd = 1$), the hunting tooth frequency is:
> $$f_{\text{HT}} = \frac{\text{GMF}}{Z_1 Z_2} = \frac{678.50}{23 \times 67} = 0.4403\ \text{Hz}$$
>
> **Step 2. Compute the four 6310 bearing defect frequencies.**
> First evaluate the geometry ratio $\dfrac{d_b}{D_p}\cos\phi = \dfrac{19.05}{80.0}\cos 0^\circ = 0.238125$:
> $$\text{FTF} = \frac{29.500}{2}(1 - 0.238125) = 11.24\ \text{Hz}\ (0.381\times)$$
> $$\text{BPFO} = \frac{8(29.500)}{2}(1 - 0.238125) = 89.90\ \text{Hz}\ (3.047\times)$$
> $$\text{BPFI} = \frac{8(29.500)}{2}(1 + 0.238125) = 146.10\ \text{Hz}\ (4.952\times)$$
> $$\text{BSF} = \frac{(80.0)(29.500)}{2(19.05)}\left[1 - (0.238125)^2\right] = 61.942(0.94330) = 58.43\ \text{Hz}\ (1.981\times)$$
> *Sanity check:* $\text{BPFO} + \text{BPFI} = 89.90 + 146.10 = 236.00\ \text{Hz} = 8(29.500) = n_b f_{\text{in}}$. Exact match.
>
> **Step 3. Match the measured FFT clusters to physical components.**
> - **Cluster A ($116.6,\ 146.1,\ 175.6\ \text{Hz}$):** The center line at $146.1\ \text{Hz}$ matches **$\text{BPFI} = 146.10\ \text{Hz}$** exactly, and the flanking peaks sit at $146.10 - 29.50 = 116.60\ \text{Hz}$ and $146.10 + 29.50 = 175.60\ \text{Hz}$ ($\text{BPFI} \pm 1\times f_{\text{in}}$), with $2\times\text{BPFI} = 292.2\ \text{Hz}$. Diagnosis: **Stage 3 inner-race spall on the input-shaft 6310 ball bearing**.
> - **Cluster B ($668.4,\ 678.5,\ 688.6\ \text{Hz}$):** The carrier at $678.5\ \text{Hz}$ is **$\text{GMF} = 678.50\ \text{Hz}$**. Check the sideband spacing: $688.6 - 678.5 = 10.1\ \text{Hz}$ and $678.5 - 668.4 = 10.1\ \text{Hz}$, which equals **$f_{\text{out}} = 10.13\ \text{Hz}$** (not $f_{\text{in}} = 29.50\ \text{Hz}$). Diagnosis: **damaged or eccentric tooth on the 67-tooth output gear** (not the input pinion).
>
> > [!success] Answer
> > (a) $s = 1.67\%$, $f_{pp} = 4.00\ \text{Hz}$, $f_{\text{out}} = 10.13\ \text{Hz}$, $\text{GMF} = 678.5\ \text{Hz}$, $f_{\text{HT}} = 0.440\ \text{Hz}$.
> > (b) $\text{FTF} = 11.24\ \text{Hz}$, $\text{BPFO} = 89.90\ \text{Hz}$, $\text{BPFI} = 146.10\ \text{Hz}$, $\text{BSF} = 58.43\ \text{Hz}$ ($\text{BPFO} + \text{BPFI} = 236.0\ \text{Hz} = n_b f_{\text{in}}$).
> > (c) Cluster A = **inner-race defect (Stage 3) on the input 6310 bearing** ($\text{BPFI} \pm f_{\text{in}}$); Cluster B = **tooth fault or eccentricity on the 67-tooth output gear** ($\text{GMF} \pm f_{\text{out}}$).

---

## 8. Self-checks

Try each question on paper before opening the answer.

> [!question]- 1. Why does a free-free 2-rotor torsional shaft have one natural frequency equal to zero?
> What physical motion corresponds to $\omega_1 = 0$, and how do the two disks move relative to each other in the elastic mode $\omega_2$?
>
> > [!success]- Answer
> > Because no shaft end is fixed to ground, the stiffness matrix $[K]$ is singular ($\det[K] = 0$), yielding a **rigid-body rotation mode** $\omega_1 = 0$ with mode shape $\{1, 1\}^T$ (both disks spin together with zero twist). In the single elastic mode $\omega_2 = \sqrt{k_t(J_1 + J_2)/(J_1 J_2)}$, the two disks twist in opposite directions with angular momentum conserved: $J_1 \Theta_1 + J_2 \Theta_2 = 0$, so $\Theta_2/\Theta_1 = -J_1/J_2$ and a stationary nodal point lies on the shaft between them.

> [!question]- 2. Orthogonality check on two candidate mode shapes
> A 2-DOF system has mass matrix $[M] = \operatorname{diag}(2,\ 8)\ \text{kg}$. Someone claims its two mode shapes are $\mathbf{X}^{(1)} = \{1,\ 1\}^T$ and $\mathbf{X}^{(2)} = \{1,\ -1\}^T$. Without knowing $[K]$, prove whether this claim is mathematically possible.
>
> > [!success]- Answer
> > Impossible. For distinct natural frequencies, modes must be **$[M]$-orthogonal**, meaning $(\mathbf{X}^{(1)})^T[M]\mathbf{X}^{(2)} = 0$ (not geometrically orthogonal $\mathbf{X}^{(1)}\cdot\mathbf{X}^{(2)} = 0$). Here:
> > $$\{1,\ 1\}\begin{bmatrix} 2 & 0 \\ 0 & 8 \end{bmatrix}\begin{Bmatrix} 1 \\ -1 \end{Bmatrix} = 2(1)(1) + 8(1)(-1) = -6 \neq 0$$
> > If $\mathbf{X}^{(1)} = \{1,\ 1\}^T$, the true second mode must satisfy $2(1)(X_1^{(2)}) + 8(1)(X_2^{(2)}) = 0 \implies X_1^{(2)} / X_2^{(2)} = -4$, such as $\{4,\ -1\}^T$.

> [!question]- 3. Driving-point vs. transfer FRF antiresonance
> During an impact-hammer modal test on a 2-mass skid, you tap mass $1$ and measure acceleration at mass $1$, then move the accelerometer to mass $2$ while still tapping mass $1$. Which FRF is guaranteed to show a sharp antiresonance valley between $\omega_1$ and $\omega_2$, and why?
>
> > [!success]- Answer
> > The **driving-point FRF $H_{11}(\omega)$** (tap and sensor both at mass $1$). Every modal numerator $P_{1i}^2 \ge 0$ is strictly positive, so the real parts of Mode 1 (which flips negative above $\omega_1$) and Mode 2 (still positive below $\omega_2$) must cancel at a frequency between $\omega_1$ and $\omega_2$ to form an antiresonance. In the transfer FRF $H_{21}(\omega)$, the numerator $P_{22}P_{12}$ is negative for the out-of-phase second mode, so both modes add in the same direction between $\omega_1$ and $\omega_2$ and the antiresonance vanishes.

> [!question]- 4. Frahm absorber stroke trade-off
> A constant-speed machine experiences a $600\ \text{N}$ harmonic force at $30\ \text{Hz}$ ($\omega = 188.5\ \text{rad/s}$). An engineer proposes a lightweight $m_a = 1.0\ \text{kg}$ undamped Frahm absorber. What spring stiffness $k_a$ is required, and what is the resulting absorber displacement amplitude $|X_a|$? Is this practical?
>
> > [!success]- Answer
> > $k_a = m_a \omega^2 = (1.0)(188.5)^2 = 35{,}531\ \text{N/m}$, giving $|X_a| = F_0 / k_a = 600 / 35{,}531 = 16.9\ \text{mm}$ ($33.8\ \text{mm}$ peak-to-peak!). A $1\ \text{kg}$ mass swinging $34\ \text{mm}$ peak-to-peak at $30\ \text{Hz}$ experiences over $60\,g$ of acceleration and will rapidly fatigue the spring. Increasing $m_a$ to $10\ \text{kg}$ cuts the stroke tenfold to $1.69\ \text{mm}$.

> [!question]- 5. Den Hartog absorber tuning direction
> Why is the optimal natural frequency $\omega_{a,\text{opt}}$ of a Den Hartog damped absorber set **lower** than the primary natural frequency $\omega_1$ ($f_{\text{opt}} = \frac{1}{1+\mu} < 1$) instead of equal to $\omega_1$?
>
> > [!success]- Answer
> > As absorber damping increases toward infinity, the absorber mass locks onto the primary mass, shifting the combined single-DOF resonance down from $\omega_1$ to $\omega_1/\sqrt{1+\mu} < \omega_1$. Setting $f = 1$ makes the lower fixed point $P$ taller than $Q$; detuning the absorber down to $f_{\text{opt}} = 1/(1+\mu)$ balances the heights of $P$ and $Q$ equally at $\sqrt{1 + 2/\mu}$ and lowers the worst-case peak across all frequencies.

> [!question]- 6. FFT resolution vs. capture time
> You need to resolve a $120\ \text{Hz}$ electrical $2f_L$ peak from a $118\ \text{Hz}$ mechanical $2\times$ peak on a 2-pole motor using $F_{\max} = 400\ \text{Hz}$. If you want at least $4$ frequency bins between the two peaks ($\Delta f \le 0.5\ \text{Hz}$), what minimum number of FFT lines $N_{\text{lines}}$ and capture duration $T$ are required?
>
> > [!success]- Answer
> > $N_{\text{lines}} = F_{\max} / \Delta f = 400 / 0.5 = 800\ \text{lines}$, and $T = 1/\Delta f = 1/0.5 = 2.0\ \text{s}$ per average. (A $400$-line setup would give $\Delta f = 1.0\ \text{Hz}$ and blur the two peaks together under a Hanning window.)

> [!question]- 7. Bearing vs. shaft fault discrimination
> A pump running at $1800\ \text{rpm}$ ($30.0\ \text{Hz}$) shows a sharp velocity peak at $91.4\ \text{Hz}$ with harmonics at $182.8\ \text{Hz}$ and $274.2\ \text{Hz}$, and **no** $30\ \text{Hz}$ sidebands. Is this $3\times$ shaft misalignment, an outer-race bearing fault (BPFO), or an inner-race bearing fault (BPFI)?
>
> > [!success]- Answer
> > **Outer-race bearing defect (BPFO).** Exact $3\times$ shaft misalignment would sit at $90.0\ \text{Hz}$, not $91.4\ \text{Hz}$ ($3.047\times$, non-synchronous). The clean harmonic series ($1\times, 2\times, 3\times\,\text{BPFO}$) with **no $1\times$ sidebands** points to the stationary outer race rather than the rotating inner race (which produces $\pm 30\ \text{Hz}$ load-zone sidebands).

---

## Board-Exam Solving Guide (Under 3 Minutes)

Every board or midterm problem from this pack falls into one of six fast patterns. Match the pattern first, then run its checklist.

### Pattern 1: 2-DOF natural frequencies and mode shapes (translational or torsional)
- **Spot it:** Two masses/springs or two/three flywheels on a shaft; asks for $\omega_1, \omega_2$ and amplitude ratio $X_2/X_1$.
- **3-Minute Steps:**
  1. Write $[M]$ and $[K]$ (sum of springs attached to mass $i$ on diagonal $K_{ii}$; negative of connecting spring $-k_{ij}$ off-diagonal).
  2. Expand $\det([K] - \omega^2[M]) = 0$ into a quadratic in $\lambda = \omega^2$, solve via quadratic formula, and take square roots.
  3. Substitute each $\omega_i^2$ into the first row $(K_{11} - M_{11}\omega_i^2)X_1 + K_{12}X_2 = 0$ to get $X_2/X_1$.
- **Traps & conventions:** Forgetting to take the square root of $\lambda = \omega^2$; mixing up $\text{rad/s}$ and $\text{Hz}$ ($f = \omega / 2\pi$); forgetting the rigid-body mode $\omega_1 = 0$ on a free-free shaft.
- **Sanity check:** Mode 1 has $X_2/X_1 > 0$ (in-phase); Mode 2 has $X_2/X_1 < 0$ (out-of-phase); verify $(\mathbf{X}^{(1)})^T[M]\mathbf{X}^{(2)} = 0$.

### Pattern 2: Modal decoupling and free-vibration time response
- **Spot it:** Given $[M]$, $[K]$, and initial conditions $\mathbf{x}(0), \dot{\mathbf{x}}(0)$; asks for $x_1(t), x_2(t)$ or modal coordinates $q_i(t)$.
- **3-Minute Steps:**
  1. Normalize each mode $\mathbf{X}^{(i)}$ by $\sqrt{(\mathbf{X}^{(i)})^T[M]\mathbf{X}^{(i)}}$ to form $[P]$ so $[P]^T[M][P] = [I]$.
  2. Transform initial conditions via $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$ and $\dot{\mathbf{q}}(0) = [P]^T[M]\dot{\mathbf{x}}(0)$.
  3. Write $q_i(t) = q_i(0)\cos(\omega_i t) + [\dot{q}_i(0)/\omega_i]\sin(\omega_i t)$, then recover $\mathbf{x}(t) = [P]\mathbf{q}(t)$.
- **Traps & conventions:** Using $[P]^T\mathbf{x}(0)$ while forgetting the $[M]$ factor in $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$ (only valid if $[M] = [I]$).
- **Sanity check:** Evaluate your final $x_1(0)$ and $x_2(0)$ at $t = 0$; they must reproduce the given initial displacements identically.

### Pattern 3: Rayleigh proportional damping calibration
- **Spot it:** Given $\zeta_1$ at $\omega_1$ and $\zeta_2$ at $\omega_2$; asks for $\alpha, \beta$ in $[C] = \alpha[M] + \beta[K]$ and $\zeta_3$ at $\omega_3$.
- **3-Minute Steps:**
  1. Write $\zeta_1 = \alpha/(2\omega_1) + \beta\omega_1/2$ and $\zeta_2 = \alpha/(2\omega_2) + \beta\omega_2/2$.
  2. Solve the $2 \times 2$ linear system directly: $\beta = \dfrac{2(\zeta_2\omega_2 - \zeta_1\omega_1)}{\omega_2^2 - \omega_1^2}$ and $\alpha = 2\omega_1\zeta_1 - \beta\omega_1^2$.
  3. Plug $\alpha, \beta$ into $\zeta_3 = \alpha/(2\omega_3) + \beta\omega_3/2$.
- **Traps & conventions:** Plugging $f$ ($\text{Hz}$) instead of $\omega$ ($\text{rad/s}$) into the formula (shifts $\alpha$ by $2\pi$ and $\beta$ by $1/2\pi$).
- **Sanity check:** $\alpha$ has units $\text{s}^{-1}$, $\beta$ has units $\text{s}$; for $\omega_3 > \omega_2$, $\zeta_3$ must be larger than $\zeta_2$.

### Pattern 4: Undamped Frahm absorber sizing and split peaks
- **Spot it:** Constant-speed machine vibrating at $\omega_{\text{op}}$; asks for $m_a, k_a$, stroke $|X_a|$, or the two new resonant speeds.
- **3-Minute Steps:**
  1. Set $\omega_a = \omega_{\text{op}} = 2\pi N / 60$.
  2. If max stroke $|X_a|_{\max}$ is given: $k_a = F_0 / |X_a|_{\max}$ and $m_a = k_a / \omega_{\text{op}}^2$. If $\mu$ is given: $m_a = \mu m_1$, $k_a = m_a \omega_{\text{op}}^2$, $|X_a| = F_0 / k_a = \delta_{\text{st}}/\mu$.
  3. Split peaks (when $\omega_a = \omega_1$): $r_{1,2}^2 = (1 + \mu/2) \mp \sqrt{\mu + \mu^2/4}$; multiply $r_1, r_2$ by $N_{\text{op}}$.
- **Traps & conventions:** Confusing peak amplitude $|X_a|$ with peak-to-peak travel $2|X_a|$; using $N$ in rpm instead of $\omega$ in $\text{rad/s}$ inside $k_a = m_a\omega^2$.
- **Sanity check:** Verify $r_1 \cdot r_2 = 1$ (one peak sits below $1$, one above $1$).

### Pattern 5: Den Hartog optimal damped absorber
- **Spot it:** Variable-speed machine or broadband excitation with mass ratio $\mu$; asks for optimal $f_{\text{opt}}, k_a, c_a$, and peak amplitude $X_{1,\max}$.
- **3-Minute Steps:**
  1. $f_{\text{opt}} = 1/(1+\mu)$, so $\omega_{a,\text{opt}} = f_{\text{opt}}\,\omega_1$ and $k_{a,\text{opt}} = m_a \omega_{a,\text{opt}}^2$.
  2. $\zeta_{\text{opt}} = \sqrt{3\mu / [8(1+\mu)^3]}$, then $c_{a,\text{opt}} = 2\zeta_{\text{opt}} m_a \omega_1$.
  3. Peak amplification $|X_1/\delta_{\text{st}}|_{\max} = \sqrt{1 + 2/\mu}$, so $X_{1,\max} = \delta_{\text{st}}\sqrt{1 + 2/\mu}$.
- **Traps & conventions:** Mixing the two $\zeta$ conventions (multiplying $\zeta_{\text{opt}}$ by $\omega_a$ instead of $\omega_1$, or multiplying $\zeta_{a,\text{opt}}$ by $\omega_1$ instead of $\omega_a$).
- **Sanity check:** $k_{a,\text{opt}} < m_a\omega_1^2$ (softer than Frahm); $\sqrt{1 + 2/\mu}$ is typically between $3$ and $7$ for $\mu \in [0.05, 0.25]$.

### Pattern 6: FFT setup, ISO 20816-3 audit, and gearbox/bearing fault ID
- **Spot it:** Given $F_{\max}, N_{\text{lines}}$, peak velocities, gear teeth $Z_1, Z_2$, or bearing geometry $n_b, d_b, D_p, \phi$.
- **3-Minute Steps:**
  1. FFT: $\Delta f = F_{\max}/N_{\text{lines}}$, $T = 1/\Delta f$, $f_s = 2.56 F_{\max}$, $N = 2.56 N_{\text{lines}}$.
  2. ISO 20816-3: convert peak lines to RMS ($v_{\text{pk}}/\sqrt{2}$), take RSS $v_{\text{rms}} = \sqrt{\sum v_{\text{rms},k}^2}$, match machine Group (1 vs. 2) and Support (Rigid vs. Flexible).
  3. Fault ID: compute $\text{GMF} = Z_1 f_{\text{in}}$ (sidebands $\pm f_{\text{in}}$ vs. $\pm f_{\text{out}}$) and bearing $\text{FTF}, \text{BPFO}, \text{BPFI}, \text{BSF}$.
- **Traps & conventions:** Comparing zero-to-peak velocity directly to ISO RMS zone limits; adding spectral amplitudes linearly instead of RSS; using $Z_1$ instead of $Z_2$ for output shaft speed.
- **Sanity check:** Verify $\text{BPFO} + \text{BPFI} = n_b f_r$ and $\text{BPFO} < \text{BPFI}$ (roughly $0.4\,n_b f_r$ vs. $0.6\,n_b f_r$).

---

## Appendix A. Formula sheet

| Topic | Equation | Symbols & SI units |
|---|---|---|
| **MDOF matrix EOM** | $[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{F}(t)$ | $[M]$ ($\text{kg}$), $[C]$ ($\text{N}\cdot\text{s/m}$), $[K]$ ($\text{N/m}$), $\mathbf{x}$ ($\text{m}$), $\mathbf{F}$ ($\text{N}$) |
| **Generalized eigenvalue problem** | $\det([K] - \omega^2[M]) = 0$, $\ ([K] - \omega_i^2[M])\mathbf{X}^{(i)} = \mathbf{0}$ | $\omega_i$ ($\text{rad/s}$), $\mathbf{X}^{(i)}$ (dimensionless mode shape) |
| **Free-free 2-rotor torsional** | $\omega_1 = 0$, $\ \omega_2 = \sqrt{k_t\left(\dfrac{1}{J_1} + \dfrac{1}{J_2}\right)}$, $\ \dfrac{\Theta_2}{\Theta_1} = -\dfrac{J_1}{J_2}$ | $J_i$ ($\text{kg}\cdot\text{m}^2$), $k_t$ ($\text{N}\cdot\text{m/rad}$) |
| **Modal orthogonality** | $(\mathbf{X}^{(i)})^T[M]\mathbf{X}^{(j)} = 0$, $\ (\mathbf{X}^{(i)})^T[K]\mathbf{X}^{(j)} = 0 \ (i \neq j)$ | Valid for symmetric $[M], [K]$ and $\omega_i \neq \omega_j$ |
| **Mass normalization & modal EOM** | $[P]^T[M][P] = [I]$, $\ [P]^T[K][P] = [\Lambda]$, $\ \ddot{q}_i + 2\zeta_i\omega_i\dot{q}_i + \omega_i^2 q_i = Q_i(t)$ | $\mathbf{x} = [P]\mathbf{q}$, $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$, $\mathbf{Q} = [P]^T\mathbf{F}$ |
| **MDOF receptance FRF** | $H_{rs}(\omega) = \sum_{i=1}^n \dfrac{P_{ri} P_{si}}{(\omega_i^2 - \omega^2) + j(2\zeta_i\omega_i\omega)}$ | $H_{rs}$ ($\text{m/N}$); $r = s$ driving-point, $r \neq s$ transfer |
| **Rayleigh proportional damping** | $[C] = \alpha[M] + \beta[K]$, $\ \zeta_i = \dfrac{\alpha}{2\omega_i} + \dfrac{\beta\omega_i}{2}$ | $\alpha$ ($\text{s}^{-1}$), $\beta$ ($\text{s}$), $\zeta_{\min} = \sqrt{\alpha\beta}$ at $\omega = \sqrt{\alpha/\beta}$ |
| **Holzer torsional recurrence** | $T_i = T_{i-1} + J_i\omega^2\theta_i$, $\ \theta_{i+1} = \theta_i - \dfrac{T_i}{k_{ti}}$ | Free-free boundary condition: $T_n(\omega) = 0$ |
| **Undamped Frahm absorber** | $\omega_a = \sqrt{\dfrac{k_a}{m_a}} = \omega_{\text{op}}$, $\ |X_a| = \dfrac{F_0}{k_a} = \dfrac{\delta_{\text{st}}}{\mu}$ | $\mu = m_a/m_1$, $\delta_{\text{st}} = F_0/k_1$ ($\text{m}$) |
| **Frahm split resonant peaks** | $\left(\dfrac{\Omega_{1,2}}{\omega_1}\right)^2 = \left(1 + \dfrac{\mu}{2}\right) \mp \sqrt{\mu + \dfrac{\mu^2}{4}}$ | $\Omega_1\Omega_2 = \omega_1^2$ (for $\omega_a = \omega_1$) |
| **Den Hartog optimal DVA** | $f_{\text{opt}} = \dfrac{1}{1+\mu}$, $\ \zeta_{\text{opt}} = \sqrt{\dfrac{3\mu}{8(1+\mu)^3}}$, $\ \left|\dfrac{X_1}{\delta_{\text{st}}}\right|_{\max} = \sqrt{1 + \dfrac{2}{\mu}}$ | $c_{a,\text{opt}} = 2\zeta_{\text{opt}} m_a \omega_1$ ($\text{N}\cdot\text{s/m}$) |
| **Centrifugal pendulum absorber** | $\omega_p = \Omega\sqrt{\dfrac{R}{L}}$, $\ \text{order } n = \sqrt{\dfrac{R}{L}}$ | $R$ hinge radius ($\text{m}$), $L$ pendulum length ($\text{m}$) |
| **Harmonic sensor conversions** | $v_{\text{pk}} = \omega x_{\text{pk}} = \dfrac{\omega}{2} x_{\text{pp}}$, $\ a_{\text{pk}} = \omega v_{\text{pk}}$, $\ v_{\text{rms}} = \dfrac{v_{\text{pk}}}{\sqrt{2}}$ | $\omega = 2\pi f$ ($\text{rad/s}$), $x$ ($\text{m}$ or $\mu\text{m}$), $v$ ($\text{mm/s}$) |
| **FFT acquisition & RSS** | $\Delta f = \dfrac{F_{\max}}{N_{\text{lines}}} = \dfrac{1}{T}$, $\ f_s = 2.56\,F_{\max}$, $\ v_{\text{rms}} = \sqrt{\sum v_{\text{rms},k}^2}$ | $T$ ($\text{s}$), $f_s$ ($\text{Hz}$), $N = f_s T = 2.56 N_{\text{lines}}$ |
| **Gearbox & motor frequencies** | $\text{GMF} = Z_1 f_{\text{in}} = Z_2 f_{\text{out}}$, $\ f_{\text{HT}} = \dfrac{\text{GMF}\cdot\gcd(Z_1, Z_2)}{Z_1 Z_2}$, $\ f_{pp} = p\,s\,f_L$ | $Z_1, Z_2$ tooth counts, $p$ poles, $s$ slip, $f_L$ line freq ($\text{Hz}$) |
| **Rolling-element bearing defects** | $\text{FTF} = \dfrac{f_r}{2}(1 - \gamma)$, $\ \text{BPFO} = n_b\,\text{FTF}$, $\ \text{BPFI} = \dfrac{n_b f_r}{2}(1 + \gamma)$, $\ \text{BSF} = \dfrac{D_p f_r}{2 d_b}(1 - \gamma^2)$ | $\gamma = \dfrac{d_b}{D_p}\cos\phi$; check $\text{BPFO} + \text{BPFI} = n_b f_r$ |

---

## Appendix B. Board traps

1. **Forgetting to take the square root of $\lambda = \omega^2$.** The characteristic polynomial solves for $\omega^2$, not $\omega$. Check units ($\text{rad}^2/\text{s}^2$ vs. $\text{rad/s}$) before converting to $\text{Hz}$ or $\text{rpm}$.
2. **Omitting the connecting spring from diagonal entries of $[K]$.** In a 2-mass chain with middle spring $k_2$, $K_{11} = k_1 + k_2$ and $K_{22} = k_2 + k_3$, while $K_{12} = K_{21} = -k_2$. Leaving out $k_2$ on the diagonal breaks symmetry and produces wrong frequencies.
3. **Treating mode shapes as ordinary orthogonal vectors ($\mathbf{X}^{(1)}\cdot\mathbf{X}^{(2)} = 0$).** Modes are $[M]$-orthogonal and $[K]$-orthogonal, not geometrically perpendicular, unless $[M] = m[I]$.
4. **Dropping $[M]$ when projecting initial conditions into modal coordinates.** $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$ (never $[P]^T\mathbf{x}(0)$ when $[M] \neq [I]$).
5. **Assuming Rayleigh damping pins every mode to the same $\zeta$.** Choosing $\alpha$ and $\beta$ at $\omega_1$ and $\omega_2$ locks all other modes onto $\zeta(\omega) = \alpha/(2\omega) + \beta\omega/2$, which over-damps high modes ($\omega_3 > \omega_2$) and slightly under-damps modes between $\omega_1$ and $\omega_2$.
6. **Using an undamped Frahm absorber on a variable-speed machine.** A Frahm absorber creates two undamped split resonances $\Omega_1 < \omega_1 < \Omega_2$; speed drifts greater than $\pm 5\%$ to $\pm 10\%$ drive the machine straight into large-amplitude resonance.
7. **Confusing Frahm peak amplitude $|X_a|$ with peak-to-peak clearance.** $|X_a| = F_0/k_a$ is the zero-to-peak amplitude; total spring travel is $2|X_a|$.
8. **Mixing the two Den Hartog damping-ratio conventions.** $\zeta_{\text{opt}} = \sqrt{3\mu/[8(1+\mu)^3]}$ uses $\omega_1$ in $c_a = 2\zeta_{\text{opt}} m_a \omega_1$, whereas $\zeta_{a,\text{opt}} = \sqrt{3\mu/[8(1+\mu)]}$ uses $\omega_{a,\text{opt}}$ in $c_a = 2\zeta_{a,\text{opt}} m_a \omega_{a,\text{opt}}$. Mixing them creates an error factor of $(1+\mu)$.
9. **Comparing zero-to-peak velocity to ISO 20816-3 zone boundaries.** ISO 20816-3 limits are strictly broadband **RMS** velocity ($\text{mm/s}$). Divide sinusoidal zero-to-peak readings by $\sqrt{2}$ and combine multiple peaks by RSS ($\sqrt{\sum v_{\text{rms},k}^2}$) rather than linear addition.
10. **Using $2 F_{\max}$ instead of $2.56 F_{\max}$ for industrial FFT sampling rate.** Practical anti-aliasing filter roll-off requires $f_s = 2.56 F_{\max}$, so $N = 2.56 N_{\text{lines}}$ (e.g., $4096$ samples yields $1600$ lines, not $2048$).
11. **Blaming the wrong gear from GMF sidebands.** Sideband spacing around $\text{GMF}$ identifies the damaged shaft: $\text{GMF} \pm f_{\text{in}}$ means the input pinion is damaged; $\text{GMF} \pm f_{\text{out}}$ means the output gear is damaged.
12. **Assuming Stage 4 bearing failure always shows taller BPFO/BPFI peaks.** In Stage 4, severe raceway flaking destroys crisp periodic impacts; discrete BPFO/BPFI spikes drop into a broad elevated noise floor ("haystack") while overall vibration and temperature spike.

---

## Appendix C. Source index

### Primary textbook mapping (Rao, *Vibration of Continuous Systems*, 2nd ed., 2019)

| Section in this pack | Rao 2019 reference | Coverage |
|---|---|---|
| Sec. 1 (MDOF equations, coupling, eigenvalues) | Sec. 2.2.1 to 2.2.2, pp. 43 to 48 | Matrix equations of motion, coordinate coupling, free-vibration eigenvalue problem |
| Sec. 2 (Orthogonality, modal analysis, Example 2) | Sec. 2.2.2 to 2.2.3, Examples 2.2 to 2.3, pp. 46 to 52 | $[M]$- and $[K]$-orthogonality, mass normalization, modal initial-value decoupling |
| Sec. 3 (Forced MDOF, proportional & general damping) | Sec. 2.2.4 to 2.2.6, Eqs. 2.138 to 2.163, pp. 52 to 60 | Forced modal superposition, Rayleigh proportional damping, state-space Duncan formulation |

### Supplementary textbooks, standards, and course packs

| Reference | Sections used | Topics covered |
|---|---|---|
| Rao, S. S., *Mechanical Vibrations* (6th ed.) | Ch. 5 (5.1 to 5.6), Ch. 6 (6.1 to 6.15), Ch. 7 (7.4 to 7.6), Ch. 9 (9.11), Ch. 10 (10.2 to 10.8) | 2-DOF coupling, Stodola matrix iteration, Holzer torsional tabulation, Frahm & Den Hartog absorbers, transducers, FFT, bearing/gearbox diagnostics |
| Den Hartog, J. P., *Mechanical Vibrations* (4th ed.) | Sec. 3.2 to 3.3 (pp. 87 to 106), Sec. 5.5 | Frahm absorber derivation, fixed-points theorem, optimal tuning/damping, centrifugal pendulum order-tuned absorber |
| Inman, D. J., *Engineering Vibration* (4th ed.) | Ch. 4 (4.1 to 4.6), Sec. 5.3 | Modal analysis, driving-point vs. transfer FRFs, damped vibration absorbers |
| Thomson, W. T. & Dahleh, M. D., *Theory of Vibration with Applications* (5th ed.) | Ch. 5 to 7 | Coordinate coupling, principal coordinates, Holzer method, matrix iteration |
| ISO 20816-3:2022 | Industrial machines $> 15\ \text{kW}$, $120\text{ to }30{,}000\ \text{rpm}$ | Broadband RMS velocity severity zones (Group 1 & Group 2, Rigid & Flexible supports) |
| Yelve, N. P. & Naskar, S. (2024), *Vibration-Based Fault Diagnosis* | Ch. 1 (pp. 1 to 11) | Experimental fault identification in journal bearings and rotating machinery |
| [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]] | Prerequisite pack | SDOF base excitation (transducer basis), Rayleigh/Dunkerley critical speed bounds, force transmissibility |
| [[Advanced math- matrices, vectors & complex numbers]] | Prerequisite pack | Symmetric eigenvalues/eigenvectors, quadratic forms, Cramer's rule, complex phasors |

### Figure inventory (`Images/`)

| Figure file | Embedded in | Content |
|---|---|---|
| `mdof-01-2dof-coupling-modes.webp` | Sec. 1.3 | 2-DOF spring-mass schematic, in-phase/out-of-phase mode shapes, and static vs. dynamic coupling |
| `mdof-02-modal-decoupling-response.webp` | Sec. 2.2 | Uncoupled modal coordinates $q_1(t), q_2(t)$ superposed into coupled physical responses $x_1(t), x_2(t)$ (Worked Example 2) |
| `mdof-03-rayleigh-damping-and-frf.webp` | Sec. 3.3 | Rayleigh damping curve $\zeta(\omega)$ (Worked Example 3) and driving-point vs. transfer FRF antiresonance |
| `mdof-04-frahm-absorber-split-peaks.webp` | Sec. 4.3 | Undamped Frahm absorber schematic and split-peak FRF curves for $\mu = 0.05, 0.10, 0.25$ (Worked Example 4) |
| `mdof-05-den-hartog-fixed-points.webp` | Sec. 5.2 | Den Hartog fixed points $P$ and $Q$ across $\zeta = 0, 0.08, 0.168, 0.40, \infty$ for $\mu = 0.10$ (Worked Example 5) |
| `mdof-06-transducers-fft-iso20816.webp` | Sec. 6.3 | Sensor frequency bands and ISO 20816-3:2022 Group 2 Rigid severity zones with Worked Example 6 audit |
| `mdof-07-machinery-fault-spectra.webp` | Sec. 7.3 | Diagnostic FFT spectral fingerprints for unbalance/misalignment, looseness, gearbox GMF sidebands, and BPFI bearing spall (Worked Example 7) |
