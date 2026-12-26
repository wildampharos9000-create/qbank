---
type: drill-set
generated: drill_to_md
drill: gmath-algebraic-word-problems-and-rate
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Algebraic Word Problems and Rate-Mixture-Clock Modeling"
companion: "[[Algebraic Word Problems and Rate-Mixture-Clock Modeling - Reviewer]]"
tags:
  - drill
---
# Algebraic Word Problems and Rate-Mixture-Clock Modeling - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Algebraic Word Problems and Rate-Mixture-Clock Modeling - Reviewer]].

## Formulas from memory

> [!question]- AWP1F1. Difference between a three-digit number $100h + 10t + u$ and its digit reversal $100u + 10t + h$ (plus the two-digit case)
> $$(100h + 10t + u) - (100u + 10t + h) = 99(h - u)$$ The middle digit $t$ cancels completely. For a two-digit number $10t + u$, the reversal difference is $9(t - u)$.

> [!question]- AWP1F2. General integer solution of a reduced linear Diophantine equation $aA + bB = c$ with $\gcd(a, b) = 1$ and particular solution $(A_0, B_0)$
> $$A = A_0 + bk, \qquad B = B_0 - ak \qquad (k \in \mathbb{Z})$$ Combine with domain bounds ($A \ge 1$, $B \ge 1$, $C = N - A - B \ge 1$) to isolate feasible integer points.

> [!question]- AWP1F3. Age-difference invariance and group age-sum shift for $n$ people over $t$ years
> $$A(t) - B(t) = A(0) - B(0) = \Delta, \qquad S(t) = S(0) + nt$$ Every person ages at $1\text{ yr/yr}$, so an $n$-person sum shifts by $nt$, not $t$.

> [!question]- AWP1F4. Combined net rate equation for parallel workers or simultaneous inlet and outlet pipes
> $$\frac{1}{T} = \sum \frac{1}{t_{\text{in}} } - \sum \frac{1}{t_{\text{out}} }$$ All times $t_i$ and $T$ share the same unit (h or days); the tank fills only when the net rate is positive.

> [!question]- AWP1F5. Rate and completion-time relation when Worker A is $p\%$ faster than Worker B (with $p$ as a decimal)
> $$r_A = (1 + p)r_B \implies \frac{1}{t_A} = (1 + p)\frac{1}{t_B} \implies t_B = (1 + p)t_A$$ Never subtract $p$ directly from $t_B$.

> [!question]- AWP1F6. Man-day conservation equation across multi-phase crew transfers
> $$W = N_0 T_0 = \sum N_k \Delta t_k$$ Total work content $W$ (in $\text{man}\cdot\text{days}$ or $\text{man}\cdot\text{h}$) is conserved across all project phases.

> [!question]- AWP1F7. Two-stream mixture solute balance and the concentration lever rule (alligation) for $c_1 < c_{\text{mix}} < c_2$
> $$c_1 Q_1 + c_2 Q_2 = c_{\text{mix}}(Q_1 + Q_2), \qquad \frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}} }{c_{\text{mix}} - c_1}$$ Quantities stand in inverse proportion to their concentration distances from $c_{\text{mix}}$.

> [!question]- AWP1F8. Single-step drain-and-replace solute balance on a fixed tank volume $V$, and $n$-cycle repeated decay with pure solvent ($c_{\text{rep}} = 0$)
> $$c_0(V - x) + c_{\text{rep}} x = c_f V \implies x = V\frac{c_f - c_0}{c_{\text{rep}} - c_0}, \qquad c_n = c_0\left(1 - \frac{x}{V}\right)^n$$

> [!question]- AWP1F9. Still-medium vehicle speed $v_0$ and current/wind speed $v_c$ from downstream speed $v_d$ and upstream speed $v_u$
> $$v_0 = \frac{v_d + v_u}{2}, \qquad v_c = \frac{v_d - v_u}{2}$$ where $v_d = v_0 + v_c$ and $v_u = v_0 - v_c$.

> [!question]- AWP1F10. Circular-track meeting time (opposite directions), lapping time (same direction), and equal-distance harmonic-mean average speed
> $$t_{\text{opp}} = \frac{\pi D}{v_1 + v_2}, \qquad t_{\text{same}} = \frac{\pi D}{|v_1 - v_2|}, \qquad v_{\text{avg}} = \frac{2v_1 v_2}{v_1 + v_2}$$ where $D$ is track diameter ($C = \pi D$).

> [!question]- AWP1F11. Distance formula for a symmetric trapezoidal acceleration-cruise-deceleration $v$-$t$ profile (total time $T$, accel/decel $a$, cruise speed $v$)
> $$d = vT - \frac{v^2}{a}$$ Keep all inputs in SI ($d$ in m, $v$ in m/s, $T$ in s, $a$ in $\text{m/s}^2$) and select the smaller quadratic root satisfying $v/a < T/2$.

> [!question]- AWP1F12. Clock-hand standard alignment formula (denominator $11$) and fixed-mark angle-bisector formula (denominator $13$)
> $$x = \frac{12}{11}(5H \pm \Delta) \quad \left(\Delta = \frac{\theta^\circ}{6^\circ}\right), \qquad x = \frac{12}{13}(2B - 5H)$$ where $x$ is minutes past $H$:00 ($0 < x < 60$) and $B$ is the bisector mark in minute spaces.

> [!question]- AWP1F13. Marked-price vs. cost pricing relation and after-tax profit margin ($\text{PAT}$)
> $$C(1 + p) = M(1 - d), \qquad \text{PAT} = (\text{GM} - \text{OpEx})(1 - \tau)$$ Profit/loss $p$ is based on cost $C$, trade discount $d$ on marked price $M$, and tax rate $\tau$ on pre-tax earnings $(\text{GM} - \text{OpEx})$.


## Problems with fresh numbers

### AWP1P1

5 years ago, Darwin was 7 times as old as Linda. 4 years from now, Darwin will be 4 times as old as Linda.

> [!question]- Part 1. Find Linda's present age $L$ in years.
> **Hint**
>
> Anchor at present ages $D$ and $L$: $D - a = m_1(L - a)$ and $D + b = m_2(L + b)$, then eliminate $D$.
>
> **Work**
>
> $D = 7L - 5(7 - 1)$ and $D = 4L + 4(4 - 1) \implies (7 - 4)L = 5(7 - 1) + 4(4 - 1) \implies L = 14\text{ yr}$
>
> **Answer:** $L = 14.00$ yr

> [!question]- Part 2. Find Darwin's present age $D$ in years.
> **Hint**
>
> Substitute $L$ into $D = m_2(L + b) - b$.
>
> **Work**
>
> $D = 4(14 + 4) - 4 = 68\text{ yr}$
>
> **Answer:** $D = 68.00$ yr

### AWP1P2

Douglas can paint a fence 50% faster than Nonoy and 30% faster than Jerome. Working together, all three can paint the fence in 4.5 hours.

> [!question]- Part 1. How long will it take Douglas to paint the fence alone (in hours)?
> **Hint**
>
> Translate "$p\%$" faster into rates: $r_N = r_D/(1 + p_1/100)$ and $r_J = r_D/(1 + p_2/100)$, then sum rates to $1/T$.
>
> **Work**
>
> $r_D\left(1 + \frac{1}{ 1.50 } + \frac{1}{ 1.30 }\right) = \frac{1}{ 4.5 } \implies t_D = 4.5(2.4359) = 10.96\text{ h}$
>
> **Answer:** $t_D = 10.96$ h

> [!question]- Part 2. How long would it take Nonoy to paint the fence alone (in hours)?
> **Hint**
>
> Since $r_D = (1 + p_1/100)r_N$, Nonoy's solo time is $t_N = (1 + p_1/100)t_D$.
>
> **Work**
>
> $t_N = (1.50)(10.96) = 16.44\text{ h}$
>
> **Answer:** $t_N = 16.44$ h

### AWP1P3

A painting contract requires 64 men for 90 days. The contractor starts with 75 men, but after 35 days, 15 men are transferred to another site. The contract deadline is 75 days from the start, and new workers are hired 25 days after the transfer to finish exactly on time.

> [!question]- Part 1. How many total men $N_3$ must be working during the final 15-day phase?
> **Hint**
>
> Conserve total man-days $W = N_0 T_0$, subtract $N_1 t_1$ and $(N_1 - N_{\text{out}})t_2$, then divide by the remaining days $t_3$.
>
> **Work**
>
> $W = (64)(90) = 5,760\text{ man}\cdot\text{days}$; $W_{\text{rem}} = 5,760 - (75)(35) - (60)(25) = 1,635$; $N_3 = 1,635/15 = 109\text{ men}$
>
> **Answer:** $N_3 = 109.0$ men

> [!question]- Part 2. How many additional men must be newly hired for that final phase?
> **Hint**
>
> Subtract the crew still on site ($N_2 = N_1 - N_{\text{out}}$) from $N_3$.
>
> **Work**
>
> $N_{\text{hired}} = N_3 - N_2 = 109 - 60 = 49\text{ men}$
>
> **Answer:** $N_hired = 49.00$ men

### AWP1P4

A tank contains 45 L of a gasoline-alcohol blend that is 25% alcohol.

> [!question]- Part 1. How many liters $x$ of the mixture must be drawn off and replaced with pure alcohol ($100\%$) so the tank contains a 60% alcohol blend?
> **Hint**
>
> Use the single-step drain-and-replace balance: $c_0(V - x) + 100x = c_f V$.
>
> **Work**
>
> $x = V\frac{c_f - c_0}{100 - c_0} = 45\frac{ 60 - 25 }{100 - 25 } = 21.00\text{ L}$
>
> **Answer:** $x = 21.00$ L

> [!question]- Part 2. Separately, if 10 L of the original 25% blend is drained and replaced with pure water ($0\%$) twice in succession, what is the final alcohol concentration in percent?
> **Hint**
>
> Each pure-water cycle multiplies the remaining concentration by $(1 - d/V)$.
>
> **Work**
>
> $c_2 = 25\left(1 - \frac{ 10 }{ 45 }\right)^2 = 15.123\%$
>
> **Answer:** $c_2 = 15.123$ %

### AWP1P5

A plane takes 3.00 hours to fly 540 miles against a steady headwind and covers the same 540 miles in 2.00 hours flying with the tailwind.

> [!question]- Part 1. Find the speed of the plane in still air $v_0$ in mph.
> **Hint**
>
> Find ground speeds $v_u = D/t_u$ and $v_d = D/t_d$, then average them: $v_0 = (v_d + v_u)/2$.
>
> **Work**
>
> $v_u = 540/3.00 = 180.00\text{ mph}$, $v_d = 540/2.00 = 270.00\text{ mph}$, $v_0 = (270.00 + 180.00)/2 = 225.00\text{ mph}$
>
> **Answer:** $v_0 = 225.00$ mph

> [!question]- Part 2. Find the wind speed $v_c$ in mph.
> **Hint**
>
> Take half the difference of the two ground speeds: $v_c = (v_d - v_u)/2$.
>
> **Work**
>
> $v_c = (270.00 - 180.00)/2 = 45.00\text{ mph}$
>
> **Answer:** $v_c = 45.00$ mph

### AWP1P6

A commuter train travels between two terminals 1.9 km apart in a minimum time of 90 s. Starting from rest and coming to a full stop at the next terminal, it accelerates and decelerates at 3.6 $\text{m/s}^2$.

> [!question]- Part 1. Determine the minimum cruise speed $v$ in kph.
> **Hint**
>
> Convert distance to meters and solve the $v$-$t$ trapezoid area $d = vT - v^2/a$ for the smaller root $v$ in m/s, then multiply by $3.6$.
>
> **Work**
>
> $v^2 - (324.0)v + 3.6(1,900) = 0 \implies v = \frac{ 324.0 - \sqrt{ 77,616.0 }}{2} = 22.702\text{ m/s} = 81.73\text{ kph}$
>
> **Answer:** $v = 81.73$ kph

> [!question]- Part 2. How many seconds $t_1$ does the train spend accelerating from rest to cruise speed?
> **Hint**
>
> Use $t_1 = v / a$ with $v$ in m/s.
>
> **Work**
>
> $t_1 = 22.702/3.6 = 6.31\text{ s}$
>
> **Answer:** $t_1 = 6.306$ s

### AWP1P7

Consider a standard 12-hour analog clock during the hour after 5:00.

> [!question]- Part 1. How many minutes $x_1$ after 5:00 will the minute hand be ahead of the hour hand by 135$^\circ$?
> **Hint**
>
> Convert $\theta$ to minute spaces ($\Delta = \theta/6$) and solve $x - (5H + x/12) = \Delta$.
>
> **Work**
>
> $\Delta = 135/6 = 22.50\text{ spaces}$; $x_1 = \frac{12}{11}(5(5) + 22.50) = 51.82\text{ min}$
>
> **Answer:** $x_1 = 51.82$ min

> [!question]- Part 2. How many minutes $x_2$ after 5:00 will the angle between the hands be bisected by the 5 o'clock mark?
> **Hint**
>
> Set equal distances from $B = 5(5)$ spaces: $H(x) + M(x) = 2B \implies x = \frac{12}{13}(2B - 5H)$.
>
> **Work**
>
> $B = 25\text{ spaces}$; $x_2 = \frac{12}{13}[2(25) - 5(5)] = 23.08\text{ min}$
>
> **Answer:** $x_2 = 23.08$ min

### AWP1P8

A retailer sold a watch for PHP 3,200 at a 20% loss based on the cost price.

> [!question]- Part 1. Find the original cost price $C$ in PHP.
> **Hint**
>
> Since loss is based on cost $C$, solve $(1 - L)C = S_1$.
>
> **Work**
>
> $C = \frac{ 3,200 }{1 - 20/100} = \text{PHP } 4,000$
>
> **Answer:** $C = 4,000$ PHP

> [!question]- Part 2. Find the percent gain (positive) or percent loss (negative) if the watch had been sold for PHP 3,950.
> **Hint**
>
> Compute $\frac{S_2 - C}{C} \times 100\%$ using the recovered cost $C$.
>
> **Work**
>
> $\%\text{Change} = \frac{ 3,950 - 4,000 }{ 4,000 } \times 100\% = -1.25\%$
>
> **Answer:** $Change = -1.250$ %


## Terms

> [!question]- AWP1T1. State variable and domain bound
> A named unknown carrying an explicit physical unit together with its allowed set of values (such as positive time, integer counts, or base-10 digits in $\{0, \dots, 9\}$).

> [!question]- AWP1T2. Linear Diophantine system
> An underdetermined linear system with fewer equations than unknowns whose continuous line of real solutions is narrowed to a finite set by integer and positivity bounds ($A, B, C \ge 1$).

> [!question]- AWP1T3. Age-difference invariance
> Because every person ages at $1\text{ yr/yr}$, the difference $\Delta = A(t) - B(t)$ between two people's ages stays strictly constant across all past, present, and future times.

> [!question]- AWP1T4. Work rate ($r$)
> Job fraction completed per unit time ($r = 1/t$); parallel worker and inlet rates add, outlet or leak rates subtract, while completion times never add.

> [!question]- AWP1T5. Man-day ($W$)
> Conserved total labor content ($W = N_0 T_0$) that stays constant across multi-phase projects even when crew headcount $N_k$ changes mid-contract.

> [!question]- AWP1T6. Concentration lever rule (alligation)
> Inverse-proportion shortcut for two-stream blending: $\frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}} }{c_{\text{mix}} - c_1}$, meaning the stream closer to $c_{\text{mix}}$ supplies the larger share.

> [!question]- AWP1T7. Drain-and-replace cycle
> Drawing off volume $x$ from a fixed-capacity tank $V$ at its current concentration $c_0$ and refilling with $x$ at replacement concentration $c_{\text{rep}}$, keeping total volume constant at $V$.

> [!question]- AWP1T8. Harmonic-mean average speed
> The true average speed $v_{\text{avg}} = \frac{2v_1 v_2}{v_1 + v_2}$ over two equal-distance legs traveled at constant speeds $v_1$ and $v_2$, always strictly less than the arithmetic mean when $v_1 \neq v_2$.

> [!question]- AWP1T9. Minute space
> One sixtieth of a clock dial ($1\text{ space} = 6^\circ$), measured clockwise from $12$:00; the minute hand moves at $1\text{ space/min}$ and the hour hand at $\frac{1}{12}\text{ space/min}$.

> [!question]- AWP1T10. Marked price ($M$) vs. cost price ($C$)
> Unless stated otherwise, profit or loss percentages apply to cost (capital) $C$, whereas trade discounts apply to marked (list) price $M$, linked by $C(1 + p) = M(1 - d)$.


## Theory check

> [!question]- AWP1C1. Why does reversing a three-digit number $100h + 10t + u$ always change its value by a multiple of $99$, regardless of $t$?
> In the reversal $100u + 10t + h$, the tens digit $t$ stays in the tens place and cancels on subtraction, leaving $99(h - u)$.

> [!question]- AWP1C2. In a three-item Diophantine purchase problem, why must boundary integer solutions like $(0, 10, 14)$ be rejected?
> When the prompt states that all three types were bought, each count must satisfy $A, B, C \ge 1$; setting any count to zero violates that domain constraint.

> [!question]- AWP1C3. How does changing a single verb from "Mary was twice as old as Ann was when..." to "Mary is twice as old as Ann was when..." change the equation?
> Both refer to $k = M - A$ years ago (when Ann was $2A - M$), but "was" places Mary's past age $A$ on the left ($A = 2(2A - M)$), while "is" places Mary's present age $M$ on the left ($M = 2(2A - M)$).

> [!question]- AWP1C4. Why does "$50\%$ faster than Worker B (who takes $15\text{ h}$)" give Worker A $10\text{ h}$ instead of $7.5\text{ h}$?
> "$50\%$ faster" multiplies the work rate by $1.50$: $r_A = 1.50(1/15) = 1/10\text{ job/h}$, so $t_A = 10\text{ h}$. Cutting time in half ($7.5\text{ h}$) would mean $100\%$ faster ($r_A = 2r_B$).

> [!question]- AWP1C5. Why does a round trip on a flowing river always take longer than the same distance on a still lake?
> The boat spends more time fighting the slower upstream speed ($v_0 - v_c$) than riding the faster downstream speed ($v_0 + v_c$), so $T = \frac{2dv_0}{v_0^2 - v_c^2} > \frac{2d}{v_0}$.

> [!question]- AWP1C6. In a trapezoidal $v$-$t$ motion problem ($v^2 - aTv + ad = 0$), why is the larger quadratic root always physically invalid?
> The larger root yields an acceleration time $t_1 = v/a > T/2$, which exceeds half the total trip time and leaves a negative cruise interval $T - 2t_1 < 0$.

> [!question]- AWP1C7. Why do standard clock-hand alignments produce denominator $11$, whereas angle-bisector problems produce denominator $13$?
> Standard alignments equate the difference of hand motions ($1 - \frac{1}{12} = \frac{11}{12}$), while bisector symmetry adds the two hand motions ($1 + \frac{1}{12} = \frac{13}{12}$).

> [!question]- AWP1C8. If a retailer marks an item up by $25\%$ and then discounts the marked price by $25\%$, why do they not break even?
> The $25\%$ discount applies to the higher marked price ($1.25C$), giving net multiplier $1.25 \times 0.75 = 0.9375$, which is a $6.25\%$ net loss on cost.
