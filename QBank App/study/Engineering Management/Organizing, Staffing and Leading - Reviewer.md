---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-organizing-staffing-and-leading
board-subject: MESL
tags:
  - engineering-management
  - reviewer
  - organizing
  - staffing
  - leadership
  - motivation
  - communication
---

# Organizing, Staffing and Leading - Reviewer

> [!abstract] What this lesson asks for
> - Identify the six design decisions, authority types, delegation rules, organizational structures, and mechanistic vs. organic forms.
> - Compute management levels, manager counts, uneven hierarchies, and Graicunas relationships from span of control.
> - Recall staffing steps, job analysis, appraisal errors, and labor-relations terms; compute net hires, weighted appraisal, compa-ratio, and turnover.
> - Match motivation and leadership theories, power bases, Tuckman stages, Thomas-Kilmann modes, communication barriers, and compute Vroom expectancy and team links.

Full treatment, derivations and every worked step: [[Organizing, Staffing and Leading]].

## 1. Terms

- **Six design decisions (Robbins and Coulter):** Work specialization (division of labor; Smith, Fayol), departmentalization (function, product, geography, process, customer), chain of command, span of control, centralization, formalization (rules, job descriptions).
- **Specialization remedies:** Enlargement (horizontal, more same-level tasks), rotation (moving among jobs), enrichment (vertical, planning and control; Herzberg), work teams (own a whole task).
- **Authority and delegation:** Chain of command links top to bottom; unity of command gives one boss. Line commands; staff advises; functional authority grants limited cross-unit command in one specialty. Delegation transfers authority; accountability stays with the manager.
- **Span and centralization:** Wide span gives a flat structure (fewer levels, lower cost); narrow span gives a tall structure (closer control). Centralization keeps decisions at top management; decentralization pushes them down.
- **Structures:** Functional groups by specialty (one boss, deep expertise). Divisional uses self-contained product or geographic units (duplicates functions). Projectized dedicates a team to one project under one project manager. Matrix crosses functions and projects (two bosses; drops unity of command; weak, balanced, or strong).
- **Mechanistic vs. organic (Burns and Stalker):** Mechanistic uses rigid rules, narrow spans, and centralization (stable environment). Organic uses few rules, wide spans, and decentralization (dynamic environment).

![[16.3-07-structure-spectrum.png|420]]
*Authority spectrum from functional through matrix to projectized structures. Pack Fig. 7.*

- **Staffing and appraisal:** Steps: HR planning, recruitment, selection, orientation, training (current job) and development (future roles), appraisal, compensation, retention. Job analysis yields a job description (duties, conditions) and job specification (qualifications). Appraisal errors: halo (one trait colors all), leniency/strictness, central tendency (all average), recency.
- **Labor-relations terms:** Collective bargaining negotiates wages, hours, and conditions. Craft union covers one trade; industrial union covers an industry. Closed shop hires union members only; union shop requires joining after hire; open shop does not require membership;[^1] maintenance of membership binds members for the contract life. Checkoff deducts dues via payroll. Featherbedding pays for unworked effort. Grievance ends in arbitration. Primary boycott withholds patronage. Call-in pay covers reporting and being sent home; call-back pay covers after-hours recall; down-time pay covers shortage or breakdown delays; portal-to-portal pay covers gate travel. Seniority is departmental, plant-wide, or synthetic (outside service such as military duty).
- **Motivation content theories:** Maslow's five needs: physiological, safety (lower-order, extrinsic), social, esteem, self-actualization (higher-order, intrinsic); a satisfied need stops motivating. Alderfer's ERG: Existence, Relatedness, Growth. Herzberg: extrinsic hygiene factors (policy, supervision, conditions, salary, relations, status, security; prevent dissatisfaction) vs. intrinsic motivators (achievement, recognition, work itself, responsibility, advancement, growth; create satisfaction). McGregor: Theory X (avoid work, need control) vs. Theory Y (seek responsibility). Ouchi's Theory Z: long-term employment, consensus. McClelland: learned nAch, nAff, nPow.

![[16.3-09-maslow-erg.png|420]]
*Maslow's five need levels aligned with Alderfer's three ERG groups. Pack Fig. 10.*

- **Motivation process and reinforcement:** Vroom multiplies expectancy $E$, instrumentality $I$, and valence $V$. Adams' equity compares outcome-to-input ratios against a referent. Locke links specific, difficult, accepted goals with feedback to higher output. Skinner's reinforcement: positive reinforcement, negative reinforcement (removing an unpleasant condition to raise behavior), punishment, extinction.
- **Leadership theories:** Lewin: autocratic, democratic, laissez-faire. Ohio State: initiating structure, consideration. Michigan: employee-oriented, production-oriented. Blake and Mouton Grid (production first, people second, 1 to 9): 1,1 impoverished; 1,9 country club; 9,1 authority-compliance; 5,5 middle; 9,9 team. Fiedler holds LPC style fixed against leader-member relations, task structure, and position power: low-LPC (task) wins at extremes; high-LPC (relationship) wins in moderate situations. Hersey and Blanchard: R1 unable/unwilling to S1 Telling; R2 unable/willing to S2 Selling; R3 able/unwilling to S3 Participating; R4 able/willing to S4 Delegating. House's path-goal: directive, supportive, participative, achievement-oriented. Transactional exchanges reward for effort; transformational (Burns, Bass) inspires vision; servant (Greenleaf) prioritizes follower growth.

![[16.3-12-managerial-grid.png|420]]
*Blake and Mouton Managerial Grid: production (horizontal) vs. people (vertical). Pack Fig. 14.*

- **Power, teams, conflict, communication:** French and Raven power bases: formal/position (legitimate, reward, coercive) and personal (expert, referent); Raven added informational. Tuckman stages: forming, storming (conflict), norming (cohesion), performing (output), adjourning (closure); Gersick's punctuated equilibrium notes a midpoint shift. Thomas-Kilmann modes (assertiveness vs. cooperativeness): competing (forcing, win-lose), collaborating (problem solving, win-win), compromising (split), avoiding (withdrawal, lose-lose), accommodating (smoothing, lose-win). Communication barriers: filtering (slanted upward reports), selective perception, overload, emotions, language/jargon, defensiveness, nonverbal inconsistency, apprehension, status/distance; feedback confirms understanding. Channels: downward, upward, lateral, diagonal, grapevine. Networks: chain, wheel (fast, simple tasks), all-channel (complex tasks, highest satisfaction).

![[16.3-16-thomas-kilmann.png|420]]
*Thomas-Kilmann conflict modes on assertiveness and cooperativeness axes. Pack Fig. 18.*

## 2. Formulas

### Span of control and Graicunas

$$N = s^{L}, \qquad L = \frac{\ln N}{\ln s}, \qquad M = \frac{s^{L} - 1}{s - 1}, \qquad R = n\left(2^{n-1} + n - 1\right)$$

- $N$: operatives; $s$: span ($s > 1$); $L$: levels (round up if not exact); $M$: exact-pyramid managers (check: $N + M - 1 = s,M$). Uneven pyramid: repeat $\lceil N/s \rceil$ to 1 and sum. $R$: Graicunas relationships for $n$ subordinates.

![[16.3-01-span-of-control.png|420]]
*Span of control for 16 operatives: span 2 (4 levels, 15 managers) vs. span 4 (2 levels, 5 managers). Pack Fig. 2.*

### Staffing, appraisal, compensation, and turnover

$$\text{Net hires} = \text{demand} - \text{current}(1 - a), \qquad S = \sum w_i r_i \quad \left(\sum w_i = 1\right)$$

$$\text{Midpoint} = \frac{\max + \min}{2}, \qquad \text{Spread} = \frac{\max - \min}{\min} \times 100\%, \qquad \text{Compa-ratio} = \frac{\text{pay}}{\text{midpoint}}$$

$$\text{Turnover} = \frac{\text{separations}}{\text{average headcount}} \times 100\%, \qquad \text{average headcount} = \frac{\text{start} + \text{end}}{2}$$

- $a$: attrition rate (decimal); $w_i, r_i$: weight and rating; pay in PHP/month.

### Expectancy, equity, and team links

$$M = E \times I \times V, \qquad F = E \sum_{j} (I_j V_j), \qquad \frac{O_s}{I_s} \text{ vs. } \frac{O_o}{I_o}, \qquad C = \frac{n(n - 1)}{2}$$

- $E, I \in [0, 1]$; $V$: valence (may be negative); $O/I$: outcome-to-input ratio; $C$: links among $n$ members.

![[16.3-11-expectancy.png|420]]
*Vroom's expectancy chain: effort to performance ($E$), performance to reward ($I$), reward value ($V$). Pack Fig. 12.*

## 3. Worked answers

**1. Exact pyramid (Pack WE 1).** $N = 4{,}096$ operatives; $s = 4$ vs. $s = 8$.

- $s = 4$: $L = \ln 4096/\ln 4 = \boxed{6\text{ levels}}$; $M = (4^6 - 1)/3 = \boxed{1{,}365\text{ managers}}$
- $s = 8$: $L = \ln 4096/\ln 8 = \boxed{4\text{ levels}}$; $M = (8^4 - 1)/7 = \boxed{585\text{ managers}}$ (780 fewer)

**2. Uneven hierarchy (Pack WE 2).** $N = 250$ staff, $s = 7$.

- $\lceil 250/7 \rceil = 36$, $\lceil 36/7 \rceil = 6$, $\lceil 6/7 \rceil = 1$; Total $= 36 + 6 + 1 = \boxed{43\text{ managers}}$ in $\boxed{3\text{ levels}}$

**3. Graicunas relationships (Pack WE 3).** $n = 5$ vs. $n = 8$.

- $n = 5$: $R = 5(2^4 + 4) = \boxed{100\text{ relationships}}$
- $n = 8$: $R = 8(2^7 + 7) = \boxed{1{,}080\text{ relationships}}$

**4. Net hiring need (Pack WE 4).** Current $= 40$, demand $= 48$, $a = 10\%$.

- Supply $= 40(1 - 0.10) = 36\text{ engineers}$; Net hires $= 48 - 36 = \boxed{12\text{ engineers}}$

**5. Weighted appraisal (Pack WE 5).** Ratings: 4 (35%), 3 (25%), 5 (20%), 4 (20%).

- $S = 0.35(4) + 0.25(3) + 0.20(5) + 0.20(4) = \boxed{3.95\text{ / }5}$ ($79\%$)

**6. Pay metrics and turnover (Pack WE 6).** Grade PHP 48,000 to 72,000/month; A = 66,000, B = 72,000; headcount 38 start, 42 end, 9 left.

- $\text{Midpoint} = (48{,}000 + 72{,}000)/2 = \boxed{\text{PHP }60{,}000/\text{month}}$; $\text{Spread} = 24{,}000/48{,}000 = \boxed{50\%}$
- $\text{Compa-ratio: } A = 66{,}000/60{,}000 = \boxed{1.10}; \quad B = 72{,}000/60{,}000 = \boxed{1.20}$
- $\text{Avg. headcount} = (38 + 42)/2 = 40$; $\text{Turnover} = (9/40)\times 100\% = \boxed{22.5\%}$

**7. Expectancy (Pack WE 7).** (a) $E = 0.8, I = 0.6, V = 0.5$; then $I = 0.9$. (b) Overtime ($E = 0.9$; $0.7\times 6, 0.5\times 4$) vs. PE course ($E = 0.6$; $0.9\times 9, 0.8\times 5$).

- (a) $M = 0.8(0.6)(0.5) = \boxed{0.24}$; at $I = 0.9$: $M = 0.8(0.9)(0.5) = \boxed{0.36}$ ($+50\%$)
- (b) Overtime: $F = 0.9(4.2 + 2.0) = \boxed{5.58}$; PE course: $F = 0.6(8.1 + 4.0) = \boxed{7.26}$ (choose **PE course**)

**8. Team links (Pack WE 8).** $n = 8$ to $n = 12$ engineers.

- $C_8 = 8(7)/2 = \boxed{28\text{ links}}$; $C_{12} = 12(11)/2 = \boxed{66\text{ links}}$; Increase $= \boxed{38\text{ links}}$ ($136\%$)

## 4. Traps

1. **Accountability:** Authority can be delegated; ultimate accountability stays with the manager.
2. **Staff vs. line:** Staff advise and command only their unit; functional authority is the narrow exception.
3. **Matrix vs. projectized:** Matrix has two bosses; projectized has one.
4. **Span counts:** Count managers only, not operatives; round uneven levels up; wide span gives a flat structure.
5. **Enlargement vs. enrichment; training vs. development:** Enlargement is horizontal, enrichment is vertical. Training fits current work; development fits future roles.
6. **Herzberg:** Salary and status are hygiene factors; the opposite of satisfaction is no satisfaction.
7. **Maslow:** A satisfied need stops motivating.
8. **Vroom:** Multiply $E, I, V$ (never add); any zero gives zero; $V$ can be negative.
9. **Negative reinforcement vs. punishment:** Negative reinforcement removes an unpleasant stimulus to raise behavior; punishment lowers it.
10. **Grid order:** Production first, people second (9,1 authority-compliance; 1,9 country club).
11. **Fiedler:** Style is fixed, so the situation must change; low-LPC (task) wins at both extremes.
12. **Compromising vs. collaborating:** Compromising splits the difference; collaborating aims at win-win; avoiding is lose-lose.
13. **Turnover and pay:** Divide separations by average headcount. Call-in pay is before work; call-back pay is after the regular day.
14. **Author lookalikes:** Vroom (expectancy) vs. Vroom-Yetton (participation); Burns and Stalker (mechanistic/organic) vs. Burns (transformational).

[^1]: Board reviewers often define an open shop as non-union or without a recognized union; modern texts define it as one where union membership is not a condition of employment. Both agree membership is not required.
