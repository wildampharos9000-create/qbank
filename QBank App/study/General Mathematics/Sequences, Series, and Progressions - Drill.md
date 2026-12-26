---
type: drill-set
generated: drill_to_md
drill: gmath-sequences-series-and-progressions
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Sequences, Series, and Progressions"
companion: "[[Sequences, Series, and Progressions - Reviewer]]"
tags:
  - drill
---
# Sequences, Series, and Progressions - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Sequences, Series, and Progressions - Reviewer]].

## Formulas from memory

> [!question]- SSPF1. The $n$th term of an arithmetic progression (AP) from $a_1$ and from any known term $a_m$, plus the common difference $d$
> $$a_n = a_1 + (n - 1)d = a_m + (n - m)d, \qquad d = \frac{a_n - a_m}{n - m}$$

> [!question]- SSPF2. Sum $S_n$ of the first $n$ terms of a finite arithmetic progression (both forms)
> $$S_n = \frac{n}{2}(a_1 + a_n) = \frac{n}{2}\left[2a_1 + (n - 1)d\right]$$

> [!question]- SSPF3. Arithmetic mean (AM) of two numbers $a$ and $b$, and the step $d$ when inserting $k$ arithmetic means between $a$ and $b$
> $$AM = \frac{a + b}{2}, \qquad d = \frac{b - a}{k + 1}$$ Inserting $k$ means produces $n = k + 2$ total terms.

> [!question]- SSPF4. The $n$th term of a geometric progression (GP) from $a_1$ and from any known term $a_m$, plus the ratio relation
> $$a_n = a_1 r^{n-1} = a_m r^{n-m}, \qquad r^{n-m} = \frac{a_n}{a_m}$$ for $r \neq 0$.

> [!question]- SSPF5. Sum $S_n$ of the first $n$ terms of a finite geometric progression (for $r \neq 1$ and $r = 1$)
> $$S_n = \frac{a_1(1 - r^n)}{1 - r} = \frac{a_1(r^n - 1)}{r - 1} = \frac{a_1 - r a_n}{1 - r} \quad (r \neq 1)$$ When $r = 1$, $S_n = n a_1$.

> [!question]- SSPF6. Geometric mean (GM) of two positive numbers $a$ and $b$, and the common ratio $r$ when inserting $k$ geometric means between $a$ and $b$
> $$GM = \sqrt{ab}, \qquad r = \left(\frac{b}{a}\right)^{\frac{1}{k+1}}$$ Inserting $k$ means produces $n = k + 2$ total terms.

> [!question]- SSPF7. Sum of an infinite geometric progression $S_{\infty}$ and its exact convergence condition
> $$S_{\infty} = \frac{a_1}{1 - r}$$ Converges if and only if $|r| < 1$ (that is, $-1 < r < 1$).

> [!question]- SSPF8. Total vertical distance $D_{\text{total}}$ traveled by a ball dropped from height $H$ that rebounds to fraction $r$ ($0 < r < 1$) on each bounce
> $$D_{\text{total}} = H + 2\left(\frac{rH}{1 - r}\right) = H\left(\frac{1 + r}{1 - r}\right)$$ The first drop $H$ occurs once; every rebound travels up and down.

> [!question]- SSPF9. Harmonic mean (HM) of two nonzero numbers $a$ and $b$, and of $n$ nonzero numbers $x_1, \dots, x_n$
> $$HM = \frac{2ab}{a + b} \quad (a + b \neq 0), \qquad HM = \frac{n}{\sum_{i=1}^{n} \frac{1}{x_i}}$$

> [!question]- SSPF10. Mean identity and inequality ordering linking $AM$, $GM$, and $HM$ for two positive numbers $a$ and $b$
> $$GM^2 = AM \cdot HM \qquad \text{and} \qquad AM \ge GM \ge HM$$ with equality if and only if $a = b$.

> [!question]- SSPF11. Closed-form formula for the $n$th square pyramidal number $P_n$
> $$P_n = \sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}$$ giving $1, 5, 14, 30, 55, 91, \dots$

> [!question]- SSPF12. Exact sum of the factorial infinite series starting at $n = 1$: $\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \dots$
> $$\sum_{n=1}^{\infty} \frac{1}{n!} = e - 1 \approx 1.7183$$ because $e = \sum_{n=0}^{\infty} \frac{1}{n!} = \frac{1}{0!} + \sum_{n=1}^{\infty} \frac{1}{n!}$ and $1/0! = 1$.


## Problems with fresh numbers

### SSPP1

The 6th term of an arithmetic progression is 26 and the 12th term is 50.

> [!question]- Part 1. Find the 18th term $a_{ 18 }$.
> **Hint**
>
> Find $d = (a_k - a_m)/(k - m)$, then $a_n = a_k + (n - k)d$.
>
> **Work**
>
> $d = (50 - 26)/(12 - 6) = 4$; $a_{ 18 } = 50 + (18 - 12)(4) = 74$
>
> **Answer:** $a_n = 74.00$

> [!question]- Part 2. Find the sum of the first 18 terms $S_{ 18 }$.
> **Hint**
>
> Recover $a_1 = a_m - (m - 1)d$, then use $S_n = \frac{n}{2}(a_1 + a_n)$.
>
> **Work**
>
> $a_1 = 26 - (6 - 1)(4) = 6$; $S_{ 18 } = \frac{ 18 }{2}(6 + 74) = 720$
>
> **Answer:** $S_n = 720.0$

### SSPP2

Consider all positive integers divisible by 11 strictly between 228 and 397.

> [!question]- Part 1. How many qualifying integers $n$ are in this interval?
> **Hint**
>
> Find the smallest multiple $a_1 > L$ and largest multiple $a_n < U$, then compute $n = (a_n - a_1)/k + 1$.
>
> **Work**
>
> $a_1 = 231$, $a_n = 396$; $n = (396 - 231)/11 + 1 = 16$
>
> **Answer:** $n = 16.00$

> [!question]- Part 2. Find the sum $S_n$ of all these integers.
> **Hint**
>
> Use $S_n = \frac{n}{2}(a_1 + a_n)$.
>
> **Work**
>
> $S_n = \frac{ 16 }{2}(231 + 396) = 5016$
>
> **Answer:** $S_n = 5,016$

### SSPP3

Insert 5 arithmetic means between 6 and 30.

> [!question]- Part 1. Find the common difference $d$.
> **Hint**
>
> Inserting $k$ means gives $n = k + 2$ terms and $k + 1$ steps: $d = (b - a)/(k + 1)$.
>
> **Work**
>
> $d = (30 - (6))/(5 + 1) = 4$
>
> **Answer:** $d = 4.000$

> [!question]- Part 2. Find the first inserted arithmetic mean $m_1$ and the last inserted arithmetic mean $m_k$.
> **Hint**
>
> $m_1 = a + d$ and $m_k = a + kd = b - d$.
>
> **Work**
>
> $m_1 = 6 + (4) = 10$; $m_k = 6 + 5(4) = 26$
>
> **Answer:** $m_1 = 10.00$; $m_k = 26.00$

### SSPP4

In a geometric progression with positive terms, term $m = 2$ is $a_{ 2 } = 14$ and term $k = 5$ is $a_{ 5 } = 112$.

> [!question]- Part 1. Find the common ratio $r$ and the first term $a_1$.
> **Hint**
>
> Use $r^{k-m} = a_k / a_m$, then $a_1 = a_m / r^{m-1}$.
>
> **Work**
>
> $r^{ 5-2 } = 112/14 \implies r = 2$; $a_1 = 14/(2^{ 2-1}) = 7$
>
> **Answer:** $r = 2.000$; $a_1 = 7.000$

> [!question]- Part 2. Find the sum of the first 6 terms $S_{ 6 }$.
> **Hint**
>
> Use $S_n = \frac{a_1(r^n - 1)}{r - 1}$.
>
> **Work**
>
> $S_{ 6 } = \frac{ 7(2^{ 6 } - 1)}{ 2 - 1} = 441$
>
> **Answer:** $S_n = 441.0$

### SSPP5

A rubber ball is dropped from a height of 38 m. After each bounce, it rebounds to a fraction $r = 0.40$ of the height from which it fell.

> [!question]- Part 1. Find the sum of all upward rebound distances $S_{\text{up}}$ in m.
> **Hint**
>
> The first rebound height is $h_1 = rH$, and $S_{\text{up}} = \frac{h_1}{1 - r}$.
>
> **Work**
>
> $h_1 = (0.40)(38) = 15.20\text{ m}$; $S_{\text{up}} = \frac{ 15.20 }{1 - 0.40 } = 25.33\text{ m}$
>
> **Answer:** $S_up = 25.33$ m

> [!question]- Part 2. Find the total vertical distance $D_{\text{total}}$ traveled by the ball before coming to rest.
> **Hint**
>
> Count the initial drop $H$ once and every rebound twice: $D_{\text{total}} = H + 2S_{\text{up}}$.
>
> **Work**
>
> $D_{\text{total}} = 38 + 2(25.33) = 88.67\text{ m}$
>
> **Answer:** $D_total = 88.67$ m

### SSPP6

The 4th term of a harmonic progression is $1/12$ and the 9th term is $1/27$.

> [!question]- Part 1. Find the 14th term $a_{ 14 }$ of the corresponding reciprocal arithmetic progression.
> **Hint**
>
> Invert the given HP terms to get $a_m$ and $a_k$, solve $d = (a_k - a_m)/(k - m)$, then find $a_n$.
>
> **Work**
>
> $a_{ 4 } = 12$, $a_{ 9 } = 27$, $d = (27 - 12)/(9 - 4) = 3$; $a_{ 14 } = 27 + (14 - 9)(3) = 42$
>
> **Answer:** $a_n = 42.00$

> [!question]- Part 2. Find the 14th term $h_{ 14 }$ of the harmonic progression (as a decimal to 4 decimal places).
> **Hint**
>
> Invert the AP term back: $h_n = 1 / a_n$.
>
> **Work**
>
> $h_{ 14 } = 1/42 = 0.0238$
>
> **Answer:** $h_n = 0.02381$

### SSPP7

Consider the two positive numbers $a = 10$ and $b = 30$.

> [!question]- Part 1. Find their arithmetic mean $AM$ and geometric mean $GM$.
> **Hint**
>
> $AM = (a + b)/2$ and $GM = \sqrt{ab}$.
>
> **Work**
>
> $AM = (10 + 30)/2 = 20.00$; $GM = \sqrt{(10)(30)} = 17.321$
>
> **Answer:** $AM = 20.00$; $GM = 17.321$

> [!question]- Part 2. Find their harmonic mean $HM$.
> **Hint**
>
> Use $HM = \frac{2ab}{a + b}$ (or $HM = GM^2 / AM$).
>
> **Work**
>
> $HM = \frac{2(10)(30)}{ 10 + 30 } = 15.000$
>
> **Answer:** $HM = 15.000$

### SSPP8

An alternating infinite geometric series begins with $a_1 = -24$, $a_2 = 4.80$, and $a_3 = -0.96$.

> [!question]- Part 1. Find the common ratio $r$.
> **Hint**
>
> Compute $r = a_2 / a_1$ and confirm $|r| < 1$.
>
> **Work**
>
> $r = 4.80 / -24 = -0.20$ (convergent because $|r| < 1$)
>
> **Answer:** $r = -0.2000$

> [!question]- Part 2. Find the sum of the infinite series $S_{\infty}$.
> **Hint**
>
> Use $S_{\infty} = \frac{a_1}{1 - r}$ and watch the minus sign on $r$.
>
> **Work**
>
> $S_{\infty} = \frac{ -24 }{1 - (-0.20)} = -20.00$
>
> **Answer:** $S_inf = -20.00$


## Terms

> [!question]- SSPT1. Sequence
> An ordered succession of numbers $a_1, a_2, a_3, \dots$ arranged according to a definite rule or pattern, indexed by positive integers $n = 1, 2, 3, \dots$.

> [!question]- SSPT2. Series and $N$-th partial sum ($S_N$)
> A series is the indicated sum of the terms of a sequence; the $N$-th partial sum $S_N = \sum_{n=1}^{N} a_n$ is the finite sum of its first $N$ terms.

> [!question]- SSPT3. Arithmetic progression (AP) and common difference ($d$)
> A sequence in which each term after the first is obtained by adding a fixed constant $d = a_{k+1} - a_k$ (the common difference) to the preceding term.

> [!question]- SSPT4. Geometric progression (GP) and common ratio ($r$)
> A sequence of nonzero numbers in which each term after the first is obtained by multiplying the preceding term by a fixed nonzero constant $r = a_{k+1}/a_k$ (the common ratio).

> [!question]- SSPT5. Harmonic progression (HP)
> A sequence of nonzero numbers whose reciprocals ($1/h_1, 1/h_2, 1/h_3, \dots$) form an arithmetic progression.

> [!question]- SSPT6. Arithmetic mean (AM), geometric mean (GM), and harmonic mean (HM) of two numbers
> The single number placed between two endpoints so the three numbers form an AP ($AM$), a GP ($GM$), or an HP ($HM$).

> [!question]- SSPT7. Convergent vs. divergent infinite series (standard mathematical definition)
> An infinite series converges if its sequence of partial sums $S_N$ approaches a finite limit $S$ as $N \to \infty$; otherwise (if $S_N$ grows without bound or oscillates), it diverges.

> [!question]- SSPT8. Absolute convergence
> An infinite series $\sum_{n=1}^{\infty} a_n$ is absolutely convergent if the series of absolute values $\sum_{n=1}^{\infty} |a_n|$ converges.

> [!question]- SSPT9. Fibonacci sequence
> The sequence $1, 1, 2, 3, 5, 8, 13, 21, \dots$ where $F_1 = F_2 = 1$ and every subsequent term equals the sum of the two preceding terms ($F_n = F_{n-1} + F_{n-2}$).

> [!question]- SSPT10. Square pyramidal numbers
> The cumulative sums of the square numbers ($1, 5, 14, 30, 55, 91, \dots$), representing the number of spheres stacked in a square-base pyramid of $n$ layers.


## Theory check

> [!question]- SSPC1. Why is checking only $r < 1$ insufficient for an infinite geometric series to converge?
> Negative ratios with $r \le -1$ (such as $r = -2$) satisfy $r < 1$ yet make $r^n$ oscillate without bound. Convergence requires $|r| < 1$ (that is, $-1 < r < 1$).

> [!question]- SSPC2. How does the Philippine MESL conceptual MCQ wording for convergent and divergent series differ from standard calculus?
> Older MESL conceptual MCQs call a sequence with succeeding term greater than preceding term a divergent series and one with succeeding term lesser than preceding term a convergent series, whereas rigorous calculus tests whether $\lim_{N\to\infty} S_N$ is finite.

> [!question]- SSPC3. Why does the harmonic series $1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \dots$ diverge even though its terms decrease strictly toward zero?
> Having decreasing terms or $a_n \to 0$ is necessary but not sufficient for convergence. Grouping terms by powers of two shows each block exceeds $1/2$, so the partial sums grow without bound.

> [!question]- SSPC4. Why does $\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \dots$ equal $e - 1$ rather than $e$?
> The Maclaurin series for $e$ starts at $n = 0$ with $1/0! = 1$, so omitting the $n = 0$ term reduces the sum from $e$ to $e - 1 \approx 1.7183$.

> [!question]- SSPC5. In a dropped bouncing-ball problem, why is $2\left(\frac{H}{1 - r}\right)$ wrong?
> Doubling the entire series starting from $H$ counts an extra upward stroke of height $H$ before the first drop. Only the rebounds ($rH, r^2H, \dots$) occur twice; the initial drop $H$ occurs once.

> [!question]- SSPC6. When inserting $k$ arithmetic or geometric means between $a$ and $b$, why is the step based on $k + 1$ rather than $k$?
> Including both endpoints $a$ and $b$ creates $n = k + 2$ total terms and $k + 1$ equal intervals, so $d = (b - a)/(k + 1)$ for AP and $r = (b/a)^{1/(k+1)}$ for GP.

> [!question]- SSPC7. Why can you not sum a harmonic progression by taking the reciprocal of the sum of its underlying arithmetic progression ($1/S_{\text{AP}}$)?
> The sum of reciprocals is not equal to the reciprocal of the sum ($\sum 1/a_i \neq 1/\sum a_i$). An HP has no simple closed-form sum formula and must be summed term by term.

> [!question]- SSPC8. Why is it useful to write three unknown AP terms as $(m - d), m, (m + d)$ and three unknown GP terms as $m/r, m, mr$?
> In an AP with a given sum, adding $(m - d) + m + (m + d) = 3m$ cancels $d$ immediately; in a GP with a given product, multiplying $(m/r)(m)(mr) = m^3$ cancels $r$ immediately.
