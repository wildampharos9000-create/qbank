---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Interest & time value of money"
drill: econ-time-value-of-money-interest-and
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
  - time-value-of-money
  - interest
  - annuities
  - gradient-series
---

# Time Value of Money, Interest and Cash Flow Equivalence - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish goods, supply and demand, diminishing returns, and the five cost types.
> - Solve simple interest under exact, ordinary, banker's, and leap-year day counts, and relate discount rate $d$ to interest rate $i$.
> - Solve compound amount, present worth, and doubling/tripling time with matching period rates and counts.
> - Convert nominal, effective, equivalent, and continuous rates.
> - Draw cash-flow diagrams and solve equivalence problems at a focal date.
> - Evaluate ordinary, due, and deferred annuities, amortization balances, sinking funds, perpetuities, capitalized cost, and arithmetic or geometric gradients.

Full treatment and derivations: [[Time Value of Money, Interest and Cash Flow Equivalence]].

## 1. Terms

- **Goods and services:** Consumer goods satisfy wants directly; producer goods make other goods. Necessities hold steady demand; luxuries depend on income.
- **Supply and demand:** Quantity demanded falls as price rises; quantity supplied rises. Equilibrium sits where both curves meet.
- **Diminishing returns:** Adding equal variable-input units to a fixed input eventually gives smaller output gains.
- **Cost types:** **Fixed** ($C_F$) stays constant over a range; **variable** ($vq$) scales with output; **incremental** ($\Delta C$) is the added cost of a change; **sunk** is already spent and ignored; **opportunity** is the best forgone alternative.
- **Simple interest:** Charged on original principal $P$ only. **Ordinary** uses 360 days; **exact** uses 365 (366 in a leap year). **Banker's rule** uses actual days over 360.
- **Leap year:** Divisible by 4; centuries only if divisible by 400 (2000 leap; 1900, 2100 common).
- **Discount ($D$, $d$):** Advance interest deducted from face value $F$. Because $d=D/F$ and $i=D/P$, $i>d$ always.
- **Compound interest:** Each period's interest joins principal and earns interest later.
- **Nominal ($r$) vs. effective ($i_{\text{eff}}$):** $r$ is the stated annual rate without compounding; $i_{\text{eff}}$ is the actual annual growth after $m$ compoundings.
- **Cash-flow diagram:** Time axis $t=0$ to $n$ with inflows up and outflows down from one viewpoint.
- **Equivalence and focal date:** Cash flows are equivalent when equal after moving to one focal date at rate $i$.
- **Annuities:** **Ordinary** pays at period end; **due** at period start; **deferred** starts at end of period $m+1$.
- **Perpetuity and capitalized cost ($CC$):** A perpetuity runs forever. $CC$ is the present worth of buying, operating, maintaining, and renewing an asset forever.
- **Gradients:** **Arithmetic** adds constant $G$ per period (first increment at $t=2$); **geometric** scales each payment by $(1+g)$.

![[15.1-04-factor-map.png|420]]
*Factor map: each arrow reads "given tail, find head." Capote & Mandawe pp. 318-323.*

![[15.1-05-cash-flow-convention.png|420]]
*P100,000 loan repaid as P148,000 at year 5: lender (left), borrower (right).*

## 2. Formulas

Units: pesos ($\text{P}$); rates $i,r,g,d$ decimal per period ($n$ in years for continuous compounding). Factor $(X/Y,i,n)$: find $X$ given $Y$.

### Simple interest, discount, and costs

- $I=Pin$, $F=P(1+in)$; $n=d/360$ (ordinary/banker's), $d/365$ (exact), $d/366$ (leap)
- $D=F-P$, $d=D/F$, $i=D/P$, $d=i/(1+i)$, $i=d/(1-d)$
- $C=C_F+vq$, $\bar{C}=C/q$, $\Delta C=C_2-C_1$

### Compound interest and rate conversions

$$F=P(1+i)^n, \qquad P=F(1+i)^{-n}, \qquad n=\frac{\ln(F/P)}{\ln(1+i)}$$

- Period rate: $i=r/m$ ($n=m\times\text{years}$)
- Effective rate: $i_{\text{eff}}=(1+r/m)^m-1$; equivalent nominal: $r_2=m_2[(1+i_{\text{eff}})^{1/m_2}-1]$
- Payment-period rate ($k$/yr): $i_k=(1+i_{\text{eff}})^{1/k}-1$
- Continuous: $F=Pe^{rn}$, $P=Fe^{-rn}$, $i_{\text{eff}}=e^r-1$, $i_k=e^{r/k}-1$

>
> [!tip] Quick fact For finite $m>1$, $r<i_{\text{eff}}<e^r-1$. Rule of 72 check: $n\approx72/(100,i)$.

![[15.1-10-effective-rate-vs-m.png|420]]
*Effective rate of 18% nominal approaching $e^{0.18}-1=19.722\%$.*

### Uniform series, perpetuities, and capitalized cost

$$P=A(P/A,i,n)=A\frac{1-(1+i)^{-n}}{i}, \qquad F=A(F/A,i,n)=A\frac{(1+i)^n-1}{i}$$

$$A=P(A/P,i,n)=P\frac{i}{1-(1+i)^{-n}}, \qquad A=F(A/F,i,n)=F\frac{i}{(1+i)^n-1}$$

- Identity: $(A/P)=(A/F)+i$; loan balance after $k$ payments: $B_k=A(P/A,i,n-k)$
- Annuity due: $P_{\text{due}}=A(P/A,i,n)(1+i)=A[1+(P/A,i,n-1)]$; $F_{\text{due}}=A(F/A,i,n)(1+i)$
- Deferred ($t_1=m+1$): $P=A(P/A,i,n)(P/F,i,m)$
- Perpetuity: $P=A/i$ (due: $A+A/i$)
- Capitalized cost: $CC=FC+OM/i+(RC-SV)/[(1+i)^k-1]$, $EUAC=CC\cdot i$

![[15.1-12-ordinary-annuity.png|420]]
*Ordinary annuity: $P$ at $t=0$, $F$ at $t=n$. Capote & Mandawe p. 321.*

![[15.1-14-deferred-annuity.png|420]]
*Deferred annuity, first payment at $t=8$ ($m=7$). Capote & Mandawe p. 321.*

### Gradient series

- Arithmetic: $P=A_1(P/A)+G(P/G)$, $F=A_1(F/A)+G(F/G)$, $A=A_1+G(A/G)$
- $(P/G)=\dfrac{1}{i}\left[\dfrac{1-(1+i)^{-n}}{i}-\dfrac{n}{(1+i)^n}\right]$, $(F/G)=\dfrac{1}{i}\left[\dfrac{(1+i)^n-1}{i}-n\right]$, $(A/G)=\dfrac{1}{i}-\dfrac{n}{(1+i)^n-1}$
- Geometric: $P=A_1\dfrac{1-[(1+g)/(1+i)]^n}{i-g}$ ($g\ne i$); $P=\dfrac{nA_1}{1+i}$ ($g=i$)

![[15.1-17-arithmetic-gradient.png|420]]
*Arithmetic gradient split into base $A_1=8$ and $G=1.5$ (thousand PHP). Capote & Mandawe pp. 322-323.*

## 3. Worked answers

**1. Simple interest** (P5,500, Jan 10 to Oct 28, 1996, 11%/yr; leap year)

- $d_{\text{act}}=292$, $d_{\text{app}}=288$ days
- Exact: $5,500(0.11)(292/366)=\boxed{\text{P}482.68}$; banker's/ord. actual: $\boxed{\text{P}490.72}$; ord. approx.: $\boxed{\text{P}484.00}$

**2. Discount**

- (a) P25k 1-yr note, proceeds P21,915 after P85 fee: $D=3,000$, $P=22,000$; $d=\boxed{12\%}$; $i=\boxed{13.64\%}$
- (b) $d=10\%$: $i=0.10/0.90=\boxed{11.11\%}$

**3. Compound amount & tripling time**

- (a) P25k, 12 yr, 9%: $F=25,000(1.09)^{12}=\boxed{\text{P}70,316.62}$
- (b) Triple at 10% comp. quarterly ($i=0.025$): $N=\ln 3/\ln 1.025=44.49\text{ qtrs}=\boxed{11.12\text{ yr}}$

**4. Equivalent & continuous rates**

- (a) Quarterly nominal for 15% comp. monthly: $i_{\text{eff}}=(1.0125)^{12}-1=0.160755$, $r=4[(1.160755)^{1/4}-1]=\boxed{15.19\%}$
- (b) P20k, 8% continuous, semiannual payments, 5 yr: $i=e^{0.04}-1=0.040811$, $A=20,000(0.123789)=\boxed{\text{P}2,475.78}$

**5. Focal date** (P100k at 12%/yr; P30k at $t=2$, $x$ at $t=5$)

- $x=100,000(1.12)^5-30,000(1.12)^3=\boxed{\text{P}134,086.33}$

**6. Ordinary annuity & sinking fund**

- (a) P15k/yr, 12 yr, 7%: $P=15,000(7.94269)=\boxed{\text{P}119,140.29}$
- (b) P500k target, 10 yr, 8%: $A=500,000(0.0690295)=\boxed{\text{P}34,514.74\text{/yr}}$

**7. Amortization & balance**

- (a) P250k, 12% comp. monthly, 5 yr: $A=250,000(0.0222444)=\boxed{\text{P}5,561.11\text{/mo}}$; $I_{\text{tot}}=\boxed{\text{P}83,666.72}$; $B_{24}=5,561.11(30.10751)=\boxed{\text{P}167,431.21}$
- (b) P100k, 16% effective annual, 20 qtrs: $i_q=(1.16)^{1/4}-1=0.037802$, $A=\boxed{\text{P}7,215.68\text{/qtr}}$

**8. Annuity due** (P50k/yr at start, 8 yr, 10%)

- $P_{\text{due}}=50,000(5.33493)(1.10)=\boxed{\text{P}293,420.94}$; $F_{\text{due}}=50,000(11.43589)(1.10)=\boxed{\text{P}628,973.85}$

**9. Deferred annuity** (P30k down, 8 qtrs of P5k, first at $t=8$, $i=3\%$)

- $m=7$: $P=30,000+5,000(7.01969)(0.813092)=\boxed{\text{P}58,538.26}$

**10. Capitalized cost** ($FC=RC=400\text{k}$, $OM=15\text{k}$, $SV=40\text{k}$, $k=12$, $i=10\%$)

- $CC=400,000+150,000+360,000/[(1.10)^{12}-1]=\boxed{\text{P}718,347.93}$

**11. Arithmetic gradient** ($A_1=8\text{k}$, $G=1.5\text{k}$, $n=10$, $i=12\%$)

- $P=8,000(5.65022)+1,500(20.25409)=\boxed{\text{P}75,582.92}$; $A=\boxed{\text{P}13,376.98\text{/yr}}$; $F=\boxed{\text{P}234,749.07}$

**12. Geometric gradient** ($A_1=120\text{k}$, $n=10$, $i=10\%$)

- $g=6\%$: $w=0.963636$, $P=120,000(1-0.690449)/0.04=\boxed{\text{P}928,652.06}$; $g=10\%$: $P=10(120,000)/1.10=\boxed{\text{P}1,090,909.09}$

## 4. Traps

1. **Ordinary vs. exact:** Ordinary uses 360; exact uses 365 (366 leap). For dates asking "ordinary," check actual and approximate days.
2. **Leap year:** Divisible by 4; centuries only if divisible by 400. Exact interest only.
3. **Discount vs. interest:** $d=D/F$, $i=D/P$, so $i>d$. In cash-flow problems, "discount rate" means interest rate.
4. **Fees:** Subtract charges from cash received, never from interest $D$.
5. **Nominal vs. effective:** Compare effective rates $i_{\text{eff}}$, never nominal rates with different $m$.
6. **Periods vs. years:** Use $n=m\times\text{years}$, $i=r/m$; continuous $Pe^{rn}$ keeps $n$ in years.
7. **Payment vs. interest period:** Convert to the rate per payment period before using annuity factors.
8. **Dates of $P$ and $F$:** $P$ sits one period before first payment; $F$ at last payment (annuity due: one period after).
9. **Deferred $m$:** $m=(\text{first payment period})-1$. Year 3 semiannual is $t_1=6$, so $m=5$.
10. **Gradient base:** $(P/G)$ and $(A/G)$ exclude base $A_1$; first increment sits at $t=2$.
11. **Capitalized cost and $g=i$:** Do not divide $FC$ by $i$; use $(RC-SV)$ and life $k$. For $g=i$, use $nA_1/(1+i)$.
12. **Mandawe symbol clash:** $r$ denotes both nominal rate and growth rate; read context carefully.
