---
type: drill-set
generated: drill_to_md
drill: emgmt-managing-engineering-operations-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Managing Engineering Operations and Innovation"
companion: "[[Managing Engineering Operations and Innovation - Reviewer]]"
tags:
  - drill
---
# Managing Engineering Operations and Innovation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Managing Engineering Operations and Innovation - Reviewer]].

## Formulas from memory

> [!question]- EOI1F1. Partial productivity, multifactor productivity, and productivity growth
> $$P = \frac{\text{output}}{\text{input}}, \quad P_{\text{MF}} = \frac{\text{output value}}{\text{total input cost}}, \quad \text{Growth} = \frac{P_2 - P_1}{P_1}$$ Use constant prices when comparing periods.

> [!question]- EOI1F2. Capacity utilization and capacity efficiency
> $$\text{Utilization} = \frac{\text{actual output}}{\text{design capacity}}, \quad \text{Efficiency} = \frac{\text{actual output}}{\text{effective capacity}}$$ Efficiency is greater than or equal to utilization when effective capacity is at most design capacity.

> [!question]- EOI1F3. Assembly line balancing: cycle time, minimum stations, and line efficiency
> $$CT = \frac{\text{available time}}{\text{demand}}, \quad N_{\min} = \left\lceil \frac{\sum t}{CT} \right\rceil, \quad \text{Efficiency} = \frac{\sum t}{N \, CT}$$ where $N$ is the actual number of workstations.

> [!question]- EOI1F4. Cost-volume crossover quantity between two facility sites $i$ and $j$
> $$Q^* = \frac{F_j - F_i}{v_i - v_j}$$ from equating $TC = F + vQ$, with $F$ fixed cost (PHP) and $v$ variable cost per unit (PHP/unit).

> [!question]- EOI1F5. Economic Order Quantity ($Q^*$), optimal annual ordering plus holding cost ($TC^*$), and cost ratio at $kQ^*$
> $$Q^* = \sqrt{\frac{2DS}{H}}, \quad TC^* = \sqrt{2DSH}, \quad \frac{TC(kQ^*)}{TC^*} = \frac{1}{2}\left(k + \frac{1}{k}\right)$$ with annual demand $D$, ordering cost $S$, and annual holding cost $H = ic$.

> [!question]- EOI1F6. Economic Production Quantity ($Q_p^*$), maximum inventory ($I_{\max}$), and optimal annual cost ($TC$)
> $$Q_p^* = \sqrt{\frac{2DS}{H(1 - d/p)}}, \quad I_{\max} = Q_p^*\left(1 - \frac{d}{p}\right), \quad TC = \sqrt{2DSH(1 - d/p)}$$ where $d$ is daily usage rate and $p$ is daily production rate ($p > d$).

> [!question]- EOI1F7. Reorder point (ROP) and safety stock ($SS$) for constant and variable lead time
> $$\text{ROP} = dL + SS, \quad SS = z\sigma_L$$ where $\sigma_L = \sigma_d\sqrt{L}$ for constant lead time $L$, and $\sigma_L = \sqrt{L\sigma_d^2 + d^2\sigma_{LT}^2}$ when both demand and lead time vary.

> [!question]- EOI1F8. Kanban container count ($k$) and takt time
> $$k = \frac{DL(1 + \alpha)}{C} \text{ (rounded up)}, \quad \text{Takt time} = \frac{\text{available time}}{\text{demand}}$$ where $D$ is usage rate, $L$ is replenishment time, $\alpha$ is the safety factor, and $C$ is container capacity.

> [!question]- EOI1F9. $\bar{x}$ and $R$ control-chart limits and process standard deviation estimate $\hat{\sigma}$
> $$\bar{x}\text{: } \bar{\bar{x}} \pm A_2\bar{R}, \quad R\text{: } UCL_R = D_4\bar{R}, \ LCL_R = D_3\bar{R}, \quad \hat{\sigma} = \frac{\bar{R}}{d_2}$$ For $p$ charts: $\bar{p} \pm 3\sqrt{\bar{p}(1 - \bar{p})/n}$ (floor negative LCL at 0).

> [!question]- EOI1F10. Process capability indices $C_p$ and $C_{pk}$, plus DPMO and RTY
> $$C_p = \frac{USL - LSL}{6\sigma}, \quad C_{pk} = \min\left(\frac{USL - \mu}{3\sigma}, \frac{\mu - LSL}{3\sigma}\right)$$ $$\text{DPMO} = \frac{\text{defects}}{\text{units} \times \text{opportunities}} \times 10^6, \quad RTY = \prod y_i$$

> [!question]- EOI1F11. Exponential reliability $R(t)$, MTBF, Weibull $R(t)$, and series, parallel, 2-out-of-3, and standby system reliability
> $$R(t) = e^{-\lambda t}, \quad \text{MTBF} = \frac{1}{\lambda}, \quad R_{\text{Weibull}}(t) = \exp\left[-\left(\frac{t}{\eta}\right)^\beta\right]$$ Series: $R_s = \prod R_i$; parallel: $R_p = 1 - \prod(1 - R_i)$; 2-of-3: $3R^2 - 2R^3$; standby pair: $e^{-\lambda t}(1 + \lambda t)$.

> [!question]- EOI1F12. Availability ($A$), Overall Equipment Effectiveness (OEE), and Expected Commercial Value (ECV)
> $$A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}, \quad \text{OEE} = A \times P \times Q, \quad \text{ECV} = [(PV \cdot P_c - C)P_t] - D$$ where $P_t$ is technical success probability, $P_c$ is commercial success probability, $C$ is launch cost, and $D$ is development cost.


## Problems with fresh numbers

### EOI1P1

A plant sells a machined part at PHP 110 per unit in both months. In Month 1, it makes 8400 units using 1700 labor-hours at PHP 220/h, materials of PHP 300000, and energy/overhead of PHP 132000. In Month 2, it makes 9744 units using 1649 labor-hours at the same wage, materials of PHP 342000, and energy/overhead of PHP 134640.

> [!question]- Part 1. Find the growth in labor productivity in percent (use a minus sign if it decreased).
> **Hint**
>
> $P_{\text{lab}} = \text{units}/\text{labor-hours}$ and growth $= (P_2 - P_1)/P_1 \times 100\%$.
>
> **Work**
>
> $P_{\text{lab},1} = 8400/1700 = 4.9412$ units/h, $P_{\text{lab},2} = 9744/1649 = 5.9090$ units/h. Growth $= (5.9090 - 4.9412)/4.9412 \times 100\% = 19.59\%$.
>
> **Answer:** $Labor growth = 19.59$ %

> [!question]- Part 2. Find the growth in multifactor productivity in percent (use constant prices).
> **Hint**
>
> $P_{\text{MF}} = (\text{units} \times \text{price})/(\text{labor} + \text{materials} + \text{overhead})$.
>
> **Work**
>
> Month 1: $P_{\text{MF},1} = 924000/806000 = 1.1464$. Month 2: $P_{\text{MF},2} = 1071840/839420 = 1.2769$. Growth $= (1.2769 - 1.1464)/1.1464 \times 100\% = 11.38\%$.
>
> **Answer:** $Multifactor growth = 11.38$ %

### EOI1P2

A factory uses 15000 units per year of a bearing costing PHP 40 each. Placing an order costs PHP 900, and annual holding cost is 25% of unit cost.

> [!question]- Part 1. Find the economic order quantity $Q^*$ in units.
> **Hint**
>
> Compute $H = i c$, then $Q^* = \sqrt{2DS/H}$.
>
> **Work**
>
> $H = (25/100)(40) = \text{PHP } 10.00$/unit-yr. $Q^* = \sqrt{2(15000)(900)/10.00} = 1,643.2$ units.
>
> **Answer:** $Q* = 1,643.2$ units

> [!question]- Part 2. Find the number of orders per year $N$ and the minimum annual ordering plus holding cost $TC^*$ in PHP.
> **Hint**
>
> $N = D/Q^*$ and $TC^* = \sqrt{2DSH}$.
>
> **Work**
>
> $N = 15000/1,643.2 = 9.13$ orders/yr; $TC^* = \sqrt{2(15000)(900)(10.00)} = \text{PHP } 16,431.68$.
>
> **Answer:** $N = 9.129$ orders/yr; $TC* = 16,431.68$ PHP

### EOI1P3

A machine shop manufactures a bracket in-house with annual demand of 29000 units over 300 working days per year. The machine produces at 420 units per day. Setup cost is PHP 1200 per run and holding cost is PHP 5 per unit-year.

> [!question]- Part 1. Find the economic production lot size $Q_p^*$ in units.
> **Hint**
>
> Find $d = D/\text{days}$, then $Q_p^* = \sqrt{2DS/[H(1 - d/p)]}$.
>
> **Work**
>
> $d = 29000/300 = 96.67$ units/day, $1 - d/p = 0.7698$. $Q_p^* = \sqrt{2(29000)(1200)/[5(0.7698)]} = 4,252.3$ units.
>
> **Answer:** $Qp* = 4,252.3$ units

> [!question]- Part 2. Find the maximum inventory level $I_{\max}$ (units) and the minimum annual setup plus holding cost $TC$ (PHP).
> **Hint**
>
> $I_{\max} = Q_p^*(1 - d/p)$ and $TC = \sqrt{2DSH(1 - d/p)}$.
>
> **Work**
>
> $I_{\max} = 4,252.3(0.7698) = 3,273.6$ units; $TC = \sqrt{2(29000)(1200)(5)(0.7698)} = \text{PHP } 16,367.80$.
>
> **Answer:** $Imax = 3,273.6$ units; $TC = 16,367.80$ PHP

### EOI1P4

Daily demand for a spare seal averages 75 units/day with standard deviation $\sigma_d = 14$ units/day. Mean replenishment lead time is 10 days. Use service-level factor $z = 1.2816$.

> [!question]- Part 1. Find the safety stock $SS$ and reorder point ROP when lead time is constant.
> **Hint**
>
> $\sigma_L = \sigma_d\sqrt{L}$, $SS = z\sigma_L$, and $\text{ROP} = dL + SS$.
>
> **Work**
>
> $dL = (75)(10) = 750$ units; $\sigma_L = 14\sqrt{10} = 44.27$; $SS = (1.2816)(44.27) = 56.74$; $\text{ROP} = 750 + 56.74 = 806.74$ units.
>
> **Answer:** $SS = 56.74$ units; $ROP (const L) = 806.7$ units

> [!question]- Part 2. If lead time also varies with $\sigma_{LT} = 2.5$ days, find the new reorder point ROP.
> **Hint**
>
> $\sigma_L = \sqrt{L\sigma_d^2 + d^2\sigma_{LT}^2}$, then $\text{ROP} = dL + z\sigma_L$.
>
> **Work**
>
> $\sigma_L = \sqrt{10(14)^2 + (75)^2(2.5)^2} = 192.66$; $SS = (1.2816)(192.66) = 246.91$; $\text{ROP} = 750 + 246.91 = 996.91$ units.
>
> **Answer:** $ROP (var L) = 996.9$ units

### EOI1P5

A shaft journal specified at $30.00 \pm 0.10$ mm is monitored using subgroups of size $n = 5$ ($A_2 = 0.577$, $d_2 = 2.326$). A stable process gives grand mean $\bar{\bar{x}} = 29.985$ mm and mean range $\bar{R} = 0.0560$ mm.

> [!question]- Part 1. Find the $\bar{x}$ chart upper and lower control limits in mm.
> **Hint**
>
> $UCL_{\bar{x}} = \bar{\bar{x}} + A_2\bar{R}$ and $LCL_{\bar{x}} = \bar{\bar{x}} - A_2\bar{R}$.
>
> **Work**
>
> $UCL_{\bar{x}} = 29.985 + 0.577(0.0560) = 30.0173$ mm; $LCL_{\bar{x}} = 29.985 - 0.577(0.0560) = 29.9527$ mm.
>
> **Answer:** $UCL_xbar = 30.0173$ mm; $LCL_xbar = 29.9527$ mm

> [!question]- Part 2. Using $\hat{\sigma} = \bar{R}/d_2$, find the process capability indices $C_p$ and $C_{pk}$.
> **Hint**
>
> $C_p = (USL - LSL)/(6\hat{\sigma})$ and $C_{pk} = \min[(USL - \mu)/(3\hat{\sigma}), (\mu - LSL)/(3\hat{\sigma})]$.
>
> **Work**
>
> $\hat{\sigma} = 0.0560/2.326 = 0.02408$ mm. $C_p = (30.10 - 29.90)/(6 \times 0.02408) = 1.385$. $C_{pu} = 1.592$, $C_{pl} = 1.177$, so $C_{pk} = 1.177$.
>
> **Answer:** $Cp = 1.385$; $Cpk = 1.177$

### EOI1P6

(a) A centrifugal pump has a constant failure rate $\lambda = 0.00030$ per hour. (b) A separate pumping skid consists of subsystem A ($R_A = 0.95$) in series with a parallel pair B ($R_B = 0.88$) and C ($R_C = 0.82$), followed in series by subsystem D ($R_D = 0.93$).

> [!question]- Part 1. For the pump in (a), find the MTBF (hours) and reliability $R(1200)$ at $t = 1200$ h.
> **Hint**
>
> $\text{MTBF} = 1/\lambda$ and $R(t) = e^{-\lambda t}$.
>
> **Work**
>
> $\text{MTBF} = 1/0.00030 = 3,333.3$ h; $R(1200) = e^{-(0.00030)(1200)} = 0.6977$.
>
> **Answer:** $MTBF = 3,333.3$ h; $R(t) = 0.6977$

> [!question]- Part 2. For the mixed system in (b), find the overall system reliability $R_{\text{sys}}$.
> **Hint**
>
> Collapse the parallel pair first: $R_{BC} = 1 - (1 - R_B)(1 - R_C)$, then multiply $R_A R_{BC} R_D$.
>
> **Work**
>
> $R_{BC} = 1 - (1 - 0.88)(1 - 0.82) = 0.9784$; $R_{\text{sys}} = (0.95)(0.9784)(0.93) = 0.8644$.
>
> **Answer:** $R_sys = 0.8644$

### EOI1P7

(a) A CNC cell has planned production time of 600 min, unplanned downtime of 50 min, ideal cycle time of 0.50 min/unit, total output of 968 units, and 881 good units. (b) Another machine has $\text{MTBF} = 750$ h and $\text{MTTR} = 12$ h over an 8,760 h year.

> [!question]- Part 1. Find the Overall Equipment Effectiveness (OEE) of the CNC cell in percent.
> **Hint**
>
> $A = (T_{\text{plan}} - T_{\text{down}})/T_{\text{plan}}$, $P = t_{\text{ideal}} N_{\text{tot}}/T_{\text{op}}$, $Q = N_{\text{good}}/N_{\text{tot}}$, $\text{OEE} = A \times P \times Q$.
>
> **Work**
>
> $T_{\text{op}} = 550$ min; $A = 550/600 = 0.9167$; $P = (0.50)(968)/550 = 0.8800$; $Q = 881/968 = 0.9101$; $\text{OEE} = 73.42\%$.
>
> **Answer:** $OEE = 73.42$ %

> [!question]- Part 2. For the machine in (b), find its steady-state availability and expected annual downtime in hours.
> **Hint**
>
> $A = \text{MTBF}/(\text{MTBF} + \text{MTTR})$ and annual downtime $= 8760(1 - A)$.
>
> **Work**
>
> $A = 750/(750 + 12) = 0.9843$; downtime $= 8760(1 - 0.9843) = 138.0$ h/yr.
>
> **Answer:** $Availability = 0.9843$; $Downtime = 138.0$ h/yr

### EOI1P8

An R&D project requires development cost $D = \text{PHP } 1.4$ million. If it succeeds technically ($P_t = 0.45$), commercial launch costs $C = \text{PHP } 1.5$ million. If the launch succeeds commercially ($P_c = 0.40$), the present value of earnings is $PV = \text{PHP } 16.0$ million. Separately, the firm spends PHP 168 million on R&D against annual sales of PHP 2250 million.

> [!question]- Part 1. Find the Expected Commercial Value (ECV) in PHP million (include a minus sign if negative).
> **Hint**
>
> $\text{ECV} = [(PV \cdot P_c - C)P_t] - D$.
>
> **Work**
>
> $\text{ECV} = [(16.0 \times 0.40 - 1.5)(0.45)] - 1.4 = \text{PHP } 0.81$ million.
>
> **Answer:** $ECV = 0.8050$ PHP M

> [!question]- Part 2. Find the firm's R&D intensity in percent.
> **Hint**
>
> $\text{R\&D intensity} = (\text{R\&D spending}/\text{sales}) \times 100\%$.
>
> **Work**
>
> $\text{R\&D intensity} = (168/2250) \times 100\% = 7.47\%$.
>
> **Answer:** $R&D intensity = 7.467$ %


## Terms

> [!question]- EOI1T1. Three decision horizons of operations management
> **Strategic** (capacity, location, process, layout), **tactical** (aggregate plan, inventory policy, workforce), and **operational** (scheduling, control).

> [!question]- EOI1T2. Four basic facility layouts and when each is used
> **Process** (low volume, high variety; flexible, high WIP), **product/line** (high volume, low variety; low unit cost), **cellular** (part families via group technology; short flow), and **fixed-position** (large stationary product like a ship or bridge).

> [!question]- EOI1T3. Level strategy vs. chase strategy in aggregate planning
> **Level** holds output constant and uses inventory to absorb demand swings (holding cost). **Chase** matches output to demand by hiring and laying off workers (workforce-change cost).

> [!question]- EOI1T4. Independent vs. dependent demand and ABC vs. VED classification
> **Independent demand** (finished goods, spares) uses EOQ/ROP; **dependent demand** (components) uses MRP. **ABC** ranks items by annual usage value ($D \times c$; class A is ~10-20% of items, 65-80% of value); **VED** ranks spares by criticality (Vital, Essential, Desirable).

> [!question]- EOI1T5. MRP inputs, low-level coding, MRP II, and ERP
> **MRP** is a push system taking the Master Production Schedule (MPS), Bill of Materials (BOM), and inventory records to output planned order releases. **Low-level coding** assigns a component its lowest BOM level so demands sum before netting. **MRP II** adds capacity and money; **ERP** integrates finance, purchasing, and sales.

> [!question]- EOI1T6. Seven wastes (muda) and core JIT/lean tools
> **Seven wastes:** overproduction, waiting, transportation, over-processing, inventory, motion, defects. Tools: **kanban** (pull card), **heijunka** (level schedule), **jidoka** (stop on defect), **poka-yoke** (mistake-proofing), **SMED** (fast changeover), **andon** (stop signal), **kaizen** (continuous improvement), and **5S** (sort, set in order, shine, standardize, sustain).

> [!question]- EOI1T7. Signature contributions of Shewhart, Deming, Juran, Crosby, Ishikawa, Taguchi, and Shingo
> **Shewhart:** control charts (1924). **Deming:** 14 points, PDCA, variation. **Juran:** fitness for use, quality trilogy, Pareto vital few. **Crosby:** zero defects, conformance, Quality Is Free. **Ishikawa:** quality circles, fishbone diagram. **Taguchi:** quadratic loss function $L = k(y - m)^2$. **Shingo:** poka-yoke and SMED.

> [!question]- EOI1T8. Four categories of Cost of Quality (COQ) and conformance vs. nonconformance
> **Conformance costs:** prevention (training, planning) and appraisal (inspection, testing). **Nonconformance costs:** internal failure (scrap, rework before shipment) and external failure (warranty, returns, recalls).

> [!question]- EOI1T9. Seven basic quality tools and the 6 M's of a fishbone diagram
> **Seven tools:** check sheet, histogram, Pareto chart, cause-and-effect (fishbone) diagram, scatter diagram, control chart, and flow chart (or stratification). **6 M's:** machine, method, material, man, measurement, mother nature (environment).

> [!question]- EOI1T10. Six Sigma target (DPMO), DMAIC vs. DMADV, and FMEA RPN
> **Six Sigma** targets at most **3.4 DPMO** (including a $1.5\sigma$ mean shift). **DMAIC** (define, measure, analyze, improve, control) improves existing processes; **DMADV** designs new ones. **FMEA** ranks failure modes by $RPN = \text{Severity} \times \text{Occurrence} \times \text{Detection}$ (1 to 10 each).

> [!question]- EOI1T11. Five maintenance strategies (breakdown, preventive, predictive, RCM, TPM)
> **Breakdown** runs to failure; **preventive** acts on calendar/hours for wear-out items; **predictive** monitors condition (vibration, oil, thermography); **RCM** bases tasks on failure consequence; **TPM** involves operators in routine care targeting zero breakdowns, defects, and accidents.

> [!question]- EOI1T12. Invention vs. innovation, Rogers' adopter shares, and RA 8293 IP terms
> **Invention** is a new idea; **innovation** is its first commercial use. **Rogers' shares:** innovators 2.5%, early adopters 13.5%, early majority 34%, late majority 34%, laggards 16%. **RA 8293 terms:** patent 20 y, utility model 7 y, industrial design 5+5+5 y (15 y max), trademark 10 y (renewable), copyright life + 50 y (applied art 25 y).


## Theory check

> [!question]- EOI1C1. If annual demand $D$ doubles in an EOQ model with $S$ and $H$ unchanged, by what factor do $Q^*$, orders per year $N$, and $TC^*$ change?
> All three increase by $\sqrt{2}$ (about 41.4%), not by 2: $Q^* = \sqrt{2DS/H} \propto \sqrt{D}$, $N = D/Q^* \propto \sqrt{D}$, and $TC^* = \sqrt{2DSH} \propto \sqrt{D}$.

> [!question]- EOI1C2. At a plant's current order quantity, annual holding cost is PHP 6,000 and annual ordering cost is PHP 3,000. Is the order quantity too large or too small?
> **Too large.** At the EOQ, annual holding cost equals annual ordering cost. Because holding cost exceeds ordering cost, the firm should reduce $Q$.

> [!question]- EOI1C3. Why does safety stock for a 16-day constant lead time equal 4 times (not 16 times) the safety stock for a 1-day lead time?
> Independent daily demand variances add linearly, so the standard deviation grows as $\sigma_L = \sigma_d\sqrt{L}$, and $\sqrt{16} = 4$. When lead time itself varies, the $d^2\sigma_{LT}^2$ term usually dominates.

> [!question]- EOI1C4. In EOQ with all-units quantity discounts, why is comparing only ordering plus holding cost wrong, and what happens if a price tier's EOQ falls below its minimum quantity?
> Because unit price $c$ changes across tiers, you must compare **total annual cost including purchase cost $Dc$**. An EOQ below its tier minimum is bumped up to that tier's minimum break quantity and evaluated.

> [!question]- EOI1C5. How does takt time differ from cycle time?
> **Takt time** ($\text{available time}/\text{demand}$) is the pace required by customer demand, while **cycle time** is the actual pace at which the process completes a unit. Cycle time must stay at or below takt time to meet demand.

> [!question]- EOI1C6. Every point on an $\bar{x}$ chart lies inside the control limits, yet 12% of parts fail customer tolerances. How is this possible, and what should you check?
> **Control limits are not specification limits.** The process is statistically stable (in control) but not capable. Compute $C_p$ and $C_{pk}$: high $C_p$ with low $C_{pk}$ means the process is off-center; low $C_p$ means excessive spread.

> [!question]- EOI1C7. Why must you read the $R$ chart before interpreting the $\bar{x}$ chart?
> Because the $\bar{x}$ chart limits ($\bar{\bar{x}} \pm A_2\bar{R}$) depend on $\bar{R}$. If process spread on the $R$ chart is out of control, the $\bar{x}$ control limits are invalid.

> [!question]- EOI1C8. For an exponential failure model, what fraction of units has failed by $t = \text{MTBF}$, and how do series and parallel system reliabilities compare to individual components?
> At $t = \text{MTBF} = 1/\lambda$, $R = e^{-1} = 0.368$, so **63.2% have failed** (not 50%). A **series** system is less reliable than its weakest component; a **parallel** system is more reliable than its strongest component.

> [!question]- EOI1C9. Does scheduled preventive replacement reduce failures for a component with a constant failure rate ($\beta = 1$), and what is the first step in planning any PM program?
> **No.** A constant failure rate is memoryless (useful-life phase), so preventive replacement only adds cost; age replacement helps only in wear-out ($\beta > 1$). The **first step** of a PM program is an **inventory of the equipment**.

> [!question]- EOI1C10. Under RA 8293, what separates a patent from a utility model, which IP right can last indefinitely, and when does copyright arise?
> A **patent** requires an **inventive step** and lasts 20 years (non-renewable), while a **utility model** needs no inventive step and lasts 7 years (non-renewable). Only a **trademark** renews indefinitely (every 10 years while in use). **Copyright** arises automatically on creation without registration.
