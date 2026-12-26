---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Annuities, depreciation & valuation"
drill: econ-annuities-perpetuities-capitalized
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
  - annuities
  - perpetuities
  - capitalized-cost
  - bonds
---

# Annuities, Perpetuities, Capitalized Cost, and Bond Valuation - Reviewer

> [!abstract] What this lesson asks for
> - Classify annuities by duration, timing, and compounding match.
> - Solve ordinary annuity, sinking fund, capital recovery, amortization, unpaid balance, and general annuity problems.
> - Shift focal dates for annuities due and deferred annuities, and evaluate arithmetic and geometric gradients.
> - Value ordinary, due, deferred, periodic, and growing perpetuities.
> - Compute capitalized cost ($CC$) and $EUAC$ for infinite-life asset comparison.
> - Classify bonds, price bonds (standard and Makeham), find YTM vs. current yield, solve for redemption value, and size a bond sinking fund.

Full treatment and derivations: [[Annuities, Perpetuities, Capitalized Cost, and Bond Valuation]].

## 1. Terms

- **Annuity:** Equal payments at equal time intervals. The **payment interval** separates successive payments; the **term** spans from start of the first interval to end of the last.
- **Certain vs. contingent:** An annuity certain has fixed start and end dates. A contingent annuity depends on an uncertain event; a **life annuity** ends when the beneficiary dies.
- **Ordinary / due / deferred:** Ordinary pays at period **end**; due pays at period **start**; deferred delays the first payment to the end of period $m+1$.
- **Simple vs. general annuity:** Simple matches payment and compounding periods; general differs and needs an effective rate per payment period.
- **Amortization vs. sinking fund:** Amortization retires a present debt $P$ in equal payments (interest plus principal). A sinking fund accumulates a future target $F$.
- **Arithmetic vs. geometric gradient:** Arithmetic adds a constant $G$ each period ($0G$ at $t=1$, $1G$ at $t=2$). Geometric grows by a constant rate $g$ per period.
- **Perpetuity:** An infinite stream of payments with no finite future worth. A **consol** is a bond with no maturity date.
- **Capitalized cost ($CC$):** Present worth of buying, operating, maintaining, and perpetually renewing an asset forever.
- **Bond:** Long-term debt certificate (usually 10 years or more) paying fixed coupons on face value $F$ and redemption $R$ at maturity.
- **Bond security types:** **Mortgage** (physical assets), **collateral trust** (pledged securities), **equipment obligation/lien** (specific equipment, often railroad), **debenture** (unsecured), **joint** (multiple issuers).
- **Registration and maturity:** **Registered** (owner recorded, no coupons), **coupon** (detachable coupons), **serial** (installment redemption), **consol** (perpetual).
- **Premium vs. discount:** Premium when $P>R$ ($i<r$ at par); discount when $P<R$ ($i>r$ at par). Both converge to $R$ at maturity.
- **Flat vs. quoted price:** Flat price is the actual purchase price paid between coupon dates; quoted ("and-interest") price excludes accrued interest.
- **Current yield vs. YTM:** Current yield is $Fr/P$ (ignores redemption gain/loss). YTM equates $P$ to the present worth of all coupons and $R$.

![[e7-01-annuity-timelines.webp|420]]
*Cash-flow timelines for ordinary, due, and deferred annuities. Capote & Mandawe p. 321.*

## 2. Formulas

Units: pesos ($\text{P}$); rates $i,r,g,i_s$ in decimal **per payment or coupon period**; $n,m,k$ in periods. Factors follow [[Time Value of Money, Interest and Cash Flow Equivalence]].

### Annuities, loans, and gradients

- General annuity rate: $i_{\text{pay}}=(1+r/m)^{m/p}-1$ ($r$ nominal/yr, $m$ comp./yr, $p$ pay./yr).
- Ordinary annuity: $$P=A(P/A,i,n)=A\frac{1-(1+i)^{-n}}{i}, \qquad F=A(F/A,i,n)=A\frac{(1+i)^n-1}{i}$$
- Capital recovery and sinking fund: $$A=P(A/P,i,n)=P\frac{i}{1-(1+i)^{-n}}, \qquad A=F(A/F,i,n)=F\frac{i}{(1+i)^n-1}$$ Identity: $(A/P,i,n)=(A/F,i,n)+i$.
- Unpaid balance after $k$ payments: $B_k=A(P/A,i,n-k)=P(1+i)^k-A(F/A,i,k)$.
- Annuity due ($P_{\text{due}}$ at $t=0$, $F_{\text{due}}$ at $t=n$): $P_{\text{due}}=P_{\text{ord}}(1+i)=A[1+(P/A,i,n-1)]$; $F_{\text{due}}=F_{\text{ord}}(1+i)$.
- Deferred annuity (first payment at $t_1=m+1$): $P=A(P/A,i,n)(P/F,i,m)=A[(P/A,i,m+n)-(P/A,i,m)]$.
- Arithmetic gradient ($0G$ at $t=1$, $1G$ at $t=2$): $$P=A_1(P/A,i,n)+G(P/G,i,n), \qquad A_{\text{eq}}=A_1+G(A/G,i,n)$$ where $(P/G,i,n)=\frac{1}{i}\left[\frac{1-(1+i)^{-n}}{i}-\frac{n}{(1+i)^n}\right]$ and $(A/G,i,n)=\frac{1}{i}-\frac{n}{(1+i)^n-1}$.
- Geometric gradient ($A_k=A_1(1+g)^{k-1}$): $$P=A_1\frac{1-\left(\frac{1+g}{1+i}\right)^n}{i-g};(i\neq g), \qquad P=\frac{nA_1}{1+i};(i=g)$$

![[e7-02-amortization-vs-sinking-fund.webp|420]]
*60-month loan interest/principal split (left) and sinking-fund growth (right).*

![[e7-03-gradient-cash-flows.webp|420]]
*Arithmetic gradient decomposition (left) and geometric escalation at $g=6\%$ (right).*

### Perpetuities and capitalized cost

- Ordinary: $P=\frac{A}{i}$ | Due: $P=A+\frac{A}{i}$ | Deferred: $P=\frac{A}{i}(1+i)^{-m}$ ($m=t_1-1$).
- Periodic (every $k$ periods): $P=\frac{R}{(1+i)^k-1}$ | Growing ($i>g$): $P=\frac{A_1}{i-g}$.
- Capitalized cost and $EUAC$ (if $RC$ omitted, use $RC=FC$; add one-time cost $C_t(P/F,i,t)$): $$CC=FC+\frac{OM}{i}+\frac{RC-SV}{(1+i)^k-1}, \qquad EUAC=CC\cdot i$$

![[e7-04-perpetuity-and-capitalized-cost.webp|420]]
*Infinite-life bridge timeline and capitalized cost breakdown ($i=8\%$, $k=15$ yr).*

### Bonds

- Standard price: $P=Fr(P/A,i,n)+R(P/F,i,n)$ (coupon $Fr$ always on face $F$).
- Makeham's form: $P=R+(Fr-Ri)(P/A,i,n)$ (premium if $Fr>Ri$; discount if $Fr<Ri$).
- Flat price: $\text{Flat}=\text{Quoted}+\text{Accrued interest}$.
- Yield: $i_{\text{approx}}=\frac{Fr+(R-P)/n}{(R+P)/2}$; $i_{\text{current}}=\frac{Fr}{P}$.
- Sinking fund (rate $i_s$): $D_s=R(A/F,i_s,n)$, $\text{Outlay}=Fr+D_s$, $S_k=D_s(F/A,i_s,k)$.

![[e7-05-bond-price-yield-and-pull-to-par.webp|420]]
*Convex price-yield curve (left) and pull-to-par convergence (right).*

![[e7-06-bond-cash-flows-and-sinking-fund.webp|420]]
*Bondholder cash flows (left) and issuer sinking-fund balance at $i_s=5\%$ (right).*

## 3. Worked answers

**1. General annuity** (P8,000/qtr, 5 yr, 12% comp. monthly)

- $i_q=(1+0.12/12)^3-1=0.030301$, $n=20$
- $F=8,000(26.952797)=\boxed{\text{P}215,622.38}$; $P=8,000(14.836157)=\boxed{\text{P}118,689.25}$

**2. Loan amortization & sinking fund**

- (a) P600k, 9% comp. monthly, 5 yr ($i=0.0075$, $n=60$):
- $A=600,000(0.0207584)=\boxed{\text{P}12,455.01/\text{mo}}$; $I_{\text{total}}=60(12,455.013)-600,000=\boxed{\text{P}147,300.79}$
- $B_{36}=12,455.013(21.889146)=\boxed{\text{P}272,629.60}$
- (b) P1.2M target, 8 yr, 6% comp. semiannually ($i=0.03$, $n=16$):
- $A=1,200,000(0.0496108)=\boxed{\text{P}59,533.02/\text{half-yr}}$

**3. Annuity due**

- (a) P45k/yr at start, 6 yr, $i=8\%$: $P_{\text{due}}=45,000(4.622880)(1.08)=\boxed{\text{P}224,671.95}$; $F_{\text{due}}=45,000(7.335929)(1.08)=\boxed{\text{P}356,526.15}$
- (b) P420k, 12 semiannual payments starting today ($i=5\%$): $A_{\text{due}}=420,000/9.306414=\boxed{\text{P}45,130.16/\text{half-yr}}$

**4. Deferred annuity** (P50k down, 10 semiannual P18k, first at end of yr 3, $i=5\%$)

- $t_1=6\implies m=5$; $P_{\text{ann}}=18,000(7.721735)(1.05)^{-5}=\text{P}108,903.26$
- $P_{\text{cash}}=50,000+108,903.26=\boxed{\text{P}158,903.26}$

**5. Gradients** ($i=10\%$)

- (a) $A_1=20\text{k}$, $G=4\text{k}$, $n=8$: $PW=20,000(5.334926)+4,000(16.028672)=\boxed{\text{P}170,813.21}$; $EUAC=20,000+4,000(3.004479)=\boxed{\text{P}32,017.91/\text{yr}}$
- (b) $A_1=100\text{k}$, $n=10$: $g=6\%\implies PW=\boxed{\text{P}773,876.72}$; $g=10\%\implies PW=10(100,000)/1.10=\boxed{\text{P}909,090.91}$

**6. Perpetuities at 8%/yr** ($A=40\text{k}$, $R=150\text{k}$ every 4 yr)

- (a) Ord: $\boxed{\text{P}500,000.00}$; (b) Due: $\boxed{\text{P}540,000.00}$; (c) Def. ($m=4$): $\boxed{\text{P}367,514.93}$
- (d) Periodic ($k=4$): $150,000/[(1.08)^4-1]=\boxed{\text{P}416,101.51}$; (e) Growing ($g=3\%$): $40,000/0.05=\boxed{\text{P}800,000.00}$

**7. Bridge capitalized cost** ($FC=12\text{M}$, $OM=250\text{k}$, $RC=3.5\text{M}$, $SV=200\text{k}$, $k=15$, $i=8\%$)

- $CC=12,000,000+3,125,000+1,519,218.73=\boxed{\text{P}16,644,218.73}$
- $EUAC=16,644,218.73(0.08)=\boxed{\text{P}1,331,537.50/\text{yr}}$

**8. Pipeline comparison** ($\text{MARR}=10\%$, $RC=FC$)

- Cast Iron ($4.5\text{M}$, $k=30$, $SV=300\text{k}$, $OM=120\text{k}$): $CC_A=\boxed{\text{P}5,955,328.43}$
- HDPE ($2.8\text{M}$, $k=15$, $SV=0$, $OM=180\text{k}$): $CC_B=\boxed{\text{P}5,481,265.75}$ (save P474,062.67; pick **HDPE**)

**9. Bond pricing (semiannual)**

- (a) $F=R=10\text{k}$, $r=4\%$, $i=5\%$, $n=20$: $P=400(12.462210)+10,000(0.376889)=\boxed{\text{P}8,753.78}$
- (b) $F=5\text{k}$, $R=5.4\text{k}$, $r=5\%$, $i=4\%$, $n=12$: $P=250(9.385074)+5,400(0.624597)=\boxed{\text{P}5,719.09}$

**10. Bond YTM** ($F=R=1\text{k}$, $Fr=80$, $n=10$, $P=880$)

- Current yield: $80/880=\boxed{9.09\%}$; Approx. YTM: $92/940=\boxed{9.79\%}$
- $P(9\%)=935.82$, $P(10\%)=877.11\implies i=9\%+(55.82/58.71)(1\%)=\boxed{9.95\%}$

**11. Sinking fund & unknown $R$**

- (a) $F=R=2\text{M}$, $r=9\%$, $i_s=5\%$, $n=12$: $D_s=\boxed{\text{P}125,650.82/\text{yr}}$; Outlay $=\boxed{\text{P}305,650.82/\text{yr}}$; $S_8=\boxed{\text{P}1,199,853.36}$
- (b) $P=960$, $Fr=80$, $i=10\%$, $n=6$: $R=[960-80(4.355261)](http://1.10)^6=\boxed{\text{P}1,083.45}$

## 4. Traps

1. **Off-by-one deferral count:** First payment at $t=6$ means $m=5$, not $6$.
2. **Dividing $r$ by $p$ when $p\neq m$:** Quarterly at 12% comp. monthly gives $i_q=(1.01)^3-1=3.0301\%$, not $3\%$.
3. **Misplacing $F_{\text{due}}$:** Sits at $t=n$, one period after the last payment at $t=n-1$.
4. **Swapping $(A/P)$ and $(A/F)$:** $(A/P)$ pays off $P$; $(A/F)$ accumulates $F$.
5. **Using $k$ instead of $n-k$:** Unpaid balance uses remaining payments, $B_k=A(P/A,i,n-k)$.
6. **Starting arithmetic gradient with $1G$ at $t=1$:** Standard factors use $0G$ at $t=1$, $1G$ at $t=2$.
7. **Using $A_1/(i-g)$ when $g\ge i$:** Converges only for $i>g$.
8. **Subtracting $SV$ from $FC$:** $SV$ reduces renewal cost $(RC-SV)$, never $FC$.
9. **Coupon computed on $R$ or $P$:** $Fr$ always uses face value $F$.
10. **Skipping semiannual conversion:** Halve nominal $r$ and $i$; double years $n$.
11. **Current yield vs. YTM split:** Older stems saying "rate of interest of this investment" may key $Fr/P$. Check choices.
12. **Mixing $r$ and $i_s$:** Coupons use $r$ on $F$; the sinking fund earns $i_s$.
