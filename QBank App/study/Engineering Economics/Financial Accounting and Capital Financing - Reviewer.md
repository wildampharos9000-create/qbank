---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
topic: "Annuities, depreciation & valuation"
drill: econ-financial-accounting-and-capital
board-subject: MESL
tags:
  - engineering-economics
  - reviewer
---

# Financial Accounting and Capital Financing - Reviewer

> [!abstract] What this lesson asks for
> - Link the balance sheet, income statement, and cash flow statement.
> - Compute liquidity, leverage, coverage, profitability, and turnover ratios.
> - Value preferred and common stock (constant growth and CAPM).
> - Compute loan amortization payments, remaining balances, interest in a payment, effective rates, and deferred starts.
> - Price bonds (annual, semiannual, par, or premium redemption), solve for redemption value, find yield to maturity, and size a sinking fund.
> - Compute after-tax cost of debt, WACC, and distinguish WACC from MARR.

Full treatment and all 26 worked examples: [[Financial Accounting and Capital Financing]].

## 1. Terms

- **Balance sheet:** Snapshot at one date showing assets, liabilities, and owners' equity.
- **Working capital:** Current assets minus current liabilities.
- **Income statement:** Period summary of sales, cost of goods sold (COGS), operating expenses (including depreciation), interest, tax, and net income.
- **EBIT:** Earnings before interest and taxes (operating income).
- **Cash flow statement:** Reconciles net income to cash change across operating (CFO), investing (CFI), and financing (CFF) activities; depreciation is added back in CFO as a non-cash expense.
- **Liquidity ratios:** Current and quick (acid-test) ratios test short-term solvency. Quick excludes inventory and prepaid items.
- **Leverage and coverage:** Debt-to-equity and debt ratio measure debt share; times interest earned (TIE) checks whether EBIT covers interest.
- **Preferred vs. common stock:** Preferred pays a fixed dividend (often cumulative), ranks ahead of common, and usually carries no vote. Common holds the residual claim with voting rights and higher risk.
- **Dividends and retained earnings:** Dividends are distributions of after-tax profit (not tax-deductible). Retained earnings carry a cost equal to the return common shareholders expect.
- **Amortization:** Repaying principal and interest by equal periodic payments. Each payment pays interest first, then reduces principal.
- **Equal-principal loan:** Fixed principal ($P/n$) plus interest on the opening balance each period. Total interest is lower than level payments, but early payments are higher.
- **Bond:** Long-term debt certificate (usually 10 years or more) promising periodic coupons and redemption at maturity. Types by security: mortgage, collateral trust, equipment obligation (lien), debenture (unsecured), and joint. Form: registered or coupon; serial bonds mature in installments.
- **Face ($F$) vs. redemption ($R$):** Coupons are always on $F$. $R$ is paid at maturity ($R=F$ at par, or higher if redeemed above par).
- **Premium vs. discount:** Premium if $P>R$ (yield below coupon); discount if $P<R$ (yield above coupon). Both converge to $R$ at maturity.
- **Flat vs. quoted price:** Flat price is the actual purchase price; the gap from quoted price is accrued interest.
- **YTM vs. current yield:** Yield to maturity (YTM) equates price to the present worth of all remaining coupons and $R$. Current yield is $Fr/P$ and ignores redemption gain or loss.
- **Bond sinking fund:** Equal end-of-period deposits earning rate $i_s$ to retire a bond issue at maturity.
- **WACC and MARR:** WACC is the weighted after-tax cost of debt plus equity costs. MARR is the minimum attractive rate of return, set by management policy using cost of capital, risk, and opportunity cost.

![[15.5-04-current-vs-quick.png|420]]
*Current assets versus current liabilities; removing inventory and prepaid items reduces coverage from 2.30 to 1.25. Fig. 4.*

## 2. Formulas

Units: pesos ($\text{P}$), rates as decimals per period, $n$ in periods. Factors $(X/Y,i,n)$ mean "find $X$ given $Y$".

**Statements** $$\text{Assets}=\text{Liabilities}+\text{Equity},\quad \text{WC}=\text{CA}-\text{CL}$$ $$RE_{\text{end}}=RE_{\text{start}}+\text{NI}-\text{Dividends},\quad \text{NI}=(\text{EBIT}-\text{Interest})(1-T)$$ $$\text{CFO}=\text{NI}+\text{Depr.}-\Delta\text{AR}-\Delta\text{Inv}+\Delta\text{AP},\quad \Delta\text{Cash}=\text{CFO}+\text{CFI}+\text{CFF}$$

**Ratios** (year-end balances unless "average" stated; 365 days/yr unless 360)

- Current $=\text{CA}/\text{CL}$; Quick $=(\text{Cash}+\text{Mkt. sec.}+\text{AR})/\text{CL}$.
- $D/E=\text{TL}/\text{Equity}=\text{DR}/(1-\text{DR})$; $\text{DR}=\text{TL}/\text{Assets}$; $\text{TIE}=\text{EBIT}/\text{Interest}$.
- Gross margin $=\text{GP}/\text{Sales}$; Net margin $=\text{NI}/\text{Sales}$; $\text{ROA}=\text{NI}/\text{Assets}$; $\text{ROE}=\text{NI}/\text{Equity}=\text{ROA}(\text{Assets}/\text{Equity})$.
- Inventory TO $=\text{COGS}/\text{Inv}$ (days $=365/\text{TO}$); AR TO $=\text{Credit sales}/\text{AR}$ (DSO $=365/\text{TO}$).

**Equity**

- Preferred: $P_0=D/k_p$, $k_p=D/P_{\text{net}}$.
- Constant growth ($k>g$): $P_0=D_1/(k-g)$, $k=D_1/P_0+g$.
- CAPM: $k=r_f+\beta(r_m-r_f)$, where $r_m-r_f$ is the market risk premium.

**Loans** $$A=P(A/P,i,n)=P\frac{i(1+i)^n}{(1+i)^n-1}$$ $$B_k=A(P/A,i,n-k)=P(1+i)^k-A(F/A,i,k),\quad I_{k+1}=iB_k$$

- Deferred (first payment at year $d$): $A=P(1+i)^{d-1}(A/P,i,n)$.
- Effective rate per payment period: $i_{\text{eff}}=(1+r_{\text{nom}}/m)^{m/\text{pmts/yr}}-1$.
- Equal principal: payment $t=P/n+iB_{t-1}$.

![[15.5-07-loan-split.png|420]]
*Level loan payment split into falling interest and rising principal over 5 years. Fig. 7.*

**Bonds** *(Capote & Mandawe p. 329)* $$P=Fr(P/A,i,n)+R(P/F,i,n)$$

- Semiannual: $r\to r/2$, $i\to i_{\text{nom}}/2$, $n\to 2n$. Consol: $P=Fr/i$.
- Redemption from price: $R=[P-Fr(P/A,i,n)](http://F/P,i,n)$.
- Current yield: $Fr/P$. Approximate YTM: $i_0\approx[Fr+(R-P)/n]/[(R+P)/2]$.
- Sinking fund: deposit $=F(A/F,i_s,n)$; balance $= \text{deposit}(F/A,i_s,k)$; yearly outlay $=Fr+\text{deposit}$.

![[15.5-09-bond-cash-flows.png|420]]
*Cash flow diagram of a P1,000, 10% bond for 8 years showing coupons Fr and redemption R. Fig. 9.*

![[15.5-10-price-yield.png|420]]
*Bond price against required yield; convex curve crossing par where yield equals coupon rate. Fig. 10.*

**Cost of capital** $$k_d=i_d(1-T),\quad \text{WACC}=w_dk_d+w_pk_p+w_ek_e$$ Weights $w_j$ sum to 1. Only debt is adjusted for tax.

![[15.5-14-wacc.png|420]]
*Component costs and weighted contributions to WACC at 40% debt, 10% preferred, and 50% equity. Fig. 14.*

## 3. Worked answers

**1. Ratios (Examples 1, 2, 4).** Given (P thousand): $\text{CA}=4,600$, cash $900$, AR $1,600$, Inv $2,000$, $\text{CL}=2,000$, $\text{TL}=6,600$, equity $4,400$, assets $11,000$, sales $12,000$, COGS $7,200$, $\text{EBIT}=2,100$, interest $400$, $T=25\%$. $\text{NI}=(2,100-400)(0.75)=\text{P}1,275\text{ thousand}$ $\text{Current}=4,600/2,000=\boxed{2.30}$; $\text{Quick}=(900+1,600)/2,000=\boxed{1.25}$ $D/E=6,600/4,400=\boxed{1.50}$; $\text{DR}=6,600/11,000=\boxed{0.60}$; $\text{TIE}=2,100/400=\boxed{5.25}$ $\text{ROA}=1,275/11,000=\boxed{11.59\%}$; $\text{ROE}=1,275/4,400=\boxed{28.98\%}$ $\text{Inv TO}=7,200/2,000=\boxed{3.60}$ ($101.4\text{ d}$); $\text{AR TO}=12,000/1,600=\boxed{7.50}$ ($48.7\text{ d}$)

**2. Stock valuation and CAPM (Examples 7, 8).** Given: preferred par $\text{P}100$, $8\%$, $k_p=10\%$; common $D_1=\text{P}4$, $g=5\%$, $k=12\%$; CAPM $\beta=1.5$, premium $8.3\%$, $r_f=10\%$. $P_{\text{pref}}=8/0.10=\boxed{\text{P}80.00}$ $P_{\text{common}}=4/(0.12-0.05)=\boxed{\text{P}57.14}$ $k_{\text{CAPM}}=10\%+1.5(8.3\%)=\boxed{22.45\%}$

**3. Loan payment, balance, and interest (Examples 10, 11).** Given: $P=\text{P}500,000$, $i=10\%$, $n=5\text{ yr}$. $A=500,000(0.263797)=\boxed{\text{P}131,898.74/\text{yr}}$ $\text{Total interest}=5(131,898.74)-500,000=\boxed{\text{P}159,493.70}$ $B_2=131,898.74(2.486852)=\boxed{\text{P}328,012.65}$ $I_3=0.10(328,012.65)=\boxed{\text{P}32,801.26}$

**4. Nominal rate and deferred loan (Examples 12, 13).** (a) $P=\text{P}10,000$, $5\text{ yr}$ annual, $8\%$ compounded semiannually. $i_{\text{eff}}=(1+0.04)^2-1=8.16\%$ $A=10,000(0.251514)=\boxed{\text{P}2,515.14/\text{yr}}$ (b) $P=\text{P}500,000$, $10$ annual payments starting $5\text{ yr}$ after loan, $10\%$. $P_4=500,000(1.10)^4=\text{P}732,050.00$ $A=732,050.00(0.162745)=\boxed{\text{P}119,137.77/\text{yr}}$

**5. Bond price (Examples 15, 17).** (a) $F=\text{P}1,000$, $r=9\%$ annual, $R=\text{P}1,050$, $n=6\text{ yr}$, $i=8\%$. $Fr=1,000(0.09)=\text{P}90$ $P=90(4.622880)+1,050(0.630170)=\boxed{\text{P}1,077.74}$ (b) $F=\text{P}10,000$, $12\%$ semiannual, $10\text{ yr}$, par, yield $14\%$ semiannual ($r=0.06$, $i=0.07$, $n=20$). $P=600(10.594014)+10,000(0.258419)=\boxed{\text{P}8,940.60}$

**6. Redemption price (Example 21).** Given: $F=\text{P}1,000$, $r=10\%$ annual, $P=\text{P}1,080$, $i=12\%$, $n=8\text{ yr}$. $R=[1,080-100(4.967640)](http://2.475963)=\boxed{\text{P}1,444.07}$

**7. YTM and sinking fund (Examples 22, 23).** (a) $F=\text{P}1,000$, $r=8\%$ annual, par, $n=7\text{ yr}$, $P_0=\text{P}1,050$. $i_0=[80+(1,000-1,050)/7]/[(1,000+1,050)/2]=7.11\%$ $P(7\%)=\text{P}1,053.89$, $P(8\%)=\text{P}1,000.00$ $i=7\%+(1,053.89-1,050)/(1,053.89-1,000.00)(1\%)=\boxed{7.07\%}$ (b) $\text{P}1,000,000$, $10\%$ bonds, $15\text{ yr}$, par, sinking fund at $4\%$. $\text{Deposit}=1,000,000(0.049941)=\boxed{\text{P}49,941.10/\text{yr}}$ $\text{Outlay}=100,000+49,941.10=\boxed{\text{P}149,941.10/\text{yr}}$ $\text{Balance}_{10}=49,941.10(12.006107)=\boxed{\text{P}599,598.20}$

**8. WACC (Example 25).** $40\%$ debt ($8\%$ pre-tax, $T=25\%$), $10\%$ preferred ($D=\text{P}8$, $P_{\text{net}}=\text{P}90$), $50\%$ equity ($r_f=7\%$, premium $8.3\%$, $\beta=1.1$). $k_d=8\%(0.75)=6.00\%$; $k_p=8/90=8.89\%$; $k_e=7\%+1.1(8.3\%)=16.13\%$ $\text{WACC}=0.40(6.00\%)+0.10(8.89\%)+0.50(16.13\%)=\boxed{11.35\%}$

## 4. Traps

- **Coupon on face only:** $Fr$ always uses $F$, never price $P$ or redemption $R$.
- **Period consistency:** Semiannual coupons require $r/2$, $i_{\text{nom}}/2$, and $2n$.
- **Redemption above par:** "Redeemed at 110%" means $R=1.10F$, while coupon stays on $F$.
- **Current yield vs. YTM:** Bonds "sold at 80%" asking for "interest rate of this investment" are keyed to $Fr/P_0$ in some local problems. Check the choices.
- **Approximate keys:** Pick the nearest option when the stem says "approximate" (e.g., $\text{P}925.31$ keyed $\text{P}930$).
- **Premium vs. discount:** $P>R$ is a premium (yield $<$ coupon); $P<R$ is a discount (yield $>$ coupon).
- **Sinking fund vs. amortization:** Sinking fund uses $(A/F)$ at fund rate $i_s$; loans use $(A/P)$ at loan rate $i$.
- **Deferred loan timing:** "Beginning 5 years after" puts the first payment at year 5; compound $4$ years ($d-1$), not $5$.
- **Nominal rate with annual payments:** Convert to effective annual rate first.
- **Ratio traps:** Quick excludes inventory and prepaid items. TIE uses EBIT, not net income. Check whether debt-to-equity means total liabilities or interest-bearing debt.
- **CAPM risk premium:** Already equals $r_m-r_f$; do not subtract $r_f$ again.
- **WACC tax shield:** Multiply only debt cost by $(1-T)$; never adjust equity.
- **MARR:** Policy rate, not a formula result unless cost of capital and risk allowance are given.
