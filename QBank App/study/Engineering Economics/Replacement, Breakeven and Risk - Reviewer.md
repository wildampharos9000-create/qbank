---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Engineering economy: costs & decisions"
drill: econ-replacement-breakeven-and-risk
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
  - replacement-analysis
  - breakeven
  - inflation
  - risk
---

# Replacement, Breakeven and Risk - Reviewer

> [!abstract] What this lesson asks for
> - Identify defender, challenger, sunk cost, outsider-viewpoint first cost, and trade-in excess.
> - Find economic service life (ESL) by minimum EUAC and apply the one-year-later marginal cost test.
> - Compute break-even units and sales, profit, margin of safety, target-profit output, and two-point costs.
> - Solve two-alternative break-even, make-or-buy, highest order price, and timing break-even.
> - Read spider plots and tornado diagrams, and separate real from actual pesos using $i_f = i + f + if$.
> - Compute expected value, standard deviation, decision-tree fold-back values, and EVPI.

Full treatment and all 21 worked examples: [[Replacement, Breakeven and Risk]].

## 1. Terms

- **Defender**: existing asset currently in service.
- **Challenger**: best available replacement asset.
- **Sunk cost**: unrecoverable past expenditure, equal to book value minus market value. Excluded from future comparisons.
- **Outsider viewpoint**: evaluating both machines as a non-owner; the defender's first cost is current open-market value.
- **Trade-in allowance**: dealer price concession; any excess over open-market value discounts the challenger's list price.
- **Economic service life (ESL)**: holding period $k^*$ that minimizes equivalent uniform annual cost (EUAC).
- **Marginal cost ($\text{MC}_k$)**: extra cost of keeping an asset one more year (market-value loss, forgone interest on $S_{k-1}$, and O&M).
- **Contribution margin**: $p - v$ per unit, covering fixed cost first and then profit.
- **Margin of safety**: amount by which actual output or sales exceed break-even.
- **Make-or-buy**: comparing incremental in-house production cost against unit purchase price $p_{\text{buy}}$.
- **Sensitivity analysis**: varying one input at a time around the base case to measure effect on PW, AW, or ROR.
- **Spider plot**: measure of worth versus percent change in each input; steeper slopes mean higher sensitivity.
- **Tornado diagram**: horizontal bars of output swing for a fixed percent change (for example $\pm 20\%$), widest at top.
- **Real (constant) pesos**: cash flows in base-year purchasing power.
- **Actual (then-current) pesos**: nominal pesos paid or received in the year of each flow.
- **Expected value ($\text{E}[X]$)**: probability-weighted mean outcome, paired with $\sigma$ to report risk.
- **Decision tree**: squares (decisions, take max) and circles (chance, take expected value), folded back right to left.
- **Monte Carlo simulation**: repeated random draws from input distributions to estimate the PW distribution.

## 2. Formulas

Symbols: $P$ first cost, $S_k$ salvage/market value at year $k$, $M_k$ year-$k$ O&M, $G$ linear gradient, $i$ interest (real) rate, $f$ inflation rate, $i_f$ combined (market) rate, $n$ periods, $C_F$ fixed cost, $v$ variable cost/unit, $p$ selling price/unit, $x$ units. Factors follow [[Time Value of Money, Interest and Cash Flow Equivalence]].

**Replacement and ESL**

![[15.4-01-replacement-viewpoints.png|420]]
*Fig. 1. Outsider-viewpoint cash flows for defender and challenger.*

$$\text{Sunk cost} = \text{BV} - \text{MV}$$ $$\text{EUAC}_k = P(A/P,i,k) - S_k(A/F,i,k) + \text{AOC}_k$$ $$\text{AOC}_k = M_1 + G(A/G,i,k)$$ $$\text{MC}k = (S{k-1} - S_k) + iS_{k-1} + M_k \quad (S_0 = P)$$

Keep defender while $\text{MC}_{\text{defender}} < \text{EUAC}^*_C$; replace when $\text{MC}$ exceeds it.

![[15.4-02-esl-euac-curves.png|420]]
*Fig. 2. Falling capital recovery and rising O&M yield minimum EUAC at the ESL.*

**Cost-Volume-Profit (Breakeven)**

![[15.4-05-breakeven-chart.png|420]]
*Fig. 3. Income, fixed cost, variable cost, loss region, and profit region.*

$$x_{\text{BE}} = \frac{C_F}{p - v}, \qquad S_{\text{BE}} = \frac{C_F}{\text{CM}} = \frac{C_F}{1 - r}$$

where $v = \text{material} + \text{labor} + \text{variable overhead}$, $\text{CM} = (p - v)/p$, and $r = v/p$.

- Profit: $(p - v)x - C_F$
- Target profit $T$: $x = (C_F + T)/(p - v)$
- Margin of safety: $x - x_{\text{BE}}$ units or $(x - x_{\text{BE}})/x$
- Two-point costs: $v = (C_2 - C_1)/(x_2 - x_1)$, $C_F = C_1 - vx_1$

**Two Alternatives, Make or Buy, and Timing**

![[15.4-07-two-alternative-breakeven.png|420]]
*Fig. 4. Annual cost of two processes against output volume.*

$$x^* = \frac{C_{F1} - C_{F2}}{v_2 - v_1}, \qquad x^**{\text{make/buy}} = \frac{C_{F,\text{make}}}{p_{\text{buy}} - v_{\text{make}}}$$

With capital, $C_F = P(A/P,i,n) - S(A/F,i,n) + C_{F,\text{op}}$. For an order of $N$ units, highest buy price per unit $= (\text{set-up} + \text{days}\cdot C_{F,\text{day}} + Nv)/N$ (8-hour shift, whole days). Timing break-even for saving now $s$ vs. deferred outlay $D$:

$$n = \frac{\ln(D/s)}{\ln(1 + i)}$$

**Inflation**

$$F_t^{\text{real}} = \frac{F_t^{\text{actual}}}{(1+f)^t}, \qquad i_f = i + f + if, \qquad i = \frac{i_f - f}{1+f}$$

Replacement sinking fund (price inflates at $f$, fund earns $i_m$):

$$A = \left[C(1+f)^n - S\right](http://A/F,i_m,n)$$

**Expected Value and Decision Trees**

![[15.4-14-decision-tree.png|420]]
*Fig. 5. Decision tree with square decision nodes, circle chance nodes, and fold-back values.*

$$\text{E}[X] = \sum_j p_j x_j, \qquad \sigma^2 = \sum_j p_j(x_j - \text{E}[X])^2, \qquad \text{EVPI} = \text{EV}_{\text{perfect}} - \text{EV}_{\text{best}}$$

## 3. Worked answers

**1. Replacement, sunk cost, and trade-in** Given: Defender $\text{BV}=\text{P}350{,}000$, $\text{MV}=\text{P}220{,}000$, $n=5\text{ yr}$, $\text{AOC}=\text{P}95{,}000/\text{yr}$, $S=\text{P}40{,}000$. Challenger list $\text{P}900{,}000$, trade-in $\text{P}300{,}000$, $n=10\text{ yr}$, $\text{AOC}=\text{P}40{,}000/\text{yr}$, $S=\text{P}120{,}000$, $i=12\%$. $$\text{Sunk cost} = 350{,}000 - 220{,}000 = \boxed{\text{P}130{,}000}$$ $$\text{Challenger net} = 900{,}000 - (300{,}000 - 220{,}000) = \boxed{\text{P}820{,}000}$$ $$\text{EUAC}_D = 220{,}000(0.277410) - 40{,}000(0.157410) + 95{,}000 = \boxed{\text{P}149{,}733.75/\text{yr}}$$ $$\text{EUAC}_C = 820{,}000(0.176984) - 120{,}000(0.056984) + 40{,}000 = \boxed{\text{P}178{,}288.91/\text{yr}}$$ Decision: keep defender.

**2. Defender marginal cost test** Given: $\text{EUAC}^*_C=\text{P}219{,}274.83/\text{yr}$, $i=10\%$. Defender $S_0\text{--}S_3 = \text{P}200\text{k}, 150\text{k}, 105\text{k}, 70\text{k}$; $M_1\text{--}M_3 = \text{P}130\text{k}, 150\text{k}, 190\text{k}$. $$\text{MC}_1 = 50{,}000 + 0.10(200{,}000) + 130{,}000 = \text{P}200{,}000 < \text{EUAC}^*_C$$ $$\text{MC}_2 = 45{,}000 + 0.10(150{,}000) + 150{,}000 = \text{P}210{,}000 < \text{EUAC}^*_C$$ $$\text{MC}_3 = 35{,}000 + 0.10(105{,}000) + 190{,}000 = \text{P}235{,}500 > \text{EUAC}^*_C$$ $$\boxed{\text{Keep 2 years; replace at end of year 2}}$$

**3. Break-even, profit, margin of safety, and target** Given: Capacity $6{,}000\text{ units/yr}$, $p=\text{P}380$, $v=\text{P}140$, $C_F=\text{P}600{,}000/\text{yr}$, operating at $75\%$; target $T=\text{P}300{,}000/\text{yr}$. $$x_{\text{BE}} = \frac{600{,}000}{380-140} = \boxed{2{,}500\text{ units/yr}}, \qquad S_{\text{BE}} = 2{,}500(380) = \boxed{\text{P}950{,}000/\text{yr}}$$ $$\text{Profit}_{4{,}500} = 240(4{,}500) - 600{,}000 = \boxed{\text{P}480{,}000/\text{yr}}$$ $$\text{MOS} = 4{,}500 - 2{,}500 = \boxed{2{,}000\text{ units }(44.4\%)}$$ $$x_{\text{target}} = \frac{600{,}000+300{,}000}{240} = \boxed{3{,}750\text{ units/yr}}$$

**4. Minimum units with conditional bonus** Given: Base $C_F = \text{P}120{,}000/\text{yr}$, bonus $\text{P}5{,}000$ if sales reach $\text{P}150{,}000$, $p=\text{P}9/\text{L}$, $v=\text{P}5/\text{L}$. $$x_{\text{trial}} = \frac{120{,}000}{4} = 30{,}000\text{ L}\ (\text{sales P}270{,}000 > \text{P}150{,}000,\text{ add bonus})$$ $$x_{\text{BE}} = \frac{125{,}000}{4} = \boxed{31{,}250\text{ L/yr}}$$

**5. Two alternatives with capital** Given: $i=12\%$, $n=8\text{ yr}$. Process 1: $P=\text{P}900\text{k}$, $S=\text{P}100\text{k}$, $C_{F,\text{op}}=\text{P}60\text{k}$, $v=\text{P}14$. Process 2: $P=\text{P}250\text{k}$, $S=\text{P}20\text{k}$, $C_{F,\text{op}}=\text{P}25\text{k}$, $v=\text{P}38$. $$A_1 = 900{,}000(0.201303) - 100{,}000(0.081303) + 60{,}000 = \text{P}233{,}042.27/\text{yr}$$ $$A_2 = 250{,}000(0.201303) - 20{,}000(0.081303) + 25{,}000 = \text{P}73{,}699.65/\text{yr}$$ $$x^* = \frac{233{,}042.27 - 73{,}699.65}{38 - 14} = \boxed{6{,}639\text{ units/yr}}$$

**6. Breakeven in time** Given: Plan A $\text{P}6.0\text{M}$ now; Plan B $\text{P}4.5\text{M}$ now $+\text{P}2.5\text{M}$ at year $n$; $i=10\%$. $$1.5 = 2.5(1.10)^{-n} \implies n = \frac{\ln(2.5/1.5)}{\ln(1.10)} = \boxed{5.36\text{ years}}$$

**7. Inflation (constant vs. actual pesos)** Given: $P=\text{P}1{,}000{,}000$, saving $\text{P}300{,}000/\text{yr}$ in today's pesos for $6\text{ yr}$, $f=6\%$, real $i=8\%$. $$\text{PW} = -1{,}000{,}000 + 300{,}000(4.622880) = \boxed{\text{P}386{,}863.90}$$ $$i_f = 0.08 + 0.06 + (0.08)(0.06) = \boxed{14.48\%}$$ (Mixing constant pesos with $i_f$ gives $\text{P}151{,}426.68$.)

**8. Decision tree and EVPI (P million)** Given: $p(\text{high})=0.6$, $p(\text{low})=0.4$. Large: $+5.0, -1.5$. Small: $+1.0$ low; high gives expand $+3.8$ or hold $+2.5$. $$\text{D2} = \max(3.8, 2.5) = 3.8$$ $$\text{EV}_{\text{large}} = 0.6(5.0) + 0.4(-1.5) = 2.40\text{ M}$$ $$\text{EV}_{\text{small}} = 0.6(3.8) + 0.4(1.0) = \boxed{2.68\text{ M (build small, expand if high)}}$$ $$\text{EVPI} = [0.6(5.0) + 0.4(1.0)] - 2.68 = \boxed{\text{P}0.72\text{ million}}$$

## 4. Traps

- **Book value in replacement**: use market value now as defender first cost; book value minus market value is sunk.
- **Double-counting trade-in**: excess trade-in over market value discounts the challenger only; never inflate the defender.
- **Missing $iS_{k-1}$ in marginal cost**: interest on the beginning market value is part of keeping an asset another year.
- **Repeatability**: EUAC comparison of unequal lives assumes identical repeat cycles; otherwise fix a common study period.
- **Fixed items and threshold bonuses**: include salaries, rent, and depreciation (when stated) in $C_F$; test $S_{\text{BE}}$ before adding conditional bonuses.
- **Rounding break-even units**: round up mathematically; check if a printed key picks the nearest integer option.
- **Make-or-buy machine days**: board keys assume 8-hour shifts and whole days unless stated otherwise.
- **Mixing money types**: constant pesos pair with real rate $i$; actual pesos pair with combined rate $i_f$.
- **Dropping the cross term**: $i_f = i + f + if \ne i + f$; real rate is $(1+i_f)/(1+f) - 1$.
- **"Adjusted for inflation" wording**: "year-zero dollars" deflates using the market rate; asset "inflation-adjusted price" keys often compound at $i_f$ treating $i$ as real.
- **Expected value alone**: $\text{E}[X]$ hides downside spread; check $\sigma$ and loss probability when risk matters.
