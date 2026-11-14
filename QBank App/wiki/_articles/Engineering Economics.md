# Engineering Economics

Money has a time dimension: a peso today outranks a peso next year, because today's peso can be put to work. Engineering economics is the arithmetic of that fact — interest and the time value of money, present and future worth, annuities, depreciation, valuation, and the cost concepts by which competing designs and investments are compared. It is the course that lets an engineer answer the only question every proposal eventually faces: is it worth it?

The compound-interest table is far older than engineering — Babylonian scribes computed doubling times — but the discipline formalized with Wellington's 1887 quip that engineering is "the art of doing well with one dollar what any bungler can do with two," and the interest-factor machinery assembled in the railroad age has run unchanged since. In the licensure exam's structure the subject has its own named seat inside Mathematics, Engineering Economics and Basic Engineering Services (35%), and its problems are the most formula-predictable on the board.

The exam's habits: compound-amount and present-worth conversions, effective versus nominal rates, ordinary annuities, straight-line and sinking-fund depreciation, bond valuation, break-even points, and EOQ — nearly all solvable by one factor correctly chosen.

## Interest and the time value of money

> [!summary]
> Interest is money's rent. Simple interest charges on principal alone; compound interest charges on the growing balance; and every cash flow moves through time by one exponential factor.

### Simple and compound interest

**Simple interest** accrues on principal only:

$$I = P\,i\,n \qquad F = P(1 + in)$$

— short-term notes and the exam's warm-up. Ordinary simple interest uses a 360-day banker's year, exact uses 365, and the discount problems (interest deducted in advance, so the effective cost exceeds the stated rate) live here. **Compound interest** charges rent on the rent:

$$F = P(1 + i)^n$$

with $(1+i)^n$ the **single-payment compound-amount factor** — the atom every other factor is built from. Rates come in two dialects: **nominal** (annual rate $r$ compounded $m$ times) and **effective** (the true annual yield):

$$i_{eff} = \left(1 + \frac{r}{m}\right)^m - 1$$

— 12% compounded monthly is effectively 12.68%, and continuous compounding caps the family at $e^r - 1$. Doubling time obeys the **Rule of 72** as the mental estimate ($72/i\%$ years), with the exact $n = \dfrac{\ln 2}{\ln(1+i)}$ behind it.

> [!example] Effective rate decides the better loan
> Bank A offers 12% compounded quarterly; Bank B offers 12.2% compounded annually.
> $$i_A = \left(1 + \frac{0.12}{4}\right)^4 - 1 = 1.03^4 - 1 = 12.55\%$$
> A's nominal 12% costs more than B's stated 12.2% — nominal rates cannot be compared across compounding periods until both are made effective, which is the entire point of the concept.

### Present and future worth

Every comparison happens at one chosen date. Moving money forward multiplies by $(1+i)^n$; backward divides:

$$P = \frac{F}{(1+i)^n}$$

— **discounting**, the factor that makes distant pesos small. Alternatives are ranked by **present worth** (bring every cash flow to today and sum), **future worth**, or annual worth — the three agree when done honestly. A perpetual service (the endowment, the bridge maintained forever) capitalizes to

$$P = \frac{A}{i}$$

— **capitalized cost**, the exam's favorite infinity, extended to first cost plus perpetual maintenance for public-works items.

> [!example] Present worth of a future obligation
> A machine will need a ₱500,000 overhaul in 7 years. At 10%:
> $$P = \frac{500{,}000}{(1.10)^7} = \frac{500{,}000}{1.9487} = \text{PHP }256{,}600$$
> Set aside a quarter-million today and compound interest carries it the rest of the way — the sinking-fund idea in single-payment form.

## Annuities, depreciation and valuation

> [!summary]
> An annuity is equal payments on a schedule; depreciation is cost spread over life by an agreed rule; valuation prices bonds and assets as the present worth of what they will pay.

### Annuities

Equal payments $A$ at each period's **end** form the ordinary annuity, with the two working factors:

$$F = A\,\frac{(1+i)^n - 1}{i} \qquad P = A\,\frac{(1+i)^n - 1}{i(1+i)^n}$$

— the sinking-fund and capital-recovery relations are these inverted (solve for $A$), pricing loan amortizations, equipment funds, and installment plans alike. An annuity **due** pays at each period's start (multiply by $(1+i)$); a **deferred** annuity waits before starting (discount the whole block back); a uniform **gradient** adds a growing increment with its own factor. Loan amortization splits each payment into interest on the outstanding balance plus principal — the schedule the exam occasionally asks row by row.

### Depreciation

Depreciation allocates first cost $C$ minus salvage $S$ over life $n$ — bookkeeping, not cash. The methods:

- **straight line**: $d = \dfrac{C - S}{n}$ per year, book value marching down a ramp
- **sinking fund**: the annual deposit $d = \dfrac{(C-S)\,i}{(1+i)^n - 1}$ that compounds to the depreciable total
- **declining balance** (Matheson): a fixed *rate* $k = 1 - \sqrt[n]{S/C}$ off each year's book value — accelerated, never reaching zero without salvage
- **double declining balance**: rate $2/n$, salvage ignored until the floor
- **sum-of-years-digits**: fractions $\dfrac{n, n-1, \ldots}{\Sigma}$ front-loading the write-off

Book value at any year is first cost minus accumulated depreciation, and the methods' contrast — which writes off fastest early — is a standing conceptual item.

> [!example] Straight line versus SYD in year one
> ₱1.2 M machine, ₱200 k salvage, 5-year life. Straight line: $d = \dfrac{1{,}000{,}000}{5} = \text{PHP }200{,}000$. SYD year 1: $\dfrac{5}{15} \times 1{,}000{,}000 = \text{PHP }333{,}333$ — two-thirds more shield in the first year, which is the whole argument for accelerated methods.

### Valuation and bonds

A **bond** of face value $F$ paying periodic coupon $Fr$ and redeemed at maturity prices as the present worth of both streams:

$$P = Fr\,\frac{(1+i)^n - 1}{i(1+i)^n} + \frac{F}{(1+i)^n}$$

at the buyer's required yield $i$ — above face when the coupon beats the market, below when it trails. The same present-worth logic values leases, franchises, and mines (depletion playing depreciation for wasting assets), and defines the vocabulary set: par, premium, discount, yield.

## Costs and decisions

> [!summary]
> Costs split into fixed and variable; break-even finds where revenue catches them; EOQ balances ordering against holding; and rate of return referees alternatives.

**Cost anatomy**: fixed costs stand regardless of output (rent, depreciation, salaries); variable costs ride each unit (materials, direct labor); the sum crosses revenue at the **break-even point**:

$$Q_{BE} = \frac{FC}{p - v}$$

— units where profit begins, with $p - v$ the unit contribution margin. Related vocabulary the exam defines: marginal and incremental cost, sunk cost (spent, irrelevant to decisions — the concept question), opportunity cost, first cost versus operation and maintenance.

**Inventory** balances two opposing bills — ordering (per order) and holding (per unit-year) — at the **economic order quantity**:

$$EOQ = \sqrt{\frac{2\,D\,C_o}{C_h}}$$

for demand $D$ per year; total cost at the optimum splits evenly between the two, the signature worth remembering.

**Alternatives** are compared by present or annual worth at the **minimum attractive rate of return (MARR)**, or by the **rate of return** itself — the $i$ that zeroes the net present worth — with incremental analysis deciding between mutually exclusive options and payback period as the crude but asked-about screen. Benefit-cost ratios ($B/C \geq 1$ to justify) carry the public-project version of the same verdict.

> [!example] Break-even for a job shop
> Fixed costs ₱480,000 per year; each unit sells at ₱150 and costs ₱90 to make.
> $$Q_{BE} = \frac{480{,}000}{150 - 90} = 8{,}000\ \text{units}$$
> Below 8,000 the shop bleeds; above, each unit clears ₱60 toward profit — and the exam's variants merely move one of the three numbers.

> [!warning] The calendar inside the factor
> Every factor's $i$ and $n$ must share a period: monthly compounding with years in the exponent is the subject's cardinal sin. Convert first — monthly rate with months, or effective annual rate with years — and the factor arithmetic cannot betray the setup. The distractors are computed from the mismatched pairs.

> [!tip] Cash-flow diagrams before formulas
> Arrows up for receipts, down for payments, on a timeline of periods: thirty seconds of diagram converts word problems into factor selections mechanically — which sums are single payments, which are annuities, where the valuation date sits. The habit is the difference between recognizing a deferred annuity and mispricing it.

## Further study

Books, in the order a reviewer would reach for them:

- **Sta. Maria, *Engineering Economy*** — the local standard; the board's phrasing and factor notation come from it.
- **Blank and Tarquin, *Engineering Economy*** — the international standard with the fullest factor tables.
- **Sullivan, *Engineering Economy*** — the alternative classroom text.
- **Tiong and Rojas / Capote and Mandawe reviewers** — economy items drilled in exam rhythm.

Video, for topics that resist reading:

- **Engineering Economics playlists (Ronald Moy, Joshua Emmanuel)** — factor-by-factor worked problems.
- **The Organic Chemistry Tutor** — compound interest and annuity fundamentals.
- **Khan Academy finance** — time-value intuition from the investor's side.
- **MELE review channels** — economy solved the board's way, factor tables in hand.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
