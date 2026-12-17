---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Complex Numbers, Analytic Functions, and Residue Calculus"
subtopic:
  - "Complex numbers"
  - "Elementary complex functions"
  - "Analytic functions & conformal mapping"
  - "Laurent series & singularities"
  - "Contour integration & residue calculus"
concepts:
  - rectangular, polar, and exponential representations on the Argand plane
  - complex conjugate, modulus, argument, and rotation-scaling geometry
  - De Moivre's theorem, integer powers, and n-th roots of complex numbers
  - complex exponential, multi-valued complex logarithm, principal branch cut, and complex powers
  - complex trigonometric, hyperbolic, and inverse functions
  - complex differentiability, Cauchy-Riemann equations, harmonic conjugates, and conformal mapping
  - Mobius transformations and 2D potential flow / steady-state heat conduction fields
  - complex Taylor series, Laurent series on concentric annuli, and isolated singularities
  - contour integration, ML-inequality, Cauchy-Goursat theorem, and Cauchy's integral formula
  - residue calculus, Cauchy's residue theorem, Jordan's lemma, real definite integrals, Argument Principle, and Rouche's theorem
sources:
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 10, pp. 244-252 (PDF pp. 133-137)"
  - "AERC Review Handout, Day 02 (Complex Numbers & Vectors), pp. 1-2"
  - "MESL Formula Summary (Secret.pdf), p. 2"
  - "[[Advanced math- matrices, vectors & complex numbers]] (Sections 4 and 5)"
  - "Kreyszig, Advanced Engineering Mathematics, 10th ed., Ch. 13-16 (theory bridge for analytic functions, Laurent series, and residue calculus)"
status: unread
board-subject: MESL
tags:
  - advanced-mathematics
  - complex-numbers
  - analytic-functions
  - cauchy-riemann
  - conformal-mapping
  - laurent-series
  - residue-calculus
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Plane and Spherical Trigonometry]]"
  - "[[Techniques of Integration]]"
---

# Complex Numbers, Analytic Functions, and Residue Calculus

> [!abstract] Overview
> - **Section 1** builds complex arithmetic from geometry on the Argand plane, linking rectangular, polar, and exponential forms to De Moivre's theorem and $n$-th roots *(Capote & Mandawe Ch. 10, pp. 244-248; AERC Day 02, pp. 1-2)*.
> - **Section 2** extends exponentials, logarithms, general complex powers, and trigonometric functions to $\mathbb{C}$, settling the principal branch cut and radian-angle conventions *(Capote & Mandawe Ch. 10, pp. 249-252)*.
> - **Section 3** derives the Cauchy-Riemann equations from directional independence of the complex derivative, constructs harmonic conjugates, and connects conformal mappings to 2D potential flow and steady-state heat conduction *(Kreyszig Ch. 13; [[Advanced math- matrices, vectors & complex numbers]])*.
> - **Section 4** develops Taylor and Laurent series on concentric annuli and classifies isolated singularities by their principal parts.
> - **Section 5** introduces contour integrals, the ML-inequality, the Cauchy-Goursat theorem, contour deformation, and Cauchy's Integral Formula for functions and derivatives.
> - **Section 6** applies Cauchy's Residue Theorem, Jordan's Lemma, and indented or unit-circle contours to evaluate real improper and trigonometric integrals, closing with the Argument Principle, Rouché's Theorem, and the Nyquist stability bridge.
> - **Section 7 and the Solving Guide** provide folded self-checks, five timed board-exam solving patterns, a grouped formula sheet (Appendix A), and board traps (Appendix B).

**Sources.** Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 10, pp. 244-252 (PDF pp. 133-137) *(cited as Capote & Mandawe Ch. 10)*; Alcorcon Engineering Review Center, *Mathematics (Algebra) Day 02*, pp. 1-2 *(cited as AERC Day 02)*; MESL Formula Summary, p. 2 *(cited as Secret.pdf)*; sibling pack [[Advanced math- matrices, vectors & complex numbers]] (Sections 4-5); Kreyszig, *Advanced Engineering Mathematics*, 10th ed., Ch. 13-16 *(cited as Kreyszig)* for analytic function theory, Laurent expansions, and residue integration.

**How to read this pack.** Sections 1 and 2 carry the highest direct frequency on Philippine ME board exams (complex arithmetic, De Moivre powers and roots, complex logarithms, and complex trigonometry). Sections 3 through 6 supply the full complex-analysis machinery needed for Laplace inversion, Fourier integrals, 2D Laplace-equation fields in heat transfer and fluid mechanics, and Nyquist stability in control engineering. Work through the six numbered examples alongside the figures, then drill the five patterns in the Board-Exam Solving Guide.

**Assumed background.** Polar coordinates, radian/degree conversion, quadrant sign rules for $\arctan(y/x)$, and standard trigonometric identities come from [[Plane and Spherical Trigonometry]]. Partial fraction decomposition, improper integrals of Types 1 and 2, and trigonometric substitutions come from [[Techniques of Integration]]. Sibling matrix and vector material lives in [[Advanced math- matrices, vectors & complex numbers]].

## 1. Complex numbers, geometry on the Argand plane, and De Moivre's theorem

> [!tip] Quick fact
> - Powers of $i = \sqrt{-1}$ cycle with period $4$: $i^1 = i$, $i^2 = -1$, $i^3 = -i$, $i^4 = 1$. Divide the integer exponent by $4$ and keep the remainder.
> - Add and subtract in **rectangular form** ($x + iy$); multiply, divide, raise to powers, and take roots in **polar or exponential form** ($r\angle\theta = r e^{i\theta}$).
> - Every nonzero complex number has exactly **$n$ distinct $n$-th roots** lying on a circle of radius $r^{1/n}$ with uniform angular spacing $360^\circ / n$ ($2\pi / n\text{ rad}$).

### 1.1 Why complex numbers exist: rotation, scaling, and the Argand plane

Real numbers live on a one-dimensional line, where multiplication by $-1$ reverses direction by $180^\circ$. Solving $x^2 + 1 = 0$ asks for an operation whose square is a $180^\circ$ reversal: a **$90^\circ$ counterclockwise rotation**. Defining the imaginary unit $i$ by $i^2 = -1$ lifts numbers off the real line onto the two-dimensional **Argand plane** (complex plane), where the horizontal axis carries the real part $x = \operatorname{Re}(z)$ and the vertical axis carries the imaginary part $y = \operatorname{Im}(z)$ *(Capote & Mandawe Ch. 10, pp. 244-245; AERC Day 02, p. 1)*. Electrical engineering texts write $j = \sqrt{-1}$ so it does not collide with electric current $i$; both symbols represent the same imaginary unit.

In mechanical engineering, complex numbers encode amplitude and phase simultaneously. A sinusoidal vibration $x(t) = A\cos(\omega t + \phi)$ is the real part of the rotating **phasor** $A e^{i\phi} e^{i\omega t}$. Differentiation with respect to time multiplies the phasor by $i\omega$ (a $90^\circ$ phase lead and scaling by $\omega$), turning differential equations of damped oscillators and AC circuits into algebraic equations.

> [!info] Complex conjugate, modulus, and argument
> For a complex number $z = x + iy$ (with real $x, y$):
>
> - **Complex conjugate:** $\bar{z} = x - iy$ (reflection across the real axis), obeying $z\bar{z} = x^2 + y^2 = |z|^2$, $\overline{z_1 + z_2} = \bar{z}_1 + \bar{z}_2$, and $\overline{z_1 z_2} = \bar{z}_1 \bar{z}_2$.
> - **Modulus (magnitude):** $r = |z| = \sqrt{x^2 + y^2} \ge 0$, the Euclidean distance from the origin to $(x, y)$.
> - **Argument (phase angle):** $\theta = \arg(z)$, measured counterclockwise from the positive real axis, satisfying $x = r\cos\theta$, $y = r\sin\theta$, and $\tan\theta = y/x$ adjusted for the quadrant of $(x, y)$ as established in [[Plane and Spherical Trigonometry]].
>
> *(Capote & Mandawe Ch. 10, pp. 244-246; AERC Day 02, pp. 1-2)*

### 1.2 Rectangular, polar, and exponential forms; complex arithmetic

Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$ (with $\theta$ in **radians**) unifies four notations for the same complex number:

$$z = x + iy = r(\cos\theta + i\sin\theta) = r\angle\theta = r e^{i\theta}$$

Two complex numbers are equal if and only if both their real parts and their imaginary parts match ($x_1 + iy_1 = x_2 + iy_2 \iff x_1 = x_2$ and $y_1 = y_2$). Arithmetic follows directly from the form chosen *(Capote & Mandawe Ch. 10, pp. 244-246; AERC Day 02, p. 1)*:

| Operation | Rectangular form ($x + iy$) | Polar / exponential form ($r e^{i\theta}$) | Geometric meaning |
|---|---|---|---|
| Addition / subtraction | $(x_1 \pm x_2) + i(y_1 \pm y_2)$ | Convert to rectangular first | Parallelogram vector sum |
| Multiplication | $(x_1 x_2 - y_1 y_2) + i(x_1 y_2 + x_2 y_1)$ | $r_1 r_2 e^{i(\theta_1 + \theta_2)} = (r_1 r_2)\angle(\theta_1 + \theta_2)$ | Scale by $r_2$, rotate by $\theta_2$ |
| Division ($z_2 \neq 0$) | $\frac{(x_1 + iy_1)(x_2 - iy_2)}{x_2^2 + y_2^2}$ | $\frac{r_1}{r_2} e^{i(\theta_1 - \theta_2)} = \frac{r_1}{r_2}\angle(\theta_1 - \theta_2)$ | Scale by $1/r_2$, rotate by $-\theta_2$ |
| Reciprocal ($z \neq 0$) | $\frac{x - iy}{x^2 + y^2}$ | $\frac{1}{r} e^{-i\theta} = \frac{1}{r}\angle(-\theta)$ | Invert radius, reflect across real axis |

The **triangle inequality** holds in $\mathbb{C}$ just as in $\mathbb{R}^2$ and is used repeatedly in Section 5 to bound contour integrals:

$$\big|\,|z_1| - |z_2|\,\big| \le |z_1 \pm z_2| \le |z_1| + |z_2|$$

### 1.3 De Moivre's theorem, powers, and $n$-th roots

Multiplying $z = r e^{i\theta}$ by itself $n$ times multiplies the modulus $n$ times and adds the angle $n$ times. That yields **De Moivre's theorem** for any integer $n$ *(Capote & Mandawe Ch. 10, pp. 246-247; AERC Day 02, p. 2)*:

$$z^n = [r(\cos\theta + i\sin\theta)]^n = r^n[\cos(n\theta) + i\sin(n\theta)] = r^n \angle(n\theta) = r^n e^{in\theta}$$

Setting $r = 1$ yields $(\cos\theta + i\sin\theta)^n = \cos(n\theta) + i\sin(n\theta)$, which generates multiple-angle identities (such as $\cos 3\theta$ and $\sin 3\theta$) by binomial expansion and equating real and imaginary parts.

For fractional exponents $z^{1/n}$ (solving $w^n = z$ for positive integer $n$), remember that $z$ is unchanged when we add integer multiples of $360^\circ$ ($2\pi\text{ rad}$) to its angle: $z = r e^{i(\theta + 2\pi k)}$. Dividing the angle by $n$ produces **exactly $n$ distinct $n$-th roots** as $k$ runs from $0$ to $n - 1$ *(Capote & Mandawe Ch. 10, pp. 247-248; AERC Day 02, p. 2)*:

$$w_k = r^{1/n}\left[\cos\left(\frac{\theta + 360^\circ k}{n}\right) + i\sin\left(\frac{\theta + 360^\circ k}{n}\right)\right] = r^{1/n}\angle\left(\frac{\theta + 360^\circ k}{n}\right), \qquad k = 0, 1, \dots, n - 1$$

At $k = n$, the angle advances by $360^\circ$ and repeats $w_0$. All $n$ roots form the vertices of a regular $n$-gon inscribed in the circle $|w| = r^{1/n}$. When $z = 1$, these are the **$n$-th roots of unity** $\omega_k = e^{i 2\pi k / n}$, which satisfy $\sum_{k=0}^{n-1} \omega_k = 0$ for every $n \ge 2$ (their vector sum sits at the centroid of the regular polygon, the origin).

![[cmplx-01-argand-forms-demoivre.webp|480]]
*Left: rectangular, polar, exponential, and conjugate representations of $z$ on the Argand plane. Right: the four fourth roots of $z = -4\sqrt{3} + 4i = 8\angle 150^\circ$ inscribed on the circle $|w| = 8^{1/4} \approx 1.682$ with $90^\circ$ spacing (Worked Example 1e).*

> [!example] Worked Example 1. Quotient rationalization, exponential product, De Moivre power, cube roots, and fourth roots (AERC Day 02, p. 2; Capote & Mandawe Ch. 10, pp. 247-248)
> **(a)** Rationalize $\frac{6 + 2.5i}{3 + 4i}$.
> **(b)** Compute $(2 - 2i)\left(\sqrt{32}\,e^{i\pi/4}\right)$.
> **(c)** Evaluate $(2 - 3i)^6$.
> **(d)** Find all three cube roots of $z = 8\angle 60^\circ$.
> **(e)** Find all four fourth roots of $z = -4\sqrt{3} + 4i$.
>
> **Basis:** Conjugate rationalization, exponential multiplication, and De Moivre's theorem.
>
> **Part (a): Rationalizing a complex quotient**
> Multiply numerator and denominator by the conjugate of the denominator, $3 - 4i$:
> $$\frac{6 + 2.5i}{3 + 4i} \cdot \frac{3 - 4i}{3 - 4i} = \frac{(18 + 10) + (-24 + 7.5)i}{3^2 + 4^2} = \frac{28 - 16.5i}{25} = 1.12 - 0.66i$$
>
> **Part (b): Product in exponential form**
> Convert $2 - 2i$ (Quadrant IV) to exponential form:
> $r_1 = \sqrt{2^2 + (-2)^2} = \sqrt{8} = 2\sqrt{2}$, $\theta_1 = \arctan(-2/2) = -\pi/4\text{ rad}$.
> Multiply moduli and add angles (noting $\sqrt{32} = 4\sqrt{2}$):
> $$(2\sqrt{2}\,e^{-i\pi/4})(4\sqrt{2}\,e^{i\pi/4}) = (2\sqrt{2})(4\sqrt{2})\,e^{i(-\pi/4 + \pi/4)} = 16\,e^0 = 16$$
>
> **Part (c): Sixth power by De Moivre's theorem**
> For $2 - 3i$ (Quadrant IV):
> $r = \sqrt{2^2 + (-3)^2} = \sqrt{13}$, $\theta = \arctan(-3/2) = -56.3099^\circ$.
> Apply De Moivre's theorem:
> $$(2 - 3i)^6 = (\sqrt{13})^6 \angle(6 \times (-56.3099^\circ)) = 2{,}197\angle(-337.8596^\circ) = 2{,}197\angle 22.1404^\circ$$
> Convert back to rectangular form:
> $x = 2{,}197\cos(22.1404^\circ) = 2{,}035$, $y = 2{,}197\sin(22.1404^\circ) = 828$.
> Thus $(2 - 3i)^6 = 2{,}035 + 828i$ (exact integers).
>
> **Part (d): Cube roots of $8\angle 60^\circ$**
> Root modulus: $8^{1/3} = 2$. Starting angle: $60^\circ / 3 = 20^\circ$. Angular spacing: $360^\circ / 3 = 120^\circ$.
> General form: $w_k = 2[\cos(20^\circ + 120^\circ k) + i\sin(20^\circ + 120^\circ k)]$ for $k = 0, 1, 2$.
> - $k = 0$: $w_0 = 2\angle 20^\circ = 1.8794 + 0.6840i$
> - $k = 1$: $w_1 = 2\angle 140^\circ = -1.5321 + 1.2856i$
> - $k = 2$: $w_2 = 2\angle 260^\circ = -0.3473 - 1.9696i$
>
> **Part (e): Fourth roots of $-4\sqrt{3} + 4i$**
> Point $(-4\sqrt{3}, 4)$ lies in Quadrant II:
> $r = \sqrt{(-4\sqrt{3})^2 + 4^2} = \sqrt{48 + 16} = 8$
> $\theta = 180^\circ - \arctan\!\left(\frac{4}{4\sqrt{3}}\right) = 180^\circ - 30^\circ = 150^\circ$
> Root modulus: $8^{1/4} \approx 1.6818$. Starting angle: $150^\circ / 4 = 37.5^\circ$. Spacing: $360^\circ / 4 = 90^\circ$.
> - $k = 0$: $w_0 = 1.6818\angle 37.5^\circ = 1.3343 + 1.0238i$
> - $k = 1$: $w_1 = 1.6818\angle 127.5^\circ = -1.0238 + 1.3343i$
> - $k = 2$: $w_2 = 1.6818\angle 217.5^\circ = -1.3343 - 1.0238i$
> - $k = 3$: $w_3 = 1.6818\angle 307.5^\circ = 1.0238 - 1.3343i$
>
> > [!success] Answer
> > **(a)** $1.12 - 0.66i$; **(b)** $16$; **(c)** $2{,}035 + 828i$; **(d)** $2[\cos(20^\circ + 120^\circ k) + i\sin(20^\circ + 120^\circ k)]$ ($k = 0, 1, 2$); **(e)** $1.682\angle 37.5^\circ,\; 1.682\angle 127.5^\circ,\; 1.682\angle 217.5^\circ,\; 1.682\angle 307.5^\circ$.

## 2. Elementary complex functions, logarithms, and branch cuts

> [!tip] Quick fact
> - The complex exponential $e^z = e^x(\cos y + i\sin y)$ is **never zero** and is periodic with imaginary period $2\pi i$ ($e^{z + 2\pi i} = e^z$).
> - In $\ln z = \ln r + i(\theta + 2\pi k)$ and $e^{i\theta}$, the angle $\theta$ **must be in radians**, never degrees.
> - Standard complex analysis fixes the **principal branch** $\operatorname{Ln} z = \ln r + i\operatorname{Arg} z$ on $-\pi < \operatorname{Arg} z \le \pi$; some Philippine board reviewers use $0 \le \theta < 2\pi$. Check printed MCQ options when $\operatorname{Im}(z) < 0$.
> - Unlike real sine and cosine, $|\sin z|$ and $|\cos z|$ are **unbounded** in $\mathbb{C}$ because $\cosh y$ and $\sinh y$ grow exponentially with $|y|$.

### 2.1 Complex exponential, periodicity, and mapping properties

For $z = x + iy$, the **complex exponential** is defined so that it preserves the real exponential law $e^{z_1 + z_2} = e^{z_1} e^{z_2}$ and reduces to Euler's formula on the imaginary axis:

$$e^z = e^{x + iy} = e^x(\cos y + i\sin y)$$

Two properties separate $e^z$ from the real exponential $e^x$:
- **Modulus and argument:** $|e^z| = e^x > 0$ (so $e^z \neq 0$ for all finite $z \in \mathbb{C}$) and $\arg(e^z) = y + 2\pi k$.
- **Purely imaginary periodicity:** shifting $z$ vertically by $2\pi i$ leaves $e^z$ unchanged: $e^{z + 2\pi i} = e^z$. Geometrically, $w = e^z$ maps every horizontal strip of height $2\pi$ (such as $-\pi < y \le \pi$) onto the entire punctured $w$-plane $\mathbb{C} \setminus \{0\}$.

### 2.2 Multi-valued complex logarithm, principal branch, and complex powers

Because $e^z$ repeats every $2\pi i$, its inverse $\ln z$ (solving $e^w = z$ for $z \neq 0$) is **infinitely multi-valued**. Writing $z = r e^{i(\theta + 2\pi k)}$ gives *(Capote & Mandawe Ch. 10, pp. 249-250)*:

$$\ln z = \ln r + i(\theta + 2\pi k), \qquad k \in \mathbb{Z}$$

> [!info] Principal logarithm, branch point, and branch cut
> Restricting the argument to the **principal argument** $-\pi < \operatorname{Arg} z \le \pi$ selects a single-valued function called the **principal logarithm**:
>
> Formula: $\operatorname{Ln} z = \ln|z| + i\operatorname{Arg} z$
>
> - **Branch point:** $z = 0$, because traversing any small closed loop around $0$ increases $\arg z$ by $2\pi$ and moves $\ln z$ onto a different sheet (a different integer $k$).
> - **Branch cut:** the non-positive real ray $(-\infty, 0]$, where $\operatorname{Arg} z$ jumps discontinuously from $+\pi$ (approaching from above) to $-\pi$ (approaching from below). Everywhere off this ray, $\operatorname{Ln} z$ is analytic with derivative $\frac{d}{dz}\operatorname{Ln} z = \frac{1}{z}$.
>
> *(Kreyszig Ch. 13.7; [[Advanced math- matrices, vectors & complex numbers]] Section 4.3)*

> [!warning] Convention split on principal $\operatorname{Ln} z$
> Modern complex analysis textbooks (Kreyszig, Brown & Churchill) define $\operatorname{Ln} z$ on $-\pi < \operatorname{Arg} z \le \pi$, whereas some older Philippine board reviewers use $0 \le \theta < 2\pi$.[^log-branch] For any point in Quadrant III or IV, the two conventions differ by $2\pi i$ in the imaginary part. Compute $-\pi < \operatorname{Arg} z \le \pi$ first, and add $2\pi i$ only if the exam options clearly use the $[0, 2\pi)$ branch.

General **complex powers** $z^c$ (for $z \neq 0$ and any $c \in \mathbb{C}$) are defined through the exponential and logarithm:

$$z^c = e^{c \ln z} = e^{c[\ln r + i(\theta + 2\pi k)]}, \qquad \text{principal value: } e^{c\operatorname{Ln} z}$$

Caution: the real identity $\ln(z_1 z_2) = \ln z_1 + \ln z_2$ holds for the **set** of all values, not always for the principal value $\operatorname{Ln}$ (for example, $\operatorname{Ln}[(-1)(-1)] = \operatorname{Ln}(1) = 0$, whereas $\operatorname{Ln}(-1) + \operatorname{Ln}(-1) = i\pi + i\pi = 2\pi i$).

### 2.3 Complex trigonometric, hyperbolic, and inverse functions

Solving Euler's formulas $e^{iz} = \cos z + i\sin z$ and $e^{-iz} = \cos z - i\sin z$ for $\sin z$ and $\cos z$ extends trigonometry to all $z \in \mathbb{C}$ *(Capote & Mandawe Ch. 10, pp. 250-252)*:

$$\sin z = \frac{e^{iz} - e^{-iz}}{2i}, \qquad \cos z = \frac{e^{iz} + e^{-iz}}{2}$$

Setting $z = iy$ reveals the bridge between circular and hyperbolic functions:

$$\cos(iy) = \cosh y, \qquad \sin(iy) = i\sinh y, \qquad \cosh(iy) = \cos y, \qquad \sinh(iy) = i\sin y$$

Applying the angle-addition formulas from [[Plane and Spherical Trigonometry]] to $z = x + iy$ gives the direct evaluation formulas (with $x$ in **radians**):

$$\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y$$

$$\cos(x + iy) = \cos x\cosh y - i\sin x\sinh y$$

Taking the modulus squared yields $|\sin z|^2 = \sin^2 x + \sinh^2 y$ and $|\cos z|^2 = \cos^2 x + \sinh^2 y$. Both grow like $\frac{1}{2}e^{|y|}$ as $|y| \to \infty$, so complex equations like $\cos z = 2$ have solutions even though real $\cos x$ never exceeds $1$. The identity $\sin^2 z + \cos^2 z = 1$ still holds for all $z \in \mathbb{C}$, and the zeros of $\sin z$ and $\cos z$ remain purely real ($z = n\pi$ and $z = \frac{\pi}{2} + n\pi$).

Solving $w = \sin z$, $w = \cos z$, and $w = \tan z$ as quadratic equations in $e^{iz}$ yields the logarithmic forms of the **inverse complex trigonometric functions** *(Capote & Mandawe Ch. 10, p. 251)*:

$$\arcsin z = -i\ln\!\left(iz \pm \sqrt{1 - z^2}\right), \qquad \arccos z = -i\ln\!\left(z \pm \sqrt{z^2 - 1}\right), \qquad \arctan z = \frac{i}{2}\ln\!\left(\frac{1 - iz}{1 + iz}\right)$$

![[cmplx-02-branch-cut-riemann-trig.webp|480]]
*Left: principal branch cut of $\operatorname{Ln} z$ along $(-\infty, 0]$ contrasting $\operatorname{Arg}(1 - i\sqrt{3}) = -\pi/3$ with the alternate $[0, 2\pi)$ angle $5\pi/3$. Right: exponential growth of $|\sin(x + iy)|$ off the real axis compared to the real bound $|\sin x| \le 1$.*

> [!example] Worked Example 2. Complex logarithm, complex powers, complex sine, and solving $\cos z = 2$ (Capote & Mandawe Ch. 10, pp. 249-251)
> **(a)** Find the principal value of $\operatorname{Ln}(1 - i\sqrt{3})$.
> **(b)** Find all values and the principal value of $i^i$, and the principal value of $(1 + i)^i$.
> **(c)** Evaluate $\sin(0.94 + 0.43i)$.
> **(d)** Solve $\cos z = 2$ for all complex $z$.
>
> **Basis:** Standard principal branch $-\pi < \operatorname{Arg} z \le \pi$ and radian measure for trigonometric functions.
>
> **Part (a): Principal value of $\operatorname{Ln}(1 - i\sqrt{3})$**
> $r = \sqrt{1^2 + (-\sqrt{3})^2} = 2$.
> Point $(1, -\sqrt{3})$ lies in Quadrant IV, so $\operatorname{Arg}(1 - i\sqrt{3}) = -\pi/3\text{ rad}$.
> $$\operatorname{Ln}(1 - i\sqrt{3}) = \ln 2 + i\left(-\frac{\pi}{3}\right) = 0.6931 - 1.0472i$$
>
> **Part (b): Complex powers $i^i$ and $(1 + i)^i$**
> For $i = 1 \cdot e^{i(\pi/2 + 2\pi k)}$:
> $$\ln(i) = \ln 1 + i\left(\frac{\pi}{2} + 2\pi k\right) = i\left(\frac{\pi}{2} + 2\pi k\right)$$
> $$i^i = e^{i\ln(i)} = e^{i^2(\pi/2 + 2\pi k)} = e^{-(\pi/2 + 2\pi k)}, \qquad k \in \mathbb{Z}$$
> Every value of $i^i$ is purely real; the principal value ($k = 0$) is $e^{-\pi/2} \approx 0.2079$.
>
> For $1 + i$ (Quadrant I): $r = \sqrt{2}$, $\operatorname{Arg}(1 + i) = \pi/4$.
> $$\operatorname{Ln}(1 + i) = \ln\sqrt{2} + i\frac{\pi}{4} = \frac{1}{2}\ln 2 + i\frac{\pi}{4}$$
> $$(1 + i)^i = e^{i\left(\frac{1}{2}\ln 2 + i\frac{\pi}{4}\right)} = e^{-\pi/4} e^{i\left(\frac{1}{2}\ln 2\right)} = e^{-\pi/4}\left[\cos\!\left(\frac{1}{2}\ln 2\right) + i\sin\!\left(\frac{1}{2}\ln 2\right)\right]$$
> Using $e^{-\pi/4} = 0.4559$, $\frac{1}{2}\ln 2 = 0.3466\text{ rad}$, $\cos(0.3466) = 0.9405$, $\sin(0.3466) = 0.3397$:
> $$(1 + i)^i = 0.4559(0.9405 + 0.3397i) = 0.4288 + 0.1549i$$
>
> **Part (c): Evaluating $\sin(0.94 + 0.43i)$**
> $$\sin(0.94 + 0.43i) = \sin(0.94)\cosh(0.43) + i\cos(0.94)\sinh(0.43)$$
> With $0.94$ in radians: $\sin(0.94) = 0.8076$, $\cos(0.94) = 0.5898$, $\cosh(0.43) = 1.0939$, $\sinh(0.43) = 0.4434$.
> $$\sin(0.94 + 0.43i) = (0.8076)(1.0939) + i(0.5898)(0.4434) = 0.8834 + 0.2615i$$
>
> **Part (d): Solving $\cos z = 2$**
> Write $\cos z = \frac{e^{iz} + e^{-iz}}{2} = 2$ and let $w = e^{iz}$:
> $$w^2 - 4w + 1 = 0 \implies w = \frac{4 \pm \sqrt{16 - 4}}{2} = 2 \pm \sqrt{3}$$
> Note that $2 - \sqrt{3} = (2 + \sqrt{3})^{-1}$, so $\ln(2 \pm \sqrt{3}) = \pm\ln(2 + \sqrt{3}) \approx \pm 1.3170$.
> Since $e^{iz} = 2 \pm \sqrt{3} > 0$:
> $$iz = \ln(2 \pm \sqrt{3}) + i(2\pi k) = \pm\ln(2 + \sqrt{3}) + 2\pi k i$$
> Divide by $i$ (multiplying by $-i$):
> $$z = 2\pi k \mp i\ln(2 + \sqrt{3}) = 2\pi k \pm 1.3170i, \qquad k \in \mathbb{Z}$$
>
> > [!success] Answer
> > **(a)** $0.6931 - 1.0472i$ (on $-\pi < \theta \le \pi$; see footnote for $[0, 2\pi)$); **(b)** $i^i = e^{-(\pi/2 + 2\pi k)}$ (principal: $0.2079$) and $(1 + i)^i = 0.4288 + 0.1549i$; **(c)** $0.8834 + 0.2615i$; **(d)** $z = 2\pi k \pm 1.3170i$ ($k \in \mathbb{Z}$).

## 3. Analytic functions, Cauchy-Riemann equations, and conformal mapping

> [!tip] Quick fact
> - A function $f(z) = u(x,y) + iv(x,y)$ with continuous first partial derivatives on a domain $D$ is **analytic** on $D$ if and only if the **Cauchy-Riemann equations** hold: $u_x = v_y$ and $u_y = -v_x$.
> - When analytic, $f'(z) = u_x + iv_x = v_y - iu_y$, and both $u$ and $v$ are **harmonic** ($\nabla^2 u = u_{xx} + u_{yy} = 0$, $\nabla^2 v = 0$).
> - Level curves $u(x,y) = c_1$ and $v(x,y) = c_2$ intersect **orthogonally** wherever $f'(z) \neq 0$, matching equipotentials and streamlines in 2D ideal fluid flow or isotherms and heat-flux lines in steady-state 2D conduction.
> - A non-analytic function like $f(z) = \bar{z}$ or $f(z) = |z|^2$ fails Cauchy-Riemann everywhere except possibly at isolated points ($|z|^2$ is differentiable only at $z = 0$ and analytic nowhere).

### 3.1 Complex differentiability vs. real differentiability

For a real function $g(x)$, the limit $\lim_{\Delta x \to 0} [g(x_0 + \Delta x) - g(x_0)]/\Delta x$ only needs to agree from two directions (left and right). For a complex function $f(z) = u(x,y) + iv(x,y)$, the increment $\Delta z = \Delta x + i\Delta y$ can approach $0$ along **infinitely many paths** in the plane:

$$f'(z_0) = \lim_{\Delta z \to 0} \frac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$$

That single requirement is far stricter than real differentiability. Approaching along the real axis ($\Delta z = \Delta x$, $\Delta y = 0$) gives $f'(z_0) = u_x + iv_x$. Approaching along the imaginary axis ($\Delta z = i\Delta y$, $\Delta x = 0$) gives:

$$f'(z_0) = \lim_{\Delta y \to 0} \frac{\Delta u + i\Delta v}{i\Delta y} = \frac{1}{i}(u_y + iv_y) = v_y - iu_y$$

Equating real and imaginary parts of these two directional limits forces the Cauchy-Riemann equations.

> [!info] Analytic (holomorphic) and entire functions
> A function $f(z)$ is **analytic** (holomorphic) at $z_0$ if it is complex-differentiable not only at $z_0$, but throughout some open disk $|z - z_0| < \delta$ around $z_0$. A function analytic at every finite point of $\mathbb{C}$ is **entire** (polynomials, $e^z$, $\sin z$, $\cos z$, $\sinh z$, $\cosh z$).
>
> *(Kreyszig Ch. 13.3; [[Advanced math- matrices, vectors & complex numbers]] Section 5.1)*

### 3.2 Cauchy-Riemann equations (Cartesian and polar) and harmonic conjugates

> [!info] Cauchy-Riemann equations
> Let $f(z) = u(x,y) + iv(x,y)$ have continuous first partial derivatives on an open domain $D$. Then $f$ is analytic on $D$ if and only if:
>
> - **Cartesian form:** $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}$ and $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$
> - **Polar form** ($z = r e^{i\theta}$, $r > 0$): $\frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial \theta}$ and $\frac{\partial v}{\partial r} = -\frac{1}{r}\frac{\partial u}{\partial \theta}$
> - **Derivative when analytic:** $f'(z) = u_x + iv_x = v_y - iu_y = e^{-i\theta}(u_r + iv_r)$.
>
> *(Kreyszig Ch. 13.4)*

Differentiating $u_x = v_y$ with respect to $x$ and $u_y = -v_x$ with respect to $y$ (using equality of mixed partials $v_{yx} = v_{xy}$) gives:

$$u_{xx} + u_{yy} = \nabla^2 u = 0, \qquad v_{xx} + v_{yy} = \nabla^2 v = 0$$

Thus the real and imaginary parts of every analytic function automatically solve **Laplace's equation**. Given a harmonic function $u(x,y)$ on a simply connected domain, its **harmonic conjugate** $v(x,y)$ is recovered up to an additive real constant $C$ by integrating $v_y = u_x$ with respect to $y$ and matching $v_x = -u_y$. Taking the dot product of their gradients confirms orthogonality:

$$\nabla u \cdot \nabla v = u_x v_x + u_y v_y = u_x(-u_y) + u_y(u_x) = 0$$

### 3.3 Conformal mapping, Möbius transformations, and 2D engineering fields

Because $f'(z_0)$ is a single complex number $R e^{i\alpha}$ (independent of approach direction), near $z_0$ the map acts like $f(z) \approx f(z_0) + R e^{i\alpha}(z - z_0)$: every tiny tangent vector at $z_0$ is scaled by $R = |f'(z_0)|$ and rotated by the same angle $\alpha = \arg f'(z_0)$. Wherever $f'(z_0) \neq 0$, an analytic map is **conformal**: it preserves both the magnitude and orientation (sense) of the angle between any two intersecting curves. At a **critical point** where $f'(z_0) = 0$, angles are multiplied by an integer factor (for $w = z^2$ at $z = 0$, $f'(0) = 0$ and angles double).

In mechanical engineering, conformal maps solve 2D boundary-value problems for Laplace's equation ($\nabla^2 \phi = 0$) by transforming a difficult physical geometry into a simple half-plane or strip, solving there, and mapping back:
- **2D steady-state heat conduction:** isotherms ($T = \text{const}$) and adiabats / heat-flux lines form orthogonal harmonic conjugate families.
- **2D incompressible, irrotational (potential) flow:** the complex potential $F(z) = \Phi(x,y) + i\Psi(x,y)$ pairs the velocity potential $\Phi$ with the stream function $\Psi$, and the complex velocity is $F'(z) = u_x - i u_y$. For example, $F(z) = A z^2$ gives stagnation-point corner flow in the first quadrant, and the **Joukowsky transformation** $w = z + c^2/z$ maps a circular cylinder in potential flow onto an airfoil profile.

A **Möbius (linear fractional) transformation** $w = \frac{az + b}{cz + d}$ (with $ad - bc \neq 0$) is conformal everywhere except $z = -d/c$, maps circles and straight lines to circles and straight lines, and is uniquely determined by specifying the images of any **three distinct points** $(z_1, z_2, z_3) \mapsto (w_1, w_2, w_3)$ via the **cross-ratio invariance**:

$$\frac{(w - w_1)(w_2 - w_3)}{(w - w_3)(w_2 - w_1)} = \frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)}$$

![[cmplx-03-cauchy-riemann-conformal-flow.webp|480]]
*Left: orthogonal harmonic families of $f(z) = z^2$, modeling 2D corner potential flow with equipotentials $u = x^2 - y^2 = c_1$ and streamlines $v = 2xy = c_2$. Right: conformal image of Cartesian grid lines under $w = z^2$, which preserves $90^\circ$ intersections at $z_0 = 1 + i \mapsto w_0 = 2i$.*

> [!example] Worked Example 3. Cauchy-Riemann test, harmonic conjugate construction, and Möbius map (Kreyszig Ch. 13.4, 17.2)
> **(a)** Test $f_1(z) = |z|^2 = x^2 + y^2$ for differentiability and analyticity.
> **(b)** Verify that $u(x,y) = x^3 - 3xy^2 + 2x$ is harmonic, find its harmonic conjugate $v(x,y)$ with $v(0,0) = 0$, and express $f(z) = u + iv$ in terms of $z$.
> **(c)** Find the Möbius transformation that maps $z_1 = 0 \mapsto 1$, $z_2 = 1 \mapsto i$, and $z_3 = \infty \mapsto -1$.
>
> **Basis:** Cartesian Cauchy-Riemann equations and cross-ratio invariance.
>
> **Part (a): Testing $f_1(z) = |z|^2$**
> Identify $u(x,y) = x^2 + y^2$ and $v(x,y) = 0$.
> Compute partials: $u_x = 2x$, $u_y = 2y$, $v_x = 0$, $v_y = 0$.
> Cauchy-Riemann requires $2x = 0$ and $2y = 0$, which hold **only at the single point $(0, 0)$**.
> Therefore $f_1(z) = |z|^2$ is complex-differentiable at $z = 0$ ($f_1'(0) = 0$), but because no open disk around $0$ satisfies Cauchy-Riemann, it is **nowhere analytic**.
>
> **Part (b): Harmonic conjugate of $u(x,y) = x^3 - 3xy^2 + 2x$**
> Step 1: Verify $\nabla^2 u = 0$:
> $u_x = 3x^2 - 3y^2 + 2 \implies u_{xx} = 6x$; $u_y = -6xy \implies u_{yy} = -6x$.
> $u_{xx} + u_{yy} = 6x - 6x = 0$, so $u$ is harmonic everywhere.
>
> Step 2: Integrate $v_y = u_x = 3x^2 - 3y^2 + 2$ with respect to $y$:
> $$v(x,y) = 3x^2 y - y^3 + 2y + h(x)$$
>
> Step 3: Differentiate with respect to $x$ and match $v_x = -u_y = 6xy$:
> $v_x = 6xy + h'(x) = 6xy \implies h'(x) = 0 \implies h(x) = C$.
> Applying $v(0,0) = 0$ gives $C = 0$, so $v(x,y) = 3x^2 y - y^3 + 2y$.
>
> Step 4: Express $f(z)$ in terms of $z$ (Milne-Thomson shortcut: set $x = z, y = 0$):
> $f(z) = u(z, 0) + iv(z, 0) = (z^3 + 2z) + i(0) = z^3 + 2z$.
> Quick check: $(x + iy)^3 + 2(x + iy) = (x^3 - 3xy^2 + 2x) + i(3x^2 y - y^3 + 2y)$.
>
> **Part (c): Möbius map $(0, 1, \infty) \mapsto (1, i, -1)$**
> Write $w = \frac{az + b}{cz + d}$.
> Since $z \to \infty \implies w = a/c = -1$, set $a = -c$, so $w = \frac{-cz + b}{cz + d} = \frac{-z + \beta}{z + \delta}$ (dividing by $c \neq 0$).
> At $z = 0$: $w = \beta / \delta = 1 \implies \beta = \delta$.
> At $z = 1$: $w = \frac{-1 + \delta}{1 + \delta} = i \implies -1 + \delta = i + i\delta \implies \delta(1 - i) = 1 + i$.
> Solve for $\delta$: $\delta = \frac{1 + i}{1 - i} = \frac{(1 + i)^2}{2} = \frac{2i}{2} = i$, so $\beta = i$.
> Thus $w(z) = \frac{-z + i}{z + i}$.
>
> > [!success] Answer
> > **(a)** Differentiable only at $z = 0$; analytic nowhere. **(b)** $v(x,y) = 3x^2 y - y^3 + 2y$ and $f(z) = z^3 + 2z$. **(c)** $w = \frac{-z + i}{z + i}$.

## 4. Complex power series, Laurent series, and classification of singularities

> [!tip] Quick fact
> - Every function analytic on an open disk $|z - z_0| < R$ equals its **Taylor series** on that disk, and $R$ equals the distance from $z_0$ to the **nearest singularity** of $f(z)$ in $\mathbb{C}$.
> - On an **annulus** $r_1 < |z - z_0| < r_2$ where $f(z)$ is analytic, $f(z)$ expands uniquely into a **Laurent series** with both non-negative powers (analytic part) and negative powers (principal part).
> - The **residue** $\operatorname{Res}(f, z_0)$ is defined as $b_1$, the coefficient of $(z - z_0)^{-1}$ in the Laurent series around $z_0$.
> - Always expand rational functions in Laurent series by **partial fractions** (from [[Techniques of Integration]]) plus the geometric series $\frac{1}{1 - q} = \sum_{n=0}^{\infty} q^n$ with $|q| < 1$.

### 4.1 Complex Taylor series and radius of convergence

A real function like $g(x) = \frac{1}{1 + x^2}$ is infinitely smooth on the entire real line, yet its Maclaurin series $\sum (-1)^n x^{2n}$ mysteriously stops converging at $|x| = 1$. Complex analysis explains why: in $\mathbb{C}$, $f(z) = \frac{1}{1 + z^2}$ has poles at $z = \pm i$, whose distance from $z_0 = 0$ is $R = 1$.

A complex power series $\sum_{n=0}^{\infty} a_n(z - z_0)^n$ converges absolutely inside its **disk of convergence** $|z - z_0| < R$ and diverges outside $|z - z_0| > R$, where the radius of convergence $R$ is given by the ratio test $R = \lim_{n \to \infty} |a_n / a_{n+1}|$ (when the limit exists) or the Cauchy-Hadamard formula $1/R = \limsup_{n \to \infty} |a_n|^{1/n}$. If $f(z)$ is analytic inside $|z - z_0| < R$, its Taylor expansion is:

$$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \frac{f^{(n)}(z_0)}{n!}$$

Standard Maclaurin series valid for all $z \in \mathbb{C}$ ($R = \infty$):
- $e^z = \sum_{n=0}^{\infty} \frac{z^n}{n!} = 1 + z + \frac{z^2}{2!} + \frac{z^3}{3!} + \cdots$
- $\sin z = \sum_{n=0}^{\infty} \frac{(-1)^n z^{2n+1}}{(2n+1)!} = z - \frac{z^3}{3!} + \frac{z^5}{5!} - \cdots$
- $\cos z = \sum_{n=0}^{\infty} \frac{(-1)^n z^{2n}}{(2n)!} = 1 - \frac{z^2}{2!} + \frac{z^4}{4!} - \cdots$
- Geometric series (valid for $|z| < 1$): $\frac{1}{1 - z} = \sum_{n=0}^{\infty} z^n = 1 + z + z^2 + \cdots$

### 4.2 Laurent series expansions on concentric annuli

When $f(z)$ fails to be analytic at $z_0$ (or has singularities between concentric circles centered at $z_0$), Taylor's theorem no longer applies on the disk, but **Laurent's theorem** expands $f(z)$ uniquely on any annulus $r_1 < |z - z_0| < r_2$ where $f(z)$ is analytic *(Kreyszig Ch. 16.1)*:

$$f(z) = \underbrace{\sum_{n=0}^{\infty} a_n (z - z_0)^n}_{\text{analytic part}} + \underbrace{\sum_{n=1}^{\infty} \frac{b_n}{(z - z_0)^n}}_{\text{principal part}}$$

The coefficients are formally given by contour integrals around any positively oriented simple closed curve $C$ inside the annulus:

$$a_n = \frac{1}{2\pi i}\oint_C \frac{f(\zeta)}{(\zeta - z_0)^{n+1}}\,d\zeta, \qquad b_n = \frac{1}{2\pi i}\oint_C f(\zeta)(\zeta - z_0)^{n-1}\,d\zeta$$

In practice, you rarely evaluate those integrals to find a Laurent series. Because the Laurent series on a given annulus is **unique**, any algebraic manipulation (partial fractions, geometric series factoring so $|q| < 1$, or substituting $1/z$ into a known Maclaurin series) automatically yields the exact Laurent series.

### 4.3 Isolated singularities, zeros, and poles

A point $z_0$ is an **isolated singularity** of $f(z)$ if $f$ is not analytic at $z_0$ but is analytic on some punctured disk $0 < |z - z_0| < R$. The principal part of the Laurent series on that punctured disk classifies $z_0$ into one of three exhaustive types *(Kreyszig Ch. 16.2; [[Advanced math- matrices, vectors & complex numbers]] Section 5.2)*:

| Singularity Type at $z_0$ | Principal Part | Behavior as $z \to z_0$ | Prototype Example |
|---|---|---|---|
| **Removable singularity** | Zero negative powers ($b_n = 0$ for all $n \ge 1$) | $\lim_{z \to z_0} f(z)$ exists and is finite | $\frac{\sin z}{z} = 1 - \frac{z^2}{6} + \cdots$ at $z = 0$ |
| **Pole of order $m$** | Finite negative powers ending at $b_m \neq 0$ | $|f(z)| \to \infty$ as $z \to z_0$ | $\frac{e^z - 1}{z^3} = \frac{1}{z^2} + \frac{1}{2z} + \cdots$ ($m = 2$) |
| **Essential singularity** | Infinitely many nonzero $b_n$ | Approaches **every** complex value arbitrarily closely (Casorati-Weierstrass) | $e^{1/z} = 1 + \frac{1}{z} + \frac{1}{2!z^2} + \cdots$ at $z = 0$ |

Zeros and poles are reciprocals of each other: if $g(z)$ has a zero of order $m$ at $z_0$ (meaning $g(z_0) = g'(z_0) = \dots = g^{(m-1)}(z_0) = 0$ and $g^{(m)}(z_0) \neq 0$), then $1/g(z)$ has a pole of order $m$ at $z_0$. For a quotient $p(z)/q(z)$ where $p$ has a zero of order $k$ and $q$ has a zero of order $m$ at $z_0$:
- If $k \ge m$: $z_0$ is a **removable singularity**.
- If $k < m$: $z_0$ is a **pole of order $m - k$**.

![[cmplx-04-laurent-annuli-singularities.webp|480]]
*Left: the three concentric domains of convergence of $f(z) = \frac{1}{(z - 1)(z - 2)}$ centered at $z_0 = 0$ (Worked Example 4a). Right: modulus growth near $z_0 = 0$ contrasting a removable singularity, a simple pole, and a double pole.*

> [!example] Worked Example 4. Laurent series on concentric annuli and classifying singularities (Kreyszig Ch. 16.1-16.2)
> **(a)** Find the Taylor or Laurent series of $f(z) = \frac{1}{(z - 1)(z - 2)}$ centered at $z_0 = 0$ on each of the three regions: (i) $|z| < 1$, (ii) $1 < |z| < 2$, and (iii) $|z| > 2$.
> **(b)** Classify the singularity at $z = 0$ and read off $\operatorname{Res}(f, 0)$ for: (i) $\frac{\sin z}{z}$, (ii) $\frac{e^z - 1}{z^3}$, and (iii) $z^2 e^{1/z}$.
>
> **Basis:** Partial fraction decomposition ([[Techniques of Integration]]) and geometric series $\frac{1}{1 - q} = \sum_{n=0}^{\infty} q^n$ valid for $|q| < 1$.
>
> **Part (a): Partial fractions first**
> $$f(z) = \frac{1}{(z - 1)(z - 2)} = \frac{1}{z - 2} - \frac{1}{z - 1}$$
>
> **Region (i): $|z| < 1$** (both $|z| < 1$ and $|z/2| < 1$)
> Rewrite each fraction so $|q| < 1$:
> $-\frac{1}{z - 1} = \frac{1}{1 - z} = \sum_{n=0}^{\infty} z^n$, and $\frac{1}{z - 2} = -\frac{1}{2}\cdot\frac{1}{1 - z/2} = -\sum_{n=0}^{\infty} \frac{z^n}{2^{n+1}}$.
> Combine (pure Taylor series, no negative powers):
> $$f(z) = \sum_{n=0}^{\infty} \left(1 - \frac{1}{2^{n+1}}\right) z^n = \frac{1}{2} + \frac{3}{4}z + \frac{7}{8}z^2 + \cdots$$
>
> **Region (ii): $1 < |z| < 2$** (so $|1/z| < 1$ and $|z/2| < 1$)
> Expand $-\frac{1}{z - 1}$ in powers of $1/z$:
> $-\frac{1}{z - 1} = -\frac{1}{z}\cdot\frac{1}{1 - 1/z} = -\sum_{n=0}^{\infty} \frac{1}{z^{n+1}} = -\sum_{k=1}^{\infty} \frac{1}{z^k}$.
> Keep $\frac{1}{z - 2} = -\sum_{n=0}^{\infty} \frac{z^n}{2^{n+1}}$.
> Combine:
> $$f(z) = -\sum_{k=1}^{\infty} \frac{1}{z^k} - \sum_{n=0}^{\infty} \frac{z^n}{2^{n+1}} = \cdots - \frac{1}{z^2} - \frac{1}{z} - \frac{1}{2} - \frac{z}{4} - \frac{z^2}{8} - \cdots$$
>
> **Region (iii): $|z| > 2$** (both $|1/z| < 1$ and $|2/z| < 1$)
> $\frac{1}{z - 2} = \frac{1}{z}\cdot\frac{1}{1 - 2/z} = \sum_{n=0}^{\infty} \frac{2^n}{z^{n+1}} = \sum_{k=1}^{\infty} \frac{2^{k-1}}{z^k}$.
> Subtract $\frac{1}{z - 1} = \sum_{k=1}^{\infty} \frac{1}{z^k}$:
> $$f(z) = \sum_{k=1}^{\infty} \frac{2^{k-1} - 1}{z^k} = \frac{1}{z^2} + \frac{3}{z^3} + \frac{7}{z^4} + \cdots$$
> (Notice the $k = 1$ term $2^0 - 1 = 0$ cancels.)
>
> **Part (b): Singularity classification and residues at $z = 0$**
> - **(i) $\frac{\sin z}{z} = \frac{1}{z}\left(z - \frac{z^3}{6} + \cdots\right) = 1 - \frac{z^2}{6} + \cdots$:** No negative powers $\implies$ **removable singularity**, $\operatorname{Res} = 0$.
> - **(ii) $\frac{e^z - 1}{z^3} = \frac{1}{z^3}\left(z + \frac{z^2}{2!} + \frac{z^3}{3!} + \cdots\right) = \frac{1}{z^2} + \frac{1}{2z} + \frac{1}{6} + \cdots$:** Highest negative power is $z^{-2}$ $\implies$ **pole of order $2$ (double pole)**, $\operatorname{Res} = b_1 = \frac{1}{2}$.
> - **(iii) $z^2 e^{1/z} = z^2\left(1 + \frac{1}{z} + \frac{1}{2!z^2} + \frac{1}{3!z^3} + \cdots\right) = z^2 + z + \frac{1}{2} + \frac{1}{6z} + \frac{1}{24z^2} + \cdots$:** Infinitely many negative powers $\implies$ **essential singularity**, $\operatorname{Res} = b_1 = \frac{1}{6}$.
>
> > [!success] Answer
> > **(a)** $|z| < 1$: $\sum_{n=0}^{\infty} (1 - 2^{-(n+1)}) z^n$; $1 < |z| < 2$: $-\sum_{k=1}^{\infty} z^{-k} - \sum_{n=0}^{\infty} 2^{-(n+1)} z^n$; $|z| > 2$: $\sum_{k=2}^{\infty} (2^{k-1} - 1) z^{-k}$. **(b)** (i) Removable, $\operatorname{Res} = 0$; (ii) Double pole, $\operatorname{Res} = \frac{1}{2}$; (iii) Essential, $\operatorname{Res} = \frac{1}{6}$.

## 5. Complex contour integration and Cauchy's integral theorems

> [!tip] Quick fact
> - **Fundamental circle integral:** for any circle $|z - z_0| = R$ traversed counterclockwise, $\oint_{|z-z_0|=R} (z - z_0)^n\,dz = 2\pi i$ when $n = -1$, and **$0$ for every other integer $n \neq -1$**.
> - **Cauchy-Goursat Theorem:** if $f(z)$ is analytic on and inside a simple closed contour $C$, then $\oint_C f(z)\,dz = 0$.
> - **Cauchy's Integral Formula:** for $f(z)$ analytic on and inside $C$ and $z_0$ strictly inside $C$, $\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}\,f^{(n)}(z_0)$.
> - **ML-inequality:** if $|f(z)| \le M$ along a curve $C$ of arc length $L$, then $\left|\int_C f(z)\,dz\right| \le M L$.

### 5.1 Contour integrals by parameterization and the ML-inequality

For a piecewise smooth oriented curve $C$ parameterized by $z(t) = x(t) + iy(t)$ on $a \le t \le b$, the **complex contour integral** is defined as:

$$\int_C f(z)\,dz = \int_a^b f(z(t))\,z'(t)\,dt$$

Reversing orientation negates the integral ($\int_{-C} f\,dz = -\int_C f\,dz$). A **positive orientation** on a simple closed contour means traversing it counterclockwise (keeping the interior to the left).

> [!info] ML-inequality (Estimation Lemma)
> If $f(z)$ is continuous on a piecewise smooth curve $C$ of length $L$ and satisfies $|f(z)| \le M$ at every point of $C$, then:
>
> Formula: $\left|\int_C f(z)\,dz\right| \le M L$
>
> Used to prove that integrals over large semicircular arcs $\Gamma_R$ vanish as $R \to \infty$ (Section 6.3).
>
> *(Kreyszig Ch. 14.1)*

### 5.2 Cauchy-Goursat theorem, path independence, and contour deformation

Why does $\oint_C f(z)\,dz$ vanish for analytic functions? Write $f(z)\,dz = (u + iv)(dx + i\,dy) = (u\,dx - v\,dy) + i(v\,dx + u\,dy)$. By Green's theorem in the plane, the two real line integrals become double integrals of $(-v_x - u_y)$ and $(u_x - v_y)$ over the interior of $C$. The Cauchy-Riemann equations make **both integrands identically zero**. Goursat proved the result without even assuming continuity of $f'(z)$:

- **Cauchy-Goursat Theorem:** if $f(z)$ is analytic in a simply connected domain $D$, then $\oint_C f(z)\,dz = 0$ for every simple closed contour $C$ inside $D$.
- **Path independence:** on a simply connected domain where $f$ is analytic, $\int_{z_1}^{z_2} f(z)\,dz = F(z_2) - F(z_1)$ depends only on the endpoints, where $F'(z) = f(z)$.
- **Principle of Deformation of Contours:** if $f(z)$ is analytic in the region between an outer counterclockwise contour $C$ and disjoint inner counterclockwise contours $C_1, \dots, C_k$ enclosing singularities $z_1, \dots, z_k$, then:

$$\oint_C f(z)\,dz = \sum_{j=1}^{k} \oint_{C_j} f(z)\,dz$$

You can shrink any awkward contour down to tiny circles around the enclosed singularities without changing the integral's value.

### 5.3 Cauchy's integral formula, higher derivatives, and Liouville's theorem

If $f(z)$ is analytic on and inside a positively oriented simple closed contour $C$ and $z_0$ lies **strictly inside** $C$, shrinking $C$ to a small circle $|z - z_0| = \varepsilon$ yields **Cauchy's Integral Formula** *(Kreyszig Ch. 14.3-14.4; [[Advanced math- matrices, vectors & complex numbers]] Section 5.3)*:

$$\oint_C \frac{f(z)}{z - z_0}\,dz = 2\pi i\,f(z_0)$$

Differentiating under the integral sign with respect to $z_0$ (analogous to Leibniz's rule in [[Techniques of Integration]]) gives **Cauchy's Integral Formula for Derivatives**:

$$\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}\,f^{(n)}(z_0), \qquad n = 0, 1, 2, \dots$$

Two major theorems follow immediately from this formula:
1. **Infinite differentiability and Morera's Theorem:** if $f(z)$ is analytic once on a domain $D$, all higher derivatives $f^{(n)}(z)$ automatically exist and are analytic on $D$. Conversely (Morera), if $f$ is continuous on $D$ and $\oint_C f(z)\,dz = 0$ for every closed contour $C \subset D$, then $f$ is analytic on $D$.
2. **Liouville's Theorem and the Fundamental Theorem of Algebra:** applying the ML-inequality to $f'(z_0) = \frac{1}{2\pi i}\oint_{|z-z_0|=R} \frac{f(z)}{(z - z_0)^2}\,dz$ gives $|f'(z_0)| \le M / R \to 0$ as $R \to \infty$ whenever $|f(z)| \le M$ on all of $\mathbb{C}$. Therefore **every bounded entire function is constant**. If a non-constant polynomial $P(z)$ had no complex root, $1/P(z)$ would be a bounded entire function and hence constant, a contradiction; thus every non-constant polynomial has at least one root in $\mathbb{C}$.

![[cmplx-05-cauchy-contour-deformation.webp|480]]
*Left: contour deformation replacing an outer contour $C$ by small circles $C_1, C_2$ around enclosed poles. Right: positively oriented circle $|z| = 2$ enclosing the double pole $z_0 = 1$ while excluding $z = 3$ (Worked Example 5a).*

> [!example] Worked Example 5. Fundamental circle integral and Cauchy's Integral Formula (Kreyszig Ch. 14.1, 14.3-14.4; [[Advanced math- matrices, vectors & complex numbers]] WE 8a)
> **(a)** Evaluate $\oint_{|z-z_0|=R} (z - z_0)^n\,dz$ counterclockwise for any integer $n \in \mathbb{Z}$.
> **(b)** Evaluate $\oint_{|z|=2} \frac{e^z}{(z - 1)^2}\,dz$ (counterclockwise).
> **(c)** Evaluate $\oint_{|z|=2} \frac{\sin(\pi z / 2)}{z^2 - 1}\,dz$ (counterclockwise).
>
> **Basis:** Positive (counterclockwise) contour orientation and Cauchy's Integral Formula for functions and derivatives.
>
> **Part (a): Fundamental circle integral**
> Parameterize $C: z(t) = z_0 + R e^{it}$ on $0 \le t \le 2\pi$, so $z - z_0 = R e^{it}$ and $dz = i R e^{it}\,dt$:
> $$\oint_C (z - z_0)^n\,dz = \int_0^{2\pi} R^n e^{int} \cdot i R e^{it}\,dt = i R^{n+1} \int_0^{2\pi} e^{i(n+1)t}\,dt$$
> - If $n = -1$: $i R^0 \int_0^{2\pi} 1\,dt = 2\pi i$.
> - If $n \neq -1$: $i R^{n+1} \left[\frac{e^{i(n+1)t}}{i(n+1)}\right]_0^{2\pi} = \frac{R^{n+1}}{n+1}(e^{i2\pi(n+1)} - 1) = 0$.
>
> **Part (b): Cauchy's Integral Formula for Derivatives**
> Identify $f(z) = e^z$ (entire), $z_0 = 1$ (satisfies $|1| < 2$, so strictly inside $C$), and $n + 1 = 2 \implies n = 1$.
> $$\oint_{|z|=2} \frac{e^z}{(z - 1)^2}\,dz = \frac{2\pi i}{1!}\,f'(1)$$
> Since $f'(z) = e^z$, $f'(1) = e$:
> $$\oint_{|z|=2} \frac{e^z}{(z - 1)^2}\,dz = 2\pi e\,i \approx 17.0795\,i$$
>
> **Part (c): Contour enclosing two simple poles**
> Factor the denominator $z^2 - 1 = (z - 1)(z + 1)$ and split by partial fractions ([[Techniques of Integration]]):
> $$\frac{1}{z^2 - 1} = \frac{1}{2}\left(\frac{1}{z - 1} - \frac{1}{z + 1}\right)$$
> Both poles $z = 1$ and $z = -1$ lie strictly inside $|z| = 2$. Apply Cauchy's Integral Formula with $f(z) = \sin(\pi z / 2)$ (entire) to each term:
> $$\oint_{|z|=2} \frac{\sin(\pi z / 2)}{z^2 - 1}\,dz = \frac{1}{2}\left[2\pi i\sin\!\left(\frac{\pi}{2}\right) - 2\pi i\sin\!\left(-\frac{\pi}{2}\right)\right] = \pi i\,[1 - (-1)] = 2\pi i$$
>
> > [!success] Answer
> > **(a)** $2\pi i$ if $n = -1$, and $0$ for all integers $n \neq -1$. **(b)** $2\pi e\,i \approx 17.0795\,i$. **(c)** $2\pi i$.

## 6. Residue calculus, real definite integrals, and the Argument Principle

> [!tip] Quick fact
> - **Cauchy's Residue Theorem:** $\oint_C f(z)\,dz = 2\pi i \sum_{j=1}^k \operatorname{Res}(f, z_j)$ summed over all isolated singularities $z_j$ **strictly inside** the positively oriented contour $C$.
> - **Simple pole ($m = 1$) fast rules:** $\operatorname{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$, or for $f = p/q$ with $q(z_0) = 0, q'(z_0) \neq 0$, $\operatorname{Res}(f, z_0) = p(z_0) / q'(z_0)$.
> - **Pole of order $m$:** $\operatorname{Res}(f, z_0) = \frac{1}{(m - 1)!}\lim_{z \to z_0} \frac{d^{m-1}}{dz^{m-1}}[(z - z_0)^m f(z)]$.
> - **Real rational improper integrals** $\int_{-\infty}^{\infty} R(x)\,dx$ ($\deg Q \ge \deg P + 2$, no real poles): sum only **upper half-plane** residues ($\operatorname{Im}(z_j) > 0$) and multiply by $2\pi i$.

### 6.1 Computing residues at poles and essential singularities

Integrating a Laurent series term by term around a small counterclockwise circle around $z_0$ kills every term $(z - z_0)^n$ with $n \neq -1$ by Worked Example 5a; only $2\pi i\,b_1$ survives. That single coefficient $b_1$ is the **residue** $\operatorname{Res}(f, z_0)$. Choose the fastest rule for the singularity type:

1. **Simple pole ($m = 1$), direct limit:**
$$\operatorname{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$$
2. **Simple pole ($m = 1$), quotient shortcut** (for $f(z) = p(z)/q(z)$ with $p(z_0) \neq 0$, $q(z_0) = 0$, $q'(z_0) \neq 0$):
$$\operatorname{Res}(f, z_0) = \frac{p(z_0)}{q'(z_0)}$$
3. **Pole of order $m \ge 2$:**
$$\operatorname{Res}(f, z_0) = \frac{1}{(m - 1)!}\lim_{z \to z_0} \frac{d^{m-1}}{dz^{m-1}}\!\left[(z - z_0)^m f(z)\right]$$
4. **Essential singularity:** no limit formula works; expand the Laurent series directly (as in Worked Example 4b-iii) and read off $b_1$.

### 6.2 Cauchy's residue theorem

Combining contour deformation (Section 5.2) with the single-pole integral $\oint_{C_j} f(z)\,dz = 2\pi i\,\operatorname{Res}(f, z_j)$ gives **Cauchy's Residue Theorem** *(Kreyszig Ch. 16.3; [[Advanced math- matrices, vectors & complex numbers]] Section 5.3)*:

$$\oint_C f(z)\,dz = 2\pi i \sum_{j=1}^{k} \operatorname{Res}(f, z_j)$$

where $z_1, \dots, z_k$ are all isolated singularities strictly inside the positively oriented simple closed contour $C$. Singularities outside $C$ contribute **nothing**; if $C$ is traversed clockwise, multiply by $-1$.

### 6.3 Evaluating real definite and improper integrals by residues

Four recurring classes of real integrals from [[Techniques of Integration]] reduce to algebraic residue sums in $\mathbb{C}$ *(Kreyszig Ch. 16.4)*:

- **Type 1: Rational improper integrals** $\int_{-\infty}^{\infty} \frac{P(x)}{Q(x)}\,dx$, where $\deg Q \ge \deg P + 2$ and $Q(x) \neq 0$ on $\mathbb{R}$. Close the real segment $[-R, R]$ with an upper-half-plane (UHP) semicircle $\Gamma_R$ of radius $R$. By the ML-inequality, $\left|\int_{\Gamma_R} \frac{P(z)}{Q(z)}\,dz\right| \le \frac{K}{R^2}(\pi R) = \frac{\pi K}{R} \to 0$ as $R \to \infty$:
$$\int_{-\infty}^{\infty} \frac{P(x)}{Q(x)}\,dx = 2\pi i \sum_{\operatorname{Im}(z_j) > 0} \operatorname{Res}\!\left(\frac{P}{Q}, z_j\right)$$

- **Type 2: Fourier-type integrals** $\int_{-\infty}^{\infty} R(x)\cos(ax)\,dx$ or $\int_{-\infty}^{\infty} R(x)\sin(ax)\,dx$ (with $a > 0$, $\deg Q \ge \deg P + 1$, no real poles). Replace $\cos(ax)$ or $\sin(ax)$ by $e^{iaz}$ (never $\cos(az)$ directly, because $\cos(az)$ blows up in the UHP!). By **Jordan's Lemma**, if $R(z) \to 0$ uniformly on the UHP semicircle $\Gamma_R$ as $R \to \infty$ and $a > 0$, then $\int_{\Gamma_R} R(z) e^{iaz}\,dz \to 0$, giving:
$$\int_{-\infty}^{\infty} R(x) e^{iax}\,dx = 2\pi i \sum_{\operatorname{Im}(z_j) > 0} \operatorname{Res}\!\left(R(z)e^{iaz}, z_j\right)$$
Take the real part for $\cos(ax)$ and the imaginary part for $\sin(ax)$.

- **Type 3: Indented contours (simple poles on the real axis).** When a simple pole $x_0$ sits on the real axis, bypass it with a small UHP semicircle $\gamma_\varepsilon$ traversed **clockwise** (angle $-\pi$). As $\varepsilon \to 0$, the indentation contributes $-\pi i\,\operatorname{Res}(f, x_0)$ (half of a full residue with a minus sign for clockwise traversal), yielding the **Cauchy principal value**:
$$\operatorname{P.V.}\int_{-\infty}^{\infty} f(x)\,dx = 2\pi i \sum_{\operatorname{Im}(z_j) > 0} \operatorname{Res}(f, z_j) + \pi i \sum_{x_m \in \mathbb{R}} \operatorname{Res}(f, x_m)$$
Applying this to $f(z) = e^{iz}/z$ (no UHP poles, one simple pole at $z = 0$ with residue $1$) gives $\operatorname{P.V.}\int_{-\infty}^{\infty} \frac{e^{ix}}{x}\,dx = \pi i$; taking imaginary parts yields the classic **Dirichlet integral** $\int_0^{\infty} \frac{\sin x}{x}\,dx = \frac{\pi}{2}$.

- **Type 4: Trigonometric integrals** $\int_0^{2\pi} F(\cos\theta, \sin\theta)\,d\theta$. Substitute $z = e^{i\theta}$ around the unit circle $|z| = 1$:
$$\cos\theta = \frac{z + z^{-1}}{2}, \qquad \sin\theta = \frac{z - z^{-1}}{2i}, \qquad d\theta = \frac{dz}{iz}$$
Then sum $2\pi i \sum_{|z_j| < 1} \operatorname{Res}(g, z_j)$ over poles strictly **inside** the unit disk.

### 6.4 Argument Principle, Rouché's Theorem, and the Nyquist stability bridge

Suppose $f(z)$ is meromorphic (analytic except for poles) inside and on a positively oriented simple closed contour $C$, with no zeros or poles on $C$. The logarithmic derivative $f'(z)/f(z)$ has a simple pole of residue $+m$ at each zero of order $m$ and a simple pole of residue $-p$ at each pole of order $p$. Applying Cauchy's Residue Theorem gives the **Argument Principle**:

$$\frac{1}{2\pi i}\oint_C \frac{f'(z)}{f(z)}\,dz = Z - P = \frac{1}{2\pi}\Delta_C \arg f(z)$$

where $Z$ is the total number of zeros inside $C$ (counted with multiplicity), $P$ is the total number of poles inside $C$, and $\frac{1}{2\pi}\Delta_C \arg f(z)$ is the net number of counterclockwise encirclements of the origin by the image curve $w = f(C)$.

- **Nyquist Stability Criterion (Control Engineering bridge):** for a feedback loop with characteristic function $F(s) = 1 + G(s)H(s)$, choose $C$ as the **clockwise** contour enclosing the entire unstable right half-plane $\operatorname{Re}(s) > 0$. The closed-loop system is stable if and only if $Z = 0$, which requires the Nyquist plot of $G(j\omega)H(j\omega)$ to encircle the critical point $-1 + 0j$ counterclockwise $N = P$ times (where $P$ is the number of open-loop unstable poles).
- **Rouché's Theorem:** if $f(z)$ and $g(z)$ are analytic on and inside $C$ and satisfy $|g(z)| < |f(z)|$ strictly at every point on $C$, then $f(z)$ and $f(z) + g(z)$ have the **exact same number of zeros** inside $C$. This counts polynomial roots inside any disk $|z| < R$ without solving the polynomial.

![[cmplx-06-residue-contours-uhp-unit-nyquist.webp|480]]
*Three residue contour templates: (left) UHP semicircle for rational and Fourier integrals (Worked Example 6a-b); (center) indented UHP contour bypassing a simple real-axis pole; (right) unit circle $|z| = 1$ enclosing $z_1 = -1/3$ while excluding $z_2 = -3$ (Worked Example 6c).*

> [!example] Worked Example 6. Real improper, Fourier, and trigonometric integrals via residues, plus Rouché's Theorem (Kreyszig Ch. 16.4; [[Advanced math- matrices, vectors & complex numbers]] WE 8b)
> **(a)** Evaluate $I_1 = \int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)(x^2 + 4)}$.
> **(b)** Evaluate $I_2 = \int_{-\infty}^{\infty} \frac{\cos(2x)}{x^2 + 9}\,dx$.
> **(c)** Evaluate $I_3 = \int_0^{2\pi} \frac{d\theta}{5 + 3\cos\theta}$.
> **(d)** Determine how many roots of $P(z) = z^4 - 6z + 3 = 0$ lie strictly inside the unit disk $|z| < 1$.
>
> **Basis:** UHP semicircular closure, Jordan's Lemma, unit-circle substitution, and Rouché's Theorem.
>
> **Part (a): Rational improper integral**
> Let $f(z) = \frac{1}{(z^2 + 1)(z^2 + 4)} = \frac{1}{(z - i)(z + i)(z - 2i)(z + 2i)}$.
> Denominator degree $4 \ge 0 + 2$, so the UHP arc integral vanishes as $R \to \infty$.
> Simple poles in UHP ($\operatorname{Im} z > 0$): $z_1 = i$ and $z_2 = 2i$.
> $\operatorname{Res}(f, i) = \lim_{z \to i} \frac{1}{(z + i)(z^2 + 4)} = \frac{1}{(2i)(3)} = \frac{1}{6i}$
> $\operatorname{Res}(f, 2i) = \lim_{z \to 2i} \frac{1}{(z^2 + 1)(z + 2i)} = \frac{1}{(-3)(4i)} = -\frac{1}{12i}$
> $$I_1 = 2\pi i\left(\frac{1}{6i} - \frac{1}{12i}\right) = 2\pi i\left(\frac{1}{12i}\right) = \frac{\pi}{6} \approx 0.5236$$
>
> **Part (b): Fourier integral via Jordan's Lemma**
> Set $g(z) = \frac{e^{2iz}}{z^2 + 9} = \frac{e^{2iz}}{(z - 3i)(z + 3i)}$ with $a = 2 > 0$.
> By Jordan's Lemma, $\int_{\Gamma_R} g(z)\,dz \to 0$ as $R \to \infty$.
> Only simple pole in UHP: $z_1 = 3i$.
> $\operatorname{Res}(g, 3i) = \lim_{z \to 3i} \frac{e^{2iz}}{z + 3i} = \frac{e^{2i(3i)}}{6i} = \frac{e^{-6}}{6i}$.
> $$\int_{-\infty}^{\infty} \frac{e^{2ix}}{x^2 + 9}\,dx = 2\pi i\left(\frac{e^{-6}}{6i}\right) = \frac{\pi}{3}e^{-6}$$
> Taking the real part gives $I_2 = \frac{\pi}{3}e^{-6} \approx 0.002596$.
>
> **Part (c): Trigonometric integral on the unit circle**
> Substitute $z = e^{i\theta}$, $\cos\theta = \frac{z + z^{-1}}{2}$, $d\theta = \frac{dz}{iz}$:
> $$I_3 = \oint_{|z|=1} \frac{1}{5 + \frac{3}{2}(z + z^{-1})}\,\frac{dz}{iz} = \frac{2}{i}\oint_{|z|=1} \frac{dz}{3z^2 + 10z + 3} = \frac{2}{i}\oint_{|z|=1} \frac{dz}{(3z + 1)(z + 3)}$$
> Poles are at $z_1 = -1/3$ (inside $|z| = 1$) and $z_2 = -3$ (outside $|z| = 1$).
> Compute residue at $z_1 = -1/3$:
> $\operatorname{Res}\!\left(\frac{1}{(3z + 1)(z + 3)}, -\frac{1}{3}\right) = \lim_{z \to -1/3} \frac{1}{3(z + 3)} = \frac{1}{3(8/3)} = \frac{1}{8}$.
> $$I_3 = \frac{2}{i}\cdot 2\pi i\left(\frac{1}{8}\right) = \frac{\pi}{2} \approx 1.5708$$
> (Quick formula check: $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta} = \frac{2\pi}{\sqrt{a^2 - b^2}} = \frac{2\pi}{\sqrt{25 - 9}} = \frac{2\pi}{4} = \frac{\pi}{2}$.)
>
> **Part (d): Counting roots inside $|z| < 1$ via Rouché's Theorem**
> Split $P(z) = f(z) + g(z)$ with dominant term $f(z) = -6z$ and remainder $g(z) = z^4 + 3$.
> On the boundary circle $|z| = 1$:
> $|f(z)| = |-6z| = 6|z| = 6$.
> By the triangle inequality, $|g(z)| = |z^4 + 3| \le |z|^4 + 3 = 1 + 3 = 4$.
> Since $|g(z)| \le 4 < 6 = |f(z)|$ strictly everywhere on $|z| = 1$, Rouché's Theorem guarantees $P(z)$ has the same number of zeros in $|z| < 1$ as $f(z) = -6z$, which has **1 zero** ($z = 0$).
>
> > [!success] Answer
> > **(a)** $\frac{\pi}{6} \approx 0.5236$; **(b)** $\frac{\pi}{3}e^{-6} \approx 0.002596$; **(c)** $\frac{\pi}{2} \approx 1.5708$; **(d)** Exactly **$1$ root** lies inside $|z| < 1$.

## 7. Self-checks

> [!question]- 1. Evaluate $i^{2027}$ without a calculator.
> > [!success]- Answer
> > Divide $2027$ by $4$: $2027 = 4(506) + 3$, remainder $3$. Therefore $i^{2027} = i^3 = -i$.

> [!question]- 2. A student computes $\arg(-3 - 3i)$ as $\arctan((-3)/(-3)) = \arctan(1) = 45^\circ$. What went wrong and what is the correct principal argument?
> > [!success]- Answer
> > The calculator's $\arctan$ returns values only in $(-90^\circ, 90^\circ)$ (Quadrants I and IV). Because $(-3, -3)$ lies in Quadrant III, you must subtract $180^\circ$ (for $-\pi < \operatorname{Arg} z \le \pi$), giving $\operatorname{Arg}(-3 - 3i) = 45^\circ - 180^\circ = -135^\circ = -3\pi/4\text{ rad}$ (or $+225^\circ$ on $[0, 2\pi)$).

> [!question]- 3. Why is $f(z) = \bar{z} = x - iy$ nowhere analytic even though $u = x$ and $v = -y$ are smooth polynomials?
> > [!success]- Answer
> > Compute $u_x = 1$ and $v_y = -1$. The first Cauchy-Riemann equation $u_x = v_y$ requires $1 = -1$, which fails at every point in $\mathbb{C}$.

> [!question]- 4. What is the radius of convergence of the Maclaurin series of $f(z) = \frac{1}{z^2 - 2z + 5}$ centered at $z_0 = 0$?
> > [!success]- Answer
> > The denominator vanishes at $z = \frac{2 \pm \sqrt{4 - 20}}{2} = 1 \pm 2i$. The distance from $z_0 = 0$ to the nearest singularity is $R = |1 \pm 2i| = \sqrt{1^2 + 2^2} = \sqrt{5}$.

> [!question]- 5. Classify the singularity at $z = 0$ of $f(z) = \frac{1 - \cos z}{z^4}$.
> > [!success]- Answer
> > Expand $1 - \cos z = \frac{z^2}{2!} - \frac{z^4}{4!} + \cdots$, so $f(z) = \frac{1}{2z^2} - \frac{1}{24} + \frac{z^2}{720} - \cdots$. The highest negative power is $z^{-2}$, so $z = 0$ is a **pole of order $2$ (double pole)** with residue $b_1 = 0$.

> [!question]- 6. Evaluate $\oint_{|z|=1} \frac{e^z}{z - 3}\,dz$ (counterclockwise).
> > [!success]- Answer
> > The only singularity is at $z = 3$, which lies strictly **outside** the circle $|z| = 1$. Since the integrand is analytic on and inside $|z| = 1$, the Cauchy-Goursat Theorem gives **$0$**.

> [!question]- 7. Evaluate $\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 4)^2}$ using a double-pole residue in the upper half-plane.
> > [!success]- Answer
> > Factor $(z^2 + 4)^2 = (z - 2i)^2 (z + 2i)^2$. The only UHP singularity is a double pole ($m = 2$) at $z_0 = 2i$.
> > $\operatorname{Res}(f, 2i) = \lim_{z \to 2i} \frac{d}{dz}\left[(z + 2i)^{-2}\right] = \lim_{z \to 2i} \frac{-2}{(z + 2i)^3} = \frac{-2}{(4i)^3} = \frac{-2}{-64i} = \frac{1}{32i}$.
> > Therefore $\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 4)^2} = 2\pi i\left(\frac{1}{32i}\right) = \frac{\pi}{16} \approx 0.1963$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Complex arithmetic, powers, and $n$-th roots (De Moivre)
- **Spot it:** Quotient $(a + bi)/(c + di)$, high integer power $(a + bi)^n$, or "find the $n$-th roots of $z$".
- **3-Minute Steps:**
  1. On a scientific calculator in `CMPLX` mode, enter quotients and products directly, or convert to polar $r\angle\theta$ (`SHIFT` + `2` $\to$ `r∠θ`).
  2. For powers $z^n$, compute $r^n$ and $n\theta$; convert back to rectangular if options are in $x + iy$.
  3. For $n$-th roots, compute $r^{1/n}$, starting angle $\theta / n$, and add $360^\circ / n$ repeatedly for $k = 0, 1, \dots, n - 1$.
- **Traps & conventions:** Always verify the quadrant of $(x, y)$ before accepting $\theta = \arctan(y/x)$. Never forget that $n$-th roots have $n$ distinct answers spaced by $360^\circ/n$.
- **Sanity check:** All $n$ roots must have identical modulus $r^{1/n}$ and sum to $0$ (for $n \ge 2$).

### Pattern 2: Complex logarithms, powers $z^c$, and complex trig
- **Spot it:** $\ln(a + bi)$, $i^i$, $(a + bi)^{c + di}$, $\sin(x + iy)$, or $\cos(x + iy)$.
- **3-Minute Steps:**
  1. Convert the base $z$ to polar $(r, \theta)$ with $\theta$ in **radians**.
  2. Write $\operatorname{Ln} z = \ln r + i\theta$ on $-\pi < \theta \le \pi$.
  3. For $z^c$, compute $c\operatorname{Ln} z = A + iB$, then evaluate $e^A(\cos B + i\sin B)$ with $B$ in radians.
  4. For $\sin(x + iy)$ or $\cos(x + iy)$, set the calculator to **RAD** mode and apply $\sin x\cosh y + i\cos x\sinh y$ or $\cos x\cosh y - i\sin x\sinh y$.
- **Traps & conventions:** Plugging degrees into $\ln z$ or $\sin(x + iy)$ is the #1 calculator mistake. If $\operatorname{Im}(z) < 0$ and the MCQ options do not match $-\pi < \theta \le \pi$, add $2\pi$ to $\theta$ to check the $[0, 2\pi)$ reviewer branch.
- **Sanity check:** Check the modulus: $|z^c| = e^{\operatorname{Re}(c\operatorname{Ln} z)}$; for $i^i$, $e^{-\pi/2} \approx 0.2079$ is purely real and between $0$ and $1$.

### Pattern 3: Analyticity check and harmonic conjugate construction
- **Spot it:** "Determine if $f(z)$ is analytic" or "Find the harmonic conjugate $v(x,y)$ of $u(x,y)$".
- **3-Minute Steps:**
  1. Separate $f(z) = u(x,y) + iv(x,y)$ and compute $u_x, u_y, v_x, v_y$.
  2. Check $u_x = v_y$ and $u_y = -v_x$ on an open set (not just one isolated point).
  3. To find $v$ from $u$: integrate $v = \int u_x\,dy + h(x)$, differentiate with respect to $x$, equate to $-u_y$ to solve for $h'(x)$, and integrate for $h(x)$.
  4. To write $f(z)$ fast, substitute $x = z, y = 0$ into $u(x,y) + iv(x,y)$.
- **Traps & conventions:** Differentiability at a single point (like $|z|^2$ at $0$) does **not** make a function analytic. Never flip the sign in $u_y = -v_x$.
- **Sanity check:** Confirm $u_{xx} + u_{yy} = 0$ and $v_{xx} + v_{yy} = 0$, and verify $u_x v_x + u_y v_y = 0$.

### Pattern 4: Closed contour integrals via Cauchy's Integral Formula or Residues
- **Spot it:** $\oint_C \frac{f(z)}{(z - z_0)^m}\,dz$ or $\oint_C R(z)\,dz$ over a stated circle $|z - a| = R$.
- **3-Minute Steps:**
  1. List every pole of the integrand and test whether $|z_j - a| < R$ (strictly inside $C$). Drop all outside poles immediately.
  2. If no poles lie inside $C$, the answer is **$0$**.
  3. For each enclosed simple pole, compute $\operatorname{Res}(f, z_j) = p(z_j)/q'(z_j)$; for an order-$m$ pole, use $\frac{1}{(m-1)!}\frac{d^{m-1}}{dz^{m-1}}[(z - z_j)^m f(z)]\big|_{z_j}$.
  4. Multiply the sum of inside residues by $2\pi i$ (or $-2\pi i$ if $C$ is clockwise).
- **Traps & conventions:** Forgetting $(m - 1)!$ in the higher-order pole formula or including poles outside $C$.
- **Sanity check:** If the integrand has real coefficients and $C$ is symmetric about the real axis, conjugate poles give conjugate-related contributions; for a single real pole with real residue $R_0$, the integral is purely imaginary ($2\pi i R_0$).

### Pattern 5: Real improper and trigonometric integrals via residues
- **Spot it:** $\int_{-\infty}^{\infty} \frac{P(x)}{Q(x)}\,dx$, $\int_{-\infty}^{\infty} \frac{\cos(ax)}{Q(x)}\,dx$, or $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta}$.
- **3-Minute Steps:**
  1. For rational/Fourier integrals on $(-\infty, \infty)$, factor $Q(z) = 0$ and keep **only poles with $\operatorname{Im}(z) > 0$**.
  2. For Fourier integrals with $\cos(ax)$ or $\sin(ax)$ ($a > 0$), replace the trig factor by $e^{iaz}$, compute $2\pi i \sum_{\text{UHP}} \operatorname{Res}$, and take $\operatorname{Re}$ (for $\cos$) or $\operatorname{Im}$ (for $\sin$).
  3. For $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta}$ ($a > |b|$), either use the direct shortcut $\frac{2\pi}{\sqrt{a^2 - b^2}}$ or substitute $z = e^{i\theta}$ and keep only poles with $|z| < 1$.
- **Traps & conventions:** Substituting $\cos(az)$ instead of $e^{iaz}$ (fails Jordan's Lemma); counting lower-half-plane poles; dropping the $\frac{1}{2}$ if the real integral is on $[0, \infty)$ instead of $(-\infty, \infty)$ for an even integrand.
- **Sanity check:** If the real integrand is strictly positive everywhere (like $\frac{1}{(x^2+1)(x^2+4)}$ or $\frac{1}{5 + 3\cos\theta}$), the final answer **must be real and positive**.

## Appendix A. Formula sheet

### Complex representations, De Moivre, and elementary functions

| Quantity / Relation | Formula | Domain / Units |
|---|---|---|
| Rectangular, polar, exponential | $z = x + iy = r(\cos\theta + i\sin\theta) = r\angle\theta = r e^{i\theta}$ | $r = \sqrt{x^2 + y^2}$, $\theta$ in rad for $e^{i\theta}$ |
| Conjugate and modulus squared | $\bar{z} = x - iy$, $z\bar{z} = x^2 + y^2 = |z|^2$ | $z \in \mathbb{C}$ |
| De Moivre's theorem (power) | $z^n = r^n[\cos(n\theta) + i\sin(n\theta)] = r^n\angle(n\theta)$ | $n \in \mathbb{Z}$ |
| $n$-th roots | $w_k = r^{1/n}\angle\left(\frac{\theta + 360^\circ k}{n}\right)$ | $k = 0, 1, \dots, n - 1$ |
| Complex logarithm (all / principal) | $\ln z = \ln r + i(\theta + 2\pi k)$; $\operatorname{Ln} z = \ln r + i\operatorname{Arg} z$ | $z \neq 0$, $-\pi < \operatorname{Arg} z \le \pi$ (rad) |
| General complex power | $z^c = e^{c\ln z}$ (principal: $e^{c\operatorname{Ln} z}$) | $z \neq 0$, $c \in \mathbb{C}$ |
| Complex sine and cosine | $\sin z = \frac{e^{iz} - e^{-iz}}{2i}$, $\cos z = \frac{e^{iz} + e^{-iz}}{2}$ | $z \in \mathbb{C}$ |
| Rectangular expansion of trig | $\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y$; $\cos(x + iy) = \cos x\cosh y - i\sin x\sinh y$ | $x$ in radians |
| Circular-hyperbolic bridge | $\cos(iy) = \cosh y$, $\sin(iy) = i\sinh y$, $\cosh(iy) = \cos y$, $\sinh(iy) = i\sin y$ | $y \in \mathbb{R}$ |
| Inverse complex trig | $\arcsin z = -i\ln(iz \pm \sqrt{1 - z^2})$; $\arccos z = -i\ln(z \pm \sqrt{z^2 - 1})$; $\arctan z = \frac{i}{2}\ln\frac{1 - iz}{1 + iz}$ | Multi-valued |

### Analytic functions, series, contours, and residues

| Quantity / Relation | Formula | Conditions |
|---|---|---|
| Cauchy-Riemann (Cartesian) | $u_x = v_y$, $u_y = -v_x$; $f'(z) = u_x + iv_x = v_y - iu_y$ | $u, v \in C^1(D)$ |
| Cauchy-Riemann (Polar) | $u_r = \frac{1}{r}v_\theta$, $v_r = -\frac{1}{r}u_\theta$; $f'(z) = e^{-i\theta}(u_r + iv_r)$ | $r > 0$ |
| Laplace's equation | $\nabla^2 u = u_{xx} + u_{yy} = 0$, $\nabla^2 v = 0$, $\nabla u \cdot \nabla v = 0$ | $f = u + iv$ analytic |
| Möbius transformation | $w = \frac{az + b}{cz + d}$ | $ad - bc \neq 0$ |
| Laurent series | $f(z) = \sum_{n=0}^{\infty} a_n(z - z_0)^n + \sum_{n=1}^{\infty} \frac{b_n}{(z - z_0)^n}$ | Analytic on $r_1 < |z - z_0| < r_2$ |
| ML-inequality | $\left|\int_C f(z)\,dz\right| \le M L$ | $|f(z)| \le M$ on $C$ of length $L$ |
| Cauchy's Integral Formula | $\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}f^{(n)}(z_0)$ | $f$ analytic on/in $C$, $z_0$ inside $C$ |
| Cauchy's Residue Theorem | $\oint_C f(z)\,dz = 2\pi i \sum_{j=1}^k \operatorname{Res}(f, z_j)$ | Positively oriented $C$, $z_j$ inside $C$ |
| Simple pole residue ($m = 1$) | $\operatorname{Res}(f, z_0) = \lim_{z \to z_0}(z - z_0)f(z) = \frac{p(z_0)}{q'(z_0)}$ | $q(z_0) = 0, q'(z_0) \neq 0$ |
| Order-$m$ pole residue | $\operatorname{Res}(f, z_0) = \frac{1}{(m - 1)!}\lim_{z \to z_0} \frac{d^{m-1}}{dz^{m-1}}[(z - z_0)^m f(z)]$ | $m \ge 1$ |
| Unit-circle trig substitution | $z = e^{i\theta}$, $\cos\theta = \frac{z + z^{-1}}{2}$, $\sin\theta = \frac{z - z^{-1}}{2i}$, $d\theta = \frac{dz}{iz}$ | $\theta \in [0, 2\pi]$ |
| Standard trig integral shortcut | $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta} = \int_0^{2\pi} \frac{d\theta}{a + b\sin\theta} = \frac{2\pi}{\sqrt{a^2 - b^2}}$ | Real $a > |b|$ |
| Argument Principle | $\frac{1}{2\pi i}\oint_C \frac{f'(z)}{f(z)}\,dz = Z - P$ | No zeros or poles on $C$ |

## Appendix B. Board traps

1. **Using degrees inside $e^{i\theta}$, $\ln z$, or $\sin(x + iy)$.** Euler's formula, complex logarithms, and complex trigonometric evaluations all require $\theta$ and $x$ in **radians**.
2. **Calculator quadrant error on $\arctan(y/x)$.** $\arctan(y/x)$ always returns an angle in $(-90^\circ, 90^\circ)$; add $180^\circ$ for Quadrant II ($x < 0, y > 0$) and subtract $180^\circ$ (or add $180^\circ$ for $[0, 2\pi)$) for Quadrant III ($x < 0, y < 0$).
3. **Principal logarithm branch-cut split.** Standard complex analysis uses $-\pi < \operatorname{Arg} z \le \pi$, whereas some older Philippine board reviewers use $0 \le \theta < 2\pi$ (see footnote `[^log-branch]`).
4. **Assuming $\operatorname{Ln}(z_1 z_2) = \operatorname{Ln} z_1 + \operatorname{Ln} z_2$.** Principal values can differ by $\pm 2\pi i$ when $\operatorname{Arg} z_1 + \operatorname{Arg} z_2$ crosses $\pm\pi$.
5. **Assuming $|\sin z| \le 1$ or $|\cos z| \le 1$.** Those bounds apply only on the real axis; off the real axis, $|\cos(iy)| = \cosh y \ge 1$ grows without bound.
6. **Confusing single-point differentiability with analyticity.** $f(z) = |z|^2$ satisfies Cauchy-Riemann at $z = 0$ alone, so it is differentiable at $0$ yet **analytic nowhere**.
7. **Sign flip in the second Cauchy-Riemann equation.** The pair is $u_x = v_y$ and $u_y = -v_x$ (not $u_y = +v_x$).
8. **Expanding a Laurent series with $|q| > 1$.** On $1 < |z| < 2$, $\frac{1}{z - 1}$ must be factored as $\frac{1}{z}\cdot\frac{1}{1 - 1/z}$ (so $|1/z| < 1$), never as $-\frac{1}{1 - z}$.
9. **Counting singularities outside the contour.** In Cauchy's Integral Formula and the Residue Theorem, any pole outside $C$ (or in the lower half-plane for UHP closure) contributes **zero**.
10. **Omitting $\frac{1}{(m - 1)!}$ for higher-order poles.** A triple pole ($m = 3$) requires dividing the second derivative by $2! = 2$, and a quadruple pole requires $3! = 6$.
11. **Replacing $\cos(ax)$ by $\cos(az)$ instead of $e^{iaz}$ in Jordan's Lemma.** Because $|\cos(az)| \sim \frac{1}{2}e^{a|y|}$ grows exponentially in the UHP, you must integrate $R(z)e^{iaz}$ and take the real part at the end.
12. **Forgetting the factor of $\frac{1}{2}$ on half-line even integrals.** Residue calculus evaluates $\int_{-\infty}^{\infty} f(x)\,dx$; if the problem asks for $\int_0^{\infty} f(x)\,dx$ of an even function, divide the residue result by $2$.

## Appendix C. Source index and figure specifications

### Source Index

| Source | Pages / Sections | Placement in Pack |
|---|---|---|
| Capote & Mandawe, Ch. 10 | pp. 244-248 (PDF pp. 133-135) | Section 1.1-1.3 (Argand plane, conjugate, modulus/argument, rectangular/polar/exponential forms, De Moivre powers and fourth roots; Worked Example 1e) |
| Capote & Mandawe, Ch. 10 | pp. 249-252 (PDF pp. 136-137) | Section 2.2-2.3 (complex logarithms, complex powers, complex trig and inverse trig functions; Worked Example 2a-c; footnote `[^log-branch]`) |
| AERC Day 02 | pp. 1-2 | Section 1.1-1.3 (complex arithmetic, polar/exponential conversion, quotient rationalization, exponential product, cube roots of $8\angle 60^\circ$, $(2 - 3i)^6$; Worked Example 1a-d) |
| Secret.pdf | p. 2 | Section 1.2-1.3 (complex forms and De Moivre summary) |
| [[Advanced math- matrices, vectors & complex numbers]] | Sections 4 and 5 | Core/Bridge base expanded here into full standalone complex-analysis treatment (Worked Examples 1, 2, 5b, 6a aligned for vault coherence) |
| Kreyszig, 10th ed. | Ch. 13, 14, 16, 17.2 | Sections 2.1, 3, 4, 5, 6 (complex exponential mapping, Cauchy-Riemann equations, harmonic conjugates, conformal/Möbius maps, Taylor/Laurent series, singularities, ML-inequality, Cauchy-Goursat, Cauchy Integral Formula, Residue Theorem, Jordan's Lemma, indented contours, Argument Principle, Rouché's Theorem; Worked Examples 2d, 3, 4, 5a, 5c, 6b-d) |

### Figure Specifications (`Images/`)

| Filename | Section | Content and Data Basis |
|---|---|---|
| `cmplx-01-argand-forms-demoivre.webp` | Section 1.3 | Two-panel Argand diagram: rectangular/polar/exponential/conjugate geometry of $z$ (left) and the four fourth roots of $z = -4\sqrt{3} + 4i = 8\angle 150^\circ$ on $|w| = 8^{1/4} \approx 1.682$ (right, Worked Example 1e) |
| `cmplx-02-branch-cut-riemann-trig.webp` | Section 2.3 | Two-panel plot: principal branch cut of $\operatorname{Ln} z$ on $(-\infty, 0]$ contrasting $\operatorname{Arg}(1 - i\sqrt{3}) = -\pi/3$ vs. $5\pi/3$ (left) and unbounded growth of $|\sin(\pi/2 + iy)| = \cosh y$ vs. real $|\sin x| \le 1$ (right) |
| `cmplx-03-cauchy-riemann-conformal-flow.webp` | Section 3.3 | Two-panel visualization: orthogonal harmonic families $u = x^2 - y^2$ (equipotentials) and $v = 2xy$ (streamlines) of $f(z) = z^2$ (left) and conformal image of Cartesian grid lines preserving $90^\circ$ at $w_0 = 2i$ (right) |
| `cmplx-04-laurent-annuli-singularities.webp` | Section 4.3 | Two-panel diagram: concentric domains $|z| < 1$, $1 < |z| < 2$, $|z| > 2$ for $f(z) = \frac{1}{(z-1)(z-2)}$ (left, Worked Example 4a) and modulus growth near $z_0 = 0$ for removable, simple pole, and double pole (right) |
| `cmplx-05-cauchy-contour-deformation.webp` | Section 5.3 | Two-panel contour figure: multiply-connected contour deformation around poles $z_1, z_2$ (left) and circle $|z| = 2$ enclosing double pole $z_0 = 1$ while excluding $z = 3$ (right, Worked Example 5b) |
| `cmplx-06-residue-contours-uhp-unit-nyquist.webp` | Section 6.4 | Three-panel contour template: UHP semicircle enclosing $i, 2i$ (left, Worked Example 6a), indented UHP contour bypassing real-axis pole $z = 0$ (center), and unit circle $|z| = 1$ enclosing $z_1 = -1/3$ while excluding $z_2 = -3$ (right, Worked Example 6c) |

[^log-branch]: Capote & Mandawe evaluates the principal value of $\ln(1 - j\sqrt{3})$ using $\theta = 300^\circ = 5\pi/3$ on the branch $0 \le \theta < 2\pi$ to obtain $0.693 + j5.236$. Standard complex analysis defines the principal branch $\operatorname{Ln} z$ on $-\pi < \operatorname{Arg} z \le \pi$, where $\theta = -\pi/3$ and the value is $0.6931 - 1.0472i$. On Philippine board exam MCQs, check which branch matches the printed options. *(Capote & Mandawe Ch. 10, pp. 249-250)*
