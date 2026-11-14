# Advanced Mathematics for ME

Past calculus lies the mathematics engineering actually computes with: matrices that organize systems of equations, vectors that carry direction through three dimensions, complex numbers that rotate, and the transforms that turn differential equations into algebra. The course collects these working tools — linear algebra, vector analysis, complex arithmetic, and an introduction to Laplace and numerical methods — the working kit that circuit analysis, vibrations, and control theory all silently assume.

The tools are younger than calculus and born practical: Gauss eliminated unknowns systematically two centuries ago, Hamilton carved his quaternion insight into a Dublin bridge (1843) before Gibbs tamed it into the modern vector, and complex numbers graduated from "imaginary" scandal to the natural language of anything that oscillates — Steinmetz's AC circuit analysis made them electrical engineering's daily arithmetic by 1900. The mechanical engineer meets them the same way: not as abstraction but as compact notation that makes hard problems short.

Board items sample lightly and predictably: a determinant, a small matrix product, a dot or cross product, complex arithmetic in rectangular and polar dress, and the recognition-level facts of transforms — each one clean formula deep.

## Matrices, vectors and complex numbers

> [!summary]
> Matrices solve linear systems by determinant and elimination; vectors multiply two ways, one giving projection and one giving perpendiculars; complex numbers add like vectors and multiply like rotations.

### Matrices and determinants

A matrix is a rectangular number array; the algebra the exam uses: addition element-wise, multiplication row-into-column (defined only when inner dimensions agree, and **not commutative** — $AB \neq BA$ in general, the standing conceptual trap). The **determinant** compresses a square matrix to one number:

$$\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc \qquad
\text{3×3: expand by cofactors or the diagonal (Sarrus) rule}$$

A zero determinant flags a **singular** matrix — no inverse, and the linear system behind it either collapses or contradicts. **Cramer's rule** solves small systems by determinant ratios (each unknown's numerator replaces its column with the constants); Gaussian **elimination** does the same work by row operations and scales better; the **inverse** $A^{-1} = \dfrac{\text{adj}\,A}{|A|}$ closes the toolkit with $x = A^{-1}b$. Eigen-vocabulary appears at recognition depth: values $\lambda$ solving $|A - \lambda I| = 0$, the natural frequencies of the vibration chapter wearing algebraic dress.

> [!example] Cramer on a 2×2
> Solve $3x + 2y = 12$, $x - y = 1$.
> $$D = \begin{vmatrix} 3 & 2 \\ 1 & -1 \end{vmatrix} = -5 \qquad
> x = \frac{\begin{vmatrix} 12 & 2 \\ 1 & -1 \end{vmatrix}}{-5} = \frac{-14}{-5} = 2.8 \qquad
> y = \frac{\begin{vmatrix} 3 & 12 \\ 1 & 1 \end{vmatrix}}{-5} = \frac{-9}{-5} = 1.8$$
> Three determinants, no substitution chains — Cramer's whole appeal at exam scale.

### Vector analysis

A vector in components, $\vec{A} = A_x\hat{i} + A_y\hat{j} + A_z\hat{k}$, with magnitude $|\vec{A}| = \sqrt{A_x^2 + A_y^2 + A_z^2}$, multiplies two ways:

$$\vec{A}\cdot\vec{B} = |\vec{A}||\vec{B}|\cos\theta = A_xB_x + A_yB_y + A_zB_z \qquad\text{(scalar result)}$$

$$|\vec{A}\times\vec{B}| = |\vec{A}||\vec{B}|\sin\theta, \quad \vec{A}\times\vec{B} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix} \qquad\text{(vector result)}$$

The **dot product** measures alignment — work as $\vec{F}\cdot\vec{d}$, zero for perpendiculars, the angle recovered from $\cos\theta$. The **cross product** builds perpendiculars by the right-hand rule — torque as $\vec{r}\times\vec{F}$, zero for parallels, its magnitude the parallelogram's area. Statics and dynamics already spent both; the field vocabulary (gradient pointing uphill of a scalar field, divergence as source strength, curl as local rotation) rounds out the course at definition depth.

> [!example] Angle between vectors
> $\vec{A} = 3\hat{i} + 4\hat{j}$, $\vec{B} = 5\hat{i} - 2\hat{j}$:
> $$\cos\theta = \frac{15 - 8}{5 \times \sqrt{29}} = \frac{7}{26.93} = 0.26 \Rightarrow \theta = 74.9^\circ$$
> Dot product over magnitudes — the one-line answer to every angle question, and the sign of the dot product alone classifies acute against obtuse.

### Complex numbers

The unit $i = \sqrt{-1}$ (engineers write $j$ to spare the current symbol) extends arithmetic to the plane: $z = a + bi$ in **rectangular** form, or in **polar**,

$$z = r\angle\theta = r(\cos\theta + i\sin\theta) = re^{i\theta}, \qquad r = \sqrt{a^2 + b^2}, \quad \theta = \arctan\frac{b}{a}$$

The two forms split the labor: **add and subtract in rectangular, multiply and divide in polar** (magnitudes multiply, angles add) — the workflow every AC circuit computation follows. The **conjugate** $\bar{z} = a - bi$ rationalizes quotients; powers and roots follow **De Moivre**, $z^n = r^n\angle n\theta$, with the $n$ distinct $n$th roots spaced $360°/n$ apart around the circle. **Euler's identity** $e^{i\theta} = \cos\theta + i\sin\theta$ is the bridge — oscillation written as rotation — and the reason phasors, damped vibrations, and control-loop roots all speak complex: $i$ is a 90° turn, and multiplication by $e^{i\omega t}$ is steady spinning.

> [!example] Multiply in polar
> $(4\angle 30^\circ)(2\angle 45^\circ) = 8\angle 75^\circ$ — magnitudes multiplied, angles added, done. The same product in rectangular form costs a FOIL expansion and a simplification; form-switching *is* the skill, and the exam grades it by offering both forms among the choices.

### Transforms and numerical methods

The **Laplace transform** turns time-domain differential equations into $s$-domain algebra:

$$\mathcal{L}\{f(t)\} = \int_0^\infty e^{-st}f(t)\,dt \qquad \mathcal{L}\{1\} = \frac{1}{s}, \quad \mathcal{L}\{e^{at}\} = \frac{1}{s-a}, \quad \mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^2 + \omega^2}$$

with differentiation becoming multiplication by $s$ — solve algebraically, invert by table, initial conditions absorbed on the way. It is the control course's native tongue, met here as the short table above. The Fourier series decomposes any periodic signal into harmonics — the mathematical fact behind vibration spectra and power-quality analysis — asked as recognition. **Numerical methods** close the survey: Newton-Raphson's root refinement $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$, trapezoidal and **Simpson's rule** integration (the prismatoid formula's ancestor already met in mensuration), and linear interpolation — the steam-table skill formalized. Each appears one application deep, which is exactly how deep the working engineer's daily use runs.

> [!example] Laplace solving a first-order system
> A tank's temperature obeys $\dot{T} + 0.5T = 10$, starting from $T(0) = 20$. Transform term by term:
> $$sT(s) - 20 + 0.5\,T(s) = \frac{10}{s} \quad\Rightarrow\quad T(s) = \frac{20}{s + 0.5} + \frac{10}{s(s + 0.5)}$$
> Partial fractions and the table invert to $T(t) = 20 + \big(20 - 20\big)e^{-0.5t} = 20 + 0e^{-0.5t}$ — at steady state already, since $10/0.5 = 20$ matches the start. Shift the setpoint to $\dot{T} + 0.5T = 15$ and the same two lines give $T(t) = 30 - 10e^{-0.5t}$: the exponential approach every thermal and control transient follows, produced without guessing a solution form once.

Matrix methods likewise stop being abstract the moment a plant problem has three unknowns: mesh currents in a motor's supply network, member forces at a truss joint, and the simultaneous energy balances of a feedwater-heater train all arrive as $Ax = b$, and the determinant's zero test announces when a mechanism is on the verge of not being solvable at all — the singular configuration the kinematics chapter meets as a dead point. Round-off discipline belongs to the same craft: elimination amplifies small errors when pivots are tiny, which is why partial pivoting swaps rows and why answers are checked by substitution rather than faith.

> [!tip] The two-form reflex
> Nearly every complex-number question is one conversion away from trivial: given rectangular, compute $r$ and $\theta$ before anything else; given polar, expand only if addition demands it. The reflex — convert first, operate second — turns the subject's entire question family into two formulas and a calculator's rectangular-polar button.

Eigenvalues deserve one paragraph of respect before the survey closes, because they are where this course pays its largest mechanical dividend. For a vibrating system written in matrix form, the eigenvalue problem $|A - \lambda I| = 0$ yields exactly the squared natural frequencies, and each eigenvector is the mode shape the structure prefers — two masses on springs produce a 2×2 determinant, a quadratic in $\lambda$, and the two frequencies at which the pair sways together or in opposition. The abstract algebra and the shaking machine are the same computation, which is the quiet theme of the whole course: every tool here is a physical statement wearing notation.

## Further study

Books, in the order a reviewer would reach for them:

- **Kreyszig, *Advanced Engineering Mathematics*** — the standard reference for every topic above.
- **O'Neil or Zill, *Advanced Engineering Mathematics*** — the friendlier alternatives.
- **Schaum's *Vector Analysis* and *Matrices*** — drill volumes at exam depth.
- **Tiong and Rojas reviewers** — the advanced-math items in board phrasing.

Video, for topics that resist reading:

- **3Blue1Brown, *Essence of Linear Algebra*** — determinants and eigen-ideas made visual permanently.
- **The Organic Chemistry Tutor** — matrix, vector, and complex arithmetic drills.
- **Michel van Biezen** — Laplace-transform playlists one property per clip.
- **Welch Labs, *Imaginary Numbers Are Real*** — the complex plane earned properly.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
