---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Management & organization"
subtopic:
  - Production & Operations Management
  - Quality & Reliability Management
concepts:
  - Lean principles, muda, mura, muri, and eight wastes
  - Value Stream Mapping (VSM), Process Cycle Efficiency (PCE), and Little's Law
  - Single-Minute Exchange of Die (SMED) and internal vs. external setup
  - Lean Six Sigma DMAIC workflow, SIPOC, and CTQ trees
  - Measurement System Analysis (MSA), Gage R&R (%SV, %Tolerance, ndc)
  - Short-term vs. long-term capability (Cp, Cpk, Pp, Ppk) and hidden factory RTY/DPU
  - Two-level factorial DOE (main effects, interactions) and Taguchi quadratic loss
  - Theory of Constraints (TOC) Five Focusing Steps
  - Throughput Accounting (T, I, OE, NP, ROI, T per constraint minute)
  - Drum-Buffer-Rope (DBR) scheduling and buffer management
  - Factory Physics, effective process variability, and Kingman's VUT equation
  - Gemba Kaizen, standardized work, Yamazumi charts, 5S, Andon, and A3 reports
  - Poka-Yoke mistake-proofing taxonomy and source inspection
  - Total Productive Maintenance (TPM) pillars and Nakajima's Six Big Losses
  - Integrated TLS (TOC, Lean, Six Sigma) shop-floor deployment
sources:
  - "Hopp & Spearman, Factory Physics, 3rd ed., Ch. 7-10"
  - "Rother & Shook, Learning to See, Parts I-IV"
  - "Shingo, A Revolution in Manufacturing: The SMED System, Ch. 1-4"
  - "Montgomery, Introduction to Statistical Quality Control, 8th ed., Ch. 8, 13"
  - "AIAG, Measurement Systems Analysis (MSA) Reference Manual, 4th ed., Ch. III, p. 78"
  - "George, Lean Six Sigma: Combining Six Sigma Quality with Lean Speed, Ch. 1-5"
  - "Goldratt & Cox, The Goal, 3rd rev. ed., and Cox & Schleier, Theory of Constraints Handbook, Ch. 1, 7, 17"
  - "Imai, Gemba Kaizen, 2nd ed., Ch. 1-5"
  - "Nakajima, Introduction to TPM, Ch. 2-3"
status: unread
board-subject: MESL
tags:
  - engineering-management
  - lean-six-sigma
  - theory-of-constraints
  - kaizen
  - tpm
  - operations
  - optional-topic
  - reading-pack
needs:
  - "[[Managing Engineering Operations and Innovation]]"
---
# Lean Six Sigma, Theory of Constraints, and Kaizen Shop-Floor Systems (optional)

> [!abstract] Overview
> - **Section 1** extends JIT and lean concepts from [[Managing Engineering Operations and Innovation]] into Value Stream Mapping (VSM), Little's Law, Process Cycle Efficiency (PCE), and Single-Minute Exchange of Die (SMED) setup compression (Worked Example 1).
> - **Section 2** builds the engineering machinery of Six Sigma DMAIC: Measurement System Analysis (Gage R&R and distinct categories), short-term vs. long-term process capability ($C_{pk}$ vs. $P_{pk}$), hidden-factory yield ($RTY$ and $DPU$), $2^k$ factorial experiments, and Taguchi expected loss reduction (Worked Examples 2 and 3).
> - **Section 3** develops Eliyahu Goldratt's Theory of Constraints (TOC): the Five Focusing Steps, Throughput Accounting product-mix optimization ($T/c_i$), Drum-Buffer-Rope (DBR) scheduling, and Hopp and Spearman's Factory Physics via Kingman's VUT equation (Worked Examples 4 and 5).
> - **Section 4** details shop-floor Kaizen systems: Gemba standardized work, Yamazumi operator balance charts, visual management, Shingo's Poka-Yoke taxonomy, and Total Productive Maintenance (TPM) decomposed through Nakajima's Six Big Losses (Worked Example 6).
> - **Section 5** synthesizes TOC, Lean, Six Sigma, and Kaizen into a unified deployment sequence (TLS) and evaluates a multi-stage plant upgrade in Philippine pesos (Worked Example 7).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** This optional expanded-learning pack draws on standard industrial and operations engineering references: Wallace J. Hopp and Mark L. Spearman, *Factory Physics*, 3rd ed. (`Hopp & Spearman 3e`); Mike Rother and John Shook, *Learning to See* (`Rother & Shook`); Shigeo Shingo, *A Revolution in Manufacturing: The SMED System* (`Shingo SMED`); Douglas C. Montgomery, *Introduction to Statistical Quality Control*, 8th ed. (`Montgomery 8e`); Automotive Industry Action Group, *Measurement Systems Analysis (MSA) Reference Manual*, 4th ed. (`AIAG MSA 4e`); Michael L. George, *Lean Six Sigma* (`George LSS`); Eliyahu M. Goldratt and Jeff Cox, *The Goal*, 3rd rev. ed. (`Goldratt`); James F. Cox III and John G. Schleier Jr., *Theory of Constraints Handbook* (`TOC Handbook`); Masaaki Imai, *Gemba Kaizen*, 2nd ed. (`Imai 2e`); and Seiichi Nakajima, *Introduction to TPM* (`Nakajima TPM`). Appendix C maps each reference and lists all seven figures.

**How to read this pack.** Sections 1 through 4 can be studied in order as four complementary engineering lenses on the same factory floor: flow time (Lean), variation (Six Sigma), bottleneck throughput (TOC), and daily shop-floor discipline (Kaizen and TPM). Section 5 brings all four together into a single plant-level financial and operational model. Monetary quantities use Philippine pesos (`PHP`), and numerical examples are illustrative shop-floor cases verified in Python.

**Assumed background.** Productivity, line balancing, kanban loop sizing, takt time, basic seven wastes, control charts ($\bar{x}$-$R$ and $p$), $C_p/C_{pk}$, basic Six Sigma (3.4 DPMO and $1.5\sigma$ shift), Taguchi quadratic loss $L = k(y-m)^2$, MTBF/MTTR availability, and baseline OEE from [[Managing Engineering Operations and Innovation]]. Basic probability, variance addition, and normal quantiles from [[Random Variables and Discrete-Continuous Probability Distributions]] and [[Statistical inference, regression & DOE]].

---

## 1. Lean production architecture, value stream mapping, and SMED

Walk onto a conventional batch-and-queue machine shop and watch a single steel casting move from receiving to shipping. The part spends less than four minutes actually being cut by a tool, yet it sits in wire baskets beside saws, milling machines, and inspection benches for two to three weeks. Traditional managers try to cut the four minutes of cutting time by buying faster spindles; Lean engineering attacks the two weeks of waiting.

### 1.1 The Toyota Production System house and the 3Ms

In [[Managing Engineering Operations and Innovation]], Lean production was introduced through Just-in-Time (JIT), kanban pull, and the seven wastes. On a real shop floor, those tools sit inside a structural framework known as the **Toyota Production System (TPS) house** (`Rother & Shook`; `Imai 2e`, Ch. 2). The foundation is operational stability: **5S**, **standardized work**, **heijunka** (leveling both production volume and product mix), and **TPM**. Two main pillars rise from that foundation: **Just-in-Time** (making only what is needed, when needed, in the amount needed, paced by takt time and pull) and **Jidoka** (building quality into the process so machines or operators stop automatically at the first abnormality). The roof is customer value: shortest lead time, lowest cost, highest quality, and safe working conditions.

> [!info] Muda, Mura, and Muri (The 3Ms)
> Toyota engineers classify shop-floor losses into three coupled terms. **Muda** (waste) is any activity that consumes resources without transforming the product in a way the customer will pay for. **Mura** (unevenness) is irregular scheduling or fluctuating batch sizes that force downstream stations to alternate between starving and expediting. **Muri** (overburden) is pushing machines or operators beyond safe, repeatable physical limits, which causes breakdowns and defects.
>
> *(Imai 2e, Ch. 5; Womack & Jones, Lean Thinking, Ch. 1)*

> [!tip] Quick fact
> - **Eight wastes (DOWNTIME):** Defects, Overproduction, Waiting, Non-utilized talent (the eighth waste added in modern Lean), Transportation, Inventory, Motion, Extra-processing.
> - **Overproduction is the worst waste** because making parts before a pull signal creates inventory, ties up floor space, hides defects until batches are inspected, and forces extra handling.
> - **Womack and Jones five Lean principles:** (1) specify value from the customer's view, (2) identify the value stream, (3) make value flow without interruption, (4) let the customer pull value, (5) pursue perfection.

### 1.2 Little's Law, value stream mapping, and process cycle efficiency

A **Value Stream Map (VSM)** traces both the physical flow of material (left to right along the bottom) and the flow of scheduling information (right to left along the top) from raw-material supplier to customer dock (`Rother & Shook`, Part I). Between every pair of process boxes, the mapper counts physical inventory triangles $I_j$ and converts each pile into **days of inventory** by dividing by daily customer demand $D$.

The mathematical law linking inventory piles to delivery lead time is **Little's Law**, a distribution-free identity that holds for any stable production system regardless of arrival pattern or processing distribution (`Hopp & Spearman 3e`, Ch. 7, p. 232):

$$\text{WIP} = \text{TH} \times \text{CT}$$

Here $\text{WIP}$ is average work-in-process inventory (units), $\text{TH}$ is average throughput rate (units per unit time), and $\text{CT}$ is average flow time or production lead time through the system (time). Rearranging gives $\text{CT} = \text{WIP}/\text{TH}$. Cutting lead time without changing customer demand ($\text{TH}$) is mathematically impossible unless $\text{WIP}$ falls by the exact same factor.

> [!info] Process Cycle Efficiency (PCE)
> **Process Cycle Efficiency (PCE)**, also called value-added ratio, is the fraction of total production lead time during which the product is actually undergoing value-added transformation.
>
> Formula: $\text{PCE} = \dfrac{\text{Value-Added Time (VA)}}{\text{Total Production Lead Time (PLT)}} \times 100\%$
>
> Typical values: traditional batch shops operate at $0.05\%$ to $5\%$; world-class continuous-flow Lean cells exceed $20\%$ to $25\%$.
>
> *(George LSS, Ch. 3; Rother & Shook, Part II)*

In a future-state VSM, engineers convert push queues into controlled flow using four mechanisms: (1) establish a **pacemaker process** (the single point in the value stream that receives the customer schedule), (2) use **continuous flow** or capped **FIFO lanes** downstream of the pacemaker, (3) place **kanban supermarkets** upstream where batch equipment (like heat-treat furnaces or stamping presses) prevents one-piece flow, and (4) release work in small, leveled increments (**pitch** $= \text{takt time} \times \text{pack-out quantity}$) using a **heijunka box**.

### 1.3 Single-Minute Exchange of Die (SMED)

Why do factories run huge batches that bloat WIP and ruin PCE? Because changing dies, fixtures, or CNC tooling takes an hour or more. When setup time $S$ is long, planners spread $S$ over large lot sizes to keep machine utilization high, which directly creates overproduction and multi-week queues.

Shigeo Shingo developed **Single-Minute Exchange of Die (SMED)** at Toyota to cut changeover time to a single-digit number of minutes (under 10 minutes), defined from the **last good part** of the outgoing batch to the **first good part** of the incoming batch (`Shingo SMED`, Ch. 2, pp. 25–35). SMED works in four disciplined stages:

1. **Observe and separate:** film the changeover and split every task into **internal setup** (work that physically requires the machine to be stopped, such as unclamping a die inside the press) and **external setup** (work that can be done while the machine is still running, such as fetching the next die, preheating molds, or staging tools on a shadow-board cart).
2. **Move external tasks outside:** simply moving preparation, tool transport, and post-run cleanup outside machine downtime typically cuts internal setup by 30% to 50% at near-zero capital cost.
3. **Convert internal to external:** redesign fixtures so alignment and pre-setting happen offline. Examples include standardized die shut-heights, bolster-plate sub-plates, and preset tool holders on a bench presetter.
4. **Streamline remaining internal steps:** replace threaded bolts with quarter-turn cam clamps, hydraulic clamps, or locating dowel pins; eliminate trial-and-error adjustments by using fixed mechanical stops and digital readouts; deploy two technicians in parallel for symmetrical left-right clamping.

> [!tip] Quick fact
> - **SMED definition:** elapsed time from the **last good piece** of Lot A to the **first good piece** of Lot B (includes trial runs and first-article inspection in addition to wrench time).
> - **Batch-size payoff:** cutting internal setup by $8\times$ allows either $8\times$ smaller batches at the same changeover budget, or recovered machine capacity on a bottleneck station.

> [!example] Worked Example 1. Current-state vs. future-state VSM, Little's Law, and SMED
> A hydraulic valve-block line runs one 8-hour shift per day with 30 min of planned breaks (450 min/day available) to meet customer demand of 300 blocks/day. Four operations run in sequence: Sawing (CT = 40 s), CNC Milling (CT = 75 s), Deburring (CT = 50 s), and Final Inspection (CT = 45 s). Current inventory counts are 1,800 raw castings, 900 after Sawing, 1,200 after CNC Milling, and 600 after Deburring. The CNC Mill currently runs 1 changeover per day requiring 72 min of machine downtime.
>
> (a) Compute takt time, total value-added time, current WIP, current production lead time, and current PCE.
> (b) A SMED event on the CNC Mill externalizes 42 min of staging, converts 15 min of fixture alignment to offline presetting, and streamlines clamping by 6 min. If the cell shifts from 1 changeover/day to 4 changeovers/day (small-lot leveling), find the new internal setup time and net daily capacity gained on the CNC Mill.
> (c) Pull supermarkets and FIFO lanes cut inventory to 300 raw castings and 150 units between each subsequent pair of stages. Find the future-state WIP, lead time, and PCE.
>
> **Basis.** Steady-state demand $D = 300\text{ units/day}$; $450\text{ min/day} = 27{,}000\text{ s/day}$; Little's Law applies to steady WIP. *(Rother & Shook, Part II; Shingo SMED, Ch. 2)*
>
> **Step 1. Takt time and value-added time**
> $$\text{Takt} = \frac{450\text{ min/day} \times 60\text{ s/min}}{300\text{ units/day}} = \frac{27{,}000\text{ s}}{300\text{ units}} = 90.0\text{ s/unit}$$
> $$\text{VA} = 40 + 75 + 50 + 45 = 210\text{ s} = 3.50\text{ min}$$
>
> **Step 2. Current WIP, lead time, and PCE**
> $$\text{WIP}_{\text{curr}} = 1{,}800 + 900 + 1{,}200 + 600 = 4{,}500\text{ units}$$
> $$\text{Wait time} = \frac{\text{WIP}_{\text{curr}}}{D} = \frac{4{,}500\text{ units}}{300\text{ units/day}} = 15.0\text{ days}$$
> $$\text{PLT}_{\text{curr}} = 15.0\text{ days} \times 27{,}000\text{ s/day} + 210\text{ s} = 405{,}210\text{ s}$$
> $$\text{PCE}_{\text{curr}} = \frac{210\text{ s}}{405{,}210\text{ s}} \times 100\% = 0.052\%$$
>
> **Step 3. SMED internal setup and capacity recovery**
> $$S_{\text{after}} = 72 - 42 - 15 - 6 = 9\text{ min/changeover}$$
> $$\text{Total daily setup (4 changeovers)} = 4 \times 9 = 36\text{ min/day}$$
> $$\text{Net time recovered} = 72 - 36 = 36\text{ min/day} = 2{,}160\text{ s/day}$$
> $$\text{Extra CNC capacity} = \frac{2{,}160\text{ s/day}}{75\text{ s/unit}} = 28.8\text{ units/day}$$
>
> **Step 4. Future-state WIP, lead time, and PCE**
> $$\text{WIP}_{\text{fut}} = 300 + 150 + 150 + 150 = 750\text{ units} \quad (-83.3\%)$$
> $$\text{Wait time}_{\text{fut}} = \frac{750\text{ units}}{300\text{ units/day}} = 2.50\text{ days}$$
> $$\text{PLT}_{\text{fut}} = 2.50 \times 27{,}000 + 210 = 67{,}710\text{ s}$$
> $$\text{PCE}_{\text{fut}} = \frac{210}{67{,}710} \times 100\% = 0.310\%$$
>
> > [!success] Answer
> > (a) Takt **90.0 s**, VA **210 s**, WIP **4,500 units**, lead time **15.0 days**, PCE **0.052%**.
> > (b) Internal setup drops from 72 min to **9 min**; running 4 changeovers/day still frees **36 min/day** (**+28.8 units/day** CNC capacity).
> > (c) Future WIP **750 units** (down 83.3%), lead time **2.50 days**, PCE **0.310%** (a $6\times$ gain).

![[lss-toc-01-vsm-flow.webp|580]]
*Figure 1. Current-state vs. future-state Value Stream Map lead-time profiles for Worked Example 1, showing how pull supermarkets compress wait time from 15.0 days to 2.5 days while value-added processing stays at 210 s.*

![[lss-toc-02-smed-changeover.webp|560]]
*Figure 2. Four-stage SMED compression of CNC Milling setup time from 72 min to 9 min in Worked Example 1, separating and converting 57 min into external work performed while the spindle runs.*

---

## 2. Six Sigma DMAIC engineering, measurement systems, and factorial design

Lean removes idle time between machines, yet a fast line that produces out-of-tolerance bores simply generates scrap faster. **Six Sigma** attacks the second enemy of industrial operations: **process variation** (`Montgomery 8e`, Ch. 1; `George LSS`, Ch. 2). In [[Managing Engineering Operations and Innovation]], Six Sigma was introduced through DPMO, the $1.5\sigma$ long-term drift, $C_p/C_{pk}$, and FMEA. Here we build the engineering tools required to execute a real **DMAIC** project on mechanical hardware.

### 2.1 The DMAIC engineering workflow

DMAIC is an empirical problem-solving cycle governed by the transfer function $Y = f(X_1, X_2, \dots, X_k) + \varepsilon$, where $Y$ is a Critical-to-Quality (CTQ) output and $X_i$ are controllable process inputs.

| Phase | Core Engineering Question | Primary Technical Deliverables |
|---|---|---|
| **Define** | What defect costs the most, and where are the process boundaries? | Project charter, **SIPOC** (Suppliers, Inputs, Process, Outputs, Customers), Voice of Customer to **CTQ tree** |
| **Measure** | Can we trust our gages, and what is the true baseline capability? | **MSA / Gage R&R**, baseline $C_p/C_{pk}$ and $P_p/P_{pk}$, **RTY** and hidden-factory DPU |
| **Analyze** | Which vital-few $X_i$ inputs drive the variation in $Y$? | Fishbone and FMEA screening, hypothesis tests, ANOVA, regression, root-cause verification |
| **Improve** | What factor settings minimize defects and sensitivity to noise? | **$2^k$ factorial DOE**, response surface optimization, Taguchi robust parameter design, pilot run |
| **Control** | How do we lock in the gain so the process never drifts back? | Control plan, SPC charts ($\bar{x}$-$R$, $p$), Poka-Yoke interlocks, standardized work, handoff to operations |

*(George LSS, Ch. 4; Montgomery 8e, Ch. 1)*

### 2.2 Measurement System Analysis (MSA) and Gage R&R

Before analyzing production data in the Measure phase, an engineer must prove that the observed variation comes from the parts and not from a sloppy micrometer or inconsistent operator technique. Because measurement error and true part variation are independent random variables, their variances add (`Montgomery 8e`, Ch. 8; `AIAG MSA 4e`, Ch. III, p. 78):

$$\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2, \qquad \sigma_{\text{GRR}}^2 = \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2$$

- **Repeatability (Equipment Variation, EV):** variation observed when the *same* operator measures the *same* part repeatedly with the *same* gage. High repeatability points to worn anvils, fixture play, or insufficient gage resolution.
- **Reproducibility (Appraiser Variation, AV):** variation among *different* operators measuring the same parts, including operator-by-part interaction. High reproducibility points to unclear clamping methods, inconsistent measurement location, or lack of training.

The Automotive Industry Action Group (**AIAG MSA 4th edition**) evaluates a gage using three metrics:

1. **Percent Study Variation ($\%\text{SV}$ or $\%\text{GRR}$):** used when the gage monitors process control and capability:
$$\%\text{SV} = \frac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}} \times 100\%$$
2. **Percent Tolerance ($\%\text{Tol}$ or Precision-to-Tolerance ratio $P/T$):** used when the gage sorts good vs. bad parts against drawing limits (4th edition uses $6\sigma$):[^aiag-multiplier]
$$\%\text{Tol} = \frac{6\,\sigma_{\text{GRR}}}{\text{USL} - \text{LSL}} \times 100\%$$
3. **Number of Distinct Categories ($\text{ndc}$):** counts how many non-overlapping groups of parts the measurement system can resolve across the process spread, truncated to an integer:
$$\text{ndc} = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor$$

> [!tip] Quick fact
> - **AIAG MSA 4th ed. acceptance bands** (apply to both $\%\text{SV}$ and $\%\text{Tol}$; on a variance $\%$-contribution basis, square them to $1\%$ and $9\%$):
>   - **$< 10\%$:** acceptable measurement system.
>   - **$10\%$ to $30\%$:** conditional (may be acceptable depending on criticality, gage cost, and rework cost).
>   - **$> 30\%$:** unacceptable; fix the gage or method before trusting any SPC or DOE data.
> - **Resolution floor:** $\text{ndc} \ge 5$ is required for process control (`AIAG MSA 4e`, p. 78).

### 2.3 Short-term capability ($C_{pk}$), long-term performance ($P_{pk}$), and the hidden factory

In [[Managing Engineering Operations and Innovation]], $C_p$ and $C_{pk}$ were defined using the within-subgroup standard deviation $\hat{\sigma}_{\text{ST}} = \bar{R}/d_2$. Over weeks of production, tool wear, ambient temperature shifts, and raw-material lot changes shift the process mean and inflate the overall standard deviation $\sigma_{\text{LT}}$ computed across all individual measurements ($s = \sqrt{\sum(x_i-\bar{x})^2/(N-1)}$).

> [!info] Capability ($C_p, C_{pk}$) vs. Performance ($P_p, P_{pk}$)
> **$C_p$ and $C_{pk}$** use the **short-term (within-subgroup)** standard deviation $\sigma_{\text{ST}}$, which measures the inherent capability of a stable machine without drift. **$P_p$ and $P_{pk}$** use the **long-term (overall)** standard deviation $\sigma_{\text{LT}}$, which measures what the customer actually receives over time:
>
> $$P_p = \frac{\text{USL} - \text{LSL}}{6\,\sigma_{\text{LT}}}, \qquad P_{pk} = \min\!\left(\frac{\text{USL} - \mu}{3\,\sigma_{\text{LT}}},\; \frac{\mu - \text{LSL}}{3\,\sigma_{\text{LT}}}\right)$$
>
> A wide gap between $C_{pk}$ and $P_{pk}$ reveals shift-to-shift drift or lot-to-lot instability, even if the machine itself is precise.
>
> *(Montgomery 8e, Ch. 8)*

A second diagnostic in the Measure phase uncovers the **hidden factory**: rework loops buried inside a production line that inflate traditional Final Yield. If a 3-stage line has stage First-Pass Yields $y_1, y_2, y_3$, its **Rolled Throughput Yield** is $\text{RTY} = \prod y_i$. Under a Poisson defect model, the average **Defects Per Unit (DPU)** across the entire value stream is tied directly to $\text{RTY}$ (`George LSS`, Ch. 3):

$$\text{RTY} = e^{-\text{DPU}} \implies \text{DPU} = -\ln(\text{RTY})$$

> [!example] Worked Example 2. Gage R&R verdict, $C_{pk}$ vs. $P_{pk}$, and hidden-factory DPU
> A CNC boring cell machines housing bores specified at $40.00 \pm 0.12\text{ mm}$ ($\text{LSL} = 39.88\text{ mm}$, $\text{USL} = 40.12\text{ mm}$).
> (a) An ANOVA Gage R&R study yields variance components $\sigma_{\text{repeat}}^2 = 1.6 \times 10^{-5}\text{ mm}^2$, $\sigma_{\text{reprod}}^2 = 9.0 \times 10^{-6}\text{ mm}^2$, and $\sigma_{\text{part}}^2 = 6.25 \times 10^{-4}\text{ mm}^2$. Compute $\sigma_{\text{GRR}}$, $\%\text{Contribution}$, $\%\text{SV}$, $\%\text{Tol}$ (6-sigma basis), and $\text{ndc}$, then state the AIAG verdict.
> (b) Process data give $\mu = 40.015\text{ mm}$, within-subgroup $\sigma_{\text{ST}} = 0.020\text{ mm}$, and overall $\sigma_{\text{LT}} = 0.028\text{ mm}$. Compute $C_p, C_{pk}, P_p, P_{pk}$ and interpret the gap.
> (c) The three machining stages have First-Pass Yields of $96\%$, $94\%$, and $98\%$. Find RTY and total DPU.
>
> **Basis.** AIAG MSA 4th ed. ($6\sigma$ multiplier, 10%/30% bands, $\text{ndc} \ge 5$); normal capability model. *(AIAG MSA 4e, p. 78; Montgomery 8e, Ch. 8)*
>
> **Step 1. Gage R&R variance decomposition and AIAG metrics**
> $$\sigma_{\text{GRR}}^2 = 1.6 \times 10^{-5} + 9.0 \times 10^{-6} = 2.5 \times 10^{-5}\text{ mm}^2 \implies \sigma_{\text{GRR}} = 0.0050\text{ mm}$$
> $$\sigma_{\text{total}}^2 = 6.25 \times 10^{-4} + 2.5 \times 10^{-5} = 6.50 \times 10^{-4}\text{ mm}^2 \implies \sigma_{\text{total}} = 0.02550\text{ mm}$$
> $$\sigma_{\text{part}} = \sqrt{6.25 \times 10^{-4}} = 0.0250\text{ mm}$$
> $$\%\text{Contribution} = \frac{2.5 \times 10^{-5}}{6.50 \times 10^{-4}} \times 100\% = 3.85\%$$
> $$\%\text{SV} = \frac{0.0050}{0.02550} \times 100\% = 19.61\%$$
> $$\%\text{Tol} = \frac{6(0.0050)}{40.12 - 39.88} \times 100\% = \frac{0.0300}{0.24} \times 100\% = 12.50\%$$
> $$\text{ndc} = \left\lfloor 1.41 \times \frac{0.0250}{0.0050} \right\rfloor = \lfloor 7.05 \rfloor = 7$$
>
> **Step 2. Short-term vs. long-term capability**
> $$C_p = \frac{0.24}{6(0.020)} = 2.000, \qquad C_{pk} = \min\!\left(\frac{40.12 - 40.015}{3(0.020)},\; \frac{40.015 - 39.88}{3(0.020)}\right) = \min(1.750,\; 2.250) = 1.750$$
> $$P_p = \frac{0.24}{6(0.028)} = 1.429, \qquad P_{pk} = \min\!\left(\frac{0.105}{3(0.028)},\; \frac{0.135}{3(0.028)}\right) = \min(1.250,\; 1.607) = 1.250$$
>
> **Step 3. Rolled Throughput Yield and DPU**
> $$\text{RTY} = 0.96 \times 0.94 \times 0.98 = 0.8844 \text{ (or } 88.44\%)$$
> $$\text{DPU} = -\ln(0.8844) = 0.1229\text{ defects/unit}$$
>
> > [!success] Answer
> > (a) $\sigma_{\text{GRR}} = \mathbf{0.0050\text{ mm}}$, $\%\text{Contribution} = \mathbf{3.85\%}$, $\%\text{SV} = \mathbf{19.61\%}$, $\%\text{Tol} = \mathbf{12.50\%}$, $\text{ndc} = \mathbf{7}$ ($\ge 5$). Verdict: **conditional (10% to 30% band)**; acceptable for monitoring, with repeatability ($\sigma_{\text{repeat}} = 0.0040\text{ mm}$) slightly larger than reproducibility ($0.0030\text{ mm}$).
> > (b) $C_p = \mathbf{2.00}$, $C_{pk} = \mathbf{1.75}$; $P_p = \mathbf{1.43}$, $P_{pk} = \mathbf{1.25}$. The machine is inherently capable ($C_{pk} > 1.67$), so long-term performance drops below 1.33 because of between-subgroup drift and a $+0.015\text{ mm}$ off-center mean.
> > (c) $\text{RTY} = \mathbf{88.44\%}$, $\text{DPU} = \mathbf{0.123\text{ defects/unit}}$ (11.56% of parts hit the hidden rework factory).

![[lss-toc-03-gage-rr-capability.webp|600]]
*Figure 3. Left: AIAG Gage R&R metrics plotted against the 10% and 30% decision bands for Worked Example 2. Right: short-term inherent capability ($C_{pk} = 1.75$) vs. long-term drifted performance ($P_{pk} = 1.25$).*

### 2.4 Factorial Design of Experiments ($2^k$ DOE) and Taguchi Expected Loss

Changing one factor at a time (OFAT) misses **interactions**, where the effect of Factor A depends on the level of Factor B. In the DMAIC Improve phase, engineers run **two-level factorial experiments ($2^k$)**, testing every combination of Low ($-$) and High ($+$) settings across $k$ factors (`Montgomery 8e`, Ch. 13).

For a $2^2$ design with mean responses $\bar{y}_{--}, \bar{y}_{+-}, \bar{y}_{-+}, \bar{y}_{++}$:
- **Main effect of A:** $E_A = \dfrac{1}{2}\left[(\bar{y}_{+-} - \bar{y}_{--}) + (\bar{y}_{++} - \bar{y}_{-+})\right]$
- **Main effect of B:** $E_B = \dfrac{1}{2}\left[(\bar{y}_{-+} - \bar{y}_{--}) + (\bar{y}_{++} - \bar{y}_{+-})\right]$
- **Interaction effect AB:** $E_{AB} = \dfrac{1}{2}\left[(\bar{y}_{++} - \bar{y}_{+-}) - (\bar{y}_{-+} - \bar{y}_{--})\right]$

Graphically, parallel lines on an interaction plot mean zero interaction ($E_{AB} = 0$); diverging or crossing lines reveal a physical interaction that OFAT testing would miss.

Once DOE identifies settings that reduce variation and center the mean, the financial value of moving *inside* specification limits is quantified by the **expected Taguchi quadratic loss**. Recall from [[Managing Engineering Operations and Innovation]] that $L(y) = k(y - m)^2$, where $k = A_0 / \Delta^2$ ($A_0$ is the scrap/rework cost at tolerance boundary $\Delta$). Taking the statistical expectation over a process with mean $\mu$ and variance $\sigma^2$ yields (`Montgomery 8e`, Ch. 13):

$$E[L] = k\left[\sigma^2 + (\mu - m)^2\right]$$

This equation exposes why centering the mean ($\mu \to m$) and shrinking variance ($\sigma^2$) both directly cut expected cost per unit, whereas traditional goal-post inspection treats every part inside $m \pm \Delta$ as having zero loss.

> [!example] Worked Example 3. $2^2$ factorial interaction and Taguchi expected loss savings
> (a) A CNC turning Improve experiment tests Cutting Speed $A$ ($- = 120\text{ m/min}$, $+ = 200\text{ m/min}$) and Feed Rate $B$ ($- = 0.10\text{ mm/rev}$, $+ = 0.25\text{ mm/rev}$) on surface roughness $R_a$ ($\mu\text{m}$, smaller is better). Replicated corner means are $\bar{y}_{--} = 1.60\ \mu\text{m}$, $\bar{y}_{+-} = 1.20\ \mu\text{m}$, $\bar{y}_{-+} = 3.40\ \mu\text{m}$, and $\bar{y}_{++} = 2.20\ \mu\text{m}$. Compute $E_A$, $E_B$, and $E_{AB}$.
> (b) On a companion shaft diameter specified at $25.00 \pm 0.05\text{ mm}$ (scrap cost $A_0 = \text{PHP } 400$ at the spec boundary), DMAIC reduces process bias $|\mu - m|$ from $0.012\text{ mm}$ to $0.002\text{ mm}$ and standard deviation $\sigma$ from $0.018\text{ mm}$ to $0.009\text{ mm}$. Find the Taguchi loss coefficient $k$, expected loss per shaft before and after, and annual savings at 50,000 shafts/year.
>
> **Basis.** Orthogonal $2^2$ contrasts; nominal-is-best quadratic loss $E[L] = k[\sigma^2 + (\mu - m)^2]$. *(Montgomery 8e, Ch. 13)*
>
> **Step 1. Main effects and interaction**
> $$E_A = \frac{1}{2}\left[(1.20 - 1.60) + (2.20 - 3.40)\right] = \frac{1}{2}(-0.40 - 1.20) = -0.80\ \mu\text{m}$$
> $$E_B = \frac{1}{2}\left[(3.40 - 1.60) + (2.20 - 1.20)\right] = \frac{1}{2}(+1.80 + 1.00) = +1.40\ \mu\text{m}$$
> $$E_{AB} = \frac{1}{2}\left[(2.20 - 1.20) - (3.40 - 1.60)\right] = \frac{1}{2}(1.00 - 1.80) = -0.40\ \mu\text{m}$$
>
> **Step 2. Taguchi loss coefficient and expected loss**
> $$k = \frac{A_0}{\Delta^2} = \frac{400\text{ PHP}}{(0.05\text{ mm})^2} = 160{,}000\text{ PHP/mm}^2$$
> $$E[L]_{\text{before}} = 160{,}000\left[(0.018)^2 + (0.012)^2\right] = 160{,}000(0.000468) = \text{PHP } 74.88/\text{unit}$$
> $$E[L]_{\text{after}} = 160{,}000\left[(0.009)^2 + (0.002)^2\right] = 160{,}000(0.000085) = \text{PHP } 13.60/\text{unit}$$
> $$\text{Annual savings} = (74.88 - 13.60) \times 50{,}000 = \text{PHP } 3{,}064{,}000/\text{year}$$
>
> > [!success] Answer
> > (a) $E_A = \mathbf{-0.80\ \mu\text{m}}$, $E_B = \mathbf{+1.40\ \mu\text{m}}$, $E_{AB} = \mathbf{-0.40\ \mu\text{m}}$ (higher cutting speed cuts roughness three times more sharply at high feed than at low feed; lowest roughness is $1.20\ \mu\text{m}$ at $A+, B-$).
> > (b) $k = \mathbf{160{,}000\text{ PHP/mm}^2}$; expected loss drops from **PHP 74.88** to **PHP 13.60/unit**, saving **PHP 3,064,000/year**.

![[lss-toc-04-doe-interaction.webp|600]]
*Figure 4. Left: $2^2$ factorial interaction plot for CNC surface roughness $R_a$ in Worked Example 3a (non-parallel lines show the $-0.40\ \mu\text{m}$ speed-feed interaction). Right: Taguchi quadratic loss curve vs. traditional goal-post step cost for Worked Example 3b.*

---

## 3. Theory of Constraints, throughput accounting, and factory physics

A plant can run Lean events and Six Sigma projects on ten workstations and still see zero increase in monthly profit. Why? Because a chain of dependent workstations has **at least one constraint (bottleneck)** whose capacity limits the output of the entire plant. Saving an hour on a non-bottleneck machine only creates an extra hour of idle time; losing an hour on the bottleneck loses an hour of output for the entire factory (`Goldratt`, Ch. 19; `TOC Handbook`, Ch. 1).

### 3.1 The Five Focusing Steps (5FS)

Eliyahu M. Goldratt formalized the **Theory of Constraints (TOC)** around five sequential management steps (`Goldratt`, Ch. 36; `TOC Handbook`, Ch. 1):

1. **Identify the system's constraint:** locate the single physical workstation, policy, or market limit with the highest load-to-capacity ratio (or largest persistent upstream queue).
2. **Exploit the constraint:** squeeze maximum output out of the existing constraint *without* buying new machines. Never let the bottleneck starve for material, never let it process defective upstream parts (place inspection *before* the bottleneck), stagger lunch breaks, and run SMED on the bottleneck first.
3. **Subordinate everything else to the constraint:** deliberately hold non-bottleneck stations back to the bottleneck's pace. Running upstream machines at 100% "efficiency" when the bottleneck can only absorb 80% floods the floor with WIP and lengthens lead times.
4. **Elevate the constraint:** only after Steps 2 and 3 are exhausted, invest capital to expand bottleneck capacity (add a shift, outsource overflow, buy a second machine, or offload operations to older non-bottleneck machines).
5. **Prevent inertia (return to Step 1):** once the constraint breaks, a new bottleneck appears elsewhere in the plant or in market demand. Old scheduling rules built for the previous constraint must be scrapped.

> [!tip] Quick fact
> - **Goldratt's two core rules:** (1) An hour lost at a bottleneck is an hour lost for the entire system. (2) An hour saved at a non-bottleneck is a mirage.
> - **Dependent events + statistical fluctuations:** even in a "balanced" line where every station has the exact same average speed, random delays accumulate downstream while random speedups cannot be passed forward (the Boy Scout hike / matchstick-and-dice effect in *The Goal*). Therefore, balance **flow**, not capacity.

### 3.2 Throughput Accounting (TA) and product-mix optimization

Traditional cost accounting allocates fixed factory overhead across machine hours, which can make a high-margin product that consumes heavy bottleneck time look more profitable than a lower-margin product that flies through the bottleneck. Goldratt replaced cost-per-unit allocation with **Throughput Accounting**, built on three operational definitions (`TOC Handbook`, Ch. 17):

> [!info] Throughput Accounting Metrics ($T, I, OE$)
> - **Throughput ($T$):** the rate at which the system generates money through *sales* (not production): $T = \text{Selling Price} - \text{Totally Variable Cost (TVC)}$, where TVC is usually raw materials, purchased components, and sales commissions.
> - **Inventory / Investment ($I$):** all money tied up in things the system intends to sell (raw materials, WIP, finished goods, plus equipment).
> - **Operating Expense ($OE$):** all money spent turning Inventory into Throughput (direct labor, utilities, rent, depreciation, salaries). Direct labor is treated as a fixed period expense in the short run.
>
> Financial formulas: $\text{Net Profit (NP)} = T - OE$, $\quad \text{ROI} = \dfrac{T - OE}{I}$, $\quad \text{Productivity} = \dfrac{T}{OE}$, $\quad \text{Inventory Turns} = \dfrac{T}{I}$.
>
> *(Goldratt; TOC Handbook, Ch. 17)*

When market demand exceeds the capacity of a single constraint, the profit-maximizing product mix is found by ranking products in descending order of **Throughput per Constraint Minute ($T/c_i$)**, never by unit contribution margin $T_i$ alone.

> [!example] Worked Example 4. TOC product-mix decision vs. traditional margin ranking
> A machine shop operates 2,400 min/week (40 h/week) with fixed Operating Expense $OE = \text{PHP } 180{,}000/\text{week}$. Three products (P1, P2, P3) pass through Lathe, Mill, and Grinder with the routing and financial data below. Find the system constraint, then compare weekly Net Profit under (a) traditional ranking by highest unit margin $T_i$ and (b) TOC ranking by highest Throughput per Constraint Minute $T_i / c_i$.
>
> | Product | Weekly Demand | Price (PHP) | TVC (PHP) | Unit $T$ (PHP) | Lathe (min) | Mill (min) | Grinder (min) |
> |---|---:|---:|---:|---:|---:|---:|---:|
> | P1 | 100 | 2,800 | 1,200 | 1,600 | 6 | 12 | 6 |
> | P2 | 80 | 3,500 | 1,500 | 2,000 | 8 | 20 | 8 |
> | P3 | 120 | 2,100 | 1,000 | 1,100 | 6 | 6 | 7 |
>
> **Basis.** Single-constraint weekly capacity = 2,400 min; integer units; $OE$ fixed at PHP 180,000/week. *(TOC Handbook, Ch. 17)*
>
> **Step 1. Identify the constraint (total load vs. 2,400 min available)**
> $$\text{Lathe load} = 100(6) + 80(8) + 120(6) = 1{,}960\text{ min} \quad (81.7\%)$$
> $$\text{Mill load} = 100(12) + 80(20) + 120(6) = 3{,}520\text{ min} \quad (146.7\% \to \textbf{Constraint})$$
> $$\text{Grinder load} = 100(6) + 80(8) + 120(7) = 2{,}080\text{ min} \quad (86.7\%)$$
>
> **Step 2. Throughput per constraint (Mill) minute**
> $$\text{P1: } \frac{1{,}600}{12} = \text{PHP } 133.33/\text{min}, \qquad \text{P2: } \frac{2{,}000}{20} = \text{PHP } 100.00/\text{min}, \qquad \text{P3: } \frac{1{,}100}{6} = \text{PHP } 183.33/\text{min}$$
>
> **Step 3. Traditional mix (rank by Unit $T$: P2 $\to$ P1 $\to$ P3)**
> - Make all 80 P2: $80 \times 20 = 1{,}600\text{ min}$ used; $800\text{ min}$ left.
> - Make $\lfloor 800/12 \rfloor = 66$ P1: $66 \times 12 = 792\text{ min}$ used; $8\text{ min}$ left.
> - Make $\lfloor 8/6 \rfloor = 1$ P3: $6\text{ min}$ used; $2\text{ min}$ left.
> $$T_{\text{trad}} = 80(2{,}000) + 66(1{,}600) + 1(1{,}100) = \text{PHP } 266{,}700$$
> $$\text{NP}_{\text{trad}} = 266{,}700 - 180{,}000 = \text{PHP } 86{,}700/\text{week}$$
>
> **Step 4. TOC mix (rank by $T/\text{Mill min}$: P3 $\to$ P1 $\to$ P2)**
> - Make all 120 P3: $120 \times 6 = 720\text{ min}$ used; $1{,}680\text{ min}$ left.
> - Make all 100 P1: $100 \times 12 = 1{,}200\text{ min}$ used; $480\text{ min}$ left.
> - Make $\lfloor 480/20 \rfloor = 24$ P2: $24 \times 20 = 480\text{ min}$ used; $0\text{ min}$ left.
> $$T_{\text{TOC}} = 120(1{,}100) + 100(1{,}600) + 24(2{,}000) = \text{PHP } 340{,}000$$
> $$\text{NP}_{\text{TOC}} = 340{,}000 - 180{,}000 = \text{PHP } 160{,}000/\text{week}$$
>
> > [!success] Answer
> > The **Mill** is the constraint (146.7% load). Traditional margin ranking yields **PHP 86,700/week**; TOC ranking (120 P3, 100 P1, 24 P2) yields **PHP 160,000/week**, a gain of **+PHP 73,300/week** (+84.5%) with zero added labor or machines.

### 3.3 Drum-Buffer-Rope (DBR) and Kingman's VUT equation

How does a shop floor execute Step 3 (Subordinate) every hour? Goldratt's scheduling mechanism is **Drum-Buffer-Rope (DBR)** (`TOC Handbook`, Ch. 7):

- **Drum:** the detailed production schedule of the constraint (and only the constraint), which sets the cadence for the whole plant.
- **Buffer:** a protective **time buffer** (material released ahead of the Drum's scheduled start time, not a fixed pile of random parts) that shields the Drum from upstream breakdowns and variability. A **shipping buffer** similarly protects customer due dates from downstream variation. **Buffer Management** divides buffer penetration into three zones: **Green** (0–33% consumed, normal), **Yellow** (34–67%, watch and prepare recovery), and **Red** (68–100%, expedite immediately and log the root cause for Kaizen).
- **Rope:** the communication link tying raw-material release at the gating station directly to the Drum's consumption rate so total plant WIP stays capped.

DBR and Lean pull both obey the quantitative laws of **Factory Physics** (`Hopp & Spearman 3e`, Ch. 8). Consider a workstation with natural processing time $t_0$ and squared coefficient of variation $c_0^2 = (\sigma_0/t_0)^2$. If the machine suffers random breakdowns with mean time between failures $\text{MTBF}$ and mean repair time $m_r = \text{MTTR}$ (with repair-time squared CV $c_r^2$), its availability is $A = \text{MTBF}/(\text{MTBF} + m_r)$, and its **effective process time** and **effective variability** become (`Hopp & Spearman 3e`, Ch. 8, pp. 266–268):

$$t_e = \frac{t_0}{A}, \qquad c_e^2 = c_0^2 + (1 + c_r^2)\,A(1 - A)\frac{m_r}{t_0}$$

Notice the factor $m_r / t_0$ in $c_e^2$: at the *same* availability $A = 90\%$, one rare 100-minute breakdown inflates effective variability ten times more than ten short 10-minute stops. Now feed jobs into this workstation at arrival rate $r_a$ (utilization $u = r_a t_e < 1$) with interarrival variability $c_a^2$. **Kingman's VUT equation** gives the average waiting time in queue:[^vut-scope]

$$\text{CT}_q \approx \underbrace{\left(\frac{c_a^2 + c_e^2}{2}\right)}_{V\text{ (Variability)}} \underbrace{\left(\frac{u}{1 - u}\right)}_{U\text{ (Utilization)}} \underbrace{t_e}_{T\text{ (Time)}}, \qquad \text{CT} = \text{CT}_q + t_e$$

Kingman's equation is the mathematical bridge connecting all three philosophies:
- **Utilization ($U$):** the factor $u/(1 - u)$ explodes nonlinearly as $u \to 1$. Moving from $u = 80\%$ ($U = 4$) to $u = 95\%$ ($U = 19$) nearly quintuples queue time and WIP.
- **Variability ($V$):** **Lean/DBR** slashes $c_a^2$ through heijunka leveling and Rope-paced releases; **Six Sigma and TPM** slash $c_e^2$ by cutting defects, rework, and long repair times $m_r$.
- **Factory Physics Buffer Law:** variability in a production system will *always* be buffered by some combination of **inventory**, **capacity** (lower $u$), or **time** (longer lead time).

> [!example] Worked Example 5. Kingman's VUT queue explosion and DBR + TPM relief
> A bottleneck CNC mill has natural cycle time $t_0 = 10.0\text{ min}$ ($c_0^2 = 0.25$), $\text{MTBF} = 180\text{ min}$, and exponential repair times ($c_r^2 = 1.0$) with $m_r = 20.0\text{ min}$. Unpaced batch releases arrive randomly ($c_a^2 = 1.0$) at rate $r_a = 0.081\text{ jobs/min}$.
> (a) Find baseline availability $A$, effective process time $t_e$, effective variability $c_e^2$, utilization $u$, average queue time $\text{CT}_q$, total cycle time $\text{CT}$, and average WIP at the station.
> (b) DBR Rope pacing cuts arrival variability to $c_a^2 = 0.25$, and TPM quick-response maintenance cuts mean repair time to $m_r = 5.0\text{ min}$ ($\text{MTBF}$ unchanged at $180\text{ min}$). Recompute $\text{CT}_q$, $\text{CT}$, and WIP.
>
> **Basis.** Single-server G/G/1 Kingman VUT approximation and Little's Law $\text{WIP} = r_a \cdot \text{CT}$. *(Hopp & Spearman 3e, Ch. 8)*
>
> **Step 1. Baseline effective parameters and queue time**
> $$A_1 = \frac{180}{180 + 20} = 0.9000, \qquad t_{e,1} = \frac{10.0\text{ min}}{0.9000} = 11.111\text{ min}$$
> $$c_{e,1}^2 = 0.25 + (1 + 1.0)(0.90)(0.10)\frac{20.0}{10.0} = 0.25 + 0.36 = 0.6100$$
> $$u_1 = r_a t_{e,1} = (0.081\text{ jobs/min})(11.111\text{ min}) = 0.9000 \quad (90.0\%)$$
> $$\text{CT}_{q,1} = \left(\frac{1.0 + 0.61}{2}\right)\left(\frac{0.90}{1 - 0.90}\right)(11.111\text{ min}) = 0.805 \times 9.0 \times 11.111 = 80.50\text{ min}$$
> $$\text{CT}_1 = 80.50 + 11.11 = 91.61\text{ min}, \qquad \text{WIP}_1 = 0.081 \times 91.61 = 7.42\text{ jobs}$$
>
> **Step 2. Improved parameters after DBR pacing and TPM**
> $$A_2 = \frac{180}{180 + 5} = 0.9730, \qquad t_{e,2} = \frac{10.0}{0.9730} = 10.278\text{ min}$$
> $$c_{e,2}^2 = 0.25 + (2.0)(0.9730)(0.0270)\frac{5.0}{10.0} = 0.25 + 0.0263 = 0.2763$$
> $$u_2 = 0.081 \times 10.278 = 0.8325 \quad (83.25\%)$$
> $$\text{CT}_{q,2} = \left(\frac{0.25 + 0.2763}{2}\right)\left(\frac{0.8325}{1 - 0.8325}\right)(10.278\text{ min}) = 0.2632 \times 4.970 \times 10.278 = 13.44\text{ min}$$
> $$\text{CT}_2 = 13.44 + 10.28 = 23.72\text{ min}, \qquad \text{WIP}_2 = 0.081 \times 23.72 = 1.92\text{ jobs}$$
>
> > [!success] Answer
> > (a) Baseline: $A = 90.0\%$, $t_e = 11.11\text{ min}$, $c_e^2 = 0.61$, $u = 90.0\%$, $\text{CT}_q = \mathbf{80.50\text{ min}}$, $\text{CT} = \mathbf{91.61\text{ min}}$, $\text{WIP} = \mathbf{7.42\text{ jobs}}$.
> > (b) After DBR + TPM: $A = 97.3\%$, $u = 83.25\%$, $\text{CT}_q = \mathbf{13.44\text{ min}}$ (**down 83.3%**), $\text{CT} = \mathbf{23.72\text{ min}}$, $\text{WIP} = \mathbf{1.92\text{ jobs}}$ (**down 74.1%**).

![[lss-toc-05-toc-dbr-vut.webp|600]]
*Figure 5. Left: Drum-Buffer-Rope scheduling loop tying material release to the bottleneck Drum. Right: Kingman's VUT curve showing how cutting variability and relieving utilization from 90% to 83.3% drops normalized queue time from 7.2 to 1.3 in Worked Example 5.*

---

## 4. Kaizen shop-floor systems, standardized work, poka-yoke, and TPM

Even the best VSM or DMAIC solution decays within months if daily habits on the shop floor do not hold the new baseline. **Gemba Kaizen** ("continuous improvement at the real place where value is added") supplies the physical management system that sustains gains and empowers operators to solve problems daily (`Imai 2e`, Ch. 1–2).

### 4.1 Gemba Kaizen, Kaikaku, and standardized work

Masaaki Imai contrasts **Kaizen** (ongoing, low-cost, incremental daily improvements involving everyone) with **Kaikaku** (radical, top-down breakthrough redesign such as installing a new robotic cell). A focused 3-to-5-day cross-functional workshop targeting one cell is a **Kaizen Blitz** (rapid improvement event).

Imai's central rule is that **there can be no Kaizen without a standard**: if every operator assembles a valve differently on every shift, you have no baseline to measure whether a change actually helped (`Imai 2e`, Ch. 4). **Standardized Work** rests on exactly three documented elements:
1. **Takt time:** the customer-driven rhythm.
2. **Work sequence:** the exact order of manual steps an operator performs inside one cycle.
3. **Standard Work-in-Process (SWIP):** the minimum number of pieces required inside machines or fixtures so the operator never waits.

To balance multi-operator cells against takt time, industrial engineers draw a **Yamazumi chart** (Japanese for "stack up"), a stacked bar chart showing each operator's value-added and non-value-added task elements against a horizontal red takt-time line. Rebalancing strips out waste (walking, searching, waiting), shifts task blocks across operators, and computes **line-balance efficiency** exactly as in [[Managing Engineering Operations and Innovation]]:

$$\eta_{\text{LB}} = \frac{\sum t_i}{N \cdot C_{\max}} \times 100\%, \qquad N_{\min} = \left\lceil \frac{\sum t_i}{\text{Takt}} \right\rceil$$

### 4.2 Visual management, 5S, Andon, and A3 problem solving

A well-run Kaizen floor makes abnormalities visible within five seconds from ten feet away (`Imai 2e`, Ch. 5):
- **5S** (*Seiri* Sort, *Seiton* Set in Order, *Seiso* Shine, *Seiketsu* Standardize, *Shitsuke* Sustain) is not cosmetic housekeeping. Cleaning a hydraulic press (*Seiso*) is **inspection**: wiping away oil reveals weeping seals and loose bolts before they cause an unplanned breakdown.
- **Andon** is a visual-audio stop-call system (overhead light stack + pull cord). Green = normal; Yellow = operator requests help within the cycle; Red = line stopped because a defect or fault could not be cleared before the part left the station (enforcing **Jidoka**).
- **Gemba Walks and Kamishibai Boards:** daily structured floor audits where supervisors verify standardized work using double-sided red/green task cards rather than reading spreadsheets in an office.
- **A3 Report:** a single $297 \times 420\text{ mm}$ sheet mapping the PDCA cycle left-to-right (Background, Current Condition, Goal, Root Cause, Countermeasures, Implementation Plan, Follow-up) so every claim fits on one page.

### 4.3 Shingo's Poka-Yoke taxonomy and Zero Quality Control

Statistical sampling inspects defects *after* they are made. Shigeo Shingo's **Zero Quality Control (ZQC)** pairs **source inspection** (checking the operating condition *before* the defect occurs, rather than judgment inspection of finished parts) with **Poka-Yoke** (mistake-proofing devices) that make an error physically impossible or immediately obvious (`Shingo SMED`; `Imai 2e`, Ch. 3).

| Classification Axis | Type | Shop-Floor Engineering Mechanism |
|---|---|---|
| **Regulatory function** | **Control** (shutdown/lockout) | Stops the machine or physically blocks an incorrect part from seating (stronger) |
| **Regulatory function** | **Warning** (buzzer/light) | Alerts the operator to an error without halting the cycle (used when hard shutdown is unsafe) |
| **Setting method** | **Contact** | Physical pin, asymmetrical keyway, or limit switch detects wrong shape or orientation |
| **Setting method** | **Fixed-value (counting)** | Preset torque-wrench counter or kitted parts tray ensures all $N$ bolts or parts are used |
| **Setting method** | **Motion-step (sequencing)** | Light curtains or PLC sequence interlocks verify every step occurs in exact order |

### 4.4 Total Productive Maintenance (TPM) and Nakajima's Six Big Losses

In [[Managing Engineering Operations and Innovation]], **OEE** was introduced as $\text{OEE} = A \times P \times Q$. Seiichi Nakajima developed **Total Productive Maintenance (TPM)** at Nippondenso around **eight pillars** (Autonomous Maintenance / *Jishu Hozen*, Planned Maintenance, Focused Improvement, Quality Maintenance, Early Equipment Management, Training and Education, Safety/Health/Environment, and Office TPM) built on a 5S foundation (`Nakajima TPM`, Ch. 2–3).

TPM ties OEE directly to **Nakajima's Six Big Losses**, which account for every minute between Planned Production Time and Fully Productive Time:

1. **Availability Losses** ($A = \text{Operating Time} / \text{Planned Time}$):
   - *Loss 1: Equipment failure (unplanned breakdowns)*
   - *Loss 2: Setup and adjustments (changeovers, die swaps)*
2. **Performance Losses** ($P = (\text{Ideal Cycle Time} \times \text{Total Units}) / \text{Operating Time}$):
   - *Loss 3: Idling and minor stoppages (jams, sensor resets under 5 min)*
   - *Loss 4: Reduced speed (running slower than design rate due to wear or vibration)*
3. **Quality Losses** ($Q = \text{Good Units} / \text{Total Units}$):
   - *Loss 5: Process defects and rework during steady production*
   - *Loss 6: Reduced yield / startup losses (scrap during machine warm-up after changeover)*

Notice the shortcut identity: because $\text{Operating Time}$ and $\text{Total Units}$ cancel when multiplying $A \times P \times Q$, OEE equals the ratio of **Fully Productive Time** to **Planned Production Time**:

$$\text{OEE} = A \times P \times Q = \frac{\text{Ideal Cycle Time} \times \text{Good Units}}{\text{Planned Production Time}}$$

> [!tip] Quick fact
> - **World-class OEE benchmark** (Nakajima's rule of thumb): $A \ge 90\%$, $P \ge 95\%$, $Q \ge 99\%$, giving $\text{OEE} \ge 0.90 \times 0.95 \times 0.99 = 84.6\% \approx 85\%$.[^oee-benchmark]
> - **Always report $A$, $P$, and $Q$ alongside OEE:** two machines can both have $\text{OEE} = 70\%$, yet one needs SMED (low $A$) while the other needs Six Sigma or Poka-Yoke (low $Q$).

> [!example] Worked Example 6. Yamazumi line rebalancing and OEE Six Big Losses waterfall
> (a) A pump-assembly cell operates to a Takt Time of $60\text{ s}$ over a $450\text{ min}$ shift (target 450 pumps/shift). Four operators have current cycle times of $42\text{ s}$, $68\text{ s}$, $54\text{ s}$, and $34\text{ s}$. A 5S and point-of-use Kaizen removes $24\text{ s}$ of walking and part-searching waste, and the remaining work is rebalanced across three operators at $59\text{ s}$, $58\text{ s}$, and $57\text{ s}$. Compute line-balance efficiency and maximum shift output before and after Kaizen.
> (b) A packaging press has Planned Production Time $= 480\text{ min}$ and Ideal Cycle Time $= 0.50\text{ min/unit}$. During the shift it logs 36 min of breakdowns, 24 min of changeovers, 714 total units produced (with 38 min of minor stops and 25 min of reduced-speed loss), 22 process defects, and 12 startup scrap units. Compute $A$, $P$, $Q$, and OEE, and verify via Fully Productive Time.
>
> **Basis.** Line-balance efficiency $\eta_{\text{LB}} = \sum t_i / (N \cdot C_{\max})$; Nakajima Six Big Losses OEE decomposition. *(Imai 2e, Ch. 4; Nakajima TPM, Ch. 2)*
>
> **Step 1. Yamazumi balance before and after Kaizen**
> $$\sum t_{\text{before}} = 42 + 68 + 54 + 34 = 198\text{ s}, \qquad C_{\max,\text{before}} = 68\text{ s} > 60\text{ s (misses takt)}$$
> $$\eta_{\text{LB,before}} = \frac{198}{4 \times 68} \times 100\% = 72.8\%, \qquad \text{Output}_{\text{before}} = \frac{450 \times 60}{68} = 397.1\text{ pumps/shift}$$
> $$\sum t_{\text{after}} = 198 - 24 = 174\text{ s}, \qquad N_{\min} = \left\lceil \frac{174}{60} \right\rceil = 3\text{ operators}$$
> $$\eta_{\text{LB,after}} = \frac{174}{3 \times 59} \times 100\% = 98.3\%, \qquad \text{Output}_{\text{after}} = \frac{450 \times 60}{59} = 457.6\text{ pumps/shift}$$
>
> **Step 2. OEE Six Big Losses time waterfall**
> $$\text{Operating Time} = 480 - (36 + 24) = 420\text{ min} \implies A = \frac{420}{480} = 87.50\%$$
> $$\text{Net Operating Time} = 714 \times 0.50 = 357\text{ min} \quad (\text{loss} = 420 - 357 = 63 = 38 + 25\text{ min})$$
> $$P = \frac{357}{420} = 85.00\%$$
> $$\text{Good Units} = 714 - (22 + 12) = 680\text{ units} \implies Q = \frac{680}{714} = 95.24\%$$
> $$\text{OEE} = 0.8750 \times 0.8500 \times 0.9524 = 0.7083 \text{ (or } 70.83\%)$$
> $$\text{Check: } \text{Fully Productive Time} = 680 \times 0.50 = 340\text{ min}, \qquad \frac{340}{480} = 70.83\%$$
>
> > [!success] Answer
> > (a) Kaizen lifts line-balance efficiency from **72.8% to 98.3%**, raises capacity from **397 to 457 pumps/shift** (meeting the 450/shift takt), and frees **1 operator** for other value-added work.
> > (b) $A = \mathbf{87.50\%}$, $P = \mathbf{85.00\%}$, $Q = \mathbf{95.24\%}$, $\text{OEE} = \mathbf{70.83\%}$ (340 valuable minutes out of 480 planned; Performance loss of 63 min is the largest single gap).

![[lss-toc-06-yamazumi-oee.webp|600]]
*Figure 6. Left: Yamazumi operator balance chart before and after 5S waste removal in Worked Example 6a. Right: OEE Six Big Losses shift-time waterfall for Worked Example 6b.*

---

## 5. Integrating TOC, Lean, Six Sigma, and Kaizen on the shop floor

In practice, factories waste years debating which acronym is "best." Each system targets a different physical failure mode, and each has a predictable blind spot when deployed alone (`George LSS`, Ch. 1; `TOC Handbook`, Ch. 1).

| System | Primary Target | Governing Metric | Core Method | Blind Spot When Used Alone |
|---|---|---|---|---|
| **Theory of Constraints (TOC)** | System bottleneck & global flow | Throughput ($T$), $T/c_i$, Net Profit | Five Focusing Steps, DBR | Does not prescribe statistical tools to fix chronic process variation |
| **Lean Production** | Non-value-added waste & wait time | Lead time, WIP, PCE, Takt | VSM, Pull/Kanban, SMED, Heijunka | Cutting WIP before cutting variability starves the line and drops throughput |
| **Six Sigma** | Process variation & defects | DPMO, $C_{pk}/P_{pk}$, RTY, $\sigma$ | DMAIC, MSA, DOE, SPC | Optimizing a non-bottleneck yields zero plant-level sales gain |
| **Kaizen / TPM** | Daily floor stability & equipment losses | OEE, MTBF, Standardized Work | 5S, Yamazumi, Poka-Yoke, A3 | Local daily fixes can drift without a constraint priority or statistical root cause |

### 5.1 The TLS deployment sequence

The modern industrial synthesis (**TLS: TOC + Lean + Six Sigma**, sustained by Kaizen/TPM) resolves these blind spots by assigning each methodology a specific job in order:
1. **TOC first (Where to focus):** use the Five Focusing Steps to pinpoint the system constraint so improvement money and engineering hours hit the one station that directly moves Net Profit.
2. **Lean and Kaizen second (Exploit and flow):** apply SMED, 5S, Yamazumi, and TPM Autonomous Maintenance at the constraint to recover lost hours, then install DBR or kanban pull to slash WIP and lead time across the non-constraints.
3. **Six Sigma third (Eliminate variation):** run DMAIC, MSA, and DOE on the constraint's chronic defect modes and process variability ($c_e^2$) so every minute on the constraint yields sellable product.

> [!example] Worked Example 7. Integrated TLS constraint upgrade (financial ROI in PHP)
> A sheet-metal stamping press is the sole plant constraint, scheduled for $2{,}400\text{ min/week}$ over 50 operating weeks/year. At baseline, unplanned breakdowns consume $250\text{ min/week}$ and die changeovers consume $350\text{ min/week}$. While running, the press stamps $2.0\text{ parts/min}$ at $90\%$ first-pass yield (10% scrap). Each good part generates unit Throughput $T_u = \text{PHP } 120$. Plant Operating Expense is $OE = \text{PHP } 310{,}000/\text{week}$ and total plant Investment is $I = \text{PHP } 4{,}000{,}000$.
>
> A coordinated TLS program (total one-time project cost $\text{PHP } 120{,}000$, zero added recurring $OE$) executes three improvements sequentially on the constraint press:
> 1. **Lean SMED:** cuts weekly die changeovers by $200\text{ min}$ (from 350 to $150\text{ min/week}$).
> 2. **Six Sigma DMAIC + Poka-Yoke:** raises press yield from $90\%$ to $98\%$.
> 3. **Kaizen TPM:** cuts unplanned breakdowns by $150\text{ min}$ (from 250 to $100\text{ min/week}$).
>
> Assuming market demand absorbs all added good parts, find the weekly Net Profit gain from each step, total final weekly Net Profit, simple payback period, and annual ROI before and after TLS.
>
> **Basis.** Constraint press limits total plant sales; $OE$ unchanged; 50 weeks/year. *(TOC Handbook, Ch. 17; George LSS, Ch. 1)*
>
> **Step 1. Baseline operating time, throughput, and Net Profit**
> $$\text{Op}_{\text{base}} = 2{,}400 - 250 - 350 = 1{,}800\text{ min/week}$$
> $$\text{Good}_{\text{base}} = 1{,}800\text{ min} \times 2.0\text{ parts/min} \times 0.90 = 3{,}240\text{ parts/week}$$
> $$T_{\text{base}} = 3{,}240 \times \text{PHP } 120 = \text{PHP } 388{,}800/\text{week}$$
> $$\text{NP}_{\text{base}} = 388{,}800 - 310{,}000 = \text{PHP } 78{,}800/\text{week}$$
> $$\text{ROI}_{\text{base}} = \frac{78{,}800 \times 50}{4{,}000{,}000} \times 100\% = 98.5\%/\text{year}$$
>
> **Step 2. Sequential TLS gains**
> - **After Step 1 (Lean SMED, $+200\text{ min} \to 2{,}000\text{ min}$):**
> $$\text{Good}_1 = 2{,}000 \times 2.0 \times 0.90 = 3{,}600\text{ parts/week} \quad (+360\text{ parts})$$
> $$\Delta\text{NP}_1 = 360 \times 120 = +\text{PHP } 43{,}200/\text{week}$$
> - **After Step 2 (Six Sigma DMAIC, $90\% \to 98\%$ on 4,000 parts):**
> $$\text{Good}_2 = 2{,}000 \times 2.0 \times 0.98 = 3{,}920\text{ parts/week} \quad (+320\text{ parts})$$
> $$\Delta\text{NP}_2 = 320 \times 120 = +\text{PHP } 38{,}400/\text{week}$$
> - **After Step 3 (Kaizen TPM, $+150\text{ min} \to 2{,}150\text{ min}$ at 98% yield):**
> $$\text{Good}_3 = 2{,}150 \times 2.0 \times 0.98 = 4{,}214\text{ parts/week} \quad (+294\text{ parts})$$
> $$\Delta\text{NP}_3 = 294 \times 120 = +\text{PHP } 35{,}280/\text{week}$$
>
> **Step 3. Final Net Profit, payback, and ROI**
> $$\text{NP}_{\text{final}} = 78{,}800 + 43{,}200 + 38{,}400 + 35{,}280 = \text{PHP } 195{,}680/\text{week} \quad (+\text{PHP } 116{,}880/\text{week})$$
> $$\text{Payback} = \frac{\text{PHP } 120{,}000}{\text{PHP } 116{,}880/\text{week}} = 1.03\text{ weeks}$$
> $$\text{ROI}_{\text{final}} = \frac{195{,}680 \times 50}{4{,}000{,}000 + 120{,}000} \times 100\% = 237.5\%/\text{year}$$
>
> > [!success] Answer
> > Weekly Net Profit climbs from **PHP 78,800** to **PHP 195,680** (+PHP 43,200 from SMED, +PHP 38,400 from Six Sigma, +PHP 35,280 from TPM), so the PHP 120,000 investment pays back in **1.03 weeks** and raising annual ROI from **98.5% to 237.5%**.

![[lss-toc-07-tls-waterfall.webp|580]]
*Figure 7. Weekly Net Profit waterfall for the integrated TLS constraint improvement in Worked Example 7.*

---

## 6. Self-checks

> [!question]- 1. Why does Little's Law forbid cutting production lead time solely by telling workers to "work faster" while keeping WIP piles unchanged?
> > [!success]- Answer
> > Little's Law states $\text{CT} = \text{WIP}/\text{TH}$. In a demand-constrained shop, throughput $\text{TH}$ is capped by customer demand (or by the bottleneck). Unless physical $\text{WIP}$ is capped via pull supermarkets or a DBR Rope, faster non-bottleneck stations simply push parts into queues sooner, so $\text{WIP}$ and total lead time stay unchanged.

> [!question]- 2. A Gage R&R report shows $\%\text{Contribution} = 6.2\%$ and $\%\text{SV} = 24.9\%$. A junior engineer says the gage passes because $6.2\% < 10\%$. What is the error?
> > [!success]- Answer
> > The engineer applied the **standard-deviation threshold** ($10\%$) to a **variance-ratio metric** ($\%\text{Contribution}$). Because $\%\text{Contribution} = (\%\text{SV})^2$, the matching AIAG limits for $\%\text{Contribution}$ are **$1\%$ and $9\%$**, not $10\%$ and $30\%$. Both $6.2\%$ contribution and $24.9\%$ study variation place the gage in the **conditional (marginal)** band.

> [!question]- 3. A CNC lathe has $C_{pk} = 1.80$ and $P_{pk} = 1.15$. Should the plant buy a more precise lathe or investigate shift-to-shift setup and tool-wear drift?
> > [!success]- Answer
> > Investigate setup and drift. $C_{pk} = 1.80$ proves the lathe's short-term, within-subgroup precision is already well above 1.67. The drop to $P_{pk} = 1.15$ comes from between-subgroup mean shifts (tool wear, thermal warm-up, or inconsistent setup offsets), which SPC, SMED presetting, and standardized work fix without buying a new machine.

> [!question]- 4. Under Theory of Constraints, why can a product with a lower unit margin (PHP 1,100) be prioritized ahead of a product with a higher unit margin (PHP 2,000)?
> > [!success]- Answer
> > Profit per week is governed by how fast the **constraint** generates Throughput, not by profit per piece. If the PHP 1,100 product takes 6 constraint minutes ($\text{PHP } 183.33/\text{min}$) while the PHP 2,000 product takes 20 constraint minutes ($\text{PHP } 100.00/\text{min}$), every hour on the constraint earns 83% more cash making the lower-margin product.

> [!question]- 5. Two identical machines both have Availability $A = 90\%$: Machine A fails once every 900 min for 100 min; Machine B fails once every 90 min for 10 min. Which machine causes a larger queue ahead of it according to Factory Physics?
> > [!success]- Answer
> > **Machine A.** In $c_e^2 = c_0^2 + (1 + c_r^2) A(1-A)(m_r/t_0)$, effective variability scales linearly with mean repair time $m_r$. Machine A's 100-min repair time inflates $c_e^2$ ten times more than Machine B's 10-min stop at the same 90% availability, and produces a much longer Kingman VUT queue.

> [!question]- 6. What is the difference between a **Control** Poka-Yoke and a **Warning** Poka-Yoke, and why does Shingo prefer source inspection over judgment inspection?
> > [!success]- Answer
> > A **Control** Poka-Yoke physically stops the machine or prevents assembly when an error occurs, whereas a **Warning** Poka-Yoke only sounds an alarm or flashes a light (relying on the operator to respond). Source inspection checks the condition *before* a defect is created so scrap never occurs, while judgment inspection only sorts defective parts after resources are already wasted.

> [!question]- 7. A stamping press has $\text{OEE} = 72\%$ ($A = 80\%$, $P = 95\%$, $Q = 94.7\%$). Which improvement tool (SMED/TPM, Six Sigma, or line balancing) should be deployed first?
> > [!success]- Answer
> > **SMED and TPM** (Availability losses). Performance ($95\%$) is already at world-class level and Quality ($94.7\%$) is moderate, whereas Availability ($80\%$) loses 20% of planned shift time to breakdowns and die changeovers.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. VSM lead time, Little's Law, and PCE
- **Spot it:** Inventory counts between stations, daily demand $D$, available shift time, and processing times per station.
- **3-Minute Steps:**
  1. Convert available shift time to seconds (subtract planned breaks) and compute $\text{Takt} = \text{Avail}/D$.
  2. Sum all inventory piles to get total $\text{WIP}$; compute wait time $= \text{WIP}/D$ (in days) via Little's Law.
  3. Sum value-added station cycle times $\text{VA}$; convert wait days to seconds and compute $\text{PLT} = \text{Wait} + \text{VA}$.
  4. Compute $\text{PCE} = (\text{VA}/\text{PLT}) \times 100\%$.
- **Traps and conventions:** Never include planned lunch/breaks in available shift time; keep VA and PLT in the same time unit (seconds or minutes) before dividing.
- **Sanity check:** Batch-shop PCE is usually well below 5%; if you get $> 50\%$ on a shop with days of WIP, you forgot to convert days to seconds.

### Pattern 2. Gage R&R ($\%\text{SV}$, $\%\text{Tol}$, $\text{ndc}$)
- **Spot it:** Given $\sigma_{\text{repeat}}$, $\sigma_{\text{reprod}}$, $\sigma_{\text{part}}$ (or their variances) and tolerance $\text{USL} - \text{LSL}$.
- **3-Minute Steps:**
  1. Add **variances** (never standard deviations): $\sigma_{\text{GRR}}^2 = \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2$, and $\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2$.
  2. Take square roots to get $\sigma_{\text{GRR}}$ and $\sigma_{\text{total}}$.
  3. Compute $\%\text{SV} = (\sigma_{\text{GRR}}/\sigma_{\text{total}})\times 100\%$, $\%\text{Tol} = [6\sigma_{\text{GRR}}/(\text{USL}-\text{LSL})]\times 100\%$, and $\text{ndc} = \lfloor 1.41\,\sigma_{\text{part}}/\sigma_{\text{GRR}} \rfloor$.
  4. Judge against AIAG 4th ed. bands ($<10\%$ pass, $10\text{--}30\%$ conditional, $>30\%$ fail; $\text{ndc} \ge 5$).
- **Traps and conventions:** Do not add $\sigma_{\text{repeat}} + \sigma_{\text{reprod}}$ linearly; always truncate $\text{ndc}$ down (never round up); do not compare $\%\text{Contribution}$ against the 10%/30% bands.
- **Sanity check:** $\%\text{Contribution}$ must equal $(\%\text{SV}/100)^2 \times 100\%$.

### Pattern 3. $2^2$ Factorial effects and Taguchi expected loss
- **Spot it:** Four corner means ($\bar{y}_{--}, \bar{y}_{+-}, \bar{y}_{-+}, \bar{y}_{++}$) or a target $m$, tolerance $\Delta$, scrap cost $A_0$, mean $\mu$, and $\sigma$.
- **3-Minute Steps:**
  1. For $2^2$ DOE: average the two High-minus-Low differences for $E_A$ and $E_B$; take half the difference of slopes for $E_{AB}$.
  2. For Taguchi loss: compute $k = A_0 / \Delta^2$ (use half-tolerance $\Delta$ rather than full width $2\Delta$).
  3. Compute $E[L] = k[\sigma^2 + (\mu - m)^2]$ before and after; multiply $\Delta E[L]$ by annual volume.
- **Traps and conventions:** Using full tolerance ($\text{USL} - \text{LSL}$) instead of half-tolerance $\Delta$ makes $k$ too small by a factor of 4.
- **Sanity check:** If $\mu = m$ and $\sigma = \Delta$, then $E[L]$ must equal $A_0$.

### Pattern 4. TOC product-mix optimization
- **Spot it:** Multiple products, weekly demand, selling price, raw material cost (TVC), workstation routing times, and weekly hours available.
- **3-Minute Steps:**
  1. Multiply demand by routing time at every station to find total load; the station exceeding available minutes is the **constraint**.
  2. Compute unit Throughput $T_i = \text{Price}_i - \text{TVC}_i$ and rank descending by $T_i / c_i$ (Throughput per constraint minute).
  3. Allocate constraint minutes down the ranked list up to each product's demand; truncate the last product to whole units.
  4. Sum $\sum q_i T_i$ and subtract fixed $OE$ to get Net Profit.
- **Traps and conventions:** Never subtract fixed labor or overhead from $T_i$ (they belong in $OE$); never rank by unit margin $T_i$ when a constraint exists.
- **Sanity check:** Total constraint minutes consumed must be $\le$ available minutes, and TOC Net Profit must be $\ge$ traditional margin-mix Net Profit.

### Pattern 5. Kingman's VUT equation and breakdown variability
- **Spot it:** Natural time $t_0$, $c_0^2$, MTBF, MTTR ($m_r$), $c_r^2$, arrival rate $r_a$, and arrival variability $c_a^2$.
- **3-Minute Steps:**
  1. Compute $A = \text{MTBF}/(\text{MTBF}+m_r)$ and $t_e = t_0/A$.
  2. Compute $c_e^2 = c_0^2 + (1 + c_r^2)A(1-A)(m_r/t_0)$.
  3. Compute utilization $u = r_a t_e$ (verify $u < 1$).
  4. Plug into $\text{CT}_q = \frac{c_a^2 + c_e^2}{2}\cdot\frac{u}{1-u}\cdot t_e$, then $\text{CT} = \text{CT}_q + t_e$ and $\text{WIP} = r_a \cdot \text{CT}$.
- **Traps and conventions:** Use $t_e$ (not $t_0$) in both $u = r_a t_e$ and the final multiplier of VUT; keep $r_a$ and $t_e$ in reciprocal units (e.g., jobs/min and min/job).
- **Sanity check:** At $u = 0.90$, $u/(1-u) = 9$, so $\text{CT}_q$ is typically several multiples of $t_e$.

### Pattern 6. OEE Six Big Losses and Yamazumi balance
- **Spot it:** Shift planned time, breakdowns, changeovers, ideal cycle time, total units, and defect/startup scrap counts; or operator cycle times vs. takt.
- **3-Minute Steps:**
  1. $\text{Op Time} = \text{Planned} - \text{Downtime} \implies A = \text{Op Time}/\text{Planned}$.
  2. $\text{Net Op Time} = \text{Total Units} \times \text{ICT} \implies P = \text{Net Op Time}/\text{Op Time}$.
  3. $\text{Good Units} = \text{Total} - \text{Defects} \implies Q = \text{Good}/\text{Total}$.
  4. Multiply $\text{OEE} = A \times P \times Q$, and cross-check with $(\text{Good} \times \text{ICT})/\text{Planned}$.
- **Traps and conventions:** Planned breaks and scheduled maintenance are excluded from Planned Production Time; unplanned breakdowns and changeovers are subtracted *inside* Availability.
- **Sanity check:** $A$, $P$, and $Q$ must each be $\le 100\%$, and $\text{OEE}$ must be smaller than the lowest of the three factors.

---

## Appendix A. Formula sheet

| Group | Relation | Symbols and Units |
|---|---|---|
| **Lean / VSM** | $\text{Takt} = \dfrac{T_{\text{avail}}}{D}$ | $T_{\text{avail}}$: net available time (s, min); $D$: customer demand (units) |
| **Little's Law** | $\text{WIP} = \text{TH} \times \text{CT}$ | $\text{WIP}$: work-in-process (units); $\text{TH}$: throughput (units/time); $\text{CT}$: lead time |
| **VSM Efficiency** | $\text{PCE} = \dfrac{\text{VA}}{\text{PLT}} \times 100\%$ | $\text{VA}$: value-added time; $\text{PLT}$: total production lead time (same units) |
| **Gage R&R** | $\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2$ | Variances in $(\text{unit})^2$; $\sigma_{\text{GRR}} = \sqrt{\sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}$ |
| **MSA Metrics** | $\%\text{SV} = \dfrac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}}\times 100\%$, $\quad \%\text{Tol} = \dfrac{6\sigma_{\text{GRR}}}{\text{USL}-\text{LSL}}\times 100\%$ | AIAG 4th ed. ($<10\%$ pass, $10\text{--}30\%$ conditional, $>30\%$ fail) |
| **MSA Resolution** | $\text{ndc} = \left\lfloor 1.41\,\dfrac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor$ | Integer $\ge 5$ required for SPC |
| **Long-Term Capability** | $P_p = \dfrac{\text{USL}-\text{LSL}}{6\sigma_{\text{LT}}}$, $\quad P_{pk} = \min\!\left(\dfrac{\text{USL}-\mu}{3\sigma_{\text{LT}}}, \dfrac{\mu-\text{LSL}}{3\sigma_{\text{LT}}}\right)$ | $\sigma_{\text{LT}}$: overall sample standard deviation |
| **Hidden Factory** | $\text{RTY} = \prod y_i = e^{-\text{DPU}}$, $\quad \text{DPU} = -\ln(\text{RTY})$ | $y_i$: stage first-pass yield; $\text{DPU}$: defects per unit |
| **$2^2$ Factorial** | $E_A = \frac{1}{2}[(\bar{y}_{+-}-\bar{y}_{--})+(\bar{y}_{++}-\bar{y}_{-+})]$, $E_{AB} = \frac{1}{2}[(\bar{y}_{++}-\bar{y}_{+-})-(\bar{y}_{-+}-\bar{y}_{--})]$ | Main effects and interaction contrast |
| **Taguchi Expected Loss** | $k = \dfrac{A_0}{\Delta^2}$, $\quad E[L] = k\left[\sigma^2 + (\mu - m)^2\right]$ | $A_0$: cost at limit (PHP); $\Delta$: half-tolerance; $m$: target |
| **Throughput Accounting** | $T = \text{Price} - \text{TVC}$, $\quad \text{NP} = T - OE$, $\quad \text{ROI} = \dfrac{T - OE}{I}$ | $T, OE, \text{NP}$: PHP/period; $I$: investment (PHP); rank by $T/c_i$ |
| **Breakdown Variability** | $A = \dfrac{\text{MTBF}}{\text{MTBF}+m_r}$, $\quad t_e = \dfrac{t_0}{A}$, $\quad c_e^2 = c_0^2 + (1+c_r^2)A(1-A)\dfrac{m_r}{t_0}$ | $t_0$: natural cycle time; $m_r = \text{MTTR}$; $c^2$: squared CV |
| **Kingman's VUT** | $\text{CT}_q \approx \left(\dfrac{c_a^2+c_e^2}{2}\right)\left(\dfrac{u}{1-u}\right)t_e$, $\quad \text{CT} = \text{CT}_q + t_e$ | $u = r_a t_e < 1$; $c_a^2$: arrival squared CV |
| **Yamazumi / Line Balance** | $\eta_{\text{LB}} = \dfrac{\sum t_i}{N \cdot C_{\max}}\times 100\%$, $\quad N_{\min} = \left\lceil \dfrac{\sum t_i}{\text{Takt}} \right\rceil$ | $N$: operators; $C_{\max}$: bottleneck operator cycle time |
| **OEE (Six Big Losses)** | $\text{OEE} = A \times P \times Q = \dfrac{\text{ICT} \times \text{Good Units}}{\text{Planned Time}}$ | $\text{ICT}$: ideal cycle time; benchmark $\ge 85\%$ |

---

## Appendix B. Board traps

1. **Adding standard deviations in Gage R&R:** $\sigma_{\text{GRR}} \neq \sigma_{\text{repeat}} + \sigma_{\text{reprod}}$. Always sum variances first, then take the square root.
2. **Mixing $\%\text{Contribution}$ and $\%\text{SV}$ thresholds:** AIAG's 10% and 30% bands apply to standard-deviation ratios ($\%\text{SV}$ and $\%\text{Tol}$). The matching variance-ratio bands ($\%\text{Contribution}$) are 1% and 9%.
3. **Rounding $\text{ndc}$ up:** $\text{ndc} = 4.9$ truncates to **4** (fail), never 5.
4. **Using full tolerance instead of half-tolerance in Taguchi $k$:** for $25.00 \pm 0.05\text{ mm}$, $\Delta = 0.05\text{ mm}$, not $0.10\text{ mm}$.
5. **Confusing $C_{pk}$ with $P_{pk}$:** $C_{pk}$ uses within-subgroup $\sigma_{\text{ST}}$; $P_{pk}$ uses overall $\sigma_{\text{LT}}$. Never claim a process is capable over the long term based on $C_{pk}$ alone.
6. **Ranking TOC product mix by unit margin instead of $T/c_i$:** a high-margin part that hogs the bottleneck reduces weekly plant Net Profit.
7. **Deducting direct labor from Throughput $T$:** in Throughput Accounting, direct labor belongs in fixed Operating Expense $OE$ rather than Totally Variable Cost (TVC).
8. **Optimizing a non-bottleneck station:** cutting cycle time or setup time on a non-constraint creates idle time instead of extra plant sales.
9. **Using natural time $t_0$ instead of effective time $t_e$ in Kingman's VUT:** breakdowns both increase $t_e = t_0/A$ (raising utilization $u$) and inflate $c_e^2$.
10. **Assuming equal availability means equal queue time:** long, rare breakdowns inflate $c_e^2$ far more than short, frequent stops at the same availability $A$.
11. **Measuring SMED as wrench time only:** SMED runs from the last good part of Lot A to the first good part of Lot B, including trial adjustments and first-article approval.
12. **Subtracting planned breaks inside OEE Availability:** scheduled breaks and no-order periods are excluded *before* Planned Production Time; only unplanned breakdowns and changeovers reduce Availability.

---

## Appendix C. Source index

### Reference texts and standards

| Reference | Chapters / Pages Used | Pack Sections |
|---|---|---|
| Hopp & Spearman, *Factory Physics*, 3rd ed. (Waveland Press, 2008) | Ch. 7 (p. 232, Little's Law), Ch. 8 (pp. 266–275, effective variability, Kingman's VUT), Ch. 9–10 (pull, DBR) | Sections 1.2, 3.3, Worked Examples 1, 5 |
| Rother & Shook, *Learning to See* (Lean Enterprise Institute, 1999) | Parts I–IV (current-state VSM, PCE, pacemaker, supermarket pull, heijunka) | Sections 1.1, 1.2, Worked Example 1 |
| Shingo, *A Revolution in Manufacturing: The SMED System* (Productivity Press, 1985) | Ch. 1–4 (pp. 25–35, internal/external setup stages, Poka-Yoke ZQC) | Sections 1.3, 4.3, Worked Example 1 |
| Montgomery, *Introduction to Statistical Quality Control*, 8th ed. (Wiley, 2020) | Ch. 1 (DMAIC), Ch. 8 ($C_{pk}$, $P_{pk}$, Gage R&R), Ch. 13 ($2^k$ DOE, Taguchi loss) | Sections 2.1–2.4, Worked Examples 2, 3 |
| AIAG, *Measurement Systems Analysis (MSA) Reference Manual*, 4th ed. (2010) | Ch. III, p. 78 ($6\sigma$ multiplier, 10%/30% bands, $\text{ndc} \ge 5$) | Section 2.2, Worked Example 2 |
| George, *Lean Six Sigma* (McGraw-Hill, 2002) | Ch. 1–5 (Lean + Six Sigma integration, PCE, RTY, hidden factory) | Sections 1.2, 2.1, 2.3, 5.1 |
| Goldratt & Cox, *The Goal*, 3rd rev. ed. (North River Press, 2004); Cox & Schleier, *TOC Handbook* (McGraw-Hill, 2010) | *The Goal* Ch. 19, 36; *TOC Handbook* Ch. 1 (5FS), Ch. 7 (DBR), Ch. 17 (Throughput Accounting) | Sections 3.1–3.3, 5.1, Worked Examples 4, 7 |
| Imai, *Gemba Kaizen*, 2nd ed. (McGraw-Hill, 2012) | Ch. 1–5 (Gemba, 3Ms, standardized work, 5S, visual management, A3) | Sections 1.1, 4.1–4.3, Worked Example 6 |
| Nakajima, *Introduction to TPM* (Productivity Press, 1988) | Ch. 2–3 (OEE, Six Big Losses, eight TPM pillars) | Section 4.4, Worked Example 6 |

### Figure inventory

| Figure | File (`Images/`) | Section | Description and Data Basis |
|---|---|---|---|
| Figure 1 | `lss-toc-01-vsm-flow.webp` | Section 1.3 | Current vs. future VSM wait-time and VA profile from Worked Example 1 |
| Figure 2 | `lss-toc-02-smed-changeover.webp` | Section 1.3 | Four-stage SMED internal vs. external setup compression (72 min to 9 min) from Worked Example 1 |
| Figure 3 | `lss-toc-03-gage-rr-capability.webp` | Section 2.3 | AIAG Gage R&R decision bands and $C_{pk}$ vs. $P_{pk}$ normal curves from Worked Example 2 |
| Figure 4 | `lss-toc-04-doe-interaction.webp` | Section 2.4 | $2^2$ CNC surface-roughness interaction plot and Taguchi quadratic loss curve from Worked Example 3 |
| Figure 5 | `lss-toc-05-toc-dbr-vut.webp` | Section 3.3 | Drum-Buffer-Rope loop schematic and Kingman VUT curves from Worked Example 5 |
| Figure 6 | `lss-toc-06-yamazumi-oee.webp` | Section 4.4 | Yamazumi operator balance chart and OEE Six Big Losses waterfall from Worked Example 6 |
| Figure 7 | `lss-toc-07-tls-waterfall.webp` | Section 5.1 | Integrated TLS weekly Net Profit waterfall in PHP from Worked Example 7 |

[^aiag-multiplier]: AIAG MSA 3rd edition used a $5.15\sigma$ multiplier (99% interval) in $\%\text{Tol}$; the 4th edition (2010) standardized on $6\sigma$ (99.73% interval) to match process capability indices $C_p$ and $P_p$. Older shop templates using $5.15$ understate $\%\text{Tol}$ by about 14%.
[^vut-scope]: Kingman's VUT formula is exact for an $M/M/1$ queue ($c_a^2 = c_e^2 = 1$) and is an analytical heavy-traffic approximation for general $G/G/1$ stations; it assumes infinite buffer capacity and does not capture upstream blocking in tightly coupled lines.
[^oee-benchmark]: Nakajima's 85% OEE benchmark ($0.90 \times 0.95 \times 0.99$) is an empirical target from high-volume discrete automotive plants; high-mix job shops with frequent changeovers often target 65% to 75% while tracking $A$, $P$, and $Q$ separately.
