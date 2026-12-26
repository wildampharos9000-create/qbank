---
type: drill-set
generated: drill_to_md
drill: calc2-sequences-and-infinite-series
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Calculus 2
semester: 1st Year - 2nd Semester
topic: "Sequences and Infinite Series"
companion: "[[Sequences and Infinite Series - Reviewer]]"
tags:
  - drill
---
# Sequences and Infinite Series - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Sequences and Infinite Series - Reviewer]].

## Formulas from memory

> [!question]- SISF1. Infinite geometric series sum $\sum_{n=0}^{\infty} a r^n$ ($a \neq 0$) and its exact convergence condition
> $$\sum_{n=0}^{\infty} a r^n = \frac{a}{1 - r} \qquad \text{if and only if } |r| < 1$$ (i.e., $-1 < r < 1$). It diverges if $|r| \ge 1$. Always evaluate the first term at the starting index for $a$.

> [!question]- SISF2. Convergence rule for the $p$-series $\sum_{n=1}^{\infty} \frac{1}{n^p}$
> The $p$-series **converges if $p > 1$** and **diverges if $p \le 1$**. The boundary case $p = 1$ is the divergent harmonic series $\sum_{n=1}^{\infty} \frac{1}{n}$.

> [!question]- SISF3. Statement of the $n$-th Term Test for Divergence
> If $\lim_{n \to \infty} a_n \neq 0$ or the limit does not exist, then $\sum_{n=1}^{\infty} a_n$ **diverges**. If $\lim_{n \to \infty} a_n = 0$, the test is **inconclusive**.

> [!question]- SISF4. Integral Test remainder bounds for $R_N = S - S_N$ when $a_n = f(n)$ is continuous, positive, and decreasing on $[N, \infty)$
> $$\int_{N+1}^{\infty} f(x)\,dx \le R_N \le \int_{N}^{\infty} f(x)\,dx$$ Adding $S_N$ across all three parts brackets the exact sum $S$.

> [!question]- SISF5. Alternating Series Test (Leibniz Criterion) conditions and remainder bound for $\sum_{n=1}^{\infty} (-1)^{n-1} b_n$ ($b_n > 0$)
> Converges if (1) $b_{n+1} \le b_n$ eventually and (2) $\lim_{n \to \infty} b_n = 0$. When both hold for all $n \ge 1$, the truncation error is bounded by the first omitted term: $$|R_N| = |S - S_N| \le b_{N+1}$$

> [!question]- SISF6. Ratio Test and Root Test limit expressions and decision rules
> $$L = \lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right| \quad (\text{Ratio}) \qquad \text{or} \qquad L = \lim_{n \to \infty} \sqrt[n]{|a_n|} \quad (\text{Root})$$ $L < 1$: converges absolutely; $L > 1$ (or $\infty$): diverges; $L = 1$: inconclusive.

> [!question]- SISF7. Radius of convergence $R$ formulas for a power series $\sum_{n=0}^{\infty} c_n (x - c)^n$
> $$R = \lim_{n \to \infty} \left|\frac{c_n}{c_{n+1}}\right| \qquad \text{or} \qquad R = \frac{1}{\lim_{n \to \infty} \sqrt[n]{|c_n|}}$$ (when the limit exists). For gapped powers or $(kx - b)^n$, apply the Ratio/Root Test directly to $|a_{n+1}/a_n| < 1$.

> [!question]- SISF8. General Taylor series centered at $x = a$ and Maclaurin series ($a = 0$)
> Taylor: $$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n$$ Maclaurin ($a = 0$): $$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!} x^n$$

> [!question]- SISF9. Lagrange Remainder $R_n(x)$ and Taylor's Inequality (error bound)
> $$R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x - a)^{n+1}$$ for some $\xi$ between $a$ and $x$. If $|f^{(n+1)}(t)| \le M$ between $a$ and $x$, then $$|R_n(x)| \le \frac{M}{(n+1)!}|x - a|^{n+1}$$

> [!question]- SISF10. Standard Maclaurin series and intervals of convergence for $e^x$, $\sin x$, and $\cos x$
> $$e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}, \qquad \sin x = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!}, \qquad \cos x = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!}$$ All three converge on $(-\infty, \infty)$ ($R = \infty$).

> [!question]- SISF11. Standard Maclaurin series and intervals of convergence for $\frac{1}{1-x}$, $\ln(1+x)$, and $\arctan x$
> $$\frac{1}{1-x} = \sum_{n=0}^{\infty} x^n \text{ on } (-1,1), \quad \ln(1+x) = \sum_{n=1}^{\infty} \frac{(-1)^{n-1}x^n}{n} \text{ on } (-1,1], \quad \arctan x = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{2n+1} \text{ on } [-1,1]$$ All three have $R = 1$.

> [!question]- SISF12. Binomial series expansion of $(1 + x)^k$ for any real exponent $k$ (through the $x^3$ term) and its convergence condition
> $$(1 + x)^k = 1 + kx + \frac{k(k-1)}{2!}x^2 + \frac{k(k-1)(k-2)}{3!}x^3 + \cdots = \sum_{n=0}^{\infty} \binom{k}{n} x^n$$ Converges for $|x| < 1$ ($R = 1$) when $k$ is not a non-negative integer.


## Problems with fresh numbers

### SISP1

Consider two convergent infinite geometric series: (1) $\sum_{n=0}^{\infty} 5\left(-\frac{ 1 }{ 8 }\right)^n$ and (2) $\sum_{n=2}^{\infty} \frac{ 2^{n-1}}{ 5^n}$.

> [!question]- Part 1. Find the exact sum $S_1$ of the first series.
> **Hint**
>
> Use $S = a / (1 - r)$ with $r = -1/8$.
>
> **Work**
>
> $a = 5$, $r = -1/8 = -0.1250$, so $S_1 = \frac{ 5 }{1 - (-0.1250)} = 4.4444$.
>
> **Answer:** $S_1 = 4.4444$

> [!question]- Part 2. Find the exact sum $S_2$ of the second (shifted-index) series.
> **Hint**
>
> Evaluate the first term at $n = 2$: $a_2 = 2 / 5^2$, with ratio $r = 2 / 5$.
>
> **Work**
>
> At $n = 2$, $a_2 = 2/5^2 = 0.0800$ and $r = 2/5 = 0.4000$, so $S_2 = \frac{ 0.0800 }{1 - 0.4000 } = 0.1333$.
>
> **Answer:** $S_2 = 0.1333$

### SISP2

Evaluate the telescoping infinite series $\sum_{n=1 }^{\infty} \frac{ 2 }{n(n + 2)}$ using partial fractions $\frac{ 2 }{n(n + 2)} = \frac{A}{n} - \frac{A}{n + 2}$.

> [!question]- Part 1. Find the partial fraction constant $A$.
> **Hint**
>
> Solve $2 = A(n + 2) - An = 2A$.
>
> **Work**
>
> $2A = 2 \implies A = 2/2 = 1.00$.
>
> **Answer:** $A = 1.000$

> [!question]- Part 2. Find the exact sum $S$ of the series.
> **Hint**
>
> Because the index shift is 2, two front terms survive: $S = A\left(\frac{1}{k} + \frac{1}{k+1}\right)$.
>
> **Work**
>
> $S = 1.00\left(\frac{1}{ 1 } + \frac{1}{ 1 + 1}\right) = 1.5000$.
>
> **Answer:** $S = 1.5000$

### SISP3

Approximate the convergent $p$-series $S = \sum_{n=1}^{\infty} \frac{ 1 }{n^{ 2 }}$ using its 4th partial sum $S_4$ and the Integral Test remainder bounds $\int_5^{\infty} f(x)\,dx \le R_4 \le \int_4^{\infty} f(x)\,dx$.

> [!question]- Part 1. Compute the 4th partial sum $S_4$.
> **Hint**
>
> $S_4 = 1\left(1 + \frac{1}{2^{ 2 }} + \frac{1}{3^{ 2 }} + \frac{1}{4^{ 2 }}\right)$.
>
> **Work**
>
> $S_4 = 1(1 + 2^{-2 } + 3^{-2 } + 4^{-2 }) = 1.42361$.
>
> **Answer:** $S_4 = 1.42361$

> [!question]- Part 2. Find the lower bound $R_{\text{low}}$ and upper bound $R_{\text{high}}$ on the remainder $R_4$.
> **Hint**
>
> $\int_a^{\infty} 1 x^{-2 }\,dx = \frac{ 1 }{(2 - 1) a^{ 2 - 1}}$ at $a = 5$ (lower) and $a = 4$ (upper).
>
> **Work**
>
> $R_{\text{low}} = \frac{ 1 }{(2-1)\cdot 5^{ 2-1}} = 0.20000$, $R_{\text{high}} = \frac{ 1 }{(2-1)\cdot 4^{ 2-1}} = 0.25000$.
>
> **Answer:** $R_low = 0.20000$; $R_high = 0.25000$

> [!question]- Part 3. Find the midpoint estimate $S_{\text{mid}}$ of the bracket $[S_4 + R_{\text{low}},\; S_4 + R_{\text{high}}]$.
> **Hint**
>
> $S_{\text{mid}} = S_4 + (R_{\text{low}} + R_{\text{high}}) / 2$.
>
> **Work**
>
> $S_{\text{mid}} = 1.42361 + (0.20000 + 0.25000)/2 = 1.64861$.
>
> **Answer:** $S_mid = 1.64861$

### SISP4

Consider the convergent alternating series $S = \sum_{n=1}^{\infty} \frac{(-1)^{n-1} (5)}{n^{ 4 }}$.

> [!question]- Part 1. Find the Alternating Series upper bound $b_{N+1}$ on the truncation error $|S - S_{ 8 }|$ after $N = 8$ terms.
> **Hint**
>
> Use the first omitted term: $|R_N| \le b_{N+1} = \frac{ 5 }{(8 + 1)^{ 4 }}$.
>
> **Work**
>
> $b_{ 8+1} = \frac{ 5 }{(8 + 1)^{ 4 }} = 0.000762$.
>
> **Answer:** $b_{N+1} = 0.0007621$

> [!question]- Part 2. To guarantee $|R_N| < 0.0005$, solving $b_{N+1} < 0.0005$ gives $N + 1 > x$. Find the threshold value $x = (5 / 0.0005)^{1/4 }$.
> **Hint**
>
> Set $\frac{ 5 }{(N+1)^{ 4 }} < 0.0005$ and isolate $N + 1$.
>
> **Work**
>
> $(N + 1)^{ 4 } > 5 / 0.0005 \implies N + 1 > (5 / 0.0005)^{1/4 } = 10.000$.
>
> **Answer:** $x = 10.000$

### SISP5

Apply the Ratio Test to (1) the numerical series $\sum_{n=1}^{\infty} \frac{(2n)!}{(n!)^2 \cdot 15^n}$ and (2) the power series $\sum_{n=1}^{\infty} \frac{(4x - 3)^n}{n \cdot 2^n}$.

> [!question]- Part 1. Find the Ratio Test limit $L = \lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right|$ for the first series.
> **Hint**
>
> Use $(2n+2)! / (2n)! = (2n+2)(2n+1)$ and $((n+1)!)^2 / (n!)^2 = (n+1)^2$.
>
> **Work**
>
> $L = \lim_{n\to\infty} \frac{(2n+2)(2n+1)}{ 15(n+1)^2} = \frac{4}{ 15 } = 0.2667$.
>
> **Answer:** $L = 0.2667$

> [!question]- Part 2. For the power series, find the center $c$, radius of convergence $R$, and left endpoint $x_{\text{left}} = c - R$.
> **Hint**
>
> Require $\frac{|4x - 3|}{ 2 } < 1$, then divide through by $4$.
>
> **Work**
>
> $|x - 3/4| < 2/4$, so $c = 0.750$, $R = 0.500$, and $x_{\text{left}} = c - R = 0.250$.
>
> **Answer:** $c = 0.7500$; $R = 0.5000$; $x_left = 0.2500$

### SISP6

Use term-by-term differentiation of $\frac{1}{1 - x} = \sum_{n=0}^{\infty} x^n$ ($|x| < 1$) to evaluate two exact infinite sums.

> [!question]- Part 1. Find the exact sum $S_1 = \sum_{n=1}^{\infty} n\left(\frac{ 2 }{ 6 }\right)^n$.
> **Hint**
>
> Differentiate $\frac{1}{1-x}$ and multiply by $x$ to get $\sum_{n=1}^{\infty} n x^n = \frac{x}{(1-x)^2}$.
>
> **Work**
>
> With $x = 2/6 = 0.3333$, $S_1 = \frac{ 0.3333 }{(1 - 0.3333)^2} = 0.7500$.
>
> **Answer:** $S_1 = 0.7500$

> [!question]- Part 2. Find the exact sum $S_2 = \sum_{n=1}^{\infty} n^2\left(\frac{ 1 }{ 4 }\right)^n$.
> **Hint**
>
> Differentiate $\frac{x}{(1-x)^2}$ and multiply by $x$ to get $\sum_{n=1}^{\infty} n^2 x^n = \frac{x(1+x)}{(1-x)^3}$.
>
> **Work**
>
> With $x = 1/4 = 0.2500$, $S_2 = \frac{ 0.2500(1 + 0.2500)}{(1 - 0.2500)^3} = 0.7407$.
>
> **Answer:** $S_2 = 0.7407$

### SISP7

Let $T_3(x)$ be the 3rd-degree Taylor polynomial of $f(x) = \sqrt{x}$ centered at $a = 9$ (so $\sqrt{a} = 3$). Evaluate at $x = 9.20$ (where $x - a = 0.20$).

> [!question]- Part 1. Compute the Taylor approximation $T_3(9.20)$ for $\sqrt{ 9.20 }$.
> **Hint**
>
> $T_3(a+h) = s + \frac{h}{2s} - \frac{h^2}{8s^3} + \frac{h^3}{16s^5}$ where $s = 3$ and $h = 0.20$.
>
> **Work**
>
> $T_3(9.20) = 3 + \frac{ 0.20 }{2(3)} - \frac{(0.20)^2}{8(3)^3} + \frac{(0.20)^3}{16(3)^5} = 3.033150$.
>
> **Answer:** $T_3 = 3.033150$

> [!question]- Part 2. Using Taylor's Inequality with $M = |f^{(4)}(9)| = \frac{15}{16(9)^{7/2}}$, find the Lagrange error bound $|R_3(9.20)|$ in units of $10^{-6}$.
> **Hint**
>
> $|R_3| \le \frac{M}{4!} h^4 = \frac{15}{16 \cdot 24 \cdot s^7} h^4 = \frac{5}{128 s^7} h^4$; multiply by $10^6$.
>
> **Work**
>
> $|R_3| \le \frac{5}{128(3)^7}(0.20)^4 \times 10^6 = 0.029 \times 10^{-6}$.
>
> **Answer:** $|R_3| bound = 0.02858$ x 10^-6

### SISP8

Approximate the non-elementary definite integral $I = \int_{0}^{ 0.60 } e^{-x^2}\,dx$ by integrating the Maclaurin series $e^{-x^2} = 1 - x^2 + \frac{x^4}{2!} - \frac{x^6}{3!} + \frac{x^8}{4!} - \cdots$ term by term.

> [!question]- Part 1. Compute the 4-term Maclaurin approximation $I_4$.
> **Hint**
>
> $I_4 = u - \frac{u^3}{3} + \frac{u^5}{5 \cdot 2!} - \frac{u^7}{7 \cdot 3!}$ with $u = 0.60$.
>
> **Work**
>
> $I_4 = 0.60 - \frac{(0.60)^3}{3} + \frac{(0.60)^5}{10} - \frac{(0.60)^7}{42} = 0.535109$.
>
> **Answer:** $I_4 = 0.535109$

> [!question]- Part 2. Using the Alternating Series Remainder Bound (magnitude of the 5th term), find the truncation error bound in units of $10^{-6}$.
> **Hint**
>
> The 5th term magnitude is $\frac{u^9}{9 \cdot 4!} = \frac{u^9}{216}$; multiply by $10^6$.
>
> **Work**
>
> $|\text{Error}| \le \frac{(0.60)^9}{216} \times 10^6 = 46.66 \times 10^{-6}$.
>
> **Answer:** $Error bound = 46.66$ x 10^-6


## Terms

> [!question]- SIST1. Infinite sequence $\{a_n\}$ vs. infinite series $\sum a_n$
> A **sequence** is an ordered list of numbers $a_1, a_2, a_3, \dots$ whose convergence asks whether $\lim_{n\to\infty} a_n$ is finite. A **series** adds those terms together; its convergence asks whether the limit of partial sums $\lim_{N\to\infty} S_N$ is finite.

> [!question]- SIST2. $N$-th partial sum ($S_N$)
> The finite sum of the first $N$ terms of a series: $S_N = \sum_{n=1}^{N} a_n = a_1 + a_2 + \cdots + a_N$. The series converges to sum $S$ if and only if $\lim_{N\to\infty} S_N = S$ is finite.

> [!question]- SIST3. Telescoping series
> A series whose partial sums cancel pairwise in interior terms after algebraic rewriting (typically partial fractions or log identities), leaving only a fixed number of front and tail terms to evaluate as $N \to \infty$.

> [!question]- SIST4. Harmonic series
> The series $\sum_{n=1}^{\infty} \frac{1}{n} = 1 + \frac{1}{2} + \frac{1}{3} + \cdots$, which is the $p = 1$ boundary case of a $p$-series. It diverges to $+\infty$ even though $a_n = 1/n \to 0$.

> [!question]- SIST5. Absolutely convergent series
> A series $\sum a_n$ for which the series of absolute values $\sum |a_n|$ converges. Every absolutely convergent series converges, and any rearrangement of its terms keeps the exact same sum.

> [!question]- SIST6. Conditionally convergent series
> A series $\sum a_n$ that converges while $\sum |a_n|$ diverges (for example, the alternating harmonic series $\sum (-1)^{n-1}/n = \ln 2$). Reordering its terms can change its sum.

> [!question]- SIST7. Monotonic Sequence Theorem
> Every **bounded, monotonic** (non-decreasing or non-increasing) sequence converges to a finite limit, even if no explicit closed-form formula for the limit is known yet.

> [!question]- SIST8. Power series centered at $x = c$
> An infinite series of the form $\sum_{n=0}^{\infty} c_n (x - c)^n = c_0 + c_1(x - c) + c_2(x - c)^2 + \cdots$, which acts like an infinite-degree polynomial around $x = c$.

> [!question]- SIST9. Radius of convergence ($R$) and interval of convergence
> The **radius of convergence** $R$ ($0$, finite $>0$, or $\infty$) is the half-width around center $c$ where a power series converges absolutely ($|x - c| < R$). The **interval of convergence** is the full set of $x$ values where it converges, including whichever endpoints $c \pm R$ converge.

> [!question]- SIST10. Error function $\operatorname{erf}(a)$ (and its corrected prefactor)
> Defined as $\operatorname{erf}(a) = \frac{2}{\sqrt{\pi}} \int_{0}^{a} e^{-x^2}\,dx = \frac{2}{\sqrt{\pi}}\left[a - \frac{a^3}{3\cdot 1!} + \frac{a^5}{5\cdot 2!} - \cdots\right]$, with $\operatorname{erf}(0) = 0$ and $\operatorname{erf}(\infty) = 1$. Watch for the misprinted $\frac{2}{\pi}$ in older handbooks.


## Theory check

> [!question]- SISC1. If $\lim_{n \to \infty} a_n = 0$, must $\sum_{n=1}^{\infty} a_n$ converge? Give one counterexample.
> No. $\lim a_n = 0$ is necessary for convergence, never sufficient. The harmonic series $\sum_{n=1}^{\infty} \frac{1}{n}$ has $a_n \to 0$ yet diverges to $+\infty$.

> [!question]- SISC2. Why is the geometric series condition $r < 1$ printed in some older review books incomplete?
> Convergence requires **$|r| < 1$** ($-1 < r < 1$). Negative ratios such as $r = -1$ (oscillates) and $r = -2$ (terms blow up) satisfy $r < 1$ numerically yet make the series diverge.

> [!question]- SISC3. If $\int_1^{\infty} f(x)\,dx = 1$ in the Integral Test, does $\sum_{n=1}^{\infty} f(n)$ also equal $1$?
> No. The Integral Test only proves whether the series and integral share convergence or divergence; it does not give the sum. For example, $\int_1^{\infty} x^{-2}\,dx = 1$, whereas $\sum_{n=1}^{\infty} n^{-2} = \frac{\pi^2}{6} \approx 1.6449$.

> [!question]- SISC4. Why do the Ratio Test and Root Test fail on any $p$-series or rational algebraic series?
> For $a_n = n^{-p}$, both $\lim |a_{n+1}/a_n|$ and $\lim |a_n|^{1/n}$ always equal $1$, which is the inconclusive boundary $L = 1$. Use the $p$-series rule, LCT, or Integral Test instead.

> [!question]- SISC5. What does the Riemann Rearrangement Theorem say about reordering terms in an absolutely convergent vs. conditionally convergent series?
> Every rearrangement of an **absolutely convergent** series converges to the exact same sum. In contrast, rearranging a **conditionally convergent** series can make it converge to any prescribed real number or diverge.

> [!question]- SISC6. When you differentiate or integrate a power series term by term, what happens to the radius of convergence $R$ and the endpoints?
> The radius of convergence $R$ stays **exactly the same**, but endpoint convergence can change: differentiating multiplies terms by $n$ (and may lose an endpoint), while integrating divides by $n + 1$ (and may gain an endpoint).

> [!question]- SISC7. In the Alternating Series Error Bound, why is solving $b_N < \varepsilon$ a trap when finding how many terms $N$ are needed?
> Because $|S - S_N| \le b_{N+1}$ (the **first omitted term**, not the last included term $b_N$). Solving $b_N < \varepsilon$ instead of $b_{N+1} < \varepsilon$ overshoots the required term count by one.

> [!question]- SISC8. A power series has general term $\frac{(2x - 6)^n}{n}$. Why is its radius of convergence $R = \frac{1}{2}$ instead of $1$?
> The Ratio Test requires $|2x - 6| < 1$. Factoring out $2$ gives $2|x - 3| < 1 \iff |x - 3| < \frac{1}{2}$, so the center is $c = 3$ and the radius is $R = \frac{1}{2}$.
