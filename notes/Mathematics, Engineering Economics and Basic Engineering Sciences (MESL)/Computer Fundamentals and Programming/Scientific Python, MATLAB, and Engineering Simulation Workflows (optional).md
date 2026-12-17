---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
topic: "Scientific Python, MATLAB, and Engineering Simulation Workflows (optional)"
subtopic:
  - "Vectorized array computing in NumPy and MATLAB"
  - "Sparse linear solvers, stiff ODEs, and constrained optimization"
  - "Signal processing, reproducible workflows, and ASME V&V"
concepts:
  - Interpreted loop overhead vs vectorized BLAS/LAPACK execution in Python (NumPy/SciPy) and MATLAB
  - Array indexing, row-major (C) vs column-major (F) memory layout, views vs copies, and broadcasting rules
  - Sparse matrix storage (COO, CSR, CSC), condition number error bounds, and direct vs iterative linear solvers
  - State-space ODE reduction, explicit Forward Euler stability limits, stiffness ratios, and implicit BDF/Radau solvers
  - Multivariable Newton-Raphson with Jacobian matrices, Brent's bracketed root-finding, and constrained optimization scaling
  - Nyquist-Shannon sampling, aliasing, FFT frequency resolution, Hann windowing, and zero-phase digital filtering
  - Reproducible engineering simulation pipelines, causal vs acausal block-diagram modeling, and Monte Carlo uncertainty propagation
  - ASME V&V 10 and V&V 20 code verification, solution verification, Richardson extrapolation, and Grid Convergence Index (GCI)
sources:
  - "Kong, Siauw, & Bayen, Python Programming and Numerical Methods: A Guide for Engineers and Scientists (1st ed., 2021), Ch. 1, 2, 8, 11 to 15, 19, 21 to 24"
  - "Gilat, MATLAB: An Introduction with Applications (6th ed., 2017), Ch. 2 to 10"
  - "Chapra & Canale, Numerical Methods for Engineers (8th ed., 2021), Ch. 3, 9, 10, 11, 25, 26, 27"
  - "Kiusalaas, Numerical Methods in Engineering with Python 3 (2013), Ch. 1, 2, 4, 7, 8, 10 (pp. 1-103, 145-182, 246-320, 374-406)"
  - "ASME V&V 10-2006 / V&V 10.1-2012 (Verification and Validation in Computational Solid Mechanics) and ASME V&V 20-2009 (Verification and Validation in CFD and Heat Transfer)"
  - "Harris et al., Array programming with NumPy (Nature 585, 2020) and Virtanen et al., SciPy 1.0 (Nature Methods 17, 2020)"
status: unread
board-subject: MESL
tags:
  - scientific-python
  - matlab
  - simulation-workflows
  - numerical-methods
  - verification-and-validation
  - optional
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Programming, data structures & engineering computing]]"
---

# Scientific Python, MATLAB, and Engineering Simulation Workflows (optional)

> [!abstract] Overview
> - **Section 1** compares the scientific Python stack (NumPy/SciPy) with MATLAB and covers vectorized BLAS/LAPACK execution, views vs. copies, and broadcasting rules (Worked Example 1).
> - **Section 2** scales linear algebra to engineering meshes using COO/CSR/CSC sparse formats, condition-number error bounds, and direct vs. iterative solvers (Worked Example 2).
> - **Section 3** develops state-space ODE reduction, explicit stability regions, eigenvalue stiffness ratios, and implicit stiff solvers (`BDF`/`Radau` vs. `ode15s`/`ode23s`) (Worked Example 3).
> - **Section 4** extends root-finding to multivariable Jacobian systems (`fsolve`/`root`) and introduces constrained mechanical design optimization with variable scaling (Worked Example 4).
> - **Section 5** builds engineering signal-processing pipelines covering Nyquist-Shannon sampling, aliasing, FFT resolution, Hann windowing, and zero-phase filtering (Worked Example 5).
> - **Section 6** organizes reproducible simulation workflows, causal vs. acausal block-diagram modeling (Simulink vs. Simscape/Modelica), parallel parameter sweeps, and Monte Carlo tolerance stack-up (Worked Example 6).
> - **Section 7** presents ASME V&V 10 and V&V 20 verification and validation, three-grid Richardson extrapolation, and Roache's Grid Convergence Index (GCI) (Worked Example 7).
> - **Section 8** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Authoritative engineering computing references cited by chapter and verified page ranges: Kong, Siauw, and Bayen, *Python Programming and Numerical Methods* (1st ed., 2021), cited as *(Kong Ch. n)*; Gilat, *MATLAB: An Introduction with Applications* (6th ed., 2017), cited as *(Gilat Ch. n)*; Chapra and Canale, *Numerical Methods for Engineers* (8th ed., 2021), cited as *(Chapra Ch. n)*; Kiusalaas, *Numerical Methods in Engineering with Python 3* (2013), cited as *(Kiusalaas Ch. n, pp. a-b)*; ASME V&V 10-2006 / V&V 20-2009, cited as *(ASME V&V 20-2009)*; and Harris et al. (2020) / Virtanen et al. (2020) for NumPy and SciPy architecture. Appendix C maps each reference and lists all figure specifications.

**How to read this pack.** Sections 1, 2, 3, and 4 extend the core numerical and array mechanics from [[Programming, data structures & engineering computing]] into production solvers used in thermal, fluid, and structural engineering. Sections 5, 6, and 7 cover experimental DAQ processing, workflow reproducibility, and formal ASME verification and validation. Work every matrix size, stability bound, FFT bin width, and GCI calculation by hand before checking the answer box.

**Assumed background.** This optional extension builds directly on [[Programming, data structures & engineering computing]] (row-major vs. column-major memory layout, IEEE 754 `double` precision, machine epsilon, bisection, Newton-Raphson, Gaussian elimination with partial pivoting, and Big-O complexity). It complements [[Numerical Methods for ODEs]] and [[Statistical inference, regression & DOE]].

## 1. The scientific computing stack: Python (NumPy/SciPy) vs. MATLAB

In [[Programming, data structures & engineering computing]], compiled C code ran directly on the processor after translation to machine instructions. Python and MATLAB execute through an interpreter that checks variable types dynamically at every line *(Kong Ch. 1; Gilat Ch. 1)*. Running a scalar `for` loop over $200{,}000$ pipe-flow grid points inside an interpreter repeats type lookup and bytecode dispatch $200{,}000$ times and runs $20\times$ to $100\times$ slower than compiled C.

Engineers avoid that bottleneck through **vectorization**: expressing arithmetic on contiguous typed arrays (`numpy.ndarray` in Python or native matrices in MATLAB) so a single high-level call delegates the entire loop to precompiled C or Fortran kernels in **BLAS** (Basic Linear Algebra Subprograms) and **LAPACK** *(Harris et al., 2020; Kong Ch. 2)*.

> [!info] Vectorization
> **Vectorization** replaces explicit scalar loops in an interpreted language with whole-array operations executed in compiled C/Fortran memory loops.
>
> It cuts interpreter overhead by orders of magnitude while keeping source code close to mathematical matrix notation.
>
> *(Harris et al., 2020; Kong Ch. 2; Gilat Ch. 3)*

### 1.1 Side-by-side mental model: NumPy/SciPy vs. MATLAB

Although NumPy and MATLAB solve the same mechanical engineering problems, five structural differences cause silent bugs when engineers translate scripts between them *(Kong Ch. 2; Gilat Ch. 2, 4; Kiusalaas Ch. 1, pp. 1-30)*:

| Feature | Python (NumPy / SciPy) | MATLAB | Practical Consequence |
|---|---|---|---|
| Indexing base | 0-based (`a[0]` to `a[n-1]`), end-exclusive slices (`a[0:3]` has 3 elements) | 1-based (`a(1)` to `a(n)`), end-inclusive slices (`a(1:3)` has 3 elements) | Off-by-one errors when porting finite-difference stencils |
| Default memory order | Row-major (`C`-order): last index varies fastest | Column-major (`F`-order): first index varies fastest | Iterate over contiguous axis for CPU cache efficiency |
| Element-wise vs. matrix multiply | `*` is element-wise; `@` is matrix multiply | `.*` is element-wise; `*` is matrix multiply | Using `*` on two NumPy 2D arrays does NOT perform matrix multiplication |
| Slice memory semantics | Basic slice `b = a[1:4]` returns a **view** (shared memory) | Slice `b = a(2:4)` uses **copy-on-write** (isolated value) | Modifying `b[0] = 0` in NumPy mutates `a[1]` unless `.copy()` is called |
| Linear system solve | `np.linalg.solve(A, b)` | `A \ b` | Both use LAPACK LU/Cholesky; avoid explicit `inv(A) @ b` |

*(Kong Ch. 2, 14; Gilat Ch. 2, 3, 4; Harris et al., 2020)*

> [!tip] Quick fact
> In NumPy, a basic slice `b = a[0:10]` creates a **view** pointing to the same RAM buffer as `a`, not an independent copy. Mutating `b` overwrites `a` unless you explicitly write `b = a[0:10].copy()` *(Kiusalaas Ch. 1, pp. 1-30; Harris et al., 2020)*.

### 1.2 Broadcasting rules and memory footprint

Suppose an engineer evaluates the Darcy-Weisbach head loss $h_f = f \frac{L}{D} \frac{V^2}{2g}$ across $m$ pipe diameters $D$ and $n$ flow velocities $V$. Instead of writing nested loops or duplicating vectors with `meshgrid`, both NumPy and modern MATLAB (implicit expansion since R2016b) support **broadcasting** *(Harris et al., 2020; Gilat Ch. 3)*.

> [!info] Broadcasting
> **Broadcasting** automatically stretches dimensions of size $1$ to match a compatible operand during element-wise array arithmetic without copying the input arrays in memory before the operation.
>
> **Compatibility rule (compare trailing dimensions from right to left):** two dimensions are compatible if they are equal, or if one of them equals $1$. Missing leading dimensions are treated as size $1$.
>
> *(Harris et al., 2020; Kong Ch. 2)*

For example, combining a column vector `D` of shape `(500, 1)` with a row vector `V` of shape `(1, 400)` aligns trailing dimensions `1` with `400` and `500` with `1` so the operation outputs a `(500, 400)` grid directly. The trap is accidental outer products: subtracting a `(10000, 1)` vector from a `(10000,)` 1D NumPy array broadcasts to `(10000, 10000)` ($800\ \text{MB}$ of `float64`) instead of a 1D residual vector.

![[spms-01-vectorization-broadcasting.webp|480]]
*(a) Measured execution time of a Python scalar loop versus vectorized NumPy for Darcy-Weisbach evaluation across array length $N$; (b) broadcasting alignment of shapes `(4, 1)` and `(1, 3)` into `(4, 3)`. Generated from Python benchmark and Harris et al. (2020).*

> [!example] Worked Example 1. Vectorized Darcy-Weisbach sweep and broadcasting memory budget (Applied computing)
> An engineer sweeps pipe head loss $h_f = f \dfrac{L}{D}\dfrac{V^2}{2g}$ in 64-bit floating point (`float64`, $8\ \text{bytes}$ per element) over $m = 500$ pipe diameters $D$ and $n = 400$ flow velocities $V$, with constant $f = 0.022$, $L = 120\ \text{m}$, and $g = 9.81\ \text{m/s}^2$.
> (a) Specify the NumPy array shapes for `D` and `V` needed to broadcast into a 2D head-loss table `hf`, and write the vectorized expression in both NumPy and MATLAB.
> (b) Compute the RAM footprint of the input arrays `D` and `V` and the output grid `hf` in bytes and megabytes ($\text{MB}$, $10^6\ \text{bytes}$, and $\text{MiB}$, $2^{20}\ \text{bytes}$).
> (c) Verify the scalar entry of `hf` at $D = 0.15\ \text{m}$ and $V = 2.4\ \text{m/s}$.
>
> **Basis:** NumPy/MATLAB broadcasting alignment rules, IEEE 754 `double` size ($8\ \text{bytes}$), and Darcy-Weisbach equation *(Harris et al., 2020; Kong Ch. 2; Gilat Ch. 3)*.
>
> **Step 1. Part (a): Shapes and vectorized expressions**
> Reshape `D` as a column vector of shape `(500, 1)` and `V` as a row vector of shape `(1, 400)`. Comparing from right to left gives `(500, 1)` and `(1, 400)` $\to$ output shape `(500, 400)`.
> - NumPy: `hf = f * (L / D[:, None]) * (V[None, :] ** 2) / (2.0 * g)`
> - MATLAB: `hf = f .* (L ./ D(:)) .* (V(:).' .^ 2) ./ (2 * g);`
>
> **Step 2. Part (b): Memory footprint in `float64` ($s = 8\ \text{bytes}$)**
> $$\text{Mem}(D) = 500 \times 8\ \text{bytes} = 4{,}000\ \text{bytes}$$
> $$\text{Mem}(V) = 400 \times 8\ \text{bytes} = 3{,}200\ \text{bytes}$$
> $$\text{Mem}(h_f) = 500 \times 400 \times 8\ \text{bytes} = 200{,}000 \times 8\ \text{bytes} = 1{,}600{,}000\ \text{bytes}$$
> Converting to decimal MB and binary MiB:
> $$\text{Mem}(h_f) = \frac{1{,}600{,}000}{10^6} = 1.600\ \text{MB} \qquad \left(\text{or } \frac{1{,}600{,}000}{1{,}048{,}576} = 1.526\ \text{MiB}\right)$$
>
> **Step 3. Part (c): Single-entry numerical check ($D = 0.15\ \text{m}$, $V = 2.4\ \text{m/s}$)**
> $$h_f = (0.022)\left(\frac{120\ \text{m}}{0.15\ \text{m}}\right)\left(\frac{(2.4\ \text{m/s})^2}{2 \times 9.81\ \text{m/s}^2}\right) = (0.022)(800)(0.293578\ \text{m}) = 5.1670\ \text{m}$$
>
> > [!success] Answer
> > (a) `D` shape `(500, 1)`, `V` shape `(1, 400)` $\to$ `hf` shape `(500, 400)`. (b) Inputs use $4{,}000\ \text{B}$ and $3{,}200\ \text{B}$; output `hf` uses $1{,}600{,}000\ \text{bytes}$ ($1.600\ \text{MB}$ / $1.526\ \text{MiB}$). (c) $h_f = 5.167\ \text{m}$.

## 2. Sparse matrices, condition number, and large linear systems

In [[Programming, data structures & engineering computing]] Section 7.3, dense Gaussian elimination solved $\mathbf{A}\mathbf{x} = \mathbf{b}$ in $O(n^3/3)$ operations and $O(n^2)$ memory. That works well for a $50$-node truss, but mechanical finite-element (FEA) and finite-difference (FDM) models routinely reach $n = 40{,}000$ to $1{,}000{,}000$ degrees of freedom. Storing a dense $40{,}000 \times 40{,}000$ double-precision matrix requires $12.8\ \text{GB}$ of RAM and $\approx 2.1 \times 10^{13}$ floating-point operations to factorize, even though each node in a 2D mesh couples only to its immediate neighbors *(Chapra Ch. 11; Kiusalaas Ch. 2, pp. 31-103)*.

### 2.1 Sparse matrix storage formats (COO, CSR, CSC)

A matrix is **sparse** when almost all of its entries are zero. Sparse formats store only the `nnz` nonzero values and their index coordinates *(Virtanen et al., 2020; Kiusalaas Ch. 2, pp. 31-103)*:

- **COO (Coordinate format):** stores three length-`nnz` arrays (`data`, `row`, `col`). Fast for assembling finite-element stiffness matrices element by element, where duplicate `(row, col)` entries are summed upon conversion.
- **CSR (Compressed Sparse Row):** compresses sorted row indices into a `row_ptr` array of length $n + 1$, alongside `data` (length `nnz`, `float64`) and `col_idx` (length `nnz`, `int32`). Fast for row slicing and sparse matrix-vector products $\mathbf{A}\mathbf{x}$ (`scipy.sparse.csr_matrix`).
- **CSC (Compressed Sparse Column):** compresses column pointers instead of row pointers; it is MATLAB's native `sparse()` format and the preferred input for direct sparse LU solvers (`scipy.sparse.linalg.spsolve` via SuperLU/UMFPACK) *(Virtanen et al., 2020; Gilat Ch. 4)*.

For `float64` values ($8\ \text{bytes}$) and 32-bit integer indices ($4\ \text{bytes}$), the exact RAM footprint of a CSR matrix of dimension $n \times n$ with `nnz` nonzeros is:

$$\text{Bytes}_{\text{CSR}} = 8\,\text{nnz} + 4\,\text{nnz} + 4(n + 1) = 12\,\text{nnz} + 4(n + 1)$$

> [!tip] Quick fact
> Assemble finite-element or finite-difference stiffness matrices in **COO** format (or MATLAB `sparse(i, j, v)`), then convert to **CSR** for matrix-vector products and iterative solvers, or **CSC** for direct sparse LU factorization *(Virtanen et al., 2020)*. Never build a sparse matrix by inserting entries one-by-one into an existing CSR/CSC matrix.

### 2.2 Matrix condition number and error amplification

Even when a linear system is nonsingular ($\det(\mathbf{A}) \ne 0$), tiny perturbations in sensor loads $\delta \mathbf{b}$ or floating-point rounding can cause large errors $\delta \mathbf{x}$ in the computed displacements or temperatures. The **condition number** $\kappa(\mathbf{A})$ measures that worst-case amplification *(Chapra Ch. 10; Kong Ch. 14)*:

> [!info] Matrix condition number
> For a nonsingular square matrix $\mathbf{A}$ under a matrix norm $\|\cdot\|$, the **condition number** is:
>
> $$\kappa(\mathbf{A}) = \|\mathbf{A}\|\,\|\mathbf{A}^{-1}\| \ge 1$$
>
> Under the 2-norm, $\kappa_2(\mathbf{A}) = \sigma_{\max}(\mathbf{A}) / \sigma_{\min}(\mathbf{A})$ (ratio of largest to smallest singular value; for symmetric positive-definite matrices, $\lambda_{\max}/\lambda_{\min}$). Under the infinity norm, $\|\mathbf{A}\|_\infty = \max_i \sum_j |a_{ij}|$ (maximum absolute row sum).
>
> *(Chapra Ch. 10; Kiusalaas Ch. 2, pp. 31-103)*

Perturbing the right-hand side $\mathbf{b}$ by $\delta \mathbf{b}$ bounds the relative solution error by *(Chapra Ch. 10)*:

$$\frac{\|\delta \mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(\mathbf{A})\,\frac{\|\delta \mathbf{b}\|}{\|\mathbf{b}\|}$$

In IEEE 754 `double` precision ($\epsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$, roughly $16$ decimal digits), solving a linear system with condition number $\kappa(\mathbf{A}) \approx 10^k$ can lose up to **$k$ significant decimal digits** of accuracy. In mechanical FEA, huge stiffness ratios (such as pairing a rigid penalty element $k_1 = 10^8\ \text{N/m}$ with a soft spring $k_2 = 10^2\ \text{N/m}$) or high-aspect-ratio slivers push $\kappa(\mathbf{A})$ up and corrupt stresses.

### 2.3 Choosing direct vs. iterative sparse solvers

- **Direct sparse solvers** (`scipy.sparse.linalg.spsolve`, MATLAB `A \ b` on sparse `A`): compute sparse LU or Cholesky factors. Exact to machine precision (modulo $\kappa(\mathbf{A})$), ideal for 1D/2D problems up to $n \approx 10^5$. In 3D meshes, factor **fill-in** (zeros turning into nonzeros during elimination) drives up memory.
- **Iterative Krylov solvers:** **Conjugate Gradient** (`scipy.sparse.linalg.cg`, MATLAB `pcg`) for symmetric positive-definite (SPD) stiffness and conduction matrices, and **GMRES** (`gmres`) for nonsymmetric CFD advection-diffusion matrices. They store only sparse $\mathbf{A}$ and a few vectors, and converge rapidly when paired with a **preconditioner** $\mathbf{M} \approx \mathbf{A}$ (such as Incomplete LU or Jacobi scaling) that lowers $\kappa(\mathbf{M}^{-1}\mathbf{A})$ *(Chapra Ch. 11; Virtanen et al., 2020)*.

![[spms-02-sparse-conditioning.webp|480]]
*(a) Sparsity pattern of a $10 \times 10$ 2D 5-point finite-difference Laplacian ($n = 100$, $\text{nnz} = 460$); (b) measured double-precision relative error versus condition number $\kappa_2(\mathbf{A})$ for Hilbert matrices compared with the $\epsilon_{\text{mach}}\,\kappa_2(\mathbf{A})$ bound. Computed in Python (Chapra Ch. 10, 11).*

> [!example] Worked Example 2. Sparse CSR memory savings and stiffness condition-number bound (Applied computing)
> (a) A 2D steady-state heat-conduction plate is discretized into a $200 \times 200$ interior grid ($n = 40{,}000$ unknown temperatures) using a 5-point finite-difference stencil (interior nodes have $5$ nonzeros per row, edge nodes have $4$, and the $4$ corner nodes have $3$). Compute the exact `nnz`, the dense `float64` RAM size, the CSR RAM size (`float64` values + `int32` indices), and the memory compression ratio.
> (b) A 2-DOF axial bar assembly has stiffness matrix $\mathbf{K} = \begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 \end{bmatrix}$ with $k_1 = 10^8\ \text{N/m}$ and $k_2 = 10^2\ \text{N/m}$. Compute the $\infty$-norm condition number $\kappa_\infty(\mathbf{K})$, estimate the maximum decimal digits lost in `double` precision, and find the worst-case relative error bound on $\mathbf{x}$ if load vector $\mathbf{b}$ has $0.01\%$ ($10^{-4}$) measurement uncertainty.
>
> **Basis:** CSR storage formula, 5-point 2D Laplacian stencil count, and $\infty$-norm condition number error bound *(Chapra Ch. 10; Kiusalaas Ch. 2, pp. 31-103)*.
>
> **Step 1. Part (a): Count exact `nnz` on the $200 \times 200$ grid**
> - Interior nodes: $198 \times 198 = 39{,}204$ nodes $\times 5 = 196{,}020$
> - Edge nodes (non-corner): $4 \times 198 = 792$ nodes $\times 4 = 3{,}168$
> - Corner nodes: $4 \times 3 = 12$
> $$\text{nnz} = 196{,}020 + 3{,}168 + 12 = 199{,}200$$
>
> **Step 2. Part (a): Compare dense vs. CSR memory**
> $$\text{Bytes}_{\text{dense}} = (40{,}000)^2 \times 8 = 1.280 \times 10^{10}\ \text{bytes} = 12.80\ \text{GB}\ (11.92\ \text{GiB})$$
> $$\text{Bytes}_{\text{CSR}} = 12(199{,}200) + 4(40{,}001) = 2{,}390{,}400 + 160{,}004 = 2{,}550{,}404\ \text{bytes} = 2.550\ \text{MB}\ (2.432\ \text{MiB})$$
> $$\text{Compression ratio} = \frac{1.280 \times 10^{10}}{2{,}550{,}404} = 5{,}018.8\times$$
>
> **Step 3. Part (b): Compute $\mathbf{K}^{-1}$ and $\kappa_\infty(\mathbf{K})$**
> $$\mathbf{K} = \begin{bmatrix} 10^8 + 10^2 & -10^2 \\ -10^2 & 10^2 \end{bmatrix}, \qquad \det(\mathbf{K}) = k_1 k_2 = 10^{10}$$
> $$\mathbf{K}^{-1} = \frac{1}{k_1 k_2}\begin{bmatrix} k_2 & k_2 \\ k_2 & k_1 + k_2 \end{bmatrix} = \begin{bmatrix} 10^{-8} & 10^{-8} \\ 10^{-8} & 10^{-2} + 10^{-8} \end{bmatrix}$$
> Maximum absolute row sums:
> $$\|\mathbf{K}\|_\infty = (10^8 + 10^2) + 10^2 = 1.000002 \times 10^8\ \text{N/m}$$
> $$\|\mathbf{K}^{-1}\|_\infty = 10^{-8} + (10^{-2} + 10^{-8}) = 1.000002 \times 10^{-2}\ \text{m/N}$$
> $$\kappa_\infty(\mathbf{K}) = (1.000002 \times 10^8)(1.000002 \times 10^{-2}) \approx 1.000 \times 10^6$$
>
> **Step 4. Part (b): Lost digits and relative error bound**
> - Estimated precision loss: $\log_{10}(10^6) = 6.0$ decimal digits (leaving $\approx 10$ reliable digits in `double`).
> - Worst-case amplification for $\|\delta \mathbf{b}\|/\|\mathbf{b}\| = 10^{-4}$:
> $$\frac{\|\delta \mathbf{x}\|_\infty}{\|\mathbf{x}\|_\infty} \le (1.0 \times 10^6)(10^{-4}) = 100$$
> (This upper bound warns that an unscaled perturbation aligned with the soft mode can be amplified up to $10^6\times$.)
>
> > [!success] Answer
> > (a) $\text{nnz} = 199{,}200$; dense RAM $= 12.80\ \text{GB}$ vs. CSR RAM $= 2.550\ \text{MB}$ ($5{,}019\times$ reduction). (b) $\kappa_\infty(\mathbf{K}) \approx 1.00 \times 10^6$ ($\approx 6$ digits lost; worst-case relative error bound $= 100$ for $10^{-4}$ input error).

## 3. ODE solvers, stiffness, and state-space simulation

Dynamic mechanical systems (vehicle suspensions, lumped-capacitance thermal networks, hydraulic accumulators, rotor dynamics) obey ordinary differential equations (ODEs). Standard library integrators in both SciPy (`scipy.integrate.solve_ivp`) and MATLAB (`ode45`, `ode15s`) accept only **first-order systems** in state-space form *(Kong Ch. 22; Chapra Ch. 25; Kiusalaas Ch. 7, pp. 246-292)*:

$$\frac{d\mathbf{y}}{dt} = \mathbf{f}(t, \mathbf{y}), \qquad \mathbf{y}(t_0) = \mathbf{y}_0$$

### 3.1 Reduction of order to state-space form

To convert a second-order mechanical oscillator $m\ddot{x} + c\dot{x} + kx = F(t)$ into first-order form, define the state vector $\mathbf{y} = [y_1,\ y_2]^T = [x,\ \dot{x}]^T$ *(Kong Ch. 22; Chapra Ch. 25)*:

$$\dot{y}_1 = y_2, \qquad \dot{y}_2 = \frac{1}{m}\big[F(t) - c\,y_2 - k\,y_1\big]$$

In Python, the right-hand side function has signature `def rhs(t, y): return [y[1], (F(t) - c*y[1] - k*y[0]) / m]`. In MATLAB, the identical function signature is `dydt = @(t, y) [y(2); (F(t) - c*y(2) - k*y(1)) / m]`. Notice that SciPy `solve_ivp` and MATLAB `ode45` both use `(t, y)` argument order (whereas the older legacy `scipy.integrate.odeint` used `(y, t)`).

### 3.2 Explicit stability limits, stiffness, and solver selection

For the scalar test equation $y' = \lambda y$ with $\text{Re}(\lambda) < 0$, **Forward Euler** updates $y_{n+1} = (1 + h\lambda)y_n$. The numerical solution remains bounded only if the amplification factor satisfies $|1 + h\lambda| \le 1$. For real negative $\lambda$, this imposes a strict **stability step-size limit** *(Chapra Ch. 26; Kong Ch. 22)*:

$$h \le \frac{2}{|\lambda|}$$

By contrast, **Backward Euler** ($y_{n+1} = y_n + h\lambda y_{n+1}$, giving $y_{n+1} = \frac{1}{1 - h\lambda} y_n$) satisfies $|1/(1 - h\lambda)| \le 1$ for every $\text{Re}(h\lambda) \le 0$: it is **A-stable** (unconditionally stable for decaying modes), at the cost of solving a linear or nonlinear algebraic system at every step *(Chapra Ch. 26)*.

> [!info] Stiff ODE system
> An ODE system is **stiff** when it contains widely separated time scales (eigenvalues $\lambda_i$ with $\text{Re}(\lambda_i) < 0$ such that the **stiffness ratio** $S = \max_i |\text{Re}(\lambda_i)| / \min_i |\text{Re}(\lambda_i)| \gg 1$).
>
> Even after the fast transient decays to zero, an explicit solver must keep its step size $h$ tiny enough to satisfy the stability bound of the fastest eigenvalue and wastes thousands of steps while tracking a slow response.
>
> *(Chapra Ch. 26; Kiusalaas Ch. 7, pp. 246-292)*

| Problem Class | SciPy (`solve_ivp` `method=`) | MATLAB Solver | Algorithm Family & Best Use |
|---|---|---|---|
| Non-stiff default | `'RK45'` | `ode45` | Explicit Dormand-Prince 5(4); first choice for smooth mechanical dynamics |
| Tight accuracy, non-stiff | `'DOP853'` | `ode89` / `ode113` | High-order explicit RK / Adams; orbital mechanics, long-duration waves |
| Moderately to highly stiff | `'BDF'` | `ode15s` | Implicit variable-order Backward Differentiation Formula; chemical kinetics, coupled thermal-fluid networks |
| High-accuracy stiff / DAE | `'Radau'` | `ode23s` | Implicit Runge-Kutta (Radau IIA) or Rosenbrock; stiff contact, electrical-mechanical switching |

*(Virtanen et al., 2020; Chapra Ch. 26; Gilat Ch. 10)*

> [!tip] Quick fact
> Always start an unfamiliar ODE simulation with `RK45` (`ode45`). If the solver stalls or takes an unexpectedly huge number of tiny steps on a smooth-looking curve, switch immediately to an implicit stiff solver (`BDF` or `Radau` in SciPy; `ode15s` in MATLAB) and tighten `rtol` and `atol` to verify convergence *(Virtanen et al., 2020; Chapra Ch. 26)*.

Both `solve_ivp` (`events=...`) and MATLAB (`odeset('Events', ...)`) support **event detection**: monitoring a scalar zero-crossing function $g(t, \mathbf{y}) = 0$ (such as a valve hitting its seat or a projectile hitting the ground) to locate the exact impact time via root-finding and optionally halt integration (`terminal = True`).

![[spms-03-stiff-ode-stability.webp|480]]
*(a) Absolute stability regions of Forward Euler and classical RK4 in the complex $h\lambda$-plane; (b) stiff decay ($y' = -1000y + 3000 - 2000e^{-t}$) showing Forward Euler oscillating violently at $h = 2.15\ \text{ms}$ while Backward Euler stays stable at $h = 2.5\ \text{ms}$. Computed in Python (Chapra Ch. 26).*

> [!example] Worked Example 3. Stiffness ratio and Forward Euler stability limit for a two-lump thermal system (Applied computing)
> A fast thermocouple bead ($T_1$, above ambient) attached to a heavy steel block ($T_2$, above ambient) obeys the linear coupled ODE system:
> $$\frac{d}{dt}\begin{bmatrix} T_1 \\ T_2 \end{bmatrix} = \begin{bmatrix} -1000 & 1000 \\ 0.5 & -1.5 \end{bmatrix}\begin{bmatrix} T_1 \\ T_2 \end{bmatrix}$$
> where time $t$ is in seconds.
> (a) Find the exact eigenvalues $\lambda_{\text{fast}}$ and $\lambda_{\text{slow}}$, the corresponding physical time constants $\tau = -1/\lambda$, and the stiffness ratio $S$.
> (b) Compute the maximum stable step size $h_{\max}$ for Forward Euler and the minimum number of steps required to simulate $t \in [0, 10\ \text{s}]$.
> (c) State which SciPy and MATLAB solvers should be used instead.
>
> **Basis:** Characteristic equation $\det(\mathbf{A} - \lambda \mathbf{I}) = 0$, stiffness ratio definition, and Forward Euler stability criterion $h \le 2/|\lambda_{\max}|$ *(Chapra Ch. 26; Kong Ch. 22)*.
>
> **Step 1. Part (a): Solve the characteristic polynomial**
> $$\det\begin{bmatrix} -1000 - \lambda & 1000 \\ 0.5 & -1.5 - \lambda \end{bmatrix} = (-1000 - \lambda)(-1.5 - \lambda) - 500 = \lambda^2 + 1001.5\lambda + 1000 = 0$$
> Using the quadratic formula:
> $$\lambda = \frac{-1001.5 \pm \sqrt{1001.5^2 - 4(1000)}}{2} = \frac{-1001.5 \pm \sqrt{999{,}002.25}}{2} = \frac{-1001.5 \pm 999.50100}{2}$$
> $$\lambda_{\text{fast}} = -1000.5005\ \text{s}^{-1}, \qquad \lambda_{\text{slow}} = -0.9995\ \text{s}^{-1}$$
>
> **Step 2. Part (a): Physical time constants and stiffness ratio**
> $$\tau_{\text{fast}} = \frac{-1}{-1000.5005\ \text{s}^{-1}} = 0.9995\ \text{ms}, \qquad \tau_{\text{slow}} = \frac{-1}{-0.9995\ \text{s}^{-1}} = 1.0005\ \text{s}$$
> $$S = \frac{|\lambda_{\text{fast}}|}{|\lambda_{\text{slow}}|} = \frac{1000.5005}{0.9995} = 1{,}001.0$$
>
> **Step 3. Part (b): Forward Euler step limit and minimum step count over $10\ \text{s}$**
> $$h_{\max} = \frac{2}{|\lambda_{\text{fast}}|} = \frac{2}{1000.5005\ \text{s}^{-1}} = 0.001999\ \text{s} = 1.999\ \text{ms}$$
> $$N_{\min} = \left\lceil \frac{10\ \text{s}}{0.001999\ \text{s}} \right\rceil = 5{,}003\ \text{steps}$$
> (Even after $5\ \text{ms}$, when the fast mode $e^{-1000.5 t}$ has vanished below $0.7\%$, Forward Euler is still forced to crawl at $h < 2\ \text{ms}$ for the remaining $9.995\ \text{s}$.)
>
> **Step 4. Part (c): Recommended production solvers**
> Use an implicit A-stable/stiff solver: `scipy.integrate.solve_ivp(..., method='BDF')` (or `'Radau'`) in Python, or `ode15s` (or `ode23s`) in MATLAB.
>
> > [!success] Answer
> > (a) $\lambda_{\text{fast}} = -1000.50\ \text{s}^{-1}$ ($\tau_{\text{fast}} = 1.00\ \text{ms}$), $\lambda_{\text{slow}} = -0.9995\ \text{s}^{-1}$ ($\tau_{\text{slow}} = 1.00\ \text{s}$), stiffness ratio $S = 1{,}001$. (b) $h_{\max} = 1.999\ \text{ms}$; at least $5{,}003$ steps for $10\ \text{s}$. (c) SciPy `BDF`/`Radau` or MATLAB `ode15s`/`ode23s`.

## 4. Root-finding, nonlinear systems, and engineering optimization

Scalar bisection and Newton-Raphson from [[Programming, data structures & engineering computing]] Section 7.2 handle single equations $f(x) = 0$. Real mechanical design tasks require two upgrades: solving coupled **nonlinear equation systems** $\mathbf{F}(\mathbf{x}) = \mathbf{0}$ (such as Hardy Cross pipe networks or chemical equilibrium) and **constrained optimization** (minimizing component mass or power cost subject to stress, deflection, and geometric limits) *(Chapra Ch. 6; Kiusalaas Ch. 4, 10, pp. 145-182, 374-406)*.

### 4.1 Bracketed hybrid root-finding and multivariable Newton-Raphson

For a 1D transcendental equation such as the Colebrook-White pipe friction formula, production codes rarely use pure bisection (too slow) or pure Newton-Raphson (can diverge without a good derivative). Instead, **Brent's method** (`scipy.optimize.brentq` / MATLAB `fzero`) combines guaranteed sign-change bracketing with superlinear inverse quadratic interpolation *(Virtanen et al., 2020; Kiusalaas Ch. 4, pp. 145-182)*.

For a coupled system of $n$ nonlinear equations $\mathbf{F}(\mathbf{x}) = [F_1(\mathbf{x}), \dots, F_n(\mathbf{x})]^T = \mathbf{0}$, **multivariable Newton-Raphson** linearizes $\mathbf{F}$ around $\mathbf{x}_k$ using the $n \times n$ **Jacobian matrix** $J_{ij} = \partial F_i / \partial x_j$ *(Chapra Ch. 6; Kiusalaas Ch. 4, pp. 145-182)*:

$$\mathbf{J}(\mathbf{x}_k)\,\Delta \mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k), \qquad \mathbf{x}_{k+1} = \mathbf{x}_k + \Delta \mathbf{x}_k$$

Notice that the update solves a linear system for $\Delta \mathbf{x}_k$ rather than inverting $\mathbf{J}$ explicitly. In SciPy, `scipy.optimize.root(F, x0, method='hybr')` (Powell's hybrid method) and MATLAB `fsolve(F, x0)` approximate $\mathbf{J}$ by finite differences unless an analytical Jacobian is supplied.

### 4.2 Constrained engineering optimization and variable scaling

A standard constrained nonlinear design optimization problem has the canonical form *(Kiusalaas Ch. 10, pp. 374-406; Virtanen et al., 2020)*:

$$\min_{\mathbf{x}} f(\mathbf{x}) \quad \text{subject to} \quad g_i(\mathbf{x}) \le 0, \quad h_j(\mathbf{x}) = 0, \quad \mathbf{x}_L \le \mathbf{x} \le \mathbf{x}_U$$

- **Local gradient-based solvers** (`scipy.optimize.minimize(..., method='SLSQP')` or `'trust-constr'`; MATLAB `fmincon`): converge rapidly on smooth objectives by satisfying the **Karush-Kuhn-Tucker (KKT)** optimality conditions (at a constrained minimum, the objective gradient $-\nabla f$ lies inside the cone of active constraint gradients $\sum \mu_i \nabla g_i$).
- **Global derivative-free solvers** (`scipy.optimize.differential_evolution`; MATLAB `ga`, `particleswarm`): search noisy, discontinuous, or multi-modal landscapes (such as discrete gear-tooth counts or CFD black-box objectives) at higher function-evaluation cost.

> [!tip] Quick fact
> **Variable and constraint scaling** is the single most common fix for a failing `SLSQP` or `fmincon` run. Normalize design variables to $O(1)$ (for example, shaft radius in millimeters or ratio $r_i / r_o \in [0, 1]$ instead of meters $\sim 10^{-2}$) and normalize stress constraints as $\tau / \tau_{\text{allow}} - 1 \le 0$ instead of $\tau - \tau_{\text{allow}} \le 0$ (which sits at $\sim 10^8\ \text{Pa}$) *(Kiusalaas Ch. 10, pp. 374-406)*.

![[spms-04-optimization-contours.webp|480]]
*(a) Objective area contours, feasible design region, and constrained minimum for a torque-loaded hollow circular shaft; (b) convergence rate of Bisection versus Newton-Raphson on the Colebrook-White friction factor equation ($e/D = 0.001$, $\text{Re} = 10^5$). Computed in Python (Chapra Ch. 6; Kiusalaas Ch. 10).*

> [!example] Worked Example 4. Multivariable Newton-Raphson step and constrained hollow-shaft sizing (Applied computing)
> (a) Perform one iteration of **multivariable Newton-Raphson** starting at $\mathbf{x}_0 = [2.0,\ 2.0]^T$ for the coupled nonlinear system:
> $$F_1(x, y) = x^2 + y^2 - 10 = 0, \qquad F_2(x, y) = x^2 - y - 4 = 0$$
> (b) A hollow steel shaft transmits torque $T = 4{,}000\ \text{N}\cdot\text{m}$ with allowable shear stress $\tau_{\text{allow}} = 80\ \text{MPa}$, maximum outer radius $r_o \le 45\ \text{mm}$, and minimum wall thickness $t = r_o - r_i \ge 4\ \text{mm}$. Minimize the cross-sectional area $A = \pi(r_o^2 - r_i^2)$ and identify which constraints are active at the optimum.
>
> **Basis:** Multivariable Newton-Raphson Jacobian update and torsion shear stress $\tau = T r_o / J$ with $J = \frac{\pi}{2}(r_o^4 - r_i^4)$ *(Chapra Ch. 6; Kiusalaas Ch. 4, 10, pp. 145-182, 374-406)*.
>
> **Step 1. Part (a): Evaluate $\mathbf{F}(\mathbf{x}_0)$ and the Jacobian $\mathbf{J}(\mathbf{x}_0)$ at $(2.0, 2.0)$**
> $$\mathbf{F}(2, 2) = \begin{bmatrix} 2^2 + 2^2 - 10 \\ 2^2 - 2 - 4 \end{bmatrix} = \begin{bmatrix} -2 \\ -2 \end{bmatrix}$$
> $$\mathbf{J}(x, y) = \begin{bmatrix} \frac{\partial F_1}{\partial x} & \frac{\partial F_1}{\partial y} \\ \frac{\partial F_2}{\partial x} & \frac{\partial F_2}{\partial y} \end{bmatrix} = \begin{bmatrix} 2x & 2y \\ 2x & -1 \end{bmatrix} \implies \mathbf{J}(2, 2) = \begin{bmatrix} 4 & 4 \\ 4 & -1 \end{bmatrix}$$
>
> **Step 2. Part (a): Solve $\mathbf{J}(\mathbf{x}_0)\,\Delta \mathbf{x}_0 = -\mathbf{F}(\mathbf{x}_0)$**
> $$\begin{bmatrix} 4 & 4 \\ 4 & -1 \end{bmatrix}\begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix} = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$$
> Subtracting row 2 from row 1 gives $5\Delta y = 0 \implies \Delta y = 0$, and $4\Delta x = 2 \implies \Delta x = 0.5$.
> $$\mathbf{x}_1 = \begin{bmatrix} 2.0 \\ 2.0 \end{bmatrix} + \begin{bmatrix} 0.5 \\ 0.0 \end{bmatrix} = \begin{bmatrix} 2.5 \\ 2.0 \end{bmatrix}$$
> (The exact root near $(2, 2)$ is $[\sqrt{6},\ 2.0]^T = [2.4495,\ 2.0]^T$; residual norm dropped from $2.83$ to $0.35$ in one step.)
>
> **Step 3. Part (b): Identify active constraints and solve for minimum area**
> Pushing material outward maximizes polar moment $J$ per unit area $A$, so the outer radius hits its upper bound $r_o^* = 45.00\ \text{mm} = 0.045\ \text{m}$. Checking the wall-thickness limit $r_i = 41\ \text{mm}$ ($t = 4\ \text{mm}$) gives $\tau = 89.89\ \text{MPa} > 80\ \text{MPa}$ (infeasible). Therefore, the shear-stress constraint is **active** ($\tau = 80\ \text{MPa}$) while the wall-thickness constraint is inactive ($t > 4\ \text{mm}$):
> $$J_{\text{req}} = \frac{T r_o}{\tau_{\text{allow}}} = \frac{(4{,}000\ \text{N}\cdot\text{m})(0.045\ \text{m})}{80 \times 10^6\ \text{N/m}^2} = 2.250 \times 10^{-6}\ \text{m}^4$$
> $$\frac{\pi}{2}(r_o^4 - r_i^4) = 2.250 \times 10^{-6} \implies r_i^* = \left[(0.045)^4 - \frac{2(2.250 \times 10^{-6})}{\pi}\right]^{1/4} = 0.04042\ \text{m} = 40.42\ \text{mm}$$
> $$t^* = 45.00 - 40.42 = 4.58\ \text{mm} \ge 4\ \text{mm}, \qquad A^* = \pi(45.00^2 - 40.42^2) = 1{,}230.0\ \text{mm}^2$$
>
> > [!success] Answer
> > (a) $\mathbf{x}_1 = [2.5,\ 2.0]^T$. (b) Optimum at $r_o^* = 45.00\ \text{mm}$, $r_i^* = 40.42\ \text{mm}$ ($t^* = 4.58\ \text{mm}$), $A^* = 1{,}230.0\ \text{mm}^2$; active constraints are $r_o = 45\ \text{mm}$ and $\tau = 80\ \text{MPa}$.

## 5. Signal processing, FFT, and engineering data pipelines

Mechanical test rigs record discrete time series from accelerometers, pressure transducers, strain gauges, and thermocouples. Turning raw sensor CSV or binary logs into fault frequencies and clean waveforms relies on structured tabular loaders (`pandas.read_csv` in Python; `readtable`/`timetable` in MATLAB) followed by spectral analysis (`scipy.fft` / `fft`) and digital filtering (`scipy.signal` / Signal Processing Toolbox) *(Kong Ch. 11, 24)*.

### 5.1 Sampling, Nyquist frequency, aliasing, and FFT resolution

Sampling a continuous signal $x(t)$ at uniform sampling rate $f_s = 1 / \Delta t$ ($\text{Hz}$) over $N$ samples (total record duration $T = N / f_s$) obeys three fundamental limits *(Kong Ch. 24; Chapra Ch. 19)*:

- **Nyquist-Shannon sampling theorem:** a signal with maximum frequency content $f_{\max}$ can be reconstructed without frequency folding only if $f_s > 2 f_{\max}$. The **Nyquist frequency** is $f_{\text{Nyq}} = f_s / 2$.
- **Aliasing:** any frequency component $f > f_{\text{Nyq}}$ that is not removed by an **analog anti-aliasing low-pass filter** before the ADC folds back into $[0, f_{\text{Nyq}}]$ at the apparent frequency:

$$f_{\text{alias}} = \left|f - k f_s\right|, \qquad k = \operatorname{round}\!\left(\frac{f}{f_s}\right)$$

- **Frequency resolution:** the Fast Fourier Transform (FFT) computes the Discrete Fourier Transform in $O(N \log_2 N)$ operations instead of $O(N^2)$ and places frequency bins at spacing *(Kong Ch. 24)*:

$$\Delta f = \frac{f_s}{N} = \frac{1}{T}$$

This leads to a direct practical consequence: **frequency resolution $\Delta f$ depends only on total recording duration $T$, not on sampling rate $f_s$**. Sampling faster raises the Nyquist ceiling $f_{\text{Nyq}}$, whereas recording longer sharpens $\Delta f$.

> [!tip] Quick fact
> **Zero-padding** an FFT array (appending zeros to increase $N$) interpolates smoother points along the spectrum curve, but it **never** improves true frequency resolution $\Delta f = 1/T$. Only a longer physical measurement duration $T$ separates closely spaced vibration peaks *(Kong Ch. 24)*.

### 5.2 Spectral leakage, windowing, and zero-phase filtering

The FFT assumes the finite $N$-sample record repeats periodically forever. When a signal tone does not complete an exact integer number of cycles inside duration $T$, the jump at the record boundary smears energy across neighboring bins (**spectral leakage**). Multiplying the time record by a smooth taper such as a **Hann window** $w[n] = 0.5\big(1 - \cos(2\pi n / (N - 1))\big)$ drives the endpoints smoothly to zero and suppresses leakage sidelobes by more than $30\ \text{dB}$ *(Kong Ch. 24)*.

To remove high-frequency sensor noise from a mechanical time trace without shifting peak arrival times (phase distortion), engineers apply a **zero-phase digital filter** (`scipy.signal.filtfilt(b, a, x)` in Python; `filtfilt(b, a, x)` in MATLAB). Filtering the signal once forward and once backward cancels phase lag completely while doubling the effective filter order (for example, a 4th-order Butterworth design becomes an 8th-order zero-phase magnitude response).

![[spms-05-fft-aliasing-window.webp|480]]
*(a) Single-sided FFT amplitude spectrum of a two-tone signal ($18.5\ \text{Hz}$ and $52.0\ \text{Hz}$, $f_s = 200\ \text{Hz}$) showing spectral leakage suppression with a Hann window; (b) aliasing of a $90\ \text{Hz}$ sine wave sampled at $f_s = 100\ \text{Hz}$ into an apparent $10\ \text{Hz}$ wave. Computed in Python (Kong Ch. 24).*

> [!example] Worked Example 5. Vibration DAQ sampling rate, aliasing fold-back, and FFT bin resolution (Applied computing)
> An accelerometer mounted on a centrifugal pump bearing is sampled at $f_s = 200\ \text{Hz}$ for $N = 1{,}000$ samples. The shaft rotates at $1{,}800\ \text{rpm}$ ($30\ \text{Hz}$), and an un-filtered high-frequency bearing-cage harmonic sits at $f_{\text{true}} = 145\ \text{Hz}$.
> (a) Compute the Nyquist frequency $f_{\text{Nyq}}$, the record duration $T$, and the FFT frequency bin spacing $\Delta f$.
> (b) Determine the apparent aliased frequency $f_{\text{alias}}$ at which the $145\ \text{Hz}$ harmonic appears in the FFT spectrum.
> (c) If the analyst must separate two gear-mesh sidebands spaced $0.5\ \text{Hz}$ apart without changing $f_s = 200\ \text{Hz}$, find the minimum recording duration $T_{\min}$ and minimum sample count $N_{\min}$.
>
> **Basis:** Nyquist-Shannon theorem, aliasing fold-back relation, and FFT bin resolution $\Delta f = f_s / N = 1/T$ *(Kong Ch. 24)*.
>
> **Step 1. Part (a): Nyquist frequency, duration, and frequency resolution**
> $$f_{\text{Nyq}} = \frac{f_s}{2} = \frac{200\ \text{Hz}}{2} = 100.0\ \text{Hz}$$
> $$T = \frac{N}{f_s} = \frac{1{,}000}{200\ \text{Hz}} = 5.0\ \text{s}, \qquad \Delta f = \frac{f_s}{N} = \frac{200\ \text{Hz}}{1{,}000} = 0.20\ \text{Hz}$$
>
> **Step 2. Part (b): Aliased frequency of the $145\ \text{Hz}$ harmonic**
> Since $145\ \text{Hz} > f_{\text{Nyq}} = 100\ \text{Hz}$, compute the nearest integer multiple $k = \operatorname{round}(145 / 200) = \operatorname{round}(0.725) = 1$:
> $$f_{\text{alias}} = |145\ \text{Hz} - 1(200\ \text{Hz})| = |-55\ \text{Hz}| = 55.0\ \text{Hz}$$
> (Without an analog anti-aliasing filter below $100\ \text{Hz}$, the $145\ \text{Hz}$ fault impersonates a false $55\ \text{Hz}$ peak.)
>
> **Step 3. Part (c): Minimum duration and samples for $\Delta f \le 0.5\ \text{Hz}$**
> $$\Delta f = \frac{1}{T_{\min}} \le 0.5\ \text{Hz} \implies T_{\min} = \frac{1}{0.5\ \text{Hz}} = 2.0\ \text{s}$$
> $$N_{\min} = f_s T_{\min} = (200\ \text{Hz})(2.0\ \text{s}) = 400\ \text{samples}$$
>
> > [!success] Answer
> > (a) $f_{\text{Nyq}} = 100\ \text{Hz}$, $T = 5.0\ \text{s}$, $\Delta f = 0.20\ \text{Hz}$. (b) $f_{\text{alias}} = 55.0\ \text{Hz}$. (c) $T_{\min} = 2.0\ \text{s}$ ($N_{\min} = 400$ samples).

## 6. Engineering simulation workflows: parameter sweeps, block diagrams, and reproducibility

Single interactive scripts break down as soon as a design study runs 500 thermal-structural cases, shares results across a team, or needs to be audited six months later. Production engineering computing follows a strict separation of concerns *(Kong Ch. 10, 11, 13)*:

1. **Configuration files (`JSON` / `YAML`):** store all physical constants, boundary conditions, solver tolerances, and random seeds outside source code.
2. **Pure physics and solver core:** stateless functions that accept a parameter dictionary/struct and return numerical arrays without hidden global state.
3. **Parallel batch execution:** independent parameter-sweep cases (embarrassingly parallel workloads) run across CPU cores via `multiprocessing` / `joblib.Parallel` in Python or `parfor` in MATLAB *(Kong Ch. 13)*.
4. **Binary data archiving:** large multi-run arrays save to **HDF5** (`.h5` / MATLAB `-v7.3` `.mat`) or **Parquet** rather than plain CSV, preserving exact IEEE 754 `float64` precision, metadata units, and $5\times$ to $10\times$ smaller file sizes *(Kong Ch. 11)*.
5. **Version control and environments:** pin package versions (`requirements.txt` or `environment.yml`) and log the **Git commit SHA** alongside every saved simulation output so any plot can be regenerated identically.

### 6.1 Causal block-diagram vs. acausal physical-network modeling

When simulating multi-domain systems (motor + gearbox + centrifugal pump + hydraulic valve), engineers choose between two modeling paradigms:

- **Causal (signal-flow) modeling** (MATLAB **Simulink**, Python state-space ODE scripts): each block computes explicit outputs from inputs using directed arrows (for example, force $\to$ acceleration $\to$ velocity $\to$ position). Rearranging boundary conditions requires rewiring the algebra manually.
- **Acausal (physical-network) modeling** (**Simscape**, **Modelica**): components connect via bidirectional energy ports carrying effort/flow pairs (torque & angular velocity, pressure & volumetric flow rate, voltage & current). The compiler assembles the conservation laws automatically into a differential-algebraic equation (DAE) system and solves it symbolically and numerically.

### 6.2 Monte Carlo uncertainty propagation and convergence rate

When manufacturing tolerances or material properties are random variables, **Monte Carlo simulation** draws $N$ independent parameter sets using a seeded pseudorandom generator (`np.random.default_rng(42)` in Python; `rng(42)` in MATLAB) and runs the deterministic model on each sample *(Kong Ch. 11; ASME V&V 20-2009)*. By the Central Limit Theorem, the **standard error of the sample mean** decays as:

$$\text{SE}(\bar{Y}) = \frac{\sigma_Y}{\sqrt{N}}$$

> [!tip] Quick fact
> Because Monte Carlo standard error scales as $1/\sqrt{N}$, cutting sampling uncertainty in half requires **$4\times$ as many simulations**, and cutting it by a factor of $4$ requires **$16\times$ as many simulations**. Always fix a deterministic RNG seed (`default_rng(seed)` / `rng(seed)`) so stochastic studies remain reproducible *(ASME V&V 20-2009)*.

![[spms-06-simulation-workflow.webp|480]]
*(a) Five-stage reproducible engineering simulation pipeline separating configuration, solver core, verification, and versioned archiving; (b) seeded Monte Carlo clearance histogram ($N = 10{,}000$) overlaid with the analytical normal density for a shaft-in-bore assembly. Computed in Python.*

> [!example] Worked Example 6. Monte Carlo tolerance stack-up and sample-size scaling (Applied computing)
> A precision bearing housing bore has diameter $D \sim \mathcal{N}(50.025,\ 0.008^2)\ \text{mm}$ and the mating shaft has diameter $d \sim \mathcal{N}(49.995,\ 0.006^2)\ \text{mm}$, manufactured independently. Clearance is $c = D - d$.
> (a) Compute the exact mean clearance $\mu_c$, standard deviation $\sigma_c$, and exact probability of interference ($c < 0$).
> (b) Compute the Monte Carlo standard error of the mean $\text{SE}(\bar{c})$ for $N_1 = 10{,}000$ trials.
> (c) How many total Monte Carlo trials $N_2$ are required to reduce $\text{SE}(\bar{c})$ by a factor of $4$?
>
> **Basis:** Independent normal linear combination ($\mu_{D-d} = \mu_D - \mu_d$, $\sigma_{D-d} = \sqrt{\sigma_D^2 + \sigma_d^2}$) and Monte Carlo standard error $\text{SE} = \sigma / \sqrt{N}$ *(ASME V&V 20-2009)*.
>
> **Step 1. Part (a): Analytical mean, standard deviation, and interference probability**
> $$\mu_c = 50.025 - 49.995 = 0.0300\ \text{mm} = 30.0\ \mu\text{m}$$
> $$\sigma_c = \sqrt{(0.008\ \text{mm})^2 + (0.006\ \text{mm})^2} = \sqrt{6.4 \times 10^{-5} + 3.6 \times 10^{-5}} = 0.0100\ \text{mm} = 10.0\ \mu\text{m}$$
> Standard normal score at $c = 0$:
> $$z = \frac{0 - 0.0300}{0.0100} = -3.00 \implies P(c < 0) = \Phi(-3.00) = 0.001350 = 0.135\%$$
>
> **Step 2. Part (b): Standard error of the mean at $N_1 = 10{,}000$**
> $$\text{SE}(\bar{c}) = \frac{\sigma_c}{\sqrt{N_1}} = \frac{0.0100\ \text{mm}}{\sqrt{10{,}000}} = \frac{0.0100\ \text{mm}}{100} = 1.00 \times 10^{-4}\ \text{mm} = 0.100\ \mu\text{m}$$
>
> **Step 3. Part (c): Required sample count $N_2$ for a $4\times$ reduction in standard error**
> Since $\text{SE} \propto N^{-1/2}$, reducing $\text{SE}$ by a factor $k = 4$ requires $k^2 = 16$ times as many trials:
> $$N_2 = 4^2 \times N_1 = 16 \times 10{,}000 = 160{,}000\ \text{trials}$$
>
> > [!success] Answer
> > (a) $\mu_c = 0.0300\ \text{mm}$, $\sigma_c = 0.0100\ \text{mm}$, $P(c < 0) = 0.135\%$. (b) $\text{SE}(\bar{c}) = 0.000100\ \text{mm}$ ($0.100\ \mu\text{m}$). (c) $N_2 = 160{,}000$ trials.

## 7. Verification, validation, and uncertainty quantification (ASME V&V 10 & V&V 20)

A colorful FEA stress contour or CFD velocity streamline proves nothing on its own: a buggy code or a coarse mesh produces smooth, plausible-looking wrong numbers. Mechanical engineering standards **ASME V&V 10-2006** (computational solid mechanics) and **ASME V&V 20-2009** (CFD and heat transfer) establish a strict two-stage credibility framework *(ASME V&V 10-2006; ASME V&V 20-2009)*:

> [!info] Verification vs. Validation (ASME V&V 10 & V&V 20)
> - **Verification** ("solving the equations right"): confirms that the computational code accurately solves the chosen mathematical model. It splits into **code verification** (checking source code against exact analytical benchmarks or the Method of Manufactured Solutions) and **solution verification** (quantifying discretization, time-step, and iterative errors on the specific engineering mesh).
> - **Validation** ("solving the right equations"): quantifies the degree to which the verified model represents physical reality for its intended engineering use by comparing simulation output $S$ against independent experimental data $D$.
>
> *(ASME V&V 10-2006; ASME V&V 20-2009)*

Verification must **always precede validation**: comparing an unverified coarse-mesh calculation against test data can hide a large discretization error behind a compensating modeling error (getting the right answer for the wrong reason).

### 7.1 Richardson extrapolation and Roache's Grid Convergence Index (GCI)

To quantify discretization error systematically (solution verification), run the simulation on three systematically refined grids with uniform refinement ratio $r = h_3 / h_2 = h_2 / h_1 > 1$ (typically $r \ge 1.3$, ideally $r = 2.0$), producing fine, medium, and coarse scalar solutions $f_1$, $f_2$, and $f_3$ *(ASME V&V 20-2009, Sec. 2)*:

1. **Observed order of accuracy $p$** (for monotone convergence where $(f_3 - f_2)/(f_2 - f_1) > 0$):

$$p = \frac{\ln\!\left(\left|\dfrac{f_3 - f_2}{f_2 - f_1}\right|\right)}{\ln r}$$

2. **Richardson extrapolated continuum value** ($h \to 0$):

$$f_{\text{ext}} = f_1 + \frac{f_1 - f_2}{r^p - 1}$$

3. **Fine-grid Grid Convergence Index ($\text{GCI}_{21}$)** with safety factor $F_s = 1.25$ for three or more grids ($F_s = 3.0$ if only two grids are available):

$$\text{GCI}_{21} = \frac{F_s\,|e_{21}|}{r^p - 1} \times 100\%, \qquad e_{21} = \frac{f_1 - f_2}{f_1}$$

4. **Asymptotic range check:** if all three grids lie in the asymptotic convergence regime, the ratio $\text{GCI}_{32} / (r^p\,\text{GCI}_{21}) \approx 1.0$ *(ASME V&V 20-2009)*.

### 7.2 Validation comparison error and uncertainty

In **ASME V&V 20-2009**, validation compares the **comparison error** $E = S - D$ against the combined **validation uncertainty** $U_{\text{val}}$ built from numerical uncertainty $U_{\text{num}}$ (from GCI), input-parameter uncertainty $U_{\text{input}}$ (propagated from material/boundary tolerances), and experimental measurement uncertainty $U_D$ *(ASME V&V 20-2009, Sec. 7)*:

$$E = S - D, \qquad U_{\text{val}} = \sqrt{U_{\text{num}}^2 + U_{\text{input}}^2 + U_D^2}$$

If $|E| \le U_{\text{val}}$, the modeling error lies within the combined noise floor of numerics, inputs, and experiment, so the simulation is consistent with the validation test at that uncertainty level. If $|E| \gg U_{\text{val}}$, a real modeling discrepancy exists and the physical assumptions (such as turbulence closure, friction law, or boundary rigidity) must be improved.

> [!tip] Quick fact
> In **ASME V&V 20-2009**, use safety factor **$F_s = 1.25$** for GCI when verifying across **three or more grids** with observed order $p$, and **$F_s = 3.0$** when only **two grids** are used with the formal theoretical order *(ASME V&V 20-2009)*.

![[spms-07-vv-grid-convergence.webp|480]]
*(a) ASME V&V 10 / V&V 20 framework separating Verification (mathematical vs. computational model) from Validation (computational model vs. physical experiment); (b) three-grid mesh convergence plot showing the Richardson extrapolation limit $f_{\text{ext}}$ and fine-grid GCI band against test data $D$. Computed in Python (ASME V&V 20-2009).*

> [!example] Worked Example 7. Three-grid Richardson extrapolation, GCI, and ASME V&V 20 validation check (Applied computing)
> A 2D finite-element simulation predicts the tip deflection of a bracket on three uniformly refined meshes ($r = 2.0$):
> - Coarse mesh ($h_3 = 4.0\ \text{mm}$): $f_3 = 12.680\ \text{mm}$
> - Medium mesh ($h_2 = 2.0\ \text{mm}$): $f_2 = 12.170\ \text{mm}$
> - Fine mesh ($h_1 = 1.0\ \text{mm}$): $f_1 = 12.040\ \text{mm}$
>
> (a) Compute the observed order of accuracy $p$ and the Richardson extrapolated deflection $f_{\text{ext}}$.
> (b) Compute $\text{GCI}_{21}$ and $\text{GCI}_{32}$ ($F_s = 1.25$), verify whether the grids lie in the asymptotic range, and express the fine-grid numerical uncertainty $U_{\text{num}}$ in millimeters.
> (c) Laboratory testing measures $D = 11.950\ \text{mm}$ with experimental uncertainty $U_D = 0.080\ \text{mm}$ and propagated input uncertainty $U_{\text{input}} = 0.050\ \text{mm}$. Compute $E$ and $U_{\text{val}}$ and state the validation conclusion.
>
> **Basis:** Three-grid Richardson extrapolation, Roache's GCI ($F_s = 1.25$), and ASME V&V 20 validation comparison *(ASME V&V 20-2009, Sec. 2, 7)*.
>
> **Step 1. Part (a): Observed order of accuracy $p$ and Richardson extrapolation**
> $$\varepsilon_{32} = f_3 - f_2 = 12.680 - 12.170 = 0.510\ \text{mm}, \qquad \varepsilon_{21} = f_2 - f_1 = 12.170 - 12.040 = 0.130\ \text{mm}$$
> $$p = \frac{\ln(|0.510 / 0.130|)}{\ln(2.0)} = \frac{\ln(3.92308)}{0.69315} = 1.9720$$
> (Close to the theoretical second-order value $p = 2$.)
> $$r^p = 2.0^{1.9720} = 3.9231$$
> $$f_{\text{ext}} = f_1 + \frac{f_1 - f_2}{r^p - 1} = 12.040 + \frac{12.040 - 12.170}{3.9231 - 1} = 12.040 - 0.0445 = 11.9955\ \text{mm}$$
>
> **Step 2. Part (b): Fine and medium GCI, asymptotic check, and $U_{\text{num}}$**
> Relative differences:
> $$|e_{21}| = \left|\frac{12.040 - 12.170}{12.040}\right| = 0.010797 \ (1.080\%), \qquad |e_{32}| = \left|\frac{12.170 - 12.680}{12.170}\right| = 0.041906 \ (4.191\%)$$
> $$\text{GCI}_{21} = \frac{1.25 \times 1.0797\%}{3.9231 - 1} = 0.4617\%, \qquad \text{GCI}_{32} = \frac{1.25 \times 4.1906\%}{3.9231 - 1} = 1.7920\%$$
> Asymptotic range ratio:
> $$\frac{\text{GCI}_{32}}{r^p\,\text{GCI}_{21}} = \frac{1.7920\%}{(3.9231)(0.4617\%)} = 0.9893 \approx 1.0 \quad (\text{in asymptotic range})$$
> Fine-grid absolute numerical uncertainty:
> $$U_{\text{num}} = (0.004617)(12.040\ \text{mm}) = 0.0556\ \text{mm}$$
>
> **Step 3. Part (c): Validation comparison error $E$ and combined uncertainty $U_{\text{val}}$**
> $$E = S - D = f_1 - D = 12.040 - 11.950 = +0.0900\ \text{mm}$$
> $$U_{\text{val}} = \sqrt{U_{\text{num}}^2 + U_{\text{input}}^2 + U_D^2} = \sqrt{(0.0556)^2 + (0.0500)^2 + (0.0800)^2} = \sqrt{0.011991} = 0.1095\ \text{mm}$$
> Because $|E| = 0.0900\ \text{mm} \le U_{\text{val}} = 0.1095\ \text{mm}$, the simulation is consistent with the experimental measurement within the combined validation uncertainty band.
>
> > [!success] Answer
> > (a) $p = 1.972$, $f_{\text{ext}} = 11.996\ \text{mm}$. (b) $\text{GCI}_{21} = 0.462\%$, $\text{GCI}_{32} = 1.792\%$, asymptotic ratio $= 0.989 \approx 1$ (confirmed), $U_{\text{num}} = 0.0556\ \text{mm}$. (c) $E = +0.0900\ \text{mm}$, $U_{\text{val}} = 0.1095\ \text{mm}$; since $|E| \le U_{\text{val}}$, the simulation passes validation at this uncertainty level.

## 8. Self-checks

> [!question]- 1. In NumPy, you execute `a = np.array([10.0, 20.0, 30.0, 40.0])`, `b = a[1:3]`, and `b[0] = 99.0`. What is `a` afterward, and how does MATLAB behave on the equivalent slice `b = a(2:3); b(1) = 99;`?
> > [!success]- Answer
> > In NumPy, `a[1:3]` returns a **view** sharing the same memory buffer, so `a` becomes `[10.0, 99.0, 30.0, 40.0]`. In MATLAB, slices follow **copy-on-write** value semantics, so modifying `b(1)` triggers a private copy and leaves `a` unchanged as `[10, 20, 30, 40]`.

> [!question]- 2. Why should you avoid `np.linalg.inv(A) @ b` (or MATLAB `inv(A) * b`) when solving $\mathbf{A}\mathbf{x} = \mathbf{b}$ for a sparse finite-element stiffness matrix?
> > [!success]- Answer
> > First, the inverse of a sparse matrix is generally **completely dense** and destroys memory savings ($O(n^2)$ RAM instead of $O(\text{nnz})$). Second, forming $\mathbf{A}^{-1}$ explicitly performs roughly $3\times$ more floating-point operations and introduces greater round-off error than direct sparse LU/Cholesky factorization (`spsolve(A, b)` or `A \ b`).

> [!question]- 3. An ODE system has eigenvalues $\lambda_1 = -2\ \text{s}^{-1}$ and $\lambda_2 = -500\ \text{s}^{-1}$. What is its stiffness ratio, and what is the maximum stable Forward Euler step size $h_{\max}$?
> > [!success]- Answer
> > Stiffness ratio $S = |-500| / |-2| = 250$. Forward Euler stability is governed by the largest-magnitude eigenvalue: $h_{\max} = 2 / |-500\ \text{s}^{-1}| = 0.004\ \text{s} = 4.0\ \text{ms}$.

> [!question]- 4. A mechanical optimization script using `scipy.optimize.minimize(..., method='SLSQP')` fails to converge when the variables are shaft diameter $d \in [0.02, 0.08]\ \text{m}$ and stress constraint $\sigma(d) - 250 \times 10^6 \le 0\ \text{Pa}$. What is the primary numerical cause and fix?
> > [!success]- Answer
> > Severe **poor scaling**: design variables are $O(10^{-2})$ while constraint residuals and finite-difference gradients are $O(10^8)$ and produces an ill-conditioned Hessian/KKT system. Normalize variables to $O(1)$ (e.g., $d_{\text{mm}} / 50$) and normalize constraints to $\sigma / \sigma_{\text{allow}} - 1 \le 0$.

> [!question]- 5. A pressure sensor records $N = 500$ samples at $f_s = 100\ \text{Hz}$. Will zero-padding the array to $N = 4{,}096$ samples let the FFT distinguish a $20.0\ \text{Hz}$ tone from a $20.1\ \text{Hz}$ tone?
> > [!success]- Answer
> > No. True frequency resolution is fixed by physical recording duration $T = N / f_s = 500 / 100 = 5.0\ \text{s}$ so $\Delta f = 1/T = 0.20\ \text{Hz}$. Zero-padding only interpolates points between bins; resolving a $0.1\ \text{Hz}$ spacing requires recording for at least $T = 1 / 0.1 = 10.0\ \text{s}$ ($1{,}000$ physical samples).

> [!question]- 6. In a Monte Carlo stress-life fatigue study, $N = 2{,}500$ runs give a mean life standard error of $\pm 400$ cycles. How many total runs are needed to tighten the standard error to $\pm 100$ cycles?
> > [!success]- Answer
> > Cutting the standard error by a factor of $400 / 100 = 4$ requires $4^2 = 16$ times as many trials: $N_{\text{new}} = 16 \times 2{,}500 = 40{,}000$ runs.

> [!question]- 7. A CFD analyst runs a single coarse mesh ($h = 5\ \text{mm}$) and matches experimental pressure drop within $0.5\%$, then declares the turbulence model validated. What ASME V&V 20 principle was violated?
> > [!success]- Answer
> > **Solution verification must precede validation.** Without a multi-grid convergence study (GCI), the analyst cannot know $U_{\text{num}}$; a large discretization error on the coarse mesh may simply be canceling a large turbulence-modeling error.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Vectorized array broadcasting and memory sizing
- **Spot it:** 2D parameter sweep, NumPy/MATLAB array shapes `(m, 1)` and `(1, n)`, `float64` memory footprint, or view vs. copy behavior.
- **3-Minute Steps:**
  1. Align operand shapes from the **rightmost** dimension; match equal sizes or stretch size `1`.
  2. Multiply total output elements by element byte size ($8\ \text{bytes}$ for `float64`/`double`, $4\ \text{bytes}$ for `float32`/`int32`).
  3. Divide by $10^6$ for MB or $2^{20} = 1{,}048{,}576$ for MiB.
- **Traps & conventions:** subtracting `(n, 1)` from `(n,)` in NumPy creates an `(n, n)` outer matrix; NumPy `*` is element-wise (`@` is matrix multiply), opposite to MATLAB (`.*` vs. `*`).
- **Sanity check:** $10^6$ `float64` values always occupy exactly $8\ \text{MB}$ ($7.63\ \text{MiB}$).

### Pattern 2: Sparse CSR memory and condition-number error bounds
- **Spot it:** $n \times n$ mesh matrix with `nnz` nonzeros, or stiffness matrix $\mathbf{K}$ with condition number $\kappa(\mathbf{K})$.
- **3-Minute Steps:**
  1. CSR memory: $\text{Bytes}_{\text{CSR}} = 12\,\text{nnz} + 4(n + 1)$ (`float64` + `int32`).
  2. Compute $\|\mathbf{A}\|_\infty$ (max absolute row sum) and $\|\mathbf{A}^{-1}\|_\infty$, then $\kappa_\infty(\mathbf{A}) = \|\mathbf{A}\|_\infty \|\mathbf{A}^{-1}\|_\infty$.
  3. Lost decimal digits $\approx \log_{10}\kappa(\mathbf{A})$; relative error bound $= \kappa(\mathbf{A}) \cdot (\|\delta \mathbf{b}\|/\|\mathbf{b}\|)$.
- **Traps & conventions:** forgetting that dense storage scales as $8n^2$; using $\kappa_2 = \lambda_{\max}/\lambda_{\min}$ on a nonsymmetric matrix (use singular values $\sigma_{\max}/\sigma_{\min}$ instead).
- **Sanity check:** $\kappa(\mathbf{A}) \ge 1$ always; an identity or orthogonal matrix has $\kappa_2 = 1$.

### Pattern 3: ODE state-space reduction and explicit stability limit
- **Spot it:** second-order mechanical ODE, coupled eigenvalues $\lambda_i$, stiffness ratio $S$, or Forward Euler max step $h_{\max}$.
- **3-Minute Steps:**
  1. Set $y_1 = x$, $y_2 = \dot{x}$ to write $\dot{\mathbf{y}} = \mathbf{f}(t, \mathbf{y})$.
  2. Compute eigenvalues $\lambda_i$ of $\mathbf{A}$; stiffness ratio $S = \max|\text{Re}(\lambda_i)| / \min|\text{Re}(\lambda_i)|$.
  3. Forward Euler stability limit for real negative $\lambda$: $h_{\max} = 2 / |\lambda_{\text{fast}}|$.
- **Traps & conventions:** using the *slow* eigenvalue instead of the *fast* (largest magnitude) eigenvalue to compute $h_{\max}$; reversing `(t, y)` argument order in `solve_ivp`.
- **Sanity check:** if $|\lambda_{\text{fast}}| = 1000\ \text{s}^{-1}$, $h_{\max} = 2\ \text{ms}$ and simulating $1\ \text{s}$ takes at least $500$ explicit steps.

### Pattern 4: Nyquist frequency, aliasing, and FFT bin width
- **Spot it:** sampling rate $f_s$, sample count $N$, record duration $T$, or frequency component $f > f_s/2$.
- **3-Minute Steps:**
  1. Compute $f_{\text{Nyq}} = f_s / 2$, duration $T = N / f_s$, and bin spacing $\Delta f = f_s / N = 1/T$.
  2. If $f > f_{\text{Nyq}}$, find $k = \operatorname{round}(f / f_s)$ and compute $f_{\text{alias}} = |f - k f_s|$.
  3. To resolve spacing $\Delta f_{\text{req}}$, set $T_{\min} = 1 / \Delta f_{\text{req}}$ and $N_{\min} = f_s T_{\min}$.
- **Traps & conventions:** confusing $f_s$ with $f_{\text{Nyq}}$; assuming higher $f_s$ or zero-padding sharpens $\Delta f$ without lengthening $T$.
- **Sanity check:** $f_{\text{alias}}$ must always land inside $[0,\ f_s / 2]$.

### Pattern 5: Three-grid Richardson extrapolation and GCI (ASME V&V 20)
- **Spot it:** three mesh levels $f_3, f_2, f_1$ with refinement ratio $r = h_3/h_2 = h_2/h_1$, GCI, or validation error $E = S - D$.
- **3-Minute Steps:**
  1. Observed order $p = \ln(|(f_3 - f_2)/(f_2 - f_1)|) / \ln r$.
  2. Extrapolated value $f_{\text{ext}} = f_1 + (f_1 - f_2)/(r^p - 1)$ and $\text{GCI}_{21} = F_s |e_{21}| / (r^p - 1)$ with $F_s = 1.25$.
  3. Validation: $E = S - D$, $U_{\text{val}} = \sqrt{U_{\text{num}}^2 + U_{\text{input}}^2 + U_D^2}$; check $|E| \le U_{\text{val}}$.
- **Traps & conventions:** swapping $f_1$ (fine) and $f_3$ (coarse); using $F_s = 3.0$ on a three-grid study (or $F_s = 1.25$ on a two-grid study).
- **Sanity check:** for $r = 2$ and second-order convergence ($p \approx 2$), $|f_3 - f_2|$ is roughly $4\times$ larger than $|f_2 - f_1|$, and $\text{GCI}_{32} / (r^p\,\text{GCI}_{21}) \approx 1$.

## Appendix A. Formula sheet

### Vectorization, sparse storage, and matrix conditioning

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Dense `float64` matrix RAM | $\text{Bytes}_{\text{dense}} = 8\,m n$ | $m \times n$ matrix; $8\ \text{bytes}$ per `float64` |
| CSR sparse matrix RAM | $\text{Bytes}_{\text{CSR}} = 12\,\text{nnz} + 4(n + 1)$ | `nnz` nonzeros (`float64` + `int32` indices), $n$ rows |
| Matrix condition number | $\kappa(\mathbf{A}) = \|\mathbf{A}\|\,\|\mathbf{A}^{-1}\|$ | Dimensionless ($\ge 1$); $\kappa_2 = \sigma_{\max}/\sigma_{\min}$ |
| Linear system error bound | $\dfrac{\|\delta \mathbf{x}\|}{\|\mathbf{x}\|} \le \kappa(\mathbf{A})\,\dfrac{\|\delta \mathbf{b}\|}{\|\mathbf{b}\|}$ | Precision loss $\approx \log_{10}\kappa(\mathbf{A})$ decimal digits |

### ODE stability, nonlinear systems, and signal processing

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Stiffness ratio | $S = \dfrac{\max_i |\text{Re}(\lambda_i)|}{\min_i |\text{Re}(\lambda_i)|}$ | Eigenvalues $\lambda_i$ with $\text{Re}(\lambda_i) < 0$ |
| Forward Euler stability limit | $|1 + h\lambda| \le 1 \implies h \le \dfrac{2}{|\lambda_{\text{fast}}|}$ | Real $\lambda_{\text{fast}} < 0$; time step $h$ ($\text{s}$) |
| Multivariable Newton-Raphson | $\mathbf{J}(\mathbf{x}_k)\,\Delta \mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k), \quad \mathbf{x}_{k+1} = \mathbf{x}_k + \Delta \mathbf{x}_k$ | $J_{ij} = \partial F_i / \partial x_j$ |
| Nyquist frequency & FFT bin width | $f_{\text{Nyq}} = \dfrac{f_s}{2}, \qquad \Delta f = \dfrac{f_s}{N} = \dfrac{1}{T}$ | $f_s$ ($\text{Hz}$), $N$ samples, duration $T$ ($\text{s}$) |
| Aliased frequency | $f_{\text{alias}} = \left|f - \operatorname{round}(f / f_s)\,f_s\right|$ | Lies in $[0,\ f_s / 2]$ ($\text{Hz}$) |

### Monte Carlo uncertainty and ASME V&V 20

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Monte Carlo standard error | $\text{SE}(\bar{Y}) = \dfrac{\sigma_Y}{\sqrt{N}}$ | Sample size $N$; scales as $N^{-1/2}$ |
| Observed order of accuracy | $p = \dfrac{\ln\!\left(|(f_3 - f_2)/(f_2 - f_1)|\right)}{\ln r}$ | Uniform grid refinement ratio $r = h_3/h_2 = h_2/h_1 > 1$ |
| Richardson extrapolated value | $f_{\text{ext}} = f_1 + \dfrac{f_1 - f_2}{r^p - 1}$ | $f_1$ = fine mesh, $f_2$ = medium mesh |
| Fine-grid GCI | $\text{GCI}_{21} = \dfrac{F_s\,|e_{21}|}{r^p - 1} \times 100\%, \quad e_{21} = \dfrac{f_1 - f_2}{f_1}$ | $F_s = 1.25$ ($\ge 3$ grids) or $3.0$ ($2$ grids) |
| Validation error & uncertainty | $E = S - D, \qquad U_{\text{val}} = \sqrt{U_{\text{num}}^2 + U_{\text{input}}^2 + U_D^2}$ | Consistent with test data when $|E| \le U_{\text{val}}$ |

## Appendix B. Board traps

1. **NumPy `*` vs. MATLAB `*`:** In NumPy, `A * B` is element-wise and `A @ B` is matrix multiplication. In MATLAB, `A * B` is matrix multiplication and `A .* B` is element-wise.
2. **NumPy slice views mutating source arrays:** Basic slicing in NumPy (`b = a[1:5]`) shares memory with `a`; use `.copy()` whenever the slice will be edited independently.
3. **Accidental broadcasting outer products:** Combining a `(n, 1)` column vector with a 1D `(n,)` array in NumPy broadcasts to an `(n, n)` matrix without raising an error and can exhaust RAM.
4. **Inverting sparse matrices explicitly:** Calling `inv(A) * b` turns a sparse FEA stiffness matrix into a dense matrix and multiplies both RAM and round-off error.
5. **Running `RK45` / `ode45` on stiff ODEs:** Explicit solvers hit the $h \le 2/|\lambda_{\text{fast}}|$ wall and stall; switch to `BDF`/`Radau` (SciPy) or `ode15s`/`ode23s` (MATLAB).
6. **Swapping `(t, y)` argument order in Python ODEs:** `scipy.integrate.solve_ivp` expects `rhs(t, y)` (matching MATLAB `ode45`), whereas legacy `odeint` expected `rhs(y, t)`.
7. **Unscaled optimization variables and constraints:** Mixing meter-scale geometry ($10^{-2}$) with Pascal-scale stress ($10^8$) ruins finite-difference Jacobians in `SLSQP` and `fmincon`.
8. **Believing zero-padding improves FFT resolution:** True frequency resolution $\Delta f = 1/T$ depends only on physical sampling duration $T$, never on appended zeros.
9. **Omitting analog anti-aliasing filters before the ADC:** Once a frequency above $f_s / 2$ aliases into the baseband, no digital post-filter can separate it from genuine low-frequency vibration.
10. **Expecting Monte Carlo error to halve when $N$ doubles:** Standard error decays as $1/\sqrt{N}$, so halving uncertainty requires $4\times$ the sample count.
11. **Validating on an unverified mesh:** Skipping GCI solution verification allows mesh error and modeling error to cancel by coincidence.
12. **Mixing up grid indices in GCI:** Always label $h_1 < h_2 < h_3$ ($f_1$ finest, $f_3$ coarsest) and use $F_s = 1.25$ for three-grid studies ($F_s = 3.0$ for two-grid studies).

## Appendix C. Source index

### Reference mapping

| Reference | Chapters / Scope | Pack Sections |
|---|---|---|
| Kong, Siauw, & Bayen, *Python Programming and Numerical Methods* (1st ed., 2021) | Ch. 1–2 (Python/NumPy basics), Ch. 8 (Complexity), Ch. 10–13 (Debugging, HDF5/CSV, Plotting, Parallelism), Ch. 14 (Linear systems), Ch. 19 (Roots), Ch. 22–23 (ODE IVP/BVP), Ch. 24 (FFT) | Sections 1, 2, 3, 5, 6 |
| Gilat, *MATLAB: An Introduction with Applications* (6th ed., 2017) | Ch. 2–3 (Arrays, element-wise ops), Ch. 4 (Linear systems, sparse), Ch. 6–7 (Control flow, functions), Ch. 9–10 (ODE solvers, optimization) | Sections 1, 2, 3, 4 |
| Chapra & Canale, *Numerical Methods for Engineers* (8th ed., 2021) | Ch. 3 (Round-off), Ch. 6 (Multivariable Newton-Raphson), Ch. 9–11 (Condition number, sparse & iterative solvers), Ch. 19 (Fourier analysis), Ch. 25–26 (ODEs, stiffness, implicit methods) | Sections 2, 3, 4, 5 |
| Kiusalaas, *Numerical Methods in Engineering with Python 3* (2013) | Ch. 1 (pp. 1–30, Python/NumPy views), Ch. 2 (pp. 31–103, Linear & sparse systems), Ch. 4 (pp. 145–182, Roots), Ch. 7 (pp. 246–292, IVPs), Ch. 10 (pp. 374–406, Optimization) | Sections 1, 2, 3, 4 |
| ASME V&V 10-2006 / V&V 10.1-2012 & ASME V&V 20-2009 | Code verification, solution verification (Sec. 2 GCI / Richardson extrapolation), validation comparison & uncertainty propagation (Sec. 7) | Sections 6, 7 |
| Harris et al., *Array programming with NumPy* (Nature 585, 2020) & Virtanen et al., *SciPy 1.0* (Nature Methods 17, 2020) | NumPy ndarray memory model, broadcasting, BLAS/LAPACK vectorization, `scipy.sparse`, `scipy.integrate.solve_ivp`, `scipy.optimize`, `scipy.signal` | Sections 1, 2, 3, 4, 5 |

### Figure manifest (`Images/`)

| Figure | File | Section | Basis |
|---|---|---|---|
| Figure 1 | `spms-01-vectorization-broadcasting.webp` | Section 1 | Python scalar loop vs. vectorized NumPy benchmark and `(4, 1) + (1, 3)` broadcasting schematic (Harris et al., 2020; Kong Ch. 2) |
| Figure 2 | `spms-02-sparse-conditioning.webp` | Section 2 | 2D 5-point Laplacian sparsity spy plot ($n = 100$) and Hilbert matrix relative error vs. $\kappa_2(\mathbf{A})$ (Chapra Ch. 10, 11) |
| Figure 3 | `spms-03-stiff-ode-stability.webp` | Section 3 | Forward Euler vs. RK4 complex stability regions and stiff ODE explicit blow-up vs. Backward Euler stability (Chapra Ch. 26) |
| Figure 4 | `spms-04-optimization-contours.webp` | Section 4 | Hollow-shaft constrained optimization contours/feasible region and Colebrook-White Bisection vs. Newton-Raphson convergence (Chapra Ch. 6; Kiusalaas Ch. 10) |
| Figure 5 | `spms-05-fft-aliasing-window.webp` | Section 5 | Single-sided FFT Hann vs. rectangular leakage spectrum and $90\ \text{Hz}$ signal aliased at $f_s = 100\ \text{Hz}$ (Kong Ch. 24) |
| Figure 6 | `spms-06-simulation-workflow.webp` | Section 6 | Five-stage reproducible simulation pipeline and seeded Monte Carlo shaft-bore clearance distribution ($N = 10{,}000$) (Kong Ch. 11; ASME V&V 20-2009) |
| Figure 7 | `spms-07-vv-grid-convergence.webp` | Section 7 | ASME V&V 10/20 credibility diagram and three-grid Richardson extrapolation / GCI mesh convergence curve (ASME V&V 20-2009) |
