---
type: drill-set
generated: drill_to_md
drill: econ-time-value-of-money-interest-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Time Value of Money, Interest and Cash Flow Equivalence"
companion: "[[Time Value of Money, Interest and Cash Flow Equivalence - Reviewer]]"
tags:
  - drill
---
# Time Value of Money, Interest and Cash Flow Equivalence - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Time Value of Money, Interest and Cash Flow Equivalence - Reviewer]].

## Formulas from memory

> [!question]- TVM1F1. Simple interest $I$ and future amount $F$ in terms of principal $P$, annual rate $i$, and time $n$ in years
> $$I = Pin \qquad F = P + I = P(1 + in)$$ with $n = d/360$ for ordinary interest and $n = d/365$ (or $d/366$ in a leap year) for exact interest.

> [!question]- TVM1F2. Discount $D$, rate of discount $d$, and the conversion between $d$ and equivalent interest rate $i$ for one period
> $$D = F - P, \quad d = \frac{D}{F} = \frac{i}{1+i}, \quad i = \frac{d}{1-d}$$ where $d$ is based on face value $F$ and $i$ is based on proceeds $P$.

> [!question]- TVM1F3. Single-payment compound amount $F$, present worth $P$, and number of periods $n$ to grow from $P$ to $F$
> $$F = P(1+i)^n, \quad P = F(1+i)^{-n}, \quad n = \frac{\ln(F/P)}{\ln(1+i)}$$ where $i$ is the rate per compounding period and $n$ is the number of periods.

> [!question]- TVM1F4. Effective annual interest rate $i_{\text{eff}}$ from a nominal annual rate $r$ compounded $m$ times per year
> $$i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^m - 1$$ where $i = r/m$ is the interest rate per compounding period.

> [!question]- TVM1F5. Equivalent nominal rate $r_2$ (compounded $m_2$ times per year) and rate per payment period $i_k$ ($k$ payments/year) from $i_{\text{eff}}$
> $$r_2 = m_2\left[(1 + i_{\text{eff}})^{1/m_2} - 1\right] \qquad i_k = (1 + i_{\text{eff}})^{1/k} - 1$$

> [!question]- TVM1F6. Continuous compounding formulas for compound amount $F$, present worth $P$, and effective annual rate $i_{\text{eff}}$
> $$F = Pe^{rn}, \quad P = Fe^{-rn}, \quad i_{\text{eff}} = e^r - 1$$ with $r$ as the nominal annual rate and $n$ in years (for $k$ payments per year, $i_k = e^{r/k} - 1$).

> [!question]- TVM1F7. Ordinary annuity present worth $(P/A, i, n)$ and future worth $(F/A, i, n)$ factors
> $$P = A\frac{1 - (1+i)^{-n}}{i}, \qquad F = A\frac{(1+i)^n - 1}{i}$$ where $P$ sits one period before the first payment and $F$ sits on the last payment.

> [!question]- TVM1F8. Sinking fund $(A/F, i, n)$, capital recovery $(A/P, i, n)$, and the identity linking them
> $$(A/F, i, n) = \frac{i}{(1+i)^n - 1}, \quad (A/P, i, n) = \frac{i}{1 - (1+i)^{-n}}, \quad (A/P, i, n) = (A/F, i, n) + i$$

> [!question]- TVM1F9. Annuity due present worth $P_{\text{due}}$ and future worth $F_{\text{due}}$
> $$P_{\text{due}} = A(P/A, i, n)(1+i) = A[1 + (P/A, i, n-1)]$$ $$F_{\text{due}} = A(F/A, i, n)(1+i) = A[(F/A, i, n+1) - 1]$$

> [!question]- TVM1F10. Deferred annuity present worth (deferred $m$ periods, first of $n$ payments at $t = m + 1$)
> $$P = A(P/A, i, n)(P/F, i, m) = A\frac{1 - (1+i)^{-n}}{i}(1+i)^{-m}$$ equivalently $P = A[(P/A, i, m+n) - (P/A, i, m)]$.

> [!question]- TVM1F11. Perpetuity present worth and capitalized cost $CC$ with first cost $FC$, annual $OM$, replacement cost $RC$, salvage $SV$, and life $k$
> $$P = \frac{A}{i} \qquad CC = FC + \frac{OM}{i} + \frac{RC - SV}{(1+i)^k - 1}$$ where $RC - SV$ is the net renewal cost every $k$ years.

> [!question]- TVM1F12. Arithmetic gradient $(P/G, i, n)$ and $(A/G, i, n)$, and geometric gradient present worth for $g \ne i$ and $g = i$
> $$(P/G) = \frac{1}{i}\left[\frac{1-(1+i)^{-n}}{i} - \frac{n}{(1+i)^n}\right], \quad (A/G) = \frac{1}{i} - \frac{n}{(1+i)^n - 1}$$ Geometric: $P = A_1\dfrac{1 - [(1+g)/(1+i)]^n}{i - g}$ for $g \ne i$, and $P = \dfrac{nA_1}{1+i}$ for $g = i$.


## Problems with fresh numbers

### TVM1P1

A contractor borrows P16500 at 14% simple interest per year for 155 actual days during a non-leap year (365 days).

> [!question]- Part 1. Find the exact simple interest in pesos.
> **Hint**
>
> $I_{\text{exact}} = P i (d/365)$ in a non-leap year.
>
> **Work**
>
> $I_{\text{exact}} = (16500)(0.1400)(155/365) = \text{P}980.96$
>
> **Answer:** $I_exact = 980.96$ PHP

> [!question]- Part 2. Find the ordinary simple interest (banker's rule) in pesos.
> **Hint**
>
> Banker's rule uses actual days over 360: $I_{\text{ord}} = P i (d/360)$.
>
> **Work**
>
> $I_{\text{ord}} = (16500)(0.1400)(155/360) = \text{P}994.58$
>
> **Answer:** $I_ord = 994.58$ PHP

### TVM1P2

A one-year promissory note with a face value of P32000 is discounted by a bank so that the borrower receives P29,845 in cash after the bank also deducts a separate P75 inspection fee.

> [!question]- Part 1. Find the rate of discount $d$ in percent.
> **Hint**
>
> Exclude the separate inspection fee from the interest deducted: $D = (F - \text{cash}) - \text{fee}$, then $d = D/F$.
>
> **Work**
>
> $D = (32000 - 29,845) - 75 = \text{P}2,080.00$, so $d = 2,080.00/32000 = 6.50\%$
>
> **Answer:** $d = 6.500$ %

> [!question]- Part 2. Find the equivalent annual interest rate $i$ collected in advance, in percent.
> **Hint**
>
> $i = D / (F - D) = d / (1 - d)$.
>
> **Work**
>
> $i = 2,080.00 / (32000 - 2,080.00) = 2,080.00 / 29,920.00 = 6.95\%$
>
> **Answer:** $i = 6.952$ %

### TVM1P3

A bank quotes a nominal interest rate of 16.5% compounded monthly.

> [!question]- Part 1. Find the effective annual interest rate $i_{\text{eff}}$ in percent.
> **Hint**
>
> $i_{\text{eff}} = (1 + r/12)^{12} - 1$.
>
> **Work**
>
> $i_{\text{eff}} = (1 + 0.1650/12)^{12} - 1 = 17.81\%$
>
> **Answer:** $i_eff = 17.81$ %

> [!question]- Part 2. Find the equivalent nominal annual rate compounded quarterly, in percent.
> **Hint**
>
> Set $(1 + r_2/4)^4 = 1 + i_{\text{eff}}$ and solve for $r_2$.
>
> **Work**
>
> $r_2 = 4[(1 + 0.178068)^{1/4} - 1] = 16.73\%$
>
> **Answer:** $r_2 = 16.73$ %

### TVM1P4

An engineer borrows P200000 at 14% compounded annually. He pays P45000 at the end of year 1 and clears the remaining balance with a single final payment at the end of year 5.

> [!question]- Part 1. Find the final payment at the end of year 5 in pesos.
> **Hint**
>
> Place the focal date at $t = 5$: $P(1+i)^{t_2} = C_1(1+i)^{t_2 - t_1} + x$.
>
> **Work**
>
> $x = 200000(1 + 0.14)^{ 5 } - 45000(1 + 0.14)^{ 4 } = 385,082.92 - 76,003.21 = \text{P}309,079.71$
>
> **Answer:** $x = 309,079.71$ PHP

### TVM1P5

A shop takes a P300000 equipment loan at 12.0% compounded monthly, to be repaid in equal end-of-month payments over 6 years.

> [!question]- Part 1. Find the equal monthly payment $A$ in pesos.
> **Hint**
>
> Use $i = r/12$, $n = 12 \times \text{years}$, and $A = P(A/P, i, n)$.
>
> **Work**
>
> $i = 0.01000$, $n = 72$, $A = 300000 \cdot \dfrac{ 0.01000 }{1 - (1 + 0.01000)^{-72}} = \text{P}5,865.06$
>
> **Answer:** $A = 5,865.06$ PHP

> [!question]- Part 2. Find the total interest paid over the full 6-year term in pesos.
> **Hint**
>
> Total interest $= nA - P$.
>
> **Work**
>
> $I_{\text{total}} = 72(5,865.06) - 300000 = \text{P}122,284.16$
>
> **Answer:** $Total interest = 122,284.16$ PHP

> [!question]- Part 3. Find the unpaid loan balance right after payment 12, in pesos.
> **Hint**
>
> The balance after $k$ payments is the present worth of the remaining $n - k$ payments: $B_k = A(P/A, i, n - k)$.
>
> **Work**
>
> Remaining payments $= 72 - 12 = 60$; $B_{ 12 } = 5,865.06 \cdot \dfrac{1 - (1 + 0.01000)^{-60}}{ 0.01000 } = \text{P}263,663.90$
>
> **Answer:** $B_k = 263,663.90$ PHP

### TVM1P6

A lot is purchased for P25000 down plus 12 equal quarterly payments of P10000, with the first quarterly payment due at the end of quarter 6. Money is worth 8% compounded quarterly.

> [!question]- Part 1. Find the present worth of the deferred quarterly payments at $t = 0$, in pesos.
> **Hint**
>
> First payment at quarter 6 gives deferral $m = 6 - 1 = 5$. Use $P_{\text{def}} = A(P/A, i, n)(P/F, i, m)$.
>
> **Work**
>
> $i = 0.0200$ per quarter, $m = 5$; $P_{\text{def}} = 10000 \cdot \dfrac{1 - (1 + 0.0200)^{-12}}{ 0.0200 } (1 + 0.0200)^{-5} = \text{P}95,784.12$
>
> **Answer:** $P_def = 95,784.12$ PHP

> [!question]- Part 2. Find the total cash-equivalent price of the lot in pesos.
> **Hint**
>
> Add the down payment at $t = 0$ without discounting: $PW = DP + P_{\text{def}}$.
>
> **Work**
>
> $PW = 25000 + 95,784.12 = \text{P}120,784.12$
>
> **Answer:** $Cash price = 120,784.12$ PHP

### TVM1P7

A pumping station has a first cost of P700000, a useful life of 12 years with a salvage value of P80000, and annual maintenance costs of P15000. Replacement cost equals the first cost, and money is worth 12% effective per year.

> [!question]- Part 1. Find the capitalized cost $CC$ of the pumping station in pesos.
> **Hint**
>
> $CC = FC + \dfrac{OM}{i} + \dfrac{RC - SV}{(1+i)^k - 1}$ with $RC = FC$.
>
> **Work**
>
> $CC = 700000 + \dfrac{ 15000 }{ 0.12 } + \dfrac{ 700000 - 80000 }{(1 + 0.12)^{ 12 } - 1} = 700000 + 125,000.00 + 214,090.17 = \text{P}1,039,090.17$
>
> **Answer:** $CC = 1,039,090.17$ PHP

> [!question]- Part 2. Find the equivalent uniform annual cost ($CC \cdot i$) in pesos per year.
> **Hint**
>
> For a perpetual project, $EUAC = CC \cdot i$.
>
> **Work**
>
> $EUAC = (1,039,090.17)(0.12) = \text{P}124,690.82\text{/yr}$
>
> **Answer:** $EUAC = 124,690.82$ PHP/yr

### TVM1P8

A machine costs P16000 to maintain at the end of year 1, and the maintenance cost increases by P500 each year for 6 years. Interest is 10% per year.

> [!question]- Part 1. Find the present worth $P$ of the maintenance costs in pesos.
> **Hint**
>
> Split into base $A_1$ and gradient $G$: $P = A_1(P/A, i, n) + G(P/G, i, n)$.
>
> **Work**
>
> $(P/A) = 4.35526$, $(P/G) = 9.68417$; $P = 16000(4.35526) + 500(9.68417) = \text{P}74,526.26$
>
> **Answer:** $P = 74,526.26$ PHP

> [!question]- Part 2. Find the equivalent uniform annual maintenance cost $A$ in pesos per year.
> **Hint**
>
> $A = A_1 + G(A/G, i, n)$ where $(A/G, i, n) = \dfrac{1}{i} - \dfrac{n}{(1+i)^n - 1}$.
>
> **Work**
>
> $(A/G) = 2.22356$; $A = 16000 + 500(2.22356) = \text{P}17,111.78\text{/yr}$
>
> **Answer:** $A = 17,111.78$ PHP/yr


## Terms

> [!question]- TVM1T1. Consumer goods vs. producer goods
> Consumer goods (such as food or appliances) are bought by the final user to satisfy a want directly; producer goods (such as lathes, boilers, or pumps) are bought to make other goods or services.

> [!question]- TVM1T2. Fixed cost vs. variable cost
> Fixed cost does not change with output over the period considered (rent, insurance, plant depreciation), while variable cost changes in proportion to output (raw materials, direct labor, process energy).

> [!question]- TVM1T3. Sunk cost vs. opportunity cost
> Sunk cost is money already spent that no current decision can recover and must be ignored; opportunity cost is the benefit foregone by committing a resource to one use instead of its best alternative.

> [!question]- TVM1T4. Ordinary simple interest, exact simple interest, and banker's rule
> Ordinary simple interest uses a 360-day year; exact simple interest uses actual calendar days over 365 (or 366 in a leap year); the banker's rule uses actual days over 360.

> [!question]- TVM1T5. Discount and rate of discount
> Discount is interest deducted in advance ($D = F - P$), and the rate of discount is the discount per unit of face value ($d = D/F$).

> [!question]- TVM1T6. Nominal interest rate vs. effective annual interest rate
> The nominal rate $r$ is the stated annual rate ignoring compounding, while the effective annual rate $i_{\text{eff}}$ is the actual annual growth rate after compounding $m$ times per year.

> [!question]- TVM1T7. Cash-flow equivalence and focal date
> Two cash-flow series are equivalent at a given interest rate if they have the same value at one chosen comparison date called the focal date.

> [!question]- TVM1T8. Ordinary annuity, annuity due, and deferred annuity
> An ordinary annuity pays at the end of each period, an annuity due pays at the beginning of each period (first at $t = 0$), and a deferred annuity delays its first payment to period $m + 1$.

> [!question]- TVM1T9. Perpetuity and capitalized cost
> A perpetuity is an annuity that continues indefinitely ($P = A/i$), and capitalized cost is the present worth of a project assumed to last forever, including first cost, perpetual $OM$, and periodic renewals.

> [!question]- TVM1T10. Arithmetic gradient vs. geometric gradient
> An arithmetic gradient changes each payment by a constant peso amount $G$ per period, whereas a geometric gradient changes each payment by a constant percentage rate $g$ per period.


## Theory check

> [!question]- TVM1C1. For the same principal, rate, and actual number of days, why is ordinary simple interest always larger than exact simple interest?
> Ordinary interest divides the day count by 360 instead of 365 or 366, so the time fraction $n = d/360$ is larger (by about 1.4% in a non-leap year).

> [!question]- TVM1C2. Why is the equivalent interest rate $i$ always higher than the stated rate of discount $d$ on a discounted note?
> Discount is divided by the larger face value $F$, while interest is divided by the smaller cash proceeds $P = F - D$. Because $P < F$, $i = D/P = d/(1-d) > d$.

> [!question]- TVM1C3. Which deposit earns more: 12% compounded monthly or 12.5% compounded semiannually, and why?
> 12.5% compounded semiannually earns more ($i_{\text{eff}} = 1.0625^2 - 1 = 12.89\%$) than 12% compounded monthly ($i_{\text{eff}} = 1.01^{12} - 1 = 12.68\%$). Always compare effective rates, never nominal rates with different $m$.

> [!question]- TVM1C4. In an annuity-due problem, why does using $P = A(P/A, i, n)$ give a value that is too low by a factor of $(1+i)$?
> The ordinary-annuity factor $(P/A, i, n)$ places $P$ one period before the first payment. Because an annuity due starts at $t = 0$, that formula lands at $t = -1$ and must be moved forward one period by multiplying by $(1+i)$.

> [!question]- TVM1C5. Quarterly payments run for 10 years, with the first payment at the end of year 3. What are the deferral $m$ and number of payments $n$?
> The first payment is at quarter 12, so $m = 12 - 1 = 11$ quarters of deferral, and $n = 10 \times 4 = 40$ quarterly payments.

> [!question]- TVM1C6. A maintenance cost is $A_1$ in year 1 and rises by $G$ each year for $n$ years. Why is $P = G(P/G, i, n)$ incomplete?
> The $(P/G)$ factor converts only the gradient increments ($0, G, 2G, \dots$), starting at zero in period 1. You must add the base uniform series $A_1(P/A, i, n)$.

> [!question]- TVM1C7. What happens to the standard geometric gradient formula when $g = i$, and what expression replaces it?
> The denominator $i - g$ becomes zero, so the closed form divides by zero. Every term has present worth $A_1/(1+i)$, giving $P = nA_1/(1+i)$.

> [!question]- TVM1C8. An existing machine bought for P600,000 has a book value of P350,000 and a resale value today of P280,000. Which figure enters a keep-or-replace decision?
> Only the P280,000 resale value enters as the opportunity cost of keeping the machine. The P600,000 purchase price and P350,000 book value are sunk costs and must be ignored.
