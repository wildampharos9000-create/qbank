---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Advanced math: matrices, vectors & complex numbers"
drill: amath-advanced-math-matrices-vectors-and
board-subject: MESL
tags:
  - advanced-mathematics-for-me
  - reviewer
---

# Advanced math: matrices, vectors & complex numbers - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate $3 \times 3$ and $4 \times 4$ determinants, track row-operation scaling, and find $\operatorname{adj}(A)$ and $A^{-1}$ (including non-commutative matrix quotients).
> - Find eigenvalues, eigenvectors, diagonalizations $PDP^{-1}$, and orthogonal diagonalizations of symmetric matrices.
> - Compute 3D vector magnitudes, dot and cross products, angles, projections, parallelepiped volumes, del operators ($\nabla f$, $\nabla \cdot \mathbf{F}$, $\nabla \times \mathbf{F}$), and conservative line integrals.
> - Convert complex numbers between rectangular, polar, and exponential forms; apply De Moivre's theorem for powers and $n$-th roots; evaluate $\operatorname{Ln} z$, $z^c$, and complex trig functions.
> - Apply Cauchy's Integral Formula, the Residue Theorem, hyperbolic and inverse hyperbolic identities, and Gamma/Beta integrals.

Full treatment, derivations and every worked step: [[Advanced math- matrices, vectors & complex numbers]].

## 1. Terms

- **Matrix:** A rectangular array of numbers arranged in $m$ rows and $n$ columns; matrix multiplication is generally non-commutative ($AB \neq BA$).
- **Diagonal matrix:** A square matrix with zeros both above and below the main diagonal (having zeros on only one side defines a triangular matrix).[^1]
- **Cofactor ($C_{ij}$) and classical adjoint ($\operatorname{adj}(A)$):** $C_{ij} = (-1)^{i+j} M_{ij}$ weights the minor $M_{ij}$ by checkerboard sign; $\operatorname{adj}(A) = C^T$ is the transpose of the cofactor matrix.
- **Orthogonal matrix:** A square matrix satisfying $Q^T = Q^{-1}$ and $|\det(Q)| = 1$; a 2D rotation matrix $R(\theta)$ is orthogonal.
- **Eigenvalue and eigenvector:** A scalar $\lambda$ and nonzero vector $\mathbf{x}$ satisfying $A\mathbf{x} = \lambda\mathbf{x}$; $\mathbf{x}$ keeps its direction under $A$ and scales by $\lambda$.
- **Spectral Theorem and Jordan form:** Real symmetric ($A^T = A$) or Hermitian ($A^* = A$) matrices have real eigenvalues and orthogonal eigenvectors ($m_g = m_a$). Defective matrices ($m_g < m_a$) reduce instead to block-diagonal Jordan form with $1$s on the superdiagonal.
- **Conservative and solenoidal fields:** A vector field $\mathbf{F}$ is irrotational (conservative on a simply connected domain) when $\nabla \times \mathbf{F} = \mathbf{0}$, and incompressible (solenoidal) when $\nabla \cdot \mathbf{F} = 0$.
- **Argand diagram and principal branch:** The complex plane plots $z = x + iy$ at $(x, y)$. Standard complex analysis restricts the principal argument $\operatorname{Arg} z$ to $(-\pi, \pi]$, with a branch cut along the negative real axis.[^2]
- **Analytic function and pole:** A function is analytic on a domain if it is complex-differentiable everywhere there (satisfying Cauchy-Riemann). Isolated singularities where the principal part of the Laurent series terminates are poles.
- **Gamma and Beta functions:** $\Gamma(n)$ extends $(n - 1)!$ to real and complex values except $0, -1, -2, \dots$; $B(m, n)$ evaluates standard polynomial and trigonometric beta integrals.

## 2. Formulas

### Matrices, determinants and eigenvalues

$$\det(kA) = k^n \det(A), \qquad \det(AB) = \det(A)\det(B), \qquad \det(A^T) = \det(A)$$

- Matrix inverse and adjoint: $C_{ij} = (-1)^{i+j} M_{ij}$, $\operatorname{adj}(A) = C^T$, $A^{-1} = \frac{1}{\det(A)} \operatorname{adj}(A)$ (exists iff $\det(A) \neq 0$).
- $2 \times 2$ inverse: $\begin{pmatrix} a & b \ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \ -c & a \end{pmatrix}$.
- Pivotal condensation ($n \times n$ to $(n-1) \times (n-1)$ about pivot $a_{pq}$):

$$\det(A) = \frac{(-1)^{p+q}}{a_{pq}^{n-2}} \det!\left[a_{pq}a_{ij} - a_{iq}a_{pj}\right]$$

- Cramer's rule: $x_k = \det(A_k) / \det(A)$, replacing column $k$ of $A$ with $\mathbf{b}$.
- Characteristic equation: $\det(A - \lambda I) = 0$; for $2 \times 2$, $\lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = 0$, with $\sum \lambda_i = \operatorname{tr}(A)$ and $\prod \lambda_i = \det(A)$.
- Diagonalization: $A = P D P^{-1}$ and $A^k = P D^k P^{-1}$; symmetric $A = Q \Lambda Q^T$.

![[am-01-matrix-eigenvalues-transform.webp|420]]
*Geometric action of a $2 \times 2$ matrix: the unit square scales in area by $|\det(A)| = 4$, while eigenvector directions remain invariant. Reading pack Section 2.2.*

### Vectors and vector calculus

- Dot product and projection: $\mathbf{A}\cdot\mathbf{B} = a_1b_1 + a_2b_2 + a_3b_3 = |\mathbf{A}||\mathbf{B}|\cos\theta$; $\operatorname{comp}_{\mathbf{B}}\mathbf{A} = \frac{\mathbf{A}\cdot\mathbf{B}}{|\mathbf{B}|}$.
- Cross product: $\mathbf{A}\times\mathbf{B} = \det[\mathbf{i}, \mathbf{j}, \mathbf{k};, \mathbf{A};, \mathbf{B}]$, $|\mathbf{A}\times\mathbf{B}| = |\mathbf{A}||\mathbf{B}|\sin\theta$ (parallelogram area; divide by $2$ for triangle).
- Triple products: volume $V = |\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})|$; $\mathbf{A}\times(\mathbf{B}\times\mathbf{C}) = \mathbf{B}(\mathbf{A}\cdot\mathbf{C}) - \mathbf{C}(\mathbf{A}\cdot\mathbf{B})$.
- Del operators for $\mathbf{F} = P\mathbf{i} + Q\mathbf{j} + R\mathbf{k}$: $\nabla f = f_x\mathbf{i} + f_y\mathbf{j} + f_z\mathbf{k}$; $D_{\hat{\mathbf{u}}}f = \nabla f \cdot \hat{\mathbf{u}}$; $\nabla\cdot\mathbf{F} = P_x + Q_y + R_z$; $\nabla\times\mathbf{F} = \det[\mathbf{i},\mathbf{j},\mathbf{k};,\partial_x,\partial_y,\partial_z;,P,Q,R]$; $\nabla^2 f = f_{xx} + f_{yy} + f_{zz}$.
- Conservative line integral: $\mathbf{F} = \nabla\phi \implies \int_C \mathbf{F}\cdot d\mathbf{r} = \phi(\mathbf{r}(b)) - \phi(\mathbf{r}(a))$.

![[am-02-vector-dot-cross-projection.webp|420]]
*3D representation of $\mathbf{A}$, $\mathbf{B}$, and $\mathbf{A}\times\mathbf{B}$, with the angle $\theta$ and scalar projection $\operatorname{comp}_{\mathbf{B}}\mathbf{A}$ in the spanned plane. Reading pack Section 3.3.*

![[am-03-vector-fields-grad-div-curl.webp|420]]
*2D field plots of gradient $\nabla f$, positive divergence $\nabla\cdot\mathbf{F} > 0$, and counterclockwise curl $\nabla\times\mathbf{F} = 2\mathbf{k}$. Reading pack Section 3.4.*

### Complex numbers, analytic functions and residues

- Forms: $z = x + iy = r(\cos\theta + i\sin\theta) = r e^{i\theta}$, with $r = \sqrt{x^2 + y^2}$ and $z\bar{z} = r^2$ ($\theta$ in rad for $e^{i\theta}$).
- Powers of $i$ cycle every 4: $i^1 = i$, $i^2 = -1$, $i^3 = -i$, $i^4 = 1$.
- De Moivre's theorem and $n$-th roots ($k = 0, 1, \dots, n - 1$):

$$z^n = r^n \angle(n\theta), \qquad z^{1/n} = r^{1/n} \angle!\left(\frac{\theta + 360^\circ k}{n}\right)$$

- Complex logarithm and power: $\ln z = \ln r + i(\theta + 2\pi k)$ ($\theta$ in rad); $z^c = e^{c \ln z}$.
- Complex trig ($x$ in rad): $\sin(x+iy) = \sin x\cosh y + i\cos x\sinh y$; $\cos(x+iy) = \cos x\cosh y - i\sin x\sinh y$.
- Cauchy-Riemann equations: $u_x = v_y$ and $u_y = -v_x$ (with continuous partials).
- Cauchy's Integral Formula and Residue Theorem (positively oriented $C$):

$$\oint_C \frac{f(z)}{(z - z_0)^{n+1}},dz = \frac{2\pi i}{n!} f^{(n)}(z_0), \qquad \oint_C f(z),dz = 2\pi i \sum_{z_j \text{ inside } C} \operatorname{Res}(f, z_j)$$

![[am-04-argand-demoivre-roots.webp|420]]
*Four fourth roots of $z = 8\angle 150^\circ$ equally spaced by $90^\circ$ on the circle $r = 8^{1/4} \approx 1.682$. Reading pack Section 4.2.*

![[am-05-complex-contour-poles-residues.webp|420]]
*Left: circle $|z| = 2$ enclosing the double pole $z = 1$. Right: upper-half-plane semicircle enclosing $z = i, 2i$ while excluding $-i, -2i$. Reading pack Section 5.3.*

### Hyperbolic and special functions

- Hyperbolic: $\sinh x = \frac{e^x - e^{-x}}{2}$, $\cosh x = \frac{e^x + e^{-x}}{2}$, $\cosh^2 x - \sinh^2 x = 1$.
- Inverse hyperbolic: $\operatorname{arcsinh} x = \ln!\left(x + \sqrt{x^2 + 1}\right)$, $\operatorname{arccosh} x = \ln!\left(x + \sqrt{x^2 - 1}\right)$ ($x \ge 1$).
- Gamma and Beta: $\Gamma(n+1) = n\Gamma(n) = n!$, $\Gamma(1/2) = \sqrt{\pi}$, $\Gamma(n) = \Gamma(n+1)/n$ (non-integer $n < 0$).

$$B(m, n) = \int_0^1 x^{m-1}(1 - x)^{n-1},dx = 2\int_0^{\pi/2} \sin^{2m-1}\theta\cos^{2n-1}\theta,d\theta = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m + n)}$$

- Error function: $\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_0^x e^{-t^2},dt$, $\operatorname{erfc}(x) = 1 - \operatorname{erf}(x)$, with $\operatorname{erf}(0) = 0$, $\operatorname{erf}(\infty) = 1$, $\operatorname{erfc}(0) = 1$.[^3]

![[am-06-hyperbolic-and-gamma-curves.webp|420]]
*Left: graphs of $\sinh x$, $\cosh x$, and $\tanh x$. Right: $\Gamma(x)$ marking $\Gamma(1/2) = \sqrt{\pi}$, $\Gamma(4) = 6$, $\Gamma(-1/2) = -2\sqrt{\pi}$, and asymptotes at non-positive integers. Reading pack Section 6.3.*

## 3. Worked answers

**1. $3 \times 3$ determinant, adjoint, and inverse.** Given: $A = \begin{pmatrix} 1 & 6 & 0 \ 4 & 2 & 7 \ 0 & 5 & 3 \end{pmatrix}$. $\det(A) = 1(6 - 35) - 6(12 - 0) + 0 = -29 - 72 = -101$ $C = \begin{pmatrix} -29 & -12 & 20 \ -18 & 3 & -5 \ 42 & -7 & -22 \end{pmatrix}$ $\operatorname{adj}(A) = C^T = \begin{pmatrix} -29 & -18 & 42 \ -12 & 3 & -7 \ 20 & -5 & -22 \end{pmatrix}$ $\boxed{A^{-1} = -\frac{1}{101}\begin{pmatrix} -29 & -18 & 42 \ -12 & 3 & -7 \ 20 & -5 & -22 \end{pmatrix}}$

**2. $4 \times 4$ pivotal condensation.** Given: $D = \begin{vmatrix} 4 & -1 & 2 & 3 \ 2 & 0 & 2 & 1 \ 10 & 3 & 0 & 1 \ 14 & 2 & 4 & 5 \end{vmatrix}$, pivot $a_{34} = 1$ ($p=3, q=4$). $D = (-1)^{3+4} \begin{vmatrix} -26 & -10 & 2 \ -8 & -3 & 2 \ -36 & -13 & 4 \end{vmatrix}$ Downward $-$ upward (Sarrus): $1{,}240 - 1{,}212 = 28$ $\boxed{D = -28}$

**3. Non-commutative $2 \times 2$ quotient.** Given: $A = \begin{pmatrix} 1 & 3 \ 4 & 2 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 2 \ 1 & 3 \end{pmatrix}$. $\det(B) = 3 - 2 = 1 \implies B^{-1} = \begin{pmatrix} 3 & -2 \ -1 & 1 \end{pmatrix}$ $\boxed{AB^{-1} = \begin{pmatrix} 0 & 1 \ 10 & -6 \end{pmatrix}}$ (whereas $B^{-1}A = \begin{pmatrix} -5 & 5 \ 3 & -1 \end{pmatrix}$)

**4. $2 \times 2$ eigenvalues and eigenvectors.** Given: $A = \begin{pmatrix} 1 & 2 \ 3 & 2 \end{pmatrix}$. $\operatorname{tr}(A) = 3$, $\det(A) = -4 \implies \lambda^2 - 3\lambda - 4 = 0$ $\boxed{\lambda_1 = 4,; \lambda_2 = -1}$ $(A - 4I)\mathbf{v}_1 = \mathbf{0} \implies -3x_1 + 2x_2 = 0 \implies \boxed{\mathbf{v}_1 = (2, 3)^T}$ $(A + I)\mathbf{v}_2 = \mathbf{0} \implies x_1 + x_2 = 0 \implies \boxed{\mathbf{v}_2 = (-1, 1)^T}$

**5. 3D vectors, angle, projection, and volume.** Given: $\mathbf{A} = 2\mathbf{i} + 4\mathbf{j} + 8\mathbf{k}$, $\mathbf{B} = -2\mathbf{i} + \mathbf{j} - 4\mathbf{k}$, $\mathbf{C} = \mathbf{i} + 2\mathbf{k}$. $\mathbf{A}\cdot\mathbf{B} = -4 + 4 - 32 = -32$ $\mathbf{A}\times\mathbf{B} = (-16 - 8)\mathbf{i} - (-8 + 16)\mathbf{j} + (2 + 8)\mathbf{k} = -24\mathbf{i} - 8\mathbf{j} + 10\mathbf{k}$ $|\mathbf{A}| = \sqrt{84} \approx 9.1652$, $|\mathbf{B}| = \sqrt{21} \approx 4.5826$ $\theta = \arccos!\left(\frac{-32}{\sqrt{84}\sqrt{21}}\right) = \arccos!\left(-\frac{16}{21}\right) \implies \boxed{\theta = 139.63^\circ}$ $\operatorname{comp}_{\mathbf{B}}\mathbf{A} = \frac{-32}{\sqrt{21}} \implies \boxed{-6.983}$ $V = |\mathbf{C}\cdot(\mathbf{A}\times\mathbf{B})| = |-24 + 0 + 20| \implies \boxed{V = 4\text{ cubic units}}$

**6. Complex roots, logarithm, power, and trig.**

- Fourth roots of $z = -4\sqrt{3} + 4i = 8\angle 150^\circ$: $r^{1/4} = 8^{1/4} \approx 1.6818$, $\theta_k = 37.5^\circ + 90^\circ k$. $\boxed{1.682\angle 37.5^\circ,; 1.682\angle 127.5^\circ,; 1.682\angle 217.5^\circ,; 1.682\angle 307.5^\circ}$
- $\operatorname{Ln}(1 - i\sqrt{3})$: $r = 2$, $\operatorname{Arg} z = -\pi/3\text{ rad}$. $\boxed{\ln 2 - \frac{\pi}{3}i \approx 0.6931 - 1.0472i}$
- Principal $i^i$: $i = e^{i\pi/2} \implies i^i = e^{i(i\pi/2)} = e^{-\pi/2}$. $\boxed{i^i \approx 0.2079}$
- $\sin(0.94 + 0.43i)$ ($0.94$ in rad): $\sin(0.94)\cosh(0.43) + i\cos(0.94)\sinh(0.43)$. $\boxed{0.8834 + 0.2615i}$

**7. Cauchy integral and residue theorem.**

- $\oint_{|z|=2} \frac{e^z}{(z - 1)^2},dz = \frac{2\pi i}{1!} f'(1) = 2\pi e,i$ $\boxed{2\pi e,i \approx 17.0795,i}$
- $I = \int_{-\infty}^{\infty} \frac{dx}{(x^2+1)(x^2+4)}$: UHP poles $z = i, 2i$. $\operatorname{Res}(f, i) = \frac{1}{6i}$, $\operatorname{Res}(f, 2i) = -\frac{1}{12i}$ $I = 2\pi i\left(\frac{1}{6i} - \frac{1}{12i}\right) = \boxed{\frac{\pi}{6} \approx 0.5236}$

**8. Gamma and Beta integrals.**

- $\Gamma(7/2) = \frac{5}{2}\cdot\frac{3}{2}\cdot\frac{1}{2}\sqrt{\pi} = \boxed{\frac{15}{8}\sqrt{\pi} \approx 3.3234}$
- $\Gamma(-1/2) = \frac{\Gamma(1/2)}{-1/2} = \boxed{-2\sqrt{\pi} \approx -3.5449}$
- $\int_0^1 x^5(1 - x)^4,dx = B(6, 5) = \frac{5!,4!}{10!} = \boxed{\frac{1}{1{,}260} \approx 7.9365 \times 10^{-4}}$

## 4. Traps

1. **Forgetting to transpose $C$.** $\operatorname{adj}(A) = C^T$, not $C$. Omitting the transpose scrambles the off-diagonal entries of $A^{-1}$.
2. **Sarrus's rule on $4 \times 4$ matrices.** Sarrus's diagonal shortcut works only for $3 \times 3$; use pivotal condensation or cofactor expansion for $4 \times 4$ and larger.
3. **Row scaling vs. full-matrix scaling.** Scaling one row by $k$ gives $k\det(A)$; scaling an entire $n \times n$ matrix by $k$ gives $k^n \det(A)$.
4. **Assuming matrix division commutes.** $AB^{-1} \neq B^{-1}A$ in general; keep left- and right-multiplication explicit.
5. **Missing the minus sign on the $\mathbf{j}$-component.** In $\mathbf{A}\times\mathbf{B}$, the $\mathbf{j}$ cofactor carries a negative sign: $-(a_1b_3 - a_3b_1)$.
6. **Degrees inside $\ln z$, $e^{i\theta}$, or $\sin(x+iy)$.** Switch to **RAD** mode before evaluating complex logarithms, exponentials, or complex trig functions.
7. **Quadrant errors in $\arctan(y/x)$.** Calculators return only $(-90^\circ, 90^\circ)$; add $180^\circ$ for Quadrant II and adjust by $\pm 180^\circ$ for Quadrant III.
8. **Branch-cut differences for $\operatorname{Ln} z$.** Standard texts use $(-\pi, \pi]$, whereas some older Philippine board reviewers use $[0, 2\pi)$.[^4] Check which branch matches the MCQ choices.
9. **Counting poles outside the contour.** Only singularities strictly inside $C$ (or with $\operatorname{Im}(z) > 0$ for upper-half-plane closure) enter $\sum \operatorname{Res}$.
10. **Gamma at non-positive integers and Beta factor of $\frac{1}{2}$.** $\Gamma(0), \Gamma(-1), \Gamma(-2)$ do not exist (poles).[^5] For trig Beta integrals, keep the leading $\frac{1}{2}$: $\int_0^{\pi/2}\sin^{2m-1}\theta\cos^{2n-1}\theta,d\theta = \frac{1}{2}B(m, n)$.
11. **Sign flip in hyperbolic identity and $\operatorname{erfc}(0)$.** Use $\cosh^2 x - \sinh^2 x = 1$ (minus sign). At $x = 0$, $\operatorname{erfc}(0) = 1$, not $0$.[^6]

[^1]: Some review texts write "above or below" for a diagonal matrix, which defines a triangular matrix; diagonal matrices require zeros on both sides *(Capote & Mandawe Ch. 10, p. 281)*.

[^2]: Capote & Mandawe uses $0 \le \theta < 2\pi$ and prints $\ln(1 - j\sqrt{3}) = 0.693 + j5.236$; standard complex analysis uses $-\pi < \operatorname{Arg} z \le \pi$, giving $0.6931 - 1.0472i$ *(Capote & Mandawe Ch. 10, pp. 249-250)*.

[^3]: Capote & Mandawe prints $EC(0) = 0$; since $\operatorname{erf}(0) = 0$, the correct value is $\operatorname{erfc}(0) = 1$ *(Capote & Mandawe Ch. 10, p. 268)*.

[^4]: Capote & Mandawe uses $0 \le \theta < 2\pi$ and prints $\ln(1 - j\sqrt{3}) = 0.693 + j5.236$; standard complex analysis uses $-\pi < \operatorname{Arg} z \le \pi$, giving $0.6931 - 1.0472i$ *(Capote & Mandawe Ch. 10, pp. 249-250)*.

[^5]: Capote & Mandawe prints an example equating a divergent integral to $\Gamma(-2)$; $\Gamma(n)$ has simple poles at $0, -1, -2, \dots$ *(Capote & Mandawe Ch. 10, p. 262)*.

[^6]: Capote & Mandawe prints $EC(0) = 0$; since $\operatorname{erf}(0) = 0$, the correct value is $\operatorname{erfc}(0) = 1$ *(Capote & Mandawe Ch. 10, p. 268)*.
