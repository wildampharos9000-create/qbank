---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Data Analysis
topic: "Probability & statistics"
subtopic:
  - Permutations & combinations
concepts:
  - fundamental counting principle
  - addition principle and case-splitting
  - digit formation with zero restrictions
  - linear permutations and factorial notation
  - repeated-element permutations
  - block method and gap method for seating restrictions
  - circular permutations and necklace symmetry
  - combinations and choose-then-arrange
  - subset totals and Pascal's identity
  - multinomial partitioning
  - geometric counting of chords, diagonals, and triangles
  - inclusion-exclusion principle and Venn diagrams
  - stars and bars
  - pigeonhole principle
sources:
  - "AERC Mathematics (Algebra) Day 03, pp. 4-5 (Permutations)"
  - "AERC Mathematics (Algebra) Day 04, pp. 1-4 (Combinations, Venn Diagrams)"
  - "Capote & Mandawe, Complete Engineering Mathematics & Sciences, Ch. 1 (pp. 14-20)"
  - "Day 4 Algebra 4 Lecture Problems (items 8-32, 38) & Take Home Problems (items 3, 6, 14, 26, 32, 41, 56, 69, 76, 79, 83, 90)"
  - "Day 5 Probability & Statistics Lecture Problems (item 35) & Take Home Problems (item 65)"
  - "Walpole, Myers, Myers & Ye, Probability & Statistics for Engineers & Scientists, 9th ed., Ch. 2"
  - "Montgomery & Runger, Applied Statistics and Probability for Engineers, 7th ed., Ch. 2"
status: unread
board-subject: MESL
tags:
  - engineering-data-analysis
  - combinatorics
  - probability-and-statistics
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Algebra and Equations]]"
  - "[[Sequences, Series, and Progressions]]"
---
# Combinatorics - Permutations, Combinations, and Counting Principles

> [!abstract] Overview
> - **Section 1** builds counting from the Fundamental Counting Principle and the Addition Principle, focusing on sequential stage counts and zero-restricted digit formation (Worked Example 1).
> - **Section 2** develops linear permutations, repeated-element arrangements, and seating constraints via the Block Method and the Gap Method (Worked Example 2).
> - **Section 3** derives circular permutations and necklace/bracelet counts by dividing out rotational and reflectional symmetries (Worked Example 3).
> - **Section 4** separates order from membership to derive combinations, subset totals, Pascal's identity, and the choose-then-arrange workflow (Worked Example 4).
> - **Section 5** extends counting to multinomial partitions, geometric figures, inclusion-exclusion with 3-set Venn diagrams, stars and bars, and the pigeonhole principle (Worked Example 5).
> - **Section 6** provides 7 board-calibrated self-checks with folded solutions, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Primary structure and board problems come from the AERC Algebra Day 03 and Day 04 handouts, Day 4 Algebra 4 Lecture and Take Home problem sets, Day 5 Probability & Statistics problem sets, and Capote & Mandawe (*Complete Engineering Mathematics & Sciences*, Ch. 1, pp. 14-20). Formal notation and discrete-model definitions align with Walpole et al. (9th ed., Ch. 2) and Montgomery & Runger (7th ed., Ch. 2).

**How to read this pack.** Read Sections 1 through 5 in order because each formula is built by dividing or multiplying the previous model rather than memorized in isolation. Work each example by identifying the counting structure (ordered vs. unordered, repetition allowed vs. forbidden, symmetry present vs. absent) before touching a calculator, then complete the 7 self-checks in Section 6 and keep the Board-Exam Solving Guide beside you during timed practice.

**Assumed background.** You should be comfortable solving linear and quadratic equations from [[Algebra and Equations]], as well as working with finite sums and factorials from [[Sequences, Series, and Progressions]]. This pack provides the counting foundation that feeds into classical probability and discrete distributions in [[Probability & statistics]].

---

## 1. Fundamental counting principle and sequential decisions

Almost every counting formula in engineering mathematics is a shortcut for one mechanical question: if a process unfolds in stages, how many complete outcomes can it produce? Before introducing permutations or combinations, you need to separate two operations that govern every finite count: **multiplying across sequential stages** (AND) and **adding across disjoint cases** (OR).

Suppose a mechanical engineer inspects a plant with 10 doors. If she can enter through any door and leave through any door, each of the 10 entry choices pairs with all 10 exit choices for $10 \times 10 = 100$ entry-exit pairs (Day 4 Lec #8). If she must leave by a *different* door, the second stage shrinks to 9 options regardless of which door she entered, so there are $10 \times 9 = 90$ pairs. Notice what matters here: the *number* of choices at stage 2 stays fixed at 9 even though the *set* of available doors changes with stage 1. That constancy of branch count is what makes multiplication valid.

> [!info] Multiplication and Addition Principles
> **Fundamental Counting Principle (Multiplication Rule).** If a task consists of $k$ sequential stages where stage 1 can occur in $n_1$ ways, stage 2 in $n_2$ ways after stage 1, and so on up to $n_k$ ways at stage $k$, the total number of complete outcomes is
> $$N = n_1 \cdot n_2 \cdot \dots \cdot n_k$$
>
> **Addition Principle (Disjoint Cases).** If an outcome can occur through mutually exclusive alternatives $A_1, A_2, \dots, A_m$ with no overlap between them, the total number of outcomes is
> $$N = |A_1| + |A_2| + \dots + |A_m|$$

When a problem allows repetition across $r$ independent slots chosen from $n$ options, every slot has $n$ choices, so $N = n^r$. For instance, a 10-item multiple-choice quiz with 4 choices per item can be answered in $4^{10} = 1{,}048{,}576$ ways (Day 4 Lec #12). A 4-digit code drawn from $\{1, 2, \dots, 8\}$ with repetition allowed gives $8^4 = 4{,}096$ codes, and without repetition that count drops to $8 \times 7 \times 6 \times 5 = 1{,}680$ (Day 4 Lec #10).

Route-counting problems apply the same stage-by-stage bookkeeping. Between Olongapo and Iba there are 5 roads, and between Iba and Dagupan there are 6 roads (Day 4 Lec #9). A round trip from Olongapo to Dagupan and back without repeating any road has four stages: 5 roads out to Iba, 6 roads out to Dagupan, 5 unused roads back to Iba, and 4 unused roads back to Olongapo. Multiplying those four stage counts gives $5 \times 6 \times 5 \times 4 = 600$ round trips.

The moment a problem restricts *both* ends of a sequence, naive multiplication breaks down because the number of choices at one end depends on which specific element landed at the other end. The classic board-exam example is forming **even numbers without repetition when $0$ is in the digit pool**. A 4-digit number cannot start with $0$, and an even number must end in an even digit ($0, 2, 4, 6, 8$). If $0$ sits in the units place, it is already spent and cannot interfere with the leading digit. If a nonzero even digit sits in the units place, $0$ is still in the pool and must be excluded from the leading slot. Because the first-slot count depends on which even digit occupies the units slot, you must split into two disjoint cases and add them.

![[comb-01-counting-tree-and-digits.webp|480]]
*Figure 1. (a) Four-stage round-trip counting without road reuse (Day 4 Lec #9); (b) case-splitting digit slots when 0 is present in an even-number constraint (Day 4 TH #79).*

> [!tip] Quick fact
> Always fill the **most restricted slot first** (leading digit $\ne 0$, threshold digit $> 5$, or parity at the units place). Whenever two restrictions share the digit $0$, split immediately into **Case 1: units digit $= 0$** and **Case 2: units digit $\in \{\text{nonzero even digits}\}$**, then add the two counts.

To see the contrast between a single-end restriction and a double-end restriction, compare two board items side by side. Forming a 4-digit number greater than $5{,}000$ with distinct digits from $\{1, 2, 3, 4, 5, 6, 7\}$ restricts only the first slot to $\{5, 6, 7\}$ (3 choices), so the remaining slots take $6 \times 5 \times 4$ and the total is $3 \times 6 \times 5 \times 4 = 360$ numbers (Day 4 Lec #11). Forming a 4-digit number without repetition from $\{0, 2, 4, 6, 8, 9\}$ restricts only the first slot to the 5 nonzero digits, after which $0$ re-enters the pool for the hundreds place; the total is $5 \times 5 \times 4 \times 3 = 300$ numbers (Day 4 TH #3). Neither item needs case-splitting because only one slot is restricted. Worked Example 1 shows what happens when both ends are restricted at once.

> [!example] Worked Example 1: Constrained 4-Digit Even Numbers (Day 4 TH #79)
> How many 4-digit even numbers can be formed from the digits $\{0, 1, 2, 5, 6, 9\}$ if no digit may be repeated?
>
> **Strategy.** The available even digits are $\{0, 2, 6\}$. Because $0$ is banned from the leading slot, the count for the first slot changes depending on whether $0$ is placed in the units slot. Split into two disjoint cases by the units digit.
>
> **Case 1: Units digit is $0$.**
> Fix the units slot as $0$ (1 choice). The remaining 5 digits $\{1, 2, 5, 6, 9\}$ are all nonzero, so they can fill the first three slots in descending order:
> $$N_1 = 5 \times 4 \times 3 \times 1 = 60$$
>
> **Case 2: Units digit is $2$ or $6$.**
> Fill the units slot first with $2$ or $6$ (2 choices). Now 5 digits remain, and $0$ is still among them. Because the leading slot cannot be $0$, it has $5 - 1 = 4$ choices. Next, $0$ returns to the pool for the hundreds slot (4 choices left), followed by 3 choices for the tens slot:
> $$N_2 = 4 \times 4 \times 3 \times 2 = 96$$
>
> **Combine disjoint cases (Addition Principle).**
> $$N = N_1 + N_2 = 60 + 96 = 156$$
>
> > [!success] Answer
> > **$156$** four-digit even numbers. (Multiplying $5 \times 4 \times 3 \times 3 = 180$ ignores the $0$-exclusion at the leading slot and overcounts by $24$.)

---

## 2. Linear permutations and restricted arrangements

A **permutation** is an ordered arrangement of objects. Whenever swapping two chosen items creates a different outcome, such as letters in a code, ranked officers (president, vice president, secretary), or people seated in numbered chairs, you are counting permutations.

Starting from the Fundamental Counting Principle, arranging $r$ distinct objects selected from $n$ distinct objects fills $r$ ordered slots with $n, n-1, \dots, n-r+1$ choices. Writing this falling product in factorial form lets us manipulate it algebraically and compute it cleanly on a scientific calculator via the `nPr` key.

> [!info] Linear Permutations (Distinct and Repeated Elements)
> **Distinct objects.** The number of ordered arrangements of $r$ objects taken from $n$ distinct objects ($0 \le r \le n$) is
> $$P(n, r) = {_nP_r} = \frac{n!}{(n - r)!}$$
> When all $n$ objects are arranged ($r = n$), using the convention $0! = 1$, this reduces to $P(n, n) = n!$.
>
> **Repeated (indistinguishable) objects.** If $n$ objects consist of $k$ identical groups of sizes $n_1, n_2, \dots, n_k$ with $n_1 + n_2 + \dots + n_k = n$, the number of distinct linear arrangements is
> $$P = \frac{n!}{n_1!\, n_2!\, \dots\, n_k!}$$

To see why we divide by $n_1! \, n_2! \cdots n_k!$ when objects repeat, imagine painting temporary subscripts on the repeated letters of `BANANA` ($B, A_1, N_1, A_2, N_2, A_3$) so that all 6 letters look distinct and yield $6! = 720$ permutations. Once you erase the subscripts, any permutation that only shuffles the three $A$'s among themselves ($3! = 6$ ways) and the two $N$'s among themselves ($2! = 2$ ways) produces the same visible word. Every distinct word was counted $3!\, 2! = 12$ times, so the true count is $6! / (3!\, 2!) = 60$ (AERC Day 03, p. 5). The same symmetry division counts three classic board items:
- `PHILIPPINES` (11 letters with three P's and three I's): $11! / (3!\, 3!) = 1{,}108{,}800$ (Day 4 Lec #20).
- `MISSISSIPPI` (11 letters with four I's, four S's, and two P's): $11! / (4!\, 4!\, 2!) = 34{,}650$ (Capote & Mandawe, p. 15).
- Signals using 10 flags (5 red, 3 blue, 2 yellow): $10! / (5!\, 3!\, 2!) = 2{,}520$ (Day 4 Lec #21).

When a problem says "at least $k$ items" are displayed in order, apply the Addition Principle across each allowed length. With 6 different signal flags displayed 3 or more at a time (Day 4 Lec #13), the signal can use 3, 4, 5, or 6 flags, so the total is $P(6,3) + P(6,4) + P(6,5) + P(6,6) = 120 + 360 + 720 + 720 = 1{,}920$ signals. Fixed-endpoint constraints work the same way as slot filling: rearranging the 8 distinct letters of `TRIANGLE` starting with `T` and ending with `E` locks both ends and permutes the remaining 6 interior letters in $6! = 720$ ways (Day 4 Lec #15).

Board exams frequently test **adjacency restrictions** on a line. Four patterns cover nearly every seating or shelf problem:

1. **Block Method ("must stay together").** Glue the $k$ objects that must stay together into a single super-object, arrange that block with the remaining $n - k$ objects in $(n - k + 1)!$ ways, and multiply by $k!$ for the internal orderings inside the block. For 4 engineers and 5 teachers seated in a row with all 5 teachers together (Day 4 Lec #17), the 5 teachers form 1 block plus 4 engineers ($5$ units total), so there are $5! \times 5! = 14{,}400$ arrangements.
2. **Consecutive Subset in Longer Row.** To seat 5 people in consecutive chairs out of 8 chairs in a row (Day 4 Lec #16), count the valid starting positions for the 5-seat window ($8 - 5 + 1 = 4$ positions: seats 1-5, 2-6, 3-7, or 4-8) and permute the 5 people inside the window: $4 \times 5! = 480$.
3. **Complement vs. Gap Method ("never together").** When *exactly two* people cannot sit together in a row of 6 (Day 4 Lec #19), subtract the glued-together cases from the unconstrained total: $6! - 5!\, 2! = 720 - 240 = 480$. **Warning:** the complement shortcut fails when *three or more* people must all be mutually separated, because subtracting "all three together" still leaves pairs of them adjacent. For three or more separated objects, always use the **Gap Method**: arrange the $m$ unrestricted objects first ($m!$ ways) to create $m + 1$ gaps (including both ends), and place the $k$ restricted objects into $k$ distinct gaps in $P(m + 1, k)$ ways. On Day 4 Lec #19, the Gap Method gives $4! \times P(5, 2) = 24 \times 20 = 480$, which agrees with the complement and scales cleanly to any $k \le m + 1$.
4. **Alternating Groups.** If 5 sons and 5 daughters alternate in a row of 10 (Day 4 Lec #18), the sequence can start with either a son ($S D S D \dots$) or a daughter ($D S D S \dots$). Each starting pattern independently permutes the 5 sons ($5!$) and 5 daughters ($5!$) for $2 \times 5! \times 5! = 28{,}800$ ways. (If the two group sizes differ by 1, say 5 sons and 4 daughters, the larger group must occupy both ends, so the factor of 2 disappears.)

![[comb-02-linear-restrictions-and-blocks.webp|480]]
*Figure 2. Block Method for glued-together seating (Day 4 Lec #17) compared with the Gap Method for separated seating (Day 4 Lec #19).*

> [!tip] Quick fact
> Use **complement** ($n! - (n-1)!\,2!$) only when **exactly 2** items are forbidden to touch. The moment **3 or more** items must be mutually separated, switch immediately to the **Gap Method** ($m! \times P(m+1, k)$).

> [!example] Worked Example 2: Comparing Adjacency Constraints on a Line
> Six engineers, including Alice and Ben, are to be seated in a row of 6 numbered chairs (Day 4 Lec #19).
> (a) In how many ways can they be seated if Alice and Ben must sit next to each other?
> (b) In how many ways can they be seated if Alice and Ben must **not** sit next to each other?
> (c) Suppose a third engineer, Carlo, joins the restricted group so that no two of Alice, Ben, and Carlo may sit adjacent in a row of 7 chairs (4 other engineers plus those three). How many arrangements are valid?
>
> **Part (a): Block Method (Alice and Ben together).**
> Glue $\{A, B\}$ into 1 block. Together with the other 4 engineers, there are $4 + 1 = 5$ units to permute, and $\{A, B\}$ can swap internally in $2!$ ways:
> $$N_a = 5! \times 2! = 120 \times 2 = 240$$
>
> **Part (b): Complement and Gap check (Alice and Ben not adjacent).**
> By complement from the unconstrained $6! = 720$ arrangements:
> $$N_b = 6! - 5!\, 2! = 720 - 240 = 480$$
> Check by the Gap Method: seat the other 4 engineers in $4! = 24$ ways to create $4 + 1 = 5$ gaps, then place $A$ and $B$ into 2 of those gaps in $P(5, 2) = 20$ ways:
> $$N_b = 4! \times P(5, 2) = 24 \times 20 = 480$$
>
> **Part (c): Gap Method for 3 separated people in 7 chairs.**
> Seat the 4 unrestricted engineers first in $4! = 24$ ways to form $4 + 1 = 5$ gaps (`_ E _ E _ E _ E _`). Place the 3 restricted engineers into 3 distinct gaps so no two touch:
> $$N_c = 4! \times P(5, 3) = 24 \times (5 \times 4 \times 3) = 24 \times 60 = 1{,}440$$
>
> > [!success] Answer
> > **(a) $240$**, **(b) $480$**, and **(c) $1{,}440$**.

---

## 3. Circular permutations and necklace symmetry

In a linear row, Chair 1 is distinguishable from Chair 2 because the row has a left end and a right end. Around an unmarked round table, there is no left end, so rotating everyone clockwise by one seat changes nobody's left or right neighbor and produces the same relative seating.

Because any circular arrangement of $n$ distinct people can be rotated into $n$ identical copies around the table, you divide the $n!$ linear orderings by the $n$ rotations to get $n! / n = (n - 1)!$. A more intuitive way to see $(n - 1)!$ is to **anchor one person**: seat Person 1 anywhere to break the rotational symmetry. Once Person 1 is seated, every other chair has a unique relative label ("one seat to Person 1's left", "two seats to Person 1's left", and so on), so the remaining $n - 1$ people arrange linearly in $(n - 1)!$ ways. For 4 people around a round table, there are $(4 - 1)! = 6$ distinct arrangements (Day 4 Lec #23a).

What if the circular object can be lifted off the table and flipped over, like a beaded necklace, a bracelet, or a plain key ring? Flipping a necklace reverses clockwise into counterclockwise so that every arrangement pairs up with its mirror image. For $n \ge 3$ distinct beads, reflection never duplicates a rotation, so every circular arrangement has been counted twice. Dividing $(n - 1)!$ by $2$ yields the necklace formula: 8 distinct beads form $(8 - 1)!/2 = 2{,}520$ necklaces (Day 4 Lec #23b), and 10 distinct beads form $(10 - 1)!/2 = 181{,}440$ bracelets (Day 4 TH #41).

> [!info] Circular and Reflection-Symmetric Permutations
> **Fixed-orientation circle (round table).** For $n$ distinct objects where rotations are equivalent but reflections are distinct:
> $$P_{\text{circ}}(n) = (n - 1)!$$
>
> **Flippable circle (necklace, bracelet, plain key ring).** For $n \ge 3$ distinct objects where both rotations and flips are equivalent:
> $$P_{\text{ring}}(n) = \frac{(n - 1)!}{2}$$
>
> **Anchored circle (reserved seat or fixed landmark).** If even **one** chair is distinguished (such as "the hostess reserves her own seat" or seats are numbered), rotational symmetry is broken immediately and the remaining $n - 1$ people permute linearly in $(n - 1)!$ ways around that fixed anchor.

The anchoring method also simplifies circular seating with restrictions. Consider three recurring board setups:
1. When 5 engineers and 4 nurses sit at a round table with all 4 nurses together (Day 4 Lec #26 / TH #56), glue the 4 nurses into 1 block. That leaves $5 + 1 = 6$ units around the circle in $(6 - 1)! = 5!$ ways, and the 4 nurses permute inside their block in $4!$ ways for $5! \times 4! = 120 \times 24 = 2{,}880$ arrangements.
2. When 10 people sit at a round table with a married couple directly opposite each other (Day 4 Lec #24), anchor the husband in any seat (1 way to fix the rotation). His wife is forced into the single seat directly across from him (1 way), and the remaining 8 people fill the 8 now-distinguished seats in $8! = 40{,}320$ ways.[^opposite-rotation]
3. When 4 married couples (4 women and 4 men) sit alternating around a round table and the hostess reserves a specific chair for herself (Day 4 Lec #27 / TH #6), her reserved chair locks the table's orientation (1 choice). The other 3 women occupy the remaining 3 women's chairs in $3! = 6$ ways, and the 4 men occupy the 4 interleaved men's chairs in $4! = 24$ ways for $3! \times 4! = 144$ arrangements. The exact same count $3! \times 4! = 144$ holds even if no seat is reserved, because you can anchor the hostess to remove rotational symmetry.

![[comb-03-circular-vs-necklace-symmetry.webp|480]]
*Figure 3. Symmetry reduction from linear rows ($n!$) to round tables ($(n-1)!$) and flippable necklaces ($(n-1)!/2$), illustrated for $n = 4$.*

> [!tip] Quick fact
> Never divide by $2$ for people at a round table: flipping a table upside down is not a seating arrangement, and swapping your left neighbor with your right neighbor produces a different table. Divide by $2$ **only** for 3D flippable rings (necklaces, bracelets, plain key rings) with $n \ge 3$.

> [!example] Worked Example 3: Circular Seating with Restrictions (Day 4 Lec #26 & #27)
> (a) In how many ways can 5 engineers and 4 nurses be seated around a round table if all 4 nurses must sit together?
> (b) In how many ways can 4 married couples sit around a round table so that men and women alternate, given that the hostess reserves her own chair?
>
> **Part (a): Block Method on a circle.**
> Treat the 4 nurses as 1 block. Together with the 5 engineers, there are $5 + 1 = 6$ units to place around the round table:
> $$N_{\text{units}} = (6 - 1)! = 5! = 120$$
> Permute the 4 nurses inside their block:
> $$N_{\text{internal}} = 4! = 24$$
> Multiply by the Fundamental Counting Principle:
> $$N_a = 5! \times 4! = 120 \times 24 = 2{,}880$$
>
> **Part (b): Anchored alternating circle.**
> Place the hostess in her reserved chair ($1$ way). That single placement fixes the rotation and marks which 3 other seats belong to women and which 4 seats belong to men.
> Arrange the remaining 3 women in the 3 remaining women's seats:
> $$N_{\text{women}} = 3! = 6$$
> Arrange the 4 men in the 4 interleaved men's seats:
> $$N_{\text{men}} = 4! = 24$$
> Multiply the independent stages:
> $$N_b = 1 \times 3! \times 4! = 6 \times 24 = 144$$
>
> > [!success] Answer
> > **(a) $2{,}880$** arrangements; **(b) $144$** arrangements.

---

## 4. Combinations and binomial identities

A **combination** is an unordered selection of objects. When selecting a committee of 4 members, drawing 6 winning Lotto numbers, or choosing 5 questions to answer on an exam, changing the order in which you pick the same elements does not create a new outcome.

Every unordered subset of size $r$ can be arranged linearly in $r!$ ways. Therefore, the number of permutations $P(n, r)$ equals the number of combinations $C(n, r)$ multiplied by $r!$. Dividing out that internal ordering gives the combination formula directly:

> [!info] Combinations and Subset Identities
> **Combination formula.** The number of ways to choose $r$ objects from $n$ distinct objects without regard to order ($0 \le r \le n$) is
> $$C(n, r) = {_nC_r} = \binom{n}{r} = \frac{P(n, r)}{r!} = \frac{n!}{r!\, (n - r)!}$$
>
> **Complementary symmetry.** Choosing $r$ items to include is identical to choosing $n - r$ items to leave behind:
> $$\binom{n}{r} = \binom{n}{n - r}$$
>
> **Pascal's identity.** Partitioning all $r$-subsets of an $n$-element set by whether a particular element $x$ is included or excluded yields
> $$\binom{n}{r} = \binom{n - 1}{r - 1} + \binom{n - 1}{r}$$
>
> **Total subsets and nonempty subsets.** Because each of $n$ distinct items is either included or excluded (2 choices per item), the total number of subsets of all sizes is
> $$\sum_{r=0}^{n} \binom{n}{r} = 2^n$$
> Requiring **at least one** item removes only the empty set $\binom{n}{0} = 1$, so $2^n - 1$ nonempty subsets remain.

These four identities resolve standard MESL board items directly. In Philippine Lotto 6/42, drawing 6 numbers out of 42 without order gives $C(42, 6) = 5{,}245{,}786$ possible tickets (Day 4 Lec #28 / TH #26). When specific items are mandatory, lock them in first and reduce both $n$ and $r$: picking 5 courses from 9 when 2 specific courses are compulsory leaves $C(7, 3) = 35$ choices (Day 4 Lec #29), and forming a 5-player basketball quintet from 15 players when the captain must play leaves $C(14, 4) = 1{,}001$ lineups (Day 4 Lec #30). When selections span multiple pools, multiply the independent combinations: hiring 7 men and 4 women from 9 male and 6 female applicants gives $C(9, 7) \times C(6, 4) = 36 \times 15 = 540$ groups (Day 4 TH #90), and answering 8 of 12 exam questions with *exactly* 5 from the first 6 questions forces 3 from the last 6, so the total is $C(6, 5) \times C(6, 3) = 6 \times 20 = 120$ ways (Day 4 TH #14). Finally, for subset sums, inviting 1 or more of 5 friends to dinner gives $2^5 - 1 = 31$ ways (Day 4 Lec #32), while inviting 3 or more of 5 friends sums the upper tail: $C(5, 3) + C(5, 4) + C(5, 5) = 10 + 5 + 1 = 16$ ways, which is half of $2^5 = 32$ by complementary symmetry (Day 4 Lec #31).

The most important hybrid workflow in combinatorics is **Choose-Then-Arrange**. Whenever a problem selects items from *multiple pools* and then arranges all selected items in a line, **never** multiply raw permutations from each pool alone (which ignores how the pools interleave). Instead, separate membership from ordering: first choose the items from each pool using combinations, then multiply by the factorial of the total selected items.

![[comb-04-pascal-and-decision-matrix.webp|480]]
*Figure 4. (a) Four-quadrant model selector by order and repetition; (b) Pascal's triangle showing symmetry, Pascal's identity, and row sums $2^n$.*

> [!tip] Quick fact
> Whenever a problem asks for "words" or "lineups" built from **two or more distinct pools** (such as consonants and vowels, or men and women), execute two separate steps: **Step 1 (Choose)** using $\binom{n_1}{r_1}\binom{n_2}{r_2}$, then **Step 2 (Arrange)** by multiplying by $(r_1 + r_2)!$.

> [!example] Worked Example 4: Choose-Then-Arrange and Multi-Pool Counting (Day 4 TH #76 & #90)
> (a) From 7 consonants and 5 vowels, how many 7-letter words (meaningful or not) can be formed consisting of 4 different consonants and 3 different vowels?
> (b) A plant supervisor must hire 7 men and 4 women from 9 male and 6 female applicants. How many hiring groups are possible?
>
> **Part (a): Choose from two pools, then arrange all 7 letters.**
> Step 1 (choose 4 consonants from 7 and 3 vowels from 5):
> $$N_{\text{choose}} = \binom{7}{4} \times \binom{5}{3} = 35 \times 10 = 350$$
> Step 2 (arrange the 7 distinct chosen letters in a row):
> $$N_{\text{arrange}} = 7! = 5{,}040$$
> Multiply both stages:
> $$N_a = 350 \times 5{,}040 = 1{,}764{,}000$$
>
> **Part (b): Pure unordered selection from two pools.**
> Since all 7 male roles and 4 female roles are equivalent hiring slots (no titles assigned), order does not matter:
> $$N_b = \binom{9}{7} \times \binom{6}{4} = \binom{9}{2} \times \binom{6}{2} = 36 \times 15 = 540$$
>
> > [!success] Answer
> > **(a) $1{,}764{,}000$** words; **(b) $540$** hiring groups.

---

## 5. Partitioning, geometric counting, inclusion-exclusion, and stars and bars

Once the core permutation and combination machinery is solid, five higher-yield MESL structures build directly on top of it: multinomial partitions, geometric counting, inclusion-exclusion (Venn diagrams), stars and bars, and the pigeonhole principle.

### Multinomial partitioning (labeled vs. unlabeled groups)
Distributing $n$ distinct objects into $k$ **labeled** (distinguishable) boxes of fixed sizes $n_1, n_2, \dots, n_k$ is algebraically identical to arranging $n$ letters with repeats:
$$N_{\text{labeled}} = \binom{n}{n_1}\binom{n - n_1}{n_2}\cdots\binom{n_k}{n_k} = \frac{n!}{n_1!\, n_2!\, \dots\, n_k!}$$
For example, handing 2 ten-centavo coins, 3 twenty-five-centavo coins, and 5 one-peso coins to 10 distinct children (one coin per child) partitions the 10 children into three labeled coin groups in $10!/(2!\, 3!\, 5!) = 2{,}520$ ways (Day 5 Lec #35). Likewise, assigning 7 scientists to 1 triple room and 2 **labeled** double rooms (say Room 201 and Room 202) gives $7!/(3!\, 2!\, 2!) = 210$ ways (Day 4 TH #83). If the two double rooms were **unlabeled** (indistinguishable groups of equal size 2), swapping the two double-room rosters would not create a new grouping, so you would divide by $2!$ to get $210/2 = 105$.[^room-distinguishability]

### Geometric counting
Any geometric figure defined by vertices in general position (no 3 points collinear, such as vertices of a convex $n$-gon or points on a circle) translates straight into combinations. Every pair of vertices determines one chord, line segment, or handshake, so there are $\binom{n}{2} = \frac{n(n-1)}{2}$ pairs; setting $\binom{n}{2} = 66$ handshakes gives $n(n-1) = 132 \implies n = 12$ people (Day 4 TH #32). To count diagonals of a convex $n$-gon, subtract the $n$ perimeter sides from the $\binom{n}{2}$ vertex pairs:
$$D = \binom{n}{2} - n = \frac{n(n - 3)}{2}$$
For a regular hexagon ($n = 6$), this produces $D = 6(3)/2 = 9$ diagonals. Similarly, every triple of non-collinear vertices forms one triangle, so an $n$-gon has $\binom{n}{3}$ triangles, and a regular hexagon yields $\binom{6}{3} = 20$ triangles (Day 4 TH #69 / Day 5 TH #65). If $k$ of the $n$ points lie on a single straight line, subtract the $\binom{k}{3}$ degenerate triples.

### Inclusion-exclusion principle and 3-set Venn diagrams
When cases **overlap**, you cannot add their sizes directly because that double-counts every element in the intersection. The **Inclusion-Exclusion Principle** corrects the overcount by alternating signs:

> [!info] Inclusion-Exclusion (2-Set and 3-Set Formulas)
> For two finite sets $A$ and $B$:
> $$|A \cup B| = |A| + |B| - |A \cap B|$$
> For three finite sets $A$, $B$, and $C$:
> $$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C|$$

The 2-set formula also sets tight **feasibility bounds** on intersections. If 100 persons are surveyed with 72 visiting station $P$ and 52 visiting station $Q$ (AERC Day 04, Venn #2), then $|P \cup Q| \le 100$ forces $|P \cap Q| \ge 72 + 52 - 100 = 24$, while $|P \cap Q| \le \min(72, 52) = 52$. Any claimed overlap outside $[24, 52]$ (such as $20$) is mathematically impossible.

When filling a 3-set Venn diagram by hand, always work **from the center outward**: place $|A \cap B \cap C|$ first, subtract it from each pairwise total to get the "two-only" petals, and finally subtract the three surrounding regions from each set total to get the "one-only" regions.

### Stars and bars (combinations with repetition)
Suppose you must distribute $n$ **identical** spare bearings into $k$ **labeled** storage bins. Because the bearings are identical, only the *count* inside each bin matters: you are solving $x_1 + x_2 + \dots + x_k = n$. Imagine lining up $n$ stars (`*`) and inserting $k - 1$ vertical bars (`|`) to divide them into $k$ bins. Choosing which $k - 1$ positions out of $n + k - 1$ total symbols become bars gives the **stars and bars** formula:

> [!info] Stars and Bars and the Pigeonhole Principle
> **Non-negative integer solutions** ($x_i \ge 0$, empty bins allowed):
> $$N_{\text{non-neg}} = \binom{n + k - 1}{k - 1} = \binom{n + k - 1}{n}$$
> **Positive integer solutions** ($x_i \ge 1$, at least one item per bin): pre-place 1 item in each of the $k$ bins, then distribute the remaining $n - k$ identical items:
> $$N_{\text{pos}} = \binom{n - 1}{k - 1} \qquad (n \ge k)$$
> **Pigeonhole Principle (generalized).** If $N$ items are placed into $k$ categories, at least one category contains $\lceil N / k \rceil$ items. To **guarantee** at least $m$ items in the same category, you need a minimum of
> $$N_{\min} = k(m - 1) + 1$$

For 6 identical bearings into 4 labeled bins, allowing empty bins gives $\binom{6 + 4 - 1}{4 - 1} = \binom{9}{3} = 84$ distributions, while requiring at least 1 bearing per bin gives $\binom{6 - 1}{4 - 1} = \binom{5}{3} = 10$ distributions. For the Pigeonhole Principle, consider a bin containing mixed resistors of 5 distinct color codes: the worst case before hitting 3 matching resistors is drawing 2 of every color ($5 \times 2 = 10$), so the 11th draw ($5(3 - 1) + 1 = 11$) guarantees 3 of the same color.

![[comb-05-geometric-and-venn-counting.webp|480]]
*Figure 5. (a) Geometric counting on a regular hexagon: 20 triangles and 9 diagonals (Day 4 TH #69); (b) center-outward 3-set Venn decomposition of ME board reviewees totaling 158 (Day 4 Lec #38).*

> [!tip] Quick fact
> Before choosing between **multinomial** and **stars and bars**, check whether the items being distributed are **distinct** (people, numbered cards $\to$ multinomial $\frac{n!}{n_1!\cdots n_k!}$) or **identical** (indistinguishable coins, identical bolts $\to$ stars and bars $\binom{n+k-1}{k-1}$).

> [!example] Worked Example 5: 3-Set Venn Diagram and Inclusion-Exclusion (Day 4 Lec #38)
> A review center surveyed its Mechanical Engineering board reviewees on which subjects they passed on a diagnostic exam: 119 passed MESL ($M$), 104 passed PIPE ($P$), and 115 passed MDSP ($D$). Pairwise totals were 78 passing both $M$ and $P$, 71 passing both $P$ and $D$, and 85 passing both $M$ and $D$, while 54 passed all three subjects.[^venn-only-misprint] Assuming every surveyed reviewee passed at least one subject, how many reviewees were surveyed, and how many passed **only** MDSP?
>
> **Step 1: Total union by Inclusion-Exclusion.**
> $$|M \cup P \cup D| = |M| + |P| + |D| - |M \cap P| - |P \cap D| - |M \cap D| + |M \cap P \cap D|$$
> $$|M \cup P \cup D| = 119 + 104 + 115 - 78 - 71 - 85 + 54 = 158$$
>
> **Step 2: Center-outward check for the "only MDSP" region.**
> Subtract the triple intersection ($54$) from each pairwise intersection involving $D$:
> $$|P \cap D \text{ only}| = 71 - 54 = 17$$
> $$|M \cap D \text{ only}| = 85 - 54 = 31$$
> Subtract all three interior pieces from $|D| = 115$:
> $$|D \text{ only}| = 115 - (17 + 31 + 54) = 115 - 102 = 13$$
> (Quick sanity check across all 7 regions: $10 + 9 + 13 + 24 + 17 + 31 + 54 = 158$.)
>
> > [!success] Answer
> > **$158$** reviewees in total; **$13$** passed only MDSP.

---

## 6. Self-checks

Work each item on paper first, then open the folded answer to verify your method and arithmetic.

> [!question]- Self-Check 1: Even 4-Digit Numbers with Zero
> How many 4-digit even numbers can be formed from the digits $\{0, 1, 2, 3, 4, 5\}$ without repetition?
>
> > [!success]- Answer
> > Split by the units digit (even digits are $\{0, 2, 4\}$):
> > - **Case 1 (units $= 0$):** $5 \times 4 \times 3 \times 1 = 60$.
> > - **Case 2 (units $= 2$ or $4$):** $4 \times 4 \times 3 \times 2 = 96$ (first slot excludes $0$ and the chosen units digit; $0$ returns for the hundreds slot).
> > - **Total:** $60 + 96 = \mathbf{156}$.

> [!question]- Self-Check 2: Plain Key Ring Symmetry
> In how many distinguishable ways can 5 different keys be placed on a plain circular key ring?
>
> > [!success]- Answer
> > A plain key ring can be rotated and flipped over, so apply the necklace formula for $n = 5$:
> > $$N = \frac{(5 - 1)!}{2} = \frac{24}{2} = \mathbf{12}$$

> [!question]- Self-Check 3: Bookshelf Block Restriction
> Eight different engineering textbooks are arranged on a shelf; three of them form a thermodynamics set. In how many ways can all 8 books be shelved if the 3 thermodynamics volumes must stay together?
>
> > [!success]- Answer
> > Glue the 3-volume set into 1 block. You then permute $5 + 1 = 6$ units linearly ($6! = 720$) and permute the 3 volumes inside the block ($3! = 6$):
> > $$N = 6! \times 3! = 720 \times 6 = \mathbf{4{,}320}$$

> [!question]- Self-Check 4: Geometric Counting on a Circle
> Ten distinct points lie on the circumference of a circle. How many chords and how many inscribed triangles can be formed using these points as vertices?
>
> > [!success]- Answer
> > No three points on a circle are collinear, so every pair forms a chord and every triple forms a triangle:
> > $$\text{Chords} = \binom{10}{2} = \mathbf{45}, \qquad \text{Triangles} = \binom{10}{3} = \mathbf{120}$$

> [!question]- Self-Check 5: Committee with an "At Least" Condition
> A safety committee of 5 members is selected from 6 engineers and 4 technicians. How many committees contain at least 3 engineers?
>
> > [!success]- Answer
> > Sum the disjoint cases of 3, 4, or 5 engineers:
> > $$N = \binom{6}{3}\binom{4}{2} + \binom{6}{4}\binom{4}{1} + \binom{6}{5}\binom{4}{0} = (20)(6) + (15)(4) + (6)(1) = 120 + 60 + 6 = \mathbf{186}$$

> [!question]- Self-Check 6: Stars and Bars with Minimum Allocation
> In how many ways can 8 identical hex bolts be distributed among 3 labeled bins if each bin must receive at least 1 bolt?
>
> > [!success]- Answer
> > Positive integer solutions to $x_1 + x_2 + x_3 = 8$ ($n = 8, k = 3$):
> > $$N = \binom{n - 1}{k - 1} = \binom{8 - 1}{3 - 1} = \binom{7}{2} = \mathbf{21}$$

> [!question]- Self-Check 7: Pigeonhole Guarantee
> A parts drawer holds loose resistors in 5 distinct color codes (with plenty of each color). What is the minimum number of resistors you must pull blindfolded to guarantee at least 3 resistors of the same color?
>
> > [!success]- Answer
> > Worst case before hitting 3 of one color is drawing $m - 1 = 2$ of every color ($5 \times 2 = 10$). The next draw guarantees a third match:
> > $$N_{\min} = k(m - 1) + 1 = 5(3 - 1) + 1 = \mathbf{11}$$

---

## Board-Exam Solving Guide (Under 3 Minutes)

Every MESL combinatorics problem falls into one of six recurring patterns. Identify the pattern in the first 15 seconds, then run the matching procedure.

### Pattern 1: Sequential slots and digit formation
- **Spot it.** Keywords like "how many routes," "4-digit numbers," "even/odd," "greater than 5,000," "with/without repetition."
- **3-Minute Steps.** Draw one box per slot. Fill the most constrained slot first (leading digit or parity). If $0$ is in the pool *and* the units digit is restricted (even, odd, divisible by 5), split into Case 1 (units $= 0$) and Case 2 (units $\ne 0$), compute each product, and add.
- **Traps & conventions.** Forgetting that $0$ cannot sit in the leading slot; forgetting that $0$ *re-enters* the pool for the second slot in Case 2; confusing "distinct digits" (falling product) with "repetition allowed" ($n^r$).
- **Sanity check.** Your answer must be strictly less than $n^r$ (repetition allowed) and strictly less than the unconstrained count without parity or threshold restrictions.

### Pattern 2: Linear permutations with repeats or adjacency
- **Spot it.** Rearranging letters of a word, seating people in a row, flags in a vertical line, "together," "never adjacent," "alternating."
- **3-Minute Steps.** For repeated letters, count total length $n$ and every multiplicity $n_i > 1$, then compute $n! / \prod n_i!$. For "together," glue into 1 block: $(n - k + 1)!\, k!$. For 2 separated items, use complement $n! - (n - 1)!\, 2!$; for 3 or more separated items, use the Gap Method $m!\, P(m + 1, k)$.
- **Traps & conventions.** Applying complement to 3+ separated items (misses pairs still touching); forgetting the internal $k!$ inside a glued block; forgetting the factor of $2$ in equal-size alternating rows ($2 \cdot m!\, m!$).
- **Sanity check.** Verify the sum of repeated-letter multiplicities equals $n$ (counting singletons as $1!$), and verify every restricted count is smaller than $n!$.

### Pattern 3: Circular tables and necklaces
- **Spot it.** "Round table," "circular arrangement," "necklace," "bracelet," "key ring," "opposite each other," "reserved seat."
- **3-Minute Steps.** Anchor 1 element (or use the stated reserved seat) to remove rotational symmetry. Count the remaining $(n - 1)$ elements linearly and apply Block or Alternating rules as needed. Divide by $2$ **only** if the physical object can be flipped over (necklace, bracelet, plain key ring) with $n \ge 3$.
- **Traps & conventions.** Dividing by $2$ on a round-table seating problem; multiplying by $2$ when placing a couple opposite each other at an unmarked round table (rotating $180^\circ$ swaps their seats automatically).
- **Sanity check.** Compare against $(n - 1)!$: a restricted round-table count must not exceed $(n - 1)!$, and a necklace count is exactly half of $(n - 1)!$.

### Pattern 4: Combinations and choose-then-arrange
- **Spot it.** "Committee," "delegation," "Lotto," "at least/at most $k$," "invite 1 or more," or forming ordered words/lineups from two separate pools.
- **3-Minute Steps.** If order is irrelevant, multiply $\binom{n_i}{r_i}$ across pools (and sum across disjoint "at least" cases, or use complement $2^n - 1$ for "at least one"). If items are chosen from multiple pools *and then arranged*, compute $\binom{n_1}{r_1}\binom{n_2}{r_2} \times (r_1 + r_2)!$.
- **Traps & conventions.** Using $P(n, r)$ for an untitled committee; multiplying $P(n_1, r_1) \times P(n_2, r_2)$ instead of Choose-Then-Arrange (which omits the ways the two pools interleave); forgetting to subtract $1$ from $2^n$ for "at least one."
- **Sanity check.** Check $\binom{n}{r} = \binom{n}{n-r}$ and verify that the upper indices sum to the total pool while the lower indices sum to the chosen team size.

### Pattern 5: Partitions and geometric counting
- **Spot it.** Dividing $n$ distinct items into groups of sizes $n_1, n_2, \dots, n_k$; handshakes, chords, diagonals, triangles from vertices.
- **3-Minute Steps.** For labeled groups, compute $n! / (n_1!\, n_2!\cdots n_k!)$; if $m$ groups are unlabeled and share the same size, divide by $m!$. For convex $n$-gons or points on a circle: chords/handshakes $= \binom{n}{2}$, diagonals $= \binom{n}{2} - n$, triangles $= \binom{n}{3}$.
- **Traps & conventions.** Forgetting to subtract the $n$ polygon edges when counting diagonals; solving $\binom{n}{2} = H$ as $n^2 = 2H$ instead of $n(n - 1) = 2H$.
- **Sanity check.** For small $n$ (a square $n = 4$ has 2 diagonals and 4 triangles), test your formula mentally before substituting the exam's $n$.

### Pattern 6: Inclusion-exclusion and stars and bars
- **Spot it.** Survey totals with "both" and "all three"; distributing *identical* objects into labeled bins; "minimum draws to guarantee $m$ of the same kind."
- **3-Minute Steps.** For 3-set Venn problems, draw three circles, fill the center $|A \cap B \cap C|$ first, peel outward to pairwise-only and single-only regions, and verify the sum against the inclusion-exclusion formula. For identical items into $k$ bins, use $\binom{n + k - 1}{k - 1}$ (empty allowed) or $\binom{n - 1}{k - 1}$ ($\ge 1$ per bin). For guarantees, compute $k(m - 1) + 1$.
- **Traps & conventions.** Confusing "A and B" (full intersection, includes center) with "only A and B" (excludes center); using stars and bars on *distinct* objects instead of identical ones.
- **Sanity check.** Every individual Venn region must be non-negative; if any region turns negative, check whether the given pairwise numbers are full intersections or "only" regions.

---

## Appendix A. Formula sheet

| Model / Principle | Formula | Key Condition |
| :--- | :--- | :--- |
| Multiplication Principle (FCP) | $N = n_1 \cdot n_2 \cdots n_k$ | Sequential stages (AND) |
| Addition Principle | $N = |A_1| + |A_2| + \dots + |A_m|$ | Mutually exclusive cases (OR) |
| Ordered with repetition | $N = n^r$ | Order matters, replacement allowed |
| Linear permutation (distinct) | $P(n, r) = \dfrac{n!}{(n - r)!}$ | Order matters, no repetition ($r \le n$) |
| Repeated-element permutation | $P = \dfrac{n!}{n_1!\, n_2! \cdots n_k!}$ | $n$ items with identical groups $\sum n_i = n$ |
| Block Method ($k$ together) | $N = (n - k + 1)!\, k!$ | Linear row of $n$ distinct items |
| Gap Method ($k$ separated) | $N = m!\, P(m + 1, k)$ | $m$ unrestricted, $k$ separated ($k \le m + 1$) |
| Circular permutation (table) | $P_{\text{circ}} = (n - 1)!$ | Rotations equal, reflections distinct |
| Necklace / bracelet / key ring | $P_{\text{ring}} = \dfrac{(n - 1)!}{2}$ | Rotations and flips equal ($n \ge 3$) |
| Combination (unordered) | $C(n, r) = \dbinom{n}{r} = \dfrac{n!}{r!\, (n - r)!}$ | Order irrelevant, no repetition |
| Total / nonempty subsets | $2^n$ / $2^n - 1$ | Each of $n$ items in or out |
| Pascal's identity | $\dbinom{n}{r} = \dbinom{n - 1}{r - 1} + \dbinom{n - 1}{r}$ | Recursive / committee split |
| Labeled multinomial partition | $N = \dfrac{n!}{n_1!\, n_2! \cdots n_k!}$ | Distinct items into labeled groups |
| Polygons (chords / diag / $\triangle$) | $\dbinom{n}{2}$ / $\dfrac{n(n - 3)}{2}$ / $\dbinom{n}{3}$ | Convex $n$-gon or points on a circle |
| 3-Set Inclusion-Exclusion | $\sum |A_i| - \sum |A_i \cap A_j| + |A_1 \cap A_2 \cap A_3|$ | Overlapping finite sets |
| Stars and bars ($\ge 0$ / $\ge 1$) | $\dbinom{n + k - 1}{k - 1}$ / $\dbinom{n - 1}{k - 1}$ | $n$ identical items into $k$ labeled bins |
| Generalized Pigeonhole | $N_{\min} = k(m - 1) + 1$ | Guarantee $m$ matches across $k$ types |

---

## Appendix B. Board traps

1. **Zero in the leading slot.** When forming an $r$-digit number from a pool containing $0$, the leading slot never gets $0$, yet $0$ returns to the pool for the second slot (Day 4 TH #3).
2. **Skipping case-splitting on even numbers with $0$.** Multiplying `(nonzero choices) x ... x (even choices)` fails because $0$ is both an even digit and a banned leading digit; split into `units = 0` and `units != 0` (Day 4 TH #79).
3. **Using complement for 3+ separated items.** Subtracting $(n - 2)!\, 3!$ from $n!$ removes only cases where *all three* sit together while pairs can still touch; use the Gap Method instead.
4. **Forgetting internal block permutations.** Gluing 5 teachers into 1 block gives $5!$ arrangements of the 5 units, which must still be multiplied by $5!$ for the teachers' order inside the block (Day 4 Lec #17).
5. **Dividing by 2 on a round table.** People seated at a table distinguish left from right; divide by $2$ only for flippable rings such as necklaces, bracelets, and plain key rings (Day 4 Lec #23a vs. #23b).
6. **Double-counting opposite seats on an unmarked circle.** Anchoring Person A fixes both the rotation and Person B's opposite seat; multiplying by $2$ double-counts the $180^\circ$ rotation (Day 4 Lec #24).
7. **Forgetting the factor of 2 in equal-size alternating rows.** Five sons and 5 daughters alternating in a line can begin with either a son or a daughter ($2 \times 5!\, 5!$); around a round table, rotation removes that factor of $2$.
8. **Multiplying raw permutations across two pools.** Choosing 4 consonants and 3 vowels to form 7-letter words is $\binom{7}{4}\binom{5}{3}\cdot 7!$, not $P(7, 4) \times P(5, 3)$, because the consonants and vowels interleave across all 7 slots (Day 4 TH #76).
9. **Forgetting to subtract 1 for "at least one" subset.** The total subset count $2^n$ includes the empty set; inviting 1 or more of 5 friends is $2^5 - 1 = 31$, not $32$ (Day 4 Lec #32).
10. **Counting polygon sides as diagonals.** The $\binom{n}{2}$ pairs of vertices of an $n$-gon include its $n$ perimeter sides; subtract $n$ to get $n(n - 3)/2$ diagonals.
11. **Confusing "A and B" with "only A and B" in Venn diagrams.** Full pairwise intersections include the triple center $|A \cap B \cap C|$; subtract the center before filling the two-only petals (Day 4 Lec #38).
12. **Mixing up distinct vs. identical objects in distribution problems.** Distributing distinct items into labeled bins uses the multinomial coefficient $n! / \prod n_i!$, whereas distributing identical items uses stars and bars $\binom{n + k - 1}{k - 1}$.

---

## Appendix C. Source index and figure specifications

### Source index
- AERC Mathematics (Algebra) Day 03 (pp. 4-5): linear permutations, factorial notation, repeated-element words (`BANANA`), circular permutations.
- AERC Mathematics (Algebra) Day 04 (pp. 1-4): combinations, subset identities, 2-set Venn feasibility bounds (100-person station problem).
- Capote & Mandawe, *Complete Engineering Mathematics & Sciences*, Ch. 1 (pp. 14-20): Fundamental Counting Principle, `MISSISSIPPI` repeated-element permutations, combinations, and geometric counting.
- Day 4 Algebra 4 Lecture Problems: #8 (10 doors), #9 (Olongapo-Iba-Dagupan round trip), #10-11 (4-digit codes and $>5{,}000$), #12 (10-item MCQ), #13 (6 signal flags), #15 (`TRIANGLE`), #16 (5 of 8 consecutive seats), #17 (engineers and teachers block), #18 (alternating sons and daughters), #19 (6 in a line, 2 not adjacent), #20 (`PHILIPPINES`), #21 (10 colored flags), #23a/b (round table vs. necklace), #24 (10 at round table, couple opposite), #26 (engineers and nurses round table), #27 (4 alternating couples, hostess seat), #28-32 (Lotto 6/42, compulsory courses, basketball quintet, dinner invitations), #38 (3-set ME board Venn diagram).
- Day 4 Algebra 4 Take Home Problems: #3 (4-digit from $\{0,2,4,6,8,9\}$), #6 (alternating couples), #14 (exam questions from two halves), #26 (Lotto 6/42), #32 (66 handshakes), #41 (10-bead bracelet), #56 (engineers and nurses circle), #69 (hexagon triangles), #76 (consonants and vowels words), #79 (even 4-digit from $\{0,1,2,5,6,9\}$), #83 (7 scientists into hotel rooms), #90 (hiring 7 men and 4 women).
- Day 5 Probability & Statistics Problems: Lec #35 (10 coins to 10 children multinomial), TH #65 (hexagon triangles).
- Walpole et al. (9th ed., Ch. 2) & Montgomery & Runger (7th ed., Ch. 2): formal counting axioms and multinomial partitioning aligned with [[Probability & statistics]].

### Figure specifications
- **`comb-01-counting-tree-and-digits.webp` (Section 1):** Two-panel schematic showing (a) the 4-stage Olongapo-Iba-Dagupan round-trip network ($5 \times 6 \times 5 \times 4 = 600$) and (b) the 2-case digit-slot breakdown for even 4-digit numbers from $\{0, 1, 2, 5, 6, 9\}$ ($60 + 96 = 156$).
- **`comb-02-linear-restrictions-and-blocks.webp` (Section 2):** Stacked diagram contrasting the Block Method (5 glued teachers + 4 engineers $= 5! \times 5! = 14{,}400$) against the Gap Method (4 fixed people creating 5 gaps for 2 separated people $= 4! \times P(5, 2) = 480$).
- **`comb-03-circular-vs-necklace-symmetry.webp` (Section 3):** Three-panel symmetry comparison for $n = 4$ showing linear arrangements ($4! = 24$), rotational equivalence on a round table ($3! = 6$), and reflectional equivalence on a flippable necklace ($3!/2 = 3$).
- **`comb-04-pascal-and-decision-matrix.webp` (Section 4):** Two-panel reference pairing (a) the $2 \times 2$ Order vs. Repetition model selector ($n^r$, $P(n, r)$, $\binom{n+r-1}{r}$, $\binom{n}{r}$) with (b) Pascal's triangle rows $n = 0$ to $5$ highlighting Pascal's identity and row sums $2^n$.
- **`comb-05-geometric-and-venn-counting.webp` (Section 5):** Two-panel diagram showing (a) a regular hexagon with all 9 diagonals and an inscribed triangle ($\binom{6}{3} = 20$) and (b) the center-outward 3-set Venn diagram for the 158 ME board reviewees (Day 4 Lec #38).

---

[^opposite-rotation]: **Source discrepancy (Day 4 Lec #24).** The printed handout lists Option A as `80,640` ($2 \times 8!$) and Option C as `40,680` (a typographical misprint of $40{,}320$), and also switches the couple's names mid-problem. Around an unmarked round table, seating one spouse anchors the rotation and forces the other spouse into the single opposite chair, so $8! = 40{,}320$ arrangements remain; multiplying by $2$ double-counts the $180^\circ$ rotation.
[^venn-only-misprint]: **Source wording discrepancy (Day 4 Lec #38).** The handout prints "only MESL and PIPE" (78), "only PIPE and MDSP" (71), and "only MESL and MDSP" (85), alongside 54 passing all three. Taken literally, "only" would force $|M| \ge 78 + 85 + 54 = 217 > 119$, which is impossible. The intended values are the full pairwise intersections ($|M \cap P| = 78$, $|P \cap D| = 71$, $|M \cap D| = 85$), yielding $|M \cup P \cup D| = 158$ (Option A) with all 7 Venn regions strictly positive.
[^room-distinguishability]: **Room-labeling convention (Day 4 TH #83).** Standard review handouts treat the two double hotel rooms as distinguishable room numbers, so the count is $7!/(3!\, 2!\, 2!) = 210$ (Option A). If a problem instead asks for *unlabeled* teams of sizes 3, 2, and 2, divide by $2!$ for the two equal-sized teams to get $105$.
