---
type: drill-set
generated: drill_to_md
drill: amath-complex-numbers-analytic-functions
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Complex Numbers, Analytic Functions, and Residue Calculus"
companion: "[[Complex Numbers, Analytic Functions, and Residue Calculus - Reviewer]]"
tags:
  - drill
---
# Complex Numbers, Analytic Functions, and Residue Calculus - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Complex Numbers, Analytic Functions, and Residue Calculus - Reviewer]].

## Formulas from memory

> [!question]- CN1F1. Four equivalent forms of a complex number $z$, plus conjugate $\bar{z}$ and modulus squared
> $$z = x + iy = r(\cos\theta + i\sin\theta) = r\angle\theta = r e^{i\theta}$$ with $r = |z| = \sqrt{x^2 + y^2}$, $\bar{z} = x - iy$, and $z\bar{z} = x^2 + y^2 = |z|^2$ ($\theta$ in radians for $e^{i\theta}$).

> [!question]- CN1F2. De Moivre's theorem for integer power $z^n$ and the $n$ distinct $n$-th roots $w_k$ of $z = r\angle\theta$
> $$z^n = r^n[\cos(n\theta) + i\sin(n\theta)] = r^n\angle(n\theta)$$ $$w_k = r^{1/n}\angle\left(\frac{\theta + 360^\circ k}{n}\right), \quad k = 0, 1, \dots, n - 1$$

> [!question]- CN1F3. Complex exponential $e^{x + iy}$, its modulus, and its imaginary period
> $$e^{x + iy} = e^x(\cos y + i\sin y)$$ with $y$ in radians, $|e^z| = e^x > 0$ (never zero), and imaginary period $2\pi i$ ($e^{z + 2\pi i} = e^z$).

> [!question]- CN1F4. Multi-valued complex logarithm $\ln z$, principal logarithm $\operatorname{Ln} z$, and general complex power $z^c$
> $$\ln z = \ln r + i(\theta + 2\pi k), \qquad \operatorname{Ln} z = \ln r + i\operatorname{Arg} z \;(-\pi < \operatorname{Arg} z \le \pi)$$ $$z^c = e^{c\ln z} \quad (\text{principal value: } e^{c\operatorname{Ln} z}), \quad z \neq 0$$

> [!question]- CN1F5. Complex $\sin z$ and $\cos z$ in exponential form, and rectangular expansions of $\sin(x + iy)$ and $\cos(x + iy)$
> $$\sin z = \frac{e^{iz} - e^{-iz}}{2i}, \qquad \cos z = \frac{e^{iz} + e^{-iz}}{2}$$ $$\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y, \qquad \cos(x + iy) = \cos x\cosh y - i\sin x\sinh y$$ with $x$ in radians.

> [!question]- CN1F6. Circular-hyperbolic bridge identities for $\cos(iy)$, $\sin(iy)$, $\cosh(iy)$, and $\sinh(iy)$
> $$\cos(iy) = \cosh y, \quad \sin(iy) = i\sinh y, \quad \cosh(iy) = \cos y, \quad \sinh(iy) = i\sin y$$ for real $y$.

> [!question]- CN1F7. Cauchy-Riemann equations in Cartesian and polar forms, plus the derivative $f'(z)$ when analytic
> Cartesian: $$u_x = v_y, \quad u_y = -v_x; \qquad f'(z) = u_x + iv_x = v_y - iu_y$$ Polar ($r > 0$): $$u_r = \frac{1}{r}v_\theta, \quad v_r = -\frac{1}{r}u_\theta; \qquad f'(z) = e^{-i\theta}(u_r + iv_r)$$

> [!question]- CN1F8. Mobius (linear fractional) transformation formula, non-degeneracy condition, and cross-ratio invariance
> $$w = \frac{az + b}{cz + d} \quad (ad - bc \neq 0)$$ $$\frac{(w - w_1)(w_2 - w_3)}{(w - w_3)(w_2 - w_1)} = \frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)}$$

> [!question]- CN1F9. Laurent series expansion of $f(z)$ on an annulus $r_1 < |z - z_0| < r_2$ and the definition of residue
> $$f(z) = \sum_{n=0}^{\infty} a_n(z - z_0)^n + \sum_{n=1}^{\infty} \frac{b_n}{(z - z_0)^n}$$ where $\operatorname{Res}(f, z_0) = b_1$ is the coefficient of $(z - z_0)^{-1}$.

> [!question]- CN1F10. Fundamental circle integral $\oint_{|z - z_0| = R} (z - z_0)^n\,dz$ (counterclockwise) and the ML-inequality
> $$\oint_{|z - z_0| = R} (z - z_0)^n\,dz = \begin{cases} 2\pi i & n = -1 \\ 0 & n \neq -1 \end{cases}, \qquad \left|\int_C f(z)\,dz\right| \le M L$$ where $|f(z)| \le M$ along curve $C$ of arc length $L$.

> [!question]- CN1F11. Cauchy's Integral Formula for functions and $n$-th derivatives inside a positively oriented contour $C$
> $$\oint_C \frac{f(z)}{z - z_0}\,dz = 2\pi i\,f(z_0), \qquad \oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}\,f^{(n)}(z_0)$$ for $f(z)$ analytic on and inside $C$ and $z_0$ strictly inside $C$.

> [!question]- CN1F12. Cauchy's Residue Theorem, simple-pole and order-$m$ pole residue formulas, and the unit-circle trig integral shortcut
> $$\oint_C f(z)\,dz = 2\pi i\sum_{j=1}^k \operatorname{Res}(f, z_j)$$ Simple pole: $\operatorname{Res}(f, z_0) = \lim_{z \to z_0}(z - z_0)f(z) = \frac{p(z_0)}{q'(z_0)}$. Order-$m$ pole: $\frac{1}{(m-1)!}\lim_{z \to z_0}\frac{d^{m-1}}{dz^{m-1}}[(z - z_0)^m f(z)]$. Unit-circle shortcut ($a > |b|$): $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta} = \frac{2\pi}{\sqrt{a^2 - b^2}}$.


## Problems with fresh numbers

### CN1P1

Rationalize the complex quotient $z = \frac{ 7.5 + 3.5i}{ 4 + 6i}$ into rectangular form $x + iy$.

> [!question]- Part 1. Find the real part $x$ and imaginary part $y$ of $z$.
> **Hint**
>
> Multiply numerator and denominator by the conjugate $4 - 6i$: $x = (ac + bd)/(c^2 + d^2)$ and $y = (bc - ad)/(c^2 + d^2)$.
>
> **Work**
>
> $c^2 + d^2 = 4^2 + 6^2 = 52$; $x = \frac{(7.5)(4) + (3.5)(6)}{ 52 } = 0.9808$; $y = \frac{(3.5)(4) - (7.5)(6)}{ 52 } = -0.5962$.
>
> **Answer:** $x = 0.9808$; $y = -0.5962$

### CN1P2

Use De Moivre's theorem to evaluate $w = (2 - 4i)^{ 4 }$.

> [!question]- Part 1. Find the modulus $|w| = r^n$.
> **Hint**
>
> $r = \sqrt{a^2 + b^2}$ and $|w| = r^n$.
>
> **Work**
>
> $r = \sqrt{ 2^2 + 4^2} = 4.4721$, so $|w| = (4.4721)^{ 4 } = 400.00$.
>
> **Answer:** $|w| = 400.00$

> [!question]- Part 2. Find the real part $x$ and imaginary part $y$ of $w = x + iy$.
> **Hint**
>
> In Quadrant IV, $\theta = \arctan(-b/a)$ (rad), then $x = r^n\cos(n\theta)$ and $y = r^n\sin(n\theta)$.
>
> **Work**
>
> $\theta = \arctan(-4/2) = -1.1071\text{ rad}$; $x = 400.00\cos(4\theta) = -112.00$; $y = 400.00\sin(4\theta) = 384.00$.
>
> **Answer:** $x = -112.00$; $y = 384.00$

### CN1P3

Consider the Quadrant II complex number $z = -4.0 + 10.0i$. We want all 4 distinct $4$-th roots $w_k = r^{1/n}\angle\left(\frac{\theta + 360^\circ k}{n}\right)$ ($k = 0, \dots, n - 1$) using $0^\circ \le \theta < 360^\circ$.

> [!question]- Part 1. Find the common modulus $|w_k| = r^{1/n}$ of every root.
> **Hint**
>
> $r = \sqrt{(-x)^2 + y^2}$, then take $r^{1/n}$.
>
> **Work**
>
> $r = \sqrt{(4.0)^2 + (10.0)^2} = 10.7703$, so $|w_k| = (10.7703)^{1/4 } = 1.8116$.
>
> **Answer:** $|w_k| = 1.8116$

> [!question]- Part 2. Find the polar angles (in degrees) of the first two roots, $w_0$ ($k = 0$) and $w_1$ ($k = 1$).
> **Hint**
>
> Quadrant II gives $\theta = 180^\circ - \arctan(y/x)$, then $\phi_0 = \theta/n$ and $\phi_1 = \phi_0 + 360^\circ/n$.
>
> **Work**
>
> $\theta = 180^\circ - \arctan(10.0/4.0) = 111.80^\circ$; $\phi_0 = 111.80^\circ/4 = 27.95^\circ$; $\phi_1 = 27.95^\circ + 90.00^\circ = 117.95^\circ$.
>
> **Answer:** $phi_0 = 27.95$ deg; $phi_1 = 117.95$ deg

### CN1P4

Let $z = 6.0 + 5.5i$ (Quadrant I). Use the standard principal branch $-\pi < \operatorname{Arg} z \le \pi$ in radians.

> [!question]- Part 1. Find the real part ($\ln r$) and imaginary part ($\operatorname{Arg} z$, in rad) of the principal logarithm $\operatorname{Ln} z$.
> **Hint**
>
> $r = \sqrt{a^2 + b^2}$ and $\operatorname{Arg} z = \arctan(b/a)$ in radians.
>
> **Work**
>
> $r = \sqrt{(6.0)^2 + (5.5)^2} = 8.1394$; $\ln r = 2.0967$; $\operatorname{Arg} z = \arctan(5.5/6.0) = 0.7419\text{ rad}$.
>
> **Answer:** $Re(Ln z) = 2.0967$; $Im(Ln z) = 0.7419$ rad

> [!question]- Part 2. Find the real and imaginary parts of the principal value of $z^i = e^{i\operatorname{Ln} z}$.
> **Hint**
>
> $e^{i(\ln r + i\theta)} = e^{-\theta}[\cos(\ln r) + i\sin(\ln r)]$ with $\ln r$ in radians.
>
> **Work**
>
> $e^{-\theta} = e^{-0.7419 } = 0.4762$; $\operatorname{Re}(z^i) = 0.4762\cos(2.0967) = -0.2391$; $\operatorname{Im}(z^i) = 0.4762\sin(2.0967) = 0.4118$.
>
> **Answer:** $Re(z^i) = -0.2391$; $Im(z^i) = 0.4118$

### CN1P5

Evaluate the complex sine $\sin(2.00 + 0.70i)$ with the real part in radians.

> [!question]- Part 1. Find the real part and imaginary part of $\sin(2.00 + 0.70i)$.
> **Hint**
>
> $\sin(x + iy) = \sin x\cosh y + i\cos x\sinh y$ with $x$ in radians.
>
> **Work**
>
> $\cosh(0.70) = 1.2552$, $\sinh(0.70) = 0.7586$; $\operatorname{Re} = \sin(2.00)(1.2552) = 1.1413$; $\operatorname{Im} = \cos(2.00)(0.7586) = -0.3157$.
>
> **Answer:** $Re = 1.1413$; $Im = -0.3157$

> [!question]- Part 2. Find the modulus $|\sin(2.00 + 0.70i)|$.
> **Hint**
>
> $|\sin z| = \sqrt{\operatorname{Re}^2 + \operatorname{Im}^2} = \sqrt{\sin^2 x + \sinh^2 y}$.
>
> **Work**
>
> $|\sin z| = \sqrt{(1.1413)^2 + (-0.3157)^2} = 1.1842$.
>
> **Answer:** $|sin z| = 1.1842$

### CN1P6

Evaluate the counterclockwise contour integral $I = \oint_{|z|=5 } \frac{e^{ 2.25z}}{(z - 1.00)^2}\,dz$ using Cauchy's Integral Formula for Derivatives.

> [!question]- Part 1. With $f(z) = e^{ 2.25z}$, find $f'(1.00)$.
> **Hint**
>
> $f'(z) = k e^{kz}$ evaluated at $z_0 = a$.
>
> **Work**
>
> $f'(1.00) = (2.25)e^{(2.25)(1.00)} = 21.3474$.
>
> **Answer:** $f'(a) = 21.3474$

> [!question]- Part 2. Write the contour integral as $I = B i$ and find the real coefficient $B$.
> **Hint**
>
> Since $|a| < R$, $z_0 = a$ lies inside $C$ and $I = \frac{2\pi i}{1!} f'(a)$.
>
> **Work**
>
> $I = 2\pi i \cdot f'(1.00) = 2\pi(21.3474)i = 134.1297i$, so $B = 134.1297$.
>
> **Answer:** $B = 134.1297$

### CN1P7

Evaluate the real improper integral $I = \int_{-\infty}^{\infty} \frac{dx}{(x^2 + 9)(x^2 + 25)}$ by closing in the upper half-plane (UHP).

> [!question]- Part 1. Find the full-line integral $I = \int_{-\infty}^{\infty} \frac{dx}{(x^2 + 9)(x^2 + 25)}$.
> **Hint**
>
> Simple UHP poles at $z_1 = 3i$ and $z_2 = 5i$ give $I = 2\pi i[\operatorname{Res}(f, ai) + \operatorname{Res}(f, bi)] = \frac{\pi}{ab(a + b)}$.
>
> **Work**
>
> $I = \frac{\pi}{(3)(5)(3 + 5)} = 0.0262$.
>
> **Answer:** $I = 0.02618$

> [!question]- Part 2. By even symmetry, find the half-line integral $\int_0^{\infty} \frac{dx}{(x^2 + 9)(x^2 + 25)}$.
> **Hint**
>
> For an even integrand, $\int_0^{\infty} f(x)\,dx = \frac{1}{2}\int_{-\infty}^{\infty} f(x)\,dx$.
>
> **Work**
>
> $\int_0^{\infty} = \frac{I}{2} = \frac{ 0.0262 }{2} = 0.0131$.
>
> **Answer:** $I_half = 0.01309$

### CN1P8

Evaluate the trigonometric integral $I = \int_0^{2\pi} \frac{d\theta}{ 9 + 1\cos\theta}$ using the unit-circle substitution $z = e^{i\theta}$ ($|z| = 1$).

> [!question]- Part 1. Find the pole $z_1$ of $\frac{1}{b z^2 + 2a z + b}$ that lies strictly inside the unit circle $|z| < 1$.
> **Hint**
>
> Roots of $b z^2 + 2a z + b = 0$ are $z = (-a \pm \sqrt{a^2 - b^2})/b$; the one with $|z_1| < 1$ uses the $+$ sign.
>
> **Work**
>
> $\sqrt{a^2 - b^2} = \sqrt{ 9^2 - 1^2} = 8.9443$; $z_1 = \frac{-9 + 8.9443 }{ 1 } = -0.0557$.
>
> **Answer:** $z_1 = -0.05573$

> [!question]- Part 2. Find the value of the definite integral $I$.
> **Hint**
>
> $I = \frac{2\pi}{\sqrt{a^2 - b^2}}$ (from $2\pi i \cdot \frac{2}{i}\operatorname{Res}$ at $z_1$).
>
> **Work**
>
> $I = \frac{2\pi}{\sqrt{ 9^2 - 1^2}} = \frac{2\pi}{ 8.9443 } = 0.7025$.
>
> **Answer:** $I = 0.7025$


## Terms

> [!question]- CN1T1. Argand plane and complex conjugate $\bar{z}$
> The **Argand plane** plots $x = \operatorname{Re}(z)$ horizontally and $y = \operatorname{Im}(z)$ vertically, where multiplying by $i$ rotates $90^\circ$ counterclockwise. The **complex conjugate** $\bar{z} = x - iy$ reflects $z$ across the real axis and satisfies $z\bar{z} = |z|^2$.

> [!question]- CN1T2. Modulus ($r$) and principal argument ($\operatorname{Arg} z$)
> The **modulus** $r = |z| = \sqrt{x^2 + y^2}$ is the distance from the origin to $(x, y)$. The **principal argument** $\operatorname{Arg} z$ is the unique counterclockwise angle from the positive real axis restricted to $(-\pi, \pi]$ radians.

> [!question]- CN1T3. Branch point and branch cut of the principal logarithm $\operatorname{Ln} z$
> $z = 0$ is a **branch point** because looping once around $0$ shifts $\ln z$ by $2\pi i$ onto a new sheet. The non-positive real ray $(-\infty, 0]$ is the **branch cut**, where $\operatorname{Arg} z$ jumps discontinuously between $+\pi$ and $-\pi$.

> [!question]- CN1T4. Analytic (holomorphic) function vs. entire function
> A function is **analytic** at $z_0$ if it is complex-differentiable throughout some open disk $|z - z_0| < \delta$ around $z_0$. It is **entire** if it is analytic at every finite point of $\mathbb{C}$ (such as polynomials, $e^z$, $\sin z$, and $\cos z$).

> [!question]- CN1T5. Harmonic function and harmonic conjugate
> A real function $u(x, y)$ is **harmonic** if it satisfies Laplace's equation $\nabla^2 u = u_{xx} + u_{yy} = 0$. Its **harmonic conjugate** $v(x, y)$ is a harmonic partner satisfying the Cauchy-Riemann equations so that $f(z) = u + iv$ is analytic.

> [!question]- CN1T6. Conformal mapping and critical point
> An analytic map $w = f(z)$ is **conformal** wherever $f'(z_0) \neq 0$, preserving both the magnitude and orientation of angles between intersecting curves. A point where $f'(z_0) = 0$ is a **critical point**, where angles are multiplied by an integer factor.

> [!question]- CN1T7. Mobius transformation and Joukowsky transformation
> A **Mobius transformation** $w = (az + b)/(cz + d)$ ($ad - bc \neq 0$) maps circles and lines to circles and lines and is fixed by three point pairs. The **Joukowsky transformation** $w = z + c^2/z$ maps a circular cylinder in 2D potential flow onto an airfoil profile.

> [!question]- CN1T8. Analytic part vs. principal part of a Laurent series
> In $f(z) = \sum_{n=0}^{\infty} a_n(z - z_0)^n + \sum_{n=1}^{\infty} b_n(z - z_0)^{-n}$, the non-negative power sum is the **analytic part** and the negative power sum is the **principal part**, which governs the singularity at $z_0$.

> [!question]- CN1T9. Three types of isolated singularities (removable, pole of order $m$, essential)
> Around an isolated singularity $z_0$: **removable** has zero negative Laurent powers (finite limit); **pole of order $m$** ends at $b_m(z - z_0)^{-m}$ ($|f| \to \infty$); **essential** has infinitely many nonzero negative powers (approaches every complex value nearby).

> [!question]- CN1T10. Residue $\operatorname{Res}(f, z_0)$ and meromorphic function
> The **residue** $\operatorname{Res}(f, z_0) = b_1$ is the coefficient of $(z - z_0)^{-1}$ in the Laurent series about $z_0$, which is the only term surviving contour integration around $z_0$. A **meromorphic** function is analytic on a domain except for isolated poles.


## Theory check

> [!question]- CN1C1. Why is $f(z) = |z|^2 = x^2 + y^2$ nowhere analytic even though its derivative exists at $z = 0$?
> With $u = x^2 + y^2$ and $v = 0$, the Cauchy-Riemann equations give $2x = 0$ and $2y = 0$, which hold only at the isolated point $(0, 0)$. Because no open disk around $0$ satisfies Cauchy-Riemann, $f$ is differentiable at $0$ alone and analytic nowhere.

> [!question]- CN1C2. Why are $|\sin z|$ and $|\cos z|$ unbounded in $\mathbb{C}$ even though $|\sin x| \le 1$ and $|\cos x| \le 1$ on the real axis?
> Because $|\sin(x + iy)|^2 = \sin^2 x + \sinh^2 y$ and $|\cos(x + iy)|^2 = \cos^2 x + \sinh^2 y$, both grow like $\frac{1}{2}e^{|y|}$ as $|y| \to \infty$. That is why complex equations such as $\cos z = 2$ have solutions.

> [!question]- CN1C3. Why does the Maclaurin series of $g(x) = \frac{1}{1 + x^2}$ stop converging at $|x| = 1$ even though $g(x)$ is smooth for all real $x$?
> The radius of convergence of a Taylor series equals the distance from $z_0$ to the nearest singularity in $\mathbb{C}$. In the complex plane, $1/(1 + z^2)$ has poles at $z = \pm i$, whose distance from $z_0 = 0$ is $R = |\pm i| = 1$.

> [!question]- CN1C4. How do the Cauchy-Riemann equations guarantee that level curves $u = c_1$ and $v = c_2$ intersect orthogonally where $f'(z) \neq 0$?
> Their gradient dot product is $\nabla u \cdot \nabla v = u_x v_x + u_y v_y = u_x(-u_y) + u_y(u_x) = 0$. In 2D engineering fields, this pairs orthogonal equipotentials with streamlines (potential flow) or isotherms with heat-flux lines (conduction).

> [!question]- CN1C5. What is the convention split on the principal logarithm $\operatorname{Ln} z$ when $\operatorname{Im}(z) < 0$, and how do you handle it on board exams?
> Modern texts define $\operatorname{Ln} z$ on $-\pi < \operatorname{Arg} z \le \pi$, while some older Philippine board reviewers use $0 \le \theta < 2\pi$. For points in Quadrants III and IV, the two differ by $2\pi i$; compute the $(-\pi, \pi]$ value first and add $2\pi i$ only if the MCQ options clearly use $[0, 2\pi)$.

> [!question]- CN1C6. State the Cauchy-Goursat Theorem, Morera's Theorem, and Liouville's Theorem.
> **Cauchy-Goursat:** if $f$ is analytic in a simply connected domain $D$, then $\oint_C f(z)\,dz = 0$ for every closed contour $C \subset D$. **Morera:** conversely, if $f$ is continuous on $D$ and every closed contour integral is $0$, $f$ is analytic. **Liouville:** every bounded entire function is constant.

> [!question]- CN1C7. When evaluating $\int_{-\infty}^{\infty} R(x)\cos(ax)\,dx$ ($a > 0$) by Jordan's Lemma, why must you substitute $e^{iaz}$ instead of $\cos(az)$?
> On the upper half-plane semicircle ($y > 0$), $|e^{iaz}| = e^{-ay} \le 1$ decays exponentially so the arc integral vanishes as $R \to \infty$. In contrast, $|\cos(az)| \sim \frac{1}{2}e^{ay}$ blows up exponentially in the UHP and breaks the semicircular bound.

> [!question]- CN1C8. How do the Argument Principle and Rouche's Theorem count zeros, and how does the Argument Principle connect to Nyquist stability?
> The **Argument Principle** gives $\frac{1}{2\pi}\Delta_C \arg f(z) = Z - P$ (zeros minus poles inside $C$); for Nyquist stability, closing clockwise around the unstable right half-plane requires $Z = 0$ so $G(j\omega)H(j\omega)$ encircles $-1 + 0j$ counterclockwise $N = P$ times. **Rouche's Theorem** states that if $|g(z)| < |f(z)|$ on $C$, then $f$ and $f + g$ have the same number of zeros inside $C$.
