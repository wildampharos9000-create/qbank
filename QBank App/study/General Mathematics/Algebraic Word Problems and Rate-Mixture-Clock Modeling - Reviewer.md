---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Algebra & equations"
drill: gmath-algebraic-word-problems-and-rate
board-subject: MESL
tags:
  - general-mathematics
  - algebra-and-equations
  - word-problems
  - reviewer
  - mesl
---

# Algebraic Word Problems and Rate-Mixture-Clock Modeling - Reviewer

> [!abstract] What this lesson asks for
> - Translate digit reversals, perturbed fractions, repeating decimals, and three-variable integer (Diophantine) systems with explicit units and domain bounds.
> - Solve age timelines using invariant age difference, tense-sensitive clauses ("was" vs. "is"), and group age sums.
> - Compute parallel work rates, percentage-faster ratios, opposing pipe flows, and multi-phase man-day crew transfers.
> - Balance two-stream mixtures (lever rule), evaporation, and single or repeated drain-and-replace tank cycles.
> - Model currents/winds, circular-track meetings, harmonic-mean speed, and trapezoidal $v$-$t$ motion profiles.
> - Solve clock alignments (denominator $11$), shifted-time conditions, and angle bisectors (denominator $13$).
> - Compute sequential markup/discount chains, after-tax margins, coin systems, and discrete ceiling trip counts.

Full treatment, derivations, and all worked steps: [[Algebraic Word Problems and Rate-Mixture-Clock Modeling]].

## 1. Terms

- **State variable and domain bound:** A named unknown with an explicit physical unit plus its allowed set (positive time, integer counts, digits in ${0, \dots, 9}$).
- **Linear Diophantine system:** Fewer equations than unknowns, narrowed to a finite solution by integer and positivity bounds ($A, B, C \ge 1$).
- **Age-difference invariance:** Two people age at $1\text{ yr/yr}$, so $\Delta = A(t) - B(t)$ stays constant at all times.
- **Work rate ($r$):** Job fraction per unit time ($r = 1/t$); parallel rates add and outlet or leak rates subtract, while completion times never add.
- **Man-day ($W$):** Conserved labor content ($W = N_0 T_0$) across project phases with changing crew sizes $N_k$.
- **Concentration lever rule (alligation):** Inverse proportion relating two blended stream quantities to their concentration distances from $c_{\text{mix}}$.
- **Drain-and-replace cycle:** Draining volume $x$ at current concentration $c_0$ and refilling with $x$ at $c_{\text{rep}}$ at constant tank volume $V$.
- **Minute space:** One sixtieth of a clock dial ($1\text{ space} = 6^\circ$), measured clockwise from $12$:00.
- **Marked price ($M$) vs. cost ($C$):** Profit or loss is based on cost $C$, while trade discount is based on marked price $M$.

![[awp-02-age-timeline.webp|420]]
*Parallel age trajectories comparing "Mary was twice as old" ($A = 16$) and "Mary is twice as old" ($A = 18$). Based on Algebra 2 Lecture #13 and #14.*

## 2. Formulas

**Numbers, fractions, and Diophantine systems**

$$(100h + 10t + u) - (100u + 10t + h) = 99(h - u)$$

- Two-digit reversal: $9(t - u)$. Repeating decimal: scale denominator to $10^k - 1 = 99\cdots 9$ and index position $m$ by $m \bmod k$.
- Linear Diophantine ($aA + bB = c$, $\gcd(a, b) = 1$): $A = A_0 + bk$, $B = B_0 - ak$ ($k \in \mathbb{Z}$).

**Age timelines**

$$A(t) - B(t) = \Delta, \qquad S(t) = S(0) + n t$$

- $t$ is time shift in years; $S(t)$ is the sum of $n$ ages. Relative-age past shift: $k = M - A$, giving Ann's past age $2A - M$.

**Work rates, pipes, and man-days**

$$\frac{1}{T} = \sum \frac{1}{t_{\text{in}}} - \sum \frac{1}{t_{\text{out}}}, \qquad W = N_0 T_0 = \sum N_k \Delta t_k$$

- "$A$ is $p\%$ faster than $B$": $r_A = (1 + p)r_B \implies t_B = (1 + p)t_A$. Pairwise isolation: $r_A = \frac{1}{2}(r_{AB} + r_{AC} + r_{BC}) - r_{BC}$.

![[awp-03-work-pipes-crew.webp|420]]
*Opposing inlet-outlet tank balance and three-phase man-day conservation. Based on Algebra 2 Lecture #28 and Take-Home #7.*

**Mixtures, evaporation, and drain-and-replace**

$$\sum c_i Q_i = c_{\text{mix}} Q_{\text{mix}}, \qquad \frac{Q_1}{Q_2} = \frac{c_2 - c_{\text{mix}}}{c_{\text{mix}} - c_1}, \qquad c_0(V - x) + c_{\text{rep}} x = c_f V$$

- $Q_i, V, x$ in $\text{kg}$ or $\text{L}$; $c = 0$ for pure water, $c = 1$ for pure solute.
- Dilution/evaporation: $c_1 Q_1 = c_2 Q_2$. Repeated drain-and-replace ($n$ cycles, $c_{\text{rep}} = 0$): $c_n = c_0(1 - x/V)^n$.

![[awp-04-mixture-alligation.webp|420]]
*Concentration lever rule and single-step drain-and-replace balance. Based on Algebra 2 Lecture #18 and #21.*

**Uniform motion, circular tracks, and trapezoidal profiles**

$$v_0 = \frac{v_d + v_u}{2}, \qquad v_c = \frac{v_d - v_u}{2}, \qquad t_{\text{opp}} = \frac{\pi D}{v_1 + v_2}, \qquad d = vT - \frac{v^2}{a}$$

- $v_d = v_0 + v_c$, $v_u = v_0 - v_c$; same-direction lap time $t_{\text{same}} = \frac{\pi D}{|v_1 - v_2|}$; equal-distance average speed $v_{\text{avg}} = \frac{2v_1 v_2}{v_1 + v_2}$.
- Trapezoidal profile (SI: $d$ in $\text{m}$, $v$ in $\text{m/s}$, $T$ in $\text{s}$, $a$ in $\text{m/s}^2$): valid root satisfies $t_1 = v/a < T/2$.

![[awp-05-motion-kinematics.webp|420]]
*Circular track meeting and MRT trapezoidal velocity-time diagram. Based on Algebra 3 Lecture #11 and #13.*

**Clock-hand kinematics**

$$M(x) = x, \qquad H(x) = 5H + \frac{x}{12}, \qquad x = \frac{12}{11}(5H \pm \Delta), \qquad x = \frac{12}{13}(2B - 5H)$$

- $x$ in minutes after $H$:00 ($0 < x < 60$); $\Delta = \theta^\circ / 6^\circ$ ($0$ together, $15$ perpendicular, $30$ opposite); $B = 5 \times \text{hour mark}$.
- Shifted times: evaluate $M(x + \delta_1)$ and $H(x + \delta_2)$ directly.

![[awp-06-clock-bisector-shift.webp|420]]
*Angle bisected by the $3$ o'clock mark and shifted-time opposition at $3:45$. Based on Algebra 3 Lecture #7 and #8.*

**Commercial pricing and discrete ratios**

$$C(1 + p) = M(1 - d), \qquad \text{PAT} = (\text{GM} - \text{OpEx})(1 - \tau)$$

- Sequential markups/discounts multiply: $\prod (1 \pm r_k)$. Discrete trip or batch counts use $\lceil N/k \rceil$.

![[awp-07-pricing-chain.webp|420]]
*Multiplicative markup chain and marked-price recovery before discount. Based on Algebra 3 Take-Home #15 and Lecture #22.*

## 3. Worked answers

**1. Screw Diophantine system (Algebra 4 TH #15).** Given: $A + B + C = 24\text{ boxes}$, $300A + 150B + 50C = \text{PHP } 2{,}200$, $A, B, C \ge 1$. $$6A + 3B + C = 44 \implies 5A + 2B = 20$$ $$2B = 5(4 - A),\ A \text{ even and } A, B \ge 1 \implies A = 2,\ B = 5,\ C = 17 \implies \boxed{2\text{ boxes of Screw A}}$$

**2. Relative-age tense contrast (Algebra 2 Lec #13 and #14).** Given: Mary is $24\text{ yr}$; past shift $k = 24 - A$; Ann's past age $= 2A - 24$.

- (a) "Mary **was** twice as old...": $A = 2(2A - 24) \implies 3A = 48 \implies \boxed{16\text{ yr}}$
- (b) "Mary **is** twice as old...": $24 = 2(2A - 24) \implies 2A = 36 \implies \boxed{18\text{ yr}}$

**3. Percentage-faster work rate (Algebra 2 Lec #23).** Given: $r_D = 1.50,r_N$, $r_D = 1.20,r_J$, combined time $T = 4\text{ h}$. $$r_D + \frac{2}{3}r_D + \frac{5}{6}r_D = \frac{1}{4}\ \text{job/h} \implies \frac{5}{2}r_D = \frac{1}{4}\ \text{job/h}$$ $$r_D = \frac{1}{10}\ \text{job/h} \implies t_D = \boxed{10\text{ h}}$$

**4. Multi-phase man-day crew transfer (Algebra 2 TH #7).** Given: $W = 72(100) = 7{,}200\text{ man}\cdot\text{days}$; $80\text{ men}$ for $40\text{ days}$; $50\text{ men}$ for $20\text{ days}$; $20\text{ days}$ left. $$W_{\text{rem}} = 7{,}200 - 80(40) - 50(20) = 3{,}000\text{ man}\cdot\text{days}$$ $$N_3 = \frac{3{,}000}{20} = 150\text{ men} \implies N_{\text{hired}} = 150 - 50 = \boxed{100\text{ men}}$$

**5. Drain-and-replace tank (Algebra 2 Lec #21).** Given: $50\text{ L}$ at $25\%$ alcohol; drain $x\text{ L}$ and refill with $100\%$ alcohol to reach $50\%$. $$0.25(50\text{ L} - x) + 1.00,x = 0.50(50\text{ L}) \implies 0.75,x = 12.5\text{ L}$$ $$x = \frac{12.5}{0.75}\text{ L} = \boxed{\frac{50}{3}\text{ L} \approx 16.67\text{ L}}$$

**6. MRT trapezoidal profile (Algebra 3 Lec #13).** Given: $d = 1000\text{ m}$, $T = 60\text{ s}$, $a = 3.4\text{ m/s}^2$. $$1000 = 60v - \frac{v^2}{3.4} \implies v^2 - 204v + 3400 = 0$$ $$v = \frac{204 - \sqrt{28016}}{2} = 18.310\text{ m/s} \times 3.6\frac{\text{kph}}{\text{m/s}} = \boxed{65.92\text{ kph}}$$

**7. Shifted-time clock and angle bisector (Algebra 3 Lec #7 and #8).**

- (a) Past $3$:00 ($5H = 15$), $M(x + 3)$ opposite $H(x - 9)$: $$(x + 3) - \left(15 + \frac{x - 9}{12}\right) = 30 \implies \frac{11}{12}x = \frac{165}{4} \implies x = 45\text{ min} \implies \boxed{3:45}$$
- (b) Between $2$:00 and $3$:00, bisected by $3$ o'clock ($B = 15$): $$15 - \left(10 + \frac{x}{12}\right) = x - 15 \implies \frac{13}{12}x = 20 \implies x = \frac{240}{13}\text{ min} \implies \boxed{2:18\frac{6}{13}}$$

**8. Sequential markup chain (Algebra 3 TH #15).** Given: $+40\%$ then $+20\%$ profit; final price exceeds cost $C$ by $\text{PHP } 2{,}856$. $$(1.40)(1.20)C - C = \text{PHP } 2{,}856 \implies 0.68,C = \text{PHP } 2{,}856 \implies C = \boxed{\text{PHP } 4{,}200}$$

## 4. Traps

- **Zero counts in Diophantine systems:** If all three types were bought, enforce $A, B, C \ge 1$ and reject boundary points like $(0, 10, 14)$.
- **Group age sum shift:** Over $k$ years, $n$ people shift by $nk$ years, not $k$ years.
- **Relative-age verb tense:** "Mary **was** twice as old" puts $A$ on the left ($A = 16$); "Mary **is** twice as old" puts $24$ on the left ($A = 18$).
- **Percent-faster applied to time:** "$50\%$ faster" means $r_A = 1.50,r_B$ ($t_B = 1.50,t_A$), never $t_A = 0.50,t_B$.
- **Total crew vs. newly hired men:** Subtract workers already on site from required Phase-3 headcount ($150 - 50 = 100$ men).
- **Outlet pipe sign:** Subtract outlet rates ($\frac{1}{t_{\text{in}}} - \frac{1}{t_{\text{out}}}$); the tank fills only if $t_{\text{in}} < t_{\text{out}}$.
- **Mixture units and drained volume:** Keep concentrations uniform (all decimals or all percents), set $c = 0$ for water and $c = 1$ for pure solute, and deduct $x$ in $c_0(V - x) + c_{\text{rep}}x = c_f V$.[^1]
- **Diameter vs. circumference:** One lap around a circular track of diameter $D$ is $C = \pi D$, not $D$.
- **Unphysical MRT root:** Reject the larger quadratic root because it gives $t_1 = v/a > T/2$.
- **Clock denominator $11$ vs. $13$:** Standard alignments subtract hand rates (denominator $11$); bisectors add hand rates (denominator $13$).[^2]
- **Adding sequential percentages:** $+40\%$ then $+20\%$ compounds to $1.40 \times 1.20 = 1.68$ ($+68\%$), not $+60\%$.
- **Tax base and discrete trips:** Apply corporate tax to $\text{GM} - \text{OpEx}$, not gross margin alone; round physical trips up with $\lceil N/k \rceil$.

[^1]: *Algebra 2 Lecture Problems*, #19 asks for "liters" of pure sulfuric acid on a $24\text{ mL}$ solution while all choices are in $\text{mL}$; the intended unit is $\text{mL}$ ($11.2\text{ mL}$).

[^2]: *Algebra 3 Lecture Problems*, #6 is past $9$:00 ($9:19.1$), but the handout misprints the hour digit `9` as `2` in the choices.
