---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-managing-engineering-operations-and
board-subject: MESL
tags:
  - engineering-management
  - mesl
  - reviewer
  - operations
  - inventory
  - quality
  - reliability
  - ip-code
---

# Managing Engineering Operations and Innovation - Reviewer

> [!abstract] What this lesson asks for
> - Compute partial and multifactor productivity growth, capacity utilization, efficiency, line balance, and site crossovers.
> - Solve EOQ, quantity discounts, EPQ, reorder point with safety stock, and ABC classification.
> - Explode a BOM, offset MRP releases by lead time, and size kanban loops and takt time.
> - Match quality gurus, tools, and COQ categories; compute control-chart limits, $C_p$, $C_{pk}$, DPMO, RTY, and FMEA RPN.
> - Compute exponential and Weibull reliability, system reliability, availability, and OEE.
> - Distinguish invention from innovation, evaluate ECV, and recall RA 8293 IP terms.

Full treatment and derivations: [[Managing Engineering Operations and Innovation]].

## 1. Terms

- **Operations horizons:** strategic (capacity, location, layout), tactical (aggregate plan, inventory), operational (scheduling, control).
- **Layouts:** process (low volume, high variety; flexible, high WIP), product/line (high volume, low variety; low unit cost), cellular (part families; short flow), fixed-position (product stays still).
- **Aggregate planning:** level (constant output, inventory absorbs swings) vs chase (output tracks demand via hiring and layoffs).
- **Demand & ABC/VED:** independent demand (finished goods, spares; EOQ/ROP) vs dependent demand (components; MRP). ABC ranks by annual value ($D\times c$): A holds 10-20% of items, 65-80% of value. VED ranks spares as Vital, Essential, or Desirable.
- **MRP, MRP II, ERP:** MRP is a push system using MPS, BOM (low-level coding), and inventory records. MRP II adds capacity and money; ERP integrates finance, purchasing, and sales.
- **JIT & lean:** seven wastes (*muda*): overproduction, waiting, transportation, over-processing, inventory, motion, defects. Kanban (card signal), heijunka (level schedule), jidoka (stop on defect), poka-yoke (mistake-proofing), kaizen (continuous improvement), SMED (fast changeover), andon (stop signal), 5S (sort, set in order, shine, standardize, sustain).
- **Quality gurus:** Shewhart (control charts, 1924). Deming (14 points, PDCA, common vs special cause, seven deadly diseases). Juran (fitness for use, trilogy, Pareto). Crosby (zero defects, conformance, prevention, price of nonconformance). Feigenbaum (TQC). Ishikawa (quality circles, fishbone 6 M's). Taguchi (loss function). Shingo (poka-yoke, SMED).
- **ISO 9001, QFD, FMEA:** ISO 9001 certifies a quality management system (7 principles). QFD links customer "whats" to engineering "hows." FMEA ranks failures by $RPN=S\times O\times D$.
- **Cost of quality (COQ):** conformance (prevention, appraisal) vs nonconformance (internal failure, external failure).
- **Seven basic tools:** check sheet, histogram, Pareto chart, fishbone diagram, scatter diagram, control chart, flow chart or stratification.
- **Six sigma:** max 3.4 DPMO (with 1.5$\sigma$ shift); DMAIC improves existing processes, DMADV designs new ones.
- **Maintenance:** breakdown (run to failure), preventive (calendar/hours; wear-out only), predictive (vibration, oil, thermography), RCM (criticality), TPM (operator care). First PM step: equipment inventory.
- **Innovation:** invention is a new idea; innovation is its first commercial use. Disruptive starts simpler/cheaper at the low end. Rogers' adopters: innovators 2.5%, early adopters 13.5%, early majority 34%, late majority 34%, laggards 16%.
- **RA 8293 (IP Code):** creates IPOPHL, first-to-file patents. Non-patentable: discoveries, theories, math methods, business schemes, programs as such, treatments, plant/animal breeds, aesthetics. Trade secrets last while secret.

| IP right (RA 8293) | Requirements | Term | Renewal |
| :---- | :---- | :---- | :---- |
| Patent (Sec. 54) | Novelty, inventive step, industrial applicability | 20 y from filing | None |
| Utility model (Sec. 109) | Novelty, industrial applicability | 7 y from filing | None |
| Industrial design (Sec. 118) | New/original ornamental design | 5 y from filing | 2x5 y (15 y max) |
| Trademark (Sec. 145-146) | Distinctive sign (use due at 3 y, 5 y) | 10 y from reg. | Unlimited 10-y |
| Copyright (Part IV) | Originality; arises on creation | Life + 50 y (applied art: 25 y) | None |

![[16.5-26-ip-terms.png|420]]
*Term of protection for each IP right under RA 8293. Pack Fig. 27.*

## 2. Formulas

### Operations, capacity and line balancing

$$P=\frac{\text{output}}{\text{input}},\quad \text{Util.}=\frac{\text{actual}}{\text{design}},\quad \text{Eff.}=\frac{\text{actual}}{\text{effective}},\quad Q^*_{\text{cross}}=\frac{F_j-F_i}{v_i-v_j}$$

$$CT=\frac{\text{time}}{\text{demand}},\quad N_{\min}=\left\lceil\frac{\sum t}{CT}\right\rceil,\quad \text{Line eff.}=\frac{\sum t}{N\cdot CT}$$

### Inventory, MRP and lean

Annual demand $D$, order/setup cost $S$, holding cost $H=ic$ (per unit-yr), daily usage $d$, production rate $p$, lead time $L$:

$$Q^*=\sqrt{\frac{2DS}{H}},\quad TC^*=\sqrt{2DSH},\quad N=\frac{D}{Q^*},\quad \frac{TC(kQ^*)}{TC^*}=\frac{1}{2}\left(k+\frac{1}{k}\right)$$

![[16.5-05-eoq-cost-curves.png|420]]
*Holding, ordering, and total variable cost vs order quantity. Pack Fig. 5.*

Discounts: $TC=Dc+DS/Q+Qic/2$. Production lot (EPQ):

$$Q_p^*=\sqrt{\frac{2DS}{H(1-d/p)}},\quad I_{\max}=Q_p(1-d/p),\quad TC_p^*=\sqrt{2DSH(1-d/p)}$$

Reorder point ($z$: 90%=1.282, 95%=1.645, 97.5%=1.960, 99%=2.326):

$$\text{ROP}=dL+z\sigma_L,\quad \sigma_L=\sigma_d\sqrt{L}\text{ (fixed }L\text{)},\quad \sigma_L=\sqrt{L\sigma_d^2+d^2\sigma_{LT}^2}\text{ (var. }L\text{)}$$

![[16.5-08-rop-safety-stock.png|420]]
*Reorder point and safety stock at 95% service level. Pack Fig. 8.*

MRP: $\text{Net}=\max[0,\text{Gross}-(\text{on hand}+\text{receipts})]$; release offset by $L$. Kanban: $k=\lceil DL(1+\alpha)/C\rceil$. Takt: $\text{time}/\text{demand}$.

![[16.5-10-bom-tree.png|420]]
*Product structure tree with quantity per parent and lead time. Pack Fig. 10.*

### Quality, capability and six sigma

$$\bar{x}\text{: }\bar{\bar{x}}\pm A_2\bar{R},\quad R\text{: }UCL=D_4\bar{R},\ LCL=D_3\bar{R},\quad \hat{\sigma}=\frac{\bar{R}}{d_2}$$

At $n=5$: $A_2=0.577$, $D_3=0$, $D_4=2.114$, $d_2=2.326$. Attributes ($LCL\ge 0$): $p\text{: }\bar{p}\pm3\sqrt{\bar{p}(1-\bar{p})/n}$; $c\text{: }\bar{c}\pm3\sqrt{\bar{c}}$.

$$C_p=\frac{USL-LSL}{6\sigma},\quad C_{pk}=\min!\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right)$$

![[16.5-17-capability.png|420]]
*Centered ($C_p=C_{pk}$) vs off-center ($C_{pk}<C_p$) capability. Pack Fig. 18.*

$$\text{DPMO}=\frac{\text{defects}}{\text{units}\times\text{opps.}}\times10^6,\quad RTY=\prod y_i,\quad RPN=SOD,\quad L=k(y-m)^2$$

### Reliability, maintenance and R&D

Exponential ($\beta=1$): $R=e^{-\lambda t}$, $\text{MTBF}=1/\lambda$, $t_p=-\ln p/\lambda$. Weibull: $R=\exp[-(t/\eta)^\beta]$, $\text{MTTF}=\eta,\Gamma(1+1/\beta)$.

![[16.5-19-bathtub-curve.png|420]]
*Bathtub curve phases and Weibull shape parameter $\beta$. Pack Fig. 20.*

$$R_s=\prod R_i,\quad R_p=1-\prod(1-R_i),\quad R_{\text{2-of-3}}=3R^2-2R^3,\quad R_{\text{stb}}=e^{-\lambda t}(1+\lambda t)$$

$$A=\frac{\text{MTBF}}{\text{MTBF}+\text{MTTR}},\quad \text{OEE}=APQ,\quad \text{ECV}=[(PV\cdot P_c-C)P_t]-D$$

## 3. Worked answers

**1. Productivity (constant price PHP 95/unit)**

- M1: out PHP 798,000; in PHP 714,000; $P_{\text{lab}}=4.000\text{ u/h}$; $P_{\text{MF}}=1.1176$.
- M2: out PHP 864,500; in PHP 755,600; $P_{\text{lab}}=4.1935\text{ u/h}$; $P_{\text{MF}}=1.1441$.
- Growth: labor $\boxed{+4.84\%}$, multifactor $\boxed{+2.37\%}$.

**2. Line balancing (420 min/day, 300 u/day, $\sum t=6.3$ min, 6 stations)**

- $CT=420/300=\boxed{1.40\text{ min}}$; $N_{\min}=\lceil 6.3/1.40\rceil=\boxed{5}$; eff. $=6.3/(6\times1.40)=\boxed{75.0\%}$.

**3. EOQ ($D=12{,}000\text{/yr}$, $c=30$, $S=450$, $i=20\%$)**

- $H=0.20(30)=\text{PHP }6.00\text{/unit-yr}$.
- $Q^*=\sqrt{2(12{,}000)(450)/6}=\boxed{1{,}342\text{ units}}$; $N=\boxed{8.94\text{/yr}}$; $T=\boxed{40.8\text{ days}}$.
- $TC^*=\sqrt{2(12{,}000)(450)(6)}=\boxed{\text{PHP }8{,}049.84\text{/yr}}$ (PHP 4,024.92 each).

**4. EPQ ($D=18{,}000\text{/yr}$, 250 d, $p=300\text{/d}$, $S=1{,}200$, $H=8$)**

- $d=18{,}000/250=72\text{/d}$; $Q_p^*=\sqrt{43{,}200{,}000/[8(0.76)]}=\boxed{2{,}666\text{ units}}$.
- $I_{\max}=2{,}665.57(0.76)=\boxed{2{,}026\text{ units}}$; $TC_p^*=\boxed{\text{PHP }16{,}206.67\text{/yr}}$.

**5. ROP ($d=40\text{/d}$, $\sigma_d=6\text{/d}$, $L=9\text{ d}$, 95% service, $z=1.6449$)**

- Fixed $L$: $\sigma_L=6\sqrt{9}=18$; $SS=\boxed{29.6\text{ units}}$; $\text{ROP}=360+29.6=\boxed{389.6\text{ units}}$.
- Variable $L$ ($\sigma_{LT}=2\text{ d}$): $\sigma_L=\sqrt{9(36)+1{,}600(4)}=82.00$; $\text{ROP}=\boxed{494.9\text{ units}}$.

**6. BOM, kanban and takt**

- 50 P (1 A, 2 B; A: 2 C, 1 D; B: 3 C): $A=50$, $B=100$, $C=100+300=\boxed{400}$, $D=50$.
- Kanban ($D=120\text{/h}$, $L=0.5\text{ h}$, $\alpha=0.10$, $C=20$): $k=3.30\to\boxed{4}$.
- Takt (7.5 h, 450 u): $7.5(3{,}600)/450=\boxed{60\text{ s}}$.

**7. Capability ($25.00\pm0.08\text{ mm}$, $\mu=25.015$, $\hat{\sigma}=0.02052$)**

- $C_p=0.16/(6\times0.02052)=\boxed{1.30}$; $C_{pu}=1.056$, $C_{pl}=1.543\implies C_{pk}=\boxed{1.06}$.
- Nonconforming: $\boxed{770\text{ ppm}}$ (centered: $\boxed{97\text{ ppm}}$).

**8. Reliability, availability and OEE**

- Pump ($\lambda=0.0002\text{/h}$): $\text{MTBF}=\boxed{5{,}000\text{ h}}$; $R(1{,}000)=\boxed{0.819}$; $t_{90}=\boxed{526.8\text{ h}}$.
- Mixed ($0.97$, $0.90\parallel0.85$, $0.92$): $R=0.97(0.985)(0.92)=\boxed{0.879}$.
- $\lambda=0.001\text{/h}$, 500 h: active parallel $\boxed{0.845}$; standby $\boxed{0.910}$.
- Availability (400 h, 8 h): $A=400/408=\boxed{0.980}$; downtime $\boxed{171.8\text{ h/yr}}$.
- OEE (480 min, 60 down, 0.5 min/u, 700 made, 665 good): $0.875(0.833)(0.950)=\boxed{69.3\%}$.

**9. ECV and R&D intensity ($P_t=0.70$, $P_c=0.50$, $PV=12\text{M}$, $C=3\text{M}$, $D=1\text{M}$)**

- $\text{ECV}=[(12\times0.50-3)(0.70)]-1=\boxed{\text{PHP }+1.10\text{M}}$; R&D $=96/3{,}000=\boxed{3.2\%}$.

## 4. Traps

1. **Efficiency vs utilization:** effective capacity vs design capacity.
2. **EOQ units:** keep $D$, $S$, and $H$ on the same yearly base.
3. **EOQ balance:** if ordering cost differs from holding cost, $Q$ is not the EOQ.
4. **Discounts:** compare total cost including purchase cost $Dc$.
5. **Safety stock:** multiply $\sigma_d$ by $\sqrt{L}$, not $L$.
6. **Takt vs cycle time:** customer pace vs process pace.
7. **Gurus:** zero defects is Crosby; fitness for use is Juran; 14 points are Deming; control charts are Shewhart.
8. **Control vs spec limits:** control limits are data-driven; a stable chart can still fail specs.
9. **$C_p$ vs $C_{pk}$:** $C_{pk}\le C_p$ always.
10. **Six sigma 3.4 DPMO:** includes a 1.5$\sigma$ mean shift.
11. **MTBF survival:** at $t=\text{MTBF}$, $R=0.368$ (63.2% failed), not 0.50.
12. **Series vs parallel:** series falls below the weakest unit; parallel beats the best.
13. **Preventive replacement:** does not help a constant failure rate ($\beta=1$); requires wear-out ($\beta>1$).
14. **Patent vs utility model:** inventive step and 20 y vs none and 7 y; neither renews. Only trademark renews indefinitely.
15. **Copyright:** arises on creation without registration. Applied art lasts 25 y from making.
