---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Algebra & equations"
subtopic:
  - "Word problems"
  - "Age, digit & number problems"
  - "Work, rate & pipe problems"
  - "Mixture & concentration problems"
  - "Motion, clock & distance problems"
  - "Coin, investment & business problems"
board-subject: MESL
status: unread
sources:
  - "Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 1 (pp. 32-44; PDF pp. 27-33)"
  - "Algebra 2 Lecture Problems (#10-#28) and Take-Home Problems (#4-#23)"
  - "Algebra 3 Lecture Problems (#1-#28) and Take-Home Problems (#1-#26)"
  - "Algebra 4 Take-Home Problems (#15)"
tags:
  - General-Mathematics
  - Algebra-and-equations
  - Word-problems
  - MESL
needs:
  - "[[Algebra and Equations]]"
---

# Algebraic Word Problems and Rate-Mixture-Clock Modeling

> [!abstract] Overview
> - **Section 1** establishes the translation discipline for algebraic word problems (units, state variables, and domain bounds) and applies it to digit reversals, perturbed fractions, repeating decimal periodicity, and underdetermined Diophantine integer systems.
> - **Section 2** builds age-timeline invariance ($\Delta = A(t) - B(t) = \text{const}$), contrasting tense-sensitive relative-age phrasing, multi-person group-sum equations, and fractional lifespan models.
> - **Section 3** covers work-rate additivity, percentage-faster rate ratios, pairwise isolation, opposing inlet-outlet pipe flows, and multi-phase man-day crew transfers under fixed contract deadlines.
> - **Section 4** develops total-volume and solute mass conservation for two-stream blending (including the concentration lever rule), pure solute addition, water evaporation, and drain-and-replace tank problems.
> - **Section 5** models uniform motion with currents or winds, circular-track meetings, coupled distance-ratio and pace-difference systems, harmonic-mean average speed, and trapezoidal acceleration-cruise-deceleration kinematics.
> - **Section 6** analyzes clock-hand kinematics in both minute spaces and degrees, covering general alignments, time-shifted conditions, and angle-bisector symmetry.
> - **Section 7** handles commercial pricing chains (markup on cost, discount on marked price, after-tax margin), coin denomination systems, and discrete applied ratios, followed by **Section 8** (eight folded self-checks), the **Board-Exam Solving Guide (Under 3 Minutes)**, and Appendices A to C.

**Sources.** Capote and Mandawe, *Engineering Mathematics & Sciences*, Chapter 1: Algebra (book pp. 32-44; PDF pp. 27-33), together with Philippine ME review lecture and take-home problem sets (*Algebra 2 Lecture Problems*, *Algebra 2 Take-Home Problems*, *Algebra 3 Lecture Problems*, *Algebra 3 Take-Home Problems*, and *Algebra 4 Take-Home Problems*).
**How to read this pack.** This pack expands the brief word-problem survey in [[Algebra and Equations]] (Section 3) into a unified modeling toolkit. Before memorizing shortcuts, notice that every section rests on one conserved or invariant quantity: integer domain bounds, constant age difference, conserved job/man-days, conserved solute mass, relative velocity, or net monetary value.
**Assumed background.** Linear and quadratic equations, simultaneous systems, ratios, and variation from [[Algebra and Equations]].

## 1. Algebraic translation, number structure, and Diophantine constraints

> [!tip] Quick fact
> - Every algebraic word problem has three parts: **state variables** with explicit units, a **conservation or invariance relation** linking those variables, and **domain constraints** (positive time, integer counts, digits in $\{0, \dots, 9\}$).
> - Reversing a two-digit number $10t + u$ changes its value by $9(t - u)$; reversing a three-digit number $100h + 10t + u$ changes its value by $99(h - u)$, independent of the middle digit $t$.
> - A fraction $\frac{a}{99\cdots 9}$ with $k$ nines in the denominator has a pure repeating decimal of period $k$ whose repeating block is the $k$-digit representation of $a$ (padded with leading zeros if needed).
> - In a linear **Diophantine equation** (fewer equations than unknowns, integer solutions), eliminate one variable first, divide out the greatest common factor, and use modular arithmetic plus positivity bounds ($x, y, z \ge 1$) to isolate the feasible integer lattice points.

### 1.1 Dimensional checks and positional number structure

Algebraic translation fails most often when a variable is left vague (writing "let $x =$ the acid" instead of "let $x =$ volume of pure acid in mL"). Naming the exact quantity and its unit immediately enforces dimensional consistency: every term added or equated must carry the same physical unit.

For positional number problems, digits are not multiplied together when written side by side. A three-digit base-10 integer with hundreds digit $h$, tens digit $t$, and units digit $u$ has numerical value $N = 100h + 10t + u$, subject to the domain bounds $h \in \{1, \dots, 9\}$ and $t, u \in \{0, \dots, 9\}$ *(Capote & Mandawe, book p. 41; PDF p. 32)*. Subtracting its reversal $N_{\text{rev}} = 100u + 10t + h$ cancels the tens digit completely:

$$N - N_{\text{rev}} = (100h + 10t + u) - (100u + 10t + h) = 99(h - u)$$

Because $99$ divides $N - N_{\text{rev}}$, the stated reversal difference immediately fixes $h - u$ in one division.

> [!example] Worked Example 1. Three-Digit Reversal and Positional Constraints (Algebra 3 Lecture Problems, #16)
> The sum of the digits of a three-digit number is $14$, and the hundreds digit is $4$ times the units digit. If $594$ is subtracted from the number, the order of the digits is reversed. Find the number.
>
> **Basis.** Represent the number as $100h + 10t + u$ with $h \in \{1, \dots, 9\}$ and $t, u \in \{0, \dots, 9\}$.
>
> **Step 1. Translate the reversal condition.**
> $$(100h + 10t + u) - 594 = 100u + 10t + h$$
> $$99(h - u) = 594 \implies h - u = \frac{594}{99} = 6$$
>
> **Step 2. Combine with $h = 4u$ to find $u$ and $h$.**
> $$4u - u = 6 \implies 3u = 6 \implies u = 2$$
> $$h = 4(2) = 8$$
>
> **Step 3. Use the digit sum to find $t$ and verify.**
> $$h + t + u = 14 \implies 8 + t + 2 = 14 \implies t = 4$$
> Check: $842 - 594 = 248$, which is the exact reversal of $842$.
>
> > [!success] Answer
> > $842$

### 1.2 Perturbed fractions and repeating decimal periodicity

When both the numerator $N$ and denominator $D$ of a fraction are unknown, each stated perturbation produces a linear equation after cross-multiplying. Always verify that the denominator of the original and perturbed fractions is nonzero and check whether the problem asks for the reduced form or the exact unreduced pair $(N, D)$.

> [!example] Worked Example 2. Fraction Perturbation System (Algebra 3 Take-Home Problems, #11)
> If $3$ is subtracted from the numerator of a fraction, its value becomes $\frac{3}{5}$. If $1$ is subtracted from the denominator of the same fraction, its value becomes $\frac{2}{3}$. Find the original fraction.
>
> **Basis.** Let the original fraction be $\frac{N}{D}$ and cross-multiply both conditions to obtain a $2 \times 2$ linear system.
>
> **Step 1. Write both linear equations.**
> $$\frac{N - 3}{D} = \frac{3}{5} \implies 5N - 15 = 3D \quad (1)$$
> $$\frac{N}{D - 1} = \frac{2}{3} \implies 3N = 2D - 2 \implies 2D = 3N + 2 \quad (2)$$
>
> **Step 2. Eliminate $D$ by multiplying $(1)$ by $2$ and $(2)$ by $3$.**
> $$10N - 30 = 6D, \qquad 9N + 6 = 6D$$
> $$10N - 30 = 9N + 6 \implies N = 36$$
>
> **Step 3. Solve for $D$ and check both perturbations.**
> $$D = \frac{3(36) + 2}{2} = \frac{110}{2} = 55$$
> Check: $\frac{36 - 3}{55} = \frac{33}{55} = \frac{3}{5}$, and $\frac{36}{55 - 1} = \frac{36}{54} = \frac{2}{3}$.
>
> > [!success] Answer
> > $\frac{36}{55}$

For repeating decimals, long division is unnecessary whenever the denominator divides a number of the form $10^k - 1 = 99\cdots 9$. Scaling numerator and denominator to match $99\cdots 9$ exposes the exact repeating cycle immediately, and the $m$-th digit after the decimal point depends only on $m \bmod k$.

> [!example] Worked Example 3. Repeating Decimal Digit Periodicity (Algebra 3 Lecture Problems, #17)
> In the decimal equivalent of $\frac{7852}{33333}$, starting from the decimal point, determine the: (i) $2021\text{st}$ digit, (ii) $3000\text{th}$ digit, and (iii) $4022\text{nd}$ digit.
>
> **Basis.** Scale the denominator to $99999 = 10^5 - 1$ to expose the $5$-digit repeating block, then index each position modulo $5$.
>
> **Step 1. Convert to a $99999$-denominator fraction.**
> $$\frac{7852}{33333} = \frac{7852 \times 3}{33333 \times 3} = \frac{23556}{99999} = 0.\overline{23556}$$
> The repeating block has length $k = 5$: position $1 \to 2$, position $2 \to 3$, position $3 \to 5$, position $4 \to 5$, position $5 \text{ (remainder } 0) \to 6$.
>
> **Step 2. Reduce each requested index modulo $5$.**
> (i) $2021 = 5(404) + 1 \implies \text{remainder } 1 \implies \text{digit } 2$.
> (ii) $3000 = 5(600) + 0 \implies \text{remainder } 0 \text{ (5th digit)} \implies \text{digit } 6$.
> (iii) $4022 = 5(804) + 2 \implies \text{remainder } 2 \implies \text{digit } 3$.
>
> > [!success] Answer
> > (i) $2$; (ii) $6$; (iii) $3$

### 1.3 Diophantine systems and integer lattice bounds

When a problem gives two linear equations in three unknowns (such as total item count and total cost), continuous algebra leaves one free parameter and infinitely many real solutions. What narrows that line of real solutions down to a unique answer is the **discrete domain constraint**: item counts must be integers, and when the problem specifies that all three types were bought, each count must satisfy $A, B, C \ge 1$ *(Capote & Mandawe, book pp. 43-44; PDF p. 33)*.

> [!info] Linear Diophantine Reduction
> Given $aA + bB = c$ with $\gcd(a, b) = 1$, if $(A_0, B_0)$ is one integer solution, every integer solution has the parametric form:
> $$A = A_0 + b k, \qquad B = B_0 - a k \qquad (k \in \mathbb{Z})$$
> Applying the lower and upper bounds ($A \ge 1$, $B \ge 1$, $C = N - A - B \ge 1$) restricts $k$ to at most a few candidate integers.

![[awp-01-diophantine-lattice.webp|480]]
*Integer lattice of the reduced constraint $5A + 2B = 20$ for the $24$-box screw purchase. Boundary solutions $(0, 10)$ and $(4, 0)$ violate the condition that all three screw types were bought; $(2, 5, 17)$ is the unique positive integer solution. Based on Algebra 4 Take-Home Problems, #15.*

> [!example] Worked Example 4. Three-Item Engineering Inventory Diophantine System (Algebra 4 Take-Home Problems, #15)
> A mechanical engineer bought $24$ boxes of screws for PHP $2{,}200$. Three types of screws were bought: Screw A costs PHP $300$ per box, Screw B costs PHP $150$ per box, and Screw C costs PHP $50$ per box. How many boxes of Screw A did he buy?
>
> **Basis.** Let $A, B, C \in \mathbb{Z}^+$ be the positive integer counts of each screw type. Eliminate $C$ first, reduce by the greatest common factor, and apply positivity bounds.
>
> **Step 1. Write the count and cost equations.**
> $$A + B + C = 24 \quad (1)$$
> $$300A + 150B + 50C = 2200 \quad (2)$$
>
> **Step 2. Divide $(2)$ by $50$ and subtract $(1)$ to eliminate $C$.**
> $$6A + 3B + C = 44 \quad (2')$$
> $$(6A + 3B + C) - (A + B + C) = 44 - 24 \implies 5A + 2B = 20$$
>
> **Step 3. Solve over positive integers.**
> Rewrite as $2B = 20 - 5A = 5(4 - A)$. Because $2$ is coprime to $5$, $A$ must be even. Testing even integers with $A \ge 1$ and $B \ge 1$:
> - $A = 0 \implies B = 10, C = 14$ (excluded: no Type A bought).
> - $A = 2 \implies B = 5, C = 24 - 2 - 5 = 17$ (all three types positive).
> - $A = 4 \implies B = 0, C = 20$ (excluded: no Type B bought).
>
> Check cost: $300(2) + 150(5) + 50(17) = 600 + 750 + 850 = \text{PHP } 2{,}200$.
>
> > [!success] Answer
> > $2$ boxes of Screw A ($5$ boxes of Screw B, $17$ boxes of Screw C)

## 2. Age-timeline invariance and multi-person systems

> [!tip] Quick fact
> - Every person ages at the same rate of $1\text{ yr/yr}$, so the **age difference** $\Delta = A(t) - B(t)$ is strictly invariant across all past, present, and future times.
> - Anchor all unknown variables at **present age** ($t = 0$), writing $A - k$ for "$k$ years ago" and $A + k$ for "$k$ years hence" *(Capote & Mandawe, book pp. 32-33; PDF pp. 27-28)*.
> - When shifting a **group sum** of $n$ people by $k$ years, the sum changes by $n \cdot k$ rather than $k$.
> - In relative-age statements ("when $A$ was as old as $B$ is now"), the time shift into the past equals the age difference $k = A - B$.

### 2.1 Present-anchor tables and the invariant age difference

On an age-versus-time plot, every person's age follows a straight line of slope $+1$. Two people's trajectories are parallel $45^\circ$ lines separated by a constant vertical gap $\Delta = M - A$. Recognizing that $\Delta$ never changes turns confusing multi-clause sentences into two-line linear algebra.

> [!example] Worked Example 5. Past and Future Anchor System (Algebra 2 Lecture Problems, #10)
> Six years ago, Darwin was $6$ times as old as Linda. Four years from now, Darwin will be $4$ times as old as Linda. How old is Linda now?
>
> **Basis.** Let $D$ and $L$ be Darwin's and Linda's present ages in years. Express both conditions relative to $t = 0$.
>
> **Step 1. Translate the past ($t = -6$) and future ($t = +4$) relations.**
> $$D - 6 = 6(L - 6) \implies D = 6L - 30 \quad (1)$$
> $$D + 4 = 4(L + 4) \implies D = 4L + 12 \quad (2)$$
>
> **Step 2. Equate both expressions for $D$ and solve for $L$.**
> $$6L - 30 = 4L + 12 \implies 2L = 42 \implies L = 21\text{ yr}$$
> $$D = 4(21) + 12 = 96\text{ yr}$$
> Check: $6$ years ago, $D - 6 = 90 = 6(15)$; $4$ years hence, $D + 4 = 100 = 4(25)$.
>
> > [!success] Answer
> > Linda is $21$ years old now.

### 2.2 Tense sensitivity in relative-age clauses

A classic board trap hinges on a single verb ("was" versus "is") in the famous "Mary is 24" problem family. Both versions refer to the same past instant $t = -k$ when Mary's age equaled Ann's present age ($24 - k = A \implies k = 24 - A$). At that past instant, Mary was $A$ years old and Ann was $A - k = 2A - 24$ years old.
- If the problem states "Mary **was** twice as old as Ann was when...", the left-hand side is Mary's **past** age ($A$). That yields $A = 2(2A - 24)$.
- If the problem states "Mary **is** twice as old as Ann was when...", the left-hand side is Mary's **present** age ($24$). That yields $24 = 2(2A - 24)$.

![[awp-02-age-timeline.webp|480]]
*Parallel age trajectories comparing Case A ("Mary was twice as old...", yielding $A = 16$, $\Delta = 8\text{ yr}$) and Case B ("Mary is twice as old...", yielding $A = 18$, $\Delta = 6\text{ yr}$). Based on Algebra 2 Lecture Problems, #13 and #14.*

> [!example] Worked Example 6. Tense Contrast in Relative-Age Modeling (Algebra 2 Lecture Problems, #13 and #14)
> Mary is $24$ years old. Find Ann's present age $A$ under each phrasing:
> (a) Mary **was** twice as old as Ann was when Mary was as old as Ann is now.
> (b) Mary **is** twice as old as Ann was when Mary was as old as Ann is now.
>
> **Basis.** Let $k = 24 - A$ be the number of years ago when Mary's age ($24 - k$) equaled Ann's present age ($A$). At that time ($t = -k$), Ann's age was $A - k = A - (24 - A) = 2A - 24$.
>
> **Step 1. Solve Case (a) where the main verb is past tense ("Mary was").**
> $$A = 2(2A - 24) \implies A = 4A - 48 \implies 3A = 48 \implies A = 16\text{ yr}$$
> Check: $8$ years ago, Mary was $16$ (Ann's age now) and Ann was $8$; indeed $16 = 2(8)$.
>
> **Step 2. Solve Case (b) where the main verb is present tense ("Mary is").**
> $$24 = 2(2A - 24) \implies 12 = 2A - 24 \implies 2A = 36 \implies A = 18\text{ yr}$$
> Check: $6$ years ago, Mary was $18$ (Ann's age now) and Ann was $12$; indeed $24 = 2(12)$.
>
> > [!success] Answer
> > (a) $16\text{ yr}$; (b) $18\text{ yr}$

### 2.3 Group age sums and fractional lifespans

When a problem tracks the **sum** of ages of a group rather than individual ages, keep track of the headcount in each group. Two parents gain $2k$ years over $k$ calendar years, whereas $n$ children gain $nk$ years.

> [!example] Worked Example 7. Group Age Sum with Unknown Headcount (Algebra 2 Lecture Problems, #15)
> At present, the sum of the parents' ages is twice the sum of their children's ages. Five years ago, the sum of the parents' ages was $4$ times the sum of the children's ages. Fifteen years from now, the sum of the parents' ages will equal the sum of the children's ages. How many children are there?
>
> **Basis.** Let $P$ be the present sum of the $2$ parents' ages, $C$ be the present sum of the $n$ children's ages, and $n \in \mathbb{Z}^+$ be the number of children.
>
> **Step 1. Write the three time-anchored sum equations.**
> Present ($t = 0$): $P = 2C \quad (1)$
> Five years ago ($t = -5$): $P - 2(5) = 4(C - 5n) \implies P - 10 = 4C - 20n \quad (2)$
> Fifteen years hence ($t = +15$): $P + 2(15) = C + 15n \implies P + 30 = C + 15n \quad (3)$
>
> **Step 2. Substitute $P = 2C$ into $(2)$ and $(3)$ to express $C$ in terms of $n$.**
> From $(2)$: $2C - 10 = 4C - 20n \implies 2C = 20n - 10 \implies C = 10n - 5$
> From $(3)$: $2C + 30 = C + 15n \implies C = 15n - 30$
>
> **Step 3. Equate both expressions for $C$ and solve for $n$.**
> $$10n - 5 = 15n - 30 \implies 5n = 25 \implies n = 5$$
> Check: $C = 45$, $P = 90$; five years ago $P - 10 = 80$ and $C - 25 = 20$ ($80 = 4 \times 20$); fifteen years hence $P + 30 = 120$ and $C + 75 = 120$.
>
> > [!success] Answer
> > $5$ children

> [!example] Worked Example 8. Fractional Lifespan Equation: Diophantus's Epitaph (Algebra 2 Lecture Problems, #16)
> Diophantus passed $\frac{1}{6}$ of his life in childhood, $\frac{1}{12}$ in youth, and $\frac{1}{7}$ more as a bachelor. Five years after his marriage, a son was born who died $4$ years before his father at half his father's final age. How old was Diophantus when he died?
>
> **Basis.** Partition the total lifespan $x$ (years) into mutually exclusive consecutive intervals whose sum equals $x$.
>
> **Step 1. Sum the consecutive life intervals.**
> $$\frac{x}{6} + \frac{x}{12} + \frac{x}{7} + 5 + \frac{x}{2} + 4 = x$$
>
> **Step 2. Clear fractions with $\text{LCM}(6, 12, 7, 2) = 84$.**
> $$\frac{14 + 7 + 12 + 42}{84}x + 9 = x \implies \frac{75}{84}x + 9 = x$$
> $$\frac{9}{84}x = 9 \implies x = 84\text{ yr}$$
> Check: $14 + 7 + 12 + 5 + 42 + 4 = 84\text{ yr}$.
>
> > [!success] Answer
> > $84\text{ yr}$

## 3. Work-rate, opposing pipe flows, and man-day crew transfers

> [!tip] Quick fact
> - **Rates add; completion times never add.** If worker $i$ completes $1$ job in $t_i$, their rate is $r_i = \frac{1}{t_i}$, and the combined rate of parallel workers is $r_{\text{net}} = \sum \pm r_i$ (positive for inflows/helpers, negative for leaks/outlets) *(Capote & Mandawe, book pp. 34-35; PDF pp. 28-29)*.
> - **"A is $p\%$ faster than B"** compares **rates**, not times: $r_A = (1 + p)r_B \implies \frac{1}{t_A} = (1 + p)\frac{1}{t_B}$, so $t_B = (1 + p)t_A$. Never write $t_A = (1 - p)t_B$.
> - In **man-day / man-hour** crew problems, the total work content $W = N_0 T_0$ (man-days) is conserved across all phases: $\sum N_k \Delta t_k = W$.
> - When a problem asks "how many **more** men must be hired", subtract the crew already on site from the total crew required for the final phase.

### 3.1 Rate additivity and percentage-faster comparisons

Why do work problems fail when students manipulate times directly? Because completion time $t$ is inversely proportional to productivity $r = W / t$. Two identical workers cut the time in half only because their **rates** double ($r + r = 2r$). Translating every statement into job-fraction per hour (or per day) turns every parallel, staged, or relative-speed work problem into a linear equation in rates.

> [!example] Worked Example 9. Percentage-Faster Relative Rates (Algebra 2 Lecture Problems, #23)
> Douglas can paint a fence $50\%$ faster than Nonoy and $20\%$ faster than Jerome. Together, the three can paint the fence in $4\text{ hours}$. How long will it take Douglas to paint the fence alone?
>
> **Basis.** Express each worker's rate in $\text{job/h}$ in terms of Douglas's rate $r_D = \frac{1}{t_D}$.
>
> **Step 1. Translate the percentage-faster comparisons into rates.**
> $$r_D = 1.50\,r_N \implies r_N = \frac{r_D}{1.5} = \frac{2}{3}r_D$$
> $$r_D = 1.20\,r_J \implies r_J = \frac{r_D}{1.2} = \frac{5}{6}r_D$$
>
> **Step 2. Equate the sum of rates to the combined rate $\frac{1}{4}\text{ job/h}$.**
> $$r_D + \frac{2}{3}r_D + \frac{5}{6}r_D = \frac{1}{4}$$
> $$\left(\frac{6 + 4 + 5}{6}\right)r_D = \frac{1}{4} \implies \frac{15}{6}r_D = \frac{5}{2}r_D = \frac{1}{4}$$
> $$r_D = \frac{1}{10}\ \text{job/h} \implies t_D = 10\text{ h}$$
> Check: $t_N = 15\text{ h}$, $t_J = 12\text{ h}$, and $\frac{1}{10} + \frac{1}{15} + \frac{1}{12} = \frac{6 + 4 + 5}{60} = \frac{15}{60} = \frac{1}{4}\text{ job/h}$.
>
> > [!success] Answer
> > $10\text{ hours}$

### 3.2 Pairwise isolation and staged worker departures

In [[Algebra and Equations]] (Worked Example 20), adding three pairwise rates gave the combined time $T_{ABC}$. To isolate a **single** worker from pairwise data, subtract the pair that excludes that worker from the triple sum: $r_A = (r_A + r_B + r_C) - (r_B + r_C)$. For staged work where a crew splits mid-job, multiply each active rate by the duration it runs and set the sum of completed job fractions equal to $1$.

> [!example] Worked Example 10. Individual Isolation from Pairwise Rates and Staged Departure (Algebra 2 Lecture Problems, #24 and #27)
> (a) Ador and Marco can finish a job in $10\text{ h}$, Ador and July in $12\text{ h}$, and Marco and July in $20\text{ h}$. How long will it take Ador alone?
> (b) Engr. Wilbert and his helper Allen can finish a job together in $3\text{ h}$. They work together for $1\text{ h}$, then Allen leaves and Engr. Wilbert finishes the rest in $8$ more hours. How long would Engr. Wilbert take alone?
>
> **Basis.** Use linear combinations of rates in (a) and fractional job conservation $\sum r_k \Delta t_k = 1$ in (b).
>
> **Step 1. Solve part (a) by halving the sum of pairwise rates and subtracting Marco + July.**
> $$r_A + r_M + r_J = \frac{1}{2}\left(\frac{1}{10} + \frac{1}{12} + \frac{1}{20}\right) = \frac{1}{2}\left(\frac{6 + 5 + 3}{60}\right) = \frac{7}{60}\ \text{job/h}$$
> $$r_A = (r_A + r_M + r_J) - (r_M + r_J) = \frac{7}{60} - \frac{1}{20} = \frac{4}{60} = \frac{1}{15}\ \text{job/h} \implies t_A = 15\text{ h}$$
>
> **Step 2. Solve part (b) by summing the two stages to $1$ full job.**
> Together for $1\text{ h}$ at combined rate $\frac{1}{3}\text{ job/h}$ completes $\frac{1}{3}$ of the job; the remaining $\frac{2}{3}$ is done by Wilbert alone in $8\text{ h}$:
> $$1\left(\frac{1}{3}\right) + 8\left(\frac{1}{t_W}\right) = 1 \implies \frac{8}{t_W} = \frac{2}{3} \implies t_W = 12\text{ h}$$
>
> > [!success] Answer
> > (a) $15\text{ hours}$; (b) $12\text{ hours}$

### 3.3 Opposing pipe flows and man-day crew transfers

In pipe-and-tank problems, an inlet pipe adds volume ($+1/t_{\text{in}}$) while an outlet pipe or leak removes volume ($-1/t_{\text{out}}$). For the tank to fill when both are open, the net rate must stay positive ($t_{\text{in}} < t_{\text{out}}$). In multi-phase construction projects, plot cumulative man-days against calendar days: each phase contributes a straight line segment whose slope is the active headcount $N_k$.

![[awp-03-work-pipes-crew.webp|480]]
*(A) Opposing inlet and outlet flow balance on a tank ($t_{\text{in}} + t_{\text{out}} = 8\text{ h}$, net fill time $5.5\text{ h}$). (B) Cumulative man-day conservation across a three-phase crew transfer meeting a $7{,}200$-man-day contract by Day $80$. Based on Algebra 2 Lecture Problems, #28, and Algebra 2 Take-Home Problems, #7.*

> [!example] Worked Example 11. Simultaneous Inlet and Outlet Pipe Systems (Algebra 2 Lecture Problems, #28, and Algebra 2 Take-Home Problems, #19)
> (a) A tank is filled through its inlet pipe and then emptied through its outlet pipe in a total of $8\text{ hours}$. When water enters through the inlet and simultaneously leaves through the outlet, the tank fills in $5\frac{1}{2}\text{ hours}$. How long does it take to fill the tank with the outlet closed?
> (b) A tank can be filled by two inlet pipes in $4\text{ h}$ and $6\text{ h}$, respectively, and emptied by a third pipe in $5\text{ h}$. In what time can an empty tank be filled if all three pipes are open?
>
> **Basis.** Assign positive signs to inlet rates and negative signs to outlet rates; keep only roots satisfying $0 < t_{\text{in}} < t_{\text{out}}$.
>
> **Step 1. Solve part (a) with $t_{\text{in}} = x$ and $t_{\text{out}} = 8 - x$.**
> $$\frac{1}{x} - \frac{1}{8 - x} = \frac{1}{5.5} = \frac{2}{11}$$
> $$\frac{(8 - x) - x}{x(8 - x)} = \frac{2}{11} \implies 11(8 - 2x) = 2x(8 - x)$$
> Divide by $2$:
> $$44 - 11x = 8x - x^2 \implies x^2 - 19x + 44 = 0$$
> $$x = \frac{19 \pm \sqrt{19^2 - 4(1)(44)}}{2} = \frac{19 \pm \sqrt{185}}{2}$$
> Since $x < 8$, reject the larger root $\frac{19 + 13.6015}{2} = 16.30\text{ h}$ and retain:
> $$t_{\text{in}} = \frac{19 - 13.6015}{2} = 2.699\text{ h} \approx 2.7\text{ h}$$
> Check: $t_{\text{out}} = 8 - 2.699 = 5.301\text{ h}$, and $\frac{1}{2.699} - \frac{1}{5.301} = 0.3705 - 0.1886 = 0.1819 \approx \frac{2}{11} = 0.1818\text{ tank/h}$.
>
> **Step 2. Solve part (b) by summing signed rates.**
> $$\frac{1}{T} = \frac{1}{4} + \frac{1}{6} - \frac{1}{5} = \frac{15 + 10 - 12}{60} = \frac{13}{60}\ \text{tank/h}$$
> $$T = \frac{60}{13} = 4\frac{8}{13}\text{ h} \approx 4.62\text{ h}$$
>
> > [!success] Answer
> > (a) $2.7\text{ hours}$; (b) $4\frac{8}{13}\text{ hours}$ ($\approx 4.62\text{ h}$)

> [!example] Worked Example 12. Multi-Phase Man-Day Crew Transfer Under Contract Deadline (Algebra 2 Take-Home Problems, #7)
> A painting job can be done by $72$ men in $100$ days. There were $80$ men at the start of the project, but after $40$ days, $30$ of them had to be transferred to another project. If the contract time is only $80$ days, how many men should be hired $20$ days after the $30$ men were transferred so the job finishes on time?
>
> **Basis.** Conserve total work $W = 72\text{ men} \times 100\text{ days} = 7{,}200\text{ man}\cdot\text{days}$ across all three phases.
>
> **Step 1. Compute work completed in Phases 1 and 2.**
> Phase 1 (Days $0$ to $40$, $80$ men): $W_1 = 80\text{ men} \times 40\text{ days} = 3{,}200\text{ man}\cdot\text{days}$
> Phase 2 (Days $40$ to $60$, $80 - 30 = 50$ men): $W_2 = 50\text{ men} \times 20\text{ days} = 1{,}000\text{ man}\cdot\text{days}$
>
> **Step 2. Find the required Phase 3 headcount for the remaining $80 - 60 = 20$ days.**
> $$W_{\text{rem}} = 7{,}200 - (3{,}200 + 1{,}000) = 3{,}000\text{ man}\cdot\text{days}$$
> $$N_3 = \frac{3{,}000\text{ man}\cdot\text{days}}{20\text{ days}} = 150\text{ men}$$
>
> **Step 3. Subtract the $50$ men still on site to get newly hired men.**
> $$N_{\text{hired}} = N_3 - 50 = 150 - 50 = 100\text{ men}$$
>
> > [!success] Answer
> > $100\text{ men}$ must be hired (bringing the final-phase crew to $150\text{ men}$).

## 4. Mixture, dilution, evaporation, and drain-and-replace mass balances

> [!tip] Quick fact
> - Every mixture problem obeys two simultaneous balances *(Capote & Mandawe, book pp. 35-36; PDF p. 29)*: **total quantity** $\sum Q_i = Q_{\text{mix}}$ and **solute quantity** $\sum c_i Q_i = c_{\text{mix}} Q_{\text{mix}}$ (keeping $c_i$ consistently in decimals or consistently in percent on both sides).
> - Assign $c = 0$ to **pure solvent/water** (dilution or evaporation, with negative $Q$ for evaporation) and $c = 1$ ($100\%$) to **pure solute**.
> - **Concentration lever rule (alligation):** When blending two streams of concentrations $c_1 < c_{\text{mix}} < c_2$, their quantities stand in inverse proportion to their concentration distances from the target: $\frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}}}{c_{\text{mix}} - c_1}$.
> - In **drain-and-replace** problems on a fixed tank volume $V$, draining $x$ removes solute at the **current** concentration $c_0$ so $c_0(V - x)$ remains before the replacement stream $c_{\text{rep}} x$ is added.

### 4.1 Conservation equations and the concentration lever rule

A mixture equation is a weighted average, identical in structure to finding the center of mass of two point masses on a balance beam. Rearranging $c_1 Q_1 + c_2 Q_2 = c_{\text{mix}}(Q_1 + Q_2)$ groups the deviations around $c_{\text{mix}}$:

$$(c_{\text{mix}} - c_1)Q_1 = (c_2 - c_{\text{mix}})Q_2 \implies \frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}}}{c_{\text{mix}} - c_1}$$

Just as a heavier weight sits closer to the fulcrum, the stream whose concentration lies closer to $c_{\text{mix}}$ must supply the larger share of the blend. On timed board exams, this lever ratio solves two-stream blending problems in seconds and doubles as an instant sanity check.

![[awp-04-mixture-alligation.webp|480]]
*(A) Concentration lever rule for blending $40\%$ and $80\%$ alcohol to $50\%$ ($10\%$ and $30\%$ lever arms yield a $3:1$ volume split). (B) Single-step drain-and-replace solute balance on a $50\text{ L}$ tank raised from $25\%$ to $50\%$ alcohol. Based on Algebra 2 Lecture Problems, #18 and #21.*

> [!example] Worked Example 13. Two-Stream Blending by Conservation and Lever Rule (Algebra 2 Lecture Problems, #17 and #18)
> (a) Two thousand kilograms of an $8\%$ alcohol solution is to be made by mixing a $14\%$ alcohol solution with a $6\%$ alcohol solution. How much of each solution is needed?
> (b) How much of a $40\%$ denatured alcohol solution should be mixed with an $80\%$ solution to produce $150\text{ L}$ of a $50\%$ solution?
>
> **Basis.** Apply the solute mass balance and verify with the concentration lever rule.
>
> **Step 1. Solve part (a) with $x =$ mass of $14\%$ solution (kg) and $2000 - x =$ mass of $6\%$ solution (kg).**
> $$0.14x + 0.06(2000 - x) = 0.08(2000)$$
> $$0.08x + 120 = 160 \implies 0.08x = 40 \implies x = 500\text{ kg}$$
> Mass of $6\%$ solution $= 2000 - 500 = 1500\text{ kg}$.
> Lever check: $\frac{m_{6\%}}{m_{14\%}} = \frac{14 - 8}{8 - 6} = \frac{6}{2} = 3:1$, matching $1500:500$.
>
> **Step 2. Solve part (b) directly via the lever ratio.**
> $$\frac{V_{40\%}}{V_{80\%}} = \frac{80\% - 50\%}{50\% - 40\%} = \frac{30}{10} = \frac{3}{1}$$
> $$V_{40\%} = \frac{3}{3 + 1}(150\text{ L}) = 112.5\text{ L}, \qquad V_{80\%} = 150 - 112.5 = 37.5\text{ L}$$
> Solute check: $0.40(112.5) + 0.80(37.5) = 45 + 30 = 75\text{ L} = 0.50(150\text{ L})$.
>
> > [!success] Answer
> > (a) $500\text{ kg}$ of $14\%$ solution and $1500\text{ kg}$ of $6\%$ solution; (b) $112.5\text{ L}$ of $40\%$ solution

### 4.2 Pure solute addition, dilution, and evaporation

Dilution (adding pure water, $c = 0$) and evaporation (removing pure water, $c = 0$ with a minus sign) leave the **absolute mass of solute unchanged**. Writing $c_1 Q_1 = c_2 Q_2$ solves dilution and evaporation in one line without extra variables. Conversely, adding pure solute ($c = 1$) leaves the **solvent** unchanged, so $(1 - c_1)Q_1 = (1 - c_2)Q_2$ works just as directly.

> [!example] Worked Example 14. Pure Solute Addition and Water Evaporation (Algebra 2 Lecture Problems, #19 and #20)
> (a) A laboratory has $24\text{ mL}$ of $78\%$ sulfuric acid solution. How many milliliters of pure sulfuric acid should be added to obtain an $85\%$ solution?[^acid-unit]
> (b) How much water must be evaporated from $10\text{ kg}$ of a $4\%$ salt solution to raise its concentration to $10\%$ salt?
>
> **Basis.** Track pure solute ($c = 1$) in (a) and conserved salt mass ($c_{\text{water}} = 0$) in (b).
>
> **Step 1. Solve part (a) with $x =$ volume of pure acid added ($\text{mL}$).**
> $$0.78(24\text{ mL}) + 1.00(x) = 0.85(24\text{ mL} + x)$$
> $$18.72 + x = 20.40 + 0.85x \implies 0.15x = 1.68 \implies x = \frac{1.68}{0.15} = 11.2\text{ mL}$$
>
> **Step 2. Solve part (b) with $w =$ mass of water evaporated ($\text{kg}$).**
> Salt mass stays constant at $0.04(10\text{ kg}) = 0.40\text{ kg}$:
> $$0.04(10\text{ kg}) = 0.10(10\text{ kg} - w) \implies 0.40 = 1.00 - 0.10w$$
> $$0.10w = 0.60 \implies w = 6\text{ kg}$$
>
> > [!success] Answer
> > (a) $11.2\text{ mL}$; (b) $6\text{ kg}$

### 4.3 Drain-and-replace balances (single and repeated cycles)

When a fixed-volume tank of capacity $V$ has $x$ liters drawn off and replaced by a stream of concentration $c_{\text{rep}}$, the total volume returns to $V$, and the single-step solute balance is:

$$c_0(V - x) + c_{\text{rep}} x = c_f V \implies x = V\frac{c_f - c_0}{c_{\text{rep}} - c_0}$$

If the same drain-and-replace cycle is repeated $n$ times with **pure solvent** ($c_{\text{rep}} = 0$), each cycle multiplies the remaining solute fraction by $\left(1 - \frac{x}{V}\right)$. Repeating $n$ times gives the geometric decay law $c_n = c_0\left(1 - \frac{x}{V}\right)^n$.

> [!example] Worked Example 15. Drain-and-Replace Tank Concentration (Algebra 2 Lecture Problems, #21)
> A car's gasoline tank contains $50\text{ L}$ of a gasoline-alcohol blend that is $25\%$ alcohol. How much of the mixture must be drawn off and replaced with pure alcohol so the tank contains a $50\%$ alcohol mixture?
>
> **Basis.** Let $x$ ($\text{L}$) be the volume drained at $25\%$ alcohol and replaced at $100\%$ alcohol, keeping total tank volume fixed at $50\text{ L}$.
>
> **Step 1. Write the alcohol balance.**
> $$0.25(50 - x) + 1.00(x) = 0.50(50)$$
> $$12.5 - 0.25x + x = 25 \implies 0.75x = 12.5$$
>
> **Step 2. Solve for $x$.**
> $$x = \frac{12.5}{0.75} = \frac{50}{3}\text{ L} \approx 16.67\text{ L}$$
> Check: $(50 - 16.67)(0.25) + 16.67(1.00) = 8.33 + 16.67 = 25.0\text{ L} = 50\% \text{ of } 50\text{ L}$.
>
> > [!success] Answer
> > $\frac{50}{3}\text{ L} \approx 16.67\text{ L}$


## 5. Uniform motion, currents, circular tracks, and piecewise kinematics

> [!tip] Quick fact
> - For constant speed, $D = vt$. When two objects move **toward each other** (or in opposite directions around a closed loop), their closing speed is $v_1 + v_2$; when one **chases** the other in the same direction, the relative catch-up speed is $|v_1 - v_2|$.
> - With a fluid current or wind speed $v_c$ and still-medium vehicle speed $v_0$, downstream/tailwind speed is $v_d = v_0 + v_c$ and upstream/headwind speed is $v_u = v_0 - v_c$. Solving for $v_0$ and $v_c$ gives $v_0 = \frac{v_d + v_u}{2}$ and $v_c = \frac{v_d - v_u}{2}$.
> - On a circular track of diameter $D$, one full lap has circumference $C = \pi D$; opposite-direction runners starting together meet every $\Delta t = \frac{\pi D}{v_1 + v_2}$.
> - Equal-distance two-speed trips obey the **harmonic mean** $v_{\text{avg}} = \frac{2v_1 v_2}{v_1 + v_2}$ (see [[Algebra and Equations]], Section 3.5); for piecewise acceleration-cruise-deceleration motion, the **area under the $v$-$t$ graph** equals total distance.

### 5.1 Currents, winds, and relative velocity

Velocity is a vector quantity. A boat or aircraft moves at its propulsion speed $v_0$ relative to the water or air, while the medium itself drifts at speed $v_c$ relative to the ground. Adding and subtracting the two measured ground speeds isolates $v_0$ and $v_c$ without needing substitution:

$$v_d = v_0 + v_c, \qquad v_u = v_0 - v_c \implies v_0 = \frac{v_d + v_u}{2}, \qquad v_c = \frac{v_d - v_u}{2}$$

Notice also that for a round trip over the same distance $d$ with current $v_c$, the total time is $T = \frac{d}{v_0 + v_c} + \frac{d}{v_0 - v_c} = \frac{2 d v_0}{v_0^2 - v_c^2}$, which is always **longer** than the still-water round-trip time $\frac{2d}{v_0}$ because the vehicle spends more time fighting the headwind than riding the tailwind.

> [!example] Worked Example 16. Headwind-Tailwind Flight and Wind-Ratio Modeling (Algebra 3 Lecture Problems, #9 and #10)
> (a) A plane takes $1\text{ h } 45\text{ min}$ to travel $420\text{ miles}$ against the wind and covers the same distance in $1\text{ h } 15\text{ min}$ with the wind. Find the speed of the plane in still air and the wind speed.
> (b) Going against the wind, a fighter jet travels $\frac{7}{8}$ as far in $1\text{ hour}$ as it does going with the wind. If the jet flies at $300\text{ mph}$ in calm air, find the velocity of the wind.
>
> **Basis.** Convert all mixed times to hours first ($1\text{ h } 45\text{ min} = 1.75\text{ h}$, $1\text{ h } 15\text{ min} = 1.25\text{ h}$), then apply $v_0 \pm v_c$.
>
> **Step 1. Solve part (a) from the two ground speeds.**
> $$v_u = \frac{420\text{ mi}}{1.75\text{ h}} = 240\text{ mph}, \qquad v_d = \frac{420\text{ mi}}{1.25\text{ h}} = 336\text{ mph}$$
> $$v_0 = \frac{336 + 240}{2} = 288\text{ mph}, \qquad v_c = \frac{336 - 240}{2} = 48\text{ mph}$$
>
> **Step 2. Solve part (b) with $v_0 = 300\text{ mph}$ and unknown wind speed $w$ ($\text{mph}$).**
> Over $1\text{ h}$, distance equals ground speed:
> $$300 - w = \frac{7}{8}(300 + w) \implies 8(300 - w) = 7(300 + w)$$
> $$2400 - 8w = 2100 + 7w \implies 15w = 300 \implies w = 20\text{ mph}$$
> Check: $\frac{300 - 20}{300 + 20} = \frac{280}{320} = \frac{7}{8}$.
>
> > [!success] Answer
> > (a) Plane speed $= 288\text{ mph}$ (wind $= 48\text{ mph}$); (b) Wind speed $= 20\text{ mph}$

### 5.2 Circular tracks, pace-difference systems, and trapezoidal velocity profiles

On a closed circular track, two runners starting at the same point and heading in opposite directions meet for the first time when the **sum of their arc lengths** equals one circumference $C = \pi D$. If they run in the **same** direction, the faster runner laps the slower runner when the **difference of their arc lengths** equals $\pi D$.

When an exam gives a piecewise motion profile (accelerate uniformly from rest at $a$, cruise at speed $v$, decelerate uniformly at $a$ to rest within total time $T$), draw the $v$-$t$ trapezoid before writing equations. The acceleration leg takes $t_1 = v / a$ and the deceleration leg takes $t_1 = v / a$. The top cruise base is $T - 2t_1$ and the bottom base is $T$. The trapezoid area equals the total distance $d$:

$$d = \frac{1}{2}\left[T + (T - 2t_1)\right]v = vT - \frac{v^2}{a}$$

![[awp-05-motion-kinematics.webp|480]]
*(A) Opposite-direction meeting on a $1.2\text{ km}$ diameter circular track ($C = \pi D = 3.77\text{ km}$, meeting at $t = 32.31\text{ min}$). (B) MRT trapezoidal velocity-time diagram with area $d = 1000\text{ m}$ over $T = 60\text{ s}$ at $a = 3.4\text{ m/s}^2$. Based on Algebra 3 Lecture Problems, #11 and #13.*

> [!example] Worked Example 17. Opposite-Direction Circular Track Meeting (Algebra 3 Lecture Problems, #11)
> Joggers Andy and Bren start from the same point and jog in opposite directions around a circular track of diameter $1.2\text{ km}$. Andy's average speed is $3\text{ kph}$ and Bren's is $4\text{ kph}$. Compute the time in minutes until they meet.
>
> **Basis.** Equate the sum of distances $(v_A + v_B)t$ to one circumference $C = \pi D$.
>
> **Step 1. Compute track circumference and closing speed.**
> $$C = \pi D = \pi(1.2\text{ km}) = 3.7699\text{ km}$$
> $$v_{\text{rel}} = 3\text{ kph} + 4\text{ kph} = 7\text{ kph}$$
>
> **Step 2. Solve for meeting time and convert hours to minutes.**
> $$t = \frac{3.7699\text{ km}}{7\text{ km/h}} = 0.53856\text{ h}$$
> $$t = 0.53856\text{ h} \times 60\frac{\text{min}}{\text{h}} = 32.31\text{ min}$$
>
> > [!success] Answer
> > $32.31\text{ min}$

> [!example] Worked Example 18. Coupled Distance-Ratio and Pace-Difference System (Algebra 3 Take-Home Problems, #25)
> Jan can walk $4\text{ km}$ in the same time it takes Papa Erl to walk $5\text{ km}$. Jan requires $3\text{ minutes}$ longer than Papa Erl to walk $1\text{ km}$. Find Jan's walking rate.[^johnson-typo]
>
> **Basis.** Equal time implies speeds stand in the same ratio as distances; pace (hours per kilometer) is the reciprocal of speed.
>
> **Step 1. Relate speeds $v_J$ and $v_E$ ($\text{km/h}$) from the equal-time condition.**
> $$\frac{4}{v_J} = \frac{5}{v_E} \implies v_E = \frac{5}{4}v_J$$
>
> **Step 2. Write the $1\text{ km}$ pace difference in hours ($3\text{ min} = \frac{3}{60}\text{ h} = \frac{1}{20}\text{ h}$).**
> $$\frac{1}{v_J} - \frac{1}{v_E} = \frac{1}{20}$$
> $$\frac{1}{v_J} - \frac{4}{5v_J} = \frac{1}{20} \implies \frac{1}{5v_J} = \frac{1}{20} \implies v_J = 4\text{ km/h}$$
> Check: $v_E = 5\text{ km/h}$; Jan's pace is $15\text{ min/km}$ and Erl's pace is $12\text{ min/km}$, a difference of $3\text{ min/km}$.
>
> > [!success] Answer
> > $4\text{ km/h}$

> [!example] Worked Example 19. Trapezoidal Acceleration-Cruise-Deceleration Profile (Algebra 3 Lecture Problems, #13)
> An MRT train travels between two terminals $1\text{ km}$ apart in a minimum time of $1\text{ minute}$. Starting from rest at the first terminal and coming to a stop at the second, it accelerates and decelerates at $3.4\text{ m/s}^2$. Determine the minimum cruise speed in $\text{kph}$.
>
> **Basis.** Convert all inputs to SI units ($d = 1000\text{ m}$, $T = 60\text{ s}$, $a = 3.4\text{ m/s}^2$) and equate the $v$-$t$ trapezoid area $vT - \frac{v^2}{a}$ to $d$.
>
> **Step 1. Form the quadratic equation in cruise speed $v$ ($\text{m/s}$).**
> $$1000 = 60v - \frac{v^2}{3.4} \implies v^2 - 204v + 3400 = 0$$
>
> **Step 2. Solve for the physically feasible root ($t_1 = v/a < T/2 = 30\text{ s}$).**
> $$v = \frac{204 \pm \sqrt{204^2 - 4(1)(3400)}}{2} = \frac{204 \pm \sqrt{28016}}{2} = \frac{204 \pm 167.380}{2}$$
> The larger root ($185.69\text{ m/s}$) would require $t_1 = 54.6\text{ s} > 30\text{ s}$. Retaining the smaller root:
> $$v = \frac{204 - 167.380}{2} = 18.310\text{ m/s}$$
>
> **Step 3. Convert $\text{m/s}$ to $\text{kph}$.**
> $$v = 18.310\text{ m/s} \times 3.6\frac{\text{kph}}{\text{m/s}} = 65.92\text{ kph} \approx 66\text{ kph}$$
>
> > [!success] Answer
> > $65.92\text{ kph}$ (board choice: $66\text{ kph}$)

## 6. Clock-hand kinematics and angular-frame modeling

> [!tip] Quick fact
> - Measure positions clockwise from $12$:00 in **minute spaces** ($60\text{ spaces} = 360^\circ$, so $1\text{ space} = 6^\circ$) *(Capote & Mandawe, book pp. 36-38; PDF p. 30)*.
> - At $x$ minutes after $H$:00 ($0 \le x < 60$), the minute hand sits at $M(x) = x\text{ spaces}$ ($6x^\circ$) and the hour hand sits at $H(x) = 5H + \frac{x}{12}\text{ spaces}$ ($30H + 0.5x$ degrees).
> - Because the minute hand gains $\frac{11}{12}\text{ space/min}$ ($5.5^\circ/\text{min}$) on the hour hand, every standard fixed-separation alignment (coincident, opposite, perpendicular, or angle $\theta$) has **denominator $11$**: $x = \frac{12}{11}(5H \pm \Delta)$, where $\Delta = \theta^\circ / 6^\circ$.
> - Because **bisector** and **hand-swap** conditions add the two hand motions ($x + \frac{x}{12} = \frac{13}{12}x$), they always produce **denominator $13$**.

### 6.1 Standard relative-rate alignments (denominator 11)

In [[Algebra and Equations]] (Section 3.4), we used minute-space coordinates for one opposite-hand and one $60^\circ$ alignment. Viewing the clock as a circular track with two runners makes every alignment transparent: the hour hand starts with a head start of $5H$ spaces and moves at $\frac{1}{12}\text{ space/min}$, while the minute hand starts at $0$ and moves at $1\text{ space/min}$. Their signed separation is:

$$M(x) - H(x) = \frac{11}{12}x - 5H$$

Setting $M(x) - H(x) = \pm\Delta$ (or $\pm\Delta \pm 60$ if wrapping past $12$:00) gives all valid times in the hour $0 < x < 60$:
- **Together ($\Delta = 0$):** $x = \frac{60H}{11}$ (occurs $11$ times per $12$ hours; the $11$:00-$12$:00 coincidence lands exactly at $12$:00).
- **Opposite ($\Delta = 30$):** $x = \frac{12}{11}(5H \pm 30)$, picking $+$ for $H < 6$ and $-$ for $H \ge 6$ (occurs $11$ times per $12$ hours; the $5$:00-$6$:00 opposition lands exactly at $6$:00).
- **Perpendicular ($\Delta = 15$):** $x = \frac{12}{11}(5H \pm 15)$ (occurs $22$ times per $12$ hours, twice in most hours, once each around $3$:00 and $9$:00).

> [!example] Worked Example 20. General Angle, Opposition, and Perpendicular Alignments (Algebra 3 Lecture Problems, #1, #2, and #3)
> Find the time:
> (a) After $2$:00 when the hands are $150^\circ$ apart for the first time.
> (b) Between $9$:00 and $10$:00 when the hands are directly opposite each other.
> (c) After $7$:00 when the hands are perpendicular for the first time and for the second time.
>
> **Basis.** Convert target angles to minute spaces ($\Delta = \theta^\circ / 6^\circ$) and apply $\left|x - \left(5H + \frac{x}{12}\right)\right| = \Delta$ with $0 < x < 60$.
>
> **Step 1. Solve part (a): $H = 2$ ($5H = 10$ spaces), $\Delta = 150^\circ / 6^\circ = 25$ spaces.**
> Because $5H = 10 < 25$, the hour hand cannot lead by $25$ spaces before overtaking. The minute hand must overtake and lead by $25$ spaces:
> $$x - \left(10 + \frac{x}{12}\right) = 25 \implies \frac{11}{12}x = 35 \implies x = \frac{420}{11} = 38.18\text{ min}$$
>
> **Step 2. Solve part (b): $H = 9$ ($5H = 45$ spaces), $\Delta = 30$ spaces.**
> With the hour hand ahead by $30$ spaces:
> $$\left(45 + \frac{x}{12}\right) - x = 30 \implies \frac{11}{12}x = 15 \implies x = \frac{180}{11} = 16.36\text{ min}$$
>
> **Step 3. Solve part (c): $H = 7$ ($5H = 35$ spaces), $\Delta = 15$ spaces.**
> First time (hour hand ahead by $15$ spaces):
> $$\left(35 + \frac{x}{12}\right) - x = 15 \implies \frac{11}{12}x = 20 \implies x_1 = \frac{240}{11} = 21.82\text{ min}$$
> Second time (minute hand ahead by $15$ spaces):
> $$x - \left(35 + \frac{x}{12}\right) = 15 \implies \frac{11}{12}x = 50 \implies x_2 = \frac{600}{11} = 54.55\text{ min}$$
>
> > [!success] Answer
> > (a) $2:38.18$; (b) $9:16.36$; (c) First time $7:21.82$, second time $7:54.55$

### 6.2 Shifted-time clock conditions and angle-bisector symmetry (denominator 13)

Harder board items compare hand positions at **two different times** (for example, the minute hand $3$ minutes from now versus the hour hand $9$ minutes ago) or require a fixed dial mark to **bisect** the angle between the two hands.[^clock-past9]

In shifted-time problems, simply evaluate the position functions at the stated shifted arguments: $M(x + \delta_1) = x + \delta_1$ and $H(x + \delta_2) = 5H + \frac{x + \delta_2}{12}$.

In angle-bisector problems, if a fixed dial ray at $B$ minute spaces lies midway between the hour hand and the minute hand, their distances from $B$ are equal:

$$B - H(x) = M(x) - B \implies H(x) + M(x) = 2B$$

Because $H(x)$ and $M(x)$ are **added** rather than subtracted, their rates combine to $1 + \frac{1}{12} = \frac{13}{12}$, which produces denominator $13$.

![[awp-06-clock-bisector-shift.webp|480]]
*(A) Angle between hands bisected by the $3$ o'clock ray ($15$ spaces) at $2:18\frac{6}{13}$, with equal angles $\alpha = 20.77^\circ$ on both sides. (B) Shifted-time opposition at $3:45$, where $M(t+3)$ at $48$ spaces sits $180^\circ$ opposite $H(t-9)$ at $18$ spaces. Based on Algebra 3 Lecture Problems, #7 and #8.*

> [!example] Worked Example 21. Symmetric Future-vs-Present and Shifted-Time Clock Conditions (Algebra 3 Lecture Problems, #5 and #7)
> (a) The time is past $2$:00. In $10\text{ minutes}$, the minute hand will be as much ahead of the hour hand as it is now behind it. What time is it?
> (b) It is now past $3$:00 in the afternoon. The minute hand $3\text{ minutes}$ from now will be directly opposite the hour hand $9\text{ minutes}$ ago. What time is it?
>
> **Basis.** Evaluate $M(t)$ and $H(t)$ directly at the shifted time arguments $x + \delta$.
>
> **Step 1. Solve part (a) ($H = 2$, $5H = 10$ spaces).**
> Gap behind now: $\left(10 + \frac{x}{12}\right) - x = 10 - \frac{11}{12}x$.
> Gap ahead at $x + 10$: $(x + 10) - \left(10 + \frac{x + 10}{12}\right) = \frac{11}{12}(x + 10) - 10$.
> Equate both gaps:
> $$10 - \frac{11}{12}x = \frac{11}{12}x + \frac{110}{12} - 10$$
> $$20 - \frac{110}{12} = \frac{22}{12}x \implies 240 - 110 = 22x \implies x = \frac{130}{22} = \frac{65}{11} = 5.909\text{ min}$$
>
> **Step 2. Solve part (b) ($H = 3$, $5H = 15$ spaces).**
> Minute hand $3\text{ min}$ from now: $M(x + 3) = x + 3$.
> Hour hand $9\text{ min}$ ago: $H(x - 9) = 15 + \frac{x - 9}{12}$.
> Directly opposite ($M$ ahead by $30$ spaces):
> $$(x + 3) - \left(15 + \frac{x - 9}{12}\right) = 30$$
> $$\frac{11}{12}x - 12 + \frac{9}{12} = 30 \implies \frac{11}{12}x = 42 - \frac{3}{4} = \frac{165}{4}$$
> $$x = \frac{165}{4} \times \frac{12}{11} = 15 \times 3 = 45\text{ min}$$
> Check: At $3:45$, $M(3:48) = 48$ spaces and $H(3:36) = 15 + 3 = 18$ spaces; $48 - 18 = 30$ spaces ($180^\circ$).
>
> > [!success] Answer
> > (a) $2:05.909$; (b) $3:45$

> [!example] Worked Example 22. Angle Bisected by a Fixed Dial Mark (Algebra 3 Lecture Problems, #8)
> What time between $2$:00 and $3$:00 will the angle between the hands of the clock be bisected by the line connecting the center of the clock and the $3$ o'clock mark?
>
> **Basis.** Between $2$:00 and $3$:00, the hour hand sits above the $3$ o'clock mark ($15$ spaces) at $10 + \frac{x}{12}$, so the minute hand must sit symmetrically below it at $x > 15$.
>
> **Step 1. Equate the distances from the $3$ o'clock mark ($B = 15$ spaces).**
> $$15 - \left(10 + \frac{x}{12}\right) = x - 15$$
> $$5 - \frac{x}{12} = x - 15 \implies 20 = \frac{13}{12}x$$
>
> **Step 2. Solve for $x$.**
> $$x = \frac{240}{13} = 18\frac{6}{13}\text{ min} \approx 18.46\text{ min}$$
> Check: $H = 10 + \frac{20}{13} = 11\frac{7}{13}$ spaces ($3\frac{6}{13}$ spaces before $15$); $M = 18\frac{6}{13}$ spaces ($3\frac{6}{13}$ spaces past $15$).
>
> > [!success] Answer
> > $2:18\frac{6}{13}$

## 7. Commercial pricing, sequential markups, and applied ratio models

> [!tip] Quick fact
> - **Anchor every percentage to its exact base** *(Capote & Mandawe, book p. 41; PDF p. 32)*: unless stated otherwise, **profit or loss** is a percentage of **cost (capital)** $C$, while **discount** is a percentage of **marked (list) price** $M$: $C(1 + p) = M(1 - d)$.
> - **Sequential markups or discounts multiply, never add:** a $+40\%$ markup followed by a $+20\%$ markup yields $1.40 \times 1.20 = 1.68$ (a $+68\%$ net gain, not $+60\%$).
> - **After-tax profit margin:** $\text{PAT} = (\text{Gross Margin} - \text{Operating Expenses})(1 - \text{Tax Rate})$, all expressed consistently as fractions of sales.
> - **Discrete trip/batch counts** require the **ceiling function** $\lceil N / k \rceil$: you cannot make $0.667$ of a physical trip.

### 7.1 Sequential pricing chains and base-of-percentage discipline

Every pricing error on the board exam comes from applying a percentage to the wrong base. Writing each transaction as a clean multiplicative factor keeps the base explicit: a $+p$ profit multiplies by $(1 + p)$, a $-L$ loss multiplies by $(1 - L)$, and a $-d$ discount multiplies the marked price $M$ by $(1 - d)$.

![[awp-07-pricing-chain.webp|480]]
*(A) Multiplicative markup chain showing why $+40\%$ followed by $+20\%$ produces a $+68\%$ net spread (PHP $2{,}856$ on a PHP $4{,}200$ cost). (B) Anchoring the marked price ($M = \text{PHP } 30{,}000$) from a mistaken $150\%$ sale before applying the intended $20\%$ discount (PHP $24{,}000$). Based on Algebra 3 Take-Home Problems, #15, and Algebra 3 Lecture Problems, #22.*

> [!example] Worked Example 23. Sequential Profit Chain and Pricing Mistake Recovery (Algebra 3 Take-Home Problems, #15, and Algebra 3 Lecture Problems, #22)
> (a) Jojo bought a second-hand VCR and sold it to Rudy at a $40\%$ profit. Rudy then sold it to Noel at a $20\%$ profit. If Noel paid PHP $2{,}856$ more than Jojo paid, how much did Jojo pay?
> (b) Freddie sold an item by mistake at $150\%$ of its marked price instead of discounting the marked price by $20\%$. If he sold it for PHP $45{,}000$, what was the intended selling price?
>
> **Basis.** Chain multiplicative factors from the initial cost $C$ in (a), and recover the marked price $M$ first in (b).
>
> **Step 1. Solve part (a) with $C =$ Jojo's purchase cost (PHP).**
> Rudy's price $= 1.40\,C$; Noel's price $= 1.20(1.40\,C) = 1.68\,C$.
> $$1.68\,C - C = \text{PHP } 2{,}856 \implies 0.68\,C = \text{PHP } 2{,}856$$
> $$C = \frac{2856}{0.68} = \text{PHP } 4{,}200$$
> Check: $4200 \to 5880 \to 7056$, and $7056 - 4200 = \text{PHP } 2{,}856$.
>
> **Step 2. Solve part (b) by anchoring marked price $M$ (PHP).**
> $$1.50\,M = \text{PHP } 45{,}000 \implies M = \frac{45000}{1.50} = \text{PHP } 30{,}000$$
> Intended price at $20\%$ discount:
> $$P_{\text{intended}} = (1 - 0.20)M = 0.80(\text{PHP } 30{,}000) = \text{PHP } 24{,}000$$
>
> > [!success] Answer
> > (a) $\text{PHP } 4{,}200$; (b) $\text{PHP } 24{,}000$

> [!example] Worked Example 24. Loss-to-Gain Cost Anchor and After-Tax Profit Margin (Algebra 3 Take-Home Problems, #19 and #14)
> (a) A man sold a watch for PHP $3{,}500$ at a $30\%$ loss on the cost price. Find the corresponding percent gain or loss if he had sold it for PHP $5{,}050$.
> (b) A corporation's gross margin is $45\%$ of sales, operating expenses are $15\%$ of sales, and its corporate tax rate is $40\%$. What percent of sales is its profit after taxes?
>
> **Basis.** Recover the true cost $C$ from the $30\%$ loss in (a), and apply tax strictly to pre-tax earnings (gross margin minus operating expenses) in (b).
>
> **Step 1. Solve part (a).**
> $$(1 - 0.30)C = \text{PHP } 3{,}500 \implies 0.70\,C = 3500 \implies C = \text{PHP } 5{,}000$$
> At a selling price of PHP $5{,}050$:
> $$\%\text{Gain} = \frac{5050 - 5000}{5000} \times 100\% = \frac{50}{5000} \times 100\% = +1\%\text{ gain}$$
>
> **Step 2. Solve part (b) per $100\%$ of sales $S$.**
> $$\text{Earnings before tax} = 45\% - 15\% = 30\%\text{ of sales}$$
> $$\text{Profit after tax} = (1 - 0.40)(30\%) = 0.60(30\%) = 18\%\text{ of sales}$$
>
> > [!success] Answer
> > (a) $1\%$ gain; (b) $18\%$ of sales

### 7.2 Coin systems and applied discrete/ratio models

Board exams frequently close the algebra section with short modeling checks on US coin denominations (penny $= 1\text{ cent}$, nickel $= 5\text{ cents}$, dime $= 10\text{ cents}$, quarter $= 25\text{ cents}$), fractional group sharing, wage-rate ratios, and integer trip counts. Convert every monetary sum to the smallest unit (cents) to avoid decimals, and always inspect whether the physical quantity must be rounded **up** to an integer.

> [!example] Worked Example 25. Coin System and Applied Discrete-Ratio Models (Algebra 3 Lecture Problems, #18, #26, #27, and #28)
> (a) Christian has nickels, dimes, and pennies totaling $64\text{ cents}$. There are $2$ more nickels than dimes and $3$ times as many pennies as dimes. How many pennies does he have?
> (b) Guests at a banquet shared dishes so that every $2$ guests shared a rice dish, every $3$ shared a broth dish, and every $4$ shared a meat dish, for $78$ dishes in all. How many guests were there?
> (c) The daily wages of a Mechanical Engineer (ME) and a Certified Plant Mechanic (CPM) are in the ratio $2:1$. The ME works $8\text{ h/day}$ while the CPM works $6\text{ h/day}$. Find the ratio of their hourly wages.
> (d) Justine must fetch $50$ cans of milk from a store and can carry at most $3$ cans per trip. How many trips must he make?
>
> **Basis.** Express all quantities in a single reference unit and enforce physical integrality on discrete trips.
>
> **Step 1. Solve part (a) in cents with $d =$ number of dimes.**
> Nickels $= d + 2$, pennies $= 3d$:
> $$5(d + 2) + 10(d) + 1(3d) = 64 \implies 18d + 10 = 64 \implies 18d = 54 \implies d = 3$$
> $$\text{Pennies} = 3d = 3(3) = 9$$
>
> **Step 2. Solve part (b) with $g =$ number of guests.**
> $$\frac{g}{2} + \frac{g}{3} + \frac{g}{4} = 78 \implies \frac{6 + 4 + 3}{12}g = 78 \implies \frac{13}{12}g = 78 \implies g = 72\text{ guests}$$
>
> **Step 3. Solve part (c) by dividing daily wage ratio by daily hours.**
> $$\frac{w_{\text{ME}}}{w_{\text{CPM}}} = \frac{2 / 8\text{ h}}{1 / 6\text{ h}} = \frac{1/4}{1/6} = \frac{6}{4} = \frac{3}{2} \quad (3:2)$$
>
> **Step 4. Solve part (d) using the ceiling function.**
> $$\text{Trips} = \left\lceil \frac{50\text{ cans}}{3\text{ cans/trip}} \right\rceil = \lceil 16.667 \rceil = 17\text{ trips}$$
> Sixteen trips carry only $48$ cans. The remaining $2$ cans require a $17\text{th}$ trip.
>
> > [!success] Answer
> > (a) $9$ pennies; (b) $72$ guests; (c) $3:2$; (d) $17$ trips

## 8. Self-checks

> [!question]- 1. Why does reversing the digits of a three-digit number $100h + 10t + u$ always produce a difference divisible by $99$, regardless of the middle digit $t$?
> > [!success]- Answer
> > In the reversal $100u + 10t + h$, the tens digit $t$ stays in the tens place and cancels out upon subtraction: $(100h + 10t + u) - (100u + 10t + h) = 99(h - u)$.

> [!question]- 2. In a Diophantine problem with $5A + 2B = 20$ and $A + B + C = 24$, why are $(A, B, C) = (0, 10, 14)$ and $(4, 0, 20)$ rejected when the prompt states "three types of screws were bought"?
> > [!success]- Answer
> > Buying all three types requires strictly positive integer counts ($A \ge 1$, $B \ge 1$, $C \ge 1$). Both $(0, 10, 14)$ and $(4, 0, 20)$ set one screw type to zero. Only $(2, 5, 17)$ remains valid.

> [!question]- 3. Suppose a family has $2$ parents and $4$ children. If the sum of all $6$ ages is $110$ today, what was the sum of their ages $5$ years ago?
> > [!success]- Answer
> > Each of the $6$ people was $5$ years younger, so the sum drops by $6 \times 5 = 30$ years: $110 - 30 = 80$ years (not $110 - 5$).

> [!question]- 4. Worker A is $50\%$ faster than Worker B, and Worker B finishes a job alone in $15\text{ hours}$. Why is Worker A's time $10\text{ hours}$ and not $7.5\text{ hours}$?
> > [!success]- Answer
> > "$50\%$ faster" multiplies the **rate** by $1.50$: $r_A = 1.50\,r_B = 1.50\left(\frac{1}{15}\right) = \frac{1}{10}\text{ job/h}$, so $t_A = 10\text{ h}$. Taking $50\%$ off the time ($7.5\text{ h}$) would correspond to $100\%$ faster ($r_A = 2\,r_B$).

> [!question]- 5. A $40\text{ L}$ tank contains $30\%$ antifreeze. You drain $10\text{ L}$ and refill with pure water ($0\%$), then repeat the exact same $10\text{ L}$ drain-and-refill a second time. What is the final antifreeze percentage?
> > [!success]- Answer
> > Each cycle retains $1 - \frac{10}{40} = \frac{3}{4}$ of the remaining antifreeze. After two cycles, $c_2 = 30\% \times \left(\frac{3}{4}\right)^2 = 30\% \times \frac{9}{16} = 16.875\%$.

> [!question]- 6. A boat can travel $20\text{ kph}$ in still water. Does a round trip of $60\text{ km}$ upstream and $60\text{ km}$ downstream on a $4\text{ kph}$ river take the same time as a $120\text{ km}$ trip on a still lake?
> > [!success]- Answer
> > No, the river round trip always takes longer. On the lake, $T_0 = \frac{120}{20} = 6.00\text{ h}$. On the river, $T = \frac{60}{24} + \frac{60}{16} = 2.50 + 3.75 = 6.25\text{ h}$ because the boat spends more time moving at the slower upstream speed ($16\text{ kph}$) than at the faster downstream speed ($24\text{ kph}$).

> [!question]- 7. Why do standard clock-hand alignment problems (coincident, opposite, perpendicular) produce fractions with denominator $11$, whereas angle-bisector problems produce denominator $13$?
> > [!success]- Answer
> > Fixed-separation alignments equate the **difference** of hand motions, which yields coefficient $1 - \frac{1}{12} = \frac{11}{12}$ (denominator $11$). Angle-bisector problems equate equal distances on opposite sides of a fixed ray, which **adds** the two hand motions to give $1 + \frac{1}{12} = \frac{13}{12}$ (denominator $13$).

> [!question]- 8. A retailer marks an item up by $25\%$ and later offers a $25\%$ discount on the marked price. Does the retailer break even?
> > [!success]- Answer
> > No. The net multiplier is $(1 + 0.25)(1 - 0.25) = 1.25 \times 0.75 = 0.9375$, which is a $6.25\%$ loss on the original cost because the $25\%$ discount is taken on the higher marked price.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Age Systems and Relative-Age Clauses
- **Spot it:** Two or more time markers ("$6$ years ago", "$4$ years hence"), group age sums, or nested clauses ("as old as ... was when ...").
- **3-Minute Steps:**
  1. Anchor every variable at present age ($t = 0$); for groups of $n$ people, shift the group sum by $\pm n k$.
  2. For nested clauses ("when $M$ was as old as $A$ is now"), set the past shift to the invariant gap $k = M - A$ and write Ann's past age as $A - k = 2A - M$.
  3. Check the main verb: "**was**" puts $A$ on the left; "**is**" puts $M$ on the left.
- **Traps & conventions:** Forgetting to multiply the time shift by the number of people $n$ in a group sum; confusing "was" and "is" in the Mary-and-Ann template.
- **Sanity check:** Recompute the age difference $\Delta = M - A$ at every stated time; it must remain identical.

### Pattern 2: Work Rates, Opposing Pipes, and Crew Transfers
- **Spot it:** Joint completion times, "$p\%$ faster", inlet/outlet pipes, or mid-project crew transfers under a contract deadline.
- **3-Minute Steps:**
  1. Convert individual times to rates $r_i = 1/t_i$ (positive for inlets/helpers, negative for leaks/outlets) and translate "$p\%$ faster" as $r_A = (1 + p)r_B$.
  2. For pairwise rates, take half the triple sum to get $r_A + r_B + r_C$, then subtract the pair excluding the target worker.
  3. For crew transfers, compute total man-days $W = N_0 T_0$, subtract completed phases $\sum N_k \Delta t_k$, divide remaining man-days by remaining days to get $N_{\text{req}}$, and subtract on-site workers if asked how many to **hire**.
- **Traps & conventions:** Subtracting $p\%$ from completion time instead of multiplying rate by $(1 + p)$; reporting total required crew $N_{\text{req}}$ instead of newly hired men $N_{\text{req}} - N_{\text{on-site}}$.
- **Sanity check:** Parallel work time must be strictly shorter than the fastest helper's solo time; with an outlet open, net fill time must be longer than inlet-only fill time.

### Pattern 3: Mixtures, Evaporation, and Drain-and-Replace
- **Spot it:** Blending two concentrations, adding pure solute, evaporating water, or draining and refilling a fixed-volume tank.
- **3-Minute Steps:**
  1. Two-stream blending: use the lever rule $\frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}}}{c_{\text{mix}} - c_1}$ to split total quantity immediately.
  2. Dilution/evaporation: equate initial and final solute directly ($c_1 Q_1 = c_2 Q_2$); for pure solute addition, equate solvent $(1 - c_1)Q_1 = (1 - c_2)Q_2$.
  3. Drain-and-replace: write $c_0(V - x) + c_{\text{rep}} x = c_f V$ for one cycle, or $c_n = c_0(1 - x/V)^n$ for $n$ pure-solvent cycles.
- **Traps & conventions:** Treating evaporated water as $c = 1$ instead of $c = 0$; forgetting to subtract $x$ from $V$ before adding the replacement stream.
- **Sanity check:** $c_{\text{mix}}$ must lie strictly between $c_1$ and $c_2$, and the larger quantity must belong to the stream closer to $c_{\text{mix}}$.

### Pattern 4: Motion, Currents, Circular Tracks, and Trapezoidal Profiles
- **Spot it:** Upstream/downstream boat or plane trips, circular tracks, pace differences, or MRT acceleration-cruise-deceleration times.
- **3-Minute Steps:**
  1. Currents/winds: compute $v_u = d/t_u$ and $v_d = d/t_d$, then $v_0 = \frac{v_d + v_u}{2}$ and $v_c = \frac{v_d - v_u}{2}$.
  2. Circular track: compute $C = \pi D$; divide by $v_1 + v_2$ (opposite) or $|v_1 - v_2|$ (same direction).
  3. Trapezoidal $v$-$t$ profile: convert to SI ($\text{m}$, $\text{s}$, $\text{m/s}^2$) and solve $vT - \frac{v^2}{a} = d$, keeping the smaller root with $v/a < T/2$.
- **Traps & conventions:** Mixing minutes and hours without converting ($3\text{ min} = \frac{1}{20}\text{ h}$); using diameter $D$ instead of circumference $\pi D$ on a circular track; keeping the unphysical larger quadratic root in the MRT trapezoid.
- **Sanity check:** $v_0 > v_c$ must hold for upstream travel; harmonic mean $\frac{2v_1 v_2}{v_1 + v_2}$ must stay below $\frac{v_1 + v_2}{2}$.

### Pattern 5: Clock Alignments, Shifted Times, and Bisectors
- **Spot it:** Time after $H$:00 for a given angle, "in $k$ minutes ... $m$ minutes ago", or "bisected by the $B$ o'clock mark".
- **3-Minute Steps:**
  1. Write $M(t) = t$ and $H(t) = 5H + \frac{t}{12}$ in minute spaces ($\Delta = \theta^\circ / 6^\circ$).
  2. Standard separation: solve $\left|x - \left(5H + \frac{x}{12}\right)\right| = \Delta \implies x = \frac{12}{11}(5H \pm \Delta)$, checking $0 < x < 60$.
  3. Shifted time: plug $x + \delta_1$ into $M$ and $x + \delta_2$ into $H$; bisector at mark $B$ ($5 \times \text{hour mark}$): solve $H(x) + M(x) = 2B$ (denominator $13$).
- **Traps & conventions:** Picking the wrong sign for "first time" vs. "second time"; dividing by $11$ instead of $13$ on an angle-bisector problem.
- **Sanity check:** Sketch a quick clock dial to confirm which hand is clockwise ahead and that $0 < x < 60$.

### Pattern 6: Commercial Pricing, Digits, and Diophantine Systems
- **Spot it:** Sequential markups/discounts, loss-to-gain cost recovery, digit reversals, or $3$-item integer purchase totals.
- **3-Minute Steps:**
  1. Pricing: chain factors $(1 + p_1)(1 + p_2)$ on cost $C$, or anchor marked price $M$ first before applying $(1 - d)$.
  2. Digits/fractions: write $100h + 10t + u$ (reversal change $= 99(h - u)$) and cross-multiply perturbed fractions.
  3. Diophantine: eliminate one variable, divide out the GCF, and test integer candidates inside $A, B, C \ge 1$.
- **Traps & conventions:** Adding sequential percentages ($40\% + 20\% = 60\%$ instead of $68\%$); applying tax to gross margin before subtracting operating expenses; accepting a zero count when the problem states all three types were bought.
- **Sanity check:** Plug the integer solution back into both total count and total cost equations.

## Appendix A. Formula sheet

| Category | Governing Formula | Symbols and Units |
|---|---|---|
| **3-Digit Reversal** | $(100h + 10t + u) - (100u + 10t + h) = 99(h - u)$ | $h \in \{1 \dots 9\},\ t, u \in \{0 \dots 9\}$ |
| **Linear Diophantine** | $A = A_0 + bk,\quad B = B_0 - ak$ | $aA + bB = c,\ \gcd(a, b) = 1,\ k \in \mathbb{Z}$ |
| **Age Invariance** | $A(t) - B(t) = A(0) - B(0) = \Delta$ | Ages and time shift $t$ in years |
| **Group Age Shift** | $S(t) = S(0) + n t$ | $n =$ group headcount, $t$ in years |
| **Parallel / Pipe Rates** | $\frac{1}{T} = \sum \frac{1}{t_{\text{in}}} - \sum \frac{1}{t_{\text{out}}}$ | Times $t_i, T$ in same unit (h or d) |
| **Percent-Faster Rate** | $r_A = (1 + p)r_B \implies t_B = (1 + p)t_A$ | $p =$ decimal rate increase |
| **Man-Day Balance** | $W = N_0 T_0 = \sum N_k \Delta t_k$ | $W$ in $\text{man}\cdot\text{days}$ (or $\text{man}\cdot\text{h}$) |
| **Mixture Conservation** | $\sum Q_i = Q_{\text{mix}},\quad \sum c_i Q_i = c_{\text{mix}} Q_{\text{mix}}$ | $Q_i$ in kg or L; $c_i$ decimal fraction |
| **Concentration Lever** | $\frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}}}{c_{\text{mix}} - c_1}$ | $c_1 < c_{\text{mix}} < c_2$ |
| **Drain-and-Replace** | $c_0(V - x) + c_{\text{rep}} x = c_f V;\quad c_n = c_0\left(1 - \frac{x}{V}\right)^n$ | Single step ($c_{\text{rep}}$); $n$ steps ($c_{\text{rep}} = 0$) |
| **Current / Wind Speeds** | $v_0 = \frac{v_d + v_u}{2},\quad v_c = \frac{v_d - v_u}{2}$ | $v_d = v_0 + v_c,\ v_u = v_0 - v_c$ |
| **Circular Track Meet** | $t_{\text{opp}} = \frac{\pi D}{v_1 + v_2},\quad t_{\text{same}} = \frac{\pi D}{|v_1 - v_2|}$ | $D =$ track diameter, $C = \pi D$ |
| **Trapezoidal Motion** | $d = vT - \frac{v^2}{a}$ | $d$ (m), $v$ (m/s), $T$ (s), $a$ ($\text{m/s}^2$) |
| **Clock Alignment** | $x = \frac{12}{11}(5H \pm \Delta),\quad \Delta = \frac{\theta^\circ}{6^\circ}$ | $x$ min after $H$:00 ($0 < x < 60$) |
| **Clock Bisector** | $\left(5H + \frac{x}{12}\right) + x = 2B \implies x = \frac{12}{13}(2B - 5H)$ | $B =$ bisector mark in minute spaces |
| **Pricing & Margin** | $C(1 + p) = M(1 - d);\quad \text{PAT} = (\text{GM} - \text{OpEx})(1 - \tau)$ | $C$ cost, $M$ marked price, $\tau$ tax rate |

## Appendix B. Board traps

1. **Boundary zero counts in Diophantine problems:** When a problem says "three types were bought", enforce $A, B, C \ge 1$ and reject solutions like $(0, 10, 14)$ *(Section 1.3; Worked Example 4)*.
2. **Shifting a group age sum by $k$ instead of $nk$:** Five years ago, a group of $n$ children had a combined age $5n$ years smaller, not $5$ years smaller *(Section 2.3; Worked Example 7)*.
3. **Verb-tense slip in relative-age clauses:** "Mary **was** twice as old..." sets $A = 2(2A - 24)$ ($A = 16$), whereas "Mary **is** twice as old..." sets $24 = 2(2A - 24)$ ($A = 18$) *(Section 2.2; Worked Example 6)*.
4. **Applying "$p\%$ faster" to time instead of rate:** "$50\%$ faster" means $r_A = 1.50\,r_B$ ($t_B = 1.50\,t_A$), never $t_A = 0.50\,t_B$ *(Section 3.1; Worked Example 9)*.
5. **Reporting total Phase-3 crew instead of newly hired workers:** When $50$ men remain on site and $150$ men are needed for the final stretch, hire $150 - 50 = 100$ men, not $150$ *(Section 3.3; Worked Example 12)*.
6. **Sign error on outlet pipes:** Outlet or leak rates are **subtracted** from inlet rates ($\frac{1}{t_{\text{in}}} - \frac{1}{t_{\text{out}}}$), and the tank fills only if $t_{\text{in}} < t_{\text{out}}$ *(Section 3.3; Worked Example 11)*.
7. **Mixing decimal and percent units in mixture balances:** Keep all concentrations as decimals (or all as percents) on both sides; assign $c = 0$ to water and $c = 1$ to pure solute *(Section 4.1-4.2; Worked Examples 13-14)*.
8. **Forgetting to deduct drained volume in drain-and-replace:** Draining $x$ removes $c_0 x$ of solute, leaving $c_0(V - x)$ before adding $c_{\text{rep}} x$; writing $c_0 V + c_{\text{rep}} x = c_f V$ violates tank capacity *(Section 4.3; Worked Example 15)*.
9. **Using track diameter instead of circumference:** One full lap around a circular field of diameter $D$ is $C = \pi D$, not $D$ *(Section 5.2; Worked Example 17)*.
10. **Selecting the unphysical larger quadratic root in trapezoidal kinematics:** In $v^2 - aTv + ad = 0$, the larger root gives $t_1 = v/a > T/2$, which exceeds half the trip duration; always take the smaller root *(Section 5.2; Worked Example 19)*.
11. **Using denominator $11$ on a clock angle-bisector problem:** Standard alignments subtract hand rates ($\frac{11}{12}$), while bisector symmetry adds hand rates ($\frac{13}{12}$) and leads to denominator $13$ *(Section 6.2; Worked Example 22)*.
12. **Adding sequential markup or discount percentages:** $+40\%$ followed by $+20\%$ compounds to $1.40 \times 1.20 = 1.68$ ($+68\%$), not $+60\%$ *(Section 7.1; Worked Example 23)*.
13. **Applying corporate tax before subtracting operating expenses:** Tax applies to earnings before tax ($\text{Gross Margin} - \text{OpEx}$), not to gross margin alone *(Section 7.1; Worked Example 24)*.
14. **Leaving discrete trip counts unrounded or rounded down:** Carrying $50$ cans at $3$ cans per trip requires $\lceil 50/3 \rceil = 17$ trips, never $16$ or $16.67$ *(Section 7.2; Worked Example 25)*.

## Appendix C. Source index

**Capote & Mandawe, *Engineering Mathematics & Sciences*, Ch. 1: Algebra (PDF pp. 27-33 / Book pp. 32-44)**

| PDF Page | Book Pages | Source Content | Where Covered in Pack |
|---|---|---|---|
| 27 | 31-32 | Variation, Inequalities; Age time modifiers | Section 2 (variation/inequalities in [[Algebra and Equations]]) |
| 28 | 33-34 | Age present-anchor rule; Work Cases 1-3 | Sections 2.1, 3.1 (Kim & Kevin and A/B/C in [[Algebra and Equations]]) |
| 29 | 35-36 | Work pairwise solution; Mixture balance; Clock intro | Sections 3.2, 4.1, 6.1 |
| 30 | 37-38 | Clock hand travel ($x, x/12, 60x$); Rate formula | Sections 5.1, 6.1 |
| 31 | 39-40 | Train accident delay derivation | Referenced via [[Algebra and Equations]] (Section 3.5) |
| 32 | 41-42 | Cost/profit/discount relation; Digit representation | Sections 1.1, 7.1 |
| 33 | 43-44 | Fraction and Diophantine equation structure | Sections 1.2, 1.3 |

**Algebra 2 Lecture Problems (#10-#28) and Take-Home Problems (Selected)**

| Item | Topic | Where Covered in Pack |
|---|---|---|
| Lec #1-#9 | Binomial expansion | Skipped (covered in [[Algebra and Equations]], Section 1.4) |
| Lec #10 | Darwin & Linda past/future age system | Section 2.1, Worked Example 5 |
| Lec #11-#12 | Standard two-anchor age systems | Concept covered in Section 2.1 (parallel to Example 5) |
| Lec #13-#14 | Mary & Ann relative-age tense contrast ("was" vs. "is") | Section 2.2, Worked Example 6, Figure `awp-02-age-timeline.webp` |
| Lec #15 | Parents & $n$ children group age sum | Section 2.3, Worked Example 7 |
| Lec #16 | Diophantus epitaph fractional lifespan | Section 2.3, Worked Example 8 |
| Lec #17-#18 | Two-stream alcohol blending | Section 4.1, Worked Example 13, Figure `awp-04-mixture-alligation.webp` |
| Lec #19-#20 | Pure sulfuric acid addition & salt-water evaporation | Section 4.2, Worked Example 14 (unit misprint footnoted) |
| Lec #21 | 50 L tank drain-and-replace alcohol blend | Section 4.3, Worked Example 15, Figure `awp-04-mixture-alligation.webp` |
| Lec #22 | Three-worker rate subtraction | Concept covered in Section 3.1 |
| Lec #23 | Douglas/Nonoy/Jerome percent-faster work rates | Section 3.1, Worked Example 9 |
| Lec #24 | Ador/Marco/July pairwise worker isolation | Section 3.2, Worked Example 10(a) |
| Lec #25-#26 | Man-day crew transfer & canal excavation | Concept in Section 3.3 (canal example in [[Algebra and Equations]], Ex. 21) |
| Lec #27 | Wilbert & Allen staged departure | Section 3.2, Worked Example 10(b) |
| Lec #28 | Simultaneous inlet-outlet pipe quadratic | Section 3.3, Worked Example 11(a), Figure `awp-03-work-pipes-crew.webp` |
| TH #7 | 72-man 3-phase crew transfer under 80-day contract | Section 3.3, Worked Example 12, Figure `awp-03-work-pipes-crew.webp` |
| TH #19 | Three-pipe tank (two inlets, one outlet) | Section 3.3, Worked Example 11(b) |

**Algebra 3 Lecture Problems (#1-#28), Algebra 3 Take-Home (Selected), and Algebra 4 Take-Home (#15)**

| Item | Topic | Where Covered in Pack |
|---|---|---|
| Lec #1-#3 | Clock $150^\circ$, opposite, and perpendicular alignments | Section 6.1, Worked Example 20 |
| Lec #4 | Clock $100^\circ$ after $12$:00 | Concept covered in Section 6.1 |
| Lec #5, #7 | Symmetric future/present and shifted-time opposition | Section 6.2, Worked Example 21, Figure `awp-06-clock-bisector-shift.webp` |
| Lec #6 | Past 9 o'clock quarter-hour gap | Footnoted for hour-label misprint in choices |
| Lec #8 | Angle bisected by 3 o'clock mark ($2:18\frac{6}{13}$) | Section 6.2, Worked Example 22, Figure `awp-06-clock-bisector-shift.webp` |
| Lec #9-#10 | Plane upstream/downstream & fighter jet wind ratio | Section 5.1, Worked Example 16 |
| Lec #11 | Circular track opposite-direction meeting | Section 5.2, Worked Example 17, Figure `awp-05-motion-kinematics.webp` |
| Lec #12 | Coupled distance ratio & pace difference | Footnoted (handout typo); exact parallel in TH #25, Worked Example 18 |
| Lec #13 | MRT trapezoidal acceleration-cruise-deceleration | Section 5.2, Worked Example 19, Figure `awp-05-motion-kinematics.webp` |
| Lec #14-#15 | Consecutive odd integers & algebraic translation | Concept covered in Section 1.1 |
| Lec #16 | Three-digit reversal ($842$) | Section 1.1, Worked Example 1 |
| Lec #17 | Repeating decimal $7852/33333$ periodicity | Section 1.2, Worked Example 3 |
| Lec #18 | Coin denomination system ($64$ cents) | Section 7.2, Worked Example 25(a) |
| Lec #19-#20 | Three-item Diophantine systems | Concept in Section 1.3 (clean engineering parallel in Alg. 4 TH #15) |
| Lec #21 | Sequential resale profit chain | Clean exact parallel in Alg. 3 TH #15, Worked Example 23(a) |
| Lec #22 | Mistaken $150\%$ vs. $20\%$ discount sale | Section 7.1, Worked Example 23(b), Figure `awp-07-pricing-chain.webp` |
| Lec #23 | Loss-to-gain cost recovery | Clean exact parallel in Alg. 3 TH #19, Worked Example 24(a) |
| Lec #24-#25 | Production takt time & dropped-grade average | Concept covered in Section 7.2 |
| Lec #26-#28 | River dishes, ME/CPM hourly wage ratio, milk-can trips | Section 7.2, Worked Example 25(b)-(d) |
| Alg. 3 TH #11, #14, #15, #19, #25 | Fraction system, after-tax margin, VCR chain, watch gain, walking pace | Worked Examples 2, 18, 23(a), 24(a)-(b) |
| Alg. 4 TH #15 | 24-box engineering screw Diophantine system | Section 1.3, Worked Example 4, Figure `awp-01-diophantine-lattice.webp` |

[^acid-unit]: *Algebra 2 Lecture Problems*, #19 asks "How many liters of pure sulfuric acid..." while the starting solution is $24\text{ ml}$ and all four answer choices are in $\text{ml}$ (`4.6 ml`, `5.8 ml`, `16.4 ml`, `11.2 ml`). The intended unit is milliliters ($11.2\text{ mL}$).
[^johnson-typo]: *Algebra 3 Lecture Problems*, #12 states that Johnson walks $7\text{ miles}$ in the time Paul walks $10\text{ miles}$ and requires $8\text{ minutes}$ longer per mile, which gives exact rate $v_J = \frac{3/10}{8/60} = 2.25\text{ mph}$ (the handout misprints choice B as `2.15 mph` and switches Paul's name to Patrice). Worked Example 18 uses the clean take-home parallel (*Algebra 3 Take-Home Problems*, #25), which gives exact $v_J = 4\text{ km/h}$.
[^clock-past9]: *Algebra 3 Lecture Problems*, #6 states "The time is past 9 o'clock. In a quarter of an hour, the minute hand will be behind the hour hand by only half as much as it is now behind it," yet prints choices starting with `2:` (`2:15.1`, `2:19.1`, `2:18.4`, `2:17.6`). Solving $(45 + \frac{x+15}{12}) - (x+15) = \frac{1}{2}[(45 + \frac{x}{12}) - x]$ yields $x = \frac{210}{11} = 19.09\text{ min}$, so the time is $9:19.1$ (the handout misprinted the hour digit `9` as `2`).
