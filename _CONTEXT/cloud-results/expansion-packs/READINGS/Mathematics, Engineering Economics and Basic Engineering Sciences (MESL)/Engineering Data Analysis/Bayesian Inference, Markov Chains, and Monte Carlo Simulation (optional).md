---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Probability & statistics"
subtopic:
  - Bayesian Inference
  - Markov Chains
  - Monte Carlo Simulation
concepts:
  - Bayes' theorem for continuous parameters
  - prior, likelihood and posterior distributions
  - conjugate priors (Beta-Binomial, Gamma-Poisson, Normal-Normal)
  - posterior mean, MAP estimate and credible intervals
  - discrete-time Markov chains and transition probability matrices
  - Chapman-Kolmogorov equations and n-step transition probabilities
  - irreducible, aperiodic and ergodic chains
  - steady-state distributions and long-run availability
  - absorbing Markov chains and fundamental matrix MTTF
  - continuous-time Markov chains and generator matrices
  - repairable system availability and birth-death balance
  - Monte Carlo integration and O(1/sqrt(N)) convergence
  - inverse transform sampling and Box-Muller transform
  - stress-strength interference and nonlinear uncertainty propagation
  - variance reduction (antithetic variates, control variates, importance sampling)
  - Markov Chain Monte Carlo (MCMC) and Metropolis-Hastings algorithm
  - burn-in, effective sample size (ESS) and R-hat diagnostics
sources:
  - "Walpole, Myers, Myers & Ye, Probability & Statistics for Engineers & Scientists, 9th ed., Ch. 18"
  - "Gelman, Carlin, Stern, Dunson, Vehtari & Rubin, Bayesian Data Analysis, 3rd ed., Ch. 1-2, 10-11"
  - "Ross, Introduction to Probability Models, 12th ed., Ch. 4, 6, 11"
  - "Rubinstein & Kroese, Simulation and the Monte Carlo Method, 3rd ed., Ch. 1-5"
status: unread
board-subject: MESL
tags:
  - engineering-data-analysis
  - bayesian-inference
  - markov-chains
  - monte-carlo
  - mcmc
  - optional-topic
  - reading-pack
needs:
  - "[[Random Variables and Discrete-Continuous Probability Distributions]]"
  - "[[Statistical inference, regression & DOE]]"
---
# Bayesian Inference, Markov Chains, and Monte Carlo Simulation (optional)

> [!abstract] Overview
> - **Section 1** extends Bayes' theorem from discrete events to continuous unknown parameters, develops the Beta-Binomial, Gamma-Poisson, and Normal-Normal conjugate families, and contrasts Bayesian credible intervals against frequentist confidence intervals (Worked Examples 1 and 2).
> - **Section 2** builds discrete-time Markov chains from the memoryless transition property through Chapman-Kolmogorov $n$-step forecasting, steady-state availability, and absorbing-chain Mean Time to Failure (Worked Examples 3 and 4).
> - **Section 3** generalizes state transitions to continuous time using exponential holding times and rate generator matrices for repairable plant equipment and redundant standby pumps (Worked Example 5).
> - **Section 4** develops Monte Carlo simulation from the Law of Large Numbers, derives inverse transform and Box-Muller random variate generators, and propagates uncertainty through mechanical stress-strength interference with $O(1/\sqrt{N})$ error bounds (Worked Example 6).
> - **Section 5** introduces variance reduction methods and links Markov chains back to Bayesian inference through the Metropolis-Hastings MCMC algorithm and convergence diagnostics (Worked Example 7).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Walpole, Myers, Myers and Ye, *Probability & Statistics for Engineers & Scientists*, 9th ed., Ch. 18 (`Walpole 9e`); Gelman, Carlin, Stern, Dunson, Vehtari and Rubin, *Bayesian Data Analysis*, 3rd ed., Ch. 1, 2, 10, and 11 (`Gelman BDA3`); Sheldon M. Ross, *Introduction to Probability Models*, 12th ed., Ch. 4, 6, and 11 (`Ross 12e`); and Reuven Y. Rubinstein and Dirk P. Kroese, *Simulation and the Monte Carlo Method*, 3rd ed., Ch. 1 to 5 (`Rubinstein & Kroese 3e`).

**How to read this pack.** This is an optional expanded-learning pack outside the core Philippine ME board syllabus. Sections 1, 2, and 4 are independent entry points for Bayesian updating, Markov state models, and Monte Carlo simulation. Section 3 builds directly on Section 2 and the exponential distribution, while Section 5 combines Section 1 (Bayesian posteriors), Section 2 (stationary Markov chains), and Section 4 (Monte Carlo sampling) into Markov Chain Monte Carlo.

**Assumed background.** Discrete and continuous PDFs, CDFs, expectation, variance, Binomial, Poisson, Normal, Exponential, Gamma, and Weibull models from [[Random Variables and Discrete-Continuous Probability Distributions]]; sampling distributions, Central Limit Theorem, Maximum Likelihood Estimation (MLE), and frequentist confidence intervals from [[Statistical inference, regression & DOE]]. Basic matrix multiplication and solving small linear systems are used in Sections 2 and 3.

---

## 1. Bayesian inference: priors, likelihoods and conjugate updating

In [[Statistical inference, regression & DOE]], unknown population parameters such as a lot defect fraction $\theta$ or a mean yield strength $\mu$ were treated as fixed, unknown constants. Uncertainty lived only in the random sample drawn from the population. That frequentist setup works cleanly when sample sizes are large and prior engineering experience is ignored, but mechanical engineers rarely walk into a test blind. Before testing nine tensile bars of a new steel heat, the mill certificate and prior heats already tell you the yield strength is near 420 MPa, not 50 MPa or 2000 MPa.

**Bayesian inference** puts prior engineering knowledge and new test data on the same probability scale. It treats the unknown parameter $\theta$ itself as a random variable with a probability distribution that updates every time new observations $y$ arrive.

### 1.1 From frequentist parameters to posterior distributions

Suppose $\theta$ is an unknown continuous parameter (such as a defect rate or failure rate) and $y = (y_1, y_2, \dots, y_n)$ is the observed data vector. Applying Bayes' theorem to continuous densities gives the core updating law:

$$p(\theta \mid y) = \frac{p(y \mid \theta)\, p(\theta)}{p(y)} = \frac{p(y \mid \theta)\, p(\theta)}{\int p(y \mid \theta)\, p(\theta)\, d\theta}$$

*(Walpole 9e, Ch. 18.2, p. 709; Gelman BDA3, Ch. 1.3)*

Because the denominator $p(y) = \int p(y \mid \theta) p(\theta)\, d\theta$ integrates over all $\theta$, it is a constant with respect to $\theta$ once the data $y$ are observed. Its only job is to normalize the numerator so the posterior density integrates to 1. Dropping that constant leaves the proportional form used in nearly every analytical derivation:

$$p(\theta \mid y) \propto p(y \mid \theta)\, p(\theta)$$

Read this expression in plain words: **posterior is proportional to likelihood times prior**.

> [!info] Prior, likelihood, and posterior
> - **Prior distribution $p(\theta)$:** the probability distribution expressing knowledge or uncertainty about parameter $\theta$ before observing the current sample $y$.
> - **Likelihood function $L(\theta \mid y) = p(y \mid \theta)$:** the probability (or density) of observing the fixed data $y$ as a function of the candidate parameter $\theta$. It is not a probability distribution over $\theta$ because it does not integrate to 1 with respect to $\theta$.
> - **Posterior distribution $p(\theta \mid y)$:** the updated probability distribution of $\theta$ after combining the prior with the observed data $y$ through Bayes' theorem.
> - **Marginal likelihood (evidence) $p(y)$:** the normalizing integral $\int p(y \mid \theta) p(\theta)\, d\theta$ that scales the product $p(y \mid \theta) p(\theta)$ into a valid PDF.
>
> *(Gelman BDA3, Ch. 1.3; Walpole 9e, Ch. 18.2)*

> [!tip] Quick fact
> **Sequential updating invariance:** Updating a prior with batch 1 to get posterior 1, then using posterior 1 as the new prior for batch 2, produces the exact same final posterior as pooling both batches and updating once. *(Gelman BDA3, Ch. 1.3)*

### 1.2 Conjugate priors: Beta-Binomial, Gamma-Poisson and Normal-Normal

Evaluating the normalizing integral $p(y) = \int p(y \mid \theta) p(\theta)\, d\theta$ in closed form is difficult for arbitrary priors. A **conjugate prior** avoids integration altogether: when the prior and likelihood belong to a matched mathematical family, their product has the exact same functional form as the prior, so the posterior belongs to the same distribution family with updated parameters.

> [!info] Conjugate prior
> A prior family $\mathcal{P}$ is **conjugate** to a likelihood $p(y \mid \theta)$ when every prior $p(\theta) \in \mathcal{P}$ yields a posterior $p(\theta \mid y) \in \mathcal{P}$ in the same parametric family. Updating reduces to simple algebraic addition of hyperparameters and sufficient statistics.
>
> *(Gelman BDA3, Ch. 2.4; Walpole 9e, Ch. 18.2)*

Three conjugate pairs cover most engineering reliability, quality, and measurement problems:

| Engineering model | Likelihood $p(y \mid \theta)$ | Conjugate prior $p(\theta)$ | Posterior $p(\theta \mid y)$ | Posterior mean $E[\theta \mid y]$ |
|---|---|---|---|---|
| Defect fraction $\theta \in (0,1)$ | $\text{Binomial}(n, \theta)$ with $k$ defects | $\text{Beta}(\alpha_0, \beta_0)$ | $\text{Beta}(\alpha_0 + k,\; \beta_0 + n - k)$ | $\dfrac{\alpha_0 + k}{\alpha_0 + \beta_0 + n}$ |
| Failure rate $\lambda > 0$ | $\text{Poisson}(\lambda T)$ with $k$ events in time $T$ | $\text{Gamma}(\alpha_0, \beta_0)$ (rate $\beta_0$) | $\text{Gamma}(\alpha_0 + k,\; \beta_0 + T)$ | $\dfrac{\alpha_0 + k}{\beta_0 + T}$ |
| Population mean $\mu$ (known $\sigma$) | $\text{Normal}(\mu, \sigma^2)$ with sample mean $\bar{x}$ ($n$ obs) | $\text{Normal}(\mu_0, \tau_0^2)$ | $\text{Normal}(\mu_1, \tau_1^2)$ | $\dfrac{\frac{\mu_0}{\tau_0^2} + \frac{n\bar{x}}{\sigma^2}}{\frac{1}{\tau_0^2} + \frac{n}{\sigma^2}}$ |

*(Gelman BDA3, Ch. 2.1 to 2.6, pp. 29 to 33; Walpole 9e, Ch. 18.2 to 18.3, p. 709)*

Notice the physical meaning of the parameters in all three rows:
1. **Beta-Binomial:** The Beta PDF is $p(\theta) \propto \theta^{\alpha_0 - 1}(1 - \theta)^{\beta_0 - 1}$ on $(0, 1)$, with mean $\alpha_0 / (\alpha_0 + \beta_0)$ and variance $\alpha_0 \beta_0 / [(\alpha_0 + \beta_0)^2 (\alpha_0 + \beta_0 + 1)]$. The prior hyperparameters act as **pseudo-counts**: $\alpha_0$ prior defects and $\beta_0$ prior good parts out of $\alpha_0 + \beta_0$ virtual trials. Observing $k$ real defects and $n - k$ real good parts simply adds to those counts. Setting $\alpha_0 = 1, \beta_0 = 1$ gives the flat uniform prior $U(0, 1)$.
2. **Gamma-Poisson:** Using the shape-rate parameterization $p(\lambda) \propto \lambda^{\alpha_0 - 1} e^{-\beta_0 \lambda}$ (where mean is $\alpha_0 / \beta_0$ and variance is $\alpha_0 / \beta_0^2$), $\alpha_0$ acts as prior observed failure events and $\beta_0$ acts as prior exposure time. Observing $k$ failures over $T$ operating hours updates the posterior to $\text{Gamma}(\alpha_0 + k, \beta_0 + T)$. Note that [[Random Variables and Discrete-Continuous Probability Distributions]] uses the shape-scale form $\Gamma(\alpha, \beta_{\text{scale}})$ where $\beta_{\text{scale}} = 1 / \beta_{\text{rate}}$; always check whether a table gives scale or rate before adding exposure time $T$.
3. **Normal-Normal:** Define **precision** as the reciprocal of variance: $\kappa_0 = 1/\tau_0^2$ (prior precision) and $\kappa_{\text{data}} = n/\sigma^2$ (sample mean precision). Under conjugate updating, precisions add directly:

$$\frac{1}{\tau_1^2} = \frac{1}{\tau_0^2} + \frac{n}{\sigma^2}, \qquad \mu_1 = \frac{\kappa_0 \mu_0 + \kappa_{\text{data}} \bar{x}}{\kappa_0 + \kappa_{\text{data}}}$$

Because $\kappa_0 / (\kappa_0 + \kappa_{\text{data}}) + \kappa_{\text{data}} / (\kappa_0 + \kappa_{\text{data}}) = 1$, the posterior mean $\mu_1$ is a **precision-weighted average** of the prior mean $\mu_0$ and the sample mean $\bar{x}$. As the sample size $n \to \infty$, $\kappa_{\text{data}}$ dominates $\kappa_0$ and $\mu_1 \to \bar{x}$, so data overwhelm the prior.

> [!tip] Quick fact
> **Precision adds in Normal-Normal updating:** Posterior precision equals prior precision plus data precision ($1/\tau_1^2 = 1/\tau_0^2 + n/\sigma^2$). Consequently, the posterior variance $\tau_1^2$ is always strictly smaller than both the prior variance $\tau_0^2$ and the sample-mean variance $\sigma^2/n$. *(Gelman BDA3, Ch. 2.5)*

### 1.3 Point estimates (posterior mean, MAP) and credible intervals vs. confidence intervals

When a design calculation needs a single number rather than a full curve, Bayesian analysis summarizes the posterior with a point estimate and an interval:
- **Posterior mean (Bayes estimator under squared-error loss):** $\hat{\theta}_{\text{Bayes}} = E[\theta \mid y] = \int \theta\, p(\theta \mid y)\, d\theta$. Minimizing expected squared error $E[(\theta - \hat{\theta})^2 \mid y]$ selects the posterior mean *(Walpole 9e, Ch. 18.3)*.
- **Maximum A Posteriori (MAP) estimate:** $\hat{\theta}_{\text{MAP}} = \arg\max_{\theta} p(\theta \mid y)$, the mode of the posterior. For $\text{Beta}(\alpha_1, \beta_1)$ with $\alpha_1 > 1, \beta_1 > 1$, the mode is $(\alpha_1 - 1)/(\alpha_1 + \beta_1 - 2)$. Under a flat prior, MAP equals the frequentist Maximum Likelihood Estimate (MLE).
- **Credible interval:** A $100(1 - \alpha)\%$ Bayesian credible interval $[L, U]$ satisfies $P(L \le \theta \le U \mid y) = 1 - \alpha$ directly.

> [!info] Credible interval vs. frequentist confidence interval
> - **Bayesian 95% credible interval:** Given the observed data and prior, there is a 95% probability that the true parameter $\theta$ lies inside $[L, U]$.
> - **Frequentist 95% confidence interval** (from [[Statistical inference, regression & DOE]]): The true parameter $\theta$ is fixed, so the probability refers to the long-run capture rate of the random interval procedure across repeated samples, not the probability that $\theta$ lies in one realized interval.
>
> *(Gelman BDA3, Ch. 2.3; Walpole 9e, Ch. 18.3)*

![[eda-bmc-01-beta-binomial-updating.webp|480]]
*Prior Beta(2, 38), scaled Binomial likelihood (5 defects in 60 shafts), and updated posterior Beta(7, 93) with shaded 95% equal-tailed credible interval for Worked Example 1. Computed from Beta-Binomial conjugate equations.*

> [!example] Worked Example 1. Beta-Binomial updating of a CNC machining cell defect rate
> **Problem.** Historical shop records for a CNC turning cell suggest a defect fraction $\theta$ modeled by a $\text{Beta}(\alpha_0 = 2, \beta_0 = 38)$ prior (mean $5.0\%$). After a tool-holder overhaul, an inspector checks $n = 60$ shafts and finds $k = 5$ out-of-tolerance parts. Find (a) the posterior distribution, (b) the posterior mean, MAP estimate, and posterior standard deviation, (c) the 95% equal-tailed credible interval, and (d) the posterior probability that the true defect rate exceeds the $10\%$ rework threshold.
>
> **Basis.** Independent Bernoulli trials with constant defect probability $\theta$; Beta-Binomial conjugacy *(Walpole 9e, Ch. 18.2, p. 709; Gelman BDA3, Ch. 2.1, p. 29)*.
>
> **Step 1. Update the Beta hyperparameters.**
> $$\alpha_1 = \alpha_0 + k = 2 + 5 = 7$$
> $$\beta_1 = \beta_0 + (n - k) = 38 + (60 - 5) = 93$$
> Posterior distribution: $\theta \mid y \sim \text{Beta}(7, 93)$.
>
> **Step 2. Compute posterior mean, MAP estimate, and standard deviation.**
> $$E[\theta \mid y] = \frac{\alpha_1}{\alpha_1 + \beta_1} = \frac{7}{7 + 93} = \frac{7}{100} = 0.0700 \text{ (or } 7.00\%)$$
> $$\hat{\theta}_{\text{MAP}} = \frac{\alpha_1 - 1}{\alpha_1 + \beta_1 - 2} = \frac{7 - 1}{100 - 2} = \frac{6}{98} = 0.0612 \text{ (or } 6.12\%)$$
> $$\text{SD}(\theta \mid y) = \sqrt{\frac{\alpha_1 \beta_1}{(\alpha_1 + \beta_1)^2(\alpha_1 + \beta_1 + 1)}} = \sqrt{\frac{7(93)}{100^2(101)}} = \sqrt{\frac{651}{1{,}010{,}000}} = 0.0254$$
>
> Notice how the posterior mean ($0.0700$) sits between the prior mean ($0.0500$) and the sample MLE ($\hat{p} = 5/60 = 0.0833$), weighted by their effective sample sizes ($40$ virtual prior trials vs. $60$ real trials).
>
> **Step 3. Evaluate the 95% equal-tailed credible interval and tail probability.**
> Using the inverse CDF of $\text{Beta}(7, 93)$ at $0.025$ and $0.975$:
> $$L = F^{-1}_{\text{Beta}(7,93)}(0.025) = 0.0289, \qquad U = F^{-1}_{\text{Beta}(7,93)}(0.975) = 0.1273$$
> Using the CDF of $\text{Beta}(7, 93)$ at $\theta = 0.10$:
> $$P(\theta > 0.10 \mid y) = 1 - F_{\text{Beta}(7,93)}(0.10) = 0.1234 \text{ (or } 12.34\%)$$
>
> > [!success] Answer
> > (a) $\theta \mid y \sim \text{Beta}(7, 93)$; (b) posterior mean $= 7.00\%$, MAP $= 6.12\%$, $\text{SD} = 2.54\%$; (c) 95% credible interval $= [2.89\%, 12.73\%]$; (d) $P(\theta > 0.10 \mid y) = 12.34\%$.

> [!example] Worked Example 2. Normal-Normal updating of steel alloy yield strength
> **Problem.** Prior mill records for a normalized carbon steel batch indicate mean yield strength $\mu \sim N(\mu_0 = 420\ \text{MPa}, \tau_0^2 = 15^2\ \text{MPa}^2)$. Tensile tests on $n = 9$ specimens from a new furnace heat give sample mean $\bar{x} = 436\ \text{MPa}$ with known test-to-test standard deviation $\sigma = 20\ \text{MPa}$. Compute the posterior distribution of $\mu$ and its 95% credible interval.
>
> **Basis.** Normal likelihood with known $\sigma$ and conjugate Normal prior *(Gelman BDA3, Ch. 2.5; Walpole 9e, Ch. 18.2)*.
>
> **Step 1. Compute prior precision and data precision.**
> $$\kappa_0 = \frac{1}{\tau_0^2} = \frac{1}{(15\ \text{MPa})^2} = 0.004444\ \text{MPa}^{-2}$$
> $$\kappa_{\text{data}} = \frac{n}{\sigma^2} = \frac{9}{(20\ \text{MPa})^2} = 0.022500\ \text{MPa}^{-2}$$
>
> **Step 2. Find posterior precision and posterior standard deviation.**
> $$\kappa_1 = \kappa_0 + \kappa_{\text{data}} = 0.004444 + 0.022500 = 0.026944\ \text{MPa}^{-2}$$
> $$\tau_1 = \frac{1}{\sqrt{\kappa_1}} = \frac{1}{\sqrt{0.026944\ \text{MPa}^{-2}}} = 6.092\ \text{MPa}$$
>
> **Step 3. Compute the precision-weighted posterior mean.**
> $$\mu_1 = \frac{\kappa_0 \mu_0 + \kappa_{\text{data}} \bar{x}}{\kappa_1} = \frac{(0.004444)(420\ \text{MPa}) + (0.022500)(436\ \text{MPa})}{0.026944} = 433.36\ \text{MPa}$$
>
> **Step 4. Construct the 95% credible interval.**
> Because the posterior is Normal, the 95% interval uses $z_{0.025} = 1.96$:
> $$\mu_1 \pm 1.96\tau_1 = 433.36 \pm 1.96(6.092) = 433.36 \pm 11.94 = [421.42,\; 445.30]\ \text{MPa}$$
>
> > [!success] Answer
> > $\mu \mid \bar{x} \sim N(433.36\ \text{MPa},\; 6.092^2\ \text{MPa}^2)$; 95% credible interval is $[421.42,\; 445.30]\ \text{MPa}$.

---

## 2. Discrete-time Markov chains and long-run reliability

Random variables in [[Random Variables and Discrete-Continuous Probability Distributions]] modeled single snapshots or independent repeated trials. Real plant equipment evolves over time: a centrifugal pump that is degraded on Shift 1 is far more likely to fail on Shift 2 than a freshly overhauled pump. A **stochastic process** $\{X_n : n = 0, 1, 2, \dots\}$ tracks the random state of a system across discrete time steps.

### 2.1 The Markov property and transition probability matrix

A stochastic process with finite or countable state space $S = \{0, 1, \dots, m\}$ is a **discrete-time Markov chain (DTMC)** when the probability of moving to the next state depends only on the current state and not on the earlier path taken to get there.

> [!info] Markov property and transition probability matrix
> A process $\{X_n\}$ satisfies the **Markov property** if for all states $i, j$ and all past histories:
> $$P(X_{n+1} = j \mid X_n = i, X_{n-1} = i_{n-1}, \dots, X_0 = i_0) = P(X_{n+1} = j \mid X_n = i) = P_{ij}$$
> When $P_{ij}$ does not change with $n$, the chain is **time-homogeneous**, and the $m \times m$ matrix $\mathbf{P} = [P_{ij}]$ is the **one-step transition probability matrix**. Every entry satisfies $P_{ij} \ge 0$ and every row sums to 1:
> $$\sum_{j \in S} P_{ij} = 1 \quad \text{for every state } i \in S$$
>
> *(Ross 12e, Ch. 4.1)*

> [!tip] Quick fact
> **Row-stochastic check:** In a transition matrix $\mathbf{P}$, row $i$ lists all outgoing probabilities from state $i$, so **each row sums to 1**. Columns do not need to sum to 1 unless the chain is doubly stochastic. *(Ross 12e, Ch. 4.1)*

### 2.2 Chapman-Kolmogorov equations and $n$-step transitions

To forecast the pump's state $n$ shifts ahead, sum over all intermediate states $k$ that the system could pass through at step $m$. That law of total probability is the **Chapman-Kolmogorov equation**:

$$P_{ij}^{(n+m)} = \sum_{k \in S} P_{ik}^{(n)} P_{kj}^{(m)}$$

In matrix notation, this sum is ordinary matrix multiplication: $\mathbf{P}^{(n+m)} = \mathbf{P}^{(n)} \mathbf{P}^{(m)}$, which immediately gives the **$n$-step transition matrix** as the $n$-th matrix power of $\mathbf{P}$:

$$\mathbf{P}^{(n)} = \mathbf{P}^n$$

If the initial state distribution at $n = 0$ is the row vector $\mathbf{p}^{(0)} = [P(X_0 = 0), P(X_0 = 1), \dots]$, then the state distribution after $n$ steps is:

$$\mathbf{p}^{(n)} = \mathbf{p}^{(0)} \mathbf{P}^n$$

*(Ross 12e, Ch. 4.2)*

### 2.3 State classification, ergodicity and steady-state distributions

As $n$ grows large, does the probability of finding the pump in the Operating state settle down to a fixed fraction independent of how the pump started? That depends on the structure of the state graph:
- **Accessible and communicating states:** State $j$ is accessible from $i$ if $P_{ij}^{(n)} > 0$ for some $n \ge 0$. If $i$ and $j$ are mutually accessible, they communicate. A chain is **irreducible** if all states communicate in one single class.
- **Periodicity:** The period $d(i)$ of state $i$ is the greatest common divisor of all step counts $n \ge 1$ with $P_{ii}^{(n)} > 0$. If $d(i) = 1$, state $i$ is **aperiodic** (a self-loop $P_{ii} > 0$ immediately guarantees $d(i) = 1$).
- **Recurrent vs. transient states:** A state is **recurrent** if the chain is guaranteed (probability 1) to return to it eventually; it is **transient** if there is a positive probability of never returning.
- **Ergodic chain:** A finite-state chain that is **irreducible and aperiodic** is ergodic (also called regular when $\mathbf{P}^k$ has all strictly positive entries for some $k$).

For any finite ergodic Markov chain, a unique **steady-state (stationary) distribution** row vector $\boldsymbol{\pi} = [\pi_0, \pi_1, \dots, \pi_{m-1}]$ exists such that $\lim_{n \to \infty} P_{ij}^{(n)} = \pi_j$ regardless of the starting state $i$. It satisfies the linear balance system:

$$\boldsymbol{\pi} \mathbf{P} = \boldsymbol{\pi}, \qquad \sum_{j \in S} \pi_j = 1$$

*(Ross 12e, Ch. 4.3 to 4.4)*

> [!tip] Quick fact
> **Solving $\boldsymbol{\pi}\mathbf{P} = \boldsymbol{\pi}$:** The $m$ equations in $\boldsymbol{\pi}(\mathbf{P} - \mathbf{I}) = \mathbf{0}$ are linearly dependent because every row of $\mathbf{P}$ sums to 1. Always drop one balance equation and replace it with the normalization condition $\sum \pi_j = 1$. For a 2-state chain with $P_{01} = \alpha$ and $P_{10} = \beta$, the solution is $\pi_0 = \frac{\beta}{\alpha + \beta}$ and $\pi_1 = \frac{\alpha}{\alpha + \beta}$. *(Ross 12e, Ch. 4.4)*

![[eda-bmc-02-markov-pump-states.webp|480]]
*Left: 3-state centrifugal pump transition graph with outgoing shift probabilities. Right: convergence of state probabilities $p_j^{(n)}$ to the steady-state vector $\boldsymbol{\pi} = [0.666, 0.252, 0.082]$ within 10 shifts (Worked Example 3).*

> [!example] Worked Example 3. Two-step forecast and steady-state availability of a centrifugal pump
> **Problem.** At the end of each 8-hour shift, a plant centrifugal pump is inspected and classified as State 0 (Operating), State 1 (Degraded), or State 2 (Failed / under repair). Historical maintenance logs give the shift-to-shift transition matrix:
> $$\mathbf{P} = \begin{bmatrix} 0.85 & 0.12 & 0.03 \\ 0.20 & 0.65 & 0.15 \\ 0.60 & 0.10 & 0.30 \end{bmatrix}$$
> Find (a) the probability that a pump currently Operating will be Failed two shifts later, and (b) the long-run steady-state fraction of shifts spent in each state.
>
> **Basis.** Time-homogeneous finite DTMC; all entries of $\mathbf{P}$ are strictly positive, so the chain is irreducible and aperiodic (ergodic) *(Ross 12e, Ch. 4.2, 4.4)*.
>
> **Step 1. Compute $P_{02}^{(2)}$ via Chapman-Kolmogorov (row 0 of $\mathbf{P}$ dotted with column 2 of $\mathbf{P}$).**
> $$P_{02}^{(2)} = P_{00}P_{02} + P_{01}P_{12} + P_{02}P_{22}$$
> $$P_{02}^{(2)} = (0.85)(0.03) + (0.12)(0.15) + (0.03)(0.30) = 0.0255 + 0.0180 + 0.0090 = 0.0525$$
>
> **Step 2. Write the steady-state balance equations $\boldsymbol{\pi}\mathbf{P} = \boldsymbol{\pi}$.**
> Column 0: $0.85\pi_0 + 0.20\pi_1 + 0.60\pi_2 = \pi_0 \implies -0.15\pi_0 + 0.20\pi_1 + 0.60\pi_2 = 0$
> Column 1: $0.12\pi_0 + 0.65\pi_1 + 0.10\pi_2 = \pi_1 \implies 0.12\pi_0 - 0.35\pi_1 + 0.10\pi_2 = 0$
> Normalization (replacing Column 2): $\pi_0 + \pi_1 + \pi_2 = 1$
>
> **Step 3. Solve the $3 \times 3$ linear system.**
> From Column 1, $\pi_2 = 3.5\pi_1 - 1.2\pi_0$. Substitute into Column 0:
> $$-0.15\pi_0 + 0.20\pi_1 + 0.60(3.5\pi_1 - 1.2\pi_0) = 0$$
> $$-0.87\pi_0 + 2.30\pi_1 = 0 \implies \pi_1 = \frac{0.87}{2.30}\pi_0 = 0.37826\,\pi_0$$
> Then $\pi_2 = 3.5(0.37826\pi_0) - 1.2\pi_0 = 0.12391\,\pi_0$.
> Apply normalization $\pi_0 + \pi_1 + \pi_2 = 1$:
> $$\pi_0(1 + 0.37826 + 0.12391) = 1 \implies 1.50217\,\pi_0 = 1 \implies \pi_0 = 0.6657$$
> $$\pi_1 = 0.37826(0.6657) = 0.2518, \qquad \pi_2 = 0.12391(0.6657) = 0.0825$$
>
> > [!success] Answer
> > (a) $P(X_2 = \text{Failed} \mid X_0 = \text{Operating}) = 0.0525$ ($5.25\%$); (b) steady-state fractions are $\pi_0 = 66.57\%$ Operating, $\pi_1 = 25.18\%$ Degraded, and $\pi_2 = 8.25\%$ Failed.

### 2.4 Absorbing Markov chains and mean time to failure (MTTF)

Not every engineering system is repairable. A turbine blade or rolling-element bearing that progresses through wear stages until scrapping enters an **absorbing state** ($P_{ii} = 1$) from which it never leaves.

Order the states so that the $t$ transient states come first and the $r$ absorbing states come last. The transition matrix splits into canonical block form:

$$\mathbf{P} = \begin{bmatrix} \mathbf{Q} & \mathbf{R} \\ \mathbf{0} & \mathbf{I}_r \end{bmatrix}$$

where $\mathbf{Q}$ ($t \times t$) gives transitions among transient states and $\mathbf{R}$ ($t \times r$) gives transitions from transient states into absorbing states. Summing $\mathbf{Q}^0 + \mathbf{Q}^1 + \mathbf{Q}^2 + \dots$ yields the **fundamental matrix**:

$$\mathbf{N} = (\mathbf{I}_t - \mathbf{Q})^{-1}$$

When the chain starts in transient state $i$, entry $N_{ij}$ equals the **expected number of visits to transient state $j$ before absorption**. Summing across row $i$ (multiplying by a column vector of ones $\mathbf{1}$) gives the **expected number of steps until absorption** (discrete Mean Time to Failure, MTTF):

$$\mathbf{t} = \mathbf{N}\mathbf{1}, \qquad \mathbf{B} = \mathbf{N}\mathbf{R}$$

where entry $B_{ik}$ gives the probability that a chain starting in transient state $i$ is eventually absorbed in absorbing state $k$ *(Ross 12e, Ch. 4.6)*.

> [!example] Worked Example 4. Absorbing Markov chain for turbine blade wear and MTTF
> **Problem.** A gas turbine blade is inspected after every 1,000-hour operating cycle and graded into transient states 0 (New), 1 (Worn), or 2 (Cracked), or absorbing state 3 (Retired / scrapped). The transition submatrix among transient states is:
> $$\mathbf{Q} = \begin{bmatrix} 0.70 & 0.25 & 0.05 \\ 0 & 0.60 & 0.30 \\ 0 & 0 & 0.50 \end{bmatrix}$$
> with retirement column $\mathbf{R} = [0,\; 0.10,\; 0.50]^T$. Find the fundamental matrix $\mathbf{N}$ and the expected number of operating cycles before retirement (MTTF) for a New blade.
>
> **Basis.** Absorbing DTMC with upper-triangular transient matrix $\mathbf{Q}$; one cycle $= 1{,}000\ \text{h}$ *(Ross 12e, Ch. 4.6)*.
>
> **Step 1. Form $\mathbf{I} - \mathbf{Q}$.**
> $$\mathbf{I} - \mathbf{Q} = \begin{bmatrix} 0.30 & -0.25 & -0.05 \\ 0 & 0.40 & -0.30 \\ 0 & 0 & 0.50 \end{bmatrix}$$
>
> **Step 2. Invert $\mathbf{I} - \mathbf{Q}$ (upper-triangular back-substitution) to obtain $\mathbf{N}$.**
> Diagonal entries are reciprocals: $N_{00} = 1/0.30 = 3.3333$, $N_{11} = 1/0.40 = 2.5000$, $N_{22} = 1/0.50 = 2.0000$.
> Off-diagonal entries from $(\mathbf{I} - \mathbf{Q})\mathbf{N} = \mathbf{I}$:
> $$0.40 N_{12} - 0.30(2.0000) = 0 \implies N_{12} = 1.5000$$
> $$0.30 N_{01} - 0.25(2.5000) = 0 \implies N_{01} = 2.0833$$
> $$0.30 N_{02} - 0.25(1.5000) - 0.05(2.0000) = 0 \implies N_{02} = \frac{0.4750}{0.30} = 1.5833$$
> $$\mathbf{N} = \begin{bmatrix} 3.3333 & 2.0833 & 1.5833 \\ 0 & 2.5000 & 1.5000 \\ 0 & 0 & 2.0000 \end{bmatrix}$$
>
> **Step 3. Sum each row to find expected cycles to retirement $\mathbf{t} = \mathbf{N}\mathbf{1}$.**
> $$t_0 = 3.3333 + 2.0833 + 1.5833 = 7.000\ \text{cycles} = 7{,}000\ \text{hours}$$
> $$t_1 = 2.5000 + 1.5000 = 4.000\ \text{cycles}, \qquad t_2 = 2.000\ \text{cycles}$$
>
> > [!success] Answer
> > A New blade spends an expected $3.33$ cycles in New, $2.08$ cycles in Worn, and $1.58$ cycles in Cracked before retirement. Its exact $\text{MTTF}$ is $7.00\ \text{cycles}$ ($7{,}000\ \text{operating hours}$).

---

## 3. Continuous-time Markov chains and birth-death availability

In a power plant or refinery, equipment failures and repairs do not wait for the end of an 8-hour shift; they happen at arbitrary continuous instants $t \ge 0$. A **continuous-time Markov chain (CTMC)** $\{X(t) : t \ge 0\}$ keeps the Markov memoryless property across continuous time. Because the exponential distribution is the unique continuous memoryless distribution (from [[Random Variables and Discrete-Continuous Probability Distributions]]), the holding time spent in every state $i$ before jumping to another state must follow an exponential distribution.

### 3.1 Exponential holding times and generator matrix $Q$

In a CTMC, each pair of distinct states $i \neq j$ has a nonnegative **transition rate** $q_{ij} \ge 0$ (units of $\text{h}^{-1}$ or $\text{day}^{-1}$). The total rate of leaving state $i$ is $v_i = \sum_{j \neq i} q_{ij}$, so the holding time in state $i$ is $\text{Exp}(v_i)$ with mean $1/v_i$. Collecting these rates into the **infinitesimal generator matrix** $\mathbf{Q}$ (distinct from the DTMC transient submatrix in Section 2.4):
- Off-diagonal entries: $q_{ij} \ge 0$ for $i \neq j$.
- Diagonal entries: $q_{ii} = -\sum_{j \neq i} q_{ij} = -v_i$, so **every row of $\mathbf{Q}$ sums to 0**.

The state probabilities $\mathbf{p}(t) = [p_0(t), p_1(t), \dots]$ evolve according to the **Kolmogorov forward differential equations**:

$$\frac{d\mathbf{p}(t)}{dt} = \mathbf{p}(t)\mathbf{Q}$$

Setting $d\mathbf{p}/dt = \mathbf{0}$ yields the **steady-state global balance equations**:

$$\boldsymbol{\pi}\mathbf{Q} = \mathbf{0}, \qquad \sum_{j \in S} \pi_j = 1$$

*(Ross 12e, Ch. 6.2 to 6.5)*

> [!tip] Quick fact
> **Rate balance in one line:** At steady state in any CTMC, total probability flow out of state $j$ equals total probability flow into state $j$: $\pi_j \sum_{k \neq j} q_{jk} = \sum_{k \neq j} \pi_k q_{kj}$. Notice that rows of a DTMC matrix $\mathbf{P}$ sum to **1**, whereas rows of a CTMC generator $\mathbf{Q}$ sum to **0**. *(Ross 12e, Ch. 6.5)*

### 3.2 Two-state repairable unit and $M/M/1$ maintenance queue

Consider a single repairable machine (such as a boiler feed pump) with constant failure rate $\lambda$ ($\text{MTBF} = 1/\lambda$) and constant repair rate $\mu$ ($\text{MTTR} = 1/\mu$). State 1 is Up and State 0 is Down. The generator matrix is:

$$\mathbf{Q} = \begin{bmatrix} -\mu & \mu \\ \lambda & -\lambda \end{bmatrix}$$

Solving $\frac{dA(t)}{dt} = -\lambda A(t) + \mu [1 - A(t)]$ with initial condition $A(0) = 1$ (unit starts Up) gives the **instantaneous availability** $A(t) = P(X(t) = 1)$:

$$A(t) = \frac{\mu}{\lambda + \mu} + \frac{\lambda}{\lambda + \mu} e^{-(\lambda + \mu)t}$$

Taking $t \to \infty$ eliminates the exponential transient and leaves the **steady-state availability**:

$$A_{\infty} = \frac{\mu}{\lambda + \mu} = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}, \qquad U_{\infty} = 1 - A_{\infty} = \frac{\lambda}{\lambda + \mu}$$

*(Ross 12e, Ch. 6.3, 6.5)*

This two-state system is the simplest **birth-death process**, where transitions occur only between adjacent states $n \to n+1$ (rate $\lambda_n$) and $n \to n-1$ (rate $\mu_n$). For any birth-death process, detailed balance between adjacent states ($\pi_n \lambda_n = \pi_{n+1} \mu_{n+1}$) solves the steady-state distribution directly without inverting matrices:

$$\pi_n = \pi_0 \prod_{k=0}^{n-1} \frac{\lambda_k}{\mu_{k+1}}, \qquad \pi_0 = \left(1 + \sum_{n=1}^{\infty} \prod_{k=0}^{n-1} \frac{\lambda_k}{\mu_{k+1}}\right)^{-1}$$

When $\lambda_n = \lambda$ and $\mu_n = \mu$ for all $n \ge 0$ with utilization $\rho = \lambda/\mu < 1$, this yields the classic **$M/M/1$ maintenance queue**: $\pi_n = (1 - \rho)\rho^n$, with expected number of machines in the repair shop $L = \frac{\rho}{1 - \rho}$ and expected turnaround time $W = \frac{1}{\mu - \lambda}$ *(Ross 12e, Ch. 6.5, 8.3)*.

![[eda-bmc-03-ctmc-availability.webp|480]]
*Transient CTMC availability $A(t)$ converging to steady state $A_{\infty} = 95.24\%$ for a single boiler feed pump starting Up vs. Down, compared against a 2-unit active parallel redundant configuration (Worked Example 5).*

> [!example] Worked Example 5. Repairable boiler feed pump availability and redundancy
> **Problem.** A boiler feed pump has constant failure rate $\lambda = 0.002\ \text{h}^{-1}$ ($\text{MTBF} = 500\ \text{h}$) and constant repair rate $\mu = 0.04\ \text{h}^{-1}$ ($\text{MTTR} = 25\ \text{h}$). Find (a) the steady-state availability $A_{\infty}$, (b) the instantaneous availability $A(24\ \text{h})$ given the pump starts Up at $t = 0$, and (c) the steady-state system availability if two identical pumps run in active parallel (system is Up if at least one pump is Up) when served by (i) two independent repair crews vs. (ii) one shared repair crew.
>
> **Basis.** Continuous-time Markov chain with exponential failure and repair times *(Ross 12e, Ch. 6.3, 6.5)*.
>
> **Step 1. Single-pump steady-state availability.**
> $$A_{\infty} = \frac{\mu}{\lambda + \mu} = \frac{0.04\ \text{h}^{-1}}{0.002\ \text{h}^{-1} + 0.04\ \text{h}^{-1}} = \frac{0.04}{0.042} = 0.95238 \text{ (or } 95.24\%)$$
> $$U_{\infty} = 1 - A_{\infty} = 0.04762 \text{ (or } 4.76\%)$$
>
> **Step 2. Transient availability at $t = 24\ \text{h}$ given $A(0) = 1$.**
> $$(\lambda + \mu)t = (0.042\ \text{h}^{-1})(24\ \text{h}) = 1.008$$
> $$A(24) = 0.95238 + (0.04762) e^{-1.008} = 0.95238 + (0.04762)(0.36495) = 0.96976 \text{ (or } 96.98\%)$$
>
> **Step 3. Two active parallel pumps with two independent repair crews.**
> Both pumps fail and repair independently, so system failure occurs only when both are Down simultaneously:
> $$A_{\text{sys, 2 crews}} = 1 - U_{\infty}^2 = 1 - (0.04762)^2 = 1 - 0.002268 = 0.99773 \text{ (or } 99.77\%)$$
>
> **Step 4. Two active parallel pumps with one shared repair crew (birth-death chain).**
> Let state $n \in \{0, 1, 2\}$ be the number of failed pumps. Failure rates are $\lambda_0 = 2\lambda$ (two pumps running) and $\lambda_1 = \lambda$ (one pump running). With one crew, repair rates are $\mu_1 = \mu$ and $\mu_2 = \mu$. Let $\rho = \lambda/\mu = 0.002/0.04 = 0.05$.
> $$\pi_1 = \frac{2\lambda}{\mu}\pi_0 = 2\rho\pi_0 = 0.10\,\pi_0, \qquad \pi_2 = \frac{\lambda}{\mu}\pi_1 = 2\rho^2\pi_0 = 0.005\,\pi_0$$
> $$\pi_0 = \frac{1}{1 + 0.10 + 0.005} = \frac{1}{1.105} = 0.90498$$
> $$\pi_2 = 0.005(0.90498) = 0.004525 \implies A_{\text{sys, 1 crew}} = 1 - \pi_2 = 0.99548 \text{ (or } 99.55\%)$$
>
> > [!success] Answer
> > (a) $A_{\infty} = 95.24\%$; (b) $A(24\ \text{h}) = 96.98\%$; (c) two active parallel pumps achieve $99.77\%$ availability with two crews and $99.55\%$ with one shared crew (a shared crew nearly doubles system unavailability from $0.23\%$ to $0.45\%$).

---

## 4. Monte Carlo simulation and random variate generation

Closed-form formulas for linear combinations of Normal variables (such as linear tolerance stack-up in [[Random Variables and Discrete-Continuous Probability Distributions]]) break down as soon as an engineering limit-state function becomes nonlinear, combines non-Normal inputs (Weibull, Lognormal, Uniform), or involves dozens of correlated tolerances. **Monte Carlo simulation** bypasses analytical integration by drawing $N$ independent random input vectors from their probability distributions, evaluating the deterministic engineering equation on each draw, and averaging the outcomes.

### 4.1 Law of Large Numbers, Monte Carlo integration and $O(1/\sqrt{N})$ error

Suppose we want to compute an expectation or integral $I = E[h(\mathbf{X})] = \int h(\mathbf{x}) f(\mathbf{x})\, d\mathbf{x}$, where $\mathbf{X}$ has joint density $f(\mathbf{x})$. Drawing $N$ independent identically distributed (i.i.d.) samples $\mathbf{X}_1, \dots, \mathbf{X}_N \sim f$ produces the **crude Monte Carlo estimator**:

$$\hat{I}_N = \frac{1}{N} \sum_{i=1}^{N} h(\mathbf{X}_i)$$

By the Strong Law of Large Numbers, $\hat{I}_N \to I$ with probability 1 as $N \to \infty$. By the Central Limit Theorem (from [[Statistical inference, regression & DOE]]), for large $N$ the estimation error is approximately Normal with standard error:

$$\text{SE}(\hat{I}_N) = \frac{\sigma_h}{\sqrt{N}} \approx \frac{s_h}{\sqrt{N}}$$

where $s_h$ is the sample standard deviation of the $N$ evaluations $h(\mathbf{X}_i)$. For a failure probability $p_f = P(M < 0)$ estimated with an indicator function $h(\mathbf{X}) = \mathbb{I}(M(\mathbf{X}) < 0)$, the estimator is $\hat{p}_f = k_{\text{fail}}/N$ and its standard error is:

$$\text{SE}(\hat{p}_f) = \sqrt{\frac{\hat{p}_f (1 - \hat{p}_f)}{N}}$$

*(Ross 12e, Ch. 11.1; Rubinstein & Kroese 3e, Ch. 1.1, 4.1)*

> [!tip] Quick fact
> **The $O(1/\sqrt{N})$ rule and dimension independence:** Cutting Monte Carlo standard error in half requires **$4\times$ as many samples** ($2^2$), and cutting it by $10\times$ requires **$100\times$ as many samples**. Unlike grid-based numerical quadrature (whose cost explodes exponentially with dimension $d$), Monte Carlo's $O(1/\sqrt{N})$ convergence rate is independent of the number of input variables $d$. *(Rubinstein & Kroese 3e, Ch. 1.1; Gelman BDA3, Ch. 10.1)*

### 4.2 Inverse transform sampling and Box-Muller normal generation

Every Monte Carlo engine starts from a pseudorandom number generator (such as the Mersenne Twister) that outputs i.i.d. standard uniform variates $U \sim U(0, 1)$. To turn $U$ into any target continuous random variable $X$ with strictly increasing CDF $F_X(x)$, apply the **inverse transform theorem**:

> [!info] Inverse transform method
> If $U \sim U(0, 1)$ and $F_X(x)$ is a continuous CDF with inverse $F_X^{-1}$, then $X = F_X^{-1}(U)$ has CDF $F_X$. Proof: $P(F_X^{-1}(U) \le x) = P(U \le F_X(x)) = F_X(x)$.
>
> *(Ross 12e, Ch. 11.2; Rubinstein & Kroese 3e, Ch. 2.2)*

Three workhorse engineering generators follow directly:
1. **Exponential($\lambda$):** Set $u = 1 - e^{-\lambda x}$ and solve for $x$:
   $$X = -\frac{1}{\lambda}\ln(1 - U)$$
   (Because $1 - U$ is also $U(0, 1)$, software often writes $X = -\frac{1}{\lambda}\ln U$.)
2. **Weibull($\eta, \beta$):** Set $u = 1 - \exp[-(t/\eta)^\beta]$ and solve for $t$:
   $$T = \eta \left[-\ln(1 - U)\right]^{1/\beta}$$
3. **Standard Normal $Z \sim N(0, 1)$ (Box-Muller transform):** The Normal CDF $\Phi(z)$ has no elementary closed-form inverse. Given two independent uniforms $U_1, U_2 \sim U(0, 1)$, the **Box-Muller transform** converts polar coordinates (Exponential radius squared and Uniform angle) into two independent standard Normal variates:
   $$Z_1 = \sqrt{-2\ln U_1}\,\cos(2\pi U_2), \qquad Z_2 = \sqrt{-2\ln U_1}\,\sin(2\pi U_2)$$
   Then scale to any $N(\mu, \sigma^2)$ via $X = \mu + \sigma Z$ *(Ross 12e, Ch. 11.2; Rubinstein & Kroese 3e, Ch. 2.3)*.

![[eda-bmc-04-inverse-transform-weibull.webp|480]]
*Inverse transform mapping of uniform draws $u_1 = 0.25$ and $u_2 = 0.6321$ through the Weibull CDF $F(t) = 1 - \exp[-(t/5000)^2]$ to generate synthetic bearing lifetimes (Worked Example 6, Part A).*

### 4.3 Engineering uncertainty propagation: nonlinear tolerance stack-up and stress-strength interference

In mechanical design, a component survives when its material strength $S$ exceeds the applied stress $L$. The difference $M = S - L$ is the **safety margin**. Failure occurs whenever $M < 0$, so the probability of failure is $p_f = P(S - L < 0)$. When $S$ and $L$ are independent Normal variables, $M \sim N(\mu_S - \mu_L, \sigma_S^2 + \sigma_L^2)$ has an exact analytical solution. When $S$ is Lognormal or Weibull, or when $\sigma_{\text{eq}} = \sqrt{\sigma_x^2 + 3\tau_{xy}^2}$ is a nonlinear von Mises stress function of random torque, bending moment, and shaft diameter, Monte Carlo evaluates $M_i = S_i - L_i$ across $N$ simulated parts directly.

![[eda-bmc-05-mc-stress-strength.webp|480]]
*Left: Monte Carlo histogram of safety margin $M = S_y - \sigma_{\text{eq}}$ ($N = 100{,}000$) highlighting the failure tail $M < 0$. Right: running failure-probability estimate $\hat{p}_f(N)$ narrowing inside the $\pm 1.96\,\text{SE} \propto N^{-1/2}$ envelope (Worked Example 6, Part B).*

> [!example] Worked Example 6. Weibull inverse transform and Monte Carlo stress-strength failure probability
> **Problem.** (a) A rolling-element bearing follows a Weibull life distribution with characteristic life $\eta = 5{,}000\ \text{h}$ and wear-out shape $\beta = 2.0$. Generate two simulated bearing lifetimes from uniform draws $u_1 = 0.25$ and $u_2 = 0.6321$. (b) A steel bracket has yield strength $S_y \sim N(350\ \text{MPa}, 25^2\ \text{MPa}^2)$ and experiences independent applied equivalent stress $\sigma_{\text{eq}} \sim N(270\ \text{MPa}, 20^2\ \text{MPa}^2)$. Verify the exact failure probability $p_f = P(S_y - \sigma_{\text{eq}} < 0)$, evaluate a $N = 100{,}000$-trial Monte Carlo run that records $k = 618$ failures (with its standard error), and determine the minimum sample size $N$ required to estimate $p_f$ within $\pm 10\%$ relative error at $95\%$ confidence.
>
> **Basis.** Inverse transform theorem for Weibull; Normal stress-strength benchmark and crude Monte Carlo error scaling *(Ross 12e, Ch. 11.1 to 11.2; Rubinstein & Kroese 3e, Ch. 2.2, 4.1)*.
>
> **Step 1. Apply the Weibull inverse transform $T = \eta[-\ln(1 - u)]^{1/\beta}$.**
> For $u_1 = 0.25$:
> $$t_1 = (5{,}000\ \text{h})\,[-\ln(1 - 0.25)]^{1/2} = (5{,}000\ \text{h})\,(0.28768)^{0.5} = 2{,}681.8\ \text{h}$$
> For $u_2 = 0.6321$:
> $$t_2 = (5{,}000\ \text{h})\,[-\ln(1 - 0.6321)]^{1/2} = (5{,}000\ \text{h})\,(0.99994)^{0.5} = 4{,}999.9\ \text{h} \approx 5{,}000\ \text{h}$$
> (Sanity check: $1 - e^{-1} = 0.63212$, so $u = 0.6321$ must map right onto the characteristic life $\eta = 5{,}000\ \text{h}$.)
>
> **Step 2. Compute the exact stress-strength benchmark $p_f$.**
> $$\mu_M = \mu_{S_y} - \mu_{\sigma} = 350\ \text{MPa} - 270\ \text{MPa} = 80\ \text{MPa}$$
> $$\sigma_M = \sqrt{\sigma_{S_y}^2 + \sigma_{\sigma}^2} = \sqrt{(25\ \text{MPa})^2 + (20\ \text{MPa})^2} = \sqrt{1{,}025}\ \text{MPa} = 32.016\ \text{MPa}$$
> $$z = \frac{0 - \mu_M}{\sigma_M} = \frac{-80\ \text{MPa}}{32.016\ \text{MPa}} = -2.4988 \implies p_f = \Phi(-2.4988) = 0.006231 \text{ (or } 0.623\%)$$
>
> **Step 3. Compute the Monte Carlo estimate and standard error for $N = 100{,}000, k = 618$.**
> $$\hat{p}_f = \frac{618}{100{,}000} = 0.006180 \text{ (or } 0.618\%)$$
> $$\text{SE}(\hat{p}_f) = \sqrt{\frac{\hat{p}_f(1 - \hat{p}_f)}{N}} = \sqrt{\frac{(0.006180)(0.993820)}{100{,}000}} = 0.000248 \text{ (or } 0.025\%)$$
>
> **Step 4. Size $N$ for $10\%$ relative error ($E_{\text{rel}} = 0.10$) at $95\%$ confidence ($z_{0.025} = 1.96$).**
> Require $1.96\,\text{SE}(\hat{p}_f) \le 0.10\,p_f$:
> $$1.96\sqrt{\frac{p_f(1 - p_f)}{N}} \le 0.10\,p_f \implies N \ge \left(\frac{1.96}{0.10}\right)^2 \frac{1 - p_f}{p_f}$$
> $$N \ge (19.6)^2 \left(\frac{1 - 0.006231}{0.006231}\right) = (384.16)(159.488) = 61{,}269\ \text{trials}$$
>
> > [!success] Answer
> > (a) $t_1 = 2{,}682\ \text{h}$ and $t_2 = 5{,}000\ \text{h}$; (b) exact $p_f = 0.623\%$, Monte Carlo $\hat{p}_f = 0.618\% \pm 0.025\%$ ($1\,\text{SE}$), and $N \ge 61{,}269$ trials are needed for $\pm 10\%$ relative precision at $95\%$ confidence.

---

## 5. Variance reduction and Markov Chain Monte Carlo (MCMC)

Worked Example 6 exposed two practical limits of crude Monte Carlo and conjugate Bayesian updating:
1. **Rare-event cost:** Estimating a structural failure probability of $p_f = 10^{-5}$ to $10\%$ relative precision by crude Monte Carlo requires nearly $3.8 \times 10^7$ finite-element runs.
2. **Non-conjugate posteriors:** Outside the clean conjugate pairs in Section 1.2, a realistic Bayesian posterior $p(\theta \mid y) = g(\theta) / Z$ has an intractable normalizing integral $Z = \int g(\theta)\, d\theta$, so you cannot even evaluate its CDF $F(\theta)$ for inverse transform sampling.

Variance reduction solves the first problem, and **Markov Chain Monte Carlo (MCMC)** solves the second.

### 5.1 Variance reduction: antithetic variates, control variates and importance sampling

Because $\text{SE} = \sigma_h / \sqrt{N}$, you can shrink simulation error either by increasing $N$ (expensive) or by shrinking the numerator $\sigma_h$ (variance reduction):

- **Antithetic variates:** Pair each uniform draw $U_i$ with its mirror image $1 - U_i$ and average $Y_i = \frac{1}{2}[h(U_i) + h(1 - U_i)]$. Whenever $h(u)$ is monotonic, $h(U_i)$ and $h(1 - U_i)$ are negatively correlated, so $\text{Var}(Y_i) = \frac{1}{4}[\text{Var}(h(U)) + \text{Var}(h(1-U)) + 2\text{Cov}(h(U), h(1-U))] < \frac{1}{2}\text{Var}(h(U))$, strictly beating two independent draws *(Ross 12e, Ch. 11.6.1)*.
- **Control variates:** Pair $h(X)$ with a correlated variable $C(X)$ whose exact mean $\mu_C = E[C(X)]$ is known analytically, forming $\hat{I}_{\text{CV}} = \bar{h} - c^*(\bar{C} - \mu_C)$ with optimal slope $c^* = \text{Cov}(h, C)/\text{Var}(C)$. Variance drops by a factor of $(1 - r_{h,C}^2)$ *(Ross 12e, Ch. 11.6.2)*.
- **Importance sampling:** For rare events ($p_f \ll 1$), draw samples from a shifted proposal density $q(x)$ centered near the failure boundary instead of the nominal density $f(x)$, then reweight every draw by the likelihood ratio $w(x) = f(x)/q(x)$ so the expectation stays unbiased:
  $$E_f[h(X)] = \int h(x)\frac{f(x)}{q(x)} q(x)\, dx = E_q\!\left[h(X)\,w(X)\right]$$
  *(Ross 12e, Ch. 11.6.4; Rubinstein & Kroese 3e, Ch. 5.7)*

> [!tip] Quick fact
> **Importance sampling rule:** The proposal density $q(x)$ must have strictly positive density everywhere $h(x)f(x) \neq 0$, and its tails should be at least as heavy as $f(x)$ so importance weights $w(x) = f(x)/q(x)$ do not blow up and inflate variance. *(Gelman BDA3, Ch. 10.4)*

### 5.2 Connecting Markov chains to Bayesian inference: the Metropolis-Hastings algorithm

In Section 2, you started with a transition matrix $\mathbf{P}$ and solved for its unique steady-state distribution $\boldsymbol{\pi}$. **Markov Chain Monte Carlo (MCMC)** runs that logic in reverse: you know the target distribution (an unnormalized Bayesian posterior $g(\theta) = p(y \mid \theta) p(\theta) \propto p(\theta \mid y)$) and design a Markov chain whose stationary distribution equals $p(\theta \mid y)$.

> [!info] Metropolis-Hastings algorithm
> To sample from a target density $p(\theta \mid y) = g(\theta)/Z$ without knowing the normalizing constant $Z$:
> 1. Initialize at any valid state $\theta^{(0)}$ with $g(\theta^{(0)}) > 0$.
> 2. At iteration $t$, draw a candidate $\theta^*$ from a proposal distribution $q(\theta^* \mid \theta^{(t)})$.
> 3. Compute the **acceptance probability**:
>    $$\alpha(\theta^{(t)}, \theta^*) = \min\!\left(1,\; \frac{g(\theta^*)\, q(\theta^{(t)} \mid \theta^*)}{g(\theta^{(t)})\, q(\theta^* \mid \theta^{(t)})}\right)$$
> 4. Draw $U \sim U(0, 1)$. If $U \le \alpha$, accept and set $\theta^{(t+1)} = \theta^*$; otherwise reject and stay at $\theta^{(t+1)} = \theta^{(t)}$.
>
> *(Gelman BDA3, Ch. 11.2; Ross 12e, Ch. 4.9, Ch. 11.5)*

Notice why $Z$ disappears: in the ratio $p(\theta^* \mid y) / p(\theta^{(t)} \mid y) = [g(\theta^*)/Z] / [g(\theta^{(t)})/Z]$, the unknown normalizing constant $Z$ cancels identically. When the proposal is **symmetric** ($q(\theta^* \mid \theta^{(t)}) = q(\theta^{(t)} \mid \theta^*)$, such as a Gaussian random walk $\theta^* \sim N(\theta^{(t)}, \sigma_{\text{prop}}^2)$), the proposal ratio also cancels, leaving the original **Metropolis rule**:

$$\alpha(\theta^{(t)}, \theta^*) = \min\!\left(1,\; \frac{g(\theta^*)}{g(\theta^{(t)})}\right)$$

By construction, this rule satisfies **detailed balance** $p(\theta \mid y) T(\theta \to \theta^*) = p(\theta^* \mid y) T(\theta^* \to \theta)$, which guarantees that $p(\theta \mid y)$ is the stationary distribution of the chain.

> [!tip] Quick fact
> **Special case (Gibbs sampling):** For multiparameter models $\boldsymbol{\theta} = (\theta_1, \dots, \theta_d)$, Gibbs sampling updates one parameter at a time from its full conditional posterior $p(\theta_j \mid \boldsymbol{\theta}_{-j}, y)$. It is a special case of Metropolis-Hastings with acceptance probability always equal to 1. *(Gelman BDA3, Ch. 11.1 to 11.2)*

### 5.3 MCMC diagnostics: burn-in, autocorrelation, effective sample size (ESS) and $\hat{R}$

Because MCMC draws are dependent and start from an arbitrary guess $\theta^{(0)}$, three checks are mandatory before computing posterior summaries:
1. **Burn-in (warm-up):** Discard the initial transient iterations while the chain moves from $\theta^{(0)}$ into the high-probability region of the posterior.
2. **Effective Sample Size (ESS):** Consecutive MCMC draws are positively autocorrelated, so $N$ correlated draws carry less information than $N$ i.i.d. draws. With lag-$k$ autocorrelation $\rho_k$:
   $$\text{ESS} = \frac{N}{1 + 2\sum_{k=1}^{\infty} \rho_k}$$
   The Monte Carlo standard error of the posterior mean scales with $1/\sqrt{\text{ESS}}$, not $1/\sqrt{N}$ *(Gelman BDA3, Ch. 11.5)*.
3. **Gelman-Rubin $\hat{R}$ (potential scale reduction factor):** Run multiple chains (typically 4) from widely dispersed starting points and compare between-chain variance to within-chain variance. At convergence, all chains sample the same distribution and $\hat{R} \approx 1.00$ (standard practice requires $\hat{R} < 1.05$, or $< 1.01$ in modern workflows) *(Gelman BDA3, Ch. 11.4)*.

![[eda-bmc-06-mcmc-trace-posterior.webp|480]]
*Left: Metropolis-Hastings trace plot started far from the mode ($\theta^{(0)} = 0.85$) showing the discarded 500-iteration burn-in window. Right: post-burn-in MCMC histogram matching the exact normalized posterior density (Worked Example 7).*

> [!example] Worked Example 7. Metropolis-Hastings acceptance step and antithetic variance reduction
> **Problem.** (a) A reliability model produces a non-conjugate unnormalized posterior $g(\theta) = \theta^2 (1 - \theta)^5 e^{-2\theta}$ on $(0, 1)$. A symmetric Gaussian random-walk Metropolis sampler is at current state $\theta^{(t)} = 0.30$ and proposes $\theta^* = 0.25$. Compute the acceptance probability $\alpha$ and state the decision if $u = 0.42$. (b) In a Monte Carlo benchmark estimating $I = E[e^U] = e - 1 = 1.7183$ for $U \sim U(0, 1)$, $5{,}000$ crude single draws have sample variance $s_{\text{crude}}^2 = 0.2480$, whereas $5{,}000$ antithetic pairs $Y_i = \frac{1}{2}(e^{U_i} + e^{1 - U_i})$ have sample variance $s_{\text{anti}}^2 = 0.00396$. Compute the variance reduction factor at equal function-evaluation cost ($10{,}000$ evaluations).
>
> **Basis.** Symmetric Metropolis acceptance rule; antithetic variates comparison at equal total evaluations *(Gelman BDA3, Ch. 11.2; Ross 12e, Ch. 11.6.1)*.
>
> **Step 1. Evaluate $g(\theta^{(t)})$ and $g(\theta^*)$.**
> $$g(0.30) = (0.30)^2 (0.70)^5 e^{-0.60} = (0.09)(0.16807)(0.54881) = 0.008301$$
> $$g(0.25) = (0.25)^2 (0.75)^5 e^{-0.50} = (0.0625)(0.23730)(0.60653) = 0.008996$$
>
> **Step 2. Compute the symmetric Metropolis acceptance probability.**
> $$r = \frac{g(0.25)}{g(0.30)} = \frac{0.008996}{0.008301} = 1.0836$$
> $$\alpha(0.30, 0.25) = \min(1,\; 1.0836) = 1.000$$
> Because $\alpha = 1.000 \ge u = 0.42$, the move is accepted unconditionally: $\theta^{(t+1)} = 0.25$. (Had the move been reversed from $0.25 \to 0.30$, $\alpha = 1/1.0836 = 0.9228$, which would still be accepted for $u = 0.42$.)
>
> **Step 3. Compare variances at equal evaluation count ($2M = 10{,}000$ evaluations).**
> Variance of the mean of $2M$ crude i.i.d. draws is $s_{\text{crude}}^2 / (2M)$, while variance of the mean of $M$ antithetic pairs (which also uses $2M$ function calls) is $s_{\text{anti}}^2 / M$. Their ratio is:
> $$\text{VRF} = \frac{s_{\text{crude}}^2 / (2M)}{s_{\text{anti}}^2 / M} = \frac{s_{\text{crude}}^2}{2\, s_{\text{anti}}^2} = \frac{0.2480}{2(0.00396)} = 31.3$$
>
> > [!success] Answer
> > (a) $\alpha = 1.000$, so $\theta^{(t+1)} = 0.25$ is accepted; (b) antithetic pairing cuts estimator variance by a factor of $31.3\times$ at the exact same computational cost.

---

## 6. Self-checks

> [!question]- 1. A pump failure rate $\lambda$ (failures/month) has conjugate prior $\text{Gamma}(\alpha_0 = 3, \beta_0 = 1)$ using the shape-rate convention. Over the next $T = 4$ months, maintenance logs record $k = 12$ failures. What are the posterior distribution, posterior mean, and posterior standard deviation?
> > [!success]- Answer
> > By Gamma-Poisson conjugacy, $\alpha_1 = 3 + 12 = 15$ and $\beta_1 = 1 + 4 = 5$, so $\lambda \mid k \sim \text{Gamma}(15, 5)$. Posterior mean $= 15/5 = 3.00\ \text{failures/month}$; posterior variance $= 15/5^2 = 0.60$, and the posterior $\text{SD}$ is $\sqrt{0.60} = 0.775\ \text{failures/month}$.

> [!question]- 2. A two-state compressor switches between On (State 0) and Off (State 1) with transition matrix $\mathbf{P} = \begin{bmatrix} 0.90 & 0.10 \\ 0.40 & 0.60 \end{bmatrix}$. What is the steady-state fraction of time the compressor is On?
> > [!success]- Answer
> > Using the 2-state balance formula with $\alpha = P_{01} = 0.10$ and $\beta = P_{10} = 0.40$: $\pi_0 = \frac{0.40}{0.10 + 0.40} = 0.80$ ($80\%$) and $\pi_1 = 0.20$ ($20\%$).

> [!question]- 3. In an absorbing Markov chain, a single transient state has self-transition probability $P_{00} = 0.80$ and transitions to the absorbing state with probability $0.20$. What is the expected number of steps before absorption?
> > [!success]- Answer
> > $\mathbf{Q} = [0.80]$, so $\mathbf{N} = (1 - 0.80)^{-1} = 5.0\ \text{steps}$. Physically, this is the mean $1/p = 1/0.20 = 5$ of a Geometric waiting time.

> [!question]- 4. A repairable chiller has $\text{MTBF} = 200\ \text{h}$ and $\text{MTTR} = 10\ \text{h}$ under constant failure and repair rates. What is its steady-state availability $A_{\infty}$?
> > [!success]- Answer
> > $A_{\infty} = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} = \frac{200}{200 + 10} = 0.9524$ ($95.24\%$).

> [!question]- 5. A Monte Carlo simulation with $N = 10{,}000$ runs gives a standard error of $0.50\ \text{MPa}$. How many total runs are needed to cut the standard error to $0.10\ \text{MPa}$?
> > [!success]- Answer
> > Cutting $\text{SE}$ by a factor of $5$ requires $5^2 = 25\times$ as many samples: $N_{\text{new}} = 25 \times 10{,}000 = 250{,}000\ \text{runs}$.

> [!question]- 6. Use inverse transform sampling to convert a uniform draw $u = 0.50$ into an exponential waiting time with failure rate $\lambda = 0.01\ \text{h}^{-1}$.
> > [!success]- Answer
> > $t = -\frac{1}{\lambda}\ln(1 - u) = -\frac{1}{0.01\ \text{h}^{-1}}\ln(0.50) = 69.31\ \text{h}$ (the median of $\text{Exp}(0.01)$).

> [!question]- 7. Why does a Metropolis-Hastings sampler remain valid even when a proposed move lowers the target density ($g(\theta^*) < g(\theta^{(t)})$) and gets accepted?
> > [!success]- Answer
> > Accepting downhill moves with probability $g(\theta^*)/g(\theta^{(t)})$ lets the chain explore the entire support of the posterior in proportion to its density rather than getting trapped at the MAP peak. Detailed balance requires both uphill and occasional downhill moves so the stationary distribution matches $p(\theta \mid y)$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

*(Note: This topic is optional enrichment beyond the core PRC ME board syllabus, but its core calculation patterns appear in graduate exams, reliability audits, and advanced engineering data problems.)*

### Pattern 1: Conjugate Bayesian Updating (Beta-Binomial, Gamma-Poisson, Normal-Normal)
- **Spot it:** Prior distribution given alongside a new sample count ($k$ defects in $n$ trials, $k$ failures in time $T$, or sample mean $\bar{x}$ with known $\sigma$).
- **3-Minute Steps:**
  1. Match the likelihood to its conjugate pair (Binomial $\to$ Beta, Poisson $\to$ Gamma, Normal $\to$ Normal).
  2. Update parameters by direct addition: $(\alpha_0 + k, \beta_0 + n - k)$ for Beta, $(\alpha_0 + k, \beta_0 + T)$ for Gamma (rate), or precisions $\kappa_1 = 1/\tau_0^2 + n/\sigma^2$ for Normal.
  3. Compute the requested summary: posterior mean, MAP mode, or interval.
- **Traps & conventions:** Do not confuse Gamma rate $\beta$ with Gamma scale $\theta = 1/\beta$; adding exposure time $T$ only applies to the **rate** parameter.
- **Sanity check:** Posterior mean must lie strictly between the prior mean and the sample MLE, and posterior SD must be smaller than the prior SD.

### Pattern 2: Discrete-Time Markov Chain Forecasting and Steady State
- **Spot it:** Transition matrix $\mathbf{P}$ (rows sum to 1) asking for $n$-step state probability or long-run state fractions $\boldsymbol{\pi}$.
- **3-Minute Steps:**
  1. Verify every row of $\mathbf{P}$ sums to 1.
  2. For 2-step probability $P_{ij}^{(2)}$, dot row $i$ of $\mathbf{P}$ with column $j$ of $\mathbf{P}$ (no need to compute the entire $\mathbf{P}^2$ matrix).
  3. For steady state, write $\boldsymbol{\pi}\mathbf{P} = \boldsymbol{\pi}$, drop one column equation, replace it with $\sum \pi_j = 1$, and solve.
- **Traps & conventions:** Multiplying $\mathbf{P}\boldsymbol{\pi}$ instead of $\boldsymbol{\pi}\mathbf{P}$ (row vector on the left) transposes the problem and gives wrong fractions.
- **Sanity check:** Every $\pi_j \in [0, 1]$, $\sum \pi_j = 1$, and plugging $\boldsymbol{\pi}$ back into the dropped column equation must balance to 0.

### Pattern 3: Absorbing Chain MTTF and CTMC Availability
- **Spot it:** Either a discrete wear-stage matrix with an absorbing failure state ($P_{ii} = 1$), or continuous failure rate $\lambda$ ($\text{MTBF} = 1/\lambda$) and repair rate $\mu$ ($\text{MTTR} = 1/\mu$).
- **3-Minute Steps:**
  1. For discrete absorbing chains, isolate transient block $\mathbf{Q}$, compute $\mathbf{N} = (\mathbf{I} - \mathbf{Q})^{-1}$, and sum row $i$ for expected steps to absorption.
  2. For a single CTMC repairable unit, compute $A_{\infty} = \mu / (\lambda + \mu) = \text{MTBF} / (\text{MTBF} + \text{MTTR})$.
  3. For $k$ parallel units with shared repair crew, use birth-death detailed balance $\pi_{n+1} = (\lambda_n / \mu_{n+1})\pi_n$.
- **Traps & conventions:** Check time units on $\lambda$ and $\mu$ (both must be $\text{h}^{-1}$ or both $\text{day}^{-1}$); for two active parallel pumps, failure rate from state 0 is $2\lambda$, not $\lambda$.
- **Sanity check:** $A_{\infty}$ must sit between $0$ and $1$, and parallel redundancy must strictly exceed single-unit availability.

### Pattern 4: Inverse Transform Sampling and Monte Carlo Error Sizing
- **Spot it:** Uniform draw $u \in (0, 1)$ mapped to Exponential/Weibull, or required trial count $N$ for a target Monte Carlo margin of error.
- **3-Minute Steps:**
  1. Set $F(x) = u$ and isolate $x$ algebraically ($-\frac{1}{\lambda}\ln(1-u)$ for Exponential; $\eta[-\ln(1-u)]^{1/\beta}$ for Weibull).
  2. For sample sizing, solve $z_{\alpha/2}\sqrt{p(1-p)/N} \le E$ (absolute error $E$ or relative error $E = r p$).
  3. Round $N$ **up** to the next integer.
- **Traps & conventions:** Using $\log_{10}$ instead of natural log $\ln$; forgetting that $u = 0.6321$ maps to characteristic life $\eta$ for any Weibull shape $\beta$.
- **Sanity check:** Larger $u$ must produce a larger sampled value $x$ because $F(x)$ is non-decreasing.

---

## Appendix A. Formula sheet

### Bayesian updating and conjugate distributions

| Formula | Meaning and conditions |
|---|---|
| $p(\theta \mid y) = \dfrac{p(y \mid \theta)\, p(\theta)}{\int p(y \mid \theta)\, p(\theta)\, d\theta} \propto p(y \mid \theta)\, p(\theta)$ | Bayes' theorem for continuous parameter $\theta$ |
| $\text{Beta}(\alpha_0, \beta_0) + \text{Bin}(n, k) \to \text{Beta}(\alpha_0 + k, \beta_0 + n - k)$ | Beta-Binomial conjugate update |
| $E[\theta] = \dfrac{\alpha}{\alpha+\beta}, \quad \text{Mode} = \dfrac{\alpha-1}{\alpha+\beta-2}, \quad \text{Var}(\theta) = \dfrac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ | Beta distribution mean, MAP mode ($\alpha,\beta > 1$), variance |
| $\text{Gamma}(\alpha_0, \beta_0) + \text{Pois}(k \text{ in } T) \to \text{Gamma}(\alpha_0 + k, \beta_0 + T)$ | Gamma-Poisson conjugate update ($\beta$ = rate parameter) |
| $\kappa_1 = \dfrac{1}{\tau_1^2} = \dfrac{1}{\tau_0^2} + \dfrac{n}{\sigma^2}, \qquad \mu_1 = \dfrac{\mu_0/\tau_0^2 + n\bar{x}/\sigma^2}{1/\tau_0^2 + n/\sigma^2}$ | Normal-Normal conjugate update (known $\sigma$) |

### Discrete-time and continuous-time Markov chains

| Formula | Meaning and conditions |
|---|---|
| $\sum_{j} P_{ij} = 1, \qquad \mathbf{P}^{(n)} = \mathbf{P}^n, \qquad \mathbf{p}^{(n)} = \mathbf{p}^{(0)}\mathbf{P}^n$ | DTMC row-stochastic rule and $n$-step forecast |
| $\boldsymbol{\pi}\mathbf{P} = \boldsymbol{\pi}, \qquad \sum_j \pi_j = 1$ | Ergodic DTMC steady-state balance |
| $\mathbf{N} = (\mathbf{I} - \mathbf{Q})^{-1}, \qquad \mathbf{t} = \mathbf{N}\mathbf{1}, \qquad \mathbf{B} = \mathbf{N}\mathbf{R}$ | Absorbing DTMC fundamental matrix, MTTF, absorption probs |
| $q_{ii} = -\sum_{j \neq i} q_{ij}, \qquad \dfrac{d\mathbf{p}}{dt} = \mathbf{p}(t)\mathbf{Q}, \qquad \boldsymbol{\pi}\mathbf{Q} = \mathbf{0}$ | CTMC generator matrix and Kolmogorov forward balance |
| $A(t) = \dfrac{\mu}{\lambda+\mu} + \dfrac{\lambda}{\lambda+\mu}e^{-(\lambda+\mu)t}, \qquad A_{\infty} = \dfrac{\mu}{\lambda+\mu} = \dfrac{\text{MTBF}}{\text{MTBF}+\text{MTTR}}$ | Two-state repairable unit availability (starts Up) |
| $\pi_n = \pi_0 \prod_{k=0}^{n-1} \dfrac{\lambda_k}{\mu_{k+1}}$ | Birth-death steady-state detailed balance |

### Monte Carlo simulation and MCMC

| Formula | Meaning and conditions |
|---|---|
| $\hat{I}_N = \dfrac{1}{N}\sum_{i=1}^N h(\mathbf{X}_i), \qquad \text{SE}(\hat{I}_N) = \dfrac{s_h}{\sqrt{N}}$ | Crude Monte Carlo estimator and standard error |
| $\text{SE}(\hat{p}_f) = \sqrt{\dfrac{\hat{p}_f(1-\hat{p}_f)}{N}}, \qquad N \ge \left(\dfrac{z_{\alpha/2}}{r}\right)^2 \dfrac{1-p_f}{p_f}$ | Failure probability SE and sample size for relative error $r$ |
| $X_{\text{Exp}} = -\dfrac{1}{\lambda}\ln(1-U), \qquad T_{\text{Weib}} = \eta[-\ln(1-U)]^{1/\beta}$ | Inverse transform generators for Exponential and Weibull |
| $Z_1 = \sqrt{-2\ln U_1}\cos(2\pi U_2), \quad Z_2 = \sqrt{-2\ln U_1}\sin(2\pi U_2)$ | Box-Muller independent standard Normal pair |
| $\alpha(\theta^{(t)}, \theta^*) = \min\!\left(1, \dfrac{g(\theta^*)q(\theta^{(t)}\mid \theta^*)}{g(\theta^{(t)})q(\theta^*\mid \theta^{(t)})}\right)$ | Metropolis-Hastings acceptance probability |
| $\text{ESS} = \dfrac{N}{1 + 2\sum_{k=1}^{\infty}\rho_k}$ | Effective sample size for autocorrelated MCMC draws |

---

## Appendix B. Board traps

1. **Gamma rate vs. scale confusion.** In Gamma-Poisson updating, adding exposure time $T$ to $\beta_0$ requires the **rate** parameterization ($E[\lambda] = \alpha/\beta$). Adding $T$ to a scale parameter gives the wrong posterior.
2. **Credible interval vs. confidence interval wording.** A Bayesian 95% credible interval states a direct 95% probability for $\theta$ given the data, whereas a frequentist 95% confidence interval states the long-run capture rate of the interval procedure across repeated samples.
3. **Treating the likelihood as a PDF over $\theta$.** $L(\theta \mid y)$ does not integrate to 1 over $\theta$; normalizing requires multiplying by $p(\theta)$ and dividing by $p(y)$.
4. **Column-sum vs. row-sum in Markov matrices.** Rows of a DTMC transition matrix $\mathbf{P}$ sum to 1, and rows of a CTMC generator $\mathbf{Q}$ sum to 0. Columns generally do not.
5. **Multiplying $\mathbf{P}\boldsymbol{\pi}$ instead of $\boldsymbol{\pi}\mathbf{P}$.** With row-stochastic matrices, state distributions are **row vectors** placed on the left of $\mathbf{P}$.
6. **Forgetting to drop one dependent equation in $\boldsymbol{\pi}\mathbf{P} = \boldsymbol{\pi}$.** The homogeneous system $\boldsymbol{\pi}(\mathbf{P} - \mathbf{I}) = \mathbf{0}$ is singular; always replace one balance equation with $\sum \pi_j = 1$.
7. **Assuming every Markov chain has a unique steady state.** Periodic chains (such as deterministic alternation) oscillate forever, and chains with multiple absorbing states depend on the starting state.
8. **Using $1 - U_{\infty}^2$ when two parallel machines share one repair crew.** Independent redundancy applies only when repair crews are independent; a single shared crew creates a queue and lowers system availability.
9. **Assuming doubling $N$ halves Monte Carlo error.** Error scales as $N^{-1/2}$, so halving error requires $4\times$ the trials.
10. **Using $\log_{10}$ instead of $\ln$ in inverse transform formulas.** Both $-\frac{1}{\lambda}\ln(1 - U)$ and Box-Muller $\sqrt{-2\ln U_1}$ strictly require natural logarithms.
11. **Forgetting burn-in or treating MCMC draws as i.i.d.** Early MCMC iterations carry bias from $\theta^{(0)}$, and autocorrelation reduces effective sample size below raw iteration count $N$.
12. **Narrow-tail proposal in importance sampling.** Choosing a proposal $q(x)$ with lighter tails than $f(x)$ causes unbounded weights $f(x)/q(x)$ and infinite estimator variance.

---

## Appendix C. Source index and figure specifications

### Source Index

| Source | Chapters / sections | Pack sections covered |
|---|---|---|
| Walpole, Myers, Myers & Ye, *Probability & Statistics for Engineers & Scientists*, 9th ed. | Ch. 18 (18.1 to 18.3) | Section 1 (Bayesian concepts, conjugate priors, Bayes estimators, Worked Examples 1 and 2) |
| Gelman, Carlin, Stern, Dunson, Vehtari & Rubin, *Bayesian Data Analysis*, 3rd ed. | Ch. 1, 2, 10, 11 | Sections 1 and 5 (Conjugate updating, credible intervals, importance sampling, Metropolis-Hastings, ESS, $\hat{R}$, Worked Example 7) |
| Sheldon M. Ross, *Introduction to Probability Models*, 12th ed. | Ch. 4, 6, 8, 11 | Sections 2, 3, 4, and 5 (DTMCs, Chapman-Kolmogorov, absorbing chains, CTMCs, birth-death availability, inverse transform, Box-Muller, variance reduction, Worked Examples 3 to 7) |
| Reuven Y. Rubinstein & Dirk P. Kroese, *Simulation and the Monte Carlo Method*, 3rd ed. | Ch. 1, 2, 4, 5 | Sections 4 and 5 (Monte Carlo integration, error scaling, random variate generation, importance sampling, Worked Example 6) |

### Figure Specifications (`Images/`)

| Figure filename | Section | Content and data basis |
|---|---|---|
| `eda-bmc-01-beta-binomial-updating.webp` | Section 1.3 | Prior $\text{Beta}(2, 38)$, scaled Binomial likelihood ($5/60$), and posterior $\text{Beta}(7, 93)$ with shaded 95% credible interval (Worked Example 1). |
| `eda-bmc-02-markov-pump-states.webp` | Section 2.3 | Left: 3-state pump transition graph. Right: convergence of $p_j^{(n)}$ to steady state $\boldsymbol{\pi} = [0.666, 0.252, 0.082]$ over 15 shifts (Worked Example 3). |
| `eda-bmc-03-ctmc-availability.webp` | Section 3.2 | Transient CTMC availability $A(t)$ for single repairable pump (starting Up vs. Down) and 2-unit active parallel redundancy (Worked Example 5). |
| `eda-bmc-04-inverse-transform-weibull.webp` | Section 4.2 | Weibull CDF $F(t) = 1 - \exp[-(t/5000)^2]$ mapping $u_1 = 0.25 \to 2682\ \text{h}$ and $u_2 = 0.6321 \to 5000\ \text{h}$ (Worked Example 6A). |
| `eda-bmc-05-mc-stress-strength.webp` | Section 4.3 | Left: Monte Carlo histogram of safety margin $M = S_y - \sigma_{\text{eq}}$ ($N = 100{,}000$) showing failure tail. Right: $O(1/\sqrt{N})$ convergence envelope (Worked Example 6B). |
| `eda-bmc-06-mcmc-trace-posterior.webp` | Section 5.3 | Left: Metropolis-Hastings trace plot started at $\theta^{(0)} = 0.85$ with 500-step burn-in shaded. Right: post-burn-in histogram overlaid with exact normalized posterior (Worked Example 7). |
