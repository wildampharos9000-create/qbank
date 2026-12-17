---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Probability & statistics"
subtopic:
  - Random Variables
  - Discrete Distributions
  - Continuous Distributions
  - Joint Distributions
concepts:
  - discrete and continuous random variables
  - probability mass function (PMF) and probability density function (PDF)
  - cumulative distribution function (CDF) and quantiles
  - mathematical expectation, variance, moments and LOTUS
  - moment generating functions (MGF)
  - Chebyshev's theorem
  - discrete uniform, Bernoulli, binomial and multinomial distributions
  - hypergeometric, geometric and negative binomial distributions
  - Poisson process scaling and Poisson approximation
  - continuous uniform, normal and lognormal distributions
  - inverse normal quantile design and continuity correction
  - exponential, gamma, Erlang and Weibull reliability distributions
  - joint, marginal and conditional continuous PDFs
  - linear combinations of random variables and tolerance stack-up
sources:
  - "Walpole, Myers, Myers & Ye, Probability & Statistics for Engineers & Scientists, 9th ed., Ch. 3-7 (pp. 81-228)"
  - "Montgomery & Runger, Applied Statistics and Probability for Engineers, 7th ed., Ch. 3-5 (pp. 58-190)"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 11 (pp. 305-316)"
  - "AERC Mathematics (Algebra) Day 04 (pp. 1-4)"
status: unread
board-subject: MESL
tags:
  - engineering-data-analysis
  - random-variables
  - probability-distributions
  - reliability
  - reading-pack
needs:
  - "[[Probability & statistics]]"
  - "[[Foundations of Integration]]"
---
# Random Variables and Discrete-Continuous Probability Distributions

> [!abstract] Overview
> - **Section 1** formalizes discrete and continuous random variables, connects PMFs, PDFs, and CDFs through the Fundamental Theorem of Calculus, and computes normalization constants and quantiles (Worked Example 1).
> - **Section 2** develops mathematical expectation, the Law of the Unconscious Statistician, variance, Moment Generating Functions (MGFs), and Chebyshev's distribution-free bound (Worked Example 2).
> - **Section 3** builds the discrete distribution family from Bernoulli trials to Binomial, Multinomial, Hypergeometric, Geometric, Negative Binomial, and scaled Poisson processes (Worked Examples 3 and 4).
> - **Section 4** covers Continuous Uniform, Normal (including inverse quantile design), Normal approximation with continuity correction, and Lognormal distributions (Worked Example 5).
> - **Section 5** derives waiting-time and reliability models: Exponential, Gamma, Erlang, and Weibull distributions with hazard-rate interpretation (Worked Example 6).
> - **Section 6** extends joint probability to continuous bivariate PDFs, non-rectangular support traps, transformations, and linear combinations for mechanical tolerance stack-up (Worked Examples 7 and 8).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Walpole, Myers, Myers and Ye, *Probability & Statistics for Engineers & Scientists* (9th ed., Ch. 3 to 7, pp. 81 to 228), cited as *(Walpole 9e, Ch. n, p. m)*; Montgomery and Runger, *Applied Statistics and Probability for Engineers* (7th ed., Ch. 3 to 5, pp. 58 to 190), cited as *(Montgomery 7e, Ch. n, p. m)*; Roger S. Capote and Joel A. Mandawe, *Complete Engineering Mathematics & Sciences* (Ch. 11, pp. 305 to 316), cited as *(Capote & Mandawe p. m)*; and Alcorcon Engineering Review Center handout *Mathematics (Algebra) Day 04* (pp. 1 to 4), cited as *(AERC Day 04, p. m)*.

**How to read this pack.** Sections 1 and 2 establish the calculus machinery of probability functions and moments. Sections 3 through 5 catalog the discrete, Gaussian, and reliability distributions used in engineering problems. Section 6 combines multiple random variables for joint analysis and tolerance stack-up. Read Sections 1 and 2 first because every subsequent distribution reuses their integral and expectation rules.

**Assumed background.** Counting rules, Kolmogorov axioms, conditional probability, and introductory discrete and normal summaries from [[Probability & statistics]]; definite integrals as area under a curve, the Fundamental Theorem of Calculus, and $u$-substitution from [[Foundations of Integration]]. Sampling distributions, confidence intervals, hypothesis tests, and regression follow in [[Statistical inference, regression & DOE]].

## 1. Random variables, probability functions and cumulative distribution functions

In [[Probability & statistics]], probabilities were assigned directly to events such as drawing a defective valve or rolling a sum of seven. Engineering analysis requires numbers that can be integrated, differentiated, and summed across assemblies. A **random variable** translates every outcome $\omega$ in a sample space $S$ into a real number $X(\omega)$, turning a probability model on abstract events into a function on the real line. *(Walpole 9e, Ch. 3.1, pp. 81-83; Montgomery 7e, Ch. 3.1, pp. 58-59)*

> [!info] Random Variable
> A **random variable** $X$ is a real-valued function $X: S \to \mathbb{R}$ that assigns a unique real number to each outcome in a sample space $S$.
>
> Convention uses uppercase letters ($X, Y, T$) for the random variable itself and lowercase letters ($x, y, t$) for specific numerical values it can take.
>
> - **Discrete random variable:** its set of possible values (its **support**) is finite or countably infinite, such as $\{0, 1, 2, \dots\}$.
> - **Continuous random variable:** its support contains an interval of real numbers, such as machined shaft diameters in $[49.90, 50.10]\text{ mm}$ or bearing lifetimes in $(0, \infty)$.
>
> *(Walpole 9e, Ch. 3.1, pp. 82-83)*

### 1.1 Discrete PMF and step-function CDF

For a discrete random variable $X$, probability mass sits at isolated points. The **probability mass function (PMF)** $p(x) = P(X = x)$ satisfies two requirements: $p(x) \ge 0$ for all $x$, and $\sum_{\text{all } x} p(x) = 1$.

Accumulating probability from $-\infty$ up to $x$ produces the **cumulative distribution function (CDF)**:

$$F(x) = P(X \le x) = \sum_{t \le x} p(t)$$

Because a discrete variable only gains probability at its support points $x_1 < x_2 < \cdots$, the graph of $F(x)$ is a **right-continuous step function** that stays flat between support points and jumps vertically by $p(x_i)$ at each $x_i$. Consequently, you can recover any individual probability mass directly from the CDF:

$$p(x_i) = F(x_i) - F(x_{i-1})$$

Interval probabilities require strict attention to endpoints: $P(a < X \le b) = F(b) - F(a)$, whereas $P(a \le X \le b) = F(b) - F(a) + p(a)$. *(Walpole 9e, Ch. 3.2, pp. 84-86; Montgomery 7e, Ch. 3.3, pp. 64-65)*

### 1.2 Continuous PDF, smooth CDF and the FTC bridge

For a continuous random variable $X$, an uncountable infinity of values lies inside any interval $[a, b]$. Assigning a positive probability to every single point would make the total sum diverge to infinity. Therefore, the probability of hitting any exact point is zero:

$$P(X = c) = 0 \implies P(a \le X \le b) = P(a < X < b) = P(a \le X < b) = P(a < X \le b)$$

Instead of point masses, probability is distributed continuously across the real line with a **probability density function (PDF)** $f(x)$ whose units are $(\text{units of } X)^{-1}$ so that $f(x)\,dx$ is dimensionless probability. *(Walpole 9e, Ch. 3.3, pp. 87-90; Montgomery 7e, Ch. 4.2, pp. 103-106)*

> [!info] Probability Density Function (PDF) and Continuous CDF
> A function $f(x)$ is a valid **probability density function** for a continuous random variable $X$ if and only if:
> $$f(x) \ge 0 \text{ for all } x \in \mathbb{R}, \qquad \int_{-\infty}^{\infty} f(x)\,dx = 1$$
>
> Probability over an interval $[a, b]$ is the definite integral (area under $f(x)$):
> $$P(a \le X \le b) = \int_{a}^{b} f(x)\,dx = F(b) - F(a)$$
>
> The **cumulative distribution function** is $F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,dt$. By Part 1 of the Fundamental Theorem of Calculus ([[Foundations of Integration]]), wherever $f(x)$ is continuous:
> $$f(x) = \frac{dF(x)}{dx}$$
>
> *(Walpole 9e, Ch. 3.3, pp. 87-90; Montgomery 7e, Ch. 4.3, pp. 107-109)*

> [!tip] Quick fact
> - **Density can exceed 1:** $f(x)$ is a probability *density* (probability per unit width), not a probability. For example, $f(x) = 4$ on $[0, 0.25]$ is completely valid because $f(x) \ge 0$ and $\int_0^{0.25} 4\,dx = 1$.
> - **CDF properties (discrete and continuous):** $F(x)$ is always non-decreasing, $0 \le F(x) \le 1$, $\lim_{x \to -\infty} F(x) = 0$, and $\lim_{x \to +\infty} F(x) = 1$.
> - **Quantiles and median:** the $p$-th quantile $x_p$ satisfies $F(x_p) = p$. Setting $p = 0.50$ gives the **median** $\tilde{x}$ of a continuous distribution. *(Montgomery 7e, Ch. 4.3, p. 108)*

![[rv-01-pmf-pdf-cdf-bridge.webp|480]]
*Figure 1.1: (a) Discrete Binomial PMF $p(x)$ and its right-continuous step CDF $F(x)$ showing jump height $p(2)$; (b) continuous PDF $f(x) = \frac{3}{4}x(2-x)$ and smooth CDF $F(x)$ from Worked Example 1 with shaded probability area $P(0.5 \le X \le 1.5) = 0.6875$. (Walpole 9e, Ch. 3.2-3.3)*

> [!example] Worked Example 1. Normalization Constant, CDF and Median of a Continuous PDF (Walpole 9e, Ch. 3.3 Style)
> The radial alignment error $X$ (in millimeters) of a stamped bracket follows the density function $f(x) = k\,x(2 - x)$ for $0 \le x \le 2$, and $f(x) = 0$ elsewhere.
> **(a)** Find the normalization constant $k$.
> **(b)** Derive the cumulative distribution function $F(x)$ for all real $x$.
> **(c)** Compute $P(0.5 \le X \le 1.5)$ and verify the median of $X$.
>
> **Basis:** Normalization condition $\int_{-\infty}^{\infty} f(x)\,dx = 1$ and FTC integration from [[Foundations of Integration]].
>
> **Part (a): Normalization constant $k$**
> $$\int_{0}^{2} k\,x(2 - x)\,dx = k \int_{0}^{2} (2x - x^2)\,dx = k \left[ x^2 - \frac{x^3}{3} \right]_{0}^{2} = k \left( 4 - \frac{8}{3} \right) = \frac{4}{3}k$$
> Setting $\frac{4}{3}k = 1$ gives $k = \frac{3}{4} = 0.75\text{ mm}^{-3}$.
>
> **Part (b): Cumulative distribution function $F(x)$**
> For $0 \le x \le 2$:
> $$F(x) = \int_{0}^{x} \frac{3}{4}(2t - t^2)\,dt = \frac{3}{4} \left[ t^2 - \frac{t^3}{3} \right]_{0}^{x} = \frac{3}{4}x^2 - \frac{1}{4}x^3$$
> Complete piecewise CDF: $F(x) = 0$ for $x < 0$; $F(x) = 0.75x^2 - 0.25x^3$ for $0 \le x \le 2$; and $F(x) = 1$ for $x > 2$.
>
> **Part (c): Interval probability and median (Figure 1.1b)**
> $F(1.5) = 0.75(1.5)^2 - 0.25(1.5)^3 = 1.6875 - 0.84375 = 0.84375$
> $F(0.5) = 0.75(0.5)^2 - 0.25(0.5)^3 = 0.1875 - 0.03125 = 0.15625$
> $P(0.5 \le X \le 1.5) = F(1.5) - F(0.5) = 0.84375 - 0.15625 = 0.6875$
> Check median at $x = 1.0\text{ mm}$: $F(1.0) = 0.75(1)^2 - 0.25(1)^3 = 0.50$. Because $f(x)$ is symmetric about $x = 1.0\text{ mm}$, the median is $\tilde{x} = 1.0\text{ mm}$.
>
> > [!success] Answer
> > **(a)** $k = 3/4 = 0.75\text{ mm}^{-3}$
> > **(b)** $F(x) = 0.75x^2 - 0.25x^3$ on $[0, 2]$ ($0$ below $0$, $1$ above $2$)
> > **(c)** $P(0.5 \le X \le 1.5) = 0.6875$; median $\tilde{x} = 1.0\text{ mm}$
>
> *(Walpole 9e, Ch. 3.3, pp. 88-90)*

## 2. Mathematical expectation, moments, variance and Chebyshev's theorem

A distribution contains complete information about $X$, yet engineering decisions usually depend on summary numbers: the long-run average load, the variance of a machined tolerance, or a worst-case probability bound. In mechanics, the centroid of a thin plate is the first moment of its mass distribution divided by total mass, and the moment of inertia is the second central moment. Probability uses the exact same integral structure, with total "mass" already normalized to $1$. *(Walpole 9e, Ch. 4.1-4.2, pp. 111-125)*

### 2.1 Expectation, LOTUS and variance

For any function $g(X)$ of a random variable $X$, the **Law of the Unconscious Statistician (LOTUS)** computes $E[g(X)]$ directly from the distribution of $X$ without deriving the distribution of $Y = g(X)$ first:

$$E[g(X)] = \begin{cases} \displaystyle\sum_{\text{all } x} g(x)\,p(x) & \text{(discrete)} \\[8pt] \displaystyle\int_{-\infty}^{\infty} g(x)\,f(x)\,dx & \text{(continuous)} \end{cases}$$

Setting $g(X) = X$ gives the **mean** $\mu = E[X]$ (the first raw moment). Setting $g(X) = (X - \mu)^2$ gives the **variance** $\sigma^2 = \text{Var}(X)$ (the second central moment). Expanding $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$ and applying linearity yields the computational shortcut:

$$\sigma^2 = \text{Var}(X) = E\bigl[(X - \mu)^2\bigr] = E[X^2] - \mu^2, \qquad \sigma = \sqrt{\sigma^2}$$

*(Walpole 9e, Ch. 4.1-4.2, pp. 113-122; Montgomery 7e, Ch. 4.4, pp. 110-112)*

> [!tip] Quick fact
> - **Linear transformation rules:** for any constants $a$ and $b$, $E[aX + b] = aE[X] + b$, $\text{Var}(aX + b) = a^2\text{Var}(X)$, and $\text{SD}(aX + b) = |a|\,\sigma_X$.
> - **Nonlinear trap:** $E[g(X)] \neq g(E[X])$ in general. For instance, $E[X^2] = \sigma^2 + \mu^2 > (E[X])^2$ whenever $\sigma > 0$.
> - **Skewness:** the standardized third central moment $\gamma_1 = E[(X-\mu)^3]/\sigma^3$ measures asymmetry ($\gamma_1 = 0$ for symmetric curves, $\gamma_1 > 0$ right-skewed, $\gamma_1 < 0$ left-skewed).

### 2.2 Moment generating functions (MGFs)

When computing higher moments directly by integration becomes tedious, or when proving that the sum of independent random variables stays in the same family, engineers use the **moment generating function**.

> [!info] Moment Generating Function (MGF)
> The **moment generating function** of a random variable $X$ is defined for $t$ in an open interval around $0$ as:
> $$M_X(t) = E[e^{tX}] = \begin{cases} \sum_x e^{tx} p(x) & \text{(discrete)} \\ \int_{-\infty}^{\infty} e^{tx} f(x)\,dx & \text{(continuous)} \end{cases}$$
>
> Expanding $e^{tX} = 1 + tX + \frac{t^2 X^2}{2!} + \cdots$ shows that differentiating $k$ times and evaluating at $t = 0$ extracts the $k$-th raw moment:
> $$E[X^k] = \left.\frac{d^k M_X(t)}{dt^k}\right|_{t=0}$$
>
> *(Walpole 9e, Ch. 7.3, pp. 216-222; Montgomery 7e, Appendix B)*

Two theorems make MGFs practical:
1. **Uniqueness:** if two random variables have the same MGF in an interval containing $0$, they have the exact same probability distribution.
2. **Independent sums:** if $X_1, X_2, \dots, X_n$ are independent, then $M_{X_1 + \cdots + X_n}(t) = M_{X_1}(t) M_{X_2}(t) \cdots M_{X_n}(t)$. Multiplying exponential MGFs immediately proves that sums of independent Poisson, Binomial (same $p$), Gamma (same scale $\beta$), and Normal variables remain inside the same distribution family. *(Walpole 9e, Ch. 7.3, pp. 219-221)*

### 2.3 Chebyshev's theorem

The Empirical Rule ($68\%$–$95\%$–$99.7\%$) from [[Probability & statistics]] applies only to bell-shaped normal curves. When a distribution's shape is unknown or strongly skewed, **Chebyshev's theorem** supplies a distribution-free lower bound on probability within $k$ standard deviations of the mean:

$$P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2} \qquad (k > 1)$$

Equivalently, the tail probability outside $k$ standard deviations never exceeds $1/k^2$: $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$. For $k = 2$, at least $1 - 1/4 = 75\%$ of any distribution lies within $\mu \pm 2\sigma$; for $k = 3$, at least $1 - 1/9 = 88.89\%$ lies within $\mu \pm 3\sigma$. Because Chebyshev's bound holds for every distribution with finite variance, it is always conservative compared to the Normal curve (Figure 2.1b). *(Walpole 9e, Ch. 4.4, pp. 136-138)*

![[rv-02-moments-and-chebyshev.webp|480]]
*Figure 2.1: (a) Expectation $\mu = 1.50\text{ mm}$ as the center-of-mass fulcrum for the left-skewed wear-depth PDF $f(x) = \frac{3}{8}x^2$ in Worked Example 2; (b) Chebyshev's distribution-free lower bound $1 - 1/k^2$ compared with the Normal probability within $\mu \pm k\sigma$. (Walpole 9e, Ch. 4.1, 4.4)*

> [!example] Worked Example 2. Continuous Moments, Linear Cost Scaling and Chebyshev Bound (Walpole 9e, Ch. 4.2 & 4.4 Style)
> The brake-pad wear depth $X$ (in millimeters) after 20,000 km has the PDF $f(x) = \frac{3}{8}x^2$ for $0 \le x \le 2$, and $f(x) = 0$ elsewhere.
> **(a)** Find the mean wear depth $\mu$, variance $\sigma^2$, and standard deviation $\sigma$.
> **(b)** If refurbishment cost is $Y = 500 + 200X$ (in PHP), find $E[Y]$ and $\text{SD}(Y)$.
> **(c)** Compare Chebyshev's lower bound for $P(|X - \mu| < 2\sigma)$ against the exact probability.
>
> **Basis:** Continuous expectation $E[X^k] = \int_0^2 x^k f(x)\,dx$; linear transformation rules; Chebyshev's inequality with $k = 2$.
>
> **Part (a): Mean, second moment and variance (Figure 2.1a)**
> $$E[X] = \int_{0}^{2} x \left(\frac{3}{8}x^2\right) dx = \frac{3}{8} \left[ \frac{x^4}{4} \right]_{0}^{2} = \frac{3}{8} \left( \frac{16}{4} \right) = 1.50\text{ mm}$$
> $$E[X^2] = \int_{0}^{2} x^2 \left(\frac{3}{8}x^2\right) dx = \frac{3}{8} \left[ \frac{x^5}{5} \right]_{0}^{2} = \frac{3}{8} \left( \frac{32}{5} \right) = \frac{12}{5} = 2.40\text{ mm}^2$$
> $\sigma^2 = E[X^2] - \mu^2 = 2.40 - (1.50)^2 = 2.40 - 2.25 = 0.15\text{ mm}^2$
> $\sigma = \sqrt{0.15} = 0.3873\text{ mm}$
>
> **Part (b): Linear refurbishment cost $Y = 500 + 200X$**
> $E[Y] = 500 + 200(1.50) = 800.00\text{ PHP}$
> $\text{Var}(Y) = (200)^2 (0.15) = 40{,}000 \times 0.15 = 6{,}000\text{ PHP}^2$
> $\text{SD}(Y) = \sqrt{6{,}000} = 77.46\text{ PHP}$
>
> **Part (c): Chebyshev bound vs. exact probability for $k = 2$**
> Chebyshev bound: $P(|X - \mu| < 2\sigma) \ge 1 - \frac{1}{2^2} = 0.75\ (75\%)$.
> Interval endpoints: $\mu - 2\sigma = 1.50 - 2(0.3873) = 0.7254\text{ mm}$ and $\mu + 2\sigma = 2.2746\text{ mm}$ (capped at upper support $x = 2.0\text{ mm}$).
> Since $F(x) = \int_0^x \frac{3}{8}t^2\,dt = \frac{x^3}{8}$:
> $P(0.7254 \le X \le 2.0) = 1 - \frac{(0.7254)^3}{8} = 1 - 0.0477 = 0.9523\ (95.23\%)$
> As guaranteed, $95.23\% \ge 75\%$.
>
> > [!success] Answer
> > **(a)** $\mu = 1.50\text{ mm}$, $\sigma^2 = 0.15\text{ mm}^2$, $\sigma = 0.3873\text{ mm}$
> > **(b)** $E[Y] = 800.00\text{ PHP}$, $\text{SD}(Y) = 77.46\text{ PHP}$
> > **(c)** Chebyshev guarantees $\ge 75.0\%$; exact probability is $95.23\%$
>
> *(Walpole 9e, Ch. 4.2, 4.4)*

## 3. Discrete probability distributions

Most discrete engineering counts arise from two physical mechanisms: **repeated trials** (each item passes or fails) and **random arrivals** over continuous time, length, or area. [[Probability & statistics]] introduced the Binomial, Hypergeometric, Poisson, and Geometric summary formulas. Here we develop their full derivations, add the **Multinomial** and **Negative Binomial** extensions, and show how the parameters and finite-population limits connect. *(Walpole 9e, Ch. 5.1-5.5, pp. 143-166; Montgomery 7e, Ch. 3.4-3.9, pp. 68-94)*

### 3.1 Discrete uniform, Bernoulli, binomial and multinomial distributions

1. **Discrete Uniform $DU(k)$:** $X$ takes $k$ equally likely values $\{x_1, \dots, x_k\}$ with $p(x_i) = 1/k$. For consecutive integers $1, 2, \dots, k$, $\mu = \frac{k + 1}{2}$ and $\sigma^2 = \frac{k^2 - 1}{12}$.
2. **Bernoulli $\text{Bern}(p)$:** A single trial with outcome $1$ (success, probability $p$) or $0$ (failure, probability $q = 1 - p$). Its mean is $E[X] = p$ and variance is $\text{Var}(X) = p - p^2 = pq$.
3. **Binomial $\text{Bin}(n, p)$:** The sum $X = \sum_{i=1}^{n} Y_i$ of $n$ independent Bernoulli($p$) trials. By additivity of independent means and variances, $\mu = np$ and $\sigma^2 = npq$, with PMF $P(X = x) = \binom{n}{x}p^x q^{n-x}$ ($x = 0, 1, \dots, n$) and MGF $M_X(t) = (q + p e^t)^n$. *(AERC Day 04, p. 2; Capote & Mandawe p. 309; Walpole 9e, Ch. 5.2, pp. 145-149)*
4. **Multinomial Distribution:** Generalizes the Binomial when each of $n$ independent trials falls into one of $k$ mutually exclusive categories with constant probabilities $p_1, p_2, \dots, p_k$ ($\sum p_i = 1$). The joint probability of observing counts $(x_1, x_2, \dots, x_k)$ with $\sum x_i = n$ is:

$$P(X_1 = x_1, \dots, X_k = x_k) = \frac{n!}{x_1!\, x_2!\, \cdots\, x_k!} p_1^{x_1} p_2^{x_2} \cdots p_k^{x_k}$$

*(Walpole 9e, Ch. 5.2, pp. 149-151)*

### 3.2 Hypergeometric, geometric and negative binomial distributions

When sampling **without replacement** from a finite lot of $N$ items containing $K$ defectives (or successes), trials are dependent and the **Hypergeometric** distribution models the count $X$ of defectives in a sample of size $n$:

$$h(x; N, n, K) = \frac{\binom{K}{x}\binom{N - K}{n - x}}{\binom{N}{n}}, \qquad \mu = n\frac{K}{N}, \qquad \sigma^2 = n\frac{K}{N}\left(1 - \frac{K}{N}\right)\frac{N - n}{N - 1}$$

Notice the **finite population correction (FPC)** factor $\frac{N - n}{N - 1} < 1$: without-replacement sampling always has a **smaller variance** than Binomial sampling with $p = K/N$ because each draw depletes the remaining lot (Figure 3.1b). When the sample is small relative to the lot ($n \le 0.05 N$), $\frac{N - n}{N - 1} \approx 1$ and the Binomial approximates the Hypergeometric closely. *(Walpole 9e, Ch. 5.3, pp. 152-156; Montgomery 7e, Ch. 3.7, pp. 82-85)*

Instead of fixing the number of trials $n$ and counting successes, invert the experiment: repeat independent Bernoulli($p$) trials until the **$r$-th success** occurs. Let $X$ be the **total number of trials** needed.[^negbin-convention] For the $r$-th success to land on trial $x$, the first $x - 1$ trials must contain exactly $r - 1$ successes in any order, followed by a success on trial $x$:

> [!info] Negative Binomial and Geometric Distributions
> The **Negative Binomial** random variable $X$ is the total number of independent Bernoulli($p$) trials required to achieve the $r$-th success ($x = r, r+1, r+2, \dots$):
> $$b^*(x; r, p) = \binom{x - 1}{r - 1} p^r q^{x - r}, \qquad \mu = \frac{r}{p}, \qquad \sigma^2 = \frac{rq}{p^2}$$
>
> Setting $r = 1$ gives the **Geometric distribution** (trials until the first success, $x = 1, 2, \dots$):
> $$g(x; p) = q^{x - 1} p, \qquad \mu = \frac{1}{p}, \qquad \sigma^2 = \frac{q}{p^2}, \qquad P(X > k) = q^k$$
>
> The Geometric distribution is the unique **memoryless** discrete distribution: $P(X > s + t \mid X > s) = P(X > t)$.
>
> *(Walpole 9e, Ch. 5.4, pp. 158-161; Montgomery 7e, Ch. 3.6, pp. 77-80)*

![[rv-03-discrete-families-comparison.webp|480]]
*Figure 3.1: (a) Negative Binomial PMFs for $r = 1$ (Geometric), $r = 3$, and $r = 5$ at $p = 0.4$; (b) Hypergeometric ($N = 40, K = 6, n = 5$) versus Binomial ($n = 5, p = 0.15$) showing narrower variance under without-replacement sampling (Worked Example 3a). (Walpole 9e, Ch. 5.3-5.4)*

> [!example] Worked Example 3. Hypergeometric Acceptance Sampling, Negative Binomial and Multinomial (Walpole 9e, Ch. 5.2-5.4)
> **(a)** A shipment of $N = 40$ hydraulic valves contains $K = 6$ defective units. An inspector draws $n = 5$ valves without replacement and accepts the lot if at most 1 defective valve is found. Find the acceptance probability $P(X \le 1)$, the mean $\mu$, and the variance $\sigma^2$.
> **(b)** Each weld on a pressure pipe passes ultrasonic inspection independently with probability $p = 0.80$. Find the probability that the 3rd passing weld occurs on the 5th weld inspected, and compute the expected number of welds needed.
> **(c)** A foundry's iron castings are classified independently as $85\%$ pass, $10\%$ rework, and $5\%$ scrap. In a sample of $n = 6$ castings, find the probability of getting 4 pass, 1 rework, and 1 scrap.
>
> **Basis:** Hypergeometric PMF for Part (a); Negative Binomial with $r = 3, x = 5$ for Part (b); Multinomial for Part (c).
>
> **Part (a): Hypergeometric ($N = 40, K = 6, n = 5$)**
> Total ways to pick 5 from 40: $\binom{40}{5} = 658{,}008$.
> $P(X = 0) = \frac{\binom{6}{0}\binom{34}{5}}{\binom{40}{5}} = \frac{1 \times 278{,}256}{658{,}008} = 0.4229$
> $P(X = 1) = \frac{\binom{6}{1}\binom{34}{4}}{\binom{40}{5}} = \frac{6 \times 46{,}376}{658{,}008} = \frac{278{,}256}{658{,}008} = 0.4229$
> $P(X \le 1) = 0.4229 + 0.4229 = 0.8458$
> $\mu = 5 \left(\frac{6}{40}\right) = 0.75\text{ valves}$
> $\sigma^2 = 5 \left(\frac{6}{40}\right) \left(\frac{34}{40}\right) \left(\frac{40 - 5}{40 - 1}\right) = (0.6375)\left(\frac{35}{39}\right) = 0.5721\text{ valves}^2$
>
> **Part (b): Negative Binomial ($r = 3, p = 0.80, q = 0.20, x = 5$)**
> $P(X = 5) = \binom{5 - 1}{3 - 1}(0.80)^3(0.20)^{5 - 3} = \binom{4}{2}(0.512)(0.04) = (6)(0.02048) = 0.1229$
> $\mu = \frac{r}{p} = \frac{3}{0.80} = 3.75\text{ welds}$, $\sigma^2 = \frac{rq}{p^2} = \frac{3(0.20)}{0.64} = 0.9375\text{ welds}^2$
>
> **Part (c): Multinomial ($n = 6; x_1 = 4, x_2 = 1, x_3 = 1$)**
> $P(4, 1, 1) = \frac{6!}{4!\,1!\,1!}(0.85)^4(0.10)^1(0.05)^1 = (30)(0.522006)(0.005) = 0.0783$
>
> > [!success] Answer
> > **(a)** $P(X \le 1) = 0.8458$, $\mu = 0.75$, $\sigma^2 = 0.5721$
> > **(b)** $P(X = 5) = 0.1229$, $\mu = 3.75\text{ welds}$
> > **(c)** $P(4, 1, 1) = 0.0783$
>
> *(Walpole 9e, Ch. 5.2-5.4)*

### 3.3 The Poisson process and interval scaling

A **Poisson process** counts random occurrences (weld flaws along a seam, machine breakdowns per month, cosmic-ray hits on a sensor) across a continuous interval $t$ (time, length, area, or volume) under three conditions:
1. Counts in disjoint intervals are independent.
2. The probability of one event in a very short interval $\Delta t$ is proportional to $\Delta t$: $\lambda\,\Delta t$.
3. The probability of two or more events in the same $\Delta t$ is negligible.

If $\lambda$ is the mean occurrence rate per unit interval, then the count $X$ over an interval of size $t$ has mean $\mu = \lambda t$, variance $\sigma^2 = \lambda t$, and PMF:

$$P(X = x) = \frac{(\lambda t)^x e^{-\lambda t}}{x!}, \qquad x = 0, 1, 2, \dots$$

Its MGF is $M_X(s) = \exp\bigl[\lambda t (e^s - 1)\bigr]$, which proves that the sum of independent Poisson variables $X_1 \sim \text{Pois}(\mu_1)$ and $X_2 \sim \text{Pois}(\mu_2)$ is again Poisson with parameter $\mu_1 + \mu_2$. As a limit of the Binomial when $n \to \infty$ and $p \to 0$ with $np = \mu$ fixed, the Poisson approximates $\text{Bin}(n, p)$ accurately whenever $n \ge 20$ and $p \le 0.05$ (or $n \ge 100$ and $np \le 10$). *(Walpole 9e, Ch. 5.5, pp. 161-166; Montgomery 7e, Ch. 3.9, pp. 88-93)*

> [!tip] Quick fact
> **Always rescale $\lambda t$ before substituting:** if flaws average $0.4\text{ flaws/m}$ and the inspected weld is $5\text{ m}$ long, use $\mu = \lambda t = (0.4)(5) = 2.0$, not $0.4$. Because $\mu = \sigma^2 = \lambda t$, a Poisson count's standard deviation is $\sqrt{\lambda t}$.

> [!example] Worked Example 4. Poisson Process Scaling and Binomial Approximation (Montgomery 7e, Ch. 3.9 Style)
> **(a)** Radiographic inspection of a boiler seam shows an average of $\lambda = 0.4\text{ flaws/m}$. For a $t = 5\text{ m}$ seam, find $P(X = 0)$, $P(X \le 2)$, and $P(X \ge 3)$.
> **(b)** In a batch of $n = 150$ aerospace rivets, each rivet has an independent defect probability of $p = 0.02$. Compute $P(X = 2)$ using the exact Binomial PMF and compare with the Poisson approximation.
>
> **Basis:** Scaled Poisson parameter $\mu = \lambda t$ for Part (a); $\mu = np$ for Part (b).
>
> **Part (a): Scaled Poisson ($\mu = \lambda t = 0.4 \times 5 = 2.0\text{ flaws}$)**
> $P(X = 0) = \frac{2.0^0 e^{-2.0}}{0!} = e^{-2} = 0.1353$
> $P(X = 1) = \frac{2.0^1 e^{-2.0}}{1!} = 2 e^{-2} = 0.2707$
> $P(X = 2) = \frac{2.0^2 e^{-2.0}}{2!} = 2 e^{-2} = 0.2707$
> $P(X \le 2) = 0.1353 + 0.2707 + 0.2707 = 0.6767$
> $P(X \ge 3) = 1 - P(X \le 2) = 1 - 0.6767 = 0.3233$
>
> **Part (b): Binomial ($n = 150, p = 0.02$) vs. Poisson ($\mu = np = 3.0$)**
> Exact Binomial: $P(X = 2) = \binom{150}{2}(0.02)^2(0.98)^{148} = (11{,}175)(0.0004)(0.050287) = 0.2248$
> Poisson approximation: $P(X = 2) = \frac{3.0^2 e^{-3.0}}{2!} = 4.5(0.049787) = 0.2240$
> The absolute difference is only $0.00074$ ($0.33\%$ relative error).
>
> > [!success] Answer
> > **(a)** $P(X = 0) = 0.1353$, $P(X \le 2) = 0.6767$, $P(X \ge 3) = 0.3233$
> > **(b)** Exact Binomial $= 0.2248$; Poisson approximation $= 0.2240$
>
> *(Montgomery 7e, Ch. 3.9, pp. 88-93)*

## 4. Continuous distributions: uniform, normal, continuity correction and lognormal

When measurements vary smoothly (machined dimensions, digital quantization error, material strength, or fatigue life), continuous models replace discrete sums with integrals from [[Foundations of Integration]].

### 4.1 Continuous uniform distribution $U(a, b)$

When every value in $[a, b]$ is equally likely (such as quantization rounding error on a digital caliper), the PDF is constant: $f(x) = \frac{1}{b - a}$ on $[a, b]$ and $0$ elsewhere. Direct integration gives the CDF $F(x) = \frac{x - a}{b - a}$ on $[a, b]$, and exact moments:

$$\mu = \int_{a}^{b} \frac{x}{b - a}\,dx = \frac{b^2 - a^2}{2(b - a)} = \frac{a + b}{2}$$

$$\sigma^2 = \int_{a}^{b} \frac{x^2}{b - a}\,dx - \mu^2 = \frac{a^2 + ab + b^2}{3} - \frac{a^2 + 2ab + b^2}{4} = \frac{(b - a)^2}{12}$$

*(Walpole 9e, Ch. 6.1, pp. 171-172; Montgomery 7e, Ch. 4.5, pp. 113-114)*

### 4.2 Normal distribution and inverse quantile design

[[Probability & statistics]] introduced the Normal density $f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\bigl[-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2\bigr]$, the Empirical Rule, and forward $Z$-score probability lookups. Three deeper properties drive engineering design problems:

1. **Inflection points:** setting $f''(x) = 0$ locates the inflection points of every normal bell curve at exactly $x = \mu \pm \sigma$.
2. **Inverse normal (quantile) design:** instead of computing a probability from a given $x$, design problems specify a target yield or maximum scrap rate (say $2.5\%$ underfill) and ask for the required machine setting $\mu$ or specification limit $x$. Look up the critical $z$-value for the required left-tail probability $\Phi(z) = p$, then solve:
   $$x = \mu + z\sigma$$
3. **Standard Normal MGF:** $M_X(t) = \exp\bigl(\mu t + \frac{1}{2}\sigma^2 t^2\bigr)$, which proves that any linear combination of independent Normal variables is also Normal (Section 6.2). *(Walpole 9e, Ch. 6.2-6.4, pp. 173-186; Capote & Mandawe p. 316)*

### 4.3 Normal approximation to the binomial and continuity correction

When $n$ is large and $p$ is not near $0$ or $1$ (standard threshold: **$np \ge 5$ and $nq \ge 5$**), the Binomial histogram approaches a bell curve with $\mu = np$ and $\sigma = \sqrt{npq}$. Because a discrete bar centered at integer $k$ spans the continuous interval $[k - 0.5, k + 0.5]$ (Figure 4.1a), approximating a discrete probability with a continuous Normal integral requires the **$\pm 0.5$ continuity correction**:

| Discrete event | Continuous Normal equivalent | Why |
|---|---|---|
| $P(X = k)$ | $P(k - 0.5 \le Y \le k + 0.5)$ | Captures the full bar centered at $k$ |
| $P(X \le k)$ | $P(Y \le k + 0.5)$ | Includes the right half of bar $k$ |
| $P(X < k)$ | $P(Y \le k - 0.5)$ | Excludes bar $k$ entirely |
| $P(X \ge k)$ | $P(Y \ge k - 0.5)$ | Includes the left half of bar $k$ |
| $P(X > k)$ | $P(Y \ge k + 0.5)$ | Excludes bar $k$ entirely |

The same continuity correction applies to the Poisson distribution when $\lambda t \ge 15$ (using $\mu = \lambda t$ and $\sigma = \sqrt{\lambda t}$). *(Walpole 9e, Ch. 6.5, pp. 187-192; Montgomery 7e, Ch. 4.7, pp. 125-128)*

### 4.4 Lognormal distribution

Additive random errors produce a Normal distribution. **Multiplicative** random effects (such as fatigue crack growth per load cycle, corrosion pit depth, or particle crushing sizes) produce a strictly positive, right-skewed **Lognormal** distribution: $X$ is Lognormal if $W = \ln X \sim N(\theta, \omega^2)$ (Figure 4.1b). Probabilities are computed directly by taking logarithms and using the standard Normal table:

$$P(X \le x) = P(\ln X \le \ln x) = \Phi\!\left(\frac{\ln x - \theta}{\omega}\right), \qquad x > 0$$

Its mean and variance are $E[X] = e^{\theta + \omega^2 / 2}$ and $\text{Var}(X) = e^{2\theta + \omega^2}(e^{\omega^2} - 1)$, while its median is simply $e^\theta$. *(Walpole 9e, Ch. 6.9, pp. 201-202; Montgomery 7e, Ch. 4.10, pp. 142-145)*

> [!tip] Quick fact
> - **Continuity correction rule of thumb:** ask whether integer $k$ is **included** or **excluded**. If included, expand the interval by $0.5$ outward to cover bar $k$; if excluded, shrink it by $0.5$ inward.
> - **Key Normal quantiles to memorize:** $\Phi(1.28) = 0.90$, $\Phi(1.645) = 0.95$, $\Phi(1.96) = 0.975$, $\Phi(2.33) = 0.99$, $\Phi(2.576) = 0.995$.

![[rv-04-normal-continuity-correction.webp|480]]
*Figure 4.1: (a) Binomial($n = 20, p = 0.4$) histogram overlaid with $N(8, 4.8)$ showing why $P(X \le 10)$ integrates up to $10.5$; (b) Lognormal PDFs ($\ln X \sim N(0, \sigma^2)$) illustrating right skewness as $\sigma$ increases. (Walpole 9e, Ch. 6.5, 6.9)*

> [!example] Worked Example 5. Inverse Normal Machine Setting and Binomial Normal Approximation (Walpole 9e, Ch. 6.4-6.5)
> **(a)** A filling machine dispenses lubricant with normally distributed volume having $\sigma = 4.0\text{ mL}$. To what mean volume $\mu$ must the machine be set so that only $2.5\%$ of bottles contain less than $500\text{ mL}$?
> **(b)** A batch of $n = 100$ limit switches comes from a line with $p = 0.10$ defect rate. Using the Normal approximation with continuity correction, estimate $P(X \le 12)$ and $P(X = 10)$, and compare both with the exact Binomial values.
>
> **Basis:** Inverse standard normal $x = \mu + z\sigma$ for Part (a); $np = 10 \ge 5$ and $nq = 90 \ge 5$ justify the Normal approximation in Part (b).
>
> **Part (a): Required mean setting $\mu$**
> Left-tail probability $P(X < 500) = 0.025$ corresponds to $z = -1.96$ (since $\Phi(-1.96) = 0.0250$).
> $\frac{500 - \mu}{4.0} = -1.96$
> $\mu = 500 + (1.96)(4.0) = 500 + 7.84 = 507.84\text{ mL}$
>
> **Part (b): Binomial ($n = 100, p = 0.10$) via Normal approximation**
> $\mu = np = 100(0.10) = 10.0$; $\sigma = \sqrt{npq} = \sqrt{100(0.10)(0.90)} = \sqrt{9} = 3.0$.
> *For $P(X \le 12)$ (include bar 12 $\to$ upper bound $12.5$):*
> $z = \frac{12.5 - 10.0}{3.0} = 0.8333$
> $P(X \le 12) \approx \Phi(0.8333) = 0.7977$ *(exact Binomial: $0.8018$)*
> *For $P(X = 10)$ (span bar 10 $\to$ $[9.5, 10.5]$):*
> $z_1 = \frac{9.5 - 10.0}{3.0} = -0.1667$; $z_2 = \frac{10.5 - 10.0}{3.0} = +0.1667$
> $P(X = 10) \approx \Phi(0.1667) - \Phi(-0.1667) = 0.5662 - 0.4338 = 0.1324$ *(exact Binomial: $0.1319$)*
>
> > [!success] Answer
> > **(a)** $\mu = 507.84\text{ mL}$
> > **(b)** $P(X \le 12) \approx 0.7977$ (exact $0.8018$); $P(X = 10) \approx 0.1324$ (exact $0.1319$)
>
> *(Walpole 9e, Ch. 6.4-6.5)*

## 5. Waiting-time and reliability distributions: exponential, gamma, Erlang and Weibull

Mechanical reliability engineering tracks the continuous lifetime $T \ge 0$ of a pump seal, roller bearing, or turbine blade until failure. Three linked functions describe lifetime $T$:
- **CDF (unreliability):** $F(t) = P(T \le t)$ (probability of failure by time $t$).
- **Reliability (survival) function:** $R(t) = P(T > t) = 1 - F(t)$.
- **Hazard rate (instantaneous failure rate):** $h(t) = \frac{f(t)}{R(t)}$, representing the conditional failure rate in the next instant given survival up to time $t$. *(Montgomery 7e, Ch. 4.8-4.11, pp. 130-148)*

### 5.1 Exponential distribution and the Poisson link

Suppose failures occur as a Poisson process at constant rate $\lambda$ failures per hour. The waiting time $T$ until the **first** failure exceeds $t$ if and only if zero Poisson events occur in $[0, t]$:

$$R(t) = P(T > t) = P\bigl(N(t) = 0\bigr) = \frac{(\lambda t)^0 e^{-\lambda t}}{0!} = e^{-\lambda t}, \qquad t \ge 0$$

Differentiating $F(t) = 1 - e^{-\lambda t}$ yields the **Exponential PDF** $f(t) = \lambda e^{-\lambda t}$ ($t \ge 0$), with mean $\mu = \text{MTBF} = 1/\lambda$ and variance $\sigma^2 = 1/\lambda^2$. Its hazard rate is constant:

$$h(t) = \frac{f(t)}{R(t)} = \frac{\lambda e^{-\lambda t}}{e^{-\lambda t}} = \lambda$$

This constant hazard rate produces the **memoryless property**:

$$P(T > s + t \mid T > s) = \frac{P(T > s + t)}{P(T > s)} = \frac{e^{-\lambda(s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T > t)$$

Physically, an exponential component does not age or wear out; a used unit that is still working is statistically as good as new. *(Walpole 9e, Ch. 6.6, pp. 195-198; Montgomery 7e, Ch. 4.8, pp. 130-135)*

### 5.2 Gamma, Erlang and chi-square distributions

To model the waiting time $T$ until the **$r$-th** Poisson arrival (such as a redundant system with $r - 1$ cold standby backups), replace $0$ arrivals with "fewer than $r$ arrivals in $[0, t]$":

$$P(T > t) = P\bigl(N(t) \le r - 1\bigr) = \sum_{k=0}^{r - 1} \frac{(\lambda t)^k e^{-\lambda t}}{k!}$$

Differentiating $1 - P(T > t)$ yields the **Erlang distribution**, which is the integer-$\alpha$ special case of the **Gamma distribution**.[^gamma-convention]

> [!info] Gamma Distribution
> Using the **Gamma function** $\Gamma(\alpha) = \int_0^\infty u^{\alpha - 1} e^{-u}\,du$ (which satisfies $\Gamma(\alpha) = (\alpha - 1)\Gamma(\alpha - 1)$, $\Gamma(n) = (n - 1)!$ for positive integers $n$, and $\Gamma(1/2) = \sqrt{\pi}$), a continuous random variable $T > 0$ follows the **Gamma distribution** with shape $\alpha > 0$ and scale $\beta > 0$ if:
> $$f(t) = \frac{1}{\beta^\alpha \Gamma(\alpha)} t^{\alpha - 1} e^{-t/\beta}, \qquad t > 0$$
>
> Moments: $\mu = \alpha\beta$, $\sigma^2 = \alpha\beta^2$.
>
> Special cases:
> - **Exponential:** $\alpha = 1$, $\beta = 1/\lambda$.
> - **Erlang-$r$:** $\alpha = r$ (positive integer), $\beta = 1/\lambda$.
> - **Chi-Square ($\chi^2_\nu$):** $\alpha = \nu/2$, $\beta = 2$ (mean $\nu$, variance $2\nu$), which underpins variance inference and goodness-of-fit tests in [[Statistical inference, regression & DOE]].
>
> *(Walpole 9e, Ch. 6.6-6.7, pp. 193-199; Montgomery 7e, Ch. 4.9, pp. 137-141)*

### 5.3 Weibull distribution and the bathtub curve

Real mechanical parts (rolling-element bearings, gear teeth, fatigue shafts) rarely have a constant failure rate; they wear out over time. The **Weibull distribution** adds a **shape parameter** $\beta > 0$ and **scale parameter (characteristic life)** $\eta > 0$ to model decreasing, constant, or increasing failure rates:[^weibull-convention]

$$f(t) = \frac{\beta}{\eta} \left(\frac{t}{\eta}\right)^{\beta - 1} \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \qquad R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \qquad h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1} \qquad (t \ge 0)$$

- **$\beta < 1$ (Infant mortality):** $h(t)$ decreases with time (early manufacturing defects or burn-in failures).
- **$\beta = 1$ (Random failures):** $h(t) = 1/\eta$ is constant, so the Weibull reduces identically to the Exponential distribution.
- **$\beta > 1$ (Wear-out):** $h(t)$ increases with time (fatigue, abrasion, bearing spalling; rolling bearings typically have $\beta \approx 1.1$ to $1.5$).

At $t = \eta$ (the **characteristic life**), $R(\eta) = e^{-1} \approx 36.8\%$, so $63.2\%$ of units fail by $t = \eta$ regardless of $\beta$. Solving $R(t_p) = 1 - p$ gives any rated life directly (such as bearing $B_{10}$ life where $R = 0.90$):

$$t_p = \eta \bigl[-\ln(1 - p)\bigr]^{1/\beta}$$

*(Walpole 9e, Ch. 6.10, pp. 203-206; Montgomery 7e, Ch. 4.11, pp. 146-148)*

> [!tip] Quick fact
> - **Exponential survival at the mean:** for any Exponential lifetime, $P(T > \text{MTBF}) = e^{-1} = 0.3679$ ($36.8\%$), **not** $50\%$. The Exponential median is $\tilde{t} = \frac{\ln 2}{\lambda} \approx 0.693\,\text{MTBF}$.
> - **Erlang-to-Poisson shortcut:** to compute $P(T > t)$ for an Erlang-$r$ waiting time without integration by parts, evaluate the discrete Poisson sum $P(N(t) \le r - 1)$ with parameter $\lambda t$.

![[rv-05-exponential-gamma-weibull.webp|480]]
*Figure 5.1: (a) Gamma and Erlang PDFs for $\alpha = 1, 2, 4$ with scale $\beta = 2$; (b) Weibull hazard rate $h(t)$ illustrating infant mortality ($\beta = 0.6$), constant failure rate ($\beta = 1.0$), and wear-out fatigue ($\beta = 2.5$). (Walpole 9e, Ch. 6.6, 6.10)*

> [!example] Worked Example 6. Exponential Memoryless Reliability, Erlang Waiting Time and Weibull Bearing Life (Montgomery 7e, Ch. 4.8-4.11)
> **(a)** A centrifugal pump mechanical seal has an exponentially distributed lifetime with $\text{MTBF} = 2{,}500\text{ h}$. Find the reliability at $1{,}000\text{ h}$, and find the probability that a seal still running at $1{,}500\text{ h}$ survives an additional $1{,}000\text{ h}$.
> **(b)** A cooling-water sensor triggers false alarms as a Poisson process at rate $\lambda = 0.25\text{ alarms/h}$. Find the probability that the waiting time until the 3rd alarm exceeds $10\text{ h}$.
> **(c)** A ball bearing's fatigue life follows a Weibull distribution with shape $\beta = 1.5$ and characteristic life $\eta = 10{,}000\text{ h}$. Compute its reliability at $4{,}000\text{ h}$ and its $B_{10}$ life ($90\%$ reliability).
>
> **Basis:** Constant hazard $\lambda = 1/\text{MTBF}$ for Part (a); Erlang-Poisson duality for Part (b); Weibull survival function $R(t) = \exp[-(t/\eta)^\beta]$ for Part (c).
>
> **Part (a): Exponential pump seal ($\lambda = 1/2{,}500 = 0.0004\text{ h}^{-1}$)**
> $R(1{,}000) = e^{-(0.0004)(1{,}000)} = e^{-0.4} = 0.6703\ (67.03\%)$
> By the memoryless property: $P(T > 2{,}500 \mid T > 1{,}500) = P(T > 1{,}000) = e^{-0.4} = 0.6703\ (67.03\%)$.
>
> **Part (b): Erlang waiting time until 3rd alarm ($r = 3, \lambda = 0.25\text{ h}^{-1}, t = 10\text{ h}$)**
> Mean arrivals in $10\text{ h}$: $\lambda t = (0.25)(10) = 2.5$.
> $P(T_3 > 10) = P(N(10) \le 2) = e^{-2.5}\left(\frac{2.5^0}{0!} + \frac{2.5^1}{1!} + \frac{2.5^2}{2!}\right)$
> $P(T_3 > 10) = (0.082085)(1 + 2.5 + 3.125) = (0.082085)(6.625) = 0.5438\ (54.38\%)$
>
> **Part (c): Weibull bearing ($\beta = 1.5, \eta = 10{,}000\text{ h}$)**
> $R(4{,}000) = \exp\!\left[-\left(\frac{4{,}000}{10{,}000}\right)^{1.5}\right] = \exp\!\left[-(0.4)^{1.5}\right] = \exp(-0.25298) = 0.7765\ (77.65\%)$
> For $B_{10}$ life ($p = 0.10$, $1 - p = 0.90$):
> $B_{10} = 10{,}000 \bigl[-\ln(0.90)\bigr]^{1/1.5} = 10{,}000 (0.105361)^{0.6667} = 10{,}000(0.22308) = 2{,}230.8\text{ h}$
>
> > [!success] Answer
> > **(a)** $R(1{,}000) = 0.6703$; conditional survival $= 0.6703$
> > **(b)** $P(T_3 > 10\text{ h}) = 0.5438$
> > **(c)** $R(4{,}000) = 0.7765$; $B_{10} = 2{,}230.8\text{ h}$
>
> *(Montgomery 7e, Ch. 4.8-4.11)*

## 6. Joint continuous distributions, transformations and linear combinations

[[Probability & statistics]] introduced discrete joint PMFs and sample correlation $r$. When two continuous measurements vary together (such as bearing bore diameter $X$ and shaft diameter $Y$, or inlet temperature $X$ and outlet temperature $Y$), double integrals replace double sums. *(Walpole 9e, Ch. 3.4, 4.3, 7.2; Montgomery 7e, Ch. 5.1-5.5)*

### 6.1 Continuous joint, marginal and conditional PDFs

A **joint probability density function** $f(x, y)$ satisfies $f(x, y) \ge 0$ and $\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} f(x, y)\,dx\,dy = 1$. Probability over any 2D region $A$ is the volume under the surface $z = f(x, y)$ above $A$: $P[(X, Y) \in A] = \iint_A f(x, y)\,dx\,dy$.

Integrating out the unwanted variable yields the **marginal PDFs**, and dividing the joint PDF by the marginal yields the **conditional PDF**:

$$f_X(x) = \int_{-\infty}^{\infty} f(x, y)\,dy, \qquad f_Y(y) = \int_{-\infty}^{\infty} f(x, y)\,dx, \qquad f_{Y \mid X}(y \mid x) = \frac{f(x, y)}{f_X(x)} \quad (f_X(x) > 0)$$

Variables $X$ and $Y$ are **statistically independent** if and only if $f(x, y) = f_X(x)\,f_Y(y)$ for all $(x, y)$.

> [!warning] Non-Rectangular Support Trap
> If the region where $f(x, y) > 0$ has bounds where one variable depends on the other (such as the triangle $0 \le y \le x \le 2$ in Figure 6.1a), then **$X$ and $Y$ cannot be independent**, even if the algebraic formula $f(x, y) = c\,x\,y$ looks separable. Knowing $X = 1.0$ restricts $Y$ to $[0, 1.0]$, whereas $X = 2.0$ allows $Y$ up to $2.0$. *(Walpole 9e, Ch. 3.4, pp. 96-100)*

### 6.2 Linear combinations and mechanical tolerance stack-up

Many engineering quantities are weighted sums or differences of random components: total stack length $L = X_1 + X_2 + X_3$, shaft-in-bore clearance $C = D_B - D_S$, or the sample mean $\bar{X} = \frac{1}{n}\sum X_i$. For any constants $a_1, \dots, a_n$ and random variables $X_1, \dots, X_n$:

$$E\!\left[\sum_{i=1}^{n} a_i X_i\right] = \sum_{i=1}^{n} a_i \mu_i$$

$$\text{Var}\!\left(\sum_{i=1}^{n} a_i X_i\right) = \sum_{i=1}^{n} a_i^2 \sigma_i^2 + 2\sum_{i < j} a_i a_j \text{Cov}(X_i, X_j)$$

When $X_1, \dots, X_n$ are **independent**, every covariance term is zero, leaving:

$$\text{Var}\!\left(\sum_{i=1}^{n} a_i X_i\right) = \sum_{i=1}^{n} a_i^2 \sigma_i^2$$

Notice the critical consequence for a **difference** $D = X - Y$ ($a_1 = +1, a_2 = -1$): because $(-1)^2 = +1$, **variances always add**:

$$\mu_{X - Y} = \mu_X - \mu_Y, \qquad \sigma_{X - Y}^2 = \sigma_X^2 + \sigma_Y^2, \qquad \sigma_{X - Y} = \sqrt{\sigma_X^2 + \sigma_Y^2}$$

Furthermore, by the **reproductive property of the Normal distribution**, any linear combination of independent Normal variables is itself exactly Normal. Setting $a_i = 1/n$ gives $\mu_{\bar{X}} = \mu$ and $\sigma_{\bar{X}} = \sigma/\sqrt{n}$, the exact starting point of [[Statistical inference, regression & DOE]]. *(Walpole 9e, Ch. 4.3, pp. 129-134; Montgomery 7e, Ch. 5.5, pp. 181-186)*

### 6.3 Functions of a single continuous random variable

If $Y = g(X)$ is a strictly monotonic, differentiable transformation of a continuous random variable $X$ with inverse $x = g^{-1}(y)$ (for example, kinetic energy $E = \frac{1}{2}mV^2$ for $V > 0$), the PDF of $Y$ is obtained by the **change-of-variables (Jacobian) formula**:

$$f_Y(y) = f_X\bigl(g^{-1}(y)\bigr) \left| \frac{dx}{dy} \right|$$

For non-monotonic functions (such as $Y = X^2$ when $X$ takes both positive and negative values), derive the CDF $F_Y(y) = P(g(X) \le y)$ directly first, then differentiate $f_Y(y) = F_Y'(y)$. *(Walpole 9e, Ch. 7.2, pp. 211-215)*

> [!tip] Quick fact
> **Never add standard deviations directly:** for independent tolerances, standard deviations combine by **root-sum-square (RSS)**, $\sigma_{\text{total}} = \sqrt{\sigma_1^2 + \sigma_2^2 + \cdots + \sigma_n^2}$, which is strictly smaller than the worst-case arithmetic sum $\sigma_1 + \sigma_2 + \cdots + \sigma_n$.

![[rv-06-joint-pdf-and-clearance.webp|480]]
*Figure 6.1: (a) Triangular joint support $0 \le y \le x \le 2$ for Worked Example 7 showing the conditional slice at $X = 1.0$; (b) Normal clearance distribution $C = D_B - D_S \sim N(0.05, 0.025^2)$ for Worked Example 8 shading the $2.28\%$ interference tail. (Walpole 9e, Ch. 3.4; Montgomery 7e, Ch. 5.5)*

> [!example] Worked Example 7. Continuous Joint PDF, Marginals and Conditional Expectation (Walpole 9e, Ch. 3.4 Style)
> Two continuous sensor readings $(X, Y)$ have the joint PDF $f(x, y) = c\,x\,y$ on the triangular region $0 \le y \le x \le 2$, and $0$ elsewhere.
> **(a)** Find the constant $c$.
> **(b)** Derive the marginal PDFs $f_X(x)$ and $f_Y(y)$, and state whether $X$ and $Y$ are independent.
> **(c)** Find $f_{Y \mid X}(y \mid x)$, $P(Y \le 0.5 \mid X = 1.0)$, and $E[Y \mid X = 1.0]$.
>
> **Basis:** Iterated integration over $0 \le y \le x \le 2$; conditional PDF $f_{Y \mid X}(y \mid x) = f(x, y)/f_X(x)$.
>
> **Part (a): Normalization constant $c$ (Figure 6.1a)**
> $$\int_{0}^{2} \int_{0}^{x} c\,x\,y\,dy\,dx = c \int_{0}^{2} x \left[ \frac{y^2}{2} \right]_{0}^{x} dx = \frac{c}{2} \int_{0}^{2} x^3\,dx = \frac{c}{2} \left[ \frac{x^4}{4} \right]_{0}^{2} = \frac{c}{2}(4) = 2c$$
> Setting $2c = 1$ gives $c = \frac{1}{2} = 0.5$.
>
> **Part (b): Marginal PDFs and independence**
> $$f_X(x) = \int_{0}^{x} \frac{1}{2}xy\,dy = \frac{1}{4}x^3 \qquad (0 \le x \le 2)$$
> $$f_Y(y) = \int_{y}^{2} \frac{1}{2}xy\,dx = \frac{1}{4}y(4 - y^2) \qquad (0 \le y \le 2)$$
> Since $f_X(x) f_Y(y) = \frac{1}{16}x^3 y(4 - y^2) \neq \frac{1}{2}xy$ (and the support is triangular, not rectangular), $X$ and $Y$ are **dependent**.
>
> **Part (c): Conditional PDF, probability and mean at $X = 1.0$**
> $$f_{Y \mid X}(y \mid x) = \frac{\frac{1}{2}xy}{\frac{1}{4}x^3} = \frac{2y}{x^2} \qquad (0 \le y \le x)$$
> At $X = 1.0$, $f_{Y \mid X}(y \mid 1.0) = 2y$ on $[0, 1]$:
> $$P(Y \le 0.5 \mid X = 1.0) = \int_{0}^{0.5} 2y\,dy = \left[y^2\right]_{0}^{0.5} = 0.25$$
> $$E[Y \mid X = 1.0] = \int_{0}^{1.0} y(2y)\,dy = \left[\frac{2}{3}y^3\right]_{0}^{1.0} = \frac{2}{3} \approx 0.6667$$
>
> > [!success] Answer
> > **(a)** $c = 1/2 = 0.5$
> > **(b)** $f_X(x) = \frac{1}{4}x^3$ on $[0, 2]$; $f_Y(y) = \frac{1}{4}y(4 - y^2)$ on $[0, 2]$; **dependent**
> > **(c)** $f_{Y \mid X}(y \mid x) = 2y/x^2$; $P(Y \le 0.5 \mid X = 1.0) = 0.25$; $E[Y \mid X = 1.0] = 2/3 \approx 0.6667$
>
> *(Walpole 9e, Ch. 3.4, pp. 93-100)*

> [!example] Worked Example 8. Shaft-in-Bore Clearance Tolerance Stack-Up (Montgomery 7e, Ch. 5.5 Style)
> A machined housing bore has diameter $D_B \sim N(50.05\text{ mm}, 0.020^2\text{ mm}^2)$ and a mating shaft has diameter $D_S \sim N(50.00\text{ mm}, 0.015^2\text{ mm}^2)$. Parts are assembled at random (independent).
> **(a)** Find the mean and standard deviation of the radial-assembly diametral clearance $C = D_B - D_S$.
> **(b)** Compute the probability of an **interference fit** ($C < 0$, shaft larger than bore).
> **(c)** Find the probability that the clearance falls within the target band $[0.02, 0.08]\text{ mm}$.
>
> **Basis:** Linear combination of independent Normal random variables; variances add for differences.
>
> **Part (a): Distribution of clearance $C = D_B - D_S$ (Figure 6.1b)**
> $\mu_C = \mu_B - \mu_S = 50.05 - 50.00 = 0.050\text{ mm}$
> $\sigma_C^2 = \sigma_B^2 + \sigma_S^2 = (0.020)^2 + (0.015)^2 = 0.000400 + 0.000225 = 0.000625\text{ mm}^2$
> $\sigma_C = \sqrt{0.000625} = 0.025\text{ mm}$
> Thus $C \sim N(0.050\text{ mm}, 0.025^2\text{ mm}^2)$.
>
> **Part (b): Interference probability $P(C < 0)$**
> $Z = \frac{0 - 0.050}{0.025} = -2.00$
> $P(C < 0) = \Phi(-2.00) = 1 - \Phi(2.00) = 1 - 0.97725 = 0.02275\ (2.28\%)$
>
> **Part (c): Target clearance band $P(0.02 \le C \le 0.08)$**
> $Z_{\text{lower}} = \frac{0.02 - 0.05}{0.025} = -1.20$; $Z_{\text{upper}} = \frac{0.08 - 0.05}{0.025} = +1.20$.
> From standard normal tables: $\Phi(1.20) = 0.8849$, $\Phi(-1.20) = 0.1151$.
> $P(0.02 \le C \le 0.08) = 0.8849 - 0.1151 = 0.7699\ (76.99\%)$
>
> > [!success] Answer
> > **(a)** $\mu_C = 0.050\text{ mm}$, $\sigma_C = 0.025\text{ mm}$
> > **(b)** $P(C < 0) = 0.0228\ (2.28\%)$
> > **(c)** $P(0.02 \le C \le 0.08) = 0.7699\ (76.99\%)$
>
> *(Montgomery 7e, Ch. 5.5, pp. 181-186)*

## 7. Self-checks

> [!question]- 1. Can a valid continuous probability density function take the value $f(x) = 2$ on the interval $0 \le x \le 0.5$?
> > [!success]- Answer
> > Yes. A PDF is a probability *density*, not a probability, so $f(x)$ may exceed $1$ as long as $f(x) \ge 0$ everywhere and $\int_{-\infty}^{\infty} f(x)\,dx = \int_0^{0.5} 2\,dx = 1$.

> [!question]- 2. If $\text{Var}(X) = 5$, what is $\text{Var}(3X - 4)$?
> > [!success]- Answer
> > $\text{Var}(3X - 4) = 3^2\text{Var}(X) = 9 \times 5 = 45$. Subtracting the constant $4$ shifts the distribution without changing its spread.

> [!question]- 3. A quality probe detects a flaw with probability $p = 0.25$ on each independent scan. What is the probability that more than 4 scans are needed before the first detection?
> > [!success]- Answer
> > Geometric survival probability: $P(X > 4) = q^4 = (0.75)^4 = 0.3164$.

> [!question]- 4. An electronic relay has an Exponential lifetime with $\text{MTBF} = 500\text{ h}$. Does a relay have a $50\%$ chance of surviving past $500\text{ h}$? Find the actual probability and the median life.
> > [!success]- Answer
> > No. Because the Exponential PDF is right-skewed, $P(T > 500) = e^{-500/500} = e^{-1} = 0.3679$ ($36.8\%$). The median life is $\tilde{t} = 500 \ln 2 = 346.57\text{ h}$.

> [!question]- 5. For $X \sim \text{Bin}(n = 40, p = 0.5)$, write the continuity-corrected $Z$-score for $P(X \ge 25)$ and estimate the probability.
> > [!success]- Answer
> > $\mu = 20$, $\sigma = \sqrt{40(0.5)(0.5)} = \sqrt{10} = 3.1623$. Since $25$ is included, start at $24.5$: $Z = (24.5 - 20)/3.1623 = +1.423$. Thus $P(X \ge 25) \approx 1 - \Phi(1.423) = 0.0774$ (exact Binomial: $0.0769$).

> [!question]- 6. Two independent precision resistors $R_1$ and $R_2$ each follow $N(100\ \Omega, 3^2\ \Omega^2)$. What is the standard deviation of their difference $D = R_1 - R_2$?
> > [!success]- Answer
> > Variances add for differences of independent variables: $\sigma_D = \sqrt{3^2 + 3^2} = \sqrt{18} = 4.2426\ \Omega$ (not $0\ \Omega$).

> [!question]- 7. A machine component has a Weibull lifetime with $\beta = 2.0$ and $\eta = 1{,}000\text{ h}$. Is it experiencing infant mortality or wear-out, and what is its reliability at $500\text{ h}$?
> > [!success]- Answer
> > Since $\beta = 2.0 > 1$, the hazard rate $h(t) = (2/1{,}000)(t/1{,}000)$ increases linearly with time, so the component is experiencing **wear-out**. Reliability is $R(500) = \exp[-(500/1{,}000)^2] = e^{-0.25} = 0.7788$ ($77.88\%$).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Unknown Constant $k$, CDF and Moments of a Continuous PDF
- **Spot it:** Given $f(x) = k\,g(x)$ on $[a, b]$ asking for $k$, $F(x)$, $P(c \le X \le d)$, $E[X]$, or $\text{Var}(X)$.
- **3-Minute Steps:**
  1. Integrate $\int_a^b g(x)\,dx$ (calculator definite-integral button works fast for polynomials) and set $k = 1 / \text{integral}$.
  2. Compute $P(c \le X \le d) = k\int_c^d g(x)\,dx$.
  3. Compute $\mu = \int_a^b x f(x)\,dx$ and $E[X^2] = \int_a^b x^2 f(x)\,dx$, then $\sigma^2 = E[X^2] - \mu^2$.
- **Traps & conventions:** Never confuse $E[X^2]$ with $(E[X])^2$; always verify $f(x) \ge 0$ on the entire interval.
- **Sanity check:** $\mu$ must lie inside $[a, b]$, and $\sigma^2$ must be strictly positive.

### Pattern 2: Discrete distribution selection
- **Spot it:** Count of defects, arrivals, or trials until success.
- **3-Minute Steps:**
  1. Fixed $n$ independent trials, 2 outcomes -> **Binomial** ($np, npq$); $>2$ outcomes -> **Multinomial**.
  2. Finite lot $N$, drawn **without replacement** -> **Hypergeometric**; check if $n \le 0.05N$ allows Binomial shortcut.
  3. Trials until **1st** success -> **Geometric** ($q^{x-1}p$); until **$r$-th** success -> **Negative Binomial** ($\binom{x-1}{r-1}p^r q^{x-r}$).
  4. Rate per unit time/length/area -> **Poisson** after multiplying $\mu = \lambda t$.
- **Traps & conventions:** Always verify whether Negative Binomial counts total trials $x \ge r$ or failures $y = x - r \ge 0$.
- **Sanity check:** For Poisson, mean equals variance ($\lambda t$); for Hypergeometric, variance is always smaller than $npq$.

### Pattern 3: Inverse Normal Design and Continuity Correction
- **Spot it:** Keywords "find the mean/limit so that at most $\alpha\%$ fail", or large-$n$ Binomial asking for $P(X \le k)$ / $P(X \ge k)$.
- **3-Minute Steps:**
  1. For inverse normal: locate the left-tail area $p$, read $z$ (negative if $p < 0.50$, positive if $p > 0.50$), and solve $x = \mu + z\sigma$.
  2. For Binomial approximation: verify $np \ge 5$ and $nq \ge 5$, compute $\mu = np$ and $\sigma = \sqrt{npq}$.
  3. Apply $\pm 0.5$ to include or exclude the endpoint bar $k$, then compute $Z$.
- **Traps & conventions:** Dropping the sign of $z$ on left-tail quantiles shifts $\mu$ in the wrong direction.
- **Sanity check:** If only $2.5\%$ can fall below $500\text{ mL}$, the required mean $\mu$ must be strictly above $500\text{ mL}$.

### Pattern 4: Exponential, Erlang and Weibull Reliability
- **Spot it:** Keywords "MTBF", "constant failure rate", "memoryless", "time until $r$-th failure", "Weibull", "$B_{10}$ life".
- **3-Minute Steps:**
  1. Exponential: $\lambda = 1/\text{MTBF}$, $R(t) = e^{-\lambda t}$. For conditional survival past $s$, drop $s$ completely.
  2. Erlang ($r$-th arrival): evaluate $P(T_r > t) = \sum_{k=0}^{r-1} \frac{(\lambda t)^k e^{-\lambda t}}{k!}$.
  3. Weibull: $R(t) = \exp[-(t/\eta)^\beta]$; invert via $t_p = \eta[-\ln(1 - p)]^{1/\beta}$.
- **Traps & conventions:** Check whether a textbook gives $\beta$ as scale (Walpole Gamma) or shape (reliability Weibull).
- **Sanity check:** $R(t)$ must decrease monotonically from $1$ at $t = 0$ to $0$ as $t \to \infty$; $R(\eta) = 0.3679$ for every Weibull curve.

### Pattern 5: Linear Combinations and Tolerance Stack-Up
- **Spot it:** Assembly clearance $C = D_B - D_S$, total stack $L = X_1 + X_2 + X_3$, or resistor/cost combinations $aX + bY$.
- **3-Minute Steps:**
  1. Compute $\mu = \sum a_i \mu_i$ keeping the exact signs of $a_i$.
  2. Compute $\sigma^2 = \sum a_i^2 \sigma_i^2$ (independent case; every $a_i^2$ is positive!).
  3. Take $\sigma = \sqrt{\sigma^2}$ and standardize $Z = (\text{limit} - \mu)/\sigma$.
- **Traps & conventions:** Never subtract variances for $X - Y$, and never add standard deviations linearly without squaring first.
- **Sanity check:** $\sigma_{X - Y}$ is always strictly larger than $\max(\sigma_X, \sigma_Y)$.

## Appendix A. Formula Sheet

### Random variables, moments and bounds
| Quantity | Discrete | Continuous | Notes |
|---|---|---|---|
| Normalization | $\sum p(x) = 1$ | $\int_{-\infty}^{\infty} f(x)\,dx = 1$ | $p(x) \ge 0$, $f(x) \ge 0$ |
| CDF | $F(x) = \sum_{t \le x} p(t)$ | $F(x) = \int_{-\infty}^{x} f(t)\,dt$ | $f(x) = F'(x)$ |
| Expectation $E[g(X)]$ | $\sum g(x)p(x)$ | $\int_{-\infty}^{\infty} g(x)f(x)\,dx$ | LOTUS |
| Variance $\sigma^2$ | $E[X^2] - \mu^2$ | $E[X^2] - \mu^2$ | $\text{Var}(aX+b) = a^2\text{Var}(X)$ |
| MGF $M_X(t)$ | $\sum e^{tx} p(x)$ | $\int_{-\infty}^{\infty} e^{tx} f(x)\,dx$ | $E[X^k] = M_X^{(k)}(0)$ |
| Chebyshev's Theorem | $P(\|X-\mu\| < k\sigma) \ge 1 - \frac{1}{k^2}$ | Same ($k > 1$) | Distribution-free bound |

### Discrete probability distributions
| Distribution | PMF $P(X = x)$ | Mean $\mu$ | Variance $\sigma^2$ | Support / Notes |
|---|---|---|---|---|
| Discrete Uniform | $1/k$ | $(k+1)/2$ | $(k^2-1)/12$ | $x = 1, \dots, k$ |
| Binomial $\text{Bin}(n, p)$ | $\binom{n}{x}p^x q^{n-x}$ | $np$ | $npq$ | $x = 0, \dots, n$; $q = 1-p$ |
| Multinomial | $\frac{n!}{x_1!\cdots x_k!}p_1^{x_1}\cdots p_k^{x_k}$ | $np_i$ | $np_i(1-p_i)$ | $\sum x_i = n$, $\sum p_i = 1$ |
| Hypergeometric | $\frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$ | $n\frac{K}{N}$ | $n\frac{K}{N}\left(1-\frac{K}{N}\right)\frac{N-n}{N-1}$ | Finite lot $N$, without replacement |
| Geometric | $q^{x-1}p$ | $1/p$ | $q/p^2$ | $x = 1, 2, \dots$; memoryless |
| Negative Binomial | $\binom{x-1}{r-1}p^r q^{x-r}$ | $r/p$ | $rq/p^2$ | $x = r, r+1, \dots$ (trial of $r$-th success) |
| Poisson $\text{Pois}(\lambda t)$ | $\frac{(\lambda t)^x e^{-\lambda t}}{x!}$ | $\lambda t$ | $\lambda t$ | $x = 0, 1, 2, \dots$; $\lambda$ = rate |

### Continuous and reliability distributions
| Distribution | PDF $f(x)$ or $f(t)$ | Mean $\mu$ | Variance $\sigma^2$ | Key Property / Survival |
|---|---|---|---|---|
| Uniform $U(a, b)$ | $\frac{1}{b-a}$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ | $a \le x \le b$ |
| Normal $N(\mu, \sigma^2)$ | $\frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$ | $\mu$ | $\sigma^2$ | $Z = \frac{x-\mu}{\sigma}$; $x = \mu + z\sigma$ |
| Lognormal | $\ln X \sim N(\theta, \omega^2)$ | $e^{\theta + \omega^2/2}$ | $e^{2\theta+\omega^2}(e^{\omega^2}-1)$ | $P(X \le x) = \Phi\left(\frac{\ln x - \theta}{\omega}\right)$ |
| Exponential $\text{Exp}(\lambda)$ | $\lambda e^{-\lambda t}$ | $1/\lambda$ | $1/\lambda^2$ | $R(t) = e^{-\lambda t}$; $h(t) = \lambda$ |
| Gamma ($\alpha, \beta$) | $\frac{1}{\beta^\alpha \Gamma(\alpha)}t^{\alpha-1}e^{-t/\beta}$ | $\alpha\beta$ | $\alpha\beta^2$ | $\alpha = r \implies$ Erlang; $\alpha = \nu/2, \beta = 2 \implies \chi^2_\nu$ |
| Weibull ($\beta, \eta$) | $\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}e^{-(t/\eta)^\beta}$ | $\eta\,\Gamma\!\left(1+\frac{1}{\beta}\right)$ | $\eta^2\left[\Gamma\!\left(1+\frac{2}{\beta}\right)-\Gamma^2\!\left(1+\frac{1}{\beta}\right)\right]$ | $R(t) = e^{-(t/\eta)^\beta}$; $t_p = \eta[-\ln(1-p)]^{1/\beta}$ |

### Joint distributions and linear combinations
| Quantity | Formula | Notes |
|---|---|---|
| Marginals (continuous) | $f_X(x) = \int f(x,y)\,dy$, $f_Y(y) = \int f(x,y)\,dx$ | Limits depend on support region |
| Conditional PDF | $f_{Y \mid X}(y \mid x) = \frac{f(x,y)}{f_X(x)}$ | Independent iff $f(x,y) = f_X(x)f_Y(y)$ |
| Linear Combination Mean | $E[\sum a_i X_i] = \sum a_i \mu_i$ | Always holds |
| Linear Combination Variance | $\text{Var}(\sum a_i X_i) = \sum a_i^2 \sigma_i^2 + 2\sum_{i<j} a_i a_j \text{Cov}(X_i, X_j)$ | Drop Cov term if independent |
| Difference of Independents | $\mu_{X-Y} = \mu_X - \mu_Y$, $\sigma_{X-Y} = \sqrt{\sigma_X^2 + \sigma_Y^2}$ | Variances always add |
| Monotonic Transformation | $f_Y(y) = f_X(g^{-1}(y))\left\|\frac{dx}{dy}\right\|$ | Strictly monotonic $y = g(x)$ |

## Appendix B. Board Traps

1. **Rejecting a valid PDF because $f(x) > 1$.** Density is probability per unit length, not probability. Only the integral $\int f(x)\,dx$ must equal $1$.
2. **Ignoring endpoint inequalities on discrete CDFs.** For discrete $X$, $P(a \le X \le b) = F(b) - F(a) + p(a)$, whereas for continuous $X$, $P(a \le X \le b) = F(b) - F(a)$.
3. **Writing $\text{Var}(aX + b) = a\text{Var}(X) + b$.** Constants $b$ vanish from variance and multipliers $a$ are squared: $\text{Var}(aX + b) = a^2\text{Var}(X)$.
4. **Assuming $E[X^2] = (E[X])^2$.** They differ by $\text{Var}(X)$; setting them equal produces zero variance.
5. **Subtracting variances for $X - Y$.** Because $(-1)^2 = +1$, $\text{Var}(X - Y) = \sigma_X^2 + \sigma_Y^2$ for independent variables.
6. **Adding standard deviations linearly in tolerance stack-up.** Combine independent standard deviations by root-sum-square ($\sqrt{\sigma_1^2 + \sigma_2^2}$), never $\sigma_1 + \sigma_2$.
7. **Forgetting to scale the Poisson rate $\lambda t$.** Always multiply the unit rate $\lambda$ by the inspection length, area, or time $t$ before evaluating the PMF.
8. **Shifting the continuity correction in the wrong direction.** For $P(X \le k)$ integrate up to $k + 0.5$; for $P(X \ge k)$ integrate down from $k - 0.5$.
9. **Assuming $P(T > \text{MTBF}) = 0.50$ for an Exponential lifetime.** The Exponential distribution is right-skewed: survival past the mean is $e^{-1} = 36.8\%$, while the median is $0.693\,\text{MTBF}$.
10. **Declaring $(X, Y)$ independent from a separable formula over a triangular domain.** Independence requires both $f(x, y) = g(x)h(y)$ and a **rectangular** support region.
11. **Confusing Weibull shape $\beta$ and scale $\eta$ with Gamma notation.** Check which symbol is in the exponent of $(t/\eta)^\beta$: the exponent is always the shape parameter governing infant mortality ($\beta < 1$) versus wear-out ($\beta > 1$).
12. **Mixing up Negative Binomial conventions.** Verify whether the problem defines $X$ as total trials until the $r$-th success ($\mu = r/p$) or failures before the $r$-th success ($\mu = rq/p$).

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Pages Used | Where It Landed |
|---|---|---|
| Walpole, Myers, Myers & Ye, *Probability & Statistics for Engineers & Scientists* (9th ed.) | Ch. 3 (pp. 81-106): RVs, PMF/PDF/CDF, joint PDFs | Sections 1.1, 1.2, 6.1, Worked Examples 1, 7 |
| Walpole et al. (9th ed.) | Ch. 4 (pp. 111-139): Expectation, variance, linear combinations, Chebyshev | Sections 2.1, 2.3, 6.2, Worked Example 2 |
| Walpole et al. (9th ed.) | Ch. 5 (pp. 143-167): Discrete uniform, Binomial, Multinomial, Hypergeometric, Negative Binomial, Geometric, Poisson | Sections 3.1 to 3.3, Worked Example 3 |
| Walpole et al. (9th ed.) | Ch. 6 (pp. 171-206): Continuous uniform, Normal, continuity correction, Gamma, Exponential, Lognormal, Weibull | Sections 4.1 to 4.4, 5.1 to 5.3, Worked Example 5 |
| Walpole et al. (9th ed.) | Ch. 7 (pp. 211-225): Transformations and MGFs | Sections 2.2, 6.3 |
| Montgomery & Runger, *Applied Statistics and Probability for Engineers* (7th ed.) | Ch. 3-5 (pp. 58-190): Discrete/continuous models, reliability hazard rates, tolerance stack-up | Sections 3.3, 5.1 to 5.3, 6.2, Worked Examples 4, 6, 8 |
| Capote & Mandawe, *Complete Engineering Mathematics & Sciences* | Ch. 11 (pp. 305-316): Binomial and $Z$-score board conventions | Sections 3.1, 4.2 |
| AERC *Mathematics (Algebra) Day 04* | pp. 1-4: Expectation and Binomial review notes | Sections 2.1, 3.1 |

### Figure Specifications (`Images/`)

| Filename | Section | Basis and Content |
|---|---|---|
| `rv-01-pmf-pdf-cdf-bridge.webp` | Section 1.2 | Two-panel matplotlib plot: (a) Binomial($n = 4, p = 0.4$) PMF and step CDF $F(x)$ showing jump $p(2)$; (b) Worked Example 1 continuous PDF $f(x) = \frac{3}{4}x(2-x)$ and smooth CDF $F(x)$ shading $P(0.5 \le X \le 1.5) = 0.6875$. |
| `rv-02-moments-and-chebyshev.webp` | Section 2.3 | Two-panel matplotlib plot: (a) Worked Example 2 PDF $f(x) = \frac{3}{8}x^2$ showing mean $\mu = 1.50\text{ mm}$ fulcrum and $\mu \pm \sigma$ band; (b) Chebyshev bound $1 - 1/k^2$ versus Normal probability within $\mu \pm k\sigma$. |
| `rv-03-discrete-families-comparison.webp` | Section 3.2 | Two-panel matplotlib plot: (a) Negative Binomial PMFs for $r = 1$ (Geometric), $r = 3$, and $r = 5$ at $p = 0.4$; (b) Hypergeometric ($N = 40, K = 6, n = 5$) versus Binomial ($n = 5, p = 0.15$) bar comparison for Worked Example 3a. |
| `rv-04-normal-continuity-correction.webp` | Section 4.4 | Two-panel matplotlib plot: (a) Binomial($n = 20, p = 0.4$) bars overlaid with $N(8, 4.8)$ marking the continuity boundary at $10.5$ for $P(X \le 10)$; (b) Lognormal PDFs for $\sigma = 0.3, 0.6, 1.0$ ($\theta = 0$). |
| `rv-05-exponential-gamma-weibull.webp` | Section 5.3 | Two-panel matplotlib plot: (a) Gamma/Erlang PDFs for $\alpha = 1, 2, 4$ ($\beta = 2$); (b) Weibull hazard rates $h(t)$ for $\beta = 0.6$ (infant mortality), $\beta = 1.0$ (constant), and $\beta = 2.5$ (wear-out) at $\eta = 10$. |
| `rv-06-joint-pdf-and-clearance.webp` | Section 6.3 | Two-panel matplotlib plot: (a) Triangular joint support $0 \le y \le x \le 2$ with contour of $f(x, y) = 0.5xy$ and conditional slice $X = 1.0$ (Worked Example 7); (b) Normal clearance $C = D_B - D_S \sim N(0.05, 0.025^2)$ shading $2.28\%$ interference (Worked Example 8). |

[^negbin-convention]: Two conventions exist for the Negative Binomial distribution. Walpole (9e, Ch. 5.4, p. 158) and Montgomery (7e, Ch. 3.6, p. 79) define $X$ as the **total number of trials** until the $r$-th success ($x \ge r$, $\mu = r/p$), which is used in this pack. Some software libraries (such as `scipy.stats.nbinom`) define $Y = X - r$ as the **number of failures** before the $r$-th success ($y \ge 0$, $\mu = rq/p$). Both share the exact same variance $rq/p^2$.
[^gamma-convention]: Two parameterizations exist for the Gamma distribution. Walpole (9e, Ch. 6.6, p. 194) uses shape $\alpha$ and **scale** $\beta$ ($\mu = \alpha\beta$, $\sigma^2 = \alpha\beta^2$), which is used here. Montgomery (7e, Ch. 4.9, p. 138) uses shape $r$ and **rate** $\lambda = 1/\beta$ ($\mu = r/\lambda$, $\sigma^2 = r/\lambda^2$). Always check whether the exponent is $-t/\beta$ (scale) or $-\lambda t$ (rate).
[^weibull-convention]: Reliability engineering standards and Montgomery (7e, Ch. 4.11, p. 146) write the Weibull reliability function as $R(t) = \exp[-(t/\eta)^\beta]$ with shape $\beta$ and characteristic life (scale) $\eta$. Walpole (9e, Ch. 6.10, p. 203) writes $R(t) = \exp(-\alpha t^\beta)$ where $\alpha = \eta^{-\beta}$. Both give identical probabilities once the parameters are matched.
