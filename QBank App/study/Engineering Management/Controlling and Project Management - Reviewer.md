---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-controlling-and-project-management
board-subject: MESL
tags:
  - engineering-management
  - reviewer
---

# Controlling and Project Management - Reviewer

> [!abstract] What this lesson asks for
> - Name the four control steps, three control timings, and four Balanced Scorecard perspectives.
> - Split budget variances (volume, spending, price, quantity) and compute control-chart limits.
> - Identify PMBOK terms: project vs operation, five process groups, ten knowledge areas, WBS, work package, Gantt chart, dummy activity.
> - Run CPM forward and backward passes for duration, total float, free float, and critical path.
> - Compute PERT expected time, critical-path variance, completion probability, and target date.
> - Crash a network by cost slope for the least-cost schedule.
> - Compute EVM variances, indices, EAC/ETC/VAC/TCPI, and EMV contingency reserves.

Full treatment, derivations and every worked step: [[Controlling and Project Management]].

## 1. Terms

- **Controlling:** monitoring performance, comparing it with the plan, and correcting deviations outside the allowed range. Steps: set standards, measure performance, compare with standard, take corrective action.
- **Management by exception:** acting only on deviations exceeding the allowed range.
- **Control timings:** **feedforward** acts before work begins (prevents errors); **concurrent** acts during work (direct supervision, in-process checks); **feedback** acts after work finishes.
- **Standards:** measurable targets in quantity, quality, cost, or time.
- **Balanced Scorecard:** four perspectives in board order: financial (lagging), customer, internal process, learning and growth (leading).
- **Budgets:** **static** fixes cost for one planned output; **flexible** restates cost at actual output; **zero-based** justifies every item from zero each period.
- **Control limits:** three standard deviations of the sample mean from the center line. Points outside signal an **assignable cause**; inside is **common cause**.
- **Project vs operation:** a project is temporary and unique; an operation is ongoing and repetitive. **Triple constraint:** scope, time, cost.
- **PMBOK (6th ed.):** five process groups (initiating, planning, executing, monitoring and controlling, closing) and ten knowledge areas (integration, scope, schedule, cost, quality, resource, communications, risk, procurement, stakeholder).
- **WBS:** deliverable-oriented hierarchy down to the **work package** (lowest managed level). The **100 % rule** requires children to equal 100% of the parent. It defines what, not when.
- **Gantt chart:** bar chart of durations and progress over time. A **milestone** is a zero-duration diamond.
- **Network diagrams:** **AON** puts activities in boxes (no dummies); **AOA** puts activities on arrows and uses **dummy activities** (zero duration, zero cost) for pure dependencies.
- **Critical path:** longest path through the network; every activity on it has zero total float.
- **Crashing vs fast tracking:** **crashing** adds resources (raises direct cost); **fast tracking** overlaps sequential tasks (raises risk).
- **Smoothing vs leveling:** **smoothing** shifts non-critical tasks inside float (end date fixed); **leveling** meets a resource limit (may extend end date).
- **EVM base terms:** **BAC** = total budget; **PV** = budgeted cost of scheduled work; **EV** = budgeted cost of work done; **AC** = actual cost spent.
- **Threat responses:** **avoid** (remove cause), **transfer** (insurance, fixed-price contract), **mitigate** (lower probability or impact), **accept** (hold reserve).
- **Reserves:** **contingency** covers identified risks (inside baseline); **management reserve** covers unforeseen work (outside baseline).

![[16.4-01-control-process.png|420]]
*Figure 1. Four-step control loop: standard, measurement, comparison, correction.*

![[16.4-02-control-types.png|420]]
*Figure 2. Feedforward (inputs), concurrent (process), and feedback (outputs).*

## 2. Formulas

**Budget variances (accounting sign: positive = unfavorable)** $$V=\text{actual}-\text{standard}$$ $$\text{Volume}=\text{flexible}-\text{static} \qquad \text{Spending}=\text{actual}-\text{flexible}$$ $$\text{Price}=(P_a-P_s)Q_a \qquad \text{Quantity}=(Q_a-Q_s)P_s$$ $P_a,P_s$: actual/standard price (PHP/unit); $Q_a$: actual quantity; $Q_s$: standard quantity for **actual output**.

**Control limits (sample means)** $$\text{UCL}=\bar{\bar{X}}+A_2\bar{R} \qquad \text{LCL}=\bar{\bar{X}}-A_2\bar{R}$$ $A_2=0.577$ for $n=5$; units match $X$.

**CPM passes and float (days)** $$\text{ES}=\max(\text{EF}_{\text{pred}}),\quad \text{EF}=\text{ES}+d,\quad T=\max(\text{EF})$$ $$\text{LF}=\min(\text{LS}_{\text{succ}}),\quad \text{LS}=\text{LF}-d$$ $$\text{TF}=\text{LS}-\text{ES}=\text{LF}-\text{EF} \qquad \text{FF}=\min(\text{ES}_{\text{succ}})-\text{EF}$$

![[16.4-08-cpm-network.png|420]]
*Figure 3. AON network of Worked Example 4 (ES/EF top, LS/LF bottom, red critical path).*

**PERT (beta approximation)** $$t_e=\frac{a+4m+b}{6},\quad \sigma^2=\left(\frac{b-a}{6}\right)^2,\quad \sigma_T^2=\sum\sigma^2_{\text{critical}},\quad z=\frac{D-T_E}{\sigma_T}$$ Common $z$: 90% $=1.28$, 95% $=1.645$, 97.5% $=1.96$, 99% $=2.33$.

![[16.4-12-pert-normal.png|420]]
*Figure 4. Normal approximation of project duration for Worked Example 5.*

**Crashing** $$\text{slope}=\frac{C_{\text{crash}}-C_{\text{normal}}}{t_{\text{normal}}-t_{\text{crash}}}\ (\text{PHP/day}),\qquad C_{\text{total}}=C_{\text{direct}}+C_{\text{indirect}}$$

![[16.4-14-crash-total-cost.png|420]]
*Figure 5. Direct, indirect, and total cost vs duration for Worked Example 6.*

**EVM (PMBOK sign: negative variance = bad, index < 1 = bad)** $$\text{PV}=\%*{\text{plan}}\text{BAC},\quad \text{EV}=\%*{\text{actual}}\text{BAC}$$ $$\text{CV}=\text{EV}-\text{AC},\quad \text{SV}=\text{EV}-\text{PV},\quad \text{CPI}=\frac{\text{EV}}{\text{AC}},\quad \text{SPI}=\frac{\text{EV}}{\text{PV}}$$

- Default: $\text{EAC}_1=\text{BAC}/\text{CPI}$. Atypical: $\text{EAC}_2=\text{AC}+(\text{BAC}-\text{EV})$. Combined: $\text{EAC}_3=\text{AC}+(\text{BAC}-\text{EV})/(\text{CPI}\cdot\text{SPI})$.
- $\text{ETC}=\text{EAC}-\text{AC}$, $\text{VAC}=\text{BAC}-\text{EAC}$, $\text{TCPI}=(\text{BAC}-\text{EV})/(\text{BAC}-\text{AC})$, $T_{\text{est}}=T_{\text{plan}}/\text{SPI}$.

![[16.4-17-evm-quadrant.png|420]]
*Figure 6. CPI vs SPI quadrant map around the 1.00 baseline.*

**Risk EMV:** $\text{EMV}=p\times\text{impact}$ (PHP).

## 3. Worked answers

**1. Flexible budget (WE 1).** Plan 10,000 units at PHP 20; actual 11,000 units, PHP 232,000.

- Static: $20(10{,}000)=200{,}000\text{ PHP}$; Flexible: $20(11{,}000)=220{,}000\text{ PHP}$
- Volume variance $=220{,}000-200{,}000=\boxed{20{,}000\text{ PHP}}$
- Spending variance $=232{,}000-220{,}000=\boxed{12{,}000\text{ PHP U}}$

**2. Price and quantity variances (WE 2).** Standard 2 kg/unit at PHP 45/kg; 11,000 units, 22,800 kg at PHP 46.50/kg.

- $Q_s=2(11{,}000)=22{,}000\text{ kg}$
- Price $=(46.50-45.00)(22{,}800)=\boxed{34{,}200\text{ PHP U}}$
- Quantity $=(22{,}800-22{,}000)(45)=\boxed{36{,}000\text{ PHP U}}$

**3. Control limits (WE 3).** $n=5$, $\bar{\bar{X}}=50.00\text{ mm}$, $\bar{R}=2.4\text{ mm}$, $A_2=0.577$.

- $\text{UCL}=50.00+0.577(2.4)=\boxed{51.385\text{ mm}}$
- $\text{LCL}=50.00-0.577(2.4)=\boxed{48.615\text{ mm}}$

**4. CPM (WE 4).** A(3), B(5,A), C(4,A), D(6,B), E(2,C), F(4,C), G(3,D,E), H(5,F,G).

- Critical path A-B-D-G-H $=3+5+6+3+5=\boxed{22\text{ days}}$ (others: 17 d, 16 d)
- Activity C: $\text{ES}=3$, $\text{EF}=7$, $\text{LS}=8$, $\text{LF}=12$; $\text{TF}=8-3=\boxed{5\text{ d}}$, $\text{FF}=7-7=\boxed{0\text{ d}}$

**5. PERT (WE 5).** Critical path A-B-D-G-H: A(2,3,4), B(3,5,7), D(4,6,10), G(2,3,4), H(3,5,7).

- $t_{e,\text{D}}=(4+24+10)/6=6.333\text{ d}$; $\sigma_{\text{D}}^2=((10-4)/6)^2=1.000\text{ d}^2$
- $T_E=3+5+6.333+3+5=\boxed{22.33\text{ d}}$
- $\sigma_T^2=0.111+0.444+1.000+0.111+0.444=2.111\text{ d}^2$; $\sigma_T=\sqrt{2.111}=1.453\text{ d}$
- Day 24: $z=(24-22.333)/1.453=1.147$; $P(T\le24)=\boxed{87.4\%}$ (87.5% at $z=1.15$)
- Day 22: $z=(22-22.333)/1.453=-0.229$; $P(T\le22)=\boxed{40.9\%}$
- 95% date: $D=22.333+1.645(1.453)=\boxed{24.72\text{ d}}$

**6. Crashing (WE 6).** Normal A-B-D-F $=20\text{ d}$, direct PHP 960k, indirect PHP 40k/d. Slopes: A 30k/d (max 2 d), D 50k/d (max 2 d), B 60k/d, F 60k/d.

- Crash A by 2 d (30 < 40): $T=18\text{ d}$, direct $=960+60=1{,}020\text{k}$, indirect $=40(18)=720\text{k}$
- Stop (D slope 50 > 40). Least cost $=\boxed{\text{PHP }1{,}740\text{k at }18\text{ days}}$

**7. Earned value (WE 8).** $\text{BAC}=\text{PHP }4{,}800{,}000$, 12 mo, month 6: plan 55%, actual 48%, $\text{AC}=2{,}500{,}000$.

- $\text{PV}=0.55(4{,}800{,}000)=2{,}640{,}000\text{ PHP}$; $\text{EV}=0.48(4{,}800{,}000)=2{,}304{,}000\text{ PHP}$
- $\text{CV}=2{,}304{,}000-2{,}500{,}000=\boxed{-196{,}000\text{ PHP}}$; $\text{SV}=2{,}304{,}000-2{,}640{,}000=\boxed{-336{,}000\text{ PHP}}$
- $\text{CPI}=2{,}304{,}000/2{,}500{,}000=\boxed{0.922}$; $\text{SPI}=2{,}304{,}000/2{,}640{,}000=\boxed{0.873}$
- $\text{EAC}_1=4{,}800{,}000/0.9216=\boxed{5{,}208{,}333\text{ PHP}}$; $\text{ETC}=\boxed{2{,}708{,}333\text{ PHP}}$; $\text{VAC}=\boxed{-408{,}333\text{ PHP}}$
- $\text{TCPI}=(4{,}800{,}000-2{,}304{,}000)/(4{,}800{,}000-2{,}500{,}000)=\boxed{1.085}$; $T_{\text{est}}=12/0.8727=\boxed{13.75\text{ mo}}$

**8. EMV (WE 10).** Threats: turbine (30%, 400k), soil (20%, 900k), permit (10%, 250k).

- $\text{EMV}=0.30(400{,}000)+0.20(900{,}000)+0.10(250{,}000)=\boxed{325{,}000\text{ PHP}}$

## 4. Traps

1. **Control steps:** four steps starting with standards in most board texts; three in Robbins and Coulter. Follow the stem.
2. **Feedforward vs feedback:** classified by timing (before, during, after), not by instrument.
3. **Variance sign:** accounting uses actual minus standard (positive is bad); EVM uses EV minus AC/PV (negative is bad).
4. **Static vs flexible budget:** evaluate cost control at actual output ($Q_s$ for actual units).
5. **Slack vs float:** event slack (PERT) vs activity float (CPM); default is total float.
6. **Critical path:** longest path, not sum of all durations; watch for tied parallel paths.
7. **Float order:** $\text{IF}\le\text{FF}\le\text{TF}$.
8. **PERT variance:** add variances (never $\sigma$) on the critical path only; $\sigma=(b-a)/6$.
9. **Crashing:** critical activities only, lowest slope first; shorten tied paths together.
10. **Smoothing vs leveling:** smoothing stays in float; PMBOK leveling may extend the end date.
11. **EV is not AC:** EV is budgeted value of work done; EV is the numerator in CPI and SPI; default EAC is BAC/CPI.
12. **Process groups vs knowledge areas:** five groups; ten areas in PMBOK 6th edition.
