---
type: drill-set
generated: drill_to_md
drill: econ-annuities-perpetuities-capitalized
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Annuities, Perpetuities, Capitalized Cost, and Bond Valuation"
companion: "[[Annuities, Perpetuities, Capitalized Cost, and Bond Valuation - Reviewer]]"
tags:
  - drill
---
# Annuities, Perpetuities, Capitalized Cost, and Bond Valuation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Annuities, Perpetuities, Capitalized Cost, and Bond Valuation - Reviewer]].

## Formulas from memory

> [!question]- APF1. Effective interest rate per payment period for a general annuity ($r$ nominal/yr, $m$ compoundings/yr, $p$ payments/yr)
> $$i_{\text{pay}} = \left(1 + \frac{r}{m}\right)^{m/p} - 1$$ (or $i_{\text{pay}} = (1 + i_{\text{eff}})^{1/p} - 1$ if given an effective annual rate).

> [!question]- APF2. Ordinary annuity present worth $P$ at $t=0$ and future worth $F$ at $t=n$
> $$P = A\,(P/A, i, n) = A\,\frac{1 - (1+i)^{-n}}{i}, \qquad F = A\,(F/A, i, n) = A\,\frac{(1+i)^n - 1}{i}$$ with $P, F$ in pesos, $A$ in pesos/period, $i$ decimal/period, and $n$ payments.

> [!question]- APF3. Capital recovery $(A/P, i, n)$, sinking fund $(A/F, i, n)$, and the identity linking them
> $$A = P\,\frac{i}{1 - (1+i)^{-n}}, \qquad A = F\,\frac{i}{(1+i)^n - 1}, \qquad (A/P, i, n) = (A/F, i, n) + i$$

> [!question]- APF4. Unpaid loan balance $B_k$ immediately after the $k$-th equal payment (prospective and retrospective forms)
> $$B_k = A\,(P/A, i, n - k) = A\,\frac{1 - (1+i)^{-(n-k)}}{i} = P(1+i)^k - A\,(F/A, i, k)$$ where $n - k$ is the number of remaining payments.

> [!question]- APF5. Annuity due present worth $P_{\text{due}}$ at $t=0$ and future worth $F_{\text{due}}$ at $t=n$
> $$P_{\text{due}} = A(P/A, i, n)(1+i) = A[1 + (P/A, i, n-1)], \qquad F_{\text{due}} = A(F/A, i, n)(1+i) = A[(F/A, i, n+1) - 1]$$

> [!question]- APF6. Deferred annuity present worth $P$ at $t=0$ when the first of $n$ payments occurs at $t = m + 1$
> $$P = A\,(P/A, i, n)(P/F, i, m) = A\,\frac{1 - (1+i)^{-n}}{i}(1+i)^{-m} = A[(P/A, i, m+n) - (P/A, i, m)]$$ where $m = t_1 - 1$.

> [!question]- APF7. Arithmetic gradient present worth and equivalent uniform annual series ($A_1$ at $t=1$, rising by $G$ each period)
> $$P = A_1(P/A,i,n) + G(P/G,i,n), \qquad A_{\text{eq}} = A_1 + G(A/G,i,n)$$ where $(P/G,i,n) = \frac{1}{i}\left[\frac{1-(1+i)^{-n}}{i} - \frac{n}{(1+i)^n}\right]$ and $(A/G,i,n) = \frac{1}{i} - \frac{n}{(1+i)^n - 1}$.

> [!question]- APF8. Geometric gradient present worth $P$ for $A_k = A_1(1+g)^{k-1}$ ($i \neq g$ and $i = g$)
> $$P = A_1\,\frac{1 - \left(\frac{1+g}{1+i}\right)^n}{i - g} \quad (i \neq g), \qquad P = \frac{n A_1}{1 + i} \quad (i = g)$$

> [!question]- APF9. Five perpetuity present-worth formulas (ordinary, due, deferred, periodic every $k$ periods, and growing)
> Ordinary: $P = A/i$; Due: $P = A + A/i$; Deferred (first at $m+1$): $P = (A/i)(1+i)^{-m}$; Periodic ($R$ every $k$ periods): $P = R/[(1+i)^k - 1]$; Growing ($i > g$): $P = A_1/(i - g)$.

> [!question]- APF10. Capitalized cost ($CC$) and its relation to Equivalent Uniform Annual Cost ($EUAC$)
> $$CC = FC + \frac{OM}{i} + \frac{RC - SV}{(1+i)^k - 1}, \qquad EUAC = CC \cdot i = FC\cdot i + OM + (RC - SV)(A/F, i, k)$$

> [!question]- APF11. Bond valuation formula (standard form and Makeham's premium/discount form)
> $$P = Fr\,(P/A, i, n) + R\,(P/F, i, n) = R + (Fr - Ri)(P/A, i, n)$$ with $F$ face value, $R$ redemption value, and $r, i, n$ per coupon period.

> [!question]- APF12. Approximate bond yield ($i_{\text{approx}}$), current yield ($i_{\text{current}}$), and bond sinking-fund deposit $D_s$, total outlay, and balance $S_k$
> $$i_{\text{approx}} = \frac{Fr + (R - P)/n}{(R + P)/2}, \qquad i_{\text{current}} = \frac{Fr}{P}, \qquad D_s = R(A/F, i_s, n), \qquad \text{Outlay} = Fr + D_s, \qquad S_k = D_s(F/A, i_s, k)$$


## Problems with fresh numbers

### APP1

An engineer deposits P13000 at the end of every quarter for 8 years into an equipment replacement fund paying 17% nominal interest compounded monthly.

> [!question]- Part 1. Find the effective interest rate per quarter in percent.
> **Hint**
>
> $i_q = (1 + r/12)^{12/4} - 1$
>
> **Work**
>
> $i_m = 17\%/12 = 0.014167$, so $i_q = (1 + 0.014167)^3 - 1 = 4.3105\%$
>
> **Answer:** $i_q = 4.3105$ %

> [!question]- Part 2. Find the accumulated amount $F$ right after the last deposit (in PHP).
> **Hint**
>
> $F = A[(1 + i_q)^n - 1] / i_q$ with $n = 4Y$
>
> **Work**
>
> $n = 32$ quarters, $(F/A, 4.3105\%, 32) = 66.330877$, so $F = 13000(66.330877) = \text{P}862,301.40$
>
> **Answer:** $F = 862,301.40$ PHP

> [!question]- Part 3. Find the equivalent present worth $P$ at $t = 0$ (in PHP).
> **Hint**
>
> $P = A[1 - (1 + i_q)^{-n}] / i_q$
>
> **Work**
>
> $(P/A, 4.3105\%, 32) = 17.187783$, so $P = 13000(17.187783) = \text{P}223,441.17$
>
> **Answer:** $P = 223,441.17$ PHP

### APP2

A machine shop borrows P900000 at 9% nominal interest compounded monthly, to be repaid in equal end-of-month installments over 5 years.

> [!question]- Part 1. Find the required monthly payment $A$ (in PHP).
> **Hint**
>
> $A = P(A/P, i_m, n)$ with $i_m = r/12$ and $n = 12Y$
>
> **Work**
>
> $i_m = 0.00750$, $n = 60$, $(A/P, i_m, 60) = 0.0207584$, so $A = 900000(0.0207584) = \text{P}18,682.52$
>
> **Answer:** $A = 18,682.52$ PHP

> [!question]- Part 2. Compute the total interest paid over the full life of the loan (in PHP).
> **Hint**
>
> $I_{\text{total}} = nA - P$
>
> **Work**
>
> $I_{\text{total}} = 60(18,682.520) - 900000 = \text{P}220,951.18$
>
> **Answer:** $I_total = 220,951.18$ PHP

> [!question]- Part 3. Find the unpaid loan balance $B_{ 24 }$ immediately after payment 24 (in PHP).
> **Hint**
>
> $B_k = A(P/A, i_m, n - k)$ using the remaining $n - k$ payments
>
> **Work**
>
> Remaining payments $= 60 - 24 = 36$, $(P/A, i_m, 36) = 31.446805$, so $B_{ 24 } = 18,682.520(31.446805) = \text{P}587,505.56$
>
> **Answer:** $B_k = 587,505.56$ PHP

### APP3

A plant buys an industrial air compressor for P50000 down and 14 equal semiannual payments of P16000, with the first payment due at the end of year 4. Interest is 8% compounded semiannually.

> [!question]- Part 1. Find the equivalent value of the 14 payments at $t = 7$ half-years (one period before the first payment, in PHP).
> **Hint**
>
> First payment is at $t_1 = 2Y_1$, so $m = t_1 - 1$ and $P_m = A(P/A, i, n)$
>
> **Work**
>
> $i = 0.0400$ per half-year, $t_1 = 8 \implies m = 7$, $(P/A, i, 14) = 10.563123$, so $P_{ 7 } = 16000(10.563123) = \text{P}169,009.97$
>
> **Answer:** $P_m = 169,009.97$ PHP

> [!question]- Part 2. Find the cash-equivalent price of the compressor at $t = 0$ (in PHP).
> **Hint**
>
> $P_{\text{cash}} = DP + P_m(1 + i)^{-m}$
>
> **Work**
>
> $P_{\text{ann}} = 169,009.97(1 + 0.0400)^{-7} = \text{P}128,433.68$, so $P_{\text{cash}} = 50000 + 128,433.68 = \text{P}178,433.68$
>
> **Answer:** $P_cash = 178,433.68$ PHP

### APP4

Annual maintenance on a steam boiler is P25000 at the end of year 1 and increases by P2000 each year through year 12. Money is worth 12% effective per year.

> [!question]- Part 1. Find the present worth $PW$ of the maintenance costs at $t = 0$ (in PHP).
> **Hint**
>
> $PW = A_1(P/A, i, n) + G(P/G, i, n)$ with $0G$ at $t=1$
>
> **Work**
>
> $(P/A, 12\%, 12) = 6.194374$, $(P/G, 12\%, 12) = 25.952276$, so $PW = 25000(6.194374) + 2000(25.952276) = \text{P}206,763.91$
>
> **Answer:** $PW = 206,763.91$ PHP

> [!question]- Part 2. Find the equivalent uniform annual cost $EUAC$ over the 12-year horizon (in PHP/yr).
> **Hint**
>
> $EUAC = A_1 + G(A/G, i, n)$
>
> **Work**
>
> $(A/G, 12\%, 12) = 4.189653$, so $EUAC = 25000 + 2000(4.189653) = \text{P}33,379.31/\text{yr}$
>
> **Answer:** $EUAC = 33,379.31$ PHP/yr

### APP5

An endowment fund earns 8% effective per year and is sized to support a perpetual annual grant of P60000.

> [!question]- Part 1. Find the present worth if the grant is paid at the end of every year forever (ordinary perpetuity, in PHP).
> **Hint**
>
> $P = A / i$
>
> **Work**
>
> $P_{\text{ord}} = 60000 / 0.0800 = \text{P}750,000.00$
>
> **Answer:** $P_ord = 750,000.00$ PHP

> [!question]- Part 2. Find the present worth if the first P60000 grant is deferred until the end of year 4 (in PHP).
> **Hint**
>
> $P_{\text{def}} = (A/i)(1+i)^{-m}$ where $m = t_1 - 1$
>
> **Work**
>
> $m = 4 - 1 = 3$, so $P_{\text{def}} = 750,000.00(1 + 0.0800)^{-3} = \text{P}595,374.18$
>
> **Answer:** $P_def = 595,374.18$ PHP

> [!question]- Part 3. Find the present worth if the first grant of P60000 arrives at the end of year 1 and grows by 5% per year forever (in PHP).
> **Hint**
>
> $P_{\text{grow}} = A_1 / (i - g)$ for $i > g$
>
> **Work**
>
> $P_{\text{grow}} = 60000 / (0.0800 - 0.0500) = \text{P}2,000,000.00$
>
> **Answer:** $P_grow = 2,000,000.00$ PHP

### APP6

A municipal concrete bridge has a first cost of P12000000, annual maintenance of P350000, and requires major deck resurfacing every 12 years at a cost of P2000000 with P300000 recovered from salvaged deck materials. Money is worth 12% effective per year.

> [!question]- Part 1. Find the capitalized cost $CC$ of the bridge (in PHP).
> **Hint**
>
> $CC = FC + OM/i + (RC - SV)/[(1+i)^k - 1]$
>
> **Work**
>
> $CC_{OM} = 350000/0.1200 = \text{P}2,916,666.67$, $CC_{\text{ren}} = (2000000 - 300000)/[(1 + 0.1200)^{ 12 } - 1] = \text{P}587,021.44$, so $CC = 12000000 + 2,916,666.67 + 587,021.44 = \text{P}15,503,688.11$
>
> **Answer:** $CC = 15,503,688.11$ PHP

> [!question]- Part 2. Find the equivalent uniform annual cost $EUAC$ over an infinite horizon (in PHP/yr).
> **Hint**
>
> $EUAC = CC \cdot i$
>
> **Work**
>
> $EUAC = 15,503,688.11(0.1200) = \text{P}1,860,442.57/\text{yr}$
>
> **Answer:** $EUAC = 1,860,442.57$ PHP/yr

### APP7

A P50000 bond pays 8% nominal interest compounded semiannually and will be redeemed at 105% of face value in 8 years. An investor requires a nominal yield of 6% compounded semiannually.

> [!question]- Part 1. Find the purchase price $P$ of the bond (in PHP).
> **Hint**
>
> Use semiannual $r = r_{\text{nom}}/2$, $i = i_{\text{nom}}/2$, $n = 2Y$, coupon $Fr$ on $F$, and $P = Fr(P/A,i,n) + R(P/F,i,n)$
>
> **Work**
>
> $R = \text{P}52,500.00$, $Fr = \text{P}2,000.00$, $n = 16$, $(P/A, i, 16) = 12.561102$, $(P/F, i, 16) = 0.623167$, so $P = 2,000.00(12.561102) + 52,500.00(0.623167) = \text{P}57,838.47$
>
> **Answer:** $P = 57,838.47$ PHP

> [!question]- Part 2. Find the signed premium or discount relative to redemption value, $P - R$ (positive for premium, negative for discount, in PHP).
> **Hint**
>
> Compute $P - R$ (or Makeham's $(Fr - Ri)(P/A,i,n)$)
>
> **Work**
>
> $P - R = 57,838.47 - 52,500.00 = \text{P}5,338.47$
>
> **Answer:** $P - R = 5,338.47$ PHP

### APP8

A utility issues P1500000 of 9% annual-coupon bonds redeemable at par in 20 years and establishes a sinking fund earning 4% per year to retire the issue.

> [!question]- Part 1. Find the required annual sinking-fund deposit $D_s$ (in PHP/yr).
> **Hint**
>
> $D_s = F(A/F, i_s, n)$ using the sinking-fund rate $i_s$
>
> **Work**
>
> $(A/F, 4\%, 20) = 0.0335818$, so $D_s = 1500000(0.0335818) = \text{P}50,372.63/\text{yr}$
>
> **Answer:** $D_s = 50,372.63$ PHP/yr

> [!question]- Part 2. Find the total annual outlay to the issuer (coupons plus sinking-fund deposit, in PHP/yr).
> **Hint**
>
> $\text{Outlay} = Fr + D_s$
>
> **Work**
>
> Annual coupon $= 1500000(0.0900) = \text{P}135,000.00$, so $\text{Outlay} = 135,000.00 + 50,372.63 = \text{P}185,372.63/\text{yr}$
>
> **Answer:** $Outlay = 185,372.63$ PHP/yr

> [!question]- Part 3. Find the accumulated balance $S_{ 8 }$ in the sinking fund immediately after 8 years (in PHP).
> **Hint**
>
> $S_k = D_s(F/A, i_s, k)$
>
> **Work**
>
> $(F/A, 4\%, 8) = 9.214226$, so $S_{ 8 } = 50,372.63(9.214226) = \text{P}464,144.77$
>
> **Answer:** $S_k = 464,144.77$ PHP


## Terms

> [!question]- APT1. Annuity, payment interval, and term of an annuity
> An **annuity** is a series of equal payments at equal intervals of time. The **payment interval** is the time between successive payments; the **term** spans from the start of the first payment interval to the end of the last.

> [!question]- APT2. Annuity certain vs. contingent annuity vs. life annuity
> An **annuity certain** has fixed start and end dates; a **contingent annuity** depends on an uncertain event; a **life annuity** is a contingent annuity that stops when the named beneficiary dies.

> [!question]- APT3. Ordinary annuity vs. annuity due vs. deferred annuity
> An **ordinary annuity** pays at the end of each period; an **annuity due** pays at the beginning of each period; a **deferred annuity** postpones the first payment to the end of period $m + 1$.

> [!question]- APT4. Simple annuity vs. general annuity
> In a **simple annuity**, the payment interval matches the compounding period. In a **general annuity**, they differ, so you must first convert to the effective interest rate per payment period.

> [!question]- APT5. Amortization vs. sinking fund
> **Amortization** retires a present debt $P$ in equal periodic payments covering both interest and principal using $(A/P, i, n)$. A **sinking fund** accumulates a future target lump sum $F$ using $(A/F, i, n)$.

> [!question]- APT6. Arithmetic gradient vs. geometric gradient
> An **arithmetic gradient** changes cash flows by a constant peso amount $G$ each period ($0G$ at $t=1$, $1G$ at $t=2$). A **geometric gradient** escalates cash flows by a constant percentage rate $g$ per period ($A_k = A_1(1+g)^{k-1}$).

> [!question]- APT7. Perpetuity and consol bond
> A **perpetuity** is an annuity whose payments continue forever with no finite future worth. A **consol** is a government bond with an indefinite life and no maturity date ($P = Fr/i$).

> [!question]- APT8. Capitalized cost ($CC$)
> The present worth of all costs required to acquire, operate, maintain, and perpetually renew an engineering asset over an infinite service horizon.

> [!question]- APT9. Five bond security types tested on the Philippine ME board exam
> **Mortgage** (physical assets), **collateral trust** (pledged stocks/bonds of other firms), **equipment obligation/lien** (specific equipment, classically railroad), **debenture** (unsecured, backed only by general credit), and **joint** (issued by two or more corporations).

> [!question]- APT10. Registered bond, coupon bond, and serial bond
> **Registered bond:** owner's name is recorded and interest is paid directly without coupons. **Coupon bond:** detachable coupons specify interest due on each coupon date. **Serial bond:** face value is redeemed in installments with interest paid on the unpaid principal.

> [!question]- APT11. Flat price vs. quoted ('and-interest') price of a bond
> Between coupon dates, the **flat price** is the actual purchase price paid; the **quoted (and-interest) price** excludes accrued interest, so $\text{Flat price} = \text{Quoted price} + \text{Accrued interest}$.


## Theory check

> [!question]- APC1. Why is the present worth (and future worth) of an annuity due always $(1+i)$ times that of an ordinary annuity?
> Every payment in an annuity due occurs one period earlier ($t = 0, \dots, n-1$ instead of $t = 1, \dots, n$), removing one factor of $(1+i)^{-1}$ from each discounted term and earning one extra period of compounding.

> [!question]- APC2. Where do $(P/A, i, n)$ and $(F/A, i, n)$ land on the timeline, and how do you count deferral $m$ without an off-by-one error?
> $(P/A, i, n)$ always lands one period before the first payment ($t_1 - 1$), and $(F/A, i, n)$ lands on the exact date of the last payment. Therefore set $m = t_1 - 1$ (e.g., first semiannual payment at end of year 3 gives $t_1 = 6$, so $m = 5$).

> [!question]- APC3. What is the financial meaning of the identity $(A/P, i, n) = (A/F, i, n) + i$?
> To recover a principal $P$ over $n$ periods at rate $i$, each periodic payment must both pay periodic interest $Pi$ on the borrowed capital and deposit $P(A/F, i, n)$ into an equivalent sinking fund that rebuilds $P$ by $t = n$.

> [!question]- APC4. In an amortized loan, how do the interest and principal portions change over time, and why does $B_k$ use $n - k$?
> Because unpaid principal $B_k$ falls after every payment, the interest charge $I_k = B_{k-1} i$ shrinks while principal reduction $A - I_k$ grows. Prospectively, the unpaid balance $B_k$ equals the present worth of the remaining $(n - k)$ payments, not the $k$ payments already made.

> [!question]- APC5. When does a growing perpetuity $P = A_1 / (i - g)$ converge, and why does any perpetuity have no finite future worth?
> A growing perpetuity converges only when $i > g$; if $g \ge i$, present worth is infinite. Any perpetuity has no finite future worth because payments never terminate.

> [!question]- APC6. Where does salvage value $SV$ enter the capitalized cost formula, and why do $CC$ and $EUAC$ always pick the same infinite-life winner?
> $SV$ is an inflow at each replacement ($t = k, 2k, \dots$), so it reduces the renewal term to $(RC - SV)/[(1+i)^k - 1]$ and is never subtracted from $FC$. Because $EUAC = CC \cdot i$ for a shared positive MARR $i$, the lower $CC$ always has the lower $EUAC$.

> [!question]- APC7. How do coupon rate $r$ and yield $i$ determine premium vs. discount on a par bond, and what are price-yield convexity and pull-to-par?
> On a par bond ($R = F$), $i < r \implies P > F$ (premium), $i = r \implies P = F$ (par), and $i > r \implies P < F$ (discount). Bond price moves inversely and convexly with yield (a 1% yield drop raises price more than a 1% rise lowers it), and both premium and discount prices converge toward $R$ as maturity approaches (pull-to-par).

> [!question]- APC8. How do coupon rate $r$, current yield $Fr/P$, and YTM rank for discount vs. premium bonds, and what is the Philippine board convention split?
> For a discount bond, $r < i_{\text{current}} < \text{YTM}$; for a premium bond, $\text{YTM} < i_{\text{current}} < r$, because current yield omits the redemption gain or loss $(R - P)$. Some older board stems asking 'rate of interest of this investment' without 'to maturity' key current yield $Fr/P$ instead of YTM.
