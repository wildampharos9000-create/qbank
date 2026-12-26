---
type: drill-set
generated: drill_to_md
drill: mfg-production-systems-and-process
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Production Systems and Process Selection"
companion: "[[Production Systems and Process Selection - Reviewer]]"
tags:
  - drill
---
# Production Systems and Process Selection - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Production Systems and Process Selection - Reviewer]].

## Formulas from memory

> [!question]- PSF1. Manufacturing lead time ($MLT$) for a batch of $Q$ parts routed sequentially through $n_o$ workstations
> $$MLT = \sum_{i=1}^{n_o} \left(T_{su,i} + Q\,T_{o,i} + T_{no,i}\right)$$ with setup time $T_{su,i}$, per-part operation time $T_{o,i}$, and non-operation wait time $T_{no,i}$ in consistent time units (e.g., h and h/part).

> [!question]- PSF2. Average production time per part ($T_p$) and nominal production rate ($R_p$) at a batch workstation
> $$T_p = \frac{T_{su}}{Q} + T_o, \qquad R_p = \frac{1}{T_p} = \frac{60}{T_{p,[\text{min/part}]}}\text{ parts/h}$$ Setup time $T_{su}$ amortizes over batch size $Q$.

> [!question]- PSF3. Equipment availability ($A$), nominal weekly capacity ($PC_{\text{nominal}}$), and actual weekly output ($R_{\text{actual}}$)
> $$A = \frac{MTBF - MTTR}{MTBF}, \qquad PC_{\text{nominal}} = H\,R_p, \qquad R_{\text{actual}} = H\,A\,U\,R_p$$ where $H = n_m S_w H_{sh}$ is scheduled hours/wk and $U$ is utilization.

> [!question]- PSF4. Little's Law relating steady-state shop work-in-process ($WIP$), effective throughput rate ($R_{\text{eff}}$), and manufacturing lead time ($MLT$)
> $$WIP = R_{\text{eff}} \cdot MLT$$ with $R_{\text{eff}}$ (parts/h) and $MLT$ (h) measured on the same active shift-hour or calendar-hour clock.

> [!question]- PSF5. Annual inventory holding cost ($HC$) for average stock level $N_{\text{avg}}$, unit value $c_{\text{unit}}$, and annual holding rate $i$
> $$HC = N_{\text{avg}} \cdot c_{\text{unit}} \cdot i$$ in USD/yr, where $i$ is expressed as a decimal fraction per year (e.g., $0.22/\text{yr}$).

> [!question]- PSF6. Total manufacturing cost ($TC$) and unit manufacturing cost ($C_u$) as functions of quantity $Q$, fixed cost $C_f$, and variable cost $C_v$
> $$TC(Q) = C_f + C_v\,Q, \qquad C_u(Q) = \frac{TC(Q)}{Q} = \frac{C_f}{Q} + C_v$$ As $Q$ increases, $C_u(Q)$ drops asymptotically toward $C_v$.

> [!question]- PSF7. Break-even quantity ($Q_{\text{BE}}$) between two competing processes ($C_{f2} > C_{f1}$ and $C_{v1} > C_{v2}$)
> $$Q_{\text{BE}} = \frac{C_{f2} - C_{f1}}{C_{v1} - C_{v2}}$$ Choose Process 1 (lower fixed cost) for $Q < Q_{\text{BE}}$ and Process 2 (lower variable cost) for $Q > Q_{\text{BE}}$.

> [!question]- PSF8. Gross blank starts ($Q_0$) and scrap-adjusted unit manufacturing cost ($C_u$) for scrap fraction $q$ and cutting-edge tool life $N_{\text{tool}}$
> $$Q_0 = \frac{Q}{1 - q}, \qquad C_u = \frac{C_f}{Q} + \frac{1}{1 - q}\left[C_m + \left(\frac{T_c}{60}\right)C_o + \frac{C_{\text{edge}} + (T_t/60)C_o}{N_{\text{tool}}}\right]$$ with $T_c, T_t$ in min, $C_o$ in USD/h, and $C_f$ spread over $Q$ good parts.

> [!question]- PSF9. Potential process capability index ($C_p$) and centered process capability index ($C_{pk}$)
> $$C_p = \frac{USL - LSL}{6\sigma}, \qquad C_{pk} = \min\left(\frac{USL - \mu}{3\sigma},\ \frac{\mu - LSL}{3\sigma}\right)$$ Industrial quality standards typically require $C_{pk} \ge 1.33$.

> [!question]- PSF10. Boothroyd-Dewhurst manual DFA design efficiency ($E_{\text{ma}}$)
> $$E_{\text{ma}} = \frac{3\text{ s} \times N_{\min}}{t_m} \times 100\%$$ where $N_{\min}$ is the theoretical minimum part count, $t_m$ is total manual assembly time (s), and $3\text{ s}$ is the ideal part baseline.

> [!question]- PSF11. Worst-case tolerance stack-up ($T_{\text{wc}}$) and root-sum-square statistical stack-up ($T_{\text{rss}}$) for $n$ independent half-tolerances $\pm t_i$
> $$T_{\text{wc}} = \sum_{i=1}^{n} t_i, \qquad T_{\text{rss}} = \sqrt{\sum_{i=1}^{n} t_i^2}$$ Worst-case guarantees 100% interchangeability; RSS assumes independent centered normal distributions ($t_i = 3\sigma_i$) for about 99.73% conformance.

> [!question]- PSF12. Flow-line cycle time ($T_c$) in terms of station operation times $T_{o,i}$ and transfer time $T_r$
> $$T_c = \max(T_{o,i}) + T_r$$ One finished unit exits the flow line every $T_c$, governed by the slowest bottleneck station.


## Problems with fresh numbers

### PSP1

A batch of $Q = 350$ cast-iron pump brackets is routed sequentially through 4 workstations in a process-layout shop: Station 1 ($T_{su} = 1.0$ h, $T_o = 2.5$ min/part, $T_{no} = 4.0$ h), Station 2 bottleneck ($T_{su} = 1.5$ h, $T_o = 5.0$ min/part, $T_{no} = 4.0$ h), Station 3 ($T_{su} = 0.5$ h, $T_o = 3.0$ min/part, $T_{no} = 3.0$ h), and Station 4 ($T_{su} = 1.0$ h, $T_o = 1.5$ min/part, $T_{no} = 1.5$ h). Station 2 operates $H = 80$ shift h/wk with availability $A = 0.90$ and utilization $U = 0.85$.

> [!question]- Part 1. Find the manufacturing lead time $MLT$ for the batch (in h).
> **Hint**
>
> $MLT = \sum T_{su,i} + Q(\sum T_{o,i}/60) + \sum T_{no,i}$
>
> **Work**
>
> $\sum T_{su} = 4.00\text{ h}$, $\sum T_o = 12.00\text{ min/part}$, $\sum T_{no} = 12.50\text{ h}$, so $MLT = 4.00 + 350(12.00/60) + 12.50 = 86.50\text{ h}$.
>
> **Answer:** $MLT = 86.50$ h

> [!question]- Part 2. Find the bottleneck average production time $T_p$ (min/part) and nominal production rate $R_p$ (parts/h) at Station 2.
> **Hint**
>
> Convert $T_{su,2}$ to minutes, then $T_p = T_{su,2}/Q + T_{o,2}$ and $R_p = 60/T_p$.
>
> **Work**
>
> $T_p = 90.0/350 + 5.0 = 5.26\text{ min/part}$, and $R_p = 60/5.26 = 11.41\text{ parts/h}$.
>
> **Answer:** $T_p = 5.257$ min/part; $R_p = 11.41$ parts/h

> [!question]- Part 3. Find the actual weekly output $R_{\text{actual}}$ (parts/wk) and steady-state shop $WIP$ (parts) via Little's Law.
> **Hint**
>
> $R_{\text{actual}} = H A U R_p$, $R_{\text{eff}} = R_{\text{actual}}/H$, and $WIP = R_{\text{eff}} \cdot MLT$.
>
> **Work**
>
> $R_{\text{actual}} = (80)(0.90)(0.85)(11.41) = 698.5\text{ parts/wk}$; $R_{\text{eff}} = 8.731\text{ parts/shift h}$, so $WIP = (8.731)(86.50) = 755\text{ parts}$.
>
> **Answer:** $R_actual = 698.5$ parts/wk; $WIP = 755.2$ parts

### PSP2

A control-valve plant has sequential lead times of 12 days for forged body procurement, 7 days for CNC machining, and 3.0 days for final assembly and hydro-testing. To meet a short customer delivery window, management compares two feasible stocking policies at an annual holding rate of $i = 28\%/\text{yr}$: ATO stocks 160 machined bodies and trim kits valued at USD 75/unit, whereas MTS stocks 240 finished valves valued at USD 160/unit.

> [!question]- Part 1. Find the order-driven MTO lead time $P_{\text{MTO}}$ (in days, starting from stocked raw forgings).
> **Hint**
>
> MTO includes machining plus final assembly/testing.
>
> **Work**
>
> $P_{\text{MTO}} = 7 + 3.0 = 10.0\text{ days}$.
>
> **Answer:** $P_MTO = 10.00$ days

> [!question]- Part 2. Compute the annual inventory holding costs $HC_{\text{ATO}}$ and $HC_{\text{MTS}}$ (in USD/yr).
> **Hint**
>
> $HC = N_{\text{avg}} \cdot c_{\text{unit}} \cdot i$
>
> **Work**
>
> $HC_{\text{ATO}} = (160)(75)(0.28) = 3,360.00\text{ USD/yr}$; $HC_{\text{MTS}} = (240)(160)(0.28) = 10,752.00\text{ USD/yr}$.
>
> **Answer:** $HC_ATO = 3,360.00$ USD/yr; $HC_MTS = 10,752.00$ USD/yr

> [!question]- Part 3. Find the annual holding cost savings $\Delta HC$ of ATO over MTS (in USD/yr).
> **Hint**
>
> $\Delta HC = HC_{\text{MTS}} - HC_{\text{ATO}}$
>
> **Work**
>
> $\Delta HC = 10,752.00 - 3,360.00 = 7,392.00\text{ USD/yr}$.
>
> **Answer:** $Delta HC = 7,392.00$ USD/yr

### PSP3

An aluminum sensor bracket can be made by three processes: Process A (Manual) has $C_{f,A} = \text{USD } 600$ and $C_{v,A} = \text{USD } 24.00/\text{unit}$; Process B (CNC) has $C_{f,B} = \text{USD } 6000$ and $C_{v,B} = \text{USD } 13.00/\text{unit}$; Process C (Die Casting) has $C_{f,C} = \text{USD } 54000$ and $C_{v,C} = \text{USD } 2.50/\text{unit}$.

> [!question]- Part 1. Find the adjacent break-even crossover quantities $Q_{AB}$ and $Q_{BC}$ (in units).
> **Hint**
>
> $Q_{12} = (C_{f2} - C_{f1}) / (C_{v1} - C_{v2})$
>
> **Work**
>
> $Q_{AB} = (6000 - 600)/(24.00 - 13.00) = 490.9\text{ units}$; $Q_{BC} = (54000 - 6000)/(13.00 - 2.50) = 4,571.4\text{ units}$. Since $Q_{AB} < Q_{BC}$, Process B is not dominated.
>
> **Answer:** $Q_AB = 490.9$ units; $Q_BC = 4,571.4$ units

> [!question]- Part 2. At an annual volume of $Q = 2400$ units (inside the optimal CNC zone), find the total cost $TC$ (USD) and unit cost $C_u$ (USD/unit) of the lowest-cost process.
> **Hint**
>
> $TC_B = C_{f,B} + C_{v,B} Q$ and $C_{u,B} = TC_B / Q$.
>
> **Work**
>
> $TC_B = 6000 + (13.00)(2400) = 37,200.00\text{ USD}$, and $C_{u,B} = 37,200.00/2400 = 15.50\text{ USD/unit}$.
>
> **Answer:** $TC = 37,200.00$ USD; $C_u = 15.50$ USD/unit

### PSP4

A CNC lathe produces a batch of $Q = 300$ good alloy-steel shaft collars. Raw blanks cost $C_m = \text{USD } 5.80/\text{blank}$, batch setup time is $T_{su} = 1.0$ h, cycle time is $T_c = 4.5$ min/part, and the burdened machine-operator rate is $C_o = \text{USD } 72.00/\text{h}$. Each insert edge costs $C_{\text{edge}} = \text{USD } 14.00$, lasts $N_{\text{tool}} = 30$ parts/edge, and takes $T_t = 3.0$ min to index. Historical scrap rate is $q = 7\%$ (zero salvage credit).

> [!question]- Part 1. Find the number of gross blanks $Q_0$ that must be started.
> **Hint**
>
> $Q_0 = Q / (1 - q)$
>
> **Work**
>
> $Q_0 = 300 / (1 - 0.07) = 322.58\text{ blanks}$.
>
> **Answer:** $Q_0 = 322.58$ blanks

> [!question]- Part 2. Find the unit manufacturing cost $C_u$ (USD/good part) and total batch cost $TC$ (USD).
> **Hint**
>
> Divide gross material, machining run, and tooling+change costs by $(1 - q)$, and add fixed setup cost $T_{su} C_o / Q$.
>
> **Work**
>
> $C_{\text{mat}} = 6.2366$, $C_{\text{setup}} = 0.2400$, $C_{\text{run}} = 5.8065$, $C_{\text{tool}} = 0.6308$, giving $C_u = 12.91\text{ USD/good part}$ and $TC = (300)(12.9138) = 3,874.15\text{ USD}$.
>
> **Answer:** $C_u = 12.91$ USD/good part; $TC = 3,874.15$ USD

### PSP5

A sensor housing assembly has a Boothroyd-Dewhurst theoretical minimum part count of $N_{\min} = 5$ parts. The original multi-fastener design takes $t_m = 50$ s of manual assembly time. After DFMA part consolidation with integral snap-fits and poka-yoke features, assembly time drops to $t_m' = 34$ s. The assembly labor rate is USD 44.00/h at an annual volume of $Q = 80000$ units/yr.

> [!question]- Part 1. Compute the original DFA design efficiency $E_{\text{ma}}$ and redesigned efficiency $E_{\text{ma}}'$ (in %).
> **Hint**
>
> $E_{\text{ma}} = (3\text{ s} \times N_{\min} / t_m) \times 100\%$
>
> **Work**
>
> $E_{\text{ma}} = (3 \times 5 / 50) \times 100\% = 30.00\%$; $E_{\text{ma}}' = (3 \times 5 / 34) \times 100\% = 44.12\%$.
>
> **Answer:** $E_ma = 30.00$ %; $E_ma' = 44.12$ %

> [!question]- Part 2. Compute the annual direct assembly labor cost savings (in USD/yr).
> **Hint**
>
> $\text{Savings} = ((t_m - t_m') / 3600) \times \text{rate} \times Q$
>
> **Work**
>
> $C_{\text{orig}} = 0.6111$ USD/unit, $C_{\text{new}} = 0.4156$ USD/unit, so $\text{Savings} = (0.6111 - 0.4156)(80000) = 15,644.44\text{ USD/yr}$.
>
> **Answer:** $Annual Savings = 15,644.44$ USD/yr

### PSP6

A stepped shaft has faces $A, B, C, D$. Under chain dimensioning, the three sequential segments carry independent half-tolerances $t_{AB} = \pm 0.12$ mm, $t_{BC} = \pm 0.14$ mm, and $t_{CD} = \pm 0.12$ mm. Standard CNC turning on a single cut has a centered process standard deviation $\sigma = 0.040$ mm.

> [!question]- Part 1. Find the chain-dimensioned worst-case half-tolerance $t_{\text{wc,chain}}$ and RSS half-tolerance $t_{\text{rss,chain}}$ on overall length $AD$ (in mm).
> **Hint**
>
> $t_{\text{wc}} = t_{AB} + t_{BC} + t_{CD}$ and $t_{\text{rss}} = \sqrt{t_{AB}^2 + t_{BC}^2 + t_{CD}^2}$.
>
> **Work**
>
> $t_{\text{wc,chain}} = 0.12 + 0.14 + 0.12 = 0.380\text{ mm}$; $t_{\text{rss,chain}} = \sqrt{(0.12)^2 + (0.14)^2 + (0.12)^2} = 0.220\text{ mm}$.
>
> **Answer:** $t_wc,chain = 0.3800$ mm; $t_rss,chain = 0.2200$ mm

> [!question]- Part 2. If the drawing switches to baseline (Datum $A$) dimensioning with $AB$ held to $\pm 0.12$ mm and $AC$ held to $\pm 0.14$ mm, find the worst-case half-tolerance on intermediate span $BC$ (in mm) and the process capability $C_p$ on a single $\pm 0.12$ mm cut.
> **Hint**
>
> Because $BC = AC - AB$, tolerances add ($t_{AC} + t_{AB}$); $C_p = (2 t_{AB})/(6\sigma)$.
>
> **Work**
>
> $t_{\text{wc,base}}(BC) = 0.12 + 0.14 = 0.260\text{ mm}$; $C_p = 2(0.12)/(6 \times 0.040) = 1.00$.
>
> **Answer:** $t_wc,base(BC) = 0.2600$ mm; $C_p = 1.000$

### PSP7

A CNC boring operation has drawing specification $20.00 \pm 0.15$ mm ($LSL = 19.85$ mm, $USL = 20.15$ mm). Sample inspection shows a process mean $\mu = 19.95$ mm and standard deviation $\sigma = 0.045$ mm.

> [!question]- Part 1. Compute the potential process capability $C_p$ and centered process capability $C_{pk}$.
> **Hint**
>
> $C_p = (USL - LSL)/(6\sigma)$ and $C_{pk} = \min[(USL - \mu)/(3\sigma), (\mu - LSL)/(3\sigma)]$.
>
> **Work**
>
> $C_p = (20.15 - 19.85)/(6 \times 0.045) = 1.111$; $C_{pu} = 1.481$, $C_{pl} = 0.741$, so $C_{pk} = \min(1.481, 0.741) = 0.741$.
>
> **Answer:** $C_p = 1.111$; $C_pk = 0.7407$


## Terms

> [!question]- PST1. Manufacturing process vs. production system
> A **manufacturing process** physically alters a starting material's geometry, properties, or surface (e.g., turning, forging). A **production system** combines facilities (machines, tooling, layout) and manufacturing support systems (design, planning, control, quality).

> [!question]- PST2. Processing operations vs. assembly operations
> **Processing operations** transform a single part via shaping (casting, particulate, deformation, removal), property-enhancing (heat treatment), or surface processing (cleaning, coating). **Assembly operations** join two or more parts permanently (welding, brazing, soldering, adhesives) or mechanically (bolts, rivets, press fits, snap-fits).

> [!question]- PST3. Soft product variety vs. hard product variety
> **Soft variety** means minor differences among models that share most manufacturing steps (suited to cellular layouts). **Hard variety** means distinct geometries, materials, and routings sharing few parts (suited to job shops or changeover batch production).

> [!question]- PST4. Group Technology (GT) and cellular manufacturing
> **Group Technology** classifies parts with similar geometry or routing into **part families** and assigns each family to a dedicated U-shaped **manufacturing cell** of dissimilar machines, achieving near-flow-line efficiency at medium volumes ($100$ to $10{,}000$ units/yr).

> [!question]- PST5. Fixed-position layout vs. process (functional) layout
> In a **fixed-position layout**, a heavy product (ship, boiler, aircraft) stays stationary while workers and tools move to it. In a **process (functional) layout**, machines of the same type are grouped by department (lathe bay, mill bay) with jumbled routing and high WIP.

> [!question]- PST6. Product (line) layout
> Workstations are arranged strictly in the operation sequence of a single high-volume product along a conveyor or transfer line, minimizing WIP and handling time but creating high vulnerability if one station breaks down.

> [!question]- PST7. Customer Order Decoupling Point (CODP)
> The exact stage in the value chain where production shifts from **forecast-driven (push)** work into buffered stock to **order-driven (pull)** work triggered by a confirmed customer order.

> [!question]- PST8. $P$-time vs. $D$-time
> **$P$-time** is the cumulative production and procurement lead time from engineering through shipping. **$D$-time** is the maximum delivery wait time the customer will accept. When $P > D$, inventory must be buffered at a downstream CODP.

> [!question]- PST9. Postponement (delayed differentiation)
> The defining operational principle of **Assemble-to-Order (ATO)**: fabricate common generic modules to forecast, then delay final assembly, trim selection, calibration, or paint until the customer order arrives.

> [!question]- PST10. Burdened machine-operator rate ($C_o$)
> The full hourly cost of running a workstation, combining operator wage, benefits, machine depreciation, power, and factory overhead (not raw take-home pay).

> [!question]- PST11. Poka-yoke (error-proofing)
> Physical part geometry (such as offset locating pins, asymmetric bolt hole spacing, or stepped shafts) that makes wrong-way or inverted assembly physically impossible instead of relying on operator vigilance.

> [!question]- PST12. 3-2-1 datum locating principle
> A rigid workpiece has 6 degrees of freedom: the primary datum plane contacts **3** non-collinear points (removing 3 DOFs), the secondary plane contacts **2** points (removing 2 DOFs), and the tertiary plane contacts **1** point (removing the final 1 DOF).


## Theory check

> [!question]- PSC1. How do Groover's three annual volume bands ($Q$) map to job shop, batch/cellular, and mass production?
> Low volume ($Q = 1$ to $100$ units/yr, high variety) uses a **job shop**; medium volume ($100$ to $10{,}000$ units/yr) uses **batch** (hard variety) or **cellular/GT** (soft variety); high volume ($> 10{,}000$ units/yr, low variety) uses **mass production** (quantity or flow-line).

> [!question]- PSC2. Compare WIP wait time and breakdown vulnerability between a process (functional) layout and a product (line) layout.
> In a **process layout**, parts spend **90% to 95%** of factory time moving and waiting in queues (highest WIP), but breakdown risk is low because jobs reroute to another machine in the same department. In a **product layout**, WIP is minimal, but one stalled station stops the entire line unless buffered.

> [!question]- PSC3. How do CODP position, inventory buffer, and delivery lead time shift across MTS, ATO, MTO, and ETO?
> Moving upstream from **MTS** (finished-goods stock, shortest $D$-time, highest obsolescence risk) to **ATO** (modular subassemblies, short $D$-time) to **MTO** (raw stock, medium $D$-time) to **ETO** (no dedicated stock, custom design, longest $D$-time) increases customization and cuts finished-goods inventory risk.

> [!question]- PSC4. Why does tightening dimensional tolerance or lowering surface roughness ($R_a$) raise machining cost exponentially rather than linearly?
> Each tightening step crosses a physical process boundary (e.g., turning at $\pm 0.25$ mm to grinding at $\pm 0.025$ mm to lapping at $\pm 0.005$ mm), adding slower feeds, spring passes, temperature-controlled coolant, precision fixturing, and 100% metrology inspection ($6\times$ to $30\times$ cost escalation).

> [!question]- PSC5. What does it mean on the shop floor when a machine has $C_p = 1.35$ but $C_{pk} = 0.85$?
> The machine's natural scatter ($6\sigma$) is tight enough to hold the tolerance band ($C_p > 1.33$), but the process mean $\mu$ is shifted off-center toward one specification limit ($C_{pk} < 1.00$), so it will generate scrap until the tool offset is re-centered.

> [!question]- PSC6. In a three-process break-even comparison (A, B, C ordered by increasing fixed cost), when is intermediate Process B dominated?
> Process B is **dominated** when $Q_{AB} > Q_{BC}$, because Process C becomes cheaper than Process A before Process B ever beats Process A. Drop Process B and compute the direct crossover $Q_{AC}$.

> [!question]- PSC7. Why should DFA come before DFM, and what is the 5% vs. 70% design cost rule?
> Engineering design accounts for roughly **5%** of development outlay yet locks in about **70%** of final manufacturing cost. Running **DFA first** eliminates unnecessary parts (along with their fabrication, purchasing, and inspection costs) before **DFM** optimizes the surviving parts.

> [!question]- PSC8. State the Boothroyd-Dewhurst three-question test for $N_{\min}$ and explain why a standard steel flat washer usually fails it.
> Excluding the base part, a part is necessary only if (1) it moves relative to assembled parts in operation, (2) it requires a different material or isolation, or (3) it must be separate for assembly or maintenance access. A flat steel washer fails all three and can be replaced by a flanged-head screw.

> [!question]- PSC9. What is the trade-off when switching from chain dimensioning to baseline (Datum $A$) dimensioning, and why are near-symmetric parts a DFA trap?
> Baseline dimensioning limits every feature's tolerance relative to Datum $A$ to $\pm t$ (eliminating chain stack-up on overall span $AD$), but pushes $\pm 2t$ onto the span between two non-datum features ($BC$). In DFA, **near-symmetric** parts waste operator time inspecting orientation and still get assembled backward; make parts either fully symmetric or exaggeratedly asymmetric.
