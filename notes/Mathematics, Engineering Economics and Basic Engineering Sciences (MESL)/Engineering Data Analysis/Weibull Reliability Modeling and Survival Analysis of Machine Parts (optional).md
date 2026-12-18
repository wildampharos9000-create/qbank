---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Weibull Reliability Modeling and Survival Analysis of Machine Parts (optional)"
subtopic:
  - Reliability functions & hazard rates
  - Two- and three-parameter Weibull modeling
  - Censoring, survival analysis & parameter estimation
  - System reliability, maintenance & bearing life
concepts:
  - reliability function, unreliability CDF and instantaneous hazard rate
  - cumulative hazard function and bathtub curve regimes
  - two-parameter and three-parameter Weibull distribution
  - Weibull shape parameter beta, characteristic life eta and threshold gamma
  - B10 life, median life B50 and mean time to failure (MTTF)
  - right censoring (Type I, Type II, random suspensions), left and interval censoring
  - Kaplan-Meier product-limit estimator, Greenwood standard error and Nelson-Aalen estimator
  - Weibull probability plotting, Benard median ranks and adjusted ranks for suspensions
  - rank regression (RRY vs RRX) and maximum likelihood estimation (MLE)
  - Weibayes one-parameter analysis and zero-failure substantiation testing
  - series, active parallel and k-out-of-n system reliability
  - competing failure modes analysis
  - ISO 281 rolling bearing rating life and Shigley 3-parameter Weibull bearing equation
  - age-based preventive replacement optimization
  - accelerated life testing (Inverse Power Law and Arrhenius models)
sources:
  - "Walpole, Myers, Myers & Ye, Probability & Statistics for Engineers & Scientists, 9th ed., Sec. 6.10"
  - "Abernethy, The New Weibull Handbook, 5th ed. (2006), Ch. 1-6"
  - "O'Connor & Kleyner, Practical Reliability Engineering, 5th ed. (Wiley, 2012), Ch. 2-4, 6"
  - "Meeker, Escobar & Pascual, Statistical Methods for Reliability Data, 2nd ed. (Wiley, 2022), Ch. 1-4, 8, 19"
  - "Budynas & Nisbett, Shigley's Mechanical Engineering Design, 11th ed. (McGraw-Hill, 2020), Ch. 11"
  - "ISO 281:2007, Rolling bearings - Dynamic load ratings and rating life"
  - "IEC 61649:2008, Weibull analysis"
status: unread
board-subject: MESL
tags:
  - engineering-data-analysis
  - weibull-analysis
  - reliability-engineering
  - survival-analysis
  - optional
  - reading-pack
needs:
  - "[[Statistical inference, regression & DOE]]"
---
# Weibull Reliability Modeling and Survival Analysis of Machine Parts (optional)

> [!abstract] Overview
> - **Section 1** defines the core reliability functions $R(t)$, $F(t)$, $f(t)$, instantaneous hazard rate $h(t)$, cumulative hazard $H(t)$, and the bathtub curve, contrasting memoryless exponential lifetimes with mechanical wear-out (Worked Example 1).
> - **Section 2** derives the two-parameter and three-parameter Weibull distributions from weakest-link physics, interprets the shape parameter $\beta$, characteristic life $\eta$, and minimum-life threshold $\gamma$, and computes $B_p$ lives and MTTF (Worked Example 2).
> - **Section 3** classifies censored life data (Type I, Type II, and random suspensions) and builds the nonparametric Kaplan-Meier survival curve with Greenwood confidence bounds and the Nelson-Aalen cumulative hazard (Worked Example 3).
> - **Section 4** linearizes the Weibull CDF onto probability paper, applies Benard's median ranks and adjusted ranks for suspended units, and fits $\hat{\beta}$ and $\hat{\eta}$ by Median Rank Regression (Worked Examples 4 and 5).
> - **Section 5** extends Maximum Likelihood Estimation (MLE) to right-censored lifetimes, introduces Weibayes analysis for zero-failure substantiation tests, and compares goodness-of-fit criteria (Worked Example 6).
> - **Section 6** aggregates part reliabilities into series, active parallel, and $k$-out-of-$n$ systems and separates competing failure modes using suspension analysis (Worked Example 7).
> - **Section 7** connects reliability modeling to mechanical design through ISO 281 bearing rating life and Shigley's three-parameter Weibull bearing equation (Worked Example 8).
> - **Section 8** applies Weibull life models to age-based preventive maintenance optimization and Accelerated Life Testing via the Inverse Power Law and Arrhenius relations (Worked Example 9).

**Sources.** Walpole, Myers, Myers & Ye, *Probability & Statistics for Engineers & Scientists*, 9th ed., Sec. 6.10 (`Walpole 9e`); Abernethy, *The New Weibull Handbook*, 5th ed. (`Abernethy 5e`); O'Connor & Kleyner, *Practical Reliability Engineering*, 5th ed. (`O'Connor & Kleyner 5e`); Meeker, Escobar & Pascual, *Statistical Methods for Reliability Data*, 2nd ed. (`Meeker 2e`); Budynas & Nisbett, *Shigley's Mechanical Engineering Design*, 11th ed., Ch. 11 (`Shigley 11e`); `ISO 281:2007`; `IEC 61649:2008`.

**How to read this pack.** Sections 1 and 2 establish the mathematical language of survival and Weibull models; read them first because every later section reuses $R(t)$, $h(t)$, $\beta$, and $\eta$. Sections 3 to 5 cover extracting reliability parameters from messy test and field data (Kaplan-Meier, Weibull probability plotting, MLE, and Weibayes). Sections 6 to 8 apply those models to multi-part machines, rolling bearings, maintenance scheduling, and accelerated testing. Finish with the Self-checks and the Board-Exam Solving Guide.

**Assumed background.** Sampling distributions, confidence intervals, Maximum Likelihood Estimation (MLE), and Ordinary Least Squares (OLS) linear regression from [[Statistical inference, regression & DOE]]. Note a notation change from that pack: in reliability engineering, $\beta$ denotes the **Weibull shape parameter** (not Type II error probability or a regression slope), while $\eta$ denotes the **characteristic life** (scale parameter).

## 1. Reliability, unreliability, and the hazard function

When you test a batch of shaft diameters on a CNC lathe, the measurements cluster symmetrically around a target mean, so a normal distribution models them cleanly. Machine lifetimes behave differently. A bearing, gear tooth, or mechanical seal cannot fail at negative operating hours, and most mechanical failure mechanisms produce heavily skewed life distributions where a few parts fail early while others run for years. Even more critically, an engineer needs to know whether an old component is **more likely to fail in the next hour** than a brand-new one. Standard probability density curves hide that aging behavior; the **hazard function** exposes it directly.

### 1.1 The four equivalent reliability functions

Let the continuous random variable $T \ge 0$ denote the time (or cycles, revolutions, or kilometers) until a non-repairable component fails. Any lifetime distribution can be written in four mathematically equivalent ways:

> [!info] Reliability, unreliability, and hazard rate
> - **Unreliability (Cumulative Distribution Function, CDF), $F(t)$:** The probability that a component fails at or before time $t$: $F(t) = P(T \le t) = \int_0^t f(u)\,du$.
> - **Reliability (Survival Function), $R(t)$ or $S(t)$:** The probability that a component survives past time $t$ under stated operating conditions: $R(t) = P(T > t) = 1 - F(t) = \int_t^\infty f(u)\,du$.
> - **Failure Probability Density Function (PDF), $f(t)$:** The unconditional failure rate per unit time at time $t$: $f(t) = \frac{dF(t)}{dt} = -\frac{dR(t)}{dt}$.
> - **Instantaneous Hazard Rate (Failure Rate), $h(t)$ or $\lambda(t)$:** The conditional failure rate at time $t$, given that the component has already survived up to time $t$:
> $$h(t) = \lim_{\Delta t \to 0} \frac{P(t < T \le t + \Delta t \mid T > t)}{\Delta t} = \frac{f(t)}{R(t)}$$
>
> Units: $F(t)$ and $R(t)$ are dimensionless probabilities in $[0, 1]$; $f(t)$ and $h(t)$ carry units of inverse time (such as $\text{h}^{-1}$, $\text{cycles}^{-1}$, or failures per $10^6\ \text{h}$). *(O'Connor & Kleyner 5e, Ch. 2; Meeker 2e, Ch. 2)*

Notice the physical meaning of $h(t)$: if you have $1000$ identical bearings that have already survived $5000\ \text{h}$, the expected number failing in the next small interval $\Delta t$ is approximately $1000 \cdot h(5000)\,\Delta t$. Because $f(t) = -dR/dt$, the hazard definition $h(t) = -\frac{1}{R(t)}\frac{dR(t)}{dt} = -\frac{d}{dt}[\ln R(t)]$ integrates directly from $0$ to $t$ (using $R(0) = 1$):

$$H(t) = \int_0^t h(u)\,du = -\ln R(t) \qquad \Longleftrightarrow \qquad R(t) = \exp\!\left[-\int_0^t h(u)\,du\right] = e^{-H(t)}$$

Here $H(t)$ is the **cumulative hazard function**. Knowing any one of $f(t)$, $F(t)$, $R(t)$, $h(t)$, or $H(t)$ determines all four of the others uniquely.

> [!tip] Quick fact
> **Conditional reliability (mission survival of an aged part).** If a part has already survived to age $t_0$, the probability that it survives an additional mission duration $\Delta t$ is:
> $$R(\Delta t \mid t_0) = P(T > t_0 + \Delta t \mid T > t_0) = \frac{R(t_0 + \Delta t)}{R(t_0)} = \exp\!\left[-\int_{t_0}^{t_0+\Delta t} h(u)\,du\right]$$
> For a wearing-out machine part, $R(\Delta t \mid t_0) < R(\Delta t)$, meaning an older part is less reliable over the next $\Delta t$ hours than a new one. *(O'Connor & Kleyner 5e, Ch. 2)*

Two summary metrics appear in almost every mechanical specification:

1. **Mean Time to Failure (MTTF):** The expected lifetime of a non-repairable part. Integrating by parts gives a compact shortcut that avoids differentiating $R(t)$:
   $$\text{MTTF} = E[T] = \int_0^\infty t\,f(t)\,dt = \int_0^\infty R(t)\,dt$$
   *(For repairable systems that are returned to service after repair, the corresponding metric is Mean Time Between Failures, **MTBF**.)*
2. **$B_p$ life (or $L_p$ life):** The operating age by which $p\%$ of the population has failed, so $F(B_p) = p/100$ and $R(B_p) = 1 - p/100$. Mechanical designers rarely design to MTTF because roughly half the parts have already failed by the mean. Instead, specifications target **$B_{10}$ life** (10% failed, 90% surviving) or **$B_1$ life** (1% failed, 99% surviving). The median life is **$B_{50}$**.

### 1.2 The bathtub curve and the exponential special case

Across a population of mechanical assemblies, plotting $h(t)$ over operating life typically produces three distinct regimes, known as the **bathtub curve**:

![[weibull-01-bathtub-curve.webp|520]]
*The reliability bathtub curve: superposition of decreasing infant-mortality hazard, constant random-failure hazard, and increasing wear-out hazard. Computed from standard hazard regimes (O'Connor & Kleyner 5e, Ch. 2).*

1. **Infant mortality (Decreasing Failure Rate, DFR):** Early failures caused by casting porosity, heat-treatment cracks, misalignment during installation, or defective seals. As weak units fail and are removed, the remaining population's hazard rate drops. Burn-in or run-in testing screens out this region before delivery.
2. **Useful life (Constant Failure Rate, CFR):** After defects are screened out and before wear sets in, failures occur from random external overloads or human error at a constant rate $h(t) = \lambda$. Integrating $h(t) = \lambda$ yields the **exponential distribution**:
   $$R(t) = e^{-\lambda t}, \qquad f(t) = \lambda e^{-\lambda t}, \qquad \text{MTTF} = \frac{1}{\lambda}$$
   Because $R(\Delta t \mid t_0) = e^{-\lambda(t_0 + \Delta t)} / e^{-\lambda t_0} = e^{-\lambda \Delta t} = R(\Delta t)$, the exponential model is **memoryless**: an unfailed component is statistically as good as new. Scheduled replacement during the CFR phase wastes good parts without reducing failure risk.
3. **Wear-out (Increasing Failure Rate, IFR):** Accumulated fatigue damage, abrasive wear, corrosion, or creep causes $h(t)$ to climb steadily. Preventive replacement before the steep rise in $h(t)$ reduces unplanned breakdowns.

> [!tip] Quick fact
> **Exponential MTTF trap.** For a constant-hazard (exponential) component, reliability at $t = \text{MTTF} = 1/\lambda$ is $R(\text{MTTF}) = e^{-1} \approx 0.3679$ (36.8% surviving, 63.2% failed). Reaching MTTF does **not** mean 50% of units survive; the median life is shorter, $B_{50} = (\ln 2)/\lambda \approx 0.693\,\text{MTTF}$. *(Walpole 9e, Sec. 6.6; O'Connor & Kleyner 5e, Ch. 2)*

> [!example] Worked Example 1. Comparing constant-hazard and wear-out seal lifetimes
> Two candidate mechanical shaft seals are evaluated for a centrifugal pump. Seal A fails from random pressure spikes with a constant hazard rate $h_A(t) = 1.25 \times 10^{-4}\ \text{h}^{-1}$. Seal B suffers progressive abrasive face wear with a linearly increasing hazard rate $h_B(t) = 2.0 \times 10^{-8}\,t\ \text{h}^{-1}$ (where $t$ is in hours).
> (a) Find the reliability of each seal at $t = 2000\ \text{h}$.
> (b) If each seal has already operated cleanly for $2000\ \text{h}$, find the conditional reliability of surviving an additional $1000\ \text{h}$.
>
> **Basis:** Standard reliability relations $H(t) = \int_0^t h(u)\,du$, $R(t) = e^{-H(t)}$, and $R(\Delta t \mid t_0) = R(t_0 + \Delta t)/R(t_0)$. *(Adapted from O'Connor & Kleyner 5e, Ch. 2)*
>
> **Step 1. Reliability at $t = 2000\ \text{h}$ for Seal A (constant hazard)**
> $$H_A(2000) = \int_0^{2000} (1.25 \times 10^{-4}\ \text{h}^{-1})\,du = (1.25 \times 10^{-4}\ \text{h}^{-1})(2000\ \text{h}) = 0.2500$$
> $$R_A(2000) = e^{-0.2500} = 0.7788$$
>
> **Step 2. Reliability at $t = 2000\ \text{h}$ for Seal B (linear wear-out hazard)**
> $$H_B(t) = \int_0^t (2.0 \times 10^{-8}\ \text{h}^{-2})\,u\,du = (1.0 \times 10^{-8}\ \text{h}^{-2})\,t^2$$
> $$H_B(2000) = (1.0 \times 10^{-8}\ \text{h}^{-2})(2000\ \text{h})^2 = 0.0400$$
> $$R_B(2000) = e^{-0.0400} = 0.9608$$
>
> **Step 3. Conditional reliability for an additional $1000\ \text{h}$ after $t_0 = 2000\ \text{h}$**
> For Seal A (memoryless exponential):
> $$R_A(1000 \mid 2000) = \exp\!\left[-(1.25 \times 10^{-4}\ \text{h}^{-1})(1000\ \text{h})\right] = e^{-0.1250} = 0.8825$$
> For Seal B, first compute $R_B(3000)$:
> $$H_B(3000) = (1.0 \times 10^{-8}\ \text{h}^{-2})(3000\ \text{h})^2 = 0.0900 \implies R_B(3000) = e^{-0.0900} = 0.9139$$
> $$R_B(1000 \mid 2000) = \frac{R_B(3000)}{R_B(2000)} = \frac{0.9139}{0.9608} = e^{-(0.0900 - 0.0400)} = e^{-0.0500} = 0.9512$$
> Notice that a brand-new Seal B has $R_B(1000) = e^{-0.0100} = 0.9900$, whereas the 2000-hour-old Seal B drops to $0.9512$ over the same 1000-hour window because its hazard rate has climbed to $h_B(2000) = 4.00 \times 10^{-5}\ \text{h}^{-1}$.
>
> > [!success] Answer
> > (a) $R_A(2000\ \text{h}) = 0.7788$ (77.9%), $R_B(2000\ \text{h}) = 0.9608$ (96.1%).
> > (b) $R_A(1000 \mid 2000) = 0.8825$ (88.3%), $R_B(1000 \mid 2000) = 0.9512$ (95.1%).

## 2. The two-parameter and three-parameter Weibull distributions

In 1951, Swedish engineer Waloddi Weibull published a remarkably flexible probability distribution grounded in **weakest-link physics**. Picture a steel tensile specimen, a ball bearing raceway, or a gear tooth fillet as a chain made of $N$ microscopic volume elements, each containing tiny inclusions or grain-boundary flaws. The entire part fails as soon as the **single weakest element** fractures. Extreme-value theory shows that the minimum of a large number of independent, positive flaw strengths converges to one of a small family of limiting distributions, and the Weibull distribution is the bounded-below extreme-value model for positive lifetimes.

### 2.1 Two-parameter Weibull equations and physical meaning of $\beta$ and $\eta$

The **two-parameter Weibull distribution** models lifetimes starting at $t = 0$ using a dimensionless **shape parameter** $\beta > 0$ (also written $m$ or $k$ in some texts) and a **scale parameter** or **characteristic life** $\eta > 0$ (also written $\theta$ or $\alpha$):

> [!info] Two-parameter Weibull distribution
> For $t \ge 0$, shape $\beta > 0$, and scale $\eta > 0$:
> $$R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \qquad F(t) = 1 - \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right]$$
> $$f(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1} \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \qquad h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$$
> $$H(t) = \left(\frac{t}{\eta}\right)^\beta$$
>
> Units: $\beta$ is dimensionless; $\eta$ has the same time or cycle units as $t$. *(Walpole 9e, Sec. 6.10, pp. 203-206; Abernethy 5e, Ch. 2; IEC 61649:2008)*

Two properties make the Weibull parameterization intuitive for mechanical engineers:

1. **Why $\eta$ is called the characteristic life:** Substitute $t = \eta$ into $R(t)$ and $F(t)$. Regardless of the value of $\beta$, $(t/\eta)^\beta = 1^\beta = 1$, so:
   $$R(\eta) = e^{-1} \approx 0.3679, \qquad F(\eta) = 1 - e^{-1} \approx 0.6321$$
   Every two-parameter Weibull population loses **63.2% of its units by $t = \eta$**. Increasing $\eta$ stretches the time axis without changing the shape of the failure mechanism.
2. **How $\beta$ diagnoses the physical failure mode:** Look at the exponent $\beta - 1$ in the hazard function $h(t) = (\beta/\eta)(t/\eta)^{\beta - 1}$. The value of $\beta$ identifies the active failure regime on the bathtub curve:

| Shape parameter $\beta$ | Hazard behavior $h(t)$ | Physical failure interpretation | Typical mechanical examples |
|---|---|---|---|
| $0 < \beta < 1$ | Decreasing (DFR) | Infant mortality; manufacturing or assembly defects | Defective welds, bad lubrication fill, improper bearing press-fit |
| $\beta = 1$ | Constant (CFR) | Random external shocks; exponential distribution | Foreign-object impact, random overload, maintenance errors |
| $1 < \beta < 2$ | Slowly increasing (IFR) | Early wear-out; subsurface fatigue initiation | Rolling-element bearings ($\beta \approx 1.1\text{ to }1.5$), seals |
| $\beta = 2$ | Linearly increasing | Rayleigh distribution; steady progressive wear | Abrasive sliding wear, uniform shaft seal wear |
| $2 < \beta < 4$ | Accelerating wear-out | Low-cycle/high-cycle fatigue, gear tooth pitting | Helical gears ($\beta \approx 2.0\text{ to }3.0$), shafts, springs |
| $\beta \approx 3.44$ | Symmetric bell PDF | Approximates a normal distribution (zero skewness) | Tightly controlled fatigue batches |
| $\beta > 4$ | Rapid wear-out | Steep aging cliff; narrow failure band | Corrosion perforation, brake linings, turbine blade creep |

![[weibull-02-pdf-hazard-shapes.webp|560]]
*Effect of the Weibull shape parameter $\beta$ on the probability density $f(t)$ (left) and instantaneous hazard rate $h(t)$ (right) at fixed characteristic life $\eta = 1000\ \text{h}$. Computed from the 2-parameter Weibull equations.*

> [!tip] Quick fact
> **Notation cross-check with Walpole 9e.** Walpole 9e (Sec. 6.10, p. 203) writes the Weibull PDF as $f(x) = \alpha \beta x^{\beta - 1} e^{-\alpha x^\beta}$. Comparing exponents with the engineering form $(t/\eta)^\beta$ shows the exact conversion: $\alpha_{\text{Walpole}} = \eta^{-\beta}$, or $\eta = \alpha_{\text{Walpole}}^{-1/\beta}$. Always check whether a textbook uses $\eta$ (scale in time units) or $\alpha = \eta^{-\beta}$ before plugging into formulas. *(Walpole 9e, Sec. 6.10, p. 203)*

### 2.2 Moments, quantiles ($B_p$ life), and the three-parameter Weibull

Inverting $F(B_p) = p$ (where $p$ is a decimal fraction, such as $p = 0.10$ for $B_{10}$) gives the closed-form **$B_p$ life**:

$$1 - \exp\!\left[-\left(\frac{B_p}{\eta}\right)^\beta\right] = p \implies B_p = \eta\,\left[-\ln(1 - p)\right]^{1/\beta}$$

For the **MTTF** and **variance**, substituting $u = (t/\eta)^\beta$ into $\int_0^\infty R(t)\,dt$ produces the Gamma function $\Gamma(z) = \int_0^\infty u^{z-1} e^{-u}\,du$:

$$\text{MTTF} = \eta\,\Gamma\!\left(1 + \frac{1}{\beta}\right), \qquad \sigma^2 = \eta^2 \left[\Gamma\!\left(1 + \frac{2}{\beta}\right) - \Gamma^2\!\left(1 + \frac{1}{\beta}\right)\right]$$

For $\beta > 1$, $\Gamma(1 + 1/\beta)$ stays close to $0.89$ (reaching a minimum of $0.8856$ near $\beta \approx 2.16$), so the MTTF of a wearing-out Weibull part is typically **88% to 92% of $\eta$**.

When physical degradation requires an incubation period before any failure can occur (for example, the cycles needed for a microscopic fatigue crack to nucleate and reach critical length, or the minimum time for corrosion to penetrate a pipe wall), a **three-parameter Weibull** adds a **location (threshold) parameter** $\gamma$ (also written $t_0$ or $x_0$):

> [!info] Three-parameter Weibull distribution
> For $t \ge \gamma$, shape $\beta > 0$, scale $\eta > 0$, and failure-free minimum life $\gamma$:
> $$R(t) = \exp\!\left[-\left(\frac{t - \gamma}{\eta}\right)^\beta\right], \qquad h(t) = \frac{\beta}{\eta}\left(\frac{t - \gamma}{\eta}\right)^{\beta - 1}$$
> $$B_p = \gamma + \eta\,[-\ln(1 - p)]^{1/\beta}, \qquad \text{MTTF} = \gamma + \eta\,\Gamma\!\left(1 + \frac{1}{\beta}\right)$$
>
> For $t < \gamma$, $R(t) = 1$ and $f(t) = 0$. Note: some texts (including Shigley 11e for bearings) define $\theta$ as the total characteristic age measured from $t = 0$, so the scale denominator becomes $(\theta - \gamma)$ rather than $\eta$. *(Abernethy 5e, Ch. 3; Shigley 11e, Ch. 11)*

> [!example] Worked Example 2. Life metrics for a helical gear tooth (2-parameter Weibull)
> Endurance testing of hardened steel helical gears yields a two-parameter Weibull fatigue life with $\beta = 2.4$ and $\eta = 18{,}000\ \text{h}$ at rated torque.
> Compute: (a) reliability $R(8000\ \text{h})$ and hazard rate $h(8000\ \text{h})$; (b) $B_{10}$ life, median life $B_{50}$, and MTTF; (c) conditional reliability of surviving from $8000\ \text{h}$ to $12{,}000\ \text{h}$.
>
> **Basis:** Two-parameter Weibull equations; $\Gamma(1 + 1/2.4) = \Gamma(1.4167) = 0.8865$. *(Board-style design example following Abernethy 5e, Ch. 2)*
>
> **Step 1. Reliability and hazard rate at $t = 8000\ \text{h}$**
> $$R(8000) = \exp\!\left[-\left(\frac{8000\ \text{h}}{18{,}000\ \text{h}}\right)^{2.4}\right] = \exp\!\left[-(0.4444)^{2.4}\right] = e^{-0.1428} = 0.8669$$
> $$h(8000) = \frac{2.4}{18{,}000\ \text{h}}\left(\frac{8000\ \text{h}}{18{,}000\ \text{h}}\right)^{1.4} = (1.333 \times 10^{-4}\ \text{h}^{-1})(0.3213) = 4.28 \times 10^{-5}\ \text{h}^{-1}$$
>
> **Step 2. $B_{10}$ life, median life $B_{50}$, and MTTF**
> $$B_{10} = (18{,}000\ \text{h})\,[-\ln(0.90)]^{1/2.4} = (18{,}000\ \text{h})(0.10536)^{0.4167} = 7048\ \text{h}$$
> $$B_{50} = (18{,}000\ \text{h})\,[-\ln(0.50)]^{1/2.4} = (18{,}000\ \text{h})(0.69315)^{0.4167} = 15{,}451\ \text{h}$$
> $$\text{MTTF} = (18{,}000\ \text{h})\,\Gamma(1.4167) = (18{,}000\ \text{h})(0.88648) = 15{,}957\ \text{h}$$
>
> **Step 3. Conditional reliability for an additional $4000\ \text{h}$ given survival to $8000\ \text{h}$**
> $$R(12{,}000) = \exp\!\left[-\left(\frac{12{,}000\ \text{h}}{18{,}000\ \text{h}}\right)^{2.4}\right] = \exp\!\left[-(0.6667)^{2.4}\right] = e^{-0.3779} = 0.6853$$
> $$R(4000 \mid 8000) = \frac{R(12{,}000)}{R(8000)} = \frac{0.6853}{0.8669} = 0.7905$$
>
> > [!success] Answer
> > (a) $R(8000\ \text{h}) = 0.8669$ (86.7%), $h(8000\ \text{h}) = 4.28 \times 10^{-5}\ \text{h}^{-1}$.
> > (b) $B_{10} = 7048\ \text{h}$, $B_{50} = 15{,}451\ \text{h}$, $\text{MTTF} = 15{,}957\ \text{h}$.
> > (c) $R(4000 \mid 8000) = 0.7905$ (79.1%).

## 3. Censoring and nonparametric survival analysis (Kaplan-Meier)

In a textbook statistics problem from [[Statistical inference, regression & DOE]], every sample observation is a complete number. Reliability engineering rarely has that luxury. Suppose you put 20 pump bearings on a test stand and budget 1000 hours of rig time: 11 bearings spall before 1000 hours, while 9 are still spinning smoothly when you shut down the rig. Or in a power plant, 3 pumps are pulled out for scheduled overhaul before their seals leak. Throwing those unfailed units away biases your estimated life sharply downward, because you discarded the longest-lived hardware. **Survival analysis** keeps the partial information inside every unfailed unit through **censoring**.

### 3.1 Censoring taxonomy

> [!info] Censored observations (suspensions)
> A lifetime observation is **censored** when its exact failure time is not observed, only a bound or interval containing it:
> - **Right censoring (suspension):** The unit was still operating without failure when observation ended at time $t_c$, so its true failure time satisfies $T > t_c$. Right censoring comes in three forms:
>   - **Type I (time-terminated):** Test stops at a fixed clock time $T_0$; the number of failures $r$ is random.
>   - **Type II (failure-terminated):** Test stops as soon as a pre-selected number $r$ of units fail; the test duration $t_{(r)}$ is random.
>   - **Random (multiply censored):** Units leave observation at staggered times due to preventive removals, field retirement, or unrelated failure modes.
> - **Left censoring:** The unit is found already failed at its first inspection time $t_1$, so $T \le t_1$.
> - **Interval censoring (readout data):** The unit was working at inspection $t_{k-1}$ and found failed at $t_k$, so $t_{k-1} < T \le t_k$.
>
> *(Meeker 2e, Ch. 2; Abernethy 5e, Ch. 2)*

### 3.2 Kaplan-Meier (Product-Limit) estimator and Greenwood's variance

Before assuming a Weibull or lognormal curve, plot a **nonparametric survival curve** that lets the data speak without a parametric assumption. The **Kaplan-Meier (Product-Limit) estimator** updates the estimated survival probability $\hat{S}(t)$ only at exact observed failure times $t_1 < t_2 < \dots < t_m$, while removing right-censored units from the risk set $n_i$ immediately **after** their censoring time:

> [!info] Kaplan-Meier (Product-Limit) estimator and Greenwood standard error
> At each distinct failure time $t_i$, let $n_i$ be the number of units still operating and uncensored just prior to $t_i$ (the **risk set**), and let $d_i$ be the number of failures occurring at $t_i$. Then:
> $$\hat{S}(t) = \prod_{t_i \le t} \left(1 - \frac{d_i}{n_i}\right)$$
> The standard error of $\hat{S}(t)$ is estimated by **Greenwood's formula**:
> $$\widehat{\text{SE}}[\hat{S}(t)] = \hat{S}(t) \sqrt{\sum_{t_i \le t} \frac{d_i}{n_i (n_i - d_i)}}$$
> A linear $100(1-\alpha)\%$ pointwise confidence interval is $\hat{S}(t) \pm z_{\alpha/2}\,\widehat{\text{SE}}[\hat{S}(t)]$ (clipped to $[0, 1]$). *(Meeker 2e, Ch. 3; O'Connor & Kleyner 5e, Ch. 4)*

Look at how the risk set $n_i$ works: if a failure and a censoring event occur at the exact same timestamp, the standard convention treats the failure as occurring just **before** the censoring, so the censored unit stays in $n_i$ at that timestamp and drops out for the next timestamp. A close companion is the **Nelson-Aalen estimator** of cumulative hazard:

$$\hat{H}_{\text{NA}}(t) = \sum_{t_i \le t} \frac{d_i}{n_i}$$

Plotting $\ln \hat{H}_{\text{NA}}(t)$ against $\ln t$ gives a fast nonparametric check for whether a two-parameter Weibull model fits (a straight line of slope $\beta$).

> [!tip] Quick fact
> **Kaplan-Meier jump rule.** $\hat{S}(t)$ is a right-continuous step function that drops **only** at observed failure times. A censored unit (suspension) never lowers $\hat{S}(t)$ at its censoring time; instead, it shrinks the denominator $n_i$ for all subsequent failures so later step drops are larger. *(Meeker 2e, Ch. 3)*

![[weibull-03-kaplan-meier-step.webp|520]]
*Kaplan-Meier step survival curve $\hat{S}(t)$, 95% Greenwood confidence band, and right-censored suspension markers for the 10-seal field study in Worked Example 3.*

> [!example] Worked Example 3. Kaplan-Meier survival curve for mechanical shaft seals
> Ten identical mechanical seals are installed on plant process pumps and tracked for 30 months. Observed lifetimes (in months) are: $4, 7, 9^+, 12, 15, 18^+, 20, 24^+, 26, 30^+$, where a superscript $+$ indicates a right-censored suspension (pump shut down or still running without seal leakage).
> Construct the Kaplan-Meier survival table, compute the Greenwood standard error and 95% confidence interval at $t = 20\ \text{months}$, and estimate the median survival time $B_{50}$.
>
> **Basis:** Kaplan-Meier product-limit formula, Greenwood variance, and $z_{0.025} = 1.96$ from [[Statistical inference, regression & DOE]]. *(Board-style survival analysis example following Meeker 2e, Ch. 3)*
>
> **Step 1. Order events and track the risk set $n_i$**
> Start with $n = 10$. Every event (failure or suspension) reduces $n_i$ by 1 for the next timestamp, but $\hat{S}(t)$ updates only when $d_i = 1$:
>
> | Time $t_i$ (mo) | Status | At risk $n_i$ | Failures $d_i$ | $1 - d_i/n_i$ | $\hat{S}(t_i)$ | $\frac{d_i}{n_i(n_i-d_i)}$ | $\widehat{\text{SE}}[\hat{S}]$ | $\hat{H}_{\text{NA}}(t_i)$ |
> |---:|---|---:|---:|---:|---:|---:|---:|---:|
> | 4 | Failed | 10 | 1 | 0.9000 | 0.9000 | 0.01111 | 0.0949 | 0.1000 |
> | 7 | Failed | 9 | 1 | 0.8889 | 0.8000 | 0.01389 | 0.1265 | 0.2111 |
> | 9 | Censored ($+$) | 8 | 0 | - | 0.8000 | - | - | 0.2111 |
> | 12 | Failed | 7 | 1 | 0.8571 | 0.6857 | 0.02381 | 0.1515 | 0.3540 |
> | 15 | Failed | 6 | 1 | 0.8333 | 0.5714 | 0.03333 | 0.1638 | 0.5206 |
> | 18 | Censored ($+$) | 5 | 0 | - | 0.5714 | - | - | 0.5206 |
> | 20 | Failed | 4 | 1 | 0.7500 | 0.4286 | 0.08333 | 0.1743 | 0.7706 |
> | 24 | Censored ($+$) | 3 | 0 | - | 0.4286 | - | - | 0.7706 |
> | 26 | Failed | 2 | 1 | 0.5000 | 0.2143 | 0.50000 | 0.1748 | 1.2706 |
> | 30 | Censored ($+$) | 1 | 0 | - | 0.2143 | - | - | 1.2706 |
>
> **Step 2. Verify $\hat{S}(20)$ and Greenwood 95% CI at $t = 20\ \text{mo}$**
> $$\hat{S}(20) = \left(\frac{9}{10}\right)\left(\frac{8}{9}\right)\left(\frac{6}{7}\right)\left(\frac{5}{6}\right)\left(\frac{3}{4}\right) = 0.4286$$
> $$\sum_{t_i \le 20} \frac{d_i}{n_i(n_i - d_i)} = 0.01111 + 0.01389 + 0.02381 + 0.03333 + 0.08333 = 0.16547$$
> $$\widehat{\text{SE}}[\hat{S}(20)] = 0.4286 \sqrt{0.16547} = 0.1743$$
> $$\text{95\% CI at } 20\ \text{mo}: \; 0.4286 \pm 1.96(0.1743) = [0.0869,\; 0.7703]$$
>
> **Step 3. Read median survival time $B_{50}$**
> $\hat{S}(t)$ stays at $0.5714 > 0.50$ through $t = 19.99\ \text{mo}$ and drops to $0.4286 \le 0.50$ at $t = 20\ \text{mo}$, so the Kaplan-Meier median life is $\hat{B}_{50} = 20\ \text{months}$.
>
> > [!success] Answer
> > $\hat{S}(20\ \text{mo}) = 0.4286$ with $\widehat{\text{SE}} = 0.1743$ and 95% CI $[0.087,\; 0.770]$; median survival time $\hat{B}_{50} = 20\ \text{months}$.

## 4. Weibull probability plotting and Rank Regression (MRR)

A nonparametric step curve cannot extrapolate reliably to $B_1$ life or predict failure counts next year. To fit a parametric Weibull model from small test samples, engineers linearize the Weibull CDF onto a straight line and apply Ordinary Least Squares (OLS) regression from [[Statistical inference, regression & DOE]].

### 4.1 Double-logarithmic linearization and Benard's median ranks

Start with $1 - F(t) = \exp[-(t/\eta)^\beta]$. Take the natural logarithm of the reciprocal twice:

$$\ln\!\left[\frac{1}{1 - F(t)}\right] = \left(\frac{t}{\eta}\right)^\beta \implies \underbrace{\ln\!\left\{-\ln\!\left[1 - F(t)\right]\right\}}_{y} = \beta \underbrace{\ln t}_{x} - \beta \ln \eta$$

This is a straight line $y = m x + c$ where:
- **Slope:** $m = \beta$
- **Intercept:** $c = -\beta \ln \eta \implies \eta = \exp(-c / \beta)$
- **Characteristic life readout:** When $y = 0$, $-\ln(1 - F) = 1 \implies F = 1 - e^{-1} = 63.21\%$, and $x = \ln \eta$.

To plot $n$ observed failure times $t_{(1)} \le t_{(2)} \le \dots \le t_{(n)}$, we need an estimate of the cumulative unreliability $F_i$ at each rank $i$. Using $i/n$ fails because $F_n = 1.0$ makes $-\ln(1 - 1) = \infty$. Instead, reliability engineering uses **median ranks** (the 50th percentile of the order-statistic beta distribution), accurately approximated by **Benard's formula**:

> [!info] Benard's median rank approximation
> For a complete sample of $n$ failures ordered from smallest to largest ($i = 1, 2, \dots, n$):
> $$F_i \approx \frac{i - 0.3}{n + 0.4}$$
> Benard's approximation agrees with exact median-rank tables to within $0.003$ for $n \ge 5$ and avoids the $F_n = 1$ singularity. *(Abernethy 5e, Ch. 2; IEC 61649:2008)*

### 4.2 Rank Regression on Y (RRY) vs. Rank Regression on X (RRX)

In [[Statistical inference, regression & DOE]], OLS minimizes vertical residuals $\sum (y_i - \hat{y}_i)^2$ because $x$ is fixed and $y$ contains measurement error. In a Weibull plot, **time $x = \ln t$ is the random variable** while $y = \ln[-\ln(1 - F_i)]$ is a deterministic rank coordinate. That gives two linear regression choices:
- **Rank Regression on Y (RRY):** Regresses $y$ on $x$: $\hat{\beta}_{\text{RRY}} = S_{xy}/S_{xx}$, $\hat{\eta}_{\text{RRY}} = \exp[-(\bar{y} - \hat{\beta}\bar{x})/\hat{\beta}]$. Easy to compute on any scientific calculator.
- **Rank Regression on X (RRX):** Regresses $x$ on $y$ ($x = a_x + b_x y$): $\hat{\beta}_{\text{RRX}} = S_{yy}/S_{xy} = 1/b_x$, $\hat{\eta}_{\text{RRX}} = \exp(\bar{x} - b_x \bar{y})$. Recommended by Abernethy (`Abernethy 5e`, Ch. 5) for small complete samples ($n < 20$) because the random scatter lives along the horizontal time axis.

Notice that $\hat{\beta}_{\text{RRY}} / \hat{\beta}_{\text{RRX}} = r^2$, where $r$ is the Pearson correlation coefficient. When the data follow a clean Weibull line ($r > 0.98$), RRY and RRX give nearly identical estimates.

> [!tip] Quick fact
> **Reading curvature on a Weibull plot.**
> - **Straight line ($r^2 > 0.95$):** Single failure mode, two-parameter Weibull fits well.
> - **Concave downward (curves down at early times):** Suggests a positive failure-free minimum life $\gamma > 0$ (three-parameter Weibull). Subtracting $\gamma$ from each $t_i$ straightens the line.
> - **Dogleg or S-curve (two distinct slopes):** Suggests **mixed failure modes** (for example, early assembly defects plus late wear-out) or two different material batches. Split the data by failure mode before fitting. *(Abernethy 5e, Ch. 3)*

![[weibull-04-probability-plot.webp|520]]
*Linearized Weibull probability plot for the 6 failed bearings in Worked Example 4, showing Benard median ranks, RRY and RRX lines, and the $F = 63.2\%$ ($y = 0$) readout for $\hat{\eta}$.*

> [!example] Worked Example 4. Weibull parameter estimation by Median Rank Regression
> Six identical deep-groove ball bearings are run to spalling failure on an accelerated test rig (all failing by the same contact-fatigue mode). Failure times are: $420, 680, 890, 1120, 1380, 1750\ \text{h}$.
> Estimate $\hat{\beta}$, $\hat{\eta}$, and $B_{10}$ life using both RRY and RRX, and check linearity with $r^2$.
>
> **Basis:** Benard's median rank $F_i = (i - 0.3)/(n + 0.4)$ with $n = 6$; OLS formulas $S_{xx} = \sum(x_i - \bar{x})^2$, $S_{xy} = \sum(x_i - \bar{x})(y_i - \bar{y})$, $S_{yy} = \sum(y_i - \bar{y})^2$ from [[Statistical inference, regression & DOE]]. *(Adapted from Abernethy 5e, Ch. 2; IEC 61649:2008)*
>
> **Step 1. Compute median ranks and transformed coordinates $(x_i, y_i)$**
>
> | Rank $i$ | Time $t_i$ (h) | $F_i = \frac{i - 0.3}{6.4}$ | $x_i = \ln t_i$ | $y_i = \ln[-\ln(1 - F_i)]$ |
> |---:|---:|---:|---:|---:|
> | 1 | 420 | 0.10938 | 6.04025 | $-2.15562$ |
> | 2 | 680 | 0.26563 | 6.52209 | $-1.17527$ |
> | 3 | 890 | 0.42188 | 6.79122 | $-0.60154$ |
> | 4 | 1120 | 0.57813 | 7.02108 | $-0.14729$ |
> | 5 | 1380 | 0.73438 | 7.22984 | $+0.28192$ |
> | 6 | 1750 | 0.89063 | 7.46737 | $+0.79434$ |
>
> **Step 2. Compute summary sums of squares**
> $$\bar{x} = \frac{41.07186}{6} = 6.84531, \qquad \bar{y} = \frac{-3.00346}{6} = -0.50058$$
> $$S_{xx} = 1.32123, \qquad S_{xy} = 2.72444, \qquad S_{yy} = 5.61847$$
> $$r^2 = \frac{S_{xy}^2}{S_{xx}\,S_{yy}} = \frac{(2.72444)^2}{(1.32123)(5.61847)} = 0.9999 \quad (r = 1.0000)$$
>
> **Step 3. Fit parameters by RRY and RRX**
> For RRY ($y$ on $x$):
> $$\hat{\beta}_{\text{RRY}} = \frac{S_{xy}}{S_{xx}} = \frac{2.72444}{1.32123} = 2.0621$$
> $$\hat{c} = \bar{y} - \hat{\beta}_{\text{RRY}}\,\bar{x} = -0.50058 - (2.0621)(6.84531) = -14.6160$$
> $$\hat{\eta}_{\text{RRY}} = \exp\!\left(-\frac{-14.6160}{2.0621}\right) = e^{7.0879} = 1197.6\ \text{h}$$
> For RRX ($x$ on $y$):
> $$\hat{\beta}_{\text{RRX}} = \frac{S_{yy}}{S_{xy}} = \frac{5.61847}{2.72444} = 2.0623, \qquad \hat{\eta}_{\text{RRX}} = \exp\!\left(6.84531 - \frac{-0.50058}{2.0623}\right) = 1197.6\ \text{h}$$
>
> **Step 4. Compute $B_{10}$ life**
> $$\hat{B}_{10} = (1197.6\ \text{h})\,[-\ln(0.90)]^{1/2.062} = (1197.6\ \text{h})(0.3358) = 402.1\ \text{h}$$
>
> > [!success] Answer
> > $\hat{\beta} = 2.06$ (wear-out), $\hat{\eta} = 1198\ \text{h}$, $\hat{B}_{10} = 402\ \text{h}$, with $r^2 = 0.9999$ (RRY and RRX agree to four significant figures).

### 4.3 Adjusted median ranks for right-censored data (Johnson's method)

When suspensions occur between failures, you cannot assign simple integer ranks $i = 1, 2, 3, \dots$ to the failures because each suspended unit might have survived past some or all of the later failures. **Leonard Johnson's adjusted rank method** computes a non-integer **adjusted order number** $j_k$ for each failure:

1. Sort all $n$ units (both failures and suspensions) in ascending order of time.
2. Assign each item its **reverse rank** $R_{\text{rev}}$ (counting down from $n$ to $1$, which equals the number of items at or beyond that timestamp).
3. Whenever one or more suspensions precede a failure, compute a new **order increment**:
   $$\Delta = \frac{(n + 1) - j_{\text{prev}}}{1 + R_{\text{rev}}}$$
   where $j_{\text{prev}}$ is the adjusted order number of the previous failure ($0$ if none yet) and $R_{\text{rev}}$ is the reverse rank of the current failure (equal to the number of items beyond the suspended unit).
4. Set $j_k = j_{\text{prev}} + \Delta$, then plug $j_k$ into Benard's formula using the **total sample size** $n$ (failures plus suspensions): $F_k = (j_k - 0.3)/(n + 0.4)$.

> [!example] Worked Example 5. Adjusted median ranks for censored fatigue specimens
> Seven aluminum fatigue specimens are tested ($n = 7$); 5 fail (F) and 2 are suspended (S) due to grip slippage. Ordered cycle counts are: $310\text{ (F)}, 480\text{ (S)}, 590\text{ (F)}, 740\text{ (F)}, 860\text{ (S)}, 1020\text{ (F)}, 1250\text{ (F)}$ cycles.
> Compute Johnson's adjusted order numbers and Benard median ranks for all 5 failures, and report the RRX Weibull estimates.
>
> **Basis:** Johnson's adjusted order increment $\Delta = (n + 1 - j_{\text{prev}})/(1 + R_{\text{rev}})$ with $n = 7$, $F_k = (j_k - 0.3)/(7.4)$. *(Abernethy 5e, Ch. 2; IEC 61649:2008)*
>
> **Step 1. Compute increments and adjusted order numbers**
> - At $t = 310\text{ (F)}$ ($R_{\text{rev}} = 7$, no prior suspension): $\Delta = 1.0000$, $j_1 = 1.0000$, $F_1 = (1.0 - 0.3)/7.4 = 0.0946$.
> - At $t = 480\text{ (S)}$ ($R_{\text{rev}} = 6$): suspended; do not plot.
> - At $t = 590\text{ (F)}$ ($R_{\text{rev}} = 5$, follows suspension):
>   $$\Delta = \frac{(7 + 1) - 1.0000}{1 + 5} = \frac{7.0000}{6} = 1.1667$$
>   $$j_2 = 1.0000 + 1.1667 = 2.1667 \implies F_2 = \frac{2.1667 - 0.3}{7.4} = 0.2523$$
> - At $t = 740\text{ (F)}$ ($R_{\text{rev}} = 4$, no new suspension, keep $\Delta = 1.1667$):
>   $$j_3 = 2.1667 + 1.1667 = 3.3333 \implies F_3 = \frac{3.3333 - 0.3}{7.4} = 0.4099$$
> - At $t = 860\text{ (S)}$ ($R_{\text{rev}} = 3$): suspended; do not plot.
> - At $t = 1020\text{ (F)}$ ($R_{\text{rev}} = 2$, follows suspension):
>   $$\Delta = \frac{(7 + 1) - 3.3333}{1 + 2} = \frac{4.6667}{3} = 1.5556$$
>   $$j_4 = 3.3333 + 1.5556 = 4.8889 \implies F_4 = \frac{4.8889 - 0.3}{7.4} = 0.6201$$
> - At $t = 1250\text{ (F)}$ ($R_{\text{rev}} = 1$, keep $\Delta = 1.5556$):
>   $$j_5 = 4.8889 + 1.5556 = 6.4444 \implies F_5 = \frac{6.4444 - 0.3}{7.4} = 0.8303$$
>
> **Step 2. Fit RRX to the 5 adjusted-rank points**
> Regressing $x = \ln t$ on $y = \ln[-\ln(1 - F_k)]$ across the 5 failures gives $\hat{\beta}_{\text{RRX}} = 2.063$, $\hat{\eta}_{\text{RRX}} = 1002\ \text{cycles}$, and $r = 0.9948$.
>
> > [!success] Answer
> > Adjusted median ranks: $F = 9.46\%, 25.23\%, 40.99\%, 62.01\%, 83.03\%$; RRX fit gives $\hat{\beta} = 2.06$ and $\hat{\eta} = 1002\ \text{cycles}$.

## 5. Maximum Likelihood Estimation (MLE), Weibayes, and goodness-of-fit

Rank regression works well for small complete samples, yet it struggles when 80% of a fleet is still running (heavy right censoring) or when **zero failures** occur during a qualification test. **Maximum Likelihood Estimation (MLE)**, introduced in [[Statistical inference, regression & DOE]], handles arbitrary censoring directly through the probability model.

### 5.1 Censored Weibull likelihood and small-sample bias

Suppose a dataset contains $r$ exact failures at times $t_i$ ($i \in \mathcal{F}$) and $n - r$ right-censored suspensions at times $t_j$ ($j \in \mathcal{S}$). Each exact failure contributes its density $f(t_i)$ to the likelihood, while each suspension contributes the exact probability that it survived past $t_j$, namely $R(t_j)$:

> [!info] Censored Weibull likelihood function
> $$L(\beta, \eta) = \prod_{i \in \mathcal{F}} f(t_i) \prod_{j \in \mathcal{S}} R(t_j) = \prod_{i \in \mathcal{F}} \left[\frac{\beta}{\eta}\left(\frac{t_i}{\eta}\right)^{\beta - 1} e^{-(t_i/\eta)^\beta}\right] \prod_{j \in \mathcal{S}} e^{-(t_j/\eta)^\beta}$$
> Setting $\partial \ln L / \partial \eta = 0$ and $\partial \ln L / \partial \beta = 0$ yields two coupled equations (summing over all $n$ units where noted):
> $$\frac{\sum_{k=1}^{n} t_k^{\hat{\beta}} \ln t_k}{\sum_{k=1}^{n} t_k^{\hat{\beta}}} - \frac{1}{\hat{\beta}} - \frac{1}{r} \sum_{i \in \mathcal{F}} \ln t_i = 0, \qquad \hat{\eta}_{\text{MLE}} = \left(\frac{1}{r} \sum_{k=1}^{n} t_k^{\hat{\beta}}\right)^{1/\hat{\beta}}$$
>
> The first equation is solved numerically for $\hat{\beta}_{\text{MLE}}$ (for example, by Newton-Raphson), and $\hat{\eta}_{\text{MLE}}$ then follows in closed form. *(Meeker 2e, Ch. 8; Abernethy 5e, Ch. 5; IEC 61649:2008)*

For the censored fatigue dataset in Worked Example 5, numerical solution gives $\hat{\beta}_{\text{MLE}} = 2.89$ and $\hat{\eta}_{\text{MLE}} = 957\ \text{cycles}$, compared with $\hat{\beta}_{\text{RRX}} = 2.06$ and $\hat{\eta}_{\text{RRX}} = 1002\ \text{cycles}$. Why is $\hat{\beta}_{\text{MLE}}$ steeper? In small samples ($r < 20$), **MLE is biased upward on $\beta$**, making the fitted curve look slightly steeper and overly optimistic in the early left tail ($B_{10}$). Reliability software applies **Reduced Bias Adjustment (RBA)** to correct $\hat{\beta}_{\text{MLE}}$ downward (or uses RRX when $r < 15$ and censoring is light).

### 5.2 Weibayes (one-parameter Weibull) and zero-failure testing

What if you redesign a gearbox shaft, run 8 prototypes for 6000 hours, and **none of them fail** ($r = 0$)? Neither rank regression nor two-parameter MLE can fit a line to zero points. **Weibayes analysis** (`Abernethy 5e`, Ch. 6) solves this by fixing $\beta$ to a known historical value for that failure mode (for example, $\beta = 1.5$ for ball bearings or $\beta = 2.0$ for shaft fatigue) and estimating only $\eta$.

Look back at the MLE equation for $\hat{\eta}$: $\hat{\eta} = \left(\frac{1}{r}\sum_{k=1}^n t_k^\beta\right)^{1/\beta}$. When $r = 0$, the exact lower confidence bound on $\eta$ at confidence level $C$ (where $0 < C < 1$) replaces $r$ by $-\ln(1 - C)$:

> [!info] Weibayes zero-failure lower confidence bound
> Given $n$ units tested to times $t_1, t_2, \dots, t_n$ with **zero failures** ($r = 0$) and known shape parameter $\beta$, the $100C\%$ one-sided lower confidence bound on $\eta$ is:
> $$\hat{\eta}_L = \left(\frac{\sum_{k=1}^{n} t_k^\beta}{-\ln(1 - C)}\right)^{1/\beta}$$
> When all $n$ units run for the same test duration $T$, this simplifies to:
> $$\hat{\eta}_L = T \left(\frac{n}{-\ln(1 - C)}\right)^{1/\beta}$$
> At $C = 63.2\%$, $-\ln(1 - 0.6321) = 1$, which is mathematically identical to assuming **one virtual failure** at the end of the test. *(Abernethy 5e, Ch. 6; IEC 61649:2008)*

> [!tip] Quick fact
> **Testing fewer parts longer vs. more parts shorter.** Because $\sum t_k^\beta = n T^\beta$, when $\beta > 1$ (wear-out), doubling the test duration $T$ multiplies the demonstrated $\sum t_k^\beta$ by $2^\beta$ (a factor of $4$ when $\beta = 2$), whereas doubling the sample size $n$ only multiplies it by $2$. For wear-out failure modes, **longer test duration is much more powerful than extra test units**. *(Abernethy 5e, Ch. 6)*

### 5.3 Goodness-of-fit comparison

To verify whether Weibull fits better than an exponential or lognormal alternative, engineers use three checks:
1. **Critical Correlation Coefficient ($r$ or $r^2$):** Compares the probability-plot correlation $r$ against tabulated critical thresholds for sample size $r_{\text{fail}}$. Simple, though lower statistical power than likelihood tests.
2. **Anderson-Darling (AD) statistic:** Weights discrepancies in the **tails** (especially the critical $B_1$ to $B_{10}$ lower tail) more heavily than the Kolmogorov-Smirnov test; smaller AD indicates a better fit.
3. **Likelihood Ratio Test (LRT):** To test $H_0: \beta = 1$ (exponential) against $H_1: \beta \ne 1$ (Weibull), compute $\Lambda = 2[\ln L(\hat{\beta}, \hat{\eta}) - \ln L(1, \hat{\eta}_0)]$. Under $H_0$, $\Lambda$ follows a $\chi^2_1$ distribution (reject $\beta = 1$ at $\alpha = 0.05$ when $\Lambda > 3.841$).

![[weibull-05-mle-vs-mrr-weibayes.webp|560]]
*Left: Comparison of censored MLE vs. adjusted-rank RRX survival curves for Worked Example 5. Right: Weibayes zero-failure lower confidence bound on $B_{10}$ life vs. test duration per shaft for Worked Example 6.*

> [!example] Worked Example 6. Zero-failure Weibayes substantiation of gearbox shafts
> Eight redesigned gearbox input shafts ($n = 8$) are endurance-tested at rated torque for $T = 6000\ \text{h}$ each with **zero failures** ($r = 0$). Prior fleet history for this steel and fillet geometry establishes a wear-out shape parameter $\beta = 2.0$.
> (a) Find the 90% lower confidence bound on $\eta$ and $B_{10}$ life.
> (b) How many zero-failure hours $T_{\text{req}}$ per shaft would the same 8 shafts need to demonstrate $B_{10} \ge 4000\ \text{h}$ at 90% confidence?
>
> **Basis:** Weibayes zero-failure bound $\hat{\eta}_L = \left[\sum t_k^\beta / (-\ln(1-C))\right]^{1/\beta}$ with $C = 0.90$, $-\ln(0.10) = 2.30259$. *(Board-style substantiation example following Abernethy 5e, Ch. 6)*
>
> **Step 1. Compute 90% lower confidence bound on $\eta$ and $B_{10}$**
> $$\sum_{k=1}^8 t_k^\beta = 8(6000\ \text{h})^{2.0} = 2.880 \times 10^8\ \text{h}^2$$
> $$\hat{\eta}_{L,90} = \left(\frac{2.880 \times 10^8\ \text{h}^2}{2.30259}\right)^{1/2.0} = \sqrt{1.2508 \times 10^8\ \text{h}^2} = 11{,}184\ \text{h}$$
> $$\hat{B}_{10,L90} = (11{,}184\ \text{h})\,[-\ln(0.90)]^{1/2.0} = (11{,}184\ \text{h})(0.32459) = 3630\ \text{h}$$
> *(For comparison, at $C = 63.2\%$, $\hat{\eta}_{L,63.2} = \sqrt{2.880 \times 10^8} = 16{,}971\ \text{h}$ and $\hat{B}_{10,L63.2} = 5509\ \text{h}$.)*
>
> **Step 2. Required test duration $T_{\text{req}}$ to demonstrate $B_{10} \ge 4000\ \text{h}$ at 90% confidence**
> First convert the target $B_{10}$ into required characteristic life $\eta_{\text{req}}$:
> $$\eta_{\text{req}} = \frac{4000\ \text{h}}{[-\ln(0.90)]^{1/2.0}} = \frac{4000\ \text{h}}{0.32459} = 12{,}323\ \text{h}$$
> Solve $\eta_{\text{req}} = T_{\text{req}}\,[n / (-\ln(1-C))]^{1/\beta}$ for $T_{\text{req}}$:
> $$T_{\text{req}} = (12{,}323\ \text{h})\left(\frac{2.30259}{8}\right)^{1/2.0} = (12{,}323\ \text{h})(0.53649) = 6611\ \text{h}$$
>
> > [!success] Answer
> > (a) At 90% confidence, $\hat{\eta}_L = 11{,}184\ \text{h}$ and $\hat{B}_{10,L} = 3630\ \text{h}$.
> > (b) Extending the test to $T_{\text{req}} = 6611\ \text{h}$ per shaft (zero failures) demonstrates $B_{10} \ge 4000\ \text{h}$ at 90% confidence.

## 6. System reliability and competing failure modes

A real machine is rarely a single part. A centrifugal pump needs its impeller, mechanical seal, inboard bearing, and outboard bearing to work simultaneously; a cooling tower fan bank may need at least 2 of 3 fans running to hold condenser vacuum. **Reliability Block Diagrams (RBDs)** map how statistically independent component reliabilities combine into system survival.

### 6.1 Series, active parallel, and $k$-out-of-$n$ systems

> [!info] Reliability block architectures (independent components)
> 1. **Series system ($m$ components, all must survive):**
>    $$R_{\text{sys}}(t) = \prod_{i=1}^{m} R_i(t), \qquad H_{\text{sys}}(t) = \sum_{i=1}^{m} H_i(t), \qquad h_{\text{sys}}(t) = \sum_{i=1}^{m} h_i(t)$$
>    For $m$ **identical Weibull** components with parameters $(\beta, \eta)$, the series system is also Weibull with the **same** $\beta$ and a reduced characteristic life:
>    $$\eta_{\text{sys}} = \frac{\eta}{m^{1/\beta}}$$
> 2. **Active parallel system ($m$ components, at least 1 must survive):**
>    $$R_{\text{sys}}(t) = 1 - \prod_{i=1}^{m} \left[1 - R_i(t)\right] = 1 - \prod_{i=1}^{m} F_i(t)$$
> 3. **$k$-out-of-$n$ voting system ($n$ identical components, at least $k$ must survive):**
>    $$R_{\text{sys}}(t) = \sum_{j=k}^{n} \binom{n}{j} [R(t)]^j [1 - R(t)]^{n-j}$$
>
> *(O'Connor & Kleyner 5e, Ch. 6; Walpole 9e, Ch. 2)*

Notice two practical consequences. First, in a **series system**, system reliability is always strictly **lower than the weakest single component** ($R_{\text{sys}} < \min R_i$). Second, in **active parallel redundancy**, all redundant units share operating time and age together, whereas in **cold standby redundancy**, the backup unit does not age until a sensing switch brings it online (making standby reliability higher if the switch is reliable).

### 6.2 Competing failure modes

A single rolling bearing can fail by **inner-race spalling** ($\beta_1 \approx 1.5$) or by **cage fracture** ($\beta_2 \approx 3.0$). Mathematically, competing failure modes inside one component act exactly like a **series system**: whichever mode strikes first ends the part's life, so:

$$R_{\text{part}}(t) = R_{\text{mode 1}}(t) \cdot R_{\text{mode 2}}(t)$$

When analyzing field data that contain both modes, never lump all failure times onto one Weibull plot (which produces a misleading S-curve or dogleg). Instead, analyze Mode 1 by marking every Mode 2 failure as a **right-censored suspension** at its failure time, then repeat for Mode 2 by suspending all Mode 1 failures.

> [!tip] Quick fact
> **Same-$\beta$ series shortcut.** If $m$ identical bearings support a shaft in series, the shaft's bearing-system $B_{10}$ life scales by the exact same factor as $\eta$: $B_{10,\text{sys}} = B_{10,\text{single}} / m^{1/\beta}$. For two bearings with $\beta = 1.5$, the pair's $B_{10}$ life drops to $2^{-1/1.5} = 63.0\%$ of a single bearing's $B_{10}$ life. *(Shigley 11e, Ch. 11; Abernethy 5e, Ch. 4)*

![[weibull-06-system-reliability.webp|520]]
*System reliability curves $R_{\text{sys}}(t)$ for identical Weibull components ($\beta = 2.0$, $\eta = 15{,}000\ \text{h}$) arranged as a single unit, 3-in-series, 2-out-of-3 voting, and 2-in-parallel.*

> [!example] Worked Example 7. Series bearing shaft and 2-out-of-3 cooling fan bank
> (a) A pump shaft is supported by two identical rolling bearings in series, each modeled by a 2-parameter Weibull with $\beta = 1.5$ and $\eta = 25{,}000\ \text{h}$. Find the bearing-system reliability at $t = 5000\ \text{h}$, the system characteristic life $\eta_{\text{sys}}$, and the system $B_{10}$ life.
> (b) A condenser cooling bank uses three identical induced-draft fans, each with $\beta = 2.0$ and $\eta = 15{,}000\ \text{h}$. Full plant output requires at least 2 of the 3 fans operating. Find the system reliability at $t = 6000\ \text{h}$.
>
> **Basis:** Independent component survival; series product rule and binomial $k$-out-of-$n$ formula. *(Board-style system reliability example following O'Connor & Kleyner 5e, Ch. 6)*
>
> **Step 1. Part (a): Two bearings in series**
> Single-bearing reliability at $t = 5000\ \text{h}$:
> $$R_1(5000) = \exp\!\left[-\left(\frac{5000\ \text{h}}{25{,}000\ \text{h}}\right)^{1.5}\right] = \exp\!\left[-(0.200)^{1.5}\right] = e^{-0.08944} = 0.9144$$
> System reliability, characteristic life, and $B_{10}$ life:
> $$R_{\text{sys}}(5000) = [R_1(5000)]^2 = (0.9144)^2 = 0.8362$$
> $$\eta_{\text{sys}} = \frac{25{,}000\ \text{h}}{2^{1/1.5}} = \frac{25{,}000\ \text{h}}{1.5874} = 15{,}749\ \text{h}$$
> $$B_{10,\text{sys}} = (15{,}749\ \text{h})\,[-\ln(0.90)]^{1/1.5} = (15{,}749\ \text{h})(0.22308) = 3513\ \text{h}$$
> *(Check: $e^{-(5000/15{,}749)^{1.5}} = e^{-0.17889} = 0.8362$, matching $[R_1]^2$.)*
>
> **Step 2. Part (b): 2-out-of-3 fan bank at $t = 6000\ \text{h}$**
> Single-fan reliability at $t = 6000\ \text{h}$:
> $$R_{\text{fan}}(6000) = \exp\!\left[-\left(\frac{6000\ \text{h}}{15{,}000\ \text{h}}\right)^{2.0}\right] = e^{-0.1600} = 0.8521$$
> Sum the probabilities of exactly 2 fans surviving and all 3 fans surviving:
> $$R_{2\text{-of-}3}(6000) = \binom{3}{2}(0.8521)^2(1 - 0.8521) + \binom{3}{3}(0.8521)^3$$
> $$R_{2\text{-of-}3}(6000) = 3(0.7261)(0.1479) + 0.6187 = 0.3222 + 0.6187 = 0.9409$$
>
> > [!success] Answer
> > (a) $R_{\text{sys}}(5000\ \text{h}) = 0.8362$ (83.6%), $\eta_{\text{sys}} = 15{,}749\ \text{h}$, $B_{10,\text{sys}} = 3513\ \text{h}$.
> > (b) $R_{2\text{-of-}3}(6000\ \text{h}) = 0.9409$ (94.1%), compared with 85.2% for a single fan.

## 7. Rolling-element bearing life (ISO 281 and Shigley's 3-parameter Weibull)

Rolling-element bearings (ball and roller bearings) are the classic mechanical application of Weibull statistics. Every time a steel ball rolls over a raceway, Hertzian contact pressure creates a pulsing subsurface shear stress a fraction of a millimeter below the surface. Even with clean lubrication and proper alignment, cyclic shear eventually nucleates a subsurface fatigue crack that grows to the surface and flakes off a pit (**spalling**). Because subsurface inclusions are randomly distributed in steel, identical bearings under identical loads exhibit wide life scatter, with the longest-lived bearing often lasting 20 to 40 times longer than the earliest failure.

### 7.1 Basic rating life $L_{10}$ and load-life scaling (ISO 281)

Bearing manufacturers publish the **basic dynamic load rating $C_{10}$** (often written $C$), defined as the constant radial load that 90% of a large group of identical bearings can endure for a **basic rating life** of $L_{10} = 10^6$ revolutions (Manufacturer 2 / ISO 281 convention; Timken uses $90 \times 10^6$ revolutions). For any equivalent dynamic load $P$ (or $F_D$), the ISO 281 load-life relation is:

$$L_{10} = \left(\frac{C_{10}}{P}\right)^a \times 10^6\ \text{rev} \qquad \text{or in hours:} \qquad L_{10h} = \frac{10^6}{60\,n_D}\left(\frac{C_{10}}{P}\right)^a$$

where $a = 3$ for **ball bearings** (point contact) and $a = 10/3$ for **roller bearings** (line contact), and $n_D$ is shaft speed in rpm (`ISO 281:2007`; `Shigley 11e`, Ch. 11).

### 7.2 Reliability adjustment beyond 90%: Shigley's 3-parameter Weibull vs. ISO 281 $a_1$

When a critical machine requires 98% or 99% bearing reliability instead of 90%, you must shift left along the Weibull curve. Extensive endurance testing compiled in `Shigley 11e` (Ch. 11, Sec. 11-4) shows that bearing life obeys a **three-parameter Weibull** distribution in terms of the dimensionless **life multiple** $x = L / L_{10}$:

> [!info] Shigley three-parameter Weibull bearing reliability equation
> For Manufacturer 2 / AFBMA bearings ($L_{10} = 10^6\ \text{rev}$), the reliability $R$ at life multiple $x = L / L_{10}$ is:
> $$R(x) = \exp\!\left[-\left(\frac{x - x_0}{\theta - x_0}\right)^b\right]$$
> with empirical parameters **$x_0 = 0.02$**, **$\theta = 4.459$**, and **$b = 1.483$**.
>
> Sizing a bearing for design load $F_D$, application factor $a_f$, dimensionless design life $x_D = (60\,L_D\,n_D) / 10^6$, and target reliability $R_D$ ($R_D \ge 0.90$) requires catalog rating:
> $$C_{10} = a_f F_D \left[\frac{x_D}{x_0 + (\theta - x_0)\left(\ln\frac{1}{R_D}\right)^{1/b}}\right]^{1/a}$$
> *(Shigley 11e, Ch. 11, Eqs. 11-9 and 11-21)*

Notice what the denominator $x_0 + (\theta - x_0)[\ln(1/R_D)]^{1/b}$ represents: it is the exact **reliability life factor** $a_1 = L_R / L_{10}$. In `ISO 281:2007`, the standard tabulates discrete values of $a_1$ (based on a 2-parameter Weibull with $\beta = 1.5$ for high reliabilities):

| Target Reliability $R_D$ | ISO 281:2007 factor $a_1$ | Shigley 3-param Weibull factor $x(R_D)$ |
|---:|---:|---:|
| 90% | 1.00 | 1.000 |
| 95% | 0.64 | 0.620 |
| 96% | 0.55 | 0.533 |
| 97% | 0.47 | 0.440 |
| 98% | 0.37 | 0.340 |
| 99% | 0.25 | 0.223 |

> [!tip] Quick fact
> **Shigley's small-unreliability approximation.** For $R_D \ge 0.90$, $\ln(1/R_D) \approx 1 - R_D$ (for example, $\ln(1/0.98) = 0.02020$ vs. $1 - 0.98 = 0.02000$). Both forms appear in `Shigley 11e` Ch. 11 solutions; the exact $\ln(1/R_D)$ form works for any reliability $R_D \in (0, 1)$, whereas $(1 - R_D)$ is accurate only near $R_D \ge 0.90$. *(Shigley 11e, Ch. 11)*

![[weibull-07-bearing-reliability-life.webp|520]]
*Shigley three-parameter Weibull bearing reliability curve $R(x)$ vs. dimensionless life multiple $x = L/L_{10}$, showing minimum failure-free life $x_0 = 0.02$, basic rating life $L_{10}$ ($x=1$), and median life $L_{50} \approx 3.49\,L_{10}$.*

> [!example] Worked Example 8. Sizing a deep-groove ball bearing for 98% reliability
> A steady industrial fan shaft carries a radial load $F_D = 4.5\ \text{kN}$ at $n_D = 1200\ \text{rpm}$ with light shock (application factor $a_f = 1.2$). The required design life is $L_D = 25{,}000\ \text{h}$ at a target reliability of $R_D = 0.98$.
> (a) Compute the required catalog dynamic load rating $C_{10}$ using Shigley's three-parameter Weibull equation ($x_0 = 0.02$, $\theta = 4.459$, $b = 1.483$, $a = 3$).
> (b) Compare with the ISO 281:2007 tabulated factor $a_1 = 0.37$.
> (c) If you select a catalog bearing with $C_{10} = 95.6\ \text{kN}$, compute its actual achieved reliability at $25{,}000\ \text{h}$.
>
> **Basis:** Ball bearing exponent $a = 3$; Manufacturer 2 rating life $L_{10} = 10^6\ \text{rev}$. *(Adapted from Shigley 11e, Ch. 11, Sec. 11-5; ISO 281:2007)*
>
> **Step 1. Dimensionless design life multiple $x_D$**
> $$x_D = \frac{60\,L_D\,n_D}{10^6\ \text{rev}} = \frac{(60\ \text{min/h})(25{,}000\ \text{h})(1200\ \text{rev/min})}{10^6\ \text{rev}} = 1800.0$$
>
> **Step 2. Required $C_{10}$ via Shigley's 3-parameter Weibull equation**
> Compute the reliability life denominator at $R_D = 0.98$:
> $$x(0.98) = 0.02 + (4.459 - 0.02)\left[\ln\!\left(\frac{1}{0.98}\right)\right]^{1/1.483}$$
> $$x(0.98) = 0.02 + (4.439)(0.020203)^{0.67431} = 0.02 + (4.439)(0.07200) = 0.33960$$
> $$C_{10} = (1.2)(4.5\ \text{kN})\left(\frac{1800.0}{0.33960}\right)^{1/3} = (5.40\ \text{kN})(5300.35)^{1/3} = (5.40\ \text{kN})(17.4355) = 94.15\ \text{kN}$$
>
> **Step 3. Comparison with ISO 281 ($a_1 = 0.37$)**
> $$C_{10,\text{ISO}} = (1.2)(4.5\ \text{kN})\left(\frac{1800.0}{0.37}\right)^{1/3} = (5.40\ \text{kN})(16.9441) = 91.50\ \text{kN}$$
> Shigley's 3-parameter Weibull gives a slightly more conservative rating (+2.9%) than ISO 281 at $R = 0.98$.
>
> **Step 4. Actual reliability of a catalog bearing with $C_{10} = 95.6\ \text{kN}$**
> First find the bearing's actual $L_{10}$ multiple under load $a_f F_D = 5.40\ \text{kN}$:
> $$L_{10,\text{actual}} = \left(\frac{95.6\ \text{kN}}{5.40\ \text{kN}}\right)^3 = 5548.6\ \text{million rev} \implies x = \frac{1800.0}{5548.6} = 0.32440$$
> $$R = \exp\!\left[-\left(\frac{0.32440 - 0.02}{4.459 - 0.02}\right)^{1.483}\right] = \exp\!\left[-(0.06857)^{1.483}\right] = e^{-0.01880} = 0.9814$$
>
> > [!success] Answer
> > (a) Required $C_{10} = 94.2\ \text{kN}$ (Shigley 3-parameter Weibull).
> > (b) ISO 281 ($a_1 = 0.37$) requires $C_{10} = 91.5\ \text{kN}$.
> > (c) A catalog bearing with $C_{10} = 95.6\ \text{kN}$ achieves $R = 98.14\%$ reliability at $25{,}000\ \text{h}$.

## 8. Maintenance optimization and accelerated life testing (ALT)

Once you know a machine part's Weibull parameters $(\beta, \eta)$, two high-value plant decisions follow directly: **when to replace wearing parts before they fail in service**, and **how to test long-lived designs in weeks instead of years**.

### 8.1 Age-based preventive replacement

Suppose replacing a pump impeller during a planned shutdown costs $C_p$, whereas an unplanned breakdown in service costs $C_f > C_p$ (lost production, overtime labor, secondary casing damage). Under an **age-based replacement policy**, you replace the part either upon unplanned failure or as soon as it reaches scheduled age $T$, whichever comes first. Renewal-reward theory gives the long-run **expected cost per operating hour** $C(T)$:

> [!info] Age-based preventive replacement cost rate
> $$C(T) = \frac{\text{Expected cost per cycle}}{\text{Expected cycle length}} = \frac{C_p\,R(T) + C_f\,[1 - R(T)]}{\int_0^T R(t)\,dt}$$
> An optimal finite replacement age $T^*$ exists **if and only if** both conditions hold:
> 1. **Wear-out physics:** $\beta > 1$ (strictly increasing hazard rate).
> 2. **Economic penalty:** $C_f > C_p$ (unplanned failure costs more than planned replacement).
>
> When $\beta \le 1$, $C(T)$ decreases monotonically as $T \to \infty$; **run-to-failure** is always cheaper than scheduled replacement. *(O'Connor & Kleyner 5e, Ch. 11; Abernethy 5e, Ch. 9)*

### 8.2 Accelerated Life Testing (ALT)

Modern bearings, turbine blades, and seals are designed for $20{,}000\text{ to }100{,}000\ \text{h}$ of service, so testing at normal operating loads takes years. **Accelerated Life Testing (ALT)** runs prototypes at elevated mechanical stress or temperature to induce failures rapidly, then extrapolates back to service conditions using a physics-of-failure **life-stress model**.

The critical assumption of Weibull-ALT is that **the shape parameter $\beta$ stays constant across stress levels**, confirming that high stress accelerates the **same failure mechanism** rather than triggering a new one (such as plastic yielding instead of fatigue). Only the characteristic life $\eta(S)$ shifts with stress $S$:

1. **Inverse Power Law (IPL)** (mechanical stress, bearing load, fatigue, voltage):
   $$\eta(S) = K\,S^{-n}, \qquad \text{Acceleration Factor } AF = \frac{\eta_{\text{use}}}{\eta_{\text{test}}} = \left(\frac{S_{\text{test}}}{S_{\text{use}}}\right)^n$$
   Notice that ISO 281 bearing life is a direct instance of the Inverse Power Law with $n = 3$ (ball bearings) or $n = 10/3$ (roller bearings).
2. **Arrhenius Model** (thermal degradation, lubricant oxidation, elastomer seal hardening):
   $$\eta(T) = A \exp\!\left(\frac{E_a}{k_B T}\right), \qquad AF = \frac{\eta(T_{\text{use}})}{\eta(T_{\text{test}})} = \exp\!\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right]$$
   where $T$ is **absolute temperature in Kelvin**, $E_a$ is activation energy (in eV or J/mol), and $k_B = 8.617 \times 10^{-5}\ \text{eV/K}$ (or $R = 8.314\ \text{J/(mol}\cdot\text{K)}$).

> [!tip] Quick fact
> **Arrhenius temperature unit trap.** Always convert temperatures to **Kelvin** ($T(\text{K}) = T(^\circ\text{C}) + 273.15$) before substituting into the Arrhenius equation. Plugging Celsius directly into $1/T_{\text{use}} - 1/T_{\text{test}}$ produces huge errors in the acceleration factor. *(Meeker 2e, Ch. 19; O'Connor & Kleyner 5e, Ch. 13)*

![[weibull-08-maintenance-cost-alt.webp|560]]
*Left: Expected maintenance cost rate $C(T)$ vs. preventive replacement age $T$ for Worked Example 9A, contrasting wear-out ($\beta = 2.5$, optimal $T^* = 5756\ \text{h}$) with constant hazard ($\beta = 1.0$, run-to-failure optimal). Right: Log-log Inverse Power Law life-stress extrapolation for Worked Example 9B.*

> [!example] Worked Example 9. Optimal impeller replacement age and accelerated bearing test
> **(a) Maintenance optimization:** A slurry-pump impeller wears out with $\beta = 2.5$ and $\eta = 12{,}000\ \text{h}$. Planned replacement during scheduled maintenance costs $C_p = \text{PHP}\ 18{,}000$, while an unplanned in-service failure costs $C_f = \text{PHP}\ 95{,}000$. Compare the run-to-failure cost rate against the optimal age-based replacement policy ($T^* = 5756\ \text{h}$, where $\int_0^{5756} R(t)\,dt = 5505.8\ \text{h}$).
> **(b) Accelerated life test:** A ball bearing design ($n = 3.0$) tested at an elevated radial load $S_{\text{test}} = 15\ \text{kN}$ exhibits $\beta = 1.5$ and $\eta_{\text{test}} = 1600\ \text{h}$. Predict $\eta_{\text{use}}$ and $B_{10,\text{use}}$ at the normal service load $S_{\text{use}} = 6\ \text{kN}$.
>
> **Basis:** Renewal-reward cost rate $C(T)$; $\Gamma(1 + 1/2.5) = \Gamma(1.40) = 0.8873$; Inverse Power Law with constant $\beta = 1.5$. *(Board-style applied example following O'Connor & Kleyner 5e, Ch. 11 and 13; Meeker 2e, Ch. 19)*
>
> **Step 1. Part (a): Run-to-failure cost rate**
> $$\text{MTTF} = (12{,}000\ \text{h})\,\Gamma(1.40) = (12{,}000\ \text{h})(0.88726) = 10{,}647\ \text{h}$$
> $$C_{\text{RTF}} = \frac{C_f}{\text{MTTF}} = \frac{\text{PHP}\ 95{,}000}{10{,}647\ \text{h}} = \text{PHP}\ 8.92\text{/h}$$
>
> **Step 2. Part (a): Optimal age-based cost rate at $T^* = 5756\ \text{h}$**
> $$R(5756) = \exp\!\left[-\left(\frac{5756\ \text{h}}{12{,}000\ \text{h}}\right)^{2.5}\right] = \exp\!\left[-(0.47967)^{2.5}\right] = e^{-0.1594} = 0.8527$$
> $$F(5756) = 1 - 0.8527 = 0.1473$$
> $$C(T^*) = \frac{(\text{PHP}\ 18{,}000)(0.8527) + (\text{PHP}\ 95{,}000)(0.1473)}{5505.8\ \text{h}} = \frac{\text{PHP}\ 15{,}349 + \text{PHP}\ 13{,}994}{5505.8\ \text{h}} = \text{PHP}\ 5.33\text{/h}$$
> $$\text{Cost reduction} = \frac{8.923 - 5.329}{8.923} \times 100\% = 40.3\%$$
>
> **Step 3. Part (b): Inverse Power Law acceleration factor and service life**
> $$AF = \left(\frac{S_{\text{test}}}{S_{\text{use}}}\right)^n = \left(\frac{15\ \text{kN}}{6\ \text{kN}}\right)^{3.0} = (2.5)^3 = 15.625$$
> $$\eta_{\text{use}} = AF \cdot \eta_{\text{test}} = (15.625)(1600\ \text{h}) = 25{,}000\ \text{h}$$
> $$B_{10,\text{use}} = (25{,}000\ \text{h})\,[-\ln(0.90)]^{1/1.5} = (25{,}000\ \text{h})(0.22308) = 5577\ \text{h}$$
>
> > [!success] Answer
> > (a) Replacing the impeller at $T^* = 5756\ \text{h}$ cuts expected maintenance cost from $\text{PHP}\ 8.92\text{/h}$ (run-to-failure) to $\text{PHP}\ 5.33\text{/h}$, a **40.3% savings**.
> > (b) $AF = 15.625$, predicting $\eta_{\text{use}} = 25{,}000\ \text{h}$ and $B_{10,\text{use}} = 5577\ \text{h}$ at $6\ \text{kN}$.

## 9. Self-checks

> [!question]- 1. Two bearing designs have the same characteristic life $\eta = 10{,}000\ \text{h}$, but Design A has $\beta = 1.2$ while Design B has $\beta = 3.0$. Which design has the longer $B_{10}$ life, and why?
> > [!success]- Answer
> > **Design B ($\beta = 3.0$)** has the much longer $B_{10}$ life. Because $-\ln(0.90) = 0.1054 < 1$, raising a number less than $1$ to a smaller exponent $1/\beta$ makes the result closer to $1$: Design A gives $B_{10} = 10{,}000(0.1054)^{1/1.2} = 1532\ \text{h}$, whereas Design B gives $B_{10} = 10{,}000(0.1054)^{1/3.0} = 4723\ \text{h}$. Physically, higher $\beta$ compresses the scatter around $\eta$ and pushes early failures further out in time.

> [!question]- 2. A plant maintenance manager proposes replacing electronic control relays every 4000 hours to prevent breakdowns. Field Weibull analysis of the relays shows $\beta = 0.85$ and $\eta = 22{,}000\ \text{h}$. Should you approve the scheduled replacement?
> > [!success]- Answer
> > **No.** Because $\beta = 0.85 < 1$, the relays are in the **infant mortality (DFR)** regime: a surviving relay has a *lower* instantaneous hazard rate than a brand-new replacement. Scheduled replacement would actually increase failure rates by re-introducing early defects. Fix the root cause (assembly quality or burn-in screening) instead.

> [!question]- 3. In a Kaplan-Meier survival study of 12 valves, one valve is removed undamaged for a plant upgrade at month 14 (no valves failed at month 14). Does $\hat{S}(t)$ drop at month 14? How does this removal affect the curve?
> > [!success]- Answer
> > $\hat{S}(t)$ does **not** drop at month 14 because the valve did not fail ($d_i = 0$). Instead, the valve leaves the risk set $n_i$ immediately after month 14, so the denominator $n_i$ is smaller by 1 at all later failure times and subsequent downward steps are slightly larger.

> [!question]- 4. On a Weibull probability plot of 25 failed fatigue shafts, the early-life points bend sharply downward (concave downward) away from a straight line. What physical parameter does this curvature suggest?
> > [!success]- Answer
> > Concave-downward curvature at early times suggests a positive **failure-free minimum life $\gamma > 0$** (three-parameter Weibull), representing a crack-nucleation incubation period during which no failures can occur. Subtracting the fitted $\gamma$ from every failure time straightens the plot.

> [!question]- 5. You need to substantiate a redesigned gear tooth ($\beta = 2.5$) with zero failures at 90% confidence. You can either test 4 gears for 2000 hours each, or 2 gears for 4000 hours each (same 8000 total test-rig hours). Which plan demonstrates a higher $\hat{\eta}_L$?
> > [!success]- Answer
> > **2 gears for 4000 hours** demonstrates a much higher $\hat{\eta}_L$. The numerator in Weibayes is $\sum t_k^\beta = n T^\beta$: for 4 gears at 2000 h, $4(2000)^{2.5} = 7.16 \times 10^8\ \text{h}^{2.5}$; for 2 gears at 4000 h, $2(4000)^{2.5} = 2.02 \times 10^9\ \text{h}^{2.5}$ (higher by $2^{\beta-1} = 2^{1.5} = 2.83\times$, which raises $\hat{\eta}_L$ by $2^{0.6} = 1.52\times$).

> [!question]- 6. Why does a Weibull plot of combined failures from two competing modes (bearing spalling with $\beta = 1.4$ and lubricant seizure with $\beta = 3.5$) fail to form a single straight line?
> > [!success]- Answer
> > Because the combined cumulative hazard $H_{\text{total}}(t) = (t/\eta_1)^{1.4} + (t/\eta_2)^{3.5}$ is a sum of two different power laws, so $\ln H_{\text{total}}(t)$ is no longer linear in $\ln t$. It produces a bent curve (dogleg) with slope near $1.4$ at early times and steeper slope near $3.5$ at late times. Each mode must be plotted separately by suspending the other mode's failures.

> [!question]- 7. A ball bearing is sized for 90% reliability at a given load and speed. If the design requirement is tightened to 98% reliability at the same load and speed, roughly how much larger must the catalog $C_{10}$ rating be?
> > [!success]- Answer
> > Using ISO 281 ($a_1 = 0.37$) or Shigley ($x = 0.340$), the required $C_{10}$ scales by $(1/a_1)^{1/3} = (1/0.37)^{1/3} \approx 1.39$ (or $(1/0.340)^{1/3} \approx 1.43$). Tightening reliability from 90% to 98% requires about a **39% to 43% larger** dynamic load rating $C_{10}$.

> [!question]- 8. In an Accelerated Life Test of elastomer seals at $110^\circ\text{C}$ vs. service at $50^\circ\text{C}$, the Weibull slope is $\hat{\beta} = 2.8$ at $50^\circ\text{C}$ but drops to $\hat{\beta} = 1.1$ at $110^\circ\text{C}$. Can you validly extrapolate using the Arrhenius model?
> > [!success]- Answer
> > **No.** A large shift in $\beta$ indicates that the elevated test temperature ($110^\circ\text{C}$) triggered a **different physical failure mechanism** (for example, thermal melting or chemical breakdown rather than gradual hardening). Valid ALT extrapolation requires parallel Weibull lines (statistically consistent $\beta$) across all stress levels.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: 2-Parameter Weibull Evaluation, $B_p$ Life, and Conditional Survival
- **Spot it:** Given $\beta$ and $\eta$ (or Walpole $\alpha, \beta$); asks for $R(t)$, $F(t)$, $h(t)$, $B_{10}$, MTTF, or conditional survival $R(\Delta t \mid t_0)$.
- **3-Minute Steps:**
  1. Verify parameterization: if given Walpole's $e^{-\alpha t^\beta}$, convert $\eta = \alpha^{-1/\beta}$ first.
  2. Compute $R(t) = \exp[-(t/\eta)^\beta]$ and $h(t) = (\beta/\eta)(t/\eta)^{\beta-1}$.
  3. For $B_p$ life (decimal $p$), compute $B_p = \eta[-\ln(1-p)]^{1/\beta}$.
  4. For conditional survival of an aged unit, take the ratio $R(\Delta t \mid t_0) = R(t_0 + \Delta t) / R(t_0)$.
- **Traps & conventions:** Never confuse $B_{10}$ ($p = 0.10$, 90% surviving) with $R = 0.10$. Remember $R(\eta) = 0.3679$ (not $0.50$).
- **Sanity check:** For $\beta > 1$, confirm $B_{10} < B_{50} < \text{MTTF} < \eta$, and $R(\Delta t \mid t_0) < R(\Delta t)$.

### Pattern 2: Weibull Linearization and Median Rank Regression (MRR)
- **Spot it:** Small table of 4 to 10 failure times $t_i$; asks for $\hat{\beta}$ and $\hat{\eta}$ by plotting or least squares.
- **3-Minute Steps:**
  1. Sort $t_i$ ascending and compute Benard median ranks $F_i = (i - 0.3)/(n + 0.4)$.
  2. Transform $x_i = \ln t_i$ and $y_i = \ln[-\ln(1 - F_i)]$.
  3. Enter $(x_i, y_i)$ in calculator linear-regression mode (`STAT -> a + bx`): for RRY, $\hat{\beta} = b$ and $\hat{\eta} = e^{-a/b}$; for RRX, swap $x$ and $y$ so $\hat{\beta} = 1/b_x$ and $\hat{\eta} = e^{a_x}$.
- **Traps & conventions:** Using $\log_{10}$ instead of natural log $\ln$ changes the intercept and ruins $\hat{\eta} = e^{-a/b}$. Do not use $F_i = i/n$ (crashes at $i = n$).
- **Sanity check:** $\hat{\eta}$ should sit near the 63rd percentile of the failure times (roughly between the 4th and 5th failure in a sample of 6).

### Pattern 3: Kaplan-Meier Survival and Adjusted Ranks (Censored Data)
- **Spot it:** Lifetimes marked with `+` or "suspended/censored"; asks for $\hat{S}(t)$, median survival, or adjusted ranks.
- **3-Minute Steps:**
  1. Sort all $n$ units by time; if a failure and suspension tie, process the failure first.
  2. For Kaplan-Meier: at each failure time, multiply running $\hat{S}$ by $(1 - d_i/n_i)$; at suspensions, leave $\hat{S}$ unchanged and decrement $n_i$ for the next row.
  3. For Johnson adjusted ranks: after any suspension, recalculate increment $\Delta = (n + 1 - j_{\text{prev}})/(1 + R_{\text{rev}})$, add to $j_{\text{prev}}$, and compute $F = (j - 0.3)/(n + 0.4)$.
- **Traps & conventions:** Never drop censored units from $n$ or $n_i$. Dropping them underestimates reliability.
- **Sanity check:** $\hat{S}(t)$ must be non-increasing and stay in $[0, 1]$; adjusted order numbers $j_k$ must stay strictly below $n + 0.4$.

### Pattern 4: System Reliability and Bearing $C_{10}$ Sizing
- **Spot it:** Multiple components in series, parallel, or $k$-out-of-$n$; or rolling bearing selection for $R_D \ne 0.90$.
- **3-Minute Steps:**
  1. Series: $R_{\text{sys}} = \prod R_i$ (identical Weibull: $\eta_{\text{sys}} = \eta / m^{1/\beta}$). Parallel: $R_{\text{sys}} = 1 - \prod(1 - R_i)$. $k$-of-$n$: binomial sum from $j = k$ to $n$.
  2. Bearing sizing: compute $x_D = 60 L_D n_D / 10^6$; compute Shigley denominator $0.02 + 4.439[\ln(1/R_D)]^{1/1.483}$ (or look up ISO 281 $a_1$); evaluate $C_{10} = a_f F_D (x_D / \text{denom})^{1/a}$ ($a = 3$ ball, $10/3$ roller).
- **Traps & conventions:** Using $a = 3$ for roller bearings (should be $10/3$), or forgetting the factor $60$ when converting hours and rpm to revolutions.
- **Sanity check:** Series reliability is always less than the lowest single component; tightening bearing reliability from 90% to 98% increases $C_{10}$ by roughly 40%.

### Pattern 5: Weibayes Zero-Failure Testing and Accelerated Life Testing (ALT)
- **Spot it:** Zero failures ($r = 0$) with known $\beta$ and confidence $C$; or high-load / high-temperature test extrapolated to service.
- **3-Minute Steps:**
  1. Weibayes ($r = 0$): $\hat{\eta}_L = \left[\sum t_k^\beta / (-\ln(1 - C))\right]^{1/\beta}$, then $B_{10,L} = \hat{\eta}_L[-\ln(0.90)]^{1/\beta}$.
  2. ALT Inverse Power Law: $AF = (S_{\text{test}}/S_{\text{use}})^n$, $\eta_{\text{use}} = AF \cdot \eta_{\text{test}}$.
  3. ALT Arrhenius: convert both temperatures to Kelvin, $AF = \exp\left[(E_a/k_B)(1/T_{\text{use}} - 1/T_{\text{test}})\right]$.
- **Traps & conventions:** Using $C$ instead of $1 - C$ inside $-\ln(1 - C)$ (for 90% confidence, use $-\ln(0.10) = 2.3026$, not $-\ln(0.90) = 0.1054$). Using $^\circ\text{C}$ instead of Kelvin in Arrhenius.
- **Sanity check:** $AF$ must be $> 1$ when $S_{\text{test}} > S_{\text{use}}$ or $T_{\text{test}} > T_{\text{use}}$.

## Appendix A. Formula sheet

### Core Reliability & Hazard Functions
- Unreliability and reliability: $F(t) = 1 - R(t) = \int_0^t f(u)\,du$, $R(t) = e^{-H(t)}$
- Hazard and cumulative hazard: $h(t) = f(t)/R(t)$, $H(t) = \int_0^t h(u)\,du = -\ln R(t)$
- Conditional reliability: $R(\Delta t \mid t_0) = R(t_0 + \Delta t) / R(t_0)$
- Mean time to failure: $\text{MTTF} = \int_0^\infty t\,f(t)\,dt = \int_0^\infty R(t)\,dt$
- Exponential special case ($\beta = 1$, $h(t) = \lambda$): $R(t) = e^{-\lambda t}$, $\text{MTTF} = 1/\lambda$, $B_{50} = (\ln 2)/\lambda$

### Two- and Three-Parameter Weibull Distributions
- 2-parameter Weibull ($t \ge 0$, $\beta > 0$, $\eta > 0$):
  $$R(t) = \exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \quad f(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}\exp\!\left[-\left(\frac{t}{\eta}\right)^\beta\right], \quad h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}$$
- 3-parameter Weibull ($t \ge \gamma$): replace $t$ by $(t - \gamma)$; $B_p = \gamma + \eta[-\ln(1-p)]^{1/\beta}$; $\text{MTTF} = \gamma + \eta\,\Gamma(1 + 1/\beta)$
- Variance (2- or 3-parameter): $\sigma^2 = \eta^2\left[\Gamma(1 + 2/\beta) - \Gamma^2(1 + 1/\beta)\right]$
- Linearization: $\ln[-\ln(1 - F)] = \beta \ln t - \beta \ln \eta$

### Survival Analysis, Estimation & Weibayes
- Kaplan-Meier estimator: $\hat{S}(t) = \prod_{t_i \le t}(1 - d_i/n_i)$
- Greenwood standard error: $\widehat{\text{SE}}[\hat{S}(t)] = \hat{S}(t)\sqrt{\sum_{t_i \le t} \frac{d_i}{n_i(n_i - d_i)}}$
- Nelson-Aalen cumulative hazard: $\hat{H}_{\text{NA}}(t) = \sum_{t_i \le t} d_i/n_i$
- Benard median rank: $F_i = (i - 0.3)/(n + 0.4)$
- Johnson adjusted rank increment: $\Delta = (n + 1 - j_{\text{prev}})/(1 + R_{\text{rev}})$
- Censored Weibull MLE scale: $\hat{\eta}_{\text{MLE}} = \left(\frac{1}{r}\sum_{k=1}^n t_k^{\hat{\beta}}\right)^{1/\hat{\beta}}$
- Weibayes zero-failure lower confidence bound ($r = 0$, confidence $C$): $\hat{\eta}_L = \left[\frac{\sum_{k=1}^n t_k^\beta}{-\ln(1 - C)}\right]^{1/\beta}$

### Systems, Bearings, Maintenance & ALT
- Series ($m$ independent): $R_{\text{sys}} = \prod_{i=1}^m R_i$; identical Weibull: $\eta_{\text{sys}} = \eta / m^{1/\beta}$
- Active parallel ($m$ independent): $R_{\text{sys}} = 1 - \prod_{i=1}^m (1 - R_i)$
- $k$-out-of-$n$ identical: $R_{\text{sys}} = \sum_{j=k}^n \binom{n}{j} R^j (1 - R)^{n-j}$
- ISO 281 basic rating life: $L_{10} = (C_{10}/P)^a \times 10^6\ \text{rev}$ ($a = 3$ ball, $10/3$ roller)
- Shigley 3-param Weibull bearing ($x = L/L_{10}$, $x_0 = 0.02$, $\theta = 4.459$, $b = 1.483$):
  $$R(x) = \exp\!\left[-\left(\frac{x - x_0}{\theta - x_0}\right)^b\right], \qquad C_{10} = a_f F_D \left[\frac{x_D}{x_0 + (\theta - x_0)(\ln(1/R_D))^{1/b}}\right]^{1/a}$$
- Age-based replacement cost rate: $C(T) = \frac{C_p R(T) + C_f[1 - R(T)]}{\int_0^T R(t)\,dt}$
- Inverse Power Law ALT: $AF = (S_{\text{test}}/S_{\text{use}})^n$, $\eta_{\text{use}} = AF \cdot \eta_{\text{test}}$
- Arrhenius ALT ($T$ in K): $AF = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right]$, $k_B = 8.617 \times 10^{-5}\ \text{eV/K}$

### Compact Weibull Gamma and $B_{10}$ Reference Table

| $\beta$ | $\Gamma(1 + 1/\beta)$ ($\text{MTTF}/\eta$) | $B_{10}/\eta$ | Coefficient of Variation ($\sigma/\text{MTTF}$) |
|---:|---:|---:|---:|
| 0.50 | 2.0000 | 0.0111 | 2.2361 |
| 0.75 | 1.1906 | 0.0498 | 1.3529 |
| 1.00 | 1.0000 | 0.1054 | 1.0000 |
| 1.25 | 0.9314 | 0.1653 | 0.8050 |
| 1.50 | 0.9027 | 0.2231 | 0.6790 |
| 1.75 | 0.8906 | 0.2764 | 0.5897 |
| 2.00 | 0.8862 | 0.3246 | 0.5227 |
| 2.50 | 0.8873 | 0.4065 | 0.4279 |
| 3.00 | 0.8930 | 0.4723 | 0.3634 |
| 3.50 | 0.8997 | 0.5257 | 0.3165 |
| 4.00 | 0.9064 | 0.5697 | 0.2805 |
| 5.00 | 0.9182 | 0.6376 | 0.2291 |

## Appendix B. Board traps

1. **Confusing characteristic life $\eta$ with median life $B_{50}$ or MTTF:** At $t = \eta$, **63.2%** of parts have failed ($R(\eta) = 0.3679$), not 50%. Only when $\beta = 1$ does $\text{MTTF} = \eta$.
2. **Walpole $\alpha$ vs. engineering $\eta$:** Walpole 9e writes $e^{-\alpha x^\beta}$, where $\alpha = \eta^{-\beta}$ has units of $\text{time}^{-\beta}$. Plugging $\eta$ directly into Walpole's $\alpha$ slot gives nonsense.
3. **Confusing Weibull $\beta$ with statistical $\beta$:** In [[Statistical inference, regression & DOE]], $\beta$ is Type II error probability or a regression slope; here $\beta$ is the dimensionless Weibull shape parameter.
4. **Scheduling preventive replacement when $\beta \le 1$:** Scheduled overhaul lowers cost only for wear-out ($\beta > 1$) with $C_f > C_p$. Replacing constant-hazard or infant-mortality parts increases total cost and can raise failure risk.
5. **Dropping right-censored units (suspensions):** Omitting unfailed units from a test dataset systematically underestimates $\eta$ and $B_{10}$. Keep them in the risk set (Kaplan-Meier), adjusted ranks (Johnson), or survival product (MLE).
6. **Using $F_i = i/n$ on Weibull plots:** Setting $F_n = 1$ makes $\ln[-\ln(1 - F_n)]$ undefined. Always use Benard's median rank $(i - 0.3)/(n + 0.4)$.
7. **Mixing $\log_{10}$ and $\ln$ in Weibull regression:** Double-log linearization requires natural logarithms ($\ln$) throughout; mixing base-10 logs corrupts the intercept and $\hat{\eta}$.
8. **Lumping competing failure modes onto one plot:** Combining early assembly defects with late wear-out distorts $\hat{\beta}$ and masks both mechanisms. Separate each mode by treating other modes as right-censored suspensions.
9. **Weibayes confidence sign slip:** For confidence $C = 0.90$, the denominator is $-\ln(1 - C) = -\ln(0.10) = 2.3026$, never $-\ln(0.90) = 0.1054$.
10. **Bearing load-life exponent mix-up:** Use $a = 3$ for **ball bearings** and $a = 10/3$ for **roller bearings**; also verify whether the manufacturer's rating life is $10^6\ \text{rev}$ (ISO 281 / SKF) or $90 \times 10^6\ \text{rev}$ (Timken).
11. **Using Celsius in Arrhenius ALT:** Always convert to Kelvin before computing $1/T_{\text{use}} - 1/T_{\text{test}}$.
12. **Extrapolating ALT when $\beta$ changes:** If $\hat{\beta}$ shifts significantly at high stress, a new failure mechanism has activated and the life-stress extrapolation is invalid.

## Appendix C. Source index

### Source mapping

| Authoritative reference | Scope used | Sections in this pack |
|---|---|---|
| Walpole, Myers, Myers & Ye, *Probability & Statistics for Engineers & Scientists*, 9th ed., Sec. 6.10 (pp. 203-206) | Weibull PDF, CDF, mean, variance, $\alpha = \eta^{-\beta}$ parameterization | Sections 1, 2, Appendix A |
| Abernethy, *The New Weibull Handbook*, 5th ed. (2006), Ch. 1-6, 9 | Weakest-link physics, $\beta$ failure diagnosis, Benard median ranks, Johnson adjusted ranks, RRX vs. RRY, MLE RBA, Weibayes zero-failure bounds, maintenance cost | Sections 2, 4, 5, 6, 8 |
| O'Connor & Kleyner, *Practical Reliability Engineering*, 5th ed. (2012), Ch. 2-4, 6, 11, 13 | Reliability/hazard definitions, bathtub curve, conditional survival, Kaplan-Meier, RBDs (series, parallel, $k$-of-$n$), preventive maintenance, ALT | Sections 1, 3, 6, 8 |
| Meeker, Escobar & Pascual, *Statistical Methods for Reliability Data*, 2nd ed. (2022), Ch. 1-4, 8, 19 | Censoring taxonomy, Kaplan-Meier, Greenwood variance, Nelson-Aalen estimator, censored MLE likelihood, Inverse Power Law & Arrhenius ALT | Sections 1, 3, 5, 8 |
| Budynas & Nisbett, *Shigley's Mechanical Engineering Design*, 11th ed. (2020), Ch. 11 (Sec. 11-3 to 11-5) | Rolling-contact bearing load-life scaling, 3-parameter Weibull bearing reliability ($x_0 = 0.02$, $\theta = 4.459$, $b = 1.483$), $C_{10}$ sizing | Section 7, Appendix A |
| ISO 281:2007 | Basic dynamic load rating $C_{10}$, $L_{10}$ rating life ($a = 3$, $10/3$), reliability adjustment factor $a_1$ | Section 7, Appendix A |
| IEC 61649:2008 | Standardized Weibull analysis, median rank regression, censored MLE, Weibayes confidence bounds | Sections 2, 4, 5 |

### Figure specifications (`Images/`)

| Figure file | Section | Description and data basis |
|---|---|---|
| `weibull-01-bathtub-curve.webp` | Section 1 | Bathtub hazard curve $h(t)$ showing DFR infant mortality, CFR useful life, and IFR wear-out regimes |
| `weibull-02-pdf-hazard-shapes.webp` | Section 2 | Two-panel plot of 2-parameter Weibull PDF $f(t)$ and hazard rate $h(t)$ for $\beta = 0.7, 1.0, 1.5, 3.5$ at $\eta = 1000\ \text{h}$ |
| `weibull-03-kaplan-meier-step.webp` | Section 3 | Kaplan-Meier step survival curve $\hat{S}(t)$ with 95% Greenwood CI and right-censored markers for Worked Example 3 |
| `weibull-04-probability-plot.webp` | Section 4 | Linearized Weibull probability plot ($y = \ln[-\ln(1-F)]$ vs. $x = \ln t$) with RRY/RRX fits and $63.2\%$ readout for Worked Example 4 |
| `weibull-05-mle-vs-mrr-weibayes.webp` | Section 5 | Two-panel comparison: censored MLE vs. adjusted-rank RRX (Worked Example 5) and Weibayes zero-failure $B_{10,L}$ curves (Worked Example 6) |
| `weibull-06-system-reliability.webp` | Section 6 | System reliability $R_{\text{sys}}(t)$ comparing single unit, 3-in-series, 2-out-of-3 voting, and 2-in-parallel architectures |
| `weibull-07-bearing-reliability-life.webp` | Section 7 | Shigley 3-parameter Weibull bearing reliability curve $R(x)$ vs. $x = L/L_{10}$ with $x_0 = 0.02$, $L_{10}$, and $L_{50}$ callouts |
| `weibull-08-maintenance-cost-alt.webp` | Section 8 | Two-panel plot: age-based preventive replacement cost rate $C(T)$ (Worked Example 9A) and Inverse Power Law log-log life-stress model (Worked Example 9B) |
