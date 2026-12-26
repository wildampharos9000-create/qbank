---
type: drill-set
generated: drill_to_md
drill: ppe-power-plant-economics
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "Agulan Lesson 10 Power Plant Economics"
companion: "[[Power Plant Economics]]"
tags:
  - drill
---
# Power Plant Economics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Power Plant Economics]].

## Formulas from memory

> [!question]- PPEF1. Unit cost of electrical energy per net kWh
> $\text{Cost/kWh} = \dfrac{\text{Annual fixed charges} + \text{Annual operating costs}}{E_n}$, where $E_n = E_g(1 - f_{\text{aux}})$

> [!question]- PPEF2. Annual fuel cost from gross energy, heat rate and fuel price
> $\text{Fuel cost} = E_g \times (\text{Heat rate}) \times (\text{Fuel price per unit heat})$

> [!question]- PPEF3. Simple payback period
> $n_{\text{simple}} = \dfrac{\text{First cost}}{\text{Annual net savings}}$

> [!question]- PPEF4. Straight-line annual depreciation and book value at age m
> $D = \dfrac{P - S}{n}$, $\quad \text{BV}_m = P - mD$

> [!question]- PPEF5. Diminishing value (declining balance) rate x and book value at age m
> $x = 1 - \left(\dfrac{S}{P}\right)^{1/n}$, $\quad \text{BV}_m = P(1 - x)^m = P\left(\dfrac{S}{P}\right)^{m/n}$ (requires $S > 0$)

> [!question]- PPEF6. Sinking fund annual deposit A and book value at age m
> $A = \dfrac{(P - S)\,r}{(1 + r)^n - 1}$, $\quad \text{Fund}_m = A\,\dfrac{(1 + r)^m - 1}{r}$, $\quad \text{BV}_m = P - \text{Fund}_m$

> [!question]- PPEF7. Compound amount and present worth factors
> $F = P(1 + r)^n$ and $P = F(1 + r)^{-n}$

> [!question]- PPEF8. Capital recovery factor (U from P)
> $U = P\,\dfrac{r}{1 - (1 + r)^{-n}} = P\,\dfrac{r(1 + r)^n}{(1 + r)^n - 1}$

> [!question]- PPEF9. Series present worth factor (P from U)
> $P = U\,\dfrac{1 - (1 + r)^{-n}}{r}$

> [!question]- PPEF10. Series compound amount factor (F from U)
> $F = U\,\dfrac{(1 + r)^n - 1}{r}$

> [!question]- PPEF11. Approximate annual capital cost (straight-line depreciation plus average interest)
> $\dfrac{P}{n} + \dfrac{r}{2}\left(\dfrac{n + 1}{n}\right)P$

> [!question]- PPEF12. Relationship between levelized annual cost (LAC) and net present value (NPV)
> $\text{LAC} = \text{NPV} \times \text{CRF}(r, n)$


## Problems with fresh numbers

### PPE1

A utility system has 800000 kW installed capacity at $108/kW, investment charges 0.125 per year, capacity factor 0.55, gross heat rate 16200 Btu/kWh, coal at $0.33 per 10^6 Btu, maintenance $0.05 per 10^6 Btu, auxiliary power fraction 0.07, and one employee per 1800 kW at $3900/yr.

> [!question]- Part 1. Find the net annual energy sent out (in 10^9 kWh).
> **Hint**
>
> $E_g = (\text{capacity})(\text{CF})(8760)$, then $E_n = E_g(1 - f_{\text{aux}})$
>
> **Work**
>
> $E_g = (800000)(0.55)(8760) = 3,854,400,000$ kWh; $E_n = E_g(1 - 0.07) = 3,584,592,000$ kWh
>
> **Answer:** $E_n = 3.5846$ GWh x 10^3 (10^9 kWh)

> [!question]- Part 2. Find the cost of electrical energy in cents per net kWh.
> **Hint**
>
> Sum investment, fuel, maintenance and labor costs, then divide by $E_n$
>
> **Work**
>
> Total cost $= 36,261,020$ USD; unit cost $= 36,261,020/3,584,592,000 = 0.0101$ USD/kWh $= 1.01$ cents/kWh
>
> **Answer:** $Cost = 1.012$ cents/kWh

### PPE2

Power station equipment costs PHP 10619544 and has a salvage value of PHP 400000 at the end of 20 years. Compound interest is 0.05 (decimal).

> [!question]- Part 1. Find the book value after 15 years by the straight-line method.
> **Hint**
>
> $D = (P - S)/n$, $\text{BV}_m = P - mD$
>
> **Work**
>
> $D = (10619544 - 400000)/20 = 510,977.20$ PHP/yr; $\text{BV}_15 = 2,954,886$ PHP
>
> **Answer:** $BV_SL = 2,954,886$ PHP

> [!question]- Part 2. Find the book value after 15 years by the diminishing value method.
> **Hint**
>
> $x = 1 - (S/P)^{1/n}$, $\text{BV}_m = P(1 - x)^m$
>
> **Work**
>
> $x = 0.15121$; $\text{BV}_15 = 10619544(1 - 0.15121)^15 = 907,970$ PHP
>
> **Answer:** $BV_DV = 907,970$ PHP

> [!question]- Part 3. Find the book value after 15 years by the sinking fund method.
> **Hint**
>
> Compute deposit $A$ over full life $n$, accumulate to year $m$, then subtract from $P$
>
> **Work**
>
> $A = 309,065.45$ PHP/yr; $\text{Fund}_15 = 6,669,188$ PHP; $\text{BV}_15 = 3,950,356$ PHP
>
> **Answer:** $BV_SF = 3,950,356$ PHP

### PPE3

Company A installs a wind turbine for $25000 saving $3000/yr for 12 years with salvage value $1500. Company B invests $25000 in a savings account at interest rate 0.06 (decimal).

> [!question]- Part 1. Find the simple payback period of the wind turbine.
> **Hint**
>
> First cost divided by annual savings
>
> **Work**
>
> $n_{\text{simple}} = 25000/3000 = 8.33$ yr
>
> **Answer:** $Simple payback = 8.333$ yr

> [!question]- Part 2. Find how much more money Company A has than Company B after 12 years.
> **Hint**
>
> $F_A = U[(1+r)^n - 1]/r + S$, $F_B = P(1+r)^n$
>
> **Work**
>
> $F_A = 52,109.82$ USD, $F_B = 50,304.91$ USD; difference $= 1,804.91$ USD
>
> **Answer:** $Difference = 1,804.91$ USD

### PPE4

A 60 kW motor with efficiency 0.91 costs $11000 and runs 6000 h/yr at load factor 0.7 for 12 years (no salvage). Electricity costs $0.12/kWh, O&M is $600/yr, and interest is 0.08 (decimal).

> [!question]- Part 1. Find the annual electricity cost.
> **Hint**
>
> $E_{\text{elec}} = (P_{\text{out}})(\text{LF})(\text{hrs})/\eta$
>
> **Work**
>
> $E_{\text{elec}} = 276,923.1$ kWh/yr; cost $= 33,230.77$ USD/yr
>
> **Answer:** $Annual electricity = 33,230.77$ USD/yr

> [!question]- Part 2. Find the net present value (NPV) of total lifetime cost.
> **Hint**
>
> $\text{NPV} = P_0 + (\text{O\&M} + C_{\text{elec}})(P/A, r, n)$
>
> **Work**
>
> $(P/A, r, n) = 7.53608$; $\text{NPV} = 11000 + (600 + 33,230.77)(7.53608) = 265,951.32$ USD
>
> **Answer:** $NPV = 265,951.32$ USD

> [!question]- Part 3. Find the levelized annual cost (LAC).
> **Hint**
>
> $\text{LAC} = \text{NPV} \times \text{CRF}(r, n)$
>
> **Work**
>
> $\text{LAC} = 265,951.32/7.53608 = 35,290.41$ USD/yr
>
> **Answer:** $LAC = 35,290.41$ USD/yr

### PPE5

Motor A costs $600 and uses 142592 kWh/yr; Motor B costs $550 and uses 142828 kWh/yr. Service life is 8 years (no salvage) at interest rate 0.1 (decimal).

> [!question]- Part 1. Find the annual capital cost of Motor A using CRF.
> **Hint**
>
> $U_A = P_A \times r/[1 - (1+r)^{-n}]$
>
> **Work**
>
> $\text{CRF} = 0.18744$; $U_A = (600)(0.18744) = 112.47$ USD/yr
>
> **Answer:** $U_A = 112.47$ USD/yr

> [!question]- Part 2. Find the break-even energy rate in cents per kWh.
> **Hint**
>
> Set $U_A + E_A c = U_B + E_B c$ and solve for $c$
>
> **Work**
>
> $c = (112.47 - 103.09)/(142828 - 142592) = 0.0397$ USD/kWh $= 3.97$ cents/kWh
>
> **Answer:** $Break-even rate = 3.971$ cents/kWh

### PPE6

A power station costs PHP 4000000000 to build, with annual fixed charges 0.12 (decimal) of capital, maximum demand 50000 kW, annual load factor 0.55, heat rate 10000 kJ/kWh, and fuel price PHP 450 per GJ.

> [!question]- Part 1. Find the fixed cost per kWh.
> **Hint**
>
> $E = (\text{LF})(\text{MD})(8760)$, then divide annual fixed charges by $E$
>
> **Work**
>
> $F = 480,000,000$ PHP/yr; $E = 240,900,000$ kWh; $F/E = 1.99$ PHP/kWh
>
> **Answer:** $Fixed cost = 1.993$ PHP/kWh

> [!question]- Part 2. Find the total generating cost per kWh (fixed plus fuel).
> **Hint**
>
> Fuel cost/kWh $= (\text{HR})(\text{price per GJ}) \times 10^{-6}$
>
> **Work**
>
> Fuel $= 4.50$ PHP/kWh; total $= 1.99 + 4.50 = 6.49$ PHP/kWh
>
> **Answer:** $Total cost = 6.493$ PHP/kWh


## Terms

> [!question]- PPET1. Fixed cost of a power plant
> Interest on capital, depreciation, taxes, insurance and management cost; depends on installed kW capacity and is incurred whether or not the plant runs.

> [!question]- PPET2. Operating (running) cost of a power plant
> Fuel, labor, maintenance and repairs, stores, supervision and operating taxes; depends on the kWh energy generated.

> [!question]- PPET3. Interest during construction
> Overhead financing charge paid on borrowed capital while the power plant is being erected and not yet earning revenue; part of initial cost.

> [!question]- PPET4. Amortization
> Periodic repayment of borrowed principal as a uniform annual expense.

> [!question]- PPET5. Depreciation (two causes)
> Decrease in equipment value caused by physical deterioration (wear, corrosion, weathering) and functional obsolescence (better, cheaper designs).

> [!question]- PPET6. Net present value (NPV) method
> Brings all lifetime cash flows of competing options back to time zero; requires equal lifetimes (or a common study period).

> [!question]- PPET7. Levelized annual cost (EUAC) method
> Expresses total lifetime cost as equal annual payments using CRF; compares options with unequal lifetimes directly.

> [!question]- PPET8. Cogeneration (CHP)
> Simultaneous production of electricity and useful heat from a single fuel source, reaching roughly 90 % energy utilization.

> [!question]- PPET9. Trigeneration (CCHP)
> Combined cooling, heat and power: adds cooling to cogeneration, typically using an absorption chiller driven by recovered waste heat.

> [!question]- PPET10. ISO 50001
> International standard for Energy Management Systems (EnMS) using a Plan-Do-Check-Act cycle for continual improvement of energy performance.


## Theory check

> [!question]- PPEQ1. Why does raising the load factor lower the cost per kWh when fuel per kWh is unchanged?
> Annual fixed charges are constant, so dividing them by more annual kWh reduces fixed cost per kWh while running cost per kWh stays nearly constant.

> [!question]- PPEQ2. Which plant type has the highest fixed-charge share, and which has the highest fuel cost?
> Hydroelectric plants have the highest fixed-charge share (70 to 80 %) with zero fuel cost; diesel plants have the highest fuel cost.

> [!question]- PPEQ3. Typical cost breakdown of a steam power plant
> Fixed charges 50 to 60 %, fuel 30 to 40 %, operation and maintenance 5 to 10 %.

> [!question]- PPEQ4. Rank mid-life book values from lowest to highest across the three depreciation methods
> Diminishing value < straight line < sinking fund (all three meet at salvage value S at year n).

> [!question]- PPEQ5. Why does the diminishing value method fail when salvage value is zero?
> Because x = 1 - (S/P)^(1/n) becomes 1 when S = 0, writing off 100 % in year 1.

> [!question]- PPEQ6. Which life goes into the sinking fund deposit A when book value at year m < n is asked?
> Always the full useful life n; using m in A forces the fund to equal P - S early and makes BV_m equal to S.

> [!question]- PPEQ7. Why is total annual cost versus investment in efficiency U-shaped?
> Higher efficiency raises capital/fixed cost while lowering fuel/operating cost; their sum reaches a minimum at the optimum investment.
