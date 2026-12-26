---
type: drill-set
generated: drill_to_md
drill: eda-random-variables-and-discrete
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Random Variables and Discrete-Continuous Probability Distributions"
companion: "[[Random Variables and Discrete-Continuous Probability Distributions - Reviewer]]"
tags:
  - drill
---
# Random Variables and Discrete-Continuous Probability Distributions - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Random Variables and Discrete-Continuous Probability Distributions - Reviewer]].

## Formulas from memory

> [!question]- RV1F1. Normalization condition and FTC bridge between a continuous PDF $f(x)$ and CDF $F(x)$
> $$\int_{-\infty}^{\infty} f(x)\,dx = 1, \qquad F(x) = \int_{-\infty}^{x} f(t)\,dt, \qquad f(x) = \frac{dF(x)}{dx}$$ with $f(x) \ge 0$ for all $x$.

> [!question]- RV1F2. Law of the Unconscious Statistician (LOTUS) and computational variance shortcut
> $$E[g(X)] = \sum_x g(x)p(x) \quad \text{or} \quad \int_{-\infty}^{\infty} g(x)f(x)\,dx, \qquad \sigma^2 = E[X^2] - \mu^2$$

> [!question]- RV1F3. Mean, variance, and standard deviation of a linear transformation $Y = aX + b$
> $$E[aX + b] = aE[X] + b, \qquad \text{Var}(aX + b) = a^2\text{Var}(X), \qquad \text{SD}(aX + b) = |a|\,\sigma_X$$

> [!question]- RV1F4. Chebyshev's theorem lower bound for $k > 1$
> $$P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2}$$ (equivalently, tail probability $P(|X - \mu| \ge k\sigma) \le 1/k^2$).

> [!question]- RV1F5. Moment generating function $M_X(t)$ and how it extracts the $k$-th raw moment
> $$M_X(t) = E[e^{tX}], \qquad E[X^k] = \left.\frac{d^k M_X(t)}{dt^k}\right|_{t=0}$$

> [!question]- RV1F6. Hypergeometric PMF, mean, and variance for sample $n$ from lot $N$ with $K$ defectives
> $$h(x; N, n, K) = \frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}, \quad \mu = n\frac{K}{N}, \quad \sigma^2 = n\frac{K}{N}\left(1 - \frac{K}{N}\right)\frac{N-n}{N-1}$$

> [!question]- RV1F7. Negative Binomial PMF, mean, and variance for total trials $x$ until the $r$-th success
> $$b^*(x; r, p) = \binom{x-1}{r-1} p^r q^{x-r} \quad (x \ge r), \qquad \mu = \frac{r}{p}, \qquad \sigma^2 = \frac{rq}{p^2}$$

> [!question]- RV1F8. Scaled Poisson PMF, mean, and variance for rate $\lambda$ over interval $t$
> $$P(X = x) = \frac{(\lambda t)^x e^{-\lambda t}}{x!} \quad (x = 0, 1, 2, \dots), \qquad \mu = \sigma^2 = \lambda t$$

> [!question]- RV1F9. Continuous Uniform $U(a, b)$ PDF, mean, and variance
> $$f(x) = \frac{1}{b-a} \quad (a \le x \le b), \qquad \mu = \frac{a+b}{2}, \qquad \sigma^2 = \frac{(b-a)^2}{12}$$

> [!question]- RV1F10. Inverse Normal quantile formula and Lognormal CDF when $\ln X \sim N(\theta, \omega^2)$
> $$x = \mu + z\sigma, \qquad P(X \le x) = \Phi\!\left(\frac{\ln x - \theta}{\omega}\right) \quad (x > 0)$$

> [!question]- RV1F11. Weibull reliability $R(t)$, hazard rate $h(t)$, and rated life $t_p$ (such as $B_{10}$)
> $$R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \quad h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}, \quad t_p = \eta\bigl[-\ln(1-p)\bigr]^{1/\beta}$$

> [!question]- RV1F12. Mean and standard deviation of a difference $C = X - Y$ of independent random variables
> $$\mu_{X-Y} = \mu_X - \mu_Y, \qquad \sigma_{X-Y}^2 = \sigma_X^2 + \sigma_Y^2, \qquad \sigma_{X-Y} = \sqrt{\sigma_X^2 + \sigma_Y^2}$$


## Problems with fresh numbers

### RV1P1

The radial alignment error $X$ (in mm) of a stamped bracket follows the PDF $f(x) = k\,x(2.4 - x)$ for $0 \le x \le 2.4$, and $f(x) = 0$ elsewhere.

> [!question]- Part 1. Find the normalization constant $k$ (in $\text{mm}^{-3}$).
> **Hint**
>
> Set $\int_0^L k\,x(L - x)\,dx = k L^3 / 6 = 1$.
>
> **Work**
>
> $k = \frac{6}{L^3} = \frac{6}{(2.4)^3} = 0.4340\text{ mm}^{-3}$
>
> **Answer:** $k = 0.4340$ mm^-3

> [!question]- Part 2. Compute $P(0.36 \le X \le 1.44)$.
> **Hint**
>
> Integrate $F(x) = k(Lx^2/2 - x^3/3) = 3(x/L)^2 - 2(x/L)^3$, then compute $F(b) - F(a)$.
>
> **Work**
>
> $F(1.44) = 0.64800,\; F(0.36) = 0.06075 \implies P = 0.64800 - 0.06075 = 0.5873$
>
> **Answer:** $P = 0.5873$

> [!question]- Part 3. Find the median alignment error $\tilde{x}$ (in mm).
> **Hint**
>
> The PDF $k\,x(L-x)$ is symmetric about the midpoint of $[0, L]$.
>
> **Work**
>
> $\tilde{x} = L/2 = 2.4/2 = 1.20\text{ mm}$
>
> **Answer:** $Median = 1.200$ mm

### RV1P2

Brake-pad wear depth $X$ (in mm) after 20,000 km has the PDF $f(x) = \frac{3}{(3.2)^3} x^2$ for $0 \le x \le 3.2$, and $0$ elsewhere. Refurbishment cost is $Y = 500 + 160X$ (in PHP).

> [!question]- Part 1. Find the mean wear depth $\mu$ and standard deviation $\sigma$ (in mm).
> **Hint**
>
> Compute $E[X] = \frac{3}{4}L$ and $E[X^2] = \frac{3}{5}L^2$, then $\sigma = \sqrt{E[X^2] - \mu^2}$.
>
> **Work**
>
> $\mu = 0.75(3.2) = 2.400\text{ mm}$; $E[X^2] = 0.6(3.2)^2 = 6.1440$; $\sigma = \sqrt{6.1440 - (2.400)^2} = 0.6197\text{ mm}$
>
> **Answer:** $mu = 2.400$ mm; $sigma = 0.6197$ mm

> [!question]- Part 2. Find the expected refurbishment cost $E[Y]$ and its standard deviation $\text{SD}(Y)$ (in PHP).
> **Hint**
>
> Use $E[c_0 + c_1 X] = c_0 + c_1 \mu$ and $\text{SD}(c_0 + c_1 X) = |c_1|\sigma$.
>
> **Work**
>
> $E[Y] = 500 + 160(2.400) = 884.00\text{ PHP}$; $\text{SD}(Y) = 160(0.6197) = 99.15\text{ PHP}$
>
> **Answer:** $E[Y] = 884.00$ PHP; $SD(Y) = 99.15$ PHP

### RV1P3

A shipment of $N = 65$ hydraulic valves contains $K = 10$ defective units. An inspector draws $n = 5$ valves without replacement and accepts the lot if at most 1 defective valve is found ($X \le 1$).

> [!question]- Part 1. Find the lot acceptance probability $P(X \le 1)$.
> **Hint**
>
> Use the Hypergeometric PMF: $P(X \le 1) = P(X=0) + P(X=1)$.
>
> **Work**
>
> $P(0) = \frac{\binom{55}{5}}{\binom{65}{5}} = 0.4212$, $P(1) = \frac{\binom{10}{1}\binom{55}{4}}{\binom{65}{5}} = 0.4129 \implies P(X \le 1) = 0.8341$
>
> **Answer:** $P(X<=1) = 0.8341$

> [!question]- Part 2. Compute the mean $\mu$ and variance $\sigma^2$ of the number of defectives $X$ in the sample.
> **Hint**
>
> $\mu = n(K/N)$ and $\sigma^2 = n(K/N)(1 - K/N)\frac{N-n}{N-1}$.
>
> **Work**
>
> $\mu = 5(10/65) = 0.769$, $\sigma^2 = 0.769(1 - 10/65)\frac{65-5}{65-1} = 0.6102$
>
> **Answer:** $mu = 0.7692$ valves; $sigma^2 = 0.6102$ valves^2

### RV1P4

Each weld on a pressure pipe passes ultrasonic inspection independently with probability $p = 0.88$.

> [!question]- Part 1. Find the probability that the 3rd passing weld occurs on weld number 5.
> **Hint**
>
> Negative Binomial with $r = 3$: $P(X = x) = \binom{x-1}{2} p^3 (1-p)^{x-3}$.
>
> **Work**
>
> $P(X = 5) = \binom{5-1}{2}(0.88)^3(0.12)^{5-3} = (6)(0.88)^3(0.12)^{5-3} = 0.0589$
>
> **Answer:** $P(X=x) = 0.05888$

> [!question]- Part 2. Find the expected number of welds $\mu$ and variance $\sigma^2$ needed to obtain 3 passing welds.
> **Hint**
>
> Under the total-trials convention, $\mu = r/p$ and $\sigma^2 = rq/p^2$.
>
> **Work**
>
> $\mu = 3/0.88 = 3.409\text{ welds}$; $\sigma^2 = 3(0.12)/(0.88)^2 = 0.4649\text{ welds}^2$
>
> **Answer:** $mu = 3.409$ welds; $sigma^2 = 0.4649$ welds^2

### RV1P5

Radiographic inspection of a boiler seam shows an average of $\lambda = 0.30\text{ flaws/m}$. You inspect a seam of length $t = 7.0\text{ m}$.

> [!question]- Part 1. Compute $P(X = 0)$ and $P(X \le 2)$ for the number of flaws $X$ on this seam.
> **Hint**
>
> Rescale $\mu = \lambda t$ first, then sum $P(X=x) = \mu^x e^{-\mu}/x!$ for $x = 0, 1, 2$.
>
> **Work**
>
> $\mu = (0.30)(7.0) = 2.100$; $P(0) = e^{-2.100} = 0.1225$; $P(X \le 2) = 0.1225 + 0.2572 + 0.2700 = 0.6496$
>
> **Answer:** $P(X=0) = 0.1225$; $P(X<=2) = 0.6496$

> [!question]- Part 2. Find the probability of observing at least 3 flaws, $P(X \ge 3)$.
> **Hint**
>
> Use the complement rule: $P(X \ge 3) = 1 - P(X \le 2)$.
>
> **Work**
>
> $P(X \ge 3) = 1 - 0.6496 = 0.3504$
>
> **Answer:** $P(X>=3) = 0.3504$

### RV1P6

A lubricant filling machine dispenses normally distributed volume with standard deviation $\sigma = 7.0\text{ mL}$. You must set the mean $\mu$ so that only $2.5\%$ of bottles contain less than $510\text{ mL}$ (use $z = -1.96$).

> [!question]- Part 1. Find the required mean volume setting $\mu$ (in mL).
> **Hint**
>
> Solve $(L - \mu)/\sigma = -1.96$ for $\mu$.
>
> **Work**
>
> $\mu = 510 + (1.96)(7.0) = 523.72\text{ mL}$
>
> **Answer:** $mu = 523.72$ mL

> [!question]- Part 2. With the machine set at that mean $\mu$, compute the standard normal score $Z$ of a bottle measured at $512.0\text{ mL}$ (include the sign).
> **Hint**
>
> $Z = (x - \mu)/\sigma$.
>
> **Work**
>
> $Z = (512.0 - 523.72)/7.0 = -1.674$
>
> **Answer:** $Z = -1.674$

### RV1P7

A rolling-element bearing's fatigue life follows a Weibull distribution with shape parameter $\beta = 1.5$ and characteristic life $\eta = 12000\text{ h}$.

> [!question]- Part 1. Compute the bearing's reliability $R(t)$ at $t = 6,000\text{ h}$.
> **Hint**
>
> $R(t) = \exp[-(t/\eta)^\beta]$.
>
> **Work**
>
> $R(6,000) = \exp\bigl[-(6,000/12000)^{1.5}\bigr] = 0.7022$
>
> **Answer:** $R(t) = 0.7022$

> [!question]- Part 2. Compute the $B_{10}$ life ($90\%$ reliability) and median life $B_{50}$ ($50\%$ reliability) in hours.
> **Hint**
>
> Use $t_p = \eta[-\ln(1 - p)]^{1/\beta}$ with $1 - p = 0.90$ for $B_{10}$ and $0.50$ for $B_{50}$.
>
> **Work**
>
> $B_{10} = 12000[-\ln(0.90)]^{1/1.5} = 2,676.9\text{ h}$; $B_{50} = 12000[-\ln(0.50)]^{1/1.5} = 9,398.6\text{ h}$
>
> **Answer:** $B10 = 2,676.9$ h; $B50 = 9,398.6$ h

### RV1P8

A machined housing bore has diameter $D_B \sim N(50.070\text{ mm}, 0.016^2\text{ mm}^2)$ and an independent mating shaft has diameter $D_S \sim N(50.00\text{ mm}, 0.010^2\text{ mm}^2)$. Diametral clearance is $C = D_B - D_S$.

> [!question]- Part 1. Find the mean clearance $\mu_C$ and standard deviation $\sigma_C$ (in mm).
> **Hint**
>
> For $C = D_B - D_S$, subtract means but add variances: $\sigma_C = \sqrt{\sigma_B^2 + \sigma_S^2}$.
>
> **Work**
>
> $\mu_C = 50.070 - 50.00 = 0.070\text{ mm}$; $\sigma_C = \sqrt{(0.016)^2 + (0.010)^2} = 0.0189\text{ mm}$
>
> **Answer:** $mu_C = 0.07000$ mm; $sigma_C = 0.01887$ mm

> [!question]- Part 2. Compute the standard normal $Z$-score corresponding to zero clearance ($C = 0$, the interference threshold).
> **Hint**
>
> $Z = (0 - \mu_C)/\sigma_C$.
>
> **Work**
>
> $Z = (0 - 0.070)/0.0189 = -3.710$
>
> **Answer:** $Z = -3.710$


## Terms

> [!question]- RV1T1. Random variable ($X$) and its support
> A real-valued function $X: S \to \mathbb{R}$ assigning a unique real number to each sample-space outcome; its support is the set of possible values it can take (countable for discrete, interval for continuous).

> [!question]- RV1T2. Probability mass function (PMF) vs. probability density function (PDF)
> A PMF $p(x) = P(X=x)$ gives direct point probabilities for discrete variables ($\sum p(x)=1$); a PDF $f(x)$ gives probability per unit width in $(\text{units of } X)^{-1}$ so probability is the integral over an interval.

> [!question]- RV1T3. Cumulative distribution function (CDF) $F(x)$
> $F(x) = P(X \le x)$, non-decreasing from $0$ to $1$; it is a right-continuous step function for discrete variables and a smooth integral with $f(x) = F'(x)$ for continuous variables.

> [!question]- RV1T4. Quantile ($x_p$) and median ($\tilde{x}$)
> The $p$-th quantile $x_p$ satisfies $F(x_p) = p$; setting $p = 0.50$ gives the median $\tilde{x}$ that splits the distribution into two equal $50\%$ halves.

> [!question]- RV1T5. Moment generating function (MGF)
> $M_X(t) = E[e^{tX}]$; its $k$-th derivative at $t=0$ gives $E[X^k]$, it uniquely identifies a distribution, and MGFs of independent random variables multiply when summed.

> [!question]- RV1T6. Finite population correction (FPC) factor
> The factor $\frac{N-n}{N-1} < 1$ in the Hypergeometric variance that captures the reduced spread of without-replacement sampling compared with Binomial sampling.

> [!question]- RV1T7. Memoryless property
> Past survival does not change future failure odds: $P(X > s + t \mid X > s) = P(X > t)$. It is unique to the Geometric (discrete) and Exponential (continuous) distributions.

> [!question]- RV1T8. Continuity correction ($\pm 0.5$)
> The half-unit shift applied when approximating a discrete Binomial or Poisson probability with a continuous Normal integral so each integer bar $k$ spans $[k - 0.5, k + 0.5]$.

> [!question]- RV1T9. Lognormal distribution
> A strictly positive, right-skewed continuous distribution where $W = \ln X \sim N(\theta, \omega^2)$, typical of multiplicative effects like fatigue crack growth or corrosion pit depth.

> [!question]- RV1T10. Reliability function $R(t)$ and hazard rate $h(t)$
> $R(t) = P(T > t) = 1 - F(t)$ is survival probability past time $t$; $h(t) = f(t)/R(t)$ is the instantaneous conditional failure rate given survival up to $t$.

> [!question]- RV1T11. Weibull characteristic life ($\eta$) and $B_{10}$ life
> Characteristic life $\eta$ is the scale where $R(\eta) = e^{-1} \approx 36.8\%$ ($63.2\%$ failed) for any $\beta$; $B_{10}$ life is the operating time where $10\%$ have failed ($90\%$ reliability).

> [!question]- RV1T12. Joint, marginal, and conditional continuous PDFs
> $f(x,y)$ gives 2D probability volume; integrating out one variable yields the marginal $f_X(x)$ or $f_Y(y)$; dividing gives the conditional density $f_{Y \mid X}(y \mid x) = f(x,y)/f_X(x)$.


## Theory check

> [!question]- RV1C1. Can a valid continuous PDF $f(x)$ take values greater than $1$? Why?
> Yes. $f(x)$ is a probability density (probability per unit width), not a probability; it is valid as long as $f(x) \ge 0$ everywhere and $\int_{-\infty}^{\infty} f(x)\,dx = 1$ (for example, $f(x)=4$ on $[0, 0.25]$).

> [!question]- RV1C2. Why do endpoint inequalities matter for discrete CDFs but not for continuous CDFs?
> For continuous variables $P(X = c) = 0$, so strict and inclusive inequalities give the same area $F(b) - F(a)$; for discrete variables point masses $p(a)$ can be nonzero, so $P(a \le X \le b) = F(b) - F(a) + p(a)$.

> [!question]- RV1C3. When should you use Chebyshev's theorem instead of the Empirical Rule ($68\%$ to $95\%$ to $99.7\%$)?
> Use Chebyshev's theorem when the distribution shape is unknown or skewed; it is distribution-free and conservative (at least $75\%$ within $\mu \pm 2\sigma$), whereas the Empirical Rule applies only to bell-shaped Normal curves.

> [!question]- RV1C4. When can the Binomial approximate the Hypergeometric, and when can the Poisson approximate the Binomial?
> Binomial approximates Hypergeometric when sampling is small relative to the lot ($n \le 0.05 N$); Poisson approximates Binomial when $n \ge 20$ and $p \le 0.05$ (or $n \ge 100$ and $np \le 10$).

> [!question]- RV1C5. How do you decide whether to add or subtract $0.5$ in a Normal continuity correction?
> Ask whether integer $k$ is included or excluded: expand the interval outward by $0.5$ to include bar $k$ ($P(X \le k) \to k + 0.5$, $P(X \ge k) \to k - 0.5$) and shrink inward by $0.5$ to exclude it.

> [!question]- RV1C6. Does an Exponentially distributed component have a $50\%$ chance of surviving past its MTBF?
> No. Because the Exponential PDF is right-skewed, $P(T > \text{MTBF}) = e^{-1} = 36.8\%$, while the median life ($50\%$ survival) is $\tilde{t} = (\ln 2)\,\text{MTBF} \approx 0.693\,\text{MTBF}$.

> [!question]- RV1C7. How does the Erlang-$r$ waiting time connect to the Poisson distribution?
> The waiting time $T_r$ until the $r$-th Poisson arrival exceeds $t$ if and only if fewer than $r$ arrivals occur in $[0, t]$, giving $P(T_r > t) = P(N(t) \le r - 1) = \sum_{k=0}^{r-1} (\lambda t)^k e^{-\lambda t}/k!$.

> [!question]- RV1C8. How does the Weibull shape parameter $\beta$ map to the three regimes of the bathtub curve?
> $\beta < 1$ gives a decreasing hazard rate (infant mortality), $\beta = 1$ gives a constant hazard rate (random failures, identical to Exponential), and $\beta > 1$ gives an increasing hazard rate (wear-out fatigue).

> [!question]- RV1C9. If $f(x, y) = c\,x\,y$ factors into a function of $x$ times a function of $y$ on the triangle $0 \le y \le x \le 2$, are $X$ and $Y$ independent?
> No. Independence requires both a separable density formula and a rectangular support; on a triangular domain, the value of $X$ restricts the allowed range of $Y$, so they are dependent.

> [!question]- RV1C10. Why do variances add for a clearance difference $C = D_B - D_S$, and why is root-sum-square strictly smaller than worst-case stack-up?
> Because $(-1)^2 = +1$, $\text{Var}(D_B - D_S) = \sigma_B^2 + \sigma_S^2$ for independent parts; combining standard deviations by RSS ($\sqrt{\sigma_B^2 + \sigma_S^2}$) is strictly smaller than linear worst-case $\sigma_B + \sigma_S$ because extremes rarely occur simultaneously.
