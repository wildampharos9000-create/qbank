---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
subtopic:
  - "Materials handling & industrial equipment"
  - "Plant maintenance, reliability & turnaround engineering"
concepts:
  - "Nowlan and Heap six conditional failure-rate patterns (11% age-related vs. 89% random or early-life)"
  - "SAE JA1011 seven RCM questions, operating context, and primary vs. secondary functions"
  - "RCM consequence hierarchy (Hidden, Safety/Environmental, Operational, Non-Operational)"
  - "Proactive task hierarchy (on-condition PdM, scheduled restoration, scheduled discard) and default actions"
  - "Failure-Finding Interval (FFI) for hidden protective devices (exact exponential vs. Moubray linear approximation)"
  - "FMEA vs. FMECA (IEC 60812:2018 and MIL-STD-1629A), RPN arithmetic flaws, and AIAG-VDA Action Priority"
  - "Quantitative FMECA mode criticality number (Cm) and item criticality (Cr)"
  - "Root Cause Failure Analysis (RCFA): physical, human, and latent root causes; 5 P's evidence preservation"
  - "Structured RCFA methods (5 Whys, Ishikawa 6M, Apollo causal logic tree, IEC 62740, Fault Tree Analysis)"
  - "Quantitative Fault Tree Analysis (FTA): AND/OR gates, Boolean absorption, minimal cut sets, and common-cause failures"
  - "Plant turnaround (TAR) lifecycle phases, T-12 to T-0 planning milestones, scope freeze, and discovery work"
  - "Critical Path Method (CPM): forward/backward pass, Total Float, Free Float, and time-cost crashing"
  - "Turnaround Earned Value Management (PV, EV, AC, SV, CV, SPI, CPI, EAC, ETC, TCPI)"
  - "Turnaround safety governance: LOTO, positive isolation blind lists, Permit-to-Work (PTW), and SIMOPS"
sources:
  - "SAE JA1011:2009 & SAE JA1012:2011, Evaluation Criteria and Guide to the Reliability-Centered Maintenance (RCM) Standard"
  - "John Moubray, Reliability-Centered Maintenance (RCM II), 2nd ed. (Industrial Press, 1997), Ch. 1-8"
  - "F. S. Nowlan and H. F. Heap, Reliability-Centered Maintenance, US DoD Report AD-A066579 (1978)"
  - "IEC 60812:2018, Failure Modes and Effects Analysis (FMEA and FMECA); MIL-STD-1629A; AIAG & VDA FMEA Handbook (2019)"
  - "IEC 62740:2015, Root Cause Analysis (RCA); Robert Latino et al., Root Cause Analysis: Improving Performance for Bottom-Line Results, 5th ed."
  - "W. E. Vesely et al., Fault Tree Handbook (NUREG-0492, US NRC, 1981) & NASA Fault Tree Handbook (2002)"
  - "Tom Lenahan, Turnaround, Shutdown and Outage Management (Elsevier, 2006); Joel Levitt, Managing Maintenance Shutdowns and Outages (Industrial Press, 2004)"
  - "ISO 14224:2016, Collection and Exchange of Reliability and Maintenance Data for Equipment; PMI PMBOK Guide (EVM and CPM)"
  - "[[Industrial Energy Management and Maintenance Engineering]] (prerequisite pack, Sections 4-5)"
status: unread
board-subject: PIPE
tags:
  - reading-pack
  - pipe
  - industrial-plant-engineering
  - rcm
  - rcfa
  - fmea
  - fault-tree-analysis
  - turnaround-planning
  - optional
semester: 4th Year - 2nd Semester
needs:
  - "[[Industrial Energy Management and Maintenance Engineering]]"
---

# Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional)

> [!abstract] Overview
> - **Section 1** develops **Reliability-Centered Maintenance (RCM)** under SAE JA1011 and Moubray's RCM II: the Nowlan and Heap six failure-rate patterns, the seven RCM questions, the consequence decision diagram, proactive task criteria, and exact vs. approximate **Failure-Finding Intervals (FFI)** for hidden protective devices (**Worked Example 1**).
> - **Section 2** covers **FMEA and FMECA** (IEC 60812 and MIL-STD-1629A): Risk Priority Number ($\text{RPN} = S \times O \times D$), why ordinal RPN ties mask high-severity safety hazards, the AIAG-VDA Action Priority (AP) table, and quantitative criticality numbers $C_m$ and $C_r$ (**Worked Example 2**).
> - **Section 3** builds **Root Cause Failure Analysis (RCFA)** under IEC 62740: physical, human, and latent cause levels, the 5 P's of evidence preservation, structured RCA tools, and **Quantitative Fault Tree Analysis (FTA)** with Boolean reduction, minimal cut sets, and common-cause failure traps (**Worked Example 3**).
> - **Section 4** treats **Plant Turnaround (TAR) Planning and Control**: lifecycle phases, scope-freeze discipline, Critical Path Method (CPM) networks and time-cost crashing (**Worked Example 4**), Earned Value Management (SPI, CPI, EAC) and discovery-work contingency (**Worked Example 5**), plus LOTO, blind lists, and Permit-to-Work safety governance.
> - **Section 5, the Solving Guide, and Appendices A to C** provide seven folded self-checks, five 3-minute board solving patterns, a grouped formula sheet, twelve exam traps, and the source and figure index.

**Sources.** Authoritative reliability and plant-engineering standards and textbooks: SAE JA1011:2009 and SAE JA1012:2011; John Moubray, *Reliability-Centered Maintenance (RCM II)* (2nd ed., 1997); F. S. Nowlan and H. F. Heap, *Reliability-Centered Maintenance* (US DoD, 1978); IEC 60812:2018 (FMEA/FMECA), MIL-STD-1629A, and the AIAG-VDA FMEA Handbook (2019); IEC 62740:2015 (RCA) and W. E. Vesely et al., *Fault Tree Handbook* (NUREG-0492); Tom Lenahan, *Turnaround, Shutdown and Outage Management* (2006) and Joel Levitt, *Managing Maintenance Shutdowns and Outages* (2004). Terminology and base reliability notation build directly on [[Industrial Energy Management and Maintenance Engineering]] (Sections 4 and 5).

**How to read this pack.** Sections 1.1 to 1.3, 2.1, 3.1 to 3.2, 4.1, and 4.4 establish engineering frameworks, decision logic, and field governance. Sections 1.4, 2.2 to 2.3, 3.3, and 4.2 to 4.3 carry the quantitative methods: Failure-Finding Intervals, FMECA criticality numbers, Fault Tree Boolean probability, CPM crashing, and Earned Value forecasting. Read each physical plant scenario and diagram before computing the worked examples.

**Assumed background.** Basic maintenance strategies (breakdown, PM, PdM), the P-F interval curve ($\Delta t_{\text{inspect}} \le \frac{1}{2}\,\text{P-F}$), the seven RCM questions in summary form, TPM, OEE, MTBF, MTTR, and inherent vs. operational availability from [[Industrial Energy Management and Maintenance Engineering]]; industrial piping isolation hardware from [[Piping Systems]]; exponential reliability $R(t) = e^{-\lambda t}$ and introductory project scheduling from [[Managing Engineering Operations and Innovation]].

---

## 1. Reliability-Centered Maintenance (RCM) under SAE JA1011

In a chemical plant, refinery, or power station, maintenance teams often open a running centrifugal pump or steam turbine every 12 months because a vendor manual specifies an annual overhaul. Mechanics disturb seated bearings, break flange gaskets, and reassemble seals under field tolerances rather than factory clean-room conditions. Within three weeks of restart, the newly overhauled machine vibrates harder and leaks worse than before it was touched. **Reliability-Centered Maintenance (RCM)** exists to stop arbitrary calendar teardowns by matching every maintenance task to the actual physics and consequence of each failure mode *(Moubray, RCM II, Ch. 1, pp. 14-16; SAE JA1011:2009)*.

### 1.1 The six failure-rate patterns (Nowlan and Heap, 1978)

Traditional calendar Preventive Maintenance (PM) rests on one assumption: that every mechanical part wears out smoothly with age like a brake pad, so replacing it just before its wear-out age prevents breakdown. In 1978, F. S. Nowlan and H. F. Heap analyzed United Airlines actuarial records across complex mechanical, hydraulic, and electrical assemblies and found that conditional failure probability $h(t)$ follows **six distinct patterns** *(Nowlan & Heap, 1978, p. 46, Exhibit 2.13; Moubray, RCM II, Ch. 1, p. 15)*.

![[ipe-rcm-01-six-failure-patterns.webp|700]]
*Figure 1. Nowlan and Heap (1978) six conditional failure-rate patterns showing that only 11% of studied failure modes exhibit age-related wear-out (Patterns A, B, C), while 89% show random or infant-mortality behavior (Patterns D, E, F).*

| Pattern | Shape of Hazard Rate $h(t)$ | Weibull $\beta$ Equivalent | Share in Study | Physical Mechanism Examples | Effect of Fixed-Interval Overhaul (PM) |
|---|---|---|---|---|---|
| **A (Bathtub)** | High infant mortality, flat useful life, sharp wear-out knee | $\beta < 1 \to 1 \to > 1$ | $4\%$ | Reciprocating engine liners, some rolling bearings under steady load | Helps only if interval sits just before wear-out knee |
| **B (Wear-Out)** | Constant or slowly rising, then steep wear-out zone | $\beta > 1$ | $2\%$ | Pump impellers in abrasive slurry, belt drives, refractory linings | Classic PM case: scheduled restoration or discard works |
| **C (Slowly Rising)** | Steady upward slope with no distinct wear-out age | $\beta \approx 1.1\text{--}1.5$ | $5\%$ | Structural fatigue, slow corrosion thinning in piping | Limited PM value because no sharp age limit exists |
| **D (Low then Steady)** | Low when new, rises rapidly to constant random level | Break-in then $\beta = 1$ | $7\%$ | Complex hydraulic valves and pneumatic actuators | Calendar overhaul adds no reliability benefit |
| **E (Random)** | Constant failure probability at every age | $\beta = 1$ | $14\%$ | Ball bearings under random shock, electronic relays, random overloads | Wastes remaining useful life (memoryless exponential hazard) |
| **F (Infant Mortality)** | High failure rate immediately after install/repair, then flat | $\beta < 1$ then $1$ | **$68\%$** | Complex assemblies disturbed by assembly errors, misalignment, contamination | **Actively harmful**: every overhaul re-injects infant-mortality risk |

> [!tip] Quick fact
> In the Nowlan and Heap study, only **$11\%$** of failure modes (Patterns A, B, and C combined) show age-related wear-out where fixed-interval replacement can help. The remaining **$89\%$** (Patterns D, E, and F) have no wear-out age; for the **$68\%$** in Pattern F, unnecessary calendar overhauls increase failure rates by re-introducing maintenance-induced infant mortality *(Nowlan & Heap, 1978; Moubray, RCM II, Ch. 1)*.

The exact percentages come from civil aviation components and vary by industry, so a plant engineer never copies aviation percentages blindly onto a cement kiln or sugar mill. The engineering lesson is universal: before setting a fixed overhaul interval, check CMMS failure history to confirm that a genuine wear-out knee exists. When failures are random or infant-mortality driven, non-intrusive **on-condition (PdM)** monitoring outperforms calendar teardowns.

### 1.2 SAE JA1011 seven questions, operating context, and functional failures

[[Industrial Energy Management and Maintenance Engineering]] (§4.3) listed the seven RCM questions in order. **SAE JA1011:2009** (*Evaluation Criteria for Reliability-Centered Maintenance Processes*) sets the strict conformance standard separating genuine RCM from informal "RCM-lite" checklists *(SAE JA1011, Sec. 5)*.

> [!info] Operating context
> The **operating context** defines the specific physical environment, duty cycle (continuous vs. standby), redundancy, raw-material corrosiveness, regulatory limits, and shift staffing under which an asset operates *(Moubray, RCM II, Ch. 2; SAE JA1011, Sec. 5.1)*.
>
> Two identical centrifugal pumps can have completely different RCM plans: a single-train high-temperature boiler feedwater pump demands online vibration monitoring and rapid spares staging, whereas one of three redundant cold-water transfer pumps may safely run to failure.

In Questions 1 through 4 (the failure-analysis half, which matches the fields of an engineering FMEA):
1. **Functions (Q1)** must carry measurable performance standards using a verb-object-standard template (e.g., *"transfer treated boiler feedwater from the deaerator to the boiler drum at not less than $45\ \text{m}^3/\text{h}$ against $4.2\ \text{MPa}$ discharge head"*). RCM separates **primary functions** (why the owner bought the machine) from **secondary functions** (containment, safety trips, structural support, environmental compliance, control gauges). Secondary functions often drive the highest safety risk.
2. **Functional failures (Q2)** capture both **total loss** (pumps zero flow) and **partial loss** (pumps below $45\ \text{m}^3/\text{h}$, which breaches the performance standard).
3. **Failure modes (Q3)** state the specific physical cause at a level where a maintenance action can target it (e.g., *"impeller wear ring eroded by suspended solids"* rather than vague *"pump broken"*).
4. **Failure effects (Q4)** record what happens if no proactive task is performed: evidence to operators (alarms, leaks, gauges), safety or environmental hazards, production impact, physical secondary damage, and repair resources required *(SAE JA1011, Sec. 5.4)*.

### 1.3 RCM consequence hierarchy and task selection logic

Questions 5, 6, and 7 form the **RCM Decision Diagram**. RCM prioritizes consequences strictly before selecting tasks: safety and hidden protective failures sit ahead of pure repair economics *(Moubray, RCM II, Ch. 5–8; SAE JA1012:2011)*.

![[ipe-rcm-02-rcm-decision-diagram.webp|700]]
*Figure 2. SAE JA1011 and Moubray RCM consequence classification and task selection hierarchy, mapping Hidden (H), Safety/Environmental (S/E), Operational (O), and Non-Operational (N) paths to proactive tasks and default actions.*

Under **Question 5**, every failure mode is classified into one of four consequence categories:
- **Hidden failure consequences (H):** The failure is **not evident** to the operating crew during normal running (e.g., a seized boiler safety relief valve, a fouled standby lube-oil pump check valve, or a corroded high-pressure trip switch). A hidden failure causes no immediate harm alone, but it exposes the plant to a **multiple failure** if the protected system later experiences a demand.
- **Safety and environmental consequences (S/E):** An evident failure that could injure or kill a person, or breach a statutory environmental regulation (e.g., Philippine Clean Air Act RA 8749 or Clean Water Act RA 9275 limits).
- **Operational consequences (O):** An evident failure that reduces output, product quality, customer service, or plant efficiency in addition to direct repair cost.
- **Non-operational consequences (N):** An evident failure involving direct repair cost only (e.g., a failed standby pump with a healthy duty pump and fast repair time).

Under **Question 6**, RCM evaluates three **proactive tasks** in strict order of preference, requiring each task to be both **technically feasible** (matches the failure physics) and **worth doing** (reduces safety/environmental risk to a tolerable level, or costs less over time than the failure consequences it prevents):
1. **Scheduled On-Condition Task (PdM):** Preferred first because it leaves healthy equipment undisturbed. Technically feasible only when a clear potential failure condition exists, the P-F interval is reasonably consistent, and the inspection interval is shorter than the P-F interval.
2. **Scheduled Restoration Task (PM Overhaul):** Technically feasible only when there is an identifiable wear-out age (Patterns A or B), most items survive to that age, and refurbishment restores original resistance to failure.
3. **Scheduled Discard Task (PM Replacement):** Technically feasible only when a clear safe-life or economic-life age limit exists before wear-out.

Under **Question 7**, when no proactive task is both technically feasible and worth doing, RCM mandates a **default action** dictated by consequence class:
- For **Safety/Environmental (S/E):** **Mandatory redesign** (change hardware, add redundancy, or revise operating procedure). Run-to-failure is forbidden.
- For **Hidden (H):** **Scheduled Failure-Finding Task** (periodic functional testing of the protective device to verify it still works). If no failure-finding task can achieve the required availability, redesign is mandatory when the multiple failure threatens safety.
- For **Operational (O) or Non-Operational (N):** **No Scheduled Maintenance (Run-to-Failure)**, with redesign considered only if economically justified *(Moubray, RCM II, Ch. 7–8)*.

> [!tip] Quick fact
> In RCM, **run-to-failure is never allowed** for an evident Safety/Environmental (S/E) failure mode. If no proactive task reduces the hazard to a tolerable level, **redesign is mandatory** *(SAE JA1011, Sec. 5.7)*.

### 1.4 Quantitative task intervals: net P-F window and Failure-Finding Interval (FFI)

From [[Industrial Energy Management and Maintenance Engineering]] (§4.2), the baseline PdM inspection interval rule is $\Delta t_{\text{inspect}} \le \frac{1}{2}\,(\text{P-F})$. In real industrial plants, finding a defect is useless if spare-part procurement and shutdown scheduling take longer than the remaining time before failure. Let $t_{\text{lead}}$ be the planning, spares, and repair lead time. The **net P-F interval** available after detection is $\text{P-F}_{\text{net}} = \text{P-F} - \Delta t_{\text{inspect}}$, so a practical PdM spacing must satisfy both bounds *(Moubray, RCM II, Ch. 6)*:

$$\Delta t_{\text{inspect}} \le \min\!\left(\frac{\text{P-F}}{2},\; \text{P-F} - t_{\text{lead}}\right)$$

For **hidden protective devices** (relief valves, emergency trip switches, standby fire pumps) experiencing random hidden failures with constant failure rate $\lambda_p = 1/\text{MTIVE}$ (where $\text{MTIVE}$ is the **Mean Time Between Failures of the protective device**), functional testing at a **Failure-Finding Interval ($\text{FFI}$)** restores the device to as-good-as-new upon each test. Between tests, the probability that the device has failed by time $t$ is $F(t) = 1 - e^{-t/\text{MTIVE}}$. Integrating over one test cycle $[0, \text{FFI}]$ gives the **exact average unavailability** $U_{\text{avg}}$ (also called Probability of Failure on Demand, $\text{PFD}_{\text{avg}}$ in IEC 61511) *(Moubray, RCM II, Ch. 7, pp. 176-181; IEC 61511)*:

$$U_{\text{avg}} = \frac{1}{\text{FFI}}\int_{0}^{\text{FFI}} \left(1 - e^{-t/\text{MTIVE}}\right) dt = 1 - \frac{\text{MTIVE}}{\text{FFI}}\left(1 - e^{-\text{FFI}/\text{MTIVE}}\right)$$

When $\text{FFI} \ll \text{MTIVE}$ (specifically $\text{FFI}/\text{MTIVE} \le 0.1$, meaning $U_{\text{avg}} \le 5\%$), expanding $e^{-x} \approx 1 - x + \frac{x^2}{2}$ yields **Moubray's linear failure-finding equation**:

$$U_{\text{avg}} \approx \frac{\text{FFI}}{2\,\text{MTIVE}} \implies \text{FFI} \approx 2\,U_{\text{req}}\,\text{MTIVE}$$

Because a **multiple failure** occurs only when the protected system suffers a demand (mean time between demands $\text{MTED} = 1/\lambda_d$) **while** the protective device is already in a failed state (probability $U_{\text{avg}}$), the resulting **Mean Time Between Multiple Failures ($\text{MMF}$)** satisfies:

$$\frac{1}{\text{MMF}} = \frac{1}{\text{MTED}} \cdot U_{\text{avg}} \implies U_{\text{req}} = \frac{\text{MTED}}{\text{MMF}_{\text{req}}}, \qquad \text{FFI} \approx \frac{2\,\text{MTIVE}\cdot\text{MTED}}{\text{MMF}_{\text{req}}}$$

> [!warning] Approximation limit for FFI
> Moubray's linear equation $\text{FFI} = 2\,U_{\text{req}}\,\text{MTIVE}$ is accurate within $3\%$ only when $U_{\text{req}} \le 0.05$ ($\text{FFI} \le 0.1\,\text{MTIVE}$). For higher unavailabilities, the linear formula underestimates $\text{FFI}$ slightly (conservative) and should be checked against the exact exponential formula $U_{\text{avg}} = 1 - \frac{\text{MTIVE}}{\text{FFI}}(1 - e^{-\text{FFI}/\text{MTIVE}})$.

> [!example] Worked Example 1. Failure-Finding Interval (FFI) for a Boiler High-Pressure Trip Switch
> A packaged water-tube boiler relies on an independent high-pressure trip switch (a hidden protective device) with $\text{MTIVE} = 8.0\ \text{yr}$. Historical logs show the primary firing-rate pressure controller fails high on average once every $4.0\ \text{yr}$ ($\text{MTED} = 4.0\ \text{yr}$). Plant safety policy requires a mean time between overpressure multiple failures of at least $\text{MMF}_{\text{req}} = 200\ \text{yr}$. Compute: (a) the maximum tolerable unavailability $U_{\text{req}}$ of the trip switch, (b) the required Failure-Finding Interval ($\text{FFI}$) using Moubray's linear approximation and the exact exponential formula, and (c) the actual $\text{MMF}$ if the plant instead tests the trip switch every $6\ \text{months}$ ($0.50\ \text{yr}$) vs. every $3\ \text{months}$ ($0.25\ \text{yr}$).
>
> **Basis.** Constant random failure rate for hidden protective device *(Moubray, RCM II, Ch. 7; IEC 61511 PFD formulation)*.
>
> **1. Maximum tolerable protective-device unavailability**
>
> $U_{\text{req}} = \dfrac{\text{MTED}}{\text{MMF}_{\text{req}}}$
>
> $U_{\text{req}} = \dfrac{4.0\ \text{yr}}{200\ \text{yr}} = 0.0200 = 2.00\%$
>
> **2. Failure-Finding Interval (Moubray linear approximation vs. exact)**
>
> $\text{FFI}_{\text{approx}} = 2\,U_{\text{req}}\,\text{MTIVE}$
>
> $\text{FFI}_{\text{approx}} = 2(0.0200)(8.0\ \text{yr}) = 0.3200\ \text{yr} = 3.84\ \text{months} \approx 116.8\ \text{days}$
>
> Checking the exact exponential unavailability at $\text{FFI} = 0.3200\ \text{yr}$:
>
> $U_{\text{exact}} = 1 - \dfrac{8.0\ \text{yr}}{0.3200\ \text{yr}}\left(1 - e^{-0.3200/8.0}\right) = 1 - 25(1 - e^{-0.0400}) = 0.01974 = 1.974\%$
>
> Solving $U_{\text{exact}}(\text{FFI}) = 0.0200$ numerically gives $\text{FFI}_{\text{exact}} = 0.3243\ \text{yr} = 3.89\ \text{months}$ (a $1.3\%$ difference; the linear approximation is tight and conservative).
>
> **3. Comparison of 6-month vs. 3-month practical test schedules**
>
> At $\text{FFI} = 0.50\ \text{yr}$ ($6\ \text{months}$):
>
> $U_{6\text{mo}} = 1 - \dfrac{8.0}{0.50}\left(1 - e^{-0.50/8.0}\right) = 0.03061 = 3.06\%$
>
> $\text{MMF}_{6\text{mo}} = \dfrac{4.0\ \text{yr}}{0.03061} = 130.7\ \text{yr} < 200\ \text{yr}$ *(fails safety policy)*
>
> At $\text{FFI} = 0.25\ \text{yr}$ ($3\ \text{months}$, quarterly test):
>
> $U_{3\text{mo}} = 1 - \dfrac{8.0}{0.25}\left(1 - e^{-0.25/8.0}\right) = 0.01546 = 1.55\%$
>
> $\text{MMF}_{3\text{mo}} = \dfrac{4.0\ \text{yr}}{0.01546} = 258.7\ \text{yr} > 200\ \text{yr}$ *(meets safety policy with margin)*
>
> > [!success] Answer
> > (a) $U_{\text{req}} = \mathbf{0.0200}$ ($2.00\%$); (b) $\text{FFI}_{\text{approx}} = \mathbf{0.320\ \text{yr}}$ ($3.84\ \text{months}$) and $\text{FFI}_{\text{exact}} = \mathbf{0.324\ \text{yr}}$ ($3.89\ \text{months}$); (c) a 6-month schedule yields $\text{MMF} = \mathbf{130.7\ \text{yr}}$ (non-compliant), so the plant must adopt a **quarterly (3-month)** functional test yielding $\text{MMF} = \mathbf{258.7\ \text{yr}}$.

---

## 2. FMEA, FMECA, and Risk-Based Prioritization

A multistage boiler feedwater pump skid contains dozens of failure-prone subcomponents: mechanical seals, balance drums, thrust bearings, flexible couplings, relief lines, and oil coolers. Maintenance budgets cannot fund online sensors and spare assemblies for every part simultaneously. **Failure Modes and Effects Analysis (FMEA)** and **Failure Modes, Effects, and Criticality Analysis (FMECA)** provide the structured ranking method that translates component failure physics into prioritized engineering actions *(IEC 60812:2018; MIL-STD-1629A)*.

### 2.1 FMEA vs. FMECA (IEC 60812 and MIL-STD-1629A)

> [!info] FMEA and FMECA
> **FMEA** is a bottom-up, inductive analysis that identifies potential failure modes of every component in a system, traces their local and system-level effects, and recommends controls. **FMECA** extends FMEA by adding a formal **Criticality Analysis** (either a qualitative severity-vs.-occurrence matrix or a quantitative failure-rate criticality calculation) to rank modes rigorously *(IEC 60812:2018, Sec. 4-5; MIL-STD-1629A, Task 102, p. 102-3)*.

In industrial engineering practice, FMEA splits into two common scopes:
- **Design FMEA (DFMEA):** Evaluates physical hardware drawings and material tolerances before fabrication (e.g., pump shaft stress concentration, impeller cavitation margin).
- **Process FMEA (PFMEA):** Evaluates manufacturing, maintenance, or operating steps (e.g., incorrect flange bolt torquing sequence, missed bearing grease purge).

### 2.2 Risk Priority Number (RPN) flaws and AIAG-VDA Action Priority (AP)

Classic FMEA ranks failure modes using the **Risk Priority Number (RPN)**, the product of three 1-to-10 ordinal ratings:

$$\text{RPN} = S \times O \times D$$

where **$S$** is **Severity** ($1$ = negligible, $10$ = hazardous without warning), **$O$** is **Occurrence** ($1$ = remote, $10$ = very high), and **$D$** is **Detection** ($1$ = almost certain to detect before harm, $10$ = impossible to detect). The scale runs from $1$ to $1{,}000$, and higher values always mean higher risk *(IEC 60812:2018)*.

Although widely tested and simple to compute, raw RPN has three well-documented mathematical flaws *(AIAG & VDA FMEA Handbook, 2019; IEC 60812:2018)*:
1. **Tied RPNs mask severe hazards:** A high-severity safety failure with $S = 9, O = 3, D = 4$ gives $\text{RPN} = 108$, which ranks *below* a minor nuisance coupling wear with $S = 4, O = 6, D = 5$ ($\text{RPN} = 120$).
2. **Ordinal multiplication is non-linear:** The $1{,}000$ integer combinations of $S \times O \times D$ map onto only $120$ unique RPN values. Wide gaps result: no RPN can equal $11, 13, 17, 19,$ or $950$.
3. **Detection hides high severity:** Assigning a low $D$ rating (claiming an operator will probably notice a leak) artificially shrinks RPN even when the consequence is lethal.

To correct these defects, the **2019 AIAG-VDA FMEA Handbook** replaced RPN as the primary decision rule with **Action Priority (AP)** tables classified into **High (H)**, **Medium (M)**, and **Low (L)** bands. Action Priority evaluates **$S$ first**, then **$O$**, and **$D$ last**: any failure mode with $S = 9\text{--}10$ and moderate-or-higher occurrence ($O \ge 3$) receives **High (H)** priority regardless of its RPN.

> [!tip] Quick fact
> On the $1\text{--}10$ Detection scale, **$D = 1$ means easy to detect** (lowest risk) and **$D = 10$ means impossible to detect** (highest risk). Reversing the Detection scale is a classic exam error *(IEC 60812:2018)*.

### 2.3 Quantitative FMECA criticality numbers ($C_m$ and $C_r$)

When a plant holds credible reliability data from its CMMS or ISO 14224 handbooks, **MIL-STD-1629A** (Task 102) and **IEC 60812:2018** define the **Failure Mode Criticality Number ($C_m$)** for a mission or operating interval $t$ as the expected number of severe failures from mode $m$:

$$C_m = \alpha\,\beta\,\lambda_p\,t$$

where:
- $\lambda_p$ = part failure rate ($\text{failures/h}$, often tabulated per $10^6\ \text{h}$)
- $\alpha$ = **failure mode ratio** (fraction of the part's failures attributed to mode $m$, with $\sum \alpha = 1.0$ across all modes of that part)
- $\beta$ = **conditional probability of failure effect** (probability that mode $m$ actually results in the stated severity class: $1.00$ = actual loss, $0.10\text{--}1.00$ = probable loss, $0\text{--}0.10$ = possible loss)
- $t$ = operating duration ($\text{h}$)

Summing $C_m$ over all $n$ failure modes of an item within a given severity class yields the **Item Criticality Number ($C_r$)**:

$$C_r = \sum_{m=1}^{n} C_m = \sum_{m=1}^{n} \alpha_m\,\beta_m\,\lambda_{p,m}\,t$$

![[ipe-rcm-03-criticality-matrix-rpn.webp|680]]
*Figure 3. FMECA criticality matrix for the boiler feedwater pump in Worked Example 2, illustrating how Mode M1 (seal blowout, S = 9, RPN = 108) triggers the AIAG-VDA High Severity override despite having a lower RPN than Mode M2 (coupling wear, RPN = 120).*

> [!example] Worked Example 2. FMECA Criticality Number and RPN vs. Action Priority on a Feedwater Pump
> A boiler feedwater pump operates $t = 8{,}000\ \text{h/yr}$. Three dominant failure modes are evaluated with the following CMMS and engineering parameters:
> - **M1 (Mechanical seal blowout, hot-water flash hazard):** $S = 9$, $O = 3$, $D = 4$; $\lambda_p = 15.0 \times 10^{-6}\ \text{h}^{-1}$, $\alpha = 0.45$, $\beta = 0.80$.
> - **M2 (Coupling elastomer spider wear, minor vibration):** $S = 4$, $O = 6$, $D = 5$; $\lambda_p = 25.0 \times 10^{-6}\ \text{h}^{-1}$, $\alpha = 0.60$, $\beta = 0.50$.
> - **M3 (Thrust bearing fatigue spalling, pump trip):** $S = 7$, $O = 4$, $D = 3$; $\lambda_p = 12.0 \times 10^{-6}\ \text{h}^{-1}$, $\alpha = 0.50$, $\beta = 0.90$.
>
> Compute: (a) the RPN for each mode, (b) the mode criticality number $C_m$ and combined item criticality $C_r$ over one operating year, and (c) explain why Action Priority reverses the raw RPN ranking between M1 and M2.
>
> **Basis.** MIL-STD-1629A quantitative criticality ($C_m = \alpha\beta\lambda_p t$) and AIAG-VDA 2019 severity-first Action Priority rules.
>
> **1. Risk Priority Numbers ($\text{RPN} = S \times O \times D$)**
>
> $\text{RPN}_1 = 9 \times 3 \times 4 = 108$
>
> $\text{RPN}_2 = 4 \times 6 \times 5 = 120$ *(highest raw RPN)*
>
> $\text{RPN}_3 = 7 \times 4 \times 3 = 84$
>
> **2. Mode Criticality Numbers ($C_m = \alpha\,\beta\,\lambda_p\,t$)**
>
> $C_{m1} = (0.45)(0.80)(15.0 \times 10^{-6}\ \text{h}^{-1})(8{,}000\ \text{h}) = 0.04320 = 43.2 \times 10^{-3}$
>
> $C_{m2} = (0.60)(0.50)(25.0 \times 10^{-6}\ \text{h}^{-1})(8{,}000\ \text{h}) = 0.06000 = 60.0 \times 10^{-3}$
>
> $C_{m3} = (0.50)(0.90)(12.0 \times 10^{-6}\ \text{h}^{-1})(8{,}000\ \text{h}) = 0.04320 = 43.2 \times 10^{-3}$
>
> **3. Combined Item Criticality ($C_r$)**
>
> $C_r = 0.04320 + 0.06000 + 0.04320 = 0.14640 = 146.4 \times 10^{-3}\ \text{expected critical events/yr}$
>
> **4. Engineering priority comparison**
>
> Raw RPN ranks M2 ($120$) ahead of M1 ($108$), and $C_m$ is also numerically larger for M2 ($0.0600$ vs. $0.0432$) because $C_m$ weights probability alone without separating severity classes. Under AIAG-VDA Action Priority and MIL-STD-1629A severity grouping, **M1 ($S = 9$, scald/flash hazard)** takes **High (H)** priority and must be mitigated first (e.g., dual pressurized mechanical seal with Plan 53B barrier fluid), while M2 ($S = 4$) and M3 ($S = 7$) fall into **Medium (M)** priority.
>
> > [!success] Answer
> > (a) $\text{RPN}_1 = \mathbf{108}$, $\text{RPN}_2 = \mathbf{120}$, $\text{RPN}_3 = \mathbf{84}$; (b) $C_{m1} = \mathbf{0.0432}$, $C_{m2} = \mathbf{0.0600}$, $C_{m3} = \mathbf{0.0432}$, $C_r = \mathbf{0.1464}$; (c) **M1 (mechanical seal blowout)** receives top engineering priority under AIAG-VDA Action Priority because $S = 9$ overrides the higher raw RPN of low-severity coupling wear (M2).

---

## 3. Root Cause Failure Analysis (RCFA)

When a $150\ \text{kW}$ induced-draft fan bearing seizes for the third time in fourteen months, swapping in a fourth new bearing is repair, not reliability engineering. Without uncovering why the bearing failed, the same thermal misalignment, pipe strain, or lubricant contamination will destroy the replacement on schedule. **Root Cause Failure Analysis (RCFA)** is the disciplined forensic process of tracing an equipment failure from its broken metal back to the human decisions and management systems that allowed the defect to exist *(IEC 62740:2015; Latino et al., Root Cause Analysis, 5th ed.)*.

### 3.1 Three root-cause levels and the 5 P's of evidence preservation

Every significant plant failure sits on three stacked layers of causation *(Latino et al., Ch. 3)*:
1. **Physical Root Cause (Tangible mechanism):** The material or mechanical mechanism that physically broke the component (e.g., bearing inner-race fatigue spalling caused by excessive axial thrust and water-emulsified grease).
2. **Human Root Cause (Decision or error):** The specific act or omission that triggered the physical mechanism (e.g., technician over-greased the housing with an incompatible thickener, or skipped laser shaft alignment after motor swap).
3. **Latent (Systemic / Organizational) Root Cause:** The management system gap that made the human error predictable (e.g., no written lubrication compatibility chart in the lube room, no alignment tolerance sign-off on the CMMS work order, or purchasing substituted a cheaper grease without Management of Change review).

> [!tip] Quick fact
> Stopping an investigation at **"operator error"** or **"mechanic error"** is the most common failure of RCFA. Human error is a symptom of a missing procedure, training gap, poor ergonomic design, or weak procurement control (the **latent root cause**) *(IEC 62740:2015, Sec. 5.3)*.

Physical evidence vanishes rapidly during emergency repairs as crews wash grease off bearings, torch off seized couplings, and throw failed seals into scrap bins. Before cleaning or scrapping parts, investigators preserve the **5 P's of Data Collection** *(Latino et al., Ch. 5)*:
- **Parts:** Tag and bag fractured shafts, failed bearings (keep unwashed grease samples inside), blown fuses, and oil samples for lab wear-particle analysis.
- **Position:** Photograph valve handle states, gauge needle positions, coupling alignment marks, and debris scatter before moving anything.
- **People:** Interview operators and technicians individually while memories are fresh (focusing on facts, never blame).
- **Paper:** Pull DCS/SCADA trend plots (vibration, temperature, pressure, amp draw), CMMS work history, calibration records, and P&IDs.
- **Paradigms:** Document unspoken site habits (e.g., *"we always bypass the low-lube interlock during cold startup"*).

### 3.2 Structured RCFA tools compared (IEC 62740)

No single RCA method fits every incident. Plant engineers scale the tool to failure severity and complexity *(IEC 62740:2015, Annex B)*:

| RCFA Method | Core Structure | Best Plant Use Case | Key Limitation |
|---|---|---|---|
| **5 Whys** | Linear chain of sequential "Why?" questions | Minor, single-cause equipment hiccups (15–30 min) | Fails on branching, multi-cause failures; stops at investigator bias if evidence is not verified |
| **Ishikawa (Fishbone) Diagram** | Cause categories on 6M ribs (Man, Machine, Material, Method, Measurement, Mother Nature) | Team brainstorming for chronic quality or process drift | Shows categories, not logical AND/OR relationships or time sequence |
| **Apollo / Causal Logic Tree** | Evidence-backed cause-and-effect tree ("X happened because Y + evidence") | Moderate-to-major mechanical breakdowns and repeat bad actors | Qualitative unless paired with failure-rate data |
| **Fault Tree Analysis (FTA)** | Top-down deductive Boolean logic (AND/OR gates) down to basic events | High-consequence safety trips, utility outages, redundant systems | Requires clear system boundaries and credible basic-event probabilities for quantification |
| **TapRooT / ICAM** | Structured human-factors and failed-barrier taxonomy | Safety incidents, process-safety events, regulatory audits | Requires trained facilitators and higher time investment |

### 3.3 Quantitative Fault Tree Analysis (FTA): Boolean algebra and minimal cut sets

**Fault Tree Analysis (FTA)** is a **top-down, deductive** method (the exact inverse of bottom-up inductive FMEA). It starts with one undesirable **Top Event ($T$)** (such as *Loss of Plant Cooling Water*) and branches downward through logic gates until reaching **Basic Events** (component failures or human errors that cannot be resolved further) *(Vesely et al., NUREG-0492, Ch. 4-7, pp. IV-1 to VII-15)*.

Two fundamental logic gates govern almost all industrial fault trees:
- **OR Gate ($G = E_1 + E_2 + \dots + E_k$):** The output occurs if **at least one** input event occurs (equivalent to a **series** reliability structure). For independent inputs:
  $$P(\text{OR}) = 1 - \prod_{i=1}^{k} \bigl(1 - P(E_i)\bigr)$$
- **AND Gate ($G = E_1 \cdot E_2 \cdots E_k$):** The output occurs **only if all** input events occur simultaneously (equivalent to a **parallel redundant** structure). For independent inputs:
  $$P(\text{AND}) = \prod_{i=1}^{k} P(E_i)$$

> [!info] Minimal Cut Set (MCS)
> A **cut set** is a collection of basic events whose simultaneous occurrence guarantees the Top Event. A **Minimal Cut Set (MCS)** is a cut set that contains no smaller cut set as a subset (removing any single event from an MCS prevents the Top Event) *(NUREG-0492, Ch. 7)*.
>
> A **single-event MCS** (order 1, such as $\{C\}$) is a **Single Point of Failure (SPOF)**: one component fault knocks out the entire plant regardless of redundancy elsewhere.

To prevent a fatal error when the same basic event appears on multiple branches (a **common-cause failure**, such as one electrical switchgear bus feeding both a duty pump and its standby pump), you **must reduce the Boolean expression first** using Boolean idempotence ($C \cdot C = C$) and absorption ($C + B \cdot C = C$) before substituting probabilities. Once the Top Event is expressed as the union of $m$ minimal cut sets $M_1, M_2, \dots, M_m$:
- **Exact union (for disjoint/independent MCS):** $P(T) = 1 - \prod_{j=1}^{m}\bigl(1 - P(M_j)\bigr)$
- **Rare-event approximation** (valid when each $P(M_j) \ll 0.1$; conservative upper bound):
  $$P(T) \approx \sum_{j=1}^{m} P(M_j)$$

The **Fussell-Vesely (FV) importance** of minimal cut set $M_j$ is its fractional contribution to the Top Event risk: $\text{FV}_j \approx P(M_j) / P(T)$, showing engineers exactly where redesign produces the largest reliability gain.

![[ipe-rcm-04-fault-tree-rcfa.webp|700]]
*Figure 4. Quantitative Fault Tree for Loss of Plant Cooling Water in Worked Example 3, showing how repeated common-cause Event C (shared power bus) reduces under Boolean absorption to a single-event minimal cut set that accounts for 55.7% of total failure risk.*

> [!example] Worked Example 3. Quantitative Fault Tree Analysis and Minimal Cut Sets
> A chemical plant's cooling-water supply fails (Top Event $T$) if **either** the main discharge header ruptures (Basic Event $A$, $P(A) = 0.0020$) **or** both the duty pump (Gate $G_3$) and standby pump (Gate $G_4$) fail simultaneously (Gate $G_2 = G_3 \cdot G_4$). Duty Pump 1 fails if it suffers a mechanical fault ($B$, $P(B) = 0.040$) **or** the shared MCC power bus trips ($C$, $P(C) = 0.0050$). Standby Pump 2 fails if it fails to start on demand ($D$, $P(D) = 0.050$) **or** the same shared MCC power bus trips ($C$, $P(C) = 0.0050$). Determine: (a) the reduced Boolean expression and all Minimal Cut Sets (MCS), (b) the exact Top Event probability $P(T)$ and rare-event approximation, (c) the error made by a naive bottom-up calculation that ignores repeated event $C$, and (d) the Fussell-Vesely risk share of each MCS.
>
> **Basis.** Boolean reduction (idempotence $C \cdot C = C$, absorption $C + BC = C$) before probability substitution *(NUREG-0492, Ch. 7)*.
>
> **1. Boolean equation and Minimal Cut Sets**
>
> $T = A + G_2 = A + (G_3 \cdot G_4) = A + (B + C)(D + C)$
>
> Expanding:
>
> $T = A + B D + B C + C D + C \cdot C$
>
> Applying idempotence ($C \cdot C = C$) and absorption ($C + B C + C D = C$):
>
> $T = A + C + B D$
>
> The three Minimal Cut Sets are **$\{A\}$** (order 1, SPOF), **$\{C\}$** (order 1, common-cause SPOF), and **$\{B, D\}$** (order 2, redundant pair).
>
> **2. MCS probabilities, exact $P(T)$, and rare-event approximation**
>
> $P(\{A\}) = 0.00200$
>
> $P(\{C\}) = 0.00500$
>
> $P(\{B, D\}) = P(B)\,P(D) = (0.040)(0.050) = 0.00200$
>
> Because $\{A\}$, $\{C\}$, and $\{B, D\}$ share no basic events, they are mutually independent:
>
> $P(T)_{\text{exact}} = 1 - (1 - 0.00200)(1 - 0.00500)(1 - 0.00200) = 1 - (0.9980)(0.9950)(0.9980) = 0.008976 = 0.8976\%$
>
> Rare-event approximation:
>
> $P(T)_{\text{rare}} = 0.00200 + 0.00500 + 0.00200 = 0.009000 = 0.9000\%$ *(only $0.27\%$ conservative error)*
>
> **3. Trap demonstration: naive calculation ignoring repeated Event $C$**
>
> $P(G_3)_{\text{naive}} = 1 - (1 - 0.040)(1 - 0.0050) = 0.04480$
>
> $P(G_4)_{\text{naive}} = 1 - (1 - 0.050)(1 - 0.0050) = 0.05475$
>
> $P(G_2)_{\text{naive}} = (0.04480)(0.05475) = 0.002453$
>
> $P(T)_{\text{naive}} = 1 - (1 - 0.00200)(1 - 0.002453) = 0.004448 = 0.4448\%$
>
> Ignoring repeated Event $C$ underestimates system failure risk by **$50.4\%$** because it mistakenly squares $P(C)$ as if the power bus had to fail twice!
>
> **4. Fussell-Vesely risk shares**
>
> $\text{FV}_A = \dfrac{0.00200}{0.008976} = 22.3\%, \qquad \text{FV}_C = \dfrac{0.00500}{0.008976} = 55.7\%, \qquad \text{FV}_{BD} = \dfrac{0.00200}{0.008976} = 22.3\%$
>
> Moving Standby Pump 2 onto a separate electrical feeder (or diesel driver) eliminates the $\{C\}$ single point of failure and cuts total plant cooling-water failure risk by more than half.
>
> > [!success] Answer
> > (a) $T = A + C + BD$, Minimal Cut Sets **$\{A\}$**, **$\{C\}$**, and **$\{B, D\}$**; (b) $P(T)_{\text{exact}} = \mathbf{0.00898}$ ($0.898\%$), $P(T)_{\text{rare}} = \mathbf{0.00900}$ ($0.900\%$); (c) naive gate evaluation gives $0.00445$ and underestimates true risk by **$50.4\%$**; (d) shared power bus **$\{C\}$** accounts for **$55.7\%$** of total risk.

---

## 4. Plant Turnaround (TAR) Planning, Scheduling, and Control

In continuous-process facilities (oil refineries, power plants, cement kilns, sugar centrals, and petrochemical complexes), major equipment such as boiler drums, distillation columns, pressure vessels, and main steam headers cannot be opened while running. Once every 1 to 5 years, management executes a **Plant Turnaround (TAR)** (also called a major shutdown or outage): the entire unit is depressurized, cooled, purged, blinded, opened for statutory inspection and heavy overhaul, pressure-tested, and restarted. Because lost production margin often reaches PHP 400,000 to several million per day, every extra hour on the critical path erases weeks of routine maintenance savings *(Lenahan, Turnaround, Shutdown and Outage Management, 2006; Levitt, 2004)*.

### 4.1 Turnaround lifecycle phases and scope-freeze discipline

> [!info] Turnaround (TAR)
> A **turnaround** is a planned, periodic, total or partial shutdown of a process unit to perform statutory inspections, heavy repairs, catalyst replacements, and capital tie-ins that cannot be executed online, followed by controlled restoration to on-spec production *(Lenahan, 2006, Ch. 1, pp. 3-9)*.

Industry turnaround management (Lenahan; Levitt) organizes the event into **six sequential phases** controlled by formal management gates:
1. **Initiation and Strategy ($T - 18$ to $T - 12$ months for major outages; $T - 16$ weeks for minor 1-to-2-week stops):** Appoint the Turnaround Manager, fix the outage window, set safety/cost/duration targets, and identify long-lead items (custom alloys, turbine rotors, specialist cranes).
2. **Scope Collection, Challenge, and Freeze ($T - 12$ to $T - 9$ months; $T - 12$ weeks for minor stops):** Gather all work requests (statutory boiler/vessel inspections, RCM/PdM defect lists, capital tie-ins), challenge every item against the rule *"must this be done with the unit shut down?"*, and enforce a **Scope Freeze**. After freeze, any late addition requires a formal Late-Add Change Request signed by the Plant Manager.
3. **Detailed Planning and Work Packaging ($T - 9$ to $T - 3$ months; $T - 8$ weeks for minor stops):** Convert every frozen job into an executable **Job Work Package** (step-by-step procedure, trade hours, crane/scaffold needs, isolation points, P&ID markup, torque specs, spares list), build the **CPM network**, and level craft resources.
4. **Pre-Turnaround Preparation ($T - 3$ months to $T - 0$):** Kit and stage spare parts by work package, pre-erect non-intrusive scaffolding, pre-fabricate piping spools, onboard contractors, and finalize blind lists and Permit-to-Work (PTW) routines.
5. **Execution, Mechanical Completion, and Startup (Outage Window):** Execute shutdown/decontamination, perform opening inspections, manage **discovery work** (hidden corrosion or tube cracking found only after opening vessels), conduct hydrostatic/pneumatic leak tests, de-blind, and hand over to Operations for startup.
6. **Post-Turnaround Closeout ($T + 2$ to $T + 6$ weeks):** Reconcile final costs, archive inspection thickness reports (API 510/570/580), and capture lessons learned into the next turnaround cycle.

> [!tip] Quick fact
> The single best indicator of turnaround planning health is **late scope growth after scope freeze** (target $< 10\%$). The **10/80/10 rule** of turnaround execution notes that roughly $10\%$ of duration goes to shutdown and blinding, $80\%$ to mechanical work, and $10\%$ to pressure testing, de-blinding, and startup *(Lenahan, 2006; Levitt, 2004)*.

### 4.2 Critical Path Method (CPM), float, and time-cost crashing

Every turnaround schedule is a directed network of dependent activities. **CPM** calculates the shortest possible outage duration and identifies which jobs have zero spare time *(PMI PMBOK; Levitt, 2004)*:
- **Forward Pass** (left to right, starting at $ES = 0$):
  $$ES_j = \max_{i \in \text{Pred}(j)} (EF_i), \qquad EF_j = ES_j + D_j$$
- **Backward Pass** (right to left, setting project $LF = \max EF$):
  $$LF_i = \min_{j \in \text{Succ}(i)} (LS_j), \qquad LS_i = LF_i - D_i$$
- **Total Float ($TF$):** Maximum delay an activity can absorb without delaying the overall plant restart:
  $$TF_i = LS_i - ES_i = LF_i - EF_i$$
- **Free Float ($FF$):** Maximum delay an activity can absorb without delaying the Early Start of any immediate successor:
  $$FF_i = \min_{j \in \text{Succ}(i)}(ES_j) - EF_i$$

Activities with **$TF = 0$** form the **Critical Path**. To shorten the turnaround (**crashing**), you add overtime, double shifts, or extra cranes **strictly on the critical path**, selecting the critical activity with the lowest **Crash Cost Slope**:

$$\text{Crash Slope} = \frac{\text{Crash Cost} - \text{Normal Cost}}{\text{Normal Duration} - \text{Crash Duration}} = \frac{\Delta C}{\Delta t}$$

Crashing stays economically justified only as long as the marginal direct crash cost per day is **less than** the plant's daily indirect outage cost (lost production margin plus fixed overhead). Watch for **parallel critical paths**: once a non-critical path loses all its float, both paths become critical and must be crashed simultaneously (or via a shared common activity) to gain another day.

### 4.3 Discovery work, resource leveling, and Earned Value Management (EVM)

Even with strong online PdM, opening a boiler drum or heat exchanger always reveals **discovery work** (unexpected baffle erosion, cracked weldments, seized studs). Turnaround budgets carry a dedicated **discovery contingency reserve** (typically $10\text{--}20\%$ of planned direct work hours/cost) governed by formal authorization so routine scope creep does not disguise itself as discovery work *(Lenahan, 2006)*.

During execution, raw "percent of budget spent" is misleading: spending $50\%$ of the budget at midpoint says nothing if only $35\%$ of physical work is complete. **Earned Value Management (EVM)** tracks schedule and cost simultaneously using three core figures *(PMI PMBOK)*:
- **Planned Value ($PV$):** Budgeted cost of work scheduled to be finished by the reporting day.
- **Earned Value ($EV$):** Budgeted cost of work *physically completed* by the reporting day ($EV = \text{BAC} \times \%\,\text{physical complete}$).
- **Actual Cost ($AC$):** Total contractor, labor, and material spend incurred by the reporting day.

From $PV$, $EV$, $AC$, and **Budget at Completion ($\text{BAC}$)**, turnaround controllers compute:

$$SV = EV - PV, \qquad CV = EV - AC$$

$$\text{SPI} = \frac{EV}{PV}, \qquad \text{CPI} = \frac{EV}{AC}$$

$$\text{EAC} = \frac{\text{BAC}}{\text{CPI}}, \qquad \text{ETC} = \text{EAC} - AC, \qquad \text{VAC} = \text{BAC} - \text{EAC}, \qquad \text{TCPI} = \frac{\text{BAC} - EV}{\text{BAC} - AC}$$

- **$\text{SPI} < 1.0$** ($SV < 0$): **Behind schedule** (physical progress lags the baseline S-curve).
- **$\text{CPI} < 1.0$** ($CV < 0$): **Over budget** (spending more than PHP 1.00 to earn PHP 1.00 of planned work).
- **$\text{TCPI} > 1.0$**: Required cost efficiency on remaining work to finish within original $\text{BAC}$.

![[ipe-rcm-05-turnaround-cpm-scurve.webp|720]]
*Figure 5. Turnaround scheduling and execution control: (a) boiler outage CPM network showing critical path A-B-D-F-G (15 days) vs. non-critical path A-C-E-F-G (Worked Example 4), and (b) Day 6 Earned Value S-curve showing PV, EV, AC, and forecast EAC = PHP 19.50M (Worked Example 5).*

### 4.4 Turnaround safety governance: LOTO, blind lists, PTW, and SIMOPS

Turnarounds concentrate the highest injury and fatality risk in industrial plant engineering because hundreds of temporary contractors work simultaneously inside confined spaces, at height, and around hydrocarbon or high-pressure steam headers *(Lenahan, 2006, Ch. 9; OSHA 1910.147 / 1910.146)*. Four non-negotiable barriers govern safe execution:
1. **Lockout/Tagout (LOTO) and Zero-Energy Verification:** De-energize all electrical, hydraulic, pneumatic, gravity, and thermal sources, apply personal padlocks and danger tags, and physically verify zero voltage/pressure (*"try before work"*).
2. **Positive Isolation and Blind Lists:** A closed block valve alone is **never** sufficient isolation for confined-space vessel entry or hot work on hazardous lines. Mechanical crews install rated **spades (pancake blinds)** or rotate **spectacle blinds** (or remove a spool piece) tracked on a numbered **Master Blind List** so every blind installed at shutdown is signed off as removed before startup.
3. **Permit-to-Work (PTW) System:** Formal written permits controlling **Hot Work** (welding, grinding, gas-testing for $< 10\%$ LEL flammable vapor, fire watch), **Confined Space Entry** ($19.5\text{--}23.5\%\ \text{O}_2$, toxic gas checks for $\text{H}_2\text{S}/\text{CO}$, hole watch, rescue plan), and **Critical Lifts**.
4. **Simultaneous Operations (SIMOPS):** Daily spatial coordination preventing conflicting jobs stacked vertically or nearby (e.g., prohibiting overhead rigging or radiography above an active welding crew, or hydro-blasting next to open electrical switchgear).

> [!example] Worked Example 4. Boiler Turnaround CPM Network, Float, and Optimal Crashing
> A power-plant boiler turnaround has seven activities (all durations in days):
> - **A** (Shutdown, cooldown, LOTO & blinding): $2\ \text{d}$, pred: none (not crashable)
> - **B** (Boiler tube hydro-clean & NDT): $4\ \text{d}$, pred: A; crashable to $3\ \text{d}$ at PHP $180{,}000/\text{d}$
> - **C** (Refractory repair & burner overhaul): $3\ \text{d}$, pred: A; crashable to $2\ \text{d}$ at PHP $120{,}000/\text{d}$
> - **D** (Superheater tube weld replacement): $5\ \text{d}$, pred: B; crashable to $3\ \text{d}$ at PHP $240{,}000/\text{d}$
> - **E** (ID fan rotor balancing): $4\ \text{d}$, pred: C; crashable to $3\ \text{d}$ at PHP $150{,}000/\text{d}$
> - **F** (Hydrostatic test & de-blinding): $2\ \text{d}$, pred: D, E; crashable to $1\ \text{d}$ at PHP $300{,}000/\text{d}$
> - **G** (Refractory dry-out & steam-up): $2\ \text{d}$, pred: F (not crashable)
>
> Lost plant production margin during the outage is PHP $420{,}000/\text{d}$. Determine: (a) $ES, EF, LS, LF, TF,$ and $FF$ for every activity and the critical path, (b) the minimum-cost crashing sequence to cut the outage from $15\ \text{d}$ to $12\ \text{d}$, and (c) the net economic savings.
>
> **Basis.** Standard CPM forward/backward pass and marginal time-cost crashing *(Levitt, 2004; PMI PMBOK)*.
>
> **1. Forward pass, backward pass, and floats**
>
> | Act | Dur (d) | Pred | $ES$ | $EF$ | $LS$ | $LF$ | $TF = LS - ES$ | $FF$ | Critical? |
> |---|---:|---|---:|---:|---:|---:|---:|---:|---|
> | A | 2 | none | 0 | 2 | 0 | 2 | 0 | 0 | Yes |
> | B | 4 | A | 2 | 6 | 2 | 6 | 0 | 0 | Yes |
> | C | 3 | A | 2 | 5 | 4 | 7 | 2 | 0 | No |
> | D | 5 | B | 6 | 11 | 6 | 11 | 0 | 0 | Yes |
> | E | 4 | C | 5 | 9 | 7 | 11 | 2 | 2 | No |
> | F | 2 | D, E | 11 | 13 | 11 | 13 | 0 | 0 | Yes |
> | G | 2 | F | 13 | 15 | 13 | 15 | 0 | 0 | Yes |
>
> Path 1 (A-B-D-F-G) $= 2 + 4 + 5 + 2 + 2 = 15\ \text{d}$ (**Critical Path**).
> Path 2 (A-C-E-F-G) $= 2 + 3 + 4 + 2 + 2 = 13\ \text{d}$ ($TF = 2\ \text{d}$).
>
> **2. Step-by-step crashing from 15 days to 12 days**
>
> - **Day 15 to 14:** Cheapest crashable activity on Critical Path 1 is **B** at PHP $180{,}000/\text{d}$ (1 day max). New lengths: Path 1 $= 14\ \text{d}$, Path 2 $= 13\ \text{d}$.
> - **Day 14 to 13:** Remaining crashable activities on Path 1 are D (PHP $240{,}000/\text{d}$) and F (PHP $300{,}000/\text{d}$). Crash **D by 1 day** at PHP $240{,}000$. New lengths: Path 1 $= 13\ \text{d}$, Path 2 $= 13\ \text{d}$. **Both paths are now critical!**
> - **Day 13 to 12:** Must shorten both paths together. Option 1: crash shared activity **F by 1 day** at PHP $300{,}000$. Option 2: crash D (Path 1, PHP $240{,}000$) + C (Path 2, PHP $120{,}000$) $= \text{PHP } 360{,}000$. Choose **F by 1 day** (PHP $300{,}000 < \text{PHP } 360{,}000$). New lengths: Path 1 $= 12\ \text{d}$, Path 2 $= 12\ \text{d}$.
>
> **3. Direct crash cost vs. avoided production loss**
>
> $\text{Total Direct Crash Cost} = \text{PHP } 180{,}000 + \text{PHP } 240{,}000 + \text{PHP } 300{,}000 = \text{PHP } 720{,}000$
>
> $\text{Avoided Production Loss} = (3\ \text{d})(\text{PHP } 420{,}000/\text{d}) = \text{PHP } 1{,}260{,}000$
>
> $\text{Net Economic Savings} = \text{PHP } 1{,}260{,}000 - \text{PHP } 720{,}000 = \text{PHP } 540{,}000$
>
> > [!success] Answer
> > (a) Normal duration is **$15\ \text{days}$**, Critical Path is **A-B-D-F-G** (C and E carry $TF = 2\ \text{d}$); (b) crash **B (1 d)**, **D (1 d)**, and **F (1 d)** for a minimum direct crash cost of **PHP $720{,}000$**; (c) net turnaround savings are **PHP $540{,}000$**.

> [!example] Worked Example 5. Turnaround Earned Value Tracking and Discovery Reserve Control
> A 12-day process-unit turnaround has a baseline Budget at Completion of $\text{BAC} = \text{PHP } 18{,}000{,}000$, plus a separate $15\%$ discovery-work contingency reserve of PHP $2{,}700{,}000$. At the end of **Day 6**, the turnaround control team reports:
> - Planned Value: $PV = \text{PHP } 9{,}600{,}000$ ($53.33\%$ scheduled)
> - Earned Value: $EV = \text{PHP } 8{,}640{,}000$ ($48.00\%$ physically complete)
> - Actual Cost: $AC = \text{PHP } 9{,}360{,}000$
> - Approved discovery work to date: PHP $1{,}890{,}000$
>
> Compute: (a) $SV$, $CV$, $\text{SPI}$, and $\text{CPI}$, (b) forecast $\text{EAC}$, $\text{ETC}$, $\text{VAC}$, and $\text{TCPI}$ (assuming current cost efficiency continues), and (c) percentage of discovery reserve consumed and operational diagnosis.
>
> **Basis.** Standard Earned Value Management relations *(PMI PMBOK; Lenahan, 2006)*.
>
> **1. Schedule and cost variances and performance indices**
>
> $SV = EV - PV = \text{PHP } 8{,}640{,}000 - \text{PHP } 9{,}600{,}000 = -\text{PHP } 960{,}000$ *(behind schedule)*
>
> $CV = EV - AC = \text{PHP } 8{,}640{,}000 - \text{PHP } 9{,}360{,}000 = -\text{PHP } 720{,}000$ *(over budget)*
>
> $\text{SPI} = \dfrac{EV}{PV} = \dfrac{8{,}640{,}000}{9{,}600{,}000} = 0.9000$
>
> $\text{CPI} = \dfrac{EV}{AC} = \dfrac{8{,}640{,}000}{9{,}360{,}000} = 0.9231$
>
> **2. Cost forecasts ($\text{EAC}$, $\text{ETC}$, $\text{VAC}$) and required efficiency ($\text{TCPI}$)**
>
> $\text{EAC} = \dfrac{\text{BAC}}{\text{CPI}} = \dfrac{\text{PHP } 18{,}000{,}000}{0.923077} = \text{PHP } 19{,}500{,}000$
>
> $\text{ETC} = \text{EAC} - AC = \text{PHP } 19{,}500{,}000 - \text{PHP } 9{,}360{,}000 = \text{PHP } 10{,}140{,}000$
>
> $\text{VAC} = \text{BAC} - \text{EAC} = \text{PHP } 18{,}000{,}000 - \text{PHP } 19{,}500{,}000 = -\text{PHP } 1{,}500{,}000$ *(projected overrun)*
>
> $\text{TCPI} = \dfrac{\text{BAC} - EV}{\text{BAC} - AC} = \dfrac{18{,}000{,}000 - 8{,}640{,}000}{18{,}000{,}000 - 9{,}360{,}000} = \dfrac{9{,}360{,}000}{8{,}640{,}000} = 1.0833$
>
> **3. Discovery reserve status and diagnosis**
>
> $\text{Discovery Reserve Used} = \dfrac{\text{PHP } 1{,}890{,}000}{\text{PHP } 2{,}700{,}000} \times 100\% = 70.0\%$ *(PHP $810{,}000$ remaining)*
>
> Because $\text{SPI} = 0.90$ and $\text{CPI} = 0.923$, the turnaround is both behind schedule and over budget, and $70\%$ of discovery contingency is already spent at the midpoint. Recovering original $\text{BAC}$ requires a $1.083$ cost-efficiency index on the second half, which is rarely achieved without strict overtime control and a freeze on non-mandatory discovery additions.
>
> > [!success] Answer
> > (a) $SV = \mathbf{-\text{PHP } 960{,}000}$, $CV = \mathbf{-\text{PHP } 720{,}000}$, $\text{SPI} = \mathbf{0.900}$, $\text{CPI} = \mathbf{0.923}$; (b) $\text{EAC} = \mathbf{\text{PHP } 19{,}500{,}000}$, $\text{ETC} = \mathbf{\text{PHP } 10{,}140{,}000}$, $\text{VAC} = \mathbf{-\text{PHP } 1{,}500{,}000}$, $\text{TCPI} = \mathbf{1.083}$; (c) **$70.0\%$** of discovery contingency is consumed (PHP $810{,}000$ left); management must tighten scope control and protect the critical path.

---

## 5. Self-checks

> [!question]- 1. Why did Nowlan and Heap's 1978 study overturn the assumption that calendar-based preventive overhauls always improve equipment reliability?
> > [!success]- Answer
> > Only $11\%$ of studied failure modes (Patterns A, B, and C) exhibited age-related wear-out where fixed-interval replacement helps. The other $89\%$ had random or early-life failure rates, and $68\%$ (Pattern F) showed infant mortality immediately after installation or repair, meaning unnecessary calendar overhauls re-introduce assembly defects and raise failure rates.

> [!question]- 2. A critical compressor bearing has an estimated P-F interval of $45\ \text{days}$, and ordering replacement bearings plus scheduling a weekend outage takes $t_{\text{lead}} = 18\ \text{days}$. What is the maximum allowable PdM inspection interval?
> > [!success]- Answer
> > $\Delta t_{\text{inspect}} \le \min(\text{P-F}/2,\; \text{P-F} - t_{\text{lead}}) = \min(22.5\ \text{d},\; 27.0\ \text{d}) = \mathbf{22.5\ \text{days}}$. In plant practice, the team sets a **biweekly ($14\text{-day}$)** route so that after detection there are at least $31\ \text{days} > 18\ \text{days}$ available to procure spares and schedule the outage.

> [!question]- 3. Under SAE JA1011 RCM logic, what default action is required if no proactive task is technically feasible for (a) an evident safety hazard, (b) a hidden protective device, and (c) an evident non-operational failure?
> > [!success]- Answer
> > (a) **Mandatory redesign** (run-to-failure is prohibited for safety/environmental consequences); (b) **scheduled Failure-Finding Task** (functional test at calculated FFI, escalating to redesign if required availability cannot be met for safety); (c) **No Scheduled Maintenance (Run-to-Failure)** because direct repair cost alone is cheaper than unnecessary intervention.

> [!question]- 4. A standby diesel fire-pump starter is a hidden protective device with $\text{MTIVE} = 5.0\ \text{yr}$. If plant fire-protection policy limits its average unavailability to $U_{\text{req}} = 0.01$ ($1\%$), estimate the required Failure-Finding Interval (FFI) in days.
> > [!success]- Answer
> > Using Moubray's linear relation (valid since $U_{\text{req}} = 0.01 \le 0.05$): $\text{FFI} = 2\,U_{\text{req}}\,\text{MTIVE} = 2(0.01)(5.0\ \text{yr}) = 0.10\ \text{yr} = \mathbf{36.5\ \text{days}}$ (i.e., test at least **monthly**).

> [!question]- 5. In FMEA, Mode X has $S = 9, O = 2, D = 5$ ($\text{RPN} = 90$) and Mode Y has $S = 3, O = 6, D = 6$ ($\text{RPN} = 108$). Why does the AIAG-VDA 2019 method still prioritize Mode X ahead of Mode Y?
> > [!success]- Answer
> > Raw RPN multiplies ordinal scales equally, so frequent minor defects can outscore rare high-severity hazards. AIAG-VDA Action Priority evaluates Severity first, then Occurrence, then Detection, so a Severity 9 safety or regulatory hazard overrides a higher RPN from a low-severity ($S = 3$) defect.

> [!question]- 6. On Day 5 of a 10-day turnaround ($\text{BAC} = \text{PHP } 10.0\ \text{M}$), $PV = \text{PHP } 5.0\ \text{M}$, $EV = \text{PHP } 4.5\ \text{M}$, and $AC = \text{PHP } 5.0\ \text{M}$. What are $\text{SPI}$, $\text{CPI}$, and $\text{EAC}$, and why would looking only at $AC$ vs. $PV$ mislead management?
> > [!success]- Answer
> > $\text{SPI} = 4.5/5.0 = \mathbf{0.90}$, $\text{CPI} = 4.5/5.0 = \mathbf{0.90}$, and $\text{EAC} = 10.0/0.90 = \mathbf{\text{PHP } 11.11\ \text{M}}$. Comparing $AC$ ($\text{PHP } 5.0\ \text{M}$) directly against $PV$ ($\text{PHP } 5.0\ \text{M}$) makes the outage look "right on budget," hiding the fact that $10\%$ less physical work was earned for that money.

> [!question]- 7. Why is a closed gate valve never accepted as sole isolation for confined-space entry into a refinery vessel during a turnaround?
> > [!success]- Answer
> > Valve seats can leak or pass hot/toxic fluid under upstream pressure, or a valve can be inadvertently reopened. Positive isolation requires installing rated **spades/spectacle blinds** (or removing a pipe spool) tracked on a Master Blind List, backed by LOTO and gas testing under a Confined Space Entry Permit.

---

## Board-Exam Solving Guide (Under 3 Minutes)

**Pattern 1. Failure-Finding Interval (FFI) for hidden protective devices**
- **Spot it:** "hidden failure", "protective device", "relief valve / trip switch / standby pump", "MTIVE", "MTED", "MMF", "unavailability $U$".
- **3-Minute Steps:**
  1. Find required unavailability $U_{\text{req}} = \text{MTED} / \text{MMF}_{\text{req}}$ (if not given directly).
  2. Compute $\text{FFI} = 2\,U_{\text{req}}\,\text{MTIVE}$ (keep time units consistent: years or hours).
  3. If $U_{\text{req}} > 0.05$, check exact $U_{\text{avg}} = 1 - (\text{MTIVE}/\text{FFI})(1 - e^{-\text{FFI}/\text{MTIVE}})$.
  4. Round practical test schedule *down* to a standard calendar interval (weekly, monthly, quarterly).
- **Traps & conventions:** Never confuse $\text{MTIVE}$ (protective device MTTF) with $\text{MTED}$ (protected system demand interval). Always round the test interval shorter (more frequent), never longer.
- **Sanity check:** For $U_{\text{req}} = 0.01\text{--}0.05$, $\text{FFI}$ should be $2\%\text{--}10\%$ of $\text{MTIVE}$.

**Pattern 2. FMECA criticality number and RPN ranking**
- **Spot it:** "FMEA", "FMECA", "Severity $S$", "Occurrence $O$", "Detection $D$", "RPN", "$\alpha$", "$\beta$", "$\lambda_p$", "operating hours $t$".
- **3-Minute Steps:**
  1. $\text{RPN} = S \times O \times D$ (watch that $D = 10$ is *hardest* to detect).
  2. Mode criticality $C_m = \alpha\,\beta\,\lambda_p\,t$ (convert $\lambda_p$ from per $10^6\ \text{h}$ to $\text{h}^{-1}$ before multiplying by $t$ in hours).
  3. Item criticality $C_r = \sum C_m$ across modes of the same severity class.
  4. Check for any $S = 9\text{--}10$ mode that overrides raw RPN under Action Priority.
- **Traps & conventions:** Watch the $10^{-6}$ factor on $\lambda_p$ and verify $\sum \alpha = 1.0$ for a single component.
- **Sanity check:** $C_m$ is dimensionless (expected failures per mission $t$); for reliable plant hardware over $8{,}000\ \text{h}$, $C_m$ typically lies between $10^{-4}$ and $0.2$.

**Pattern 3. Quantitative Fault Tree Analysis (FTA) and Minimal Cut Sets**
- **Spot it:** "fault tree", "Top Event", "AND gate", "OR gate", "minimal cut sets", "common-cause / repeated event".
- **3-Minute Steps:**
  1. Write the Boolean equation from top to bottom: OR $= +$, AND $= \cdot$.
  2. Expand and simplify using $C \cdot C = C$ and $C + BC = C$ to extract all **Minimal Cut Sets (MCS)**.
  3. Compute each MCS probability $P(M_j) = \prod_{i \in M_j} P(E_i)$.
  4. Combine independent MCS with $P(T) = 1 - \prod(1 - P(M_j))$ or rare-event sum $\sum P(M_j)$.
- **Traps & conventions:** Never plug probabilities directly into gates when a basic event appears on more than one branch; doing so severely underestimates risk by squaring the common-cause probability.
- **Sanity check:** $P(T)$ must be strictly greater than or equal to the largest single MCS probability, and $\sum P(M_j)$ is always slightly greater than exact $P(T)$.

**Pattern 4. Turnaround CPM network and time-cost crashing**
- **Spot it:** "turnaround / outage", "predecessors", "normal duration", "crash cost per day", "indirect outage cost / lost production".
- **3-Minute Steps:**
  1. List every path from start to finish and sum durations; the longest path is the Critical Path ($TF = 0$).
  2. To crash 1 day, pick the cheapest crashable activity on the Critical Path with Crash Slope $<$ daily lost production cost.
  3. Recalculate **all** path lengths after every single day crashed.
  4. If two paths tie as critical, crash either a shared common activity or one activity on each path simultaneously, and pick the lower combined cost.
- **Traps & conventions:** Never crash a non-critical activity ($TF > 0$); it adds cost with zero reduction in outage duration.
- **Sanity check:** Total crashed duration cannot fall below the sum of crash durations along any path; net savings $= (\text{days saved})(\text{daily indirect cost}) - \text{total direct crash cost}$.

**Pattern 5. Turnaround Earned Value Management (EVM)**
- **Spot it:** "BAC", "Planned Value $PV$", "Earned Value $EV$", "Actual Cost $AC$", "SPI", "CPI", "EAC", "ETC".
- **3-Minute Steps:**
  1. Always put **$EV$ first** in variances and on **top** in ratios: $SV = EV - PV$, $CV = EV - AC$, $\text{SPI} = EV/PV$, $\text{CPI} = EV/AC$.
  2. Forecast $\text{EAC} = \text{BAC}/\text{CPI}$, $\text{ETC} = \text{EAC} - AC$, $\text{VAC} = \text{BAC} - \text{EAC}$.
  3. Required remaining efficiency: $\text{TCPI} = (\text{BAC} - EV)/(\text{BAC} - AC)$.
- **Traps & conventions:** Never compare $AC$ directly against $PV$ (that ignores physical progress $EV$). Remember: negative variance or index $< 1.0$ always means unfavorable (late or over budget).
- **Sanity check:** If $\text{CPI} < 1.0$, then $\text{EAC} > \text{BAC}$ and $\text{VAC} < 0$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| PdM inspection spacing (with lead time) | $\Delta t_{\text{inspect}} \le \min\!\left(\dfrac{\text{P-F}}{2},\; \text{P-F} - t_{\text{lead}}\right)$ | days or hours |
| Hidden device exact unavailability | $U_{\text{avg}} = 1 - \dfrac{\text{MTIVE}}{\text{FFI}}\left(1 - e^{-\text{FFI}/\text{MTIVE}}\right)$ | dimensionless ($\text{PFD}_{\text{avg}}$) |
| Failure-Finding Interval (Moubray linear) | $\text{FFI} \approx 2\,U_{\text{req}}\,\text{MTIVE} = \dfrac{2\,\text{MTIVE}\cdot\text{MTED}}{\text{MMF}_{\text{req}}}$ | valid for $U_{\text{req}} \le 0.05$ |
| Multiple-failure frequency | $\dfrac{1}{\text{MMF}} = \dfrac{U_{\text{avg}}}{\text{MTED}}$ | $\text{yr}^{-1}$ |
| Risk Priority Number | $\text{RPN} = S \times O \times D$ | $1\text{--}1{,}000$; $D = 10$ hardest to detect |
| FMECA mode & item criticality | $C_m = \alpha\,\beta\,\lambda_p\,t, \qquad C_r = \sum_{m=1}^{n} C_m$ | dimensionless ($\lambda_p$ in $\text{h}^{-1}$, $t$ in $\text{h}$) |
| FTA OR gate (independent inputs) | $P(\text{OR}) = 1 - \prod_{i=1}^{k}\bigl(1 - P(E_i)\bigr)$ | series failure logic |
| FTA AND gate (independent inputs) | $P(\text{AND}) = \prod_{i=1}^{k} P(E_i)$ | parallel redundant logic |
| FTA rare-event approximation | $P(T) \approx \sum_{j=1}^{m} P(M_j)$ | upper bound over $m$ Minimal Cut Sets |
| Fussell-Vesely importance | $\text{FV}_j \approx \dfrac{P(M_j)}{P(T)}$ | fractional risk contribution of MCS $j$ |
| CPM Total Float & Free Float | $TF_i = LS_i - ES_i = LF_i - EF_i, \quad FF_i = \min(ES_{\text{succ}}) - EF_i$ | days or hours; $TF = 0$ on Critical Path |
| Crash cost slope | $\text{Crash Slope} = \dfrac{C_{\text{crash}} - C_{\text{normal}}}{t_{\text{normal}} - t_{\text{crash}}}$ | PHP/day |
| EVM variances | $SV = EV - PV, \qquad CV = EV - AC$ | PHP; $< 0$ is unfavorable |
| EVM performance indices | $\text{SPI} = \dfrac{EV}{PV}, \qquad \text{CPI} = \dfrac{EV}{AC}$ | dimensionless; $< 1.0$ is unfavorable |
| EVM cost forecasts & TCPI | $\text{EAC} = \dfrac{\text{BAC}}{\text{CPI}}, \quad \text{ETC} = \text{EAC} - AC, \quad \text{TCPI} = \dfrac{\text{BAC} - EV}{\text{BAC} - AC}$ | PHP ($\text{TCPI}$ dimensionless) |

---

## Appendix B. Board traps

1. **Assuming all mechanical wear follows the bathtub curve:** Nowlan and Heap showed only $11\%$ of studied failure modes are age-related; $68\%$ follow Pattern F (infant mortality), where calendar overhauls actively increase failure risk.
2. **Allowing run-to-failure on Safety/Environmental modes:** Under SAE JA1011, if no proactive task is feasible for an evident S/E mode, **redesign is mandatory**; run-to-failure is never permitted.
3. **Confusing MTIVE and MTED in FFI calculations:** $\text{MTIVE}$ is the failure interval of the *protective device* (e.g., trip switch), whereas $\text{MTED}$ is the demand interval of the *protected system* (e.g., pressure controller failing high).
4. **Rounding FFI upward to a longer calendar period:** If calculated $\text{FFI} = 3.84\ \text{months}$, testing every $6\ \text{months}$ violates the safety target; always round *down* (e.g., quarterly, $3\ \text{months}$).
5. **Reversing the FMEA Detection ($D$) scale:** $D = 1$ means almost certain detection (low risk), while $D = 10$ means impossible to detect (highest risk).
6. **Trusting raw RPN ties over Severity:** A nuisance defect ($S = 4, O = 6, D = 5, \text{RPN} = 120$) can outscore a safety blowout ($S = 9, O = 3, D = 4, \text{RPN} = 108$). Always check Severity-first Action Priority (AIAG-VDA).
7. **Forgetting the $10^{-6}$ multiplier in FMECA $\lambda_p$:** Failure-rate tables (MIL-HDBK-217, ISO 14224) often quote $\lambda_p$ in failures per $10^6\ \text{h}$; convert to $\text{h}^{-1}$ before multiplying by operating hours $t$.
8. **Stopping RCFA at "human error":** Human error is an intermediate cause; an incomplete RCA that blames an operator without fixing the latent procedure, training, or design flaw guarantees repeat failure.
9. **Evaluating Fault Tree gates without Boolean reduction on repeated events:** If a shared power bus or cooling header feeds two redundant trains, plugging probabilities directly into the AND gate squares the common-cause probability and drastically underestimates top-event risk.
10. **Crashing non-critical turnaround activities:** Adding overtime to an activity with $TF > 0$ increases cost without shortening the outage; always crash the Critical Path and re-check for parallel critical paths after each day saved.
11. **Comparing $AC$ against $PV$ in Earned Value:** Spending equal to Planned Value ($AC = PV$) hides cost overruns whenever physical Earned Value lags behind ($EV < PV$). Always anchor both $SV$ and $CV$ on $EV$.
12. **Relying on closed block valves for turnaround vessel entry:** Closed valves can pass pressure or fluid; positive isolation requires rated spades/spectacle blinds logged on a Master Blind List plus LOTO and PTW gas testing.

---

## Appendix C. Source and figure index

### Authoritative references

| Source | Clauses / Chapters / Scope | Placed in |
|---|---|---|
| SAE JA1011:2009 & SAE JA1012:2011 | Sec. 5 (7 RCM questions, operating context, consequence criteria, default actions) | §1.2–1.3, Figure 2 |
| F. S. Nowlan & H. F. Heap (1978), *Reliability-Centered Maintenance* | Exhibit 2.13 (Six conditional failure-rate patterns, 11% vs. 89% split) | §1.1, Figure 1 |
| John Moubray (1997), *RCM II* (2nd ed.) | Ch. 1–2, 5–8 (RCM decision diagram, net P-F interval, FFI & multiple-failure math) | §1.1–1.4, Worked Example 1 |
| IEC 60812:2018 & MIL-STD-1629A | Sec. 4–5, Task 102 (FMEA vs. FMECA, quantitative criticality $C_m, C_r$) | §2.1–2.3, Worked Example 2 |
| AIAG & VDA FMEA Handbook (2019) | Action Priority (AP) High/Medium/Low tables & RPN limitations | §2.2, Figure 3 |
| IEC 62740:2015 & Latino et al., *Root Cause Analysis* (5th ed.) | Sec. 5, Annex B; Ch. 3, 5 (Physical/Human/Latent causes, 5 P's, RCA tool matrix) | §3.1–3.2 |
| W. E. Vesely et al. (1981), *Fault Tree Handbook* (NUREG-0492) | Ch. 4–7 (AND/OR gates, Boolean absorption, Minimal Cut Sets, rare-event bound) | §3.3, Figure 4, Worked Example 3 |
| T. Lenahan (2006) & J. Levitt (2004), Turnaround Management | Ch. 1–9 (TAR phases, scope freeze, 10/80/10 rule, discovery reserve, LOTO/blinds/PTW) | §4.1, §4.3–4.4 |
| PMI *PMBOK Guide* & ISO 14224:2016 | CPM forward/backward pass, crashing, EVM ($PV, EV, AC, \text{SPI}, \text{CPI}, \text{EAC}$); reliability taxonomy | §4.2–4.3, Figure 5, Worked Examples 4–5 |
| [[Industrial Energy Management and Maintenance Engineering]] | Sections 4–5 (Base PM/PdM, P-F curve, OEE, MTBF/MTTR/Availability, CMMS) | Assumed background, §1.2, §1.4 |

### Figure index (`.webp` assets in `Images/`)

| Figure | File | Content and Data Basis |
|---|---|---|
| Figure 1 | `ipe-rcm-01-six-failure-patterns.webp` | Six conditional failure-rate curves (Patterns A–F) with Nowlan & Heap (1978) shares ($4\%, 2\%, 5\%, 7\%, 14\%, 68\%$) |
| Figure 2 | `ipe-rcm-02-rcm-decision-diagram.webp` | SAE JA1011 / Moubray RCM consequence classification (H, S/E, O, N), proactive task hierarchy, and default actions |
| Figure 3 | `ipe-rcm-03-criticality-matrix-rpn.webp` | FMECA criticality matrix plotting Worked Example 2 feedwater pump failure modes ($S$ vs. $O$, RPN vs. AIAG-VDA High Severity override) |
| Figure 4 | `ipe-rcm-04-fault-tree-rcfa.webp` | Quantitative Fault Tree for Worked Example 3 (Loss of Plant Cooling Water, OR/AND gates, repeated common-cause bus $C$, Boolean MCS reduction) |
| Figure 5 | `ipe-rcm-05-turnaround-cpm-scurve.webp` | Two-panel turnaround control diagram: (a) CPM network for Worked Example 4 (15 d critical path) and (b) Day 6 Earned Value S-curve for Worked Example 5 |
