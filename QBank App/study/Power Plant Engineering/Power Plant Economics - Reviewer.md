---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Plant load, capacity & economics"
board-subject: PIPE
drill: ppe-power-plant-economics
tags:
  - power-plant-engineering
  - power-plant-economics
  - reviewer
---

# Power Plant Economics - Reviewer

> [!abstract] What this lesson asks for
> - Separate fixed costs (kW installed) from operating costs (kWh generated), know plant cost shares, and list ways to lower unit cost.
> - Recall the eight plant design factors, initial cost items, interest, amortization, and obsolescence.
> - Compute depreciation and book value by straight-line, diminishing value, and sinking fund methods.
> - Compute energy cost per net kWh, compare plant types (diesel vs. steam), and find the break-even rate for motor replacement.
> - Compare projects by compound interest, payback period, net present value (NPV), and levelized annual cost (LAC).
> - Define cogeneration (CHP), trigeneration (CCHP), and ISO 50001 energy management systems (EnMS).

Full treatment, derivations and every worked step: [[Power Plant Economics]].

## 1. Terms

- **Economic analysis:** Total lifetime cost calculation used to compare competing projects and find payback period; project approval requires both technical and economic analysis.
- **Payback period:** Years for annual net savings to repay first cost. Simple payback ignores interest; discounted payback uses present worth and is longer for $r > 0$.
- **Fixed cost:** Capacity-based charges (kW installed) incurred whether the plant runs or not: interest, depreciation, taxes, insurance, and management.
- **Operating cost:** Energy-based charges (kWh generated): fuel, labor, maintenance and repairs, stores other than fuel, supervision, and operating taxes (income, sales, social security).
- **Initial cost:** Outlay to reach commercial operation: land, buildings, equipment, installation, and overhead (transport, stores, supervision, interest during construction).
- **Interest and amortization:** Interest is the difference between money borrowed and returned (simple or compound; also charged as opportunity cost on owner equity). Amortization is periodic uniform repayment of principal.
- **Depreciation:** Value loss from deterioration (wear, corrosion) and obsolescence. Obsolescence usually governs, making useful life shorter than physical life.
- **Cogeneration (CHP) and trigeneration (CCHP):** CHP produces electricity and useful heat from one fuel (up to ~90 % energy utilization). CCHP adds cooling via a heat-driven absorption chiller.
- **EnMS and ISO 50001:** International standard for energy management systems (policy, targets, action plans, metering, audits, management review) on a Plan-Do-Check-Act cycle for continual energy performance improvement.

**Cost shares by plant type:** Hydro 70 to 80 % fixed, zero fuel; Steam 50 to 60 % fixed, 30 to 40 % fuel, 5 to 10 % O&M; Nuclear high fixed/O&M, low fuel; Diesel low capital, highest fuel.

**Six ways to cut cost/kWh:** longer-lived and properly sized units, high load factor, higher efficiency, proper maintenance, good supervision, simple design.

**Eight design factors:** four site factors (location near load/fuel, water supply, local labor, land cost) and four cost targets (low capital, operating, maintenance, and energy cost).

![[9.14-02-cost-versus-investment-and-capacity.webp|420]]
*Annual fixed, operating and total cost vs. efficiency investment (minimum total cost), and unit cost vs. capacity. Agulan L10, slide 9.*

> [!tip] Quick fact
> 

> - Fixed charges scale with **kW installed**; running costs scale with **kWh generated**. Fuel cost includes purchase price plus transport and handling.

## 2. Formulas

**Cost of energy** ($E_g$ gross kWh/yr, $E_n$ net kWh/yr, $\text{CF}$ capacity factor, $\text{LF}$ load factor, $\text{MD}$ max demand in kW, $f_{\text{aux}}$ auxiliary fraction):

$$E_g = (\text{Capacity})(\text{CF})(8760) = (\text{MD})(\text{LF})(8760), \qquad E_n = E_g(1 - f_{\text{aux}})$$

$$\text{Annual fuel cost} = E_g \times \text{Heat rate} \times \text{Fuel price per unit heat}, \qquad \text{Unit cost} = \frac{\text{Fixed} + \text{Operating}}{E_n}$$

![[9.14-07-cost-per-kwh-against-load-factor.webp|420]]
*Cost per kWh vs. load factor: fixed cost/kWh falls as load factor rises while operating cost/kWh stays nearly flat. Agulan L10, slide 6.*

**Depreciation** ($P$ first cost, $S$ salvage, $n$ useful life in yr, $m$ age in yr, $r$ interest rate):

| Method | Annual charge | Book value at age $m$ |
| :---- | :---- | :---- |
| Straight line | $D = \dfrac{P-S}{n}$ | $\text{BV}_m = P - mD$ |
| Diminishing value ($S>0$) | $x = 1 - \left(\dfrac{S}{P}\right)^{1/n}$ | $\text{BV}_m = P(1-x)^m = P\left(\dfrac{S}{P}\right)^{m/n}$ |
| Sinking fund | $A = \dfrac{(P-S),r}{(1+r)^n - 1}$ | $\text{BV}_m = P - A\dfrac{(1+r)^m - 1}{r}$ |

**Time value of money and life-cycle cost** ($P$ present, $F$ future, $U$ uniform end-of-year series, $r$ rate, $n$ periods):

| Find | Formula | Factor |
| :---- | :---- | :---- |
| $F$ from $P$ | $F = P(1+r)^n$ | $(F/P, r, n)$ |
| $P$ from $F$ | $P = F(1+r)^{-n}$ | $(P/F, r, n)$ |
| $U$ from $P$ | $U = P\dfrac{r}{1-(1+r)^{-n}}$ | $\text{CRF}=(A/P, r, n)$ |
| $P$ from $U$ | $P = U\dfrac{1-(1+r)^{-n}}{r}$ | $(P/A, r, n)$ |
| $U$ from $F$ | $U = F\dfrac{r}{(1+r)^n - 1}$ | $\text{SFF}=(A/F, r, n)$ |
| $F$ from $U$ | $F = U\dfrac{(1+r)^n - 1}{r}$ | $(F/A, r, n)$ |

Identity: $\text{CRF} = \text{SFF} + r$. Approximate annual capital cost (straight line + average interest): $U_{\text{approx}} = \dfrac{P}{n} + \dfrac{r}{2}\left(\dfrac{n+1}{n}\right)P$.

$$n_{\text{simple}} = \frac{P}{\text{Annual net savings}}, \qquad \text{NPV} = P_0 + (\text{O&M}+\text{Energy})(P/A,r,n) - S(P/F,r,n)$$

$$\text{LAC} = \text{NPV}\times\text{CRF}(r,n), \qquad P_{\text{elec}} = \frac{P_{\text{mech}}}{\eta}, \qquad c_{\text{BE}} = \frac{U_A - U_B}{E_B - E_A}$$

![[9.14-08-cash-flow-p-f-u.webp|420]]
*Cash-flow diagram: $P$ at period 0, uniform end-of-period series $U$ at periods 1 to $n$, and $F$ at period $n$. Agulan L10 PS, p. 4.*

![[9.14-10-lifecycle-npv-vs-lac-timeline.webp|420]]
*NPV discounts cash flows to time 0 (equal lives required); LAC converts each option to an equivalent uniform annual series $U$ (unequal lives allowed). Agulan L10, slide 27.*

## 3. Worked answers

**1. Utility cost of energy.** Given: $10^6\ \text{kW}$, \$108/kW, coal \$0.33/10^6 Btu, maint \$0.04/10^6 Btu, heat rate $16{,}200\ \text{Btu/gross kWh}$, $\text{CF}=46\%$, fixed $12.5\%$, $f_{\text{aux}}=6.1\%$, 1 staff per $1800\ \text{kW}$ at \$3900/yr.

- $E_g = (10^6\ \text{kW})(0.46)(8760\ \text{h/yr}) = 4.0296\times 10^9\ \text{kWh/yr}$
- $Q = (4.0296\times 10^9\ \text{kWh/yr})(16{,}200\ \text{Btu/kWh}) = 6.5280\times 10^{13}\ \text{Btu/yr}$
- $\text{Fixed} = (10^6\ \text{kW})($108/\text{kW})(0.125) = $13{,}500{,}000/\text{yr}$
- $\text{Fuel} = (6.5280\times 10^{13}\ \text{Btu/yr})($0.33/10^6\ \text{Btu}) = $21{,}542{,}242/\text{yr}$
- $\text{Maint} = (6.5280\times 10^{13}\ \text{Btu/yr})($0.04/10^6\ \text{Btu}) = $2{,}611{,}181/\text{yr}$
- $\text{Labor} = (10^6/1800)($3900/\text{yr}) = $2{,}166{,}667/\text{yr}$
- $\text{Total} = \text{\$}39{,}820{,}089/\text{yr}$
- $E_n = (4.0296\times 10^9\ \text{kWh/yr})(1-0.061) = 3.7838\times 10^9\ \text{kWh/yr}$
- $\text{Unit cost} = $39{,}820{,}089 / (3.7838\times 10^9\ \text{kWh}) = \boxed{$0.0105/\text{kWh}\ (1.05\ \text{¢/kWh})}$

**2. Diesel vs. steam plant.** Given: $10^6\ \text{kWh/yr}$. Diesel: capital \$77,100, fixed $11\%$, labor \$350/mo, oil $4.1\ \text{¢/L}$ ($0.621\ \text{kg/L}$), $0.49\ \text{lb/kWh}$. Steam: capital \$71,600, fixed $12\%$, labor \$450/mo, coal \$3.5/short ton, $1.72\ \text{lb/kWh}$.[^1]

- $\text{Diesel fixed} = (0.11)($77{,}100) = $8481/\text{yr}$
- $\text{Diesel labor} = ($350/\text{mo})(12\ \text{mo/yr}) = $4200/\text{yr}$
- $\text{Oil vol} = [(0.49\ \text{lb/kWh})(10^6\ \text{kWh})/(2.20462\ \text{lb/kg})]/(0.621\ \text{kg/L}) = 357{,}907\ \text{L/yr}$
- $\text{Diesel fuel} = (357{,}907\ \text{L/yr})($0.041/\text{L}) = $14{,}674/\text{yr}$
- $\text{Diesel total} = \text{\$}27{,}355/\text{yr} \implies 2.74\ \text{¢/kWh}$
- $\text{Steam fixed} = (0.12)($71{,}600) = $8592/\text{yr}$
- $\text{Steam labor} = ($450/\text{mo})(12\ \text{mo/yr}) = $5400/\text{yr}$
- $\text{Coal} = [(1.72\ \text{lb/kWh})(10^6\ \text{kWh})/(2000\ \text{lb/ton})](http://$3.5/\text{ton}) = $3010/\text{yr}$
- $\text{Steam total} = \text{\$}17{,}002/\text{yr} \implies 1.70\ \text{¢/kWh}$
- $\boxed{\text{Steam plant is more economical}\ (1.70\ \text{vs.}\ 2.74\ \text{¢/kWh})}$

**3. Replacement motor and break-even rate.** Given: $30\ \text{hp}$ ($22.38\ \text{kW}$ full, $11.19\ \text{kW}$ half), $25\%$ full, $75\%$ half, $8760\ \text{h/yr}$, $n=5\ \text{yr}$, $r=8\%$, $c=1.5\ \text{¢/kWh}$. A: $$510$, $\eta=89\%/84\%$. B: $$400$, $\eta=87%/85%$.[^2]

- $\bar P_A = 0.25(22.38/0.89)+0.75(11.19/0.84) = 16.2776\ \text{kW}$
- $E_A = (16.2776\ \text{kW})(8760\ \text{h/yr}) = 142{,}592\ \text{kWh/yr}$
- $\bar P_B = 0.25(22.38/0.87)+0.75(11.19/0.85) = 16.3046\ \text{kW}$
- $E_B = (16.3046\ \text{kW})(8760\ \text{h/yr}) = 142{,}828\ \text{kWh/yr}$
- $\text{CRF}(8\%,5) = 0.08/[1-(1.08)^{-5}] = 0.25046$
- $U_A = ($510)(0.25046) = $127.73/\text{yr}$
- $U_B = ($400)(0.25046) = $100.18/\text{yr}$
- $\text{Total}_A = \text{\$}127.73 + (142{,}592\ \text{kWh})(\text{\$}0.015/\text{kWh}) = \text{\$}2266.61/\text{yr}$
- $\text{Total}_B = \text{\$}100.18 + (142{,}828\ \text{kWh})(\text{\$}0.015/\text{kWh}) = \text{\$}2242.60/\text{yr}$
- (a) $\boxed{\text{Motor B}\ ($2242.60/\text{yr vs.}\ $2266.61/\text{yr})}$
- (b) $c_{\text{BE}} = (\text{\$}127.73-\text{\$}100.18)/(142{,}828-142{,}592\ \text{kWh}) = \boxed{11.7\ \text{¢/kWh}\ (\text{\$}0.1166/\text{kWh})}$

**4. Depreciation at year 20.** Given: $P=\text{₱}10{,}619{,}544.00$, $S=\text{₱}40{,}844.40$, $n=25\ \text{yr}$, $m=20\ \text{yr}$, $r=5\%$.[^3]

- (a) $D = (10{,}619{,}544-40{,}844.40)/25 = \text{₱}423{,}147.98/\text{yr}$
- $\text{BV}_{20} = 10{,}619{,}544 - (20)(423{,}147.98) = \boxed{\text{₱}2{,}156{,}584}$
- (b) $x = 1-(40{,}844.40/10{,}619{,}544)^{1/25} = 0.19943$
- $\text{BV}_{20} = (10{,}619{,}544)(1-0.19943)^{20} = \boxed{\text{₱}124{,}202}$
- (c) $A = (10{,}578{,}699.60)(0.05)/[(1.05)^{25}-1] = \text{₱}221{,}649.75/\text{yr}$
- $\text{Fund}_{20} = (221{,}649.75)[(1.05)^{20}-1]/0.05 = \text{₱}7{,}329{,}061$
- $\text{BV}_{20} = 10{,}619{,}544 - 7{,}329{,}061 = \boxed{\text{₱}3{,}290{,}483}$

![[9.14-04-depreciation-methods-worked-example.webp|420]]
*Book value vs. age for Worked Answer 4: diminishing value drops fastest early, sinking fund slowest, all meeting at $S$ at year 25. Agulan L10 PS, p. 5.*

**5. Wind turbine vs. savings account.** Given: $P=\text{\$}15{,}000$, $U=\text{\$}3000/\text{yr}$, $S=\text{\$}1500$, $n=10\ \text{yr}$, $r=5%$.

- $F_A = (\text{\$}3000)[(1.05)^{10}-1]/0.05 + \text{\$}1500 = \text{\$}39{,}233.68$
- $F_B = ($15{,}000)(1.05)^{10} = $24{,}433.42$
- $\text{Advantage} = \text{\$}39{,}233.68 - \text{\$}24{,}433.42 = \boxed{\text{Company A by }\text{\$}14{,}800.26}$

**6. Three motors by NPV.** Given: $45\ \text{kW}$, $\text{LF}=65\%$, $4000\ \text{h/yr}$, $n=10\ \text{yr}$, $r=8\%$, O&M \$500/yr, $c=\text{\$}0.10/\text{kWh}$, $S=0$. Std: \$11,000 ($88\%$); High: \$13,000 ($91\%$); Prem: \$14,500 ($94\%$).

- $E_{\text{mech}} = (45\ \text{kW})(0.65)(4000\ \text{h/yr}) = 117{,}000\ \text{kWh/yr}$
- $(P/A,8\%,10) = [1-(1.08)^{-10}]/0.08 = 6.71008$
- $P_{\text{O&M}} = ($500/\text{yr})(6.71008) = $3355.04$
- $\text{NPV}_{\text{std}} = $11{,}000+$3355.04+(117{,}000/0.88)($0.10)(6.71008) = $103{,}568.62$
- $\text{NPV}_{\text{high}} = $13{,}000+$3355.04+(117{,}000/0.91)($0.10)(6.71008) = $102{,}627.52$
- $\text{NPV}_{\text{prem}} = $14{,}500+$3355.04+(117{,}000/0.94)($0.10)(6.71008) = $101{,}374.14$
- $\boxed{\text{Premium-efficiency motor}\ (\text{\$}101{,}374,\ \text{lowest NPV})}$

## 4. Traps

1. **Gross vs. net kWh:** Heat rate uses gross kWh; energy cost divides by net kWh, $E_n = E_g(1-f_{\text{aux}})$.
2. **CF vs. LF:** Capacity factor multiplies installed capacity; load factor multiplies maximum demand.
3. **Sinking fund full life $n$:** Compute deposit $A$ with full life $n$, never evaluation age $m$ (using $m$ forces $\text{BV}_m=S$).
4. **Diminishing value $x$ and $S>0$:** Apply $x$ to remaining book value, not $P$; avoid early rounding of $x$, or use $P(S/P)^{m/n}$. Requires $S>0$.
5. **Mid-life book value order:** At $0<m<n$, $\text{BV}*{\text{diminishing}} < \text{BV}*{\text{straight-line}} < \text{BV}_{\text{sinking-fund}}$.
6. **Unit conversions:** $1\ \text{kg}=2.20462\ \text{lb}$, $1\ \text{short ton}=2000\ \text{lb}$, $1\ \text{metric ton}=1000\ \text{kg}$, $1\ \text{¢}=\text{\$}0.01$; g/mL equals kg/L.
7. **NPV vs. LAC lifetimes:** NPV requires equal lives (or LCM study period); LAC compares unequal lives directly.
8. **Motor electrical input:** Always divide mechanical output by efficiency ($P_{\text{elec}}=P_{\text{mech}}/\eta$), never multiply.
9. **Salvage in future worth:** Add $S$ directly at year $n$ without compounding it again.
10. **CRF vs. average interest:** Use exact $\text{CRF}(r,n)$ unless straight-line plus average interest is specified.
11. **End-of-year series:** Uniform series formulas assume end-of-year cash flows.
12. **Obsolescence:** Shortens useful life below physical life in depreciation.

[^1]: Agulan L10 SOL (pp. 2 to 3) prints "1 kg/2.05 lb" (computed with 2.205 lb/kg) and "$58,409.825" for steam operating cost (misprint for $8409.83).

[^2]: Agulan L10 SOL (pp. 3 to 4) uses straight-line plus average interest (\$126.48/yr A, \$99.20/yr B, break-even 11.5 ¢/kWh) and prints "\$11.545/kW-hr" instead of 11.5 ¢/kWh.

[^3]: Agulan L10 SOL (p. 5) rounds $x=0.1994$ (giving ₱124,284.68) and uses $n=20$ instead of $n=25$ in the sinking fund deposit (incorrectly giving $\text{BV}_{20}=S=\text{₱}40{,}844.40$).
