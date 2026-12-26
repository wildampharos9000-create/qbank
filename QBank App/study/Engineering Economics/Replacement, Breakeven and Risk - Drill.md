---
type: drill-set
generated: drill_to_md
drill: econ-replacement-breakeven-and-risk
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Replacement, Breakeven and Risk"
companion: "[[Replacement, Breakeven and Risk - Reviewer]]"
tags:
  - drill
---
# Replacement, Breakeven and Risk - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Replacement, Breakeven and Risk - Reviewer]].

## Formulas from memory

> [!question]- RBRF1. Sunk cost of an existing asset (defender) in a replacement study
> $$\text{Sunk cost} = \text{BV} - \text{MV}$$ where $\text{BV}$ is current book value and $\text{MV}$ is current open-market value (in pesos). Sunk cost is excluded from future cost comparisons.

> [!question]- RBRF2. Equivalent uniform annual cost ($\text{EUAC}_k$) for holding an asset $k$ years (with first cost $P$, year-$k$ salvage $S_k$, and annual operating cost $\text{AOC}_k$)
> $$\text{EUAC}_k = P(A/P,i,k) - S_k(A/F,i,k) + \text{AOC}_k$$ equivalently $(P - S_k)(A/P,i,k) + iS_k + \text{AOC}_k$, in pesos per year. For linear gradient $G$, $\text{AOC}_k = M_1 + G(A/G,i,k)$.

> [!question]- RBRF3. One-year-later marginal cost ($\text{MC}_k$) of keeping an asset through year $k$
> $$\text{MC}_k = (S_{k-1} - S_k) + iS_{k-1} + M_k$$ with $S_0 = P$ for a new asset (or current market value for a defender), $S_k$ market value at year $k$, and $M_k$ year-$k$ O&M cost (pesos/yr).

> [!question]- RBRF4. Break-even output ($x_{BE}$) and break-even sales ($S_{BE}$) in cost-volume-profit analysis
> $$x_{BE} = \frac{C_F}{p - v}, \qquad S_{BE} = px_{BE} = \frac{C_F}{\text{CM}} = \frac{C_F}{1 - r}$$ where $\text{CM} = (p - v)/p$ is the contribution margin ratio and $r = v/p$ is variable cost as a fraction of sales.

> [!question]- RBRF5. Profit at output $x$, target-profit output for profit $T$, and margin of safety
> $$\text{Profit} = (p - v)x - C_F, \qquad x = \frac{C_F + T}{p - v}$$ Margin of safety $= x - x_{BE}$ (units) or $(x - x_{BE})/x$ (fraction of actual sales).

> [!question]- RBRF6. Variable cost per unit $v$ and fixed cost $C_F$ from two total-cost points $(x_1, C_1)$ and $(x_2, C_2)$
> $$v = \frac{C_2 - C_1}{x_2 - x_1}, \qquad C_F = C_1 - v x_1$$ assuming linear total cost $C = C_F + vx$ over the range.

> [!question]- RBRF7. Break-even volume $x^*$ between two cost alternatives and for a make-or-buy decision
> $$x^* = \frac{C_{F1} - C_{F2}}{v_2 - v_1}, \qquad x^*_{\text{make/buy}} = \frac{C_{F,\text{make}}}{p_{\text{buy}} - v_{\text{make}}}$$ With capital, include annual capital recovery $P(A/P,i,n) - S(A/F,i,n)$ in $C_F$.

> [!question]- RBRF8. Break-even time $n$ for deferring an outlay $D$ when the immediate saving is $s$ at interest rate $i$
> $$n = \frac{\ln(D / s)}{\ln(1 + i)}$$ derived from equating present worths: $s = D(1+i)^{-n}$ (in years).

> [!question]- RBRF9. Combined (market) interest rate $i_f$ and real interest rate $i$ under annual inflation rate $f$
> $$i_f = i + f + if, \qquad i = \frac{i_f - f}{1 + f} = \frac{1 + i_f}{1 + f} - 1$$ equivalently $1 + i_f = (1 + i)(1 + f)$.

> [!question]- RBRF10. Converting between actual (then-current) pesos and real (constant-value) pesos at year $t$, plus replacement sinking fund with inflation
> $$F_t^{\text{real}} = \frac{F_t^{\text{actual}}}{(1+f)^t}, \qquad F_t^{\text{actual}} = F_t^{\text{real}}(1+f)^t$$ Replacement fund deposit: $A = \left[C(1+f)^n - S\right](A/F, i_m, n)$, where $i_m$ is the rate earned by the fund.

> [!question]- RBRF11. Expected value $\text{E}[X]$, variance $\sigma^2$, and standard deviation $\sigma$ for discrete outcomes $x_j$ with probabilities $p_j$
> $$\text{E}[X] = \sum_j p_j x_j, \qquad \sigma^2 = \sum_j p_j (x_j - \text{E}[X])^2, \qquad \sigma = \sqrt{\sigma^2}$$ with $\sum_j p_j = 1$ and units matching $X$.

> [!question]- RBRF12. Expected value of perfect information ($\text{EVPI}$) in a decision tree
> $$\text{EVPI} = \text{EV}_{\text{perfect}} - \text{EV}_{\text{best}}$$ where $\text{EV}_{\text{perfect}}$ is the expected payoff when picking the best action after knowing each state of nature, and $\text{EV}_{\text{best}}$ is the best expected payoff without that information.


## Problems with fresh numbers

### RBRP1

An existing machine has a current book value of P340,000 and an open-market value today of P260,000. It can serve 4 more years with annual operating cost of P70,000 and a salvage value of P60,000 at the end of year 4. A challenger lists at P1,000,000, and the dealer offers a trade-in allowance of P320,000 for the old machine. Money is worth 10% per year.

> [!question]- Part 1. Find the sunk cost and the true outsider-viewpoint first cost of the challenger (in pesos).
> **Hint**
>
> $\text{Sunk cost} = \text{BV} - \text{MV}$; deduct the trade-in excess $(\text{TI} - \text{MV})$ from the challenger's list price.
>
> **Work**
>
> $\text{Sunk cost} = 340,000 - 260,000 = 80,000\text{ P}$; excess $= 320,000 - 260,000 = 60,000\text{ P}$; $P_{\text{chal}} = 1,000,000 - 60,000 = 940,000\text{ P}$
>
> **Answer:** $Sunk cost = 80,000$ P; $True challenger price = 940,000$ P

> [!question]- Part 2. Compute the equivalent uniform annual cost ($\text{EUAC}_D$) of keeping the defender using the outsider viewpoint.
> **Hint**
>
> $\text{EUAC}_D = \text{MV}(A/P, i, n_d) - S_d(A/F, i, n_d) + \text{OM}_d$
>
> **Work**
>
> $(A/P, 10\%, 4) = 0.315471$, $(A/F, 10\%, 4) = 0.215471$; $\text{EUAC}_D = 260,000(0.315471) - 60,000(0.215471) + 70,000 = 139,094.16\text{ P/yr}$
>
> **Answer:** $EUAC_D = 139,094.16$ P/yr

### RBRP2

A defender can be sold for P240,000 at the start of the coming year and for P200,000 at the end of that year. Its operating cost for the year is P160,000, and money is worth 15% per year. The best challenger has a minimum EUAC of P250,000 per year at its economic service life.

> [!question]- Part 1. Find the defender's one-year-later marginal cost ($\text{MC}$) for the coming year.
> **Hint**
>
> $\text{MC} = (S_{k-1} - S_k) + iS_{k-1} + M_k$
>
> **Work**
>
> $\text{MC} = (240,000 - 200,000) + (0.15)(240,000) + 160,000 = 40,000 + 36,000 + 160,000 = 236,000.00\text{ P/yr}$
>
> **Answer:** $MC = 236,000.00$ P/yr

> [!question]- Part 2. Find the difference $\text{MC} - \text{EUAC}^*_C$ in pesos per year (negative means keep the defender for this year; positive means replace now).
> **Hint**
>
> Subtract $\text{EUAC}^*_C$ from $\text{MC}$.
>
> **Work**
>
> $\text{MC} - \text{EUAC}^*_C = 236,000.00 - 250,000 = -14,000.00\text{ P/yr}$
>
> **Answer:** $MC - EUAC_C = -14,000.00$ P/yr

### RBRP3

A manufacturing plant has an annual capacity of 4,000 units and is operating at 80% of capacity. Each unit sells for P410 and has a variable cost of P110. Annual fixed costs are P750,000.

> [!question]- Part 1. Find the break-even output $x_{BE}$ (in units) and break-even sales $S_{BE}$ (in pesos).
> **Hint**
>
> $x_{BE} = C_F / (p - v)$ and $S_{BE} = p x_{BE}$.
>
> **Work**
>
> $p - v = 410 - 110 = 300\text{ P/unit}$; $x_{BE} = 750,000 / 300 = 2,500.00\text{ units}$; $S_{BE} = 410(2,500.00) = 1,025,000.00\text{ P}$
>
> **Answer:** $x_BE = 2,500.00$ units; $S_BE = 1,025,000.00$ P

> [!question]- Part 2. Find the annual profit (in pesos) and the margin of safety as a percentage of actual sales (%).
> **Hint**
>
> $x = \text{capacity} \times \text{utilization}$, $\text{Profit} = (p - v)x - C_F$, and $\text{MOS}\% = (x - x_{BE})/x \times 100$.
>
> **Work**
>
> $x = 4,000(80/100) = 3,200\text{ units}$; $\text{Profit} = 300(3,200) - 750,000 = 210,000.00\text{ P}$; $\text{MOS} = (3,200 - 2,500.00)/3,200 \times 100 = 21.88\%$
>
> **Answer:** $Profit = 210,000.00$ P; $Margin of safety = 21.88$ %

### RBRP4

Two processes are compared over an equal life of 6 years at 15% interest. Process 1 costs P1,100,000, has salvage value P60,000, annual fixed operating cost P85,000, and variable cost P12/unit. Process 2 costs P350,000, has salvage value P20,000, annual fixed operating cost P25,000, and variable cost P44/unit.

> [!question]- Part 1. Find the total annual fixed cost (capital recovery plus fixed operating cost) of Process 1 ($A_1$) and Process 2 ($A_2$).
> **Hint**
>
> $A = P(A/P, i, n) - S(A/F, i, n) + C_{F,\text{op}}$
>
> **Work**
>
> $(A/P,15\%,6) = 0.264237$, $(A/F,15\%,6) = 0.114237$; $A_1 = 1,100,000(0.264237) - 60,000(0.114237) + 85,000 = 368,806.38\text{ P/yr}$; $A_2 = 350,000(0.264237) - 20,000(0.114237) + 25,000 = 115,198.18\text{ P/yr}$
>
> **Answer:** $A_1 = 368,806.38$ P/yr; $A_2 = 115,198.18$ P/yr

> [!question]- Part 2. Find the break-even annual output $x^*$ (in units/yr) at which the two processes have equal annual cost.
> **Hint**
>
> $x^* = (A_1 - A_2) / (v_2 - v_1)$
>
> **Work**
>
> $x^* = (368,806.38 - 115,198.18) / (44 - 12) = 7,925.3\text{ units/yr}$
>
> **Answer:** $x* = 7,925.3$ units/yr

### RBRP5

Plan A requires a single outlay of P5,250,000 today. Plan B requires P3,350,000 today plus a deferred outlay of P3,500,000 after $n$ years. Money is worth 8% per year.

> [!question]- Part 1. Find the break-even deferral time $n$ (in years) at which Plan A and Plan B have the same present worth.
> **Hint**
>
> Equate present worths: $P_A = P_{B1} + P_{B2}(1+i)^{-n}$, so $n = \ln(P_{B2} / (P_A - P_{B1})) / \ln(1+i)$.
>
> **Work**
>
> Initial saving $s = 5,250,000 - 3,350,000 = 1,900,000\text{ P}$; $n = \ln(3,500,000 / 1,900,000) / \ln(1 + 0.08) = 7.94\text{ years}$
>
> **Answer:** $n = 7.938$ yr

### RBRP6

A machine costs P600,000 today and will have a stated scrap value of P60,000 at the end of 12 years. Annual inflation is 5%, and a replacement sinking fund earns 12% per year (market rate).

> [!question]- Part 1. Find the inflated replacement price of an identical machine in year 12 and the required end-of-year sinking-fund deposit $A$ (in pesos).
> **Hint**
>
> $F = C(1+f)^n$ and $A = (F - S)(A/F, i_m, n)$.
>
> **Work**
>
> $F = 600,000(1 + 0.05)^{ 12 } = 1,077,513.80\text{ P}$; needed $= 1,077,513.80 - 60,000 = 1,017,513.80\text{ P}$; $(A/F, 12\%, 12) = 0.041437$; $A = 1,017,513.80(0.041437) = 42,162.52\text{ P/yr}$
>
> **Answer:** $Inflated price = 1,077,513.80$ P; $Annual deposit = 42,162.52$ P/yr

> [!question]- Part 2. Find the real interest rate $i$ (in %) earned by the sinking fund.
> **Hint**
>
> $i = (i_m - f) / (1 + f)$
>
> **Work**
>
> $i = (0.12 - 0.05) / (1 + 0.05) = 6.67\%$
>
> **Answer:** $Real rate = 6.667$ %

### RBRP7

A proposed project has present worth (in P million) of -0.4 under low demand (probability 0.25), 0.8 under medium demand (probability 0.40), and 2.2 under high demand (probability 0.35).

> [!question]- Part 1. Compute the expected present worth $\text{E}[\text{PW}]$ and standard deviation $\sigma$ (both in P million).
> **Hint**
>
> $\text{E}[\text{PW}] = \sum p_j x_j$ and $\sigma = \sqrt{\sum p_j (x_j - \text{E}[\text{PW}])^2}$.
>
> **Work**
>
> $\text{E}[\text{PW}] = 0.25(-0.4) + 0.40(0.8) + 0.35(2.2) = 0.990\text{ M}$; $\sigma^2 = 1.0099$; $\sigma = 1.005\text{ M}$
>
> **Answer:** $E[PW] = 0.9900$ P million; $sigma = 1.005$ P million

### RBRP8

A firm can build a large plant, build a small plant, or do nothing (PW = 0). Demand is high with probability 0.70 and low with probability 0.30. The large plant yields PW of P4.8M at high demand and P-2.4M at low demand. The small plant yields P0.6M at low demand; at high demand the firm can expand (PW P3.2M) or not expand (PW P2.4M).

> [!question]- Part 1. Fold back the decision tree to find the expected PW of the large plant ($\text{EV}_{\text{large}}$) and the small plant ($\text{EV}_{\text{small}}$) in P million.
> **Hint**
>
> At the later expansion node choose $\max(\text{expand}, \text{no expand})$, then take expected values at each chance node.
>
> **Work**
>
> $D_2 = \max(3.2, 2.4) = 3.2$; $\text{EV}_{\text{large}} = 0.70(4.8) + 0.30(-2.4) = 2.64\text{ M}$; $\text{EV}_{\text{small}} = 0.70(3.2) + 0.30(0.6) = 2.42\text{ M}$
>
> **Answer:** $EV_large = 2.640$ P million; $EV_small = 2.420$ P million

> [!question]- Part 2. Find the expected value of perfect information ($\text{EVPI}$) on demand in P million.
> **Hint**
>
> $\text{EV}_{\text{perfect}} = p_{\text{hi}}(\text{best at high}) + p_{\text{lo}}(\text{best at low})$, and $\text{EVPI} = \text{EV}_{\text{perfect}} - \text{EV}_{\text{best}}$.
>
> **Work**
>
> $\text{EV}_{\text{best}} = 2.64\text{ M}$; $\text{EV}_{\text{perfect}} = 0.70(4.8) + 0.30(0.6) = 3.54\text{ M}$; $\text{EVPI} = 3.54 - 2.64 = 0.90\text{ M}$
>
> **Answer:** $EVPI = 0.9000$ P million


## Terms

> [!question]- RBRT1. Defender and challenger
> The defender is the existing asset currently in service; the challenger is the best available replacement asset.

> [!question]- RBRT2. Outsider viewpoint
> Evaluating a replacement study as a stranger who owns neither asset, so the defender's first cost is its current open-market value rather than its book value or original purchase price.

> [!question]- RBRT3. Sunk cost
> Money already spent and unrecoverable by any present decision, equal to book value minus current market value for a defender. It is excluded from future comparisons.

> [!question]- RBRT4. Economic service life (ESL)
> The holding period $k^*$ that minimizes an asset's equivalent uniform annual cost ($\text{EUAC}$), yielding the lowest annual cost of ownership and operation.

> [!question]- RBRT5. Contribution margin
> The excess of selling price over variable cost per unit ($p - v$), which goes first toward covering fixed costs and thereafter directly into profit.

> [!question]- RBRT6. Margin of safety
> The amount by which actual output or sales exceed the break-even level, expressed as $x - x_{BE}$ units or $(x - x_{BE})/x$ of actual sales.

> [!question]- RBRT7. Spider plot vs. tornado diagram
> A spider plot graphs a measure of worth against percent change in each input (steeper slope means higher sensitivity and shows zero-crossing breakeven); a tornado diagram ranks inputs from widest to narrowest horizontal output swing for one fixed percent change.

> [!question]- RBRT8. Real (constant-value) pesos vs. actual (then-current) pesos
> Real pesos are expressed in base-year (usually year-0) purchasing power; actual pesos are the nominal pesos actually paid or received in the year each cash flow occurs.

> [!question]- RBRT9. Decision tree (squares, circles, and fold-back)
> A time-ordered diagram of decisions (squares, where the best branch is chosen) and uncertain events (circles, where expected value is taken), evaluated by folding back from right to left.

> [!question]- RBRT10. Monte Carlo simulation
> A numerical risk method that assigns probability distributions to uncertain inputs, draws thousands of random trial combinations to compute present worth, and estimates the output mean, spread, percentiles, and loss probability.


## Theory check

> [!question]- RBRC1. How should a dealer's trade-in allowance that exceeds the defender's open-market value be treated in a replacement study?
> Treat the excess over market value as a price discount on the challenger (reducing the challenger's first cost), while keeping the defender valued at its open-market value. Never count the excess as extra value for the defender.

> [!question]- RBRC2. Why does an asset's $\text{EUAC}$ curve reach a minimum at the economic service life instead of falling forever?
> Capital recovery falls at a decreasing rate as first cost is spread over more years, while annual operating cost rises with age. Once the drop in capital recovery is smaller than the rise in average operating cost, total $\text{EUAC}$ turns upward, right where marginal cost crosses $\text{EUAC}$ from below.

> [!question]- RBRC3. State the year-by-year replacement rule comparing a defender's marginal cost against a challenger.
> Keep the defender while its one-year-later marginal cost $\text{MC}_k$ is below the challenger's minimum annual cost $\text{EUAC}^*_C$, and replace it at the end of the last year in which $\text{MC}_k < \text{EUAC}^*_C$.

> [!question]- RBRC4. In a two-alternative cost-volume comparison, which alternative is cheaper below the break-even volume $x^*$ and which is cheaper above it?
> The alternative with the lower fixed cost is cheaper below $x^*$; the alternative with the lower variable cost per unit is cheaper above $x^*$.

> [!question]- RBRC5. Why are sunk costs and unavoidable fixed overhead excluded from a make-or-buy decision?
> Only incremental costs that change with the decision (variable make cost and avoidable fixed costs such as set-up, tooling, or dedicated machine time) affect the comparison against the purchase price.

> [!question]- RBRC6. What error occurs if constant-peso cash flows are discounted at the combined (market) rate $i_f$, and in which direction does it bias present worth?
> Inflation is removed twice (once by stating flows in constant pesos and again by using $i_f$), which understates the present worth of future benefits.

> [!question]- RBRC7. How do the two board-exam readings of "adjusted for inflation" differ when both an interest rate and an inflation rate are given?
> When asked for value in year-zero (today's) pesos, the stated rate is the market rate $i_f$ and the future sum is deflated as $P(1+i_f)^n/(1+f)^n$. When asked for an asset's inflation-adjusted future price with a real rate $i$, it compounds at the combined rate $P[(1+i)(1+f)]^n$.

> [!question]- RBRC8. Why is expected value alone not enough to judge a single risky engineering project, and what should accompany it?
> Expected value is a long-run average and hides downside dispersion; pair it with standard deviation $\sigma$ and the probability of a loss (PW $< 0$) to capture risk.
