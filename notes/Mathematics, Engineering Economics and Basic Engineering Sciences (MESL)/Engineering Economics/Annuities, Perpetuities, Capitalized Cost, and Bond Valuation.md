---
type: reading-pack
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Annuities, depreciation & valuation"
subtopic:
  - Annuities
  - Valuation & bonds
concepts:
  - Annuity certain, contingent annuity, life annuity, payment interval, annuity term
  - Ordinary annuity, sinking fund, capital recovery, loan amortization
  - Payment-period and compounding-period mismatch (general annuity)
  - Annuity due and deferred annuity focal-date shifts
  - Arithmetic gradient and geometric gradient series
  - Ordinary perpetuity, perpetuity due, deferred perpetuity, periodic perpetuity, growing perpetuity
  - Capitalized cost and infinite-life engineering asset comparison
  - Bond classification, face value, coupon rate, redemption value, premium and discount
  - Bond valuation, Makeham formula, price-yield convexity, pull-to-par, flat vs quoted price
  - Yield to maturity, approximate yield, current yield convention, bond sinking fund
sources:
  - "Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 12 Engineering Economics, annuities, perpetuities, and bonds (book pp. 321-329)"
  - "Sta. Maria, Engineering Economy, Ch. 3-5 and Bonds (Philippine ME board usage)"
  - "Blank & Tarquin, Engineering Economy, Ch. 2, 3, and 5 (uniform series, gradients, capitalized cost, bonds)"
  - "Sullivan, Wicks & Koelling, Engineering Economy, Ch. 4 and 5 (equivalence, capitalized worth, bond valuation)"
  - "MESL Engineering Economics Elements Review (pp. 1, 11, 13-16, 19-21, 28-30)"
status: unread
board-subject: MESL
tags:
  - Engineering-economics
  - Annuities
  - Perpetuities
  - Capitalized-cost
  - Bonds
needs:
  - "[[Time Value of Money, Interest and Cash Flow Equivalence]]"
---

# Annuities, Perpetuities, Capitalized Cost, and Bond Valuation

> [!abstract] Overview
> - **Sections 1 to 3** classify annuities, derive the ordinary annuity, sinking fund, and capital recovery relations, handle payment-period mismatches and loan amortization schedules, and shift focal dates for annuities due and deferred annuities.
> - **Section 4** handles escalating cash-flow series using arithmetic and geometric gradients.
> - **Sections 5 and 6** take the infinite-horizon limit to derive perpetuities and capitalized cost, then apply capitalized cost to infinite-life infrastructure and equipment comparisons.
> - **Sections 7 and 8** apply the same annuity and single-payment factors to bond pricing, premium/discount behavior, yield to maturity, unknown redemption prices, and bond sinking funds.
> - **Section 9, the Solving Guide, and Appendices A to C** provide folded self-checks, 3-minute board solving patterns, a complete formula sheet, board traps, and the source index.

**Sources.** Capote & Mandawe, *Engineering Mathematics & Sciences* Ch. 12 (pp. 321-329); Sta. Maria, *Engineering Economy* (annuities, perpetuities, capitalized cost, bonds); Blank & Tarquin, *Engineering Economy* Ch. 2, 3, and 5; Sullivan, Wicks & Koelling, *Engineering Economy* Ch. 4 and 5; MESL Engineering Economics Elements Review (pp. 1, 11, 13-16, 19-21, 28-30).

**How to read this pack.** Sections 1 and 7.1 are mostly definitions and board terminology. Sections 2 through 6 and 7.2 through 8 are calculation sections with worked examples verified in Python. Keep the factor notation from [[Time Value of Money, Interest and Cash Flow Equivalence]] open beside you as you work through the examples.

**Assumed background.** [[Time Value of Money, Interest and Cash Flow Equivalence]] supplies single-payment compounding $(F/P,i,n)$, discounting $(P/F,i,n)$, nominal versus effective interest rates ($r$, $m$, $i_{\text{eff}}$), and cash-flow diagram conventions. Later courses build on these tools in [[Evaluating Engineering Alternatives]] (comparing projects by EUAC and ROR) and [[Financial Accounting and Capital Financing]] (WACC, MARR, and corporate balance sheets).

---

## 1. Anatomy and classification of annuities

In [[Time Value of Money, Interest and Cash Flow Equivalence]], every cash-flow problem moved individual lump sums back and forth along a timeline using $(1+i)^n$ and $(1+i)^{-n}$. Real engineering payments rarely arrive as single lump sums. Equipment leases, bank loans, sinking-fund deposits, plant maintenance budgets, and bond coupons occur as repeated payments spaced at fixed intervals. An **annuity** is the mathematical tool that reduces those repeated payments into a single equivalent value at a chosen focal date.

> [!info] Annuity
> An **annuity** is a series of equal payments occurring at equal intervals of time.
>
> Two timing labels govern every annuity:
> - **Payment interval:** the length of time between two successive payments.
> - **Term of the annuity:** the time from the beginning of the first payment interval to the end of the last payment interval.
>
> *(Capote & Mandawe p. 321; MESL Econ Elements pp. 13, 19)*

Board terminology questions classify annuities along three independent axes: certainty of duration, payment timing within each period, and agreement between the payment interval and the interest compounding period.

| Axis | Type | Definition | Engineering or financial example |
|---|---|---|---|
| **Duration certainty** | **Annuity certain** | Payments begin and end on fixed, predetermined dates | 5-year equipment loan, 10-year bond coupon stream |
| **Duration certainty** | **Contingent annuity** | Payments depend on an uncertain event whose length cannot be foretold accurately | Pension or **life annuity** (stops when the beneficiary dies) |
| **Duration certainty** | **Perpetuity** | Payments continue indefinitely with no end date | Endowment fund, perpetual bridge maintenance, consol bond |
| **Payment timing** | **Ordinary annuity** | Payments fall at the **end** of each payment period | Standard bank loan, bond coupons, end-of-year O&M cost |
| **Payment timing** | **Annuity due** | Payments fall at the **beginning** of each payment period | Equipment lease, insurance premium, rent |
| **Payment timing** | **Deferred annuity** | First payment is delayed by $m$ periods after $t=0$ | Grace-period loan, plant overhaul starting in year 4 |
| **Compounding match** | **Simple annuity** | Payment interval equals the interest compounding period | Monthly loan payments at 12 % compounded monthly |
| **Compounding match** | **General annuity** | Payment interval differs from the interest compounding period | Quarterly deposits at 12 % compounded monthly |

*Table 1. Classification of annuities used in Philippine ME board exams. Sources: Capote & Mandawe pp. 321-322; Sta. Maria; MESL Econ Elements pp. 13, 16, 28.*

> [!tip] Quick fact
> - **Four essential elements of an ordinary annuity:** (1) all payments are equal, (2) payments occur at equal time intervals, (3) the first payment falls at the **end** of the first period, and (4) compound interest applies to all amounts in the annuity *(MESL Econ Elements p. 28)*.
> - **Life annuity vs. perpetuity:** a life annuity is a contingent annuity that stops when the named person dies; a perpetuity never stops *(MESL Econ Elements pp. 13, 16)*.

### 1.1 Handling general annuities (payment period vs. compounding period)

Every standard annuity formula in Sections 2 to 6 assumes that $i$ is the **effective interest rate per payment period** and $n$ is the **total number of payments**. When a problem gives a nominal rate compounded on a different schedule than the payments (a general annuity), convert the given rate to the effective rate per payment period first, using the equivalence rule from [[Time Value of Money, Interest and Cash Flow Equivalence#6. Nominal, effective and continuous rates|Time Value of Money Section 6]]:

$$i_{\text{pay}} = \left(1 + \frac{r}{m}\right)^{m/p} - 1$$

where $r$ is the nominal annual rate, $m$ is the number of compounding periods per year, and $p$ is the number of payments per year.

> [!example] Worked Example 1. Quarterly deposits with monthly compounding (general annuity)
> An engineer deposits P8,000 at the end of every quarter for 5 years into an equipment replacement fund paying 12 % nominal interest compounded monthly. Find the accumulated amount $F$ right after the last deposit and the equivalent present worth $P$ at $t=0$.
>
> **Basis.** General ordinary annuity *(Capote & Mandawe p. 321; Blank & Tarquin Ch. 4)*. Payment frequency $p = 4$ per year, compounding frequency $m = 12$ per year, total payments $n = 5(4) = 20$.
>
> **Step 1. Convert the nominal rate to the effective rate per quarter**
>
> $$i_m = \frac{0.12}{12} = 0.01\text{ per month}$$
>
> $$i_q = (1 + 0.01)^{12/4} - 1 = (1.01)^3 - 1 = 0.030301\text{ (3.0301 \% per quarter)}$$
>
> **Step 2. Compute the future worth $F$ at $t = 20$ quarters**
>
> $$(F/A, 3.0301\%, 20) = \frac{(1.030301)^{20} - 1}{0.030301} = 26.952797$$
>
> $$F = 8\,000(26.952797) = 215\,622.38$$
>
> **Step 3. Compute the present worth $P$ at $t = 0$**
>
> $$(P/A, 3.0301\%, 20) = \frac{1 - (1.030301)^{-20}}{0.030301} = 14.836157$$
>
> $$P = 8\,000(14.836157) = 118\,689.25$$
>
> > [!success] Answer
> > **Accumulated amount $F = \text{P}215,622.38$; present worth $P = \text{P}118,689.25$.** Dividing 12 % by 4 to get 3 % ignores monthly compounding within each quarter and understates $F$ at P214,963.00.

![[e7-01-annuity-timelines.webp|520]]
*Fig. 1. Cash-flow timelines for ordinary annuity, annuity due, and deferred annuity and the focal-date location of $P$ and $F$. Basis: Capote & Mandawe p. 321.*

---

## 2. Ordinary annuities, sinking funds, and loan amortization

### 2.1 Derivation of $(P/A,i,n)$ and $(F/A,i,n)$

An ordinary annuity consists of $n$ equal payments $A$ at $t = 1, 2, \dots, n$. Rather than memorizing four separate formulas, derive all four from a single geometric sum.

Bring each payment back to $t = 0$ (one period before the first payment):

$$P = A(1+i)^{-1} + A(1+i)^{-2} + \dots + A(1+i)^{-n}$$

This is a finite geometric series with first term $a_1 = A(1+i)^{-1}$ and common ratio $q = (1+i)^{-1}$. Multiplying both sides by $(1+i)$ and subtracting $P$ cancels every interior term:

$$(1+i)P - P = A - A(1+i)^{-n} \implies iP = A\left[1 - (1+i)^{-n}\right]$$

Dividing by $i$ gives the **uniform-series present worth factor** $(P/A,i,n)$. Moving $P$ forward by $n$ periods using $F = P(1+i)^n$ gives the **uniform-series compound amount factor** $(F/A,i,n)$.

> [!info] Ordinary annuity, sinking fund, and capital recovery
> $$P = A\,(P/A,i,n) = A\,\frac{1 - (1+i)^{-n}}{i}$$
>
> $$F = A\,(F/A,i,n) = A\,\frac{(1+i)^n - 1}{i}$$
>
> Inverting these two relations gives the payment $A$ from a known lump sum:
> - **Capital recovery (loan amortization):** $A = P\,(A/P,i,n) = P\,\dfrac{i}{1 - (1+i)^{-n}}$
> - **Sinking fund deposit:** $A = F\,(A/F,i,n) = F\,\dfrac{i}{(1+i)^n - 1}$
>
> Units: $P, F$ in pesos; $A$ in pesos per period; $i$ decimal per period; $n$ number of payments.
>
> *(Capote & Mandawe p. 321; Blank & Tarquin Ch. 2)*

Two algebraic identities link these four factors and save time on exams:

$$(A/P,i,n) = (A/F,i,n) + i \qquad \text{and} \qquad (F/A,i,n) = (P/A,i,n)\,(1+i)^n$$

The first identity has a direct financial meaning. To recover a principal $P$ over $n$ periods at rate $i$, each periodic payment must do two jobs: pay interest $Pi$ on the borrowed capital, and deposit $P(A/F,i,n)$ into an equivalent sinking fund that rebuilds the principal $P$ by $t = n$.

> [!tip] Quick fact
> - **Anchor rule:** $(P/A,i,n)$ always lands **one period before the first payment**; $(F/A,i,n)$ always lands **on the exact date of the last payment**.
> - **Amortization vs. sinking fund:** amortization retires a present debt $P$ using $(A/P,i,n)$; a sinking fund accumulates a future target $F$ using $(A/F,i,n)$ *(MESL Econ Elements pp. 14, 29, 30)*.

### 2.2 Loan amortization schedules and remaining balance

When a loan $P$ is amortized by equal end-of-period payments $A = P(A/P,i,n)$, each payment splits into two parts:

1. **Interest charge for period $k$:** $I_k = B_{k-1} \cdot i$, where $B_{k-1}$ is the unpaid principal entering period $k$.
2. **Principal reduction for period $k$:** $PR_k = A - I_k$. The closing balance is $B_k = B_{k-1} - PR_k$.

Because $B_k$ falls with every payment, the interest share shrinks and the principal share grows over the life of the loan. To find the unpaid balance $B_k$ immediately after the $k$-th payment without building the entire table, take the present worth of the remaining $(n - k)$ payments (prospective method):

$$B_k = A\,(P/A, i, n - k) = A\,\frac{1 - (1+i)^{-(n-k)}}{i}$$

Equivalently, by the retrospective method, $B_k = P(1+i)^k - A(F/A, i, k)$. Both give the exact same balance.

![[e7-02-amortization-vs-sinking-fund.webp|520]]
*Fig. 2. Left: declining interest share and rising principal share in a 60-month amortized loan (Example 2a). Right: cumulative deposits plus compound interest reaching a P1.20M sinking-fund target (Example 2b).*

> [!example] Worked Example 2. Loan amortization schedule, remaining balance, and sinking fund
> (a) A machine shop borrows P600,000 at 9 % nominal interest compounded monthly, to be repaid in equal end-of-month installments over 5 years. Find the monthly payment, build the amortization schedule for the first 3 months, compute total interest paid, and find the unpaid balance right after the 36th payment.
> (b) Separately, the shop establishes a sinking fund to accumulate P1,200,000 in 8 years at 6 % compounded semiannually. Find the required semiannual deposit.
>
> **Basis.** Simple ordinary annuities *(Capote & Mandawe p. 321; Sta. Maria)*. In (a), $i = 0.09/12 = 0.0075$ per month and $n = 60$. In (b), $i = 0.06/2 = 0.03$ per half-year and $n = 16$.
>
> **(a) Monthly payment**
>
> $$(A/P, 0.75\%, 60) = \frac{0.0075}{1 - (1.0075)^{-60}} = 0.0207584$$
>
> $$A = 600\,000(0.0207584) = 12\,455.01\text{ per month}$$
>
> **First three months of the amortization schedule**
>
> | Month $k$ | Opening balance $B_{k-1}$ (PHP) | Interest $I_k = 0.0075 B_{k-1}$ (PHP) | Principal repaid $A - I_k$ (PHP) | Closing balance $B_k$ (PHP) |
> |---|---|---|---|---|
> | 1 | 600,000.00 | 4,500.00 | 7,955.01 | 592,044.99 |
> | 2 | 592,044.99 | 4,440.34 | 8,014.68 | 584,030.31 |
> | 3 | 584,030.31 | 4,380.23 | 8,074.79 | 575,955.53 |
>
> **Total interest over 60 months**
>
> $$I_{\text{total}} = 60(12\,455.013) - 600\,000 = 747\,300.79 - 600\,000 = 147\,300.79$$
>
> **Unpaid balance after payment 36** ($60 - 36 = 24$ payments remain)
>
> $$(P/A, 0.75\%, 24) = \frac{1 - (1.0075)^{-24}}{0.0075} = 21.889146$$
>
> $$B_{36} = 12\,455.013(21.889146) = 272\,629.60$$
>
> **(b) Semiannual sinking fund deposit**
>
> $$(A/F, 3\%, 16) = \frac{0.03}{(1.03)^{16} - 1} = 0.0496108$$
>
> $$A = 1\,200\,000(0.0496108) = 59\,533.02\text{ per half-year}$$
>
> > [!success] Answer
> > (a) **Monthly payment P12,455.01; total interest P147,300.79; remaining balance after month 36 is P272,629.60.**
> > (b) **Semiannual sinking fund deposit P59,533.02.**

---

## 3. Annuities due and deferred annuities

Neither an annuity due nor a deferred annuity requires a separate derivation. Both are ordinary annuities shifted along the time axis. Once you know where $(P/A,i,n)$ and $(F/A,i,n)$ land, shifting them takes one multiplication.

### 3.1 Annuity due

In an **annuity due**, each of the $n$ payments falls at the **beginning** of its period ($t = 0, 1, \dots, n-1$), exactly one period earlier than an ordinary annuity *(Capote & Mandawe p. 321; MESL Econ Elements p. 28)*. Because every peso is paid or received one period earlier, every single term in the present-worth and future-worth sums earns one extra period of compounding. Both $P$ and $F$ therefore multiply by $(1+i)$.

> [!info] Annuity due
> $$P_{\text{due}} = A\,(P/A,i,n)\,(1+i) = A\left[1 + (P/A,i,n-1)\right]$$
>
> $$F_{\text{due}} = A\,(F/A,i,n)\,(1+i) = A\left[(F/A,i,n+1) - 1\right]$$
>
> $P_{\text{due}}$ sits at $t = 0$ (the date of the first payment). $F_{\text{due}}$ sits at $t = n$ (**one period after the last payment**, which falls at $t = n - 1$). Units: pesos.
>
> *(Capote & Mandawe p. 321; Sta. Maria)*

The second form for $P_{\text{due}}$ is easy to verify on the timeline (Fig. 1, panel 2): the payment at $t = 0$ is already at the focal date ($1 \cdot A$), and the remaining $n - 1$ payments at $t = 1, \dots, n - 1$ form a standard ordinary annuity whose present worth at $t = 0$ is $A(P/A,i,n-1)$.

> [!example] Worked Example 3. Equipment lease and immediate-start installment purchase
> (a) A fabrication plant leases a crane for P45,000 at the beginning of each year for 6 years. If money is worth 8 % per year, find the present worth at $t = 0$ and the future worth at the end of year 6.
> (b) A P420,000 CNC lathe is purchased with 12 equal semiannual payments, the first due immediately upon delivery, at 10 % compounded semiannually. Find each payment and compare it with an ordinary installment plan.
>
> **Basis.** Annuity due *(Capote & Mandawe p. 321)*. In (a), $i = 8\%$, $n = 6$. In (b), $i = 5\%$ per half-year, $n = 12$.
>
> **(a) Present worth and future worth**
>
> $$(P/A, 8\%, 6) = \frac{1 - (1.08)^{-6}}{0.08} = 4.622880$$
>
> $$P_{\text{due}} = 45\,000(4.622880)(1.08) = 224\,671.95$$
>
> Check with $1 + (P/A, 8\%, 5) = 1 + 3.992710 = 4.992710$: $45\,000(4.992710) = 224\,671.95$.
>
> $$(F/A, 8\%, 6) = \frac{(1.08)^6 - 1}{0.08} = 7.335929$$
>
> $$F_{\text{due}} = 45\,000(7.335929)(1.08) = 356\,526.15$$
>
> **(b) Semiannual payment starting today**
>
> $$1 + (P/A, 5\%, 11) = 1 + \frac{1 - (1.05)^{-11}}{0.05} = 1 + 8.306414 = 9.306414$$
>
> $$A_{\text{due}} = \frac{420\,000}{9.306414} = 45\,130.16\text{ per half-year}$$
>
> If payments were made at the end of each half-year instead: $A_{\text{ord}} = 420\,000(A/P, 5\%, 12) = 47\,386.67$. Notice that $47\,386.67 / 1.05 = 45\,130.16$.
>
> > [!success] Answer
> > (a) **$P_{\text{due}} = \text{P}224,671.95$; $F_{\text{due}} = \text{P}356,526.15$.**
> > (b) **$A_{\text{due}} = \text{P}45,130.16$ per half-year** (P2,256.51 less per period than the ordinary payment of P47,386.67 because the first payment reduces principal immediately).

### 3.2 Deferred annuity

A **deferred annuity** is an ordinary annuity whose first payment is postponed until the end of period $m + 1$ *(Capote & Mandawe p. 321; MESL Econ Elements pp. 20, 28)*. Because $(P/A,i,n)$ always places the equivalent lump sum one period before the first payment, applying $(P/A,i,n)$ to the $n$ payments lands at $t = m$. Discounting that single lump sum back to $t = 0$ requires multiplying by $(P/F,i,m)$.

> [!info] Deferred annuity
> $$P = A\,(P/A,i,n)\,(P/F,i,m) = A\,\frac{1 - (1+i)^{-n}}{i}\,(1+i)^{-m}$$
>
> Equivalent difference form:
>
> $$P = A\left[(P/A,i,m+n) - (P/A,i,m)\right]$$
>
> Here $n$ is the number of actual payments, and $m$ is the number of **deferral periods before the first payment's period** (so the first payment occurs at $t = m + 1$). Units: pesos.
>
> *(Capote & Mandawe p. 321)*

> [!tip] Quick fact
> - **Counting $m$ without error:** locate the exact period number $t_1$ of the first payment on a sketch, then set $m = t_1 - 1$. "First semiannual payment due at the end of year 3" means $t_1 = 6$, so $m = 5$.
> - **Future worth of a deferred annuity:** deferring the start does not change $F$ at the date of the last payment. $F = A(F/A,i,n)$ at $t = m + n$.

> [!example] Worked Example 4. Deferred annuity with a down payment
> A plant buys an industrial air compressor for P50,000 down and 10 equal semiannual payments of P18,000, with the first payment due at the end of year 3. If interest is 10 % compounded semiannually, find the cash-equivalent price of the compressor.
>
> **Basis.** Deferred ordinary annuity plus down payment *(Capote & Mandawe p. 321)*. Interest per half-year $i = 0.10/2 = 5\%$, number of payments $n = 10$. End of year 3 is period $t_1 = 6$, so the deferral count is $m = 6 - 1 = 5$.
>
> **Step 1. Value of the 10 payments at $t = 5$**
>
> $$(P/A, 5\%, 10) = \frac{1 - (1.05)^{-10}}{0.05} = 7.721735$$
>
> $$P_5 = 18\,000(7.721735) = 138\,991.23$$
>
> **Step 2. Discount $P_5$ back 5 periods to $t = 0$**
>
> $$(P/F, 5\%, 5) = (1.05)^{-5} = 0.783526$$
>
> $$P_{\text{ann}} = 138\,991.23(0.783526) = 108\,903.26$$
>
> Check by difference form: $18\,000[(P/A, 5\%, 15) - (P/A, 5\%, 5)] = 18\,000(10.379658 - 4.329477) = 108\,903.26$.
>
> **Step 3. Add the down payment at $t = 0$**
>
> $$P_{\text{cash}} = 50\,000 + 108\,903.26 = 158\,903.26$$
>
> > [!success] Answer
> > **Cash-equivalent price = P158,903.26.**

---

## 4. Uniform gradient series (arithmetic and geometric)

Equipment operating costs rarely stay flat. As a boiler or pump ages, annual maintenance often rises by a fixed peso increment each year (an **arithmetic gradient** $G$), while fuel and labor costs often escalate by a fixed percentage each year (a **geometric gradient** $g$). Both were introduced in [[Time Value of Money, Interest and Cash Flow Equivalence#11. Gradient series|Time Value of Money Section 11]]; here we tighten the mechanics for board-speed use.

> [!info] Arithmetic and geometric gradient factors
> **Arithmetic gradient** (cash flows $A_1,\, A_1 + G,\, A_1 + 2G,\, \dots,\, A_1 + (n-1)G$ at $t = 1, \dots, n$):
>
> $$P = A_1(P/A,i,n) + G(P/G,i,n), \qquad (P/G,i,n) = \frac{1}{i}\left[\frac{1 - (1+i)^{-n}}{i} - \frac{n}{(1+i)^n}\right]$$
>
> $$A_{\text{eq}} = A_1 + G(A/G,i,n), \qquad (A/G,i,n) = \frac{1}{i} - \frac{n}{(1+i)^n - 1}$$
>
> **Geometric gradient** (cash flows $A_k = A_1(1+g)^{k-1}$ at $t = 1, \dots, n$):
>
> $$P = A_1\,\frac{1 - \left(\frac{1+g}{1+i}\right)^n}{i - g} \quad (i \neq g), \qquad P = \frac{n A_1}{1 + i} \quad (i = g)$$
>
> Units: $P, A_1, G, A_{\text{eq}}$ in pesos; $i, g$ in decimal per period.
>
> *(Blank & Tarquin Ch. 2 and 3; Sullivan, Wicks & Koelling Ch. 4)*

![[e7-03-gradient-cash-flows.webp|520]]
*Fig. 3. Left: arithmetic gradient decomposition into base annuity $A_1$ and gradient $(k-1)G$ (Example 5a). Right: geometric escalation at $g = 6\%$ per year (Example 5b).*

> [!tip] Quick fact
> - **Standard arithmetic gradient timing:** the gradient component is **$0G$ at $t = 1$** and **$1G$ at $t = 2$** and reaches $(n-1)G$ at $t = n$. The value $n$ is still the total number of periods, not $n - 1$.
> - **Decreasing arithmetic gradient:** use a negative $G$ ($P = A_1(P/A,i,n) - |G|(P/G,i,n)$).

> [!example] Worked Example 5. Escalating boiler maintenance and fuel costs
> (a) Annual maintenance on a steam boiler is P20,000 at the end of year 1 and rises by P4,000 each year through year 8. At $i = 10\%$, find the present worth and equivalent uniform annual cost (EUAC).
> (b) Annual fuel cost for a generator is P100,000 at the end of year 1 and escalates by 6 % per year for 10 years. Find the present worth at $i = 10\%$, and also for the special case $g = i = 10\%$.
>
> **Basis.** Arithmetic and geometric gradient series *(Blank & Tarquin Ch. 2 and 3)*.
>
> **(a) Arithmetic gradient ($A_1 = 20\,000$, $G = 4\,000$, $i = 10\%$, $n = 8$)**
>
> $$(P/A, 10\%, 8) = \frac{1 - (1.10)^{-8}}{0.10} = 5.334926$$
>
> $$(P/G, 10\%, 8) = \frac{1}{0.10}\left[5.334926 - \frac{8}{(1.10)^8}\right] = 10(5.334926 - 3.732059) = 16.028672$$
>
> $$PW = 20\,000(5.334926) + 4\,000(16.028672) = 106\,698.52 + 64\,114.69 = 170\,813.21$$
>
> $$(A/G, 10\%, 8) = \frac{1}{0.10} - \frac{8}{(1.10)^8 - 1} = 10 - \frac{8}{1.143589} = 3.004479$$
>
> $$EUAC = 20\,000 + 4\,000(3.004479) = 32\,017.91\text{ per year}$$
>
> Check: $PW \cdot (A/P, 10\%, 8) = 170\,813.21(0.187444) = 32\,017.91$.
>
> **(b) Geometric gradient ($A_1 = 100\,000$, $i = 10\%$, $n = 10$)**
>
> For $g = 6\%$ ($i \neq g$):
>
> $$PW = 100\,000\,\frac{1 - (1.06/1.10)^{10}}{0.10 - 0.06} = 100\,000\,\frac{1 - 0.690449}{0.04} = 773\,876.72$$
>
> For $g = i = 10\%$:
>
> $$PW = \frac{10(100\,000)}{1.10} = 909\,090.91$$
>
> > [!success] Answer
> > (a) **$PW = \text{P}170,813.21$; $EUAC = \text{P}32,017.91$ per year.**
> > (b) **$PW = \text{P}773,876.72$ at $g = 6\%$; $PW = \text{P}909,090.91$ at $g = 10\%$.**

---

## 5. Perpetuities

What happens when an ordinary annuity never stops? Let $n \to \infty$ in $P = A\dfrac{1 - (1+i)^{-n}}{i}$. For any positive interest rate $i > 0$, $(1+i)^{-n} \to 0$, leaving:

$$P = \frac{A}{i}$$

The physical intuition is transparent: if you place a principal $P$ in an account earning rate $i$ per period, it generates exactly $Pi$ in interest every period forever without touching the principal. Setting $Pi = A$ immediately gives $P = A/i$. A perpetuity has **no finite future worth** because payments never stop.

> [!info] Perpetuity forms
> | Type | Cash-flow timing | Present worth $P$ at $t = 0$ |
> |---|---|---|
> | **Ordinary perpetuity** | $A$ at $t = 1, 2, 3, \dots$ | $P = \dfrac{A}{i}$ |
> | **Perpetuity due** | $A$ at $t = 0, 1, 2, \dots$ | $P = A + \dfrac{A}{i}$ |
> | **Deferred perpetuity** | $A$ at $t = m+1, m+2, \dots$ | $P = \dfrac{A}{i}(1+i)^{-m}$ |
> | **Periodic perpetuity** | $R$ every $k$ periods ($t = k, 2k, 3k, \dots$) | $P = \dfrac{R}{(1+i)^k - 1}$ |
> | **Growing perpetuity** | $A_1(1+g)^{t-1}$ at $t = 1, 2, \dots$ ($i > g$) | $P = \dfrac{A_1}{i - g}$ |
>
> Units: $P, A, A_1, R$ in pesos; $i, g$ in decimal per period.
>
> *(Capote & Mandawe p. 322; Blank & Tarquin Ch. 5; Sta. Maria)*

The **periodic perpetuity** formula is the bridge to capitalized cost. A lump sum $R$ paid every $k$ years ($t = k, 2k, 3k, \dots$) is equivalent to an annual sinking-fund deposit $A = R(A/F,i,k)$ paid every single year forever. Dividing that perpetual annual cost by $i$ gives:

$$P = \frac{R(A/F,i,k)}{i} = \frac{R}{i}\cdot\frac{i}{(1+i)^k - 1} = \frac{R}{(1+i)^k - 1}$$

> [!tip] Quick fact
> - **Growing perpetuity condition:** $P = A_1/(i - g)$ converges **only when $i > g$**. If $g \ge i$, the present worth is infinite.
> - **Consol bond:** a government bond with no maturity date paying fixed coupon $Fr$ forever is a perpetuity with value $P = Fr/i$ *(MESL Econ Elements p. 11)*.

> [!example] Worked Example 6. Five perpetuity variants at 8 % per year
> Money is worth 8 % effective per year. Compute the present worth at $t = 0$ of each perpetual stream:
> (a) P40,000 at the end of every year forever.
> (b) P40,000 starting today and every year thereafter.
> (c) P40,000 per year forever, with the first payment at the end of year 5.
> (d) P150,000 every 4 years forever, starting at the end of year 4.
> (e) P40,000 at the end of year 1, growing by 3 % per year forever.
>
> **Basis.** Perpetuity limits *(Capote & Mandawe p. 322; Blank & Tarquin Ch. 5)*.
>
> **(a) Ordinary perpetuity**
>
> $$P = \frac{40\,000}{0.08} = 500\,000.00$$
>
> **(b) Perpetuity due**
>
> $$P = 40\,000 + \frac{40\,000}{0.08} = 540\,000.00$$
>
> **(c) Deferred perpetuity** (first payment at $t = 5 \implies m = 4$)
>
> $$P_4 = \frac{40\,000}{0.08} = 500\,000.00$$
>
> $$P_0 = 500\,000(1.08)^{-4} = 500\,000(0.735030) = 367\,514.93$$
>
> **(d) Periodic perpetuity** ($k = 4$ years)
>
> $$P = \frac{150\,000}{(1.08)^4 - 1} = \frac{150\,000}{0.360489} = 416\,101.51$$
>
> **(e) Growing perpetuity** ($i = 8\% > g = 3\%$)
>
> $$P = \frac{40\,000}{0.08 - 0.03} = \frac{40\,000}{0.05} = 800\,000.00$$
>
> > [!success] Answer
> > **(a) P500,000.00; (b) P540,000.00; (c) P367,514.93; (d) P416,101.51; (e) P800,000.00.**

---

## 6. Capitalized cost and infinite-life engineering assets

Public infrastructure (bridges, dams, flood-control dikes, municipal water pipelines) and permanent plant facilities are evaluated on an **indefinite service horizon**. Instead of choosing an arbitrary study period, engineers convert every initial, annual, and periodic renewal cost into one lump sum at $t = 0$: the **capitalized cost**.

> [!info] Capitalized cost
> **Capitalized cost ($CC$)** is the present worth of all costs associated with acquiring, operating, maintaining, and perpetually renewing an asset for an infinite period of time *(MESL Econ Elements pp. 11, 30; Blank & Tarquin Ch. 5)*:
>
> $$CC = FC + \frac{OM}{i} + \frac{RC - SV}{(1+i)^k - 1}$$
>
> where:
> - $FC$ = first cost (initial investment at $t = 0$), pesos
> - $OM$ = annual operation and maintenance cost forever, pesos/yr
> - $RC$ = replacement (renewal) cost every $k$ years, pesos (often $RC = FC$ when not stated separately)
> - $SV$ = salvage value recovered at each replacement, pesos
> - $k$ = useful life (renewal interval), years
> - $i$ = effective annual interest rate (MARR), decimal/yr
>
> **Equivalence to annual cost:** multiplying through by $i$ gives the Equivalent Uniform Annual Cost over an infinite horizon:
>
> $$EUAC = CC \cdot i = FC \cdot i + OM + (RC - SV)(A/F, i, k)$$
>
> *(Capote & Mandawe p. 322; Blank & Tarquin Ch. 5; Sta. Maria)*

Notice the elegance of $CC = EUAC/i$: if two perpetual projects are compared, the one with the lower capitalized cost **always** has the lower EUAC (see [[Evaluating Engineering Alternatives#6. Capitalized cost for infinite lives|Evaluating Engineering Alternatives Section 6]]).

> [!tip] Quick fact
> - **Non-recurring future costs** (such as a one-time upgrade $C_t$ at year $t$ that does not repeat) are discounted only once: add $C_t(P/F,i,t)$ directly to $CC$.
> - **If $RC = FC$ and $SV = 0$**, the initial cost plus perpetual renewals simplify to a single term: $FC + \dfrac{FC}{(1+i)^k - 1} = \dfrac{FC\,(1+i)^k}{(1+i)^k - 1} = \dfrac{FC\,(A/P,i,k)}{i}$.
> - **Salvage value sign:** $SV$ is an inflow at replacement time, so it **reduces** the net renewal outlay to $(RC - SV)$. Never subtract $SV$ from $FC$ at $t = 0$.

![[e7-04-perpetuity-and-capitalized-cost.webp|540]]
*Fig. 4. Infinite-life cash-flow timeline and capitalized cost breakdown for the concrete bridge in Example 7 ($i = 8\%$, $k = 15$ yr).*

> [!example] Worked Example 7. Capitalized cost of a concrete bridge with periodic resurfacing
> A municipal concrete bridge has a first cost of P12,000,000, annual maintenance of P250,000, and requires major deck resurfacing every 15 years at a cost of P3,500,000 with P200,000 recovered from salvaged deck materials. At an effective interest rate of 8 % per year, find the capitalized cost and the equivalent uniform annual cost.
>
> **Basis.** Infinite-life capitalized cost with $RC \neq FC$ *(Blank & Tarquin Ch. 5; Capote & Mandawe p. 322)*. $FC = 12\,000\,000$, $OM = 250\,000$, $RC = 3\,500\,000$, $SV = 200\,000$, $k = 15$, $i = 8\%$.
>
> **Step 1. Capitalized annual maintenance**
>
> $$CC_{OM} = \frac{250\,000}{0.08} = 3\,125\,000.00$$
>
> **Step 2. Capitalized net resurfacing every 15 years**
>
> $$(1.08)^{15} = 3.172169$$
>
> $$CC_{\text{ren}} = \frac{3\,500\,000 - 200\,000}{3.172169 - 1} = \frac{3\,300\,000}{2.172169} = 1\,519\,218.73$$
>
> **Step 3. Total capitalized cost and EUAC**
>
> $$CC = 12\,000\,000 + 3\,125\,000 + 1\,519\,218.73 = 16\,644\,218.73$$
>
> $$EUAC = CC \cdot i = 16\,644\,218.73(0.08) = 1\,331\,537.50\text{ per year}$$
>
> > [!success] Answer
> > **Capitalized cost = P16,644,218.73; EUAC = P1,331,537.50 per year.**

> [!example] Worked Example 8. Comparing two infinite-life pipeline alternatives
> A cooling-water main is needed indefinitely. Compare two pipe materials at MARR $= 10\%$:
> - **Pipeline A (Cast Iron):** $FC = \text{P}4,500,000$, life $k = 30$ years, $SV = \text{P}300,000$, $OM = \text{P}120,000$/yr, $RC = FC$.
> - **Pipeline B (HDPE):** $FC = \text{P}2,800,000$, life $k = 15$ years, $SV = 0$, $OM = \text{P}180,000$/yr, $RC = FC$.
>
> Which material is more economical?
>
> **Basis.** Capitalized cost comparison *(Blank & Tarquin Ch. 5; Evaluating Engineering Alternatives Section 6)*.
>
> **Pipeline A (Cast Iron)**
>
> $$CC_A = 4\,500\,000 + \frac{120\,000}{0.10} + \frac{4\,500\,000 - 300\,000}{(1.10)^{30} - 1}$$
>
> $$CC_A = 4\,500\,000 + 1\,200\,000 + \frac{4\,200\,000}{16.449402} = 4\,500\,000 + 1\,200\,000 + 255\,328.43 = 5\,955\,328.43$$
>
> $$EUAC_A = 5\,955\,328.43(0.10) = 595\,532.84\text{ per year}$$
>
> **Pipeline B (HDPE)**
>
> $$CC_B = 2\,800\,000 + \frac{180\,000}{0.10} + \frac{2\,800\,000}{(1.10)^{15} - 1}$$
>
> $$CC_B = 2\,800\,000 + 1\,800\,000 + \frac{2\,800\,000}{3.177248} = 2\,800\,000 + 1\,800\,000 + 881\,265.75 = 5\,481\,265.75$$
>
> $$EUAC_B = 5\,481\,265.75(0.10) = 548\,126.58\text{ per year}$$
>
> > [!success] Answer
> > **Choose Pipeline B (HDPE).** Its capitalized cost (P5,481,265.75) is **P474,062.67 lower** than Cast Iron (P5,955,328.43) (an annual saving of P47,406.27 per year in EUAC. At 10 %, the P1.70M initial capital saving outweighs the higher maintenance and shorter 15-year renewal cycle.

---

## 7. Bond fundamentals, classification, and valuation

### 7.1 Bond structure and classification

When a corporation or government needs long-term debt capital (typically 10 years or more) to build a power plant, highway, or factory, it issues **bonds** instead of borrowing from a single bank. Each bond is a standardized contract promising two cash flows to whoever holds it: a fixed periodic interest payment (an ordinary annuity of coupons) plus a lump-sum repayment at maturity.

> [!info] Bond
> A **bond** is a certificate of indebtedness of a corporation or government, usually for a period of not less than 10 years, in which the issuer binds itself to pay the holder a fixed periodic interest (coupon) and a stated redemption amount at maturity.
>
> *(Capote & Mandawe p. 328; Sta. Maria)*

Philippine ME board exams frequently test bond definitions from *MESL Engineering Economics Elements* (pp. 1, 11, 14-16) and Sta. Maria:

| Classification | Bond type | Defining feature |
|---|---|---|
| **By security** | **Mortgage bond** | Secured by a mortgage on specified physical assets of the corporation |
| **By security** | **Collateral trust bond** | Secured by stocks or bonds of other corporations deposited with a trustee |
| **By security** | **Equipment obligation (lien) bond** | Secured by a lien on specific equipment (classic board wording: railroad equipment) |
| **By security** | **Debenture bond** | Unsecured; backed only by the general credit and earning power of the issuer |
| **By security** | **Joint bond** | Issued jointly by two or more corporations |
| **By registration** | **Registered bond** | Owner's name is recorded by the issuer; interest is paid directly without coupons |
| **By registration** | **Coupon bond** | Detachable coupons are attached specifying interest due and each **coupon date** |
| **By maturity** | **Serial bond** | Face value is redeemed in installments, with interest paid on the unpaid principal |
| **By maturity** | **Consol** | Government bond with an indefinite life and no maturity date ($P = Fr/i$) |

*Table 2. Bond classifications tested on the Philippine ME board exam. Sources: Capote & Mandawe p. 328; Sta. Maria; MESL Econ Elements pp. 1, 11, 14-16.*

Eight standard parameters describe every bond calculation (matching [[Financial Accounting and Capital Financing#5. Bonds|Financial Accounting Section 5]]):

- **Face (par) value ($F$):** the borrowed principal printed on the bond; coupons are always computed on $F$.
- **Bond rate or coupon rate ($r$):** the stated interest rate per coupon period.
- **Periodic coupon ($Fr$):** the fixed peso payment received at the end of each period.
- **Redemption (maturity) value ($R$):** the lump sum paid at maturity ($R = F$ when redeemed at par; $R = 1.10F$ when redeemed "at 110 %").
- **Investment rate or yield ($i$):** the periodic rate of return required (or earned) by the investor.
- **Number of periods ($n$):** remaining coupon periods until redemption.
- **Premium ($P - R > 0$):** bond bought above redemption value (occurs when coupon rate exceeds yield on a par bond, $r > i$).
- **Discount ($R - P > 0$):** bond bought below redemption value (occurs when yield exceeds coupon rate on a par bond, $i > r$).

> [!tip] Quick fact
> - **Flat price vs. quoted price:** between coupon dates, the **flat price** is the actual purchase price paid on that day; the **quoted price** (sometimes called the **"and-interest" price**) excludes accrued interest; the difference is **accrued interest** ($\text{Flat price} = \text{Quoted price} + \text{Accrued interest}$) *(MESL Econ Elements p. 15)*.
> - **When bought at a discount:** each coupon payment $Fr$ is too small to pay all the interest $Pi$ due on the investor's purchase price; the shortfall is recovered at maturity when the bond redeems at the higher value $R$ *(MESL Econ Elements p. 15)*.

### 7.2 Bond valuation equation and Makeham's formula

A bond's fair price $P$ today is simply the present worth of its remaining coupons (an ordinary annuity of $Fr$) plus the present worth of its redemption value $R$ (a single payment at $t = n$), both discounted at the investor's required yield $i$:

> [!info] Bond valuation formula
> $$P = Fr\,(P/A,i,n) + R\,(P/F,i,n) = Fr\,\frac{1 - (1+i)^{-n}}{i} + R(1+i)^{-n}$$
>
> **Makeham's (premium/discount) form:** substituting $(1+i)^{-n} = 1 - i(P/A,i,n)$ rewrites the price directly around $R$:
>
> $$P = R + (Fr - Ri)\,(P/A,i,n)$$
>
> Units: $P, F, R$ in pesos; $r, i$ in decimal **per coupon period**; $n$ in coupon periods.
>
> *(Capote & Mandawe pp. 328-329; Sta. Maria; Blank & Tarquin Ch. 5)*

Makeham's form makes the premium/discount rule obvious by inspection: when $R = F$, the sign of $(P - F)$ is the sign of $(r - i)$.
- If $i < r$, then $Fr > Ri$, so $P > R$ (**premium**).
- If $i = r$ (and $R = F$), then $Fr - Fi = 0$, so $P = F$ (**par**).
- If $i > r$, then $Fr < Ri$, so $P < R$ (**discount**).

Because coupon payments and redemption are fixed, **bond price moves inversely with required yield**, and the price-yield curve is **convex** (Fig. 5, left): a 1 % drop in yield raises the price by more than a 1 % rise in yield lowers it. As maturity approaches at a constant yield, both premium and discount bonds converge toward $R$ (**pull-to-par**, Fig. 5, right).

![[e7-05-bond-price-yield-and-pull-to-par.webp|540]]
*Fig. 5. Left: convex inverse relation between bond price and yield for a P1,000, 8 %, 10-year par bond. Right: pull-to-par convergence as remaining years decrease from 10 to 0.*

> [!example] Worked Example 9. Pricing semiannual-coupon bonds (par redemption and premium redemption)
> (a) A P10,000 bond pays 8 % nominal interest compounded semiannually and matures at par in 10 years. What price should an investor pay to earn a 10 % nominal yield compounded semiannually?
> (b) A P5,000, 10 % bond pays interest semiannually and will be redeemed at 108 % in 6 years. Find the purchase price to yield 8 % compounded semiannually.
>
> **Basis.** Bond valuation formula *(Capote & Mandawe p. 329)*. All rates and periods are expressed per half-year.
>
> **(a) Par redemption ($F = R = 10\,000$, $r = 4\%$, $i = 5\%$, $n = 20$)**
>
> $$Fr = 10\,000(0.04) = 400\text{ per half-year}$$
>
> $$(P/A, 5\%, 20) = \frac{1 - (1.05)^{-20}}{0.05} = 12.462210, \qquad (P/F, 5\%, 20) = (1.05)^{-20} = 0.376889$$
>
> $$P = 400(12.462210) + 10\,000(0.376889) = 4\,984.88 + 3\,768.89 = 8\,753.78$$
>
> Check by Makeham's formula: $P = 10\,000 + (400 - 500)(12.462210) = 10\,000 - 1\,246.22 = 8\,753.78$ (a discount of P1,246.22).
>
> **(b) Redemption above par ($F = 5\,000$, $R = 1.08(5\,000) = 5\,400$, $r = 5\%$, $i = 4\%$, $n = 12$)**
>
> $$Fr = 5\,000(0.05) = 250\text{ per half-year}$$
>
> $$(P/A, 4\%, 12) = \frac{1 - (1.04)^{-12}}{0.04} = 9.385074, \qquad (P/F, 4\%, 12) = (1.04)^{-12} = 0.624597$$
>
> $$P = 250(9.385074) + 5\,400(0.624597) = 2\,346.27 + 3\,372.82 = 5\,719.09$$
>
> Check by Makeham's formula: $P = 5\,400 + (250 - 5\,400 \times 0.04)(9.385074) = 5\,400 + 34(9.385074) = 5\,719.09$.
>
> > [!success] Answer
> > (a) **P8,753.78** (discount, since 10 % yield > 8 % coupon).
> > (b) **P5,719.09** (premium above both face and redemption value).

---

## 8. Bond yield (YTM), redemption value, and bond sinking funds

### 8.1 Yield to maturity (YTM) and the current-yield trap

When the purchase price $P$ is known and the investor's rate of return $i$ is unknown, we solve the bond equation for $i$:

$$P = Fr\,(P/A,i,n) + R\,(P/F,i,n)$$

This root is the **yield to maturity (YTM)**, which is the bond's internal rate of return if held to maturity *(Blank & Tarquin Ch. 5; Financial Accounting Section 5.5)*. Because $i$ cannot be isolated algebraically, three standard methods are used:

1. **Approximate yield formula** (fast board estimate and starting guess for trial):
   $$i_{\text{approx}} = \frac{\text{Average annual interest}}{\text{Average investment}} = \frac{Fr + \dfrac{R - P}{n}}{\dfrac{R + P}{2}}$$
   *(MESL Econ Elements p. 15; Sta. Maria)*
2. **Trial and linear interpolation:** evaluate $P(i_1)$ and $P(i_2)$ at two nearby rates bracketing $P$, then interpolate.
3. **Calculator SOLVE / numerical root-finding:** since $P(i)$ decreases strictly with $i$, any root solver converges to the unique positive YTM.

> [!warning] Current yield vs. yield to maturity (board convention split)
> **Current yield** is simply $Fr / P$ (annual coupon divided by market price); it omits the capital gain or loss $(R - P)$ at maturity. For a discount bond ($P < R$), $\text{Current yield} < \text{YTM}$; for a premium bond ($P > R$), $\text{Current yield} > \text{YTM}$.
>
> On some older Philippine board problems phrased "rate of interest of this investment" without saying "to maturity", the printed key uses **current yield** $Fr/P$ rather than YTM *(see [[Financial Accounting and Capital Financing#5.5 Yield to maturity|Financial Accounting Section 5.5]])*. Always check both when choices are widely spaced; use YTM whenever maturity and yield-to-maturity wording are stated.

> [!example] Worked Example 10. Finding yield to maturity of a discount bond
> A P1,000 bond with an 8 % annual coupon matures at par in 10 years and is purchased for P880. Find (a) the current yield, (b) the approximate YTM, and (c) the YTM by trial and interpolation.
>
> **Basis.** $F = R = 1\,000$, $Fr = 80$, $n = 10$, $P = 880$. Since $P < R$, the yield must exceed the 8 % coupon.
>
> **(a) Current yield**
>
> $$i_{\text{current}} = \frac{80}{880} = 0.09091 = 9.09\ \%$$
>
> **(b) Approximate YTM**
>
> $$i_{\text{approx}} = \frac{80 + (1\,000 - 880)/10}{(1\,000 + 880)/2} = \frac{80 + 12}{940} = \frac{92}{940} = 0.09787 = 9.79\ \%$$
>
> **(c) Trial and interpolation** (bracketing $P = 880$ near 9.79 %)
>
> | Trial rate $i$ | $(P/A, i, 10)$ | $(P/F, i, 10)$ | $P(i) = 80(P/A) + 1\,000(P/F)$ (PHP) |
> |---|---|---|---|
> | 9 % | 6.417658 | 0.422411 | 513.41 + 422.41 = 935.82 |
> | **10 %** | **6.144567** | **0.385543** | **491.57 + 385.54 = 877.11** |
> | 11 % | 5.889232 | 0.352184 | 471.14 + 352.18 = 823.32 |
>
> Interpolating between 9 % ($P = 935.82$) and 10 % ($P = 877.11$):
>
> $$f = \frac{935.82 - 880.00}{935.82 - 877.11} = \frac{55.82}{58.71} = 0.9508$$
>
> $$i = 9\ \% + 0.9508(1\ \%) = 9.95\ \%$$
>
> Exact numerical root: $9.9486\ \%$.
>
> > [!success] Answer
> > **(a) Current yield 9.09 %; (b) Approximate YTM 9.79 %; (c) Interpolated YTM 9.95 % (exact 9.95 %).**

### 8.2 Bond sinking funds and unknown redemption value

From the **issuer's** side, retiring a large bond issue of total face value $F$ at maturity requires a lump sum in year $n$. Rather than scrambling for cash in year $n$, the issuer often sets up a **bond sinking fund** earning rate $i_s$ (which generally differs from the bond coupon rate $r$).

> [!info] Bond sinking fund and issuer outlay
> - **Periodic sinking-fund deposit:** $D_s = R\,(A/F, i_s, n) = R\,\dfrac{i_s}{(1+i_s)^n - 1}$ (with $R = F$ when redeemed at par)
> - **Total periodic cost to the issuer:** $\text{Outlay} = Fr + D_s$
> - **Sinking-fund balance after $k$ deposits:** $S_k = D_s\,(F/A, i_s, k)$
>
> *(Capote & Mandawe p. 329; Blank & Tarquin Ch. 5)*

![[e7-06-bond-cash-flows-and-sinking-fund.webp|540]]
*Fig. 6. Left: bondholder cash flows ($P$, $Fr$, $R$). Right: issuer sinking fund growth for the P2.0M bond issue in Example 11a ($i_s = 5\%$, $n = 12$ yr).*

> [!example] Worked Example 11. Bond sinking fund and unknown redemption value
> (a) A utility issues P2,000,000 of 9 % annual-coupon bonds redeemable at par in 12 years and establishes a sinking fund earning 5 % per year to retire the issue. Find the annual sinking-fund deposit, the total annual outlay to the issuer, and the balance in the fund after 8 years.
> (b) A P1,000 bond with an 8 % annual coupon maturing in 6 years is sold at P960 to yield 10 % per year. Find the required redemption value $R$.
>
> **Basis.** Bond sinking fund and bond valuation equation solved for $R$ *(Capote & Mandawe p. 329)*.
>
> **(a) Sinking fund ($F = R = 2\,000\,000$, $r = 9\%$, $i_s = 5\%$, $n = 12$)**
>
> $$(A/F, 5\%, 12) = \frac{0.05}{(1.05)^{12} - 1} = 0.0628254$$
>
> $$D_s = 2\,000\,000(0.0628254) = 125\,650.82\text{ per year}$$
>
> $$\text{Annual coupon} = 2\,000\,000(0.09) = 180\,000.00\text{ per year}$$
>
> $$\text{Total annual outlay} = 180\,000.00 + 125\,650.82 = 305\,650.82\text{ per year}$$
>
> Balance after $k = 8$ years:
>
> $$(F/A, 5\%, 8) = \frac{(1.05)^8 - 1}{0.05} = 9.549109$$
>
> $$S_8 = 125\,650.82(9.549109) = 1\,199\,853.36$$
>
> **(b) Unknown redemption value ($P = 960$, $Fr = 80$, $i = 10\%$, $n = 6$)**
>
> Rearrange $P = Fr(P/A,i,n) + R(P/F,i,n)$:
>
> $$R = \left[P - Fr(P/A, 10\%, 6)\right](F/P, 10\%, 6)$$
>
> $$(P/A, 10\%, 6) = 4.355261, \qquad (F/P, 10\%, 6) = (1.10)^6 = 1.771561$$
>
> $$R = \left[960 - 80(4.355261)\right](1.771561) = (960 - 348.42)(1.771561) = 1\,083.45$$
>
> > [!success] Answer
> > (a) **Annual deposit P125,650.82; total annual outlay P305,650.82; balance after 8 years P1,199,853.36.**
> > (b) **Required redemption value $R = \text{P}1,083.45$.**

---

## 9. Self-checks

> [!question]- 1. Why is the present worth of an annuity due always $(1+i)$ times the present worth of an ordinary annuity with the same $A$, $i$, and $n$?
> > [!success]- Answer
> > Every single payment in an annuity due occurs one period earlier than in an ordinary annuity ($t = 0, \dots, n-1$ instead of $t = 1, \dots, n$). Shifting each cash flow one period closer to $t = 0$ removes one factor of $(1+i)^{-1}$ from every term, which multiplies the entire sum by $(1+i)$.

> [!question]- 2. Six annual payments of P10,000 begin at the end of year 4. What are $m$ and $n$ in $P = A(P/A,i,n)(P/F,i,m)$?
> > [!success]- Answer
> > $n = 6$ (six actual payments at $t = 4, 5, 6, 7, 8, 9$) and $m = 3$ (since $(P/A,i,6)$ places the lump sum one period before the first payment, at $t = 3$, which must be discounted back 3 periods to $t = 0$).

> [!question]- 3. How does the present worth of a perpetuity due compare with an ordinary perpetuity of the same payment $A$ and rate $i$?
> > [!success]- Answer
> > A perpetuity due has one extra payment at $t = 0$ on top of the infinite stream at $t = 1, 2, \dots$, so $P_{\text{due}} = A + A/i$. It exceeds the ordinary perpetuity by exactly one payment $A$ (which also equals $(A/i)(1+i)$).

> [!question]- 4. A pump costs P500,000, lasts 10 years with P50,000 salvage value, and costs P20,000 per year to maintain. Find its capitalized cost and EUAC at $i = 10\%$.
> > [!success]- Answer
> > $CC = 500\,000 + \dfrac{20\,000}{0.10} + \dfrac{500\,000 - 50\,000}{(1.10)^{10} - 1} = 500\,000 + 200\,000 + 282\,354.28 = \text{P}982,354.28$. Its equivalent annual cost is $EUAC = CC(0.10) = \text{P}98,235.43$ per year.

> [!question]- 5. A par-redemption bond has a 6 % coupon rate and is bought to yield 8 %. Is it bought at a premium or a discount, and is its current yield above or below 8 %?
> > [!success]- Answer
> > Since $i > r$, it is bought at a **discount** ($P < F$). Because part of the 8 % YTM comes from the capital gain $(F - P)$ at maturity, the current yield $Fr/P$ is **below** 8 % (between 6 % and 8 %).

> [!question]- 6. A P1,000 bond with an 8 % coupon payable semiannually is purchased 2 months after the last coupon date. What is the accrued interest added to the quoted price to get the flat price?
> > [!success]- Answer
> > Each semiannual coupon is $1\,000(0.04) = \text{P}40$ over 6 months. After 2 months, the accrued interest is $40 \times (2/6) = \text{P}13.33$.

> [!question]- 7. A government consol pays P120 per year indefinitely. What is its fair value if the market yield is 6 % per year?
> > [!success]- Answer
> > A consol is a perpetuity with no maturity date: $P = Fr/i = 120 / 0.06 = \text{P}2,000.00$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Ordinary, due, or deferred annuity
- **Spot it:** Equal payments $A$ at equal intervals; keywords "end of each period" (ordinary), "beginning / starting today / in advance" (due), or "first payment after $k$ years" (deferred).
- **3-Minute Steps:**
  1. Sketch ticks $0, 1, \dots$ and mark the first payment $t_1$ and total count $n$.
  2. Match $i$ to the payment period (if mismatched, jump to Pattern 2 first).
  3. Apply $(P/A,i,n)$: it lands at $t_1 - 1$. If $t_1 = 1$, done; if $t_1 = 0$, multiply by $(1+i)$ (or use $1 + (P/A,i,n-1)$); if $t_1 > 1$, multiply by $(P/F,i,t_1 - 1)$.
- **Traps & conventions:** Never set $m = t_1$; always set $m = t_1 - 1$. For loan remaining balance after $k$ payments, use remaining count $n - k$ in $B_k = A(P/A,i,n-k)$.
- **Sanity check:** $P$ must be strictly less than $nA$ (for $i > 0$), and $F$ must be strictly greater than $nA$.

### Pattern 2. Payment-period and compounding-period mismatch (general annuity)
- **Spot it:** Payment interval differs from compounding frequency (e.g., quarterly deposits at 12 % compounded monthly, or semiannual payments on an effective annual rate).
- **3-Minute Steps:**
  1. Compute effective rate per payment period: $i_{\text{pay}} = (1 + r/m)^{m/p} - 1$ (or $(1 + i_{\text{eff}})^{1/p} - 1$ if given an effective annual rate).
  2. Set $n = (\text{years}) \times p$.
  3. Plug $i_{\text{pay}}$ and $n$ into the standard annuity factor.
- **Traps & conventions:** Dividing nominal $r$ by $p$ when $p \neq m$ gives a close-looking distractor (Example 1: P214,963 vs. true P215,622).
- **Sanity check:** When compounding is more frequent than payments ($m > p$), $i_{\text{pay}}$ is slightly larger than $r/p$.

### Pattern 3. Perpetuity and deferred or periodic perpetuity
- **Spot it:** Keywords "forever", "indefinitely", "endowment", "in perpetuity", "consol".
- **3-Minute Steps:**
  1. Ordinary: $P = A/i$. Due: $P = A + A/i$.
  2. Deferred (first at $t_1$): $P = (A/i)(1+i)^{-(t_1 - 1)}$.
  3. Every $k$ periods: $P = R / [(1+i)^k - 1]$.
  4. Growing at $g < i$: $P = A_1 / (i - g)$.
- **Traps & conventions:** Do not confuse a deferred perpetuity starting at $t = 5$ ($m = 4$) with a periodic perpetuity every 5 years (denominator $(1+i)^5 - 1$).
- **Sanity check:** At $i = 10\%$, an ordinary perpetuity is worth exactly $10A$.

### Pattern 4. Capitalized cost and infinite-life comparison
- **Spot it:** "Capitalized cost", "perpetual service", bridges, dams, pipelines, roofs with renewal interval $k$ and salvage value $SV$.
- **3-Minute Steps:**
  1. Put $FC$ at $t = 0$.
  2. Divide perpetual annual $OM$ by $i$.
  3. Divide net renewal $(RC - SV)$ by $[(1+i)^k - 1]$.
  4. Sum all three terms (plus any one-time future cost discounted by $(P/F,i,t)$). For EUAC, multiply $CC$ by $i$.
- **Traps & conventions:** Do not subtract $SV$ from $FC$; $SV$ only reduces $RC$ at each replacement. If $RC$ is not stated, standard board convention takes $RC = FC$.
- **Sanity check:** $CC$ must exceed $FC + OM/i$; for $k \ge 50$ years at 10 %, the renewal term is under 1 % of $RC$.

### Pattern 5. Bond price and unknown redemption value
- **Spot it:** Face value $F$, bond/coupon rate $r$, yield $i$, maturity $n$, redemption $R$ ("at par" or "at 105 %").
- **3-Minute Steps:**
  1. Convert $r$, $i$, and $n$ to the **coupon period** (for semiannual: halve annual $r$ and nominal $i$, double years).
  2. Compute coupon $Fr$ using **face value $F$**, never $R$.
  3. Evaluate $P = Fr(P/A,i,n) + R(P/F,i,n)$ (or solve linearly for $R$ if $P$ is given).
- **Traps & conventions:** Forgetting to halve $r$ and $i$ on semiannual bonds is the single most common error. Always verify whether redemption is at par ($R = F$) or at a percentage of par.
- **Sanity check:** On a par bond, $i < r \implies P > F$ (premium); $i > r \implies P < F$ (discount); $i = r \implies P = F$.

### Pattern 6. Bond yield (YTM) and bond sinking fund
- **Spot it:** Given $P, F, r, R, n$, find yield $i$; or issuer sets up a sinking fund at rate $i_s$ to retire bonds.
- **3-Minute Steps:**
  1. For YTM: compute $i_{\text{approx}} = \dfrac{Fr + (R-P)/n}{(R+P)/2}$, test the nearest integer rate and an adjacent rate in $P(i)$, and interpolate linearly (or use calculator SOLVE).
  2. For bond sinking fund: $D_s = R(A/F,i_s,n)$; total periodic outlay $= Fr + D_s$; balance after $k$ periods $= D_s(F/A,i_s,k)$.
- **Traps & conventions:** Never mix the bond coupon rate $r$ with the sinking-fund earning rate $i_s$. Watch for older board stems asking "rate of interest of this investment" without "to maturity", where the printed key may be current yield $Fr/P$.
- **Sanity check:** For a discount bond, $\text{coupon rate} < \text{current yield} < \text{YTM}$; for a premium bond, $\text{YTM} < \text{current yield} < \text{coupon rate}$.

---

## Appendix A. Formula sheet

### Annuities and gradients

| Relation | Formula | Symbols and units |
|---|---|---|
| Effective rate per payment period | $i_{\text{pay}} = (1 + r/m)^{m/p} - 1$ | $r$ nominal/yr, $m$ comp./yr, $p$ pay./yr |
| Ordinary annuity PW | $P = A(P/A,i,n) = A\dfrac{1-(1+i)^{-n}}{i}$ | $P$ pesos at $t=0$, $A$ pesos/period |
| Ordinary annuity FW | $F = A(F/A,i,n) = A\dfrac{(1+i)^n-1}{i}$ | $F$ pesos at $t=n$ |
| Capital recovery | $A = P(A/P,i,n) = P\dfrac{i}{1-(1+i)^{-n}}$ | Loan amortization payment |
| Sinking fund | $A = F(A/F,i,n) = F\dfrac{i}{(1+i)^n-1}$ | Accumulation deposit |
| Factor link | $(A/P,i,n) = (A/F,i,n) + i$ | Dimensionless per period |
| Unpaid loan balance after $k$ | $B_k = A(P/A,i,n-k)$ | $n - k$ remaining payments |
| Annuity due PW / FW | $P_{\text{due}} = P_{\text{ord}}(1+i) = A[1+(P/A,i,n-1)]$; $F_{\text{due}} = F_{\text{ord}}(1+i)$ | $P$ at $t=0$, $F$ at $t=n$ |
| Deferred annuity PW | $P = A(P/A,i,n)(P/F,i,m) = A[(P/A,i,m+n)-(P/A,i,m)]$ | First payment at $t = m + 1$ |
| Arithmetic gradient PW / AW | $P = A_1(P/A,i,n) + G(P/G,i,n)$; $A_{\text{eq}} = A_1 + G(A/G,i,n)$ | $0G$ at $t=1$, $1G$ at $t=2$ |
| Geometric gradient PW | $P = A_1\dfrac{1-[(1+g)/(1+i)]^n}{i-g}$ ($i\neq g$); $P = \dfrac{nA_1}{1+i}$ ($i=g$) | $A_k = A_1(1+g)^{k-1}$ |

### Perpetuities, capitalized cost, and bonds

| Relation | Formula | Symbols and units |
|---|---|---|
| Ordinary perpetuity | $P = \dfrac{A}{i}$ | First payment at $t=1$ |
| Perpetuity due | $P = A + \dfrac{A}{i}$ | First payment at $t=0$ |
| Deferred perpetuity | $P = \dfrac{A}{i}(1+i)^{-m}$ | First payment at $t = m + 1$ |
| Periodic perpetuity | $P = \dfrac{R}{(1+i)^k - 1}$ | Payment $R$ at $t = k, 2k, \dots$ |
| Growing perpetuity | $P = \dfrac{A_1}{i - g}$ ($i > g$) | First payment $A_1$ at $t = 1$ |
| Capitalized cost | $CC = FC + \dfrac{OM}{i} + \dfrac{RC - SV}{(1+i)^k - 1}$ | $EUAC = CC \cdot i$ |
| Bond value (standard) | $P = Fr(P/A,i,n) + R(P/F,i,n)$ | $r, i, n$ per coupon period |
| Bond value (Makeham) | $P = R + (Fr - Ri)(P/A,i,n)$ | Premium if $Fr > Ri$ |
| Approximate bond yield | $i_{\text{approx}} = \dfrac{Fr + (R-P)/n}{(R+P)/2}$ | Per coupon period |
| Current yield | $i_{\text{current}} = \dfrac{Fr}{P}$ | Ignores $(R - P)$ gain/loss |
| Flat vs. quoted bond price | $\text{Flat price} = \text{Quoted price} + \text{Accrued interest}$ | Between coupon dates |
| Bond sinking fund | $D_s = R(A/F,i_s,n)$; $\text{Outlay} = Fr + D_s$; $S_k = D_s(F/A,i_s,k)$ | Fund rate $i_s$ may differ from $r$ |

---

## Appendix B. Board traps

1. **Off-by-one deferral count ($m$ vs. $t_1$).** If the first payment is at $t = 6$, the deferral count is $m = 5$, not $6$, because $(P/A,i,n)$ lands at $t = 5$.
2. **Using nominal $r/p$ when compounding and payment periods differ.** Quarterly deposits at 12 % compounded monthly use $i_q = (1.01)^3 - 1 = 3.0301\%$, not $12\%/4 = 3\%$.
3. **Confusing annuity due $F_{\text{due}}$ date.** $F_{\text{due}} = A(F/A,i,n)(1+i)$ sits at $t = n$, one period **after** the last payment at $t = n - 1$.
4. **Mixing $(A/P)$ and $(A/F)$.** Capital recovery $(A/P,i,n)$ pays off a present loan $P$; sinking fund $(A/F,i,n)$ accumulates a future target $F$. Remember $(A/P) = (A/F) + i$.
5. **Using $k$ instead of $n - k$ for remaining loan balance.** After $k$ payments on an $n$-payment loan, the balance is $A(P/A,i,n-k)$, based on the payments still unpaid.
6. **Starting an arithmetic gradient at $t = 1$ with $1G$.** Standard $(P/G,i,n)$ and $(A/G,i,n)$ assume $0G$ at $t = 1$ and $1G$ at $t = 2$, while $n$ remains the full number of periods.
7. **Applying $A_1/(i - g)$ when $g \ge i$.** A growing perpetuity converges only when $i > g$.
8. **Subtracting salvage value $SV$ from first cost $FC$ in capitalized cost.** $SV$ arrives at $t = k, 2k, \dots$, so it reduces the renewal term $(RC - SV)/[(1+i)^k - 1]$, never $FC$.
9. **Computing bond coupon $Fr$ on the redemption value $R$ or purchase price $P$.** The coupon is always fixed on the **face (par) value $F$**, even when $R = 1.10F$ or $P \neq F$.
10. **Forgetting to convert semiannual bond rates and periods.** A 10-year, 8 % semiannual bond yielding 10 % compounded semiannually has $r = 4\%$, $i = 5\%$, and $n = 20$.
11. **Current yield vs. YTM convention split.** Some older board stems asking "rate of interest of this investment" key $Fr/P$ (current yield) instead of solving the YTM equation. Check the answer choices before committing.
12. **Mixing bond coupon rate $r$ with sinking-fund rate $i_s$.** The issuer pays coupons at $r$ on face value $F$, while the sinking fund grows at its own deposit interest rate $i_s$.

---

## Appendix C. Source index

### Text sources

| Source | Pages / chapters used | Mapped sections |
|---|---|---|
| Capote & Mandawe, *Engineering Mathematics & Sciences* Ch. 12 | pp. 321-322 (annuities, perpetuities), pp. 328-329 (bonds, bond valuation, sinking fund) | Sections 1-3, 5-8 |
| Sta. Maria, *Engineering Economy* | Chapters on annuities, perpetuities, capitalized cost, and bonds (chapter-level Philippine board usage) | Sections 1-3, 5-8 |
| Blank & Tarquin, *Engineering Economy* | Ch. 2-3 (uniform & gradient series), Ch. 4 (nominal/effective mismatch), Ch. 5 (capitalized cost & bonds) | Sections 1.1, 2, 4-8 |
| Sullivan, Wicks & Koelling, *Engineering Economy* | Ch. 4 (equivalence & gradients), Ch. 5 (capitalized worth & bond valuation) | Sections 4, 6-8 |
| MESL Engineering Economics Elements Review | pp. 1, 11, 13-16, 19-21, 28-30 (annuity types, sinking fund, capitalized cost, bond types, flat/quoted price, yield) | Sections 1, 2, 5-8 |
| [[Time Value of Money, Interest and Cash Flow Equivalence]] | Sections 2, 6, 9-11 (notation, factor map, effective rates, uniform series intro) | Prerequisite across Sections 1-6 |
| [[Evaluating Engineering Alternatives]] | Section 6 (capitalized cost comparison & EUAC link) | Section 6 |
| [[Financial Accounting and Capital Financing]] | Section 5 (bond definitions, YTM convention split, sinking fund) | Sections 7-8 |

### Figure index (`.webp` in `Images/`)

| File | Section | Description and data basis |
|---|---|---|
| `e7-01-annuity-timelines.webp` | Section 1 | Cash-flow timelines comparing ordinary annuity, annuity due, and deferred annuity ($m = 3, n = 4$). Basis: Capote & Mandawe p. 321. |
| `e7-02-amortization-vs-sinking-fund.webp` | Section 2 | Left: 60-month loan amortization interest/principal split (Example 2a). Right: 16-period sinking-fund accumulation to P1.20M (Example 2b). |
| `e7-03-gradient-cash-flows.webp` | Section 4 | Left: arithmetic gradient decomposition ($A_1 = 20\text{k}, G = 4\text{k}$, Example 5a). Right: geometric gradient escalation ($g = 6\%$, Example 5b). |
| `e7-04-perpetuity-and-capitalized-cost.webp` | Section 6 | Infinite-life bridge cash-flow timeline and capitalized cost component breakdown ($i = 8\%$, $k = 15$ yr, Example 7). |
| `e7-05-bond-price-yield-and-pull-to-par.webp` | Section 7 | Left: convex bond price vs. yield curve crossing par at $i = r = 8\%$ (Example 10 bond). Right: pull-to-par trajectories at 6 %, 8 %, and 10 % yields. |
| `e7-06-bond-cash-flows-and-sinking-fund.webp` | Section 8 | Left: bondholder cash-flow diagram ($P, Fr, R$). Right: issuer sinking-fund balance growth to P2.0M at $i_s = 5\%$ (Example 11a). |
