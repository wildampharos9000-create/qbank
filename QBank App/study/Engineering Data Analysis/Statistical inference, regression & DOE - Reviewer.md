---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Statistical inference, regression & DOE"
drill: eda-statistical-inference-regression
board-subject: MESL
tags:
  - engineering-data-analysis
  - reviewer
---
# Statistical inference, regression & DOE - Reviewer

> [!abstract] What this lesson asks for
> - Build confidence intervals for means, proportions, and variances, and size samples for a target margin of error.
> - Set up null and alternative hypotheses, compute Type I/II errors and power, and run parametric $z$, $t$, paired-$t$, $\chi^2$, and $F$ tests.
> - Test categorical counts with Pearson $\chi^2$ goodness-of-fit and contingency tables, and choose nonparametric tests when normality fails.
> - Fit simple and multiple linear regression models, interpret $R^2$ and $R^2_{\text{adj}}$, and distinguish confidence from prediction intervals.
> - Complete one-way ANOVA tables, compute Tukey's HSD, and extract effects and sums of squares from $2^k$ factorial experiments.
> - Calculate Shewhart $\bar{X}$, $R$, $p$, and $c$ control limits and evaluate process capability ($C_p$ and $C_{pk}$).

Full treatment, derivations, and worked examples: [[Statistical inference, regression & DOE]].

## 1. Terms

- **Sampling distribution:** Probability distribution of a sample statistic (such as $\bar{X}$, $\hat{p}$, or $S^2$) across repeated random samples of fixed size $n$.
- **Standard error (SE):** Standard deviation of a statistic's sampling distribution; for $\bar{X}$, $\text{SE} = \sigma/\sqrt{n}$.
- **Central Limit Theorem (CLT):** As $n$ grows (rule of thumb $n \ge 30$, or any $n$ for a normal population), $\bar{X}$ approaches a normal distribution regardless of population shape.
- **Confidence interval (CI):** Random interval constructed from sample data such that $100(1-\alpha)\%$ of repeated intervals contain the fixed true parameter.
- **Type I error ($\alpha$) and Type II error ($\beta$):** Rejecting a true $H_0$ (false alarm, probability $\alpha$) versus failing to reject a false $H_0$ (missed detection, probability $\beta$). **Power** is $1 - \beta$.
- **$p$-value:** Probability, assuming $H_0$ is true, of observing a test statistic at least as extreme as the sample result. Reject $H_0$ when $p < \alpha$.
- **Nonparametric tests:** Distribution-free tests based on ranks or signs when normality fails: **Wilcoxon signed-rank** (paired or one-sample), **Mann-Whitney $U$** (two independent samples), and **Kruskal-Wallis** ($3+$ groups).
- **Ordinary least squares (OLS):** Method that picks $b_0$ and $b_1$ to minimize the sum of squared residuals $\text{SSE} = \sum (y_i - \hat{y}_i)^2$.
- **Coefficient of determination ($R^2$):** Fraction of total response variance explained by the regression model ($R^2 = \text{SSR}/\text{SST}$). **Adjusted $R^2$** penalizes extra predictors that add little fit.
- **Multicollinearity:** Strong linear correlation among predictors in multiple regression, diagnosed with the Variance Inflation Factor (VIF); $\text{VIF} > 10$ indicates severe overlap.
- **ANOVA ($F$-ratio):** Compares between-group variance ($\text{MSTR}$) to within-group noise ($\text{MSE}$) to test whether $3+$ group means are equal without inflating false alarms.
- **DOE core principles:** **Randomization** (averages out uncontrolled drift), **replication** (estimates pure error), and **blocking** (removes known nuisance variation).
- **Statistical process control (SPC):** Shewhart charts track subgroup behavior over time; **control limits** ($\pm 3\sigma/\sqrt{n}$) separate special causes from common-cause noise.
- **Process capability ($C_p$, $C_{pk}$):** Ratios comparing specification width ($\text{USL}-\text{LSL}$) to natural process spread ($6\hat{\sigma}$) for an in-control process.

## 2. Formulas

### Sampling, Confidence Intervals & Sample Size

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}, \qquad \text{FPC} = \sqrt{\frac{N-n}{N-1}} \text{ (when } n/N > 0.05\text{)}$$

$$Z = \frac{\bar{X}-\mu}{\sigma/\sqrt{n}}, \qquad T = \frac{\bar{X}-\mu}{S/\sqrt{n}} \sim t_{n-1}, \qquad \chi^2 = \frac{(n-1)S^2}{\sigma^2}, \qquad F = \frac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2}$$

- Mean CI ($\sigma$ known): $\bar{x} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$. ($\sigma$ unknown): $\bar{x} \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt{n}}$.
- Proportion CI (requires $n\hat{p} \ge 5$, $n(1-\hat{p}) \ge 5$): $\hat{p} \pm z_{\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$.
- Variance CI ($\nu = n-1$, asymmetric): $\left[\frac{(n-1)s^2}{\chi^2_{\alpha/2,\,n-1}},\; \frac{(n-1)s^2}{\chi^2_{1-\alpha/2,\,n-1}}\right]$.
- Sample size (round up): $n = \left\lceil\left(\frac{z_{\alpha/2}\sigma}{E}\right)^2\right\rceil$ for $\mu$; $n = \left\lceil\frac{z_{\alpha/2}^2\hat{p}(1-\hat{p})}{E^2}\right\rceil$ for $p$ (use $\hat{p}=0.5$ if unknown).

| Confidence ($1-\alpha$) | Two-tailed $z_{\alpha/2}$ | One-tailed $z_{\alpha}$ |
|---|---|---|
| 90% ($\alpha = 0.10$) | 1.6449 | 1.2816 |
| 95% ($\alpha = 0.05$) | 1.9600 | 1.6449 |
| 99% ($\alpha = 0.01$) | 2.5758 | 2.3263 |

![[eda-inf-02-confidence-interval-coverage.webp|420]]
*20 repeated 95% $t$-CIs around $\mu=25.00\ \text{mm}$ and asymmetric $\chi^2_9$ critical values (2.70 and 19.02).*

### Hypothesis Testing & Categorical Tests

$$z_0 = \frac{\hat{p}-p_0}{\sqrt{p_0(1-p_0)/n}}, \qquad t_0 = \frac{\bar{d}-\Delta_0}{s_d/\sqrt{n}}, \qquad s_p^2 = \frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}$$

$$\chi^2_0 = \sum \frac{(O-E)^2}{E}, \qquad E_{ij} = \frac{R_i C_j}{N}, \qquad W^+ + W^- = \frac{n(n+1)}{2}$$

Degrees of freedom for $\chi^2$: goodness-of-fit $\nu = k - 1 - m$ ($m$ estimated parameters); contingency table $\nu = (r-1)(c-1)$. Always right-tailed; require $E_{ij} \ge 5$.

![[eda-inf-03-hypothesis-errors-and-power.webp|420]]
*Overlapping $H_0$ ($\mu=4.50\ \text{mm}$) and $H_1$ ($\mu_1=4.35\ \text{mm}$) curves showing $\alpha=0.05$, $\beta=0.196$, and power $0.804$.*

![[eda-inf-04-chi-square-gof-and-contingency.webp|420]]
*Chi-square densities ($\nu=2,4,8$) with $\alpha=0.05$ cutoff and observed vs. expected shift defects.*

### Regression, ANOVA & $2^k$ Factorial DOE

$$b_1 = \frac{S_{xy}}{S_{xx}}, \qquad b_0 = \bar{y} - b_1\bar{x}, \qquad \text{SST} = \text{SSR} + \text{SSE}, \qquad \text{SSR} = b_1 S_{xy}$$

$$s_e = \sqrt{\frac{\text{SSE}}{n-k-1}}, \qquad t_0 = \frac{b_1}{s_e/\sqrt{S_{xx}}} \text{ (}\nu=n-2\text{)}, \qquad R^2_{\text{adj}} = 1 - (1-R^2)\frac{n-1}{n-k-1}, \qquad \text{VIF}_j = \frac{1}{1-R_j^2}$$

- Mean response CI at $x_0$: $\hat{y}_0 \pm t_{\alpha/2,\,n-2}s_e\sqrt{\frac{1}{n}+\frac{(x_0-\bar{x})^2}{S_{xx}}}$.
- Single-observation PI at $x_0$: add $1+$ inside the square root.
- One-way ANOVA ($k$ groups, $N$ total): $F_0 = \frac{\text{MSTR}}{\text{MSE}} = \frac{\text{SSTR}/(k-1)}{\text{SSE}/(N-k)}$. Balanced Tukey HSD: $q_{\alpha,\,k,\,N-k}\sqrt{\text{MSE}/n}$.
- $2^k$ factorial ($n$ replicates): $\text{Effect} = \frac{\text{Contrast}}{n\,2^{k-1}}$, $\text{SS} = \frac{\text{Contrast}^2}{n\,2^k}$ ($\text{df}=1$ each).

![[eda-inf-05-simple-linear-regression.webp|420]]
*OLS fit for cutting-tool temperature vs. spindle speed with 95% CI, wider 95% PI bands, and residual plot.*

![[eda-inf-07-anova-and-factorial-interaction.webp|420]]
*One-way ANOVA batch spread around $\bar{y}_{\cdot\cdot}=315.5\ \text{MPa}$ and $2^2$ factorial interaction plot for $R_a$.*

### SPC & Process Capability

$$\text{UCL/LCL}_{\bar{X}} = \bar{\bar{X}} \pm A_2\bar{R}, \qquad \text{UCL}_R = D_4\bar{R}, \qquad \text{LCL}_R = D_3\bar{R} \text{ (}D_3=0 \text{ for } n\le 6\text{)}$$

$$\text{CL}_p \pm 3\sqrt{\frac{\bar{p}(1-\bar{p})}{n}}, \qquad \text{CL}_c \pm 3\sqrt{\bar{c}}, \qquad \hat{\sigma} = \frac{\bar{R}}{d_2}$$

$$C_p = \frac{\text{USL}-\text{LSL}}{6\hat{\sigma}}, \qquad C_{pk} = \min\!\left(\frac{\text{USL}-\bar{\bar{X}}}{3\hat{\sigma}},\; \frac{\bar{\bar{X}}-\text{LSL}}{3\hat{\sigma}}\right)$$

Clamp negative LCLs to $0$ on $p$- and $c$-charts. Board target for capable production: $C_{pk} \ge 1.33$.

![[eda-inf-08-spc-xbar-r-and-capability.webp|420]]
*Shewhart $\bar{X}$ chart ($n=5$) flagging one out-of-control point and capability plot ($C_p=1.66$, $C_{pk}=1.44$).*

## 3. Worked answers

**1. Mean and variance CIs (shaft diameters, mm):**
Given: $n=10$, $\bar{x}=25.0100\ \text{mm}$, $s^2=0.001111\ \text{mm}^2$, $s=0.03333\ \text{mm}$, $\nu=9$, $\alpha=0.05$.
$t_{0.025,\,9}=2.2622$; $\chi^2_{0.025,\,9}=19.0228$; $\chi^2_{0.975,\,9}=2.7004$.
$E = 2.2622 \times (0.03333\ \text{mm}/\sqrt{10}) = 0.02385\ \text{mm}$.
$\text{CI}_\mu = 25.0100 \pm 0.02385\ \text{mm} = \boxed{[24.9862,\;25.0338]\ \text{mm}}$.
$\text{CI}_{\sigma^2} = \left[\frac{9(0.001111)}{19.0228},\;\frac{9(0.001111)}{2.7004}\right] = \boxed{[0.000526,\;0.003703]\ \text{mm}^2}$.
$\text{CI}_\sigma = [\sqrt{0.000526},\;\sqrt{0.003703}] = \boxed{[0.0229,\;0.0609]\ \text{mm}}$.

**2. Sample size sizing:**
Given: (a) $\sigma=1.40\ \text{L/100 km}$, $E=0.35\ \text{L/100 km}$, 95% CI ($z_{0.025}=1.9600$); (b) $E=0.03$, 99% CI ($z_{0.005}=2.57583$).
(a) $n = (1.9600 \times 1.40 / 0.35)^2 = 61.47 \implies \boxed{62\ \text{runs}}$.
(b)(i) No prior $\hat{p}$ ($\hat{p}=0.50$): $n = 2.57583^2(0.25)/0.03^2 = 1843.03 \implies \boxed{1844\ \text{welds}}$.
(b)(ii) Prior $\hat{p}=0.08$: $n = 2.57583^2(0.08)(0.92)/0.03^2 = 542.59 \implies \boxed{543\ \text{welds}}$.

**3. One-sample $t$-test and power (boiler tubes):**
Given: $\mu_0=4.50\ \text{mm}$, $n=16$, $\bar{x}=4.38\ \text{mm}$, $s=0.24\ \text{mm}$, $\alpha=0.05$, $H_1: \mu < 4.50\ \text{mm}$.
$\text{SE} = 0.24/\sqrt{16} = 0.0600\ \text{mm}$.
$t_0 = (4.38 - 4.50)/0.0600 = \boxed{-2.0000}$; $t_{\text{crit}}=-t_{0.05,\,15}=-1.7531 \implies \boxed{\text{reject } H_0}$.
For $\sigma=0.24\ \text{mm}$, $\mu_1=4.35\ \text{mm}$: $\bar{x}_c = 4.50 - 1.6449(0.0600) = 4.4013\ \text{mm}$.
$z_\beta = (4.4013 - 4.35)/0.0600 = 0.8551 \implies \beta = \boxed{0.1962}$, $\text{Power} = \boxed{0.8038}$.

**4. $\chi^2$ independence test ($3\times 3$ shift vs. defect table):**
Given: $N=200$, row totals $40, 60, 100$; column totals $70, 50, 80$; $\nu=(3-1)(3-1)=4$.
Expected counts $E_{ij}=R_i C_j/N$: $(14,10,16)$, $(21,15,24)$, $(35,25,40)$.
$\chi^2_0 = 1.1429+0.4000+2.2500+0.0476+0.6000+0.6667+0.7143+1.0000+2.5000 = \boxed{9.3214}$.
$\chi^2_{0.05,\,4}=9.4877 > 9.3214 \implies \boxed{\text{fail to reject } H_0}$.

**5. Simple linear regression (tool temperature vs. speed):**
Given: $n=6$, $\bar{x}=7.00$, $\bar{y}=276.00\ {}^\circ\text{C}$, $S_{xx}=70.00$, $S_{yy}=23{,}738.00$, $S_{xy}=1288.00$, $t_{0.025,\,4}=2.7764$.
$b_1 = 1288.00/70.00 = 18.40\ {}^\circ\text{C}/(100\ \text{rpm})$; $b_0 = 276.00 - 18.40(7.00) = 147.20\ {}^\circ\text{C}$.
$\hat{y} = \boxed{147.20 + 18.40x\ {}^\circ\text{C}}$.
$\text{SSR} = 18.40(1288.00) = 23{,}699.20$; $\text{SSE} = 23{,}738.00 - 23{,}699.20 = 38.80$.
$R^2 = 23{,}699.20/23{,}738.00 = \boxed{0.9984}$; $s_e = \sqrt{38.80/4} = \boxed{3.1145\ {}^\circ\text{C}}$.
$t_0 = 18.40/(3.1145/\sqrt{70.00}) = \boxed{49.43} > 2.7764 \implies$ reject $H_0$.
At $x_0=9$: $\hat{y}_0 = 312.80\ {}^\circ\text{C}$; 95% CI $= 312.80 \pm 4.09 = \boxed{[308.71,\;316.89]\ {}^\circ\text{C}}$; 95% PI $= 312.80 \pm 9.57 = \boxed{[303.23,\;322.37]\ {}^\circ\text{C}}$.

**6. One-way ANOVA & $2^2$ factorial:**
ANOVA ($k=4, n=4, N=16$): $\bar{y}_{\cdot\cdot}=315.50\ \text{MPa}$, $\text{SSTR}=628.00$, $\text{SSE}=90.00$.
$\text{MSTR}=628.00/3=209.33$; $\text{MSE}=90.00/12=7.50$; $F_0 = 209.33/7.50 = \boxed{27.91} > 3.49$.
Tukey HSD ($q=4.20$): $4.20\sqrt{7.50/4} = \boxed{5.75\ \text{MPa}}$.
$2^2$ factorial ($n=2$, totals $3.8, 2.8, 6.6, 4.4\ \mu\text{m}$, $\text{MSE}=0.0200$):
$A = -3.20/4 = \boxed{-0.80\ \mu\text{m}}$, $B = 4.40/4 = \boxed{+1.10\ \mu\text{m}}$, $AB = -1.20/4 = \boxed{-0.30\ \mu\text{m}}$.
$\text{SS}=(1.28, 2.42, 0.18)$; $F=(64.00, 121.00, 9.00)$, all $> F_{0.05,\,1,4}=7.71$.

**7. SPC limits & capability (ground shafts, mm):**
Given: $n=5$ ($A_2=0.577, D_3=0, D_4=2.114, d_2=2.326$), $\bar{\bar{X}}=50.004\ \text{mm}$, $\bar{R}=0.0140\ \text{mm}$, $\text{LSL}=49.970\ \text{mm}$, $\text{USL}=50.030\ \text{mm}$.
$\bar{X}$ limits: $50.004 \pm 0.577(0.0140) = \boxed{[49.9959,\;50.0121]\ \text{mm}}$.
$R$ limits: $\boxed{[0,\;0.0296]\ \text{mm}}$.
$\hat{\sigma} = 0.0140/2.326 = \boxed{0.006019\ \text{mm}}$.
$C_p = (50.030 - 49.970)/(6 \times 0.006019) = \boxed{1.661}$.
$C_{pk} = \min\!\big((50.030-50.004)/0.018057,\;(50.004-49.970)/0.018057\big) = \boxed{1.440} \ge 1.33$ (capable).

## 4. Traps

- **Forgetting $\sqrt{n}$ in the standard error.** $(\bar{x}-\mu)/\sigma$ tests a single observation, not a sample mean.
- **Rounding sample size $n$ down.** Always take the ceiling so the margin of error $E$ is guaranteed.
- **Inverting the $\chi^2$ variance CI bounds.** The larger $\chi^2_{\alpha/2}$ belongs in the lower bound because $\chi^2$ is in the denominator.
- **Misreading the $p$-value.** It is $P(\text{data as extreme} \mid H_0)$, never $P(H_0 \text{ is true})$. Failing to reject $H_0$ does not prove $H_0$.
- **Using $\hat{p}$ in a one-sample proportion test.** CIs use $\hat{p}(1-\hat{p})$, but hypothesis tests assume $H_0: p = p_0$ and use $p_0(1-p_0)$.
- **Ignoring pairing on before/after data.** Running an independent two-sample $t$-test throws away blocking and lowers power.
- **Substituting percentages into Pearson's $\chi^2$.** Use raw counts because $\sum (O-E)^2/E$ scales linearly with $N$.
- **Dropping the $1+$ in regression prediction intervals.** Use $\sqrt{1 + 1/n + \dots}$ for a single future reading; omit $1+$ only for the mean response CI.
- **Choosing multiple regression models by raw $R^2$.** Raw $R^2$ rises whenever any predictor is added; compare models using $R^2_{\text{adj}}$.
- **Running repeated pairwise $t$-tests instead of ANOVA.** Doing $m$ tests inflates the familywise false-alarm rate to $1-(1-\alpha)^m$.
- **Plotting specification limits on an $\bar{X}$ chart.** Control limits govern subgroup means ($\pm 3\sigma/\sqrt{n}$); $\text{LSL}/\text{USL}$ govern individual parts ($\sigma$).
- **Computing $C_p$ or $C_{pk}$ on an out-of-control process.** $\hat{\sigma} = \bar{R}/d_2$ is invalid until the $R$ and $\bar{X}$ charts are stable.
