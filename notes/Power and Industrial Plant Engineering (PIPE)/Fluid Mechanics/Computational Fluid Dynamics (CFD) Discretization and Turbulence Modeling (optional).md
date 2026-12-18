---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Fluid flow & energy equations"
subtopic:
  - "Drag, lift & compressible flow"
concepts:
  - Conservative scalar transport equation and Gauss divergence theorem in FVM
  - Elliptic, parabolic, and hyperbolic flow regimes in CFD
  - Finite Volume Method (FVM) vs Finite Difference (FDM) and Finite Element (FEM)
  - Convection-diffusion discretization, cell Peclet number, and boundedness
  - Central differencing (CDS), First-Order Upwind (FUD), Hybrid, Power-law, QUICK, and TVD limiters
  - Numerical (false) diffusion and the Scarborough criterion
  - Pressure-velocity coupling, checkerboard decoupling, staggered grids, and Rhie-Chow interpolation
  - SIMPLE, SIMPLER, SIMPLEC, and PISO algorithms with under-relaxation
  - Unsteady time stepping, convective CFL condition, and diffusive stability limit
  - Turbulent energy cascade, Kolmogorov microscales, and DNS grid scaling
  - Reynolds decomposition, RANS equations, Reynolds stress tensor, and the Boussinesq hypothesis
  - Turbulence modeling hierarchy: Mixing Length, Spalart-Allmaras, k-epsilon, k-omega, Menter SST, RSM, LES, DES, and DNS
  - Universal law of the wall (viscous sublayer, buffer layer, log-law) and y+ first-cell height sizing
  - Mesh quality metrics, boundary conditions, iterative vs grid convergence, and ASME V&V 20 Grid Convergence Index (GCI)
sources:
  - "Versteeg, H. K., and Malalasekera, W., An Introduction to Computational Fluid Dynamics: The Finite Volume Method, 2nd ed. (Pearson Prentice Hall, 2007), Ch. 2-6, 8, 10"
  - "Ferziger, J. H., Peric, M., and Street, R. L., Computational Methods for Fluid Dynamics, 4th ed. (Springer, 2020), Ch. 1-4, 7, 9"
  - "Patankar, S. V., Numerical Heat Transfer and Fluid Flow (Hemisphere/CRC Press, 1980), Ch. 4-6"
  - "Pope, S. B., Turbulent Flows (Cambridge University Press, 2000), Ch. 4-7, 10-13"
  - "Wilcox, D. C., Turbulence Modeling for CFD, 3rd ed. (DCW Industries, 2006), Ch. 2-4"
  - "ASME V&V 20-2009, Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer (Roache Grid Convergence Index)"
status: unread
board-subject: PIPE
tags:
  - cfd
  - finite-volume-method
  - turbulence-modeling
  - rans
  - y-plus
  - grid-convergence-index
  - optional-reading
needs:
  - "[[External Flow, Boundary Layers, Drag and Lift]]"
  - "[[Fourier analysis, PDEs & numerical methods]]"
---

# Computational Fluid Dynamics (CFD) Discretization and Turbulence Modeling (optional)

> [!abstract] Overview
> - **Section 1 (Conservation laws and the Finite Volume Method):** conservative scalar transport, PDE flow regimes, why CFD codes prefer FVM over FDM, and exact cell-by-cell flux balance (Worked Example 1).
> - **Section 2 (Convection-diffusion schemes and numerical diffusion):** convective flux vs. diffusive conductance, cell Peclet number, boundedness failure of central differencing above $\mathrm{Pe} = 2$, upwind false diffusion, and higher-order bounded schemes (Worked Example 2).
> - **Section 3 (Pressure-velocity coupling and time stepping):** checkerboard pressure decoupling, staggered grids vs. Rhie-Chow interpolation, the SIMPLE family and PISO, under-relaxation, and explicit convective CFL vs. diffusive step limits (Worked Example 3).
> - **Section 4 (Turbulence physics, Reynolds decomposition, and closure):** the Kolmogorov energy cascade, microscale scaling, DNS cell-count explosion, RANS equations, Reynolds stresses, and the Boussinesq eddy-viscosity hypothesis (Worked Example 4).
> - **Section 5 (Turbulence modeling hierarchy):** zero-equation mixing length, Spalart-Allmaras, standard/RNG/Realizable $k$-$\varepsilon$, Wilcox $k$-$\omega$, Menter $k$-$\omega$ SST, RSM, LES Smagorinsky subgrid modeling, DES, and DNS (Worked Example 5).
> - **Section 6 (Near-wall treatment and $y^+$ mesh sizing):** friction velocity $u_\tau$, viscous sublayer, buffer layer, log-law region, wall functions vs. wall-resolved inflation layers, and prism-layer height calculations (Worked Example 6).
> - **Section 7 (Mesh quality, convergence, and V&V):** mesh metrics, boundary condition placement, residual decay vs. quantity-of-interest monitors, and three-grid ASME V&V 20 Richardson extrapolation with Grid Convergence Index (Worked Example 7).
> - **Practice and reference tools:** 7 folded self-checks (Section 8), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure inventory).

**Sources.** Finite-volume discretization, convection-diffusion schemes, and SIMPLE pressure-velocity coupling follow Versteeg and Malalasekera, *An Introduction to Computational Fluid Dynamics: The Finite Volume Method*, 2nd ed. (2007), cited as *(Versteeg & Malalasekera, Ch. N)*, alongside Patankar, *Numerical Heat Transfer and Fluid Flow* (1980), and Ferziger, Peric, and Street, *Computational Methods for Fluid Dynamics*, 4th ed. (2020). Turbulence scales, Reynolds averaging, law of the wall, and two-equation / LES closures follow Pope, *Turbulent Flows* (2000), and Wilcox, *Turbulence Modeling for CFD*, 3rd ed. (2006). Solution verification and Grid Convergence Index (GCI) procedures follow ASME V&V 20-2009 and Roache (1994, 1998).

**How to read this pack.** This is an optional advanced fluid-mechanics topic outside the core Philippine ME board curriculum, built for engineers moving from analytical pipe and boundary-layer formulas into industrial CFD codes (ANSYS Fluent, OpenFOAM, STAR-CCM+). Sections 1 to 3 cover numerical discretization of the governing PDEs. Sections 4 to 6 cover turbulence physics, RANS/LES models, and near-wall $y^+$ meshing. Section 7 ties the solver to mesh quality and quantitative verification. Work through all 7 worked examples with a calculator; the Solving Guide before Appendix A condenses the recurring numerical setups into five calculator-ready patterns.

**Assumed background.** The incompressible Navier-Stokes equations, Reynolds number, Prandtl boundary layers, flat-plate skin friction $C_{f,x}$, friction velocity $u_*$, and flow separation from [[External Flow, Boundary Layers, Drag and Lift]]; PDE classification (elliptic, parabolic, hyperbolic), finite-difference stencils, Gauss-Seidel iteration, Thomas tridiagonal solves, FTCS/Crank-Nicolson stability, and the CFL condition from [[Fourier analysis, PDEs & numerical methods]].

**Property basis.** Standard air at $20^\circ\text{C}$ uses $\rho = 1.2\text{ kg/m}^3$, $\mu = 1.8 \times 10^{-5}\text{ Pa}\cdot\text{s}$, and $\nu = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$ (same basis as [[External Flow, Boundary Layers, Drag and Lift]]). Water uses $\rho = 1000\text{ kg/m}^3$ unless stated otherwise. Friction velocity is written $u_\tau = \sqrt{\tau_w / \rho}$ throughout CFD literature and is identical to $u_*$ in [[External Flow, Boundary Layers, Drag and Lift]].

## 1. Conservation laws, PDE behavior, and why CFD uses the Finite Volume Method

### 1.1 The general conservative transport equation

In [[External Flow, Boundary Layers, Drag and Lift]] (Section 1.1), the incompressible Navier-Stokes equations were written in differential form for velocity components $(u, v, w)$. Closed-form solutions exist only when the nonlinear convective term $(\mathbf{V} \cdot \nabla)\mathbf{V}$ vanishes, as in Couette or Hagen-Poiseuille flow. For real engineering geometries such as centrifugal pump volutes, heat-exchanger headers, duct elbows, or turbine blades, the geometry is irregular and the nonlinear convection term dominates. Computational Fluid Dynamics (CFD) replaces the continuous PDEs with algebraic equations solved at thousands or millions of discrete cells *(Versteeg & Malalasekera, Ch. 2, pp. 9–38)*.

Every conservation law in fluid mechanics (mass, $x$/$y$/$z$ momentum, thermal energy, species mass fraction, turbulent kinetic energy $k$, dissipation rate $\varepsilon$) shares one mathematical form called the **general scalar transport equation**:

$$\frac{\partial (\rho \phi)}{\partial t} + \nabla \cdot (\rho \phi \mathbf{V}) = \nabla \cdot (\Gamma \nabla \phi) + S_\phi$$

Here $\phi$ is any transported intensive property per unit mass, $\Gamma$ is its diffusion coefficient, and $S_\phi$ is its volumetric source term. With $\phi = 1$, $\Gamma = 0$, and $S_\phi = 0$ it reduces to continuity. Taking $\phi = u$, $\Gamma = \mu$, and $S_u = -\partial p/\partial x + \rho g_x$ yields $x$-momentum, while $\phi = T$, $\Gamma = k_{\text{th}}/c_p$, and $S_T = \dot{q}/c_p$ gives the constant-$c_p$ energy equation *(Versteeg & Malalasekera, Ch. 2, pp. 9–38)*.

> [!info] Conservative (divergence) form
> A PDE is in **conservative form** when the spatial transport terms appear inside a single divergence operator, $\nabla \cdot \mathbf{J}$, where $\mathbf{J} = \rho \phi \mathbf{V} - \Gamma \nabla \phi$ is the total (convective plus diffusive) flux vector.
>
> Discretizing the conservative form guarantees that total mass, momentum, and energy are preserved across every internal cell boundary, even on coarse or stretched meshes and across shock waves.
>
> *(Ferziger, Peric & Street, Ch. 1)*

### 1.2 Physical meaning of elliptic, parabolic, and hyperbolic flow regimes

In [[Fourier analysis, PDEs & numerical methods]] (Section 3.1), second-order PDEs were classified into elliptic, parabolic, and hyperbolic types by their discriminant. In CFD, that mathematical class dictates how disturbances travel and which boundary conditions make the problem well-posed *(Versteeg & Malalasekera, Ch. 2, pp. 9–38)*:

| Regime | Fluid-mechanics example | Signal propagation | Required boundary conditions |
|---|---|---|---|
| **Elliptic** | Steady subsonic viscous flow, incompressible pressure-Poisson equation | All directions (downstream disturbances affect upstream flow) | Boundary values or fluxes on the **entire closed boundary** |
| **Parabolic** | Unsteady heat/momentum diffusion, steady high-$\mathrm{Re}$ attached boundary layers | One-way marching in time $t$ or main flow direction $x$ | Initial condition plus side boundary conditions; no downstream boundary needed |
| **Hyperbolic** | Steady supersonic inviscid flow ($\mathrm{Ma} > 1$), acoustic waves | Finite wave speed along characteristic cones (Mach cone) | Upstream / initial data only; downstream disturbances cannot travel upstream |

> [!tip] Quick fact
> Steady incompressible Navier-Stokes flow is **elliptic** in space, so you must specify conditions on every face of the domain (inlet, outlet, walls, symmetry). Unsteady incompressible flow is **parabolic** in time for momentum and **elliptic** in space for pressure at every time step.

### 1.3 Why commercial CFD uses the Finite Volume Method (FVM)

Three spatial discretization families dominate engineering simulation:

- **Finite Difference Method (FDM):** replaces derivatives at grid points with Taylor-series differences, as in the 5-point Laplace stencil of [[Fourier analysis, PDEs & numerical methods]] (Section 7.1). It is easy to code on structured Cartesian grids, but awkward on curved or unstructured industrial geometries and does not automatically guarantee integral flux conservation on stretched meshes.
- **Finite Element Method (FEM):** multiplies the PDE by weighting functions and integrates over elements (standard in structural mechanics). Achieving strict local mass conservation in high-$\mathrm{Re}$ advection requires specialized stabilized formulations.
- **Finite Volume Method (FVM):** divides the fluid domain into non-overlapping **control volumes (cells)** and integrates the conservative transport equation over each cell volume $V_P$.

Applying **Gauss's divergence theorem** converts the volume integral of the flux divergence into a sum of fluxes crossing the cell faces $f$:

$$\int_{V_P} \frac{\partial (\rho \phi)}{\partial t}\, dV + \sum_{f} \left(\rho \phi \mathbf{V} - \Gamma \nabla \phi\right)_f \cdot \mathbf{A}_f = \int_{V_P} S_\phi\, dV$$

where $\mathbf{A}_f$ is the outward-pointing face area vector. Because face $e$ between cell $P$ and neighbor cell $E$ is shared with opposite outward normals ($\mathbf{A}_{e,P} = -\mathbf{A}_{e,E}$), the numerical flux leaving cell $P$ through face $e$ enters cell $E$ with the exact same magnitude and opposite sign. Summing the discrete equations over all cells causes every internal face flux to cancel identically; only boundary fluxes and interior sources remain. **Exact global conservation holds for any cell count and any polyhedral mesh shape** *(Versteeg & Malalasekera, Ch. 4, pp. 115–132; Patankar, Ch. 4)*.

![[cfd-01-fvm-control-volume.webp|480]]
*2D finite volume cell $P$ with neighbors $W, E, S, N$ and shared internal face $e$. Flux $J_e$ leaving cell $P$ enters cell $E$ with opposite sign. This guarantees exact discrete conservation across the mesh.*

> [!tip] Quick fact
> FVM enforces conservation on **every single cell** and on the **entire domain simultaneously**, regardless of how coarse the mesh is. A coarse FVM mesh can be inaccurate in local gradients, but once converged it does not create or destroy mass or energy internally.

> [!example] Worked Example 1. 1D Finite Volume steady diffusion with uniform heat generation *(Adapted from Versteeg & Malalasekera, Ch. 4, Sec. 4.3, p. 118)*
> A metal rod of length $L = 0.5\text{ m}$, cross-sectional area $A = 0.01\text{ m}^2$, and thermal conductivity $k = 200\text{ W/(m}\cdot\text{K)}$ carries uniform internal heat generation $\dot{q} = 400{,}000\text{ W/m}^3$. Its ends are held at $T_A = 100^\circ\text{C}$ ($x = 0$) and $T_B = 200^\circ\text{C}$ ($x = L$). Discretize the rod into $N = 5$ uniform finite-volume cells ($\Delta x = 0.1\text{ m}$).
> (a) Assemble the discretized FVM linear system $a_P T_P = a_W T_W + a_E T_E + S_u$.
> (b) Solve for the five cell-center temperatures and compare them with the exact analytical solution.
> (c) Verify exact global energy conservation from the boundary fluxes.
>
> **Basis.** Steady 1D conduction with uniform source: $\frac{d}{dx}\left(k\frac{dT}{dx}\right) + \dot{q} = 0$. Uniform cells of width $\Delta x = 0.1\text{ m}$ with cell centers at $x_i = 0.05, 0.15, 0.25, 0.35, 0.45\text{ m}$. At end cells, the distance from cell center to boundary wall is $\Delta x / 2 = 0.05\text{ m}$ and the boundary conductance is $2kA/\Delta x$.
>
> **Step 1: Compute diffusive conductance and cell source.**
> $$D_A = \frac{kA}{\Delta x} = \frac{(200\text{ W/(m}\cdot\text{K)})(0.01\text{ m}^2)}{0.1\text{ m}} = 20.0\text{ W/K}$$
> $$S_{\text{cell}} = \dot{q}\,A\,\Delta x = (400{,}000\text{ W/m}^3)(0.01\text{ m}^2)(0.1\text{ m}) = 400.0\text{ W}$$
>
> **Step 2: Write the five cell balance equations.**
> - Cell 1 (left boundary at $\Delta x/2$, conductance $2D_A = 40\text{ W/K}$):
> $$(D_A + 2D_A)T_1 - D_A T_2 = 2D_A T_A + S_{\text{cell}} \implies 60 T_1 - 20 T_2 = 40(100) + 400 = 4400$$
> - Interior cells $i = 2, 3, 4$:
> $$-20 T_{i-1} + 40 T_i - 20 T_{i+1} = 400$$
> - Cell 5 (right boundary at $\Delta x/2$, conductance $2D_A = 40\text{ W/K}$):
> $$-20 T_4 + 60 T_5 = 40(200) + 400 = 8400$$
>
> **Step 3: Solve the tridiagonal system and compare with exact analytical values.**
> Solving via the Thomas algorithm (from [[Fourier analysis, PDEs & numerical methods]], Section 5.3) gives exact cell-center temperatures:
> - $T_1 = 135.0^\circ\text{C}$, $T_2 = 185.0^\circ\text{C}$, $T_3 = 215.0^\circ\text{C}$, $T_4 = 225.0^\circ\text{C}$, $T_5 = 215.0^\circ\text{C}$.
>
> The exact analytical profile is $T(x) = T_A + \left(\frac{T_B - T_A}{L} + \frac{\dot{q}L}{2k}\right)x - \frac{\dot{q}}{2k}x^2 = 100 + 700x - 1000x^2$. Evaluated at the five cell centers, this gives $132.5, 182.5, 212.5, 222.5, 212.5^\circ\text{C}$ (every FVM node is $+2.5^\circ\text{C}$ above exact because the linear half-cell boundary approximation slightly under-predicts the curved wall slope).
>
> **Step 4: Verify global energy conservation.**
> - Heat entering from left wall ($x = 0$):
> $$q_{\text{in,left}} = 2D_A (T_A - T_1) = (40\text{ W/K})(100 - 135)\text{ K} = -1400\text{ W}$$
> (Heat leaves the rod through the $100^\circ\text{C}$ left end because internal generation pushes $T_1$ above $100^\circ\text{C}$.)
> - Heat leaving through right wall ($x = L$):
> $$q_{\text{out,right}} = 2D_A (T_5 - T_B) = (40\text{ W/K})(215 - 200)\text{ K} = +600\text{ W}$$
> - Total heat generated in 5 cells:
> $$q_{\text{gen}} = 5 \times 400\text{ W} = 2000\text{ W}$$
> - Balance check: $q_{\text{in,left}} + q_{\text{gen}} - q_{\text{out,right}} = -1400 + 2000 - 600 = 0\text{ W}$.
>
> > [!success] Answer
> > (b) $T_1 = 135.0^\circ\text{C}$, $T_2 = 185.0^\circ\text{C}$, $T_3 = 215.0^\circ\text{C}$, $T_4 = 225.0^\circ\text{C}$, $T_5 = 215.0^\circ\text{C}$ (each $+2.5^\circ\text{C}$ above the exact quadratic profile). (c) Total generation $2000\text{ W}$ equals total boundary heat rejection ($1400\text{ W}$ left plus $600\text{ W}$ right) to zero residual.

## 2. Convection-diffusion discretization: Peclet number, upwinding, and numerical diffusion

### 2.1 The 1D convection-diffusion balance and cell Peclet number

Pure diffusion (Section 1) spreads a property equally in all directions, so linear interpolation (central differencing) at cell faces is physically faithful. Real fluid flows also **convect** properties downstream with velocity $u$. Integrating the steady, source-free 1D convection-diffusion equation $\frac{d}{dx}(\rho u \phi) = \frac{d}{dx}\left(\Gamma \frac{d\phi}{dx}\right)$ over cell $P$ gives:

$$F_e \phi_e - F_w \phi_w = D_e (\phi_E - \phi_P) - D_w (\phi_P - \phi_W)$$

where the **convective mass flux per unit area** is $F = \rho u$ (units $\text{kg/(m}^2\cdot\text{s)}$) and the **diffusive conductance** is $D = \Gamma / \Delta x$ (same units). Their ratio is the dimensionless **cell Peclet number** *(Patankar, Ch. 5; Versteeg & Malalasekera, Ch. 5, p. 134)*:

$$\mathrm{Pe} = \frac{F}{D} = \frac{\rho u \Delta x}{\Gamma}$$

> [!info] Cell Peclet number ($\mathrm{Pe}$)
> The **cell Peclet number** measures the relative strength of convection to diffusion across a single grid cell of width $\Delta x$.
>
> When $|\mathrm{Pe}| \ll 1$, diffusion dominates and information spreads nearly symmetrically. When $|\mathrm{Pe}| \gg 1$, convection dominates and conditions at cell $P$ are governed almost entirely by upstream fluid.
>
> Formula: $\mathrm{Pe} = \dfrac{\rho u \Delta x}{\Gamma} = \dfrac{F}{D}$
>
> Units: dimensionless
>
> *(Versteeg & Malalasekera, Ch. 5, p. 134)*

### 2.2 Central Differencing (CDS) and why it fails above $\mathrm{Pe} = 2$

Evaluating face values by linear interpolation, $\phi_e = (\phi_P + \phi_E)/2$ and $\phi_w = (\phi_W + \phi_P)/2$, produces the **Central Differencing Scheme (CDS)**. On a uniform grid with constant $F$ and $D$, the interior cell equation $a_P \phi_P = a_W \phi_W + a_E \phi_E$ has neighbor coefficients:

$$a_W = D + \frac{F}{2}, \qquad a_E = D - \frac{F}{2}, \qquad a_P = a_W + a_E = 2D$$

CDS is **second-order accurate** ($O(\Delta x^2)$), so it has low truncation error on fine meshes. However, examine $a_E = D(1 - \mathrm{Pe}/2)$ when $u > 0$: as soon as **$\mathrm{Pe} > 2$**, the coefficient **$a_E$ turns negative**.

A negative neighbor coefficient violates **boundedness** (and the **Scarborough criterion** for iterative convergence, $\sum |a_{nb}| / |a_P| \le 1$ with strict inequality at one or more cells). Physically, a negative $a_E$ means raising the downstream value $\phi_E$ causes $\phi_P$ to *drop*, creating non-physical spatial oscillations (overshoots above the maximum boundary value and undershoots below the minimum) *(Patankar, Ch. 5; Versteeg & Malalasekera, Ch. 5, p. 134)*.

> [!tip] Quick fact
> Central Differencing (CDS) is second-order accurate but guarantees bounded, wiggle-free solutions only when **$|\mathrm{Pe}| = |\rho u \Delta x / \Gamma| \le 2$**. In high-$\mathrm{Re}$ engineering flows, satisfying $\mathrm{Pe} \le 2$ everywhere would require an impossibly fine mesh.

### 2.3 First-Order Upwind (FUD) and numerical (false) diffusion

To respect flow direction (transportiveness), the **First-Order Upwind Differencing (FUD)** scheme sets each face value equal to the cell center immediately **upstream** of that face. For $u > 0$, $\phi_e = \phi_P$ and $\phi_w = \phi_W$, giving:

$$a_W = D + F, \qquad a_E = D, \qquad a_P = 2D + F$$

In general form for either flow direction, $a_W = D + \max(F, 0)$ and $a_E = D + \max(-F, 0)$. Every coefficient is strictly positive for all $\mathrm{Pe}$, so FUD is **unconditionally bounded** and never produces oscillations.

The penalty is accuracy. Expanding $\phi_e = \phi_P$ in a Taylor series around face $e$ shows that the leading truncation error term is a second derivative, $\frac{1}{2}\rho u \Delta x \frac{\partial^2 \phi}{\partial x^2}$. The solver behaves as if it were solving a flow with an extra, non-physical **numerical (false) diffusivity**:

$$\Gamma_{\text{num}} = \frac{1}{2}\rho |u| \Delta x$$

In 2D and 3D flows where streamlines cross grid lines at an oblique angle (worst at $45^\circ$), FUD introduces severe cross-stream false diffusion that smears shear layers, wakes, and thermal plumes *(Versteeg & Malalasekera, Ch. 5; Ferziger, Peric & Street, Ch. 4)*.

### 2.4 Higher-order schemes and TVD flux limiters

Modern CFD solvers avoid the blunt trade-off between oscillating CDS and overly diffusive FUD by using higher-order bounded schemes:

| Scheme | Formal order | Boundedness | Practical role in industrial CFD |
|---|---|---|---|
| **Central Differencing (CDS)** | 2nd | Fails for $|\mathrm{Pe}| > 2$ | Used in LES (low dissipation) and fine-mesh DNS; avoided for RANS convection |
| **First-Order Upwind (FUD)** | 1st | Unconditional | Startup iterations for stability, or coarse turbulence transport ($k, \varepsilon, \omega$); never for final momentum results |
| **Hybrid / Power-law** | 1st to 2nd | Unconditional | Classic Patankar schemes; switch to upwind above $\mathrm{Pe} = 2$ (Hybrid) or smoothly approximate exact exponential (Power-law) |
| **Second-Order Upwind (SOU)** | 2nd | Bounded with gradient limiters | Standard default for momentum and energy in ANSYS Fluent, OpenFOAM, and STAR-CCM+ |
| **QUICK** (Leonard) | 3rd (uniform grid) | Can overshoot without limiter | Uses 2 upstream + 1 downstream node; low numerical diffusion on structured hex meshes |
| **TVD (MUSCL, van Leer, Superbee)** | 2nd (smooth), 1st (extrema) | Total Variation Diminishing | Adds nonlinear flux limiter $\psi(r)$ to prevent wiggles near shocks and sharp scalar fronts |

![[cfd-02-convection-diffusion-schemes.webp|480]]
*Left: 5-cell 1D convection-diffusion solution at $\mathrm{Pe}_{\text{cell}} = 2.5$ (Worked Example 2): CDS overshoots to $\phi_5 = 1.25$ while FUD smears the profile. Right: East coefficient ratio $a_E / D$ versus cell Peclet number. The shaded region marks the negative-$a_E$ zone of CDS for $\mathrm{Pe} > 2$.*

> [!example] Worked Example 2. 1D convection-diffusion at $\mathrm{Pe} = 2.5$: CDS vs. First-Order Upwind *(Adapted from Versteeg & Malalasekera, Ch. 5, p. 134)*
> A 1D domain of length $L = 1.0\text{ m}$ carries a fluid with $\rho = 1.0\text{ kg/m}^3$, diffusivity $\Gamma = 0.1\text{ kg/(m}\cdot\text{s)}$, and constant velocity $u = 1.25\text{ m/s}$. Boundary values are $\phi(0) = 1.0$ and $\phi(L) = 0.0$. Using $N = 5$ uniform cells ($\Delta x = 0.2\text{ m}$):
> (a) Compute $F$, $D$, the cell Peclet number $\mathrm{Pe}$, and the 1D numerical diffusivity $\Gamma_{\text{num}}$ of First-Order Upwind.
> (b) Compute the five nodal values using CDS and FUD, and compare both against the exact analytical solution.
>
> **Basis.** Steady 1D source-free convection-diffusion. Boundary faces lie $\Delta x / 2$ from cells 1 and 5, so boundary diffusive conductance is $2D$. Exact solution: $\phi(x) = 1 - \dfrac{e^{\mathrm{Pe}_L x/L} - 1}{e^{\mathrm{Pe}_L} - 1}$ with $\mathrm{Pe}_L = \rho u L / \Gamma$.
>
> **Step 1: Compute $F$, $D$, $\mathrm{Pe}$, and $\Gamma_{\text{num}}$.**
> $$F = \rho u = (1.0\text{ kg/m}^3)(1.25\text{ m/s}) = 1.25\text{ kg/(m}^2\cdot\text{s)}$$
> $$D = \frac{\Gamma}{\Delta x} = \frac{0.1\text{ kg/(m}\cdot\text{s)}}{0.2\text{ m}} = 0.50\text{ kg/(m}^2\cdot\text{s)}$$
> $$\mathrm{Pe} = \frac{F}{D} = \frac{1.25}{0.50} = 2.50 > 2 \qquad (\text{global }\mathrm{Pe}_L = 5 \times 2.50 = 12.5)$$
> $$\Gamma_{\text{num}} = \frac{1}{2}\rho u \Delta x = 0.5(1.0\text{ kg/m}^3)(1.25\text{ m/s})(0.2\text{ m}) = 0.125\text{ kg/(m}\cdot\text{s)}$$
> Notice $\Gamma_{\text{num}} = 0.125$ is **larger** than the physical diffusivity $\Gamma = 0.10$, so FUD more than doubles the effective diffusion.
>
> **Step 2: Assemble and solve CDS.**
> Interior coefficients: $a_W = D + F/2 = 0.50 + 0.625 = 1.125$; $a_E = D - F/2 = 0.50 - 0.625 = -0.125$ (negative!).
> - Cell 1: $(3D + F/2)\phi_1 - (D - F/2)\phi_2 = (2D + F)\phi_0 \implies 2.125\phi_1 + 0.125\phi_2 = 2.25$
> - Cells 2, 3, 4: $-1.125\phi_{i-1} + 1.000\phi_i + 0.125\phi_{i+1} = 0$
> - Cell 5: $-1.125\phi_4 + (3D - F/2)\phi_5 = (2D - F)\phi_L \implies -1.125\phi_4 + 0.875\phi_5 = 0$
>
> Solving gives $\phi_{\text{CDS}} = [1.0000,\; 0.9996,\; 1.0031,\; 0.9722,\; 1.2500]$. Cell 5 jumps to $1.2500$ and exceeds the maximum boundary value of $1.0$.
>
> **Step 3: Assemble and solve First-Order Upwind (FUD).**
> Interior coefficients ($u > 0$): $a_W = D + F = 1.75$; $a_E = D = 0.50$; $a_P = 2D + F = 2.25$.
> - Cell 1: $(3D + F)\phi_1 - D\phi_2 = (2D + F)\phi_0 \implies 2.75\phi_1 - 0.50\phi_2 = 2.25$
> - Cells 2, 3, 4: $-1.75\phi_{i-1} + 2.25\phi_i - 0.50\phi_{i+1} = 0$
> - Cell 5: $-1.75\phi_4 + 2.75\phi_5 = 0$
>
> Solving gives $\phi_{\text{FUD}} = [0.9984,\; 0.9909,\; 0.9650,\; 0.8742,\; 0.5563]$.
>
> **Step 4: Compare with exact analytical values at cell centers.**
>
> | Cell $i$ | $x_i$ (m) | Exact $\phi$ | CDS ($\mathrm{Pe}=2.5$) | FUD ($\mathrm{Pe}=2.5$) |
> |---|---|---|---|---|
> | 1 | 0.10 | 1.0000 | 1.0000 | 0.9984 |
> | 2 | 0.30 | 0.9998 | 0.9996 | 0.9909 |
> | 3 | 0.50 | 0.9981 | 1.0031 | 0.9650 |
> | 4 | 0.70 | 0.9765 | 0.9722 | 0.8742 |
> | 5 | 0.90 | 0.7135 | **1.2500** (overshoot) | 0.5563 (smeared) |
>
> > [!success] Answer
> > (a) $F = 1.25\text{ kg/(m}^2\cdot\text{s)}$, $D = 0.50\text{ kg/(m}^2\cdot\text{s)}$, $\mathrm{Pe} = 2.50 > 2$, and $\Gamma_{\text{num}} = 0.125\text{ kg/(m}\cdot\text{s)}$. (b) CDS violates boundedness at Cell 5 ($\phi_5 = 1.2500 > 1.0$), while FUD stays bounded ($\phi_5 = 0.5563$) but under-predicts the exact value $0.7135$ due to false diffusion.

## 3. Pressure-velocity coupling and unsteady time stepping

### 3.1 Why incompressible flow has a pressure-coupling problem

In compressible flow, density $\rho$ comes from continuity and pressure $p$ follows from the equation of state $p = \rho R T$. In **incompressible flow**, density is constant, so the equation of state drops out. Pressure appears as a gradient $-\nabla p$ inside all three momentum equations, yet **no transport equation exists for pressure**. Instead, pressure adjusts instantaneously across the entire domain so that the velocity field satisfies continuity, $\nabla \cdot \mathbf{V} = 0$ *(Patankar, Ch. 6; Versteeg & Malalasekera, Ch. 6)*.

A second hazard appears on a **colocated grid** (where $p, u, v, w$ are all stored at the same cell centers) if the pressure gradient is evaluated by central differencing:

$$\left(\frac{\partial p}{\partial x}\right)_i \approx \frac{p_{i+1} - p_{i-1}}{2\Delta x}$$

Notice that $p_i$ does not appear in its own cell's pressure gradient. If a wild alternating **checkerboard pressure field** ($100, 200, 100, 200\text{ Pa}$) exists, every cell sees $p_{i+1} - p_{i-1} = 0$. The momentum solver treats this zigzagging pressure as completely uniform and lets spurious pressure oscillations persist unchecked *(Patankar, Ch. 6)*.

Two standard fixes eliminate checkerboard decoupling:
1. **Staggered grid (Harlow & Welch; Patankar):** store scalar variables ($p, T, k, \varepsilon$) at cell centers, but store velocity components ($u, v$) on the cell faces ($e, w$ and $n, s$). Then the pressure force driving face velocity $u_e$ uses the immediately adjacent cell pressures $(p_P - p_E)$, so any alternating pressure field produces a huge restoring velocity.
2. **Rhie-Chow momentum interpolation (colocated grids):** unstructured tetrahedral and polyhedral meshes cannot easily use staggered faces. Modern codes store all variables at cell centers and compute face velocity $u_f$ by adding a pressure-gradient smoothing term proportional to the difference between the direct face pressure gradient $(p_E - p_P)/\Delta x$ and the averaged cell-center gradients to restore tight adjacent-cell coupling *(Ferziger, Peric & Street, Ch. 7)*.

### 3.2 Segregated algorithms: SIMPLE, SIMPLER, SIMPLEC, and PISO

Because pressure and velocity are coupled and nonlinear, steady-state CFD codes solve them iteratively using a predictor-corrector loop. The foundation is Patankar and Spalding's **SIMPLE** (*Semi-Implicit Method for Pressure-Linked Equations*) algorithm *(Patankar, Ch. 6; Versteeg & Malalasekera, Ch. 6)*:

1. Guess a pressure field $p^*$.
2. Solve the discretized momentum equations to get tentative velocities $u^*, v^*, w^*$. Because $p^*$ was guessed, these velocities do not satisfy continuity.
3. Define corrections $p = p^* + p'$ and $u_e = u_e^* + u_e'$. In SIMPLE, the neighbor velocity-correction term is dropped, leaving the direct velocity-correction relation:
$$u_e' = d_e (p_P' - p_E'), \qquad d_e = \frac{A_e}{a_e}$$
where $A_e$ is the face area and $a_e$ is the central momentum coefficient for face $e$.
4. Substitute $u = u^* + u'$ into the discrete continuity equation for cell $P$. This yields a linear **pressure-correction equation** for $p'$ whose right-hand side is the mass-conservation imbalance $b = \dot{m}_{\text{in}}^* - \dot{m}_{\text{out}}^*$.
5. Solve for $p'$, update velocities directly ($u_e = u_e^* + d_e(p_P' - p_E')$), and update pressure with an **under-relaxation factor** $\alpha_p$ (typically $0.2$ to $0.3$):
$$p = p^* + \alpha_p p'$$
Under-relaxation is required because dropping the neighbor velocity-correction terms makes SIMPLE over-predict $p'$ *(Patankar, Ch. 6)*.
6. Repeat from Step 2 with $p^* \leftarrow p$ until momentum and continuity residuals converge.

> [!info] Pressure-velocity solver family
> - **SIMPLE:** baseline steady-state segregated solver; requires pressure under-relaxation ($\alpha_p \approx 0.2\text{--}0.3$, $\alpha_u \approx 0.7$).
> - **SIMPLEC (Consistent):** modifies $d_e = A_e / (a_e - \sum a_{nb})$. This permits larger $\alpha_p$ (up to $1.0$ on simple flows) and faster convergence.
> - **SIMPLER (Revised):** solves an extra pressure equation for $p$ directly and uses $p'$ only to correct velocities to cut the iteration count per run.
> - **PISO (Pressure-Implicit with Splitting of Operators):** performs **two or more corrector steps** inside each time step without re-solving momentum, making it the standard segregated algorithm for **transient** flows (along with PIMPLE in OpenFOAM).
> - **Coupled solver:** assembles momentum and continuity into one large block-coupled matrix; uses more RAM per iteration but converges much faster on stiff swirling or compressible flows.
>
> *(Versteeg & Malalasekera, Ch. 6)*

![[cfd-03-staggered-simple-loop.webp|480]]
*Left: Checkerboard pressure decoupling on a colocated grid (top) versus tight adjacent-cell coupling on a staggered grid (bottom). Right: Five-step SIMPLE predictor-corrector iteration loop.*

### 3.3 Unsteady FVM time stepping and CFL stability

In [[Fourier analysis, PDEs & numerical methods]] (Section 7.2), explicit time stepping introduced two stability bounds: the diffusive mesh Fourier number $r = \kappa \Delta t / \Delta x^2 \le 1/2$ and the hyperbolic Courant-Friedrichs-Lewy (CFL) condition $C = c \Delta t / \Delta x \le 1$. In transient CFD, both limits appear:

- **Convective Courant (CFL) number:** $\mathrm{Co} = \dfrac{|u|\,\Delta t}{\Delta x}$ (or in 3D, $\sum |u_i|\Delta t / \Delta x_i$). Explicit time integrators blow up if $\mathrm{Co} > 1$.
- **Diffusive stability number:** $r = \dfrac{\nu_{\text{eff}}\,\Delta t}{(\Delta x)^2}$, where $\nu_{\text{eff}} = \nu + \nu_t$. Explicit stepping requires $r \le 1/2$ in 1D ($r \le 1/6$ in 3D).

Because boundary-layer cells have tiny $\Delta y$ near walls, explicit schemes are severely restricted. Industrial transient CFD therefore uses **implicit time integration** (First-Order Backward Euler BDF1, Second-Order Backward Differencing BDF2, or Crank-Nicolson), which is unconditionally stable. Even with implicit solvers, keeping $\mathrm{Co} \le 1$ (or $\mathrm{Co} \approx 0.5\text{--}5$ for RANS, $\mathrm{Co} < 1$ for LES) in the region of interest is necessary for **temporal accuracy**, so eddies and vortices are not skipped over cells *(Versteeg & Malalasekera, Ch. 8, p. 243)*.

> [!tip] Quick fact
> Implicit time stepping removes numerical **blowup** when $\mathrm{Co} > 1$, but it does **not** remove temporal truncation error. For unsteady vortex shedding or LES, size $\Delta t$ so $\mathrm{Co} \le 1$ in the wake regardless of whether the solver is explicit or implicit.

> [!example] Worked Example 3. Staggered-grid SIMPLE correction and transient CFL time-step sizing
> (a) Consider a 1D incompressible staggered control volume $P$ for water ($\rho = 1000\text{ kg/m}^3$, face area $A = 0.02\text{ m}^2$). The fixed inlet velocity at the west face is $u_w^* = 2.00\text{ m/s}$. The tentative momentum solve gives east-face velocity $u_e^* = 1.85\text{ m/s}$ with momentum central coefficient $a_e = 400\text{ kg/s}$. The guessed cell pressure is $p_P^* = 105{,}000\text{ Pa}$, the east neighbor is a fixed-pressure outlet ($p_E' = 0$), and the pressure under-relaxation factor is $\alpha_p = 0.3$. Compute $d_e$, the mass imbalance $b$, the pressure correction $p_P'$, the corrected velocity $u_e$, and the updated pressure $p_P$.
> (b) In a transient air-flow simulation ($\nu = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$) with peak local velocity $U_{\max} = 20\text{ m/s}$ and minimum wake cell width $\Delta x = 2.0\text{ mm}$, compute the maximum time step $\Delta t$ for $\mathrm{Co} = 1.0$, $\mathrm{Co} = 0.5$, and explicit 1D viscous diffusion ($r = 0.5$). Which limit controls?
>
> **Basis.** Incompressible 1D staggered SIMPLE continuity balance $\rho A u_e = \rho A u_w^*$ with $u_e = u_e^* + d_e(p_P' - p_E')$.
>
> **Step 1: Compute $d_e$ and the tentative mass imbalance $b$.**
> $$d_e = \frac{A}{a_e} = \frac{0.02\text{ m}^2}{400\text{ kg/s}} = 5.00 \times 10^{-5}\text{ m}^2\cdot\text{s/kg}$$
> $$b = \rho A u_w^* - \rho A u_e^* = (1000\text{ kg/m}^3)(0.02\text{ m}^2)(2.00 - 1.85)\text{ m/s} = 3.00\text{ kg/s}$$
> Because $b > 0$, too much mass is entering cell $P$; pressure $p_P$ must rise to push $u_e$ faster.
>
> **Step 2: Solve the pressure-correction equation for $p_P'$.**
> Substituting $u_e = u_e^* + d_e(p_P' - 0)$ into $\rho A u_e = \rho A u_w^*$ gives $(\rho A d_e) p_P' = b$:
> $$a_P^{(p)} = \rho A d_e = (1000\text{ kg/m}^3)(0.02\text{ m}^2)(5.00 \times 10^{-5}\text{ m}^2\cdot\text{s/kg}) = 1.00 \times 10^{-3}\text{ kg/(s}\cdot\text{Pa)}$$
> $$p_P' = \frac{b}{a_P^{(p)}} = \frac{3.00\text{ kg/s}}{1.00 \times 10^{-3}\text{ kg/(s}\cdot\text{Pa)}} = 3000\text{ Pa}$$
>
> **Step 3: Correct the face velocity and under-relax the pressure.**
> $$u_e = u_e^* + d_e p_P' = 1.85\text{ m/s} + (5.00 \times 10^{-5}\text{ m}^2\cdot\text{s/kg})(3000\text{ Pa}) = 1.85 + 0.15 = 2.00\text{ m/s}$$
> $$p_P = p_P^* + \alpha_p p_P' = 105{,}000\text{ Pa} + 0.3(3000\text{ Pa}) = 105{,}900\text{ Pa}$$
>
> **Step 4: Compute transient CFL and viscous diffusion time-step limits.**
> $$\Delta t_{\mathrm{Co}=1} = \frac{\Delta x}{U_{\max}} = \frac{0.002\text{ m}}{20\text{ m/s}} = 1.00 \times 10^{-4}\text{ s} = 0.100\text{ ms}$$
> $$\Delta t_{\mathrm{Co}=0.5} = 0.5 \times 0.100\text{ ms} = 0.050\text{ ms}$$
> $$\Delta t_{\text{diff}} = \frac{0.5 (\Delta x)^2}{\nu} = \frac{0.5 (0.002\text{ m})^2}{1.5 \times 10^{-5}\text{ m}^2/\text{s}} = 0.1333\text{ s} = 133.3\text{ ms}$$
>
> > [!success] Answer
> > (a) $d_e = 5.00 \times 10^{-5}\text{ m}^2\cdot\text{s/kg}$, $b = 3.00\text{ kg/s}$, $p_P' = 3000\text{ Pa}$, $u_e = 2.00\text{ m/s}$ (restoring exact continuity), and $p_P = 105{,}900\text{ Pa}$. (b) $\Delta t_{\mathrm{Co}=1} = 0.100\text{ ms}$, $\Delta t_{\mathrm{Co}=0.5} = 0.050\text{ ms}$, and $\Delta t_{\text{diff}} = 133.3\text{ ms}$; the convective CFL limit is over 1300 times stricter and controls the step size.

## 4. Physics of turbulence, Reynolds decomposition, and the closure problem

### 4.1 The Kolmogorov energy cascade and microscales

A turbulent flow is always **three-dimensional, unsteady, rotational, and diffusive**. Large swirling motions (eddies of size $l_0$, comparable to a pipe diameter or boundary-layer thickness) extract kinetic energy from the mean shear flow. Through three-dimensional **vortex stretching**, large eddies break down into progressively smaller eddies, passing energy down the spectrum with negligible viscous loss through the **inertial subrange**, where Kolmogorov (1941) showed that the energy spectral density scales as:

$$E(\kappa) = C_K \varepsilon^{2/3} \kappa^{-5/3}$$

with wavenumber $\kappa \sim 2\pi / \ell$, universal Kolmogorov constant $C_K \approx 1.5$, and turbulent kinetic energy dissipation rate $\varepsilon$ ($\text{m}^2/\text{s}^3$, equal to $\text{W/kg}$). Breakdown continues until eddies become so small that local viscous shear overcomes inertia ($\mathrm{Re}_\eta \approx 1$) and converts the kinetic energy irreversibly into internal thermal energy *(Pope, Ch. 6)*.

Dimensional analysis of $\nu$ ($\text{m}^2/\text{s}$) and $\varepsilon$ ($\text{m}^2/\text{s}^3$) uniquely determines the smallest turbulent scales, called the **Kolmogorov microscales**:

$$\eta = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, \qquad \tau_\eta = \left(\frac{\nu}{\varepsilon}\right)^{1/2}, \qquad u_\eta = (\nu \varepsilon)^{1/4}$$

Because the large-scale energy transfer rate scales as $\varepsilon \sim u_0^3 / l_0$, the ratio of the largest eddy to the smallest eddy scales with the turbulent Reynolds number $\mathrm{Re}_t = u_0 l_0 / \nu$ as:

$$\frac{l_0}{\eta} \sim \mathrm{Re}_t^{3/4}$$

To resolve every eddy down to $\eta$ in 3D space (**Direct Numerical Simulation, DNS**) requires $(l_0/\eta)^3$ grid cells:

$$N_{\text{DNS}} \sim \left(\frac{l_0}{\eta}\right)^3 \sim \mathrm{Re}^{9/4}$$

Including the time steps needed to march at $\tau_\eta$, total DNS computational work scales roughly as **$\mathrm{Re}^3$**. Even a modest HVAC duct at $\mathrm{Re} = 2 \times 10^5$ requires hundreds of billions of cells. DNS therefore remains a research tool rather than a routine design tool *(Pope, Ch. 6 & 9; Versteeg & Malalasekera, Ch. 3, Sec. 3.9, p. 110)*.

![[cfd-04-energy-cascade-scales.webp|480]]
*Log-log turbulent kinetic energy spectrum $E(\kappa)$ showing the energy-containing range, the Kolmogorov $\kappa^{-5/3}$ inertial subrange, the viscous dissipation range, and the spatial resolution cutoffs of RANS, LES, and DNS.*

> [!tip] Quick fact
> In a turbulent cascade, **large eddies** control mixing, drag, and heat transfer and depend strongly on geometry; **small Kolmogorov eddies** dissipate kinetic energy into heat and are nearly universal and isotropic.

### 4.2 Reynolds decomposition and the RANS equations

Engineering design rarely needs the exact instantaneous velocity wiggle at millisecond $t = 3.412\text{ s}$; it needs time-averaged drag, pressure drop, and heat transfer. Osborne Reynolds (1895) decomposed every instantaneous flow variable into a time-averaged mean plus a zero-mean fluctuation *(Pope, Ch. 4; Versteeg & Malalasekera, Ch. 3, Sec. 3.7, p. 66)*:

$$\phi(\mathbf{x}, t) = \bar{\phi}(\mathbf{x}) + \phi'(\mathbf{x}, t), \qquad \overline{\phi'} = 0$$

Substituting $\mathbf{V} = \bar{\mathbf{V}} + \mathbf{V}'$ and $p = \bar{p} + p'$ into the incompressible continuity and Navier-Stokes equations and time-averaging produces the **Reynolds-Averaged Navier-Stokes (RANS)** equations. Continuity keeps its exact form, $\nabla \cdot \bar{\mathbf{V}} = 0$. In index notation ($i, j \in \{1, 2, 3\}$), the steady RANS momentum equation is:

$$\rho \bar{u}_j \frac{\partial \bar{u}_i}{\partial x_j} = -\frac{\partial \bar{p}}{\partial x_i} + \frac{\partial}{\partial x_j}\left[\mu \left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right) - \rho \overline{u_i' u_j'}\right]$$

Time-averaging the linear pressure and viscous terms produced no new unknowns, because $\overline{\phi'} = 0$. Averaging the **nonlinear convective product** $u_i u_j = (\bar{u}_i + u_i')(\bar{u}_j + u_j')$ leaves behind the non-zero correlation $\overline{u_i' u_j'}$. Moving it to the right-hand side reveals six new symmetric stress components, $-\rho \overline{u_i' u_j'}$, called the **Reynolds stress tensor**.

> [!info] Closure problem of turbulence
> Time-averaging the 3D incompressible Navier-Stokes equations yields 4 equations (continuity + 3 momentum) for **10 unknowns** ($\bar{u}, \bar{v}, \bar{w}, \bar{p}$ plus 6 independent Reynolds stresses $-\rho \overline{u_i' u_j'}$).
>
> Physically, $-\rho \overline{u_i' u_j'}$ represents momentum transferred across mean streamlines by fluctuating eddies, which acts like an extra apparent shear stress. Supplying algebraic or transport equations for these six stresses is the **turbulence closure problem**.
>
> *(Pope, Ch. 4; Wilcox, Ch. 2)*

### 4.3 The Boussinesq eddy-viscosity hypothesis

In 1877, Boussinesq proposed that turbulent momentum transfer behaves analogously to molecular viscous diffusion: the Reynolds stresses are proportional to the mean rate-of-strain tensor $S_{ij} = \frac{1}{2}\left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right)$:

$$-\rho \overline{u_i' u_j'} = 2\mu_t S_{ij} - \frac{2}{3}\rho k \delta_{ij}$$

where $\mu_t$ is the **turbulent (eddy) viscosity** ($\text{Pa}\cdot\text{s}$), $\delta_{ij}$ is the Kronecker delta ($1$ if $i=j$, $0$ otherwise), and $k$ is the **turbulent kinetic energy per unit mass**:

$$k = \frac{1}{2}\left(\overline{u'^2} + \overline{v'^2} + \overline{w'^2}\right)$$

The $-\frac{2}{3}\rho k \delta_{ij}$ term is required so that the trace ($i = j$ sum) of both sides equals $-2\rho k$ for incompressible flow ($S_{ii} = 0$). **Key physical distinction:** molecular viscosity $\mu$ is a fluid property, whereas **eddy viscosity $\mu_t$ is a local property of the flow** that varies by orders of magnitude from the wall to the wake *(Pope, Ch. 10; Versteeg & Malalasekera, Ch. 3)*.

The Boussinesq hypothesis reduces six unknown stresses to **one scalar unknown**, $\mu_t$, which is why eddy-viscosity models dominate engineering CFD. Its main limitation is assuming **isotropic** turbulence, which breaks down in strong swirl, abrupt curvature, and secondary flows in non-circular ducts.

> [!example] Worked Example 4. Kolmogorov scales, DNS cell count, and inlet $k$-$\varepsilon$ estimation *(Adapted from Pope, Ch. 6; Versteeg & Malalasekera, Ch. 3)*
> Air ($\rho = 1.2\text{ kg/m}^3$, $\nu = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$) flows through a square ventilation duct of hydraulic diameter $D_h = 0.20\text{ m}$ at mean velocity $U = 15.0\text{ m/s}$.
> (a) Compute the duct Reynolds number $\mathrm{Re}$ and estimate the fully developed inlet turbulence intensity $I = 0.16\,\mathrm{Re}^{-1/8}$, turbulent kinetic energy $k$, turbulent length scale $l_t = 0.07 D_h$, and dissipation rate $\varepsilon = C_\mu^{3/4} k^{3/2} / l_t$ ($C_\mu = 0.09$).
> (b) Compute the Kolmogorov length $\eta$, time $\tau_\eta$, and velocity $u_\eta$ microscales.
> (c) Estimate the order of magnitude of 3D grid cells needed for DNS using $\mathrm{Re}^{9/4}$.
>
> **Basis.** Standard internal-flow CFD inlet correlations for fully developed duct flow: $I = 0.16\,\mathrm{Re}^{-1/8}$, $k = \frac{3}{2}(U I)^2$ (isotropic inlet fluctuations), $l_t = 0.07 D_h$.
>
> **Step 1: Compute Reynolds number and inlet turbulence intensity.**
> $$\mathrm{Re} = \frac{U D_h}{\nu} = \frac{(15.0\text{ m/s})(0.20\text{ m})}{1.5 \times 10^{-5}\text{ m}^2/\text{s}} = 2.00 \times 10^5$$
> $$I = 0.16\,(2.00 \times 10^5)^{-1/8} = 0.16(0.2174) = 0.03479 = 3.48\%$$
>
> **Step 2: Compute inlet $k$, length scale $l_t$, and dissipation rate $\varepsilon$.**
> $$k = \frac{3}{2}(U I)^2 = 1.5\left[(15.0\text{ m/s})(0.03479)\right]^2 = 1.5(0.5219\text{ m/s})^2 = 0.4086\text{ m}^2/\text{s}^2$$
> $$l_t = 0.07 D_h = 0.07(0.20\text{ m}) = 0.0140\text{ m} = 14.0\text{ mm}$$
> $$\varepsilon = \frac{C_\mu^{3/4} k^{3/2}}{l_t} = \frac{(0.09)^{0.75} (0.4086\text{ m}^2/\text{s}^2)^{1.5}}{0.0140\text{ m}} = \frac{(0.1643)(0.2612)}{0.0140} = 3.065\text{ m}^2/\text{s}^3$$
>
> **Step 3: Compute Kolmogorov microscales.**
> $$\eta = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4} = \left(\frac{(1.5 \times 10^{-5}\text{ m}^2/\text{s})^3}{3.065\text{ m}^2/\text{s}^3}\right)^{1/4} = (1.101 \times 10^{-15}\text{ m}^4)^{1/4} = 1.822 \times 10^{-4}\text{ m} = 182\ \mu\text{m}$$
> $$\tau_\eta = \left(\frac{\nu}{\varepsilon}\right)^{1/2} = \left(\frac{1.5 \times 10^{-5}\text{ m}^2/\text{s}}{3.065\text{ m}^2/\text{s}^3}\right)^{1/2} = 2.212 \times 10^{-3}\text{ s} = 2.21\text{ ms}$$
> $$u_\eta = (\nu \varepsilon)^{1/4} = \left[(1.5 \times 10^{-5}\text{ m}^2/\text{s})(3.065\text{ m}^2/\text{s}^3)\right]^{1/4} = 0.0823\text{ m/s}$$
>
> **Step 4: Estimate 3D DNS cell count.**
> $$N_{\text{DNS}} \sim \mathrm{Re}^{9/4} = (2.00 \times 10^5)^{2.25} \approx 8.46 \times 10^{11}\text{ cells}$$
>
> > [!success] Answer
> > (a) $\mathrm{Re} = 2.00 \times 10^5$, $I = 3.48\%$, $k = 0.409\text{ m}^2/\text{s}^2$, $l_t = 14.0\text{ mm}$, $\varepsilon = 3.065\text{ m}^2/\text{s}^3$. (b) $\eta = 182\ \mu\text{m}$, $\tau_\eta = 2.21\text{ ms}$, $u_\eta = 0.0823\text{ m/s}$. (c) $N_{\text{DNS}} \sim 8.5 \times 10^{11}$ cells (roughly 850 billion cells). Practical duct calculations therefore rely on RANS or LES.

## 5. Turbulence modeling hierarchy: RANS ($k$-$\varepsilon$, $k$-$\omega$, SST), LES, and DNS

### 5.1 Zero-equation and one-equation RANS models

The simplest closure is Prandtl's **mixing-length model** (zero transport equations), which sets $\nu_t = l_m^2 |\partial \bar{u}/\partial y|$. It works well for simple jets and attached boundary layers where $l_m$ is known empirically, but fails in recirculating or complex 3D flows because it ignores the convection and diffusion of turbulence from upstream *(Pope, Ch. 10)*.

The **Spalart-Allmaras (SA)** model solves **one transport equation** for a modified eddy viscosity $\tilde{\nu}$. Designed specifically for external aerodynamics (airfoils, wings, turbomachinery blades), SA is fast and numerically stable on mild adverse pressure gradients, though it is less accurate for free shear jets and massive bluff-body wakes *(Wilcox, Ch. 3)*.

### 5.2 Two-equation models: $k$-$\varepsilon$, $k$-$\omega$, and Menter $k$-$\omega$ SST

To compute a local eddy viscosity $\mu_t \sim \rho \, u_{\text{turb}}\, l_{\text{turb}}$ without guessing a mixing length, **two-equation models** solve one transport equation for the turbulence velocity scale ($k$, giving $u_{\text{turb}} \sim k^{1/2}$) and a second transport equation for the turbulence length or time scale ($\varepsilon$ or $\omega$) *(Versteeg & Malalasekera, Ch. 3, Sec. 3.7.2, p. 72; Pope, Ch. 10)*.

**Standard $k$-$\varepsilon$ model (Launder & Spalding, 1974):**
$$\mu_t = \rho C_\mu \frac{k^2}{\varepsilon}$$
with standard empirical constants calibrated from grid turbulence and flat-plate boundary layers:
$$C_\mu = 0.09, \qquad C_{1\varepsilon} = 1.44, \qquad C_{2\varepsilon} = 1.92, \qquad \sigma_k = 1.0, \qquad \sigma_\varepsilon = 1.3$$
- **Strengths:** stable, economical, and accurate for free-shear flows, fully developed pipes, and confined industrial flows without strong separation.
- **Weaknesses:** poor performance under strong adverse pressure gradients (predicts delayed or missed flow separation), excessive turbulence production near stagnation points (such as airfoil leading edges), and cannot be integrated directly to the wall without damping functions (relies on wall functions).
- **Improved variants:** **RNG $k$-$\varepsilon$** (adds a strain-rate term that improves swirling and mildly separated flows) and **Realizable $k$-$\varepsilon$** (makes $C_\mu$ a function of mean strain and rotation so normal Reynolds stresses stay physically non-negative; fixes the round-jet spreading anomaly).

**Standard $k$-$\omega$ model (Wilcox, 1988/2006):** replaces $\varepsilon$ with the **specific dissipation rate** $\omega = \varepsilon / (C_\mu k)$ (units $\text{s}^{-1}$, proportional to eddy frequency):
$$\mu_t = \rho \frac{k}{\omega}$$
- **Strengths:** integrates smoothly all the way through the viscous sublayer to the wall ($y^+ \approx 1$) with no damping functions. It predicts boundary-layer separation under adverse pressure gradients more accurately.
- **Weakness:** strong sensitivity to the arbitrary free-stream value of $\omega$ specified at the inlet.

**Menter $k$-$\omega$ SST (Shear Stress Transport, 1994):** combines the best behavior of both models using a smooth blending function $F_1$ ($F_1 = 1$ inside the boundary layer, $F_1 = 0$ in the free stream):
- Acts like **$k$-$\omega$ near walls** for accurate boundary-layer and separation prediction.
- Switches to **$k$-$\varepsilon$ in the outer free stream** to remove inlet $\omega$ sensitivity.
- Adds a **shear-stress limiter** (Bradshaw's assumption) that caps $\mu_t$ in regions of high strain, preventing the over-prediction of eddy viscosity in adverse pressure gradients and separated wakes.
Because of this combination, **$k$-$\omega$ SST is the default workhorse RANS model** for general mechanical engineering CFD (aerodynamics, turbomachinery, valves, heat exchangers) *(Versteeg & Malalasekera, Ch. 3, Sec. 3.7.4, p. 85; Wilcox, Ch. 4)*.

> [!tip] Quick fact
> When choosing a RANS model for a new engineering geometry: start with **Realizable $k$-$\varepsilon$** if using wall functions on an internal flow, or **$k$-$\omega$ SST** if boundary-layer separation, adverse pressure gradients, or wall heat transfer matter (with $y^+ \approx 1$ inflation).

### 5.3 Beyond eddy viscosity: RSM, LES, DES, and DNS

- **Reynolds Stress Models (RSM):** abandon the Boussinesq hypothesis and solve transport equations for all six Reynolds stress components plus $\varepsilon$ or $\omega$ (7 extra equations in 3D). RSM captures anisotropic turbulence in **cyclone separators, swirling burners, and secondary corner flows in square ducts**, at higher CPU cost and tighter convergence sensitivity.
- **Large Eddy Simulation (LES):** instead of time-averaging all eddies, LES applies a **spatial filter** of width $\Delta = (V_{\text{cell}})^{1/3}$ to the Navier-Stokes equations. Eddies larger than $\Delta$ are resolved directly in 3D unsteady flow; only the smaller, nearly isotropic **subgrid-scale (SGS)** eddies are modeled. The classic **Smagorinsky SGS model** defines the subgrid kinematic viscosity as:
$$\nu_{\text{sgs}} = (C_s \Delta)^2 |\bar{S}|, \qquad |\bar{S}| = \sqrt{2 \bar{S}_{ij} \bar{S}_{ij}}$$
with Smagorinsky constant $C_s \approx 0.10\text{--}0.17$ (typically $0.17$ for isotropic turbulence, reduced near walls or computed dynamically in the Germano dynamic model) *(Pope, Ch. 13)*. LES resolves unsteady vortex shedding, aeroacoustics, and turbulent mixing far better than RANS, but requires fine 3D unsteady meshes (cost is 10 to 100 times RANS).
- **Detached Eddy Simulation (DES / DDES):** a hybrid RANS-LES approach that runs cheap RANS inside attached boundary layers and switches to LES inside detached wakes, which cuts wall-resolved LES cell counts by more than an order of magnitude.
- **Direct Numerical Simulation (DNS):** zero turbulence modeling; solves exact 3D unsteady Navier-Stokes down to $\eta$ (cost $\sim \mathrm{Re}^3$).

| Model | Extra eqs. (3D) | Cost | Key strength | Main failure mode | Typical ME use |
|---|---|---|---|---|---|
| **Spalart-Allmaras** | 1 | Low | Fast, stable on attached airfoils | Free shear jets, massive wakes | External aerodynamics, blades |
| **Standard / Realizable $k$-$\varepsilon$** | 2 | Low | Stable, good free-shear & pipes | Stagnation over-production, strong separation | HVAC ducts, pipes, rough sizing |
| **Menter $k$-$\omega$ SST** | 2 | Low-Med | Accurate near-wall & separation | Still misses unsteady vortex shedding | Valves, pumps, airfoils, heat transfer |
| **RSM** | 7 | Medium | Captures swirl & anisotropy | Slower, harder to converge | Cyclones, swirling combustors |
| **DES / DDES** | 1–2 (unsteady) | High | Resolves wakes without wall-LES cost | Grid-induced separation if mesh is poor | Vehicle wakes, stalled wings |
| **LES** | 0–1 (unsteady) | Very High | Resolves large unsteady eddies directly | Very expensive near high-$\mathrm{Re}$ walls | Combustion, acoustics, thermal fatigue |
| **DNS** | 0 (unsteady) | Extreme | Exact physics, no model constants | Impossible at industrial $\mathrm{Re}$ | Fundamental research, model calibration |

![[cfd-05-turbulence-model-hierarchy.webp|480]]
*Turbulence modeling hierarchy comparing computational cost against resolved turbulence physics, from zero-equation RANS models through hybrid DES/LES to DNS.*

> [!example] Worked Example 5. Eddy viscosity ($k$-$\varepsilon$ and $k$-$\omega$) and LES Smagorinsky subgrid viscosity
> (a) At a point inside a turbulent air duct ($\rho = 1.2\text{ kg/m}^3$, $\mu = 1.8 \times 10^{-5}\text{ Pa}\cdot\text{s}$, $\nu = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$), a $k$-$\varepsilon$ simulation yields $k = 0.60\text{ m}^2/\text{s}^2$ and $\varepsilon = 4.50\text{ m}^2/\text{s}^3$. Compute the turbulent eddy viscosity $\mu_t$, the viscosity ratio $\mu_t / \mu$, the equivalent specific dissipation rate $\omega$ for a $k$-$\omega$ model, and the dissipation length scale $l_e = k^{3/2}/\varepsilon$.
> (b) In an LES run of the same air flow with local resolved strain-rate magnitude $|\bar{S}| = 120\text{ s}^{-1}$ and Smagorinsky constant $C_s = 0.17$, compare the subgrid viscosity $\nu_{\text{sgs}}$ and ratio $\nu_{\text{sgs}} / \nu$ on a coarse cell ($\Delta = 5.0\text{ mm}$) versus a refined cell ($\Delta = 1.0\text{ mm}$).
>
> **Basis.** Standard $k$-$\varepsilon$ constant $C_\mu = 0.09$; conversion $\omega = \varepsilon / (C_\mu k)$; Smagorinsky model $\nu_{\text{sgs}} = (C_s \Delta)^2 |\bar{S}|$.
>
> **Step 1: Compute $\mu_t$ and turbulent viscosity ratio $\mu_t / \mu$.**
> $$\mu_t = \rho C_\mu \frac{k^2}{\varepsilon} = (1.2\text{ kg/m}^3)(0.09)\frac{(0.60\text{ m}^2/\text{s}^2)^2}{4.50\text{ m}^2/\text{s}^3} = (0.108)\frac{0.36}{4.50} = 8.64 \times 10^{-3}\text{ Pa}\cdot\text{s}$$
> $$\frac{\mu_t}{\mu} = \frac{8.64 \times 10^{-3}\text{ Pa}\cdot\text{s}}{1.8 \times 10^{-5}\text{ Pa}\cdot\text{s}} = 480$$
> Turbulent eddy momentum transport is 480 times stronger than molecular viscosity at this point.
>
> **Step 2: Compute equivalent $\omega$ and dissipation length scale $l_e$.**
> $$\omega = \frac{\varepsilon}{C_\mu k} = \frac{4.50\text{ m}^2/\text{s}^3}{(0.09)(0.60\text{ m}^2/\text{s}^2)} = 83.33\text{ s}^{-1}$$
> Verification: $\mu_t = \rho k / \omega = (1.2)(0.60) / 83.33 = 8.64 \times 10^{-3}\text{ Pa}\cdot\text{s}$ (exact match).
> $$l_e = \frac{k^{3/2}}{\varepsilon} = \frac{(0.60\text{ m}^2/\text{s}^2)^{1.5}}{4.50\text{ m}^2/\text{s}^3} = \frac{0.4648}{4.50} = 0.1033\text{ m} = 103.3\text{ mm}$$
>
> **Step 3: Compute LES Smagorinsky subgrid viscosity for $\Delta = 5\text{ mm}$ and $1\text{ mm}$.**
> - Coarse cell ($\Delta = 0.005\text{ m}$):
> $$\nu_{\text{sgs,coarse}} = (0.17 \times 0.005\text{ m})^2 (120\text{ s}^{-1}) = (8.5 \times 10^{-4}\text{ m})^2 (120\text{ s}^{-1}) = 8.67 \times 10^{-5}\text{ m}^2/\text{s}$$
> $$\frac{\nu_{\text{sgs,coarse}}}{\nu} = \frac{8.67 \times 10^{-5}}{1.5 \times 10^{-5}} = 5.78$$
> - Fine cell ($\Delta = 0.001\text{ m}$):
> $$\nu_{\text{sgs,fine}} = (0.17 \times 0.001\text{ m})^2 (120\text{ s}^{-1}) = 3.47 \times 10^{-6}\text{ m}^2/\text{s}$$
> $$\frac{\nu_{\text{sgs,fine}}}{\nu} = \frac{3.47 \times 10^{-6}}{1.5 \times 10^{-5}} = 0.231$$
> Refining $\Delta$ by a factor of $5$ drops $\nu_{\text{sgs}}$ by a factor of $5^2 = 25$: as the LES mesh approaches DNS resolution, the modeled subgrid viscosity automatically vanishes.
>
> > [!success] Answer
> > (a) $\mu_t = 8.64 \times 10^{-3}\text{ Pa}\cdot\text{s}$ ($\mu_t / \mu = 480$), $\omega = 83.33\text{ s}^{-1}$, and $l_e = 103.3\text{ mm}$. (b) $\nu_{\text{sgs}} = 8.67 \times 10^{-5}\text{ m}^2/\text{s}$ ($\nu_{\text{sgs}}/\nu = 5.78$) at $\Delta = 5\text{ mm}$; this drops 25-fold to $3.47 \times 10^{-6}\text{ m}^2/\text{s}$ ($\nu_{\text{sgs}}/\nu = 0.231$) at $\Delta = 1\text{ mm}$.

## 6. Near-wall treatment, the law of the wall, and $y^+$ mesh sizing

### 6.1 The universal law of the wall

In [[External Flow, Boundary Layers, Drag and Lift]] (Section 3.4), a turbulent boundary layer was noted to contain a thin viscous sublayer of thickness $\sim 5\nu/u_*$ next to the solid wall where the $1/7$-power law fails. In CFD, resolving or modeling this thin wall region correctly is often the single largest determinant of drag, pressure-drop, and heat-transfer accuracy.

Near a smooth wall, velocity and normal distance $y$ fall onto a single universal curve when scaled by the **friction velocity** $u_\tau = \sqrt{\tau_w / \rho}$ (identical to $u_*$ in [[External Flow, Boundary Layers, Drag and Lift]]) *(Pope, Ch. 7; Versteeg & Malalasekera, Ch. 3, Sec. 3.4.2, p. 57)*:

$$y^+ = \frac{\rho u_\tau y}{\mu} = \frac{u_\tau y}{\nu}, \qquad u^+ = \frac{\bar{u}}{u_\tau}$$

The inner turbulent boundary layer divides into three distinct zones:

1. **Viscous sublayer ($y^+ < 5$):** molecular viscosity damps out turbulent fluctuations completely. Shear stress is purely viscous ($\tau_w \approx \mu \, \bar{u}/y$), giving the exact linear profile:
$$u^+ = y^+$$
2. **Buffer layer ($5 \le y^+ \le 30$):** viscous shear and turbulent Reynolds shear stress are comparable in magnitude. Neither the linear law nor the log law holds accurately.
3. **Log-law (inertial) region ($30 \le y^+ \le 300$, up to $y/\delta \approx 0.2$):** turbulent stress dominates and the velocity follows the logarithmic **law of the wall**:
$$u^+ = \frac{1}{\kappa}\ln(y^+) + B = \frac{1}{\kappa}\ln(E\,y^+)$$
with von Karman constant $\kappa \approx 0.41$ and smooth-wall additive constant $B \approx 5.0\text{--}5.2$ (equivalently $E = e^{\kappa B} \approx 9.793$ for $\kappa = 0.4187, B = 5.45$ or $E \approx 8.43$ for $\kappa = 0.41, B = 5.2$) *(Pope, Ch. 7; Versteeg & Malalasekera, Ch. 3, Sec. 3.4.2, p. 57)*.

> [!info] Dimensionless wall distance ($y^+$)
> **$y^+$** is a local wall Reynolds number measuring how far the first cell center $y_p$ sits from the solid wall in viscous length units ($\delta_\nu = \nu / u_\tau$).
>
> Formula: $y^+ = \dfrac{\rho u_\tau y_p}{\mu} = \dfrac{u_\tau y_p}{\nu}$, where $y_p = \dfrac{\Delta y_1}{2}$ for a cell-centered FVM mesh with first-layer cell height $\Delta y_1$.
>
> Units: dimensionless
>
> *(Pope, Ch. 7; Versteeg & Malalasekera, Ch. 3, Sec. 3.4.2, p. 57)*

### 6.2 Wall functions vs. wall-resolved boundary-layer meshing

CFD engineers choose between two near-wall strategies based on physics and budget:

- **Wall-function approach ($30 \le y_p^+ \le 100\text{--}300$):** places the first cell center directly inside the log-law region and bridges the unmeshed viscous and buffer layers algebraically using the log-law formula. This saves massive cell count and works well for attached high-$\mathrm{Re}$ pipe and duct flows, but **breaks down whenever the log law fails** (strong adverse pressure gradients, flow separation, impingement, or strong wall heat transfer).
- **Low-$\mathrm{Re}$ / wall-resolved approach ($y_p^+ \approx 1$, strictly $< 5$):** packs thin prism (inflation) layers right down into the viscous sublayer so the solver integrates the momentum and $k$-$\omega$ SST equations directly to the wall. Typically requires **15 to 30 prism layers** with a geometric growth ratio $G = 1.1\text{--}1.2$ so the stack spans the full boundary-layer thickness $\delta$.

> [!tip] Quick fact
> **Never place the first cell center in the buffer layer ($5 < y_p^+ < 30$)** when using standard wall functions or non-blended models. Modern $y^+$-insensitive ("enhanced" or "automatic") wall treatments blend the viscous and log laws to reduce buffer-layer error, yet targeting either $y_p^+ \approx 1$ or $y_p^+ \approx 50$ remains best practice.

### 6.3 Estimating first-cell height $\Delta y_1$ before running the solver

Because $\tau_w$ is unknown before running the simulation, first-cell height is estimated from flat-plate skin friction (using the turbulent correlation from [[External Flow, Boundary Layers, Drag and Lift]], Section 3.4, $C_{f,x} \approx 0.0592\,\mathrm{Re}_x^{-1/5}$, or Schlichting's $C_f = [2\log_{10}(\mathrm{Re}_x) - 0.65]^{-2.3}$):

$$\tau_w = \frac{1}{2} C_f \rho U_\infty^2, \qquad u_\tau = \sqrt{\frac{\tau_w}{\rho}} = U_\infty \sqrt{\frac{C_f}{2}}$$

$$y_p = \frac{y^+_{\text{target}} \, \mu}{\rho u_\tau}, \qquad \Delta y_1 = 2 y_p$$

Note the **factor of 2** between first cell-center distance $y_p$ and total first prism-layer height $\Delta y_1$ in cell-centered FVM codes (OpenFOAM, ANSYS Fluent). Forgetting this factor makes your actual $y^+$ half or double the target. After the first converged run, always plot the actual computed $y^+$ contour on all walls and adjust $\Delta y_1$ if needed.

![[cfd-06-law-of-the-wall-yplus.webp|480]]
*Universal law of the wall ($u^+$ vs. $y^+$) showing the linear viscous sublayer, the buffer-layer danger zone, the logarithmic region, and first-cell-center targets for wall-resolved ($y^+ \approx 1$) versus wall-function ($y^+ \approx 50$) meshes.*

> [!example] Worked Example 6. Sizing first-cell height $\Delta y_1$ and prism inflation layers
> Air ($\rho = 1.2\text{ kg/m}^3$, $\mu = 1.8 \times 10^{-5}\text{ Pa}\cdot\text{s}$, $\nu = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$) flows over a smooth flat plate of length $L = 1.5\text{ m}$ at free-stream velocity $U_\infty = 25.0\text{ m/s}$. Using the turbulent local skin-friction relation $C_{f,x} = 0.0592\,\mathrm{Re}_x^{-1/5}$ and boundary-layer thickness $\delta = 0.37\,x\,\mathrm{Re}_x^{-1/5}$ at $x = L$:
> (a) Compute $\mathrm{Re}_L$, $C_{f,L}$, wall shear stress $\tau_w$, and friction velocity $u_\tau$.
> (b) Compute the first cell-center height $y_p$ and full first-layer cell height $\Delta y_1 = 2 y_p$ for a wall-resolved $k$-$\omega$ SST mesh ($y^+ = 1$) and a wall-function $k$-$\varepsilon$ mesh ($y^+ = 50$).
> (c) If you extrude $N = 20$ prism layers starting at $\Delta y_1$ ($y^+ = 1$) with geometric growth ratio $G = 1.2$, compute the total prism stack height $H_{\text{prism}}$ and compare it against $\delta$.
>
> **Basis.** Smooth flat-plate turbulent correlations from [[External Flow, Boundary Layers, Drag and Lift]] (Section 3.4); cell-centered FVM mesh with $\Delta y_1 = 2 y_p$. Geometric series total height: $H_{\text{prism}} = \Delta y_1 \dfrac{G^N - 1}{G - 1}$.
>
> **Step 1: Compute $\mathrm{Re}_L$, $C_{f,L}$, $\tau_w$, and $u_\tau$.**
> $$\mathrm{Re}_L = \frac{U_\infty L}{\nu} = \frac{(25.0\text{ m/s})(1.5\text{ m})}{1.5 \times 10^{-5}\text{ m}^2/\text{s}} = 2.50 \times 10^6$$
> $$C_{f,L} = 0.0592\,(2.50 \times 10^6)^{-0.2} = 0.0592(0.05253) = 0.003110$$
> $$\tau_w = \frac{1}{2} C_{f,L} \rho U_\infty^2 = 0.5(0.003110)(1.2\text{ kg/m}^3)(25.0\text{ m/s})^2 = 1.166\text{ Pa}$$
> $$u_\tau = \sqrt{\frac{\tau_w}{\rho}} = \sqrt{\frac{1.166\text{ Pa}}{1.2\text{ kg/m}^3}} = 0.9858\text{ m/s}$$
>
> **Step 2: Compute $y_p$ and $\Delta y_1$ for $y^+ = 1$ and $y^+ = 50$.**
> - Wall-resolved ($y^+ = 1$):
> $$y_{p,1} = \frac{(1.0)(1.8 \times 10^{-5}\text{ Pa}\cdot\text{s})}{(1.2\text{ kg/m}^3)(0.9858\text{ m/s})} = 1.522 \times 10^{-5}\text{ m} = 15.2\ \mu\text{m}$$
> $$\Delta y_{1,\text{SST}} = 2 y_{p,1} = 30.4\ \mu\text{m} = 0.0304\text{ mm}$$
> - Wall-function ($y^+ = 50$):
> $$y_{p,50} = 50 \times 15.22\ \mu\text{m} = 0.761\text{ mm}, \qquad \Delta y_{1,k\varepsilon} = 2 y_{p,50} = 1.522\text{ mm}$$
>
> **Step 3: Check total prism stack height against turbulent boundary-layer thickness $\delta$.**
> $$H_{\text{prism}} = (0.03043\text{ mm})\frac{1.2^{20} - 1}{1.2 - 1} = (0.03043\text{ mm})\frac{38.3376 - 1}{0.2} = 5.68\text{ mm}$$
> $$\delta = 0.37 (1.5\text{ m}) (2.50 \times 10^6)^{-0.2} = 0.02915\text{ m} = 29.15\text{ mm}$$
> Twenty layers at $G = 1.2$ cover only $5.68 / 29.15 \approx 19.5\%$ of the full boundary layer; reaching $\delta \approx 29\text{ mm}$ requires about $29$ prism layers at $G = 1.2$.
>
> > [!success] Answer
> > (a) $\mathrm{Re}_L = 2.50 \times 10^6$, $C_{f,L} = 0.00311$, $\tau_w = 1.166\text{ Pa}$, $u_\tau = 0.9858\text{ m/s}$. (b) For $y^+ = 1$: $y_p = 15.2\ \mu\text{m}$, $\Delta y_1 = 30.4\ \mu\text{m}$; for $y^+ = 50$: $y_p = 0.761\text{ mm}$, $\Delta y_1 = 1.522\text{ mm}$. (c) 20 prism layers ($G = 1.2$) reach $H_{\text{prism}} = 5.68\text{ mm}$ versus $\delta = 29.15\text{ mm}$ (about 29 layers are needed to span $\delta$).

## 7. Mesh quality, boundary conditions, convergence, and V&V (Grid Convergence Index)

### 7.1 Mesh types and quality metrics

CFD meshes fall into three families: **structured hexahedral** (aligned with streamlines, lowest numerical diffusion, hard to generate on complex CAD), **unstructured tetrahedral/polyhedral** (automatic on complex CAD, polyhedral cells offer more neighbors and lower false diffusion than tetrahedra), and **hybrid prism-hex/tet** (structured inflation prisms on solid walls joined to unstructured volume cells, the standard industrial layout).

Poor cell shapes distort face-gradient interpolation and cause solver divergence. Four metrics govern mesh quality *(Versteeg & Malalasekera, Ch. 10; Ferziger, Peric & Street, Ch. 8)*:

- **Orthogonal quality** ($0$ worst to $1$ best; keep minimum $> 0.1$, ideally $> 0.2$): measures alignment between the cell-center connecting vector and the face normal.
- **Skewness** ($0$ equilateral/ideal to $1$ degenerate; keep maximum $< 0.85$, ideally $< 0.80$): measures how far a cell deviates from an ideal shape.
- **Aspect ratio** ($\Delta x / \Delta y$): high aspect ratios ($50\text{--}1000$) are acceptable *only* inside aligned boundary-layer prism cells where gradients run purely normal to the wall; keep bulk core cells near $1\text{--}5$.
- **Volume/size growth ratio:** keep adjacent cell size expansion $\le 1.2$ in high-gradient regions to preserve second-order spatial accuracy.

### 7.2 Boundary condition placement and convergence criteria

Every elliptic flow simulation requires consistent boundary conditions: typically **velocity or mass-flow inlet** paired with **static pressure outlet** (never specify fixed velocity at both inlet and outlet of an incompressible domain, or tiny rounding errors violate global mass conservation). Place outlets far enough downstream ($10\text{--}20$ diameters behind bluff bodies) so recirculating wakes reattach before the boundary; reversed flow across a pressure outlet feeds unphysical backflow values into the domain.

A common beginner error is stopping a simulation the instant scaled residuals drop to $10^{-3}$ or $10^{-4}$. **Iterative convergence requires three checks simultaneously**:
1. Scaled residuals drop by at least 3 to 4 orders of magnitude (typically $< 10^{-4}$ for continuity/momentum, $< 10^{-6}$ for energy).
2. Global **mass and energy imbalances** between inlets and outlets fall below $0.1\%$.
3. **Engineering quantities of interest** (drag $C_D$, lift $C_L$, pressure drop $\Delta p$, average wall Nusselt number $\overline{\mathrm{Nu}}$) flatten out with negligible change over hundreds of iterations.

### 7.3 Verification vs. Validation and the Grid Convergence Index (GCI)

ASME V&V 20-2009 separates CFD credibility into two distinct questions:
- **Verification ("solving the equations right"):** quantifying numerical error (iterative error, round-off, and mesh discretization error) relative to the exact solution of the chosen mathematical model.
- **Validation ("solving the right equations"):** comparing the verified simulation against physical experimental data to assess whether the chosen turbulence model and boundary assumptions represent reality.

To prove **grid independence** quantitatively rather than by eyeballing two meshes, ASME V&V 20-2009 adopts **Roache's Grid Convergence Index (GCI)** using **at least three systematically refined grids** (fine $N_1$, medium $N_2$, coarse $N_3$) *(ASME V&V 20-2009; Celik et al., 2008)*:

1. **Representative cell size $h$ and refinement ratio $r$:** in $D$ spatial dimensions ($D = 2$ or $3$), $h \propto N^{-1/D}$, so:
$$r_{21} = \frac{h_2}{h_1} = \left(\frac{N_1}{N_2}\right)^{1/D}, \qquad r_{32} = \frac{h_3}{h_2} = \left(\frac{N_2}{N_3}\right)^{1/D}$$
Keep $r \ge 1.3$ between grid levels so discretization changes rise clearly above iterative noise.
2. **Observed order of accuracy $p$:** with $\varepsilon_{32} = \phi_3 - \phi_2$ and $\varepsilon_{21} = \phi_2 - \phi_1$, when $r_{21} = r_{32} = r$ (constant refinement ratio) and convergence is monotonic ($\varepsilon_{32}/\varepsilon_{21} > 0$):
$$p = \frac{\ln|\varepsilon_{32} / \varepsilon_{21}|}{\ln r}$$
(When $r_{21} \ne r_{32}$, solve $p = \frac{1}{\ln r_{21}}\left[\ln|\varepsilon_{32}/\varepsilon_{21}| + q(p)\right]$ with $q(p) = \ln\frac{r_{21}^p - s}{r_{32}^p - s}$ and $s = \text{sign}(\varepsilon_{32}/\varepsilon_{21})$ by fixed-point iteration.)
3. **Richardson-extrapolated value $\phi_{\text{ext}}^{21}$** (estimate at zero cell size $h \to 0$):
$$\phi_{\text{ext}}^{21} = \frac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1}$$
4. **Fine-grid Grid Convergence Index ($\text{GCI}_{21}$):**
$$e_a^{21} = \left|\frac{\phi_1 - \phi_2}{\phi_1}\right|, \qquad \text{GCI}_{21} = \frac{F_s \, e_a^{21}}{r_{21}^p - 1}$$
Use safety factor **$F_s = 1.25$** for a verified three-grid study (and **$F_s = 3.0$** if only two grids are available with an assumed formal order $p$).
5. **Asymptotic range check:** verify that the solutions lie in the asymptotic convergence range by checking:
$$\frac{\text{GCI}_{32}}{r_{21}^p \, \text{GCI}_{21}} \approx 1$$

> [!tip] Quick fact
> A two-grid mesh comparison cannot measure the observed order of accuracy $p$, so ASME V&V 20 requires safety factor **$F_s = 3.0$** on two grids versus **$F_s = 1.25$** on three or more grids. Always run at least three systematically refined meshes with $r \ge 1.3$.

![[cfd-07-gci-convergence.webp|480]]
*Left: Iterative residual decay alongside drag-coefficient monitor stabilization (showing that residuals alone can plateau before $C_D$ settles). Right: Three-grid Richardson extrapolation of $C_D$ vs. $(h/h_1)^p$ with fine-grid $\text{GCI}_{21}$ uncertainty band (Worked Example 7).*

> [!example] Worked Example 7. ASME V&V 20 three-grid GCI study on drag coefficient *(Following ASME V&V 20-2009 / Celik et al., 2008)*
> A 3D RANS simulation predicts the drag coefficient $C_D$ of a bluff body on three systematically refined grids:
> - Coarse grid ($N_3 = 50{,}000$ cells): $\phi_3 = 0.3420$
> - Medium grid ($N_2 = 150{,}000$ cells): $\phi_2 = 0.3185$
> - Fine grid ($N_1 = 450{,}000$ cells): $\phi_1 = 0.3065$
>
> Compute: (a) the refinement ratios $r_{21}$ and $r_{32}$, (b) the observed order of accuracy $p$, (c) the Richardson-extrapolated drag coefficient $C_{D,\text{ext}}^{21}$, (d) the fine-grid and medium-grid convergence indices $\text{GCI}_{21}$ and $\text{GCI}_{32}$ ($F_s = 1.25$), and (e) the asymptotic range ratio.
>
> **Basis.** 3D mesh ($D = 3$), $h \propto N^{-1/3}$, monotonic convergence ($\varepsilon_{32}$ and $\varepsilon_{21}$ share the same sign), ASME V&V 20 three-grid safety factor $F_s = 1.25$.
>
> **Step 1: Compute grid refinement ratios.**
> $$r_{21} = \left(\frac{N_1}{N_2}\right)^{1/3} = \left(\frac{450{,}000}{150{,}000}\right)^{1/3} = 3^{1/3} = 1.44225$$
> $$r_{32} = \left(\frac{N_2}{N_3}\right)^{1/3} = \left(\frac{150{,}000}{50{,}000}\right)^{1/3} = 3^{1/3} = 1.44225$$
> Both exceed the ASME recommended minimum of $1.3$.
>
> **Step 2: Compute solution differences and observed order $p$.**
> $$\varepsilon_{32} = \phi_3 - \phi_2 = 0.3420 - 0.3185 = 0.0235$$
> $$\varepsilon_{21} = \phi_2 - \phi_1 = 0.3185 - 0.3065 = 0.0120$$
> Since $r_{21} = r_{32} = 1.44225$ and convergence is monotonic:
> $$p = \frac{\ln|\varepsilon_{32} / \varepsilon_{21}|}{\ln r} = \frac{\ln(0.0235 / 0.0120)}{\ln(1.44225)} = \frac{\ln(1.95833)}{0.36620} = \frac{0.67209}{0.36620} = 1.835$$
> The observed order $p = 1.84$ is close to the formal second-order accuracy ($p = 2$) of the discretization.
>
> **Step 3: Compute Richardson-extrapolated $C_{D,\text{ext}}^{21}$.**
> $$r_{21}^p = (1.44225)^{1.8353} = 1.95833$$
> $$C_{D,\text{ext}}^{21} = \frac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1} = \frac{(1.95833)(0.3065) - 0.3185}{1.95833 - 1} = \frac{0.60023 - 0.3185}{0.95833} = 0.2940$$
>
> **Step 4: Compute approximate relative errors and $\text{GCI}_{21}$, $\text{GCI}_{32}$.**
> $$e_a^{21} = \left|\frac{0.3065 - 0.3185}{0.3065}\right| = 0.03915 = 3.915\%$$
> $$\text{GCI}_{21} = \frac{F_s \, e_a^{21}}{r_{21}^p - 1} = \frac{1.25 \times 3.915\%}{1.95833 - 1} = 5.11\%$$
> $$e_a^{32} = \left|\frac{0.3185 - 0.3420}{0.3185}\right| = 0.07378 = 7.378\%$$
> $$\text{GCI}_{32} = \frac{1.25 \times 7.378\%}{1.95833 - 1} = 9.62\%$$
>
> **Step 5: Verify the asymptotic range.**
> $$\frac{\text{GCI}_{32}}{r_{21}^p \, \text{GCI}_{21}} = \frac{9.624\%}{(1.95833)(5.107\%)} = \frac{9.624}{10.001} = 0.962 \approx 1.0$$
> The three meshes sit solidly inside the asymptotic convergence range; the fine-grid prediction is reported as $C_D = 0.3065 \pm 5.1\%$ (or refined one more level if $< 2\%$ uncertainty is required).
>
> > [!success] Answer
> > (a) $r_{21} = r_{32} = 1.442$. (b) $p = 1.84$. (c) $C_{D,\text{ext}}^{21} = 0.2940$. (d) $\text{GCI}_{21} = 5.11\%$, $\text{GCI}_{32} = 9.62\%$. (e) Asymptotic ratio $= 0.962 \approx 1.0$ (asymptotic convergence confirmed).

## 8. Self-checks

> [!question]- 1. Why does the Finite Volume Method guarantee global mass and energy conservation even on a coarse unstructured mesh, whereas standard Finite Difference stencils on stretched grids may not?
> > [!success]- Answer
> > FVM integrates the conservative (divergence) form over each control volume and applies Gauss's divergence theorem to express transport as face fluxes. Every internal face is shared by two adjacent cells with equal and opposite outward area vectors, so internal fluxes cancel identically when summed over the domain, regardless of cell size or polyhedral shape.

> [!question]- 2. A 1D steady convection-diffusion mesh has $\rho = 1.2\text{ kg/m}^3$, $u = 4.0\text{ m/s}$, $\Gamma = 0.05\text{ kg/(m}\cdot\text{s)}$, and $\Delta x = 0.04\text{ m}$. Can you safely run Central Differencing (CDS) without spatial oscillations?
> > [!success]- Answer
> > Compute the cell Peclet number: $\mathrm{Pe} = \rho u \Delta x / \Gamma = (1.2)(4.0)(0.04) / 0.05 = 3.84$. Because $\mathrm{Pe} = 3.84 > 2$, the east neighbor coefficient $a_E = D(1 - \mathrm{Pe}/2)$ becomes negative and CDS can produce non-physical wiggles. You need a bounded scheme (SOU with limiter, Hybrid, TVD) or a finer mesh ($\Delta x \le 2\Gamma/(\rho u) = 0.0208\text{ m}$).

> [!question]- 3. Why does a colocated grid with central-differenced pressure gradients allow checkerboard pressure oscillations, and what are the two standard fixes?
> > [!success]- Answer
> > Central differencing at cell $i$ uses $(p_{i+1} - p_{i-1})/(2\Delta x)$, which skips $p_i$ altogether. An alternating pressure field ($100, 200, 100, 200$) produces zero discrete pressure gradient at every cell and decouples pressure from velocity. The two fixes are a **staggered grid** (storing velocities on cell faces so $u_e$ feels $p_P - p_E$) and **Rhie-Chow momentum interpolation** on colocated unstructured meshes.

> [!question]- 4. A colleague says: "My transient CFD run uses implicit BDF2 time stepping, so I can set the time step to give $\mathrm{Co} = 25$ and still capture vortex shedding accurately." What is wrong with that reasoning?
> > [!success]- Answer
> > Implicit time stepping guarantees numerical **stability** (the run will not blow up at $\mathrm{Co} = 25$), but it does **not** guarantee temporal **accuracy**. At $\mathrm{Co} = 25$, a vortex moves 25 cells in a single time step and smears out the shedding frequency and amplitude. Resolving unsteady wakes requires keeping $\mathrm{Co} \approx 1$ or lower in the wake.

> [!question]- 5. Why is the standard $k$-$\varepsilon$ model unreliable for predicting stall on an airfoil or separation in a diffuser, and why does Menter $k$-$\omega$ SST perform better?
> > [!success]- Answer
> > Standard $k$-$\varepsilon$ over-predicts turbulent kinetic energy near stagnation points and cannot integrate cleanly through the viscous sublayer under adverse pressure gradients, which delays or suppresses predicted separation. Menter $k$-$\omega$ SST blends $k$-$\omega$ near walls (accurate through $y^+ \approx 1$) with $k$-$\varepsilon$ in the free stream (avoiding inlet $\omega$ sensitivity) and applies a shear-stress limiter to cap eddy viscosity in adverse pressure gradients.

> [!question]- 6. Your wall-resolved $k$-$\omega$ SST simulation reports wall $y^+ = 14$ over most of an airfoil surface. Is this acceptable? What should you change?
> > [!success]- Answer
> > No. $y^+ = 14$ places the first cell center squarely inside the **buffer layer** ($5 \le y^+ \le 30$), where neither the viscous sublayer relation nor the log-law holds cleanly. Shrink the first prism-layer height $\Delta y_1$ by roughly a factor of $14$ so that $y^+ \approx 1$ across the wall.

> [!question]- 7. A CFD report claims "grid independence" because doubling the cell count in 3D from $100{,}000$ to $200{,}000$ cells changed the pressure drop by $1.8\%$. Identify two flaws in this claim under ASME V&V 20.
> > [!success]- Answer
> > First, doubling 3D cell count gives a refinement ratio $r = 2^{1/3} = 1.26$, which is below the ASME recommended minimum of $r \ge 1.3$ (at least $2.2\times$ cells in 3D). Second, two grids cannot measure the observed order of accuracy $p$, so the report must use a conservative safety factor $F_s = 3.0$ rather than $1.25$ and cannot verify whether the solution is in the asymptotic convergence range.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Cell Peclet number and convection-diffusion scheme check
- **Spot it:** Given $\rho, u, \Gamma, \Delta x$ (or $F$ and $D$) and asked whether CDS is bounded, or asked for upwind numerical diffusivity.
- **3-Minute Steps:**
  1. Compute $F = \rho u$ and $D = \Gamma / \Delta x$ (both in $\text{kg/(m}^2\cdot\text{s)}$).
  2. Compute $\mathrm{Pe} = F / D = \rho u \Delta x / \Gamma$.
  3. Compare $|\mathrm{Pe}|$ against $2$: bounded CDS requires $|\mathrm{Pe}| \le 2$; if $|\mathrm{Pe}| > 2$, $a_E = D - F/2 < 0$ (oscillations).
  4. For 1D FUD false diffusion, compute $\Gamma_{\text{num}} = \frac{1}{2}\rho |u| \Delta x$.
- **Traps & conventions:** Do not confuse cell Peclet number ($\Delta x$) with global domain Peclet number ($L = N \Delta x$).
- **Sanity check:** If $\Gamma_{\text{num}} > \Gamma$, FUD is adding more artificial smearing than the physical fluid diffusion.

### Pattern 2: Unsteady CFL and diffusive time-step sizing
- **Spot it:** Given max velocity $U_{\max}$, smallest cell size $\Delta x$, kinematic viscosity $\nu$, and target Courant number $\mathrm{Co}$.
- **3-Minute Steps:**
  1. Compute convective step $\Delta t_{\text{conv}} = \mathrm{Co}\,\Delta x / U_{\max}$.
  2. If explicit diffusion is checked, compute $\Delta t_{\text{diff}} = 0.5 (\Delta x)^2 / \nu$ (1D) or $(\Delta x)^2 / (6\nu)$ (3D).
  3. Select the smaller $\Delta t$ for explicit stability (or $\mathrm{Co} \le 1$ for implicit unsteady accuracy).
- **Traps & conventions:** Convert $\Delta x$ from mm to m before dividing; in 2D/3D, diffusive limit tightens from $1/2$ to $1/4$ or $1/6$.
- **Sanity check:** For high-$\mathrm{Re}$ air/water flows on mm-scale cells, $\Delta t_{\text{conv}}$ is typically orders of magnitude smaller than $\Delta t_{\text{diff}}$.

### Pattern 3: Turbulence inlet boundary values ($k, \varepsilon, \omega$) and eddy viscosity $\mu_t$
- **Spot it:** Given duct $D_h$, velocity $U$, fluid $\rho, \mu$, and asked for inlet $k, \varepsilon, \omega$, $\mu_t$, or Kolmogorov scales $\eta, \tau_\eta$.
- **3-Minute Steps:**
  1. Compute $\mathrm{Re} = U D_h / \nu$ and $I = 0.16\,\mathrm{Re}^{-1/8}$ (if $I$ is not given).
  2. Compute $k = \frac{3}{2}(U I)^2$ and $l_t = 0.07 D_h$.
  3. Compute $\varepsilon = C_\mu^{3/4} k^{3/2} / l_t$ ($C_\mu = 0.09$), $\omega = \varepsilon / (C_\mu k)$, and $\mu_t = \rho C_\mu k^2 / \varepsilon = \rho k / \omega$.
  4. For Kolmogorov scales: $\eta = (\nu^3/\varepsilon)^{1/4}$, $\tau_\eta = (\nu/\varepsilon)^{1/2}$, $u_\eta = (\nu \varepsilon)^{1/4}$.
- **Traps & conventions:** Check whether $l_t$ is defined with or without $C_\mu^{3/4}$ (ANSYS Fluent uses $\varepsilon = C_\mu^{3/4} k^{3/2}/l_t$ with $l_t = 0.07 D_h$).
- **Sanity check:** In fully turbulent internal flow, $\mu_t / \mu$ is typically $100$ to $1000$ (never $< 1$ in the bulk core), and $\eta$ is typically $10\text{--}500\ \mu\text{m}$.

### Pattern 4: First-cell height $\Delta y_1$ from target $y^+$
- **Spot it:** Given $U_\infty, L, \rho, \mu$ (or $\tau_w$) and target $y^+$ ($1$ for wall-resolved SST, $30\text{--}100$ for wall functions).
- **3-Minute Steps:**
  1. Compute $\mathrm{Re}_x = \rho U_\infty x / \mu$ and $C_f$ (e.g., $0.0592\,\mathrm{Re}_x^{-1/5}$ for smooth flat plate).
  2. Compute $\tau_w = \frac{1}{2} C_f \rho U_\infty^2$ and $u_\tau = \sqrt{\tau_w / \rho}$.
  3. Compute first cell-center height $y_p = y^+_{\text{target}} \mu / (\rho u_\tau)$.
  4. Multiply by $2$ for full first prism-layer height in cell-centered FVM: $\Delta y_1 = 2 y_p$.
- **Traps & conventions:** Forgetting the factor of $2$ between $y_p$ and $\Delta y_1$ is the #1 meshing slip. Never target $5 < y^+ < 30$.
- **Sanity check:** For air at $20\text{--}30\text{ m/s}$ over a $1\text{--}2\text{ m}$ surface, $y^+ = 1$ gives $\Delta y_1 \approx 20\text{--}40\ \mu\text{m}$.

### Pattern 5: Three-grid ASME V&V 20 Richardson extrapolation and GCI
- **Spot it:** Given 3 cell counts ($N_1 > N_2 > N_3$) and 3 corresponding outputs ($\phi_1, \phi_2, \phi_3$).
- **3-Minute Steps:**
  1. Compute $r_{21} = (N_1/N_2)^{1/D}$ and $r_{32} = (N_2/N_3)^{1/D}$ ($D = 2$ for 2D, $3$ for 3D).
  2. Compute $\varepsilon_{32} = \phi_3 - \phi_2$ and $\varepsilon_{21} = \phi_2 - \phi_1$. For equal $r$, $p = \ln|\varepsilon_{32}/\varepsilon_{21}| / \ln r$.
  3. Compute $\phi_{\text{ext}}^{21} = (r_{21}^p \phi_1 - \phi_2) / (r_{21}^p - 1)$.
  4. Compute $e_a^{21} = |(\phi_1 - \phi_2)/\phi_1|$ and $\text{GCI}_{21} = F_s e_a^{21} / (r_{21}^p - 1)$ with $F_s = 1.25$ (3 grids) or $3.0$ (2 grids).
  5. Check asymptotic range: $\text{GCI}_{32} / (r_{21}^p \text{GCI}_{21}) \approx 1$.
- **Traps & conventions:** Using $N_1/N_2$ directly as $r$ instead of taking the cube root in 3D (or square root in 2D) ruins $p$ and $\text{GCI}$.
- **Sanity check:** For a second-order solver on smooth grids, $p$ typically falls between $1.2$ and $2.1$, and $\phi_{\text{ext}}^{21}$ continues the monotonic trend beyond $\phi_1$.

## Appendix A. Formula sheet

### Finite Volume discretization and stability

| Quantity | Formula | Units / Notes |
|---|---|---|
| General scalar transport | $\dfrac{\partial (\rho \phi)}{\partial t} + \nabla \cdot (\rho \phi \mathbf{V}) = \nabla \cdot (\Gamma \nabla \phi) + S_\phi$ | Conservative form |
| Gauss divergence (FVM) | $\int_{V_P} \nabla \cdot \mathbf{J}\,dV = \sum_f \mathbf{J}_f \cdot \mathbf{A}_f$ | Exact internal flux cancellation |
| Convective flux & conductance | $F = \rho u, \quad D = \Gamma / \Delta x$ | $\text{kg/(m}^2\cdot\text{s)}$ |
| Cell Peclet number | $\mathrm{Pe} = \dfrac{F}{D} = \dfrac{\rho u \Delta x}{\Gamma}$ | CDS bounded iff $|\mathrm{Pe}| \le 2$ |
| 1D FUD false diffusivity | $\Gamma_{\text{num}} = \dfrac{1}{2}\rho |u| \Delta x$ | $\text{kg/(m}\cdot\text{s)}$ |
| SIMPLE velocity correction | $u_e = u_e^* + d_e(p_P' - p_E'), \quad d_e = A_e / a_e$ | $p = p^* + \alpha_p p'$ ($\alpha_p \approx 0.2\text{--}0.3$) |
| Convective CFL number | $\mathrm{Co} = \dfrac{|u|\,\Delta t}{\Delta x}$ | Explicit stable $\mathrm{Co} \le 1$; keep $\le 1$ for transient accuracy |
| Diffusive stability number | $r = \dfrac{\nu_{\text{eff}}\,\Delta t}{(\Delta x)^2}$ | Explicit stable $r \le 1/2$ (1D), $1/4$ (2D), $1/6$ (3D) |

### Turbulence physics, RANS, LES, and near-wall $y^+$

| Quantity | Formula | Units / Notes |
|---|---|---|
| Kolmogorov microscales | $\eta = (\nu^3/\varepsilon)^{1/4}, \quad \tau_\eta = (\nu/\varepsilon)^{1/2}, \quad u_\eta = (\nu \varepsilon)^{1/4}$ | $\text{m}$, $\text{s}$, $\text{m/s}$ |
| Inertial energy spectrum | $E(\kappa) = C_K \varepsilon^{2/3} \kappa^{-5/3}$ | $C_K \approx 1.5$ |
| 3D DNS cell scaling | $N_{\text{DNS}} \sim \mathrm{Re}^{9/4}$ | Total work $\sim \mathrm{Re}^3$ |
| Turbulent kinetic energy | $k = \frac{1}{2}(\overline{u'^2} + \overline{v'^2} + \overline{w'^2}) = \frac{3}{2}(UI)^2$ | $\text{m}^2/\text{s}^2$; isotropic inlet $I \approx 0.16\,\mathrm{Re}^{-1/8}$ |
| Boussinesq hypothesis | $-\rho \overline{u_i' u_j'} = 2\mu_t S_{ij} - \frac{2}{3}\rho k \delta_{ij}$ | $\text{Pa}$ |
| Standard $k$-$\varepsilon$ eddy viscosity | $\mu_t = \rho C_\mu k^2 / \varepsilon$ | $C_\mu = 0.09, C_{1\varepsilon} = 1.44, C_{2\varepsilon} = 1.92, \sigma_k = 1.0, \sigma_\varepsilon = 1.3$ |
| $k$-$\omega$ eddy viscosity | $\mu_t = \rho k / \omega, \quad \omega = \varepsilon / (C_\mu k)$ | $\omega$ in $\text{s}^{-1}$ |
| LES Smagorinsky SGS viscosity | $\nu_{\text{sgs}} = (C_s \Delta)^2 |\bar{S}|, \quad \Delta = V_{\text{cell}}^{1/3}$ | $C_s \approx 0.10\text{--}0.17$ |
| Friction velocity & wall units | $u_\tau = \sqrt{\tau_w/\rho}, \quad y^+ = \rho u_\tau y / \mu, \quad u^+ = \bar{u}/u_\tau$ | First cell height $\Delta y_1 = 2 y_p$ |
| Universal law of the wall | $u^+ = y^+$ ($y^+ < 5$); $u^+ = \frac{1}{\kappa}\ln y^+ + B$ ($30 \le y^+ \le 300$) | $\kappa = 0.41$, $B = 5.0\text{--}5.2$ |
| Prism stack thickness | $H_{\text{prism}} = \Delta y_1 \dfrac{G^N - 1}{G - 1}$ | $G = 1.1\text{--}1.2$, $N = 15\text{--}30$ |

### ASME V&V 20 Grid Convergence Index (GCI)

| Quantity | Formula | Units / Notes |
|---|---|---|
| Representative cell size & ratio | $h \propto N^{-1/D}, \quad r_{21} = (N_1/N_2)^{1/D}$ | Keep $r \ge 1.3$ |
| Observed order (equal $r$) | $p = \dfrac{\ln|\varepsilon_{32}/\varepsilon_{21}|}{\ln r}$ | $\varepsilon_{32} = \phi_3 - \phi_2$, $\varepsilon_{21} = \phi_2 - \phi_1$ |
| Richardson extrapolation | $\phi_{\text{ext}}^{21} = \dfrac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1}$ | Zero-grid-size estimate |
| Grid Convergence Index | $\text{GCI}_{21} = \dfrac{F_s \, e_a^{21}}{r_{21}^p - 1}, \quad e_a^{21} = \left|\dfrac{\phi_1 - \phi_2}{\phi_1}\right|$ | $F_s = 1.25$ (3+ grids), $3.0$ (2 grids) |
| Asymptotic range check | $\dfrac{\text{GCI}_{32}}{r_{21}^p \, \text{GCI}_{21}} \approx 1$ | Confirms asymptotic regime |

## Appendix B. Board traps

1. **Treating eddy viscosity $\mu_t$ as a constant fluid property.** Molecular $\mu$ depends on fluid and temperature; $\mu_t$ depends on local turbulence intensity and length scale and drops to zero at solid walls.
2. **Using First-Order Upwind (FUD) for final production runs.** FUD converges easily because it adds artificial viscosity $\Gamma_{\text{num}} = \frac{1}{2}\rho |u| \Delta x$, which can smear shear layers and over-predict pressure drop by 20% to 50% on coarse grids. Always switch momentum and energy to Second-Order Upwind (SOU) or QUICK for final answers.
3. **Confusing first cell-center distance $y_p$ with first cell height $\Delta y_1$.** In cell-centered FVM solvers, $y^+$ is evaluated at the cell center $y_p = \Delta y_1 / 2$. Entering $y_p$ directly as the prism layer thickness cuts your intended $y^+$ in half.
4. **Landing $y^+$ inside the buffer layer ($5 < y^+ < 30$).** Both standard wall functions and viscous-sublayer assumptions lose accuracy in the buffer zone. Target $y^+ \approx 1$ for wall-resolved $k$-$\omega$ SST or $30 < y^+ < 100$ for wall-function $k$-$\varepsilon$.
5. **Assuming residual convergence equals physical convergence.** Residuals can plateau at $10^{-4}$ while drag, lift, or outlet temperature is still drifting. Always monitor global mass imbalance ($< 0.1\%$) and engineering quantities of interest.
6. **Confusing iterative convergence with grid independence.** Driving residuals to $10^{-8}$ on a coarse mesh only gives you an exact solution to a coarse, inaccurate discretization. You must perform a multi-grid study (GCI).
7. **Using cell-count ratio $N_1/N_2$ directly as refinement ratio $r$ in GCI.** In 3D, $r = (N_1/N_2)^{1/3}$; doubling cells gives only $r = 1.26$, below the ASME minimum $r = 1.3$ ($N_1/N_2 \ge 2.2$).
8. **Using $F_s = 1.25$ on a two-grid study.** Without a third grid to measure the observed order $p$, Roache's GCI requires $F_s = 3.0$.
9. **Assuming implicit time stepping permits large $\mathrm{Co}$ in unsteady wakes or LES.** Implicit BDF2 will stay numerically stable at $\mathrm{Co} = 20$, but temporal truncation error will wipe out vortex shedding and acoustic fluctuations.
10. **Applying standard $k$-$\varepsilon$ to strongly swirling or separated flows.** Standard $k$-$\varepsilon$ assumes isotropic eddy viscosity and delays separation; use $k$-$\omega$ SST for separation or RSM/LES for strong swirl.
11. **Placing a pressure outlet inside a recirculation zone.** Reversed flow across a pressure outlet pulls guessed backflow turbulence and temperature into the wake and corrupts drag and heat transfer. Extend the outlet $10\text{--}20$ diameters downstream.
12. **Fixing velocity on both inlet and outlet of an incompressible domain.** Over-constraining velocity at both ends prevents the pressure-correction equation from balancing tiny numerical mass discrepancies and causes divergence.

## Appendix C. Source index

### Authoritative engineering references

| Reference | Chapters / Sections | Pack sections |
|---|---|---|
| Versteeg, H. K., & Malalasekera, W., *An Introduction to Computational Fluid Dynamics: The Finite Volume Method*, 2nd ed. (Pearson Prentice Hall, 2007) | Ch. 2 (Conservation laws & PDEs), Ch. 3 (Turbulence modeling), Ch. 4–5 (FVM diffusion & convection-diffusion), Ch. 6 (SIMPLE family), Ch. 8 (Unsteady FVM), Ch. 10 (V&V) | Sections 1–7, Worked Examples 1–5 |
| Ferziger, J. H., Peric, M., & Street, R. L., *Computational Methods for Fluid Dynamics*, 4th ed. (Springer, 2020) | Ch. 1–4 (FVM conservation, numerical diffusion), Ch. 7 (Rhie-Chow & pressure coupling), Ch. 8–9 (Meshes, RANS, LES, DNS) | Sections 1–5, 7 |
| Patankar, S. V., *Numerical Heat Transfer and Fluid Flow* (Hemisphere/CRC Press, 1980) | Ch. 4–6 (Control-volume balance, Peclet number, Scarborough criterion, staggered grid, SIMPLE) | Sections 1–3 |
| Pope, S. B., *Turbulent Flows* (Cambridge University Press, 2000) | Ch. 4–7 (Reynolds decomposition, Kolmogorov cascade, law of the wall), Ch. 10–13 ($k$-$\varepsilon$, RSM, LES Smagorinsky) | Sections 4–6, Worked Examples 4–5 |
| Wilcox, D. C., *Turbulence Modeling for CFD*, 3rd ed. (DCW Industries, 2006) | Ch. 2–4 (RANS closure, Spalart-Allmaras, Wilcox $k$-$\omega$, Menter SST, near-wall $y^+$) | Sections 4–6 |
| ASME V&V 20-2009, *Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer* (and Celik et al., *J. Fluids Eng.* 130(7), 2008) | Three-grid Richardson extrapolation, Grid Convergence Index (GCI), safety factors $F_s = 1.25 / 3.0$, asymptotic range check | Section 7, Worked Example 7 |

### Figure inventory (`Images/`)

| File | Section | Description and data basis |
|---|---|---|
| `cfd-01-fvm-control-volume.webp` | Section 1 | 2D finite volume cell $P$ with neighbors $W, E, S, N$, shared internal face $e$, and exact flux cancellation under Gauss's divergence theorem |
| `cfd-02-convection-diffusion-schemes.webp` | Section 2 | Computed 5-cell 1D convection-diffusion comparison at $\mathrm{Pe} = 2.5$ (Worked Example 2: Exact vs. CDS vs. FUD) and $a_E/D$ vs. $\mathrm{Pe}$ curve |
| `cfd-03-staggered-simple-loop.webp` | Section 3 | Colocated checkerboard pressure decoupling vs. staggered face-velocity grid and the five-step SIMPLE iteration loop |
| `cfd-04-energy-cascade-scales.webp` | Section 4 | Log-log Kolmogorov energy spectrum $E(\kappa)$ with $\kappa^{-5/3}$ inertial subrange and RANS/LES/DNS resolution cutoffs |
| `cfd-05-turbulence-model-hierarchy.webp` | Section 5 | Computational cost vs. resolved turbulence physics hierarchy from zero-equation mixing length through $k$-$\omega$ SST, RSM, DES, LES, and DNS |
| `cfd-06-law-of-the-wall-yplus.webp` | Section 6 | Semi-log universal law of the wall ($u^+$ vs. $y^+$) with Spalding composite profile, viscous/buffer/log zones, and wall-resolved vs. wall-function targets |
| `cfd-07-gci-convergence.webp` | Section 7 | Iterative residual decay paired with $C_D$ monitor stabilization, plus three-grid Richardson extrapolation and $\text{GCI}_{21}$ error band (Worked Example 7) |
