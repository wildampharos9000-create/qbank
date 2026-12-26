---
type: drill-set
generated: drill_to_md
drill: econ-depreciation-depletion-and-taxes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Depreciation, Depletion and Taxes"
companion: "[[Depreciation, Depletion and Taxes - Reviewer]]"
tags:
  - drill
---
# Depreciation, Depletion and Taxes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Depreciation, Depletion and Taxes - Reviewer]].

## Formulas from memory

> [!question]- DDTF1. Book value $C_n$ and annual depreciation charge $d_n$ in terms of accumulated depreciation $D_n$
> $$C_n = C_0 - D_n \qquad d_n = D_n - D_{n-1} = C_{n-1} - C_n$$ where $C_0$ is first cost (including freight and installation) and $D_n$ is accumulated depreciation after $n$ years.

> [!question]- DDTF2. Straight-line (SL) annual charge $d$, accumulated depreciation $D_n$, book value $C_n$, and rate on first cost
> $$d = \frac{C_0 - C_L}{L} \qquad D_n = n d \qquad C_n = C_0 - n d \qquad \text{rate} = \frac{d}{C_0}$$

> [!question]- DDTF3. Sinking-fund (SF) annual deposit $d$, accumulated depreciation $D_n$, and year-$n$ charge $d_n$
> $$d = (C_0 - C_L)\frac{i}{(1+i)^L - 1} \qquad D_n = d\frac{(1+i)^n - 1}{i} \qquad d_n = d(1+i)^{n-1}$$

> [!question]- DDTF4. Declining-balance (Matheson) rate $k$ from salvage value, year-$n$ charge $d_n$, and book value $C_n$
> $$k = 1 - \left(\frac{C_L}{C_0}\right)^{1/L} \qquad d_n = k C_0 (1 - k)^{n-1} \qquad C_n = C_0 (1 - k)^n = C_0 \left(\frac{C_L}{C_0}\right)^{n/L}$$ requires $C_L > 0$.

> [!question]- DDTF5. Double-declining-balance (DDB) rate $k$, year-$n$ charge $d_n$, book value $C_n$, and switch-to-SL test
> $$k = \frac{2}{L} \qquad d_n = \frac{2 C_0}{L}\left(1 - \frac{2}{L}\right)^{n-1} \qquad C_n = C_0\left(1 - \frac{2}{L}\right)^n$$ Switch to straight line when $\frac{C_{n-1} - C_L}{L - n + 1} \ge \frac{2}{L} C_{n-1}$, subject to $C_n \ge C_L$.

> [!question]- DDTF6. Sum-of-the-years'-digits (SYD) digit sum $s$, year-$n$ charge $d_n$, and accumulated depreciation $D_n$
> $$s = \frac{L(L+1)}{2} \qquad d_n = \frac{L - n + 1}{s}(C_0 - C_L) \qquad D_n = \frac{n(2L - n + 1)}{L(L+1)}(C_0 - C_L)$$

> [!question]- DDTF7. Service-output and working-hours depreciation charges $d_n$
> $$d_n = \frac{Q_n}{T}(C_0 - C_L) \quad \text{(units of output)} \qquad d_n = \frac{H_n}{H}(C_0 - C_L) \quad \text{(working hours)}$$ where $Q_n$ ($H_n$) is the year-$n$ output (hours) and $T$ ($H$) is the expected lifetime total.

> [!question]- DDTF8. MACRS depreciation charge $d_j$ and book value $C_j$ (plus 5-year class half-year rates)
> $$d_j = r_j C_0 \qquad C_j = C_0\left(1 - \sum_{m=1}^{j} r_m\right)$$ Salvage value is ignored. The 5-year class rates (%) over 6 tax years are $20,\ 32,\ 19.2,\ 11.52,\ 11.52,\ 5.76$.

> [!question]- DDTF9. Cost depletion and percentage depletion formulas
> $$\text{Cost depletion} = \frac{\text{basis}}{\text{estimated recoverable units}} \times \text{units produced}$$ $$\text{Percentage depletion} = \min\left(\text{rate} \cdot GI,\ 0.50\,TI_{\text{before depletion}}\right)$$ Deduct the larger of cost and allowed percentage depletion.

> [!question]- DDTF10. Before-tax cash flow (BTCF), taxable income (TI), tax, and after-tax cash flow (ATCF)
> $$\text{BTCF} = GI - E \qquad TI = GI - E - D \qquad \text{Tax} = t(TI)$$ $$\text{ATCF} = \text{BTCF} - \text{Tax} = (1 - t)\,\text{BTCF} + t D$$

> [!question]- DDTF11. Annual depreciation tax shield and its present worth for straight-line depreciation over $L$ years (zero salvage)
> $$\text{Tax shield}_j = t\,d_j \qquad PW_{\text{shield, SL}} = t\frac{C_0}{L}(P/A, i, L) = t\frac{C_0}{L}\frac{1 - (1+i)^{-L}}{i}$$

> [!question]- DDTF12. Effective combined income tax rate $t_e$ (when lower-level tax $t_s$ is deductible from higher-level tax $t_f$) and disposal tax effect
> $$t_e = t_s + (1 - t_s) t_f$$ On disposal at $SP$: tax effect is $t(SP - BV)$ when $SP \le C_0$ (negative for a loss), and $t(C_0 - BV) + t_g(SP - C_0)$ when $SP > C_0$.


## Problems with fresh numbers

### DDTP1

An industrial pump has a purchase price of P760,000, plus P70,000 for freight and installation. Its useful life is 12 years and its salvage value is 12% of the first cost. Depreciation is by the straight-line method.

> [!question]- Part 1. Find the annual depreciation charge $d$ (in P) and the depreciation rate on first cost (in %).
> **Hint**
>
> Include freight and installation in $C_0$, then use $d = (C_0 - C_L)/L$ and $\text{rate} = d/C_0$.
>
> **Work**
>
> $C_0 = 760,000 + 70,000 = \text{P}830,000$; $C_L = (12/100)(830,000) = \text{P}99,600.00$. $d = (830,000 - 99,600.00)/12 = \text{P}60,866.67$; rate $= 60,866.67/830,000 = 7.33\%$.
>
> **Answer:** $d = 60,866.67$ P/yr; $Rate = 7.333$ %

> [!question]- Part 2. Find the book value $C_n$ after 6 years and the loss if the pump is sold at that time for P394,800.
> **Hint**
>
> $C_n = C_0 - n d$, and $\text{Loss} = C_n - SP$.
>
> **Work**
>
> $D_{ 6 } = 6(60,866.67) = \text{P}365,200.00$; $C_{ 6 } = 830,000 - 365,200.00 = \text{P}464,800.00$; $\text{Loss} = 464,800.00 - 394,800 = \text{P}70,000.00$.
>
> **Answer:** $C_n = 464,800.00$ P; $Loss = 70,000.00$ P

### DDTP2

A machine costs P425,000, has a useful life of 15 years, and has a salvage value of 8% of first cost. Money earns 10% per year under the sinking-fund depreciation method.

> [!question]- Part 1. Find the uniform annual sinking-fund deposit $d$ and the depreciation charge $d_n$ in year 6 (both in P).
> **Hint**
>
> Use $d = (C_0 - C_L)(A/F,i,L)$ and $d_n = d(1+i)^{n-1}$.
>
> **Work**
>
> $C_L = \text{P}34,000.00$, $(A/F,10\%,15) = 0.031474$, so $d = (425,000 - 34,000.00)(0.031474) = \text{P}12,306.25$. Year-6 charge: $d_{ 6 } = 12,306.25(1+0.10)^{ 6-1} = \text{P}19,819.33$.
>
> **Answer:** $d = 12,306.25$ P/yr; $d_n = 19,819.33$ P

> [!question]- Part 2. Find the accumulated depreciation $D_n$ and the no-gain, no-loss selling price $C_n$ after 6 years (in P).
> **Hint**
>
> $D_n = d(F/A,i,n)$ and $SP = C_n = C_0 - D_n$.
>
> **Work**
>
> $(F/A,10\%,6) = 7.715610$, so $D_{ 6 } = 12,306.25(7.715610) = \text{P}94,950.20$ and $C_{ 6 } = 425,000 - 94,950.20 = \text{P}330,049.80$.
>
> **Answer:** $D_n = 94,950.20$ P; $C_n = 330,049.80$ P

### DDTP3

A manufacturing machine costs P390,000, has a useful life of 9 years, and has a salvage value of 8% of first cost. Depreciate it using the declining-balance (Matheson) method.

> [!question]- Part 1. Find the constant depreciation rate $k$ (in %).
> **Hint**
>
> $k = 1 - (C_L / C_0)^{1/L}$.
>
> **Work**
>
> $C_L = \text{P}31,200.00$, so $k = 1 - (31,200.00/390,000)^{1/9 } = 0.244697 = 24.47\%$.
>
> **Answer:** $k = 24.47$ %

> [!question]- Part 2. Find the depreciation charge $d_n$ in year 5 and the book value $C_n$ after 5 years (in P).
> **Hint**
>
> Use exponent $n-1$ for $d_n = k C_0 (1-k)^{n-1}$ and exponent $n$ for $C_n = C_0 (1-k)^n$.
>
> **Work**
>
> $d_{ 5 } = (0.244697)(390,000)(1 - 0.244697)^{ 5-1} = \text{P}31,058.32$; $C_{ 5 } = 390,000(1 - 0.244697)^{ 5 } = \text{P}95,867.22$.
>
> **Answer:** $d_n = 31,058.32$ P; $C_n = 95,867.22$ P

### DDTP4

A compressor unit costs P650,000, has a useful life of 10 years, and has a salvage value of 5% of first cost. Compare double-declining-balance (DDB) and sum-of-the-years'-digits (SYD) at year 3.

> [!question]- Part 1. Under DDB (without switching), find the year-3 charge $d_n$ and book value $C_n$ (in P).
> **Hint**
>
> DDB uses $k = 2/L$ directly on $C_0$, ignoring salvage in the rate.
>
> **Work**
>
> $k = 2/10 = 0.2000$; $d_{ 3 } = (0.2000)(650,000)(1 - 0.2000)^{ 3-1} = \text{P}83,200.00$; $C_{ 3 } = 650,000(1 - 0.2000)^{ 3 } = \text{P}332,800.00$.
>
> **Answer:** $d_n (DDB) = 83,200.00$ P; $C_n (DDB) = 332,800.00$ P

> [!question]- Part 2. Under SYD, find the year-3 charge $d_n$ and book value $C_n$ after 3 years (in P).
> **Hint**
>
> Digit sum $s = L(L+1)/2$, reversed digit is $L - n + 1$, and $D_n = \frac{n(2L-n+1)}{L(L+1)}(C_0 - C_L)$.
>
> **Work**
>
> $s = 55$, $C_0 - C_L = \text{P}650,000 - \text{P}32,500.00$; $d_{ 3 } = \frac{ 10-3+1}{ 55 }(650,000 - 32,500.00) = \text{P}89,818.18$; $D_{ 3 } = \text{P}303,136.36$, so $C_{ 3 } = \text{P}346,863.64$.
>
> **Answer:** $d_n (SYD) = 89,818.18$ P; $C_n (SYD) = 346,863.64$ P

### DDTP5

An aggregate mixing plant costs P4,000,000, has a scrap value of P300,000, and is expected to process 1,000,000 $\text{m}^3$ over its service life. During its first year, it processes 50,000 $\text{m}^3$.

> [!question]- Part 1. Find the depreciation per cubic meter (in P/$\text{m}^3$).
> **Hint**
>
> Unit rate $= (C_0 - C_L)/T$.
>
> **Work**
>
> $\text{Rate} = (4,000,000 - 300,000)/1,000,000 = \text{P}3.70/\text{m}^3$.
>
> **Answer:** $Unit rate = 3.700$ P/m^3

> [!question]- Part 2. Find the first-year depreciation charge $d_1$ and the book value $C_1$ at the end of year 1 (in P).
> **Hint**
>
> $d_1 = (\text{unit rate}) Q_1$ and $C_1 = C_0 - d_1$.
>
> **Work**
>
> $d_1 = 3.70(50,000) = \text{P}185,000.00$; $C_1 = 4,000,000 - 185,000.00 = \text{P}3,815,000.00$.
>
> **Answer:** $d_1 = 185,000.00$ P; $C_1 = 3,815,000.00$ P

### DDTP6

A firm buys equipment for P950,000 with an estimated market salvage value of P80,000. Under 5-year-class MACRS, the half-year rates are 20%, 32%, 19.2%, 11.52%, 11.52%, and 5.76%.

> [!question]- Part 1. Under 5-year-class MACRS, find the year-2 depreciation charge $d_2$ and the book value $C_3$ after year 3 (in P).
> **Hint**
>
> MACRS ignores salvage value: $d_2 = 0.32 C_0$ and $C_3 = C_0(1 - 0.20 - 0.32 - 0.192)$.
>
> **Work**
>
> $d_2 = 0.32(950,000) = \text{P}304,000.00$; $C_3 = 950,000(1 - 0.712) = 950,000(0.288) = \text{P}273,600.00$.
>
> **Answer:** $d_2 (MACRS) = 304,000.00$ P; $C_3 (MACRS) = 273,600.00$ P

> [!question]- Part 2. If instead the equipment is depreciated by straight line over 15 years to zero salvage, with a 25% tax rate and 12% interest rate, find the present worth of the depreciation tax shield (in P).
> **Hint**
>
> $PW_{\text{shield} } = t (C_0 / L)(P/A, i, L)$.
>
> **Work**
>
> $d = 950,000/15 = \text{P}63,333.33$; annual shield $= (0.25)(63,333.33) = \text{P}15,833.33$; $(P/A,12\%,15) = 6.810864$, so $PW = \text{P}107,838.69$.
>
> **Answer:** $PW_shield = 107,838.69$ P

### DDTP7

A quarry has an acquisition and development basis of P65 million and an estimated recoverable reserve of 5 million tonnes. In one year, 340,000 tonnes are extracted and sold at P170 per tonne. The percentage-depletion rate is 10% and taxable income before depletion is P7 million.

> [!question]- Part 1. Find the cost depletion charge for the year (in P).
> **Hint**
>
> Cost depletion $= (\text{basis}/\text{reserve}) \times \text{output}$.
>
> **Work**
>
> Unit rate $= 65,000,000/5,000,000 = \text{P}13.00/\text{tonne}$; cost depletion $= 13.00(340,000) = \text{P}4,420,000.00$.
>
> **Answer:** $Cost depletion = 4,420,000.00$ P

> [!question]- Part 2. Find the allowed percentage depletion (after the 50% taxable-income cap) and the final depletion deduction taken (in P).
> **Hint**
>
> Compare $r \cdot GI$ with $0.50 \cdot TI$, take the smaller for percentage depletion, then deduct the larger of cost and percentage depletion.
>
> **Work**
>
> $GI = 170(340,000) = \text{P}57,800,000$; $10\%(GI) = \text{P}5,780,000.00$ vs cap $0.50(7\times 10^6) = \text{P}3,500,000.00$, giving percentage depletion $\text{P}3,500,000.00$. Final deduction $= \max(\text{P}4,420,000.00,\ \text{P}3,500,000.00) = \text{P}4,420,000.00$.
>
> **Answer:** $Allowed pct depletion = 3,500,000.00$ P; $Final deduction = 4,420,000.00$ P

### DDTP8

A firm operates at a 25% ordinary income tax rate (any negative taxable income creates an immediate tax saving).

> [!question]- Part 1. In one operating year, a machine generates gross income of P650,000, cash operating expenses of P175,000, and a depreciation charge of P520,000. Find the taxable income $TI$ and after-tax cash flow $\text{ATCF}$ (in P; use a minus sign if negative).
> **Hint**
>
> $\text{BTCF} = GI - E$, $TI = \text{BTCF} - D$, $\text{Tax} = t \cdot TI$, and $\text{ATCF} = \text{BTCF} - \text{Tax}$.
>
> **Work**
>
> $\text{BTCF} = 650,000 - 175,000 = \text{P}475,000$; $TI = 475,000 - 520,000 = \text{P}-45,000$; $\text{Tax} = (0.25)(-45,000) = \text{P}-11,250.00$; $\text{ATCF} = 475,000 - (-11,250.00) = \text{P}486,250.00$.
>
> **Answer:** $TI = -45,000.00$ P; $ATCF = 486,250.00$ P

> [!question]- Part 2. Separately, a machine costing P900,000 is depreciated by straight line over 10 years to zero salvage and sold after 6 years for P300,000. Find the tax on disposal (negative for a tax saving) and the after-tax sale proceeds (in P).
> **Hint**
>
> Find $BV = C_0(1 - n/L)$. Since $SP \le C_0$, disposal tax is $t(SP - BV)$ and after-tax proceeds are $SP - t(SP - BV)$.
>
> **Work**
>
> $BV = 900,000(1 - 6/10) = \text{P}360,000.00$; disposal tax $= (0.25)(300,000 - 360,000.00) = \text{P}-15,000.00$; after-tax proceeds $= 300,000 - (-15,000.00) = \text{P}315,000.00$.
>
> **Answer:** $Disposal tax = -15,000.00$ P; $After-tax proceeds = 315,000.00$ P


## Terms

> [!question]- DDTT1. First cost (original cost or basis, $C_0$)
> Everything paid to put an asset into service: the purchase price plus freight, installation, taxes, and other charges needed to make it ready for use.

> [!question]- DDTT2. Salvage value (scrap value, $C_L$)
> The estimated amount an asset will bring when retired at the end of its useful life, net of removal costs.

> [!question]- DDTT3. Book value ($C_n$) vs. market value
> Book value is the accounting figure $C_0 - D_n$ produced by a chosen depreciation formula; market value is what a buyer will actually pay today. They agree only by accident.

> [!question]- DDTT4. Physical depreciation vs. functional depreciation (obsolescence)
> Physical depreciation is loss of service ability from wear, corrosion, and age; functional depreciation (obsolescence) is loss of value because demand changes or a superior machine exists.

> [!question]- DDTT5. Depreciation recovery
> The present worth of all depreciation charges over the economic life of an asset. Front-loaded methods yield higher depreciation recovery.

> [!question]- DDTT6. MACRS half-year convention
> A tax rule treating every asset as placed in service at the midpoint of its first tax year, taking half a year of depreciation in year 1 and the remaining half year in year $N+1$.

> [!question]- DDTT7. Cost depletion
> Natural-resource exhaustion allowance calculated by spreading the property basis over estimated recoverable units and multiplying by units extracted in the year; cumulative deductions stop at the basis.

> [!question]- DDTT8. Percentage depletion
> A US tax rule allowing a fixed percentage of gross income from a natural resource (capped at $50\%$ of taxable income before depletion), which ignores basis and can exceed original cost.

> [!question]- DDTT9. Depreciation tax shield
> The annual reduction in income tax caused by deducting non-cash depreciation, equal to $t\,d_j$ in year $j$.

> [!question]- DDTT10. Depreciation recapture vs. capital gain
> When a depreciable asset is sold for $SP > BV$, the portion up to original cost ($\min(SP, C_0) - BV$) is depreciation recapture taxed as ordinary income; only the excess above original cost ($SP - C_0$, when $SP > C_0$) is a capital gain.


## Theory check

> [!question]- DDTC1. Does recording depreciation represent a cash outflow, and why does it still affect after-tax cash flow?
> No cash leaves the firm when depreciation is recorded; it is a non-cash bookkeeping charge. It affects after-tax cash flow only because it is deducted from taxable income, reducing taxes paid by $t\,d_j$.

> [!question]- DDTC2. Why can the Matheson declining-balance method never be used with a zero salvage value?
> In $k = 1 - (C_L/C_0)^{1/L}$, setting $C_L = 0$ gives $k = 1$, which writes off the entire first cost in year 1. Geometric decay approaches zero asymptotically, so a positive salvage value is required to fix $k$.

> [!question]- DDTC3. How does double declining balance (DDB) treat salvage value compared to Matheson declining balance?
> DDB fixes the rate at $k = 2/L$ without using salvage value in the formula, applying salvage only as a book-value floor (and optionally switching to straight line). Matheson computes $k$ directly from $C_L$.

> [!question]- DDTC4. How do early book values rank across sinking fund, straight line, SYD, Matheson DB, and DDB for the same asset?
> In early years, book values rank $\text{SF} > \text{SL} > \text{SYD} > \text{DB} > \text{DDB}$. Sinking fund is the only method whose book value stays above straight line and whose depreciation recovery PW is below straight line.

> [!question]- DDTC5. Why does an accelerated depreciation schedule (such as MACRS or DDB) give a higher after-tax PW than straight line even when total depreciation is identical?
> Because of the time value of money: larger early depreciation charges create larger early tax shields, deferring tax payments to later years and increasing the present worth of tax savings.

> [!question]- DDTC6. In MACRS, what happens to an asset's stated salvage value and how many tax years does a 5-year property class span?
> MACRS ignores salvage value completely and recovers $100\%$ of the basis. Because of the half-year convention, a 5-year class spans $N+1 = 6$ tax years.

> [!question]- DDTC7. Why is the after-tax rate of return higher than $(1 - t)$ times the before-tax rate of return?
> Because the depreciation tax shield returns part of the initial investment through reduced taxes over the asset's life; multiplying by $(1 - t)$ would be exact only if there were no depreciation deduction.

> [!question]- DDTC8. When a firm replaces an aging machine under inflation, what target amount must a replacement sinking fund accumulate?
> It must accumulate the future purchase price of the new machine minus the salvage value of the old machine (using the fund's interest rate $i$ in $(A/F,i,n)$, not the inflation rate $f$).
