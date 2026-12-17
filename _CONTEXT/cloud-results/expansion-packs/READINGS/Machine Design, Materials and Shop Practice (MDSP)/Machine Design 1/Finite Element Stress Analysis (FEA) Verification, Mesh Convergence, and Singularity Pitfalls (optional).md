---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
subtopic:
  - FEA verification vs. validation (ASME V&V 10)
  - Element formulation, order, and locking pathologies
  - Mesh convergence, Richardson extrapolation, and GCI
  - Stress singularities vs. physical stress concentrations
  - Boundary condition, load, and contact pitfalls
  - Stress linearization and hand-calculation reconciliation
concepts:
  - code verification vs calculation verification vs validation
  - stiffness matrix K u = F and Gauss quadrature
  - linear vs quadratic elements (Tet4, Tet10, Hex8, Hex20)
  - shear locking, volumetric locking, and hourglass modes
  - mesh quality metrics (aspect ratio, Jacobian, skewness)
  - mesh convergence and Grid Convergence Index (GCI)
  - Richardson extrapolation and observed order of accuracy p
  - re-entrant corner singularity and point-load singularity
  - Saint-Venant's principle and local submodeling
  - ASME VIII-2 stress classification (Pm, Pb, Q, F)
  - stress linearization along a Stress Classification Line (SCL)
  - FEA-to-Shigley and FEA-to-Khurmi reconciliation
sources:
  - "Budynas & Nisbett, Shigley's Mechanical Engineering Design (11th ed.), Ch. 19 Finite-Element Analysis (cited by chapter)"
  - "Cook, Malkus, Plesha & Witt, Concepts and Applications of Finite Element Analysis (4th ed.), Ch. 3, Ch. 6, Ch. 9 (cited by chapter)"
  - "Logan, A First Course in the Finite Element Method (6th ed.), Ch. 6, Ch. 7, Ch. 11 (cited by chapter)"
  - "ASME V&V 10-2006 / V&V 10-2019, Guide for Verification and Validation in Computational Solid Mechanics, and ASME BPVC Section VIII Division 2 Part 5 / Annex 5.A"
  - "Roache, Verification and Validation in Computational Science and Engineering (1998), Ch. 5 Grid Convergence Index"
status: unread
board-subject: MD
tags:
  - machine-design-1
  - reading-pack
  - optional
  - fea
  - mesh-convergence
  - stress-singularity
needs:
  - "[[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]]"
  - "[[Shaft Design]]"
---

# Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional)

> [!abstract] Overview
> - **Section 1** separates verification from validation under ASME V&V 10, explains how displacement-based solvers compute nodal displacements and Gauss-point stresses, and establishes the pre-FEA hand check.
> - **Section 2** compares linear and quadratic elements (`Tet4`, `Tet10`, `Hex8`, `Hex20`), explains shear locking, volumetric locking, and hourglassing, and defines mesh quality metrics.
> - **Section 3** builds a systematic 3-mesh convergence study using Richardson extrapolation and Roache's Grid Convergence Index (`GCI`) to quantify discretization error.
> - **Section 4** separates genuine physical stress concentrations ($K_t \sigma_{\text{nom}}$) from mathematical stress singularities ($\sigma \to \infty$) at sharp re-entrant corners, point loads, and rigid constraints.
> - **Section 5** diagnoses boundary condition, symmetry, coupling, and contact modeling pitfalls that create artificial stresses or singular stiffness matrices.
> - **Section 6** covers ASME Section VIII Division 2 stress linearization along a Stress Classification Line (`SCL`) and reconciles elastic FEA peaks with fatigue notch sensitivity ($K_f$) and static failure theories.
> - **Section 7** tests your judgment with six folded self-checks, followed by the 3-Minute Solving Guide and Appendices A to C.

**Sources.** Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.), Ch. 19 (*Finite-Element Analysis*); Cook, Malkus, Plesha & Witt, *Concepts and Applications of Finite Element Analysis* (4th ed.), Ch. 3, Ch. 6, and Ch. 9; Logan, *A First Course in the Finite Element Method* (6th ed.), Ch. 6, Ch. 7, and Ch. 11; ASME V&V 10-2006/2019 (*Guide for Verification and Validation in Computational Solid Mechanics*); ASME Boiler and Pressure Vessel Code Section VIII, Division 2, Part 5 and Annex 5.A; and Roache, *Verification and Validation in Computational Science and Engineering* (1998), Ch. 5.

**How to read this pack.** Read Sections 1 to 6 in sequence. Each section pairs the physical mechanics of the finite element mesh with a concrete verification calculation. Work all six examples with a calculator, test yourself on Section 7, and use the Solving Guide to audit any structural simulation before accepting its stress contours.

**Assumed background.** You should already be comfortable with combined 3D stress states, von Mises equivalent stress $\sigma'$, theoretical stress concentration factors ($K_t$, $K_{ts}$), and Neuber notch sensitivity ($q$, $K_f$) from [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]], as well as stepped-shaft bending, torsion, and shoulder fillet sizing from [[Shaft Design]].

## 1. Verification and the FEA equilibrium model

Open a CAD-embedded structural solver on a stepped transmission shaft, click "Mesh" and "Solve," and the screen fills with smooth rainbow stress contours. Those colors look authoritative even when a coarse mesh underpredicts bending stress by 40% or a sharp shoulder corner drives the peak stress to an artificial 900 MPa. A linear static finite element solver always produces *a* solution as long as the mesh cannot translate or rotate freely, because it simply solves a large system of linear algebraic equations. Whether that numerical output represents the physics of the steel shaft depends entirely on verification and validation.

> [!info] Verification vs. Validation (ASME V&V 10)
> **Verification** is the process of determining that a computational representation accurately solves the underlying mathematical equations ("solving the equations right"). **Validation** is the process of determining how accurately a simulation represents physical reality for its intended engineering use ("solving the right equations").
>
> *(ASME V&V 10-2006, p. 4; Roache 1998, p. 25)*

Verification splits into two distinct activities *(ASME V&V 10.1-2012, p. 18)*:
1. **Code verification:** Testing the solver software against known exact analytical solutions (such as a cantilever beam or thick-walled cylinder) or manufactured solutions to confirm there are no bugs in the element formulation.
2. **Calculation verification:** Estimating the numerical discretization error of *your* specific mesh and solver settings through a systematic mesh convergence study before trusting any stress number.

![[fea-01-vv-workflow-and-gauss.webp|540]]
*Left: ASME V&V 10 verification and validation loop anchored by a hand-calculation sanity check. Right: Gauss quadrature integration points inside a 4-node quadrilateral element where strain and stress are most accurate before extrapolation to corner nodes.*

### 1.1 How displacement-based FEA computes stress

In standard structural FEA, the primary unknowns are the **nodal displacements** $\{u\}$, not the stresses. The solver assembles the global stiffness matrix $[K]$ from individual element stiffness matrices $[k_e]$ and solves the linear equilibrium system *(Shigley Ch. 19, p. 979; Logan Ch. 6, p. 310)*:

$$[K]\{u\} = \{F\}$$

Once $\{u\}$ is known at every node, strains and stresses are **derived quantities** computed inside each element using the strain-displacement matrix $[B]$ and the linear-elastic constitutive matrix $[D]$:

$$\{\varepsilon\} = [B]\{u_e\}, \qquad \{\sigma\} = [D]\{\varepsilon\} = [D][B]\{u_e\}$$

Because displacement is differentiated to get strain ($\varepsilon_x = \partial u / \partial x$), **stress is always one polynomial order less accurate than displacement**. If an element interpolates displacement linearly, its strain and stress are constant across the entire element. Furthermore, element stiffness integrals are evaluated numerically at **Gauss quadrature integration points** inside the element interior. Stresses are most accurate at those Gauss points, then extrapolated outward to the corner nodes and averaged across neighboring elements to draw smooth contour plots.

> [!tip] Quick fact
> In displacement-based FEA, displacements converge faster than stresses with mesh refinement. Always compare **unaveraged** (elemental) nodal stresses against **averaged** nodal stresses: a large jump between adjacent elements indicates that the mesh is too coarse to resolve the local stress gradient.

### 1.2 The pre-FEA hand-calculation sanity check

Before running any mesh, compute the nominal stresses and expected local concentration from [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]] and [[Shaft Design]]. A hand check takes three minutes and immediately catches unit mistakes (for example, entering N$\cdot$m into a mesh built in mm so torque is off by $10^3$). It also catches missing constraints and misapplied loads.

> [!example] Example 1. Pre-FEA Hand Check on a Stepped Shaft Shoulder
> Before meshing a stepped AISI 1045 CD steel shaft ($S_y = 530\text{ MPa}$) in FEA, an engineer runs a hand sanity check at the critical shoulder fillet ($d = 40\text{ mm}$, $D = 60\text{ mm}$, $r = 4\text{ mm}$). The shaft carries a bending moment $M = 500\text{ N}\cdot\text{m}$ and a steady torque $T = 650\text{ N}\cdot\text{m}$. From Peterson charts for $D/d = 1.50$ and $r/d = 0.10$, the theoretical stress concentration factors are $K_t = 1.68$ (bending) and $K_{ts} = 1.35$ (torsion). Find the nominal von Mises stress, the expected linear-elastic FEA peak von Mises stress at the fillet root, and the static yield safety factor based on local elastic peak stress.
>
> **Basis:** Pure bending and torsion on a solid circular shaft ($\sigma_y = 0$), using elastic $K_t$ and $K_{ts}$ because linear-elastic FEA predicts the geometric peak stress without plastic redistribution.
>
> **Step 1. Compute nominal bending and torsional stresses on the smaller diameter ($d = 40\text{ mm}$):**
> $$\sigma_{b,\text{nom}} = \frac{32M}{\pi d^3} = \frac{32(500 \times 10^3\text{ N}\cdot\text{mm})}{\pi (40\text{ mm})^3} = 79.58\text{ MPa}$$
> $$\tau_{t,\text{nom}} = \frac{16T}{\pi d^3} = \frac{16(650 \times 10^3\text{ N}\cdot\text{mm})}{\pi (40\text{ mm})^3} = 51.73\text{ MPa}$$
>
> **Step 2. Compute nominal von Mises stress (far from the fillet):**
> $$\sigma'_{\text{nom}} = \sqrt{\sigma_{b,\text{nom}}^2 + 3\tau_{t,\text{nom}}^2} = \sqrt{(79.58)^2 + 3(51.73)^2} = 119.83\text{ MPa}$$
>
> **Step 3. Estimate the local linear-elastic peak stresses at the fillet root:**
> $$\sigma_{b,\max} = K_t \sigma_{b,\text{nom}} = (1.68)(79.58\text{ MPa}) = 133.69\text{ MPa}$$
> $$\tau_{t,\max} = K_{ts} \tau_{t,\text{nom}} = (1.35)(51.73\text{ MPa}) = 69.83\text{ MPa}$$
> $$\sigma'_{\text{local}} = \sqrt{\sigma_{b,\max}^2 + 3\tau_{t,\max}^2} = \sqrt{(133.69)^2 + 3(69.83)^2} = 180.28\text{ MPa}$$
>
> **Step 4. Static yield factor of safety at the local elastic peak:**
> $$n_{\text{local}} = \frac{S_y}{\sigma'_{\text{local}}} = \frac{530\text{ MPa}}{180.28\text{ MPa}} = 2.94$$
>
> > [!success] Answer
> > Nominal $\boxed{\sigma'_{\text{nom}} = 119.8\text{ MPa}}$; expected converged linear-elastic FEA fillet peak $\boxed{\sigma'_{\text{local}} = 180.3\text{ MPa}}$ ($n_{\text{local}} = 2.94$). Any converged FEA model of this shaft must match $119.8\text{ MPa}$ away from the shoulder and converge near $180\text{ MPa}$ at the fillet.

## 2. Element order and locking pathologies

A physical steel bracket bends smoothly into a curve, and its stress varies continuously from tension on top to compression on the bottom. When you divide that bracket into finite elements, each element can only deform according to its built-in polynomial shape functions. Choosing the wrong element order or shape forces the numerical model to deform in ways that violate real bending physics.

> [!info] Linear vs. Quadratic Elements
> **Linear (first-order) elements** (`Tet4`, `Hex8`, `Tri3`, `Quad4`) have nodes only at their corners, so element edges remain straight lines and strain is constant or linear across an element. **Quadratic (second-order) elements** (`Tet10`, `Hex20`, `Tri6`, `Quad8`) add midside nodes along every edge, allowing edges to curve cleanly around fillets and allowing strain to vary linearly across each element.
>
> *(Cook et al. Ch. 6, p. 204; Shigley Ch. 19, p. 977)*

![[fea-02-elements-and-locking.webp|540]]
*Left: Straight-edged linear Tet4 elements facet a curved fillet and underpredict peak stress, whereas quadratic Tet10 midside nodes follow the true arc. Right: Parasitic shear strain in a fully integrated Hex8 element under pure bending (shear locking) compared with a zero-energy hourglass mode in a reduced-integration Hex8R element.*

### 2.1 Locking pathologies and hourglassing

Three numerical element pathologies routinely corrupt structural FEA results *(Cook et al. Ch. 6, p. 212; Logan Ch. 11, p. 512)*:

| Pathology | Affected elements | Physical mechanism | Symptom in results | Engineering fix |
|---|---|---|---|---|
| **Shear locking** | Fully integrated linear bricks/quads (`Hex8`, `Quad4`) and `Tet4` in bending | Straight element edges cannot curve in pure bending, creating artificial **parasitic shear strain** that absorbs strain energy | Deflection and bending stress are **too low** (model behaves artificially stiff) | Switch to quadratic elements (`Hex20`, `Tet10`), incompatible-mode `Hex8I`, or place 4+ linear elements through thickness |
| **Volumetric locking** | Fully integrated displacement elements when Poisson's ratio $\nu \to 0.5$ | Incompressible materials (rubber, elastomers, or fully plastic metal) require zero volume change ($\varepsilon_v = 0$); full integration over-constrains the element | Spurious checkerboard pressure spikes and overly stiff response | Use mixed/hybrid (`u-p`) formulations or selective reduced integration |
| **Hourglassing** | Reduced-integration linear elements (`Hex8R`, `Quad4R`) with 1 Gauss point | Bending deformation causes zero strain at the single center Gauss point, giving zero stiffness resistance to trapezoidal distortion | Wild zigzag mesh deformation with near-zero stress (**artificially soft**) | Enable solver hourglass control, use 2+ elements through thickness, or switch to full/quadratic elements |

> [!tip] Quick fact
> Never use 4-node linear tetrahedra (`Tet4`) for structural stress analysis of bending parts or fillets. `Tet4` is a constant-strain element that suffers severe stiffening under bending; default to 10-node quadratic tetrahedra (`Tet10`) or 20-node bricks (`Hex20`).

### 2.2 Mesh quality metrics

Even quadratic elements lose accuracy if distorted into thin slivers or folded inside out. Solvers map every physical element from an ideal parent square or cube using the **Jacobian matrix** $[J]$. If a midside node is pushed too far or a corner angle exceeds $180^\circ$, the Jacobian determinant $|J|$ drops to zero or becomes negative, meaning the element maps to negative volume and the run fails or produces garbage stresses.

| Quality metric | Ideal value | Typical acceptable limit | What failure means |
|---|---|---|---|
| **Aspect ratio** | $1.0$ | $< 5$ in high-stress zones ($< 20$ in low-gradient zones) | Long needle-like elements distort stress interpolation along the long axis |
| **Jacobian ratio** | $1.0$ | $> 0$ everywhere (ratio $< 10$ to $30$) | $|J| \le 0$ indicates an inverted, inside-out element |
| **Skewness** | $0.0$ | $< 0.70$ (max $< 0.85$) | Severe loss of orthogonality degrades stiffness accuracy |
| **Internal corner angles (quads/hex)** | $90^\circ$ | $45^\circ$ to $135^\circ$ | Extreme angles trigger shear locking and poor stress extrapolation |

> [!example] Example 2. Diagnosing Shear Locking on a Cantilever Beam
> A steel cantilever beam ($L = 200\text{ mm}$, width $b = 20\text{ mm}$, depth $h = 40\text{ mm}$, $E = 200\text{ GPa}$) carries a tip downward load $P = 2000\text{ N}$. An analyst meshes it with a single layer of fully integrated `Hex8` elements through the depth ($h$) and obtains tip deflection $\delta_{\text{Hex8}} = 0.1680\text{ mm}$ and root bending stress $\sigma_{\text{Hex8}} = 51.40\text{ MPa}$. Re-meshing with three layers of quadratic `Tet10` elements gives $\delta_{\text{Tet10}} = 0.2485\text{ mm}$ and $\sigma_{\text{Tet10}} = 74.40\text{ MPa}$. Compare both FEA runs against Euler-Bernoulli beam theory and identify the numerical pathology.
>
> **Basis:** Slender beam ($L/h = 5$) under tip bending; neglect transverse shear deflection for the baseline hand check.
>
> **Step 1. Compute exact Euler-Bernoulli section inertia, tip deflection, and root bending stress:**
> $$I = \frac{bh^3}{12} = \frac{(20\text{ mm})(40\text{ mm})^3}{12} = 106\,666.7\text{ mm}^4$$
> $$\delta_{\text{exact}} = \frac{PL^3}{3EI} = \frac{(2000\text{ N})(200\text{ mm})^3}{3(200 \times 10^3\text{ MPa})(106\,666.7\text{ mm}^4)} = 0.2500\text{ mm}$$
> $$\sigma_{\text{exact}} = \frac{(PL)(h/2)}{I} = \frac{(2000\text{ N})(200\text{ mm})(20\text{ mm})}{106\,666.7\text{ mm}^4} = 75.00\text{ MPa}$$
>
> **Step 2. Compute percentage error for the single-layer `Hex8` mesh:**
> $$\text{Error}_{\delta,\text{Hex8}} = \frac{0.1680 - 0.2500}{0.2500} \times 100\% = -32.8\%$$
> $$\text{Error}_{\sigma,\text{Hex8}} = \frac{51.40 - 75.00}{75.00} \times 100\% = -31.5\%$$
>
> **Step 3. Compute percentage error for the 3-layer `Tet10` mesh:**
> $$\text{Error}_{\delta,\text{Tet10}} = \frac{0.2485 - 0.2500}{0.2500} \times 100\% = -0.60\%$$
> $$\text{Error}_{\sigma,\text{Tet10}} = \frac{74.40 - 75.00}{75.00} \times 100\% = -0.80\%$$
>
> > [!success] Answer
> > Exact beam theory gives $\boxed{\delta_{\text{exact}} = 0.2500\text{ mm}}$ and $\boxed{\sigma_{\text{exact}} = 75.00\text{ MPa}}$. The single-layer `Hex8` mesh suffers **shear locking**, so deflection is $32.8\%$ too low and stress is $31.5\%$ too low. Switching to 3 layers of quadratic `Tet10` elements drops both errors below $1\%$.

## 3. Mesh convergence and the Grid Convergence Index

Running a single mesh gives you one number with no error bar. You cannot tell whether that stress is within 1% of the true continuum value or off by 25%. A **mesh convergence study** solves the exact same geometry, loads, and boundary conditions on a sequence of systematically refined meshes to prove that the quantity of interest approaches a grid-independent asymptote.

> [!info] Grid Convergence Index (GCI)
> The **Grid Convergence Index (`GCI`)**, introduced by Patrick Roache (1994, 1998) and standardized in ASME V&V 10 and V&V 20, converts the discretization error estimate from **Richardson extrapolation** into a conservative uncertainty band around the fine-mesh result using a safety factor $F_s$.
>
> *(Roache 1998, p. 112; ASME V&V 10-2006, p. 12)*

![[fea-03-mesh-convergence-gci.webp|520]]
*Three-mesh convergence study showing monotonic convergence of peak von Mises stress as element size $h \to 0$, approaching the Richardson extrapolated continuum value $\sigma_{\text{ext}} = 213.99\text{ MPa}$ with a $\pm 1.65\%$ GCI uncertainty band on the fine mesh.*

### 3.1 Systematic 3-mesh refinement procedure

To apply Richardson extrapolation reliably, use **at least three systematically refined meshes**: coarse ($h_3$), medium ($h_2$), and fine ($h_1$), where $h$ is the representative element size at the region of interest ($h_1 < h_2 < h_3$). Keep the **refinement ratio** $r = h_{\text{coarse}} / h_{\text{fine}}$ at or above **1.3** between consecutive meshes so discretization changes are clearly larger than solver round-off noise.

1. **Compute refinement ratios and solution differences:**
   $$r_{21} = \frac{h_2}{h_1}, \qquad r_{32} = \frac{h_3}{h_2}, \qquad \varepsilon_{21} = \phi_1 - \phi_2, \qquad \varepsilon_{32} = \phi_2 - \phi_3$$
   where $\phi_1, \phi_2, \phi_3$ are the fine, medium, and coarse stress (or deflection) results.

2. **Check the convergence ratio $R$ to classify behavior:**
   $$R = \frac{\varepsilon_{21}}{\varepsilon_{32}} = \frac{\phi_1 - \phi_2}{\phi_2 - \phi_3}$$
   - $0 < R < 1$: **Monotonic convergence** (the ideal regime for Richardson extrapolation).
   - $-1 < R < 0$: **Oscillatory convergence** (solution alternates above and below the limit).
   - $R > 1$ or $R < -1$: **Divergence** (indicates a stress singularity or unstable mesh distortion; do not extrapolate).

3. **Compute the observed order of accuracy $p$ (for constant refinement ratio $r = r_{21} = r_{32}$):**
   $$p = \frac{\ln|\varepsilon_{32}/\varepsilon_{21}|}{\ln r}$$
   *(If $r_{21} \neq r_{32}$, solve $p \ln r_{21} = \ln|\varepsilon_{32}/\varepsilon_{21}| + \ln\left(\frac{r_{21}^p - s}{r_{32}^p - s}\right)$ iteratively where $s = \text{sign}(\varepsilon_{32}/\varepsilon_{21})$.)*

4. **Compute the Richardson extrapolated continuum estimate $\phi_{\text{ext}}^{21}$:**
   $$\phi_{\text{ext}}^{21} = \frac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1}$$

5. **Compute the fine-mesh Grid Convergence Index $\text{GCI}_{\text{fine}}^{21}$:**
   $$e_a^{21} = \left|\frac{\phi_1 - \phi_2}{\phi_1}\right|, \qquad \text{GCI}_{\text{fine}}^{21} = \frac{F_s \, e_a^{21}}{r_{21}^p - 1} \times 100\%$$
   where **$F_s = 1.25$** for three or more meshes, and **$F_s = 3.0$** if only two meshes are available (assuming theoretical $p$).

> [!tip] Quick fact
> Two meshes can show that a result is sensitive to element size, but they cannot prove convergence because two points cannot establish an asymptotic rate $p$. Always run **three** meshes with refinement ratio $r \ge 1.3$ and use $F_s = 1.25$ in the `GCI` formula. In industrial practice, a fine-mesh `GCI` under $2\%$ to $5\%$ is accepted as mesh-independent.

> [!example] Example 3. Three-Mesh Convergence Study and GCI on a Filleted Shaft
> A local mesh convergence study is performed around the shoulder fillet of a stepped shaft using quadratic `Tet10` elements with a constant refinement ratio $r = 2.0$. The coarse ($h_3 = 4.0\text{ mm}$), medium ($h_2 = 2.0\text{ mm}$), and fine ($h_1 = 1.0\text{ mm}$) meshes report peak fillet von Mises stresses of $\phi_3 = 182.4\text{ MPa}$, $\phi_2 = 204.6\text{ MPa}$, and $\phi_1 = 211.2\text{ MPa}$. Determine the convergence type, the observed order of accuracy $p$, the Richardson extrapolated peak stress $\phi_{\text{ext}}^{21}$, and the fine-mesh $\text{GCI}_{\text{fine}}^{21}$.
>
> **Basis:** Constant refinement ratio $r_{21} = r_{32} = 2.0$; three-mesh study so $F_s = 1.25$.
>
> **Step 1. Compute differences and convergence ratio $R$:**
> $$\varepsilon_{21} = \phi_1 - \phi_2 = 211.2 - 204.6 = 6.60\text{ MPa}$$
> $$\varepsilon_{32} = \phi_2 - \phi_3 = 204.6 - 182.4 = 22.20\text{ MPa}$$
> $$R = \frac{\varepsilon_{21}}{\varepsilon_{32}} = \frac{6.60}{22.20} = 0.2973$$
> Because $0 < R < 1$, the solution exhibits **monotonic convergence**.
>
> **Step 2. Compute the observed order of accuracy $p$:**
> $$p = \frac{\ln|\varepsilon_{32}/\varepsilon_{21}|}{\ln r} = \frac{\ln(22.20 / 6.60)}{\ln(2.0)} = \frac{\ln(3.3636)}{0.6931} = 1.750$$
>
> **Step 3. Compute the Richardson extrapolated stress $\phi_{\text{ext}}^{21}$:**
> $$r_{21}^p = 2.0^{1.750} = 3.3636$$
> $$\phi_{\text{ext}}^{21} = \frac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1} = \frac{(3.3636)(211.2\text{ MPa}) - 204.6\text{ MPa}}{3.3636 - 1} = 213.99\text{ MPa}$$
>
> **Step 4. Compute the fine-mesh relative change $e_a^{21}$ and $\text{GCI}_{\text{fine}}^{21}$:**
> $$e_a^{21} = \left|\frac{211.2 - 204.6}{211.2}\right| = 0.03125 \quad (3.125\%)$$
> $$\text{GCI}_{\text{fine}}^{21} = \frac{1.25 \times 0.03125}{3.3636 - 1} \times 100\% = 1.65\%$$
>
> > [!success] Answer
> > Monotonic convergence ($R = 0.297$) at observed order $\boxed{p = 1.75}$; Richardson extrapolated peak stress $\boxed{\phi_{\text{ext}}^{21} = 214.0\text{ MPa}}$; fine-mesh discretization uncertainty $\boxed{\text{GCI}_{\text{fine}}^{21} = 1.65\%}$.

## 4. Stress singularities vs. physical stress concentrations

Suppose you forget to model the 3 mm fillet at a shaft shoulder, so the CAD geometry retains a mathematically sharp $90^\circ$ inside corner ($r = 0$). As you halve the local element size $h$, the peak stress jumps from 145 MPa to 198 MPa, then to 274 MPa, and then to 381 MPa. That stress will keep climbing without bound as $h \to 0$. This behavior is a **stress singularity**.

> [!info] Stress Concentration vs. Stress Singularity
> A **stress concentration** occurs at a finite geometric radius ($r > 0$, such as a hole or machined fillet) where linear elasticity predicts a finite peak $\sigma_{\max} = K_t \sigma_{\text{nom}}$ that converges under mesh refinement. A **stress singularity** occurs at a mathematical discontinuity ($r = 0$) where continuum linear elasticity predicts $\sigma \propto r^{-\lambda} \to \infty$, so FEA stresses diverge without bound as the mesh is refined.
>
> *(Shigley Ch. 19, p. 984; Cook et al. Ch. 9, p. 332)*

![[fea-04-singularity-vs-fillet.webp|520]]
*Comparison of local mesh refinement at a stepped plate: modeling the physical $r = 5\text{ mm}$ fillet converges smoothly toward Peterson's theoretical $K_t \sigma_{\text{nom}} = 158.4\text{ MPa}$, whereas leaving a sharp $90^\circ$ corner ($r = 0$) causes the peak stress to diverge toward infinity.*

### 4.1 Four common FEA singularities and how to fix them

Every linear-elastic FEA singularity stems from dividing a finite force or stiffness jump by zero area or zero radius:

1. **Zero-radius re-entrant corner:** An unfilleted internal step, keyway corner, or weld toe has $r = 0$. In 2D/3D elasticity, a $90^\circ$ sharp corner has a singularity exponent $\lambda \approx 0.455$ ($\sigma \propto r^{-0.455}$). **Fix:** Model the real manufacturing fillet or weld-toe radius, or evaluate stress only at a verified distance away if the corner is non-critical.
2. **Concentrated point load or line load:** Applying a finite force $F$ to a single node or edge applies infinite pressure ($P = F/A = F/0$). **Fix:** Distribute the load over the physical bearing/contact area, or use a distributing coupling (`RBE3`).
3. **Rigid boundary edge:** Clamping all DOFs on a face creates a sharp discontinuity where constrained material meets free material. **Fix:** Model the actual mating pin, bolt, or compliance, or invoke **Saint-Venant's principle** and ignore stresses within 1 to 2 element widths of the artificial fixture.
4. **Bonded sharp contact edge or dissimilar material corner:** A sharp edge where two bonded parts meet or where materials of different stiffnesses join creates a mathematical stress jump. **Fix:** Replace bonded contact at non-welded joints with frictional contact or realistic bolt preloads and fillets.

> [!tip] Quick fact
> Under **Saint-Venant's principle**, local stress disturbances from a point load or artificial constraint decay rapidly within a distance roughly equal to the characteristic cross-sectional dimension (or 1 to 2 element widths for local discretization artifacts). Never design a component based on the peak stress sitting directly on a point load or a fixed boundary edge.

> [!example] Example 4. Diagnosing a Re-Entrant Corner Singularity vs. Peterson's $K_t$
> A stepped steel tension bar ($w_{\text{gross}} = 80\text{ mm}$, $w_{\text{net}} = 50\text{ mm}$, thickness $t = 10\text{ mm}$) carries an axial tensile load $F = 40\text{ kN}$. Two models are meshed at $h = 4.0, 2.0, 1.0, 0.5\text{ mm}$:
> - **Model A (sharp $90^\circ$ corner, $r = 0$):** $\sigma_{\max} = 145.0, 198.0, 274.0, 381.0\text{ MPa}$.
> - **Model B (modeled $r = 5\text{ mm}$ fillet, $K_t = 1.98$):** $\sigma_{\max} = 131.0, 149.2, 156.1, 157.8\text{ MPa}$.
> Verify Model B against Peterson's stress concentration from [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]] and prove mathematically why Model A is a singularity.
>
> **Basis:** Net-section nominal stress convention on the smaller width $w_{\text{net}} = 50\text{ mm}$.
>
> **Step 1. Compute nominal net-section stress and theoretical peak stress:**
> $$\sigma_{\text{nom}} = \frac{F}{w_{\text{net}} t} = \frac{40\,000\text{ N}}{(50\text{ mm})(10\text{ mm})} = 80.0\text{ MPa}$$
> $$\sigma_{\text{expected}} = K_t \sigma_{\text{nom}} = (1.98)(80.0\text{ MPa}) = 158.4\text{ MPa}$$
>
> **Step 2. Check Model B convergence ($r = 5\text{ mm}$ fillet):**
> $$\varepsilon_{21} = 157.8 - 156.1 = 1.7\text{ MPa}, \qquad \varepsilon_{32} = 156.1 - 149.2 = 6.9\text{ MPa}$$
> $$R_B = \frac{1.7}{6.9} = 0.246 \quad (0 < R < 1, \text{ monotonic convergence toward } 158.4\text{ MPa})$$
>
> **Step 3. Check Model A divergence ($r = 0$ sharp corner):**
> - From $h = 4.0$ to $2.0\text{ mm}$: $\Delta \sigma = +36.6\%$
> - From $h = 2.0$ to $1.0\text{ mm}$: $\Delta \sigma = +38.4\%$ ($R_A = 76.0 / 53.0 = 1.43 > 1$)
> - From $h = 1.0$ to $0.5\text{ mm}$: $\Delta \sigma = +39.1\%$ ($R_A = 107.0 / 76.0 = 1.41 > 1$)
>
> > [!success] Answer
> > Model B converges monotonically ($R = 0.246$) to $\approx 158\text{ MPa}$, which matches Peterson's $\boxed{K_t \sigma_{\text{nom}} = 158.4\text{ MPa}}$ within $0.4\%$. Model A diverges ($R > 1.4$ at every refinement, climbing $\sim 38\%$ per halving) because $r = 0$ creates a mathematical **re-entrant corner singularity**.

## 5. Boundary condition and contact pitfalls

Boundary conditions are the single most frequent source of silent error in practical FEA. A model with zero warning messages can still misrepresent reality if its supports lock down physical motion that the real machine allows.

![[fea-05-bc-poisson-and-symmetry.webp|540]]
*Left: Clamping all DOFs on a flat end face blocks lateral Poisson contraction and generates artificial transverse stresses $\sigma_y, \sigma_z$, whereas a roller/frictionless support ($u_x = 0$) allows free lateral contraction. Right: Half-symmetry boundary conditions cut element count in half while eliminating rigid-body drift perpendicular to the symmetry plane.*

### 5.1 Over-constraining and Poisson restraint

When a steel bar is pulled in tension along $x$ ($\sigma_x > 0$), it must contract laterally in $y$ and $z$ by Poisson's effect ($\varepsilon_y = \varepsilon_z = -\nu \varepsilon_x$). If you apply a **Fixed Support** ($u_x = u_y = u_z = 0$) across the entire end face of a block or flange, you forbid that lateral contraction at the wall. The solver responds by generating large artificial transverse tensile stresses $\sigma_y$ and $\sigma_z$ across the fixed face, along with a stress singularity at the outer perimeter of the face. The same error occurs in thermal expansion models when a hot pipe or bracket is fixed at both ends without allowing axial or radial growth.

### 5.2 Symmetry and coupling pitfalls

Every unconstrained 3D solid has 6 rigid-body modes (3 translations and 3 rotations). If any mode is unrestrained, $[K]$ is singular ($\det[K] = 0$) and the solver fails with a pivot error. Use a **3-2-1 kinematic constraint** (three non-collinear points fixing 3, 2, and 1 DOFs respectively) for self-equilibrating loads, or enable weak springs only after verifying reaction forces are near zero.

Symmetry planes require zero normal displacement and zero out-of-plane rotations ($u_n = 0, \theta_{t1} = \theta_{t2} = 0$). Only apply symmetry when geometry, material, loads, and constraints are all symmetric. Never use half-symmetry for torsional vibration or buckling analyses that have asymmetric modes.

A rigid spider (`RBE2`) enforces zero relative motion between connected nodes, which artificially stiffens bolted lugs or bearing seats. A distributing coupling (`RBE3`) transfers forces and moments to a face without adding artificial stiffness to the mesh.

> [!tip] Quick fact
> `RBE2` adds infinite local stiffness between connected nodes (useful for modeling a rigid press-fit pin), whereas `RBE3` distributes a remote load as a weighted average without stiffening the underlying mesh.

> [!example] Example 5. Quantifying Artificial Stress from an Over-Constrained Face
> A rectangular AISI 1020 steel bar ($E = 200\text{ GPa}$, $\nu = 0.30$) carries a uniform axial tensile stress $\sigma_x = 150\text{ MPa}$. An analyst applies a fully fixed constraint ($u_x = u_y = u_z = 0$) to the left end face instead of a frictionless roller ($u_x = 0$ only). Compute the artificial transverse stresses $\sigma_y$ and $\sigma_z$ developed near the center of the clamped face and the resulting von Mises stress $\sigma'$ right at the clamped center.
>
> **Basis:** Generalized Hooke's law in 3D with $\varepsilon_y = \varepsilon_z = 0$ imposed by the rigid face constraint, and $\sigma_y = \sigma_z$ by symmetry.
>
> **Step 1. Apply 3D Hooke's law with $\varepsilon_y = 0$ and $\sigma_y = \sigma_z$:**
> $$\varepsilon_y = \frac{1}{E}\left[\sigma_y - \nu(\sigma_x + \sigma_z)\right] = 0 \implies \sigma_y - \nu\sigma_x - \nu\sigma_y = 0$$
> $$\sigma_y(1 - \nu) = \nu \sigma_x \implies \sigma_y = \sigma_z = \frac{\nu}{1 - \nu}\sigma_x$$
>
> **Step 2. Substitute $\nu = 0.30$ and $\sigma_x = 150\text{ MPa}$:**
> $$\sigma_y = \sigma_z = \frac{0.30}{1 - 0.30}(150\text{ MPa}) = \frac{0.30}{0.70}(150\text{ MPa}) = 64.29\text{ MPa}$$
>
> **Step 3. Compute the von Mises stress at the constrained centerline:**
> $$\sigma' = \sqrt{\frac{(\sigma_x - \sigma_y)^2 + (\sigma_y - \sigma_z)^2 + (\sigma_z - \sigma_x)^2}{2}}$$
> $$\sigma' = \sqrt{\frac{(150 - 64.29)^2 + 0 + (64.29 - 150)^2}{2}} = 150 - 64.29 = 85.71\text{ MPa}$$
>
> > [!success] Answer
> > Blocking Poisson contraction generates an artificial transverse tension of $\boxed{\sigma_y = \sigma_z = 64.29\text{ MPa}}$, artificially depressing the centerline von Mises stress to $\boxed{85.71\text{ MPa}}$ (instead of the true $150.0\text{ MPa}$) while triggering a severe shear spike at the outer perimeter of the clamped face.

## 6. Stress linearization and reconciliation with design codes

Suppose a converged FEA model of a pressure vessel nozzle or thick machine housing shows a local surface stress of $245\text{ MPa}$ while the material allowable stress is $S = 160\text{ MPa}$. Does the vessel burst, or is that $245\text{ MPa}$ a localized surface peak that only governs fatigue? Raw 3D FEA contours lump all stress components together. To evaluate code limits, you must decompose the through-thickness stress profile using **stress linearization** *(ASME BPVC Sec. VIII Div. 2, Annex 5.A, p. 585)*.

![[fea-06-stress-linearization-scl.webp|520]]
*Total FEA hoop stress $\sigma(x)$ extracted along a Stress Classification Line (`SCL`) through a 20 mm wall, decomposed into constant membrane stress ($P_m = 141.25\text{ MPa}$), linearly varying bending stress ($P_b = \pm 78.75\text{ MPa}$), and nonlinear surface peak stress ($F = 25.0\text{ MPa}$).*

### 6.1 ASME VIII-2 stress categories and SCL equations

Along a straight **Stress Classification Line (`SCL`)** drawn normal to the wall surfaces across thickness $t$ (from $x = 0$ on the inside surface to $x = t$ on the outside surface), each stress tensor component $\sigma_{ij}(x)$ is decomposed into three parts:

1. **Membrane stress ($\sigma_m$):** The uniform average stress through the thickness, carrying net force:
   $$\sigma_m = \frac{1}{t} \int_0^t \sigma(x)\,dx$$
2. **Bending stress ($\sigma_b$):** The linear variation across the thickness producing the same net bending moment about the mid-plane ($x = t/2$), evaluated at the surface ($x = 0$):
   $$\sigma_{b,\text{in}} = \frac{6}{t^2} \int_0^t \sigma(x)\left(\frac{t}{2} - x\right)dx, \qquad \sigma_{b,\text{out}} = -\sigma_{b,\text{in}}$$
3. **Peak stress ($F$):** The nonlinear remainder at the surface, caused by local notches or thermal skin effects:
   $$F(x) = \sigma(x) - \left[\sigma_m + \sigma_{b,\text{in}}\left(1 - \frac{2x}{t}\right)\right]$$

Under ASME Section VIII, Division 2, **Primary membrane stress ($P_m \le S$)** and **Local membrane plus primary bending ($P_L + P_b \le 1.5S$)** protect against gross plastic collapse, **Primary plus secondary ($P_L + P_b + Q \le 3S$)** protects against cyclic ratcheting, and **Total stress including Peak ($F$)** is reserved strictly for **fatigue** evaluation.

### 6.2 Reconciling elastic FEA with Shigley and Khurmi fatigue design

A critical bridge connects this FEA workflow back to [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]]:
For **static ductile yielding**, a single-element surface peak slightly above $S_y$ does not cause gross plastic yielding across the net section. Evaluate net-section strength via stress linearization or run an elastic-plastic FEA check.

For **high-cycle fatigue**, linear-elastic FEA gives the **full theoretical stress concentration** $\sigma_{\max,\text{FEA}} = K_t \sigma_{\text{nom}}$ (effectively assuming $q = 1.0$). For a sharp fillet in a ductile low-strength steel, using raw $\sigma_{\max,\text{FEA}}$ directly in a Goodman check is overly conservative because real grains experience notch sensitivity $q < 1$ ($K_f = 1 + q(K_t - 1)$). Either recover $K_t = \sigma_{\max,\text{FEA}}/\sigma_{\text{nom}}$ and apply Neuber $q$, or use a stress-gradient fatigue method.

> [!tip] Quick fact
> Linear-elastic FEA predicts $\sigma_{\max} = K_t \sigma_{\text{nom}}$ (equivalent to $q = 1$). Never place a Stress Classification Line (`SCL`) directly through a sharp $90^\circ$ stress singularity; model the real fillet first or place the `SCL` away from the singularity.

> [!example] Example 6. Stress Linearization Along an SCL Through a Vessel Wall
> A converged FEA model extracts hoop stress $\sigma(x)$ at five equally spaced points ($\Delta x = 5.0\text{ mm}$) along a Stress Classification Line (`SCL`) across a $t = 20.0\text{ mm}$ nozzle wall from the inside surface ($x = 0$) to the outside surface ($x = 20\text{ mm}$):
> $\sigma(0) = 245\text{ MPa}$, $\sigma(5) = 165\text{ MPa}$, $\sigma(10) = 125\text{ MPa}$, $\sigma(15) = 105\text{ MPa}$, $\sigma(20) = 95\text{ MPa}$.
> Using the trapezoidal rule, compute the membrane stress $\sigma_m$, the bending stress $\sigma_{b,\text{in}}$ at the inside surface, the linearized stress $\sigma_m + \sigma_{b,\text{in}}$, and the nonlinear peak stress $F$ at $x = 0$. If the allowable stress is $S = 160\text{ MPa}$, check $P_m \le S$ and $P_L + P_b \le 1.5S$.
>
> **Basis:** ASME VIII-2 Annex 5.A stress linearization using trapezoidal integration over $n = 4$ intervals of $\Delta x = 5.0\text{ mm}$.
>
> **Step 1. Compute membrane stress $\sigma_m$:**
> $$\int_0^{20} \sigma(x)\,dx \approx 5.0\left[\frac{245}{2} + 165 + 125 + 105 + \frac{95}{2}\right] = 5.0(565.0) = 2825.0\text{ MPa}\cdot\text{mm}$$
> $$\sigma_m = \frac{2825.0}{20.0} = 141.25\text{ MPa}$$
>
> **Step 2. Compute bending stress $\sigma_{b,\text{in}}$ at the inside surface ($x = 0$):**
> Evaluate $g(x) = \sigma(x)(t/2 - x) = \sigma(x)(10 - x)$ at each station:
> - $x = 0$: $245(10 - 0) = +2450\text{ MPa}\cdot\text{mm}$
> - $x = 5$: $165(10 - 5) = +825\text{ MPa}\cdot\text{mm}$
> - $x = 10$: $125(10 - 10) = 0$
> - $x = 15$: $105(10 - 15) = -525\text{ MPa}\cdot\text{mm}$
> - $x = 20$: $95(10 - 20) = -950\text{ MPa}\cdot\text{mm}$
>
> $$\int_0^{20} \sigma(x)(10 - x)\,dx \approx 5.0\left[\frac{2450}{2} + 825 + 0 - 525 + \frac{-950}{2}\right] = 5.0(1050.0) = 5250.0\text{ MPa}\cdot\text{mm}^2$$
> $$\sigma_{b,\text{in}} = \frac{6}{(20.0)^2}(5250.0) = 78.75\text{ MPa}$$
>
> **Step 3. Compute linearized stress and nonlinear peak stress $F$ at $x = 0$:**
> $$\sigma_{\text{lin,in}} = \sigma_m + \sigma_{b,\text{in}} = 141.25 + 78.75 = 220.00\text{ MPa}$$
> $$F_{\text{in}} = \sigma(0) - \sigma_{\text{lin,in}} = 245.00 - 220.00 = 25.00\text{ MPa}$$
>
> **Step 4. Check ASME VIII-2 primary limits ($S = 160\text{ MPa}$, $1.5S = 240\text{ MPa}$):**
> - Membrane check: $P_m = 141.25\text{ MPa} \le 160\text{ MPa}$ (**PASS**).
> - Membrane plus bending check: $P_L + P_b = 220.00\text{ MPa} \le 240\text{ MPa}$ (**PASS**).
>
> > [!success] Answer
> > $\boxed{\sigma_m = 141.25\text{ MPa}}$, $\boxed{\sigma_{b,\text{in}} = 78.75\text{ MPa}}$, $\boxed{\sigma_{\text{lin,in}} = 220.00\text{ MPa}}$, and $\boxed{F_{\text{in}} = 25.00\text{ MPa}}$. Even though the raw surface stress ($245\text{ MPa}$) exceeds $1.5S = 240\text{ MPa}$, both static collapse checks pass once the $25.0\text{ MPa}$ peak stress $F$ is separated for fatigue evaluation.

## 7. Self-checks

> [!question]- 1. Why does a single-layer mesh of fully integrated linear brick elements (`Hex8`) underpredict both deflection and bending stress in a cantilever beam?
> > [!success]- Answer
> > Straight-edged linear brick elements cannot curve into a circular bending arc. Forcing them to bend introduces artificial parasitic shear strain (**shear locking**), which absorbs part of the external work and makes the element behave far stiffer than the real beam. Using quadratic elements (`Hex20`, `Tet10`) or multiple layers through the thickness eliminates this error.

> [!question]- 2. An analyst runs two meshes ($h_2 = 2\text{ mm}$ giving $180\text{ MPa}$, and $h_1 = 1\text{ mm}$ giving $189\text{ MPa}$) and stops because the difference is $5\%$. Why is two-mesh checking insufficient?
> > [!success]- Answer
> > Two meshes show sensitivity to element size, not convergence. Without a third mesh ($h_3$), you cannot verify that successive differences are shrinking monotonically ($0 < R < 1$) or measure the observed order of accuracy $p$, so a diverging singularity could still be hiding behind a small two-step jump.

> [!question]- 3. When you halve the element size at a stepped shaft shoulder three times, the peak von Mises stress jumps from 160 MPa to 220 MPa to 305 MPa. Should you refine the mesh one more time?
> > [!success]- Answer
> > No. The difference grows from $+60\text{ MPa}$ to $+85\text{ MPa}$ ($R = 1.42 > 1$), which is the signature of a **stress singularity** (most likely a zero-radius sharp re-entrant corner in the CAD model). Further refinement will only drive the stress higher; add the physical manufacturing fillet radius before refining.

> [!question]- 4. A designer uses a half-symmetry FEA model of a shaft to compute its first torsional natural frequency and buckling modes. What is wrong with this approach?
> > [!success]- Answer
> > Symmetry boundary conditions forbid any deformation that crosses or twists out of the symmetry plane. Buckling and vibration modes are frequently antisymmetric or torsional, so imposing symmetry artificially suppresses the true lowest-energy failure modes and overpredicts stability.

> [!question]- 5. Why does a fully fixed constraint ($u_x = u_y = u_z = 0$) on the end face of a tension bar produce artificial stresses along the constrained perimeter?
> > [!success]- Answer
> > Under axial tension, Poisson's effect requires the bar to contract laterally ($\varepsilon_y = \varepsilon_z = -\nu \varepsilon_x$). Clamping all three translations prevents that lateral contraction at the wall, inducing artificial transverse stresses ($\sigma_y = \sigma_z = \frac{\nu}{1-\nu}\sigma_x$ at the center) and a sharp stress discontinuity around the outer edge.

> [!question]- 6. A converged linear-elastic FEA run predicts a peak von Mises stress of $280\text{ MPa}$ at a mild-steel shoulder fillet ($K_t = 2.0$, $q = 0.75$). Why is plugging $280\text{ MPa}$ directly into a Modified Goodman fatigue check overly conservative?
> > [!success]- Answer
> > Linear-elastic FEA computes the full geometric peak $K_t \sigma_{\text{nom}}$ (implicitly assuming notch sensitivity $q = 1.0$). For a mild steel with $q = 0.75$, the actual fatigue concentration factor is $K_f = 1 + 0.75(2.0 - 1) = 1.75$, corresponding to an effective fatigue stress of $245\text{ MPa}$ rather than $280\text{ MPa}$.

## Board-Exam Solving Guide (Under 3 Minutes)

| Problem pattern | Cue in the problem stem | Fast equation / move | Primary trap to avoid |
|---|---|---|---|
| **1. Pre-FEA hand sanity check** | Stepped shaft, beam, or plate with $M, T, F$ and $K_t, K_{ts}$ | Compute $\sigma_{\text{nom}}$ on smaller section, scale by $K_t, K_{ts}$, and form $\sigma'_{\text{local}} = \sqrt{\sigma_{\max}^2 + 3\tau_{\max}^2}$ | Confusing nominal $\sigma'_{\text{nom}}$ with concentrated $\sigma'_{\text{local}}$ |
| **2. Element locking / quality** | `Tet4`, `Hex8`, `Hex8R`, $\nu \to 0.5$, Jacobian, or aspect ratio | Check $\delta_{\text{exact}}$ vs. FEA: too stiff = shear/volumetric locking; too soft = hourglassing | Using `Tet4` or 1-layer `Hex8` in bending |
| **3. 3-mesh convergence & GCI** | Coarse/medium/fine stresses $\phi_3, \phi_2, \phi_1$ with refinement ratio $r$ | Check $R = \frac{\phi_1 - \phi_2}{\phi_2 - \phi_3}$; find $p = \frac{\ln\|\varepsilon_{32}/\varepsilon_{21}\|}{\ln r}$, $\phi_{\text{ext}}$, and $\text{GCI} = \frac{1.25 e_a}{r^p - 1}$ | Using $F_s = 1.25$ on only 2 meshes (2 meshes require $F_s = 3.0$) |
| **4. Singularity diagnosis** | Stress keeps rising as $h \to 0$ at $r = 0$ corner, point load, or fixed edge | Check $R > 1$; verify if $r = 0$ or point load exists; add real fillet or distribute load | Reporting raw singular nodal peak stress as a physical failure |
| **5. SCL stress linearization** | Wall stress $\sigma(x)$ at stations $x = 0 \dots t$ | Integrate $\sigma_m = \frac{1}{t}\int \sigma\,dx$, $\sigma_b = \frac{6}{t^2}\int \sigma(\frac{t}{2}-x)dx$, and $F = \sigma(0) - (\sigma_m + \sigma_b)$ | Counting peak stress $F$ against static collapse limits ($P_m, P_L+P_b$) |

## Appendix A. Formula sheet

### FEA equilibrium and GCI

| Quantity | Formula | Notes |
|---|---|---|
| Global equilibrium | $[K]\{u\} = \{F\}$ | Solve displacements $\{u\}$ first |
| Strain & stress recovery | $\{\varepsilon\} = [B]\{u_e\},\;\; \{\sigma\} = [D][B]\{u_e\}$ | Most accurate at Gauss points |
| Refinement ratio | $r_{21} = \dfrac{h_2}{h_1},\;\; r_{32} = \dfrac{h_3}{h_2}$ | Target $r \ge 1.3$ |
| Convergence ratio | $R = \dfrac{\phi_1 - \phi_2}{\phi_2 - \phi_3}$ | $0 < R < 1$: monotonic; $R > 1$: divergent |
| Observed order ($r_{21}=r_{32}=r$) | $p = \dfrac{\ln\|\varepsilon_{32}/\varepsilon_{21}\|}{\ln r}$ | $\varepsilon_{21} = \phi_1 - \phi_2$, $\varepsilon_{32} = \phi_2 - \phi_3$ |
| Richardson extrapolation | $\phi_{\text{ext}}^{21} = \dfrac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1}$ | Continuum limit estimate ($h \to 0$) |
| Grid Convergence Index | $\text{GCI}_{\text{fine}}^{21} = \dfrac{F_s \, e_a^{21}}{r_{21}^p - 1} \times 100\%$ | $e_a^{21} = \frac{\|\phi_1 - \phi_2\|}{\|\phi_1\|}$; $F_s = 1.25$ (3+ meshes), $3.0$ (2 meshes) |

### Boundary restraint and ASME VIII-2 stress linearization

| Quantity | Formula | Notes |
|---|---|---|
| Clamped face Poisson stress | $\sigma_y = \sigma_z = \dfrac{\nu}{1 - \nu}\sigma_x$ | When $\varepsilon_y = \varepsilon_z = 0$ on end face |
| Membrane stress (SCL) | $\sigma_m = \dfrac{1}{t}\int_0^t \sigma(x)\,dx$ | Limit: $P_m \le S$ |
| Bending stress at $x = 0$ (SCL) | $\sigma_{b,\text{in}} = \dfrac{6}{t^2}\int_0^t \sigma(x)\left(\dfrac{t}{2} - x\right)dx$ | Limit: $P_L + P_b \le 1.5S$ |
| Nonlinear peak stress (SCL) | $F_{\text{in}} = \sigma(0) - (\sigma_m + \sigma_{b,\text{in}})$ | Evaluated for fatigue only |

## Appendix B. Board traps

1. **Trusting colorful contour plots without a hand check.** Always compute nominal stress and expected $K_t \sigma_{\text{nom}}$ first to catch unit mismatches and missing loads.
2. **Using linear `Tet4` elements in bending.** `Tet4` is constant-strain and grossly over-stiff in bending; use `Tet10` or `Hex20`.
3. **Meshing thin walls with one layer of `Hex8` elements.** Full-integration `Hex8` suffers shear locking; reduced-integration `Hex8R` suffers hourglassing without stabilization.
4. **Checking only averaged nodal stresses.** Element-to-element unaveraged stress jumps reveal coarse-mesh discretization error that smoothing hides.
5. **Stopping after two meshes.** Two meshes cannot measure observed order $p$ or prove monotonic convergence ($0 < R < 1$).
6. **Extrapolating a singularity.** Never apply Richardson extrapolation when $R > 1$ or when the peak sits at a sharp $r = 0$ corner or point load.
7. **Confusing a singularity with a physical fillet.** Modeling the real manufacturing fillet radius converts $\sigma \to \infty$ into a convergent $K_t \sigma_{\text{nom}}$.
8. **Clamping entire flat faces in tension or thermal runs.** Fixed supports block Poisson contraction and thermal expansion and induce artificial triaxial stresses.
9. **Using symmetry in buckling or modal runs.** Symmetry constraints suppress antisymmetric and torsional modes.
10. **Applying `RBE2` when `RBE3` is intended.** `RBE2` makes the connected face infinitely rigid; `RBE3` distributes loads without adding stiffness.
11. **Plugging raw elastic FEA peaks directly into static collapse or fatigue.** Static collapse checks require linearized $P_m$ and $P_L + P_b$, while ductile fatigue requires scaling down by notch sensitivity $q$ ($K_f < K_t$).
12. **Placing an SCL through a singularity.** Linearizing across a zero-radius corner corrupts the bending and peak stress integrals.

## Appendix C. Source index

### Authoritative engineering references

| Reference | Chapters / sections | Covered in this pack |
|---|---|---|
| Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.) | Ch. 19 (*Finite-Element Analysis*, Sec. 19-1 to 19-7) | Sections 1, 2, 4, 5; Example 1 |
| Cook, Malkus, Plesha & Witt, *Concepts and Applications of Finite Element Analysis* (4th ed.) | Ch. 3, Ch. 6 (Gauss quadrature, locking, hourglassing), Ch. 9 | Sections 1, 2, 4; Example 2 |
| Logan, *A First Course in the Finite Element Method* (6th ed.) | Ch. 6, Ch. 7, Ch. 11 (stiffness assembly, BCs, 3D elements) | Sections 1, 2, 5; Example 5 |
| ASME V&V 10-2006/2019 & Roache (1998) | Verification vs. Validation, Richardson extrapolation, GCI ($F_s = 1.25$) | Sections 1, 3; Example 3 |
| ASME BPVC Section VIII, Division 2 | Part 5 & Annex 5.A (Stress classification and SCL linearization) | Section 6; Example 6 |

### Figure Manifest (`.webp` assets)

| File | Section | Content / data basis |
|---|---|---|
| `fea-01-vv-workflow-and-gauss.webp` | Section 1 | ASME V&V 10 loop with hand-check link and 2x2 Gauss quadrature integration vs. nodal extrapolation |
| `fea-02-elements-and-locking.webp` | Section 2 | Linear `Tet4` chord error vs. quadratic `Tet10` fillet tracking; `Hex8` shear locking vs. `Hex8R` hourglassing |
| `fea-03-mesh-convergence-gci.webp` | Section 3 | Example 3 three-mesh convergence curve ($h = 4, 2, 1\text{ mm}$), Richardson asymptote ($214.0\text{ MPa}$), and $\pm 1.65\%$ GCI band |
| `fea-04-singularity-vs-fillet.webp` | Section 4 | Example 4 divergence of a sharp $90^\circ$ corner vs. convergence of a $r = 5\text{ mm}$ fillet toward $K_t \sigma_{\text{nom}} = 158.4\text{ MPa}$ |
| `fea-05-bc-poisson-and-symmetry.webp` | Section 5 | Over-constrained fixed face blocking Poisson contraction vs. roller support, plus half-symmetry plate model |
| `fea-06-stress-linearization-scl.webp` | Section 6 | Example 6 hoop stress $\sigma(x)$ along a 20 mm SCL decomposed into membrane $P_m$, bending $P_b$, and peak $F$ |
