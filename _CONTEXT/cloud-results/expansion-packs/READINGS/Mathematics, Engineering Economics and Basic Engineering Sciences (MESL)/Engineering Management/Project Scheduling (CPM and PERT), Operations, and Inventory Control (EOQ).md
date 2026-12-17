---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
subtopic:
  - Network Scheduling
  - Project Cost & Risk Control
  - Production & Operations Management
  - Inventory Control
needs:
  - "[[Controlling and Project Management]]"
  - "[[Probability & statistics]]"
concepts:
  - Activity-on-node (AON) and activity-on-arrow (AOA) network logic
  - Forward pass, backward pass, total float, free float, interfering float, independent float
  - PERT beta distribution, expected time, critical-path variance, merge-event bias
  - Normal probability of project completion and confidence deadlines
  - Time-cost trade-off (crashing), cost slope, dual-critical-path compression
  - Resource smoothing and resource leveling
  - Partial and multifactor productivity, design vs effective capacity, utilization, efficiency
  - Cost-volume break-even analysis and center-of-gravity location
  - Assembly-line balancing, cycle time, balance delay, Johnson's rule, Little's law
  - Classical EOQ, sensitivity ratio, EPQ production lot size, all-units quantity discounts
  - Stochastic reorder point, safety stock, cycle service level, newsvendor critical ratio
  - ABC and VED classification, MRP bill-of-materials explosion, Kanban container sizing
sources:
  - "Heizer & Render, Operations Management, chapters on project management, productivity, capacity, location, layout, scheduling, inventory management, MRP, and JIT (cited by chapter)"
  - "Stevenson, Operations Management, chapters on project management, inventory management, and scheduling (cited by chapter)"
  - "Morse & Babcock, Managing Engineering and Technology, chapters on project planning, operations, and quantitative tools (cited by chapter)"
  - "Project Management Institute, PMBOK Guide, schedule and resource management (cited by knowledge area)"
  - "Prerequisite vault packs: Controlling and Project Management; Probability & statistics; Managing Engineering Operations and Innovation"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - engineering-management
  - mesl
  - cpm-pert
  - operations-management
  - eoq-inventory
---

# Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)

> [!abstract] Overview
> - **Section 1 (CPM Network Logic):** Activity-on-node and activity-on-arrow precedence rules, forward and backward passes, and the four float definitions ($TF$, $FF$, $INTF$, $IF$), worked through a 9-activity plant overhaul network.
> - **Section 2 (PERT and Completion Risk):** Beta-distribution time estimates, variance addition along the critical path, normal $Z$-score probability of meeting a deadline, and merge-event bias on parallel paths.
> - **Section 3 (Crashing and Resource Leveling):** Linear time-cost trade-offs, cost slope ranking, dual-critical-path crashing, least-cost project duration, and smoothing vs leveling histograms.
> - **Section 4 (Operations Productivity, Capacity, and Location):** Partial and multifactor productivity, design vs effective capacity, utilization and efficiency, and multi-site cost-volume crossover analysis.
> - **Section 5 (Line Balancing, Shop Sequencing, and Little's Law):** Cycle time, theoretical minimum stations, balance delay, dispatching rules, Little's law, and Johnson's rule for two-machine flow shops.
> - **Section 6 (Classical Inventory Control):** Calculus derivation of EOQ, cost sensitivity off the optimum, EPQ gradual replenishment, and all-units quantity discounts.
> - **Section 7 (Stochastic Inventory, ABC, and MRP/Kanban):** Reorder point and safety stock under demand and lead-time uncertainty, newsvendor critical ratio, ABC/VED control, and Kanban sizing.
> - **Closing Reference:** Eight folded self-checks, a 3-minute board-exam solving guide, and Appendices A through C.

**Sources.** Heizer & Render, *Operations Management* (chapters on project management, productivity, capacity, location, layout, scheduling, inventory, MRP, and JIT); Stevenson, *Operations Management* (project management, scheduling, and inventory); Morse & Babcock, *Managing Engineering and Technology*; PMI, *PMBOK Guide* (schedule and resource management). Built to align with [[Controlling and Project Management]], [[Probability & statistics]], and [[Managing Engineering Operations and Innovation]].

**How to read this pack.** Sections 1 through 3 develop quantitative project scheduling and compression. Sections 4 and 5 cover plant operations metrics, location economics, line balancing, and machine sequencing. Sections 6 and 7 cover deterministic and probabilistic inventory control. Every worked example carries units through each substitution line so you can replicate the sequence on a scientific calculator.

**Assumed background.** Basic project life cycle, work breakdown structure, and introductory network concepts from [[Controlling and Project Management]], plus random variables, expectation, variance of independent sums, and the standard normal $Z$-table from [[Probability & statistics]]. For qualitative quality management, reliability, and intellectual property topics, see [[Managing Engineering Operations and Innovation]].

## 1. Network logic and critical path analysis (CPM)

A plant turnaround or mechanical installation rarely fails because a single task takes too long in isolation. It fails because one delayed task blocks three downstream crews waiting on the same crane, foundation, or pressure test. A **network diagram** models those precedence links explicitly so an engineer can compute the shortest possible project duration, identify the bottleneck chain that controls the end date, and measure how much slip non-bottleneck tasks can absorb.

### 1.1 AON vs AOA conventions and precedence relations

Two graphical conventions appear in textbooks and board problems: **Activity-on-Node (AON)**, where boxes represent tasks and arrows represent precedence, and **Activity-on-Arrow (AOA)**, where arrows represent tasks and numbered circles represent milestone events. *(Heizer & Render, Operations Management, Ch. 3; PMBOK Guide, Schedule Management)*

| Feature | Activity-on-Node (AON) | Activity-on-Arrow (AOA) |
|---|---|---|
| Task representation | Node (rectangle/box) | Directed arrow between event circles |
| Event representation | Implied at box boundaries | Numbered circles (nodes) |
| Dummy activities | Not required | Required for shared dependencies and unique $(i,j)$ pairs |
| Software and PMBOK usage | Standard in modern scheduling | Classical CPM/PERT board problems |

In AOA diagrams, a **dummy activity** (dashed arrow with zero duration and zero cost) serves two strict rules:

1. **Logic dummy:** preserves precedence when one task depends on two predecessors while a second task depends on only one of them.
2. **Uniqueness dummy:** prevents two parallel activities from sharing both the same start event $i$ and the same end event $j$.

> [!info] Precedence relationships (AON)
> Four logical dependencies link a predecessor $P$ to a successor $S$:
> - **Finish-to-Start (FS):** $S$ cannot start until $P$ finishes (board-exam default).
> - **Start-to-Start (SS):** $S$ cannot start until $P$ starts.
> - **Finish-to-Finish (FF):** $S$ cannot finish until $P$ finishes.
> - **Start-to-Finish (SF):** $S$ cannot finish until $P$ starts (rare, used in shift handovers).
>
> A **lag** adds mandatory waiting time (for example, concrete curing) after the link condition is met; a **lead** overlaps the successor ahead of the predecessor's completion.
>
> *(PMBOK Guide, Schedule Management)*

> [!tip] Quick fact
> - **AOA dummy activity** has duration $d = 0$ and cost $= 0$.
> - Unless a board problem explicitly states SS, FF, or a lag, assume **Finish-to-Start (FS)** with zero lag.

### 1.2 Forward pass, backward pass and float definitions

CPM treats each activity duration $d_i$ as a known constant. Computing the schedule requires two sweeps across the network:

1. **Forward pass (left to right):** Finds the earliest possible dates. Starting activities begin at $\text{ES} = 0$. At any merge node where multiple predecessors enter, the activity must wait for the slowest predecessor:
   $$\text{ES}_j = \max_{i \in \text{Pred}(j)} (\text{EF}_i), \qquad \text{EF}_j = \text{ES}_j + d_j$$
   The project duration is $T = \max_j (\text{EF}_j)$.
2. **Backward pass (right to left):** Finds the latest allowable dates that still keep the project duration equal to $T$. Terminal activities set $\text{LF} = T$. At any burst node where multiple successors leave, the activity must finish early enough for the tightest successor:
   $$\text{LF}_i = \min_{k \in \text{Succ}(i)} (\text{LS}_k), \qquad \text{LS}_i = \text{LF}_i - d_i$$

From these four timestamps, engineers distinguish four types of float (slack) to separate **path-level flexibility** from **local task flexibility**. *(Stevenson, Operations Management, Ch. 17; Morse & Babcock, Ch. 12)*

> [!info] Float definitions and ordering
> For activity $i$ with duration $d_i$, predecessors $p$, and successors $s$:
> - **Total Float ($TF$):** Maximum delay without delaying the project end date $T$:
>   $$TF_i = \text{LS}_i - \text{ES}_i = \text{LF}_i - \text{EF}_i$$
> - **Free Float ($FF$):** Maximum delay without delaying the earliest start of any immediate successor:
>   $$FF_i = \min_{s \in \text{Succ}(i)} (\text{ES}_s) - \text{EF}_i$$
> - **Interfering Float ($INTF$):** The portion of total float that, if consumed, pushes at least one successor past its earliest start (consuming downstream float):
>   $$INTF_i = TF_i - FF_i$$
> - **Independent Float ($IF$):** Float available even if all predecessors finish at their latest finish and all successors start at their earliest start:
>   $$IF_i = \max\!\left(0,\ \min_{s \in \text{Succ}(i)}(\text{ES}_s) - \max_{p \in \text{Pred}(i)}(\text{LF}_p) - d_i\right)$$
>
> For every activity, $0 \le IF_i \le FF_i \le TF_i$.
>
> *(Morse & Babcock, Managing Engineering and Technology, Ch. 12; PMBOK Guide)*

> [!tip] Quick fact
> - **Forward pass = MAX** (wait for the last predecessor). **Backward pass = MIN** (meet the earliest successor).
> - The **critical path** is the **longest** path through the network and has $TF = 0$ on every activity along it.
> - **Total float is shared** along a non-critical chain; **free float is local** to one activity.

### 1.3 Worked example: complete CPM analysis

> [!example] Worked Example 1. Plant Overhaul CPM Network and Float Breakdown
> A mechanical plant overhaul consists of nine activities with finish-to-start dependencies:
>
> | Activity | Description | Duration $d$ (days) | Immediate Predecessors |
> |---|---|---|---|
> | A | Isolation and lockout | 4 | None |
> | B | Turbine casing disassembly | 6 | A |
> | C | Auxiliary piping inspection | 5 | A |
> | D | Rotor balancing and bearing refit | 7 | B |
> | E | Valve reconditioning | 4 | B, C |
> | F | Piping replacement | 6 | C |
> | G | Casing reassembly and alignment | 5 | D, E |
> | H | Hydrostatic test of auxiliary loop | 3 | E, F |
> | I | Commissioning and synchronization | 4 | G, H |
>
> (a) Compute ES, EF, LS, LF, TF, FF, INTF, and IF for every activity. (b) Identify the critical path and project duration. (c) If activity C is delayed by 2 days, what happens to the project duration and to the earliest start of F?
>
> **Basis.** Deterministic durations; Finish-to-Start (FS) logic with zero lag; start at day 0. *(Standard CPM framework, Heizer & Render, Ch. 3)*
>
> **Step 1. Forward pass (ES and EF)**
>
> $A$: $\text{ES}_A = 0$, $\text{EF}_A = 0 + 4 = 4\ \text{days}$
>
> $B$: $\text{ES}_B = 4$, $\text{EF}_B = 4 + 6 = 10\ \text{days}$
>
> $C$: $\text{ES}_C = 4$, $\text{EF}_C = 4 + 5 = 9\ \text{days}$
>
> $D$: $\text{ES}_D = \text{EF}_B = 10$, $\text{EF}_D = 10 + 7 = 17\ \text{days}$
>
> $E$: $\text{ES}_E = \max(\text{EF}_B, \text{EF}_C) = \max(10, 9) = 10$, $\text{EF}_E = 10 + 4 = 14\ \text{days}$
>
> $F$: $\text{ES}_F = \text{EF}_C = 9$, $\text{EF}_F = 9 + 6 = 15\ \text{days}$
>
> $G$: $\text{ES}_G = \max(\text{EF}_D, \text{EF}_E) = \max(17, 14) = 17$, $\text{EF}_G = 17 + 5 = 22\ \text{days}$
>
> $H$: $\text{ES}_H = \max(\text{EF}_E, \text{EF}_F) = \max(14, 15) = 15$, $\text{EF}_H = 15 + 3 = 18\ \text{days}$
>
> $I$: $\text{ES}_I = \max(\text{EF}_G, \text{EF}_H) = \max(22, 18) = 22$, $\text{EF}_I = 22 + 4 = 26\ \text{days}$
>
> Project duration: $T = 26\ \text{days}$.
>
> **Step 2. Backward pass (LF and LS)**
>
> $I$: $\text{LF}_I = 26$, $\text{LS}_I = 26 - 4 = 22\ \text{days}$
>
> $H$: $\text{LF}_H = \text{LS}_I = 22$, $\text{LS}_H = 22 - 3 = 19\ \text{days}$
>
> $G$: $\text{LF}_G = \text{LS}_I = 22$, $\text{LS}_G = 22 - 5 = 17\ \text{days}$
>
> $F$: $\text{LF}_F = \text{LS}_H = 19$, $\text{LS}_F = 19 - 6 = 13\ \text{days}$
>
> $E$: $\text{LF}_E = \min(\text{LS}_G, \text{LS}_H) = \min(17, 19) = 17$, $\text{LS}_E = 17 - 4 = 13\ \text{days}$
>
> $D$: $\text{LF}_D = \text{LS}_G = 17$, $\text{LS}_D = 17 - 7 = 10\ \text{days}$
>
> $C$: $\text{LF}_C = \min(\text{LS}_E, \text{LS}_F) = \min(13, 13) = 13$, $\text{LS}_C = 13 - 5 = 8\ \text{days}$
>
> $B$: $\text{LF}_B = \min(\text{LS}_D, \text{LS}_E) = \min(10, 13) = 10$, $\text{LS}_B = 10 - 6 = 4\ \text{days}$
>
> $A$: $\text{LF}_A = \min(\text{LS}_B, \text{LS}_C) = \min(4, 8) = 4$, $\text{LS}_A = 4 - 4 = 0\ \text{days}$
>
> **Step 3. Float table**
>
> | Act | $d$ (d) | ES | EF | LS | LF | TF | FF | INTF | IF |
> |---|---|---|---|---|---|---|---|---|---|
> | **A** | 4 | 0 | 4 | 0 | 4 | **0** | 0 | 0 | 0 |
> | **B** | 6 | 4 | 10 | 4 | 10 | **0** | 0 | 0 | 0 |
> | C | 5 | 4 | 9 | 8 | 13 | 4 | 0 | 4 | 0 |
> | **D** | 7 | 10 | 17 | 10 | 17 | **0** | 0 | 0 | 0 |
> | E | 4 | 10 | 14 | 13 | 17 | 3 | 1 | 2 | 0 |
> | F | 6 | 9 | 15 | 13 | 19 | 4 | 0 | 4 | 0 |
> | **G** | 5 | 17 | 22 | 17 | 22 | **0** | 0 | 0 | 0 |
> | H | 3 | 15 | 18 | 19 | 22 | 4 | 4 | 0 | 0 |
> | **I** | 4 | 22 | 26 | 22 | 26 | **0** | 0 | 0 | 0 |
>
> Check sample free float for $E$: $\min(\text{ES}_G, \text{ES}_H) - \text{EF}_E = \min(17, 15) - 14 = 1\ \text{day}$. Thus $INTF_E = 3 - 1 = 2\ \text{days}$.
>
> Check sample independent float for $E$: $\max(0, 15 - \max(\text{LF}_B, \text{LF}_C) - 4) = \max(0, 15 - 13 - 4) = 0\ \text{days}$.
>
> **Step 4. Impact of a 2-day slip in C**
>
> Since $2\ \text{days} \le TF_C = 4\ \text{days}$, the project duration stays at $26\ \text{days}$. However, because $FF_C = 0$, delaying C by 2 days pushes $\text{ES}_F$ from day 9 to day 11 and reduces the remaining float of chain C-F-H from 4 days to 2 days.
>
> > [!success] Answer
> > (a) Complete schedule and floats are listed in the table above. (b) Critical path **A-B-D-G-I** with project duration **$T = 26$ days**. (c) A 2-day delay in C does **not** delay the project (stays 26 days), but pushes $\text{ES}_F$ from day 9 to **day 11**.

![[proj-ops-eoq-01-cpm-aon-network.webp|660]]
*Figure 1. Activity-on-node (AON) network of Worked Example 1 with six-cell nodes (ES, ID, EF on top; LS, TF, LF on bottom). Critical path A-B-D-G-I is marked in red.*

## 2. Probabilistic scheduling (PERT) and completion risk

CPM works well for routine overhauls where historical crew times are reliable. When an engineering team installs unfamiliar equipment or executes a first-of-a-kind retrofit, activity durations are random variables rather than fixed constants. **PERT** (Program Evaluation and Review Technique) connects network scheduling directly to the probability theory developed in [[Probability & statistics]].

### 2.1 Beta distribution approximation and critical-path variance

Instead of asking a field engineer for one deterministic number, PERT collects three time estimates for each activity:

- **Optimistic time ($a$):** Shortest realistic duration if conditions go unusually well.
- **Most likely time ($m$):** Modal duration under normal conditions.
- **Pessimistic time ($b$):** Longest realistic duration if foreseeable setbacks occur.

Assuming each activity duration follows a **beta distribution** spanning $[a, b]$ with standard deviation approximated as one-sixth of the range (matching the $6\sigma$ span that captures 99.7% of a bell-shaped curve), PERT computes the mean and variance of activity $i$ as:

> [!info] PERT expected time and variance
> $$t_e = \frac{a + 4m + b}{6}, \qquad \sigma = \frac{b - a}{6}, \qquad \sigma^2 = \left(\frac{b - a}{6}\right)^2$$
>
> Units: $t_e$ and $\sigma$ in time units (days or weeks); $\sigma^2$ in $\text{time}^2$.
>
> *(Heizer & Render, Operations Management, Ch. 3; Stevenson, Ch. 17)*

Notice the skewness property: if the worst-case tail is longer than the best-case tail ($b - m > m - a$), the distribution is **right-skewed** and $t_e > m$. Because real mechanical installations suffer more from unexpected delays (seized bolts, late customs clearance, failed weld tests) than from miraculous speedups, right-skewed estimates are the engineering norm.

Once $t_e$ is computed for every task, run the standard CPM forward pass using $t_e$ to find the expected critical path duration $T_E = \sum_{i \in \text{CP}} t_{e,i}$. By the variance property of independent random variables from [[Probability & statistics]], **variances add along the critical path**:

$$\sigma_T^2 = \sum_{i \in \text{CP}} \sigma_i^2, \qquad \sigma_T = \sqrt{\sum_{i \in \text{CP}} \sigma_i^2}$$

Never add standard deviations directly. Doing so assumes perfect positive correlation between every task and severely overstates project uncertainty.

### 2.2 Completion probabilities, deadlines and merge-event bias

By the Central Limit Theorem ([[Probability & statistics]]), the sum of independent random durations along the critical path approaches a **normal distribution** $T \sim \mathcal{N}(T_E, \sigma_T^2)$. To find the probability of finishing on or before a target deadline $D$, standardize $D$ into a $Z$-score:

$$Z = \frac{D - T_E}{\sigma_T}, \qquad P(T \le D) = \Phi(Z)$$

To find the deadline $D$ that guarantees a stated confidence level (such as 90% or 95%), invert the equation:

$$D = T_E + Z_{\alpha}\,\sigma_T$$

> [!tip] Quick fact
> - Probability of finishing exactly by the expected duration $T_E$ is always **50%** ($Z = 0$).
> - Standard upper-tail $Z$-values for board problems: **90% = 1.282**, **95% = 1.645**, **97.5% = 1.960**, **99% = 2.326**.
> - **Merge-event bias:** Because PERT computes variance along the single expected critical path only, a parallel near-critical path with high variance can overtake the critical path and make the true probability of meeting $D$ lower than the single-path normal estimate.

> [!warning] Merge-event bias check
> When two independent parallel paths $P_1$ and $P_2$ merge at project completion, the project finishes by $D$ only if **both** finish by $D$:
> $$P(\text{project} \le D) \approx P(T_{P1} \le D) \times P(T_{P2} \le D)$$
> If $P_2$ has a mean much smaller than $D$, $P(T_{P2} \le D) \approx 1$ and the single-path PERT formula is accurate. If two paths have nearly equal means, single-path PERT overstates the probability of on-time completion.

### 2.3 Worked example: PERT retrofit analysis

> [!example] Worked Example 2. PERT Schedule and Risk for a Turbine-Generator Retrofit
> A turbine-generator retrofit has seven activities with three-time estimates (in days):
>
> | Activity | Predecessors | $a$ (d) | $m$ (d) | $b$ (d) |
> |---|---|---|---|---|
> | A | None | 3 | 5 | 7 |
> | B | A | 4 | 6 | 14 |
> | C | A | 5 | 7 | 15 |
> | D | B | 6 | 9 | 12 |
> | E | C | 4 | 8 | 12 |
> | F | D | 3 | 5 | 13 |
> | G | E, F | 2 | 4 | 6 |
>
> (a) Find the expected duration $t_e$ and variance $\sigma^2$ of each activity, the critical path, $T_E$, and $\sigma_T$. (b) Find the probability of completing the retrofit within 35 days and within 30 days. (c) Find the contract deadline that offers 95% confidence of on-time completion. (d) Check for merge-event bias at $D = 32$ days.
>
> **Basis.** Beta approximation; independent activities; normal approximation for path totals. *(Heizer & Render, Ch. 3)*
>
> **Step 1. Activity expected times and variances**
>
> Using $t_e = (a + 4m + b)/6$ and $\sigma^2 = ((b - a)/6)^2$:
>
> | Activity | $t_e$ (days) | $\sigma = (b-a)/6$ (days) | $\sigma^2$ ($\text{days}^2$) |
> |---|---|---|---|
> | A | $(3 + 20 + 7)/6 = 5.00$ | $4/6 = 0.667$ | $0.444$ |
> | B | $(4 + 24 + 14)/6 = 7.00$ | $10/6 = 1.667$ | $2.778$ |
> | C | $(5 + 28 + 15)/6 = 8.00$ | $10/6 = 1.667$ | $2.778$ |
> | D | $(6 + 36 + 12)/6 = 9.00$ | $6/6 = 1.000$ | $1.000$ |
> | E | $(4 + 32 + 12)/6 = 8.00$ | $8/6 = 1.333$ | $1.778$ |
> | F | $(3 + 20 + 13)/6 = 6.00$ | $10/6 = 1.667$ | $2.778$ |
> | G | $(2 + 16 + 6)/6 = 4.00$ | $4/6 = 0.667$ | $0.444$ |
>
> **Step 2. Path lengths and critical-path variance**
>
> Path 1 (A-B-D-F-G): $T_{E1} = 5 + 7 + 9 + 6 + 4 = 31.00\ \text{days}$
>
> Path 2 (A-C-E-G): $T_{E2} = 5 + 8 + 8 + 4 = 25.00\ \text{days}$
>
> Critical path is **A-B-D-F-G** with $T_E = 31.00\ \text{days}$.
>
> $\sigma_T^2 = \sigma_A^2 + \sigma_B^2 + \sigma_D^2 + \sigma_F^2 + \sigma_G^2 = 0.444 + 2.778 + 1.000 + 2.778 + 0.444 = 7.444\ \text{days}^2$
>
> $\sigma_T = \sqrt{7.444\ \text{days}^2} = 2.729\ \text{days}$
>
> **Step 3. Completion probabilities for $D = 35$ days and $D = 30$ days**
>
> For $D = 35\ \text{days}$:
>
> $Z = \dfrac{35 - 31.00}{2.729} = +1.466$
>
> | $Z$ | $\Phi(Z)$ |
> |---|---|
> | 1.46 | 0.9279 |
> | **1.466** | **0.9287** |
> | 1.47 | 0.9292 |
>
> $P(T \le 35) = 0.9287 = 92.9\%$
>
> For $D = 30\ \text{days}$:
>
> $Z = \dfrac{30 - 31.00}{2.729} = -0.366$
>
> $P(T \le 30) = \Phi(-0.366) = 0.3570 = 35.7\%$
>
> **Step 4. 95% confidence deadline**
>
> With $Z_{0.95} = 1.645$:
>
> $D_{0.95} = 31.00 + 1.645(2.729) = 31.00 + 4.488 = 35.49\ \text{days}$
>
> **Step 5. Merge-event bias check at $D = 32$ days**
>
> For Path 1: $Z_1 = (32 - 31)/2.729 = +0.366 \implies P(T_1 \le 32) = 0.6430$.
>
> For Path 2: $\sigma_2 = \sqrt{0.444 + 2.778 + 1.778 + 0.444} = \sqrt{5.444} = 2.333\ \text{days}$; $Z_2 = (32 - 25)/2.333 = +3.000 \implies P(T_2 \le 32) = 0.9987$.
>
> Joint estimate: $0.6430 \times 0.9987 = 0.6421$ (64.2% vs 64.3%). Because Path 2 is 6 days shorter than Path 1, merge-event bias is negligible here.
>
> > [!success] Answer
> > (a) Critical path **A-B-D-F-G**, **$T_E = 31.00$ days**, **$\sigma_T = 2.73$ days**. (b) **$P(T \le 35) = 92.9\%$**; **$P(T \le 30) = 35.7\%$**. (c) Quote **35.5 days** (36 full days) for 95% confidence. (d) Merge-event bias is negligible (0.1 percentage point) because Path 2 lies $3\sigma$ below 32 days.

![[proj-ops-eoq-02-pert-normal-risk.webp|680]]
*Figure 2. Left: right-skewed beta density of Activity B ($m = 6$ days, $t_e = 7.00$ days). Right: normal project completion curve of Worked Example 2 showing $P(T \le 35) = 92.9\%$ and the 95% confidence deadline.*

## 3. Schedule compression (crashing) and resource leveling

When an owner imposes a tighter completion date or when daily site overhead (crane rentals, supervision, liquidated damages) is steep, managers compress the schedule. Two compression methods exist: **fast tracking**, which overlaps tasks originally scheduled in sequence (raising rework risk), and **crashing**, which assigns overtime, extra crews, or faster equipment to shorten critical activities at higher direct cost.

### 3.1 Cost slope and multi-path crashing

Each activity has a **normal point** $(t_n, C_n)$ representing the lowest-cost execution and a **crash point** $(t_c, C_c)$ representing the shortest physically achievable duration. Assuming a linear cost-time trade-off between the two points:

> [!info] Crash cost slope
> The **cost slope** $S_c$ is the incremental direct cost required to shorten an activity by one time unit:
> $$S_c = \frac{C_c - C_n}{t_n - t_c}$$
>
> Maximum allowable crash time for the activity is $\Delta t_{\max} = t_n - t_c$.
>
> Units: currency per time unit (PHP/day or USD/week).
>
> *(Heizer & Render, Operations Management, Ch. 3; Morse & Babcock, Ch. 12)*

**Total project cost** equals **direct cost** (rising as activities are crashed) plus **indirect cost** (falling linearly as total project duration $T$ shrinks). To find the least-cost duration:

1. Compute the normal critical path, normal direct cost, and each activity's cost slope.
2. Shorten the critical activity with the **lowest cost slope** by 1 day (or until another path becomes critical or the activity hits $t_c$).
3. **Dual-critical-path rule:** Once two parallel paths are simultaneously critical, shortening only one path leaves $T$ unchanged and wastes money. You must reduce **both** paths by 1 day simultaneously, choosing the cheaper of: (a) one **common activity** on both paths, or (b) one activity from Path 1 plus one activity from Path 2 (combined slope $= S_{c1} + S_{c2}$).
4. Stop for **minimum total cost** when the marginal crashing cost per day exceeds the daily indirect cost saved. Continue to the **crash limit** only if a hard contract deadline forces a shorter schedule.

> [!tip] Quick fact
> - Never crash a non-critical activity; it raises direct cost without reducing $T$.
> - At the **least-cost duration**, the last day crashed has marginal slope $\le$ daily indirect cost, and the next available day has marginal slope $>$ daily indirect cost.

### 3.2 Resource smoothing vs resource leveling

An early-start CPM schedule frequently produces erratic manpower spikes (for example, 18 fitters on Tuesday and 4 on Friday). Managers flatten the **resource histogram** in two ways:

- **Resource smoothing:** Shifts non-critical activities strictly within their available **float** to reduce peak demand and the peak-to-average ratio. **Project duration $T$ does not change.**
- **Resource leveling:** Enforces a hard **resource cap** (such as a maximum of 8 welders or 1 mobile crane). Because critical activities may be delayed to stay under the cap, **project duration $T$ may increase.** *(PMBOK Guide, Schedule Management)*

### 3.3 Worked example: least-cost crashing with dual critical paths

> [!example] Worked Example 3. Crashing a Chiller-Plant Installation
> A chiller-plant installation has six activities. Indirect overhead is PHP 25,000 per day. Durations are in days and costs in PHP thousands:
>
> | Activity | Predecessors | $t_n$ (d) | $t_c$ (d) | $C_n$ (PHP k) | $C_c$ (PHP k) |
> |---|---|---|---|---|---|
> | A | None | 5 | 3 | 120 | 150 |
> | B | A | 7 | 4 | 210 | 270 |
> | C | A | 6 | 4 | 160 | 200 |
> | D | B | 6 | 4 | 180 | 240 |
> | E | C | 5 | 3 | 140 | 210 |
> | F | D, E | 4 | 2 | 110 | 180 |
>
> (a) Compute cost slopes and the normal project duration and cost. (b) Crash the network step by step down to its shortest possible duration. (c) Determine the optimum least-cost duration and total cost.
>
> **Basis.** Linear cost slopes; integer crash days; indirect cost $= 25T$ (PHP thousands). *(Heizer & Render, Ch. 3)*
>
> **Step 1. Cost slopes and normal schedule**
>
> - $S_A = (150 - 120)/(5 - 3) = 15\ \text{PHP k/d}$ ($\Delta t_{\max} = 2$)
> - $S_B = (270 - 210)/(7 - 4) = 20\ \text{PHP k/d}$ ($\Delta t_{\max} = 3$)
> - $S_C = (200 - 160)/(6 - 4) = 20\ \text{PHP k/d}$ ($\Delta t_{\max} = 2$)
> - $S_D = (240 - 180)/(6 - 4) = 30\ \text{PHP k/d}$ ($\Delta t_{\max} = 2$)
> - $S_E = (210 - 140)/(5 - 3) = 35\ \text{PHP k/d}$ ($\Delta t_{\max} = 2$)
> - $S_F = (180 - 110)/(4 - 2) = 35\ \text{PHP k/d}$ ($\Delta t_{\max} = 2$)
>
> Two paths exist: Path 1 (A-B-D-F) $= 5 + 7 + 6 + 4 = 22\ \text{days}$; Path 2 (A-C-E-F) $= 5 + 6 + 5 + 4 = 20\ \text{days}$.
>
> Normal duration $T = 22\ \text{days}$ (critical path A-B-D-F). Normal direct cost $= 120 + 210 + 160 + 180 + 140 + 110 = 920\ \text{PHP k}$.
>
> **Step 2. Stepwise crashing to the crash limit**
>
> | $T$ (d) | Action taken | Marginal cost (PHP k/d) | Path lengths (P1, P2) | Direct (PHP k) | Indirect (PHP k) | Total (PHP k) |
> |---|---|---|---|---|---|---|
> | 22 | Normal schedule | 0 | (22, 20) | 920 | 550 | 1,470 |
> | 21 | Crash A by 1 d | 15 | (21, 19) | 935 | 525 | 1,460 |
> | 20 | Crash A by 1 d (at $t_c$) | 15 | (20, 18) | 950 | 500 | 1,450 |
> | 19 | Crash B by 1 d | 20 | (19, 18) | 970 | 475 | 1,445 |
> | **18** | **Crash B by 1 d (both critical)** | **20** | **(18, 18)** | **990** | **450** | **1,440** |
> | 17 | Crash F by 1 d (common; 35 vs B+C=40) | 35 | (17, 17) | 1,025 | 425 | 1,450 |
> | 16 | Crash F by 1 d (at $t_c$) | 35 | (16, 16) | 1,060 | 400 | 1,460 |
> | 15 | Crash B (1 d) + C (1 d) | 20 + 20 = 40 | (15, 15) | 1,100 | 375 | 1,475 |
> | 14 | Crash D (1 d) + C (1 d) | 30 + 20 = 50 | (14, 14) | 1,150 | 350 | 1,500 |
> | 13 | Crash D (1 d) + E (1 d) | 30 + 35 = 65 | (13, 13) | 1,215 | 325 | 1,540 |
>
> At $T = 13$ days, every activity on Path 1 (A, B, D, F) is at its crash limit, so no further compression is possible.
>
> > [!success] Answer
> > (a) Normal duration **22 days**, normal total cost **PHP 1,470,000**. (b) Shortest possible duration is **13 days** at **PHP 1,540,000** total cost. (c) Optimum least-cost duration is **18 days** (crash A by 2 days and B by 2 days) at **PHP 1,440,000** total cost, because the next day (crashing F at PHP 35,000/day) costs more than the PHP 25,000/day indirect saving.

![[proj-ops-eoq-03-crashing-cost-curves.webp|600]]
*Figure 3. Direct, indirect, and total project cost against duration for Worked Example 3 with the least-cost optimum at $T = 18$ days.*

## 4. Operations productivity, capacity and location analysis

Once a plant or production line is commissioned, engineering management shifts from one-off project schedules to recurring **operations management**: turning raw materials, labor, energy, and equipment hours into finished output at competitive cost.

### 4.1 Productivity and capacity metrics

**Productivity** measures conversion efficiency as the ratio of outputs produced to inputs consumed. A **single-factor (partial)** measure tracks one resource (such as units per labor-hour or kg of steam per liter of fuel), while **multifactor productivity** puts all inputs into a common currency denominator so improvements in labor do not hide waste in materials or energy.

> [!info] Productivity and capacity formulas
> - **Single-factor productivity:** $P_{\text{SF}} = \dfrac{\text{Output}}{\text{Single Input}}$
> - **Multifactor productivity:** $P_{\text{MF}} = \dfrac{\text{Output value}}{\text{Labor} + \text{Material} + \text{Energy} + \text{Capital} + \text{Overhead}}$
> - **Productivity growth:** $\Delta P\% = \dfrac{P_2 - P_1}{P_1} \times 100\%$
> - **Utilization ($U$):** $U = \dfrac{\text{Actual Output}}{\text{Design Capacity}}$
> - **Efficiency ($E$):** $E = \dfrac{\text{Actual Output}}{\text{Effective Capacity}}$
> - **Expected output:** $\text{Expected Output} = (\text{Effective Capacity}) \times E$
>
> *(Heizer & Render, Operations Management, Ch. 1 and Ch. 7S)*

**Design capacity** is the theoretical maximum output under ideal continuous operation. **Effective capacity** subtracts scheduled maintenance, tool changeovers, shift breaks, and product-mix losses. Because $\text{Effective Capacity} \le \text{Design Capacity}$, a plant's efficiency $E$ is always greater than or equal to its utilization $U$.

> [!tip] Quick fact
> - **Utilization** divides by **design capacity**; **efficiency** divides by **effective capacity**.
> - To forecast output from a new machine or line, multiply **effective capacity** by **historical efficiency** (never multiply design capacity by efficiency).

### 4.2 Break-even and multi-site location analysis

Selecting a manufacturing process or plant site trades higher **fixed cost ($F$)** (automated equipment, larger land lease, dedicated substation) against lower **variable cost per unit ($v$)** (lower labor hours, shorter haulage distance). For any alternative $i$:

$$TC_i(Q) = F_i + v_i Q$$

The **break-even volume** at unit selling price $P$ is $Q_{\text{BE}} = \dfrac{F}{P - v}$, where $P - v$ is the unit contribution margin. The **crossover volume** where two sites $i$ and $j$ have identical annual total cost is:

$$Q_{ij}^* = \frac{F_j - F_i}{v_i - v_j}$$

For spatial distribution problems where transport cost scales with tonnage and distance, the **center-of-gravity method** places a central warehouse or plant at the load-weighted centroid:

$$\bar{x} = \frac{\sum w_i x_i}{\sum w_i}, \qquad \bar{y} = \frac{\sum w_i y_i}{\sum w_i}$$

where $w_i$ is the shipment volume or weight to market $i$ at coordinates $(x_i, y_i)$. *(Heizer & Render, Ch. 8)*

### 4.3 Worked example: capacity metrics and site crossover

> [!example] Worked Example 4. Fabrication Shop Capacity and Three-Site Location Analysis
> (a) A fabrication shop has a design capacity of 1,200 brackets per day, an effective capacity of 960 brackets per day, and an actual output of 840 brackets per day. Compute utilization and efficiency. If a planned upgrade raises effective capacity to 1,050 brackets per day and efficiency improves to 92%, find the expected daily output.
>
> (b) Management evaluates three plant locations with the following annual fixed costs and unit variable costs:
>
> | Site | Fixed Cost $F$ (PHP/yr) | Variable Cost $v$ (PHP/unit) |
> |---|---|---|
> | A | 900,000 | 140 |
> | B | 1,500,000 | 100 |
> | C | 2,400,000 | 70 |
>
> Find the crossover volumes, the cheapest site at an expected demand of 25,000 units/year, and the break-even volume and revenue for that winning site if the selling price is PHP 175/unit.
>
> **Basis.** Linear cost functions; single-product revenue model. *(Heizer & Render, Ch. 7S and Ch. 8)*
>
> **Step 1. Utilization, efficiency, and expected output**
>
> $U = \dfrac{840\ \text{units/day}}{1{,}200\ \text{units/day}} = 0.7000 = 70.0\%$
>
> $E = \dfrac{840\ \text{units/day}}{960\ \text{units/day}} = 0.8750 = 87.5\%$
>
> $\text{Expected Output} = (1{,}050\ \text{units/day})(0.92) = 966\ \text{units/day}$
>
> **Step 2. Site crossover volumes**
>
> Site A vs Site B:
>
> $Q_{AB}^* = \dfrac{1{,}500{,}000 - 900{,}000}{140 - 100} = \dfrac{600{,}000}{40} = 15{,}000\ \text{units/yr}$
>
> Site B vs Site C:
>
> $Q_{BC}^* = \dfrac{2{,}400{,}000 - 1{,}500{,}000}{100 - 70} = \dfrac{900{,}000}{30} = 30{,}000\ \text{units/yr}$
>
> Decision ranges: Site A is cheapest for $Q < 15{,}000$; Site B is cheapest for $15{,}000 < Q < 30{,}000$; Site C is cheapest for $Q > 30{,}000$.
>
> **Step 3. Total cost at $Q = 25{,}000$ units/year**
>
> $TC_A = 900{,}000 + 140(25{,}000) = \text{PHP } 4{,}400{,}000$
>
> $TC_B = 1{,}500{,}000 + 100(25{,}000) = \text{PHP } 4{,}000{,}000$
>
> $TC_C = 2{,}400{,}000 + 70(25{,}000) = \text{PHP } 4{,}150{,}000$
>
> **Step 4. Break-even point for Site B at $P = \text{PHP } 175/\text{unit}$**
>
> $Q_{\text{BE}} = \dfrac{1{,}500{,}000}{175 - 100} = \dfrac{1{,}500{,}000}{75} = 20{,}000\ \text{units/yr}$
>
> $\text{Break-even revenue} = (20{,}000\ \text{units/yr})(\text{PHP } 175/\text{unit}) = \text{PHP } 3{,}500{,}000/\text{yr}$
>
> > [!success] Answer
> > (a) Utilization **70.0%**, efficiency **87.5%**, upgraded expected output **966 units/day**. (b) Crossovers at **15,000** and **30,000 units/yr**; at 25,000 units/yr **Site B** wins at **PHP 4,000,000/yr**, with break-even at **20,000 units/yr** (**PHP 3,500,000/yr**).

![[proj-ops-eoq-04-location-crossover.webp|600]]
*Figure 4. Total annual cost vs production volume for Sites A, B, and C in Worked Example 4 with crossover volumes at 15,000 and 30,000 units/yr.*

## 5. Assembly-line balancing, shop sequencing and Little's law

In high-volume **product layouts** (assembly lines), the scheduling problem is grouping elementary tasks into workstations so every station finishes inside one common heartbeat. In low-volume **process layouts** (machine shops), the scheduling problem is choosing the order in which jobs pass through shared machines to minimize waiting time or total completion span.

### 5.1 Assembly-line balancing

An assembly line must release one completed unit every **cycle time ($CT$)** to meet daily demand $D$ within the available operating time:

> [!info] Line-balancing equations
> - **Cycle time (takt time):** $CT = \dfrac{\text{Available Production Time per Day}}{\text{Required Daily Output } D}$
> - **Theoretical minimum stations:** $N_{\min} = \left\lceil \dfrac{\sum t_i}{CT} \right\rceil$ (always round **up** to the next integer)
> - **Line efficiency:** $\eta_{\text{line}} = \dfrac{\sum t_i}{N_{\text{actual}} \cdot CT} \times 100\%$
> - **Balance delay (idle percentage):** $\text{Balance Delay} = 100\% - \eta_{\text{line}}$
>
> Feasibility constraint: the longest single task cannot exceed $CT$ ($\max t_i \le CT$), and every predecessor must be assigned to the same or an earlier station.
>
> *(Heizer & Render, Operations Management, Ch. 9)*

To assign tasks without enumerating all permutations, apply a heuristic rule such as **Largest Candidate Rule** (among all tasks whose predecessors are done and whose time fits in the remaining station time, assign the longest task first) or **Most Following Tasks**.

### 5.2 Shop-floor sequencing, Little's law and Johnson's rule

For a single machine processing $n$ waiting jobs, common dispatching rules include **FCFS** (First Come, First Served), **SPT** (Shortest Processing Time, which mathematically minimizes **average flow time** and **average WIP**), **EDD** (Earliest Due Date, which minimizes **maximum lateness**), and **CR** (Critical Ratio $= \text{Time Remaining}/\text{Work Remaining}$, where $\text{CR} < 1$ signals a job behind schedule).

Across any stable production system or queue, **Little's Law** links work-in-process inventory, throughput rate, and average time in system:

> [!info] Little's Law
> $$L = \lambda W \qquad \text{or} \qquad \text{WIP} = \text{Throughput Rate} \times \text{Flow Time}$$
>
> Units: if throughput is in units/hour and flow time is in hours, WIP is in units. Little's Law holds regardless of the arrival or service probability distribution, provided the system is in steady state.
>
> *(Stevenson, Operations Management, Ch. 16)*

When $n$ jobs must pass through **two machines in the same order** (Machine 1 followed by Machine 2), **Johnson's Rule** finds the exact sequence that minimizes total **makespan** (time from start of first job on Machine 1 to completion of last job on Machine 2):

1. List processing times on Machine 1 and Machine 2 for all unscheduled jobs.
2. Find the **single shortest processing time** remaining in the entire table.
3. If that shortest time lies on **Machine 1**, schedule that job as **early** as possible (front of the open sequence). If it lies on **Machine 2**, schedule it as **late** as possible (back of the open sequence). Break ties arbitrarily.
4. Remove the scheduled job and repeat until all jobs are placed. *(Heizer & Render, Ch. 15)*

> [!tip] Quick fact
> - **SPT** always minimizes average flow time and average number of jobs in the system on a single machine.
> - **Johnson's Rule** minimizes makespan on a **2-machine flow shop**: shortest time on M1 goes **first**, shortest time on M2 goes **last**.

### 5.3 Worked example: line balancing and two-machine sequencing

> [!example] Worked Example 5. Pump Assembly Line Balance and CNC-to-Heat-Treat Sequencing
> **(a) Line balancing.** A pump assembly line operates 450 minutes per day to produce 300 units per day. Elementary tasks (minutes) and predecessors are: A (0.8, none), B (0.6, A), C (0.7, A), D (0.9, B), E (0.5, C), F (0.8, D and E), G (0.6, F). Find $CT$, $N_{\min}$, a feasible station assignment using the largest-candidate rule, line efficiency, and balance delay.
>
> **(b) Johnson's Rule.** Five shaft batches must undergo CNC Turning (Machine 1) followed by Heat Treatment (Machine 2):
>
> | Job | Machine 1 (h) | Machine 2 (h) |
> |---|---|---|
> | J1 | 5 | 2 |
> | J2 | 3 | 6 |
> | J3 | 8 | 4 |
> | J4 | 2 | 7 |
> | J5 | 6 | 5 |
>
> Find the optimal sequence, total makespan, and total idle time on Machine 2.
>
> **Basis.** Deterministic task and machine times; no preemption. *(Heizer & Render, Ch. 9 and Ch. 15)*
>
> **Part (a) Line balancing**
>
> $CT = \dfrac{450\ \text{min/day}}{300\ \text{units/day}} = 1.50\ \text{min/unit}$
>
> $\sum t_i = 0.8 + 0.6 + 0.7 + 0.9 + 0.5 + 0.8 + 0.6 = 4.90\ \text{min}$
>
> $N_{\min} = \left\lceil \dfrac{4.90\ \text{min}}{1.50\ \text{min}} \right\rceil = \lceil 3.267 \rceil = 4\ \text{stations}$
>
> Assign by largest candidate rule:
> - **Station 1:** A (0.8), remaining 0.7; eligible B (0.6), C (0.7) $\to$ assign C (0.7). Load $= 1.50\ \text{min}$, idle $= 0.00\ \text{min}$.
> - **Station 2:** Eligible B (0.6), E (0.5) $\to$ assign B (0.6), remaining 0.9; now D (0.9) is eligible $\to$ assign D (0.9). Load $= 1.50\ \text{min}$, idle $= 0.00\ \text{min}$.
> - **Station 3:** Eligible E (0.5) $\to$ assign E (0.5), remaining 1.0; now F (0.8) is eligible $\to$ assign F (0.8). Load $= 1.30\ \text{min}$, idle $= 0.20\ \text{min}$.
> - **Station 4:** Eligible G (0.6) $\to$ assign G (0.6). Load $= 0.60\ \text{min}$, idle $= 0.90\ \text{min}$.
>
> $\eta_{\text{line}} = \dfrac{4.90}{4 \times 1.50} \times 100\% = 81.67\%, \qquad \text{Balance Delay} = 100\% - 81.67\% = 18.33\%$
>
> **Part (b) Johnson's Rule**
>
> 1. Minimum time is 2 h: J4 on M1 (place **first**: `[J4, _, _, _, _]`) and J1 on M2 (place **last**: `[J4, _, _, _, J1]`).
> 2. Remaining: J2 (3, 6), J3 (8, 4), J5 (6, 5). Minimum is 3 h (J2 on M1 $\to$ place **second**: `[J4, J2, _, _, J1]`).
> 3. Remaining: J3 (8, 4), J5 (6, 5). Minimum is 4 h (J3 on M2 $\to$ place **fourth**: `[J4, J2, _, J3, J1]`).
> 4. Place J5 in the last open slot: **J4 $\to$ J2 $\to$ J5 $\to$ J3 $\to$ J1**.
>
> Compute start and finish times (in hours):
>
> | Sequence | M1 Start | M1 End | M2 Start = max(M1 End, prev M2 End) | M2 End | M2 Idle (h) |
> |---|---|---|---|---|---|
> | J4 | 0 | 2 | 2 | 9 | 2 |
> | J2 | 2 | 5 | 9 | 15 | 0 |
> | J5 | 5 | 11 | 15 | 20 | 0 |
> | J3 | 11 | 19 | 20 | 24 | 0 |
> | J1 | 19 | 24 | 24 | 26 | 0 |
>
> Total M2 run time $= 7 + 6 + 5 + 4 + 2 = 24\ \text{h}$; M2 idle time $= 26 - 24 = 2\ \text{h}$.
>
> > [!success] Answer
> > (a) **$CT = 1.50$ min**, **$N_{\min} = 4$ stations**, achieved in **4 stations** at **81.7% efficiency** (**18.3% balance delay**). (b) Optimal sequence **J4-J2-J5-J3-J1**, makespan **26 hours**, Machine 2 idle time **2 hours**.

![[proj-ops-eoq-05-johnson-gantt.webp|640]]
*Figure 5. Top: station loads vs cycle time for the 4-station pump assembly line. Bottom: two-machine Gantt chart of the Johnson's Rule optimal sequence from Worked Example 5.*

## 6. Classical inventory control: EOQ, EPQ and quantity discounts

Holding too little stock causes line stoppages and emergency air-freight charges; holding too much stock ties up working capital, warehouse floor space, and risks corrosion or obsolescence. Inventory models balance those competing costs mathematically.

### 6.1 Economic order quantity (EOQ) derivation and sensitivity

An **independent-demand** item (finished goods, maintenance spares, standard fasteners) is replenished in fixed batches of size $Q$ whenever stock runs down. Let $D$ be annual demand (units/year), $S$ be the fixed ordering or setup cost per order (PHP/order), and $H$ be the annual holding (carrying) cost per unit (PHP/unit-year), often given as a carrying fraction $i$ of unit purchase cost $c$: $H = ic$.

Under classical EOQ assumptions (constant demand $D$, instantaneous receipt of all $Q$ units, constant lead time, no shortages, fixed unit price $c$), inventory follows a saw-tooth wave between $Q$ and $0$, so average inventory is $Q/2$ and the number of orders per year is $D/Q$. The annual variable inventory cost is:

$$TC(Q) = \underbrace{\frac{D}{Q}S}_{\text{Ordering cost}} + \underbrace{\frac{Q}{2}H}_{\text{Holding cost}}$$

Taking the first derivative with respect to $Q$ and setting it to zero (with $d^2TC/dQ^2 = 2DS/Q^3 > 0$, confirming a global minimum):

$$\frac{dTC}{dQ} = -\frac{DS}{Q^2} + \frac{H}{2} = 0 \implies Q^* = \sqrt{\frac{2DS}{H}}$$

> [!info] Classical EOQ relations
> - **Optimal order quantity:** $Q^* = \sqrt{\dfrac{2DS}{H}}$
> - **Orders per year:** $N^* = \dfrac{D}{Q^*}$
> - **Cycle time between orders:** $T^* = \dfrac{Q^*}{D} \times (\text{days per year})$
> - **Minimum annual ordering plus holding cost:** $TC^* = \sqrt{2DSH}$
> - **Optimality identity:** At $Q = Q^*$, **annual ordering cost equals annual holding cost** ($\frac{D}{Q^*}S = \frac{Q^*}{2}H = \frac{1}{2}TC^*$).
>
> *(Heizer & Render, Operations Management, Ch. 12; Stevenson, Ch. 13)*

Because the total-cost curve has a flat bottom near $Q^*$, small rounding errors to standard pallet or box sizes barely raise annual cost. If you order $Q = k Q^*$ instead of $Q^*$, the cost ratio is:

$$\frac{TC(kQ^*)}{TC^*} = \frac{1}{2}\!\left(k + \frac{1}{k}\right)$$

For instance, ordering 20% more than $Q^*$ ($k = 1.2$) increases variable inventory cost by only $\frac{1}{2}(1.2 + 0.833) - 1 = 1.67\%$.

### 6.2 Economic production quantity (EPQ) and quantity discounts

When a plant fabricates a part in-house at daily production rate $p$ while consuming it at daily demand rate $d$ ($p > d$), stock does not jump instantaneously to $Q$. During the production run of length $t_p = Q_p / p$, inventory accumulates at the net rate $p - d$, reaching a peak of:

$$I_{\max} = t_p (p - d) = Q_p\!\left(1 - \frac{d}{p}\right)$$

Because average inventory is $I_{\max}/2$ rather than $Q/2$, replacing $H$ by the effective holding rate $H(1 - d/p)$ immediately yields the **Economic Production Quantity (EPQ)**:

> [!info] Economic Production Quantity (EPQ)
> $$Q_p^* = \sqrt{\frac{2DS}{H\left(1 - \dfrac{d}{p}\right)}}, \qquad I_{\max} = Q_p^*\!\left(1 - \frac{d}{p}\right), \qquad TC_p^* = \sqrt{2DSH\!\left(1 - \frac{d}{p}\right)}$$
>
> Requirement: $d$ and $p$ must be in the **same time units** (both per day, or both per year), and $p > d$. As $p \to \infty$, $Q_p^*$ reduces to the classical EOQ.
>
> *(Stevenson, Operations Management, Ch. 13)*

When a vendor offers **all-units quantity discounts** (lower unit price $c_j$ if $Q$ meets a threshold), purchase cost $Dc_j$ is no longer constant across tiers and must be included in the objective:

$$TC_{\text{total}}(Q) = Dc_j + \frac{D}{Q}S + \frac{Q}{2}(i c_j)$$

**Three-step discount procedure:** (1) Compute $Q_j^* = \sqrt{2DS/(ic_j)}$ for each price tier. (2) If $Q_j^*$ lies inside tier $j$'s quantity range, evaluate $TC_{\text{total}}(Q_j^*)$; if $Q_j^*$ is **below** the tier minimum, bump $Q$ up to the tier minimum and evaluate; if $Q_j^*$ is **above** the tier maximum, that tier cannot win (cost is still falling at its upper edge, where the next cheaper tier takes over). (3) Select the feasible candidate with the lowest **total annual cost including purchase cost**.

> [!tip] Quick fact
> - **EOQ scaling:** Doubling $D$ or $S$ multiplies $Q^*$ by $\sqrt{2}$ (not 2); quadrupling $H$ cuts $Q^*$ in half.
> - **EPQ** always gives a **larger** lot size $Q_p^* > Q^*$ and a **lower** peak stock $I_{\max} < Q_p^*$ than instantaneous EOQ.
> - In **quantity discount** problems, never compare ordering + holding cost alone; always add $Dc$.

### 6.3 Worked example: EOQ, EPQ and all-units quantity discounts

> [!example] Worked Example 6. Bearings EOQ, Machined Flange EPQ, and Quantity Discounts
> **(a) Classical EOQ.** A plant uses $D = 16{,}000$ ball bearings per year at PHP 40 each. Ordering cost is $S = \text{PHP } 600$ per order and annual carrying rate is $i = 25\%$. Find $Q^*$, orders per year, cycle length (365-day year), minimum variable cost $TC^*$, and the percentage cost penalty if management orders 2,000 bearings at a time.
>
> **(b) EPQ.** A machine shop produces flanges at $p = 250$ units/day against a steady demand of $D = 15{,}000$ units/year over 250 working days/year. Setup cost is $S = \text{PHP } 1{,}500$ and holding cost is $H = \text{PHP } 12/\text{unit-yr}$. Find $Q_p^*$, $I_{\max}$, run time $t_p$, cycle time $T$, and annual setup plus holding cost.
>
> **(c) Quantity discounts.** For another spare part ($D = 8{,}000/\text{yr}$, $S = \text{PHP } 350$, $i = 20\%$), the supplier quotes PHP 50.00 for 1 to 499 units, PHP 48.00 for 500 to 999 units, and PHP 46.50 for 1,000 or more units. Find the optimal order quantity and minimum total annual cost.
>
> **Basis.** Deterministic demand; no shortages. *(Heizer & Render, Ch. 12)*
>
> **Part (a) Classical EOQ**
>
> $H = i c = (0.25)(\text{PHP } 40/\text{unit}) = \text{PHP } 10.00/\text{unit-yr}$
>
> $Q^* = \sqrt{\dfrac{2(16{,}000)(600)}{10.00}} = \sqrt{1{,}920{,}000} = 1{,}385.64 \approx 1{,}386\ \text{units}$
>
> $N^* = \dfrac{16{,}000}{1{,}385.64} = 11.55\ \text{orders/yr}, \qquad T^* = \dfrac{365}{11.55} = 31.61\ \text{days}$
>
> $TC^* = \sqrt{2(16{,}000)(600)(10.00)} = \text{PHP } 13{,}856.41/\text{yr}$ (PHP 6,928.20 ordering + PHP 6,928.20 holding)
>
> At $Q = 2{,}000$ units:
>
> $TC(2{,}000) = \dfrac{16{,}000(600)}{2{,}000} + \dfrac{2{,}000(10.00)}{2} = 4{,}800 + 10{,}000 = \text{PHP } 14{,}800.00/\text{yr}$
>
> Penalty $= \dfrac{14{,}800.00 - 13{,}856.41}{13{,}856.41} \times 100\% = +6.81\%$ (even though $Q$ is 44.3% above $Q^*$).
>
> **Part (b) EPQ**
>
> $d = \dfrac{15{,}000\ \text{units/yr}}{250\ \text{days/yr}} = 60\ \text{units/day}, \qquad 1 - \dfrac{d}{p} = 1 - \dfrac{60}{250} = 0.760$
>
> $Q_p^* = \sqrt{\dfrac{2(15{,}000)(1{,}500)}{12(0.760)}} = \sqrt{\dfrac{45{,}000{,}000}{9.12}} = \sqrt{4{,}934{,}210.5} = 2{,}221.3 \approx 2{,}221\ \text{units}$
>
> $I_{\max} = 2{,}221.31(0.760) = 1{,}688.2 \approx 1{,}688\ \text{units}$
>
> $t_p = \dfrac{2{,}221.31}{250} = 8.89\ \text{days}, \qquad T = \dfrac{2{,}221.31}{60} = 37.02\ \text{days}$
>
> $TC_p^* = \sqrt{2(15{,}000)(1{,}500)(12)(0.760)} = \text{PHP } 20{,}258.33/\text{yr}$
>
> **Part (c) All-units quantity discounts**
>
> - **Tier 1 (PHP 50.00, 1 to 499):** $H = 0.20(50) = 10.00$; $Q_1^* = \sqrt{2(8{,}000)(350)/10} = 748.3$ (above 499, so Tier 1 is dominated; evaluated at 499 for reference: $TC = 400{,}000 + 5{,}611.22 + 2{,}495.00 = \text{PHP } 408{,}106.22$).
> - **Tier 2 (PHP 48.00, 500 to 999):** $H = 0.20(48) = 9.60$; $Q_2^* = \sqrt{5{,}600{,}000/9.60} = 763.8$ (feasible inside 500 to 999).
>   $TC_{\text{total}}(763.8) = 8{,}000(48) + \dfrac{8{,}000(350)}{763.8} + \dfrac{763.8(9.60)}{2} = 384{,}000 + 3{,}666.06 + 3{,}666.06 = \text{PHP } 391{,}332.12$
> - **Tier 3 (PHP 46.50, 1,000+):** $H = 0.20(46.50) = 9.30$; $Q_3^* = \sqrt{5{,}600{,}000/9.30} = 776.0$ (below 1,000 $\to$ raise to minimum $Q = 1{,}000$).
>   $TC_{\text{total}}(1{,}000) = 8{,}000(46.50) + \dfrac{8{,}000(350)}{1{,}000} + \dfrac{1{,}000(9.30)}{2} = 372{,}000 + 2{,}800.00 + 4{,}650.00 = \text{PHP } 379{,}450.00$
>
> > [!success] Answer
> > (a) **$Q^* = 1{,}386$ units**, 11.55 orders/yr, every 31.6 days, **$TC^* = \text{PHP } 13{,}856.41/\text{yr}$** (+6.81% at $Q = 2{,}000$). (b) **$Q_p^* = 2{,}221$ units**, **$I_{\max} = 1{,}688$ units**, run **8.9 days**, cycle **37.0 days**, **$TC_p^* = \text{PHP } 20{,}258.33/\text{yr}$**. (c) Order **1,000 units** at PHP 46.50 for minimum total annual cost of **PHP 379,450.00**.

![[proj-ops-eoq-06-eoq-epq-curves.webp|680]]
*Figure 6. Left: EOQ ordering, holding, and total variable cost curves for Worked Example 6a. Right: EPQ gradual build vs instantaneous receipt for Worked Example 6b.*

## 7. Stochastic inventory: reorder point, safety stock and ABC/MRP integration

EOQ determines **how much** to order; the **reorder point (ROP)** determines **when** to place the order. When daily demand $d$ and replenishment lead time $L$ are constant, the order is triggered exactly when on-hand stock falls to $\text{ROP} = dL$, so the new shipment arrives just as stock hits zero.

### 7.1 Stochastic demand, variable lead time and safety stock

In real plants, both daily usage and supplier delivery times fluctuate. Placing an order at $dL$ alone leaves a 50% chance of running out of stock before the truck arrives. To protect against stockouts, hold **safety stock ($SS$)** computed from the normal distribution in [[Probability & statistics]]:

> [!info] Reorder point and safety stock
> $$\text{ROP} = \bar{d}\bar{L} + SS, \qquad SS = Z \sigma_L$$
>
> where $Z$ corresponds to the target **cycle service level (CSL)** $= 1 - \alpha$ ($\alpha$ is the probability of a stockout during one replenishment cycle), and $\sigma_L$ is the standard deviation of demand during lead time:
> - **Variable demand ($\sigma_d$), constant lead time ($L$):** $\sigma_L = \sigma_d \sqrt{L}$
> - **Constant demand ($d$), variable lead time ($\sigma_{LT}$):** $\sigma_L = d\,\sigma_{LT}$
> - **Both demand and lead time variable (independent):** $\sigma_L = \sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}$
>
> *(Heizer & Render, Operations Management, Ch. 12; Stevenson, Ch. 13)*

Notice why $\sigma_L = \sigma_d \sqrt{L}$ carries a square root: daily demands are independent random variables, so their **variances** add over $L$ days ($\text{Var} = L\sigma_d^2$), and taking the square root gives $\sigma_d\sqrt{L}$. By contrast, lead-time variation $\sigma_{LT}$ multiplies average daily demand $d$ directly, which is why unreliable suppliers force much larger safety buffers than noisy daily demand.

Two closely related stochastic models appear on advanced engineering management exams:

- **Periodic-review ($P$-system):** Stock is counted every fixed review interval $OI$, so the order must cover demand over $OI + L$ days. Target inventory level: $T_{\text{target}} = \bar{d}(OI + L) + Z\sigma_d\sqrt{OI + L}$.
- **Single-period (Newsvendor) model:** For perishable items, seasonal goods, or one-time overhaul spares where leftover units are salvaged at a loss, let $C_u$ be the underage (shortage) cost per unit and $C_o$ be the overage (excess) cost per unit. Optimal stocking quantity $Q^*$ satisfies the **critical ratio**:
  $$P(\text{Demand} \le Q^*) = \frac{C_u}{C_u + C_o}$$

### 7.2 ABC/VED classification, MRP and JIT/Kanban

Not every part deserves continuous statistical tracking. **ABC analysis** ranks items by **annual usage value ($D \times c$)** rather than unit price or physical volume: Class A items (~10 to 20% of SKUs, ~70 to 80% of annual value) receive tight perpetual tracking and frequent cycle counts; Class C items (~50%+ of SKUs, ~5 to 10% of value) use simple two-bin control. In plant maintenance, **VED** (Vital, Essential, Desirable) pairs with ABC so a cheap PHP 50 gasket that halts a boiler is never under-stocked.

For **dependent-demand** components (subassemblies and raw materials tied to a Master Production Schedule), **MRP (Material Requirements Planning)** explodes the **Bill of Materials (BOM)** backward by lead time:

$$\text{Net Requirements} = \text{Gross Requirements} - \text{Scheduled Receipts} - \text{Projected On-Hand}$$

In repetitive **JIT / Lean** cells, pull production replaces forecast pushes with **Kanban** cards or containers. The required number of Kanban containers $N_k$ is:

> [!info] Kanban container sizing
> $$N_k = \left\lceil \frac{d L (1 + \alpha)}{C} \right\rceil$$
>
> where $d$ is demand rate (units/day), $L$ is replenishment lead time (days), $\alpha$ is the management safety factor (typically 0.05 to 0.20), and $C$ is the capacity of one standard container (units). Always round **up**.
>
> *(Heizer & Render, Operations Management, Ch. 16)*

> [!tip] Quick fact
> - Under variable daily demand and constant lead time $L$, safety stock scales with **$\sqrt{L}$**, not $L$.
> - **ABC** ranks by annual peso volume **$D \times c$**, never by unit count $D$ alone.
> - **Independent demand** $\to$ EOQ / ROP; **Dependent demand** $\to$ MRP / BOM explosion.

### 7.3 Worked example: stochastic ROP, safety stock and Kanban

> [!example] Worked Example 7. Mechanical Seal Safety Stock and Subassembly Kanban Sizing
> **(a) Variable demand, constant lead time.** A chemical plant consumes mechanical seals at an average rate of $\bar{d} = 50$ units/day with daily standard deviation $\sigma_d = 8$ units/day. Lead time is fixed at $L = 9$ days. Compute the safety stock and reorder point for 95% and 99% cycle service levels.
>
> **(b) Variable demand and variable lead time.** Recompute the 95% safety stock and reorder point if the supplier's lead time also varies with $\sigma_{LT} = 1.5$ days.
>
> **(c) Kanban sizing.** A lean pump-housing cell uses $d = 120$ housings/day with a replenishment lead time of $L = 1.5$ days, container capacity $C = 30$ housings, and a 15% safety factor ($\alpha = 0.15$). Find the required number of Kanban containers.
>
> **Basis.** Normally distributed lead-time demand; independent daily demand and lead time. *(Heizer & Render, Ch. 12 and Ch. 16)*
>
> **Part (a) Constant lead time ($L = 9$ days)**
>
> Mean lead-time demand: $\mu_L = \bar{d}L = (50\ \text{units/day})(9\ \text{days}) = 450\ \text{units}$
>
> Lead-time standard deviation: $\sigma_L = \sigma_d \sqrt{L} = 8\sqrt{9} = 24.00\ \text{units}$
>
> For 95% cycle service level ($Z_{0.95} = 1.645$):
>
> $SS_{95} = (1.645)(24.00) = 39.48\ \text{units} \approx 40\ \text{units}$
>
> $\text{ROP}_{95} = 450 + 39.48 = 489.48 \approx 490\ \text{units}$
>
> For 99% cycle service level ($Z_{0.99} = 2.326$):
>
> $SS_{99} = (2.326)(24.00) = 55.83\ \text{units} \approx 56\ \text{units}$
>
> $\text{ROP}_{99} = 450 + 55.83 = 505.83 \approx 506\ \text{units}$
>
> **Part (b) Variable demand and variable lead time ($\sigma_{LT} = 1.5$ days)**
>
> $\sigma_L = \sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2} = \sqrt{9(8^2) + (50^2)(1.5^2)} = \sqrt{576 + 5{,}625} = \sqrt{6{,}201} = 78.75\ \text{units}$
>
> $SS_{95} = (1.645)(78.75) = 129.53 \approx 130\ \text{units}$
>
> $\text{ROP}_{95} = 450 + 129.53 = 579.53 \approx 580\ \text{units}$
>
> Notice that lead-time variance ($5{,}625$) is nearly ten times larger than demand variance ($576$), more than tripling the required safety stock.
>
> **Part (c) Kanban containers**
>
> $N_k = \dfrac{d L (1 + \alpha)}{C} = \dfrac{(120\ \text{units/day})(1.5\ \text{days})(1 + 0.15)}{30\ \text{units/container}} = \dfrac{207}{30} = 6.90 \implies 7\ \text{containers}$
>
> > [!success] Answer
> > (a) At 95%: **$SS = 39.5$ (40 units)**, **$\text{ROP} = 489.5$ (490 units)**; at 99%: **$SS = 55.8$ (56 units)**, **$\text{ROP} = 505.8$ (506 units)**. (b) With variable lead time at 95%: **$SS = 129.5$ (130 units)**, **$\text{ROP} = 579.5$ (580 units)**. (c) Use **7 Kanban containers**.

![[proj-ops-eoq-07-rop-safety-normal.webp|680]]
*Figure 7. Left: inventory trajectory showing ROP, lead time $L = 9$ days, and safety stock buffer. Right: normal lead-time demand distribution for Worked Example 7a at 95% cycle service level.*

## 8. Self-checks

> [!question]- 1. An activity has $TF = 6$ days and $FF = 2$ days. If it slips by 4 days, does the project finish late? Does any immediate successor start late?
> > [!success]- Answer
> > The project does **not** finish late because $4 \le TF = 6$ days. However, at least one immediate successor is pushed past its earliest start by $4 - 2 = 2$ days (consuming 2 days of interfering float along that downstream chain).

> [!question]- 2. Two activities on a critical path have standard deviations $\sigma_1 = 3$ days and $\sigma_2 = 4$ days. Why is the combined standard deviation 5 days instead of 7 days?
> > [!success]- Answer
> > Independent random variables add **variances**, not standard deviations: $\sigma_T = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$ days. Extreme delays on independent tasks rarely coincide simultaneously.

> [!question]- 3. In a PERT network, an activity has $a = 4$, $m = 6$, and $b = 14$ days. Why is $t_e = 7.0$ days larger than the most likely time $m = 6$ days?
> > [!success]- Answer
> > Because the distribution is right-skewed ($b - m = 8 > m - a = 2$). The heavy pessimistic tail pulls the weighted mean $t_e = (a + 4m + b)/6$ above the mode $m$.

> [!question]- 4. During crashing, two parallel paths both become critical at $T = 18$ days. Activity X is on Path 1 only (slope PHP 15k/d), Activity Y is on Path 2 only (slope PHP 18k/d), and Activity Z is common to both paths (slope PHP 30k/d). Which option reduces $T$ to 17 days at lowest cost?
> > [!success]- Answer
> > Crash **Z** alone for **PHP 30k**. Crashing X alone leaves Path 2 at 18 days; crashing X and Y together costs $15 + 18 = \text{PHP } 33\text{k}$, which is more expensive than crashing common activity Z.

> [!question]- 5. A plant has design capacity 500 units/day, effective capacity 400 units/day, and actual output 360 units/day. Which is larger: utilization or efficiency?
> > [!success]- Answer
> > **Efficiency** ($360/400 = 90\%$) is larger than **utilization** ($360/500 = 72\%$), because effective capacity is always less than or equal to design capacity.

> [!question]- 6. If annual demand $D$ quadruples while ordering cost $S$ and holding cost $H$ remain constant, by what factor does the classical EOQ $Q^*$ change? What happens to the number of orders per year $N^*$?
> > [!success]- Answer
> > $Q^* = \sqrt{2DS/H}$ increases by $\sqrt{4} = \mathbf{2}$ (doubles). Since $N^* = D/Q^*$, the number of orders per year changes by $4/2 = \mathbf{2}$ (also doubles).

> [!question]- 7. Why is the EPQ lot size $Q_p^*$ larger than the classical EOQ $Q^*$ for the same $D$, $S$, and $H$?
> > [!success]- Answer
> > Because units are consumed at rate $d$ while they are being produced at rate $p$, peak inventory reaches only $Q_p(1 - d/p)$ instead of $Q_p$. That lowers the effective annual holding cost per unit by the factor $(1 - d/p)$, so the optimal batch size increases before holding cost matches setup cost.

> [!question]- 8. A seasonal spare part has a shortage cost $C_u = \text{PHP } 600$ per unit and an overage cost $C_o = \text{PHP } 200$ per unit. What cycle service level should management target?
> > [!success]- Answer
> > Critical ratio $P(\text{Demand} \le Q^*) = \dfrac{C_u}{C_u + C_o} = \dfrac{600}{600 + 200} = 0.75 = \mathbf{75\%}$ (corresponding to $Z = +0.6745$ for normal demand).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. CPM forward pass, backward pass and float
- **Spot it:** Activity table with single durations $d$ and predecessors; asks for project duration, critical path, ES/EF/LS/LF, or slack/float.
- **3-Minute Steps:**
  1. Sketch a quick AON box layout (left to right by predecessor layer).
  2. Forward pass: start at 0; at merges take **MAX** of predecessor EFs; $\text{EF} = \text{ES} + d$.
  3. Backward pass: start at $T = \max(\text{EF})$; at bursts take **MIN** of successor LSs; $\text{LS} = \text{LF} - d$.
  4. $TF = \text{LS} - \text{ES}$; activities with $TF = 0$ form the critical path. If asked for free float, $FF = \min(\text{successor ES}) - \text{EF}$.
- **Traps & conventions:** Using MIN on the forward pass or MAX on the backward pass; confusing "slack of an activity" (use $TF$) with free float.
- **Sanity check:** Sum of durations along the critical path must equal $T$ exactly, and $0 \le FF \le TF$ for every task.

### Pattern 2. PERT expected time, variance and completion probability
- **Spot it:** Three time estimates $(a, m, b)$ per activity; asks for $T_E$, $\sigma_T$, $P(T \le D)$, or deadline for $X\%$ confidence.
- **3-Minute Steps:**
  1. Compute $t_e = (a + 4m + b)/6$ and $\sigma^2 = ((b - a)/6)^2$ for each task.
  2. Sum $t_e$ along each path to identify the longest path $T_E$.
  3. Sum **variances** along the critical path only, then take $\sigma_T = \sqrt{\sum \sigma_i^2}$.
  4. Compute $Z = (D - T_E)/\sigma_T$ and read $\Phi(Z)$ (or invert $D = T_E + Z\sigma_T$).
- **Traps & conventions:** Adding $\sigma$ instead of $\sigma^2$; including non-critical activities in $\sigma_T^2$; forgetting that $Z < 0$ gives $P < 0.50$.
- **Sanity check:** $a \le t_e \le b$ always; $P(T \le T_E) = 50\%$.

### Pattern 3. Schedule crashing and least-cost duration
- **Spot it:** Table with Normal and Crash times/costs plus daily indirect cost or target deadline.
- **3-Minute Steps:**
  1. Compute cost slope $S_c = (C_c - C_n)/(t_n - t_c)$ and max crash days $t_n - t_c$ for each activity.
  2. Find normal path lengths and normal direct cost.
  3. Crash the cheapest critical activity 1 day at a time; check if any parallel path becomes critical.
  4. Once two paths are critical, compare common-activity slope vs sum of one activity per path. Stop for min cost when marginal crash cost $>$ daily indirect cost.
- **Traps & conventions:** Crashing a non-critical activity; crashing only one of two tied critical paths; exceeding $t_n - t_c$.
- **Sanity check:** Direct cost always increases monotonically as $T$ falls; indirect cost decreases linearly as $T$ falls.

### Pattern 4. Operations productivity, capacity and location crossover
- **Spot it:** Output/input ratios, design vs effective capacity, or fixed/variable costs for 2 to 3 sites.
- **3-Minute Steps:**
  1. For productivity, convert all inputs to a single currency for multifactor $P_{\text{MF}}$.
  2. For capacity: $U = \text{Actual}/\text{Design}$, $E = \text{Actual}/\text{Effective}$, $\text{Expected} = \text{Effective} \times E$.
  3. For location crossover: $Q^* = (F_2 - F_1)/(v_1 - v_2)$; test $TC = F + vQ$ at the target volume.
- **Traps & conventions:** Multiplying design capacity by efficiency; flipping the sign in the crossover denominator.
- **Sanity check:** $E \ge U$ always; the site with highest fixed cost $F$ must have the lowest variable cost $v$ to be competitive at high volume.

### Pattern 5. Assembly-line balancing and Johnson's rule
- **Spot it:** Available minutes/day + daily demand + task precedence table, or $n$ jobs on 2 machines in sequence.
- **3-Minute Steps:**
  1. Line balance: $CT = \text{Available Time}/D$; $N_{\min} = \lceil \sum t_i / CT \rceil$; $\eta = \sum t_i / (N \cdot CT)$.
  2. Johnson's Rule: find smallest time across both columns; if M1 put at front, if M2 put at back; cross out job and repeat; build M1/M2 start-end table to read makespan.
- **Traps & conventions:** Rounding $N_{\min}$ down instead of up; putting a Machine 2 minimum at the front of the Johnson sequence; mixing hours and minutes in $CT$.
- **Sanity check:** Every station load $\le CT$; makespan $\ge \max(\sum M_1, \sum M_2)$.

### Pattern 6. EOQ, EPQ and all-units quantity discounts
- **Spot it:** Annual demand $D$, ordering/setup cost $S$, holding cost $H$ (or $i$ and $c$), optional production rate $p$ or price tiers.
- **3-Minute Steps:**
  1. Confirm $D$ and $H$ are both **annual** (if given monthly or daily, convert first).
  2. Classical EOQ: $Q^* = \sqrt{2DS/H}$, $TC^* = \sqrt{2DSH}$.
  3. EPQ: divide $H$ inside the radical by $(1 - d/p)$ where $d$ and $p$ share the same time unit.
  4. Discounts: compute $Q^*$ per tier with $H = ic$; raise below-range $Q^*$ to the tier minimum; compare $Dc + DS/Q + QH/2$.
- **Traps & conventions:** Mixing daily $d$ with annual $D$ inside the radical; omitting purchase cost $Dc$ in quantity-discount comparisons.
- **Sanity check:** At pure EOQ, check that $DS/Q^* = Q^*H/2$ exactly.

### Pattern 7. Stochastic ROP, safety stock and Kanban
- **Spot it:** Daily demand $\bar{d}$, $\sigma_d$, lead time $L$ (optional $\sigma_{LT}$), service level %, or Kanban container count.
- **3-Minute Steps:**
  1. Convert service level % to $Z$ (90% = 1.282, 95% = 1.645, 99% = 2.326).
  2. Compute $\sigma_L$: $\sigma_d\sqrt{L}$ (fixed $L$), $d\sigma_{LT}$ (fixed $d$), or $\sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}$ (both variable).
  3. $SS = Z\sigma_L$ and $\text{ROP} = \bar{d}\bar{L} + SS$.
  4. Kanban: $N_k = \lceil dL(1 + \alpha)/C \rceil$.
- **Traps & conventions:** Multiplying $\sigma_d$ by $L$ instead of $\sqrt{L}$; forgetting to round Kanban containers up.
- **Sanity check:** $\text{ROP} > \bar{d}\bar{L}$ for any service level above 50%.

## Appendix A. Formula sheet

### Project scheduling (CPM, PERT and crashing)

| Quantity | Formula | Units / Notes |
|---|---|---|
| Forward pass | $\text{ES}_j = \max(\text{EF}_{\text{pred}}),\ \text{EF}_j = \text{ES}_j + d_j$ | time units |
| Backward pass | $\text{LF}_i = \min(\text{LS}_{\text{succ}}),\ \text{LS}_i = \text{LF}_i - d_i$ | time units |
| Total float | $TF = \text{LS} - \text{ES} = \text{LF} - \text{EF}$ | time units; 0 on CP |
| Free float | $FF = \min(\text{ES}_{\text{succ}}) - \text{EF}$ | time units; $FF \le TF$ |
| Interfering float | $INTF = TF - FF$ | time units |
| Independent float | $IF = \max(0,\ \min(\text{ES}_{\text{succ}}) - \max(\text{LF}_{\text{pred}}) - d)$ | $0 \le IF \le FF \le TF$ |
| PERT expected time | $t_e = (a + 4m + b)/6$ | time units |
| PERT variance | $\sigma^2 = ((b - a)/6)^2$ | $\text{time}^2$ |
| Critical-path std dev | $\sigma_T = \sqrt{\sum_{i \in \text{CP}} \sigma_i^2}$ | time units |
| Completion $Z$-score | $Z = (D - T_E)/\sigma_T$ | dimensionless |
| Cost slope (crashing) | $S_c = (C_c - C_n)/(t_n - t_c)$ | currency / time |

### Operations, location and sequencing

| Quantity | Formula | Units / Notes |
|---|---|---|
| Multifactor productivity | $P_{\text{MF}} = \text{Output} / \sum \text{Inputs}$ | dimensionless (currency/currency) |
| Utilization | $U = \text{Actual Output} / \text{Design Capacity}$ | ratio or % |
| Efficiency | $E = \text{Actual Output} / \text{Effective Capacity}$ | ratio or %; $E \ge U$ |
| Break-even volume | $Q_{\text{BE}} = F / (P - v)$ | units/period |
| Location crossover | $Q_{ij}^* = (F_j - F_i) / (v_i - v_j)$ | units/period |
| Center of gravity | $\bar{x} = \sum w_i x_i / \sum w_i,\ \bar{y} = \sum w_i y_i / \sum w_i$ | coordinate units |
| Line cycle time | $CT = \text{Available Time} / D$ | min/unit |
| Minimum stations | $N_{\min} = \lceil \sum t_i / CT \rceil$ | integer (round up) |
| Line efficiency | $\eta_{\text{line}} = \sum t_i / (N \cdot CT)$ | ratio or % |
| Little's Law | $L = \lambda W$ ($\text{WIP} = \text{Throughput} \times \text{Flow Time}$) | units |

### Inventory control (EOQ, EPQ, ROP and Kanban)

| Quantity | Formula | Units / Notes |
|---|---|---|
| Classical EOQ | $Q^* = \sqrt{2DS / H}$ | units; $H = ic$ |
| EOQ minimum var. cost | $TC^* = \sqrt{2DSH}$ | currency/yr |
| EOQ sensitivity ratio | $TC(kQ^*)/TC^* = \frac{1}{2}(k + 1/k)$ | dimensionless |
| EPQ production lot | $Q_p^* = \sqrt{2DS / [H(1 - d/p)]}$ | units; $p > d$ |
| EPQ maximum stock | $I_{\max} = Q_p^*(1 - d/p)$ | units |
| Reorder point (general) | $\text{ROP} = \bar{d}\bar{L} + Z\sigma_L$ | units |
| $\sigma_L$ (var. demand only) | $\sigma_L = \sigma_d \sqrt{L}$ | units |
| $\sigma_L$ (both variable) | $\sigma_L = \sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}$ | units |
| Newsvendor critical ratio | $P(\text{Demand} \le Q^*) = C_u / (C_u + C_o)$ | probability |
| Kanban containers | $N_k = \lceil dL(1 + \alpha) / C \rceil$ | integer (round up) |

## Appendix B. Board traps

1. **Longest vs shortest path in CPM:** The critical path is the **longest** path through the network, never the shortest. Every path must finish before the project finishes.
2. **Forward MAX vs Backward MIN:** Mixing up MAX on merge nodes and MIN on burst nodes corrupts every float downstream.
3. **Total float vs Free float:** Consuming an activity's total float preserves the project end date but still delays immediate successors whenever $FF < TF$.
4. **Adding PERT standard deviations:** Never compute $\sigma_T = \sum \sigma_i$; always sum **variances** ($\sigma_i^2$) along the critical path and take the square root last.
5. **Including non-critical variances in PERT:** Standard PERT uses only the activities on the critical path to compute $\sigma_T^2$.
6. **Probability at $T_E$:** A target deadline equal to $T_E$ gives $Z = 0$, which corresponds to a **50%** chance of on-time completion.
7. **Crashing one of two critical paths:** When two parallel paths tie at the maximum duration, crashing only one path leaves project duration unchanged.
8. **Utilization vs efficiency denominator:** Utilization divides actual output by **design** capacity; efficiency divides by **effective** capacity.
9. **Rounding $N_{\min}$ or $N_k$ down:** Theoretical minimum stations in line balancing and Kanban container counts always round **up** ($\lceil \cdot \rceil$).
10. **Unit mismatch in EOQ and EPQ:** $D$ and $H$ must share the same period (both annual), and $d$ and $p$ in $(1 - d/p)$ must share the same period (both daily or both annual).
11. **Forgetting purchase cost $Dc$ in quantity discounts:** When unit price changes by tier, comparing only $DS/Q + QH/2$ picks the wrong tier.
12. **Holding cost $H$ in percentage form:** When carrying cost is stated as a percentage $i$ (such as 25%), multiply by unit cost $c$ ($H = ic$) before substituting into EOQ.
13. **Linear lead-time scaling in safety stock:** Under constant lead time $L$ and variable daily demand $\sigma_d$, lead-time standard deviation is $\sigma_d\sqrt{L}$, not $\sigma_d L$.
14. **ABC ranking by volume instead of value:** A high-quantity cheap bolt can still be Class C; ABC always ranks by annual usage value $D \times c$.

## Appendix C. Source index

### Source mapping

| Source | Chapters / Scope Used | Sections in this Pack |
|---|---|---|
| Heizer & Render, *Operations Management* | Ch. 1 (Productivity), Ch. 3 (Project Management: CPM, PERT, Crashing), Ch. 7S (Capacity), Ch. 8 (Location), Ch. 9 (Layout & Line Balancing), Ch. 12 (Inventory Management: EOQ, EPQ, Discounts, ROP), Ch. 15 (Short-Term Scheduling & Johnson's Rule), Ch. 16 (JIT & Kanban) | Sections 1 to 7 |
| Stevenson, *Operations Management* | Ch. 13 (Inventory Management & Newsvendor), Ch. 16 (Scheduling & Little's Law), Ch. 17 (Project Management: CPM/PERT) | Sections 1, 2, 5, 6, 7 |
| Morse & Babcock, *Managing Engineering and Technology* | Ch. 12 (Project Planning, Network Float Types, Crashing) | Sections 1, 3 |
| PMI, *PMBOK Guide* | Schedule Management (AON, FS/SS/FF/SF, Resource Smoothing vs Leveling) | Sections 1, 3 |
| [[Controlling and Project Management]] | Prerequisite notation and introductory CPM/PERT/Crashing framework | Sections 1, 2, 3 |
| [[Probability & statistics]] | Prerequisite random variables, variance of independent sums, CLT, standard normal $Z$-table | Sections 2, 7 |
| [[Managing Engineering Operations and Innovation]] | Sibling operations and inventory notation alignment | Sections 4, 5, 6, 7 |

### Figure specifications (`Images/`)

| Figure | File (`Images/`) | Section | Description / Data Basis |
|---|---|---|---|
| Figure 1 | `proj-ops-eoq-01-cpm-aon-network.webp` | Section 1 | Six-cell AON network of the 9-activity plant overhaul (Worked Example 1) with critical path A-B-D-G-I highlighted. |
| Figure 2 | `proj-ops-eoq-02-pert-normal-risk.webp` | Section 2 | Two-panel PERT plot: right-skewed beta density of Activity B and normal completion curve for Worked Example 2. |
| Figure 3 | `proj-ops-eoq-03-crashing-cost-curves.webp` | Section 3 | Direct, indirect, and total project cost vs duration for Worked Example 3 with the least-cost optimum at 18 days. |
| Figure 4 | `proj-ops-eoq-04-location-crossover.webp` | Section 4 | Three-site cost-volume crossover curves (Sites A, B, C) for Worked Example 4 with optimal regions marked. |
| Figure 5 | `proj-ops-eoq-05-johnson-gantt.webp` | Section 5 | Two-panel operations chart: 4-station assembly-line balance and 2-machine Johnson's Rule Gantt chart (Worked Example 5). |
| Figure 6 | `proj-ops-eoq-06-eoq-epq-curves.webp` | Section 6 | Two-panel inventory plot: EOQ cost trade-off curves (Ex. 6a) and EPQ gradual build vs instantaneous receipt (Ex. 6b). |
| Figure 7 | `proj-ops-eoq-07-rop-safety-normal.webp` | Section 7 | Two-panel stochastic inventory plot: ROP trajectory with safety stock buffer and lead-time demand normal curve (Ex. 7a). |
