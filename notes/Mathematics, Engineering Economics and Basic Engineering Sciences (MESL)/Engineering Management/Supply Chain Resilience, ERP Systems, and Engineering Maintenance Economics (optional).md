---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
subtopic:
  - Supply Chain Management & Resilience
  - Enterprise Resource Planning (ERP)
  - Reliability & Maintenance Engineering
  - Maintenance Economics & Asset Replacement
needs:
  - "[[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]]"
concepts:
  - Multi-echelon supply chain network, inventory risk pooling, square-root law, correlated demand pooling
  - Bullwhip effect causes and Chen-Drezner-Ryan-Simchi-Levi variance amplification bound
  - Inventory turnover, weeks of supply, and Cash-to-Cash (C2C) cycle time
  - Supply chain resilience, Time-to-Survive (TTS), Time-to-Recover (TTR), disruption exposure
  - Single-sourcing vs dual-sourcing expected annual cost and parallel supplier availability
  - MRP II closed-loop planning, Enterprise Resource Planning (ERP) modules, single database architecture
  - Capacity Requirements Planning (CRP), work-center load vs rated capacity, Discrete Available-to-Promise (ATP)
  - Bathtub hazard rate curve, Weibull shape regimes, MTBF, MTTR, inherent vs operational availability
  - Overall Equipment Effectiveness (OEE) and Six Big Losses
  - Maintenance strategies (RTF, PM, CBM/PdM, TPM), Reliability-Centered Maintenance (SAE JA1011), P-F interval
  - Optimal block and age-based preventive replacement economics
  - Life-Cycle Costing (LCC), Economic Life (minimum EUAC), Defender vs Challenger replacement, Poisson critical spares
  - Integrated plant reliability, CMMS-ERP spare-parts automation, and maintenance ROI
sources:
  - "Simchi-Levi, Kaminsky & Simchi-Levi, Designing and Managing the Supply Chain (3rd ed.), chapters on inventory risk pooling, bullwhip effect, and disruption resilience (cited by chapter)"
  - "Chopra & Meindl, Supply Chain Management: Strategy, Planning, and Operation (7th ed.), chapters on risk pooling, sourcing economics, and financial metrics (cited by chapter)"
  - "Heizer & Render, Operations Management (13th ed.), chapters on supply chain management, ERP, MRP/CRP, and maintenance and reliability (cited by chapter)"
  - "Jardine & Tsang, Maintenance, Replacement, and Reliability: Theory and Applications (2nd ed.), chapters on preventive replacement, spare-parts provisioning, and economic life (cited by chapter)"
  - "Moubray, Reliability-Centered Maintenance (2nd ed.) and SAE JA1011 / ISO 55000 asset management standards (cited by standard/chapter)"
  - "Sullivan, Wicks & Koelling, Engineering Economy (17th ed.), chapter on replacement analysis and economic life (cited by chapter)"
  - "Prerequisite vault packs: Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ); Controlling and Project Management; Evaluating Engineering Alternatives; Probability & statistics"
status: unread
board-subject: MESL
tags:
  - reading-pack
  - engineering-management
  - mesl
  - optional-topic
  - supply-chain-resilience
  - erp-systems
  - maintenance-economics
---

# Supply Chain Resilience, ERP Systems, and Engineering Maintenance Economics (optional)

> [!abstract] Overview
> - **Section 1 (Supply Chain Network Mechanics):** Inventory risk pooling (square-root law with demand correlation), the bullwhip effect and Chen et al. variance amplification bound, and Cash-to-Cash financial metrics.
> - **Section 2 (Supply Chain Resilience and Dual-Sourcing):** Time-to-Survive (TTS) vs Time-to-Recover (TTR) disruption modeling, single-source vs dual-source expected annual cost break-even, and parallel supplier availability.
> - **Section 3 (ERP Architecture, CRP, and ATP):** Evolution from MRP to closed-loop MRP II and unified ERP, Capacity Requirements Planning (CRP) overload analysis, and Discrete Available-to-Promise (ATP) scheduling.
> - **Section 4 (Reliability Foundations and OEE):** Bathtub hazard curve and Weibull shape regimes, MTBF, MTTR, inherent vs operational availability ($A_i$ vs $A_o$), and Overall Equipment Effectiveness (OEE).
> - **Section 5 (Maintenance Strategies, RCM, and Optimal PM):** Run-to-failure, preventive, condition-based, and TPM strategies; SAE JA1011 seven-question RCM logic; P-F inspection intervals; and optimal block preventive replacement.
> - **Section 6 (Maintenance Economics, LCC, and Critical Spares):** Life-Cycle Costing (LCC), minimum-EUAC economic life, Defender vs Challenger replacement rules, and Poisson critical spare-parts provisioning.
> - **Section 7 (Integrated Plant Operations):** Connecting condition monitoring, ERP/CMMS work orders, and dual-source spare supply chains to operational availability and net present value.
> - **Closing Reference:** Eight folded self-checks, a 3-minute board-exam solving guide, and Appendices A through C.

**Sources.** Simchi-Levi, Kaminsky, and Simchi-Levi, *Designing and Managing the Supply Chain*; Chopra and Meindl, *Supply Chain Management*; Heizer and Render, *Operations Management* (supply chain, ERP, CRP, maintenance and reliability); Jardine and Tsang, *Maintenance, Replacement, and Reliability*; Moubray, *Reliability-Centered Maintenance* with SAE JA1011; Sullivan, Wicks, and Koelling, *Engineering Economy* (replacement analysis). Built directly on [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]].

**How to read this pack.** Sections 1 and 2 extend single-site inventory control to multi-echelon networks and disruption economics. Section 3 bridges MRP bill-of-materials explosion into enterprise-wide ERP and capacity planning. Sections 4 through 6 develop quantitative reliability, preventive maintenance optimization, and asset replacement economics. Section 7 ties all three domains into one plant-level ROI calculation. Every worked example carries units through each substitution line.

**Assumed background.** Deterministic EOQ/EPQ, stochastic reorder points ($SS = Z\sigma_L$), ABC/VED classification, basic MRP net requirements, and capacity utilization/efficiency from [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]]; time value of money, EUAC, and NPV from [[Evaluating Engineering Alternatives]]; normal and Poisson distributions from [[Probability & statistics]]; and control loops from [[Controlling and Project Management]].

## 1. Supply chain network mechanics, risk pooling and the bullwhip effect

In [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]], inventory was modeled at a single warehouse ordering from one reliable vendor. Real industrial plants sit inside multi-echelon supply chains connecting raw-material mills, component fabricators, central distribution hubs, and regional plants. When inventory is split across several sites or when each tier forecasts demand from the tier below it, two mathematical effects dominate operating cost: **risk pooling** and the **bullwhip effect**.

### 1.1 Inventory risk pooling and the square-root law

Suppose a nationwide industrial distributor stocks spare mechanical seals in $n$ separate regional warehouses. Each warehouse faces random daily demand with standard deviation $\sigma_d$ and lead time $L$. Because each site holds its own safety stock $SS_i = Z\sigma_d\sqrt{L}$, total decentralized safety stock across all $n$ sites is $SS_{\text{decentral}} = n Z \sigma_d \sqrt{L}$.

If management consolidates all $n$ regional stocks into one central warehouse serving the same total demand, high demand in one region often coincides with low demand in another. From [[Probability & statistics]], variances of independent random variables add rather than standard deviations, so aggregate daily variance is $n\sigma_d^2$ and aggregate daily standard deviation is $\sigma_{\text{central}} = \sigma_d\sqrt{n}$.

> [!info] Risk pooling (square-root law of safety stock)
> Consolidating $n$ identical independent stocking locations into one central warehouse reduces total safety stock by the factor $1/\sqrt{n}$:
>
> $$SS_{\text{central}} = Z\sigma_d\sqrt{n}\sqrt{L} = \frac{SS_{\text{decentral}}}{\sqrt{n}}$$
>
> When demands across the $n$ locations share a pairwise correlation coefficient $\rho$ ($-1/(n-1) \le \rho \le 1$), the exact pooling ratio is:
>
> $$\frac{SS_{\text{central}}}{SS_{\text{decentral}}} = \sqrt{\frac{1 + (n - 1)\rho}{n}}$$
>
> *(Simchi-Levi et al., Designing and Managing the Supply Chain, Ch. 2; Chopra & Meindl, Ch. 12)*

Notice what the correlation term does. When $\rho = 0$ (independent regional demand), consolidating 4 warehouses cuts safety stock by $1 - 1/\sqrt{4} = 50\%$. When $\rho > 0$ (all regions surge together during a national construction boom or typhoon season), pooling savings shrink. At $\rho = 1$, the ratio becomes $1.0$ and consolidation saves zero safety stock. In practice, engineers weigh centralized safety-stock savings against longer outbound shipping times and higher freight costs.

### 1.2 The bullwhip effect and variance amplification

In multi-stage supply chains, small fluctuations in end-customer demand amplify into large swings in orders placed on upstream component factories. A 5% ripple in distributor sales can trigger a 40% surge or drop in factory machine utilization. Plants then swing between overtime and idle shifts. This upstream amplification of order variability is the **bullwhip effect**.

Four operational mechanisms drive the bullwhip effect *(Lee, Padmanabhan & Whang; Simchi-Levi et al., Ch. 5)*:
- **Demand-forecast updating:** Each echelon updates its safety stock and reorder point from the order stream of its immediate downstream buyer rather than actual end-user consumption.
- **Order batching:** Sites accumulate demand until reaching an EOQ batch or a full truckload. Smooth daily usage turns into periodic order spikes.
- **Price fluctuations:** Temporary volume discounts encourage forward buying. Buyers create order surges followed by demand droughts.
- **Rationing and shortage gaming:** When buyers fear allocation shortages, they inflate orders to secure stock and cancel the excess once supply loosens.

For a single stage using a $p$-period simple moving average to forecast i.i.d. demand under an order-up-to policy with replenishment lead time $L$, Chen, Drezner, Ryan, and Simchi-Levi proved a tight lower bound on variance amplification:

> [!info] Bullwhip variance amplification bound (Chen et al.)
> For a single echelon with lead time $L$ and moving-average forecasting window $p$ (in the same time units):
>
> $$\frac{\text{Var}(q)}{\text{Var}(D)} \ge 1 + \frac{2L}{p} + \frac{2L^2}{p^2}$$
>
> Across $k$ identical stages in series without shared point-of-sale (POS) demand data, the lower bound compounds multiplicatively:
>
> $$\frac{\text{Var}(q_k)}{\text{Var}(D)} \ge \left(1 + \frac{2L}{p} + \frac{2L^2}{p^2}\right)^k$$
>
> *(Simchi-Levi et al., Ch. 5)*

The formula points directly to engineering countermeasures (Chen, Drezner, Ryan, & Simchi-Levi, *Management Science* 46(3), 2000, pp. 436-443): halving replenishment lead time $L$ cuts the quadratic term $2L^2/p^2$ by 75%, lengthening the smoothing window $p$ damps overreaction to single-period noise, and sharing real-time POS demand data (or adopting Vendor-Managed Inventory, VMI) eliminates multi-stage compounding.

### 1.3 Supply chain financial metrics

Plant managers track how fast working capital cycles through raw materials, work-in-process, and receivables using three ratios *(Heizer & Render, Ch. 11; Chopra & Meindl, Ch. 3)*:

- **Inventory Turnover:** $\text{Turns} = \dfrac{\text{COGS}}{\bar{I}}$, where $\text{COGS}$ is annual cost of goods sold and $\bar{I}$ is average inventory value.
- **Weeks of Supply (WOS):** $\text{WOS} = \dfrac{52}{\text{Turns}}$, and **Days Inventory Outstanding (DIO):** $\text{DIO} = \dfrac{\bar{I}}{\text{COGS}} \times 365$.
- **Cash-to-Cash (C2C) Cycle Time:** $\text{C2C} = \text{DIO} + \text{DSO} - \text{DPO}$, where $\text{DSO} = (\text{AR}/\text{Revenue}) \times 365$ (Days Sales Outstanding) and $\text{DPO} = (\text{AP}/\text{COGS}) \times 365$ (Days Payable Outstanding).

A shorter C2C cycle means cash spent on raw materials returns faster from customers. Negative C2C cycles occur when a firm collects customer cash before paying its suppliers.

> [!tip] Quick fact
> - **Square-root law:** Consolidating $n$ independent warehouses reduces safety stock to $1/\sqrt{n}$ of decentralized stock ($n=4 \to 50\%$ reduction; $n=9 \to 66.7\%$ reduction).
> - **Bullwhip mitigation:** Cutting lead time $L$ in half reduces the quadratic $2L^2/p^2$ variance term by a factor of 4.
> - **Cash-to-Cash:** $\text{C2C} = \text{DIO} + \text{DSO} - \text{DPO}$. Lower DIO and DSO or higher DPO frees working capital.

### 1.4 Worked example: risk pooling, bullwhip amplification and Cash-to-Cash cycle

> [!example] Worked Example 1. Warehouse Consolidation, Bullwhip Ratio, and Working Capital
> **(a) Risk pooling.** A pump distributor operates $n = 4$ identical regional warehouses, each facing daily demand standard deviation $\sigma_d = 25$ units/day and constant lead time $L = 9$ days at a 95% cycle service level ($Z = 1.645$). Compute total decentralized safety stock, centralized safety stock if regional demands are independent ($\rho = 0$), and centralized safety stock if demands have pairwise correlation $\rho = 0.30$.
>
> **(b) Bullwhip bound.** A 3-stage supply chain (distributor $\to$ regional hub $\to$ factory) uses an 8-week moving average ($p = 8$ wk) with lead time $L = 4$ wk at every stage and no POS data sharing. Find the minimum variance amplification factor after 1 stage and after 3 stages. Recompute the 3-stage bound if EDI ordering cuts lead time to $L = 2$ wk.
>
> **(c) Financial metrics.** The manufacturer reports annual revenue of PHP 240M, COGS of PHP 180M, average inventory of PHP 30M, accounts receivable of PHP 36M, and accounts payable of PHP 24M. Find inventory turnover, weeks of supply, and Cash-to-Cash cycle time (365-day year).
>
> **Basis.** Normally distributed lead-time demand; i.i.d. stationary demand for the Chen et al. lower bound. *(Simchi-Levi et al., Ch. 2 and Ch. 5; Heizer & Render, Ch. 11)*
>
> **Part (a) Risk pooling**
>
> Safety stock at one regional warehouse:
>
> $SS_i = Z\sigma_d\sqrt{L} = (1.645)(25\ \text{units/day})\sqrt{9\ \text{days}} = 123.38\ \text{units}$
>
> Total decentralized safety stock ($n = 4$):
>
> $SS_{\text{decentral}} = 4(123.38) = 493.50\ \text{units} \approx 494\ \text{units}$
>
> Centralized with independent demand ($\rho = 0$):
>
> $SS_{\text{central},0} = \dfrac{493.50}{\sqrt{4}} = 246.75\ \text{units} \approx 247\ \text{units} \quad (\text{50.0\% reduction})$
>
> Centralized with correlated demand ($\rho = 0.30$):
>
> $\text{Ratio} = \sqrt{\dfrac{1 + (4 - 1)(0.30)}{4}} = \sqrt{\dfrac{1.90}{4}} = \sqrt{0.475} = 0.6892$
>
> $SS_{\text{central},0.30} = (0.6892)(493.50) = 340.12\ \text{units} \approx 341\ \text{units} \quad (\text{31.1\% reduction})$
>
> **Part (b) Bullwhip variance amplification**
>
> Single-stage lower bound at $L = 4$ wk, $p = 8$ wk:
>
> $K_1 = 1 + \dfrac{2(4)}{8} + \dfrac{2(4^2)}{8^2} = 1 + 1.000 + 0.500 = 2.500$
>
> Three-stage multiplicative bound:
>
> $K_3 = (2.500)^3 = 15.625 \quad (\text{standard deviation amplified by } \sqrt{15.625} = 3.95\times)$
>
> After cutting lead time to $L = 2$ wk ($p = 8$ wk):
>
> $K_1' = 1 + \dfrac{2(2)}{8} + \dfrac{2(2^2)}{8^2} = 1 + 0.500 + 0.125 = 1.625$
>
> $K_3' = (1.625)^3 = 4.291 \quad (\text{72.5\% drop in 3-stage variance amplification})$
>
> **Part (c) Financial metrics**
>
> $\text{Turns} = \dfrac{\text{PHP } 180\text{M}}{\text{PHP } 30\text{M}} = 6.00\ \text{turns/yr}, \qquad \text{WOS} = \dfrac{52\ \text{wk/yr}}{6.00} = 8.67\ \text{weeks}$
>
> $\text{DIO} = \dfrac{30}{180}(365) = 60.83\ \text{days}, \qquad \text{DSO} = \dfrac{36}{240}(365) = 54.75\ \text{days}, \qquad \text{DPO} = \dfrac{24}{180}(365) = 48.67\ \text{days}$
>
> $\text{C2C} = 60.83 + 54.75 - 48.67 = 66.92\ \text{days}$
>
> > [!success] Answer
> > (a) Decentralized **$SS = 494$ units**; centralized at $\rho=0$ gives **$247$ units** ($-50.0\%$); centralized at $\rho=0.30$ gives **$341$ units** ($-31.1\%$). (b) At $L=4$ wk: **$2.50\times$** (1 stage) and **$15.63\times$** (3 stages); cutting $L$ to 2 wk drops the 3-stage bound to **$4.29\times$**. (c) **6.00 turns/yr**, **8.67 weeks of supply**, and **$\text{C2C} = 66.9$ days**.

![[sc-erp-maint-01-bullwhip-pooling.webp|680]]
*Figure 1. Left: Chen et al. bullwhip variance amplification across three supply chain stages for $L = 4$ wk vs $L = 2$ wk ($p = 8$ wk). Right: Risk-pooling safety stock ratio vs number of consolidated warehouses $n$ across demand correlations $\rho = 0, 0.30, 0.60$.*

## 2. Supply chain resilience, disruption modeling and dual-sourcing economics

Classical EOQ and ROP models in [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]] protect against **recurrent operational variability** (routine daily demand noise and minor delivery delays). They do not protect against **high-impact, low-probability disruptions**: a typhoon closing Manila or Cebu port for three weeks, a foundry fire at a sole-source casting vendor, or a maritime strait closure. **Supply chain resilience** is the engineered ability of a supply network to absorb a disruption and restore normal output within an acceptable cost and time window.

### 2.1 Time-to-Survive (TTS) vs Time-to-Recover (TTR)

When an upstream supplier or transport link goes offline at $t = 0$, the plant keeps running only as long as existing on-hand stock plus unobstructed in-transit stock lasts. Simchi-Levi introduced two complementary time metrics to expose hidden bottlenecks:

> [!info] Time-to-Survive (TTS) and Time-to-Recover (TTR)
> - **Time-to-Survive ($\text{TTS}$):** Maximum duration a plant can meet normal daily demand $d$ from on-hand inventory $I_{\text{oh}}$ and unaffected pipeline stock $I_{\text{pipe}}$ after a node fails:
>
> $$\text{TTS} = \frac{I_{\text{oh}} + I_{\text{pipe}}}{d}$$
>
> - **Time-to-Recover ($\text{TTR}$):** Elapsed time required for the disrupted supplier, port, or transport lane to resume full-capacity deliveries.
> - **Disruption Exposure (Unmitigated Loss):** If $\text{TTR} \le \text{TTS}$, existing buffers absorb the outage with zero line stoppage. If $\text{TTR} > \text{TTS}$, the plant suffers a stockout gap of $\Delta t = \text{TTR} - \text{TTS}$ days and an unmitigated financial loss:
>
> $$L_{\text{disrupt}} = (\text{TTR} - \text{TTS})\, c_{\text{down}}$$
>
> where $c_{\text{down}}$ is the daily production downtime penalty (lost contribution margin plus idle fixed overhead, PHP/day).
>
> *(Simchi-Levi et al., MIT Sloan Management Review / Designing and Managing the Supply Chain)*

Notice an engineering subtlety: inexpensive Class C components (a PHP 120 specialty gasket or sensor IC) often carry the highest Risk Exposure Index because buyers keep thin stock while sole-source overseas recovery takes months. This is why maintenance and resilience teams pair ABC analysis with **VED (Vital, Essential, Desirable)** criticality from [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]].

### 2.2 Dual-sourcing economics and parallel supplier availability

To close a $\text{TTR} > \text{TTS}$ vulnerability, engineers have three levers: hold extra strategic reserve stock, qualify a secondary supplier (**dual-sourcing**), or build flexible product designs (commonality/postponement). Dual-sourcing splits annual demand $D$ between a low-cost primary vendor (fraction $\alpha$, unit cost $c_1$) and a faster or local backup vendor (fraction $1 - \alpha$, unit cost $c_2 > c_1$), plus an annual qualification/retainer fee $F_b$.

Comparing **Expected Annual Cost (EAC)** determines whether dual-sourcing pays for itself under annual disruption probability $p_d$:

> [!info] Single-source vs dual-source expected annual cost
> $$\text{EAC}_{\text{single}} = D c_1 + p_d L_{\text{disrupt}}$$
>
> $$\text{EAC}_{\text{dual}} = D\bigl[\alpha c_1 + (1 - \alpha) c_2\bigr] + F_b + p_d L_{\text{res}}$$
>
> where $L_{\text{res}}$ is the residual expediting or ramp-up cost incurred during a primary outage when the backup supplier absorbs the load. Setting $\text{EAC}_{\text{single}} = \text{EAC}_{\text{dual}}$ yields the **break-even disruption probability**:
>
> $$p_d^* = \frac{D(1 - \alpha)(c_2 - c_1) + F_b}{L_{\text{disrupt}} - L_{\text{res}}}$$
>
> Dual-sourcing is economically justified whenever $p_d > p_d^*$.
>
> *(Chopra & Meindl, Supply Chain Management, Ch. 15)*

From basic reliability probability in [[Probability & statistics]], adding an independent backup supplier acts like a **parallel redundant system**. If Supplier 1 has operational availability $A_1$ and independent Supplier 2 has availability $A_2$, the combined probability that at least one supplier can deliver is:

$$A_{\text{parallel}} = 1 - (1 - A_1)(1 - A_2)$$

If both suppliers share the same port or power grid (common-cause failure), independence breaks down and $A_{\text{parallel}}$ drops sharply. True dual-sourcing requires geographic or logistical independence.

> [!tip] Quick fact
> - **Resilience condition:** Zero outage requires $\text{TTS} \ge \text{TTR}$. Any positive gap $\text{TTR} - \text{TTS}$ translates directly into plant downtime.
> - **Break-even rule:** Dual-sourcing wins when $p_d > p_d^*$, where $p_d^*$ is the ratio of annual dual-sourcing premium to avoided disruption loss.
> - **Parallel sourcing:** Two independent 90%-reliable suppliers yield $1 - (0.10)(0.10) = 99\%$ supply availability; two suppliers sharing one port still lose output together when that port closes.

### 2.3 Worked example: TTS vs TTR exposure and dual-sourcing break-even

> [!example] Worked Example 2. Imported Bearing Disruption and 75/25 Dual-Sourcing Analysis
> **(a) Disruption gap.** A cement plant consumes $d = 20$ heavy-duty kiln roller bearings per day. It holds $I_{\text{oh}} = 240$ bearings on site, and $I_{\text{pipe}} = 100$ bearings have already cleared customs before a typhoon closes the supplier's export port for $\text{TTR} = 28$ days. Each day of stockout halts a grinding mill at a penalty of $c_{\text{down}} = \text{PHP } 85{,}000/\text{day}$. Compute TTS, the stockout gap, missing units, and unmitigated downtime loss.
>
> **(b) Single vs dual sourcing.** For an annual requirement of $D = 12{,}000$ specialty valve seats/year, an offshore primary vendor charges $c_1 = \text{PHP } 1{,}200/\text{unit}$ but faces an annual disruption probability $p_d = 15\%$ with a single-source outage loss of $L_{\text{disrupt}} = \text{PHP } 8{,}500{,}000$. A qualified local backup vendor charges $c_2 = \text{PHP } 1{,}450/\text{unit}$ and requires a fixed annual qualification retainer $F_b = \text{PHP } 180{,}000/\text{yr}$. Under a 75/25 dual-sourcing split ($\alpha = 0.75$), residual expediting loss during a primary outage drops to $L_{\text{res}} = \text{PHP } 600{,}000$. Compare expected annual costs, find the break-even disruption probability $p_d^*$, and compute parallel supply availability if $A_1 = 0.92$ and $A_2 = 0.95$ independently.
>
> **Basis.** Constant daily consumption during outage; risk-neutral expected annual cost comparison. *(Simchi-Levi et al., Ch. 10; Chopra & Meindl, Ch. 15)*
>
> **Part (a) TTS vs TTR**
>
> $\text{TTS} = \dfrac{I_{\text{oh}} + I_{\text{pipe}}}{d} = \dfrac{240 + 100\ \text{units}}{20\ \text{units/day}} = \dfrac{340}{20} = 17.0\ \text{days}$
>
> $\text{Disruption gap} = \text{TTR} - \text{TTS} = 28.0 - 17.0 = 11.0\ \text{days}$
>
> $\text{Shortage} = (11.0\ \text{days})(20\ \text{units/day}) = 220\ \text{bearings}$
>
> $L_{\text{disrupt}} = (11.0\ \text{days})(\text{PHP } 85{,}000/\text{day}) = \text{PHP } 935{,}000$
>
> **Part (b) Single-sourcing vs 75/25 dual-sourcing**
>
> Single-source expected annual cost:
>
> $\text{EAC}_{\text{single}} = (12{,}000)(\text{PHP } 1{,}200) + (0.15)(\text{PHP } 8{,}500{,}000) = \text{PHP } 14{,}400{,}000 + \text{PHP } 1{,}275{,}000 = \text{PHP } 15{,}675{,}000/\text{yr}$
>
> Dual-source blended purchase cost:
>
> $C_{\text{purch,dual}} = 12{,}000\bigl[(0.75)(1{,}200) + (0.25)(1{,}450)\bigr] = 12{,}000(900 + 362.50) = \text{PHP } 15{,}150{,}000/\text{yr}$
>
> Dual-source expected annual cost:
>
> $\text{EAC}_{\text{dual}} = \text{PHP } 15{,}150{,}000 + \text{PHP } 180{,}000 + (0.15)(\text{PHP } 600{,}000) = \text{PHP } 15{,}420{,}000/\text{yr}$
>
> Net annual savings with dual-sourcing: $\text{PHP } 15{,}675{,}000 - \text{PHP } 15{,}420{,}000 = \text{PHP } 255{,}000/\text{yr}$.
>
> Break-even disruption probability:
>
> $p_d^* = \dfrac{(12{,}000)(0.25)(1{,}450 - 1{,}200) + 180{,}000}{8{,}500{,}000 - 600{,}000} = \dfrac{750{,}000 + 180{,}000}{7{,}900{,}000} = \dfrac{930{,}000}{7{,}900{,}000} = 0.1177 \approx 11.8\%$
>
> Parallel supplier availability:
>
> $A_{\text{parallel}} = 1 - (1 - 0.92)(1 - 0.95) = 1 - (0.08)(0.05) = 1 - 0.0040 = 0.9960 = 99.60\%$
>
> > [!success] Answer
> > (a) **$\text{TTS} = 17.0$ days**, **11.0-day gap** (220 bearings short), unmitigated loss **PHP 935,000**. (b) Single-source **EAC = PHP 15,675,000/yr** vs dual-source **EAC = PHP 15,420,000/yr** (dual-sourcing saves **PHP 255,000/yr**); break-even **$p_d^* = 11.8\%$**; parallel availability **$99.60\%$**.

![[sc-erp-maint-02-resilience-tts-ttr.webp|680]]
*Figure 2. Left: Bearing stock drawdown showing $\text{TTS} = 17$ d vs $\text{TTR} = 28$ d and the 11-day stockout window (Worked Example 2a). Right: Expected annual cost crossover between single-sourcing and 75/25 dual-sourcing at $p_d^* = 11.8\%$ (Worked Example 2b).*

## 3. Enterprise Resource Planning (ERP) architecture and closed-loop MRP II

When a manufacturing plant runs separate spreadsheets for sales orders, warehouse stock, machine schedules, maintenance spares, and accounting, data drift breaks execution. Sales promises delivery dates using last week's inventory sheet; purchasing reorders bearings that sit unrecorded in a maintenance cage; finance discovers cost overruns a month after shipment. **Enterprise Resource Planning (ERP)** eliminates data silos by storing every transaction in a single relational database shared across all functional modules.

### 3.1 Evolution from MRP to MRP II and ERP

In [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]], basic **MRP** exploded a Master Production Schedule (MPS) through a Bill of Materials (BOM) to compute net component requirements. Basic MRP has one glaring limitation: it assumes **infinite plant capacity**. It can generate 200 hours of machining orders for a shop that only has 120 hours available.

Closing that loop drove three historical software generations *(Heizer & Render, Ch. 14)*:
1. **Closed-Loop MRP:** Adds **Capacity Requirements Planning (CRP)** to test whether planned order releases fit inside actual machine-hour limits. Overload warnings loop back to revise the MPS.
2. **MRP II (Manufacturing Resource Planning):** Integrates financial accounting, labor hours, tooling, and Sales & Operations Planning (S&OP) with closed-loop MRP so management sees peso cash flows alongside material schedules.
3. **ERP (Enterprise Resource Planning):** Unifies MRP II with non-manufacturing functions on one database: Finance & Controlling (FI/CO), Materials Management (MM), Production Planning (PP), Sales & Distribution (SD), Human Resources (HR), and **Plant Maintenance / CMMS (PM)**, plus external EDI links to suppliers and customers.

> [!info] Enterprise Resource Planning (ERP)
> **ERP** is an integrated enterprise software suite built on a centralized database that automates and coordinates core business, manufacturing, supply chain, maintenance, and financial transactions in real time. A single goods-receipt scan updates warehouse inventory, clears the purchase order, posts the accounting liability, and alerts maintenance planners simultaneously.
>
> *(Heizer & Render, Operations Management, Ch. 14)*

### 3.2 Capacity Requirements Planning (CRP) and Discrete Available-to-Promise (ATP)

CRP translates every planned and open order routed through a work center into **standard hours of load** and compares total load against the work center's **rated capacity** (using utilization $U$ and efficiency $E$ defined in [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]]):

> [!info] CRP work-center load and rated capacity
> $$\text{Rated Capacity} = (\text{Machines})(\text{Shifts})(\text{Hours/shift})(\text{Days/wk})\,U\,E$$
>
> $$\text{Load}_k = \sum_{i} \bigl(S_i + Q_i t_i\bigr)$$
>
> where $S_i$ is setup time (std hr/lot), $Q_i$ is lot quantity (units), and $t_i$ is standard run time (std hr/unit). If $\text{Load}_k > \text{Rated Capacity}$, the standard-hour overload $\Delta H_{\text{std}} = \text{Load}_k - \text{Rated Capacity}$ requires actual overtime machine-hours of:
>
> $$\text{OT}_{\text{actual}} = \frac{\Delta H_{\text{std}}}{E}$$
>
> *(Heizer & Render, Ch. 14; Stevenson, Ch. 12)*

On the customer-facing side, ERP protects the shop floor from over-promising through **Discrete Available-to-Promise (ATP)** logic inside the MPS. ATP tells sales how many uncommitted finished units are free to promise to new buyers without stealing stock from existing customer orders:
- **Period 1:** $\text{ATP}_1 = \text{Beginning On-Hand} + \text{MPS}_1 - \sum(\text{Customer orders before next MPS receipt})$.
- **Subsequent periods with an MPS receipt ($t > 1$):** $\text{ATP}_t = \text{MPS}_t - \sum(\text{Customer orders from period } t \text{ up to, but not including, the next MPS receipt})$.
- Periods without an MPS receipt have no separate discrete ATP entry (their orders are already covered by the preceding MPS receipt).

### 3.3 ERP implementation economics and Total Cost of Ownership (TCO)

ERP projects fail more often from underestimating Total Cost of Ownership (TCO) and organizational change than from software bugs. Engineering managers evaluate ERP investments using the NPV and payback tools of [[Evaluating Engineering Alternatives]], accounting for four TCO buckets: software licenses or annual SaaS subscriptions, implementation consulting and process re-engineering (often $1.5\times$ to $3\times$ the license fee), data cleansing and staff training, and ongoing annual maintenance/support (typically 18% to 22% of perpetual license cost per year).

> [!tip] Quick fact
> - **Infinite vs finite capacity:** Basic MRP ignores machine hours; **CRP** checks whether planned orders fit inside rated capacity.
> - **Overload conversion:** Divide standard-hour overload by efficiency $E$ (not multiply) to get actual clock overtime hours needed.
> - **Discrete ATP:** Period 1 includes Beginning On-Hand; later MPS periods count only the new MPS receipt minus customer orders before the next MPS.

### 3.4 Worked example: CRP work-center overload and Discrete ATP schedule

> [!example] Worked Example 3. CNC Turning Cell CRP Load Check and 6-Week Discrete ATP
> **(a) Capacity Requirements Planning (CRP).** A CNC turning cell operates 2 machines across 2 shifts/day, 8 hours/shift, 5 days/week, with historical utilization $U = 0.85$ and efficiency $E = 0.90$. Next week's ERP planned order releases route four jobs to this cell:
> - Job A (Pump shafts): $S = 3.0$ std hr, $Q = 50$ units, $t = 0.60$ std hr/unit
> - Job B (Couplings): $S = 4.0$ std hr, $Q = 80$ units, $t = 0.45$ std hr/unit
> - Job C (Flanges): $S = 2.0$ std hr, $Q = 90$ units, $t = 0.40$ std hr/unit
> - Job D (Gear blanks): $S = 5.0$ std hr, $Q = 35$ units, $t = 0.80$ std hr/unit
>
> Compute available clock hours, rated capacity (std hr/wk), total planned load, percent load, and actual overtime machine-hours required to clear the overload (assuming overtime runs at full utilization $U = 1.0$ and standard efficiency $E = 0.90$).
>
> **(b) Discrete ATP.** A valve assembly starts Week 1 with Beginning On-Hand $= 60$ units. Confirmed customer orders for Weeks 1 to 6 are $[45, 35, 30, 25, 20, 15]$ units, and scheduled MPS receipts are $[0, 80, 0, 80, 0, 80]$ units. Compute Discrete ATP for each MPS period and state whether sales can promise a rush order of 28 units for delivery in Week 3.
>
> **Basis.** Standard CRP rated-capacity equation and discrete ATP rules. *(Heizer & Render, Ch. 14)*
>
> **Part (a) CRP work-center load vs rated capacity**
>
> Available clock hours: $(2\ \text{machines})(2\ \text{shifts})(8\ \text{hr/shift})(5\ \text{days/wk}) = 160.0\ \text{hr/wk}$
>
> Rated capacity: $(160.0\ \text{hr/wk})(0.85)(0.90) = 122.40\ \text{std hr/wk}$
>
> Individual job loads ($S_i + Q_i t_i$):
> - Job A: $3.0 + (50)(0.60) = 33.00\ \text{std hr}$
> - Job B: $4.0 + (80)(0.45) = 40.00\ \text{std hr}$
> - Job C: $2.0 + (90)(0.40) = 38.00\ \text{std hr}$
> - Job D: $5.0 + (35)(0.80) = 33.00\ \text{std hr}$
>
> Total planned load: $33.00 + 40.00 + 38.00 + 33.00 = 144.00\ \text{std hr/wk}$
>
> Percent of rated capacity: $\dfrac{144.00}{122.40} \times 100\% = 117.65\%$ (overloaded)
>
> Standard-hour overload: $\Delta H_{\text{std}} = 144.00 - 122.40 = 21.60\ \text{std hr}$
>
> Actual overtime machine-hours needed: $\text{OT}_{\text{actual}} = \dfrac{21.60\ \text{std hr}}{0.90} = 24.00\ \text{machine-hr}$ (12 clock hours across both machines)
>
> **Part (b) Discrete ATP schedule**
>
> - **Week 1** (next MPS is Week 2, so subtract Week 1 orders only): $\text{ATP}_1 = 60 + 0 - 45 = 15\ \text{units}$
> - **Week 2** (covers Weeks 2 and 3 before Week 4 MPS): $\text{ATP}_2 = 80 - (35 + 30) = 15\ \text{units}$
> - **Week 4** (covers Weeks 4 and 5 before Week 6 MPS): $\text{ATP}_4 = 80 - (25 + 20) = 35\ \text{units}$
> - **Week 6** (covers Week 6): $\text{ATP}_6 = 80 - 15 = 65\ \text{units}$
>
> Cumulative ATP available by Week 3: $\text{ATP}_1 + \text{ATP}_2 = 15 + 15 = 30\ \text{units} \ge 28\ \text{units}$, so sales **can** promise the 28-unit rush order for Week 3.
>
> > [!success] Answer
> > (a) Rated capacity **$122.40\ \text{std hr/wk}$**, total load **$144.00\ \text{std hr/wk}$** ($117.65\%$), overload **$21.60\ \text{std hr}$** requiring **$24.00\ \text{actual overtime machine-hours}$**. (b) Discrete ATP: **Wk 1 = 15, Wk 2 = 15, Wk 4 = 35, Wk 6 = 65**; cumulative ATP by Week 3 is **30 units**, so the 28-unit order is feasible.

![[sc-erp-maint-03-erp-crp-architecture.webp|680]]
*Figure 3. Left: Closed-loop ERP and MRP II architecture connecting S&OP, MPS, MRP, CRP, CMMS, and the unified database. Right: CNC cell planned load vs rated capacity showing the 21.6 std hr overload (Worked Example 3a).*

## 4. Reliability engineering foundations for maintenance (MTBF, MTTR, availability and OEE)

Every rotating machine in a power or manufacturing plant (a centrifugal feedwater pump, air compressor, or CNC spindle) degrades under mechanical load, heat, and corrosion. Before a plant engineer can optimize maintenance budgets or spare-parts stock, the failure behavior and downtime losses of the equipment must be quantified cleanly.

### 4.1 The bathtub hazard curve and Weibull shape regimes

The instantaneous failure rate (or **hazard function** $h(t)$) of mechanical components typically passes through three physical regimes represented by the **bathtub curve** and modeled mathematically by the two-parameter **Weibull distribution**, $h(t) = (\beta/\eta)(t/\eta)^{\beta-1}$:

1. **Infant mortality ($\beta < 1$, decreasing $h(t)$):** Early failures from casting defects, poor installation alignment, or assembly contamination. Run-in testing and precision alignment eliminate these failures; scheduled overhaul makes them worse by re-introducing assembly defects.
2. **Useful life ($\beta = 1$, constant $h(t) = \lambda$):** Random, age-independent failures caused by external overloads or transient shocks. Reliability follows the exponential law $R(t) = e^{-\lambda t}$. Because failure risk does not rise with age, time-based overhaul never improves reliability in this zone.
3. **Wear-out ($\beta > 1$, increasing $h(t)$):** Fatigue, abrasive wear, bearing spalling, and insulation aging cause failure probability to climb with operating hours. **Time-based preventive replacement is economically effective only in this regime.**

### 4.2 MTBF, MTTR and the three levels of availability

For repairable equipment operating in its constant-failure-rate regime ($\lambda$ failures/hr), the **Mean Time Between Failures** is $\text{MTBF} = 1/\lambda$ (for non-repairable items such as light bulbs or fuses, the corresponding metric is Mean Time To Failure, $\text{MTTF}$). When a failure occurs, maintenance crews take an average active repair duration called **Mean Time To Repair** ($\text{MTTR} = 1/\mu$).

However, active wrench time is rarely the full story. A pump often sits idle for days waiting for a purchase requisition, customs clearance, or a missing bearing. Reliability engineering therefore distinguishes three availability definitions *(Jardine & Tsang, Ch. 1; ISO 14224)*:

> [!info] Inherent, Achieved, and Operational Availability
> - **Inherent Availability ($A_i$)** reflects equipment design alone (corrective wrench time only, assuming zero spare-parts delay and zero scheduled PM):
>
> $$A_i = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$$
>
> - **Achieved Availability ($A_a$)** adds scheduled preventive maintenance time ($\text{MTBM}$ = mean time between all maintenance actions, $\bar{M}$ = mean active maintenance time):
>
> $$A_a = \frac{\text{MTBM}}{\text{MTBM} + \bar{M}}$$
>
> - **Operational Availability ($A_o$)** is what the plant actually experiences, adding **Mean Logistics and Administrative Delay Time (MLDT)** into **Mean Downtime** ($\text{MDT} = \bar{M} + \text{MLDT}$):
>
> $$A_o = \frac{\text{MTBM}}{\text{MTBM} + \text{MDT}} = \frac{\text{Uptime}}{\text{Uptime} + \text{Downtime}}$$
>
> *(Jardine & Tsang, Maintenance, Replacement, and Reliability, Ch. 1)*

This distinction links maintenance directly to supply chain resilience: an OEM can sell a pump with $A_i = 99.6\%$, yet poor spare-parts availability ($\text{MLDT} = 32$ hr) drags operational availability $A_o$ down to $98.0\%$. Annual downtime increases nearly fivefold.

### 4.3 Overall Equipment Effectiveness (OEE) and the Six Big Losses

Availability alone does not measure productive output if a running machine is slowed down or producing scrap. Total Productive Maintenance (TPM) combines three loss ratios into **Overall Equipment Effectiveness (OEE)** *(Nakajima; Heizer & Render, Ch. 17)*:

> [!info] Overall Equipment Effectiveness (OEE)
> $$\text{OEE} = \text{Availability} \times \text{Performance} \times \text{Quality}$$
>
> where, based on **Planned Production Time** ($\text{PPT} = \text{Shift Time} - \text{Planned Breaks/Shutdowns}$):
> - $\text{Availability} = \dfrac{\text{Run Time}}{\text{PPT}}$ (captures **equipment breakdowns** and **setup/changeover** losses)
> - $\text{Performance} = \dfrac{\text{Ideal Cycle Time} \times \text{Total Parts}}{\text{Run Time}}$ (captures **idling/minor stops** and **reduced speed** losses)
> - $\text{Quality} = \dfrac{\text{Good Parts}}{\text{Total Parts}}$ (captures **process defects** and **startup yield** losses)
>
> Algebraically, $\text{OEE} = \dfrac{\text{Good Parts} \times \text{Ideal Cycle Time}}{\text{PPT}}$. World-class discrete manufacturing benchmark: **$\text{OEE} \ge 85\%$** ($90\% \text{ A} \times 95\% \text{ P} \times 99.9\% \text{ Q}$).
>
> *(Heizer & Render, Ch. 17)*

> [!tip] Quick fact
> - **Reliability vs availability:** High reliability ($R(t)$) means few failures; high availability ($A$) means high uptime fraction (either few failures or very fast repair).
> - **OEE denominator trap:** Planned breaks and scheduled non-production time are subtracted **before** computing Planned Production Time; they do not reduce OEE.
> - **Exponential check:** For constant failure rate $\lambda$, reliability at $t = \text{MTBF} = 1/\lambda$ is $R(\text{MTBF}) = e^{-1} = 36.8\%$, never $50\%$.

### 4.4 Worked example: pump reliability, $A_i$ vs $A_o$, and CNC line OEE

> [!example] Worked Example 4. Feedwater Pump Availability and CNC Shift OEE
> **(a) Pump reliability and availability.** A boiler feedwater pump operates in its useful-life phase with constant failure rate $\lambda = 0.0005\ \text{failures/hr}$, active repair time $\text{MTTR} = 8.0\ \text{hr}$, and average spare-parts logistics delay $\text{MLDT} = 32.0\ \text{hr}$ (no scheduled PM downtime). Find MTBF, 30-day mission reliability $R(720\ \text{hr})$, inherent availability $A_i$, operational availability $A_o$, and annual downtime hours (8,760 hr/yr) under both metrics.
>
> **(b) Shift OEE.** A CNC machining cell runs a 480-minute shift with 30 minutes of scheduled meal breaks. During the shift, unplanned tool-changer jams and setups cause 45 minutes of downtime. The ideal cycle time is $1.50\ \text{min/part}$. The cell produces 240 total parts, of which 12 fail inspection. Compute Availability, Performance, Quality, and OEE.
>
> **Basis.** Constant hazard rate (exponential reliability); standard TPM OEE definitions. *(Jardine & Tsang, Ch. 1; Heizer & Render, Ch. 17)*
>
> **Part (a) Feedwater pump reliability and availability**
>
> $\text{MTBF} = \dfrac{1}{\lambda} = \dfrac{1}{0.0005\ \text{hr}^{-1}} = 2{,}000\ \text{hr}$
>
> $R(720\ \text{hr}) = e^{-(0.0005)(720)} = e^{-0.36} = 0.6977 = 69.77\%$
>
> $A_i = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} = \dfrac{2{,}000}{2{,}000 + 8.0} = \dfrac{2{,}000}{2{,}008} = 0.99602 = 99.602\%$
>
> Inherent annual downtime: $(1 - 0.99602)(8{,}760\ \text{hr/yr}) = 34.90\ \text{hr/yr}$
>
> $A_o = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR} + \text{MLDT}} = \dfrac{2{,}000}{2{,}000 + 8.0 + 32.0} = \dfrac{2{,}000}{2{,}040} = 0.98039 = 98.039\%$
>
> Operational annual downtime: $(1 - 0.98039)(8{,}760\ \text{hr/yr}) = 171.76\ \text{hr/yr}$ (nearly $5\times$ inherent downtime due to spare-parts waiting)
>
> **Part (b) CNC shift OEE**
>
> $\text{PPT} = 480 - 30 = 450\ \text{min}, \qquad \text{Run Time} = 450 - 45 = 405\ \text{min}$
>
> $\text{Availability} = \dfrac{405\ \text{min}}{450\ \text{min}} = 0.9000 = 90.00\%$
>
> $\text{Performance} = \dfrac{(1.50\ \text{min/part})(240\ \text{parts})}{405\ \text{min}} = \dfrac{360\ \text{min}}{405\ \text{min}} = 0.8889 = 88.89\%$
>
> $\text{Quality} = \dfrac{240 - 12\ \text{good parts}}{240\ \text{total parts}} = \dfrac{228}{240} = 0.9500 = 95.00\%$
>
> $\text{OEE} = (0.9000)(0.8889)(0.9500) = 0.7600 = 76.00\%$
>
> Direct check: $\text{OEE} = \dfrac{(228\ \text{good parts})(1.50\ \text{min/part})}{450\ \text{min}} = \dfrac{342}{450} = 76.00\%$
>
> > [!success] Answer
> > (a) **$\text{MTBF} = 2{,}000\ \text{hr}$**, **$R(720\ \text{hr}) = 69.77\%$**, **$A_i = 99.602\%$** (34.9 hr/yr downtime), **$A_o = 98.039\%$** (171.8 hr/yr downtime). (b) **$A = 90.0\%$**, **$P = 88.9\%$**, **$Q = 95.0\%$**, **$\text{OEE} = 76.0\%$**.

![[sc-erp-maint-04-bathtub-oee.webp|680]]
*Figure 4. Left: Bathtub hazard curve showing Weibull $\beta < 1$, $\beta = 1$, and $\beta > 1$ regimes with matching maintenance policies. Right: OEE time waterfall showing availability, speed, and defect losses for Worked Example 4b.*

## 5. Maintenance strategies, Reliability-Centered Maintenance (RCM) and optimal PM intervals

Choosing how to maintain a plant asset is an engineering economics problem, not a blanket rule to overhaul everything on a calendar. Over-maintaining reliable equipment wastes labor, consumes spare parts, and injects infant-mortality assembly errors; under-maintaining critical wear-out components triggers unplanned major breakdowns.

### 5.1 Maintenance taxonomy and the P-F curve

Industrial maintenance programs combine four structured strategies *(Moubray, Ch. 1; Heizer & Render, Ch. 17)*:

| Strategy | Trigger mechanism | Best engineering fit | Main risk |
|---|---|---|---|
| **Corrective / Run-to-Failure (RTF)** | Repair only after functional failure | Non-critical, cheap, redundant, or constant-$\lambda$ items | High secondary damage if misapplied to critical assets |
| **Time-Based Preventive (PM)** | Fixed calendar hours, cycles, or mileage | Dominant wear-out failure mode ($\beta > 1$) where $C_f > C_p$ | Wasted component life; assembly-induced infant mortality |
| **Condition-Based / Predictive (CBM/PdM)** | Measured physical degradation (vibration, oil debris, thermography, ultrasound) | Critical rotating machinery with detectable warning signs | Sensor/analysis cost; missed failure if inspection interval exceeds P-F |
| **Total Productive Maintenance (TPM)** | Autonomous operator cleaning/lubrication + cross-functional loss elimination | High-volume manufacturing lines targeting OEE $\ge 85\%$ | Requires sustained shop-floor discipline |

In Condition-Based Maintenance, an incipient defect becomes detectable at **Point P (Potential Failure)** (for example, a bearing inner-race spall raising vibration velocity above $4.5\ \text{mm/s}$) and progresses until **Point F (Functional Failure)** when the bearing seizes. The elapsed operating time between them is the **P-F interval**.

> [!info] P-F interval inspection rule
> To guarantee that a periodic condition inspection catches a developing defect before functional failure, the inspection interval $I_{\text{insp}}$ must be **at most half the P-F interval**:
>
> $$I_{\text{insp}} \le \frac{\text{P-F}}{2}$$
>
> For safety-critical rotating assets, plants tighten this to $\text{P-F}/3$ so a second reading confirms the trend before scheduling a shutdown.
>
> *(Moubray, Reliability-Centered Maintenance, Ch. 7)*

### 5.2 Reliability-Centered Maintenance (SAE JA1011) and FMECA

**Reliability-Centered Maintenance (RCM)** is a structured engineering framework formalized under **SAE JA1011** that selects maintenance tasks based on failure consequences rather than habit. Every compliant RCM analysis must answer seven questions in sequence:
1. What are the functions and performance standards of the asset in its operating context?
2. In what ways can it fail to fulfill its functions (functional failures)?
3. What causes each functional failure (failure modes)?
4. What happens when each failure occurs (failure effects)?
5. In what way does each failure matter (consequences: hidden, safety/environmental, operational, non-operational)?
6. What proactive task can predict or prevent each failure?
7. What default action applies if no suitable proactive task exists (failure-finding test, run-to-failure, or physical redesign)?

Teams prioritize failure modes using **FMECA (Failure Mode, Effects, and Criticality Analysis)** via the **Risk Priority Number**: $\text{RPN} = S \times O \times D$, where Severity ($S$), Occurrence ($O$), and Detection ($D$) are scored from 1 to 10. High-severity safety modes are addressed immediately even if their RPN appears moderate due to low occurrence.

### 5.3 Optimal preventive replacement economics

Suppose a planned preventive replacement costs $C_p$ (scheduled labor, parts, zero emergency production loss) while an unplanned breakdown costs $C_f$ ($C_f > C_p$ because it includes overtime, secondary damage, and lost production).

For a single asset with continuous survival function $R(t)$ replaced preventively at age $T$ or upon failure (whichever comes first), renewal theory gives the **long-run expected cost per unit time** *(Jardine & Tsang, Ch. 2)*:

$$C(T) = \frac{C_p R(T) + C_f \bigl[1 - R(T)\bigr]}{\int_0^T R(t)\,dt}$$

When $R(t) = e^{-\lambda t}$ (constant failure rate, $\beta = 1$), integrating the denominator gives $(1 - e^{-\lambda T})/\lambda$, and $C(T)$ decreases monotonically as $T \to \infty$ toward $\lambda C_f$. **Preventive replacement never saves money for constant-hazard-rate equipment**; it only saves money when the hazard rate increases with age ($\beta > 1$) and $C_f > C_p$.

For a fleet of $N$ identical wear-out components replaced together every $T$ periods (**block/group preventive replacement**, with individual breakdowns replaced on failure in between), the expected number of breakdowns $B_m$ in period $m$ satisfies the discrete renewal recursion *(Heizer & Render, Ch. 17; Jardine & Tsang, Ch. 2)*:

> [!info] Discrete block preventive replacement model
> Given empirical probability $p_m$ that a new unit fails during period $m$:
>
> $$B_m = N p_m + \sum_{j=1}^{m-1} B_j p_{m-j}$$
>
> Expected total fleet maintenance cost per period for block replacement interval $T$ is:
>
> $$\text{TC}(T) = \frac{N C_p + C_f \sum_{m=1}^{T} B_m}{T}$$
>
> Compare the lowest $\text{TC}(T^*)$ against the **Run-to-Failure (RTF)** steady-state baseline:
>
> $$\text{TC}_{\text{RTF}} = \frac{N}{\text{MTTF}} C_f, \qquad \text{MTTF} = \sum_{m} m\,p_m$$
>
> *(Heizer & Render, Operations Management, Ch. 17)*

> [!tip] Quick fact
> - **Two prerequisites for economical PM:** Both an **increasing failure rate** ($\beta > 1$, wear-out) and **$C_f > C_p$** must hold. If either fails, run-to-failure or CBM beats time-based PM.
> - **P-F rule:** Inspect at intervals $\le \text{P-F}/2$ (or $\text{P-F}/3$ for critical equipment).
> - **RCM standard:** SAE JA1011 requires all 7 questions and evaluates safety/environmental consequences before economic cost.

### 5.4 Worked example: optimal block PM interval and P-F inspection sizing

> [!example] Worked Example 5. Slurry Pump Impeller Block Replacement and Bearing P-F Interval
> **(a) Optimal block replacement.** A mining plant operates $N = 10$ identical slurry pumps whose abrasive-wear impellers fail with empirical monthly probabilities $p_1 = 0.05$, $p_2 = 0.15$, $p_3 = 0.35$, and $p_4 = 0.45$ (all units fail by Month 4). Planned preventive replacement costs $C_p = \text{PHP } 18{,}000/\text{pump}$, while an unplanned breakdown costs $C_f = \text{PHP } 90{,}000/\text{pump}$. Compute the expected monthly fleet cost for block replacement intervals $T = 1, 2, 3, 4$ months, compare with the run-to-failure baseline, and select the optimal policy.
>
> **(b) P-F inspection interval.** Vibration monitoring on the same pumps detects outer-race bearing spalling at $4.5\ \text{mm/s}$ RMS an average of 42 operating days before seizure. Determine the maximum and conservative vibration-route inspection intervals.
>
> **Basis.** Discrete renewal block-replacement recursion; steady-state RTF rate $N/\text{MTTF}$. *(Heizer & Render, Ch. 17; Moubray, Ch. 7)*
>
> **Part (a) Expected breakdowns per month ($B_m$)**
>
> - Month 1: $B_1 = N p_1 = 10(0.05) = 0.5000\ \text{failures}$
> - Month 2: $B_2 = N p_2 + B_1 p_1 = 10(0.15) + (0.5000)(0.05) = 1.5000 + 0.0250 = 1.5250\ \text{failures}$
> - Month 3: $B_3 = N p_3 + B_1 p_2 + B_2 p_1 = 10(0.35) + (0.5000)(0.15) + (1.5250)(0.05) = 3.5000 + 0.0750 + 0.07625 = 3.6513\ \text{failures}$
> - Month 4: $B_4 = N p_4 + B_1 p_3 + B_2 p_2 + B_3 p_1 = 10(0.45) + (0.5000)(0.35) + (1.5250)(0.15) + (3.6513)(0.05) = 4.5000 + 0.1750 + 0.22875 + 0.18256 = 5.0863\ \text{failures}$
>
> **Monthly cost comparison** ($N C_p = 10 \times \text{PHP } 18{,}000 = \text{PHP } 180{,}000$):
>
> | Interval $T$ (mo) | Cum. breakdowns $\sum B_m$ | PM cost/mo (PHP) | Breakdown cost/mo (PHP) | Total cost/mo (PHP) |
> |---|---|---|---|---|
> | 1 | 0.5000 | 180,000.00 | 45,000.00 | 225,000.00 |
> | **2** | **2.0250** | **90,000.00** | **91,125.00** | **181,125.00** |
> | 3 | 5.6763 | 60,000.00 | 170,287.50 | 230,287.50 |
> | 4 | 10.7626 | 45,000.00 | 242,157.66 | 287,157.66 |
>
> Check for $T = 2$ months: $\text{TC}(2) = \dfrac{180{,}000 + (2.0250)(90{,}000)}{2} = \dfrac{362{,}250}{2} = \text{PHP } 181{,}125.00/\text{mo}$
>
> Run-to-failure baseline:
>
> $\text{MTTF} = 1(0.05) + 2(0.15) + 3(0.35) + 4(0.45) = 0.05 + 0.30 + 1.05 + 1.80 = 3.20\ \text{months}$
>
> $\text{TC}_{\text{RTF}} = \dfrac{10\ \text{pumps}}{3.20\ \text{mo}}(\text{PHP } 90{,}000) = \text{PHP } 281{,}250.00/\text{mo}$
>
> Block replacement every 2 months saves $\text{PHP } 281{,}250 - \text{PHP } 181{,}125 = \text{PHP } 100{,}125/\text{mo}$ ($35.6\%$) compared with run-to-failure.
>
> **Part (b) P-F inspection interval**
>
> Maximum interval: $I_{\max} = \dfrac{42\ \text{days}}{2} = 21\ \text{days}$ (every 3 weeks)
>
> Conservative interval: $I_{\text{cons}} = \dfrac{42\ \text{days}}{3} = 14\ \text{days}$ (biweekly)
>
> > [!success] Answer
> > (a) Optimal block replacement interval is **$T^* = 2$ months** at **PHP 181,125/mo** (saving **PHP 100,125/mo** vs RTF at PHP 281,250/mo). (b) Maximum inspection interval is **21 days**; conservative biweekly interval is **14 days**.

![[sc-erp-maint-05-pm-optimization-pf.webp|680]]
*Figure 5. Left: Monthly PM, breakdown, and total fleet cost curves vs replacement interval $T$ showing minimum cost at $T^* = 2$ months (Worked Example 5a). Right: P-F curve illustrating potential failure detection at 4.5 mm/s and the $\le 21$-day inspection interval (Worked Example 5b).*

## 6. Engineering maintenance economics: Life-Cycle Costing (LCC), replacement and critical spares

Over the 15- to 25-year service life of a plant chiller, boiler, or air compressor, initial purchase price often accounts for only 15% to 25% of total expenditure; electricity, maintenance labor, spare parts, and downtime account for the rest. **Engineering maintenance economics** applies time-value-of-money tools from [[Evaluating Engineering Alternatives]] to asset selection, retirement timing, and insurance spare-parts provisioning.

### 6.1 Life-Cycle Costing (LCC) and economic life (minimum EUAC)

**Life-Cycle Costing (LCC)** discounts every cash outflow from acquisition through disposal to present value (or converts it into an **Equivalent Uniform Annual Cost, EUAC**) at the firm's Minimum Attractive Rate of Return ($i = \text{MARR}$):

$$\text{LCC} = C_{\text{acq}} + \text{PV}(\text{Energy}) + \text{PV}(\text{O\&M}) + \text{PV}(\text{Downtime}) - \text{PV}(\text{Salvage})$$

As a machine ages over $n$ years, two annual cost curves move in opposite directions:
- **Capital Recovery cost ($\text{CR}_n$)** falls as initial cost $P$ minus end-of-year-$n$ salvage value $S_n$ is spread over more years: $\text{CR}_n = P(A/P, i, n) - S_n(A/F, i, n)$.
- **Equivalent annual O&M cost ($\text{EUAC}_{\text{O\&M},n}$)** rises as wear increases repair bills, fuel/power consumption, and unplanned downtime.

The retention period $n^*$ that minimizes $\text{EUAC}_{\text{total}}(n) = \text{CR}_n + \text{EUAC}_{\text{O\&M},n}$ is the asset's **economic life** *(Sullivan et al., Ch. 9; Jardine & Tsang, Ch. 5)*.

### 6.2 Defender vs Challenger replacement analysis

When deciding whether to keep an existing aging machine (the **Defender**) for one more year or replace it now with a new model (the **Challenger**), apply the **outsider viewpoint (sunk-cost rule)**:

> [!info] Defender vs Challenger marginal cost rule
> - **Ignore the defender's original purchase price and accounting book value**; both are sunk costs. Value the defender at its **current net market (trade-in) value** $\text{MV}_0$ (plus any immediate overhaul cost needed to keep it running).
> - If the defender's annual O&M costs are strictly rising, compute its **1-year marginal cost** of keeping it one more year:
>
> $$\text{MC}_{\text{defender}} = \text{MV}_0 (1 + i) - \text{MV}_1 + \text{O\&M}_1$$
>
> - **Decision rule:** Replace immediately if $\text{MC}_{\text{defender}} > \text{EUAC}_{\text{challenger}}^*$; keep the defender for one more year if $\text{MC}_{\text{defender}} \le \text{EUAC}_{\text{challenger}}^*$.
>
> *(Sullivan, Wicks & Koelling, Engineering Economy, Ch. 9)*

### 6.3 Critical slow-moving spare parts (Poisson insurance spares)

Classical EOQ and normal-distribution safety stock from [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]] break down for expensive, slow-moving **insurance spares** such as a PHP 450,000 boiler feed-pump mechanical cartridge or a custom turbine governor that fails only once or twice a year. Demand during a 3- to 6-month procurement lead time is a small discrete integer ($0, 1, 2, \dots$) that follows a skewed count distribution.

Because random equipment failures arrive as a **Poisson process** (Section 4.1), the number of spares demanded during replenishment lead time $L$ follows a **Poisson distribution** with mean $\mu = \lambda L$ (where $\lambda$ is total fleet failure rate per year and $L$ is lead time in years):

> [!info] Poisson critical spare-parts provisioning
> The probability of experiencing zero stockouts during lead time when stocking $s$ spares is:
>
> $$P(X \le s) = \sum_{k=0}^{s} \frac{\mu^k e^{-\mu}}{k!}, \qquad \mu = \lambda L$$
>
> Choose the smallest integer $s$ that meets the target protection level $P(X \le s) \ge 1 - \alpha$ (commonly 95% or 99% for Vital plant spares).
>
> *(Jardine & Tsang, Maintenance, Replacement, and Reliability, Ch. 4)*

> [!tip] Quick fact
> - **Sunk-cost trap:** In replacement analysis, the defender's purchase price and book value are excluded; only **current market value** enters the calculation.
> - **Economic life:** Minimum $\text{EUAC}(n)$ balances falling capital recovery against rising O&M costs.
> - **Slow-moving spares:** When expected lead-time demand $\mu = \lambda L < 5$, use the **Poisson** distribution, never the normal $Z$-table.

### 6.4 Worked example: compressor economic life, replacement check and Poisson spares

> [!example] Worked Example 6. Industrial Compressor Economic Life and Boiler Pump Insurance Spares
> **(a) Economic life and Defender check.** A new rotary-screw air compressor costs $P = \text{PHP } 1{,}200{,}000$ at MARR $i = 12\%$. Estimated year-end salvage values and annual O&M costs are:
> - Year 1: $S_1 = \text{PHP } 850{,}000$, $\text{O\&M}_1 = \text{PHP } 120{,}000$
> - Year 2: $S_2 = \text{PHP } 620{,}000$, $\text{O\&M}_2 = \text{PHP } 180{,}000$
> - Year 3: $S_3 = \text{PHP } 450{,}000$, $\text{O\&M}_3 = \text{PHP } 260{,}000$
> - Year 4: $S_4 = \text{PHP } 320{,}000$, $\text{O\&M}_4 = \text{PHP } 380{,}000$
> - Year 5: $S_5 = \text{PHP } 220{,}000$, $\text{O\&M}_5 = \text{PHP } 540{,}000$
>
> Find the challenger's economic life $n^*$ and minimum EUAC. Then decide whether to replace an existing 4-year-old defender (originally bought for PHP 1,100,000, current trade-in market value $\text{MV}_0 = \text{PHP } 320{,}000$, next-year salvage $\text{MV}_1 = \text{PHP } 220{,}000$, next-year O&M $= \text{PHP } 540{,}000$).
>
> **(b) Poisson critical spares.** A fleet of boiler feed pumps experiences cartridge seal failures at a combined rate of $\lambda = 2.4\ \text{failures/yr}$ with a vendor replenishment lead time of $L = 4\ \text{months}$. Find the minimum number of spare cartridges $s$ needed to achieve at least 95% protection against stockout, and at least 99% protection.
>
> **Basis.** Discrete end-of-year compounding at $i = 12\%$; Poisson demand arrivals. *(Sullivan et al., Ch. 9; Jardine & Tsang, Ch. 4)*
>
> **Part (a) Challenger economic life (EUAC)**
>
> Using $(A/P, 12\%, n) = \dfrac{0.12(1.12)^n}{(1.12)^n - 1}$ and $(A/F, 12\%, n) = \dfrac{0.12}{(1.12)^n - 1}$:
>
> | Year $n$ | $(A/P, 12\%, n)$ | $(A/F, 12\%, n)$ | $\text{CR}_n$ (PHP) | $\text{EUAC}_{\text{O\&M},n}$ (PHP) | Total $\text{EUAC}(n)$ (PHP) |
> |---|---|---|---|---|---|
> | 1 | 1.12000 | 1.00000 | 494,000.00 | 120,000.00 | 614,000.00 |
> | 2 | 0.59170 | 0.47170 | 417,584.91 | 148,301.89 | 565,886.79 |
> | **3** | **0.41635** | **0.29635** | **366,261.74** | **181,403.51** | **547,665.24** |
> | 4 | 0.32923 | 0.20923 | 328,126.30 | 222,956.73 | 551,083.04 |
> | 5 | 0.27741 | 0.15741 | 298,261.54 | 272,862.43 | 571,123.97 |
>
> Sample Year 3 verification:
>
> $\text{CR}_3 = (1{,}200{,}000)(0.41635) - (450{,}000)(0.29635) = 499{,}618.78 - 133{,}357.04 = \text{PHP } 366{,}261.74$
>
> $\text{PV}_{\text{O\&M},3} = \dfrac{120{,}000}{1.12} + \dfrac{180{,}000}{1.12^2} + \dfrac{260{,}000}{1.12^3} = 107{,}142.86 + 143{,}497.45 + 185{,}062.86 = \text{PHP } 435{,}703.17$
>
> $\text{EUAC}_{\text{O\&M},3} = (435{,}703.17)(0.41635) = \text{PHP } 181{,}403.51$
>
> $\text{EUAC}_{\text{total}}(3) = 366{,}261.74 + 181{,}403.51 = \text{PHP } 547{,}665.24/\text{yr}$ (minimum at **$n^* = 3$ years**)
>
> **Defender 1-year marginal cost** (ignoring sunk PHP 1,100,000 original price):
>
> $\text{MC}_{\text{defender}} = (\text{PHP } 320{,}000)(1.12) - \text{PHP } 220{,}000 + \text{PHP } 540{,}000 = 358{,}400 - 220{,}000 + 540{,}000 = \text{PHP } 678{,}400/\text{yr}$
>
> Since $\text{PHP } 678{,}400 > \text{PHP } 547{,}665.24$, **replace the defender immediately**.
>
> **Part (b) Poisson critical spares**
>
> Expected failures during lead time: $\mu = \lambda L = (2.4\ \text{yr}^{-1})(4/12\ \text{yr}) = 0.80\ \text{failures}$, with $e^{-0.80} = 0.44933$:
>
> - $s = 0$: $P(X = 0) = 0.4493 \implies P(X \le 0) = 44.93\%$
> - $s = 1$: $P(X = 1) = (0.80)(0.44933) = 0.3595 \implies P(X \le 1) = 80.88\%$
> - $s = 2$: $P(X = 2) = \dfrac{0.80^2}{2}(0.44933) = 0.1438 \implies P(X \le 2) = 95.26\%$ ($\ge 95\%$)
> - $s = 3$: $P(X = 3) = \dfrac{0.80^3}{6}(0.44933) = 0.0383 \implies P(X \le 3) = 99.09\%$ ($\ge 99\%$)
>
> > [!success] Answer
> > (a) Economic life **$n^* = 3$ years** with minimum **EUAC = PHP 547,665/yr**; defender marginal cost is **PHP 678,400/yr**, so **replace now**. (b) Stock **$s = 2$ spares** for $\ge 95\%$ protection ($95.26\%$) or **$s = 3$ spares** for $\ge 99\%$ protection ($99.09\%$).

![[sc-erp-maint-06-lcc-economic-life.webp|680]]
*Figure 6. Left: Compressor capital recovery, O&M, and total EUAC curves showing economic life $n^* = 3$ years (Worked Example 6a). Right: Cumulative Poisson no-stockout probability vs spare cartridges stocked for $\mu = 0.80$ (Worked Example 6b).*

## 7. Integrated plant operations: connecting supply chain, ERP/CMMS and maintenance economics

In modern industrial plants governed by **ISO 55000** (Asset Management), supply chain resilience, ERP systems, and maintenance engineering operate as a single closed loop rather than three isolated departments:

1. **Condition sensors detect degradation early:** Accelerometers, oil-debris counters, and temperature probes flag a developing fault at Point P inside the P-F interval (Section 5) before the asset reaches functional failure.
2. **ERP/CMMS converts alerts into scheduled work orders:** The Plant Maintenance (PM/CMMS) module inside ERP automatically generates a work order, checks the equipment Bill of Materials, reserves the required bearings and seals in the warehouse, and schedules the repair during a planned outage window.
3. **Resilient spare-parts supply chain cuts MLDT:** MRP triggers replenishment orders to qualified dual-source vendors (Section 2) while Poisson stocking rules (Section 6) hold critical insurance spares on site. Eliminating spare-parts waiting shrinks Mean Logistics Delay Time (MLDT) from days to hours.
4. **Economic payoff appears in $A_o$ and NPV:** Lower unplanned downtime raises Operational Availability ($A_o$) and OEE (Section 4), while lower breakdown frequency reduces annual repair spend. Management justifies the capital outlay for sensors, ERP-CMMS integration, and strategic spare stock by discounting net annual savings over the project horizon using NPV and simple payback from [[Evaluating Engineering Alternatives]].

> [!tip] Quick fact
> - **Where downtime actually lives:** In many industrial plants, logistics waiting time (MLDT) accounts for 60% to 80% of total Mean Downtime; ERP-linked spare provisioning often raises $A_o$ faster than buying a more expensive machine.
> - **ISO 55000 alignment:** Asset management decisions balance **cost, risk, and performance** over the full asset life cycle rather than minimizing the maintenance department's budget in isolation.

### 7.1 Worked example: integrated CBM, ERP-CMMS and dual-source spares ROI

> [!example] Worked Example 7. Financial Justification of an Integrated Plant Reliability Upgrade
> A power-plant turbine lube-oil pump system currently runs under a reactive maintenance policy with single-source overseas spares. It averages $3.0$ unplanned breakdowns/year, each requiring $\text{MTTR} = 10\ \text{hr}$ active repair plus $\text{MLDT} = 38\ \text{hr}$ waiting for spares ($\text{MDT} = 48\ \text{hr/failure}$). Production downtime costs PHP 60,000/hr and direct emergency repair costs PHP 95,000/failure.
>
> Plant engineering proposes an integrated upgrade costing $\text{CAPEX} = \text{PHP } 3{,}500{,}000$ upfront (online vibration sensors, ERP-CMMS auto-MRP integration, and initial local dual-source spare stock). Under the upgraded system:
> - Unplanned breakdowns drop to $0.5$/year with $\text{MTTR} = 8\ \text{hr}$ and $\text{MLDT} = 4\ \text{hr}$ ($\text{MDT} = 12\ \text{hr/failure}$).
> - Condition monitoring triggers $2.0$ planned interventions/year executed during scheduled outages (zero production downtime loss, direct planned repair cost PHP 55,000 each).
> - Ongoing annual program costs add PHP 360,000/yr for CBM/ERP software support and PHP 240,000/yr for extra dual-source spare holding.
>
> Compute baseline vs upgraded annual operating cost, operational availability ($8{,}760\ \text{hr/yr}$), net annual savings, simple payback period, and 5-year NPV at 12% MARR.
>
> **Basis.** Constant annual cash flows over 5 years; zero salvage value at Year 5; 8,760 operating hours/year. *(Jardine & Tsang, Ch. 5; Sullivan et al., Ch. 5)*
>
> **Step 1. Baseline annual cost and availability**
>
> Annual downtime: $(3.0\ \text{failures/yr})(48\ \text{hr/failure}) = 144.0\ \text{hr/yr}$
>
> $A_{o,\text{base}} = \dfrac{8{,}760 - 144.0}{8{,}760} = 0.98356 = 98.36\%$
>
> Downtime loss: $(144.0\ \text{hr/yr})(\text{PHP } 60{,}000/\text{hr}) = \text{PHP } 8{,}640{,}000/\text{yr}$
>
> Direct repair cost: $(3.0)(\text{PHP } 95{,}000) = \text{PHP } 285{,}000/\text{yr}$
>
> Total baseline cost: $8{,}640{,}000 + 285{,}000 = \text{PHP } 8{,}925{,}000/\text{yr}$
>
> **Step 2. Upgraded annual cost and availability**
>
> Annual unplanned downtime: $(0.5\ \text{failures/yr})(12\ \text{hr/failure}) = 6.0\ \text{hr/yr}$
>
> $A_{o,\text{new}} = \dfrac{8{,}760 - 6.0}{8{,}760} = 0.99932 = 99.93\%$
>
> Downtime loss: $(6.0\ \text{hr/yr})(\text{PHP } 60{,}000/\text{hr}) = \text{PHP } 360{,}000/\text{yr}$
>
> Direct repair cost: $(0.5)(\text{PHP } 95{,}000) + (2.0)(\text{PHP } 55{,}000) = 47{,}500 + 110{,}000 = \text{PHP } 157{,}500/\text{yr}$
>
> Program and holding cost: $360{,}000 + 240{,}000 = \text{PHP } 600{,}000/\text{yr}$
>
> Total upgraded cost: $360{,}000 + 157{,}500 + 600{,}000 = \text{PHP } 1{,}117{,}500/\text{yr}$
>
> **Step 3. Savings, payback and 5-year NPV at 12%**
>
> Net annual savings: $A_{\text{sav}} = 8{,}925{,}000 - 1{,}117{,}500 = \text{PHP } 7{,}807{,}500/\text{yr}$
>
> Simple payback: $\dfrac{\text{PHP } 3{,}500{,}000}{\text{PHP } 7{,}807{,}500/\text{yr}} = 0.45\ \text{years}$ ($\approx 5.4\ \text{months}$)
>
> Present-worth factor: $(P/A, 12\%, 5) = \dfrac{(1.12)^5 - 1}{0.12(1.12)^5} = 3.6048$
>
> $\text{NPV} = (\text{PHP } 7{,}807{,}500)(3.6048) - \text{PHP } 3{,}500{,}000 = 28{,}144{,}290.20 - 3{,}500{,}000 = \text{PHP } 24{,}644{,}290$
>
> > [!success] Answer
> > Operational availability rises from **$98.36\%$ to $99.93\%$**; annual cost drops from **PHP 8.93M to PHP 1.12M** (net savings **PHP 7,807,500/yr**); simple payback is **0.45 years**; 5-year **$\text{NPV} = \text{PHP } 24.64\text{M}$** (strongly justified).

![[sc-erp-maint-07-integrated-plant-loop.webp|680]]
*Figure 7. Left: Closed-loop integration of CBM sensors, ERP/CMMS work orders, resilient spare supply chains, and plant financial performance. Right: Annual cost breakdown before and after upgrade (Worked Example 7).*

## 8. Self-checks

> [!question]- 1. A company consolidates 9 regional warehouses into 1 central warehouse. If regional demands are completely independent ($\rho = 0$), by what percentage does total safety stock drop? What happens if all 9 regions have perfectly correlated demand ($\rho = 1$)?
> > [!success]- Answer
> > At $\rho = 0$, centralized safety stock is $1/\sqrt{9} = 1/3$ of decentralized stock, a **66.7% reduction**. At $\rho = 1$, $\sqrt{(1 + 8(1))/9} = 1.0$, so consolidation saves **0%** safety stock.

> [!question]- 2. Why does cutting replenishment lead time $L$ in half reduce the bullwhip effect by more than half?
> > [!success]- Answer
> > In the Chen et al. bound $1 + 2L/p + 2L^2/p^2$, lead time enters quadratically through $2L^2/p^2$, and that stage amplification compounds to the $k$-th power across $k$ serial echelons without shared POS data.

> [!question]- 3. Two independent suppliers each have 90% availability. Why is their parallel availability 99%, and when does that formula fail in practice?
> > [!success]- Answer
> > $A_{\text{parallel}} = 1 - (1 - 0.90)(1 - 0.90) = 0.99$ because both must fail simultaneously for supply to stop. The formula fails under **common-cause disruptions** (both suppliers relying on the same port, sub-tier foundry, or power grid).

> [!question]- 4. Basic MRP explodes a Bill of Materials and releases 150 standard hours of turning jobs to a shop whose rated capacity is 120 standard hours. Why did MRP allow this, and which ERP/MRP II module catches it?
> > [!success]- Answer
> > Basic MRP assumes **infinite capacity** and checks only material availability and lead times. **Capacity Requirements Planning (CRP)** converts planned orders into work-center hours, flags the 30-std-hr overload, and feeds back to adjust the MPS or schedule overtime.

> [!question]- 5. A machine has a constant failure rate $\lambda = 0.001\ \text{hr}^{-1}$ ($\text{MTBF} = 1{,}000\ \text{hr}$). Does replacing its parts preventively every 500 hours reduce its failure rate?
> > [!success]- Answer
> > **No.** Under a constant hazard rate ($\beta = 1$, exponential distribution), a 500-hour-old part has the exact same conditional failure probability over the next hour as a brand-new part (memoryless property). Time-based PM only increases maintenance cost and risks assembly-induced infant mortality.

> [!question]- 6. During an 8-hour shift (480 min), a plant has a 30-minute scheduled lunch break and 30 minutes of unplanned breakdown. What is the OEE Availability factor?
> > [!success]- Answer
> > Subtract the scheduled break first: $\text{PPT} = 480 - 30 = 450\ \text{min}$. Run time is $450 - 30 = 420\ \text{min}$. Availability $= 420 / 450 = 93.33\%$ (never $420 / 480 = 87.5\%$).

> [!question]- 7. An existing 5-year-old chiller was purchased for PHP 2,000,000, has a book value of PHP 800,000, and can be sold today for PHP 500,000. Which figure enters the Defender vs Challenger replacement analysis?
> > [!success]- Answer
> > Only the **current market value of PHP 500,000**. Both the PHP 2,000,000 purchase price and the PHP 800,000 accounting book value are sunk costs and are excluded from economic replacement decisions.

> [!question]- 8. Why does a plant engineer use the Poisson distribution instead of EOQ or a normal $Z$-table when sizing standby rotor spares that fail 0.8 times per lead time?
> > [!success]- Answer
> > EOQ assumes smooth, continuous demand without stockout risk, and the normal distribution is symmetric and assigns nonzero probability to negative demand when the mean $\mu < 5$. The Poisson distribution accurately models discrete, low-frequency random failure arrivals during lead time.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Risk pooling and bullwhip amplification
- **Spot it:** Multiple warehouses consolidated into one ($n$, $\rho$); or moving-average forecast window $p$ and lead time $L$ across $k$ supply chain stages.
- **3-Minute Steps:**
  1. Compute decentralized safety stock $SS_{\text{decentral}} = n Z \sigma_d \sqrt{L}$.
  2. Multiply by $\sqrt{[1 + (n-1)\rho]/n}$ (which simplifies to $1/\sqrt{n}$ when $\rho = 0$).
  3. For bullwhip, compute single-stage factor $K_1 = 1 + 2L/p + 2L^2/p^2$, then raise to power $k$ for $k$ stages.
- **Traps & conventions:** Keep $L$ and $p$ in identical time units (both weeks or both days). For std dev amplification, take $\sqrt{K_k}$.
- **Sanity check:** Centralized safety stock must lie between $SS_{\text{decentral}}/\sqrt{n}$ and $SS_{\text{decentral}}$ whenever $\rho \ge 0$.

### Pattern 2. TTS vs TTR disruption gap and dual-sourcing break-even
- **Spot it:** On-hand stock, pipeline stock, daily demand, recovery days TTR; or primary vs backup unit costs ($c_1, c_2$), split $\alpha$, retainer $F_b$, disruption probability $p_d$.
- **3-Minute Steps:**
  1. Compute $\text{TTS} = (I_{\text{oh}} + I_{\text{pipe}})/d$. If $\text{TTR} > \text{TTS}$, multiply gap $(\text{TTR} - \text{TTS})$ by daily downtime cost $c_{\text{down}}$.
  2. For dual-sourcing, compute $\text{EAC}_{\text{single}} = Dc_1 + p_d L_{\text{disrupt}}$ and $\text{EAC}_{\text{dual}} = D[\alpha c_1 + (1-\alpha)c_2] + F_b + p_d L_{\text{res}}$.
  3. Break-even probability: $p_d^* = [D(1-\alpha)(c_2 - c_1) + F_b] / (L_{\text{disrupt}} - L_{\text{res}})$.
- **Traps & conventions:** Exclude pipeline stock trapped inside the disrupted port from $I_{\text{pipe}}$.
- **Sanity check:** $p_d^*$ must be between 0 and 1; if $p_d > p_d^*$, dual-sourcing has the lower expected annual cost.

### Pattern 3. CRP work-center overload and Discrete ATP
- **Spot it:** Machines, shifts, $U$, $E$, job setup/run times $(S_i, Q_i, t_i)$; or MPS receipts and confirmed customer orders over weeks.
- **3-Minute Steps:**
  1. Compute $\text{Rated Capacity} = (\text{Machines})(\text{Shifts})(\text{hr/shift})(\text{days}) \times U \times E$.
  2. Sum $\text{Load} = \sum (S_i + Q_i t_i)$. If overloaded, $\text{OT}_{\text{actual}} = (\text{Load} - \text{Rated Capacity})/E$.
  3. For ATP: Period 1 uses $\text{BOH} + \text{MPS}_1 - \sum\text{Orders before next MPS}$; later MPS rows use $\text{MPS}_t - \sum\text{Orders before next MPS}$.
- **Traps & conventions:** Never include BOH in Week 2+ discrete ATP rows. Divide std-hr overload by $E$ (not multiply).
- **Sanity check:** Sum of all discrete ATP values equals $\text{BOH} + \sum\text{MPS} - \sum\text{Customer Orders}$.

### Pattern 4. Reliability, availability ($A_i$ vs $A_o$) and OEE
- **Spot it:** Constant failure rate $\lambda$ (or MTBF), MTTR, MLDT; or shift minutes, planned breaks, downtime, ideal cycle time, total and defective parts.
- **3-Minute Steps:**
  1. $\text{MTBF} = 1/\lambda$, $R(t) = e^{-\lambda t}$, $A_i = \text{MTBF}/(\text{MTBF}+\text{MTTR})$, $A_o = \text{MTBF}/(\text{MTBF}+\text{MTTR}+\text{MLDT})$.
  2. For OEE: $\text{PPT} = \text{Shift} - \text{Planned Breaks}$; $\text{Run Time} = \text{PPT} - \text{Unplanned Downtime}$.
  3. Multiply $A = \text{Run}/\text{PPT}$, $P = (\text{ICT} \times \text{Total})/\text{Run}$, $Q = \text{Good}/\text{Total}$.
- **Traps & conventions:** Never leave planned breaks inside PPT. Cross-check OEE directly via $(\text{Good} \times \text{ICT})/\text{PPT}$.
- **Sanity check:** $A_o \le A_i < 1.0$, and OEE cannot exceed any single factor ($A, P, Q$).

### Pattern 5. Optimal block PM interval and P-F inspection sizing
- **Spot it:** Fleet size $N$, monthly failure probabilities $p_m$, planned cost $C_p$, breakdown cost $C_f$; or P-F days.
- **3-Minute Steps:**
  1. Compute $B_1 = Np_1$, $B_2 = Np_2 + B_1 p_1$, $B_3 = Np_3 + B_1 p_2 + B_2 p_1$, etc.
  2. For each interval $T$, compute $\text{TC}(T) = (N C_p + C_f \sum_{m=1}^{T} B_m)/T$.
  3. Compare minimum $\text{TC}(T^*)$ against $\text{TC}_{\text{RTF}} = (N / \sum m p_m) C_f$.
  4. For CBM, set inspection interval $\le \text{P-F}/2$.
- **Traps & conventions:** Remember to include replacement-of-replacement failures ($B_j p_{m-j}$) in $B_m$ for $m \ge 2$.
- **Sanity check:** If $C_f \le C_p$ or failure rate is constant, RTF is always cheaper than block PM.

### Pattern 6. Economic life (EUAC), replacement and Poisson critical spares
- **Spot it:** Asset initial cost $P$, MARR $i$, salvage values $S_n$, rising $\text{O\&M}_n$, defender market value $\text{MV}_0$; or low failure rate $\lambda$ with lead time $L$.
- **3-Minute Steps:**
  1. For each year $n$: $\text{CR}_n = P(A/P, i, n) - S_n(A/F, i, n)$ and $\text{EUAC}_{\text{O\&M},n} = [\sum \text{O\&M}_k (1+i)^{-k}](A/P, i, n)$. Pick $n^*$ with lowest total EUAC.
  2. Defender marginal cost: $\text{MC}_{\text{def}} = \text{MV}_0(1+i) - \text{MV}_1 + \text{O\&M}_1$. Replace if $\text{MC}_{\text{def}} > \text{EUAC}^*$.
  3. For Poisson spares: compute $\mu = \lambda L$ (consistent time units), then sum $e^{-\mu}\mu^k/k!$ from $k = 0$ until cumulative probability meets target.
- **Traps & conventions:** Convert lead time $L$ from months to years when $\lambda$ is per year. Ignore defender book value.
- **Sanity check:** $\text{CR}_n$ strictly falls with $n$ while $\text{EUAC}_{\text{O\&M},n}$ strictly rises, so total EUAC forms a U-shaped curve.

### Pattern 7. Maintenance upgrade ROI and NPV
- **Spot it:** Before/after failure rates, MDT hours, hourly downtime cost, repair cost, CAPEX, MARR, and project life $n$.
- **3-Minute Steps:**
  1. Compute baseline annual total cost: $(\text{Failures})(\text{MDT})(c_{\text{hr}}) + (\text{Failures})(c_{\text{rep}})$.
  2. Compute upgraded annual total cost: remaining unplanned downtime + unplanned/planned repair + annual program/holding fees.
  3. Find $A_{\text{sav}} = \text{Base} - \text{New}$, $\text{Payback} = \text{CAPEX}/A_{\text{sav}}$, and $\text{NPV} = A_{\text{sav}}(P/A, i, n) - \text{CAPEX}$.
- **Traps & conventions:** Scheduled CBM interventions done inside planned outages carry zero unplanned production-downtime penalty.
- **Sanity check:** Simple payback must be shorter than project life $n$ for NPV to be positive at $i > 0$.

## Appendix A. Formula sheet

### Supply chain mechanics and resilience
- **Risk pooling (independent):** $SS_{\text{central}} = \dfrac{SS_{\text{decentral}}}{\sqrt{n}}$
- **Risk pooling (correlated $\rho$):** $\dfrac{SS_{\text{central}}}{SS_{\text{decentral}}} = \sqrt{\dfrac{1 + (n-1)\rho}{n}}$
- **Bullwhip lower bound ($k$ stages):** $\dfrac{\text{Var}(q_k)}{\text{Var}(D)} \ge \left(1 + \dfrac{2L}{p} + \dfrac{2L^2}{p^2}\right)^k$
- **Inventory turnover and WOS:** $\text{Turns} = \dfrac{\text{COGS}}{\bar{I}}$, $\quad \text{WOS} = \dfrac{52}{\text{Turns}}$
- **Cash-to-Cash cycle:** $\text{C2C} = \text{DIO} + \text{DSO} - \text{DPO}$
- **Time-to-Survive and loss:** $\text{TTS} = \dfrac{I_{\text{oh}} + I_{\text{pipe}}}{d}$, $\quad L_{\text{disrupt}} = \max(0, \text{TTR} - \text{TTS})\,c_{\text{down}}$
- **Dual-sourcing break-even:** $p_d^* = \dfrac{D(1-\alpha)(c_2 - c_1) + F_b}{L_{\text{disrupt}} - L_{\text{res}}}$
- **Parallel supplier availability:** $A_{\text{parallel}} = 1 - \prod_{i=1}^{m}(1 - A_i)$

### ERP, CRP and ATP
- **Rated capacity:** $\text{Cap}_{\text{rated}} = (\text{Machines})(\text{Shifts})(\text{Hours/shift})(\text{Days/wk})\,U\,E$
- **Work-center load:** $\text{Load}_k = \sum_i (S_i + Q_i t_i)$, $\quad \text{OT}_{\text{actual}} = \dfrac{\text{Load}_k - \text{Cap}_{\text{rated}}}{E}$
- **Discrete ATP (Period 1):** $\text{ATP}_1 = \text{BOH} + \text{MPS}_1 - \sum \text{Orders before next MPS}$
- **Discrete ATP (Period $t > 1$ with MPS):** $\text{ATP}_t = \text{MPS}_t - \sum \text{Orders before next MPS}$

### Reliability, availability and OEE
- **Exponential reliability:** $R(t) = e^{-\lambda t}$, $\quad \text{MTBF} = \dfrac{1}{\lambda}$
- **Weibull hazard rate:** $h(t) = \dfrac{\beta}{\eta}\left(\dfrac{t}{\eta}\right)^{\beta - 1}$ ($\beta < 1$ infant mortality, $\beta = 1$ constant, $\beta > 1$ wear-out)
- **Availability levels:** $A_i = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$, $\quad A_a = \dfrac{\text{MTBM}}{\text{MTBM} + \bar{M}}$, $\quad A_o = \dfrac{\text{MTBM}}{\text{MTBM} + \text{MDT}}$
- **OEE:** $\text{OEE} = A \times P \times Q = \dfrac{\text{Good Parts} \times \text{Ideal Cycle Time}}{\text{PPT}}$

### Maintenance optimization, LCC and critical spares
- **P-F inspection interval:** $I_{\text{insp}} \le \dfrac{\text{P-F}}{2}$
- **Continuous age replacement:** $C(T) = \dfrac{C_p R(T) + C_f [1 - R(T)]}{\int_0^T R(t)\,dt}$
- **Discrete block replacement:** $B_m = N p_m + \sum_{j=1}^{m-1} B_j p_{m-j}$, $\quad \text{TC}(T) = \dfrac{N C_p + C_f \sum_{m=1}^{T} B_m}{T}$
- **Run-to-Failure baseline:** $\text{TC}_{\text{RTF}} = \dfrac{N}{\text{MTTF}} C_f$, $\quad \text{MTTF} = \sum m p_m$
- **Capital recovery:** $\text{CR}_n = P(A/P, i, n) - S_n(A/F, i, n)$
- **Defender 1-year marginal cost:** $\text{MC}_{\text{def}} = \text{MV}_0(1 + i) - \text{MV}_1 + \text{O\&M}_1$
- **Poisson critical spares:** $P(X \le s) = \sum_{k=0}^{s} \dfrac{(\lambda L)^k e^{-\lambda L}}{k!}$

## Appendix B. Board traps

1. **Ignoring demand correlation in risk pooling:** Using $1/\sqrt{n}$ when regional demands are positively correlated ($\rho > 0$) overstates safety-stock savings.
2. **Mixing units in the bullwhip formula:** Plugging lead time $L$ in days and moving-average window $p$ in weeks gives a wrong amplification ratio; convert both to the same unit first.
3. **Confusing variance amplification with standard deviation amplification:** Chen et al. bounds $\text{Var}(q)/\text{Var}(D)$; take the square root before comparing order standard deviations.
4. **Assuming parallel reliability for co-located suppliers:** Two vendors shipping through the same port experience common-cause failure; $1 - (1-A_1)(1-A_2)$ requires independent disruption risk.
5. **Multiplying CRP overload by efficiency $E$:** Because operators produce fewer than 1.0 standard hours per clock hour when $E < 1$, actual overtime clock hours equal $\Delta H_{\text{std}} / E$, never $\Delta H_{\text{std}} \times E$.
6. **Adding Beginning On-Hand to every ATP period:** BOH enters Period 1 discrete ATP only; adding it to later MPS rows double-counts inventory.
7. **Equating $R(\text{MTBF})$ to 50%:** For exponential reliability, $R(\text{MTBF}) = e^{-1} = 36.8\%$; the median life (50% survival) is $\text{MTBF} \times \ln 2 = 0.693\,\text{MTBF}$.
8. **Leaving scheduled breaks inside OEE Planned Production Time:** Planned meal breaks, holidays, and scheduled non-operating shifts are subtracted before computing PPT; they are excluded from OEE Availability loss.
9. **Scheduling time-based PM on constant-failure-rate equipment:** Preventive replacement lowers cost only when $\beta > 1$ (wear-out) and $C_f > C_p$.
10. **Omitting secondary failures in block replacement:** In Month 2 and beyond, units replaced after early breakdowns can fail again ($B_j p_{m-j}$); skipping those terms underestimates breakdown cost.
11. **Using book value or purchase price for a Defender:** Both are sunk costs; always value the Defender at current net market (trade-in) value $\text{MV}_0$.
12. **Applying normal safety stock to slow-moving spares:** When expected lead-time demand $\mu = \lambda L$ is small (below 5), the symmetric normal approximation underestimates tail stockouts; use the Poisson cumulative distribution.

## Appendix C. Source index

### Source mapping

| Authoritative reference / standard | Scope covered in this pack | Pack sections |
|---|---|---|
| Simchi-Levi, Kaminsky & Simchi-Levi, *Designing and Managing the Supply Chain* (3rd ed.) | Risk pooling (Ch. 2), bullwhip effect and Chen et al. bound (Ch. 5), TTS/TTR disruption resilience (Ch. 10) | Sections 1, 2 |
| Chopra & Meindl, *Supply Chain Management* (7th ed.) | Financial C2C metrics (Ch. 3), correlated risk pooling (Ch. 12), dual-sourcing economics (Ch. 15) | Sections 1, 2 |
| Heizer & Render, *Operations Management* (13th ed.) | Supply chain ratios (Ch. 11), ERP/MRP II/CRP/ATP (Ch. 14), maintenance, reliability, OEE, block PM (Ch. 17) | Sections 1, 3, 4, 5 |
| Jardine & Tsang, *Maintenance, Replacement, and Reliability* (2nd ed.) | Availability levels $A_i, A_a, A_o$ (Ch. 1), age/block PM optimization (Ch. 2), Poisson spares (Ch. 4), economic life & LCC (Ch. 5) | Sections 4, 5, 6, 7 |
| Moubray, *Reliability-Centered Maintenance* (2nd ed.); SAE JA1011; ISO 55000 | RCM 7 questions, FMECA/RPN, P-F curve inspection rule, integrated asset management | Sections 5, 7 |
| Sullivan, Wicks & Koelling, *Engineering Economy* (17th ed.) | NPV/payback (Ch. 5), economic life EUAC and Defender vs Challenger marginal cost (Ch. 9) | Sections 3, 6, 7 |
| Prerequisite vault pack: [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]] | Foundation EOQ/ROP/SS, ABC/VED, basic MRP, capacity $U$ and $E$ | Assumed background, Sections 1, 2, 3, 6 |

### Figure specifications (`Images/`)

| Figure | Filename | Description | Basis |
|---|---|---|---|
| Figure 1 | `sc-erp-maint-01-bullwhip-pooling.webp` | Two-panel plot: 3-stage bullwhip variance amplification ($L=4$ vs $L=2$ wk) and risk-pooling safety-stock ratio vs $n$ for $\rho=0, 0.30, 0.60$ | Worked Example 1 |
| Figure 2 | `sc-erp-maint-02-resilience-tts-ttr.webp` | Two-panel plot: TTS vs TTR bearing inventory drawdown gap and single-source vs 75/25 dual-source EAC crossover | Worked Example 2 |
| Figure 3 | `sc-erp-maint-03-erp-crp-architecture.webp` | Two-panel diagram: closed-loop ERP/MRP II architecture with unified database and CRP work-center overload bar chart | Section 3, Worked Example 3a |
| Figure 4 | `sc-erp-maint-04-bathtub-oee.webp` | Two-panel plot: bathtub hazard curve ($\beta < 1, \beta = 1, \beta > 1$) and OEE Six Big Losses shift waterfall | Section 4, Worked Example 4b |
| Figure 5 | `sc-erp-maint-05-pm-optimization-pf.webp` | Two-panel plot: block PM monthly cost optimization ($T^*=2$ mo) and condition-monitoring P-F curve ($I \le 21$ d) | Worked Example 5 |
| Figure 6 | `sc-erp-maint-06-lcc-economic-life.webp` | Two-panel plot: compressor economic life EUAC curves ($n^*=3$ yr) and Poisson critical spares cumulative protection ($\mu=0.80$) | Worked Example 6 |
| Figure 7 | `sc-erp-maint-07-integrated-plant-loop.webp` | Two-panel diagram: integrated CBM-ERP-Supply Chain closed loop and annual cost savings bar chart (PHP 8.93M to PHP 1.12M) | Section 7, Worked Example 7 |
