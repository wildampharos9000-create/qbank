---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Advanced math: matrices, vectors & complex numbers"
subtopic:
  - "Matrices & determinants"
  - "Vectors"
concepts:
  - Einstein summation convention, free and dummy indices, Kronecker delta, and Levi-Civita permutation symbol
  - Cartesian tensors, orthogonal coordinate transformations, and tensor algebra (contraction, outer product, double dot product)
  - symmetric, skew-symmetric, hydrostatic (spherical), and deviatoric tensor decompositions
  - principal values, principal directions, stress invariants (I1, I2, I3, J2, J3), von Mises equivalent stress, and Cayley-Hamilton theorem
  - Cauchy stress principle, traction vector, Cauchy's equations of motion, and symmetry from angular momentum balance
  - Lagrangian and Eulerian descriptions, deformation gradient F, Green-Lagrange finite strain E, infinitesimal strain, and Saint-Venant compatibility
  - velocity gradient, rate-of-deformation tensor D, spin tensor W, and vorticity
  - fourth-order elasticity stiffness tensor C_ijkl, material symmetry reduction (81 to 21 to 9 to 5 to 2), Lame constants, and Voigt matrix form
  - Newtonian viscous fluid stress tensor, Stokes' hypothesis, and Navier-Stokes equations in tensor form
  - curvilinear coordinates, covariant and contravariant bases, metric tensor g_ij, Christoffel symbols, and covariant derivatives
board-subject: MESL
status: unread
sources:
  - "W. Michael Lai, David Rubin, and Erhard Krempl, Introduction to Continuum Mechanics, 4th ed. (Butterworth-Heinemann, 2009), Ch. 2-6"
  - "G. Thomas Mase, Ronald E. Smelser, and Jenn Stroud Rossmann, Continuum Mechanics for Engineers, 4th ed. (CRC Press, 2020), Ch. 2-7, App. A"
  - "Gerhard A. Holzapfel, Nonlinear Solid Mechanics: A Continuum Approach for Engineering (Wiley, 2000), Ch. 1-4"
  - "Lawrence E. Malvern, Introduction to the Mechanics of a Continuous Medium (Prentice-Hall, 1969), Ch. 2-6"
  - "Vault prerequisites: [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]], [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]], [[Advanced math- matrices, vectors & complex numbers]], [[Stress and Strain Transformation]]"
tags:
  - Advanced-mathematics-for-ME
  - Tensor-calculus
  - Continuum-mechanics
  - Index-notation
  - Stress-tensor
  - Strain-tensor
  - Curvilinear-coordinates
  - optional
needs:
  - "[[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]]"
  - "[[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]]"
---

# Tensor Calculus for Continuum Mechanics (optional)

> [!abstract] Overview
> - **Section 1** introduces Einstein index notation, the Kronecker delta $\delta_{ij}$, and the Levi-Civita symbol $\varepsilon_{ijk}$, showing how the $\varepsilon\text{-}\delta$ identity turns multi-page 3D vector proofs into three-line algebraic checks (Worked Example 1).
> - **Section 2** defines Cartesian tensors as coordinate-independent linear maps, derives the orthogonal rotation law $\mathbf{T}' = \mathbf{Q}\mathbf{T}\mathbf{Q}^T$, splits any second-order tensor into symmetric/skew and hydrostatic/deviatoric parts, and ties tensor invariants ($I_1, I_2, I_3, J_2, J_3$) directly to the Spectral Theorem and von Mises yielding (Worked Example 2).
> - **Section 3** derives Cauchy's stress formula $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$ from the equilibrium of an infinitesimal tetrahedron, proves stress symmetry from angular momentum balance, and builds Cauchy's equations of motion via the Tensor Divergence Theorem (Worked Example 3).
> - **Section 4** develops continuum kinematics from the deformation gradient $\mathbf{F}$ and Green-Lagrange finite strain $\mathbf{E}$ down to small-strain linearization $\varepsilon_{ij}$, Saint-Venant compatibility, and the fluid rate-of-deformation tensor $\mathbf{D}$ (Worked Example 4).
> - **Section 5** formulates linear elasticity through the fourth-order stiffness tensor $C_{ijkl}$, tracks the symmetry reduction from 81 constants to 2 isotropic Lamé parameters ($\lambda, \mu$), builds the $6\times 6$ Voigt matrix, and derives the Navier-Stokes equations from the Newtonian viscous stress tensor (Worked Example 5).
> - **Section 6** extends tensor calculus to curvilinear coordinates through the metric tensor $g_{ij}$, Christoffel symbols $\Gamma^k_{ij}$, and covariant differentiation, deriving cylindrical equilibrium equations for thick-walled pressure vessels (Worked Example 6).
> - **Section 7, the Board-Exam Solving Guide, and Appendices A through C** supply six folded self-checks, five fast calculation patterns, a consolidated formula sheet, twelve common traps, and the source and figure index.

**Sources.** Primary continuum mechanics derivations follow W. Michael Lai, David Rubin, and Erhard Krempl, *Introduction to Continuum Mechanics*, 4th ed. (cited as *Lai, Rubin & Krempl 4e*) and G. Thomas Mase, Ronald E. Smelser, and Jenn Stroud Rossmann, *Continuum Mechanics for Engineers*, 4th ed. (cited as *Mase, Smelser & Rossmann 4e*). Finite-strain kinematics and nonlinear elasticity conventions follow Gerhard A. Holzapfel, *Nonlinear Solid Mechanics* (cited as *Holzapfel*) and Lawrence E. Malvern, *Introduction to the Mechanics of a Continuous Medium* (cited as *Malvern*). Because this is an optional advanced topic outside the core Philippine ME board curriculum, all worked examples are self-contained engineering applications built on these standard references and verified in Python.

**How to read this pack.** Sections 1 and 2 build the algebraic language of indices, rotations, and invariants. Sections 3 and 4 apply that language to stress equilibrium and deformation kinematics in solids and fluids. Section 5 links stress to strain and strain rate through fourth-order constitutive tensors. Section 6 removes the restriction to flat Cartesian axes so the same tensor laws work in cylindrical pipes and spherical vessels. Every worked example carries explicit units and exact arithmetic checks.

**Assumed background.** Matrix multiplication, determinants, orthogonal matrices, eigenvalues, and the Spectral Theorem live in [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]] and Sections 1 to 2 of [[Advanced math- matrices, vectors & complex numbers]]. Partial derivatives, the del operator $\nabla$, divergence, curl, cylindrical/spherical coordinates, and Gauss's Divergence Theorem live in [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]]. Two-dimensional stress transformation, Mohr's circle, and failure theories live in [[Stress and Strain Transformation]] and [[Stress, Strain and Mechanical Properties]].

## 1. Indicial notation, Kronecker delta, and the Levi-Civita symbol

> [!tip] Quick fact
> - **Einstein summation convention:** Any index letter repeated **exactly twice** in a single term is summed over $1, 2, 3$ (a **dummy index**). An index appearing once in every term is a **free index**.
> - **Illegal triple index:** A single term in Cartesian index notation cannot contain the same index letter three or more times. If you see $a_i b_i c_i$, a summation was mislabeled.
> - **Kronecker delta:** $\delta_{ij} = 1$ when $i = j$ and $0$ when $i \ne j$. In 3D, $\delta_{ii} = \delta_{11} + \delta_{22} + \delta_{33} = 3$.
> - **$\varepsilon\text{-}\delta$ identity:** $\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$. Nearly every 3D cross-product identity reduces to one application of this rule.

### 1.1 Why mechanical engineers need tensors and index notation

Temperature at a point inside a turbine blade is a single number: a **scalar** (rank 0). Fluid velocity at that point needs a magnitude and one direction, which requires 3 components in 3D space: a **vector** (rank 1). Internal force intensity inside a loaded steel shaft needs more information than a single vector. If you slice the shaft with an imaginary plane through point $P$, the force per unit area (the traction vector $\mathbf{t}$) acting on that cut depends on **which direction the cut plane faces** (its unit normal $\hat{\mathbf{n}}$). Changing the cut orientation at the exact same point changes both the magnitude and the direction of the internal force vector.

A physical quantity that linearly maps one direction vector (the cut normal $\hat{\mathbf{n}}$) into another vector (the traction $\mathbf{t}$) is a **second-order tensor** (rank 2). In 3D, it has $3^2 = 9$ components. Writing out 9 stress components, 9 strain components, and 81 elastic stiffness components in $(x, y, z)$ longhand turns every derivation into pages of algebra. **Indicial notation** replaces $(x, y, z)$ with $(x_1, x_2, x_3)$ and the orthonormal Cartesian basis $(\mathbf{i}, \mathbf{j}, \mathbf{k})$ with $(\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3)$, compressing entire systems of 3D equations into single lines while preserving full coordinate-system rigor *(Lai, Rubin & Krempl 4e, Ch. 2, p. 3; Mase, Smelser & Rossmann 4e, Ch. 2)*.

### 1.2 Einstein summation convention: free and dummy indices

Let a vector $\mathbf{v}$ be written in the right-handed orthonormal basis $\{\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3\}$ as $\mathbf{v} = v_1\hat{\mathbf{e}}_1 + v_2\hat{\mathbf{e}}_2 + v_3\hat{\mathbf{e}}_3 = \sum_{i=1}^3 v_i\hat{\mathbf{e}}_i$. Under the **Einstein summation convention**, we drop the $\sum$ sign whenever an index repeats twice in a single product term:

$$\mathbf{v} = v_i \hat{\mathbf{e}}_i, \qquad \mathbf{a} \cdot \mathbf{b} = a_i b_i = a_1 b_1 + a_2 b_2 + a_3 b_3$$

> [!info] Free index vs. dummy index
> A **dummy (bound) index** appears **exactly twice** in a single term and implies summation from $1$ to $3$. Its letter is arbitrary: $a_i b_i = a_k b_k = a_m b_m$.
>
> A **free index** appears **exactly once** in every additive term on both sides of an equation. It takes each value $1, 2, 3$ independently, so $k$ free indices represent $3^k$ scalar equations.
>
> Rules:
> 1. Every term in a valid equation must have the **exact same set of free indices**.
> 2. A dummy index may be renamed freely as long as it does not collide with an existing free or dummy index in the same term.
> 3. An index cannot appear three or more times in one term (e.g., $A_{ii} v_i$ is invalid; write $A_{jj} v_i$ if you mean $(\text{tr}\,\mathbf{A})v_i$).
>
> *(Lai, Rubin & Krempl 4e, Sec. 2.2; Mase, Smelser & Rossmann 4e, Sec. 2.2)*

Partial derivatives with respect to Cartesian coordinates $x_j$ use the **comma notation**:

$$f_{,j} \equiv \frac{\partial f}{\partial x_j}, \qquad v_{i,j} \equiv \frac{\partial v_i}{\partial x_j}, \qquad \sigma_{ij,j} \equiv \frac{\partial \sigma_{i1}}{\partial x_1} + \frac{\partial \sigma_{i2}}{\partial x_2} + \frac{\partial \sigma_{i3}}{\partial x_3}$$

With comma notation, the differential operators from [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] become one-line index expressions: gradient $(\nabla f)_i = f_{,i}$, divergence $\nabla \cdot \mathbf{v} = v_{i,i}$, and Laplacian $\nabla^2 f = f_{,ii}$.

### 1.3 Kronecker delta ($\delta_{ij}$) and Levi-Civita symbol ($\varepsilon_{ijk}$)

Two constant numerical arrays encode all dot products, cross products, and basis-vector geometry in right-handed Cartesian coordinates.

> [!info] Kronecker delta ($\delta_{ij}$)
> The **Kronecker delta** is the component form of the $3\times 3$ identity matrix $\mathbf{I}$, defined by the inner product of orthonormal basis vectors:
>
> $$\delta_{ij} = \hat{\mathbf{e}}_i \cdot \hat{\mathbf{e}}_j = \begin{cases} 1, & i = j \\ 0, & i \ne j \end{cases}$$
>
> **Substitution (sifting) property:** Contracting $\delta_{ij}$ with any indexed quantity replaces index $j$ by $i$ (or $i$ by $j$):
> $$\delta_{ij} v_j = v_i, \qquad \delta_{ij} A_{jk} = A_{ik}, \qquad \delta_{ij}\delta_{jk} = \delta_{ik}, \qquad \delta_{ii} = 3, \qquad \delta_{ij}\delta_{ij} = 3$$
>
> *(Mase, Smelser & Rossmann 4e, Sec. 2.2.1)*

> [!info] Levi-Civita (permutation) symbol ($\varepsilon_{ijk}$)
> The **Levi-Civita symbol** (also called the alternating tensor) is defined by the scalar triple product of the right-handed orthonormal basis vectors:
>
> $$\varepsilon_{ijk} = (\hat{\mathbf{e}}_i \times \hat{\mathbf{e}}_j) \cdot \hat{\mathbf{e}}_k = \begin{cases} +1, & (i,j,k) \in \{(1,2,3),\; (2,3,1),\; (3,1,2)\} \text{ (even/cyclic)} \\ -1, & (i,j,k) \in \{(1,3,2),\; (3,2,1),\; (2,1,3)\} \text{ (odd/anti-cyclic)} \\ 0, & \text{any two indices are equal} \end{cases}$$
>
> Swapping any two adjacent indices flips the sign: $\varepsilon_{ijk} = -\varepsilon_{jik} = -\varepsilon_{ikj}$. Cyclic rotation preserves the sign: $\varepsilon_{ijk} = \varepsilon_{jki} = \varepsilon_{kij}$.
>
> *(Lai, Rubin & Krempl 4e, Sec. 2.4; Malvern, Sec. 2.2)*

Because $\hat{\mathbf{e}}_i \times \hat{\mathbf{e}}_j = \varepsilon_{ijk}\hat{\mathbf{e}}_k$, cross products, curls, and $3\times 3$ determinants all take compact index forms:
- **Cross product:** $(\mathbf{a} \times \mathbf{b})_i = \varepsilon_{ijk} a_j b_k$.
- **Curl:** $(\nabla \times \mathbf{v})_i = \varepsilon_{ijk} v_{k,j} = \varepsilon_{ijk}\frac{\partial v_k}{\partial x_j}$.
- **Scalar triple product:** $\mathbf{a} \cdot (\mathbf{b} \times \mathbf{c}) = \varepsilon_{ijk} a_i b_j c_k$.
- **Determinant of a $3\times 3$ matrix $\mathbf{A}$:** $\det(\mathbf{A}) = \varepsilon_{ijk} A_{1i} A_{2j} A_{3k} = \varepsilon_{ijk} A_{i1} A_{j2} A_{k3}$.

![[tc-01-index-contraction-basis.webp|480]]
*Right-handed Cartesian basis, Levi-Civita cyclic parity wheel, and tensor order reduction under index contraction. Drawn from standard Cartesian tensor definitions (Lai, Rubin & Krempl 4e, Ch. 2).*

### 1.4 The $\varepsilon\text{-}\delta$ identity and rapid vector proofs

Whenever two cross products appear in one expression (such as $\mathbf{a} \times (\mathbf{b} \times \mathbf{c})$ or $\nabla \times (\nabla \times \mathbf{v})$), two Levi-Civita symbols multiply and share one dummy index. Their product reduces to Kronecker deltas via the **$\varepsilon\text{-}\delta$ identity**:

$$\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$$

Read the index pairing visually: **match first-with-first minus first-with-second** after aligning the shared dummy index $i$ in the same slot (using cyclic shifts $\varepsilon_{kij} = \varepsilon_{ijk}$ if needed). Contracting one more pair gives two useful corollaries:

$$\varepsilon_{ijk}\varepsilon_{ijn} = 2\delta_{kn}, \qquad \varepsilon_{ijk}\varepsilon_{ijk} = 6$$

**Symmetric-skew cancellation rule:** If $S_{ij} = S_{ji}$ is symmetric and $W_{ij} = -W_{ji}$ is skew-symmetric, then their double contraction is identically zero:

$$S_{ij} W_{ij} = S_{ji}(-W_{ji}) = -S_{ji}W_{ji} = -S_{ij}W_{ij} \implies S_{ij} W_{ij} = 0$$

This single fact proves two universal identities from [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] in one line each:
1. **Curl of a gradient:** $[\nabla \times (\nabla f)]_i = \varepsilon_{ijk} f_{,kj} = 0$, because $f_{,kj} = f_{,jk}$ is symmetric in $(j, k)$ (Clairaut's theorem) while $\varepsilon_{ijk}$ is skew-symmetric in $(j, k)$.
2. **Divergence of a curl:** $\nabla \cdot (\nabla \times \mathbf{v}) = (\varepsilon_{ijk} v_{k,j})_{,i} = \varepsilon_{ijk} v_{k,ji} = 0$, because $v_{k,ji}$ is symmetric in $(i, j)$ while $\varepsilon_{ijk}$ is skew-symmetric in $(i, j)$.

> [!example] Worked Example 1. Index-notation proof of Lagrange's identity and explicit tensor contractions
> **(a)** Using Cartesian index notation and the $\varepsilon\text{-}\delta$ identity, prove Lagrange's vector identity:
> $$(\mathbf{a} \times \mathbf{b}) \cdot (\mathbf{c} \times \mathbf{d}) = (\mathbf{a} \cdot \mathbf{c})(\mathbf{b} \cdot \mathbf{d}) - (\mathbf{a} \cdot \mathbf{d})(\mathbf{b} \cdot \mathbf{c})$$
> **(b)** Verify Part (a) numerically for $\mathbf{a} = \langle 2, -1, 3 \rangle$, $\mathbf{b} = \langle 1, 4, -2 \rangle$, $\mathbf{c} = \langle -3, 0, 5 \rangle$, and $\mathbf{d} = \langle 2, 1, -1 \rangle$, and compute $\mathbf{a} \cdot (\mathbf{b} \times \mathbf{c})$.
> **(c)** Given $A_{ij} = \begin{bmatrix} 2 & -1 & 0 \\ 3 & 4 & -2 \\ 1 & 0 & 5 \end{bmatrix}$ and $B_{ij} = \begin{bmatrix} 1 & 2 & -1 \\ 0 & -3 & 2 \\ 4 & 1 & 0 \end{bmatrix}$, evaluate the trace $A_{ii}$, the single contraction $C_{ik} = A_{ij}B_{jk}$, and the double contraction $A_{ij}B_{ij}$.
>
> **Basis:** Right-handed orthonormal Cartesian basis $\{\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3\}$; dimensionless vectors and matrices.
>
> **Step 1: Proof of Lagrange's identity via $\varepsilon_{ijk}$**
> Write both cross products in component form with distinct dummy indices:
> $$(\mathbf{a} \times \mathbf{b})_i = \varepsilon_{ijk} a_j b_k, \qquad (\mathbf{c} \times \mathbf{d})_i = \varepsilon_{imn} c_m d_n$$
> Contract over the shared index $i$:
> $$(\mathbf{a} \times \mathbf{b}) \cdot (\mathbf{c} \times \mathbf{d}) = (\varepsilon_{ijk} a_j b_k)(\varepsilon_{imn} c_m d_n) = (\varepsilon_{ijk}\varepsilon_{imn}) a_j b_k c_m d_n$$
> Apply $\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$:
> $$= (\delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}) a_j b_k c_m d_n = (a_m c_m)(b_n d_n) - (a_n d_n)(b_m c_m) = (\mathbf{a}\cdot\mathbf{c})(\mathbf{b}\cdot\mathbf{d}) - (\mathbf{a}\cdot\mathbf{d})(\mathbf{b}\cdot\mathbf{c})$$
>
> **Step 2: Numerical verification of Part (b)**
> Compute cross products:
> $$\mathbf{a} \times \mathbf{b} = \langle (-1)(-2) - (3)(4),\; (3)(1) - (2)(-2),\; (2)(4) - (-1)(1) \rangle = \langle -10,\; 7,\; 9 \rangle$$
> $$\mathbf{c} \times \mathbf{d} = \langle (0)(-1) - (5)(1),\; (5)(2) - (-3)(-1),\; (-3)(1) - (0)(2) \rangle = \langle -5,\; 7,\; -3 \rangle$$
> Left-hand side:
> $$(\mathbf{a}\times\mathbf{b})\cdot(\mathbf{c}\times\mathbf{d}) = (-10)(-5) + (7)(7) + (9)(-3) = 50 + 49 - 27 = 72$$
> Right-hand side dot products:
> $$\mathbf{a}\cdot\mathbf{c} = (2)(-3) + (-1)(0) + (3)(5) = 9, \qquad \mathbf{b}\cdot\mathbf{d} = (1)(2) + (4)(1) + (-2)(-1) = 8$$
> $$\mathbf{a}\cdot\mathbf{d} = (2)(2) + (-1)(1) + (3)(-1) = 0, \qquad \mathbf{b}\cdot\mathbf{c} = (1)(-3) + (4)(0) + (-2)(5) = -13$$
> $$(\mathbf{a}\cdot\mathbf{c})(\mathbf{b}\cdot\mathbf{d}) - (\mathbf{a}\cdot\mathbf{d})(\mathbf{b}\cdot\mathbf{c}) = (9)(8) - (0)(-13) = 72$$
> Scalar triple product using cyclic symmetry $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}$:
> $$\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = (-10)(-3) + (7)(0) + (9)(5) = 30 + 0 + 45 = 75$$
>
> **Step 3: Matrix trace, single contraction, and double contraction**
> Trace $A_{ii}$:
> $$A_{ii} = A_{11} + A_{22} + A_{33} = 2 + 4 + 5 = 11$$
> Single contraction $C_{ik} = A_{ij}B_{jk}$ is ordinary matrix multiplication $\mathbf{C} = \mathbf{A}\mathbf{B}$:
> $$\mathbf{C} = \begin{bmatrix} 2 & -1 & 0 \\ 3 & 4 & -2 \\ 1 & 0 & 5 \end{bmatrix}\begin{bmatrix} 1 & 2 & -1 \\ 0 & -3 & 2 \\ 4 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 2 & 7 & -4 \\ -5 & -8 & 5 \\ 21 & 7 & -1 \end{bmatrix}$$
> Double contraction $A_{ij}B_{ij}$ sums all 9 elementwise products:
> $$A_{ij}B_{ij} = (2)(1) + (-1)(2) + (0)(-1) + (3)(0) + (4)(-3) + (-2)(2) + (1)(4) + (0)(1) + (5)(0)$$
> $$A_{ij}B_{ij} = 2 - 2 + 0 + 0 - 12 - 4 + 4 + 0 + 0 = -12$$
>
> > [!success] Answer
> > **(a)** Proved via $\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$.
> > **(b)** Both sides equal $72$; scalar triple product $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = 75$.
> > **(c)** $A_{ii} = 11$, $\mathbf{A}\mathbf{B} = \begin{bmatrix} 2 & 7 & -4 \\ -5 & -8 & 5 \\ 21 & 7 & -1 \end{bmatrix}$, and $A_{ij}B_{ij} = -12$.

---

## 2. Cartesian tensors, transformation laws, and decomposition

> [!tip] Quick fact
> - **Coordinate-free definition:** A second-order tensor $\mathbf{T}$ is a linear transformation mapping vectors to vectors ($\mathbf{T}(\alpha\mathbf{u} + \beta\mathbf{v}) = \alpha\mathbf{T}\mathbf{u} + \beta\mathbf{T}\mathbf{v}$). A $3\times 3$ matrix is only its **component representation** in a chosen basis.
> - **Rotation transformation law:** Under a basis rotation with direction-cosine matrix $Q_{ij} = \hat{\mathbf{e}}'_i \cdot \hat{\mathbf{e}}_j$, a second-order Cartesian tensor transforms as $T'_{ij} = Q_{ip} Q_{jq} T_{pq}$, or in matrix form $\mathbf{T}' = \mathbf{Q}\mathbf{T}\mathbf{Q}^T$.
> - **Hydrostatic-deviatoric split:** $\boldsymbol{\sigma} = \sigma_m \mathbf{I} + \mathbf{s}$ with mean stress $\sigma_m = \frac{1}{3}I_1$ and $\text{tr}(\mathbf{s}) = 0$. Ductile metal yielding depends on the deviatoric part $\mathbf{s}$ through $J_2 = \frac{1}{2}s_{ij}s_{ij}$ and $\sigma_{\text{vM}} = \sqrt{3J_2}$.
> - **Spectral Theorem for symmetric tensors:** Every real symmetric second-order tensor has three real eigenvalues (principal values) and three mutually orthogonal principal directions, regardless of which coordinate axes were used to write its components.

### 2.1 Tensors as linear maps and coordinate invariance

Not every $3\times 3$ table of numbers is a second-order tensor. A list of nine unrelated plant measurements (three temperatures, three pressures, three flow rates) arranged in a $3\times 3$ grid does not represent a physical geometric object. If you rotate your coordinate axes, those nine numbers stay fixed rather than mixing according to geometry.

A genuine physical quantity must be independent of the observer's coordinate axes. Following the coordinate-free (Axler-style) view of linear algebra from [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]], a **second-order tensor** $\mathbf{T}$ is a linear operator that takes any 3D vector $\mathbf{u}$ and returns a 3D vector $\mathbf{w} = \mathbf{T}\mathbf{u}$. Once you pick an orthonormal basis $\{\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3\}$, its components are $T_{ij} = \hat{\mathbf{e}}_i \cdot (\mathbf{T}\hat{\mathbf{e}}_j)$.

Now rotate to a new right-handed orthonormal basis $\{\hat{\mathbf{e}}'_1, \hat{\mathbf{e}}'_2, \hat{\mathbf{e}}'_3\}$. Define the **orthogonal transformation matrix** $\mathbf{Q}$ whose entries are the direction cosines between the new and old axes:

$$Q_{ij} = \hat{\mathbf{e}}'_i \cdot \hat{\mathbf{e}}_j = \cos(\angle(\hat{\mathbf{e}}'_i, \hat{\mathbf{e}}_j))$$

Because both bases are orthonormal and right-handed, $\mathbf{Q}$ is proper orthogonal: $\mathbf{Q}\mathbf{Q}^T = \mathbf{Q}^T\mathbf{Q} = \mathbf{I}$ (in index form, $Q_{ik}Q_{jk} = \delta_{ij}$ and $Q_{ki}Q_{kj} = \delta_{ij}$) and $\det(\mathbf{Q}) = +1$. A vector $\mathbf{u}$ is unchanged physically ($\mathbf{u} = u_p\hat{\mathbf{e}}_p = u'_i\hat{\mathbf{e}}'_i$), so taking the dot product with $\hat{\mathbf{e}}'_i$ gives $u'_i = Q_{ip}u_p$. Applying the same basis change to $\mathbf{w} = \mathbf{T}\mathbf{u}$ yields the **Cartesian tensor transformation law** *(Lai, Rubin & Krempl 4e, Sec. 2.11; Mase, Smelser & Rossmann 4e, Sec. 2.5)*:

> [!info] Cartesian tensor transformation laws
> Under an orthogonal rotation $Q_{ij} = \hat{\mathbf{e}}'_i \cdot \hat{\mathbf{e}}_j$:
> - **Rank 0 (scalar):** $\phi' = \phi$
> - **Rank 1 (vector):** $v'_i = Q_{ip} v_p \iff \mathbf{v}' = \mathbf{Q}\mathbf{v}$
> - **Rank 2 tensor:** $T'_{ij} = Q_{ip} Q_{jq} T_{pq} \iff \mathbf{T}' = \mathbf{Q}\mathbf{T}\mathbf{Q}^T$
> - **Rank $n$ tensor:** $A'_{i_1 i_2 \cdots i_n} = Q_{i_1 p_1} Q_{i_2 p_2} \cdots Q_{i_n p_n} A_{p_1 p_2 \cdots p_n}$
>
> Inverse transformation (new back to old): $T_{pq} = Q_{ip} Q_{jq} T'_{ij} \iff \mathbf{T} = \mathbf{Q}^T \mathbf{T}' \mathbf{Q}$.
>
> *(Lai, Rubin & Krempl 4e, Sec. 2.11-2.12)*

**Notation check with 2D stress transformation.** For a counterclockwise rotation by angle $\theta$ about the $x_3$-axis, $\hat{\mathbf{e}}'_1 = \cos\theta\,\hat{\mathbf{e}}_1 + \sin\theta\,\hat{\mathbf{e}}_2$ and $\hat{\mathbf{e}}'_2 = -\sin\theta\,\hat{\mathbf{e}}_1 + \cos\theta\,\hat{\mathbf{e}}_2$, giving:

$$\mathbf{Q} = \begin{bmatrix} \cos\theta & \sin\theta & 0 \\ -\sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

Expanding $\boldsymbol{\sigma}' = \mathbf{Q}\boldsymbol{\sigma}\mathbf{Q}^T$ for a plane-stress state recovers $\sigma'_{11} = \sigma_{11}\cos^2\theta + \sigma_{22}\sin^2\theta + 2\sigma_{12}\sin\theta\cos\theta$, matching the 2D transformation equations in [[Stress and Strain Transformation]] Section 1 identically.

### 2.2 Tensor algebra: dyadic products and double contraction

Two additional tensor operations appear constantly in continuum mechanics:
- **Dyadic (outer) product $\mathbf{a} \otimes \mathbf{b}$:** Combines two vectors into a rank-2 tensor with components $(\mathbf{a} \otimes \mathbf{b})_{ij} = a_i b_j$. Acting on any vector $\mathbf{u}$, $(\mathbf{a} \otimes \mathbf{b})\mathbf{u} = (\mathbf{b}\cdot\mathbf{u})\mathbf{a}$. Every rank-2 tensor expands in the basis dyads as $\mathbf{T} = T_{ij}\,\hat{\mathbf{e}}_i \otimes \hat{\mathbf{e}}_j$.
- **Double contraction (inner product) $\mathbf{A} : \mathbf{B}$:** Contracts both index pairs to produce a scalar: $\mathbf{A} : \mathbf{B} = A_{ij} B_{ij} = \text{tr}(\mathbf{A}^T \mathbf{B})$. In solid mechanics, elastic strain energy density is $W = \frac{1}{2}\boldsymbol{\sigma} : \boldsymbol{\varepsilon} = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$.

### 2.3 Additive decompositions: symmetric/skew and hydrostatic/deviatoric

Every second-order tensor $\mathbf{T}$ splits **uniquely** into a symmetric part and a skew-symmetric (antisymmetric) part:

$$\mathbf{T} = \mathbf{T}^{\text{sym}} + \mathbf{T}^{\text{skew}}, \qquad T^{\text{sym}}_{ij} = \frac{1}{2}(T_{ij} + T_{ji}), \qquad T^{\text{skew}}_{ij} = \frac{1}{2}(T_{ij} - T_{ji})$$

A skew-symmetric tensor $\mathbf{W}$ ($W_{ij} = -W_{ji}$) has zeros on its diagonal and only **three** independent components, so in 3D it corresponds uniquely to an **axial vector** $\boldsymbol{\omega}$ via:

$$W_{ij} = -\varepsilon_{ijk}\omega_k \iff \omega_i = -\frac{1}{2}\varepsilon_{ijk} W_{jk}, \qquad \mathbf{W}\mathbf{u} = \boldsymbol{\omega} \times \mathbf{u}$$

In Section 4, this exact split separates a velocity gradient into pure stretching (symmetric rate-of-deformation $\mathbf{D}$) and pure rigid-body rotation (skew spin tensor $\mathbf{W}$, whose axial vector is half the fluid vorticity).

For a symmetric stress tensor $\boldsymbol{\sigma}$, a second additive decomposition separates **volume change** from **shape distortion** *(Mase, Smelser & Rossmann 4e, Sec. 3.6)*:

> [!info] Spherical (hydrostatic) and deviatoric decomposition
> Any second-order stress tensor $\boldsymbol{\sigma}$ splits uniquely into a **hydrostatic (spherical)** part $\sigma_m \mathbf{I}$ and a traceless **deviatoric** part $\mathbf{s}$:
>
> $$\sigma_{ij} = \sigma_m \delta_{ij} + s_{ij}, \qquad \sigma_m = \frac{1}{3}\sigma_{kk} = \frac{\sigma_{11} + \sigma_{22} + \sigma_{33}}{3}, \qquad s_{ij} = \sigma_{ij} - \sigma_m \delta_{ij}$$
>
> Because $s_{kk} = \sigma_{kk} - \sigma_m \delta_{kk} = \sigma_{kk} - 3\left(\frac{1}{3}\sigma_{kk}\right) = 0$, the deviatoric tensor $\mathbf{s}$ has zero trace and produces **zero first-order volume change** in an isotropic material.
>
> *(Lai, Rubin & Krempl 4e, Sec. 4.8; Mase, Smelser & Rossmann 4e, Sec. 3.6)*

Hydrostatic pressure compresses a submerged steel submarine hull uniformly without causing crystalline slip planes to slide. Ductile metals yield almost purely in shear distortion, which is why the von Mises yield criterion depends solely on the deviatoric tensor $\mathbf{s}$.

![[tc-02-hydrostatic-deviatoric-split.webp|480]]
*Additive split of a general stress state into hydrostatic volume change and deviatoric shape distortion, alongside the $\pi$-plane cross-section of the von Mises and Tresca yield surfaces. Drawn from standard continuum plasticity theory (Mase, Smelser & Rossmann 4e, Ch. 3 & Ch. 10).*

### 2.4 Principal values, invariants, and the Cayley-Hamilton theorem

For a symmetric tensor $\boldsymbol{\sigma}$, the eigenvalue problem $\boldsymbol{\sigma}\hat{\mathbf{n}} = \sigma\hat{\mathbf{n}}$ from [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]] and [[Advanced math- matrices, vectors & complex numbers]] Section 2 asks: *on which planes does the traction vector act purely normal to the plane, with zero shear stress?* Expanding $\det(\boldsymbol{\sigma} - \sigma\mathbf{I}) = 0$ produces the characteristic cubic equation:

$$\sigma^3 - I_1 \sigma^2 + I_2 \sigma - I_3 = 0$$

Because the principal stresses $(\sigma_1, \sigma_2, \sigma_3)$ are physical eigenvalues that cannot change when you rotate your coordinate axes, the coefficients $I_1, I_2, I_3$ are **principal scalar invariants** of $\boldsymbol{\sigma}$:

$$I_1 = \text{tr}(\boldsymbol{\sigma}) = \sigma_{ii} = \sigma_1 + \sigma_2 + \sigma_3$$

$$I_2 = \frac{1}{2}\left[(\text{tr}\,\boldsymbol{\sigma})^2 - \text{tr}(\boldsymbol{\sigma}^2)\right] = \frac{1}{2}(\sigma_{ii}\sigma_{jj} - \sigma_{ij}\sigma_{ji}) = \sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1$$

$$I_3 = \det(\boldsymbol{\sigma}) = \sigma_1 \sigma_2 \sigma_3$$

Applying the same characteristic polynomial to the traceless deviatoric tensor $\mathbf{s}$ ($J_1 = s_{ii} = 0$) yields $s^3 - J_2 s - J_3 = 0$, where the **second and third deviatoric invariants** are:

$$J_2 = \frac{1}{2} s_{ij} s_{ij} = \frac{1}{2}\text{tr}(\mathbf{s}^2) = \frac{1}{3}I_1^2 - I_2 = \frac{1}{6}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]$$

$$J_3 = \det(\mathbf{s}) = \frac{1}{3}\text{tr}(\mathbf{s}^3) = s_1 s_2 s_3$$

> [!note] Sign convention flag for $J_2$
> In continuum mechanics and plasticity, $J_2$ is defined with a **positive sign** as $J_2 = \frac{1}{2}s_{ij}s_{ij} \ge 0$, which equals the **negative** of the standard matrix invariant $I_2(\mathbf{s}) = -\frac{1}{2}s_{ij}s_{ij}$. Because $J_2 \ge 0$, the **von Mises equivalent stress** from [[Stress and Strain Transformation]] Section 7 is simply $\sigma_{\text{vM}} = \sqrt{3J_2}$.

Finally, the **Cayley-Hamilton Theorem** states that every second-order tensor satisfies its own characteristic equation:

$$\boldsymbol{\sigma}^3 - I_1\boldsymbol{\sigma}^2 + I_2\boldsymbol{\sigma} - I_3\mathbf{I} = \mathbf{0}$$

In nonlinear continuum mechanics, Cayley-Hamilton guarantees that any isotropic tensor function $f(\mathbf{T})$ (such as a hyperelastic stress-strain law) reduces to a quadratic polynomial $c_0\mathbf{I} + c_1\mathbf{T} + c_2\mathbf{T}^2$ whose coefficients depend only on $(I_1, I_2, I_3)$.

> [!example] Worked Example 2. Rotating a 3D stress tensor, hydrostatic-deviatoric split, invariants, and von Mises check
> At a point in an alloy steel pressure-vessel nozzle ($S_y = 250\text{ MPa}$), the Cauchy stress tensor in Cartesian coordinates $(x_1, x_2, x_3)$ is:
> $$\boldsymbol{\sigma} = \begin{bmatrix} 75 & 0 & 60 \\ 0 & 15 & 60 \\ 60 & 60 & 45 \end{bmatrix}\ \text{MPa}$$
> **(a)** Compute the invariants $I_1, I_2, I_3$, split $\boldsymbol{\sigma}$ into hydrostatic ($\sigma_m\mathbf{I}$) and deviatoric ($\mathbf{s}$) tensors, and evaluate $J_2$, $J_3$, and the von Mises stress $\sigma_{\text{vM}}$. Does the nozzle yield?
> **(b)** Find the three principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$.
> **(c)** Rotate the coordinate system counterclockwise about the $x_3$-axis by $\theta = \arcsin(0.6) \approx 36.87^\circ$ ($\cos\theta = 0.8$, $\sin\theta = 0.6$). Compute $\boldsymbol{\sigma}' = \mathbf{Q}\boldsymbol{\sigma}\mathbf{Q}^T$ and verify that $I_1' = I_1$.
>
> **Basis:** 3D Cartesian stress state; $S_y = 250\text{ MPa}$; von Mises distortion-energy criterion.
>
> **Step 1: Compute principal invariants $I_1, I_2, I_3$**
> $$I_1 = \sigma_{11} + \sigma_{22} + \sigma_{33} = 75 + 15 + 45 = 135\text{ MPa}$$
> Compute $\text{tr}(\boldsymbol{\sigma}^2) = \sigma_{ij}\sigma_{ij}$ (sum of squares of all 9 entries):
> $$\text{tr}(\boldsymbol{\sigma}^2) = 75^2 + 15^2 + 45^2 + 2(0^2 + 60^2 + 60^2) = 5625 + 225 + 2025 + 14400 = 22275\text{ MPa}^2$$
> $$I_2 = \frac{1}{2}\left(I_1^2 - \text{tr}(\boldsymbol{\sigma}^2)\right) = \frac{1}{2}\left(135^2 - 22275\right) = \frac{1}{2}(18225 - 22275) = -2025\text{ MPa}^2$$
> Determinant $I_3 = \det(\boldsymbol{\sigma})$ expanding along row 1:
> $$I_3 = 75\left[(15)(45) - (60)(60)\right] - 0 + 60\left[(0)(60) - (15)(60)\right] = 75(675 - 3600) + 60(-900)$$
> $$I_3 = 75(-2925) - 54000 = -219375 - 54000 = -273375\text{ MPa}^3$$
>
> **Step 2: Hydrostatic-deviatoric split and von Mises stress**
> $$\sigma_m = \frac{I_1}{3} = \frac{135\text{ MPa}}{3} = 45\text{ MPa}$$
> Subtract $\sigma_m \mathbf{I}$ from $\boldsymbol{\sigma}$:
> $$\mathbf{s} = \boldsymbol{\sigma} - 45\mathbf{I} = \begin{bmatrix} 30 & 0 & 60 \\ 0 & -30 & 60 \\ 60 & 60 & 0 \end{bmatrix}\ \text{MPa}$$
> Check trace: $\text{tr}(\mathbf{s}) = 30 - 30 + 0 = 0$. Now compute $J_2$ and $J_3$:
> $$J_2 = \frac{1}{2}s_{ij}s_{ij} = \frac{1}{2}\left[30^2 + (-30)^2 + 0^2 + 2(0^2 + 60^2 + 60^2)\right] = \frac{1}{2}(900 + 900 + 14400) = 8100\text{ MPa}^2$$
> Cross-check with $I_1, I_2$: $J_2 = \frac{1}{3}(135)^2 - (-2025) = 6075 + 2025 = 8100\text{ MPa}^2$.
> $$J_3 = \det(\mathbf{s}) = 30\left[(-30)(0) - 60^2\right] + 60\left[(0)(60) - (-30)(60)\right] = 30(-3600) + 60(1800) = 0\text{ MPa}^3$$
> $$\sigma_{\text{vM}} = \sqrt{3J_2} = \sqrt{3(8100\text{ MPa}^2)} = 90\sqrt{3}\text{ MPa} \approx 155.88\text{ MPa}$$
> Since $155.88\text{ MPa} < S_y = 250\text{ MPa}$, the nozzle stays elastic with factor of safety $N = 250 / 155.88 = 1.60$.
>
> **Step 3: Principal stresses from the deviatoric cubic**
> Because $J_3 = 0$, the deviatoric characteristic equation $s^3 - J_2 s - J_3 = 0$ factors immediately:
> $$s(s^2 - 8100) = 0 \implies s_1 = +90\text{ MPa},\quad s_2 = 0\text{ MPa},\quad s_3 = -90\text{ MPa}$$
> Add $\sigma_m = 45\text{ MPa}$ to each deviatoric principal stress:
> $$\sigma_1 = 45 + 90 = 135\text{ MPa}, \qquad \sigma_2 = 45 + 0 = 45\text{ MPa}, \qquad \sigma_3 = 45 - 90 = -45\text{ MPa}$$
> Quick check: $\sigma_1 + \sigma_2 + \sigma_3 = 135 = I_1$, and $\sigma_1\sigma_2\sigma_3 = (135)(45)(-45) = -273375 = I_3$.
>
> **Step 4: Coordinate rotation $\boldsymbol{\sigma}' = \mathbf{Q}\boldsymbol{\sigma}\mathbf{Q}^T$**
> With $\cos\theta = 0.8$ and $\sin\theta = 0.6$:
> $$\mathbf{Q} = \begin{bmatrix} 0.8 & 0.6 & 0 \\ -0.6 & 0.8 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$
> First compute $\mathbf{Q}\boldsymbol{\sigma}$:
> $$\mathbf{Q}\boldsymbol{\sigma} = \begin{bmatrix} 0.8(75) & 0.6(15) & 0.8(60)+0.6(60) \\ -0.6(75) & 0.8(15) & -0.6(60)+0.8(60) \\ 60 & 60 & 45 \end{bmatrix} = \begin{bmatrix} 60 & 9 & 84 \\ -45 & 12 & 12 \\ 60 & 60 & 45 \end{bmatrix}\ \text{MPa}$$
> Post-multiply by $\mathbf{Q}^T = \begin{bmatrix} 0.8 & -0.6 & 0 \\ 0.6 & 0.8 & 0 \\ 0 & 0 & 1 \end{bmatrix}$:
> $$\boldsymbol{\sigma}' = \begin{bmatrix} 60(0.8)+9(0.6) & 60(-0.6)+9(0.8) & 84 \\ -45(0.8)+12(0.6) & -45(-0.6)+12(0.8) & 12 \\ 60(0.8)+60(0.6) & 60(-0.6)+60(0.8) & 45 \end{bmatrix} = \begin{bmatrix} 53.4 & -28.8 & 84.0 \\ -28.8 & 36.6 & 12.0 \\ 84.0 & 12.0 & 45.0 \end{bmatrix}\ \text{MPa}$$
> Trace check: $I_1' = 53.4 + 36.6 + 45.0 = 135.0\text{ MPa} = I_1$.
>
> > [!success] Answer
> > **(a)** $I_1 = 135\text{ MPa}$, $I_2 = -2025\text{ MPa}^2$, $I_3 = -273{,}375\text{ MPa}^3$; $\sigma_m = 45\text{ MPa}$; $J_2 = 8100\text{ MPa}^2$, $J_3 = 0$, $\sigma_{\text{vM}} = 155.88\text{ MPa} < 250\text{ MPa}$ (no yielding, $N = 1.60$).
> > **(b)** Principal stresses: $\sigma_1 = 135\text{ MPa}$, $\sigma_2 = 45\text{ MPa}$, $\sigma_3 = -45\text{ MPa}$.
> > **(c)** $\boldsymbol{\sigma}' = \begin{bmatrix} 53.4 & -28.8 & 84.0 \\ -28.8 & 36.6 & 12.0 \\ 84.0 & 12.0 & 45.0 \end{bmatrix}\text{ MPa}$, with $I_1' = 135.0\text{ MPa}$ confirmed.

---

## 3. Cauchy stress tensor and continuum balance laws

> [!tip] Quick fact
> - **Cauchy's stress formula:** On any cut plane with outward unit normal $\hat{\mathbf{n}}$, the traction vector is $t_i = \sigma_{ij} n_j$ ($\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$).
> - **Normal and shear traction:** $\sigma_n = \mathbf{t}\cdot\hat{\mathbf{n}} = \sigma_{ij} n_i n_j$, and $\tau_n = \sqrt{|\mathbf{t}|^2 - \sigma_n^2}$.
> - **Cauchy's First Law (linear momentum):** $\sigma_{ij,j} + \rho b_i = \rho a_i$ ($\nabla\cdot\boldsymbol{\sigma} + \rho\mathbf{b} = \rho\mathbf{a}$). In static equilibrium ($\mathbf{a} = \mathbf{0}$), $\sigma_{ij,j} + \rho b_i = 0$.
> - **Cauchy's Second Law (angular momentum):** In a nonpolar continuum (no distributed body couples), conservation of angular momentum forces the Cauchy stress tensor to be **symmetric**: $\sigma_{ij} = \sigma_{ji}$.

### 3.1 Cauchy's stress principle and the Cauchy tetrahedron

Slice a loaded 3D solid body with an imaginary plane passing through point $P$ with outward unit normal $\hat{\mathbf{n}}$. The material on the $+\hat{\mathbf{n}}$ side pulls on the material on the $-\hat{\mathbf{n}}$ side with a resultant force $\Delta\mathbf{F}$ across area $\Delta A$. The **Cauchy traction vector** (stress vector) at $P$ on that plane is:

$$\mathbf{t}(\mathbf{x}, \hat{\mathbf{n}}) = \lim_{\Delta A \to 0} \frac{\Delta \mathbf{F}}{\Delta A}$$

Why does $\mathbf{t}$ depend **linearly** on $\hat{\mathbf{n}}$? Isolate an infinitesimal tetrahedron at $P$ whose three back faces lie on the negative coordinate planes (with outward normals $-\hat{\mathbf{e}}_1, -\hat{\mathbf{e}}_2, -\hat{\mathbf{e}}_3$) and whose slanted front face has area $dA$ and outward unit normal $\hat{\mathbf{n}} = n_1\hat{\mathbf{e}}_1 + n_2\hat{\mathbf{e}}_2 + n_3\hat{\mathbf{e}}_3$. By geometry, the projected area of the $j$-th back face is $dA_j = n_j\,dA$, while the volume is $dV = \frac{1}{3}h\,dA$ where $h$ is the altitude from $P$ to the slanted face.

Write Newton's second law for the tetrahedron. Surface forces scale as $dA$ ($\propto h^2$), whereas body forces $\rho\mathbf{b}\,dV$ and inertia $\rho\mathbf{a}\,dV$ scale as $dV$ ($\propto h^3$). Dividing by $dA$ and taking the limit $h \to 0$ eliminates both the body force and the inertia term, leaving pure surface-force balance:

$$\mathbf{t}(\hat{\mathbf{n}})\,dA + \mathbf{t}(-\hat{\mathbf{e}}_1)\,dA_1 + \mathbf{t}(-\hat{\mathbf{e}}_2)\,dA_2 + \mathbf{t}(-\hat{\mathbf{e}}_3)\,dA_3 = \mathbf{0}$$

By Newton's third law across a zero-thickness cut, $\mathbf{t}(-\hat{\mathbf{e}}_j) = -\mathbf{t}(\hat{\mathbf{e}}_j)$. Substituting $dA_j = n_j\,dA$ and defining the stress component $\sigma_{ij}$ as the $i$-th component of the traction vector acting on the positive $x_j$-face gives **Cauchy's stress formula** *(Lai, Rubin & Krempl 4e, Sec. 4.3; Malvern, Sec. 3.2)*:

$$t_i = \sigma_{ij} n_j \qquad (\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}})$$

> [!note] Index-order convention flag ($\sigma_{ij}$ vs. $\tau_{ji}$)
> Elasticity texts (Timoshenko, Malvern, Mase) sometimes define $\sigma_{ji}$ so that the **first** index names the face normal and the **second** names the force direction, and write $t_i = \sigma_{ji}n_j$. Continuum mechanics texts (Lai, Holzapfel, Gurtin) write $t_i = \sigma_{ij}n_j$ so matrix-vector multiplication works without transposing. Because angular momentum balance proves $\sigma_{ij} = \sigma_{ji}$ (Section 3.3), both definitions produce the exact same symmetric matrix for Cauchy stress. (The index order only matters for **unsymmetric** tensors such as the First Piola-Kirchhoff stress $\mathbf{P}$ in finite-strain theory.)

Once $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$ is computed, projecting $\mathbf{t}$ onto $\hat{\mathbf{n}}$ splits it into its normal and in-plane shear parts:

$$\sigma_n = \mathbf{t} \cdot \hat{\mathbf{n}} = \sigma_{ij} n_i n_j, \qquad \boldsymbol{\tau}_n = \mathbf{t} - \sigma_n \hat{\mathbf{n}}, \qquad \tau_n = |\boldsymbol{\tau}_n| = \sqrt{|\mathbf{t}|^2 - \sigma_n^2}$$

![[tc-03-cauchy-tetrahedron-traction.webp|480]]
*Infinitesimal Cauchy tetrahedron showing back-face projected areas $dA_j = n_j\,dA$, oblique-face normal $\hat{\mathbf{n}}$, and traction vector $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$ split into normal and shear components. Drawn from Cauchy's stress theorem (Lai, Rubin & Krempl 4e, Sec. 4.3).*

### 3.2 Tensor divergence theorem and Cauchy's equations of motion

In [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] Section 5.4, Gauss's Divergence Theorem converted surface flux of a vector field into a volume integral of its divergence: $\oiint_{\partial \Omega} F_j n_j\,dS = \iiint_\Omega F_{j,j}\,dV$. Applying that exact theorem row by row to each component $i \in \{1, 2, 3\}$ of a second-order tensor field $\sigma_{ij}$ gives the **Tensor Divergence Theorem**:

$$\oiint_{\partial \Omega} \sigma_{ij} n_j\,dS = \iiint_\Omega \sigma_{ij,j}\,dV$$

Now apply linear momentum balance to an arbitrary finite control volume $\Omega$ of a continuum moving with acceleration $\mathbf{a} = \frac{D\mathbf{v}}{Dt}$ under surface traction $\mathbf{t}$ and body force per unit mass $\mathbf{b}$ (such as gravity):

$$\oiint_{\partial \Omega} t_i\,dS + \iiint_\Omega \rho b_i\,dV = \iiint_\Omega \rho a_i\,dV$$

Substitute Cauchy's formula $t_i = \sigma_{ij} n_j$ and convert the surface integral using the Tensor Divergence Theorem:

$$\iiint_\Omega \left(\sigma_{ij,j} + \rho b_i - \rho a_i\right)\,dV = 0$$

Because this integral vanishes for **every** arbitrary subregion $\Omega$ of the body, the continuous integrand must vanish pointwise everywhere, yielding **Cauchy's First Equation of Motion** *(Mase, Smelser & Rossmann 4e, Sec. 5.4)*:

> [!info] Cauchy's Equations of Motion (Linear Momentum Balance)
> At every interior point of a continuous medium (solid or fluid):
>
> $$\sigma_{ij,j} + \rho b_i = \rho a_i \qquad \left(\nabla \cdot \boldsymbol{\sigma} + \rho \mathbf{b} = \rho \frac{D\mathbf{v}}{Dt}\right)$$
>
> Expanded along $x_1$ ($i=1$):
> $$\frac{\partial \sigma_{11}}{\partial x_1} + \frac{\partial \sigma_{12}}{\partial x_2} + \frac{\partial \sigma_{13}}{\partial x_3} + \rho b_1 = \rho a_1$$
>
> Units: $\text{Pa/m} = \text{N/m}^3$ (force per unit volume). For static equilibrium ($a_i = 0$), $\sigma_{ij,j} + \rho b_i = 0$.
>
> *(Lai, Rubin & Krempl 4e, Sec. 4.12; Mase, Smelser & Rossmann 4e, Sec. 5.4)*

### 3.3 Balance of angular momentum and stress symmetry

Take the moment about the origin of all forces acting on $\Omega$ (assuming no distributed body couples or couple stresses):

$$\oiint_{\partial \Omega} \varepsilon_{ijk} x_j t_k\,dS + \iiint_\Omega \varepsilon_{ijk} x_j \rho b_k\,dV = \iiint_\Omega \varepsilon_{ijk} x_j \rho a_k\,dV$$

Replace $t_k = \sigma_{km} n_m$ and apply the Divergence Theorem to the surface term:

$$\oiint_{\partial \Omega} \varepsilon_{ijk} x_j \sigma_{km} n_m\,dS = \iiint_\Omega \varepsilon_{ijk} (x_j \sigma_{km})_{,m}\,dV = \iiint_\Omega \varepsilon_{ijk} \left(\delta_{jm}\sigma_{km} + x_j \sigma_{km,m}\right)\,dV$$

Combine with the remaining volume integrals and group the $x_j$ terms:

$$\iiint_\Omega \varepsilon_{ijk} \sigma_{kj}\,dV + \iiint_\Omega \varepsilon_{ijk} x_j \underbrace{(\sigma_{km,m} + \rho b_k - \rho a_k)}_{=\,0 \text{ by Cauchy's 1st Law}}\,dV = 0$$

The second integral vanishes identically by linear momentum balance, so $\varepsilon_{ijk}\sigma_{kj} = 0$ at every point. Expanding for $i = 1, 2, 3$ gives $\sigma_{32} - \sigma_{23} = 0$, $\sigma_{13} - \sigma_{31} = 0$, and $\sigma_{21} - \sigma_{12} = 0$. Thus **Cauchy's Second Law** proves $\sigma_{ij} = \sigma_{ji}$ ($\boldsymbol{\sigma} = \boldsymbol{\sigma}^T$). Symmetry cuts the independent stress components at any point from 9 down to 6.

> [!example] Worked Example 3. Oblique-plane traction decomposition and 3D equilibrium check
> **(a)** Using the stress tensor from Worked Example 2, $\boldsymbol{\sigma} = \begin{bmatrix} 75 & 0 & 60 \\ 0 & 15 & 60 \\ 60 & 60 & 45 \end{bmatrix}\text{ MPa}$, find the traction vector $\mathbf{t}$, the normal stress $\sigma_n$, the shear stress magnitude $\tau_n$, and the shear traction vector $\boldsymbol{\tau}_n$ on an oblique weld plane with outward unit normal $\hat{\mathbf{n}} = \frac{1}{3}\langle 2, -1, 2 \rangle$.
> **(b)** A proposed static stress field in a solid block (coordinates $x_i$ in $\text{m}$, stresses in $\text{MPa}$) is:
> $$\boldsymbol{\sigma}(x_1, x_2, x_3) = \begin{bmatrix} 10x_1^2 + 4x_2 & 3x_1 x_2 & 2x_3 \\ 3x_1 x_2 & 6x_2^2 - 2x_1 x_3 & -4x_1 x_2 \\ 2x_3 & -4x_1 x_2 & -5x_3^2 \end{bmatrix}\ \text{MPa}$$
> Determine the body force per unit volume $\rho\mathbf{b}$ (in $\text{MN/m}^3$) required for static equilibrium at point $P(1, 2, -1)\text{ m}$.
>
> **Basis:** Static continuum equilibrium ($\mathbf{a} = \mathbf{0}$); $1\text{ MPa/m} = 1\text{ MN/m}^3$.
>
> **Part (a): Oblique-plane traction**
> Check unit norm: $|\hat{\mathbf{n}}| = \frac{1}{3}\sqrt{2^2 + (-1)^2 + 2^2} = \frac{3}{3} = 1$.
> Compute $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$:
> $$t_1 = \frac{1}{3}\left[75(2) + 0(-1) + 60(2)\right] = \frac{150 + 0 + 120}{3} = \frac{270}{3} = 90\text{ MPa}$$
> $$t_2 = \frac{1}{3}\left[0(2) + 15(-1) + 60(2)\right] = \frac{0 - 15 + 120}{3} = \frac{105}{3} = 35\text{ MPa}$$
> $$t_3 = \frac{1}{3}\left[60(2) + 60(-1) + 45(2)\right] = \frac{120 - 60 + 90}{3} = \frac{150}{3} = 50\text{ MPa}$$
> Total traction magnitude:
> $$|\mathbf{t}| = \sqrt{90^2 + 35^2 + 50^2} = \sqrt{8100 + 1225 + 2500} = \sqrt{11825} \approx 108.74\text{ MPa}$$
> Normal stress $\sigma_n = \mathbf{t}\cdot\hat{\mathbf{n}}$:
> $$\sigma_n = \frac{(90)(2) + (35)(-1) + (50)(2)}{3} = \frac{180 - 35 + 100}{3} = \frac{245}{3} \approx 81.67\text{ MPa}$$
> Shear stress magnitude $\tau_n$:
> $$\tau_n = \sqrt{|\mathbf{t}|^2 - \sigma_n^2} = \sqrt{11825 - \left(\frac{245}{3}\right)^2} = \sqrt{11825 - 6669.444} = \sqrt{5155.556} \approx 71.80\text{ MPa}$$
> Shear traction vector $\boldsymbol{\tau}_n = \mathbf{t} - \sigma_n\hat{\mathbf{n}}$:
> $$\boldsymbol{\tau}_n = \langle 90, 35, 50 \rangle - \frac{245}{9}\langle 2, -1, 2 \rangle = \left\langle \frac{320}{9},\; \frac{560}{9},\; -\frac{40}{9} \right\rangle \approx \langle 35.56,\; 62.22,\; -4.44 \rangle\text{ MPa}$$
> Orthogonality sanity check: $\boldsymbol{\tau}_n \cdot \hat{\mathbf{n}} = \frac{1}{27}[320(2) + 560(-1) - 40(2)] = \frac{640 - 560 - 80}{27} = 0$.
>
> **Part (b): Divergence of $\boldsymbol{\sigma}$ and required body force**
> Compute $\sigma_{ij,j}$ row by row:
> $$(\nabla\cdot\boldsymbol{\sigma})_1 = \frac{\partial}{\partial x_1}(10x_1^2 + 4x_2) + \frac{\partial}{\partial x_2}(3x_1 x_2) + \frac{\partial}{\partial x_3}(2x_3) = 20x_1 + 3x_1 + 2 = 23x_1 + 2\ \text{MPa/m}$$
> $$(\nabla\cdot\boldsymbol{\sigma})_2 = \frac{\partial}{\partial x_1}(3x_1 x_2) + \frac{\partial}{\partial x_2}(6x_2^2 - 2x_1 x_3) + \frac{\partial}{\partial x_3}(-4x_1 x_2) = 3x_2 + 12x_2 + 0 = 15x_2\ \text{MPa/m}$$
> $$(\nabla\cdot\boldsymbol{\sigma})_3 = \frac{\partial}{\partial x_1}(2x_3) + \frac{\partial}{\partial x_2}(-4x_1 x_2) + \frac{\partial}{\partial x_3}(-5x_3^2) = 0 - 4x_1 - 10x_3 = -4x_1 - 10x_3\ \text{MPa/m}$$
> Evaluate at $P(1, 2, -1)\text{ m}$:
> $$\nabla\cdot\boldsymbol{\sigma}\big|_P = \langle 23(1) + 2,\; 15(2),\; -4(1) - 10(-1) \rangle = \langle 25,\; 30,\; 6 \rangle\ \text{MN/m}^3$$
> From static equilibrium $\sigma_{ij,j} + \rho b_i = 0$, we need $\rho\mathbf{b} = -\nabla\cdot\boldsymbol{\sigma}$:
> $$\rho\mathbf{b}\big|_P = \langle -25,\; -30,\; -6 \rangle\ \text{MN/m}^3$$
>
> > [!success] Answer
> > **(a)** $\mathbf{t} = \langle 90, 35, 50 \rangle\text{ MPa}$ ($|\mathbf{t}| = 108.74\text{ MPa}$), $\sigma_n = 81.67\text{ MPa}$, $\tau_n = 71.80\text{ MPa}$, $\boldsymbol{\tau}_n = \langle 35.56, 62.22, -4.44 \rangle\text{ MPa}$.
> > **(b)** Required body force density at $P(1, 2, -1)$: $\rho\mathbf{b} = \langle -25, -30, -6 \rangle\text{ MN/m}^3$.

---

## 4. Continuum kinematics, finite and infinitesimal strain, and rate of deformation

> [!tip] Quick fact
> - **Deformation gradient:** $F_{iJ} = \frac{\partial x_i}{\partial X_J}$ maps an undeformed material fiber $d\mathbf{X}$ into its deformed image $d\mathbf{x} = \mathbf{F}\,d\mathbf{X}$. Its determinant $J = \det(\mathbf{F}) = dV / dV_0 > 0$ measures local volume ratio ($J = 1$ for an incompressible / isochoric deformation).
> - **Green-Lagrange finite strain:** $E_{IJ} = \frac{1}{2}(F_{kI}F_{kJ} - \delta_{IJ}) = \frac{1}{2}(u_{I,J} + u_{J,I} + u_{k,I}u_{k,J})$. It vanishes identically for any finite rigid-body rotation.
> - **Small-strain factor-of-2 rule:** For small displacement gradients ($|u_{i,j}| \ll 1$), $\varepsilon_{ij} = \frac{1}{2}(u_{i,j} + u_{j,i})$. Engineering shear strain is **twice** the tensor shear component: $\gamma_{xy} = 2\varepsilon_{12}$.
> - **Velocity gradient split:** $L_{ij} = v_{i,j} = D_{ij} + W_{ij}$, where symmetric $D_{ij} = \frac{1}{2}(v_{i,j} + v_{j,i})$ is the **rate of deformation** (drives viscous stress) and skew $W_{ij} = \frac{1}{2}(v_{i,j} - v_{j,i})$ is the **spin tensor** (local rigid rotation at $\boldsymbol{\omega} = \frac{1}{2}\nabla \times \mathbf{v}$).

### 4.1 Lagrangian vs. Eulerian descriptions and the material derivative

To track a deforming rubber seal or flowing water inside a centrifugal pump, continuum mechanics uses two coordinate frames *(Mase, Smelser & Rossmann 4e, Sec. 4.3-4.6)*:
- **Lagrangian (material) description:** Tracks each physical particle by its initial position $\mathbf{X}$ in the undeformed reference configuration $\Omega_0$. Its current position at time $t$ is $\mathbf{x} = \boldsymbol{\chi}(\mathbf{X}, t)$, and its displacement is $\mathbf{u}(\mathbf{X}, t) = \mathbf{x} - \mathbf{X}$. Solid mechanics and finite-element stress analysis rely on this view.
- **Eulerian (spatial) description:** Fixes a spatial point $\mathbf{x}$ in space and measures the velocity $\mathbf{v}(\mathbf{x}, t)$, pressure $p(\mathbf{x}, t)$, or density $\rho(\mathbf{x}, t)$ of whichever fluid parcel currently passes through $\mathbf{x}$. Fluid mechanics relies on this view.

Because a fluid particle moves from $\mathbf{x}$ to $\mathbf{x} + \mathbf{v}\,dt$ during time $dt$, the total rate of change experienced by a moving material parcel (the **material time derivative**) combines the local unsteady rate with convective transport by the chain rule:

$$\frac{D\phi}{Dt} = \frac{\partial \phi}{\partial t} + v_j \frac{\partial \phi}{\partial x_j} = \frac{\partial \phi}{\partial t} + (\mathbf{v} \cdot \nabla)\phi, \qquad a_i = \frac{Dv_i}{Dt} = \frac{\partial v_i}{\partial t} + v_j v_{i,j}$$

### 4.2 Deformation gradient ($\mathbf{F}$), Green-Lagrange strain ($\mathbf{E}$), and polar decomposition

An infinitesimal line segment $d\mathbf{X}$ in the reference body transforms into $d\mathbf{x}$ in the deformed body via the **deformation gradient tensor** $\mathbf{F}$:

> [!info] Deformation gradient ($\mathbf{F}$) and Jacobian ($J$)
> The **deformation gradient** is the two-point second-order tensor of partial derivatives of current position with respect to reference position:
>
> $$F_{iJ} = \frac{\partial x_i}{\partial X_J} = \delta_{iJ} + \frac{\partial u_i}{\partial X_J} \qquad \left(\mathbf{F} = \mathbf{I} + \nabla_{\mathbf{X}}\mathbf{u}\right)$$
>
> **Volume ratio (Jacobian):** $J = \det(\mathbf{F}) = \frac{dV}{dV_0} > 0$. Because matter cannot pass through itself or shrink to zero volume, $J > 0$ everywhere; an incompressible (isochoric) deformation satisfies $J = 1$.
>
> *(Holzapfel, Sec. 2.2; Lai, Rubin & Krempl 4e, Sec. 3.3)*

Why cannot $\mathbf{F} - \mathbf{I}$ serve directly as a strain tensor? Rotate a rigid steel rod by $90^\circ$ with zero stretching. Then $\mathbf{F} = \mathbf{R} \ne \mathbf{I}$, so $\mathbf{F} - \mathbf{I} \ne \mathbf{0}$ even though the rod experienced zero strain. A valid strain measure must compare squared lengths $|d\mathbf{x}|^2 - |d\mathbf{X}|^2$, which automatically eliminates rigid rotations because $\mathbf{R}^T\mathbf{R} = \mathbf{I}$:

$$|d\mathbf{x}|^2 - |d\mathbf{X}|^2 = d\mathbf{x}\cdot d\mathbf{x} - d\mathbf{X}\cdot d\mathbf{X} = d\mathbf{X}^T (\mathbf{F}^T\mathbf{F} - \mathbf{I}) d\mathbf{X} = 2\,d\mathbf{X}^T \mathbf{E}\,d\mathbf{X}$$

Defining the **right Cauchy-Green deformation tensor** $\mathbf{C} = \mathbf{F}^T\mathbf{F}$ ($C_{IJ} = F_{kI}F_{kJ}$) yields the **Green-Lagrange finite strain tensor**:

$$\mathbf{E} = \frac{1}{2}(\mathbf{C} - \mathbf{I}) = \frac{1}{2}(\mathbf{F}^T\mathbf{F} - \mathbf{I}), \qquad E_{IJ} = \frac{1}{2}\left(\frac{\partial u_I}{\partial X_J} + \frac{\partial u_J}{\partial X_I} + \frac{\partial u_k}{\partial X_I}\frac{\partial u_k}{\partial X_J}\right)$$

For any material fiber initially pointing along unit vector $\hat{\mathbf{N}}$, its **stretch ratio** $\lambda = |d\mathbf{x}|/|d\mathbf{X}|$ is $\lambda = \sqrt{\hat{\mathbf{N}}\cdot\mathbf{C}\hat{\mathbf{N}}}$. Furthermore, the **Polar Decomposition Theorem** factors any invertible $\mathbf{F}$ ($\det\mathbf{F} > 0$) uniquely into a pure symmetric stretch followed by a rigid rotation (or rotation followed by stretch):

$$\mathbf{F} = \mathbf{R}\mathbf{U} = \mathbf{V}\mathbf{R}, \qquad \mathbf{U} = \sqrt{\mathbf{F}^T\mathbf{F}} = \sqrt{\mathbf{C}}, \qquad \mathbf{V} = \sqrt{\mathbf{F}\mathbf{F}^T}$$

where $\mathbf{R}$ is proper orthogonal ($\mathbf{R}^T\mathbf{R} = \mathbf{I}$, $\det\mathbf{R} = +1$) and $\mathbf{U}, \mathbf{V}$ are symmetric positive-definite stretch tensors *(Holzapfel, Sec. 2.6)*.

### 4.3 Infinitesimal strain ($\varepsilon_{ij}$) and Saint-Venant compatibility

For structural metals operating in the elastic regime, displacement gradients are tiny ($|u_{i,j}| \sim 10^{-3} \ll 1$). Dropping the quadratic term $u_{k,I}u_{k,J}$ in $E_{IJ}$ and merging reference and current coordinates ($\mathbf{X} \approx \mathbf{x}$) splits the displacement gradient $u_{i,j}$ into the **infinitesimal strain tensor** $\varepsilon_{ij}$ and the **infinitesimal rotation tensor** $\omega_{ij}$:

$$\varepsilon_{ij} = \frac{1}{2}(u_{i,j} + u_{j,i}), \qquad \omega_{ij} = \frac{1}{2}(u_{i,j} - u_{j,i})$$

Diagonal components $\varepsilon_{11}, \varepsilon_{22}, \varepsilon_{33}$ are normal strains (fractional elongation along each axis), and their trace is the **volumetric strain (dilatation)** $e = \varepsilon_{kk} = \nabla\cdot\mathbf{u} \approx \Delta V / V_0$. Off-diagonal components are **half** the engineering shear angles from [[Stress, Strain and Mechanical Properties]] Section 9:

$$\varepsilon_{12} = \frac{1}{2}\left(\frac{\partial u_1}{\partial x_2} + \frac{\partial u_2}{\partial x_1}\right) = \frac{1}{2}\gamma_{12}, \qquad \varepsilon_{23} = \frac{1}{2}\gamma_{23}, \qquad \varepsilon_{13} = \frac{1}{2}\gamma_{13}$$

**Why compatibility equations exist.** There are 6 independent strain components $\varepsilon_{ij}(x_1, x_2, x_3)$ but only 3 displacement functions $u_1, u_2, u_3$. If you pick 6 arbitrary smooth functions for $\varepsilon_{ij}$, you generally cannot integrate them into a single-valued continuous displacement field: neighboring deformed cubes would either tear apart leaving gaps or overlap into the same space. For a simply connected body, a continuous single-valued displacement field exists if and only if the strain tensor satisfies the **Saint-Venant compatibility equations** *(Lai, Rubin & Krempl 4e, Sec. 3.16; Mase, Smelser & Rossmann 4e, Sec. 4.9)*:

$$\varepsilon_{ij,kl} + \varepsilon_{kl,ij} - \varepsilon_{ik,jl} - \varepsilon_{jl,ik} = 0 \qquad \text{(or } \nabla \times (\nabla \times \boldsymbol{\varepsilon})^T = \mathbf{0}\text{)}$$

Although this fourth-order expression has 81 components, symmetry reduces it to 6 independent PDEs. In 2D plane strain ($\varepsilon_{13} = \varepsilon_{23} = \varepsilon_{33} = 0$, independent of $x_3$), all 6 reduce to one equation:

$$\frac{\partial^2 \varepsilon_{11}}{\partial x_2^2} + \frac{\partial^2 \varepsilon_{22}}{\partial x_1^2} = 2\frac{\partial^2 \varepsilon_{12}}{\partial x_1\,\partial x_2} = \frac{\partial^2 \gamma_{12}}{\partial x_1\,\partial x_2}$$

### 4.4 Fluid kinematics: velocity gradient, rate of deformation ($\mathbf{D}$), and spin ($\mathbf{W}$)

In fluid mechanics, absolute displacement from $t = 0$ is rarely useful; viscous stresses depend on how fast neighboring fluid layers slide and stretch relative to each other. Taking the spatial gradient of the Eulerian velocity field $\mathbf{v}(\mathbf{x}, t)$ gives the **velocity gradient tensor** $\mathbf{L}$ ($L_{ij} = v_{i,j}$), which splits into symmetric and skew-symmetric parts:

$$L_{ij} = \frac{\partial v_i}{\partial x_j} = D_{ij} + W_{ij}$$

$$D_{ij} = \frac{1}{2}\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i}\right), \qquad W_{ij} = \frac{1}{2}\left(\frac{\partial v_i}{\partial x_j} - \frac{\partial v_j}{\partial x_i}\right)$$

- **Rate-of-deformation (stretching) tensor $\mathbf{D}$:** Measures instantaneous stretching rate along coordinate axes ($D_{11}, D_{22}, D_{33}$) and half the rate of shear-angle closure ($D_{12}$). Its trace is the volumetric expansion rate $D_{kk} = v_{k,k} = \nabla \cdot \mathbf{v}$, so **incompressible flow** means $\text{tr}(\mathbf{D}) = 0$.
- **Spin (vorticity) tensor $\mathbf{W}$:** Measures local rigid-body angular velocity $\boldsymbol{\omega}$ of a fluid element. Its axial vector is exactly half the **vorticity** $\boldsymbol{\zeta} = \nabla \times \mathbf{v}$ from [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] Section 2.4:

$$\omega_i = -\frac{1}{2}\varepsilon_{ijk} W_{jk} = \frac{1}{2}(\nabla \times \mathbf{v})_i = \frac{1}{2}\zeta_i$$

Thus an **irrotational flow** ($\nabla \times \mathbf{v} = \mathbf{0}$) is identically a flow with zero spin tensor ($\mathbf{W} = \mathbf{0}$).

![[tc-04-deformation-gradient-shear.webp|480]]
*Simple shear deformation mapping a unit reference square to a parallelogram of equal area ($J = 1$), paired with the quadratic growth of finite normal strain $E_{22} = \frac{1}{2}k^2$ compared to linearized small strain $\varepsilon_{22} = 0$. Computed in Python from exact Green-Lagrange formulas (Holzapfel, Sec. 2.4).*

> [!example] Worked Example 4. Finite vs. infinitesimal strain in simple shear
> An elastomeric isolation pad undergoes a **simple shear** deformation defined by:
> $$x_1 = X_1 + k X_2, \qquad x_2 = X_2, \qquad x_3 = X_3$$
> **(a)** Derive the deformation gradient $\mathbf{F}$, the Jacobian $J$, the right Cauchy-Green tensor $\mathbf{C}$, the Green-Lagrange finite strain tensor $\mathbf{E}$, the infinitesimal strain tensor $\boldsymbol{\varepsilon}$, and the infinitesimal rotation tensor $\boldsymbol{\omega}$ as functions of $k$.
> **(b)** Evaluate $\mathbf{E}$, $\boldsymbol{\varepsilon}$, and the exact stretch ratio $\lambda_2$ of a vertical fiber along $\hat{\mathbf{e}}_2$ at moderate shear $k = 0.20$ and at small shear $k = 0.01$. Explain why $\varepsilon_{22} = 0$ fails at $k = 0.20$.
>
> **Basis:** Homogeneous 3D Lagrangian deformation; dimensionless strain components.
>
> **Step 1: Deformation gradient $\mathbf{F}$ and Jacobian $J$**
> Differentiate $x_i$ with respect to $X_J$:
> $$\mathbf{F} = \begin{bmatrix} 1 & k & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad J = \det(\mathbf{F}) = (1)(1)(1) - 0 = 1$$
> Because $J = 1$ for every $k$, simple shear is strictly volume-preserving (isochoric).
>
> **Step 2: Right Cauchy-Green tensor $\mathbf{C}$ and Green-Lagrange strain $\mathbf{E}$**
> $$\mathbf{C} = \mathbf{F}^T\mathbf{F} = \begin{bmatrix} 1 & 0 & 0 \\ k & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & k & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & k & 0 \\ k & 1 + k^2 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$
> $$\mathbf{E} = \frac{1}{2}(\mathbf{C} - \mathbf{I}) = \begin{bmatrix} 0 & \tfrac{1}{2}k & 0 \\ \tfrac{1}{2}k & \tfrac{1}{2}k^2 & 0 \\ 0 & 0 & 0 \end{bmatrix}$$
>
> **Step 3: Infinitesimal strain $\boldsymbol{\varepsilon}$ and rotation $\boldsymbol{\omega}$**
> From displacement $\mathbf{u} = \mathbf{x} - \mathbf{X} = \langle k X_2, 0, 0 \rangle$, the displacement gradient is $\nabla\mathbf{u} = \mathbf{F} - \mathbf{I}$:
> $$\nabla\mathbf{u} = \begin{bmatrix} 0 & k & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \boldsymbol{\varepsilon} = \frac{1}{2}(\nabla\mathbf{u} + \nabla\mathbf{u}^T) = \begin{bmatrix} 0 & \tfrac{1}{2}k & 0 \\ \tfrac{1}{2}k & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \boldsymbol{\omega} = \frac{1}{2}(\nabla\mathbf{u} - \nabla\mathbf{u}^T) = \begin{bmatrix} 0 & \tfrac{1}{2}k & 0 \\ -\tfrac{1}{2}k & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$$
>
> **Step 4: Numerical evaluation at $k = 0.20$ vs. $k = 0.01$**
> For a vertical fiber $\hat{\mathbf{N}} = \langle 0, 1, 0 \rangle$, exact stretch is $\lambda_2 = \sqrt{C_{22}} = \sqrt{1 + k^2}$:
> - At $k = 0.20$: $E_{12} = \varepsilon_{12} = 0.100$, $E_{22} = \frac{1}{2}(0.20)^2 = 0.020$, whereas $\varepsilon_{22} = 0$. The vertical fiber actually elongates to $\lambda_2 = \sqrt{1.04} = 1.019804$ (a $1.98\%$ tensile stretch), which small-strain theory misses completely because $E_{22}$ is $20\%$ as large as the shear component $E_{12}$.
> - At $k = 0.01$: $E_{12} = \varepsilon_{12} = 0.005$, $E_{22} = \frac{1}{2}(0.01)^2 = 5.0\times 10^{-5}$, and $\lambda_2 = \sqrt{1.0001} = 1.000050$ ($0.005\%$ stretch, only $1\%$ of $E_{12}$), confirming that small-strain linearization is accurate for typical elastic metal strains.
>
> > [!success] Answer
> > **(a)** $J = 1$; $\mathbf{E} = \begin{bmatrix} 0 & k/2 & 0 \\ k/2 & k^2/2 & 0 \\ 0 & 0 & 0 \end{bmatrix}$; $\boldsymbol{\varepsilon} = \begin{bmatrix} 0 & k/2 & 0 \\ k/2 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$; $\boldsymbol{\omega} = \begin{bmatrix} 0 & k/2 & 0 \\ -k/2 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$.
> > **(b)** At $k = 0.20$: $E_{12} = 0.100$, $E_{22} = 0.020$, $\lambda_2 = 1.019804$ (linearized $\varepsilon_{22} = 0$ omits the real $1.98\%$ fiber stretch). At $k = 0.01$: $E_{12} = 0.005$, $E_{22} = 5.0\times 10^{-5}$, $\lambda_2 = 1.000050$.

---

## 5. Fourth-order constitutive tensors: linear elasticity and Newtonian fluids

> [!tip] Quick fact
> - **Generalized Hooke's Law:** $\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$. Symmetry reduces $C_{ijkl}$ from **81** components to **21** (general anisotropic), **9** (orthotropic), **5** (transversely isotropic), and **2** (isotropic).
> - **Isotropic Lamé law:** $\sigma_{ij} = \lambda \varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij}$, where $\mu = G = \frac{E}{2(1+\nu)}$ and $\lambda = \frac{E\nu}{(1+\nu)(1-2\nu)}$. Notice $\lambda \to \infty$ as $\nu \to 0.5$ (incompressible rubber).
> - **Voigt engineering shear vector:** When collapsing $\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$ into the $6\times 6$ FEA matrix $[\boldsymbol{\sigma}] = [\mathbf{C}][\boldsymbol{\varepsilon}]$, the strain column uses **engineering shear strains** $[\varepsilon_{11}, \varepsilon_{22}, \varepsilon_{33}, \gamma_{23}, \gamma_{13}, \gamma_{12}]^T$ so that $W = \frac{1}{2}[\boldsymbol{\sigma}]^T[\boldsymbol{\varepsilon}] = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ holds without extra factors of 2.
> - **Newtonian viscous fluid:** $\sigma_{ij} = -p\delta_{ij} + \lambda_v D_{kk}\delta_{ij} + 2\mu D_{ij}$. For incompressible flow ($D_{kk} = 0$) with constant viscosity $\mu$, substituting into Cauchy's equation yields the **Navier-Stokes equation** $\rho\frac{D\mathbf{v}}{Dt} = -\nabla p + \mu\nabla^2\mathbf{v} + \rho\mathbf{b}$.

### 5.1 The fourth-order elasticity tensor ($C_{ijkl}$) and symmetry reduction

Cauchy's balance laws ($\sigma_{ij,j} + \rho b_i = \rho a_i$) hold identically for steel, concrete, rubber, and water. They contain 6 unknown stresses and 3 unknown displacements (9 unknowns) in only 3 scalar equations. To close the system, we need a **constitutive law** describing how a specific material resists deformation.

For a linear elastic solid, every component of the rank-2 stress tensor $\sigma_{ij}$ is a linear combination of all 9 components of the rank-2 strain tensor $\varepsilon_{kl}$, which defines the **fourth-order elasticity (stiffness) tensor** $C_{ijkl}$ *(Lai, Rubin & Krempl 4e, Sec. 5.2; Mase, Smelser & Rossmann 4e, Sec. 6.2)*:

$$\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$$

In 3D, $C_{ijkl}$ initially has $3^4 = 81$ components. Physical symmetries reduce those 81 numbers:
1. **Minor symmetries ($81 \to 36$):** Because stress is symmetric ($\sigma_{ij} = \sigma_{ji}$), $C_{ijkl} = C_{jikl}$. Because strain is symmetric ($\varepsilon_{kl} = \varepsilon_{lk}$), we require $C_{ijkl} = C_{ijlk}$. Each symmetric index pair $(i, j)$ or $(k, l)$ has only 6 distinct combinations, so $6 \times 6 = 36$ constants remain.
2. **Major (hyperelastic) symmetry ($36 \to 21$):** For an elastic solid storing reversible strain-energy density $W(\boldsymbol{\varepsilon})$ with $\sigma_{ij} = \frac{\partial W}{\partial \varepsilon_{ij}}$, differentiating twice gives $C_{ijkl} = \frac{\partial^2 W}{\partial \varepsilon_{ij}\partial \varepsilon_{kl}} = \frac{\partial^2 W}{\partial \varepsilon_{kl}\partial \varepsilon_{ij}} = C_{klij}$. A symmetric $6\times 6$ matrix has $\frac{6(6+1)}{2} = 21$ independent entries (a general **triclinic / anisotropic** crystal).
3. **Material symmetry planes ($21 \to 9 \to 5 \to 2$):** Three mutually orthogonal planes of symmetry (rolled sheet metal, wood, fiber-reinforced composites) leave **9** constants (**orthotropic**). Rotational symmetry about one fiber axis leaves **5** constants (**transversely isotropic**). Full invariance under every 3D rotation leaves only **2** independent constants (**isotropic**).

![[tc-05-elastic-symmetry-hierarchy.webp|480]]
*Reduction of independent linear elastic constants from 81 to 2 via thermodynamic and geometric symmetries, paired with $6\times 6$ Voigt stiffness matrix sparsity patterns. Drawn from continuum elasticity symmetry classification (Mase, Smelser & Rossmann 4e, Sec. 6.2).*

### 5.2 Isotropic Hooke's Law, Lamé parameters, and Voigt notation

The most general **isotropic fourth-order tensor** (invariant under every proper orthogonal rotation $\mathbf{Q}$) is a linear combination of the three products of Kronecker deltas. Enforcing minor symmetry ($C_{ijkl} = C_{ijlk}$) leaves only two independent scalars, the **Lamé constants** $\lambda$ and $\mu$:

$$C_{ijkl} = \lambda \delta_{ij}\delta_{kl} + \mu(\delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk})$$

Contracting $C_{ijkl}\varepsilon_{kl}$ yields **Lamé's form of isotropic Hooke's Law**:

> [!info] Isotropic linear elasticity (Lamé form)
> For a linear elastic isotropic solid:
>
> $$\sigma_{ij} = \lambda \varepsilon_{kk}\delta_{ij} + 2\mu \varepsilon_{ij} \qquad \left(\boldsymbol{\sigma} = \lambda(\text{tr}\,\boldsymbol{\varepsilon})\mathbf{I} + 2\mu\boldsymbol{\varepsilon}\right)$$
>
> Inverse relation (strain from stress, matching [[Stress, Strain and Mechanical Properties]] Section 10):
> $$\varepsilon_{ij} = \frac{1+\nu}{E}\sigma_{ij} - \frac{\nu}{E}\sigma_{kk}\delta_{ij}$$
>
> Units: $\lambda, \mu, E, G, K$ in $\text{Pa}$ ($\text{MPa}$ or $\text{GPa}$); $\nu$ dimensionless.
>
> *(Lai, Rubin & Krempl 4e, Sec. 5.4; Mase, Smelser & Rossmann 4e, Sec. 6.3)*

Any two of the five engineering elastic constants ($E, \nu, G = \mu, K, \lambda$) determine the other three uniquely:

| Constant | In terms of $(E, \nu)$ | In terms of $(\lambda, \mu)$ | Physical meaning |
|---|---|---|---|
| **Shear modulus** $G = \mu$ | $\dfrac{E}{2(1+\nu)}$ | $\mu$ | Resistance to pure shear distortion |
| **Lamé first parameter** $\lambda$ | $\dfrac{E\nu}{(1+\nu)(1-2\nu)}$ | $\lambda$ | Volumetric-axial coupling (diverges as $\nu \to 0.5$) |
| **Bulk modulus** $K$ | $\dfrac{E}{3(1-2\nu)}$ | $\lambda + \dfrac{2}{3}\mu$ | Resistance to uniform hydrostatic pressure |
| **Young's modulus** $E$ | $E$ | $\dfrac{\mu(3\lambda + 2\mu)}{\lambda + \mu}$ | Uniaxial tension stiffness |
| **Poisson's ratio** $\nu$ | $\nu$ | $\dfrac{\lambda}{2(\lambda + \mu)}$ | Lateral contraction ratio ($-1 < \nu < 0.5$) |

**Voigt matrix form for finite element analysis.** Mapping index pairs $(11, 22, 33, 23, 13, 12) \to (1, 2, 3, 4, 5, 6)$ writes $\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$ as a $6\times 6$ matrix equation $[\boldsymbol{\sigma}] = [\mathbf{C}][\boldsymbol{\varepsilon}]$ with $[\boldsymbol{\sigma}] = [\sigma_{11}, \sigma_{22}, \sigma_{33}, \sigma_{23}, \sigma_{13}, \sigma_{12}]^T$ and $[\boldsymbol{\varepsilon}] = [\varepsilon_{11}, \varepsilon_{22}, \varepsilon_{33}, \gamma_{23}, \gamma_{13}, \gamma_{12}]^T$:

$$\begin{bmatrix} \sigma_{11} \\ \sigma_{22} \\ \sigma_{33} \\ \sigma_{23} \\ \sigma_{13} \\ \sigma_{12} \end{bmatrix} = \begin{bmatrix} \lambda+2\mu & \lambda & \lambda & 0 & 0 & 0 \\ \lambda & \lambda+2\mu & \lambda & 0 & 0 & 0 \\ \lambda & \lambda & \lambda+2\mu & 0 & 0 & 0 \\ 0 & 0 & 0 & \mu & 0 & 0 \\ 0 & 0 & 0 & 0 & \mu & 0 \\ 0 & 0 & 0 & 0 & 0 & \mu \end{bmatrix} \begin{bmatrix} \varepsilon_{11} \\ \varepsilon_{22} \\ \varepsilon_{33} \\ \gamma_{23} \\ \gamma_{13} \\ \gamma_{12} \end{bmatrix}$$

Notice the lower-right diagonal entries are $\mu$ (not $2\mu$) because $\sigma_{12} = 2\mu\varepsilon_{12} = \mu(2\varepsilon_{12}) = \mu\gamma_{12}$.

### 5.3 Newtonian viscous fluids and the Navier-Stokes equations

A fluid at rest ($D_{ij} = 0$) supports no shear stress and exerts an isotropic thermodynamic pressure: $\sigma_{ij} = -p\delta_{ij}$ (negative because pressure is compressive). When the fluid flows, the extra **viscous stress tensor** $\tau_{ij}$ in an isotropic **Newtonian fluid** depends linearly on the symmetric rate-of-deformation tensor $D_{kl}$ through the exact same isotropic fourth-order tensor form as linear elasticity *(Lai, Rubin & Krempl 4e, Sec. 6.4; Mase, Smelser & Rossmann 4e, Sec. 7.2)*:

$$\sigma_{ij} = -p\delta_{ij} + \tau_{ij} = -p\delta_{ij} + \lambda_v D_{kk}\delta_{ij} + 2\mu D_{ij}$$

Here $\mu$ is the dynamic viscosity ($\text{Pa}\cdot\text{s}$) and $\lambda_v$ is the second coefficient of viscosity. Under **Stokes' hypothesis** (zero bulk viscosity, $\kappa = \lambda_v + \frac{2}{3}\mu = 0$), $\lambda_v = -\frac{2}{3}\mu$, so the mean mechanical stress equals $-p$.

Now substitute $\sigma_{ij}$ into Cauchy's First Equation of Motion $\sigma_{ij,j} + \rho b_i = \rho \frac{Dv_i}{Dt}$ for an **incompressible** ($D_{kk} = v_{k,k} = 0$) constant-viscosity Newtonian fluid:

$$\sigma_{ij,j} = (-p\delta_{ij} + 2\mu D_{ij})_{,j} = -p_{,i} + \mu\left(v_{i,jj} + v_{j,ij}\right) = -p_{,i} + \mu v_{i,jj} + \mu\underbrace{(v_{j,j})_{,i}}_{=\,0}$$

Substituting this divergence into Cauchy's equation yields the **incompressible Navier-Stokes equations** directly from first principles:

$$\rho\left(\frac{\partial v_i}{\partial t} + v_j v_{i,j}\right) = -p_{,i} + \mu v_{i,jj} + \rho b_i \qquad \left(\rho\frac{D\mathbf{v}}{Dt} = -\nabla p + \mu\nabla^2\mathbf{v} + \rho\mathbf{b}\right)$$

> [!example] Worked Example 5. Isotropic Lamé stress calculation, strain energy density, and Newtonian viscous shear
> **(a)** A structural steel machine housing ($E = 200\text{ GPa}$, $\nu = 0.30$) experiences the following small-strain tensor at a sensor location (in microstrain, $10^{-6}$):
> $$\boldsymbol{\varepsilon} = \begin{bmatrix} 600 & 200 & 0 \\ 200 & -200 & 0 \\ 0 & 0 & 100 \end{bmatrix} \times 10^{-6}$$
> Compute the Lamé constants ($\lambda, \mu$), the bulk modulus $K$, the full Cauchy stress tensor $\boldsymbol{\sigma}$ (in $\text{MPa}$), and the elastic strain-energy density $W = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ (in $\text{kJ/m}^3$).
> **(b)** Lubricating oil ($\mu = 0.08\text{ Pa}\cdot\text{s}$) flows in a steady 1D channel with velocity field $v_1(x_2) = 4x_2^2\text{ m/s}$, $v_2 = v_3 = 0$, at pressure $p = 150\text{ kPa}$. Compute $\mathbf{L}$, $\mathbf{D}$, $\mathbf{W}$, and the total fluid stress tensor $\boldsymbol{\sigma}$ at $x_2 = 0.05\text{ m}$.
>
> **Basis:** Linear isotropic elasticity in Part (a); incompressible Newtonian fluid in Part (b).
>
> **Part (a): Elastic constants and Lamé stress tensor**
> Convert $E = 200\text{ GPa} = 200{,}000\text{ MPa}$:
> $$\mu = G = \frac{E}{2(1+\nu)} = \frac{200{,}000\text{ MPa}}{2(1.30)} = 76{,}923.08\text{ MPa} = 76.923\text{ GPa}$$
> $$\lambda = \frac{E\nu}{(1+\nu)(1-2\nu)} = \frac{(200{,}000\text{ MPa})(0.30)}{(1.30)(0.40)} = \frac{60{,}000}{0.52} = 115{,}384.62\text{ MPa} = 115.385\text{ GPa}$$
> $$K = \frac{E}{3(1-2\nu)} = \frac{200{,}000\text{ MPa}}{3(0.40)} = 166{,}666.67\text{ MPa} = 166.667\text{ GPa}$$
> Volumetric strain (trace of $\boldsymbol{\varepsilon}$):
> $$\varepsilon_{kk} = (600 - 200 + 100) \times 10^{-6} = 500 \times 10^{-6}$$
> Volumetric stress term $\lambda\varepsilon_{kk}$:
> $$\lambda \varepsilon_{kk} = (115{,}384.615\text{ MPa})(500 \times 10^{-6}) = 57.6923\text{ MPa}$$
> Compute $\sigma_{ij} = \lambda\varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij}$ (with $2\mu = 153{,}846.154\text{ MPa}$):
> $$\sigma_{11} = 57.6923 + (153{,}846.154)(600 \times 10^{-6}) = 57.6923 + 92.3077 = 150.00\text{ MPa}$$
> $$\sigma_{22} = 57.6923 + (153{,}846.154)(-200 \times 10^{-6}) = 57.6923 - 30.7692 = 26.92\text{ MPa}$$
> $$\sigma_{33} = 57.6923 + (153{,}846.154)(100 \times 10^{-6}) = 57.6923 + 15.3846 = 73.08\text{ MPa}$$
> $$\sigma_{12} = \sigma_{21} = (153{,}846.154)(200 \times 10^{-6}) = 30.77\text{ MPa}, \qquad \sigma_{13} = \sigma_{23} = 0$$
> Strain-energy density $W = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ (remembering **both** $\sigma_{12}\varepsilon_{12}$ and $\sigma_{21}\varepsilon_{21}$!):
> $$W = \frac{1}{2}\left[(150.00)(600) + (26.9231)(-200) + (73.0769)(100) + 2(30.7692)(200)\right] \times 10^{-6}\ \text{MJ/m}^3$$
> $$W = \frac{1}{2}\left[90{,}000 - 5{,}384.62 + 7{,}307.69 + 12{,}307.69\right] \times 10^{-6}\ \text{MJ/m}^3 = 0.052115\text{ MJ/m}^3 = 52.12\text{ kJ/m}^3$$
>
> **Part (b): Newtonian fluid stress at $x_2 = 0.05\text{ m}$**
> Velocity derivative: $\frac{\partial v_1}{\partial x_2} = 8x_2 = 8(0.05\text{ m}) = 0.400\text{ s}^{-1}$. All other partial derivatives are zero, so $D_{kk} = 0$ (incompressible).
> $$\mathbf{L} = \begin{bmatrix} 0 & 0.400 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\ \text{s}^{-1}, \quad \mathbf{D} = \begin{bmatrix} 0 & 0.200 & 0 \\ 0.200 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\ \text{s}^{-1}, \quad \mathbf{W} = \begin{bmatrix} 0 & 0.200 & 0 \\ -0.200 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\ \text{s}^{-1}$$
> Viscous shear stress $\tau_{12} = 2\mu D_{12} = 2(0.08\text{ Pa}\cdot\text{s})(0.200\text{ s}^{-1}) = 0.0320\text{ Pa}$ (matching Newton's law of viscosity $\mu \frac{\partial v_1}{\partial x_2} = 0.08 \times 0.400 = 0.0320\text{ Pa}$).
> Total stress tensor $\boldsymbol{\sigma} = -p\mathbf{I} + 2\mu\mathbf{D}$ (in $\text{Pa}$):
> $$\boldsymbol{\sigma} = \begin{bmatrix} -150{,}000 & 0.0320 & 0 \\ 0.0320 & -150{,}000 & 0 \\ 0 & 0 & -150{,}000 \end{bmatrix}\ \text{Pa}$$
>
> > [!success] Answer
> > **(a)** $\mu = 76.92\text{ GPa}$, $\lambda = 115.38\text{ GPa}$, $K = 166.67\text{ GPa}$; $\boldsymbol{\sigma} = \begin{bmatrix} 150.00 & 30.77 & 0 \\ 30.77 & 26.92 & 0 \\ 0 & 0 & 73.08 \end{bmatrix}\text{ MPa}$; $W = 52.12\text{ kJ/m}^3$.
> > **(b)** $D_{12} = 0.200\text{ s}^{-1}$, $W_{12} = 0.200\text{ s}^{-1}$, $\tau_{12} = 0.0320\text{ Pa}$, and $\sigma_{11} = \sigma_{22} = \sigma_{33} = -150{,}000\text{ Pa}$.

---

## 6. Curvilinear tensor calculus: metric tensor, covariant derivatives, and Christoffel symbols

> [!tip] Quick fact
> - **Why extra terms appear in cylindrical/spherical PDEs:** In curvilinear coordinates $(q^1, q^2, q^3)$, the basis vectors $\mathbf{g}_i = \frac{\partial \mathbf{r}}{\partial q^i}$ change length and direction from point to point. Differentiating a vector field requires the product rule on **both** its components and its basis vectors.
> - **Metric tensor ($g_{ij}$):** $g_{ij} = \mathbf{g}_i \cdot \mathbf{g}_j$ measures squared arc length $ds^2 = g_{ij}\,dq^i\,dq^j$ and raises/lowers indices ($v_i = g_{ij}v^j$, $v^i = g^{ij}v_j$). In cylindrical $(r, \theta, z)$, $g_{ij} = \text{diag}(1, r^2, 1)$.
> - **Christoffel symbols ($\Gamma^k_{ij}$):** $\Gamma^k_{ij} = \frac{1}{2}g^{km}(\partial_i g_{jm} + \partial_j g_{im} - \partial_m g_{ij})$ record how basis vector $\mathbf{g}_i$ rotates when moving along $q^j$. They are symmetric in $(i, j)$, **not** tensors themselves, and vanish identically in Cartesian coordinates.
> - **Physical components:** Tensor components $(v^i, v_i, \sigma^{ij})$ carry mixed units when coordinates include angles. In orthogonal coordinates with scale factors $h_i = \sqrt{g_{ii}}$, physical components with uniform engineering units are $v_{\langle i \rangle} = h_i v^i = v_i / h_i$ and $\sigma_{\langle ij \rangle} = h_i h_j \sigma^{ij}$ (no sum).

### 6.1 Covariant basis, contravariant basis, and the metric tensor ($g_{ij}$)

In Cartesian coordinates, the basis vectors $(\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3)$ are fixed constants everywhere, so $\partial \hat{\mathbf{e}}_i / \partial x_j = \mathbf{0}$ and there is no distinction between upper and lower indices. In cylindrical $(q^1, q^2, q^3) = (r, \theta, z)$ or spherical $(\rho, \phi, \theta)$ coordinates (using the exact coordinate convention from [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] Section 2.6), the local coordinate tangent vectors vary with position *(Mase, Smelser & Rossmann 4e, App. A; Malvern, App. I)*:

$$\mathbf{g}_i = \frac{\partial \mathbf{r}}{\partial q^i} \qquad (\text{covariant / natural tangent basis})$$

Because $\mathbf{g}_i$ are neither unit-length nor necessarily orthogonal in general curvilinear systems, we pair them with a unique **contravariant (dual) basis** $\mathbf{g}^j$ defined by $\mathbf{g}_i \cdot \mathbf{g}^j = \delta_i^j$ (where $\mathbf{g}^j = \nabla q^j$ is normal to the coordinate surface $q^j = \text{const}$). Any vector $\mathbf{v}$ can be expanded in either basis:

$$\mathbf{v} = v^i \mathbf{g}_i = v_i \mathbf{g}^i$$

Here $v^i = \mathbf{v}\cdot\mathbf{g}^i$ are **contravariant components** (upper index) and $v_i = \mathbf{v}\cdot\mathbf{g}_i$ are **covariant components** (lower index). Einstein summation in curvilinear coordinates always pairs one **upper** index with one **lower** index.

> [!info] Metric tensor ($g_{ij}$) and index raising/lowering
> The **covariant metric tensor** $g_{ij}$ and its matrix inverse, the **contravariant metric tensor** $g^{ij}$ ($g^{ik}g_{kj} = \delta^i_j$), are defined by basis dot products:
>
> $$g_{ij} = \mathbf{g}_i \cdot \mathbf{g}_j, \qquad g^{ij} = \mathbf{g}^i \cdot \mathbf{g}^j, \qquad ds^2 = d\mathbf{r}\cdot d\mathbf{r} = g_{ij}\,dq^i\,dq^j$$
>
> **Raising and lowering indices:** $v_i = g_{ij} v^j$, $v^i = g^{ij} v_j$, and for second-order tensors $\sigma^i{}_j = g_{jk}\sigma^{ik}$.
>
> *(Mase, Smelser & Rossmann 4e, App. A; Holzapfel, Sec. 1.7)*

For **orthogonal** curvilinear coordinates (where $g_{ij} = 0$ for $i \ne j$), the metric is diagonal with $g_{ii} = h_i^2$ (no sum), where $h_i = |\mathbf{g}_i|$ are the exact geometric **scale factors** from [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]] Section 2.6:
- **Cylindrical $(r, \theta, z)$:** $h_r = 1,\; h_\theta = r,\; h_z = 1 \implies g_{ij} = \text{diag}(1, r^2, 1),\; g^{ij} = \text{diag}(1, r^{-2}, 1)$.
- **Spherical $(\rho, \phi, \theta)$** (math convention: $\phi$ polar, $\theta$ azimuth): $h_\rho = 1,\; h_\phi = \rho,\; h_\theta = \rho\sin\phi \implies g_{ij} = \text{diag}(1, \rho^2, \rho^2\sin^2\phi)$.

### 6.2 Christoffel symbols ($\Gamma^k_{ij}$) and covariant differentiation

Differentiate a vector field $\mathbf{v} = v^i \mathbf{g}_i$ with respect to coordinate $q^j$:

$$\frac{\partial \mathbf{v}}{\partial q^j} = \frac{\partial v^i}{\partial q^j}\mathbf{g}_i + v^i \frac{\partial \mathbf{g}_i}{\partial q^j}$$

Because $\partial \mathbf{g}_i / \partial q^j$ is itself a vector in 3D space, it can be expanded in the local basis $\mathbf{g}_k$. The expansion coefficients are the **Christoffel symbols of the second kind** $\Gamma^k_{ij}$:

$$\frac{\partial \mathbf{g}_i}{\partial q^j} = \Gamma^k_{ij} \mathbf{g}_k \implies \Gamma^k_{ij} = \frac{\partial \mathbf{g}_i}{\partial q^j} \cdot \mathbf{g}^k$$

Using symmetry $\frac{\partial \mathbf{g}_i}{\partial q^j} = \frac{\partial^2 \mathbf{r}}{\partial q^j \partial q^i} = \frac{\partial \mathbf{g}_j}{\partial q^i}$ (so $\Gamma^k_{ij} = \Gamma^k_{ji}$) and differentiating $g_{ij} = \mathbf{g}_i\cdot\mathbf{g}_j$ produces the standard formula computing all Christoffel symbols directly from the metric alone:

$$\Gamma^k_{ij} = \frac{1}{2} g^{km}\left(\frac{\partial g_{jm}}{\partial q^i} + \frac{\partial g_{im}}{\partial q^j} - \frac{\partial g_{ij}}{\partial q^m}\right)$$

Substituting $\partial \mathbf{g}_i / \partial q^j = \Gamma^k_{ij}\mathbf{g}_k$ back into $\partial \mathbf{v} / \partial q^j$ and relabeling dummy indices gives the **covariant derivative** (denoted with a semicolon `;` instead of a comma `,`):

> [!info] Covariant derivatives in curvilinear coordinates
> - **Contravariant vector:** $v^i{}_{;j} = \dfrac{\partial v^i}{\partial q^j} + \Gamma^i_{jk} v^k$
> - **Covariant vector:** $v_{i;j} = \dfrac{\partial v_i}{\partial q^j} - \Gamma^k_{ij} v_k$
> - **Contravariant rank-2 tensor:** $\sigma^{ij}{}_{;k} = \dfrac{\partial \sigma^{ij}}{\partial q^k} + \Gamma^i_{km}\sigma^{mj} + \Gamma^j_{km}\sigma^{im}$
> - **Tensor divergence (setting $k = j$):** $(\nabla\cdot\boldsymbol{\sigma})^i = \sigma^{ij}{}_{;j} = \dfrac{\partial \sigma^{ij}}{\partial q^j} + \Gamma^i_{jm}\sigma^{mj} + \Gamma^j_{jm}\sigma^{im}$
>
> *(Mase, Smelser & Rossmann 4e, App. A; Malvern, App. I)*

The payoff is immediate: **every physical balance law in continuum mechanics keeps the exact same tensor form in any coordinate system** simply by replacing Cartesian commas (`,`) with curvilinear semicolons (`;`). Cauchy's equation of motion becomes $\sigma^{ij}{}_{;j} + \rho b^i = \rho a^i$.

### 6.3 Converting to physical components

Because $|\mathbf{g}_\theta| = r$ carries units of meters, the contravariant stress component $\sigma^{\theta\theta}$ has units of $\text{Pa/m}^2$ rather than $\text{Pa}$. To report engineering stresses in $\text{MPa}$ or velocities in $\text{m/s}$, project onto the unit orthogonal basis $\hat{\mathbf{e}}_i = \mathbf{g}_i / h_i$ (no sum on $i$ or $j$):

$$v_{\langle i \rangle} = h_i v^i = \frac{v_i}{h_i}, \qquad \sigma_{\langle ij \rangle} = h_i h_j \sigma^{ij} \qquad (\text{no sum on } i, j)$$

In cylindrical coordinates $(h_r = 1, h_\theta = r, h_z = 1)$, this yields $\sigma_{\langle rr \rangle} = \sigma^{rr}$, $\sigma_{\langle r\theta \rangle} = r\sigma^{r\theta}$, and $\sigma_{\langle \theta\theta \rangle} = r^2\sigma^{\theta\theta}$.

![[tc-06-curvilinear-basis-christoffel.webp|480]]
*Geometric origin of the cylindrical Christoffel symbol $\Gamma^r_{\theta\theta} = -r$ from inward rotation of $\mathbf{g}_\theta$, paired with the radial and hoop stress distributions in an internally pressurized thick-walled cylinder from Worked Example 6. Computed in Python from Lamé's exact solution.*

> [!example] Worked Example 6. Cylindrical Christoffel symbols and radial equilibrium of a thick-walled cylinder
> **(a)** For cylindrical coordinates $(q^1, q^2, q^3) = (r, \theta, z)$ with $\mathbf{r} = r\cos\theta\,\hat{\mathbf{i}} + r\sin\theta\,\hat{\mathbf{j}} + z\,\hat{\mathbf{k}}$, derive the metric tensor $g_{ij}$, all nonzero Christoffel symbols $\Gamma^k_{ij}$, and the physical radial equilibrium equation from $\sigma^{ij}{}_{;j} + \rho b^i = 0$.
> **(b)** Verify that Lamé's thick-walled cylinder stresses $\sigma_{rr}(r) = A - B/r^2$ and $\sigma_{\theta\theta}(r) = A + B/r^2$ satisfy radial equilibrium pointwise for a steel hydraulic cylinder with $r_i = 0.10\text{ m}$, $r_o = 0.15\text{ m}$, internal pressure $p_i = 40\text{ MPa}$, and $p_o = 0$ at $r = 0.100,\; 0.125,\; 0.150\text{ m}$.
>
> **Basis:** Axisymmetric static equilibrium ($\partial/\partial\theta = \partial/\partial z = 0$, $\sigma_{r\theta} = \sigma_{rz} = 0$, $b_r = 0$).
>
> **Step 1: Natural basis and metric tensor**
> Differentiate $\mathbf{r}$ with respect to $r, \theta, z$:
> $$\mathbf{g}_r = \langle \cos\theta, \sin\theta, 0 \rangle, \qquad \mathbf{g}_\theta = \langle -r\sin\theta, r\cos\theta, 0 \rangle, \qquad \mathbf{g}_z = \langle 0, 0, 1 \rangle$$
> Taking dot products $g_{ij} = \mathbf{g}_i \cdot \mathbf{g}_j$:
> $$g_{ij} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & r^2 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad g^{ij} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1/r^2 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$
>
> **Step 2: All nonzero Christoffel symbols**
> The only non-constant metric component is $g_{\theta\theta} = r^2$, whose sole nonzero partial derivative is $\frac{\partial g_{\theta\theta}}{\partial r} = 2r$. Evaluate $\Gamma^k_{ij} = \frac{1}{2}g^{km}(\partial_i g_{jm} + \partial_j g_{im} - \partial_m g_{ij})$:
> - For $k = r$ ($g^{rr} = 1$, $m = r$): only $i = j = \theta$ picks up $-\partial_r g_{\theta\theta}$:
> $$\Gamma^r_{\theta\theta} = \frac{1}{2}(1)\left(0 + 0 - 2r\right) = -r$$
> - For $k = \theta$ ($g^{\theta\theta} = 1/r^2$, $m = \theta$): $(i, j) = (r, \theta)$ or $(\theta, r)$ picks up $+\partial_r g_{\theta\theta}$:
> $$\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = \frac{1}{2}\left(\frac{1}{r^2}\right)(2r + 0 - 0) = \frac{1}{r}$$
> All remaining 24 Christoffel symbols are identically zero.
>
> **Step 3: Radial equilibrium ($i = r$) from $\sigma^{rj}{}_{;j} + \rho b^r = 0$**
> Expand $\sigma^{rj}{}_{;j} = \frac{\partial \sigma^{rj}}{\partial q^j} + \Gamma^r_{jm}\sigma^{mj} + \Gamma^j_{jm}\sigma^{rm}$ using only the nonzero $\Gamma$'s ($\Gamma^r_{\theta\theta} = -r$ and $\Gamma^\theta_{\theta r} = 1/r$):
> $$\sigma^{rj}{}_{;j} = \frac{\partial \sigma^{rr}}{\partial r} + \frac{\partial \sigma^{r\theta}}{\partial \theta} + \frac{\partial \sigma^{rz}}{\partial z} + \Gamma^r_{\theta\theta}\sigma^{\theta\theta} + \Gamma^\theta_{\theta r}\sigma^{rr} = \frac{\partial \sigma^{rr}}{\partial r} + \frac{\partial \sigma^{r\theta}}{\partial \theta} + \frac{\partial \sigma^{rz}}{\partial z} - r\sigma^{\theta\theta} + \frac{1}{r}\sigma^{rr}$$
> Convert to physical components ($\sigma^{rr} = \sigma_{rr}$, $\sigma^{r\theta} = \sigma_{r\theta}/r$, $\sigma^{rz} = \sigma_{rz}$, $\sigma^{\theta\theta} = \sigma_{\theta\theta}/r^2$):
> $$\frac{\partial \sigma_{rr}}{\partial r} + \frac{1}{r}\frac{\partial \sigma_{r\theta}}{\partial \theta} + \frac{\partial \sigma_{rz}}{\partial z} + \frac{\sigma_{rr} - \sigma_{\theta\theta}}{r} + \rho b_r = 0$$
> Notice how the classic cylindrical hoop-coupling term $(\sigma_{rr} - \sigma_{\theta\theta})/r$ emerges automatically from $\Gamma^\theta_{\theta r} = 1/r$ and $\Gamma^r_{\theta\theta} = -r$.
>
> **Step 4: Numerical check on the pressurized hydraulic cylinder**
> For $r_i = 0.10\text{ m}$, $r_o = 0.15\text{ m}$, $p_i = 40\text{ MPa}$, $p_o = 0$:
> $$A = \frac{p_i r_i^2}{r_o^2 - r_i^2} = \frac{40(0.01)}{0.0225 - 0.01} = \frac{0.40}{0.0125} = 32.00\text{ MPa}$$
> $$B = \frac{p_i r_i^2 r_o^2}{r_o^2 - r_i^2} = 32.00(0.0225) = 0.720\text{ MPa}\cdot\text{m}^2$$
> Thus $\sigma_{rr}(r) = 32 - 0.72/r^2$, $\sigma_{\theta\theta}(r) = 32 + 0.72/r^2$, and $\frac{d\sigma_{rr}}{dr} = +1.44/r^3$:
>
> | Radius $r$ ($\text{m}$) | $\sigma_{rr}$ ($\text{MPa}$) | $\sigma_{\theta\theta}$ ($\text{MPa}$) | $d\sigma_{rr}/dr$ ($\text{MPa/m}$) | $(\sigma_{rr} - \sigma_{\theta\theta})/r$ ($\text{MPa/m}$) | Sum |
> |---|---|---|---|---|---|
> | $0.100$ | $-40.00$ | $104.00$ | $+1440.00$ | $-1440.00$ | $0.00$ |
> | $0.125$ | $-14.08$ | $78.08$ | $+737.28$ | $-737.28$ | $0.00$ |
> | $0.150$ | $0.00$ | $64.00$ | $+426.67$ | $-426.67$ | $0.00$ |
>
> > [!success] Answer
> > **(a)** $g_{ij} = \text{diag}(1, r^2, 1)$; nonzero Christoffel symbols: $\Gamma^r_{\theta\theta} = -r$ and $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$; radial equilibrium: $\frac{\partial \sigma_{rr}}{\partial r} + \frac{1}{r}\frac{\partial \sigma_{r\theta}}{\partial \theta} + \frac{\partial \sigma_{rz}}{\partial z} + \frac{\sigma_{rr} - \sigma_{\theta\theta}}{r} + \rho b_r = 0$.
> > **(b)** At all three radii ($0.100,\; 0.125,\; 0.150\text{ m}$), $d\sigma_{rr}/dr$ and $(\sigma_{rr} - \sigma_{\theta\theta})/r$ cancel exactly to $0.00\text{ MPa/m}$.

---

## 7. Self-checks

> [!question]- 1. Which of the following Cartesian index expressions are invalid, and why: (a) $A_{ij} B_{jk} C_{ki}$, (b) $A_{ij} B_{ij} C_{ik}$, (c) $T_{ij} = \lambda \varepsilon_{kk}\delta_{ij} + 2\mu \varepsilon_{ij}$?
> > [!success]- Answer
> > - **(a) Valid:** Each index ($i, j, k$) appears exactly twice, so it represents the scalar $\text{tr}(\mathbf{A}\mathbf{B}\mathbf{C})$.
> > - **(b) Invalid:** Index $i$ appears **three times** in a single term, violating the Einstein summation convention (it is ambiguous whether $i$ is summed or free).
> > - **(c) Valid:** Every term has the exact same free indices $(i, j)$, and $k$ is a valid dummy index appearing twice in $\varepsilon_{kk}$.

> [!question]- 2. Prove in two lines of index notation that for any smooth vector field $\mathbf{v}$, $\nabla \times (\nabla \times \mathbf{v}) = \nabla(\nabla \cdot \mathbf{v}) - \nabla^2 \mathbf{v}$.
> > [!success]- Answer
> > Write $[\nabla \times (\nabla \times \mathbf{v})]_i = \varepsilon_{ijk} (\varepsilon_{klm} v_{m,l})_{,j} = (\varepsilon_{kij}\varepsilon_{klm}) v_{m,lj}$. Applying $\varepsilon_{kij}\varepsilon_{klm} = \delta_{il}\delta_{jm} - \delta_{im}\delta_{jl}$ gives $v_{j,ji} - v_{i,jj} = (\nabla \cdot \mathbf{v})_{,i} - (\nabla^2 \mathbf{v})_i$.

> [!question]- 3. A steel block submerged at the bottom of the Mariana Trench experiences pure hydrostatic compression $\boldsymbol{\sigma} = -100\mathbf{I}\text{ MPa}$. Compute $I_1$, $\mathbf{s}$, $J_2$, and $\sigma_{\text{vM}}$. Will it yield by the von Mises criterion?
> > [!success]- Answer
> > $I_1 = -300\text{ MPa}$, $\sigma_m = -100\text{ MPa}$, so $\mathbf{s} = \boldsymbol{\sigma} - \sigma_m\mathbf{I} = \mathbf{0}$. Therefore $J_2 = 0$ and $\sigma_{\text{vM}} = \sqrt{3J_2} = 0\text{ MPa}$. Pure hydrostatic stress causes volume compression but zero deviatoric shear distortion, so it does not trigger von Mises yielding.

> [!question]- 4. A shaft element is in pure torsion with $\sigma_{12} = \sigma_{21} = 50\text{ MPa}$ and all other stress components zero. Compute $J_2$ and the von Mises equivalent stress $\sigma_{\text{vM}}$.
> > [!success]- Answer
> > Because $\sigma_m = 0$, $\mathbf{s} = \boldsymbol{\sigma}$. Then $J_2 = \frac{1}{2}(50^2 + 50^2) = 2500\text{ MPa}^2$, and $\sigma_{\text{vM}} = \sqrt{3J_2} = \sqrt{7500} = 50\sqrt{3} \approx 86.60\text{ MPa}$. This confirms the pure-shear yield threshold $\tau_y = S_y / \sqrt{3} \approx 0.577\,S_y$.

> [!question]- 5. Given a 2D small-strain field $\varepsilon_{11} = a x_2^2$, $\varepsilon_{22} = b x_1^2$, and engineering shear strain $\gamma_{12} = c x_1 x_2$, what relation among $a, b, c$ is required for compatibility?
> > [!success]- Answer
> > Substitute into the 2D Saint-Venant compatibility equation $\frac{\partial^2 \varepsilon_{11}}{\partial x_2^2} + \frac{\partial^2 \varepsilon_{22}}{\partial x_1^2} = \frac{\partial^2 \gamma_{12}}{\partial x_1\,\partial x_2}$: $2a + 2b = c$, so $c = 2(a + b)$. (If written in tensor shear $\varepsilon_{12} = \frac{1}{2}c x_1 x_2$, then $2\frac{\partial^2 \varepsilon_{12}}{\partial x_1\,\partial x_2} = c = 2(a+b)$ gives the same result.)

> [!question]- 6. Why does the cylindrical radial momentum equation contain the convective acceleration term $-\frac{v_\theta^2}{r}$, even when $v_r = 0$ and flow is steady ($\partial/\partial t = 0$)?
> > [!success]- Answer
> > In cylindrical coordinates, $(\mathbf{v}\cdot\nabla\mathbf{v})^r = v^j v^r{}_{;j} = v^j(\partial_j v^r + \Gamma^r_{jk} v^k)$. When $v_r = 0$ and $v_\theta \ne 0$, the contravariant component is $v^\theta = v_\theta / r$, so the Christoffel term gives $\Gamma^r_{\theta\theta}(v^\theta)^2 = (-r)(v_\theta/r)^2 = -v_\theta^2 / r$, which is precisely the inward centripetal acceleration of fluid following a circular streamline.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Although tensor calculus is an optional advanced topic outside the standard Philippine ME board syllabus, these five rapid patterns handle graduate-level continuum problems, FEA verification checks, and 3D stress/strain board extensions in under three minutes each.

### Pattern 1: Index contraction and $\varepsilon\text{-}\delta$ vector identity proofs
- **Spot it:** Prompts asking to simplify indexed products ($\delta_{ij}\delta_{jk}$, $\varepsilon_{ijk}A_{jk}$), verify index validity, or prove 3D vector identities.
- **3-Minute Steps:**
  1. Count occurrences of each index letter per term (1 = free, 2 = dummy, $\ge 3$ = error).
  2. Apply $\delta_{ij}$ substitution first to eliminate deltas; remember $\delta_{ii} = 3$ in 3D.
  3. Check for symmetric $\times$ skew contractions (e.g., $\varepsilon_{ijk} S_{jk} = 0$).
  4. For two $\varepsilon$'s sharing one index, cyclically shift the shared index to slot 1 in both symbols, then expand $\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$.
- **Traps & conventions:** Never cancel $\delta_{ii}$ to $1$ instead of $3$; never swap two indices in $\varepsilon_{ijk}$ without multiplying by $-1$.
- **Sanity check:** Free indices on the final right-hand side must match the starting left-hand side one-for-one.

### Pattern 2: 3D stress invariants, deviatoric split, and von Mises yield check
- **Spot it:** Given a $3\times 3$ symmetric stress matrix $\boldsymbol{\sigma}$ and yield strength $S_y$, asked for $I_1, I_2, I_3, J_2, \sigma_{\text{vM}}$, or safety factor $N$.
- **3-Minute Steps:**
  1. Compute $I_1 = \sigma_{11} + \sigma_{22} + \sigma_{33}$ and mean stress $\sigma_m = I_1 / 3$.
  2. Form deviatoric $\mathbf{s} = \boldsymbol{\sigma} - \sigma_m\mathbf{I}$ (subtract $\sigma_m$ from the three diagonal entries only; off-diagonals stay unchanged).
  3. Compute $J_2 = \frac{1}{2}\left(s_{11}^2 + s_{22}^2 + s_{33}^2 + 2s_{12}^2 + 2s_{23}^2 + 2s_{13}^2\right)$.
  4. Compute $\sigma_{\text{vM}} = \sqrt{3J_2}$ and safety factor $N = S_y / \sigma_{\text{vM}}$.
- **Traps & conventions:** Do not forget the factor of $2$ on the three off-diagonal shear squares ($s_{12}^2, s_{23}^2, s_{13}^2$) because symmetric matrices contain each off-diagonal entry twice.
- **Sanity check:** $\text{tr}(\mathbf{s})$ must equal $0$ to full precision, and $J_2 \ge 0$ always.

### Pattern 3: Oblique-plane traction ($\mathbf{t}$), normal stress ($\sigma_n$), and shear stress ($\tau_n$)
- **Spot it:** Given $\boldsymbol{\sigma}$ and a plane normal vector $\mathbf{v}$ (or plane equation $ax + by + cz = d$), asked for $\mathbf{t}$, $\sigma_n$, and $\tau_n$.
- **3-Minute Steps:**
  1. Normalize the plane normal: $\hat{\mathbf{n}} = \mathbf{v} / |\mathbf{v}|$.
  2. Multiply $\mathbf{t} = \boldsymbol{\sigma}\hat{\mathbf{n}}$ (dot each row of $\boldsymbol{\sigma}$ with $\hat{\mathbf{n}}$).
  3. Compute $\sigma_n = \mathbf{t}\cdot\hat{\mathbf{n}}$ and $|\mathbf{t}|^2 = t_1^2 + t_2^2 + t_3^2$.
  4. Compute $\tau_n = \sqrt{|\mathbf{t}|^2 - \sigma_n^2}$ (and $\boldsymbol{\tau}_n = \mathbf{t} - \sigma_n\hat{\mathbf{n}}$ if the vector is asked).
- **Traps & conventions:** Failing to normalize $\mathbf{v}$ before multiplying $\boldsymbol{\sigma}\hat{\mathbf{n}}$ scales $\mathbf{t}$ by $|\mathbf{v}|$ and $\sigma_n$ by $|\mathbf{v}|^2$.
- **Sanity check:** $|\sigma_n| \le |\mathbf{t}|$ always, and $\sigma_3 \le \sigma_n \le \sigma_1$ where $\sigma_1, \sigma_3$ are the largest and smallest principal stresses.

### Pattern 4: Strain from displacement, compatibility, and engineering shear
- **Spot it:** Given a displacement field $\mathbf{u}(x_1, x_2, x_3)$ or a 2D/3D strain field, asked for $\boldsymbol{\varepsilon}$, volumetric strain, or compatibility check.
- **3-Minute Steps:**
  1. Differentiate to build the $3\times 3$ gradient matrix $u_{i,j} = \partial u_i / \partial x_j$.
  2. Symmetrize: $\boldsymbol{\varepsilon} = \frac{1}{2}(\nabla\mathbf{u} + \nabla\mathbf{u}^T)$; skew part is $\boldsymbol{\omega} = \frac{1}{2}(\nabla\mathbf{u} - \nabla\mathbf{u}^T)$.
  3. Report engineering shear as $\gamma_{ij} = 2\varepsilon_{ij}$ ($i \ne j$) and dilatation as $e = \varepsilon_{11} + \varepsilon_{22} + \varepsilon_{33}$.
  4. For 2D compatibility, test $\partial_{22}\varepsilon_{11} + \partial_{11}\varepsilon_{22} = 2\partial_{12}\varepsilon_{12} = \partial_{12}\gamma_{12}$.
- **Traps & conventions:** Confusing tensor shear $\varepsilon_{12}$ with engineering shear $\gamma_{12} = 2\varepsilon_{12}$ introduces a factor-of-2 error in both compatibility and Hooke's law.
- **Sanity check:** Any linear displacement field $\mathbf{u} = \mathbf{A}\mathbf{x} + \mathbf{c}$ has constant strain and automatically satisfies compatibility.

### Pattern 5: Isotropic Hooke's law (Lamé form) and strain-energy density
- **Spot it:** Given $(E, \nu)$ and a 3D strain tensor $\boldsymbol{\varepsilon}$ (often in microstrain $\mu\varepsilon = 10^{-6}$), asked for $\boldsymbol{\sigma}$ and $W$.
- **3-Minute Steps:**
  1. Compute $\mu = \frac{E}{2(1+\nu)}$ and $\lambda = \frac{E\nu}{(1+\nu)(1-2\nu)}$ in $\text{MPa}$.
  2. Compute trace $e = \varepsilon_{11} + \varepsilon_{22} + \varepsilon_{33}$ and scalar $\lambda e$.
  3. Compute diagonal stresses $\sigma_{ii} = \lambda e + 2\mu \varepsilon_{ii}$ (no sum) and off-diagonal stresses $\sigma_{ij} = 2\mu\varepsilon_{ij}$ ($i \ne j$).
  4. Compute $W = \frac{1}{2}\left(\sigma_{11}\varepsilon_{11} + \sigma_{22}\varepsilon_{22} + \sigma_{33}\varepsilon_{33} + 2\sigma_{12}\varepsilon_{12} + 2\sigma_{23}\varepsilon_{23} + 2\sigma_{13}\varepsilon_{13}\right)$.
- **Traps & conventions:** Watch units: $(\text{MPa}) \times (10^{-6}) = 10^{-6}\text{ MJ/m}^3 = 1\text{ J/m}^3$, so multiplying MPa by $\mu\varepsilon$ directly gives $\text{J/m}^3$ (divide by $1000$ for $\text{kJ/m}^3$).
- **Sanity check:** Check the trace identity $\sigma_{kk} = (3\lambda + 2\mu)\varepsilon_{kk} = 3K\varepsilon_{kk}$.

---

## Appendix A. Formula sheet

### Indicial notation and Cartesian tensor algebra

| Quantity / Law | Formula | Notes / Units |
|---|---|---|
| Kronecker delta | $\delta_{ij} = 1\ (i=j),\ 0\ (i\ne j)$; $\delta_{ii} = 3$ | Dimensionless |
| $\varepsilon\text{-}\delta$ identity | $\varepsilon_{ijk}\varepsilon_{imn} = \delta_{jm}\delta_{kn} - \delta_{jn}\delta_{km}$ | $\varepsilon_{ijk}\varepsilon_{ijn} = 2\delta_{kn}$; $\varepsilon_{ijk}\varepsilon_{ijk} = 6$ |
| Cross product & curl | $(\mathbf{a}\times\mathbf{b})_i = \varepsilon_{ijk}a_j b_k$; $(\nabla\times\mathbf{v})_i = \varepsilon_{ijk}v_{k,j}$ | Right-handed Cartesian |
| Orthogonal rotation | $Q_{ij} = \hat{\mathbf{e}}'_i \cdot \hat{\mathbf{e}}_j$; $\mathbf{Q}\mathbf{Q}^T = \mathbf{I}$, $\det\mathbf{Q} = +1$ | Direction cosines |
| Rank-2 transformation | $T'_{ij} = Q_{ip}Q_{jq}T_{pq}$ ($\mathbf{T}' = \mathbf{Q}\mathbf{T}\mathbf{Q}^T$) | Inverse: $\mathbf{T} = \mathbf{Q}^T\mathbf{T}'\mathbf{Q}$ |
| Double contraction | $\mathbf{A}:\mathbf{B} = A_{ij}B_{ij} = \text{tr}(\mathbf{A}^T\mathbf{B})$ | Scalar output |
| Symmetric / skew split | $T^{\text{sym}}_{ij} = \frac{1}{2}(T_{ij}+T_{ji})$; $T^{\text{skew}}_{ij} = \frac{1}{2}(T_{ij}-T_{ji})$ | $S_{ij}W_{ij} = 0$ identically |

### Stress, invariants, and balance laws

| Quantity / Law | Formula | Units (SI) |
|---|---|---|
| Cauchy's stress formula | $t_i = \sigma_{ij} n_j$ ($\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$) | $\text{Pa}$ ($\text{MPa}$) |
| Normal & shear traction | $\sigma_n = \sigma_{ij}n_i n_j$; $\tau_n = \sqrt{|\mathbf{t}|^2 - \sigma_n^2}$ | $\text{Pa}$ ($\text{MPa}$) |
| Hydrostatic / deviatoric | $\sigma_{ij} = \sigma_m\delta_{ij} + s_{ij}$; $\sigma_m = \frac{1}{3}\sigma_{kk}$ | $\text{Pa}$ ($\text{MPa}$) |
| Principal invariants | $I_1 = \sigma_{ii}$; $I_2 = \frac{1}{2}(I_1^2 - \sigma_{ij}\sigma_{ij})$; $I_3 = \det(\boldsymbol{\sigma})$ | $\text{Pa},\ \text{Pa}^2,\ \text{Pa}^3$ |
| Deviatoric invariants | $J_2 = \frac{1}{2}s_{ij}s_{ij} = \frac{1}{3}I_1^2 - I_2$; $J_3 = \det(\mathbf{s})$ | $\text{Pa}^2,\ \text{Pa}^3$ |
| von Mises stress | $\sigma_{\text{vM}} = \sqrt{3J_2}$ | $\text{Pa}$ ($\text{MPa}$) |
| Cauchy's 1st Law | $\sigma_{ij,j} + \rho b_i = \rho a_i$ ($\nabla\cdot\boldsymbol{\sigma} + \rho\mathbf{b} = \rho\frac{D\mathbf{v}}{Dt}$) | $\text{N/m}^3$ ($\text{Pa/m}$) |
| Cauchy's 2nd Law | $\sigma_{ij} = \sigma_{ji}$ (no body couples) | Symmetric ($6$ comps) |

### Kinematics, constitutive laws, and curvilinear calculus

| Quantity / Law | Formula | Units (SI) |
|---|---|---|
| Deformation gradient & $J$ | $F_{iJ} = \frac{\partial x_i}{\partial X_J}$; $J = \det(\mathbf{F}) = dV/dV_0 > 0$ | Dimensionless |
| Green-Lagrange strain | $\mathbf{E} = \frac{1}{2}(\mathbf{F}^T\mathbf{F} - \mathbf{I})$; $\mathbf{C} = \mathbf{F}^T\mathbf{F}$ | Dimensionless |
| Small strain & rotation | $\varepsilon_{ij} = \frac{1}{2}(u_{i,j}+u_{j,i})$; $\omega_{ij} = \frac{1}{2}(u_{i,j}-u_{j,i})$; $\gamma_{ij} = 2\varepsilon_{ij}$ | Dimensionless ($\text{rad}$) |
| 2D compatibility | $\frac{\partial^2\varepsilon_{11}}{\partial x_2^2} + \frac{\partial^2\varepsilon_{22}}{\partial x_1^2} = 2\frac{\partial^2\varepsilon_{12}}{\partial x_1\,\partial x_2} = \frac{\partial^2\gamma_{12}}{\partial x_1\,\partial x_2}$ | $\text{m}^{-2}$ |
| Rate of deformation & spin | $D_{ij} = \frac{1}{2}(v_{i,j}+v_{j,i})$; $W_{ij} = \frac{1}{2}(v_{i,j}-v_{j,i})$ | $\text{s}^{-1}$ |
| Isotropic Hooke's Law | $\sigma_{ij} = \lambda\varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij}$; $W = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ | $\text{Pa}$; $W$ in $\text{J/m}^3$ |
| Newtonian fluid & N-S | $\sigma_{ij} = -p\delta_{ij} + \lambda_v D_{kk}\delta_{ij} + 2\mu D_{ij}$; $\rho\frac{D\mathbf{v}}{Dt} = -\nabla p + \mu\nabla^2\mathbf{v} + \rho\mathbf{b}$ | $\text{Pa}$; $\text{N/m}^3$ |
| Metric & Christoffel | $g_{ij} = \mathbf{g}_i\cdot\mathbf{g}_j$; $\Gamma^k_{ij} = \frac{1}{2}g^{km}(\partial_i g_{jm} + \partial_j g_{im} - \partial_m g_{ij})$ | Varies by coord |
| Covariant derivative | $v^i{}_{;j} = \partial_j v^i + \Gamma^i_{jk}v^k$; $\sigma^{ij}{}_{;k} = \partial_k\sigma^{ij} + \Gamma^i_{km}\sigma^{mj} + \Gamma^j_{km}\sigma^{im}$ | Tensor components |
| Cylindrical equilibrium ($r$) | $\frac{\partial \sigma_{rr}}{\partial r} + \frac{1}{r}\frac{\partial \sigma_{r\theta}}{\partial \theta} + \frac{\partial \sigma_{rz}}{\partial z} + \frac{\sigma_{rr}-\sigma_{\theta\theta}}{r} + \rho b_r = \rho a_r$ | $\text{N/m}^3$ |

---

## Appendix B. Board traps

1. **Treating $\delta_{ii}$ as $1$ instead of $3$.** In 3D Cartesian notation, $\delta_{ii} = \delta_{11} + \delta_{22} + \delta_{33} = 3$ (and in 2D it equals $2$).
2. **Triple-index illegal expressions.** Writing $A_{ii} v_i$ or $\sigma_{ii}\varepsilon_{ij}\delta_{ij}$ is syntactically invalid because an index repeats three times in one term; rename the dummy index ($A_{kk}v_i$).
3. **Confusing tensor shear $\varepsilon_{12}$ with engineering shear $\gamma_{12}$.** Tensor shear is half the angle change: $\varepsilon_{12} = \frac{1}{2}\gamma_{12}$. Inserting $\gamma_{12}$ directly into $\sigma_{12} = 2\mu\varepsilon_{12}$ doubles the shear stress.
4. **Dropping the factor of $2$ on off-diagonal terms in double contractions.** Both $J_2 = \frac{1}{2}s_{ij}s_{ij}$ and $W = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ sum over all 9 entries; each off-diagonal symmetric pair $(12, 21)$, $(23, 32)$, $(13, 31)$ contributes twice.
5. **Reversing $\mathbf{Q}$ and $\mathbf{Q}^T$ in rotation.** With $Q_{ij} = \hat{\mathbf{e}}'_i \cdot \hat{\mathbf{e}}_j$, the forward law (old to new) is $\mathbf{T}' = \mathbf{Q}\mathbf{T}\mathbf{Q}^T$, and the inverse (new to old) is $\mathbf{T} = \mathbf{Q}^T\mathbf{T}'\mathbf{Q}$. Reversing them rotates by $-\theta$ instead of $+\theta$.
6. **Sign confusion between $J_2$ and $I_2(\mathbf{s})$.** Standard plasticity defines $J_2 = +\frac{1}{2}s_{ij}s_{ij} \ge 0$, which is the negative of the characteristic-polynomial coefficient $I_2(\mathbf{s}) = -\frac{1}{2}s_{ij}s_{ij} \le 0$.
7. **Forgetting to normalize $\hat{\mathbf{n}}$ in Cauchy's formula.** Plugging an unnormalized normal $\mathbf{v}$ into $\mathbf{t} = \boldsymbol{\sigma}\mathbf{v}$ inflates $\mathbf{t}$ by $|\mathbf{v}|$ and $\sigma_n$ by $|\mathbf{v}|^2$.
8. **Using linearized small strain $\boldsymbol{\varepsilon}$ for finite rotations or rubber deformations.** Small-strain $\boldsymbol{\varepsilon}$ produces artificial nonzero strain under a pure rigid rotation of $10^\circ$ and misses quadratic fiber stretch ($E_{22} = \frac{1}{2}k^2$) in finite shear.
9. **Assuming every smooth strain field is physically possible.** Six arbitrary strain functions will not integrate into a continuous displacement field unless they satisfy Saint-Venant's compatibility equations.
10. **Using Lamé's $\lambda$ directly at $\nu = 0.5$.** As $\nu \to 0.5$ (incompressible elastomers), $\lambda = \frac{E\nu}{(1+\nu)(1-2\nu)} \to \infty$ while $\varepsilon_{kk} \to 0$; the product $\lambda\varepsilon_{kk}$ must be replaced by an independent Lagrange-multiplier hydrostatic pressure $-p$.
11. **Omitting geometric Christoffel terms in cylindrical or spherical divergence.** Writing $\nabla\cdot\boldsymbol{\sigma}$ in cylindrical coordinates as $\partial_r\sigma_{rr} + \frac{1}{r}\partial_\theta\sigma_{r\theta} + \partial_z\sigma_{rz}$ drops the critical hoop term $(\sigma_{rr} - \sigma_{\theta\theta})/r$, which is the exact term that balances internal pressure in pipes and pressure vessels.
12. **Mixing contravariant tensor components with physical components.** In cylindrical coordinates, $\sigma^{\theta\theta}$ has units of $\text{Pa/m}^2$ and equals $\sigma_{\theta\theta}/r^2$; always scale by $h_i h_j$ before plugging into physical boundary conditions or material yield criteria.

---

## Appendix C. Source index

### Source Mapping

| Reference | Chapters / Sections Used | Pack Sections Fed |
|---|---|---|
| W. Michael Lai, David Rubin, and Erhard Krempl, *Introduction to Continuum Mechanics*, 4th ed. (Butterworth-Heinemann, 2009) | Ch. 2 (Tensors), Ch. 3 (Kinematics), Ch. 4 (Stress & Balance Laws), Ch. 5 (Elastic Solid), Ch. 6 (Newtonian Viscous Fluid) | Sections 1, 2, 3, 4, 5 |
| G. Thomas Mase, Ronald E. Smelser, and Jenn Stroud Rossmann, *Continuum Mechanics for Engineers*, 4th ed. (CRC Press, 2020) | Ch. 2 (Essential Mathematics), Ch. 3 (Stress Principles), Ch. 4 (Kinematics), Ch. 5 (Fundamental Laws), Ch. 6 (Linear Elasticity), Ch. 7 (Classical Fluids), App. A (General Tensors) | Sections 1, 2, 3, 4, 5, 6 |
| Gerhard A. Holzapfel, *Nonlinear Solid Mechanics: A Continuum Approach for Engineering* (Wiley, 2000) | Ch. 1 (Tensor Algebra & Analysis), Ch. 2 (Kinematics: $\mathbf{F}, \mathbf{C}, \mathbf{E}$, Polar Decomposition) | Sections 2, 4, 6 |
| Lawrence E. Malvern, *Introduction to the Mechanics of a Continuous Medium* (Prentice-Hall, 1969) | Ch. 2 (Vectors & Tensors), Ch. 3 (Stress), Ch. 4 (Strain & Deformation), App. I (Curvilinear Coordinates) | Sections 1, 3, 6 |
| Vault prerequisites: [[Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals]], [[Matrix Algebra, Determinants, Eigenvalues, and Linear Systems]], [[Advanced math- matrices, vectors & complex numbers]], [[Stress and Strain Transformation]] | Vector operators, curvilinear scale factors, Spectral Theorem, 2D stress transformation & von Mises failure | Notation & coherence throughout Sections 1 to 6 |

### Figure Specifications (`Images/`)

| Figure Filename | Section | Content & Visual Basis |
|---|---|---|
| `tc-01-index-contraction-basis.webp` | Section 1.3 | Three-panel diagram: (a) right-handed orthonormal basis $(\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3)$ with $\delta_{ij}$ and $\varepsilon_{ijk}$ relations, (b) Levi-Civita cyclic parity wheel ($+1$ clockwise, $-1$ reverse, $0$ repeated), (c) rank-reduction flow from rank 2 to rank 1 to rank 0 via index contraction. |
| `tc-02-hydrostatic-deviatoric-split.webp` | Section 2.3 | Two-panel diagram: (a) visual additive split of a general stress element into uniform hydrostatic expansion ($\sigma_m\mathbf{I}$) plus constant-volume deviatoric distortion ($\mathbf{s}$), (b) $\pi$-plane cross-section showing the circular von Mises yield locus ($\sqrt{3J_2} = S_y$) and inscribed Tresca hexagon. |
| `tc-03-cauchy-tetrahedron-traction.webp` | Section 3.1 | 3D isometric Cauchy tetrahedron showing coordinate axes $(x_1, x_2, x_3)$, back-face projected areas $dA_j = n_j\,dA$, oblique-face outward unit normal $\hat{\mathbf{n}}$, and traction vector $\mathbf{t} = \boldsymbol{\sigma}\cdot\hat{\mathbf{n}}$ decomposed into $\sigma_n\hat{\mathbf{n}}$ and $\boldsymbol{\tau}_n$. |
| `tc-04-deformation-gradient-shear.webp` | Section 4.4 | Two-panel computed plot: (a) reference unit square vs. deformed simple-shear parallelogram ($J = 1$) illustrating $\mathbf{F}$ and exact fiber stretch $\lambda_2 = \sqrt{1+k^2}$, (b) quadratic divergence of finite normal strain $E_{22} = \frac{1}{2}k^2$ vs. linearized $\varepsilon_{22} = 0$ across $k \in [0, 0.5]$ highlighting Worked Example 4 at $k = 0.20$. |
| `tc-05-elastic-symmetry-hierarchy.webp` | Section 5.1 | Four-panel chart: (a) horizontal bar chart of independent elastic constants reducing $81 \to 21 \to 9 \to 5 \to 2$, paired with $6\times 6$ Voigt stiffness sparsity matrices for (b) anisotropic (21), (c) orthotropic (9), and (d) isotropic (2: $\lambda, \mu$) solids. |
| `tc-06-curvilinear-basis-christoffel.webp` | Section 6.3 | Two-panel computed plot: (a) polar coordinate grid showing rotation of covariant basis vectors $(\mathbf{g}_r, \mathbf{g}_\theta)$ from $\theta$ to $\theta + \Delta\theta$ visualizing $\Gamma^r_{\theta\theta} = -r$, (b) exact Lamé radial $\sigma_{rr}(r)$ and hoop $\sigma_{\theta\theta}(r)$ stress distributions across the hydraulic cylinder wall ($r_i = 100\text{ mm}$, $r_o = 150\text{ mm}$, $p_i = 40\text{ MPa}$) from Worked Example 6. |
