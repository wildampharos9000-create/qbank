---
type: drill-set
generated: drill_to_md
drill: eda-statistical-inference-regression
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Statistical inference, regression & DOE"
companion: "[[Statistical inference, regression & DOE - Reviewer]]"
tags:
  - drill
---
# Statistical inference, regression & DOE - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Statistical inference, regression & DOE - Reviewer]].

## Formulas from memory

> [!question]- SIF1. Standard error of the sample mean $\sigma_{\bar{X}}$ and the finite population correction (FPC) factor when $n/N > 0.05$
> $$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}, \qquad \text{FPC} = \sqrt{\frac{N - n}{N - 1}}$$ Multiply $\sigma_{\bar{X}}$ by the FPC when sampling without replacement from a finite lot of size $N$ with $n/N > 0.05$.

> [!question]- SIF2. Four core sampling pivot statistics: $Z$, Student $T$, chi-square ($\chi^2$), and Fisher $F$
> $$Z = \frac{\bar{X} - \mu}{\sigma/\sqrt{n}}, \quad T = \frac{\bar{X} - \mu}{S/\sqrt{n}} \sim t_{n-1}, \quad \chi^2 = \frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}, \quad F = \frac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2} \sim F_{n_1-1,\,n_2-1}$$

> [!question]- SIF3. Two-sided $100(1-\alpha)\%$ confidence intervals for a mean $\mu$ ($\sigma$ unknown) and for a population proportion $p$
> $$\bar{x} \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt{n}}, \qquad \hat{p} \pm z_{\alpha/2}\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$$ The proportion CI requires $n\hat{p} \ge 5$ and $n(1 - \hat{p}) \ge 5$.

> [!question]- SIF4. Asymmetric $100(1-\alpha)\%$ confidence interval for population variance $\sigma^2$ (normal population)
> $$\left[\frac{(n - 1)s^2}{\chi^2_{\alpha/2,\,n-1}},\; \frac{(n - 1)s^2}{\chi^2_{1-\alpha/2,\,n-1}}\right]$$ Put the larger critical value $\chi^2_{\alpha/2,\,n-1}$ in the lower-bound denominator; take square roots for a CI on $\sigma$.

> [!question]- SIF5. Minimum sample size $n$ to estimate a mean $\mu$ or a proportion $p$ within margin of error $E$ at confidence level $1 - \alpha$
> $$n = \left\lceil\left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2\right\rceil \quad (\text{mean}), \qquad n = \left\lceil\frac{z_{\alpha/2}^2\,\hat{p}(1 - \hat{p})}{E^2}\right\rceil \quad (\text{proportion})$$ Use $\hat{p} = 0.5$ if no prior estimate exists, and always round $n$ up to the next integer.

> [!question]- SIF6. Test statistics for a one-sample proportion $z$-test ($H_0: p = p_0$) and a paired $t$-test ($H_0: \mu_D = \Delta_0$)
> $$z_0 = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}}, \qquad t_0 = \frac{\bar{d} - \Delta_0}{s_d/\sqrt{n}} \sim t_{n-1}$$ Note that the proportion test uses the null value $p_0$ (not $\hat{p}$) in the denominator.

> [!question]- SIF7. Pearson chi-square statistic $\chi^2_0$, contingency expected cell count $E_{ij}$, and degrees of freedom for GOF vs. contingency tables
> $$\chi^2_0 = \sum \frac{(O - E)^2}{E}, \qquad E_{ij} = \frac{R_i C_j}{N}$$ Degrees of freedom: $\nu = k - 1 - m$ for goodness-of-fit ($m$ estimated parameters) and $\nu = (r - 1)(c - 1)$ for an $r \times c$ contingency table.

> [!question]- SIF8. Simple linear regression OLS slope $b_1$, intercept $b_0$, coefficient of determination $R^2$, and standard error of estimate $s_e$
> $$b_1 = \frac{S_{xy}}{S_{xx}}, \qquad b_0 = \bar{y} - b_1\bar{x}, \qquad R^2 = \frac{\text{SSR}}{\text{SST}} = 1 - \frac{\text{SSE}}{\text{SST}}, \qquad s_e = \sqrt{\frac{\text{SSE}}{n - 2}}$$ where $\text{SSR} = b_1 S_{xy}$ and $\text{SST} = S_{yy} = \text{SSR} + \text{SSE}$.

> [!question]- SIF9. Simple linear regression confidence interval for mean response $E[Y\mid x_0]$ vs. prediction interval for a single new observation $Y_0$
> $$\text{CI}:\; \hat{y}_0 \pm t_{\alpha/2,\,n-2}\,s_e\sqrt{\frac{1}{n} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}, \qquad \text{PI}:\; \hat{y}_0 \pm t_{\alpha/2,\,n-2}\,s_e\sqrt{1 + \frac{1}{n} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}$$

> [!question]- SIF10. Adjusted $R^2$ ($R^2_{\text{adj}}$) for $k$ predictors and Variance Inflation Factor ($\text{VIF}_j$) in multiple regression
> $$R^2_{\text{adj}} = 1 - (1 - R^2)\frac{n - 1}{n - k - 1}, \qquad \text{VIF}_j = \frac{1}{1 - R_j^2}$$ where $R_j^2$ comes from regressing $x_j$ on the remaining predictors; $\text{VIF}_j > 10$ signals severe multicollinearity.

> [!question]- SIF11. One-way ANOVA $F$-ratio, Tukey's HSD, and $2^k$ factorial Effect and Sum of Squares formulas
> $$F_0 = \frac{\text{MSTR}}{\text{MSE}} = \frac{\text{SSTR}/(k-1)}{\text{SSE}/(N-k)}, \quad \text{HSD} = q_{\alpha,\,k,\,N-k}\sqrt{\frac{\text{MSE}}{n}}, \quad \text{Effect} = \frac{\text{Contrast}}{n\,2^{k-1}}, \quad \text{SS} = \frac{\text{Contrast}^2}{n\,2^k}$$

> [!question]- SIF12. Shewhart $\bar{X}$ and $R$ chart limits, short-term standard deviation $\hat{\sigma}$, and capability indices $C_p$ and $C_{pk}$
> $$\text{UCL/LCL}_{\bar{X}} = \bar{\bar{X}} \pm A_2\bar{R}, \quad \text{UCL}_R = D_4\bar{R}, \quad \text{LCL}_R = D_3\bar{R}, \quad \hat{\sigma} = \frac{\bar{R}}{d_2}$$ $$C_p = \frac{\text{USL} - \text{LSL}}{6\hat{\sigma}}, \qquad C_{pk} = \min\!\left(\frac{\text{USL} - \bar{\bar{X}}}{3\hat{\sigma}},\; \frac{\bar{\bar{X}} - \text{LSL}}{3\hat{\sigma}}\right)$$


## Problems with fresh numbers

### SIP1

A steel mill produces structural bars with population mean yield strength $\mu = 250$ MPa and standard deviation $\sigma = 18$ MPa (distribution shape unknown). An inspector tests a random sample of $n = 64$ bars and checks the sample mean threshold $\bar{x} = 244$ MPa.

> [!question]- Part 1. Find the standard error of the sample mean $\sigma_{\bar{X}}$ in MPa.
> **Hint**
>
> $\sigma_{\bar{X}} = \sigma / \sqrt{n}$
>
> **Work**
>
> $\sigma_{\bar{X}} = 18 / \sqrt{64} = 2.250\text{ MPa}$
>
> **Answer:** $SE = 2.250$ MPa

> [!question]- Part 2. Find the standardized $z$-score for $\bar{x} = 244$ MPa.
> **Hint**
>
> $z = (\bar{x} - \mu) / \sigma_{\bar{X}}$
>
> **Work**
>
> $z = (244 - 250) / 2.250 = -2.6667$
>
> **Answer:** $z = -2.6667$

### SIP2

An engineering lab plans two sample-size studies: (a) estimating mean diesel fuel consumption within $E = 0.25$ L/100 km at 95% confidence ($z_{0.025} = 1.9600$) given pilot $\sigma = 2.20$ L/100 km; and (b) estimating a weld defect proportion within $E = 0.020$ at 99% confidence ($z_{0.005} = 2.5758$) using historical $\hat{p} = 0.16$.

> [!question]- Part 1. Find the minimum integer number of test runs $n_{\text{mean}}$ for part (a).
> **Hint**
>
> $n = \lceil (z_{0.025}\sigma / E)^2 \rceil$ (always round up).
>
> **Work**
>
> $n_{\text{raw}} = (1.9600 \times 2.20 / 0.25)^2 = 297.49 \implies n_{\text{mean}} = 298$
>
> **Answer:** $n_mean = 298.0$ runs

> [!question]- Part 2. Find the minimum integer number of welds $n_{\text{prop}}$ for part (b).
> **Hint**
>
> $n = \lceil z_{0.005}^2\hat{p}(1-\hat{p}) / E^2 \rceil$ (always round up).
>
> **Work**
>
> $n_{\text{raw}} = (2.5758)^2(0.16)(1 - 0.16) / (0.020)^2 = 2,229.27 \implies n_{\text{prop}} = 2,230$
>
> **Answer:** $n_prop = 2,230$ welds

### SIP3

A random sample of $n = 10$ precision-ground steel shafts from a normal population yields mean diameter $\bar{x} = 25.015$ mm and sample standard deviation $s = 0.050$ mm. At 95% confidence ($\nu = 9$), use $t_{0.025,\,9} = 2.2622$, $\chi^2_{0.025,\,9} = 19.0228$, and $\chi^2_{0.975,\,9} = 2.7004$.

> [!question]- Part 1. Find the 95% confidence interval lower and upper bounds for the mean diameter $\mu$ (in mm).
> **Hint**
>
> $\bar{x} \pm t_{0.025,\,9}(s/\sqrt{10})$
>
> **Work**
>
> $E = 2.2622(0.050/\sqrt{10}) = 0.0358\text{ mm}$, so $\text{CI}_{\mu} = [24.9792,\; 25.0508]\text{ mm}$
>
> **Answer:** $L_mu = 24.9792$ mm; $U_mu = 25.0508$ mm

> [!question]- Part 2. Find the 95% confidence interval lower and upper bounds for the standard deviation $\sigma$ (in mm).
> **Hint**
>
> Put the larger $\chi^2_{0.025,\,9}$ in the lower bound and take square roots: $\sqrt{(n-1)s^2/\chi^2}$.
>
> **Work**
>
> $L_\sigma = \sqrt{9(0.050)^2/19.0228} = 0.0344\text{ mm}$, $U_\sigma = \sqrt{9(0.050)^2/2.7004} = 0.0913\text{ mm}$
>
> **Answer:** $L_sigma = 0.03439$ mm; $U_sigma = 0.09128$ mm

### SIP4

Boiler superheater tubes have a nominal wall thickness of $\mu_0 = 6.00$ mm. Ultrasonic inspection of $n = 16$ tubes gives $\bar{x} = 5.88$ mm and $s = 0.26$ mm for a left-tailed corrosion test ($H_1: \mu < 6.00$ mm) at $\alpha = 0.05$ ($z_{0.05} = 1.6449$).

> [!question]- Part 1. Compute the one-sample $t$-test statistic $t_0$.
> **Hint**
>
> $t_0 = (\bar{x} - \mu_0) / (s/\sqrt{n})$
>
> **Work**
>
> $\text{SE} = 0.26/\sqrt{16} = 0.0650\text{ mm}$, $t_0 = (5.88 - 6.00)/0.0650 = -1.8462$
>
> **Answer:** $t_0 = -1.8462$

> [!question]- Part 2. Assuming $\sigma = 0.26$ mm is known, find the critical sample mean $\bar{x}_c$ (in mm) and the Type II standardized value $z_\beta$ if the true mean has dropped to $\mu_1 = 5.76$ mm.
> **Hint**
>
> $\bar{x}_c = \mu_0 - z_{0.05}\,\sigma/\sqrt{n}$ and $z_\beta = (\bar{x}_c - \mu_1)/(\sigma/\sqrt{n})$.
>
> **Work**
>
> $\bar{x}_c = 6.00 - 1.6449(0.0650) = 5.8931\text{ mm}$, $z_\beta = (5.8931 - 5.76)/0.0650 = 2.0474$
>
> **Answer:** $xbar_c = 5.8931$ mm; $z_beta = 2.0474$

### SIP5

In $n = 12$ machining trials of cutting-tool tip temperature $y$ ($^\circ\text{C}$) vs. spindle speed $x$ ($\times 100$ rpm), summary statistics are $\bar{x} = 5.50$, $\bar{y} = 310.00\;^\circ\text{C}$, $S_{xx} = 100.00$, $S_{xy} = 2,000.00$, and $S_{yy} = 40,096.00$.

> [!question]- Part 1. Find the OLS slope $b_1$ ($^\circ\text{C}$ per 100 rpm) and intercept $b_0$ ($^\circ\text{C}$).
> **Hint**
>
> $b_1 = S_{xy}/S_{xx}$ and $b_0 = \bar{y} - b_1\bar{x}$.
>
> **Work**
>
> $b_1 = 2,000.00/100.00 = 20.00$, $b_0 = 310.00 - (20.00)(5.50) = 200.00\;^\circ\text{C}$
>
> **Answer:** $b_1 = 20.00$ degC/100rpm; $b_0 = 200.00$ degC

> [!question]- Part 2. Find the coefficient of determination $R^2$ and standard error of estimate $s_e$ ($^\circ\text{C}$).
> **Hint**
>
> $\text{SSR} = b_1 S_{xy}$, $R^2 = \text{SSR}/S_{yy}$, and $s_e = \sqrt{(S_{yy} - \text{SSR})/(n - 2)}$.
>
> **Work**
>
> $\text{SSR} = 40,000.00$, $R^2 = 40,000.00/40,096.00 = 0.9976$, $s_e = \sqrt{(40,096.00 - 40,000.00)/(12 - 2)} = 3.0984\;^\circ\text{C}$
>
> **Answer:** $R^2 = 0.9976$; $s_e = 3.0984$ degC

> [!question]- Part 3. Predict the mean tool temperature $\hat{y}_0$ ($^\circ\text{C}$) at $x_0 = 7.00$.
> **Hint**
>
> $\hat{y}_0 = b_0 + b_1 x_0$
>
> **Work**
>
> $\hat{y}_0 = 200.00 + (20.00)(7.00) = 340.00\;^\circ\text{C}$
>
> **Answer:** $yhat_0 = 340.00$ degC

### SIP6

A heat-exchanger pressure drop study uses $n = 24$ steady-state runs and $k = 3$ predictors. Regression output gives $\text{SST} = 760.0$, $\text{SSR} = 668.8$, and mass-flow slope $b_1 = 11.20$ with $\text{SE}(b_1) = 2.15$.

> [!question]- Part 1. Find the residual mean square $\text{MSE}$ and global $F$-statistic $F_0$.
> **Hint**
>
> $\text{SSE} = \text{SST} - \text{SSR}$, $\text{MSE} = \text{SSE}/(n - k - 1)$, and $F_0 = (\text{SSR}/k)/\text{MSE}$.
>
> **Work**
>
> $\text{SSE} = 91.2$, $\text{MSE} = 91.2/20 = 4.5600$, $F_0 = (668.8/3)/4.5600 = 48.89$
>
> **Answer:** $MSE = 4.5600$; $F_0 = 48.89$

> [!question]- Part 2. Find the adjusted coefficient of determination $R^2_{\text{adj}}$ and the partial test statistic $t_1$ for $b_1$.
> **Hint**
>
> $R^2_{\text{adj}} = 1 - (1 - R^2)(n-1)/(n-k-1)$ and $t_1 = b_1 / \text{SE}(b_1)$.
>
> **Work**
>
> $R^2 = 0.8800$, $R^2_{\text{adj}} = 1 - (1 - 0.8800)(24 - 1)/20 = 0.8620$, $t_1 = 11.20/2.15 = 5.209$
>
> **Answer:** $R^2_adj = 0.8620$; $t_1 = 5.209$

### SIP7

A $2^2$ factorial experiment with $n = 2$ replicates per corner measures CNC surface roughness $R_a$ ($\mu\text{m}$) for Factor $A$ (cutting speed) and Factor $B$ (feed rate). Treatment totals are $(1) = 3.60$, $a = 2.20$, $b = 7.60$, and $ab = 4.80$ (all in $\mu\text{m}$), with pure-error mean square $\text{MSE} = 0.0400$.

> [!question]- Part 1. Compute main effects $A$, $B$, and interaction $AB$ (in $\mu\text{m}$).
> **Hint**
>
> $\text{Contrast}_A = a + ab - (1) - b$, $\text{Contrast}_B = b + ab - (1) - a$, $\text{Contrast}_{AB} = (1) + ab - a - b$; divide each by $n\,2^{k-1} = 2n$.
>
> **Work**
>
> $A = (-4.20)/(2\times2) = -1.05\text{ }\mu\text{m}$, $B = (6.60)/(2\times2) = 1.65\text{ }\mu\text{m}$, $AB = (-1.40)/(2\times2) = -0.35\text{ }\mu\text{m}$
>
> **Answer:** $A = -1.050$ um; $B = 1.650$ um; $AB = -0.3500$ um

> [!question]- Part 2. Compute the sum of squares $\text{SS}_A$ and $F$-ratio $F_A$ for Factor $A$.
> **Hint**
>
> $\text{SS}_A = (\text{Contrast}_A)^2 / (4n)$ and $F_A = \text{SS}_A / \text{MSE}$.
>
> **Work**
>
> $\text{SS}_A = (-4.20)^2 / (4\times2) = 2.2050$, $F_A = 2.2050 / 0.0400 = 55.12$
>
> **Answer:** $SS_A = 2.2050$; $F_A = 55.12$

### SIP8

A cylindrical grinder produces shafts to specification $60.000 \pm 0.025$ mm ($\text{LSL} = 59.975$ mm, $\text{USL} = 60.025$ mm). Twenty in-control subgroups of size $n = 5$ ($A_2 = 0.577$, $D_3 = 0$, $D_4 = 2.114$, $d_2 = 2.326$) yield $\bar{\bar{X}} = 59.996$ mm and $\bar{R} = 0.0170$ mm.

> [!question]- Part 1. Find $\text{UCL}_{\bar{X}}$, $\text{LCL}_{\bar{X}}$, and $\text{UCL}_R$ (in mm).
> **Hint**
>
> $\bar{\bar{X}} \pm A_2\bar{R}$ and $D_4\bar{R}$.
>
> **Work**
>
> $\text{UCL}_{\bar{X}} = 59.996 + 0.577(0.0170) = 60.0058\text{ mm}$, $\text{LCL}_{\bar{X}} = 59.9862\text{ mm}$, $\text{UCL}_R = 2.114(0.0170) = 0.0359\text{ mm}$
>
> **Answer:** $UCL_X = 60.0058$ mm; $LCL_X = 59.9862$ mm; $UCL_R = 0.03594$ mm

> [!question]- Part 2. Estimate $\hat{\sigma}$ (in mm) and compute $C_p$ and $C_{pk}$.
> **Hint**
>
> $\hat{\sigma} = \bar{R}/d_2$, $C_p = (\text{USL}-\text{LSL})/(6\hat{\sigma})$, $C_{pk} = \min((\text{USL}-\bar{\bar{X}})/(3\hat{\sigma}), (\bar{\bar{X}}-\text{LSL})/(3\hat{\sigma}))$.
>
> **Work**
>
> $\hat{\sigma} = 0.0170/2.326 = 0.00731\text{ mm}$, $C_p = 1.140$, $C_{pk} = \min(1.323, 0.958) = 0.958$
>
> **Answer:** $sigma_hat = 0.007309$ mm; $C_p = 1.140$; $C_pk = 0.9578$


## Terms

> [!question]- SIT1. Sampling distribution and standard error (SE)
> A **sampling distribution** is the probability distribution of a sample statistic ($\bar{X}$, $S^2$, $\hat{P}$) across all random samples of fixed size $n$. Its standard deviation is the **standard error (SE)**, measuring how tightly sample estimates cluster around the true parameter.

> [!question]- SIT2. Central Limit Theorem (CLT)
> Regardless of the population's shape, the sampling distribution of $\bar{X}$ approaches $N(\mu, \sigma^2/n)$ as $n$ grows. The standard engineering rule of thumb is $n \ge 30$ (or any $n$ if the population is already normal).

> [!question]- SIT3. Unbiased estimator and MVUE
> An estimator $\hat{\theta}$ is **unbiased** if $E[\hat{\theta}] = \theta$ (for example, $\bar{X}$ for $\mu$ and $S^2$ with $n-1$ for $\sigma^2$). The **minimum-variance unbiased estimator (MVUE)** achieves the smallest variance among all unbiased estimators.

> [!question]- SIT4. Confidence interval (frequentist meaning)
> A random interval $[L, U]$ constructed from sample data so that $100(1-\alpha)\%$ of repeated intervals contain the fixed true parameter $\theta$. The confidence level describes the long-run capture rate of the procedure, not the probability that $\theta$ moves inside one computed interval.

> [!question]- SIT5. Type I error ($\alpha$), Type II error ($\beta$), and statistical power ($1 - \beta$)
> **Type I error ($\alpha$):** rejecting a true $H_0$ (false alarm). **Type II error ($\beta$):** failing to reject a false $H_0$ (missed shift). **Power ($1 - \beta$):** probability of correctly rejecting $H_0$ when $H_1$ is true.

> [!question]- SIT6. $p$-value
> The probability, assuming $H_0$ is true, of observing a test statistic at least as extreme as the sample result in the direction of $H_1$. Reject $H_0$ when $p \le \alpha$.

> [!question]- SIT7. Nonparametric (distribution-free) tests and their parametric counterparts
> Rank- or sign-based tests used when normality fails or data are ordinal: **Wilcoxon signed-rank** (replaces one-sample or paired $t$), **Mann-Whitney $U$** (replaces two-sample independent $t$), and **Kruskal-Wallis $H$** (replaces one-way ANOVA).

> [!question]- SIT8. Ordinary Least Squares (OLS) and residual $e_i$
> **OLS** chooses intercept $b_0$ and slope $b_1$ to minimize the sum of squared vertical **residuals** $\text{SSE} = \sum e_i^2 = \sum (y_i - \hat{y}_i)^2$. The fitted line always passes through $(\bar{x}, \bar{y})$ and satisfies $\sum e_i = 0$.

> [!question]- SIT9. Multicollinearity and Variance Inflation Factor (VIF)
> **Multicollinearity** is strong linear correlation among predictors in multiple regression, which inflates standard errors and destabilizes individual slopes $b_j$. **VIF** $= 1/(1 - R_j^2)$ diagnoses it ($> 5$ moderate concern, $> 10$ severe).

> [!question]- SIT10. Analysis of Variance (ANOVA) and Tukey's HSD
> **ANOVA** compares between-group variance ($\text{MSTR}$) to within-group noise ($\text{MSE}$) in a single $F$-test for $k \ge 3$ means. **Tukey's HSD** is the balanced post-hoc threshold that identifies which specific pairs of means differ at familywise level $\alpha$.

> [!question]- SIT11. Three core pillars of Design of Experiments (DOE)
> **Randomization** averages out uncontrolled time drift; **replication** enables direct estimation of pure error ($\text{MSE}$); **blocking** pulls known nuisance variation out of $\text{SSE}$ into $\text{SS}_{\text{Blocks}}$ to sharpen the $F$-test.

> [!question]- SIT12. Common-cause vs. special-cause variation in SPC
> **Common-cause variation** is inherent background noise present in an in-control process (adjusting for it is tampering and increases variance). **Special-cause variation** comes from assignable disturbances (chipped tool, loose fixture) that Shewhart charts flag.


## Theory check

> [!question]- SIC1. How many times larger must the sample size $n$ be to cut the standard error $\sigma_{\bar{X}}$ in half (or to one-fourth)?
> Because $\sigma_{\bar{X}} = \sigma/\sqrt{n}$, cutting the standard error by a factor of $2$ requires $2^2 = 4$ times as many specimens, and cutting it by a factor of $4$ requires $4^2 = 16$ times as many specimens.

> [!question]- SIC2. Once a 95% confidence interval $[48.2, 51.8]$ kN is computed, is there a 95% probability that the true mean $\mu$ lies inside it?
> No. Both the computed interval and $\mu$ are fixed, so $\mu$ is either inside or outside. The 95% applies to the long-run capture rate of the interval-building procedure across repeated random samples.

> [!question]- SIC3. How does a two-sided $100(1-\alpha)\%$ CI connect to a two-tailed hypothesis test, and why is the $p$-value not $P(H_0\text{ is true})$?
> By CI-to-test duality, a two-tailed test of $H_0: \theta = \theta_0$ at level $\alpha$ rejects $H_0$ if and only if $\theta_0$ falls outside the $100(1-\alpha)\%$ CI. The $p$-value is $P(\text{data as extreme or more} \mid H_0\text{ true})$, not the probability that $H_0$ itself is true.

> [!question]- SIC4. For a fixed sample size $n$, what happens to $\beta$ and power if you tighten $\alpha$ from $0.05$ to $0.01$? Why can a tiny $p$-value still be practically unimportant?
> Tightening $\alpha$ shrinks the rejection region, which increases Type II error $\beta$ and reduces power ($1 - \beta$). With huge $n$, a tiny shift far smaller than engineering tolerances can still yield $p < 0.001$, so always check the CI for practical magnitude.

> [!question]- SIC5. Why is a paired $t$-test much more powerful than an unpaired two-sample $t$-test on matched units, and why does a one-sample proportion test use $p_0$ in the denominator?
> Pairing blocks out unit-to-unit baseline variation so $s_d$ reflects only within-pair noise rather than total spread. A proportion hypothesis test assumes $H_0: p = p_0$ is true, so the null standard error is $\sqrt{p_0(1-p_0)/n}$ (unlike a CI, which uses $\hat{p}$).

> [!question]- SIC6. Why are Pearson $\chi^2$ goodness-of-fit and contingency tests always right-tailed, and what two validity mistakes invalidate $\chi^2_0$?
> Every term $(O - E)^2/E$ is squared and nonnegative, so any departure from $H_0$ pushes $\chi^2_0$ upward into the right tail. Plugging in percentages instead of raw counts or having expected cell counts $E_i < 5$ (without merging bins) invalidates the test.

> [!question]- SIC7. In simple linear regression, why is the prediction interval (PI) at $x_0$ always wider than the confidence interval (CI) for the mean response, even as $n \to \infty$?
> As $n \to \infty$, the CI shrinks toward zero as the true line is pinned down, while the PI approaches $\pm z_{\alpha/2}\sigma$ because of the extra $1 +$ under the radical representing the irreducible noise $\varepsilon_0$ of a single new run.

> [!question]- SIC8. A multiple regression model has high $R^2$ and a highly significant global $F$-test, yet none of the individual partial $t$-tests is significant. What is the diagnosis, and why use $R^2_{\text{adj}}$ for model selection?
> This is the classic signature of severe multicollinearity ($\text{VIF}_j > 10$): overlapping predictors explain $y$ jointly but no single predictor shows unique effect with others fixed. Raw $R^2$ never decreases when variables are added, whereas $R^2_{\text{adj}}$ increases only when a new predictor has $|t_0| > 1$.

> [!question]- SIC9. Why use one-way ANOVA instead of running all pairwise $t$-tests, and what do parallel vs. crossing lines mean on a $2^2$ factorial interaction plot?
> Running $m$ separate $t$-tests at $\alpha$ inflates the familywise false-alarm rate to $1 - (1-\alpha)^m$ (26.5% for 4 groups). On a $2^2$ interaction plot, parallel lines indicate zero interaction ($AB \approx 0$), whereas non-parallel or crossing lines mean the effect of Factor $A$ depends on the level of Factor $B$.

> [!question]- SIC10. Why must you check the $R$ chart before the $\bar{X}$ chart, why must you never plot LSL/USL on an $\bar{X}$ chart, and how do you fix $C_p = 1.80$ with $C_{pk} = 0.85$?
> The $\bar{X}$ limits use $\bar{R}$, so an unstable $R$ chart invalidates them; LSL/USL apply to individual parts ($\sigma$) while $\bar{X}$ limits apply to subgroup means ($\sigma/\sqrt{n}$). High $C_p$ with low $C_{pk}$ means tight spread but an off-center mean, fixed immediately by re-centering the tool offset to $(\text{USL} + \text{LSL})/2$.
