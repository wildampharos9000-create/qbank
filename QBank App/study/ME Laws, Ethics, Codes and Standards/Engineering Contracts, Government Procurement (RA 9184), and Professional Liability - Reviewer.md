---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: "ME Laws, Ethics, Codes and Standards"
topic: "RA 8495, contracts & international codes"
drill: melaw-engineering-contracts-government
board-subject: MESL
tags:
  - me-laws-ethics-codes-and-standards
  - reviewer
  - engineering-contracts
  - ra-9184
  - ra-12009
  - professional-liability
---

# Engineering Contracts, Government Procurement (RA 9184), and Professional Liability - Reviewer

> [!abstract] What this lesson asks for
> - Order the contract document hierarchy and distinguish CIAP Document 102 (private) from 101 (government).
> - Compute progress billings with 15% advance recoupment and 10% retention capped at 50% completion.
> - Screen public bidders using SLCC, NFCC ($K=15$), PCAB, LCRB, and RA 12009 MEARB scoring.
> - Compute Bid, Performance, Advance, and Warranty Securities, structural warranty periods, slippage stages, and liquidated damages.
> - Separate the four liability tracks, apply Civil Code Art. 1723 solidary rules, and compute E&O payouts.
> - Classify critical-path delays under CIAC arbitration (EO 1008) and compute the net award.

Full treatment: [[Engineering Contracts, Government Procurement (RA 9184), and Professional Liability]].

## 1. Terms

- **Contract document precedence:** Order when documents conflict, highest first: (1) Executed Contract Agreement and signed addenda, (2) SCC, (3) GCC, (4) Technical Specifications, (5) Drawings and BOQ, (6) Bid Bulletins and reference standards. Within one tier, words override figures, large-scale details override small-scale drawings, specifications govern quality, and drawings govern dimensions.
- **CIAP Document 102 vs. 101:** CIAP 102 governs private construction (owner acts in 7 days on material submittals and 7 working days on shop drawings; approval does not excuse contractor fabrication or field errors). CIAP 101 with RA 9184 Annex E or RA 12009 IRR governs public works.
- **Variation Order:** Written Change Order (BOQ quantity change) or Extra Work Order (new item). Cumulative positive variations in public infrastructure are generally capped at 10% of original price without higher approval.
- **Two-Envelope System:** Non-discretionary pass/fail screening of Envelope 1 (eligibility and technical) before opening Envelope 2 (financial). Bids exceeding ABC are automatically disqualified.
- **PCAB license and JVA:** Public mechanical works require a PCAB license matching size range and specialty (SP-ME, SP-AC, SP-FP). Firms may pool NFCC and SLCC under a Joint Venture Agreement with a special PCAB JV license.
- **Post-qualification and NOA clock:** The BAC verifies original licenses, tax clearances, and key personnel on the top-ranked bidder. After the Notice of Award (NOA), the winner has 10 calendar days to post Performance Security and sign the contract.
- **RA 12009 (NGPA, 2024):** Effective August 13, 2024 (IRR: GPPB Res. No. 02-2025, February 4, 2025). Adds MEARB alongside LCRB, new fit-for-purpose modes (Competitive Dialogue, Unsolicited Offer with Bid Matching, Direct Acquisition, Direct Sales, Direct Procurement for STI), livestreaming, beneficial ownership disclosure, and remedial compliance alongside blacklisting.
- **Structural defect warranty (Sec. 62.2.3.2):** Excluding *force majeure*: 15 years Permanent (NBCP Types 4 and 5: steel, iron, concrete), 5 years Semi-Permanent (Types 1 to 3, roads, drainage, deep wells), 2 years Other (timber/Bailey bridges, shallow wells).
- **Four-track professional liability:** One negligent act can trigger: (1) Administrative (PRC/BME, RA 8495 Sec. 33, substantial evidence: reprimand, suspension, revocation); (2) Contractual (Civil Code Arts. 1170, 1723, preponderance: damages); (3) Quasi-Delict (Arts. 2176, 2180, preponderance: third-party injury via duty, breach, proximate causation, damage); (4) Criminal (RPC Art. 365 reckless imprudence or RA 8495 Sec. 42 illegal practice, beyond reasonable doubt: PHP 50,000 to 200,000 fine and/or 6 months to 3 years imprisonment under Sec. 42).
- **Vicarious liability and *res ipsa loquitur*:** Under Art. 2180, employers are solidarily liable for employees' negligence unless they prove diligence of a good father of a family in both selection and supervision. *Res ipsa loquitur* presumes negligence when an accident does not normally happen without it and equipment is under the defendant's exclusive control.
- **Risk transfer:** E&O insurance pays civil claims above a deductible up to a policy limit. Limitation of Liability caps ordinary-negligence exposure between commercial parties but is void for gross negligence, fraud, or third-party bodily injury. Comparative-fault indemnity limits each party to its own fault share.
- **CIAC (EO 1008) and RA 9285:** Any arbitration clause in a Philippine construction contract vests original and exclusive jurisdiction in CIAC, even if another forum (e.g., ICC, PDRCI) is named. Awards are executory and appealable only on pure questions of law or integrity grounds. Ladder: Negotiation, Mediation, DAB, CIAC Arbitration, Judicial Review.

![[me-contracts-proc-04-four-track-liability-matrix.webp|420]]
*Four-track liability matrix: statutes, forums, proof standards, and penalties. Reading pack, Section 4.*

## 2. Formulas

![[me-contracts-proc-01-contract-payment-cashflow.webp|420]]
*Contract precedence stack and PHP 30M progress-billing cash flow. Reading pack, Section 1.*

**Progress billing (RA 9184 Annex E, Secs. 4 and 6):** $C$ = TCP (PHP), $w_i$ = cumulative completion fraction, $\Delta w_i=w_i-w_{i-1}$. $$A_{\text{mob}}=0.15C,\quad G_i=C\Delta w_i,\quad R_{\text{adv},i}=0.15G_i$$ $$R_{\text{ret},i}=0.10C\max!\bigl(0,\min(w_i,0.50)-w_{i-1}\bigr),\quad P_{\text{net},i}=G_i-R_{\text{adv},i}-R_{\text{ret},i}$$ On-schedule retention caps at $0.05C$; if behind schedule, 10% continues past 50%.

**Eligibility and MEARB scoring:** $K=15$ is fixed (2016 Revised IRR). A 10% CLC replaces NFCC for Goods only. $B_{\min}$ is the lowest *eligible* bid; $w_t+w_f=1$.

![[me-contracts-proc-02-ra9184-ra12009-eligibility-gate.webp|420]]
*Two-envelope gate and LCRB, MEARB, and HRRB criteria. Reading pack, Section 2.*

$$\text{NFCC}=[(\text{CA}-\text{CL})\times 15]-\text{Ongoing}\ge\text{ABC}$$ $$\text{SLCC}\ge 0.50\text{ABC}\ (\text{Infra/Non-Exp})\quad\text{or}\quad 0.25\text{ABC}\ (\text{Exp})$$ $$S_{\text{fin}}=\left(\frac{B_{\min}}{B_i}\right)\times 100,\quad S_{\text{total}}=w_tS_{\text{tech}}+w_fS_{\text{fin}}$$

**Securities, slippage, and LD (Secs. 27.2, 39.2, 62, 68):**

![[me-contracts-proc-03-securities-warranty-schedule.webp|420]]
*Statutory security percentages and 2/5/15-year warranties. Reading pack, Section 3.*

| Stage | Base | Cash/LOC | BG | Surety |
| :---- | :---- | :---- | :---- | :---- |
| Bid Security | ABC | 2% | 2% | 5% (or BSD) |
| Perf: Goods/Consult | TCP | 5% | 5% | 30% |
| Perf: Infra | TCP | 10% | 10% | 30% |
| Warranty: Infra | TCP | 5% | 10% | 30% |
| Warranty: Goods | TCP | 1% | 1% | N/A |

$$\text{Slippage}=w_{\text{actual}}-w_{\text{planned}},\quad \text{LD}_{\text{daily}}=0.001C_{\text{unperformed}},\quad \text{LD}_{\text{cap}}=0.10C$$ Slippage tiers: $-5\%$ early warning, $-10\%$ warning, $-15\%$ terminal (rescission, forfeiture, blacklisting).

**Art. 1723, E&O payout, and delays:** $S$ = share, $D$ = deductible, $L$ = limit.

![[me-contracts-proc-05-dispute-escalation-delay-types.webp|420]]
*Dispute escalation ladder and critical-path delay matrix. Reading pack, Section 5.*

$$\text{Suit Deadline}=T_{\text{collapse}}+10\text{ yr}\ (T_{\text{collapse}}\le 15\text{ yr}),\quad \text{Payout}=\min(\max(0,S-D),L)$$

| Delay class | Time ext. | Overhead | LD |
| :---- | :---- | :---- | :---- |
| Excusable, Compensable (owner) | Yes | Yes | No |
| Excusable, Non-Compensable (*force majeure*) | Yes | No | No |
| Concurrent (owner + contractor) | Yes | No | No |
| Inexcusable (contractor) | No | No | Yes |

## 3. Worked answers

**1. Progress billing.** On-schedule $C=\text{PHP }30\text{M}$; billings at $25\%,55\%,85\%,100\%$.

- $A_{\text{mob}}=0.15(30\text{M})=\boxed{\text{PHP }4,500,000}$; $R_{\text{ret,max}}=0.05(30\text{M})=\text{PHP }1,500,000$
- B1 ($0\to25\%$): $G=7.5\text{M}$, $R_{\text{adv}}=1.125\text{M}$, $R_{\text{ret}}=0.75\text{M}$, $P_{\text{net}}=\boxed{\text{PHP }5,625,000}$
- B2 ($25\to55\%$): $G=9.0\text{M}$, $R_{\text{adv}}=1.35\text{M}$, $R_{\text{ret}}=0.10(0.25)(30\text{M})=0.75\text{M}$, $P_{\text{net}}=\boxed{\text{PHP }6,900,000}$
- B3 ($55\to85\%$): $G=9.0\text{M}$, $R_{\text{adv}}=1.35\text{M}$, $R_{\text{ret}}=0$, $P_{\text{net}}=\boxed{\text{PHP }7,650,000}$
- B4 ($85\to100\%$): $G=4.5\text{M}$, $R_{\text{adv}}=0.675\text{M}$, $R_{\text{ret}}=0$, $P_{\text{net}}=\boxed{\text{PHP }3,825,000}$
- Check: $4.5\text{M}+24.0\text{M}+1.5\text{M}=\boxed{\text{PHP }30,000,000}$

**2. NFCC, SLCC, LCRB, MEARB (60/40).** Infra $\text{ABC}=\text{PHP }45\text{M}$. A (CA 18.5M, CL 12M, Ong 42M, SLCC 24M, Bid 43.2M, Tech 88); B (14M, 9.5M, 28M, 26.5M, 41.85M, 82); C (22M, 15M, 35M, 25M, 44.1M, 95).

- $\text{SLCC}_{\min}=0.50(45\text{M})=\text{PHP }22.5\text{M}$ (all pass)
- $\text{NFCC}_A=(18.5-12)(15)-42=\text{PHP }55.5\text{M}$ (PASS)
- $\text{NFCC}_B=(14-9.5)(15)-28=\text{PHP }39.5\text{M}<45\text{M}$ (FAIL)
- $\text{NFCC}_C=(22-15)(15)-35=\text{PHP }70.0\text{M}$ (PASS)
- LCRB (A, C): $43.2\text{M}<44.1\text{M}\implies\boxed{\text{Bidder A}}$
- MEARB ($B_{\min}=43.2\text{M}$): $S_A=0.60(88)+0.40(100)=92.80$; $S_C=0.60(95)+0.40(43.2/44.1\times100)=96.18\implies\boxed{\text{Bidder C}}$

**3. Securities, slippage, LD.** Permanent Infra, $\text{ABC}=\text{PHP }42\text{M}$, $\text{TCP}=\text{PHP }40\text{M}$, actual $51\%$ vs. planned $68\%$, $20\%$ unperformed for 35 days.

- Bid (on ABC): 2% $\boxed{\text{PHP }840,000}$ cash; 5% $\boxed{\text{PHP }2,100,000}$ surety
- Perf (on TCP): 10% $\boxed{\text{PHP }4,000,000}$ cash; 30% $\boxed{\text{PHP }12,000,000}$ surety
- Advance: $0.15(40\text{M})=\boxed{\text{PHP }6,000,000}$
- Warranty (on TCP): 5% $\boxed{\text{PHP }2,000,000}$ cash; 10% $\boxed{\text{PHP }4,000,000}$ BG; 30% $\boxed{\text{PHP }12,000,000}$ surety
- Structural warranty: permanent NBCP Type 4/5 $\implies\boxed{15\text{ yr}}$
- Slippage: $51\%-68\%=\boxed{-17.0\%}$ (Terminal Stage)
- $\text{LD}_{35}=35\times0.001\times0.20(40\text{M})=\boxed{\text{PHP }280,000}$ (0.70% TCP; cap PHP 4M)

**4. Art. 1723 and E&O.** Designed and supervised permanent platform; collapse Year 8; damages PHP 18M; 60% PME / 40% contractor; E&O limit PHP 10M, deductible PHP 500k.

- Suit deadline: $8+10=\boxed{\text{Year }18}$
- Solidary exposure: $\boxed{\text{PHP }18,000,000}$; PME share: $0.60(18\text{M})=\boxed{\text{PHP }10,800,000}$
- Insurer payout: $\min(10.8\text{M}-0.5\text{M},10\text{M})=\boxed{\text{PHP }10,000,000}$
- Out-of-pocket: $10.8\text{M}-10\text{M}=\boxed{\text{PHP }800,000}$

**5. CIAC delay settlement.** $C=\text{PHP }18\text{M}$; $T_{\text{orig}}=180\text{ d}$; $T_{\text{actual}}=235\text{ d}$; 12 d typhoon, 18 d owner (PHP 25k/d overhead), 10 d concurrent, 15 d contractor (30% unperformed).

- $\Delta T_{\text{ext}}=12+18+10=\boxed{40\text{ d}}$; $T_{\text{rev}}=180+40=\boxed{220\text{ d}}$; $N_{\text{LD}}=235-220=\boxed{15\text{ d}}$
- $\text{LD}=15\times0.001\times0.30(18\text{M})=\boxed{\text{PHP }81,000}$
- Overhead: $18\times25,000=\boxed{\text{PHP }450,000}$
- Net award (to contractor): $450,000-81,000=\boxed{\text{PHP }369,000}$

## 4. Traps

1. **Bid vs. Performance/Warranty base:** Bid Security uses **ABC**; Performance, Advance, and Warranty use **TCP**.
2. **Retention on net billing:** Always take 10% on **gross billing before** recoupment.
3. **Retention past 50%:** Stop adding retention once an on-schedule project passes 50% (caps at 5% TCP).
4. **Old $K$ values:** Use **$K=15$** for all durations (2016 Revised IRR), not 10, 15, or 20.
5. **CLC on Infrastructure:** A 10% CLC replaces NFCC for **Goods only**.
6. **Ineligible low bidder:** Failing NFCC or SLCC bars winning LCRB or setting $B_{\min}$ in MEARB.
7. **Cash Performance Security:** 5% Goods/Consulting, **10%** Infrastructure (surety is 30% for all).
8. **Art. 1723 clocks:** 15 years runs completion to collapse; 10-year suit clock runs from **collapse**.
9. **Design + supervision:** Supervising construction creates **solidary liability** (100% collectible from either party).
10. **Criminal acquittal:** Does not block civil or PRC cases (lower proof standards); Art. 2177 bars double civil recovery.
11. **Non-compensable delays:** *Force majeure* and concurrent delays earn time extensions only, zero overhead pay.
12. **CIAP 102 on public works:** Public works use CIAP 101 plus RA 9184 Annex E or RA 12009 IRR.
13. **Verbal Change Orders:** Extra cost or time requires a **written**, signed Variation Order.
14. **Foreign arbitration clauses:** Naming ICC or SIAC does not oust **CIAC** under EO 1008.
