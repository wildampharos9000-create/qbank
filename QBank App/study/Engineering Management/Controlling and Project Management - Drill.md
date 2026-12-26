---
type: drill-set
generated: drill_to_md
drill: emgmt-controlling-and-project-management
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Controlling and Project Management"
companion: "[[Controlling and Project Management - Reviewer]]"
tags:
  - drill
---
# Controlling and Project Management - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Controlling and Project Management - Reviewer]].

## Formulas from memory

> [!question]- CPM1F1. Static budget variance, volume variance, and spending variance (accounting sign convention)
> $$V_{\text{static}} = \text{Actual} - \text{Static}, \quad V_{\text{volume}} = \text{Flexible} - \text{Static}, \quad V_{\text{spending}} = \text{Actual} - \text{Flexible}$$ In cost accounting, a positive variance is unfavorable (U) and a negative variance is favorable (F).

> [!question]- CPM1F2. Direct material price variance and quantity (usage) variance
> $$\text{Price variance} = (P_a - P_s)Q_a, \qquad \text{Quantity variance} = (Q_a - Q_s)P_s$$ where $P_a, P_s$ are actual and standard prices (PHP/unit), $Q_a$ is actual quantity used, and $Q_s$ is standard quantity allowed for the actual output. Their sum equals the flexible-budget spending variance.

> [!question]- CPM1F3. Statistical control limits ($\text{UCL}$ and $\text{LCL}$) for sample means using $\bar{\bar{X}}$ and $\bar{R}$
> $$\text{UCL} = \bar{\bar{X}} + A_2\bar{R}, \qquad \text{LCL} = \bar{\bar{X}} - A_2\bar{R}$$ where $\bar{\bar{X}}$ is the grand mean, $\bar{R}$ is the average sample range, and $A_2 = 3/(d_2\sqrt{n})$ ($A_2 = 0.577$ for $n = 5$).

> [!question]- CPM1F4. CPM forward pass ($\text{ES}, \text{EF}, T$) and backward pass ($\text{LF}, \text{LS}$) equations
> $$\text{ES} = \max(\text{EF}_{\text{pred}}), \quad \text{EF} = \text{ES} + d, \quad T = \max(\text{EF})$$ $$\text{LF} = \min(\text{LS}_{\text{succ}}), \quad \text{LS} = \text{LF} - d$$ Start activities with no predecessors at $\text{ES} = 0$; end activities with no successors at $\text{LF} = T$.

> [!question]- CPM1F5. CPM total float ($\text{TF}$), free float ($\text{FF}$), and independent float ($\text{IF}$)
> $$\text{TF} = \text{LS} - \text{ES} = \text{LF} - \text{EF}, \qquad \text{FF} = \min(\text{ES}_{\text{succ}}) - \text{EF}$$ $$\text{IF} = \max\bigl(0,\ \min(\text{ES}_{\text{succ}}) - \max(\text{LF}_{\text{pred}}) - d\bigr)$$ Always $0 \le \text{IF} \le \text{FF} \le \text{TF}$.

> [!question]- CPM1F6. PERT activity expected duration ($t_e$), standard deviation ($\sigma$), and variance ($\sigma^2$)
> $$t_e = \frac{a + 4m + b}{6}, \qquad \sigma = \frac{b - a}{6}, \qquad \sigma^2 = \left(\frac{b - a}{6}\right)^2$$ where $a$ is optimistic, $m$ is most likely, and $b$ is pessimistic duration (beta distribution).

> [!question]- CPM1F7. PERT critical-path variance ($\sigma_T^2$), completion $Z$-score, and target date ($D$) for a given confidence
> $$\sigma_T^2 = \sum \sigma_{\text{critical}}^2, \qquad z = \frac{D - T_E}{\sigma_T}, \qquad D = T_E + z\sigma_T$$ Only critical-path variances are summed; $P(T \le D) = \Phi(z)$ with common values $z_{0.90} = 1.28$, $z_{0.95} = 1.645$, $z_{0.975} = 1.96$, $z_{0.99} = 2.33$.

> [!question]- CPM1F8. Crashing cost slope ($S_c$) and total project cost ($C$)
> $$\text{Cost slope} = \frac{C_{\text{crash}} - C_{\text{normal}}}{t_{\text{normal}} - t_{\text{crash}}}, \qquad C_{\text{total}} = C_{\text{direct}} + C_{\text{indirect}}$$ Units of cost slope are PHP/day; stop crashing for least cost when the marginal slope is not less than the daily indirect cost.

> [!question]- CPM1F9. EVM planned value ($\text{PV}$), earned value ($\text{EV}$), cost variance ($\text{CV}$), and schedule variance ($\text{SV}$)
> $$\text{PV} = \%_{\text{planned}} \times \text{BAC}, \qquad \text{EV} = \%_{\text{actual}} \times \text{BAC}$$ $$\text{CV} = \text{EV} - \text{AC}, \qquad \text{SV} = \text{EV} - \text{PV}$$ In EVM, negative variances mean over budget ($\text{CV} < 0$) or behind schedule ($\text{SV} < 0$).

> [!question]- CPM1F10. EVM cost performance index ($\text{CPI}$), schedule performance index ($\text{SPI}$), and rough time forecast
> $$\text{CPI} = \frac{\text{EV}}{\text{AC}}, \qquad \text{SPI} = \frac{\text{EV}}{\text{PV}}, \qquad \text{Forecast duration} \approx \frac{\text{Planned duration}}{\text{SPI}}$$ Indices below $1$ mean over budget ($\text{CPI} < 1$) or behind schedule ($\text{SPI} < 1$).

> [!question]- CPM1F11. Three EVM Estimate at Completion ($\text{EAC}$) forms, plus $\text{ETC}$, $\text{VAC}$, and $\text{TCPI}$
> $$\text{EAC}_1 = \frac{\text{BAC}}{\text{CPI}} \text{ (typical)}, \quad \text{EAC}_2 = \text{AC} + (\text{BAC} - \text{EV}) \text{ (one-off)}, \quad \text{EAC}_3 = \text{AC} + \frac{\text{BAC} - \text{EV}}{\text{CPI}\cdot\text{SPI}}$$ $$\text{ETC} = \text{EAC} - \text{AC}, \quad \text{VAC} = \text{BAC} - \text{EAC}, \quad \text{TCPI}_{\text{BAC}} = \frac{\text{BAC} - \text{EV}}{\text{BAC} - \text{AC}}, \quad \text{TCPI}_{\text{EAC}} = \frac{\text{BAC} - \text{EV}}{\text{EAC} - \text{AC}}$$

> [!question]- CPM1F12. Expected Monetary Value ($\text{EMV}$) of a risk and total contingency reserve
> $$\text{EMV}_i = p_i \times \text{Impact}_i, \qquad \text{Contingency reserve} = \sum \text{EMV}_i$$ For independent risks, individual EMVs add directly to set the contingency reserve (PHP).


## Problems with fresh numbers

### CPM1P1

A manufacturing budget allows direct material of PHP 15 per unit for a planned 7000 units (static budget PHP 105000). The plant actually produces 8500 units and spends PHP 109500 on direct material. Use the cost-accounting sign convention (positive = unfavorable, negative = favorable).

> [!question]- Part 1. Find the static budget variance and the flexible budget at actual output (PHP).
> **Hint**
>
> $V_{\text{static}} = C_{\text{act}} - \text{Static}$; $\text{Flexible} = c_s Q_{\text{act}}$.
>
> **Work**
>
> $V_{\text{static}} = 109500 - 105000 = 4,500\text{ PHP}$; $\text{Flexible} = (15)(8500) = 127,500\text{ PHP}$.
>
> **Answer:** $V_static = 4,500$ PHP; $Flexible budget = 127,500$ PHP

> [!question]- Part 2. Split the static variance into the volume variance and the spending variance (PHP).
> **Hint**
>
> $V_{\text{volume}} = \text{Flexible} - \text{Static}$; $V_{\text{spending}} = C_{\text{act}} - \text{Flexible}$.
>
> **Work**
>
> $V_{\text{volume}} = 127,500 - 105000 = 22,500\text{ PHP}$; $V_{\text{spending}} = 109500 - 127,500 = -18,000\text{ PHP}$.
>
> **Answer:** $V_volume = 22,500$ PHP; $V_spending = -18,000$ PHP

### CPM1P2

The standard for one unit of a product is 2.5 kg of material at PHP 55 per kg. In a month the plant produces 14000 units, uses 35,600 kg of material, and pays PHP 52.50 per kg. Use the cost-accounting sign convention (positive = unfavorable, negative = favorable).

> [!question]- Part 1. Find the standard quantity allowed $Q_s$ (kg) for actual output.
> **Hint**
>
> $Q_s = q_u \times N_{\text{act}}$.
>
> **Work**
>
> $Q_s = (2.5)(14000) = 35,000\text{ kg}$.
>
> **Answer:** $Q_s = 35,000$ kg

> [!question]- Part 2. Find the material price variance, quantity variance, and total flexible-budget variance (PHP).
> **Hint**
>
> $V_{\text{price}} = (P_a - P_s)Q_a$; $V_{\text{qty}} = (Q_a - Q_s)P_s$.
>
> **Work**
>
> $V_{\text{price}} = (52.50 - 55)(35,600) = -89,000\text{ PHP}$; $V_{\text{qty}} = (35,600 - 35,000)(55) = 33,000\text{ PHP}$; Total $= -56,000\text{ PHP}$.
>
> **Answer:** $V_price = -89,000$ PHP; $V_qty = 33,000$ PHP; $V_total = -56,000$ PHP

### CPM1P3

A machined shaft diameter is sampled in subgroups of $n = 5$. The grand mean of the sample means is $\bar{\bar{X}} = 48.00$ mm and the average sample range is $\bar{R} = 1.4$ mm. For $n = 5$, use $A_2 = 0.577$.

> [!question]- Part 1. Find the upper control limit ($\text{UCL}$) and lower control limit ($\text{LCL}$) in mm.
> **Hint**
>
> $\text{UCL} = \bar{\bar{X}} + A_2\bar{R}$, $\text{LCL} = \bar{\bar{X}} - A_2\bar{R}$.
>
> **Work**
>
> $\text{UCL} = 48.00 + (0.577)(1.4) = 48.808\text{ mm}$; $\text{LCL} = 48.00 - (0.577)(1.4) = 47.192\text{ mm}$.
>
> **Answer:** $UCL = 48.808$ mm; $LCL = 47.192$ mm

### CPM1P4

A pump-station project has eight finish-to-start activities with durations (days): A = 4 (pred: none), B = 8 (pred: A), C = 2 (pred: A), D = 5 (pred: B), E = 3 (pred: C), F = 3 (pred: C), G = 2 (pred: D, E), and H = 6 (pred: F, G).

> [!question]- Part 1. Find the total project duration $T$ (days) along the critical path.
> **Hint**
>
> Run the forward pass: $\text{ES} = \max(\text{EF}_{\text{pred}})$ and $\text{EF} = \text{ES} + d$.
>
> **Work**
>
> Path A-B-D-G-H $= 4 + 8 + 5 + 2 + 6 = 25\text{ days}$ (longest path).
>
> **Answer:** $T = 25.00$ days

> [!question]- Part 2. Find the total float of C ($\text{TF}_C$), the free float of E ($\text{FF}_E$), and the total float of F ($\text{TF}_F$) in days.
> **Hint**
>
> $\text{TF} = \text{LS} - \text{ES}$; $\text{FF}_E = \text{ES}_G - \text{EF}_E$.
>
> **Work**
>
> $\text{LS}_E = 14$, $\text{LS}_F = 16$, so $\text{LF}_C = \min(14, 16) = 14$, $\text{LS}_C = 12$, $\text{TF}_C = 12 - 4 = 8\text{ d}$; $\text{FF}_E = 17 - 9 = 8\text{ d}$; $\text{TF}_F = 16 - 6 = 10\text{ d}$.
>
> **Answer:** $TF_C = 8.000$ days; $FF_E = 8.000$ days; $TF_F = 10.00$ days

### CPM1P5

The five activities on the critical path of a PERT network have three-time estimates $(a, m, b)$ in days: A = (1, 4, 5), B = (4, 5, 7), D = (5, 8, 11), G = (1, 3, 7), and H = (3, 5, 10). The client sets a target deadline of $D = 27$ days.

> [!question]- Part 1. Find the expected critical-path duration $T_E$ (days) and critical-path standard deviation $\sigma_T$ (days).
> **Hint**
>
> $t_e = (a + 4m + b)/6$, $\sigma^2 = ((b - a)/6)^2$, and $\sigma_T = \sqrt{\sum \sigma_i^2}$.
>
> **Work**
>
> $T_E = 3.67 + 5.17 + 8.00 + 3.33 + 5.50 = 25.67\text{ days}$; $\sigma_T^2 = 4.056$, so $\sigma_T = \sqrt{4.056} = 2.014\text{ days}$.
>
> **Answer:** $T_E = 25.67$ days; $sigma_T = 2.014$ days

> [!question]- Part 2. Find the standard normal $Z$-score for finishing by day 27, and the 95% confidence completion date $D_{95}$ (use $z_{0.95} = 1.645$).
> **Hint**
>
> $Z = (D - T_E)/\sigma_T$; $D_{95} = T_E + 1.645\sigma_T$.
>
> **Work**
>
> $Z = (27 - 25.67)/2.014 = 0.662$; $D_{95} = 25.67 + 1.645(2.014) = 28.98\text{ days}$.
>
> **Answer:** $Z = 0.6621$; $D_95 = 28.98$ days

### CPM1P6

A six-activity project has two paths: A-B-D-F and A-C-E-F. Normal durations (days) and normal direct costs (PHP thousand) are: A (4 d, 90), B (8 d, 200), C (4 d, 120), D (7 d, 320), E (3 d, 140), and F (4 d, 100). Activity A can be crashed to 2 days at a crash cost of 140, and activity D can be crashed to 4 days at a crash cost of 515. Activities B, E, and F each have cost slopes of 75 PHP thousand/day. Daily indirect cost is PHP 45 thousand/day.

> [!question]- Part 1. Find the cost slopes of A ($S_A$) and D ($S_D$) in PHP thousand/day.
> **Hint**
>
> $S_c = (C_{\text{crash}} - C_{\text{normal}})/(t_{\text{normal}} - t_{\text{crash}})$.
>
> **Work**
>
> $S_A = (140 - 90)/(4 - 2) = 25.0$; $S_D = (515 - 320)/(7 - 4) = 65.0\text{ PHP thousand/day}$.
>
> **Answer:** $S_A = 25.00$ PHP thousand/day; $S_D = 65.00$ PHP thousand/day

> [!question]- Part 2. Find the least-cost project duration $T_{\text{opt}}$ (days) and minimum total project cost $TC_{\text{opt}}$ (PHP thousand).
> **Hint**
>
> Crash only critical activities whose slope is strictly below daily indirect cost 45.
>
> **Work**
>
> Normal critical path A-B-D-F $= 23\text{ d}$, normal direct cost $= 970$. Only A has slope $25.0 < 45$, so crash A by 2 d to $T_{\text{opt}} = 21\text{ d}$. Direct $= 1,020$, indirect $= (45)(21)$, total $= 1,965\text{ PHP thousand}$.
>
> **Answer:** $T_opt = 21.00$ days; $TC_opt = 1,965$ PHP thousand

### CPM1P7

A project has a budget at completion $\text{BAC} = \text{PHP } 6,800$ thousand. At the status date, the schedule calls for 40% of the work to be complete, actual work complete is 47%, and actual cost spent is $\text{AC} = \text{PHP } 4,760$ thousand.

> [!question]- Part 1. Find the cost variance ($\text{CV}$) and schedule variance ($\text{SV}$) in PHP thousand.
> **Hint**
>
> $\text{PV} = \%_{\text{plan}}\text{BAC}$, $\text{EV} = \%_{\text{act}}\text{BAC}$, $\text{CV} = \text{EV} - \text{AC}$, $\text{SV} = \text{EV} - \text{PV}$.
>
> **Work**
>
> $\text{PV} = 2,720.0$, $\text{EV} = 3,196.0$; $\text{CV} = 3,196.0 - 4,760 = -1,564.0\text{ PHP thousand}$; $\text{SV} = 3,196.0 - 2,720.0 = 476.0\text{ PHP thousand}$.
>
> **Answer:** $CV = -1,564.0$ PHP thousand; $SV = 476.0$ PHP thousand

> [!question]- Part 2. Find $\text{CPI}$ and $\text{SPI}$.
> **Hint**
>
> $\text{CPI} = \text{EV}/\text{AC}$, $\text{SPI} = \text{EV}/\text{PV}$.
>
> **Work**
>
> $\text{CPI} = 3,196.0/4,760 = 0.671$; $\text{SPI} = 3,196.0/2,720.0 = 1.175$.
>
> **Answer:** $CPI = 0.6714$; $SPI = 1.175$

> [!question]- Part 3. Assuming current cost performance continues, find $\text{EAC}$ (PHP thousand), $\text{VAC}$ (PHP thousand), and $\text{TCPI}$ to finish on $\text{BAC}$.
> **Hint**
>
> $\text{EAC} = \text{BAC}/\text{CPI}$, $\text{VAC} = \text{BAC} - \text{EAC}$, $\text{TCPI} = (\text{BAC} - \text{EV})/(\text{BAC} - \text{AC})$.
>
> **Work**
>
> $\text{EAC} = 6,800/0.6714 = 10,127.7$; $\text{VAC} = 6,800 - 10,127.7 = -3,327.7$; $\text{TCPI} = (6,800 - 3,196.0)/(6,800 - 4,760) = 1.767$.
>
> **Answer:** $EAC = 10,127.7$ PHP thousand; $VAC = -3,327.7$ PHP thousand; $TCPI = 1.767$

### CPM1P8

Three independent threats appear on a project risk register: late turbine delivery (probability 45%, cost impact PHP 350 thousand), poor soil conditions (probability 35%, impact PHP 600 thousand), and permit delay (probability 10%, impact PHP 350 thousand).

> [!question]- Part 1. Find the Expected Monetary Value ($\text{EMV}$) of each threat in PHP thousand.
> **Hint**
>
> $\text{EMV}_i = p_i \times \text{Impact}_i$.
>
> **Work**
>
> $\text{EMV}_1 = (45/100)(350) = 157.5$; $\text{EMV}_2 = (35/100)(600) = 210.0$; $\text{EMV}_3 = (10/100)(350) = 35.0\text{ PHP thousand}$.
>
> **Answer:** $EMV_1 = 157.5$ PHP thousand; $EMV_2 = 210.0$ PHP thousand; $EMV_3 = 35.00$ PHP thousand

> [!question]- Part 2. Find the total contingency reserve required (PHP thousand).
> **Hint**
>
> Sum the EMVs of all independent risks.
>
> **Work**
>
> $\text{Contingency} = 157.5 + 210.0 + 35.0 = 402.5\text{ PHP thousand}$.
>
> **Answer:** $Contingency reserve = 402.5$ PHP thousand


## Terms

> [!question]- CPM1T1. Controlling (definition and four steps)
> Monitoring actual performance, comparing it with the plan, and correcting significant deviations. The four steps are: (1) set standards, (2) measure actual performance, (3) compare actual with standard, and (4) take corrective action.

> [!question]- CPM1T2. Management by exception
> A control principle in which managers intervene only when deviations exceed the allowed range of variation, keeping attention on significant exceptions.

> [!question]- CPM1T3. Feedforward, concurrent, and feedback control
> Feedforward (preventive) acts before work begins on inputs; concurrent (screening/real-time) acts during work via direct supervision or in-process checks; feedback (post-action) acts after work finishes on outputs.

> [!question]- CPM1T4. Balanced Scorecard (Kaplan and Norton) and its four perspectives in board order
> A performance system combining financial and non-financial KPIs across four perspectives: financial (lagging), customer, internal business process, and learning and growth (the last three are leading drivers).

> [!question]- CPM1T5. Static budget, flexible budget, and zero-based budget
> A static budget fixes costs for one planned output level; a flexible budget restates budgeted costs at the actual output level reached; a zero-based budget requires every item to be justified from zero each period rather than rolled forward.

> [!question]- CPM1T6. Project vs. operation, and the triple constraint
> A project is a temporary endeavor creating a unique product, service, or result; an operation is ongoing and repetitive. The triple constraint is scope, time, and cost (with quality shaped by balancing them).

> [!question]- CPM1T7. PMBOK (6th ed.) five process groups and project charter
> The five process groups are initiating, planning, executing, monitoring and controlling, and closing. The project charter is the initiating document that formally authorizes the project and names the project manager.

> [!question]- CPM1T8. Work Breakdown Structure (WBS), work package, and the 100% rule
> A WBS is a deliverable-oriented hierarchy decomposing total project scope down to the work package (the lowest managed level for cost and duration). The 100% rule requires child elements to account for 100% of the parent's scope and no more.

> [!question]- CPM1T9. Gantt chart, milestone, and dummy activity
> A Gantt chart is a horizontal bar chart of activity durations and progress over time; a milestone is a zero-duration event drawn as a diamond; a dummy activity is a zero-duration, zero-cost dashed arrow in an AOA network carrying a pure dependency.

> [!question]- CPM1T10. Crashing vs. fast tracking, and resource smoothing vs. resource leveling
> Crashing adds resources to critical tasks to shorten duration (raises direct cost), while fast tracking overlaps sequential tasks (raises risk). Resource smoothing shifts non-critical tasks inside float (end date fixed), while PMBOK resource leveling enforces a resource limit even if the end date extends.

> [!question]- CPM1T11. Contingency reserve, management reserve, and the four threat responses
> Contingency reserve covers identified risks ('known unknowns') inside the cost baseline; management reserve covers unforeseen work ('unknown unknowns') outside the baseline. The four threat responses are avoid, transfer (e.g., insurance), mitigate, and accept.


## Theory check

> [!question]- CPM1C1. Why are planning and controlling called twin functions, and what are the two possible corrective actions when a variance exceeds the allowed range?
> Control cannot work without planning because plans supply the standards against which actual performance is compared. When a deviation exceeds the allowed range, a manager either corrects performance (fix the process, add resources, retrain) or revises the standard if it was unrealistic.

> [!question]- CPM1C2. Why is a static budget misleading for judging cost control when actual production exceeds planned production?
> A static budget mixes volume effects (producing more units naturally requires more variable material) with true spending efficiency. Restating the budget at actual output (a flexible budget) isolates the true spending variance that requires corrective action.

> [!question]- CPM1C3. How do cost variance sign conventions differ between cost accounting and Earned Value Management (EVM)?
> In cost accounting, variance is actual minus standard, so a positive cost variance is unfavorable (overspend). In EVM, $\text{CV} = \text{EV} - \text{AC}$ and $\text{SV} = \text{EV} - \text{PV}$, so a negative variance is unfavorable (over budget or behind schedule).

> [!question]- CPM1C4. On a statistical control chart, what is the difference between points inside the control limits and a point outside the limits?
> Variation inside the three-sigma control limits is common-cause (inherent random) variation and should not be chased. A point outside the limits (or a systematic run) signals an assignable cause that requires investigation and correction.

> [!question]- CPM1C5. How do stakeholder ability to influence scope and the cost of making changes evolve across a project life cycle?
> Stakeholder ability to influence scope and cost is highest at the start of the project and drops steadily as work progresses, while the cost of changes and correcting errors rises sharply. That is why planning effort is front-loaded.

> [!question]- CPM1C6. How do the WBS, schedule, and OBS divide project questions, and what limitation of a Gantt chart does a network diagram solve?
> The WBS defines what is delivered, the schedule defines when, and the OBS defines who is responsible. A Gantt chart shows durations and progress clearly but shows dependencies poorly and does not identify which task delays will slip the project end date; a network diagram supplies precedence, floats, and the critical path.

> [!question]- CPM1C7. Why does total float belong to a path rather than an activity alone, and how does free float differ from total float?
> Delaying an activity within its total float can push back the earliest start of its successors and consume the float of the whole path. Free float is the delay an activity can absorb without delaying the earliest start of any successor, so $\text{FF} \le \text{TF}$ always.

> [!question]- CPM1C8. Why does PERT's single-critical-path calculation give an optimistic completion probability (merge-event bias)?
> A project finishes only when the latest path finishes, so a near-critical path with a large variance can overtake the nominal critical path. Computing probability from the critical path alone ignores the risk that parallel paths finish late.

> [!question]- CPM1C9. In EVM, why does schedule variance ($\text{SV}$) always return to zero at 100% completion even for a late project, and how must project-level CPI and SPI be calculated from work packages?
> At 100% completion, both $\text{EV}$ and $\text{PV}$ equal $\text{BAC}$, forcing $\text{SV} = \text{EV} - \text{PV} = 0$ regardless of lateness. Project-level $\text{CPI}$ and $\text{SPI}$ must be computed from the summed work-package money ($\sum\text{EV}/\sum\text{AC}$ and $\sum\text{EV}/\sum\text{PV}$), never by averaging individual package indices.
