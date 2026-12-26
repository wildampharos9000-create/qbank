---
type: drill-set
generated: drill_to_md
drill: emgmt-foundations-of-engineering
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Foundations of Engineering Management"
companion: "[[Foundations of Engineering Management - Reviewer]]"
tags:
  - drill
---
# Foundations of Engineering Management - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Foundations of Engineering Management - Reviewer]].

## Formulas from memory

> [!question]- FEMF1. Efficiency in terms of actual output per unit input and standard output per unit input
> $$\eta_{\text{eff}} = \frac{\text{actual output per unit input}}{\text{standard output per unit input}}$$ Dimensionless (often expressed as a percentage). Efficiency is a means concept ("doing things right").

> [!question]- FEMF2. Effectiveness in terms of actual output and planned output
> $$E = \frac{\text{actual output}}{\text{planned output}}$$ Dimensionless (often expressed as a percentage). Effectiveness is an ends concept ("doing the right things").

> [!question]- FEMF3. Taylor's differential piece-rate daily pay $P$ for $n$ pieces with standard $n_s$, low rate $r_{\text{low}}$, and high rate $r_{\text{high}}$
> $$P = n\,r_{\text{low}} \quad (n < n_s), \qquad P = n\,r_{\text{high}} \quad (n \ge n_s)$$ Once output reaches or passes $n_s$, the higher rate applies to every piece produced.

> [!question]- FEMF4. Normal time $T_n$ from observed time $T_o$ and operator performance rating $R$
> $$T_n = T_o\,R$$ where $T_o$ is observed time (min/piece) and $R$ is the decimal pace rating ($1.00 = 100\%$ standard pace).

> [!question]- FEMF5. Standard time $T_s$ when PF&D allowance $A$ is applied on job (normal) time
> $$T_s = T_n(1 + A)$$ where $T_n$ is normal time (min/piece) and $A$ is the personal, fatigue, and delay allowance fraction.

> [!question]- FEMF6. Standard time $T_s$ when PF&D allowance $A$ is applied as a fraction of total working time
> $$T_s = \frac{T_n}{1 - A}$$ Used when the allowance is stated as a percentage of the total working day (gives a slightly larger $T_s$ than $T_n(1+A)$).

> [!question]- FEMF7. Standard shift output $N$ (pieces per shift) from shift minutes and standard time $T_s$
> $$N = \frac{\text{shift minutes}}{T_s}$$ For a standard 8-hour shift, $\text{shift minutes} = 480\text{ min}$ and $T_s$ is in min/piece.

> [!question]- FEMF8. Planned fractional progress $p$ of a Gantt-chart task at status date $t$ (start $s$, finish $e$)
> $$p = \frac{t - s}{e - s}$$ clamped to $0 \le p \le 1$ ($0$ if $t \le s$; $1$ if $t \ge e$).

> [!question]- FEMF9. Overall duration-weighted planned or actual progress across multiple Gantt-chart tasks
> $$P_{\text{overall}} = \frac{\sum (\text{task duration})\,p}{\sum (\text{task duration})}$$ Each task's fractional progress $p$ is weighted by its planned duration $(e - s)$.


## Problems with fresh numbers

### FEMP1

A production line is planned to produce 600 units in 120 labor-hours. In actual operation, it produces 550 units in 110 labor-hours.

> [!question]- Part 1. Find the line's efficiency in percent.
> **Hint**
>
> Compare actual output per labor-hour ($Q_a/H_a$) against the standard rate ($Q_p/H_p$).
>
> **Work**
>
> Standard rate $= 600/120 = 5.000\text{ units/h}$; actual rate $= 550/110 = 5.000\text{ units/h}$. $\eta_{\text{eff}} = (5.000/5.000) \times 100 = 100.0\%$.
>
> **Answer:** $Efficiency = 100.0$ %

> [!question]- Part 2. Find the line's effectiveness in percent.
> **Hint**
>
> $E = (Q_a / Q_p) \times 100\%$.
>
> **Work**
>
> $E = (550/600) \times 100 = 91.7\%$.
>
> **Answer:** $Effectiveness = 91.67$ %

### FEMP2

A machine shop uses Taylor's differential piece-rate plan with a daily standard of 50 pieces. Output below the standard pays PHP 5.50 per piece, while output at or above the standard pays PHP 7.50 per piece on all pieces. Worker A produces 48 pieces and Worker B produces 58 pieces.

> [!question]- Part 1. Find the daily pay of Worker A and Worker B in PHP.
> **Hint**
>
> Worker A is below standard (low rate); Worker B meets or exceeds standard (high rate on all pieces).
>
> **Work**
>
> $P_A = 48 \times 5.50 = \text{PHP } 264.00$; $P_B = 58 \times 7.50 = \text{PHP } 435.00$.
>
> **Answer:** $Worker A pay = 264.00$ PHP; $Worker B pay = 435.00$ PHP

> [!question]- Part 2. Find the pay jump (in PHP) earned by the single extra piece that raises output from 49 to 50 pieces.
> **Hint**
>
> Subtract pay at $(n_s - 1)$ pieces (low rate) from pay at $n_s$ pieces (high rate).
>
> **Work**
>
> $\Delta P = (50 \times 7.50) - (49 \times 5.50) = 375.00 - 269.50 = \text{PHP } 105.50$.
>
> **Answer:** $Pay jump = 105.50$ PHP

### FEMP3

A time study of an assembly operation records a selected average observed time of 3.00 min/piece. The analyst rates the operator's pace at 105% (standard pace = 100%) and applies a PF&D allowance of 20% on job (normal) time.

> [!question]- Part 1. Find the normal time $T_n$ and standard time $T_s$ in min/piece.
> **Hint**
>
> $T_n = T_o R$ and $T_s = T_n(1 + A)$ for allowance on job time.
>
> **Work**
>
> $T_n = 3.00 \times 1.05 = 3.150\text{ min/piece}$; $T_s = 3.150(1 + 0.20) = 3.780\text{ min/piece}$.
>
> **Answer:** $T_n = 3.150$ min/piece; $T_s = 3.780$ min/piece

> [!question]- Part 2. Find the standard output for a 480-minute shift (in pieces).
> **Hint**
>
> $N = \text{shift minutes} / T_s$.
>
> **Work**
>
> $N = 480 / 3.780 = 127.0\text{ pieces}$.
>
> **Answer:** $Output = 127.0$ pieces

### FEMP4

A machining step has an average observed time of 3.25 min/piece with an operator pace rating of 115%. The plant specifies a PF&D allowance of 22% of the total working day.

> [!question]- Part 1. Find the standard time $T_s$ under the total-working-time allowance convention (in min/piece).
> **Hint**
>
> When allowance is a fraction of total working time, $T_s = T_n / (1 - A)$.
>
> **Work**
>
> $T_n = 3.25 \times 1.15 = 3.737\text{ min/piece}$; $T_s = 3.737 / (1 - 0.22) = 4.792\text{ min/piece}$.
>
> **Answer:** $T_s = 4.792$ min/piece

> [!question]- Part 2. Find the daily standard output for an 8-hour (480 min) shift (in pieces).
> **Hint**
>
> $N = 480 / T_s$.
>
> **Work**
>
> $N = 480 / 4.792 = 100.2\text{ pieces}$.
>
> **Answer:** $Output = 100.2$ pieces

### FEMP5

A five-task Gantt chart is reviewed at the end of day 12. Planned schedules (days): A is 0 to 8, B is 6 to 12, C is 8 to 16, D is 12 to 17, and E is 16 to 23. Actual work completed at day 12: A is 100%, B is 80%, C is 30%, and D and E are 0%.

> [!question]- Part 1. Find the overall duration-weighted planned progress and actual progress at day 12 (in percent).
> **Hint**
>
> Compute each task's planned fraction $p = (t-s)/(e-s)$ clamped to $[0,1]$, then weight planned and actual progress by task duration.
>
> **Work**
>
> Total duration $= 34$ task-days. Planned task-days $= 18.00$, so planned $= (18.00/34) \times 100 = 52.9\%$. Actual task-days $= 15.20$, so actual $= (15.20/34) \times 100 = 44.7\%$.
>
> **Answer:** $Planned = 52.94$ %; $Actual = 44.71$ %

> [!question]- Part 2. Find the schedule variance (actual minus planned) in percentage points (negative if behind schedule).
> **Hint**
>
> Subtract overall planned percentage from overall actual percentage.
>
> **Work**
>
> $\text{Variance} = 44.7 - 52.9 = -8.2$ percentage points.
>
> **Answer:** $Variance = -8.235$ percentage points


## Terms

> [!question]- FEMT1. Management vs. operatives (Robbins and Coulter)
> Management is getting things done effectively and efficiently with and through other people. Managers are judged on the output of a group, whereas operatives are non-managerial employees who perform tasks directly.

> [!question]- FEMT2. Engineering management (ASEM / Morse and Babcock)
> The art and science of planning, organizing, allocating resources, and directing and controlling activities that have a technical component (design, development, production, construction, maintenance, and R&D). Henry R. Towne's 1886 ASME paper "The Engineer as an Economist" is its usual starting point.

> [!question]- FEMT3. Three levels of management and their typical time horizons
> Top managers (executives: strategy, years), middle managers (department/project managers: programs and coordination, months to a year), and first-line managers (supervisors, foremen, shift engineers: direct operatives, days to weeks).

> [!question]- FEMT4. Scientific management and Taylor's four principles (1911)
> Applying measurement and experiment to find the "one best way" on the shop floor. Taylor's four principles: (1) replace rule of thumb with science, (2) scientifically select, train, and develop workers, (3) heartily cooperate so work follows the science, and (4) divide work and responsibility almost equally between managers (planning) and workers (execution).

> [!question]- FEMT5. Motion study and therbligs (Frank and Lillian Gilbreth, 1912)
> Breaking a job into basic hand and body movements to eliminate useless motions and reduce fatigue. Therbligs ("Gilbreth" spelled nearly backward) are the 17 basic motion elements (such as search, grasp, transport loaded, assemble, and rest). Lillian Gilbreth is called the first lady of management for adding workplace psychology.

> [!question]- FEMT6. Henri Fayol's five functions, 14 principles, and gangplank (1916)
> Father of modern administrative theory. Five functions: plan (forecast), organize, command, coordinate, and control. Fourteen flexible principles include division of work, authority and responsibility, discipline, unity of command, unity of direction, scalar chain, equity, initiative, and esprit de corps. The gangplank (Fayol's bridge) allows direct lateral communication across the scalar chain when speed matters.

> [!question]- FEMT7. Max Weber's ideal bureaucracy and three types of authority
> Three types of authority: traditional (custom), charismatic (personal qualities), and legal-rational (rules and offices). Ideal bureaucracy rests on legal-rational authority and has six features: division of labor, authority hierarchy, selection by technical qualification, uniform written rules, impersonality, and career orientation.

> [!question]- FEMT8. Hawthorne studies and the Hawthorne effect (Elton Mayo, 1924 to 1932)
> Western Electric (Cicero, Illinois) studies in three stages: illumination, relay assembly test room, and bank wiring observation room. They launched the human relations movement by highlighting social needs, supervisory style, and informal group norms. The Hawthorne effect is a rise in performance resulting from being observed or given attention.

> [!question]- FEMT9. Acceptance theory of authority and zone of indifference (Chester Barnard, 1938)
> In *The Functions of the Executive*, Barnard argued that authority flows from subordinate acceptance rather than position alone (when an order is understood and consistent with purpose, personal interest, and ability). The zone of indifference is the range of orders a subordinate accepts without conscious questioning.

> [!question]- FEMT10. Mintzberg's ten managerial roles in three groups (1973)
> 3 Interpersonal (Figurehead, Leader, Liaison), 3 Informational (Monitor, Disseminator, Spokesperson), and 4 Decisional (Entrepreneur, Disturbance handler, Resource allocator, Negotiator). Mnemonics: FLL, MDS, ERDN.

> [!question]- FEMT11. Katz's three skills (1955) and the dual career ladder
> Katz's skills: technical (specialized methods and knowledge), human (working with and motivating people), and conceptual (seeing the organization as a whole and diagnosing complex situations). A dual career ladder offers parallel technical and managerial tracks so engineers can advance without being forced into management.


## Theory check

> [!question]- FEMC1. Can a production line be 100% efficient yet still miss its goal? Explain briefly.
> Yes. Efficiency (doing things right, output per unit input) and effectiveness (doing the right things, meeting planned output) are independent. A line that makes 450 units in 90 hours against a plan of 500 units in 100 hours has 100% efficiency (5.0 units/h) but only 90% effectiveness.

> [!question]- FEMC2. How does Taylor's functional foremanship conflict with Fayol's principles, and how does unity of command differ from unity of direction?
> Taylor's functional foremanship gave each worker eight specialist bosses, directly violating Fayol's unity of command (one superior per employee). Unity of command means one boss per person, whereas unity of direction means one head and one plan for each group of activities sharing the same objective.

> [!question]- FEMC3. Why does a performance rating above 100% make normal time larger than observed time?
> Because $T_n = T_o R$. A rating above 100% means the observed operator worked faster than standard pace, so their short observed time must be scaled upward to represent the time a normal-pace worker needs.

> [!question]- FEMC4. In Mary Parker Follett's view, why is integration better than domination or compromise, and what is the law of the situation?
> In domination one side loses, and in compromise both sides give something up; integration (constructive conflict) invents a solution that meets both parties' real needs. Under the law of the situation, both manager and worker take orders from the facts of the situation rather than from personal will.

> [!question]- FEMC5. How does the systems approach differ from the contingency approach?
> The systems approach (von Bertalanffy) views the organization as an open system of interacting subsystems exchanging inputs, outputs, and feedback with its environment (creating synergy). The contingency approach is a decision rule ("it depends") stating there is no one best way: structure and leadership must fit size, technology, and environmental uncertainty (for example, Burns and Stalker's mechanistic vs. organic structures).

> [!question]- FEMC6. How do POLC, Fayol's five functions, POSDCORB, and the Philippine five-function list differ, and why do planning and controlling form a cycle?
> POLC (Robbins and Coulter) has 4 functions (planning, organizing, leading, controlling; staffing is folded into organizing). Fayol has 5 (plan, organize, command, coordinate, control); POSDCORB (Gulick and Urwick) has 7 (adding staffing, reporting, budgeting); Philippine courses teach 5 (plan, organize, staff, direct, control). Planning sets the standard that controlling compares against, and control findings feed back into new plans.

> [!question]- FEMC7. How do you tell apart Mintzberg's commonly confused pairs: Disseminator vs. Spokesperson, Entrepreneur vs. Disturbance handler, and Liaison vs. Monitor?
> Disseminator sends information inward to members, while Spokesperson sends it outward to external parties. Entrepreneur initiates change voluntarily, while Disturbance handler reacts to an unforeseen crisis. Liaison builds outside contacts (the relationship), while Monitor gathers information (the content).

> [!question]- FEMC8. How does the relative weight of Katz's three skills shift from first-line to top management, and what warning does the Peter principle give?
> Technical skill is most important at the first-line level and declines toward the top, conceptual skill rises to become most important at the top, and human skill remains equally important at all levels. The Peter principle (Laurence Peter, 1969) warns that employees promoted for success in their current job tend to rise to their level of incompetence, so the best engineer is not automatically the best manager.

> [!question]- FEMC9. How do ethics and law differ, and how do the classical, socioeconomic, and stakeholder CSR views plus Carroll's pyramid compare?
> Law sets a minimum floor, while ethics goes beyond the law (an act can be legal yet unethical). Classical CSR (Milton Friedman) says management's only duty is maximizing profit for owners within law and ethical custom; socioeconomic (Keith Davis) adds protecting and improving society's welfare; stakeholder (R. Edward Freeman) holds the firm accountable to all affected groups. Carroll's pyramid orders responsibilities from base to top as economic, legal, ethical, and philanthropic.
