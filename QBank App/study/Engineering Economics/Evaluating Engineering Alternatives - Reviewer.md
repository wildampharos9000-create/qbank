---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Engineering economy: costs & decisions"
drill: econ-evaluating-engineering-alternatives
lesson: "Evaluating Engineering Alternatives"
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
  - rate-of-return
  - benefit-cost
---

# Evaluating Engineering Alternatives - Reviewer

> [!abstract] What this lesson asks for
> - Select the right comparison method (PW, FW, AW/EUAC, capitalized cost, ROR/ERR, payback, or B/C) for equal, unequal, infinite lives, and public projects.
> - Compute capital recovery, EUAC (including two-rate loan and sinking-fund problems), and break-even first cost.
> - Find ROR by factor lookup or interpolation, check for multiple roots, and apply ERR/MIRR when sign changes exceed one.
> - Rank mutually exclusive alternatives by incremental ROR or incremental B/C, not the highest standalone ratio.
> - Compute simple payback (plain and Mandawe payout), discounted payback, and conventional or modified B/C with disbenefits.

Full treatment, derivations, and every worked step: [[Evaluating Engineering Alternatives]].

## 1. Terms

- **MARR (minimum attractive rate of return):** Lowest return management accepts on an investment; used as $i$ in PW, FW, and AW and as the benchmark for ROR.
- **Mutually exclusive vs. independent:** Mutually exclusive options rule each other out (one job, pick one); independent projects are each tested against MARR.
- **Do-nothing:** The implicit option of keeping the status quo, which any revenue project must beat ($PW\ge 0$, $i^*\ge\text{MARR}$, or $B/C\ge 1$).
- **Revenue vs. cost alternative:** Revenue alternatives carry income and cost; cost alternatives carry only costs, so the lowest equivalent cost wins.
- **Repeatability assumption:** Each asset is replaced by an identical unit with the same cash flows over the LCM of lives; one-cycle AW equals LCM-cycle AW.
- **Study period:** Fixed horizon shorter than the asset lives; remaining value at the cutoff is credited as market value, with no replacement assumed.
- **Capital recovery (CR):** Uniform annual cost that recovers first cost $P$, accounts for salvage $S$ at year $n$, and pays interest $i$.
- **EUAC:** Capital recovery plus annual operating, maintenance, power, and tax costs.
- **Capitalized cost (CC):** Present worth of perpetual service ($CC=EUAC/i$).
- **IRR / ROR:** Rate $i^*$ where net $PW=0$. Mandawe's accounting ROR is net annual profit divided by total investment (no time value).
- **ERR and MIRR:** Single-root rate formed by discounting outflows to $t=0$ and compounding inflows to $t=n$ at external rate $\varepsilon$ (usually MARR); MIRR allows separate finance and reinvestment rates.
- **Incremental ROR ($\Delta\text{ROR}$):** IRR of the cash-flow difference (higher-cost minus lower-cost alternative).
- **Payback (payout) period:** Years needed to recover the first cost from net annual cash flows; screens for liquidity and risk, ignoring later flows.
- **Benefits ($B$), disbenefits ($D$), costs ($C$):** Public advantages ($B$), negative public effects subtracted from $B$ ($D$), and government capital plus O&M less salvage ($C$).

![[15.2-01-method-map.png|420]]
*Which evaluation method applies by project type and service life. Capote & Mandawe pp. 329-336.*

## 2. Formulas

### Present, future, and annual worth

$$PW=\sum_{t=0}^{n}\frac{C_t}{(1+i)^t},\qquad FW=PW,(F/P,i,n),\qquad AW=PW,(A/P,i,n)$$

Accept a single project when $PW\ge 0$, $FW\ge 0$, or $AW\ge 0$. Over the same service period, all three give identical accept/reject decisions and rankings.

![[15.2-04-lcm-replacement.png|420]]
*Replacement chains over the 20-year LCM for unequal-life PW comparison. Capote & Mandawe pp. 333-334.*

### Capital recovery, EUAC, and capitalized cost

Three equal forms of capital recovery (pesos/year):

$$CR=P(A/P,i,n)-S(A/F,i,n)=(P-S)(A/P,i,n)+Si=(P-S)(A/F,i,n)+Pi$$

$$EUAC=CR+\text{annual operating costs},\qquad CC=P_0+\frac{A}{i}+\frac{R(A/F,i,k)}{i}=\frac{EUAC}{i}$$

With loan rate $i_{\text{loan}}$ and sinking-fund rate $i_{\text{sf}}$, annual cost is $Pi_{\text{loan}}+(P-S)(A/F,i_{\text{sf}},n)+\text{O&M}+\text{tax}$.

![[15.2-07-capital-recovery.png|420]]
*Capital recovery converts first cost $P$ and salvage $S$ into uniform annual cost $CR$.*

### Rate of return, ERR, and incremental ROR

$$\sum_{t=0}^{n}\frac{C_t}{(1+i^*)^t}=0,\qquad i=i_1+(i_2-i_1)\frac{PW_1}{PW_1-PW_2}=i_1+(i_2-i_1)\frac{f_1-f}{f_1-f_2}$$

- **Descartes' rule:** Positive roots of $PW(i)=0$ are at most the number of sign changes in $C_0,\dots,C_n$.
- **Norstrom's criterion:** One sign change in cumulative cash flow (starting negative) guarantees a unique positive root.
- **Accounting ROR (no life):** $\text{ROR}=\dfrac{\text{net annual profit}}{\text{total investment}}$ (include working capital).
- **ERR:** $\text{ERR}=\left[\dfrac{\sum R_t(1+\varepsilon)^{n-t}}{\sum K_t(1+\varepsilon)^{-t}}\right]^{1/n}-1$.
- **Incremental ROR:** Order by first cost; reject revenue options with own IRR $<\text{MARR}$. Form challenger minus defender; keep challenger if $\Delta\text{ROR}\ge\text{MARR}$.

![[15.2-10-interpolation.png|420]]
*Linear interpolation between 24 % and 26 % runs slightly above the true PW curve.*

![[15.2-13-incremental-ror.png|420]]
*Incremental ROR equals the crossover rate where PW curves intersect. Blank & Tarquin Ch. 8.*

### Payback and benefit-cost ratio

- **Simple payback:** $n_p=P/\text{net annual cash flow}$ (Mandawe payout: $(P-S)/\text{net annual cash flow}$).
- **Discounted payback (uniform $A$):** $n=-\dfrac{\ln(1-Pi/A)}{\ln(1+i)}$, or accumulate $A(1+i)^{-t}$ and interpolate.

$$\left(\frac{B}{C}\right)_{\text{conv}}=\frac{B-D}{C_{\text{cap}}+C_{\text{O&M}}},\qquad \left(\frac{B}{C}\right)_{\text{mod}}=\frac{B-D-C_{\text{O&M}}}{C_{\text{cap}}},\qquad \frac{\Delta(B-D)}{\Delta C}\ge 1$$

Mandawe uses $(B-C_m)/C$ with $C$ as annual capital recovery (the modified form). Accept when $B/C\ge 1$ ($B-D-C\ge 0$).

![[15.2-15-incremental-bc.png|420]]
*Incremental B/C is the slope between ordered alternatives; take each step steeper than 1.*

## 3. Worked answers

**1. PW of a revenue project** ($P=\text{P}270{,}000$, rev $\text{P}185{,}400/\text{yr}$, $n=5$, $S=10\%P$, O&M $\text{P}81{,}000/\text{yr}$, tax $4\%P$, MARR $25\%$)[^1]: $S=0.10(270{,}000)=\text{P}27{,}000$; $A_{\text{out}}=81{,}000+0.04(270{,}000)=\text{P}91{,}800/\text{yr}$ $PW_{\text{in}}=185{,}400(2.68928)+27{,}000(0.32768)=\text{P}507{,}439.87$ $PW_{\text{out}}=270{,}000+91{,}800(2.68928)=\text{P}516{,}875.90$ $NPW=507{,}439.87-516{,}875.90=\boxed{-\text{P}9{,}436.03\text{ (reject)}}$

**2. Unequal lives: LCM and EUAC** (Brick: P1,800, 20 yr, P5/yr; Wood: P850, 10 yr, P30/yr; $i=7\%$, LCM 20 yr): $PW_{\text{brick}}=1{,}800+5(10.59401)=\text{P}1{,}852.97$ $PW_{\text{wood}}=850+850(0.50835)+30(10.59401)=\text{P}1{,}599.92$ $AW_{\text{brick}}=1{,}800(0.094393)+5=\text{P}174.91/\text{yr}$ $AW_{\text{wood}}=850(0.142378)+30=\boxed{\text{P}151.02/\text{yr (wood wins)}}$

**3. Break-even price** (Truck 1: P5,000, 2 yr, $S=\text{P}800$; Truck 2: $P$, 3 yr, $S=\text{P}1{,}000$; $i=4\%$): $AC_1=5{,}000(0.530196)-800(0.490196)=\text{P}2{,}258.82/\text{yr}$ $P(0.360349)-1{,}000(0.320349)=2{,}258.82\implies P=\boxed{\text{P}7{,}157.44}$

**4. Two-rate EUAC** (Ice cans, no salvage, loan 20%, sinking fund 16%, tax 2% of $P$): A (P720k, 12 yr, P60k/yr): $0.20(720{,}000)+720{,}000(0.0324147)+60{,}000+14{,}400=\boxed{\text{P}241{,}738.61/\text{yr}}$ B (P640k, 8 yr, P90k/yr): $0.20(640{,}000)+640{,}000(0.0702243)+90{,}000+12{,}800=\text{P}275{,}743.53/\text{yr}$

**5. Capitalized cost** (Aluminum: P30,000, 50 yr; Shingles: P175,000, 15 yr; $i=10\%$): $EUAC_{\text{Al}}=30{,}000(0.100859)=\text{P}3{,}025.78/\text{yr}$, $CC_{\text{Al}}=\boxed{\text{P}30{,}257.75}$ $EUAC_{\text{Sh}}=175{,}000(0.131474)=\text{P}23{,}007.91/\text{yr}$, $CC_{\text{Sh}}=\text{P}230{,}079.11$

**6. ROR with salvage** ($P=\text{P}20{,}000$, $S=\text{P}2{,}000$, $n=10$, net $A=\text{P}5{,}500/\text{yr}$): $PW(24\%)=-20{,}000+5{,}500(3.68186)+2{,}000(0.11635)=+\text{P}482.92$ $PW(26\%)=-20{,}000+5{,}500(3.46481)+2{,}000(0.09915)=-\text{P}745.27$ $i^*=24\%+2\%\dfrac{482.92}{482.92+745.27}=\boxed{24.79\%}$ (exact: $24.76\%$)

**7. Incremental ROR** (10 yr, no salvage, MARR 12%; A: P40k/P10k, B: P70k/P16k, C: P100k/P21k): $B-A$: $P/A=30{,}000/6{,}000=5.000\implies\Delta i=15.10\%>12\%$ (B wins) $C-B$: $P/A=30{,}000/5{,}000=6.000\implies\Delta i=10.57\%<12\%$ (reject C) Check at 12%: $PW_A=\text{P}16{,}502$, $PW_B=\text{P}20{,}404$, $PW_C=\text{P}18{,}655\implies\boxed{\text{Choose B}}$

**8. Discounted payback** ($P=\text{P}25{,}000$, $A=\text{P}15{,}000/\text{yr}$, $i=18\%$): Simple: $n_p=25{,}000/15{,}000=1.67\text{ yr}$ Cumulative PW: $t_2=-\text{P}1{,}515.37$, $t_3=+\text{P}7{,}614.09$ (yr 3 PV $\text{P}9{,}129.46$) Table: $2+1{,}515.37/9{,}129.46=\boxed{2.17\text{ yr}}$; closed form: $-\ln(0.70)/\ln(1.18)=\boxed{2.15\text{ yr}}$

**9. B/C ratios and incremental B/C** Machine ($P=\text{P}40\text{k}$, $S=\text{P}8\text{k}$, $n=10$, O&M $\text{P}5\text{k}/\text{yr}$, $B=\text{P}16\text{k}/\text{yr}$, $i=10\%$): $C_{\text{cap}}=40{,}000(0.162745)-8{,}000(0.062745)=\text{P}6{,}007.85/\text{yr}$ $(B/C)_{\text{conv}}=16{,}000/(6{,}007.85+5{,}000)=\boxed{1.45}$; $(B/C)_{\text{mod}}=(16{,}000-5{,}000)/6{,}007.85=\boxed{1.83}$ Three projects (P millions; Alt 1: $C=10,B=17,D=0$; Alt 2: $C=18,B=29,D=2$; Alt 3: $C=30,B=43,D=5$): $\Delta(2-1)=10/8=1.25\ge 1$ (Alt 2 wins); $\Delta(3-2)=11/12=0.92<1\implies\boxed{\text{Alt 2}}$

## 4. Traps

- **Unequal lives in PW:** Never compare PWs over own lives. Use EUAC, the LCM with every replacement included, or a study period with market values.
- **Salvage value placement:** Salvage reduces capital recovery via $-S(A/F,i,n)$, $+Si$, or $S(P/F,i,n)$, never annual maintenance.
- **Two rates in one problem:** Charge loan interest on $P$ at the loan rate; compute the replacement deposit at the sinking-fund rate.
- **Two meanings of ROR:** Annual profit with no life means profit over total investment (including working capital); a stated life and cash flows mean IRR ($PW=0$).
- **Highest standalone IRR or B/C:** Never pick the largest overall ratio among mutually exclusive options; evaluate the increment (larger minus smaller).
- **Multiple or missing roots:** More than one sign change can yield multiple roots or none. Use PW at MARR or ERR.
- **Interpolation bias:** Pick trial rates 1 to 2 points apart; linear interpolation runs slightly high on a convex PW curve.
- **Payback conventions:** Mandawe deducts salvage in payout period; the plain definition does not. Table and closed-form discounted payback differ in the second decimal.
- **B/C type and disbenefits:** Conventional and modified B/C differ in size (1.45 vs. 1.83), not in verdict. Subtract disbenefits $D$ from $B$, not add to $C$. "Benefits over costs" can mean $B-D-C$.

[^1]: Capote & Mandawe pp. 331-332 prints P506,370 for inflow PW; the exact value is P507,439.87 (P1,070 higher). Printed outflow P516,880 agrees with P516,875.90 to the nearest ten. The verdict is unchanged.
