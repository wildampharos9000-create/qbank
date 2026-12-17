---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Fractional calculus & viscoelasticity"
subtopic: ["Fractional integration & differentiation", "Mittag-Leffler functions & viscoelastic models"]
board-subject: MESL
status: unread
sources:
  - "Podlubny, I., Fractional Differential Equations (Academic Press, 1999), Ch. 1, 2, 4, 10"
  - "Mainardi, F., Fractional Calculus and Waves in Linear Viscoelasticity (Imperial College Press, 2010; 2nd ed. World Scientific, 2022), Ch. 1, 2, 3"
  - "Oldham, K. B. & Spanier, J., The Fractional Calculus (Academic Press, 1974), Ch. 3, 4, 5"
  - "Bagley, R. L. & Torvik, P. J., A Theoretical Basis for the Application of Fractional Calculus to Viscoelasticity, Journal of Rheology 27(3), 201-210 (1983)"
  - "Diethelm, K., The Analysis of Fractional Differential Equations (Springer, 2010), Ch. 2, 3, 4"
tags:
  - Fractional-calculus
  - Viscoelasticity
  - Riemann-Liouville
  - Caputo-derivative
  - Mittag-Leffler-function
  - Optional-enrichment
needs:
  - "[[Techniques of Integration]]"
  - "[[Sequences and Infinite Series]]"
---

# Fractional Calculus and Memory-Dependent Viscoelastic Models (optional)

> [!abstract] Overview
> - **Optional enrichment scope:** This pack extends integral calculus and infinite series beyond the core Philippine ME board curriculum to non-integer order operators and hereditary material mechanics.
> - **Section 1 (Repeated integration and the Riemann-Liouville fractional integral):** Derives Cauchy's repeated-integration formula, generalizes $(n-1)!$ to $\Gamma(\alpha)$, proves the semigroup property via the Beta-Gamma identity, and interprets the power-law memory kernel.
> - **Section 2 (Fractional derivatives):** Defines and contrasts the Riemann-Liouville, Caputo, and Grunwald-Letnikov fractional derivatives, derives the Caputo-RL bridge formula, and evaluates fractional derivatives of constants and power functions.
> - **Section 3 (Mittag-Leffler functions and fractional relaxation):** Extends the exponential Maclaurin series to $E_{\alpha,\beta}(z)$, applies Laplace transforms to Caputo fractional differential equations, and contrasts algebraic heavy-tail decay against classical exponential decay.
> - **Section 4 (Scott Blair spring-pot and fractional viscoelasticity):** Introduces Boltzmann superposition, the spring-pot constitutive law $\sigma = c_\alpha \, {}_0^{\text{C}}D_t^\alpha \varepsilon$, and the Fractional Maxwell, Fractional Kelvin-Voigt, and Fractional Zener models for creep and stress relaxation.
> - **Section 5 (Frequency-domain viscoelasticity and engineering damping):** Derives complex moduli $E^*(i\omega) = E'(\omega) + iE''(\omega)$, explains frequency-independent hysteretic damping, and computes cyclic energy dissipation in elastomeric mounts.
> - **Worked examples and review tools:** Eight multi-part worked examples, six folded self-checks, a 3-Minute Solving Guide, Appendix A (formula sheet), Appendix B (common traps), and Appendix C (source and figure index).

**Sources.** Podlubny, *Fractional Differential Equations* (Academic Press, 1999; cited as *Podlubny 1999*); Mainardi, *Fractional Calculus and Waves in Linear Viscoelasticity* (Imperial College Press, 2010; 2nd ed. 2022; cited as *Mainardi 2010*); Oldham and Spanier, *The Fractional Calculus* (Academic Press, 1974; cited as *Oldham & Spanier 1974*); Bagley and Torvik, *Journal of Rheology* 27(3), pp. 201-210 (1983; cited as *Bagley & Torvik 1983*); Diethelm, *The Analysis of Fractional Differential Equations* (Springer, 2010; cited as *Diethelm 2010*).

**How to read this pack.** Sections 1 through 3 build the mathematical operators using improper integrals, the Gamma and Beta functions, and power series. Sections 4 and 5 apply those operators to real polymers and vibration isolators whose stress depends on past loading history. Use the Solving Guide and Appendix A as compact calculation references.

**Assumed background.** Integration by parts, Type 1 and Type 2 improper integrals, and the Gamma and Beta function identities from [[Techniques of Integration]]; convergence tests, power series, the Ratio Test, and the Binomial Series from [[Sequences and Infinite Series]].

---

## 1. From repeated integration to fractional integrals

### 1.1 Why non-local operators arise in mechanics

An ordinary integer-order derivative $f'(t)$ is a **local operator**: its value at time $t$ depends only on the behavior of $f$ in an arbitrarily small neighborhood of $t$. That local description fits an ideal Hookean spring ($\sigma(t) = E\varepsilon(t)$) and an ideal Newtonian fluid ($\sigma(t) = \eta \dot{\varepsilon}(t)$), because neither stores a memory of how fast or how long it was deformed earlier.

Real polymers and elastomeric engine mounts behave differently. When a rubber isolator is compressed and held at fixed strain, its internal polymer chains slowly disentangle and slide past one another. The stress at time $t$ depends on the entire strain history from the start of loading ($\tau = 0$) up to the present ($\tau = t$), with recent deformations weighted more heavily than distant ones. A **convolution integral** over $[0, t]$ captures that fading memory naturally, and fractional calculus builds those memory integrals directly from repeated integration *(Mainardi 2010, Ch. 1; Podlubny 1999, Ch. 2)*.

### 1.2 Cauchy's formula for repeated integration

Define the first-order integral operator anchored at $t = 0$ by:
$$I^1 f(t) = \int_0^t f(\tau)\,d\tau$$

Applying the operator twice produces a double integral over the triangular domain $0 \le \tau \le s \le t$:
$$I^2 f(t) = \int_0^t \left(\int_0^s f(\tau)\,d\tau\right) ds$$

Reversing the order of integration (or applying integration by parts from [[Techniques of Integration]] with $u = \int_0^s f(\tau)\,d\tau$ and $dv = ds$) reduces the iterated integral to a single convolution integral:
$$I^2 f(t) = \int_0^t \left(\int_\tau^t ds\right) f(\tau)\,d\tau = \int_0^t (t - \tau) f(\tau)\,d\tau$$

Repeating the step $n$ times by induction yields **Cauchy's formula for repeated integration** *(Podlubny 1999, Section 2.3.1; Diethelm 2010, Lemma 2.1)*:

> [!info] Cauchy's formula for repeated integration
> For any positive integer $n \ge 1$ and integrable function $f$ on $[0, t]$, the $n$-fold repeated integral anchored at $a = 0$ reduces to a single integral:
> $$I^n f(t) = \frac{1}{(n - 1)!} \int_0^t (t - \tau)^{n - 1} f(\tau)\,d\tau$$
>
> *(Podlubny 1999, Section 2.3.1)*

### 1.3 The Riemann-Liouville fractional integral

In Cauchy's formula, the integer $n$ appears in only two places: the factorial $(n - 1)!$ and the exponent $n - 1$. From [[Techniques of Integration]] (Section 5.3), the Gamma function satisfies $\Gamma(n) = (n - 1)!$ for every positive integer $n$ and remains well-defined for all real $\alpha > 0$. Replacing $n$ with any positive real order $\alpha > 0$ defines the **Riemann-Liouville (RL) fractional integral** *(Oldham & Spanier 1974, Ch. 3; Podlubny 1999, Section 2.3.2)*:

> [!info] Riemann-Liouville fractional integral
> For real order $\alpha > 0$ and lower terminal $a$ (typically $a = 0$ in causal physical systems):
> $${}_a I_t^{\alpha} f(t) = \frac{1}{\Gamma(\alpha)} \int_a^t (t - \tau)^{\alpha - 1} f(\tau)\,d\tau$$
>
> The weighting factor $K_\alpha(t - \tau) = \dfrac{(t - \tau)^{\alpha - 1}}{\Gamma(\alpha)}$ is the **power-law memory kernel**. When $\alpha = 0$, ${}_a I_t^{0} f(t) = f(t)$ by definition.
>
> *(Podlubny 1999, Section 2.3.2; Mainardi 2010, Appendix A)*

When $0 < \alpha < 1$, the exponent $\alpha - 1$ is negative, so $K_\alpha(t - \tau)$ diverges as $\tau \to t^-$. This makes ${}_0 I_t^\alpha f(t)$ a **Type 2 improper integral** ([[Techniques of Integration]], Section 5.1). Because $\alpha - 1 > -1$, the singularity is weak and integrable whenever $f$ is bounded on $[0, t]$. Physically, the singularity assigns the highest weight to the most recent instants $\tau \approx t$, while the power-law tail $(t - \tau)^{\alpha - 1}$ decays much more slowly than an exponential kernel $e^{-(t-\tau)}$.

![[fc-01-memory-kernel.webp|560]]
*Power-law memory kernel $K_\alpha(u) = u^{\alpha-1}/\Gamma(\alpha)$ compared with an exponential kernel $e^{-u}$ on linear (a) and log-log (b) axes. Computed directly from the Riemann-Liouville definition.*

> [!tip] Quick fact: Core identities for the RL fractional integral
> 1. **Power rule ($\mu > -1$, $\alpha > 0$):** $${}_0 I_t^{\alpha} (t^\mu) = \frac{\Gamma(\mu + 1)}{\Gamma(\mu + \alpha + 1)}\,t^{\mu + \alpha}$$
> 2. **Semigroup (additive) property ($\alpha > 0, \beta > 0$):** $${}_0 I_t^{\alpha}\!\left({}_0 I_t^{\beta} f(t)\right) = {}_0 I_t^{\alpha + \beta} f(t)$$
> 3. **Constant function ($\mu = 0$):** $${}_0 I_t^{\alpha}(c) = \frac{c}{\Gamma(\alpha + 1)}\,t^\alpha$$
> 4. **Key half-integer anchor (from [[Techniques of Integration]]):** $\Gamma\!\left(\frac{1}{2}\right) = \sqrt{\pi}$, $\Gamma\!\left(\frac{3}{2}\right) = \frac{\sqrt{\pi}}{2}$, $\Gamma\!\left(\frac{5}{2}\right) = \frac{3\sqrt{\pi}}{4}$.

### 1.4 Proof of the power rule and semigroup property

To derive the power rule for $f(t) = t^\mu$ ($\mu > -1$), substitute $\tau = t u$ ($d\tau = t\,du$) into the RL integral:
$${}_0 I_t^{\alpha}(t^\mu) = \frac{1}{\Gamma(\alpha)} \int_0^t (t - \tau)^{\alpha - 1} \tau^\mu\,d\tau = \frac{t^{\mu + \alpha}}{\Gamma(\alpha)} \int_0^1 (1 - u)^{\alpha - 1} u^\mu\,du$$

The remaining integral is the Beta function $B(\mu + 1, \alpha)$ from [[Techniques of Integration]] (Section 5.3). Applying the Beta-Gamma identity $B(\mu + 1, \alpha) = \dfrac{\Gamma(\mu + 1)\Gamma(\alpha)}{\Gamma(\mu + \alpha + 1)}$ cancels $\Gamma(\alpha)$ immediately:
$${}_0 I_t^{\alpha}(t^\mu) = \frac{\Gamma(\mu + 1)}{\Gamma(\mu + \alpha + 1)}\,t^{\mu + \alpha}$$

The exact same Beta-function substitution proves the semigroup property ${}_0 I_t^\alpha({}_0 I_t^\beta f) = {}_0 I_t^{\alpha + \beta} f$: reversing the order of integration yields an inner integral $\int_s^t (t - \tau)^{\alpha - 1}(\tau - s)^{\beta - 1}\,d\tau = (t - s)^{\alpha + \beta - 1} B(\alpha, \beta)$, whose $\Gamma(\alpha)\Gamma(\beta)$ numerator cancels the prefactors $\frac{1}{\Gamma(\alpha)\Gamma(\beta)}$ and leaves $\frac{1}{\Gamma(\alpha + \beta)}$ *(Diethelm 2010, Theorem 2.2)*.

> [!example] Worked Example 1. Evaluating half-integrals and checking the semigroup property
> Using the Riemann-Liouville fractional integral anchored at $a = 0$, compute:
> (a) ${}_0 I_t^{1/2}(1)$, ${}_0 I_t^{1/2}(t)$, and ${}_0 I_t^{1/2}(t^2)$, and evaluate each at $t = 4$;
> (b) Verify the semigroup property by computing ${}_0 I_t^{1/2}\!\left({}_0 I_t^{1/2}(t)\right)$ directly and comparing with $\int_0^t \tau\,d\tau$ *(adapted from Podlubny 1999, Ch. 2)*.
>
> **Basis.** Apply the power rule ${}_0 I_t^{\alpha}(t^\mu) = \frac{\Gamma(\mu+1)}{\Gamma(\mu+\alpha+1)} t^{\mu+\alpha}$ with $\alpha = \frac{1}{2}$ and the recursion $\Gamma(z+1) = z\,\Gamma(z)$ anchored at $\Gamma(1/2) = \sqrt{\pi}$.
>
> **(a) Half-integrals of $1$, $t$, and $t^2$:**
> For $\mu = 0$:
> $${}_0 I_t^{1/2}(1) = \frac{\Gamma(1)}{\Gamma(3/2)}\,t^{1/2} = \frac{1}{\sqrt{\pi}/2}\,t^{1/2} = \frac{2}{\sqrt{\pi}}\,t^{1/2}$$
> At $t = 4$: $\dfrac{2}{\sqrt{\pi}}(2) = \dfrac{4}{\sqrt{\pi}} \approx 2.2568$.
>
> For $\mu = 1$:
> $${}_0 I_t^{1/2}(t) = \frac{\Gamma(2)}{\Gamma(5/2)}\,t^{3/2} = \frac{1}{3\sqrt{\pi}/4}\,t^{3/2} = \frac{4}{3\sqrt{\pi}}\,t^{3/2}$$
> At $t = 4$: $\dfrac{4}{3\sqrt{\pi}}(8) = \dfrac{32}{3\sqrt{\pi}} \approx 6.0180$.
>
> For $\mu = 2$:
> $${}_0 I_t^{1/2}(t^2) = \frac{\Gamma(3)}{\Gamma(7/2)}\,t^{5/2} = \frac{2}{15\sqrt{\pi}/8}\,t^{5/2} = \frac{16}{15\sqrt{\pi}}\,t^{5/2}$$
> At $t = 4$: $\dfrac{16}{15\sqrt{\pi}}(32) = \dfrac{512}{15\sqrt{\pi}} \approx 19.2577$.
>
> **(b) Semigroup verification on $f(t) = t$:**
> Apply ${}_0 I_t^{1/2}$ to the result $\frac{4}{3\sqrt{\pi}} t^{3/2}$ ($\mu = 3/2$):
> $${}_0 I_t^{1/2}\!\left(\frac{4}{3\sqrt{\pi}}\,t^{3/2}\right) = \frac{4}{3\sqrt{\pi}} \cdot \frac{\Gamma(5/2)}{\Gamma(3)}\,t^{3/2 + 1/2} = \frac{4}{3\sqrt{\pi}} \cdot \frac{3\sqrt{\pi}/4}{2}\,t^2 = \frac{1}{2}t^2$$
> This matches the ordinary first integral $\int_0^t \tau\,d\tau = \frac{1}{2}t^2$ exactly.
>
> > [!success] Answer
> > (a) ${}_0 I_t^{1/2}(1) = \boxed{\dfrac{2}{\sqrt{\pi}} t^{1/2}}$ ($2.2568$ at $t=4$); ${}_0 I_t^{1/2}(t) = \boxed{\dfrac{4}{3\sqrt{\pi}} t^{3/2}}$ ($6.0180$ at $t=4$); ${}_0 I_t^{1/2}(t^2) = \boxed{\dfrac{16}{15\sqrt{\pi}} t^{5/2}}$ ($19.2577$ at $t=4$).  
> > (b) ${}_0 I_t^{1/2}\!\left({}_0 I_t^{1/2}(t)\right) = \boxed{\dfrac{1}{2}t^2} = {}_0 I_t^{1}(t)$.

---

## 2. Fractional derivatives: Riemann-Liouville, Caputo, and Grunwald-Letnikov

### 2.1 Why two continuous definitions exist

To define a fractional derivative of non-integer order $\alpha > 0$, choose the smallest integer $m$ strictly greater than $\alpha$ (so $m - 1 < \alpha < m$, or $m = \lceil \alpha \rceil$). Because $m - \alpha > 0$, we can combine an ordinary $m$-th derivative $\frac{d^m}{dt^m}$ with a fractional integral of order $m - \alpha$. The order in which those two operations are applied matters: differentiation and fractional integration do **not** commute when $f(0) \ne 0$ *(Podlubny 1999, Section 2.4; Mainardi 2010, Ch. 1)*.

- **Integrate first, differentiate second** produces the **Riemann-Liouville (RL)** fractional derivative.
- **Differentiate first, integrate second** produces the **Caputo** fractional derivative (introduced by Michele Caputo in 1967 for geophysical and viscoelastic dissipation).

> [!info] Riemann-Liouville and Caputo fractional derivatives
> Let $m$ be the positive integer satisfying $m - 1 < \alpha < m$ (for $0 < \alpha < 1$, $m = 1$).
>
> 1. **Riemann-Liouville (RL) fractional derivative:**
>    $${}_0^{\text{RL}} D_t^{\alpha} f(t) = \frac{d^m}{dt^m}\!\left[{}_0 I_t^{m - \alpha} f(t)\right] = \frac{1}{\Gamma(m - \alpha)} \frac{d^m}{dt^m} \int_0^t (t - \tau)^{m - \alpha - 1} f(\tau)\,d\tau$$
> 2. **Caputo fractional derivative:**
>    $${}_0^{\text{C}} D_t^{\alpha} f(t) = {}_0 I_t^{m - \alpha}\!\left[f^{(m)}(t)\right] = \frac{1}{\Gamma(m - \alpha)} \int_0^t (t - \tau)^{m - \alpha - 1} f^{(m)}(\tau)\,d\tau$$
>
> *(Podlubny 1999, Sections 2.3.3 and 2.4.1; Diethelm 2010, Ch. 2-3)*

### 2.2 Comparing RL and Caputo on constants, powers, and initial conditions

Apply both operators of order $0 < \alpha < 1$ ($m = 1$) to a constant function $f(t) = c$:
- **Caputo:** $f'(t) = 0$, so ${}_0^{\text{C}} D_t^{\alpha}(c) = {}_0 I_t^{1 - \alpha}(0) = 0$.
- **Riemann-Liouville:** Integrating first gives ${}_0 I_t^{1-\alpha}(c) = \frac{c}{\Gamma(2 - \alpha)} t^{1 - \alpha}$; differentiating with respect to $t$ gives:
  $${}_0^{\text{RL}} D_t^{\alpha}(c) = \frac{c\,(1 - \alpha)}{\Gamma(2 - \alpha)} t^{-\alpha} = \frac{c}{\Gamma(1 - \alpha)} t^{-\alpha} \ne 0$$

The RL derivative of a non-zero constant is **not zero** and diverges like $t^{-\alpha}$ at $t = 0^+$. More generally, integrating the Caputo formula by parts relates the two operators for any smooth function $f(t)$ when $0 < \alpha < 1$:
$${}_0^{\text{C}} D_t^{\alpha} f(t) = {}_0^{\text{RL}} D_t^{\alpha} f(t) - \frac{f(0)}{\Gamma(1 - \alpha)}\,t^{-\alpha}$$

For general order $m - 1 < \alpha < m$:
$${}_0^{\text{C}} D_t^{\alpha} f(t) = {}_0^{\text{RL}} D_t^{\alpha} f(t) - \sum_{k=0}^{m-1} \frac{f^{(k)}(0)}{\Gamma(k - \alpha + 1)}\,t^{k - \alpha}$$

Because initial-value problems in engineering specify physically measurable integer-order initial states such as displacement $x(0)$ and velocity $\dot{x}(0)$ (or initial stress $\sigma(0)$ and strain $\varepsilon(0)$), the **Caputo derivative** is the standard choice in viscoelasticity and control. Whenever all initial derivatives vanish ($f(0) = f'(0) = \dots = f^{(m-1)}(0) = 0$), the RL and Caputo derivatives are identical *(Mainardi 2010, Ch. 1; Diethelm 2010, Theorem 3.1)*.

![[fc-02-fractional-derivatives.webp|560]]
*Fractional derivatives of $f(t) = t^2$ smoothly interpolating between $t^2$ ($\alpha = 0$) and $2t$ ($\alpha = 1$) in (a), contrasted with the RL versus Caputo split on the constant function $f(t) = 1$ in (b).*

> [!tip] Quick fact: Fractional power rule and broken classical rules
> - **Power function $t^\mu$ ($\mu > m - 1$):** Both RL and Caputo agree:
>   $${}_0^{\text{C}} D_t^{\alpha}(t^\mu) = {}_0^{\text{RL}} D_t^{\alpha}(t^\mu) = \frac{\Gamma(\mu + 1)}{\Gamma(\mu - \alpha + 1)}\,t^{\mu - \alpha}$$
> - **Constant $c$ ($0 < \alpha < 1$):** ${}_0^{\text{C}} D_t^{\alpha}(c) = 0$, whereas ${}_0^{\text{RL}} D_t^{\alpha}(c) = \dfrac{c}{\Gamma(1 - \alpha)} t^{-\alpha}$.
> - **Linearity holds**, so $D_t^\alpha(a f + b g) = a D_t^\alpha f + b D_t^\alpha g$.
> - **Classical product and chain rules fail:** $D_t^\alpha(f g) \ne (D_t^\alpha f) g + f (D_t^\alpha g)$. Instead, the generalized Leibniz rule is an infinite series: ${}_0^{\text{RL}} D_t^\alpha(f g) = \sum_{k=0}^{\infty} \binom{\alpha}{k} f^{(k)}(t)\, {}_0^{\text{RL}} D_t^{\alpha - k} g(t)$ *(Podlubny 1999, Section 2.7.2)*.

> [!example] Worked Example 2. RL versus Caputo half-derivatives of a polynomial
> Let $f(t) = 3 + 4t - t^2$ on $t > 0$ and take $\alpha = \frac{1}{2}$ ($m = 1$).
> (a) Compute ${}_0^{\text{C}} D_t^{1/2} f(t)$ and evaluate it at $t = 4$.
> (b) Compute ${}_0^{\text{RL}} D_t^{1/2} f(t)$ and evaluate it at $t = 4$.
> (c) Verify the RL-Caputo bridge identity at $t = 4$ *(standard benchmark from Podlubny 1999, Ch. 2)*.
>
> **Basis.** Use linearity, ${}_0^{\text{C}} D_t^{1/2}(c) = 0$, ${}_0^{\text{RL}} D_t^{1/2}(c) = \frac{c}{\Gamma(1/2)} t^{-1/2}$, and the power rule for $\mu = 1, 2$.
>
> **(a) Caputo half-derivative:**
> $${}_0^{\text{C}} D_t^{1/2}(3 + 4t - t^2) = 0 + 4\,\frac{\Gamma(2)}{\Gamma(3/2)}\,t^{1/2} - \frac{\Gamma(3)}{\Gamma(5/2)}\,t^{3/2}$$
> Substitute $\Gamma(2) = 1$, $\Gamma(3/2) = \frac{\sqrt{\pi}}{2}$, $\Gamma(3) = 2$, and $\Gamma(5/2) = \frac{3\sqrt{\pi}}{4}$:
> $${}_0^{\text{C}} D_t^{1/2} f(t) = \frac{8}{\sqrt{\pi}}\,t^{1/2} - \frac{8}{3\sqrt{\pi}}\,t^{3/2}$$
> Evaluate at $t = 4$ ($t^{1/2} = 2$, $t^{3/2} = 8$):
> $${}_0^{\text{C}} D_t^{1/2} f(4) = \frac{16}{\sqrt{\pi}} - \frac{64}{3\sqrt{\pi}} = -\frac{16}{3\sqrt{\pi}} \approx -3.0090$$
>
> **(b) Riemann-Liouville half-derivative:**
> The terms $4t$ and $-t^2$ match Caputo; the constant term $3$ contributes $\frac{3}{\Gamma(1/2)} t^{-1/2} = \frac{3}{\sqrt{\pi}} t^{-1/2}$:
> $${}_0^{\text{RL}} D_t^{1/2} f(t) = \frac{3}{\sqrt{\pi}}\,t^{-1/2} + \frac{8}{\sqrt{\pi}}\,t^{1/2} - \frac{8}{3\sqrt{\pi}}\,t^{3/2}$$
> Evaluate at $t = 4$ ($t^{-1/2} = 1/2$):
> $${}_0^{\text{RL}} D_t^{1/2} f(4) = \frac{3}{2\sqrt{\pi}} - \frac{16}{3\sqrt{\pi}} = -\frac{23}{6\sqrt{\pi}} \approx -2.1627$$
>
> **(c) Bridge identity check:**
> Here $f(0) = 3$, so at $t = 4$:
> $${}_0^{\text{RL}} D_t^{1/2} f(4) - \frac{f(0)}{\Gamma(1/2)}\,4^{-1/2} = -2.1627 - \frac{3}{2\sqrt{\pi}} = -2.1627 - 0.8463 = -3.0090 = {}_0^{\text{C}} D_t^{1/2} f(4)$$
>
> > [!success] Answer
> > (a) ${}_0^{\text{C}} D_t^{1/2} f(4) = \boxed{-\dfrac{16}{3\sqrt{\pi}} \approx -3.0090}$  
> > (b) ${}_0^{\text{RL}} D_t^{1/2} f(4) = \boxed{-\dfrac{23}{6\sqrt{\pi}} \approx -2.1627}$  
> > (c) Difference equals $\dfrac{3}{2\sqrt{\pi}} \approx 0.8463$. This matches the bridge identity.

### 2.3 The Grunwald-Letnikov discrete derivative

Recall from finite differences that the $n$-th backward difference of $f$ with step size $h$ is:
$$f^{(n)}(t) = \lim_{h \to 0} \frac{1}{h^n} \sum_{k=0}^{n} (-1)^k \binom{n}{k} f(t - k h)$$

Using the generalized **Binomial Series** from [[Sequences and Infinite Series]] (Section 5.3), replace the integer $n$ with any real $\alpha > 0$. Because $\binom{\alpha}{k}$ no longer terminates at $k = n$, the sum runs over every past time step $k = 0, 1, \dots, N = \lfloor t/h \rfloor$ back to $t = 0$. This yields the **Grunwald-Letnikov (GL) fractional derivative**, which forms the foundation for numerical simulation of viscoelastic systems *(Oldham & Spanier 1974, Ch. 3; Podlubny 1999, Section 2.2)*:

> [!info] Grunwald-Letnikov fractional derivative and weights
> $${}_0^{\text{GL}} D_t^{\alpha} f(t) = \lim_{h \to 0} \frac{1}{h^\alpha} \sum_{k=0}^{\lfloor t/h \rfloor} w_k^{(\alpha)} f(t - k h)$$
>
> where the GL weights $w_k^{(\alpha)} = (-1)^k \binom{\alpha}{k}$ satisfy the fast recursion:
> $$w_0^{(\alpha)} = 1, \qquad w_k^{(\alpha)} = \left(1 - \frac{\alpha + 1}{k}\right) w_{k-1}^{(\alpha)} \quad (k \ge 1)$$
>
> For sufficiently smooth functions, ${}_0^{\text{GL}} D_t^{\alpha} f(t) = {}_0^{\text{RL}} D_t^{\alpha} f(t)$ *(Podlubny 1999, Section 2.3.7)*.

> [!example] Worked Example 3. Discrete Grunwald-Letnikov approximation
> Approximate ${}_0^{\text{RL}} D_t^{1/2}(t)$ at $t = 1$ using the Grunwald-Letnikov formula with step size $h = 0.25$ ($N = 4$ steps), and compute the percentage error relative to the exact value $\dfrac{2}{\sqrt{\pi}}$ *(numerical scheme from Podlubny 1999, Ch. 7)*.
>
> **Basis.** Compute weights $w_k^{(1/2)}$ recursively via $w_k = \left(1 - \frac{1.5}{k}\right) w_{k-1}$, multiply by $f(1 - kh) = 1 - 0.25k$, sum, and divide by $h^{1/2} = \sqrt{0.25} = 0.5$.
>
> **Step 1: Compute the GL weights and function values.**
> | $k$ | $w_k^{(1/2)}$ | $t - kh$ | $f(t - kh)$ | $w_k^{(1/2)} f(t - kh)$ |
> |---:|---:|---:|---:|---:|
> | $0$ | $1.000000$ | $1.00$ | $1.00$ | $1.000000$ |
> | $1$ | $-0.500000$ | $0.75$ | $0.75$ | $-0.375000$ |
> | $2$ | $-0.125000$ | $0.50$ | $0.50$ | $-0.062500$ |
> | $3$ | $-0.062500$ | $0.25$ | $0.25$ | $-0.015625$ |
> | $4$ | $-0.039063$ | $0.00$ | $0.00$ | $0.000000$ |
>
> **Step 2: Sum and divide by $h^{1/2}$.**
> $$\sum_{k=0}^{4} w_k^{(1/2)} f(1 - 0.25k) = 1.000000 - 0.375000 - 0.062500 - 0.015625 + 0 = 0.546875$$
> $${}_0^{\text{GL}} D_t^{1/2}(t)\Big|_{t=1} \approx \frac{0.546875}{0.25^{1/2}} = \frac{0.546875}{0.5} = 1.09375$$
>
> **Step 3: Compare with exact value.**
> Exact value: $\dfrac{\Gamma(2)}{\Gamma(3/2)}\,(1)^{1/2} = \dfrac{2}{\sqrt{\pi}} \approx 1.12838$.
> $$\text{Relative error} = \frac{|1.09375 - 1.12838|}{1.12838} \times 100\% = 3.07\%$$
>
> > [!success] Answer
> > GL approximation: $\boxed{1.09375}$ (exact $\dfrac{2}{\sqrt{\pi}} \approx 1.12838$; relative error $\boxed{3.07\%}$).

---

## 3. The Mittag-Leffler function and fractional differential equations

### 3.1 Generalizing the exponential series

In integer-order calculus, the Maclaurin series $e^z = \sum_{k=0}^{\infty} \frac{z^k}{k!}$ ([[Sequences and Infinite Series]], Section 5.1) solves the relaxation equation $y' + \lambda y = 0$ because differentiating term by term shifts the factorial denominator from $k!$ down to $(k-1)!$. When the derivative has fractional order $\alpha$, each term $t^{\alpha k}$ differentiates to a ratio of Gamma functions $\frac{\Gamma(\alpha k + 1)}{\Gamma(\alpha(k-1) + 1)} t^{\alpha(k-1)}$. To make the series reproduce itself under ${}_0^{\text{C}} D_t^\alpha$, replace $k! = \Gamma(k + 1)$ with $\Gamma(\alpha k + 1)$. That construction defines the **Mittag-Leffler function** *(Podlubny 1999, Section 1.2; Mainardi 2010, Appendix E)*:

> [!info] One-parameter and two-parameter Mittag-Leffler functions
> For real parameter $\alpha > 0$, complex argument $z$, and real or complex $\beta$:
> - **One-parameter Mittag-Leffler function:**
>   $$E_\alpha(z) = \sum_{k=0}^{\infty} \frac{z^k}{\Gamma(\alpha k + 1)}$$
> - **Two-parameter Mittag-Leffler function:**
>   $$E_{\alpha,\beta}(z) = \sum_{k=0}^{\infty} \frac{z^k}{\Gamma(\alpha k + \beta)}$$
>
> Both power series converge for all finite $z \in \mathbb{C}$ ($R = \infty$). Each series therefore defines an entire function *(Podlubny 1999, Section 1.2)*.

Special cases recover familiar elementary and error functions directly:
- $E_1(z) = \sum_{k=0}^{\infty} \frac{z^k}{\Gamma(k + 1)} = e^z$
- $E_2(-t^2) = \sum_{k=0}^{\infty} \frac{(-1)^k t^{2k}}{(2k)!} = \cos t$
- $E_{2,2}(-t^2) = \sum_{k=0}^{\infty} \frac{(-1)^k t^{2k}}{(2k + 1)!} = \dfrac{\sin t}{t}$
- $E_{1/2}(-x) = e^{x^2} \operatorname{erfc}(x)$ for $x \ge 0$, where $\operatorname{erfc}(x) = \frac{2}{\sqrt{\pi}} \int_x^\infty e^{-u^2}\,du$ is the complementary error function *(Mainardi 2010, Appendix E)*.

> [!tip] Quick fact: Asymptotic behavior of fractional relaxation $E_\alpha(-\lambda t^\alpha)$ ($0 < \alpha < 1$)
> - **Short-time behavior ($t \to 0^+$):** $$E_\alpha(-\lambda t^\alpha) \approx 1 - \frac{\lambda t^\alpha}{\Gamma(1 + \alpha)}$$
>   The initial slope is $-\infty$ at $t = 0^+$, so fractional relaxation drops **faster** than an exponential right after loading.
> - **Long-time behavior ($t \to \infty$):** $$E_\alpha(-\lambda t^\alpha) \sim \frac{1}{\lambda\,\Gamma(1 - \alpha)\,t^\alpha}$$
>   The decay switches to a slow **algebraic power-law tail** $t^{-\alpha}$. Substantial memory persists long after $e^{-\lambda t}$ has vanished.

### 3.2 Laplace transforms of fractional operators

The Laplace transform $\mathcal{L}\{f(t)\} = F(s) = \int_0^\infty e^{-st} f(t)\,dt$ turns convolution integrals into algebraic products, making it the primary analytical method for linear fractional differential equations *(Podlubny 1999, Section 2.8; Diethelm 2010, Ch. 7)*:

1. **RL fractional integral ($\alpha > 0$):** Because ${}_0 I_t^\alpha f$ is the convolution of $f(t)$ with $\frac{t^{\alpha - 1}}{\Gamma(\alpha)}$, and $\mathcal{L}\{t^{\alpha - 1}\} = \frac{\Gamma(\alpha)}{s^\alpha}$:
   $$\mathcal{L}\!\left\{{}_0 I_t^{\alpha} f(t)\right\} = s^{-\alpha} F(s)$$
2. **Caputo fractional derivative ($m - 1 < \alpha \le m$):**
   $$\mathcal{L}\!\left\{{}_0^{\text{C}} D_t^{\alpha} f(t)\right\} = s^{\alpha} F(s) - \sum_{k=0}^{m-1} s^{\alpha - 1 - k} f^{(k)}(0)$$
   In particular, for $0 < \alpha \le 1$:
   $$\mathcal{L}\!\left\{{}_0^{\text{C}} D_t^{\alpha} f(t)\right\} = s^{\alpha} F(s) - s^{\alpha - 1} f(0)$$
3. **Mittag-Leffler transform pair ($\alpha > 0, \beta > 0$):** Transforming the series term by term yields:
   $$\mathcal{L}\!\left\{t^{\beta - 1} E_{\alpha,\beta}(-\lambda t^\alpha)\right\} = \frac{s^{\alpha - \beta}}{s^\alpha + \lambda} \qquad (|s| > |\lambda|^{1/\alpha})$$
   Setting $\beta = 1$ gives the relaxation pair $\mathcal{L}\{E_\alpha(-\lambda t^\alpha)\} = \dfrac{s^{\alpha - 1}}{s^\alpha + \lambda}$.

![[fc-03-mittag-leffler-relaxation.webp|560]]
*Mittag-Leffler relaxation $E_\alpha(-(t/\tau_0)^\alpha)$ for $\alpha = 0.25, 0.5, 0.75$ versus classical exponential decay ($\alpha = 1$) on linear (a) and log-log (b) scales, showing the crossover from steep initial decay to an algebraic $t^{-\alpha}$ tail.*

> [!example] Worked Example 4. Convergence and series evaluation of $E_{0.5}(-0.5)$
> (a) Use the Ratio Test ([[Sequences and Infinite Series]]) to show that $E_{\alpha,\beta}(z)$ has infinite radius of convergence for any $\alpha > 0$.
> (b) Compute $E_{0.5}(-0.5)$ by summing terms $k = 0$ through $k = 7$, and verify against the exact identity $E_{0.5}(-x) = e^{x^2}\operatorname{erfc}(x)$ *(Podlubny 1999, Ch. 1)*.
>
> **Basis.** Apply the Ratio Test with Stirling's asymptotic ratio $\frac{\Gamma(\alpha k + \beta)}{\Gamma(\alpha k + \alpha + \beta)} \sim (\alpha k)^{-\alpha}$, then evaluate the alternating series partial sums.
>
> **(a) Radius of convergence via the Ratio Test:**
> For $a_k = \dfrac{z^k}{\Gamma(\alpha k + \beta)}$ with fixed $z \ne 0$ and $\alpha > 0$:
> $$\lim_{k \to \infty} \left|\frac{a_{k+1}}{a_k}\right| = |z| \lim_{k \to \infty} \frac{\Gamma(\alpha k + \beta)}{\Gamma(\alpha k + \alpha + \beta)} = |z| \lim_{k \to \infty} \frac{1}{(\alpha k)^\alpha} = 0 < 1$$
> Because the ratio limit is $0$ for every finite $z$, the series converges absolutely on the entire complex plane ($R = \infty$).
>
> **(b) Series evaluation of $E_{0.5}(-0.5)$:**
> | $k$ | $\alpha k + 1$ | $\Gamma(\alpha k + 1)$ | Term $(-0.5)^k / \Gamma(\alpha k + 1)$ | Partial sum $S_k$ |
> |---:|---:|---:|---:|---:|
> | $0$ | $1.0$ | $1.000000$ | $+1.000000$ | $1.000000$ |
> | $1$ | $1.5$ | $0.886227$ | $-0.564190$ | $0.435810$ |
> | $2$ | $2.0$ | $1.000000$ | $+0.250000$ | $0.685810$ |
> | $3$ | $2.5$ | $1.329340$ | $-0.094032$ | $0.591779$ |
> | $4$ | $3.0$ | $2.000000$ | $+0.031250$ | $0.623029$ |
> | $5$ | $3.5$ | $3.323351$ | $-0.009403$ | $0.613626$ |
> | $6$ | $4.0$ | $6.000000$ | $+0.002604$ | $0.616230$ |
> | $7$ | $4.5$ | $11.631728$ | $-0.000672$ | $0.615558$ |
>
> By the Alternating Series remainder bound ([[Sequences and Infinite Series]], Section 3.1), $|R_7| \le |a_8| = \frac{0.5^8}{\Gamma(5)} = \frac{0.003906}{24} = 0.000163$. Exact value: $e^{0.25}\operatorname{erfc}(0.5) = 0.615690$. The error $|E_{0.5}(-0.5) - S_7| = 0.000132$ lies inside the $0.000163$ bound.
>
> > [!success] Answer
> > (a) $\boxed{R = \infty}$ (entire function for all $\alpha > 0$).  
> > (b) $S_7 = \boxed{0.61556}$; exact $E_{0.5}(-0.5) = \boxed{0.61569}$.

> [!example] Worked Example 5. Solving the fractional relaxation IVP via Laplace transform
> Solve the Caputo fractional relaxation initial-value problem:
> $${}_0^{\text{C}} D_t^{0.5} y(t) + 0.5\,y(t) = 0, \qquad y(0) = 100$$
> Evaluate $y(t)$ at $t = 1\text{ s}$ and $t = 16\text{ s}$, and compare both values against the classical integer-order relaxation $y_{\text{exp}}(t) = 100\,e^{-0.5 t}$ *(Mainardi 2010, Ch. 1)*.
>
> **Basis.** Take the Laplace transform with $\alpha = 0.5$ and $\lambda = 0.5\text{ s}^{-0.5}$, invert via the Mittag-Leffler pair, and evaluate using $E_{0.5}(-x) = e^{x^2}\operatorname{erfc}(x)$.
>
> **Step 1: Transform the FDE to the $s$-domain.**
> $$\left[s^{0.5} Y(s) - s^{-0.5} y(0)\right] + 0.5\,Y(s) = 0$$
> $$Y(s) = 100\,\frac{s^{-0.5}}{s^{0.5} + 0.5} = 100\,\frac{s^{0.5 - 1}}{s^{0.5} + 0.5}$$
>
> **Step 2: Invert via the Mittag-Leffler pair ($\alpha = 0.5, \beta = 1, \lambda = 0.5$).**
> $$y(t) = 100\,E_{0.5}\!\left(-0.5\,t^{0.5}\right) = 100\,e^{0.25 t}\operatorname{erfc}\!\left(0.5\sqrt{t}\right)$$
>
> **Step 3: Evaluate at $t = 1\text{ s}$ and $t = 16\text{ s}$.**
> - At $t = 1\text{ s}$: $x = 0.5\sqrt{1} = 0.5$, so $y(1) = 100\,E_{0.5}(-0.5) = 100(0.61569) = 61.57$. Classical exponential: $y_{\text{exp}}(1) = 100\,e^{-0.5} = 60.65$.
> - At $t = 16\text{ s}$: $x = 0.5\sqrt{16} = 2.0$, so $y(16) = 100\,e^{4}\operatorname{erfc}(2.0) = 25.54$. (The long-time asymptote $\frac{100}{0.5\sqrt{\pi}\sqrt{16}} = 28.21$ already gives the right order of magnitude.) Classical exponential: $y_{\text{exp}}(16) = 100\,e^{-8} = 0.0335$.
>
> > [!success] Answer
> > General solution: $\boxed{y(t) = 100\,E_{0.5}(-0.5\sqrt{t})}$.  
> > At $t = 1\text{ s}$: $\boxed{61.57}$ (classical $60.65$).  
> > At $t = 16\text{ s}$: $\boxed{25.54}$ (classical $0.0335$, over $760\times$ smaller).

---

## 4. The Scott Blair spring-pot and fractional viscoelastic models

### 4.1 Physical picture and Boltzmann superposition

Consider a molded polyurethane bushing or elastomeric engine mount pressed between two steel plates. When a constant load is applied suddenly, the elastomer deforms instantaneously and then continues to **creep** slowly over hours or days; when compressed to a fixed displacement and held, the resisting force **relaxes** steadily over decades of time. Classical models built from one Hookean spring ($E$) and one Newtonian dashpot ($\eta$) predict single-exponential decay $e^{-t/\tau}$, which drops from $90\%$ to $10\%$ in just one decade of time. Measured polymers relax over four to eight decades of time following a power law $t^{-\alpha}$ *(Mainardi 2010, Ch. 2; Bagley & Torvik 1983)*.

For any linear, causal, time-invariant viscoelastic solid initially at rest for $t < 0$, the **Boltzmann Superposition Principle** expresses stress and strain as hereditary convolution integrals *(Mainardi 2010, Section 2.2)*:

> [!info] Boltzmann superposition integrals
> - **Stress from arbitrary strain history** (using the **relaxation modulus** $G(t)$, stress response to a unit step strain $\varepsilon(t) = H(t)$):
>   $$\sigma(t) = \int_0^t G(t - \tau)\,\dot{\varepsilon}(\tau)\,d\tau$$
> - **Strain from arbitrary stress history** (using the **creep compliance** $J(t)$, strain response to a unit step stress $\sigma(t) = H(t)$):
>   $$\varepsilon(t) = \int_0^t J(t - \tau)\,\dot{\sigma}(\tau)\,d\tau$$
>
> In the Laplace domain, $G(t)$ and $J(t)$ are linked by the exact reciprocity relation $s\,\tilde{G}(s) \cdot s\,\tilde{J}(s) = 1$, which implies $G(t)\,J(t) \le 1$ (generally $J(t) \ne 1/G(t)$ except for a pure elastic spring) *(Mainardi 2010, Section 2.3)*.

### 4.2 The Scott Blair spring-pot element

In 1947, rheologist George William Scott Blair proposed replacing the integer-order dashpot with an intermediate element governed by a fractional derivative of order $\alpha \in [0, 1]$, later named the **spring-pot** by Koeller (1984) *(Mainardi 2010, Section 3.1; Bagley & Torvik 1983)*:

> [!info] Scott Blair spring-pot constitutive law
> $$\sigma(t) = c_\alpha\,{}_0^{\text{C}} D_t^{\alpha} \varepsilon(t) = E\,\tau_0^{\alpha}\,{}_0^{\text{C}} D_t^{\alpha} \varepsilon(t), \qquad 0 \le \alpha \le 1$$
>
> where $c_\alpha = E\tau_0^\alpha$ is the **quasi-property** (material parameter) with SI units of $\text{Pa}\cdot\text{s}^\alpha$, $E$ is a reference modulus ($\text{Pa}$), and $\tau_0$ is a characteristic time ($\text{s}$).
> - At $\alpha = 0$: $\sigma = E\varepsilon$ (ideal Hookean elastic spring; zero dissipation).
> - At $\alpha = 1$: $\sigma = \eta\dot{\varepsilon}$ with $\eta = E\tau_0$ (ideal Newtonian viscous dashpot; zero storage).
> - For $0 < \alpha < 1$: intermediate viscoelastic solid-fluid behavior with power-law memory.
>
> *(Mainardi 2010, Section 3.1; Bagley & Torvik 1983)*

Applying the RL/Caputo power rules directly to step inputs gives the spring-pot's exact relaxation modulus and creep compliance:
- **Relaxation modulus** (step strain $\varepsilon(t) = 1$ for $t > 0$):
  $$G(t) = \frac{c_\alpha}{\Gamma(1 - \alpha)}\,t^{-\alpha}$$
- **Creep compliance** (step stress $\sigma(t) = 1$ for $t > 0$, inverting via ${}_0 I_t^\alpha$):
  $$J(t) = \frac{1}{c_\alpha\,\Gamma(1 + \alpha)}\,t^{\alpha}$$

Notice that $G(t)\,J(t) = \dfrac{1}{\Gamma(1 - \alpha)\Gamma(1 + \alpha)} = \dfrac{\sin(\pi\alpha)}{\pi\alpha} < 1$ for $0 < \alpha < 1$ (using Euler's reflection formula from [[Techniques of Integration]], Section 5.3). The power-law creep $J(t) \propto t^\alpha$ reproduces **Nutting's empirical law** of polymer creep with just two parameters ($c_\alpha$ and $\alpha$) instead of a 10-term Prony series *(Mainardi 2010, Section 3.1)*.

### 4.3 Fractional Maxwell, Kelvin-Voigt, and Zener models

Combining Hookean springs ($E$) and Scott Blair spring-pots ($c_\alpha = E\tau_0^\alpha$) in series or parallel generalizes the classical mechanical analogs without losing physical interpretability *(Mainardi 2010, Section 3.2; Bagley & Torvik 1983)*:

| Model | Mechanical arrangement | Governing FDE ($0 < \alpha \le 1$) | Relaxation modulus $G(t)$ | Creep compliance $J(t)$ |
|---|---|---|---|---|
| **Scott Blair spring-pot** | Single fractional element | $\sigma = c_\alpha\,D_t^\alpha\varepsilon$ | $\dfrac{c_\alpha}{\Gamma(1-\alpha)} t^{-\alpha}$ | $\dfrac{t^\alpha}{c_\alpha\Gamma(1+\alpha)}$ |
| **Fractional Maxwell** | Spring $E$ in series with spring-pot $c_\alpha$ | $\sigma + \tau_0^\alpha D_t^\alpha\sigma = E\tau_0^\alpha D_t^\alpha\varepsilon$ | $E\,E_\alpha\!\left(-(t/\tau_0)^\alpha\right)$ | $\dfrac{1}{E}\!\left[1 + \dfrac{(t/\tau_0)^\alpha}{\Gamma(1+\alpha)}\right]$ |
| **Fractional Kelvin-Voigt** | Spring $E$ in parallel with spring-pot $c_\alpha$ | $\sigma = E\varepsilon + c_\alpha D_t^\alpha\varepsilon$ | $E + \dfrac{c_\alpha}{\Gamma(1-\alpha)} t^{-\alpha}$ | $\dfrac{1}{E}\!\left[1 - E_\alpha\!\left(-(t/\tau_0)^\alpha\right)\right]$ |
| **Fractional Zener (SLS)** | Spring $E_0$ in parallel with a Fractional Maxwell arm | $\sigma + \tau_\sigma^\alpha D_t^\alpha\sigma = E_0\left(\varepsilon + \tau_\varepsilon^\alpha D_t^\alpha\varepsilon\right)$ | $E_0 + (E_\infty - E_0) E_\alpha\!\left(-(t/\tau_\sigma)^\alpha\right)$ | $\dfrac{1}{E_0} - \left(\dfrac{1}{E_0} - \dfrac{1}{E_\infty}\right) E_\alpha\!\left(-(t/\tau_\varepsilon)^\alpha\right)$ |

Here $\tau_0 = (c_\alpha/E)^{1/\alpha}$ for the Maxwell and Kelvin-Voigt models. For the Fractional Zener model, thermodynamic admissibility (non-negative energy dissipation per cycle, proven by Bagley and Torvik 1983) requires $E_\infty \ge E_0 > 0$ and $\tau_\varepsilon^\alpha / \tau_\sigma^\alpha = E_\infty / E_0 \ge 1$.

![[fc-04-viscoelastic-models.webp|560]]
*Normalized stress relaxation $G(t)/E$ (a) and creep compliance $E\,J(t)$ (b) comparing classical ($\alpha = 1$) and fractional ($\alpha = 0.5, 0.75$) Maxwell, Kelvin-Voigt, and spring-pot models.*

> [!tip] Quick fact: Thermodynamic admissibility (Bagley and Torvik 1983)
> For the Fractional Zener model $\sigma + a_1 D_t^\alpha\sigma = b_0\varepsilon + b_1 D_t^\alpha\varepsilon$ ($0 < \alpha \le 1$) to satisfy the Second Law of Thermodynamics (non-negative storage modulus $E' > 0$ and non-negative loss modulus $E'' \ge 0$ at all frequencies):
> $$a_1 > 0, \qquad b_0 > 0, \qquad b_1 > a_1 b_0 \iff \tau_\varepsilon > \tau_\sigma \iff E_\infty > E_0$$
> If $b_1 < a_1 b_0$, the constitutive law would spontaneously generate mechanical work during a cycle and violate the Second Law.

> [!example] Worked Example 6. Creep and relaxation of a Scott Blair elastomer
> A polyurethane damping pad is modeled as a Scott Blair spring-pot with $c_\alpha = 12.0\text{ MPa}\cdot\text{s}^{0.4}$ and fractional order $\alpha = 0.4$ (take $\Gamma(1.4) = 0.88726$ and $\Gamma(0.6) = 1.48919$).
> (a) Find the creep strain $\varepsilon(t)$ at $t = 1\text{ s}$ and $t = 100\text{ s}$ under a constant step stress $\sigma_0 = 2.0\text{ MPa}$.
> (b) Find the relaxed stress $\sigma(t)$ at $t = 1\text{ s}$ and $t = 100\text{ s}$ under a constant step strain $\varepsilon_0 = 0.05$ *(modeled after Mainardi 2010, Ch. 3)*.
>
> **Basis.** Apply $\varepsilon(t) = \sigma_0 J(t) = \frac{\sigma_0 t^\alpha}{c_\alpha \Gamma(1+\alpha)}$ for creep and $\sigma(t) = \varepsilon_0 G(t) = \frac{\varepsilon_0 c_\alpha t^{-\alpha}}{\Gamma(1-\alpha)}$ for relaxation.
>
> **(a) Creep strain under $\sigma_0 = 2.0\text{ MPa}$:**
> $$J(t) = \frac{t^{0.4}}{(12.0\text{ MPa}\cdot\text{s}^{0.4})(0.88726)} = 0.093922\,t^{0.4}\text{ MPa}^{-1}$$
> - At $t = 1\text{ s}$: $\varepsilon(1) = (2.0\text{ MPa})(0.093922\text{ MPa}^{-1})(1^{0.4}) = 0.1878$ ($18.78\%$).
> - At $t = 100\text{ s}$ ($100^{0.4} = 6.3096$): $\varepsilon(100) = 0.187843 \times 6.3096 = 1.1852$ ($118.5\%$; linear small-strain theory breaks down at this strain level, so a parallel elastic spring is needed for long-time loading).
>
> **(b) Stress relaxation under $\varepsilon_0 = 0.05$:**
> $$G(t) = \frac{12.0\text{ MPa}\cdot\text{s}^{0.4}}{1.48919}\,t^{-0.4} = 8.0581\,t^{-0.4}\text{ MPa}$$
> - At $t = 1\text{ s}$: $\sigma(1) = 0.05 \times 8.0581\text{ MPa} = 0.4029\text{ MPa}$.
> - At $t = 100\text{ s}$ ($100^{-0.4} = 0.15849$): $\sigma(100) = 0.40290 \times 0.15849 = 0.06386\text{ MPa}$.
>
> > [!success] Answer
> > (a) Creep strain: $\varepsilon(1\text{ s}) = \boxed{0.1878}$, $\varepsilon(100\text{ s}) = \boxed{1.185}$.  
> > (b) Relaxed stress: $\sigma(1\text{ s}) = \boxed{0.4029\text{ MPa}}$, $\sigma(100\text{ s}) = \boxed{0.0639\text{ MPa}}$.

> [!example] Worked Example 7. Classical versus Fractional Maxwell stress relaxation
> Compare the relaxation modulus $G(t)$ of a classical Maxwell element ($\alpha = 1$) and a Fractional Maxwell element ($\alpha = 0.5$) sharing the same instantaneous modulus $E = 50\text{ MPa}$ and relaxation time $\tau_0 = 2.0\text{ s}$. Evaluate $G(t)$ at $t = 0.2\text{ s}$ ($0.1\tau_0$), $t = 2.0\text{ s}$ ($1.0\tau_0$), and $t = 20.0\text{ s}$ ($10\tau_0$) *(Mainardi 2010, Section 3.2)*.
>
> **Basis.** Classical Maxwell: $G_1(t) = E\,e^{-t/\tau_0}$. Fractional Maxwell ($\alpha = 0.5$): $G_{0.5}(t) = E\,E_{0.5}\!\left(-\sqrt{t/\tau_0}\right) = E\,e^{t/\tau_0}\operatorname{erfc}\!\left(\sqrt{t/\tau_0}\right)$.
>
> **Step 1: Evaluate at $t/\tau_0 = 0.1$ ($t = 0.2\text{ s}$).**
> - Classical: $G_1(0.2) = 50\,e^{-0.1} = 45.24\text{ MPa}$ ($90.5\%$ of $E$).
> - Fractional: $\sqrt{0.1} = 0.31623$, $G_{0.5}(0.2) = 50\,e^{0.1}\operatorname{erfc}(0.31623) = 36.18\text{ MPa}$ ($72.4\%$ of $E$).
>
> **Step 2: Evaluate at $t/\tau_0 = 1.0$ ($t = 2.0\text{ s}$).**
> - Classical: $G_1(2.0) = 50\,e^{-1} = 18.39\text{ MPa}$ ($36.8\%$ of $E$).
> - Fractional: $G_{0.5}(2.0) = 50\,e^{1}\operatorname{erfc}(1.0) = 21.38\text{ MPa}$ ($42.8\%$ of $E$).
>
> **Step 3: Evaluate at $t/\tau_0 = 10.0$ ($t = 20.0\text{ s}$).**
> - Classical: $G_1(20.0) = 50\,e^{-10} = 0.0023\text{ MPa}$ ($0.005\%$ of $E$).
> - Fractional: $G_{0.5}(20.0) = 50\,e^{10}\operatorname{erfc}(\sqrt{10}) = 8.53\text{ MPa}$ ($17.1\%$ of $E$).
>
> Notice the crossover: at short times ($0.1\tau_0$), the fractional model relaxes **more** than the classical model ($72.4\%$ vs. $90.5\%$ remaining), whereas at long times ($10\tau_0$), the fractional model retains $17.1\%$ of its initial stress while the classical exponential model has decayed to zero.
>
> > [!success] Answer
> > At $t = 0.2\text{ s}$: classical $\boxed{45.24\text{ MPa}}$, fractional $\boxed{36.18\text{ MPa}}$.  
> > At $t = 2.0\text{ s}$: classical $\boxed{18.39\text{ MPa}}$, fractional $\boxed{21.38\text{ MPa}}$.  
> > At $t = 20.0\text{ s}$: classical $\boxed{0.0023\text{ MPa}}$, fractional $\boxed{8.53\text{ MPa}}$.

---

## 5. Frequency-domain viscoelasticity and engineering damping

### 5.1 Complex modulus, storage modulus, and loss factor

When a viscoelastic machine mount or damper undergoes steady-state sinusoidal strain $\varepsilon(t) = \varepsilon_0 e^{i\omega t}$ at angular frequency $\omega = 2\pi f$ ($\text{rad/s}$), the steady-state stress oscillates at the same frequency but leads the strain by a phase angle $\delta \in [0, \pi/2]$: $\sigma(t) = \sigma_0 e^{i(\omega t + \delta)}$. The ratio defines the **complex dynamic modulus** $E^*(i\omega)$ *(Mainardi 2010, Section 2.5; Bagley & Torvik 1983)*:

> [!info] Complex modulus and loss factor
> $$E^*(i\omega) = \frac{\tilde{\sigma}(i\omega)}{\tilde{\varepsilon}(i\omega)} = E'(\omega) + i\,E''(\omega)$$
>
> - **Storage modulus** $E'(\omega) = \operatorname{Re}[E^*(i\omega)]$: measures elastic energy stored and recovered per cycle ($\text{Pa}$).
> - **Loss modulus** $E''(\omega) = \operatorname{Im}[E^*(i\omega)]$: measures mechanical energy dissipated as heat per cycle ($\text{Pa}$).
> - **Loss factor:** $\tan\delta = \dfrac{E''(\omega)}{E'(\omega)}$, with phase lag $\delta = \arctan(E''/E')$.
> - **Energy dissipated per unit volume per cycle:** $\Delta W = \pi\,E''(\omega)\,\varepsilon_0^2$ ($\text{J/m}^3$ per cycle).
>
> *(Mainardi 2010, Section 2.5)*

### 5.2 Frequency response of the spring-pot and broadband damping

For steady-state harmonic excitation (equivalent to setting the lower terminal $a = -\infty$ so start-up transients have decayed), fractional differentiation multiplies $e^{i\omega t}$ by $(i\omega)^\alpha$. Writing $i = e^{i\pi/2}$ gives:
$$(i\omega)^\alpha = \omega^\alpha e^{i\alpha\pi/2} = \omega^\alpha\!\left(\cos\frac{\alpha\pi}{2} + i\sin\frac{\alpha\pi}{2}\right)$$

Substituting this into the Scott Blair spring-pot law $\sigma = c_\alpha D_t^\alpha\varepsilon$ yields:
$$E_{\text{sp}}^*(i\omega) = c_\alpha \omega^\alpha \cos\!\left(\frac{\alpha\pi}{2}\right) + i\,c_\alpha \omega^\alpha \sin\!\left(\frac{\alpha\pi}{2}\right)$$

Taking the ratio of loss to storage modulus cancels $\omega^\alpha$ completely:
$$\tan\delta_{\text{sp}} = \frac{E''(\omega)}{E'(\omega)} = \tan\!\left(\frac{\alpha\pi}{2}\right) = \text{constant}, \qquad \delta = \frac{\alpha\pi}{2}$$

This property resolves a classic failure of integer-order damping models. In a classical Kelvin-Voigt damper ($\sigma = E\varepsilon + \eta\dot{\varepsilon}$), $\tan\delta = \omega\eta/E$ increases linearly with frequency, predicting near-zero damping at low frequency and unrealistically rigid locking at high frequency. Real structural polymers and rubber isolators exhibit a nearly flat loss factor across wide frequency bands, which the spring-pot and Fractional Zener models capture directly with a single order parameter $\alpha$ *(Bagley & Torvik 1983; Mainardi 2010, Ch. 3)*.

For the **Fractional Kelvin-Voigt** model ($\sigma = E\varepsilon + c_\alpha D_t^\alpha\varepsilon$):
$$E'(\omega) = E + c_\alpha \omega^\alpha \cos\!\left(\frac{\alpha\pi}{2}\right), \qquad E''(\omega) = c_\alpha \omega^\alpha \sin\!\left(\frac{\alpha\pi}{2}\right)$$

For the **Fractional Zener** model ($E^*(i\omega) = \dfrac{E_0 + E_\infty (i\omega\tau_\sigma)^\alpha}{1 + (i\omega\tau_\sigma)^\alpha}$), decreasing $\alpha$ below $1$ lowers and widens the loss peak $\tan\delta(\omega)$ across several decades of frequency. This matches Dynamic Mechanical Analysis (DMA) master curves of real elastomers.

![[fc-05-frequency-response.webp|560]]
*Normalized storage ($E'$) and loss ($E''$) moduli (a) and loss factor $\tan\delta$ (b) across four decades of dimensionless frequency $\omega\tau_0$ for Classical Zener, Fractional Zener ($\alpha = 0.5$), pure spring-pot ($\alpha = 0.35$), and Classical Kelvin-Voigt models.*

### 5.3 The Bagley-Torvik fractional oscillator in vibration isolation

When a machine mass $m$ rests on a viscoelastic mount modeled by a Fractional Kelvin-Voigt element, Newton's second law yields the **Bagley-Torvik equation** *(Bagley & Torvik 1983; Podlubny 1999, Ch. 8)*:
$$m\,\ddot{x}(t) + c_\alpha\,{}_0^{\text{C}} D_t^{\alpha} x(t) + k\,x(t) = F(t)$$

For harmonic base or force excitation $F(t) = F_0 e^{i\omega t}$, the steady-state displacement amplitude is:
$$|X(i\omega)| = \frac{F_0}{\sqrt{\left(k - m\omega^2 + c_\alpha\omega^\alpha\cos\frac{\alpha\pi}{2}\right)^2 + \left(c_\alpha\omega^\alpha\sin\frac{\alpha\pi}{2}\right)^2}}$$

Notice that the fractional term contributes **both** an effective frequency-dependent stiffness increase $c_\alpha\omega^\alpha\cos(\alpha\pi/2)$ (which shifts the resonant frequency slightly upward) and an effective damping force $c_\alpha\omega^\alpha\sin(\alpha\pi/2)$.

> [!tip] Quick fact: Frequency-domain shortcut
> To convert any linear constant-coefficient fractional constitutive law or oscillator into the frequency domain, replace every ${}_0^{\text{C}} D_t^\alpha$ with $(i\omega)^\alpha = \omega^\alpha\left(\cos\frac{\alpha\pi}{2} + i\sin\frac{\alpha\pi}{2}\right)$, where $\omega = 2\pi f$ is in $\text{rad/s}$ and $\frac{\alpha\pi}{2}$ is in **radians** (equal to $90^\circ \cdot \alpha$).

> [!example] Worked Example 8. Dynamic moduli and heat dissipation of an elastomeric mount
> An elastomeric engine mount is modeled as a Fractional Kelvin-Voigt solid with static modulus $E = 8.0\text{ MPa}$, spring-pot parameter $c_\alpha = 1.6\text{ MPa}\cdot\text{s}^{0.4}$, and fractional order $\alpha = 0.4$. The mount operates under sinusoidal shear strain of amplitude $\varepsilon_0 = 0.02$ at frequency $f = 10\text{ Hz}$. Compute:
> (a) the storage modulus $E'$, loss modulus $E''$, and complex modulus magnitude $|E^*|$;
> (b) the loss factor $\tan\delta$ and phase angle $\delta$;
> (c) the mechanical energy dissipated as heat per unit volume per cycle $\Delta W$ in $\text{kJ/m}^3$ *(engineering application of Bagley & Torvik 1983)*.
>
> **Basis.** Convert $f$ to $\omega = 2\pi f$, evaluate $(i\omega)^{0.4} = \omega^{0.4}(\cos 36^\circ + i\sin 36^\circ)$, separate real and imaginary parts, and apply $\Delta W = \pi E'' \varepsilon_0^2$.
>
> **Step 1: Angular frequency and phase trig values.**
> $$\omega = 2\pi(10\text{ Hz}) = 62.8319\text{ rad/s}$$
> $$\omega^{0.4} = (62.8319)^{0.4} = 5.2393\text{ s}^{-0.4}$$
> $$\frac{\alpha\pi}{2} = \frac{0.4\pi}{2} = 0.2\pi\text{ rad} = 36^\circ$$
> $$\cos(36^\circ) = 0.80902, \qquad \sin(36^\circ) = 0.58779$$
>
> **Step 2: Storage modulus $E'$, loss modulus $E''$, and $|E^*|$.**
> $$E' = E + c_\alpha \omega^{0.4} \cos(36^\circ) = 8.0 + (1.6)(5.2393)(0.80902) = 8.0 + 6.7819 = 14.782\text{ MPa}$$
> $$E'' = c_\alpha \omega^{0.4} \sin(36^\circ) = (1.6)(5.2393)(0.58779) = 4.927\text{ MPa}$$
> $$|E^*| = \sqrt{(E')^2 + (E'')^2} = \sqrt{14.782^2 + 4.927^2} = 15.582\text{ MPa}$$
>
> **Step 3: Loss factor and phase angle.**
> $$\tan\delta = \frac{E''}{E'} = \frac{4.927}{14.782} = 0.3333$$
> $$\delta = \arctan(0.3333) = 18.44^\circ$$
>
> **Step 4: Cyclic energy dissipation per unit volume.**
> Note that $1\text{ MPa} = 1\text{ MJ/m}^3 = 1000\text{ kJ/m}^3$:
> $$\Delta W = \pi E'' \varepsilon_0^2 = \pi (4.9273\text{ MJ/m}^3)(0.02)^2 = 0.006192\text{ MJ/m}^3 = 6.192\text{ kJ/m}^3$$
>
> > [!success] Answer
> > (a) $E' = \boxed{14.78\text{ MPa}}$, $E'' = \boxed{4.93\text{ MPa}}$, $|E^*| = \boxed{15.58\text{ MPa}}$.  
> > (b) $\tan\delta = \boxed{0.333}$, $\delta = \boxed{18.44^\circ}$.  
> > (c) $\Delta W = \boxed{6.19\text{ kJ/m}^3\text{ per cycle}}$.

---

## 6. Self-checks

> [!question]- 1. Compute ${}_0 I_t^{1/2}\!\left(t^{1/2}\right)$ and simplify the constant coefficient.
> > [!success]- Answer
> > Using the power rule with $\mu = 1/2$ and $\alpha = 1/2$:
> > $${}_0 I_t^{1/2}\!\left(t^{1/2}\right) = \frac{\Gamma(3/2)}{\Gamma(2)}\,t^{1/2 + 1/2} = \frac{\sqrt{\pi}/2}{1}\,t = \frac{\sqrt{\pi}}{2}\,t \approx 0.8862\,t$$

> [!question]- 2. For $f(t) = 5$, what are ${}_0^{\text{C}} D_t^{1/2}(5)$ and ${}_0^{\text{RL}} D_t^{1/2}(5)$? Why do they differ?
> > [!success]- Answer
> > ${}_0^{\text{C}} D_t^{1/2}(5) = 0$ because Caputo differentiates first ($f'(t) = 0$) and then integrates. ${}_0^{\text{RL}} D_t^{1/2}(5) = \dfrac{5}{\Gamma(1/2)} t^{-1/2} = \dfrac{5}{\sqrt{\pi t}}$ because RL integrates first (producing a $t^{1/2}$ ramp) and differentiates second.

> [!question]- 3. Why does a viscoelastic elastomer modeled by ${}_0^{\text{C}} D_t^\alpha y + \lambda y = 0$ ($0 < \alpha < 1$) retain more residual stress at $t = 10\tau_0$ than a classical Maxwell solid ($\alpha = 1$)?
> > [!success]- Answer
> > The classical solution $e^{-t/\tau_0}$ decays exponentially ($e^{-10} \approx 4.5 \times 10^{-5}$), whereas the Mittag-Leffler solution $E_\alpha(-(t/\tau_0)^\alpha)$ transitions at large times to a slow algebraic power-law tail $\sim [\Gamma(1-\alpha)(t/\tau_0)^\alpha]^{-1}$. That algebraic tail preserves long-term loading memory.

> [!question]- 4. What are the SI units of the spring-pot parameter $c_\alpha$ in $\sigma(t) = c_\alpha\,{}_0^{\text{C}} D_t^\alpha \varepsilon(t)$? Verify the limiting cases $\alpha = 0$ and $\alpha = 1$.
> > [!success]- Answer
> > Since strain $\varepsilon$ is dimensionless and $D_t^\alpha$ has units of $\text{s}^{-\alpha}$, $c_\alpha$ has units of $\text{Pa}\cdot\text{s}^\alpha$. At $\alpha = 0$, this reduces to $\text{Pa}$ (elastic modulus $E$). At $\alpha = 1$, this reduces to $\text{Pa}\cdot\text{s}$ (dynamic viscosity $\eta$).

> [!question]- 5. A pure Scott Blair spring-pot has order $\alpha = 0.5$. What is its phase angle $\delta$ and loss factor $\tan\delta$ at $f = 1\text{ Hz}$ and at $f = 100\text{ Hz}$?
> > [!success]- Answer
> > For a pure spring-pot, $\delta = \dfrac{\alpha\pi}{2} = \dfrac{0.5\pi}{2} = 45^\circ$ and $\tan\delta = \tan 45^\circ = 1.0$ at **both** $1\text{ Hz}$ and $100\text{ Hz}$ because $\omega^\alpha$ cancels in the ratio $E''/E'$.

> [!question]- 6. Is $J(t) = 1/G(t)$ true for a Scott Blair spring-pot with $0 < \alpha < 1$?
> > [!success]- Answer
> > No. Multiplying $G(t) = \dfrac{c_\alpha t^{-\alpha}}{\Gamma(1-\alpha)}$ by $J(t) = \dfrac{t^\alpha}{c_\alpha \Gamma(1+\alpha)}$ gives $G(t)J(t) = \dfrac{1}{\Gamma(1-\alpha)\Gamma(1+\alpha)} = \dfrac{\sin(\pi\alpha)}{\pi\alpha} < 1$. Only a pure elastic spring ($\alpha = 0$) satisfies $G(t)J(t) = 1$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

*(Note: Fractional calculus is an optional enrichment topic outside the standard PRC MESL board syllabus. The four patterns below organize its core calculations into the same 3-minute workflow used across the Calculus 2 packs.)*

### Pattern 1: Fractional integral or derivative of a polynomial $\sum c_k t^{\mu_k}$
- **Spot it:** Prompt gives $f(t) = c_0 + c_1 t + c_2 t^2 + \dots$, order $\alpha \in (0, 1)$, and asks for ${}_0 I_t^\alpha$, ${}_0^{\text{RL}} D_t^\alpha$, or ${}_0^{\text{C}} D_t^\alpha$.
- **3-Minute Steps:**
  1. Check the operator type: integral uses $+\alpha$ in the denominator and exponent; derivative uses $-\alpha$.
  2. Apply $\dfrac{\Gamma(\mu+1)}{\Gamma(\mu \pm \alpha + 1)} t^{\mu \pm \alpha}$ term by term for $\mu > 0$.
  3. Handle the constant term $c_0$ separately: $0$ for Caputo derivative, $\dfrac{c_0}{\Gamma(1-\alpha)} t^{-\alpha}$ for RL derivative, $\dfrac{c_0}{\Gamma(1+\alpha)} t^{\alpha}$ for RL integral.
  4. Reduce half-integer Gammas using $\Gamma(1/2) = \sqrt{\pi}$ and $\Gamma(z+1) = z\,\Gamma(z)$.
- **Traps & conventions:** Do not set ${}_0^{\text{RL}} D_t^\alpha(c_0) = 0$; confirm whether the lower terminal is $a = 0$.
- **Sanity check:** Setting $\alpha \to 0$ must recover $f(t)$; setting $\alpha \to 1$ must recover $\int_0^t f$ (integral) or $f'(t)$ (derivative).

### Pattern 2: Solving a linear Caputo FDE by Laplace transform
- **Spot it:** Equation of the form ${}_0^{\text{C}} D_t^\alpha y + \lambda y = g(t)$ ($0 < \alpha \le 1$) with $y(0) = y_0$.
- **3-Minute Steps:**
  1. Replace ${}_0^{\text{C}} D_t^\alpha y$ with $s^\alpha Y(s) - s^{\alpha - 1} y_0$.
  2. Solve algebraically for $Y(s)$.
  3. Match terms to $\mathcal{L}\{t^{\beta-1} E_{\alpha,\beta}(-\lambda t^\alpha)\} = \dfrac{s^{\alpha-\beta}}{s^\alpha + \lambda}$ (for homogeneous decay, $\beta = 1$).
  4. For $\alpha = 0.5$, evaluate numerically using $E_{0.5}(-x) = e^{x^2}\operatorname{erfc}(x)$ or series partial sums for small $x$.
- **Traps & conventions:** Never replace $E_\alpha(-\lambda t^\alpha)$ with the stretched exponential $e^{-\lambda t^\alpha}$; they disagree sharply at large $t$.
- **Sanity check:** At $t = 0$, $E_\alpha(0) = 1$, so $y(0)$ must match the given initial condition.

### Pattern 3: Time-domain creep and relaxation of spring-pot and Fractional Maxwell/KV models
- **Spot it:** Step stress $\sigma_0$ (creep) or step strain $\varepsilon_0$ (relaxation) applied to a spring-pot ($c_\alpha, \alpha$) or spring + spring-pot network.
- **3-Minute Steps:**
  1. Identify the viscoelastic arrangement and compute $\tau_0 = (c_\alpha / E)^{1/\alpha}$ if a spring $E$ is present.
  2. For pure spring-pot: $\varepsilon(t) = \dfrac{\sigma_0 t^\alpha}{c_\alpha \Gamma(1+\alpha)}$ (creep) and $\sigma(t) = \dfrac{\varepsilon_0 c_\alpha t^{-\alpha}}{\Gamma(1-\alpha)}$ (relaxation).
  3. For Fractional Maxwell relaxation: $\sigma(t) = \varepsilon_0 E\,E_\alpha(-(t/\tau_0)^\alpha)$.
  4. Carry units $\text{Pa}\cdot\text{s}^\alpha$ carefully so $t^\alpha$ cancels $\text{s}^\alpha$.
- **Traps & conventions:** Swapping $\Gamma(1-\alpha)$ and $\Gamma(1+\alpha)$ between relaxation and creep; assuming $J(t) = 1/G(t)$.
- **Sanity check:** Relaxation modulus $G(t)$ must decrease with $t$; creep compliance $J(t)$ must increase with $t$; $G(t)J(t) \le 1$.

### Pattern 4: Frequency-domain complex modulus and cyclic damping
- **Spot it:** Sinusoidal strain $\varepsilon_0 e^{i\omega t}$ at frequency $f$ (Hz) or $\omega$ (rad/s) asking for $E'$, $E''$, $\tan\delta$, or $\Delta W$.
- **3-Minute Steps:**
  1. Convert $f$ (Hz) to $\omega = 2\pi f$ ($\text{rad/s}$).
  2. Compute $\omega^\alpha$, $\cos(\alpha\pi/2) = \cos(90^\circ\alpha)$, and $\sin(\alpha\pi/2) = \sin(90^\circ\alpha)$.
  3. Substitute $(i\omega)^\alpha$ into $E^*(i\omega)$ and split real ($E'$) and imaginary ($E''$) parts.
  4. Compute $\tan\delta = E''/E'$ and $\Delta W = \pi E'' \varepsilon_0^2$.
- **Traps & conventions:** Plugging $f$ directly instead of $\omega = 2\pi f$; evaluating $\cos(\alpha\pi/2)$ in degree mode instead of radians.
- **Sanity check:** For $0 < \alpha < 1$, both $E'$ and $E''$ must be positive, and $0^\circ < \delta \le 90^\circ \cdot \alpha$ for Fractional Kelvin-Voigt.

---

## Appendix A. Formula sheet

### Fractional integrals and derivatives ($m - 1 < \alpha < m$, $a = 0$)

| Quantity | Formula | Conditions / Units |
|---|---|---|
| Cauchy $n$-fold integral | $I^n f(t) = \dfrac{1}{(n-1)!}\displaystyle\int_0^t (t-\tau)^{n-1} f(\tau)\,d\tau$ | $n \in \mathbb{Z}^+$ |
| RL fractional integral | ${}_0 I_t^\alpha f(t) = \dfrac{1}{\Gamma(\alpha)}\displaystyle\int_0^t (t-\tau)^{\alpha-1} f(\tau)\,d\tau$ | $\alpha > 0$ |
| Power rule (RL integral) | ${}_0 I_t^\alpha (t^\mu) = \dfrac{\Gamma(\mu+1)}{\Gamma(\mu+\alpha+1)} t^{\mu+\alpha}$ | $\mu > -1$, $\alpha > 0$ |
| Semigroup property | ${}_0 I_t^\alpha({}_0 I_t^\beta f) = {}_0 I_t^{\alpha+\beta} f$ | $\alpha, \beta > 0$ |
| RL fractional derivative | ${}_0^{\text{RL}} D_t^\alpha f(t) = \dfrac{d^m}{dt^m}\!\left[{}_0 I_t^{m-\alpha} f(t)\right]$ | $m = \lceil\alpha\rceil$ |
| Caputo fractional derivative | ${}_0^{\text{C}} D_t^\alpha f(t) = {}_0 I_t^{m-\alpha}\!\left[f^{(m)}(t)\right]$ | $m = \lceil\alpha\rceil$ |
| Caputo-RL bridge ($0<\alpha<1$) | ${}_0^{\text{C}} D_t^\alpha f(t) = {}_0^{\text{RL}} D_t^\alpha f(t) - \dfrac{f(0)}{\Gamma(1-\alpha)} t^{-\alpha}$ | $0 < \alpha < 1$ |
| Power rule (RL & Caputo) | $D_t^\alpha (t^\mu) = \dfrac{\Gamma(\mu+1)}{\Gamma(\mu-\alpha+1)} t^{\mu-\alpha}$ | $\mu > m - 1$ |
| Grunwald-Letnikov weights | $w_0 = 1$, $w_k = \left(1 - \dfrac{\alpha+1}{k}\right) w_{k-1}$ | Step size $h$ |

### Mittag-Leffler functions and Laplace transforms

| Quantity | Formula | Domain / Notes |
|---|---|---|
| Two-parameter Mittag-Leffler | $E_{\alpha,\beta}(z) = \displaystyle\sum_{k=0}^{\infty} \dfrac{z^k}{\Gamma(\alpha k + \beta)}$ | $\alpha > 0$, $R = \infty$ |
| Half-order identity | $E_{1/2}(-x) = e^{x^2}\operatorname{erfc}(x)$ | $x \ge 0$ |
| Long-time asymptote | $E_\alpha(-\lambda t^\alpha) \sim \dfrac{1}{\lambda\,\Gamma(1-\alpha)\,t^\alpha}$ | $0 < \alpha < 1$, $t \to \infty$ |
| Laplace of RL integral | $\mathcal{L}\{{}_0 I_t^\alpha f(t)\} = s^{-\alpha} F(s)$ | $\alpha > 0$ |
| Laplace of Caputo derivative | $\mathcal{L}\{{}_0^{\text{C}} D_t^\alpha f(t)\} = s^\alpha F(s) - s^{\alpha-1} f(0)$ | $0 < \alpha \le 1$ |
| Laplace of Mittag-Leffler | $\mathcal{L}\{t^{\beta-1} E_{\alpha,\beta}(-\lambda t^\alpha)\} = \dfrac{s^{\alpha-\beta}}{s^\alpha + \lambda}$ | $|s| > |\lambda|^{1/\alpha}$ |

### Viscoelastic models and dynamic moduli ($0 < \alpha \le 1$)

| Quantity | Formula | SI Units |
|---|---|---|
| Scott Blair spring-pot | $\sigma(t) = c_\alpha\,{}_0^{\text{C}} D_t^\alpha \varepsilon(t)$, $c_\alpha = E\tau_0^\alpha$ | $\sigma$: $\text{Pa}$; $c_\alpha$: $\text{Pa}\cdot\text{s}^\alpha$ |
| Spring-pot relaxation & creep | $G(t) = \dfrac{c_\alpha t^{-\alpha}}{\Gamma(1-\alpha)}$, $J(t) = \dfrac{t^\alpha}{c_\alpha \Gamma(1+\alpha)}$ | $G$: $\text{Pa}$; $J$: $\text{Pa}^{-1}$ |
| Fractional Maxwell $G(t), J(t)$ | $G(t) = E\,E_\alpha(-(t/\tau_0)^\alpha)$, $J(t) = \dfrac{1}{E}\!\left[1 + \dfrac{(t/\tau_0)^\alpha}{\Gamma(1+\alpha)}\right]$ | $\tau_0 = (c_\alpha/E)^{1/\alpha}$ ($\text{s}$) |
| Fractional Kelvin-Voigt $J(t)$ | $J(t) = \dfrac{1}{E}\!\left[1 - E_\alpha(-(t/\tau_0)^\alpha)\right]$ | $\text{Pa}^{-1}$ |
| Harmonic fractional operator | $(i\omega)^\alpha = \omega^\alpha\!\left(\cos\dfrac{\alpha\pi}{2} + i\sin\dfrac{\alpha\pi}{2}\right)$ | $\omega = 2\pi f$ ($\text{rad/s}$) |
| Complex modulus & loss factor | $E^*(i\omega) = E'(\omega) + iE''(\omega)$, $\tan\delta = \dfrac{E''}{E'}$ | $E', E''$: $\text{Pa}$; $\tan\delta$: dimensionless |
| Cyclic heat dissipation | $\Delta W = \pi E''(\omega)\varepsilon_0^2$ | $\text{J/m}^3$ per cycle |

---

## Appendix B. Board traps

1. **Assuming ${}_0^{\text{RL}} D_t^\alpha(c) = 0$.** Only the Caputo derivative annihilates constants; the RL derivative of a constant $c$ is $\frac{c}{\Gamma(1-\alpha)} t^{-\alpha}$.
2. **Swapping $\Gamma(1-\alpha)$ and $\Gamma(1+\alpha)$ in spring-pot formulas.** Relaxation modulus $G(t)$ divides by $\Gamma(1-\alpha)$ (which exceeds $1$ for $0 < \alpha < 1$), while creep compliance $J(t)$ divides by $\Gamma(1+\alpha)$ (which is below $1$).
3. **Treating $E_\alpha(-\lambda t^\alpha)$ as a stretched exponential $e^{-\lambda t^\alpha}$.** They agree only to first order as $t \to 0^+$; for large $t$, $E_\alpha$ decays algebraically as $t^{-\alpha}$ whereas $e^{-\lambda t^\alpha}$ still decays exponentially.
4. **Assuming $J(t) = 1/G(t)$ in viscoelasticity.** Reciprocity holds in the Laplace domain ($s\tilde{G}(s) \cdot s\tilde{J}(s) = 1$), not pointwise in time; for a spring-pot, $G(t)J(t) = \frac{\sin(\pi\alpha)}{\pi\alpha} < 1$.
5. **Applying the classical product rule or chain rule to fractional derivatives.** Non-local operators obey an infinite Leibniz series, not $(fg)' = f'g + fg'$.
6. **Using $f$ (Hz) instead of $\omega = 2\pi f$ ($\text{rad/s}$) in $(i\omega)^\alpha$.** Omitting $(2\pi)^\alpha$ introduces an error factor of $(2\pi)^{0.4} \approx 2.09$ at $\alpha = 0.4$.
7. **Evaluating $\cos(\alpha\pi/2)$ with a calculator in degree mode.** Use radians for $\alpha\pi/2$, or convert explicitly to $90^\circ \cdot \alpha$.
8. **Misstating the units of $c_\alpha$.** Because $D_t^\alpha$ carries units of $\text{s}^{-\alpha}$, $c_\alpha$ has units of $\text{Pa}\cdot\text{s}^\alpha$, never plain $\text{Pa}$ or $\text{Pa}\cdot\text{s}$ when $0 < \alpha < 1$.
9. **Forgetting the integer ceiling $m = \lceil \alpha \rceil$ when $\alpha > 1$.** For $1 < \alpha < 2$, $m = 2$, so the Caputo Laplace transform contains **two** initial-condition terms: $s^\alpha F(s) - s^{\alpha-1} f(0) - s^{\alpha-2} f'(0)$.
10. **Violating thermodynamic admissibility in Fractional Zener fitting.** Fitting experimental data with $b_1 < a_1 b_0$ ($\tau_\varepsilon < \tau_\sigma$) produces negative loss modulus $E'' < 0$ and non-physical energy generation.

---

## Appendix C. Source index

### Authoritative engineering and mathematical references

| Reference | Chapters / Pages | Sections in this pack |
|---|---|---|
| Podlubny, I., *Fractional Differential Equations* (Academic Press, 1999) | Ch. 1 (Mittag-Leffler), Ch. 2 (RL, Caputo, GL, Laplace), Ch. 7 (numerical GL), Ch. 8 (Bagley-Torvik) | Sections 1, 2, 3, 5; Examples 1, 2, 3, 4 |
| Mainardi, F., *Fractional Calculus and Waves in Linear Viscoelasticity* (Imperial College Press, 2010; 2nd ed. World Scientific, 2022) | Ch. 1 (fractional relaxation), Ch. 2 (Boltzmann superposition, complex moduli), Ch. 3 (spring-pot, fractional Maxwell, Kelvin-Voigt, Zener), Appendices A & E | Sections 1, 3, 4, 5; Examples 5, 6, 7 |
| Oldham, K. B. & Spanier, J., *The Fractional Calculus* (Academic Press, 1974) | Ch. 3 (RL & GL definitions), Ch. 4-5 (power functions & differintegration rules) | Sections 1, 2 |
| Bagley, R. L. & Torvik, P. J., *J. Rheol.* 27(3), 201-210 (1983) | Thermodynamic admissibility, molecular Rouse basis for fractional viscoelasticity, fractional oscillator | Sections 4, 5; Example 8 |
| Diethelm, K., *The Analysis of Fractional Differential Equations* (Springer, 2010) | Ch. 2 (RL integrals & semigroup), Ch. 3 (Caputo derivatives), Ch. 7 (Laplace transforms) | Sections 1, 2, 3 |

### Figures index (`Images/`)

| Figure file | Section | Content and data basis |
|---|---|---|
| `fc-01-memory-kernel.webp` | Section 1.3 | Power-law memory kernel $K_\alpha(u) = u^{\alpha-1}/\Gamma(\alpha)$ ($\alpha = 0.25, 0.5, 0.75, 1.0$) vs. exponential $e^{-u}$ on linear and log-log scales |
| `fc-02-fractional-derivatives.webp` | Section 2.2 | Fractional derivative interpolation on $t^2$ ($\alpha \in [0, 1]$) and RL vs. Caputo split on $f(t) = 1$ |
| `fc-03-mittag-leffler-relaxation.webp` | Section 3.2 | Mittag-Leffler relaxation $E_\alpha(-(t/\tau_0)^\alpha)$ vs. $e^{-t/\tau_0}$ on linear and log-log scales with $t^{-\alpha}$ asymptote |
| `fc-04-viscoelastic-models.webp` | Section 4.3 | Normalized stress relaxation $G(t)/E$ and creep compliance $E\,J(t)$ for Classical and Fractional Maxwell, Kelvin-Voigt, and spring-pot models |
| `fc-05-frequency-response.webp` | Section 5.2 | Storage modulus $E'$, loss modulus $E''$, and loss factor $\tan\delta$ across four frequency decades for Zener, spring-pot, and Kelvin-Voigt models |
