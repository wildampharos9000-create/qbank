---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Probability & statistics"
drill: eda-random-variables-and-discrete
board-subject: MESL
tags:
  - engineering-data-analysis
  - random-variables
  - probability-distributions
  - reliability
  - reviewer
---

# Random Variables and Discrete-Continuous Probability Distributions - Reviewer

> [!abstract] What this lesson asks for
> - Find normalization constant $k$, piecewise CDF $F(x)$, interval probabilities, and quantiles.
> - Compute mean $\mu$, variance $\sigma^2$, linear scaling $aX+b$, and Chebyshev bounds.
> - Pick and solve the right discrete model: Binomial, Multinomial, Hypergeometric, Geometric, Negative Binomial, or Poisson.
> - Solve inverse Normal design limits, $\pm 0.5$ continuity corrections, and Lognormal probabilities.
> - Compute Exponential, Erlang, and Weibull reliability $R(t)$, hazard regimes, and $B_{10}$ life.
> - Compute joint marginals, conditionals, independence checks, and linear-combination tolerance stack-ups.

Full treatment and derivations: [[Random Variables and Discrete-Continuous Probability Distributions]].

## 1. Terms

- **Random variable ($X$):** Assigns a unique real number to each sample-space outcome. Uppercase names the variable; lowercase names a value.
- **Discrete RV / PMF:** Countable support with $p(x)=P(X=x)\ge 0$ and $\sum p(x)=1$.
- **Continuous RV / PDF:** Interval support with density $f(x)$ in $(\text{units of }X)^{-1}$; exact point probability is $P(X=c)=0$.
- **CDF ($F(x)$):** $F(x)=P(X\le x)$, non-decreasing from $0$ to $1$. Step function for discrete; smooth with $f(x)=F'(x)$ for continuous.
- **Quantile ($x_p$) and median ($\tilde{x}$):** Satisfies $F(x_p)=p$; median uses $p=0.50$.
- **LOTUS and variance:** $E[g(X)]$ uses the PMF/PDF of $X$ directly; $\sigma^2=E[(X-\mu)^2]$ measures spread.
- **MGF ($M_X(t)$):** $E[e^{tX}]$; uniquely identifies a distribution and multiplies across independent sums.
- **Chebyshev's theorem:** Distribution-free lower bound on probability within $\mu\pm k\sigma$ for $k>1$.
- **Memoryless property:** Past survival does not alter future odds. Unique to Geometric (discrete) and Exponential (continuous).
- **Reliability ($R(t)$) and hazard rate ($h(t)$):** $R(t)=P(T>t)=1-F(t)$; $h(t)=f(t)/R(t)$ is instantaneous failure rate given survival to $t$.
- **Weibull shape ($\beta$):** $\beta<1$ infant mortality (decreasing $h$); $\beta=1$ random/Exponential (constant $h$); $\beta>1$ wear-out (increasing $h$).
- **Characteristic life ($\eta$):** Weibull scale where $R(\eta)=e^{-1}\approx 36.8\%$ for every $\beta$.
- **Joint, marginal, conditional PDFs:** $f(x,y)$ integrates over 2D regions; integrating out one variable gives its marginal; $f_{Y|X}(y|x)=f(x,y)/f_X(x)$.

![[rv-01-pmf-pdf-cdf-bridge.webp|420]]
*Discrete step CDF and continuous PDF/CDF area bridge. Walpole 9e, Ch. 3.2-3.3.*

## 2. Formulas

### Moments and bounds

- Normalization: $\sum p(x)=1$ or $\int_{-\infty}^{\infty}f(x),dx=1$.
- Interval: $P(a\le X\le b)=F(b)-F(a)$ (continuous) or $F(b)-F(a)+p(a)$ (discrete).
- Expectation (LOTUS): $E[g(X)]=\sum g(x)p(x)$ or $\int_{-\infty}^{\infty}g(x)f(x),dx$.
- Variance: $\sigma^2=E[X^2]-\mu^2$; $\sigma=\sqrt{\sigma^2}$.
- Linear scaling: $E[aX+b]=aE[X]+b$; $\text{Var}(aX+b)=a^2\text{Var}(X)$; $\text{SD}(aX+b)=|a|\sigma_X$.
- MGF: $M_X(t)=E[e^{tX}]$; $E[X^k]=M_X^{(k)}(0)$.
- Chebyshev ($k>1$): $$P(|X-\mu|<k\sigma)\ge 1-\frac{1}{k^2}$$

![[rv-02-moments-and-chebyshev.webp|420]]
*Mean fulcrum and Chebyshev bound vs. Normal curve. Walpole 9e, Ch. 4.1, 4.4.*

### Discrete distributions

- **Discrete Uniform ($1,\dots,k$):** $p(x)=1/k$, $\mu=(k+1)/2$, $\sigma^2=(k^2-1)/12$.
- **Bernoulli:** $\mu=p$, $\sigma^2=pq$ ($q=1-p$).
- **Binomial $\text{Bin}(n,p)$:** $P(X=x)=\binom{n}{x}p^xq^{n-x}$, $\mu=np$, $\sigma^2=npq$.
- **Multinomial:** $P(x_1,\dots,x_k)=\frac{n!}{x_1!\cdots x_k!}p_1^{x_1}\cdots p_k^{x_k}$, $\sum x_i=n$, $\sum p_i=1$.
- **Hypergeometric ($N,n,K$, no replacement):** $$h(x;N,n,K)=\frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}, \quad \mu=n\frac{K}{N}, \quad \sigma^2=n\frac{K}{N}\left(1-\frac{K}{N}\right)\frac{N-n}{N-1}$$
- **Geometric (1st success, $x\ge 1$):** $g(x;p)=q^{x-1}p$, $\mu=1/p$, $\sigma^2=q/p^2$, $P(X>k)=q^k$.
- **Negative Binomial ($r$-th success on trial $x\ge r$):** $$b^*(x;r,p)=\binom{x-1}{r-1}p^rq^{x-r}, \quad \mu=\frac{r}{p}, \quad \sigma^2=\frac{rq}{p^2}$$
- **Poisson $\text{Pois}(\lambda t)$:** $P(X=x)=\frac{(\lambda t)^xe^{-\lambda t}}{x!}$, $\mu=\sigma^2=\lambda t$. Approximations: Poisson replaces Binomial if $n\ge 20,p\le 0.05$ (or $n\ge 100,np\le 10$); Binomial replaces Hypergeometric if $n\le 0.05N$.

![[rv-03-discrete-families-comparison.webp|420]]
*Negative Binomial PMFs and Hypergeometric vs. Binomial spread. Walpole 9e, Ch. 5.3-5.4.*

### Continuous and reliability distributions

- **Uniform $U(a,b)$:** $f(x)=\frac{1}{b-a}$, $F(x)=\frac{x-a}{b-a}$, $\mu=\frac{a+b}{2}$, $\sigma^2=\frac{(b-a)^2}{12}$.
- **Normal $N(\mu,\sigma^2)$:** $Z=\frac{x-\mu}{\sigma}$; inverse $x=\mu+z\sigma$. Quantiles: $\Phi(1.28)=0.90$, $\Phi(1.645)=0.95$, $\Phi(1.96)=0.975$, $\Phi(2.33)=0.99$, $\Phi(2.576)=0.995$.
- **Continuity correction** ($np,nq\ge 5$ or $\lambda t\ge 15$): expand by $0.5$ to include $k$, shrink by $0.5$ to exclude ($P(X\le k)\to Y\le k+0.5$; $P(X\ge k)\to Y\ge k-0.5$; $P(X=k)\to[k-0.5,k+0.5]$).
- **Lognormal ($\ln X\sim N(\theta,\omega^2)$):** $P(X\le x)=\Phi!\left(\frac{\ln x-\theta}{\omega}\right)$, median $e^\theta$, $\mu=e^{\theta+\omega^2/2}$.
- **Exponential ($\lambda=1/\text{MTBF}$):** $f(t)=\lambda e^{-\lambda t}$, $R(t)=e^{-\lambda t}$, $h(t)=\lambda$, $\mu=1/\lambda$, $\sigma^2=1/\lambda^2$, median $(\ln 2)/\lambda$.
- **Gamma ($\alpha,\beta$ scale):** $\mu=\alpha\beta$, $\sigma^2=\alpha\beta^2$. Chi-square $\chi^2_\nu$ uses $\alpha=\nu/2,\beta=2$. Erlang-$r$ ($\alpha=r,\beta=1/\lambda$): $$P(T_r>t)=\sum_{k=0}^{r-1}\frac{(\lambda t)^ke^{-\lambda t}}{k!}$$
- **Weibull ($\beta$ shape, $\eta$ scale):** $$R(t)=\exp!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \quad h(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}, \quad t_p=\eta[-\ln(1-p)]^{1/\beta}$$

![[rv-04-normal-continuity-correction.webp|420]]
*Continuity boundary at $10.5$ and Lognormal skewness. Walpole 9e, Ch. 6.5, 6.9.*

![[rv-05-exponential-gamma-weibull.webp|420]]
*Gamma/Erlang PDFs and Weibull hazard regimes. Walpole 9e, Ch. 6.6, 6.10.*

### Joint distributions and linear combinations

- Marginals: $f_X(x)=\int f(x,y),dy$, $f_Y(y)=\int f(x,y),dx$; conditional: $f_{Y|X}(y|x)=f(x,y)/f_X(x)$.
- Independence: $f(x,y)=f_X(x)f_Y(y)$ on rectangular support.
- Linear combinations: $E[\sum a_iX_i]=\sum a_i\mu_i$; independent $\text{Var}(\sum a_iX_i)=\sum a_i^2\sigma_i^2$ (add $2\sum_{i<j}a_ia_j\text{Cov}(X_i,X_j)$ if dependent).
- Difference of independents: $\mu_{X-Y}=\mu_X-\mu_Y$, $\sigma_{X-Y}=\sqrt{\sigma_X^2+\sigma_Y^2}$.
- Monotonic transform $Y=g(X)$: $f_Y(y)=f_X(g^{-1}(y))|dx/dy|$.

![[rv-06-joint-pdf-and-clearance.webp|420]]
*Triangular joint support and clearance interference tail. Walpole 9e, Ch. 3.4; Montgomery 7e, Ch. 5.5.*

## 3. Worked answers

**1. Continuous PDF, CDF, median** ($f(x)=kx(2-x)$ on $[0,2]\text{ mm}$)

- $k\int_0^2(2x-x^2),dx=\frac{4}{3}k=1\implies\boxed{k=0.75\text{ mm}^{-3}}$
- $F(x)=\boxed{0.75x^2-0.25x^3}$ on $[0,2]$ ($0$ below $0$, $1$ above $2$)
- $P(0.5\le X\le 1.5)=F(1.5)-F(0.5)=0.84375-0.15625=\boxed{0.6875}$; $F(1.0)=0.50\implies\boxed{\tilde{x}=1.0\text{ mm}}$

**2. Moments, cost $Y=500+200X$, Chebyshev** ($f(x)=\frac{3}{8}x^2$ on $[0,2]\text{ mm}$)

- $\mu=\int_0^2\frac{3}{8}x^3,dx=\boxed{1.50\text{ mm}}$; $E[X^2]=\int_0^2\frac{3}{8}x^4,dx=2.40\text{ mm}^2$
- $\sigma^2=2.40-1.50^2=\boxed{0.15\text{ mm}^2}$; $\sigma=\boxed{0.3873\text{ mm}}$
- $E[Y]=500+200(1.50)=\boxed{800.00\text{ PHP}}$; $\text{SD}(Y)=200(0.3873)=\boxed{77.46\text{ PHP}}$
- $k=2$: Chebyshev $\ge 1-1/4=\boxed{75.0\%}$; exact $1-0.7254^3/8=\boxed{95.23\%}$

**3. Hypergeometric, Negative Binomial, Multinomial**

- Hypergeometric ($N=40,K=6,n=5$): $P(X\le 1)=0.4229+0.4229=\boxed{0.8458}$; $\mu=5(6/40)=\boxed{0.75}$; $\sigma^2=5(0.15)(0.85)(35/39)=\boxed{0.5721}$
- Neg. Binomial ($r=3,p=0.80,x=5$): $P(5)=\binom{4}{2}(0.80)^3(0.20)^2=\boxed{0.1229}$; $\mu=3/0.80=\boxed{3.75\text{ welds}}$
- Multinomial ($n=6;4,1,1;p=0.85,0.10,0.05$): $P=\frac{6!}{4!1!1!}(0.85)^4(0.10)(0.05)=\boxed{0.0783}$

**4. Scaled Poisson and Binomial approximation**

- Seam ($\lambda=0.4\text{ flaws/m},t=5\text{ m}$): $\mu=\lambda t=2.0\text{ flaws}$; $P(0)=e^{-2}=\boxed{0.1353}$; $P(\le 2)=\boxed{0.6767}$; $P(\ge 3)=\boxed{0.3233}$
- Rivets ($n=150,p=0.02,\mu=3.0$): Binomial $P(2)=\boxed{0.2248}$; Poisson $\frac{3^2e^{-3}}{2!}=\boxed{0.2240}$

**5. Inverse Normal and continuity correction**

- Filler ($\sigma=4.0\text{ mL}$, $2.5\%$ below $500\text{ mL}$): $z=-1.96$; $\mu=500+1.96(4.0)=\boxed{507.84\text{ mL}}$
- Switches ($n=100,p=0.10$): $\mu=10.0,\sigma=3.0$; $P(X\le 12)\approx\Phi(0.8333)=\boxed{0.7977}$ (exact $0.8018$); $P(X=10)\approx\Phi(0.1667)-\Phi(-0.1667)=\boxed{0.1324}$ (exact $0.1319$)

**6. Exponential, Erlang, Weibull reliability**

- Seal ($\text{MTBF}=2{,}500\text{ h}$): $R(1{,}000)=e^{-0.4}=\boxed{0.6703}$; $P(T>2{,}500\mid T>1{,}500)=\boxed{0.6703}$
- Sensor ($r=3,\lambda=0.25\text{ h}^{-1},t=10\text{ h}$): $\lambda t=2.5$; $P(T_3>10)=e^{-2.5}(1+2.5+3.125)=\boxed{0.5438}$
- Bearing ($\beta=1.5,\eta=10{,}000\text{ h}$): $R(4{,}000)=\exp[-(0.4)^{1.5}]=\boxed{0.7765}$; $B_{10}=10{,}000[-\ln(0.90)]^{1/1.5}=\boxed{2{,}230.8\text{ h}}$

**7. Joint PDF on triangle $0\le y\le x\le 2$** ($f(x,y)=cxy$)

- $\int_0^2\int_0^xcxy,dy,dx=2c=1\implies\boxed{c=0.5}$
- $f_X(x)=\boxed{0.25x^3}$; $f_Y(y)=\boxed{0.25y(4-y^2)}$; **dependent**
- $f_{Y|X}(y|x)=\boxed{2y/x^2}$; at $X=1.0$, $P(Y\le 0.5\mid 1.0)=\boxed{0.25}$; $E[Y\mid 1.0]=\boxed{0.6667}$

**8. Clearance stack-up** ($C=D_B-D_S$; $D_B\sim N(50.05,0.020^2),D_S\sim N(50.00,0.015^2)\text{ mm}$)

- $\mu_C=50.05-50.00=\boxed{0.050\text{ mm}}$; $\sigma_C=\sqrt{0.020^2+0.015^2}=\boxed{0.025\text{ mm}}$
- Interference: $P(C<0)=\Phi(-2.00)=\boxed{0.0228\ (2.28\%)}$
- Band $[0.02,0.08]\text{ mm}$: $\Phi(1.20)-\Phi(-1.20)=\boxed{0.7699\ (76.99\%)}$

## 4. Traps

- **Rejecting $f(x)>1$:** Only $\int f(x),dx=1$ is required; density can exceed $1$.
- **Discrete CDF endpoints:** Discrete $P(a\le X\le b)=F(b)-F(a)+p(a)$; continuous endpoints have zero mass.
- **Scaling variance linearly:** $\text{Var}(aX+b)=a^2\text{Var}(X)$, not $a\text{Var}(X)+b$.
- **Setting $E[X^2]=(E[X])^2$:** They differ by $\sigma^2$.
- **Subtracting variances for $X-Y$:** $(-1)^2=+1$, so independent variances add.
- **Adding SDs in stack-up:** Use RSS $\sqrt{\sigma_1^2+\sigma_2^2}$, never $\sigma_1+\sigma_2$.
- **Unscaled Poisson rate:** Always multiply $\lambda$ by inspection length, area, or time $t$.
- **Continuity correction sign:** $P(X\le k)$ goes to $k+0.5$; $P(X\ge k)$ starts at $k-0.5$.
- **Exponential $P(T>\text{MTBF})=0.50$:** Actual survival at the mean is $e^{-1}=36.8\%$; median is $0.693,\text{MTBF}$.
- **Independence on a triangle:** Requires both a factored formula and rectangular support.
- **Weibull vs. Gamma notation:** Exponent in $(t/\eta)^\beta$ is always Weibull shape; verify if Gamma uses scale ($\beta$) or rate ($\lambda=1/\beta$).
- **Negative Binomial convention:** Check whether $X$ counts total trials ($\mu=r/p$, Walpole/Montgomery) or failures before the $r$-th success ($\mu=rq/p$).
