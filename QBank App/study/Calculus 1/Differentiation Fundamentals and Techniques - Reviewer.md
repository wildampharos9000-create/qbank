---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-differentiation-fundamentals-and
board-subject: MESL
tags:
  - calculus-1
  - differential-calculus
  - differentiation-rules
  - reviewer
---
# Differentiation Fundamentals and Techniques - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate derivatives from the limit definition (four-step rule) and separate average rate of change from instantaneous rate.
> - Test continuity and differentiability at a point (corners, cusps, vertical tangents, discontinuities).
> - Differentiate algebraic functions using constant, power, product, quotient, and chain rules.
> - Differentiate implicit relations $F(x,y)=0$ (first and second derivatives) and variable exponents $u(x)^{v(x)}$ via logarithmic differentiation.
> - Differentiate trig, inverse trig, exponential, logarithmic, hyperbolic, and inverse hyperbolic functions in radians.
> - Compute parametric derivatives ($dy/dx$, $d^2y/dx^2$), closed-form $n$-th derivatives, and products via Leibniz's formula.

Full treatment, derivations, and every worked step: [[Differentiation Fundamentals and Techniques]].

## 1. Terms

- **Derivative (differential coefficient):** Limit of the difference quotient as $h=\Delta x\to 0$, written $f'(x)$, $dy/dx$, $y'$, or $D_x y$, when finite. Units are $(\text{units of }y)/(\text{units of }x)$.
- **Four-step rule:** Write $y+\Delta y=f(x+\Delta x)$, subtract $y=f(x)$, divide by $\Delta x$, and take $\Delta x\to 0$.
- **Average vs. instantaneous rate:** Over $[a,b]$, average rate is the secant slope $[f(b)-f(a)]/(b-a)$; at $x=a$, instantaneous rate is the tangent slope $f'(a)$ ($v=ds/dt$, $I=dQ/dt$).
- **Differentiability vs. continuity:** Differentiable implies continuous, never the reverse. Derivatives fail at a **discontinuity**, **corner** ($f'_-(a)\neq f'_+(a)$), **cusp** (opposite infinite slopes), or **vertical tangent** (both one-sided slopes $\to +\infty$ or $-\infty$).
- **Implicit differentiation:** Differentiate $F(x,y)=0$ with respect to $x$, treating $y=y(x)$ so every $y$-derivative multiplies by $y'=dy/dx$.
- **Logarithmic differentiation:** Take $\ln$ of both sides first to turn $u^v$ and heavy products or quotients into sums.
- **Parametric curve:** Curve $x=g(t)$, $y=f(t)$; horizontal tangent when $\dot{y}=0$ ($\dot{x}\neq 0$), vertical tangent when $\dot{x}=0$ ($\dot{y}\neq 0$).
- **Leibniz's formula:** Binomial-style expansion for the $n$-th derivative of a product $(uv)^{(n)}$.

![[c1-2-01-secant-to-tangent.png|420]]
*Secant line rotating into the tangent line at $P(a,f(a))$ as $h=\Delta x\to 0$. Reading pack Figure 1.*

![[c1-2-02-non-differentiable-cases.png|420]]
*Four failures of differentiability at $x=1$: corner, cusp, vertical tangent, and jump discontinuity. Reading pack Figure 2.*

## 2. Formulas

### Limit definition and rates
$$f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}, \qquad f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$$
- $v_{\text{avg}}=\dfrac{s(t_2)-s(t_1)}{t_2-t_1}$, $v(t)=\dfrac{ds}{dt}$, $a(t)=\dfrac{d^2s}{dt^2}$.

### Algebraic, chain, and inverse rules (Capote & Mandawe pp. 164 to 165)
- $(c)'=0$, $(x)'=1$, $(cu)'=cu'$, $(u\pm v)'=u'\pm v'$.
- $(u^n)'=nu^{n-1}u'$, $(\sqrt{u})'=\dfrac{u'}{2\sqrt{u}}$, $\left(\dfrac{c}{v}\right)'=-\dfrac{cv'}{v^2}$.
- $(uv)'=uv'+vu'$, $(uvw)'=uvw'+uwv'+vwu'$, $\left(\dfrac{u}{v}\right)'=\dfrac{vu'-uv'}{v^2}$.
- Chain and inverse: $\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}$, $\dfrac{dy}{dx}=\dfrac{1}{dx/dy}$.

![[c1-2-04-implicit-circle-tangent.png|420]]
*Implicit differentiation of $x^2+y^2=25$ gives $dy/dx=-x/y$ on both branches. Reading pack Figure 4.*

### Trigonometric and inverse trigonometric (radians; Capote & Mandawe pp. 166 to 167)
- $(\sin u)'=\cos u\,u'$, $(\cos u)'=-\sin u\,u'$, $(\tan u)'=\sec^2 u\,u'$.
- $(\cot u)'=-\csc^2 u\,u'$, $(\sec u)'=\sec u\tan u\,u'$, $(\csc u)'=-\csc u\cot u\,u'$.
- $(\arcsin u)'=\dfrac{u'}{\sqrt{1-u^2}}$, $(\arccos u)'=-\dfrac{u'}{\sqrt{1-u^2}}$ ($|u|<1$).
- $(\arctan u)'=\dfrac{u'}{1+u^2}$, $(\operatorname{arccot} u)'=-\dfrac{u'}{1+u^2}$ (all real $u$).
- $(\operatorname{arcsec} u)'=\dfrac{u'}{|u|\sqrt{u^2-1}}$, $(\operatorname{arccsc} u)'=-\dfrac{u'}{|u|\sqrt{u^2-1}}$ ($|u|>1$).[^arcsec-abs]

### Exponential, logarithmic, and variable exponent (Capote & Mandawe p. 168)
- $(e^u)'=e^u u'$, $(a^u)'=a^u(\ln a)\,u'$ ($a>0$, $a\neq 1$).
- $(\ln u)'=\dfrac{u'}{u}$, $(\log_a u)'=\dfrac{u'}{u\ln a}=\dfrac{\log_a e}{u}u'$, $(\log_{10} u)'=\dfrac{M}{u}u'$ ($M=\log_{10}e=\dfrac{1}{\ln 10}\approx 0.43429$).
- Variable exponent ($u>0$):
$$\frac{d}{dx}\left(u^v\right)=vu^{v-1}u'+u^v(\ln u)\,v'$$

![[c1-2-05-trig-and-exp-derivatives.png|420]]
*Radian slope of $\sin x$ matching $\cos x$, and $y=e^x$ where slope equals height everywhere. Reading pack Figure 5.*

### Hyperbolic and inverse hyperbolic (Capote & Mandawe pp. 169 to 170)
- $(\sinh u)'=\cosh u\,u'$, $(\cosh u)'=\sinh u\,u'$, $(\tanh u)'=\operatorname{sech}^2 u\,u'$.
- $(\coth u)'=-\operatorname{csch}^2 u\,u'$, $(\operatorname{sech} u)'=-\operatorname{sech} u\tanh u\,u'$, $(\operatorname{csch} u)'=-\operatorname{csch} u\coth u\,u'$.
- $(\sinh^{-1} u)'=\dfrac{u'}{\sqrt{1+u^2}}$, $(\cosh^{-1} u)'=\dfrac{u'}{\sqrt{u^2-1}}$ ($u>1$), $(\tanh^{-1} u)'=\dfrac{u'}{1-u^2}$ ($|u|<1$).
- $(\operatorname{coth}^{-1} u)'=\dfrac{u'}{1-u^2}$ ($|u|>1$), $(\operatorname{sech}^{-1} u)'=-\dfrac{u'}{u\sqrt{1-u^2}}$ ($0<u<1$), $(\operatorname{csch}^{-1} u)'=-\dfrac{u'}{|u|\sqrt{1+u^2}}$ ($u\neq 0$).[^hyp-branch]

### Parametric, higher-order, and Leibniz (Capote & Mandawe pp. 171 to 173)
$$\frac{dy}{dx}=\frac{\dot{y}}{\dot{x}}=\frac{f'(t)}{g'(t)}, \qquad \frac{d^2y}{dx^2}=\frac{\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)}{\dot{x}}=\frac{\dot{x}\ddot{y}-\dot{y}\ddot{x}}{(\dot{x})^3}$$[^param-typo]
- Standard $n$-th derivatives: $(x^n)^{(n)}=n!$, $(x^k)^{(n)}=0$ ($n>k$), $(e^{ax})^{(n)}=a^n e^{ax}$, $(xe^x)^{(n)}=(x+n)e^x$, $(\sin ax)^{(n)}=a^n\sin(ax+n\pi/2)$, $(\cos ax)^{(n)}=a^n\cos(ax+n\pi/2)$, $(\ln x)^{(n)}=(-1)^{n-1}(n-1)!/x^n$.
- Leibniz's formula (set $v=P(x)$ of degree $m$ so only $m+1$ terms survive):
$$(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(n-k)}v^{(k)}$$

![[c1-2-06-parametric-curve-derivatives.png|420]]
*Parametric curve $x=4-t^2$, $y=t^2+4t$ with horizontal tangent at $t=-2$, vertical tangent at $t=0$, and slope $-3$ at $t=1$. Reading pack Figure 6.*

## 3. Worked answers

**1. Average vs. instantaneous rate (DAY 11 Lecture #15, Take-Home #36, #96)**
Given: $s(t)=t^2\text{ mi}$ on $[1,4]\text{ h}$ and at $t=3\text{ h}$; $Q(t)=t^3-2t^2+5t+2\text{ C}$ on $[0,2]\text{ s}$.
$v_{\text{avg}}=\dfrac{s(4)-s(1)}{4-1}=\dfrac{16-1}{3}=\boxed{5\text{ mi/h}}$
$v(t)=s'(t)=2t \implies v(3)=2(3)=\boxed{6\text{ mi/h}}$
$Q(0)=2\text{ C}$, $Q(2)=8-8+10+2=12\text{ C}$
$I_{\text{avg}}=\dfrac{Q(2)-Q(0)}{2-0}=\dfrac{12-2}{2}=\boxed{5\text{ A}}$

**2. Product, quotient, and chain rules (DAY 10 Lecture #2, #3, Take-Home #49)**
Given: (a) $y=x\sqrt{1+x^3}$ at $x=2$; (b) $y=\dfrac{x+5}{x^2-1}$;[^th83-typo] (c) $f(x)=\sqrt{2x^2+4x+1}$.
(a) $y'=x\cdot\dfrac{3x^2}{2\sqrt{1+x^3}}+\sqrt{1+x^3}=\dfrac{5x^3+2}{2\sqrt{1+x^3}} \implies y'(2)=\dfrac{42}{6}=\boxed{7}$
(b) $y'=\dfrac{(x^2-1)(1)-(x+5)(2x)}{(x^2-1)^2}=\boxed{\dfrac{-x^2-10x-1}{(x^2-1)^2}}$
(c) $f'(x)=\dfrac{4x+4}{2\sqrt{2x^2+4x+1}}=\boxed{\dfrac{2x+2}{\sqrt{2x^2+4x+1}}}$

**3. Implicit first and second derivatives (DAY 10 Lecture #10, Take-Home #88)**
Given: (a) $x^2y-e^{2x}=\sin y$; (b) $4x^2+8y^2=36$, find $y''$.
(a) $x^2y'+2xy-2e^{2x}=(\cos y)\,y' \implies (x^2-\cos y)y'=2e^{2x}-2xy$
$y'=\boxed{\dfrac{2e^{2x}-2xy}{x^2-\cos y}}$
(b) $x^2+2y^2=9 \implies 2x+4yy'=0 \implies y'=-\dfrac{x}{2y}$
$y''=-\dfrac{y-x(-x/(2y))}{2y^2}=-\dfrac{2y^2+x^2}{4y^3}=\boxed{-\dfrac{9}{4y^3}}$

**4. Logarithmic differentiation (DAY 10 Lecture #6, Take-Home #26)**
Given: (a) $(xy)^x=e$; (b) $y=(2x)^x$ ($x>0$).
(a) $x(\ln x+\ln y)=1 \implies (\ln x+\ln y)+x\left(\dfrac{1}{x}+\dfrac{y'}{y}\right)=0$
$\dfrac{x}{y}y'=-(1+\ln(xy)) \implies y'=\boxed{-\dfrac{y(1+\ln(xy))}{x}}$
(b) $\ln y=x\ln(2x) \implies \dfrac{y'}{y}=\ln(2x)+1 \implies y'=\boxed{(2x)^x(1+\ln 2x)}$

**5. Transcendental and numerical evaluation (DAY 10 Lecture #5, #14)**
Given: (a) $y=\arctan(\ln x)$ at $x=2/e$ and $1/e$; (b) $y=x\cos x$, find $y''(5\text{ rad})$.
(a) $y'=\dfrac{1}{x[1+(\ln x)^2]}$
$y'(2/e)=\dfrac{e}{2[1+(\ln 2-1)^2]}=\dfrac{2.71828}{2(1.09416)}=\boxed{1.24}$
$y'(1/e)=\dfrac{e}{1(1+1)}=\boxed{\dfrac{e}{2}\approx 1.36}$
(b) $y'=-x\sin x+\cos x \implies y''=-x\cos x-2\sin x$
$y''(5\text{ rad})=-5(0.28366)-2(-0.95892)=\boxed{0.50}$

**6. Parametric second derivative and Leibniz's formula (board problems)**
Given: (a) $x=4-t^2$, $y=t^2+4t$, find $d^2y/dx^2$; (b) $y=x^2e^{3x}$, find $y^{(10)}$; (c) $y=\sin(2x)$, find $y^{(7)}(0)$.
(a) $\dot{x}=-2t$, $\dot{y}=2t+4 \implies \dfrac{dy}{dx}=\dfrac{2t+4}{-2t}=-1-\dfrac{2}{t}$
$\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)=\dfrac{2}{t^2} \implies \dfrac{d^2y}{dx^2}=\dfrac{2/t^2}{-2t}=\boxed{-\dfrac{1}{t^3}}$
(b) Set $u=e^{3x}$ ($u^{(m)}=3^m e^{3x}$), $v=x^2$ ($v'=2x$, $v''=2$, $v^{(k)}=0$ for $k\ge 3$):
$y^{(10)}=\binom{10}{0}(3^{10}e^{3x})x^2+\binom{10}{1}(3^9e^{3x})(2x)+\binom{10}{2}(3^8e^{3x})(2)$
$y^{(10)}=3^8e^{3x}(9x^2+60x+90)=\boxed{3^9(3x^2+20x+30)e^{3x}}$ ($3^9=19{,}683$)
(c) $y^{(7)}(0)=2^7\sin\left(\dfrac{7\pi}{2}\right)=128(-1)=\boxed{-128}$

## 4. Traps

- **Confusing $x^a$ with $a^x$:** $(x^a)'=ax^{a-1}$ (power rule), whereas $(a^x)'=a^x\ln a$ (exponential rule).
- **Constant in disguise:** Expressions with no $x$, such as $4\sqrt{5}$, $\pi^2$, or $\sin(\pi/6)$, differentiate to $0$.
- **Degree mode on the calculator:** Trig derivative formulas require radians. Evaluating $y''(5)$ for $x\cos x$ in degree mode gives $-5.16$ instead of $0.50$.
- **Reversed quotient-rule numerator:** Always write $(vu'-uv')/v^2$, starting with the denominator $v$.
- **Half-differentiating $u^v$:** Applying only the power rule or only the exponential rule drops half the derivative; take $\ln$ first.
- **Parametric second derivative as $\ddot{y}/\ddot{x}$:** Never divide second derivatives in $t$. Differentiate $dy/dx$ with respect to $t$ and divide by $\dot{x}$ again.
- **Missing $y'$ or product rule in implicit equations:** Every $y$-term gains $y'$ by the chain rule, and $x^2y$ needs the product rule.
- **Sign of $\arcsin(\cos x)$:** $\sqrt{1-\cos^2 x}=|\sin x|$; the derivative is $-1$ on $(0,\pi)$ and $+1$ on $(\pi,2\pi)$.
- **Hyperbolic sign flip:** Unlike $(\cos x)'=-\sin x$, $(\cosh x)'=+\sinh x$.
- **Printed stem and key errata:** Check radical chain denominator exponents[^th58-exp] and algebraic MCQ disguises such as $-\tan x\cos x=-\sin x$ or $\log_{10}e=1/\ln 10$.

[^th83-typo]: DAY 10 Take-Home #83 prints $y=(x+5)/(x^2-1)^2$ (actual derivative $(-3x^2-20x-1)/(x^2-1)^3$) while listing the Lecture #3 result $(-x^2-10x-1)/(x^2-1)^2$ as option A.
[^th58-exp]: DAY 10 Take-Home #58 for $y=\sqrt{ax^2+b}$ sometimes misprints the denominator exponent in option C as $-1/2$; the correct derivative is $ax/(ax^2+b)^{1/2}$.
[^arcsec-abs]: Capote & Mandawe (p. 167, Section III.5 to 6) omits $|u|$ in $(\operatorname{arcsec} u)'$ and $(\operatorname{arccsc} u)'$; $|u|$ is required on the principal branch for $u<-1$.
[^hyp-branch]: Capote & Mandawe (pp. 169 to 170, Section VIII.2, 5, 6) prints $\pm$ for $\cosh^{-1}u$ and $\operatorname{sech}^{-1}u$ (principal branch uses $+$ for $\cosh^{-1}u>0$ and $-$ for $\operatorname{sech}^{-1}u>0$) and omits $|u|$ in $(\operatorname{csch}^{-1}u)'$.
[^param-typo]: Capote & Mandawe (p. 171, Section IX) defines $y=f(t)$, $x=g(t)$ but misprints $dy/dx=f'(x)/g'(x)$; the correct ratio is $f'(t)/g'(t)$.
