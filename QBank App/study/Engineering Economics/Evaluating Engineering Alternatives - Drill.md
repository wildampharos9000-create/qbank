---
type: drill-set
generated: drill_to_md
drill: econ-evaluating-engineering-alternatives
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Evaluating Engineering Alternatives"
companion: "[[Evaluating Engineering Alternatives - Reviewer]]"
tags:
  - drill
---
# Evaluating Engineering Alternatives - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Evaluating Engineering Alternatives - Reviewer]].

## Formulas from memory

> [!question]- EEAF1. Present worth ($PW$) of a cash flow series and its equivalence links to $FW$ and $AW$ over the same service period
> $$PW = \sum_{t=0}^{n} \frac{C_t}{(1+i)^t}, \qquad FW = PW(F/P,i,n), \qquad AW = PW(A/P,i,n)$$ in pesos (at $t=0$ for $PW$), where $i$ is the MARR.

> [!question]- EEAF2. Future worth ($FW$) of a cash flow series at MARR $i$ over $n$ years
> $$FW = \sum_{t=0}^{n} C_t(1+i)^{n-t} = PW(F/P,i,n)$$ in pesos at time $n$. A single project is acceptable when $FW \ge 0$.

> [!question]- EEAF3. Three algebraically identical forms of Capital Recovery ($CR$) for first cost $P$, salvage $S$, life $n$, and rate $i$
> $$CR = P(A/P,i,n) - S(A/F,i,n) = (P - S)(A/P,i,n) + Si = (P - S)(A/F,i,n) + Pi$$ in pesos per year (using $(A/P) = (A/F) + i$).

> [!question]- EEAF4. Equivalent Uniform Annual Cost ($EUAC$) and Annual Worth ($AW$)
> $$EUAC = CR + \text{annual operating costs}, \qquad AW = \text{annual revenue} - EUAC$$ in pesos per year. Accept a single project when $AW \ge 0$.

> [!question]- EEAF5. Two-rate annual cost when capital is borrowed at loan rate $i_{\text{loan}}$ and the replacement sinking fund earns $i_{\text{sf}}$
> $$AC = P i_{\text{loan}} + (P - S)(A/F, i_{\text{sf}}, n) + \text{O\&M} + \text{tax}$$ in pesos per year. Each rate stays tied to its own role.

> [!question]- EEAF6. Capitalized cost ($CC$) with first cost $P_0$, perpetual annual cost $A$, and renewal $R$ every $k$ years, plus its link to $EUAC$
> $$CC = P_0 + \frac{A}{i} + \frac{R(A/F,i,k)}{i} = \frac{EUAC}{i}$$ in pesos at time $0$.

> [!question]- EEAF7. Internal rate of return ($i^*$) defining equation and linear interpolation formulas (by $PW$ and by factor $f$)
> $$\sum_{t=0}^{n} \frac{C_t}{(1+i^*)^t} = 0, \qquad i = i_1 + (i_2 - i_1)\frac{PW_1}{PW_1 - PW_2} = i_1 + (i_2 - i_1)\frac{f_1 - f}{f_1 - f_2}$$ with trial rates $i_1, i_2$ bracketing the root 1 to 2 percentage points apart.

> [!question]- EEAF8. Accounting rate of return (no life given) and Mandawe's sinking-fund ROR method
> $$\text{ROR}_{\text{acct}} = \frac{\text{net annual profit}}{\text{total investment}}$$ (including working capital). Mandawe's ROR subtracts sinking-fund depreciation $(P-S)(A/F,i,n)$ plus O&M and taxes from annual revenue before dividing by $P$.

> [!question]- EEAF9. External rate of return ($\text{ERR}$) with external rate $\varepsilon$ for receipts $R_t$ and costs $K_t$
> $$\text{ERR} = \left[\frac{\sum_{\text{receipts}} R_t(1+\varepsilon)^{n-t}}{\sum_{\text{costs}} K_t(1+\varepsilon)^{-t}}\right]^{1/n} - 1$$ Accept when $\text{ERR} \ge \text{MARR}$.

> [!question]- EEAF10. Simple payback period (plain textbook form) versus Mandawe's payout period with salvage value $S$
> $$n_p = \frac{\text{investment}}{\text{net annual cash flow}} \quad (\text{plain}), \qquad n_p = \frac{\text{investment} - S}{\text{net annual cash flow}} \quad (\text{Mandawe})$$ in years.

> [!question]- EEAF11. Closed-form discounted payback period for first cost $P$, uniform net annual cash flow $A$, and MARR $i$
> $$n = -\frac{\ln[1 - Pi/A]}{\ln(1 + i)}$$ in years (valid when $A > Pi$).

> [!question]- EEAF12. Conventional, modified (Mandawe), and incremental benefit-cost ($B/C$) ratios with benefits $B$ and disbenefits $D$
> $$\left(\frac{B}{C}\right)_{\text{conv}} = \frac{B - D}{C_{\text{cap}} + C_{\text{O\&M}}}, \qquad \left(\frac{B}{C}\right)_{\text{mod}} = \frac{B - D - C_{\text{O\&M}}}{C_{\text{cap}}}, \qquad \frac{\Delta(B - D)}{\Delta C} \ge 1$$ with all quantities on the same PW or AW basis.


## Problems with fresh numbers

### EEAP1

A proposed plant investment of P280000 will generate uniform annual revenue of P195000 for 6 years and have a salvage value of 10% of first cost. Annual O&M is P110000, and annual taxes and insurance are 5% of first cost. The company's MARR is 18% before income taxes.

> [!question]- Part 1. Find the net present worth (NPW) of the project in pesos.
> **Hint**
>
> Compute $S$, total annual outflow $\text{O\&M} + \text{tax}$, then $NPW = \text{rev}(P/A,i,n) + S(P/F,i,n) - P - \text{out}_{\text{yr}}(P/A,i,n)$.
>
> **Work**
>
> $S = 28,000.00$, $\text{out}_{\text{yr}} = 110000 + 280000(5/100) = 124,000.00$. $(P/A, 18\%, 6) = 3.49760$, $(P/F, 18\%, 6) = 0.37043$. $PW_{\text{in}} = 692,404.58$, $PW_{\text{out}} = 713,702.72$, so $NPW = -21,298.14$ pesos.
>
> **Answer:** $NPW = -21,298.14$ pesos

> [!question]- Part 2. Find the equivalent net future worth (NFW) at year 6 in pesos.
> **Hint**
>
> $NFW = NPW(F/P, i, n) = NPW(1+i)^n$
>
> **Work**
>
> $(F/P, 18\%, 6) = 2.69955$, so $NFW = (-21,298.14)(2.69955) = -57,495.47$ pesos.
>
> **Answer:** $NFW = -57,495.47$ pesos

### EEAP2

Machine 1 costs P75000, lasts 5 years with a salvage value of P14000, and requires P7000 per year in maintenance. A longer-lived Machine 2 lasts 10 years with a salvage value of P20000 and maintenance of P3000 per year. Money is worth 10% (repeatability assumed).

> [!question]- Part 1. Find the capital recovery ($CR_1$) and equivalent uniform annual cost ($EUAC_1$) of Machine 1 in pesos/yr.
> **Hint**
>
> $CR_1 = P_1(A/P,i,n_1) - S_1(A/F,i,n_1)$ and $EUAC_1 = CR_1 + M_1$.
>
> **Work**
>
> $(A/P, 10\%, 5) = 0.263797$, $(A/F, 10\%, 5) = 0.163797$. $CR_1 = 75000(0.263797) - 14000(0.163797) = 17,491.65$ pesos/yr; $EUAC_1 = 17,491.65 + 7000 = 24,491.65$ pesos/yr.
>
> **Answer:** $CR_1 = 17,491.65$ pesos/yr; $EUAC_1 = 24,491.65$ pesos/yr

> [!question]- Part 2. What is the maximum first cost the firm can afford to pay for Machine 2 so both machines have the same annual cost?
> **Hint**
>
> Set $P_2(A/P,i,n_2) - S_2(A/F,i,n_2) + M_2 = EUAC_1$ and solve for $P_2$.
>
> **Work**
>
> $(A/P, 10\%, 10) = 0.162745$, $(A/F, 10\%, 10) = 0.062745$. $P_2 = (24,491.65 - 3000 + 20000 \times 0.062745) / 0.162745 = 139,767.73$ pesos.
>
> **Answer:** $P_2 = 139,767.73$ pesos

### EEAP3

An ice plant evaluates equipment with first cost P800000, salvage value P40000, useful life 15 years, and annual maintenance P80000. Capital is borrowed at 18% per year, a replacement sinking fund earns 14% compounded annually, and annual tax is 1% of first cost.

> [!question]- Part 1. Find the required annual sinking-fund deposit in pesos/yr.
> **Hint**
>
> Use the sinking-fund rate $i_{\text{sf}}$: $d = (P - S)(A/F, i_{\text{sf}}, n)$.
>
> **Work**
>
> $(A/F, 14\%, 15) = 0.0228090$, so $d = (800000 - 40000)(0.0228090) = 17,334.81$ pesos/yr.
>
> **Answer:** $Sinking-fund deposit = 17,334.81$ pesos/yr

> [!question]- Part 2. Find the total equivalent annual cost in pesos/yr.
> **Hint**
>
> $AC = P i_{\text{loan}} + d + M + \text{tax}$ (interest uses the loan rate, not the sinking-fund rate).
>
> **Work**
>
> Interest $= 144,000.00$, tax $= 8,000.00$, so $AC = 144,000.00 + 17,334.81 + 80000 + 8,000.00 = 249,334.81$ pesos/yr.
>
> **Answer:** $Annual cost = 249,334.81$ pesos/yr

### EEAP4

A municipal water structure requires an initial cost of P275000, perpetual annual maintenance of P25000, and a major renewal of P175000 every 12 years forever. The effective annual interest rate is 10%.

> [!question]- Part 1. Find the capitalized cost ($CC$) of the structure in pesos.
> **Hint**
>
> $CC = P_0 + A/i + R(A/F,i,k)/i$ (do not divide $P_0$ by $i$).
>
> **Work**
>
> $(A/F, 10\%, 12) = 0.046763$. $CC = 275000 + 25000/0.10 + 175000(0.046763)/0.10 = 606,835.80$ pesos.
>
> **Answer:** $CC = 606,835.80$ pesos

> [!question]- Part 2. Find the equivalent uniform annual cost ($EUAC$) for perpetual service in pesos/yr.
> **Hint**
>
> $EUAC = CC \times i$
>
> **Work**
>
> $EUAC = (606,835.80)(0.10) = 60,683.58$ pesos/yr.
>
> **Answer:** $EUAC = 60,683.58$ pesos/yr

### EEAP5

A small machine costs P20000, produces a net annual cash flow of P5600 for 8 years, and has a salvage value of P2000 at year 8. Use trial rates $i_1 = 22\%$ and $i_2 = 24\%$ to bracket and interpolate the rate of return.

> [!question]- Part 1. Compute $PW_1$ at 22% and $PW_2$ at 24% in pesos.
> **Hint**
>
> $PW(i) = -P + A(P/A,i,n) + S(P/F,i,n)$.
>
> **Work**
>
> At 22%: $PW_1 = -20000 + 5600(3.61927) + 2000(0.20376) = 675.42$. At 24%: $PW_2 = -20000 + 5600(3.42122) + 2000(0.17891) = -483.34$.
>
> **Answer:** $PW_1 = 675.42$ pesos; $PW_2 = -483.34$ pesos

> [!question]- Part 2. Find the linearly interpolated rate of return ($i^*$) in percent.
> **Hint**
>
> $i^* = i_1 + (i_2 - i_1) \dfrac{PW_1}{PW_1 - PW_2}$.
>
> **Work**
>
> $i^* = 22 + 2 \times \dfrac{ 675.42 }{ 675.42 - (-483.34) } = 23.17\%$.
>
> **Answer:** $i* = 23.17$ %

### EEAP6

A non-conventional project requires an initial outlay of P30000 at $t=0$, returns P90000 at the end of year 1, and incurs a P70000 decommissioning cost at the end of year 2. Both the external reinvestment rate and finance rate equal the MARR of 15%.

> [!question]- Part 1. Find the discounted present worth of costs ($PV_{\text{costs}}$ at $t=0$) and compounded future worth of receipts ($FV_{\text{receipts}}$ at $t=2$) in pesos.
> **Hint**
>
> Discount all outflows to $t=0$ and compound all inflows to $t=2$ at $\varepsilon = 15\%$.
>
> **Work**
>
> $PV_{\text{costs}} = 30000 + 70000/(1 + 0.15)^2 = 82,930.06$ pesos; $FV_{\text{receipts}} = 90000(1 + 0.15) = 103,500.00$ pesos.
>
> **Answer:** $PV_costs = 82,930.06$ pesos; $FV_receipts = 103,500.00$ pesos

> [!question]- Part 2. Find the External Rate of Return (ERR) in percent and the net present worth $PW$ at 15% in pesos.
> **Hint**
>
> $\text{ERR} = (FV_{\text{receipts}}/PV_{\text{costs}})^{1/2} - 1$; $PW = -C_0 + R_1(1+\varepsilon)^{-1} - C_2(1+\varepsilon)^{-2}$.
>
> **Work**
>
> $\text{ERR} = [(103,500.00/82,930.06)^{1/2} - 1] \times 100 = 11.72\%$; $PW = -4,669.19$ pesos.
>
> **Answer:** $ERR = 11.72$ %; $PW = -4,669.19$ pesos

### EEAP7

A new industrial unit costs P240000 and has an estimated salvage value of P20000. It raises annual gross revenue by P120000 while adding P10000 per year in O&M expenses. The company's MARR is 12%.

> [!question]- Part 1. Find the plain simple payback period and Mandawe's payout period (deducting salvage) in years.
> **Hint**
>
> Net annual cash flow $A = \text{rev} - \text{O\&M}$; plain is $P/A$ and Mandawe's form is $(P-S)/A$.
>
> **Work**
>
> $A = 120000 - 10000 = 110000$. Plain: $n_p = 240000/110000 = 2.18$ yr. Mandawe: $n_p = (240000 - 20000)/110000 = 2.00$ yr.
>
> **Answer:** $Plain payback = 2.182$ years; $Mandawe payout = 2.000$ years

> [!question]- Part 2. Using the closed-form formula at MARR 12% (without salvage), find the discounted payback period in years.
> **Hint**
>
> $n = -\ln[1 - Pi/A] / \ln(1 + i)$.
>
> **Work**
>
> $n = -\ln[1 - (240000)(0.12)/110000] / \ln(1 + 0.12) = 2.68$ years.
>
> **Answer:** $Discounted payback = 2.679$ years

### EEAP8

A public works project has a first cost of P600000, a life of 10 years, and a salvage value of P60000. Annual public benefits are P250000, annual disbenefits are P25000, and annual O&M cost is P40000. The government's interest rate is 12%.

> [!question]- Part 1. Find the annual capital recovery ($C_{\text{cap}}$) in pesos/yr and the conventional B/C ratio.
> **Hint**
>
> $C_{\text{cap}} = P(A/P,i,n) - S(A/F,i,n)$ and $(B/C)_{\text{conv}} = (B - D)/(C_{\text{cap}} + \text{O\&M})$.
>
> **Work**
>
> $(A/P, 12\%, 10) = 0.176984$, $(A/F, 12\%, 10) = 0.056984$. $C_{\text{cap}} = 102,771.45$ pesos/yr; $(B/C)_{\text{conv}} = (250000 - 25000)/(102,771.45 + 40000) = 1.58$.
>
> **Answer:** $C_cap = 102,771.45$ pesos/yr; $Conventional B/C = 1.576$

> [!question]- Part 2. Find the modified (Mandawe) B/C ratio and the annual net benefit ($B - D - C$) in pesos/yr.
> **Hint**
>
> $(B/C)_{\text{mod}} = (B - D - \text{O\&M})/C_{\text{cap}}$ and $\text{Net Benefit} = B - D - C_{\text{cap}} - \text{O\&M}$.
>
> **Work**
>
> $(B/C)_{\text{mod}} = (250000 - 25000 - 40000)/102,771.45 = 1.80$; $\text{Net Benefit} = 82,228.55$ pesos/yr.
>
> **Answer:** $Modified B/C = 1.800$; $Net annual benefit = 82,228.55$ pesos/yr


## Terms

> [!question]- EEAT1. Minimum Attractive Rate of Return (MARR)
> The lowest return an organization will accept on a proposed investment, set as a policy decision of management from cost of capital, risk, and alternative returns. It is used as $i$ in PW, FW, and AW and as the benchmark for ROR.

> [!question]- EEAT2. Mutually exclusive alternatives vs. independent projects, and do-nothing
> Mutually exclusive alternatives rule each other out (pick at most one for one job); independent projects are each judged individually against MARR; do-nothing is the implicit status-quo option any revenue project must beat.

> [!question]- EEAT3. Revenue alternative vs. cost alternative
> A revenue alternative has both income and cost (largest PW/FW/AW wins); a cost alternative has only costs, so the lowest equivalent cost (smallest PW of cost or smallest EUAC) wins.

> [!question]- EEAT4. Repeatability assumption
> The assumption that service is needed over a long horizon and each asset is replaced at the end of its life by an identical unit with the same cash flows, making the comparison period the LCM of lives and making one-cycle AW equal to LCM-cycle AW.

> [!question]- EEAT5. Study period
> A fixed planning horizon shorter than the asset lives over which alternatives are compared without assuming replacement; any remaining asset value at the cutoff is credited as an estimated market value.

> [!question]- EEAT6. Capital recovery (CR) and Equivalent Uniform Annual Cost (EUAC)
> Capital recovery is the uniform annual cost that recovers first cost $P$, accounts for salvage $S$ at year $n$, and pays interest $i$. EUAC is capital recovery plus annual operating, maintenance, power, and tax costs.

> [!question]- EEAT7. Capitalized cost (CC)
> The present worth of providing a service perpetually (infinite life), equal to $EUAC/i$, used for long-lived infrastructure such as dams, bridges, pipelines, and roofs.

> [!question]- EEAT8. Internal Rate of Return (IRR) vs. External Rate of Return (ERR / MIRR)
> IRR is the rate $i^*$ that makes net $PW = 0$ (rate earned on unrecovered balance). ERR discounts all outflows to $t=0$ and compounds all inflows to $t=n$ at an external rate $\varepsilon$ (usually MARR) to guarantee a single unique root; MIRR allows separate finance and reinvestment rates.

> [!question]- EEAT9. Incremental rate of return ($\Delta\text{ROR}$), defender, and challenger
> The IRR of the cash-flow difference (higher-cost challenger minus lower-cost defender). If $\Delta\text{ROR} \ge \text{MARR}$, the extra investment is justified and the challenger becomes the new defender.

> [!question]- EEAT10. Benefits ($B$), disbenefits ($D$), and costs ($C$) in public project analysis
> Benefits $B$ are advantages to the public; disbenefits $D$ are negative consequences to the public (such as lost farmland or added traffic) subtracted from $B$; costs $C$ are the government's capital and O&M outlays less salvage.


## Theory check

> [!question]- EEAC1. Why do PW, FW, and AW always agree on accept/reject and ranking over the same service period?
> Because $FW = PW(F/P,i,n)$ and $AW = PW(A/P,i,n)$ multiply every alternative's PW by the exact same positive factor at the common $i$ and $n$, preserving signs and ordering.

> [!question]- EEAC2. Why is comparing PWs over unequal lives invalid, and why is EUAC preferred when the LCM is large?
> Unequal-life PWs measure different durations of service (two projects with equal PW and different lives have different annual cash flows). Under repeatability, one-cycle EUAC equals LCM-cycle EUAC, avoiding long replacement chains such as a 91-year LCM for 7- and 13-year machines.

> [!question]- EEAC3. How does salvage value enter EUAC, and does it ever reduce annual operating cost?
> Salvage value $S$ reduces capital recovery through $-S(A/F,i,n)$ (or $(P-S)(A/P,i,n)+Si$). It never reduces annual maintenance or operating costs.

> [!question]- EEAC4. What do Descartes' rule of signs and Norstrom's criterion tell you about multiple IRR roots?
> Descartes' rule states that positive roots of $PW(i)=0$ are at most the number of sign changes in the net cash flow sequence. Norstrom's criterion guarantees a unique positive root if the cumulative cash flow starts negative and changes sign only once.

> [!question]- EEAC5. Why can choosing the mutually exclusive alternative with the highest standalone IRR pick the wrong project?
> A smaller investment earning a high IRR can generate less total wealth (lower PW at MARR) than a larger investment whose extra capital still earns above the MARR. Incremental ROR checks whether the extra outlay itself beats the MARR.

> [!question]- EEAC6. When linearly interpolating IRR between two trial rates on a standard convex $PW(i)$ curve, is the interpolated rate slightly high or slightly low?
> Slightly high. Because the convex $PW(i)$ curve bows below the straight chord connecting $(i_1, PW_1)$ and $(i_2, PW_2)$, the chord crosses zero to the right of the true root.

> [!question]- EEAC7. Why is payback period only a screening tool, and how does discounted payback compare to simple payback?
> Payback ignores all cash flows after the payback year (and simple payback ignores the time value of money), so it can favor a money-losing short project over a profitable longer one. Discounted payback always exceeds simple payback because discounting shrinks each future inflow.

> [!question]- EEAC8. Can a project have a conventional $B/C < 1$ and a modified $B/C > 1$? Why or why not?
> No. Both $(B-D)/(C_{\text{cap}}+C_{\text{O\&M}}) > 1$ and $(B-D-C_{\text{O\&M}})/C_{\text{cap}} > 1$ reduce to the exact same inequality $B - D - C_{\text{O\&M}} > C_{\text{cap}}$. They differ in numerical size, never in accept/reject verdict.
