---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Integral calculus"
drill: calc2-techniques-of-integration
board-subject: MESL
tags:
  - calculus-2
  - reviewer
  - integral-calculus
  - techniques-of-integration
---

# Techniques of Integration - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate products and single transcendental functions using integration by parts (LIATE), tabular integration, cyclic integration by parts, and reduction formulas.
> - Integrate powers and products of trig/hyperbolic functions, and apply Wallis's formula on $[0,\pi/2]$ or $[0,\pi/(2k)]$.
> - Eliminate quadratic radicals via trig substitution (completing the square) and rational trig expressions via Weierstrass substitution $t=\tan(x/2)$.
> - Divide improper rational functions first, then decompose proper fractions across the four partial-fraction cases.
> - Evaluate Type 1 and Type 2 improper integrals, apply comparison tests, use the Leibniz rule, and apply Gamma/Beta/elliptic identities.
> - Approximate definite integrals with $M_n$, $T_n$, Simpson's $1/3$ ($S_n$), and Simpson's $3/8$, and compute error bounds.

Full treatment, derivations, and worked examples: [[Techniques of Integration]].

## 1. Terms

- **Integration by parts (IBP):** Reverses the product rule as $\int u,dv = uv - \int v,du$. Choose $u$ by **LIATE** (Logarithmic, Inverse trig/hyperbolic, Algebraic, Trigonometric, Exponential); set $dv$ to the rest including $dx$.
- **Tabular integration:** Two-column ($D$/$I$) shortcut for $\int P(x)g(x),dx$ when polynomial $P(x)$ differentiates to $0$ and $g(x)$ integrates repeatedly; pair diagonally with alternating signs starting at $+$.
- **Reduction (recursion) formula:** Expresses $I_n$ in terms of an algebraic/trig term plus a lower-order integral ($I_{n-1}$ or $I_{n-2}$).
- **Wallis's formula:** Double-factorial shortcut for $\int_0^{\pi/2}\sin^m u\cos^n u,du$ without finding an antiderivative.
- **Weierstrass substitution:** Half-angle tangent substitution $t=\tan(x/2)$ on $(-\pi,\pi)$ converting any rational function of $\sin x,\cos x$ into a rational function of $t$.
- **Proper vs. improper rational function:** $P(x)/Q(x)$ is proper if $\deg P < \deg Q$ and improper if $\deg P \ge \deg Q$; divide first when improper.
- **Heaviside cover-up rule:** For a non-repeated linear factor $(x-r_i)$, cover it in the denominator and evaluate the rest at $x=r_i$.
- **Improper integral:** Fails boundedness via infinite limit (Type 1) or infinite discontinuity at an endpoint/interior point (Type 2). Converges only if every defining one-sided limit is finite.
- **Cauchy principal value (PV):** Symmetric limit $\lim_{R\to\infty}\int_{-R}^R f(x),dx$. A finite PV does not imply convergence.
- **Non-elementary integrals:** Functions with no elementary antiderivative: $\int e^{-x^2},dx$, $\int\frac{\sin x}{x},dx$, $\int\sin(x^2),dx$, $\int\frac{e^x}{x},dx$, and elliptic integrals ($0<k<1$).

## 2. Formulas

**IBP, cyclic forms, and reduction formulas** $$\int u,dv = uv - \int v,du, \qquad \int\ln u,du = u\ln u - u + C$$ $$\int e^{ax}\sin(bx),dx = \frac{e^{ax}(a\sin bx - b\cos bx)}{a^2+b^2}+C, \qquad \int e^{ax}\cos(bx),dx = \frac{e^{ax}(a\cos bx + b\sin bx)}{a^2+b^2}+C$$ $$\int\sin^n x,dx = -\frac{1}{n}\sin^{n-1}x\cos x+\frac{n-1}{n}\int\sin^{n-2}x,dx \quad (n\ge 2)$$ $$\int\cos^n x,dx = \frac{1}{n}\cos^{n-1}x\sin x+\frac{n-1}{n}\int\cos^{n-2}x,dx \quad (n\ge 2)$$ $$\int\sec^n x,dx = \frac{1}{n-1}\sec^{n-2}x\tan x+\frac{n-2}{n-1}\int\sec^{n-2}x,dx \quad (n\ge 2)$$

![[c2-2-01.png|420]]
*Complementary areas for IBP in the uv-plane (a), and cyclic integrand y = e^x sin x bounded by ±e^x (b).*

**Trigonometric integrals and Wallis's formula**

- $\int\sin^2 u,du=\frac{u}{2}-\frac{\sin 2u}{4}+C$; $\int\cos^2 u,du=\frac{u}{2}+\frac{\sin 2u}{4}+C$.
- $\int\tan u,du=\ln\lvert\sec u\rvert+C$; $\int\cot u,du=\ln\lvert\sin u\rvert+C$; $\int\sec u,du=\ln\lvert\sec u+\tan u\rvert+C$; $\int\csc u,du=\ln\lvert\csc u-\cot u\rvert+C$.
- Product-to-sum: $\sin A\cos B=\frac{1}{2}[\sin(A+B)+\sin(A-B)]$, $\sin A\sin B=\frac{1}{2}[\cos(A-B)-\cos(A+B)]$, $\cos A\cos B=\frac{1}{2}[\cos(A-B)+\cos(A+B)]$.

$$\int_0^{\pi/2}\sin^m u\cos^n u,du = \frac{[(m-1)(m-3)\cdots][(n-1)(n-3)\cdots]}{(m+n)(m+n-2)\cdots}\cdot\alpha$$ Here $\alpha=\pi/2$ if both $m,n$ are even (including $0$); else $\alpha=1$. For argument $ku$ on $[0,\pi/(2k)]$, multiply by $1/k$.

![[c2-2-02.png|420]]
*Wallis integrands sin^m x cos^n x on [0, π/2], showing rapid area shrinkage as m + n grows.*

**Trig, inverse-trig, and Weierstrass substitutions ($a>0$)**

| Radical | Substitution | $\theta$ domain | Result |
| :---- | :---- | :---- | :---- |
| $\sqrt{a^2-u^2}$ | $u=a\sin\theta$ | $[-\pi/2,\pi/2]$ | $a\cos\theta$ |
| $\sqrt{a^2+u^2}$ | $u=a\tan\theta$ | $(-\pi/2,\pi/2)$ | $a\sec\theta$ |
| $\sqrt{u^2-a^2}$ | $u=a\sec\theta$ | $[0,\pi/2)$ or $[\pi,3\pi/2)$ | $a\tan\theta$ |

- $\int\frac{du}{\sqrt{a^2-u^2}}=\arcsin\frac{u}{a}+C$; $\int\frac{du}{a^2+u^2}=\frac{1}{a}\arctan\frac{u}{a}+C$; $\int\frac{du}{u\sqrt{u^2-a^2}}=\frac{1}{a}\operatorname{arcsec}\frac{\lvert u\rvert}{a}+C$.
- $\int\frac{du}{a^2-u^2}=\frac{1}{2a}\ln\left\lvert\frac{a+u}{a-u}\right\rvert+C$; $\int\frac{du}{\sqrt{u^2\pm a^2}}=\ln\left\lvert u+\sqrt{u^2\pm a^2}\right\rvert+C$.
- Weierstrass ($t=\tan(x/2)$): $\sin x=\frac{2t}{1+t^2}$, $\cos x=\frac{1-t^2}{1+t^2}$, $dx=\frac{2,dt}{1+t^2}$.

![[c2-2-03.png|420]]
*Reference right triangles for the three trig substitutions and unit-circle projection for t = tan(x/2).*

**Partial fractions (after long division if $\deg P \ge \deg Q$)**

- $(ax+b)$: $\frac{A}{ax+b}$.
- $(ax+b)^m$: $\frac{A_1}{ax+b}+\cdots+\frac{A_m}{(ax+b)^m}$.
- $(ax^2+bx+c)$ irreducible: $\frac{Bx+C}{ax^2+bx+c}$ (or $\frac{B(2ax+b)+C}{ax^2+bx+c}$).
- $(ax^2+bx+c)^k$ irreducible: $\sum_{j=1}^k\frac{B_jx+C_j}{(ax^2+bx+c)^j}$.

![[c2-2-04.png|420]]
*Partial fraction split of x / [(x+1)(x+2)] into 2/(x+2) - 1/(x+1) with shaded area over [2, 4].*

**Improper, Leibniz, Gamma/Beta, and quadrature ($h=\frac{b-a}{n}$)**

- $p$-integrals: $\int_1^\infty x^{-p},dx$ converges iff $p>1$; $\int_0^1 x^{-p},dx$ converges iff $p<1$.
- Leibniz: $\frac{d}{dx}\int_{a(x)}^{b(x)}f(x,t),dt = f(x,b)b'(x)-f(x,a)a'(x)+\int_{a(x)}^{b(x)}\frac{\partial f}{\partial x},dt$.
- $\Gamma(n)=\int_0^\infty x^{n-1}e^{-x},dx$, $\Gamma(n+1)=n\Gamma(n)=n!$, $\Gamma(1/2)=\sqrt{\pi}$, $\Gamma(z)\Gamma(1-z)=\frac{\pi}{\sin(\pi z)}$, $B(m,n)=\frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}$.
- Ellipse perimeter ($k=\sqrt{1-b^2/a^2}$): $P=4aE(k)\approx\pi[3(a+b)-\sqrt{(3a+b)(a+3b)}]$.

| Rule | Condition | Formula | Error bound ($\lvert E\rvert\le$) |
| :---- | :---- | :---- | :---- |
| $M_n$ | $n\ge 1$ | $h\sum_{i=1}^n f!\left(\frac{x_{i-1}+x_i}{2}\right)$ | $\frac{K_2(b-a)^3}{24n^2}$ |
| $T_n$ | $n\ge 1$ | $\frac{h}{2}(y_0+2y_1+\cdots+2y_{n-1}+y_n)$ | $\frac{K_2(b-a)^3}{12n^2}$ |
| $S_{1/3}$ | $n$ even | $\frac{h}{3}(y_0+4y_1+2y_2+\cdots+4y_{n-1}+y_n)$ | $\frac{K_4(b-a)^5}{180n^4}$ |
| $S_{3/8}$ | $3\mid n$ | $\frac{3h}{8}(y_0+3y_1+3y_2+2y_3+\cdots+y_n)$ | $\frac{K_4(b-a)^5}{80n^4}$ |

$K_2=\max_{[a,b]}\lvert f''(x)\rvert$, $K_4=\max_{[a,b]}\lvert f^{(4)}(x)\rvert$.

![[c2-2-05.png|420]]
*Convergent 1/x^2 versus divergent 1/x tails on [1, ∞) (a), and T_6 versus M_6 for ln 4 (b).*

## 3. Worked answers

All examples are dimensionless.

**1. $\int_1^e x\ln x,dx$**

- $u=\ln x$, $dv=x,dx \implies du=\frac{1}{x},dx$, $v=\frac{x^2}{2}$.
- $\left[\frac{x^2}{2}\ln x\right]_1^e - \frac{1}{2}\int_1^e x,dx = \frac{e^2}{2}-\left(\frac{e^2}{4}-\frac{1}{4}\right) = \boxed{\frac{1}{4}e^2+\frac{1}{4}\approx 2.097}$.

**2. $\int x^2 e^{3x},dx$ (tabular IBP)**

- $D=(x^2,2x,2,0)$, $I=(e^{3x},\frac{1}{3}e^{3x},\frac{1}{9}e^{3x},\frac{1}{27}e^{3x})$, signs $(+,-,+)$.
- $\frac{1}{3}x^2e^{3x}-\frac{2}{9}xe^{3x}+\frac{2}{27}e^{3x}+C = \boxed{\frac{e^{3x}}{27}(9x^2-6x+2)+C}$.

**3. $\int e^x\sin x,dx$ (cyclic IBP)**

- $a=1, b=1$ in $\frac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)+C = \boxed{\frac{1}{2}e^x(\sin x-\cos x)+C}$.

**4. Wallis: (a) $\int_0^{\pi/6}\cos^8(3A),dA$; (b) $\int_0^{\pi/2}\sin^6 x\cos^5 x,dx$**

- (a) $u=3A$, $m=0,n=8$ ($\alpha=\pi/2$): $\frac{1}{3}\cdot\frac{7\cdot 5\cdot 3\cdot 1}{8\cdot 6\cdot 4\cdot 2}\cdot\frac{\pi}{2} = \boxed{\frac{35\pi}{768}}$.
- (b) $m=6,n=5$ ($\alpha=1$): $\frac{(5\cdot 3\cdot 1)(4\cdot 2)}{11\cdot 9\cdot 7\cdot 5\cdot 3\cdot 1} = \boxed{\frac{8}{693}}$.

**5. Trig sub: (a) $\int\frac{dx}{(4-x^2)^{3/2}}$; (b) $\int\frac{4}{8+2x^2},dx$**

- (a) $x=2\sin\theta$: $\frac{1}{4}\int\sec^2\theta,d\theta=\frac{1}{4}\tan\theta+C=\boxed{\frac{x}{4\sqrt{4-x^2}}+C}$.
- (b) Divide by 2: $\int\frac{2}{4+x^2},dx=2\cdot\frac{1}{2}\arctan\frac{x}{2}+C=\boxed{\arctan\left(\frac{x}{2}\right)+C}$.

**6. $\int\frac{dx}{1+\sin x+\cos x}$ (Weierstrass)**

- $t=\tan(x/2)$: $\int\frac{2,dt}{(1+t^2)+2t+(1-t^2)}=\int\frac{dt}{1+t}=\boxed{\ln\left\lvert 1+\tan\frac{x}{2}\right\rvert+C}$.

**7. $\int_2^4\frac{x}{(x+1)(x+2)},dx$ (Case 1 + cover-up)**

- $A=\left.\frac{x}{x+2}\right|_{-1}=-1$, $B=\left.\frac{x}{x+1}\right|_{-2}=2$.
- $\left[\ln\frac{(x+2)^2}{x+1}\right]_2^4 = \ln\frac{36}{5}-\ln\frac{16}{3} = \boxed{\ln\frac{27}{20}\approx 0.300}$.

**8. $\int\frac{x^3+2x+5}{(x-1)^2},dx$ (long division + Case 2)**

- Divide: $x+2+\frac{5x+3}{(x-1)^2}=x+2+\frac{A}{x-1}+\frac{B}{(x-1)^2} \implies B=8, A=5$.
- Integrate: $\boxed{\frac{x^2}{2}+2x+5\ln\lvert x-1\rvert-\frac{8}{x-1}+C}$.

**9. Improper/Gamma/Beta: (a) $\int_0^4\frac{dx}{\sqrt{4-x}}$; (b) $\int_0^\infty x^4 e^{-2x},dx$; (c) $\int_0^{\pi/2}\sqrt{\tan\theta},d\theta$**

- (a) $\lim_{t\to 4^-}[-2\sqrt{4-x}]_0^t = \boxed{4}$ (converges).
- (b) $u=2x$: $\frac{\Gamma(5)}{32}=\frac{24}{32}=\boxed{\frac{3}{4}}$.
- (c) $p=\frac{1}{2},q=-\frac{1}{2}$: $\frac{\Gamma(3/4)\Gamma(1/4)}{2\Gamma(1)}=\frac{\pi}{2\sin(\pi/4)}=\boxed{\frac{\pi}{\sqrt{2}}\approx 2.2214}$.

**10. Quadrature: $\int_0^3\frac{dx}{x+1}=\ln 4\approx 1.386294$ ($n=6, h=0.5$)**

- $y_0,\dots,y_6 = 1,\frac{2}{3},\frac{1}{2},\frac{2}{5},\frac{1}{3},\frac{2}{7},\frac{1}{4}$.
- $T_6=\frac{0.5}{2}[1+2(\frac{2}{3}+\frac{1}{2}+\frac{2}{5}+\frac{1}{3}+\frac{2}{7})+\frac{1}{4}]=\boxed{1.405357}$.
- $S_6,(1/3)=\frac{0.5}{3}[1+4(\frac{2}{3}+\frac{2}{5}+\frac{2}{7})+2(\frac{1}{2}+\frac{1}{3})+\frac{1}{4}]=\boxed{1.387698}$.
- $S_{3/8}=\frac{1.5}{8}[1+3(\frac{2}{3}+\frac{1}{2})+2(\frac{2}{5})+3(\frac{1}{3}+\frac{2}{7})+\frac{1}{4}]=\boxed{1.388839}$.
- Bounds ($K_2=2, K_4=24$): $\lvert E_T\rvert\le\frac{2(3)^3}{12(6)^2}=\boxed{0.125}$; $\lvert E_S\rvert\le\frac{24(3)^5}{180(6)^4}=\boxed{0.025}$.

## 4. Traps

- **Zero is even in Wallis:** $\int_0^{\pi/2}\cos^8 x,dx$ ($m=0,n=8$) takes $\alpha=\pi/2$.
- **Missing $1/k$ in Wallis limits:** For $[0,\pi/(2k)]$ with argument $kx$, multiply by $1/k$.
- **Wrong IBP choice or sign:** Follow LIATE; keep the minus sign on the second pass of cyclic IBP; divide by $a$ at each step of column $I$.
- **Missing $\lvert\cdot\rvert$ inside logs:** Keep absolute values in $\ln\lvert\sec u\rvert$ and partial-fraction logs on negative intervals.
- **Skipping long division:** Always divide first when $\deg P \ge \deg Q$.
- **Overusing cover-up:** For $(x-r)^m$, setting $x=r$ gives only the $(x-r)^{-m}$ coefficient.
- **Forgetting $1/a$ in $\arctan$:** Factor out the coefficient of $x^2$ before matching $\frac{1}{a}\arctan\frac{u}{a}$.
- **Interior poles:** Never integrate $\int_{-1}^1 x^{-2},dx$ blindly (gives $-2$); split at $x=0$ to detect divergence.
- **$p$-integral reversal:** $\int_1^\infty x^{-p},dx$ converges for $p>1$; $\int_0^1 x^{-p},dx$ converges for $p<1$; both diverge at $p=1$.
- **PV vs. convergence:** $\operatorname{PV}\int_{-\infty}^\infty x,dx=0$, yet the improper integral diverges.
- **Quadrature rules:** $n=6$ subintervals use $7$ points. Keep $S_{1/3}$ ($h/3$, $n$ even) separate from $S_{3/8}$ ($3h/8$, $3\mid n$). Weight sums: $2n$ ($T_n$), $3n$ ($S_{1/3}$), $\frac{8}{3}n$ ($S_{3/8}$).
- **Half-angle sign:** $\sqrt{1-\cos x}=\sqrt{2}\lvert\sin(x/2)\rvert$, positive on $[0,2\pi]$ and negative on $[-2\pi,0]$.
- **Calculator check:** Use radian mode in $\int_a^b$; test indefinite MCQ options at $x=1.2$ (never $0$ or $1$).
- **Printed source misprints:** Capote & Mandawe p. 201 prints $\arcsin$ inside the $\operatorname{arcsec}$ integral formula and p. 206 drops $D,E$ in Case 4. DAY 12 Lecture #4 prints $8+x^2$ instead of $8+2x^2$; Lecture #6 prints $\int_2^{\pi/2}(5\cos^6 x+\sin^2 x),dx$ instead of $\int_0^{\pi/2}5\cos^6 x\sin^2 x,dx$.
