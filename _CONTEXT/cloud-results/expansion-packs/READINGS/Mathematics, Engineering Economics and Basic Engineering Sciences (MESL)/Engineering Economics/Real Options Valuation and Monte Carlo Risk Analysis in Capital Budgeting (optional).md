---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Engineering economy: costs & decisions"
subtopic:
  - Alternatives & rate of return
  - Cost concepts
concepts:
  - Static NPV versus Expanded (Strategic) NPV
  - Managerial flexibility and asymmetric payoffs
  - Real options taxonomy (defer, expand, abandon, contract, switch, compound)
  - Replicating portfolio and risk-neutral probability
  - Cox-Ross-Rubinstein (CRR) binomial lattice and backward induction
  - American early-exercise premium in real options
  - Black-Scholes-Merton (BSM) model with dividend or convenience yield
  - Marketed Asset Disclaimer (MAD) and Monte Carlo volatility estimation
  - PERT-Beta, Triangular, and Lognormal input modeling
  - Correlated Monte Carlo simulation via Gaussian copula and Cholesky decomposition
  - Latin Hypercube Sampling (LHS) and Monte Carlo standard error
  - Value at Risk (VaR), Conditional Value at Risk (CVaR), and Spearman rank-correlation tornado
  - Dynamic Monte Carlo simulation with embedded decision rules
sources:
  - "Dixit & Pindyck, Investment Under Uncertainty (Princeton University Press, 1994), Ch. 1 (pp. 3-25), Ch. 2 (pp. 26-58), Ch. 5-6 (pp. 135-211)"
  - "Trigeorgis, Real Options: Managerial Flexibility and Strategy in Resource Allocation (MIT Press, 1996), Ch. 1 (pp. 1-22), Ch. 4-5 (pp. 121-180)"
  - "Copeland & Antikarov, Real Options: A Practitioner's Guide (Texere, 2001), Ch. 4 (pp. 93-128), Ch. 9 (pp. 243-280)"
  - "Hull, Options, Futures, and Other Derivatives, 10th ed. (Pearson, 2018), Ch. 13 (pp. 276-299), Ch. 15 (pp. 324-354)"
  - "Vose, Risk Analysis: A Quantitative Guide, 3rd ed. (Wiley, 2008), Ch. 3 (pp. 45-68), Ch. 10 (pp. 273-302), Ch. 13 (pp. 353-392)"
  - "Blank & Tarquin, Engineering Economy, 8th ed. (McGraw-Hill, 2018), Ch. 19 (pp. 512-546)"
  - "Sullivan, Wicks & Koelling, Engineering Economy, 17th ed. (Pearson, 2019), Ch. 12 (pp. 495-535)"
status: unread
board-subject: MESL
tags:
  - Engineering-economics
  - Real-options
  - Monte-Carlo
  - Capital-budgeting
  - Risk-analysis
  - Optional
needs:
  - "[[Replacement, Breakeven and Risk]]"
  - "[[Probability & statistics]]"
---

# Real Options Valuation and Monte Carlo Risk Analysis in Capital Budgeting (optional)

> [!abstract] Overview
> - **Section 1 (Limits of Static DCF):** why irreversible capital projects with timing flexibility break the static $\text{PW} > 0$ rule, how managerial flexibility creates an asymmetric payoff, and why folding back a decision tree at a constant project WACC/MARR misprices options (Worked Example 1).
> - **Section 2 (Real Options Taxonomy):** the six core real options in mechanical and plant capital budgeting (defer, expand, abandon, contract, switch, staged compound) and the exact mapping between engineering project parameters and financial call/put variables.
> - **Section 3 (Binomial Lattice Valuation):** replicating portfolios, risk-neutral probability, Cox-Ross-Rubinstein (CRR) lattice parameters $(u, d, p)$, and backward induction for European and American deferral, abandonment, and expansion options (Worked Examples 2 and 3).
> - **Section 4 (Black-Scholes-Merton and Volatility):** continuous-time BSM valuation with convenience or cash-flow leakage yield $\delta$, engineering intuition for Delta and Vega, and estimating project volatility $\sigma$ with Copeland and Antikarov's Marketed Asset Disclaimer (MAD) simulation (Worked Examples 4 and 5).
> - **Section 5 (Advanced Monte Carlo Modeling):** selecting bounded and skewed engineering distributions (PERT-Beta versus Triangular and Lognormal), inducing realistic input correlations with Cholesky decomposition and a Gaussian copula, and reducing sampling error with Latin Hypercube Sampling (Worked Example 6).
> - **Section 6 (Risk Metrics and Dynamic Simulation):** Value at Risk ($\text{VaR}_\alpha$), Conditional Value at Risk ($\text{CVaR}_\alpha$), Spearman rank-correlation tornado charts, and integrating real-option triggers directly inside multi-year Monte Carlo cash-flow paths (Worked Examples 7 and 8).
> - **Section 7 and Closing Reference:** seven folded self-checks, the Solving Guide (Under 3 Minutes), and Appendices A through C.

**Sources.** Because this is an optional advanced topic outside the core PRC Mechanical Engineering board curriculum, it draws on authoritative engineering-economy and real-options texts: Avinash Dixit and Robert Pindyck, *Investment Under Uncertainty* (1994), cited as *(Dixit & Pindyck, Ch. n, p. m)*; Lenos Trigeorgis, *Real Options: Managerial Flexibility and Strategy in Resource Allocation* (1996), cited as *(Trigeorgis, Ch. n, p. m)*; Tom Copeland and Vladimir Antikarov, *Real Options: A Practitioner's Guide* (2001), cited as *(Copeland & Antikarov, Ch. n, p. m)*; John Hull, *Options, Futures, and Other Derivatives* (10th ed., 2018), cited as *(Hull 10e, Ch. n, p. m)*; David Vose, *Risk Analysis: A Quantitative Guide* (3rd ed., 2008), cited as *(Vose 3e, Ch. n, p. m)*; and the risk chapters of Blank and Tarquin, *Engineering Economy* (8th ed.) and Sullivan, Wicks, and Koelling, *Engineering Economy* (17th ed.).

**How to read this pack.** Sections 1 and 2 build the economic intuition and option-mapping framework without heavy algebra. Sections 3 and 4 develop discrete-time and continuous-time real-options valuation step by step. Sections 5 and 6 extend the introductory Monte Carlo workflow from [[Replacement, Breakeven and Risk]] to correlated inputs, variance reduction, downside tail risk metrics, and dynamic path simulation. All worked examples are denominated in Philippine pesos (P in prose, $\text{PHP}$ inside math blocks) and verified numerically in Python.

**Assumed background.** Present worth ($\text{PW}$ or $\text{NPV}$), annual worth, MARR, and compound interest factors $(P/A, i, n)$ and $(P/F, i, n)$ from [[Time Value of Money, Interest and Cash Flow Equivalence]] and [[Evaluating Engineering Alternatives]]; sensitivity plots, decision-tree fold-back, EVPI, and basic independent Monte Carlo simulation from [[Replacement, Breakeven and Risk]]; and random variables, normal standardization ($Z$-scores), expected value, variance, covariance, and correlation from [[Probability & statistics]].

---

## 1. Why static discounted cash flow fails under managerial flexibility

Standard capital budgeting in [[Evaluating Engineering Alternatives]] evaluates an engineering project using a single deterministic rule: discount expected future cash flows at the firm's minimum attractive rate of return (MARR) or weighted average cost of capital (WACC), subtract the initial outlay $I$, and accept the project if $\text{PW} > 0$. That rule rests on two hidden assumptions: the decision is **now-or-never** (waiting is impossible), and once built, management operates the plant **passively** on a fixed schedule regardless of how demand, fuel prices, or electricity tariffs evolve *(Dixit & Pindyck, Ch. 1, pp. 3-6; Trigeorgis, Ch. 1, pp. 1-5)*.

Real engineering investments rarely behave like that. Most industrial plants and manufacturing lines combine three conditions identified by Dixit and Pindyck *(Ch. 1, p. 3)*:

1. **Irreversibility:** once concrete is poured and specialized machinery is installed, most of the capital cost is sunk and cannot be recovered at full purchase price if market conditions turn sour.
2. **Uncertainty:** future electricity tariffs, steam loads and commodity prices fluctuate over the project life.
3. **Timing and operating flexibility:** management can postpone construction until a tariff ruling clears, expand capacity in modular phases if orders surge, throttle output, or salvage the equipment if margins fall below operating cost.

When all three conditions hold, managerial flexibility alters the **shape** of the project's payoff distribution. A rigid now-or-never commitment produces a symmetric, linear payoff $V - I$: if project value $V$ rises above $I$, the firm gains; if $V$ falls below $I$, the firm absorbs the full loss. By contrast, holding an option to wait lets management invest only when $V > I$ and walk away when $V < I$. The result is a truncated, asymmetric payoff $\max(V - I, 0)$. Cutting off the downside while keeping the upside makes uncertainty **valuable** rather than purely harmful *(Trigeorgis, Ch. 1, pp. 4-11)*.

> [!info] Expanded (strategic) net present value
> The **expanded NPV** (also called **strategic NPV**) adds the value of embedded managerial flexibility to the passive, now-or-never present worth of the project.
>
> Formula: $\text{NPV}_{\text{expanded}} = \text{NPV}_{\text{static}} + \text{ROV}$
>
> where $\text{NPV}_{\text{static}} = V_0 - I$ is the passive discounted cash flow present worth (assuming immediate, irreversible commitment) and $\text{ROV} \ge 0$ is the **real option value** of active management.
>
> Units: pesos (P or PHP).
>
> *(Trigeorgis, Ch. 1, p. 124; Copeland & Antikarov, Ch. 1, p. 13)*

> [!tip] Quick fact
> - Static DCF assumes a **now-or-never**, passive project. It systematically undervalues flexible projects (modular plants, phased expansions, dual-fuel boilers) when uncertainty is high.
> - A project with negative static NPV ($\text{NPV}_{\text{static}} < 0$) can still hold positive **option value** if the firm can wait before committing capital. Wait rather than reject outright.
> - Conversely, a project with positive static NPV ($\text{NPV}_{\text{static}} > 0$) should **not** always be built immediately: investing today kills the option to wait, so immediate commitment is optimal only when $\text{NPV}_{\text{static}}$ exceeds the value of waiting.

![[rov-mc-01-npv-payoff-asymmetry.webp|520]]
*Fig. 1. Linear payoff of a rigid now-or-never commitment ($V - I$) versus the asymmetric payoff of a deferral real option ($\max(V - I, 0)$) and its pre-expiry value curve for Worked Example 1.*

### 1.1 Why constant-MARR decision trees misprice real options

In [[Replacement, Breakeven and Risk]], Section 6.2 introduced decision trees that fold back future branches using subjective probabilities and a single discount rate (the project's MARR). While decision trees map sequential choices clearly, discounting an option's payoff at the **same** MARR as the underlying project violates financial equilibrium.

An option acts as a **leveraged claim** on the underlying project: a small percentage change in the project value $V$ produces a much larger percentage swing in the option payoff $\max(V - I, 0)$. Because the option's systematic risk is higher than the underlying project's risk (and changes at every node as the option moves in or out of the money), no single constant MARR applies across the tree *(Copeland & Antikarov, Ch. 4, pp. 95-102; Hull 10e, Ch. 13, pp. 278-281)*. Discounting a call option at the lower project MARR overstates its present value.

Real options valuation resolves this by pricing the option through a **replicating portfolio** (or equivalently, **risk-neutral valuation**), which removes the unknown risk-adjusted discount rate altogether and discounts at the known **risk-free rate** $r_f$.

> [!example] Worked Example 1. Biomass cogeneration deferral: static NPV versus WACC decision tree versus replicating portfolio
> A sugar mill holds a 1-year exclusive site permit to build a biomass cogeneration unit requiring an initial outlay of $I = \text{P}120.00\text{M}$. Based on current power-purchase tariffs, the present value of the operating cash flows if built today is $V_0 = \text{P}115.00\text{M}$. Over the next year, electricity tariffs will either rise so the project value becomes $V_u = \text{P}161.00\text{M}$ ($+40\%$, real-world probability $q = 0.60$) or fall so $V_d = \text{P}80.50\text{M}$ ($-30\%$, probability $1 - q = 0.40$). The annual risk-free rate is $r_f = 5.0\%$ (discrete compounding).
> (a) Compute the static NPV and the underlying project's implied MARR $k$.
> (b) Compute the naive value of the 1-year deferral option by folding back the decision tree at the project's MARR $k$.
> (c) Compute the exact no-arbitrage option value using a replicating portfolio and verify it with risk-neutral probability. What is the true implied discount rate $k_{\text{opt}}$ of the option?
>
> **Basis.** Discrete 1-period compounding; the underlying project value $V$ is spanned by a traded twin asset or marketed-asset proxy; $I = \text{P}120.00\text{M}$ remains fixed at $t = 1$.
>
> **(a) Static NPV and underlying project MARR $k$**
>
> $\text{NPV}_{\text{static}} = V_0 - I = 115.00 - 120.00 = -5.00\ \text{M PHP}$
>
> $\text{E}[V_1] = q V_u + (1 - q) V_d = 0.60(161.00) + 0.40(80.50) = 96.60 + 32.20 = 128.80\ \text{M PHP}$
>
> $k = \dfrac{\text{E}[V_1]}{V_0} - 1 = \dfrac{128.80}{115.00} - 1 = 0.1200 = 12.00\%$
>
> **(b) Naive decision-tree fold-back at project MARR $k = 12.00\%$**
>
> Option payoffs at $t = 1$:
>
> $C_u = \max(V_u - I, 0) = \max(161.00 - 120.00, 0) = 41.00\ \text{M PHP}$
>
> $C_d = \max(V_d - I, 0) = \max(80.50 - 120.00, 0) = 0.00\ \text{M PHP}$
>
> $C_{0,\text{naive}} = \dfrac{q C_u + (1 - q) C_d}{1 + k} = \dfrac{0.60(41.00) + 0.40(0)}{1.12} = \dfrac{24.60}{1.12} = 21.9643\ \text{M PHP}$
>
> **(c) Replicating portfolio and risk-neutral valuation**
>
> Build a portfolio of $m$ units of the project asset $V$ plus $B$ pesos invested at $r_f = 5\%$ that matches $(C_u, C_d)$ in both states:
>
> $m V_u + B(1 + r_f) = C_u \quad \text{and} \quad m V_d + B(1 + r_f) = C_d$
>
> $m = \dfrac{C_u - C_d}{V_u - V_d} = \dfrac{41.00 - 0}{161.00 - 80.50} = \dfrac{41.00}{80.50} = 0.509317$
>
> $B = \dfrac{C_d - m V_d}{1 + r_f} = \dfrac{0 - 0.509317(80.50)}{1.05} = \dfrac{-41.00}{1.05} = -39.0476\ \text{M PHP}$
>
> By no-arbitrage, the option value today equals the cost of setting up the replicating portfolio:
>
> $C_0 = m V_0 + B = 0.509317(115.00) - 39.0476 = 58.5714 - 39.0476 = 19.5238\ \text{M PHP}$
>
> Check with risk-neutral probability ($u = 161.00/115.00 = 1.40$, $d = 80.50/115.00 = 0.70$):
>
> $p = \dfrac{(1 + r_f) - d}{u - d} = \dfrac{1.05 - 0.70}{1.40 - 0.70} = \dfrac{0.35}{0.70} = 0.5000$
>
> $C_0 = \dfrac{p C_u + (1 - p) C_d}{1 + r_f} = \dfrac{0.50(41.00) + 0.50(0)}{1.05} = \dfrac{20.50}{1.05} = 19.5238\ \text{M PHP}$
>
> Implied true discount rate of the option:
>
> $k_{\text{opt}} = \dfrac{q C_u + (1 - q) C_d}{C_0} - 1 = \dfrac{24.60}{19.5238} - 1 = 0.2600 = 26.00\%$
>
> > [!success] Answer
> > **(a) Static NPV is $-\text{P}5.00\text{M}$ (reject if forced to build today); project MARR $k = 12.00\%$. (b) Naive WACC fold-back gives $\text{P}21.96\text{M}$. (c) Exact no-arbitrage deferral option value is $\text{P}19.52\text{M}$ (hold the permit and wait 1 year).** The option's true risk-adjusted discount rate is $26.00\%$, more than double the project's $12.00\%$ MARR, because the option carries implicit leverage ($B = -\text{P}39.05\text{M}$). Folding back at $12\%$ overvalues the option by $\text{P}2.44\text{M}$ ($+12.5\%$).

---

## 2. Taxonomy of real options in engineering capital budgeting

Every real option gives project management the **right, without the obligation**, to take a physical or commercial action on a real asset when new information arrives. Unlike financial options traded on an exchange, real options are embedded in plant design, site permits and modular plant designs *(Trigeorgis, Ch. 1, pp. 2-14; Blank & Tarquin 8e, Ch. 19)*.

### 2.1 Mapping engineering projects to financial options

Valuing a real option with financial pricing tools requires translating each engineering variable into its exact financial-option counterpart.

| Financial Call Option Variable | Symbol | Real Option (Deferral / Expansion) Counterpart | Effect of Increase on Call Value |
|---|---|---|---|
| Current stock price | $S_0$ | Present value of expected operating cash flows ($V_0$) | Increases ($+$) |
| Strike (exercise) price | $K$ | Capital investment outlay ($I$) | Decreases ($-$) |
| Time to expiration | $T$ | Maximum deferral window or permit life ($T$, years) | Increases ($+$) |
| Risk-free interest rate | $r$ | Risk-free government bond rate ($r_f$, annual) | Increases ($+$) |
| Stock return volatility | $\sigma$ | Uncertainty (annualized std. dev.) of project value $V$ | Increases ($+$) |
| Continuous dividend yield | $q$ | Cash-flow leakage or convenience yield lost by waiting ($\delta$) | Decreases ($-$) |

*(Trigeorgis, Ch. 4, p. 125; Copeland & Antikarov, Ch. 4, p. 112)*

Notice the sign of volatility $\sigma$ and risk-free rate $r_f$: in static DCF, higher uncertainty usually raises the risk-adjusted discount rate and lowers $\text{PW}$. In real options, higher volatility widens the upside tail while the option truncates the downside at zero (or salvage value), so **higher volatility increases option value**. Likewise, a higher $r_f$ reduces the present value of the deferred capital outlay $I e^{-r_f T}$. That reduction raises the value of a deferral call option.

### 2.2 Six core engineering real options

| Real Option Type | Financial Analog | Payoff at Decision Point | Typical Mechanical / Plant Example |
|---|---|---|---|
| **Option to Defer (Wait)** | American call on $V$ with strike $I$ | $\max(V - I, 0)$ | Holding a power-plant site permit or CNC retrofit budget until demand or tariff policy clarifies |
| **Option to Expand** | Call on fraction $\alpha V$ with strike $I_{\text{exp}}$ | $V + \max(\alpha V - I_{\text{exp}}, 0)$ | Oversizing plant substations and piping headers to add a second chiller or turbine later |
| **Option to Abandon** | American put on $V$ with strike $S_A$ | $\max(V, S_A) = V + \max(S_A - V, 0)$ | Selling general-purpose CNC machines, mobile generators, or land for resale/salvage value $S_A$ if demand fails |
| **Option to Contract** | Put on fraction $\beta V$ with strike $C_{\text{save}}$ | $V + \max(C_{\text{save}} - \beta V, 0)$ | Shutting down one of three parallel boiler lines to cut fixed maintenance and lease costs |
| **Option to Switch** | Portfolio of call/put exchange options | $\max(V_A, V_B - K_{\text{sw}})$ | Dual-fuel boiler firing either bunker fuel or natural gas depending on relative fuel prices |
| **Compound (Staged) Option** | Option on an option (sequential calls) | $\max(C_{\text{stage 2}} - I_1, 0)$ | Feasibility study $\to$ pilot plant $\to$ commercial-scale manufacturing line |

*(Trigeorgis, Ch. 1, pp. 9-14; Dixit & Pindyck, Ch. 1-2)*

> [!tip] Quick fact
> - **Call-like real options** (Defer, Expand, Staged Growth) let the firm **pay** capital $I$ to **acquire** value $V$; they pay off when $V$ goes **up**.
> - **Put-like real options** (Abandon, Contract, Temporary Shutdown) let the firm **give up** operating value $V$ to **receive** salvage $S_A$ or cost savings $C_{\text{save}}$; they pay off when $V$ goes **down**.
> - **Real options are rarely additive.** Combining an expansion option and an abandonment option in the same plant can interact (often sub-additively, occasionally super-additively), so multi-option projects must be valued together in a single lattice or simulation rather than summed separately *(Trigeorgis, Ch. 7, pp. 227-235)*.

![[rov-mc-02-real-options-mapping.webp|540]]
*Fig. 2. Payoff geometry of four fundamental engineering real options: (a) deferral call, (b) expansion call, (c) abandonment put with salvage floor $S_A = \text{P}75\text{M}$, and (d) contraction put.*

---

## 3. Discrete-time valuation: binomial lattice and risk-neutral pricing

For most engineering capital-budgeting problems, the **Cox-Ross-Rubinstein (CRR) binomial lattice** is the primary valuation tool. Unlike closed-form equations, a lattice handles American early exercise (deciding whether to build or abandon at intermediate years), time-varying salvage values, staged outlays, and multiple interacting options transparently *(Cox, Ross & Rubinstein, 1979; Hull 10e, Ch. 13, pp. 276-296; Copeland & Antikarov, Ch. 4, pp. 102-118)*.

### 3.1 CRR lattice construction and backward induction

Divide the option lifetime $T$ into $N$ equal time steps of length $\Delta t = T / N$. At each step, the underlying project present value $V$ multiplies by an up-factor $u$ or a down-factor $d$:

> [!info] Cox-Ross-Rubinstein (CRR) binomial parameters
> For an underlying project with annualized volatility $\sigma$, continuous risk-free rate $r_f$, continuous cash-flow leakage (dividend) yield $\delta$, and time step $\Delta t$:
>
> $$u = e^{\sigma \sqrt{\Delta t}} \qquad d = \dfrac{1}{u} = e^{-\sigma \sqrt{\Delta t}} \qquad p = \dfrac{e^{(r_f - \delta)\Delta t} - d}{u - d}$$
>
> where $p$ is the **risk-neutral up-probability** ($0 < p < 1$ requires $d < e^{(r_f - \delta)\Delta t} < u$). Because $u d = 1$, the tree **recombines**: an up-then-down path lands on the same node value $V_0 u d = V_0$ as a down-then-up path. This keeps the node count linear ($N + 1$ terminal nodes rather than $2^N$).
>
> Units: $u$, $d$, and $p$ are dimensionless; $\sigma$, $r_f$, and $\delta$ in $\text{yr}^{-1}$; $\Delta t$ in years.
>
> *(Hull 10e, Ch. 13, pp. 291-294; Copeland & Antikarov, Ch. 4, pp. 108-115)*

Once the forward lattice of underlying values $V_{i,j} = V_0 u^j d^{i-j}$ is filled from $t = 0$ to $t = N\Delta t$, the option is valued by **backward induction** from the terminal nodes ($i = N$) back to $t = 0$:

1. **Terminal boundary ($t = T$):** compute the option payoff at every final node (for example, $C_{N,j} = \max(V_{N,j} - I, 0)$ for deferral, or $W_{N,j} = \max(V_{N,j}, S_A)$ for total value with abandonment).
2. **Continuation value at intermediate node $(i, j)$:** discount the risk-neutral expected value one step back at $r_f$:
   $$F^{\text{cont}}_{i,j} = e^{-r_f \Delta t}\left[p F_{i+1,j+1} + (1 - p) F_{i+1,j}\right]$$
3. **Exercise check (American option):** compare continuation against immediate exercise at node $(i, j)$:
   $$F_{i,j} = \max\left(F^{\text{cont}}_{i,j},\ \text{Immediate Exercise Value}_{i,j}\right)$$
   For a **European option** (exercise permitted only at $t = T$), skip Step 3 and set $F_{i,j} = F^{\text{cont}}_{i,j}$.

> [!tip] Quick fact
> - **Notice what disappears:** the subjective real-world probability $q$ and the project's MARR do **not** appear in the CRR risk-neutral formula. They are already embedded inside today's project present value $V_0$.
> - **Early exercise of a non-dividend call:** when $\delta = 0$ (no cash-flow leakage from waiting) and $I$ is constant, it is **never** optimal to exercise an American deferral call early. Waiting earns interest on $I$ while keeping downside insurance alive. Early exercise of a deferral call becomes optimal only when $\delta > 0$ (forgone operating cash flows or competitor preemption).
> - **Early exercise of an abandonment put:** even when $\delta = 0$, an American abandonment put **can** be optimal to exercise early, because receiving salvage cash $S_A$ today earns risk-free interest $r_f$ that is lost by waiting.

![[rov-mc-03-binomial-lattice.webp|540]]
*Fig. 3. Two-period CRR binomial lattice for the CNC machining cell deferral option in Worked Example 2 ($V_0 = \text{P}48.00\text{M}$, $I = \text{P}50.00\text{M}$, $\sigma = 30\%$, $r_f = 5\%$, $\delta = 0$). Blue/yellow nodes indicate optimal waiting; green indicates investment.*

> [!example] Worked Example 2. Two-period CRR binomial lattice for an option to defer a CNC machining cell
> A precision parts shop can install an automated 5-axis CNC machining cell for $I = \text{P}50.00\text{M}$. At current order forecasts, the present value of the cell's operating cash flows is $V_0 = \text{P}48.00\text{M}$, giving a negative static NPV of $-\text{P}2.00\text{M}$. The equipment vendor holds the price fixed at $\text{P}50.00\text{M}$ for $T = 2$ years, and management can commit at $t = 0$, $t = 1$, or $t = 2$ (American deferral option). Annualized project volatility is $\sigma = 30\%$, the continuous risk-free rate is $r_f = 5\%$, and cash-flow leakage is $\delta = 0$. Value the deferral option using a 2-step CRR lattice ($\Delta t = 1$ year).
>
> **Basis.** Continuous risk-free discounting $e^{-r_f \Delta t}$; CRR recombining lattice; $I = \text{P}50.00\text{M}$ constant.
>
> **Step 1. Lattice parameters ($\Delta t = 1$ yr)**
>
> $u = e^{0.30\sqrt{1}} = 1.349859 \qquad d = \dfrac{1}{1.349859} = 0.740818$
>
> $e^{r_f \Delta t} = e^{0.05} = 1.051271 \qquad e^{-r_f \Delta t} = e^{-0.05} = 0.951229$
>
> $p = \dfrac{1.051271 - 0.740818}{1.349859 - 0.740818} = \dfrac{0.310453}{0.609041} = 0.509741 \qquad 1 - p = 0.490259$
>
> **Step 2. Forward lattice of underlying project value $V$ (P million)**
>
> $t = 0$: $V_0 = 48.00$
>
> $t = 1$: $V_u = 48.00(1.349859) = 64.7932$; $V_d = 48.00(0.740818) = 35.5593$
>
> $t = 2$: $V_{uu} = 64.7932(1.349859) = 87.4617$; $V_{ud} = 48.0000$; $V_{dd} = 35.5593(0.740818) = 26.3430$
>
> **Step 3. Terminal option payoffs at $t = 2$, $C = \max(V - 50, 0)$**
>
> $C_{uu} = \max(87.4617 - 50, 0) = 37.4617\ \text{M PHP}$ (invest)
>
> $C_{ud} = \max(48.0000 - 50, 0) = 0.0000\ \text{M PHP}$ (expire)
>
> $C_{dd} = \max(26.3430 - 50, 0) = 0.0000\ \text{M PHP}$ (expire)
>
> **Step 4. Backward induction to $t = 1$ (check early exercise)**
>
> Node $u$: $C_u^{\text{cont}} = 0.951229\,[0.509741(37.4617) + 0.490259(0)] = 18.1644\ \text{M PHP}$
>
> Immediate exercise at node $u$: $V_u - I = 64.7932 - 50.00 = 14.7932\ \text{M PHP} < 18.1644\ \text{M PHP} \implies$ **wait**, $C_u = 18.1644\ \text{M PHP}$.
>
> Node $d$: $C_d^{\text{cont}} = 0.951229\,[0.509741(0) + 0.490259(0)] = 0.0000\ \text{M PHP}$; $V_d - I < 0 \implies C_d = 0.0000\ \text{M PHP}$.
>
> **Step 5. Backward induction to $t = 0$**
>
> $C_0^{\text{cont}} = 0.951229\,[0.509741(18.1644) + 0.490259(0)] = 8.8076\ \text{M PHP}$
>
> Immediate exercise at $t = 0$: $\max(48.00 - 50.00, 0) = 0 \implies$ **wait**, $C_0 = 8.8076\ \text{M PHP}$.
>
> > [!success] Answer
> > **Deferral option value is $\text{P}8.81\text{M}$ (against a static NPV of $-\text{P}2.00\text{M}$).** Management should hold the vendor quote and wait: even at the $t = 1$ up-node ($V_u = \text{P}64.79\text{M}$), waiting ($\text{P}18.16\text{M}$) beats immediate commitment ($\text{P}14.79\text{M}$) because $\delta = 0$.

> [!example] Worked Example 3. Modular cold-storage plant: American abandonment put and expansion call
> An agro-industrial firm operates a modular cold-storage plant whose current operating present value is $V_0 = \text{P}80.00\text{M}$ with volatility $\sigma = 25\%$ and continuous risk-free rate $r_f = 5\%$ ($\delta = 0$). Using a 2-step CRR lattice ($\Delta t = 1$ year):
> (a) **Option to abandon (American put):** the modular refrigeration skids and warehouse land can be liquidated at any time ($t = 0, 1, 2$) for a net salvage value of $S_A = \text{P}75.00\text{M}$. Find the total project value with abandonment, the abandonment option value, and the American early-exercise premium over a European abandonment option.
> (b) **Option to expand (European call at $t = 2$):** alternatively, if the firm installs oversized condensers and piping headers today, it gains the right at $t = 2$ to expand storage capacity by $35\%$ (adding $0.35 V_2$) for an additional outlay of $I_{\text{exp}} = \text{P}22.00\text{M}$. What is the maximum extra upfront cost the firm should pay today for this modular pre-investment?
>
> **Basis.** 2-period CRR lattice ($\Delta t = 1$ yr); parts (a) and (b) evaluated separately against the base asset $V_0 = \text{P}80.00\text{M}$.
>
> **Lattice parameters and underlying $V$ (P million)**
>
> $u = e^{0.25} = 1.284025 \qquad d = e^{-0.25} = 0.778801 \qquad e^{-0.05} = 0.951229$
>
> $p = \dfrac{e^{0.05} - 0.778801}{1.284025 - 0.778801} = \dfrac{1.051271 - 0.778801}{0.505224} = 0.539305 \qquad 1 - p = 0.460695$
>
> $t = 1$: $V_u = 80(1.284025) = 102.7220$; $V_d = 80(0.778801) = 62.3041$
>
> $t = 2$: $V_{uu} = 131.8977$; $V_{ud} = 80.0000$; $V_{dd} = 48.5225$
>
> **(a) American abandonment option ($S_A = \text{P}75.00\text{M}$)**
>
> Terminal total values $W = \max(V, 75)$ at $t = 2$:
>
> $W_{uu} = 131.8977$; $W_{ud} = 80.0000$; $W_{dd} = \max(48.5225, 75.00) = 75.0000$ (abandon)
>
> Fold back to $t = 1$:
>
> $W_u^{\text{cont}} = 0.951229\,[0.539305(131.8977) + 0.460695(80.0000)] = 102.7220 > 75.00 \implies W_u = 102.7220$ (continue)
>
> $W_d^{\text{cont}} = 0.951229\,[0.539305(80.0000) + 0.460695(75.0000)] = 73.9072 < 75.00 \implies$ **abandon early**, $W_d = 75.0000$
>
> Fold back to $t = 0$:
>
> $W_{0,\text{Am}} = 0.951229\,[0.539305(102.7220) + 0.460695(75.0000)] = 85.5637\ \text{M PHP}$
>
> $\text{Abandonment Option (American)} = W_{0,\text{Am}} - V_0 = 85.5637 - 80.00 = 5.5637\ \text{M PHP}$
>
> European comparison (using $W_d^{\text{cont}} = 73.9072$ instead of $75.0000$):
>
> $W_{0,\text{Eu}} = 0.951229\,[0.539305(102.7220) + 0.460695(73.9072)] = 85.0848\ \text{M PHP}$ (option $= \text{P}5.0848\text{M}$)
>
> $\text{Early-exercise premium} = 5.5637 - 5.0848 = 0.4789\ \text{M PHP}$
>
> **(b) Expansion option ($+35\%$ capacity for $I_{\text{exp}} = \text{P}22.00\text{M}$ at $t = 2$)**
>
> Terminal expansion payoffs $E = \max(0.35 V_2 - 22, 0)$ at $t = 2$:
>
> $E_{uu} = \max(0.35(131.8977) - 22, 0) = 24.1642$; $E_{ud} = \max(0.35(80.00) - 22, 0) = 6.0000$; $E_{dd} = \max(0.35(48.5225) - 22, 0) = 0$
>
> Fold back to $t = 1$:
>
> $E_u = 0.951229\,[0.539305(24.1642) + 0.460695(6.0000)] = 15.0257\ \text{M PHP}$
>
> $E_d = 0.951229\,[0.539305(6.0000) + 0.460695(0)] = 3.0780\ \text{M PHP}$
>
> Fold back to $t = 0$:
>
> $E_0 = 0.951229\,[0.539305(15.0257) + 0.460695(3.0780)] = 9.0571\ \text{M PHP}$
>
> > [!success] Answer
> > **(a) Total project value with American abandonment is $\text{P}85.56\text{M}$, giving an abandonment option value of $\text{P}5.56\text{M}$ (including a $\text{P}0.48\text{M}$ early-exercise premium from liquidating at node $d$ in Year 1). (b) The expansion option is worth $\text{P}9.06\text{M}$, raising total value to $\text{P}89.06\text{M}$, so the firm should pay up to $\text{P}9.06\text{M}$ today for the oversized condensers and headers.**

---

## 4. Continuous-time valuation: Black-Scholes-Merton and volatility estimation

As the number of binomial steps $N \to \infty$ ($\Delta t \to 0$), the discrete CRR lattice converges to **Geometric Brownian Motion (GBM)**:

$$dV = (\mu - \delta) V\,dt + \sigma V\,dW$$

where $\mu$ is the expected total return on the project, $\delta$ is the continuous cash-flow leakage (convenience or dividend yield) forgone while waiting, $\sigma$ is the annualized volatility, and $dW$ is a standard Wiener process increment. Under GBM, a European real option with fixed exercise outlay $I$ and expiration $T$ has an exact closed-form solution: the **Black-Scholes-Merton (BSM) formula** *(Hull 10e, Ch. 15, pp. 335-340; Dixit & Pindyck, Ch. 5, pp. 147-152)*.

> [!info] Black-Scholes-Merton (BSM) real option equations
> For a European deferral or expansion call option $C$ and European abandonment put option $P_{\text{put}}$ on an underlying project value $V_0$ with outlay (or salvage strike) $I$, time to expiry $T$, continuous risk-free rate $r_f$, volatility $\sigma$, and cash-flow leakage yield $\delta$:
>
> $$C = V_0 e^{-\delta T} N(d_1) - I e^{-r_f T} N(d_2)$$
>
> $$P_{\text{put}} = I e^{-r_f T} N(-d_2) - V_0 e^{-\delta T} N(-d_1)$$
>
> $$d_1 = \dfrac{\ln(V_0 / I) + (r_f - \delta + \tfrac{1}{2}\sigma^2) T}{\sigma \sqrt{T}} \qquad d_2 = d_1 - \sigma\sqrt{T}$$
>
> where $N(\cdot)$ is the standard normal cumulative distribution function from [[Probability & statistics]].
>
> Units: $C$, $P_{\text{put}}$, $V_0$, $I$ in pesos; $T$ in years; $r_f$, $\delta$, $\sigma$ in $\text{yr}^{-1}$; $d_1$, $d_2$ dimensionless.
>
> *(Hull 10e, Ch. 15, pp. 335-336 & Ch. 17, p. 377; Trigeorgis, Ch. 3, p. 95)*

### 4.1 Interpreting $N(d_1)$ and the option Greeks

The BSM equation is not a black box. Every piece has a direct engineering-economics interpretation:

- **$I e^{-r_f T}$** is the present value of the deferred capital outlay discounted at the risk-free rate.
- **$N(d_2)$** is the **risk-neutral probability** that the option finishes in the money ($V_T > I$) and the plant gets built.
- **Delta ($\Delta = \partial C / \partial V_0 = e^{-\delta T} N(d_1)$)** is the hedge ratio: the number of peso-units of the underlying project needed to replicate the option locally. For an out-of-the-money deferral option, $\Delta$ is small (near 0); for a deep in-the-money project, $\Delta \to e^{-\delta T}$.
- **Vega ($\mathcal{V} = \partial C / \partial \sigma = V_0 e^{-\delta T} \phi(d_1) \sqrt{T}$)** measures how many pesos of option value are gained for a unit increase in volatility $\sigma$, where $\phi(d_1) = \frac{1}{\sqrt{2\pi}} e^{-d_1^2/2}$ is the standard normal PDF. Vega peaks when the project is near breakeven ($V_0 \approx I$).
- **Cash-flow leakage ($\delta$)** captures what waiting costs: if a waste-heat recovery unit has a 10-year concession life and waiting 1 year permanently loses 1 year of electricity savings, $\delta$ acts like a continuous dividend yield (roughly $1/n$ per year for a level cash-flow concession) that pulls down the value of waiting and encourages earlier investment.

> [!tip] Quick fact
> - **Put-call parity** links deferral calls and abandonment puts with the same strike $I$ and expiry $T$: $C - P_{\text{put}} = V_0 e^{-\delta T} - I e^{-r_f T}$.
> - **When BSM breaks down:** BSM assumes a **single** European exercise date, constant $\sigma$, constant $I$, and lognormal $V_T$. Whenever a project has American early exercise with $\delta > 0$, staged outlays, or multiple interacting options, switch back to a **binomial lattice** (Section 3) or **dynamic Monte Carlo** (Section 6).

![[rov-mc-04-bsm-sensitivity-greeks.webp|520]]
*Fig. 4. BSM real option value versus underlying project present value $V_0$ for three volatility levels ($\sigma = 20\%, 35\%, 50\%$) against the intrinsic payoff $\max(V - I, 0)$. The marked point is Worked Example 4.*

> [!example] Worked Example 4. BSM valuation of a 3-year exclusive waste-heat ORC license
> An industrial cement plant holds a 3-year exclusive option to install a waste-heat Organic Rankine Cycle (ORC) power unit costing $I = \text{P}110.00\text{M}$. At current power tariffs, the unit's operating present value is $V_0 = \text{P}100.00\text{M}$ (static NPV $= -\text{P}10.00\text{M}$). Project value volatility is $\sigma = 35\%/\text{yr}$, the continuous risk-free rate is $r_f = 5\%/\text{yr}$, and delaying construction loses an effective cash-flow yield of $\delta = 4\%/\text{yr}$.
> (a) Compute the BSM value of the 3-year deferral option, its Delta, and its Vega.
> (b) Check how the option value changes if volatility is $20\%$ or $50\%$, or if cash-flow leakage is zero ($\delta = 0\%$).
>
> **Basis.** European exercise at $T = 3$ years; continuous compounding; standard normal CDF $N(z)$ and PDF $\phi(z)$.
>
> **(a) BSM valuation at $\sigma = 35\%$, $\delta = 4\%$**
>
> $\sigma\sqrt{T} = 0.35\sqrt{3} = 0.606218$
>
> $d_1 = \dfrac{\ln(100/110) + (0.05 - 0.04 + 0.5(0.35)^2)(3)}{0.606218} = \dfrac{-0.095310 + 0.213750}{0.606218} = 0.195375$
>
> $d_2 = 0.195375 - 0.606218 = -0.410843$
>
> Standard normal lookups: $N(0.195375) = 0.577450$; $N(-0.410843) = 0.340594$; $\phi(0.195375) = 0.391393$
>
> Discount factors: $e^{-\delta T} = e^{-0.12} = 0.886920$; $e^{-r_f T} = e^{-0.15} = 0.860708$
>
> $C = 100(0.886920)(0.577450) - 110(0.860708)(0.340594) = 51.2152 - 32.2467 = 18.9685\ \text{M PHP}$
>
> $\Delta = e^{-\delta T} N(d_1) = 0.886920(0.577450) = 0.5122$
>
> $\mathcal{V} = V_0 e^{-\delta T} \phi(d_1)\sqrt{T} = 100(0.886920)(0.391393)(1.732051) = 60.1266\ \text{M PHP}$ (or $\text{P}0.601\text{M}$ per $+1\%$ volatility)
>
> **(b) Volatility and leakage sensitivity**
>
> | Parameter Change | $C$ (P million) | Comparison to Base ($\text{P}18.97\text{M}$) |
> |---|---|---|
> | Lower volatility ($\sigma = 20\%, \delta = 4\%$) | 9.84 | $-\text{P}9.13\text{M}$ |
> | Base case ($\sigma = 35\%, \delta = 4\%$) | 18.97 | Base |
> | Higher volatility ($\sigma = 50\%, \delta = 4\%$) | 27.80 | $+\text{P}8.83\text{M}$ |
> | Zero leakage ($\sigma = 35\%, \delta = 0\%$) | 25.94 | $+\text{P}6.97\text{M}$ |
>
> > [!success] Answer
> > **(a) The 3-year ORC deferral option is worth $\text{P}18.97\text{M}$, with $\Delta = 0.512$ and Vega $\text{P}0.601\text{M}$ per percentage point of volatility.** (b) Raising $\sigma$ from $20\%$ to $50\%$ nearly triples the option value (from $\text{P}9.84\text{M}$ to $\text{P}27.80\text{M}$), while the $4\%$ annual cash-flow leakage costs $\text{P}6.97\text{M}$ compared with a zero-leakage option.

### 4.2 Estimating project volatility $\sigma$: the Marketed Asset Disclaimer (MAD)

Unlike a publicly traded stock, an industrial plant has no daily ticker price from which to compute historical return volatility. Three practical methods exist *(Copeland & Antikarov, Ch. 9, pp. 243-268)*:

1. **Comparable-firm (twin-security) proxy:** unlever the historical equity volatility of listed companies in the same sector (for example, Philippine geothermal or industrial power producers). Fast, but firm-wide volatility mixes multiple plants and corporate debt.
2. **Logarithmic cash-flow return method:** estimate $\sigma$ directly from historical or projected percentage changes in net operating cash flows. Simple, but ignores multi-year present-value smoothing.
3. **Copeland and Antikarov's Marketed Asset Disclaimer (MAD) Monte Carlo method:** treat the static DCF present value $V_0$ of the project itself as the best unbiased estimate of its market price if it were traded, hold $V_0$ **fixed** at its deterministic base value, simulate all uncertain Year-1 drivers (demand, price, unit cost) to compute the simulated Year-1 cash flow $CF_1$ plus remaining present value $V_1$, and take the sample standard deviation of the one-period log return:

$$z = \ln\!\left(\dfrac{CF_1 + V_1}{V_0}\right) \qquad \hat{\sigma}_{\text{MAD}} = s_z$$

> [!example] Worked Example 5. Estimating project volatility via the MAD Monte Carlo method
> A 5-year manufacturing line has a base deterministic output of $Q = 100{,}000\ \text{units/yr}$, unit selling price $P = \text{P}500$, unit variable cost $c = \text{P}300$, and fixed operating cost $FC = \text{P}4.00\text{M/yr}$ at $\text{MARR} = 12\%$. In Year 1, selling price follows a lognormal distribution with mean $\text{P}500$ and $\text{CV} = 10\%$, unit variable cost is triangular $(\text{P}280, \text{P}300, \text{P}325)$, and volume is normal with mean $100{,}000$ and $\sigma_Q = 6{,}000$. Assuming Year-1 state shifts persist over Years 2 to 5, simulate 20,000 trials in Python to estimate the annualized MAD project volatility $\hat{\sigma}_{\text{MAD}}$.
>
> **Basis.** Copeland-Antikarov MAD convention: $V_0$ is fixed at the deterministic base PV; $(P/A, 12\%, 5) = 3.604776$ and $(P/A, 12\%, 4) = 3.037349$; seeded `np.random.default_rng(2026)`.
>
> **Step 1. Deterministic anchor $V_0$**
>
> $CF_{\text{base}} = 100{,}000(500 - 300) - 4{,}000{,}000 = 16{,}000{,}000\ \text{PHP/yr}$
>
> $V_0 = CF_{\text{base}}(P/A, 12\%, 5) = 16{,}000{,}000(3.604776) = 57{,}676{,}419\ \text{PHP} = \text{P}57.68\text{M}$
>
> **Step 2. Seeded Monte Carlo log-return simulation (20,000 trials)**
>
> ```python
> import numpy as np, math
> rng = np.random.default_rng(2026)
> N = 20000
> pa5 = (1 - 1.12**(-5)) / 0.12
> pa4 = (1 - 1.12**(-4)) / 0.12
> V0 = 16e6 * pa5
> sig_ln = math.sqrt(math.log(1 + 0.10**2))
> mu_ln = math.log(500.0) - 0.5 * sig_ln**2
> P = rng.lognormal(mu_ln, sig_ln, N)
> c = rng.triangular(280.0, 300.0, 325.0, N)
> Q = rng.normal(100000.0, 6000.0, N)
> CF1 = Q * (P - c) - 4e6
> V1_plus_CF1 = CF1 * (1.0 + pa4)
> z = np.log(V1_plus_CF1[V1_plus_CF1 > 0] / V0)
> print(f"mean_z = {z.mean():.4f}, sigma_MAD = {z.std(ddof=1):.4f}")
> ```
>
> **Step 3. Simulation output**
>
> Valid positive paths: $19{,}998 / 20{,}000$; sample mean $\bar{z} = 0.0429$; sample standard deviation $\hat{\sigma}_{\text{MAD}} = 0.3667$.
>
> > [!success] Answer
> > **Estimated annualized project volatility is $\hat{\sigma}_{\text{MAD}} = 36.7\%$.** Notice how operating leverage (the fixed cost of $\text{P}4.00\text{M/yr}$ and the spread $P - c$) amplifies a $10\%$ price volatility and $6\%$ volume volatility into a $36.7\%$ project-value volatility.

---

## 5. Advanced Monte Carlo risk analysis in capital budgeting

In [[Replacement, Breakeven and Risk]], Section 6.3 ran a basic 3-input Monte Carlo simulation assuming every input was statistically independent. Real engineering capital projects violate that assumption in two major ways: **tail-heavy cost overruns** are poorly represented by symmetric normal or sharp triangular curves, and **economic inputs move together** (high summer cooling loads coincide with high spot electricity tariffs; construction delays raise both CAPEX and working capital) *(Vose 3e, Ch. 10 & Ch. 13, pp. 273-392; Sullivan et al. 17e, Ch. 12)*.

### 5.1 Choosing engineering input distributions: PERT-Beta versus Triangular and Lognormal

When historical plant data are scarce, engineers elicit three expert estimates: minimum $a$, most likely (mode) $m$, and maximum $b$. Two distributions turn $(a, m, b)$ into a PDF:

- **Triangular $(a, m, b)$:** linear ramps to the mode; mean $\mu_{\text{Tri}} = (a + m + b)/3$, variance $\sigma^2_{\text{Tri}} = (a^2 + m^2 + b^2 - am - ab - mb)/18$. It places excessive probability mass in the extreme tails and has a sharp corner at $m$.
- **PERT-Beta $(a, m, b, \lambda)$:** a rescaled Beta distribution on $[a, b]$ with smoothness weight $\lambda = 4$ by default *(Vose 3e, Ch. 10, pp. 276-280)*. It puts four times the weight on the most likely value. That weighting gives a smooth bell shape with tighter tails than the triangular.

> [!info] PERT-Beta distribution parameters
> For expert bounds $[a, b]$, mode $m$, and shape weight $\lambda$ (standard $\lambda = 4$):
>
> $$\mu_{\text{PERT}} = \dfrac{a + \lambda m + b}{\lambda + 2} \qquad \sigma^2_{\text{PERT}} = \dfrac{(\mu_{\text{PERT}} - a)(b - \mu_{\text{PERT}})}{\lambda + 3}$$
>
> $$\alpha = 1 + \lambda\dfrac{m - a}{b - a} \qquad \beta = 1 + \lambda\dfrac{b - m}{b - a}$$
>
> A draw $X = a + (b - a)\,Y$ where $Y \sim \text{Beta}(\alpha, \beta)$.
>
> *(Vose 3e, Ch. 10, p. 276)*

For strictly positive, right-skewed quantities with no hard upper cap (such as fuel prices, electricity tariffs, or repair durations), use the **Lognormal distribution**: if $X \sim \text{Lognormal}(\mu_{\ln}, \sigma_{\ln}^2)$ has arithmetic mean $\mu_X$ and standard deviation $\sigma_X$, its log-space parameters are:

$$\sigma_{\ln} = \sqrt{\ln\!\left(1 + \left(\dfrac{\sigma_X}{\mu_X}\right)^2\right)} \qquad \mu_{\ln} = \ln(\mu_X) - \dfrac{1}{2}\sigma_{\ln}^2$$

### 5.2 Modeling correlated inputs: Gaussian copula and Cholesky decomposition

Ignoring positive correlation between two favorable variables (such as cooling energy saved $E$ and peak electricity tariff $r_e$) **understates** project risk because the simulation misses the joint scenarios where both drop together or both spike together. Conversely, ignoring positive correlation between revenue and cost **overstates** risk because natural hedging is lost.

To generate correlated draws from arbitrary marginal distributions (PERT-Beta, Lognormal, Triangular) with target correlation matrix $\mathbf{R}$, use a **Gaussian copula with Cholesky decomposition** *(Vose 3e, Ch. 13, pp. 365-378)*:

1. Factor the symmetric positive-definite correlation matrix $\mathbf{R} = \mathbf{L}\mathbf{L}^T$, where $\mathbf{L}$ is lower triangular. For two variables with correlation $\rho$:
   $$\mathbf{R} = \begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix} \implies \mathbf{L} = \begin{bmatrix} 1 & 0 \\ \rho & \sqrt{1 - \rho^2} \end{bmatrix}$$
2. Draw independent standard normal variables $\mathbf{Z} \sim N(\mathbf{0}, \mathbf{I})$ and form correlated normals $\mathbf{Z}_{\text{corr}} = \mathbf{L}\mathbf{Z}$. In two dimensions:
   $$Z_{1,\text{corr}} = Z_1 \qquad Z_{2,\text{corr}} = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$$
3. Map each correlated normal to a uniform probability $U_j = \Phi(Z_{j,\text{corr}}) \in (0, 1)$ using the standard normal CDF $\Phi$.
4. Apply each input's inverse CDF (quantile function) $X_j = F_j^{-1}(U_j)$ to recover the exact desired marginal distribution while preserving rank correlation.

### 5.3 Variance reduction and convergence: Latin Hypercube Sampling (LHS)

Crude Monte Carlo draws each trial independently, so the standard error of the estimated mean present worth shrinks slowly as $\text{SE} = s_{\text{PW}} / \sqrt{N}$. Cutting the standard error in half requires **four times** as many trials ($4N$).

**Latin Hypercube Sampling (LHS)** accelerates convergence without changing the target distribution *(Vose 3e, Ch. 3, pp. 60-65)*:

1. Partition the $[0, 1]$ cumulative probability range of each input into $N$ equal-probability strata of width $1/N$.
2. Draw exactly one uniform sample inside each stratum for every input variable.
3. Randomly permute the $N$ stratum draws independently for each variable (or pair them via rank correlation / Cholesky) before applying $F_j^{-1}(U_j)$.

Because every tail stratum is guaranteed to be sampled once even at small $N$, LHS eliminates random clustering and typically reduces the standard error of $\text{E}[\text{PW}]$ by a factor of $3\times$ to $8\times$ at moderate sample sizes ($N = 500$ to $2{,}000$).

> [!tip] Quick fact
> - **PERT-Beta vs. Triangular:** for the same $(a, m, b)$, PERT-Beta has a smaller standard deviation and lighter extreme tails than Triangular and avoids artificial tail distortion in CAPEX estimates.
> - **Positive-definiteness check:** a $3 \times 3$ or larger correlation matrix $\mathbf{R}$ must have all positive eigenvalues for Cholesky factorization $\mathbf{R} = \mathbf{L}\mathbf{L}^T$ to exist. Inconsistent expert guesses (for example, $\rho_{12} = 0.9, \rho_{23} = 0.9, \rho_{13} = -0.5$) fail Cholesky and must be repaired before simulation.
> - **Sample size rule:** to estimate $\text{E}[\text{PW}]$ within $\pm \epsilon$ at $95\%$ confidence under crude Monte Carlo, you need $N \ge (1.96\,s / \epsilon)^2$.

![[rov-mc-05-correlated-mc-lhs.webp|560]]
*Fig. 5. Left: Gaussian-copula correlated draws ($\rho = +0.65$, blue) versus independent draws (gray) of annual energy savings and electricity tariff in Worked Example 6. Right: PERT-Beta versus Triangular PDF for the same CAPEX estimates (P24M, P28M, P36M).*

> [!example] Worked Example 6. Cholesky-correlated Monte Carlo and LHS on an industrial chiller retrofit
> A food-processing plant evaluates a 10-year variable-speed chiller and heat-recovery retrofit ($\text{MARR} = 12\%$, fixed salvage $S = \text{P}2.00\text{M}$). Four inputs are uncertain:
> - Initial CAPEX $I_0$: PERT-Beta $(a = \text{P}24\text{M},\ m = \text{P}28\text{M},\ b = \text{P}36\text{M})$
> - Annual energy savings $E$: PERT-Beta $(550,\ 750,\ 900)\ \text{MWh/yr}$
> - Electricity tariff $r_e$: Lognormal with mean $\text{P}9.50/\text{kWh}$ and std. dev. $\text{P}1.80/\text{kWh}$
> - Annual O&M $C_{\text{om}}$: Triangular $(\text{P}0.90\text{M},\ \text{P}1.20\text{M},\ \text{P}1.80\text{M/yr})$
>
> Hot-season cooling loads coincide with peak Philippine WESM electricity tariffs, creating a correlation $\rho(E, r_e) = +0.65$; $I_0$ and $C_{\text{om}}$ are independent.
> (a) Compute the PERT-Beta mean, standard deviation, and Beta shape parameters for $I_0$, and compare against Triangular $(24, 28, 36)$.
> (b) Write the 2-variable Cholesky factor for $(E, r_e)$ and compare 20,000 independent versus correlated Monte Carlo trials (`seed = 2026`).
> (c) Compare the standard error of $\text{E}[\text{PW}]$ across 100 replications of $N = 500$ trials using crude Monte Carlo versus Latin Hypercube Sampling.
>
> **Basis.** $(P/A, 12\%, 10) = 5.650223$; $(P/F, 12\%, 10) = 0.321973$; $\text{PW} = -I_0 + (E \cdot r_e / 1000 - C_{\text{om}})(P/A, 12\%, 10) + S(P/F, 12\%, 10)$ in P million.
>
> **(a) PERT-Beta versus Triangular moments for CAPEX $I_0$**
>
> $\mu_{\text{PERT}} = \dfrac{24 + 4(28) + 36}{6} = \dfrac{172}{6} = 28.6667\ \text{M PHP}$
>
> $\sigma_{\text{PERT}} = \sqrt{\dfrac{(28.6667 - 24)(36 - 28.6667)}{7}} = \sqrt{\dfrac{34.2222}{7}} = 2.2111\ \text{M PHP}$
>
> $\alpha = 1 + 4\dfrac{28 - 24}{36 - 24} = 2.3333 \qquad \beta = 1 + 4\dfrac{36 - 28}{36 - 24} = 3.6667$
>
> Triangular comparison: $\mu_{\text{Tri}} = (24 + 28 + 36)/3 = 29.3333\ \text{M PHP}$; $\sigma_{\text{Tri}} = 2.4944\ \text{M PHP}$ ($12.8\%$ wider spread).
>
> Base deterministic PW (at modes/mean): $\text{PW}_{\text{base}} = -28.00 + (750 \times 9.50 / 1000 - 1.20)(5.650223) + 2.00(0.321973) = \text{P}6.12\text{M}$.
>
> **(b) Cholesky factor and 20,000-trial comparison**
>
> For $\rho = 0.65$: $L_{21} = 0.65$ and $L_{22} = \sqrt{1 - 0.65^2} = \sqrt{0.5775} = 0.759934$, so $Z_{r_e,\text{corr}} = 0.65 Z_E + 0.759934 Z_{r_e}$.
>
> Lognormal tariff parameters: $\sigma_{\ln} = \sqrt{\ln(1 + (1.80/9.50)^2)} = 0.187805$; $\mu_{\ln} = \ln(9.50) - 0.5(0.187805)^2 = 2.233656$.
>
> | Statistic (20,000 trials) | Independent ($\rho = 0$) | Correlated ($\rho = +0.65$) | Effect of Correlation |
> |---|---|---|---|
> | Mean PW (P million) | 4.49 | 4.95 | $+\text{P}0.46\text{M}$ (covariance boost $\text{E}[E r_e] > \text{E}[E]\text{E}[r_e]$) |
> | Standard deviation $\sigma_{\text{PW}}$ (P million) | 8.71 | 10.59 | $+21.5\%$ wider spread |
> | Monte Carlo SE ($s/\sqrt{N}$, P million) | 0.062 | 0.075 | Both well below $\text{P}0.10\text{M}$ |
> | 5th percentile PW (P million) | $-8.56$ | $-10.57$ | $-\text{P}2.01\text{M}$ deeper downside tail |
> | 95th percentile PW (P million) | 20.12 | 23.86 | $+\text{P}3.74\text{M}$ higher upside |
> | Probability of loss $P(\text{PW} < 0)$ | $32.0\%$ | $34.7\%$ | $+2.7$ percentage points |
>
> **(c) Latin Hypercube Sampling (LHS) efficiency ($N = 500$, 100 replications)**
>
> Standard error of the 500-trial sample mean: crude Monte Carlo $\text{SE}_{\text{MC}} = \text{P}0.4305\text{M}$; Latin Hypercube $\text{SE}_{\text{LHS}} = \text{P}0.0572\text{M}$, a **$7.52\times$ reduction in standard error** (equivalent to running $7.52^2 \approx 56\times$ more crude trials).
>
> > [!success] Answer
> > **(a) CAPEX PERT-Beta has mean $\text{P}28.67\text{M}$, $\sigma = \text{P}2.21\text{M}$ ($\alpha = 2.33, \beta = 3.67$), tighter than Triangular ($\sigma = \text{P}2.49\text{M}$). (b) Ignoring the $+0.65$ tariff-load correlation understates $\sigma_{\text{PW}}$ by $18\%$ ($\text{P}8.71\text{M}$ vs. $\text{P}10.59\text{M}$) and understates the 5th-percentile loss by $\text{P}2.01\text{M}$. (c) LHS cuts the 500-trial mean standard error by $7.5\times$.**

---

## 6. Risk metrics and dynamic Monte Carlo with real options

Running 20,000 trials yields an empirical distribution of project present worth, not a single number. Turning that distribution into an engineering capital decision requires downside tail metrics and dynamic decision rules.

### 6.1 Tail risk metrics and stochastic dominance

Standard deviation treats upside surprises and downside losses identically. Capital-budgeting committees care primarily about **downside tail risk**, measured by three complementary statistics:

> [!info] Value at Risk (VaR) and Conditional Value at Risk (CVaR)
> For a confidence level $\alpha$ (commonly $95\%$, so the left-tail probability is $1 - \alpha = 5\%$):
>
> - **Value at Risk ($\text{VaR}_\alpha$)** is the $(1 - \alpha)$-quantile of the present worth distribution: the worst PW threshold not exceeded with probability $\alpha$. In loss form, $\text{Loss-VaR}_{95\%} = -Q_{0.05}(\text{PW})$.
> - **Conditional Value at Risk ($\text{CVaR}_\alpha$, or Expected Shortfall)** is the **conditional mean** of all outcomes in the worst $(1 - \alpha)$ tail:
>   $$\text{CVaR}_\alpha = \text{E}\!\left[\text{PW} \mid \text{PW} \le Q_{1-\alpha}(\text{PW})\right]$$
>
> Units: pesos (P or PHP).
>
> *(Vose 3e, Ch. 3; Hull 10e, Ch. 22)*

Why report $\text{CVaR}$ alongside $\text{VaR}$? Because $\text{VaR}_{95\%}$ tells you the threshold where the worst $5\%$ of outcomes **begin**, but says nothing about how large the losses become beyond that line. $\text{CVaR}_{95\%}$ averages the entire worst $5\%$ tail and satisfies **sub-additivity** (a coherent risk measure: diversifying two projects never increases combined $\text{CVaR}$).

When comparing two competing designs ($A$ and $B$), plot their empirical CDFs $F_A(x)$ and $F_B(x)$:
- **First-order stochastic dominance (FSD):** $A$ dominates $B$ if $F_A(x) \le F_B(x)$ for every PW level $x$ (strictly less for some $x$). Any decision-maker who prefers more money to less chooses $A$.
- **Second-order stochastic dominance (SSD):** if CDFs cross, $A$ dominates $B$ for all risk-averse investors if the cumulative area under $F_A$ never exceeds the cumulative area under $F_B$: $\int_{-\infty}^{x} F_A(t)\,dt \le \int_{-\infty}^{x} F_B(t)\,dt$ for all $x$.

### 6.2 Spearman rank-correlation tornado from Monte Carlo outputs

The one-variable tornado chart in [[Replacement, Breakeven and Risk]] moves one parameter at a time while freezing all others. From a Monte Carlo output table, compute the **Spearman rank correlation** $\rho_s(X_j, \text{PW})$ between each simulated input $X_j$ and the resulting $\text{PW}$. Spearman $\rho_s$ measures monotonic sensitivity across the **entire** joint probability space (capturing nonlinear products like $E \cdot r_e$ without requiring linearity).

> [!example] Worked Example 7. Tail risk metrics and Spearman rank-correlation tornado (chiller retrofit)
> Using the 20,000 correlated Monte Carlo trials from Worked Example 6, report $\text{E}[\text{PW}]$, $\sigma_{\text{PW}}$, $P(\text{PW} < 0)$, 5th-percentile $\text{VaR}_{95\%}$, $\text{CVaR}_{95\%}$, and the $95\%$ confidence interval on $\text{E}[\text{PW}]$. Rank the four uncertain inputs by Spearman rank correlation $\rho_s$ with $\text{PW}$.
>
> **Basis.** Correlated output vector `pw_corr` from Worked Example 6 ($N = 20{,}000$, `seed = 2026`).
>
> **Step 1. Tail risk and precision metrics**
>
> $\text{E}[\text{PW}] = \text{P}4.95\text{M}$; $\sigma_{\text{PW}} = \text{P}10.59\text{M}$; $\text{SE} = 10.5891 / \sqrt{20{,}000} = \text{P}0.0749\text{M}$
>
> $95\%$ confidence interval for true mean: $4.9545 \pm 1.96(0.0749) = [\text{P}4.81\text{M},\ \text{P}5.10\text{M}]$
>
> $P(\text{PW} < 0) = 34.73\%$
>
> $Q_{0.05}(\text{PW}) = -\text{P}10.57\text{M}$ (so $95\%$ Loss-VaR $= \text{P}10.57\text{M}$)
>
> $\text{CVaR}_{95\%} = \text{E}[\text{PW} \mid \text{PW} \le -10.57] = -\text{P}13.33\text{M}$ (average loss inside the worst $5\%$ tail is $\text{P}13.33\text{M}$, or $\text{P}2.76\text{M}$ worse than VaR)
>
> **Step 2. Spearman rank-correlation tornado ranking**
>
> | Input Variable | Spearman $\rho_s$ with PW | Direction and Engineering Action |
> |---|---|---|
> | Electricity tariff ($r_e$) | $+0.93$ | Dominant driver; consider fixed-tariff PPA or peak-shaving contract |
> | Annual energy savings ($E$) | $+0.80$ | Strong positive driver (reinforced by $+0.65$ correlation with $r_e$); verify load profile via sub-metering |
> | Initial CAPEX ($I_0$) | $-0.21$ | Moderate negative impact; lock in turnkey EPC contract |
> | Annual O&M ($C_{\text{om}}$) | $-0.10$ | Minor impact; standard maintenance budget suffices |
>
> > [!success] Answer
> > **Expected PW is $\text{P}4.95\text{M} \pm \text{P}0.15\text{M}$ ($95\%$ CI), but the project carries a $34.7\%$ chance of loss, a $95\%$ VaR of $-\text{P}10.57\text{M}$, and a $95\%$ CVaR of $-\text{P}13.33\text{M}$.** Electricity tariff ($\rho_s = +0.93$) and energy savings ($\rho_s = +0.80$) dominate project uncertainty, while CAPEX and O&M play secondary roles.

### 6.3 Integrating Monte Carlo with real options: dynamic path simulation

When a capital project has **multiple correlated stochastic inputs** evolving over time (fuel price, electricity price, carbon tax, and load factor) alongside **path-dependent managerial triggers**, a recombining binomial lattice becomes impractical. **Dynamic Monte Carlo simulation** combines both tools: simulate $N$ multi-year cash-flow paths forward, and at each decision epoch evaluate a rule (for example, abandon if expected continuation PV falls below salvage value $S_A$, or expand if demand exceeds capacity threshold $Q^*$).

For American-style options with multiple early-exercise dates, **Least-Squares Monte Carlo (Longstaff-Schwartz, 2001)** regresses discounted future payoffs across all simulated paths onto polynomial basis functions of the current state variables to estimate the continuation value at every decision date *(Hull 10e, Ch. 27; Longstaff & Schwartz, 2001)*. For a single intermediate decision epoch with a known analytical continuation value, the rule evaluates directly on every path.

> [!tip] Quick fact
> - **Real-world vs. risk-neutral simulation:** use **real-world** distributions and MARR when measuring physical risk metrics ($P(\text{PW} < 0)$, $\text{VaR}$, $\text{CVaR}$, operational cash budgets). Switch to **risk-neutral** drift ($r_f - \delta$) and discount at $r_f$ when computing market-consistent **no-arbitrage option prices** via Monte Carlo.
> - **Visual signature of an abandonment option:** in a PW histogram, adding an abandonment floor shears off the deep left tail and piles probability mass near the salvage cutoff, raising $\text{E}[\text{PW}]$ while substantially reducing $\text{VaR}$ and $\text{CVaR}$.

![[rov-mc-06-var-cvar-tornado-dynamic.webp|560]]
*Fig. 6. Left: Static versus dynamic (Year-2 abandonment) PW distributions for the hybrid microgrid in Worked Example 8 with left-tail truncation and improved VaR. Right: Monte Carlo Spearman rank-correlation tornado chart for Worked Example 7.*

> [!example] Worked Example 8. Dynamic Monte Carlo with an embedded Year-2 abandonment option
> A remote industrial park considers a 5-year standby diesel/solar hybrid microgrid costing $I_0 = \text{P}40.00\text{M}$ at $\text{MARR} = 10\%$. Annual net operating cash flows follow a discrete geometric random walk starting at $CF_0 = \text{P}10.50\text{M/yr}$ with drift $\mu = 2\%/\text{yr}$ and volatility $\sigma = 30\%/\text{yr}$:
> $$CF_t = CF_{t-1}\exp\!\left((\mu - \tfrac{1}{2}\sigma^2) + \sigma Z_t\right), \quad Z_t \sim N(0, 1),\ t = 1, \dots, 5$$
> At the end of Year 2 (after collecting $CF_1$ and $CF_2$), management observes $CF_2$ and may **abandon** the microgrid, selling the containerized gensets and inverters for net salvage $S_A = \text{P}26.00\text{M}$ instead of operating through Years 3 to 5.
> Simulate 20,000 paths (`seed = 2026`) and compare the static project against the dynamic project with the Year-2 abandonment trigger.
>
> **Basis.** Operational decision-rule simulation at $\text{MARR} = 10\%$; expected continuation cash flow at Year $2 + k$ given $CF_2$ is $\text{E}[CF_{2+k} \mid CF_2] = CF_2 e^{\mu k}$.
>
> **Step 1. Analytical Year-2 abandonment threshold**
>
> Continuation PV multiplier at $t = 2$:
>
> $M_{\text{cont}} = \sum_{k=1}^{3} \dfrac{e^{0.02 k}}{(1.10)^k} = \dfrac{1.020201}{1.10} + \dfrac{1.040811}{1.21} + \dfrac{1.061837}{1.331} = 0.927455 + 0.860174 + 0.797774 = 2.585403$
>
> Abandon at $t = 2$ whenever $2.585403\,CF_2 < 26.00 \iff CF_2 < \dfrac{26.00}{2.585403} = \text{P}10.06\text{M/yr}$.
>
> **Step 2. 20,000-path simulation comparison**
>
> Abandonment is triggered in **$50.48\%$** of simulated paths.
>
> | Performance Metric (20,000 paths) | Static Microgrid (No Abandonment) | Dynamic Microgrid (Year-2 Abandonment) | Impact of Real Option |
> |---|---|---|---|
> | Mean PW (P million) | 2.23 | 5.12 | $+\text{P}2.89\text{M}$ simulated ROV |
> | Standard deviation $\sigma_{\text{PW}}$ (P million) | 19.18 | 16.46 | $-14.2\%$ lower volatility |
> | 5th percentile $\text{VaR}_{95\%}$ (P million) | $-20.31$ | $-8.58$ | $+\text{P}11.73\text{M}$ downside protection |
> | Worst-5% tail $\text{CVaR}_{95\%}$ (P million) | $-23.06$ | $-10.00$ | $+\text{P}13.06\text{M}$ tail loss eliminated |
> | 95th percentile PW (P million) | 38.83 | 38.70 | Upside preserved intact |
>
> > [!success] Answer
> > **The Year-2 abandonment option adds $\text{P}2.89\text{M}$ in expected PW (lifting $\text{E}[\text{PW}]$ from $\text{P}2.23\text{M}$ to $\text{P}5.12\text{M}$), cuts the $95\%$ VaR loss by more than half (from $-\text{P}20.31\text{M}$ to $-\text{P}8.58\text{M}$), and reduces worst-tail $\text{CVaR}_{95\%}$ from $-\text{P}23.06\text{M}$ to $-\text{P}10.00\text{M}$ while keeping the upside tail intact.**

---

## 7. Self-checks

> [!question]- 1. A modular power plant has a static NPV of $-\text{P}3.0\text{M}$, yet its 2-year deferral option is valued at $+\text{P}11.0\text{M}$. Should the company build the plant today, reject it permanently, or hold the option?
> > [!success]- Answer
> > **Hold the option and wait.** Building today locks in a $-\text{P}3.0\text{M}$ loss, while rejecting permanently throws away an asset worth $+\text{P}11.0\text{M}$. The firm should keep the permit/option alive and invest later only if $V$ rises above $I$.

> [!question]- 2. Why does folding back a real-options decision tree using the underlying project's WACC/MARR overvalue a deferral call option?
> > [!success]- Answer
> > A call option is a leveraged claim on the underlying project (replicating it requires borrowing at $r_f$), so its true systematic risk and required discount rate $k_{\text{opt}}$ are **higher** than the underlying project's MARR $k$. Discounting at the lower $k$ produces an artificially high present value (as shown in Worked Example 1, where $k = 12\%$ overstated the option by $12.5\%$ against the true $k_{\text{opt}} = 26\%$).

> [!question]- 3. In a CRR binomial lattice with $\sigma = 30\%$, $r_f = 5\%$, $\delta = 0$, and $\Delta t = 1$ year, why is it never optimal to exercise an American deferral call at $t = 1$ even when $V_u > I$?
> > [!success]- Answer
> > Because $\delta = 0$, waiting loses zero operating cash flows while still earning risk-free interest on the unspent capital outlay $I$ and preserving the insurance against a Year-2 downturn. Early exercise of a deferral call becomes optimal only when cash-flow leakage $\delta > 0$ exceeds the interest saved and insurance value of waiting.

> [!question]- 4. Two engineers estimate the same project's CAPEX as minimum P20M, most likely P24M, maximum P36M. Engineer A uses a Triangular distribution; Engineer B uses a PERT-Beta ($\lambda = 4$). Which model gives the higher mean and wider standard deviation?
> > [!success]- Answer
> > **Engineer A (Triangular)** gives both a higher mean ($\text{P}26.67\text{M}$ vs. $\text{P}25.33\text{M}$) and a wider standard deviation ($\text{P}3.40\text{M}$ vs. $\text{P}2.91\text{M}$), because the triangular distribution gives equal weight ($1/3$) to the extreme upper bound P36M rather than weighting the mode four times.

> [!question]- 5. In a Monte Carlo simulation of an industrial boiler retrofit, steam demand $Q$ and fuel price $P_f$ are negatively correlated ($\rho = -0.60$). What happens to the simulated variance of annual fuel cost $Q \cdot P_f$ if you mistakenly simulate them as independent?
> > [!success]- Answer
> > You **overstate** the variance of annual fuel cost. Negative correlation provides a natural hedge (high fuel prices coincide with lower demand), so omitting $\rho = -0.60$ exaggerates both the high-cost and low-cost tails.

> [!question]- 6. A 10,000-trial crude Monte Carlo run gives $\sigma_{\text{PW}} = \text{P}8.0\text{M}$. What is the standard error of $\text{E}[\text{PW}]$, and how many trials are needed to cut that standard error in half?
> > [!success]- Answer
> > $\text{SE} = 8.0 / \sqrt{10{,}000} = \text{P}0.08\text{M}$. Because $\text{SE} \propto 1/\sqrt{N}$, cutting $\text{SE}$ in half (to $\text{P}0.04\text{M}$) requires **$4 \times 10{,}000 = 40{,}000$ trials** under crude Monte Carlo (or switching to Latin Hypercube Sampling).

> [!question]- 7. Project A and Project B both have $95\%$ Loss-VaR of $\text{P}10\text{M}$, but Project A has $\text{CVaR}_{95\%} = -\text{P}12\text{M}$ while Project B has $\text{CVaR}_{95\%} = -\text{P}25\text{M}$. What does this reveal?
> > [!success]- Answer
> > Both projects breach a $\text{P}10\text{M}$ loss $5\%$ of the time, but Project B has a much **heavier left tail**: when things go wrong in the worst $5\%$ of scenarios, Project B loses an average of $\text{P}25\text{M}$ compared with $\text{P}12\text{M}$ for Project A.

---

## Board-Exam Solving Guide (Under 3 Minutes)

This is an optional advanced topic beyond the core PRC Mechanical Engineering syllabus, so these problems rarely appear on the standard MESL exam. Use the six templates below for graduate coursework and industrial feasibility studies.

### Pattern 1. Replicating portfolio and 1-period risk-neutral option value

- **Spot it:** 1-period up/down project values $(V_u, V_d)$, outlay $I$ (or salvage $S_A$), risk-free rate $r_f$, asks for option value $C_0$.
- **3-Minute Steps:**
  1. Compute $u = V_u / V_0$ and $d = V_d / V_0$.
  2. Compute risk-neutral probability $p = [(1 + r_f) - d] / (u - d)$ (discrete) or $(e^{r_f \Delta t} - d) / (u - d)$ (continuous).
  3. Find terminal payoffs $C_u = \max(V_u - I, 0)$ and $C_d = \max(V_d - I, 0)$ (for abandonment put: $\max(S_A - V, 0)$).
  4. Discount at $r_f$: $C_0 = [p C_u + (1 - p) C_d] / (1 + r_f)$.
- **Traps and conventions:** ignore the real-world probability $q$ and project MARR $k$ when pricing the option; check that $d < 1 + r_f < u$ so $0 < p < 1$.
- **Sanity check:** $C_0 \ge \max(V_0 - I, 0)$ and $C_0 < V_0$.

### Pattern 2. Multi-period CRR binomial lattice

- **Spot it:** $V_0$, $I$ or $S_A$, volatility $\sigma$, $r_f$, horizon $T$, step size $\Delta t$.
- **3-Minute Steps:**
  1. Compute $u = e^{\sigma\sqrt{\Delta t}}$, $d = 1/u$, $p = (e^{(r_f - \delta)\Delta t} - d)/(u - d)$.
  2. Build the recombining forward tree of $V$ ($V_{ud} = V_0$).
  3. Write terminal payoffs at $t = T$.
  4. Fold back node by node: $F^{\text{cont}} = e^{-r_f \Delta t}[p F_u + (1 - p) F_d]$. For American options, take $\max(F^{\text{cont}}, \text{immediate exercise})$ at every intermediate node.
- **Traps and conventions:** for abandonment, track either **total value** $W = \max(V, S_A)$ (then subtract $V_0$ at the end) or **put value alone** $P = \max(S_A - V, 0)$; never mix the two in the same tree.
- **Sanity check:** American option value $\ge$ European option value; for $\delta = 0$ deferral call, American $=$ European.

### Pattern 3. Black-Scholes-Merton (BSM) continuous-time real option

- **Spot it:** European deferral/license option, continuous $r_f$, $\sigma$, $T$, optional leakage $\delta$.
- **3-Minute Steps:**
  1. Compute $\sigma\sqrt{T}$ and $\ln(V_0 / I)$.
  2. Compute $d_1 = [\ln(V_0/I) + (r_f - \delta + 0.5\sigma^2)T] / (\sigma\sqrt{T})$ and $d_2 = d_1 - \sigma\sqrt{T}$.
  3. Look up $N(d_1)$ and $N(d_2)$ from the standard normal table.
  4. Compute $C = V_0 e^{-\delta T} N(d_1) - I e^{-r_f T} N(d_2)$.
- **Traps and conventions:** do not drop the $\tfrac{1}{2}\sigma^2$ term in $d_1$; remember $N(-z) = 1 - N(z)$ for negative $d_1$ or $d_2$; enter $\sigma$, $r_f$, and $\delta$ as decimals (for example, $0.35$ for $35\%$).
- **Sanity check:** if $V_0 = I$ and $r_f = \delta$, $C \approx 0.4 V_0 e^{-\delta T}\sigma\sqrt{T}$.

### Pattern 4. PERT-Beta and Lognormal distribution parameterization

- **Spot it:** three-point expert estimate $(a, m, b)$ for CAPEX/cost, or arithmetic $(\mu_X, \sigma_X)$ for a lognormal tariff/price.
- **3-Minute Steps:**
  1. PERT-Beta ($\lambda = 4$): $\mu = (a + 4m + b)/6$, $\sigma = \sqrt{(\mu - a)(b - \mu)/7}$, $\alpha = 1 + 4(m - a)/(b - a)$, $\beta = 1 + 4(b - m)/(b - a)$.
  2. Lognormal: $\sigma_{\ln} = \sqrt{\ln(1 + (\sigma_X/\mu_X)^2)}$, $\mu_{\ln} = \ln(\mu_X) - 0.5\sigma_{\ln}^2$.
- **Traps and conventions:** never plug $\mu_X$ and $\sigma_X$ directly into `rng.lognormal(mean, sigma)` in NumPy or Excel, which expect the **log-space** parameters $(\mu_{\ln}, \sigma_{\ln})$.
- **Sanity check:** $\mu_{\text{PERT}}$ sits between $m$ and $\mu_{\text{Tri}}$; $\sigma_{\text{PERT}} < \sigma_{\text{Tri}}$; $\sigma_{\ln} \approx \sigma_X/\mu_X$ when $\text{CV} < 0.25$.

### Pattern 5. Two-variable Cholesky correlated draw

- **Spot it:** two independent standard normals $(Z_1, Z_2)$ and target correlation $\rho$.
- **3-Minute Steps:**
  1. Keep $Z_{1,\text{corr}} = Z_1$.
  2. Compute $Z_{2,\text{corr}} = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$.
  3. Convert to uniforms $U_j = \Phi(Z_{j,\text{corr}})$ and invert marginal CDFs $X_j = F_j^{-1}(U_j)$.
- **Traps and conventions:** $|\rho| \le 1$ is required; preserve the sign of $\rho$.
- **Sanity check:** $\text{Var}(Z_{2,\text{corr}}) = \rho^2(1) + (1 - \rho^2)(1) = 1$, and $\text{Cov}(Z_1, Z_{2,\text{corr}}) = \rho$.

### Pattern 6. Monte Carlo convergence and tail risk

- **Spot it:** $N$ simulated trials, sample std. dev. $s$, 5th percentile, worst-tail mean.
- **3-Minute Steps:**
  1. Standard error of mean: $\text{SE} = s / \sqrt{N}$; $95\%$ CI $= \bar{x} \pm 1.96\,\text{SE}$.
  2. Required trials for tolerance $\epsilon$: $N = (1.96\,s / \epsilon)^2$.
  3. Sort the $N$ simulated PWs ascending: $Q_{0.05}$ is at index $0.05 N$; $\text{CVaR}_{95\%}$ is the average of the lowest $0.05 N$ values.
- **Traps and conventions:** $\text{CVaR}_{95\%}$ is always **more negative** (worse) than $Q_{0.05}(\text{PW})$; do not confuse $\sigma_{\text{PW}}$ (project risk) with $\text{SE}$ (simulation sampling noise).
- **Sanity check:** $\text{CVaR}_{95\%} \le Q_{0.05}(\text{PW}) \le \text{Median} \approx \text{E}[\text{PW}]$ (for near-symmetric PW).

---

## Appendix A. Formula sheet

**Notation.** $V_0$ current underlying project present value, $I$ capital outlay (strike), $S_A$ abandonment salvage value, $T$ option life (years), $\Delta t$ lattice step, $r_f$ risk-free rate, $\delta$ continuous cash-flow leakage yield, $\sigma$ annualized project volatility, $N(\cdot)$ and $\phi(\cdot)$ standard normal CDF and PDF, $\rho$ correlation coefficient, $N_{\text{sim}}$ number of Monte Carlo trials.

**A.1 Real options framework and CRR binomial lattice** *(Dixit & Pindyck; Trigeorgis; Hull 10e, Ch. 13)*

| Quantity | Relation |
|---|---|
| Expanded (strategic) NPV | $\text{NPV}_{\text{expanded}} = \text{NPV}_{\text{static}} + \text{ROV}$ |
| Replicating portfolio (1-period) | $m = (C_u - C_d)/(V_u - V_d)$, $B = (C_d - m V_d)/(1 + r_f)$, $C_0 = m V_0 + B$ |
| CRR up and down factors | $u = e^{\sigma\sqrt{\Delta t}}$, $d = 1/u = e^{-\sigma\sqrt{\Delta t}}$ |
| Risk-neutral probability | $p = \left(e^{(r_f - \delta)\Delta t} - d\right) / (u - d)$ |
| Backward continuation value | $F^{\text{cont}}_{i,j} = e^{-r_f \Delta t}\left[p F_{i+1,j+1} + (1 - p) F_{i+1,j}\right]$ |
| American node value | $F_{i,j} = \max\left(F^{\text{cont}}_{i,j},\ \text{Immediate Exercise}_{i,j}\right)$ |
| Deferral / Expansion / Abandonment payoffs | $\max(V - I, 0)$; $V + \max(\alpha V - I_{\text{exp}}, 0)$; $\max(V, S_A)$ |

**A.2 Black-Scholes-Merton and MAD volatility** *(Hull 10e, Ch. 15; Copeland & Antikarov, Ch. 9)*

| Quantity | Relation |
|---|---|
| BSM European call (with leakage $\delta$) | $C = V_0 e^{-\delta T} N(d_1) - I e^{-r_f T} N(d_2)$ |
| BSM European put (with leakage $\delta$) | $P_{\text{put}} = I e^{-r_f T} N(-d_2) - V_0 e^{-\delta T} N(-d_1)$ |
| BSM arguments $d_1, d_2$ | $d_1 = \dfrac{\ln(V_0/I) + (r_f - \delta + \tfrac{1}{2}\sigma^2)T}{\sigma\sqrt{T}}$, $d_2 = d_1 - \sigma\sqrt{T}$ |
| Put-call parity | $C - P_{\text{put}} = V_0 e^{-\delta T} - I e^{-r_f T}$ |
| Option Delta and Vega | $\Delta = e^{-\delta T} N(d_1)$; $\mathcal{V} = V_0 e^{-\delta T} \phi(d_1)\sqrt{T}$ |
| MAD simulated log return | $z = \ln\!\left((CF_1 + V_1)/V_0\right)$, $\hat{\sigma}_{\text{MAD}} = s_z$ ($V_0$ fixed) |

**A.3 Monte Carlo distributions, correlation, and convergence** *(Vose 3e, Ch. 3, 10, 13)*

| Quantity | Relation |
|---|---|
| PERT-Beta mean and variance ($\lambda = 4$) | $\mu = (a + 4m + b)/6$, $\sigma^2 = (\mu - a)(b - \mu)/7$ |
| PERT-Beta shape parameters | $\alpha = 1 + 4(m - a)/(b - a)$, $\beta = 1 + 4(b - m)/(b - a)$ |
| Triangular mean and variance | $\mu = (a + m + b)/3$, $\sigma^2 = (a^2 + m^2 + b^2 - am - ab - mb)/18$ |
| Lognormal log-space parameters | $\sigma_{\ln} = \sqrt{\ln(1 + (\sigma_X/\mu_X)^2)}$, $\mu_{\ln} = \ln(\mu_X) - \tfrac{1}{2}\sigma_{\ln}^2$ |
| Cholesky factorization | $\mathbf{R} = \mathbf{L}\mathbf{L}^T$; $\mathbf{Z}_{\text{corr}} = \mathbf{L}\mathbf{Z}$; $U_j = \Phi(Z_{j,\text{corr}})$; $X_j = F_j^{-1}(U_j)$ |
| 2-variable Cholesky | $Z_{1,\text{corr}} = Z_1$, $Z_{2,\text{corr}} = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$ |
| Crude Monte Carlo standard error | $\text{SE} = s_{\text{PW}} / \sqrt{N_{\text{sim}}}$ |

**A.4 Risk metrics** *(Vose 3e, Ch. 3; Hull 10e, Ch. 22)*

| Quantity | Relation |
|---|---|
| Value at Risk (at confidence $\alpha$) | $Q_{1-\alpha}(\text{PW})$ (loss form: $-Q_{1-\alpha}(\text{PW})$) |
| Conditional Value at Risk (Expected Shortfall) | $\text{CVaR}_\alpha = \text{E}\!\left[\text{PW} \mid \text{PW} \le Q_{1-\alpha}(\text{PW})\right]$ |
| Simulated real option value | $\text{ROV} = \text{E}[\text{PW}_{\text{dynamic}}] - \text{E}[\text{PW}_{\text{static}}]$ |

---

## Appendix B. Board and practice traps

1. **Discounting real-option payoffs at the project MARR/WACC.** Options change the risk profile of cash flows; use risk-neutral probabilities and discount at $r_f$, never at WACC.
2. **Using static NPV as a reject-forever verdict.** A negative static NPV means "do not commit today," not "discard the opportunity." Check the deferral option value first.
3. **Treating multiple real options as additive.** Expansion, contraction, and abandonment options interact; evaluate them jointly in one lattice or simulation.
4. **Assuming volatility always reduces value.** Higher volatility hurts a rigid commitment via higher risk, but raises real option value by expanding the upside while flexibility caps the downside.
5. **Omitting cash-flow leakage ($\delta$) on finite concessions.** Waiting on a time-limited power-purchase agreement or mining lease permanently forfeits early cash flows; setting $\delta = 0$ overstates the value of waiting.
6. **Applying BSM to American abandonment or staged outlays.** BSM prices European single-date options only; use a binomial lattice or Least-Squares Monte Carlo when early exercise or multi-stage outlays matter.
7. **Letting $V_0$ vary inside MAD volatility estimation.** In Copeland and Antikarov's MAD method, $V_0$ is held **fixed** at the deterministic base PV; letting both $V_0$ and $V_1$ vary corrupts the return distribution.
8. **Passing arithmetic mean and std. dev. into software Lognormal functions.** NumPy, SciPy, and Excel require log-space parameters $(\mu_{\ln}, \sigma_{\ln})$ rather than arithmetic $(\mu_X, \sigma_X)$.
9. **Assuming input independence in Monte Carlo.** Omitting positive correlation between load and tariff understates $\sigma_{\text{PW}}$ and $\text{VaR}$; omitting positive correlation between revenue and variable cost overstates risk.
10. **Using non-positive-definite correlation matrices.** Hand-guessed pairwise correlations for 3+ variables often violate triangle-like consistency and cause Cholesky factorization to fail.
11. **Confusing Monte Carlo standard error ($\text{SE}$) with project risk ($\sigma_{\text{PW}}$).** Increasing $N_{\text{sim}}$ drives $\text{SE}$ toward zero, but never reduces the physical risk $\sigma_{\text{PW}}$ of the project.
12. **Reporting VaR without CVaR.** Two designs with identical $95\%$ VaR can have completely different extreme tail losses; always report $\text{CVaR}_{95\%}$ alongside $\text{VaR}_{95\%}$.

---

## Appendix C. Source index

**Table 1. Authoritative engineering-economy, real-options, and Monte Carlo references.**

| Source | Chapters / Pages | Used in |
|---|---|---|
| Dixit & Pindyck, *Investment Under Uncertainty* (1994) | Ch. 1 (pp. 3-25), Ch. 2 (pp. 26-58), Ch. 5-6 (pp. 135-211) | Sections 1, 2.2, 4 |
| Trigeorgis, *Real Options* (1996) | Ch. 1 (pp. 1-22), Ch. 3-4 (pp. 95-145), Ch. 7 (pp. 227-235) | Sections 1, 2.1, 2.2, 4 |
| Copeland & Antikarov, *Real Options: A Practitioner's Guide* (2001) | Ch. 1 (p. 13), Ch. 4 (pp. 93-128), Ch. 9 (pp. 243-280) | Sections 1.1, 2.1, 3.1, 4.2, Worked Example 5 |
| Hull, *Options, Futures, and Other Derivatives*, 10th ed. (2018) | Ch. 13 (pp. 276-299), Ch. 15 (pp. 324-354), Ch. 17 (p. 377), Ch. 22, Ch. 27 | Sections 1.1, 3.1, 4, 6.1, 6.3 |
| Vose, *Risk Analysis: A Quantitative Guide*, 3rd ed. (2008) | Ch. 3 (pp. 45-68), Ch. 10 (pp. 273-302), Ch. 13 (pp. 353-392) | Sections 5.1-5.3, 6.1, Worked Examples 6 and 7 |
| Blank & Tarquin, *Engineering Economy*, 8th ed. (2018); Sullivan et al., *Engineering Economy*, 17th ed. (2019) | Ch. 19 (pp. 512-546); Ch. 12 (pp. 495-535) | Sections 2, 5, bridge from [[Replacement, Breakeven and Risk]] |

**Table 2. Figures generated for this reading pack (stored in `Images/`).**

| Figure | File | Section | Data / Specification Basis |
|---|---|---|---|
| Fig. 1 | `rov-mc-01-npv-payoff-asymmetry.webp` | Section 1 | Static NPV $V - I$ vs. deferral payoff $\max(V - I, 0)$ and $T=1$ yr option curve for Worked Example 1 |
| Fig. 2 | `rov-mc-02-real-options-mapping.webp` | Section 2 | Four-panel payoff geometry of Defer, Expand, Abandon ($S_A = \text{P}75\text{M}$), and Contract options |
| Fig. 3 | `rov-mc-03-binomial-lattice.webp` | Section 3 | 2-period CRR recombining lattice for Worked Example 2 ($u=1.350, d=0.741, p=0.510$) |
| Fig. 4 | `rov-mc-04-bsm-sensitivity-greeks.webp` | Section 4 | BSM call value vs. $V_0$ for $\sigma = 20\%, 35\%, 50\%$ ($\delta = 4\%$) highlighting Worked Example 4 |
| Fig. 5 | `rov-mc-05-correlated-mc-lhs.webp` | Section 5 | Cholesky Gaussian-copula scatter ($\rho = +0.65$) and PERT-Beta vs. Triangular CAPEX PDF (Worked Example 6) |
| Fig. 6 | `rov-mc-06-var-cvar-tornado-dynamic.webp` | Section 6 | Static vs. dynamic Year-2 abandonment PW histogram with VaR (Example 8) and Spearman tornado (Example 7) |
