---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
topic: "Advanced math: matrices, vectors & complex numbers"
drill: amath-complex-numbers-analytic-functions
board-subject: MESL
tags:
  - advanced-mathematics-for-me
  - reviewer
  - complex-numbers
  - analytic-functions
  - residue-calculus
---
# Complex Numbers, Analytic Functions, and Residue Calculus - Reviewer

> [!abstract] What this lesson asks for
> - Convert between rectangular, polar, and exponential forms; apply De Moivre's theorem for powers and $n$-th roots.
> - Evaluate complex exponentials, logarithms, general powers $z^c$, and complex trig functions in radians.
> - Test analyticity with Cauchy-Riemann equations and find harmonic conjugates or Mobius maps.
> - Expand Taylor or Laurent series on concentric annuli and classify isolated singularities.
> - Evaluate closed contour integrals and real improper or trig integrals using Cauchy's Integral Formula and residues.

Full treatment and derivations: [[Complex Numbers, Analytic Functions, and Residue Calculus]].

## 1. Terms

- **Argand plane:** 2D plane plotting $\operatorname{Re}(z) = x$ horizontally and $\operatorname{Im}(z) = y$ vertically, where $i^2 = -1$ rotates by $90^\circ$ counterclockwise.
- **Conjugate ($\bar{z}$):** Reflection $x - iy$ across the real axis; $z\bar{z} = x^2 + y^2 = |z|^2$.
- **Modulus ($r$) and argument ($\theta$):** Radius $\sqrt{x^2 + y^2}$ and counterclockwise angle from $+x$, adjusted for quadrant.
- **Principal logarithm ($\operatorname{Ln} z$):** Single-valued branch $\ln r + i\operatorname{Arg} z$ on $-\pi < \operatorname{Arg} z \le \pi$, cut along $(-\infty, 0]$.
- **Analytic function:** Complex-differentiable on an open disk around $z_0$; **entire** if analytic on all of $\mathbb{C}$.
- **Harmonic conjugate ($v$):** Imaginary part of an analytic $f = u + iv$; both satisfy $\nabla^2 u = \nabla^2 v = 0$ with orthogonal level curves where $f'(z) \neq 0$.
- **Conformal map:** Analytic map where $f'(z_0) \neq 0$, preserving angle magnitude and orientation. **Mobius maps** $w = (az + b)/(cz + d)$ ($ad - bc \neq 0$) send circles and lines to circles and lines.
- **Laurent series:** Unique expansion on $r_1 < |z - z_0| < r_2$ with analytic part ($n \ge 0$) and principal part ($n < 0$).
- **Residue ($\operatorname{Res}(f, z_0)$):** Coefficient $b_1$ of $(z - z_0)^{-1}$ in the Laurent series around $z_0$.
- **Isolated singularities:** **Removable** (no negative powers), **pole of order $m$** (ends at $b_m(z - z_0)^{-m}$), or **essential** (infinitely many negative powers).

## 2. Formulas

Powers of $i$ repeat every 4: $i^1 = i$, $i^2 = -1$, $i^3 = -i$, $i^4 = 1$.

$$z = x + iy = r(\cos\theta + i\sin\theta) = r\angle\theta = r e^{i\theta}$$

$$z^n = r^n\angle(n\theta), \qquad w_k = r^{1/n}\angle\!\left(\frac{\theta + 360^\circ k}{n}\right) \;\;(k = 0, \dots, n-1)$$

![[cmplx-01-argand-forms-demoivre.webp|420]]
*Argand forms (left) and fourth roots of $-4\sqrt{3} + 4i = 8\angle 150^\circ$ (right). Section 1.3.*

| Function / Rule | Formula | Condition |
|---|---|---|
| Product / quotient | $z_1 z_2 = r_1 r_2\angle(\theta_1+\theta_2)$; $z_1/z_2 = (r_1/r_2)\angle(\theta_1-\theta_2)$ | $z_2 \neq 0$ |
| Exponential | $e^{x+iy} = e^x(\cos y + i\sin y)$ | $y$ in rad; period $2\pi i$ |
| Logarithm | $\ln z = \ln r + i(\theta + 2\pi k)$; $\operatorname{Ln} z = \ln r + i\operatorname{Arg} z$ | $-\pi < \operatorname{Arg} z \le \pi$ rad |
| Complex power | $z^c = e^{c\ln z}$ (principal: $e^{c\operatorname{Ln} z}$) | $z \neq 0$ |
| Complex trig | $\sin(x+iy) = \sin x\cosh y + i\cos x\sinh y$; $\cos(x+iy) = \cos x\cosh y - i\sin x\sinh y$ | $x$ in rad |
| Hyperbolic bridge | $\cos(iy) = \cosh y$, $\sin(iy) = i\sinh y$, $\cosh(iy) = \cos y$, $\sinh(iy) = i\sin y$ | $y \in \mathbb{R}$ |
| Inverse trig | $\arcsin z = -i\ln(iz \pm \sqrt{1-z^2})$; $\arccos z = -i\ln(z \pm \sqrt{z^2-1})$; $\arctan z = \frac{i}{2}\ln\frac{1-iz}{1+iz}$ | Multi-valued |

![[cmplx-02-branch-cut-riemann-trig.webp|420]]
*Branch cut of $\operatorname{Ln} z$ (left) and unbounded growth of $|\sin(\pi/2 + iy)| = \cosh y$ (right). Section 2.3.*

$$u_x = v_y, \quad u_y = -v_x; \qquad f'(z) = u_x + iv_x = v_y - iu_y$$

Polar Cauchy-Riemann ($r > 0$): $u_r = \frac{1}{r}v_\theta$, $v_r = -\frac{1}{r}u_\theta$, $f'(z) = e^{-i\theta}(u_r + iv_r)$.

![[cmplx-03-cauchy-riemann-conformal-flow.webp|420]]
*Orthogonal families of $f(z) = z^2$ (left) and conformal grid at $w_0 = 2i$ (right). Section 3.3.*

$$f(z) = \sum_{n=0}^{\infty} a_n(z-z_0)^n + \sum_{n=1}^{\infty} \frac{b_n}{(z-z_0)^n} \qquad (r_1 < |z-z_0| < r_2)$$

![[cmplx-04-laurent-annuli-singularities.webp|420]]
*Concentric domains for $\frac{1}{(z-1)(z-2)}$ (left) and pole growth near $z_0 = 0$ (right). Section 4.3.*

$$\oint_C \frac{f(z)}{(z-z_0)^{n+1}}\,dz = \frac{2\pi i}{n!}f^{(n)}(z_0), \qquad \oint_C f(z)\,dz = 2\pi i \sum_{j=1}^k \operatorname{Res}(f, z_j)$$

![[cmplx-05-cauchy-contour-deformation.webp|420]]
*Contour deformation (left) and $|z| = 2$ enclosing $z_0 = 1$ while excluding $z = 3$ (right). Section 5.3.*

| Rule | Formula | Condition |
|---|---|---|
| ML-inequality | $\|\int_C f(z)\,dz\| \le ML$ | $\|f(z)\| \le M$, length $L$ |
| Simple pole ($m=1$) | $\operatorname{Res}(f, z_0) = \lim_{z \to z_0}(z-z_0)f(z) = p(z_0)/q'(z_0)$ | $q(z_0)=0, q'(z_0)\neq 0$ |
| Order-$m$ pole | $\operatorname{Res}(f, z_0) = \frac{1}{(m-1)!}\lim_{z \to z_0}\frac{d^{m-1}}{dz^{m-1}}[(z-z_0)^m f(z)]$ | $m \ge 1$ |
| Rational / Fourier | $\int_{-\infty}^{\infty} R(x)e^{iax}\,dx = 2\pi i\sum_{\operatorname{Im}(z_j)>0}\operatorname{Res}(R(z)e^{iaz}, z_j)$ | $a > 0$ |
| Unit circle | $z = e^{i\theta}$, $\cos\theta = \frac{z+z^{-1}}{2}$, $\sin\theta = \frac{z-z^{-1}}{2i}$, $d\theta = \frac{dz}{iz}$ | Poles with $\|z\| < 1$ |
| Trig shortcut | $\int_0^{2\pi} \frac{d\theta}{a + b\cos\theta} = \int_0^{2\pi} \frac{d\theta}{a + b\sin\theta} = \frac{2\pi}{\sqrt{a^2 - b^2}}$ | $a > \|b\|$ |
| Argument Principle | $\frac{1}{2\pi i}\oint_C \frac{f'(z)}{f(z)}\,dz = Z - P$ | No zeros/poles on $C$ |

![[cmplx-06-residue-contours-uhp-unit-nyquist.webp|420]]
*UHP semicircle (left), indented contour (center), and unit circle $|z| = 1$ (right). Section 6.4.*

## 3. Worked answers

**1. Quotient:** Rationalize $\frac{6 + 2.5i}{3 + 4i}$.
- $\frac{(6 + 2.5i)(3 - 4i)}{3^2 + 4^2} = \frac{28 - 16.5i}{25} = \boxed{1.12 - 0.66i}$

**2. De Moivre power:** Evaluate $(2 - 3i)^6$.
- $r = \sqrt{13}$; $\theta = \arctan(-3/2) = -56.3099^\circ$ (Q IV)
- $r^6 = 2{,}197$; $6\theta = -337.8596^\circ \equiv 22.1404^\circ$
- $2{,}197(\cos 22.1404^\circ + i\sin 22.1404^\circ) = \boxed{2{,}035 + 828i}$

**3. Fourth roots:** Find the fourth roots of $-4\sqrt{3} + 4i$.
- $r = 8$; $\theta = 150^\circ$ (Q II); $r^{1/4} = 1.6818$; spacing $= 90^\circ$
- $\boxed{1.6818\angle 37.5^\circ,\; 1.6818\angle 127.5^\circ,\; 1.6818\angle 217.5^\circ,\; 1.6818\angle 307.5^\circ}$

**4. Logarithm, power, and trig:** Principal $\operatorname{Ln}(1 - i\sqrt{3})$, principal $i^i$, and $\sin(0.94 + 0.43i)$.
- $\operatorname{Ln}(1 - i\sqrt{3}) = \ln 2 - i(\pi/3)\text{ rad} = \boxed{0.6931 - 1.0472i}$
- $i^i = e^{i(i\pi/2)} = e^{-\pi/2} = \boxed{0.2079}$
- $\sin(0.94\text{ rad})\cosh(0.43) + i\cos(0.94\text{ rad})\sinh(0.43) = \boxed{0.8834 + 0.2615i}$

**5. Harmonic conjugate:** Find $v(x,y)$ for $u = x^3 - 3xy^2 + 2x$ with $v(0,0) = 0$.
- $v = \int u_x\,dy = 3x^2 y - y^3 + 2y + h(x)$
- $v_x = 6xy + h'(x) = -u_y = 6xy \implies h(x) = 0$
- $\boxed{v(x,y) = 3x^2 y - y^3 + 2y,\; f(z) = z^3 + 2z}$

**6. Cauchy Integral Formula:** Evaluate $\oint_{|z|=2} \frac{e^z}{(z - 1)^2}\,dz$ (counterclockwise).
- $z_0 = 1$ inside $|z| = 2$; $f(z) = e^z$, $n = 1$
- $\frac{2\pi i}{1!} f'(1) = 2\pi e\,i = \boxed{17.0795\,i}$

**7. Real integrals via residues:**
- $\int_{-\infty}^{\infty} \frac{dx}{(x^2+1)(x^2+4)} = 2\pi i\left(\frac{1}{6i} - \frac{1}{12i}\right) = \boxed{\frac{\pi}{6} \approx 0.5236}$
- $\int_{-\infty}^{\infty} \frac{\cos(2x)}{x^2+9}\,dx = \operatorname{Re}\!\left[2\pi i\left(\frac{e^{-6}}{6i}\right)\right] = \boxed{\frac{\pi}{3}e^{-6} \approx 0.002596}$
- $\int_0^{2\pi} \frac{d\theta}{5 + 3\cos\theta} = \frac{2\pi}{\sqrt{5^2 - 3^2}} = \boxed{\frac{\pi}{2} \approx 1.5708}$

## 4. Traps

- **Degrees in $e^{i\theta}$, $\ln z$, or $\sin(x+iy)$:** Always use **radians**.
- **Quadrant error on $\arctan(y/x)$:** Add $180^\circ$ in Q II; adjust by $\pm 180^\circ$ in Q III.
- **Branch split on $\operatorname{Ln} z$:** Standard texts use $-\pi < \operatorname{Arg} z \le \pi$; Capote & Mandawe (pp. 249-250) uses $0 \le \theta < 2\pi$, giving $0.6931 + 5.2360i$ for $\operatorname{Ln}(1 - i\sqrt{3})$. Match the MCQ options.
- **Product log rule:** $\operatorname{Ln}(z_1 z_2)$ can differ from $\operatorname{Ln} z_1 + \operatorname{Ln} z_2$ by $\pm 2\pi i$.
- **Unbounded trig:** $|\cos(iy)| = \cosh y \ge 1$ grows without bound off the real axis.
- **Point differentiability:** $|z|^2$ satisfies Cauchy-Riemann at $z = 0$ only; it is **analytic nowhere**.
- **Cauchy-Riemann sign:** $u_y = -v_x$, never $+v_x$.
- **Laurent expansion with $|q| > 1$:** On $1 < |z| < 2$, expand $\frac{1}{z-1}$ in $1/z$, not in $z$.
- **Outside poles:** Poles outside $C$ (or in the lower half-plane) contribute zero.
- **Missing $(m-1)!$:** Divide the $(m-1)$-th derivative by $(m-1)!$ for poles of order $m \ge 2$.
- **Jordan's Lemma:** Replace $\cos(ax)$ with $e^{iaz}$ (never $\cos(az)$), then take the real part.
- **Half-line even integrals:** Divide $\int_{-\infty}^{\infty} f(x)\,dx$ by $2$ when asked for $\int_0^{\infty} f(x)\,dx$.
