---
type: drill-set
generated: drill_to_md
drill: ipe-rcm-rcfa-turnaround
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE Optional: RCM, RCFA, and Turnaround Planning"
companion: "[[Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional)]]"
tags:
  - drill
---
# Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional)]].

## Formulas from memory

> [!question]- RCMF1. PdM inspection spacing bound accounting for procurement and planning lead time
> $\Delta t_{\text{inspect}} \le \min\!\left(\dfrac{\text{P-F}}{2},\; \text{P-F} - t_{\text{lead}}\right)$

> [!question]- RCMF2. Exact average unavailability of a hidden protective device tested at interval FFI
> $U_{\text{avg}} = 1 - \dfrac{\text{MTIVE}}{\text{FFI}}\left(1 - e^{-\text{FFI}/\text{MTIVE}}\right)$

> [!question]- RCMF3. Moubray linear Failure-Finding Interval (FFI) approximation and validity range
> $\text{FFI} \approx 2\,U_{\text{req}}\,\text{MTIVE} = \dfrac{2\,\text{MTIVE}\cdot\text{MTED}}{\text{MMF}_{\text{req}}}$, valid for $U_{\text{req}} \le 0.05$

> [!question]- RCMF4. Risk Priority Number (RPN) and its scale bounds
> $\text{RPN} = S \times O \times D$ ($1$ to $1{,}000$; $D = 10$ is hardest to detect)

> [!question]- RCMF5. MIL-STD-1629A quantitative mode criticality number and item criticality
> $C_m = \alpha\,\beta\,\lambda_p\,t$, and $C_r = \sum_{m=1}^{n} C_m$

> [!question]- RCMF6. Fault Tree Analysis (FTA) OR-gate and AND-gate probabilities for independent events
> $P(\text{OR}) = 1 - \prod (1 - P_i)$; $P(\text{AND}) = \prod P_i$

> [!question]- RCMF7. FTA rare-event approximation and Fussell-Vesely importance of a minimal cut set
> $P(T) \approx \sum_{j=1}^{m} P(M_j)$; $\text{FV}_j \approx P(M_j)/P(T)$

> [!question]- RCMF8. CPM Total Float, Free Float, and Crash Cost Slope
> $TF_i = LS_i - ES_i = LF_i - EF_i$; $FF_i = \min(ES_{\text{succ}}) - EF_i$; $\text{Slope} = (C_{\text{crash}} - C_{\text{norm}})/(t_{\text{norm}} - t_{\text{crash}})$

> [!question]- RCMF9. Earned Value schedule and cost variances and performance indices
> $SV = EV - PV$, $CV = EV - AC$, $\text{SPI} = EV/PV$, $\text{CPI} = EV/AC$

> [!question]- RCMF10. Earned Value EAC, ETC, and TCPI formulas
> $\text{EAC} = \text{BAC}/\text{CPI}$, $\text{ETC} = \text{EAC} - AC$, $\text{TCPI} = (\text{BAC} - EV)/(\text{BAC} - AC)$


## Problems with fresh numbers

### RCM1

A boiler high-pressure trip switch (hidden protective device) has $\text{MTIVE} = 8$ yr. The primary firing-rate pressure controller fails high with $\text{MTED} = 5$ yr. Plant safety policy requires a mean time between overpressure multiple failures of at least $\text{MMF}_{\text{req}} = 250$ yr.

> [!question]- Part 1. Find the maximum tolerable unavailability $U_{\text{req}}$ (as a percentage).
> **Hint**
>
> $U_{\text{req}} = \text{MTED} / \text{MMF}_{\text{req}}$
>
> **Work**
>
> $U_{\text{req}} = 5 / 250 = 0.0200$
>
> **Answer:** $U_req = 2.000$ %

> [!question]- Part 2. Find the required Failure-Finding Interval (FFI) in months using Moubray's linear approximation.
> **Hint**
>
> $\text{FFI} = 2\,U_{\text{req}}\,\text{MTIVE}$ (convert years to months by multiplying by 12)
>
> **Work**
>
> $\text{FFI} = 2(0.0200)(8) = 0.3200$ yr $= 3.84$ months
>
> **Answer:** $FFI = 3.840$ months

> [!question]- Part 3. Verify the exact exponential average unavailability $U_{\text{exact}}$ (in %) at that linear FFI.
> **Hint**
>
> $U_{\text{exact}} = 1 - (\text{MTIVE}/\text{FFI})(1 - e^{-\text{FFI}/\text{MTIVE}})$
>
> **Work**
>
> $U_{\text{exact}} = 1 - (8/0.3200)(1 - e^{-0.3200/8}) = 0.01974$
>
> **Answer:** $U_exact = 1.974$ %

### RCM2

A boiler feedwater pump operates $t = 8400$ h/yr. Its mechanical seal blowout mode has Severity $S = 8$, Occurrence $O = 3$, Detection $D = 5$, part failure rate $\lambda_p = 15 \times 10^{-6}\ \text{h}^{-1}$, mode ratio $\alpha = 0.4$, and conditional effect probability $\beta = 0.9$.

> [!question]- Part 1. Compute the Risk Priority Number (RPN).
> **Hint**
>
> $\text{RPN} = S \times O \times D$
>
> **Work**
>
> $\text{RPN} = 8 \times 3 \times 5 = 120$
>
> **Answer:** $RPN = 120.0$

> [!question]- Part 2. Compute the quantitative mode criticality number $C_m$ (expressed in $10^{-3}$ units).
> **Hint**
>
> $C_m = \alpha\,\beta\,\lambda_p\,t$
>
> **Work**
>
> $C_m = (0.4)(0.9)(15 \times 10^{-6})(8400) = 0.04536 = 45.36 \times 10^{-3}$
>
> **Answer:** $C_m = 45.36$ x 10^-3

### RCM3

A cooling-water fault tree has Top Event $T = A + (B + C)(D + C)$, where $A$ is header rupture ($P(A) = 0.0025$), $B$ is duty pump mechanical fault ($P(B) = 0.04$), $D$ is standby pump start failure ($P(D) = 0.06$), and $C$ is a repeated shared MCC power-bus trip ($P(C) = 0.004$).

> [!question]- Part 1. After Boolean reduction ($T = A + C + BD$), compute the exact Top Event probability $P(T)$ in percent.
> **Hint**
>
> $P(T) = 1 - (1 - P(A))(1 - P(C))(1 - P(B)P(D))$
>
> **Work**
>
> $P(BD) = 0.00240$; $P(T) = 1 - (1 - 0.0025)(1 - 0.004)(1 - 0.00240) = 0.008874$
>
> **Answer:** $P(T) = 0.8874$ %

> [!question]- Part 2. Compute the Fussell-Vesely risk share (%) of the shared power-bus minimal cut set $\{C\}$.
> **Hint**
>
> $\text{FV}_C = P(C) / P(T)$
>
> **Work**
>
> $\text{FV}_C = 0.004 / 0.008874 = 45.1\%$
>
> **Answer:** $FV_C = 45.07$ %

### RCM4

A 15-day boiler turnaround has critical path A-B-D-F-G (15 d) and parallel path A-C-E-F-G (13 d). Crashing 3 days down to 12 days uses B (1 d at PHP 180k/d), D (1 d at PHP 240k/d), and shared activity F (1 d at PHP 300k/d, cheaper than crashing D + C together). Daily lost production margin is PHP 480k/d.

> [!question]- Part 1. Find the total direct crash cost (in PHP thousands).
> **Hint**
>
> Sum the three 1-day crash costs along the optimal sequence.
>
> **Work**
>
> $\text{Crash Cost} = 180 + 240 + 300 = 720$ k PHP
>
> **Answer:** $Crash Cost = 720.0$ k PHP

> [!question]- Part 2. Find the net economic savings of crashing 3 days (in PHP thousands).
> **Hint**
>
> $\text{Net Savings} = 3(\text{Daily Loss}) - \text{Total Crash Cost}$
>
> **Work**
>
> $\text{Net Savings} = 3(480) - 720 = 720$ k PHP
>
> **Answer:** $Net Savings = 720.0$ k PHP

### RCM5

Midway through a process-unit turnaround with $\text{BAC} = \text{PHP } 20000$k, the control team reports $PV = \text{PHP } 11,000$k, $EV = \text{PHP } 9,600$k, and $AC = \text{PHP } 10,000$k.

> [!question]- Part 1. Compute the Schedule Performance Index (SPI) and Cost Performance Index (CPI).
> **Hint**
>
> $\text{SPI} = EV/PV$; $\text{CPI} = EV/AC$
>
> **Work**
>
> $\text{SPI} = 9,600/11,000 = 0.873$; $\text{CPI} = 9,600/10,000 = 0.960$
>
> **Answer:** $SPI = 0.8727$; $CPI = 0.9600$

> [!question]- Part 2. Compute the forecast Estimate at Completion (EAC) in PHP thousands assuming current CPI holds.
> **Hint**
>
> $\text{EAC} = \text{BAC} / \text{CPI}$
>
> **Work**
>
> $\text{EAC} = 20000 / 0.9600 = 20,833$ k PHP
>
> **Answer:** $EAC = 20,833$ k PHP

> [!question]- Part 3. Compute the Estimate to Complete (ETC) in PHP thousands.
> **Hint**
>
> $\text{ETC} = \text{EAC} - AC$
>
> **Work**
>
> $\text{ETC} = 20,833 - 10,000 = 10,833$ k PHP
>
> **Answer:** $ETC = 10,833$ k PHP


## Terms

> [!question]- RCMT1. Operating context (SAE JA1011)
> The specific physical environment, duty cycle, redundancy, fluid corrosiveness, regulatory limits, and shift staffing under which an asset operates.

> [!question]- RCMT2. Hidden failure (RCM)
> A failure mode whose loss of function is not evident to the operating crew under normal running conditions (typical of protective devices), exposing the plant to a multiple failure.

> [!question]- RCMT3. Failure-Finding Task (FFI)
> A scheduled functional test performed on a hidden protective device at a calculated Failure-Finding Interval to verify it still works.

> [!question]- RCMT4. FMECA vs. FMEA
> FMEA identifies failure modes, effects, and controls; FMECA adds a formal qualitative or quantitative Criticality Analysis ranking modes by severity and failure probability.

> [!question]- RCMT5. Action Priority (AIAG-VDA 2019)
> A High/Medium/Low FMEA ranking method that evaluates Severity first, then Occurrence, then Detection, preventing low-severity RPN ties from outranking safety hazards.

> [!question]- RCMT6. Three root-cause levels in RCFA
> Physical root cause (tangible failure mechanism), Human root cause (triggering decision or omission), and Latent/Systemic root cause (organizational or procedural gap).

> [!question]- RCMT7. Minimal Cut Set (MCS) in Fault Tree Analysis
> The smallest combination of basic events whose simultaneous occurrence guarantees the Top Event; a 1-event MCS is a Single Point of Failure (SPOF).

> [!question]- RCMT8. Turnaround Scope Freeze and Discovery Work
> Scope Freeze locks the turnaround work list before detailed planning (target <10% late adds); Discovery Work is unexpected damage found only after opening equipment during execution.

> [!question]- RCMT9. Positive isolation and Master Blind List
> Physical line isolation using rated spades, spectacle blinds, or spool removal (never a closed valve alone) tracked on a numbered Master Blind List from installation through pre-startup removal.


## Theory check

> [!question]- RCMQ1. What percentage of failure modes in Nowlan and Heap (1978) followed age-related wear-out vs. infant mortality (Pattern F)?
> Only 11% (Patterns A, B, and C) were age-related wear-out; 89% were random or early-life, with 68% in Pattern F (infant mortality), where calendar overhauls increase failure rates.

> [!question]- RCMQ2. Under SAE JA1011, what is the mandatory default action if no proactive task is feasible for an evident Safety/Environmental failure mode?
> Mandatory redesign (hardware, redundancy, or operating procedure change); run-to-failure is strictly prohibited.

> [!question]- RCMQ3. Why must Boolean absorption be applied before substituting probabilities into a Fault Tree with a repeated basic event?
> Plugging probabilities directly into gates treats the repeated common-cause event as independent and squares its probability, drastically underestimating Top Event risk.

> [!question]- RCMQ4. What happens in CPM turnaround crashing when a non-critical path loses all its Total Float?
> Both paths become simultaneously critical, so further outage reduction requires crashing either a shared common activity or one activity on each critical path together.

> [!question]- RCMQ5. In Earned Value Management, why does comparing Actual Cost (AC) against Planned Value (PV) mislead turnaround management?
> Because AC vs. PV ignores physical work completed (Earned Value, EV); spending equal to PV looks on budget even when physical progress lags and CPI < 1.0.

> [!question]- RCMQ6. What is the 10/80/10 rule in plant turnaround execution?
> Roughly 10% of outage duration is spent on shutdown and blinding, 80% on mechanical execution, and 10% on pressure testing, de-blinding, and startup.
