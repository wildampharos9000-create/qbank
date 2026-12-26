---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Integral calculus"
drill: calc2-foundations-of-integration
board-subject: MESL
tags:
  - calculus-2
  - reviewer
  - mesl
  - integral-calculus
---

# Foundations of Integration - Reviewer

> [!abstract] What this lesson asks for
> - Find antiderivatives using algebraic rewriting, the power rule, and the logarithm rule; solve initial-value problems for $C$.
> - Apply standard exponential, trigonometric, half-angle, inverse trigonometric, hyperbolic, and inverse hyperbolic integrals with domain restrictions.
> - Compute Left, Right, and Midpoint Riemann sums, separate signed from total area, and handle reversed limits.
> - Use FTC Part 1 for variable-limit derivatives and FTC Part 2 for definite integrals, Net Change, average value, MVT point $c$, and RMS value.
> - Evaluate integrals by $u$-substitution (changing limits) and even/odd symmetry on $[-a, a]$.

Full treatment, derivations, and every worked step: [[Foundations of Integration]].

## 1. Terms

- **Antiderivative:** A function $F$ with $F'(x)=f(x)$ on an interval $I$. All antiderivatives on $I$ share the form $F(x)+C$.
- **Indefinite integral:** The family $\int f(x),dx=F(x)+C$, where $C$ is the constant of integration; changing $C$ shifts the curve vertically without altering its slope.
- **Initial-value problem:** Fixing $C$ uniquely from a known condition $y(x_0)=y_0$.
- **Riemann sum:** Finite approximation $\sum_{i=1}^{n} f(x_i^*),\Delta x_i$ on a partition of $[a,b]$. $L_n$, $R_n$, and $M_n$ sample at left endpoints, right endpoints, and midpoints.
- **Darboux sums:** Lower sum $L(P,f)$ (subinterval infima) and upper sum $U(P,f)$ (suprema), satisfying $L(P,f)\le S(P,f)\le U(P,f)$.
- **Definite integral:** $\int_a^b f(x),dx=\lim_{|P|\to 0}\sum_{i=1}^n f(x_i^*),\Delta x_i$. Every continuous function, or bounded function with finitely many jump discontinuities on $[a,b]$, is integrable.
- **Signed vs. total area:** $\int_a^b f(x),dx$ treats regions below the $x$-axis as negative; total geometric area is $\int_a^b |f(x)|,dx$.
- **Average and RMS values:** $f_{\text{avg}}$ gives the constant height with the same area on $[a,b]$; $f_{\text{rms}}$ is the square root of the mean of $[f(x)]^2$. Both share the units of $f(x)$.
- **Even and odd functions:** Even satisfies $f(-x)=f(x)$; odd satisfies $f(-x)=-f(x)$.

![[c2-1-01.png|420]]
*Antiderivatives $y(x)=\frac{1}{2}e^{2x}-x^2+C$ and slope field of $y'=e^{2x}-2x$; $y(1)=1$ selects $C^*=2-\frac{1}{2}e^2$. DAY 12 Lecture #2.*

## 2. Formulas

### Basic and exponential rules

$$\int u^n,du=\frac{u^{n+1}}{n+1}+C;;(n\neq -1), \qquad \int\frac{du}{u}=\ln|u|+C;;(u\neq 0)$$

$$\int e^u,du=e^u+C, \qquad \int a^u,du=\frac{a^u}{\ln a}+C;;(a>0,;a\neq 1)$$

Linearity: $\int [c,f(x)\pm d,g(x)],dx=c\int f(x),dx\pm d\int g(x),dx$. For $u=kx+b$ ($k\neq 0$), divide by $k$.

### Trigonometric and half-angle integrals

- $\int\sin u,du=-\cos u+C$; $\int\cos u,du=\sin u+C$
- $\int\tan u,du=-\ln|\cos u|+C=\ln|\sec u|+C$; $\int\cot u,du=\ln|\sin u|+C$
- $\int\sec u,du=\ln|\sec u+\tan u|+C$; $\int\csc u,du=\ln|\csc u-\cot u|+C$
- $\int\sec^2 u,du=\tan u+C$; $\int\csc^2 u,du=-\cot u+C$
- $\int\sec u\tan u,du=\sec u+C$; $\int\csc u\cot u,du=-\csc u+C$
- $\int\tan^2 u,du=\tan u-u+C$; $\int\cot^2 u,du=-\cot u-u+C$
- $\int\sin^2 u,du=\frac{u}{2}-\frac{\sin 2u}{4}+C$; $\int\cos^2 u,du=\frac{u}{2}+\frac{\sin 2u}{4}+C$

Half-angle identities: $\sin^2(kx)=\frac{1-\cos(2kx)}{2}$ and $\cos^2(kx)=\frac{1+\cos(2kx)}{2}$.

![[c2-1-02.png|420]]
*Integrand $f(x)=\frac{4}{8+2x^2}$ with antiderivative $\arctan(x/2)$ (left), and $\sqrt{1-\cos x}=\sqrt{2},|\sin(x/2)|$ (right). DAY 12 Take-Home #20 and Lecture #5.*

### Inverse trigonometric and hyperbolic integrals ($a>0$)

$$\int\frac{du}{\sqrt{a^2-u^2}}=\arcsin\frac{u}{a}+C;;(|u|<a), \qquad \int\frac{du}{a^2+u^2}=\frac{1}{a}\arctan\frac{u}{a}+C$$

$$\int\frac{du}{u\sqrt{u^2-a^2}}=\frac{1}{a}\operatorname{arcsec}\frac{|u|}{a}+C;;(|u|>a)$$

- $\int\sinh u,du=\cosh u+C$; $\int\cosh u,du=\sinh u+C$
- $\int\tanh u,du=\ln(\cosh u)+C$; $\int\coth u,du=\ln|\sinh u|+C$
- $\int\operatorname{sech} u,du=2\arctan(e^u)+C$; $\int\operatorname{csch} u,du=\ln|\tanh(u/2)|+C=-2\operatorname{arccoth}(e^u)+C$[^1]
- $\int\operatorname{sech}^2 u,du=\tanh u+C$; $\int\operatorname{csch}^2 u,du=-\coth u+C$
- $\int\frac{du}{\sqrt{u^2+a^2}}=\ln!\left(u+\sqrt{u^2+a^2}\right)+C$
- $\int\frac{du}{a^2-u^2}=\frac{1}{2a}\ln\left|\frac{a+u}{a-u}\right|+C$; $\int\frac{du}{u^2-a^2}=\frac{1}{2a}\ln\left|\frac{u-a}{u+a}\right|+C$

### Sigma sums and definite-integral properties

$$\sum_{i=1}^n c=cn, \quad \sum_{i=1}^n i=\frac{n(n+1)}{2}, \quad \sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}{6}, \quad \sum_{i=1}^n i^3=\left[\frac{n(n+1)}{2}\right]^2$$

Uniform partition: $\Delta x=\frac{b-a}{n}$, $x_i=a+i,\Delta x$. Properties: $\int_a^a f,dx=0$, $\int_b^a f,dx=-\int_a^b f,dx$, $\int_a^b f,dx=\int_a^c f,dx+\int_c^b f,dx$.

![[c2-1-03.png|420]]
*Left ($L_4=3.75$), Right ($R_4=5.75$), and Midpoint ($M_4=4.625$) sums for $f(x)=x^2+1$ on $[0,2]$ vs. exact integral $14/3\approx 4.667$.*

### FTC, Net Change, MVT, RMS, $u$-substitution, and parity

$$\frac{d}{dx}\int_{u(x)}^{v(x)} f(t),dt = f\bigl(v(x)\bigr)v'(x) - f\bigl(u(x)\bigr)u'(x)$$

$$\int_a^b F'(t),dt = F(b) - F(a)$$

$$f_{\text{avg}}=f(c)=\frac{1}{b-a}\int_a^b f(x),dx, \qquad f_{\text{rms}}=\sqrt{\frac{1}{b-a}\int_a^b [f(x)]^2,dx}$$

$$\int_a^b f\bigl(g(x)\bigr)g'(x),dx = \int_{g(a)}^{g(b)} f(u),du$$

On $[-a,a]$ for continuous $f$: $\int_{-a}^a f(x),dx = 2\int_0^a f(x),dx$ (even), and $0$ (odd).

> [!tip] Quick fact For $v(t)=V_m\sin(\omega t)$: full-cycle average is $0$, half-cycle average is $\frac{2}{\pi}V_m\approx 0.6366,V_m$, and RMS is $\frac{V_m}{\sqrt{2}}\approx 0.7071,V_m$.

![[c2-1-04.png|420]]
*FTC Part 1 showing $A'(x)=f(x)$ (left), and MVT for Integrals on $[1,4]$ for $f(x)=x^2$ with $f_{\text{avg}}=7$ at $c=\sqrt{7}$ (right).*

## 3. Worked answers

**1. Rewrite and initial value** *(DAY 12 Lecture #2–#3)*

- $\int\frac{x^3+x+4}{x^2},dx=\int(x+x^{-1}+4x^{-2}),dx=\boxed{\frac{x^2}{2}+\ln|x|-\frac{4}{x}+C}$
- $y(x)=\int(e^{2x}-2x),dx=\frac{1}{2}e^{2x}-x^2+C$; $y(1)=1\implies \boxed{C=2-\frac{1}{2}e^2\approx -1.6945}$

**2. Trigonometric and half-angle** *(DAY 12 Lecture #5; Take-Home #12, #65)*

- $\int\tan^2 x,dx=\int(\sec^2 x-1),dx=\boxed{\tan x-x+C}$
- $\int\cos^2(2x),dx=\int\frac{1+\cos(4x)}{2},dx=\boxed{\frac{1}{2}x+\frac{1}{8}\sin(4x)+C}$
- $\int\sqrt{1-\cos x},dx=\int\sqrt{2}\sin(x/2),dx=\boxed{-2\sqrt{2}\cos(x/2)+C}$ on $[0,2\pi]$

**3. Inverse trig and exponential** *(DAY 12 Take-Home #20)*

- $\int\frac{4}{8+2x^2},dx=2\int\frac{dx}{2^2+x^2}=2\left(\frac{1}{2}\arctan\frac{x}{2}\right)+C=\boxed{\arctan\frac{x}{2}+C}$
- $u=2x$, $dx=\frac{1}{2}du$: $\int\frac{dx}{\sqrt{9-4x^2}}=\boxed{\frac{1}{2}\arcsin\left(\frac{2x}{3}\right)+C}$
- $u=3x$, $dx=\frac{1}{3}du$: $\int 2^{3x},dx=\boxed{\frac{2^{3x}}{3\ln 2}+C}$

**4. Signed area, total area, and reversed limits** *(DAY 12 Take-Home #17, #94)*

- $\int_0^{2\pi}\sin x,dx=[-\cos x]_0^{2\pi}=\boxed{0}$ (signed); total area $=\int_0^{\pi}\sin x,dx-\int_{\pi}^{2\pi}\sin x,dx=\boxed{4}$
- $\int_{-6}^{-10}\frac{dx}{x+2}=[\ln|x+2|]_{-6}^{-10}=\ln 8-\ln 4=\boxed{\ln 2\approx 0.6931}$

**5. FTC Part 1 and Net Change** *(DAY 12 Take-Home #59)*

- $\frac{d}{dx}\int_x^{x^2}\sqrt{t^3+1},dt=\sqrt{x^6+1}(2x)-\sqrt{x^3+1}(1)=\boxed{2x\sqrt{x^6+1}-\sqrt{x^3+1}}$
- $v(t)=\sin(\pi t)>0$ on $[1/4,1/2]$: $s=\left[-\frac{1}{\pi}\cos(\pi t)\right]_{1/4}^{1/2}=\boxed{\frac{\sqrt{2}}{2\pi}\text{ m}\approx 0.2251\text{ m}}$
- $C(15)=250+\left[125x+5x^2-\frac{x^3}{27}\right]_0^{15}=250+1875+1125-125=\boxed{3125\text{ pesos}}$

**6. Average value, MVT, and RMS** *(Math_3 p. 1)*

- $f(x)=x^2$ on $[1,4]$: $f_{\text{avg}}=\frac{1}{3}\left[\frac{x^3}{3}\right]_1^4=\boxed{7}$; $c^2=7\implies\boxed{c=\sqrt{7}\approx 2.6458}$
- $v(t)=V_m\sin(\omega t)$ on $[0,\pi/\omega]$: $v_{\text{avg}}=\boxed{\frac{2V_m}{\pi}\approx 0.6366,V_m}$; $v_{\text{rms}}=\boxed{\frac{V_m}{\sqrt{2}}\approx 0.7071,V_m}$

**7. $u$-substitution and symmetry** *(DAY 12 Take-Home #30, #35, #49)*

- $u=2x^2+7$, $x,dx=\frac{1}{4}du$: $\int x\sin(2x^2+7),dx=\boxed{-\frac{1}{4}\cos(2x^2+7)+C}$
- $u=1+x^3$, $x^2,dx=\frac{1}{3}du$, limits $1\to 9$: $\frac{2}{9}(27-1)=\boxed{\frac{52}{9}\approx 5.7778}$
- $\int_0^1\frac{e^x-1}{e^x+1},dx=[2\ln(e^x+1)-x]_0^1=\boxed{2\ln\left(\frac{e+1}{2}\right)-1\approx 0.2402}$
- On $[-2,2]$: $\int_{-2}^2(x^3\cos x+3x^2-1),dx=0+2[x^3-x]_0^2=\boxed{12}$

![[c2-1-05.png|420]]
*Even $f(x)=3x^2-1$ on $[-2,2]$ doubles $[0,2]$ (left); odd $g(x)=x^3+x^5+\sin x$ on $[-1,1]$ cancels to zero (right).*

## 4. Traps

- **Omitting absolute-value bars in $\ln|u|$:** Negative limits like $\int_{-6}^{-10}\frac{dx}{x+2}$ give real logarithms ($\ln 2$) only when $|x+2|$ stays inside $\ln$.
- **Printed formula errors:** Capote & Mandawe print a spurious $du$ in $\int\sin u,du=-\cos u,du+C$ (p. 195), omit the factor $2$ in $-2\operatorname{arccoth}(e^u)$ for $\int\operatorname{csch} u,du$ (p. 200), and misprint `arcsin` for `arcsec` in formula VIII.8 (p. 201). Check unfamiliar formulas by differentiating.
- **Power rule on $x^{-1}$ or $\tan^2 x$:** $x^{-1}$ integrates to $\ln|x|$; $\tan^2 x$ uses $\sec^2 x-1$, never $\frac{1}{3}\tan^3 x$.
- **Misplacing $\frac{1}{a}$ in inverse trig:** $\arctan(u/a)$ carries $\frac{1}{a}$ in front; $\arcsin(u/a)$ does not.
- **Degree mode on calculators:** Trigonometric integrals assume radians; switch mode before checking $\sin(\pi t)$ or $\cos(2x)$.
- **Mixing $u$ with $x$-limits:** Change $a\to g(a)$ and $b\to g(b)$ immediately, or back-substitute $u=g(x)$ before evaluating.
- **Ignoring discontinuities:** $\int_{-1}^1 x^{-2},dx\neq -2$ because $x^{-2}$ blows up at $x=0$; verify continuity before using FTC Part 2 or odd symmetry.
- **Dropping $v'(x)$, the minus sign, or $\frac{1}{b-a}$:** FTC Part 1 needs both $v'(x)$ and $-f(u(x))u'(x)$; $f_{\text{avg}}$ and RMS both divide by $(b-a)$.
- **Reversing worded limits:** "From $-6$ to $-10$" sets lower limit $-6$ and upper limit $-10$, flipping the sign relative to $\int_{-10}^{-6}$.

[^1]: Capote & Mandawe (p. 200) print $\ln\tanh(u/2)+C=-\operatorname{arccoth}e^u+C$, missing the factor $2$ and absolute-value bars. Differentiating $-2\operatorname{arccoth}(e^u)$ gives $\operatorname{csch} u$.
