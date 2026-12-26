---
type: drill-set
generated: drill_to_md
drill: emgmt-project-scheduling-cpm-and-pert
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)"
companion: "[[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) - Reviewer]]"
tags:
  - drill
---
# Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) - Reviewer]].

## Formulas from memory

> [!question]- PSF1. CPM forward pass ($\text{ES}_j, \text{EF}_j$) and backward pass ($\text{LF}_i, \text{LS}_i$) equations
> $$\text{ES}_j = \max_{i \in \text{Pred}(j)}(\text{EF}_i), \quad \text{EF}_j = \text{ES}_j + d_j$$ $$\text{LF}_i = \min_{k \in \text{Succ}(i)}(\text{LS}_k), \quad \text{LS}_i = \text{LF}_i - d_i$$ Start at $\text{ES} = 0$; end at $\text{LF} = T = \max(\text{EF})$.

> [!question]- PSF2. CPM four float formulas ($TF, FF, INTF, IF$) and their ordering
> $$TF = \text{LS} - \text{ES} = \text{LF} - \text{EF}, \quad FF = \min(\text{ES}_{\text{succ}}) - \text{EF}, \quad INTF = TF - FF$$ $$IF = \max\left(0,\ \min(\text{ES}_{\text{succ}}) - \max(\text{LF}_{\text{pred}}) - d\right)$$ Always $0 \le IF \le FF \le TF$ (in time units).

> [!question]- PSF3. PERT activity expected duration $t_e$, standard deviation $\sigma$, and variance $\sigma^2$
> $$t_e = \frac{a + 4m + b}{6}, \qquad \sigma = \frac{b - a}{6}, \qquad \sigma^2 = \left(\frac{b - a}{6}\right)^2$$ where $a$ is optimistic, $m$ is most likely, and $b$ is pessimistic time.

> [!question]- PSF4. PERT critical-path standard deviation $\sigma_T$, completion $Z$-score, and confidence deadline $D$
> $$\sigma_T = \sqrt{\sum_{i \in \text{CP}} \sigma_i^2}, \qquad Z = \frac{D - T_E}{\sigma_T}, \qquad D = T_E + Z_{\alpha}\sigma_T$$ Upper-tail $Z$: $90\% = 1.282$, $95\% = 1.645$, $97.5\% = 1.960$, $99\% = 2.326$.

> [!question]- PSF5. Schedule crashing cost slope $S_c$ and maximum crash time $\Delta t_{\max}$
> $$S_c = \frac{C_c - C_n}{t_n - t_c}, \qquad \Delta t_{\max} = t_n - t_c$$ with $S_c$ in currency per time unit (e.g., PHP/day).

> [!question]- PSF6. Capacity utilization $U$, efficiency $E$, and expected output
> $$U = \frac{\text{Actual Output}}{\text{Design Capacity}}, \qquad E = \frac{\text{Actual Output}}{\text{Effective Capacity}}, \qquad \text{Expected Output} = (\text{Effective Capacity}) \times E$$ Always $E \ge U$ because effective capacity $\le$ design capacity.

> [!question]- PSF7. Break-even volume $Q_{\text{BE}}$, two-site crossover volume $Q_{ij}^*$, and center of gravity $(\bar{x}, \bar{y})$
> $$Q_{\text{BE}} = \frac{F}{P - v}, \qquad Q_{ij}^* = \frac{F_j - F_i}{v_i - v_j}, \qquad \bar{x} = \frac{\sum w_i x_i}{\sum w_i}, \quad \bar{y} = \frac{\sum w_i y_i}{\sum w_i}$$

> [!question]- PSF8. Assembly-line cycle time $CT$, theoretical minimum stations $N_{\min}$, line efficiency $\eta_{\text{line}}$, and balance delay
> $$CT = \frac{\text{Available Time}}{D}, \quad N_{\min} = \left\lceil \frac{\sum t_i}{CT} \right\rceil, \quad \eta_{\text{line}} = \frac{\sum t_i}{N_{\text{actual}} \cdot CT} \times 100\%, \quad \text{Balance Delay} = 100\% - \eta_{\text{line}}$$

> [!question]- PSF9. Little's Law relating work-in-process, throughput rate, and flow time
> $$L = \lambda W \qquad \text{or} \qquad \text{WIP} = \text{Throughput Rate} \times \text{Flow Time}$$ Valid in steady state regardless of arrival or service distribution.

> [!question]- PSF10. Classical EOQ lot size $Q^*$, minimum annual variable cost $TC^*$, and off-optimum sensitivity ratio
> $$Q^* = \sqrt{\frac{2DS}{H}}, \qquad TC^* = \sqrt{2DSH}, \qquad \frac{TC(kQ^*)}{TC^*} = \frac{1}{2}\left(k + \frac{1}{k}\right)$$ where $H = ic$ is annual holding cost per unit and $D$ is annual demand.

> [!question]- PSF11. Economic Production Quantity $Q_p^*$, peak stock $I_{\max}$, and minimum annual setup plus holding cost $TC_p^*$
> $$Q_p^* = \sqrt{\frac{2DS}{H\left(1 - \frac{d}{p}\right)}}, \qquad I_{\max} = Q_p^*\left(1 - \frac{d}{p}\right), \qquad TC_p^* = \sqrt{2DSH\left(1 - \frac{d}{p}\right)}$$ with $d$ and $p$ in the same time units and $p > d$.

> [!question]- PSF12. Stochastic reorder point $\text{ROP}$, lead-time standard deviation $\sigma_L$, newsvendor critical ratio, and Kanban container count $N_k$
> $$\text{ROP} = \bar{d}\bar{L} + Z\sigma_L, \qquad \sigma_L = \sigma_d\sqrt{L}\ (\text{fixed } L), \qquad \sigma_L = \sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}\ (\text{both variable})$$ $$P(\text{Demand} \le Q^*) = \frac{C_u}{C_u + C_o}, \qquad N_k = \left\lceil \frac{dL(1 + \alpha)}{C} \right\rceil$$


## Problems with fresh numbers

### PSP1

A mechanical plant overhaul has nine Finish-to-Start activities (durations in days): A (2, none), B (6, A), C (5, A), D (7, B), E (2, B and C), F (7, C), G (5, D and E), H (2, E and F), and I (6, G and H).

> [!question]- Part 1. Find the project duration $T$ in days.
> **Hint**
>
> Run the forward pass taking MAX at merges E, G, H, and I.
>
> **Work**
>
> $\text{EF}_A=2$, $\text{EF}_B=8$, $\text{EF}_C=7$, $\text{EF}_D=15$, $\text{EF}_E=10$, $\text{EF}_F=14$, $\text{EF}_G=20$, $\text{EF}_H=16$, $T=\max(20,16)+6=26\text{ days}$.
>
> **Answer:** $T = 26.00$ days

> [!question]- Part 2. Find the Total Float ($TF_E$) and Free Float ($FF_E$) of Activity E in days.
> **Hint**
>
> $TF_E = \text{LF}_E - \text{EF}_E$ where $\text{LF}_E = \min(\text{LS}_G, \text{LS}_H)$; $FF_E = \min(\text{ES}_G, \text{ES}_H) - \text{EF}_E$.
>
> **Work**
>
> $\text{LS}_I=20$, $\text{LS}_G=15$, $\text{LS}_H=18$, so $\text{LF}_E=\min(15,18)=15$ and $TF_E=15-10=5\text{ days}$. $FF_E=\min(15,14)-10=4\text{ days}$.
>
> **Answer:** $TF_E = 5.000$ days; $FF_E = 4.000$ days

### PSP2

The critical path A-B-D-F-G of a turbine-generator retrofit has PERT three-time estimates $(a, m, b)$ in days: A $(3, 4, 6)$, B $(3, 7, 13)$, D $(7, 10, 11)$, F $(4, 6, 14)$, and G $(2, 5, 6)$.

> [!question]- Part 1. Find the expected project duration $T_E$ and critical-path standard deviation $\sigma_T$ in days.
> **Hint**
>
> Compute $t_e=(a+4m+b)/6$ and $\sigma^2=((b-a)/6)^2$ for each task, sum variances along the critical path, then take the square root.
>
> **Work**
>
> $T_E = 4.17 + 7.33 + 9.67 + 7.00 + 4.67 = 32.83\text{ days}$; $\sigma_T^2 = 6.694\text{ days}^2 \implies \sigma_T = \sqrt{6.694} = 2.587\text{ days}$.
>
> **Answer:** $T_E = 32.83$ days; $sigma_T = 2.587$ days

> [!question]- Part 2. Find the standard normal $Z$-score for a target deadline of $D = 37$ days, and the 95% confidence deadline $D_{0.95}$ ($Z_{0.95} = 1.645$) in days.
> **Hint**
>
> $Z = (D - T_E)/\sigma_T$ and $D_{0.95} = T_E + 1.645\,\sigma_T$.
>
> **Work**
>
> $Z = (37 - 32.83)/2.587 = 1.610$; $D_{0.95} = 32.83 + 1.645(2.587) = 37.09\text{ days}$.
>
> **Answer:** $Z = 1.610$; $D_95 = 37.09$ days

### PSP3

A chiller-plant installation has two parallel paths: Path 1 (A-B-D-F, normal length 23 days) and Path 2 (A-C-E-F, normal length 21 days). Total normal direct cost is PHP 970k and indirect overhead is PHP 29k/day. Common activity A has normal $(t_n=5\text{ d}, C_n=\text{PHP }110\text{k})$ and crash $(t_c=4\text{ d}, C_c=\text{PHP }125\text{k})$. Path-1 activity B has normal $(t_n=7\text{ d}, C_n=\text{PHP }220\text{k})$ and crash $(t_c=5\text{ d}, C_c=\text{PHP }268\text{k})$. Common activity F has slope PHP 32k/day, while C, D, and E each have slopes above PHP 29k/day.

> [!question]- Part 1. Find the crash cost slopes $S_A$ and $S_B$ in PHP thousands per day.
> **Hint**
>
> $S_c = (C_c - C_n)/(t_n - t_c)$.
>
> **Work**
>
> $S_A = (125 - 110)/(5 - 4) = 15\text{ PHP k/d}$; $S_B = (268 - 220)/(7 - 5) = 24\text{ PHP k/d}$.
>
> **Answer:** $S_A = 15.00$ PHP k/d; $S_B = 24.00$ PHP k/d

> [!question]- Part 2. Find the least-cost project duration $T_{\text{opt}}$ (days) and minimum total project cost $TC_{\text{opt}}$ (PHP thousands).
> **Hint**
>
> Crash A by $\Delta t_A$ days, then crash B until Path 1 ties Path 2; once both paths are critical, check if the next day's marginal cost exceeds indirect cost PHP 29k/day.
>
> **Work**
>
> Crash A by 1 d ($+15\times1$) and B by 2 d ($+24\times2$) so both paths reach 20 d; next day costs at least PHP 32k/d $>$ PHP 29k/d. $TC_{\text{opt}} = 1033 + 29(20) = 1613\text{ PHP k}$.
>
> **Answer:** $T_opt = 20.00$ days; $TC_opt = 1,613.0$ PHP k

### PSP4

(a) A fabrication shop has design capacity 1700 brackets/day, effective capacity 1,360 brackets/day, and actual output 1,278 brackets/day. (b) Two plant sites have annual fixed and unit variable costs: Site A ($F_A = \text{PHP }1000000$, $v_A = \text{PHP }120/\text{unit}$) and Site B ($F_B = \text{PHP }1300000$, $v_B = \text{PHP }100/\text{unit}$), with unit selling price $P = \text{PHP }175/\text{unit}$.

> [!question]- Part 1. Find the shop's utilization $U$ (%) and efficiency $E$ (%).
> **Hint**
>
> $U = (\text{Actual}/\text{Design})\times 100\%$ and $E = (\text{Actual}/\text{Effective})\times 100\%$.
>
> **Work**
>
> $U = (1,278/1700)\times 100\% = 75.2\%$; $E = (1,278/1,360)\times 100\% = 94.0\%$.
>
> **Answer:** $U = 75.20$ %; $E = 94.00$ %

> [!question]- Part 2. Find the crossover volume $Q_{AB}^*$ between Sites A and B, and the break-even volume $Q_{\text{BE}}$ for Site B (units/year).
> **Hint**
>
> $Q_{AB}^* = (F_B - F_A)/(v_A - v_B)$ and $Q_{\text{BE}} = F_B/(P - v_B)$.
>
> **Work**
>
> $Q_{AB}^* = (1300000 - 1000000)/(120 - 100) = 15,000\text{ units/yr}$; $Q_{\text{BE}} = 1300000/(175 - 100) = 17,333\text{ units/yr}$.
>
> **Answer:** $Q_AB = 15,000$ units/yr; $Q_BE = 17,333$ units/yr

### PSP5

A pump assembly line operates 450 minutes/day to meet a daily demand of 200 units/day. The sum of all elementary task times is $\sum t_i = 5.0$ minutes, and the line achieves its theoretical minimum number of stations. Average flow time through the line is 18 minutes.

> [!question]- Part 1. Find the cycle time $CT$ (min/unit) and theoretical minimum number of stations $N_{\min}$.
> **Hint**
>
> $CT = \text{Available Time}/D$ and $N_{\min} = \lceil \sum t_i / CT \rceil$ (always round up).
>
> **Work**
>
> $CT = 450/200 = 2.25\text{ min/unit}$; $N_{\min} = \lceil 5.0/2.25 \rceil = \lceil 2.222 \rceil = 3\text{ stations}$.
>
> **Answer:** $CT = 2.250$ min/unit; $N_min = 3.000$ stations

> [!question]- Part 2. Find the line efficiency $\eta_{\text{line}}$ (%), balance delay (%), and steady-state WIP (units) by Little's Law.
> **Hint**
>
> $\eta_{\text{line}} = (\sum t_i / (N_{\min} \cdot CT)) \times 100\%$; $\text{WIP} = (D/\text{Available Time}) \times W$.
>
> **Work**
>
> $\eta_{\text{line}} = 5.0/(3\times2.25)\times 100\% = 74.07\%$; $\text{BD} = 100 - 74.07 = 25.93\%$; $\text{WIP} = (200/450)(18) = 8.00\text{ units}$.
>
> **Answer:** $eta_line = 74.07$ %; $BD = 25.93$ %; $WIP = 8.000$ units

### PSP6

A plant uses $D = 16000$ ball bearings per year at PHP 40 each. Ordering cost is $S = \text{PHP }850$ per order and annual carrying rate is $i = 20\%$.

> [!question]- Part 1. Find the classical EOQ $Q^*$ (units) and minimum annual ordering plus holding cost $TC^*$ (PHP/yr).
> **Hint**
>
> First compute $H = ic$; then $Q^* = \sqrt{2DS/H}$ and $TC^* = \sqrt{2DSH}$.
>
> **Work**
>
> $H = (20\%)(40) = \text{PHP }8.00/\text{unit-yr}$; $Q^* = \sqrt{2(16000)(850)/8.00} = 1,843.91\text{ units}$; $TC^* = \sqrt{2(16000)(850)(8.00)} = \text{PHP }14,751.27/\text{yr}$.
>
> **Answer:** $Q* = 1,843.91$ units; $TC* = 14,751.27$ PHP/yr

> [!question]- Part 2. Find the percentage variable-cost penalty if management orders $Q = 2305$ bearings per order instead of $Q^*$.
> **Hint**
>
> Compute $TC(Q) = (D/Q)S + (Q/2)H$ and compare with $TC^*$.
>
> **Work**
>
> $TC(2305) = (16000/2305)(850) + (2305/2)(8.00) = \text{PHP }15,120.22/\text{yr}$; $\text{Penalty} = (15,120.22 - 14,751.27)/14,751.27 \times 100\% = 2.50\%$.
>
> **Answer:** $Penalty = 2.501$ %

### PSP7

A machine shop fabricates flanges at $p = 150$ units/day against steady annual demand of $D = 10000$ units/year over 250 working days/year. Setup cost is $S = \text{PHP }1800$ per run and holding cost is $H = \text{PHP }18/\text{unit-yr}$.

> [!question]- Part 1. Find the Economic Production Quantity $Q_p^*$ (units) and maximum inventory level $I_{\max}$ (units).
> **Hint**
>
> Convert $d = D/\text{days}$, compute $1 - d/p$, then $Q_p^* = \sqrt{2DS/[H(1-d/p)]}$ and $I_{\max} = Q_p^*(1-d/p)$.
>
> **Work**
>
> $d = 10000/250 = 40.00\text{ units/day}$, $1 - d/p = 0.733$; $Q_p^* = \sqrt{2(10000)(1800)/(18\times0.733)} = 1,651.45\text{ units}$; $I_{\max} = 1,651.45(0.733) = 1,211.06\text{ units}$.
>
> **Answer:** $Q_p* = 1,651.45$ units; $I_max = 1,211.06$ units

> [!question]- Part 2. Find the production run length $t_p$ (days) and minimum annual setup plus holding cost $TC_p^*$ (PHP/yr).
> **Hint**
>
> $t_p = Q_p^*/p$ and $TC_p^* = \sqrt{2DSH(1-d/p)}$.
>
> **Work**
>
> $t_p = 1,651.45/150 = 11.01\text{ days}$; $TC_p^* = \sqrt{2(10000)(1800)(18)(0.733)} = \text{PHP }21,799.08/\text{yr}$.
>
> **Answer:** $t_p = 11.01$ days; $TC_p* = 21,799.08$ PHP/yr

### PSP8

A chemical plant consumes mechanical seals at $\bar{d} = 40$ units/day with daily standard deviation $\sigma_d = 7$ units/day and mean replenishment lead time $\bar{L} = 4$ days. Management targets a cycle service level corresponding to $Z = 1.282$.

> [!question]- Part 1. If lead time is constant ($\sigma_{LT} = 0$), find the safety stock $SS_1$ and reorder point $\text{ROP}_1$ in units.
> **Hint**
>
> $\sigma_L = \sigma_d\sqrt{L}$, $SS = Z\sigma_L$, and $\text{ROP} = \bar{d}L + SS$.
>
> **Work**
>
> $\sigma_{L1} = 7\sqrt{4} = 14.00\text{ units}$; $SS_1 = 1.282(14.00) = 17.95\text{ units}$; $\text{ROP}_1 = 160 + 17.95 = 177.95\text{ units}$.
>
> **Answer:** $SS_1 = 17.95$ units; $ROP_1 = 177.95$ units

> [!question]- Part 2. If lead time also varies with $\sigma_{LT} = 2.5$ days, find the updated safety stock $SS_2$ and reorder point $\text{ROP}_2$ in units.
> **Hint**
>
> $\sigma_L = \sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}$.
>
> **Work**
>
> $\sigma_{L2} = \sqrt{4(7^2) + (40^2)(2.5^2)} = 100.98\text{ units}$; $SS_2 = 1.282(100.98) = 129.45\text{ units}$; $\text{ROP}_2 = 160 + 129.45 = 289.45\text{ units}$.
>
> **Answer:** $SS_2 = 129.45$ units; $ROP_2 = 289.45$ units


## Terms

> [!question]- PST1. Activity-on-Node (AON) vs Activity-on-Arrow (AOA) and the two roles of a dummy activity
> AON puts tasks in boxes with arrows for precedence (no dummies needed); AOA puts tasks on arrows between event circles and uses zero-duration, zero-cost dummy arrows for shared logic (logic dummy) or to give parallel tasks unique $(i,j)$ event pairs (uniqueness dummy).

> [!question]- PST2. Four AON precedence links (FS, SS, FF, SF), lag, and lead
> Finish-to-Start (FS, board default), Start-to-Start (SS), Finish-to-Finish (FF), and Start-to-Finish (SF). A lag adds mandatory waiting time (e.g., curing); a lead overlaps the successor ahead of the predecessor's completion.

> [!question]- PST3. Distinction among Total Float ($TF$), Free Float ($FF$), Interfering Float ($INTF$), and Independent Float ($IF$)
> $TF$ is max delay without delaying project end $T$; $FF$ is max delay without pushing any immediate successor past its $\text{ES}$; $INTF = TF - FF$ consumes downstream float; $IF$ is delay available even if predecessors end at $\text{LF}$ and successors start at $\text{ES}$.

> [!question]- PST4. PERT three-time estimates ($a, m, b$) and right-skewed beta distribution
> Optimistic ($a$), most likely ($m$), and pessimistic ($b$) durations modeled by a beta distribution. When $b - m > m - a$, the distribution is right-skewed and expected time $t_e > m$.

> [!question]- PST5. Merge-event bias in PERT
> Single-path PERT computes variance along only the expected critical path, so when a parallel near-critical path with high variance merges at completion, single-path PERT overstates the true on-time probability.

> [!question]- PST6. Schedule crashing vs fast tracking
> Crashing adds overtime, crews, or faster equipment to shorten critical tasks at higher direct cost; fast tracking overlaps tasks originally planned in sequence, raising rework risk.

> [!question]- PST7. Resource smoothing vs resource leveling
> Resource smoothing shifts non-critical tasks strictly within available float to reduce peaks without changing project duration $T$; resource leveling enforces a hard resource cap and may extend $T$.

> [!question]- PST8. Design capacity vs effective capacity
> Design capacity is the theoretical maximum output under ideal continuous operation; effective capacity subtracts planned maintenance, tool changeovers, shift breaks, and product-mix losses.

> [!question]- PST9. Single-machine dispatching rules (FCFS, SPT, EDD, CR) and Johnson's Rule
> FCFS follows arrival order; SPT minimizes average flow time and WIP; EDD minimizes maximum lateness; CR = time remaining / work remaining ($<1$ is late). Johnson's Rule minimizes makespan on a 2-machine flow shop (shortest M1 time goes first; shortest M2 time goes last).

> [!question]- PST10. ABC and VED classification, plus independent vs dependent demand
> ABC ranks items by annual usage value ($D \times c$: Class A is ~10-20% of SKUs, ~70-80% of value); VED ranks maintenance spares as Vital, Essential, or Desirable. Independent demand (finished goods, spares) uses EOQ/ROP; dependent demand (subassemblies) uses MRP and BOM explosion.


## Theory check

> [!question]- PSC1. An activity has $TF = 6$ days and $FF = 2$ days. If it slips by 4 days, what happens to the project end date and to its immediate successors?
> Project duration does not change because $4 \le TF = 6$ days, but at least one immediate successor is pushed past its $\text{ES}$ by $4 - 2 = 2$ days (consuming 2 days of interfering float).

> [!question]- PSC2. Two independent critical-path activities have $\sigma_1 = 3$ days and $\sigma_2 = 4$ days. Why is $\sigma_T = 5$ days instead of 7 days?
> Independent random variables add variances, not standard deviations: $\sigma_T = \sqrt{3^2 + 4^2} = 5$ days. Adding standard deviations assumes perfect positive correlation and severely overstates uncertainty.

> [!question]- PSC3. What is the PERT probability of finishing exactly by the expected critical-path duration $T_E$, and why is $t_e > m$ when $b - m > m - a$?
> At $D = T_E$, $Z = 0$, so $P(T \le T_E) = 50\%$. When $b - m > m - a$, the heavy pessimistic right tail pulls the weighted mean $t_e = (a + 4m + b)/6$ above the mode $m$.

> [!question]- PSC4. When two parallel paths are simultaneously critical during crashing, what must you crash to cut $T$ by 1 day, and when do you stop for least total cost?
> Crash the cheaper of one common activity on both paths or one activity from each path (combined slope $S_{c1} + S_{c2}$). Stop for minimum total cost as soon as the next available marginal crash cost exceeds daily indirect cost saved.

> [!question]- PSC5. Why is a plant's efficiency $E$ always greater than or equal to its utilization $U$, and which capacity is used to forecast output?
> Because effective capacity $\le$ design capacity, dividing actual output by effective capacity gives $E \ge U$. Forecast expected output by multiplying effective capacity by historical efficiency (never design capacity by $E$).

> [!question]- PSC6. If annual demand $D$ quadruples while $S$ and $H$ stay fixed, how do classical EOQ $Q^*$ and orders per year $N^*$ change?
> $Q^* = \sqrt{2DS/H}$ increases by $\sqrt{4} = 2$ (doubles), and $N^* = D/Q^*$ changes by $4/2 = 2$ (also doubles). Because the total cost curve is flat near $Q^*$, small rounding errors barely raise annual cost.

> [!question]- PSC7. Why is the EPQ lot size $Q_p^*$ larger than classical EOQ $Q^*$, and why must quantity-discount comparisons include purchase cost $Dc$?
> In EPQ, units are consumed at rate $d$ while being produced at rate $p$, so peak stock is only $Q_p(1 - d/p)$, lowering effective holding cost and increasing optimal lot size. In quantity discounts, unit price $c$ changes across tiers, so $Dc$ is no longer constant and dominates total annual cost.

> [!question]- PSC8. Why does safety stock scale with $\sqrt{L}$ under fixed lead time, and why does lead-time variability $\sigma_{LT}$ inflate safety stock much faster than daily demand variability $\sigma_d$?
> Independent daily demand variances add over $L$ days ($\text{Var} = L\sigma_d^2$), giving $\sigma_L = \sigma_d\sqrt{L}$. By contrast, lead-time standard deviation $\sigma_{LT}$ multiplies average daily demand $\bar{d}$ directly inside $\sqrt{\bar{L}\sigma_d^2 + \bar{d}^2\sigma_{LT}^2}$.
