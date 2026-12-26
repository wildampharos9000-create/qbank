---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Numerical methods & series solutions for ODEs"
drill: de-series-solutions-and-special
board-subject: MESL
tags:
  - differential-equations
  - series-solutions
  - special-functions
  - reviewer
---

# Series Solutions and Special Functions - Reviewer

> [!abstract] What this lesson asks for
> - Classify ordinary, regular singular, and irregular singular points and find the guaranteed convergence radius bound $R$.
> - Build power series recurrences near $x_0=0$ or $x_0\ne0$, checking parity with even/odd symmetry.
> - Solve the Frobenius indicial equation $F(r)=0$ and determine if $y_2(x)$ requires $\ln x$.
> - Evaluate $\Gamma(z)$ and recognize, scale, and differentiate Bessel ($J_\nu,Y_\nu$) and modified Bessel ($I_\nu,K_\nu$) solutions.
> - Generate Legendre ($P_n$), Chebyshev ($T_n$), Hermite ($H_n$), and Laguerre ($L_n$) polynomials and apply orthogonality.
> - Convert a second-order linear ODE to Sturm-Liouville form, find $p(x)$ and $w(x)$, and compute eigenvalues.

Full treatment, derivations, and every worked step: [[Series Solutions and Special Functions]].

## 1. Terms

- **Analytic at $x_0$:** Equal to its Taylor series on $|x-x_0|<R$ ($R>0$). Polynomials are analytic everywhere; reduced rational functions fail only at real or complex denominator zeros.
- **Ordinary point:** $x_0$ where both $p(x)$ and $q(x)$ in monic form $y''+p(x)y'+q(x)y=0$ are analytic.
- **Singular point:** $x_0$ where $p(x)$ or $q(x)$ is not analytic. Complex conjugate poles still restrict real convergence.
- **Regular singular point:** Singular point $x_0$ where $(x-x_0)p(x)$ and $(x-x_0)^2q(x)$ are both analytic at $x_0$. Otherwise, $x_0$ is **irregular singular**.
- **Indicial equation:** $F(r)=r(r-1)+p_0r+q_0=0$, whose roots $r_1,r_2$ ($\text{Re}(r_1)\ge\text{Re}(r_2)$) set the form of $y_1,y_2$.
- **Gamma function $\Gamma(z)$:** $\int_0^\infty t^{z-1}e^{-t},dt$ for $z>0$; extends $n!$ via $\Gamma(n+1)=n!$, with poles at $z=0,-1,-2,\dots$.
- **Bessel ($J_\nu,Y_\nu$) and modified Bessel ($I_\nu,K_\nu$):** $J_\nu$ is finite at $x=0$ ($\nu\ge0$) and oscillates with decay; $Y_\nu$ diverges as $x\to0^+$. $I_\nu$ grows exponentially; $K_\nu$ decays exponentially and diverges as $x\to0^+$.
- **Classical orthogonal polynomials:** Terminating series solutions: Legendre $P_n$ (spheres), Chebyshev $T_n$ (equal-ripple filters), Hermite $H_n$ (quantum oscillator), Laguerre $L_n$ (radial hydrogen atom).
- **Sturm-Liouville problem:** Self-adjoint ODE $[p(x)y']'+[q(x)+\lambda w(x)]y=0$ ($p,w>0$ on $(a,b)$). Regular on finite $[a,b]$ with separated homogeneous boundary conditions; singular on infinite intervals or where $p=0$ at an endpoint (boundedness replaces the BC).

![[sf-01-ordinary-singular-convergence.webp|420]]
*Complex-plane singularity geometry and point-classification workflow. Adapted from Kohler & Johnson Sec. 8.2, Fig. 8.1, p. 530.*

## 2. Formulas

### Ordinary points and convergence

Monic form: $y''+p(x)y'+q(x)y=0$ with $p=a_1/a_2$, $q=a_0/a_2$.

$$y=\sum_{n=0}^{\infty}a_n(x-x_0)^n, \qquad y'=\sum_{n=1}^{\infty}na_n(x-x_0)^{n-1}, \qquad y''=\sum_{n=2}^{\infty}n(n-1)a_n(x-x_0)^{n-2}$$

Guaranteed bound: $R\ge\min(R_p,R_q)$ (complex-plane distance from $x_0$ to the nearest pole). If $p$ is odd and $q$ is even at $x_0=0$, basis solutions split into one even series and one odd series.

![[sf-02-airy-series-convergence.webp|420]]
*Exact Airy solutions of $y''-xy=0$ compared with 3-, 6-, and 12-term truncated Maclaurin series.*

### Regular singular points and Frobenius method

At a regular singular point $x_0$: $p_0=\lim_{x\to x_0}(x-x_0)p(x)$, $q_0=\lim_{x\to x_0}(x-x_0)^2q(x)$, and:

$$F(r)=r(r-1)+p_0r+q_0=r^2+(p_0-1)r+q_0=0$$

| Case | Roots | $y_1(x)$ ($x>0$) | $y_2(x)$ ($x>0$) | $\ln x$? |
| :---- | :---- | :---- | :---- | :---- |
| 1 | $r_1-r_2\notin\mathbb{Z}$ | $x^{r_1}\sum_{n=0}^\infty a_nx^n$ | $x^{r_2}\sum_{n=0}^\infty b_nx^n$ | Never |
| 2 | $r_1=r_2$ | $x^{r_1}\sum_{n=0}^\infty a_nx^n$ | $y_1\ln x+x^{r_1}\sum_{n=1}^\infty c_nx^n$ | Always |
| 3 | $r_1-r_2=N\in\mathbb{Z}^+$ | $x^{r_1}\sum_{n=0}^\infty a_nx^n$ | $Cy_1\ln x+x^{r_2}\sum_{n=0}^\infty d_nx^n$ | Maybe ($C=0$ or $\ne0$) |

![[sf-03-frobenius-cases.webp|420]]
*Frobenius Case 1 ($r_1=1,r_2=1/2$) compared with Case 2 ($Y_0$) and Case 3 ($J_{-1/2}$) near $x=0^+$.*

### Gamma and Bessel functions

Recursion: $\Gamma(z+1)=z\Gamma(z)$, $\Gamma(1/2)=\sqrt{\pi}$, $\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)$.

$$x^2y''+xy'+(\alpha^2x^2-\nu^2)y=0 \implies y=c_1J_\nu(\alpha x)+c_2Y_\nu(\alpha x)$$

$$x^2y''+xy'-(\alpha^2x^2+\nu^2)y=0 \implies y=c_1I_\nu(\alpha x)+c_2K_\nu(\alpha x)$$

- Series: $J_\nu(x)=\sum_{k=0}^\infty\dfrac{(-1)^k}{k!,\Gamma(k+\nu+1)}\left(\dfrac{x}{2}\right)^{2k+\nu}$; integer order satisfies $J_{-n}(x)=(-1)^nJ_n(x)$.
- Half-integer: $J_{1/2}(x)=\sqrt{\dfrac{2}{\pi x}}\sin x$, $J_{-1/2}(x)=\sqrt{\dfrac{2}{\pi x}}\cos x$.
- Derivatives: $[x^\nu J_\nu]'=x^\nu J_{\nu-1}$, $[x^{-\nu}J_\nu]'=-x^{-\nu}J_{\nu+1}$; $J_0'=-J_1$, $Y_0'=-Y_1$, $I_0'=+I_1$, $K_0'=-K_1$.
- Recurrence: $J_{\nu-1}+J_{\nu+1}=\dfrac{2\nu}{x}J_\nu$, $J_{\nu-1}-J_{\nu+1}=2J_\nu'$.

![[sf-04-bessel-functions.webp|420]]
*Bessel functions $J_0,J_1,J_2,Y_0,Y_1$ inside $\pm\sqrt{2/(\pi x)}$ (left) and modified Bessel $I_0,I_1,K_0,K_1$ (right).*

### Orthogonal polynomials and Sturm-Liouville form

$$P_n(x)=\frac{1}{2^nn!}\frac{d^n}{dx^n}(x^2-1)^n, \qquad (n+1)P_{n+1}=(2n+1)xP_n-nP_{n-1}$$ Orthogonality: $\int_{-1}^{1}P_m(x)P_n(x),dx=\dfrac{2}{2n+1}\delta_{mn}$, with $P_n(1)=1$.

| Family | ODE | Weight $w(x)$, domain | $n=0,1,2$ |
| :---- | :---- | :---- | :---- |
| Legendre $P_n$ | $(1-x^2)y''-2xy'+n(n+1)y=0$ | $1$, $[-1,1]$ | $1,,x,,\frac{1}{2}(3x^2-1)$ |
| Chebyshev $T_n$ | $(1-x^2)y''-xy'+n^2y=0$ | $(1-x^2)^{-1/2}$, $[-1,1]$ | $1,,x,,2x^2-1$ |
| Hermite $H_n$ | $y''-2xy'+2ny=0$ | $e^{-x^2}$, $(-\infty,\infty)$ | $1,,2x,,4x^2-2$ |
| Laguerre $L_n$ | $xy''+(1-x)y'+ny=0$ | $e^{-x}$, $[0,\infty)$ | $1,,1-x,,\frac{1}{2}(x^2-4x+2)$ |

![[sf-05-legendre-chebyshev.webp|420]]
*Legendre polynomials $P_0$ to $P_4$ (left) and equal-ripple Chebyshev polynomials $T_0$ to $T_4$ (right) on $[-1,1]$.*

Self-adjoint conversion of $a_2y''+a_1y'+[a_0+\lambda b]y=0$: $$\mu(x)=\frac{1}{a_2(x)}\exp!\left(\int\frac{a_1(x)}{a_2(x)},dx\right), \qquad p(x)=\mu a_2, \qquad w(x)=\mu b$$ Expansion: $c_n=\dfrac{\int_a^b f y_n w,dx}{\int_a^b y_n^2 w,dx}$. For radial Bessel modes on $[0,R]$, $w(r)=r$ and $|J_\nu(\alpha_{\nu,n}r/R)|^2=\dfrac{R^2}{2}[J_{\nu+1}(\alpha_{\nu,n})]^2$.

![[sf-06-sturm-liouville-modes.webp|420]]
*Regular Sturm-Liouville modes $\sin((2n-1)\pi x/2)$ (left) and singular radial Bessel modes $J_0(\alpha_{0,n}r/R)$ (right).*

## 3. Worked answers

**1. Radius of convergence.** $y''+\frac{x+1}{x^3+x}y'+\frac{1}{x^2-4x+5}y=0$ about $x_0=2$.

- Poles of $p$: $0,\pm i$ $\implies R_p=\min(2,\sqrt{5})=2$.
- Poles of $q$: $2\pm i$ $\implies R_q=|2-(2\pm i)|=1$.
- Result: $R=\min(2,1)=\boxed{1}$ (guaranteed for $|x-2|<1$).

**2. Airy IVP.** $y''-xy=0$, $y(0)=1$, $y'(0)=2$; find $y(0.5)$.

- Recurrence: $a_2=0$, $a_{k+2}=\frac{a_{k-1}}{(k+2)(k+1)}$ ($k\ge1$).
- $y_1(0.5)\approx 1+\frac{0.5^3}{6}+\frac{0.5^6}{180}+\frac{0.5^9}{12960}=1.02092029$.
- $y_2(0.5)\approx 0.5+\frac{0.5^4}{12}+\frac{0.5^7}{504}+\frac{0.5^{10}}{45360}=0.50522386$.
- $y(0.5)=1.02092029+2(0.50522386)=\boxed{2.03136800}$.

**3. Frobenius Case 1.** $2x^2y''-xy'+(1+x^2)y=0$ ($x>0$).

- $p_0=-1/2$, $q_0=1/2\implies 2r^2-3r+1=0\implies r_1=1,,r_2=1/2$ ($r_1-r_2=1/2\notin\mathbb{Z}$, no $\ln x$).
- $a_1=0$, $a_n=-a_{n-2}/F(r+n)$.
- $y_1(x)=x-\frac{1}{10}x^3+\frac{1}{360}x^5-\frac{1}{28080}x^7+\cdots$.
- $y_2(x)=x^{1/2}-\frac{1}{6}x^{5/2}+\frac{1}{168}x^{9/2}-\frac{1}{11088}x^{13/2}+\cdots$.
- Result: $\boxed{y(x)=c_1y_1(x)+c_2y_2(x)}$.

**4. Gamma and Bessel.** Find $\Gamma(5/2)$, $\Gamma(-1/2)$, 4-term $J_0(1)$, and $J_{1/2}(\pi/2)$.

- $\Gamma(5/2)=\frac{3}{2}\cdot\frac{1}{2}\sqrt{\pi}=\boxed{\frac{3\sqrt{\pi}}{4}}$; $\Gamma(-1/2)=\frac{\sqrt{\pi}}{-1/2}=\boxed{-2\sqrt{\pi}}$.
- $J_0(1)\approx 1-\frac{1}{4}+\frac{1}{64}-\frac{1}{2304}=\boxed{0.76519097}$ (error $<6.78\times10^{-6}$).
- $J_{1/2}(\pi/2)=\sqrt{\frac{2}{\pi(\pi/2)}}\sin(\pi/2)=\boxed{\frac{2}{\pi}\approx0.63661977}$.

**5. Annular fin (modified Bessel).** $r^2\theta''+r\theta'-m^2r^2\theta=0$, $r_1=0.02\text{ m}$, $r_2=0.06\text{ m}$, $m=25\text{ m}^{-1}$, $\theta(r_1)=80\text{ K}$, $\theta'(r_2)=0$.

- $z_1=0.5$, $z_2=1.5$; $\theta'(r_2)=0\implies C_1=C_2\frac{0.277388}{0.981666}=0.282569C_2$.
- $C_2[0.282569(1.063483)+0.924419]=80\text{ K}\implies C_2=65.310072\text{ K}$, $C_1=18.454577\text{ K}$.
- $\theta(r_2)=(18.454577\text{ K})(1.646723)+(65.310072\text{ K})(0.213806)=\boxed{44.35\text{ K}}$.

**6. Legendre expansion & Sturm-Liouville.**

- $x^3$ on $[-1,1]$: $c_1=\frac{3}{2}\int_{-1}^{1}x^4,dx=\frac{3}{5}$, $c_3=\frac{7}{4}\int_{-1}^{1}(5x^6-3x^4),dx=\frac{2}{5}\implies\boxed{x^3=\frac{3}{5}P_1+\frac{2}{5}P_3}$.
- $y''+\lambda y=0$, $y(0)=0$, $y'(1)=0$: $\cos\mu=0\implies\boxed{\lambda_n=\left[\frac{(2n-1)\pi}{2}\right]^2,,y_n=\sin!\left[\frac{(2n-1)\pi x}{2}\right]}$ ($\lambda_1=2.4674$).

## 4. Traps

1. **Skipping monic normalization.** Divide by $a_2(x)$ before testing points.
2. **Ignoring complex poles.** $(x^2+4)y''+y=0$ at $x_0=0$ still has $R=2$ from poles $\pm2i$.
3. **Limit test on non-rational terms.** $x^2\cdot x^{5/3}\to0$ at $0$, yet $x^{11/3}$ is non-analytic, so $x=0$ is irregular singular.
4. **Assuming Theorem 8.1 is exact.** It is a lower bound; $P_n$ and $T_n$ converge on all of $\mathbb{R}$.
5. **Forgetting to shift coefficients at $x_0\ne0$.** Rewrite $x$ as $(x-x_0)+x_0$ first.
6. **Dropping $-r$ in $F(r)$.** Use $r^2+(p_0-1)r+q_0=0$, not $r^2+p_0r+q_0=0$.
7. **Assuming Case 3 always has $\ln x$.** When $C=0$ (Bessel $\nu=1/2$), no logarithm appears.
8. **Pairing $J_n$ with $J_{-n}$ for integer $n$.** They are dependent; pair $J_n$ with $Y_n$.
9. **Derivative sign flips.** $J_0'=-J_1$ and $K_0'=-K_1$ are negative; $I_0'=+I_1$ is positive.
10. **Dropping $1/a_2$ in $w(x)$.** Use $w=\frac{p}{a_2}b$, not $pb$.
11. **Forgetting $w(r)=r$ in Bessel orthogonality.** Integrate against $r,dr$, not $dr$.
12. **Keeping $Y_\nu$ or $K_\nu$ at $r=0$.** Solid-centerline domains require setting their coefficient to zero.
