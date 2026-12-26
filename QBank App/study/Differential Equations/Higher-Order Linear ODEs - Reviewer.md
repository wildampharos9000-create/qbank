---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-higher-order-linear-odes
board-subject: MESL
tags:
  - differential-equations
  - higher-order-linear-odes
  - reviewer
---

# Higher-Order Linear ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Normalize an $n$-th order linear ODE to monic form, find its existence-uniqueness interval, test linear independence with the Wronskian and Abel's identity, and apply reduction of order.
> - Solve constant-coefficient homogeneous ODEs from the characteristic equation $P(r)=0$, including distinct real, repeated real, complex conjugate (with amplitude-phase form), and pooled higher-order multiplicities.
> - Form $y=y_c+y_p$ for nonhomogeneous constant-coefficient ODEs using undetermined coefficients (with the $x^s$ duplication rule and annihilators) or inverse operator $1/f(D)$ shortcuts.
> - Solve nonhomogeneous IVPs by imposing initial conditions on the complete solution $y=y_c+y_p$.
> - Apply second- and $n$-th order variation of parameters for general forcing functions such as $\sec x$ or $\ln x$.
> - Solve Cauchy-Euler (equidimensional) equations via $y=x^r$ or $x=e^t$, and reduce nonlinear second-order ODEs missing $y$ or missing $x$ to first-order equations.

Full treatment, derivations, and worked steps: [[Higher-Order Linear ODEs]].

## 1. Terms

- **Monic standard form:** Linear ODE divided by its leading coefficient $a_n(x)\neq 0$: $y^{(n)}+p_{n-1}(x)y^{(n-1)}+\dots+p_0(x)y=g(x)$. Homogeneous when $g(x)\equiv 0$; nonhomogeneous otherwise.
- **Existence-uniqueness interval:** Largest open interval containing $x_0$ on which every normalized coefficient $p_k(x)$ and $g(x)$ is continuous.
- **Principle of superposition:** Any linear combination $C_1y_1+\dots+C_ky_k$ of solutions to $L[y]=0$ also solves $L[y]=0$. For nonhomogeneous forcing $g_1+g_2$, $y_p=y_{p1}+y_{p2}$.
- **Fundamental set and Wronskian:** A set of $n$ solutions ${y_1,\dots,y_n}$ of $L[y]=0$ whose Wronskian determinant $W(x)$ is nonzero on $I$. By Abel's identity, $W(x)$ is either identically zero or never zero on $I$.
- **Reduction of order:** Replaces a constant multiplier with a function $y_2(x)=v(x)y_1(x)$ to find a second independent solution from one known solution $y_1(x)$.
- **Characteristic (auxiliary) equation:** Polynomial $P(r)=0$ obtained by substituting $y=e^{rx}$ into a constant-coefficient homogeneous ODE. Its $n$ roots (counted with multiplicity) set $y_c(x)$.
- **Duplication (modification) rule:** If a forcing root matches a root of $P(r)=0$ with multiplicity $s$, multiply that entire undetermined-coefficients trial block by $x^s$.
- **Annihilator operator:** Constant-coefficient operator $A(D)$ with $A(D)[g(x)]=0$; applying $A(D)$ turns $P(D)y=g$ into the homogeneous equation $A(D)P(D)y=0$.
- **Cauchy-Euler (equidimensional) equation:** Variable-coefficient linear ODE where each derivative $y^{(k)}$ is multiplied by $x^k$. Substituting $x=e^t$ converts it to constant coefficients.
- **Reducible nonlinear ODE:** Second-order ODE missing $y$ (set $p=y'$, $y''=dp/dx$) or missing $x$ (set $p=y'$, $y''=p,dp/dy$) so it drops to first order.

![[ho-01-method-roadmap.webp|420]]
*Higher-order ODE classification and method selection roadmap. Source: Higher-Order Linear ODEs, Sec. 1.*

## 2. Formulas

### Linear theory, Wronskian, and reduction of order

$$W(y_1,y_2)=y_1y_2'-y_2y_1', \qquad W(x)=W(x_0)\exp!\left(-\int_{x_0}^{x}p_{n-1}(s),ds\right)$$

$$y_2(x)=y_1(x)\int\frac{e^{-\int p(x),dx}}{[y_1(x)]^2},dx$$

Domain note: $p_{n-1}(x)$ and $p(x)$ must come from the monic form ($a_n=1$).

### Constant-coefficient homogeneous ODEs ($P(r)=0$)

| Root type (multiplicity $k$) | Term in $y_c(x)$ |
| :---- | :---- |
| Distinct real $r_1, r_2$ | $C_1e^{r_1x}+C_2e^{r_2x}$ |
| Repeated real $r$ (mult. $k$) | $(C_1+C_2x+\dots+C_kx^{k-1})e^{rx}$ |
| Complex pair $\alpha\pm\beta i$ (mult. $1$) | $e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)=Re^{\alpha x}\cos(\beta x-\delta)$ |
| Complex pair $\alpha\pm\beta i$ (mult. $k$) | $e^{\alpha x}\big[(C_1+\dots+C_kx^{k-1})\cos\beta x+(D_1+\dots+D_kx^{k-1})\sin\beta x\big]$ |

Amplitude-phase conversion: $R=\sqrt{A^2+B^2}$, $\cos\delta=A/R$, $\sin\delta=B/R$ (check quadrant).

![[ho-02-characteristic-root-regimes.webp|420]]
*Time-domain response shapes for all four constant-coefficient root regimes. Source: Higher-Order Linear ODEs, Sec. 2.*

### Undetermined coefficients and inverse operators ($1/f(D)$)

| Forcing term $g_i(x)$ | Trial $y_{pi}(x)$ (before $x^s$) | Annihilator $A(D)$ |
| :---- | :---- | :---- |
| Polynomial $P_m(x)$ | $A_mx^m+\dots+A_0$ | $D^{m+1}$ |
| $ke^{\alpha x}$ | $Ae^{\alpha x}$ | $(D-\alpha)$ |
| $a\cos\beta x$ or $b\sin\beta x$ | $A\cos\beta x+B\sin\beta x$ | $D^2+\beta^2$ |
| $P_m(x)e^{\alpha x}\cos\beta x$ or $\sin\beta x$ | $e^{\alpha x}[(A_mx^m+\dots)\cos\beta x+(B_mx^m+\dots)\sin\beta x]$ | $[(D-\alpha)^2+\beta^2]^{m+1}$ |

![[ho-03-superposition-and-duplication.webp|420]]
*Non-resonant forcing ($s=0$) compared with multiplicity-2 duplication ($s=2$). Source: Higher-Order Linear ODEs, Sec. 3.*

- Exponential shift: $f(D)[e^{ax}V(x)]=e^{ax}f(D+a)[V(x)]$, and $\dfrac{1}{f(D)}[e^{ax}V(x)]=e^{ax}\dfrac{1}{f(D+a)}V(x)$.
- Exponential shortcut: $\dfrac{1}{f(D)}e^{ax}=\dfrac{1}{f(a)}e^{ax}$ ($f(a)\neq 0$). If $f(D)=(D-a)^sh(D)$ with $h(a)\neq 0$: $\dfrac{x^s}{s!,h(a)}e^{ax}$.
- Sinusoid shortcut: $\dfrac{1}{f(D^2)}\sin(ax)=\dfrac{1}{f(-a^2)}\sin(ax)$ ($f(-a^2)\neq 0$); else $x\dfrac{1}{f'(D)}\sin(ax)$.
- Polynomial shortcut: expand $1/f(D)$ in ascending powers of $D$ up to $D^m$ and drop $D^{m+1}$ and higher.

![[ho-04-inverse-operator-cheatsheet.webp|420]]
*The four inverse-operator $1/f(D)$ shortcut pathways and zero-denominator fallbacks. Source: Higher-Order Linear ODEs, Sec. 4.*

### Variation of parameters (monic form $y^{(n)}+\dots=g(x)$)

$$u_1'=-\frac{y_2g}{W},\quad u_2'=\frac{y_1g}{W},\quad y_p=u_1y_1+u_2y_2$$

For $n\ge 2$: $u_k'=W_k/W$, $y_p=\sum_{k=1}^{n}u_ky_k$, where column $k$ of $W_k$ is $[0,\dots,0,g(x)]^T$. Drop integration constants on $u_k$.

![[ho-05-variation-of-parameters-workflow.webp|420]]
*Four-step Variation of Parameters workflow with monic normalization. Source: Higher-Order Linear ODEs, Sec. 5.*

### Cauchy-Euler and reducible nonlinear ODEs

- 2nd-order Cauchy-Euler ($ax^2y''+bxy'+cy=0$, $x>0$): $ar(r-1)+br+c=ar^2+(b-a)r+c=0$. Roots map to $C_1x^{r_1}+C_2x^{r_2}$ (distinct), $(C_1+C_2\ln x)x^r$ (repeated), or $x^\alpha[C_1\cos(\beta\ln x)+C_2\sin(\beta\ln x)]$ (complex). For $x<0$, use $|x|$ and $\ln|x|$.
- 3rd-order indicial: $a_3r(r-1)(r-2)+a_2r(r-1)+a_1r+a_0=0$.
- Transform $x=e^t$ ($Y(t)=y(e^t)$): $xy'=Y'$, $x^2y''=Y''-Y'$, $x^3y'''=Y'''-3Y''+2Y'$.
- Missing $y$: $p=y'$, $y''=dp/dx$. Missing $x$: $p=y'$, $y''=p,dp/dy$.

![[ho-06-cauchy-euler-behavior.webp|420]]
*Cauchy-Euler solution behaviors on $t>0$ for distinct, repeated, and complex indicial roots. Source: Higher-Order Linear ODEs, Sec. 6.*

## 3. Worked answers

### 1. Reduction of order and Wronskian (Pattern 1 theory)

Given $t^2y''-ty'+y=0$ ($t>0$) and $y_1(t)=t$, find $y_2(t)$ and $W(t)$.

- Monic form: $y''-(1/t)y'+(1/t^2)y=0$, so $p(t)=-1/t$.
- $e^{-\int (-1/t),dt}=e^{\ln t}=t$.
- $y_2(t)=t\int(t/t^2),dt=t\int(1/t),dt=t\ln t$.
- $W(t)=t(\ln t+1)-t\ln t=t>0$.
- $\boxed{y_2(t)=t\ln t,\quad y(t)=C_1t+C_2t\ln t,\quad W(t)=t}$

### 2. Homogeneous constant-coefficient ODEs (Pattern 1)

**(a)** $y''+4y'+3y=0$, $y(0)=7$, $y'(0)=-17$.

- $r^2+4r+3=(r+1)(r+3)=0 \implies y(t)=C_1e^{-t}+C_2e^{-3t}$.
- $C_1+C_2=7$ and $-C_1-3C_2=-17 \implies C_2=5,; C_1=2$.
- $\boxed{y(t)=2e^{-t}+5e^{-3t}}$

**(b)** $y''+2y'+5y=0$, $y(0)=2$, $y'(0)=2$ (amplitude-phase form).

- $r^2+2r+5=0 \implies r=-1\pm 2i$, $y(t)=e^{-t}(A\cos 2t+B\sin 2t)$.
- $y(0)=A=2$; $y'(0)=-A+2B=2 \implies B=2$.
- $R=\sqrt{2^2+2^2}=2\sqrt{2}$; $\cos\delta>0,\sin\delta>0 \implies \delta=\pi/4\ \text{rad}$.
- $\boxed{y(t)=2\sqrt{2},e^{-t}\cos!\left(2t-\frac{\pi}{4}\right)}$

**(c)** $D^2(D^2+2D+1)^3(D^2+3D+2)y=0$.

- $r^2[(r+1)^2]^3(r+1)(r+2)=r^2(r+1)^7(r+2)=0$ (10 constants total).
- $\boxed{y=C_1+C_2x+(C_3+C_4x+\dots+C_9x^6)e^{-x}+C_{10}e^{-2x}}$

### 3. Nonhomogeneous duplication and IVP (Patterns 2 and 3)

**(a)** $y''+2y'+y=2e^{-t}$.

- $(r+1)^2=0 \implies y_c=(C_1+C_2t)e^{-t}$; $\alpha=-1$ has multiplicity $s=2$.
- Try $y_p=At^2e^{-t}$: $A[(2-4t+t^2)+2(2t-t^2)+t^2]e^{-t}=2Ae^{-t}=2e^{-t}\implies A=1$.
- $\boxed{y(t)=(C_1+C_2t)e^{-t}+t^2e^{-t}}$

**(b)** $\frac{1}{2}x''+4x'+8x=5$, $x(0)=1$, $x'(0)=0$.

- Multiply by 2: $x''+8x'+16x=10 \implies (r+4)^2=0 \implies x_c=(C_1+C_2t)e^{-4t}$.
- $x_p=10/16=5/8$; full solution $x(t)=(C_1+C_2t)e^{-4t}+5/8$.
- $x(0)=C_1+5/8=1 \implies C_1=3/8$; $x'(0)=-4C_1+C_2=0 \implies C_2=3/2$.
- $\boxed{x(t)=\frac{3}{8}e^{-4t}+\frac{3}{2}te^{-4t}+\frac{5}{8}}$

### 4. Inverse operator $1/f(D)$ shortcuts (Pattern 2)

**(a)** $(D^4-81)y=27x^3$.

- $r^4-81=0 \implies r=\pm 3,\pm 3i$.
- $y_p=\dfrac{-1}{81(1-D^4/81)}(27x^3)=-\dfrac{1}{81}(1+\dots)(27x^3)=-\dfrac{1}{3}x^3$ (since $D^4(x^3)=0$).
- $\boxed{y=C_1e^{3x}+C_2e^{-3x}+C_3\cos 3x+C_4\sin 3x-\frac{1}{3}x^3}$

**(b)** $(D^2-3D+2)y=4e^{2x}$.

- $(D-1)(D-2)y=4e^{2x}$; $a=2$ has $s=1$, $h(2)=2-1=1$.
- $y_p=4\cdot\dfrac{x^1}{1!,(1)}e^{2x}=4xe^{2x}$.
- $\boxed{y=C_1e^x+C_2e^{2x}+4xe^{2x}}$

**(c)** $(D^2+9)y=\cos 3x$ (find $y_p$).

- $f(-9)=0$; use fallback $y_p=x\dfrac{1}{f'(D)}\cos 3x=x\dfrac{1}{2D}\cos 3x=\dfrac{x}{2}\int\cos 3x,dx$.
- $\boxed{y_p=\frac{x}{6}\sin 3x}$

### 5. Variation of parameters (Pattern 4)

**(a)** $y''+y=\sec x$ ($-\pi/2<x<\pi/2$).

- $y_1=\cos x$, $y_2=\sin x$, $W=\cos^2x+\sin^2x=1$, $g=\sec x$.
- $u_1'=-\sin x\sec x=-\tan x \implies u_1=\ln|\cos x|$; $u_2'=\cos x\sec x=1 \implies u_2=x$.
- $\boxed{y=C_1\cos x+C_2\sin x+\cos x\ln|\cos x|+x\sin x}$

**(b)** $t^3y'''-3t^2y''+6ty'-6y=t$ ($t>0$), given ${t,t^2,t^3}$.

- Monic form: $g(t)=t/t^3=1/t^2$; $W(t)=2t^3$.
- $W_1=t^2 \implies u_1'=1/(2t)$, $W_2=-2t \implies u_2'=-1/t^2$, $W_3=1 \implies u_3'=1/(2t^3)$.
- $u_1=\frac{1}{2}\ln t$, $u_2=1/t$, $u_3=-1/(4t^2)$.
- $y_p=\frac{1}{2}t\ln t+\frac{3}{4}t$; absorb $\frac{3}{4}t$ into $C_1t$.
- $\boxed{y(t)=C_1t+C_2t^2+C_3t^3+\frac{1}{2}t\ln t}$

### 6. Cauchy-Euler and reducible nonlinear ODEs (Patterns 5 and 6)

**(a)** $4t^2y''+8ty'+y=t+\ln t$ ($t>0$).

- Set $t=e^z$ ($z=\ln t$): $4(Y''-Y')+8Y'+Y=e^z+z \implies 4Y''+4Y'+Y=e^z+z$.
- $(2r+1)^2=0 \implies Y_c=(C_1+C_2z)e^{-z/2}$.
- Try $Y_p=Ae^z+Bz+C$: $9A=1\implies A=1/9$; $B=1$; $4B+C=0\implies C=-4$.
- $\boxed{y(t)=(C_1+C_2\ln t)t^{-1/2}+\frac{1}{9}t+\ln t-4}$

**(b)** $xy''+y'=4x$ ($x>0$, missing $y$).

- Set $p=y'$: $xp'+p=(xp)'=4x \implies xp=2x^2+C_1 \implies y'=2x+C_1/x$.
- $\boxed{y(x)=x^2+C_1\ln x+C_2}$

**(c)** $yy''+(y')^2=0$ (missing $x$).

- Set $p=y'$, $y''=p,dp/dy$: $p(y,dp/dy+p)=0$.
- $dp/p=-dy/y \implies yp=C_1 \implies y,dy=C_1,dx$ (includes $p=0$ as $C_1=0$).
- $\boxed{y^2=2C_1x+2C_2}$

## 4. Traps

1. **Skipping monic normalization.** Both Abel's identity and Variation of Parameters require $a_n(x)=1$. Divide by $a_n(x)$ before reading $p_{n-1}(x)$ or $g(x)$.
2. **Applying initial conditions to $y_c$ alone.** In any nonhomogeneous IVP, always solve for $C_1,\dots,C_n$ from the full solution $y=y_c+y_p$.
3. **Unmerged multiplicities in factored $D$-equations.** Factor every quadratic and pool repeated roots across factors: $r=-1$ in $D^2(D^2+2D+1)^3(D^2+3D+2)y=0$ has multiplicity $7$, not $6$ and $1$.
4. **Multiplying constants for repeated complex roots.** Write $e^{\alpha x}[(C_1+C_2x)\cos\beta x+(C_3+C_4x)\sin\beta x]$, never $(C_1+C_2x)e^{\alpha x}(C_3\cos\beta x+C_4\sin\beta x)$.[^1]
5. **Omitting $\cos\beta x$ or $\sin\beta x$ in undetermined coefficients.** Include both unless the ODE has only even-order derivatives.
6. **Forgetting the $x^s$ duplication factor.** Multiply the entire matching trial block by $x^s$ whenever the forcing root matches a characteristic root of multiplicity $s$.
7. **Using undetermined coefficients on $\sec x$, $\tan x$, $\ln x$, or $1/x$.** These have no finite constant-coefficient annihilator; use Variation of Parameters.
8. **Replacing $D$ with $-a^2$ in sinusoidal $1/f(D)$.** Replace only $D^2$ with $-a^2$; keep any single $D$ as differentiation or multiply by the conjugate $(cD-d)$.
9. **Using $ar^2+br+c=0$ for Cauchy-Euler.** The correct indicial equation is $ar^2+(b-a)r+c=0$.
10. **Dropping absolute value on $x<0$ in Cauchy-Euler.** Use $|x|^r$ and $\ln|x|$ on $(-\infty,0)$.
11. **Quadrant slip in amplitude-phase form.** $\arctan(B/A)$ misses $\pi$ when $A<0$; always check both $\cos\delta=A/R$ and $\sin\delta=B/R$.
12. **Swapping signs in Variation of Parameters.** $u_1'=-y_2g/W$ carries the minus sign; $u_2'=+y_1g/W$ is positive.
13. **Dropping $p=0$ in missing-$x$ nonlinear ODEs.** Check constant solutions $y=C$ after dividing by $p$.

[^1]: Day 15 DE 2 Lecture Problems item 7 prints $(C_1+C_2)e^{2x}(C_3\cos x+C_4\sin x)$ for $(D^2+4D+5)^2y=0$; both the exponent sign ($+2x$ vs. $-2x$) and multiplicative constant grouping are misprints.
