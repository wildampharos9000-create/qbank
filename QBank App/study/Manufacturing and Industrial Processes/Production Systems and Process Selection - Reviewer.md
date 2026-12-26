---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-production-systems-and-process
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - production-systems
  - process-selection
  - dfma
  - reviewer
---

# Production Systems and Process Selection - Reviewer

> [!abstract] What this lesson asks for
> - Match volume $Q$ and product variety to job shop, batch, mass/flow, or continuous production and the four plant layouts.
> - Compute batch lead time ($MLT$), production time ($T_p$), rate ($R_p$), capacity ($PC$), actual output, and Little's Law $WIP$.
> - Locate the Customer Order Decoupling Point (CODP) across MTS, ATO, MTO, and ETO and compare holding costs.
> - Screen processes by tolerance, roughness ($R_a$), and capability ($C_p, C_{pk}$), then solve scrap-adjusted unit cost and break-even problems.
> - Apply the Boothroyd-Dewhurst $N_{\min}$ test, DFA efficiency ($E_{\text{ma}}$), poka-yoke, 3-2-1 datums, and worst-case vs. RSS stack-up.

Full treatment, derivations and every worked step: [[Production Systems and Process Selection]].

## 1. Terms

- **Manufacturing process vs. production system:** A process physically alters a starting material's geometry, properties, or surface. A production system combines facilities (machines, tooling, layout) and support systems (design, planning, control, quality).
- **Processing vs. assembly:** Processing modifies one part via shaping (casting, particulate, deformation, removal), property-enhancing (heat treatment), or surface processing (cleaning, coating). Assembly joins parts permanently (welding, brazing, soldering, adhesives) or mechanically (bolts, rivets, press fits, snap-fits).
- **Soft vs. hard variety:** Soft variety means minor model differences sharing most steps (cellular). Hard variety means distinct geometries and routings (job shop or changeover batch).
- **Production modes:** Low volume ($Q = 1\text{-}100\text{ units/yr}$) uses a **job shop**; medium ($100\text{-}10{,}000$) uses **batch** (hard variety) or **cellular manufacturing** via **Group Technology (GT)** part families (soft variety); high ($>10{,}000$) uses **mass production** (quantity on single dedicated machines, or flow-line along conveyors); 24/7 uninterrupted streams use **continuous production**.

![[d4b-1-production-volume-variety.png|420]]
*Volume-variety bands and schematic flow paths of the four plant layouts (Groover, Ch. 1, 39).*

| Layout | Arrangement | Best Mode | WIP & Breakdown Risk |
| :---- | :---- | :---- | :---- |
| **Fixed-position** | Heavy product stationary; workers/tools move (ships, boilers) | Large job shop | Low part travel; low risk |
| **Process (functional)** | Machines grouped by type (lathes, mills); jumbled flow | Job shop, hard batch | Highest WIP (90% to 95% move/wait); low risk |
| **Cellular (GT)** | Mixed machines in U-shaped cells per part family | Soft-variety batch | Low WIP; moderate risk |
| **Product (line)** | Machines ordered by operation sequence on a conveyor | Mass / continuous | Minimal WIP; high risk (one stop halts line) |

- **Customer Order Decoupling Point (CODP):** The stage separating forecast-driven (push) work from order-driven (pull) work when production lead time ($P$-time) exceeds customer wait time ($D$-time).
- **Order fulfillment strategies:** **MTS** stocks finished goods (shortest $D$-time, highest obsolescence risk); **ATO** stocks modules and uses **postponement** (delayed differentiation) for final assembly; **MTO** stocks raw material for proven designs; **ETO** starts at custom design (longest $D$-time).

![[d4b-1-order-fulfillment-codp.png|420]]
*CODP position, buffer inventory location, and wait time across MTS, ATO, MTO, and ETO.*

- **Process screening ($R_a$, IT grade):** Sand casting ($6.3\text{-}25,\mu\text{m}$, IT12-16); hot forging ($3.2\text{-}12.5,\mu\text{m}$, IT11-14); investment/die casting ($0.8\text{-}3.2,\mu\text{m}$, IT7-10); CNC milling ($0.8\text{-}6.3,\mu\text{m}$, IT7-10); finish turning ($0.4\text{-}3.2,\mu\text{m}$, IT6-9); grinding ($0.1\text{-}1.6,\mu\text{m}$, IT5-7); honing/lapping ($0.025\text{-}0.8,\mu\text{m}$, IT4-6). Tighter tolerances raise cost exponentially ($6\times$ to $30\times$).

![[d4b-1-tolerance-surface-cost.png|420]]
*Machining cost escalation with tighter tolerance and achievable $R_a$ ranges (Kalpakjian & Schmid, Ch. 35, 40).*

- **DFM vs. DFA:** **DFM** optimizes individual part geometry for fabrication. **DFA** cuts part count and assembly time first; design is ~5% of development outlay but locks in ~70% of manufacturing cost.
- **Boothroyd-Dewhurst $N_{\min}$ test:** Excluding the base part, a part is necessary only if it (1) moves relative to assembled parts in operation, (2) requires a different material or isolation, or (3) must be separate for assembly or maintenance access.
- **Poka-yoke:** Physical geometry (offset pins, asymmetric holes, stepped shafts) preventing wrong-way assembly. Make parts fully symmetric or clearly asymmetric, never near-symmetric.
- **3-2-1 locating and datums:** Primary plane (3 points, 3 DOFs), secondary (2 points, 2 DOFs), tertiary (1 point, 1 DOF). **Chain dimensioning** stacks tolerances end-to-end; **baseline (datum) dimensioning** references Datum $A$ directly ($\pm t$ to $A$, $\pm 2t$ between non-datum features).

![[d4b-1-dfma-poka-yoke-datum.png|420]]
*DFMA consolidation with poka-yoke locating pin and chain vs. baseline datum stack-up.*

## 2. Formulas

**Batch Production, Capacity, and WIP** $$MLT = \sum_{i=1}^{n_o}\left(T_{su,i} + Q,T_{o,i} + T_{no,i}\right) \qquad T_p = \frac{T_{su}}{Q} + T_o \qquad R_p = \frac{1}{T_p}$$ $$A = \frac{MTBF - MTTR}{MTBF} \qquad PC_{\text{nominal}} = H,R_p \qquad R_{\text{actual}} = H,A,U,R_p \qquad WIP = R_{\text{eff}}\cdot MLT$$ Symbols: $Q$ batch size (parts); $T_{su,i}, T_{no,i}$ setup and non-operation times per batch (h); $T_{o,i}$ operation time (h/part; use $R_p = 60/T_{p,[\text{min}]}$ parts/h); $H$ scheduled hours (h/wk); $A$ availability; $U$ utilization; $R_{\text{eff}}$ throughput rate in matching time units.

**Holding Cost, Scrap-Adjusted Unit Cost, and Break-Even** $$HC = N_{\text{avg}}\cdot c_{\text{unit}}\cdot i \qquad TC(Q) = C_f + C_v,Q \qquad C_u(Q) = \frac{C_f}{Q} + C_v \qquad Q_{\text{BE}} = \frac{C_{f2} - C_{f1}}{C_{v1} - C_{v2}}$$ $$Q_0 = \frac{Q}{1-q} \qquad C_u = \frac{C_f}{Q} + \frac{1}{1-q}\left[C_m + \left(\frac{T_c}{60}\right)C_o + \frac{C_{\text{edge}} + (T_t/60),C_o}{N_{\text{tool}}}\right]$$ Symbols: $N_{\text{avg}}$ average stock (units); $c_{\text{unit}}$ unit value (USD/unit); $i$ holding rate ($\text{yr}^{-1}$); $C_f$ fixed cost (USD); $C_v$ variable cost (USD/unit); $q$ scrap fraction; $Q_0$ gross starts; $C_m$ material cost (USD/blank); $T_c, T_t$ cycle and tool-change times (min); $C_o$ burdened machine-operator rate (USD/h); $C_{\text{edge}}$ edge cost (USD); $N_{\text{tool}}$ parts/edge. For 3 processes ($A, B, C$), $B$ is dominated if $Q_{AB} > Q_{BC}$.

![[d4b-1-breakeven-processes.png|420]]
*Three-process break-even crossovers ($Q_{AB}=250$, $Q_{BC}=4{,}000$) and optimal unit cost zones.*

**Capability, DFA Efficiency, and Stack-Up** $$C_p = \frac{USL - LSL}{6\sigma} \qquad C_{pk} = \min\left(\frac{USL - \mu}{3\sigma},\ \frac{\mu - LSL}{3\sigma}\right)$$ $$E_{\text{ma}} = \frac{3\text{ s}\times N_{\min}}{t_m}\times 100\% \qquad T_{\text{wc}} = \sum_{i=1}^{n} t_i \qquad T_{\text{rss}} = \sqrt{\sum_{i=1}^{n} t_i^2}$$ Symbols: $USL, LSL$ spec limits; $\mu, \sigma$ mean and standard deviation (industrial target $C_{pk}\ge 1.33$); $3\text{ s}$ Boothroyd-Dewhurst ideal baseline per minimum part; $t_m$ assembly time (s); $t_i$ half-tolerance.

## 3. Worked answers

**1. Batch Lead Time, Bottleneck Rate, Capacity, and WIP** Given: $Q=400\text{ parts}$; 4 stations with $T_{su}=[1.5,2.0,1.0,0.5]\text{ h}$, $T_o=[3.0,4.5,2.5,2.0]\text{ min/part}$, $T_{no}=[3.0,4.0,3.0,2.0]\text{ h}$; Station 2 runs $H=40\text{ h/wk}$, $A=0.92$, $U=0.85$. $$\sum T_{su,i} = 5.00\text{ h}, \quad \sum T_{no,i} = 12.00\text{ h}, \quad Q\sum T_{o,i} = (400)\left(\frac{12.00}{60}\text{ h/part}\right) = 80.00\text{ h}$$ $$MLT = 5.00 + 80.00 + 12.00 = \boxed{97.00\text{ h}}$$ $$T_p = \frac{(2.0\text{ h})(60\text{ min/h})}{400\text{ parts}} + 4.5\text{ min/part} = \boxed{4.80\text{ min/part}}, \quad R_p = \frac{60}{4.80} = \boxed{12.50\text{ parts/h}}$$ $$PC_{\text{nominal}} = (40\text{ h/wk})(12.50\text{ parts/h}) = \boxed{500\text{ parts/wk}}$$ $$R_{\text{actual}} = (40\text{ h/wk})(0.92)(0.85)(12.50\text{ parts/h}) = \boxed{391.0\text{ parts/wk}}$$ $$WIP = \left(\frac{391.0\text{ parts/wk}}{40\text{ shift h/wk}}\right)(97.00\text{ shift h}) = (9.775)(97.00) \approx \boxed{948\text{ parts}}$$

**2. Order Fulfillment Feasibility and Holding Cost Savings** Given: $D_{\text{cust}}=5\text{ days}$; procurement $12\text{ d}$, machining $6\text{ d}$, assembly $2\text{ d}$; $i=22\%/\text{yr}$; ATO $160\text{ units}$ at USD 85; MTS $220\text{ units}$ at USD 140. $$P_{\text{ETO}}=20\text{ d}>5\text{ d},\quad P_{\text{MTO}}=8\text{ d}>5\text{ d}\ (\text{infeasible});\quad P_{\text{ATO}}=2\text{ d},\ P_{\text{MTS}}=1\text{ d}\ (\text{feasible})$$ $$HC_{\text{ATO}} = (160)(\text{USD }85)(0.22) = \text{USD }2{,}992.00/\text{yr},\quad HC_{\text{MTS}} = (220)(\text{USD }140)(0.22) = \text{USD }6{,}776.00/\text{yr}$$ $$\Delta HC = 6{,}776.00 - 2{,}992.00 = \boxed{\text{USD }3{,}784.00/\text{yr}\text{ saved with ATO}}$$

**3. Three-Process Break-Even Analysis** Given: Manual ($A$: $C_f=\text{USD }450$, $C_v=\text{USD }28.00$), CNC ($B$: $C_f=\text{USD }4{,}200$, $C_v=\text{USD }13.00$), Die Casting ($C$: $C_f=\text{USD }42{,}000$, $C_v=\text{USD }3.55$). $$Q_{AB} = \frac{4{,}200-450}{28.00-13.00} = \boxed{250\text{ units}},\quad Q_{BC} = \frac{42{,}000-4{,}200}{13.00-3.55} = \boxed{4{,}000\text{ units}}\quad (Q_{AB}<Q_{BC},\text{ CNC viable})$$ $$Q=180:\ C_{u,A} = \frac{450+28.00(180)}{180} = \boxed{\text{USD }30.50/\text{unit}\ (\text{Manual})}$$ $$Q=1{,}500:\ C_{u,B} = \frac{4{,}200+13.00(1{,}500)}{1{,}500} = \boxed{\text{USD }15.80/\text{unit}\ (\text{CNC})}$$ $$Q=10{,}000:\ C_{u,C} = \frac{42{,}000+3.55(10{,}000)}{10{,}000} = \boxed{\text{USD }7.75/\text{unit}\ (\text{Die Casting})}$$

**4. Unit Manufacturing Cost with Scrap** Given: $Q=500\text{ good parts}$, $C_m=\text{USD }4.20$, $T_{su}=1.5\text{ h}$, $T_c=4.5\text{ min}$, $C_o=\text{USD }72.00/\text{h}$, $C_{\text{edge}}=\text{USD }12.00$, $N_{\text{tool}}=30\text{ parts/edge}$, $T_t=3.0\text{ min}$, $q=0.04$. $$C_{\text{mat,g}} = \frac{4.20}{0.96} = \text{USD }4.3750,\quad C_{\text{su,g}} = \frac{(1.5\text{ h})(72.00)}{500} = \text{USD }0.2160,\quad C_{\text{run,g}} = \frac{(4.5/60)(72.00)}{0.96} = \text{USD }5.6250$$ $$C_{\text{tool,g}} = \frac{1}{0.96}\left[\frac{12.00 + (3.0/60)(72.00)}{30}\right] = \frac{0.5200}{0.96} = \text{USD }0.5417/\text{part}$$ $$C_u = 4.3750 + 0.2160 + 5.6250 + 0.5417 = \text{USD }10.7577 \approx \boxed{\text{USD }10.76/\text{good part}}$$ $$TC = (500)(\text{USD }10.7577) = \boxed{\text{USD }5{,}378.83}$$

**5. Boothroyd-Dewhurst DFA Efficiency and Labor Savings** Given: 9 parts ($t_m=68\text{ s}$) redesigned to 3 parts ($t_m'=19\text{ s}$: base, sensor, snap-fit cover); rate $\text{USD }36.00/\text{h}$, $Q=50{,}000\text{ units/yr}$. $$N_{\min} = \boxed{3\text{ parts}},\quad E_{\text{ma}} = \frac{(3\text{ s})(3)}{68\text{ s}}\times 100\% = \boxed{13.24\%},\quad E_{\text{ma}}' = \frac{(3\text{ s})(3)}{19\text{ s}}\times 100\% = \boxed{47.37\%}$$ $$\text{Savings} = \left(\frac{68-19\text{ s}}{3{,}600\text{ s/h}}\right)(\text{USD }36.00/\text{h})(50{,}000\text{ units/yr}) = \boxed{\text{USD }24{,}500.00/\text{yr}}$$

**6. Chain vs. Baseline Tolerance Stack-Up and $C_p$** Given: Target $AD=100.00\pm 0.25\text{ mm}$; 3 cuts each $\pm 0.12\text{ mm}$; centered $\sigma=0.035\text{ mm}$. $$t_{\text{wc,chain}}(AD) = 3(0.12) = \boxed{\pm 0.360\text{ mm}}\ (\text{fails}),\quad t_{\text{rss,chain}}(AD) = \sqrt{3(0.12^2)} = \boxed{\pm 0.208\text{ mm}}\ (\text{passes})$$ $$t_{\text{wc,base}}(AD) = \boxed{\pm 0.120\text{ mm}}\ (\text{passes}),\quad t_{\text{wc,base}}(BC) = 0.12+0.12 = \boxed{\pm 0.240\text{ mm}}$$ $$C_p = \frac{2(0.12\text{ mm})}{6(0.035\text{ mm})} = \frac{0.24}{0.21} = \boxed{1.143}$$

## 4. Traps

1. **Process vs. product layout:** Process layout groups identical machine types for high-variety batch work; product layout orders dissimilar machines along a line for one high-volume product.
2. **MTS vs. ATO buffer:** MTS holds finished goods; ATO holds standard modules and postpones final assembly until an order arrives.
3. **Batch $MLT$ units and grouping:** Multiply $T_o$ by $Q$, keep $T_{su}$ and $T_{no}$ per batch, and convert minutes to hours before adding.
4. **Setup amortization:** Setup cost $T_{su}C_o$ is fixed per batch, so per-part setup cost drops as $1/Q$.
5. **Scrap factor direction:** Gross starts are $Q/(1-q)$, not $Q(1+q)$. At $q=0.04$, $1/0.96 = 1.0417$, not $1.0400$.
6. **Burden rate and tool-change downtime:** Use the burdened machine-operator rate $C_o$, not raw operator pay, and include $(T_t/60)C_o$ inside tooling cost per edge.
7. **Dominated process:** Check $Q_{AB} < Q_{BC}$; if $Q_{AB} > Q_{BC}$, drop $B$ and solve $Q_{AC}$.
8. **Tolerance cost slope:** Halving tolerance does not simply double cost; crossing into grinding or honing multiplies cost nonlinearly.
9. **$C_p$ vs. $C_{pk}$:** $C_p$ uses $6\sigma$, whereas each one-sided term in $C_{pk}$ uses $3\sigma$. High $C_p$ still yields scrap if mean shift pushes $C_{pk} < 1.00$.
10. **DFA $N_{\min}$ and $E_{\text{ma}}$:** Fasteners and loose gaskets rarely pass the $N_{\min}$ test. Always use $3\text{ s}\times N_{\min}$ in the numerator, never $N_{\text{actual}}$.
11. **Baseline dimensioning trade-off:** Datum dimensioning removes stack-up to Datum $A$, but puts $\pm 2t$ onto spans between two non-datum features ($BC$).
