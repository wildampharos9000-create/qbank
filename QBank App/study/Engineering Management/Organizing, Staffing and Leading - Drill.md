---
type: drill-set
generated: drill_to_md
drill: emgmt-organizing-staffing-and-leading
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Management
semester: 2nd Year - 2nd Semester
topic: "Organizing, Staffing and Leading"
companion: "[[Organizing, Staffing and Leading - Reviewer]]"
tags:
  - drill
---
# Organizing, Staffing and Leading - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Organizing, Staffing and Leading - Reviewer]].

## Formulas from memory

> [!question]- OSLF1. Number of operatives $N$ in an exact pyramid with span of control $s$ and $L$ levels of management
> $$N = s^L$$ where $s$ is the uniform span of control and $L$ is the number of management levels above the operatives.

> [!question]- OSLF2. Number of management levels $L$ for $N$ operatives and span of control $s$
> $$L = \frac{\ln N}{\ln s}$$ rounded up to the next integer when $N$ is not an exact power of $s$.

> [!question]- OSLF3. Total number of managers $M$ in an exact pyramid with span $s$ and $L$ management levels (plus the check equation)
> $$M = 1 + s + s^2 + \dots + s^{L-1} = \frac{s^L - 1}{s - 1}$$ Check: $N + M - 1 = sM$ (every employee except the top manager reports to one manager).

> [!question]- OSLF4. Graicunas' formula for total manager-subordinate relationships $R$ with $n$ direct subordinates
> $$R = n\left(2^{n-1} + n - 1\right)$$ counting direct single, direct group, and cross-relationships.

> [!question]- OSLF5. Net hiring requirement from future demand, current staff, and annual attrition rate $a$
> $$\text{Net hires} = \text{demand} - \text{current}(1 - a)$$ where $\text{current}(1 - a)$ is the expected internal supply before external hiring.

> [!question]- OSLF6. Weighted performance appraisal score $S$ from criteria weights $w_i$ and ratings $r_i$
> $$S = \sum w_i r_i$$ with $\sum w_i = 1$ (weights expressed as decimals adding to 100%).

> [!question]- OSLF7. Pay-grade midpoint and range spread from minimum pay ($\min$) and maximum pay ($\max$)
> $$\text{Midpoint} = \frac{\max + \min}{2}, \qquad \text{Range spread} = \frac{\max - \min}{\min}$$

> [!question]- OSLF8. Compa-ratio from an employee's actual pay and the pay-grade midpoint
> $$\text{Compa-ratio} = \frac{\text{actual pay}}{\text{midpoint}}$$ A compa-ratio of $1.00$ means the employee is paid exactly at the grade midpoint.

> [!question]- OSLF9. Employee turnover rate for a period
> $$\text{Turnover} = \frac{\text{number of separations}}{\text{average number of employees}} \times 100\%$$ where average headcount is the mean of the starting and ending counts.

> [!question]- OSLF10. Vroom's expectancy theory motivation $M$ for a single outcome
> $$M = E \times I \times V$$ where $E \in [0,1]$ is expectancy, $I \in [0,1]$ is instrumentality, and $V$ is valence (which may be negative).

> [!question]- OSLF11. Vroom's motivational force $F$ when an effort leads to several outcomes $j$
> $$F = E \sum (I_j \times V_j)$$ Options are compared by selecting the higher motivational force $F$.

> [!question]- OSLF12. Number of two-way communication links $C$ in a team of $n$ people
> $$C = \frac{n(n - 1)}{2}$$ which grows quadratically with team size $n$.


## Problems with fresh numbers

### OSLP1

A manufacturing plant is organized as an exact pyramid with 4,096 operatives at the bottom level and a uniform span of control of $s = 8$ subordinates per manager.

> [!question]- Part 1. Find the total number of managers $M$ across all management levels.
> **Hint**
>
> Find $L = \ln N / \ln s$, then use $M = (s^L - 1)/(s - 1)$.
>
> **Work**
>
> $L = \ln(4,096)/\ln(8) = 4$ levels; $M = (8^{ 4 } - 1)/(8 - 1) = 585$ managers.
>
> **Answer:** $M = 585.0$ managers

> [!question]- Part 2. Find the total plant headcount (operatives plus managers).
> **Hint**
>
> Add operatives $N$ and managers $M$; check with $N + M - 1 = sM$.
>
> **Work**
>
> $T = N + M = 4,096 + 585 = 4,681$ employees.
>
> **Answer:** $Total headcount = 4,681$ employees

### OSLP2

An engineering section chief directly supervises $n = 5$ subordinates.

> [!question]- Part 1. Using Graicunas' formula, find the total number of direct single, direct group, and cross-relationships $R$.
> **Hint**
>
> $R = n(2^{n-1} + n - 1)$
>
> **Work**
>
> $R = 5(2^{ 5 - 1 } + 5 - 1) = 100$ relationships.
>
> **Answer:** $R = 100.0$ relationships

### OSLP3

A design department currently employs 160 engineers. Next year's workload requires 195 engineers, and historical attrition is 10% per year with no internal transfers in.

> [!question]- Part 1. Find the expected internal supply of engineers after attrition.
> **Hint**
>
> $\text{Supply} = \text{current} \times (1 - a)$
>
> **Work**
>
> $\text{Supply} = 160(1 - 10/100) = 144$ engineers.
>
> **Answer:** $Expected supply = 144.0$ engineers

> [!question]- Part 2. Find the net number of engineers that must be hired.
> **Hint**
>
> $\text{Net hires} = \text{demand} - \text{expected supply}$
>
> **Work**
>
> $\text{Net hires} = 195 - 144 = 51$ engineers.
>
> **Answer:** $Net hires = 51.00$ engineers

### OSLP4

A graphic rating form evaluates an engineer on a 1 to 5 scale across four weighted criteria: technical work (35%, rating 4), quality (25%, rating 5), teamwork (20%, rating 4), and safety (20%, rating 5).

> [!question]- Part 1. Compute the overall weighted appraisal score $S$ out of 5.
> **Hint**
>
> $S = \sum w_i r_i$ using decimal weights.
>
> **Work**
>
> $S = (35/100)(4) + (25/100)(5) + (20/100)(4) + (20/100)(5) = 4.45$.
>
> **Answer:** $S = 4.450$

> [!question]- Part 2. Express the overall score as a percentage of the maximum 5.00 rating.
> **Hint**
>
> $\text{Percent} = (S/5) \times 100\%$
>
> **Work**
>
> $(4.45/5) \times 100\% = 89.0\%$.
>
> **Answer:** $Percent of max = 89.00$ %

### OSLP5

An engineering pay grade runs from PHP 38,000 to PHP 62,000 per month. A project engineer in this grade earns PHP 39,000 per month.

> [!question]- Part 1. Find the pay-grade midpoint in PHP.
> **Hint**
>
> $\text{Midpoint} = (\min + \max)/2$
>
> **Work**
>
> $\text{Midpoint} = (38,000 + 62,000)/2 = 50,000$ PHP.
>
> **Answer:** $Midpoint = 50,000$ PHP

> [!question]- Part 2. Find the range spread in percent.
> **Hint**
>
> $\text{Range spread} = [(\max - \min)/\min] \times 100\%$
>
> **Work**
>
> $\text{Range spread} = [(62,000 - 38,000)/38,000] \times 100\% = 63.2\%$.
>
> **Answer:** $Range spread = 63.16$ %

> [!question]- Part 3. Find the engineer's compa-ratio.
> **Hint**
>
> $\text{Compa-ratio} = \text{actual pay}/\text{midpoint}$
>
> **Work**
>
> $\text{Compa-ratio} = 39,000/50,000 = 0.78$.
>
> **Answer:** $Compa-ratio = 0.7800$

### OSLP6

A maintenance division started the year with 70 engineers, ended the year with 62 engineers, and recorded 12 separations during the year.

> [!question]- Part 1. Find the average headcount for the year.
> **Hint**
>
> $\text{Average headcount} = (\text{start} + \text{end})/2$
>
> **Work**
>
> $\text{Average headcount} = (70 + 62)/2 = 66.0$ engineers.
>
> **Answer:** $Average headcount = 66.00$ engineers

> [!question]- Part 2. Compute the annual employee turnover rate in percent.
> **Hint**
>
> $\text{Turnover} = (\text{separations}/\text{average headcount}) \times 100\%$
>
> **Work**
>
> $\text{Turnover} = (12/66.0) \times 100\% = 18.2\%$.
>
> **Answer:** $Turnover = 18.18$ %

### OSLP7

An engineer evaluating a retrofit overtime assignment estimates expectancy $E = 0.80$ with two outcomes: a bonus ($I_1 = 0.90$, $V_1 = 8$) and promotion credit ($I_2 = 0.90$, $V_2 = 6$), where valences are on a 0 to 10 scale.

> [!question]- Part 1. Compute the weighted outcome sum $\sum (I_j V_j)$.
> **Hint**
>
> $\sum (I_j V_j) = I_1 V_1 + I_2 V_2$
>
> **Work**
>
> $\sum (I_j V_j) = (0.90)(8) + (0.90)(6) = 12.60$.
>
> **Answer:** $Sum of IV = 12.60$

> [!question]- Part 2. Compute Vroom's motivational force $F$.
> **Hint**
>
> $F = E \sum (I_j V_j)$
>
> **Work**
>
> $F = (0.80)(12.60) = 10.08$.
>
> **Answer:** $F = 10.08$

### OSLP8

A project design team is expanded from $n_1 = 13$ engineers to $n_2 = 16$ engineers, where every member can communicate directly with every other member.

> [!question]- Part 1. Find the initial number of two-way communication links $C_1$.
> **Hint**
>
> $C = n(n - 1)/2$
>
> **Work**
>
> $C_1 = 13(13 - 1)/2 = 78$ links.
>
> **Answer:** $C_1 = 78.00$ links

> [!question]- Part 2. Find the new number of two-way communication links $C_2$.
> **Hint**
>
> $C_2 = n_2(n_2 - 1)/2$
>
> **Work**
>
> $C_2 = 16(16 - 1)/2 = 120$ links.
>
> **Answer:** $C_2 = 120.0$ links

> [!question]- Part 3. Find the percentage increase in communication links.
> **Hint**
>
> $[(C_2 - C_1)/C_1] \times 100\%$
>
> **Work**
>
> $[(120 - 78)/78] \times 100\% = 53.8\%$.
>
> **Answer:** $Increase = 53.85$ %


## Terms

> [!question]- OSLT1. Distinguish job enlargement, job enrichment, and job rotation.
> Job enlargement is horizontal (adding more tasks at the same level); job enrichment is vertical (adding planning and control duties, Herzberg's remedy); job rotation moves the worker among existing jobs without changing the jobs.

> [!question]- OSLT2. Distinguish line authority, staff authority, and functional authority.
> Line authority commands down the chain of command; staff authority advises and serves line managers without command; functional authority grants a staff specialist limited command over the line inside one specialty (such as safety or quality).

> [!question]- OSLT3. Distinguish a matrix structure from a projectized structure.
> A matrix structure crosses functional departments and projects so each member reports to two bosses (breaking unity of command); a projectized structure dedicates a full-time team to one project under one project manager with high authority.

> [!question]- OSLT4. Contrast mechanistic and organic organizations (Burns and Stalker).
> A mechanistic organization is rigid, formalized, and centralized with narrow spans for stable environments; an organic organization is flexible, decentralized, and lightly formalized with wide spans for dynamic, uncertain environments.

> [!question]- OSLT5. Distinguish a job description from a job specification.
> Both come from job analysis: a job description lists the duties, working conditions, and responsibilities of the job, while a job specification lists the qualifications (education, license, skills, experience) a person needs to do it.

> [!question]- OSLT6. Distinguish training from development in staffing.
> Training is learning aimed at improving performance in the employee's current job, whereas development is learning aimed at preparing the employee for future roles and higher responsibility.

> [!question]- OSLT7. Define four classic performance appraisal errors: halo effect, leniency/strictness, central tendency, and recency.
> Halo effect lets one good trait color all ratings (horn effect for a bad trait); leniency or strictness rates everyone too high or too low; central tendency puts all ratings near the average; recency overweights the latest events.

> [!question]- OSLT8. Distinguish closed shop, union shop, open shop, and maintenance of membership.
> Closed shop hires union members only; union shop lets non-union hires join within a set time; open shop does not require union membership; maintenance of membership binds existing union members to stay in the union for the contract life.

> [!question]- OSLT9. Define checkoff, featherbedding, and primary boycott in labor relations.
> Checkoff is payroll deduction of union dues by the employer; featherbedding is payment for work not done or hiring more workers than needed; primary boycott is the union and members withholding patronage from the employer in a dispute.

> [!question]- OSLT10. Distinguish call-in pay, call-back pay, down-time pay, and portal-to-portal pay.
> Call-in (reporting) pay covers reporting for work and being sent home; call-back pay covers being recalled after the regular workday; down-time pay covers delays from material shortage or machine breakdown; portal-to-portal pay covers time on premises including travel from the gate.

> [!question]- OSLT11. Distinguish departmental seniority, plant-wide seniority, and synthetic seniority.
> Departmental seniority counts length of service inside one department; plant-wide seniority counts total service in the company; synthetic seniority grants credit for outside service such as military duty.

> [!question]- OSLT12. Name French and Raven's five bases of power and classify them as formal (position) or personal.
> Formal (position) bases: legitimate (right to command), reward (control over rewards), and coercive (ability to punish). Personal bases: expert (special skill or knowledge) and referent (admiration and identification).


## Theory check

> [!question]- OSLC1. When a manager delegates a task to a subordinate, what is transferred and what stays with the manager?
> The manager transfers the task, responsibility to perform it, and matching authority, while creating the subordinate's accountability. Ultimate accountability for the outcome stays with the delegating manager.

> [!question]- OSLC2. How does widening the span of control change organizational structure, manager count, cost, and supervision?
> A wider span creates a flatter structure with fewer management levels, fewer managers, lower supervision overhead, and faster vertical communication, at the trade-off of less close supervision per employee.

> [!question]- OSLC3. State Maslow's five need levels in order, how Alderfer's ERG groups them, and what happens to a satisfied need.
> Maslow: physiological, safety (lower-order, extrinsic), social, esteem, self-actualization (higher-order, intrinsic); a satisfied need no longer motivates. Alderfer groups them into Existence, Relatedness, and Growth, allowing multiple active needs and frustration-regression.

> [!question]- OSLC4. In Herzberg's two-factor theory, where does salary sit, what is the opposite of satisfaction, and what is the practical remedy?
> Salary is an extrinsic hygiene factor (prevents dissatisfaction but does not motivate). The opposite of satisfaction is no satisfaction (two separate scales). The practical remedy is job enrichment after fixing hygiene factors.

> [!question]- OSLC5. Contrast McGregor's Theory X and Theory Y with Ouchi's Theory Z.
> Theory X assumes workers avoid work and need control; Theory Y assumes workers seek responsibility and self-direction. Ouchi's Theory Z blends Japanese and American practices: long-term employment, collective decision making, broad career paths, and trust.

> [!question]- OSLC6. Why does Vroom's expectancy theory predict zero motivation for an unreachable bonus, and what levers raise $E$, $I$, and $V$?
> Because $M = E \times I \times V$ is a product, setting $E = 0$ makes $M = 0$ regardless of bonus size. Management raises $E$ via training and realistic targets, $I$ via a visible pay-for-performance link, and $V$ via rewards the worker actually values.

> [!question]- OSLC7. In Skinner's reinforcement theory, how does negative reinforcement differ from punishment and extinction?
> Negative reinforcement removes an unpleasant condition to strengthen a desired behavior. Punishment adds an unpleasant consequence to weaken an undesired behavior, while extinction withdraws reinforcement altogether.

> [!question]- OSLC8. What is the axis order of Blake and Mouton's Managerial Grid, and what are its five named styles?
> First number is concern for production, second is concern for people (1 to 9): 1,1 Impoverished; 1,9 Country club; 9,1 Authority-compliance; 5,5 Middle of the road; 9,9 Team management (recommended best).

> [!question]- OSLC9. Contrast Fiedler's contingency model with Hersey and Blanchard's situational leadership.
> Fiedler treats leader style (measured by LPC) as fixed, so the situation must change; task-oriented (low-LPC) leaders do best at very favorable and very unfavorable extremes, while relationship-oriented (high-LPC) leaders win in moderate situations. Hersey and Blanchard adapt style to follower readiness: R1 Telling (S1), R2 Selling (S2), R3 Participating (S3), R4 Delegating (S4).

> [!question]- OSLC10. List Tuckman's five stages of group development in order and name the Thomas-Kilmann modes for win-win, split-the-difference, and lose-lose.
> Tuckman: Forming, Storming (conflict), Norming (cohesion), Performing (task output), Adjourning (closure). Thomas-Kilmann: Collaborating is win-win (high assertive, high cooperative), Compromising splits the difference (medium/medium), and Avoiding is lose-lose (low/low).
