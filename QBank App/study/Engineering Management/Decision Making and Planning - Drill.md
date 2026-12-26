---
type: drill-set
generated: drill_to_md
drill: emgmt-decision-making-and-planning
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Decision Making and Planning"
companion: "[[Decision Making and Planning - Reviewer]]"
tags:
  - drill
---
# Decision Making and Planning - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Decision Making and Planning - Reviewer]].

## Formulas from memory

> [!question]- DMPF1. Weighted decision matrix total score $S_j$ for alternative $j$
> $$S_j = \sum_i w_i r_{ij}, \quad \sum_i w_i = 1$$ where $w_i$ is the criterion weight and $r_{ij}$ is the rating of alternative $j$ on criterion $i$.

> [!question]- DMPF2. Hurwicz criterion value $H_j$ with coefficient of optimism $\alpha$
> $$H_j = \alpha(\text{best})_j + (1 - \alpha)(\text{worst})_j, \quad 0 \le \alpha \le 1$$ with $\alpha = 1$ giving maximax and $\alpha = 0$ giving maximin.

> [!question]- DMPF3. Regret (opportunity loss) $r_{ij}$ for a profit payoff table and the minimax regret rule
> $$r_{ij} = \max_k a_{kj} - a_{ij}$$ Built column by column; minimax regret selects $\min_j(\max_i r_{ij})$. For a cost table, $r_{ij} = a_{ij} - \min_k a_{kj}$.

> [!question]- DMPF4. Expected value ($EV_j$), expected value with perfect information ($EV_{\text{PI}}$), and $EVPI$
> $$EV_j = \sum_i p_i a_{ij}, \quad EV_{\text{PI}} = \sum_i p_i \left(\max_j a_{ij}\right), \quad EVPI = EV_{\text{PI}} - \max_j EV_j$$ $EVPI$ also equals the minimum expected opportunity loss (EOL).

> [!question]- DMPF5. M/M/1 queue utilization $\rho$ and probability that the system is empty $P_0$
> $$\rho = \frac{\lambda}{\mu} < 1, \quad P_0 = 1 - \rho$$ where $\lambda$ is the mean arrival rate and $\mu$ is the mean service rate in the same time unit.

> [!question]- DMPF6. M/M/1 probability of exactly $n$ customers ($P_n$) and more than $k$ customers ($P(n > k)$)
> $$P_n = (1 - \rho)\rho^n, \quad P(n > k) = \rho^{k+1}$$ valid for steady state ($\rho < 1$).

> [!question]- DMPF7. M/M/1 average number of customers in the system ($L$) and in the queue ($L_q$)
> $$L = \frac{\rho}{1 - \rho} = \frac{\lambda}{\mu - \lambda}, \quad L_q = \frac{\rho^2}{1 - \rho} = \rho L = \frac{\lambda^2}{\mu(\mu - \lambda)}$$ Note that $L - L_q = \rho$.

> [!question]- DMPF8. M/M/1 average time in the system ($W$), average waiting time in the queue ($W_q$), and Little's law
> $$W = \frac{1}{\mu - \lambda} = \frac{L}{\lambda}, \quad W_q = \frac{\lambda}{\mu(\mu - \lambda)} = \frac{L_q}{\lambda}$$ Little's law: $L = \lambda W$ and $L_q = \lambda W_q$, with $W - W_q = 1/\mu$.

> [!question]- DMPF9. Simple moving average (SMA) and weighted moving average (WMA) next-period forecasts
> $$F_{t+1} = \frac{1}{N}\sum_{k=0}^{N-1} D_{t-k} \quad (\text{SMA}), \qquad F_{t+1} = \sum_{k=0}^{N-1} w_k D_{t-k}, \; \sum w_k = 1 \quad (\text{WMA})$$

> [!question]- DMPF10. Exponential smoothing forecast $F_{t+1}$ and equivalent $\alpha$ for an $N$-period moving average
> $$F_{t+1} = \alpha D_t + (1 - \alpha)F_t = F_t + \alpha(D_t - F_t), \qquad \alpha \approx \frac{2}{N + 1}$$ with $0 < \alpha \le 1$ and age-$k$ weight $\alpha(1 - \alpha)^k$.

> [!question]- DMPF11. Forecast error $e_t$, MAD, MSE, MAPE, and tracking signal
> $$e_t = D_t - F_t, \quad \text{MAD} = \frac{\sum |e_t|}{n}, \quad \text{MSE} = \frac{\sum e_t^2}{n}, \quad \text{MAPE} = \frac{100}{n}\sum \frac{|e_t|}{D_t}, \quad \text{TS} = \frac{\sum e_t}{\text{MAD}}$$

> [!question]- DMPF12. Least-squares linear trend projection $Y_t = a + b t$ for $t = 1, \dots, n$
> $$b = \frac{n\sum tD - (\sum t)(\sum D)}{n\sum t^2 - (\sum t)^2}, \qquad a = \bar{D} - b\bar{t} = \frac{\sum D - b\sum t}{n}$$


## Problems with fresh numbers

### DMPP1

A plant engineer evaluates a pump seal supplier on four criteria (1 to 10 scale): Cost (weight 0.35, rating 8), Reliability (weight 0.30, rating 9), Delivery (weight 0.15, rating 5), and After-Sales Service (weight 0.20, rating 4).

> [!question]- Part 1. Find the supplier's total weighted score $S$.
> **Hint**
>
> $S = \sum w_i r_i$
>
> **Work**
>
> $S = (0.35)(8) + (0.30)(9) + (0.15)(5) + (0.20)(4) = 7.05$
>
> **Answer:** $S = 7.050$ pts

> [!question]- Part 2. If Reliability weight increases by 0.15 (to 0.45) while Cost weight decreases by 0.15 (to 0.20), find the revised weighted score $S_{\text{new}}$.
> **Hint**
>
> Recompute the weighted sum with the updated Cost and Reliability weights.
>
> **Work**
>
> $S_{\text{new}} = (0.20)(8) + (0.45)(9) + (0.15)(5) + (0.20)(4) = 7.20$
>
> **Answer:** $S_new = 7.200$ pts

### DMPP2

A proposed plant expansion has three possible annual profits (in PHP million) depending on market demand: Strong demand $190$, Moderate demand $120$, and Weak demand $-40$. No probabilities are known.

> [!question]- Part 1. Find the Hurwicz value $H$ (in PHP million) using a coefficient of optimism $\alpha = 0.7$.
> **Hint**
>
> $H = \alpha(\text{best}) + (1 - \alpha)(\text{worst})$
>
> **Work**
>
> $H = (0.7)(190) + (1 - 0.7)(-40) = 121.00\text{ PHP million}$
>
> **Answer:** $H = 121.00$ PHP M

> [!question]- Part 2. Find the Laplace (equal-likelihood) average payoff $L$ in PHP million.
> **Hint**
>
> $L = (a_1 + a_2 + a_3)/3$
>
> **Work**
>
> $L = (190 + 120 + (-40))/3 = 90.00\text{ PHP million}$
>
> **Answer:** $L = 90.00$ PHP M

### DMPP3

A company evaluates three plant sizes with annual profits (PHP million) under Strong ($p = 0.40$), Moderate ($p = 0.45$), and Weak ($p = 0.15$) demand: Large (200, 70, -70); Medium (130, 120, -15); Small (90, 50, 20).

> [!question]- Part 1. Find the best expected value $\max EV$ among the three alternatives (in PHP million).
> **Hint**
>
> Compute $EV_j = \sum p_i a_{ij}$ for each plant size and take the largest.
>
> **Work**
>
> $EV_L = 101.00$, $EV_M = 103.75$, $EV_S = 61.50$; best $EV = 103.75\text{ PHP million}$.
>
> **Answer:** $Best EV = 103.75$ PHP M

> [!question]- Part 2. Find the Expected Value of Perfect Information ($EVPI$) in PHP million.
> **Hint**
>
> $EV_{\text{PI}} = \sum p_i (\text{column max})$, then $EVPI = EV_{\text{PI}} - \text{best } EV$.
>
> **Work**
>
> $EV_{\text{PI}} = (0.40)(200) + (0.45)(120) + (0.15)(20) = 137.00$; $EVPI = 137.00 - 103.75 = 33.25\text{ PHP million}$.
>
> **Answer:** $EVPI = 33.25$ PHP M

### DMPP4

A machine shop makes Model 1 ($x_1$, profit PHP 36/unit) and Model 2 ($x_2$, profit PHP 30/unit). Machining requires $2x_1 + x_2 \le 105$ hours, assembly requires $x_1 + x_2 \le 80$ hours, and $x_1, x_2 \ge 0$.

> [!question]- Part 1. Find the maximum weekly profit $Z_{\max}$ (in PHP) at the optimal corner point.
> **Hint**
>
> Solve $2x_1 + x_2 = B_1$ and $x_1 + x_2 = B_2$ simultaneously, then compute $Z = c_1 x_1 + c_2 x_2$.
>
> **Work**
>
> Subtracting gives $x_1 = 105 - 80 = 25$ and $x_2 = 80 - 25 = 55$; $Z_{\max} = (36)(25) + (30)(55) = \text{PHP }2,550$.
>
> **Answer:** $Z_max = 2,550$ PHP

> [!question]- Part 2. Find the shadow price of one extra machining hour ($y_1$) and one extra assembly hour ($y_2$) in PHP/h.
> **Hint**
>
> Solve $2y_1 + y_2 = c_1$ and $y_1 + y_2 = c_2$.
>
> **Work**
>
> $y_1 = c_1 - c_2 = 36 - 30 = 6\text{ PHP/h}$; $y_2 = c_2 - y_1 = 24\text{ PHP/h}$.
>
> **Answer:** $y_1 = 6.000$ PHP/h; $y_2 = 24.00$ PHP/h

### DMPP5

Mechanics arrive at a single-attendant tool crib at an average rate of $\lambda = 6$ per hour (Poisson) and are served at an average rate of $\mu = 12$ per hour (exponential, M/M/1 queue).

> [!question]- Part 1. Find the attendant utilization $\rho$ and the average number of mechanics waiting in the queue $L_q$.
> **Hint**
>
> $\rho = \lambda/\mu$ and $L_q = \rho^2/(1 - \rho)$.
>
> **Work**
>
> $\rho = 6/12 = 0.500$; $L_q = (0.500)^2/(1 - 0.500) = 0.50$ mechanics.
>
> **Answer:** $rho = 0.5000$; $L_q = 0.5000$ mechanics

> [!question]- Part 2. Find the average waiting time in the queue $W_q$ (in minutes) and the probability of more than 3 mechanics in the crib $P(n > 3)$.
> **Hint**
>
> $W_q = 60\lambda/[\mu(\mu - \lambda)]$ in minutes, and $P(n > 3) = \rho^4$.
>
> **Work**
>
> $W_q = 60(6)/[12(12 - 6)] = 5.00\text{ min}$; $P(n > 3) = (0.500)^4 = 0.0625$.
>
> **Answer:** $W_q = 5.000$ min; $P(n>3) = 0.06250$

### DMPP6

Jobs arrive at a single-server inspection station at an average of $\lambda = 15$ per hour (Poisson, M/M/1). Management requires the average total time in the system $W$ not to exceed 10 minutes.

> [!question]- Part 1. Find the minimum required service rate $\mu$ in jobs per hour.
> **Hint**
>
> Convert $W$ to hours ($W = W_{\min}/60$) and solve $W = 1/(\mu - \lambda)$ for $\mu$.
>
> **Work**
>
> $W = 10/60 = 0.167\text{ h}$; $\mu = \lambda + 1/W = 15 + 60/10 = 21.00\text{ jobs/h}$.
>
> **Answer:** $mu = 21.00$ jobs/h

> [!question]- Part 2. At this required service rate $\mu$, find the resulting average waiting time in the queue $W_q$ in minutes.
> **Hint**
>
> $W_q = 60\lambda/[\mu(\mu - \lambda)]$ or $W_q = W - 60/\mu$ (in minutes).
>
> **Work**
>
> $W_q = 60(15)/[(21.00)(21.00 - 15)] = 7.14\text{ min}$.
>
> **Answer:** $W_q = 7.143$ min

### DMPP7

Monthly demand for a machined valve over the last three periods was $D_8 = 170$, $D_9 = 175$, and $D_{10} = 171$ units. The previous exponential smoothing forecast for period 10 was $F_{10} = 163.50$ units.

> [!question]- Part 1. Forecast period 11 using (a) a 3-period simple moving average ($F_{\text{SMA}}$) and (b) a 3-period weighted moving average ($F_{\text{WMA}}$) with weights 0.5 (latest), 0.3, and 0.2.
> **Hint**
>
> $F_{\text{SMA}} = (D_8 + D_9 + D_{10})/3$; $F_{\text{WMA}} = 0.5 D_{10} + 0.3 D_9 + 0.2 D_8$.
>
> **Work**
>
> $F_{\text{SMA}} = (170 + 175 + 171)/3 = 172.00$; $F_{\text{WMA}} = 0.5(171) + 0.3(175) + 0.2(170) = 172.00$.
>
> **Answer:** $F_SMA = 172.00$ units; $F_WMA = 172.00$ units

> [!question]- Part 2. Forecast period 11 by exponential smoothing ($F_{\text{ES}}$) using $\alpha = 0.6$.
> **Hint**
>
> $F_{11} = \alpha D_{10} + (1 - \alpha) F_{10}$
>
> **Work**
>
> $F_{11} = (0.6)(171) + (1 - 0.6)(163.50) = 168.00\text{ units}$.
>
> **Answer:** $F_ES = 168.00$ units


## Terms

> [!question]- DMPT1. Programmed decision vs. non-programmed decision
> A programmed decision is repetitive and well-structured, handled by a routine rule, procedure, or policy. A non-programmed decision is unique, ill-structured, and requires a custom-made solution and judgment.

> [!question]- DMPT2. Bounded rationality and satisficing
> Bounded rationality (Herbert Simon) is decision making that is rational but limited by time, information, and cognitive capacity. A boundedly rational manager satisfices by accepting the first alternative that is good enough instead of optimizing.

> [!question]- DMPT3. Escalation of commitment
> Continuing to commit resources to a failing decision despite evidence that it is wrong, driven by the decision maker's attachment to the original choice.

> [!question]- DMPT4. Groupthink
> A group dynamic in which the desire for consensus and harmony overrides realistic appraisal of alternatives. Countermeasures include a devil's advocate, outside experts, and anonymous input.

> [!question]- DMPT5. Brainstorming, Nominal Group Technique (NGT), and Delphi technique
> Brainstorming generates ideas face to face with criticism banned (no decision made). NGT restricts discussion: members write silently, list round-robin, clarify, then privately rank or vote. Delphi uses anonymous rounds of questionnaires among experts who never meet until opinions converge.

> [!question]- DMPT6. Binding constraint, slack, surplus, and shadow price (in LP)
> A binding constraint is met as an equality at the optimum (zero unused capacity). Slack is the unused portion of a $\le$ resource; surplus is the excess above a $\ge$ requirement. Shadow price is the change in optimal $Z$ per unit increase in a binding resource's right-hand side (zero for non-binding constraints).

> [!question]- DMPT7. Kendall notation M/M/1
> Arrival process / service-time distribution / number of servers. M stands for Markovian (memoryless): Poisson arrivals, exponential service times, 1 server, infinite queue capacity, and first-come first-served (FCFS) discipline.

> [!question]- DMPT8. Single-use plans vs. standing plans
> Single-use plans are created for a one-time occasion (programs, projects, budgets) and match non-programmed decisions. Standing plans are used repeatedly (policies, procedures, rules) and match programmed decisions.

> [!question]- DMPT9. Vision, mission, and goals (objectives)
> Vision is the desired long-term future (what the organization wants to become). Mission is the organization's purpose (why it exists and what business it is in). Goals (objectives) are measurable desired outcomes that form the foundation of planning.

> [!question]- DMPT10. Management by Objectives (MBO) and SMART goals
> MBO (Peter Drucker) sets specific performance goals jointly between managers and employees, with periodic review and reward by results. SMART stands for Specific, Measurable, Achievable (or Assignable), Realistic (or Relevant), and Time-bound.


## Theory check

> [!question]- DMPC1. What are the first and last steps of the 7-step rational decision process, and what are Herbert Simon's four phases?
> The first step is to identify (define) the problem (cause, not just symptom) and the last step is to evaluate the decision's effectiveness after implementation. Simon's four phases are intelligence, design, choice, and review.

> [!question]- DMPC2. How do decisions under certainty, risk, and uncertainty differ, and which quantitative methods apply to each?
> Under certainty, outcomes are known (use direct comparison or optimization like LP). Under risk, outcomes are uncertain but probabilities are known (use expected value, decision trees, EVPI). Under uncertainty, probabilities are unknown (use maximax, maximin, Hurwicz, minimax regret, or Laplace).

> [!question]- DMPC3. How do the decision rules under uncertainty change when the payoff table lists costs instead of profits?
> Every rule reverses direction because smaller is better: the optimist uses minimin (lowest cost), the pessimist uses minimax (smallest of the largest costs), Hurwicz multiplies $\alpha$ by the lowest cost, and regret subtracts the column minimum from each cell.

> [!question]- DMPC4. Why does the optimum of a linear program always occur at a corner point, and what happens if the iso-profit line is parallel to a binding edge?
> Because both the objective and constraints are linear, sliding the iso-profit line outward touches the feasible polygon last at an extreme point (corner). If it is parallel to a binding edge, every point along that edge gives the same optimal $Z$ (alternate optima).

> [!question]- DMPC5. Why must $\rho = \lambda/\mu < 1$ in an M/M/1 queue, and why does a small rise in $\lambda$ near $\rho = 0.8$ to $0.9$ sharply increase waiting time?
> At $\rho \ge 1$, arrivals equal or exceed service capacity so the queue grows without bound and no steady state exists. Because $W = 1/(\mu - \lambda)$ and $L = \rho/(1 - \rho)$ depend on the shrinking gap $(1 - \rho)$, moving from $\rho = 0.8$ to $0.9$ doubles $W$.

> [!question]- DMPC6. How do strategic, tactical, and operational plans differ by management level, horizon, and scope?
> Strategic plans are made by top management for the long term (about 3 to 5+ years) covering the whole organization. Tactical plans are made by middle management for the intermediate term (about 1 to 3 years) for departments. Operational plans are made by first-line supervisors for the short term (up to 1 year) covering daily schedules and procedures.

> [!question]- DMPC7. How does SWOT analysis differ from Porter's Five Forces, and what are Porter's three generic strategies?
> SWOT analyzes a specific firm (internal Strengths and Weaknesses; external Opportunities and Threats), whereas Porter's Five Forces analyzes industry attractiveness (new entrants, suppliers, buyers, substitutes, and rivalry) and feeds SWOT's external factors. Porter's three generic strategies are cost leadership, differentiation, and focus.

> [!question]- DMPC8. Why do simple moving averages and exponential smoothing lag a rising trend, and how does the choice of $\alpha$ trade off responsiveness against smoothness?
> Both methods average past values only, so they cannot extrapolate growth and persistently under-forecast a rising series (an $N$-period SMA lags a steady trend by $(N - 1)/2$ periods). A large $\alpha$ responds quickly to real shifts but follows random noise; a small $\alpha$ smooths noise but reacts slowly.
