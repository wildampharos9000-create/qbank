---
type: drill-set
generated: drill_to_md
drill: melaw-engineering-contracts-government
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: ME Laws, Ethics, Codes and Standards
semester: 4th Year - 2nd Semester
topic: "Engineering Contracts, Government Procurement (RA 9184), and Professional Liability"
companion: "[[Engineering Contracts, Government Procurement (RA 9184), and Professional Liability - Reviewer]]"
tags:
  - drill
---
# Engineering Contracts, Government Procurement (RA 9184), and Professional Liability - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Engineering Contracts, Government Procurement (RA 9184), and Professional Liability - Reviewer]].

## Formulas from memory

> [!question]- ECPLF1. Mobilization advance ($A_{\text{mob}}$) and periodic advance recoupment ($R_{\text{adv},i}$) on a government construction contract (RA 9184 Annex E)
> $$A_{\text{mob}} = 0.15\,C, \qquad R_{\text{adv},i} = 0.15\,G_i$$ where $C$ is the Total Contract Price (PHP) and $G_i = C\,\Delta w_i$ is the gross progress billing $i$ (PHP).

> [!question]- ECPLF2. Periodic retention money ($R_{\text{ret},i}$) and maximum cumulative retention cap for an on-schedule government project
> $$R_{\text{ret},i} = 0.10\,C\,\max\!\bigl(0,\ \min(w_i, 0.50) - w_{i-1}\bigr)$$ with $10\%$ taken on gross billing before deductions up to $50\%$ cumulative completion, capping total held retention at $0.05\,C$.

> [!question]- ECPLF3. Net cash payable ($P_{\text{net},i}$) on progress billing $i$
> $$P_{\text{net},i} = G_i - R_{\text{adv},i} - R_{\text{ret},i}$$ where $G_i$ is gross billing, $R_{\text{adv},i}$ is $15\%$ mobilization recoupment, and $R_{\text{ret},i}$ is retention money withheld (all in PHP).

> [!question]- ECPLF4. Net Financial Contracting Capacity (NFCC) formula, fixed $K$ factor, and passing condition (RA 9184 2016 Revised IRR)
> $$\text{NFCC} = \bigl[(\text{CA} - \text{CL}) \times 15\bigr] - \text{Ongoing} \ge \text{ABC}$$ where $\text{CA}$ is Current Assets, $\text{CL}$ is Current Liabilities, $K = 15$ is fixed regardless of contract duration, and $\text{Ongoing}$ is the value of all uncompleted portions of ongoing contracts.

> [!question]- ECPLF5. Single Largest Completed Contract (SLCC) minimum thresholds under RA 9184 IRR
> $$\text{SLCC} \ge 0.50\,\text{ABC}$$ for Infrastructure Projects and Non-Expendable Goods/Services, and $$\text{SLCC} \ge 0.25\,\text{ABC}$$ for Expendable Supplies (adjusted to current prices via PSA CPI).

> [!question]- ECPLF6. RA 12009 MEARB (and QCBE) normalized financial score ($S_{\text{fin}}$) and combined score ($S_{\text{total}}$)
> $$S_{\text{fin}} = \left(\frac{B_{\min}}{B_i}\right) \times 100, \qquad S_{\text{total}} = w_t\,S_{\text{tech}} + w_f\,S_{\text{fin}}$$ where $B_{\min}$ is the lowest financial bid among eligible bidders, $B_i$ is bidder $i$'s bid, and $w_t + w_f = 1$.

> [!question]- ECPLF7. Statutory Bid Security and Performance Security percentages and base amounts under RA 9184 IRR (Secs. 27.2 and 39.2)
> **Bid Security (based on ABC):** $2\%$ cash/check/irrevocable LOC/bank draft/bank guarantee, $5\%$ surety bond, or a notarized Bid Securing Declaration (BSD). **Performance Security (based on TCP, within 10 calendar days of NOA):** $5\%$ (Goods/Consulting) or $10\%$ (Infrastructure) cash/LOC/bank guarantee, or $30\%$ surety bond.

> [!question]- ECPLF8. Infrastructure Warranty Security percentages (Sec. 62.2.3.3) and structural defect warranty periods (Sec. 62.2.3.2)
> **Infrastructure Warranty Security (of TCP, valid 1 year from Final Acceptance):** $5\%$ cash/LOC, $10\%$ bank guarantee, or $30\%$ surety bond. **Structural warranty periods:** $15$ years (Permanent, NBCP Types 4 and 5), $5$ years (Semi-Permanent, Types 1 to 3), and $2$ years (Other structures).

> [!question]- ECPLF9. Daily liquidated damages ($\text{LD}_{\text{daily}}$), rescission cap, and negative slippage intervention thresholds (RA 9184 Sec. 68 & Annex E)
> $$\text{LD}_{\text{daily}} = 0.001 \times C_{\text{unperformed}}$$ per calendar day of unexcused delay, with rescission triggered at $\text{LD}_{\text{cum}} \ge 0.10\,C$. Physical slippage $= w_{\text{actual}} - w_{\text{planned}}$ triggers Early Warning at $-5\%$, Warning at $-10\%$, and Terminal Stage (termination/blacklisting) at $-15\%$ or worse.

> [!question]- ECPLF10. Errors & Omissions (E&O) insurer payout formula and Civil Code Art. 1723 suit-filing deadline
> $$\text{Insurer Payout} = \min\bigl(\max(0,\ S - D),\ L\bigr)$$ where $S$ is the engineer's damage share, $D$ is the deductible, and $L$ is the policy limit. Under Art. 1723, collapse must occur within $15$ years of completion and the filing deadline is $\text{Year}_{\text{collapse}} + 10$ years.


## Problems with fresh numbers

### ECPLP1

A mechanical contractor executes an on-schedule PHP 32 million chilled-water plant contract under RA 9184 Annex E payment rules. The contractor draws the full 15% mobilization advance before starting work. Billing 1 covered 0% to 15% physical accomplishment, and Billing 2 moves cumulative accomplishment from 15% to 75%.

> [!question]- Part 1. Find the initial 15% mobilization advance and the maximum cumulative retention cap (for on-schedule work) in PHP million.
> **Hint**
>
> $A_{\text{mob}} = 0.15\,C$ and $R_{\text{ret,max}} = 0.10(0.50\,C) = 0.05\,C$.
>
> **Work**
>
> $A_{\text{mob}} = 0.15(32) = 4.80\text{ PHP M}$; $R_{\text{ret,max}} = 0.05(32) = 1.60\text{ PHP M}$.
>
> **Answer:** $A_mob = 4.800$ PHP million; $R_ret,max = 1.600$ PHP million

> [!question]- Part 2. For Billing 2 (15% to 75%), find the retention money withheld and the net cash payable in PHP million.
> **Hint**
>
> Retention applies only to the band from 15% up to 50%, while 15% advance recoupment applies to the full gross billing $G_2$.
>
> **Work**
>
> $G_2 = 32(0.60) = 19.200\text{ PHP M}$; $R_{\text{adv},2} = 0.15(19.200) = 2.880\text{ PHP M}$; $R_{\text{ret},2} = 0.10(32)(0.50 - 15/100) = 1.120\text{ PHP M}$; $P_{\text{net},2} = 19.200 - 2.880 - 1.120 = 15.200\text{ PHP M}$.
>
> **Answer:** $R_ret,2 = 1.120$ PHP million; $P_net,2 = 15.200$ PHP million

### ECPLP2

A government hospital bids out a central HVAC infrastructure project with $\text{ABC} = \text{PHP } 80$ million. A mechanical contractor submits audited financial statements showing Current Assets $= \text{PHP } 18.0$ million, Current Liabilities $= \text{PHP } 12.5$ million, and uncompleted ongoing contracts totaling PHP 26 million.

> [!question]- Part 1. Find the minimum required Single Largest Completed Contract (SLCC) for this infrastructure project in PHP million.
> **Hint**
>
> For Infrastructure Projects under RA 9184 IRR, $\text{SLCC}_{\min} = 0.50\,\text{ABC}$.
>
> **Work**
>
> $\text{SLCC}_{\min} = 0.50(80) = 40.00\text{ PHP M}$.
>
> **Answer:** $SLCC_min = 40.00$ PHP million

> [!question]- Part 2. Compute the contractor's NFCC ($K = 15$) and its NFCC margin ($\text{NFCC} - \text{ABC}$; negative means disqualified) in PHP million.
> **Hint**
>
> $\text{NFCC} = [(\text{CA} - \text{CL}) \times 15] - \text{Ongoing}$.
>
> **Work**
>
> $\text{NFCC} = [(18.0 - 12.5) \times 15] - 26 = 56.50\text{ PHP M}$; $\text{Margin} = 56.50 - 80 = -23.50\text{ PHP M}$.
>
> **Answer:** $NFCC = 56.50$ PHP million; $Margin = -23.50$ PHP million

### ECPLP3

Under RA 12009 MEARB evaluation for a chilled-water plant, two Envelope 1 eligible bidders advance to financial scoring with a 65% Technical / 35% Financial weighting. Bidder A bids PHP 34.2 million (the lowest eligible bid) with a technical score of 85. Bidder C bids PHP 37.5 million with a technical score of 93.

> [!question]- Part 1. Find Bidder C's normalized financial score $S_{\text{fin},C}$.
> **Hint**
>
> $S_{\text{fin},C} = (B_{\min} / B_C) \times 100$, where $B_{\min} = B_A$.
>
> **Work**
>
> $S_{\text{fin},C} = (34.2 / 37.5) \times 100 = 91.20$.
>
> **Answer:** $S_fin,C = 91.20$ pts

> [!question]- Part 2. Compute the combined MEARB scores $S_{\text{total},A}$ and $S_{\text{total},C}$.
> **Hint**
>
> $S_{\text{total}} = w_t S_{\text{tech}} + w_f S_{\text{fin}}$, with $S_{\text{fin},A} = 100$.
>
> **Work**
>
> $S_{\text{total},A} = (65/100)(85) + (35/100)(100) = 90.25$; $S_{\text{total},C} = (65/100)(93) + (35/100)(91.20) = 92.37$.
>
> **Answer:** $S_total,A = 90.25$ pts; $S_total,C = 92.37$ pts

### ECPLP4

A water district bids out a permanent booster pumping station (infrastructure project) with $\text{ABC} = \text{PHP } 71$ million, awarded at a Total Contract Price of $\text{TCP} = \text{PHP } 64$ million. Mid-project, actual physical accomplishment is 54% versus planned accomplishment of 71%. At the original completion date, 20% of the contract remains unperformed for 20 unexcused calendar days.

> [!question]- Part 1. Find the minimum Cash Bid Security (2% of ABC) and Surety Bond Performance Security (30% of TCP) in PHP million.
> **Hint**
>
> Bid Security is based on ABC; Performance Security is based on TCP.
>
> **Work**
>
> $\text{Bid Security} = 0.02(71) = 1.42\text{ PHP M}$; $\text{Performance Security} = 0.30(64) = 19.20\text{ PHP M}$.
>
> **Answer:** $Bid Sec (cash) = 1.420$ PHP million; $Perf Sec (surety) = 19.20$ PHP million

> [!question]- Part 2. Compute the physical slippage (include negative sign) in percent.
> **Hint**
>
> $\text{Slippage} = w_{\text{actual}} - w_{\text{planned}}$.
>
> **Work**
>
> $\text{Slippage} = 54\% - 71\% = -17.0\%$.
>
> **Answer:** $Slippage = -17.00$ %

> [!question]- Part 3. Compute the accrued liquidated damages in PHP thousand and the 10% rescission cap in PHP million.
> **Hint**
>
> $\text{LD} = 0.001 \times C_{\text{unperformed}} \times N_{\text{days}}$; cap $= 0.10\,\text{TCP}$.
>
> **Work**
>
> $C_{\text{unperformed}} = (20/100)(64) = 12.80\text{ PHP M}$; $\text{LD} = 0.001(12.80 \times 1000)(20) = 256.0\text{ PHP k}$; $\text{LD}_{\text{cap}} = 0.10(64) = 6.40\text{ PHP M}$.
>
> **Answer:** $LD = 256.0$ PHP thousand; $LD_cap = 6.400$ PHP million

### ECPLP5

A PME designs and supervises a permanent structural-steel rooftop cooling-tower platform. In Year 12 after building completion, the platform collapses, causing total proven damages of PHP 36 million. A court apportions internal fault at 60% PME and the remainder to the contractor. The PME carries an E&O policy with a PHP 8.0 million limit and a PHP 0.25 million deductible.

> [!question]- Part 1. Under Civil Code Art. 1723, what is the latest year after building completion in which the owner can file suit?
> **Hint**
>
> Because collapse occurred within 15 years, the owner has 10 years from the collapse date to file suit.
>
> **Work**
>
> $\text{Filing Deadline} = 12 + 10 = \text{Year } 22$.
>
> **Answer:** $Deadline Year = 22.00$ years

> [!question]- Part 2. Compute the PME's internal fault share, E&O insurer payout, and PME out-of-pocket cost in PHP million.
> **Hint**
>
> $\text{Payout} = \min(\max(0, S - D), L)$ and $\text{Out-of-Pocket} = S - \text{Payout}$.
>
> **Work**
>
> $S = (60/100)(36) = 21.60\text{ PHP M}$; $\text{Payout} = \min(\max(0, 21.60 - 0.25), 8.0) = 8.00\text{ PHP M}$; $\text{OOP} = 21.60 - 8.00 = 13.60\text{ PHP M}$.
>
> **Answer:** $PME Share = 21.60$ PHP million; $Insurer Payout = 8.000$ PHP million; $PME Out-of-Pocket = 13.60$ PHP million

### ECPLP6

A PHP 34 million steam-piping retrofit with an original duration of 240 calendar days finishes in 288 calendar days. A CIAC tribunal verifies four non-overlapping critical-path delay blocks: 12 days typhoon shutdown (force majeure), 12 days late owner-supplied valves (contractor extended overhead = PHP 15 thousand/day), 4 days concurrent delay, and 20 days contractor procurement delay (with 20% of the contract unperformed).

> [!question]- Part 1. Find the approved contract time extension and revised contract duration in calendar days.
> **Hint**
>
> Sum force majeure, owner-caused, and concurrent delays for $\Delta T_{\text{ext}}$.
>
> **Work**
>
> $\Delta T_{\text{ext}} = 12 + 12 + 4 = 28\text{ days}$; $T_{\text{revised}} = 240 + 28 = 268\text{ days}$.
>
> **Answer:** $Time Extension = 28.00$ days; $Revised Duration = 268.0$ days

> [!question]- Part 2. Compute the owner's liquidated damages ($0.1\%$/day of unperformed scope), the contractor's compensable overhead claim, and the net CIAC adjustment payable to the contractor (negative if owed to owner) in PHP thousand.
> **Hint**
>
> Only owner-caused days earn overhead; only inexcusable days incur LD.
>
> **Work**
>
> $\text{LD} = 0.001(6.80 \times 1000)(20) = 136.0\text{ PHP k}$; $\text{Overhead} = 12(15) = 180.0\text{ PHP k}$; $\text{Net} = 180.0 - 136.0 = 44.0\text{ PHP k}$.
>
> **Answer:** $LD = 136.0$ PHP thousand; $Overhead Claim = 180.0$ PHP thousand; $Net to Contractor = 44.00$ PHP thousand


## Terms

> [!question]- ECPLT1. CIAP Document 102 vs. CIAP Document 101
> **CIAP Document 102** is the *Uniform General Conditions of Contract for Private Construction* in the Philippines; **CIAP Document 101** is the *General Conditions of Contract for Government Construction* (read with RA 9184 Annex E and the RA 12009 IRR).

> [!question]- ECPLT2. Change Order vs. Extra Work Order
> A **Change Order** modifies quantities or scope of existing Bill of Quantities (BOQ) items, whereas an **Extra Work Order** introduces new work items not in the original BOQ; both require written approval, and cumulative positive variations on public works are generally capped at $10\%$ of the original contract price.

> [!question]- ECPLT3. Retention Money
> A $10\%$ holdback deducted from each gross progress billing (before other deductions) up to $50\%$ cumulative completion for on-schedule work (capping at $5\%$ of TCP) to secure defect correction and subcontractor payment until Final Acceptance.

> [!question]- ECPLT4. Two-Envelope System (non-discretionary pass/fail criterion)
> A public bidding procedure where the BAC opens Envelope 1 (Eligibility and Technical Documents) first on a strict pass/fail basis; any bidder who misses a required document or fails NFCC/SLCC is rated failed and their Envelope 2 (Financial Proposal) is returned unopened.

> [!question]- ECPLT5. Bid Securing Declaration (BSD)
> A notarized undertaking under RA 9184 IRR Sec. 27.2 submitted in lieu of cash or a surety bond as Bid Security; it requires no upfront fee, but defaulting exposes the bidder to automatic blacklisting and administrative penalties.

> [!question]- ECPLT6. MEARB (Most Economically Advantageous Responsive Bid)
> An award criterion introduced by **RA 12009 (NGPA)** alongside LCRB that weights technical quality and life-cycle cost (such as chiller COP, energy efficiency, and reliability) together with normalized bid price.

> [!question]- ECPLT7. Solidary Liability (*in solidum*) under Civil Code Art. 1723
> Liability triggered when a design engineer or architect also supervises construction: the owner can legally collect $100\%$ of the collapse judgment from the engineer alone, leaving the engineer to seek reimbursement from the contractor for its internal fault share.

> [!question]- ECPLT8. Vicarious Liability (Civil Code Art. 2180)
> Direct and solidary civil liability of an engineering firm or industrial employer for damages caused by employed engineers or technicians acting within their assigned duties, unless the employer proves diligence of a good father of a family (*bonus pater familias*) in both selection and supervision.

> [!question]- ECPLT9. *Res Ipsa Loquitur*
> An evidentiary doctrine ("the thing speaks for itself") presuming negligence when an accident, such as a newly hydrotested pressure vessel rupturing at half its rated MAWP, would not ordinarily occur without negligence and the equipment was under the defendant's exclusive control.

> [!question]- ECPLT10. CIAC (Construction Industry Arbitration Commission, EO 1008)
> The specialized Philippine arbitral body created by Executive Order No. 1008 with original and exclusive jurisdiction over private and government construction contract disputes whenever the parties agree to arbitrate.


## Theory check

> [!question]- ECPLC1. In a construction contract, how are conflicts resolved between Technical Specifications and Contract Drawings, and between written words and numeric figures?
> **Technical Specifications** outrank Contract Drawings (specifications govern material grades and quality while drawings govern physical dimensions and locations). Within the same tier, **written words prevail over numeric figures** and large-scale specific details prevail over general small-scale drawings.

> [!question]- ECPLC2. Under CIAP Document 102, does an owner's approval of a contractor's shop drawings relieve the contractor of responsibility for fabrication or field-dimension errors?
> **No.** Under CIAP Document 102 Sec. 7.04, shop-drawing approval verifies general design conformance only; the contractor remains fully responsible for field dimensions, fabrication errors, and defective workmanship.

> [!question]- ECPLC3. When can a bidder submit a 10% Committed Line of Credit (CLC) in place of an NFCC computation under RA 9184 IRR?
> A $10\%$ Committed Line of Credit from a Universal or Commercial Bank is allowed in lieu of NFCC **only for Goods procurement**, never for Infrastructure Projects (RA 9184 IRR Secs. 23.4.1.4 and 23.4.2.6).

> [!question]- ECPLC4. What happens in Philippine public bidding if a contractor submits the lowest price but fails NFCC, or submits a bid price above the ABC?
> A bidder who fails NFCC (or SLCC) is disqualified at Envelope 1 before Envelope 2 is opened, so its price cannot win LCRB or anchor $B_{\min}$ in MEARB. Any bid exceeding the **ABC** is automatically disqualified.

> [!question]- ECPLC5. If a PME is acquitted of criminal reckless imprudence (RPC Art. 365), can the PME still lose a civil tort suit or face PRC/BME license revocation?
> **Yes.** Criminal conviction requires *proof beyond reasonable doubt*, whereas civil quasi-delict requires *preponderance of evidence* and PRC/BME administrative discipline requires only *substantial evidence*. However, Civil Code Art. 2177 bars double civil recovery for the same act.

> [!question]- ECPLC6. What are the four cumulative elements required to prove quasi-delict (*culpa aquiliana*) against an engineer under Civil Code Art. 2176?
> (1) **Duty of care** (professional standard of care), (2) **Breach of duty**, (3) **Proximate causation** (direct, continuous cause without efficient intervening cause), and (4) **Actual damage or injury**.

> [!question]- ECPLC7. If a Philippine factory construction contract contains an arbitration clause naming ICC or SIAC, does CIAC still have jurisdiction?
> **Yes.** Under EO 1008 and CIAC Revised Rules Sec. 4.1 (affirmed by RA 9285), the mere presence of any arbitration clause in a Philippine construction contract automatically vests original and exclusive jurisdiction in **CIAC**.

> [!question]- ECPLC8. How do the four critical-path delay classes differ in granting time extensions, extended overhead compensation, and liquidated damages?
> **Excusable Compensable** (owner delay): time extension + overhead, no LD. **Excusable Non-Compensable** (force majeure) and **Concurrent Delay**: time extension only, no overhead, no LD. **Inexcusable Delay** (contractor fault): no time extension, no overhead, owner charges LD.
