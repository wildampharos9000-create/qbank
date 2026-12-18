---
type: reading-pack
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Economics
semester: 3rd Year - 1st Semester
topic: "Annuities, depreciation & valuation"
subtopic:
  - Valuation & bonds
  - Alternatives & rate of return
  - Cost concepts
concepts:
  - Non-recourse project finance and Special Purpose Vehicle (SPV)
  - Contractual risk allocation, EPC turnkey contracts, and cash flow waterfall
  - Cash Flow Available for Debt Service (CFADS), DSCR, LLCR, PLCR, and debt tail
  - Dual debt sizing (gearing cap vs. DSCR cap), debt sculpting, and DSRA
  - Power Purchase Agreements (PPAs), Philippine ERC two-part PSA tariffs, heat-rate caps, and LCOE
  - Public-Private Partnerships (PPPs), BOT/BOOT concessions, RA 11966, and Viability Gap Funding (VGF)
  - Project IRR vs. Equity IRR, Adjusted Present Value (APV), and P50/P90 downside stress testing
sources:
  - "Yescombe, E. R., Principles of Project Finance, 2nd ed., Academic Press (2014)"
  - "Finnerty, J. D., Project Financing: Asset-Based Financial Engineering, 3rd ed., Wiley (2013)"
  - "Gatti, S., Project Finance in Theory and Practice, 3rd ed., Academic Press (2018)"
  - "World Bank / APMG, Public-Private Partnerships Reference Guide, Version 3 (2017)"
  - "Blank & Tarquin, Engineering Economy, cost of capital, financing, and public-sector chapters"
  - "Republic Act No. 11966, Public-Private Partnership (PPP) Code of the Philippines (2023) and its 2024 IRR"
  - "Republic Act No. 9136 (EPIRA) and Energy Regulatory Commission (ERC) Power Supply Agreement (PSA) tariff conventions"
status: unread
board-subject: MESL
tags:
  - Engineering-economics
  - Project-finance
  - PPA
  - Infrastructure-valuation
  - DSCR
  - LCOE
  - PPP
  - Optional
needs:
  - "[[Financial Accounting and Capital Financing]]"
  - "[[Replacement, Breakeven and Risk]]"
---

# Project Finance, Power Purchase Agreements (PPAs), and Infrastructure Valuation (optional)

> [!abstract] Overview
> - **Section 1 (Non-recourse project finance and the SPV):** how a ring-fenced project company replaces corporate balance-sheet borrowing, how EPC, O&M, and offtake contracts allocate technical risk, how Interest During Construction (IDC) enters sources and uses, and how the cash flow waterfall orders every peso of revenue.
> - **Section 2 (CFADS and coverage ratios):** building Cash Flow Available for Debt Service from operating cash flows, testing single-period coverage with DSCR (base, lock-up, and default covenants), and testing multi-period coverage with LLCR, PLCR, and the debt tail.
> - **Section 3 (Debt sizing, debt sculpting, and reserve accounts):** sizing senior debt under the binding minimum of a gearing cap and a DSCR cap, shaping repayments with debt sculpting against declining cash flows, and sizing a 6-month Debt Service Reserve Account (DSRA).
> - **Section 4 (Power Purchase Agreements and tariff mechanics):** how long-term PPAs and Philippine ERC Power Supply Agreements (PSAs) convert megawatts into bankable cash flows, two-part capacity and energy billing, fuel pass-through caps and heat-rate penalties, and Levelized Cost of Energy (LCOE).
> - **Section 5 (Public-Private Partnerships and concessions):** BOT, BOOT, BLT, and availability-payment structures, Philippine rules under the PPP Code (RA 11966), Viability Gap Funding (VGF) sizing, and concession handback reserves.
> - **Section 6 (Infrastructure valuation and downside risk):** comparing Project IRR (FCFF) against Equity IRR (FCFE), valuing amortizing debt with Adjusted Present Value (APV) instead of a fixed WACC, and running lender P50/P90 energy-yield stress tests.
> - **Worked examples:** fifteen, in pesos, using Philippine power-plant and infrastructure scales. Self-checks, the Solving Guide, and Appendices A to C close the pack.

**Sources.** Because this is an optional advanced topic outside the core board review texts, the theory follows standard project-finance and infrastructure references: Yescombe (*Principles of Project Finance*, 2nd ed.), Finnerty (*Project Financing*, 3rd ed.), Gatti (*Project Finance in Theory and Practice*, 3rd ed.), and the World Bank (*PPP Reference Guide*, v3), alongside Philippine regulatory conventions under Republic Act No. 11966 (the PPP Code of the Philippines) and Energy Regulatory Commission (ERC) Power Supply Agreement (PSA) tariff structures under RA 9136 (EPIRA). Worked examples are original engineering-economy problems built on those relations in pesos.

**How to read this pack.** Sections 1 and 5 are primarily structural and institutional, explaining how contracts, reserves, and concessions work before putting numbers on them. Sections 2, 3, 4, and 6 are quantitative and reuse the cash-flow notation of [[Time Value of Money, Interest and Cash Flow Equivalence]]: $P$, $F$, $A$, $i$, $n$, and factors $(X/Y,i,n)$. Section 4 connects directly to plant capacity factors and heat rates in [[Power Plant Economics]].

**Assumed background.** Financial statements, loan amortization, after-tax cost of debt $k_d = i_d(1-T)$, WACC, and MARR ([[Financial Accounting and Capital Financing]]); breakeven, sensitivity analysis, inflation-adjusted rates $i_f = i + f + i f$, and probability distributions ([[Replacement, Breakeven and Risk]]); present worth, annual worth, and IRR ([[Evaluating Engineering Alternatives]]); and straight-line depreciation and corporate income tax ([[Depreciation, Depletion and Taxes]]).

---

## 1. Non-recourse project finance and the Special Purpose Vehicle (SPV)

In [[Financial Accounting and Capital Financing]], a company borrows on the strength of its existing balance sheet: lenders look at the firm's total assets, existing profits, and debt-to-equity ratio across all of its factories. That model breaks down when a developer wants to build a P30 billion power plant or a P20 billion expressway whose cost exceeds the developer's own net worth. **Project finance** solves this by isolating the new asset inside a standalone legal company whose sole purpose is to build, own, and operate that one facility *(Yescombe, Ch. 1; Finnerty, Ch. 1)*.

### 1.1 Corporate finance vs. project finance

> [!info] Special Purpose Vehicle (SPV) and non-recourse debt
> A **Special Purpose Vehicle (SPV)** (also called the project company) is a newly formed legal entity created solely to own and operate a single infrastructure asset. **Non-recourse debt** is a loan to the SPV where senior lenders can claim repayment only from the SPV's cash flows and assets, with no legal claim against the parent sponsors' balance sheets if the project fails.
>
> In practice, most deals are **limited-recourse**: sponsors provide narrow, capped guarantees during construction (such as cost-overrun support) that fall away once the plant passes commercial operation performance tests.
>
> *(Yescombe, Ch. 1; Gatti, Ch. 1)*

Because lenders cannot seize the sponsor's other businesses if the plant stops running, they will not lend on vague market forecasts. Instead, they require the SPV's technical, construction, and revenue risks to be locked down by binding long-term contracts before a single peso of debt is drawn. Once those contracts make cash flows predictable, lenders accept much higher debt ratios (70 % to 85 % of total project cost) than corporate lenders allow for general industrial companies (30 % to 50 %).

| Feature | Corporate (balance-sheet) finance | Non-recourse project finance |
|---|---|---|
| Borrower | Existing operating company | Newly created standalone SPV |
| Lender collateral | All corporate assets and earnings | Only the project's contracts, accounts, and physical plant |
| Typical debt gearing | 30 % to 50 % | 70 % to 85 % (contracted power / availability PPP) |
| Loan tenor | 3 to 7 years | 10 to 20 years (matched to PPA or concession life) |
| Primary credit metric | Corporate debt/EBITDA and TIE | Project DSCR, LLCR, and PLCR |
| Transaction cost and speed | Low legal cost, fast closing | High legal/technical due diligence, 6 to 18 months |

> [!tip] Quick fact
> - **Non-recourse** restricts lenders' claim to the project's cash flows and assets while shielding the parent company's balance sheet.
> - **Limited-recourse** means parent sponsors backstop specific risks (usually construction completion), after which the loan becomes non-recourse.
> - High project leverage (70 % to 80 % debt) is possible only because long-term contracts replace general market risk with contracted cash flows.

### 1.2 The contractual web and risk allocation

A mechanical engineer working on a utility-scale power plant or bulk water facility rarely deals with the SPV as an abstract financial box. The SPV usually has almost no employees of its own; it is a legal hub that passes each physical risk to the counterparty best equipped to control it *(Yescombe, Ch. 6; Gatti, Ch. 3)*:

1. **Construction risk goes to the EPC contractor.** Under an **Engineering, Procurement, and Construction (EPC)** turnkey contract, one contractor agrees to deliver a working plant for a **fixed lump-sum price** by a guaranteed **Commercial Operation Date (COD)**. If the contractor is late, it pays **Delay Liquidated Damages (DLDs)** sized to cover the SPV's lost revenue and extra interest. If the plant fails to meet its guaranteed net power output or heat rate during acceptance testing, the contractor pays **Performance Liquidated Damages (PLDs)** sized to buy down the senior debt so coverage ratios stay intact.
2. **Operating and maintenance risk goes to the O&M operator.** An Operations and Maintenance agreement sets a fixed annual fee plus variable fees, backed by availability guarantees and heat-rate penalties.
3. **Revenue and price risk go to the offtaker.** A long-term **Power Purchase Agreement (PPA)** or **Power Supply Agreement (PSA)** commits a creditworthy utility or distribution company to buy capacity or energy on a preset tariff formula (Section 4).
4. **Fuel supply and price risk go to the fuel supplier or pass through to the offtaker.** A Fuel Supply Agreement (FSA) secures fuel volume and quality, while the PPA passes fuel price swings through to the buyer up to an efficiency cap.

![[pf-01-spv-structure.webp|540]]
*Fig. 1. Contractual web of a ring-fenced power plant SPV showing capital flows (top) and risk-allocating operating contracts (left, bottom, right).*

### 1.3 Sources and uses, IDC, and the cash flow waterfall

Before financial close, the financial model balances **Uses of Funds** (everything spent to reach COD) against **Sources of Funds** (debt and equity raised). A large plant takes 1 to 4 years to build, and lenders charge interest on the loan balance already drawn during construction. Because the plant earns zero revenue while being built, that interest cannot be paid from operations; it is capitalized into the project cost as **Interest During Construction (IDC)** *(Yescombe, Ch. 9)*.

> [!info] Interest During Construction (IDC) and circularity
> **Interest During Construction (IDC)** is the interest accrued on drawn construction debt prior to Commercial Operation Date (COD), funded as part of total project uses. Because total debt $D$ depends on total uses (through the gearing ratio $w_d = D/\text{Uses}$), and IDC plus upfront financing fees depend on $D$, total uses and debt satisfy a linear equation that is solved algebraically or by iteration.
>
> For a uniform drawdown over a 1-year construction period at annual interest rate $i_d$, the average debt balance is approximately $0.5 D$, so $\text{IDC} \approx 0.5 i_d D$.
>
> *(Yescombe, Ch. 9; Finnerty, Ch. 8)*

> [!example] Worked Example 1. Sources and uses with Interest During Construction (IDC)
> A 50 MW solar PV project in Luzon has a fixed-price EPC contract of P2,400M (P48M/MW) plus P180M in land, permitting, and development costs. Construction takes 1 year with uniform loan drawdown. Senior debt is sized at 70 % of total project uses, carries an annual interest rate of $i_d = 8\ \%$, and charges a 1.5 % upfront arrangement fee on the committed debt amount. Find total uses of funds, IDC, upfront fee, senior debt, and sponsor equity.
>
> **Basis.** Original board-style project finance example; 1-year uniform drawdown gives average balance $0.5 D$; no cash-funded DSRA at COD.
>
> **Base physical and development cost:**
> $$\text{Base Cost} = 2{,}400 + 180 = \text{PHP } 2{,}580.00\text{M}$$
>
> **Express financing uses as a fraction of total debt $D$:**
> $$\text{Upfront Fee} = 0.015 D$$
> $$\text{IDC} = 0.5(0.08)D = 0.040 D$$
> $$\text{Total Financing Uses} = (0.015 + 0.040)D = 0.055 D$$
>
> **Solve the uses-debt circularity ($D = 0.70 U$ where $U$ is total uses):**
> $$U = 2{,}580 + 0.055(0.70 U) = 2{,}580 + 0.0385 U$$
> $$0.9615 U = 2{,}580 \implies U = \frac{2{,}580}{0.9615} = \text{PHP } 2{,}683.31\text{M}$$
>
> **Compute sources and financing line items:**
> $$D = 0.70(2{,}683.31) = \text{PHP } 1{,}878.32\text{M}$$
> $$\text{Equity} = 0.30(2{,}683.31) = \text{PHP } 804.99\text{M}$$
> $$\text{Upfront Fee} = 0.015(1{,}878.32) = \text{PHP } 28.17\text{M}$$
> $$\text{IDC} = 0.040(1{,}878.32) = \text{PHP } 75.13\text{M}$$
>
> Check: $2{,}580.00 + 28.17 + 75.13 = 2{,}683.30\text{M}$ (matches $U$ within rounding).
>
> > [!success] Answer
> > **Total Uses = P2,683.31M** (EPC & development P2,580.00M, IDC P75.13M, upfront fee P28.17M), funded by **P1,878.32M senior debt** and **P804.99M sponsor equity**.

Once the plant reaches COD and starts collecting PPA checks, lenders do not let the SPV spend revenue freely. Every peso enters a controlled bank account and flows down a strict legal priority list called the **cash flow waterfall** *(Yescombe, Ch. 13; Gatti, Ch. 6)*:

1. Operating and maintenance expenses (O&M, fuel, insurance, land lease).
2. Cash taxes and statutory fees.
3. Senior debt interest and fees.
4. Scheduled senior debt principal repayment.
5. Reserve account top-ups: Debt Service Reserve Account (DSRA) and Major Maintenance Reserve Account (MMRA).
6. Cash sweeps or subordinated debt service (if triggered by covenants).
7. **Equity distributions (dividends)**, paid only if every senior tier is funded and coverage covenants pass.

> [!example] Worked Example 2. Annual cash flow waterfall and equity distribution
> In Operating Year 3, a geothermal SPV collects P520M in PPA revenue. Annual O&M and steam-field operating expenses total P115M, and cash income tax is P38M. Scheduled senior debt service consists of P135M in interest and P110M in principal. The credit agreement requires a P15M top-up to the DSRA and a P12M contribution to the Major Maintenance Reserve Account (for turbine overhaul). Find CFADS, DSCR, and the maximum cash available for equity distribution.
>
> **Basis.** Standard project finance waterfall priority; no cash sweep triggered.
>
> **Cash Flow Available for Debt Service (CFADS):**
> $$\text{CFADS} = 520 - 115 - 38 = \text{PHP } 367.00\text{M}$$
>
> **Total senior debt service and DSCR:**
> $$\text{DS} = 135 + 110 = \text{PHP } 245.00\text{M}$$
> $$\text{DSCR} = \frac{367.00}{245.00} = 1.498 \approx 1.50\text{x}$$
>
> **Cash remaining after debt service and reserve top-ups:**
> $$\text{After Debt Service} = 367.00 - 245.00 = \text{PHP } 122.00\text{M}$$
> $$\text{Equity Distribution} = 122.00 - 15.00 - 12.00 = \text{PHP } 95.00\text{M}$$
>
> > [!success] Answer
> > **CFADS = P367.00M**, **DSCR = 1.50x**, and **maximum equity distribution = P95.00M**.

![[pf-02-cash-waterfall.webp|540]]
*Fig. 2. Annual cash flow waterfall for Example 2, stepping down from P520M gross revenue to P367M CFADS and P95M residual equity dividend.*

---

## 2. Cash flow available for debt service (CFADS) and coverage ratios

In [[Financial Accounting and Capital Financing]], corporate solvency was checked using **Times Interest Earned (TIE)**, which divides EBIT by interest alone. Project lenders do not use TIE because a project loan must be repaid in full from project cash before the PPA expires: lenders need to know whether actual operating cash covers both **interest and scheduled principal** in every single period and over the entire life of the loan *(Yescombe, Ch. 13; Gatti, Ch. 5)*.

### 2.1 Building CFADS from operating cash flows

> [!info] Cash Flow Available for Debt Service (CFADS)
> **CFADS** is the net cash generated by the project's operations in a period that is legally available to pay senior debt interest and principal:
>
> Formula: $\text{CFADS}_t = \text{Revenue}_t - \text{OpEx}_t - \text{Maintenance CapEx}_t - \text{Cash Taxes}_t - \Delta \text{Working Capital}_t$
>
> Units: pesos per period (typically PHP million/year or per quarter).
>
> *(Yescombe, Ch. 13; Finnerty, Ch. 6)*

Notice what is **excluded** from CFADS:
- **Depreciation and amortization** are non-cash accounting charges. They do not subtract cash directly, but they lower taxable income (EBT) and therefore reduce **Cash Taxes**, which increases CFADS through the depreciation tax shield ([[Depreciation, Depletion and Taxes]]).
- **Senior interest and principal** are the debt obligations being tested, so they sit in the denominator of the coverage ratio rather than inside CFADS.
- **Financing inflows and reserve releases** are generally excluded from operating CFADS when testing base-case coverage, because a healthy project must service debt from recurring operations rather than by draining savings.

> [!tip] Quick fact
> - Unlike corporate **EBITDA**, **CFADS** is measured **after** cash taxes, routine maintenance CapEx, and working-capital changes.
> - Depreciation never leaves the bank account, so it is **not** subtracted in CFADS, yet it **does** enter the tax calculation that determines Cash Taxes.
> - Interest expense is deductible for income tax, so higher interest lowers Cash Taxes and slightly raises CFADS.

### 2.2 Single-period coverage: DSCR, lock-up, and default

> [!info] Debt Service Coverage Ratio (DSCR)
> The **Debt Service Coverage Ratio (DSCR)** measures how many times a single period's operating cash flow covers that period's total senior debt service (interest plus scheduled principal):
>
> Formula: $\text{DSCR}_t = \frac{\text{CFADS}_t}{\text{Interest}_t + \text{Principal}_t} = \frac{\text{CFADS}_t}{\text{DS}_t}$
>
> Units: dimensionless ratio, written with an "x" suffix (for example, $1.35\text{x}$).
>
> *(Yescombe, Ch. 13; Gatti, Ch. 5)*

Lenders embed three distinct DSCR thresholds into the loan agreement:

| Covenant level | Typical contracted power range | What happens if breached |
|---|---|---|
| **Base-case sizing DSCR** | 1.20x to 1.40x (renewables / availability PPP); 1.30x to 1.50x (thermal); 1.50x to 2.00x (merchant / toll volume) | Determines the maximum loan amount lenders will commit at financial close |
| **Distribution lock-up (cash trap)** | 1.10x to 1.20x | Equity dividends are frozen; surplus cash stays in a retention account or prepays debt |
| **Event of default** | 1.00x to 1.05x | Lenders can accelerate the loan, step in, and take control of the SPV |

> [!example] Worked Example 3. Computing CFADS and DSCR with a depreciation tax shield
> A contracted biomass power plant generates P480M in annual revenue, incurs P95M in O&M expenses, and spends P10M on routine maintenance CapEx (no working capital change). Annual straight-line depreciation is P120M, senior interest is P110M, scheduled principal repayment is P90M, and the corporate income tax rate is $T = 25\ \%$. Compute EBITDA, Cash Taxes, CFADS, and DSCR.
>
> **Basis.** Original board-style problem; Philippine corporate income tax rate $T = 25\ \%$ (CREATE Act, RA 11534).
>
> **Income statement down to taxable income (EBT):**
> $$\text{EBITDA} = 480.00 - 95.00 = \text{PHP } 385.00\text{M}$$
> $$\text{EBIT} = 385.00 - 120.00 = \text{PHP } 265.00\text{M}$$
> $$\text{EBT} = 265.00 - 110.00 = \text{PHP } 155.00\text{M}$$
> $$\text{Cash Taxes} = 0.25(155.00) = \text{PHP } 38.75\text{M}$$
>
> **CFADS and total debt service:**
> $$\text{CFADS} = 480.00 - 95.00 - 10.00 - 38.75 = \text{PHP } 336.25\text{M}$$
> $$\text{DS} = 110.00 + 90.00 = \text{PHP } 200.00\text{M}$$
>
> **DSCR:**
> $$\text{DSCR} = \frac{336.25}{200.00} = 1.681\text{x}$$
>
> Check via Net Income: $\text{NI} = 155.00 - 38.75 = 116.25\text{M}$; adding back non-cash depreciation (P120M) and interest (P110M) and subtracting maintenance CapEx (P10M) gives $116.25 + 120.00 + 110.00 - 10.00 = \text{PHP } 336.25\text{M}$.
>
> > [!success] Answer
> > **EBITDA = P385.00M**, **Cash Taxes = P38.75M**, **CFADS = P336.25M**, and **DSCR = 1.68x**.

### 2.3 Multi-period coverage: LLCR, PLCR, and the debt tail

A single-period DSCR can look weak in one year (say, during a scheduled major turbine overhaul) even when the plant easily repays its loan over time. Conversely, a strong Year 1 DSCR hides a looming drop in cash flow in Year 8 when a tax holiday expires. Lenders therefore pair DSCR with two present-worth ratios discounted at the **senior debt interest rate $i_d$** *(Yescombe, Ch. 13; Finnerty, Ch. 6)*.

> [!info] Loan Life Coverage Ratio (LLCR) and Project Life Coverage Ratio (PLCR)
> The **Loan Life Coverage Ratio (LLCR)** compares the present value of all future CFADS over the remaining **loan tenor** $n_{\text{loan}}$ (discounted at the debt rate $i_d$) against the senior debt balance currently outstanding $D_0$:
>
> Formula: $\text{LLCR} = \frac{\sum_{t=1}^{n_{\text{loan}}} \text{CFADS}_t (P/F, i_d, t)}{D_0}$
>
> The **Project Life Coverage Ratio (PLCR)** extends the numerator over the entire remaining **project or PPA life** $n_{\text{proj}}$:
>
> Formula: $\text{PLCR} = \frac{\sum_{t=1}^{n_{\text{proj}}} \text{CFADS}_t (P/F, i_d, t)}{D_0}$
>
> The **debt tail** is the unencumbered operating period after final loan maturity, $n_{\text{tail}} = n_{\text{proj}} - n_{\text{loan}}$ (typically 2 to 5 years for contracted power plants).
>
> *(Yescombe, Ch. 13; Gatti, Ch. 5)*

Why do lenders demand a debt tail? If a major equipment failure or grid outage forces the SPV to reschedule missed principal payments, the debt tail gives the lenders 2 to 5 extra years of contracted PPA cash flows to recover the remaining balance without losing principal. Notice also an exact identity: when CFADS is constant and debt is repaid as a level annuity over $n_{\text{loan}}$ at rate $i_d$, $\text{LLCR} = \text{DSCR}$ identically, because $D_0 = \text{DS} \cdot (P/A, i_d, n_{\text{loan}})$.

> [!example] Worked Example 4. LLCR, PLCR, and debt tail on a 12-year loan inside a 15-year PPA
> A hydro project holds a 15-year PPA that produces a constant annual CFADS of P320M. Senior debt at COD is P1,800M, carrying an 8 % annual interest rate with a 12-year level-annuity repayment schedule. Compute the debt tail, annual debt service, DSCR, LLCR, and PLCR.
>
> **Basis.** Original board-style example; discount rate for LLCR and PLCR is the senior debt rate $i_d = 8\ \%$.
>
> **Debt tail:**
> $$n_{\text{tail}} = 15 - 12 = 3\text{ years}$$
>
> **Present-worth annuity factors at $i_d = 8\ \%$:**
> $$(P/A, 8\ \%, 12) = \frac{1 - (1.08)^{-12}}{0.08} = 7.5361$$
> $$(P/A, 8\ \%, 15) = \frac{1 - (1.08)^{-15}}{0.08} = 8.5595$$
>
> **LLCR and PLCR:**
> $$\text{PV}(\text{CFADS}_{1..12}) = 320.00(7.5361) = \text{PHP } 2{,}411.54\text{M}$$
> $$\text{LLCR} = \frac{2{,}411.54}{1{,}800.00} = 1.340\text{x}$$
> $$\text{PV}(\text{CFADS}_{1..15}) = 320.00(8.5595) = \text{PHP } 2{,}739.03\text{M}$$
> $$\text{PLCR} = \frac{2{,}739.03}{1{,}800.00} = 1.522\text{x}$$
>
> **Level annual debt service and DSCR check:**
> $$\text{DS} = \frac{1{,}800.00}{7.5361} = \text{PHP } 238.85\text{M/yr}$$
> $$\text{DSCR} = \frac{320.00}{238.85} = 1.340\text{x}$$
>
> > [!success] Answer
> > **Debt tail = 3 years**, **DS = P238.85M/yr**, **DSCR = 1.34x**, **LLCR = 1.34x**, and **PLCR = 1.52x**.

![[pf-03-dscr-llcr-tail.webp|540]]
*Fig. 3. Annual CFADS and level senior debt service for Example 4 (1.34x coverage over Years 1 to 12; 3-year debt tail raises PLCR to 1.52x).*

---

## 3. Debt sizing, debt sculpting, and reserve accounts

When sponsors ask a bank how much it will lend to a new plant, the bank does not pick a round percentage on faith. It runs two independent caps and lends the **smaller** of the two *(Yescombe, Ch. 13; Gatti, Ch. 5)*.

### 3.1 The dual debt-sizing constraint

1. **Maximum gearing (leverage) cap:** Lenders require sponsors to keep enough equity "skin in the game" (typically 20 % to 30 %) so sponsors stay committed during construction and operations:
   $$D_{\text{gearing}} = w_{d,\max} \cdot \text{Total Project Cost}$$
2. **Cash-flow (DSCR) cap:** The maximum debt service the project can afford in period $t$ is $\text{CFADS}_t / \text{DSCR}_{\text{target}}$. Discounting those maximum debt service payments at the loan interest rate $i_d$ gives the cash-flow-constrained debt capacity $D_{\text{DSCR}}$. For constant CFADS and a level-annuity loan over $n$ years:
   $$D_{\text{DSCR}} = \left(\frac{\text{CFADS}}{\text{DSCR}_{\text{target}}}\right)(P/A, i_d, n)$$
3. **Binding senior debt:**
   $$D_{\max} = \min\left(D_{\text{gearing}},\ D_{\text{DSCR}}\right)$$

> [!example] Worked Example 5. Dual debt sizing (gearing cap vs. DSCR cap)
> A P3,000M wind farm generates a constant base-case CFADS of P360M/yr. Lenders impose a maximum gearing of 75 % and a minimum sizing DSCR of 1.30x on a 12-year level-annuity loan at $i_d = 8.5\ \%$. Determine the binding senior debt amount, actual gearing, and required sponsor equity.
>
> **Basis.** Original board-style problem; level-annuity repayment over $n = 12$ years.
>
> **Constraint 1 (Gearing cap):**
> $$D_{\text{gearing}} = 0.75(3{,}000.00) = \text{PHP } 2{,}250.00\text{M}$$
>
> **Constraint 2 (DSCR cash-flow cap):**
> $$\text{DS}_{\max} = \frac{360.00}{1.30} = \text{PHP } 276.92\text{M/yr}$$
> $$(P/A, 8.5\ \%, 12) = \frac{1 - (1.085)^{-12}}{0.085} = 7.3447$$
> $$D_{\text{DSCR}} = 276.92(7.3447) = \text{PHP } 2{,}033.91\text{M}$$
>
> **Binding debt and sponsor equity:**
> $$D_{\max} = \min(2{,}250.00,\ 2{,}033.91) = \text{PHP } 2{,}033.91\text{M}$$
> $$\text{Actual Gearing} = \frac{2{,}033.91}{3{,}000.00} = 67.80\ \%$$
> $$\text{Sponsor Equity} = 3{,}000.00 - 2{,}033.91 = \text{PHP } 966.09\text{M}$$
>
> > [!success] Answer
> > The **DSCR constraint binds**: **maximum senior debt = P2,033.91M** (67.80 % gearing) and **sponsor equity = P966.09M**.

### 3.2 Level annuity, equal principal, and debt sculpting

In [[Financial Accounting and Capital Financing]], loans followed either a **level-payment (mortgage-style) annuity** or **equal-principal repayment**. Both schedules are rigid: if a solar plant's CFADS declines slightly each year due to 0.5 %/yr module degradation and rising O&M, a level-annuity loan must be capped by the **weakest year** (the final year) so that DSCR never drops below the covenant. That wastes debt capacity in every earlier year.

**Debt sculpting** removes that waste by tailoring each period's debt service directly to that period's CFADS *(Yescombe, Ch. 13; Gatti, Ch. 5)*:

> [!info] Debt sculpting
> **Debt sculpting** sets each period's total debt service equal to that period's CFADS divided by the constant target DSCR:
>
> Formula: $\text{DS}_t = \frac{\text{CFADS}_t}{\text{DSCR}_{\text{target}}}, \qquad D_{\text{sculpt}} = \sum_{t=1}^{n} \text{DS}_t (P/F, i_d, t)$
>
> In each period $t$, interest is $I_t = i_d B_{t-1}$ and sculpted principal repayment is $\text{Prin}_t = \text{DS}_t - I_t$, which automatically drives the ending balance $B_n$ to exactly zero.
>
> *(Yescombe, Ch. 13; Finnerty, Ch. 8)*

> [!tip] Quick fact
> - **Equal-principal loans** have the heaviest debt service in Year 1, which often limits debt capacity on ramping infrastructure projects (like toll roads).
> - **Level-annuity loans** are constrained by the single lowest CFADS year.
> - **Sculpted loans** keep DSCR flat at the target in every period. That raises debt capacity (and Equity IRR) without violating covenants.

> [!example] Worked Example 6. Sculpted debt schedule vs. level annuity
> A 5-year project finance tranche (shortened for hand verification) has declining annual CFADS of P260M, P255M, P250M, P244M, and P238M due to equipment degradation and O&M escalation. Lenders require a target DSCR of 1.30x at $i_d = 8\ \%$. Compute the maximum sculpted debt, build the 5-year sculpted amortization table, and compare it against a level-annuity loan constrained by Year 5.
>
> **Basis.** Original board-style problem; annual compounding at $i_d = 8\ \%$.
>
> **Step 1. Sculpted debt service $\text{DS}_t = \text{CFADS}_t / 1.30$ and present value at 8 %:**
> - Year 1: $\text{DS}_1 = 260/1.30 = 200.00\text{M}$; $\text{PV}_1 = 200.00 / 1.08^1 = 185.19\text{M}$
> - Year 2: $\text{DS}_2 = 255/1.30 = 196.15\text{M}$; $\text{PV}_2 = 196.15 / 1.08^2 = 168.17\text{M}$
> - Year 3: $\text{DS}_3 = 250/1.30 = 192.31\text{M}$; $\text{PV}_3 = 192.31 / 1.08^3 = 152.66\text{M}$
> - Year 4: $\text{DS}_4 = 244/1.30 = 187.69\text{M}$; $\text{PV}_4 = 187.69 / 1.08^4 = 137.96\text{M}$
> - Year 5: $\text{DS}_5 = 238/1.30 = 183.08\text{M}$; $\text{PV}_5 = 183.08 / 1.08^5 = 124.60\text{M}$
>
> $$D_{\text{sculpt}} = 185.19 + 168.17 + 152.66 + 137.96 + 124.60 = \text{PHP } 768.57\text{M}$$
>
> **Step 2. Sculpted amortization schedule (PHP million):**
>
> | Year | CFADS | Sculpted DS | Beg. Balance | Interest (8 %) | Principal | End Balance | DSCR |
> |---|---:|---:|---:|---:|---:|---:|---:|
> | 1 | 260.00 | 200.00 | 768.57 | 61.49 | 138.51 | 630.06 | 1.30x |
> | 2 | 255.00 | 196.15 | 630.06 | 50.40 | 145.75 | 484.31 | 1.30x |
> | 3 | 250.00 | 192.31 | 484.31 | 38.74 | 153.56 | 330.75 | 1.30x |
> | 4 | 244.00 | 187.69 | 330.75 | 26.46 | 161.23 | 169.52 | 1.30x |
> | 5 | 238.00 | 183.08 | 169.52 | 13.56 | 169.52 | 0.00 | 1.30x |
>
> **Step 3. Compare with a level-annuity loan capped by Year 5 ($\text{DS}_{\text{level}} = 183.08\text{M}$):**
> $$D_{\text{level}} = 183.08(P/A, 8\ \%, 5) = 183.08(3.9927) = \text{PHP } 730.97\text{M}$$
> $$\text{Extra Debt Unlocked} = 768.57 - 730.97 = \text{PHP } 37.60\text{M}\ (+5.14\ \%)$$
>
> > [!success] Answer
> > **Sculpted senior debt = P768.57M**, which adds **P37.60M (+5.14 %)** in debt capacity over a level-annuity loan (P730.97M) at a flat **1.30x** DSCR.

![[pf-04-debt-sculpting.webp|540]]
*Fig. 4. Sculpted debt service vs. level-annuity debt service against declining CFADS (Example 6); shaded area marks the extra debt capacity.*

### 3.3 Reserve accounts: DSRA and MMRA

Even a well-contracted power plant can suffer a 3-month forced outage after a transformer fault or a delayed utility receivable. Because an SPV has no parent company checkbook to draw on, lenders require dedicated liquidity buffers *(Yescombe, Ch. 13)*:

> [!info] Debt Service Reserve Account (DSRA) and Major Maintenance Reserve Account (MMRA)
> - **DSRA:** A ring-fenced cash account (or standby Letter of Credit) sized to cover the next **6 months** (sometimes 3 to 12 months) of scheduled senior debt interest and principal. If operating cash falls short in a bad quarter, the SPV draws from the DSRA to avoid defaulting on the loan, then refills the DSRA from the waterfall before any equity dividends resume.
> - **MMRA (or MRA):** A dedicated sinking fund built over operating years to pay for periodic heavy overhauls (for example, gas turbine hot-gas-path inspections every 4 years or battery inverter replacements in Year 10) so lumpy CapEx does not crash that year's DSCR.
>
> *(Yescombe, Ch. 13; Gatti, Ch. 6)*

> [!example] Worked Example 7. Sizing a 6-month DSRA: cash funding vs. letter of credit
> In Example 5, the wind farm's binding annual debt service is P276.92M/yr and sponsor equity before reserves is P966.09M. Lenders require a 6-month forward DSRA at COD. Compute (a) the required DSRA balance, (b) total sponsor equity if the DSRA is funded in cash by sponsors, and (c) the annual fee if sponsors instead post a standby Letter of Credit (LC) priced at 1.25 %/yr.
>
> **Basis.** Continuation of Example 5; 6 months = 0.50 year of annual debt service.
>
> **(a) Required 6-month DSRA balance:**
> $$\text{DSRA} = 0.50 \times 276.92 = \text{PHP } 138.46\text{M}$$
>
> **(b) Sponsor equity with cash-funded DSRA:**
> $$\text{Total Equity} = 966.09 + 138.46 = \text{PHP } 1{,}104.55\text{M}$$
>
> **(c) Annual standby LC fee (keeps cash equity at P966.09M):**
> $$\text{Annual LC Fee} = 0.0125 \times 138.46 = \text{PHP } 1.73\text{M/yr}$$
>
> > [!success] Answer
> > **6-month DSRA = P138.46M**; cash funding raises upfront equity to **P1,104.55M**, whereas a standby LC avoids the cash lockup for **P1.73M/yr**.

---

## 4. Power Purchase Agreements (PPAs) and electricity tariff mechanics

For a power plant, the **Power Purchase Agreement (PPA)** (known in the Philippines as a **Power Supply Agreement, PSA**, when signed with a distribution utility or electric cooperative and regulated by the Energy Regulatory Commission under RA 9136, EPIRA) is the revenue engine that makes non-recourse debt possible. Without a PPA, a plant sells into the Wholesale Electricity Spot Market (WESM), where hourly clearing prices fluctuate sharply and lenders cut debt capacity or refuse to lend *(Yescombe, Ch. 7; ERC PSA guidelines)*.

### 4.1 What a PPA / PSA does: take-or-pay vs. take-and-pay

A PPA defines four commercial terms that map directly to mechanical engineering plant parameters:
- **Contracted Capacity ($P_{\text{contract}}$, in kW or MW):** the guaranteed net dependable output the plant must keep ready for dispatch.
- **Payment structure:**
  - **Take-or-pay (availability-based, standard for dispatchable thermal/hydro/geothermal PSAs):** the offtaker pays the fixed capacity charge as long as the plant is *available* to run, even if the grid does not dispatch it.
  - **Take-and-pay (energy-only, standard for solar and wind PPAs):** the offtaker pays a single flat or escalated PHP/kWh rate only for net energy actually metered and delivered, while carrying curtailment-compensation clauses if the grid refuses available renewable power.
- **Guaranteed Availability and Outage Allowances:** typical PSAs grant an annual scheduled maintenance allowance (for example, 15 to 30 days/yr) and a forced outage cap; outages beyond the cap trigger availability deductions or replacement-power penalties.
- **Fuel and Efficiency Caps:** in dispatchable Philippine thermal PSAs, actual fuel cost is a **pass-through** to the utility only up to a contracted **specific fuel consumption cap** (kg coal/kWh or L fuel oil/kWh, equivalently a guaranteed net plant heat rate in kJ/kWh).

### 4.2 Two-part Philippine PSA tariff structure

In Philippine ERC-approved thermal PSAs, the monthly pre-VAT bill separates **fixed costs** (paid per contracted kW per month) from **variable costs** (paid per delivered kWh) *(ERC PSA Tariff Methodology)*:

> [!info] Two-part PSA billing equation
> $$\text{Monthly Bill}_{\text{pre-VAT}} = \underbrace{(\text{CRF} + \text{FOM}) \cdot P_{\text{contract}}}_{\text{Fixed Charge (PHP/mo)}} + \underbrace{(\text{VOM} + \text{Fuel Rate}) \cdot E_{\text{month}}}_{\text{Variable Charge (PHP/mo)}}$$
>
> where $\text{CRF}$ is the Capital Recovery Fee (PHP/kW-mo), $\text{FOM}$ is Fixed O&M (PHP/kW-mo), $\text{VOM}$ is Variable O&M (PHP/kWh), $P_{\text{contract}}$ is contracted capacity (kW), and $E_{\text{month}}$ is net metered energy (kWh). The capped pass-through fuel rate is:
>
> $$\text{Fuel Rate} = \min\left(\text{SFC}_{\text{actual}},\ \text{SFC}_{\text{cap}}\right) \times p_{\text{fuel}}$$
>
> *(ERC Notice of Commission Action SCM 03-2025, pp. 7-8; Yescombe, Ch. 7)*

Because the fixed charge is spread over whatever energy $E_{\text{month}} = P_{\text{contract}} \cdot h_{\text{month}} \cdot \text{CF}$ is dispatched, the **average rate per kWh** drops sharply as the plant's monthly capacity factor ($\text{CF}$) rises:
$$\text{Average Rate (PHP/kWh)} = \frac{\text{CRF} + \text{FOM}}{h_{\text{month}} \cdot \text{CF}} + \text{VOM} + \text{Fuel Rate}$$

> [!example] Worked Example 8. Monthly Philippine PSA billing for a 50 MW coal plant
> A 50 MW ($50{,}000\text{ kW}$) coal-fired plant supplies a distribution utility under an ERC-approved PSA with $\text{CRF} = \text{P650/kW-mo}$, $\text{FOM} = \text{P280/kW-mo}$, and $\text{VOM} = \text{P0.25/kWh}$. Fuel is a pass-through subject to a specific fuel consumption cap of $0.58\text{ kg/kWh}$ (or actual, whichever is lower). In a 720-hour month, the plant delivers $28.8\text{ GWh}$ ($28{,}800{,}000\text{ kWh}$) at an actual coal consumption of $0.56\text{ kg/kWh}$ and delivered coal price of $\text{P6.20/kg}$. Find the capacity factor, pre-VAT monthly bill, average pre-VAT rate per kWh, and total invoice including 12 % VAT.
>
> **Basis.** Standard Philippine ERC two-part PSA billing; 12 % Value Added Tax (VAT).
>
> **Capacity factor:**
> $$\text{CF} = \frac{28{,}800{,}000\text{ kWh}}{50{,}000\text{ kW} \times 720\text{ h}} = 0.800 = 80.0\ \%$$
>
> **Fixed monthly charge (CRF + FOM):**
> $$\text{Fixed Charge} = (650 + 280)\frac{\text{PHP}}{\text{kW}\cdot\text{mo}} \times 50{,}000\text{ kW} = \text{PHP } 46.500\text{M}$$
>
> **Variable O&M charge:**
> $$\text{VOM Charge} = 0.25\frac{\text{PHP}}{\text{kWh}} \times 28{,}800{,}000\text{ kWh} = \text{PHP } 7.200\text{M}$$
>
> **Pass-through fuel charge (actual $0.56 \le 0.58$ cap, so actual applies):**
> $$\text{Fuel Rate} = 0.56\frac{\text{kg}}{\text{kWh}} \times 6.20\frac{\text{PHP}}{\text{kg}} = \text{PHP } 3.4720/\text{kWh}$$
> $$\text{Fuel Charge} = 3.4720 \times 28{,}800{,}000 = \text{PHP } 99.994\text{M}$$
>
> **Totals and average pre-VAT rate:**
> $$\text{Pre-VAT Bill} = 46.500 + 7.200 + 99.994 = \text{PHP } 153.694\text{M}$$
> $$\text{Average Pre-VAT Rate} = \frac{153{,}694{,}000\text{ PHP}}{28{,}800{,}000\text{ kWh}} = \text{PHP } 5.3366/\text{kWh}$$
> $$\text{VAT (12 \%)} = 0.12(153.694) = \text{PHP } 18.443\text{M}$$
> $$\text{Total Invoice} = 153.694 + 18.443 = \text{PHP } 172.137\text{M}$$
>
> > [!success] Answer
> > **CF = 80.0 %**, **Pre-VAT Monthly Bill = P153.694M** (**P5.3366/kWh** average), and **Total Invoice with 12 % VAT = P172.137M**.

![[pf-05-ppa-tariff-stack.webp|540]]
*Fig. 5. Two-part Philippine PSA average pre-VAT tariff vs. monthly capacity factor (Example 8); fixed CRF and FOM dilute per kWh as utilization rises.*

### 4.3 Escalation, foreign-exchange indexation, and heat-rate penalties

Operating costs inflate over a 15- to 25-year PSA, and imported turbines or USD-denominated loans expose the SPV to exchange-rate swings. To keep CFADS aligned with real costs, PSAs index FOM and VOM annually to local and foreign consumer price indices (CPI) and the PHP/USD exchange rate, while fixed PHP debt service (inside CRF) stays unescalated. This links directly to the inflation-adjusted discount rate $i_f = i + f + i f$ in [[Replacement, Breakeven and Risk]].

From a mechanical engineering standpoint, the **fuel consumption cap** is where plant thermodynamics hits project finance directly. If condenser fouling, boiler slagging, or turbine blade erosion raises the plant's actual specific fuel consumption above $\text{SFC}_{\text{cap}}$, the utility refuses to pay for the extra fuel. Every excess kilogram of coal comes straight out of the SPV's CFADS.

> [!example] Worked Example 9. Heat-rate degradation penalty under a capped fuel pass-through
> Suppose condenser tube fouling degrades the 50 MW coal plant of Example 8 so that its actual coal consumption rises to $0.63\text{ kg/kWh}$ while the PSA cap stays at $0.58\text{ kg/kWh}$ (at the same $28.8\text{ GWh/mo}$ output and P6.20/kg coal price). Compute the unrecovered monthly and annualized fuel cost absorbed by the SPV.
>
> **Basis.** Continuation of Example 8; actual $\text{SFC} > \text{SFC}_{\text{cap}}$, so billing is capped at $0.58\text{ kg/kWh}$.
>
> **Excess specific fuel consumption:**
> $$\Delta \text{SFC} = 0.63 - 0.58 = 0.05\text{ kg/kWh}$$
>
> **Unrecovered monthly fuel cost:**
> $$\text{Monthly Penalty} = 0.05\frac{\text{kg}}{\text{kWh}} \times 6.20\frac{\text{PHP}}{\text{kg}} \times 28{,}800{,}000\text{ kWh} = \text{PHP } 8.928\text{M/mo}$$
>
> **Annualized CFADS loss (if uncorrected for 12 months):**
> $$\text{Annual Loss} = 12 \times 8.928 = \text{PHP } 107.14\text{M/yr}$$
>
> > [!success] Answer
> > The SPV absorbs **P8.928M/month** (**P107.14M/year** annualized) in unrecovered fuel cost, directly eroding DSCR and equity dividends.

### 4.4 Levelized Cost of Energy (LCOE) and breakeven PPA tariff

To compare two plants with different capital costs, fuel costs, and lifetimes (say, solar PV vs. combined-cycle gas), engineers combine lifetime costs and lifetime energy into a single constant unit price: the **Levelized Cost of Energy (LCOE)**. Mathematically, LCOE is the exact constant tariff $p_{\text{LCOE}}$ at which the present value of lifetime energy revenue equals the present value of lifetime costs ($\text{NPV} = 0$ at discount rate $r$) *(Blank & Tarquin; Yescombe, Ch. 7)*:

> [!info] Levelized Cost of Energy (LCOE)
> $$\text{LCOE} = \frac{\text{CapEx}_0 + \sum_{t=1}^{n} (\text{O\&M}_t + \text{Fuel}_t)(P/F, r, t)}{\sum_{t=1}^{n} E_t (P/F, r, t)}$$
>
> Units: PHP/kWh (or USD/MWh). Notice that **energy $E_t$ in the denominator must also be discounted at rate $r$**; this follows algebraically from setting $\sum p_{\text{LCOE}} E_t (1+r)^{-t} = \text{PV}(\text{Costs})$.
>
> *(Yescombe, Ch. 7; NREL Standard LCOE Formulation)*

> [!tip] Quick fact
> - Always **discount the energy denominator** $E_t$ at the same rate $r$ used for costs. Dividing PV(Costs) by *undiscounted* total kWh is a classic error that understates LCOE by 40 % to 60 % on 25-year projects.
> - Use **real** (inflation-free) discount rate $r$ with real constant costs to get a real LCOE, or nominal $i_f$ with escalated costs to get a nominal levelized PPA tariff. Never mix real and nominal terms ([[Replacement, Breakeven and Risk]]).

> [!example] Worked Example 10. LCOE and breakeven PPA tariff for a 50 MW solar plant
> A 50 MW solar PV plant has an installed CapEx of P2,400M and constant real O&M of P42M/yr over a 25-year life. Year 1 net energy generation is $87.6\text{ GWh}$ (20 % capacity factor), degrading by $d = 0.5\ \%/\text{yr}$ so $E_t = E_1(1 - d)^{t-1}$. Using a real discount rate (real WACC) of $r = 8\ \%$, compute the plant's real LCOE in PHP/kWh, and compare it with the value if degradation were ignored.
>
> **Basis.** Original board-style problem; real cash flows discounted at real $r = 8\ \%$; no taxes or salvage value (pre-tax economic LCOE).
>
> **Present value of lifetime costs:**
> $$(P/A, 8\ \%, 25) = \frac{1 - (1.08)^{-25}}{0.08} = 10.6748$$
> $$\text{PV}(\text{O\&M}) = 42.00(10.6748) = \text{PHP } 448.34\text{M}$$
> $$\text{PV}(\text{Costs}) = 2{,}400.00 + 448.34 = \text{PHP } 2{,}848.34\text{M}$$
>
> **Present value of degrading energy (geometric gradient with $g = -d = -0.005$):**
> $$\text{PV}(E) = E_1 \left[\frac{1 - \left(\frac{1 - d}{1 + r}\right)^n}{r + d}\right] = 87.6 \left[\frac{1 - \left(\frac{0.995}{1.08}\right)^{25}}{0.08 + 0.005}\right] = 87.6(10.2492) = 897.83\text{ GWh}$$
>
> **Real LCOE (with 0.5 %/yr degradation):**
> $$\text{LCOE} = \frac{2{,}848.34 \times 10^6\text{ PHP}}{897.83 \times 10^6\text{ kWh}} = \text{PHP } 3.1725/\text{kWh}$$
>
> **Comparison without degradation ($\text{PV}(E) = 87.6 \times 10.6748 = 935.11\text{ GWh}$):**
> $$\text{LCOE}_{\text{no deg}} = \frac{2{,}848.34}{935.11} = \text{PHP } 3.0460/\text{kWh}$$
>
> Ignoring 0.5 %/yr panel degradation understates the required PPA tariff by P0.1265/kWh (4.0 %).
>
> > [!success] Answer
> > **Real LCOE = P3.1725/kWh** (compared to P3.0460/kWh if degradation is ignored).

---

## 5. Public-Private Partnerships (PPPs) and infrastructure concessions

Not every infrastructure project sells kilowatt-hours under a PPA. Toll expressways, bulk water treatment plants, airports, railways, and district cooling networks are public assets built and operated by private consortiums under long-term **Public-Private Partnership (PPP)** concession contracts *(World Bank PPP Reference Guide, Ch. 1; Yescombe, Ch. 2)*.

### 5.1 PPP modalities and revenue mechanisms

PPP structures sit along a spectrum of how much design, financing, construction, and demand risk shifts from the government (grantor) to the private SPV:

| Modality | Full name | Who funds CapEx | Asset ownership during term | End-of-term status |
|---|---|---|---|---|
| **O&M / Management** | Operations & Maintenance | Public | Public | Contract expires |
| **Lease / Affermage** | Lease contract | Public (major CapEx) | Public | Private operates and collects user fees |
| **BTO** | Build-Transfer-Operate | Private | Transfers to public right at COD | Private operates under concession |
| **BOT** | Build-Operate-Transfer | Private | Public (or SPV concession right) | Handback to government at zero cost |
| **BOOT** | Build-Own-Operate-Transfer | Private | Private SPV during concession | Ownership transfers to government at end |
| **BOO** | Build-Own-Operate | Private | Private permanently | Remains private (common for IPPs) |

Concessions also split into two revenue models:
1. **User-fee (demand-risk) concessions:** The SPV collects tolls, passenger fares, or water tariffs directly from users (for example, Philippine expressways such as TPLEX, CALAX, and NLEX-SLEX Connector). Because traffic volume can miss forecasts, lenders require lower gearing (60 % to 70 %) and higher DSCR (1.50x to 1.80x).
2. **Availability-payment concessions:** The government pays the SPV a fixed periodic **unitary charge** as long as the facility meets technical availability and quality standards (for example, a bulk water plant delivering treated water meeting turbidity and pressure specs, or a hospital or school building). Because demand risk stays with the government, these projects behave financially like take-or-pay PPAs and support 75 % to 85 % gearing.

![[pf-06-ppp-modalities.webp|540]]
*Fig. 6. PPP risk-transfer spectrum (top) and illustrative 20-year BOT concession cash-flow profile showing CapEx, upfront VGF, operating cash flows, and Year-20 handback rehabilitation (bottom).*

### 5.2 Philippine PPP framework under RA 11966

In December 2023, the Philippines enacted **Republic Act No. 11966 (the Public-Private Partnership Code of the Philippines)** and issued its Implementing Rules and Regulations (IRR) in March 2024, replacing the three-decade-old BOT Law (RA 6957 / RA 7718) and unifying national and local government PPP rules *(RA 11966; PPP Center Philippines)*. Key provisions relevant to infrastructure engineering economics include:
- **Unified approval threshold:** National PPP projects costing **P15 billion or more** require approval by the NEDA Board upon recommendation of the NEDA Investment Coordination Committee (ICC). Projects below P15 billion can be approved by the implementing agency head or NEDA-ICC depending on government undertakings, while Local Government Units (LGUs) approve local PPPs through their local legislative councils unless national fiscal support is required.
- **Solicited vs. unsolicited proposals:** Solicited projects are initiated and competitively bid by government agencies; unsolicited proposals from private proponents undergo a structured comparative challenge process.
- **Viability Gap Funding (VGF) and Risk Management Fund (RMF):** RA 11966 explicitly authorizes upfront government capital subsidies (VGF) to make economically beneficial but financially marginal projects bankable, alongside a Risk Management Fund to cover contingent government liabilities.
- **Claw-back on excessive returns:** Concession agreements may include sharing or claw-back mechanisms if actual private returns substantially exceed the approved reasonable rate of return.

> [!tip] Quick fact
> - **RA 11966** (the 2023 Philippine PPP Code) replaced the old BOT Law (RA 6957 / RA 7718) and set a **P15 billion** NEDA Board approval threshold for national PPPs.
> - **Viability Gap Funding (VGF)** is an upfront public grant that bridges the gap between an asset's social/economic value and its private financial bankability.
> - Every BOT/BOOT concession requires a **handback obligation**: the SPV must return the facility in good working order with defined remaining useful life, usually funded through a handback reserve in the final 3 to 5 years.

### 5.3 Sizing Viability Gap Funding (VGF) and availability unitary charges

An expressway or rural water system may generate huge public travel-time or health savings (high public Benefit-Cost Ratio, [[Evaluating Engineering Alternatives]]), yet regulated user tolls may yield an NPV below zero at the private sponsor's hurdle rate $r$. The minimum upfront **Viability Gap Funding (VGF)** required at COD to make the project financially viable ($\text{NPV} = 0$) is simply the magnitude of the unassisted negative NPV:
$$\text{VGF} = \text{CapEx}_0 - \text{PV}(\text{Net Operating Cash Flows at } r)$$

> [!example] Worked Example 11. Sizing Viability Gap Funding (VGF) for a toll expressway
> A proposed regional toll expressway requires P18,000M (P18 billion, above the P15 billion RA 11966 NEDA Board threshold) in construction CapEx at COD. Projected net toll cash flow (toll revenue less O&M and taxes) is P1,850M/yr over a 25-year BOT concession. Private sponsors require a 12 % annual project return. Determine whether the project is viable without subsidy, and find the minimum upfront VGF (in pesos and as a percent of CapEx) needed to reach the 12 % hurdle rate.
>
> **Basis.** Original board-style problem; uniform annual net toll cash flow over $n = 25$ years at $r = 12\ \%$.
>
> **Present value of net toll cash flows:**
> $$(P/A, 12\ \%, 25) = \frac{1 - (1.12)^{-25}}{0.12} = 7.8431$$
> $$\text{PV}(\text{Net Tolls}) = 1{,}850.00(7.8431) = \text{PHP } 14{,}509.81\text{M}$$
>
> **Unassisted NPV and required VGF:**
> $$\text{NPV}_{\text{unassisted}} = 14{,}509.81 - 18{,}000.00 = -\text{PHP } 3{,}490.19\text{M}$$
> $$\text{VGF} = \text{PHP } 3{,}490.19\text{M}$$
> $$\frac{\text{VGF}}{\text{CapEx}_0} = \frac{3{,}490.19}{18{,}000.00} = 19.39\ \%$$
>
> > [!success] Answer
> > The expressway is **not viable unassisted** ($\text{NPV} = -\text{P3,490.19M}$); it requires **P3,490.19M (19.39 % of CapEx)** in upfront VGF to achieve the 12 % hurdle rate.

For an **availability-payment BOT** with a mandatory end-of-concession rehabilitation (handback), the required annual **unitary charge** is the Equivalent Uniform Annual Cost (EUAC) of initial CapEx, annual O&M, and the sinking-fund deposit for the handback outlay:

> [!example] Worked Example 12. Availability-payment unitary charge with handback reserve
> A 150 MLD ($150{,}000\text{ m}^3/\text{day}$) bulk water treatment plant is bid as a 20-year availability-payment BOT concession. Initial CapEx is P4,500M, annual O&M is P220M/yr, and the concession contract requires a P400M major pump and filter rehabilitation in Year 20 prior to handback. At a 10 % required return, compute the required annual unitary charge and the equivalent bulk water tariff in PHP/$\text{m}^3$ (at 365 days/yr).
>
> **Basis.** Original board-style problem; pre-tax EUAC at $r = 10\ \%$, $n = 20$ years.
>
> **Capital recovery of initial CapEx:**
> $$(A/P, 10\ \%, 20) = \frac{0.10}{1 - (1.10)^{-20}} = 0.11746$$
> $$\text{CR}_{\text{CapEx}} = 4{,}500.00(0.11746) = \text{PHP } 528.57\text{M/yr}$$
>
> **Annual sinking-fund charge for Year-20 handback rehab:**
> $$(A/F, 10\ \%, 20) = \frac{0.10}{(1.10)^{20} - 1} = 0.01746$$
> $$A_{\text{handback}} = 400.00(0.01746) = \text{PHP } 6.98\text{M/yr}$$
>
> **Required annual unitary charge and unit water rate:**
> $$\text{Unitary Charge} = 528.57 + 220.00 + 6.98 = \text{PHP } 755.55\text{M/yr}$$
> $$\text{Annual Volume} = 150{,}000\frac{\text{m}^3}{\text{day}} \times 365\frac{\text{days}}{\text{yr}} = 54.75 \times 10^6\text{ m}^3/\text{yr}$$
> $$\text{Bulk Water Rate} = \frac{755.55 \times 10^6\text{ PHP}}{54.75 \times 10^6\text{ m}^3} = \text{PHP } 13.80/\text{m}^3$$
>
> > [!success] Answer
> > **Required Annual Unitary Charge = P755.55M/yr**, equivalent to **P13.80/$\text{m}^3$** at full contracted output.

---

## 6. Infrastructure valuation, leverage effects, and downside risk analysis

In [[Financial Accounting and Capital Financing]], capital projects were evaluated by discounting unlevered cash flows at a single constant WACC. Project finance deals require two sharper tools: separating **Project IRR** from **Equity IRR**, and handling **changing leverage** as the project loan amortizes from 70 % down to 0 % *(Yescombe, Ch. 13; Finnerty, Ch. 6; Gatti, Ch. 5)*.

### 6.1 Unlevered Project IRR vs. Levered Equity IRR

> [!info] FCFF (Project IRR) vs. FCFE (Equity IRR)
> - **Free Cash Flow to the Firm (FCFF)** is the unlevered after-tax cash flow generated by the physical asset as if it were 100 % equity-funded:
>   $$\text{FCFF}_t = \text{EBIT}_t(1 - T) + \text{Depreciation}_t - \text{CapEx}_t - \Delta \text{WC}_t$$
>   Its internal rate of return against total $\text{CapEx}_0$ is the **Project IRR** (unlevered IRR).
> - **Free Cash Flow to Equity (FCFE)** is the residual cash left for sponsors after interest, actual cash taxes (including the interest tax shield), principal repayment, and reserve movements:
>   $$\text{FCFE}_t = \text{CFADS}_t - \text{Interest}_t - \text{Principal}_t - \Delta \text{Reserves}_t$$
>   Its internal rate of return against initial sponsor equity $E_0$ is the **Equity IRR** (levered IRR).
>
> *(Finnerty, Ch. 6; Gatti, Ch. 5)*

Whenever a project's unlevered return exceeds the after-tax cost of debt ($\text{Project IRR} > k_d = i_d(1-T)$), adding debt creates **positive financial leverage**: the project earns more on the borrowed pesos than it pays the bank, and every peso of that spread flows to the smaller equity base and raises Equity IRR. If the asset underperforms so that $\text{Project IRR} < k_d$, leverage works in reverse and wipes out equity returns rapidly.

> [!example] Worked Example 13. Project IRR vs. Equity IRR on a 70 % debt-funded plant
> A P1,000M renewable power project earns constant annual EBITDA of P165M for 15 years with straight-line depreciation over 15 years ($\text{Depr} = 1{,}000/15 = \text{P66.67M/yr}$), zero salvage value, and corporate tax rate $T = 25\ \%$. Compare (a) the unlevered Project IRR against (b) the Equity IRR when the project is financed with 70 % senior debt (P700M) and 30 % equity (P300M), where the debt is a 10-year level-annuity loan at $i_d = 8\ \%$ ($k_d = 6.0\ \%$).
>
> **Basis.** Original board-style problem; no reserves; IRR computed by root finding in Python.
>
> **(a) Unlevered FCFF and Project IRR:**
> $$\text{EBIT} = 165.00 - 66.67 = \text{PHP } 98.33\text{M/yr}$$
> $$\text{FCFF} = 98.33(1 - 0.25) + 66.67 = 73.75 + 66.67 = \text{PHP } 140.42\text{M/yr}$$
>
> Set $-1{,}000 + 140.42(P/A, \text{IRR}_p, 15) = 0 \implies (P/A, \text{IRR}_p, 15) = 7.1217 \implies \text{Project IRR} = 11.18\ \%$.
>
> **(b) Levered FCFE and Equity IRR (70 % debt = P700M, equity = P300M):**
> $$\text{DS}_{1..10} = 700.00(A/P, 8\ \%, 10) = 700.00(0.14903) = \text{PHP } 104.32\text{M/yr}$$
>
> In Year 1, interest is $0.08(700) = \text{P56.00M}$, so $\text{EBT}_1 = 98.33 - 56.00 = 42.33\text{M}$, $\text{Tax}_1 = 0.25(42.33) = 10.58\text{M}$, and:
> $$\text{FCFE}_1 = 165.00 - 10.58 - 104.32 = \text{PHP } 50.10\text{M}$$
>
> As the loan amortizes, interest falls each year, so taxes rise slightly and FCFE tapers down to $\text{FCFE}_{10} = \text{P38.03M}$. Once the loan is paid off at Year 10, Years 11 to 15 deliver the full unlevered cash flow $\text{FCFE}_{11..15} = \text{P140.42M/yr}$ to equity. Solving $\text{NPV}(\text{FCFE}) = 0$ against $-300\text{M}$ gives:
> $$\text{Equity IRR} = 17.53\ \%$$
>
> Adding 70 % debt at 8 % lifts the sponsor's return by $+6.35$ percentage points (from 11.18 % to 17.53 %).
>
> > [!success] Answer
> > **Project IRR = 11.18 %**; **Equity IRR = 17.53 %** (+6.35 % leverage lift).

![[pf-07-leverage-irr.webp|540]]
*Fig. 7. Levered Equity IRR vs. initial debt gearing (Example 13) for positive leverage (Project IRR 11.2 % > $k_d = 6.0\ \%$) and negative leverage (Project IRR 4.4 % < $k_d = 6.0\ \%$).*

### 6.2 Adjusted Present Value (APV) when leverage changes every year

The standard WACC formula from [[Financial Accounting and Capital Financing]], $\text{WACC} = w_d i_d(1-T) + w_e k_e$, assumes the company keeps a **constant debt-to-value ratio $w_d$** forever. A project finance SPV violates that assumption from Day 1: debt starts at 70 % to 80 % at COD, drops every year as principal is amortized, and hits 0 % during the debt tail. Discounting 15 years of cash flows at the Year-0 low WACC pretends the project enjoys a 70 % debt tax shield forever, which systematically **overstates** project value.

The rigorous fix is **Adjusted Present Value (APV)** *(Myers; Finnerty, Ch. 6; Gatti, Ch. 5)*:

> [!info] Adjusted Present Value (APV)
> **APV** splits project value into two clean pieces: the value of the physical asset financed with 100 % equity (discounted at the unlevered cost of equity $k_u$), plus the exact present value of financing side effects (chiefly the annual interest tax shields $T \cdot I_t$, discounted at the debt rate $i_d$):
>
> Formula: $\text{APV} = \text{NPV}_{\text{unlevered}}(k_u) + \sum_{t=1}^{n_{\text{loan}}} \frac{T \cdot I_t}{(1 + i_d)^t}$
>
> Units: pesos.
>
> *(Finnerty, Ch. 6; Gatti, Ch. 5)*

> [!example] Worked Example 14. APV vs. naive constant-WACC valuation
> Value the P1,000M plant of Example 13 using APV, given an unlevered cost of equity $k_u = 10.5\ \%$, tax rate $T = 25\ \%$, and the 10-year P700M loan at $i_d = 8\ \%$. Compare APV against a naive constant-WACC NPV computed from initial 70 % gearing and $k_e = 14\ \%$.
>
> **Basis.** Continuation of Example 13; interest tax shields discounted at $i_d = 8\ \%$.
>
> **Step 1. Unlevered NPV at $k_u = 10.5\ \%$:**
> $$(P/A, 10.5\ \%, 15) = \frac{1 - (1.105)^{-15}}{0.105} = 7.3940$$
> $$\text{NPV}_{\text{unlevered}} = 140.42(7.3940) - 1{,}000.00 = 1{,}038.22 - 1{,}000.00 = \text{PHP } 38.22\text{M}$$
>
> **Step 2. Present value of declining interest tax shields ($\text{ITS}_t = 0.25 I_t$, discounted at 8 %):**
> In Year 1, $I_1 = 56.00\text{M}$ so $\text{ITS}_1 = 14.00\text{M}$; by Year 10, $I_{10} = 7.73\text{M}$ so $\text{ITS}_{10} = 1.93\text{M}$. Summing $\sum_{t=1}^{10} \text{ITS}_t (1.08)^{-t}$ across the 10-year amortization schedule gives:
> $$\text{PV}(\text{ITS}) = \text{PHP } 63.15\text{M}$$
>
> **Step 3. Adjusted Present Value:**
> $$\text{APV} = 38.22 + 63.15 = \text{PHP } 101.36\text{M}$$
>
> **Step 4. Naive constant-WACC comparison:**
> $$\text{WACC}_{\text{initial}} = 0.70(8\ \%)(1 - 0.25) + 0.30(14\ \%) = 4.20\ \% + 4.20\ \% = 8.40\ \%$$
> $$(P/A, 8.40\ \%, 15) = 8.3543 \implies \text{NPV}_{\text{naive WACC}} = 140.42(8.3543) - 1{,}000 = \text{PHP } 173.09\text{M}$$
>
> Holding the initial 8.40 % WACC constant across all 15 years overstates the plant's value by **P71.72M** because it assumes 70 % leverage persists even after the loan is paid off in Year 10.
>
> > [!success] Answer
> > **APV = P101.36M** (unlevered NPV P38.22M + tax shields P63.15M); a naive constant-WACC model gives **P173.09M** (+P71.72M overstatement).

### 6.3 Lender downside cases: P50 vs. P90 energy yield and breakeven DSCR

For wind and solar projects, fuel is free, so the dominant operational risk is natural resource variability. Independent engineers report annual energy production using **exceedance probabilities** drawn from a normal distribution (connecting directly to probability and risk in [[Replacement, Breakeven and Risk]]) *(Yescombe, Ch. 7; Gatti, Ch. 4)*:

> [!info] P50 and P90 energy exceedance levels
> - **P50 (median / expected yield):** the annual generation level exceeded with 50 % probability ($\mu$). Sponsors use P50 for their base-case Equity IRR.
> - **P90 (1-in-10 downside yield):** the annual generation level exceeded with 90 % probability. For a normal distribution with relative uncertainty $\sigma_{\text{rel}}$ (typically 5 % to 8 % for solar and 8 % to 12 % for wind):
>   $$E_{\text{P90}} = E_{\text{P50}}\left(1 - z_{90}\,\sigma_{\text{rel}}\right), \qquad z_{90} = 1.2816$$
>
> Senior lenders typically size debt so that **P90 generation still clears a minimum DSCR** (for example, 1.20x to 1.30x on P50 and at least 1.05x to 1.15x on P90).
>
> *(Yescombe, Ch. 7; Gatti, Ch. 4)*

> [!example] Worked Example 15. P50 vs. P90 solar yield stress test and breakeven generation
> A 50 MW solar SPV sells power under a fixed PPA tariff of P4.60/kWh during its 7-year Income Tax Holiday under the Philippine Renewable Energy Act (RA 9513, so cash income tax is P0). Annual fixed O&M is P45M/yr and scheduled senior debt service is P250M/yr. The independent solar resource assessment gives $E_{\text{P50}} = 87.6\text{ GWh/yr}$ with combined uncertainty $\sigma_{\text{rel}} = 6.5\ \%$. Compute (a) DSCR at P50, (b) $E_{\text{P90}}$ and DSCR at P90, and (c) the breakeven annual generation for distribution lock-up ($\text{DSCR} = 1.15\text{x}$) and debt default ($\text{DSCR} = 1.00\text{x}$).
>
> **Basis.** Original board-style problem; normal yield distribution with $z_{90} = 1.2816$; 0 % income tax under RA 9513 ITH.
>
> **(a) Base case (P50 = 87.60 GWh/yr):**
> $$\text{Rev}_{\text{P50}} = 87.60 \times 4.60 = \text{PHP } 402.96\text{M/yr}$$
> $$\text{CFADS}_{\text{P50}} = 402.96 - 45.00 = \text{PHP } 357.96\text{M/yr}$$
> $$\text{DSCR}_{\text{P50}} = \frac{357.96}{250.00} = 1.43\text{x}$$
>
> **(b) Downside case (P90):**
> $$E_{\text{P90}} = 87.60\left[1 - 1.2816(0.065)\right] = 87.60(0.9167) = 80.30\text{ GWh/yr}$$
> $$\text{Rev}_{\text{P90}} = 80.30 \times 4.60 = \text{PHP } 369.39\text{M/yr}$$
> $$\text{CFADS}_{\text{P90}} = 369.39 - 45.00 = \text{PHP } 324.39\text{M/yr}$$
> $$\text{DSCR}_{\text{P90}} = \frac{324.39}{250.00} = 1.30\text{x}$$
>
> **(c) Breakeven generation at lock-up (1.15x) and default (1.00x):**
> $$E_{\text{lock-up}} = \frac{1.15(250.00) + 45.00}{4.60} = \frac{332.50}{4.60} = 72.28\text{ GWh/yr}$$
> $$E_{\text{default}} = \frac{1.00(250.00) + 45.00}{4.60} = \frac{295.00}{4.60} = 64.13\text{ GWh/yr}$$
>
> Notice that $E_{\text{default}} = 64.13\text{ GWh}$ lies $4.1\sigma$ below P50, which leaves a wide cushion against default.
>
> > [!success] Answer
> > **P50 DSCR = 1.43x**; **P90 = 80.30 GWh/yr (DSCR = 1.30x)**; **Lock-up breakeven = 72.28 GWh/yr**; **Default breakeven = 64.13 GWh/yr**.

![[pf-08-p50-p90-dscr.webp|540]]
*Fig. 8. Normal probability density of annual solar generation (Example 15) showing P50, P90, lock-up (1.15x), and default (1.00x) generation thresholds.*

---

## 7. Self-checks

> [!question]- 1. Why can a non-recourse solar power SPV carry 75 % debt while a general manufacturing corporation typically carries 35 % to 45 % debt?
> > [!success]- Answer
> > A manufacturing firm faces open market demand, price swings, and competition, so its earnings fluctuate widely. A project-financed solar SPV replaces those market risks with a fixed-price turnkey EPC contract, a long-term O&M agreement, and a 15- to 25-year PPA with a creditworthy utility. That makes CFADS predictable enough to support 70 % to 80 % debt safely.

> [!question]- 2. An analyst computes CFADS by taking $\text{Revenue} - \text{OpEx} - \text{Depreciation} - \text{Cash Taxes}$. What is wrong with that formula, and which way does it bias DSCR?
> > [!success]- Answer
> > Depreciation is a non-cash accounting expense and does not leave the SPV's bank account. Subtracting it inside CFADS double-counts capital cost (the principal repayment in the DSCR denominator already recovers capital) and artificially **understates** both CFADS and DSCR. Depreciation belongs only in the EBT calculation that determines Cash Taxes.

> [!question]- 3. Under what exact condition does LLCR equal DSCR?
> > [!success]- Answer
> > LLCR equals DSCR when annual CFADS is constant across the loan tenor and senior debt is repaid as a level annuity at interest rate $i_d$, because $D_0 = \text{DS} \cdot (P/A, i_d, n_{\text{loan}})$ cancels $(P/A, i_d, n_{\text{loan}})$ from numerator and denominator.

> [!question]- 4. A wind project has a maximum gearing cap of P2,400M and a DSCR-constrained debt capacity of P2,150M. How much senior debt will lenders approve, and what happens if the sponsor switches from level-annuity to sculpted repayment when CFADS declines over time?
> > [!success]- Answer
> > Lenders approve the **lower** cap: **P2,150M** (the DSCR cap binds). Switching to debt sculpting raises debt service in the higher-CFADS early years while keeping every year at the target DSCR, which increases $D_{\text{DSCR}}$ above P2,150M (up to the P2,400M gearing ceiling) and reduces required sponsor equity.

> [!question]- 5. In a Philippine ERC-approved thermal PSA, why does the average pre-VAT rate in PHP/kWh rise sharply if the distribution utility dispatches the plant at 40 % capacity factor instead of 80 %?
> > [!success]- Answer
> > The fixed monthly Capital Recovery Fee (CRF) and Fixed O&M (FOM) are billed per contracted kW regardless of dispatch. At 40 % capacity factor, the same fixed peso bill is divided over half as many kilowatt-hours, doubling the fixed cost component per kWh while VOM and fuel per kWh remain flat.

> [!question]- 6. Why does discounting a 15-year project's unlevered cash flows at the Year-0 WACC (at 75 % debt) overstate the project's true NPV?
> > [!success]- Answer
> > A project finance loan amortizes down to zero by loan maturity (typically Year 10 to 12), so the debt weight $w_d$ and interest tax shield shrink every year and vanish during the debt tail. A fixed Year-0 WACC falsely assumes 75 % leverage and full tax shields continue forever. Adjusted Present Value (APV) avoids this bias by valuing the unlevered asset at $k_u$ and adding the exact present value of the amortizing interest tax shields.

> [!question]- 7. A solar plant has $E_{\text{P50}} = 100\text{ GWh/yr}$ and $\sigma_{\text{rel}} = 6\ \%$. Does P90 mean there is a 90 % chance the plant produces *less* than $E_{\text{P90}}$, or *more*? Compute $E_{\text{P90}}$.
> > [!success]- Answer
> > P90 is a 90 % **exceedance** probability: there is a 90 % chance actual generation is **more** than $E_{\text{P90}}$ (only a 10 % chance it falls below). $E_{\text{P90}} = 100[1 - 1.2816(0.06)] = 92.31\text{ GWh/yr}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. CFADS, DSCR, LLCR, and PLCR
- **Spot it:** Given plant revenue, O&M, depreciation, interest, principal, tax rate, and loan/PPA tenors.
- **3-Minute Steps:**
  1. Compute $\text{EBT} = \text{Rev} - \text{OpEx} - \text{Depr} - \text{Interest}$, then $\text{Tax} = T \cdot \text{EBT}$ (zero if under an Income Tax Holiday).
  2. Compute $\text{CFADS} = \text{Rev} - \text{OpEx} - \text{MaintCapEx} - \text{Tax}$ (do **not** subtract depreciation).
  3. Divide $\text{CFADS}$ by $\text{DS} = \text{Interest} + \text{Principal}$ to get DSCR.
  4. For LLCR / PLCR, discount CFADS at the **debt rate $i_d$** over $n_{\text{loan}}$ or $n_{\text{proj}}$ and divide by outstanding debt $D_0$.
- **Traps & conventions:** Never subtract depreciation from CFADS; never discount LLCR/PLCR at WACC or $k_e$ (always use $i_d$).
- **Sanity check:** $\text{PLCR} \ge \text{LLCR} \ge 1.00\text{x}$ whenever there is a positive debt tail.

### Pattern 2. Dual debt sizing and debt sculpting
- **Spot it:** Given total CapEx, maximum gearing $w_{d,\max}$, CFADS stream, target DSCR, loan rate $i_d$, and loan tenor $n$.
- **3-Minute Steps:**
  1. Gearing cap: $D_{\text{gearing}} = w_{d,\max} \cdot \text{CapEx}$.
  2. DSCR cap: set $\text{DS}_t = \text{CFADS}_t / \text{DSCR}_{\text{target}}$; sum $\text{DS}_t (P/F, i_d, t)$ (or multiply by $(P/A, i_d, n)$ if CFADS is level).
  3. Binding debt: $D_{\max} = \min(D_{\text{gearing}}, D_{\text{DSCR}})$; Equity $= \text{CapEx} - D_{\max}$.
  4. If a 6-month DSRA is required, add $0.5 \times \text{Annual DS}$ to reserve funding.
- **Traps & conventions:** Always pick the **smaller** of the two debt caps; in sculpting, principal is $\text{DS}_t - i_d B_{t-1}$ (not level).
- **Sanity check:** Sculpted debt is always greater than or equal to level-annuity debt for non-uniform CFADS, and the Year-$n$ ending balance must hit zero.

### Pattern 3. Two-part PSA billing and fuel-cap penalty
- **Spot it:** Given contracted kW, CRF and FOM (PHP/kW-mo), VOM (PHP/kWh), monthly kWh, fuel price, actual SFC, and SFC cap.
- **3-Minute Steps:**
  1. Fixed charge $= (\text{CRF} + \text{FOM}) \times P_{\text{contract}}$.
  2. Billed fuel rate $= \min(\text{SFC}_{\text{actual}}, \text{SFC}_{\text{cap}}) \times p_{\text{fuel}}$.
  3. Variable charge $= (\text{VOM} + \text{Fuel Rate}) \times E_{\text{month}}$.
  4. Average pre-VAT rate $= (\text{Fixed} + \text{Variable}) / E_{\text{month}}$; add 12 % VAT for the Philippine invoice total.
  5. If $\text{SFC}_{\text{actual}} > \text{SFC}_{\text{cap}}$, unrecovered fuel loss $= (\text{SFC}_{\text{actual}} - \text{SFC}_{\text{cap}}) \cdot p_{\text{fuel}} \cdot E_{\text{month}}$.
- **Traps & conventions:** Keep kW vs. MW and kWh vs. GWh aligned ($1\text{ GWh} = 10^6\text{ kWh}$).
- **Sanity check:** Average pre-VAT rate for Philippine thermal PSAs normally lands between P4.50 and P8.50/kWh.

### Pattern 4. LCOE and Viability Gap Funding (VGF)
- **Spot it:** Given CapEx, annual O&M, annual energy $E_t$ (possibly degrading), life $n$, and hurdle rate $r$.
- **3-Minute Steps:**
  1. Compute $\text{PV}(\text{Costs}) = \text{CapEx}_0 + \text{O\&M}(P/A, r, n)$.
  2. For LCOE: discount energy $\text{PV}(E) = \sum E_t (P/F, r, t)$ (or geometric gradient factor for constant degradation $d$), then $\text{LCOE} = \text{PV}(\text{Costs}) / \text{PV}(E)$.
  3. For VGF: compute $\text{PV}(\text{Net Revenue})$ at hurdle rate $r$; if $\text{PV} < \text{CapEx}_0$, then $\text{VGF} = \text{CapEx}_0 - \text{PV}(\text{Net Revenue})$.
- **Traps & conventions:** Never forget to discount $E_t$ in LCOE; keep real vs. nominal rates matched.
- **Sanity check:** LCOE must exceed $(\text{Annual O\&M}) / E_1$ because it also recovers CapEx.

### Pattern 5. Leverage, APV, and P90 stress test
- **Spot it:** Given Project IRR vs. $i_d$, unlevered $k_u$ and amortizing interest schedule, or $E_{\text{P50}}$ and $\sigma_{\text{rel}}$.
- **3-Minute Steps:**
  1. Positive leverage holds whenever $\text{Project IRR} > i_d(1 - T)$, so $\text{Equity IRR} > \text{Project IRR}$.
  2. For APV: compute $\text{NPV}_{\text{unlevered}}$ at $k_u$ and add $\sum T I_t (P/F, i_d, t)$.
  3. For P90: $E_{\text{P90}} = E_{\text{P50}}(1 - 1.2816\,\sigma_{\text{rel}})$, then recompute revenue, CFADS, and DSCR.
- **Traps & conventions:** $z_{90} = 1.2816$ (one-sided 90 % exceedance, **not** 1.645 which is P95).
- **Sanity check:** $E_{\text{P90}}$ is roughly 8 % to 15 % below $E_{\text{P50}}$, and $\text{APV} < \text{NPV}_{\text{naive WACC}}$ for amortizing project loans.

---

## Appendix A. Formula sheet

**A.1 Project structure and IDC**

| Quantity | Formula | Units |
|---|---|---|
| Uniform-drawdown IDC (1-yr build) | $\text{IDC} \approx 0.5\,i_d D$ | PHP |
| Circular uses-debt solution | $U = \text{Base Cost} / \left[1 - (\text{fee} + 0.5 i_d) w_d\right]$ | PHP |
| Cash flow waterfall (equity) | $\text{Equity Dist.} = \text{CFADS} - \text{DS} - \Delta\text{DSRA} - \Delta\text{MMRA}$ | PHP/yr |

**A.2 CFADS and coverage ratios**

| Quantity | Formula | Units |
|---|---|---|
| CFADS | $\text{Rev} - \text{OpEx} - \text{MaintCapEx} - \text{Cash Taxes} - \Delta\text{WC}$ | PHP/period |
| Debt Service (DS) | $\text{Interest}_t + \text{Principal}_t$ | PHP/period |
| DSCR | $\text{CFADS}_t / \text{DS}_t$ | ratio (x) |
| LLCR | $\left[\sum_{t=1}^{n_{\text{loan}}} \text{CFADS}_t (P/F, i_d, t)\right] / D_0$ | ratio (x) |
| PLCR | $\left[\sum_{t=1}^{n_{\text{proj}}} \text{CFADS}_t (P/F, i_d, t)\right] / D_0$ | ratio (x) |
| Debt tail | $n_{\text{tail}} = n_{\text{proj}} - n_{\text{loan}}$ | years |

**A.3 Debt sizing, sculpting, and reserves**

| Quantity | Formula | Units |
|---|---|---|
| Binding senior debt | $D_{\max} = \min\left(w_{d,\max}\cdot\text{CapEx},\ D_{\text{DSCR}}\right)$ | PHP |
| Sculpted debt service | $\text{DS}_t = \text{CFADS}_t / \text{DSCR}_{\text{target}}$ | PHP/period |
| Sculpted debt capacity | $D_{\text{sculpt}} = \sum_{t=1}^{n_{\text{loan}}} \text{DS}_t (P/F, i_d, t)$ | PHP |
| Sculpted principal in period $t$ | $\text{Prin}_t = \text{DS}_t - i_d B_{t-1}$ | PHP/period |
| 6-month DSRA | $\text{DSRA} = 0.5 \times \text{Annual DS}$ | PHP |

**A.4 PPA / PSA billing and LCOE**

| Quantity | Formula | Units |
|---|---|---|
| Two-part monthly PSA bill | $(\text{CRF} + \text{FOM}) P_{\text{contract}} + (\text{VOM} + \text{Fuel Rate}) E_{\text{month}}$ | PHP/mo |
| Capped fuel pass-through rate | $\min(\text{SFC}_{\text{actual}}, \text{SFC}_{\text{cap}}) \times p_{\text{fuel}}$ | PHP/kWh |
| Unrecovered fuel penalty | $\max(0,\ \text{SFC}_{\text{actual}} - \text{SFC}_{\text{cap}}) \cdot p_{\text{fuel}} \cdot E_{\text{month}}$ | PHP/mo |
| LCOE | $\left[\text{CapEx}_0 + \sum (\text{O\&M}_t + \text{Fuel}_t)(P/F, r, t)\right] / \left[\sum E_t (P/F, r, t)\right]$ | PHP/kWh |
| Degrading energy PV factor | $\left[1 - \left(\frac{1-d}{1+r}\right)^n\right] / (r + d)$ | years |

**A.5 PPP concessions**

| Quantity | Formula | Units |
|---|---|---|
| Viability Gap Funding (VGF) | $\max\left(0,\ \text{CapEx}_0 - \text{PV}(\text{Net Cash Flows at } r)\right)$ | PHP |
| Availability unitary charge | $\text{CapEx}_0(A/P, r, n) + \text{O\&M} + \text{Handback}(A/F, r, n)$ | PHP/yr |

**A.6 Valuation and downside risk**

| Quantity | Formula | Units |
|---|---|---|
| Unlevered FCFF | $\text{EBIT}(1 - T) + \text{Depr} - \text{CapEx} - \Delta\text{WC}$ | PHP/yr |
| Adjusted Present Value (APV) | $\text{NPV}_{\text{unlevered}}(k_u) + \sum_{t=1}^{n_{\text{loan}}} T I_t (P/F, i_d, t)$ | PHP |
| P90 energy yield | $E_{\text{P90}} = E_{\text{P50}}(1 - 1.2816\,\sigma_{\text{rel}})$ | GWh/yr |
| Breakeven energy for target DSCR | $E_{\text{BE}} = (\text{DSCR}_{\text{req}} \cdot \text{DS} + \text{Fixed O\&M}) / p_{\text{PPA}}$ | GWh/yr |

---

## Appendix B. Board traps

1. **Subtracting depreciation inside CFADS.** Depreciation is non-cash; use it only to compute EBT and Cash Taxes, never subtract it directly from CFADS.
2. **Using TIE instead of DSCR.** Corporate Times Interest Earned ignores scheduled principal repayment; project finance DSCR always puts **interest + principal** in the denominator.
3. **Discounting LLCR or PLCR at WACC.** LLCR and PLCR measure lender recovery and use the **senior debt interest rate $i_d$** as their discount rate (instead of WACC or $k_e$).
4. **Picking the higher debt cap.** Senior debt is always the **minimum** of the gearing cap and the DSCR cap, never the maximum or average.
5. **Forgetting IDC circularity.** Capitalized interest and upfront fees increase total uses of funds, which in turn increases debt at a fixed gearing ratio.
6. **Undiscounted energy in LCOE.** Dividing present-value costs by raw undiscounted kWh severely understates the required breakeven PPA tariff.
7. **Mixing real and nominal rates in LCOE or PPA escalation.** Pair real discount rates with constant-peso costs, or nominal $i_f = i + f + i f$ with escalated costs.
8. **Assuming fuel pass-through covers plant inefficiency.** Philippine ERC PSAs cap fuel pass-through at the lower of actual or contracted specific fuel consumption; excess heat rate is absorbed by the SPV.
9. **Using a constant initial WACC for amortizing project debt.** Constant WACC assumes leverage stays flat forever and overstates NPV compared to APV.
10. **Confusing P90 ($z = 1.2816$) with P95 ($z = 1.6449$).** P90 is a one-sided 10 % lower tail (90 % exceedance probability) rather than a two-sided 90 % confidence interval.
11. **Forgetting the debt tail.** Setting loan tenor equal to the full PPA life leaves zero buffer for rescheduling if an outage hits in the final years.
12. **Treating VGF as a repayable loan.** Viability Gap Funding under RA 11966 is a non-repayable public capital grant that lowers the private CapEx base and requires no debt service.

---

## Appendix C. Source index

**Table 1. Authoritative project finance and infrastructure references (optional expanded-learning topic).**

| Reference | Scope used | Used in |
|---|---|---|
| Yescombe, E. R., *Principles of Project Finance* (2nd ed., 2014) | SPV structure, EPC/O&M/PPA contracts, IDC, cash flow waterfall, DSCR/LLCR/PLCR, debt sculpting, DSRA, P50/P90 | Sections 1 to 4, 6 |
| Finnerty, J. D., *Project Financing* (3rd ed., 2013) | Non-recourse financing, CFADS, FCFF/FCFE, Adjusted Present Value (APV) | Sections 1, 2, 6 |
| Gatti, S., *Project Finance in Theory and Practice* (3rd ed., 2018) | Risk allocation, coverage covenants, debt sizing, leverage effects | Sections 1 to 3, 6 |
| World Bank / APMG, *PPP Reference Guide* (v3, 2017) | PPP modalities (O&M, Lease, BTO, BOT, BOOT), availability vs. user-fee concessions, VGF, handback | Section 5 |
| Blank & Tarquin, *Engineering Economy* | Equivalence factors, WACC, public-sector evaluation | Sections 3, 4, 5, 6 |
| Republic Act No. 11966 (*PPP Code of the Philippines*, 2023) & 2024 IRR | Unified Philippine PPP framework, P15B NEDA Board threshold, VGF, RMF, claw-back provisions | Section 5.2, Example 11 |
| Republic Act No. 9136 (*EPIRA*) & ERC Notice of Commission Action SCM 03-2025 (pp. 7-8) | Two-part capacity/FOM and VOM/fuel pass-through billing, SFC/heat-rate caps, 12 % VAT | Section 4, Examples 8 and 9 |
| Republic Act No. 9513 (*Renewable Energy Act*) & RA 11534 (*CREATE Act*) | 7-year Income Tax Holiday (ITH) for renewables; 25 % corporate income tax rate | Examples 3, 13, 15 |

**Table 2. Figures generated for this reading pack (stored in `Images/`).**

| Figure | File | Section | Data basis |
|---|---|---|---|
| Fig. 1 | `pf-01-spv-structure.webp` | Section 1.2 | Schematic of ring-fenced power plant SPV contractual web |
| Fig. 2 | `pf-02-cash-waterfall.webp` | Section 1.3 | Example 2 cash flow waterfall (P520M revenue to P95M dividend) |
| Fig. 3 | `pf-03-dscr-llcr-tail.webp` | Section 2.3 | Example 4 CFADS vs. 12-yr debt service and 3-yr debt tail |
| Fig. 4 | `pf-04-debt-sculpting.webp` | Section 3.2 | Example 6 sculpted vs. level-annuity repayment (+P37.60M debt) |
| Fig. 5 | `pf-05-ppa-tariff-stack.webp` | Section 4.2 | Example 8 two-part Philippine PSA rate vs. capacity factor |
| Fig. 6 | `pf-06-ppp-modalities.webp` | Section 5.1 | PPP risk-transfer spectrum and 20-yr BOT concession cash timeline |
| Fig. 7 | `pf-07-leverage-irr.webp` | Section 6.1 | Example 13 Equity IRR vs. debt gearing (positive and negative leverage) |
| Fig. 8 | `pf-08-p50-p90-dscr.webp` | Section 6.3 | Example 15 P50/P90 solar yield PDF and DSCR covenant thresholds |
