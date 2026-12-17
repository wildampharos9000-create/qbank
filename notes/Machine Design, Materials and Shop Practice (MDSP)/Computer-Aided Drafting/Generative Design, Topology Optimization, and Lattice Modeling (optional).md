---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "Generative Design, Topology Optimization, and Lattice Modeling (optional)"
subtopic:
  - Structural topology optimization (SIMP, level-set, and filtering)
  - Generative design exploration and stress constraints
  - Design for Additive Manufacturing (DfAM) constraints
  - Cellular solids, strut lattices, and Triply Periodic Minimal Surfaces (TPMS)
  - Gibson-Ashby scaling laws and implicit SDF geometry kernels
concepts:
  - SIMP power-law penalization, compliance minimization, and optimality criteria
  - checkerboard instability, mesh dependency, and sensitivity/density filtering
  - level-set implicit boundary evolution and p-norm stress aggregation
  - generative design Pareto frontier across manufacturing processes
  - DfAM overhang angle, sacrificial supports, powder drainage, and draw direction
  - Maxwell stability criterion (stretch-dominated vs. bending-dominated lattices)
  - TPMS Gyroid, Schwarz Diamond, and Schwarz Primitive implicit equations
  - Gibson-Ashby scaling laws for effective modulus and plastic collapse strength
  - Signed Distance Fields (SDFs), Marching Cubes voxel resolution, and 3MF Beam Lattice
sources:
  - "Bendsøe & Sigmund, Topology Optimization: Theory, Methods, and Applications, 2nd ed. (Springer, 2003)"
  - "Gibson & Ashby, Cellular Solids: Structure and Properties, 2nd ed. (Cambridge University Press, 1997)"
  - "Ashby, The Properties of Foams and Lattices, Phil. Trans. R. Soc. A 364 (2006)"
  - "ISO/ASTM 52910 (Design for Additive Manufacturing) and ISO/ASTM 52911-1:2019 (L-PBF of Metals)"
  - "3MF Consortium, 3MF Core and Beam Lattice Extensions; ASME Y14.5-2018; ASME Y14.41"
status: unread
board-subject: MD
tags:
  - computer-aided-drafting
  - topology-optimization
  - generative-design
  - lattice-modeling
  - additive-manufacturing
  - reading-pack
semester: 2nd Year - 1st Semester
needs:
  - "[[Specialized CAD & GD&T]]"
---

# Generative Design, Topology Optimization, and Lattice Modeling (optional)

> [!abstract] Overview
> - **Section 1** formulates structural topology optimization via minimum-compliance SIMP penalization, sensitivity analysis, checkerboard instability, and minimum-length-scale filtering (Worked Example 1).
> - **Section 2** contrasts SIMP against Level-Set boundary evolution and BESO, addresses stress-singularity mitigation with $p$-norm aggregation, and frames multi-objective Generative Design Pareto selection (Worked Example 2).
> - **Section 3** embeds Design for Additive Manufacturing (DfAM) constraints into optimization: LPBF overhang angles, sacrificial support volume, internal powder drainage, and milling/casting draw directions (Worked Example 3).
> - **Section 4** develops architected cellular solids, applying Maxwell's stability criterion to separate stretch-dominated trusses from bending-dominated foams, alongside Triply Periodic Minimal Surfaces (TPMS) such as the Gyroid (Worked Example 4).
> - **Section 5** derives Gibson-Ashby scaling laws linking relative density $\bar{\rho}$ to effective modulus $E^*$ and plastic collapse strength $\sigma_{\text{pl}}^*$, plus functionally graded lattice fields (Worked Example 5).
> - **Section 6** explains why traditional B-Rep NURBS kernels fail on dense lattices, introducing Signed Distance Fields (SDFs), Marching Cubes resolution, 3MF Beam Lattice exchange, and ASME Y14.5 inspection of organic geometry (Worked Example 6).
> - **Section 7** provides six folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Martin P. Bendsøe and Ole Sigmund, *Topology Optimization: Theory, Methods, and Applications* (2nd ed., Springer, 2003), cited as *(Bendsøe & Sigmund Ch. n)*; Lorna J. Gibson and Michael F. Ashby, *Cellular Solids: Structure and Properties* (2nd ed., Cambridge University Press, 1997), cited as *(Gibson & Ashby Ch. n)*; Michael F. Ashby, "The properties of foams and lattices" (*Phil. Trans. R. Soc. A* 364, 2006), cited as *(Ashby 2006)*; and governing standards cited directly by number (ISO/ASTM 52910, ISO/ASTM 52911-1:2019, 3MF Beam Lattice Extension, ASME Y14.5-2018, ASME Y14.41).

**How to read this pack.** Every numbered section pairs physical motivation and mathematical formulation with a Python-verified worked example: SIMP stiffness and sensitivity (Example 1), $p$-norm stress and Pareto filtering (Example 2), overhang support volume (Example 3), Maxwell stability and Gyroid evaluation (Example 4), Gibson-Ashby scaling (Example 5), and STL vs. 3MF lattice sizing (Example 6).

**Assumed background.** Parametric B-Rep solid kernels, NURBS surfaces, STL chordal tessellation, 3MF/AMF additive formats, ASME Y14.5-2018 Datum Reference Frames, Datum Targets, Profile of a Surface, and MBD/PMI digital-thread practices from [[Specialized CAD & GD&T]].

## 1. Structural topology optimization: SIMP, compliance minimization and filtering

A machined aerospace mounting bracket or cast suspension upright often starts on a CAD workstation as a solid block enveloping the bolt holes and load points. Under service loads, the outer skins and direct load paths carry high stress, while large interior pockets sit near zero strain energy and contribute dead weight. **Topology optimization** solves this material-distribution problem mathematically: given a bounding design space, fixed supports (boundary conditions), applied loads, and a target mass fraction, the Finite Element Analysis (FEA) solver removes material from low-strain-energy regions and concentrates it along the primary tension and compression load paths. *(Bendsøe & Sigmund Ch. 1)*

### 1.1 Minimum compliance and the SIMP material model

Solving a binary $0/1$ (void or solid) optimization across $100{,}000$ finite elements is an NP-hard discrete combinatorial problem with poor convergence. The **Solid Isotropic Material with Penalization (SIMP)** method relaxes each element's relative density $\rho_e$ to vary continuously on $[\rho_{\min}, 1]$, where $\rho_{\min} \approx 10^{-3}$ prevents a singular global stiffness matrix $\mathbf{K}$. To prevent the optimizer from settling on useless "gray" intermediate densities ($\rho_e \approx 0.5$) that cannot be manufactured, SIMP penalizes stiffness using a power law with exponent $p \ge 3$:

$$E_e(\rho_e) = E_{\min} + \rho_e^p\,(E_0 - E_{\min})$$

where $E_0$ is the Young's modulus of the solid material, $E_{\min} \ll E_0$ (often $10^{-6} E_0$) is a tiny numerical floor for void elements, and $p$ is the penalization factor. At $\rho_e = 0.50$ with $p = 3$, the element pays $50\%$ of the mass penalty but delivers only $0.50^3 = 12.5\%$ of the stiffness, steering the optimizer toward crisp $0$ or $1$ choices. To satisfy the Hashin-Shtrikman bounds for isotropic two-phase composites (with Poisson's ratio $\nu = 1/3$), $p$ must satisfy $p \ge 3$ in 2D and $p \ge 3$ in 3D. *(Bendsøe & Sigmund Ch. 1, pp. 1–24)*

> [!info] Structural Compliance ($c$)
> **Structural compliance** is the total strain energy work done by the applied external loads $\mathbf{F}$ acting through the nodal displacements $\mathbf{U}$ ($c = \mathbf{F}^T\mathbf{U}$). Minimizing compliance is mathematically identical to **maximizing global structural stiffness**.
>
> Formula: $c(\boldsymbol{\rho}) = \mathbf{F}^T \mathbf{U} = \mathbf{U}^T \mathbf{K} \mathbf{U} = \sum_{e=1}^{N} E_e(\rho_e)\,\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e$
>
> Units: $\text{N}\cdot\text{m}$ or $\text{J}$ (where $\mathbf{k}_0$ is the unit-modulus element stiffness matrix and $\mathbf{u}_e$ is the element displacement vector)
>
> *(Bendsøe & Sigmund Ch. 1)*

Because the global equilibrium equation $\mathbf{K}\mathbf{U} = \mathbf{F}$ holds for fixed loads, differentiating $c$ by the adjoint method yields a closed-form elemental **compliance sensitivity** without extra FEA solves:

$$\frac{\partial c}{\partial \rho_e} = -p\,\rho_e^{p-1}\left(1 - \frac{E_{\min}}{E_0}\right)\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e < 0$$

Adding density to element $e$ always reduces compliance (increases stiffness), and the Optimality Criteria (OC) update shifts material toward elements with the highest strain energy density per unit mass. *(Bendsøe & Sigmund Ch. 1)*

> [!tip] Quick fact
> - **Minimizing compliance = maximizing stiffness** under a fixed volume constraint $V(\boldsymbol{\rho}) = \sum \rho_e v_e \le V_{\max}$.
> - Standard SIMP uses **$p = 3$** (often ramped smoothly from $p = 1$ to $p = 3$ via continuation to avoid poor local minima).
> - Lowering $p$ below $3$ leaves large areas of unmanufacturable intermediate gray densities.
> *(Bendsøe & Sigmund Ch. 1)*

### 1.2 Checkerboard instability, mesh dependency and filtering

Raw SIMP optimization on bilinear 4-node quadrilateral (or 8-node hexahedral) elements produces alternating black-and-white **checkerboard patterns**. In standard low-order FEA, elements touching at a single corner node lock together artificially, displaying higher numerical stiffness than a real physical structure of equal mass. At the same time, refining the finite element mesh causes the optimizer to split thick struts into infinitely many microscopic ribs (**mesh dependency**), because finer holes are theoretically more efficient in continuum elasticity. *(Bendsøe & Sigmund Ch. 1, pp. 32–42)*

Both pathologies are eliminated by **density filtering** or **sensitivity filtering** over a physical filter radius $r_{\min}$ larger than the element size $h_e$:

$$\tilde{\rho}_e = \frac{\sum_{i \in N_e} w_{ei}\,v_i\,\rho_i}{\sum_{i \in N_e} w_{ei}\,v_i}, \qquad w_{ei} = \max\!\left(0,\ r_{\min} - \|\mathbf{x}_i - \mathbf{x}_e\|\right)$$

Filtering imposes a **minimum physical length scale** ($d_{\min} \approx 2 r_{\min}$), guaranteeing mesh-independent topologies that converge to the same structural layout even as the mesh is refined. *(Bendsøe & Sigmund Ch. 1)*

![[gendesign-01-simp-penalization-and-filtering.webp|480]]
*(a) SIMP normalized stiffness $E_e/E_0$ versus relative density $\rho_e$ for penalization exponents $p = 1$ to $4$ (Worked Example 1 point marked at $\rho_e = 0.50$, $p = 3$); (b) checkerboard numerical instability versus continuous density-filtered topology with radius $r_{\min} > h_e$. Based on Bendsøe & Sigmund Ch. 1.*

> [!example] Worked Example 1. SIMP Penalized Stiffness, Sensitivity and Mass Savings
> A 2D rectangular design domain ($200\ \text{mm} \times 100\ \text{mm}$, uniform thickness $t = 10\ \text{mm}$) of alloy steel ($E_0 = 200\ \text{GPa}$, $\rho_0 = 7850\ \text{kg/m}^3$) is discretized into square finite elements. At a candidate iteration, element $e$ has relative density $\rho_e = 0.50$, SIMP penalization $p = 3$, void floor $E_{\min} = 10^{-6}E_0$, and unit-modulus elemental strain energy $U_{e,0} = \frac{1}{2}\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e = 0.120\ \text{J}$ (so $\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e = 0.240\ \text{J}$).
> (a) Compute the SIMP penalized modulus $E_e$ and compare it to a linear ($p = 1$) interpolation.
> (b) Compute the elemental compliance sensitivity $\dfrac{\partial c}{\partial \rho_e}$.
> (c) If the optimizer converges to a target volume fraction $V_f = 0.35$, determine the optimized mass and the mass saved compared to the solid block.
>
> **Basis:** Standard SIMP interpolation $E_e = E_{\min} + \rho_e^p(E_0 - E_{\min})$ and adjoint compliance sensitivity; uniform thickness $t = 10\ \text{mm}$.
>
> **Step 1. SIMP penalized modulus vs. linear interpolation**
> $$E_e(0.50) = 10^{-6}(200\ \text{GPa}) + (0.50)^3(200\ \text{GPa} - 2 \times 10^{-4}\ \text{GPa}) = 25.00\ \text{GPa}$$
> $$\text{Linear } (p=1): \quad E_{\text{lin}}(0.50) = 10^{-6}(200\ \text{GPa}) + (0.50)(200\ \text{GPa}) = 100.00\ \text{GPa}$$
> With $p = 3$, the intermediate-density element yields only $12.5\%$ of full stiffness ($25.0\ \text{GPa}$ instead of $100.0\ \text{GPa}$), penalizing grayscale.
>
> **Step 2. Elemental compliance sensitivity**
> $$\frac{\partial c}{\partial \rho_e} = -p\,\rho_e^{p-1}\left(1 - \frac{E_{\min}}{E_0}\right)\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e$$
> $$\frac{\partial c}{\partial \rho_e} = -3\,(0.50)^2\,(1 - 10^{-6})(0.240\ \text{J}) = -0.180\ \text{J}$$
>
> **Step 3. Original solid mass and optimized mass at $V_f = 0.35$**
> $$V_{\text{domain}} = (0.200\ \text{m})(0.100\ \text{m})(0.010\ \text{m}) = 2.00 \times 10^{-4}\ \text{m}^3 = 200\ \text{cm}^3$$
> $$m_{\text{solid}} = \rho_0 V_{\text{domain}} = (7850\ \text{kg/m}^3)(2.00 \times 10^{-4}\ \text{m}^3) = 1.570\ \text{kg}$$
> $$m_{\text{opt}} = V_f\,m_{\text{solid}} = (0.35)(1.570\ \text{kg}) = 0.5495\ \text{kg}$$
> $$\Delta m_{\text{saved}} = 1.570\ \text{kg} - 0.5495\ \text{kg} = 1.0205\ \text{kg}\ (65.0\%\ \text{reduction})$$
>
> > [!success] Answer
> > (a) $E_e = \mathbf{25.00\ \text{GPa}}$ ($12.5\%$ of $E_0$, four times lower than linear $100.00\ \text{GPa}$).
> > (b) Compliance sensitivity $\dfrac{\partial c}{\partial \rho_e} = \mathbf{-0.180\ \text{J}}$.
> > (c) Optimized mass $m_{\text{opt}} = \mathbf{0.550\ \text{kg}}$, saving **$\mathbf{1.021\ \text{kg}}$** ($65\%$).

## 2. Level-set methods, stress constraints and generative design

Density-based SIMP produces an element-by-element grayscale field that must be thresholded (typically at $\rho_e = 0.50$) and smoothed before CAD export. By contrast, boundary-tracking methods evolve a crisp surface directly inside the FEA domain, while modern **Generative Design** platforms wrap topology optimization inside a broader multi-objective, multi-process exploration loop.

### 2.1 Level-Set, SIMP and BESO compared

In the **Level-Set Method (LSM)**, the structural boundary $\partial \Omega$ is represented implicitly as the zero-level contour of a higher-dimensional scalar function $\Phi(\mathbf{x})$:

$$\Phi(\mathbf{x}) > 0 \quad (\text{solid } \Omega), \qquad \Phi(\mathbf{x}) = 0 \quad (\text{boundary } \partial \Omega), \qquad \Phi(\mathbf{x}) < 0 \quad (\text{void})$$

During optimization, the boundary marches inward or outward under a normal velocity field $V_n$ governed by the Hamilton-Jacobi partial differential equation:

$$\frac{\partial \Phi}{\partial t} + V_n\,|\nabla \Phi| = 0$$

*(Bendsøe & Sigmund Ch. 4)*

| Method | Design Representation | Boundary Crispness | Topological Hole Nucleation | Primary Strength & Limitation |
|---|---|---|---|---|
| **SIMP** | Continuous element densities $\rho_e \in [\rho_{\min}, 1]$ | Blurry (requires thresholding and smoothing) | Easy (any element can drop to void) | Mature, fast, handles multi-physics; needs $r_{\min}$ filter |
| **Level-Set (LSM)** | Implicit signed function $\Phi(\mathbf{x}) = 0$ | Crisp, smooth boundary directly | Harder (requires topological derivatives or initial holes) | Clean shape derivatives for stress/contact; sensitive to initial guess |
| **BESO** | Discrete binary $\rho_e \in \{\rho_{\min}, 1\}$ | Crisp voxelated boundary | Easy (adds/removes discrete elements) | Simple sensitivity-based heuristic; can oscillate near optimum |

*(Bendsøe & Sigmund Ch. 1, 4)*

### 2.2 Stress-constrained topology optimization and the singularity phenomenon

Maximizing stiffness (minimum compliance) does **not** guarantee safe local stresses: a stiff bracket can still harbor a sharp re-entrant corner that fails in fatigue. Adding elemental stress constraints ($\sigma_{\text{vM},e} \le \sigma_{\text{allow}}$) directly to SIMP introduces two severe numerical hurdles:

1. **The Singularity Phenomenon:** As an element's density approaches zero ($\rho_e \to 0$), its displacement strains remain finite, causing the unrelaxed stress estimate to approach a nonzero value while the feasible region collapses into degenerate lower-dimensional spikes. Gradient optimizers get trapped and cannot remove zero-density elements without **$\varepsilon$-relaxation** or **qp-relaxation** ($\sigma_e \propto \rho_e^{q-p}$).
2. **Million-Constraint Explosion:** Checking stress on every element creates hundreds of thousands of constraints. Optimizers aggregate local von Mises stresses $\sigma_e$ into a single smooth, differentiable global **$p$-norm stress measure** (or Kreisselmeier-Steinhauser function):

$$\sigma_{PN} = \left(\sum_{e=1}^{N_e} \sigma_e^{\,p}\right)^{1/p}$$

As $p \to \infty$, $\sigma_{PN} \to \max_e \sigma_e$; in practice, $p = 6$ to $12$ balances smooth gradients against approximation tightness (requiring an adaptive scaling factor against $\sigma_{\max}$). *(Bendsøe & Sigmund Ch. 2)*

### 2.3 Generative Design vs. Topology Optimization

In engineering practice, **Topology Optimization** typically produces **one** optimized geometry for a single load-case set and manufacturing process. **Generative Design** automates an entire cloud-scale **design-space exploration**: the engineer defines preserved regions (bolt bosses, bearing bores), obstacle zones (tool clearance, wrench access), multiple materials, and multiple manufacturing constraints (3-axis CNC, 5-axis CNC, casting, LPBF additive). The software runs dozens of topology-level and shape-level solves in parallel and presents a **Pareto frontier** of non-dominated candidates trading mass against compliance and peak stress.

> [!tip] Quick fact
> - **Topology optimization** = one FEA-driven optimal layout for a fixed setup. **Generative design** = multi-objective, multi-process exploration generating a **Pareto frontier** of manufacturable concepts.
> - A **Pareto-optimal** candidate cannot improve one objective (e.g., lower mass) without worsening another (e.g., higher compliance or cost).
> - Never skip a full solid-mesh **FEA verification** on the smoothed CAD export: raw SIMP and $p$-norm runs approximate boundary stresses.

![[gendesign-02-level-set-and-pareto-tradeoff.webp|480]]
*(a) Level-set implicit boundary $\Phi(\mathbf{x}) = 0$ separating solid ($\Phi > 0$) from void ($\Phi < 0$); (b) Generative Design Pareto trade-off between part mass $m$ and compliance $c$ across manufacturing processes (Worked Example 2). Based on Bendsøe & Sigmund Ch. 2, 4.*

> [!example] Worked Example 2. $p$-Norm Stress Aggregation and Pareto Candidate Selection
> A generative design study of an aerospace bellcrank compares three candidate designs under a static load:
> - **Candidate A (CNC 3-Axis, 7075-T6 Al, $\sigma_y = 500\ \text{MPa}$):** $m = 0.62\ \text{kg}$, $\sigma_{\max} = 210\ \text{MPa}$, compliance $c = 4.8\ \text{N}\cdot\text{m}$.
> - **Candidate B (LPBF Ti-6Al-4V, $\sigma_y = 880\ \text{MPa}$):** $m = 0.34\ \text{kg}$, $\sigma_{\max} = 340\ \text{MPa}$, compliance $c = 5.4\ \text{N}\cdot\text{m}$.
> - **Candidate C (LPBF Ti-6Al-4V, $\sigma_y = 880\ \text{MPa}$):** $m = 0.41\ \text{kg}$, $\sigma_{\max} = 265\ \text{MPa}$, compliance $c = 4.9\ \text{N}\cdot\text{m}$.
>
> (a) For Candidate B, a 4-element hotspot has von Mises stresses $\sigma_e = [340,\ 290,\ 240,\ 180]\ \text{MPa}$. Compute the global $p$-norm stress $\sigma_{PN}$ for $p = 6$ and $p = 12$, and find the percentage overshoot relative to $\sigma_{\max} = 340\ \text{MPa}$.
> (b) If the aerospace specification requires a minimum yield factor of safety $n_{\text{req}} \ge 2.8$, identify which candidates are feasible and which dominates on mass.
>
> **Basis:** Global $p$-norm aggregation $\sigma_{PN} = \left(\sum \sigma_e^p\right)^{1/p}$; static yield safety factor $n = \sigma_y / \sigma_{\max}$.
>
> **Step 1. Global $p$-norm stress at $p = 6$ and $p = 12$**
> $$\sigma_{PN}(p=6) = \left(340^6 + 290^6 + 240^6 + 180^6\right)^{1/6} = \left(2.369 \times 10^{15}\right)^{1/6} = 365.00\ \text{MPa}$$
> $$\text{Overshoot at } p=6 = \frac{365.00 - 340}{340} \times 100\% = +7.35\%$$
> $$\sigma_{PN}(p=12) = \left(340^{12} + 290^{12} + 240^{12} + 180^{12}\right)^{1/12} = 344.33\ \text{MPa}$$
> $$\text{Overshoot at } p=12 = \frac{344.33 - 340}{340} \times 100\% = +1.27\%$$
>
> **Step 2. Yield factor of safety check ($n_{\text{req}} \ge 2.8$)**
> $$n_A = \frac{500}{210} = 2.38 < 2.8\ (\text{Fail}), \qquad n_B = \frac{880}{340} = 2.59 < 2.8\ (\text{Fail}), \qquad n_C = \frac{880}{265} = 3.32 \ge 2.8\ (\text{Pass})$$
>
> > [!success] Answer
> > (a) $\sigma_{PN}(6) = \mathbf{365.0\ \text{MPa}}$ ($+7.35\%$ above $\sigma_{\max}$); $\sigma_{PN}(12) = \mathbf{344.3\ \text{MPa}}$ ($+1.27\%$ above $\sigma_{\max}$).
> > (b) Only **Candidate C** ($m = 0.41\ \text{kg}$, $n = 3.32$) satisfies $n_{\text{req}} \ge 2.8$ and is selected.

## 3. Design for Additive Manufacturing (DfAM) constraints in optimization

An unconstrained topology optimization solver treats the design space as weightless magic clay: it often produces unsupported horizontal roofs and sealed internal cavities. When sent to a **Laser Powder Bed Fusion (LPBF / DMLS)** machine, horizontal overhangs curl upward from residual thermal stress and collide with the recoater blade, while sealed cavities trap unmelted metal powder inside the part. Embedding **Design for Additive Manufacturing (DfAM)** constraints directly inside the optimization loop prevents these failures before the first layer is sliced. *(ISO/ASTM 52910; ISO/ASTM 52911-1:2019)*

### 3.1 Overhang angle, build orientation and support structures

In metal LPBF, each $20\text{–}60\ \mu\text{m}$ layer of powder is melted by a laser onto the solid layer beneath it. When a downward-facing surface tilts too far from vertical, the melt pool sits over loose, thermally insulating powder instead of solid metal, causing **dross formation** (rough sagged undersides) and **thermal warping**. As a standard starting guideline in ISO/ASTM 52911-1:2019, surfaces inclined at an angle $\theta < \theta_{\text{crit}} \approx 45^{\circ}$ from the horizontal build plate require **sacrificial support structures** to conduct heat downward and anchor the part against curling. *(ISO/ASTM 52911-1:2019)*

To eliminate supports:
- **Overhang constraint:** Restrict strut growth directions so every downward-facing surface satisfies $\theta \ge 45^{\circ}$ (self-supporting arches and teardrop cross-sections instead of circular horizontal bores).
- **Build orientation:** Rotate the part relative to the build plate $(z)$ to maximize self-supporting faces and place unavoidable supports on accessible exterior faces rather than internal passages.

### 3.2 Powder drainage, minimum feature size and subtractive constraints

Three additional manufacturing rules govern both additive and hybrid/conventional generative runs:

| Manufacturing Constraint | Physical Mechanism | CAD / Optimizer Implementation |
|---|---|---|
| **Minimum member size ($d_{\min}$)** | Laser spot / melt-pool width ($\sim 0.4\text{–}0.8\ \text{mm}$ in LPBF) or minimum end-mill diameter | Set filter radius $r_{\min} \ge d_{\min}/2$ |
| **Powder escape / drainage holes** | Unfused LPBF/SLS powder stays trapped inside closed shells, adding mass and contaminating fluids | Enforce connectivity to exterior void or place $\ge 3\text{–}5\ \text{mm}$ drain ports |
| **Draw / extrusion direction** | 3-axis CNC milling and 2-piece casting molds cannot form internal undercuts | Constrain density monotonicity along tool-access or mold-pull vectors |
| **Symmetry & machining stock** | Reduces vibration/balance error on rotors; leaves clean faces for post-build CNC finishing | Apply planar/cyclic symmetry and add $0.5\text{–}1.5\ \text{mm}$ stock on datum pads |

*(ISO/ASTM 52910; ISO/ASTM 52911-1:2019)*

> [!tip] Quick fact
> - **$\theta_{\text{crit}} \approx 45^{\circ}$ from the horizontal build plate** is the standard starting overhang limit for metal LPBF (surfaces shallower than $45^{\circ}$ need sacrificial supports).
> - Sacrificial metal supports waste alloy powder and extend build time, and removing them by bandsaw or grinding degrades underside surface finish.
> - **Circular horizontal holes $> 6\text{–}8\ \text{mm}$** in LPBF distort at the crown unless reshaped into a **teardrop** or diamond profile with $\ge 45^{\circ}$ upper walls.

![[gendesign-03-dfam-overhang-and-draw-constraints.webp|480]]
*(a) Inclined LPBF strut at $\theta = 35.5^{\circ} < 45^{\circ}$ requiring a $25\%$ infill sacrificial support prism down to the build plate (Worked Example 3); (b) powder-escape drainage hole for hollow/lattice cores and draw-direction constraint preventing undercuts. Based on ISO/ASTM 52911-1:2019.*

> [!example] Worked Example 3. LPBF Overhang Angle Check and Sacrificial Support Mass
> A topology-optimized Ti-6Al-4V ($\rho_s = 4430\ \text{kg/m}^3$) cantilever bracket has a lower strut spanning horizontal run $\Delta x = 42.0\ \text{mm}$ and vertical rise $\Delta z = 30.0\ \text{mm}$ above the build plate. The LPBF machine requires $\theta \ge \theta_{\text{crit}} = 45^{\circ}$ from horizontal for self-supporting overhangs.
> (a) Compute the strut's overhang angle $\theta$ and determine if supports are required.
> (b) If the build orientation is tilted by $\Delta\alpha = +12^{\circ}$ (steepening the strut toward vertical), check whether the strut becomes self-supporting.
> (c) In the original unrotated orientation, a support envelope of width $w = 8.0\ \text{mm}$ spans the $\Delta x = 42.0\ \text{mm}$ run down to the build plate, rising linearly in height from $h_0 = 15.0\ \text{mm}$ to $h_1 = 45.0\ \text{mm}$ with a $25\%$ support infill fraction. Compute the sacrificial support volume $V_{\text{sup}}$ and wasted Ti-6Al-4V mass $m_{\text{sup}}$.
>
> **Basis:** Overhang angle $\theta = \arctan(\Delta z / \Delta x)$ measured from horizontal build plate; trapezoidal support envelope volume $V_{\text{env}} = w\,\Delta x\,\frac{h_0 + h_1}{2}$.
>
> **Step 1. Overhang angle before and after $+12^{\circ}$ rotation**
> $$\theta = \arctan\!\left(\frac{30.0\ \text{mm}}{42.0\ \text{mm}}\right) = 35.54^{\circ} < 45^{\circ} \implies \text{Sacrificial supports required}$$
> $$\theta_{\text{new}} = 35.54^{\circ} + 12.0^{\circ} = 47.54^{\circ} \ge 45^{\circ} \implies \text{Self-supporting (no supports needed)}$$
>
> **Step 2. Sacrificial support volume and wasted alloy mass (unrotated)**
> $$h_{\text{avg}} = \frac{15.0\ \text{mm} + 45.0\ \text{mm}}{2} = 30.0\ \text{mm}$$
> $$V_{\text{env}} = (8.0\ \text{mm})(42.0\ \text{mm})(30.0\ \text{mm}) = 10{,}080\ \text{mm}^3$$
> $$V_{\text{sup}} = 0.25\,V_{\text{env}} = 0.25(10{,}080\ \text{mm}^3) = 2{,}520\ \text{mm}^3 = 2.52\ \text{cm}^3$$
> $$m_{\text{sup}} = \rho_s V_{\text{sup}} = (4430\ \text{kg/m}^3)(2.52 \times 10^{-6}\ \text{m}^3) = 0.01116\ \text{kg} = 11.16\ \text{g}$$
>
> > [!success] Answer
> > (a) $\theta = \mathbf{35.54^{\circ}} < 45^{\circ}$, so sacrificial supports are required.
> > (b) Tilting $+12^{\circ}$ gives $\theta_{\text{new}} = \mathbf{47.54^{\circ}} \ge 45^{\circ}$, eliminating supports.
> > (c) Unrotated support volume $V_{\text{sup}} = \mathbf{2.52\ \text{cm}^3}$, wasting **$\mathbf{11.16\ \text{g}}$** of Ti-6Al-4V per bracket.

## 4. Lattice modeling: strut-based trusses vs. Triply Periodic Minimal Surfaces (TPMS)

When an engineer hollows out a thick aerospace panel or orthopedic hip stem and fills the interior with repeating micro-architected cells, the part behaves not as a bulk solid, but as a **cellular solid** (architected metamaterial). Lattice modeling splits into two distinct geometric families: **strut-based (graph) lattices** built from beams and nodes, and **surface-based Triply Periodic Minimal Surfaces (TPMS)** defined by smooth implicit wave equations. *(Gibson & Ashby Ch. 1; Ashby 2006)*

### 4.1 Strut-based lattices and Maxwell's stability criterion

A pin-jointed truss unit cell with $b$ struts and $j$ frictionless joints is rigid or collapsible according to **Maxwell's stability criterion**:

$$M = b - 2j + 3 \quad (\text{2D}), \qquad M = b - 3j + 6 \quad (\text{3D})$$

- **$M < 0$ (Bending-dominated):** Under pin joints, the frame is a collapsible mechanism. When the joints are rigidly fused (as in 3D printing), the struts resist load primarily by **bending** (e.g., Simple Cube, Body-Centered Cubic [BCC], Kelvin cell). Bending-dominated lattices exhibit lower stiffness-to-weight but deform through a long, flat stress plateau, making them ideal for **impact energy absorption** and compliant cushioning.
- **$M \ge 0$ (Stretch-dominated):** The frame is kinematically determinate or over-constrained; even with pin joints it cannot fold. Struts carry load primarily by **axial tension and compression** (e.g., Tetrahedron, Octet-truss), yielding substantially higher structural stiffness and strength per unit mass. *(Ashby 2006)*

### 4.2 Triply Periodic Minimal Surfaces (TPMS)

Strut-based lattices suffer from sharp geometric fillets and stress concentrations where multiple struts meet at a node. **Triply Periodic Minimal Surfaces (TPMS)** solve this by forming smooth, continuous, self-supporting sheets with **zero mean curvature** ($H = \frac{\kappa_1 + \kappa_2}{2} = 0$, saddle-shaped everywhere) that repeat periodically along $x, y, z$. Because they divide space into two intertwined, non-intersecting fluid channels with enormous surface-area-to-volume ratios, TPMS lattices are the gold standard for **compact additive heat exchangers** and bone-ingrowth implants.

For a cubic unit cell of length $L$ and dimensionless level-set threshold $t$ controlling wall thickness (or solid volume fraction), the three canonical TPMS nodal approximations are:

- **Gyroid:** $\sin\!\left(\dfrac{2\pi x}{L}\right)\cos\!\left(\dfrac{2\pi y}{L}\right) + \sin\!\left(\dfrac{2\pi y}{L}\right)\cos\!\left(\dfrac{2\pi z}{L}\right) + \sin\!\left(\dfrac{2\pi z}{L}\right)\cos\!\left(\dfrac{2\pi x}{L}\right) = t$
- **Schwarz Diamond (D):** $\cos\!\left(\dfrac{2\pi x}{L}\right)\cos\!\left(\dfrac{2\pi y}{L}\right)\cos\!\left(\dfrac{2\pi z}{L}\right) - \sin\!\left(\dfrac{2\pi x}{L}\right)\sin\!\left(\dfrac{2\pi y}{L}\right)\sin\!\left(\dfrac{2\pi z}{L}\right) = t$
- **Schwarz Primitive (P):** $\cos\!\left(\dfrac{2\pi x}{L}\right) + \cos\!\left(\dfrac{2\pi y}{L}\right) + \cos\!\left(\dfrac{2\pi z}{L}\right) = t$

A **sheet-based (walled) TPMS** places solid material wherever $|f(x,y,z)| \le t$, whereas a **skeletal (network) TPMS** fills $f(x,y,z) \le t$.

> [!tip] Quick fact
> - **Stretch-dominated ($M \ge 0$, e.g., Octet-truss)** = high stiffness and yield strength per unit mass; **Bending-dominated ($M < 0$, e.g., BCC)** = high energy absorption with a long compressive plateau.
> - **Gyroid TPMS** has no straight lines or sharp nodal corners, eliminating strut-junction stress concentrations and printing self-supported across wide cell sizes.

![[gendesign-04-strut-vs-tpms-lattices.webp|480]]
*(a) Bending-dominated ($M < 0$) versus stretch-dominated ($M \ge 0$) strut unit cells; (b) 2D cross-section of a sheet-based Gyroid TPMS ($L = 10.0\ \text{mm}$, $z = 2.5\ \text{mm}$, $|f| \le 0.30$) with Worked Example 4 point $P$ outside the solid wall. Based on Ashby 2006.*

> [!example] Worked Example 4. Maxwell Stability Classification and Gyroid TPMS Evaluation
> (a) Evaluate Maxwell's 3D stability number $M = b - 3j + 6$ for a single pin-jointed unit cell of: (i) a regular tetrahedron ($b = 6$ struts, $j = 4$ joints) and (ii) a simple cube ($b = 12$ struts, $j = 8$ joints). Classify each topology.
> (b) A Gyroid TPMS heat-exchanger core with unit cell size $L = 10.0\ \text{mm}$ uses the sheet-wall rule $|f(x,y,z)| \le t$ with $t = 0.30$. Evaluate $f(x,y,z)$ at point $P(2.5\ \text{mm},\ 0.0\ \text{mm},\ 2.5\ \text{mm})$ and state whether $P$ lies in the solid wall or open fluid channel.
>
> **Basis:** 3D Maxwell criterion $M = b - 3j + 6$; Gyroid nodal level-set equation with angles in radians.
>
> **Step 1. Maxwell stability number for tetrahedron and cube**
> $$\text{Tetrahedron: } M_{\text{tet}} = 6 - 3(4) + 6 = 0 \implies \text{Stretch-dominated (statically determinate)}$$
> $$\text{Simple cube: } M_{\text{cube}} = 12 - 3(8) + 6 = -6 < 0 \implies \text{Bending-dominated (mechanism if pin-jointed)}$$
>
> **Step 2. Gyroid function evaluation at $P(2.5,\ 0.0,\ 2.5)\ \text{mm}$**
> Convert coordinates to phase angles $\alpha = 2\pi x/L = \pi/2$, $\beta = 2\pi y/L = 0$, $\gamma = 2\pi z/L = \pi/2$:
> $$f(P) = \sin\!\left(\frac{\pi}{2}\right)\cos(0) + \sin(0)\cos\!\left(\frac{\pi}{2}\right) + \sin\!\left(\frac{\pi}{2}\right)\cos\!\left(\frac{\pi}{2}\right)$$
> $$f(P) = (1)(1) + (0)(0) + (1)(0) = 1.000$$
> Since $|f(P)| = 1.000 > t = 0.30$, point $P$ lies outside the solid wall.
>
> > [!success] Answer
> > (a) Tetrahedron: $M = \mathbf{0}$ (**stretch-dominated**); Cube: $M = \mathbf{-6}$ (**bending-dominated**).
> > (b) $f(P) = \mathbf{1.000} > 0.30$, so point $P$ is inside the **open fluid channel (void)**.

## 5. Effective mechanical properties and Gibson-Ashby scaling laws

Running a full-resolution FEA mesh on a bracket containing $50{,}000$ lattice struts would require tens of millions of tetrahedral elements and hours of memory. Instead, CAD and CAE engineers treat a uniform lattice region as an **effective continuum material** whose homogenized stiffness $E^*$ and collapse strength $\sigma_{\text{pl}}^*$ scale with **relative density** $\bar{\rho}$ via the **Gibson-Ashby scaling laws**. *(Gibson & Ashby Ch. 5; Ashby 2006)*

### 5.1 Relative density and bending vs. stretch scaling

> [!info] Relative Density ($\bar{\rho}$)
> **Relative density** is the ratio of the cellular lattice's bulk density ($\rho^*$) to the density of the solid parent material ($\rho_s$), equal to the solid volume fraction ($1 - \text{porosity}$).
>
> Formula: $\bar{\rho} = \dfrac{\rho^*}{\rho_s} = \dfrac{V_{\text{solid}}}{V_{\text{total}}}$
>
> Units: dimensionless (typically $0.05$ to $0.40$ for structural lattices)
>
> *(Gibson & Ashby Ch. 5)*

Because strut cross-sectional stiffness in bending scales with second moment of area $I \propto t^4$ while axial stretching scales with area $A \propto t^2$, bending-dominated and stretch-dominated lattices follow fundamentally different power laws:

$$\text{Bending-dominated: } \quad \frac{E^*}{E_s} = C_1 \left(\frac{\rho^*}{\rho_s}\right)^2, \qquad \frac{\sigma_{\text{pl}}^*}{\sigma_{ys}} = C_2 \left(\frac{\rho^*}{\rho_s}\right)^{3/2}$$

$$\text{Stretch-dominated: } \quad \frac{E^*}{E_s} = C_1' \left(\frac{\rho^*}{\rho_s}\right)^1, \qquad \frac{\sigma_{\text{pl}}^*}{\sigma_{ys}} = C_2' \left(\frac{\rho^*}{\rho_s}\right)^1$$

where $E_s$ and $\sigma_{ys}$ are the Young's modulus and yield strength of the solid parent alloy. Typical empirical constants for open-cell bending-dominated foams are $C_1 \approx 1.0$ and $C_2 \approx 0.30$, whereas ideal isotropic stretch-dominated micro-trusses (such as the Octet-truss) exhibit $C_1' \approx 0.30\text{–}0.33$ and $C_2' \approx 0.30$. At low relative density ($\bar{\rho} = 0.10$), $\bar{\rho}^1 = 0.10$ is ten times larger than $\bar{\rho}^2 = 0.01$, explaining why stretch-dominated trusses dominate stiffness-critical designs. *(Ashby 2006)*

### 5.2 Field-driven and functionally graded lattices

Modern implicit CAD platforms allow **field-driven design**: instead of assigning one uniform strut diameter across an entire part, the software maps an FEA principal-stress field, displacement field, or thermal-flux field directly onto lattice wall thickness $t(x,y,z)$ or TPMS threshold. High-stress attachment zones grade smoothly up to $\bar{\rho} \to 0.60\text{–}1.0$, while low-stress core zones drop to $\bar{\rho} \approx 0.15$ without creating abrupt stiffness steps that cause delamination.

> [!tip] Quick fact
> - **Bending-dominated scaling:** $E^* \propto \bar{\rho}^2$ (quadratic loss of stiffness) and $\sigma_{\text{pl}}^* \propto \bar{\rho}^{3/2}$.
> - **Stretch-dominated scaling:** $E^* \propto \bar{\rho}^1$ (linear scaling) and $\sigma_{\text{pl}}^* \propto \bar{\rho}^1$.
> - Elastic strut **buckling** in ultra-slender bending foams scales as $\sigma_{\text{el}}^* / E_s \propto \bar{\rho}^2$ and governs collapse before yielding when $\bar{\rho}$ is very small.

![[gendesign-05-gibson-ashby-scaling.webp|480]]
*Log-log Gibson-Ashby scaling plot of normalized modulus $E^*/E_s$ against relative density $\bar{\rho}$ comparing slope-1 stretch-dominated and slope-2 bending-dominated behavior (Worked Example 5 marked at $\bar{\rho} = 0.20$). Based on Ashby 2006.*

> [!example] Worked Example 5. Gibson-Ashby Modulus and Collapse Strength Comparison
> Two Ti-6Al-4V lattice blocks ($E_s = 114\ \text{GPa}$, $\sigma_{ys} = 880\ \text{MPa}$) are designed at identical relative density $\bar{\rho} = 0.20$:
> - **Design 1 (Bending-dominated BCC):** $C_1 = 1.0$, $n = 2$; $C_2 = 0.30$, $m = 3/2$.
> - **Design 2 (Stretch-dominated Octet-truss):** $C_1' = 0.30$, $n = 1$; $C_2' = 0.30$, $m = 1$.
>
> Calculate the effective Young's modulus $E^*$ and plastic collapse strength $\sigma_{\text{pl}}^*$ for both designs, and compute the stretch-to-bending performance ratios.
>
> **Basis:** Gibson-Ashby scaling laws for open-cell bending and ideal stretch-dominated lattices at $\bar{\rho} = 0.20$.
>
> **Step 1. Bending-dominated BCC lattice ($\bar{\rho} = 0.20$)**
> $$E_{\text{bend}}^* = C_1\,\bar{\rho}^2\,E_s = (1.0)(0.20)^2(114\ \text{GPa}) = 4.560\ \text{GPa}$$
> $$\sigma_{\text{pl, bend}}^* = C_2\,\bar{\rho}^{3/2}\,\sigma_{ys} = (0.30)(0.20)^{1.5}(880\ \text{MPa}) = (0.30)(0.08944)(880\ \text{MPa}) = 23.61\ \text{MPa}$$
>
> **Step 2. Stretch-dominated Octet-truss lattice ($\bar{\rho} = 0.20$)**
> $$E_{\text{stretch}}^* = C_1'\,\bar{\rho}^1\,E_s = (0.30)(0.20)(114\ \text{GPa}) = 6.840\ \text{GPa}$$
> $$\sigma_{\text{pl, stretch}}^* = C_2'\,\bar{\rho}^1\,\sigma_{ys} = (0.30)(0.20)(880\ \text{MPa}) = 52.80\ \text{MPa}$$
>
> **Step 3. Stretch-to-bending ratios at $\bar{\rho} = 0.20$**
> $$\frac{E_{\text{stretch}}^*}{E_{\text{bend}}^*} = \frac{6.840}{4.560} = 1.50\times, \qquad \frac{\sigma_{\text{pl, stretch}}^*}{\sigma_{\text{pl, bend}}^*} = \frac{52.80}{23.61} = 2.24\times$$
>
> > [!success] Answer
> > Bending BCC: $E^* = \mathbf{4.56\ \text{GPa}}$, $\sigma_{\text{pl}}^* = \mathbf{23.6\ \text{MPa}}$.
> > Stretch Octet: $E^* = \mathbf{6.84\ \text{GPa}}$, $\sigma_{\text{pl}}^* = \mathbf{52.8\ \text{MPa}}$ (**$1.50\times$ stiffer** and **$2.24\times$ stronger** at equal mass).

## 6. Implicit geometry kernels, post-processing and neutral data exchange

In [[Specialized CAD & GD&T]], we saw that conventional CAD kernels (Parasolid, ACIS) store solids as **Boundary Representations (B-Rep)** made of trimmed NURBS faces stitched by topological edges and vertices. Attempting to Boolean-union $10{,}000$ cylindrical lattice struts inside a B-Rep kernel generates hundreds of thousands of trimmed surface-surface intersections. This exhausts memory and crashes the kernel. Lattice and generative CAD workflows solve this by switching from explicit boundary surfaces to **implicit mathematical fields**.

### 6.1 Signed Distance Fields (SDFs) and SubD/quad-mesh surfacing

An **Implicit Model** defines a solid using a continuous scalar **Signed Distance Field (SDF)** $F(x,y,z)$:

$$F(x,y,z) < 0 \quad (\text{inside solid}), \qquad F(x,y,z) = 0 \quad (\text{surface}), \qquad F(x,y,z) > 0 \quad (\text{outside void})$$

Boolean union and subtraction reduce to simple $O(1)$ pointwise arithmetic (`min(F1, F2)`, `max(F1, -F2)`, or smooth-min blending) that never fails on complex intersections.

When downstream CNC machining or FEA requires a native B-Rep `STEP AP242` solid from an organic topology-optimized result:
- **SubD / Quad-Mesh Surfacing** wraps a smooth, curvature-continuous ($G^2$) quad-control cage over the raw faceted mesh and converts each quad patch into an exact NURBS face for B-Rep export.
- **Marching Cubes / Dual Contouring** extracts a watertight triangle mesh from an implicit SDF at voxel spacing $\Delta x$. To resolve a strut of minimum diameter $d_{\min}$ without pinching or stair-stepping, voxel size should satisfy at least $d_{\min} / \Delta x \ge 4\text{ to }8$.

### 6.2 3MF Beam Lattice extension and GD&T inspection

Exporting a dense lattice as a binary `STL` mesh inflates file size into hundreds of megabytes and strips all unit metadata (a trap noted in [[Specialized CAD & GD&T]], Section 6.1). The **3MF Beam Lattice Extension** solves this by storing only unique node coordinates `(x, y, z)` and beam records `(node1, node2, r1, r2)` inside a compressed XML/3MF archive with embedded millimeter/inch units, shrinking files by two orders of magnitude while enabling direct analytic slicing.

Once printed, organic generative parts still require rigorous inspection under **ASME Y14.5-2018** and **ASME Y14.41 (MBD)**:
- **Datum Targets** (point, line, or area targets) locate rough as-printed organic surfaces reliably in a 3-2-1 Datum Reference Frame before post-build CNC machining of bearing bores and mounting pads.
- **Profile of a Surface** controls the organic freeform walls against the nominal CAD/MBD model, verified with structured-light **3D laser scanning** (exterior surfaces) or **industrial Computed Tomography (CT)** (internal lattice struts and trapped-powder checks).

> [!tip] Quick fact
> - **B-Rep NURBS** fails at $10^3\text{–}10^4+$ lattice Booleans; **Implicit SDFs** evaluate Boolean blends in $O(1)$ arithmetic with zero geometric failure.
> - **3MF Beam Lattice** stores node coordinates and beam radii directly with embedded units. This avoids multi-million-triangle `STL` bloat.
> - Use **ASME Y14.5 Datum Targets** and **Profile of a Surface** on MBD (`STEP AP242`) models to inspect organic additive parts.

![[gendesign-06-implicit-sdf-and-3mf-pipeline.webp|480]]
*Comparison of legacy B-Rep/STL tessellation against the modern Implicit SDF + 3MF Beam Lattice + ASME Y14.5 MBD/CT inspection pipeline (Worked Example 6). Based on 3MF Beam Lattice Extension and ASME Y14.41.*

> [!example] Worked Example 6. STL Mesh Size vs. 3MF Beam Lattice and Voxel Resolution
> A $100\ \text{mm} \times 100\ \text{mm} \times 50\ \text{mm}$ manifold core contains $N_s = 12{,}000$ cylindrical struts of diameter $d = 0.80\ \text{mm}$ joining $N_n = 4{,}000$ shared nodes.
> (a) Each strut is tessellated into $n_c = 24$ circumferential facets ($2 n_c$ side triangles plus $2(n_c - 2)$ end-cap triangles $= 92$ triangles per strut) in a binary STL file ($84\text{-byte header} + 50\ \text{bytes/triangle}$). Compute the total triangle count and binary STL file size in MB ($1\ \text{MB} = 1{,}048{,}576\ \text{bytes}$).
> (b) Compare this to an uncompressed 3MF Beam Lattice binary payload storing $12\ \text{bytes/node}$ and $16\ \text{bytes/beam}$.
> (c) If an implicit SDF is meshed via Marching Cubes at voxel spacing $\Delta x = 0.10\ \text{mm}$, verify whether it meets the minimum $4$-voxel-per-strut resolution rule.
>
> **Basis:** Binary STL size $= 84 + 50\,N_{\text{tri}}$ bytes; uncompressed 3MF payload $= 12 N_n + 16 N_s$ bytes.
>
> **Step 1. Binary STL triangle count and file size**
> $$N_{\text{tri}} = (12{,}000\ \text{struts})(92\ \text{triangles/strut}) = 1{,}104{,}000\ \text{triangles}$$
> $$\text{Size}_{\text{STL}} = 84 + 50(1{,}104{,}000) = 55{,}200{,}084\ \text{bytes} = \frac{55{,}200{,}084}{1{,}048{,}576} = 52.64\ \text{MB}$$
>
> **Step 2. 3MF Beam Lattice payload and compression ratio**
> $$\text{Size}_{\text{3MF}} = 12(4{,}000) + 16(12{,}000) = 48{,}000 + 192{,}000 = 240{,}000\ \text{bytes} = \frac{240{,}000}{1024} = 234.38\ \text{KB}$$
> $$\text{Size ratio} = \frac{55{,}200{,}084}{240{,}000} = 230.0\times\ \text{smaller (before ZIP compression)}$$
>
> **Step 3. Marching Cubes voxel resolution check**
> $$N_{\text{voxels}} = \frac{d}{\Delta x} = \frac{0.80\ \text{mm}}{0.10\ \text{mm}} = 8.0\ \text{voxels across strut diameter} \ge 4\ (\text{Pass})$$
>
> > [!success] Answer
> > (a) Binary STL requires **$1{,}104{,}000$ triangles** (**$52.64\ \text{MB}$**).
> > (b) 3MF Beam Lattice payload is **$234.38\ \text{KB}$** (**$230\times$ smaller** before ZIP compression).
> > (c) $8.0$ voxels span the $0.80\ \text{mm}$ strut, cleanly exceeding the $4$-voxel minimum.

## 7. Self-checks

> [!question]- 1. Why does SIMP use a penalization exponent $p \ge 3$ rather than $p = 1$, and what happens if $r_{\min}$ filtering is omitted?
> > [!success]- Answer
> > With $p = 1$, intermediate "gray" densities ($\rho_e = 0.50$) provide full linear stiffness ($50\%$) for $50\%$ mass, so the optimizer leaves large unmanufacturable gray regions. Setting $p \ge 3$ makes gray elements inefficient ($0.5^3 = 12.5\%$ stiffness for $50\%$ mass), driving densities to $0$ or $1$. Omitting $r_{\min}$ filtering produces **checkerboard patterns** (artificially stiff corner-hinged elements) and **mesh-dependent** micro-ribs.

> [!question]- 2. When is a Level-Set topology optimization preferred over standard SIMP?
> > [!success]- Answer
> > Level-Set methods represent the boundary explicitly as $\Phi(\mathbf{x}) = 0$, giving crisp, smooth boundaries directly during optimization without grayscale thresholding. This makes Level-Set superior when accurate boundary shape sensitivities (such as local surface stress or fluid-structure contact) matter more than rapid topological hole creation.

> [!question]- 3. Why can a compliance-minimized bracket still fail under static or fatigue loading, and how do stress-constrained optimizers handle thousands of elemental stress limits?
> > [!success]- Answer
> > Minimizing global compliance maximizes overall stiffness, which can leave sharp re-entrant corners with high local stress concentrations. Optimizers aggregate elemental von Mises stresses into a single differentiable global **$p$-norm stress measure** $\sigma_{PN} = (\sum \sigma_e^p)^{1/p}$ (with $\varepsilon$-relaxation or $qp$-relaxation to prevent the zero-density singularity phenomenon).

> [!question]- 4. You rotate a metal LPBF bracket so a critical downward face shifts from $35^{\circ}$ to $50^{\circ}$ above the horizontal build plate. How does this affect printability and cost?
> > [!success]- Answer
> > At $35^{\circ} < 45^{\circ}$, the face sits over loose powder and requires sacrificial support structures, which wastes powder, adds build time, and degrades underside finish. At $50^{\circ} \ge 45^{\circ}$, the face becomes self-supporting, eliminating those supports and post-machining cleanup.

> [!question]- 5. At the same relative density $\bar{\rho} = 0.15$, why is an Octet-truss lattice stiffer than a BCC lattice, and when would you still choose BCC?
> > [!success]- Answer
> > By Maxwell's stability criterion, the Octet-truss is **stretch-dominated** ($E^* \propto \bar{\rho}^1$), carrying loads axially, whereas BCC is **bending-dominated** ($E^* \propto \bar{\rho}^2$), carrying loads by strut flexure. At $\bar{\rho} = 0.15$, $\bar{\rho}^1$ is $6.67\times$ larger than $\bar{\rho}^2$ before prefactor adjustments. You still choose BCC (or TPMS/foams) for **energy absorption**, where a long, flat compressive collapse plateau protects against impact spikes.

> [!question]- 6. Why should dense lattice parts be exchanged using 3MF Beam Lattice rather than B-Rep STEP or tessellated STL?
> > [!success]- Answer
> > B-Rep kernels (`STEP`) crash or stall on thousands of trimmed NURBS Boolean intersections, while `STL` explodes into tens of millions of unitless triangles. **3MF Beam Lattice** stores node coordinates and beam radii with embedded units in a compact archive.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: SIMP Modulus, Compliance Sensitivity and Mass Reduction
- **Spot it:** Element relative density $\rho_e$, penalization $p$ (usually $3$), solid modulus $E_0$, and unit-modulus strain energy $U_{e,0}$ or $\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e$.
- **3-Minute Steps:**
  1. Compute $E_e = E_{\min} + \rho_e^p (E_0 - E_{\min})$ (ignore $E_{\min}$ for quick estimates if $E_{\min} \le 10^{-5}E_0$).
  2. Compute sensitivity $\partial c / \partial \rho_e = -p\,\rho_e^{p-1}\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e$ (remember $\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e = 2 U_{e,0}$).
  3. Compute optimized mass $m_{\text{opt}} = V_f\,\rho_0\,V_{\text{domain}}$.
- **Traps & conventions:** Using $U_{e,0}$ directly without the factor of $2$ ($\mathbf{u}_e^T \mathbf{k}_0 \mathbf{u}_e = 2 U_{e,0}$); forgetting the negative sign on compliance sensitivity.
- **Sanity check:** For $p = 3$ and $\rho_e = 0.50$, $E_e/E_0$ must equal $0.125$ ($12.5\%$).

### Pattern 2: DfAM Overhang Angle and Support Volume
- **Spot it:** Horizontal run $\Delta x$, vertical rise $\Delta z$, critical overhang angle $\theta_{\text{crit}} = 45^{\circ}$, or support infill fraction.
- **3-Minute Steps:**
  1. Calculate $\theta = \arctan(\Delta z / \Delta x)$ relative to the **horizontal** build plate.
  2. Check $\theta \ge \theta_{\text{crit}}$; if false, compute trapezoidal/triangular support volume $V_{\text{sup}} = f_{\text{infill}}\,w\,\Delta x\,h_{\text{avg}}$.
  3. Multiply by solid alloy density $\rho_s$ (ensure $\text{mm}^3 \to \text{m}^3$ uses $10^{-9}$).
- **Traps & conventions:** Measuring $\theta$ from the vertical $z$-axis instead of the horizontal build plate; forgetting to multiply by the support infill fraction.
- **Sanity check:** $\Delta z > \Delta x$ guarantees $\theta > 45^{\circ}$ (self-supporting).

### Pattern 3: Maxwell Stability and Gibson-Ashby Lattice Scaling
- **Spot it:** Struts $b$ and joints $j$, or solid properties $(E_s, \sigma_{ys})$, relative density $\bar{\rho}$, and bending vs. stretch constants $(C_1, C_2)$.
- **3-Minute Steps:**
  1. Evaluate $M = b - 3j + 6$ (3D) or $M = b - 2j + 3$ (2D): $M < 0 \implies$ bending, $M \ge 0 \implies$ stretch.
  2. Bending: $E^* = C_1 \bar{\rho}^2 E_s$, $\sigma_{\text{pl}}^* = C_2 \bar{\rho}^{3/2} \sigma_{ys}$.
  3. Stretch: $E^* = C_1' \bar{\rho} E_s$, $\sigma_{\text{pl}}^* = C_2' \bar{\rho} \sigma_{ys}$.
- **Traps & conventions:** Swapping exponents $2$ and $3/2$ between modulus and strength in bending-dominated cells; plugging porosity $(1 - \bar{\rho})$ instead of relative density $\bar{\rho}$.
- **Sanity check:** Effective $E^*$ and $\sigma_{\text{pl}}^*$ are always strictly less than $E_s$ and $\sigma_{ys}$ for $\bar{\rho} < 1$.

### Pattern 4: Gyroid TPMS Evaluation and 3MF vs. STL Sizing
- **Spot it:** Coordinates $(x,y,z)$ with cell size $L$ and threshold $t$, or strut count $N_s$ comparing STL triangles vs. 3MF bytes.
- **3-Minute Steps:**
  1. For TPMS: compute phase angles $\frac{2\pi x}{L}, \frac{2\pi y}{L}, \frac{2\pi z}{L}$ in **radians**, evaluate $f(x,y,z)$, and test $|f| \le t$ (sheet wall).
  2. For STL size: $84 + 50\,N_{\text{tri}}$ bytes; divide by $1{,}048{,}576$ for MB.
  3. For voxel check: verify $d_{\min} / \Delta x \ge 4$.
- **Traps & conventions:** Evaluating $\sin(2\pi x/L)$ in degree mode instead of radians; confusing $1000^2$ with $1024^2$ bytes when converting MB.
- **Sanity check:** Every Gyroid nodal value satisfies $|f(x,y,z)| \le 1.5$ (actually $\approx 1.5$ max).

## Appendix A. Formula Sheet

| Topic | Quantity / Rule | Formula | Units / Notes |
|---|---|---|---|
| **Topology Opt.** | SIMP modulus interpolation | $E_e(\rho_e) = E_{\min} + \rho_e^p(E_0 - E_{\min})$ | $p \ge 3$ standard |
| **Topology Opt.** | Structural compliance | $c = \mathbf{F}^T\mathbf{U} = \sum E_e(\rho_e)\,\mathbf{u}_e^T\mathbf{k}_0\mathbf{u}_e$ | $\text{N}\cdot\text{m}$ or J |
| **Topology Opt.** | Compliance sensitivity | $\dfrac{\partial c}{\partial \rho_e} = -p\,\rho_e^{p-1}\!\left(1 - \dfrac{E_{\min}}{E_0}\right)\mathbf{u}_e^T\mathbf{k}_0\mathbf{u}_e$ | Always $\le 0$ |
| **Topology Opt.** | Density filter weight | $w_{ei} = \max(0,\ r_{\min} - \|\mathbf{x}_i - \mathbf{x}_e\|)$ | Eliminates checkerboards |
| **Level-Set** | Hamilton-Jacobi evolution | $\dfrac{\partial \Phi}{\partial t} + V_n|\nabla \Phi| = 0$ | $\Phi = 0$ boundary |
| **Stress** | Global $p$-norm stress | $\sigma_{PN} = \left(\sum \sigma_e^{\,p}\right)^{1/p}$ | MPa ($p = 6\text{–}12$) |
| **DfAM** | Overhang angle | $\theta = \arctan(\Delta z / \Delta x)$ | Self-supporting if $\theta \ge 45^{\circ}$ |
| **Lattices** | Maxwell stability (3D / 2D) | $M_{3D} = b - 3j + 6$, $M_{2D} = b - 2j + 3$ | $M < 0$ bend; $M \ge 0$ stretch |
| **TPMS** | Gyroid nodal equation | $\sum_{\text{cyc}} \sin\!\left(\frac{2\pi x_i}{L}\right)\cos\!\left(\frac{2\pi x_{i+1}}{L}\right) = t$ | Sheet solid: $|f| \le t$ |
| **Gibson-Ashby** | Bending-dominated modulus / strength | $\dfrac{E^*}{E_s} = C_1\bar{\rho}^2$, $\quad\dfrac{\sigma_{\text{pl}}^*}{\sigma_{ys}} = C_2\bar{\rho}^{3/2}$ | $C_1 \approx 1.0$, $C_2 \approx 0.30$ |
| **Gibson-Ashby** | Stretch-dominated modulus / strength | $\dfrac{E^*}{E_s} = C_1'\bar{\rho}$, $\quad\dfrac{\sigma_{\text{pl}}^*}{\sigma_{ys}} = C_2'\bar{\rho}$ | $C_1' \approx 0.30$, $C_2' \approx 0.30$ |
| **Data / Mesh** | Binary STL file size | $\text{Bytes} = 84 + 50\,N_{\text{tri}}$ | $1\ \text{MB} = 1{,}048{,}576$ B |

## Appendix B. Board Traps

1. **Using $p = 1$ in SIMP:** Linear interpolation leaves unmanufacturable intermediate gray densities; always use $p \ge 3$ for solid/void convergence.
2. **Omitting $r_{\min}$ filtering:** Unfiltered FEA meshes produce checkerboard patterns (corner-hinge stiffness artifacts) and mesh-dependent micro-ribs.
3. **Confusing compliance minimization with stress minimization:** Stiffest designs can still contain sharp re-entrant stress raisers; add $p$-norm stress constraints with density relaxation.
4. **Treating Generative Design as single-answer optimization:** Topology optimization yields one layout; Generative Design explores a multi-process Pareto frontier across subtractive and additive manufacturing.
5. **Measuring overhang angle from vertical instead of horizontal:** ISO/ASTM 52911-1:2019 measures the $\sim 45^{\circ}$ overhang limit from the **horizontal build plate** rather than the vertical build axis.
6. **Forgetting powder drainage holes in LPBF/SLS:** Hollow shells or closed lattice cores trap unfused powder unless connected to exterior drain ports.
7. **Confusing $M < 0$ and $M \ge 0$ in Maxwell's criterion:** Bending-dominated cells ($M < 0$, e.g., BCC, cube) absorb impact energy well; stretch-dominated cells ($M \ge 0$, e.g., Octet-truss) deliver superior stiffness and strength.
8. **Plugging porosity instead of relative density $\bar{\rho}$ into Gibson-Ashby laws:** A $75\%$ porous lattice has $\bar{\rho} = 1 - 0.75 = 0.25$, not $0.75$.
9. **Swapping Gibson-Ashby exponents $2$ and $3/2$:** For bending-dominated lattices, modulus scales as $\bar{\rho}^2$ while plastic collapse strength scales as $\bar{\rho}^{3/2}$.
10. **Running Gyroid trigonometric functions in degree mode:** The $2\pi x / L$ arguments are in **radians**, never degrees.
11. **Exporting dense lattices as B-Rep STEP or unitless STL:** B-Rep Boolean operations crash on thousands of struts, and STL drops unit headers; use **3MF Beam Lattice** for additive manufacturing.

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Clauses Used | Sections Mapped |
|---|---|---|
| Bendsøe & Sigmund, *Topology Optimization* (2nd ed., 2003) | Ch. 1 (SIMP, filtering), Ch. 2 (stress constraints), Ch. 4 (Level-Set) | Sec. 1, 2 |
| Gibson & Ashby, *Cellular Solids* (2nd ed., 1997) | Ch. 1, 5 (relative density, bending/stretch scaling laws) | Sec. 4, 5 |
| Ashby, *Phil. Trans. R. Soc. A* 364 (2006) | Maxwell stability criterion, stretch vs. bending lattices | Sec. 4, 5 |
| ISO/ASTM 52910 & ISO/ASTM 52911-1:2019 | DfAM guidelines, LPBF $45^{\circ}$ overhang limit, powder drainage | Sec. 3 |
| 3MF Consortium; ASME Y14.5-2018; ASME Y14.41 | 3MF Beam Lattice Extension, Datum Targets, Profile, MBD/PMI | Sec. 6 |

### Figure Specifications (`Images/`)

| File (`.webp`) | Section | Content Summary | Basis |
|---|---|---|---|
| `gendesign-01-simp-penalization-and-filtering.webp` | Sec. 1 | SIMP normalized stiffness $E_e/E_0$ vs. $\rho_e$ for $p=1\text{–}4$ (WE 1); checkerboard instability vs. $r_{\min}$ density filter | Bendsøe & Sigmund Ch. 1 |
| `gendesign-02-level-set-and-pareto-tradeoff.webp` | Sec. 2 | Level-set implicit boundary $\Phi(\mathbf{x})=0$; Generative Design Pareto frontier of mass vs. compliance (WE 2) | Bendsøe & Sigmund Ch. 2, 4 |
| `gendesign-03-dfam-overhang-and-draw-constraints.webp` | Sec. 3 | LPBF strut overhang angle $\theta = 35.5^{\circ} < 45^{\circ}$ with $25\%$ sacrificial supports (WE 3); powder drain port and draw direction | ISO/ASTM 52911-1:2019 |
| `gendesign-04-strut-vs-tpms-lattices.webp` | Sec. 4 | Bending-dominated ($M<0$) vs. stretch-dominated ($M \ge 0$) cells; Gyroid TPMS slice at $z = 2.5\ \text{mm}$ with WE 4 point $P$ | Ashby 2006 |
| `gendesign-05-gibson-ashby-scaling.webp` | Sec. 5 | Log-log Gibson-Ashby plot of $E^*/E_s$ vs. $\bar{\rho}$ comparing slope-1 stretch vs. slope-2 bending scaling (WE 5) | Ashby 2006; Gibson & Ashby Ch. 5 |
| `gendesign-06-implicit-sdf-and-3mf-pipeline.webp` | Sec. 6 | Legacy B-Rep/STL bottleneck vs. Implicit SDF + 3MF Beam Lattice + ASME Y14.5 MBD/CT inspection pipeline (WE 6) | 3MF Beam Lattice; ASME Y14.41 |
