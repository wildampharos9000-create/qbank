---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-transcendental-functions
board-subject: MESL
tags:
  - calculus-1
  - reviewer
  - differential-calculus
  - transcendental-functions
---
# Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives - Reviewer

> [!abstract] What this lesson asks for
> - Differentiate layered trig powers $\cos^n(g(x))$ and $\sin^n(g(x))$, and simplify with Pythagorean or double-angle identities.
> - Evaluate trig slopes and higher-order derivatives numerically in radians.
> - Differentiate inverse trig functions using modern principal branches and $|u|$ on $\operatorname{arcsec}$ and $\operatorname{arccsc}$.
> - Expand logarithms before differentiating, and handle $u(x)^{v(x)}$ with logarithmic differentiation.
> - Differentiate hyperbolic and inverse hyperbolic functions, and analyze catenary cables.
> - Differentiate mixed implicit curves, cyclic $n$-th derivatives, and damped vibration models $x(t)=Ae^{-\alpha t}\cos(\omega t)$.

Full treatment, derivations and every worked step: [[Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives]].

## 1. Terms

- **Transcendental function:** Non-algebraic function (trig, inverse trig, exponential, logarithmic, hyperbolic) modeling periodic motion, decay, cooling, and hanging cables.
- **Radian measure:** Required angle unit for calculus because $\lim_{h\to 0}\frac{\sin h}{h}=1$ holds only when arc length equals angle.
- **Co-function symmetry:** Each circular co-function ($\cos,\cot,\csc$) satisfies $f(u)=g(\frac{\pi}{2}-u)$, giving a minus sign in its derivative.
- **Principal branch:** Restricted monotonic domain making a periodic function one-to-one with a single-valued inverse derivative.
- **Natural base $e$:** Unique base ($e\approx 2.7182818$) where $y=e^x$ has unit slope at $(0,1)$, so $(e^x)'=e^x$.
- **Common-logarithm modulus $M$:** Constant $M=\log_{10}e=\frac{1}{\ln 10}\approx 0.434294$ in $(\log_{10}u)'=\frac{M}{u}u'$.
- **Logarithmic differentiation:** Taking $\ln$ of both sides first to turn products, quotients, radicals, and $u(x)^{v(x)}$ into sums.
- **Hyperbolic functions:** Even part $\cosh x=\frac{e^x+e^{-x}}{2}$ and odd part $\sinh x=\frac{e^x-e^{-x}}{2}$ of $e^x$, satisfying $\cosh^2 x-\sinh^2 x=1$.
- **Osborn's rule:** Converts circular trig identities to hyperbolic ones by negating any product (or implied product) of two sines.
- **Catenary:** Hanging cable curve $y=a\cosh(x/a)$ with parameter $a=H/w$ ($H$ horizontal tension at vertex, $w$ weight in N/m).

## 2. Formulas

### Trigonometric derivatives ($u$ in radians)

$$(\sin u)'=\cos u\,u', \quad (\cos u)'=-\sin u\,u', \quad (\tan u)'=\sec^2 u\,u'$$
$$(\cot u)'=-\csc^2 u\,u', \quad (\sec u)'=\sec u\tan u\,u', \quad (\csc u)'=-\csc u\cot u\,u'$$

In degrees: $\frac{d}{dx}[\sin(x^\circ)]=\frac{\pi}{180}\cos(x^\circ)\approx 0.01745\cos(x^\circ)$.

![[c1-trans-01-trig-radian-vs-degree.webp|420]]
*Radian scaling gives unit slope at the origin; degree scaling flattens slope by $\pi/180\approx 0.01745$. Reading pack Figure 1.*

### Inverse trigonometric derivatives (modern principal branches)

| Function | Principal range | Derivative | Domain of $y'$ |
| :--- | :--- | :--- | :--- |
| $\arcsin u$ | $[-\pi/2,\pi/2]$ | $\dfrac{u'}{\sqrt{1-u^2}}$ | $|u|<1$ |
| $\arccos u$ | $[0,\pi]$ | $-\dfrac{u'}{\sqrt{1-u^2}}$ | $|u|<1$ |
| $\arctan u$ | $(-\pi/2,\pi/2)$ | $\dfrac{u'}{1+u^2}$ | all real $u$ |
| $\operatorname{arccot} u$ | $(0,\pi)$ | $-\dfrac{u'}{1+u^2}$ | all real $u$ |
| $\operatorname{arcsec} u$ | $[0,\pi/2)\cup(\pi/2,\pi]$ | $\dfrac{u'}{|u|\sqrt{u^2-1}}$ | $|u|>1$ |
| $\operatorname{arccsc} u$ | $[-\pi/2,0)\cup(0,\pi/2]$ | $-\dfrac{u'}{|u|\sqrt{u^2-1}}$ | $|u|>1$ |

![[c1-trans-02-inv-trig-branches.webp|420]]
*Principal branches of $\arcsin x$, $\arctan x$, and $\operatorname{arcsec} x$. Both arms of $\operatorname{arcsec} x$ rise left to right. Reading pack Figure 2.*

### Exponential and logarithmic derivatives

$$(e^u)'=e^u\,u', \quad (a^u)'=a^u(\ln a)\,u'\;(a>0), \quad (\ln|u|)'=\frac{u'}{u}\;(u\neq 0)$$
$$(\log_a u)'=\frac{u'}{u\ln a}=\frac{\log_a e}{u}\,u', \quad (\log_{10} u)'=\frac{M}{u}\,u'\;(M\approx 0.434294)$$
$$(u^v)'=v u^{v-1}\,u'+u^v(\ln u)\,v'$$

![[c1-trans-03-exp-log-duality.webp|420]]
*Base comparison $2^x,e^x,3^x$ at $(0,1)$ and inverse reflection between $e^x$ and $\ln x$. Reading pack Figure 3.*

### Hyperbolic and inverse hyperbolic derivatives

Basic functions ($\sinh,\cosh,\tanh$) carry $+$; reciprocal functions ($\coth,\operatorname{sech},\operatorname{csch}$) carry $-$.

$$(\sinh u)'=\cosh u\,u', \quad (\cosh u)'=\sinh u\,u', \quad (\tanh u)'=\operatorname{sech}^2 u\,u'$$
$$(\coth u)'=-\operatorname{csch}^2 u\,u', \quad (\operatorname{sech} u)'=-\operatorname{sech} u\tanh u\,u', \quad (\operatorname{csch} u)'=-\operatorname{csch} u\coth u\,u'$$

| Inverse | Logarithmic form | Derivative | Domain of $y'$ |
| :--- | :--- | :--- | :--- |
| $\sinh^{-1}u$ | $\ln(u+\sqrt{u^2+1})$ | $\dfrac{u'}{\sqrt{u^2+1}}$ | all real $u$ |
| $\cosh^{-1}u$ | $\ln(u+\sqrt{u^2-1})$ | $\dfrac{u'}{\sqrt{u^2-1}}$ | $u>1$ |
| $\tanh^{-1}u$ | $\frac{1}{2}\ln\frac{1+u}{1-u}$ | $\dfrac{u'}{1-u^2}$ | $|u|<1$ |
| $\coth^{-1}u$ | $\frac{1}{2}\ln\frac{u+1}{u-1}$ | $\dfrac{u'}{1-u^2}$ | $|u|>1$ |
| $\operatorname{sech}^{-1}u$ | $\ln\frac{1+\sqrt{1-u^2}}{u}$ | $-\dfrac{u'}{u\sqrt{1-u^2}}$ | $0<u<1$ |
| $\operatorname{csch}^{-1}u$ | $\ln(\frac{1}{u}+\frac{\sqrt{1+u^2}}{|u|})$ | $-\dfrac{u'}{|u|\sqrt{1+u^2}}$ | $u\neq 0$ |

![[c1-trans-04-hyperbolic-catenary.webp|420]]
*Even-odd split of $e^x$ into $\cosh x$ and $\sinh x$, and catenary $y=25\cosh(x/25)$ at $x=20\text{ m}$. Reading pack Figure 4.*

### Standard $n$-th derivatives ($n\ge 1$)

$$(e^{ax})^{(n)}=a^n e^{ax}, \quad [\ln(ax+b)]^{(n)}=\frac{(-1)^{n-1}(n-1)!\,a^n}{(ax+b)^n}$$
$$[\sin(ax)]^{(n)}=a^n\sin\!\left(ax+\frac{n\pi}{2}\right), \quad [\cos(ax)]^{(n)}=a^n\cos\!\left(ax+\frac{n\pi}{2}\right)$$

For $\sinh(ax)$ and $\cosh(ax)$, the cycle period is $2$: $y''=a^2 y$.

## 3. Worked answers

**1. Layered trig chain rule (DAY 10 Take-Home #11, #59).**
(a) $y=2\cos^2(x^2+2)$
$$y'=2\cdot 2\cos(x^2+2)[-\sin(x^2+2)](2x)=-8x\sin(x^2+2)\cos(x^2+2)$$
$$\boxed{y'=-4x\sin(2x^2+4)}$$
(b) $y=\cos^3(5x)$[^th59]
$$y'=3\cos^2(5x)[-\sin(5x)](5)$$
$$\boxed{y'=-15\cos^2(5x)\sin(5x)}$$

**2. Pythagorean factoring (DAY 10 Take-Home #52).**[^th52]
$y=\frac{1}{2}\sin 2x-\frac{1}{2}\sin^3 2x+\frac{3}{10}\sin^5 2x-\frac{1}{14}\sin^7 2x$
$$y'=\cos 2x(1-3\sin^2 2x+3\sin^4 2x-\sin^6 2x)=\cos 2x(1-\sin^2 2x)^3$$
$$\boxed{y'=\cos^7 2x}$$

**3. Radian slope (DAY 10 Lecture #21).**[^lec21]
Slope of $y=\sec(3x)$ at $x=2\text{ rad}$:
$$y'(x)=3\sec(3x)\tan(3x)$$
$$y'(2)=3(1.041482)(-0.291006)=-0.909233$$
$$\boxed{y'(2)\approx -0.91}$$

**4. Inverse trig branch sign.**
(a) $y=\operatorname{arcsec}(e^x)$ at $x=\ln 2$ ($e^x=2>0$):
$$y'(x)=\frac{e^x}{e^x\sqrt{e^{2x}-1}}=\frac{1}{\sqrt{e^{2x}-1}}$$
$$\boxed{y'(\ln 2)=\frac{1}{\sqrt{3}}=\frac{\sqrt{3}}{3}\approx 0.5774}$$
(b) $y=\operatorname{arcsec}(x)$ at $x=-2$:
$$\boxed{y'(-2)=\frac{1}{|-2|\sqrt{4-1}}=\frac{1}{2\sqrt{3}}\approx 0.2887}$$

**5. Log expansion and $u^v$ (DAY 10 Take-Home #93, #26).**
(a) $y=\ln\!\left(\frac{x^2\sqrt{x+1}}{(2x-1)^3}\right)$, $x>\frac{1}{2}$:
$$y=2\ln x+\frac{1}{2}\ln(x+1)-3\ln(2x-1)$$
$$\boxed{y'=\frac{2}{x}+\frac{1}{2(x+1)}-\frac{6}{2x-1}}$$
(b) $y=(2x)^x$, $x>0$:
$$\ln y=x\ln(2x)\implies \frac{y'}{y}=\ln(2x)+1$$
$$\boxed{y'=(2x)^x\bigl(1+\ln(2x)\bigr)}$$

**6. Catenary cable.**
$y=25\cosh(x/25)$ (m) at $x=20\text{ m}$:
$$y(20)=25\cosh(0.8)=33.4359\text{ m}$$
$$y'(20)=\sinh(0.8)=0.888106,\quad \theta=\arctan(0.888106)=41.61^\circ$$
$$y''(20)=\frac{1}{25}\cosh(0.8)=0.053497\text{ m}^{-1}$$
$$\boxed{y=33.44\text{ m},\; y'=0.8881,\; \theta=41.61^\circ,\; y''=0.05350\text{ m}^{-1}}$$

**7. Second derivative in radians (DAY 10 Lecture #14).**
$y=x\cos x$ at $x=5\text{ rad}$:
$$y'=\cos x-x\sin x$$
$$y''=-2\sin x-x\cos x$$
$$y''(5)=-2(-0.958924)-5(0.283662)=0.499538$$
$$\boxed{y''(5)\approx 0.50}$$

**8. Damped vibration.**
$x(t)=0.08e^{-0.5t}\cos(4t)$ (m, $t$ in s):
$$v(t)=e^{-0.5t}[-0.04\cos(4t)-0.32\sin(4t)]\text{ m/s}$$
$$a(t)=e^{-0.5t}[-1.26\cos(4t)+0.32\sin(4t)]\text{ m/s}^2$$
At $t=0$: $\boxed{x=0.080\text{ m},\; v=-0.040\text{ m/s},\; a=-1.260\text{ m/s}^2}$.
At $t=\frac{\pi}{4}\text{ s}$ ($e^{-\pi/8}=0.675232$): $\boxed{x=-0.0540\text{ m},\; v=+0.0270\text{ m/s},\; a=+0.8508\text{ m/s}^2}$.

![[c1-trans-05-damped-oscillation-derivatives.webp|420]]
*Damped displacement and velocity $v(t)=x'(t)$. Initial velocity is $-0.040\text{ m/s}$, not zero. Reading pack Figure 5.*

## 4. Traps

- **DEG mode on calculator:** Bare inputs ($x=2$, $x=5$) are radians. Degree mode scales derivatives by $\pi/180$.
- **Hyperbolic signs:** $(\cosh u)'=+\sinh u\,u'$ (positive); $(\operatorname{sech} u)'=-\operatorname{sech} u\tanh u\,u'$ (negative).
- **Inverse vs. reciprocal:** $\sin^{-1}x=\arcsin x$, whereas $(\sin x)^{-1}=\csc x$.
- **Missing $|u|$ on $\operatorname{arcsec}/\operatorname{arccsc}$:** Older reviewers omit absolute-value bars.[^cm_arcsec] Keep $|u|\sqrt{u^2-1}$ for negative inputs ($u<-1$).
- **Inverse hyperbolic signs:** Older reviewers write $\pm$ on $\cosh^{-1}u$, $\mp$ on $\operatorname{sech}^{-1}u$, and drop $|u|$ on $\operatorname{csch}^{-1}u$.[^cm_inv_hyp] Modern branches fix $\cosh^{-1}u\ge 0$ ($+$), $\operatorname{sech}^{-1}u\ge 0$ ($-$), and retain $|u|$.
- **Power rule on $a^x$:** $(2^x)'=2^x\ln 2$, never $x\cdot 2^{x-1}$.
- **Half rule on $u^v$:** Both base- and exponent-variation terms apply; use $\ln$ on both sides.
- **Missing $M$ on $\log_{10}u$:** Multiply by $M=\log_{10}e\approx 0.434294$.
- **Inner factor in $\ln(kx)$:** $[\ln(2x)]'=\frac{2}{2x}=\frac{1}{x}$, not $\frac{1}{2x}$.
- **Skipping log expansion:** Split products, quotients, and powers before differentiating.
- **Assuming $v(0)=0$ in damped vibration:** Decaying envelope yields $v(0)=-\alpha A\neq 0$.
- **Disguised trig options:** Check $-\tan x\cos x=-\sin x$ by reducing to sines/cosines or testing at $x=0.7\text{ rad}$.

[^th59]: DAY 10 Take-Home #59 prints option D as `-1.5 cos^2(5x) sin(5x)`; exact coefficient is $-15$.
[^th52]: DAY 10 Take-Home #52 prints the last term as $-\frac{1}{14}\sin^3 2x$; intended exponent is $7$.
[^lec21]: DAY 10 Lecture #21 prints "at point $(2,5)$" although $\sec(6)\approx 1.0415\neq 5$; evaluating $y'$ at $x=2\text{ rad}$ matches $-0.91$.
[^cm_arcsec]: Capote & Mandawe (Ch. 7, Sec. III, p. 167) omits $|u|$ in $(\operatorname{arcsec} u)'$ and $(\operatorname{arccsc} u)'$ (older branch convention or $u>1$).
[^cm_inv_hyp]: Capote & Mandawe (Ch. 7, Sec. VIII, pp. 169 to 170) writes $\pm$ on $(\cosh^{-1}u)'$, $\mp$ on $(\operatorname{sech}^{-1}u)'$, and omits $|u|$ on $(\operatorname{csch}^{-1}u)'$.
