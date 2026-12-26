---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-laplace-transforms
board-subject: MESL
tags:
  - differential-equations
  - laplace-transforms
  - reviewer
---

# Laplace Transforms - Reviewer

> [!abstract] What this lesson asks for
> - Forward transforms of polynomials, exponentials, sinusoids, hyperbolics, fractional powers, trig powers, and products with $e^{at}$ or $t^n$.
> - Piecewise inputs using unit step functions $u(t-a)$ and both shifting theorems.
> - Inverse transforms via partial fractions, Heaviside cover-up, completing the square, and $s$-plane pole stability.
> - Constant-coefficient IVPs (smooth, piecewise, or impulsive), coupled systems, and Volterra equations.
> - Periodic waveforms, transfer functions $\Phi(s) = Y(s)/F(s)$, convolution, and Initial/Final Value Theorems.

Full treatment, derivations, and every worked step: [[Laplace Transforms]].

## 1. Terms

- **Unilateral Laplace transform:** Integral $\mathcal{L}{f(t)} = F(s) = \int_0^\infty e^{-st}f(t),dt$ mapping $f(t)$ on $[0,\infty)$ into an algebraic function of $s$.
- **Piecewise continuous:** At most finitely many jump discontinuities on any finite interval $[0,b]$, with finite one-sided limits at each jump.
- **Exponential order:** $|f(t)| \le Me^{at}$ for all $t \ge T$ ($M>0$). Combined with piecewise continuity, it guarantees $F(s)$ exists for $s>a$ and $\lim_{s\to\infty}F(s)=0$.
- **Lerch's theorem:** Continuous functions on $[0,\infty)$ with the same transform are identical, giving a unique continuous inverse $\mathcal{L}^{-1}{F(s)}$.
- **Unit step (Heaviside) function $u(t-a)$:** Equals $0$ for $0 \le t < a$ and $1$ for $t \ge a$; the window $u(t-a)-u(t-b)$ equals $1$ on $[a,b)$ and $0$ elsewhere.
- **Poles of $F(s)$:** Roots of $D(s)=0$. Poles with $\operatorname{Re}(s)<0$ decay, poles on $\operatorname{Re}(s)=0$ oscillate, and poles with $\operatorname{Re}(s)>0$ grow.
- **System transfer function $\Phi(s)$:** Ratio $Y(s)/F(s)$ for an initially quiescent LTI system (zero ICs); depends only on internal parameters ($m,\gamma,k$ or $R,L,C$).
- **Convolution $(f_g)(t)$:** Integral $\int_0^t f(t-\tau)g(\tau),d\tau$, matching $F(s)G(s)$ in the $s$-domain; commutative, associative, and distributive.
- **Dirac delta $\delta(t-t_0)$ and impulse response $h(t)$:** Unit-area impulse at $t_0 \ge 0$ with sifting property $\int_0^\infty f(t)\delta(t-t_0),dt = f(t_0)$. Its zero-state output is $h(t)=\mathcal{L}^{-1}{\Phi(s)}$, and any zero-state response is $y(t)=(h_f)(t)$.

![[lt-01-transform-workflow.webp|420]]
*Two-domain IVP workflow and exponential-order bounds. Kohler & Johnson Sec. 5.1, pp. 318-324.*

## 2. Formulas

### Standard transform pairs ($t \ge 0$)

| $f(t)$ | $F(s)$ | Domain |
| :---- | :---- | :---- |
| $1$ (or $u(t)$) | $\dfrac{1}{s}$ | $s>0$ |
| $t^n$ ($n=0,1,2,\dots$) | $\dfrac{n!}{s^{n+1}}$ | $s>0$ |
| $t^p$ ($p>-1$) | $\dfrac{\Gamma(p+1)}{s^{p+1}}$ | $s>0$ |
| $e^{at}$ | $\dfrac{1}{s-a}$ | $s>a$ |
| $t^n e^{at}$ | $\dfrac{n!}{(s-a)^{n+1}}$ | $s>a$ |
| $\sin\omega t,\ \cos\omega t$ | $\dfrac{\omega}{s^2+\omega^2},\ \dfrac{s}{s^2+\omega^2}$ | $s>0$ |
| $\sinh at,\ \cosh at$ | $\dfrac{a}{s^2-a^2},\ \dfrac{s}{s^2-a^2}$ | $s>\lvert a\rvert$ |
| $e^{at}\sin\omega t,\ e^{at}\cos\omega t$ | $\dfrac{\omega}{(s-a)^2+\omega^2},\ \dfrac{s-a}{(s-a)^2+\omega^2}$ | $s>a$ |
| $t\sin\omega t,\ t\cos\omega t$ | $\dfrac{2\omega s}{(s^2+\omega^2)^2},\ \dfrac{s^2-\omega^2}{(s^2+\omega^2)^2}$ | $s>0$ |
| $u(t-a)$ ($a\ge 0$) | $\dfrac{e^{-as}}{s}$ | $s>0$ |
| $\delta(t-t_0)$ ($t_0\ge 0$) | $e^{-st_0}$ ($\mathcal{L}{\delta(t)}=1$) | all $s$ |

Half-integer powers use $\Gamma(1/2)=\sqrt{\pi}$ and $\Gamma(z+1)=z\Gamma(z)$.

> [!tip] Quick fact Circular functions use $s^2+\omega^2$; hyperbolic functions use $s^2-a^2$. Cosine puts $s$ in the numerator and sine puts the frequency constant in the numerator.

### Operational theorems

- **Linearity:** $\mathcal{L}{c_1 f_1 + c_2 f_2} = c_1 F_1(s) + c_2 F_2(s)$
- **First shifting ($s$-shift):** $\mathcal{L}{e^{at}f(t)} = F(s-a)$
- **Second shifting ($t$-shift):** $\mathcal{L}{f(t-a)u(t-a)} = e^{-as}F(s)$, and $\mathcal{L}{g(t)u(t-a)} = e^{-as}\mathcal{L}{g(t+a)}$
- **Time scaling ($c>0$):** $\mathcal{L}{f(ct)} = \dfrac{1}{c}F(s/c)$

![[lt-02-step-and-window-functions.webp|420]]
*Unit step $u(t-2)$, window $u(t-2)-u(t-5)$, and delayed signals. Kohler & Johnson Sec. 5.2, pp. 329-333.*

- **Derivatives and time integral:** $$\mathcal{L}{y'} = sY-y(0), \qquad \mathcal{L}{y''} = s^2 Y - sy(0) - y'(0), \qquad \mathcal{L}!\left{\int_0^t f(\tau),d\tau\right} = \frac{F(s)}{s}$$
- **Multiplication by $t^n$ and division by $t$:** $$\mathcal{L}{t^n f(t)} = (-1)^n F^{(n)}(s), \qquad \mathcal{L}!\left{\frac{f(t)}{t}\right} = \int_s^\infty F(\sigma),d\sigma$$
- **Initial and Final Value Theorems:** $$f(0^+) = \lim_{s\to\infty} sF(s)\ (\text{strictly proper }F), \qquad \lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)\ (\text{poles of }sF(s)\text{ in }\operatorname{Re}(s)<0)$$

### Partial fractions, poles, periodic waves, and convolution

| Denominator factor | Partial fraction template | Time mode |
| :---- | :---- | :---- |
| $(s-a)$ | $\dfrac{A}{s-a}$ | $Ae^{at}$ |
| $(s-a)^m$ | $\sum_{k=1}^m \dfrac{A_k}{(s-a)^k}$ | $\sum_{k=1}^m \dfrac{A_k}{(k-1)!}t^{k-1}e^{at}$ |
| $(s-\alpha)^2+\omega^2$ | $\dfrac{B(s-\alpha)+C\omega}{(s-\alpha)^2+\omega^2}$ | $e^{\alpha t}(B\cos\omega t+C\sin\omega t)$ |

Heaviside cover-up for a simple root: $A = \lim_{s\to a}(s-a)F(s)$. For $s^2+ps+q$ ($p^2-4q<0$), set $\alpha=-p/2$, $\omega=\sqrt{q-p^2/4}$, and $Bs+C = B(s-\alpha)+(C+B\alpha)$.

![[lt-03-pole-locations-time-response.webp|420]]
*Complex $s$-plane poles and matching time-domain modes. Kohler & Johnson Sec. 5.3.*

- **Periodic function ($f(t+T)=f(t)$):** $\mathcal{L}{f(t)} = \dfrac{1}{1-e^{-sT}}\displaystyle\int_0^T e^{-st}f(t),dt$ ($s>0$)
- **Transfer function ($my''+\gamma y'+ky=f(t)$, zero ICs):** $\Phi(s) = \dfrac{Y(s)}{F(s)} = \dfrac{1}{ms^2+\gamma s+k}$

![[lt-05-periodic-waveforms-and-transfer.webp|420]]
*Square wave of period $T$ and black-box responses. Kohler & Johnson Sec. 5.4, pp. 351-355.*

- **Convolution Theorem:** $\mathcal{L}{f_g} = F(s)G(s)$
- **Impulse velocity jump:** $my''+\gamma y'+ky = F_0\delta(t-t_0)$ keeps $y(t)$ continuous and adds $\Delta y' = F_0/m$ at $t_0$.

![[lt-06-impulse-pulse-limit.webp|420]]
*Unit-area pulses $p_\varepsilon(t)$ approaching $\delta(t)$ and delayed impulse response. Kohler & Johnson Sec. 5.7, pp. 377-382.*

## 3. Worked answers

### 1. Forward transforms (trig identity, $s$-shift, Gamma)

Find $\mathcal{L}{4\cos^2 3t}$, $\mathcal{L}{e^{2t}t^4}$, and $\mathcal{L}{t^{1/2}}$.

$$4\cos^2 3t = 2 + 2\cos 6t \implies \mathcal{L}{4\cos^2 3t} = \frac{2}{s} + \frac{2s}{s^2+36} = \boxed{\frac{4s^2+72}{s(s^2+36)}}$$ $$\mathcal{L}{e^{2t}t^4} = \left.\frac{4!}{s^5}\right|_{s\to s-2} = \boxed{\frac{24}{(s-2)^5}} \quad (s>2)$$ $$\mathcal{L}{t^{1/2}} = \frac{\Gamma(3/2)}{s^{3/2}} = \boxed{\frac{\sqrt{\pi}}{2s^{3/2}}} \quad (s>0)$$

### 2. Windowed function and multiplication by $t^n$

Find $\mathcal{L}{t^2[u(t-2)-u(t-5)]}$ and $\mathcal{L}{t^2\sin 2t}$.

$$\mathcal{L}{t^2 u(t-2) - t^2 u(t-5)} = e^{-2s}\mathcal{L}{(t+2)^2} - e^{-5s}\mathcal{L}{(t+5)^2}$$ $$= \boxed{e^{-2s}!\left(\frac{2}{s^3}+\frac{4}{s^2}+\frac{4}{s}\right) - e^{-5s}!\left(\frac{2}{s^3}+\frac{10}{s^2}+\frac{25}{s}\right)}$$ $$F(s) = \frac{2}{s^2+4}, \quad F'(s) = \frac{-4s}{(s^2+4)^2}, \quad \mathcal{L}{t^2\sin 2t} = (-1)^2 F''(s) = \boxed{\frac{12s^2-16}{(s^2+4)^3}}$$

### 3. Inverse transform (repeated linear root and shifted quadratic)

Find $\mathcal{L}^{-1}{F(s)}$ for $F(s) = \dfrac{s^2+s-1}{(s^2+4s+4)(s^2+2s+5)}$.

$$F(s) = \frac{s^2+s-1}{(s+2)^2[(s+1)^2+4]} = \frac{A_2}{(s+2)^2} + \frac{A_1}{s+2} + \frac{Bs+C}{(s+1)^2+4}$$ $$A_2 = \left.\frac{s^2+s-1}{s^2+2s+5}\right|_{s=-2} = \frac{1}{5}, \qquad A_1 = \left.\frac{d}{ds}!\left(\frac{s^2+s-1}{s^2+2s+5}\right)\right|_{s=-2} = -\frac{13}{25}$$ $$s=0 \implies C = \frac{4}{5}; \qquad s^3\text{ coeff} \implies B = -A_1 = \frac{13}{25}$$ $$\frac{\frac{13}{25}s+\frac{4}{5}}{(s+1)^2+4} = \frac{13}{25}\frac{s+1}{(s+1)^2+2^2} + \frac{7}{50}\frac{2}{(s+1)^2+2^2}$$ $$f(t) = \boxed{\frac{1}{5}te^{-2t} - \frac{13}{25}e^{-2t} + \frac{13}{25}e^{-t}\cos 2t + \frac{7}{50}e^{-t}\sin 2t} \quad (t\ge 0)$$

### 4. Second-order IVP and piecewise-forced IVP

Solve (a) $y''+4y = 4t+8$, $y(0)=4$, $y'(0)=-1$; (b) $y'-3y = 6u(t-2)$, $y(0)=1$.

**(a)** $(s^2 Y - 4s + 1) + 4Y = \dfrac{4}{s^2} + \dfrac{8}{s}$ $$Y(s) = \frac{4s-1}{s^2+4} + \left(\frac{2}{s}-\frac{2s}{s^2+4}\right) + \left(\frac{1}{s^2}-\frac{1}{s^2+4}\right) = \frac{2s}{s^2+4} - \frac{2}{s^2+4} + \frac{2}{s} + \frac{1}{s^2}$$ $$y(t) = \boxed{t + 2 + 2\cos 2t - \sin 2t} \quad (t\ge 0)$$

**(b)** $(sY-1) - 3Y = \dfrac{6e^{-2s}}{s} \implies Y(s) = \dfrac{1}{s-3} + e^{-2s}!\left(\dfrac{2}{s-3}-\dfrac{2}{s}\right)$ $$y(t) = \boxed{e^{3t} + 2\left[e^{3(t-2)}-1\right]u(t-2)} \quad (t\ge 0)$$

### 5. Periodic square wave and black-box transfer function

(a) Period-$T$ square wave ($1$ on $[0,T/2]$, $0$ on $(T/2,T)$). (b) Initially quiescent $my''+\gamma y'+ky=f(t)$[^1] gives $y(t)=-\frac{1}{2}e^{-t}\cos t-\frac{1}{2}e^{-t}\sin t+\frac{1}{2}$ for $f(t)=u(t)$. Find $m,\gamma,k$ and $\tilde{y}(t)$ for $\tilde{f}(t)=e^{-2t}$.

**(a)** $\mathcal{L}{f(t)} = \dfrac{1}{1-e^{-sT}}\displaystyle\int_0^{T/2} e^{-st},dt = \dfrac{1-e^{-sT/2}}{s(1-e^{-sT/2})(1+e^{-sT/2})} = \boxed{\dfrac{1}{s(1+e^{-sT/2})}}$

**(b)** $F(s)=\dfrac{1}{s}$, $\quad Y(s) = \dfrac{1}{s(s^2+2s+2)} \implies \Phi(s) = \dfrac{1}{s^2+2s+2} \implies \boxed{m=1,\ \gamma=2,\ k=2}$ $$\tilde{Y}(s) = \frac{1}{(s^2+2s+2)(s+2)} = \frac{1}{2}\frac{1}{s+2} - \frac{1}{2}\frac{s+1}{(s+1)^2+1} + \frac{1}{2}\frac{1}{(s+1)^2+1}$$ $$\tilde{y}(t) = \boxed{\frac{1}{2}e^{-2t} - \frac{1}{2}e^{-t}\cos t + \frac{1}{2}e^{-t}\sin t} \quad (t\ge 0)$$

### 6. Convolution, delayed impulse, and IVT/FVT

(a) Invert $\dfrac{1}{s^2(s+1)}$ by convolution. (b) Solve $y''+2y'+5y=2\delta(t-\pi)$, $y(0)=y'(0)=0$. (c) Find $f(0^+)$ and $f(\infty)$ for $F(s)=\dfrac{3s+10}{s(s^2+4s+5)}$.

**(a)** $\displaystyle\int_0^t (t-\tau)e^{-\tau},d\tau = t(1-e^{-t}) - (1-te^{-t}-e^{-t}) = \boxed{t - 1 + e^{-t}}$

**(b)** $[(s+1)^2+2^2]Y(s) = 2e^{-\pi s} \implies y(t) = \boxed{e^{-(t-\pi)}\sin[2(t-\pi)],u(t-\pi)}$

**(c)** $sF(s)=\dfrac{3s+10}{s^2+4s+5}$; poles $s=-2\pm j$ ($\operatorname{Re}(s)<0$, FVT valid). $$f(0^+) = \lim_{s\to\infty}\frac{3s+10}{s^2+4s+5} = \boxed{0}, \qquad \lim_{t\to\infty} f(t) = \lim_{s\to 0}\frac{3s+10}{s^2+4s+5} = \boxed{2}$$

## 4. Traps

- **Product fallacy:** $\mathcal{L}{f(t)g(t)} \ne F(s)G(s)$. Reduce trig powers to sums first, or use $s$-shifting for $e^{at}$ and $s$-differentiation for $t^n$.
- **Sign flip in $e^{at}$:** $\mathcal{L}{e^{-6t}} = 1/(s+6)$, not $1/(s-6)$.
- **Unshifted factor with $u(t-a)$:** $\mathcal{L}{t^2 u(t-2)} = e^{-2s}\mathcal{L}{(t+2)^2}$, not $e^{-2s}(2/s^3)$.
- **Partial shift on inversion:** Replace every $t$ in $f(t)$ with $(t-a)$: $\mathcal{L}^{-1}{e^{-2s}/(s-3)} = e^{3(t-2)}u(t-2)$.
- **Missing factorial or $\omega$:** $\mathcal{L}^{-1}{1/s^4} = t^3/6$ (not $t^3$), and $\mathcal{L}^{-1}{1/[(s+1)^2+9]} = \frac{1}{3}e^{-t}\sin 3t$.
- **Circular vs. hyperbolic signs:** $s^2+\omega^2$ gives $\sin/\cos$; $s^2-a^2$ gives $\sinh/\cosh$.
- **IC signs in $\mathcal{L}{y''}$:** Every IC term is negative: $s^2 Y - sy(0) - y'(0)$.
- **Repeated poles:** $(s+2)^3$ needs all three fractions $A_1/(s+2) + A_2/(s+2)^2 + A_3/(s+2)^3$.
- **Blind Final Value Theorem:** Check that every pole of $sF(s)$ has $\operatorname{Re}(s)<0$; imaginary-axis poles ($s=\pm 3j$) oscillate with no limit.
- **Non-zero initial time $t_0 \ne 0$:** Substitute $\tau = t - t_0$ before transforming.
- **Step vs. impulse symbols:** Kohler & Johnson write $h(t-\alpha)$ for the unit step; standard engineering texts use $u(t-a)$ for the step and reserve $h(t)$ for the impulse response.
- **Periodic denominator:** Keep $1-e^{-sT}$ with the full period $T$ even when $f(t)=0$ on part of $[0,T]$.

[^1]: Kohler & Johnson (Sec. 5.4, Example 3, p. 354) print $my''+\gamma y'+y=f(t)$ without $k$, even though the same example solves for $m,\gamma,k$ and obtains $k=2$. The corrected equation $my''+\gamma y'+ky=f(t)$ is used here.
