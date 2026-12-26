---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Annuities, depreciation & valuation"
drill: econ-depreciation-depletion-and-taxes
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
  - depreciation
  - depletion
  - after-tax-cash-flow
  - macrs
---

# Depreciation, Depletion and Taxes - Reviewer

> [!abstract] What this lesson asks for
> - Define basis, salvage, book vs. market value, and physical vs. functional depreciation.
> - Solve charge, accumulated depreciation, book value, and rate by SL, SF, DB (Matheson), DDB (with SL switch), SYD, service output, and working hours.
> - Compute MACRS charges and book values (half-year convention, 5- and 10-year classes).
> - Size a replacement sinking fund under price increases or inflation.
> - Solve cost depletion and percentage depletion (50 % taxable-income cap).
> - Compute tax shield, taxable income, ATCF, disposal loss/recapture/capital gain, and after-tax PW/AW/ROR.

Full treatment and all 13 worked examples: [[Depreciation, Depletion and Taxes]].

## 1. Terms

- **Depreciation:** Non-cash accounting charge spreading an asset's cost over its earning life.
- **First cost (basis, $C_0$):** Purchase price plus freight, installation, and startup taxes/charges.
- **Salvage value ($C_L$):** Estimated net amount recovered at retirement.
- **Depreciable amount:** $C_0 - C_L$.
- **Book value ($C_n$):** $C_0 - D_n$, where $D_n$ is accumulated depreciation after year $n$.
- **Market value:** What a buyer pays now. Selling price minus book value drives taxable gain or loss.
- **Physical depreciation:** Loss from wear, corrosion, and age.
- **Functional depreciation (obsolescence):** Loss from demand shifts or better technology.
- **Depreciation recovery:** Present worth of all depreciation charges over the economic life.
- **Depletion:** Allowance for exhausting a natural resource (mine, quarry, oil/gas well, timber).
- **Taxable income ($TI$):** Gross income minus cash expenses, depreciation, and deductible depletion or interest.
- **Depreciation tax shield:** Annual tax saved by depreciation, $t,d_j$.
- **Depreciation recapture:** Gain taxed at ordinary rate $t$ when $BV < SP \le C_0$.
- **Capital gain:** Excess of selling price above first cost, $SP - C_0$.

![[15.3-01-book-vs-market-value.png|420]]
*Fig. 1. Straight-line book value vs. market value; market below book yields a loss. Capote & Mandawe p. 325.*

## 2. Formulas

Symbols: $C_0$ first cost, $C_L$ salvage, $L$ ($N$) life (yr), $n$ age (yr), $d_n$ year-$n$ charge, $D_n$ accumulated depreciation, $C_n$ book value, $i$ interest rate, $k$ DB rate, $t$ tax rate, $t_g$ capital-gain rate. Factors follow [[Time Value of Money, Interest and Cash Flow Equivalence]].

**General and straight line (SL)** $$C_n=C_0-D_n,\quad d_n=D_n-D_{n-1}=C_{n-1}-C_n$$ $$d=\frac{C_0-C_L}{L},\quad D_n=nd,\quad C_n=C_0-nd$$ Rate on first cost: $d/C_0=(1-s)/L$ ($s=C_L/C_0$). On depreciable amount: $1/L$.

**Sinking fund (SF)** $$d=(C_0-C_L)(A/F,i,L),\quad D_n=d(F/A,i,n),\quad C_n=C_0-D_n$$ Year-$n$ charge: $d(1+i)^{n-1}$. Rate: $d/C_0$. Limit $i\to 0$ gives SL.

**Declining balance (Matheson / constant percentage)** $$d_n=kC_0(1-k)^{n-1},\quad C_n=C_0(1-k)^n,\quad D_n=C_0-C_n$$ From salvage ($C_L>0$): $k=1-(C_L/C_0)^{1/L}$ or $C_n=C_0(C_L/C_0)^{n/L}$. From book value $C_m$: $k=1-(C_m/C_0)^{1/m}$.

**Double declining balance (DDB)** $$k=\frac{2}{L},\quad d_n=\frac{2C_0}{L}\left(1-\frac{2}{L}\right)^{n-1},\quad C_n=C_0\left(1-\frac{2}{L}\right)^n$$ Floor: $C_n\ge C_L$. Switch to SL when $(C_{n-1}-C_L)/(L-n+1)\ge (2/L)C_{n-1}$.

![[15.3-04-ddb-switch.png|420]]
*Fig. 2. DDB (blue) switching to SL (green) when SL on the remainder is larger. Capote & Mandawe p. 326; Blank & Tarquin.*

**Sum of the years' digits (SYD)** $$s=\frac{L(L+1)}{2},\quad d_n=\frac{L-n+1}{s}(C_0-C_L),\quad D_n=\frac{n(2L-n+1)}{L(L+1)}(C_0-C_L)$$

**Service output and working hours** $$d_n=\frac{Q_n}{T}(C_0-C_L),\quad d_n=\frac{H_n}{H}(C_0-C_L)$$

**MACRS (half-year convention, salvage ignored)** $$d_j=r_jC_0,\quad C_j=C_0\left(1-\sum_{m=1}^{j}r_m\right)$$

- 5-yr (%): $20, 32, 19.2, 11.52, 11.52, 5.76$
- 10-yr (%): $10, 18, 14.4, 11.52, 9.216, 7.373, 6.554, 6.554, 6.554, 6.554, 3.277$

![[15.3-08-book-value-comparison.png|420]]
*Fig. 3. Book-value curves for six methods: SF stays above SL; accelerated methods drop below. Capote & Mandawe pp. 325-327; Blank & Tarquin.*

**Replacement reserve with price rise** $$A=\left[C_0(1+f)^n-C_L\right](http://A/F,i,n)$$ If salvage also inflates, use $C_L(1+f)^n$.

**Depletion** $$\text{Cost depletion}=\frac{\text{basis}}{\text{recoverable units}}\times\text{units produced}$$ Percentage depletion (US rule): $\min(\text{rate}\times GI,; 0.50,TI_{\text{before depletion}})$. Deduct the larger of cost and allowed percentage.

![[15.3-10-depletion-cost-vs-percentage.png|420]]
*Fig. 4. Cost depletion caps at basis; percentage depletion can exceed it. Blank & Tarquin.*

**Income taxes and ATCF** $$\text{BTCF}=GI-E,\quad TI=GI-E-D,\quad \text{Tax}=t(TI)$$ $$\text{ATCF}=\text{BTCF}-\text{Tax}=(1-t)\text{BTCF}+tD$$ Effective rate (lower tax deductible by higher): $t_e=t_s+(1-t_s)t_f$. SL tax shield PW (zero salvage): $PW=t(C_0/L)(P/A,i,L)$. After-tax: $PW=\sum\text{ATCF}_j(P/F,i,j)$, $AW=PW(A/P,i,N)$.

![[15.3-11-atcf-structure.png|420]]
*Fig. 5. Gross income to ATCF; depreciation enters taxes, not cash flow. Blank & Tarquin.*

Disposal tax effect:

- $SP<BV$: loss $=BV-SP$, tax saving $=t(BV-SP)$.
- $BV<SP\le C_0$: recapture $=SP-BV$, tax $=t(SP-BV)$.
- $SP>C_0$: recapture $C_0-BV$ at $t$, plus capital gain $SP-C_0$ at $t_g$.

![[15.3-13-disposal-cases.png|420]]
*Fig. 6. Selling price vs. book value and first cost: loss, recapture, and capital gain. Blank & Tarquin.*

## 3. Worked answers

**1. SL (Ex. 1).** P640,000 + P80,000 install, $L=12\text{ yr}$, $C_L=10\%$, sold yr 5 for P400,000.

- $C_0=\text{P}720{,}000$; $C_L=0.10(720{,}000)=\text{P}72{,}000$
- $d=(720{,}000-72{,}000)/12=\boxed{\text{P}54{,}000/\text{yr}}$ (rate $=\boxed{7.5\%}$)
- $D_7=7(54{,}000)=\boxed{\text{P}378{,}000}$; $C_7=\boxed{\text{P}342{,}000}$
- $C_5=720{,}000-5(54{,}000)=\text{P}450{,}000$; Loss $=450{,}000-400{,}000=\boxed{\text{P}50{,}000}$

**2. SF (Ex. 2a-b).** $C_0=\text{P}250{,}000$, $C_L=\text{P}25{,}000$, $L=10\text{ yr}$, $i=8\%$.

- $(A/F,8\%,10)=0.069029$; $d=225{,}000(0.069029)=\boxed{\text{P}15{,}531.63/\text{yr}}$ (rate $=\boxed{6.21\%}$)
- $d_7=15{,}531.63(1.08)^6=\boxed{\text{P}24{,}646.75}$
- $(F/A,8\%,6)=7.335929$; $D_6=15{,}531.63(7.335929)=\boxed{\text{P}113{,}938.97}$; $C_6=\boxed{\text{P}136{,}061.03}$

**3. Matheson DB (Ex. 4a-c).** $C_0=\text{P}360{,}000$, $C_L=\text{P}36{,}000$, $L=9\text{ yr}$.

- $k=1-(36{,}000/360{,}000)^{1/9}=0.225736=\boxed{22.57\%}$
- $d_5=0.225736(360{,}000)(0.774264)^4=\boxed{\text{P}29{,}205.15}$
- $C_5=360{,}000(0.774264)^5=\boxed{\text{P}100{,}172.14}$; $D_5=\boxed{\text{P}259{,}827.86}$

**4. DDB (Ex. 5b).** $C_0=\text{P}7{,}000$, $C_L=\text{P}350$, $L=8\text{ yr}$.

- $k=2/8=0.25$
- $C_4=7{,}000(0.75)^4=\boxed{\text{P}2{,}214.84}$
- $d_6=0.25(7{,}000)(0.75)^5=\boxed{\text{P}415.28}$

**5. SYD (Ex. 6a).** $C_0=\text{P}540{,}000$, $C_L=\text{P}60{,}000$, $L=8\text{ yr}$.

- $s=8(9)/2=36$; $C_0-C_L=\text{P}480{,}000$
- $d_4=(5/36)(480{,}000)=\boxed{\text{P}66{,}666.67}$
- $D_6=[6(11)/72](http://480{,}000)=\text{P}440{,}000$; $C_6=\boxed{\text{P}100{,}000}$

**6. Service output (Ex. 7a).** $C_0=\text{P}3{,}000{,}000$, $C_L=\text{P}150{,}000$, $T=600{,}000\text{ m}^3$, $Q_1=75{,}000\text{ m}^3$.

- Rate $=(3{,}000{,}000-150{,}000)/600{,}000=\boxed{\text{P}4.75/\text{m}^3}$
- $d_1=4.75(75{,}000)=\boxed{\text{P}356{,}250}$; $C_1=\boxed{\text{P}2{,}643{,}750}$

**7. MACRS (Ex. 8b).** $C_0=\text{P}50{,}000$, $C_L=\text{P}10{,}000$ (ignored), 10-yr class, yr 5.

- $\sum r=10+18+14.4+11.52+9.216=63.136\%$
- $C_5=50{,}000(1-0.63136)=\boxed{\text{P}18{,}432}$

**8. Replacement fund (Ex. 9a).** $C_0=\text{P}800{,}000$, $C_L=\text{P}80{,}000$, $n=8\text{ yr}$, +60 % price, $i=12\%$.

- Target $=1.60(800{,}000)-80{,}000=\text{P}1{,}200{,}000$
- $A=1{,}200{,}000(A/F,12\%,8)=1{,}200{,}000(0.081303)=\boxed{\text{P}97{,}563.41/\text{yr}}$

**9. Depletion (Ex. 10a-b).** Basis P45M, 3M t, P120/t, 240k t sold, 15 % pct rate, $TI=\text{P}6\text{M}$.

- Cost $=(45{,}000{,}000/3{,}000{,}000)(240{,}000)=\boxed{\text{P}3{,}600{,}000}$
- $GI=120(240{,}000)=\text{P}28{,}800{,}000$; $0.15(GI)=\text{P}4{,}320{,}000$; cap $=0.50(6{,}000{,}000)=\text{P}3{,}000{,}000$
- Deducted $=\max(3{,}600{,}000,3{,}000{,}000)=\boxed{\text{P}3{,}600{,}000}$

**10. Tax shield & disposal (Ex. 11a, 12c).**

- Ex. 11a ($C_0=\text{P}1.2\text{M}$, 20-yr SL, $t=35\%$, $i=12\%$): shield $=0.35(60{,}000)=\text{P}21{,}000/\text{yr}$; $PW=21{,}000(7.469444)=\boxed{\text{P}156{,}858.32}$.
- Ex. 12c ($C_0=\text{P}800\text{k}$, 10-yr SL, $C_L=0$, sold yr 6 for P900k, $t=30\%$, $t_g=15\%$):
  - $BV=800{,}000-6(80{,}000)=\text{P}320{,}000$
  - Recapture $=800{,}000-320{,}000=\text{P}480{,}000$; tax $=0.30(480{,}000)=\text{P}144{,}000$
  - Capital gain $=900{,}000-800{,}000=\text{P}100{,}000$; tax $=0.15(100{,}000)=\text{P}15{,}000$
  - After-tax proceeds $=900{,}000-144{,}000-15{,}000=\boxed{\text{P}741{,}000}$

## 4. Traps

- **First cost includes freight and installation.** Percentage salvage applies to that total.
- **Rate of depreciation:** $d/C_0$ for SL and SF (not $1/L$ unless specified on depreciable amount); $k$ for DB.
- **Book value "during" year $n$** means end of year $n$ in board keys.
- **Matheson vs. DDB:** Matheson finds $k$ from positive salvage; DDB sets $k=2/L$ and uses salvage only as a floor.
- **Zero salvage breaks Matheson DB** ($k=1$).
- **DB/DDB exponents:** charge uses $n-1$; book value uses $n$.
- **SF factors:** $(A/F)$ uses life $L$; $(F/A)$ uses age $n$. Charge grows as $(1+i)^{n-1}$.
- **SYD digit order:** year 1 uses $L$, not 1. Digit sum is $L(L+1)/2$.
- **MACRS ignores salvage and spans $N+1$ tax years.** Map a 10-year stem to the 10-year class.
- **Service output ignores years;** use $Q_n/T$ or $H_n/H$.
- **Percentage depletion is a US rule** (50 % $TI$ cap); Philippine stems normally use cost depletion.
- **First cost is not an expense; depreciation is non-cash.**
- **Recapture vs. capital gain:** $SP-BV$ up to $C_0$ is recapture (rate $t$); only $SP-C_0$ is capital gain.
- **Replacement scrap value:** check whether old salvage inflates or stays fixed in future pesos.
