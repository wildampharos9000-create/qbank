---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Second law, entropy & availability"
subtopic:
  - "Entropy & availability"
semester: 2nd Year - 1st Semester
board-subject: PIPE
status: unread
concepts:
  - Zero-power paradox of the reversible Carnot limit
  - Local equilibrium hypothesis and Gibbs local relation
  - Continuous entropy production density and conjugate flux-force pairs
  - Linear phenomenological equations and Onsager reciprocal relations
  - Curie-Prigogine symmetry principle and Prigogine minimum entropy production
  - Thermoelectricity (Seebeck, Peltier, Thomson effects), Kelvin relations, and figure of merit ZT
  - Endoreversible heat engine model and Curzon-Ahlborn efficiency at maximum power
  - Power-efficiency loops with parasitic heat leaks and ecological optimization
  - Entropy Generation Minimization (EGM) and optimal conductance allocation
sources:
  - "F. L. Curzon and B. Ahlborn, 'Efficiency of a Carnot engine at maximum power output,' American Journal of Physics 43, 22-24 (1975)"
  - "Adrian Bejan, Entropy Generation Minimization: The Method of Thermodynamic Optimization of Finite-Size Systems and Finite-Time Processes (CRC Press, 1996)"
  - "S. R. de Groot and P. Mazur, Non-Equilibrium Thermodynamics (North-Holland / Dover, 1962)"
  - "Herbert B. Callen, Thermodynamics and an Introduction to Thermostatistics, 2nd ed. (Wiley, 1985), Ch. 14"
  - "Prior prerequisite pack: [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]]"
tags:
  - Second-law-entropy-and-availability
  - Non-equilibrium-thermodynamics
  - Finite-time-thermodynamics
  - Curzon-Ahlborn-efficiency
  - Onsager-relations
  - Optional-enrichment
needs:
  - "[[Exergy, Availability, Irreversibility, and Second-Law Efficiency]]"
---

# Non-Equilibrium Thermodynamics and Finite-Time Heat Engine Limits (optional)

> [!abstract] Overview
> - **Section 1 (Why classical equilibrium limits fail for real rates):** the zero-power paradox of the Carnot engine, finite-rate heat transfer, and the bridge from global exergy destruction to local transport rates.
> - **Section 2 (Local equilibrium and continuous entropy production):** the local equilibrium hypothesis, continuous entropy production density $\sigma = \sum_k J_k X_k \ge 0$, conjugate fluxes and forces, and Worked Example 1.
> - **Section 3 (Linear irreversible thermodynamics and Onsager reciprocal relations):** phenomenological matrix $L_{ij}$, Onsager symmetry $L_{ij} = L_{ji}$, Second-Law stability bounds, Curie-Prigogine symmetry, Prigogine minimum entropy production, and Worked Example 2.
> - **Section 4 (Thermoelectricity and coupled transport applications):** Seebeck, Peltier, and Thomson effects, derivation of Kelvin's relations from Onsager symmetry, thermoelectric figure of merit $ZT$, and Worked Example 3.
> - **Section 5 (Finite-time thermodynamics and the Curzon-Ahlborn limit):** the endoreversible heat engine model, full derivation of maximum power and $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$, real power-plant benchmarks, and Worked Example 4.
> - **Section 6 (Power-efficiency trade-offs, heat leaks, and Entropy Generation Minimization):** closed power-efficiency loops, Angulo-Brown ecological optimization, endoreversible refrigerators, Bejan's optimal conductance allocation, and Worked Example 5.
> - **Section 7, Solving Guide, and Appendices A-C:** six self-checks, four 3-minute problem patterns, formula sheet, ten engineering traps, and source/figure index.

**Sources.** Primary theoretical and engineering references: F. L. Curzon and B. Ahlborn, *American Journal of Physics* 43, 22-24 (1975), cited as *(Curzon & Ahlborn 1975, p. 22)*; Adrian Bejan, *Entropy Generation Minimization* (CRC Press, 1996), cited as *(Bejan 1996)*; S. R. de Groot and P. Mazur, *Non-Equilibrium Thermodynamics* (1962), cited as *(de Groot & Mazur 1962)*; Herbert B. Callen, *Thermodynamics and an Introduction to Thermostatistics*, 2nd ed. (Wiley, 1985), Ch. 14, cited as *(Callen 1985, Ch. 14)*.

**How to read this pack.** Sections 1 through 4 develop continuous non-equilibrium thermodynamics for spatial gradients and coupled transport processes (heat, mass, and electric charge). Sections 5 and 6 shift to finite-time cyclic devices, deriving realistic power-plant efficiency bounds and heat-exchanger sizing rules.

**Assumed background.** This pack builds directly on [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]] (global entropy generation $S_{\text{gen}}$, the Gouy-Stodola theorem $X_{\text{destroyed}} = T_0 S_{\text{gen}}$, Carnot thermal efficiency $\eta_{\text{th,rev}} = 1 - T_L/T_H$, and Second-Law efficiency $\eta_{II}$).

---

## 1. Why classical equilibrium limits fail for real rates

### 1.1 The zero-power paradox of the Carnot engine

Classical thermodynamics evaluates heat engines using quasi-static, internally and externally reversible cycles. In [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]], the reversible Carnot limit sets the ceiling on thermal efficiency between a hot reservoir at $T_H$ and a cold reservoir at $T_L$:

$$\eta_C = 1 - \frac{T_L}{T_H}$$

An engineer designing a real steam turbine or geothermal power plant immediately runs into a practical problem with $\eta_C$. Heat transfer between a reservoir and a working fluid requires a nonzero temperature difference $\Delta T > 0$. By Newton's law of cooling or Fourier's law, the heat rate $\dot{Q} = K \Delta T$ vanishes whenever $\Delta T \to 0$, unless the thermal conductance $K = UA$ (heat-transfer coefficient times surface area) is infinite.

If you force a Carnot engine to operate reversibly so that its working fluid matches $T_H$ during heat addition and $T_L$ during heat rejection, the cycle must run infinitely slowly ($t_{\text{cycle}} \to \infty$) or use an infinitely large boiler and condenser ($A \to \infty$). In either case, **a true reversible Carnot engine produces zero net power** ($\dot{W} = 0$).

> [!tip] Quick fact
> Classical equilibrium thermodynamics bounds **efficiency** ($\eta \le \eta_C$), which occurs at **zero power** ($\dot{W} = 0$). Finite-time thermodynamics couples the Second Law with finite heat-transfer rates to bound **efficiency at maximum power** ($\eta_{\text{CA}} < \eta_C$). *(Curzon & Ahlborn 1975, p. 22)*

### 1.2 From global exergy destruction to local transport rates

In [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]], irreversibility is treated as a black-box accounting total:

$$\dot{X}_{\text{destroyed}} = T_0 \dot{S}_{\text{gen}} \ge 0$$

That global balance tells you *how much* work potential was lost inside a control volume, but it cannot tell you *where* inside a pipe wall, heat exchanger, or semiconductor leg the loss occurred, nor how fast the device can deliver work. Answering those two questions requires two extensions of classical thermodynamics:

1. **Non-equilibrium (linear irreversible) thermodynamics:** replaces global $\dot{S}_{\text{gen}}$ with a local volumetric **entropy production density** $\sigma(\mathbf{x}, t) \ge 0$ driven by spatial gradients of temperature, concentration, and electrical potential *(de Groot & Mazur 1962)*.
2. **Finite-time thermodynamics:** retains a lumped-parameter cycle model but inserts finite thermal conductances $K_H$ and $K_L$ between the reservoirs and the working fluid which trades thermal efficiency for nonzero power output *(Bejan 1996)*.

![[neq-01-zero-power-paradox.webp|480]]
*Power output $\dot{W}$ vs. thermal efficiency $\eta$ for an endoreversible engine operating between $T_H = 900\ \text{K}$ and $T_L = 300\ \text{K}$. The reversible Carnot limit ($\eta_C = 66.7\%$) sits at zero power, whereas finite-rate heat transfer produces a peak power at the Curzon-Ahlborn efficiency ($\eta_{\text{CA}} = 42.3\%$). (Computed from Curzon & Ahlborn 1975 model.)*

---

## 2. Local equilibrium and continuous entropy production

### 2.1 The local equilibrium hypothesis

When a steel furnace wall conducts heat steadily from $800{}^\circ\text{C}$ on the inside to $45{}^\circ\text{C}$ on the outside, the wall as a whole has no single temperature. Classical thermodynamics cannot assign a single $T$ or $s$ to the entire wall.

Yet if you slice the wall into thin subvolumes (small compared to the wall thickness, but still containing trillions of molecules), molecular collisions inside each slice equilibrate far faster than macroscopic heat diffuses across the wall. Within each small volume element, temperature $T(\mathbf{x}, t)$, pressure $P(\mathbf{x}, t)$, and chemical potentials $\mu_i(\mathbf{x}, t)$ are well defined, and the classical Gibbs relation holds locally *(de Groot & Mazur 1962; Callen 1985, Ch. 14)*:

$$T\,ds = du + P\,dv - \sum_{i} \mu_i\,dc_i$$

> [!info] Local Equilibrium Hypothesis
> **Local equilibrium** is the assumption that a macroscopic non-equilibrium system can be divided into small volume elements, each of which is in approximate thermodynamic equilibrium at its own local intensive state $(T, P, \mu_i)$ and obeys all classical equations of state.
>
> Validity limit: breaks down in shock waves, rarefied gases (Knudsen number $\text{Kn} > 0.1$), and ultrafast laser heating where gradients vary on the scale of a molecular mean free path or collision time.
>
> *(de Groot & Mazur 1962)*

### 2.2 Local entropy balance and entropy production density

Applying the local Gibbs relation to a continuum element of volume $dV$ yields the local entropy balance equation in differential form *(de Groot & Mazur 1962)*:

$$\rho \frac{ds}{dt} = -\nabla \cdot \mathbf{J}_s + \sigma$$

Here $\rho$ is mass density, $\mathbf{J}_s$ is the **entropy flux vector** crossing the element boundary (such as $\mathbf{J}_q / T$ for heat conduction), and $\sigma$ is the **local entropy production density** (units: $\text{W}/(\text{m}^3\cdot\text{K})$). Integrating $\sigma$ over the entire system volume recovers the global entropy generation rate $\dot{S}_{\text{gen}}$ from [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]]:

$$\dot{S}_{\text{gen}} = \int_V \sigma\,dV \ge 0$$

By the local formulation of the Second Law, $\sigma \ge 0$ at **every point** in space and instant in time ($\sigma = 0$ only at equilibrium). Expanding $\nabla \cdot \mathbf{J}_s$ for heat, mass, electrical, and chemical processes shows that $\sigma$ always takes a universal bilinear form:

$$\sigma = \sum_{k} J_k X_k \ge 0$$

> [!info] Thermodynamic Fluxes ($J_k$) and Forces ($X_k$)
> **Thermodynamic fluxes ($J_k$)** are the rates of transport or reaction per unit area or volume (heat flux $\mathbf{J}_q$, electric current density $\mathbf{J}_e$, mass diffusion flux $\mathbf{J}_m$, chemical reaction rate $r$).
>
> **Thermodynamic forces ($X_k$)** are the spatial gradients or affinities that drive those fluxes out of equilibrium. Each flux pairs with a unique conjugate force so that their product $J_k X_k$ has units of $\text{W}/(\text{m}^3\cdot\text{K})$.
>
> *(Callen 1985, Ch. 14)*

| Transport Process | Flux $J_k$ | Conjugate Force $X_k$ | Classical Law |
|---|---|---|---|
| **Heat conduction** | Heat flux $\mathbf{J}_q$ ($\text{W/m}^2$) | $\nabla\left(\dfrac{1}{T}\right) = -\dfrac{\nabla T}{T^2}$ ($\text{K}^{-1}\text{m}^{-1}$) | Fourier: $\mathbf{J}_q = -\kappa \nabla T$ |
| **Electrical conduction** | Current density $\mathbf{J}_e$ ($\text{A/m}^2$) | $-\dfrac{\nabla \phi_e}{T}$ ($\text{V}/(\text{K}\cdot\text{m})$) | Ohm: $\mathbf{J}_e = -\sigma_e \nabla \phi_e$ |
| **Mass diffusion** | Mass flux $\mathbf{J}_m$ ($\text{kg}/(\text{m}^2\cdot\text{s})$) | $-\nabla\left(\dfrac{\mu}{T}\right)$ | Fick: $\mathbf{J}_m = -\rho D \nabla c$ |
| **Chemical reaction** | Reaction rate $r$ ($\text{mol}/(\text{m}^3\cdot\text{s})$) | Chemical affinity $\mathcal{A}/T$ | Law of mass action |

Notice the $1/T$ and $1/T^2$ denominators in the forces. For pure 1D heat conduction without work or mass transfer, substituting Fourier's law $J_q = -\kappa\,(dT/dx)$ into $\sigma = J_q X_q$ gives:

$$\sigma = \left(-\kappa \frac{dT}{dx}\right)\left(-\frac{1}{T^2}\frac{dT}{dx}\right) = \frac{\kappa}{T^2}\left(\frac{dT}{dx}\right)^2 = \frac{J_q^2}{\kappa T^2} \ge 0$$

> [!tip] Quick fact
> For a fixed heat flux $J_q$, local entropy production $\sigma = J_q^2 / (\kappa T^2)$ scales with $1/T^2$. Losing $1\ \text{kW}$ of heat across a temperature difference at cryogenic temperatures ($T = 77\ \text{K}$) destroys $(300/77)^2 \approx 15.2$ times more exergy than losing the same $1\ \text{kW}$ across the same $\Delta T$ at room temperature ($300\ \text{K}$). *(Bejan 1996)*

![[neq-06-composite-wall-sigma.webp|480]]
*Linear temperature drop $T(x)$ vs. local volumetric entropy production density $\sigma(x) = (q'')^2/(\kappa T^2)$ across the $100\text{-mm}$ mineral-wool insulation layer of Worked Example 1. Because $\sigma$ scales as $1/T^2$, the cold face generates over $11$ times more entropy per unit volume than the hot face.*

> [!example] Worked Example 1. Local entropy production and exergy destruction in a furnace wall
> A flat industrial furnace wall has area $A = 12\ \text{m}^2$ and consists of a $12\text{-mm}$ carbon-steel inner plate ($\kappa_1 = 45\ \text{W}/(\text{m}\cdot\text{K})$) bonded to a $100\text{-mm}$ mineral-wool insulation layer ($\kappa_2 = 0.08\ \text{W}/(\text{m}\cdot\text{K})$). In steady operation, the inner steel face is at $T_{\text{in}} = 800{}^\circ\text{C}$ and the outer insulation face is at $T_{\text{out}} = 45{}^\circ\text{C}$, in ambient air at $T_0 = 25{}^\circ\text{C}$. Find (a) the steady heat transfer rate $\dot{Q}$, (b) the local entropy production density $\sigma$ at the hot and cold faces of the insulation, and (c) the total exergy destruction rate $\dot{X}_{\text{destroyed}}$.
>
> **Basis.** Steady 1D conduction with negligible contact resistance; absolute temperatures $T_{\text{in}} = 1073.15\ \text{K}$, $T_{\text{out}} = 318.15\ \text{K}$, $T_0 = 298.15\ \text{K}$.
>
> **Step 1. Compute thermal resistances and steady heat flux.**
> $$R_1'' = \frac{L_1}{\kappa_1} = \frac{0.012\ \text{m}}{45\ \text{W}/(\text{m}\cdot\text{K})} = 2.67 \times 10^{-4}\ \frac{\text{m}^2\cdot\text{K}}{\text{W}}$$
> $$R_2'' = \frac{L_2}{\kappa_2} = \frac{0.100\ \text{m}}{0.08\ \text{W}/(\text{m}\cdot\text{K})} = 1.250\ \frac{\text{m}^2\cdot\text{K}}{\text{W}}$$
> $$q'' = \frac{T_{\text{in}} - T_{\text{out}}}{R_1'' + R_2''} = \frac{1073.15\ \text{K} - 318.15\ \text{K}}{1.250267\ \text{m}^2\cdot\text{K}/\text{W}} = 603.87\ \frac{\text{W}}{\text{m}^2}$$
> $$\dot{Q} = q'' A = \left(603.87\ \frac{\text{W}}{\text{m}^2}\right)(12\ \text{m}^2) = 7246.5\ \text{W} = 7.246\ \text{kW}$$
>
> **Step 2. Find the steel-insulation interface temperature $T_{\text{mid}}$ and local $\sigma$ in the insulation.**
> $$T_{\text{mid}} = T_{\text{in}} - q'' R_1'' = 1073.15\ \text{K} - (603.87)(2.67 \times 10^{-4}) = 1072.99\ \text{K}\ (799.84{}^\circ\text{C})$$
> $$\sigma_{\text{ins,hot}} = \frac{(q'')^2}{\kappa_2 T_{\text{mid}}^2} = \frac{(603.87\ \text{W/m}^2)^2}{(0.08\ \text{W}/(\text{m}\cdot\text{K}))(1072.99\ \text{K})^2} = 3.96\ \frac{\text{W}}{\text{m}^3\cdot\text{K}}$$
> $$\sigma_{\text{ins,cold}} = \frac{(q'')^2}{\kappa_2 T_{\text{out}}^2} = \frac{(603.87\ \text{W/m}^2)^2}{(0.08\ \text{W}/(\text{m}\cdot\text{K}))(318.15\ \text{K})^2} = 45.03\ \frac{\text{W}}{\text{m}^3\cdot\text{K}}$$
>
> **Step 3. Integrate to find total $\dot{S}_{\text{gen}}$ and $\dot{X}_{\text{destroyed}}$.**
> $$\dot{S}_{\text{gen}} = \dot{Q}\left(\frac{1}{T_{\text{out}}} - \frac{1}{T_{\text{in}}}\right) = (7246.5\ \text{W})\left(\frac{1}{318.15\ \text{K}} - \frac{1}{1073.15\ \text{K}}\right) = 16.024\ \frac{\text{W}}{\text{K}}$$
> $$\dot{X}_{\text{destroyed}} = T_0 \dot{S}_{\text{gen}} = (298.15\ \text{K})(16.024\ \text{W/K}) = 4777.7\ \text{W} = 4.778\ \text{kW}$$
>
> > [!success] Answer
> > (a) $\dot{Q} = 7.246\ \text{kW}$; (b) $\sigma_{\text{ins,hot}} = 3.96\ \text{W}/(\text{m}^3\cdot\text{K})$ and $\sigma_{\text{ins,cold}} = 45.03\ \text{W}/(\text{m}^3\cdot\text{K})$ (more than $11$ times higher at the cold face because of $1/T^2$); (c) $\dot{X}_{\text{destroyed}} = 4.778\ \text{kW}$.

---

## 3. Linear irreversible thermodynamics and Onsager reciprocal relations

### 3.1 Phenomenological equations and cross-coupling

Close to equilibrium, fluxes vanish when forces vanish. Expanding any flux $J_i$ as a Taylor series in the forces $X_j$ and keeping only the first-order linear terms defines the **linear phenomenological laws** *(Callen 1985, Ch. 14)*:

$$J_i = \sum_{j} L_{ij} X_j$$

The diagonal coefficients $L_{ii}$ govern direct transport: Fourier thermal conductivity ($\kappa = L_{qq}/T^2$), electrical conductivity ($\sigma_e = L_{ee}/T$), and Fickian diffusivity. The off-diagonal coefficients $L_{ij}$ ($i \neq j$) govern **coupled transport**, where one gradient drives a completely different flux:

- **Thermoelectricity:** a temperature gradient drives an electric current (Seebeck effect), and an electric current carries heat (Peltier effect).
- **Thermodiffusion (Soret and Dufour effects):** a temperature gradient causes concentration separation in a fluid mixture (Soret effect), while a concentration gradient drives a heat flux (Dufour effect).
- **Electro-osmosis and streaming potential:** an electric field drives fluid flow through a porous membrane, while a pressure gradient induces a voltage.

### 3.2 Onsager reciprocal relations and Second-Law bounds

In 1931, Lars Onsager proved a symmetry law linking these cross-effects from microscopic time-reversibility of molecular collisions (earning the 1968 Nobel Prize in Chemistry) *(de Groot & Mazur 1962; Callen 1985, Ch. 14)*:

> [!info] Onsager Reciprocal Relations
> For any proper choice of conjugate fluxes $J_i$ and forces $X_i$ satisfying $\sigma = \sum_i J_i X_i$, the matrix of phenomenological coefficients is symmetric in the absence of a magnetic field:
>
> $$L_{ij} = L_{ji}$$
>
> *(When an external magnetic field $\mathbf{B}$ or Coriolis rotation $\boldsymbol{\Omega}$ is present, microscopic time-reversal reverses $\mathbf{B} \to -\mathbf{B}$, giving the Onsager-Casimir relation $L_{ij}(\mathbf{B}) = L_{ji}(-\mathbf{B})$.)*
>
> *(Onsager 1931; Casimir 1945; Callen 1985, Ch. 14)*

Substituting $J_i = \sum_j L_{ij} X_j$ into $\sigma = \sum_i J_i X_i$ yields a quadratic form:

$$\sigma = \sum_{i,j} L_{ij} X_i X_j \ge 0$$

For a two-flux coupled system ($i, j \in \{1, 2\}$) with $L_{12} = L_{21}$, requiring $\sigma \ge 0$ for all possible forces $(X_1, X_2)$ imposes Sylvester's positive-semidefiniteness conditions:

$$L_{11} \ge 0, \qquad L_{22} \ge 0, \qquad L_{11} L_{22} - L_{12}^2 \ge 0$$

Physically, the cross-coupling coefficient $L_{12}$ cannot exceed the geometric mean $\sqrt{L_{11} L_{22}}$ of the direct coefficients.

![[neq-02-onsager-coupling-matrix.webp|480]]
*Left: Direct ($L_{qq}, L_{mm}$) and cross-coupled ($L_{qm} = L_{mq}$) transport pathways in a two-flux linear system. Right: Second-Law positive-semidefiniteness constraint restricting the coupling ratio $|L_{12}| / \sqrt{L_{11} L_{22}} \le 1$.*

### 3.3 Curie-Prigogine symmetry and Prigogine's minimum principle

Two additional theorems govern linear non-equilibrium systems *(de Groot & Mazur 1962)*:

1. **Curie-Prigogine principle:** In an isotropic medium, fluxes and forces whose tensor ranks differ by an odd integer cannot couple directly. A scalar chemical reaction rate $r$ (rank 0) cannot directly drive a vector heat flux $\mathbf{J}_q$ (rank 1) in an isotropic fluid; only phenomena of the same tensor parity (vector-vector, or scalar-scalar) couple linearly.
2. **Prigogine's Minimum Entropy Production Principle (1945):** If a system in the linear regime ($L_{ij} = \text{const}$ with $L_{ij} = L_{ji}$) has some forces $X_1, \dots, X_k$ held fixed by external boundary conditions while the remaining forces are free to relax, the system evolves to a **stationary non-equilibrium state** where all unfixed fluxes vanish ($J_{k+1} = \dots = J_n = 0$) and the total entropy production rate $\dot{S}_{\text{gen}}$ reaches a **minimum**.

> [!tip] Quick fact
> At thermodynamic equilibrium, $\dot{S}_{\text{gen}} = 0$. At a linear **stationary non-equilibrium state** with fixed boundary gradients, $\dot{S}_{\text{gen}} > 0$ is nonzero, constant in time, and minimized with respect to all unconstrained internal fluxes. *(de Groot & Mazur 1962)*

> [!example] Worked Example 2. Onsager coupling and entropy production in a porous membrane
> A porous membrane separates two chambers carrying coupled heat flux $J_q$ and mass flux $J_m$ with phenomenological coefficients $L_{qq} = 8.0 \times 10^5\ \text{W}\cdot\text{K/m}$, $L_{mm} = 3.0 \times 10^{-4}\ \text{kg}^2\cdot\text{K}/(\text{J}\cdot\text{m}\cdot\text{s})$, and $L_{qm} = L_{mq} = 10.0\ \text{kg}\cdot\text{K}/(\text{m}\cdot\text{s})$. Under applied forces $X_q = 4.0 \times 10^{-3}\ \text{K}^{-1}\text{m}^{-1}$ and $X_m = 2.0\ \text{J}/(\text{kg}\cdot\text{K}\cdot\text{m})$, (a) verify that the coefficient matrix satisfies the Second Law, (b) compute $J_q$ and $J_m$, and (c) calculate the local entropy production density $\sigma$.
>
> **Basis.** Linear phenomenological regime; Onsager symmetry $L_{qm} = L_{mq}$.
>
> **Step 1. Check the Second-Law positive-definiteness condition.**
> $$L_{qq} L_{mm} = (8.0 \times 10^5)(3.0 \times 10^{-4}) = 240.0\ \frac{\text{kg}^2\cdot\text{K}^2}{\text{m}^2\cdot\text{s}^2} > L_{qm}^2 = (10.0)^2 = 100.0$$
> Both diagonal terms are positive and $L_{qq}L_{mm} - L_{qm}^2 = 140.0 > 0$, so the matrix is physically valid.
>
> **Step 2. Compute coupled fluxes $J_q$ and $J_m$.**
> $$J_q = L_{qq} X_q + L_{qm} X_m = (8.0 \times 10^5)(4.0 \times 10^{-3}) + (10.0)(2.0) = 3200.0 + 20.0 = 3220.0\ \frac{\text{W}}{\text{m}^2}$$
> $$J_m = L_{mq} X_q + L_{mm} X_m = (10.0)(4.0 \times 10^{-3}) + (3.0 \times 10^{-4})(2.0) = 0.04000 + 0.00060 = 0.04060\ \frac{\text{kg}}{\text{m}^2\cdot\text{s}}$$
>
> **Step 3. Compute local entropy production density $\sigma$.**
> $$\sigma = J_q X_q + J_m X_m = (3220.0)(4.0 \times 10^{-3}) + (0.04060)(2.0) = 12.880 + 0.0812 = 12.961\ \frac{\text{W}}{\text{m}^3\cdot\text{K}}$$
>
> > [!success] Answer
> > (a) Valid ($L_{qq}L_{mm} = 240 > L_{qm}^2 = 100$); (b) $J_q = 3220\ \text{W/m}^2$ and $J_m = 0.04060\ \text{kg}/(\text{m}^2\cdot\text{s})$ (98.5% of the mass flux is thermally driven by the Soret cross-term); (c) $\sigma = 12.961\ \text{W}/(\text{m}^3\cdot\text{K})$.

---

## 4. Thermoelectricity and coupled transport applications

### 4.1 Seebeck, Peltier, and Thomson effects

Thermoelectric devices (thermocouples, solid-state Peltier coolers, and waste-heat thermoelectric generators) are the primary engineering application of Onsager symmetry. In a semiconductor leg, mobile charge carriers (electrons or holes) carry both electric charge and thermal entropy. That shared carrier creates three coupled effects *(Callen 1985, Ch. 14)*:

1. **Seebeck effect:** Maintaining a temperature difference $\Delta T$ across two dissimilar conductors at open circuit generates an open-circuit voltage $\Delta V = -\alpha_{AB} \Delta T$, where $\alpha$ ($\text{V/K}$ or $\mu\text{V/K}$) is the **Seebeck coefficient**.
2. **Peltier effect:** Driving an electric current $I$ across an isothermal junction between two dissimilar conductors absorbs or rejects reversible heat $\dot{Q}_{\text{Peltier}} = \Pi_{AB} I$, where $\Pi$ ($\text{V}$) is the **Peltier coefficient**.
3. **Thomson effect:** Driving an electric current $I$ through a single homogeneous conductor that has a temperature gradient $dT/dx$ produces distributed reversible heating or cooling $\dot{q}_{\text{Thomson}} = -\mu_T I (dT/dx)$, distinct from irreversible Joule heating $I^2 R$.

### 4.2 Derivation of Kelvin's relations from Onsager symmetry

Writing the coupled 1D fluxes of electric current $J_e$ and heat $J_q$ in terms of the electrochemical force $X_e = -(1/T)\,d\tilde{\mu}/dx$ (where $\tilde{\mu}$ is electrochemical potential per unit charge, so $d\tilde{\mu}/dx = d\phi_e/dx$ at uniform composition) and thermal force $X_q = -(1/T^2)\,dT/dx$ *(Callen 1985, Ch. 14)*:

$$J_e = L_{ee} X_e + L_{eq} X_q$$
$$J_q = L_{qe} X_e + L_{qq} X_q$$

At open circuit ($J_e = 0$), the induced voltage gradient balances the temperature gradient:

$$\alpha = -\frac{d\phi_e/dx}{dT/dx}\bigg|_{J_e=0} = \frac{L_{eq}}{T L_{ee}}$$

At uniform temperature ($dT/dx = 0$, so $X_q = 0$), the ratio of heat flux to electric current defines the Peltier coefficient $\Pi$:

$$\Pi = \frac{J_q}{J_e}\bigg|_{dT=0} = \frac{L_{qe}}{L_{ee}}$$

Applying **Onsager symmetry ($L_{eq} = L_{qe}$)** immediately equates $L_{qe} = T \alpha L_{ee}$, yielding **Kelvin's first relation** without any ad-hoc assumptions:

$$\Pi = \alpha T$$

Applying the First Law energy balance to a differential element of a single conductor gives **Kelvin's second relation** for the Thomson coefficient $\mu_T$:

$$\mu_T = T \frac{d\alpha}{dT}$$

### 4.3 Figure of merit $ZT$ and generator efficiency

A thermoelectric generator (TEG) behaves like a solid-state heat engine where charge carriers are the working fluid. Unlike an ideal Carnot engine, a TEG suffers two unavoidable internal irreversibilities: **Fourier heat conduction** ($\kappa$) leaking heat directly from $T_H$ to $T_L$, and **Joule heating** ($I^2 R$) generated by the electric current.

> [!info] Thermoelectric Figure of Merit ($ZT$)
> The **dimensionless figure of merit ($ZT$)** measures the ratio of reversible thermoelectric power conversion to irreversible Joule and Fourier losses in a material:
>
> $$ZT = \frac{\alpha^2 \sigma_e T}{\kappa}$$
>
> Symbols: $\alpha$ = Seebeck coefficient ($\text{V/K}$), $\sigma_e$ = electrical conductivity ($\text{S/m}$), $\kappa$ = total thermal conductivity ($\text{W}/(\text{m}\cdot\text{K})$), $T$ = mean absolute temperature ($\text{K}$).
>
> *(Callen 1985, Ch. 14)*

Optimizing the load resistance $R_L$ for maximum efficiency yields the standard upper bound on TEG conversion efficiency *(Callen 1985, Ch. 14)*:

$$\eta_{\text{TEG,max}} = \left(1 - \frac{T_L}{T_H}\right) \frac{\sqrt{1 + Z\bar{T}} - 1}{\sqrt{1 + Z\bar{T}} + T_L/T_H}$$

where $\bar{T} = (T_H + T_L)/2$. As $Z\bar{T} \to \infty$, the material factor approaches $1$ and $\eta_{\text{TEG,max}} \to \eta_C$. For commercial bismuth telluride ($\text{Bi}_2\text{Te}_3$) near room temperature, $Z\bar{T} \approx 0.8\text{--}1.0$, which limits TEG efficiency to roughly $15\text{--}20\%$ of the Carnot ceiling.

![[neq-03-thermoelectric-zt-efficiency.webp|480]]
*Maximum thermoelectric generator conversion efficiency $\eta_{\text{TEG,max}}$ as a function of figure of merit $ZT$ for $T_H = 600\ \text{K}$ and $T_L = 300\ \text{K}$ ($\eta_C = 50.0\%$). Commercial $\text{Bi}_2\text{Te}_3$ modules ($ZT \approx 1$) reach $10.8\%$ efficiency.*

> [!example] Worked Example 3. Exhaust-heat thermoelectric generator performance
> A $\text{Bi}_2\text{Te}_3$ thermoelectric generator module operates between an engine exhaust plate at $T_H = 500\ \text{K}$ and a cooling water jacket at $T_L = 300\ \text{K}$. The module has an effective figure of merit $Z\bar{T} = 0.90$ and receives $\dot{Q}_H = 120\ \text{W}$ of heat at the hot side under matched-efficiency load conditions. Determine (a) the Carnot efficiency $\eta_C$, (b) the maximum TEG efficiency $\eta_{\text{TEG,max}}$ and Second-Law efficiency $\eta_{II}$, and (c) the electrical power output $\dot{W}_{\text{elec}}$ and heat rejected $\dot{Q}_L$.
>
> **Basis.** Steady-state 1D thermoelectric model with temperature-averaged properties at $\bar{T} = 400\ \text{K}$.
>
> **Step 1. Compute Carnot efficiency and the material parameter $M = \sqrt{1 + Z\bar{T}}$.**
> $$\eta_C = 1 - \frac{T_L}{T_H} = 1 - \frac{300\ \text{K}}{500\ \text{K}} = 0.4000\ (40.00\%)$$
> $$M = \sqrt{1 + 0.90} = \sqrt{1.90} = 1.3784$$
>
> **Step 2. Compute $\eta_{\text{TEG,max}}$ and Second-Law efficiency $\eta_{II}$.**
> $$\eta_{\text{TEG,max}} = \eta_C \left(\frac{M - 1}{M + T_L/T_H}\right) = (0.4000)\left(\frac{1.3784 - 1}{1.3784 + 0.6000}\right) = (0.4000)(0.19127) = 0.07651\ (7.65\%)$$
> $$\eta_{II} = \frac{\eta_{\text{TEG,max}}}{\eta_C} = \frac{0.07651}{0.4000} = 0.1913\ (19.13\%)$$
>
> **Step 3. Compute electrical power output and cold-side heat rejection.**
> $$\dot{W}_{\text{elec}} = \eta_{\text{TEG,max}}\,\dot{Q}_H = (0.07651)(120\ \text{W}) = 9.18\ \text{W}$$
> $$\dot{Q}_L = \dot{Q}_H - \dot{W}_{\text{elec}} = 120\ \text{W} - 9.18\ \text{W} = 110.82\ \text{W}$$
>
> > [!success] Answer
> > (a) $\eta_C = 40.00\%$; (b) $\eta_{\text{TEG,max}} = 7.65\%$ and $\eta_{II} = 19.13\%$; (c) $\dot{W}_{\text{elec}} = 9.18\ \text{W}$ and $\dot{Q}_L = 110.82\ \text{W}$.

---

## 5. Finite-time thermodynamics and the Curzon-Ahlborn limit

### 5.1 The endoreversible heat engine model

To resolve the zero-power paradox of Section 1 without modeling full fluid turbulence, Chambadal (1957), Novikov (1957), and Curzon and Ahlborn (1975) separated **internal** reversibility from **external** heat-transfer irreversibility *(Curzon & Ahlborn 1975, p. 22; Bejan 1996)*.

> [!info] Endoreversible System
> An **endoreversible heat engine** consists of an internally reversible Carnot core operating between working-fluid temperatures $T_1'$ and $T_2'$, coupled to external thermal reservoirs at $T_H$ and $T_L$ through finite thermal conductances $K_H$ and $K_L$.
>
> All irreversibility ($\dot{S}_{\text{gen}} > 0$) occurs across the two external temperature gaps $(T_H - T_1')$ and $(T_2' - T_L)$; the internal cycle itself generates zero entropy.
>
> *(Curzon & Ahlborn 1975, pp. 22-23; Bejan 1996)*

![[neq-04-endoreversible-cycle-ts.webp|480]]
*Left: Schematic of the endoreversible heat engine with external thermal conductances $K_H$ and $K_L$. Right: $T$–$S$ diagram showing how external temperature drops $\Delta T_H = T_H - T_1'$ and $\Delta T_L = T_2' - T_L$ shrink the cycle work area below the ideal Carnot rectangle.*

Under Newtonian heat transfer (linear in temperature difference), the steady heat rates into and out of the engine are:

$$\dot{Q}_H = K_H (T_H - T_1'), \qquad \dot{Q}_L = K_L (T_2' - T_L)$$

where $K_H = (UA)_H$ and $K_L = (UA)_L$ have units of $\text{W/K}$ or $\text{kW/K}$. Because the internal core is reversible, its entropy inflows and outflows balance:

$$\frac{\dot{Q}_H}{T_1'} = \frac{\dot{Q}_L}{T_2'}$$

### 5.2 Derivation of maximum power and Curzon-Ahlborn efficiency

Let $r = T_2' / T_1'$ denote the internal temperature ratio, so the overall thermal efficiency of the endoreversible engine is $\eta = 1 - r$. Substituting $\dot{Q}_H$ and $\dot{Q}_L$ into the internal reversibility condition $\dot{Q}_H / T_1' = \dot{Q}_L / (r T_1')$ eliminates $T_2'$:

$$K_H \left(\frac{T_H}{T_1'} - 1\right) = K_L \left(1 - \frac{T_L}{r T_1'}\right)$$

Solving for $T_1'$ in terms of the single control variable $r$:

$$T_1' = \frac{K_H T_H + K_L (T_L / r)}{K_H + K_L}$$

Substituting $T_1'$ back into $\dot{Q}_H = K_H(T_H - T_1')$ yields a compact expression where the two conductances combine in series as an **effective conductance** $K_{\text{eff}} = \dfrac{K_H K_L}{K_H + K_L}$:

$$\dot{Q}_H = K_{\text{eff}} \left(T_H - \frac{T_L}{r}\right)$$

Multiplying by $\eta = 1 - r$ gives the net power output $\dot{W}(r)$:

$$\dot{W}(r) = (1 - r)\,K_{\text{eff}} \left(T_H - \frac{T_L}{r}\right)$$

Check the two zero-power boundaries: at $r = 1$ ($\eta = 0$, thermal short-circuit), $\dot{W} = 0$; at $r = T_L / T_H$ ($\eta = \eta_C$, Carnot limit), $T_H - T_L/r = 0$, so $\dot{W} = 0$ again. Between those endpoints, differentiating with respect to $r$ and setting $d\dot{W}/dr = 0$ locates the maximum power point:

$$\frac{d\dot{W}}{dr} = K_{\text{eff}}\left[-\left(T_H - \frac{T_L}{r}\right) + (1 - r)\frac{T_L}{r^2}\right] = K_{\text{eff}}\left(\frac{T_L}{r^2} - T_H\right) = 0$$

Solving gives the optimal internal temperature ratio $r_{\text{opt}} = \sqrt{T_L / T_H}$. Substituting $r_{\text{opt}}$ back into $\eta = 1 - r$ and $\dot{W}(r)$ gives the two landmark results *(Curzon & Ahlborn 1975, p. 23)*:

$$\eta_{\text{CA}} = 1 - \sqrt{\frac{T_L}{T_H}}$$

$$\dot{W}_{\max} = \left(\frac{K_H K_L}{K_H + K_L}\right)\left(\sqrt{T_H} - \sqrt{T_L}\right)^2$$

> [!tip] Quick fact
> The **Curzon-Ahlborn efficiency** $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ depends **only** on the reservoir temperatures $T_H$ and $T_L$, completely independent of the heat-exchanger conductances $K_H$ and $K_L$ (as long as heat transfer is Newtonian). However, the actual **maximum power** $\dot{W}_{\max}$ scales directly with $K_{\text{eff}} = K_H K_L / (K_H + K_L)$. *(Curzon & Ahlborn 1975, p. 23)*

### 5.3 Real power-plant benchmark comparison

Curzon and Ahlborn compared $\eta_{\text{CA}}$ against $\eta_C$ and the observed thermal efficiencies of operating power plants. Unlike $\eta_C$, which overpredicts real plants by 15 to 28 percentage points, $\eta_{\text{CA}}$ tracks actual plant performance closely *(Curzon & Ahlborn 1975, p. 24; Callen 1985, Ch. 4)*:

| Power Plant | $T_L$ (${}^\circ\text{C}$) | $T_H$ (${}^\circ\text{C}$) | $\eta_C = 1 - T_L/T_H$ | $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ | Observed $\eta_{\text{obs}}$ |
|---|---|---|---|---|---|
| **West Thurrock (UK, coal-fired)** | $25$ | $565$ | $64.4\%$ | $40.4\%$ | $36.0\%$ |
| **CANDU (Canada, nuclear)** | $25$ | $300$ | $48.0\%$ | $27.9\%$ | $30.0\%$ |
| **Larderello (Italy, geothermal)** | $80$ | $250$ | $32.5\%$ | $17.8\%$ | $16.0\%$ |

Notice that CANDU slightly exceeds $\eta_{\text{CA}}$ ($30.0\%$ vs. $27.9\%$) because real plants are not operated strictly at unconstrained maximum power; they use regenerative feedwater heating and larger heat exchangers to push efficiency slightly above $\eta_{\text{CA}}$ at reduced capital-to-power ratio.

> [!example] Worked Example 4. Endoreversible geothermal power plant at maximum power
> A geothermal power plant operates between a hot brine reservoir at $T_H = 240{}^\circ\text{C}$ and a cooling-tower sink at $T_L = 30{}^\circ\text{C}$ ($T_0 = T_L$). Its boiler and condenser thermal conductances are $K_H = 120\ \text{kW/K}$ and $K_L = 120\ \text{kW/K}$. Modeling the plant as an endoreversible engine running at maximum power, find (a) the Curzon-Ahlborn efficiency $\eta_{\text{CA}}$ and Second-Law efficiency $\eta_{II}$, (b) the optimal working-fluid temperatures $T_1'$ and $T_2'$, (c) the maximum power output $\dot{W}_{\max}$, and (d) the total entropy generation rate $\dot{S}_{\text{gen}}$ and exergy destruction rate $\dot{X}_{\text{destroyed}}$.
>
> **Basis.** Endoreversible cycle with Newtonian heat transfer; $T_H = 513.15\ \text{K}$, $T_L = T_0 = 303.15\ \text{K}$.
>
> **Step 1. Compute $\eta_{\text{CA}}$, $\eta_C$, and $\eta_{II}$.**
> $$r_{\text{opt}} = \sqrt{\frac{T_L}{T_H}} = \sqrt{\frac{303.15\ \text{K}}{513.15\ \text{K}}} = 0.76861$$
> $$\eta_{\text{CA}} = 1 - r_{\text{opt}} = 1 - 0.76861 = 0.2314\ (23.14\%)$$
> $$\eta_C = 1 - \frac{303.15}{513.15} = 0.4092\ (40.92\%), \qquad \eta_{II} = \frac{\eta_{\text{CA}}}{\eta_C} = \frac{0.2314}{0.4092} = 0.5654\ (56.54\%)$$
>
> **Step 2. Compute optimal working-fluid temperatures $T_1'$ and $T_2'$.**
> $$T_1' = \frac{K_H T_H + K_L (T_L / r_{\text{opt}})}{K_H + K_L} = \frac{(120)(513.15) + (120)(303.15 / 0.76861)}{240} = 453.78\ \text{K}\ (180.63{}^\circ\text{C})$$
> $$T_2' = r_{\text{opt}}\,T_1' = (0.76861)(453.78\ \text{K}) = 348.78\ \text{K}\ (75.63{}^\circ\text{C})$$
>
> **Step 3. Compute effective conductance $K_{\text{eff}}$ and maximum power $\dot{W}_{\max}$.**
> $$K_{\text{eff}} = \frac{K_H K_L}{K_H + K_L} = \frac{(120)(120)}{120 + 120} = 60.00\ \frac{\text{kW}}{\text{K}}$$
> $$\dot{W}_{\max} = K_{\text{eff}} \left(\sqrt{T_H} - \sqrt{T_L}\right)^2 = (60.00)\left(\sqrt{513.15} - \sqrt{303.15}\right)^2 = 1648.47\ \text{kW}$$
>
> **Step 4. Compute $\dot{Q}_H$, $\dot{Q}_L$, $\dot{S}_{\text{gen}}$, and $\dot{X}_{\text{destroyed}}$.**
> $$\dot{Q}_H = K_H(T_H - T_1') = (120)(513.15 - 453.78) = 7124.23\ \text{kW}$$
> $$\dot{Q}_L = K_L(T_2' - T_L) = (120)(348.78 - 303.15) = 5475.77\ \text{kW}$$
> $$\dot{S}_{\text{gen}} = \frac{\dot{Q}_L}{T_L} - \frac{\dot{Q}_H}{T_H} = \frac{5475.77}{303.15} - \frac{7124.23}{513.15} = 18.0629 - 13.8833 = 4.1796\ \frac{\text{kW}}{\text{K}}$$
> $$\dot{X}_{\text{destroyed}} = T_0 \dot{S}_{\text{gen}} = (303.15\ \text{K})(4.1796\ \text{kW/K}) = 1267.03\ \text{kW}$$
>
> > [!success] Answer
> > (a) $\eta_{\text{CA}} = 23.14\%$ and $\eta_{II} = 56.54\%$; (b) $T_1' = 180.63{}^\circ\text{C}$ and $T_2' = 75.63{}^\circ\text{C}$; (c) $\dot{W}_{\max} = 1648.5\ \text{kW}$; (d) $\dot{S}_{\text{gen}} = 4.180\ \text{kW/K}$ and $\dot{X}_{\text{destroyed}} = 1267.0\ \text{kW}$ (cross-check: $\dot{W}_{\text{rev,out}} - \dot{W}_{\max} = \eta_C \dot{Q}_H - \dot{W}_{\max} = 2915.5 - 1648.5 = 1267.0\ \text{kW}$).

---

## 6. Power-efficiency trade-offs, heat leaks, and Entropy Generation Minimization (EGM)

### 6.1 Parasitic heat leaks and closed power-efficiency loops

In the pure endoreversible curve of Figure 1, efficiency still rises monotonically toward $\eta_C$ as $\dot{W} \to 0$. Real heat engines never reach $\eta_C$ even at zero power because a **parasitic heat leak** $\dot{Q}_{\text{leak}} = K_{\text{leak}}(T_H - T_L)$ bypasses the engine directly through casing walls and supports.

When $\dot{Q}_{\text{leak}} > 0$ is included in the total heat input $\dot{Q}_{H,\text{tot}} = \dot{Q}_H + \dot{Q}_{\text{leak}}$, slowing the engine down toward the Carnot limit causes $\dot{Q}_H \to 0$ while $\dot{Q}_{\text{leak}}$ stays constant, driving overall efficiency $\eta = \dot{W} / \dot{Q}_{H,\text{tot}}$ back to zero! The power-efficiency curve closes into a **loop**, creating two distinct operating peaks *(Bejan 1996)*:

- A **maximum-power point** ($\dot{W}_{\max}$ at $\eta_{\text{mp}}$).
- A **maximum-efficiency point** ($\eta_{\max} < \eta_C$ at reduced power).

Real engines operate exclusively along the upper-right segment between $\eta_{\text{mp}}$ and $\eta_{\max}$, because every point on the lower branch delivers both *less power* and *lower efficiency* than a point directly above it.

![[neq-05-power-efficiency-loop.webp|480]]
*Power-efficiency curves for an endoreversible engine without heat leak ($K_{\text{leak}} = 0$) and with a parasitic bypass leak ($K_{\text{leak}}/K_{\text{eff}} = 0.08$) between $T_H = 900\ \text{K}$ and $T_L = 300\ \text{K}$. A parasitic leak closes the curve into a loop with $\eta_{\max} = 46.2\% < \eta_C$.*

### 6.2 Ecological optimization criterion

Operating strictly at $\dot{W}_{\max}$ sacrifices substantial fuel efficiency and generates high entropy. To balance power output against exergy destruction, Angulo-Brown (1991) introduced the **ecological objective function** *(Bejan 1996)*:

$$E = \dot{W} - T_L \dot{S}_{\text{gen}}$$

Using $T_0 = T_L$, $T_L \dot{S}_{\text{gen}} = \dot{X}_{\text{destroyed}}$, so maximizing $E$ maximizes the net margin of useful power produced over exergy destroyed. For an endoreversible engine with Newtonian heat transfer, setting $dE/dr = 0$ gives the ecological optimal temperature ratio and efficiency:

$$r_{\text{eco}} = \sqrt{\frac{\tau(1 + \tau)}{2}}, \qquad \eta_{\text{eco}} = 1 - \sqrt{\frac{\tau(1 + \tau)}{2}} \qquad \left(\tau = \frac{T_L}{T_H}\right)$$

Across typical power-plant temperature ratios, $\eta_{\text{eco}}$ sits roughly halfway between $\eta_{\text{CA}}$ and $\eta_C$, cutting entropy generation by more than half while giving up only about $10\text{--}15\%$ of maximum power.

### 6.3 Endoreversible refrigerators and heat pumps

The same endoreversible model applies in reverse to refrigerators and heat pumps. A refrigerator removing $\dot{Q}_L = K_L(T_L - T_2')$ from a cold space at $T_L$ and rejecting $\dot{Q}_H = K_H(T_1' - T_H)$ to ambient $T_H$ has an unconstrained maximum cooling load only as input power $\dot{W}_{\text{in}} \to \infty$ (unlike a heat engine, $\dot{Q}_L$ does not peak at a finite $\text{COP}$ without an additional constraint). Instead, maximizing the **cooling-load-times-COP product** ($\dot{Q}_L \cdot \text{COP}_R$) or optimizing under fixed total heat-exchanger conductance yields a finite optimal $\text{COP}_R < \text{COP}_{R,\text{Carnot}}$ *(Bejan 1996)*.

### 6.4 Bejan's Entropy Generation Minimization (EGM) in finite-size hardware

Adrian Bejan unified finite-time thermodynamics with heat transfer and fluid mechanics under **Entropy Generation Minimization (EGM)** *(Bejan 1996)*. Rather than treating $K_H$ and $K_L$ as arbitrary constants, EGM asks how to allocate a **fixed total heat-exchanger inventory** $K_{\text{tot}} = K_H + K_L$ (representing fixed total heat-transfer area or capital budget) to minimize $\dot{S}_{\text{gen}}$ or maximize $\dot{W}_{\max}$.

Since $\dot{W}_{\max} \propto K_{\text{eff}} = \dfrac{K_H(K_{\text{tot}} - K_H)}{K_{\text{tot}}}$, differentiating with respect to $K_H$ gives $K_{\text{tot}} - 2K_H = 0$, or:

$$K_{H,\text{opt}} = K_{L,\text{opt}} = \frac{K_{\text{tot}}}{2} \implies K_{\text{eff,max}} = \frac{K_{\text{tot}}}{4}$$

> [!tip] Quick fact
> Under a fixed total heat-exchanger conductance budget $K_{\text{tot}} = K_H + K_L$, splitting conductance **equally** ($50\%$ boiler, $50\%$ condenser) maximizes power output and minimizes external thermal resistance. Skewing the split to $25\% / 75\%$ cuts maximum power by $25\%$. *(Bejan 1996)*

> [!example] Worked Example 5. Optimal conductance allocation and ecological vs. maximum-power operation
> An endoreversible power plant operates between $T_H = 900\ \text{K}$ and $T_L = 300\ \text{K}$ ($T_0 = T_L$) with a fixed total heat-exchanger conductance budget $K_{\text{tot}} = K_H + K_L = 240\ \text{kW/K}$.
> (a) Compare $\dot{W}_{\max}$ under the optimal $50\% / 50\%$ split ($K_H = K_L = 120\ \text{kW/K}$) against a skewed $25\% / 75\%$ split ($K_H = 60\ \text{kW/K}, K_L = 180\ \text{kW/K}$).
> (b) For the optimal $50\% / 50\%$ split, compare power output $\dot{W}$, efficiency $\eta$, and entropy generation rate $\dot{S}_{\text{gen}}$ at the Curzon-Ahlborn maximum-power point vs. the Angulo-Brown ecological optimum.
>
> **Basis.** Endoreversible cycle with $\tau = T_L / T_H = 300/900 = 1/3$.
>
> **Step 1. Compare conductance allocations.**
> $$K_{\text{eff,opt}} = \frac{(120)(120)}{240} = 60.0\ \frac{\text{kW}}{\text{K}}, \qquad \dot{W}_{\max,\text{opt}} = (60.0)(\sqrt{900} - \sqrt{300})^2 = 9646.2\ \text{kW}$$
> $$K_{\text{eff,skew}} = \frac{(60)(180)}{240} = 45.0\ \frac{\text{kW}}{\text{K}}, \qquad \dot{W}_{\max,\text{skew}} = (45.0)(\sqrt{900} - \sqrt{300})^2 = 7234.6\ \text{kW}$$
> Skewing the conductance split reduces maximum power by $(9646.2 - 7234.6)/9646.2 = 25.0\%$.
>
> **Step 2. Evaluate Curzon-Ahlborn maximum-power state ($K_{\text{eff}} = 60.0\ \text{kW/K}$).**
> $$\eta_{\text{CA}} = 1 - \sqrt{\frac{1}{3}} = 0.4226\ (42.26\%)$$
> $$\dot{Q}_{H,\text{CA}} = \frac{\dot{W}_{\max,\text{opt}}}{\eta_{\text{CA}}} = \frac{9646.2\ \text{kW}}{0.42265} = 22{,}823\ \text{kW}, \qquad \dot{Q}_{L,\text{CA}} = 22{,}823 - 9646.2 = 13{,}177\ \text{kW}$$
> $$\dot{S}_{\text{gen,CA}} = \frac{13{,}177}{300} - \frac{22{,}823}{900} = 43.923 - 25.359 = 18.564\ \frac{\text{kW}}{\text{K}}$$
>
> **Step 3. Evaluate ecological optimum ($r_{\text{eco}}$).**
> $$r_{\text{eco}} = \sqrt{\frac{\tau(1 + \tau)}{2}} = \sqrt{\frac{(1/3)(4/3)}{2}} = \sqrt{\frac{2}{9}} = 0.47140$$
> $$\eta_{\text{eco}} = 1 - 0.47140 = 0.5286\ (52.86\%)$$
> $$\dot{Q}_{H,\text{eco}} = K_{\text{eff,opt}}\left(T_H - \frac{T_L}{r_{\text{eco}}}\right) = (60.0)\left(900 - \frac{300}{0.47140}\right) = 15{,}816\ \text{kW}$$
> $$\dot{W}_{\text{eco}} = \eta_{\text{eco}}\,\dot{Q}_{H,\text{eco}} = (0.52860)(15{,}816\ \text{kW}) = 8360.4\ \text{kW}$$
> $$\dot{Q}_{L,\text{eco}} = 15{,}816 - 8360.4 = 7455.6\ \text{kW}$$
> $$\dot{S}_{\text{gen,eco}} = \frac{7455.6}{300} - \frac{15{,}816}{900} = 24.852 - 17.573 = 7.279\ \frac{\text{kW}}{\text{K}}$$
>
> > [!success] Answer
> > (a) Equal $50/50$ allocation delivers $\dot{W}_{\max} = 9646.2\ \text{kW}$ vs. $7234.6\ \text{kW}$ for the $25/75$ split ($25.0\%$ loss); (b) Shifting from $\eta_{\text{CA}} = 42.26\%$ to $\eta_{\text{eco}} = 52.86\%$ reduces power by only $13.3\%$ ($9646.2 \to 8360.4\ \text{kW}$) while cutting $\dot{S}_{\text{gen}}$ by $60.8\%$ ($18.564 \to 7.279\ \text{kW/K}$).

---

## 7. Self-checks

> [!question]- 1. Why does a reversible Carnot engine produce zero net power?
> > [!success]- Answer
> > Reversible heat addition and rejection require $\Delta T \to 0$ between the working fluid and the thermal reservoirs. With finite heat-exchanger area and conductance $K = UA$, $\dot{Q} = K \Delta T \to 0$ as $\Delta T \to 0$, so $\dot{W} = \eta_C \dot{Q} \to 0$ (or equivalently, the cycle period must approach infinity to transfer finite heat $Q$ across $\Delta T \to 0$).

> [!question]- 2. Across a composite insulated wall carrying steady heat flux $q''$, does the hot side or the cold side of the insulation destroy more exergy per unit volume?
> > [!success]- Answer
> > The cold side. Local entropy production density is $\sigma = (q'')^2 / (\kappa T^2)$. Because $q''$ and $\kappa$ are constant across a homogeneous layer, $\sigma$ is inversely proportional to $T^2$, so the colder regions generate far more entropy and destroy more exergy per unit volume.

> [!question]- 3. Can an off-diagonal Onsager coefficient $L_{12}$ ever be negative, and what bounds its magnitude?
> > [!success]- Answer
> > Yes, $L_{12}$ can be positive, negative, or zero depending on the sign of the coupled effect (for example, p-type vs. n-type Seebeck coefficients). However, the Second Law ($\sigma \ge 0$) bounds its magnitude by $L_{12}^2 \le L_{11} L_{22}$, so $|L_{12}| \le \sqrt{L_{11} L_{22}}$.

> [!question]- 4. Why does a commercial $\text{Bi}_2\text{Te}_3$ thermoelectric generator ($ZT \approx 1$) reach only about $19\%$ of Carnot efficiency even with zero contact resistance?
> > [!success]- Answer
> > A TEG relies on charge carriers moving through a solid bar that simultaneously conducts heat from $T_H$ to $T_L$ by lattice phonons and electrons ($\kappa$) and dissipates electrical energy via Joule heating ($I^2 R$). Both internal irreversibilities remain active even at optimal load matching.

> [!question]- 5. If you double the boiler conductance $K_H$ of an endoreversible engine while keeping $K_L$ fixed, does the Curzon-Ahlborn efficiency $\eta_{\text{CA}}$ change?
> > [!success]- Answer
> > No. For Newtonian heat transfer, $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ depends solely on the reservoir temperatures $T_H$ and $T_L$. Doubling $K_H$ increases $K_{\text{eff}}$ and therefore increases $\dot{W}_{\max}$, while leaving the efficiency at maximum power unchanged.

> [!question]- 6. In a real heat engine with a parasitic heat leak $\dot{Q}_{\text{leak}} > 0$, why should a plant never operate on the lower branch of its power-efficiency loop?
> > [!success]- Answer
> > Every operating point on the lower branch of the closed loop produces the same power $\dot{W}$ at a strictly lower thermal efficiency $\eta$ (and thus consumes more fuel $\dot{Q}_{H,\text{tot}}$ and destroys more exergy) than the corresponding point directly above it on the upper branch.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Curzon-Ahlborn efficiency and maximum power
- **Spot it:** Given reservoir temperatures $T_H, T_L$ and heat-exchanger conductances $K_H, K_L$ (or $UA$); asked for *efficiency at maximum power* or *maximum power output*.
- **3-Minute Steps:**
  1. Convert $T_H$ and $T_L$ to absolute ($\text{K}$ or ${}^\circ\text{R}$).
  2. Efficiency at maximum power: $\eta_{\text{CA}} = 1 - \sqrt{T_L / T_H}$.
  3. Series conductance: $K_{\text{eff}} = K_H K_L / (K_H + K_L)$.
  4. Maximum power: $\dot{W}_{\max} = K_{\text{eff}}(\sqrt{T_H} - \sqrt{T_L})^2$.
- **Traps & conventions:** Never use ${}^\circ\text{C}$ inside $\sqrt{T_L/T_H}$. Do not add $K_H + K_L$ directly; external resistances sit in series, so conductances combine harmonically.
- **Sanity check:** $\eta_{\text{CA}} < \eta_C$ always, and for $T_L/T_H \ll 1$, $\eta_{\text{CA}} \approx \eta_C / 2$ to first order.

### Pattern 2: Optimal conductance split (EGM) and ecological trade-off
- **Spot it:** Given a fixed total conductance $K_{\text{tot}} = K_H + K_L$ or asked for the *ecological optimum* ($E = \dot{W} - T_L\dot{S}_{\text{gen}}$).
- **3-Minute Steps:**
  1. Optimal conductance allocation: $K_H = K_L = K_{\text{tot}} / 2$ and $K_{\text{eff}} = K_{\text{tot}} / 4$.
  2. Ecological temperature ratio: $r_{\text{eco}} = \sqrt{\tau(1 + \tau)/2}$ where $\tau = T_L/T_H$, so $\eta_{\text{eco}} = 1 - r_{\text{eco}}$.
  3. Heat input and power at $r_{\text{eco}}$: $\dot{Q}_H = K_{\text{eff}}(T_H - T_L/r_{\text{eco}})$ and $\dot{W}_{\text{eco}} = \eta_{\text{eco}} \dot{Q}_H$.
- **Traps & conventions:** Using $K_{\text{eff}} = K_{\text{tot}}/2$ instead of $K_{\text{tot}}/4$ overstates power by a factor of $2$.
- **Sanity check:** $\eta_{\text{CA}} < \eta_{\text{eco}} < \eta_C$ and $\dot{W}_{\text{eco}} < \dot{W}_{\max}$.

### Pattern 3: Local entropy production density in 1D conduction
- **Spot it:** Given wall thickness $L$, conductivity $\kappa$, heat flux $q''$ (or end temperatures $T_1, T_2$); asked for *local $\sigma$* or total $\dot{X}_{\text{destroyed}}$.
- **3-Minute Steps:**
  1. Compute steady heat flux $q'' = (T_1 - T_2) / \sum (L_i/\kappa_i)$.
  2. Local volumetric entropy production at temperature $T(x)$: $\sigma(x) = (q'')^2 / (\kappa T^2)$.
  3. Total rate across area $A$: $\dot{S}_{\text{gen}} = q'' A (1/T_2 - 1/T_1)$, and $\dot{X}_{\text{destroyed}} = T_0 \dot{S}_{\text{gen}}$.
- **Traps & conventions:** Distinguish volumetric $\sigma$ ($\text{W}/(\text{m}^3\cdot\text{K})$) from total $\dot{S}_{\text{gen}}$ ($\text{W/K}$).
- **Sanity check:** $\sigma$ must be larger on the colder face of a single homogeneous layer.

### Pattern 4: Thermoelectric generator ($ZT$) efficiency
- **Spot it:** Given $T_H$, $T_L$, and figure of merit $Z\bar{T}$ (or $\alpha, \sigma_e, \kappa$); asked for $\eta_{\text{TEG,max}}$ or electrical power $\dot{W}_{\text{elec}}$.
- **3-Minute Steps:**
  1. If $Z\bar{T}$ is not given, compute $Z\bar{T} = \alpha^2 \sigma_e \bar{T} / \kappa$ with $\bar{T} = (T_H + T_L)/2$.
  2. Compute $M = \sqrt{1 + Z\bar{T}}$ and $\eta_C = 1 - T_L/T_H$.
  3. $\eta_{\text{TEG,max}} = \eta_C (M - 1) / (M + T_L/T_H)$.
- **Traps & conventions:** Make sure $\sigma_e$ is electrical conductivity ($\text{S/m}$), not entropy production density $\sigma$, and convert $\alpha$ from $\mu\text{V/K}$ to $\text{V/K}$ ($10^{-6}$).
- **Sanity check:** $\eta_{\text{TEG,max}} < \eta_C$ and $\eta_{II} = (M - 1)/(M + T_L/T_H) < 1$.

---

## Appendix A. Formula sheet

| Group | Relation | Symbols & Units |
|---|---|---|
| **Local Gibbs & entropy balance** | $T\,ds = du + P\,dv - \sum_i \mu_i\,dc_i$, $\quad \rho \dfrac{ds}{dt} = -\nabla \cdot \mathbf{J}_s + \sigma$ | $\sigma \ge 0$ in $\text{W}/(\text{m}^3\cdot\text{K})$; $\dot{S}_{\text{gen}} = \int_V \sigma\,dV$ |
| **Bilinear production & 1D conduction** | $\sigma = \sum_k J_k X_k \ge 0$, $\quad \sigma_{\text{cond}} = \dfrac{\kappa}{T^2}\left(\dfrac{dT}{dx}\right)^2 = \dfrac{(q'')^2}{\kappa T^2}$ | $q''$ ($\text{W/m}^2$), $\kappa$ ($\text{W}/(\text{m}\cdot\text{K})$), $T$ ($\text{K}$) |
| **Linear laws & Onsager symmetry** | $J_i = \sum_j L_{ij} X_j$, $\quad L_{ij} = L_{ji}$ (zero magnetic field) | $L_{ii} \ge 0$, $\quad L_{11}L_{22} - L_{12}^2 \ge 0$ |
| **Thermoelectric Kelvin relations** | $\Pi = \alpha T$, $\quad \mu_T = T\dfrac{d\alpha}{dT}$ | $\alpha$ ($\text{V/K}$), $\Pi$ ($\text{V}$), $\mu_T$ ($\text{V/K}$) |
| **TEG figure of merit & efficiency** | $ZT = \dfrac{\alpha^2 \sigma_e T}{\kappa}$, $\quad \eta_{\text{TEG,max}} = \left(1 - \dfrac{T_L}{T_H}\right)\dfrac{M - 1}{M + T_L/T_H}$ | $M = \sqrt{1 + Z\bar{T}}$, $\quad \bar{T} = (T_H + T_L)/2$ |
| **Endoreversible heat rates** | $\dot{Q}_H = K_H(T_H - T_1')$, $\quad \dot{Q}_L = K_L(T_2' - T_L)$, $\quad \dfrac{\dot{Q}_H}{T_1'} = \dfrac{\dot{Q}_L}{T_2'}$ | $K_H, K_L$ in $\text{W/K}$ or $\text{kW/K}$ |
| **Curzon-Ahlborn limit** | $\eta_{\text{CA}} = 1 - \sqrt{\dfrac{T_L}{T_H}}$, $\quad \dot{W}_{\max} = K_{\text{eff}}\left(\sqrt{T_H} - \sqrt{T_L}\right)^2$ | $K_{\text{eff}} = \dfrac{K_H K_L}{K_H + K_L}$ |
| **Optimal conductance split (EGM)** | $K_{H,\text{opt}} = K_{L,\text{opt}} = \dfrac{K_{\text{tot}}}{2} \implies K_{\text{eff,max}} = \dfrac{K_{\text{tot}}}{4}$ | Fixed inventory $K_{\text{tot}} = K_H + K_L$ |
| **Ecological optimum** | $E = \dot{W} - T_L \dot{S}_{\text{gen}}$, $\quad \eta_{\text{eco}} = 1 - \sqrt{\dfrac{\tau(1+\tau)}{2}}$ | $\tau = T_L / T_H$; $\quad \eta_{\text{CA}} < \eta_{\text{eco}} < \eta_C$ |

---

## Appendix B. Engineering & conceptual traps

1. **Treating $\eta_{\text{CA}}$ as an absolute Second-Law ceiling:** Unlike $\eta_C$, which no engine can exceed, $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$ is the efficiency *at maximum power* under Newtonian heat transfer. Real plants can operate above $\eta_{\text{CA}}$ (between $\eta_{\text{CA}}$ and $\eta_C$) by accepting lower power density or adding regeneration.
2. **Adding $K_H$ and $K_L$ in parallel when computing $\dot{W}_{\max}$:** Because heat enters through $K_H$ and rejects through $K_L$ sequentially, the two thermal resistances ($1/K_H + 1/K_L$) add in series, giving $K_{\text{eff}} = K_H K_L/(K_H + K_L) = K_{\text{tot}}/4$ at the optimal split, never $K_{\text{tot}}$.
3. **Confusing $T_1', T_2'$ with reservoir temperatures $T_H, T_L$:** The working fluid sits inside the external temperature drops ($T_L < T_2' < T_1' < T_H$), so its internal efficiency $\eta = 1 - T_2'/T_1'$ is strictly less than $\eta_C = 1 - T_L/T_H$.
4. **Substituting ${}^\circ\text{C}$ or ${}^\circ\text{F}$ into $\sqrt{T_L/T_H}$ or $1/T^2$:** Every thermodynamic temperature ratio and local entropy production formula requires absolute temperature ($\text{K}$ or ${}^\circ\text{R}$).
5. **Assuming Prigogine's minimum entropy production applies far from equilibrium:** The minimum entropy production theorem holds only in the **linear** regime with constant, symmetric $L_{ij}$ coefficients; turbulent flows and oscillating chemical reactions can violate it.
6. **Confusing electrical conductivity $\sigma_e$ with entropy production density $\sigma$:** Both share the symbol $\sigma$ in different subfields; track units ($\text{S/m}$ vs. $\text{W}/(\text{m}^3\cdot\text{K})$) carefully.
7. **Forgetting the factor of $10^{-6}$ on Seebeck coefficients:** Material datasheets typically report $\alpha$ in $\mu\text{V/K}$ (for example, $200\ \mu\text{V/K} = 200 \times 10^{-6}\ \text{V/K}$). Squaring $\alpha$ without converting to $\text{V/K}$ inflates $ZT$ by $10^{12}$.
8. **Assuming $L_{12} = L_{21}$ holds in strong magnetic fields:** Under an external magnetic field $\mathbf{B}$, microscopic time-reversal flips $\mathbf{B} \to -\mathbf{B}$, so the Onsager-Casimir relation $L_{ij}(\mathbf{B}) = L_{ji}(-\mathbf{B})$ applies instead.
9. **Assuming local equilibrium holds everywhere:** Shock fronts, rarefied hypersonic flows, and nanoscale ballistic transport violate the local equilibrium hypothesis because gradients vary over a single mean free path.
10. **Neglecting parasitic heat leaks when sketching $\dot{W}$ vs. $\eta$:** Without a bypass heat leak, $\eta$ rises all the way to $\eta_C$ as $\dot{W} \to 0$; with any real heat leak $K_{\text{leak}} > 0$, $\eta$ drops back to $0$ at zero power and closes the curve into a loop.

---

## Appendix C. Source index

### Primary references

| Reference | Scope in this pack | Mapped to pack section |
|---|---|---|
| F. L. Curzon and B. Ahlborn, *Am. J. Phys.* 43, 22-24 (1975) | Endoreversible heat engine model, $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H}$, power-plant table | Sections 1, 5 |
| Adrian Bejan, *Entropy Generation Minimization* (CRC Press, 1996) | Local $\sigma_{\text{cond}}$, EGM optimal conductance allocation, heat-leak loops, ecological criterion | Sections 2, 5, 6 |
| S. R. de Groot and P. Mazur, *Non-Equilibrium Thermodynamics* (1962) | Local equilibrium, local entropy balance, Onsager symmetry, Curie-Prigogine, Prigogine theorem | Sections 2, 3 |
| H. B. Callen, *Thermodynamics and an Introduction to Thermostatistics*, 2nd ed. (1985), Ch. 14 | Conjugate fluxes/forces, Onsager-Casimir relations, thermoelectric Kelvin relations and $ZT$ | Sections 2, 3, 4 |
| [[Exergy, Availability, Irreversibility, and Second-Law Efficiency]] | Global $S_{\text{gen}}$, Gouy-Stodola theorem $X_{\text{destroyed}} = T_0 S_{\text{gen}}$, $\eta_C$, $\eta_{II}$ | Cross-linked in Assumed background and Sections 1, 2, 4, 5 |

### Figure manifest (`.webp` assets in `Images/`)

| Figure file | Section | Content & data basis |
|---|---|---|
| `neq-01-zero-power-paradox.webp` | Section 1.2 | Dimensionless power $\dot{W}/(K_{\text{eff}}T_H)$ vs. efficiency $\eta$ showing Carnot zero-power point and Curzon-Ahlborn peak ($T_H = 900\ \text{K}, T_L = 300\ \text{K}$) |
| `neq-06-composite-wall-sigma.webp` | Section 2.2 | Linear $T(x)$ and local $\sigma(x)$ profile across the $100\text{-mm}$ insulation layer of Worked Example 1 |
| `neq-02-onsager-coupling-matrix.webp` | Section 3.2 | Two-flux Onsager coupling schematic ($L_{qm} = L_{mq}$) and Second-Law stability bound $L_{12}^2 \le L_{11}L_{22}$ |
| `neq-03-thermoelectric-zt-efficiency.webp` | Section 4.3 | Maximum TEG efficiency $\eta_{\text{TEG,max}}$ vs. $ZT$ ($T_H = 600\ \text{K}, T_L = 300\ \text{K}$) with $\text{Bi}_2\text{Te}_3$ ($ZT \approx 1$) and nanostructured ($ZT \approx 2$) markers |
| `neq-04-endoreversible-cycle-ts.webp` | Section 5.1 | Endoreversible heat engine schematic ($K_H, K_L$) and $T$–$S$ diagram comparing ideal Carnot vs. internal Carnot core ($T_1', T_2'$) |
| `neq-05-power-efficiency-loop.webp` | Section 6.1 | Power-efficiency curves with ($K_{\text{leak}}/K_{\text{eff}} = 0.08$) and without ($K_{\text{leak}} = 0$) parasitic heat leak, marking $\eta_{\text{CA}}$ and $\eta_{\text{eco}}$ |
