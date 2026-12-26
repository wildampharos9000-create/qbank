---
type: drill-set
generated: drill_to_md
drill: de-laplace-transforms
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Laplace Transforms"
companion: "[[Laplace Transforms - Reviewer]]"
tags:
  - drill
---
# Laplace Transforms - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Laplace Transforms - Reviewer]].

## Formulas from memory

> [!question]- LT1F1. Definition of the unilateral Laplace transform $\mathcal{L}\{f(t)\}$
> $$\mathcal{L}\{f(t)\} = F(s) = \int_0^{\infty} e^{-st} f(t)\,dt$$ for all $s$ where the improper integral converges.

> [!question]- LT1F2. Elementary transforms of $t^n$ ($n = 0,1,2,\dots$), $t^p$ ($p > -1$), and $e^{at}$
> $$\mathcal{L}\{t^n\} = \frac{n!}{s^{n+1}} \;(s>0), \qquad \mathcal{L}\{t^p\} = \frac{\Gamma(p+1)}{s^{p+1}} \;(s>0), \qquad \mathcal{L}\{e^{at}\} = \frac{1}{s-a} \;(s>a)$$

> [!question]- LT1F3. Transforms of circular ($\sin\omega t, \cos\omega t$) and hyperbolic ($\sinh at, \cosh at$) functions
> $$\mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^2+\omega^2}, \quad \mathcal{L}\{\cos\omega t\} = \frac{s}{s^2+\omega^2} \;(s>0)$$ $$\mathcal{L}\{\sinh at\} = \frac{a}{s^2-a^2}, \quad \mathcal{L}\{\cosh at\} = \frac{s}{s^2-a^2} \;(s>|a|)$$

> [!question]- LT1F4. First shifting theorem ($s$-shifting) in forward and inverse form
> $$\mathcal{L}\{e^{at} f(t)\} = F(s-a) \qquad \Longleftrightarrow \qquad \mathcal{L}^{-1}\{F(s-a)\} = e^{at} f(t)$$ For example, $\mathcal{L}\{e^{at}\sin\omega t\} = \dfrac{\omega}{(s-a)^2+\omega^2}$ and $\mathcal{L}\{e^{at}\cos\omega t\} = \dfrac{s-a}{(s-a)^2+\omega^2}$.

> [!question]- LT1F5. Second shifting theorem ($t$-shifting), both standard and alternative forward forms
> $$\mathcal{L}\{f(t-a)u(t-a)\} = e^{-as}F(s), \qquad \mathcal{L}\{g(t)u(t-a)\} = e^{-as}\mathcal{L}\{g(t+a)\}$$ Inverse form: $\mathcal{L}^{-1}\{e^{-as}F(s)\} = f(t-a)u(t-a)$ for $a > 0$.

> [!question]- LT1F6. Transforms of the first derivative $y'(t)$, second derivative $y''(t)$, and time integral $\int_0^t f(\tau)\,d\tau$
> $$\mathcal{L}\{y'\} = sY(s) - y(0), \qquad \mathcal{L}\{y''\} = s^2Y(s) - sy(0) - y'(0), \qquad \mathcal{L}\left\{\int_0^t f(\tau)\,d\tau\right\} = \frac{F(s)}{s}$$

> [!question]- LT1F7. Operational rules for multiplication by $t^n$ and division by $t$
> $$\mathcal{L}\{t^n f(t)\} = (-1)^n \frac{d^n}{ds^n}F(s), \qquad \mathcal{L}\left\{\frac{f(t)}{t}\right\} = \int_s^{\infty} F(\sigma)\,d\sigma$$ (provided $\lim_{t\to 0^+} f(t)/t$ is finite for division by $t$).

> [!question]- LT1F8. Initial Value Theorem (IVT) and Final Value Theorem (FVT)
> $$f(0^+) = \lim_{s\to\infty} sF(s) \quad (F(s)\text{ strictly proper}), \qquad \lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)$$ FVT is valid only when every pole of $sF(s)$ lies strictly in the open left half-plane ($\operatorname{Re}(s) < 0$).

> [!question]- LT1F9. Laplace transform of a periodic function $f(t)$ with period $T > 0$
> $$\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-sT}} \int_0^T e^{-st} f(t)\,dt, \quad s > 0$$

> [!question]- LT1F10. Convolution integral $(f * g)(t)$ and the Convolution Theorem
> $$(f * g)(t) = \int_0^t f(t-\tau) g(\tau)\,d\tau, \qquad \mathcal{L}\{(f * g)(t)\} = F(s)G(s)$$

> [!question]- LT1F11. Sifting property and Laplace transform of the Dirac delta function $\delta(t - t_0)$ ($t_0 \ge 0$)
> $$\int_0^{\infty} f(t)\,\delta(t-t_0)\,dt = f(t_0), \qquad \mathcal{L}\{\delta(t-t_0)\} = e^{-st_0}, \qquad \mathcal{L}\{\delta(t)\} = 1$$

> [!question]- LT1F12. System transfer function $\Phi(s)$ and impulse response $h(t)$ for $my'' + \gamma y' + ky = f(t)$
> $$\Phi(s) = \frac{Y(s)}{F(s)} = \frac{1}{ms^2 + \gamma s + k} \quad (\text{zero ICs}), \qquad h(t) = \mathcal{L}^{-1}\{\Phi(s)\}, \qquad y(t) = (h * f)(t)$$


## Problems with fresh numbers

### LT1P1

Consider the time-domain functions $p(t) = 3t^3 + 5t - 6$ and $q(t) = 10\cos^2(6t)$ for $t \ge 0$.

> [!question]- Part 1. Find $P(s) = \mathcal{L}\{p(t)\}$ and evaluate $P(4)$.
> **Hint**
>
> $\mathcal{L}\{t^n\} = n!/s^{n+1}$, so $P(s) = \dfrac{6a}{s^4} + \dfrac{b}{s^2} - \dfrac{c}{s}$.
>
> **Work**
>
> $P(4) = \dfrac{6(3)}{4^4} + \dfrac{5}{4^2} - \dfrac{6}{4} = -1.1172$
>
> **Answer:** $P(s_0) = -1.1172$

> [!question]- Part 2. Use the half-angle identity to find $Q(s) = \mathcal{L}\{q(t)\}$ and evaluate $Q(4)$.
> **Hint**
>
> $A\cos^2(\omega t) = \dfrac{A}{2}(1 + \cos 2\omega t)$, so $Q(s) = \dfrac{A}{2}\left(\dfrac{1}{s} + \dfrac{s}{s^2 + 4\omega^2}\right)$.
>
> **Work**
>
> $Q(4) = \dfrac{10}{2}\left(\dfrac{1}{4} + \dfrac{4}{4^2 + 4(6)^2}\right) = 1.3750$
>
> **Answer:** $Q(s_0) = 1.3750$

### LT1P2

Let $f(t) = e^{1t} t^4$ and $g(t) = \dfrac{\sin(4t)}{t}$ for $t > 0$.

> [!question]- Part 1. Using the first shifting theorem, find $F(s) = \mathcal{L}\{f(t)\}$ and evaluate $F(8)$.
> **Hint**
>
> $\mathcal{L}\{e^{at}t^4\} = \dfrac{4!}{(s-a)^5} = \dfrac{24}{(s-a)^5}$ for $s > a$.
>
> **Work**
>
> $F(8) = \dfrac{24}{(8 - 1)^5} = 0.00143$
>
> **Answer:** $F(s_0) = 0.001428$

> [!question]- Part 2. Using frequency integration (division by $t$), find $G(s) = \mathcal{L}\{g(t)\}$ and evaluate $G(8)$ in radians.
> **Hint**
>
> $\mathcal{L}\{\sin(\omega t)/t\} = \int_s^{\infty} \dfrac{\omega}{\sigma^2 + \omega^2}\,d\sigma = \arctan(\omega/s)$.
>
> **Work**
>
> $G(8) = \arctan\left(\dfrac{4}{8}\right) = 0.4636\text{ rad}$
>
> **Answer:** $G(s_0) = 0.4636$ rad

### LT1P3

Consider the Laplace transform $F(s) = \dfrac{s^2 + 6}{s^2(s^2 - 9)} = \dfrac{A}{s} + \dfrac{B}{s^2} + \dfrac{C}{s - 3} + \dfrac{D}{s + 3}$.

> [!question]- Part 1. Use Heaviside cover-up to find the partial-fraction constants $B$ and $C$.
> **Hint**
>
> $B = \left.\dfrac{s^2+k}{s^2-a^2}\right|_{s=0} = -\dfrac{k}{a^2}$ and $C = \left.\dfrac{s^2+k}{s^2(s+a)}\right|_{s=a} = \dfrac{a^2+k}{2a^3}$.
>
> **Work**
>
> $B = -\dfrac{6}{9} = -0.6667$, $C = \dfrac{9 + 6}{2(3)^3} = 0.2778$ (with $D = -C$ and $A = 0$)
>
> **Answer:** $B = -0.6667$; $C = 0.2778$

> [!question]- Part 2. Invert $F(s)$ to $f(t)$ and evaluate $f(1.25)$.
> **Hint**
>
> $f(t) = Bt + C e^{at} - C e^{-at}$.
>
> **Work**
>
> $f(1.25) = (-0.6667)(1.25) + (0.2778)\left(e^{3(1.25)} - e^{-3(1.25)}\right) = 10.9715$
>
> **Answer:** $f(t_1) = 10.9715$

### LT1P4

Find the inverse Laplace transform $f(t) = \mathcal{L}^{-1}\left\{\dfrac{5s + 2}{s^2 + 2s + 122}\right\}$ by completing the square into $e^{-\alpha t}(B\cos\omega t + K_{\sin}\sin\omega t)$.

> [!question]- Part 1. Determine the oscillation frequency $\omega$ and the sine coefficient $K_{\sin}$.
> **Hint**
>
> $s^2 + ps + q = (s+\alpha)^2 + \omega^2$ with $\alpha = p/2$ and $\omega = \sqrt{q - \alpha^2}$; rewrite $Bs + C = B(s+\alpha) + (C - B\alpha)$.
>
> **Work**
>
> $\alpha = 2/2 = 1$, $\omega = \sqrt{122 - 1^2} = 11$, and $K_{\sin} = \dfrac{2 - (5)(1)}{11} = -0.2727$
>
> **Answer:** $omega = 11.00$ rad/s; $K_sin = -0.2727$

> [!question]- Part 2. Evaluate $f(0.8)$ (angles in radians).
> **Hint**
>
> $f(t) = e^{-\alpha t}(B\cos\omega t + K_{\sin}\sin\omega t)$.
>
> **Work**
>
> $f(0.8) = e^{-(1)(0.8)}[5\cos(11\cdot0.8) + (-0.2727)\sin(11\cdot0.8)] = -1.8939$
>
> **Answer:** $f(t_1) = -1.8939$

### LT1P5

A signal has Laplace transform $F(s) = \dfrac{5s^2 + 9s + 8}{s(s^2 + 7s + 9)}$. Since $p > 0$ and $q > 0$, all poles of $sF(s)$ lie strictly in the open left half-plane.

> [!question]- Part 1. Use the Initial Value Theorem to find $f(0^+)$ and the Final Value Theorem to find $\lim_{t\to\infty} f(t)$.
> **Hint**
>
> $sF(s) = \dfrac{As^2 + Bs + C}{s^2 + ps + q}$; take $s \to \infty$ for $f(0^+)$ and $s \to 0$ for $f(\infty)$.
>
> **Work**
>
> $f(0^+) = \lim_{s\to\infty} sF(s) = 5$, and $\lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s) = \dfrac{8}{9} = 0.8889$
>
> **Answer:** $f(0+) = 5.000$; $f(inf) = 0.8889$

### LT1P6

Solve the piecewise-forced first-order IVP $y' + 3y = 4u(t - 1.5)$ with initial condition $y(0) = 1$.

> [!question]- Part 1. Find $y(1.5)$ at the switching instant (confirming continuity).
> **Hint**
>
> For $0 \le t \le t_0$, $u(t-t_0)$ has not added any forced response yet, so $y(t_0) = y_0 e^{-a t_0}$.
>
> **Work**
>
> $y(1.5) = 1 e^{-(3)(1.5)} = 0.0111$
>
> **Answer:** $y(t_0) = 0.01111$

> [!question]- Part 2. Find $y(2.5)$ after the step input has been active for $1.0\text{ s}$.
> **Hint**
>
> $y(t) = y_0 e^{-at} + \dfrac{K}{a}\left[1 - e^{-a(t-t_0)}\right]u(t-t_0)$.
>
> **Work**
>
> $y(2.5) = 1 e^{-(3)(2.5)} + \dfrac{4}{3}\left(1 - e^{-(3)(1.0)}\right) = 1.2675$
>
> **Answer:** $y(t_2) = 1.2675$

### LT1P7

A body of mass $m = 2\text{ kg}$ starts with initial velocity $v(0) = 12\text{ m/s}$ against linear drag $k = 4.5\text{ N}\cdot\text{s/m}$. At $t_0 = 1.0\text{ s}$, an impulsive blow $F_0\delta(t - t_0)$ with $F_0 = 45\text{ N}\cdot\text{s}$ strikes it in the direction of motion ($m v' + k v = F_0\delta(t - t_0)$).

> [!question]- Part 1. Find the instantaneous velocity jump $\Delta v = v(t_0^+) - v(t_0^-)$ in m/s.
> **Hint**
>
> From $V(s) = \dfrac{v_0}{s+k/m} + \dfrac{F_0}{m}\dfrac{e^{-st_0} }{s+k/m}$, the impulse injects $\Delta v = F_0/m$.
>
> **Work**
>
> $\Delta v = \dfrac{45}{2} = 22.500\text{ m/s}$
>
> **Answer:** $Delta v = 22.500$ m/s

> [!question]- Part 2. Find the velocity $v(1.5)$ in m/s.
> **Hint**
>
> $v(t) = v_0 e^{-(k/m)t} + \dfrac{F_0}{m} e^{-(k/m)(t-t_0)} u(t-t_0)$.
>
> **Work**
>
> $v(1.5) = 12 e^{-(4.5/2)(1.5)} + (22.500) e^{-(4.5/2)(0.5)} = 7.715\text{ m/s}$
>
> **Answer:** $v(t_1) = 7.715$ m/s

### LT1P8

Part 1 uses a periodic square wave of period $T = 6\text{ s}$ with $f(t) = 5$ on $0 \le t \le T/2$ and $f(t) = 0$ on $T/2 < t < T$. Part 2 uses an initially quiescent spring-mass-dashpot $my'' + \gamma y' + 10y = 10u(t)$ with positive $m, \gamma$.

> [!question]- Part 1. Evaluate the square-wave Laplace transform $F(s) = \mathcal{L}\{f(t)\}$ at $s = 3$.
> **Hint**
>
> $F(s) = \dfrac{A}{s(1 + e^{-sT/2})}$ after canceling $(1 - e^{-sT/2})$ from $1 - e^{-sT}$.
>
> **Work**
>
> $F(3) = \dfrac{5}{3(1 + e^{-(3)(6)/2})} = 1.6665$
>
> **Answer:** $F(s_0) = 1.6665$

> [!question]- Part 2. Using the transfer function $\Phi(s) = 1/(ms^2 + \gamma s + k)$, find the steady-state displacement $y_{\infty}$ of the damped spring-mass system.
> **Hint**
>
> For a step force $F_0 u(t)$ into a stable system, $y_{\infty} = F_0\Phi(0) = F_0/k$.
>
> **Work**
>
> $y_{\infty} = \dfrac{10}{10} = 1.000$
>
> **Answer:** $y_inf = 1.000$


## Terms

> [!question]- LT1T1. Unilateral Laplace transform
> An integral operator $\mathcal{L}\{f(t)\} = \int_0^{\infty} e^{-st} f(t)\,dt$ that maps a time-domain function on $[0,\infty)$ into an algebraic function $F(s)$ of the transform variable $s$.

> [!question]- LT1T2. Piecewise continuous function on $[0,\infty)$
> A function with at most finitely many discontinuities on every finite subinterval $[0,b]$, where both one-sided limits exist and are finite at each jump (no vertical asymptotes).

> [!question]- LT1T3. Function of exponential order
> A function $f(t)$ satisfying $|f(t)| \le Me^{at}$ for all $t \ge T$ for some constants $M > 0$, $a$, and $T \ge 0$, ensuring $e^{-st}$ dominates it for $s > a$.

> [!question]- LT1T4. Lerch's theorem
> The uniqueness theorem stating that if two continuous functions on $[0,\infty)$ have the same Laplace transform, they are identical everywhere on $[0,\infty)$.

> [!question]- LT1T5. Unit step (Heaviside) function $u(t - a)$ and rectangular window
> $u(t-a)$ equals $0$ for $0 \le t < a$ and $1$ for $t \ge a$. The difference $u(t-a) - u(t-b)$ creates a rectangular window equal to $1$ on $[a,b)$ and $0$ elsewhere.

> [!question]- LT1T6. Poles of $F(s)$
> The roots of the denominator $D(s) = 0$ of a rational transform $F(s) = N(s)/D(s)$, whose locations in the complex $s$-plane determine whether time-domain modes decay, oscillate, or grow.

> [!question]- LT1T7. Zero-input response vs. zero-state response
> In $Y(s) = \dfrac{(as+b)y_0 + ay_1}{as^2+bs+c} + \dfrac{G(s)}{as^2+bs+c}$, the zero-input response is driven solely by initial conditions ($g=0$), while the zero-state response is driven solely by external forcing ($y_0 = y_1 = 0$).

> [!question]- LT1T8. System transfer function $\Phi(s)$
> The ratio $\Phi(s) = Y(s)/F(s)$ of output transform to input transform for an initially quiescent (zero-IC) LTI system; it depends only on internal physical parameters ($m,\gamma,k$ or $R,L,C$).

> [!question]- LT1T9. Convolution $(f * g)(t)$
> The time-domain integral $\int_0^t f(t-\tau)g(\tau)\,d\tau$ whose Laplace transform equals the product $F(s)G(s)$; it is commutative, associative, and distributive.

> [!question]- LT1T10. Dirac delta function $\delta(t - t_0)$ and impulse response $h(t)$
> $\delta(t-t_0)$ is the unit-area impulse limit at $t_0 \ge 0$ defined by $\int_0^{\infty} f(t)\delta(t-t_0)\,dt = f(t_0)$. The impulse response $h(t) = \mathcal{L}^{-1}\{\Phi(s)\}$ is the system's zero-state output to $\delta(t)$.


## Theory check

> [!question]- LT1C1. Why does $f(t) = t^{-1/2}$ have a Laplace transform even though it blows up at $t = 0$, while $e^{t^2}$ does not?
> Piecewise continuity and exponential order are sufficient, not necessary. The singularity of $t^{-1/2}$ at $t=0$ is integrable ($\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$), whereas $e^{t^2}$ outgrows $Me^{at}$ for every real $a$ so the integral diverges for all $s$.

> [!question]- LT1C2. What necessary condition must $F(s)$ satisfy as $s \to \infty$ to represent an ordinary piecewise-continuous, exponentially bounded function?
> $\lim_{s\to\infty} F(s) = 0$, so a rational transform $N(s)/D(s)$ must be strictly proper ($\deg N < \deg D$). A constant like $F(s) = 1$ corresponds instead to a generalized function ($\delta(t)$).

> [!question]- LT1C3. How do the two shifting theorems differ in what they shift and what exponential appears?
> First shifting multiplies $f(t)$ by $e^{at}$ in time to shift $s \to s-a$ in frequency ($F(s-a)$). Second shifting delays $f(t-a)u(t-a)$ in time to multiply $F(s)$ by $e^{-as}$ in frequency.

> [!question]- LT1C4. Why does the Final Value Theorem fail for $F(s) = \dfrac{5}{s(s^2 + 9)}$ even though $\lim_{s\to 0} sF(s) = 5/9$ is finite?
> $sF(s) = 5/(s^2+9)$ has poles at $s = \pm 3j$ on the imaginary axis ($\operatorname{Re}(s) = 0$), violating the strict left-half-plane condition. The true signal $f(t) = \frac{5}{9}(1 - \cos 3t)$ oscillates forever and has no limit.

> [!question]- LT1C5. How do the $s$-plane pole locations of $F(s)$ dictate the qualitative time-domain behavior of $f(t)$?
> Poles in the open left half-plane ($\operatorname{Re}(s) < 0$) decay to zero, simple poles on the imaginary axis ($\operatorname{Re}(s) = 0$) sustain constant-amplitude oscillation, and poles in the right half-plane ($\operatorname{Re}(s) > 0$) grow without bound.

> [!question]- LT1C6. How do you solve a constant-coefficient IVP via Laplace transforms when the initial conditions are given at $t_0 \ne 0$?
> Shift the independent variable to $\tau = t - t_0$ and define $w(\tau) = y(\tau + t_0)$ so $w(0) = y(t_0)$ and $w'(0) = y'(t_0)$. Solve for $w(\tau)$ via Laplace transforms, then substitute $\tau = t - t_0$ back.

> [!question]- LT1C7. In a Volterra integro-differential equation like $L i' + R i + \frac{1}{C}\int_0^t i(\tau)\,d\tau = v(t)$, why is Laplace transformation better than differentiating the equation first?
> Transforming directly replaces $\int_0^t i(\tau)\,d\tau$ with $I(s)/s$ without differentiating $v(t)$, which stays valid even when $v(t)$ has jump discontinuities or switches.

> [!question]- LT1C8. Physically, what happens to the displacement $y(t)$ and velocity $y'(t)$ of $my'' + \gamma y' + ky = F_0\delta(t - t_0)$ at the instant of impact $t = t_0$?
> Displacement $y(t)$ remains continuous across $t = t_0$, while velocity undergoes an instantaneous jump $\Delta y' = y'(t_0^+) - y'(t_0^-) = F_0/m$, matching the impulse-momentum relation $m\Delta v = F_0$.
