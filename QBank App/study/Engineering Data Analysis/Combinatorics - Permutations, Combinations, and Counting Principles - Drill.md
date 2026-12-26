---
type: drill-set
generated: drill_to_md
drill: eda-combinatorics-permutations
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Engineering Data Analysis
semester: 2nd Year - 2nd Semester
topic: "Combinatorics - Permutations, Combinations, and Counting Principles"
companion: "[[Combinatorics - Permutations, Combinations, and Counting Principles - Reviewer]]"
tags:
  - drill
---
# Combinatorics - Permutations, Combinations, and Counting Principles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Combinatorics - Permutations, Combinations, and Counting Principles - Reviewer]].

## Formulas from memory

> [!question]- CMB1F1. Fundamental Counting Principle (Multiplication Rule) for $k$ sequential stages
> $$N = n_1 \cdot n_2 \cdot \dots \cdot n_k$$ where stage $i$ has $n_i$ choices regardless of earlier selections (AND across sequential stages).

> [!question]- CMB1F2. Number of ordered arrangements of $r$ slots chosen from $n$ options with repetition allowed
> $$N = n^r$$ because each of the $r$ independent slots has all $n$ options available.

> [!question]- CMB1F3. Linear permutation of $r$ distinct objects taken from $n$ distinct objects ($0 \le r \le n$)
> $$P(n, r) = {_nP_r} = \frac{n!}{(n - r)!}$$ When $r = n$, this reduces to $P(n, n) = n!$ with $0! = 1$.

> [!question]- CMB1F4. Distinct linear permutations of $n$ objects containing identical groups of sizes $n_1, n_2, \dots, n_k$
> $$P = \frac{n!}{n_1!\, n_2!\, \dots\, n_k!}$$ where $n_1 + n_2 + \dots + n_k = n$.

> [!question]- CMB1F5. Block Method formula for arranging $n$ distinct objects in a line when $k$ specific objects must stay together
> $$N = (n - k + 1)!\, k!$$ treating the $k$ glued objects as 1 super-object and multiplying by $k!$ for their internal orderings.

> [!question]- CMB1F6. Gap Method formula for arranging $m$ unrestricted objects and $k$ mutually separated objects in a line ($k \le m + 1$)
> $$N = m!\, P(m + 1, k)$$ arranging the $m$ unrestricted objects first to create $m + 1$ gaps and placing the $k$ separated objects into distinct gaps.

> [!question]- CMB1F7. Circular permutation formulas for (a) a round table and (b) a flippable necklace or plain key ring ($n \ge 3$)
> $$P_{\text{circ}}(n) = (n - 1)!, \qquad P_{\text{ring}}(n) = \frac{(n - 1)!}{2}$$ Round tables divide out $n$ rotations only; flippable rings also divide by $2$ for reflection symmetry.

> [!question]- CMB1F8. Combination formula $C(n, r)$, complementary symmetry, and Pascal's identity
> $$C(n, r) = \binom{n}{r} = \frac{n!}{r!\,(n - r)!}, \qquad \binom{n}{r} = \binom{n}{n - r}, \qquad \binom{n}{r} = \binom{n - 1}{r - 1} + \binom{n - 1}{r}$$

> [!question]- CMB1F9. Total subsets and nonempty ('at least one') subsets of an $n$-element set
> $$\text{Total subsets} = \sum_{r=0}^{n} \binom{n}{r} = 2^n, \qquad \text{Nonempty subsets} = 2^n - 1$$

> [!question]- CMB1F10. Geometric counting formulas for chords (or handshakes), diagonals, and triangles from $n$ vertices of a convex $n$-gon
> $$\text{Chords} = \binom{n}{2} = \frac{n(n - 1)}{2}, \qquad D = \binom{n}{2} - n = \frac{n(n - 3)}{2}, \qquad \text{Triangles} = \binom{n}{3}$$

> [!question]- CMB1F11. 3-Set Inclusion-Exclusion Principle for finite sets $A$, $B$, and $C$
> $$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C|$$

> [!question]- CMB1F12. Stars and Bars (empty allowed vs. at least 1 per bin) for $n$ identical items into $k$ labeled bins, plus Generalized Pigeonhole minimum draws
> $$N_{\text{non-neg}} = \binom{n + k - 1}{k - 1}, \qquad N_{\text{pos}} = \binom{n - 1}{k - 1} \;(n \ge k), \qquad N_{\min} = k(m - 1) + 1$$


## Problems with fresh numbers

### CMB1P1

Between Station A and Substation B there are 7 distinct roads, and between Substation B and Terminal C there are 10 distinct roads. An engineer makes a round trip from A to C through B and back to A through B.

> [!question]- Part 1. How many round trips are possible if any road may be reused on the return trip?
> **Hint**
>
> Multiply all four sequential stage counts: $r_1 \times r_2 \times r_2 \times r_1$.
>
> **Work**
>
> $N_{\text{reuse}} = 7 \times 10 \times 10 \times 7 = 4900$
>
> **Answer:** $N_reuse = 4,900$ routes

> [!question]- Part 2. How many round trips are possible if no road may be repeated on the return trip?
> **Hint**
>
> Each return leg loses the 1 road already used outbound: $r_1 \times r_2 \times (r_2 - 1) \times (r_1 - 1)$.
>
> **Work**
>
> $N_{\text{no reuse}} = 7 \times 10 \times (10 - 1) \times (7 - 1) = 3780$
>
> **Answer:** $N_no_reuse = 3,780$ routes

### CMB1P2

A 4-digit even number (leading digit cannot be $0$) is formed without repeating any digit from a pool of 10 distinct digits consisting of $0$, 4 nonzero even digit(s), and 5 odd digit(s).

> [!question]- Part 1. How many valid 4-digit even numbers end in a nonzero even digit (Case 2)?
> **Hint**
>
> Pick the units digit first ($e$ choices), exclude $0$ from the leading slot ($d - 2$ choices), then let $0$ re-enter for the hundreds slot ($d - 2$ choices) and tens slot ($d - 3$ choices).
>
> **Work**
>
> $N_2 = (10 - 2)(10 - 2)(10 - 3)(4) = 1792$
>
> **Answer:** $N_2 = 1,792$ numbers

> [!question]- Part 2. What is the total number of 4-digit even numbers that can be formed (Case 1 ending in $0$ plus Case 2)?
> **Hint**
>
> Compute Case 1 ($N_1 = (d - 1)(d - 2)(d - 3)$) and add Case 2: $N = N_1 + N_2$.
>
> **Work**
>
> $N_1 = (10 - 1)(10 - 2)(10 - 3) = 504$; $N = 504 + 1792 = 2296$
>
> **Answer:** $N = 2,296$ numbers

### CMB1P3

A mechanical engineering chapter has 8 members eligible for office, and its lecture hall has a front row of 17 numbered chairs.

> [!question]- Part 1. In how many ways can a President, Vice President, and Secretary be elected from the 8 members if no person holds more than one office?
> **Hint**
>
> Order matters for titled offices: $P(n, 3) = n(n - 1)(n - 2)$.
>
> **Work**
>
> $P(8, 3) = 8 \times (8 - 1) \times (8 - 2) = 336$
>
> **Answer:** $P(n,3) = 336.0$ slates

> [!question]- Part 2. In how many ways can 5 guest speakers be seated in the front row of 17 numbered chairs if all 5 must occupy consecutive chairs?
> **Hint**
>
> Count the valid starting positions for a 5-seat window ($c - 5 + 1 = c - 4$) and multiply by $5! = 120$.
>
> **Work**
>
> $N = (17 - 5 + 1) \times 5! = (17 - 4) \times 120 = 1560$
>
> **Answer:** $N_consec = 1,560$ ways

### CMB1P4

From 6 distinct consonants and 3 distinct vowels, a coding scheme builds 7-letter words (meaningful or not) containing 4 different consonants and 3 different vowels.

> [!question]- Part 1. How many unordered letter selections (4 consonants and 3 vowels) can be chosen?
> **Hint**
>
> Use combinations across both pools: $\binom{n_c}{4} \times \binom{n_v}{3}$.
>
> **Work**
>
> $N_{\text{choose}} = \binom{ 6 }{4} \times \binom{ 3 }{3} = 15 \times 1 = 15$
>
> **Answer:** $N_choose = 15.00$ sets

> [!question]- Part 2. How many distinct 7-letter ordered words can be formed in total?
> **Hint**
>
> Apply Choose-Then-Arrange: multiply the selection count by $7! = 5{,}040$.
>
> **Work**
>
> $N_{\text{words}} = 15 \times 7! = 15 \times 5040 = 75600$
>
> **Answer:** $N_words = 75,600$ words

### CMB1P5

Consider two independent selection tasks: (1) an engineer has 9 friends and wants to invite at least 1 of them to dinner, and (2) a basketball coach must pick a 5-player starting lineup from 7 players including the team captain.

> [!question]- Part 1. In how many ways can the engineer invite 1 or more of the 9 friends?
> **Hint**
>
> Every friend is in or out ($2^f$), minus the 1 empty set: $2^f - 1$.
>
> **Work**
>
> $N_{\text{sub}} = 2^{ 9 } - 1 = 511$
>
> **Answer:** $N_sub = 511.0$ ways

> [!question]- Part 2. How many 5-player lineups can be formed from the 7 players if the captain must be included?
> **Hint**
>
> Lock in the captain first, then choose 4 players from the remaining $p - 1$ players: $\binom{p - 1}{4}$.
>
> **Work**
>
> $N_{\text{lineup}} = \binom{ 7 - 1}{4} = 15$
>
> **Answer:** $N_lineup = 15.00$ lineups

### CMB1P6

A convex polygon has 8 vertices (no three vertices are collinear).

> [!question]- Part 1. How many total line segments (sides plus diagonals) connect pairs of vertices?
> **Hint**
>
> Every pair of vertices determines one segment: $\binom{n}{2} = \frac{n(n-1)}{2}$.
>
> **Work**
>
> $\text{Segments} = \frac{ 8(8 - 1)}{2} = 28$
>
> **Answer:** $Segments = 28.00$ segments

> [!question]- Part 2. How many diagonals does this convex 8-gon have?
> **Hint**
>
> Subtract the $n$ perimeter sides from $\binom{n}{2}$: $D = \frac{n(n - 3)}{2}$.
>
> **Work**
>
> $D = \frac{ 8(8 - 3)}{2} = 20$
>
> **Answer:** $D = 20.00$ diagonals

> [!question]- Part 3. How many triangles can be formed using these 8 vertices?
> **Hint**
>
> Every triple of non-collinear vertices forms a triangle: $\binom{n}{3} = \frac{n(n-1)(n-2)}{6}$.
>
> **Work**
>
> $\text{Triangles} = \frac{ 8(8 - 1)(8 - 2)}{6} = 56$
>
> **Answer:** $Triangles = 56.00$ triangles

### CMB1P7

A review center surveyed ME board reviewees on which diagnostic subjects they passed: 122 passed MESL ($M$), 112 passed PIPE ($P$), and 116 passed MDSP ($D$). Pairwise totals were 86 passing both $M$ and $P$, 74 passing both $P$ and $D$, and 80 passing both $M$ and $D$, while 59 passed all three subjects. Every surveyed reviewee passed at least one subject.

> [!question]- Part 1. How many reviewees were surveyed in total?
> **Hint**
>
> Apply 3-set Inclusion-Exclusion: $|M \cup P \cup D| = |M| + |P| + |D| - |M \cap P| - |P \cap D| - |M \cap D| + |M \cap P \cap D|$.
>
> **Work**
>
> $N = 122 + 112 + 116 - 86 - 74 - 80 + 59 = 169$
>
> **Answer:** $N_total = 169.0$ reviewees

> [!question]- Part 2. How many reviewees passed ONLY MDSP?
> **Hint**
>
> Subtract the triple center from $|P \cap D|$ and $|M \cap D|$ first, then subtract those two petals and the center from $|D|$.
>
> **Work**
>
> $|D\text{ only}| = 116 - (74 - 59) - (80 - 59) - 59 = 21$
>
> **Answer:** $D_only = 21.00$ reviewees

### CMB1P8

A maintenance stockroom needs to distribute 13 identical spare bearings into 4 labeled storage bins. Separately, a parts drawer holds loose resistors in 4 distinct color codes (with plenty of each color).

> [!question]- Part 1. In how many ways can the 13 identical bearings be placed into the 4 labeled bins if empty bins are allowed?
> **Hint**
>
> Use Stars and Bars for non-negative solutions ($k = 4$): $\binom{n + 4 - 1}{4 - 1} = \binom{n + 3}{3}$.
>
> **Work**
>
> $N_{\text{non-neg}} = \frac{(13 + 3)(13 + 2)(13 + 1)}{6} = 560$
>
> **Answer:** $N_nonneg = 560.0$ ways

> [!question]- Part 2. How many distributions exist if each of the 4 labeled bins must receive at least 1 bearing?
> **Hint**
>
> Use Stars and Bars for positive solutions ($k = 4$): $\binom{n - 1}{4 - 1} = \binom{n - 1}{3}$.
>
> **Work**
>
> $N_{\text{pos}} = \frac{(13 - 1)(13 - 2)(13 - 3)}{6} = 220$
>
> **Answer:** $N_pos = 220.0$ ways

> [!question]- Part 3. What is the minimum number of resistors you must pull blindfolded from the 4-color drawer to guarantee at least 6 resistors of the same color?
> **Hint**
>
> Generalized Pigeonhole Principle: $N_{\min} = k(m - 1) + 1$.
>
> **Work**
>
> $N_{\min} = 4(6 - 1) + 1 = 21$
>
> **Answer:** $N_min = 21.00$ resistors


## Terms

> [!question]- CMB1T1. Fundamental Counting Principle (Multiplication Rule)
> A counting rule stating that if a process has sequential stages with $n_1, n_2, \dots, n_k$ independent branch counts at each stage, the total number of complete outcomes is their product $n_1 n_2 \cdots n_k$.

> [!question]- CMB1T2. Addition Principle (Disjoint Cases)
> A counting rule stating that if an outcome can occur through mutually exclusive alternatives with no overlap, the total count is the sum of the individual case counts.

> [!question]- CMB1T3. Permutation
> An ordered arrangement of objects in which swapping two chosen items creates a different outcome (such as codes, titled offices, or numbered chairs).

> [!question]- CMB1T4. Combination
> An unordered selection of objects in which changing the order of the same chosen items does not create a new outcome (such as committees, Lotto numbers, or subsets).

> [!question]- CMB1T5. Block Method
> A technique for 'must stay together' constraints: glue the $k$ constrained objects into 1 super-object, arrange all $(n - k + 1)$ units, and multiply by $k!$ for internal arrangements inside the block.

> [!question]- CMB1T6. Gap Method
> A technique for 'never adjacent' constraints: arrange the $m$ unrestricted objects first ($m!$ ways) to form $m + 1$ gaps, then place the $k$ separated objects into distinct gaps in $P(m + 1, k)$ ways.

> [!question]- CMB1T7. Anchoring (in circular permutations)
> Fixing one element in a seat or position on a circle to break rotational symmetry, turning the remaining $n - 1$ positions into distinguishable linear slots.

> [!question]- CMB1T8. Choose-Then-Arrange workflow
> A two-step hybrid method for ordered sequences built from multiple pools: first select items from each pool using combinations, then arrange all selected items together with a single factorial $(r_1 + r_2)!$.

> [!question]- CMB1T9. Multinomial partition
> Dividing $n$ distinct objects into $k$ labeled groups of fixed sizes $n_1, n_2, \dots, n_k$, counted by $n! / (n_1!\, n_2!\, \dots\, n_k!)$.

> [!question]- CMB1T10. Stars and Bars
> A combinatorial model for distributing $n$ identical (indistinguishable) items into $k$ labeled bins by placing $k - 1$ dividers among $n$ stars, yielding $\binom{n + k - 1}{k - 1}$ non-negative or $\binom{n - 1}{k - 1}$ positive solutions.


## Theory check

> [!question]- CMB1C1. Why must you split into two cases when forming 4-digit even numbers without repetition from a digit pool that includes $0$?
> Because $0$ is both an even digit and banned from the leading slot, the number of choices for the leading digit changes depending on whether $0$ was already used in the units slot (Case 1: units $= 0$) or remains in the pool (Case 2: units is nonzero even).

> [!question]- CMB1C2. Why does the complement shortcut ($n! - (n - k + 1)!\,k!$) fail when $k \ge 3$ people must all be mutually separated in a line?
> Subtracting the single glued block removes only arrangements where all $k$ people sit together as one block, leaving behind invalid arrangements where pairs of them are still adjacent. Use the Gap Method $m!\,P(m + 1, k)$ instead.

> [!question]- CMB1C3. When should you divide a circular permutation $(n - 1)!$ by $2$, and when should you not?
> Divide by $2$ only for 3D flippable rings (necklaces, bracelets, plain key rings) with $n \ge 3$, where flipping reverses clockwise into counterclockwise. Never divide by $2$ for people at a round table because swapping left and right neighbors creates a different seating.

> [!question]- CMB1C4. When 10 people sit around an unmarked round table with a married couple directly opposite each other, why is the answer $8!$ and not $2 \times 8!$?
> Anchoring one spouse in any seat breaks rotational symmetry and forces the other spouse into the single seat directly across. Multiplying by $2$ double-counts the same arrangement rotated by $180^\circ$.

> [!question]- CMB1C5. Why is multiplying $P(7, 4) \times P(5, 3)$ wrong when forming 7-letter words from 4 consonants (out of 7) and 3 vowels (out of 5)?
> Multiplying $P(7, 4) \times P(5, 3)$ orders consonants and vowels separately without counting how the two pools interleave across the 7 positions. You must use Choose-Then-Arrange: $\binom{7}{4}\binom{5}{3} \times 7!$.

> [!question]- CMB1C6. How do you decide between the multinomial formula and Stars and Bars when distributing items into labeled bins?
> Check whether the items are distinct or identical. Distinct items (people, numbered cards) use the multinomial coefficient $n! / \prod n_i!$, whereas identical items (indistinguishable bolts or coins) use Stars and Bars $\binom{n + k - 1}{k - 1}$.

> [!question]- CMB1C7. Why does an alternating arrangement of $m$ men and $m$ women include a factor of $2$ in a straight line ($2 \cdot m!\,m!$) but not around a round table ($(m - 1)!\,m!$)?
> A straight line has a fixed first chair that can start with either a man or a woman (2 patterns), whereas around a round table rotating by one seat maps one alternating pattern onto the other.

> [!question]- CMB1C8. In a multinomial partition into equal-sized groups, how does the count change if $m$ equal-sized groups are unlabeled rather than labeled?
> When $m$ groups of the same size are unlabeled (indistinguishable), swapping rosters among those $m$ groups produces the same grouping, so divide the labeled multinomial count by $m!$.
