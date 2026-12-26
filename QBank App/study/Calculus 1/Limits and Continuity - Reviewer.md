---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 1
topic: "Differential calculus"
drill: calc1-limits-and-continuity
board-subject: MESL
tags:
  - calculus-1
  - differential-calculus
  - limits
  - continuity
  - reviewer
---

# Limits and Continuity - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate finite limits by direct substitution, factoring, and conjugate rationalization ($0/0$).
> - Test one-sided limits for piecewise functions, absolute-value quotients, and variable exponents.
> - Evaluate trigonometric and exponential limits at $0$ using $\sin u/u$, $(1-\cos u)/u^2$, $(e^u-1)/u$, and the squeeze theorem.
> - Compute limits at $\pm\infty$ for rational functions, radical differences ($\infty-\infty$), and $e$-forms $(1+k/x)^x$.
> - Find vertical, horizontal, and slant asymptotes, separating holes from vertical asymptotes.
> - Test continuity, classify discontinuities, solve for a continuity parameter $k$, and locate roots with the IVT and bisection.

Full treatment, derivations, and every worked step: [[Limits and Continuity]].

## 1. Terms

- **Limit ($\lim_{x\to a} f(x) = L$):** The single real number $L$ approached by $f(x)$ as $x$ nears $a$ with $x \neq a$; $f(a)$ plays no part and may be undefined or different.
- **One-sided limits ($\lim_{x\to a^-} f$, $\lim_{x\to a^+} f$):** Limits using only $x<a$ (left) or $x>a$ (right). The two-sided limit equals $L$ if and only if both one-sided limits exist and equal $L$.
- **Indeterminate form:** A substitution result that does not fix the limit: $0/0$, $\infty/\infty$, $0\cdot\infty$, $\infty-\infty$, $0^0$, $\infty^0$, and $1^\infty$ *(Capote & Mandawe p. 177)*.
- **Squeeze theorem:** If $g(x)\le f(x)\le h(x)$ near $a$ and $\lim_{x\to a} g = \lim_{x\to a} h = L$, then $\lim_{x\to a} f = L$.
- **Asymptotes:** Vertical $x=a$ where $\lim_{x\to a^\pm} f = \pm\infty$; horizontal $y=L$ where $\lim_{x\to\pm\infty} f = L$; slant $y=mx+b$ for a rational function whose numerator degree exceeds denominator degree by $1$.
- **Continuity at $x=a$:** Requires (1) $f(a)$ defined, (2) $\lim_{x\to a} f(x)$ exists, and (3) $\lim_{x\to a} f(x) = f(a)$. Polynomials are continuous everywhere; rational, radical, trig, exponential, and log functions are continuous on their domains.
- **Discontinuity types:** **Removable** (limit exists, hole repaired by redefining $f(a)$), **jump** (finite one-sided limits differ, e.g. $|x|/x$), **infinite** (vertical asymptote), and **oscillating** (values never settle, e.g. $\sin(1/x)$ at $0$).
- **Intermediate Value Theorem (IVT):** If $f$ is continuous on $[a,b]$ and $N$ lies between $f(a)$ and $f(b)$, some $c\in(a,b)$ satisfies $f(c)=N$. Opposite signs of $f(a)$ and $f(b)$ guarantee a root in $(a,b)$.

![[c1-1-01-one-sided-limits.png|420]]
*Left and right limits at $x = 2$ are $3$ and $4$, while $f(2) = 2$; the two-sided limit does not exist. Reading pack Section 1.2.*

![[c1-1-06-types-of-discontinuity.png|420]]
*The four types of discontinuity at $x = 0$: removable, jump, infinite, and oscillating. Reading pack Section 6.2.*

## 2. Formulas

### Limit laws and $0/0$ moves

When $\lim_{x\to a} f = L$ and $\lim_{x\to a} g = M$ exist ($c$ constant): $$\lim(f\pm g)=L\pm M, \quad \lim(cf)=cL, \quad \lim(fg)=LM, \quad \lim\frac{f}{g}=\frac{L}{M};(M\neq 0)$$ $$\lim f^n=L^n, \quad \lim\sqrt[n]{f}=\sqrt[n]{L};(L>0\text{ for even }n), \quad \lim f(g(x))=f(M);(f\text{ continuous at }M)$$

Formal $\varepsilon$-$\delta$ definition: $\forall\varepsilon>0;\exists\delta>0$ with $0<|x-a|<\delta \implies |f(x)-L|<\varepsilon$.

| $0/0$ shape | Algebraic move |
| :---- | :---- |
| Polynomial ratio | Factor top and bottom; cancel $(x-a)$ |
| Square root $\pm$ term | Multiply top and bottom by the conjugate |
| Compound fraction | Combine over a common denominator; cancel $(x-a)$ |
| Trig or exponential at $0$ | Match argument $kx$ to denominator; use special limits |
| Absolute value or piecewise | Split into $x\to a^-$ and $x\to a^+$ |

![[c1-1-03-removable-hole.png|420]]
*Canceling $(x - 2)$ leaves $y = x + 2$ with a removable hole at $x = 2$. Reading pack Section 3.2.*

### Special limits (angles in radians)

$$\lim_{x\to 0}\frac{\sin x}{x}=1, \qquad \lim_{x\to 0}\frac{\tan x}{x}=1, \qquad \lim_{x\to 0}\frac{\sin kx}{kx}=1$$ $$\lim_{x\to 0}\frac{1-\cos x}{x}=0, \qquad \lim_{x\to 0}\frac{1-\cos x}{x^2}=\frac{1}{2}$$ $$\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^x=\lim_{x\to 0}(1+x)^{1/x}=e\approx 2.71828, \qquad \lim_{x\to\infty}\left(1+\frac{k}{x}\right)^x=e^k$$ $$\lim_{x\to 0}\frac{e^x-1}{x}=1, \qquad \lim_{x\to 0}\frac{\ln(1+x)}{x}=1, \qquad \lim_{x\to 0}\frac{a^x-1}{x}=\ln a$$

![[c1-1-04-squeeze-theorem.png|420]]
*$x\sin(1/x)$ is trapped between $-|x|$ and $|x|$ near $0$, forcing the limit to $0$. Reading pack Section 4.*

### Limits at infinity, asymptotes, and bisection

For $f(x)=\dfrac{a_m x^m+\cdots}{b_n x^n+\cdots}$ ($a_m,b_n\neq 0$) and constants $c$ *(Capote & Mandawe p. 177)*:[^1]

| Degree relation | $\lim_{x\to\pm\infty} f(x)$ | Asymptote |
| :---- | :---- | :---- |
| $m<n$ | $0$ | Horizontal $y=0$ |
| $m=n$ | $a_m/b_n$ | Horizontal $y=a_m/b_n$ |
| $m=n+1$ | $\pm\infty$ | Slant $y=q(x)$ by long division |
| $m>n+1$ | $\pm\infty$ | None |

- Constants at infinity: $\lim_{u\to\infty} c/u=0$ and $\lim_{u\to\infty} u=\infty$.
- Bisection bracket width after $k$ halvings of $[a,b]$: $(b-a)/2^k$.

![[c1-1-05-vertical-and-slant-asymptotes.png|420]]
*$y = (x^2 + 1)/(x - 1)$ has vertical asymptote $x = 1$ and slant asymptote $y = x + 1$. Reading pack Section 5.2.*

## 3. Worked answers

**1. Variable exponent *(DAY 10 Take-Home #57)*** Given: $\lim_{x\to 0} 4^{1/x}$ $x\to 0^+$: $1/x\to +\infty \implies 4^{1/x}\to +\infty$ $x\to 0^-$: $1/x\to -\infty \implies 4^{1/x}\to 0$ Sides disagree: $\boxed{\text{DNE (no limit)}}$

**2. Rational $0/0$, factor and cancel *(DAY 10 Take-Home #5, #6, #54)*** (a) $\lim_{x\to 1}\dfrac{x^2-1}{x^2+3x-4}=\lim_{x\to 1}\dfrac{(x-1)(x+1)}{(x-1)(x+4)}=\dfrac{1+1}{1+4}=\boxed{\dfrac{2}{5}}$ (b) $\lim_{x\to 4}\dfrac{x-4}{x^2-x-12}=\lim_{x\to 4}\dfrac{x-4}{(x-4)(x+3)}=\dfrac{1}{4+3}=\boxed{\dfrac{1}{7}}\approx 0.1429$

**3. Radical $0/0$, conjugate** Given: $\lim_{x\to 0}\dfrac{\sqrt{x+9}-3}{x}$ $\dfrac{\sqrt{x+9}-3}{x}\cdot\dfrac{\sqrt{x+9}+3}{\sqrt{x+9}+3}=\dfrac{x}{x(\sqrt{x+9}+3)}=\dfrac{1}{\sqrt{x+9}+3}$ $\lim_{x\to 0}\dfrac{1}{\sqrt{x+9}+3}=\dfrac{1}{3+3}=\boxed{\dfrac{1}{6}}\approx 0.1667$

**4. Exponential limits at $0$ *(DAY 10 Lecture #15; Take-Home #58)*** (a) $\lim_{x\to 0}\dfrac{1-e^{3x}}{4x}=\lim_{x\to 0}\left(-\dfrac{3}{4}\cdot\dfrac{e^{3x}-1}{3x}\right)=-\dfrac{3}{4}(1)=\boxed{-\dfrac{3}{4}}$ (b) $\lim_{x\to 0}\dfrac{x}{1-e^x}=\lim_{x\to 0}\left(-\dfrac{1}{(e^x-1)/x}\right)=-\dfrac{1}{1}=\boxed{-1}$

**5. Trigonometric limits and $0\cdot\infty$ *(DAY 10 Lecture #94, #17; Take-Home #56, #33)*** (a) $\dfrac{\tan x-\sin x}{\sin^3 x}=\dfrac{1-\cos x}{(1-\cos^2 x)\cos x}=\dfrac{1}{(1+\cos x)\cos x}\xrightarrow{x\to 0}\dfrac{1}{(2)(1)}=\boxed{\dfrac{1}{2}}$ (b) $\lim_{x\to 0} x\csc 2x=\lim_{x\to 0}\left(\dfrac{1}{2}\cdot\dfrac{2x}{\sin 2x}\right)=\dfrac{1}{2}(1)=\boxed{\dfrac{1}{2}}$ (c) $\lim_{x\to\pi/2}(\pi-2x)\tan x$: let $u=\pi/2-x\to 0$, so $\pi-2x=2u$, $\tan x=\cot u$ $\lim_{u\to 0} 2\cos u\cdot\dfrac{u}{\sin u}=2(1)(1)=\boxed{2}$

**6. Limits at infinity, $e$-form, and conjugate *(DAY 10 Lecture #16; Take-Home #24, #34, #98, #100)*** (a) $\lim_{x\to\infty}\dfrac{x^3-2x+9}{2x^3-8}=\lim_{x\to\infty}\dfrac{1-2/x^2+9/x^3}{2-8/x^3}=\boxed{\dfrac{1}{2}}$ (b) $\lim_{x\to\infty}\dfrac{3x^4-2x^2+7}{5x^3+x-3}=\lim_{x\to\infty}\dfrac{3x-2/x+7/x^3}{5+1/x^2-3/x^3}=\boxed{\infty}$ (c) $\lim_{x\to\infty}\left(1+\dfrac{3}{x}\right)^x=\lim_{t\to\infty}\left[\left(1+\dfrac{1}{t}\right)^t\right]^3=\boxed{e^3\approx 20.086}$ ($t=x/3$)[^2] (d) $\lim_{x\to\infty}\cos\dfrac{1}{x}=\cos 0=\boxed{1}$ (e) $\lim_{x\to\infty}\left(\sqrt{x^2+4x}-x\right)=\lim_{x\to\infty}\dfrac{4x}{\sqrt{x^2+4x}+x}=\lim_{x\to\infty}\dfrac{4}{\sqrt{1+4/x}+1}=\boxed{2}$

**7. Vertical and slant asymptotes** Given: $f(x)=\dfrac{x^2+1}{x-1}$ Vertical: $x-1=0$ with numerator $2\neq 0 \implies \boxed{x=1}$ Slant (long division): $\dfrac{x^2+1}{x-1}=x+1+\dfrac{2}{x-1} \implies \boxed{y=x+1}$

**8. Continuity parameter $k$ and IVT bisection** (a) $f(x)=\dfrac{x^2-9}{x-3}$ ($x<3$), $kx-3$ ($x\ge 3$) $\lim_{x\to 3^-}(x+3)=6$; $\lim_{x\to 3^+}(kx-3)=3k-3=f(3)$ $3k-3=6 \implies \boxed{k=3}$

(b) $f(x)=x^3+x-1=0$ on $[0,1]$ (polynomial, continuous) $f(0)=-1<0$, $f(1)=+1>0 \implies$ root in $(0,1)$ After 8 halvings (width $1/2^8=0.0039$): $f(0.67969)=-0.00631$, $f(0.68359)=+0.00304 \implies \boxed{x\approx 0.68}$ (exact $0.6823$)

## 4. Traps

- **$f(a)$ is separate from the limit:** $f(a)$ may be undefined or equal another value while $\lim_{x\to a} f$ still exists.
- **$0/0$ means simplify, not DNE:** Factor, rationalize, or apply special limits before concluding a limit fails.
- **Inverted rational quotients:** $\dfrac{x-4}{x^2-x-12}\to\dfrac{1}{7}$, while the reciprocal gives $7$; check which factor sits on top.
- **Missing scale factor $k$:** $\lim_{x\to 0}\dfrac{\sin 3x}{x}=3$, not $1$; match the denominator to the argument.
- **Sign of $1-e^{kx}$:** $\lim_{x\to 0}\dfrac{1-e^{kx}}{x}=-k$ because $1-e^{kx}=-(e^{kx}-1)$.
- **Power of $x$ under $1-\cos x$:** $\dfrac{1-\cos x}{x}\to 0$, whereas $\dfrac{1-\cos x}{x^2}\to\dfrac{1}{2}$.
- **Radian mode:** $\sin x/x\to 1$ requires radians; calculator checks at $x=0.01$ fail in degrees.
- **$n\to 0$ versus $n\to\infty$ in $(1+1/n)^n$:** $n\to\infty$ gives $e$; $n\to 0^+$ gives $1$.[^3]
- **One-sided splits required:** Test left and right separately for $|x|/x$, $4^{1/x}$, $1/x$ at $0$, and $\tan x$ at $\pi/2$.
- **Hole versus vertical asymptote:** A denominator zero that cancels with the numerator makes a hole, not an asymptote.
- **Sign of $\sqrt{x^2}=|x|$ at $-\infty$:** Write $x=-\sqrt{x^2}$ for $x<0$; dropping the minus flips the sign.
- **Higher numerator degree at infinity:** Gives $\pm\infty$, never "undefined" or the leading-coefficient ratio.
- **$\cos(1/x)$ at $\infty$ versus $0$:** Limit is $1$ at $\infty$, but DNE at $0$ (oscillation).
- **IVT conditions:** Needs continuity on closed $[a,b]$ and proves existence only, not uniqueness.
- **Infinity is not a real number:** $\lim f=\infty$ describes unbounded growth; $\infty/\infty$ and $\infty-\infty$ remain indeterminate.

[^1]: The shorthand "$c/u\to\infty$ as $u\to 0$" gives magnitude only. Its sign depends on the sign of $c$ and the side of approach: $\lim_{x\to 0^+} 1/x=+\infty$ and $\lim_{x\to 0^-} 1/x=-\infty$. *(Capote & Mandawe p. 177)*

[^2]: DAY 10 Take-Home #34 prints $\lim (1+1/n)^n$ "as $n$ approaches $0$". As printed, $\lim_{n\to 0^+}(1+1/n)^n=1$ and the left-hand limit is undefined in the reals because $1+1/n<0$ near $0^-$. The standard limit defining $e$ is as $n\to\infty$; check the exam options when both $1$ and $e$ appear. *(DAY 10 Take-Home #34)*

[^3]: DAY 10 Take-Home #34 prints $\lim (1+1/n)^n$ "as $n$ approaches $0$". As printed, $\lim_{n\to 0^+}(1+1/n)^n=1$ and the left-hand limit is undefined in the reals because $1+1/n<0$ near $0^-$. The standard limit defining $e$ is as $n\to\infty$; check the exam options when both $1$ and $e$ appear. *(DAY 10 Take-Home #34)*
