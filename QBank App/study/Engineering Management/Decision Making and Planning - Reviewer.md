---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-decision-making-and-planning
board-subject: MESL
tags:
  - engineering-management
  - reviewer
---

# Decision Making and Planning - Reviewer

> [!abstract] What this lesson asks for
> - Name the seven rational decision steps, Simon's phases, programmed vs non-programmed decisions, bounded rationality, satisficing, and the three group techniques.
> - Score alternatives in a weighted decision matrix.
> - Solve payoff tables under uncertainty (maximax, maximin, Hurwicz, minimax regret, Laplace) and risk (EV, EVPI, EOL), including cost tables.
> - Formulate and solve two-variable linear programs graphically, find binding constraints, slack, and shadow prices.
> - Compute M/M/1 queue measures ($\rho, P_0, L, L_q, W, W_q, P(n>k)$) and target service rates.
> - Distinguish planning levels, vision/mission/goals, MBO, SMART, SWOT/TOWS, and Porter's Five Forces.
> - Forecast by SMA, WMA, exponential smoothing, and least-squares trend projection; check MAD and MSE.

Full treatment, derivations and every worked step: [[Decision Making and Planning]].

## 1. Terms

- **Seven rational decision steps:** identify the problem (gap between existing and desired state, not the symptom), identify criteria, allocate weights, develop alternatives (including "do nothing"), analyze alternatives, select the best, implement and evaluate.
- **Simon's four phases:** intelligence (find problem), design (generate alternatives), choice (select one), review.
- **Programmed vs non-programmed (Simon):** programmed decisions are routine and structured, handled by a policy, rule, or procedure (lower/middle managers). Non-programmed are novel, ill-structured, and need judgment (top managers).
- **Procedure, rule, policy:** procedure = sequential steps; rule = fixed action, no discretion; policy = boundary guideline leaving some discretion.
- **Bounded rationality and satisficing (Simon):** limited by time, information, and memory, managers accept the first good-enough option (satisfice) instead of optimizing.
- **Escalation of commitment:** continuing to fund a failing choice because the manager made the original decision.
- **Groupthink:** desire for agreement overrides realistic appraisal. Cured by devil's advocate, outside experts, anonymous input, or splitting the group.
- **Group techniques:** brainstorming (face to face, spoken, no criticism, ideas only; Osborn); nominal group (face to face, silent writing, round-robin list, private vote; Delbecq and Van de Ven); Delphi (no meeting, anonymous questionnaires in rounds until convergence; RAND, 1950s).
- **Decision conditions:** certainty (outcomes known; LP), risk (probabilities known; EV, EVPI), uncertainty (no probabilities; five criteria below).
- **Payoff table:** rows are controlled alternatives; columns are uncontrolled states of nature. Drop dominated rows first.
- **Simulation:** computer model with random inputs for systems too complex for formulas (Monte Carlo, discrete-event). Evaluates alternatives; does not optimize.
- **Planning levels:** strategic (top, 3 to 5+ yr, whole firm), tactical (middle, 1 to 3 yr, department), operational (supervisors, up to 1 yr, daily work).
- **Single-use vs standing plans:** single-use (programs, projects, budgets) for one-off decisions; standing (policies, procedures, rules) for recurring ones. Contingency plans handle failed assumptions.
- **Vision, mission, goals:** vision = desired future (broad, no numbers); mission = purpose ("what business are we in?"); goals = measurable targets. Stated goals are official; real goals show in actions.
- **MBO (Drucker, 1954):** measurable goals set jointly by manager and employee, explicit period, feedback, reward by results.
- **SMART (Doran, 1981):** Specific, Measurable, Achievable (or assignable), Realistic (or relevant), Time-bound.
- **SWOT and TOWS:** internal Strengths and Weaknesses; external Opportunities and Threats. TOWS: SO (growth), ST (defend), WO (improve), WT (retrench).
- **Porter's Five Forces (1979):** industry attractiveness from new entrants, supplier power, buyer power, substitutes, and rivalry. Generic strategies: cost leadership, differentiation, focus.
- **Forecasting families:** qualitative (Delphi, executive opinion, sales force composite, consumer survey, historical analogy); time series (naive, SMA, WMA, ES, trend projection); causal (regression).

![[16.2-01-decision-process.png|420]]
*Fig. 1. Seven rational decision steps mapped to Simon's four phases. Pack Fig. 1.*

![[16.2-13-porter-five-forces.png|420]]
*Fig. 2. Porter's Five Forces acting on rivalry among existing competitors. Pack Fig. 13.*

## 2. Formulas

**Weighted decision matrix** ($\sum w_i=1$): $S_j=\sum_i w_i r_{ij}$.

**Payoff criteria** (profit table; reverse max/min for cost):

- Maximax (optimist): $\max_j(\max_i a_{ij})$
- Maximin (Wald, pessimist): $\max_j(\min_i a_{ij})$
- Hurwicz ($0\le\alpha\le1$, optimism): $H_j=\alpha(\text{best})_j+(1-\alpha)(\text{worst})_j$
- Minimax regret (Savage): $r_{ij}=\max_k a_{kj}-a_{ij}$; choose $\min_j(\max_i r_{ij})$
- Laplace (equal likelihood): $L_j=\frac{1}{n}\sum_i a_{ij}$

**Risk** ($\sum p_i=1$):

$$EV_j=\sum_i p_i a_{ij}\qquad EV_{\text{PI}}=\sum_i p_i(\max_j a_{ij})\qquad EVPI=EV_{\text{PI}}-\max_j EV_j=\min_j \text{EOL}_j$$

![[16.2-04-payoff-table.png|420]]
*Fig. 3. Payoff table with row results (Hurwicz $\alpha=0.6$, EV at $p=0.3,0.5,0.2$). Pack Fig. 4.*

**Linear programming** (graphical, optimum at a corner point):

$$\max/\min Z=c_1x_1+c_2x_2\quad\text{s.t. }a_{i1}x_1+a_{i2}x_2\le\text{ or }\ge b_i,;x_1,x_2\ge0$$

Shadow price = $\Delta Z$ per unit increase in RHS of a binding constraint (0 if non-binding).

![[16.2-07-lp-feasible-region.png|420]]
*Fig. 4. LP feasible region with iso-profit line $Z=2{,}600$ at corner D. Pack Fig. 7.*

**M/M/1 queue** ($\lambda,\mu$ in same time unit, $\rho=\lambda/\mu<1$):

$$\rho=\frac{\lambda}{\mu}\qquad P_0=1-\rho\qquad P_n=(1-\rho)\rho^n\qquad P(n>k)=\rho^{k+1}$$

$$L=\frac{\rho}{1-\rho}=\frac{\lambda}{\mu-\lambda}\qquad L_q=\frac{\rho^2}{1-\rho}=\rho L\qquad W=\frac{1}{\mu-\lambda}=\frac{L}{\lambda}\qquad W_q=\frac{\lambda}{\mu(\mu-\lambda)}=\frac{L_q}{\lambda}$$

Little's law: $L=\lambda W$, $L_q=\lambda W_q$. Also $L-L_q=\rho$, $W-W_q=1/\mu$.

![[16.2-09-mm1-curves.png|420]]
*Fig. 5. M/M/1 averages vs $\rho$, steep above $\rho\approx0.7$. Pack Fig. 9.*

**Forecasting** ($e_t=D_t-F_t$):

$$F_{t+1,\text{SMA}}=\frac{1}{N}\sum_{k=0}^{N-1}D_{t-k}\qquad F_{t+1,\text{WMA}}=\sum_{k=0}^{N-1}w_k D_{t-k}\quad\left(\sum w_k=1\right)$$

$$F_{t+1,\text{ES}}=\alpha D_t+(1-\alpha)F_t\qquad \alpha_{\text{eq}}=\frac{2}{N+1}$$

$$Y_t=a+bt\qquad b=\frac{n\sum tD-\sum t\sum D}{n\sum t^2-(\sum t)^2}\qquad a=\bar{D}-b\bar{t}$$

$$\text{MAD}=\frac{\sum|e_t|}{n}\qquad \text{MSE}=\frac{\sum e_t^2}{n}\qquad \text{MAPE}=\frac{100}{n}\sum\frac{|e_t|}{D_t}\qquad \text{bias}=\sum e_t$$

![[16.2-14-forecast-comparison.png|420]]
*Fig. 6. Three-period SMA and ES ($\alpha=0.3,0.6$) lagging a rising series. Pack Fig. 15.*

## 3. Worked answers

**WE 1. Weighted matrix** ($w=0.40,0.30,0.20,0.10$). $S_A=0.40(7)+0.30(8)+0.20(6)+0.10(9)=7.3$ $S_B=0.40(9)+0.30(6)+0.20(8)+0.10(5)=7.5$ $S_C=0.40(6)+0.30(9)+0.20(7)+0.10(7)=7.2$ $\boxed{\text{Supplier B (7.5)}}$

**WE 2 & 3. Profit table (PHP million).** Large [200, 90, -80]; Medium [140, 100, -10]; Small [70, 60, 30]; $p=[0.3,0.5,0.2]$, $\alpha=0.6$. Maximax: $\max(200,140,70)=200\Rightarrow\boxed{\text{Large}}$. Maximin: $\max(-80,-10,30)=30\Rightarrow\boxed{\text{Small}}$. Hurwicz (0.6): $H_L=0.6(200)+0.4(-80)=88.0$, $H_M=80.0$, $H_S=54.0\Rightarrow\boxed{\text{Large (88.0)}}$. Minimax regret (col max [200, 100, 30]): max regret L=110, M=60, S=130 $\Rightarrow\boxed{\text{Medium (60)}}$. Laplace: $L_L=70.0$, $L_M=76.7$, $L_S=53.3\Rightarrow\boxed{\text{Medium (76.7)}}$. EV: $EV_L=89.0$, $EV_M=90.0$, $EV_S=57.0\Rightarrow\boxed{\text{Medium (PHP 90M)}}$. $EV_{\text{PI}}=0.3(200)+0.5(100)+0.2(30)=116.0\text{ M}$ $EVPI=116.0-90.0=\boxed{\text{PHP 26M}}$ (check: $EOL_M=0.3(60)+0.5(0)+0.2(40)=26.0$).

**WE 4. Cost table (PHP thousand).** X [30, 50, 90]; Y [40, 45, 60]; Z [70, 55, 50]. Minimin: $\min(30,40,50)=30\Rightarrow\boxed{\text{X}}$. Minimax: $\min(90,60,70)=60\Rightarrow\boxed{\text{Y}}$. Minimax regret (col min [30, 45, 50]): max regret X=40, Y=10, Z=40 $\Rightarrow\boxed{\text{Y (10)}}$.

**WE 5. LP max & shadow price.** $\max Z=40x_1+30x_2$; s.t. $2x_1+x_2\le100$, $x_1+x_2\le80$, $x_1\le40$. Corners: $O(0,0)=0$, $B(40,0)=1{,}600$, $C(40,20)=2{,}200$, $D(20,60)=2{,}600$, $E(0,80)=2{,}400$. Dual at $D$: $2y_1+y_2=40$, $y_1+y_2=30\Rightarrow y_1=10$, $y_2=20$ (finishing slack=20). $\boxed{(20,60),;Z=\text{PHP 2,600/wk};;y_1=\text{PHP 10/h},;y_2=\text{PHP 20/h}}$

**WE 6. LP min.** $\min Z=5x+4y$; s.t. $x+y\ge10$, $x+2y\ge14$, $x,y\ge0$. Corners: $(0,10)=40$, $(6,4)=46$, $(14,0)=70$. $\boxed{(0,10),;Z=\text{PHP 40}}$

**WE 7. M/M/1 tool crib.** $\lambda=8\text{/h}$, $\mu=10\text{/h}$. $\rho=8/10=0.80$; $P_0=0.20$; $L=0.80/0.20=4.0$; $L_q=0.64/0.20=3.2$. $W=1/(10-8)=0.50\text{ h}=30\text{ min}$; $W_q=8/[10(2)]=0.40\text{ h}=24\text{ min}$. $P(n>3)=0.80^4=\boxed{0.4096}$

**WE 8. Target service rate.** $\lambda=8\text{/h}$, $W\le15\text{ min}=0.25\text{ h}$. $\mu=\lambda+1/W=8+4=\boxed{12\text{/h}}$ ($\rho=0.667$, $L_q=1.33$, $W_q=10\text{ min}$).

**WE 9 & 11. Forecasting** ($D_1..D_{10}=120,127,131,129,138,142,141,150,155,153$). SMA ($N=3$): $F_{11}=(153+155+150)/3=\boxed{152.67\text{ units}}$. WMA (0.5, 0.3, 0.2): $F_{11}=0.5(153)+0.3(155)+0.2(150)=\boxed{153.0\text{ units}}$. ES ($\alpha=0.3, F_1=120$): $F_{10}=144.46$; $F_{11}=0.3(153)+0.7(144.46)=\boxed{147.02\text{ units}}$. Trend ($n=10, \sum t=55, \sum D=1386, \sum tD=7937, \sum t^2=385$): $b=[10(7937)-55(1386)]/[10(385)-55^2]=3140/825=3.806\text{ units/period}$. $a=(1386-3.806(55))/10=117.67$. $Y_{11}=\boxed{159.5\text{ units}}$, $Y_{12}=\boxed{163.3\text{ units}}$.

## 4. Traps

1. **Hurwicz $\alpha$ is optimism.** It multiplies the best payoff; swapping reverses the choice.
2. **Cost tables reverse every rule.** Optimist takes smallest cost (minimin); pessimist applies minimax; regret subtracts the column minimum.
3. **Regret is column-wise.** Use column max (profit) or column min (cost), never row values.
4. **EVPI uses column maxima.** Weight each column's best payoff by its probability, then subtract the best EV; never negative.
5. **Group techniques.** Brainstorming bans criticism (no decision); NGT writes silently then ranks; Delphi has no meeting and anonymous rounds.
6. **Planning definitions and horizons.** Vision = future; mission = purpose; goals = measurable. Horizons vary by text; follow the wording given.
7. **SMART letters.** M and T are fixed; A (achievable/assignable) and R (realistic/relevant) vary.
8. **Five Forces vs SWOT.** Five Forces = industry; SWOT = firm. A competitor's new plant is a threat, not a weakness.
9. **M/M/1 units.** Convert service time (min/unit) to rate (units/h) first. Require $\rho<1$. $W,L$ include service; $W_q,L_q$ do not.
10. **LP optimum and shadow price.** Test every feasible corner point. Only binding constraints have nonzero shadow prices.
11. **Forecasting lag.** SMA, WMA, and ES lag a rising series; use trend projection to extrapolate a steady trend.
