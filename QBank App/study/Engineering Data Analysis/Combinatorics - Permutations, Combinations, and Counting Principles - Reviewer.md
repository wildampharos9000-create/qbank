---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Probability & statistics"
drill: eda-combinatorics-permutations
board-subject: MESL
tags:
  - engineering-data-analysis
  - combinatorics
  - probability-and-statistics
  - reviewer
---
# Combinatorics - Permutations, Combinations, and Counting Principles - Reviewer

> [!abstract] What this lesson asks for
> - Count sequential stages with the Multiplication Rule and disjoint cases with the Addition Rule, including zero-restricted digits.
> - Compute linear permutations (distinct and repeated) and enforce seating rules with the Block and Gap Methods.
> - Adjust counts for rotational and reflectional symmetry in round tables, necklaces, bracelets, and key rings.
> - Separate selection from ordering with combinations, subset totals, Pascal's identity, and Choose-Then-Arrange.
> - Solve multinomial partitions, polygon counting, 3-set Venn inclusion-exclusion, stars and bars, and pigeonhole guarantees.

Full treatment, derivations, and 7 self-checks: [[Combinatorics - Permutations, Combinations, and Counting Principles]].

## 1. Terms

- **Fundamental Counting Principle (FCP):** Sequential stages with $n_1,n_2,\dots,n_k$ choices multiply (AND rule).
- **Addition Principle:** Mutually exclusive cases $A_1,\dots,A_m$ add without overlap (OR rule).
- **Permutation:** Ordered arrangement; swapping two items creates a new outcome (codes, ranked officers, numbered chairs).
- **Combination:** Unordered selection; swapping two items leaves the outcome unchanged (committees, Lotto, chosen questions).
- **Block Method:** Glues $k$ items that must stay together into one unit, arranges the reduced set, then multiplies by $k!$.
- **Gap Method:** Places $m$ unrestricted items first to form $m+1$ gaps (including ends), then inserts $k$ separated items into distinct gaps.
- **Circular permutation:** Arrangement around an unmarked circle where rotations are equivalent. Anchoring one item breaks symmetry.
- **Flippable ring symmetry:** Necklaces, bracelets, and plain key rings ($n\ge 3$) allow flips, halving the circular count.
- **Multinomial partition:** Divides $n$ distinct items into groups of sizes $n_1,\dots,n_k$. Divide by $m!$ for $m$ unlabeled equal-sized groups.
- **Inclusion-Exclusion:** Counts overlapping unions by adding singles, subtracting pairs, and adding back the triple intersection.
- **Stars and bars:** Places $n$ identical items into $k$ labeled bins by choosing bar positions.
- **Pigeonhole Principle:** Guarantees $m$ items in one of $k$ categories once the draw reaches $k(m-1)+1$.

## 2. Formulas

### Counting principles and linear permutations

- FCP: $N=n_1 n_2 \cdots n_k$. Addition: $N=|A_1|+|A_2|+\dots+|A_m|$.
- Ordered with repetition: $N=n^r$.
- Linear permutation (distinct, $0\le r\le n$):

$$P(n,r)=\frac{n!}{(n-r)!}, \qquad P(n,n)=n!, \qquad 0!=1$$

- Repeated objects ($\sum n_i=n$):

$$P=\frac{n!}{n_1!\,n_2!\cdots n_k!}$$

- Block Method ($k$ together in $n$): $N=(n-k+1)!\,k!$.
- Gap Method ($m$ unrestricted, $k$ separated, $k\le m+1$): $N=m!\,P(m+1,k)$.
- Alternating equal groups of size $m$ in a row: $N=2\cdot m!\,m!$.

![[comb-01-counting-tree-and-digits.webp|420]]
*Four-stage round-trip counting and zero-restricted even-digit case split. Day 4 Lec #9 and TH #79.*

![[comb-02-linear-restrictions-and-blocks.webp|420]]
*Block Method for glued seating versus Gap Method for separated seating. Day 4 Lec #17 and #19.*

### Circular symmetry and combinations

- Round table (rotations equal, flips distinct): $P_{\text{circ}}(n)=(n-1)!$.
- Necklace, bracelet, plain key ring ($n\ge 3$):

$$P_{\text{ring}}(n)=\frac{(n-1)!}{2}$$

- Combination (unordered, no repetition):

$$C(n,r)=\binom{n}{r}=\frac{P(n,r)}{r!}=\frac{n!}{r!\,(n-r)!}$$

- Identities: $\binom{n}{r}=\binom{n}{n-r}$ and $\binom{n}{r}=\binom{n-1}{r-1}+\binom{n-1}{r}$.
- Total subsets: $2^n$. Nonempty ("at least one"): $2^n-1$.
- Choose-Then-Arrange (pick $r_1$ from $n_1$, $r_2$ from $n_2$, then arrange all selected):

$$N=\binom{n_1}{r_1}\binom{n_2}{r_2}(r_1+r_2)!$$

![[comb-03-circular-vs-necklace-symmetry.webp|420]]
*Symmetry reduction from linear row ($n!$) to round table ($(n-1)!$) and flippable necklace ($(n-1)!/2$) for $n=4$.*

![[comb-04-pascal-and-decision-matrix.webp|420]]
*Order-versus-repetition selector and Pascal's triangle showing row sums $2^n$.*

### Partitions, geometry, inclusion-exclusion, and stars and bars

- Labeled multinomial partition ($\sum n_i=n$): $N=\dfrac{n!}{n_1!\,n_2!\cdots n_k!}$.
- Convex $n$-gon: chords/handshakes $=\binom{n}{2}$, diagonals $=\binom{n}{2}-n=\dfrac{n(n-3)}{2}$, triangles $=\binom{n}{3}$.
- Inclusion-Exclusion:

$$|A\cup B|=|A|+|B|-|A\cap B|$$

$$|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|B\cap C|-|C\cap A|+|A\cap B\cap C|$$

- Stars and bars ($n$ identical items, $k$ labeled bins): empty allowed $N=\binom{n+k-1}{k-1}$; at least 1 each ($n\ge k$) $N=\binom{n-1}{k-1}$.
- Generalized Pigeonhole (guarantee $m$ in one of $k$ types): $N_{\min}=k(m-1)+1$.

![[comb-05-geometric-and-venn-counting.webp|420]]
*Regular hexagon diagonals and triangles (Day 4 TH #69) and 3-set Venn decomposition (Day 4 Lec #38).*

## 3. Worked answers

**1. 4-digit even numbers (Day 4 TH #79).** Pool $\{0,1,2,5,6,9\}$, no repetition.
Case 1 (units $=0$): $N_1=5\times 4\times 3\times 1=60\text{ numbers}$.
Case 2 (units $=2,6$): $N_2=4\times 4\times 3\times 2=96\text{ numbers}$.
Total: $N=60+96=\boxed{156\text{ numbers}}$.

**2. Linear adjacency (Day 4 Lec #19 extended).**
(a) 6 engineers, $A,B$ together: $N_a=5!\times 2!=120\times 2=\boxed{240\text{ ways}}$.
(b) 6 engineers, $A,B$ separated: $N_b=6!-5!\,2!=720-240=\boxed{480\text{ ways}}$.
Gap check: $N_b=4!\times P(5,2)=24\times 20=480\text{ ways}$.
(c) 7 engineers, none of $A,B,C$ adjacent: $N_c=4!\times P(5,3)=24\times 60=\boxed{1{,}440\text{ ways}}$.

**3. Circular seating (Day 4 Lec #26 and #27).**
(a) 5 engineers, 4 nurses together: $N_a=(6-1)!\times 4!=120\times 24=\boxed{2{,}880\text{ ways}}$.
(b) 4 couples alternating, hostess reserves chair: $N_b=1\times 3!\times 4!=6\times 24=\boxed{144\text{ ways}}$.

**4. Choose-Then-Arrange and multi-pool (Day 4 TH #76 and #90).**
(a) 7-letter words, 4 consonants (from 7), 3 vowels (from 5):
Choose: $\binom{7}{4}\binom{5}{3}=35\times 10=350\text{ sets}$.
Arrange: $350\times 7!=350\times 5{,}040=\boxed{1{,}764{,}000\text{ words}}$.
(b) Hire 7 men (from 9), 4 women (from 6):
$N_b=\binom{9}{7}\binom{6}{4}=36\times 15=\boxed{540\text{ groups}}$.

**5. 3-set Venn diagram (Day 4 Lec #38).** $|M|=119$, $|P|=104$, $|D|=115$; $|M\cap P|=78$, $|P\cap D|=71$, $|M\cap D|=85$; $|M\cap P\cap D|=54$.[^venn-note]
Total: $119+104+115-78-71-85+54=\boxed{158\text{ reviewees}}$.
$|P\cap D\text{ only}|=71-54=17$; $|M\cap D\text{ only}|=85-54=31$.
MDSP only: $115-(17+31+54)=\boxed{13\text{ reviewees}}$.

**6. Partitions, geometry, stars and bars, pigeonhole.**
(a) 7 scientists, 1 triple + 2 labeled doubles (Day 4 TH #83): $\frac{7!}{3!\,2!\,2!}=\boxed{210\text{ ways}}$ (unlabeled: $210/2!=105$).
(b) Hexagon ($n=6$): diagonals $\frac{6(3)}{2}=\boxed{9\text{ diagonals}}$; triangles $\binom{6}{3}=\boxed{20\text{ triangles}}$.
(c) 6 identical bearings, 4 labeled bins: empty allowed $\binom{9}{3}=\boxed{84\text{ ways}}$; $\ge 1$ each $\binom{5}{3}=\boxed{10\text{ ways}}$.
(d) 5 resistor colors, guarantee 3 matching: $N_{\min}=5(3-1)+1=\boxed{11\text{ resistors}}$.

## 4. Traps

- **Zero in the leading slot:** $0$ cannot lead an $r$-digit number, yet it re-enters slot 2. Split even or divisible-by-5 problems into `units = 0` and `units != 0`.
- **Complement on 3+ separated items:** $n!-(n-2)!\,3!$ leaves pairs touching. Use the Gap Method for 3 or more separated items.
- **Missing internal block order:** Always multiply the reduced-unit arrangement by $k!$ for the items inside the block.
- **Dividing by 2 on round tables:** Never divide by 2 for seated people. Divide by 2 only for flippable rings ($n\ge 3$).
- **Double-counting opposite seats:** Anchoring one spouse on an unmarked round table fixes the opposite seat; multiplying by 2 double-counts the $180^\circ$ rotation.[^opp-note]
- **Equal-size alternating rows:** Include the factor of 2 in a line ($2\cdot m!\,m!$); rotation removes it on a round table.
- **Raw permutations across two pools:** Interleaving requires Choose-Then-Arrange ($\binom{n_1}{r_1}\binom{n_2}{r_2}(r_1+r_2)!$), not $P(n_1,r_1)P(n_2,r_2)$.
- **Omitting $-1$ on nonempty subsets:** $2^n$ includes the empty set; use $2^n-1$.
- **Polygon sides counted as diagonals:** Subtract $n$ perimeter sides from $\binom{n}{2}$.
- **Full vs. "only" intersections:** Pairwise Venn totals include the triple center; peel outward from $|A\cap B\cap C|$.
- **Distinct vs. identical objects:** Distinct items use multinomial partitions; identical items use stars and bars.

[^venn-note]: Day 4 Lec #38 prints "only" before the pairwise totals (78, 71, 85), which is impossible since $78+85+54=217>119$. Full pairwise intersections give 158 reviewees and all 7 regions positive.
[^opp-note]: Day 4 Lec #24 lists `80,640` ($2\times 8!$) and `40,680` (misprint for $40{,}320$). The correct count is $8!=40{,}320$.
