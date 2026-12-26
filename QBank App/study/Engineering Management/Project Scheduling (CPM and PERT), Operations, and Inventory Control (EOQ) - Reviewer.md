---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-project-scheduling-cpm-and-pert
board-subject: MESL
tags:
  - engineering-management
  - mesl
  - reviewer
  - cpm-pert
  - operations-management
  - eoq-inventory
---

# Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) - Reviewer

> [!abstract] What this lesson asks for
> - Run CPM forward and backward passes to find the critical path and the four floats ($TF$, $FF$, $INTF$, $IF$).
> - Compute PERT expected time, critical-path variance, deadline probability, confidence deadline, and merge-event bias.
> - Calculate crash cost slopes and compress single or dual critical paths to least-cost duration.
> - Compute productivity, utilization, efficiency, break-even volume, site crossover, and center of gravity.
> - Balance an assembly line, apply Little's Law, and sequence two-machine jobs with Johnson's Rule.
> - Solve EOQ, cost sensitivity, EPQ, all-units discounts, stochastic ROP, safety stock, newsvendor ratio, ABC/VED, and Kanban count.

Full treatment and derivations: [[Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ)]].

## 1. Terms

- **Activity-on-Node (AON):** Boxes represent tasks and arrows show precedence; needs no dummy arrows.
- **Activity-on-Arrow (AOA):** Arrows represent tasks and circles are events; uses zero-duration dummy arrows for shared logic or unique $(i,j)$ pairs.
- **Precedence links:** Finish-to-Start (FS, board default), SS, FF, and SF; lags add waiting time, leads overlap tasks.
- **Critical path:** Longest network path, setting duration $T$; every task on it has $TF=0$.
- **Total float ($TF$):** Maximum delay without delaying project completion $T$.
- **Free float ($FF$):** Maximum delay without pushing any immediate successor past its $\text{ES}$.
- **Interfering float ($INTF$):** Total float that pushes a downstream task past $\text{ES}$ ($TF-FF$).
- **Independent float ($IF$):** Delay available even if predecessors end at $\text{LF}$ and successors start at $\text{ES}$.
- **PERT estimates:** Optimistic ($a$), most likely ($m$), and pessimistic ($b$) times; right-skewed when $b-m>m-a$.
- **Merge-event bias:** Single-path PERT overstates on-time probability when a parallel near-critical path also has high variance.
- **Crashing vs fast tracking:** Crashing adds resources at higher direct cost; fast tracking overlaps sequential tasks and raises rework risk.
- **Smoothing vs leveling:** Smoothing shifts non-critical tasks within float ($T$ unchanged); leveling caps resources ($T$ may grow).
- **Design vs effective capacity:** Design is theoretical maximum; effective subtracts maintenance, changeovers, and breaks.
- **Cycle time ($CT$):** Maximum time per assembly station to meet daily demand.
- **Dispatching rules:** FCFS (arrival order), SPT (minimizes average flow time and WIP), EDD (minimizes max lateness), CR (time left / work left; $<1$ is late).
- **ABC and VED:** ABC ranks by annual usage value ($D\times c$): A holds 10-20% of items, 70-80% of value. VED ranks maintenance spares as Vital, Essential, or Desirable.
- **Independent vs dependent demand:** Independent (finished goods, spares) uses EOQ/ROP; dependent (subassemblies) uses MRP and BOM explosion.

## 2. Formulas

### Project scheduling (CPM, PERT and crashing)

Forward pass ($\text{ES}=0$ at start; MAX at merges) and backward pass ($\text{LF}=T$ at end; MIN at bursts):

$$\text{ES}_j=\max(\text{EF}_{\text{pred}}),\quad \text{EF}_j=\text{ES}_j+d_j,\quad \text{LF}_i=\min(\text{LS}_{\text{succ}}),\quad \text{LS}_i=\text{LF}_i-d_i$$

Floats ($0\le IF\le FF\le TF$, time units):

$$TF=\text{LS}-\text{ES}=\text{LF}-\text{EF},\quad FF=\min(\text{ES}_{\text{succ}})-\text{EF},\quad INTF=TF-FF$$

$$IF=\max!\left(0,\min(\text{ES}_{\text{succ}})-\max(\text{LF}_{\text{pred}})-d\right)$$

![[proj-ops-eoq-01-cpm-aon-network.webp|420]]
*Six-cell AON network with critical path A-B-D-G-I highlighted. Pack Fig. 1.*

PERT ($t_e,\sigma,T_E,D$ in time units; $\sigma^2$ in $\text{time}^2$):

$$t_e=\frac{a+4m+b}{6},\quad \sigma^2=\left(\frac{b-a}{6}\right)^2,\quad \sigma_T=\sqrt{\sum_{i\in\text{CP}}\sigma_i^2},\quad Z=\frac{D-T_E}{\sigma_T}$$

Upper-tail $Z$: 90%=1.282, 95%=1.645, 97.5%=1.960, 99%=2.326. Invert: $D=T_E+Z_\alpha\sigma_T$. Parallel merge check: $P(\text{both}\le D)=P(T_1\le D)P(T_2\le D)$.

![[proj-ops-eoq-02-pert-normal-risk.webp|420]]
*Beta density of Activity B (left) and normal completion curve (right). Pack Fig. 2.*

Crashing slope (currency/time), $\Delta t_{\max}=t_n-t_c$:

$$S_c=\frac{C_c-C_n}{t_n-t_c}$$

Stop for least cost when marginal crash slope exceeds daily indirect cost saved.

![[proj-ops-eoq-03-crashing-cost-curves.webp|420]]
*Direct, indirect, and total cost vs duration; least-cost optimum at 18 days. Pack Fig. 3.*

### Operations, location and sequencing

- $P_{\text{SF}}=\text{Output}/\text{Input}$; $P_{\text{MF}}=\text{Output value}/\sum\text{Inputs}$ (same currency).
- $U=\text{Actual}/\text{Design}$; $E=\text{Actual}/\text{Effective}$ ($E\ge U$); $\text{Expected}=\text{Effective}\times E$.
- $TC(Q)=F+vQ$; $Q_{\text{BE}}=F/(P-v)$; crossover $Q_{ij}^*=(F_j-F_i)/(v_i-v_j)$.
- Center of gravity: $\bar{x}=\sum w_ix_i/\sum w_i$, $\bar{y}=\sum w_iy_i/\sum w_i$.
- Line balancing: $CT=\text{Time}/D$; $N_{\min}=\lceil\sum t_i/CT\rceil$; $\eta_{\text{line}}=\sum t_i/(N\cdot CT)$; delay $=100\%-\eta_{\text{line}}$.
- Little's Law (steady state): $L=\lambda W$ ($\text{WIP}=\text{Throughput}\times\text{Flow Time}$).
- Johnson's Rule (M1 then M2): smallest time on M1 goes earliest, on M2 goes latest.

![[proj-ops-eoq-05-johnson-gantt.webp|420]]
*Four-station line balance (top) and Johnson's Rule Gantt chart (bottom). Pack Fig. 5.*

### Inventory control (EOQ, EPQ, ROP and Kanban)

Classical EOQ ($D$ annual, $S$/order, $H=ic$ annual holding/unit; $T^*$ in days/yr):

$$Q^*=\sqrt{\frac{2DS}{H}},\quad N^*=\frac{D}{Q^*},\quad T^*=\frac{Q^*}{D}(\text{days/yr}),\quad TC^*=\sqrt{2DSH}$$

Sensitivity at $Q=kQ^*$: $TC/TC^*=\frac{1}{2}(k+1/k)$. At $Q^*$, ordering cost equals holding cost.

EPQ ($d,p$ same time units, $p>d$) and all-units discounts:

$$Q_p^*=\sqrt{\frac{2DS}{H(1-d/p)}},\quad I_{\max}=Q_p^*(1-d/p),\quad TC_p^*=\sqrt{2DSH(1-d/p)}$$

$$TC_{\text{total}}(Q)=Dc_j+\frac{D}{Q}S+\frac{Q}{2}(ic_j)$$

![[proj-ops-eoq-06-eoq-epq-curves.webp|420]]
*EOQ cost curves (left) and EPQ gradual build vs EOQ (right). Pack Fig. 6.*

ROP and safety stock ($\bar{d}$ daily, $L$ days): $\text{ROP}=\bar{d}\bar{L}+Z\sigma_L$, $SS=Z\sigma_L$.

- Fixed $L$: $\sigma_L=\sigma_d\sqrt{L}$. Fixed $d$: $\sigma_L=d\sigma_{LT}$. Both variable: $\sigma_L=\sqrt{\bar{L}\sigma_d^2+\bar{d}^2\sigma_{LT}^2}$.
- Periodic review: $T_{\text{target}}=\bar{d}(OI+L)+Z\sigma_d\sqrt{OI+L}$.
- Newsvendor: $P(\text{Demand}\le Q^*)=C_u/(C_u+C_o)$.
- Kanban: $N_k=\lceil dL(1+\alpha)/C\rceil$ ($\alpha$ safety factor, $C$ container size).

![[proj-ops-eoq-07-rop-safety-normal.webp|420]]
*ROP trajectory with safety stock (left) and 95% lead-time normal curve (right). Pack Fig. 7.*

## 3. Worked answers

**1. CPM (9-activity overhaul, days).** Forward: $A(0,4)$, $B(4,10)$, $C(4,9)$, $D(10,17)$, $E(10,14)$, $F(9,15)$, $G(17,22)$, $H(15,18)$, $I(22,26)$. Backward: $I(22,26)$, $G(17,22)$, $H(19,22)$, $D(10,17)$, $E(13,17)$, $F(13,19)$, $B(4,10)$, $C(8,13)$, $A(0,4)$. $E$ floats: $TF=3\text{ d}$, $FF=1\text{ d}$, $INTF=2\text{ d}$, $IF=0\text{ d}$. Result: $\boxed{\text{CP = A-B-D-G-I},\ T=26\text{ d}}$. A 2-day slip in $C$ keeps $T=26\text{ d}$, shifts $\text{ES}_F$ to $\boxed{\text{day 11}}$.

**2. PERT (retrofit, days).** $t_e$: A=5, B=7, C=8, D=9, E=8, F=6, G=4. CP=A-B-D-F-G: $T_E=31.00\text{ d}$ (Path 2=25.00 d). $\sigma_T=\sqrt{0.444+2.778+1.000+2.778+0.444}=\sqrt{7.444}=\boxed{2.73\text{ d}}$. $Z_{35}=(35-31)/2.729=+1.466\implies\boxed{92.9\%}$. $Z_{30}=(30-31)/2.729=-0.367\implies\boxed{35.7\%}$. $D_{0.95}=31.00+1.645(2.729)=\boxed{35.49\text{ d}}$ (36 full days).

**3. Crashing (chiller plant, IC=PHP 25k/d).** Slopes (PHP k/d): A=15 (2d), B=20 (3d), C=20 (2d), D=30 (2d), E=35 (2d), F=35 (2d). Normal: P1=22 d, P2=20 d, $DC=920\text{k}$, $IC=550\text{k}$, $TC=1{,}470\text{k}$. Crash A(2d)+B(2d): P1=P2=18 d, $DC=990\text{k}$, $IC=450\text{k}$. Next move F=35k/d $>$ 25k/d. Result: $\boxed{T^*=18\text{ d},\ TC_{\min}=\text{PHP }1{,}440{,}000}$ (crash limit: 13 d at PHP 1,540,000).

**4. Capacity and location.** $U=840/1{,}200=\boxed{70.0\%}$; $E=840/960=\boxed{87.5\%}$; $\text{Expected}=1{,}050(0.92)=\boxed{966\text{ units/d}}$. $Q_{AB}^*=(1.5\text{M}-0.9\text{M})/(140-100)=\boxed{15{,}000\text{ units/yr}}$; $Q_{BC}^*=(2.4\text{M}-1.5\text{M})/(100-70)=\boxed{30{,}000\text{ units/yr}}$. At 25k units/yr, Site B: $TC_B=1.5\text{M}+100(25\text{k})=\boxed{\text{PHP }4{,}000{,}000/\text{yr}}$; $Q_{\text{BE}}=1.5\text{M}/(175-100)=\boxed{20{,}000\text{ units/yr}}$.

**5. Line balancing and Johnson's Rule.** $CT=450/300=\boxed{1.50\text{ min/unit}}$; $N_{\min}=\lceil 4.90/1.50\rceil=\boxed{4\text{ stations}}$. $\eta_{\text{line}}=4.90/(4\times1.50)=\boxed{81.7\%}$; balance delay $=\boxed{18.3\%}$. Sequence: $\boxed{\text{J4-J2-J5-J3-J1}}$; M2 ends at 9, 15, 20, 24, 26 h. Makespan $=\boxed{26\text{ h}}$; M2 idle $=\boxed{2\text{ h}}$.

**6. EOQ, EPQ and discounts.** EOQ ($D=16\text{k}$, $S=600$, $H=0.25\times40=10$): $Q^*=\sqrt{2(16\text{k})(600)/10}=\boxed{1{,}386\text{ units}}$; $N^*=11.55/\text{yr}$; $T^*=31.6\text{ d}$; $TC^*=\boxed{\text{PHP }13{,}856.41/\text{yr}}$. At $Q=2{,}000$: $TC=4{,}800+10{,}000=\text{PHP }14{,}800/\text{yr}$ (+6.81%). EPQ ($D=15\text{k}$, $d=60/\text{d}$, $p=250/\text{d}$, $S=1{,}500$, $H=12$): $1-d/p=0.760$; $Q_p^*=\boxed{2{,}221\text{ units}}$; $I_{\max}=\boxed{1{,}688\text{ units}}$; $TC_p^*=\boxed{\text{PHP }20{,}258.33/\text{yr}}$. Discounts ($D=8\text{k}$, $S=350$, $i=0.20$): T2 ($Q=764$, PHP 48) gives PHP 391,332.12; T3 ($Q=1{,}000$, PHP 46.50) gives $\boxed{\text{PHP }379{,}450.00/\text{yr}}$.

**7. Stochastic ROP and Kanban.** Fixed $L=9\text{ d}$ ($\bar{d}=50$, $\sigma_d=8$): $\mu_L=450$; $\sigma_L=8\sqrt{9}=24.00\text{ units}$. 95% ($Z=1.645$): $SS=\boxed{40\text{ units}}$, $\text{ROP}=\boxed{490\text{ units}}$. 99% ($Z=2.326$): $SS=\boxed{56\text{ units}}$, $\text{ROP}=\boxed{506\text{ units}}$. Variable $L$ ($\sigma_{LT}=1.5\text{ d}$): $\sigma_L=\sqrt{9(64)+2{,}500(2.25)}=78.75$; $SS_{95}=\boxed{130\text{ units}}$, $\text{ROP}_{95}=\boxed{580\text{ units}}$. Kanban ($d=120/\text{d}$, $L=1.5\text{ d}$, $\alpha=0.15$, $C=30$): $N_k=\lceil 120(1.5)(1.15)/30\rceil=\lceil 6.90\rceil=\boxed{7\text{ containers}}$.

## 4. Traps

1. **Longest vs shortest path:** The critical path is always the **longest** path.
2. **Forward MAX vs backward MIN:** Swapping them corrupts every float value.
3. **Total vs free float:** Using $TF$ preserves $T$ but can still delay immediate successors.
4. **PERT variances:** Sum $\sigma_i^2$ on the critical path only, then take the square root.
5. **Probability at $T_E$:** $D=T_E$ means $Z=0$, or 50%, not 100%.
6. **Crashing tied paths:** Crashing only one of two critical paths does not reduce $T$.
7. **Capacity denominators:** Utilization divides by design capacity; efficiency divides by effective capacity.
8. **Rounding up counts:** $N_{\min}$ and Kanban $N_k$ always round up ($\lceil\cdot\rceil$).
9. **EOQ/EPQ units and price:** Keep $D,H$ annual; match $d,p$ units; use $H=ic$; include $Dc$ for discounts.
10. **Safety stock and ABC:** Fixed $L$ uses $\sigma_d\sqrt{L}$, not $\sigma_d L$. ABC ranks by $D\times c$, not unit count.
