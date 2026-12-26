---
type: drill-set
generated: drill_to_md
drill: amath-advanced-math-matrices-vectors-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Advanced math- matrices, vectors & complex numbers"
companion: "[[Advanced math- matrices, vectors & complex numbers - Reviewer]]"
tags:
  - drill
---
# Advanced math- matrices, vectors & complex numbers - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Advanced math- matrices, vectors & complex numbers - Reviewer]].

## Formulas from memory

> [!question]- AM1F1. Determinant scaling, product, transpose, and inverse identities for $n \times n$ matrices $A$ and $B$
> $$\det(kA) = k^n \det(A), \qquad \det(AB) = \det(A)\det(B), \qquad \det(A^T) = \det(A), \qquad \det(A^{-1}) = \frac{1}{\det(A)}$$ Scaling a single row or column by $k$ multiplies $\det(A)$ by $k$ (not $k^n$).

> [!question]- AM1F2. Cofactor $C_{ij}$, classical adjoint $\operatorname{adj}(A)$, general inverse $A^{-1}$, and the $2 \times 2$ inverse shortcut
> $$C_{ij} = (-1)^{i+j} M_{ij}, \qquad \operatorname{adj}(A) = C^T, \qquad A^{-1} = \frac{1}{\det(A)}\operatorname{adj}(A)$$ For $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ with $ad - bc \neq 0$: $$A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

> [!question]- AM1F3. Pivotal element condensation (Chio's method) for an $n \times n$ determinant about pivot $a_{pq}$, and Cramer's rule
> $$\det(A) = \frac{(-1)^{p+q}}{a_{pq}^{n-2}} \det\left[a_{pq}a_{ij} - a_{iq}a_{pj}\right]_{i \neq p,\, j \neq q}$$ For $A\mathbf{x} = \mathbf{b}$ with $\det(A) \neq 0$, Cramer's rule gives $x_k = \det(A_k)/\det(A)$ where column $k$ of $A$ is replaced by $\mathbf{b}$.

> [!question]- AM1F4. Characteristic equation for eigenvalues, $2 \times 2$ trace-determinant form, and eigenvalue sum/product checks
> $$\det(A - \lambda I) = 0, \qquad \lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = 0 \text{ (for } 2 \times 2\text{)}$$ For any $n \times n$ matrix: $\sum_{i=1}^{n} \lambda_i = \operatorname{tr}(A)$ and $\prod_{i=1}^{n} \lambda_i = \det(A)$.

> [!question]- AM1F5. Diagonalization $A = PDP^{-1}$, matrix power $A^k$, and orthogonal diagonalization of a real symmetric matrix
> $$A = P D P^{-1}, \qquad A^k = P D^k P^{-1}$$ where columns of $P$ are $n$ linearly independent eigenvectors and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. For real symmetric $A^T = A$: $A = Q \Lambda Q^T$ with $Q^T Q = I$.

> [!question]- AM1F6. 3D dot product, angle $\theta$ between vectors, scalar projection $\operatorname{comp}_{\mathbf{B}}(\mathbf{A})$, and vector projection $\operatorname{proj}_{\mathbf{B}}(\mathbf{A})$
> $$\mathbf{A}\cdot\mathbf{B} = a_1 b_1 + a_2 b_2 + a_3 b_3 = |\mathbf{A}||\mathbf{B}|\cos\theta, \qquad \cos\theta = \frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{A}||\mathbf{B}|}$$ $$\operatorname{comp}_{\mathbf{B}}(\mathbf{A}) = \frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|}, \qquad \operatorname{proj}_{\mathbf{B}}(\mathbf{A}) = \left(\frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}$$

> [!question]- AM1F7. 3D cross product, scalar triple product (parallelepiped volume), and vector triple product (BAC-CAB rule)
> $$\mathbf{A}\times\mathbf{B} = (a_2 b_3 - a_3 b_2)\mathbf{i} - (a_1 b_3 - a_3 b_1)\mathbf{j} + (a_1 b_2 - a_2 b_1)\mathbf{k}, \qquad |\mathbf{A}\times\mathbf{B}| = |\mathbf{A}||\mathbf{B}|\sin\theta$$ $$V = |\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})|, \qquad \mathbf{A}\times(\mathbf{B}\times\mathbf{C}) = \mathbf{B}(\mathbf{A}\cdot\mathbf{C}) - \mathbf{C}(\mathbf{A}\cdot\mathbf{B})$$

> [!question]- AM1F8. Cartesian gradient, directional derivative, divergence, curl, Laplacian, and Fundamental Theorem for Line Integrals
> $$\nabla f = f_x\mathbf{i} + f_y\mathbf{j} + f_z\mathbf{k}, \quad D_{\hat{\mathbf{u}} }f = \nabla f \cdot \hat{\mathbf{u}}, \quad \nabla\cdot\mathbf{F} = P_x + Q_y + R_z, \quad \nabla^2 f = f_{xx} + f_{yy} + f_{zz}$$ $$\nabla\times\mathbf{F} = (R_y - Q_z)\mathbf{i} - (R_x - P_z)\mathbf{j} + (Q_x - P_y)\mathbf{k}, \qquad \int_C \nabla\phi\cdot d\mathbf{r} = \phi(B) - \phi(A)$$

> [!question]- AM1F9. Complex number forms, De Moivre's theorem for $z^n$, and the $n$ distinct $n$-th roots $z^{1/n}$
> $$z = x + iy = r(\cos\theta + i\sin\theta) = r\angle\theta = r e^{i\theta}, \qquad z^n = r^n\angle(n\theta)$$ $$w_k = r^{1/n}\angle\left(\frac{\theta + 360^\circ k}{n}\right), \quad k = 0, 1, \dots, n - 1$$

> [!question]- AM1F10. Complex logarithm $\operatorname{Ln} z$, complex power $z^c$, and complex trigonometric expansions $\sin(x+iy)$ and $\cos(x+iy)$
> $$\operatorname{Ln} z = \ln r + i\operatorname{Arg} z \quad (-\pi < \operatorname{Arg} z \le \pi), \qquad z^c = e^{c\operatorname{Ln} z}$$ $$\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y, \qquad \cos(x + iy) = \cos x\cosh y - i\sin x\sinh y$$ with $x$ and $\operatorname{Arg} z$ in radians.

> [!question]- AM1F11. Cauchy-Riemann equations, Cauchy's Integral Formula (for derivatives), and Cauchy's Residue Theorem
> $$u_x = v_y, \qquad u_y = -v_x$$ $$\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}f^{(n)}(z_0), \qquad \oint_C f(z)\,dz = 2\pi i \sum_{j=1}^{k} \operatorname{Res}(f, z_j)$$ for positively oriented $C$ enclosing $z_0$ (or isolated singularities $z_j$).

> [!question]- AM1F12. Hyperbolic definitions, inverse hyperbolic logarithms, Gamma recursion/values, and Beta-Gamma identities
> $$\sinh x = \frac{e^x - e^{-x}}{2}, \quad \cosh x = \frac{e^x + e^{-x}}{2}, \quad \operatorname{arcsinh} x = \ln\left(x + \sqrt{x^2 + 1}\right), \quad \operatorname{arccosh} x = \ln\left(x + \sqrt{x^2 - 1}\right)$$ $$\Gamma(n+1) = n\Gamma(n) = n!, \quad \Gamma(1/2) = \sqrt{\pi}, \quad B(m, n) = \int_0^1 x^{m-1}(1-x)^{n-1}\,dx = 2\int_0^{\pi/2} \sin^{2m-1}\theta\cos^{2n-1}\theta\,d\theta = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$$


## Problems with fresh numbers

### AM1P1

Consider the $3 \times 3$ matrix $A = \begin{pmatrix} 2 & 5 & 0 \\ 2 & 3 & 8 \\ 0 & 6 & 5 \end{pmatrix}$.

> [!question]- Part 1. Find the determinant $\det(A)$.
> **Hint**
>
> Expand along row 1: $\det(A) = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - 0)$.
>
> **Work**
>
> $C_{11} = (3)(5) - (8)(6) = -33$, $C_{12} = -(2)(5) = -10$, so $\det(A) = (2)(-33) + (5)(-10) = -116$.
>
> **Answer:** $det(A) = -116.0$

> [!question]- Part 2. Find the $(2, 1)$ entry of the classical adjoint $\operatorname{adj}(A)$ and the $(1, 1)$ entry of the inverse $A^{-1}$.
> **Hint**
>
> $\operatorname{adj}(A) = C^T$, so $(\operatorname{adj}(A))_{21} = C_{12}$ and $(A^{-1})_{11} = C_{11}/\det(A)$.
>
> **Work**
>
> $(\operatorname{adj}(A))_{21} = C_{12} = -10$; $(A^{-1})_{11} = \frac{C_{11}}{\det(A)} = \frac{ -33 }{ -116 } = 0.2845$.
>
> **Answer:** $adj(A)_21 = -10.00$; $(A^-1)_11 = 0.2845$

### AM1P2

Consider the $2 \times 2$ matrix $A = \begin{pmatrix} -1 & 1 \\ 2 & 6 \end{pmatrix}$.

> [!question]- Part 1. Find the trace $\operatorname{tr}(A)$ and determinant $\det(A)$.
> **Hint**
>
> $\operatorname{tr}(A) = a + d$ and $\det(A) = ad - bc$.
>
> **Work**
>
> $\operatorname{tr}(A) = -1 + (6) = 5$; $\det(A) = (-1)(6) - (1)(2) = -8$.
>
> **Answer:** $tr(A) = 5.000$; $det(A) = -8.000$

> [!question]- Part 2. Find the larger eigenvalue $\lambda_1$ and smaller eigenvalue $\lambda_2$ of $A$.
> **Hint**
>
> Solve $\lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = 0$ with the quadratic formula.
>
> **Work**
>
> $\Delta = (5)^2 - 4(-8) = 57$; $\lambda_{1,2} = \frac{ 5 \pm \sqrt{ 57 }}{2} \implies \lambda_1 = 6.275,\; \lambda_2 = -1.275$.
>
> **Answer:** $lambda_1 = 6.275$; $lambda_2 = -1.275$

### AM1P3

Given the 3D vectors $\mathbf{A} = 5\mathbf{i} + 5\mathbf{j} + 4\mathbf{k}$, $\mathbf{B} = -4\mathbf{i} + 3\mathbf{j} + -2\mathbf{k}$, and $\mathbf{C} = 4\mathbf{i} + 4\mathbf{k}$.

> [!question]- Part 1. Find the dot product $\mathbf{A}\cdot\mathbf{B}$ and the angle $\theta$ between $\mathbf{A}$ and $\mathbf{B}$ in degrees.
> **Hint**
>
> $\mathbf{A}\cdot\mathbf{B} = a_1 b_1 + a_2 b_2 + a_3 b_3$ and $\theta = \arccos(\frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{A}||\mathbf{B}|})$.
>
> **Work**
>
> $\mathbf{A}\cdot\mathbf{B} = (5)(-4) + (5)(3) + (4)(-2) = -13$; $|\mathbf{A}| = 8.1240$, $|\mathbf{B}| = 5.3852$; $\theta = \arccos(-0.2971) = 107.29^\circ$.
>
> **Answer:** $A.B = -13.00$; $theta = 107.29$ deg

> [!question]- Part 2. Find the scalar projection $\operatorname{comp}_{\mathbf{B}}(\mathbf{A})$ and the volume $V$ of the parallelepiped spanned by $\mathbf{A}$, $\mathbf{B}$, and $\mathbf{C}$.
> **Hint**
>
> $\operatorname{comp}_{\mathbf{B}}(\mathbf{A}) = (\mathbf{A}\cdot\mathbf{B})/|\mathbf{B}|$ and $V = |\mathbf{C}\cdot(\mathbf{A}\times\mathbf{B})|$.
>
> **Work**
>
> $\operatorname{comp}_{\mathbf{B}}(\mathbf{A}) = -13/5.3852 = -2.414$; $\mathbf{A}\times\mathbf{B} = \langle -22, -6, 35 \rangle$, so $V = |(4)(-22) + (4)(35)| = 52$.
>
> **Answer:** $comp_B(A) = -2.414$; $V = 52.00$ units^3

### AM1P4

Let $f(x, y, z) = 2x^2 y + 3y z^3$ and the conservative vector field $\mathbf{F}(x, y, z) = (2\cdot 2xy + 3z^3)\mathbf{i} + (2x^2)\mathbf{j} + (3\cdot 3xz^2)\mathbf{k}$, evaluated at $P(2, -2, 2)$ with direction vector $\mathbf{v} = 1\mathbf{i} + (1)\mathbf{j} + 3\mathbf{k}$.

> [!question]- Part 1. Find the directional derivative $D_{\hat{\mathbf{u}} }f(P)$ in the direction of $\mathbf{v}$.
> **Hint**
>
> Compute $\nabla f(P) = \langle 2k_1 x_0 y_0,\; k_1 x_0^2 + k_2 z_0^3,\; 3k_2 y_0 z_0^2 \rangle$ and dot with $\hat{\mathbf{u}} = \mathbf{v}/|\mathbf{v}|$.
>
> **Work**
>
> $\nabla f(P) = \langle -16, 32, -72 \rangle$, $|\mathbf{v}| = 3.3166$, so $D_{\hat{\mathbf{u}} }f(P) = \frac{(-16)(1) + (32)(1) + (-72)(3)}{ 3.3166 } = -60.302$.
>
> **Answer:** $D_u f(P) = -60.302$

> [!question]- Part 2. Find the divergence $\nabla\cdot\mathbf{F}$ at $P$ and the work $W = \int_C \mathbf{F}\cdot d\mathbf{r}$ along any smooth path from $(0, 0, 0)$ to $P$.
> **Hint**
>
> $\nabla\cdot\mathbf{F} = 2k_1 y + 6k_2 xz$, and potential $\phi(x, y, z) = k_1 x^2 y + k_2 x z^3$ gives $W = \phi(P) - \phi(0, 0, 0)$.
>
> **Work**
>
> $\nabla\cdot\mathbf{F}(P) = 2(2)(-2) + 6(3)(2)(2) = 64$; $W = (2)(2)^2(-2) + (3)(2)(2)^3 = 32$.
>
> **Answer:** $div F(P) = 64.00$; $W = 32.00$

### AM1P5

Let $q = \frac{ 6 + 5.0i}{ 5 + 3i}$ and $w = (2 - 2i)^{ 6 }$.

> [!question]- Part 1. Rationalize $q$ to find its real part $\operatorname{Re}(q)$ and imaginary part $\operatorname{Im}(q)$.
> **Hint**
>
> Multiply numerator and denominator by the conjugate $5 - 3i$ so the denominator is $c^2 + d^2$.
>
> **Work**
>
> $c^2 + d^2 = 34$; $\operatorname{Re}(q) = \frac{(6)(5) + (5.0)(3)}{ 34 } = 1.324$, $\operatorname{Im}(q) = \frac{(5.0)(5) - (6)(3)}{ 34 } = 0.206$.
>
> **Answer:** $Re(q) = 1.324$; $Im(q) = 0.2059$

> [!question]- Part 2. Using De Moivre's theorem, find the modulus $|w|$, real part $\operatorname{Re}(w)$, and imaginary part $\operatorname{Im}(w)$.
> **Hint**
>
> For $p - q_i i$ in Quadrant IV, $r = \sqrt{p^2 + q_i^2}$ and $\theta = \arctan(-q_i/p)$; then $w = r^n[\cos(n\theta) + i\sin(n\theta)]$.
>
> **Work**
>
> $r = 2.8284$, $\theta = -0.7854\text{ rad}$; $|w| = r^{ 6 } = 512.00$, $\operatorname{Re}(w) = -0.00$, $\operatorname{Im}(w) = 512.00$.
>
> **Answer:** $|w| = 512.00$; $Re(w) = -0.00000000$; $Im(w) = 512.00$

### AM1P6

Use the standard principal branch $-\pi < \operatorname{Arg} z \le \pi$ and radian measure throughout.

> [!question]- Part 1. Find the real and imaginary parts of the principal logarithm $\operatorname{Ln}(2.5 - 1.5i)$.
> **Hint**
>
> $\operatorname{Ln}(a - bi) = \ln\sqrt{a^2 + b^2} - i\arctan(b/a)$ in radians (Quadrant IV).
>
> **Work**
>
> $r = \sqrt{ 2.5^2 + 1.5^2} = 2.9155$; $\operatorname{Re} = \ln(2.9155) = 1.0700$, $\operatorname{Im} = -\arctan(1.5/2.5) = -0.5404\text{ rad}$.
>
> **Answer:** $Re(Ln z) = 1.0700$; $Im(Ln z) = -0.5404$ rad

> [!question]- Part 2. Evaluate the real and imaginary parts of $\sin(0.82 + 0.55i)$.
> **Hint**
>
> $\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y$ with $x$ in radians.
>
> **Work**
>
> $\cosh(0.55) = 1.1551$, $\sinh(0.55) = 0.5782$; $\operatorname{Re} = \sin(0.82)(1.1551) = 0.8445$, $\operatorname{Im} = \cos(0.82)(0.5782) = 0.3944$.
>
> **Answer:** $Re(sin z) = 0.8445$; $Im(sin z) = 0.3944$

### AM1P7

Apply Cauchy's Integral Formula and the Residue Theorem to the following integrals.

> [!question]- Part 1. For the counterclockwise circle $C: |z| = 1.75$, the integral $\oint_C \frac{e^{ 0.75z}}{(z - 0.75)^2}\,dz$ equals $B i$. Find the real coefficient $B$.
> **Hint**
>
> With $f(z) = e^{kz}$ and $n = 1$ inside $C$, $\oint_C \frac{f(z)}{(z-a)^2}\,dz = 2\pi i f'(a) = 2\pi i k e^{ka}$.
>
> **Work**
>
> $z_0 = 0.75$ lies inside $|z| = 1.75$; $f'(z_0) = 0.75e^{(0.75)(0.75)}$, so $B = 2\pi(0.75)e^{(0.75)(0.75)} = 8.2705$.
>
> **Answer:** $B = 8.2705$

> [!question]- Part 2. Evaluate the real improper integral $I = \int_{-\infty}^{\infty} \frac{dx}{(x^2 + 2^2)(x^2 + 3^2)}$ using upper-half-plane residues.
> **Hint**
>
> Sum residues at $z = i p$ and $z = i q$ and multiply by $2\pi i$: $I = \frac{\pi}{p q (p + q)}$.
>
> **Work**
>
> $I = 2\pi i\left[\frac{1}{2i(3^2 - 2^2)}\left(\frac{1}{ 2 } - \frac{1}{ 3 }\right)\right] = \frac{\pi}{(2)(3)(2 + 3)} = 0.1047$.
>
> **Answer:** $I = 0.1047$

### AM1P8

Evaluate the following hyperbolic and Beta-Gamma expressions (use radians for trig arguments).

> [!question]- Part 1. Find $\operatorname{arcsinh}(4.5)$ and the real part of $\cosh(1.00 + 0.49i)$.
> **Hint**
>
> $\operatorname{arcsinh}(u) = \ln(u + \sqrt{u^2 + 1})$ and $\operatorname{Re}[\cosh(x + iy)] = \cosh x\cos y$.
>
> **Work**
>
> $\operatorname{arcsinh}(4.5) = \ln(4.5 + \sqrt{ 4.5^2 + 1}) = 2.2093$; $\operatorname{Re}[\cosh(1.00 + 0.49i)] = \cosh(1.00)\cos(0.49) = 1.3615$.
>
> **Answer:** $arcsinh(u) = 2.2093$; $Re(cosh z) = 1.3615$

> [!question]- Part 2. Using the Beta and Gamma functions, evaluate $I = \int_0^1 x^{ 7 }(1 - x)^4\,dx$ and report $10^4 I$.
> **Hint**
>
> Match $m = p + 1$ and $n = 5$: $I = B(p+1, 5) = \frac{p!\,4!}{(p + 5)!} = \frac{24}{(p+1)(p+2)(p+3)(p+4)(p+5)}$.
>
> **Work**
>
> $I = \frac{24}{(7+1)(7+2)(7+3)(7+4)(7+5)} \implies 10^4 I = 2.5253$.
>
> **Answer:** $10^4 * I = 2.5253$


## Terms

> [!question]- AM1T1. Diagonal matrix vs. triangular matrix
> A **diagonal matrix** is a square matrix with zeros both above and below the main diagonal ($a_{ij} = 0$ for all $i \neq j$). Having zeros on only one side defines an upper or lower **triangular matrix**.

> [!question]- AM1T2. Classical adjoint (adjugate) and singular matrix
> The **classical adjoint** $\operatorname{adj}(A) = C^T$ is the transpose of the cofactor matrix. A square matrix is **singular** if $\det(A) = 0$, meaning it has no inverse.

> [!question]- AM1T3. Orthogonal matrix and unitary matrix
> A real square matrix is **orthogonal** if $Q^T Q = I$ ($Q^{-1} = Q^T$); a complex square matrix is **unitary** if $U^* U = I$ ($U^{-1} = U^*$). Both preserve vector lengths and satisfy $|\det| = 1$.

> [!question]- AM1T4. Rank, nullity, and the Rank-Nullity Theorem
> The **rank** of $A$ ($m \times n$) is the number of linearly independent rows (nonzero pivots), and the **nullity** is the dimension of the null space $\ker(A)$ (free variables); they satisfy $\operatorname{rank}(A) + \operatorname{nullity}(A) = n$.

> [!question]- AM1T5. Eigenvalue, eigenvector, and defective matrix
> A scalar $\lambda$ and nonzero vector $\mathbf{x}$ satisfying $A\mathbf{x} = \lambda\mathbf{x}$ are an **eigenvalue** and **eigenvector** of $A$. A matrix is **defective** when $m_g(\lambda) < m_a(\lambda)$ for some eigenvalue, so it cannot be diagonalized and reduces instead to Jordan Canonical Form.

> [!question]- AM1T6. Solenoidal (incompressible) vs. irrotational (conservative) vector field
> A vector field $\mathbf{F}$ is **solenoidal** (incompressible, zero net outward flux per unit volume) when $\nabla \cdot \mathbf{F} = 0$, and **irrotational** (conservative on a simply connected domain) when $\nabla \times \mathbf{F} = \mathbf{0}$.

> [!question]- AM1T7. Argand plane, modulus, and principal argument $\operatorname{Arg} z$
> The **Argand plane** plots $z = x + iy$ at $(x, y)$ with **modulus** $r = |z| = \sqrt{x^2 + y^2}$. The **principal argument** $\operatorname{Arg} z$ restricts the angle to $(-\pi, \pi]$, placing a branch cut along the negative real axis.

> [!question]- AM1T8. Analytic (holomorphic) function, entire function, and conformal mapping
> A function is **analytic** at $z_0$ if it is complex-differentiable on an open disk around $z_0$, and **entire** if analytic on all of $\mathbb{C}$. An analytic map with $f'(z_0) \neq 0$ is **conformal**, preserving both magnitude and orientation of angles.

> [!question]- AM1T9. Removable singularity, pole of order $m$, and essential singularity
> In a Laurent series about $z_0$, a **removable singularity** has no negative-power terms, a **pole of order $m$** has finitely many ending at $b_m/(z - z_0)^m$, and an **essential singularity** has infinitely many negative-power terms.

> [!question]- AM1T10. Gamma function $\Gamma(n)$, Beta function $B(m, n)$, and error function $\operatorname{erf}(x)$
> $\Gamma(n) = \int_0^{\infty} x^{n-1}e^{-x}\,dx$ extends $(n-1)!$ to real/complex numbers (except $0, -1, -2, \dots$); $B(m, n) = \Gamma(m)\Gamma(n)/\Gamma(m+n)$ evaluates standard polynomial/trig integrals; $\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_0^x e^{-t^2}\,dt$ governs transient heat conduction and normal probability.


## Theory check

> [!question]- AM1C1. Why is matrix 'division' $A/B$ ambiguous, and why can Sarrus's diagonal rule not be used on a $4 \times 4$ determinant?
> Matrix multiplication is non-commutative, so right-multiplication $AB^{-1}$ and left-multiplication $B^{-1}A$ are generally different. Sarrus's rule generates only $6$ diagonal products, whereas a $4 \times 4$ determinant has $4! = 24$ elementary terms.

> [!question]- AM1C2. How do the three elementary row operations affect $\det(A)$, and how does scaling one row differ from $\det(kA)$?
> Adding a multiple of one row to another leaves $\det(A)$ unchanged; swapping two rows multiplies $\det(A)$ by $-1$; multiplying one row by $k$ multiplies $\det(A)$ by $k$, whereas scaling an entire $n \times n$ matrix gives $\det(kA) = k^n\det(A)$.

> [!question]- AM1C3. What three properties does the Spectral Theorem guarantee for a real symmetric (or complex Hermitian) matrix, and why do they matter in ME?
> It guarantees purely **real** eigenvalues, **orthogonal** eigenvectors for distinct eigenvalues, and full diagonalizability ($m_g = m_a$, $A = Q\Lambda Q^T$). In ME, this ensures real natural frequencies with orthogonal vibration modes and real principal stresses on orthogonal planes.

> [!question]- AM1C4. State the two universal second-order del identities, and explain when $\nabla \times \mathbf{F} = \mathbf{0}$ guarantees path independence.
> For any smooth fields, $\nabla \times (\nabla f) = \mathbf{0}$ (curl of a gradient is zero) and $\nabla \cdot (\nabla \times \mathbf{F}) = 0$ (divergence of a curl is zero). Zero curl guarantees a conservative, path-independent field provided the domain is **simply connected** (no holes or singularities inside the loop).

> [!question]- AM1C5. Why are $|\sin z|$ and $|\cos z|$ unbounded in the complex plane, and why must $\theta$ be in radians in $e^{i\theta}$ and $\operatorname{Ln} z$?
> Because $\cos(iy) = \cosh y$ and $\sin(iy) = i\sinh y$ grow exponentially as $|y| \to \infty$. Euler's formula and the complex logarithm come from power series and calculus derivatives that hold only when angles are in radians.

> [!question]- AM1C6. What is the branch-cut convention difference between modern complex analysis and some older Philippine board reviewers for $\operatorname{Ln} z$?
> Standard complex analysis defines the principal argument on $(-\pi, \pi]$ (so $\operatorname{Arg}(1 - i\sqrt{3}) = -\pi/3$), whereas some older reviewers use $[0, 2\pi)$ (giving $5\pi/3$); always check which branch matches the printed MCQ choices.

> [!question]- AM1C7. State Osborn's Rule for converting a trigonometric identity into a hyperbolic identity, with one example.
> Replace $\sin \to \sinh$ and $\cos \to \cosh$, and flip the sign of every term containing a product or square of two sines. Thus $\cos^2 x + \sin^2 x = 1$ becomes $\cosh^2 x - \sinh^2 x = 1$.

> [!question]- AM1C8. Where does $\Gamma(n)$ fail to exist, how is it evaluated for negative non-integers, and what are the boundary values of $\operatorname{erf}(x)$ and $\operatorname{erfc}(x)$?
> $\Gamma(n)$ has simple poles (diverges) at $n = 0, -1, -2, \dots$, while negative non-integers use $\Gamma(n) = \Gamma(n+1)/n$ (e.g., $\Gamma(-1/2) = -2\sqrt{\pi}$). At the boundaries, $\operatorname{erf}(0) = 0$, $\operatorname{erf}(\infty) = 1$, $\operatorname{erfc}(0) = 1$, and $\operatorname{erfc}(\infty) = 0$.
